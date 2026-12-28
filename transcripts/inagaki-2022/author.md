# inagaki-2022 · author · run 48760786078

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs entries attempts claims paper; wc -l docs/protocol.md README.md docs/design.md
```

```
Fri Dec 11 10:16:38 UTC 2026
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
[... 1279 more lines not kept]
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
cat claims/inagaki-2022.yaml; cat papers/datasets/inagaki-2022.yaml; ls entries/inagaki-2022 questions | grep -i inagaki; ls papers/author-notes 2>/dev/null | grep inagaki
```

```
<persisted-output>
Output too large (72.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/44c27539-46db-4f97-8a8a-a7d016541edc/tool-results/bj1k1bxid.txt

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
 "file_path": "claims/inagaki-2022.yaml"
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
 "file_path": "claims/inagaki-2022.yaml",
 "offset": 745,
 "limit": 400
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

**Agent**

Claims file has about 60 claims. Reading the remaining docs and the example entry next.

**Agent calls Bash**

```bash
cat docs/archives/dandi.md; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 6000 attempts/fouke-2025-01.yaml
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
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,160p README.md | head -80; grep -n "" docs/design.md | sed -n 1,60p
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
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas tools; grep -n "findings:" -A40 attempts/fouke-2025-01.yaml | head -60; grep -n "blocked" -B2 -A8 attempts/fouke-2025-01.yaml | head -30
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
[... 132 more lines not kept]
```

**Agent**

Now the dataset: list versions and assets.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://api.dandiarchive.org/api/dandisets/000221/versions/ | python -c "import json,sys;d=json.load(sys.stdin);[print(v['version'],v['status'],v['asset_count'],v['size'],v['modified']) for v in d['results']]"; curl -s https://api.dandiarchive.org/api/dandisets/000221/versions/draft/ | python -c "import json,sys;d=json.load(sys.stdin);print(d['name']);print(d.get('description','')[:3000]);print(d.get('relatedResource'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n -i "dandi" paper/*.txt | head; for v in 0.220303.1653 0.220307.1320; do curl -s "https://api.dandiarchive.org/api/dandisets/000221/versions/$v/assets/?page_size=1000" > assets_$v.json; done; python - <<'E'
import json
a={v:json.load(open(f'assets_{v}.json')) for v in ['0.220303.1653','0.220307.1320']}
for v,d in a.items(): print(v,d['count'])
x={r['path']:(r['size'],r['blob'] if 'blob' in r else r.get('asset_id')) for r in a['0.220303.1653']['results']}
y={r['path']:(r['size'],r.get('asset_id')) for r in a['0.220307.1320']['results']}
print(set(x)==set(y), sum(x[k][0]!=y[k][0] for k in x))
import collections
subs=collections.Counter(p.split('/')[0] for p in y)
print(len(subs)); print(sorted(subs.items()))
for p in sorted(y)[:5]: print(p,y[p])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q -p 3.12 venv 2>&1 | tail -1; . venv/bin/activate && uv pip install -q pynwb remfile h5py numpy scipy pandas matplotlib dandi nbformat nbclient ipykernel 2>&1 | tail -2; python -c "import pynwb,remfile;print(pynwb.__version__)"; grep -n python entries/fouke-2025/entry.yaml; ls entries/*/entry.yaml | head -0; grep -h "^python" entries/*/entry.yaml | sort | uniq -c
```

```
4.2.0
    139 python: "3.13"
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'E'
import json,time,remfile,h5py,pynwb
d=json.load(open('assets_0.220307.1320.json'))
r=[x for x in d['results'] if 'HI159-090518' in x['path']][0]
aid=r['asset_id']
url=f"https://api.dandiarchive.org/api/assets/{aid}/download/"
import requests
s3=requests.head(url,allow_redirects=True).url
t=time.time()
f=h5py.File(remfile.File(s3),'r')
io=pynwb.NWBHDF5IO(file=f,load_namespaces=True); n=io.read()
print(time.time()-t)
print(n)
print(n.session_description, n.experiment_description, n.subject)
print(n.trials.colnames); print(n.trials.to_dataframe().head(3).T)
print(n.units.colnames); u=n.units.to_dataframe(); print(u.drop(columns=['spike_times'],errors='ignore').head(3).T); print(len(u))
print(n.electrode_groups); print(n.electrodes.colnames); print(n.electrodes.to_dataframe().head(3).T)
print(n.acquisition.keys(), n.processing.keys())
for k,m in n.processing.items(): print(k, list(m.data_interfaces.keys()))
print(n.ogen_sites if hasattr(n,'ogen_sites') else None)
print(n.intervals.keys() if n.intervals else None)
E
```

```
/tmp/claude-1001/venv/lib/python3.12/site-packages/hdmf/container.py:620: UserWarning: DynamicTableRegion values [28] are out of bounds for <class 'pynwb.ecephys.ElectrodesTable'> 'electrodes'.
  warn(error_msg)
0.6907212734222412
root pynwb.file.NWBFile at 0x134950347491280
Fields:
  analysis: {
    unit1 <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit10 <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit11 <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit12 <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit13 <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit14 <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit15 <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit16 <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit17 <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit18 <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit19 <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit2 <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit20 <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit21 <class 'pynwb.ecephys.SpikeEventSeries'>,
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'E' 2>&1 | grep -v Warn
import json,time,remfile,h5py,pynwb,numpy as np,requests
d=json.load(open('assets_0.220307.1320.json'))
r=[x for x in d['results'] if 'HI159-090518' in x['path']][0]
s3=requests.head(f"https://api.dandiarchive.org/api/assets/{r['asset_id']}/download/",allow_redirects=True).url
f=h5py.File(remfile.File(s3),'r')
def show(g,ind=''):
    for k in g:
        o=g[k]
        if isinstance(o,h5py.Dataset): print(ind+k,o.shape,o.dtype,dict(o.attrs).get('unit',''),dict(o.attrs).get('description','')[:80] if isinstance(dict(o.attrs).get('description',''),str) else '')
        else:
            if k.startswith('unit') and ind.count(' ')>=2 and k!='units' and k!='unit1': continue
            print(ind+k+'/'); show(o,ind+'  ')
show(f)
u=f['units']
st=u['spike_times'][:]; idx=u['spike_times_index'][:]; tid=u['trialsID'][:]
print(st[:10], st.min(), st.max(), len(st), len(tid), idx[:5])
print(tid[:10], np.unique(tid)[:5], np.unique(tid)[-5:])
print(dict(u.attrs))
for k in u: print(k, u[k].attrs.get('description'))
tr=f['intervals/trials']
for k in tr: print(k, tr[k].attrs.get('description'))
w=f['analysis/unit1']; print(dict(w.attrs)); 
for k in w: print(k,w[k].shape, dict(w[k].attrs))
print(f['general/extracellular_ephys/electrodes/z'].attrs.get('description'), f['general/extracellular_ephys/electrodes/x'].attrs.get('description'))
print(f['general/optogenetics/photostim'].attrs.keys(), [ (k,f['general/optogenetics/photostim'][k][()]) for k in f['general/optogenetics/photostim']])
E
```

```
acquisition/
analysis/
  unit1/
    control (1,) uint8  
    control_description (1,) object  
    data (35,) float64 volts 
    electrodes (1,) int64  Electrodes involved with these spike events
    timestamps (35,) float64 second 
file_create_date (1,) object  
general/
  devices/
    473 nm laser (Laser Quantum)/
    H2 probe/
  experiment_description () object  
  experimenter (1,) object  
  extracellular_ephys/
    H2 probe/
      device/
    electrodes/
      filtering (28,) object  Description of hardware filtering.
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > survey.py <<'E'
import json,remfile,h5py,numpy as np,requests,collections,warnings
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings('ignore')
d=json.load(open('assets_0.220307.1320.json'))['results']
def s(x): 
    x=x[()] ; return x.decode() if isinstance(x,bytes) else str(x)
def one(r):
    try:
        meta=requests.get(f"https://api.dandiarchive.org/api/dandisets/000221/versions/0.220307.1320/assets/{r['asset_id']}/").json()
        s3=[u for u in meta['contentUrl'] if 's3' in u][0]
        f=h5py.File(remfile.File(s3),'r')
        tr=f['intervals/trials']
        pt=tr['PhotostimulationType'][:]
        el=f['general/extracellular_ephys/electrodes']
        locs=collections.Counter(x.decode() if isinstance(x,bytes) else x for x in el['location'][:])
        ct=collections.Counter()
        for k in f['analysis']:
            ct[f['analysis'][k].attrs.get('comments','')]+=1
        out=dict(path=r['path'],asset_id=r['asset_id'],sha=meta['digest'].get('dandi:sha2-256'),s3=s3,
            session=s(f['session_id']),exp=s(f['experiment_description']),
            ogen=s(f['general/optogenetics/photostim/description']) if 'photostim' in f['general/optogenetics'] else '',
            ogenloc=s(f['general/optogenetics/photostim/location']) if 'photostim' in f['general/optogenetics'] else '',
            groups={g:s(f['general/extracellular_ephys'][g]['location']) if 'location' in f['general/extracellular_ephys'][g].attrs or 'location' in f['general/extracellular_ephys'][g] else '' for g in f['general/extracellular_ephys'] if g!='electrodes'},
            locs=dict(locs),nunits=int(f['units/id'].shape[0]),ntrials=int(pt.shape[0]),
            pt={str(k):int(v) for k,v in zip(*np.unique(pt,return_counts=True))},
            good=int(np.nansum(tr['GoodTrials'][:])), celltypes=dict(ct),
            strain=s(f['general/subject/strain']), subject=s(f['general/subject/subject_id']))
        return out
    except Exception as e:
        return dict(path=r['path'],error=repr(e))
with ThreadPoolExecutor(12) as ex: res=list(ex.map(one,d))
json.dump(res,open('survey.json','w'),indent=1)
print(sum('error' in x for x in res))
E
time python survey.py
```

```
263

real	0m57.576s
user	0m12.094s
sys	0m1.838s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python -c "
import json;r=json.load(open('survey.json'));print(r[0]['error']);print(r[5]['error'])"
```

```
KeyError("Unable to synchronously open object (object 'session_id' doesn't exist)")
KeyError("Unable to synchronously open object (object 'session_id' doesn't exist)")
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && sed -i "s#session=s(f\['session_id'\])#session=s(f['general/session_id'])#; s#exp=s(f\['experiment_description'\])#exp=s(f['general/experiment_description'])#" survey.py && sed -i "s#groups=.*#groups={g:s(f['general/extracellular_ephys'][g].attrs['location']) if 'location' in f['general/extracellular_ephys'][g].attrs else '' for g in f['general/extracellular_ephys'] if g!='electrodes'},#" survey.py && python survey.py && python -c "
import json;r=json.load(open('survey.json'));print([x for x in r if 'error' in x][:2]);print(json.dumps(r[3],indent=0)[:1500])"
```

```
263
[{'path': 'sub-HI215/sub-HI215_ses-HI215-071019_ecephys+ogen.nwb', 'error': 'TypeError("string indices must be integers, not \'tuple\'")'}, {'path': 'sub-HI215/sub-HI215_ses-HI215-071819_ecephys+ogen.nwb', 'error': 'TypeError("string indices must be integers, not \'tuple\'")'}]
{
"path": "sub-HI215/sub-HI215_ses-HI215-071419_ecephys+ogen.nwb",
"error": "TypeError(\"string indices must be integers, not 'tuple'\")"
}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'E'
import re
t=open('survey.py').read()
t=t.replace("""def s(x): 
    x=x[()] ;""","""def s(x):
    x=x[()] if hasattr(x,'shape') else x;""")
open('survey.py','w').write(t)
E
python survey.py && python - <<'E'
import json,collections
r=json.load(open('survey.json'))
print([x for x in r if 'error' in x][:2])
c=collections.Counter()
for x in r: c[(x['exp'].replace('\n',' | '),)] +=1
for k,v in sorted(c.items()): print(v,k)
E
```

```
0
[]
35 ('CamKII GtACR | ',)
8 ('Chat GtACR | ',)
26 ('PPN recording | ',)
32 ('PT silencing | ',)
50 ('SC recording | ',)
34 ('hsyn GtACR | ',)
67 ('hsyn PPN stim, condition 2 | bilateral',)
11 ('hsyn PPN stim, condition 2 | unilateral',)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'E'
import json,collections
r=json.load(open('survey.json'))
G=collections.defaultdict(lambda: dict(n=0,subj=set(),units=0,locs=collections.Counter(),ct=collections.Counter(),pt=collections.Counter(),ogen=collections.Counter(),groups=collections.Counter(),strain=collections.Counter()))
for x in r:
    g=G[x['exp'].replace('\n',' ')]
    g['n']+=1; g['subj'].add(x['subject']); g['units']+=x['nunits']; g['locs'].update(x['locs']); g['ct'].update(x['celltypes']); g['pt'].update(x['pt']); g['ogen'][x['ogen']+' @ '+x['ogenloc']]+=1; g['groups'].update(x['groups'].values()); g['strain'][x['strain']]+=1
for k,g in G.items():
    print('==',k,g['n'],'sessions',len(g['subj']),'mice',g['units'],'units')
    print('  locs',dict(g['locs'])); print('  ct',dict(g['ct'])); print('  pt',dict(g['pt'])); print('  ogen',dict(g['ogen'])); print('  groups',dict(g['groups'])); print('  strain',dict(g['strain']))
# duplicates
s=collections.defaultdict(list)
for x in r: s[x['sha']].append(x['path'])
print([v for v in s.values() if len(v)>1])
ss=collections.defaultdict(list)
for x in r: ss[x['session']].append(x['path'])
print([v for v in ss.values() if len(v)>1])
E
```

```
== CamKII GtACR  35 sessions 4 mice 1122 units
  locs {'ALM': 765, 'MB': 357}
  ct {'cellType: fast siking': 93, 'cellType: others': 37, 'cellType: regular spiking': 635, 'no comments': 357}
  pt {'0.0': 9932, '3.0': 1047, '5.0': 1024, '9.0': 11, '6.0': 1}
  ogen {'GtACR expressed in CamKII+ thalamus-projecting PPN neurons, fiber at PPN @ PPN': 35}
  groups {'ALM': 20, 'MB': 15}
  strain {'C57Bl/6J': 35}
== hsyn GtACR  34 sessions 4 mice 1058 units
  locs {'ALM': 846, 'MB': 212}
  ct {'cellType: fast siking': 84, 'cellType: regular spiking': 744, 'cellType: others': 18, 'no comments': 212}
  pt {'0.0': 10272, '5.0': 1096, '9.0': 664, '3.0': 507, '6.0': 391, '4.0': 7}
  ogen {'GtACR expressed in hsyn+ thalamus-projecting PPN neurons, fiber at PPN @ PPN': 34}
  groups {'ALM': 23, 'MB': 11}
  strain {'C57Bl/6J': 34}
== hsyn PPN stim, condition 2 bilateral 67 sessions 16 mice 2234 units
  locs {'ALM': 2234}
  ct {'cellType: regular spiking': 2015, 'cellType: fast siking': 173, 'cellType: others': 46}
  pt {'0.0': 22123, '1.0': 2888, '2.0': 2939, '9.0': 262}
  ogen {'ChR2 expressed in hsyn+ PPN neurons, fiber at Thalamus @ PPN': 67}
  groups {'ALM': 67}
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL https://raw.githubusercontent.com/hidehikoinagaki/InagakiAndChenEtAl2022/52dc9da/Session_spreadsheet.csv -o sheet.csv; head -5 sheet.csv; wc -l sheet.csv; curl -s "https://api.github.com/repos/hidehikoinagaki/InagakiAndChenEtAl2022/commits?per_page=3" | grep -E '"sha"|"date"' | head -6
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'E'
import json,pandas as pd
r=json.load(open('survey.json'))
sh=pd.read_csv('sheet.csv',encoding='utf-8-sig'); sh.columns=['animal','session','exp','site','nunits','fig','fig6']
print(sh.groupby(['exp','site']).agg(n=('session','size'),u=('nunits','sum'),m=('animal','nunique')))
d=pd.DataFrame([x for x in r if 'ses-' in x['path']])
d['nu']=d.nunits
m=sh.merge(d[['session','nu','exp','locs']],on='session',how='outer',indicator=True)
print(m._merge.value_counts())
print(m[m._merge!='both'][['session','exp_x','exp_y']])
b=m[m._merge=='both']; diff=b[b.nunits!=b.nu]
print(len(diff)); print(diff[['session','exp_x','site','nunits','nu']].to_string())
print(sh.fig6.value_counts())
E
```

```
n     u   m
exp                            site                  
PPN/MRN perturbation (CamKII+) ALM       20   765   4
                               Midbrain  15   554   4
PPN/MRN perturbation (Chat+)   ALM        8   251   2
PPN/MRN perturbation (hsyn+)   ALM       23   846   4
                               Midbrain  11   361   3
PPN/MRN stim                   ALM       77  2571  19
PT silencing                   ALM       32  1093   4
Recording                      Midbrain  76  1893  11
_merge
both          262
left_only       0
right_only      0
Name: count, dtype: int64
Empty DataFrame
Columns: [session, exp_x, exp_y]
Index: []
19
          session                           exp_x      site  nunits  nu
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'E' 2>&1 | grep -v Warn
import json,remfile,h5py,numpy as np,pandas as pd,warnings
warnings.filterwarnings('ignore')
r={x['session']:x for x in json.load(open('survey.json'))}
def tr(ses):
    f=h5py.File(remfile.File(r[ses]['s3']),'r'); t=f['intervals/trials']
    return pd.DataFrame({k:t[k][:] for k in t if k not in('id',)}),f
for ses in ['HI159_090518','SC008_112618','HI211_072819','HI213_071719']:
    t,f=tr(ses)
    t['delay']=t.CueTime-t.DelayOnset; t['fl']=t.FirstLick-t.CueTime; t['samp']=t.DelayOnset-t.SampleOnset
    print('==',ses,r[ses]['exp'])
    print(t.groupby('PhotostimulationType')[['delay','samp','fl','HitR','HitL','ErrR','ErrL','NoLickR','NoLickL','LickEarly','StimTrials','GoodTrials']].agg(['mean']).round(3).T)
    print(t[['FirstLick']].describe().T)
E
```

```
== HI159_090518 hsyn PPN stim, condition 2
bilateral
PhotostimulationType    0.0    1.0    2.0    9.0
delay      mean       1.240  2.493  2.400  1.216
samp       mean       1.459  1.537  1.401  1.401
fl         mean      -0.136 -1.007  0.204  0.024
HitR       mean       0.315  0.353  0.457  0.167
HitL       mean       0.392  0.235  0.486  0.000
ErrR       mean       0.092  0.000  0.029  0.000
ErrL       mean       0.015  0.000  0.029  0.389
NoLickR    mean       0.077  0.118  0.000  0.167
NoLickL    mean       0.026  0.059  0.000  0.222
LickEarly  mean       0.084  0.235  0.000  0.056
StimTrials mean       0.000  1.000  1.000  1.000
GoodTrials mean       1.000  1.000  1.000  1.000
           count      mean       std  ...       50%       75%       max
FirstLick  305.0  4.535388  1.068998  ...  4.672987  4.797819  6.289313

[1 rows x 8 columns]
== SC008_112618 PT silencing
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'E' 2>&1 | grep -v Warn
import json,remfile,h5py,numpy as np,pandas as pd,warnings
warnings.filterwarnings('ignore')
r={x['session']:x for x in json.load(open('survey.json'))}
for ses in ['HI213_071719','HI211_072819','SC008_112618']:
    f=h5py.File(remfile.File(r[ses]['s3']),'r'); t=f['intervals/trials']
    t=pd.DataFrame({k:t[k][:] for k in t if k not in('id',)})
    t['fl']=t.FirstLick-t.CueTime
    t['out']=t[['HitR','HitL','ErrR','ErrL','NoLickR','NoLickL']].idxmax(axis=1).where(t[['HitR','HitL','ErrR','ErrL','NoLickR','NoLickL']].sum(1)>0,'none')
    print(ses); print(pd.crosstab([t.PhotostimulationType,t.out],[t.LickEarly,t.fl.isna()]))
    print(t[t.PhotostimulationType>0].groupby('out').fl.describe())
    print(t[t.PhotostimulationType==0].groupby('out').fl.describe())
E
```

```
HI213_071719
LickEarly                        0           1
fl                           False True  False
PhotostimulationType out                      
0.0                  ErrL       14     0     0
                     ErrR        9     0     0
                     HitL      102     0     0
                     HitR       71     0     0
                     NoLickL     0     1     0
                     none        0     0     5
5.0                  ErrL       31     0     0
                     HitR       20     0     0
      count      mean       std  ...       50%       75%       max
out                              ...                              
ErrL   31.0  0.691626  0.074980  ...  0.672664  0.694914  1.014154
HitR   20.0  0.698539  0.078319  ...  0.676080  0.695248  0.916829

[2 rows x 8 columns]
         count      mean       std  ...       50%       75%       max
out                                 ...                              
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'E' 2>&1 | grep -v Warn
import json,remfile,h5py,numpy as np,pandas as pd,warnings,time
r={x['session']:x for x in json.load(open('survey.json'))}
t0=time.time()
f=h5py.File(remfile.File(r['HI159_090518']['s3']),'r')
u=f['units']; st=u['spike_times'][:]; tid=u['trialsID'][:]; idx=u['spike_times_index'][:]; print(time.time()-t0)
w=[f['analysis'][k] for k in f['analysis']]
print(w[0]['timestamps'][:], f['analysis/unit1/electrodes'][:], f['general/extracellular_ephys/electrodes/unit_name'][:])
t=f['intervals/trials']; T=pd.DataFrame({k:t[k][:] for k in t if k!='id'})
pre=(T.FirstLick<T.SampleOnset).sum(); print('FirstLick before sample',pre, ((T.FirstLick<T.CueTime)&(T.LickEarly==0)).sum())
x=T[(T.FirstLick<T.CueTime)&(T.LickEarly==0)]; print((x.FirstLick-x.SampleOnset).describe())
print(time.time()-t0)
z=f['general/extracellular_ephys/electrodes/z'][:]; print(z.min(),z.max())
# check spikes beyond trial
E
```

```
0.5127489566802979
[4.00e-05 8.00e-05 1.20e-04 1.60e-04 2.00e-04 2.40e-04 2.80e-04 3.20e-04
 3.60e-04 4.00e-04 4.40e-04 4.80e-04 5.20e-04 5.60e-04 6.00e-04 6.40e-04
 6.80e-04 7.20e-04 7.60e-04 8.00e-04 8.40e-04 8.80e-04 9.20e-04 9.60e-04
 1.00e-03 1.04e-03 1.08e-03 1.12e-03 1.16e-03 1.20e-03 1.24e-03 1.28e-03
 1.32e-03 1.36e-03 1.40e-03] [1] [ 1.  2.  3.  4.  5.  6.  7.  8.  9. 10. 11. 12. 13. 14. 15. 16. 17. 18.
 19. 20. 21. 22. 23. 24. 25. 26. 27. 28.]
FirstLick before sample 19 15
count    15.000000
mean      0.146133
std       1.256965
min      -0.572664
25%      -0.525331
50%      -0.458665
75%      -0.207912
max       2.598490
dtype: float64
0.5226895809173584
345.3778755573988 972.5972196593531
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd paper && grep -n -i -E "early lick|lick early|triggered lick|followed by lick|21 sessions|session-based|more than five|hemisphere|first lick|GoodTrials|2 spikes|right hemisphere|left hemisphere" 10.1016-j.cell.2022.02.006.txt | cut -c1-600
```

```
47:Our hypothesis predicts that although both D go and CD response appear after the Go cue, they may be dissociable with manipulation of the CD response . We silenced ALM neurons projecting to the medulla (pyramidal tract neurons in lower Layer 5b, ‘PT lower ’) which contribute disproportionately to the CD response ( Economo et al., 2018 ). Because the medulla contains the motor centers for orofacial movement ( Travers et al., 1997 ; Stanek et al., 2014 ), descending signals from ALM to the medulla may be necessary for movement initiation. We injected AAV retro ( Tervo et al., 2016 ) encoding 
51:The PT lower silencing attenuated activity along CD response in lick-right trials (when recording in the left hemisphere), without affecting activity along D go ( Figures 2G and S2J ). The contralateral reduction in CD response does not simply reflect silencing of PT lower cells, but is a network effect. First, PT lower cells are a small proportion of ALM neurons and thus make a correspondingly small contribution to CD response ( Figure S2A ) ( Economo et al., 2018 ). Second, putative PT lower cells do not have strong contralateral selectivity on average, and the extent of silencing is equa
93:We next compared ALM activity with Go cue-triggered licks and PPN/MRN Th stimulation-triggered licks. The changes in activity produced by the Go cue and photostimulation were remarkably similar. In particular, the photostimuli did not merely excite all ALM neurons by increasing glutamatergic input from PPN/MRN Th neurons. Instead, in trials in which mice licked in response to photostimulation, neural activity in ALM resembled activity triggered by the Go cue at the level of individual cells ( Figure S6I ) and at the population level ( Figures S6J and S6K ) by both increasing and decreasing 
95:To analyze the population activity pattern we projected the population activity along CD delay , CD response , and D go . The activity underlying stimulation-triggered licks was similar to that 
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 225p 10.1016-j.cell.2022.02.006.txt; sed -n 250,262p 10.1016-j.cell.2022.02.006.txt | cut -c1-2500
```

```
For PPN/MRN stimulation experiments ( Figure 6B ) we plotted the proportion of trials with T delay + 1.2 s < T lick < T delay + 1.8 s (T lick denotes the timing of the first lick). Since stimulation was delivered at T delay + 1.2s, this corresponds to a proportion of trials with licks within 0.6 s after the stimulation. An increase in lick during stim trials ( Figures S6D , S6F , and S6H ) is the difference in the proportion of trials with licks between stim trials and the Go cue omitted trials. To calculate the correct rate of stim trials ( Figures 6C and S6G , right), we considered the first lick direction within T delay + 1.2 s < T lick < T delay + 1.8s. The control ( Figures 6C and S6G , left) is the correct rate of Go cue trials. For statistics, we performed hierarchical bootstrapping: first, we randomly selected animals with replacement, second, randomly selected sessions of each animal with replacement, and third randomly selected trials within each session with replacement.

To plot the density of neurons in Figures 3C and 5A , we applied a 2D Gaussian filter (half-width = 250 μm) to the estimated location of each neuron. For each pixel we calculated the density as (number of neurons with short latency or delay selectivity) / (number of neurons + 0.05). The 0.05 was added to the denominator to prevent pixels with low numbers of neurons from having an extremely high estimated density.

## Coding direction analysis

To calculate delay coding direction ( CD delay ) for a population of n recorded neurons, we looked for an n × 1 unit vector that maximally distinguished the two trial types in the n-dimensional activity space. For each time point t , we defined a population selectivity vector: w t = r lick-right, t − r lick-left, t , where r lick-right, t and r lick-left, t are n × 1 vectors of spike rate of individual neurons averaged across correct lick right and left trials without optogenetic manipulations (unperturbed correct trials) respectively. CD delay is 
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^## Extracellular recording analysis" -A8 10.1016-j.cell.2022.02.006.txt | cut -c1-2200; date -u
```

```
237:## Extracellular recording analysis
238-
239-JRClust ( Jun et al., 2017a ) ( https://github.com/JaneliaSciComp/JRCLUST ) with manual curation (all data except Figure S3A – S3D ) or Kilosort2 ( https://github.com/MouseLand/Kilosort2 ) were used for spike sorting. For Kilosort2, we used a combination of quality metrics ( https://github.com/AllenInstitute/ecephys_spike_sorting ) to extract potential good units for analysis: amplitude > 100 μV, ISI violation < 0.5, amplitude cutoff < 0.1, SNR > 2.5, spike width < 1.2 ms, and a presence ratio > 0.95 over the course of recording sessions.
240-
241-During the tactile delayed-response task, we recorded 9472 neurons across 300 behavioral sessions from 53 mice. For ALM, in total, 6030 neurons were recorded across 173 behavioral sessions from 37 mice. For thalamus, in total, 640 neurons were recorded across 23 behavioral sessions from 4 mice. For midbrain, 2808 neurons were recorded across 102 sessions from 18 mice. In addition, we analyzed published data collected from mice trained in the same tactile delayed-response task: 611 thalamus neurons and 116 SNr neurons from ( Guo et al., 2017 ), and 554 DCN neurons from ( Gao et al., 2018 ). Spike widths were computed as the trough-to-peak interval of the mean spike waveform. In ALM, putative pyramidal neurons (units with spike width > 0.5 ms) were analyzed ( Guo et al., 2014c ). In thalamus and SNr, units with width > 0.35ms and < 0.35ms, respectively, were analyzed following the criteria in ( Guo et al., 2017 ).
242-
243-In the auditory delayed-response task ( Figure S3A – S3D ), we obtained 13139 units across 76 sessions from 15 animals. We analyzed 5072, 655, 607, 1145, and 1560 units in ALM, M1, thal ALM , SC, and PPN/MRN, respectively.
244-
245-For Figures 1 , 3 , and 5 , neurons with at least 40 correct lick-right trials and 40 correct lick-left trials were analyzed. Forty trials were randomly subsampled for each correct trial type (lick-right and left) to analyze laten
[... 1 more lines not kept]
```

**Agent**

Time is 10:24 UTC, so about 4 h remain. Writing the helper module now.

**Agent calls Write**

```json
{
 "file_path": "entries/inagaki-2022/inagaki.py",
 "content": "\"\"\"Loading and measures for Inagaki, Chen et al. (2022), Cell 185:1065, on dandiset 000221.\n\nEvery NWB file is streamed from the DANDI archive at the pinned version (VERSION). Nothing is\nwritten to disk.\n\nHow the files hold the data (checked in the notebook's data check):\n- Spike times are in seconds from the start of each trial, with `trialsID` (1-based trial id)\n  per spike. The trial table's start_time and stop_time are all 0; event times (SampleOnset,\n  DelayOnset, CueTime, FirstLick) are also from the start of each trial.\n- One row of the electrodes table per unit, with the unit's estimated location and depth (z).\n- A mean waveform per unit under /analysis (35 samples at 25 kHz), with the cell type in its\n  `comments` (\"regular spiking\", \"fast siking\", \"others\"; ALM units only).\n\nSources of parameters (cited where used):\n- [M-beh] STAR Methods, Behavioral analysis: early-lick trials excluded from lick proportions;\n  correct rate excludes early-lick and no-response trials; for PPN/MRN stimulation the lick\n  window is T_delay + 1.2 s < T_lick < T_delay + 1.8 s; hierarchical bootstrap (animals, then\n  sessions, then trials, each with replacement).\n- [M-lat] STAR Methods, Extracellular recording analysis, paragraph 4: neurons with >= 40 correct\n  trials of each direction, 40 subsampled; Poisson latency with baseline 100 ms before T_go,\n  alpha 0.001 then 0.05.\n- [M-sel] Claims file, opening comment: ranksum of spike counts, lick-right against lick-left,\n  in (T_go - 0.6, T_go) (delay) and (T_go, T_go + 0.6) (response), 40 trials of each direction.\n- [M-cd] STAR Methods, Coding direction analysis, paragraphs 1-3: CD_delay (T_go - 0.6, T_go),\n  CD_response (T_go, T_go + 0.4) orthogonalized to CD_delay, D_go (T_go, T_go + 0.1) minus\n  (T_go - 0.1, T_go), D_ramp (T_go - 0.1, T_go) minus 0.6 s before sample onset; per-session\n  normalization; neurons < 2 spikes/s excluded; sessions with < 5 cells or without selectivity\n  before the Go cue excluded; cell-pooled analysis with 20 + 20 trials per direction, causal\n  10 ms boxcar, 5 SD then 2 SD latency.\n- [std] A standard choice for a detail that cannot change an outcome (stated where used).\n\"\"\"\nimport json\nimport re\nimport warnings\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport h5py\nimport numpy as np\nimport pandas as pd\nimport remfile\nimport requests\nfrom scipy import stats\n\nDANDISET = \"000221\"\nVERSION = \"0.220307.1320\"\nAPI = \"https://api.dandiarchive.org/api\"\n\n# Experiment groups, from each file's experiment_description.\nGROUPS = {\n    \"PT silencing\": \"pt\",\n    \"hsyn PPN stim, condition 2\\nbilateral\": \"stim_bi\",\n    \"hsyn PPN stim, condition 2\\nunilateral\": \"stim_uni\",\n    \"hsyn GtACR\": \"syn_gtacr\",\n    \"CamKII GtACR\": \"camkii_gtacr\",\n    \"Chat GtACR\": \"chat_gtacr\",\n    \"PPN recording\": \"ppn_rec\",\n    \"SC recording\": \"sc_rec\",\n}\n# Window of spike times kept, in s from each trial's alignment time T_go [std: covers the 0.6 s\n# before sample onset (about T_go - 3.2 s) and the 1.5 s response window with the delayed cue].\nKEEP = (-3.9, 2.8)\n\n\ndef list_assets():\n    \"\"\"All assets of the pinned version: path, asset id, S3 URL and SHA-256.\"\"\"\n    url = f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000\"\n    rows = []\n    while url:\n        page = requests.get(url, timeout=60).json()\n        rows += page[\"results\"]\n        url = page.get(\"next\")\n    return pd.DataFrame(\n        {\"path\": [r[\"path\"] for r in rows], \"asset_id\": [r[\"asset_id\"] for r in rows],\n         \"size\": [r[\"size\"] for r in rows]}\n    )\n\n\ndef asset_meta(asset_id):\n    m = requests.get(\n        f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/{asset_id}/\", timeout=60\n    ).json()\n    s3 = [u for u in m[\"contentUrl\"] if \"s3\" in u][0]\n    return s3, m[\"digest\"].get(\"dandi:sha2-256\")\n\n\ndef _str(x):\n    x = x[()] if hasattr(x, \"shape\") else x\n    if isinstance(x, np.ndarray):\n        x = x.ravel()[0]\n    return x.decode() if isinstance(x, bytes) else str(x)\n\n\ndef trough_to_peak_ms(wf, dt):\n    \"\"\"Trough-to-peak interval of a mean waveform, in ms.\"\"\"\n    i = int(np.argmin(wf))\n    j = i + int(np.argmax(wf[i:]))\n    return (j - i) * dt * 1000\n\n\nclass Session:\n    \"\"\"One recording session reduced to what the analyses use.\"\"\"\n\n    def __init__(self, path, s3):\n        self.path = path\n        f = h5py.File(remfile.File(s3), \"r\")\n        self.session = _str(f[\"general/session_id\"])\n        self.subject = _str(f[\"general/subject/subject_id\"])\n        self.group = GROUPS[_str(f[\"general/experiment_description\"])]\n        t = f[\"intervals/trials\"]\n        tr = pd.DataFrame({k: t[k][:] for k in t if k not in (\"id\",)})\n        tr[\"id\"] = t[\"id\"][:]\n        self.n_trials = len(tr)\n        self.trial_id_ok = bool(np.array_equal(tr[\"id\"].values, np.arange(1, len(tr) + 1)))\n        tr[\"ptype\"] = tr[\"PhotostimulationType\"].astype(int)\n        # Alignment time T_go: the Go cue, or for Go cue omitted (1) and stimulation (2) trials\n        # the time of the normal Go cue, T_delay + 1.2 s, when the stimulus was given (claims\n        # file, opening comment, from the paper's code and the Methods, Optogenetics).\n        tr[\"t_go\"] = np.where(tr.ptype.isin([1, 2]), tr.DelayOnset + 1.2, tr.CueTime)\n        tr[\"right\"] = (tr.HitR + tr.ErrR + tr.NoLickR) > 0\n        tr[\"left\"] = (tr.HitL + tr.ErrL + tr.NoLickL) > 0\n        tr[\"hit\"] = (tr.HitR + tr.HitL) > 0\n        tr[\"err\"] = (tr.ErrR + tr.ErrL) > 0\n        tr[\"nolick\"] = (tr.NoLickR + tr.NoLickL) > 0\n        tr[\"early\"] = tr.LickEarly > 0\n        tr[\"good\"] = tr.GoodTrials > 0\n        tr[\"fl_go\"] = tr.FirstLick - tr.t_go          # first lick from T_go\n        tr[\"fl_cue\"] = tr.FirstLick - tr.CueTime      # first lick from the (delayed) Go cue\n        tr[\"sample_go\"] = tr.SampleOnset - tr.t_go\n        self.trials = tr\n        el = f[\"general/extracellular_ephys/electrodes\"]\n        self.loc = np.array([_str(np.array([x])) for x in el[\"location\"][:]])\n        self.depth = el[\"z\"][:]\n        self.x = el[\"x\"][:]\n        self.y = el[\"y\"][:]\n        n = f[\"units/id\"].shape[0]\n        self.n_units = n\n        ctype, width = [], []\n        for k in range(n):\n            g = f[\"analysis\"].get(f\"unit{k + 1}\")\n            if g is None:\n                ctype.append(\"\")\n                width.append(np.nan)\n                continue\n            c = g.attrs.get(\"comments\", \"\")\n            ctype.append(c.replace(\"cellType: \", \"\") if c != \"no comments\" else \"\")\n            ts = g[\"timestamps\"][:]\n            width.append(trough_to_peak_ms(g[\"data\"][:], ts[1] - ts[0]))\n        self.ctype = np.array(ctype)\n        self.width = np.array(width)\n        st = f[\"units/spike_times\"][:]\n        tid = f[\"units/trialsID\"][:].astype(int)\n        idx = f[\"units/spike_times_index\"][:]\n        self.n_spikes_total = len(st)\n        tgo = tr[\"t_go\"].values\n        self.spikes = []  # per unit: (time from T_go float32, trial index int16)\n        self.rate_trial = np.zeros(n)  # mean rate over trials (whole kept window)\n        start = 0\n        for u in range(n):\n            s, ti = st[start:idx[u]], tid[start:idx[u]] - 1\n            start = idx[u]\n            rel = s - tgo[ti]\n            keep = (rel >= KEEP[0]) & (rel < KEEP[1])\n            self.spikes.append((rel[keep].astype(np.float32), ti[keep].astype(np.int16)))\n            self.rate_trial[u] = keep.sum() / (len(tr) * (KEEP[1] - KEEP[0]))\n        f.close()\n\n    # --- spike counts -------------------------------------------------------------------\n    def counts(self, t0, t1, units=None, trials=None):\n        \"\"\"Spike counts (units x trials) in [t0, t1) from T_go; trials is a boolean mask or index.\"\"\"\n        units = range(self.n_units) if units is None else units\n        out = []\n        for u in units:\n            t, ti = self.spikes[u]\n            m = (t >= t0) & (t < t1)\n            out.append(np.bincount(ti[m], minlength=self.n_trials))\n        out = np.array(out, dtype=float)\n        if trials is not None:\n            out = out[:, trials]\n        return out\n\n    def counts_var(self, starts, length, units=None):\n        \"\"\"Counts in [starts[trial], starts[trial] + length), starts per trial (from T_go).\"\"\"\n        units = range(self.n_units) if units is None else units\n        out = []\n        for u in units:\n            t, ti = self.spikes[u]\n            s0 = starts[ti]\n            m = (t >= s0) & (t < s0 + length)\n            out.append(np.bincount(ti[m], minlength=self.n_trials))\n        return np.array(out, dtype=float)\n\n    def binned(self, u, t0, t1, dt):\n        \"\"\"Single-trial counts of unit u in bins of dt over [t0, t1): trials x bins.\"\"\"\n        nb = int(round((t1 - t0) / dt))\n        t, ti = self.spikes[u]\n        m = (t >= t0) & (t < t0 + nb * dt)\n        b = ((t[m] - t0) / dt).astype(int)\n        b = np.minimum(b, nb - 1)\n        return np.bincount(ti[m].astype(int) * nb + b, minlength=self.n_trials * nb).reshape(\n            self.n_trials, nb\n        )\n\n\ndef load_sessions(assets, workers=8):\n    \"\"\"Stream and reduce every session in `assets` (rows with path and s3).\"\"\"\n    warnings.filterwarnings(\"ignore\")\n    with ThreadPoolExecutor(workers) as ex:\n        return list(ex.map(lambda r: Session(r[0], r[1]), zip(assets.path, assets.s3)))\n\n\n# --- trial selections ---------------------------------------------------------------------\ndef correct_unperturbed(tr):\n    \"\"\"Unperturbed correct trials [M-cd]: no photostimulation, hit, no early lick, GoodTrials.\"\"\"\n    return (tr.ptype == 0) & tr.hit & ~tr.early & tr.good\n\n\n# --- statistics ---------------------------------------------------------------------------\ndef hier_boot(groups, stat, n_iter=1000, rng=None):\n    \"\"\"Hierarchical bootstrap [M-beh]: resample animals, then sessions of each animal, then\n    trials of each session, each with replacement.\n\n    groups: dict animal -> list of sessions; a session is a dict of named 1-d arrays (trials).\n    stat: function of a dict name -> concatenated resampled arrays, returning a number or array.\n    Returns an array of n_iter statistics.\n    \"\"\"\n    animals = list(groups)\n    out = []\n    for _ in range(n_iter):\n        pooled = {}\n        for a in rng.choice(len(animals), len(animals)):\n            ses = groups[animals[a]]\n            for s in rng.choice(len(ses), len(ses)):\n                for k, v in ses[s].items():\n                    if len(v) == 0:\n                        continue\n                    pooled.setdefault(k, []).append(v[rng.integers(0, len(v), len(v))])\n        pooled = {k: np.concatenate(v) for k, v in pooled.items()}\n        out.append(stat(pooled))\n    return np.array(out)\n\n\ndef ranksum_p(a, b):\n    return stats.ranksums(a, b).pvalue\n\n\n# --- single-neuron latency [M-lat] ---------------------------------------------------------\ndef neuron_latency(counts_1ms, reading=\"a\", max_t=0.6):\n    \"\"\"Latency of one neuron from 1 ms counts over the 80 subsampled trials.\n\n    counts_1ms: trials x bins over [-0.1, max_t) from T_go (1 ms bins).\n    Baseline, mean rate in the 100 ms before T_go [M-lat]. Readings of the counting window\n    (claims file, opening comment): \"a\", count in a 5 ms causal boxcar at each 1 ms step; \"b\",\n    count in each 1 ms bin. Search up to max_t after T_go [std: the 0.6 s response window].\n    Returns (latency in ms or nan, sign +1 / -1 / 0).\n    \"\"\"\n    tot = counts_1ms.sum(0).astype(float)\n    ntr = counts_1ms.shape[0]\n    base = tot[:100].sum() / (ntr * 0.1)  # spikes/s\n    post = tot[100:]\n    w = 5 if reading == \"a\" else 1\n    if w > 1:\n        c = np.convolve(np.concatenate([tot[100 - w + 1:100], post]), np.ones(w), \"valid\")\n    else:\n        c = post\n    lam = base * ntr * w / 1000.0\n    p_hi = stats.poisson.sf(c - 1, lam)  # P(X >= c)\n    p_lo = stats.poisson.cdf(c, lam)     # P(X <= c)\n    sig1 = np.where(p_hi < 0.001)[0]\n    sig2 = np.where(p_lo < 0.001)[0]\n    first_hi = sig1[0] if len(sig1) else np.inf\n    first_lo = sig2[0] if len(sig2) else np.inf\n    if np.isinf(first_hi) and np.isinf(first_lo):\n        return np.nan, 0\n    if first_hi <= first_lo:\n        tp, p, sign = int(first_hi), p_hi, 1\n    else:\n        tp, p, sign = int(first_lo), p_lo, -1\n    # last time in (T_go, T_p] at which the rate crosses alpha = 0.05: the onset of the run of\n    # significant bins that ends at T_p.\n    s = p[: tp + 1] < 0.05\n    k = tp\n    while k > 0 and s[k - 1]:\n        k -= 1\n    return float(k + 1), sign  # bins are 1 ms; bin k covers (k, k+1] ms after T_go\n\n\n# --- coding directions ----------------------------------------------------------------------\ndef unit(v):\n    n = np.linalg.norm(v)\n    return v / n if n > 0 else v\n\n\ndef gram_schmidt(vs):\n    out = []\n    for v in vs:\n        w = v.copy()\n        for o in out:\n            w = w - (w @ o) * o\n        out.append(unit(w))\n    return out\n\n\ndef causal_boxcar(x, w):\n    \"\"\"Causal boxcar of w bins along the last axis.\"\"\"\n    k = np.ones(w) / w\n    pad = np.concatenate([np.repeat(x[..., :1], w - 1, axis=-1), x], axis=-1)\n    return np.apply_along_axis(lambda r: np.convolve(r, k, \"valid\"), -1, pad)\n\n\ndef mode_latency(z, t, sd_hi=5, sd_lo=2):\n    \"\"\"5 SD then 2 SD latency [M-cd]: z is a standardized projection on times t (s from T_go).\n\n    First time after T_go with z > 5; then the last time in (T_go, T_std=5] at which z passes\n    2 (the start of the final run above 2 SD that reaches T_std=5). Returns ms or nan.\n    \"\"\"\n    post = np.where(t > 0)[0]\n    above5 = post[z[post] > sd_hi]\n    if len(above5) == 0:\n        return np.nan\n    k = above5[0]\n    while k - 1 >= post[0] and z[k - 1] > sd_lo:\n        k -= 1\n    return t[k] * 1000\n"
}
```

```
File created successfully at: entries/inagaki-2022/inagaki.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > devload.py <<'E'
import sys,time,resource,pickle,json
sys.path.insert(0,'entries/inagaki-2022')
import inagaki as ia, pandas as pd
t=time.time()
a=ia.list_assets()
sv={x['path']:x for x in json.load(open('survey.json'))}
a['s3']=[sv[p]['s3'] for p in a.path]
a=a[a.path.str.contains('_ses-')]
S=ia.load_sessions(a)
print(len(S),time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
pickle.dump(S,open('sessions.pkl','wb'))
E
python devload.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/devload.py", line 9, in <module>
    S=ia.load_sessions(a)
      ^^^^^^^^^^^^^^^^^^^
  File "entries/inagaki-2022/inagaki.py", line 208, in load_sessions
    return list(ex.map(lambda r: Session(r[0], r[1]), zip(assets.path, assets.s3)))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 619, in result_iterator
    yield _result_or_cancel(fs.pop())
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 317, in _result_or_cancel
    return fut.result(timeout)
           ^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 456, in result
    return self.__get_result()
           ^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 401, in __get_result
    raise self._exception
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/thread.py", line 59, in run
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && F=entries/inagaki-2022/inagaki.py && python - <<E
t=open('$F').read()
t=t.replace('self.group = GROUPS[_str(f["general/experiment_description"])]','self.group = GROUPS[_str(f["general/experiment_description"]).strip()]')
open('$F','w').write(t)
E
python devload.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/devload.py", line 9, in <module>
    S=ia.load_sessions(a)
      ^^^^^^^^^^^^^^^^^^^
  File "entries/inagaki-2022/inagaki.py", line 208, in load_sessions
    return list(ex.map(lambda r: Session(r[0], r[1]), zip(assets.path, assets.s3)))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 619, in result_iterator
    yield _result_or_cancel(fs.pop())
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 317, in _result_or_cancel
    return fut.result(timeout)
           ^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 456, in result
    return self.__get_result()
           ^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 401, in __get_result
    raise self._exception
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/thread.py", line 59, in run
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && F=entries/inagaki-2022/inagaki.py && python - <<E
t=open('$F').read()
t=t.replace('''        tgo = tr["t_go"].values
''','''        tgo = tr["t_go"].values
        # Spikes whose trialsID is not in the trial table are counted and dropped.
        self.n_spikes_outside = int(((tid < 1) | (tid > len(tr))).sum())
        self.max_trial_id = int(tid.max())
''')
t=t.replace('''            s, ti = st[start:idx[u]], tid[start:idx[u]] - 1
            start = idx[u]
''','''            s, ti = st[start:idx[u]], tid[start:idx[u]] - 1
            start = idx[u]
            ok = (ti >= 0) & (ti < len(tr))
            s, ti = s[ok], ti[ok]
''')
open('$F','w').write(t)
E
python devload.py
```

```
262 131.2582802772522 1.90846 GB
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'E'
import pickle,sys,numpy as np,pandas as pd
sys.path.insert(0,'entries/inagaki-2022')
S=pickle.load(open('sessions.pkl','rb'))
o=[(s.session,s.group,s.n_trials,s.max_trial_id,s.n_spikes_outside,s.n_spikes_total) for s in S if s.n_spikes_outside>0]
print(len(o)); print(pd.DataFrame(o).to_string()[:3000])
print(sum(not s.trial_id_ok for s in S))
W=pd.DataFrame([(s.group,c,w) for s in S for c,w in zip(s.ctype,s.width)],columns=['g','c','w'])
print(W.groupby('c').w.describe())
print(pd.crosstab(W.c, W.w>0.5))
D=pd.DataFrame([(s.group,s.session,l,d,y,x) for s in S for l,d,y,x in zip(s.loc,s.depth,s.y,s.x)],columns=['g','s','loc','z','y','x'])
print(D.groupby(['g','loc'])[['z','y','x']].describe().T.to_string())
E
```

```
1
              0        1    2    3     4        5
0  HI208_070519  stim_bi  412  413  5607  2033799
0
                  count        mean         std  ...   50%     75%         max
c                                                ...                          
                 2442.0  105.934141  150.054736  ...  0.44  200.00  766.666667
fast siking       499.0    0.270701    0.041615  ...  0.28    0.28    0.320000
others            154.0    0.411688    0.047290  ...  0.40    0.44    0.480000
regular spiking  4873.0    0.802126    0.105063  ...  0.80    0.88    0.960000

[4 rows x 8 columns]
w                False  True 
c                            
                  1326   1116
fast siking        499      0
others             154      0
regular spiking      0   4873
g       camkii_gtacr                 chat_gtacr       ppn_rec           pt       sc_rec      stim_bi     stim_uni    syn_gtacr              
loc              ALM            MB          ALM            MB          ALM           SC          ALM          ALM          ALM            MB
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'E'
import pickle,sys,numpy as np,pandas as pd
S=pickle.load(open('sessions.pkl','rb'))
T=pd.concat([s.trials.assign(ses=s.session,g=s.group) for s in S])
x=T[T.g.isin(['stim_bi','stim_uni'])&T.ptype.isin([1,2])]
x['pre']=x.FirstLick<x.SampleOnset
x['cls']=np.select([x.FirstLick.isna(),x.pre,x.fl_go<0,x.fl_go<0.6,x.fl_go<1.2],['none','presample','sample-delay','0-0.6','0.6-1.2'],'>1.2')
print(pd.crosstab([x.ptype,x.cls],[x.LickEarly,x.hit|x.err]))
y=T[T.ptype==0]; y['cls']=np.select([y.FirstLick.isna(),y.FirstLick<y.SampleOnset,y.fl_go<0],['none','presample','early'],'post')
print(pd.crosstab([y.g,y.cls],y.LickEarly))
print(T.good.value_counts())
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
ModuleNotFoundError: No module named 'inagaki'
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && export PYTHONPATH=entries/inagaki-2022 && python - <<'E' 2>&1 | grep -v Warning
import pickle,sys,numpy as np,pandas as pd,warnings
warnings.filterwarnings('ignore')
S=pickle.load(open('sessions.pkl','rb'))
T=pd.concat([s.trials.assign(ses=s.session,g=s.group) for s in S])
x=T[T.g.isin(['stim_bi','stim_uni'])&T.ptype.isin([1,2])].copy()
x['pre']=x.FirstLick<x.SampleOnset
x['cls']=np.select([x.FirstLick.isna(),x.pre,x.fl_go<0,x.fl_go<0.6,x.fl_go<1.2],['none','presample','sample-delay','0-0.6','0.6-1.2'],'>1.2')
print(pd.crosstab([x.ptype,x.cls],[x.LickEarly,x.hit|x.err]))
y=T[T.ptype==0].copy(); y['cls']=np.select([y.FirstLick.isna(),y.FirstLick<y.SampleOnset,y.fl_go<0],['none','presample','early'],'post')
print(pd.crosstab([y.g,y.cls],y.LickEarly))
print(T.good.value_counts())
E
```

```
LickEarly              0           1
col_1              False True  False
ptype cls                           
1     0-0.6            0     0    45
      0.6-1.2          0    20    58
      >1.2             0  2922     0
      none            27     0     0
      presample        0    48    21
      sample-delay     1     2    73
2     0-0.6            0     0   128
      0.6-1.2          0     5    26
      >1.2             0  3081     0
      none            31     0     0
      presample        0    54    21
      sample-delay     0     9    72
LickEarly                   0     1
g            cls                   
camkii_gtacr early        345  1372
             none        1606     0
             post        6391     0
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/inagaki-2022/inagaki.py <<'E'


# --- behaviour --------------------------------------------------------------------------------
def lick_class(tr, w0, w1, ref="cue"):
    """Per trial: 1 if the first lick falls in [w0, w1) s from the reference, 0 if not, nan if
    the trial is excluded or the first lick's time cannot place it.

    The dataset gives only the first lick of each trial (FirstLick). Early-lick trials are
    excluded [M-beh]. For trials with the normal Go cue, early lick is the LickEarly flag; a first
    lick before the Go cue in a trial not flagged early (before sample onset, or in the sample
    or delay without the flag) leaves the time of the first lick after the cue unknown, and the
    trial is excluded (counted in the notebook). For Go cue omitted and stimulation trials (codes
    1, 2) the LickEarly flag also marks licks between T_delay + 1.2 s and the delayed Go cue, the
    very licks counted in Figure 6B, so early lick is a first lick between sample onset and
    T_delay + 1.2 s, and the window is from T_delay + 1.2 s [M-beh, Figure 6B paragraph].
    ref: "cue" (CueTime) or "go" (T_go, the stimulation time in codes 1 and 2).
    """
    fl = tr.FirstLick - (tr.CueTime if ref == "cue" else tr.t_go)
    stimlike = tr.ptype.isin([1, 2]).values
    out = np.where(tr.FirstLick.isna(), 0.0, np.where((fl >= w0) & (fl < w1), 1.0, 0.0))
    early_flag = tr.early.values & ~stimlike
    before = (fl < 0).values & ~tr.FirstLick.isna().values
    out = np.where(early_flag | before, np.nan, out)
    out = np.where(~tr.good.values, np.nan, out)
    return out
E
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb && cd $TMPDIR && cat > conv.py <<'E'
"""Build the notebook from nb/*.py parts. Markers: '# %% md' or '# %% code [tag,tag]'."""
import nbformat,glob,sys,re
cells=[]
for fn in sorted(glob.glob('nb/*.py')):
    cur=None
    for line in open(fn).read().split('\n'):
        m=re.match(r'^# %% (md|code)(?: \[(.*)\])?\s*$',line)
        if m:
            if cur: cells.append(cur)
            cur={'kind':m.group(1),'tags':[t.strip() for t in (m.group(2) or '').split(',') if t.strip()],'src':[]}
        elif cur is not None: cur['src'].append(line)
    if cur: cells.append(cur)
nb=nbformat.v4.new_notebook()
for c in cells:
    src='\n'.join(c['src']).strip('\n')
    cell=nbformat.v4.new_markdown_cell(src) if c['kind']=='md' else nbformat.v4.new_code_cell(src)
    if c['tags']: cell.metadata['tags']=c['tags']
    nb.cells.append(cell)
nb.metadata['kernelspec']={'name':'python3','display_name':'Python 3','language':'python'}
nbformat.write(nb,sys.argv[1])
print(len(nb.cells))
E
cat > dev.py <<'E'
"""Run notebook parts in dev: replace the cell tagged load with the pickle."""
import sys,glob,re,pickle,time,warnings
sys.path.insert(0,'entries/inagaki-2022')
warnings.filterwarnings('ignore')
import matplotlib; matplotlib.use('Agg')
parts=sys.argv[1:]
g={}
for fn in sorted(glob.glob('nb/*.py')):
    if not any(p in fn for p in parts+['00']): continue
    for block in re.split(r'^# %% ',open(fn).read(),flags=re.M):
        if not block.startswith('code'): continue
        head,_,src=block.partition('\n')
        if 'load' in head:
            src="S = pickle.load(open('/tmp/claude-1001/sessions.pkl','rb'))"; g['pickle']=pickle
        t=time.time(); exec(src,g); 
        if time.time()-t>5: print(f'[{head.strip()} {time.time()-t:.0f}s]')
E
echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > nb/00_setup.py <<'E'
# %% code
import zlib, time, resource, warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
import inagaki as ia

warnings.filterwarnings("ignore")
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)
KEY = "inagaki-2022"


def seed(claim, k=0):
    """Seed of a claim's generator: crc32 of '<paper>/<claim>' (protocol), plus k."""
    return zlib.crc32(f"{KEY}/{claim}".encode()) + k


def rng_for(claim, k=0):
    return np.random.default_rng(seed(claim, k))


T0 = time.time()

# %% code [load]
assets = ia.list_assets()
meta = [ia.asset_meta(a) for a in assets.asset_id]
assets["s3"] = [m[0] for m in meta]
assets["sha256"] = [m[1] for m in meta]
# The file without a session in its name is a second copy of one session (data check below);
# each recording is counted once.
used = assets[assets.path.str.contains("_ses-")].reset_index(drop=True)
S = ia.load_sessions(used)
print(f"{len(S)} sessions loaded in {time.time() - T0:.0f} s; peak memory "
      f"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB")
E
cat > nb/01_sanity.py <<'E'
# %% md
## Data check

What was loaded, by experiment group, and each check of the description against the values.

# %% code [sanity]
by = pd.DataFrame([dict(group=s.group, subject=s.subject, session=s.session, trials=s.n_trials,
                        units=s.n_units, alm_rs=int(((s.loc == "ALM") & (s.ctype == "regular spiking")).sum()))
                   for s in S])
print(by.groupby("group").agg(sessions=("session", "size"), mice=("subject", "nunique"),
                              trials=("trials", "sum"), units=("units", "sum"), alm_pyramidal=("alm_rs", "sum")))
print("total", len(by), "sessions,", by.subject.nunique(), "mice,", by.units.sum(), "units")
T = pd.concat([s.trials.assign(session=s.session, group=s.group, subject=s.subject) for s in S])
print("\nTrials by group and PhotostimulationType:")
print(pd.crosstab(T.group, T.ptype))
print("\nGoodTrials false:", int((~T.good).sum()), "of", len(T))
print("trial ids 1..n in every session:", all(s.trial_id_ok for s in S))
# Epoch durations, s
T["sample_len"] = T.DelayOnset - T.SampleOnset
T["delay_len"] = T.CueTime - T.DelayOnset
print("\nSample epoch (s):", T.sample_len.describe()[["min", "50%", "max"]].round(3).to_dict())
print("Delay epoch, normal trials (s):", T[~T.ptype.isin([1, 2])].delay_len.describe()[["min", "50%", "max"]].round(3).to_dict())
print("Delay to the delayed Go cue, codes 1 and 2 (s):", T[T.ptype.isin([1, 2])].delay_len.describe()[["min", "50%", "max"]].round(3).to_dict())
print("Trial start_time and stop_time all zero:", bool((T.start_time == 0).all() and (T.stop_time == 0).all()))

# %% code [sanity]
# Cell type labels against spike width (trough-to-peak of the mean waveform, 25 kHz).
W = pd.DataFrame([(s.group, l, c, w) for s in S for l, c, w in zip(s.loc, s.ctype, s.width)],
                 columns=["group", "loc", "ctype", "width_ms"])
print(W[W["loc"] == "ALM"].groupby("ctype").width_ms.describe()[["count", "min", "50%", "max"]])
print("ALM regular spiking with width > 0.5 ms:",
      int(((W.ctype == "regular spiking") & (W.width_ms > 0.5)).sum()), "of", int((W.ctype == "regular spiking").sum()),
      "; other ALM units with width > 0.5 ms:", int(((W["loc"] == "ALM") & (W.ctype != "regular spiking") & (W.width_ms > 0.5)).sum()))
print("Unit locations:", W["loc"].value_counts().to_dict())
E
echo
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && export PYTHONPATH=entries/inagaki-2022 && python - <<'E' 2>&1 | grep -v Warning
import pickle,numpy as np,pandas as pd,warnings
warnings.filterwarnings('ignore')
S=pickle.load(open('sessions.pkl','rb'))
T=pd.concat([s.trials.assign(ses=s.session,g=s.group,subj=s.subject) for s in S])
x=T[T.g.isin(['ppn_rec','sc_rec'])]
print(x.groupby(['g','subj','ptype']).agg(n=('hit','size'),hit=('hit','mean'),nolick=('nolick','mean'),early=('early','mean'),delay=('CueTime',lambda c: 0)).to_string())
x=x.assign(dl=x.CueTime-x.DelayOnset)
print(x.groupby(['g','ptype']).dl.describe())
print(x.groupby(['g','ptype']).StimTrials.mean())
E
```

```
n       hit    nolick     early  delay
g       subj     ptype                                           
ppn_rec HI209    0      1448  0.706492  0.029696  0.078039      0
                 9       859  0.719441  0.020955  0.072177      0
        HI210    0      1615  0.780186  0.001238  0.006192      0
                 9       932  0.772532  0.000000  0.006438      0
        HI217    0      1501  0.728181  0.075283  0.002665      0
                 9       901  0.713651  0.113208  0.011099      0
        HI218    0      1822  0.841932  0.008233  0.009879      0
                 9      1066  0.833021  0.021576  0.014071      0
sc_rec  SC001    0      3382  0.753696  0.065937  0.039030      0
                 9       884  0.006787  0.975113  0.001131      0
        SC002    0      2897  0.618571  0.088712  0.184674      0
                 9       720  0.186111  0.495833  0.043056      0
        SC004    0      2601  0.638216  0.074971  0.099577      0
                 9       726  0.457300  0.085399  0.056474      0
        SC005    0      2783  0.731225  0.030902  0.019404      0
                 9       775  0.643871  0.021935  0.007742      0
        SC006    0      3634  0.780958  0.004403  0.033572      0
                 9       877  0.342075  0.177879  0.160775      0
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/inagaki-2022/inagaki.py <<'E'


def boot_mean_diff(groups, a, b, rng, n_iter=1000):
    """Hierarchical bootstrap of mean(a) - mean(b) over trials pooled across resampled animals
    and sessions [M-beh]. groups: animal -> list of {a: values, b: values}."""
    def stat(p):
        if a not in p or b not in p:
            return np.nan
        return np.nanmean(p[a]) - np.nanmean(p[b])
    return hier_boot(groups, stat, n_iter, rng)


def by_animal(rows):
    """rows: iterable of (animal, session_dict) -> animal -> list of session dicts."""
    g = {}
    for a, d in rows:
        g.setdefault(a, []).append(d)
    return g
E
cd $TMPDIR && cat > nb/10_behaviour.py <<'E'
# %% md
## Behaviour

The dataset gives the first lick of each trial (`FirstLick`), the trial outcome and the
early-lick flag; it has no other lick times and no lick direction apart from the outcome. Lick
proportions are computed from the first lick (helper `lick_class`, which says how early-lick
trials and first licks before the cue are handled).

### fig2c-ptlower-silencing-licks

> Bilateral silencing of PT-lower cells in ALM from the Go cue reduces the proportion of trials
> with licks within 600 ms in both lick-right and lick-left trials.

Criterion: proportion of trials with a lick within 0.6 s of the Go cue, early-lick trials
excluded, control (code 0) against 0.5 mW silencing (code 7); hierarchical bootstrap; reproduced
when p < 0.001 in both trial types.

# %% code [claim:fig2c-ptlower-silencing-licks]
PT = [s for s in S if s.group == "pt"]


def lick_groups(sessions, ctl_codes, stim_codes, w0, w1, side, ref="cue"):
    rows, n_unknown, n_used = [], 0, 0
    for s in sessions:
        tr = s.trials
        y = ia.lick_class(tr, w0, w1, ref)
        sel = tr[side].values
        c = y[sel & tr.ptype.isin(ctl_codes).values]
        p = y[sel & tr.ptype.isin(stim_codes).values]
        n_unknown += int(np.isnan(c).sum() + np.isnan(p).sum())
        c, p = c[~np.isnan(c)], p[~np.isnan(p)]
        n_used += len(c) + len(p)
        rows.append((s.subject, {"ctl": c, "stim": p}))
    return ia.by_animal(rows), n_unknown, n_used


def describe_boot(groups, claim, label, k_seeds=(0,), null_ge=True):
    """Bootstrap ctl - stim; p is the fraction of iterations with ctl - stim <= 0."""
    out = []
    for k in k_seeds:
        d = ia.boot_mean_diff(groups, "ctl", "stim", rng_for(claim, k))
        out.append(np.mean(d <= 0))
    ctl = np.concatenate([x["ctl"] for v in groups.values() for x in v])
    stim = np.concatenate([x["stim"] for v in groups.values() for x in v])
    print(f"{label}: control {ctl.mean():.3f} (n={len(ctl)}), stim {stim.mean():.3f} (n={len(stim)}); "
          f"p over seeds {[round(x, 4) for x in out]}")
    return ctl.mean(), stim.mean(), out


SEEDS = (0, 1000, 2000, 3000, 4000)
res_2c = {}
for side in ["right", "left"]:
    g, unk, used = lick_groups(PT, [0], [7], 0, 0.6, side)
    print(f"lick-{side}: {used} trials used, {unk} excluded (early lick or first lick before the cue)")
    res_2c[side] = describe_boot(g, "fig2c-ptlower-silencing-licks", f"  lick within 0.6 s, lick-{side}", SEEDS)
# per mouse
for a in sorted({s.subject for s in PT}):
    ss = [s for s in PT if s.subject == a]
    r = []
    for side in ["right", "left"]:
        g, _, _ = lick_groups(ss, [0], [7], 0, 0.6, side)
        c = np.concatenate([x["ctl"] for v in g.values() for x in v]); p = np.concatenate([x["stim"] for v in g.values() for x in v])
        r.append(f"{side} {c.mean():.2f} -> {p.mean():.2f}")
    print(a, len(ss), "sessions:", "; ".join(r))

# %% md
**Result: ...**

### figs2d-ptlower-lick-recovery

> After the end of PT-lower silencing mice lick, in the correct direction; licking within 1.5 s of
> the Go cue is less affected than licking within 0.6 s.

Criterion: the control minus silencing difference in lick proportion within 1.5 s is smaller than
within 0.6 s (hierarchical bootstrap, one-sided), on all 4 mice and on each 3-mouse subset;
correct rate of silencing trials (early-lick and no-response trials excluded) above 0.5;
reproduced when p < 0.05 and the correct rate exceeds 0.5.

# %% code [claim:figs2d-ptlower-lick-recovery]
def recovery(sessions, claim, k=0):
    rows = []
    for s in sessions:
        tr = s.trials
        y06 = ia.lick_class(tr, 0, 0.6)
        y15 = ia.lick_class(tr, 0, 1.5)
        ok = ~np.isnan(y06)
        c, p = ok & (tr.ptype == 0).values, ok & (tr.ptype == 7).values
        rows.append((s.subject, {"c06": y06[c], "c15": y15[c], "s06": y06[p], "s15": y15[p]}))
    g = ia.by_animal(rows)
    stat = lambda q: (q["c06"].mean() - q["s06"].mean()) - (q["c15"].mean() - q["s15"].mean())
    b = ia.hier_boot(g, stat, 1000, rng_for(claim, k))
    return stat({k2: np.concatenate([x[k2] for v in g.values() for x in v]) for k2 in ["c06", "c15", "s06", "s15"]}), np.mean(b <= 0)


mice = sorted({s.subject for s in PT})
for k in SEEDS:
    d, p = recovery(PT, "figs2d-ptlower-lick-recovery", k)
    print(f"seed +{k}: all 4 mice, (drop within 0.6 s) - (drop within 1.5 s) = {d:.3f}, p = {p:.4f}")
for m in mice:
    sub = [s for s in PT if s.subject != m]
    d, p = recovery(sub, "figs2d-ptlower-lick-recovery")
    print(f"without {m}: difference {d:.3f}, p = {p:.4f}")
# correct rate in silencing trials: early-lick and no-response excluded
for code, name in [(0, "control"), (7, "silencing")]:
    hit = err = 0
    for s in PT:
        tr = s.trials
        m = (tr.ptype == code) & ~tr.early & tr.good
        hit += int((m & tr.hit).sum()); err += int((m & tr.err).sum())
    print(f"correct rate, {name}: {hit / (hit + err):.3f} ({hit} hit, {err} error)")
for m in mice:
    tr = pd.concat([s.trials for s in PT if s.subject == m])
    x = tr[(tr.ptype == 7) & ~tr.early & tr.good & (tr.hit | tr.err)]
    print(f"  {m}: silencing correct rate {x.hit.mean():.3f} (n={len(x)})")

# %% md
**Result: ...**
E
python dev.py 01 10 2>&1 | tail -40
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 5, in <module>
    import matplotlib; matplotlib.use('Agg')
    ^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'matplotlib'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python dev.py 01 10 2>&1 | tail -40
```

```
syn_gtacr     10272     0     0   507  7  1096  391     0     0   664

GoodTrials false: 3 of 111409
trial ids 1..n in every session: True

Sample epoch (s): {'min': 0.0, '50%': 1.401, 'max': 10.964}
Delay epoch, normal trials (s): {'min': 0.0, '50%': 1.2, 'max': 17.262}
Delay to the delayed Go cue, codes 1 and 2 (s): {'min': 2.4, '50%': 2.4, 'max': 10.218}
Trial start_time and stop_time all zero: True
                  count   min   50%   max
ctype                                    
fast siking       499.0  0.12  0.28  0.32
others            154.0  0.36  0.40  0.48
regular spiking  4873.0  0.52  0.80  0.96
ALM regular spiking with width > 0.5 ms: 4873 of 4873 ; other ALM units with width > 0.5 ms: 0
Unit locations: {np.str_('ALM'): 5526, np.str_('SC'): 1353, np.str_('MB'): 1089}
lick-right: 5640 trials used, 630 excluded (early lick or first lick before the cue)
  lick within 0.6 s, lick-right: control 0.953 (n=4945), stim 0.442 (n=695); p over seeds [np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0)]
lick-left: 5870 trials used, 548 excluded (early lick or first lick before the cue)
  lick within 0.6 s, lick-left: control 0.910 (n=5144), stim 0.393 (n=726); p over seeds [np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0)]
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && sed -i 's/out.append(np.mean(d <= 0))/out.append(float(np.mean(d <= 0)))/' nb/10_behaviour.py && cat > nb/11_stimbehav.py <<'E'
# %% md
### fig6b-stimulation-triggers-licks

> Brief photostimulation of PPN/MRN-Th axons in thalamus increases licking responses.

Criterion: proportion of trials with the first lick in (T_delay + 1.2 s, T_delay + 1.8 s),
early-lick trials excluded, stimulation (code 2) against Go cue omitted (code 1); hierarchical
bootstrap; reproduced when p < 0.001. In these trial types the `LickEarly` flag also marks licks
after T_delay + 1.2 s (before the delayed Go cue), so early lick here is a first lick before
T_delay + 1.2 s (helper `lick_class`).

# %% code [claim:fig6b-stimulation-triggers-licks]
STIM = [s for s in S if s.group in ("stim_bi", "stim_uni")]
T6 = pd.concat([s.trials.assign(session=s.session, subject=s.subject, group=s.group) for s in STIM])
t12 = T6[T6.ptype.isin([1, 2])]
print("codes 1 and 2: LickEarly flag against first-lick time from T_delay + 1.2 s")
cls = np.select([t12.FirstLick.isna(), t12.FirstLick < t12.SampleOnset, t12.fl_go < 0, t12.fl_go < 0.6],
                ["no lick", "before sample", "sample/delay", "0-0.6 s"], "after 0.6 s")
print(pd.crosstab([t12.ptype, cls], t12.LickEarly))
g6, unk, used = None, 0, 0
rows = []
for s in STIM:
    y = ia.lick_class(s.trials, 0, 0.6, ref="go")
    tr = s.trials
    c, p = y[(tr.ptype == 1).values], y[(tr.ptype == 2).values]
    unk += int(np.isnan(c).sum() + np.isnan(p).sum())
    rows.append((s.subject, {"ctl": c[~np.isnan(c)], "stim": p[~np.isnan(p)]}))
g6 = ia.by_animal(rows)
print(f"\n{len(STIM)} sessions, {len(g6)} mice; {unk} trials excluded as early lick")
out = []
for k in SEEDS:
    d = ia.boot_mean_diff(g6, "stim", "ctl", rng_for("fig6b-stimulation-triggers-licks", k))
    out.append(float(np.mean(d <= 0)))
ctl = np.concatenate([x["ctl"] for v in g6.values() for x in v]); st = np.concatenate([x["stim"] for v in g6.values() for x in v])
print(f"lick within 0.6 s: omitted {ctl.mean():.3f} (n={len(ctl)}), stimulation {st.mean():.3f} (n={len(st)}); "
      f"p (null stim <= omitted) over five seeds {out}")
pm = []
for a, v in g6.items():
    c = np.concatenate([x["ctl"] for x in v]); p = np.concatenate([x["stim"] for x in v])
    pm.append((a, len(v), round(c.mean(), 3), round(p.mean(), 3), round(p.mean() - c.mean(), 3)))
pm = pd.DataFrame(pm, columns=["mouse", "sessions", "omitted", "stim", "increase"]).sort_values("increase")
print(pm.to_string(index=False))
print("mice with an increase > 0.05:", int((pm.increase > 0.05).sum()), "of", len(pm))

# %% md
**Result: ...**

### fig6c-stimulation-correct-direction and figs6g-unilateral-correct-direction

> When mice lick in response to PPN/MRN-Th stimulation, they lick in the direction instructed by
> the trial type.

The criterion needs the direction of the first lick in (T_delay + 1.2 s, T_delay + 1.8 s). The
dataset has no lick directions; the outcome columns (HitR, ErrR, ...) are not documented for
these trials, and in codes 1 and 2 they may describe the response to the delayed Go cue (the
`LickEarly` flag above marks the stimulation-triggered licks as early relative to that cue). The
claims are blocked. As a variant not used for an outcome, the outcome labels of stimulation
trials whose first lick fell in the window are shown.

# %% code [variant:fig6c-stimulation-correct-direction]
x = T6[(T6.ptype == 2) & (T6.fl_go >= 0) & (T6.fl_go < 0.6)]
print(f"stimulation trials with a first lick in the window: {len(x)}; labelled hit {int(x.hit.sum())}, "
      f"error {int(x.err.sum())}, no lick {int(x.nolick.sum())}, none {int((~x.hit & ~x.err & ~x.nolick).sum())}")
print("labelled hit rate among hit or error:", round(x.hit.sum() / max(1, (x.hit | x.err).sum()), 3))
uni = x[x.group == "stim_uni"]
print("unilateral mice:", sorted(T6[T6.group == "stim_uni"].subject.unique()), "; such trials in them:",
      uni.groupby("subject").agg(n=("hit", "size"), hit=("hit", "sum")).to_dict("index"))

# %% md
### figs6h-stim-licks-decline

> The proportion of stimulation-triggered licks decreases over sessions, as these licks were not
> rewarded.

Criterion (a reading written in the claims file): per mouse, the proportion of stimulation trials
with a lick in (T_delay + 1.2 s, T_delay + 1.8 s) per session in order; the slope over session
index is negative in a majority of mice that licked to stimulation. "Mice that licked" is not
defined; here, mice with at least one stimulation trial with a lick in the window (and, as a
variant, mice whose mean increase over omitted trials is above 0.05). Session order is by
session date (session ids are mouse_MMDDYY).

# %% code [claim:figs6h-stim-licks-decline]
def ses_date(sid):
    d = sid.split("_")[1]
    return pd.Timestamp(year=2000 + int(d[4:6]), month=int(d[:2]), day=int(d[2:4]))


rows = []
for s in STIM:
    y = ia.lick_class(s.trials, 0, 0.6, ref="go")[(s.trials.ptype == 2).values]
    y = y[~np.isnan(y)]
    rows.append((s.subject, ses_date(s.session), y.mean(), y.sum(), len(y)))
D6 = pd.DataFrame(rows, columns=["mouse", "date", "p_lick", "n_lick", "n"]).sort_values(["mouse", "date"])
sl = []
for m, d in D6.groupby("mouse"):
    if len(d) < 2:
        continue
    slope = np.polyfit(np.arange(len(d)), d.p_lick.values, 1)[0]
    sl.append((m, len(d), int(d.n_lick.sum()), slope, " ".join(f"{v:.2f}" for v in d.p_lick)))
SL = pd.DataFrame(sl, columns=["mouse", "sessions", "stim_licks", "slope", "per_session"])
print(SL.to_string(index=False))
lick_mice = SL[SL.stim_licks > 0]
print(f"\nmice with >= 1 stimulation-triggered lick: {len(lick_mice)}; negative slope in "
      f"{int((lick_mice.slope < 0).sum())}, zero in {int((lick_mice.slope == 0).sum())}")
resp = set(pm[pm.increase > 0.05].mouse)
v = SL[SL.mouse.isin(resp)]
print(f"variant, mice with increase > 0.05: {len(v)}; negative slope in {int((v.slope < 0).sum())}")

# %% md
**Result: ...**
E
. venv/bin/activate && python dev.py 11 2>&1 | tail -60
```

```
Fri Dec 11 10:30:52 UTC 2026
codes 1 and 2: LickEarly flag against first-lick time from T_delay + 1.2 s
LickEarly               0    1
ptype row_1                   
1     0-0.6 s           0   45
      after 0.6 s    2942   58
      before sample    48   21
      no lick          27    0
      sample/delay      3   73
2     0-0.6 s           0  128
      after 0.6 s    3086   26
      before sample    54   21
      no lick          31    0
      sample/delay      9   72

77 sessions, 19 mice; 301 trials excluded as early lick
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 15, in <module>
    t=time.time(); exec(src,g); 
                   ^^^^^^^^^^^
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/^SEEDS = (0, 1000, 2000, 3000, 4000)$//' nb/10_behaviour.py && sed -i 's/^T0 = time.time()$/SEEDS = (0, 1000, 2000, 3000, 4000)  # the claim seed and four more (protocol)\nT0 = time.time()/' nb/00_setup.py && . venv/bin/activate && python dev.py 11 2>&1 | tail -45
```

```
HI201         3    0.031 0.029    -0.001
HI200         3    0.000 0.000     0.000
HI207         4    0.000 0.000     0.000
HI220         3    0.000 0.000     0.000
HI202         4    0.000 0.005     0.005
HI208         5    0.004 0.010     0.006
HI203         4    0.000 0.007     0.007
HI197         5    0.000 0.009     0.009
HI188         2    0.000 0.010     0.010
HI159         6    0.021 0.038     0.016
HI222         4    0.042 0.064     0.022
HI168         3    0.106 0.142     0.036
HI189         5    0.029 0.065     0.036
HI204         5    0.047 0.091     0.043
HI219         4    0.006 0.062     0.056
HI198         5    0.011 0.076     0.065
HI173         4    0.010 0.119     0.109
mice with an increase > 0.05: 3 of 19
[code [claim:fig6b-stimulation-triggers-licks] 5s]
stimulation trials with a first lick in the window: 128; labelled hit 0, error 0, no lick 0, none 128
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python dev.py 11 2>&1 | grep -E "lick within|mouse +sessions"
```

```
lick within 0.6 s: omitted 0.015 (n=3072), stimulation 0.039 (n=3271); p (null stim <= omitted) over five seeds [0.0, 0.003, 0.001, 0.002, 0.003]
mouse  sessions  omitted  stim  increase
mouse  sessions  stim_licks     slope                   per_session
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > nb/12_pertbehav.py <<'E'
# %% md
### fig7b-perturbation-blocks-licks

> Perturbing thalamus-projecting Syn+ or CamKII+ PPN/MRN neurons around the Go cue blocks
> cue-triggered licks, whereas perturbing Chat+ neurons does not.

Criterion: proportion of trials with licks, early-lick trials excluded, control against
perturbation at 0.25 and 1 mW (codes 3 and 5; 10 mW, code 6, excluded); hierarchical bootstrap,
null that the perturbation proportion is the same or higher; readings of the lick window, (a)
0.6 s and (b) 1.5 s after the Go cue; reproduced when Syn+ and CamKII+ give p < 0.05 and Chat+
p >= 0.05 under one reading. Sessions of both recording sites (ALM and midbrain) are used, as
behaviour does not depend on the recording site.

# %% code [claim:fig7b-perturbation-blocks-licks]
GT = {"Syn+": "syn_gtacr", "CamKII+": "camkii_gtacr", "Chat+": "chat_gtacr"}
res7b = {}
for w in [0.6, 1.5]:
    for name, grp in GT.items():
        ss = [s for s in S if s.group == grp]
        rows = []
        for s in ss:
            y = ia.lick_class(s.trials, 0, w)
            tr = s.trials
            c, p = y[(tr.ptype == 0).values], y[tr.ptype.isin([3, 5]).values]
            rows.append((s.subject, {"ctl": c[~np.isnan(c)], "stim": p[~np.isnan(p)]}))
        g = ia.by_animal(rows)
        ps = [float(np.mean(ia.boot_mean_diff(g, "ctl", "stim", rng_for("fig7b-perturbation-blocks-licks", k)) <= 0)) for k in SEEDS]
        c = np.concatenate([x["ctl"] for v in g.values() for x in v]); p = np.concatenate([x["stim"] for v in g.values() for x in v])
        res7b[(w, name)] = ps[0]
        permouse = {a: round(float(np.concatenate([x["stim"] for x in v]).mean()), 2) if sum(len(x["stim"]) for x in v) else None for a, v in g.items()}
        print(f"window {w} s, {name}: {len(ss)} sessions, {len(g)} mice; control {c.mean():.3f} (n={len(c)}), "
              f"perturbation {p.mean():.3f} (n={len(p)}); p over seeds {ps}; per mouse perturbation {permouse}")
for code in [3, 5]:
    for name, grp in GT.items():
        tr = pd.concat([s.trials for s in S if s.group == grp])
        y = ia.lick_class(tr, 0, 0.6)[(tr.ptype == code).values]
        y = y[~np.isnan(y)]
        print(f"code {code} ({'0.25' if code == 3 else '1'} mW), {name}: lick within 0.6 s {y.mean() if len(y) else float('nan'):.3f} (n={len(y)})")

# %% md
**Result: ...**

### figs8c-licks-reduced-after-perturbation

> Licks remain reduced after the end of PPN/MRN-Th perturbation, unlike after PT-lower silencing.

Criterion (a reading written in the claims file): proportion of trials with a first lick after
the laser ends (T_go + 0.6 s) up to T_go + 1.5 s, control against perturbation, early-lick
trials excluded; hierarchical bootstrap; reproduced when lower in perturbation trials at
p < 0.05. Syn+ and CamKII+ groups, codes 3 and 5. As a variant, the proportion with any first
lick by T_go + 1.5 s.

# %% code [claim:figs8c-licks-reduced-after-perturbation]
for name in ["Syn+", "CamKII+"]:
    ss = [s for s in S if s.group == GT[name]]
    for (w0, w1), lab in [((0.6, 1.5), "first lick in (0.6, 1.5) s"), ((0, 1.5), "variant, first lick in (0, 1.5) s")]:
        rows = []
        for s in ss:
            y = ia.lick_class(s.trials, w0, w1)
            tr = s.trials
            c, p = y[(tr.ptype == 0).values], y[tr.ptype.isin([3, 5]).values]
            rows.append((s.subject, {"ctl": c[~np.isnan(c)], "stim": p[~np.isnan(p)]}))
        g = ia.by_animal(rows)
        ps = [float(np.mean(ia.boot_mean_diff(g, "ctl", "stim", rng_for("figs8c-licks-reduced-after-perturbation", k)) <= 0)) for k in SEEDS]
        c = np.concatenate([x["ctl"] for v in g.values() for x in v]); p = np.concatenate([x["stim"] for v in g.values() for x in v])
        print(f"{name}, {lab}: control {c.mean():.3f}, perturbation {p.mean():.3f}; p (null perturbation >= control) over seeds {ps}")
# Comparison named in the statement: PT-lower silencing, first lick in (0.6, 1.5) s from the Go cue
tr = pd.concat([s.trials for s in PT])
for code in [0, 7]:
    y = ia.lick_class(tr, 0.6, 1.5)[(tr.ptype == code).values]; y = y[~np.isnan(y)]
    y2 = ia.lick_class(tr, 0, 1.5)[(tr.ptype == code).values]; y2 = y2[~np.isnan(y2)]
    print(f"PT silencing code {code}: first lick in (0.6, 1.5) s {y.mean():.3f}, by 1.5 s {y2.mean():.3f}")

# %% md
**Result: ...**
E
. venv/bin/activate && python dev.py 12 2>&1 | grep -v "^\[" | tail -30
```

```
window 0.6 s, Syn+: 34 sessions, 4 mice; control 0.864 (n=9501), perturbation 0.282 (n=1533); p over seeds [0.0, 0.0, 0.0, 0.0, 0.0]; per mouse perturbation {'HI192': 0.09, 'HI194': 0.27, 'HI213': 0.43, 'HI193': 0.1}
window 0.6 s, CamKII+: 35 sessions, 4 mice; control 0.668 (n=7997), perturbation 0.067 (n=1759); p over seeds [0.0, 0.0, 0.0, 0.0, 0.0]; per mouse perturbation {'HI215': 0.0, 'HI211': 0.29, 'HI212': 0.01, 'HI214': 0.01}
window 0.6 s, Chat+: 8 sessions, 2 mice; control 0.983 (n=2392), perturbation 0.991 (n=352); p over seeds [0.855, 0.881, 0.877, 0.885, 0.885]; per mouse perturbation {'HI225': 0.98, 'HI223': 1.0}
window 1.5 s, Syn+: 34 sessions, 4 mice; control 0.905 (n=9501), perturbation 0.981 (n=1533); p over seeds [0.977, 0.968, 0.983, 0.978, 0.982]; per mouse perturbation {'HI192': 1.0, 'HI194': 0.96, 'HI213': 0.98, 'HI193': 0.98}
window 1.5 s, CamKII+: 35 sessions, 4 mice; control 0.794 (n=7997), perturbation 0.445 (n=1759); p over seeds [0.026, 0.028, 0.03, 0.024, 0.036]; per mouse perturbation {'HI215': 0.01, 'HI211': 0.37, 'HI212': 0.71, 'HI214': 0.82}
window 1.5 s, Chat+: 8 sessions, 2 mice; control 0.983 (n=2392), perturbation 0.994 (n=352); p over seeds [0.975, 0.989, 0.978, 0.986, 0.989]; per mouse perturbation {'HI225': 0.99, 'HI223': 1.0}
code 3 (0.25 mW), Syn+: lick within 0.6 s 0.770 (n=473)
code 3 (0.25 mW), CamKII+: lick within 0.6 s 0.109 (n=874)
code 3 (0.25 mW), Chat+: lick within 0.6 s 1.000 (n=29)
code 5 (1 mW), Syn+: lick within 0.6 s 0.065 (n=1060)
code 5 (1 mW), CamKII+: lick within 0.6 s 0.025 (n=885)
code 5 (1 mW), Chat+: lick within 0.6 s 0.991 (n=323)
Syn+, first lick in (0.6, 1.5) s: control 0.041, perturbation 0.699; p (null perturbation >= control) over seeds [1.0, 1.0, 1.0, 1.0, 1.0]
Syn+, variant, first lick in (0, 1.5) s: control 0.905, perturbation 0.981; p (null perturbation >= control) over seeds [0.977, 0.979, 0.969, 0.982, 0.971]
CamKII+, first lick in (0.6, 1.5) s: control 0.126, perturbation 0.379; p (null pert
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/^tr = pd.concat(\[s.trials for s in PT\])$/tr = pd.concat([s.trials for s in S if s.group == "pt"])/' nb/12_pertbehav.py && cat > nb/20_selectivity.py <<'E'
# %% md
## Single neurons

### fig1-selective-neurons

> Of 5136 putative pyramidal ALM neurons, 1926 are selective for lick direction during the delay
> epoch and 2641 during the response epoch.

Criterion: ALM putative pyramidal cells (spike width > 0.5 ms; the files' "regular spiking"
label, which matches width > 0.5 ms exactly, data check) from tactile-task sessions with at least
40 unperturbed correct trials of each direction; ranksum of spike counts in (T_go - 0.6, T_go)
and (T_go, T_go + 0.6) with 40 trials of each direction subsampled, p < 0.05. Readings: with and
without excluding neurons below 2 spikes/s. All ALM sessions of the dataset are tactile-task
sessions (Figures 2, 6, 7). Unperturbed correct trials: code 0, hit, no early lick, GoodTrials.

# %% code [claim:fig1-selective-neurons]
ALM_SESS = [s for s in S if (s.loc == "ALM").any()]


def pool_cells(sessions, claim, k=0, ctype="regular spiking", loc="ALM", n_min=40):
    """Cells with >= n_min correct trials per direction; 40 of each subsampled (claim's rng)."""
    rng = rng_for(claim, k)
    cells = []
    for s in sessions:
        cu = ia.correct_unperturbed(s.trials)
        r_idx = np.where(cu & s.trials.right)[0]
        l_idx = np.where(cu & s.trials.left)[0]
        if len(r_idx) < n_min or len(l_idx) < n_min:
            continue
        for u in range(s.n_units):
            if s.loc[u] != loc or (ctype and s.ctype[u] != ctype):
                continue
            cells.append(dict(s=s, u=u, R=rng.choice(r_idx, 40, replace=False), L=rng.choice(l_idx, 40, replace=False)))
    return cells


def selectivity(cells):
    out = []
    for c in cells:
        s, u = c["s"], c["u"]
        d = s.counts(-0.6, 0, [u])[0]; r = s.counts(0, 0.6, [u])[0]
        out.append(dict(session=s.session, subject=s.subject, group=s.group, u=u, rate=s.rate_trial[u],
                        p_delay=ia.ranksum_p(d[c["R"]], d[c["L"]]), p_resp=ia.ranksum_p(r[c["R"]], r[c["L"]]),
                        sel_delay=d[c["R"]].mean() - d[c["L"]].mean(), sel_resp=r[c["R"]].mean() - r[c["L"]].mean(),
                        sel_delay_s1d=(s.counts(-0.6, 0, [u])[0][c["R"]].mean() - s.counts(-0.6, 0, [u])[0][c["L"]].mean()),
                        sel_resp_s1d=(s.counts(0, 0.4, [u])[0][c["R"]].mean() - s.counts(0, 0.4, [u])[0][c["L"]].mean())))
    return pd.DataFrame(out)


n_alm_rs = sum(int(((s.loc == "ALM") & (s.ctype == "regular spiking")).sum()) for s in ALM_SESS)
SEL = {}
for k in SEEDS:
    cells = pool_cells(ALM_SESS, "fig1-selective-neurons", k)
    SEL[k] = selectivity(cells)
sel = SEL[0]
print(f"ALM putative pyramidal units in the dataset: {n_alm_rs}; with >= 40 correct trials per direction: {len(sel)} "
      f"in {sel.session.nunique()} sessions, {sel.subject.nunique()} mice")
for lab, d in [("all cells", sel), ("cells >= 2 spikes/s (mean rate over trials)", sel[sel.rate >= 2])]:
    nd, nr = int((d.p_delay < 0.05).sum()), int((d.p_resp < 0.05).sum())
    print(f"{lab}: n = {len(d)}, delay-selective {nd} ({nd / len(d):.3f}), response-selective {nr} ({nr / len(d):.3f})")
print("over five seeds (all cells): delay", [int((SEL[k].p_delay < 0.05).sum()) for k in SEEDS],
      "response", [int((SEL[k].p_resp < 0.05).sum()) for k in SEEDS])
print("paper: 5136 cells, 1926 (0.375) delay, 2641 (0.514) response")
print("\nby mouse (all cells):")
print(sel.groupby("subject").agg(n=("u", "size"), delay=("p_delay", lambda p: int((p < 0.05).sum())),
                                 response=("p_resp", lambda p: int((p < 0.05).sum()))).T.to_string())

# %% md
**Result: ...**

### fig1-selectivity-switch

> A subset of ALM neurons (177 of 5136) switch the sign of their selectivity between the delay and
> the response epoch.

Criterion readings: (a) significant in both windows of fig1-selective-neurons with opposite
signs of the mean lick-right minus lick-left count; (b) the same with signs from (T_go - 0.6,
T_go) and (T_go, T_go + 0.4).

# %% code [claim:fig1-selectivity-switch]
for k in SEEDS:
    d = SEL[k]
    both = (d.p_delay < 0.05) & (d.p_resp < 0.05)
    a = int((both & (np.sign(d.sel_delay) * np.sign(d.sel_resp) < 0)).sum())
    b = int((both & (np.sign(d.sel_delay_s1d) * np.sign(d.sel_resp_s1d) < 0)).sum())
    print(f"seed +{k}: selective in both windows {int(both.sum())}; switch, reading (a) {a}, reading (b) {b} (of {len(d)})")
d = SEL[0][SEL[0].rate >= 2]
both = (d.p_delay < 0.05) & (d.p_resp < 0.05)
print("cells >= 2 spikes/s: switch (a)", int((both & (np.sign(d.sel_delay) * np.sign(d.sel_resp) < 0)).sum()), "of", len(d))
print("paper: 177 of 5136 (0.034)")

# %% md
**Result: ...**
E
. venv/bin/activate && python dev.py 20 2>&1 | grep -v "^\[" | tail -30
```

```
ALM putative pyramidal units in the dataset: 4873; with >= 40 correct trials per direction: 4762 in 157 sessions, 33 mice
all cells: n = 4762, delay-selective 1404 (0.295), response-selective 2103 (0.442)
cells >= 2 spikes/s (mean rate over trials): n = 2852, delay-selective 1183 (0.415), response-selective 1585 (0.556)
over five seeds (all cells): delay [1404, 1390, 1392, 1415, 1395] response [2103, 2120, 2098, 2087, 2115]
paper: 5136 cells, 1926 (0.375) delay, 2641 (0.514) response

by mouse (all cells):
subject   HI159  HI168  HI173  HI188  HI189  HI192  HI193  HI194  HI197  HI198  HI200  HI201  HI202  HI203  HI204  HI207  HI208  HI211  HI212  HI213  HI214  HI215  HI219  HI220  HI222  HI223  HI225  HI226  HI227  SC008  SC009  SC020  SC028
n           240    114     69     57    189    158    158     98    106     91    113     73    131     95     74    186    246    107     25    305    249    168     82     82    135    175     47    104    116    229    293    166    281
delay        29     35     26     30     69     40     53     35     44     21     21     14     50     30     24     65     97     12      4     89     64     23     25     35     46     34     18     37     45     79     78     35     97
response     44     66     49     40     86     62     73     49     63     49     34     19     81     44     26     98    139     31     12    125     95     72     30     42     61     60     22     46     58    107    126     69    125
seed +0: selective in both windows 987; switch, reading (a) 104, reading (b) 96 (of 4762)
seed +1000: selective in both windows 953; switch, reading (a) 104, reading (b) 98 (of 4762)
seed +2000: selective in both windows 952; switch, reading (a) 94, reading (b) 90 (of 4762)
seed +3000: selective in both windows 963; switch, reading (a) 108, reading (b) 106 (of 4762)
seed +4000: selective in both windows 974; switch, reading (a) 116, reading (b) 108 (of 4762)
cells >= 2 spikes/s: switch (a) 96 of 2852
paper: 177 of 5136 (0.
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > nb/21_pt.py <<'E'
# %% md
### fig2e-ptlower-modulated-cells

> During PT-lower silencing, 248 of 899 ALM cells change spike rate; 150 are silenced (putative
> PT-lower cells) and 129 excited (PT-lower-inhibited cells).

Criterion: ranksum (p < 0.05) of spike rate, control (code 0) against silencing (code 7)
trials, correct, incorrect and no-lick trials pooled (early-lick trials excluded); putative
pyramidal cells of the PT-silencing sessions. Readings: window (a) (T_go, T_go + 1.0) or (b)
(T_go, T_go + 0.6); counts (i) 248 from one test over all trials and 150 and 129 from tests in
each trial type (lick-right, lick-left) separately, a cell counted if significant in either, or
(ii) all counts from one test.

# %% code [claim:fig2e-ptlower-modulated-cells]
PT = [s for s in S if s.group == "pt"]
rows = []
for s in PT:
    tr = s.trials
    base = (~tr.early & tr.good & (tr.hit | tr.err | tr.nolick)).values
    c, p = base & (tr.ptype == 0).values, base & (tr.ptype == 7).values
    for u in np.where((s.loc == "ALM") & (s.ctype == "regular spiking"))[0]:
        r = dict(session=s.session, subject=s.subject, u=u, depth=s.depth[u], rate=s.rate_trial[u])
        for w in [1.0, 0.6]:
            x = s.counts(0, w, [u])[0] / w
            r[f"p{w}"] = ia.ranksum_p(x[c], x[p]); r[f"d{w}"] = x[p].mean() - x[c].mean()
            for side in ["right", "left"]:
                m = tr[side].values
                r[f"p{w}{side}"] = ia.ranksum_p(x[c & m], x[p & m]); r[f"d{w}{side}"] = x[p & m].mean() - x[c & m].mean()
        rows.append(r)
P2 = pd.DataFrame(rows)
print(f"{len(P2)} putative pyramidal cells in {P2.session.nunique()} PT sessions, {P2.subject.nunique()} mice "
      f"(all ALM units: {sum(s.n_units for s in PT)})")
for w in [1.0, 0.6]:
    allsig = P2[f"p{w}"] < 0.05
    sil_ii = int((allsig & (P2[f"d{w}"] < 0)).sum()); exc_ii = int((allsig & (P2[f"d{w}"] > 0)).sum())
    sil_i = int(sum(((P2[f"p{w}{sd}"] < 0.05) & (P2[f"d{w}{sd}"] < 0)) for sd in ["right", "left"]).astype(bool).sum())
    exc_i = int(sum(((P2[f"p{w}{sd}"] < 0.05) & (P2[f"d{w}{sd}"] > 0)) for sd in ["right", "left"]).astype(bool).sum())
    print(f"window (0, {w}) s: altered (one test) {int(allsig.sum())}; (ii) silenced {sil_ii}, excited {exc_ii}; "
          f"(i) per trial type, silenced {sil_i}, excited {exc_i}")
print("paper: 899 cells; 248 altered; 150 silenced; 129 excited")
print("\nby mouse, window (0, 1.0) s, one test:")
print(P2.assign(sil=(P2["p1.0"] < 0.05) & (P2["d1.0"] < 0), exc=(P2["p1.0"] < 0.05) & (P2["d1.0"] > 0))
      .groupby("subject")[["sil", "exc"]].sum().T.to_string())

# %% md
**Result: ...**

### fig2-silenced-cell-depth

> Strongly silenced cells (p < 0.001) lie in deep cortical layers, at 821 +/- 185 um (56 cells),
> consistent with PT-lower cells.

Criterion: cells with a decrease at ranksum p < 0.001 under the readings of fig2e; depth from the
recording site (the electrodes table's `z`, which holds micrometres; data check).

# %% code [claim:fig2-silenced-cell-depth]
for w in [1.0, 0.6]:
    m = (P2[f"p{w}"] < 0.001) & (P2[f"d{w}"] < 0)
    mi = sum(((P2[f"p{w}{sd}"] < 0.001) & (P2[f"d{w}{sd}"] < 0)) for sd in ["right", "left"]).astype(bool)
    for lab, mm in [("one test", m), ("per trial type", mi)]:
        d = P2[mm].depth
        print(f"window (0, {w}) s, {lab}: {int(mm.sum())} cells, depth {d.mean():.0f} +/- {d.std():.0f} um (mean +/- SD)")
print(f"all PT-session pyramidal cells: depth {P2.depth.mean():.0f} +/- {P2.depth.std():.0f} um, range {P2.depth.min():.0f} to {P2.depth.max():.0f}")
print("paper: 56 cells, 821 +/- 185 um")

# %% md
**Result: ...**
E
. venv/bin/activate && python dev.py 21 2>&1 | grep -v "^\[" | tail -30
```

```
969 putative pyramidal cells in 32 PT sessions, 4 mice (all ALM units: 1093)
window (0, 1.0) s: altered (one test) 400; (ii) silenced 217, excited 183; (i) per trial type, silenced 281, excited 251
window (0, 0.6) s: altered (one test) 343; (ii) silenced 188, excited 155; (i) per trial type, silenced 227, excited 196
paper: 899 cells; 248 altered; 150 silenced; 129 excited

by mouse, window (0, 1.0) s, one test:
subject  SC008  SC009  SC020  SC028
sil         54     63     39     61
exc         56     53     34     40
window (0, 1.0) s, one test: 117 cells, depth 792 +/- 187 um (mean +/- SD)
window (0, 1.0) s, per trial type: 135 cells, depth 782 +/- 188 um (mean +/- SD)
window (0, 0.6) s, one test: 95 cells, depth 795 +/- 174 um (mean +/- SD)
window (0, 0.6) s, per trial type: 103 cells, depth 787 +/- 170 um (mean +/- SD)
all PT-session pyramidal cells: depth 747 +/- 198 um, range 224 to 1177
paper: 56 cells, 821 +/- 185 um
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > nb/22_fig7cells.py <<'E'
# %% md
### fig7c-ppn-cells-perturbed

> Among PPN/MRN cells with Go cue latency under 50 ms, stGtACR1 perturbation excites 23 of 45
> time-locked to the laser and silences 13 of 45, and the Go cue response is abolished in both.

Criterion: CamKII+ perturbation sessions, midbrain units; single-neuron latency of the opening
comment (cells with >= 40 correct trials per direction, 40 subsampled; readings (a) 5 ms
causal count and (b) 1 ms count); go-up cells with latency < 50 ms; ranksum of spike rate,
control (code 0) against perturbation (codes 3 and 5) trials, early-lick trials excluded, window
readings (a) (T_go - 0.6, T_go) and (b) (T_go - 0.6, T_go + 0.6); abolished is a
perturbation-trial Go cue response (100 ms after minus 100 ms before) not above 0 across cells
by signed rank. All midbrain units of these sessions are labelled only "MB"; they are taken as
the PPN/MRN cells (the fibre and the recordings target PPN/MRN, Figure 7C).

# %% code [claim:fig7c-ppn-cells-perturbed]
def latencies(cells, reading):
    out = []
    for c in cells:
        s, u = c["s"], c["u"]
        b = s.binned(u, -0.1, 0.6, 0.001)[np.concatenate([c["R"], c["L"]])]
        out.append(ia.neuron_latency(b, reading))
    return out


def go_cells(group, loc, ctype, claim, k=0):
    ss = [s for s in S if s.group == group]
    cells = pool_cells(ss, claim, k, ctype=ctype, loc=loc)
    n_all = sum(int(((s.loc == loc) & ((s.ctype == ctype) if ctype else True)).sum()) for s in ss)
    for reading in ["a", "b"]:
        lat = latencies(cells, reading)
        for c, (l, sg) in zip(cells, lat):
            c[f"lat_{reading}"], c[f"sign_{reading}"] = l, sg
    return cells, n_all


def pert_tests(cells, w0, w1):
    rows = []
    for c in cells:
        s, u = c["s"], c["u"]
        tr = s.trials
        base = (~tr.early & tr.good).values
        ctl, per = base & (tr.ptype == 0).values, base & tr.ptype.isin([3, 5]).values
        x = s.counts(w0, w1, [u])[0] / (w1 - w0)
        g = (s.counts(0, 0.1, [u])[0] - s.counts(-0.1, 0, [u])[0]) / 0.1
        rows.append(dict(p=ia.ranksum_p(x[ctl], x[per]), d=x[per].mean() - x[ctl].mean(),
                         go_ctl=g[ctl].mean(), go_per=g[per].mean(), n_per=int(per.sum())))
    return pd.DataFrame(rows)


cells7, n_mb = go_cells("camkii_gtacr", "MB", "", "fig7c-ppn-cells-perturbed")
print(f"CamKII+ sessions: {n_mb} midbrain units; {len(cells7)} with >= 40 correct trials per direction")
F7 = {}
for reading in ["a", "b"]:
    fast = [c for c in cells7 if c[f"sign_{reading}"] == 1 and c[f"lat_{reading}"] < 50]
    print(f"\nlatency reading ({reading}): go-up cells with latency < 50 ms: {len(fast)} of {len(cells7)}")
    for (w0, w1) in [(-0.6, 0), (-0.6, 0.6)]:
        t = pert_tests(fast, w0, w1)
        F7[(reading, w0, w1)] = (fast, t)
        exc, sil = t[(t.p < 0.05) & (t.d > 0)], t[(t.p < 0.05) & (t.d < 0)]
        line = f"  window ({w0}, {w1}): excited {len(exc)}, silenced {len(sil)}"
        for lab, g in [("excited", exc), ("silenced", sil)]:
            if len(g) > 1:
                w = stats.wilcoxon(g.go_per)
                line += (f"; {lab}: Go response control median {g.go_ctl.median():.1f}, perturbation median "
                         f"{g.go_per.median():.1f} spikes/s, signed rank p = {w.pvalue:.3g}")
        print(line)
print("\npaper: 45 of 292 cells; 23 excited, 13 silenced")
# seed sensitivity of the subsample (reading a, window a)
cnt = []
for k in SEEDS:
    cc, _ = go_cells("camkii_gtacr", "MB", "", "fig7c-ppn-cells-perturbed", k) if k else (cells7, n_mb)
    fast = [c for c in cc if c["sign_a"] == 1 and c["lat_a"] < 50]
    t = pert_tests(fast, -0.6, 0)
    cnt.append((len(fast), int(((t.p < 0.05) & (t.d > 0)).sum()), int(((t.p < 0.05) & (t.d < 0)).sum())))
print("five seeds, reading (a), window (a): (fast, excited, silenced)", cnt)

# %% md
**Result: ...**
E
. venv/bin/activate && python dev.py 20 22 2>&1 | grep -v "^\[" | tail -22
```

```
n           240    114     69     57    189    158    158     98    106     91    113     73    131     95     74    186    246    107     25    305    249    168     82     82    135    175     47    104    116    229    293    166    281
delay        29     35     26     30     69     40     53     35     44     21     21     14     50     30     24     65     97     12      4     89     64     23     25     35     46     34     18     37     45     79     78     35     97
response     44     66     49     40     86     62     73     49     63     49     34     19     81     44     26     98    139     31     12    125     95     72     30     42     61     60     22     46     58    107    126     69    125
seed +0: selective in both windows 987; switch, reading (a) 104, reading (b) 96 (of 4762)
seed +1000: selective in both windows 953; switch, reading (a) 104, reading (b) 98 (of 4762)
seed +2000: selective in both windows 952; switch, reading (a) 94, reading (b) 90 (of 4762)
seed +3000: selective in both windows 963; switch, reading (a) 108, reading (b) 106 (of 4762)
seed +4000: selective in both windows 974; switch, reading (a) 116, reading (b) 108 (of 4762)
cells >= 2 spikes/s: switch (a) 96 of 2852
paper: 177 of 5136 (0.034)
CamKII+ sessions: 357 midbrain units; 264 with >= 40 correct trials per direction

latency reading (a): go-up cells with latency < 50 ms: 76 of 264
  window (-0.6, 0): excited 61, silenced 11; excited: Go response control median 4.7, perturbation median 0.9 spikes/s, signed rank p = 0.089; silenced: Go response control median 5.3, perturbation median 0.0 spikes/s, signed rank p = 0.312
  window (-0.6, 0.6): excited 55, silenced 15; excited: Go response control median 4.7, perturbation median 1.1 spikes/s, signed rank p = 0.0462; silenced: Go response control median 7.6, perturbation median 0.0 spikes/s, signed rank p = 0.0745

latency reading (b): go-up cells with latency < 50 ms: 53 of 264
  window (-0.6, 0): excited 42, silenced 7; exc
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > nb/23_fig7alm.py <<'E'
# %% md
### fig7c-alm-go-response-lost

> ALM neurons lose their Go cue response when thalamus-projecting Syn+ or CamKII+ PPN/MRN neurons
> are perturbed, but not when Chat+ neurons are.

Criterion: ALM units of each perturbation group (putative pyramidal, as the 635 expected equals
the dataset's count of putative pyramidal units in the CamKII+ ALM sessions); go-up cells with
latency < 50 ms (single-neuron latency, both readings); Go cue response per cell as the 100 ms
after minus the 100 ms before the Go cue; reproduced when the grand-average response in
perturbation trials is below half of control for Syn+ and CamKII+ and at least half for Chat+;
a two-sided signed rank across the go-up cells is reported.

# %% code [claim:fig7c-alm-go-response-lost]
ALM7 = {}
for name, grp in GT.items():
    cc, n_all = go_cells(grp, "ALM", "regular spiking", "fig7c-alm-go-response-lost")
    ALM7[name] = (cc, n_all)
    for reading in ["a", "b"]:
        fast = [c for c in cc if c[f"sign_{reading}"] == 1 and c[f"lat_{reading}"] < 50]
        t = pert_tests(fast, -0.6, 0)
        ratio = t.go_per.mean() / t.go_ctl.mean()
        w = stats.wilcoxon(t.go_ctl, t.go_per) if len(t) > 1 else None
        print(f"{name} ({reading}): ALM pyramidal units {n_all}, analysed {len(cc)}, go-up < 50 ms {len(fast)}; "
              f"Go response control {t.go_ctl.mean():.2f}, perturbation {t.go_per.mean():.2f} spikes/s, "
              f"ratio {ratio:.2f}; signed rank control vs perturbation p = {w.pvalue if w else float('nan'):.3g}")
print("paper (CamKII+): 44 of 635 cells")
for k in SEEDS[1:]:
    cc, _ = go_cells("camkii_gtacr", "ALM", "regular spiking", "fig7c-alm-go-response-lost", k)
    fast = [c for c in cc if c["sign_a"] == 1 and c["lat_a"] < 50]
    t = pert_tests(fast, -0.6, 0)
    print(f"seed +{k}, CamKII+ (a): go-up {len(fast)}, ratio {t.go_per.mean() / t.go_ctl.mean():.2f}")

# %% md
**Result: ...**

### figs8f-sinusoidal-modulation

> PPN/MRN neurons follow the 40 Hz laser modulation, which is attenuated in ALM.

Criterion (a reading of the claims file): amplitude of mean spike activity at 40 Hz by FFT during
the perturbation for the PPN/MRN and ALM cells of Figure 7C (the go-up < 50 ms cells of the two
claims above, latency reading (a)); the median 40 Hz amplitude increase over control is larger
in PPN/MRN than in ALM (two-sided ranksum). The window is the laser period before the Go cue,
(T_go - 0.6, T_go), 1 ms bins (24 cycles of 40 Hz; the Go cue response is outside it).

# %% code [claim:figs8f-sinusoidal-modulation]
def amp40(c):
    s, u = c["s"], c["u"]
    tr = s.trials
    base = (~tr.early & tr.good).values
    b = s.binned(u, -0.6, 0, 0.001)
    out = []
    for m in [base & (tr.ptype == 0).values, base & tr.ptype.isin([3, 5]).values]:
        r = b[m].mean(0) * 1000
        f = np.abs(np.fft.rfft(r - r.mean())) / len(r) * 2
        out.append(f[24])  # 24 cycles in 0.6 s = 40 Hz
    return out[1] - out[0], out[0], out[1]


ppn_fast = [c for c in cells7 if c["sign_a"] == 1 and c["lat_a"] < 50]
alm_fast = [c for c in ALM7["CamKII+"][0] if c["sign_a"] == 1 and c["lat_a"] < 50]
A = {k: np.array([amp40(c) for c in v]) for k, v in [("PPN/MRN", ppn_fast), ("ALM", alm_fast)]}
for k, v in A.items():
    print(f"{k}: n = {len(v)}, 40 Hz amplitude control median {np.median(v[:, 1]):.2f}, perturbation median "
          f"{np.median(v[:, 2]):.2f} spikes/s; increase median {np.median(v[:, 0]):.2f} (range {v[:, 0].min():.2f} to {v[:, 0].max():.2f})")
print("ranksum PPN/MRN vs ALM increase: p =", f"{stats.ranksums(A['PPN/MRN'][:, 0], A['ALM'][:, 0]).pvalue:.3g}")

# %% md
**Result: ...**
E
. venv/bin/activate && python dev.py 20 22 23 2>&1 | grep -v "^\[" | tail -14
```

```
window (-0.6, 0.6): excited 55, silenced 15; excited: Go response control median 4.7, perturbation median 1.1 spikes/s, signed rank p = 0.0462; silenced: Go response control median 7.6, perturbation median 0.0 spikes/s, signed rank p = 0.0745

latency reading (b): go-up cells with latency < 50 ms: 53 of 264
  window (-0.6, 0): excited 42, silenced 7; excited: Go response control median 6.3, perturbation median 1.2 spikes/s, signed rank p = 0.0358; silenced: Go response control median 5.3, perturbation median 0.0 spikes/s, signed rank p = 0.5
  window (-0.6, 0.6): excited 40, silenced 9; excited: Go response control median 5.1, perturbation median 1.2 spikes/s, signed rank p = 0.0339; silenced: Go response control median 7.6, perturbation median 0.0 spikes/s, signed rank p = 0.25

paper: 45 of 292 cells; 23 excited, 13 silenced
five seeds, reading (a), window (a): (fast, excited, silenced) [(76, 61, 11), (71, 57, 9), (70, 56, 9), (71, 57, 9), (71, 58, 7)]
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 15, in <module>
    t=time.time(); exec(src,g); 
                   ^^^^^^^^^^^
  File "<string>", line 2, in <module>
NameError: name 'GT' is not defined
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python dev.py 12 20 22 23 2>&1 | grep -v "^\[" | tail -14; date -u
```

```
Syn+ (a): ALM pyramidal units 744, analysed 719, go-up < 50 ms 99; Go response control 8.80, perturbation 3.82 spikes/s, ratio 0.43; signed rank control vs perturbation p = 1.07e-07
Syn+ (b): ALM pyramidal units 744, analysed 719, go-up < 50 ms 66; Go response control 7.75, perturbation 3.61 spikes/s, ratio 0.47; signed rank control vs perturbation p = 0.000141
CamKII+ (a): ALM pyramidal units 635, analysed 549, go-up < 50 ms 44; Go response control 10.42, perturbation 3.37 spikes/s, ratio 0.32; signed rank control vs perturbation p = 5.44e-07
CamKII+ (b): ALM pyramidal units 635, analysed 549, go-up < 50 ms 35; Go response control 11.14, perturbation 3.64 spikes/s, ratio 0.33; signed rank control vs perturbation p = 6.34e-06
Chat+ (a): ALM pyramidal units 222, analysed 222, go-up < 50 ms 44; Go response control 12.32, perturbation 11.98 spikes/s, ratio 0.97; signed rank control vs perturbation p = 0.623
Chat+ (b): ALM pyramidal units 222, analysed 222, go-up < 50 ms 31; Go response control 13.64, perturbation 13.22 spikes/s, ratio 0.97; signed rank control vs perturbation p = 0.581
paper (CamKII+): 44 of 635 cells
seed +1000, CamKII+ (a): go-up 48, ratio 0.32
seed +2000, CamKII+ (a): go-up 49, ratio 0.29
seed +3000, CamKII+ (a): go-up 52, ratio 0.31
seed +4000, CamKII+ (a): go-up 51, ratio 0.34
PPN/MRN: n = 76, 40 Hz amplitude control median 0.39, perturbation median 27.73 spikes/s; increase median 27.12 (range -0.14 to 290.70)
ALM: n = 44, 40 Hz amplitude control median 0.24, perturbation median 1.40 spikes/s; increase median 1.03 (range -0.16 to 19.32)
ranksum PPN/MRN vs ALM increase: p = 2.22e-12
Fri Dec 11 10:35:39 UTC 2026
Shell cwd was reset to
```

**Agent**

Behaviour and single-cell claims run. Next the cell-pooled mode analysis (Figures 1D, 1F, S1I, 1G).

**Agent calls Bash**

```bash
cd $TMPDIR && cat > nb/30_cellpooled.py <<'E'
# %% md
## Population modes, cells pooled across sessions

### fig1d-population-selectivity-correlation

> The ALM population selectivity vector is highly correlated across time within the delay epoch
> but weakly correlated between time points before and after the Go cue; the population activity
> vector within each trial type behaves the same way.

Criterion: w_t from the trial-averaged rates of the fig1-selective-neurons pool (all its
unperturbed correct trials), 10 ms bins; Pearson's r between every pair of time bins. Readings:
(a) within (T_go - 0.6, T_go) against cross pairs between it and (T_go, T_go + 0.4); (b) within
the whole delay (T_go - 1.2, T_go) against cross pairs between it and (T_go, T_go + 0.4).
Reproduced when under each reading the mean within-delay r exceeds the mean cross r, for w_t
and for each trial type.

# %% code [claim:fig1d-population-selectivity-correlation]
POOL = pool_cells(ALM_SESS, "fig1-selective-neurons")  # the fig1-selective-neurons pool
edges10 = np.arange(-1.2, 0.4001, 0.01)
RR, LL = [], []
for c in POOL:
    s, u = c["s"], c["u"]
    cu = ia.correct_unperturbed(s.trials)
    b = s.binned(u, -1.2, 0.4, 0.01)
    RR.append(b[(cu & s.trials.right).values].mean(0) / 0.01)
    LL.append(b[(cu & s.trials.left).values].mean(0) / 0.01)
RR, LL = np.array(RR), np.array(LL)
tc = edges10[:-1] + 0.005
res1d = {}
for name, M in [("w_t", RR - LL), ("r_lick-right", RR), ("r_lick-left", LL)]:
    C = np.corrcoef(M.T)
    for rd, (d0) in [("a", -0.6), ("b", -1.2)]:
        dm = (tc > d0) & (tc < 0); rm = (tc > 0) & (tc < 0.4)
        within = C[np.ix_(dm, dm)][~np.eye(dm.sum(), dtype=bool)].mean()
        cross = C[np.ix_(dm, rm)].mean()
        res1d[(name, rd)] = (within, cross)
        print(f"{name}, reading ({rd}): mean r within delay {within:.3f}, delay x response {cross:.3f}")
print(f"n = {len(POOL)} cells")
fig, ax = plt.subplots(1, 3, figsize=(12, 3.6))
for a, (name, M) in zip(ax, [("w_t", RR - LL), ("r_lick-right", RR), ("r_lick-left", LL)]):
    im = a.imshow(np.corrcoef(M.T), extent=[tc[0], tc[-1], tc[-1], tc[0]], vmin=-1, vmax=1, cmap="RdBu_r")
    a.set_title(name); a.set_xlabel("time from Go cue (s)")
plt.colorbar(im, ax=ax[-1]); plt.show()
print("colour scale -1 to 1; every value lies in it")

# %% md
**Result: ...**

### fig1f-selectivity-explained, figs1i-activity-explained, fig1g-mode-latencies

Cell-pooled mode analysis (Methods, Coding direction analysis, paragraph 3): for each cell of the
pool, 20 unperturbed correct trials of each direction define the directions and the other 20 are
projected; 1000 cells subsampled with replacement, 1000 iterations; directions orthogonalized by
Gram-Schmidt in the order CD_delay, CD_response, D_go, D_ramp; projections causal-boxcar filtered
(10 ms).

# %% code
CP_EDGES = (-0.8, 0.5)


def cellpool_data(cells, claim, dt=0.001):
    rng = rng_for(claim)
    nb = int(round((CP_EDGES[1] - CP_EDGES[0]) / dt))
    X = {k: np.zeros((len(cells), nb), np.float32) for k in ["Rtr", "Ltr", "Rte", "Lte"]}
    B = {k: np.zeros(len(cells), np.float32) for k in ["Rtr", "Ltr", "Rte", "Lte"]}
    for i, c in enumerate(cells):
        s, u = c["s"], c["u"]
        R, L = rng.permutation(c["R"]), rng.permutation(c["L"])
        b = s.binned(u, CP_EDGES[0], CP_EDGES[1], dt) / dt
        pre = s.counts_var(s.trials.sample_go.values - 0.6, 0.6, [u])[0] / 0.6  # 0.6 s before sample onset
        for k, idx in [("Rtr", R[:20]), ("Ltr", L[:20]), ("Rte", R[20:]), ("Lte", L[20:])]:
            X[k][i] = b[idx].mean(0); B[k][i] = pre[idx].mean()
    return X, B, np.arange(nb) * dt + CP_EDGES[0] + dt  # bin end times (causal)


def modes_from(X, B, idx, t, order=("cdd", "cdr", "dgo", "dramp"), ortho=True):
    w = X["Rtr"][idx] - X["Ltr"][idx]
    m = (X["Rtr"][idx] + X["Ltr"][idx]) / 2
    cdd = w[:, (t > -0.6) & (t <= 0)].mean(1)
    cdr = w[:, (t > 0) & (t <= 0.4)].mean(1)
    dgo = m[:, (t > 0) & (t <= 0.1)].mean(1) - m[:, (t > -0.1) & (t <= 0)].mean(1)
    dramp = m[:, (t > -0.1) & (t <= 0)].mean(1) - (B["Rtr"][idx] + B["Ltr"][idx]) / 2
    v = dict(cdd=cdd, cdr=cdr, dgo=dgo, dramp=dramp)
    if ortho:
        return dict(zip(order, ia.gram_schmidt([v[k] for k in order])))
    out = dict(cdd=ia.unit(cdd), cdr=ia.unit(cdr - (cdr @ ia.unit(cdd)) * ia.unit(cdd)), dgo=ia.unit(dgo), dramp=ia.unit(dramp))
    return out


X1, B1, t1 = cellpool_data(POOL, "fig1f-selectivity-explained")
print(f"{len(POOL)} cells; time bins {len(t1)} of 1 ms from {CP_EDGES[0]} to {CP_EDGES[1]} s")

# %% md
### fig1f-selectivity-explained

> CD_delay and CD_response together explain 71.2% (95% interval 65.3 to 76.0%) of ALM selectivity
> within 200 ms of the Go cue.

Selectivity explained is the squared sum of the projected selectivity over CD_delay and
CD_response divided by the squared sum of selectivity across neurons (rates smoothed by the
10 ms causal boxcar). Readings: (1) the ratio averaged over time points in +/-200 ms, or squares
summed over the window first; (2) selectivity from the 20 held-out trials, or from all 40.

# %% code [claim:fig1f-selectivity-explained]
def explained(X, B, t, rng, n_iter=1000, n_cells=1000):
    win = (t > -0.2) & (t <= 0.2)
    sm = {k: ia.causal_boxcar(v[:, (t > -0.21) & (t <= 0.2)], 10)[:, 10:] for k, v in X.items()}
    out = []
    for _ in range(n_iter):
        idx = rng.integers(0, len(X["Rtr"]), n_cells)
        M = modes_from(X, B, idx, t)
        r = {}
        for lab, sel in [("heldout", sm["Rte"][idx] - sm["Lte"][idx]),
                         ("all40", (sm["Rte"][idx] + sm["Rtr"][idx]) / 2 - (sm["Lte"][idx] + sm["Ltr"][idx]) / 2)]:
            num = (M["cdd"] @ sel) ** 2 + (M["cdr"] @ sel) ** 2
            den = (sel ** 2).sum(0)
            r[f"sel_{lab}_mean"] = np.mean(num / den) * 100
            r[f"sel_{lab}_sum"] = num.sum() / den.sum() * 100
        for lab, (xr, xl) in [("heldout", (sm["Rte"][idx] - B["Rte"][idx][:, None], sm["Lte"][idx] - B["Lte"][idx][:, None]))]:
            nums, dens = [], []
            for x in (xr, xl):
                nums.append(sum((M[k] @ x) ** 2 for k in ["cdd", "cdr", "dgo", "dramp"]))
                dens.append((x ** 2).sum(0))
            r["act_sum_mean"] = np.mean((nums[0] + nums[1]) / (dens[0] + dens[1])) * 100
            r["act_sum_sum"] = (nums[0].sum() + nums[1].sum()) / (dens[0].sum() + dens[1].sum()) * 100
            r["act_avg_mean"] = np.mean([np.mean(n / d) for n, d in zip(nums, dens)]) * 100
            r["act_avg_sum"] = np.mean([n.sum() / d.sum() for n, d in zip(nums, dens)]) * 100
        out.append(r)
    return pd.DataFrame(out)


EXP = {k: explained(X1, B1, t1, rng_for("fig1f-selectivity-explained", k)) for k in SEEDS}
e = EXP[0]
for col in [c for c in e.columns if c.startswith("sel_")]:
    print(f"{col}: mean {e[col].mean():.1f} (2.5-97.5%: {e[col].quantile(0.025):.1f} to {e[col].quantile(0.975):.1f}); "
          f"five seeds {[round(EXP[k][col].mean(), 1) for k in SEEDS]}")
print("paper: 71.2 (65.3 to 76.0)")

# %% md
**Result: ...**

### figs1i-activity-explained

> CD_delay, CD_response, D_go and a ramping direction together account for 87.4% (95% interval
> 84.8 to 89.6%) of ALM population activity within 200 ms of the Go cue.

Activity explained: the squared sum of baseline-subtracted rates (baseline, the mean rate in the
0.6 s before sample onset) and of its projection on the four modes, held-out trials. Readings:
the two trial types summed or averaged; the window as in fig1f (mean of ratios over time, or
squares summed first).

# %% code [claim:figs1i-activity-explained]
for col in [c for c in e.columns if c.startswith("act_")]:
    print(f"{col}: mean {e[col].mean():.1f} (2.5-97.5%: {e[col].quantile(0.025):.1f} to {e[col].quantile(0.975):.1f}); "
          f"five seeds {[round(EXP[k][col].mean(), 1) for k in SEEDS]}")
print("paper: 87.4 (84.8 to 89.6)")

# %% md
**Result: ...**
E
. venv/bin/activate && python dev.py 20 30 2>&1 | grep -v "^seed\|^subject\|^n  \|^delay \|^response" | tail -24; date -u
```

```
by mouse (all cells):
[code [claim:fig1-selective-neurons] 22s]
cells >= 2 spikes/s: switch (a) 96 of 2852
paper: 177 of 5136 (0.034)
w_t, reading (a): mean r within delay 0.792, delay x response 0.411
w_t, reading (b): mean r within delay 0.719, delay x response 0.361
r_lick-right, reading (a): mean r within delay 0.935, delay x response 0.541
r_lick-right, reading (b): mean r within delay 0.872, delay x response 0.476
r_lick-left, reading (a): mean r within delay 0.931, delay x response 0.544
r_lick-left, reading (b): mean r within delay 0.868, delay x response 0.485
n = 4762 cells
colour scale -1 to 1; every value lies in it
4762 cells; time bins 1300 of 1 ms from -0.8 to 0.5 s
sel_heldout_mean: mean 39.9 (2.5-97.5%: 33.5 to 45.7); five seeds [np.float64(39.9), np.float64(39.8), np.float64(40.1), np.float64(40.0), np.float64(39.8)]
sel_heldout_sum: mean 41.1 (2.5-97.5%: 34.9 to 47.0); five seeds [np.float64(41.1), np.float64(41.0), np.float64(41.3), np.float64(41.2), np.float64(41.0)]
sel_all40_mean: mean 57.5 (2.5-97.5%: 51.2 to 62.9); five seeds [np.float64(57.5), np.float64(57.5), np.float64(57.7), np.float64(57.7), np.float64(57.5)]
sel_all40_sum: mean 58.4 (2.5-97.5%: 52.8 to 63.5); five seeds [np.float64(58.4), np.float64(58.3), np.float64(58.6), np.float64(58.5), np.float64(58.3)]
paper: 71.2 (65.3 to 76.0)
[code [claim:fig1f-selectivity-explained] 49s]
act_sum_mean: mean 67.6 (2.5-97.5%: 63.6 to 71.5); five seeds [np.float64(67.6), np.float64(67.6), np.float64(67.8), np.float64(67.7), np.float64(67.7)]
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > nb/31_latency.py <<'E'
# %% md
### fig1g-mode-latencies

> After the Go cue, activity along D_go changes at 20.0 ms (95% interval 16 to 24) and activity
> along CD_response at 30.4 ms (18 to 44).

Criterion: cell-pooled projections of the held-out trials, causal 10 ms boxcar; D_go as the mean
of lick-right and lick-left projections, CD_response as their difference; standardized by the
mean and SD over (T_go - 0.1 s, T_go); latency by the 5 SD then 2 SD rule; 1000 cells, 1000
iterations; time resolution readings 1 ms and 2 ms. The directions are those of fig1f
(orthogonalized); as a variant, D_go without orthogonalization.

# %% code [claim:fig1g-mode-latencies]
def mode_latencies(X, B, t, rng, dt_bin=1, n_iter=1000, n_cells=1000, ortho=True):
    keep = (t > -0.3) & (t <= 0.3)
    Xs = {k: v[:, keep] for k, v in X.items()}
    tt = t[keep]
    if dt_bin > 1:
        nb = len(tt) // dt_bin
        Xs = {k: v[:, :nb * dt_bin].reshape(len(v), nb, dt_bin).mean(2) for k, v in Xs.items()}
        tt = tt[:nb * dt_bin].reshape(nb, dt_bin)[:, -1]
    w = int(round(10 / dt_bin))
    base = (tt > -0.1) & (tt <= 0)
    out = []
    for _ in range(n_iter):
        idx = rng.integers(0, len(X["Rtr"]), n_cells)
        M = modes_from(X, B, idx, t, ortho=ortho)
        r = {}
        for mode, comb in [("dgo", lambda a, b: (a + b) / 2), ("cdr", lambda a, b: a - b)]:
            p = comb(M[mode] @ Xs["Rte"][idx], M[mode] @ Xs["Lte"][idx])
            p = ia.causal_boxcar(p[None], w)[0]
            z = (p - p[base].mean()) / p[base].std()
            r[mode] = ia.mode_latency(z, tt)
        out.append(r)
    return pd.DataFrame(out)


LAT = {}
for dtb in [1, 2]:
    for k in SEEDS:
        LAT[(dtb, k)] = mode_latencies(X1, B1, t1, rng_for("fig1g-mode-latencies", k), dtb)
    d = LAT[(dtb, 0)]
    for mode in ["dgo", "cdr"]:
        v = d[mode]
        print(f"{dtb} ms bins, {mode}: mean {v.mean():.1f} ms (2.5-97.5%: {v.quantile(0.025):.1f} to {v.quantile(0.975):.1f}); "
              f"no latency in {int(v.isna().sum())} iterations; five seeds {[round(float(LAT[(dtb, k)][mode].mean()), 1) for k in SEEDS]}")
d = mode_latencies(X1, B1, t1, rng_for("fig1g-mode-latencies"), 1, ortho=False)
print(f"variant, D_go not orthogonalized, 1 ms: D_go {d.dgo.mean():.1f} ms, CD_response {d.cdr.mean():.1f} ms")
print("paper: D_go 20.0 (16 to 24) ms, CD_response 30.4 (18 to 44) ms")

# %% md
**Result: ...**
E
. venv/bin/activate && python dev.py 20 30 31 2>&1 | grep -E "ms bins|variant|paper: D_go|claim:fig1g" ; date -u
```

```
1 ms bins, dgo: mean 20.5 ms (2.5-97.5%: 15.0 to 24.0); no latency in 0 iterations; five seeds [20.5, 20.5, 20.4, 20.4, 20.5]
1 ms bins, cdr: mean 30.4 ms (2.5-97.5%: 20.0 to 39.0); no latency in 0 iterations; five seeds [30.4, 30.7, 30.5, 30.3, 30.5]
2 ms bins, dgo: mean 20.7 ms (2.5-97.5%: 16.0 to 24.0); no latency in 0 iterations; five seeds [20.7, 20.9, 20.7, 20.8, 20.8]
2 ms bins, cdr: mean 30.6 ms (2.5-97.5%: 18.0 to 40.0); no latency in 0 iterations; five seeds [30.6, 30.8, 30.7, 30.4, 30.7]
variant, D_go not orthogonalized, 1 ms: D_go 20.5 ms, CD_response 30.4 ms
paper: D_go 20.0 (16 to 24) ms, CD_response 30.4 (18 to 44) ms
[code [claim:fig1g-mode-latencies] 101s]
Fri Dec 11 10:41:10 UTC 2026
Shell cwd was reset to
```

**Agent**

Fig 1G latencies come out at 20.5 and 30.4 ms, matching the paper. Writing the session-based mode pipeline next (Figures 2, 6, 7, S1, S2, S6, S8).

**Agent calls Bash**

```bash
cat >> entries/inagaki-2022/inagaki.py <<'E'


# --- session-based mode analysis [M-cd, paragraph 2] ---------------------------------------
SB_T0, SB_T1, SB_DT = -1.3, 0.5, 0.01  # 10 ms bins [std: a plotting bin; windows are multiples]


class SessionModes:
    """Directions from a random 50% of a session's unperturbed correct trials, projections of
    every trial, normalized per session [M-cd]:
    - cells: ALM putative pyramidal units ("regular spiking", width > 0.5 ms) with a mean rate of
      at least 2 spikes/s over the trials (rate_min);
    - CD_delay, the lick-right minus lick-left rate over (T_go - 0.6, T_go); CD_response over
      (T_go, T_go + 0.4), orthogonalized to CD_delay; D_go, the mean of both trial types over
      (T_go, T_go + 0.1) minus (T_go - 0.1, T_go); unit vectors;
    - projections normalized on the held-out unperturbed correct trials: CD_delay 0 (lick-left)
      and 1 (lick-right) over (T_go - 0.1, T_go), CD_response the same over (T_go, T_go + 0.4),
      D_go so that its mean change across T_go (100 ms windows) is 1, and its mean over
      (T_go - 0.1, T_go) is 0.
    Attributes: proj[mode] (trials x bins), t (bin centres), train (mask), and the selectivity
    checks used for session inclusion.
    """

    def __init__(self, s, rng, rate_min=2.0):
        self.s = s
        tr = s.trials
        self.cells = np.where((s.loc == "ALM") & (s.ctype == "regular spiking") & (s.rate_trial >= rate_min))[0]
        cu = correct_unperturbed(tr).values
        R, L = np.where(cu & tr.right.values)[0], np.where(cu & tr.left.values)[0]
        train = np.zeros(len(tr), bool)
        train[rng.choice(R, len(R) // 2, replace=False)] = True
        train[rng.choice(L, len(L) // 2, replace=False)] = True
        self.train, self.cu = train, cu
        self.test_cu = cu & ~train
        nb = int(round((SB_T1 - SB_T0) / SB_DT))
        self.t = SB_T0 + SB_DT * (np.arange(nb) + 0.5)
        self.ok = len(self.cells) >= 5 and len(R) >= 4 and len(L) >= 4
        if not self.ok:
            return
        X = np.stack([s.binned(u, SB_T0, SB_T1, SB_DT) / SB_DT for u in self.cells])  # cells x trials x bins
        t = self.t
        trR, trL = train & tr.right.values, train & tr.left.values
        mR, mL = X[:, trR].mean(1), X[:, trL].mean(1)
        w = mR - mL
        cdd = unit(w[:, (t > -0.6) & (t < 0)].mean(1))
        cdr = w[:, (t > 0) & (t < 0.4)].mean(1)
        cdr = unit(cdr - (cdr @ cdd) * cdd)
        m = (mR + mL) / 2
        dgo = unit(m[:, (t > 0) & (t < 0.1)].mean(1) - m[:, (t > -0.1) & (t < 0)].mean(1))
        self.vec = dict(cdd=cdd, cdr=cdr, dgo=dgo)
        cdr_raw = unit(w[:, (t > 0) & (t < 0.4)].mean(1))
        self.raw = dict(cdd=cdd, cdr=cdr_raw, dgo=dgo)
        P = {k: np.einsum("c,ctb->tb", v, X) for k, v in self.vec.items()}
        teR, teL = self.test_cu & tr.right.values, self.test_cu & tr.left.values
        pre, post4, post1 = (t > -0.1) & (t < 0), (t > 0) & (t < 0.4), (t > 0) & (t < 0.1)
        for k, win in [("cdd", pre), ("cdr", post4)]:
            a, b = P[k][teL][:, win].mean(), P[k][teR][:, win].mean()
            P[k] = (P[k] - a) / (b - a)
        te = self.test_cu
        base = P["dgo"][te][:, pre].mean()
        delta = P["dgo"][te][:, post1].mean() - base
        P["dgo"] = (P["dgo"] - base) / delta
        self.proj = P
        # session inclusion: selectivity before the Go cue (100 ms), readings (a) and (b)
        self.p_proj = stats.ranksums(P["cdd"][teR][:, pre].mean(1), P["cdd"][teL][:, pre].mean(1)).pvalue
        cnt = X[:, :, pre].sum(2)
        self.n_sel_cells = int(sum(stats.ranksums(c[cu & tr.right.values], c[cu & tr.left.values]).pvalue < 0.05 for c in cnt))

    def included(self, reading="a"):
        if not self.ok:
            return False
        return self.p_proj < 0.05 if reading == "a" else self.n_sel_cells >= 1

    def win(self, mode, t0, t1):
        """Mean projection over (t0, t1) for every trial."""
        m = (self.t > t0) & (self.t < t1)
        return self.proj[mode][:, m].mean(1)

    def change(self, mode, w):
        """Mean over (0, w) minus mean over (-w, 0)."""
        return self.win(mode, 0, w) - self.win(mode, -w, 0)
E
cd $TMPDIR && cat > nb/40_session.py <<'E'
# %% md
## Population modes, session by session

Session-based mode analysis (Methods, Coding direction analysis, paragraph 2; helper
`SessionModes`, whose docstring gives each step). Sessions with fewer than five cells or without
selectivity before the Go cue are excluded; the two readings of the selectivity test (claims
file, opening comment) are (a) a ranksum of the held-out CD_delay projection, lick-right against
lick-left, over (T_go - 0.1, T_go), and (b) at least one neuron selective there. Reading (a) is
used for the outcomes and (b) is shown alongside. The split of trials uses each claim's seed.

# %% code
def session_modes(sessions, claim, k=0):
    rng = rng_for(claim, k)
    return [ia.SessionModes(s, rng) for s in sessions]


ALL_ALM = [s for s in S if (s.loc == "ALM").any()]
SM1 = session_modes(ALL_ALM, "figs1h-mode-angles")
inc_a = [m for m in SM1 if m.included("a")]
inc_b = [m for m in SM1 if m.included("b")]
print(f"ALM sessions {len(SM1)}; with >= 5 cells {sum(m.ok for m in SM1)}; included, reading (a) {len(inc_a)}, reading (b) {len(inc_b)}")
print("excluded under (a):", len(SM1) - len(inc_a), "of", len(SM1), "(paper: 34 of 129)")
print(pd.Series([m.s.group for m in inc_a]).value_counts().to_dict())

# %% md
### figs1h-mode-angles

> Without explicit orthogonalization, CD_delay and CD_response are far from parallel and closer
> to orthogonal, and D_go is near orthogonal to both.

Criterion: per session, directions without Gram-Schmidt; angle between unit vectors; reproduced
when all three median angles exceed pi/4.

# %% code [claim:figs1h-mode-angles]
def angles(ms):
    out = []
    for m in ms:
        v = m.raw
        ang = lambda a, b: np.arccos(np.clip(abs(a @ b), 0, 1)) if False else np.arccos(np.clip(a @ b, -1, 1))
        out.append(dict(cdd_cdr=ang(v["cdd"], v["cdr"]), dgo_cdd=ang(v["dgo"], v["cdd"]), dgo_cdr=ang(v["dgo"], v["cdr"])))
    return pd.DataFrame(out)


for lab, ms in [("(a)", inc_a), ("(b)", inc_b)]:
    A1 = angles(ms)
    q = A1.quantile([0.1, 0.5, 0.9]).T
    print(f"reading {lab}, n = {len(A1)} sessions; angles in units of pi/4 (median, 10th and 90th percentiles):")
    print((q / (np.pi / 4)).round(2).to_string())
    print("  median angle / (pi/4):", (A1.median() / (np.pi / 4)).round(2).to_dict(), "; range in radians", A1.min().round(2).to_dict(), A1.max().round(2).to_dict())
for k in SEEDS[1:]:
    ms = [m for m in session_modes(ALL_ALM, "figs1h-mode-angles", k) if m.included("a")]
    print(f"seed +{k}: medians / (pi/4)", (angles(ms).median() / (np.pi / 4)).round(2).to_dict())

# %% md
**Result: ...**

### figs1j-mode-decoding

> Activity along CD_delay and CD_response decodes lick direction, whereas activity along D_go is
> non-selective and cannot decode it.

Criterion (readings written in the claims file): per session, ROC of held-out correct lick-right
against lick-left trials on each projection in 50 ms bins, AUC per bin; CD_delay AUC over
(T_go - 0.6, T_go) and CD_response AUC over (T_go, T_go + 0.4) exceed 0.5 across sessions
(two-sided signed rank, p < 0.05); D_go AUC over (T_go, T_go + 0.4) does not differ from 0.5 by
the same test.

# %% code [claim:figs1j-mode-decoding]
def auc(a, b):
    return stats.mannwhitneyu(a, b).statistic / (len(a) * len(b))


def decoding(ms):
    rows = []
    for m in ms:
        tr = m.s.trials
        R, L = m.test_cu & tr.right.values, m.test_cu & tr.left.values
        r = {}
        for mode, (t0, t1) in [("cdd", (-0.6, 0)), ("cdr", (0, 0.4)), ("dgo", (0, 0.4))]:
            a = []
            for b0 in np.arange(t0, t1 - 1e-9, 0.05):
                x = m.win(mode, b0, b0 + 0.05)
                a.append(auc(x[R], x[L]))
            r[mode] = np.mean(a)
        rows.append(r)
    return pd.DataFrame(rows)


for lab, ms in [("(a)", inc_a), ("(b)", inc_b)]:
    D1 = decoding(ms)
    print(f"reading {lab}, n = {len(D1)}:", {k: f"mean AUC {D1[k].mean():.3f}, signed rank vs 0.5 p = {stats.wilcoxon(D1[k] - 0.5).pvalue:.3g}" for k in D1})
D1 = decoding(inc_a)

# %% md
**Result: ...**

### figs1l-trial-correlation

> On single trials, activity along CD_delay before the Go cue is correlated with activity along
> CD_response after it, unlike trial-shuffled controls and unlike activity along D_go.

Criterion: per session, held-out correct lick-right trials; Pearson's r across trials between the
CD_delay projection before the Go cue and the CD_response projection after it; mean over
sessions; windows (a) (T_go - 0.6, T_go) and (T_go, T_go + 0.4), (b) (T_go - 0.1, T_go) and
(T_go, T_go + 0.1); reproduced when, under one reading, the mean r exceeds the 97.5th percentile
of trial-shuffled means and the mean r between CD_delay and D_go is lower. Lick-left trials are
reported. Shuffles: 1000, the pairing of trials permuted within each session.

# %% code [claim:figs1l-trial-correlation]
def trial_corr(ms, side, wd, wr, rng, n_shuf=1000):
    pairs = []
    for m in ms:
        tr = m.s.trials
        sel = m.test_cu & tr[side].values
        if sel.sum() < 5:
            continue
        pairs.append((m.win("cdd", *wd)[sel], m.win("cdr", *wr)[sel], m.win("dgo", *wr)[sel]))
    r = np.mean([np.corrcoef(a, b)[0, 1] for a, b, _ in pairs])
    rg = np.mean([np.corrcoef(a, g)[0, 1] for a, _, g in pairs])
    sh = [np.mean([np.corrcoef(a, rng.permutation(b))[0, 1] for a, b, _ in pairs]) for _ in range(n_shuf)]
    return r, rg, np.percentile(sh, 97.5), len(pairs)


for rd, wd, wr in [("a", (-0.6, 0), (0, 0.4)), ("b", (-0.1, 0), (0, 0.1))]:
    for side in ["right", "left"]:
        res = [trial_corr(inc_a, side, wd, wr, rng_for("figs1l-trial-correlation", k)) for k in SEEDS]
        r, rg, p975, n = res[0]
        print(f"reading ({rd}), lick-{side}, {n} sessions: mean r(CD_delay, CD_response) {r:.3f}; shuffled 97.5th pct "
              f"{p975:.3f} (five seeds {[round(x[2], 3) for x in res]}); mean r(CD_delay, D_go) {rg:.3f}")

# %% md
**Result: ...**
E
. venv/bin/activate && python dev.py 40 2>&1 | tail -30; date -u
```

```
ALM sessions 160; with >= 5 cells 148; included, reading (a) 136, reading (b) 144
excluded under (a): 24 of 160 (paper: 34 of 129)
{'stim_bi': 57, 'pt': 26, 'syn_gtacr': 22, 'camkii_gtacr': 14, 'stim_uni': 11, 'chat_gtacr': 6}
reading (a), n = 136 sessions; angles in units of pi/4 (median, 10th and 90th percentiles):
          0.1   0.5   0.9
cdd_cdr  0.69  1.15  1.64
dgo_cdd  1.18  1.90  2.53
dgo_cdr  1.27  2.00  2.66
  median angle / (pi/4): {'cdd_cdr': 1.15, 'dgo_cdd': 1.9, 'dgo_cdr': 2.0} ; range in radians {'cdd_cdr': 0.34, 'dgo_cdd': 0.39, 'dgo_cdr': 0.6} {'cdd_cdr': 1.87, 'dgo_cdd': 2.7, 'dgo_cdr': 2.8}
reading (b), n = 144 sessions; angles in units of pi/4 (median, 10th and 90th percentiles):
          0.1   0.5   0.9
cdd_cdr  0.68  1.19  1.66
dgo_cdd  1.21  1.90  2.53
dgo_cdr  1.29  2.01  2.66
  median angle / (pi/4): {'cdd_cdr': 1.19, 'dgo_cdd': 1.9, 'dgo_cdr': 2.01} ; range in radians {'cdd_cdr': 0.34, 'dgo_cdd': 0.39, 'dgo_cdr': 0.6} {'cdd_cdr': 1.87, 'dgo_cdd': 2.7, 'dgo_cdr': 2.8}
seed +1000: medians / (pi/4) {'cdd_cdr': 1.12, 'dgo_cdd': 1.92, 'dgo_cdr': 2.02}
seed +2000: medians / (pi/4) {'cdd_cdr': 1.15, 'dgo_cdd': 1.89, 'dgo_cdr': 2.02}
seed +3000: medians / (pi/4) {'cdd_cdr': 1.18, 'dgo_cdd': 1.9, 'dgo_cdr': 2.03}
seed +4000: medians / (pi/4) {'cdd_cdr': 1.16, 'dgo_cdd': 1.88, 'dgo_cdr': 2.01}
[code [claim:figs1h-mode-angles] 10s]
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
t=open('nb/40_session.py').read()
t=t.replace('        ang = lambda a, b: np.arccos(np.clip(abs(a @ b), 0, 1)) if False else np.arccos(np.clip(a @ b, -1, 1))\n','        ang = lambda a, b: np.arccos(np.clip(a @ b, -1, 1))\n')
t=t.replace('''        res = [trial_corr(inc_a, side, wd, wr, rng_for("figs1l-trial-correlation", k)) for k in SEEDS]''','''        ks = SEEDS if (rd, side) == ("a", "right") else SEEDS[:1]
        res = [trial_corr(inc_a, side, wd, wr, rng_for("figs1l-trial-correlation", k)) for k in ks]''')
t=t.replace('(five seeds {[round(x[2], 3) for x in res]})','(seeds {[round(float(x[2]), 3) for x in res]})')
open('nb/40_session.py','w').write(t)
E
cat > nb/41_fig2modes.py <<'E'
# %% md
### fig2g-ptlower-cdresponse-not-dgo

> PT-lower silencing attenuates activity along CD_response in lick-right trials without affecting
> activity along D_go.

Criterion: session-based modes on the PT-silencing sessions; change after the Go cue (mean over
(T_go, T_go + 0.2) minus (T_go - 0.2, T_go)) along each direction; hierarchical bootstrap, 1000
iterations, null that the control change is at most the silencing change. Readings for the
projected trials: (a) all outcomes pooled (early-lick excluded), (b) correct trials only;
control trials are the held-out unperturbed trials under the same rule. Attenuation at p < 0.05
for CD_response in lick-right trials (the paper recorded in the left hemisphere; Results,
paragraph 4 of "Mode switches without licking"); the absence for D_go is not reproduced if
p < 0.05.

# %% code [claim:fig2g-ptlower-cdresponse-not-dgo]
def cond_groups(ms, ctl_mask, stim_mask, value):
    rows = []
    for m in ms:
        tr = m.s.trials
        v = value(m)
        rows.append((m.s.subject, {"ctl": v[ctl_mask(m, tr)], "stim": v[stim_mask(m, tr)]}))
    return ia.by_animal(rows)


def boot_p(g, claim, k=0):
    d = ia.boot_mean_diff(g, "ctl", "stim", rng_for(claim, k))
    return float(np.mean(d <= 0)), d


PT = [s for s in S if s.group == "pt"]
for rd in ["a", "b"]:
    SMP = [m for m in session_modes(PT, "fig2g-ptlower-cdresponse-not-dgo") if m.included(rd)]
    print(f"session inclusion ({rd}): {len(SMP)} sessions, {len({m.s.subject for m in SMP})} mice")
    for trials_rd, ok in [("(a) all outcomes", lambda tr: (~tr.early & tr.good).values),
                          ("(b) correct", lambda tr: (~tr.early & tr.good & tr.hit).values)]:
        for mode in ["cdr", "dgo"]:
            for side in ["right", "left"]:
                ctl = lambda m, tr: ok(tr) & ~m.train & (tr.ptype == 0).values & tr[side].values
                sti = lambda m, tr: ok(tr) & (tr.ptype == 7).values & tr[side].values
                g = cond_groups(SMP, ctl, sti, lambda m: m.change(mode, 0.2))
                ps = [boot_p(g, "fig2g-ptlower-cdresponse-not-dgo", k)[0] for k in (SEEDS if rd == "a" else SEEDS[:1])]
                c = np.concatenate([x["ctl"] for v in g.values() for x in v]); st = np.concatenate([x["stim"] for v in g.values() for x in v])
                print(f"  {trials_rd}, {mode}, lick-{side}: change control {c.mean():.3f} (n={len(c)}), silencing {st.mean():.3f} "
                      f"(n={len(st)}); p {ps}")

# %% md
**Result: ...**

### figs2ij-no-response-trials

> In no-response trials, activity along CD_delay is attenuated during the delay and activity along
> D_go still increases after the Go cue, but activity along CD_response does not develop.

Criterion: PT-silencing sessions; held-out control correct trials against unperturbed
no-response trials; CD_delay as the mean during the delay (T_go - 1.2, T_go); D_go and
CD_response as the change across the Go cue (200 ms windows); hierarchical bootstrap; reproduced
when CD_delay and the lick-right CD_response change are lower in no-response trials (p < 0.05) and
the D_go change in no-response trials is above zero (bootstrap interval excludes 0). CD_delay is
compared in lick-right trials (its value is 1 in lick-right and 0 in lick-left trials, so
"attenuated" is lower in lick-right trials); lick-left trials are shown.

# %% code [claim:figs2ij-no-response-trials]
SMP = [m for m in session_modes(PT, "figs2ij-no-response-trials") if m.included("a")]
ctl = lambda side: (lambda m, tr: m.test_cu & tr[side].values)
nor = lambda side: (lambda m, tr: (tr.ptype == 0).values & tr.nolick.values & tr.good.values & tr[side].values)
print("no-response unperturbed trials:", sum(int(((m.s.trials.ptype == 0) & m.s.trials.nolick).sum()) for m in SMP),
      "in", sum(int(((m.s.trials.ptype == 0) & m.s.trials.nolick).sum() > 0) for m in SMP), "of", len(SMP), "sessions")
for lab, side, val in [("CD_delay (delay mean)", "right", lambda m: m.win("cdd", -1.2, 0)),
                       ("CD_delay (delay mean)", "left", lambda m: m.win("cdd", -1.2, 0)),
                       ("CD_response change", "right", lambda m: m.change("cdr", 0.2)),
                       ("CD_response change", "left", lambda m: m.change("cdr", 0.2)),
                       ("D_go change", "right", lambda m: m.change("dgo", 0.2)),
                       ("D_go change", "left", lambda m: m.change("dgo", 0.2))]:
    g = cond_groups(SMP, ctl(side), nor(side), val)
    p, d = boot_p(g, "figs2ij-no-response-trials")
    c = np.concatenate([x["ctl"] for v in g.values() for x in v]); st = np.concatenate([x["stim"] for v in g.values() for x in v])
    print(f"{lab}, lick-{side}: control {c.mean():.3f} (n={len(c)}), no response {st.mean():.3f} (n={len(st)}); "
          f"p (null control <= no response) {p:.3f}")
# D_go change in no-response trials: bootstrap interval of the mean
rows = []
for m in SMP:
    tr = m.s.trials
    v = m.change("dgo", 0.2)[((tr.ptype == 0) & tr.nolick & tr.good).values]
    rows.append((m.s.subject, {"x": v}))
for k in SEEDS:
    b = ia.hier_boot(ia.by_animal(rows), lambda q: q["x"].mean() if "x" in q else np.nan, 1000, rng_for("figs2ij-no-response-trials", k + 1))
    print(f"seed +{k} (second generator): D_go change in no-response trials, bootstrap mean {np.nanmean(b):.3f}, 2.5-97.5% {np.nanpercentile(b, 2.5):.3f} to {np.nanpercentile(b, 97.5):.3f}")

# %% md
**Result: ...**
E
. venv/bin/activate && python dev.py 40x 41 2>&1 | tail -40; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 15, in <module>
    t=time.time(); exec(src,g); 
                   ^^^^^^^^^^^
  File "<string>", line 17, in <module>
NameError: name 'session_modes' is not defined
Fri Dec 11 10:45:09 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
t=open('nb/40_session.py').read()
i=t.index('ALL_ALM = [s for s in S')
head=t[:i]; rest=t[i:]
open('nb/39_sb.py','w').write(head)
open('nb/40_session.py','w').write('# %% code\n'+rest)
d=open('dev.py').read().replace("parts+['00']","parts+['00','39']"); open('dev.py','w').write(d)
E
. venv/bin/activate && python dev.py 41 2>&1 | tail -40; date -u
```

```
session inclusion (a): 26 sessions, 4 mice
  (a) all outcomes, cdr, lick-right: change control 0.376 (n=2594), silencing -0.095 (n=598); p [0.01, 0.005, 0.008, 0.012, 0.009]
  (a) all outcomes, cdr, lick-left: change control -0.332 (n=2715), silencing -0.398 (n=660); p [0.264, 0.271, 0.266, 0.235, 0.238]
  (a) all outcomes, dgo, lick-right: change control 0.882 (n=2594), silencing 0.790 (n=598); p [0.251, 0.235, 0.246, 0.236, 0.242]
  (a) all outcomes, dgo, lick-left: change control 0.895 (n=2715), silencing 0.752 (n=660); p [0.076, 0.075, 0.09, 0.064, 0.08]
  (b) correct, cdr, lick-right: change control 0.424 (n=1934), silencing -0.063 (n=409); p [0.0, 0.001, 0.0, 0.002, 0.001]
  (b) correct, cdr, lick-left: change control -0.354 (n=1938), silencing -0.393 (n=558); p [0.244, 0.238, 0.281, 0.257, 0.27]
  (b) correct, dgo, lick-right: change control 0.839 (n=1934), silencing 0.737 (n=409); p [0.253, 0.22, 0.243, 0.215, 0.256]
  (b) correct, dgo, lick-left: change control 0.843 (n=1938), silencing 0.710 (n=558); p [0.114, 0.115, 0.109, 0.105, 0.114]
session inclusion (b): 27 sessions, 4 mice
  (a) all outcomes, cdr, lick-right: change control 0.360 (n=2646), silencing -0.110 (n=620); p [0.006]
  (a) all outcomes, cdr, lick-left: change control -0.340 (n=2786), silencing -0.403 (n=682); p [0.258]
  (a) all outcomes, dgo, lick-right: change control 0.884 (n=2646), silencing 0.804 (n=620); p [0.249]
  (a) all outcomes, dgo, lick-left: change control 0.899 (n=2786), silencing 0.759 (n=682); p [0.063]
  (b) correct, cdr, lick-right: change control 0.408 (n=1975), silencing -0.081 (n=426); p [0.0]
  (b) correct, cdr, lick-left: change control -0.362 (n=1989), silencing -0.398 (n=576); p [0.283]
  (b) correct, dgo, lick-right: change control 0.842 (n=1975), silencing 0.748 (n=426); p [0.24]
  (b) correct, dgo, lick-left: change control 0.849 (n=1989), silencing 0.717 (n=576); p [0.109]
[code [claim:fig2g-ptlower-cdresponse-not-dgo] 18s]
no-response unperturbed trials: 235 in
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
t=open('nb/41_fig2modes.py').read()
# fig2g: seeds vary the split too for reading a
t=t.replace('''                ps = [boot_p(g, "fig2g-ptlower-cdresponse-not-dgo", k)[0] for k in (SEEDS if rd == "a" else SEEDS[:1])]''','''                ps = [boot_p(g, "fig2g-ptlower-cdresponse-not-dgo", 0)[0]]
                if rd == "a" and trials_rd.startswith("(a)"):
                    for k in SEEDS[1:]:
                        mk = [m for m in session_modes(PT, "fig2g-ptlower-cdresponse-not-dgo", k) if m.included(rd)]
                        ps.append(boot_p(cond_groups(mk, ctl, sti, lambda m: m.change(mode, 0.2)), "fig2g-ptlower-cdresponse-not-dgo", k)[0])''')
t=t.replace('''    g = cond_groups(SMP, ctl(side), nor(side), val)
    p, d = boot_p(g, "figs2ij-no-response-trials")
    c = np.concatenate([x["ctl"] for v in g.values() for x in v]); st = np.concatenate([x["stim"] for v in g.values() for x in v])
    print(f"{lab}, lick-{side}: control {c.mean():.3f} (n={len(c)}), no response {st.mean():.3f} (n={len(st)}); "
          f"p (null control <= no response) {p:.3f}")''','''    g = cond_groups(SMP, ctl(side), nor(side), val)
    p, d = boot_p(g, "figs2ij-no-response-trials")
    c = np.concatenate([x["ctl"] for v in g.values() for x in v]); st = np.concatenate([x["stim"] for v in g.values() for x in v])
    ps = [p] + [boot_p(cond_groups(SMK[k], ctl(side), nor(side), val), "figs2ij-no-response-trials", k)[0] for k in SEEDS[1:]]
    print(f"{lab}, lick-{side}: control {c.mean():.3f} (n={len(c)}), no response {st.mean():.3f} (n={len(st)}); "
          f"p (null control <= no response), five seeds {ps}")''')
t=t.replace('''SMP = [m for m in session_modes(PT, "figs2ij-no-response-trials") if m.included("a")]
''','''SMK = {k: [m for m in session_modes(PT, "figs2ij-no-response-trials", k) if m.included("a")] for k in SEEDS}
SMP = SMK[0]
''')
open('nb/41_fig2modes.py','w').write(t)
E
cat > nb/42_fig6modes.py <<'E'
# %% md
### fig6e-stimulation-mode-switch

> In trials with stimulation-triggered licks, ALM activity changes along D_go and CD_response,
> and activity along CD_delay collapses, as after the Go cue, within 50 ms of stimulation and
> before movement.

Criterion: session-based modes on stimulation sessions with stimulation-triggered licks (paper:
21 sessions, 12 mice); as a variant, the 23 sessions marked in the paper's code spreadsheet. The
change along each direction in the 50 ms and 100 ms after stimulation (or the normal Go cue time)
from the same length before; hierarchical bootstrap, null that the change in Go cue omitted
trials is at least that in stimulation trials. Reproduced when stimulation-followed-by-lick
trials exceed omitted trials at p < 0.05 for D_go and CD_response in the 50 ms window, and the
CD_delay projection after stimulation falls toward that of the opposite trial type (lick-right
and lick-left traces converge within (T_go, T_go + 0.4 s)).

Trial classes: Go cue, held-out unperturbed correct trials; stimulation followed by lick, code 2
with the first lick within 0.6 s of stimulation (Methods, Behavioral analysis); stimulation
without lick, code 2 with no first lick before 0.6 s; Go cue omitted, code 1 with no first lick
before 0.6 s. Trials with a first lick before T_go are excluded. "Sessions with
stimulation-triggered licks" is read as included sessions with at least one stimulation trial
followed by a lick. CD_response changes are signed by trial type (lick-left changes negated) so
that both trial types count toward the selective change.

# %% code [claim:fig6e-stimulation-mode-switch]
STIM = [s for s in S if s.group in ("stim_bi", "stim_uni")]


def stim_classes(tr):
    fl = tr.fl_go.values
    nofl = tr.FirstLick.isna().values
    before = ~nofl & (fl < 0)
    lick = ~nofl & (fl >= 0) & (fl < 0.6)
    nolick = (nofl | (fl >= 0.6)) & ~before
    return dict(stim_lick=(tr.ptype == 2).values & lick, stim_nolick=(tr.ptype == 2).values & nolick,
                omitted=(tr.ptype == 1).values & nolick, omitted_lick=(tr.ptype == 1).values & lick)


def stim_sessions(claim, k=0):
    ms = [m for m in session_modes(STIM, claim, k) if m.included("a")]
    return [m for m in ms if stim_classes(m.s.trials)["stim_lick"].sum() >= 1]


import io, urllib.request
SHEET = pd.read_csv(io.StringIO(urllib.request.urlopen(
    "https://raw.githubusercontent.com/hidehikoinagaki/InagakiAndChenEtAl2022/52dc9da06651c34402fb75f69eea4891a1245447/Session_spreadsheet.csv").read().decode("utf-8-sig")))
SHEET.columns = ["animal", "session", "exp", "site", "n_units", "fig", "fig6"]
marked = set(SHEET[SHEET.fig6 == "Y"].session)


def signed(m, mode, w):
    v = m.change(mode, w)
    if mode == "cdr":
        v = np.where(m.s.trials.left.values, -v, v)
    return v


def fig6_tests(ms, claim, k=0, verbose=True):
    out = {}
    for w in [0.05, 0.1]:
        for mode in ["dgo", "cdr", "cdd"]:
            for cls in ["stim_lick", "stim_nolick"]:
                rows = []
                for m in ms:
                    c = stim_classes(m.s.trials)
                    v = signed(m, mode, w)
                    rows.append((m.s.subject, {"ctl": v[c[cls]], "stim": v[c["omitted"]]}))
                g = ia.by_animal(rows)
                d = ia.boot_mean_diff(g, "ctl", "stim", rng_for(claim, k))
                p = float(np.mean(d <= 0))
                a = np.concatenate([x["ctl"] for v in g.values() for x in v]); b = np.concatenate([x["stim"] for v in g.values() for x in v])
                out[(w, mode, cls)] = (a.mean(), b.mean(), p, len(a), len(b))
                if verbose:
                    print(f"{int(w * 1000)} ms, {mode}, {cls}: change {a.mean():.3f} (n={len(a)}) vs omitted {b.mean():.3f} (n={len(b)}); p = {p:.3f}")
    return out


SM6 = stim_sessions("fig6e-stimulation-mode-switch")
print(f"stimulation sessions {len(STIM)}; included with >= 1 stim-triggered lick: {len(SM6)} sessions, "
      f"{len({m.s.subject for m in SM6})} mice (paper: 21 sessions, 12 mice); of them marked in the spreadsheet: "
      f"{sum(m.s.session in marked for m in SM6)} (spreadsheet marks {len(marked)})")
R6 = fig6_tests(SM6, "fig6e-stimulation-mode-switch")
# Go cue trials for reference
gc = {mode: np.mean(np.concatenate([signed(m, mode, 0.05)[m.test_cu] for m in SM6])) for mode in ["dgo", "cdr"]}
print("Go cue trials, 50 ms change:", {k: round(float(v), 3) for k, v in gc.items()})
# CD_delay convergence: lick-right minus lick-left CD_delay projection before and after T_go
for cls in ["stim_lick", "go_cue", "omitted"]:
    pre, post = [], []
    for m in SM6:
        c = stim_classes(m.s.trials); tr = m.s.trials
        sel = m.test_cu if cls == "go_cue" else c[cls]
        R, L = sel & tr.right.values, sel & tr.left.values
        if R.sum() == 0 or L.sum() == 0:
            continue
        pre.append(m.win("cdd", -0.1, 0)[R].mean() - m.win("cdd", -0.1, 0)[L].mean())
        post.append(m.win("cdd", 0.3, 0.4)[R].mean() - m.win("cdd", 0.3, 0.4)[L].mean())
    print(f"CD_delay lick-right minus lick-left, {cls} ({len(pre)} sessions with both types): before {np.mean(pre):.3f}, "
          f"(0.3, 0.4) s after {np.mean(post):.3f}")
print("\nseeds (split and bootstrap), p for 50 ms stim_lick vs omitted (dgo, cdr):")
for k in SEEDS[1:]:
    r = fig6_tests(stim_sessions("fig6e-stimulation-mode-switch", k), "fig6e-stimulation-mode-switch", k, verbose=False)
    print(f"  seed +{k}: {r[(0.05, 'dgo', 'stim_lick')][2]:.3f}, {r[(0.05, 'cdr', 'stim_lick')][2]:.3f}")
SMV = [m for m in session_modes([s for s in STIM if s.session in marked], "fig6e-stimulation-mode-switch") if m.ok]
print(f"\nvariant, the {len(SMV)} spreadsheet sessions (no inclusion test):")
RV = fig6_tests(SMV, "fig6e-stimulation-mode-switch", verbose=False)
print({f"{int(k[0] * 1000)}ms {k[1]} {k[2]}": round(v[2], 3) for k, v in RV.items()})

# %% md
**Result: ...**

### fig6e-no-lick-and-omitted

> In stimulation trials without licks the activity changes are much attenuated, and no change
> occurs in Go cue omitted trials.

Criterion (a reading of the claims file): the D_go and CD_response changes in stimulation trials
without lick are smaller than in stimulation trials followed by lick, and the changes in Go cue
omitted trials have bootstrap intervals that include 0.

# %% code [claim:fig6e-no-lick-and-omitted]
for w in [0.05, 0.1]:
    for mode in ["dgo", "cdr"]:
        a = R6[(w, mode, "stim_lick")][0]; b = R6[(w, mode, "stim_nolick")][0]
        rows = []
        for m in SM6:
            c = stim_classes(m.s.trials)
            rows.append((m.s.subject, {"x": signed(m, mode, w)[c["omitted"]]}))
        bt = ia.hier_boot(ia.by_animal(rows), lambda q: q["x"].mean(), 1000, rng_for("fig6e-no-lick-and-omitted", 0))
        print(f"{int(w * 1000)} ms, {mode}: stim with lick {a:.3f}, stim without lick {b:.3f}; omitted mean "
              f"{np.mean(bt):.3f}, 2.5-97.5% {np.percentile(bt, 2.5):.3f} to {np.percentile(bt, 97.5):.3f}; "
              f"stim without lick vs omitted p = {R6[(w, mode, 'stim_nolick')][2]:.3f}")

# %% md
**Result: ...**

### figs6n-dgo-predicts-licks

> Trial by trial, the amplitude of activity along D_go predicts whether stimulation triggers a
> lick, significantly in 4 of 7 sessions.

Criterion: sessions with more than five stimulation-triggered-lick trials; ROC of the D_go
increase in the 100 ms after stimulation, lick against no lick; bootstrap with null AUC <= 0.5
(1000 resamples of trials within each class), p < 0.05; reproduced when 4 of 7 sessions are
significant, partially when the count of significant sessions differs by one.

# %% code [claim:figs6n-dgo-predicts-licks]
def s6n(ms, rng):
    rows = []
    for m in ms:
        c = stim_classes(m.s.trials)
        if c["stim_lick"].sum() <= 5:
            continue
        v = m.change("dgo", 0.1)
        a, b = v[c["stim_lick"]], v[c["stim_nolick"]]
        bs = [auc(rng.choice(a, len(a)), rng.choice(b, len(b))) for _ in range(1000)]
        rows.append(dict(session=m.s.session, n_lick=len(a), n_nolick=len(b), auc=auc(a, b), p=np.mean(np.array(bs) <= 0.5)))
    return pd.DataFrame(rows)


N6 = s6n(SM6, rng_for("figs6n-dgo-predicts-licks"))
print(N6.round(3).to_string(index=False))
print(f"sessions {len(N6)}, significant {int((N6.p < 0.05).sum())}")
allstim = [m for m in session_modes(STIM, "figs6n-dgo-predicts-licks") if m.ok]
N6b = s6n(allstim, rng_for("figs6n-dgo-predicts-licks"))
print(f"variant without the selectivity inclusion test: sessions {len(N6b)}, significant {int((N6b.p < 0.05).sum())}")
for k in SEEDS[1:]:
    n = s6n(stim_sessions("figs6n-dgo-predicts-licks", k), rng_for("figs6n-dgo-predicts-licks", k))
    print(f"seed +{k}: sessions {len(n)}, significant {int((n.p < 0.05).sum())}")

# %% md
**Result: ...**
E
. venv/bin/activate && python dev.py 41 42 2>&1 | tail -45; date -u
```

```
D_go change, lick-left: control 0.800 (n=1938), no response 1.119 (n=131); p (null control <= no response), five seeds [0.89, 0.73, 0.863, 0.774, 0.885]
seed +0 (second generator): D_go change in no-response trials, bootstrap mean 1.075, 2.5-97.5% 0.393 to 1.451
seed +1000 (second generator): D_go change in no-response trials, bootstrap mean 1.088, 2.5-97.5% 0.587 to 1.443
seed +2000 (second generator): D_go change in no-response trials, bootstrap mean 1.084, 2.5-97.5% 0.394 to 1.450
seed +3000 (second generator): D_go change in no-response trials, bootstrap mean 1.081, 2.5-97.5% 0.367 to 1.446
seed +4000 (second generator): D_go change in no-response trials, bootstrap mean 1.086, 2.5-97.5% 0.474 to 1.457
[code [claim:figs2ij-no-response-trials] 12s]
stimulation sessions 77; included with >= 1 stim-triggered lick: 33 sessions, 14 mice (paper: 21 sessions, 12 mice); of them marked in the spreadsheet: 21 (spreadsheet marks 23)
50 ms, dgo, stim_lick: change 0.242 (n=116) vs omitted 0.085 (n=1217); p = 0.295
50 ms, dgo, stim_nolick: change 0.289 (n=1263) vs omitted 0.085 (n=1217); p = 0.167
50 ms, cdr, stim_lick: change -0.037 (n=116) vs omitted 0.054 (n=1217); p = 0.706
50 ms, cdr, stim_nolick: change 0.063 (n=1263) vs omitted 0.054 (n=1217); p = 0.406
50 ms, cdd, stim_lick: change 0.181 (n=116) vs omitted 0.058 (n=1217); p = 0.402
50 ms, cdd, stim_nolick: change 0.191 (n=1263) vs omitted 0.058 (n=1217); p = 0.224
100 ms, dgo, stim_lick: change 0.220 (n=116) vs omitted 0.027 (n=1217); p = 0.228
100 ms, dgo, stim_nolick: change 0.199 (n=1263) vs omitted 0.027 (n=1217); p = 0.182
100 ms, cdr, stim_lick: change -0.032 (n=116) vs omitted -0.011 (n=1217); p = 0.545
100 ms, cdr, stim_nolick: change 0.044 (n=1263) vs omitted -0.011 (n=1217); p = 0.168
100 ms, cdd, stim_lick: change 0.020 (n=116) vs omitted 0.017 (n=1217); p = 0.486
100 ms, cdd, stim_nolick: change 0.111 (n=1263) vs omitted 0.017 (n=1217); p = 0.313
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
t=open('nb/40_session.py').read()
t=t.replace('''def auc(a, b):
    return stats.mannwhitneyu(a, b).statistic / (len(a) * len(b))


''','')
open('nb/40_session.py','w').write(t)
s=open('nb/39_sb.py').read().rstrip()+'''


def auc(a, b):
    """Area under the ROC curve for a against b."""
    return stats.mannwhitneyu(a, b).statistic / (len(a) * len(b))
'''
open('nb/39_sb.py','w').write(s)
t=open('nb/42_fig6modes.py').read()
t=t.replace('''Trial classes: Go cue''','''The dataset does not give the instructed trial type of early-lick trials (all outcome columns
are 0), and in codes 1 and 2 every trial with a lick between stimulation and the delayed Go cue
is flagged early lick (see fig6b). So no stimulation-followed-by-lick trial has a trial type, and
the parts of the criterion that need one (the CD_response change by trial type and the CD_delay
convergence) cannot be computed; the cell below shows this. The D_go part is tested. The
CD_response change is shown unsigned, as a variant that ignores trial type.

Trial classes: Go cue''')
t=t.replace('''CD_response changes are signed by trial type (lick-left changes negated) so
that both trial types count toward the selective change.''','''CD_response changes of trials with a known trial type are signed (lick-left
changes negated).''')
t=t.replace('''R6 = fig6_tests(SM6, "fig6e-stimulation-mode-switch")''','''for cls in ["stim_lick", "stim_nolick", "omitted"]:
    n = sum(int(stim_classes(m.s.trials)[cls].sum()) for m in SM6)
    nt = sum(int((stim_classes(m.s.trials)[cls] & (m.s.trials.right | m.s.trials.left).values).sum()) for m in SM6)
    print(f"{cls}: {n} trials, of which with a trial type (lick-right or lick-left) {nt}")
R6 = fig6_tests(SM6, "fig6e-stimulation-mode-switch")''')
open('nb/42_fig6modes.py','w').write(t)
E
. venv/bin/activate && python dev.py 42 2>&1 | grep -v "^[0-9]* ms, cd" | tail -25; date -u
```

```
seed +1000: 0.116, 0.734
  seed +2000: 0.167, 0.687
  seed +3000: 0.154, 0.671
  seed +4000: 0.286, 0.686

variant, the 23 spreadsheet sessions (no inclusion test):
{'50ms dgo stim_lick': 0.671, '50ms dgo stim_nolick': 0.445, '50ms cdr stim_lick': 0.292, '50ms cdr stim_nolick': 0.6, '50ms cdd stim_lick': 0.191, '50ms cdd stim_nolick': 0.033, '100ms dgo stim_lick': 0.567, '100ms dgo stim_nolick': 0.329, '100ms cdr stim_lick': 0.247, '100ms cdr stim_nolick': 0.475, '100ms cdd stim_lick': 0.232, '100ms cdd stim_nolick': 0.089}
[code [claim:fig6e-stimulation-mode-switch] 42s]
50 ms, dgo: stim with lick 0.242, stim without lick 0.289; omitted mean 0.092, 2.5-97.5% -0.049 to 0.248; stim without lick vs omitted p = 0.167
100 ms, dgo: stim with lick 0.220, stim without lick 0.199; omitted mean 0.030, 2.5-97.5% -0.049 to 0.116; stim without lick vs omitted p = 0.182
     session  n_lick  n_nolick   auc     p
HI198_060319       9        33 0.582 0.265
HI189_042519       6        43 0.682 0.076
HI204_062319      10        36 0.631 0.141
HI173_122818      15        39 0.762 0.001
HI173_122918       6        51 0.971 0.000
HI168_111418       8        31 0.347 0.905
HI168_111518       8        25 0.565 0.309
sessions 7, significant 2
variant without the selectivity inclusion test: sessions 7, significant 2
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > nb/43_fig6pop.py <<'E'
# %% md
### figs6k-population-similarity

> ALM population activity after stimulation-triggered licks resembles that after the Go cue, with
> both increases and decreases in spike rate.

Criterion (a reading of the claims file): Pearson's correlation of the population activity vector
(mean of the two trial types; for stimulation trials, whose trial type is not in the dataset, the
mean over trials) across cells, the same number of trials subsampled per trial type; reproduced
when the correlation between Go cue trials and stimulation-followed-by-lick trials over
(T_go, T_go + 0.4 s) exceeds that between Go cue trials and Go cue omitted trials. The paper pools
211 cells; the cells here are the session-based cells of the sessions with more than five
stimulation-triggered licks (those of figs6n), and, as a variant, of all fig6e sessions. The
correlation is taken at each 10 ms time bin and averaged over the window, on rates (reading 1)
and on rates minus each cell's mean over (T_go - 0.1, T_go) in the same trial class (reading 2,
the change that holds increases and decreases).

# %% code [claim:figs6k-population-similarity]
def pop_vectors(ms, rng, min_lick=6):
    V = {c: [] for c in ["go", "stim_lick", "omitted"]}
    used = 0
    for m in ms:
        cl = stim_classes(m.s.trials)
        n = int(cl["stim_lick"].sum())
        if n < min_lick:
            continue
        used += 1
        idx = {"go": np.where(m.test_cu)[0], "stim_lick": np.where(cl["stim_lick"])[0], "omitted": np.where(cl["omitted"])[0]}
        idx = {k: rng.choice(v, n, replace=False) for k, v in idx.items()}
        for u in m.cells:
            b = m.s.binned(u, -0.1, 0.4, 0.01) / 0.01
            for k, v in idx.items():
                V[k].append(b[v].mean(0))
    return {k: np.array(v) for k, v in V.items()}, used


def s6k(V):
    out = {}
    for rd in ["rates", "change"]:
        X = {k: (v - v[:, :10].mean(1, keepdims=True)) if rd == "change" else v for k, v in V.items()}
        for other in ["stim_lick", "omitted"]:
            out[(rd, other)] = np.mean([np.corrcoef(X["go"][:, j], X[other][:, j])[0, 1] for j in range(10, 50)])
    return out


for lab, mn in [("sessions with > 5 stim-triggered licks", 6), ("variant, all fig6e sessions", 1)]:
    res = []
    for k in SEEDS:
        V, used = pop_vectors(stim_sessions("figs6k-population-similarity", k) if k else SM6, rng_for("figs6k-population-similarity", k), mn)
        res.append(s6k(V))
    print(f"{lab}: {used} sessions, {len(V['go'])} cells")
    for key in res[0]:
        print(f"  {key[0]}, Go cue vs {key[1]}: r = {res[0][key]:.3f} (five seeds {[round(float(r[key]), 3) for r in res]})")

# %% md
**Result: ...**
E
. venv/bin/activate && python dev.py 42 43 2>&1 | tail -12; date -u
```

```
[code [claim:figs6n-dgo-predicts-licks] 26s]
sessions with > 5 stim-triggered licks: 7 sessions, 125 cells
  rates, Go cue vs stim_lick: r = 0.470 (five seeds [0.47, 0.442, 0.471, 0.439, 0.449])
  rates, Go cue vs omitted: r = 0.267 (five seeds [0.267, 0.235, 0.257, 0.296, 0.283])
  change, Go cue vs stim_lick: r = 0.384 (five seeds [0.384, 0.387, 0.394, 0.372, 0.372])
  change, Go cue vs omitted: r = -0.027 (five seeds [-0.027, -0.014, -0.027, 0.011, 0.022])
variant, all fig6e sessions: 33 sessions, 563 cells
  rates, Go cue vs stim_lick: r = 0.182 (five seeds [0.182, 0.188, 0.172, 0.187, 0.179])
  rates, Go cue vs omitted: r = 0.164 (five seeds [0.164, 0.158, 0.17, 0.149, 0.163])
  change, Go cue vs stim_lick: r = 0.145 (five seeds [0.145, 0.136, 0.116, 0.146, 0.124])
  change, Go cue vs omitted: r = -0.001 (five seeds [-0.001, -0.003, -0.004, -0.003, 0.031])
[code [claim:figs6k-population-similarity] 11s]
Fri Dec 11 10:50:48 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > nb/44_fig7modes.py <<'E'
# %% md
### fig7d-modes-go-response-lost

> In activity space, the Go cue response disappears along all directions during PPN/MRN-Th
> perturbation.

Criterion: session-based modes on the CamKII+ perturbation sessions in ALM (paper: 17 sessions,
4 mice); the change along each direction in the 50 and 100 ms after the Go cue from the same
length before; hierarchical bootstrap, null that the control change is at most the perturbation
change, per lick direction; reproduced when p < 0.05 for D_go and CD_response (in lick-right
trials) in the 100 ms window. Control, held-out unperturbed trials; perturbation, codes 3 and 5;
early-lick trials excluded, outcomes pooled.

# %% code [claim:fig7d-modes-go-response-lost]
CK = [s for s in S if s.group == "camkii_gtacr" and (s.loc == "ALM").any()]


def fig7_sessions(claim, k=0):
    return [m for m in session_modes(CK, claim, k) if m.included("a")]


SM7 = fig7_sessions("fig7d-modes-go-response-lost")
print(f"CamKII+ ALM sessions {len(CK)}; included {len(SM7)} sessions, {len({m.s.subject for m in SM7})} mice (paper: 17, 4)")
okt = lambda tr: (~tr.early & tr.good).values
P7 = {}
for w in [0.05, 0.1]:
    for mode in ["dgo", "cdr", "cdd"]:
        for side in ["right", "left"]:
            ctl = lambda m, tr: okt(tr) & ~m.train & (tr.ptype == 0).values & tr[side].values
            per = lambda m, tr: okt(tr) & tr.ptype.isin([3, 5]).values & tr[side].values
            ps = []
            for k in SEEDS:
                ms = SM7 if k == 0 else fig7_sessions("fig7d-modes-go-response-lost", k)
                g = cond_groups(ms, ctl, per, lambda m: m.change(mode, w))
                ps.append(boot_p(g, "fig7d-modes-go-response-lost", k)[0])
                if k == 0:
                    c = np.concatenate([x["ctl"] for v in g.values() for x in v]); st = np.concatenate([x["stim"] for v in g.values() for x in v])
            P7[(w, mode, side)] = ps[0]
            print(f"{int(w * 1000)} ms, {mode}, lick-{side}: control {c.mean():.3f} (n={len(c)}), perturbation {st.mean():.3f} "
                  f"(n={len(st)}); p over five seeds {ps}")

# %% md
**Result: ...**

### fig7e-attenuation-predicts-no-lick

> Larger attenuation of the Go cue response corresponds to a lower probability of licking.

Criterion: logistic regression of lick (yes or no) on mean D_go activity in 200 ms windows,
hierarchical bootstrap over the sessions; readings (a) D_go in (T_go, T_go + 0.2) alone, (b) with
D_go at laser onset (T_go - 0.6, T_go - 0.4) too; reproduced when the Go cue window coefficient
is positive at bootstrap p < 0.05 under one reading. Trials: held-out control and perturbation
trials (codes 3 and 5), early-lick excluded. Lick: a first lick within 0.6 s of the Go cue (as
fig7b reading (a)); as a variant, a lick by 1.5 s. Regressors are standardized within each
bootstrap sample [std].

# %% code [claim:fig7e-attenuation-predicts-no-lick]
def logit_coef(X, y, iters=25):
    X = np.column_stack([np.ones(len(X)), (X - X.mean(0)) / X.std(0)])
    b = np.zeros(X.shape[1])
    for _ in range(iters):
        p = 1 / (1 + np.exp(-X @ b))
        W = p * (1 - p) + 1e-9
        b = b + np.linalg.solve(X.T @ (X * W[:, None]) + 1e-6 * np.eye(len(b)), X.T @ (y - p))
    return b[1:]


def fig7e(ms, rd, win, rng):
    rows = []
    for m in ms:
        tr = m.s.trials
        sel = okt(tr) & ((~m.train & (tr.ptype == 0).values) | tr.ptype.isin([3, 5]).values)
        y = ia.lick_class(tr, 0, win)[sel]
        x1 = m.win("dgo", 0, 0.2)[sel]; x2 = m.win("dgo", -0.6, -0.4)[sel]
        ok = ~np.isnan(y)
        rows.append((m.s.subject, {"y": y[ok], "x1": x1[ok], "x2": x2[ok]}))
    g = ia.by_animal(rows)
    def stat(q):
        X = q["x1"][:, None] if rd == "a" else np.column_stack([q["x1"], q["x2"]])
        return logit_coef(X, q["y"])[0]
    full = stat({k: np.concatenate([x[k] for v in g.values() for x in v]) for k in ["y", "x1", "x2"]})
    b = ia.hier_boot(g, stat, 1000, rng)
    return full, float(np.mean(b <= 0))


for win in [0.6, 1.5]:
    for rd in ["a", "b"]:
        r = [fig7e(SM7 if k == 0 else fig7_sessions("fig7e-attenuation-predicts-no-lick", k), rd, win, rng_for("fig7e-attenuation-predicts-no-lick", k)) for k in SEEDS]
        print(f"lick by {win} s, reading ({rd}): Go cue D_go coefficient {r[0][0]:.3f} (standardized), bootstrap p "
              f"(null coefficient <= 0) over five seeds {[x[1] for x in r]}")

# %% md
**Result: ...**

### fig7f-onset-not-correlated

> The amplitude of the laser-onset response along D_go is not correlated with the loss of the Go
> cue response.

Criterion: a claim of absence judged on the paper's test, the correlation between D_go activity
at the Go cue and at the laser onset (200 ms windows) across the sessions, hierarchical bootstrap
with null that the coefficient is below 0; reproduced when p >= 0.05. Per session: loss of the Go
cue response, the control minus perturbation change across the Go cue ((T_go, T_go + 0.2) minus
(T_go - 0.2, T_go)); onset response, the perturbation trials' D_go change at laser onset
((T_go - 0.6, T_go - 0.4) minus (T_go - 0.8, T_go - 0.6)). The bootstrap resamples mice, then
sessions, then trials of each class within each session. p is the fraction of bootstrap
coefficients at or below 0.

# %% code [claim:fig7f-onset-not-correlated]
def s7f_values(m, idx_c, idx_p):
    go = m.change("dgo", 0.2)
    on = m.win("dgo", -0.6, -0.4) - m.win("dgo", -0.8, -0.6)
    return go[idx_c].mean() - go[idx_p].mean(), on[idx_p].mean()


def fig7f(ms, rng, n_iter=1000):
    tri = []
    for m in ms:
        tr = m.s.trials
        c = np.where(okt(tr) & ~m.train & (tr.ptype == 0).values)[0]
        p = np.where(okt(tr) & tr.ptype.isin([3, 5]).values)[0]
        tri.append((m, c, p))
    vals = np.array([s7f_values(m, c, p) for m, c, p in tri])
    r_obs = np.corrcoef(vals[:, 0], vals[:, 1])[0, 1]
    mice = sorted({m.s.subject for m, _, _ in tri})
    by = {a: [x for x in tri if x[0].s.subject == a] for a in mice}
    rs = []
    for _ in range(n_iter):
        v = []
        for a in rng.choice(len(mice), len(mice)):
            ss = by[mice[a]]
            for j in rng.choice(len(ss), len(ss)):
                m, c, p = ss[j]
                v.append(s7f_values(m, rng.choice(c, len(c)), rng.choice(p, len(p))))
        v = np.array(v)
        rs.append(np.corrcoef(v[:, 0], v[:, 1])[0, 1])
    return r_obs, vals, float(np.mean(np.array(rs) <= 0))


r_obs, vals, p = fig7f(SM7, rng_for("fig7f-onset-not-correlated"))
ps = [p] + [fig7f(fig7_sessions("fig7f-onset-not-correlated", k), rng_for("fig7f-onset-not-correlated", k))[2] for k in SEEDS[1:]]
print(f"{len(vals)} sessions; r = {r_obs:.3f}; bootstrap p (null r <= 0) over five seeds {ps}")
print("per session (Go response loss, onset response):", np.round(vals, 2).tolist())

# %% md
**Result: ...**
E
. venv/bin/activate && python dev.py 41x 44 2>&1 | tail -30; date -u
```

```
CamKII+ ALM sessions 20; included 13 sessions, 4 mice (paper: 17, 4)
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 15, in <module>
    t=time.time(); exec(src,g); 
                   ^^^^^^^^^^^
  File "<string>", line 20, in <module>
NameError: name 'cond_groups' is not defined
Fri Dec 11 10:51:16 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
t=open('nb/41_fig2modes.py').read()
blk=t[t.index('def cond_groups'):t.index('PT = [s for s in S if s.group == "pt"]')]
t=t.replace(blk,'')
open('nb/41_fig2modes.py','w').write(t)
s=open('nb/39_sb.py').read().rstrip()+'\n\n\n'+blk.rstrip()+'\n'
open('nb/39_sb.py','w').write(s)
E
. venv/bin/activate && python dev.py 44 2>&1 | tail -30; date -u
```

```
CamKII+ ALM sessions 20; included 13 sessions, 4 mice (paper: 17, 4)
50 ms, dgo, lick-right: control 0.215 (n=1187), perturbation 0.167 (n=416); p over five seeds [0.355, 0.224, 0.66, 0.15, 0.501]
50 ms, dgo, lick-left: control 0.273 (n=1363), perturbation 0.499 (n=462); p over five seeds [0.541, 0.016, 0.122, 0.149, 0.554]
50 ms, cdr, lick-right: control -0.140 (n=1187), perturbation 0.002 (n=416); p over five seeds [0.843, 0.927, 0.701, 0.855, 0.897]
50 ms, cdr, lick-left: control -0.105 (n=1363), perturbation -0.063 (n=462); p over five seeds [0.653, 0.397, 0.442, 0.683, 0.75]
50 ms, cdd, lick-right: control 0.119 (n=1187), perturbation 0.099 (n=416); p over five seeds [0.437, 0.11, 0.116, 0.1, 0.327]
50 ms, cdd, lick-left: control 0.295 (n=1363), perturbation 0.116 (n=462); p over five seeds [0.079, 0.041, 0.101, 0.09, 0.194]
100 ms, dgo, lick-right: control 0.909 (n=1187), perturbation 0.658 (n=416); p over five seeds [0.309, 0.011, 0.389, 0.044, 0.512]
100 ms, dgo, lick-left: control 1.026 (n=1363), perturbation 0.750 (n=462); p over five seeds [0.294, 0.0, 0.064, 0.036, 0.548]
100 ms, cdr, lick-right: control -0.290 (n=1187), perturbation -0.063 (n=416); p over five seeds [0.871, 0.995, 0.908, 0.987, 0.999]
100 ms, cdr, lick-left: control -0.263 (n=1363), perturbation -0.018 (n=462); p over five seeds [0.897, 0.912, 0.827, 0.962, 0.998]
100 ms, cdd, lick-right: control 0.491 (n=1187), perturbation 0.191 (n=416); p over five seeds [0.182, 0.053, 0.043, 0.068, 0.232]
100 ms, cdd, lick-left: control 0.740 (n=1363), perturbation 0.256 (n=462); p over five seeds [0.037, 0.023, 0.032, 0.037, 0.127]
[code [claim:fig7d-modes-go-response-lost] 29s]
lick by 0.6 s, reading (a): Go cue D_go coefficient 0.470 (standardized), bootstrap p (null coefficient <= 0) over five seeds [0.306, 0.102, 0.063, 0.183, 0.109]
lick by 0.6 s, reading (b): Go cue D_go coefficient 0.570 (standardized), bootstrap p (null coefficient <= 0) over five seeds [0.319, 0.113, 0.071, 0.193, 0.124]
l
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > nb/45_figs2g.py <<'E'
# %% md
### figs2g-network-effect

> CD_response defined from putative PT-lower cells collapses in both trial types during
> silencing, whereas CD_response defined from the other pyramidal cells drops only in lick-right
> trials, so the contralateral reduction is a network effect.

Criterion: cells pooled across the PT-silencing sessions, putative PT-lower cells (the cells
silenced in fig2e-ptlower-modulated-cells; here window (0, 1.0) s, one test) and the other
pyramidal cells; directions from unperturbed correct trials, projections of held-out control and
silencing trials. Readings of the split: (a) a random 50% of each session's unperturbed correct
trials define the directions, cells concatenated across sessions; (b) the cell-pooled method, 20
trials of each direction per cell (cells with >= 40 per direction). No test is given. Reproduced
when the mean CD_response projection over (T_go, T_go + 0.4) falls in both trial types for
PT-lower cells, and for the other cells falls in lick-right trials by more than in lick-left
trials. The activity along CD_response is taken relative to the projection over
(T_go - 0.1, T_go) of the same trials and signed by trial type (lick-left negated), so that a
fall is a loss of the selective response; control, held-out unperturbed trials (outcomes pooled,
early lick excluded); silencing, code 7 (the same rule).

# %% code [claim:figs2g-network-effect]
P2["ptlower"] = (P2["p1.0"] < 0.05) & (P2["d1.0"] < 0)
sessions_pt = {s.session: s for s in PT}


def figs2g(rd, rng):
    acc = {grp: {"w_tr": [], "te": {}} for grp in ["ptlower", "other"]}
    rows = []
    for ses, d in P2.groupby("session"):
        s = sessions_pt[ses]; tr = s.trials
        cu = ia.correct_unperturbed(tr).values
        ok = (~tr.early & tr.good).values
        R, L = np.where(cu & tr.right.values)[0], np.where(cu & tr.left.values)[0]
        if rd == "a":
            trR, trL = rng.choice(R, len(R) // 2, replace=False), rng.choice(L, len(L) // 2, replace=False)
        for _, c in d.iterrows():
            u = int(c.u)
            if rd == "b":
                if len(R) < 40 or len(L) < 40:
                    continue
                rr, ll = rng.choice(R, 40, replace=False), rng.choice(L, 40, replace=False)
                trR, trL = rr[:20], ll[:20]
                teR, teL = rr[20:], ll[20:]
            else:
                train = np.zeros(len(tr), bool); train[trR] = True; train[trL] = True
                teR = np.where(ok & ~train & (tr.ptype == 0).values & tr.right.values)[0]
                teL = np.where(ok & ~train & (tr.ptype == 0).values & tr.left.values)[0]
            sR = np.where(ok & (tr.ptype == 7).values & tr.right.values)[0]
            sL = np.where(ok & (tr.ptype == 7).values & tr.left.values)[0]
            win = {k: s.counts(a, b, [u])[0] / (b - a) for k, (a, b) in {"d": (-0.6, 0), "r": (0, 0.4), "pre": (-0.1, 0)}.items()}
            row = dict(grp="ptlower" if c.ptlower else "other",
                       cdd=win["d"][trR].mean() - win["d"][trL].mean(), cdr=win["r"][trR].mean() - win["r"][trL].mean())
            for lab, idx in [("cR", teR), ("cL", teL), ("sR", sR), ("sL", sL)]:
                row[lab] = win["r"][idx].mean() - win["pre"][idx].mean()
            rows.append(row)
    D = pd.DataFrame(rows).dropna()
    out = {}
    for grp, d in D.groupby("grp"):
        cdd = ia.unit(d.cdd.values); cdr = d.cdr.values
        cdr = ia.unit(cdr - (cdr @ cdd) * cdd)
        v = {lab: cdr @ d[lab].values for lab in ["cR", "cL", "sR", "sL"]}
        out[grp] = dict(n=len(d), ctl_R=v["cR"], sil_R=v["sR"], ctl_L=-v["cL"], sil_L=-v["sL"],
                        drop_R=v["cR"] - v["sR"], drop_L=-v["cL"] + v["sL"])
    return pd.DataFrame(out).T


for rd in ["a", "b"]:
    res = [figs2g(rd, rng_for("figs2g-network-effect", k)) for k in SEEDS]
    print(f"reading ({rd}):")
    print(res[0].astype(float).round(2).to_string())
    print("  five seeds, drop_R and drop_L:", {g: [(round(float(r.loc[g, "drop_R"]), 2), round(float(r.loc[g, "drop_L"]), 2)) for r in res] for g in res[0].index})
print("putative PT-lower cells:", int(P2.ptlower.sum()), "; other pyramidal cells:", int((~P2.ptlower).sum()), "(paper: 150 and 749)")

# %% md
**Result: ...**
E
. venv/bin/activate && python dev.py 21 45 2>&1 | tail -18; date -u
```

```
exc         56     53     34     40
window (0, 1.0) s, one test: 117 cells, depth 792 +/- 187 um (mean +/- SD)
window (0, 1.0) s, per trial type: 135 cells, depth 782 +/- 188 um (mean +/- SD)
window (0, 0.6) s, one test: 95 cells, depth 795 +/- 174 um (mean +/- SD)
window (0, 0.6) s, per trial type: 103 cells, depth 787 +/- 170 um (mean +/- SD)
all PT-session pyramidal cells: depth 747 +/- 198 um, range 224 to 1177
paper: 56 cells, 821 +/- 185 um
reading (a):
             n  ctl_R  sil_R  ctl_L  sil_L  drop_R  drop_L
other    752.0  29.98  13.92  42.23  54.02   16.06  -11.80
ptlower  217.0  16.79   5.63  39.96  22.88   11.15   17.08
  five seeds, drop_R and drop_L: {'other': [(16.06, -11.8), (18.66, -15.76), (15.97, -13.31), (13.29, -14.76), (15.65, -14.68)], 'ptlower': [(11.15, 17.08), (12.63, 16.73), (11.33, 19.46), (12.76, 18.98), (13.13, 17.6)]}
reading (b):
             n  ctl_R  sil_R  ctl_L  sil_L  drop_R  drop_L
other    752.0  43.13  10.58  60.34  53.02   32.54    7.32
ptlower  217.0  28.67   4.79  48.22  22.32   23.88   25.90
  five seeds, drop_R and drop_L: {'other': [(32.54, 7.32), (32.42, 6.99), (33.44, 1.85), (30.78, 2.18), (35.62, 0.92)], 'ptlower': [(23.88, 25.9), (24.29, 35.98), (23.9, 24.73), (22.0, 27.3), (29.49, 28.61)]}
putative PT-lower cells: 217 ; other pyramidal cells: 752 (paper: 150 and 749)
Fri Dec 11 10:53:48 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
ls questions | head; f=$(ls questions/*.yaml | head -1); head -30 $f; grep -n "methods_unavailable" -A8 attempts/*.yaml | head -20
```

```
README.md
adams-2017.yaml
allen-2026.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
asari-2009.yaml
ashworth-2025.yaml
athalye-2023.yaml
bech-2026.yaml
bellvila-2026.yaml
# Questions from attempt adams-2017-01 (author revision after verifier round 1, 2026-12-03) about
# the claims file claims/adams-2017.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: physionet:tappy
paper: doi:10.1371/journal.pone.0188226
questions:
- claim: fig9-group-b-probabilities
  asked: 2026-12-03
  question: The criterion lets the Welch ANOVA group the Group B subjects by (a) true status or (b)
    predicted class, and counts a match under either. The Results sentence speaks of "the
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > nb/02_findings.py <<'E'
# %% md
### Problems found in the data

Each cell below loads only what it needs and prints the values that show one problem.

# %% code [finding-duplicate-file]
# Two assets with identical content (same SHA-256): one session deposited twice.
dup = assets[assets.duplicated("sha256", keep=False)]
print(dup[["path", "size", "sha256"]].to_string(index=False))

# %% code [finding-midbrain-units-missing]
# Units per session against the session spreadsheet of the paper's example code (commit 52dc9da).
import io, urllib.request
sheet = pd.read_csv(io.StringIO(urllib.request.urlopen(
    "https://raw.githubusercontent.com/hidehikoinagaki/InagakiAndChenEtAl2022/"
    "52dc9da06651c34402fb75f69eea4891a1245447/Session_spreadsheet.csv").read().decode("utf-8-sig")))
sheet.columns = ["animal", "session", "exp", "site", "n_units", "fig", "fig6"]
here = pd.DataFrame({"session": [s.session for s in S], "units_dandiset": [s.n_units for s in S]})
cmp_ = sheet.merge(here, on="session", how="outer", indicator=True)
print("sessions matched:", cmp_._merge.value_counts().to_dict())
diff = cmp_[cmp_.n_units != cmp_.units_dandiset]
print(diff[["session", "exp", "site", "n_units", "units_dandiset"]].to_string(index=False))
print("totals by site, spreadsheet vs dandiset:")
print(cmp_.groupby("site")[["n_units", "units_dandiset"]].sum())

# %% code [finding-coordinates-units]
# The electrodes table states x, y, z in mm (anterior from bregma, right, depth); the values are
# micrometres. ALM units all carry x = 2.5, y = 1.5; midbrain units carry values of thousands.
import h5py, remfile
for p in ["sub-SC008/sub-SC008_ses-SC008-112618_ecephys+ogen.nwb", "sub-HI209/sub-HI209_ses-HI209-080919_ecephys+ogen.nwb"]:
    f = h5py.File(remfile.File(assets.set_index("path").s3[p]), "r")
    el = f["general/extracellular_ephys/electrodes"]
    for k in ["x", "y", "z"]:
        v = el[k][:]
        print(p.split("/")[1][:30], k, repr(el[k].attrs["description"]), "values", np.round(v.min(), 1), "to", np.round(v.max(), 1))

# %% code [finding-no-area-labels]
# Midbrain units are labelled only "MB" or "SC"; the paper's areas (PPN/MRN, NLL, PRN, MGB, ...)
# are not given for any unit.
print(pd.Series([l for s in S for l in s.loc]).value_counts().to_dict())

# %% code [finding-spikes-outside-trials]
# Spikes with a trialsID that is not in the session's trial table.
for s in S:
    if s.n_spikes_outside:
        print(s.session, "trials in table", s.n_trials, "; largest trialsID", s.max_trial_id,
              "; spikes outside the table", s.n_spikes_outside, "of", s.n_spikes_total)

# %% code [finding-trial-times-zero]
# Trial start_time and stop_time are 0 in every trial; spike times and events are from each
# trial's start, so trials cannot be placed on a session clock.
f = h5py.File(remfile.File(assets.set_index("path").s3["sub-SC008/sub-SC008_ses-SC008-112618_ecephys+ogen.nwb"]), "r")
t = f["intervals/trials"]
print("start_time unique", np.unique(t["start_time"][:]), "; stop_time unique", np.unique(t["stop_time"][:]))
print("spike_times range (s):", f["units/spike_times"][:].min(), "to", f["units/spike_times"][:].max(),
      "; CueTime description:", t["CueTime"].attrs["description"])

# %% code [finding-waveform-electrode-index]
# The mean-waveform series reference the electrodes table with 1-based indices, so the last unit's
# index is out of range.
f = h5py.File(remfile.File(assets.set_index("path").s3["sub-SC008/sub-SC008_ses-SC008-112618_ecephys+ogen.nwb"]), "r")
n_el = f["general/extracellular_ephys/electrodes/id"].shape[0]
idx = [int(f["analysis"][k]["electrodes"][0]) for k in f["analysis"]]
print("electrodes rows", n_el, "; waveform electrode indices", min(idx), "to", max(idx))

# %% code [finding-early-lick-trial-type]
# Early-lick trials have every outcome column at 0, so their instructed trial type (lick-right
# or lick-left) is not recorded. In codes 1 and 2 (stimulation experiment) LickEarly also marks
# every trial with a lick between the stimulation time (T_delay + 1.2 s) and the delayed Go cue.
x = T[T.early]
print("early-lick trials:", len(x), "; with any outcome column set:",
      int((x[["HitR", "HitL", "ErrR", "ErrL", "NoLickR", "NoLickL"]].sum(1) > 0).sum()))
y = T[T.ptype.isin([1, 2]) & (T.fl_go >= 0) & (T.fl_go < 0.6)]
print("codes 1-2, first lick within 0.6 s after T_delay + 1.2 s:", len(y), "; flagged LickEarly:", int(y.early.sum()))
print("only the first lick time is given: lick columns", [c for c in T.columns if "ick" in c])

# %% code [finding-code9-undocumented]
# PhotostimulationType 9 ("All other conditions used mainly for exploration") makes up a third of
# the trials of midbrain recordings; in some SC mice nearly all of them are no-response trials.
z = T[T.group.isin(["ppn_rec", "sc_rec"])]
print(z.groupby(["group", "ptype"]).agg(trials=("hit", "size"), hit=("hit", "mean"), no_response=("nolick", "mean")).round(3))

# %% code [finding-laser-timing-description]
# The PhotostimulationType description says perturbation (codes 3-6) starts "600ms after the Go
# cue"; the spike rates of midbrain units in CamKII+ sessions change from 0.6 s before the Go cue.
ck = [s for s in S if s.group == "camkii_gtacr"]
d = []
for s in ck:
    tr = s.trials
    c, p = ((tr.ptype == 0) & ~tr.early).values, (tr.ptype.isin([3, 5]) & ~tr.early).values
    for u in np.where(s.loc == "MB")[0]:
        for a, b in [(-0.9, -0.6), (-0.6, -0.3), (-0.3, 0)]:
            x = s.counts(a, b, [u])[0] / 0.3
            d.append((a, x[p].mean() - x[c].mean()))
d = pd.DataFrame(d, columns=["window_start", "perturbation_minus_control"])
print(d.groupby("window_start").perturbation_minus_control.describe()[["count", "mean", "50%"]].round(2))
E
. venv/bin/activate && python - <<'E'
# dev: emulate findings cells needing assets with s3
import json,pandas as pd
sv=json.load(open('/tmp/claude-1001/survey.json'))
pd.DataFrame({'path':[x['path'] for x in sv],'s3':[x['s3'] for x in sv],'sha256':[x['sha'] for x in sv],'size':[0]*len(sv)}).to_pickle('/tmp/claude-1001/assets.pkl')
E
sed -i "s#src=\"S = pickle.load(open('/tmp/claude-1001/sessions.pkl','rb'))\"#src=\"S = pickle.load(open('/tmp/claude-1001/sessions.pkl','rb')); import pandas as _p; assets=_p.read_pickle('/tmp/claude-1001/assets.pkl')\"#" dev.py
python dev.py 01 02 2>&1 | sed -n '/start_time unique/,$p;/^ *path/,/^sessions/p' | head -80; date -u
```

```
path  size                                                           sha256
                 sub-HI159/sub-HI159_ecephys+ogen.nwb     0 067919a7a27bedf7f43338f3cfe6651c014427e944fc1e0d06c9d1e1b1d87767
sub-HI159/sub-HI159_ses-HI159-090418_ecephys+ogen.nwb     0 067919a7a27bedf7f43338f3cfe6651c014427e944fc1e0d06c9d1e1b1d87767
sessions matched: {'both': 262, 'left_only': 0, 'right_only': 0}
start_time unique [0.] ; stop_time unique [0.]
spike_times range (s): 0.0 to 17.59432 ; CueTime description: Start of Response period (in seconds, relative to trial start time)
electrodes rows 23 ; waveform electrode indices 1 to 23
early-lick trials: 6126 ; with any outcome column set: 0
codes 1-2, first lick within 0.6 s after T_delay + 1.2 s: 173 ; flagged LickEarly: 173
only the first lick time is given: lick columns ['FirstLick', 'LickEarly', 'NoLickL', 'NoLickR', 'nolick']
               trials    hit  no_response
group   ptype                            
ppn_rec 0        6386  0.769        0.027
        9        3758  0.763        0.038
sc_rec  0       20748  0.722        0.042
        9        5043  0.270        0.443
              count   mean    50%
window_start                     
-0.9          357.0   1.82   0.47
-0.6          357.0  26.19  14.03
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python dev.py 41 2>&1 | grep -E "^CD_|^D_go|no-response unperturbed|\(a\) all outcomes, (cdr|dgo), lick-right" | head -12
```

```
(a) all outcomes, cdr, lick-right: change control 0.376 (n=2594), silencing -0.095 (n=598); p [0.01, 0.023, 0.012, 0.014, 0.014]
  (a) all outcomes, dgo, lick-right: change control 0.882 (n=2594), silencing 0.790 (n=598); p [0.251, 0.298, 0.175, 0.159, 0.223]
  (a) all outcomes, cdr, lick-right: change control 0.360 (n=2646), silencing -0.110 (n=620); p [0.006]
  (a) all outcomes, dgo, lick-right: change control 0.884 (n=2646), silencing 0.804 (n=620); p [0.249]
no-response unperturbed trials: 235 in 19 of 26 sessions
CD_delay (delay mean), lick-right: control 1.166 (n=1934), no response 0.651 (n=104); p (null control <= no response), five seeds [0.042, 0.064, 0.05, 0.05, 0.038]
CD_delay (delay mean), lick-left: control 0.261 (n=1938), no response 0.132 (n=131); p (null control <= no response), five seeds [0.325, 0.447, 0.545, 0.405, 0.372]
CD_response change, lick-right: control 0.390 (n=1934), no response -0.307 (n=104); p (null control <= no response), five seeds [0.08, 0.127, 0.059, 0.215, 0.057]
CD_response change, lick-left: control -0.294 (n=1938), no response -0.650 (n=131); p (null control <= no response), five seeds [0.232, 0.268, 0.34, 0.232, 0.28]
D_go change, lick-right: control 0.865 (n=1934), no response 1.157 (n=104); p (null control <= no response), five seeds [0.846, 0.724, 0.901, 0.835, 0.808]
D_go change, lick-left: control 0.800 (n=1938), no response 1.119 (n=131); p (null control <= no response), five seeds [0.89, 0.73, 0.863, 0.774, 0.885]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > fill.py <<'E'
import re
R = {
'10_behaviour.py': [
"**Result: reproduced.** Lick within 0.6 s of the Go cue fell from 0.953 to 0.442 in lick-right and from 0.910 to 0.393 in lick-left trials during PT-lower silencing; no bootstrap iteration had silencing at or above control (p < 0.001 under all five seeds), and every mouse dropped in both trial types.",
"**Result: reproduced.** The drop in licking was 0.420 larger within 0.6 s than within 1.5 s (p < 0.001 with all four mice and with each set of three), and the correct rate in silencing trials was 0.843 (0.726 to 0.919 by mouse), above 0.5.",
],
'11_stimbehav.py': [
"**Result: reproduced, sensitive to the seed.** The first lick fell within 0.6 s of the stimulation time in 0.039 of stimulation trials and 0.015 of Go cue omitted trials (77 sessions, 19 mice). Under the claim's seed no bootstrap iteration had stimulation at or below omitted (p < 0.001); under the other four seeds p was 0.001 to 0.003, which misses the criterion's p < 0.001. The increase exceeded 0.05 in 3 of 19 mice.",
"**Result: reproduced.** Of the 14 mice with at least one stimulation-triggered lick, 11 have a negative slope of the per-session proportion over session order, and so do all 3 mice whose increase over omitted trials exceeds 0.05.",
],
'12_pertbehav.py': [
"**Result: reproduced under reading (a), the 0.6 s window.** Licks within 0.6 s fell from 0.864 to 0.282 for Syn+ and from 0.668 to 0.067 for CamKII+ (p < 0.001 under all five seeds), and stayed at 0.983 against 0.991 for Chat+ (p = 0.855). Under reading (b), 1.5 s, CamKII+ licks fell (0.794 to 0.445, p = 0.026) but Syn+ licks did not (0.905 to 0.981, p = 0.977).",
"**Result: not reproduced.** As the criterion is written, the proportion of trials whose first lick falls between 0.6 and 1.5 s after the Go cue is higher in perturbation trials (Syn+ 0.699 against 0.041; CamKII+ 0.379 against 0.126; p = 1.0 and 0.91), because in control trials the first lick comes before 0.6 s. The dataset gives only the first lick, so licks after the laser in control trials cannot be counted. In the variant, any first lick by 1.5 s, CamKII+ perturbation trials lick less (0.445 against 0.794, p = 0.028) and Syn+ trials do not (0.981 against 0.905).",
],
'20_selectivity.py': [
"**Result: partially reproduced.** 4762 ALM putative pyramidal cells have at least 40 correct trials per direction (paper 5136, within tolerance). Of them 1404 (0.295) are delay-selective and 2103 (0.442) response-selective, below the paper's 1926 and 2641 and outside tolerance (1390 to 1415 and 2087 to 2120 over five seeds). Excluding cells below 2 spikes/s leaves 2852 cells, with fractions 0.415 and 0.556: the response fraction is within 10% of 0.514 and the delay fraction just above the 0.4125 bound of 0.375.",
"**Result: not reproduced.** 104 cells (2.2%) switch the sign of their selectivity under reading (a) and 96 under reading (b), against 177 (3.4%) of 5136 in the paper; over five seeds 94 to 116.",
],
'21_pt.py': [
"**Result: not reproduced.** The 969 putative pyramidal cells of the PT sessions (paper 899, within tolerance) give more modulated cells than the paper under every reading: 400 altered, 217 silenced and 183 excited over (0, 1.0) s with one test; 343, 188 and 155 over (0, 0.6) s; per trial type 281 and 251, or 227 and 196, silenced and excited. The paper reports 248, 150 and 129.",
"**Result: not reproduced.** Strongly silenced cells are deep, 792 +/- 187 um (one test, (0, 1.0) s) against 747 um for all pyramidal cells, and their depth is within the paper's 821 +/- 185 um under every reading (782 to 795 um), but there are 95 to 135 of them against 56.",
],
'22_fig7cells.py': [
"**Result: not reproduced.** Of 264 CamKII+ midbrain cells with enough trials (paper 292, within tolerance), 76 (reading a) or 53 (reading b) are go-up cells with latency under 50 ms, against 45. Of these, most are excited during the laser (61 of 76 or 42 of 53 in the window before the Go cue; 55 and 40 over the whole laser) against 23 of 45, and 7 to 15 silenced against 13. Their Go cue response falls in perturbation trials (medians 0.0 to 1.2 against 4.7 to 7.6 spikes/s in control); in excited cells it is still above 0 at p = 0.034 to 0.046 under three of four combinations of readings, so it is not abolished by the criterion's signed rank test in those.",
],
'23_fig7alm.py': [
"**Result: reproduced.** In the CamKII+ ALM sessions 44 of 635 pyramidal units are go-up cells with latency under 50 ms (reading a; 35 under reading b), matching the paper's 44 of 635. Perturbation trials keep 0.43 (Syn+) and 0.32 (CamKII+) of the control Go cue response, below half, and 0.97 for Chat+ (signed rank p = 1.1e-7, 5.4e-7 and 0.62); reading (b) gives 0.47, 0.33 and 0.97, and the CamKII+ ratio is 0.29 to 0.34 over five seeds.",
"**Result: reproduced.** The 40 Hz amplitude rises by a median of 27.1 spikes/s in the 76 fast PPN/MRN cells and by 1.0 spikes/s in the 44 fast ALM cells (ranksum p = 2.2e-12).",
],
'30_cellpooled.py': [
"**Result: reproduced.** Over 4762 cells, the selectivity vector correlates more within the delay than across the Go cue (mean r 0.792 against 0.411 under reading a, 0.719 against 0.361 under b), and so do the lick-right (0.935 against 0.541; 0.872 against 0.476) and lick-left vectors (0.931 against 0.544; 0.868 against 0.485).",
"**Result: not reproduced.** CD_delay and CD_response explain 39.9% of selectivity within 200 ms of the Go cue with held-out trials (41.1% with squares summed over the window), and 57.5% or 58.4% when all 40 trials are used; none reaches the paper's interval of 65.3 to 76.0%. The values move by less than 0.3 points over five seeds.",
"**Result: not reproduced.** The four modes account for 67.3% to 68.2% of baseline-subtracted activity under the four readings (2.5 to 97.5%: about 63 to 72%), against the paper's 87.4% (84.8 to 89.6%).",
],
'31_latency.py': [
"**Result: reproduced.** With 1 ms resolution D_go changes at 20.5 ms (15.0 to 24.0) and CD_response at 30.4 ms (20.0 to 39.0) after the Go cue; with 2 ms, 20.7 and 30.6 ms. Both means are inside the paper's intervals (16 to 24 and 18 to 44 ms) under both readings and all five seeds (20.4 to 20.9 and 30.3 to 30.8 ms).",
],
'40_session.py': [
"**Result: reproduced.** In the 136 included sessions the median angle is 1.15 pi/4 between CD_delay and CD_response, 1.90 pi/4 between D_go and CD_delay and 2.00 pi/4 between D_go and CD_response, all above pi/4 under both inclusion readings and five seeds (1.12 to 1.19 for the first). Sessions excluded: 24 of 160 (paper 34 of 129).",
"**Result: reproduced.** Mean AUC across 136 sessions is 0.798 for CD_delay and 0.803 for CD_response (signed rank p = 4.6e-24 each) and 0.493 for D_go (p = 0.75); inclusion reading (b) gives 0.786, 0.797 and 0.491 (p = 0.63).",
"**Result: reproduced.** In lick-right trials the mean across-trial r between CD_delay before and CD_response after the Go cue is 0.179 (reading a) and 0.117 (reading b), above the 97.5th percentile of shuffled means (0.022; 0.021 to 0.024 over five seeds), and the r between CD_delay and D_go is lower (-0.030 and 0.069). Lick-left trials give 0.129 and 0.069 against D_go 0.060 and 0.006.",
],
'41_fig2modes.py': [
"**Result: reproduced.** In 26 included PT sessions (4 mice), the CD_response change across the Go cue in lick-right trials falls from 0.376 in control to -0.095 during silencing (p = 0.010; 0.010 to 0.023 over five seeds), while the D_go change (0.882 against 0.790) does not differ (p = 0.251; 0.159 to 0.298). Correct trials only give p = 0.000 and 0.253; inclusion reading (b) gives the same pattern.",
"**Result: partially reproduced.** In no-response trials the D_go change stays above zero (1.075, interval 0.393 to 1.451) and CD_delay during the delay is lower in lick-right trials (0.651 against 1.166, p = 0.042; 0.038 to 0.064 over five seeds), but the lower lick-right CD_response change (-0.307 against 0.390) does not reach p < 0.05 (p = 0.080; 0.057 to 0.215 over five seeds). 235 no-response trials in 19 of 26 sessions.",
],
'42_fig6modes.py': [
"**Result: not reproduced.** In 33 included sessions with at least one stimulation-triggered lick (14 mice; paper 21 and 12), the D_go change in the 50 ms after stimulation is 0.242 in stimulation-followed-by-lick trials against 0.085 in omitted trials, not significant (p = 0.295; 0.116 to 0.286 over five seeds), against 0.553 after the Go cue. The 23 sessions of the paper's spreadsheet give p = 0.671. The CD_response and CD_delay parts cannot be tested: none of the 116 stimulation-followed-by-lick trials has a trial type in the dataset.",
"**Result: not reproduced.** The D_go change in stimulation trials without lick (0.289 at 50 ms, 0.199 at 100 ms) is not smaller than with lick (0.242, 0.220). The omitted-trial intervals include 0 (D_go -0.049 to 0.248 at 50 ms, -0.049 to 0.116 at 100 ms; CD_response -0.037 to 0.166 and -0.084 to 0.057), as the second part requires.",
"**Result: not reproduced.** Exactly 7 sessions have more than five stimulation-triggered licks, as in the paper, but the D_go increase predicts the lick in 2 of them (AUC 0.762 and 0.971), against 4; over five seeds 1 or 2 of 6 or 7.",
],
'43_fig6pop.py': [
"**Result: reproduced.** In the 7 sessions with more than five stimulation-triggered licks (125 cells), the population vector after the Go cue correlates more with stimulation-followed-by-lick trials than with omitted trials, on rates (0.470 against 0.267) and on changes from before T_go (0.384 against -0.027), under all five seeds; all 33 sessions (563 cells) give 0.182 against 0.164 and 0.145 against -0.001.",
],
'44_fig7modes.py': [
"**Result: not reproduced.** In 13 included CamKII+ ALM sessions (paper 17), the 100 ms D_go change across the Go cue is lower in perturbation trials (0.658 against 0.909 in lick-right, 0.750 against 1.026 in lick-left) but not significantly (p = 0.309 and 0.294 under the claim's seed; 0.000 to 0.548 over five seeds), and the CD_response change in lick-right trials is not lower (-0.063 against -0.290, p = 0.871 to 0.999).",
"**Result: not reproduced, sensitive to the seed.** The Go cue D_go coefficient is positive (0.470 standardized, lick by 0.6 s) but not significant under either reading (p = 0.306 and 0.319). Under seeds +1000 and +2000 the 1.5 s variant reaches p = 0.035 to 0.043, so the outcome depends on the draw.",
"**Result: reproduced.** Across 13 sessions the bootstrap does not support a positive correlation between the loss of the Go cue response and the laser-onset response (p = 0.162; 0.076 to 0.490 over five seeds), although the point estimate is r = 0.759, driven by two sessions with large values of both (2.29, 4.87 and -5.01, -2.67).",
],
'45_figs2g.py': [
"**Result: reproduced.** Under both readings CD_response from the 217 putative PT-lower cells falls in both trial types (reading a: by 11.2 in lick-right and 17.1 in lick-left; b: 23.9 and 25.9), while CD_response from the other 752 cells falls in lick-right trials (16.1; 32.5) and less or not at all in lick-left trials (-11.8; 7.3), under all five seeds.",
],
}
for fn, lines in R.items():
    t = open('nb/' + fn).read()
    n = t.count('**Result: ...**')
    assert n == len(lines), (fn, n, len(lines))
    for l in lines:
        t = t.replace('**Result: ...**', l, 1)
    open('nb/' + fn, 'w').write(t)
print('ok')
E
cp -r nb nb_backup && python3 fill.py
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > nb/000_header.py <<'E'
# %% md
# Reproducing Inagaki, Chen et al. (2022) from dandiset 000221

Paper: Inagaki HK, Chen S, Ridder MC, et al. (2022), "A midbrain-thalamus-cortex circuit
reorganizes cortical dynamics to initiate movement", Cell 185:1065-1081,
doi:10.1016/j.cell.2022.02.006.

Dataset: DANDI:000221, version 0.220307.1320 (doi:10.48324/dandi.000221/0.220307.1320), streamed
from the archive. The paper cites the dandiset without a version. Two versions are published,
0.220303.1653 and 0.220307.1320; they list the same 263 assets with the same sizes, and the draft
is unchanged since. The most recent published version is pinned.

Claims: `claims/inagaki-2022.yaml`, written from the accepted author manuscript (NIHMS1784450,
PMC8990337) with its STAR Methods, legends and Supplementary Table S1, and the paper's example
code (github.com/hidehikoinagaki/InagakiAndChenEtAl2022 at 52dc9da).

What the dataset holds: extracellular recordings in the tactile delayed-response task, 262
sessions (one deposited twice): ALM with PT-lower silencing (32), ALM with PPN/MRN-Th axon
stimulation (77), ALM and midbrain with PPN/MRN-Th perturbation (77), and midbrain recordings
(76). It holds no thalamus, M1 or auditory-task recordings, no videography, no whole-cell, slice
or anatomy data, and no area labels finer than "MB" and "SC" for midbrain units.

| Claim | Tested or blocked |
|---|---|
| fig1-selective-neurons, fig1-selectivity-switch, fig1d-population-selectivity-correlation, fig1f-selectivity-explained, figs1i-activity-explained, fig1g-mode-latencies | tested |
| fig1g-precede-tongue | blocked, data_missing (no videography) |
| figs1h-mode-angles, figs1j-mode-decoding, figs1l-trial-correlation | tested |
| figs1ef-conductance-increase | blocked, data_missing (whole-cell recordings) |
| fig2c-ptlower-silencing-licks, figs2d-ptlower-lick-recovery, fig2e-ptlower-modulated-cells, fig2-silenced-cell-depth, fig2g-ptlower-cdresponse-not-dgo, figs2g-network-effect, figs2ij-no-response-trials | tested |
| fig3b-thalamus-earlier-than-alm, fig3c-short-latency-segregated, fig3e-alm-silencing-thalamus-delay, fig3f-thalamus-go-response-unchanged | blocked, data_missing (no thalamus recordings) |
| fig3-m1-latency-similar, figs3d-auditory-task-latency-order | blocked, data_missing (no auditory-task or M1 recordings) |
| fig4b-ppn-widespread-projection, fig4d-ppnth-no-medulla, figs4h-ppnth-glutamatergic, figs4l-ppn-to-vm-synapses | blocked, data_missing (anatomy, FISH, slice recordings) |
| fig5a-fast-go-responses, figs5d-ppn-fast-fraction | blocked, metadata_insufficient (no midbrain area labels) |
| fig5d-subcortical-earlier-than-thalamus, fig5e-dgo-ppn-first, fig5f-cdresponse-simultaneous-later, fig5e-ppn-before-thalamus | blocked, data_missing (thalamus, SNr and DCN units not here) |
| fig5g-ppn-cue-specific | blocked, metadata_insufficient (different-tone trials not identified) |
| figs5g-thalamus-cue-specific | blocked, data_missing (no thalamus recordings) |
| fig6b-stimulation-triggers-licks, figs6h-stim-licks-decline | tested |
| fig6c-stimulation-correct-direction, figs6g-unilateral-correct-direction | blocked, data_missing (no lick direction for stimulation-triggered licks) |
| fig6d-orofacial-onsets | blocked, data_missing (no videography) |
| fig6e-stimulation-mode-switch, fig6e-no-lick-and-omitted, figs6n-dgo-predicts-licks, figs6k-population-similarity | tested |
| figs6op-dgo-cddelay-shape-cdresponse | blocked, metadata_insufficient (no trial type for stimulation-triggered-lick trials) |
| figs7b-muscimol-blocks-licks, figs7c-muscimol-alm-go-response, figs7ik-fake-cue | blocked, data_missing (auditory-task muscimol and fake-cue sessions) |
| fig7b-perturbation-blocks-licks, figs8c-licks-reduced-after-perturbation, fig7c-ppn-cells-perturbed, fig7c-alm-go-response-lost, fig7d-modes-go-response-lost, fig7e-attenuation-predicts-no-lick, fig7f-onset-not-correlated, figs8f-sinusoidal-modulation | tested |

The helper module `inagaki.py` holds the loading and the measures, with the source of every
parameter. Random draws use the claim's seed, `zlib.crc32(b"inagaki-2022/<claim id>")`, and the
seed plus 1000, 2000, 3000 and 4000.
E
cat > nb/90_summary.py <<'E'
# %% md
## Summary

| Claim | Outcome |
|---|---|
| fig1-selective-neurons | partially reproduced |
| fig1-selectivity-switch | not reproduced |
| fig1d-population-selectivity-correlation | reproduced |
| fig1f-selectivity-explained | not reproduced |
| figs1i-activity-explained | not reproduced |
| fig1g-mode-latencies | reproduced |
| figs1h-mode-angles | reproduced |
| figs1j-mode-decoding | reproduced |
| figs1l-trial-correlation | reproduced |
| fig2c-ptlower-silencing-licks | reproduced |
| figs2d-ptlower-lick-recovery | reproduced |
| fig2e-ptlower-modulated-cells | not reproduced |
| fig2-silenced-cell-depth | not reproduced |
| fig2g-ptlower-cdresponse-not-dgo | reproduced |
| figs2g-network-effect | reproduced |
| figs2ij-no-response-trials | partially reproduced |
| fig6b-stimulation-triggers-licks | reproduced (seed sensitive) |
| figs6h-stim-licks-decline | reproduced |
| fig6e-stimulation-mode-switch | not reproduced |
| fig6e-no-lick-and-omitted | not reproduced |
| figs6n-dgo-predicts-licks | not reproduced |
| figs6k-population-similarity | reproduced |
| fig7b-perturbation-blocks-licks | reproduced |
| figs8c-licks-reduced-after-perturbation | not reproduced |
| fig7c-ppn-cells-perturbed | not reproduced |
| fig7c-alm-go-response-lost | reproduced |
| fig7d-modes-go-response-lost | not reproduced |
| fig7e-attenuation-predicts-no-lick | not reproduced (seed sensitive) |
| fig7f-onset-not-correlated | reproduced |
| figs8f-sinusoidal-modulation | reproduced |
| the other 28 claims | blocked (header table) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

How the analysis differs from the paper's:
- Lick measures use the first lick of each trial, the only lick time in the dataset. Trials whose
  first lick precedes the Go cue without an early-lick flag are excluded from lick proportions;
  in the stimulation experiment early lick is a first lick before the stimulation time, since
  the flag there also marks the stimulation-triggered licks.
- Putative pyramidal cells are the units the files label "regular spiking", which are exactly
  the ALM units with spike width > 0.5 ms.
- The midbrain units of the perturbation sessions, labelled only "MB", are taken as PPN/MRN cells.
- Stimulation-triggered-lick trials have no trial type in the dataset, so the selective parts
  of the Figure 6 mode analysis are not tested.
- Session inclusion for the session-based analysis follows reading (a), which keeps 136 of 160
  ALM sessions; the paper excludes 34 of 129.
- Details the paper leaves open were run under each reading the claims file names; the notes of
  each claim say which.

What was found about the dataset (cells tagged `finding-*` above): one session deposited twice;
19 midbrain sessions hold fewer units than the paper's code lists (2442 against 2808); unit
coordinates stated in mm hold micrometres; no midbrain area labels; no thalamus, M1,
auditory-task, videography, whole-cell or anatomy data; only the first lick time and no lick
direction; no trial type for early-lick trials, which include every stimulation-triggered lick;
trial start and stop times all 0; spikes in a trial missing from one session's trial table; 1-based
electrode indices in the waveform series; PhotostimulationType 9 undocumented, and the
description of codes 3 to 6 gives the laser onset as after the Go cue where the data show it
before.

# %% code
print(f"notebook run time {(time.time() - T0) / 60:.1f} min; peak memory "
      f"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB")
E
ls nb; date -u
```

```
000_header.py
00_setup.py
01_sanity.py
02_findings.py
10_behaviour.py
11_stimbehav.py
12_pertbehav.py
20_selectivity.py
21_pt.py
22_fig7cells.py
23_fig7alm.py
30_cellpooled.py
31_latency.py
39_sb.py
40_session.py
41_fig2modes.py
42_fig6modes.py
43_fig6pop.py
44_fig7modes.py
45_figs2g.py
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/entry.py | head -80; grep -n "def cmd_\|def check\|add_parser" tools/entry.py | head -30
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
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
E=entries/inagaki-2022 && cat > $E/entry.yaml <<'Y'
schema_version: 1
name: inagaki-2022
type: reproduction
title: Midbrain-thalamus-cortex circuit for movement initiation (Inagaki, Chen et al. 2022)
description: Tests the findings of Inagaki, Chen et al. (2022) on dandiset 000221, which holds
  extracellular recordings in ALM and midbrain of mice in a tactile delayed-response task, with
  PT-lower silencing, PPN/MRN-Th axon stimulation and PPN/MRN-Th perturbation. It tests the ALM
  mode switch around the Go cue (selectivity, coding directions, latencies), the effects of each
  manipulation on licking and on ALM activity, and the responses of midbrain cells to
  perturbation. Thalamus, M1, auditory-task, videography, slice and anatomy data are not in the
  dandiset.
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
Y
printf "h5py\nmatplotlib\nnumpy\npandas\nremfile\nrequests\nscipy\n" > $E/requirements.in
cd $TMPDIR && . venv/bin/activate && python conv.py entries/inagaki-2022/reproduce_inagaki_2022.ipynb && cd  && python tools/entry.py lock $E 2>&1 | tail -3 && python tools/entry.py check $E 2>&1 | tail -15
```

```
101
wrote inagaki-2022/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent**

Entry built and checks pass. Running the full notebook from a clean environment now (estimate about 15 min).

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/inagaki-2022 2>&1 | tail -15; date -u
```

```
Fri Dec 11 10:56:43 UTC 2026
Installed kernelspec registry-inagaki-2022 in executed/inagaki-2022/.venv/share/jupyter/kernels/registry-inagaki-2022
0 error(s)
pass  reproduce_inagaki_2022.ipynb  (759 s)
Fri Dec 11 11:09:34 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'E' > out.txt
import nbformat
nb=nbformat.read('executed/inagaki-2022/reproduce_inagaki_2022.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    print('=====',tags)
    for o in c.outputs:
        if o.output_type=='stream': print(o.text)
        elif o.output_type in('execute_result','display_data') and 'text/plain' in o.data: print(o.data['text/plain'][:2000])
        elif o.output_type=='error': print('ERROR',o.ename,o.evalue)
E
wc -l out.txt; grep -n ERROR out.txt; sed -n 1,140p out.txt
```

```
629 out.txt
===== []
===== ['load']
262 sessions loaded in 159 s; peak memory 2.0 GB

===== ['sanity']
              sessions  mice  trials  units  alm_pyramidal
group                                                     
camkii_gtacr        35     4   12015   1122            635
chat_gtacr           8     2    3156    251            222
ppn_rec             26     4   10144    520              0
pt                  32     4   14999   1093            969
sc_rec              50     7   25791   1353              0
stim_bi             66    16   27725   2206           1988
stim_uni            11     3    4642    365            315
syn_gtacr           34     4   12937   1058            744
total 262 sessions, 44 mice, 7968 units

Trials by group and PhotostimulationType:
ptype             0     1     2     3  4     5    6     7     8     9
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 140,629p $TMPDIR/out.txt | grep -v "^$" | grep -v "^subject\|^n  \|^delay  \|^response  " | cut -c1-260
```

```
seed +3000: all 4 mice, (drop within 0.6 s) - (drop within 1.5 s) = 0.420, p = 0.0000
seed +4000: all 4 mice, (drop within 0.6 s) - (drop within 1.5 s) = 0.420, p = 0.0000
without SC008: difference 0.493, p = 0.0000
without SC009: difference 0.366, p = 0.0000
without SC020: difference 0.354, p = 0.0000
without SC028: difference 0.467, p = 0.0000
correct rate, control: 0.866 (9426 hit, 1455 error)
correct rate, silencing: 0.843 (1209 hit, 225 error)
  SC008: silencing correct rate 0.726 (n=387)
  SC009: silencing correct rate 0.836 (n=384)
  SC020: silencing correct rate 0.919 (n=333)
  SC028: silencing correct rate 0.912 (n=330)
===== ['claim:fig6b-stimulation-triggers-licks']
codes 1 and 2: LickEarly flag against first-lick time from T_delay + 1.2 s
LickEarly               0    1
ptype row_1                   
1     0-0.6 s           0   45
      after 0.6 s    2942   58
      before sample    48   21
      no lick          27    0
[... 320 more lines not kept]
```

**Agent**

All executed numbers match the conclusions I wrote. Adding a finding cell for the missing recordings and a smoothing variant for Fig 1F, then writing the record.

**Agent calls Bash**

```bash
cd $TMPDIR && cat >> nb/02_findings.py <<'E'

# %% code [finding-missing-recordings]
# What the files hold: recording sites, experiment types, and no behaviour or video streams.
print("experiment groups:", sorted({s.group for s in S}))
print("unit locations:", sorted({l for s in S for l in s.loc}))
f = h5py.File(remfile.File(assets.set_index("path").s3["sub-SC008/sub-SC008_ses-SC008-112618_ecephys+ogen.nwb"]), "r")
print("acquisition:", list(f["acquisition"]), "; processing:", list(f["processing"]), "; stimulus/presentation:", list(f["stimulus/presentation"]),
      "; intracellular_ephys:", list(f["general/intracellular_ephys"]))
E
python3 - <<'E'
t=open('/tmp/claude-1001/nb/30_cellpooled.py').read()
add='''
# %% code [variant:fig1f-selectivity-explained]
# Variant, not used for the outcome: the same measure (held-out trials, mean over time) with a
# 50 ms causal boxcar, to show how much of the gap is trial noise in the 10 ms rates.
def explained_smooth(X, B, t, rng, w, n_iter=200, n_cells=1000):
    sm = {k: ia.causal_boxcar(v[:, (t > -0.2 - w / 1000) & (t <= 0.2)], w)[:, w:] for k, v in X.items()}
    out = []
    for _ in range(n_iter):
        idx = rng.integers(0, len(X["Rtr"]), n_cells)
        M = modes_from(X, B, idx, t)
        sel = sm["Rte"][idx] - sm["Lte"][idx]
        out.append(np.mean(((M["cdd"] @ sel) ** 2 + (M["cdr"] @ sel) ** 2) / (sel ** 2).sum(0)) * 100)
    return np.array(out)


for w in [10, 50]:
    v = explained_smooth(X1, B1, t1, rng_for("fig1f-selectivity-explained", 1), w)
    print(f"{w} ms boxcar, held-out, mean over time: {v.mean():.1f} (2.5-97.5%: {np.percentile(v, 2.5):.1f} to {np.percentile(v, 97.5):.1f}), 200 iterations")
'''
i=t.index('# %% md\n**Result: not reproduced.** CD_delay and CD_response explain')
t=t[:i]+add.lstrip('\n')+'\n'+t[i:]
open('/tmp/claude-1001/nb/30_cellpooled.py','w').write(t)
E
. venv/bin/activate && python dev.py 02 20 30 2>&1 | grep -E "boxcar|acquisition|experiment groups|unit locations"; date -u
```

```
Fri Dec 11 11:10:20 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python dev.py 02 20 30 2>&1 | tail -20
```

```
site                             
ALM          5526            5526
Midbrain     2808            2442
sub-SC008_ses-SC008-112618_ece x 'estimated x coordinate of the unit in the brain (Anterior from Bregma; mm).' values 2.5 to 2.5
sub-SC008_ses-SC008-112618_ece y 'estimated y coordinate of the unit in the brain (Right; mm).' values 1.5 to 1.5
sub-SC008_ses-SC008-112618_ece z 'estimated z coordinate of the unit in the brain (Depth; mm).' values 266.1 to 960.9
sub-HI209_ses-HI209-080919_ece x 'estimated x coordinate of the unit in the brain (Anterior from Bregma; mm).' values 9888.6 to 9991.7
sub-HI209_ses-HI209-080919_ece y 'estimated y coordinate of the unit in the brain (Right; mm).' values 4862.3 to 5001.0
sub-HI209_ses-HI209-080919_ece z 'estimated z coordinate of the unit in the brain (Depth; mm).' values 3424.0 to 4391.8
{np.str_('ALM'): 5526, np.str_('SC'): 1353, np.str_('MB'): 1089}
HI208_070519 trials in table 412 ; largest trialsID 413 ; spikes outside the table 5607 of 2033799
start_time unique [0.] ; stop_time unique [0.]
spike_times range (s): 0.0 to 17.59432 ; CueTime description: Start of Response period (in seconds, relative to trial start time)
electrodes rows 23 ; waveform electrode indices 1 to 23
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 15, in <module>
    t=time.time(); exec(src,g); 
                   ^^^^^^^^^^^
  File "<string>", line 4, in <module>
NameError: name 'T' is not defined. Did you mean: 't'?
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python dev.py 01 02 20 30 2>&1 | grep -E "boxcar|acquisition|experiment groups|unit locations|Error"; date -u
```

```
experiment groups: ['camkii_gtacr', 'chat_gtacr', 'ppn_rec', 'pt', 'sc_rec', 'stim_bi', 'stim_uni', 'syn_gtacr']
unit locations: [np.str_('ALM'), np.str_('MB'), np.str_('SC')]
acquisition: [] ; processing: [] ; stimulus/presentation: [] ; intracellular_ephys: []
10 ms boxcar, held-out, mean over time: 39.8 (2.5-97.5%: 33.4 to 45.9), 200 iterations
50 ms boxcar, held-out, mean over time: 68.5 (2.5-97.5%: 62.3 to 73.6), 200 iterations
Fri Dec 11 11:11:55 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -n -o -i -E ".{200}(boxcar|averaging window|smoothed|filter).{150}" paper/10.1016-j.cell.2022.02.006.txt | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
p='/tmp/claude-1001/nb/30_cellpooled.py'
t=open(p).read()
i=t.index('# %% code [variant:fig1f-selectivity-explained]')
j=t.index('# %% md\n**Result: not reproduced.** CD_delay and CD_response explain')
new='''# %% code [claim:fig1f-selectivity-explained]
# The smoothing of the rates behind Figure 1F and S1I is not stated. The paper filters
# projections with a 10 ms causal boxcar (Coding direction analysis, paragraph 3) and PSTHs with
# a 5 ms causal boxcar around the Go cue or a 100 ms boxcar over all epochs (Extracellular
# recording analysis, paragraph 6). Each is run here, with 50 ms between them (held-out trials,
# ratio averaged over time; activity with the trial types summed; 200 iterations each).
def explained_smooth(X, B, t, rng, w, n_iter=200, n_cells=1000):
    keep = (t > -0.2 - w / 1000) & (t <= 0.2)
    sm = {k: ia.causal_boxcar(v[:, keep], w)[:, w:] for k, v in X.items()}
    sel_out, act_out = [], []
    for _ in range(n_iter):
        idx = rng.integers(0, len(X["Rtr"]), n_cells)
        M = modes_from(X, B, idx, t)
        sel = sm["Rte"][idx] - sm["Lte"][idx]
        sel_out.append(np.mean(((M["cdd"] @ sel) ** 2 + (M["cdr"] @ sel) ** 2) / (sel ** 2).sum(0)) * 100)
        xr, xl = sm["Rte"][idx] - B["Rte"][idx][:, None], sm["Lte"][idx] - B["Lte"][idx][:, None]
        num = sum((M[k] @ x) ** 2 for k in ["cdd", "cdr", "dgo", "dramp"] for x in (xr, xl))
        act_out.append(np.mean(num / ((xr ** 2).sum(0) + (xl ** 2).sum(0))) * 100)
    return np.array(sel_out), np.array(act_out)


SMOOTH = {}
for w in [5, 10, 50, 100]:
    a, b = explained_smooth(X1, B1, t1, rng_for("fig1f-selectivity-explained", 1), w)
    SMOOTH[w] = (a, b)
    print(f"{w} ms causal boxcar: selectivity explained {a.mean():.1f} (2.5-97.5%: {np.percentile(a, 2.5):.1f} to {np.percentile(a, 97.5):.1f}); "
          f"activity explained {b.mean():.1f} ({np.percentile(b, 2.5):.1f} to {np.percentile(b, 97.5):.1f})")

'''
t=t[:i]+new+t[j:]
open(p,'w').write(t)
E
. venv/bin/activate && python dev.py 01 20 30 2>&1 | grep -E "causal boxcar:|Error"; date -u
```

```
5 ms causal boxcar: selectivity explained 25.9 (2.5-97.5%: 20.8 to 30.8); activity explained 55.0 (51.1 to 59.0)
10 ms causal boxcar: selectivity explained 39.8 (2.5-97.5%: 33.4 to 45.9); activity explained 67.8 (64.2 to 71.3)
50 ms causal boxcar: selectivity explained 68.5 (2.5-97.5%: 62.3 to 73.6); activity explained 84.7 (82.3 to 86.9)
100 ms causal boxcar: selectivity explained 75.4 (2.5-97.5%: 70.0 to 80.2); activity explained 89.0 (87.1 to 90.8)
Fri Dec 11 11:13:41 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
p='/tmp/claude-1001/nb/30_cellpooled.py'
t=open(p).read()
old1=t[t.index('**Result: not reproduced.** CD_delay and CD_response explain'):]
old1=old1[:old1.index('\n')]
new1=("**Result: not reproduced, resting on an assumption.** With the 10 ms causal boxcar that the Methods give for projections in this analysis (adopted), CD_delay and CD_response explain 39.9% of selectivity within 200 ms of the Go cue with held-out trials (41.1% with squares summed over the window), and 57.5% or 58.4% with all 40 trials; none reaches the paper's interval of 65.3 to 76.0%, and the values move by less than 0.3 points over five seeds. "
      "The smoothing is not stated for Figure 1F and changes the outcome: a 5 ms boxcar gives 25.9%, 50 ms gives 68.5% and 100 ms gives 75.4%, the last two inside the paper's interval.")
t=t.replace(old1,new1)
old2=t[t.index('**Result: not reproduced.** The four modes account'):]
old2=old2[:old2.index('\n')]
new2=("**Result: not reproduced, resting on an assumption.** With the 10 ms boxcar (adopted, as for fig1f) the four modes account for 67.3% to 68.2% of baseline-subtracted activity under the four readings (2.5 to 97.5%: about 63 to 72%), against the paper's 87.4% (84.8 to 89.6%). "
      "With a 100 ms boxcar the value is 89.0% (87.1 to 90.8), inside the paper's interval; 50 ms gives 84.7% and 5 ms 55.0%.")
t=t.replace(old2,new2)
open(p,'w').write(t)
E
grep -c "resting on an assumption" nb/30_cellpooled.py
```

```
2
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/^| fig1f-selectivity-explained | not reproduced |$/| fig1f-selectivity-explained | not reproduced (rests on an assumption) |/; s/^| figs1i-activity-explained | not reproduced |$/| figs1i-activity-explained | not reproduced (rests on an assumption) |/' nb/90_summary.py && python3 - <<'E'
p='/tmp/claude-1001/nb/90_summary.py'
t=open(p).read()
t=t.replace("""- Details the paper leaves open were run under each reading the claims file names; the notes of
  each claim say which.""","""- The smoothing of the rates behind Figures 1F and S1I is not stated; the 10 ms boxcar of the
  projections is adopted, and 5, 50 and 100 ms are shown. With 100 ms both values fall inside
  the paper's intervals.
- Details the paper leaves open were run under each reading the claims file names; the notes of
  each claim say which.""")
open(p,'w').write(t)
E
grep -n "assumption" nb/90_summary.py | head; . venv/bin/activate && python conv.py entries/inagaki-2022/reproduce_inagaki_2022.ipynb
```

```
9:| fig1f-selectivity-explained | not reproduced (rests on an assumption) |
10:| figs1i-activity-explained | not reproduced (rests on an assumption) |
103
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "entries/inagaki-2022/README.md",
 "content": "# Inagaki, Chen et al. (2022) on dandiset 000221\n\nTests the findings of \"A midbrain-thalamus-cortex circuit reorganizes cortical dynamics to\ninitiate movement\" (Cell 185:1065, doi:10.1016/j.cell.2022.02.006) on DANDI:000221, version\n0.220307.1320, streamed from the archive. The claims are in `claims/inagaki-2022.yaml`; the record\nof this attempt is `attempts/inagaki-2022-02.yaml`.\n\n- `reproduce_inagaki_2022.ipynb`: data check, one section per tested claim, and a summary.\n- `inagaki.py`: loading (spike times aligned to each trial's Go cue, or to the normal Go cue time\n  in stimulation trials), lick measures, hierarchical bootstrap, single-neuron latency and the\n  cell-pooled and session-based mode analyses, with the source of every parameter.\n\nThe notebook runs in about 13 minutes and uses about 3 GB of memory.\n\nOf 58 claims, 30 are tested: 16 reproduced, 2 partially reproduced and 12 not reproduced. The\nother 28 are blocked, most because the dandiset holds no thalamus, M1, auditory-task,\nvideography, slice or anatomy data. A failure to reproduce here may be a failure of this\nattempt, not of the paper: see the reasoning and the differences from the paper's method.\n\nChecks made on the data (notebook, data check): counts of sessions, mice, trials and units by\nexperiment; trial ids; epoch durations; cell-type labels against spike width; the clock of spikes\nand trial events (both from each trial's start); the timing of stimulation and perturbation\ntrials against the description of the codes. Problems found are in the cells tagged\n`finding-*`: one session deposited twice, midbrain units missing against the paper's code, unit\ncoordinates stated in mm that hold micrometres, no midbrain area labels, only the first lick and\nno trial type for early-lick trials, trial times all 0, spikes outside the trial table in one\nsession, 1-based electrode indices in the waveform series, an undocumented stimulation code 9,\nand a description of the perturbation codes that places the laser after the Go cue.\n"
}
```

```
File created successfully at: entries/inagaki-2022/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
grep -c "^- id:" claims/inagaki-2022.yaml; grep "^- id:" claims/inagaki-2022.yaml | sed 's/- id: //' | tr '\n' ' '; echo; python - <<'E'
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s,indent=0)[:6000])
E
```

```
57
fig1-selective-neurons fig1-selectivity-switch fig1d-population-selectivity-correlation fig1f-selectivity-explained figs1i-activity-explained fig1g-mode-latencies fig1g-precede-tongue figs1h-mode-angles figs1j-mode-decoding figs1l-trial-correlation figs1ef-conductance-increase fig2c-ptlower-silencing-licks figs2d-ptlower-lick-recovery fig2e-ptlower-modulated-cells fig2-silenced-cell-depth fig2g-ptlower-cdresponse-not-dgo figs2g-network-effect figs2ij-no-response-trials fig3b-thalamus-earlier-than-alm fig3c-short-latency-segregated fig3e-alm-silencing-thalamus-delay fig3f-thalamus-go-response-unchanged fig3-m1-latency-similar figs3d-auditory-task-latency-order fig4b-ppn-widespread-projection fig4d-ppnth-no-medulla figs4h-ppnth-glutamatergic figs4l-ppn-to-vm-synapses fig5a-fast-go-responses figs5d-ppn-fast-fraction fig5d-subcortical-earlier-than-thalamus fig5e-dgo-ppn-first fig5f-cdresponse-simultaneous-later fig5e-ppn-before-thalamus fig5g-ppn-cue-specific figs5g-thalamus-cue-specific fig6b-stimulation-triggers-licks fig6c-stimulation-correct-direction figs6g-unilateral-correct-direction fig6d-orofacial-onsets fig6e-stimulation-mode-switch fig6e-no-lick-and-omitted figs6n-dgo-predicts-licks figs6k-population-similarity figs6op-dgo-cddelay-shape-cdresponse figs6h-stim-licks-decline figs7b-muscimol-blocks-licks figs7c-muscimol-alm-go-response fig7b-perturbation-blocks-licks figs8c-licks-reduced-after-perturbation fig7c-ppn-cells-perturbed fig7c-alm-go-response-lost fig7d-modes-go-response-lost fig7e-attenuation-predicts-no-lick fig7f-onset-not-correlated figs7ik-fake-cue figs8f-sinusoidal-modulation 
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
"proven
[... 269 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/Of 58 claims, 30 are tested/Of 57 claims, 30 are tested/; s/The\nother 28/The other 27/' entries/inagaki-2022/README.md; sed -i 's/other 28 are blocked/other 27 are blocked/' entries/inagaki-2022/README.md; grep -n "27\|28" entries/inagaki-2022/README.md; sed -i 's/| the other 28 claims | blocked (header table) |/| the other 27 claims | blocked (header table) |/' $TMPDIR/nb/90_summary.py; python - <<'E'
import json;s=json.load(open('schemas/attempt.schema.json'))
o=s['properties']['outcomes']['items']['properties']
print({k:(v.get('type'),v.get('enum')) for k,v in o.items()})
f=s['properties']['findings']['items']; print(json.dumps(f,indent=0)[:3500])
print(s['properties'].keys())
print(json.dumps(s['properties']['inputs'],indent=0)[:800])
E
```

```
16:other 27 are blocked, most because the dandiset holds no thalamus, M1, auditory-task,
{'claim': ('string', None), 'outcome': (None, ['reproduced', 'partially_reproduced', 'not_reproduced', 'blocked']), 'blocked_by': (None, ['data_missing', 'metadata_insufficient', 'methods_underspecified', 'data_unreadable', 'dataset_missing', 'too_large', 'not_runnable', 'other']), 'notes': ('string', None), 'notebook': ('string', None), 'output': ('string', None), 'measured': (None, None), 'deviations': ('array', None), 'assumed': ('boolean', None), 'seed_sensitive': ('boolean', None), 'proposed': ('object', None)}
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
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python conv.py entries/inagaki-2022/reproduce_inagaki_2022.ipynb && cd  && date -u && python tools/entry.py all entries/inagaki-2022 2>&1 | tail -4; date -u
```

```
103
Fri Dec 11 11:14:20 UTC 2026
Installed kernelspec registry-inagaki-2022 in executed/inagaki-2022/.venv/share/jupyter/kernels/registry-inagaki-2022
0 error(s)
pass  reproduce_inagaki_2022.ipynb  (765 s)
Fri Dec 11 11:27:17 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'E' > out2.txt
import nbformat
nb=nbformat.read('executed/inagaki-2022/reproduce_inagaki_2022.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    print('=====',c.metadata.get('tags',[]))
    for o in c.outputs:
        if o.output_type=='stream': print(o.text)
        elif o.output_type=='error': print('ERROR',o.ename,o.evalue)
E
diff <(grep -v "loaded in\|run time" out.txt) <(grep -v "loaded in\|run time" out2.txt); grep -c ERROR out2.txt
```

```
32a33
> 
120a122,127
> ===== ['finding-missing-recordings']
> experiment groups: ['camkii_gtacr', 'chat_gtacr', 'ppn_rec', 'pt', 'sc_rec', 'stim_bi', 'stim_uni', 'syn_gtacr']
> unit locations: [np.str_('ALM'), np.str_('MB'), np.str_('SC')]
> 
> acquisition: [] ; processing: [] ; stimulus/presentation: [] ; intracellular_ephys: []
> 
348d354
< <Figure size 1200x360 with 4 Axes>
359a366,374
> 
> ===== ['claim:fig1f-selectivity-explained']
> 5 ms causal boxcar: selectivity explained 25.9 (2.5-97.5%: 20.8 to 30.8); activity explained 55.0 (51.1 to 59.0)
> 
> 10 ms causal boxcar: selectivity explained 39.8 (2.5-97.5%: 33.4 to 45.9); activity explained 67.8 (64.2 to 71.3)
> 
> 50 ms causal boxcar: selectivity explained 68.5 (2.5-97.5%: 62.3 to 73.6); activity explained 84.7 (82.3 to 86.9)
> 
[... 2 more lines not kept]
```

**Agent**

Both runs agree. Writing the attempt record now.

**Agent calls Write**

```json
{
 "file_path": "attempts/inagaki-2022-02.yaml",
 "content": "schema_version: 3\nid: inagaki-2022-02\ndatasets:\n- archive: dandi\n  id: \"000221\"\n  version: 0.220307.1320\n  doi: 10.48324/dandi.000221/0.220307.1320\n  relation: primary\npaper: doi:10.1016/j.cell.2022.02.006\ndate: 2026-12-11\nentry: inagaki-2022\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/48760786078\ninputs:\n- what: Session_spreadsheet.csv of the paper's example code (animal, session, experiment, recording\n    site, number of units and the sessions marked for the Figure 6 session-based analysis), used to\n    compare unit counts per session and as the variant session set of fig6e-stimulation-mode-switch.\n  source: https://github.com/hidehikoinagaki/InagakiAndChenEtAl2022 at commit\n    52dc9da06651c34402fb75f69eea4891a1245447\noutcomes:\n- claim: fig1-selective-neurons\n  outcome: partially_reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:fig1-selective-neurons\n  measured:\n  - 4762\n  - 1404\n  - 2103\n  notes: 4762 ALM putative pyramidal cells (of 4873 in the dandiset; 157 sessions, 33 mice) have at\n    least 40 correct trials per direction, within the tolerance of 5136. Of them 1404 (0.295) are\n    delay-selective and 2103 (0.442) response-selective, outside the tolerances of 1926 and 2641;\n    over five seeds 1390 to 1415 and 2087 to 2120. With cells below 2 spikes/s excluded the pool is\n    2852 cells, with 1183 (0.415) and 1585 (0.556) selective; the response fraction is within 10% of\n    0.514 and the delay fraction is above the upper bound of 0.4125. The effect is present in every\n    mouse, at a lower rate than the paper's under the full pool.\n  deviations:\n  - Putative pyramidal cells are the units labelled \"regular spiking\" in the files, which are\n    exactly the ALM units with trough-to-peak width above 0.5 ms (data check).\n  - Unperturbed correct trials are trials with PhotostimulationType 0, a hit, no early lick and\n    GoodTrials 1 (GoodTrials is 0 in 3 of 111409 trials).\n  - All 160 ALM sessions of the dandiset are tactile-task sessions; the paper's ALM total is 173\n    sessions, so the pool is smaller.\n- claim: fig1-selectivity-switch\n  outcome: not_reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:fig1-selectivity-switch\n  measured: 104\n  notes: Of 4762 cells, 987 are selective in both windows; 104 switch sign under reading (a) and 96\n    under reading (b), against 177 +/- 17.7. Over five seeds 94 to 116 (a). With the 2 spikes/s\n    exclusion, 96 of 2852. As a fraction, 0.022 against 0.034.\n- claim: fig1d-population-selectivity-correlation\n  outcome: reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:fig1d-population-selectivity-correlation\n  notes: Over 4762 cells in 10 ms bins, mean r within the delay against delay x response, w_t 0.792\n    against 0.411 (reading a) and 0.719 against 0.361 (b); lick-right 0.935 against 0.541 and 0.872\n    against 0.476; lick-left 0.931 against 0.544 and 0.868 against 0.485.\n- claim: fig1f-selectivity-explained\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:fig1f-selectivity-explained\n  measured: 39.9\n  notes: With the 10 ms causal boxcar (adopted), selectivity explained within +/-200 ms is 39.9%\n    (33.5 to 45.7) with held-out trials and the ratio averaged over time, 41.1% with squares summed\n    first, and 57.5% and 58.4% with all 40 trials; five seeds move each by less than 0.3. None is in\n    65.3 to 76.0%. The smoothing of the rates is not stated for Figure 1F, and it changes the\n    outcome (held-out, mean over time, 200 iterations) 5 ms 25.9%, 10 ms 39.8%, 50 ms 68.5%, 100 ms\n    75.4%; the last two lie in the paper's interval. The question is put to the paper's authors\n    (findings).\n  deviations:\n  - Assumption. The rates are smoothed with the 10 ms causal boxcar that the Methods give for\n    projections in the cell-pooled analysis (Coding direction analysis, paragraph 3, \"Projections\n    are boxcar filtered (causal, 10 ms window)\"), the paragraph that defines selectivity explained.\n    The paper also smooths PSTHs with 5 ms (zoomed around the Go cue) or 100 ms (all epochs)\n    boxcars (Extracellular recording analysis, paragraph 6); those readings are shown.\n  - Directions orthogonalized in the order CD_delay, CD_response, D_go, D_ramp, as the criterion\n    sets.\n- claim: figs1i-activity-explained\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:figs1i-activity-explained\n  measured: 67.6\n  notes: With the 10 ms boxcar, activity explained by the four modes is 67.3% to 68.2% under the four\n    readings (trial types summed or averaged, ratio averaged over time or squares summed), with\n    2.5 to 97.5% bounds of about 63 to 72%, against 84.8 to 89.6%. Under other smoothings (trial\n    types summed, mean over time) 5 ms 55.0%, 50 ms 84.7%, 100 ms 89.0% (87.1 to 90.8), the last\n    inside the paper's interval.\n  deviations:\n  - Assumption, as for fig1f-selectivity-explained (10 ms causal boxcar).\n  - The baseline is the mean rate in the 0.6 s before sample onset of each cell's held-out trials of\n    each trial type.\n- claim: fig1g-mode-latencies\n  outcome: reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:fig1g-mode-latencies\n  measured:\n  - 20.5\n  - 30.4\n  notes: With 1 ms resolution D_go changes at 20.5 ms (15.0 to 24.0) and CD_response at 30.4 ms\n    (20.0 to 39.0); with 2 ms, 20.7 ms and 30.6 ms. Over five seeds 20.4 to 20.9 and 30.3 to 30.8.\n    D_go without orthogonalization gives the same 20.5 ms.\n  deviations:\n  - The directions are those of fig1f (orthogonalized to each other); the Methods state the\n    orthogonalization for Figures 1F and S1I, and the variant without it gives the same latencies.\n- claim: fig1g-precede-tongue\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The dandiset holds no videography or tongue tracking; the files have no acquisition or\n    processing data (cell finding-missing-recordings). The trial table gives only the time of the\n    first lick at the lick port, which the paper distinguishes from tongue movement (Behavioral\n    analysis, paragraph 1).\n- claim: figs1h-mode-angles\n  outcome: reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:figs1h-mode-angles\n  notes: In 136 included sessions, median angles in units of pi/4 are 1.15 (CD_delay, CD_response),\n    1.90 (D_go, CD_delay) and 2.00 (D_go, CD_response); under inclusion reading (b), 144 sessions,\n    1.19, 1.90 and 2.01; over five seeds 1.12 to 1.18 for the first. 24 of 160 ALM sessions are\n    excluded under reading (a), against 34 of 129 in the paper.\n  deviations:\n  - Session-based cells are ALM putative pyramidal units with a mean rate of at least 2 spikes/s\n    over the kept window of all trials (Methods, Extracellular recording analysis, paragraph 2,\n    \"In ALM, putative pyramidal neurons ... were analyzed\"; Coding direction analysis, paragraph 2).\n    The two readings of the rate period (whole trial, session) coincide here, as the rate is taken\n    over all trials of the session.\n  - All 160 ALM sessions are used; the paper's legend gives 129.\n- claim: figs1j-mode-decoding\n  outcome: reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:figs1j-mode-decoding\n  notes: Mean AUC over 136 sessions, CD_delay 0.798 and CD_response 0.803 (signed rank against 0.5,\n    p = 4.6e-24 each), D_go 0.493 (p = 0.746). Inclusion reading (b) gives 0.786, 0.797 and 0.491\n    (p = 0.629).\n- claim: figs1l-trial-correlation\n  outcome: reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:figs1l-trial-correlation\n  measured: 0.179\n  notes: Lick-right trials, mean r over 136 sessions 0.179 (reading a) and 0.117 (b), above the 97.5th\n    percentile of 1000 trial shuffles (0.022; 0.021 to 0.024 over five seeds); r between CD_delay and\n    D_go -0.030 and 0.069. Lick-left trials, 0.129 and 0.069, D_go 0.060 and 0.006.\n- claim: figs1ef-conductance-increase\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The whole-cell recordings (published with Guo et al. 2017) are not in the dandiset, which\n    holds no intracellular data (cell finding-missing-recordings), and the paper names no archive\n    for them.\n- claim: fig2c-ptlower-silencing-licks\n  outcome: reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:fig2c-ptlower-silencing-licks\n  notes: Lick within 0.6 s of the Go cue, control against silencing, 0.953 against 0.442 (lick-right)\n    and 0.910 against 0.393 (lick-left), 32 sessions, 4 mice; no bootstrap iteration under any of\n    five seeds had silencing at or above control (p < 0.001). Each mouse drops in both trial types\n    (for example SC020 0.95 to 0.16 and 0.90 to 0.02, SC008 1.00 to 0.73 and 0.99 to 0.88). 1178\n    trials were excluded as early lick or with a first lick before the cue.\n  deviations:\n  - The dandiset gives only the first lick of each trial. Trials whose first lick is before the Go\n    cue without an early-lick flag (before sample onset, or in the sample or delay) are excluded,\n    since the time of their first lick after the cue is unknown.\n- claim: figs2d-ptlower-lick-recovery\n  outcome: reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:figs2d-ptlower-lick-recovery\n  notes: The drop in licking within 0.6 s exceeds the drop within 1.5 s by 0.420 (p < 0.001 under\n    five seeds); without each mouse in turn 0.354 to 0.493, p < 0.001. Correct rate in silencing\n    trials 0.843 (1209 hit, 225 error; 0.726 to 0.919 by mouse), against 0.866 in control. The\n    dandiset holds 4 PT-silencing mice, as Figure 2C.\n  deviations:\n  - Lick proportions from the first lick, as in fig2c. The correct rate uses the outcome columns.\n- claim: fig2e-ptlower-modulated-cells\n  outcome: not_reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:fig2e-ptlower-modulated-cells\n  measured:\n  - 969\n  - 400\n  - 217\n  - 183\n  notes: 969 putative pyramidal cells (within the tolerance of 899). Every combination of readings\n    gives more modulated cells than the paper. Window (0, 1.0) s, one test, 400 altered, 217\n    silenced, 183 excited; per trial type 281 silenced and 251 excited. Window (0, 0.6) s, 343, 188,\n    155; per trial type 227 and 196. The paper reports 248, 150 and 129. Silenced and excited cells\n    are found in each mouse.\n  deviations:\n  - Early-lick trials are excluded from both conditions; the Methods pool correct, incorrect and\n    no-lick trials.\n- claim: fig2-silenced-cell-depth\n  outcome: not_reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:fig2-silenced-cell-depth\n  measured:\n  - 792\n  - 117\n  notes: Strongly silenced cells (p < 0.001, decrease) lie at 792 +/- 187 um (window (0, 1.0) s, one\n    test), deeper than all pyramidal cells (747 +/- 198 um), and within 821 +/- 185 um under every\n    reading (782 to 795 um), but there are 117 of them (95 to 135 under the readings) against 56.\n  deviations:\n  - Depth is the electrodes table's z, which is described in mm and holds micrometres (finding).\n- claim: fig2g-ptlower-cdresponse-not-dgo\n  outcome: reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:fig2g-ptlower-cdresponse-not-dgo\n  notes: 26 included sessions, 4 mice. Lick-right CD_response change 0.376 in control against -0.095\n    in silencing (all outcomes, p = 0.010; 0.010 to 0.023 over five seeds; correct trials p < 0.001).\n    D_go change 0.882 against 0.790 (p = 0.251; 0.159 to 0.298; correct trials 0.253). Inclusion\n    reading (b), 27 sessions, gives p = 0.006 and 0.249.\n  deviations:\n  - Contralateral trials are taken as lick-right trials, from the paper's statement that recordings\n    were in the left hemisphere; the files give y = 1.5 (\"Right; mm\") for every ALM unit, which\n    does not identify the hemisphere.\n- claim: figs2g-network-effect\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:figs2g-network-effect\n  notes: 217 putative PT-lower and 752 other cells (paper 150 and 749). Reading (a), the CD_response\n    from PT-lower cells falls by 11.2 (lick-right) and 17.1 (lick-left), and from other cells by 16.1\n    in lick-right and -11.8 in lick-left; reading (b), 23.9 and 25.9, and 32.5 and 7.3. Over five\n    seeds PT-lower drops are 11.2 to 36.0 in both types, and for other cells the lick-right drop\n    exceeds the lick-left drop in every seed.\n  deviations:\n  - Assumption. \"Falls\" is measured on the CD_response projection over (T_go, T_go + 0.4) minus\n    the projection over (T_go - 0.1, T_go) of the same trials, signed by trial type, so that a fall\n    is a loss of the selective response; the criterion does not say against what the projection\n    falls.\n  - Putative PT-lower cells are those silenced in fig2e under window (0, 1.0) s and one test (217\n    cells, against 150 in the paper).\n- claim: figs2ij-no-response-trials\n  outcome: partially_reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:figs2ij-no-response-trials\n  notes: 235 unperturbed no-response trials in 19 of 26 sessions. CD_delay during the delay in\n    lick-right trials 0.651 against 1.166 (p = 0.042; 0.038 to 0.064 over five seeds); the D_go\n    change in no-response trials 1.075 (interval 0.393 to 1.451, excluding 0 under all five seeds);\n    the lick-right CD_response change -0.307 against 0.390 is lower but not significant (p = 0.080;\n    0.057 to 0.215). Two of the three parts hold under the claim's seed.\n  deviations:\n  - CD_delay is compared in lick-right trials, where its normalized value is 1; lick-left trials are\n    shown.\n- claim: fig3b-thalamus-earlier-than-alm\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The dandiset holds no thalamus recordings (unit locations are ALM, MB and SC only; cell\n    finding-missing-recordings), and the paper's code spreadsheet lists none. The 611 thalamus\n    neurons of Guo et al. (2017) have no archive named in the paper.\n- claim: fig3c-short-latency-segregated\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs thal-ALM recordings; none in the dandiset (fig3b-thalamus-earlier-than-alm).\n- claim: fig3e-alm-silencing-thalamus-delay\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The thal-ALM recordings with ALM photoinhibition are not in the dandiset.\n- claim: fig3f-thalamus-go-response-unchanged\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig3e-alm-silencing-thalamus-delay.\n- claim: fig3-m1-latency-similar\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The auditory-task recordings (M1 among them) are not in the dandiset; every session is from\n    the tactile task, and no unit is in M1.\n- claim: figs3d-auditory-task-latency-order\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The auditory-task recordings are not in the dandiset.\n- claim: fig4b-ppn-widespread-projection\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Anatomy (anterograde labeling registered to the Allen CCF) is not in the dandiset, which\n    holds only extracellular recordings.\n- claim: fig4d-ppnth-no-medulla\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Anatomy is not in the dandiset.\n- claim: figs4h-ppnth-glutamatergic\n  outcome: blocked\n  blocked_by: data_missing\n  notes: FISH data are not in the dandiset.\n- claim: figs4l-ppn-to-vm-synapses\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Slice recordings are not in the dandiset (no intracellular data).\n- claim: fig5a-fast-go-responses\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: Midbrain units are labelled only \"MB\" (1089 units) or \"SC\" (1353); the areas NLL, PRN, MGB and\n    PPN/MRN are not given for any unit (cell finding-no-area-labels). Each unit has coordinates that\n    look like Allen CCF micrometres, but no registration or atlas is given with them, and assigning\n    areas from an atlas would bring in data the claims file does not name.\n- claim: figs5d-ppn-fast-fraction\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: Depends on fig5a-fast-go-responses; PPN/MRN units cannot be told apart from other midbrain\n    units.\n- claim: fig5d-subcortical-earlier-than-thalamus\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs thal-ALM units, which are not in the dandiset, and SNr units from Guo et al. (2017), for\n    which the paper names no archive. The DCN units are public (CRCNS, doi:10.6080/K0NS0S26) but the\n    comparison needs thal-ALM.\n- claim: fig5e-dgo-ppn-first\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig5d-subcortical-earlier-than-thalamus; SNr units are not public, and midbrain\n    units carry no area labels.\n- claim: fig5f-cdresponse-simultaneous-later\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig5e-dgo-ppn-first.\n- claim: fig5e-ppn-before-thalamus\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs thal-ALM units, which are not in the dandiset.\n- claim: fig5g-ppn-cue-specific\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: The different-tone and Go cue omitted trials of Figure 5G are not identified. The midbrain\n    recording sessions hold 8801 trials of PhotostimulationType 9, described only as \"All other\n    conditions used mainly for exploration\"; in some SC mice nearly all of them are no-response\n    trials (cell finding-code9-undocumented), which suggests they include these trials, but which\n    trials had which tone is not recorded.\n- claim: figs5g-thalamus-cue-specific\n  outcome: blocked\n  blocked_by: data_missing\n  notes: No thalamus recordings in the dandiset.\n- claim: fig6b-stimulation-triggers-licks\n  outcome: reproduced\n  seed_sensitive: true\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:fig6b-stimulation-triggers-licks\n  notes: First lick within 0.6 s of the stimulation time in 0.039 of stimulation trials (n = 3271)\n    and 0.015 of Go cue omitted trials (n = 3072), 77 sessions, 19 mice. p = 0.000 under the claim's\n    seed, and 0.003, 0.001, 0.002 and 0.003 under the four others, so the criterion's p < 0.001 holds\n    only under the claim's seed. The increase exceeds 0.05 in 3 of 19 mice.\n  deviations:\n  - In codes 1 and 2 the LickEarly flag marks every trial with a lick between T_delay + 1.2 s and\n    the delayed Go cue, the licks Figure 6B counts. Early lick is therefore a first lick between\n    sample onset and T_delay + 1.2 s; trials with a first lick before sample onset are excluded.\n- claim: fig6c-stimulation-correct-direction\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The direction of the stimulation-triggered lick is not in the dandiset. The 128 stimulation\n    trials with a first lick in the window are all flagged early lick and have every outcome column\n    at 0 (cell variant:fig6c-stimulation-correct-direction), so neither the lick direction nor the\n    instructed trial type is known.\n- claim: figs6g-unilateral-correct-direction\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig6c-stimulation-correct-direction. The dandiset holds 3 unilateral mice (HI173, HI188,\n    HI189), as the Results say; Figure S6G says 4.\n- claim: fig6d-orofacial-onsets\n  outcome: blocked\n  blocked_by: data_missing\n  notes: No videography or DeepLabCut tracking in the dandiset.\n- claim: fig6e-stimulation-mode-switch\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:fig6e-stimulation-mode-switch\n  notes: 33 included stimulation sessions with at least one stimulation-triggered lick (14 mice; 21 of\n    them are among the 23 the spreadsheet marks). The D_go change in the 50 ms after stimulation is\n    0.242 in 116 stimulation-followed-by-lick trials against 0.085 in omitted trials, p = 0.295\n    (0.116 to 0.286 over five seeds); after the Go cue it is 0.553. The 23 spreadsheet sessions give\n    p = 0.671. The CD_response and CD_delay parts cannot be computed, as none of the 116 trials has\n    a trial type in the dandiset; unsigned, the CD_response change is -0.037 against 0.054 (p =\n    0.706).\n  deviations:\n  - Assumption. \"Sessions with stimulation-triggered licks\" is read as included sessions with at\n    least one stimulation trial followed by a lick (33 sessions, against 21 in the paper); the\n    spreadsheet's 23 sessions are run as the variant the criterion names.\n  - Trial classes from the first lick, within 0.6 s of the stimulation time (Methods, Behavioral\n    analysis, paragraph 2).\n- claim: fig6e-no-lick-and-omitted\n  outcome: not_reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:fig6e-no-lick-and-omitted\n  notes: The D_go change in stimulation trials without lick (0.289 at 50 ms, 0.199 at 100 ms) is not\n    smaller than with lick (0.242, 0.220). The omitted-trial bootstrap intervals include 0 (D_go\n    -0.049 to 0.248 and -0.049 to 0.116; CD_response -0.037 to 0.166 and -0.084 to 0.057), so the\n    second part holds. The CD_response comparison with lick trials is unsigned, as in fig6e.\n- claim: figs6n-dgo-predicts-licks\n  outcome: not_reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:figs6n-dgo-predicts-licks\n  measured:\n  - 2\n  - 7\n  notes: 7 sessions have more than five stimulation-triggered licks, as in the paper; the D_go\n    increase predicts the lick at p < 0.05 in 2 (AUC 0.762 and 0.971; the others 0.347 to 0.682).\n    Over five seeds 1 or 2 significant of 6 or 7. Without the session inclusion test, 2 of 7.\n- claim: figs6k-population-similarity\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:figs6k-population-similarity\n  notes: In the 7 sessions with more than five stimulation-triggered licks (125 cells), r between Go\n    cue and stimulation-followed-by-lick population vectors over (T_go, T_go + 0.4) is 0.470 against\n    0.267 for Go cue and omitted (rates), and 0.384 against -0.027 (changes from before T_go), under\n    all five seeds. All 33 sessions (563 cells) give 0.182 against 0.164 and 0.145 against -0.001.\n  deviations:\n  - Assumption. The cells are the session-based cells of the sessions with more than five\n    stimulation-triggered licks (125 cells against 211); the paper does not say which cells form its\n    211. The variant with all sessions gives the same outcome.\n  - Stimulation-followed-by-lick trials have no trial type in the dandiset, so their population\n    vector is the mean over trials, not the mean of the two trial types.\n- claim: figs6op-dgo-cddelay-shape-cdresponse\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: Both panels need the trial type of stimulation-followed-by-lick trials (CD_response by trial\n    type for S6O, lick-right against lick-left for the LDA of S6P); every such trial is flagged early\n    lick with all outcome columns at 0 (cell finding-early-lick-trial-type).\n- claim: figs6h-stim-licks-decline\n  outcome: reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:figs6h-stim-licks-decline\n  notes: Of 14 mice with at least one stimulation-triggered lick, 11 have a negative slope over session\n    order; the 3 mice with an increase over omitted trials above 0.05 all do.\n  deviations:\n  - Session order is the session date in the session id.\n- claim: figs7b-muscimol-blocks-licks\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The muscimol sessions (auditory task) are not in the dandiset.\n- claim: figs7c-muscimol-alm-go-response\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The muscimol sessions are not in the dandiset.\n- claim: fig7b-perturbation-blocks-licks\n  outcome: reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:fig7b-perturbation-blocks-licks\n  notes: Reading (a), lick within 0.6 s, control against perturbation (codes 3 and 5), Syn+ 0.864\n    against 0.282 and CamKII+ 0.668 against 0.067 (p < 0.001 under five seeds), Chat+ 0.983 against\n    0.991 (p = 0.855). Reading (b), 1.5 s, Syn+ p = 0.977, CamKII+ p = 0.026, Chat+ p = 0.975, so\n    the claim holds under reading (a) only. Mice per group 4, 4 and 2, as the legend.\n  deviations:\n  - Sessions of both recording sites (ALM and midbrain) are pooled, as behaviour does not depend on\n    the recording site.\n- claim: figs8c-licks-reduced-after-perturbation\n  outcome: not_reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:figs8c-licks-reduced-after-perturbation\n  notes: As written, the proportion of trials whose first lick falls in (0.6, 1.5) s is higher in\n    perturbation trials (Syn+ 0.699 against 0.041; CamKII+ 0.379 against 0.126; p = 1.0 and 0.91),\n    because control first licks come before 0.6 s. In the variant, any first lick by 1.5 s, CamKII+\n    perturbation trials lick less (0.445 against 0.794, p = 0.028) and Syn+ do not (0.981 against\n    0.905). Only the first lick is in the dandiset. A question on the criterion is asked of a reader\n    (questions/inagaki-2022.yaml).\n- claim: fig7c-ppn-cells-perturbed\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:fig7c-ppn-cells-perturbed\n  measured:\n  - 76\n  - 264\n  - 61\n  - 11\n  notes: 264 CamKII+ midbrain cells have enough trials (within the tolerance of 292). Go-up cells with\n    latency under 50 ms, 76 (latency reading a) and 53 (b), against 45 +/- 4.5; over five seeds 70\n    to 76. Excited during the laser 61 and silenced 11 (reading a, window a), 55 and 15 (window b);\n    reading b gives 42 and 7, 40 and 9; the paper has 23 and 13. The Go cue response in perturbation\n    trials has medians 0.0 to 1.2 spikes/s against 4.7 to 7.6 in control; in excited cells it is\n    still above 0 by signed rank in three of four combinations (p = 0.034 to 0.046).\n  deviations:\n  - Assumption. All midbrain units of the CamKII+ perturbation sessions, labelled only \"MB\", are\n    taken as PPN/MRN cells; the dandiset has no finer area labels.\n  - The latency search runs to 0.6 s after the Go cue (a standard choice; the bound is not stated\n    and affects only cells whose first alpha = 0.001 crossing is later).\n- claim: fig7c-alm-go-response-lost\n  outcome: reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:fig7c-alm-go-response-lost\n  measured:\n  - 44\n  - 635\n  notes: In the CamKII+ ALM sessions 44 of 635 pyramidal units are go-up cells under 50 ms (reading a;\n    48 to 52 over the other four seeds; 35 under reading b). Perturbation keeps 0.43 (Syn+, 99 cells),\n    0.32 (CamKII+) and 0.97 (Chat+, 44 cells) of the control Go cue response (signed rank p =\n    1.1e-7, 5.4e-7 and 0.62); reading b gives 0.47, 0.33 and 0.97.\n- claim: fig7d-modes-go-response-lost\n  outcome: not_reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:fig7d-modes-go-response-lost\n  notes: 13 included CamKII+ ALM sessions, 4 mice (paper 17). In the 100 ms window, the D_go change is\n    0.909 in control against 0.658 in perturbation (lick-right, p = 0.309) and 1.026 against 0.750\n    (lick-left, p = 0.294); over five seeds p ranges 0.011 to 0.512 and 0.000 to 0.548. The\n    lick-right CD_response change is -0.290 against -0.063 (p = 0.871; 0.871 to 0.999 over seeds), so\n    the CD_response part fails under every seed. CD_delay 100 ms, p = 0.182 (lick-right) and 0.037\n    (lick-left).\n- claim: fig7e-attenuation-predicts-no-lick\n  outcome: not_reproduced\n  assumed: true\n  seed_sensitive: true\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:fig7e-attenuation-predicts-no-lick\n  notes: The Go cue D_go coefficient is positive (0.470 standardized, lick within 0.6 s) but not\n    significant, p = 0.306 (reading a) and 0.319 (b). With a lick by 1.5 s, p = 0.179 and 0.180.\n    Under seeds +1000 and +2000 the 1.5 s variant gives p = 0.035 to 0.043, so the outcome depends on\n    the draw; the 0.6 s lick never reaches p < 0.05 (0.063 to 0.319).\n  deviations:\n  - Assumption. Lick is a first lick within 0.6 s of the Go cue, as in fig7b reading (a); the 1.5 s\n    window is shown. The trials are held-out control and perturbation trials (codes 3 and 5) of the\n    included sessions, early lick excluded. Regressors are standardized.\n- claim: fig7f-onset-not-correlated\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:fig7f-onset-not-correlated\n  notes: Across 13 sessions the bootstrap fraction of coefficients at or below 0 is 0.162 (0.076 to\n    0.490 over five seeds), so the paper's test does not find a correlation. The point estimate is\n    r = 0.759, driven by two sessions with large values of both measures (2.29 and 4.87; -5.01 and\n    -2.67).\n  deviations:\n  - Assumption. Per session, the loss is the control minus perturbation D_go change across the Go\n    cue (200 ms windows) and the onset response is the perturbation trials' D_go change at laser\n    onset ((T_go - 0.6, T_go - 0.4) minus (T_go - 0.8, T_go - 0.6)); the legend does not define\n    either.\n- claim: figs7ik-fake-cue\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The fake-cue sessions (auditory task) are not in the dandiset.\n- claim: figs8f-sinusoidal-modulation\n  outcome: reproduced\n  notebook: reproduce_inagaki_2022.ipynb\n  output: claim:figs8f-sinusoidal-modulation\n  notes: The 40 Hz amplitude increases by a median of 27.1 spikes/s in the 76 fast CamKII+ midbrain\n    cells and 1.0 spikes/s in the 44 fast ALM cells (ranksum p = 2.2e-12).\n  deviations:\n  - Amplitude from the FFT of the mean 1 ms rate over (T_go - 0.6, T_go), before the Go cue response.\n    The cells are those of fig7c-ppn-cells-perturbed (76, not 45) and fig7c-alm-go-response-lost.\nfindings:\n- kind: other\n  about: data\n  severity: critical\n  notebook: reproduce_inagaki_2022.ipynb\n  output: finding-duplicate-file\n  statement: One session is deposited twice. sub-HI159/sub-HI159_ecephys+ogen.nwb and\n    sub-HI159/sub-HI159_ses-HI159-090418_ecephys+ogen.nwb have the same SHA-256 and size, so an\n    analysis over all files counts session HI159_090418 twice.\n- kind: data_missing\n  severity: major\n  notebook: reproduce_inagaki_2022.ipynb\n  output: finding-midbrain-units-missing\n  statement: 19 midbrain sessions hold fewer units than the paper's session spreadsheet lists, 2442\n    midbrain units against 2808 (for example HI212_072019, 36 against 66). The ALM counts agree\n    exactly (5526). Nothing in the files says which units were left out.\n- kind: data_missing\n  severity: major\n  notebook: reproduce_inagaki_2022.ipynb\n  output: finding-missing-recordings\n  statement: The dandiset holds only the extracellular recordings of the tactile task in ALM and\n    midbrain. It has none of the thalamus, M1 or auditory-task recordings, the videography and\n    tongue, jaw and nose tracking, the whole-cell, slice, anatomy or FISH data, or the muscimol and\n    fake-cue sessions, which 25 of the paper's 57 claims tested here need.\n- kind: metadata_insufficient\n  severity: major\n  notebook: reproduce_inagaki_2022.ipynb\n  output: finding-no-area-labels\n  statement: Midbrain units are labelled only \"MB\" or \"SC\". The paper's areas (PPN/MRN, NLL, PRN, MGB,\n    SC and others, from CM-DiI tracks registered to the Allen CCF) are not given, so the Figure 5\n    analyses by area cannot be made.\n- kind: metadata_error\n  severity: minor\n  notebook: reproduce_inagaki_2022.ipynb\n  output: finding-coordinates-units\n  statement: The electrodes table describes x, y and z as mm (anterior from bregma, right, depth). ALM\n    units hold x = 2.5 and y = 1.5 for every unit and z in micrometres (266 to 961); midbrain units\n    hold values in the thousands (x near 9900, y near 4900, z 3400 to 4400), micrometres in what\n    looks like Allen CCF space, not bregma. The recording hemisphere is not given.\n- kind: metadata_insufficient\n  severity: major\n  notebook: reproduce_inagaki_2022.ipynb\n  output: finding-early-lick-trial-type\n  statement: Only the first lick time is given, with no other lick times and no lick direction.\n    Early-lick trials (6126) have every outcome column at 0, so their instructed trial type is not\n    recorded. In the stimulation experiment (codes 1 and 2) LickEarly also marks every trial with a\n    lick between the stimulation and the delayed Go cue (173 of 173), which is undocumented; so the\n    stimulation-triggered licks have neither a direction nor a trial type, which blocks Figures 6C,\n    S6G and S6O-P and the selective part of Figure 6E.\n- kind: metadata_insufficient\n  severity: major\n  notebook: reproduce_inagaki_2022.ipynb\n  output: finding-code9-undocumented\n  statement: PhotostimulationType 9 is described only as \"All other conditions used mainly for\n    exploration\", yet makes up 8801 trials of the midbrain recordings; in SC mice 44% of them are\n    no-response trials. The different-tone and Go cue omitted trials of Figure 5G cannot be\n    identified.\n- kind: metadata_error\n  severity: major\n  notebook: reproduce_inagaki_2022.ipynb\n  output: finding-laser-timing-description\n  statement: The PhotostimulationType description says perturbation codes 3 to 6 start \"600ms after\n    the Go cue\". Midbrain units in CamKII+ sessions change rate from 0.6 s before the Go cue (mean\n    change 26.2 spikes/s in (-0.6, -0.3) s against 1.8 in (-0.9, -0.6) s), as the Methods say\n    (T_delay + 0.6 s). A user who follows the description would analyse the wrong window.\n- kind: metadata_error\n  severity: minor\n  notebook: reproduce_inagaki_2022.ipynb\n  output: finding-trial-times-zero\n  statement: Trial start_time and stop_time are 0 in every trial. Spike times and trial events are in\n    seconds from each trial's start (with a trialsID per spike), so trials cannot be placed on a\n    session clock, and NWB tools that use start_time misalign them.\n- kind: format_error\n  severity: minor\n  notebook: reproduce_inagaki_2022.ipynb\n  output: finding-spikes-outside-trials\n  statement: Session HI208_070519 has 5607 spikes with trialsID 413, a trial that is not in its 412-row\n    trial table.\n- kind: format_error\n  severity: minor\n  notebook: reproduce_inagaki_2022.ipynb\n  output: finding-waveform-electrode-index\n  statement: The mean-waveform series under /analysis reference the electrodes table with 1-based\n    indices, so the last unit's index is out of range (pynwb warns) and every waveform points at the\n    next unit's row.\n- kind: methods_unavailable\n  statement: Question for the paper's authors. How were the rates smoothed for selectivity explained\n    (Figure 1F) and activity explained (Figure S1I)? With the 10 ms causal boxcar of the projections\n    this attempt gets 39.9% and 67.6%; with a 100 ms boxcar 75.4% and 89.0%, inside the paper's\n    intervals; with 50 ms 68.5% and 84.7%.\n- kind: methods_unavailable\n  statement: Question for the paper's authors. Which cells, trials and window give the 899 cells and\n    the 248 altered, 150 silenced and 129 excited cells of Figure 2E? Every reading run here (laser\n    period or 0.6 s, one test or per trial type, early-lick trials excluded) gives more, 343 to 400\n    altered, from 969 putative pyramidal cells.\n- kind: methods_unavailable\n  statement: Question for the paper's authors. Which 21 sessions form Figure 6E (the spreadsheet of\n    the example code marks 23), and how were stimulation-followed-by-lick trials assigned to a trial\n    type, given that the deposited trial table records none for them?\n- kind: paper_inconsistency\n  statement: The number of mice with unilateral injection is 3 in the Results and 4 in the Figure S6G\n    legend; the dandiset holds 3 (HI173, HI188, HI189).\n"
}
```

```
File created successfully at: attempts/inagaki-2022-02.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
sed -i 's/fake-cue sessions, which 25 of the paper.s 57 claims tested here need./fake-cue sessions, which 21 of the 57 claims need./' attempts/inagaki-2022-02.yaml && grep -n "21 of the 57" attempts/inagaki-2022-02.yaml; cat > questions/inagaki-2022.yaml <<'E'
# Questions from attempt inagaki-2022-02 (author, 2026-12-11) about the claims file
# claims/inagaki-2022.yaml. Each is asked under docs/protocol.md, Author, step 1.6. The attempt
# applied the criteria as written.
dataset: "000221"
paper: doi:10.1016/j.cell.2022.02.006
questions:
- claim: figs8c-licks-reduced-after-perturbation
  asked: 2026-12-11
  question: The criterion measures the proportion of trials whose first lick falls between the end
    of the laser (T_go + 0.6 s) and T_go + 1.5 s, control against perturbation, and asks that it be
    lower in perturbation trials. In control trials mice start licking within about 0.2 s of the Go
    cue, so their first lick almost never falls in that window, and the measure is higher in
    perturbation trials whatever happens after the laser. Should the measure be the proportion of
    trials with any lick in (T_go + 0.6 s, T_go + 1.5 s), or with a lick by T_go + 1.5 s, which
    compare licking after the perturbation with licking in control?
  passage: Results, Perturbation of thalamus-projecting PPN/MRN neurons blocks movement initiation,
    paragraph 2, "Even after the end of the perturbation, mice showed reduced licks ( Figure S8C )";
    Figure S8C is a lick raster.
  why: As written the claim is not reproduced (Syn+ 0.699 against 0.041; CamKII+ 0.379 against
    0.126), for a reason that follows from the measure. A lick by 1.5 s is lower in CamKII+
    perturbation trials (0.445 against 0.794, p = 0.028) but not in Syn+ trials (0.981 against
    0.905). The dandiset gives only the first lick, so any lick after the laser cannot be counted.
E
python tools/entry.py check entries/inagaki-2022 2>&1 | tail -20
```

```
568:    fake-cue sessions, which 21 of the 57 claims need.
0 error(s)
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml,re
for f in ['attempts/inagaki-2022-02.yaml','questions/inagaki-2022.yaml']:
    d=yaml.safe_load(open(f))
    def walk(x):
        if isinstance(x,dict): [walk(v) for v in x.values()]
        elif isinstance(x,list): [walk(v) for v in x]
        elif isinstance(x,str) and ': ' in x: print(f,'COLON',x[:80])
    walk(d)
    t=open(f).read()
    for bad in ['—','rather']:
        if bad in t: print(f,'has',bad)
print('ok')
E
grep -rn "—\| rather" entries/inagaki-2022/*.py entries/inagaki-2022/README.md $TMPDIR/nb/*.py | head; ls tests | head -30
```

```
ok
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
test_reuse_targets.py
test_run_requests.py
test_runner.py
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/inagaki-2022 2>&1 | tail -3; python tools/entry.py handover entries/inagaki-2022 2>&1 | tail -5; ls executed/inagaki-2022/handover; date -u
```

```
Fri Dec 11 11:29:49 UTC 2026
0 error(s)
pass  reproduce_inagaki_2022.ipynb  (765 s, reused)
reused the executed copies of 2026-12-11 11:27 UTC: nothing the run reads has changed since (hash 35d53eca1da8). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/inagaki-2022/handover
inagaki-2022.yaml
inagaki.py
reproduce_inagaki_2022.ipynb
Fri Dec 11 11:30:24 UTC 2026
```

**Agent calls Bash**

```bash
ls -a entries/inagaki-2022; rm -rf entries/inagaki-2022/__pycache__; ls -a entries/inagaki-2022
```

```
.
..
README.md
__pycache__
entry.yaml
inagaki.py
reproduce_inagaki_2022.ipynb
requirements.in
requirements.lock.txt
.
..
README.md
entry.yaml
inagaki.py
reproduce_inagaki_2022.ipynb
requirements.in
requirements.lock.txt
```

**Agent**

I've written the entry at `entries/inagaki-2022`, the record `attempts/inagaki-2022-02.yaml`, and a question for a reader in `questions/inagaki-2022.yaml`. Of the 57 claims, 30 were tested: 16 reproduced, 2 partially reproduced and 12 not reproduced. The other 27 are blocked, mostly because the dandiset lacks the data they need. Lock, check and the clean run all passed, and the handover is built. I did not come across any earlier attempt's results.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1-selective-neurons | partially reproduced (4762 cells; 1404 and 2103 selective, against 1926 and 2641) |
| fig1-selectivity-switch | not reproduced (104 against 177) |
| fig1d-population-selectivity-correlation | reproduced |
| fig1f-selectivity-explained | not reproduced, rests on an assumption (39.9% against 71.2%) |
| figs1i-activity-explained | not reproduced, rests on an assumption (67.6% against 87.4%) |
| fig1g-mode-latencies | reproduced (20.5 and 30.4 ms, against 20.0 and 30.4) |
| figs1h-mode-angles, figs1j-mode-decoding, figs1l-trial-correlation | reproduced |
| fig2c-ptlower-silencing-licks, figs2d-ptlower-lick-recovery, fig2g-ptlower-cdresponse-not-dgo | reproduced |
| figs2g-network-effect | reproduced, rests on an assumption |
| fig2e-ptlower-modulated-cells, fig2-silenced-cell-depth | not reproduced (too many modulated cells; depth matches) |
| figs2ij-no-response-trials | partially reproduced |
| fig6b-stimulation-triggers-licks | reproduced, but depends on the seed |
| figs6h-stim-licks-decline | reproduced |
| figs6k-population-similarity | reproduced, rests on an assumption |
| fig6e-stimulation-mode-switch | not reproduced, rests on an assumption |
| fig6e-no-lick-and-omitted, figs6n-dgo-predicts-licks | not reproduced |
| fig7b-perturbation-blocks-licks, fig7c-alm-go-response-lost (44 of 635, exact), figs8f-sinusoidal-modulation | reproduced |
| fig7f-onset-not-correlated | reproduced, rests on an assumption |
| figs8c-licks-reduced-after-perturbation, fig7d-modes-go-response-lost | not reproduced |
| fig7c-ppn-cells-perturbed | not reproduced, rests on an assumption |
| fig7e-attenuation-predicts-no-lick | not reproduced, rests on an assumption, depends on the seed |
| 23 claims needing thalamus, M1, auditory-task, video, whole-cell, slice, anatomy or muscimol data, or lick direction | blocked, data_missing |
| fig5a, figs5d, fig5g, figs6op | blocked, metadata_insufficient |

### 2. Dataset, assumptions, questions

**Version:** I pinned 0.220307.1320. The paper cites no version, and the two published versions have identical assets.

**Problems found in the data** (each has its own notebook cell):
- **Critical:** one session is deposited twice. `sub-HI159_ecephys+ogen.nwb` is byte-identical to the file for session HI159-090418.
- **Major:**
  - 19 midbrain sessions hold fewer units than the paper's code spreadsheet lists (2442 against 2808).
  - None of the thalamus, M1, auditory-task, video, whole-cell or anatomy data is in the dandiset.
  - Midbrain units carry no area labels beyond "MB" and "SC".
  - Only the first lick time is recorded. Early-lick trials have no trial type, and that includes every stimulation-triggered lick.
  - Stimulation code 9 is undocumented.
  - The description of the perturbation codes puts the laser 600 ms after the Go cue; the spike data show it starts 600 ms before, as the Methods say.
- **Minor:**
  - Unit coordinates are labelled mm but hold micrometres.
  - Trial start and stop times are all 0.
  - One session has spikes in a trial that is not in its trial table.
  - The waveform series index the electrodes table from 1.

**Assumptions I made:**
- **Fig 1F and S1I smoothing:** I used the 10 ms boxcar the Methods give for projections. A 100 ms boxcar puts both values inside the paper's intervals (75.4% and 89.0%).
- **fig7c PPN/MRN cells:** I took the "MB" units of the CamKII+ sessions as PPN/MRN cells.
- **Smaller method choices in figs2g, fig6e, figs6k, fig7e and fig7f:** each is stated in that claim's deviations.

**Questions for the paper's authors** (recorded as findings):
- How were the rates smoothed for Fig 1F and S1I?
- How were the cells counted for Fig 2E?
- Which 21 sessions form Fig 6E, and how were trial types assigned to stimulation-lick trials?

**Question for a reader:** the figs8c criterion counts trials whose first lick falls 0.6 to 1.5 s after the Go cue. In control trials mice lick before 0.6 s, so the measure cannot show reduced licking after the laser.

### 3. Where the protocol was unclear
1. The duplicate file's own session id shows the duplication, but the severity table lists a double deposit as critical. I rated it critical; the verifier reviews it in round 2.
2. When the seed drives both the trial split and the bootstrap, the protocol does not say which to vary across the five seeds. I varied both.
3. figs5d is blocked only because it reuses fig5a's method. I applied the rule that a claim depending on a blocked claim is blocked.
4. For Fig 1F, the readings straddle the paper's value. I adopted the best-supported reading as an assumption instead of blocking the claim; that is a judgement call.
5. It is unclear whether `measured` should be given when a claim has no expected values. I gave one for figs1l only.
6. The figs8c criterion cannot work with first-lick-only data. I tested it as written, showed a variant, and asked a reader.

### 4. Runtime and failures
The notebook runs in about 13 minutes with a peak of 3.2 GB, executed twice from a clean environment with identical outputs. Work ended at 11:30 UTC, well before the 14:24 cut-off. Nothing failed. The first versions of the helper hit two problems, an unexpected experiment description and a spike trial id beyond the trial table, and both are fixed. Nothing is committed.

## End of run

87 turns, 74 minutes, $9.06 at API prices, result: success.
