# inagaki-2022 · author · run 48238406137

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md | head -c 200000 | wc -c; ls; ls entries claims attempts paper
```

```
Wed Dec  9 05:54:23 UTC 2026
50016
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
[... 1257 more lines not kept]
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
cat claims/inagaki-2022.yaml
```

```
<persisted-output>
Output too large (72.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7ec9076f-ad74-40e9-af52-7253f388073d/tool-results/b5tas7ff0.txt

Preview (first 2KB):
# Claims for Inagaki, Chen et al. (2022), Cell 185:1065-1081, "A midbrain-thalamus-cortex circuit
# reorganizes cortical dynamics to initiate movement", on dandiset 000221.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dandiset's data or
# files; only its title and description on the archive were read.
#
# Text read: the accepted author manuscript (NIHMS1784450) as served by Europe PMC (PMC8990337, open
# access JATS), flattened to text: main text, STAR Methods, the legends of Figures 1 to 7 and S1 to
# S8, and the key resources table. Supplementary Table S1 (mice and conditions per experiment) was
# read from supplement-11.pdf. The other supplement PDFs hold Tables S2 to S4 and the supplementary
# figures; they were not needed, as every number used here is printed in the text or legends.
#
# Code read. The paper says "Recording data with example codes will be deposited at
# Dandiarchive.org" and "This paper does not report the original code". The dandiset's description
# links the example code, github.com/hidehikoinagaki/InagakiAndChenEtAl2022, commit 52dc9da (2022-06-14).
# It holds three MATLAB scripts (plotNWBdata_PTsilencing.m, plotNWBdata_PPNstim.m,
[... 9 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7ec9076f-ad74-40e9-af52-7253f388073d/tool-results/b5tas7ff0.txt"
}
```

```
1	# Claims for Inagaki, Chen et al. (2022), Cell 185:1065-1081, "A midbrain-thalamus-cortex circuit
2	# reorganizes cortical dynamics to initiate movement", on dandiset 000221.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
4	# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dandiset's data or
5	# files; only its title and description on the archive were read.
6	#
7	# Text read: the accepted author manuscript (NIHMS1784450) as served by Europe PMC (PMC8990337, open
8	# access JATS), flattened to text: main text, STAR Methods, the legends of Figures 1 to 7 and S1 to
9	# S8, and the key resources table. Supplementary Table S1 (mice and conditions per experiment) was
10	# read from supplement-11.pdf. The other supplement PDFs hold Tables S2 to S4 and the supplementary
11	# figures; they were not needed, as every number used here is printed in the text or legends.
12	#
13	# Code read. The paper says "Recording data with example codes will be deposited at
14	# Dandiarchive.org" and "This paper does not report the original code". The dandiset's description
15	# links the example code, github.com/hidehikoinagaki/InagakiAndChenEtAl2022, commit 52dc9da (2022-06-14).
16	# It holds three MATLAB scripts (plotNWBdata_PTsilencing.m, plotNWBdata_PPNstim.m,
17	# plotNWBdata_PPNsilencing.m) that read one NWB file each and plot rasters and PSTHs, and
18	# Session_spreadsheet.csv, which lists each session's animal, experiment, recording site, number of
19	# units and figure. No analysis or statistics code is included. What the code fixes:
20	# - Trial columns: SampleOnset, DelayOnset, CueTime, GoodTrials, HitR, HitL, ErrR, ErrL, NoLickR,
[... 724 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7ec9076f-ad74-40e9-af52-7253f388073d/tool-results/b5tas7ff0.txt",
 "offset": 745
}
```

```
745	  statement: Brief photostimulation of PPN/MRN-Th axons in thalamus increases licking responses.
746	  source: Results, Phasic stimulation of thalamus-projecting PPN/MRN neurons mimics the Go cue,
747	    paragraph 1; Figure 6B
748	  quote: Mimicking the phasic Go cue response with brief (5 or 10 ms) photostimulation of PPN/MRN
749	    axons increased licking responses ( Figures 6B and S6H ; p < 0.001, bootstrap
750	  statistics:
751	  - test: hierarchical bootstrap, null that the lick proportion in stimulation trials is the same
752	      or lower than in control
753	    p: 0.001
754	    p_relation: "<"
755	    n: 20 mice
756	  criterion: Proportion of trials with the first lick in (T_delay + 1.2 s, T_delay + 1.8 s), early-
757	    lick trials excluded (Methods, Behavioral analysis, paragraphs 1 and 2). Control is the Go cue
758	    omitted trials (code PhotostimulationType 1), as the Methods define the increase in lick
759	    against them (Figure S6D, F, H). Hierarchical bootstrap. Reproduced when p < 0.001.
760	- id: fig6c-stimulation-correct-direction
761	  statement: When mice lick in response to PPN/MRN-Th stimulation, they lick in the direction
762	    instructed by the trial type.
763	  source: Results, Phasic stimulation of thalamus-projecting PPN/MRN neurons mimics the Go cue,
764	    paragraph 1; Figure 6C
[... 352 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat docs/archives/dandi.md; cat papers/datasets/inagaki-2022.yaml; ls questions | head; wc -l README.md docs/design.md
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
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -150; cat entries/fouke-2025/README.md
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
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 150,400p attempts/fouke-2025-01.yaml | grep -n -A30 "^findings\|^verifications" | head -80; ls schemas
```

```
95:findings:
96-- kind: data_missing
97-  statement: The dandiset holds only the freely swimming tracking of Figure 1 and Figure S1. The
98-    two-photon imaging and the head-fixed tail tracking behind Figures 2 to 4 are not in it, and
99-    the GitLab repository the paper names for all behavioural and imaging data holds analysis
100-    notebooks only. Nine of the paper's main findings cannot be tested.
101-- kind: metadata_insufficient
102-  statement: The stimulus codes 0 to 20 have no names or description in the files or the
103-    dandiset metadata. They can be named only from the paper's analysis notebook and the protocol
104-    file of its stimulus software.
105-- kind: code_mismatch
106-  statement: The paper's analysis notebook labels code 9 as lateral right and 11 as lateral left,
107-    while its conversion of the stimulus software's names gives the reverse (it carries a remap
108-    that swaps them). The data do not settle which is right; zebrafish barely turn to either, and
109-    Danionella turn more to the right for code 11, which fits the stimulus software's assignment
110-    only if the fish turn with lateral motion.
111-- kind: metadata_error
112-  statement: Subject ids 0 to 11 are each used for one zebrafish and one Danionella cerebrum, so
113-    subject_id does not identify an animal. The archive's summary counts 25 subjects and lists
114-    only Danio rerio; the files hold 37 fish of two species.
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://api.dandiarchive.org/api/dandisets/000221/versions/ | python -m json.tool | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; for v in 0.220303.1653 0.220307.1320; do curl -s "https://api.dandiarchive.org/api/dandisets/000221/versions/$v/assets/?page_size=1000" > assets_$v.json; done; python - <<'EOF'
import json
a={v:json.load(open(f'assets_{v}.json'))['results'] for v in ['0.220303.1653','0.220307.1320']}
for v,r in a.items(): print(v,len(r))
s1={(x['path'],x['size']) for x in a['0.220303.1653']}; s2={(x['path'],x['size']) for x in a['0.220307.1320']}
print('diff',s1^s2)
import collections
r=a['0.220307.1320']
subs=collections.Counter(x['path'].split('/')[0] for x in r); print(len(subs)); print(subs)
for x in r[:5]: print(x)
print(sum(x['size'] for x in r)/1e9)
EOF
curl -s https://api.dandiarchive.org/api/dandisets/000221/versions/0.220307.1320/ | python -m json.tool > meta.json; python -c "
import json;m=json.load(open('meta.json'));print(m.get('description'));print(m.get('relatedResource'));print(m.get('assetsSummary'));print(m.get('doi'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q venv 2>&1 | tail -1; . venv/bin/activate && uv pip install -q pynwb remfile h5py numpy scipy pandas matplotlib dandi 2>&1 | tail -2; python -c "import pynwb;print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > open1.py <<'EOF'
import remfile,h5py,pynwb,sys,json
aid=sys.argv[1]
url=f"https://api.dandiarchive.org/api/assets/{aid}/download/"
f=remfile.File(url); h=h5py.File(f,'r')
def walk(g,p=''):
    for k,v in g.items():
        if isinstance(v,h5py.Dataset): print(p+'/'+k, v.shape, v.dtype)
        else: walk(v,p+'/'+k)
walk(h)
io=pynwb.NWBHDF5IO(file=h,load_namespaces=True); n=io.read()
print(n)
print(n.session_description, n.experiment_description, n.subject)
for k in ['trials','units','electrodes']:
    t=getattr(n,k)
    if t is not None:
        print(k, t.colnames); 
        for c in t.colnames:
            print('  ',c, t[c].description if hasattr(t[c],'description') else '')
print(n.trials.to_dataframe().head(10).T)
print(n.units.to_dataframe().drop(columns=['spike_times'],errors='ignore').head().T)
print(n.electrodes.to_dataframe().head())
print(n.intervals, n.processing, n.acquisition, n.stimulus, n.ogen_sites, n.electrode_groups)
for g in n.electrode_groups.values(): print(g)
EOF
python open1.py bf0c32ee-bf66-4317-9f6f-8bfa4110f231 2>&1 | head -300
```

```
/tmp/claude-1001/venv/lib/python3.13/site-packages/hdmf/container.py:620: UserWarning: DynamicTableRegion values [25] are out of bounds for <class 'pynwb.ecephys.ElectrodesTable'> 'electrodes'.
  warn(error_msg)
/analysis/unit1/control (1,) uint8
/analysis/unit1/control_description (1,) object
/analysis/unit1/data (35,) float64
/analysis/unit1/electrodes (1,) int64
/analysis/unit1/timestamps (35,) float64
/analysis/unit10/control (1,) uint8
/analysis/unit10/control_description (1,) object
/analysis/unit10/data (35,) float64
/analysis/unit10/electrodes (1,) int64
/analysis/unit10/timestamps (35,) float64
/analysis/unit11/control (1,) uint8
/analysis/unit11/control_description (1,) object
/analysis/unit11/data (35,) float64
/analysis/unit11/electrodes (1,) int64
/analysis/unit11/timestamps (35,) float64
/analysis/unit12/control (1,) uint8
/analysis/unit12/control_description (1,) object
/analysis/unit12/data (35,) float64
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > open2.py <<'EOF'
import remfile,h5py,pynwb,sys
import numpy as np, pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
aid=sys.argv[1]
url=f"https://api.dandiarchive.org/api/assets/{aid}/download/"
h=h5py.File(remfile.File(url),'r')
for k in ['general/experiment_description','general/keywords','general/optogenetics/photostim/description','general/optogenetics/photostim/location','general/optogenetics/photostim/excitation_lambda','general/stimulus']:
    print(k, h[k][()])
print('elec attrs', dict(h['general/extracellular_ephys/H2 probe'].attrs) if 'H2 probe' in h['general/extracellular_ephys'] else list(h['general/extracellular_ephys']))
for k in h['general/extracellular_ephys']:
    g=h['general/extracellular_ephys'][k]
    if isinstance(g,h5py.Group): print(k, dict(g.attrs), {kk:(g[kk][()] if isinstance(g[kk],h5py.Dataset) and g[kk].shape==() else None) for kk in g})
e=h['general/extracellular_ephys/electrodes']
df=pd.DataFrame({c:e[c][:] for c in ['id','imp','location','unit_name','x','y','z','filtering','group_name']}); print(df)
for c in e: print(c, dict(e[c].attrs).get('description'))
t=h['intervals/trials']; tdf=pd.DataFrame({c:t[c][:] for c in t if c!='id'}); print(tdf.head(15)); print(tdf.describe().T)
print(tdf.PhotostimulationType.value_counts())
u=h['units']; print({c:dict(u[c].attrs).get('description') for c in u})
st=u['spike_times'][:]; idx=u['spike_times_index'][:]; tid=u['trialsID'][:]
print(st[:10], tid[:10], st.min(), st.max())
a=h['analysis/unit1']; print({k:a[k][()] for k in a}); print(dict(a.attrs)); print({k:dict(a[k].attrs) for k in a})
EOF
python open2.py bf0c32ee-bf66-4317-9f6f-8bfa4110f231 2>&1 | grep -v Warn
```

```
general/experiment_description b'CamKII GtACR\n'
general/keywords [b'Premotor cortex' b'Motor planning' b'Movement initiation' b'Midbrain']
general/optogenetics/photostim/description b'GtACR expressed in CamKII+ thalamus-projecting PPN neurons, fiber at PPN'
general/optogenetics/photostim/location b'PPN'
general/optogenetics/photostim/excitation_lambda 473.0
general/stimulus b'photostim'
elec attrs {'description': 'extracellular recording', 'location': 'ALM', 'namespace': 'core', 'neurodata_type': 'ElectrodeGroup', 'object_id': '925188a2-db4e-4563-bea3-fe345a13e95c'}
H2 probe {'description': 'extracellular recording', 'location': 'ALM', 'namespace': 'core', 'neurodata_type': 'ElectrodeGroup', 'object_id': '925188a2-db4e-4563-bea3-fe345a13e95c'} {'device': None}
electrodes {'colnames': array(['x', 'y', 'z', 'imp', 'location', 'filtering', 'group',
       'group_name', 'unit_name'], dtype=object), 'description': 'Esimated location of units; Note it is not the location of channel', 'namespace': 'hdmf-common', 'neurodata_type': 'DynamicTable', 'object_id': '7f2b83fa-86ba-4109-bf32-38527f7a1171'} {'filtering': None, 'group': None, 'group_name': None, 'id': None, 'imp': None, 'location': None, 'unit_name': None, 'x': None, 'y': None, 'z': None}
    id  imp location  unit_name    x    y           z             filtering   group_name
0    0  0.0   b'ALM'        1.0  2.5  1.5  925.463004  b'Sampled at 25 kHz'  b'H2 probe'
1    1  0.0   b'ALM'        2.0  2.5  1.5  892.265076  b'Sampled at 25 kHz'  b'H2 probe'
2    2  0.0   b'ALM'        3.0  2.5  1.5  729.786850  b'Sampled at 25 kHz'  b'H2 probe'
3    3  0.0   b'ALM'        4.0  2.5  1.5  700.152655  b'Sampled at 25 kHz'  b'H2 probe'
4    4  0.0   b'ALM'        5.0  2.5  1.5  626.999704  b'Sampled at 25 kHz'  b'H2 probe'
5    5  0.0   b'ALM'        6.0  2.5  1.5  640.993805  b'Sampled at 25 kHz'  b'H2 probe'
6    6  0.0   b'ALM'        7.0  2.5  1.5  527.195959  b'Sampled at 25 kHz'  b'H2 probe'
7    7  0.0   b'ALM'        8
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > survey.py <<'EOF'
import remfile,h5py,json,sys,numpy as np, pandas as pd, collections
from concurrent.futures import ThreadPoolExecutor
assets=json.load(open('assets_0.220307.1320.json'))['results']
def one(a):
    url=f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"
    for attempt in range(3):
        try:
            h=h5py.File(remfile.File(url),'r'); break
        except Exception as e: err=e
    else: return dict(path=a['path'],err=str(err))
    g=lambda k: h[k][()].decode().strip() if k in h else None
    e=h['general/extracellular_ephys/electrodes']
    t=h['intervals/trials']
    ps=t['PhotostimulationType'][:]
    locs=collections.Counter(x.decode() for x in e['location'][:])
    groups=[ (k,h['general/extracellular_ephys'][k].attrs.get('location')) for k in h['general/extracellular_ephys'] if k!='electrodes']
    ct=collections.Counter(h['analysis'][k].attrs.get('comments','') for k in h['analysis']) if 'analysis' in h else {}
    ogen={k:g('general/optogenetics/'+k+'/description') for k in h['general/optogenetics']} if 'general/optogenetics' in h else {}
    ogloc={k:g('general/optogenetics/'+k+'/location') for k in h['general/optogenetics']} if 'general/optogenetics' in h else {}
    r=dict(path=a['path'],size=a['size'],session=g('general/session_id'),exp=g('general/experiment_description'),
      strain=g('general/subject/strain'),sex=g('general/subject/sex'),ntr=len(ps),nunits=len(h['units/id']),
      locs=dict(locs),groups=groups,ps=dict(collections.Counter(ps.tolist())),good=float(np.nansum(t['GoodTrials'][:])),
      celltypes=dict(ct),ogen=ogen,ogloc=ogloc,nspk=int(h['units/spike_times'].shape[0]),
      zmin=float(np.nanmin(e['z'][:])) if len(e['z']) else None, zmax=float(np.nanmax(e['z'][:])) if len(e['z']) else None,
      xs=sorted(set(np.round(e['x'][:],2).tolist())), ys=sorted(set(np.round(e['y'][:],2).tolist())),
      pub=str(h['general/related_publications'][:]) if 'general/related_publications' in h else None, keys=sorted(h['intervals/trials'].keys()),
      units_cols=sorted(h['units'].keys()), elec_n=len(e['id']))
    return r
with ThreadPoolExecutor(16) as ex: res=list(ex.map(one,assets))
json.dump(res,open('survey.json','w'),default=str)
print(sum('err' in r for r in res))
EOF
time python survey.py 2>&1 | grep -v Warn | tail -5
```

```
zmin=float(np.nanmin(e['z'][:])) if len(e['z']) else None, zmax=float(np.nanmax(e['z'][:])) if len(e['z']) else None,
0

real	3m4.775s
user	0m11.580s
sys	0m1.860s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import json,collections,pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_rows',300); pd.set_option('display.max_colwidth',60)
r=json.load(open('survey.json'))
df=pd.DataFrame(r)
df['subj']=df.path.str.split('/').str[0]
df['loc']=df.locs.apply(lambda d:','.join(sorted(d)))
df['psk']=df.ps.apply(lambda d:','.join(str(int(float(k))) for k in sorted(d,key=float)))
df['og']=df.ogen.apply(lambda d:'|'.join(str(v) for v in d.values()))
print(df.groupby(['exp','loc']).agg(n=('path','size'),mice=('subj','nunique'),units=('nunits','sum')))
print(df.groupby(['exp','psk']).size())
print(df.groupby('og').size())
print(collections.Counter(k for d in df.celltypes for k in d for _ in range(d[k])))
print(df.units_cols.astype(str).value_counts()); print(df['keys'].astype(str).value_counts())
print(df.strain.value_counts()); print(df.sex.value_counts())
print(df.session.duplicated().sum(), df.nunits.sum(), (df.nunits==0).sum())
print(df[['zmin','zmax']].describe())
print(df.groupby('loc')[['zmin','zmax']].describe().T)
print(df.groups.astype(str).value_counts().head(10))
print((df.good<df.ntr).sum())
EOF
```

```
n  mice  units
exp                                    loc                 
CamKII GtACR                           ALM  20     4    765
                                       MB   15     4    357
Chat GtACR                             ALM   8     2    251
PPN recording                          MB   26     4    520
PT silencing                           ALM  32     4   1093
SC recording                           SC   50     7   1353
hsyn GtACR                             ALM  23     4    846
                                       MB   11     3    212
hsyn PPN stim, condition 2\nbilateral  ALM  67    16   2234
hsyn PPN stim, condition 2\nunilateral ALM  11     3    365
exp                                     psk      
CamKII GtACR                            0,3           3
                                        0,3,5        22
                                        0,3,5,6,9     1
                                        0,3,5,9       1
                                        0,5           5
                                        0,5,9         3
Chat GtACR                              0,3,5,6       1
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import json,collections,pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_rows',300)
df=pd.DataFrame(json.load(open('survey.json')))
df['subj']=df.path.str.split('/').str[0]
df['loc']=df.locs.apply(lambda d:','.join(sorted(d)))
print(df[df.session.duplicated(keep=False)][['path','session','nunits','ntr','nspk','size']])
print(df.groupby('loc').subj.nunique())
df['ct']=df.celltypes.apply(lambda d:'nc' if 'no comments' in d else 'c')
print(df.groupby(['exp','ct']).size())
print(df[df['loc']!='ALM'][['path','xs','ys']].head(20).to_string())
print(df[df.elec_n!=df.nunits][['path','elec_n','nunits']])
print(df[df.good<df.ntr][['path','good','ntr']])
print(df.pub.value_counts())
EOF
```

```
path  ...     size
214               sub-HI159/sub-HI159_ecephys+ogen.nwb  ...  6309876
216  sub-HI159/sub-HI159_ses-HI159-090418_ecephys+o...  ...  6309876

[2 rows x 6 columns]
loc
ALM    33
MB     11
SC      7
Name: subj, dtype: int64
exp                                     ct
CamKII GtACR                            c     20
                                        nc    15
Chat GtACR                              c      8
PPN recording                           nc    26
PT silencing                            c     32
SC recording                            nc    50
hsyn GtACR                              c     23
                                        nc    11
hsyn PPN stim, condition 2\nbilateral   c     67
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . venv/bin/activate && python - <<'EOF' 2>&1 | grep -v Warn
import json,remfile,h5py,pandas as pd,time
df=pd.DataFrame(json.load(open('survey.json')))
a={x['path']:x['asset_id'] for x in json.load(open('assets_0.220307.1320.json'))['results']}
seen={}
for exp,g in df.groupby('exp'):
    p=g.path.iloc[0]
    h=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a[p]}/download/"),'r')
    d=h['intervals/trials/PhotostimulationType'].attrs['description']
    print('==',exp,p); print(d)
    print('Hit desc', h['intervals/trials/HitR'].attrs['description'], h['intervals/trials/StimTrials'].attrs['description'])
p=df[df.exp=='PT silencing'].path.iloc[1]
t0=time.time();h=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a[p]}/download/"),'r');st=h['units/spike_times'][:];tid=h['units/trialsID'][:];print(len(st),time.time()-t0, df[df.path==p]['size'].values)
EOF
```

```
Wed Dec  9 05:59:27 UTC 2026
== CamKII GtACR sub-HI215/sub-HI215_ses-HI215-071019_ecephys+ogen.nwb
"0"--non-stimulation trials
"1"--  Go cue late; 
"2"--  PPN stim 5ms 20mW; stim at the Go cue
"3"--  PPN silneicng 1.2s 0.25mW; stim start at 600ms after the Go cue
"4"--  PPN silneicng 1.2s 0.5mW; stim start at 600ms after the Go cue
"5"--  PPN silneicng 1.2s 1.0mW; stim start at 600ms after the Go cue
"6"--  PPN silneicng 1.2s 10.0mW; stim start at 600ms after the Go cue
"7"--  PT silencing 0.5mW start at the Go cue for 1.0s
"8"--  PT silencing 0.5mW 200 ms after the Go cue for 1.0s
"9"--  All other conditions used mainly for exploration
Hit desc HitR StimTrials
== Chat GtACR sub-HI225/sub-HI225_ses-HI225-072519_ecephys+ogen.nwb
"0"--non-stimulation trials
"1"--  Go cue late; 
"2"--  PPN stim 5ms 20mW; stim at the Go cue
"3"--  PPN silneicng 1.2s 0.25mW; stim start at 600ms after the Go cue
"4"--  PPN silneicng 1.2s 0.5mW; stim start at 600ms after the Go cue
"5"--  PPN silneicng 1.2s 1.0mW; stim start at 600ms after the Go cue
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF' 2>&1 | grep -v Warn
import json,remfile,h5py,pandas as pd,numpy as np
pd.set_option('display.width',250)
df=pd.DataFrame(json.load(open('survey.json')))
a={x['path']:x['asset_id'] for x in json.load(open('assets_0.220307.1320.json'))['results']}
def trials(p):
    h=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a[p]}/download/"),'r')
    t=h['intervals/trials']; return pd.DataFrame({c:t[c][:] for c in t if c not in('id','start_time','stop_time')})
for exp in ['hsyn PPN stim, condition 2\nbilateral','PT silencing','CamKII GtACR']:
  p=df[(df.exp==exp)&(df.locs.astype(str).str.contains('ALM'))].path.iloc[3]; t=trials(p)
  t['gd']=t.CueTime-t.DelayOnset; t['fl']=t.FirstLick-t.DelayOnset
  t['out']=np.select([t.HitR==1,t.HitL==1,t.ErrR==1,t.ErrL==1,t.NoLickR==1,t.NoLickL==1],['HitR','HitL','ErrR','ErrL','NoR','NoL'],'none')
  print('==',exp,p)
  print(t.groupby('PhotostimulationType').gd.describe())
  print(pd.crosstab([t.PhotostimulationType,t.LickEarly],t.out))
  print(t.groupby(['PhotostimulationType','LickEarly']).fl.describe())
  print(pd.crosstab(t.PhotostimulationType,t.StimTrials))
  print(t[t.PhotostimulationType==2].head(20)[['DelayOnset','CueTime','FirstLick','fl','out','LickEarly']])
EOF
```

```
== hsyn PPN stim, condition 2
bilateral sub-HI219/sub-HI219_ses-HI219-073119_ecephys+ogen.nwb
                      count      mean  ...       75%       max
PhotostimulationType                   ...                    
0.0                   311.0  1.200629  ...  1.200329  1.295661
1.0                    40.0  2.400316  ...  2.400324  2.400332
2.0                    41.0  2.564746  ...  2.400324  4.147483

[3 rows x 8 columns]
out                             ErrL  ErrR  HitL  HitR  none
PhotostimulationType LickEarly                              
0.0                  0            25    22   125   136     0
                     1             0     0     0     0     3
1.0                  0             3     3    20    14     0
2.0                  0             5     3    12    16     0
                     1             0     0     0     0     5
                                count      mean  ...       75%       max
PhotostimulationType LickEarly                   ...                    
0.0                  0          308.0  1.304440  ...  1.403661  1.507327
                     1            3.0 -0.867159  ... -0.675408 -0.100158
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; wc -c *.txt; grep -n "Extracellular recording analysis\|Coding direction analysis\|Behavioral analysis\|Statistics\|Videography analysis\|QUANTIFICATION" 10.1016-j.cell.2022.02.006.txt | head -20
```

```
192471 10.1016-j.cell.2022.02.006.txt
219:## QUANTIFICATION AND STATISTICAL ANALYSIS
221:## Behavioral analysis
227:## Videography analysis
237:## Extracellular recording analysis
253:## Coding direction analysis
267:## Statistics
```

**Agent calls Bash**

```bash
sed -n 219,275p paper/10.1016-j.cell.2022.02.006.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . venv/bin/activate && python - <<'EOF' 2>&1 | grep -v Warn
import json,remfile,h5py,pandas as pd,numpy as np
df=pd.DataFrame(json.load(open('survey.json')))
a={x['path']:x['asset_id'] for x in json.load(open('assets_0.220307.1320.json'))['results']}
# duplicate check HI159
for p in df[df.session=='HI159_090418'].path:
    h=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a[p]}/download/"),'r')
    print(p, h['units/spike_times'].shape, h['units/spike_times'][:5], h['general/session_id'][()], h['general/experiment_description'][()])
print(df[df.session=='HI159_090418'][['path','exp','nunits','ntr','size']])
# waveform widths on one ALM file
p=df[df.exp=='PT silencing'].path.iloc[0]
h=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a[p]}/download/"),'r')
for k in sorted(h['analysis'],key=lambda s:int(s[4:]))[:12]:
    w=h['analysis'][k]['data'][:]; t=h['analysis'][k]['timestamps'][:]; i=np.argmin(w); j=i+np.argmax(w[i:])
    print(k,h['analysis'][k].attrs['comments'], round((t[j]-t[i])*1e3,3), h['analysis'][k]['control'][:], h['analysis'][k]['electrodes'][:])
EOF
```

```
Wed Dec  9 06:01:47 UTC 2026
sub-HI159/sub-HI159_ecephys+ogen.nwb (371548,) [1.4722  7.363   6.29544 1.89624 2.62112] b'HI159_090418' b'hsyn PPN stim, condition 2\nbilateral'
sub-HI159/sub-HI159_ses-HI159-090418_ecephys+ogen.nwb (371548,) [1.4722  7.363   6.29544 1.89624 2.62112] b'HI159_090418' b'hsyn PPN stim, condition 2\nbilateral'
                                                  path  ...     size
214               sub-HI159/sub-HI159_ecephys+ogen.nwb  ...  6309876
216  sub-HI159/sub-HI159_ses-HI159-090418_ecephys+o...  ...  6309876

[2 rows x 5 columns]
unit1 cellType: regular spiking 0.88 [1] [1]
unit2 cellType: regular spiking 0.88 [2] [2]
unit3 cellType: regular spiking 0.92 [3] [3]
unit4 cellType: regular spiking 0.96 [4] [4]
unit5 cellType: regular spiking 0.52 [5] [5]
unit6 cellType: fast siking 0.12 [6] [6]
unit7 cellType: regular spiking 0.72 [7] [7]
unit8 cellType: regular spiking 0.8 [8] [8]
unit9 cellType: regular spiking 0.8 [9] [9]
unit10 cellType: regular spiking 0.92 [10] [10]
unit11 cellType: regular spiking 0.96 [11] [11]
unit12 cellType: regular spiking 0.92 [12] [12]
[... 1 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/inagaki-2022/inagaki.py",
 "content": "\"\"\"Loading and measures for Inagaki, Chen et al. (2022) on dandiset 000221.\n\nEvery file holds one session: a trial table whose times are relative to each trial's start\n(start_time and stop_time are all 0), spike times relative to the start of their trial with the\ntrial number of each spike (`units/trialsID`), a mean waveform per unit in `analysis/unit<k>`\n(25 kHz) and one row per unit in the electrodes table with the unit's estimated position.\n\nWhere parameters come from:\n- Putative pyramidal ALM cells, trough-to-peak spike width > 0.5 ms: STAR Methods, Extracellular\n  recording analysis, paragraph 2.\n- Selectivity, ranksum of spike counts in correct lick-right against lick-left trials in\n  (T_go - 0.6, T_go) and (T_go, T_go + 0.6), 40 trials of each subsampled: same section,\n  paragraphs 4 and 5 (claim fig1-selective-neurons).\n- Single-neuron latency, Poisson test of the rate after T_go against the 100 ms baseline, first\n  at alpha = 0.001 then the last crossing at alpha = 0.05: same section, paragraph 4. The counting\n  window is not stated; the claims file's opening comment names a 5 ms causal boxcar at 1 ms steps\n  (reading a, used here) and 1 ms bins (reading b). The search runs to T_go + 0.4 s (a standard\n  choice; the paper gives no end, and the 50 ms bound of the claims that use it lies well inside).\n- Modes: CD_delay over (T_go - 0.6, T_go), CD_response over (T_go, T_go + 0.4) orthogonalized to\n  CD_delay, D_go as the mean rate in (T_go, T_go + 0.1) minus (T_go - 0.1, T_go), D_ramp from\n  the 0.6 s before sample onset to the 0.1 s before T_go: Coding direction analysis, paragraph 1.\n- Session-based analysis (50% of unperturbed correct trials define the directions, the rest are\n  projected and normalized, neurons below 2 spikes/s excluded, sessions with fewer than 5 cells or\n  without selectivity before the Go cue excluded): paragraph 2.\n- Cell-pooled analysis (20 + 20 trials of each direction per cell, 10 ms causal boxcar, 5 SD then\n  2 SD latency): paragraph 3.\n- Hierarchical bootstrap (animals, then sessions, then trials, with replacement; 1000\n  iterations): Behavioral analysis, paragraph 2, and Statistics.\n- Time bins: 10 ms for session-based projections (a standard choice; every window the claims use\n  is a multiple of 10 ms) and 1 ms for latencies and the cell-pooled analysis.\n\"\"\"\nimport json\nimport urllib.request\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport h5py\nimport numpy as np\nimport pandas as pd\nimport remfile\nfrom scipy import stats\n\nDANDISET = \"000221\"\nVERSION = \"0.220307.1320\"\nAPI = \"https://api.dandiarchive.org/api\"\n\n# Go cue relative window kept for session-based analyses (s), 10 ms bins.\nWIN = (-1.4, 1.6)\nDT = 0.01\n# 1 ms window for latencies and cell-pooled projections (s).\nWIN1 = (-0.7, 0.5)\n\n\ndef list_assets():\n    url = f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000\"\n    out = []\n    while url:\n        with urllib.request.urlopen(url) as r:\n            d = json.load(r)\n        out += d[\"results\"]\n        url = d[\"next\"]\n    return pd.DataFrame(out)\n\n\ndef open_asset(asset_id):\n    url = f\"{API}/assets/{asset_id}/download/\"\n    for _ in range(4):\n        try:\n            return h5py.File(remfile.File(url), \"r\")\n        except Exception as err:  # network hiccup, retried\n            last = err\n    raise last\n\n\ndef _s(h, k):\n    v = h[k][()]\n    return v.decode().strip() if isinstance(v, bytes) else v\n\n\ndef read_meta(h):\n    e = h[\"general/extracellular_ephys/electrodes\"]\n    return dict(\n        session=_s(h, \"general/session_id\"),\n        experiment=_s(h, \"general/experiment_description\"),\n        subject=_s(h, \"general/subject/subject_id\"),\n        strain=_s(h, \"general/subject/strain\"),\n        location=\",\".join(sorted({x.decode() for x in e[\"location\"][:]})),\n        n_units=len(h[\"units/id\"]),\n        n_trials=len(h[\"intervals/trials/id\"]),\n    )\n\n\ndef read_trials(h):\n    t = h[\"intervals/trials\"]\n    df = pd.DataFrame({c: t[c][:] for c in t if c not in (\"id\",)})\n    df[\"ptype\"] = df.PhotostimulationType.astype(int)\n    df[\"right\"] = (df.HitR + df.ErrR + df.NoLickR) > 0\n    df[\"left\"] = (df.HitL + df.ErrL + df.NoLickL) > 0\n    df[\"hit\"] = (df.HitR + df.HitL) > 0\n    df[\"err\"] = (df.ErrR + df.ErrL) > 0\n    df[\"nolick\"] = (df.NoLickR + df.NoLickL) > 0\n    df[\"early\"] = df.LickEarly > 0\n    # Alignment time: the Go cue, or for Go cue omitted (1) and stimulation (2) trials the normal\n    # Go cue time T_delay + 1.2 s (STAR Methods, Behavioral analysis, paragraph 2).\n    df[\"t0\"] = np.where(df.ptype.isin([1, 2]), df.DelayOnset + 1.2, df.CueTime)\n    return df\n\n\ndef read_units(h):\n    \"\"\"Spike times per unit (relative to trial start), trial ids, waveform width, depth.\"\"\"\n    st = h[\"units/spike_times\"][:]\n    tid = h[\"units/trialsID\"][:].astype(int)\n    idx = h[\"units/spike_times_index\"][:]\n    ids = h[\"units/id\"][:]\n    e = h[\"general/extracellular_ephys/electrodes\"]\n    z = e[\"z\"][:]\n    x = e[\"x\"][:]\n    y = e[\"y\"][:]\n    width, ctype = {}, {}\n    for k in h[\"analysis\"]:\n        a = h[\"analysis\"][k]\n        uid = int(a[\"control\"][0])\n        w = a[\"data\"][:]\n        ts = a[\"timestamps\"][:]\n        i = int(np.argmin(w))\n        j = i + int(np.argmax(w[i:]))\n        width[uid] = (ts[j] - ts[i]) * 1e3\n        ctype[uid] = a.attrs.get(\"comments\", \"\")\n    units = []\n    start = 0\n    for n, uid in enumerate(ids):\n        stop = idx[n]\n        units.append(dict(uid=int(uid), t=st[start:stop], trial=tid[start:stop],\n                          width=width.get(int(uid), np.nan), ctype=ctype.get(int(uid), \"\"),\n                          x=x[n], y=y[n], z=z[n]))\n        start = stop\n    return units\n\n\ndef load_session(asset_id):\n    h = open_asset(asset_id)\n    return read_meta(h), read_trials(h), read_units(h)\n\n\ndef iter_sessions(asset_ids, workers=6):\n    \"\"\"Yield (asset_id, meta, trials, units) in the given order, reading ahead in threads.\"\"\"\n    with ThreadPoolExecutor(workers) as ex:\n        futs = [ex.submit(load_session, a) for a in asset_ids]\n        for a, f in zip(asset_ids, futs):\n            m, t, u = f.result()\n            yield a, m, t, u\n            f._result = None  # free memory once consumed\n\n\ndef trial_index(trials, unit):\n    \"\"\"Trial numbers in the file are 1-based row numbers of the trial table.\"\"\"\n    return unit[\"trial\"] - 1\n\n\ndef binned(trials, unit, win=WIN, dt=DT, align=\"t0\"):\n    \"\"\"Counts per trial and bin, aligned to `align` (trials x bins).\"\"\"\n    nb = int(round((win[1] - win[0]) / dt))\n    ti = trial_index(trials, unit)\n    rel = unit[\"t\"] - trials[align].values[ti]\n    ok = (rel >= win[0]) & (rel < win[1])\n    b = np.floor((rel[ok] - win[0]) / dt).astype(int)\n    b = np.clip(b, 0, nb - 1)\n    out = np.zeros((len(trials), nb), np.float32)\n    np.add.at(out, (ti[ok], b), 1)\n    return out\n\n\ndef counts_in(trials, unit, lo, hi, align=\"t0\"):\n    \"\"\"Spike count per trial in (align + lo, align + hi).\"\"\"\n    ti = trial_index(trials, unit)\n    rel = unit[\"t\"] - trials[align].values[ti]\n    ok = (rel > lo) & (rel < hi)\n    return np.bincount(ti[ok], minlength=len(trials)).astype(float)\n\n\ndef mean_rate(trials, unit, mask):\n    \"\"\"Mean rate over the whole trial (spikes per trial / trial length), on `mask` trials.\n    The trial length is taken as the last spike-time span of the session's trials (the files\n    give no stop times); the measure is used only for the 2 spikes/s exclusion.\"\"\"\n    ti = trial_index(trials, unit)\n    n = np.bincount(ti, minlength=len(trials))[mask]\n    return n.mean() / TRIAL_LEN\n\n\nTRIAL_LEN = None  # set per session by trial_length()\n\n\ndef trial_length(units):\n    m = [u[\"t\"].max() for u in units if len(u[\"t\"])]\n    return float(np.median(m)) if m else np.nan\n\n\ndef correct_unperturbed(trials):\n    return (trials.ptype == 0) & trials.hit & ~trials.early & (trials.GoodTrials > 0)\n\n\ndef first_lick_rel(trials):\n    return trials.FirstLick - trials.t0\n\n\n# ---------- single-neuron measures ----------\n\ndef selectivity_p(cR, cL):\n    if np.all(cR == cR[0]) and np.all(cL == cL[0]) and cR[0] == cL[0]:\n        return 1.0\n    return stats.ranksums(cR, cL).pvalue\n\n\ndef poisson_latency(binsR, binsL, smooth=5, base_ms=100, maxlag=400):\n    \"\"\"Latency (ms) and sign of the change after T_go for one neuron.\n\n    binsR, binsL: 1 ms counts (trials x bins) on the WIN1 grid. The counting window is a causal\n    boxcar of `smooth` ms summed over all trials (reading a of the claims file; smooth=1 gives\n    reading b). Returns (latency, +1/-1) or (nan, 0).\"\"\"\n    c = np.concatenate([binsR, binsL]).sum(0)\n    i0 = int(round(-WIN1[0] * 1000))\n    base = c[i0 - base_ms:i0].sum() / base_ms * smooth  # expected count per window\n    cs = np.convolve(c, np.ones(smooth))[: len(c)]\n    seg = cs[i0: i0 + maxlag]\n    if base <= 0:\n        hi1 = seg > 0\n        up1 = np.nonzero(stats.poisson.sf(seg - 1, max(base, 1e-9)) < 0.001)[0]\n    up_p = stats.poisson.sf(seg - 1, base)      # P(X >= x)\n    dn_p = stats.poisson.cdf(seg, base)         # P(X <= x)\n    sig1 = np.nonzero((up_p < 0.001) | (dn_p < 0.001))[0]\n    if len(sig1) == 0:\n        return np.nan, 0\n    k = sig1[0]\n    sign = 1 if up_p[k] < 0.001 else -1\n    p05 = up_p if sign > 0 else dn_p\n    s05 = p05[: k + 1] < 0.05\n    # last time in (T_go, T_p=0.001] at which the rate crosses the 0.05 level\n    cross = np.nonzero(s05 & ~np.r_[False, s05[:-1]])[0]\n    lat = cross[-1] + 1 if len(cross) else k + 1\n    return float(lat), sign\n\n\n# ---------- modes ----------\n\ndef unit_vec(v):\n    n = np.linalg.norm(v)\n    return v / n if n > 0 else v\n\n\ndef gram_schmidt(vs):\n    out = []\n    for v in vs:\n        w = v.copy()\n        for u in out:\n            w = w - (w @ u) * u\n        out.append(unit_vec(w))\n    return out\n\n\ndef tb(win=WIN, dt=DT):\n    nb = int(round((win[1] - win[0]) / dt))\n    return win[0] + dt * (np.arange(nb) + 0.5)\n\n\ndef wmask(t, lo, hi):\n    return (t > lo) & (t < hi)\n\n\n# ---------- hierarchical bootstrap ----------\n\ndef hboot(df, value, groups, stat, n=1000, rng=None):\n    \"\"\"Hierarchical bootstrap over mice, sessions of each mouse, then trials of each session.\n\n    df has columns mouse, session, `value` and the grouping column(s) used by `stat`, which takes\n    the resampled frame and returns a number. Resampling of trials is within each session and\n    within each level of `groups` (so each condition keeps its trials).\"\"\"\n    mice = df.mouse.unique()\n    by_m = {m: df[df.mouse == m].session.unique() for m in mice}\n    cells = {}\n    for (s, g), d in df.groupby([\"session\", groups]):\n        cells.setdefault(s, []).append(d)\n    out = np.empty(n)\n    for i in range(n):\n        parts = []\n        for m in rng.choice(mice, len(mice)):\n            ss = by_m[m]\n            for s in rng.choice(ss, len(ss)):\n                for d in cells.get(s, []):\n                    parts.append(d.iloc[rng.integers(0, len(d), len(d))])\n        out[i] = stat(pd.concat(parts))\n    return out\n\n\ndef hboot_fast(arrs, stat, n=1000, rng=None):\n    \"\"\"Hierarchical bootstrap on nested lists: arrs[mouse][session] = dict(cond -> 1-D array).\n\n    stat gets a dict(cond -> concatenated resampled array) and returns a number.\"\"\"\n    mice = list(arrs)\n    out = np.empty(n)\n    for i in range(n):\n        acc = {}\n        for mi in rng.integers(0, len(mice), len(mice)):\n            sess = arrs[mice[mi]]\n            for si in rng.integers(0, len(sess), len(sess)):\n                for c, v in sess[si].items():\n                    if len(v):\n                        acc.setdefault(c, []).append(v[rng.integers(0, len(v), len(v))])\n        out[i] = stat({c: np.concatenate(v) for c, v in acc.items()})\n    return out\n\n\ndef auc(pos, neg):\n    \"\"\"Area under the ROC curve, P(pos > neg) + 0.5 P(tie).\"\"\"\n    pos = np.asarray(pos)\n    neg = np.asarray(neg)\n    if len(pos) == 0 or len(neg) == 0:\n        return np.nan\n    r = stats.rankdata(np.r_[pos, neg])\n    return (r[: len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))\n"
}
```

```
File created successfully at: entries/inagaki-2022/inagaki.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/inagaki-2022 && python - <<'EOF'
s=open('inagaki.py').read()
s=s.replace('''    if base <= 0:
        hi1 = seg > 0
        up1 = np.nonzero(stats.poisson.sf(seg - 1, max(base, 1e-9)) < 0.001)[0]
''','''    base = max(base, 1e-6)
''')
s=s.replace('''def mean_rate(trials, unit, mask):
    """Mean rate over the whole trial (spikes per trial / trial length), on `mask` trials.
    The trial length is taken as the last spike-time span of the session's trials (the files
    give no stop times); the measure is used only for the 2 spikes/s exclusion."""
    ti = trial_index(trials, unit)
    n = np.bincount(ti, minlength=len(trials))[mask]
    return n.mean() / TRIAL_LEN


TRIAL_LEN = None  # set per session by trial_length()


def trial_length(units):
    m = [u["t"].max() for u in units if len(u["t"])]
    return float(np.median(m)) if m else np.nan
''','''def mean_rate(trials, unit, mask, trial_len):
    """Mean rate over the whole trial on `mask` trials: spikes per trial / trial length. The files
    give no trial stop times; the length is the session's longest spike time (an assumption for
    the 2 spikes/s exclusion, whose period the paper does not state)."""
    ti = trial_index(trials, unit)
    n = np.bincount(ti, minlength=len(trials))[mask.values if hasattr(mask, "values") else mask]
    return n.mean() / trial_len


def trial_length(units):
    m = [u["t"].max() for u in units if len(u["t"])]
    return float(np.max(m)) if m else np.nan
''')
open('inagaki.py','w').write(s)
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cat >> inagaki.py <<'EOF'


# ---------- per-session processing of ALM sessions ----------

SEL_SEEDS = 5  # the claim's seed and the seed + 1000, 2000, 3000, 4000


def process_alm_session(meta, trials, units, seeds):
    """Reduce one ALM session to what the claims use.

    seeds: dict with the claim seeds used inside the loop, keys 'sel' (fig1-selective-neurons),
    'pool' (fig1f-selectivity-explained) and 'sess' (session-based split, the seed of the first
    session-based claim, figs1h-mode-angles). Each call makes its own generators from
    seed + crc of the session id, so that sessions do not depend on their order."""
    import zlib
    sid = meta["session"]
    off = zlib.crc32(sid.encode())
    good = trials.GoodTrials > 0
    cu = correct_unperturbed(trials)
    R = (cu & trials.right).values
    L = (cu & trials.left).values
    tlen = trial_length(units)
    t10 = tb()
    rows, pooled = [], []
    B10 = []
    for u in units:
        r = dict(session=sid, mouse=meta["subject"], experiment=meta["experiment"],
                 uid=u["uid"], width=u["width"], ctype=u["ctype"], z=u["z"],
                 rate=mean_rate(trials, u, good, tlen), nR=int(R.sum()), nL=int(L.sum()))
        r["pyr"] = r["width"] > 0.5
        cdel = counts_in(trials, u, -0.6, 0.0)
        cres = counts_in(trials, u, 0.0, 0.6)
        # selectivity with 40 trials of each direction subsampled, five seeds
        if R.sum() >= 40 and L.sum() >= 40:
            iR, iL = np.nonzero(R)[0], np.nonzero(L)[0]
            for k in range(SEL_SEEDS):
                g = np.random.default_rng(seeds["sel"] + 1000 * k + off + u["uid"])
                sR = g.choice(iR, 40, replace=False)
                sL = g.choice(iL, 40, replace=False)
                r[f"pdel{k}"] = selectivity_p(cdel[sR], cdel[sL])
                r[f"pres{k}"] = selectivity_p(cres[sR], cres[sL])
                r[f"sdel{k}"] = np.sign(cdel[sR].mean() - cdel[sL].mean())
                r[f"sres{k}"] = np.sign(cres[sR].mean() - cres[sL].mean())
                if k == 0:
                    # Figure S1D windows: last 600 ms of delay, first 400 ms of response
                    c4 = counts_in(trials, u, 0.0, 0.4)
                    r["sres04"] = np.sign(c4[sR].mean() - c4[sL].mean())
                    b1 = binned(trials, u, WIN1, 0.001)
                    r["lat5"], r["latsign5"] = poisson_latency(b1[sR], b1[sL], 5)
                    r["lat1"], r["latsign1"] = poisson_latency(b1[sR], b1[sL], 1)
            # cell-pooled: 20 + 20 trials of each direction (fig1f), claim seed
            g = np.random.default_rng(seeds["pool"] + off + u["uid"])
            sR = g.choice(np.nonzero(R)[0], 40, replace=False)
            sL = g.choice(np.nonzero(L)[0], 40, replace=False)
            b1 = binned(trials, u, WIN1, 0.001) * 1000.0
            pre = counts_in(trials, u, -0.6, 0.0, align="SampleOnset") / 0.6
            sets = [sR[:20], sL[:20], sR[20:], sL[20:], sR, sL]
            pooled.append(dict(session=sid, mouse=meta["subject"], uid=u["uid"], pyr=r["pyr"],
                               psth=np.stack([b1[s].mean(0) for s in sets]).astype(np.float32),
                               base=np.array([pre[s].mean() for s in sets], np.float32)))
        b10 = binned(trials, u) / DT
        r["psthR10"] = b10[R].mean(0) if R.any() else np.full(len(t10), np.nan)
        r["psthL10"] = b10[L].mean(0) if L.any() else np.full(len(t10), np.nan)
        B10.append(b10)
        rows.append(r)
    sess = session_modes(meta, trials, rows, B10, seeds["sess"] + off)
    return rows, pooled, sess


def session_modes(meta, trials, rows, B10, seed):
    """Session-based modes: 50% of unperturbed correct trials of each direction define the
    directions, every other trial is projected; projections normalized as in the Methods."""
    t = tb()
    cu = correct_unperturbed(trials).values
    R = cu & trials.right.values
    L = cu & trials.left.values
    keep = [i for i, r in enumerate(rows) if r["pyr"] and r["rate"] >= 2]
    out = dict(session=meta["session"], mouse=meta["subject"], experiment=meta["experiment"],
               n_cells=len(keep), nR=int(R.sum()), nL=int(L.sum()))
    if len(keep) < 1 or R.sum() < 4 or L.sum() < 4:
        out["ok"] = False
        return out
    X = np.stack([B10[i] for i in keep], axis=2)  # trials x bins x cells
    g = np.random.default_rng(seed)
    iR, iL = np.nonzero(R)[0], np.nonzero(L)[0]
    dR = g.choice(iR, len(iR) // 2, replace=False)
    dL = g.choice(iL, len(iL) // 2, replace=False)
    define = np.zeros(len(trials), bool)
    define[dR] = True
    define[dL] = True
    mR, mL = X[dR].mean(0), X[dL].mean(0)
    w = mR - mL
    cdd_raw = w[wmask(t, -0.6, 0)].mean(0)
    cdr_raw = w[wmask(t, 0, 0.4)].mean(0)
    m = (mR + mL) / 2
    dgo = unit_vec(m[wmask(t, 0, 0.1)].mean(0) - m[wmask(t, -0.1, 0)].mean(0))
    cdd = unit_vec(cdd_raw)
    cdr = gram_schmidt([cdd, unit_vec(cdr_raw)])[1]
    out["angles"] = dict(
        dd_dr=np.arccos(np.clip(unit_vec(cdd_raw) @ unit_vec(cdr_raw), -1, 1)),
        go_dd=np.arccos(np.clip(dgo @ unit_vec(cdd_raw), -1, 1)),
        go_dr=np.arccos(np.clip(dgo @ unit_vec(cdr_raw), -1, 1)))
    P = np.stack([X @ cdd, X @ cdr, X @ dgo], axis=2)  # trials x bins x 3
    held = ~define
    hR, hL = held & R, held & L
    pre1, post1, post4 = wmask(t, -0.1, 0), wmask(t, 0, 0.1), wmask(t, 0, 0.4)
    # normalization from held-out unperturbed correct trials
    a0 = P[hL][:, pre1, 0].mean()
    a1 = P[hR][:, pre1, 0].mean()
    b0 = P[hL][:, post4, 1].mean()
    b1 = P[hR][:, post4, 1].mean()
    hc = hR | hL
    c0 = P[hc][:, pre1, 2].mean()
    c1 = P[hc][:, post1, 2].mean()
    N = np.empty_like(P)
    N[..., 0] = (P[..., 0] - a0) / (a1 - a0)
    N[..., 1] = (P[..., 1] - b0) / (b1 - b0)
    N[..., 2] = (P[..., 2] - c0) / (c1 - c0)
    # inclusion: (a) ranksum of held-out CD_delay projections in (T_go - 0.1, T_go);
    # (b) at least one neuron selective in that window (ranksum on all correct trials)
    pa = stats.ranksums(P[hR][:, pre1, 0].mean(1), P[hL][:, pre1, 0].mean(1)).pvalue
    cnt = X[:, pre1, :].sum(1)
    pb = min(selectivity_p(cnt[R, j], cnt[L, j]) for j in range(X.shape[2]))
    out.update(ok=True, p_incl_a=pa, p_incl_b=pb, held=held, proj=N.astype(np.float32),
               trials=trials.reset_index(drop=True), define=define)
    # pooled-across-sessions cell-level means for figs2g / figs6k
    out["X_means"] = None
    return out
EOF
date -u
```

```
Wed Dec  9 06:03:18 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'EOF'
s=open('inagaki.py').read()
s=s.replace('''    t10 = tb()
    rows, pooled = [], []
    B10 = []
    for u in units:''','''    t10 = tb()
    rows, pooled = [], []
    B10 = []
    # session split for the session-based analysis, made before the units are read
    g = np.random.default_rng(seeds["sess"] + off)
    iR, iL = np.nonzero(R)[0], np.nonzero(L)[0]
    define = np.zeros(len(trials), bool)
    define[g.choice(iR, len(iR) // 2, replace=False)] = True
    define[g.choice(iL, len(iL) // 2, replace=False)] = True
    ne = (~trials.early & good).values
    groups = {"defR": define & R, "defL": define & L}
    for k in sorted(trials.ptype.unique()):
        for side, sm in (("R", trials.right.values), ("L", trials.left.values)):
            groups[f"p{k}{side}"] = ne & (trials.ptype.values == k) & sm & ~define
            groups[f"p{k}{side}hit"] = groups[f"p{k}{side}"] & trials.hit.values
    for u in units:''')
s=s.replace('''        b10 = binned(trials, u) / DT
        r["psthR10"]''','''        b10 = binned(trials, u) / DT
        r["cond"] = {k: b10[m].mean(0).astype(np.float32) for k, m in groups.items() if m.any()}
        r["ncond"] = {k: int(m.sum()) for k, m in groups.items()}
        # control against each manipulation, all outcomes pooled, early-lick trials excluded
        c0 = ne & (trials.ptype.values == 0)
        gr = counts_in(trials, u, 0.0, 0.1) - counts_in(trials, u, -0.1, 0.0)
        r["go_resp"] = {}
        for k in sorted(trials.ptype.unique()):
            ck = ne & (trials.ptype.values == k)
            r["go_resp"][int(k)] = gr[ck].mean() / 0.1
            if k in (0,):
                continue
            for lo, hi in ((0.0, 1.0), (0.0, 0.6), (-0.6, 0.0), (-0.6, 0.6)):
                c = counts_in(trials, u, lo, hi)
                r[f"p{k}_{lo}_{hi}"] = selectivity_p(c[c0], c[ck])
                r[f"d{k}_{lo}_{hi}"] = np.sign(c[ck].mean() - c[c0].mean())
                for side, sm in (("R", trials.right.values), ("L", trials.left.values)):
                    r[f"p{k}{side}_{lo}_{hi}"] = selectivity_p(c[c0 & sm], c[ck & sm])
                    r[f"d{k}{side}_{lo}_{hi}"] = np.sign(c[ck & sm].mean() - c[c0 & sm].mean())
        r["psthR10"]''')
s=s.replace('''    sess = session_modes(meta, trials, rows, B10, seeds["sess"] + off)''','''    sess = session_modes(meta, trials, rows, B10, define)''')
s=s.replace('''def session_modes(meta, trials, rows, B10, seed):''','''def session_modes(meta, trials, rows, B10, define):''')
s=s.replace('''    X = np.stack([B10[i] for i in keep], axis=2)  # trials x bins x cells
    g = np.random.default_rng(seed)
    iR, iL = np.nonzero(R)[0], np.nonzero(L)[0]
    dR = g.choice(iR, len(iR) // 2, replace=False)
    dL = g.choice(iL, len(iL) // 2, replace=False)
    define = np.zeros(len(trials), bool)
    define[dR] = True
    define[dL] = True
    mR, mL''','''    X = np.stack([B10[i] for i in keep], axis=2)  # trials x bins x cells
    dR, dL = np.nonzero(define & R)[0], np.nonzero(define & L)[0]
    mR, mL''')
s=s.replace('''    # pooled-across-sessions cell-level means for figs2g / figs6k
    out["X_means"] = None
    return out''','''    out["dirs"] = np.stack([cdd, cdr, dgo]).astype(np.float32)
    return out''')
open('inagaki.py','w').write(s)
EOF
cd $TMPDIR && . venv/bin/activate && cd - >/dev/null && python - <<'EOF' 2>&1 | grep -v Warn
import sys,time,resource; sys.path.insert(0,'.')
import inagaki as ig, numpy as np, pandas as pd
A=ig.list_assets(); print(len(A))
p=[x for x in A.path if 'SC009' in x][:2]
ids=A.set_index('path').loc[p].asset_id.tolist()
t0=time.time()
for a,m,t,u in ig.iter_sessions(ids):
    rows,pooled,sess=ig.process_alm_session(m,t,u,dict(sel=1,pool=2,sess=3))
    print(m, len(rows), len(pooled), sess['ok'], sess.get('p_incl_a'), sess.get('p_incl_b'), sess.get('angles'))
    d=pd.DataFrame(rows); print(d[['width','ctype','z','rate','pyr','pdel0','pres0','lat5','latsign5','lat1','p7_0.0_1.0','d7_0.0_1.0']].head(10))
print(time.time()-t0, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
EOF
```

```
263
{'session': 'SC009_112918', 'experiment': 'PT silencing', 'subject': 'SC009', 'strain': 'C57Bl/6J', 'location': 'ALM', 'n_units': 14, 'n_trials': 290} 14 14 True 0.27314969355562935 0.0002849340960264831 {'dd_dr': np.float32(0.8791338), 'go_dd': np.float32(1.0382323), 'go_dr': np.float32(1.8732324)}
   width                      ctype  ...    p7_0.0_1.0  d7_0.0_1.0
0   0.88  cellType: regular spiking  ...  1.789206e-02        -1.0
1   0.88  cellType: regular spiking  ...  6.586614e-01        -1.0
2   0.92  cellType: regular spiking  ...  3.628068e-01         1.0
3   0.96  cellType: regular spiking  ...  6.976505e-02        -1.0
4   0.52  cellType: regular spiking  ...  6.271274e-05        -1.0
5   0.12      cellType: fast siking  ...  3.443543e-02        -1.0
6   0.72  cellType: regular spiking  ...  1.455719e-08         1.0
7   0.80  cellType: regular spiking  ...  8.493453e-03        -1.0
8   0.80  cellType: regular spiking  ...  3.975671e-01        -1.0
9   0.92  cellType: regular spiking  ...  1.023737e-05         1.0

[10 rows x 12 columns]
{'session': 'SC009_112118', 'experiment': 'PT silencing', 'subject': 'SC009', 'strain': 'C57Bl/6J', 'location': 'ALM', 'n_units': 28, 'n_trials': 471} 28 28 True 0.7044582813447953 0.005997192222971092 {'dd_dr': np.float32(0.74771476), 'go_dd': np.float32(2.8637419), 'go_dr': np.float32(2.605589)}
   width                      ctype  ...  p7_0.0_1.0  d7_0.0_1.0
0   0.72  cellType: regular spiking  ...    0.254600         1.0
1   0.68  cellType: regular spiking  ...    0.544835        -1.0
2   0.84  cellType: regular spiking  ...    0.132873        -1.0
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
s=open('inagaki.py').read()
s=s.replace('''    df["early"] = df.LickEarly > 0
''','''    # Early lick. In Go cue omitted (1) and stimulation (2) trials the files flag licks after the
    # stimulation as LickEarly too (they precede the delayed Go cue), so for these trials an early
    # lick is a first lick before the normal Go cue time, T_delay + 1.2 s (the window of
    # Behavioral analysis, paragraph 2).
    fl = df.FirstLick - df.DelayOnset
    df["early"] = np.where(df.PhotostimulationType.isin([1, 2]), fl < 1.2, df.LickEarly > 0)
    # first lick in (T_delay + 1.2, T_delay + 1.8): a stimulation-triggered lick in type 2 trials
    df["lick_stimwin"] = (fl >= 1.2) & (fl < 1.8)
''')
s=s.replace('''            groups[f"p{k}{side}hit"] = groups[f"p{k}{side}"] & trials.hit.values
''','''            groups[f"p{k}{side}hit"] = groups[f"p{k}{side}"] & trials.hit.values
            if k == 2:
                groups[f"p{k}{side}lick"] = groups[f"p{k}{side}"] & trials.lick_stimwin.values
                groups[f"p{k}{side}nolick"] = groups[f"p{k}{side}"] & ~trials.lick_stimwin.values
''')
s=s.replace('''        b10 = binned(trials, u) / DT
        r["cond"]''','''        # latency on all unperturbed correct trials (for cells of sessions with < 40 trials)
        b1 = binned(trials, u, WIN1, 0.001)
        r["latall5"], r["latallsign5"] = poisson_latency(b1[R], b1[L], 5)
        b10 = binned(trials, u) / DT
        r["cond"]''')
open('inagaki.py','w').write(s)
EOF
grep -n "lick_stimwin\|latall" inagaki.py | head
```

```
108:    df["lick_stimwin"] = (fl >= 1.2) & (fl < 1.8)
359:                groups[f"p{k}{side}lick"] = groups[f"p{k}{side}"] & trials.lick_stimwin.values
360:                groups[f"p{k}{side}nolick"] = groups[f"p{k}{side}"] & ~trials.lick_stimwin.values
398:        r["latall5"], r["latallsign5"] = poisson_latency(b1[R], b1[L], 5)
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb && cat > $TMPDIR/nb/part1.py <<'EOF'
# %% md
# # Reproducing Inagaki, Chen et al. (2022) from dandiset 000221
#
# HEADER_PLACEHOLDER

# %%
import os, sys, time, zlib, resource, collections
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt
import inagaki as ig

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
KEY = "inagaki-2022"
T_START = time.time()


def seed(claim):
    return zlib.crc32(f"{KEY}/{claim}".encode())


def rng(claim, k=0):
    """The claim's generator; k = 1..4 give the seed + 1000 k variants."""
    return np.random.default_rng(seed(claim) + 1000 * k)


print("dandiset", ig.DANDISET, "version", ig.VERSION)

# %% md
# ## Files and sessions
#
# Each file's metadata and trial table are read (the trial tables are small). Spikes are read
# below for the ALM sessions only.

# %%
assets = ig.list_assets()


def read_meta_trials(aid):
    h = ig.open_asset(aid)
    m = ig.read_meta(h)
    t = ig.read_trials(h)
    return m, t


from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(12) as ex:
    got = list(ex.map(read_meta_trials, assets.asset_id))
meta = pd.DataFrame([m for m, _ in got])
meta["path"] = assets.path.values
meta["asset_id"] = assets.asset_id.values
TR = {p: t for p, (_, t) in zip(assets.path, got)}
meta["exp"] = meta.experiment.str.replace("\n", " ")
print(len(meta), "files")

# %% tags=["finding-duplicate-session"]
# Two files hold the same session: same session id, same spike times and trials.
import h5py
dup = meta[meta.session.duplicated(keep=False)]
print(dup[["path", "session", "exp", "n_units", "n_trials"]].to_string())
hs = [ig.open_asset(a) for a in dup.asset_id]
st = [h["units/spike_times"][:] for h in hs]
print("spike counts", [len(s) for s in st], "identical spike times:", all(np.array_equal(st[0], s) for s in st[1:]))
tt = [h["intervals/trials/CueTime"][:] for h in hs]
print("identical Go cue times:", all(np.array_equal(tt[0], s) for s in tt[1:]))

# %%
# Count each recording once: keep the file whose name carries the session.
meta = meta[~(meta.session.duplicated(keep=False) & ~meta.path.str.contains("_ses-"))].reset_index(drop=True)
print(len(meta), "sessions after removing the duplicate")

# %% tags=["sanity"]
print("Sessions, mice and units by experiment and recording location")
print(meta.groupby(["exp", "location"]).agg(sessions=("session", "size"), mice=("subject", "nunique"),
                                             units=("n_units", "sum"), trials=("n_trials", "sum")))
print("\nStrains:", meta.strain.value_counts().to_dict())
alltr = pd.concat([TR[p].assign(path=p) for p in meta.path])
alltr = alltr.merge(meta[["path", "exp", "location", "subject", "session"]], on="path")
print("\nTrials by experiment and PhotostimulationType")
print(pd.crosstab(alltr.exp, alltr.ptype))
print("\nGoodTrials == 0:", int((alltr.GoodTrials == 0).sum()), "of", len(alltr))
gd = (alltr.CueTime - alltr.DelayOnset)
print("\nGo cue minus delay onset (s), non-early-lick trials, by type")
print(gd[~alltr.LickEarly.astype(bool)].groupby(alltr.ptype).describe()[["count", "min", "50%", "max"]])
print("\nSample onset (s from trial start): ", alltr.SampleOnset.describe()[["min", "50%", "max"]].round(3).to_dict())
print("Delay minus sample onset (s): ", (alltr.DelayOnset - alltr.SampleOnset).describe()[["min", "50%", "max"]].round(3).to_dict())
outc = alltr[["HitR", "HitL", "ErrR", "ErrL", "NoLickR", "NoLickL"]].sum(1) + alltr.LickEarly
print("Trials with exactly one outcome flag or an early lick:", int((outc >= 1).sum()), "of", len(alltr),
      "; with two or more:", int((alltr[["HitR", "HitL", "ErrR", "ErrL", "NoLickR", "NoLickL"]].sum(1) > 1).sum()))
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/part2.py <<'EOF'
# %% tags=["finding-stimulation-lick-direction"]
# In stimulation (type 2) and Go cue omitted (type 1) trials, a first lick in the 0.6 s after
# the normal Go cue time is flagged LickEarly and carries no outcome, so its direction is lost.
t12 = alltr[alltr.ptype.isin([1, 2])].copy()
t12["fl"] = t12.FirstLick - t12.DelayOnset
w = (t12.fl >= 1.2) & (t12.fl < 1.8)
flags = t12[["HitR", "HitL", "ErrR", "ErrL", "NoLickR", "NoLickL"]].sum(1)
print(pd.crosstab([t12.ptype, w.rename("first lick in (Td+1.2, Td+1.8)")],
                  [t12.LickEarly.rename("LickEarly"), (flags > 0).rename("has outcome")]))

# %% tags=["finding-unit-locations"]
# The electrodes table holds one row per unit, its estimated position. z is described as depth
# in mm but holds values of hundreds to thousands; x and y are described as mm from Bregma but
# subcortical sessions hold values near 8000-10500 and 4000-5500; there is no per-unit brain area.
rows = []
for p in meta[meta.location != "ALM"].path.tolist()[:0] + meta.path.tolist():
    pass
def elec(aid):
    h = ig.open_asset(aid)
    e = h["general/extracellular_ephys/electrodes"]
    return {c: e[c][:] for c in ("x", "y", "z", "location")}, {c: e[c].attrs.get("description") for c in ("x", "y", "z", "location")}
with ThreadPoolExecutor(12) as ex:
    E = list(ex.map(elec, meta.asset_id))
desc = E[0][1]
print(desc)
ed = pd.DataFrame([dict(loc=meta.location[i], x_min=np.nanmin(e["x"]) if np.isfinite(e["x"]).any() else np.nan,
                        x_max=np.nanmax(e["x"]) if np.isfinite(e["x"]).any() else np.nan,
                        y_min=np.nanmin(e["y"]) if np.isfinite(e["y"]).any() else np.nan,
                        z_min=np.nanmin(e["z"]) if np.isfinite(e["z"]).any() else np.nan,
                        z_max=np.nanmax(e["z"]) if np.isfinite(e["z"]).any() else np.nan,
                        all_nan=not np.isfinite(e["z"]).any(),
                        labels=",".join(sorted({x.decode() for x in e["location"]})))
                   for i, (e, _) in enumerate(E)])
print(ed.groupby("loc").agg(sessions=("loc", "size"), x_min=("x_min", "min"), x_max=("x_max", "max"),
                            y_min=("y_min", "min"), z_min=("z_min", "min"), z_max=("z_max", "max"),
                            sessions_all_nan=("all_nan", "sum"), labels=("labels", lambda s: sorted(set(s)))))

# %% md
# ## ALM spikes
#
# Every ALM session is read once and reduced to per-unit measures, per-cell mean rates for the
# cell-pooled analysis and per-trial projections for the session-based analysis
# (`ig.process_alm_session`). The random draws inside use the seeds of
# fig1-selective-neurons (40-trial subsamples, five seeds), fig1f-selectivity-explained
# (20 + 20 trial split per cell) and figs1h-mode-angles (the 50% split of each session).

# %%
alm = meta[meta.location == "ALM"].sort_values("path").reset_index(drop=True)
SUBSET = int(os.environ.get("INAGAKI_SUBSET", "0"))
if SUBSET:
    alm = alm.groupby("exp").head(SUBSET).reset_index(drop=True)
seeds = dict(sel=seed("fig1-selective-neurons"), pool=seed("fig1f-selectivity-explained"),
             sess=seed("figs1h-mode-angles"))
U, POOL, SESS = [], [], []
t0 = time.time()
for aid, m, t, u in ig.iter_sessions(alm.asset_id.tolist()):
    rows, pooled, sess = ig.process_alm_session(m, t, u, seeds)
    U += rows
    POOL += pooled
    SESS.append(sess)
U = pd.DataFrame(U).merge(alm[["session", "exp"]], on="session")
print(len(alm), "ALM sessions,", len(U), "units, read in", round(time.time() - t0), "s; peak memory",
      round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 2), "GB")

# %% tags=["sanity"]
print("ALM units by experiment: units, putative pyramidal (width > 0.5 ms), mice")
print(U.groupby("exp").agg(units=("uid", "size"), pyramidal=("pyr", "sum"), mice=("mouse", "nunique"),
                           sessions=("session", "nunique")))
print("\nSpike width (ms) range", U.width.min(), U.width.max())
print("Width against the files' cell-type comment (counts):")
print(pd.crosstab(U.ctype, pd.cut(U.width, [0, 0.35, 0.5, 2])))
print("\nUnit depth z (as stored), ALM:", U.z.describe()[["min", "50%", "max"]].round(1).to_dict())
print("Mean rate over the trial (spikes/s):", U.rate.describe()[["min", "50%", "max"]].round(2).to_dict(),
      "; below 2 spikes/s:", int((U.rate < 2).sum()))

# %% tags=["sanity"]
# Clock check. Spike times and the trial table share one clock if ALM activity changes at the
# Go cue and not at a shifted time: population rate change, 100 ms after minus 100 ms before
# the Go cue, against the same measure 0.5 s earlier (inside the delay) and 0.5 s later; and the
# lick direction decoded from the population rate (correct trials, 0.1 s bins, cross-validated)
# is at chance before the sample onset and above chance in the response epoch.
tt = ig.tb()
def pop_change(lag):
    out = []
    for s in SESS:
        if not s.get("ok"):
            continue
        su = U[U.session == s["session"]]
        pr = np.nanmean(np.stack(su.psthR10.values) + np.stack(su.psthL10.values), 0) / 2
        out.append(pr[ig.wmask(tt, lag, lag + 0.1)].mean() - pr[ig.wmask(tt, lag - 0.1, lag)].mean())
    return np.array(out)
for lag in (-0.5, 0.0, 0.5):
    c = pop_change(lag)
    print(f"change at Go cue {lag:+.1f} s: median {np.median(c):.2f} spikes/s, sessions with increase {np.mean(c > 0):.2f} (n = {len(c)})")
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python - <<'EOF'
s=open('part2.py').read()
s=s.replace('''rows = []
for p in meta[meta.location != "ALM"].path.tolist()[:0] + meta.path.tolist():
    pass
''','')
s=s.replace('''# the Go cue, against the same measure 0.5 s earlier (inside the delay) and 0.5 s later; and the
# lick direction decoded from the population rate (correct trials, 0.1 s bins, cross-validated)
# is at chance before the sample onset and above chance in the response epoch.''','''# the Go cue, against the same measure 0.5 s earlier (inside the delay) and 0.5 s later.''')
open('part2.py','w').write(s)
EOF
cat > $TMPDIR/nb/build.py <<'EOF'
import nbformat, re, sys
parts=sys.argv[2:]
src="\n".join(open(p).read() for p in parts)
cells=[]
for block in re.split(r'^# %%', src, flags=re.M)[1:]:
    head, _, body = block.partition("\n")
    tags = re.findall(r'tags=\[(.*?)\]', head)
    tags = [t.strip().strip('"') for t in tags[0].split(",")] if tags else []
    body = body.strip("\n")
    if head.strip().startswith("md"):
        body = "\n".join(l[2:] if l.startswith("# ") else l.lstrip("#") for l in body.splitlines())
        c = nbformat.v4.new_markdown_cell(body)
    else:
        c = nbformat.v4.new_code_cell(body)
    if tags: c.metadata["tags"] = tags
    cells.append(c)
nb = nbformat.v4.new_notebook(cells=cells)
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbformat.write(nb, sys.argv[1])
print(len(cells), "cells")
EOF
cd $TMPDIR && . venv/bin/activate && uv pip install -q nbformat nbclient ipykernel 2>&1|tail -1; cat nb/part1.py nb/part2.py | grep -v "^# %%" > nb/dev.py; cd entries/inagaki-2022 && INAGAKI_SUBSET=2 timeout 1200 python -i $TMPDIR/nb/dev.py < /dev/null 2>&1 | grep -v Warn | tail -80
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/dev.py", line 10, in <module>
    import inagaki as ig
ModuleNotFoundError: No module named 'inagaki'
>>>
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && cat $TMPDIR/nb/part1.py $TMPDIR/nb/part2.py > $TMPDIR/nb/dev.py; time INAGAKI_SUBSET=2 PYTHONPATH=. python $TMPDIR/nb/dev.py 2>&1 | grep -v Warn | tail -90
```

```
path       session                                   exp  n_units  n_trials
214                   sub-HI159/sub-HI159_ecephys+ogen.nwb  HI159_090418  hsyn PPN stim, condition 2 bilateral       28       487
216  sub-HI159/sub-HI159_ses-HI159-090418_ecephys+ogen.nwb  HI159_090418  hsyn PPN stim, condition 2 bilateral       28       487
spike counts [371548, 371548] identical spike times: True
identical Go cue times: True
262 sessions after removing the duplicate
Sessions, mice and units by experiment and recording location
                                                sessions  mice  units  trials
exp                                   location                               
CamKII GtACR                          ALM             20     4    765    7536
                                      MB              15     4    357    4479
Chat GtACR                            ALM              8     2    251    3156
PPN recording                         MB              26     4    520   10144
PT silencing                          ALM             32     4   1093   14999
SC recording                          SC              50     7   1353   25791
hsyn GtACR                            ALM             23     4    846    9971
                                      MB              11     3    212    2966
hsyn PPN stim, condition 2 bilateral  ALM             66    16   2206   27725
hsyn PPN stim, condition 2 unilateral ALM             11     3    365    4642

[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/nb && python - <<'EOF'
s=open('part1.py').read()
s=s.replace('''def read_meta_trials(aid):
    h = ig.open_asset(aid)
    m = ig.read_meta(h)
    t = ig.read_trials(h)
    return m, t


from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(12) as ex:
    got = list(ex.map(read_meta_trials, assets.asset_id))
meta = pd.DataFrame([m for m, _ in got])''','''def read_meta_trials(aid):
    h = ig.open_asset(aid)
    m = ig.read_meta(h)
    t = ig.read_trials(h)
    e = h["general/extracellular_ephys/electrodes"]
    m["elec"] = {c: e[c][:] for c in ("x", "y", "z", "location")}
    m["elec_desc"] = {c: e[c].attrs.get("description") for c in ("x", "y", "z", "location")}
    return m, t


from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(24) as ex:
    got = list(ex.map(read_meta_trials, assets.asset_id))
meta = pd.DataFrame([m for m, _ in got])''')
open('part1.py','w').write(s)
s=open('part2.py').read()
s=s.replace('''def elec(aid):
    h = ig.open_asset(aid)
    e = h["general/extracellular_ephys/electrodes"]
    return {c: e[c][:] for c in ("x", "y", "z", "location")}, {c: e[c].attrs.get("description") for c in ("x", "y", "z", "location")}
with ThreadPoolExecutor(12) as ex:
    E = list(ex.map(elec, meta.asset_id))
desc = E[0][1]
print(desc)''','''E = list(zip(meta.elec, meta.elec_desc))
print(E[0][1])''')
open('part2.py','w').write(s)
EOF
cd entries/inagaki-2022 && python - <<'EOF'
s=open('inagaki.py').read()
s=s.replace('''def mean_rate(trials, unit, mask, trial_len):
    """Mean rate over the whole trial on `mask` trials: spikes per trial / trial length. The files
    give no trial stop times; the length is the session's longest spike time (an assumption for
    the 2 spikes/s exclusion, whose period the paper does not state)."""
    ti = trial_index(trials, unit)
    n = np.bincount(ti, minlength=len(trials))[mask.values if hasattr(mask, "values") else mask]
    return n.mean() / trial_len''','''def mean_rate(trials, unit, mask, trial_len=None):
    """Mean rate over the task epochs, from 3.0 s before to 1.5 s after the Go cue (sample,
    delay and response), on `mask` trials. The paper does not say over which period the 2
    spikes/s exclusion is computed, and the files give no trial stop times; this window is an
    assumption."""
    c = counts_in(trials, unit, -3.0, 1.5)
    m = mask.values if hasattr(mask, "values") else mask
    return c[m].mean() / 4.5''')
open('inagaki.py','w').write(s)
EOF
```

```
Wed Dec  9 06:12:22 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/part3.py <<'EOF'
# %% md
# ## Figure 1: ALM selectivity and modes
#
# ### fig1-selective-neurons
# > Of 5136 putative pyramidal ALM neurons, 1926 are selective for lick direction during the delay
# > epoch and 2641 during the response epoch.
#
# Pool: putative pyramidal ALM units (width > 0.5 ms) with at least 40 unperturbed correct trials
# of each direction, from every ALM session in the dandiset (all are tactile-task sessions).
# Ranksum of spike counts in (T_go - 0.6, T_go) and (T_go, T_go + 0.6), 40 trials of each
# direction subsampled, under the claim's seed and four more. Reading (1): with or without the
# 2 spikes/s exclusion.

# %% tags=["claim:fig1-selective-neurons"]
U["n40"] = (U.nR >= 40) & (U.nL >= 40)
pool1 = U[U.pyr & U.n40]
print("ALM units:", len(U), "; putative pyramidal:", int(U.pyr.sum()), "; of these with >= 40 correct trials per direction:", len(pool1))
print("sessions in the pool:", pool1.session.nunique(), "; mice:", pool1.mouse.nunique())
for label, P in (("all", pool1), ("rate >= 2 spikes/s", pool1[pool1.rate >= 2])):
    res = []
    for k in range(5):
        res.append(((P[f"pdel{k}"] < 0.05).sum(), (P[f"pres{k}"] < 0.05).sum()))
    res = np.array(res)
    print(f"\n{label}: n = {len(P)}; delay-selective {res[0,0]} ({res[0,0]/len(P):.3f}), response-selective {res[0,1]} ({res[0,1]/len(P):.3f}) under the claim's seed")
    print("  over five seeds: delay", res[:, 0].min(), "to", res[:, 0].max(), "; response", res[:, 1].min(), "to", res[:, 1].max())
print("\nexpected: 5136 (tolerance 513.6), 1926 (192.6), 2641 (264); fractions 0.375 and 0.514")
print("\nBy experiment (claim's seed, no rate exclusion):")
print(pool1.groupby("exp").agg(n=("uid", "size"), delay=("pdel0", lambda p: (p < 0.05).mean()), response=("pres0", lambda p: (p < 0.05).mean())).round(3))
print("\nBy mouse:")
print(pool1.groupby("mouse").agg(n=("uid", "size"), delay=("pdel0", lambda p: (p < 0.05).mean()), response=("pres0", lambda p: (p < 0.05).mean())).round(3).T.to_string())

# %% md
# ### fig1-selectivity-switch
# > A subset of ALM neurons (177 of 5136) switch the sign of their selectivity between the delay
# > and the response epoch.
#
# Reading (a): significant in both windows of fig1-selective-neurons with opposite signs of the
# mean lick-right minus lick-left count; (b): the same with the response sign from Figure S1D's
# window (first 400 ms of the response epoch).

# %% tags=["claim:fig1-selectivity-switch"]
for label, P in (("all", pool1), ("rate >= 2 spikes/s", pool1[pool1.rate >= 2])):
    for k in range(5):
        both = (P[f"pdel{k}"] < 0.05) & (P[f"pres{k}"] < 0.05)
        a = int((both & (P[f"sdel{k}"] * P[f"sres{k}"] < 0)).sum())
        b = int((both & (P[f"sdel{k}"] * P["sres04"] < 0)).sum()) if k == 0 else None
        if k == 0:
            print(f"{label}: n = {len(P)}; selective in both {int(both.sum())}; switch (a) {a}, (b) {b}; fraction (a) {a/len(P):.4f}")
        else:
            print(f"   seed + {1000*k}: switch (a) {a}")
print("expected 177 (tolerance 17.7), fraction 177/5136 = 0.0345")

# %% md
# ### fig1d-population-selectivity-correlation
# > The ALM population selectivity vector is highly correlated across time within the delay epoch
# > but weakly correlated between time points before and after the Go cue; the population
# > activity vector within each trial type behaves the same way.
#
# Trial-averaged rates of the fig1-selective-neurons pool in correct trials, 10 ms bins; Pearson's r
# between time bins across neurons.

# %% tags=["claim:fig1d-population-selectivity-correlation"]
RR = np.stack(pool1.psthR10.values)
LL = np.stack(pool1.psthL10.values)
vecs = {"selectivity w_t": RR - LL, "lick-right rate": RR, "lick-left rate": LL}
for name, V in vecs.items():
    C = np.corrcoef(V.T)
    for rd, (dlo, dhi) in (("a", (-0.6, 0)), ("b", (-1.2, 0))):
        d = ig.wmask(tt, dlo, dhi)
        r_ = ig.wmask(tt, 0, 0.4)
        Cd = C[np.ix_(d, d)]
        within = Cd[~np.eye(d.sum(), dtype=bool)].mean()
        cross = C[np.ix_(d, r_)].mean()
        print(f"{name:16s} reading ({rd}): mean within-delay r {within:.3f}; mean delay x response r {cross:.3f}; within > cross: {within > cross}")
fig, ax = plt.subplots(1, 3, figsize=(12, 3.5))
for a_, (name, V) in zip(ax, vecs.items()):
    im = a_.imshow(np.corrcoef(V.T), extent=[tt[0], tt[-1], tt[-1], tt[0]], vmin=-1, vmax=1, cmap="RdBu_r")
    a_.set_title(name); a_.set_xlabel("time from Go cue (s)")
plt.colorbar(im, ax=ax[-1]); plt.show()
print("r ranges from -1 to 1; the colour scale covers all values")
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat >> entries/inagaki-2022/inagaki.py <<'EOF'


# ---------- cell-pooled analysis (Figures 1F, 1G, S1I) ----------

def causal_boxcar(x, n=10, axis=-1):
    """Causal boxcar of n bins along the last axis (10 ms at 1 ms bins: Coding direction
    analysis, paragraph 3)."""
    c = np.cumsum(x, axis=axis, dtype=np.float64)
    out = c.copy()
    out[..., n:] = c[..., n:] - c[..., :-n]
    out[..., :n] = c[..., :n]
    div = np.minimum(np.arange(1, x.shape[-1] + 1), n)
    return (out / div).astype(np.float32)


def mode_latency(p, t, base=(-0.1, 0.0)):
    """5 SD then 2 SD latency (s) of a projection p on grid t (Coding direction analysis,
    paragraph 3); SD and mean from the baseline window."""
    b = (t > base[0]) & (t < base[1])
    mu, sd = p[b].mean(), p[b].std()
    if sd == 0:
        return np.nan
    post = np.nonzero(t > 0)[0]
    dev = np.abs(p - mu)
    over5 = post[dev[post] > 5 * sd]
    if len(over5) == 0:
        return np.nan
    k5 = over5[0]
    seg = np.arange(post[0], k5 + 1)
    above = dev[seg] > 2 * sd
    prev = dev[seg - 1] > 2 * sd
    cross = seg[above & ~prev]
    k = cross[-1] if len(cross) else k5
    return t[k]


def pooled_iteration(S, base, idx, t, what):
    """One subsample of cells. S: smoothed 1 ms rates, cells x 6 sets x time (sets defR, defL,
    projR, projL, allR, allL); base: pre-sample rate per set. Returns a dict of measures."""
    D = S[idx]
    Bs = base[idx]
    dR, dL = D[:, 0], D[:, 1]
    w = dR - dL
    m = (dR + dL) / 2
    cdd = unit_vec(w[:, (t > -0.6) & (t < 0)].mean(1))
    cdr_raw = unit_vec(w[:, (t > 0) & (t < 0.4)].mean(1))
    dgo_raw = unit_vec(m[:, (t > 0) & (t < 0.1)].mean(1) - m[:, (t > -0.1) & (t < 0)].mean(1))
    dramp = unit_vec(m[:, (t > -0.1) & (t < 0)].mean(1) - (Bs[:, 0] + Bs[:, 1]) / 2)
    Q = np.stack(gram_schmidt([cdd, cdr_raw, dgo_raw, dramp]))
    win = (t > -0.2) & (t < 0.2)
    out = {}
    if "sel" in what:
        for tr, (a, b) in (("held", (2, 3)), ("all", (4, 5))):
            s = (D[:, a] - D[:, b])[:, win]
            num = ((Q[:2] @ s) ** 2).sum(0)
            den = (s ** 2).sum(0)
            out[f"sel_{tr}_meanratio"] = np.mean(num / den)
            out[f"sel_{tr}_sumratio"] = num.sum() / den.sum()
    if "act" in what:
        xR = (D[:, 2] - Bs[:, 2:3])[:, win]
        xL = (D[:, 3] - Bs[:, 3:4])[:, win]
        for ty, xs in (("sum", (xR, xL)), ("avg", ((xR + xL) / 2,))):
            num = sum(((Q @ x) ** 2).sum(0) for x in xs)
            den = sum((x ** 2).sum(0) for x in xs)
            out[f"act_{ty}_meanratio"] = np.mean(num / den)
            out[f"act_{ty}_sumratio"] = num.sum() / den.sum()
    if "lat" in what:
        cdr = gram_schmidt([cdd, cdr_raw])[1]
        pg = dgo_raw @ ((D[:, 2] + D[:, 3]) / 2)
        pc = cdr @ (D[:, 2] - D[:, 3])
        out["lat_dgo_1ms"] = mode_latency(pg, t)
        out["lat_cdr_1ms"] = mode_latency(pc, t)
        t2 = t[: len(t) // 2 * 2].reshape(-1, 2).mean(1)
        r2 = lambda p: p[: len(p) // 2 * 2].reshape(-1, 2).mean(1)
        out["lat_dgo_2ms"] = mode_latency(r2(pg), t2)
        out["lat_cdr_2ms"] = mode_latency(r2(pc), t2)
    return out


def pooled_bootstrap(S, base, rng, what, n_iter=1000, n_cells=1000):
    t = WIN1[0] + 0.001 * (np.arange(S.shape[-1]) + 0.5)
    res = [pooled_iteration(S, base, rng.integers(0, len(S), n_cells), t, what) for _ in range(n_iter)]
    return pd.DataFrame(res)
EOF
cat > $TMPDIR/nb/part4.py <<'EOF'
# %% md
# ### Cell-pooled modes (fig1f, figs1i, fig1g)
#
# Cells of the fig1-selective-neurons pool. For each cell, 20 unperturbed correct trials of each
# direction (from the 40 subsampled) define the directions and the other 20 are projected; the
# 1 ms rates are smoothed with a 10 ms causal boxcar; 1000 cells are drawn with replacement, 1000
# times (Coding direction analysis, paragraph 3).

# %%
pool_df = pd.DataFrame([dict(session=p["session"], uid=p["uid"], pyr=p["pyr"]) for p in POOL])
sel_mask = pool_df.pyr.values
S_all = ig.causal_boxcar(np.stack([p["psth"] for p in POOL])[sel_mask])
B_all = np.stack([p["base"] for p in POOL])[sel_mask]
print("cells in the cell-pooled analysis:", len(S_all))
t1 = ig.WIN1[0] + 0.001 * (np.arange(S_all.shape[-1]) + 0.5)

# %% md
# #### fig1f-selectivity-explained
# > CD_delay and CD_response together explain 71.2% (95% interval 65.3 to 76.0%) of ALM
# > selectivity within 200 ms of the Go cue.
#
# Readings: (1) the ratio averaged over time points in +/-200 ms (meanratio) or the ratio of the
# sums over the window (sumratio); (2) selectivity from the 20 held-out trials or all 40.

# %% tags=["claim:fig1f-selectivity-explained"]
t0 = time.time()
bs = {k: ig.pooled_bootstrap(S_all, B_all, rng("fig1f-selectivity-explained", k), ("sel",)) for k in range(5)}
print("time", round(time.time() - t0), "s")
cols = [c for c in bs[0].columns]
summ = pd.DataFrame({c: [100 * bs[0][c].mean(), 100 * bs[0][c].quantile(0.025), 100 * bs[0][c].quantile(0.975),
                         min(100 * bs[k][c].mean() for k in range(5)), max(100 * bs[k][c].mean() for k in range(5))]
                     for c in cols}, index=["mean %", "2.5%", "97.5%", "min over 5 seeds", "max over 5 seeds"]).T.round(1)
print(summ)
print("expected 71.2 (65.3 to 76.0)")

# %% md
# #### figs1i-activity-explained
# > CD_delay, CD_response, D_go and a ramping direction together account for 87.4% (95% interval
# > 84.8 to 89.6%) of ALM population activity within 200 ms of the Go cue.
#
# Readings: trial types summed or averaged, times the two window readings of fig1f.

# %% tags=["claim:figs1i-activity-explained"]
bs = {k: ig.pooled_bootstrap(S_all, B_all, rng("figs1i-activity-explained", k), ("act",)) for k in range(5)}
cols = list(bs[0].columns)
summ = pd.DataFrame({c: [100 * bs[0][c].mean(), 100 * bs[0][c].quantile(0.025), 100 * bs[0][c].quantile(0.975),
                         min(100 * bs[k][c].mean() for k in range(5)), max(100 * bs[k][c].mean() for k in range(5))]
                     for c in cols}, index=["mean %", "2.5%", "97.5%", "min over 5 seeds", "max over 5 seeds"]).T.round(1)
print(summ)
print("expected 87.4 (84.8 to 89.6)")

# %% md
# #### fig1g-mode-latencies
# > After the Go cue, activity along D_go changes at 20.0 ms (95% interval 16 to 24) and activity
# > along CD_response at 30.4 ms (18 to 44).
#
# D_go as the mean of the held-out lick-right and lick-left projections, CD_response as their
# difference (CD_response orthogonalized to CD_delay; D_go not orthogonalized, as the Methods
# orthogonalize all directions only for Figures 1F and S1I). SD and mean from (T_go - 0.1, T_go).
# Time resolution 1 ms and 2 ms.

# %% tags=["claim:fig1g-mode-latencies"]
bs = {k: ig.pooled_bootstrap(S_all, B_all, rng("fig1g-mode-latencies", k), ("lat",)) for k in range(5)}
cols = list(bs[0].columns)
summ = pd.DataFrame({c: [1000 * bs[0][c].mean(), 1000 * bs[0][c].quantile(0.025), 1000 * bs[0][c].quantile(0.975),
                         int(bs[0][c].isna().sum()),
                         min(1000 * bs[k][c].mean() for k in range(5)), max(1000 * bs[k][c].mean() for k in range(5))]
                     for c in cols}, index=["mean ms", "2.5%", "97.5%", "iterations without latency", "min over 5 seeds", "max over 5 seeds"]).T.round(1)
print(summ)
print("expected D_go 20.0 (16 to 24), CD_response 30.4 (18 to 44); the latency is the end of the time bin")
# mean projections of the full pool, for the plot
cdd_ = ig.unit_vec((S_all[:, 0] - S_all[:, 1])[:, (t1 > -0.6) & (t1 < 0)].mean(1))
m_ = (S_all[:, 0] + S_all[:, 1]) / 2
dgo_ = ig.unit_vec(m_[:, (t1 > 0) & (t1 < 0.1)].mean(1) - m_[:, (t1 > -0.1) & (t1 < 0)].mean(1))
cdr_ = ig.gram_schmidt([cdd_, ig.unit_vec((S_all[:, 0] - S_all[:, 1])[:, (t1 > 0) & (t1 < 0.4)].mean(1))])[1]
pg = dgo_ @ ((S_all[:, 2] + S_all[:, 3]) / 2)
pc = cdr_ @ (S_all[:, 2] - S_all[:, 3])
fig, ax = plt.subplots(1, 2, figsize=(9, 3))
for a_, p_, n_ in zip(ax, (pg, pc), ("D_go (mean of R and L)", "CD_response (R - L)")):
    a_.plot(t1 * 1000, p_); a_.set_xlim(-200, 200); a_.axvline(0, color="k", lw=0.5); a_.set_title(n_); a_.set_xlabel("ms from Go cue")
plt.show()
sel = (t1 > -0.2) & (t1 < 0.2)
print("plotted ranges (a.u.): D_go", pg[sel].min().round(2), "to", pg[sel].max().round(2), "; CD_response", pc[sel].min().round(2), "to", pc[sel].max().round(2))
print("full-pool latencies (ms): D_go", 1000 * ig.mode_latency(pg, t1), "; CD_response", 1000 * ig.mode_latency(pc, t1))
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && cat $TMPDIR/nb/part1.py $TMPDIR/nb/part2.py > $TMPDIR/nb/dev12.py && cat >> $TMPDIR/nb/dev12.py <<'EOF'
import pickle
pickle.dump(dict(meta=meta, alltr=alltr, TR=TR, U=U, POOL=POOL, SESS=SESS, alm=alm, tt=tt), open(os.environ["TMPDIR"] + "/state.pkl", "wb"))
EOF
date -u; time PYTHONPATH=. python $TMPDIR/nb/dev12.py 2>&1 | grep -v Warn | tail -40
```

```
Wed Dec  9 06:13:36 UTC 2026
0      82151.0  1.199999  1.200328   7.164801
1       3020.0  2.400149  2.400324   3.926651
2       3180.0  2.400150  2.400324   2.400340
3       1451.0  1.200161  1.200329   1.856160
4          4.0  1.200328  1.200328   1.200329
5       2384.0  1.200154  1.200329   3.287153
6        682.0  1.200161  1.200328   3.061154
7       1548.0  1.200161  1.200328   2.713822
8       1606.0  1.200159  1.200329   3.609153
9       9249.0  0.000000  1.900659  17.262098

Sample onset (s from trial start):  {'min': 0.0, '50%': 1.772, 'max': 2.273}
Delay minus sample onset (s):  {'min': 0.0, '50%': 1.401, 'max': 10.964}
Trials with exactly one outcome flag or an early lick: 111355 of 111409 ; with two or more: 0
LickEarly                                0     1
has outcome                          True  False
ptype first lick in (Td+1.2, Td+1.8)            
1     False                           3020   152
      True                               0    45
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
s=open('inagaki.py').read()
s=s.replace('''def read_units(h):
    """Spike times per unit (relative to trial start), trial ids, waveform width, depth."""
    st = h["units/spike_times"][:]
    tid = h["units/trialsID"][:].astype(int)''','''def read_units(h):
    """Spike times per unit (relative to trial start), trial ids, waveform width, depth.

    Spikes whose trial id is outside the trial table (a few sessions have spikes in a trial
    after the last row) are dropped and counted in `n_out`."""
    st = h["units/spike_times"][:]
    tid = h["units/trialsID"][:].astype(int)
    ntr = len(h["intervals/trials/id"])''')
s=s.replace('''        stop = idx[n]
        units.append(dict(uid=int(uid), t=st[start:stop], trial=tid[start:stop],''','''        stop = idx[n]
        ok = (tid[start:stop] >= 1) & (tid[start:stop] <= ntr)
        units.append(dict(uid=int(uid), t=st[start:stop][ok], trial=tid[start:stop][ok],
                          n_out=int((~ok).sum()), max_trial=int(tid[start:stop].max()) if stop > start else 0,''')
s=s.replace('''        r = dict(session=sid, mouse=meta["subject"], experiment=meta["experiment"],
                 uid=u["uid"],''','''        r = dict(session=sid, mouse=meta["subject"], experiment=meta["experiment"],
                 uid=u["uid"], n_out=u["n_out"], max_trial=u["max_trial"], n_trials=len(trials),''')
open('inagaki.py','w').write(s)
EOF
. $TMPDIR/venv/bin/activate; python - <<'EOF'
import sys; sys.path.insert(0,'.')
import inagaki as ig
A=ig.list_assets()
m,t,u=ig.load_session(A[A.path.str.contains('HI215_ses-HI215-071019')].asset_id.iloc[0])
print(len(u), u[0]['n_out'], u[0]['max_trial'])
EOF
```

```
25 0 359
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && date -u; time PYTHONPATH=. python $TMPDIR/nb/dev12.py 2>&1 | grep -v Warn | tail -22; date -u
```

```
Wed Dec  9 06:20:05 UTC 2026
ptype first lick in (Td+1.2, Td+1.8)            
1     False                           3020   152
      True                               0    45
2     False                           3180   119
      True                               0   128
{'x': 'estimated x coordinate of the unit in the brain (Anterior from Bregma; mm).', 'y': 'estimated y coordinate of the unit in the brain (Right; mm).', 'z': 'estimated z coordinate of the unit in the brain (Depth; mm).', 'location': 'Esimated location of units. Note it is not the location of channel'}
     sessions        x_min         x_max        y_min        z_min        z_max  sessions_all_nan labels
loc                                                                                                     
ALM       160     2.500000      2.500000     1.500000   152.300388  1177.012393                 0  [ALM]
MB         52  8492.247121  10620.439896  3350.862304  3122.072478  5280.207214                 7   [MB]
SC         50  7824.261385   9895.683232  3332.068947   986.546213  6260.100254                 6   [SC]
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/dev12.py", line 143, in <module>
    rows, pooled, sess = ig.process_alm_session(m, t, u, seeds)
                         ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "entries/inagaki-2022/inagaki.py", line 423, in process_alm_session
    r[f"p{k}{side}_{lo}_{hi}"] = selectivity_p(c[c0 & sm], c[ck & sm])
                                 ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/inagaki-2022/inagaki.py", line 219, in selectivity_p
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
s=open('inagaki.py').read()
s=s.replace('''def selectivity_p(cR, cL):
    if np.all''','''def selectivity_p(cR, cL):
    if len(cR) == 0 or len(cL) == 0:
        return np.nan
    if np.all''')
open('inagaki.py','w').write(s)
EOF
cd $TMPDIR/nb && python - <<'EOF'
s=open('part2.py').read()
i=s.index('# %% md\n# ## ALM spikes')
open('part2a.py','w').write(s[:i]); open('part2b.py','w').write(s[i:])
EOF
cat part1.py part2a.py > dev1.py; cat >> dev1.py <<'EOF'
import pickle
pickle.dump(dict(meta=meta, alltr=alltr, TR=TR), open(os.environ["TMPDIR"] + "/state1.pkl", "wb"))
EOF
cat > dev2.py <<'EOF'
import os, sys, time, zlib, resource, collections, pickle
import numpy as np, pandas as pd
from scipy import stats
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import inagaki as ig
from concurrent.futures import ThreadPoolExecutor
pd.set_option("display.width", 200); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)
KEY = "inagaki-2022"
def seed(claim): return zlib.crc32(f"{KEY}/{claim}".encode())
def rng(claim, k=0): return np.random.default_rng(seed(claim) + 1000 * k)
globals().update(pickle.load(open(os.environ["TMPDIR"] + "/state1.pkl", "rb")))
EOF
cat dev2.py part2b.py > dev2full.py; cat >> dev2full.py <<'EOF'
pickle.dump(dict(U=U, POOL=POOL, SESS=SESS, alm=alm, tt=tt), open(os.environ["TMPDIR"] + "/state2.pkl", "wb"))
EOF
cd entries/inagaki-2022 && . $TMPDIR/venv/bin/activate && (PYTHONPATH=. python $TMPDIR/nb/dev1.py 2>&1 | grep -v Warn | tail -2) && INAGAKI_SUBSET=2 PYTHONPATH=. python $TMPDIR/nb/dev2full.py 2>&1 | grep -v Warn | tail -30; date -u
```

```
MB         52  8492.247121  10620.439896  3350.862304  3122.072478  5280.207214                 7   [MB]
SC         50  7824.261385   9895.683232  3332.068947   986.546213  6260.100254                 6   [SC]
  r[f"d{k}{side}_{lo}_{hi}"] = np.sign(c[ck & sm].mean() - c[c0 & sm].mean())
  ret = ret.dtype.type(ret / rcount)
12 ALM sessions, 391 units, read in 17 s; peak memory 0.62 GB
ALM units by experiment: units, putative pyramidal (width > 0.5 ms), mice
                                       units  pyramidal  mice  sessions
exp                                                                    
CamKII GtACR                              92         75     1         2
Chat GtACR                                92         85     1         2
PT silencing                              62         56     1         2
hsyn GtACR                                35         27     1         2
hsyn PPN stim, condition 2 bilateral      56         51     1         2
hsyn PPN stim, condition 2 unilateral     54         41     1         2

Spike width (ms) range 0.20000000000000004 0.96
Width against the files' cell-type comment (counts):
width                      (0.0, 0.35]  (0.35, 0.5]  (0.5, 2.0]
ctype                                                          
cellType: fast siking               38            0           0
[... 9 more lines not kept]
```

**Agent**

Now the full ALM load (about 4 minutes expected).

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && PYTHONPATH=. python -W ignore $TMPDIR/nb/dev2full.py 2>&1 | tail -30; date -u
```

```
160 ALM sessions, 5526 units, read in 187 s; peak memory 1.41 GB
ALM units by experiment: units, putative pyramidal (width > 0.5 ms), mice
                                       units  pyramidal  mice  sessions
exp                                                                    
CamKII GtACR                             765        635     4        20
Chat GtACR                               251        222     2         8
PT silencing                            1093        969     4        32
hsyn GtACR                               846        744     4        23
hsyn PPN stim, condition 2 bilateral    2206       1988    16        66
hsyn PPN stim, condition 2 unilateral    365        315     3        11

Spike width (ms) range 0.11999999999999994 0.96
Width against the files' cell-type comment (counts):
width                      (0.0, 0.35]  (0.35, 0.5]  (0.5, 2.0]
ctype                                                          
cellType: fast siking              499            0           0
cellType: others                     0          154           0
cellType: regular spiking            0            0        4873

Unit depth z (as stored), ALM: {'min': 152.3, '50%': 717.6, 'max': 1177.0}
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && cp dev2.py devh.py && cat >> devh.py <<'EOF'
globals().update(pickle.load(open(os.environ["TMPDIR"] + "/state2.pkl", "rb")))
EOF
cat devh.py part3.py part4.py > dev34.py; cd - >/dev/null; . $TMPDIR/venv/bin/activate && time PYTHONPATH=. python -W ignore $TMPDIR/nb/dev34.py 2>&1 | tail -80
```

```
ALM units: 5526 ; putative pyramidal: 4873 ; of these with >= 40 correct trials per direction: 4762
sessions in the pool: 157 ; mice: 33

all: n = 4762; delay-selective 1373 (0.288), response-selective 2111 (0.443) under the claim's seed
  over five seeds: delay 1356 to 1398 ; response 2090 to 2118

rate >= 2 spikes/s: n = 2839; delay-selective 1175 (0.414), response-selective 1623 (0.572) under the claim's seed
  over five seeds: delay 1171 to 1206 ; response 1613 to 1627

expected: 5136 (tolerance 513.6), 1926 (192.6), 2641 (264); fractions 0.375 and 0.514

By experiment (claim's seed, no rate exclusion):
                                          n  delay  response
exp                                                         
CamKII GtACR                            549  0.177     0.377
Chat GtACR                              222  0.257     0.396
PT silencing                            969  0.288     0.461
hsyn GtACR                              719  0.275     0.430
hsyn PPN stim, condition 2 bilateral   1988  0.311     0.448
hsyn PPN stim, condition 2 unilateral   315  0.394     0.537
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/part5.py <<'EOF'
# %% md
# ## Behaviour: helpers
#
# Trial tables of every session (ALM and midbrain recordings). Early-lick trials are excluded
# from lick proportions (Behavioral analysis, paragraph 1). Lick within w s of the Go cue: a
# lick outcome (hit or error; the response window is 1.5 s) whose first lick is within w s of the
# Go cue. The hierarchical bootstrap resamples mice, sessions of each mouse, then trials.

# %%
def nest(df, cond_col, value_col):
    """mouse -> list of sessions -> {condition: values}"""
    out = {}
    for (m, s), d in df.groupby(["subject", "session"]):
        out.setdefault(m, []).append({c: g[value_col].values.astype(float) for c, g in d.groupby(cond_col)})
    return out


def boot_diff(df, cond_col, value_col, a, b, claim, k=0, n=1000):
    """Bootstrap distribution of mean(a) - mean(b) over conditions a and b."""
    arr = nest(df[df[cond_col].isin([a, b])], cond_col, value_col)
    return ig.hboot_fast(arr, lambda d: d[a].mean() - d[b].mean() if a in d and b in d else np.nan, n=n, rng=rng(claim, k))


alltr["fl_go"] = alltr.FirstLick - alltr.CueTime
alltr["licked"] = alltr.hit | alltr.err
for w_ in (0.6, 1.5):
    alltr[f"lick{w_}"] = alltr.licked & (alltr.fl_go < w_)
print("trials whose first lick precedes the Go cue but are not early-lick trials:",
      int(((alltr.fl_go < 0) & ~alltr.early & alltr.ptype.isin([0, 3, 4, 5, 6, 7, 8])).sum()),
      "of", int((~alltr.early).sum()), "non-early trials")
print("lick outcome trials with a first lick after 1.5 s:", int((alltr.licked & (alltr.fl_go >= 1.5)).sum()))

# %% md
# ## Figure 2: PT-lower silencing
#
# ### fig2c-ptlower-silencing-licks
# > Bilateral silencing of PT-lower cells in ALM from the Go cue reduces the proportion of trials
# > with licks within 600 ms in both lick-right and lick-left trials.
#
# PT-silencing sessions, control (type 0) against silencing from the Go cue (type 7, 0.5 mW).

# %% tags=["claim:fig2c-ptlower-silencing-licks"]
pt = alltr[(alltr.exp == "PT silencing") & ~alltr.early & alltr.ptype.isin([0, 7]) & (alltr.GoodTrials > 0)].copy()
pt["side"] = np.where(pt.right, "R", "L")
print("mice", pt.subject.nunique(), "sessions", pt.session.nunique(), "trials", len(pt))
print(pt.groupby(["side", "ptype"]).lick0.agg(["mean", "size"]).round(3))
for side in ("R", "L"):
    d = pt[pt.side == side]
    pm = []
    for k in range(5):
        bd = boot_diff(d, "ptype", "lick0.6", 7, 0, "fig2c-ptlower-silencing-licks", k)
        pm.append(np.mean(bd >= 0))
    print(f"lick-{side}: silencing minus control {d[d.ptype==7]['lick0.6'].mean() - d[d.ptype==0]['lick0.6'].mean():.3f};"
          f" bootstrap p (silencing >= control) {pm[0]:.3f} (five seeds {min(pm):.3f} to {max(pm):.3f}; 0 means < 0.001)")
print("\nper mouse, proportion of trials with a lick within 0.6 s:")
print(pt.groupby(["subject", "side", "ptype"])["lick0.6"].mean().unstack().round(2))

# %% md
# ### figs2d-ptlower-lick-recovery
# > After the end of PT-lower silencing mice lick, in the correct direction; licking within 1.5 s
# > of the Go cue is less affected than licking within 0.6 s.
#
# Reading: the control minus silencing difference in lick proportion within 1.5 s is smaller than
# within 0.6 s (one-sided hierarchical bootstrap on paired resamples), on all 4 mice and on each
# 3-mouse subset; correct rate (hits / (hits + errors)) in silencing trials above 0.5.

# %% tags=["claim:figs2d-ptlower-lick-recovery"]
def recov_stat(d):
    c, s = d.get(0), d.get(7)
    return None
pt["v06"] = pt["lick0.6"].astype(float)
pt["v15"] = pt["lick1.5"].astype(float)
pt["cond"] = pt.ptype
def nest2(df):
    out = {}
    for (m, s), d in df.groupby(["subject", "session"]):
        out.setdefault(m, []).append({c: g[["v06", "v15"]].values for c, g in d.groupby("cond")})
    return out
def hb2(df, claim, k, n=1000):
    arr = nest2(df)
    g = rng(claim, k)
    mice = list(arr)
    out = np.empty(n)
    for i in range(n):
        acc = {0: [], 7: []}
        for mi in g.integers(0, len(mice), len(mice)):
            ss = arr[mice[mi]]
            for si in g.integers(0, len(ss), len(ss)):
                for c, v in ss[si].items():
                    acc[c].append(v[g.integers(0, len(v), len(v))])
        c0 = np.concatenate(acc[0]).mean(0); c7 = np.concatenate(acc[7]).mean(0)
        out[i] = (c0[1] - c7[1]) - (c0[0] - c7[0])   # effect at 1.5 s minus effect at 0.6 s
    return out
m0 = pt.groupby("ptype")[["v06", "v15"]].mean()
print("lick proportion by condition (0 control, 7 silencing):"); print(m0.round(3))
print("control minus silencing: within 0.6 s", round(m0.loc[0, "v06"] - m0.loc[7, "v06"], 3), "; within 1.5 s", round(m0.loc[0, "v15"] - m0.loc[7, "v15"], 3))
ps = [np.mean(hb2(pt, "figs2d-ptlower-lick-recovery", k) >= 0) for k in range(5)]
print(f"bootstrap p (effect within 1.5 s >= effect within 0.6 s): {ps[0]:.3f}; five seeds {min(ps):.3f} to {max(ps):.3f}")
sil = pt[pt.ptype == 7]
cr = sil.hit.sum() / (sil.hit.sum() + sil.err.sum())
print(f"correct rate in silencing trials (hits / licks): {cr:.3f} ({int(sil.hit.sum())} of {int(sil.hit.sum() + sil.err.sum())}); control:",
      round(pt[pt.ptype == 0].hit.sum() / pt[pt.ptype == 0].licked.sum(), 3))
print("silencing trials with a lick: first lick after the laser ends (> 1.0 s):", int((sil.licked & (sil.fl_go > 1.0)).sum()), "of", int(sil.licked.sum()))
import itertools
for sub in itertools.combinations(sorted(pt.subject.unique()), 3):
    d = pt[pt.subject.isin(sub)]
    p_ = np.mean(hb2(d, "figs2d-ptlower-lick-recovery", 0) >= 0)
    s_ = d[d.ptype == 7]
    print("mice", sub, f"p = {p_:.3f}; correct rate in silencing {s_.hit.sum() / max(1, s_.licked.sum()):.3f}")
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/part6.py <<'EOF'
# %% md
# ### fig2e-ptlower-modulated-cells
# > During PT-lower silencing, 248 of 899 ALM cells change spike rate; 150 are silenced (putative
# > PT-lower cells) and 129 excited (PT-lower-inhibited cells).
#
# Putative pyramidal cells of the PT-silencing sessions; ranksum of spike counts, control (type 0)
# against silencing (type 7), correct, error and no-lick trials pooled, early-lick trials
# excluded. Readings: window (a) (T_go, T_go + 1.0) or (b) (T_go, T_go + 0.6); counts (ii) from one
# test, or (i) 248 from one test and 150 / 129 from tests in each trial type, a cell counted when
# significant in either.

# %% tags=["claim:fig2e-ptlower-modulated-cells"]
ptc = U[(U.exp == "PT silencing") & U.pyr].copy()
print("putative pyramidal cells in PT-silencing sessions:", len(ptc), "(expected 899, tolerance 89.9); sessions", ptc.session.nunique(), "mice", ptc.mouse.nunique())
print("cells without silencing trials:", int(ptc["p7_0.0_1.0"].isna().sum()))
res2e = {}
for wn, w in (("a", "0.0_1.0"), ("b", "0.0_0.6")):
    p, d = ptc[f"p7_{w}"], ptc[f"d7_{w}"]
    alt = p < 0.05
    sil_ii, exc_ii = alt & (d < 0), alt & (d > 0)
    sil_i = ((ptc[f"p7R_{w}"] < 0.05) & (ptc[f"d7R_{w}"] < 0)) | ((ptc[f"p7L_{w}"] < 0.05) & (ptc[f"d7L_{w}"] < 0))
    exc_i = ((ptc[f"p7R_{w}"] < 0.05) & (ptc[f"d7R_{w}"] > 0)) | ((ptc[f"p7L_{w}"] < 0.05) & (ptc[f"d7L_{w}"] > 0))
    res2e[wn] = dict(altered=int(alt.sum()), silenced_ii=int(sil_ii.sum()), excited_ii=int(exc_ii.sum()),
                     silenced_i=int(sil_i.sum()), excited_i=int(exc_i.sum()))
    print(f"window ({wn}) {w}: altered {alt.sum()}; one test: silenced {sil_ii.sum()}, excited {exc_ii.sum()};"
          f" per trial type: silenced {sil_i.sum()}, excited {exc_i.sum()}")
print("expected: 899 (89.9), 248 (24.8), 150 (15), 129 (12.9)")
print("\nby mouse, window (a), one test:")
print(ptc.assign(alt=ptc["p7_0.0_1.0"] < 0.05, sil=(ptc["p7_0.0_1.0"] < 0.05) & (ptc["d7_0.0_1.0"] < 0),
                 exc=(ptc["p7_0.0_1.0"] < 0.05) & (ptc["d7_0.0_1.0"] > 0)).groupby("mouse")[["alt", "sil", "exc"]].agg(["sum", "size"]))

# %% md
# ### fig2-silenced-cell-depth
# > Strongly silenced cells (p < 0.001) lie in deep cortical layers, at 821 +/- 185 um (56 cells),
# > consistent with PT-lower cells.
#
# Depth is the electrodes table's z (described as mm, holding micrometres; finding-unit-locations).

# %% tags=["claim:fig2-silenced-cell-depth"]
print("depth (z) of all putative pyramidal PT-session cells: mean", round(ptc.z.mean()), "sd", round(ptc.z.std()), "range", round(ptc.z.min()), "to", round(ptc.z.max()))
for wn, w in (("a", "0.0_1.0"), ("b", "0.0_0.6")):
    s = ptc[(ptc[f"p7_{w}"] < 0.001) & (ptc[f"d7_{w}"] < 0)]
    s_i = ptc[((ptc[f"p7R_{w}"] < 0.001) & (ptc[f"d7R_{w}"] < 0)) | ((ptc[f"p7L_{w}"] < 0.001) & (ptc[f"d7L_{w}"] < 0))]
    print(f"window ({wn}): one test: {len(s)} cells, depth {s.z.mean():.0f} +/- {s.z.std():.0f} um;"
          f" per trial type: {len(s_i)} cells, depth {s_i.z.mean():.0f} +/- {s_i.z.std():.0f}")
print("expected 56 cells (5.6), 821 +/- 185 um")

# %% md
# ## Session-based modes
#
# Per session, 50% of unperturbed correct trials define CD_delay, CD_response (orthogonalized to
# CD_delay) and D_go from putative pyramidal cells with at least 2 spikes/s; the other trials are
# projected (10 ms bins) and normalized. Inclusion: at least 5 cells and selectivity before the Go
# cue, reading (a) ranksum of the held-out CD_delay projection in (T_go - 0.1, T_go), lick-right
# against lick-left, p < 0.05; reading (b) at least one neuron selective in that window.

# %%
S = pd.DataFrame([{k: s.get(k) for k in ("session", "mouse", "experiment", "n_cells", "ok", "p_incl_a", "p_incl_b")} for s in SESS])
S["exp"] = S.experiment.str.replace("\n", " ")
S["incl_a"] = S.ok & (S.n_cells >= 5) & (S.p_incl_a < 0.05)
S["incl_b"] = S.ok & (S.n_cells >= 5) & (S.p_incl_b < 0.05)
S["group129"] = S.exp.str.contains("PPN stim|GtACR")
print(S.groupby("exp").agg(sessions=("session", "size"), five_cells=("n_cells", lambda n: int((n >= 5).sum())),
                           incl_a=("incl_a", "sum"), incl_b=("incl_b", "sum")))
g = S[S.group129]
print(f"\nstimulation and perturbation sessions (the 129 of the legends): {len(g)}; excluded under (a) {int((~g.incl_a).sum())}, under (b) {int((~g.incl_b).sum())} (paper: 34 of 129)")
SB = {s["session"]: s for s in SESS}


def trial_measures(sessions, windows):
    """Per held-out trial: mean normalized projection in each named window.
    windows: name -> (mode index, lo, hi) or (mode, lo, hi, lo2, hi2) for a change (mean in the
    first minus mean in the second window). Modes 0 CD_delay, 1 CD_response, 2 D_go."""
    rows = []
    for sid in sessions:
        s = SB[sid]
        P, trl, held = s["proj"], s["trials"], s["held"]
        d = trl[held].copy()
        Ph = P[held]
        for name, w in windows.items():
            v = Ph[:, ig.wmask(tt, w[1], w[2]), w[0]].mean(1)
            if len(w) == 5:
                v = v - Ph[:, ig.wmask(tt, w[3], w[4]), w[0]].mean(1)
            d[name] = v
        d["session"] = sid
        d["subject"] = s["mouse"]
        rows.append(d)
    out = pd.concat(rows, ignore_index=True)
    out["side"] = np.where(out.right, "R", "L")
    return out
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/part7.py <<'EOF'
# %% md
# ### fig2g-ptlower-cdresponse-not-dgo
# > PT-lower silencing attenuates activity along CD_response in lick-right trials without affecting
# > activity along D_go.
#
# PT-silencing sessions passing inclusion. Change after the Go cue: mean over (T_go, T_go + 0.2)
# minus (T_go - 0.2, T_go). Hierarchical bootstrap, p = fraction of resamples in which the control
# change is at most the silencing change. Readings: silencing trials of all outcomes (a) or
# correct only (b). D_go is tested over both trial types and per type.

# %% tags=["claim:fig2g-ptlower-cdresponse-not-dgo"]
W2 = {"cdr_ch": (1, 0, 0.2, -0.2, 0), "dgo_ch": (2, 0, 0.2, -0.2, 0)}
for incl in ("incl_a", "incl_b"):
    ss = S[(S.exp == "PT silencing") & S[incl]].session
    tm = trial_measures(ss, W2)
    tm = tm[tm.ptype.isin([0, 7]) & ~tm.early]
    print(f"\ninclusion {incl}: sessions {len(ss)}, mice {tm.subject.nunique()}")
    for rd, d in (("a all outcomes", tm), ("b correct only", tm[tm.hit])):
        for name, sub in (("CD_response, lick-right", d[d.side == "R"]), ("D_go, both types", d),
                          ("D_go, lick-right", d[d.side == "R"]), ("D_go, lick-left", d[d.side == "L"]),
                          ("CD_response, lick-left", d[d.side == "L"])):
            col = "cdr_ch" if "CD" in name else "dgo_ch"
            if incl != "incl_a" and "both" not in name and "CD_response, lick-right" not in name:
                continue
            bd = boot_diff(sub, "ptype", col, 0, 7, "fig2g-ptlower-cdresponse-not-dgo")
            m0, m7 = sub[sub.ptype == 0][col].mean(), sub[sub.ptype == 7][col].mean()
            print(f"  ({rd}) {name}: control {m0:.3f}, silencing {m7:.3f}, difference {m0-m7:.3f} [{np.percentile(bd,2.5):.3f}, {np.percentile(bd,97.5):.3f}], p = {np.mean(bd <= 0):.3f}")
tmA = trial_measures(S[(S.exp == "PT silencing") & S.incl_a].session, W2)
tmA = tmA[tmA.ptype.isin([0, 7]) & ~tmA.early]
ps = [np.mean(boot_diff(tmA[tmA.side == "R"], "ptype", "cdr_ch", 0, 7, "fig2g-ptlower-cdresponse-not-dgo", k) <= 0) for k in range(5)]
pd_ = [np.mean(boot_diff(tmA, "ptype", "dgo_ch", 0, 7, "fig2g-ptlower-cdresponse-not-dgo", k) <= 0) for k in range(5)]
print("\nfive seeds, inclusion (a), reading (a): CD_response lick-right p", np.round(ps, 3), "; D_go p", np.round(pd_, 3))

# %% md
# ### figs2g-network-effect
# > CD_response defined from putative PT-lower cells collapses in both trial types during
# > silencing, whereas CD_response defined from the other pyramidal cells drops only in lick-right
# > trials, so the contralateral reduction is a network effect.
#
# Reading (a): cells pooled across PT-silencing sessions; each session's 50% split of unperturbed
# correct trials defines the directions (cells concatenated), and the mean rates of held-out
# control (type 0) and silencing (type 7) trials, all outcomes, are projected. PT-lower cells are
# those silenced in fig2e (window a, one test). Mean projection over (T_go, T_go + 0.4).

# %% tags=["claim:figs2g-network-effect"]
ok_ = ptc.cond.apply(lambda c: all(k in c for k in ("defR", "defL", "p0R", "p0L", "p7R", "p7L")))
cc = ptc[ok_]
is_pt = ((cc["p7_0.0_1.0"] < 0.05) & (cc["d7_0.0_1.0"] < 0)).values
print("cells with all six trial groups:", len(cc), "; putative PT-lower", int(is_pt.sum()), "; other", int((~is_pt).sum()))
def cdr_proj(cells):
    M = {k: np.stack([c[k] for c in cells.cond]) for k in ("defR", "defL", "p0R", "p0L", "p7R", "p7L")}
    w = M["defR"] - M["defL"]
    cdd = ig.unit_vec(w[:, ig.wmask(tt, -0.6, 0)].mean(1))
    cdr = ig.gram_schmidt([cdd, ig.unit_vec(w[:, ig.wmask(tt, 0, 0.4)].mean(1))])[1]
    post = ig.wmask(tt, 0, 0.4)
    return {k: float((cdr @ M[k])[post].mean()) for k in ("p0R", "p0L", "p7R", "p7L")}
for name, sel in (("PT-lower", is_pt), ("other", ~is_pt)):
    r_ = cdr_proj(cc[sel])
    print(f"{name}: control R {r_['p0R']:.2f}, silencing R {r_['p7R']:.2f} (change {r_['p7R']-r_['p0R']:.2f}); control L {r_['p0L']:.2f}, silencing L {r_['p7L']:.2f} (change {r_['p7L']-r_['p0L']:.2f}) spikes/s along CD_response")

# %% md
# ### figs2ij-no-response-trials
# > In no-response trials, activity along CD_delay is attenuated during the delay and activity along
# > D_go still increases after the Go cue, but activity along CD_response does not develop.
#
# PT-silencing sessions passing inclusion; control correct trials against unperturbed
# no-response trials (held-out). CD_delay as the mean over the delay (T_go - 1.2, T_go) in
# lick-right trials (normalized: lick-right 1, lick-left 0), D_go and CD_response as the change
# across the Go cue (200 ms windows).

# %% tags=["claim:figs2ij-no-response-trials"]
W3 = {"cdd_delay": (0, -1.2, 0), "cdr_ch": (1, 0, 0.2, -0.2, 0), "dgo_ch": (2, 0, 0.2, -0.2, 0)}
for incl in ("incl_a", "incl_b"):
    tm = trial_measures(S[(S.exp == "PT silencing") & S[incl]].session, W3)
    tm = tm[(tm.ptype == 0) & ~tm.early & (tm.hit | tm.nolick)].copy()
    tm["grp"] = np.where(tm.hit, "correct", "noresp")
    print(f"\ninclusion {incl}: sessions {tm.session.nunique()}; trials", tm.groupby(["grp", "side"]).size().to_dict())
    R_ = tm[tm.side == "R"]
    for col in ("cdd_delay", "cdr_ch"):
        bd = boot_diff(R_, "grp", col, "correct", "noresp", "figs2ij-no-response-trials")
        print(f"  lick-right {col}: correct {R_[R_.grp=='correct'][col].mean():.3f}, no response {R_[R_.grp=='noresp'][col].mean():.3f}; p (correct <= no response) = {np.mean(bd <= 0):.3f}")
    nr = tm[tm.grp == "noresp"]
    arr = nest(nr.assign(c=0), "c", "dgo_ch")
    bm = ig.hboot_fast(arr, lambda d: d[0].mean(), rng=rng("figs2ij-no-response-trials", 1))
    print(f"  D_go change in no-response trials: {nr.dgo_ch.mean():.3f}, 95% bootstrap interval [{np.percentile(bm,2.5):.3f}, {np.percentile(bm,97.5):.3f}]; correct trials {tm[tm.grp=='correct'].dgo_ch.mean():.3f}")
EOF
cat > $TMPDIR/nb/part8.py <<'EOF'
# %% md
# ## Figure S1 session-based claims
#
# Sessions: the stimulation and perturbation sessions (78 + 51 = 129 in this dandiset, the n = 129
# of the Figure S1 legends) that pass inclusion.
#
# ### figs1h-mode-angles
# > Without explicit orthogonalization, CD_delay and CD_response are far from parallel and closer
# > to orthogonal, and D_go is near orthogonal to both.

# %% tags=["claim:figs1h-mode-angles"]
for incl in ("incl_a", "incl_b"):
    ss = S[S.group129 & S[incl]].session
    A_ = pd.DataFrame([SB[s]["angles"] for s in ss]).astype(float)
    print(f"inclusion {incl}: {len(A_)} sessions; median angles (rad):", A_.median().round(3).to_dict(), "; pi/4 =", round(np.pi / 4, 3))
    print("   quartiles:", A_.quantile([0.25, 0.75]).round(2).to_dict())
A_all = pd.DataFrame([SB[s]["angles"] for s in S[S.group129 & S.ok].session]).astype(float)
print("all 129-group sessions that could be computed:", len(A_all), A_all.median().round(3).to_dict())
print("The 50% split uses the seed of this claim; angles over the five seeds are not recomputed (the split is made while loading).")

# %% md
# ### figs1j-mode-decoding
# > Activity along CD_delay and CD_response decodes lick direction, whereas activity along D_go is
# > non-selective and cannot decode it.
#
# Per session, AUC of held-out correct lick-right against lick-left trials in 50 ms bins, averaged
# over the bins of the window; two-sided signed rank test of the session AUCs against 0.5.

# %% tags=["claim:figs1j-mode-decoding"]
def session_auc(sid, mode, lo, hi):
    s = SB[sid]
    P, trl, held = s["proj"], s["trials"], s["held"]
    cu = (trl.ptype == 0) & trl.hit & ~trl.early
    R_ = held & (cu & trl.right).values
    L_ = held & (cu & trl.left).values
    a = []
    for b0 in np.arange(lo, hi - 1e-9, 0.05):
        m = ig.wmask(tt, b0, b0 + 0.05)
        a.append(ig.auc(P[R_][:, m, mode].mean(1), P[L_][:, m, mode].mean(1)))
    return np.mean(a)
for incl in ("incl_a", "incl_b"):
    ss = S[S.group129 & S[incl]].session
    for name, (mode, lo, hi) in {"CD_delay (-0.6, 0)": (0, -0.6, 0), "CD_response (0, 0.4)": (1, 0, 0.4), "D_go (0, 0.4)": (2, 0, 0.4)}.items():
        a = np.array([session_auc(s, mode, lo, hi) for s in ss])
        print(f"{incl} {name}: mean AUC {np.nanmean(a):.3f} (range {np.nanmin(a):.2f} to {np.nanmax(a):.2f}), signed rank p = {stats.wilcoxon(a - 0.5).pvalue:.2g}, n = {len(a)}")

# %% md
# ### figs1l-trial-correlation
# > On single trials, activity along CD_delay before the Go cue is correlated with activity along
# > CD_response after it, unlike trial-shuffled controls and unlike activity along D_go.
#
# Held-out correct lick-right trials; Pearson's r across trials, mean over sessions. Readings:
# (a) means over (T_go - 0.6, T_go) and (T_go, T_go + 0.4); (b) (T_go - 0.1, T_go) and (T_go,
# T_go + 0.1). Shuffle: trials permuted within session, 1000 times.

# %% tags=["claim:figs1l-trial-correlation"]
def corr_data(ss, side, pre, post):
    out = []
    for sid in ss:
        s = SB[sid]
        P, trl, held = s["proj"], s["trials"], s["held"]
        sel = held & ((trl.ptype == 0) & trl.hit & ~trl.early & (trl.right if side == "R" else trl.left)).values
        if sel.sum() < 5:
            continue
        x = P[sel][:, ig.wmask(tt, *pre), 0].mean(1)
        y = P[sel][:, ig.wmask(tt, *post), 1].mean(1)
        z = P[sel][:, ig.wmask(tt, *post), 2].mean(1)
        out.append((x, y, z))
    return out
ss = S[S.group129 & S.incl_a].session
for rd, pre, post in (("a", (-0.6, 0), (0, 0.4)), ("b", (-0.1, 0), (0, 0.1))):
    for side in ("R", "L"):
        cd = corr_data(ss, side, pre, post)
        r_obs = np.mean([np.corrcoef(x, y)[0, 1] for x, y, z in cd])
        r_go = np.mean([np.corrcoef(x, z)[0, 1] for x, y, z in cd])
        res = []
        for k in range(5):
            g = rng("figs1l-trial-correlation", k)
            sh = np.array([np.mean([np.corrcoef(x, g.permutation(y))[0, 1] for x, y, z in cd]) for _ in range(1000)])
            res.append(np.percentile(sh, 97.5))
        print(f"reading ({rd}) lick-{side}: {len(cd)} sessions; mean r CD_delay-CD_response {r_obs:.3f}; shuffled 97.5th percentile {res[0]:.3f}"
              f" (five seeds {min(res):.3f} to {max(res):.3f}); mean r CD_delay-D_go {r_go:.3f}")
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && sed -i 's/^def recov_stat(d):\n    c, s = d.get(0), d.get(7)\n    return None\n//' part5.py && python - <<'EOF'
s=open('part5.py').read()
s=s.replace('''def recov_stat(d):
    c, s = d.get(0), d.get(7)
    return None
''','')
open('part5.py','w').write(s)
EOF
cat devh.py part5.py part6.py part7.py part8.py > dev58.py; cd - >/dev/null; . $TMPDIR/venv/bin/activate && date -u && time PYTHONPATH=. python -W ignore $TMPDIR/nb/dev58.py 2>&1 | tail -120
```

```
Wed Dec  9 06:36:41 UTC 2026
trials whose first lick precedes the Go cue but are not early-lick trials: 3592 of 105426 non-early trials
lick outcome trials with a first lick after 1.5 s: 309
mice 4 sessions 32 trials 12688
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/dev58.py", line 59, in <module>
    print(pt.groupby(["side", "ptype"]).lick0.agg(["mean", "size"]).round(3))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/pandas/core/groupby/groupby.py", line 869, in __getattr__
    raise AttributeError(
        f"'{type(self).__name__}' object has no attribute '{attr}'"
    )
AttributeError: 'DataFrameGroupBy' object has no attribute 'lick0'. Did you mean: 'licked'?

real	0m1.880s
user	0m2.094s
sys	0m0.407s
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && sed -i 's/pt.groupby(\["side", "ptype"\]).lick0.agg/pt.groupby(["side", "ptype"])["lick0.6"].agg/' part5.py && cat devh.py part5.py part6.py part7.py part8.py > dev58.py; cd - >/dev/null; . $TMPDIR/venv/bin/activate && time PYTHONPATH=. python -W ignore $TMPDIR/nb/dev58.py 2>&1 | tail -120
```

```
trials whose first lick precedes the Go cue but are not early-lick trials: 3592 of 105426 non-early trials
lick outcome trials with a first lick after 1.5 s: 309
mice 4 sessions 32 trials 12688
             mean  size
side ptype             
L    0      0.917  5629
     7      0.439   789
R    0      0.957  5511
     7      0.485   759
lick-R: silencing minus control -0.472; bootstrap p (silencing >= control) 0.000 (five seeds 0.000 to 0.000; 0 means < 0.001)
lick-L: silencing minus control -0.478; bootstrap p (silencing >= control) 0.000 (five seeds 0.000 to 0.000; 0 means < 0.001)

per mouse, proportion of trials with a lick within 0.6 s:
ptype            0     7
subject side            
SC008   L     0.99  0.90
        R     1.00  0.76
SC009   L     0.88  0.37
        R     0.93  0.25
SC020   L     0.91  0.11
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/part9.py <<'EOF'
# %% md
# ## Figure 6: stimulation of PPN/MRN-Th axons
#
# ### fig6b-stimulation-triggers-licks
# > Brief photostimulation of PPN/MRN-Th axons in thalamus increases licking responses.
#
# Stimulation sessions (bilateral and unilateral). Proportion of trials with the first lick in
# (T_delay + 1.2, T_delay + 1.8), stimulation (type 2) against Go cue omitted (type 1) trials;
# early licks (first lick before T_delay + 1.2) excluded. The files flag the licks after the
# stimulation as LickEarly (finding-stimulation-lick-direction), so the flag is not used here.

# %% tags=["claim:fig6b-stimulation-triggers-licks"]
st6 = alltr[alltr.exp.str.contains("PPN stim") & alltr.ptype.isin([1, 2]) & ~alltr.early & (alltr.GoodTrials > 0)].copy()
st6["v"] = st6.lick_stimwin.astype(float)
print("mice", st6.subject.nunique(), "sessions", st6.session.nunique(), "trials", st6.groupby("ptype").size().to_dict())
print("proportion with a first lick in the window: omitted", round(st6[st6.ptype == 1].v.mean(), 4), "; stimulation", round(st6[st6.ptype == 2].v.mean(), 4))
ps = [np.mean(boot_diff(st6, "ptype", "v", 2, 1, "fig6b-stimulation-triggers-licks", k) <= 0) for k in range(5)]
print(f"bootstrap p (stimulation <= omitted) {ps[0]:.3f}; five seeds {min(ps):.3f} to {max(ps):.3f} (0 means < 0.001)")
pm = st6.groupby(["subject", "ptype"]).v.mean().unstack()
print("per mouse (1 omitted, 2 stimulation):"); print(pm.round(3).T.to_string())
print("mice with a higher proportion under stimulation:", int((pm[2] > pm[1]).sum()), "of", len(pm))

# %% md
# ### figs6h-stim-licks-decline
# > The proportion of stimulation-triggered licks decreases over sessions, as these licks were not
# > rewarded.
#
# Per mouse, the proportion of stimulation trials with a first lick in the window, per session in
# date order; slope of a least-squares line over the session index.

# %% tags=["claim:figs6h-stim-licks-decline"]
s6 = st6[st6.ptype == 2].copy()
s6["date"] = pd.to_datetime(s6.session.str.split("_").str[1], format="%m%d%y")
per = s6.groupby(["subject", "date"]).v.mean().reset_index()
sl = []
for m, d in per.groupby("subject"):
    d = d.sort_values("date")
    licked_any = d.v.sum() > 0
    slope = stats.linregress(np.arange(len(d)), d.v).slope if len(d) >= 2 else np.nan
    sl.append(dict(mouse=m, sessions=len(d), licked=licked_any, slope=slope, first=d.v.iloc[0], last=d.v.iloc[-1]))
sl = pd.DataFrame(sl)
print(sl.round(3).to_string())
lk = sl[sl.licked & sl.slope.notna()]
print(f"mice that licked to stimulation with >= 2 sessions: {len(lk)}; negative slope in {int((lk.slope < 0).sum())}")

# %% md
# ### Stimulation sessions, session-based
#
# Sessions of the stimulation experiments passing inclusion (a); sessions with
# stimulation-triggered licks are those with at least one stimulation trial with a first lick in
# (T_delay + 1.2, T_delay + 1.8). Projections of stimulation and omitted trials are aligned to the
# normal Go cue time (T_delay + 1.2).

# %%
W6 = {"dgo50": (2, 0, 0.05, -0.05, 0), "dgo100": (2, 0, 0.1, -0.1, 0), "cdr50": (1, 0, 0.05, -0.05, 0),
      "cdr100": (1, 0, 0.1, -0.1, 0), "cdd_pre": (0, -0.1, 0), "cdd_post": (0, 0.3, 0.4),
      "cdd_late": (0, 0.1, 0.2), "dgo200": (2, 0, 0.2), "cdr_post100": (1, 0, 0.1), "cdd_post100": (0, 0, 0.1)}
st_sess = S[S.exp.str.contains("PPN stim")]
tm6_all = trial_measures(st_sess[st_sess.ok].session, W6)
tm6_all["grp"] = np.select([(tm6_all.ptype == 2) & tm6_all.lick_stimwin, (tm6_all.ptype == 2) & ~tm6_all.lick_stimwin,
                            tm6_all.ptype == 1, (tm6_all.ptype == 0) & tm6_all.hit], ["stimlick", "stimnolick", "omit", "gocue"], "other")
tm6_all = tm6_all[~tm6_all.early]
nl = tm6_all[tm6_all.grp == "stimlick"].groupby("session").size()
st_sess = st_sess.assign(n_stimlick=st_sess.session.map(nl).fillna(0).astype(int))
for k_ in (1, 2, 3, 6):
    print(f"sessions with >= {k_} stimulation-triggered licks: all {int((st_sess.n_stimlick >= k_).sum())}, passing inclusion (a) {int(((st_sess.n_stimlick >= k_) & st_sess.incl_a).sum())}, (b) {int(((st_sess.n_stimlick >= k_) & st_sess.incl_b).sum())}")
ss6 = st_sess[(st_sess.n_stimlick >= 1) & st_sess.incl_a].session
tm6 = tm6_all[tm6_all.session.isin(ss6)]
print("fig6e sessions:", len(ss6), "mice", tm6.subject.nunique(), "; trials", tm6.groupby("grp").size().to_dict())

# %% md
# ### fig6e-stimulation-mode-switch
# > In trials with stimulation-triggered licks, ALM activity changes along D_go and CD_response, and
# > activity along CD_delay collapses, as after the Go cue, within 50 ms of stimulation and before
# > movement.
#
# Change in the 50 ms (and 100 ms) after stimulation from the same length before, stimulation
# trials followed by a lick against Go cue omitted trials; hierarchical bootstrap, p = fraction of
# resamples in which the omitted change is at least the stimulation change. CD_response in
# lick-right trials (and lick-left shown). Collapse of CD_delay: the lick-right minus lick-left
# difference of the CD_delay projection in (T_go + 0.3, T_go + 0.4) against (T_go - 0.1, T_go).

# %% tags=["claim:fig6e-stimulation-mode-switch"]
def stimtest(d, col, claim, a="stimlick", b="omit", k=0):
    bd = boot_diff(d, "grp", col, a, b, claim, k)
    return d[d.grp == a][col].mean(), d[d.grp == b][col].mean(), np.mean(bd <= 0)
for col, sub in (("dgo50", tm6), ("dgo100", tm6), ("cdr50", tm6[tm6.side == "R"]), ("cdr100", tm6[tm6.side == "R"]),
                 ("cdr50", tm6[tm6.side == "L"]), ("cdr100", tm6[tm6.side == "L"])):
    side = "" if sub is tm6 else (" lick-right" if (sub.side == "R").all() else " lick-left")
    ps = [stimtest(sub, col, "fig6e-stimulation-mode-switch", k=k)[2] for k in range(5)]
    a, b, _ = stimtest(sub, col, "fig6e-stimulation-mode-switch")
    print(f"{col}{side}: stim followed by lick {a:.3f}, omitted {b:.3f}; p = {ps[0]:.3f} (five seeds {min(ps):.3f} to {max(ps):.3f})")
for grp in ("stimlick", "omit", "gocue"):
    d = tm6[tm6.grp == grp]
    pre = d[d.side == "R"].cdd_pre.mean() - d[d.side == "L"].cdd_pre.mean()
    post = d[d.side == "R"].cdd_post.mean() - d[d.side == "L"].cdd_post.mean()
    late = d[d.side == "R"].cdd_late.mean() - d[d.side == "L"].cdd_late.mean()
    print(f"CD_delay R - L in {grp}: before {pre:.3f}; (0.1, 0.2) s {late:.3f}; (0.3, 0.4) s {post:.3f}; n R {int((d.side=='R').sum())}, L {int((d.side=='L').sum())}")

# %% md
# ### fig6e-no-lick-and-omitted
# > In stimulation trials without licks the activity changes are much attenuated, and no change
# > occurs in Go cue omitted trials.

# %% tags=["claim:fig6e-no-lick-and-omitted"]
for col, sub in (("dgo50", tm6), ("dgo100", tm6), ("cdr50", tm6[tm6.side == "R"]), ("cdr100", tm6[tm6.side == "R"])):
    a, b, p = stimtest(sub, col, "fig6e-no-lick-and-omitted", "stimlick", "stimnolick")
    om = sub[sub.grp == "omit"]
    bm = ig.hboot_fast(nest(om.assign(c=0), "c", col), lambda d: d[0].mean(), rng=rng("fig6e-no-lick-and-omitted", 1))
    print(f"{col}{'' if sub is tm6 else ' lick-right'}: stim with lick {a:.3f}, stim without lick {b:.3f} (p no-lick >= lick {p:.3f});"
          f" omitted {om[col].mean():.3f} [{np.percentile(bm,2.5):.3f}, {np.percentile(bm,97.5):.3f}]")

# %% md
# ### figs6n-dgo-predicts-licks
# > Trial by trial, the amplitude of activity along D_go predicts whether stimulation triggers a
# > lick, significantly in 4 of 7 sessions.
#
# Sessions with more than five stimulation-triggered-lick trials; AUC of the D_go change in the
# 100 ms after stimulation, lick against no lick; bootstrap of trials (1000), p = fraction of
# resamples with AUC <= 0.5.

# %% tags=["claim:figs6n-dgo-predicts-licks"]
for incl in ("incl_a", "incl_b", "ok"):
    ss = st_sess[(st_sess.n_stimlick > 5) & st_sess[incl]].session
    res = []
    for k in range(5):
        g = rng("figs6n-dgo-predicts-licks", k)
        n_sig = 0
        out = []
        for sid in ss:
            d = tm6_all[(tm6_all.session == sid)]
            a_ = d[d.grp == "stimlick"].dgo100.values
            b_ = d[d.grp == "stimnolick"].dgo100.values
            bs_ = np.array([ig.auc(a_[g.integers(0, len(a_), len(a_))], b_[g.integers(0, len(b_), len(b_))]) for _ in range(1000)])
            p = np.mean(bs_ <= 0.5)
            out.append((sid, len(a_), len(b_), round(ig.auc(a_, b_), 3), round(p, 3)))
            n_sig += p < 0.05
        res.append(n_sig)
        if k == 0:
            print(f"{incl}: {len(ss)} sessions; significant {n_sig}")
            for o in out:
                print("   ", o)
    print("   significant sessions over five seeds:", res)

# %% md
# ### figs6k-population-similarity
# > ALM population activity after stimulation-triggered licks resembles that after the Go cue, with
# > both increases and decreases in spike rate.
#
# Cells of the fig6e sessions with Go cue (correct, type 0), stimulation-followed-by-lick and
# omitted trials of both directions; population vector the mean of the two directions; Pearson's r
# across cells at each 10 ms bin in (T_go, T_go + 0.4), averaged. Rates raw and minus each cell's
# mean in (T_go - 0.1, T_go). All trials are used (no subsampling to equal numbers).

# %% tags=["claim:figs6k-population-similarity"]
need = ("p0Rhit", "p0Lhit", "p2Rlick", "p2Llick", "p1R", "p1L")
c6 = U[U.session.isin(ss6) & U.pyr & U.cond.apply(lambda c: all(k in c for k in need))]
print("cells:", len(c6), "(legend: 211)")
M6 = {k: np.stack([c[k] for c in c6.cond]) for k in need}
go = (M6["p0Rhit"] + M6["p0Lhit"]) / 2
sti = (M6["p2Rlick"] + M6["p2Llick"]) / 2
om = (M6["p1R"] + M6["p1L"]) / 2
post = np.nonzero(ig.wmask(tt, 0, 0.4))[0]
pre = ig.wmask(tt, -0.1, 0)
for name, f in (("raw", lambda x: x), ("baseline-subtracted", lambda x: x - x[:, pre].mean(1, keepdims=True))):
    G, Sx, O = f(go), f(sti), f(om)
    r_s = np.mean([np.corrcoef(G[:, i], Sx[:, i])[0, 1] for i in post])
    r_o = np.mean([np.corrcoef(G[:, i], O[:, i])[0, 1] for i in post])
    print(f"{name}: mean r Go cue vs stim-lick {r_s:.3f}; Go cue vs omitted {r_o:.3f}")
chg = lambda x: x[:, ig.wmask(tt, 0, 0.4)].mean(1) - x[:, pre].mean(1)
print("cells increasing / decreasing after the Go cue (mean change > 0 / < 0):", int((chg(go) > 0).sum()), "/", int((chg(go) < 0).sum()),
      "; after stim-lick:", int((chg(sti) > 0).sum()), "/", int((chg(sti) < 0).sum()),
      "; correlation of the per-cell changes, Go cue vs stim-lick:", round(np.corrcoef(chg(go), chg(sti))[0, 1], 3))

# %% md
# ### figs6op-dgo-cddelay-shape-cdresponse
# > Activity along CD_response after the Go cue or stimulation depends on both the D_go increase and
# > the CD_delay activity before it.
#
# S6O: across 1000 hierarchical bootstrap resamples of the stimulation-followed-by-lick trials
# (lick-right), Pearson's r between the mean CD_response change and the mean D_go change (50 and
# 100 ms); the interval is the Fisher interval for 1000 resamples. S6P: single trials pooled over
# the fig6e sessions; mean CD_delay and CD_response in (T_go, T_go + 0.1); Fisher LDA of lick-right
# against lick-left; slope of the boundary in the (CD_delay, CD_response) plane.

# %% tags=["claim:figs6op-dgo-cddelay-shape-cdresponse"]
d = tm6[(tm6.grp == "stimlick") & (tm6.side == "R")]
for w in ("50", "100"):
    arr = {}
    for (m, s), dd in d.groupby(["subject", "session"]):
        arr.setdefault(m, []).append({0: dd[[f"cdr{w}", f"dgo{w}"]].values})
    g = rng("figs6op-dgo-cddelay-shape-cdresponse")
    xs = []
    mice = list(arr)
    for _ in range(1000):
        acc = []
        for mi in g.integers(0, len(mice), len(mice)):
            ss_ = arr[mice[mi]]
            for si in g.integers(0, len(ss_), len(ss_)):
                v = ss_[si][0]
                acc.append(v[g.integers(0, len(v), len(v))])
        xs.append(np.concatenate(acc).mean(0))
    xs = np.array(xs)
    r = np.corrcoef(xs[:, 0], xs[:, 1])[0, 1]
    z = np.arctanh(r); se = 1 / np.sqrt(len(xs) - 3)
    print(f"S6O {w} ms: r = {r:.3f} [{np.tanh(z - 1.96*se):.3f}, {np.tanh(z + 1.96*se):.3f}]")
def lda_slope(dd):
    X = dd[["cdd_post100", "cdr_post100"]].values
    y = (dd.side == "R").values
    mu1, mu0 = X[y].mean(0), X[~y].mean(0)
    Sw = np.cov(X[y].T) * (y.sum() - 1) + np.cov(X[~y].T) * ((~y).sum() - 1)
    w = np.linalg.solve(Sw, mu1 - mu0)
    return -w[0] / w[1], w
for grp in ("gocue", "stimlick", "omit"):
    dd = tm6[tm6.grp == grp]
    s_, w_ = lda_slope(dd)
    print(f"S6P {grp}: n = {len(dd)}; boundary slope {s_:.3f} (weights CD_delay {w_[0]:.3f}, CD_response {w_[1]:.3f}); angle from vertical {np.degrees(np.arctan(1/abs(s_))):.1f} deg")
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/part10.py <<'EOF'
# %% md
# ## Figure 7: perturbation of thalamus-projecting PPN/MRN neurons
#
# ### fig7b-perturbation-blocks-licks
# > Perturbing thalamus-projecting Syn+ or CamKII+ PPN/MRN neurons around the Go cue blocks
# > cue-triggered licks, whereas perturbing Chat+ neurons does not.
#
# All perturbation sessions (ALM and midbrain recordings). Control (type 0) against perturbation at
# 0.25 mW (type 3) and 1 mW (type 5), pooled; early-lick trials excluded. Lick window readings:
# (a) 0.6 s, (b) 1.5 s after the Go cue. p = fraction of resamples in which perturbation is at
# least control.

# %% tags=["claim:fig7b-perturbation-blocks-licks"]
pe = alltr[alltr.exp.str.contains("GtACR") & alltr.ptype.isin([0, 3, 5]) & ~alltr.early & (alltr.GoodTrials > 0)].copy()
pe["cond"] = np.where(pe.ptype == 0, "ctrl", "pert")
pe["grp"] = pe.exp.str.split(" ").str[0]
for grp, d in pe.groupby("grp"):
    print(f"{grp}: mice {d.subject.nunique()}, sessions {d.session.nunique()}, trials {d.groupby('ptype').size().to_dict()}")
    for w in ("0.6", "1.5"):
        d = d.assign(v=d[f"lick{w}"].astype(float))
        ps = [np.mean(boot_diff(d, "cond", "v", "pert", "ctrl", "fig7b-perturbation-blocks-licks", k) >= 0) for k in range(5)]
        print(f"   within {w} s: control {d[d.cond=='ctrl'].v.mean():.3f}, perturbation {d[d.cond=='pert'].v.mean():.3f}"
              f" (0.25 mW {d[d.ptype==3].v.mean():.3f}, 1 mW {d[d.ptype==5].v.mean():.3f}); p = {ps[0]:.3f} (five seeds {min(ps):.3f} to {max(ps):.3f})")
print("\nper mouse, within 1.5 s:")
print(pe.groupby(["grp", "subject", "cond"])["lick1.5"].mean().unstack().round(3))

# %% md
# ### figs8c-licks-reduced-after-perturbation
# > Licks remain reduced after the end of PPN/MRN-Th perturbation, unlike after PT-lower silencing.
#
# Reading: proportion of trials with a first lick in (T_go + 0.6, T_go + 1.5), after the laser
# ends, control against perturbation (types 3 and 5), early-lick trials excluded. Variant: the
# same among trials without a lick before T_go + 0.6.

# %% tags=["claim:figs8c-licks-reduced-after-perturbation"]
pe["late"] = (pe.licked & (pe.fl_go >= 0.6) & (pe.fl_go < 1.5)).astype(float)
for grp, d in pe.groupby("grp"):
    ps = [np.mean(boot_diff(d, "cond", "late", "ctrl", "pert", "figs8c-licks-reduced-after-perturbation", k) <= 0) for k in range(5)]
    dc = d[~(d.licked & (d.fl_go < 0.6))]
    pc = np.mean(boot_diff(dc, "cond", "late", "ctrl", "pert", "figs8c-licks-reduced-after-perturbation") <= 0)
    print(f"{grp}: first lick in (0.6, 1.5) s: control {d[d.cond=='ctrl'].late.mean():.3f}, perturbation {d[d.cond=='pert'].late.mean():.3f};"
          f" p (control <= perturbation) = {ps[0]:.3f} (five seeds {min(ps):.3f} to {max(ps):.3f})")
    print(f"     among trials without a lick by 0.6 s: control {dc[dc.cond=='ctrl'].late.mean():.3f} (n {int((dc.cond=='ctrl').sum())}),"
          f" perturbation {dc[dc.cond=='pert'].late.mean():.3f} (n {int((dc.cond=='pert').sum())}); p = {pc:.3f}")

# %% md
# ### fig7c-alm-go-response-lost
# > ALM neurons lose their Go cue response when thalamus-projecting Syn+ or CamKII+ PPN/MRN neurons
# > are perturbed, but not when Chat+ neurons are.
#
# Putative pyramidal ALM cells of each group. Go cue response per cell: rate in the 100 ms after
# minus the 100 ms before the Go cue, early-lick trials excluded, all outcomes. Perturbation is the
# mean of the 0.25 and 1 mW responses where both exist. Go-up cells: single-neuron latency
# (Poisson rule, 5 ms window) under 50 ms with an increase, computed on all unperturbed correct
# trials. Criterion: grand-average perturbation response below half of control for Syn+ and
# CamKII+, at least half for Chat+.

# %% tags=["claim:fig7c-alm-go-response-lost"]
pc_ = U[U.exp.str.contains("GtACR") & U.pyr].copy()
pc_["grp"] = pc_.exp.str.split(" ").str[0]
pc_["ctrl"] = pc_.go_resp.apply(lambda d: d.get(0, np.nan))
pc_["pert"] = pc_.go_resp.apply(lambda d: np.nanmean([d.get(3, np.nan), d.get(5, np.nan)]) if (3 in d or 5 in d) else np.nan)
pc_["goup"] = (pc_.latall5 < 50) & (pc_.latallsign5 > 0)
pc_["goup40"] = (pc_.lat5 < 50) & (pc_.latsign5 > 0)
for grp, d in pc_.groupby("grp"):
    for sel_name, sel in (("go-up cells", d.goup), ("all cells", d.goup | ~d.goup)):
        x = d[sel & d.pert.notna()]
        p = stats.wilcoxon(x.ctrl, x.pert).pvalue if len(x) > 1 else np.nan
        print(f"{grp} {sel_name}: n = {len(x)}; control {x.ctrl.mean():.2f}, perturbation {x.pert.mean():.2f} spikes/s; ratio {x.pert.mean()/x.ctrl.mean():.2f}; signed rank p = {p:.2g}")
    print(f"   {grp}: go-up cells {int(d.goup.sum())} of {len(d)} (with >= 40 trials per direction and a 40-trial subsample: {int(d.goup40.sum())} of {int(d.lat5.notna().sum() + (d.lat5.isna() & d.n40).sum())})")
print("expected CamKII+: 44 go-up cells (tolerance 4) of 635 (63.5)")

# %% md
# ### Perturbation sessions, session-based (fig7d, fig7e, fig7f)
#
# CamKII+ perturbation sessions in ALM passing inclusion. First, the timing of the laser: the
# paper's Methods start the perturbation at T_delay + 0.6 s (T_go - 0.6 s); the files describe it
# as starting 600 ms after the Go cue. The mean D_go projection of perturbation and control trials
# around both times shows which.

# %%
W7 = {"dgo50": (2, 0, 0.05, -0.05, 0), "dgo100": (2, 0, 0.1, -0.1, 0), "cdr50": (1, 0, 0.05, -0.05, 0),
      "cdr100": (1, 0, 0.1, -0.1, 0), "cdd50": (0, 0, 0.05, -0.05, 0), "cdd100": (0, 0, 0.1, -0.1, 0),
      "dgo_go": (2, 0, 0.2), "dgo_on": (2, -0.6, -0.4), "dgo_preon": (2, -0.8, -0.6), "dgo_on2": (2, 0.6, 0.8), "dgo_preon2": (2, 0.4, 0.6)}
for incl in ("incl_a", "incl_b"):
    ss7 = S[(S.exp == "CamKII GtACR") & S[incl]].session
    print(incl, "CamKII ALM sessions:", len(ss7), "mice", S[S.session.isin(ss7)].mouse.nunique())
ss7 = S[(S.exp == "CamKII GtACR") & S.incl_a].session
tm7 = trial_measures(ss7, W7)
tm7 = tm7[tm7.ptype.isin([0, 3, 5]) & ~tm7.early].copy()
tm7["cond"] = np.where(tm7.ptype == 0, "ctrl", "pert")
for c, d in tm7.groupby("cond"):
    print(f"{c}: D_go (T_go-0.6, T_go-0.4) minus (T_go-0.8, T_go-0.6): {(d.dgo_on - d.dgo_preon).mean():.3f};"
          f" (T_go+0.6, T_go+0.8) minus (T_go+0.4, T_go+0.6): {(d.dgo_on2 - d.dgo_preon2).mean():.3f}; n = {len(d)}")
allp = []
for sid in ss7:
    s = SB[sid]; trl = s["trials"]; h = s["held"]
    for c, m in (("ctrl", (trl.ptype == 0) & ~trl.early), ("pert", trl.ptype.isin([3, 5]) & ~trl.early)):
        allp.append((c, s["proj"][h & m.values][:, :, 2].mean(0)))
fig, ax = plt.subplots(figsize=(6, 3))
for c in ("ctrl", "pert"):
    y = np.nanmean([p for cc, p in allp if cc == c], 0)
    ax.plot(tt, y, label=c)
    print(c, "mean D_go trace range:", np.round(np.nanmin(y), 2), "to", np.round(np.nanmax(y), 2))
ax.axvline(-0.6, ls=":", c="k"); ax.axvline(0, c="k", lw=0.5); ax.axvline(0.6, ls=":", c="k"); ax.legend(); ax.set_xlabel("s from Go cue"); ax.set_ylabel("D_go (normalized)")
plt.show()

# %% md
# ### fig7d-modes-go-response-lost
# > In activity space, the Go cue response disappears along all directions during PPN/MRN-Th
# > perturbation.
#
# Change along each direction in the 50 and 100 ms after the Go cue from the same length before,
# control against perturbation, per lick direction; p = fraction of resamples in which the control
# change is at most the perturbation change.

# %% tags=["claim:fig7d-modes-go-response-lost"]
for col in ("dgo50", "dgo100", "cdr50", "cdr100", "cdd50", "cdd100"):
    for side in ("R", "L"):
        d = tm7[tm7.side == side]
        bd = boot_diff(d, "cond", col, "ctrl", "pert", "fig7d-modes-go-response-lost")
        print(f"{col} lick-{side}: control {d[d.cond=='ctrl'][col].mean():.3f}, perturbation {d[d.cond=='pert'][col].mean():.3f}; p = {np.mean(bd <= 0):.3f}")
for col in ("dgo100", "cdr100"):
    d = tm7[tm7.side == "R"]
    ps = [np.mean(boot_diff(d, "cond", col, "ctrl", "pert", "fig7d-modes-go-response-lost", k) <= 0) for k in range(5)]
    print(col, "lick-right, five seeds:", np.round(ps, 3))
for incl in ("incl_b",):
    tb_ = trial_measures(S[(S.exp == "CamKII GtACR") & S[incl]].session, W7)
    tb_ = tb_[tb_.ptype.isin([0, 3, 5]) & ~tb_.early].assign(cond=lambda x: np.where(x.ptype == 0, "ctrl", "pert"))
    for col in ("dgo100", "cdr100"):
        d = tb_[tb_.side == "R"]
        print(f"inclusion (b) {col} lick-right: p = {np.mean(boot_diff(d, 'cond', col, 'ctrl', 'pert', 'fig7d-modes-go-response-lost') <= 0):.3f}")

# %% md
# ### fig7e-attenuation-predicts-no-lick
# > Larger attenuation of the Go cue response corresponds to a lower probability of licking.
#
# Logistic regression of lick (a lick outcome) on the mean D_go projection in 200 ms windows, over
# the control and perturbation trials of the CamKII+ sessions pooled (an assumption: perturbation
# trials alone have almost no licks). Readings: (a) D_go in (T_go, T_go + 0.2) alone; (b) with D_go
# at laser onset (T_go - 0.6, T_go - 0.4). Hierarchical bootstrap of the Go cue coefficient,
# p = fraction of resamples with a coefficient <= 0.

# %% tags=["claim:fig7e-attenuation-predicts-no-lick"]
def logit(X, y, iters=50):
    X = np.column_stack([np.ones(len(X)), X])
    b = np.zeros(X.shape[1])
    for _ in range(iters):
        p = 1 / (1 + np.exp(-X @ b))
        W = p * (1 - p) + 1e-9
        H = X.T @ (X * W[:, None]) + 1e-6 * np.eye(X.shape[1])
        b = b + np.linalg.solve(H, X.T @ (y - p))
    return b
tm7["y"] = tm7.licked.astype(float)
print("lick proportion: control", round(tm7[tm7.cond == 'ctrl'].y.mean(), 3), "; perturbation", round(tm7[tm7.cond == 'pert'].y.mean(), 3))
for rd, cols in (("a", ["dgo_go"]), ("b", ["dgo_go", "dgo_on"])):
    b0 = logit(tm7[cols].values, tm7.y.values)
    arr = {}
    for (m, s), dd in tm7.groupby(["subject", "session"]):
        arr.setdefault(m, []).append(dd[cols + ["y"]].values)
    res = []
    for k in range(5):
        g = rng("fig7e-attenuation-predicts-no-lick", k)
        mice = list(arr); co = []
        for _ in range(1000):
            acc = []
            for mi in g.integers(0, len(mice), len(mice)):
                ss_ = arr[mice[mi]]
                for si in g.integers(0, len(ss_), len(ss_)):
                    v = ss_[si]; acc.append(v[g.integers(0, len(v), len(v))])
            v = np.concatenate(acc)
            co.append(logit(v[:, :-1], v[:, -1])[1])
        res.append(np.mean(np.array(co) <= 0))
    print(f"reading ({rd}): coefficients {np.round(b0, 3)} (intercept, {', '.join(cols)}); p = {res[0]:.3f} (five seeds {min(res):.3f} to {max(res):.3f})")
pt7 = tm7[tm7.cond == "pert"]
b_p = logit(pt7[["dgo_go"]].values, pt7.y.values)
print("perturbation trials alone: licks", int(pt7.y.sum()), "of", len(pt7), "; coefficient", np.round(b_p, 3))

# %% md
# ### fig7f-onset-not-correlated
# > The amplitude of the laser-onset response along D_go is not correlated with the loss of the Go
# > cue response.
#
# Perturbation trials of the CamKII+ sessions: Pearson's r between D_go at laser onset
# (T_go - 0.6, T_go - 0.4) and at the Go cue (T_go, T_go + 0.2); hierarchical bootstrap, p =
# fraction of resamples with r <= 0 (the legend's null that the coefficient is below 0).
# Variant: onset as the change from (T_go - 0.8, T_go - 0.6), and loss as the session's control
# Go cue D_go minus the trial's.

# %% tags=["claim:fig7f-onset-not-correlated"]
pt7 = pt7.copy()
pt7["onset_ch"] = pt7.dgo_on - pt7.dgo_preon
ctrl_go = tm7[tm7.cond == "ctrl"].groupby("session").dgo_go.mean()
pt7["loss"] = pt7.session.map(ctrl_go) - pt7.dgo_go
for name, (xc, yc) in (("main", ("dgo_on", "dgo_go")), ("variant", ("onset_ch", "loss"))):
    r0 = np.corrcoef(pt7[xc], pt7[yc])[0, 1]
    arr = {}
    for (m, s), dd in pt7.groupby(["subject", "session"]):
        arr.setdefault(m, []).append(dd[[xc, yc]].values)
    res = []
    for k in range(5):
        g = rng("fig7f-onset-not-correlated", k); mice = list(arr); rs = []
        for _ in range(1000):
            acc = []
            for mi in g.integers(0, len(mice), len(mice)):
                ss_ = arr[mice[mi]]
                for si in g.integers(0, len(ss_), len(ss_)):
                    v = ss_[si]; acc.append(v[g.integers(0, len(v), len(v))])
            v = np.concatenate(acc); rs.append(np.corrcoef(v[:, 0], v[:, 1])[0, 1])
        res.append(np.mean(np.array(rs) <= 0))
    print(f"{name}: r = {r0:.3f} over {len(pt7)} trials, {pt7.session.nunique()} sessions; p = {res[0]:.3f} (five seeds {min(res):.3f} to {max(res):.3f})")
EOF
cd $TMPDIR/nb && cat devh.py part5.py part6.py part9.py part10.py > dev9.py; cd - >/dev/null; . $TMPDIR/venv/bin/activate && date -u && time PYTHONPATH=. python -W ignore $TMPDIR/nb/dev9.py 2>&1 | grep -v "^\s*(" | tail -150
```

```
Wed Dec  9 06:40:06 UTC 2026
trials whose first lick precedes the Go cue but are not early-lick trials: 3592 of 105426 non-early trials
lick outcome trials with a first lick after 1.5 s: 309
mice 4 sessions 32 trials 12688
             mean  size
side ptype             
L    0      0.917  5629
     7      0.439   789
R    0      0.957  5511
     7      0.485   759
lick-R: silencing minus control -0.472; bootstrap p (silencing >= control) 0.000 (five seeds 0.000 to 0.000; 0 means < 0.001)
lick-L: silencing minus control -0.478; bootstrap p (silencing >= control) 0.000 (five seeds 0.000 to 0.000; 0 means < 0.001)

per mouse, proportion of trials with a lick within 0.6 s:
ptype            0     7
subject side            
SC008   L     0.99  0.90
        R     1.00  0.76
SC009   L     0.88  0.37
        R     0.93  0.25
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
s=open('inagaki.py').read()
s=s.replace('''            if k == 2:
                groups[f"p{k}{side}lick"]''','''        if k == 2:
            groups["p2lick"] = ne & (trials.ptype.values == 2) & trials.lick_stimwin.values
            groups["p2nolick"] = ne & (trials.ptype.values == 2) & ~trials.lick_stimwin.values
        for side, sm in ():
            if k == 2:
                groups[f"p{k}{side}lick"]''')
s=s.replace('''    df["right"] = (df.HitR + df.ErrR + df.NoLickR) > 0
    df["left"] = (df.HitL + df.ErrL + df.NoLickL) > 0''','''    # Trial type (instructed direction) from the outcome flags; early-lick trials carry no flag,
    # so their trial type is unknown (both False).
    df["right"] = (df.HitR + df.ErrR + df.NoLickR) > 0
    df["left"] = (df.HitL + df.ErrL + df.NoLickL) > 0''')
open('inagaki.py','w').write(s)
EOF
sed -n '/for k in sorted(trials.ptype.unique()):/,/for u in units:/p' inagaki.py | head -20
```

```
for k in sorted(trials.ptype.unique()):
        for side, sm in (("R", trials.right.values), ("L", trials.left.values)):
            groups[f"p{k}{side}"] = ne & (trials.ptype.values == k) & sm & ~define
            groups[f"p{k}{side}hit"] = groups[f"p{k}{side}"] & trials.hit.values
        if k == 2:
            groups["p2lick"] = ne & (trials.ptype.values == 2) & trials.lick_stimwin.values
            groups["p2nolick"] = ne & (trials.ptype.values == 2) & ~trials.lick_stimwin.values
        for side, sm in ():
            if k == 2:
                groups[f"p{k}{side}lick"] = groups[f"p{k}{side}"] & trials.lick_stimwin.values
                groups[f"p{k}{side}nolick"] = groups[f"p{k}{side}"] & ~trials.lick_stimwin.values
    for u in units:
        for k in sorted(trials.ptype.unique()):
            ck = ne & (trials.ptype.values == k)
            r["go_resp"][int(k)] = gr[ck].mean() / 0.1
            if k in (0,):
                continue
            for lo, hi in ((0.0, 1.0), (0.0, 0.6), (-0.6, 0.0), (-0.6, 0.6)):
                c = counts_in(trials, u, lo, hi)
                r[f"p{k}_{lo}_{hi}"] = selectivity_p(c[c0], c[ck])
```

**Agent calls Bash**

```bash
python - <<'EOF'
s=open('inagaki.py').read()
s=s.replace('''        for side, sm in ():
            if k == 2:
                groups[f"p{k}{side}lick"] = groups[f"p{k}{side}"] & trials.lick_stimwin.values
                groups[f"p{k}{side}nolick"] = groups[f"p{k}{side}"] & ~trials.lick_stimwin.values
''','')
open('inagaki.py','w').write(s)
EOF
cd $TMPDIR/nb && python - <<'EOF'
s=open('part2a.py').read()
s=s.replace('''print(pd.crosstab([t12.ptype, w.rename("first lick in (Td+1.2, Td+1.8)")],
                  [t12.LickEarly.rename("LickEarly"), (flags > 0).rename("has outcome")]))''','''print(pd.crosstab([t12.ptype, w.rename("first lick in (Td+1.2, Td+1.8)")],
                  [t12.LickEarly.rename("LickEarly"), (flags > 0).rename("has outcome")]))
# Trials flagged LickEarly carry none of the six outcome flags, which are the only record of the
# trial type (instructed lick direction): the trial type of every early-lick trial is unknown.
allflags = alltr[["HitR", "HitL", "ErrR", "ErrL", "NoLickR", "NoLickL"]].sum(1)
print("\\nearly-lick trials (LickEarly = 1):", int(alltr.LickEarly.sum()), "; with any outcome flag:", int(((alltr.LickEarly == 1) & (allflags > 0)).sum()))
print("non-early trials without any outcome flag:", int(((alltr.LickEarly == 0) & (allflags == 0)).sum()))''')
open('part2a.py','w').write(s)
s=open('part9.py').read()
# fig6e: drop side-based CD rows, add thresholds
s=s.replace('''ss6 = st_sess[(st_sess.n_stimlick >= 1) & st_sess.incl_a].session
tm6 = tm6_all[tm6_all.session.isin(ss6)]
print("fig6e sessions:", len(ss6), "mice", tm6.subject.nunique(), "; trials", tm6.groupby("grp").size().to_dict())''','''ss6 = st_sess[(st_sess.n_stimlick >= 1) & st_sess.incl_a].session
tm6 = tm6_all[tm6_all.session.isin(ss6)]
print("fig6e sessions:", len(ss6), "mice", tm6.subject.nunique(), "; trials", tm6.groupby("grp").size().to_dict())
print("stimulation trials followed by a lick with a known trial type:", int((tm6[tm6.grp == "stimlick"].right | tm6[tm6.grp == "stimlick"].left).sum()))''')
s=s.replace('''# Change in the 50 ms (and 100 ms) after stimulation from the same length before, stimulation
# trials followed by a lick against Go cue omitted trials; hierarchical bootstrap, p = fraction of
# resamples in which the omitted change is at least the stimulation change. CD_response in
# lick-right trials (and lick-left shown). Collapse of CD_delay: the lick-right minus lick-left
# difference of the CD_delay projection in (T_go + 0.3, T_go + 0.4) against (T_go - 0.1, T_go).''','''# Change in the 50 ms (and 100 ms) after stimulation from the same length before, stimulation
# trials followed by a lick against Go cue omitted trials; hierarchical bootstrap, p = fraction of
# resamples in which the omitted change is at least the stimulation change. The trial type of
# stimulation trials followed by a lick is not in the files (finding-stimulation-lick-direction),
# so CD_response, which is read in lick-right trials, and the convergence of the lick-right and
# lick-left CD_delay traces cannot be computed; the change along CD_response is shown over all
# such trials, without the trial type, as a variant only. Sessions: at least 1 stimulation-triggered
# lick (main), at least 2 and at least 3 (variants).''')
s=s.replace('''for col, sub in (("dgo50", tm6), ("dgo100", tm6), ("cdr50", tm6[tm6.side == "R"]), ("cdr100", tm6[tm6.side == "R"]),
                 ("cdr50", tm6[tm6.side == "L"]), ("cdr100", tm6[tm6.side == "L"])):
    side = "" if sub is tm6 else (" lick-right" if (sub.side == "R").all() else " lick-left")
    ps = [stimtest(sub, col, "fig6e-stimulation-mode-switch", k=k)[2] for k in range(5)]
    a, b, _ = stimtest(sub, col, "fig6e-stimulation-mode-switch")
    print(f"{col}{side}: stim followed by lick {a:.3f}, omitted {b:.3f}; p = {ps[0]:.3f} (five seeds {min(ps):.3f} to {max(ps):.3f})")
for grp in ("stimlick", "omit", "gocue"):
    d = tm6[tm6.grp == grp]
    pre = d[d.side == "R"].cdd_pre.mean() - d[d.side == "L"].cdd_pre.mean()
    post = d[d.side == "R"].cdd_post.mean() - d[d.side == "L"].cdd_post.mean()
    late = d[d.side == "R"].cdd_late.mean() - d[d.side == "L"].cdd_late.mean()
    print(f"CD_delay R - L in {grp}: before {pre:.3f}; (0.1, 0.2) s {late:.3f}; (0.3, 0.4) s {post:.3f}; n R {int((d.side=='R').sum())}, L {int((d.side=='L').sum())}")''','''for col in ("dgo50", "dgo100"):
    ps = [stimtest(tm6, col, "fig6e-stimulation-mode-switch", k=k)[2] for k in range(5)]
    a, b, _ = stimtest(tm6, col, "fig6e-stimulation-mode-switch")
    print(f"{col}: stim followed by lick {a:.3f}, omitted {b:.3f}; p = {ps[0]:.3f} (five seeds {min(ps):.3f} to {max(ps):.3f})")
for kmin in (2, 3):
    ssk = st_sess[(st_sess.n_stimlick >= kmin) & st_sess.incl_a].session
    tk = tm6_all[tm6_all.session.isin(ssk)]
    for col in ("dgo50", "dgo100"):
        a, b, p = stimtest(tk, col, "fig6e-stimulation-mode-switch")
        print(f"   sessions with >= {kmin} stim licks ({len(ssk)}): {col} stim-lick {a:.3f}, omitted {b:.3f}, p = {p:.3f}")
for col in ("cdr50", "cdr100"):
    a, b, p = stimtest(tm6, col, "fig6e-stimulation-mode-switch")
    print(f"variant, trial type unknown: {col} stim followed by lick {a:.3f} (both directions mixed), omitted {b:.3f}; p = {p:.3f}")
print("Go cue trials (correct), for reference: D_go change 50 ms", round(tm6[tm6.grp == 'gocue'].dgo50.mean(), 3), "; 100 ms", round(tm6[tm6.grp == 'gocue'].dgo100.mean(), 3))''')
s=s.replace('''for col, sub in (("dgo50", tm6), ("dgo100", tm6), ("cdr50", tm6[tm6.side == "R"]), ("cdr100", tm6[tm6.side == "R"])):
    a, b, p = stimtest(sub, col, "fig6e-no-lick-and-omitted", "stimlick", "stimnolick")
    om = sub[sub.grp == "omit"]
    bm = ig.hboot_fast(nest(om.assign(c=0), "c", col), lambda d: d[0].mean(), rng=rng("fig6e-no-lick-and-omitted", 1))
    print(f"{col}{'' if sub is tm6 else ' lick-right'}: stim with lick {a:.3f}, stim without lick {b:.3f} (p no-lick >= lick {p:.3f});"
          f" omitted {om[col].mean():.3f} [{np.percentile(bm,2.5):.3f}, {np.percentile(bm,97.5):.3f}]")''','''# D_go only: the trial type of stimulation trials followed by a lick is unknown, so the
# lick-right CD_response change cannot be computed for them (shown for omitted trials).
for col, sub in (("dgo50", tm6), ("dgo100", tm6), ("cdr50", tm6[tm6.side == "R"]), ("cdr100", tm6[tm6.side == "R"])):
    om = sub[sub.grp == "omit"]
    bm = ig.hboot_fast(nest(om.assign(c=0), "c", col), lambda d: d[0].mean(), rng=rng("fig6e-no-lick-and-omitted", 1))
    if col.startswith("dgo"):
        a, b, p = stimtest(sub, col, "fig6e-no-lick-and-omitted", "stimlick", "stimnolick")
        print(f"{col}: stim with lick {a:.3f}, stim without lick {b:.3f} (p no-lick >= lick {p:.3f});"
              f" omitted {om[col].mean():.3f} [{np.percentile(bm,2.5):.3f}, {np.percentile(bm,97.5):.3f}]")
    else:
        print(f"{col} lick-right: omitted {om[col].mean():.3f} [{np.percentile(bm,2.5):.3f}, {np.percentile(bm,97.5):.3f}]; stim without lick {sub[sub.grp=='stimnolick'][col].mean():.3f}")''')
s=s.replace('''need = ("p0Rhit", "p0Lhit", "p2Rlick", "p2Llick", "p1R", "p1L")''','''need = ("p0Rhit", "p0Lhit", "p2lick", "p1R", "p1L")''')
s=s.replace('''sti = (M6["p2Rlick"] + M6["p2Llick"]) / 2''','''sti = M6["p2lick"]  # trial type unknown: all stimulation trials followed by a lick''')
s=s.replace('''# Cells of the fig6e sessions with Go cue (correct, type 0), stimulation-followed-by-lick and
# omitted trials of both directions; population vector the mean of the two directions;''','''# Cells of the fig6e sessions with Go cue (correct, type 0), stimulation-followed-by-lick and
# omitted trials; population vector the mean of the two directions (for stimulation trials
# followed by a lick, whose trial type is unknown, the mean over all of them);''')
i=s.index('# %% md\n# ### figs6op')
s=s[:i]
open('part9.py','w').write(s)
EOF
grep -c "" part9.py; cat devh.py part5.py part6.py part10.py > dev10.py; cd - >/dev/null; . $TMPDIR/venv/bin/activate && time PYTHONPATH=. python -W ignore $TMPDIR/nb/dev10.py 2>&1 | sed -n '/^Chat:/,$p;/^CamKII:/,$p;/^hsyn:/,$p' | sort -u | head -0; PYTHONPATH=. python -W ignore $TMPDIR/nb/dev10.py 2>&1 | tail -60
```

```
186

real	0m20.326s
user	0m20.500s
sys	0m0.441s
       alt      sil      exc     
       sum size sum size sum size
mouse                            
SC008  110  229  54  229  56  229
SC009  116  293  63  293  53  293
SC020   73  166  39  166  34  166
SC028  101  281  61  281  40  281
depth (z) of all putative pyramidal PT-session cells: mean 747 sd 198 range 224 to 1177
window (a): one test: 117 cells, depth 792 +/- 187 um; per trial type: 135 cells, depth 782 +/- 188
window (b): one test: 95 cells, depth 795 +/- 174 um; per trial type: 103 cells, depth 787 +/- 170
expected 56 cells (5.6), 821 +/- 185 um
                                       sessions  five_cells  incl_a  incl_b
exp                                                                        
CamKII GtACR                                 20          19      12      17
Chat GtACR                                    8           8       6       8
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && sed -i 's/(d.lat5.isna() \& d.n40).sum()/(d.lat5.isna() \& (d.nR >= 40) \& (d.nL >= 40)).sum()/' part10.py && cat devh.py part5.py part6.py part10.py > dev10.py; cd - >/dev/null; . $TMPDIR/venv/bin/activate && PYTHONPATH=. python -W ignore $TMPDIR/nb/dev10.py 2>&1 | sed -n '/go-up cells: n/,$p'; date -u
```

```
CamKII go-up cells: n = 64; control 9.30, perturbation 2.85 spikes/s; ratio 0.31; signed rank p = 2.3e-08
CamKII all cells: n = 635; control 1.37, perturbation 0.37 spikes/s; ratio 0.27; signed rank p = 9.6e-06
   CamKII: go-up cells 64 of 635 (with >= 40 trials per direction and a 40-trial subsample: 44 of 549)
Chat go-up cells: n = 52; control 11.37, perturbation 11.06 spikes/s; ratio 0.97; signed rank p = 0.55
Chat all cells: n = 222; control 1.04, perturbation 0.92 spikes/s; ratio 0.88; signed rank p = 0.99
   Chat: go-up cells 52 of 222 (with >= 40 trials per direction and a 40-trial subsample: 47 of 222)
hsyn go-up cells: n = 148; control 7.89, perturbation 2.66 spikes/s; ratio 0.34; signed rank p = 1.8e-13
hsyn all cells: n = 744; control 1.68, perturbation 0.59 spikes/s; ratio 0.35; signed rank p = 6e-05
   hsyn: go-up cells 148 of 744 (with >= 40 trials per direction and a 40-trial subsample: 96 of 719)
expected CamKII+: 44 go-up cells (tolerance 4) of 635 (63.5)
incl_a CamKII ALM sessions: 12 mice 4
incl_b CamKII ALM sessions: 17 mice 4
ctrl: D_go (T_go-0.6, T_go-0.4) minus (T_go-0.8, T_go-0.6): 0.088; (T_go+0.6, T_go+0.8) minus (T_go+0.4, T_go+0.6): -0.395; n = 2308
pert: D_go (T_go-0.6, T_go-0.4) minus (T_go-0.8, T_go-0.6): 0.816; (T_go+0.6, T_go+0.8) minus (T_go+0.4, T_go+0.6): 0.866; n = 801
ctrl mean D_go trace range: -0.66 to 1.7
pert mean D_go trace range: -0.58 to 1.5
dgo50 lick-R: control 0.296, perturbation 0.108; p = 0.143
dgo50 lick-L: control 0.342, perturbation 0.238; p = 0.268
dgo100 lick-R: control 0.905, perturbation 0.448; p = 0.065
dgo100 lick-L: control 0.978, perturbation 0.454; p = 0.087
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python - <<'EOF'
s=open('part10.py').read()
s=s.replace('tm7["y"] = tm7.licked.astype(float)','tm7["y"] = (tm7.hit | tm7.err).astype(float)')
s=s.replace('''for grp, d in pc_.groupby("grp"):
    for sel_name, sel in (("go-up cells", d.goup), ("all cells", d.goup | ~d.goup)):''','''for grp, d in pc_.groupby("grp"):
    for sel_name, sel in (("go-up cells (40-trial rule)", d.goup40), ("go-up cells (all trials)", d.goup), ("all cells", d.goup | ~d.goup)):''')
s=s.replace('''# mean of the 0.25 and 1 mW responses where both exist. Go-up cells: single-neuron latency
# (Poisson rule, 5 ms window) under 50 ms with an increase, computed on all unperturbed correct
# trials.''','''# mean of the 0.25 and 1 mW responses where both exist. Go-up cells: single-neuron latency
# (Poisson rule, 5 ms window) under 50 ms with an increase, computed as in the Methods on cells
# with at least 40 correct trials of each direction and 40 subsampled (main; Extracellular
# recording analysis, paragraph 4), or on all unperturbed correct trials of every cell (variant).''')
open('part10.py','w').write(s)
EOF
cat devh.py part5.py part6.py part10.py > dev10.py; cd - >/dev/null; . $TMPDIR/venv/bin/activate && PYTHONPATH=. python -W ignore $TMPDIR/nb/dev10.py 2>&1 | sed -n '/go-up cells (40/,/^hsyn all/p;/lick proportion: control/,$p'; date -u
```

```
CamKII go-up cells (40-trial rule): n = 44; control 11.17, perturbation 3.20 spikes/s; ratio 0.29; signed rank p = 4.2e-07
CamKII go-up cells (all trials): n = 64; control 9.30, perturbation 2.85 spikes/s; ratio 0.31; signed rank p = 2.3e-08
CamKII all cells: n = 635; control 1.37, perturbation 0.37 spikes/s; ratio 0.27; signed rank p = 9.6e-06
   CamKII: go-up cells 64 of 635 (with >= 40 trials per direction and a 40-trial subsample: 44 of 549)
Chat go-up cells (40-trial rule): n = 47; control 11.35, perturbation 10.86 spikes/s; ratio 0.96; signed rank p = 0.37
Chat go-up cells (all trials): n = 52; control 11.37, perturbation 11.06 spikes/s; ratio 0.97; signed rank p = 0.55
Chat all cells: n = 222; control 1.04, perturbation 0.92 spikes/s; ratio 0.88; signed rank p = 0.99
   Chat: go-up cells 52 of 222 (with >= 40 trials per direction and a 40-trial subsample: 47 of 222)
hsyn go-up cells (40-trial rule): n = 96; control 8.94, perturbation 3.27 spikes/s; ratio 0.37; signed rank p = 4.9e-11
hsyn go-up cells (all trials): n = 148; control 7.89, perturbation 2.66 spikes/s; ratio 0.34; signed rank p = 1.8e-13
hsyn all cells: n = 744; control 1.68, perturbation 0.59 spikes/s; ratio 0.35; signed rank p = 6e-05
lick proportion: control 0.754 ; perturbation 0.498
reading (a): coefficients [0.451 0.494] (intercept, dgo_go); p = 0.000 (five seeds 0.000 to 0.000)
reading (b): coefficients [ 0.322  0.601 -0.36 ] (intercept, dgo_go, dgo_on); p = 0.000 (five seeds 0.000 to 0.000)
perturbation trials alone: licks 399 of 801 ; coefficient [-0.04   0.228]
main: r = 0.440 over 801 trials, 12 sessions; p = 0.000 (five seeds 0.000 to 0.000)
variant: r = -0.255 over 801 trials, 12 sessions; p = 0.996 (five seeds 0.996 to 0.999)
Wed Dec  9 06:43:36 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/part11.py <<'EOF'
# %% md
# ## Midbrain recordings during perturbation (fig7c-ppn-cells-perturbed, figs8f)
#
# The files give one location per session ("MB" for the midbrain probe) and no brain area per
# unit (finding-unit-locations). As an assumption, every unit of the midbrain probe in the
# CamKII+ perturbation sessions is taken as a PPN/MRN cell: the probe and the optical fiber
# targeted PPN/MRN ("fiber at PPN" in the files). The CamKII+ ALM sessions are read again for the
# 40 Hz analysis.

# %%
def pert_units(path_sel):
    out = []
    ids = meta[path_sel].sort_values("path").asset_id.tolist()
    for aid, m, t, units in ig.iter_sessions(ids):
        cu = ig.correct_unperturbed(t)
        R, L = (cu & t.right).values, (cu & t.left).values
        ne = (~t.early & (t.GoodTrials > 0)).values
        c0 = ne & (t.ptype.values == 0)
        cp = ne & t.ptype.isin([3, 5]).values
        for u in units:
            r = dict(session=m["session"], mouse=m["subject"], location=m["location"], uid=u["uid"], width=u["width"],
                     n40=bool(R.sum() >= 40 and L.sum() >= 40), n_ctrl=int(c0.sum()), n_pert=int(cp.sum()))
            b1 = ig.binned(t, u, ig.WIN1, 0.001)
            if r["n40"]:
                g = np.random.default_rng(seed("fig7c-ppn-cells-perturbed") + zlib.crc32(m["session"].encode()) + u["uid"])
                sR = g.choice(np.nonzero(R)[0], 40, replace=False); sL = g.choice(np.nonzero(L)[0], 40, replace=False)
                r["lat"], r["latsign"] = ig.poisson_latency(b1[sR], b1[sL], 5)
            for lo, hi in ((-0.6, 0.0), (-0.6, 0.6)):
                c = ig.counts_in(t, u, lo, hi)
                r[f"p_{lo}_{hi}"] = ig.selectivity_p(c[c0], c[cp])
                r[f"d_{lo}_{hi}"] = np.sign(c[cp].mean() - c[c0].mean())
            gr = (ig.counts_in(t, u, 0, 0.1) - ig.counts_in(t, u, -0.1, 0)) / 0.1
            r["go_ctrl"], r["go_pert"] = gr[c0].mean(), gr[cp].mean()
            bl = ig.binned(t, u, (-0.6, 0.6), 0.001) * 1000.0
            r["psth_ctrl"], r["psth_pert"] = bl[c0].mean(0), bl[cp].mean(0)
            out.append(r)
    return pd.DataFrame(out)
t0 = time.time()
PU = pert_units((meta.exp == "CamKII GtACR"))
print("units read:", PU.groupby("location").size().to_dict(), "in", round(time.time() - t0), "s")
def amp40(x):
    f = np.fft.rfftfreq(len(x), 0.001)
    F = np.fft.rfft(x - x.mean()) / len(x) * 2
    k = np.argmin(np.abs(f - 40))
    return np.abs(F[k]), np.angle(F[k])

# %% md
# ### fig7c-ppn-cells-perturbed
# > Among PPN/MRN cells with Go cue latency under 50 ms, stGtACR1 perturbation excites 23 of 45
# > time-locked to the laser and silences 13 of 45, and the Go cue response is abolished in both.
#
# Cells analysed: midbrain units with at least 40 correct trials of each direction; latency by the
# Poisson rule (40 trials subsampled, 5 ms window); cells with a Go cue increase under 50 ms.
# Ranksum of spike counts, control against perturbation (0.25 and 1 mW), windows (a) (T_go - 0.6,
# T_go) and (b) (T_go - 0.6, T_go + 0.6). Abolished: perturbation-trial Go cue response not above
# 0 by signed rank (two-sided p >= 0.05 or a median at most 0).

# %% tags=["claim:fig7c-ppn-cells-perturbed"]
mb = PU[PU.location == "MB"]
an = mb[mb.n40]
fast = an[(an.lat < 50) & (an.latsign > 0)]
print(f"midbrain units {len(mb)} in {mb.session.nunique()} sessions, {mb.mouse.nunique()} mice; analysed (>= 40 trials per direction) {len(an)}; Go cue increase < 50 ms: {len(fast)}")
print("expected: 45 (4.5) of 292 (29); excited 23 (2), silenced 13 (1)")
for rd, w in (("a", "-0.6_0.0"), ("b", "-0.6_0.6")):
    exc = fast[(fast[f"p_{w}"] < 0.05) & (fast[f"d_{w}"] > 0)]
    sil = fast[(fast[f"p_{w}"] < 0.05) & (fast[f"d_{w}"] < 0)]
    print(f"window ({rd}): excited {len(exc)}, silenced {len(sil)}")
    for name, d in (("excited", exc), ("silenced", sil)):
        if len(d) > 1:
            p = stats.wilcoxon(d.go_pert).pvalue
            print(f"   {name}: Go cue response control median {d.go_ctrl.median():.2f}, perturbation median {d.go_pert.median():.2f} spikes/s; signed rank vs 0 p = {p:.3g}")
print("by mouse (analysed, fast):", an.groupby("mouse").size().to_dict(), fast.groupby("mouse").size().to_dict())

# %% md
# ### figs8f-sinusoidal-modulation
# > PPN/MRN neurons follow the 40 Hz laser modulation, which is attenuated in ALM.
#
# 40 Hz amplitude of the mean rate during the perturbation (T_go - 0.6, T_go + 0.6), perturbation
# minus control, for the fast PPN/MRN cells of fig7c-ppn-cells-perturbed and the ALM go-up cells
# of fig7c-alm-go-response-lost (40-trial rule, putative pyramidal); two-sided ranksum.

# %% tags=["claim:figs8f-sinusoidal-modulation"]
almc = PU[PU.location == "ALM"].merge(pc_[["session", "uid", "goup40", "pyr"]], on=["session", "uid"])
almc = almc[almc.goup40 & almc.pyr]
res = {}
for name, d in (("PPN/MRN", fast), ("ALM", almc)):
    inc = np.array([amp40(a)[0] - amp40(b)[0] for a, b in zip(d.psth_pert, d.psth_ctrl)])
    res[name] = inc
    print(f"{name}: n = {len(d)}; 40 Hz amplitude increase median {np.median(inc):.2f} spikes/s (range {inc.min():.2f} to {inc.max():.2f})")
print("ranksum p =", stats.ranksums(res["PPN/MRN"], res["ALM"]).pvalue)
EOF
cd $TMPDIR/nb && cat devh.py part5.py part6.py part10.py part11.py > dev11.py; cd - >/dev/null; . $TMPDIR/venv/bin/activate && PYTHONPATH=. python -W ignore $TMPDIR/nb/dev11.py 2>&1 | sed -n '/units read/,$p'; date -u
```

```
units read: {'ALM': 765, 'MB': 357} in 42 s
midbrain units 357 in 15 sessions, 4 mice; analysed (>= 40 trials per direction) 264; Go cue increase < 50 ms: 70
expected: 45 (4.5) of 292 (29); excited 23 (2), silenced 13 (1)
window (a): excited 57, silenced 8
   excited: Go cue response control median 4.81, perturbation median 1.25 spikes/s; signed rank vs 0 p = 0.036
   silenced: Go cue response control median 9.66, perturbation median 0.19 spikes/s; signed rank vs 0 p = 0.125
window (b): excited 53, silenced 13
   excited: Go cue response control median 4.81, perturbation median 1.25 spikes/s; signed rank vs 0 p = 0.0275
   silenced: Go cue response control median 8.51, perturbation median 0.54 spikes/s; signed rank vs 0 p = 0.00781
by mouse (analysed, fast): {'HI211': 25, 'HI212': 128, 'HI214': 55, 'HI215': 56} {'HI212': 42, 'HI214': 21, 'HI215': 7}
PPN/MRN: n = 70; 40 Hz amplitude increase median 24.40 spikes/s (range -0.68 to 261.65)
ALM: n = 44; 40 Hz amplitude increase median 0.74 spikes/s (range -0.17 to 11.77)
ranksum p = 1.168391364228835e-10
Wed Dec  9 06:45:38 UTC 2026
```

**Agent calls Bash**

```bash
cd  && grep -n "^- id:" claims/inagaki-2022.yaml | awk '{print $3}' | tr '\n' ' '; echo; grep -c "^- id:" claims/inagaki-2022.yaml; python tools/entry.py --help 2>&1 | head -20; ls questions/ | grep inag
```

```
fig1-selective-neurons fig1-selectivity-switch fig1d-population-selectivity-correlation fig1f-selectivity-explained figs1i-activity-explained fig1g-mode-latencies fig1g-precede-tongue figs1h-mode-angles figs1j-mode-decoding figs1l-trial-correlation figs1ef-conductance-increase fig2c-ptlower-silencing-licks figs2d-ptlower-lick-recovery fig2e-ptlower-modulated-cells fig2-silenced-cell-depth fig2g-ptlower-cdresponse-not-dgo figs2g-network-effect figs2ij-no-response-trials fig3b-thalamus-earlier-than-alm fig3c-short-latency-segregated fig3e-alm-silencing-thalamus-delay fig3f-thalamus-go-response-unchanged fig3-m1-latency-similar figs3d-auditory-task-latency-order fig4b-ppn-widespread-projection fig4d-ppnth-no-medulla figs4h-ppnth-glutamatergic figs4l-ppn-to-vm-synapses fig5a-fast-go-responses figs5d-ppn-fast-fraction fig5d-subcortical-earlier-than-thalamus fig5e-dgo-ppn-first fig5f-cdresponse-simultaneous-later fig5e-ppn-before-thalamus fig5g-ppn-cue-specific figs5g-thalamus-cue-specific fig6b-stimulation-triggers-licks fig6c-stimulation-correct-direction figs6g-unilateral-correct-direction fig6d-orofacial-onsets fig6e-stimulation-mode-switch fig6e-no-lick-and-omitted figs6n-dgo-predicts-licks figs6k-population-similarity figs6op-dgo-cddelay-shape-cdresponse figs6h-stim-licks-decline figs7b-muscimol-blocks-licks figs7c-muscimol-alm-go-response fig7b-perturbation-blocks-licks figs8c-licks-reduced-after-perturbation fig7c-ppn-cells-perturbed fig7c-alm-go-response-lost fig7d-modes-go-response-lost fig7e-attenuation-predicts-no-lick fig7f-onset-not-correlated figs7ik-fake-cue figs8f-sinusoidal-modulation 
57
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/e
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python - <<'EOF'
s=open('part2b.py').read()
s=s.replace('''print("Mean rate over the trial (spikes/s):"''','''print("Units with spikes whose trial id is beyond the trial table:", int((U.n_out > 0).sum()), "in", U[U.n_out > 0].session.nunique(), "sessions;",
      "spikes dropped:", int(U.n_out.sum()))
print(U[U.n_out > 0].groupby("session").agg(units=("uid", "size"), spikes=("n_out", "sum"), max_trial=("max_trial", "max"), n_trials=("n_trials", "first")).head(10))
print("Mean rate over the trial (spikes/s):"''')
open('part2b.py','w').write(s)
EOF
grep -n "n_out" part2b.py | head -3
```

```
36:print("Units with spikes whose trial id is beyond the trial table:", int((U.n_out > 0).sum()), "in", U[U.n_out > 0].session.nunique(), "sessions;",
37:      "spikes dropped:", int(U.n_out.sum()))
38:print(U[U.n_out > 0].groupby("session").agg(units=("uid", "size"), spikes=("n_out", "sum"), max_trial=("max_trial", "max"), n_trials=("n_trials", "first")).head(10))
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/header.md <<'EOF'
Paper: Inagaki HK, Chen S, Ridder MC, et al. (2022) A midbrain-thalamus-cortex circuit reorganizes
cortical dynamics to initiate movement. Cell 185:1065-1081, doi:10.1016/j.cell.2022.02.006.

Dataset: DANDI:000221, version 0.220307.1320 (doi:10.48324/dandi.000221/0.220307.1320), streamed
from the archive. The paper cites no version. Two versions are published, 0.220303.1653 and
0.220307.1320; their asset lists are identical (same 263 paths and sizes), so the newest is pinned.

Claims: `claims/inagaki-2022.yaml`, written from the accepted author manuscript (NIHMS1784450,
PMC8990337) with its STAR Methods, legends and Table S1.

The dandiset holds 263 files: 262 sessions (one session is deposited twice) of the tactile
delayed-response task, extracellular spikes with a trial table. ALM recordings during PT-lower
silencing (32 sessions), PPN/MRN-Th stimulation (77) and PPN/MRN-Th perturbation (51), and
midbrain recordings (102). There are no thalamus, M1, auditory-task, whole-cell, video, anatomy or
slice data, and no lick times beyond each trial's first lick.

| Claim | Tested here |
|---|---|
| fig1-selective-neurons, fig1-selectivity-switch, fig1d-population-selectivity-correlation, fig1f-selectivity-explained, figs1i-activity-explained, fig1g-mode-latencies | tested (ALM, all sessions) |
| figs1h-mode-angles, figs1j-mode-decoding, figs1l-trial-correlation | tested (session-based) |
| fig2c-ptlower-silencing-licks, figs2d-ptlower-lick-recovery, fig2e-ptlower-modulated-cells, fig2-silenced-cell-depth, fig2g-ptlower-cdresponse-not-dgo, figs2g-network-effect, figs2ij-no-response-trials | tested |
| fig6b-stimulation-triggers-licks, figs6h-stim-licks-decline, fig6e-stimulation-mode-switch, fig6e-no-lick-and-omitted, figs6n-dgo-predicts-licks, figs6k-population-similarity | tested |
| fig7b-perturbation-blocks-licks, figs8c-licks-reduced-after-perturbation, fig7c-alm-go-response-lost, fig7d-modes-go-response-lost, fig7e-attenuation-predicts-no-lick, fig7f-onset-not-correlated | tested |
| fig7c-ppn-cells-perturbed, figs8f-sinusoidal-modulation | tested, assuming the midbrain probe units are PPN/MRN cells |
| fig1g-precede-tongue, fig6d-orofacial-onsets | blocked: no video in the dandiset |
| figs1ef-conductance-increase | blocked: no whole-cell recordings |
| fig3b, fig3c, fig3e, fig3f, figs5g-thalamus-cue-specific | blocked: no thalamus recordings |
| fig3-m1-latency-similar, figs3d-auditory-task-latency-order, figs7b-muscimol-blocks-licks, figs7c-muscimol-alm-go-response, figs7ik-fake-cue | blocked: no auditory-task, M1 or muscimol sessions |
| fig4b, fig4d, figs4h, figs4l | blocked: anatomy, in situ hybridization and slice data are not in the dandiset |
| fig5a-fast-go-responses, figs5d-ppn-fast-fraction | blocked: no brain area per midbrain unit |
| fig5d, fig5e-dgo-ppn-first, fig5f, fig5e-ppn-before-thalamus | blocked: need thalamus units (and areas per midbrain unit) |
| fig5g-ppn-cue-specific | blocked: the different-tone and omitted-cue trials are not labelled (code 9, "all other conditions") |
| fig6c-stimulation-correct-direction, figs6g-unilateral-correct-direction, figs6op-dgo-cddelay-shape-cdresponse | blocked: the lick direction and the trial type of stimulation-triggered-lick trials are not in the files |
EOF
python - <<'EOF'
import os
T=os.environ.get('TMPDIR','/tmp')+'/nb/'
h=open(T+'header.md').read()
s=open(T+'part1.py').read()
s=s.replace('# HEADER_PLACEHOLDER', "\n".join('# '+l if l else '#' for l in h.splitlines()))
open(T+'part1.py','w').write(s)
EOF
grep -n "Paper: Inagaki" $TMPDIR/nb/part1.py
```

```
4:# Paper: Inagaki HK, Chen S, Ridder MC, et al. (2022) A midbrain-thalamus-cortex circuit reorganizes
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/conclusions.py <<'EOF'
C = {
"fig1-selective-neurons": "**Result: partially reproduced.** The pool of putative pyramidal ALM neurons with at least 40 correct trials per direction (4762) is within tolerance of 5136, but fewer are selective: 1373 in the delay (0.288) and 2111 in the response epoch (0.443), against 1926 (0.375) and 2641 (0.514). With the 2 spikes/s exclusion the fractions are 0.414 and 0.572, each just outside 10%. The five seeds move the counts by under 50.",
"fig1-selectivity-switch": "**Result: not reproduced.** 106 neurons switch sign under reading (a) and 103 under (b), against 177 (tolerance 17.7); 104 to 113 over five seeds. As a fraction of the pool with the 2 spikes/s exclusion (98 of 2839, 0.0345) it equals the paper's 177/5136.",
"fig1d-population-selectivity-correlation": "**Result: reproduced.** Under both readings the mean within-delay correlation exceeds the delay-by-response correlation, for the selectivity vector (0.792 against 0.411 in reading a) and for each trial type's rate vector (0.935 against 0.541, 0.931 against 0.544).",
"fig1f-selectivity-explained": "**Result: not reproduced.** CD_delay and CD_response explain 40.2 to 41.5% of selectivity with held-out trials and 57.9 to 58.9% with all 40 trials, below the paper's 65.3 to 76.0% under every reading.",
"figs1i-activity-explained": "**Result: not reproduced.** The four modes explain 67.7 to 75.1% of activity under the four readings, below 84.8 to 89.6%.",
"fig1g-mode-latencies": "**Result: reproduced.** D_go changes at 19.8 ms (1 ms bins; 20.0 with 2 ms) and CD_response at 32.5 ms (31.9), both inside the paper's intervals (16 to 24, 18 to 44); five seeds change the means by under 0.3 ms.",
"figs1h-mode-angles": "**Result: reproduced, resting on the choice of sessions.** Median angles over 109 sessions are 0.936 rad (CD_delay, CD_response), 1.476 (D_go, CD_delay) and 1.529 (D_go, CD_response), all above pi/4 (0.785); inclusion (b) gives the same.",
"figs1j-mode-decoding": "**Result: reproduced, resting on the choice of sessions.** Mean AUCs are 0.803 for CD_delay and 0.816 for CD_response (signed rank p = 1.3e-19 each) and 0.507 for D_go (p = 0.64), n = 109; inclusion (b) gives the same.",
"figs1l-trial-correlation": "**Result: reproduced, resting on the choice of sessions.** In lick-right trials the mean correlation between CD_delay before and CD_response after the Go cue is 0.191 (reading a), above the shuffled 97.5th percentile of 0.025, and the CD_delay to D_go correlation is 0.002. Lick-left trials give 0.100.",
"fig2c-ptlower-silencing-licks": "**Result: reproduced.** Silencing lowers the proportion of trials with a lick within 0.6 s from 0.957 to 0.485 (lick-right) and from 0.917 to 0.439 (lick-left); no bootstrap resample under any of five seeds reverses it (p < 0.001).",
"figs2d-ptlower-lick-recovery": "**Result: reproduced.** The silencing effect is 0.475 within 0.6 s and 0.090 within 1.5 s (bootstrap p < 0.001, also on each 3-mouse subset), and the correct rate of silencing trials with a lick is 0.843.",
"fig2e-ptlower-modulated-cells": "**Result: not reproduced.** The pool (969 putative pyramidal cells) is within tolerance of 899, but under every reading more cells change rate: 400 altered, 217 silenced and 183 excited in the 1 s window by one test (343, 188 and 155 in the 0.6 s window), against 248, 150 and 129.",
"fig2-silenced-cell-depth": "**Result: partially reproduced.** Strongly silenced cells lie deep, at 792 +/- 187 um (window a; 795 in window b), within the tolerance of 821, but there are 117 (95 in window b) where the paper has 56.",
"fig2g-ptlower-cdresponse-not-dgo": "**Result: not reproduced.** Silencing attenuates the CD_response change in lick-right trials (0.165 to -0.182, p = 0.033), but it also attenuates the D_go change (0.883 to 0.681, p = 0.029); with correct trials only p = 0.012 and 0.018, and under inclusion (b) both stay below 0.05, so the claimed absence for D_go fails on the claim's test.",
"figs2g-network-effect": "**Result: not reproduced on the criterion as written.** For the 217 putative PT-lower cells the CD_response projection falls in lick-right trials (18.1 to 6.5) but rises toward zero in lick-left trials (-45.3 to -25.5), so it does not fall in both; for the 752 other cells it falls more in lick-right (14.1) than in lick-left trials (12.2). The magnitude of the PT-lower projection shrinks in both trial types; whether that is what the criterion means is asked of a reader.",
"figs2ij-no-response-trials": "**Result: partially reproduced.** In no-response trials CD_delay during the delay is lower (0.633 against 1.115, p = 0.037) and D_go still rises (1.062, interval 0.520 to 1.399), but the lower CD_response change (-0.257 against 0.220) does not reach p < 0.05 (p = 0.093).",
"fig6b-stimulation-triggers-licks": "**Result: partially reproduced.** Stimulation raises the proportion of trials with a first lick in the 0.6 s after it from 0.0146 to 0.0391 (13 of 19 mice), with bootstrap p = 0.003 (0.001 to 0.003 over five seeds), not below the paper's 0.001.",
"figs6h-stim-licks-decline": "**Result: reproduced.** Of 14 mice that licked to stimulation and have at least two sessions, 11 have a negative slope over sessions.",
"fig6e-stimulation-mode-switch": "**Result: not reproduced.** In 33 sessions with stimulation-triggered licks, the D_go change after stimulation followed by a lick (0.181 at 50 ms, 0.246 at 100 ms) does not exceed that of omitted trials (0.078, 0.037) at p < 0.05 (p = 0.347 and 0.192); sessions with at least 2 or 3 such licks give the same. The CD_response and CD_delay parts cannot be tested, as these trials have no trial type in the files.",
"fig6e-no-lick-and-omitted": "**Result: not reproduced.** Stimulation trials without a lick change along D_go as much as those with a lick (0.316 against 0.181 at 50 ms, 0.214 against 0.246 at 100 ms). Omitted trials show no change (intervals include 0).",
"figs6n-dgo-predicts-licks": "**Result: partially reproduced.** Seven sessions have more than five stimulation-triggered licks, as in the paper; the D_go increase predicts the lick significantly in 3 of them under the claim's seed (2 or 3 over five seeds), against 4.",
"figs6k-population-similarity": "FIGS6K",
"fig7b-perturbation-blocks-licks": "**Result: reproduced.** Within 0.6 s of the Go cue, perturbation lowers licking for Syn+ (0.866 to 0.288) and CamKII+ (0.677 to 0.076) mice, p < 0.001, and not for Chat+ mice (0.983 and 0.986, p = 0.555). Within 1.5 s the Syn+ effect is gone (0.906 and 0.978).",
"figs8c-licks-reduced-after-perturbation": "**Result: not reproduced.** First licks between the end of the laser and 1.5 s are more frequent after perturbation (Syn+ 0.690 against 0.040, CamKII+ 0.346 against 0.119), so licks recover after the perturbation in these data.",
"fig7c-alm-go-response-lost": "**Result: reproduced.** In CamKII+ sessions 44 of 635 putative pyramidal ALM cells have a Go cue increase within 50 ms (40-trial rule), as in the paper. Their Go cue response falls to 0.29 of control under perturbation (Syn+ 0.37) and stays at 0.96 for Chat+.",
"fig7d-modes-go-response-lost": "**Result: not reproduced.** In 12 CamKII+ sessions the D_go change in the 100 ms after the Go cue is lower under perturbation (lick-right 0.905 against 0.448) but p = 0.065 (0.065 to 0.088 over seeds; 0.021 under inclusion b), and the CD_response change does not fall (p = 0.85).",
"fig7e-attenuation-predicts-no-lick": "**Result: reproduced, resting on an assumption.** With control and perturbation trials pooled, the D_go coefficient is positive (0.494 alone, 0.601 with the laser-onset term), bootstrap p < 0.001.",
"fig7f-onset-not-correlated": "**Result: not reproduced.** In perturbation trials D_go at laser onset and at the Go cue are correlated (r = 0.440, bootstrap p < 0.001). The variant that relates the onset change to the loss of the Go cue response gives r = -0.255 (p = 0.996).",
"fig7c-ppn-cells-perturbed": "**Result: not reproduced, resting on an assumption.** Of 264 midbrain units with enough trials (292 expected), 70 have a Go cue increase within 50 ms (45 expected); of these 57 (window a) or 53 (window b) are excited and 8 or 13 silenced. The Go cue response of excited cells is reduced (median 4.81 to 1.25 spikes/s) but stays above 0 (p = 0.036).",
"figs8f-sinusoidal-modulation": "**Result: reproduced, resting on an assumption.** The 40 Hz amplitude rises by a median of 24.4 spikes/s in the 70 fast midbrain cells and by 0.74 in the 44 ALM go-up cells (ranksum p = 1.2e-10).",
}
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/part12.py <<'EOF'
# %% md
# ## Blocked claims
#
# - fig1g-precede-tongue, fig6d-orofacial-onsets: the files hold no video or tongue tracking
#   (data_missing).
# - figs1ef-conductance-increase: no whole-cell recordings (data_missing).
# - fig3b-thalamus-earlier-than-alm, fig3c-short-latency-segregated, fig3e-alm-silencing-thalamus-delay,
#   fig3f-thalamus-go-response-unchanged, figs5g-thalamus-cue-specific: no thalamus sessions
#   (data_missing).
# - fig3-m1-latency-similar, figs3d-auditory-task-latency-order, figs7b-muscimol-blocks-licks,
#   figs7c-muscimol-alm-go-response, figs7ik-fake-cue: no auditory-task, M1 or muscimol sessions
#   (data_missing).
# - fig4b-ppn-widespread-projection, fig4d-ppnth-no-medulla, figs4h-ppnth-glutamatergic,
#   figs4l-ppn-to-vm-synapses: anatomy, in situ hybridization and slice recordings are not in the
#   dandiset (data_missing).
# - fig5a-fast-go-responses, figs5d-ppn-fast-fraction: the midbrain units have no brain area, only
#   a session label (MB or SC) and coordinates in an undescribed frame (metadata_insufficient).
# - fig5d-subcortical-earlier-than-thalamus, fig5e-dgo-ppn-first, fig5f-cdresponse-simultaneous-later,
#   fig5e-ppn-before-thalamus: need thalamus units, which are not in the dandiset, and areas for
#   the midbrain units (data_missing).
# - fig5g-ppn-cue-specific: the different-tone and Go cue omitted trials of these sessions are
#   not labelled; they can only be among the trials of code 9, "All other conditions used mainly
#   for exploration" (metadata_insufficient).
# - fig6c-stimulation-correct-direction, figs6g-unilateral-correct-direction: the files keep only
#   the time of the first lick; trials with a stimulation-triggered lick are flagged as early
#   licks with no outcome, so neither the lick direction nor the trial type is recorded
#   (data_missing).
# - figs6op-dgo-cddelay-shape-cdresponse: needs lick-right and lick-left stimulation trials
#   followed by a lick, whose trial type is not recorded (data_missing).

# %% md
# ## Summary
#
# SUMMARY_TABLE
#
# A failure to reproduce here may be a failure of this attempt, not of the paper: see the
# reasoning and the differences from the paper's method.
#
# How the analysis differs from the paper's:
#
# - The dandiset holds 160 ALM sessions (the paper 173); the Figure 1 pool is 4762 neurons
#   (paper 5136).
# - Session-based analyses: the 2 spikes/s exclusion uses the mean rate from 3.0 s before to
#   1.5 s after the Go cue; sessions are included by reading (a) of the claims file, with (b) shown.
#   The legends' 129 sessions are read as the stimulation and perturbation sessions (128 here once
#   the duplicated session is counted once).
# - Early licks in stimulation and omitted trials are first licks before T_delay + 1.2 s, since
#   the files flag the stimulation-triggered licks as early licks.
# - Midbrain units of the CamKII+ perturbation sessions are assumed to be PPN/MRN cells.
# - Five seeds vary the bootstrap and the 40-trial subsamples; the per-cell 20 + 20 split and the
#   per-session 50% split are made once, while loading, under the claim's seed.
#
# What was found about the dataset (cells tagged `finding-*`): one session deposited twice; the
# trial type and lick direction of early-lick trials, which include every stimulation-triggered
# lick, are not recorded; unit positions are mislabelled (z in micrometres described as mm,
# subcortical x and y in another frame described as mm from Bregma, some all missing) and no
# brain area is given per unit; the perturbation code descriptions put the laser 600 ms after the
# Go cue, where the ALM data show its onset 600 ms before; code 9 lumps undocumented conditions;
# some spikes carry a trial id beyond the trial table; the thalamus, M1, auditory-task, video,
# anatomy and slice data of the paper are not in the dandiset.

# %%
print("total runtime", round((time.time() - T_START) / 60, 1), "min; peak memory",
      round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 2), "GB")
EOF
cat > $TMPDIR/nb/build2.py <<'EOF'
import nbformat, re, sys, os
T=os.environ['TMPDIR']+'/nb/'
exec(open(T+'conclusions.py').read())
parts=['part1.py','part2a.py','part2b.py','part3.py','part4.py','part5.py','part6.py','part7.py','part8.py','part9.py','part10.py','part11.py','part12.py']
src="\n".join(open(T+p).read() for p in parts)
cells=[]
for block in re.split(r'^# %%', src, flags=re.M)[1:]:
    head, _, body = block.partition("\n")
    tags = re.findall(r'tags=\[(.*?)\]', head)
    tags = [t.strip().strip('"') for t in tags[0].split(",")] if tags else []
    body = body.strip("\n")
    if head.strip().startswith("md"):
        body = "\n".join(l[2:] if l.startswith("# ") else l.lstrip("#") for l in body.splitlines())
        c = nbformat.v4.new_markdown_cell(body)
    else:
        c = nbformat.v4.new_code_cell(body)
    if tags: c.metadata["tags"] = tags
    cells.append(c)
    for t in tags:
        if t.startswith("claim:") and t[6:] in C:
            cells.append(nbformat.v4.new_markdown_cell(C[t[6:]]))
nb = nbformat.v4.new_notebook(cells=cells)
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nb.metadata["language_info"] = {"name": "python"}
nbformat.write(nb, sys.argv[1])
print(len(cells), "cells")
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd entries/inagaki-2022 && cat > requirements.in <<'EOF'
h5py
matplotlib
numpy
pandas
remfile
scipy
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: inagaki-2022
type: reproduction
title: Midbrain-thalamus-cortex circuit for movement initiation (Inagaki, Chen et al. 2022)
description: Tests the findings of Inagaki, Chen et al. (2022) on dandiset 000221, which holds
  extracellular spikes and trial tables from ALM during PT-lower silencing, PPN/MRN-Th axon
  stimulation and PPN/MRN-Th perturbation, and from the midbrain, in the tactile delayed-response
  task. It tests ALM selectivity and the mode switch at the Go cue, the behavioural and neural
  effects of the three manipulations, and the response of midbrain cells to perturbation. The
  thalamus, M1, auditory-task, video, anatomy and slice data of the paper are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_inagaki_2022.ipynb
  title: Reproducing Inagaki, Chen et al. (2022) from dandiset 000221
  runtime_minutes: 15
helpers:
- inagaki.py
related:
- id: dandi:000221/0.220307.1320
  relation: uses_data
- id: doi:10.1016/j.cell.2022.02.006
  relation: reproduces
EOF
cd $TMPDIR/nb && sed -i 's/^# SUMMARY_TABLE$/# SUMMARY_TABLE/' part12.py && . $TMPDIR/venv/bin/activate && python build2.py entries/inagaki-2022/reproduce_inagaki_2022.ipynb && cd  && python tools/entry.py lock entries/inagaki-2022 2>&1 | tail -5
```

```
118 cells
wrote inagaki-2022/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py check entries/inagaki-2022 2>&1 | tail -20
```

```
Wed Dec  9 06:47:53 UTC 2026
0 error(s)
```

**Agent calls Bash**

```bash
time python tools/entry.py run entries/inagaki-2022 2>&1 | tail -15; date -u
```

```
Installed kernelspec registry-inagaki-2022 in executed/inagaki-2022/.venv/share/jupyter/kernels/registry-inagaki-2022
pass  reproduce_inagaki_2022.ipynb  (654 s)

real	10m57.713s
user	10m26.334s
sys	0m10.974s
Wed Dec  9 06:59:03 UTC 2026
```

**Agent calls Bash**

```bash
ls executed/inagaki-2022/; . $TMPDIR/venv/bin/activate; python - <<'EOF' > $TMPDIR/out.txt
import nbformat
nb=nbformat.read('executed/inagaki-2022/reproduce_inagaki_2022.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    print('=====',tags, c.source[:60].replace('\n',' '))
    for o in c.get('outputs',[]):
        if o.get('output_type')=='stream': print(o['text'][-6000:])
        elif 'data' in o and 'text/plain' in o['data'] and 'image/png' not in o['data']: print(o['data']['text/plain'][-3000:])
        elif o.get('output_type')=='error': print('ERROR', o['ename'], o['evalue'])
EOF
wc -l $TMPDIR/out.txt; grep -n "ERROR\|Warning" $TMPDIR/out.txt | head
```

```
reproduce_inagaki_2022.ipynb
result.json
674 /tmp/claude-1001/out.txt
67:/tmp/claude-1001/ipykernel_37/1890840215.py:15: Pandas4Warning: Starting with pandas version 4.0 all arguments of sum will be keyword-only.
69:/tmp/claude-1001/ipykernel_37/1890840215.py:17: Pandas4Warning: Starting with pandas version 4.0 all arguments of sum will be keyword-only.
84:/tmp/claude-1001/ipykernel_37/1572582604.py:6: Pandas4Warning: Starting with pandas version 4.0 all arguments of sum will be keyword-only.
86:/tmp/claude-1001/ipykernel_37/1572582604.py:11: Pandas4Warning: Starting with pandas version 4.0 all arguments of sum will be keyword-only.
98:entries/inagaki-2022/inagaki.py:428: RuntimeWarning: Mean of empty slice
100:executed/inagaki-2022/.venv/lib/python3.13/site-packages/numpy/_core/_methods.py:142: RuntimeWarning: invalid value encountered in scalar divide
103:entries/inagaki-2022/inagaki.py:428: RuntimeWarning: Mean of empty slice
105:executed/inagaki-2022/.venv/lib/python3.13/site-packages/numpy/_core/_methods.py:142: RuntimeWarning: invalid value encountered in scalar divide
108:entries/inagaki-2022/inagaki.py:428: RuntimeWarning: Mean of empty slice
110:executed/inagaki-2022/.venv/lib/python3.13/site-packages/numpy/_core/_methods.py:142: RuntimeWarning: invalid value encountered in scalar divide
```

**Agent calls Bash**

```bash
grep -v "Warning\|warn\|^\s*$\|ret = \|r\[f\"d\|alltr\[\[" $TMPDIR/out.txt | sed -n 1,140p
```

```
===== [] import os, sys, time, zlib, resource, collections import num
dandiset 000221 version 0.220307.1320
===== [] assets = ig.list_assets()   def read_meta_trials(aid):     h
263 files
===== ['finding-duplicate-session'] # Two files hold the same session: same session id, same spi
                                                      path       session                                   exp  n_units  n_trials
214                   sub-HI159/sub-HI159_ecephys+ogen.nwb  HI159_090418  hsyn PPN stim, condition 2 bilateral       28       487
216  sub-HI159/sub-HI159_ses-HI159-090418_ecephys+ogen.nwb  HI159_090418  hsyn PPN stim, condition 2 bilateral       28       487
spike counts [371548, 371548] identical spike times: True
identical Go cue times: True
===== [] # Count each recording once: keep the file whose name carrie
262 sessions after removing the duplicate
===== ['sanity'] print("Sessions, mice and units by experiment and recording 
Sessions, mice and units by experiment and recording location
                                                sessions  mice  units  trials
exp                                   location                               
CamKII GtACR                          ALM             20     4    765    7536
                                      MB              15     4    357    4479
Chat GtACR                            ALM              8     2    251    3156
PPN recording                         MB              26     4    520   10144
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
grep -v "Warning\|warn\|^\s*$\|ret = \|r\[f\"d\|alltr\[\[\|^  N\[\|r\[\"go_resp\|return \|ipykernel" $TMPDIR/out.txt | sed -n 140,420p | grep -v "^    " | head -230
```

```
lick-right rate  reading (a): mean within-delay r 0.935; mean delay x response r 0.541; within > cross: True
lick-right rate  reading (b): mean within-delay r 0.872; mean delay x response r 0.476; within > cross: True
lick-left rate   reading (a): mean within-delay r 0.931; mean delay x response r 0.544; within > cross: True
lick-left rate   reading (b): mean within-delay r 0.868; mean delay x response r 0.485; within > cross: True
r ranges from -1 to 1; the colour scale covers all values
===== [] pool_df = pd.DataFrame([dict(session=p["session"], uid=p["ui
cells in the cell-pooled analysis: 4762
===== ['claim:fig1f-selectivity-explained'] t0 = time.time() bs = {k: ig.pooled_bootstrap(S_all, B_all, 
time 37 s
sel_held_meanratio    40.2  33.5   45.6              40.2              40.3
sel_held_sumratio     41.5  34.9   47.1              41.5              41.5
sel_all_meanratio     57.9  51.5   62.9              57.8              57.9
sel_all_sumratio      58.9  52.9   64.1              58.8              58.9
expected 71.2 (65.3 to 76.0)
===== ['claim:figs1i-activity-explained'] bs = {k: ig.pooled_bootstrap(S_all, B_all, rng("figs1i-activ
act_sum_meanratio    67.7  63.7   71.5              67.7              67.8
act_sum_sumratio     68.3  64.3   72.2              68.2              68.3
act_avg_meanratio    75.1  71.2   78.6              75.1              75.2
act_avg_sumratio     74.8  70.8   78.6              74.8              74.9
expected 87.4 (84.8 to 89.6)
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python - <<'EOF'
s=open('part9.py').read()
i=s.index('# %% md\n# ### figs6k-population-similarity')
s=s[:i]+'''# %% md
# ### figs6k-population-similarity
# > ALM population activity after stimulation-triggered licks resembles that after the Go cue, with
# > both increases and decreases in spike rate.
#
# Putative pyramidal cells of the fig6e sessions. In each session the same number of trials is
# subsampled for each trial type (Figure S6K legend): as many as the session's stimulation trials
# followed by a lick, drawn from correct Go cue trials (type 0) and Go cue omitted trials. Since
# the trial type of stimulation trials followed by a lick is unknown, the Go cue and omitted
# trials are drawn without regard to direction (the population vector is then a mean over the
# trial types, as in the legend, with the proportions of the session). Pearson's r across cells at
# each 10 ms bin in (T_go, T_go + 0.4), averaged; rates raw (main, the legend's population
# activity vector) and minus each cell's mean in (T_go - 0.1, T_go) (variant).

# %% tags=["claim:figs6k-population-similarity"]
def s6k(k):
    g = rng("figs6k-population-similarity", k)
    G, Sx, O = [], [], []
    for aid, m, t, units in ig.iter_sessions(meta.set_index("session").loc[list(ss6)].asset_id.tolist()):
        ne = ~t.early.values
        masks = {"go": ne & (t.ptype.values == 0) & t.hit.values, "stim": ne & (t.ptype.values == 2) & t.lick_stimwin.values,
                 "om": ne & (t.ptype.values == 1)}
        n = min(int(v.sum()) for v in masks.values())
        pick = {c: g.choice(np.nonzero(v)[0], n, replace=False) for c, v in masks.items()}
        for u in units:
            if not u["width"] > 0.5:
                continue
            b = ig.binned(t, u) / ig.DT
            G.append(b[pick["go"]].mean(0)); Sx.append(b[pick["stim"]].mean(0)); O.append(b[pick["om"]].mean(0))
    return np.array(G), np.array(Sx), np.array(O)
post = np.nonzero(ig.wmask(tt, 0, 0.4))[0]
pre = ig.wmask(tt, -0.1, 0)
res6k = []
for k in range(5):
    go, sti, om = s6k(k)
    row = {}
    for name, f in (("raw", lambda x: x), ("baseline-subtracted", lambda x: x - x[:, pre].mean(1, keepdims=True))):
        Gx, Sxx, Ox = f(go), f(sti), f(om)
        row[name + " go-stim"] = np.nanmean([np.corrcoef(Gx[:, i], Sxx[:, i])[0, 1] for i in post])
        row[name + " go-omit"] = np.nanmean([np.corrcoef(Gx[:, i], Ox[:, i])[0, 1] for i in post])
    res6k.append(row)
    if k == 0:
        chg = lambda x: x[:, ig.wmask(tt, 0, 0.4)].mean(1) - x[:, pre].mean(1)
        print("cells:", len(go), "(legend: 211)")
        print("cells increasing / decreasing after the Go cue:", int((chg(go) > 0).sum()), "/", int((chg(go) < 0).sum()),
              "; after stimulation followed by a lick:", int((chg(sti) > 0).sum()), "/", int((chg(sti) < 0).sum()),
              "; correlation of the per-cell changes:", round(np.corrcoef(chg(go), chg(sti))[0, 1], 3))
print(pd.DataFrame(res6k, index=[f"seed + {1000*k}" for k in range(5)]).round(3))
'''
open('part9.py','w').write(s)
EOF
cat devh.py part5.py part6.py part9.py > dev9b.py; cd - > /dev/null; . $TMPDIR/venv/bin/activate && PYTHONPATH=. python -W ignore $TMPDIR/nb/dev9b.py 2>&1 | sed -n '/^cells:/,$p'; date -u
```

```
Wed Dec  9 06:59:41 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && PYTHONPATH=. python -W ignore $TMPDIR/nb/dev9b.py 2>&1 | tail -15
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/dev9b.py", line 6, in <module>
    import inagaki as ig
ModuleNotFoundError: No module named 'inagaki'
```

**Agent calls Bash**

```bash
cd entries/inagaki-2022 && . $TMPDIR/venv/bin/activate && PYTHONPATH=. python -W ignore $TMPDIR/nb/dev9b.py 2>&1 | sed -n '/^cells:/,$p' | tail -15; date -u
```

```
cells: 939 (legend: 211)
cells increasing / decreasing after the Go cue: 414 / 208 ; after stimulation followed by a lick: 393 / 231 ; correlation of the per-cell changes: 0.409
             raw go-stim  raw go-omit  baseline-subtracted go-stim  baseline-subtracted go-omit
seed + 0           0.199        0.181                        0.128                        0.014
seed + 1000        0.223        0.161                        0.126                       -0.002
seed + 2000        0.203        0.181                        0.123                        0.028
seed + 3000        0.208        0.159                        0.126                        0.006
seed + 4000        0.190        0.145                        0.118                        0.003
Wed Dec  9 07:03:17 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python - <<'EOF'
s=open('part9.py').read()
old=s[s.index('def s6k(k):'):s.index('post = np.nonzero(ig.wmask(tt, 0, 0.4))[0]\npre = ig.wmask(tt, -0.1, 0)\nres6k')]
new='''S6K = []  # per session: trial indices of each type and binned rates of each cell on those trials
for aid, m, t, units in ig.iter_sessions(meta.set_index("session").loc[list(ss6)].asset_id.tolist()):
    ne = ~t.early.values
    masks = {"go": ne & (t.ptype.values == 0) & t.hit.values, "stim": ne & (t.ptype.values == 2) & t.lick_stimwin.values,
             "om": ne & (t.ptype.values == 1)}
    idx = {c: np.nonzero(v)[0] for c, v in masks.items()}
    cells = [{c: (ig.binned(t, u) / ig.DT)[ix] for c, ix in idx.items()} for u in units if u["width"] > 0.5]
    S6K.append(cells)
def s6k(k):
    g = rng("figs6k-population-similarity", k)
    G, Sx, O = [], [], []
    for cells in S6K:
        if not cells:
            continue
        n = min(len(v) for v in cells[0].values())
        pick = {c: g.choice(len(v), n, replace=False) for c, v in cells[0].items()}
        for cl in cells:
            G.append(cl["go"][pick["go"]].mean(0)); Sx.append(cl["stim"][pick["stim"]].mean(0)); O.append(cl["om"][pick["om"]].mean(0))
    return np.array(G), np.array(Sx), np.array(O)
'''
s=s.replace(old,new)
open('part9.py','w').write(s)
EOF
cat devh.py part5.py part6.py part9.py > dev9b.py; cd - >/dev/null; . $TMPDIR/venv/bin/activate && time PYTHONPATH=. python -W ignore $TMPDIR/nb/dev9b.py 2>&1 | sed -n '/^cells:/,$p' | tail -9
```

```
cells: 939 (legend: 211)
cells increasing / decreasing after the Go cue: 414 / 208 ; after stimulation followed by a lick: 393 / 231 ; correlation of the per-cell changes: 0.409
             raw go-stim  raw go-omit  baseline-subtracted go-stim  baseline-subtracted go-omit
seed + 0           0.199        0.181                        0.128                        0.014
seed + 1000        0.223        0.161                        0.126                       -0.002
seed + 2000        0.203        0.181                        0.123                        0.028
seed + 3000        0.208        0.159                        0.126                        0.006
seed + 4000        0.190        0.145                        0.118                        0.003

real	1m2.264s
user	0m28.108s
sys	0m1.612s
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python - <<'EOF'
s=open('conclusions.py').read()
s=s.replace('"FIGS6K"','"**Result: reproduced.** With equal numbers of trials per type in each session, the population vector after stimulation followed by a lick correlates with that after the Go cue more than the omitted-trial vector does (raw rates 0.199 against 0.181, larger under all five seeds; baseline-subtracted 0.128 against 0.014). Of 939 cells, 393 increase and 231 decrease after such stimulation, and the per-cell changes correlate with those after the Go cue (r = 0.409)."')
open('conclusions.py','w').write(s)
rows=[
("fig1-selective-neurons","Partially reproduced"),("fig1-selectivity-switch","Not reproduced"),("fig1d-population-selectivity-correlation","Reproduced"),
("fig1f-selectivity-explained","Not reproduced"),("figs1i-activity-explained","Not reproduced"),("fig1g-mode-latencies","Reproduced"),
("fig1g-precede-tongue","Blocked: data missing"),("figs1h-mode-angles","Reproduced (assumption)"),("figs1j-mode-decoding","Reproduced (assumption)"),
("figs1l-trial-correlation","Reproduced (assumption)"),("figs1ef-conductance-increase","Blocked: data missing"),("fig2c-ptlower-silencing-licks","Reproduced"),
("figs2d-ptlower-lick-recovery","Reproduced"),("fig2e-ptlower-modulated-cells","Not reproduced"),("fig2-silenced-cell-depth","Partially reproduced"),
("fig2g-ptlower-cdresponse-not-dgo","Not reproduced"),("figs2g-network-effect","Not reproduced"),("figs2ij-no-response-trials","Partially reproduced"),
("fig3b, fig3c, fig3e, fig3f (thalamus)","Blocked: data missing"),("fig3-m1-latency-similar, figs3d-auditory-task-latency-order","Blocked: data missing"),
("fig4b, fig4d, figs4h, figs4l (anatomy, slices)","Blocked: data missing"),("fig5a-fast-go-responses, figs5d-ppn-fast-fraction","Blocked: metadata insufficient"),
("fig5d, fig5e-dgo-ppn-first, fig5f, fig5e-ppn-before-thalamus","Blocked: data missing"),("fig5g-ppn-cue-specific","Blocked: metadata insufficient"),
("figs5g-thalamus-cue-specific","Blocked: data missing"),("fig6b-stimulation-triggers-licks","Partially reproduced"),
("fig6c-stimulation-correct-direction, figs6g-unilateral-correct-direction","Blocked: data missing"),("fig6d-orofacial-onsets","Blocked: data missing"),
("fig6e-stimulation-mode-switch","Not reproduced"),("fig6e-no-lick-and-omitted","Not reproduced"),("figs6n-dgo-predicts-licks","Partially reproduced"),
("figs6k-population-similarity","Reproduced"),("figs6op-dgo-cddelay-shape-cdresponse","Blocked: data missing"),("figs6h-stim-licks-decline","Reproduced"),
("figs7b-muscimol-blocks-licks, figs7c-muscimol-alm-go-response, figs7ik-fake-cue","Blocked: data missing"),("fig7b-perturbation-blocks-licks","Reproduced"),
("figs8c-licks-reduced-after-perturbation","Not reproduced"),("fig7c-ppn-cells-perturbed","Not reproduced (assumption)"),("fig7c-alm-go-response-lost","Reproduced"),
("fig7d-modes-go-response-lost","Not reproduced"),("fig7e-attenuation-predicts-no-lick","Reproduced (assumption)"),("fig7f-onset-not-correlated","Not reproduced"),
("figs8f-sinusoidal-modulation","Reproduced (assumption)")]
tab="| Claim | Outcome |\n|---|---|\n"+"\n".join(f"| {a} | {b} |" for a,b in rows)
open('summary_table.md','w').write(tab)
p=open('part12.py').read()
p=p.replace('# SUMMARY_TABLE',"\n".join('# '+l for l in tab.splitlines()))
open('part12.py','w').write(p)
EOF
. $TMPDIR/venv/bin/activate && python build2.py entries/inagaki-2022/reproduce_inagaki_2022.ipynb && date -u
```

```
118 cells
Wed Dec  9 07:04:44 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/inagaki-2022 2>&1 | tail -6; date -u
```

```
Installed kernelspec registry-inagaki-2022 in executed/inagaki-2022/.venv/share/jupyter/kernels/registry-inagaki-2022
0 error(s)
pass  reproduce_inagaki_2022.ipynb  (665 s)
Wed Dec  9 07:16:03 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; python - <<'EOF' > $TMPDIR/out2.txt
import nbformat
nb=nbformat.read('executed/inagaki-2022/reproduce_inagaki_2022.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    print('=====',tags)
    for o in c.get('outputs',[]):
        if o.get('output_type')=='stream' and o.get('name')=='stdout': print(o['text'])
        elif o.get('output_type')=='error': print('ERROR', o['ename'], o['evalue'])
EOF
diff <(grep -v "time\|read in\|runtime" $TMPDIR/out.txt | grep -v Warn) <(grep -v "time\|read in\|runtime" $TMPDIR/out2.txt) | grep "^[<>]" | grep -v "Warning\|warn\|^. *$\|ret = \|N\[\|go_resp\|flags = \|alltr\[\[" | head -40; sed -n '/figs6k/,/fig7b/p' $TMPDIR/out2.txt; sed -n '/fig7c-ppn/,$p' $TMPDIR/out2.txt
```

```
> ===== []
< ===== [] assets = ig.list_assets()   def read_meta_trials(aid):     h
> ===== []
< ===== ['finding-duplicate-session'] # Two files hold the same session: same session id, same spi
> ===== ['finding-duplicate-session']
< ===== [] # Count each recording once: keep the file whose name carrie
> ===== []
< ===== ['sanity'] print("Sessions, mice and units by experiment and recording 
> ===== ['sanity']
< ===== ['finding-stimulation-lick-direction'] # In stimulation (type 2) and Go cue omitted (type 1) trials
> ===== ['finding-stimulation-lick-direction']
< ===== ['finding-unit-locations'] # The electrodes table holds one row per unit, its estimated
> ===== ['finding-unit-locations']
< ===== [] alm = meta[meta.location == "ALM"].sort_values("path").reset
<   r[f"d{k}{side}_{lo}_{hi}"] = np.sign(c[ck & sm].mean() - c[c0 & sm].mean())
<   r[f"d{k}{side}_{lo}_{hi}"] = np.sign(c[ck & sm].mean() - c[c0 & sm].mean())
<   r[f"d{k}{side}_{lo}_{hi}"] = np.sign(c[ck & sm].mean() - c[c0 & sm].mean())
<   r[f"d{k}{side}_{lo}_{hi}"] = np.sign(c[ck & sm].mean() - c[c0 & sm].mean())
<   r[f"d{k}{side}_{lo}_{hi}"] = np.sign(c[ck & sm].mean() - c[c0 & sm].mean())
<   r[f"d{k}_{lo}_{hi}"] = np.sign(c[ck].mean() - c[c0].mean())
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p questions/README.md; ls questions | head -3; sed -n 1,40p questions/adams-2017.yaml
```

```
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
README.md
adams-2017.yaml
allen-2026.yaml
# Questions from attempt adams-2017-01 (author revision after verifier round 1, 2026-12-03) about
# the claims file claims/adams-2017.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: physionet:tappy
paper: doi:10.1371/journal.pone.0188226
questions:
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B2 -A6 "network effect\|Figure S2F\|S2G" paper/10.1016-j.cell.2022.02.006.txt | head -50
```

Result: not kept, because it reads the paper's text.

**Agent calls Write**

```json
{
 "file_path": "questions/inagaki-2022.yaml",
 "content": "# Questions from attempt inagaki-2022-01 (author, 2026-12-09) about the claims file\n# claims/inagaki-2022.yaml. Each is asked under docs/protocol.md, \"Author\", step 1.6. The attempt\n# applied the criteria as written and shows the paper's reading as a variant.\ndataset: dandi:000221\npaper: doi:10.1016/j.cell.2022.02.006\nquestions:\n- claim: figs2g-network-effect\n  asked: 2026-12-09\n  question: The criterion counts the claim as reproduced when the mean CD_response projection\n    \"falls\" in both trial types for PT-lower cells, and falls more in lick-right than in lick-left\n    trials for the other cells. In lick-left trials the CD_response projection is negative, so a\n    collapse toward zero, which the legend describes, is a rise, and a \"reduction in activity only\n    in lick right trials\" for the other cells reads as a smaller magnitude in lick-right trials\n    and none in lick-left trials. Should the criterion compare the magnitude of the projection\n    (its distance from zero, or from the pre-Go-cue level) in place of its signed value?\n  passage: Figure S2G legend, \"activity along CD response collapsed in both trial types (left). In\n    contrast, CD response defined by non-PT lower cells showed a reduction in activity only in lick\n    right trials\"; Results, Mode switches without licking, paragraph 4.\n  why: With signed values the PT-lower projection falls in lick-right trials (18.1 to 6.5) and\n    rises in lick-left trials (-45.3 to -25.5), so the claim is not reproduced; with magnitudes it\n    shrinks in both, and for the other cells it shrinks in lick-right trials (22.5 to 8.5) and\n    grows in lick-left trials (61.5 to 73.7), so the claim would be reproduced.\n"
}
```

```
File created successfully at: questions/inagaki-2022.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | sed -n 1,5p; grep -n "severity\|notebook:\|output:\|versions\|about:" attempts/*.yaml | grep -v fouke | head -12; python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(list(s['properties'].keys()))
o=s['properties']['outcomes']['items']
print(o.get('properties',{}).keys() if 'properties' in o else o)
EOF
```

```
findings:
- kind: data_missing
  statement: The dandiset holds only the freely swimming tracking of Figure 1 and Figure S1. The
    two-photon imaging and the head-fixed tail tracking behind Figures 2 to 4 are not in it, and
    the GitLab repository the paper names for all behavioural and imaging data holds analysis
attempts/adams-2017-01.yaml:35:  notebook: reproduce_adams_2017.ipynb
attempts/adams-2017-01.yaml:36:  output: claim:table3-all-participants
attempts/adams-2017-01.yaml:47:  notebook: reproduce_adams_2017.ipynb
attempts/adams-2017-01.yaml:48:  output: claim:table3-analysis-subset
attempts/adams-2017-01.yaml:62:    keeps PD participants "with 'Mild' severity" (Materials and methods, Data analysis), and Table 3's
attempts/adams-2017-01.yaml:67:  notebook: reproduce_adams_2017.ipynb
attempts/adams-2017-01.yaml:68:  output: claim:table7-fig6-group-a
attempts/adams-2017-01.yaml:94:    SVC and NuSVC with probability=True use libsvm's internal Platt scaling in both versions. No run
attempts/adams-2017-01.yaml:105:  notebook: reproduce_adams_2017.ipynb
attempts/adams-2017-01.yaml:106:  output: claim:fig7-group-a-probabilities
attempts/adams-2017-01.yaml:128:  notebook: reproduce_adams_2017.ipynb
attempts/adams-2017-01.yaml:129:  output: claim:latency-better-than-hold
['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
dict_keys(['claim', 'outcome', 'blocked_by', 'notes', 'notebook', 'output', 'measured', 'deviations', 'assumed', 'seed_sensitive', 'proposed'])
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
f=s['properties']['findings']['items']
print(json.dumps(f,indent=0)[:2500])
print(json.dumps(s['properties']['provenance'],indent=0)[:1500])
EOF
```

```
{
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
"format_error",
"code_mismatch",
"paper_inconsistency",
"other"
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python - <<'EOF'
s=open('part10.py').read()
old='''# as starting 600 ms after the Go cue. The mean D_go projection of perturbation and control trials
# around both times shows which.

# %%
'''
assert old in s
s=s.replace(old,'''# as starting 600 ms after the Go cue. The mean D_go projection of perturbation and control trials
# around both times shows which.

# %% tags=["finding-perturbation-timing"]
print(meta.asset_id.size and ig.open_asset(meta[meta.exp == "CamKII GtACR"].asset_id.iloc[0])["intervals/trials/PhotostimulationType"].attrs["description"])
''')
open('part10.py','w').write(s)
s=open('part2a.py').read()
s+='''
# %% tags=["finding-code-9"]
# Code 9 is described only as "All other conditions used mainly for exploration"; it covers a
# fifth to a third of the trials of the midbrain recordings.
print(pd.crosstab(alltr.exp, alltr.ptype == 9).rename(columns={True: "code 9", False: "other codes"}))
print("Go cue minus delay onset in code 9 trials (s):", gd[alltr.ptype == 9].describe()[["min", "25%", "50%", "75%", "max"]].round(2).to_dict())

# %% tags=["finding-trial-id-range"]
# Spike trial ids run to one more than the number of trials in one session.
h = ig.open_asset(meta[meta.session == "HI208_070519"].asset_id.iloc[0])
tid = h["units/trialsID"][:]
print("trials in the table:", len(h["intervals/trials/id"]), "; largest spike trial id:", int(tid.max()),
      "; spikes with a trial id beyond the table:", int((tid > len(h["intervals/trials/id"])).sum()))
'''
open('part2a.py','w').write(s)
EOF
grep -n "sessions_all_nan\|^gd = " part1.py part2a.py | head
```

```
part1.py:120:gd = (alltr.CueTime - alltr.DelayOnset)
part2a.py:32:                            sessions_all_nan=("all_nan", "sum"), labels=("labels", lambda s: sorted(set(s)))))
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python - <<'EOF'
s=open('part10.py').read()
s=s.replace('''# %% tags=["finding-perturbation-timing"]
print(meta.asset_id.size and ig.open_asset(meta[meta.exp == "CamKII GtACR"].asset_id.iloc[0])["intervals/trials/PhotostimulationType"].attrs["description"])
W7 =''','''# %% tags=["finding-perturbation-timing"]
print(ig.open_asset(meta[meta.exp == "CamKII GtACR"].asset_id.iloc[0])["intervals/trials/PhotostimulationType"].attrs["description"])
W7 =''')
open('part10.py','w').write(s)
EOF
grep -n -A3 'finding-perturbation-timing' part10.py; . $TMPDIR/venv/bin/activate && python build2.py entries/inagaki-2022/reproduce_inagaki_2022.ipynb
```

```
82:# %% tags=["finding-perturbation-timing"]
83-print(ig.open_asset(meta[meta.exp == "CamKII GtACR"].asset_id.iloc[0])["intervals/trials/PhotostimulationType"].attrs["description"])
84-W7 = {"dgo50": (2, 0, 0.05, -0.05, 0), "dgo100": (2, 0, 0.1, -0.1, 0), "cdr50": (1, 0, 0.05, -0.05, 0),
85-      "cdr100": (1, 0, 0.1, -0.1, 0), "cdd50": (0, 0, 0.05, -0.05, 0), "cdd100": (0, 0, 0.1, -0.1, 0),
120 cells
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python - <<'EOF'
import os
tab=open(os.environ['TMPDIR']+'/nb/summary_table.md').read()
readme=f"""# Inagaki, Chen et al. (2022) from dandiset 000221

Tests the findings of [Inagaki, Chen et al. (2022)](https://doi.org/10.1016/j.cell.2022.02.006)
that can be tested on [DANDI:000221](https://dandiarchive.org/dandiset/000221/0.220307.1320). The
dandiset holds spikes and trial tables of the tactile delayed-response task: ALM recordings during
PT-lower silencing, PPN/MRN-Th axon stimulation and PPN/MRN-Th perturbation, and midbrain
recordings. The paper's thalamus, M1, auditory-task, whole-cell, video, anatomy and slice data are
not in it.

{tab}

"Assumption" marks an outcome that rests on a method choice the paper leaves open (see the attempt
record).

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks of the data made in the notebook: counts of sessions, mice, units and trials by experiment
and stimulation code; trial timing (delay 1.2 s, delayed Go cue at 2.4 s in omitted and
stimulation trials); spike widths against the files' cell-type labels; unit depth ranges; the
shared clock of spikes and trial table (the ALM population rate rises at the Go cue in 95% of
sessions, and not 0.5 s before or after); the laser timing of the perturbation trials.

What was found about the dataset: one session is deposited twice; early-lick trials, which include
every stimulation-triggered lick, carry no trial type and no lick direction; unit positions are
mislabelled and give no brain area; the description of the perturbation codes puts the laser 1.2 s
later than the data show; code 9 lumps undocumented conditions; one session has spikes with a
trial id beyond its trial table.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/inagaki-2022-01.yaml`](../../attempts/inagaki-2022-01.yaml).

- `reproduce_inagaki_2022.ipynb`: the analysis. It takes about 11 minutes, about 7 of them
  streaming the files.
- `inagaki.py`: loading the files, the trial and unit measures, the session-based and cell-pooled
  mode analyses, and the hierarchical bootstrap. Other notebooks on this dandiset can import it.
"""
open('entries/inagaki-2022/README.md','w').write(readme)
EOF
echo done
```

```
done
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/rec && cat > $TMPDIR/rec/make.py <<'PYEOF'
import yaml, textwrap
NB = "reproduce_inagaki_2022.ipynb"
def T(s): return " ".join(textwrap.dedent(s).split())
O = []
def out(claim, outcome, notes, dev=None, measured=None, blocked_by=None, assumed=None, seed=None, tag=True):
    d = {"claim": claim, "outcome": outcome}
    if blocked_by: d["blocked_by"] = blocked_by
    if outcome != "blocked" and tag:
        d["notebook"] = NB; d["output"] = f"claim:{claim}"
    if measured is not None: d["measured"] = measured
    d["notes"] = T(notes)
    if dev: d["deviations"] = [T(x) for x in dev]
    if assumed: d["assumed"] = True
    if seed: d["seed_sensitive"] = True
    O.append(d)

DEV_POOL = "The dandiset holds 160 ALM sessions where the paper recorded 173; the pool is the putative pyramidal ALM units of all of them (all are tactile-task sessions)."
DEV_RATE = "The 2 spikes/s exclusion of the session-based analysis uses each unit's mean rate from 3.0 s before to 1.5 s after the Go cue over all good trials; the paper does not say over which period, and the files give no trial stop times."
DEV_SESS129 = "The legends' n = 129 sessions are read as the stimulation and perturbation sessions in ALM (78 + 51 files in the dandiset, 128 sessions once the duplicated session is counted once); the paper does not list them (assumption). Sessions pass inclusion reading (a) of the claims file (ranksum of held-out CD_delay projections in (T_go - 0.1, T_go)); 19 of 128 are excluded under (a) and 10 under (b), where the paper excludes 34 of 129."
DEV_SPLIT = "The per-session 50% split of unperturbed correct trials is drawn once, while loading, under the seed of figs1h-mode-angles; it is not redrawn under the five seeds."
DEV_EARLY = "Early licks in stimulation and Go cue omitted trials are first licks before T_delay + 1.2 s, as the files flag every lick before the delayed Go cue, including the stimulation-triggered licks, as LickEarly (Behavioral analysis, paragraph 2, defines the window from T_delay + 1.2 s)."
DEV_SIDE = "The trial type of trials with a stimulation-triggered lick is not in the files (they carry no outcome flag), so measures that need lick-right or lick-left stimulation trials cannot be computed."

out("fig1-selective-neurons", "partially_reproduced", """Pool of putative pyramidal ALM units (width > 0.5 ms) with at least 40 unperturbed correct
 trials per direction, 4762 in 157 sessions of 33 mice, within tolerance of 5136. Under the claim's seed 1373 are
 delay-selective (0.288) and 2111 response-selective (0.443); over five seeds 1356 to 1398 and 2090 to 2118. With the
 2 spikes/s exclusion (2839 units) 1175 (0.414) and 1623 (0.572), each just outside 10% of the paper's fractions
 (0.375, 0.514). Neither count is within tolerance under either reading; selectivity is common but less so than
 in the paper. Fractions differ between experiments (delay 0.177 in CamKII+ to 0.394 in unilateral stimulation
 sessions) and mice (0.075 to 0.579).""", dev=[DEV_POOL], measured=[4762, 1373, 2111])
out("fig1-selectivity-switch", "not_reproduced", """106 neurons (reading a) and 103 (reading b) are selective in both windows with opposite
 signs, against 177 (tolerance 17.7); 104 to 113 over five seeds. As a fraction of the pool, 0.022. With the 2
 spikes/s exclusion 98 of 2839 switch, a fraction of 0.0345, equal to the paper's 177/5136, but the count is not
 within tolerance.""", dev=[DEV_POOL], measured=106)
out("fig1d-population-selectivity-correlation", "reproduced", """Correct-trial rates of the 4762-unit pool in 10 ms bins. Reading (a) mean within-delay r
 0.792 against 0.411 between delay and response bins for the selectivity vector, 0.935 against 0.541 (lick-right)
 and 0.931 against 0.544 (lick-left) for the rate vectors; reading (b) 0.719 against 0.361, 0.872 against 0.476,
 0.868 against 0.485.""")
out("fig1f-selectivity-explained", "not_reproduced", """CD_delay and CD_response explain 40.2% (interval 33.5 to 45.6) of selectivity in +/-200 ms with the ratio
 averaged over time and held-out trials, 41.5% with the ratio of sums, and 57.9% and 58.9% with all 40 trials; the
 five seeds change the means by under 0.1 point. All readings are below the paper's 65.3 to 76.0%. The paper does
 not state the time resolution or smoothing of the selectivity it squares; 1 ms rates with the 10 ms causal boxcar
 of the projections are used here, and trial-to-trial noise in 20-trial means adds to the denominator, which may
 explain part of the gap. This question is for the paper's authors (findings).""",
 dev=[DEV_POOL, "Rates in 1 ms bins smoothed with the 10 ms causal boxcar the Methods give for projections; the paper does not state the resolution of the selectivity vectors for this measure.", "Five seeds vary the subsample of cells; the per-cell 20 + 20 split is drawn once under the claim's seed."], measured=40.2)
out("figs1i-activity-explained", "not_reproduced", """The four modes explain 67.7% (interval 63.7 to 71.5) with trial types summed and the ratio averaged
 over time, 68.3% with the ratio of sums, 75.1% and 74.8% with trial types averaged; all below 84.8 to 89.6%.""",
 dev=[DEV_POOL, "D_ramp from the mean rate in the 0.6 s before sample onset to that in the 0.1 s before the Go cue of the defining trials; baseline for activity, the mean rate in the 0.6 s before sample onset of the projected trials (Coding direction analysis, paragraphs 1 and 3)."], measured=67.7)
out("fig1g-mode-latencies", "reproduced", """D_go latency 19.8 ms (interval 14.5 to 24.5) and CD_response 32.5 ms (24.5 to 43.5) at 1 ms
 resolution, 20.0 and 31.9 ms at 2 ms; both means are inside the paper's intervals under both readings, and five
 seeds move them by under 0.3 ms. The latency is the end of the time bin.""",
 dev=[DEV_POOL, "D_go is not orthogonalized to the CD directions for this measure, as the Methods orthogonalize all directions only for Figures 1F and S1I; CD_response is orthogonalized to CD_delay (Coding direction analysis, paragraph 1)."], measured=[19.8, 32.5])
out("fig1g-precede-tongue", "blocked", "The dandiset holds no video or tongue tracking; the files keep only the time of the first lick.", blocked_by="data_missing")
out("figs1h-mode-angles", "reproduced", """Median angles over 109 included sessions are 0.936 rad (CD_delay to CD_response), 1.476 (D_go to CD_delay)
 and 1.529 (D_go to CD_response), all above pi/4 (0.785); with inclusion (b), 118 sessions, 0.929, 1.479 and 1.540.
 The split is not redrawn under other seeds.""", dev=[DEV_SESS129, DEV_RATE, DEV_SPLIT], assumed=True)
out("figs1j-mode-decoding", "reproduced", """Mean AUC over 109 sessions 0.803 for CD_delay in (T_go - 0.6, T_go) and 0.816 for CD_response in (T_go,
 T_go + 0.4), signed rank p = 1.3e-19 each, and 0.507 for D_go (p = 0.64); inclusion (b) gives 0.785, 0.805 and 0.506
 (p = 0.65).""", dev=[DEV_SESS129, DEV_RATE, DEV_SPLIT, "AUCs are averaged over the 50 ms bins of each window; the signed rank test against 0.5 is the claims file's reading."], assumed=True)
out("figs1l-trial-correlation", "reproduced", """Reading (a), lick-right trials, mean r 0.191 over 109 sessions against a shuffled 97.5th percentile of
 0.025 (0.024 to 0.026 over five seeds), and r between CD_delay and D_go 0.002. Reading (b) 0.130 against 0.026, with
 the D_go correlation 0.109. Lick-left trials, 0.100 (a) and 0.040 (b).""", dev=[DEV_SESS129, DEV_RATE, DEV_SPLIT], assumed=True)
out("figs1ef-conductance-increase", "blocked", "The whole-cell recordings (published with Guo et al. 2017, no archive named) are not in the dandiset.", blocked_by="data_missing")
out("fig2c-ptlower-silencing-licks", "reproduced", """32 PT-silencing sessions, 4 mice. Proportion of trials with a lick within 0.6 s, control against
 silencing from the Go cue, 0.957 against 0.485 (lick-right) and 0.917 against 0.439 (lick-left); no bootstrap
 resample in 1000 reverses it under any of five seeds (p < 0.001). Every mouse shows it (silencing 0.11 to 0.90).""",
 dev=["A lick within 0.6 s is a trial with a lick outcome whose first lick is within 0.6 s of the Go cue; 3592 non-early trials of the dandiset have a first lick before the Go cue, whose response-epoch lick time is then unknown, and are counted by their outcome."])
out("figs2d-ptlower-lick-recovery", "reproduced", """The silencing effect is 0.475 within 0.6 s and 0.090 within 1.5 s (bootstrap p < 0.001 under five seeds and
 for each 3-mouse subset). Correct rate in silencing trials 0.843 (1209 of 1434 trials with a lick; control 0.866);
 507 of these first licks come after the laser ends.""", dev=["The paper's figure uses 3 mice and Figure 2C 4; all 4 and each 3-mouse subset are run."])
out("fig2e-ptlower-modulated-cells", "not_reproduced", """969 putative pyramidal cells in the 32 PT-silencing sessions, within tolerance of 899. Window (a), one
 test, 400 altered, 217 silenced, 183 excited; per trial type 281 and 251. Window (b) 343, 188, 155; per trial type 227
 and 196. No reading brings the counts near 248, 150 and 129. Each mouse has 24 to 40% altered cells.""",
 dev=["Control is all type 0 trials and silencing all type 7 trials (0.5 mW from the Go cue), outcomes pooled, early-lick trials excluded (Extracellular recording analysis, paragraph 6)."], measured=[969, 400, 217, 183])
out("fig2-silenced-cell-depth", "partially_reproduced", """Strongly silenced cells (p < 0.001, decrease) lie at 792 +/- 187 um (window a, one test), 782 +/- 188 (per
 trial type), 795 +/- 174 (window b), all within tolerance of 821 and deeper than the PT-session pyramidal cells as a
 whole (747 +/- 198). Their number is 117 (window a) or 95 (window b), against 56.""",
 dev=["Depth is the electrodes table's z, described as mm but holding micrometres (finding-unit-locations)."], measured=[792, 117])
out("fig2g-ptlower-cdresponse-not-dgo", "not_reproduced", """26 PT-silencing sessions pass inclusion (a), 4 mice (paper 24). CD_response change in lick-right
 trials, control 0.165 against silencing -0.182, p = 0.033 (0.020 to 0.033 over seeds). D_go change over both trial
 types 0.883 against 0.681, p = 0.029 (0.024 to 0.035), so the claim's test finds an effect on D_go. With correct
 trials only p = 0.012 and 0.018; with inclusion (b) 0.028 and 0.025 (all outcomes). Per trial type D_go p = 0.109
 (lick-right) and 0.016 (lick-left). The CD_response part holds under every reading; the absence for D_go fails under
 every reading.""", dev=[DEV_RATE, DEV_SPLIT, "The paper recorded in the left hemisphere for the lick-right effect; the files give y = 1.5 mm Right for all ALM units, so the hemisphere is not settled and lick-left values are shown."])
out("figs2g-network-effect", "not_reproduced", """Reading (a), 969 cells (217 putative PT-lower by fig2e window a, 752 other). PT-lower CD_response
 projection over (T_go, T_go + 0.4), lick-right 18.07 to 6.55 under silencing, lick-left -45.32 to -25.52; it falls in
 lick-right trials and rises toward zero in lick-left trials, so it does not fall in both as the criterion asks. Other
 cells, lick-right 22.52 to 8.47 (fall 14.05), lick-left -61.47 to -73.68 (fall 12.21), a larger fall in lick-right
 trials. Read as magnitudes, which the legend's "collapsed" suggests, the PT-lower projection shrinks in both trial
 types and the other cells' shrinks only in lick-right trials; whether the criterion should compare magnitudes is
 asked of a reader (questions/inagaki-2022.yaml). Reading (b) was not run.""",
 dev=["Only reading (a) of the split is run; reading (b), 20 trials per direction per cell, is not.", "The PT-lower group is the 217 cells silenced in fig2e (window a, one test), where the paper has 150."])
out("figs2ij-no-response-trials", "partially_reproduced", """26 sessions (inclusion a); 104 lick-right no-response trials. CD_delay over the delay, correct 1.115
 against no response 0.633, p = 0.037; D_go change in no-response trials 1.062 (interval 0.520 to 1.399); CD_response
 change in lick-right trials 0.220 against -0.257, p = 0.093. With inclusion (b) p = 0.074 and 0.077. Two of the three
 parts hold.""", dev=[DEV_RATE, DEV_SPLIT, "CD_delay is the mean over the whole delay (T_go - 1.2, T_go) in lick-right trials; the claims file says only the delay."])
for c in ("fig3b-thalamus-earlier-than-alm", "fig3c-short-latency-segregated", "fig3e-alm-silencing-thalamus-delay", "fig3f-thalamus-go-response-unchanged"):
    out(c, "blocked", "The dandiset holds no thalamus recordings (its sessions are ALM, midbrain and SC recordings; finding on the missing data).", blocked_by="data_missing")
out("fig3-m1-latency-similar", "blocked", "The dandiset holds no M1 or auditory-task recordings.", blocked_by="data_missing")
out("figs3d-auditory-task-latency-order", "blocked", "The dandiset holds no auditory-task recordings.", blocked_by="data_missing")
for c in ("fig4b-ppn-widespread-projection", "fig4d-ppnth-no-medulla", "figs4h-ppnth-glutamatergic", "figs4l-ppn-to-vm-synapses"):
    out(c, "blocked", "Anatomy, in situ hybridization and slice recordings are not in the dandiset, which holds only extracellular recordings.", blocked_by="data_missing")
out("fig5a-fast-go-responses", "blocked", """The midbrain units carry no brain area: one location per session (MB or SC) and coordinates that are
 described as mm from Bregma but are in another, undescribed frame, missing in 13 sessions (finding-unit-locations).
 NLL, PRN, MGB and PPN/MRN cannot be told apart.""", blocked_by="metadata_insufficient")
out("figs5d-ppn-fast-fraction", "blocked", "As fig5a-fast-go-responses, PPN/MRN cells cannot be identified among the midbrain units.", blocked_by="metadata_insufficient")
out("fig5d-subcortical-earlier-than-thalamus", "blocked", """Needs thalamus units, which are not in the dandiset, and SNr units from Guo et al. (2017), which are not
 public; the midbrain units also have no areas.""", blocked_by="data_missing")
for c in ("fig5e-dgo-ppn-first", "fig5f-cdresponse-simultaneous-later", "fig5e-ppn-before-thalamus"):
    out(c, "blocked", "Depends on fig5d-subcortical-earlier-than-thalamus, blocked as data_missing (thalamus units).", blocked_by="data_missing")
out("fig5g-ppn-cue-specific", "blocked", """The different-tone and Go cue omitted trials of these sessions are not labelled. The midbrain recording
 sessions have only codes 0 and 9, and code 9 is described as "All other conditions used mainly for exploration"
 (finding-code-9); 37% of trials in the PPN recording sessions.""", blocked_by="metadata_insufficient")
out("figs5g-thalamus-cue-specific", "blocked", "No thalamus recordings in the dandiset.", blocked_by="data_missing")
out("fig6b-stimulation-triggers-licks", "partially_reproduced", """77 stimulation sessions, 19 mice (paper 20). Proportion of trials with a first lick in (T_delay + 1.2,
 T_delay + 1.8), omitted 0.0146 against stimulation 0.0391; 13 of 19 mice higher under stimulation. Bootstrap p =
 0.003 under the claim's seed and 0.001 to 0.003 over five seeds, not below the paper's 0.001. The effect is present
 and weaker than the paper's test shows.""", dev=[DEV_EARLY])
out("fig6c-stimulation-correct-direction", "blocked", """The files keep only the first lick time; trials with a stimulation-triggered lick are flagged LickEarly
 with none of the outcome flags (finding-stimulation-lick-direction), so the lick direction is not recorded.""", blocked_by="data_missing")
out("figs6g-unilateral-correct-direction", "blocked", "As fig6c-stimulation-correct-direction, the direction of stimulation-triggered licks is not in the files.", blocked_by="data_missing")
out("fig6d-orofacial-onsets", "blocked", "No video or DeepLabCut tracking in the dandiset.", blocked_by="data_missing")
out("fig6e-stimulation-mode-switch", "not_reproduced", """33 stimulation sessions pass inclusion (a) and have at least one stimulation-triggered lick (14 mice;
 paper 21 sessions, 12 mice); 116 such trials. D_go change after stimulation followed by a lick 0.181 (50 ms) and
 0.246 (100 ms), omitted trials 0.078 and 0.037, p = 0.347 and 0.192 (0.172 to 0.354 over seeds); sessions with at
 least 2 (23) or 3 (16) such licks give p = 0.19 to 0.48. Go cue trials change by 0.546 and 1.0. The CD_response
 change in lick-right trials and the collapse of CD_delay cannot be computed, as these trials have no trial type in
 the files; over both directions mixed, the CD_response change is -0.054 against 0.043 (p = 0.685).""",
 dev=[DEV_EARLY, DEV_SIDE, DEV_RATE, DEV_SPLIT, "Sessions with stimulation-triggered licks are read as those with at least one such trial; 2 and 3 are shown. The code's spreadsheet of 23 sessions is not in the dandiset."])
out("fig6e-no-lick-and-omitted", "not_reproduced", """Stimulation trials without a lick change along D_go by 0.316 (50 ms) and 0.214 (100 ms), against 0.181
 and 0.246 with a lick, so the changes are not attenuated. Omitted trials do not change (0.078, interval -0.031 to
 0.211; 0.037, -0.034 to 0.119; lick-right CD_response 0.074 and 0.024, intervals include 0).""", dev=[DEV_EARLY, DEV_SIDE])
out("figs6n-dgo-predicts-licks", "partially_reproduced", """Seven sessions have more than five stimulation-triggered licks, as in the paper. Under the claim's seed the
 D_go increase predicts the lick (bootstrap AUC p < 0.05) in 3 of 7; over five seeds 3, 2, 3, 3, 2. Inclusion
 readings do not change the sessions.""", dev=[DEV_EARLY], measured=[3, 7], seed=True)
out("figs6k-population-similarity", "reproduced", """939 putative pyramidal cells of the 33 sessions (legend 211). With the same number of trials per type in each
 session, mean r between Go cue and stimulation-followed-by-lick population vectors over (T_go, T_go + 0.4) is 0.199,
 against 0.181 between Go cue and omitted (0.190 to 0.223 against 0.145 to 0.181 over five seeds, larger under every
 seed); baseline-subtracted 0.128 against 0.014. 393 cells increase and 231 decrease after stimulation followed by a
 lick, and the per-cell changes correlate with those after the Go cue (r = 0.409).""",
 dev=[DEV_EARLY, DEV_SIDE + " Go cue and omitted trials are therefore drawn without regard to direction."])
out("figs6op-dgo-cddelay-shape-cdresponse", "blocked", """Both panels need stimulation trials followed by a lick split by trial type (CD_response in lick-right trials
 for S6O, lick-right against lick-left for S6P), and these trials have no trial type in the files.""", blocked_by="data_missing")
out("figs6h-stim-licks-decline", "reproduced", """Of 14 mice that licked to stimulation and have at least two sessions, 11 have a negative slope of the
 stimulation-lick proportion over sessions; 5 mice never licked to stimulation.""", dev=[DEV_EARLY, "Sessions are ordered by the date in the session id."])
for c, why in (("figs7b-muscimol-blocks-licks", "No muscimol sessions in the dandiset."), ("figs7c-muscimol-alm-go-response", "No muscimol sessions in the dandiset."),
               ("figs7ik-fake-cue", "No auditory-task (fake cue) sessions in the dandiset.")):
    out(c, "blocked", why, blocked_by="data_missing")
out("fig7b-perturbation-blocks-licks", "reproduced", """Reading (a), within 0.6 s, control against perturbation (0.25 and 1 mW): Syn+ 0.866 against 0.288 and
 CamKII+ 0.677 against 0.076, p < 0.001; Chat+ 0.983 against 0.986, p = 0.555. Reading (b), within 1.5 s, CamKII+
 p = 0.013 but Syn+ licks more under perturbation (0.906 against 0.978, p = 0.960). Mice 4 Syn+, 4 CamKII+, 2 Chat+,
 as in the paper; ALM and midbrain recording sessions pooled.""")
out("figs8c-licks-reduced-after-perturbation", "not_reproduced", """First licks between the end of the laser (T_go + 0.6) and T_go + 1.5 are more common after perturbation
 (Syn+ 0.690 against 0.040, CamKII+ 0.346 against 0.119; p = 1.0 and 0.906). Among trials without a lick by 0.6 s,
 CamKII+ 0.374 against 0.369 and Syn+ 0.969 against 0.300. Licks recover after the laser in these data, as fig7b
 reading (b) also shows for Syn+ mice.""")
out("fig7c-ppn-cells-perturbed", "not_reproduced", """Midbrain units of the 15 CamKII+ perturbation sessions with a midbrain probe, taken as PPN/MRN cells
 (assumption). 264 have at least 40 trials per direction (292 expected), 70 have a Go cue increase within 50 ms (45
 expected). Window (a) 57 excited and 8 silenced, window (b) 53 and 13 (23 and 13 expected). The Go cue response under
 perturbation stays above 0 in excited cells (median 1.25 spikes/s, p = 0.036 and 0.028) and in window (b) silenced
 cells (0.54, p = 0.008).""", dev=["The files give no brain area per unit; every unit of the midbrain probe is taken as a PPN/MRN cell (the probe and the fiber targeted PPN/MRN). This is an assumption and a question for the paper's authors (findings)."], measured=[70, 264, 57, 8], assumed=True)
out("fig7c-alm-go-response-lost", "reproduced", """CamKII+ sessions, 635 putative pyramidal ALM cells (expected 635); 44 have a Go cue increase within 50 ms by
 the 40-trial latency rule (expected 44; 64 with all trials of every cell). Their grand-average Go cue response falls
 from 11.17 to 3.20 spikes/s (0.29 of control, signed rank p = 4.2e-07); Syn+ 8.94 to 3.27 (0.37, 96 cells); Chat+ 11.35
 to 10.86 (0.96, p = 0.37, 47 cells). All cells and the all-trials go-up set give the same pattern (0.27 to 0.35 for Syn+
 and CamKII+, 0.88 and 0.97 for Chat+).""", measured=[44, 635])
out("fig7d-modes-go-response-lost", "not_reproduced", """12 CamKII+ ALM sessions pass inclusion (a), 4 mice (paper 17). D_go change in 100 ms, lick-right
 control 0.905 against perturbation 0.448, p = 0.065 (0.065 to 0.088 over seeds); lick-left p = 0.087; 50 ms p = 0.14 and
 0.27. CD_response does not fall (lick-right -0.296 against -0.141, p = 0.85). With inclusion (b), 17 sessions, D_go
 p = 0.021 and CD_response p = 0.919. CD_delay p = 0.12 to 0.60.""", dev=[DEV_RATE, DEV_SPLIT, "Perturbation trials are the 0.25 and 1 mW trials pooled; control the held-out unperturbed trials; outcomes pooled, early licks excluded."])
out("fig7e-attenuation-predicts-no-lick", "reproduced", """Control and perturbation trials of the 12 sessions pooled (lick proportion 0.754 and 0.498). D_go coefficient
 0.494 alone (reading a) and 0.601 with the laser-onset term (reading b, onset coefficient -0.36); p < 0.001 under five
 seeds. In perturbation trials alone the coefficient is 0.228 (399 of 801 with a lick).""",
 dev=["The regression pools control and perturbation trials; the legend does not say which trials enter it (assumption; question for the paper's authors)."], assumed=True)
out("fig7f-onset-not-correlated", "not_reproduced", """In 801 perturbation trials of 12 sessions, D_go at laser onset (T_go - 0.6, T_go - 0.4) and at the Go cue
 (T_go, T_go + 0.2) correlate, r = 0.440, bootstrap p < 0.001 under five seeds, so the claim's test finds a correlation.
 As a variant, the onset change (from T_go - 0.8) against the loss of the Go cue response gives r = -0.255, p = 0.996,
 no positive correlation. Both windows lie inside the laser period, so the main correlation may reflect a shared
 trial-level offset.""")
out("figs8f-sinusoidal-modulation", "reproduced", """The 40 Hz amplitude of the mean rate during the perturbation rises by a median of 24.40 spikes/s in the 70
 fast midbrain cells and by 0.74 in the 44 ALM go-up cells; ranksum p = 1.2e-10.""",
 dev=["Midbrain units taken as PPN/MRN cells, as in fig7c-ppn-cells-perturbed; the PPN/MRN group is the 70 cells found there (paper 45)."], assumed=True)

F = [
 dict(kind="other", about="data", severity="critical", notebook=NB, output="finding-duplicate-session", statement=T("""
 Session HI159_090418 is deposited twice, as sub-HI159/sub-HI159_ecephys+ogen.nwb and
 sub-HI159/sub-HI159_ses-HI159-090418_ecephys+ogen.nwb, with identical spike times (371548) and Go cue times. The
 file without the session in its name looks like a separate session. The paper's n = 129 sessions for the
 stimulation and perturbation experiments equals the number of these files including both copies.""")),
 dict(kind="data_missing", severity="major", notebook=NB, output="finding-stimulation-lick-direction", statement=T("""
 Trials flagged LickEarly (6126) carry none of the six outcome flags, which are the only record of the trial type,
 so the instructed direction of every early-lick trial is lost, and the files keep no lick times beyond the first
 lick. In stimulation and Go cue omitted trials every lick before the delayed Go cue is flagged LickEarly, so the 128
 stimulation-triggered licks have neither a direction nor a trial type. The correct rate of these licks (Figures 6C,
 S6G) and the direction-dependent analyses of Figure 6 cannot be repeated.""")),
 dict(kind="metadata_error", severity="major", notebook=NB, output="finding-unit-locations", statement=T("""
 The electrodes table, one row per unit, describes x, y and z as mm from Bregma and depth, but z holds micrometres
 (152 to 1177 in ALM) and the midbrain and SC units have x of 7824 to 10620 and y of 3332 to 5500, an undescribed
 frame (probably Allen CCF micrometres); in 13 midbrain or SC sessions all coordinates are missing. No unit has a
 brain area: the location is MB or SC for the whole probe. The areas of Figure 5 (PPN/MRN, SC, NLL, PRN, MGB) cannot
 be assigned.""")),
 dict(kind="metadata_error", severity="major", notebook=NB, output="finding-perturbation-timing", statement=T("""
 The description of PhotostimulationType codes 3 to 6 says the 1.2 s perturbation starts 600 ms after the Go cue. In
 the CamKII+ ALM sessions the D_go projection of perturbation trials jumps at T_go - 0.6 s (0.816 against 0.088 in
 control) and again at T_go + 0.6 s, matching the paper's Methods (from T_delay + 0.6 s for 1.2 s). A user who
 follows the description places the laser 1.2 s late.""")),
 dict(kind="metadata_insufficient", severity="major", notebook=NB, output="finding-code-9", statement=T("""
 PhotostimulationType code 9 is described only as "All other conditions used mainly for exploration" and covers 9249
 trials, 37% of the PPN recording and 20% of the SC recording sessions. The different-tone and Go cue omitted trials
 of Figure 5G, if they are among them, cannot be identified.""")),
 dict(kind="data_missing", severity="major", notebook=NB, output="sanity", statement=T("""
 The dandiset holds ALM recordings (160 sessions, where the paper reports 173) and midbrain and SC recordings (102
 sessions) of the tactile task. The thalamus recordings, the M1 and auditory-task recordings, the muscimol
 experiments, the whole-cell recordings, the high-speed video, the anatomy and the slice recordings are not in it,
 and the files keep only the first lick time of each trial. 26 of the paper's 57 claims cannot be tested.""")),
 dict(kind="format_error", severity="minor", notebook=NB, output="finding-trial-id-range", statement=T("""
 In session HI208_070519, 5607 spikes of 49 units have trial id 413, one more than the 412 rows of the trial table.
 They are dropped here.""")),
 dict(kind="metadata_insufficient", severity="minor", statement=T("""
 The trial table's start_time and stop_time are all 0; the event times and spike times are relative to each trial's
 start, so the trials cannot be placed on a session clock and trial lengths are not given. 3592 non-early-lick trials
 have a first lick before the Go cue, which the files do not explain.""")),
 dict(kind="methods_unavailable", statement=T("""
 Question for the paper's authors. How are "selectivity explained" and "activity explained" (Figures 1F, S1I)
 computed: which trials give the selectivity (the 20 held-out or all 40), at what time resolution and smoothing, and
 is the ratio averaged over time points or taken over sums? Under the readings run here the values are 40 to 59% and
 68 to 75%, against 71.2% and 87.4%.""")),
 dict(kind="methods_unavailable", statement=T("""
 Question for the paper's authors. For the session-based analysis, over which period is the 2 spikes/s exclusion
 computed, and which test decides "significant selectivity before the Go cue"? Which 129 sessions do the Figure S1
 legends count? Here the 2 spikes/s rate is over the task epochs, inclusion is a ranksum on held-out CD_delay
 projections, and 19 of 128 sessions are excluded where the paper excludes 34 of 129.""")),
 dict(kind="methods_unavailable", statement=T("""
 Question for the paper's authors. Which trials enter the logistic regression of Figure 7E (perturbation trials
 only, or control and perturbation), and which windows define the onset response and the loss of the Go cue response
 in Figure 7F? Here control and perturbation trials are pooled for 7E, and raw D_go levels in (T_go - 0.6, T_go - 0.4)
 and (T_go, T_go + 0.2) are correlated for 7F (r = 0.44); the change-based variant gives r = -0.26.""")),
 dict(kind="methods_unavailable", statement=T("""
 Question for the paper's authors. How were midbrain units assigned to PPN/MRN for Figure 7C (292 cells)? Here all
 units of the midbrain probe in CamKII+ perturbation sessions are used (264 with enough trials, 70 with a Go cue
 increase within 50 ms, against 45).""")),
]
rec = {
 "schema_version": 3, "id": "inagaki-2022-01",
 "datasets": [{"archive": "dandi", "id": "000221", "version": "0.220307.1320", "doi": "10.48324/dandi.000221/0.220307.1320", "relation": "primary"}],
 "paper": "doi:10.1016/j.cell.2022.02.006", "date": "2026-12-09", "entry": "inagaki-2022",
 "provenance": {"kind": "agent", "accountable": {"name": "CatalystNeuro"},
   "agent": {"harness": "Claude Code", "model": "claude-opus-5-5", "protocol": "pilot-20"},
   "runner": {"platform": "GitHub Actions", "url": "https://github.com/encorescience/encore-registry/actions/runs/48238406137"}},
 "outcomes": O, "findings": F,
}
class D(yaml.SafeDumper): pass
def str_rep(dumper, data):
    return dumper.represent_scalar("tag:yaml.org,2002:str", data)
D.add_representer(str, str_rep)
txt = yaml.dump(rec, Dumper=D, sort_keys=False, width=100, allow_unicode=True)
open("attempts/inagaki-2022-01.yaml", "w").write(txt)
print(len(O), "outcomes")
import collections; print(collections.Counter(o["outcome"] for o in O))
PYEOF
. $TMPDIR/venv/bin/activate && uv pip install -q pyyaml 2>/dev/null; python $TMPDIR/rec/make.py && grep -c "'" attempts/inagaki-2022-01.yaml; grep -n ": .*: " attempts/inagaki-2022-01.yaml | head
```

```
57 outcomes
Counter({'blocked': 27, 'reproduced': 13, 'not_reproduced': 12, 'partially_reproduced': 5})
48
328:  notes: 'The midbrain units carry no brain area: one location per session (MB or SC) and coordinates
492:  notes: 'Reading (a), within 0.6 s, control against perturbation (0.25 and 1 mW): Syn+ 0.866 against
```

**Agent calls Bash**

```bash
python - <<'EOF'
import re,os
p=os.environ['TMPDIR']+'/rec/make.py'
s=open(p).read()
s=s.replace("The midbrain units carry no brain area: one location","The midbrain units carry no brain area, only one location")
s=s.replace("Reading (a), within 0.6 s, control against perturbation (0.25 and 1 mW): Syn+","Reading (a), within 0.6 s, control against perturbation (0.25 and 1 mW), Syn+")
s=s.replace("26 of the paper's 57 claims cannot be tested.","24 of the paper's 57 claims are blocked for lack of these data.")
open(p,'w').write(s)
EOF
. $TMPDIR/venv/bin/activate && python $TMPDIR/rec/make.py >/dev/null && python -c "
import yaml,collections;r=yaml.safe_load(open('attempts/inagaki-2022-01.yaml'));print(collections.Counter(o.get('blocked_by') for o in r['outcomes'] if o['outcome']=='blocked'))"; grep -n "^  notes: '\|^  - '\|statement: '" attempts/inagaki-2022-01.yaml | head; grep -c "^  notes: '" attempts/inagaki-2022-01.yaml
```

```
Counter({'data_missing': 24, 'metadata_insufficient': 3})
606:  statement: 'The electrodes table, one row per unit, describes x, y and z as mm from Bregma and depth,
648:  statement: 'Question for the paper''s authors. How are "selectivity explained" and "activity explained"
0
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/inagaki-2022 2>&1 | tail -8; date -u
```

```
Wed Dec  9 07:19:18 UTC 2026
Installed kernelspec registry-inagaki-2022 in executed/inagaki-2022/.venv/share/jupyter/kernels/registry-inagaki-2022
0 error(s)
pass  reproduce_inagaki_2022.ipynb  (670 s)
Wed Dec  9 07:30:37 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; python - <<'EOF'
import nbformat
nb=nbformat.read('executed/inagaki-2022/reproduce_inagaki_2022.ipynb',4)
for c in nb.cells:
    tags=c.metadata.get('tags',[])
    if any(t.startswith('finding') for t in tags):
        print('=====',tags)
        for o in c.get('outputs',[]):
            if o.get('output_type')=='stream' and o.get('name')=='stdout': print(o['text'][:1500])
            elif o.get('output_type')=='error': print('ERROR', o['ename'], o['evalue'])
EOF
```

```
===== ['finding-duplicate-session']
                                                      path       session                                   exp  n_units  n_trials
214                   sub-HI159/sub-HI159_ecephys+ogen.nwb  HI159_090418  hsyn PPN stim, condition 2 bilateral       28       487
216  sub-HI159/sub-HI159_ses-HI159-090418_ecephys+ogen.nwb  HI159_090418  hsyn PPN stim, condition 2 bilateral       28       487

spike counts [371548, 371548] identical spike times: True
identical Go cue times: True

===== ['finding-stimulation-lick-direction']
LickEarly                                0     1
has outcome                          True  False
ptype first lick in (Td+1.2, Td+1.8)            
1     False                           3020   152
      True                               0    45
2     False                           3180   119
      True                               0   128

early-lick trials (LickEarly = 1): 6126 ; with any outcome flag: 0
non-early trials without any outcome flag: 54

[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/and the midbrain and SC units have x of 7824 to 10620 and y of 3332 to 5500, an undescribed/and the midbrain and SC units have x of 7824 to 10620 and y from 3332 upward, an undescribed/' $TMPDIR/rec/make.py && . $TMPDIR/venv/bin/activate && python $TMPDIR/rec/make.py && python tools/entry.py check entries/inagaki-2022 2>&1 | tail -3 && python tools/entry.py handover entries/inagaki-2022 2>&1 | tail -5; ls executed/inagaki-2022/handover/; git status --short | head -20
```

```
57 outcomes
Counter({'blocked': 27, 'reproduced': 13, 'not_reproduced': 12, 'partially_reproduced': 5})
0 error(s)
wrote executed/inagaki-2022/handover
inagaki-2022.yaml
inagaki.py
reproduce_inagaki_2022.ipynb
 M tools/build_site.py
 M tools/site_assets/app.css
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
?? attempts/inagaki-2022-01.yaml
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la .bashrc .bash_profile .gitconfig .mcp.json .profile .ripgreprc .zprofile .zshrc .idea .vscode scripts 2>&1 | head -20; git log -1 --format=%cd
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:45 .bash_profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:45 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:45 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:45 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:45 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:45 .profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:45 .ripgreprc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:45 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:45 .zprofile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:45 .zshrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:45 scripts
Wed Dec 9 00:10:11 2026 +0000
```

**Agent**

I've finished steps 1 to 5 of the Author section for inagaki-2022 and built the handover (step 6). The entry passes `entry.py check` with 0 errors and runs cleanly in 11 min. I did not commit.

The pinned version is 0.220307.1320. The paper cites no version, and the two published versions have identical asset lists.

**(1) Outcomes per claim** (57 claims: 13 reproduced, 5 partially reproduced, 12 not reproduced, 27 blocked)

| Claim | Outcome |
|---|---|
| fig1d, fig1g-mode-latencies, fig2c, figs2d, fig6k (figs6k), figs6h, fig7b, fig7c-alm-go-response-lost | reproduced |
| figs1h, figs1j, figs1l, fig7e, figs8f | reproduced, resting on an assumption |
| fig1-selective-neurons (pool 4762 matches, but fewer cells are selective), fig2-silenced-cell-depth (depth 792 µm matches, but 117 cells against 56), figs2ij, fig6b (p = 0.003, the claim needs < 0.001), figs6n (3 of 7 sessions; this outcome depends on the seed) | partially reproduced |
| fig1-selectivity-switch, fig1f (40–59% against 71.2%), figs1i, fig2e (400/217/183 against 248/150/129), fig2g (D_go is also attenuated, p = 0.029), figs2g, fig6e-stimulation-mode-switch, fig6e-no-lick-and-omitted, figs8c, fig7d, fig7f (r = 0.44); fig7c-ppn-cells-perturbed (rests on an assumption) | not reproduced |
| Thalamus, M1, auditory task, muscimol, whole-cell, video, anatomy and slices (fig3*, figs3d, fig4*, fig5d/e/f, figs5g, figs1ef, fig1g-precede-tongue, fig6d, figs7b/c/ik); fig6c, figs6g, figs6op | blocked: data_missing (24) |
| fig5a, figs5d, fig5g | blocked: metadata_insufficient (3) |

**(2) The dataset, assumptions and questions**

What I found in the data:
- **Duplicated session (rated critical):** HI159_090418 is deposited as two files with identical spikes. I followed the protocol's severity table here, which lists a session deposited twice as critical, even though the shared session ID makes it visible.
- **Early-lick trials (major):** 6126 trials have no outcome flag, so their trial type is lost. These include all 128 stimulation-triggered licks, whose lick direction is therefore also missing.
- **Unit positions (major):** z holds µm but is labelled mm. Midbrain and SC x/y are in an unlabelled frame, and 13 sessions have none. No unit has a brain area.
- **Perturbation timing (major):** the description says the laser starts 600 ms after the Go cue. The ALM data show it starting 600 ms before, as the Methods say.
- **Code 9 (major):** described only as "all other conditions"; it covers 9249 trials.
- **Missing data (major):** the paper's thalamus, M1, auditory-task, whole-cell, video, anatomy and slice data are not in the dandiset. It has 160 ALM sessions against the paper's 173.
- **Minor:** one session has 5607 spikes whose trial ID (413) is beyond its 412-row trial table. Trial start/stop times are all 0.

Assumptions:
- figs1h/j/l: the legends' "129 sessions" are the stimulation plus perturbation sessions. That is 129 files here, counting the duplicate.
- fig7e: control and perturbation trials are pooled in the regression.
- fig7c-ppn-cells-perturbed and figs8f: every unit on the midbrain probe counts as a PPN/MRN cell.

Questions for the paper's authors (recorded as 4 `methods_unavailable` findings):
- How "selectivity explained" and "activity explained" are computed.
- The period for the 2 spikes/s exclusion and the test for session inclusion.
- Which trials and windows Figures 7E and 7F use.
- How midbrain units were assigned to PPN/MRN.

Question to a reader (in `questions/inagaki-2022.yaml`): the figs2g criterion says the projection "falls" in both trial types. In lick-left trials the projection is negative, so the "collapse" the legend describes is a rise. Should the criterion compare magnitudes?

No other dataset of this paper was found.

**(3) Where the protocol was unclear**
1. Several claims share one loading pass, and the per-session and per-cell trial splits are drawn there. I varied the bootstrap and subsampling seeds five ways but drew those splits once, and recorded this as a deviation.
2. Some claims need dataset data plus missing data (fig3b needs ALM and thalamus). The protocol has no partial block, so I blocked the whole claim.
3. The severity table rates a session deposited twice as critical, even when the identical session ID shows it. I followed the table and flagged it for the verifier.
4. A major finding needs a tagged output cell, but tags like `sanity` are not unique. I used `sanity` for the missing-data finding.
5. I checked the clock only for ALM sessions (the population rate rises at the Go cue in 95% of sessions). I did not check it separately for the 15 midbrain sessions I used; only their Go cue responses suggest it holds.

**(4) Runtime and failures**
The run took about 1 h 50 min (05:45 to 07:35 UTC). The notebook takes 11 min with a peak of 2.6 GB, about 7 min of it streaming the files. During development, the code failed on spike trial IDs beyond the trial table and on empty trial groups; both are fixed. The final run had no failures.

Files are in `entries/inagaki-2022/`:
- `reproduce_inagaki_2022.ipynb`
- `inagaki.py`
- `README.md`
- `entry.yaml`

The record is `attempts/inagaki-2022-01.yaml`, and the reader question is `questions/inagaki-2022.yaml`.

## End of run

84 turns, 97 minutes, $9.27 at API prices, result: success.
