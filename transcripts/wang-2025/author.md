# wang-2025 · author · run 49083362959

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs entries attempts claims paper; wc -l docs/protocol.md README.md docs/design.md
```

```
Sun Dec 13 07:49:52 UTC 2026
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
[... 1387 more lines not kept]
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
cat claims/wang-2025.yaml; cat papers/datasets/wang-2025.yaml; ls papers/author-notes | grep wang; ls questions | grep wang
```

```
<persisted-output>
Output too large (63.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4184e1be-d0c3-411e-9a5c-ee13b6ba71db/tool-results/bgnviihwf.txt

Preview (first 2KB):
# Claims for Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025), "Brain-wide
# analysis reveals movement encoding structured across and within brain areas", Nature Neuroscience,
# doi:10.1038/s41593-025-02114-x, on dandiset 000363 (Mesoscale Activity Map Dataset), which the
# paper reuses.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-20,
# protocol as stated in docs/protocol.md (pilot-18).
#
# Text read. The version of record (published 18 November 2025, open access), full text from the
# publisher's page: main text, figure legends, Methods, Extended Data Figs. 1 to 10 legends. The
# Supplementary Information PDF (41593_2025_2114_MOESM1_ESM.pdf; Supplementary Discussion on the
# session-independent autoencoder, Supplementary Table 1 on thalamic nuclei, Supplementary Figs. 1
# and 2) was read from its extracted text in the same file. The Reporting Summary and the three
# Supplementary Videos were not read; no claim rests on them. Figures were not opened; every
# number used below is printed in the text or a legend.
#
# Code read. github.com/druckmann-lab/MapVideoAnalysis at commit 7d27624 (7d276243db16db5af6da68a48de7720ef77007c2),
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/wang-2025.yaml"
}
```

```
1	# Claims for Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025), "Brain-wide
2	# analysis reveals movement encoding structured across and within brain areas", Nature Neuroscience,
3	# doi:10.1038/s41593-025-02114-x, on dandiset 000363 (Mesoscale Activity Map Dataset), which the
4	# paper reuses.
5	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-20,
6	# protocol as stated in docs/protocol.md (pilot-18).
7	#
8	# Text read. The version of record (published 18 November 2025, open access), full text from the
9	# publisher's page: main text, figure legends, Methods, Extended Data Figs. 1 to 10 legends. The
10	# Supplementary Information PDF (41593_2025_2114_MOESM1_ESM.pdf; Supplementary Discussion on the
11	# session-independent autoencoder, Supplementary Table 1 on thalamic nuclei, Supplementary Figs. 1
12	# and 2) was read from its extracted text in the same file. The Reporting Summary and the three
13	# Supplementary Videos were not read; no claim rests on them. Figures were not opened; every
14	# number used below is printed in the text or a legend.
15	#
16	# Code read. github.com/druckmann-lab/MapVideoAnalysis at commit 7d27624 (7d276243db16db5af6da68a48de7720ef77007c2),
17	# the repository the paper links (Zenodo doi:10.5281/zenodo.16740762). It holds the package
18	# VideoAnalysisUtils (ridge prediction and explained variance, functions_for_r2.py; single-neuron
19	# choice and movement AUCs, functions_for_auc.py; area selection, nearest-neighbour and spatial
20	# uniformity tests, functions.py; figure classes and their statistics, plotting_utils.py, where
[... 913 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/wang-2025.yaml",
 "offset": 933
}
```

```
933	    marker) over the delay epoch per trial, compared between the two video groups within each choice
934	    at p < 0.05; the test is not named, readings are a two-sided Mann-Whitney U test and a two-sided
935	    Welch t-test. Reproduced when, under one reading, both counts are within tolerance. The 80
936	    sessions are reported against the paper's count.
937	  depends_on:
938	  - fig6a-choice-from-video
939	- id: fig7c-modulation-nonuniform
940	  statement: The proportions of choice-modulated and uninstructed movement-modulated neurons, and the
941	    relative strength of the two kinds of modulation, vary across the brain, although the two types
942	    are intermingled within each area.
943	  source: Results, Activity related to uninstructed movement and decision-making, paragraph 3; Figure
944	    7c,d; Extended Data Fig. 9
945	  quote: The relative proportions of choice-modulated and uninstructed movement-modulated neurons varied
946	    across the brain (Fig. 7c,d and Extended Data Fig. 9 ; AUC test against spatial uniformity, P <
947	    0.001), but the two types of neurons were spatially intermingled within each area.
948	  statistics:
949	  - about: choice AUC and uninstructed movement AUC
950	    test: test against spatial uniformity (one-way F across 0.5 mm voxels, shuffle null)
951	    p: 0.001
952	    p_relation: "<"
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/dandi.md; sed -n 1,80p README.md; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in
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
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -150; cat entries/fouke-2025/README.md | head -60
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
ls schemas; grep -l "protocol: pilot-1[89]\|protocol: pilot-20" attempts/*.yaml | head; ls tools
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
attempts/adams-2017-01.yaml
attempts/allen-2026-01.yaml
attempts/alonso-2020-01.yaml
attempts/alvarez-estevez-2022-01.yaml
attempts/amjad-2025-02.yaml
attempts/andreassen-2022-01.yaml
attempts/arbabi-2023-01.yaml
attempts/arbabi-2023-02.yaml
attempts/beinlich-2024-01.yaml
attempts/bhogal-2017-01.yaml
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "protocol: pilot-20" attempts/*.yaml | head -3; grep -l "protocol: pilot-19" attempts/*.yaml | head -3; cat papers/datasets/wang-2025.yaml
```

```
attempts/adams-2017-01.yaml
attempts/alvarez-estevez-2022-01.yaml
attempts/arbabi-2023-01.yaml
attempts/allen-2026-01.yaml
attempts/alonso-2020-01.yaml
attempts/andreassen-2022-01.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41593-025-02114-x
title: Brain-wide analysis reveals movement encoding structured across and within brain areas.
datasets:
- archive: dandi
  id: '000363'
  relation: reuses
```

**Agent calls Bash**

```bash
cat attempts/adams-2017-01.yaml | head -200; ls entries/adams-2017; cat entries/adams-2017/entry.yaml
```

```
schema_version: 3
id: adams-2017-01
datasets:
- archive: physionet
  id: tappy
  version: 1.0.0
  doi: 10.13026/c2k08d
  relation: primary
paper: doi:10.1371/journal.pone.0188226
date: 2026-12-03
entry: adams-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
[... 210 more lines not kept]
```

**Agent**

Now surveying DANDI:000363.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://api.dandiarchive.org/api/dandisets/000363/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/000363/versions/?page_size=50" | python -c "import json,sys; d=json.load(sys.stdin); [print(v['version'],v['created'],v['status'],v.get('asset_count'),v.get('size')) for v in d['results']]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; for v in 0.230822.0128 0.231012.2129; do curl -s "https://api.dandiarchive.org/api/dandisets/000363/versions/$v/assets/?page_size=200" > assets_$v.json; python -c "
import json; d=json.load(open('assets_$v.json')); r=d['results']; print('$v', len(r), d.get('next'))
for a in r[:8]: print(a['path'], a['size'])
import collections; print(sum(a['size'] for a in r)/1e9)
"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://zenodo.org/api/records/16740783 | python -c "
import json,sys; d=json.load(sys.stdin); print(d['metadata']['title'], d['metadata'].get('version'), d.get('doi'))
for f in d['files']: print(f['key'], f['size'])
"; curl -s https://zenodo.org/api/records/16740762 | python -c "
import json,sys; d=json.load(sys.stdin); print(d['metadata']['title'], d.get('doi'))
for f in d['files']: print(f['key'], f['size'])
"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python -c "import fsspec, remfile, h5py, pynwb, sklearn; print('ok')" 2>&1; which uv python; python --version
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fsspec, remfile, h5py, pynwb, sklearn; print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'fsspec'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
Python 3.13.18
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q remfile h5py pynwb numpy scipy pandas scikit-learn requests matplotlib nbformat nbclient ipykernel 2>&1 | tail -2; python -c "import remfile,h5py,pynwb,sklearn;print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > lszip.py <<'EOF'
import remfile, zipfile
u="https://zenodo.org/records/16740783/files/MapVideoAnalysisProcessedData.zip?download=1"
f=remfile.File(u)
z=zipfile.ZipFile(f)
for i in z.infolist(): print(i.filename, i.file_size, i.compress_size)
EOF
time python lszip.py | head -100; python lszip.py | wc -l
```

```
area2anno.json 23875 3920
auc_analysis.pickle 2086689482 1012151275
auc_delay_data_new.pickle 13576659 1024011
cal4cat-delay.pickle 1239204 546723
combined_methods_r2_new.pickle 14287412 2013323
e2e_saliency_map_session_goode2e_bad_other.pickle 2151902 1116393
example_e2e_data.pickle 759798695 176429990
example_e2e_data_response.pickle 220532850 52085884
example_images.npy 268928 64386
fig6_example_jaw_data.pickle 519414 473348
fig6_example_marker.pickle 4908782 3216023
fig6_example_neurons.pickle 83872721 1499289
mousebrainontology_2.csv 51129 11437
mousebrainontology_heirarchy_cortexMaskExclusions21_sc.xlsx 52852 49151
nn_and_shuffle_r2_thalamus_subnuclei_new.pkl 57038217 37614487
r2_embed_cv_timeshift_long.pkl 1279396661 336378224
s1_like_neuron_fr.pkl 281878705 9809674
SC035_20200108_right_Medulla.pickle 217412832 155806767
session_latents.pkl 91290039 85810583
ephys_for_e2e/ 0 0
[... 20 more lines not kept]
```

**Agent**

The authors' Zenodo deposit holds `session_latents.pkl` (possibly the autoencoder embeddings). Inspecting it and an NWB file.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > peek.py <<'EOF'
import remfile, zipfile, pickletools, io, time
u="https://zenodo.org/records/16740783/files/MapVideoAnalysisProcessedData.zip?download=1"
z=zipfile.ZipFile(remfile.File(u))
t=time.time()
b=z.read('session_latents.pkl'); print(len(b), time.time()-t)
g=set()
for op,arg,pos in pickletools.genops(b):
    if op.name in ('GLOBAL','STACK_GLOBAL'): g.add((op.name,arg))
    if op.name in ('SHORT_BINUNICODE','BINUNICODE') and len(g)<0: pass
print(g)
strs=[arg for op,arg,pos in pickletools.genops(b) if op.name in ('SHORT_BINUNICODE','BINUNICODE','UNICODE')]
print(len(strs), strs[:60])
open('session_latents.bytes','wb').write(b)
EOF
python peek.py
```

```
91290039 33.67733979225159
{('GLOBAL', 'numpy dtype'), ('GLOBAL', 'numpy.core.multiarray scalar'), ('GLOBAL', 'numpy ndarray'), ('GLOBAL', 'numpy.core.multiarray _reconstruct')}
108 ['U12', '<', 'f4', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U15', 'U15', 'U15', 'U15', 'U15', 'U15', 'U16', 'U16', 'U16', 'U16', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12', 'U12']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import pickle,numpy as np
d=pickle.loads(open('session_latents.bytes','rb').read())
print(type(d), len(d) if hasattr(d,'__len__') else '')
if isinstance(d,dict):
  for k,v in list(d.items())[:10]: print(repr(k), type(v), getattr(v,'shape',None), getattr(v,'dtype',None))
  print(list(d.keys())[:120])
"
```

```
<class 'dict'> 106
np.str_('SC026_080519') <class 'list'> None None
np.str_('SC026_080619') <class 'list'> None None
np.str_('SC026_080819') <class 'list'> None None
np.str_('SC027_072919') <class 'list'> None None
np.str_('SC027_073019') <class 'list'> None None
np.str_('SC027_073119') <class 'list'> None None
np.str_('SC027_080119') <class 'list'> None None
np.str_('SC027_080319') <class 'list'> None None
np.str_('SC027_080419') <class 'list'> None None
np.str_('SC030_100319') <class 'list'> None None
[np.str_('SC026_080519'), np.str_('SC026_080619'), np.str_('SC026_080819'), np.str_('SC027_072919'), np.str_('SC027_073019'), np.str_('SC027_073119'), np.str_('SC027_080119'), np.str_('SC027_080319'), np.str_('SC027_080419'), np.str_('SC030_100319'), np.str_('SC030_100419'), np.str_('SC030_100519'), np.str_('SC031_102119'), np.str_('SC031_102319'), np.str_('SC032_121819'), np.str_('SC032_121919'), np.str_('SC032_122019'), np.str_('SC033_111319'), np.str_('SC033_111419'), np.str_('SC033_111519'), np.str_('SC035_010720'), np.str_('SC035_010820'), np.str_('SC035_010920'), np.str_('SC035_011020'), np.str_('SC038_111919_s4'), np.str_('SC038_111919_s5'), np.str_('SC038_112019_s6'), np.str_('SC038_112019_s7'), np.str_('SC038_112119_s8'), np.str_('SC038_112119_s9'), np.str_('SC038_112219_s10'), np.str_('SC038_112219_s11'), np.str_('SC038_112319_s12'), np.str_('SC038_112319_s13'), np.str_('SC043_092220'), np.str_('SC043_092320'), np.str_('SC043_092420'), np.str_('SC043_092520'), np.str_('SC045_121020'), np.str_('SC045_121120'), np.str_('SC045_121420'), np.str_('SC045_121720'), np.str_('SC045_121820'), np.str_('SC048_010121'), np.str_('SC048_010321'), np.str_('SC048_010421'), np.str_('SC048_122520'), np.str_('SC048_122620'), np.str_('SC048_122920'), np.str_('SC048_123020'), np.str_('SC048_123120'), np.str_('SC049_010721'), np.str_('SC049_010821'), np.str_('SC049_011021'), np.str_('SC049_011121'), np.str_('SC049_011221'), np.str_('SC049_011321'), np.str_('SC050_022521'), np.str
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import pickle,numpy as np
d=pickle.loads(open('session_latents.bytes','rb').read())
for k in list(d)[:3]:
  v=d[k]; print(k, len(v))
  for x in v: print('  ', type(x), getattr(x,'shape',None), getattr(x,'dtype',None), (x[:5] if hasattr(x,'shape') and x.ndim==1 else ''))
"
```

```
SC026_080519 16
   <class 'numpy.ndarray'> (120, 112) float32 
   <class 'numpy.ndarray'> (120, 112) float32 
   <class 'numpy.ndarray'> (120, 112) float32 
   <class 'numpy.ndarray'> (120, 112) float32 
   <class 'numpy.ndarray'> (120, 112) float32 
   <class 'numpy.ndarray'> (120, 112) float32 
   <class 'numpy.ndarray'> (120, 112) float32 
   <class 'numpy.ndarray'> (120, 112) float32 
   <class 'numpy.ndarray'> (120, 112) float32 
   <class 'numpy.ndarray'> (120, 112) float32 
   <class 'numpy.ndarray'> (120, 112) float32 
   <class 'numpy.ndarray'> (120, 112) float32 
   <class 'numpy.ndarray'> (120, 112) float32 
   <class 'numpy.ndarray'> (120, 112) float32 
   <class 'numpy.ndarray'> (120, 112) float32 
   <class 'numpy.ndarray'> (120, 112) float32 
SC026_080619 16
   <class 'numpy.ndarray'> (120, 112) float32 
   <class 'numpy.ndarray'> (120, 112) float32 
[... 32 more lines not kept]
```

**Agent**

`session_latents.pkl` holds 16 maps of 120×112 per session, which look like the autoencoder's decoder weights. It does not hold per-trial embeddings. Next I'm opening an NWB file.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > nwbpeek.py <<'EOF'
import json, remfile, h5py, time, sys
v=sys.argv[1]; i=int(sys.argv[2])
a=json.load(open(f'assets_{v}.json'))['results'][i]
print(a['path'], a['size'])
url=f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"
import requests
s3=requests.head(url, allow_redirects=True).url
f=h5py.File(remfile.File(s3),'r')
def walk(g, p=''):
    for k in g:
        o=g[k]
        if isinstance(o,h5py.Dataset):
            print(p+'/'+k, o.shape, o.dtype, dict((kk,str(vv)[:60]) for kk,vv in o.attrs.items() if kk in ('unit','conversion','rate','description')))
        else:
            print(p+'/'+k+'/', dict((kk,str(vv)[:80]) for kk,vv in o.attrs.items() if kk in ('neurodata_type','description')))
            if k not in ('electrodes',) : walk(o, p+'/'+k)
walk(f)
EOF
python nwbpeek.py 0.230822.0128 0 2>&1 | grep -v "^/acquisition.*_index" | head -150
```

```
sub-440956/sub-440956_ses-20190208T133600_behavior+ecephys+ogen.nwb 133774838
/acquisition/ {}
/acquisition/BehavioralEvents/ {'neurodata_type': 'BehavioralEvents'}
/acquisition/BehavioralEvents/delay_start_times/ {'description': 'Timestamps for event type: delay - Start Time', 'neurodata_type': 'TimeSeries'}
/acquisition/BehavioralEvents/delay_start_times/data (505,) float64 {'conversion': '1.0', 'unit': 'a.u.'}
/acquisition/BehavioralEvents/delay_start_times/timestamps (505,) float64 {'unit': 'seconds'}
/acquisition/BehavioralEvents/delay_stop_times/ {'description': 'Timestamps for event type: delay - Stop Time', 'neurodata_type': 'TimeSeries'}
/acquisition/BehavioralEvents/delay_stop_times/data (505,) float64 {'conversion': '1.0', 'unit': 'a.u.'}
/acquisition/BehavioralEvents/delay_stop_times/timestamps (505,) float64 {'unit': 'seconds'}
/acquisition/BehavioralEvents/go_start_times/ {'description': 'Timestamps for event type: go - Start Time', 'neurodata_type': 'TimeSeries'}
/acquisition/BehavioralEvents/go_start_times/data (480,) float64 {'conversion': '1.0', 'unit': 'a.u.'}
/acquisition/BehavioralEvents/go_start_times/timestamps (480,) float64 {'unit': 'seconds'}
/acquisition/BehavioralEvents/go_stop_times/ {'description': 'Timestamps for event type: go - Stop Time', 'neurodata_type': 'TimeSeries'}
/acquisition/BehavioralEvents/go_stop_times/data (480,) float64 {'conversion': '1.0', 'unit': 'a.u.'}
/acquisition/BehavioralEvents/go_stop_times/timestamps (480,) float64 {'unit': 'seconds'}
/acquisition/BehavioralEvents/left_lick_times/ {'description': 'Timestamps for event type: left lick', 'neurodata_type': 'TimeSeries'}
/acquisition/BehavioralEvents/left_lick_times/data (3130,) float64 {'conversion': '1.0', 'unit': 'a.u.'}
/acquisition/BehavioralEvents/left_lick_times/timestamps (3130,) float64 {'unit': 'seconds'}
/acquisition/BehavioralEvents/photostim_start_times/ {'description': 'Timestamps of the photo-stimulation and the corresponding powers (in mW) being a
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python nwbpeek.py 0.230822.0128 0 2>&1 | grep -E "^/units|electrodes" | head -60; python -c "
import json; r=json.load(open('assets_0.230822.0128.json'))['results']
import collections; print(collections.Counter(a['path'].split('/')[0] for a in r).most_common()); print(len(set(a['path'].split('/')[0] for a in r)))"
```

```
/general/extracellular_ephys/electrodes/ {'description': 'metadata about extracellular electrodes', 'neurodata_type': 'DynamicTable'}
/units/ {'description': 'Autogenerated by NWBFile', 'neurodata_type': 'Units'}
/units/amplitude_cutoff (1735,) float64 {'description': 'Estimate of miss rate based on amplitude histogram'}
/units/anno_name (1735,) object {'description': 'brain region annotation of the classified unit'}
/units/avg_firing_rate (1735,) float64 {'description': '(Hz)'}
/units/classification (1735,) object {'description': 'single unit classification label ("good"/"unlabelled")'}
/units/cumulative_drift (1735,) float64 {'description': 'Cumulative change in spike depth throughout recording'}
/units/d_prime (1735,) float64 {'description': 'Classification accuracy based on LDA'}
/units/drift_metric (1735,) float64 {'description': ''}
/units/duration (1735,) float64 {'description': ''}
/units/electrode_group (1735,) object {'description': 'the electrode group that each spike unit came from'}
/units/electrodes (1735,) int64 {'description': 'the electrodes that each spike unit came from'}
/units/electrodes_index (1735,) uint16 {'description': "Index for VectorData 'electrodes'"}
/units/halfwidth (1735,) float64 {'description': ''}
/units/id (1735,) int32 {}
/units/is_good_trials (1735, 160) bool {'description': 'boolean array specifying for each trial if it is manually an'}
/units/isi_violation (1735,) float64 {'description': ''}
/units/isolation_distance (1735,) float64 {'description': 'Distance to nearest cluster in Mahalanobis space'}
/units/l_ratio (1735,) float64 {'description': ''}
/units/left_trials_drift_metric (1735,) float64 {'description': ''}
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "calinski|decod|0\.65|logistic|choice from|uninstructed movements \(|nose" 10.1038-s41593-025-02114-x.txt | head -60; wc -l 10.1038-s41593-025-02114-x.txt
```

```
<persisted-output>
Output too large (88.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4184e1be-d0c3-411e-9a5c-ee13b6ba71db/tool-results/b3jzmzckn.txt

Preview (first 2KB):
18:Hernandez, A. et al. Decoding a perceptual decision process across cortex. Neuron 66, 300–314 (2010).
96:Batty, E. et al. BehaveNet: nonlinear embedding and Bayesian neural decoding of behavioral videos. In 33rd Conference on Neural Information Processing Systems (NeurIPS 2019) https://papers.nips.cc/paper_files/paper/2019/file/a10463df69e52e78372b724471434ec9-Paper.pdf (2019).
242:Download PDF Subjects Computational neuroscience Motor control Abstract Movement-related activity has been detected across much of the brain, including sensory and motor regions. However, much remains unknown regarding the distribution of movement-related activity across brain regions, and how this activity relates to neural computation. Here we analyzed movement-related activity in brain-wide recordings of more than 50,000 neurons in mice performing a decision-making task. We used multiple machine learning methods to predict neural activity from videography and found that movement-related signals differed across areas, with stronger movement signals close to the motor periphery and in motor-associated subregions. Delineating activity that predicts or follows movement revealed fine-scale structure of sensory and motor encoding across and within brain areas. Through single-trial video-based predictions of behavior, we identified activity modulation by uninstructed movements and their impact on choice-related activity analysis. Our work provides a map of movement encoding across the brain and approaches for linking neural activity, uninstructed movements and decision-making. Similar content being viewed by others A brain-wide map of neural activity during complex behaviour Article Open access 03 September 2025 How distributed is the brain-wide network that i
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; python3 - <<'EOF'
import re
t=open('10.1038-s41593-025-02114-x.txt').read()
for pat in ['Calinski','0.65','Trial selection','Data availability','DANDI','Session selection','Defining choice','Fig. 6e','marker-based approach,','single markers']:
    for m in re.finditer(re.escape(pat), t):
        print('==',pat, m.start()); print(t[max(0,m.start()-600):m.start()+900].replace('\n',' ')); print()
EOF
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4184e1be-d0c3-411e-9a5c-ee13b6ba71db/tool-results/bqqll3gkm.txt

Preview (first 2KB):
== Calinski 40151
ent with the choice being easily decodable from video of directional licking. Notably, predictive accuracy was highly variable across sessions in the sample and delay epochs (Fig. 6a–c ). Future behavior was predictable from videos in some sessions, but not in others. In other words, animals were highly heterogenous in the extent they exhibited uninstructed, trial-type-related movements. Variability in predictability of actions from video was smaller within mice than across mice, consistent with the notion that individual animals adopted relatively consistent uninstructed movements (Fig. 6d , Calinski–Harabasz clustering score 41 for clustering of within-animal points 10.45, compared with null model value of 1.02 ± 0.37 s.d.; higher scores correspond to stronger clustering, P < 0.001; Methods ). Fig. 6: Prediction of single-trial behavior directly from video. a , Prediction accuracy of single-trial behavior from videos through embedding pipeline. Accuracy quantified through ROC AUC ( y axis). Thick line indicates across session mean. Shaded area indicates standard deviation. b , Histogram of prediction accuracy during the sample epoch across sessions. c , Single sessions examples. Each panel corresponds to a single session, and each session is taken from a different mouse. d , Sample epoch prediction across all sessions and mice. Each x -axis location corresponds to an individual mouse. Each circle is a session. e , Prediction from single markers during the delay epoch. Each 

== Calinski 42954
...
</persisted-output>
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4184e1be-d0c3-411e-9a5c-ee13b6ba71db/tool-results/bqqll3gkm.txt"
}
```

```
1	== Calinski 40151
2	ent with the choice being easily decodable from video of directional licking. Notably, predictive accuracy was highly variable across sessions in the sample and delay epochs (Fig. 6a–c ). Future behavior was predictable from videos in some sessions, but not in others. In other words, animals were highly heterogenous in the extent they exhibited uninstructed, trial-type-related movements. Variability in predictability of actions from video was smaller within mice than across mice, consistent with the notion that individual animals adopted relatively consistent uninstructed movements (Fig. 6d , Calinski–Harabasz clustering score 41 for clustering of within-animal points 10.45, compared with null model value of 1.02 ± 0.37 s.d.; higher scores correspond to stronger clustering, P < 0.001; Methods ). Fig. 6: Prediction of single-trial behavior directly from video. a , Prediction accuracy of single-trial behavior from videos through embedding pipeline. Accuracy quantified through ROC AUC ( y axis). Thick line indicates across session mean. Shaded area indicates standard deviation. b , Histogram of prediction accuracy during the sample epoch across sessions. c , Single sessions examples. Each panel corresponds to a single session, and each session is taken from a different mouse. d , Sample epoch prediction across all sessions and mice. Each x -axis location corresponds to an individual mouse. Each circle is a session. e , Prediction from single markers during the delay epoch. Each 
3	
4	== Calinski 42954
5	ntary Video 2 ) but performed stereotypical swinging of the paw in lick-left trials of the next day (Supplementary Video 3 ). To allow more interpretable analysis of the movements that predicted choice, we repeated the choice prediction analysis using single markers, instead of embeddings of the full video. Despite the weaker predictive power of single markers (response epoch: marker: 0.88 ± 0.01 s.e.m., n = 106 sessions; embedding: 0.96 ± 0.00 s.e
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; python3 - <<'EOF'
t=open('10.1038-s41593-025-02114-x.txt').read()
i=t.find('For analyses involving behavioral prediction'); print(t[i:i+1500]); print('----')
for pat in ['DeepLabCut','Firing rates','40 ms','video prediction (obtained']:
    i=t.find(pat, 60000); print('==',pat,i); print(t[i-300:i+1500]); print()
EOF
```

```
For analyses involving behavioral prediction (Figs. 6 and 7 and Extended Data Figs. 7 and 9 ), we selected only correct trials and used 20-fold stratified cross-validation. Thalamic nuclei For Fig. 3 and Extended Data Fig. 4 the following subregion definitions were used, based on the Allen ontology: CN, central lateral nucleus; central medial nucleus; MD, mediodorsal nucleus of thalamus; PC, paracentral nucleus; PO, posterior complex of the thalamus; VAL, ventral anterior-lateral complex of the thalamus; VM, ventral medial nucleus of the thalamus; VP, ventral posterior complex of the thalamus; ventral posterolateral nucleus of the thalamus, parvicellular part; ventral posteromedial nucleus of the thalamus; ventral posteromedial nucleus of the thalamus, parvicellular part. Epoch-averaged explained variance To calculate epoch average explained variance we first calculated the explained variance for each time point and test-fold separately. Then, we rectified the explained variance scores by setting all negative values to 0. After this, the folds were averaged. Finally, we averaged the time points within the relevant epoch (sample, delay or response). To avoid edge effects and compare the same time points (for neural activity) across all time-shifts, we excluded the first and last 150 ms of each epoch when taking the average. We filtered out neurons with very low explained variances (below 0.01); the results were not sensitive to the exact value of this threshold. Identifying ne
----
== DeepLabCut 79430
s.cc/paper_files/paper/2019/file/a10463df69e52e78372b724471434ec9-Paper.pdf (2019). Hausmann, S. B., Vargas, A. M., Mathis, A. & Mathis, M. W. Measuring and modeling the motor system with machine learning. Curr. Opin. Neurobiol. 70 , 11–23 (2021). Article CAS PubMed Google Scholar Mathis, A. et al. DeepLabCut: markerless pose estimation of user-defined body parts with deep learning. Nat. Neurosci. 21 , 1281–1289 (2018). Article CAS PubMed Google Scholar Hill, D. N., Cur
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; python3 - <<'EOF'
t=open('10.1038-s41593-025-02114-x.txt').read()
i=t.find('Methods Animals'); 
if i<0: i=t.find('Methods ',50000)
for pat in ['marker','Marker']:
    import re
    for m in re.finditer(pat, t[55000:75000]):
        s=55000+m.start(); print(s, t[s-200:s+400].replace('\n',' ')); print()
EOF
```

```
56638 els is poor interpretability. If the goal is to understand the different aspects of movements neurons are tuned to, we believe the autoencoder-based embedding space approach is more favorable. Unlike marker-based methods that require specific body parts to be defined in advance for tracking, the autoencoder extracts the aspects of movement that are then tracked in the embedding space directly from data, which can be beneficial since it is difficult to put in place reasonable priors for the range of movements that might modulate neural activity. Additionally, the embedding space can be trained 

60047 n), achieving a pixel resolution of 71 µm. For analysis, only the side-view frames were used. We used DeepLabCut 24 to obtain the positions of the jaw, paws and tongue. We refer to these positions as markers. We manually labeled about 2,800 frames, and trained the model using this software, and we used the same model across all sessions. Although these markers were mostly reliable, we found outliers that harmed the prediction of firing rates or animal behavior. We identified outliers by a five-sigma threshold on velocity across frames and imputed outliers from nearby frames. When the tongue wa

60202 s and tongue. We refer to these positions as markers. We manually labeled about 2,800 frames, and trained the model using this software, and we used the same model across all sessions. Although these markers were mostly reliable, we found outliers that harmed the prediction of firing rates or animal behavior. We identified outliers by a five-sigma threshold on velocity across frames and imputed outliers from nearby frames. When the tongue was occluded while it was in the mouth, as was typically the case before the response epoch, we set the tongue position to its mean value. We note that other

63996 inear output layer was connected to the end of the last residual block with output size equal to the number of neurons to be predicted in the session. Prediction of neura
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import json, remfile, h5py, requests, time
r=json.load(open('assets_0.231012.2129.json'))['results']
img=[a for a in r if '+image' in a['path']]; print(len(img), sum(a['size'] for a in img)/1e12, 'TB')
a=img[0]; print(a['path'])
s3=requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/", allow_redirects=True).url
f=h5py.File(remfile.File(s3),'r')
acq=f['acquisition']
for k in acq:
    o=acq[k]; print(k, dict(o.attrs).get('neurodata_type'))
    if 'data' in o: d=o['data']; print('  ', d.shape, d.dtype, d.chunks, d.compression)
    if 'external_file' in o: print('  ext', o['external_file'][:])
EOF
```

```
<persisted-output>
Output too large (61.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4184e1be-d0c3-411e-9a5c-ee13b6ba71db/tool-results/bx11ezvuq.txt

Preview (first 2KB):
Sun Dec 13 07:52:56 UTC 2026
71 28.853668627855 TB
sub-440957/sub-440957_ses-20190214T144611_behavior+ecephys+image+ogen.nwb
BehavioralEvents BehavioralEvents
BehavioralTimeSeries BehavioralTimeSeries
ElectricalSeries-1 ElectricalSeries
   (140637168, 301) int16 (1401699, 3) None
ElectricalSeries-2 ElectricalSeries
   (140637104, 301) int16 (1401696, 3) None
ElectricalSeries-3 ElectricalSeries
   (140637590, 385) int16 (1095876, 3) None
SC016_021419_side_face_1-0000 ImageSeries
   (2407, 384, 384, 3) uint8 (1, 384, 384, 3) gzip
SC016_021419_side_face_10-0000 ImageSeries
   (1896, 384, 384, 3) uint8 (1, 384, 384, 3) gzip
SC016_021419_side_face_100-0000 ImageSeries
[... 30 more lines not kept]
```

**Agent**

Video exists only in the newest version, in 71 of 174 files (28.9 TB, per-trial 384×384 RGB frames). Next I'm checking the electrodes table and subject metadata.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import json, remfile, h5py, requests
r=json.load(open('assets_0.230822.0128.json'))['results']
a=r[0]
s3=requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/", allow_redirects=True).url
f=h5py.File(remfile.File(s3),'r')
e=f['general/extracellular_ephys/electrodes']
for k in e: print(k, e[k].shape, e[k].dtype, e[k][:3] if e[k].ndim==1 and e[k].dtype!=object else e[k][:2])
g=f['general/extracellular_ephys']
for k in g:
    if k!='electrodes': print(k, dict(g[k].attrs))
s=f['general/subject']
for k in s: print(k, s[k][()])
print(f['session_start_time'][()], f['session_description'][()], f['identifier'][()])
print(f['general/experiment_description'][()][:500])
u=f['units']
import collections
print(collections.Counter(u['classification'][:]).most_common()); print(collections.Counter(u['unit_quality'][:]).most_common())
print(collections.Counter(u['anno_name'][:]).most_common(10))
print(collections.Counter(u['electrode_group'][:]).most_common(10) if u['electrode_group'].dtype!=object else '')
t=f['intervals/trials']
for k in ['outcome','early_lick','task','trial_instruction','photostim_onset','free_water','auto_water','task_protocol']:
    print(k, collections.Counter([x if not isinstance(x,bytes) else x.decode() for x in t[k][:]]).most_common(8))
EOF
```

```
electrode (1330,) int32 [1 2 3]
filtering (1330,) object [b'' b'']
group (1330,) object [<HDF5 object reference> <HDF5 object reference>]
group_name (1330,) object [b'18005110031 1-281' b'18005110031 1-281']
id (1330,) int32 [0 1 2]
imp (1330,) float64 [-1. -1. -1.]
location (1330,) object [b'{"brain_regions": "left ALM", "skull_reference": "Bregma", "ap_location": "2500.00", "ml_location": "-1500.00", "depth": "-2700.00", "theta": "15.00", "phi": "135.00", "beta": "-135.00"}'
 b'{"brain_regions": "left ALM", "skull_reference": "Bregma", "ap_location": "2500.00", "ml_location": "-1500.00", "depth": "-2700.00", "theta": "15.00", "phi": "135.00", "beta": "-135.00"}']
rel_x (1330,) float64 [16. 48.  0.]
rel_y (1330,) float64 [ 0.  0. 20.]
rel_z (1330,) float64 [nan nan nan]
shank (1330,) int32 [1 1 1]
shank_col (1330,) int32 [1 2 1]
shank_row (1330,) int32 [1 1 2]
x (1330,) float64 [6300. 6300. 6300.]
y (1330,) float64 [4220. 4220. 4200.]
z (1330,) float64 [3240. 3240. 3240.]
18005110031 1-281 {'description': '{"probe": "18005110031", "probe_type": "neuropixels 1.0 - 3B", "electrode_config_name": "1-281", "subject_id": 440956, "session": 2, "insertion_number": 1, "probe_comment": "", "electrode_config_hash": "1497a7be87e3c11ebd33da9f574200d9"}', 'location': '{"brain_regions": "left ALM", "skull_reference": "Bregma", "ap_location": "2500.00", "ml_location": "-1500.00", "depth": "-2700.00", "theta": "15.00", "phi": "135.00", "beta": "-135.00"}', 'namespace': 'core', 'neurodata_type': 'ElectrodeGroup', 'object_id': 'c534ef22-4a15-40ca-8bf9-f72b20acd16e'}
18005117122 1-384 {'description': '{"probe": "18005117122", "probe_type": "neuropixels 1.0 - 3B", "electrode_config_name": "1-384", "subject_id": 440956, "session": 2, "insertion_number": 4, "probe_comment": "", "electrode_config_hash": "4ae1f6ed4687467836d43369e548fe00"}', 'location': '{"brain_regions": "right Striatum", "skull_reference": "Bregma", "ap_location": "0.00", "ml_location": "2500.00", "depth": "-4000.00", "t
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import remfile, zipfile, pickletools, json
u="https://zenodo.org/records/16740783/files/MapVideoAnalysisProcessedData.zip?download=1"
z=zipfile.ZipFile(remfile.File(u))
a=json.loads(z.read('area2anno.json')); print(type(a), list(a)[:20]); k=list(a)[0]; print(k, a[k][:5] if isinstance(a[k],list) else a[k])
print({k:len(v) for k,v in a.items()})
b=z.read('cal4cat-delay.pickle'); open('cal4cat.bytes','wb').write(b)
g=set((op.name,arg) for op,arg,pos in pickletools.genops(b) if op.name in ('GLOBAL','STACK_GLOBAL'))
print(g)
strs=[arg for op,arg,pos in pickletools.genops(b) if op.name in ('SHORT_BINUNICODE','BINUNICODE','UNICODE')]
print(strs[:80])
EOF
```

```
<class 'dict'> ['Medulla', 'Midbrain', 'Striatum', 'Thalamus', 'Orbital area', 'Hypothalamus', 'Superior colliculus', 'Midbrain reticular nucleus', 'Substantia nigra reticular part', 'Ventral medial nucleus of the thalamus', 'Ventral anterior-lateral complex of the thalamus', 'Mediodorsal nucleus of thalamus', 'Pons', 'Cerebellum', 'Hippocampal formation', 'Pedunculopontine nucleus']
Medulla ['Medulla', 'Medulla sensory related', 'Area postrema', 'Cochlear nuclei', 'Granular lamina of the cochlear nuclei']
{'Medulla': 79, 'Midbrain': 76, 'Striatum': 37, 'Thalamus': 74, 'Orbital area': 26, 'Hypothalamus': 91, 'Superior colliculus': 12, 'Midbrain reticular nucleus': 4, 'Substantia nigra reticular part': 1, 'Ventral medial nucleus of the thalamus': 1, 'Ventral anterior-lateral complex of the thalamus': 1, 'Mediodorsal nucleus of thalamus': 4, 'Pons': 52, 'Cerebellum': 87, 'Hippocampal formation': 101, 'Pedunculopontine nucleus': 1}
{('GLOBAL', 'numpy ndarray'), ('GLOBAL', 'numpy.core.multiarray _reconstruct'), ('GLOBAL', 'numpy dtype')}
['SC026_080519', 'gh', 'SC026_080519-521-25000-a1-leftALM', 'SC026_080519-521-25000-a2-rightALM', 'SC026_080519-521-25000-a6-leftHippocampus', 'SC026_080519-521-25000-a3-rightMidbrain', 'SC026_080519-521-25000-a11-leftOlfactory', 'SC026_080519-521-25000-a12-rightOlfactory', 'SC026_080519-521-25000-a7-leftOrbital', 'SC026_080519-521-25000-a8-rightOrbital', 'SC026_080519-521-25000-a5-rightPons', 'SC026_080519-521-25000-a4-leftThalamus', 'baFull', 'leftALM', 'rightALM', 'leftHippocampus', 'rightMidbrain', 'leftOlfactory', 'rightOlfactory', 'leftOrbital', 'rightOrbital', 'rightPons', 'leftThalamus', 'ba', 'ALM', 'ALM', 'Hippocampus', 'Midbrain', 'Olfactory', 'Olfactory', 'Orbital', 'Orbital', 'Pons', 'Thalamus', 'select', 'trialType', 'f8', '<', 'motorType', 'samp', 'b1', '|', 'SC026_080619', 'SC026_080619-522-25000-a1-leftALM', 'SC026_080619-522-25000-a2-rightALM', 'SC026_080619-522-25000-a6-leftHippocampus', 'SC026_080619-522-25000-a3-rig
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import pickle, numpy as np
d=pickle.loads(open('cal4cat.bytes','rb').read())
print(type(d), len(d)); k=list(d)[0]; v=d[k]; print(k, type(v), v.keys() if isinstance(v,dict) else '')
def show(x, ind=''):
    if isinstance(x,dict):
        for kk,vv in list(x.items())[:6]: print(ind, repr(kk)[:60], type(vv).__name__, getattr(vv,'shape',''), getattr(vv,'dtype',''));  show(vv, ind+'  ') if isinstance(vv,dict) else None
show(v)
print(v['select'] if 'select' in v else '')
sel=v.get('select'); 
EOF
```

```
<class 'dict'> 106
SC026_080519 <class 'dict'> dict_keys(['gh', 'baFull', 'ba', 'select', 'samp'])
 'gh' list  
 'baFull' list  
 'ba' list  
 'select' dict  
   'trialType' ndarray (465,) float64
   'motorType' ndarray (465,) float64
 'samp' dict  
   (0, 0) ndarray (301,) bool
   (0, 1) ndarray (301,) bool
   (1, 0) ndarray (301,) bool
   (1, 1) ndarray (301,) bool
{'trialType': array([0.84520109, 0.59434672, 0.60665052, 0.5084761 , 0.37256095,
       0.58145548, 0.91844293, 0.34368767, 0.47535849, 0.44266132,
       0.78068622, 0.8188559 , 0.90397421, 0.91969726, 0.48757852,
       0.97511835, 0.48057036, 0.82494801, 0.28982415, 0.6918439 ,
       0.54467456, 0.82676697, 0.54114866, 0.4620607 , 0.76319199,
       0.59251291, 0.53638853, 0.41656019, 0.43706951, 0.89349933,
       0.38036824, 0.49967483, 0.41046761, 0.57829247, 0.71261375,
[... 179 more lines not kept]
```

**Agent**

Writing the helper module.

**Agent calls Write**

```json
{
 "file_path": "entries/wang-2025/map_video.py",
 "content": "\"\"\"Loading and measures for Wang et al. (2025) on DANDI:000363 (Mesoscale Activity Map Dataset).\n\nPaper: Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025), \"Brain-wide\nanalysis reveals movement encoding structured across and within brain areas\", Nature\nNeuroscience, doi:10.1038/s41593-025-02114-x.\n\nEvery file is streamed from the archive (remfile + h5py); nothing is written to disk.\n\nWhere each parameter comes from:\n- VERSION, 0.230822.0128: the version the paper cites (Data availability, \"publicly available\n  via the DANDI archive at https://doi.org/10.48324/dandi.000363/0.230822.0128\").\n- VIDEO_VERSION, 0.231012.2129: the newest published version, the only one with the raw video;\n  used only to measure how long reading the video would take (no claim's result uses it).\n- Trial exclusions (photoinhibition, free water, early licks, no response): Methods, Trial\n  selection and cross-validation, \"trials with photoinhibition, water administration regardless\n  of the animals' choice (free water trials), early licks and trials where the animal ignores the\n  lick-spouts. These were excluded from all analyses.\" Free water is read from both the\n  `free_water` and the `auto_water` columns (assumption: the files' two columns for water given\n  without a choice; neither has a description).\n- Correct trials only and 20-fold stratified cross-validation for behavioural prediction:\n  Methods, same section, \"For analyses involving behavioral prediction (Figs. 6 and 7 ...) we\n  selected only correct trials and used 20-fold stratified cross-validation.\"\n- Epochs relative to the go cue, delay -1.2 to 0 s, with 150 ms trimmed at each edge\n  (-1.05 to -0.15 s): claims file opening comment (code), and Methods, Epoch-averaged explained\n  variance, \"we excluded the first and last 150 ms of each epoch when taking the average\".\n- Five-frame feature window t-6.8, t-3.4, t, t+3.4, t+6.8 ms: Methods, Prediction of neural\n  activity using embedding or markers. The video frames are at 300 Hz (3.33 ms), so the window\n  is the frame at t and the two frames on each side.\n- Five-sigma velocity outliers imputed from nearby frames: Methods, Videography and markers\n  (\"We identified outliers by a five-sigma threshold on velocity across frames and imputed\n  outliers from nearby frames\"). Imputation by linear interpolation is a standard choice.\n- Decoder: L2 logistic regression with the penalty chosen by inner fivefold cross-validation\n  over C in 0.01, 0.1, 1, 10, 100 (claims file, fig6a-choice-from-video reading (a); the grid is\n  that of the paper's code, functions_for_r2.calculate_auc, cited in the claims file under\n  edfig10-subtraction-consistent). Features standardized within each training fold (standard\n  choice).\n- Time bins for the delay-epoch decoding: every 30th frame (100 ms) from -1.05 to -0.15 s, ten\n  bins. A deviation for run time: the paper decodes at every 3.4 ms bin.\n\"\"\"\n\nfrom __future__ import annotations\n\nimport json\nimport re\nfrom functools import lru_cache\n\nimport h5py\nimport numpy as np\nimport remfile\nimport requests\n\nDANDISET = \"000363\"\nVERSION = \"0.230822.0128\"\nVIDEO_VERSION = \"0.231012.2129\"\nAPI = \"https://api.dandiarchive.org/api\"\n\nZENODO_DEPOSIT = \"https://zenodo.org/records/16740783/files/MapVideoAnalysisProcessedData.zip?download=1\"\nZENODO_DOI = \"10.5281/zenodo.16740783\"\n\nFRAME_RATE = 300.0\nDELAY = (-1.2, 0.0)\nDELAY_TRIM = (-1.05, -0.15)\nC_GRID = (0.01, 0.1, 1.0, 10.0, 100.0)\n\n\n# ---------------------------------------------------------------- archive access\n@lru_cache(maxsize=None)\ndef list_assets(version: str = VERSION) -> list[dict]:\n    \"\"\"All assets of a version: path, size, asset_id.\"\"\"\n    out, url = [], f\"{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=200\"\n    while url:\n        d = requests.get(url, timeout=60).json()\n        out += d[\"results\"]\n        url = d.get(\"next\")\n    return sorted(out, key=lambda a: a[\"path\"])\n\n\ndef s3_url(asset_id: str) -> str:\n    r = requests.head(f\"{API}/assets/{asset_id}/download/\", allow_redirects=True, timeout=60)\n    return r.url\n\n\ndef open_nwb(asset: dict) -> h5py.File:\n    \"\"\"Stream one NWB file (h5py over remfile; nothing is downloaded to disk).\"\"\"\n    return h5py.File(remfile.File(s3_url(asset[\"asset_id\"])), \"r\")\n\n\ndef _s(x):\n    return x.decode() if isinstance(x, bytes) else str(x)\n\n\n# ---------------------------------------------------------------- session metadata\ndef session_meta(asset: dict) -> dict:\n    \"\"\"Metadata of one session, units table columns needed, trial table, tracking presence.\n\n    Reads only small arrays (no spike times, no tracking samples).\"\"\"\n    f = open_nwb(asset)\n    m = {\"path\": asset[\"path\"], \"size\": asset[\"size\"]}\n    m[\"subject_id\"] = _s(f[\"general/subject/subject_id\"][()])\n    m[\"mouse\"] = _s(f[\"general/subject/description\"][()])\n    m[\"identifier\"] = _s(f[\"identifier\"][()])\n    m[\"start\"] = _s(f[\"session_start_time\"][()])\n    # units\n    u = f[\"units\"]\n    m[\"n_units\"] = int(u[\"id\"].shape[0])\n    m[\"classification\"] = [_s(x) for x in u[\"classification\"][:]]\n    m[\"unit_quality\"] = [_s(x) for x in u[\"unit_quality\"][:]]\n    m[\"anno_name\"] = [_s(x) for x in u[\"anno_name\"][:]]\n    m[\"rate\"] = u[\"avg_firing_rate\"][:].astype(float).tolist()\n    # probe target of each unit, through its electrode\n    el = f[\"general/extracellular_ephys/electrodes\"]\n    gname = [_s(x) for x in el[\"group_name\"][:]]\n    eidx = u[\"electrodes\"][:]\n    eind = u[\"electrodes_index\"][:]\n    first = np.concatenate([[0], eind[:-1]]).astype(int)\n    loc = {}\n    for g in set(gname):\n        loc[g] = json.loads(_s(f[\"general/extracellular_ephys\"][g].attrs[\"location\"]))[\"brain_regions\"]\n    m[\"unit_group\"] = [gname[int(eidx[i])] for i in first]\n    m[\"unit_target\"] = [loc[g] for g in m[\"unit_group\"]]\n    m[\"unit_ccf\"] = [[float(el[\"x\"][int(eidx[i])]), float(el[\"y\"][int(eidx[i])]), float(el[\"z\"][int(eidx[i])])] for i in first]\n    # trials\n    t = f[\"intervals/trials\"]\n    cols = [\"start_time\", \"stop_time\", \"outcome\", \"early_lick\", \"trial_instruction\", \"photostim_onset\",\n            \"free_water\", \"auto_water\", \"task\", \"trial\"]\n    m[\"trials\"] = {c: [(_s(x) if t[c].dtype == object else x.item()) for x in t[c][:]] for c in cols}\n    # tracking\n    bts = f[\"acquisition\"].get(\"BehavioralTimeSeries\")\n    m[\"tracking\"] = {}\n    if bts is not None:\n        for k in bts:\n            ts = bts[k][\"timestamps\"]\n            m[\"tracking\"][k] = {\"n\": int(ts.shape[0]), \"t0\": float(ts[0]), \"t1\": float(ts[-1])}\n    m[\"has_video\"] = any(f[\"acquisition\"][k].attrs.get(\"neurodata_type\") in (\"ImageSeries\", b\"ImageSeries\")\n                         for k in f[\"acquisition\"])\n    f.close()\n    return m\n\n\ndef session_name(m: dict) -> str:\n    \"\"\"The authors' session name, mouse_MMDDYY (claims file, link-authors-deposit).\"\"\"\n    mo = re.match(r\"(\\d{4})-(\\d{2})-(\\d{2})\", m[\"start\"])\n    y, mth, d = mo.groups()\n    return f\"{m['mouse']}_{mth}{d}{y[2:]}\"\n\n\ndef good_trials(tr: dict) -> np.ndarray:\n    \"\"\"Trials kept by the paper's exclusions (see module docstring).\"\"\"\n    oc = np.array(tr[\"outcome\"])\n    ok = (oc != \"ignore\")\n    ok &= np.array(tr[\"early_lick\"]) != \"early\"\n    ok &= np.array([p in (\"N/A\", \"\", \"nan\") for p in tr[\"photostim_onset\"]])\n    ok &= np.array(tr[\"free_water\"]) == 0\n    ok &= np.array(tr[\"auto_water\"]) == 0\n    return ok\n\n\n# ---------------------------------------------------------------- events and markers\ndef go_cues(f: h5py.File, tr: dict) -> np.ndarray:\n    \"\"\"Go-cue time of each trial: the go_start event inside [start_time, stop_time).\"\"\"\n    ev = f[\"acquisition/BehavioralEvents/go_start_times/timestamps\"][:]\n    st, sp = np.array(tr[\"start_time\"]), np.array(tr[\"stop_time\"])\n    out = np.full(len(st), np.nan)\n    j = np.searchsorted(ev, st)\n    for i in range(len(st)):\n        if j[i] < len(ev) and ev[j[i]] < sp[i]:\n            out[i] = ev[j[i]]\n    return out\n\n\ndef clean_marker(xy: np.ndarray, sigma: float = 5.0) -> np.ndarray:\n    \"\"\"Five-sigma velocity outliers set to NaN and linearly interpolated (Methods).\"\"\"\n    xy = xy.astype(float).copy()\n    for c in range(xy.shape[1]):\n        v = np.diff(xy[:, c], prepend=xy[0, c])\n        mu, sd = np.nanmean(v), np.nanstd(v)\n        bad = np.abs(v - mu) > sigma * sd\n        bad |= ~np.isfinite(xy[:, c])\n        if bad.any() and (~bad).sum() > 2:\n            idx = np.arange(len(xy))\n            xy[bad, c] = np.interp(idx[bad], idx[~bad], xy[~bad, c])\n    return xy\n\n\ndef marker_windows(f: h5py.File, name: str, go: np.ndarray, rel_times: np.ndarray, half: int = 2):\n    \"\"\"Marker x, y around each go cue.\n\n    Returns an array (trials, len(rel_times), 2*half+1, 2): for each trial and each time bin, the\n    x and y of the frame nearest to go + rel_time and of `half` frames on each side.\n    Reads the timestamps and the samples of the trial windows only.\"\"\"\n    g = f[f\"acquisition/BehavioralTimeSeries/Camera0_side_{name}Tracking\"]\n    ts = g[\"timestamps\"][:]\n    lo_t, hi_t = rel_times.min() - 0.05, rel_times.max() + 0.05\n    out = np.full((len(go), len(rel_times), 2 * half + 1, 2), np.nan)\n    data = g[\"data\"]\n    for i, t in enumerate(go):\n        if not np.isfinite(t):\n            continue\n        a, b = np.searchsorted(ts, [t + lo_t, t + hi_t])\n        if b - a < 10:\n            continue\n        seg = clean_marker(data[a:b, :2])\n        tt = ts[a:b]\n        k = np.searchsorted(tt, t + rel_times)\n        k = np.clip(k, half, len(tt) - half - 1)\n        for o in range(-half, half + 1):\n            out[i, :, o + half, :] = seg[k + o]\n    return out\n\n\n# ---------------------------------------------------------------- decoding\ndef decode_auc(X: np.ndarray, y: np.ndarray, seed: int, n_folds: int = 20) -> tuple[float, float]:\n    \"\"\"Choice decoding AUC at one time bin.\n\n    X: trials x features; y: 0/1 lick direction. 20-fold stratified CV (Methods); inside each\n    training fold, L2 logistic regression with C chosen by fivefold CV over C_GRID. Returns\n    (AUC of the pooled out-of-fold predictions, mean of the per-fold AUCs).\"\"\"\n    from sklearn.linear_model import LogisticRegressionCV\n    from sklearn.metrics import roc_auc_score\n    from sklearn.model_selection import StratifiedKFold\n    from sklearn.preprocessing import StandardScaler\n\n    skf = StratifiedKFold(n_splits=n_folds, shuffle=True, random_state=seed)\n    pred = np.full(len(y), np.nan)\n    fold_auc = []\n    for tr, te in skf.split(X, y):\n        sc = StandardScaler().fit(X[tr])\n        clf = LogisticRegressionCV(Cs=list(C_GRID), cv=5, scoring=\"roc_auc\", max_iter=200)\n        clf.fit(sc.transform(X[tr]), y[tr])\n        p = clf.decision_function(sc.transform(X[te]))\n        pred[te] = p\n        if len(np.unique(y[te])) == 2:\n            fold_auc.append(roc_auc_score(y[te], p))\n    return float(roc_auc_score(y, pred)), float(np.mean(fold_auc))\n\n\ndef calinski_null(F: np.ndarray, labels: np.ndarray, rng: np.random.Generator, n: int = 1000):\n    \"\"\"Calinski-Harabasz score of the mouse labels, and a null from n random reassignments of\n    the labels (Methods, Calinski-Harabasz clustering score). p is the fraction of null scores at\n    or above the observed one (claims file).\"\"\"\n    from sklearn.metrics import calinski_harabasz_score\n\n    obs = calinski_harabasz_score(F, labels)\n    null = np.array([calinski_harabasz_score(F, rng.permutation(labels)) for _ in range(n)])\n    return float(obs), null, float(np.mean(null >= obs))\n"
}
```

```
File created successfully at: entries/wang-2025/map_video.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && export PYTHONPATH=entries/wang-2025 && python - <<'EOF'
import time, map_video as mv, resource
a=mv.list_assets(); print(len(a))
t=time.time(); m=mv.session_meta(a[0]); print(time.time()-t, m['identifier'], m['mouse'], mv.session_name(m), m['tracking'], m['has_video'], len(m['trials']['outcome']))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
EOF
```

```
174
2.7612900733947754 SC015_20190207_120657_s1 SC015 SC015_020719 {'Camera0_side_JawTracking': {'n': 680500, 't0': 0.0, 't1': 2493.305001018912}, 'Camera0_side_NoseTracking': {'n': 680500, 't0': 0.0, 't1': 2493.305001018912}, 'Camera0_side_TongueTracking': {'n': 680500, 't0': 0.0, 't1': 2493.305001018912}} False 368
0.066656 GB
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && export PYTHONPATH=entries/wang-2025 && time python - <<'EOF'
import time, map_video as mv, pickle
from concurrent.futures import ThreadPoolExecutor
a=mv.list_assets()
with ThreadPoolExecutor(8) as ex: metas=list(ex.map(mv.session_meta, a))
pickle.dump(metas, open('metas.pkl','wb'))
EOF
```

```
real	9m44.852s
user	4m26.479s
sys	1m6.438s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/wang-2025 && python - <<'EOF'
import re
s=open('map_video.py').read()
s=s.replace('''    m["unit_ccf"] = [[float(el["x"][int(eidx[i])]), float(el["y"][int(eidx[i])]), float(el["z"][int(eidx[i])])] for i in first]''','''    ex, ey, ez = el["x"][:], el["y"][:], el["z"][:]
    m["unit_ccf"] = [[float(ex[int(eidx[i])]), float(ey[int(eidx[i])]), float(ez[int(eidx[i])])] for i in first]''')
open('map_video.py','w').write(s)
EOF
date -u; cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import pickle, collections, numpy as np, sys
sys.path.insert(0,'entries/wang-2025')
import map_video as mv
M=pickle.load(open('metas.pkl','rb'))
print(len(M), len(set(m['subject_id'] for m in M)), len(set(m['mouse'] for m in M)))
print(collections.Counter(tuple(sorted(m['tracking'])) for m in M))
print('video', sum(m['has_video'] for m in M))
nu=sum(m['n_units'] for m in M); g=sum(sum(c=='good' for c in m['classification']) for m in M); q=sum(sum(c=='good' for c in m['unit_quality']) for m in M)
print('units',nu,'class good',g,'quality good',q)
ann=sum(sum(a!='' for a in m['anno_name']) for m in M); print('annotated', ann)
# annotated vs classification
print(collections.Counter((c,a!='') for m in M for c,a in zip(m['classification'],m['anno_name'])))
print(collections.Counter((c,q) for m in M for c,q in zip(m['classification'],m['unit_quality'])))
names=[mv.session_name(m) for m in M]; print(names[:5])
print(collections.Counter(m['identifier'].split('_')[-1][:1] for m in M))
print(collections.Counter(len(m['trials']['outcome']) for m in M).most_common(3))
# tracking start relative
print([ (m['identifier'], m['tracking'].get('Camera0_side_JawTracking',{}).get('n')) for m in M if 'Camera0_side_JawTracking' not in m['tracking']][:20])
EOF
```

```
Sun Dec 13 08:05:58 UTC 2026
174 28 28
Counter({('Camera0_side_JawTracking', 'Camera0_side_NoseTracking', 'Camera0_side_TongueTracking'): 147, ('Camera0_side_JawTracking', 'Camera0_side_NoseTracking', 'Camera0_side_TongueTracking', 'Camera0_side_WhiskerTracking_whisker'): 20, ('Camera0_side_JawTracking', 'Camera0_side_LickPortTracking', 'Camera0_side_NoseTracking', 'Camera0_side_TongueTracking'): 4, ('Camera0_side_JawTracking', 'Camera0_side_NoseTracking', 'Camera0_side_TongueTracking', 'Camera3_side_JawTracking', 'Camera3_side_NoseTracking', 'Camera3_side_TongueTracking'): 3})
video 0
units 272227 class good 69453 quality good 154948
annotated 71305
Counter({('unlabelled', False): 200922, ('good', True): 69453, ('nan', True): 1852})
Counter({('unlabelled', 'multi'): 108153, ('unlabelled', 'good'): 92769, ('good', 'good'): 60978, ('good', 'multi'): 8475, ('nan', 'good'): 1201, ('nan', 'multi'): 651})
['SC015_020719', 'SC015_020819', 'SC015_020919', 'SC015_021019', 'SC016_021119']
Counter({'s': 174})
[(500, 10), (520, 9), (530, 7)]
[]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import pickle, collections, numpy as np, sys, json
sys.path.insert(0,'entries/wang-2025')
import map_video as mv
M=pickle.load(open('metas.pkl','rb'))
dep=pickle.loads(open('cal4cat.bytes','rb').read())
names=collections.Counter(mv.session_name(m) for m in M)
ids={m['identifier'] for m in M}
dn=[str(k) for k in dep]
miss=[]
for k in dn:
    base='_'.join(k.split('_')[:2])
    if base not in names: miss.append(k)
print('deposit',len(dn),'missing',len(miss),miss)
# per day counts
dd=collections.Counter('_'.join(k.split('_')[:2]) for k in dn)
mism=[(d,c,names.get(d)) for d,c in dd.items() if names.get(d)!=c]; print('daycount mismatch',mism)
print([m['identifier'] for m in M if m['mouse']=='SC038'])
print(sorted(set(m['mouse'] for m in M)))
print(sorted(set(k.split('_')[0] for k in dn)), len(set(k.split('_')[0] for k in dn)))
# units / annotation
allann=set(a.replace(',','') for m in M for a in m['anno_name'])
a2a=json.load(open('/dev/stdin')) if False else None
EOF
```

```
deposit 106 missing 0 []
daycount mismatch []
['SC038_20191119_115109_s4', 'SC038_20191119_130822_s5', 'SC038_20191120_115527_s6', 'SC038_20191120_130334_s7', 'SC038_20191121_113844_s8', 'SC038_20191121_124405_s9', 'SC038_20191122_134226_s10', 'SC038_20191122_144855_s11', 'SC038_20191123_135013_s12', 'SC038_20191123_145127_s13']
['SC011', 'SC013', 'SC015', 'SC016', 'SC017', 'SC022', 'SC023', 'SC026', 'SC027', 'SC030', 'SC031', 'SC032', 'SC033', 'SC035', 'SC038', 'SC043', 'SC045', 'SC048', 'SC049', 'SC050', 'SC052', 'SC053', 'SC060', 'SC061', 'SC064', 'SC065', 'SC066', 'SC067']
['SC026', 'SC027', 'SC030', 'SC031', 'SC032', 'SC033', 'SC035', 'SC038', 'SC043', 'SC045', 'SC048', 'SC049', 'SC050', 'SC052', 'SC053', 'SC060', 'SC061', 'SC064', 'SC065', 'SC066', 'SC067'] 21
Shell cwd was reset to
```

**Agent**

All 106 session names in the authors' deposit match dataset sessions, from 21 of the 28 mice. Now comparing trial counts with the deposit and checking which sessions have video in the newest version.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import pickle, collections, numpy as np, sys, json, re
sys.path.insert(0,'entries/wang-2025')
import map_video as mv
M=pickle.load(open('metas.pkl','rb'))
dep=pickle.loads(open('cal4cat.bytes','rb').read())
byid={}
for m in M:
    sfx=m['identifier'].split('_')[-1]
    byid.setdefault(mv.session_name(m),[]).append(m)
res=[]
for k,v in dep.items():
    k=str(k); base='_'.join(k.split('_')[:2]); c=byid[base]
    if len(c)>1: c=[m for m in c if m['identifier'].endswith('_'+k.split('_')[-1])]
    m=c[0]; tr=m['trials']; ok=mv.good_trials(tr); hit=np.array(tr['outcome'])=='hit'
    n=len(v['select']['trialType'])
    res.append((k, n, int((ok&hit).sum()), int(ok.sum()), int(hit.sum()), len(tr['outcome']), [len(x) for x in v['samp'].values()]))
for r in res[:15]: print(r)
d=np.array([r[1]-r[2] for r in res]); print('diff deposit - good correct', collections.Counter(d).most_common(10))
d2=np.array([r[1]-r[4] for r in res]); print('diff deposit - all hit', collections.Counter(d2).most_common(10))
lat=json.load(open('assets_0.231012.2129.json'))['results']
vid={re.sub(r'_behavior.*','',a['path']) for a in lat if '+image' in a['path']}
pm={re.sub(r'_behavior.*','',m['path']):m for m in M}
dsess={r[0] for r in res}
vnames=[mv.session_name(pm[p]) for p in vid if p in pm]
print('video sessions', len(vid), 'matched to cited', len(vnames), 'in deposit', sum(1 for n in vnames if any(d.startswith(n) for d in dsess)))
print(sorted(set(pm[p]['mouse'] for p in vid if p in pm)))
EOF
```

```
('SC026_080519', 465, 304, 379, 442, 561, [301, 301, 301, 301])
('SC026_080619', 434, 349, 425, 496, 611, [343, 343, 343, 343])
('SC026_080819', 495, 450, 526, 634, 750, [445, 445, 445, 445])
('SC027_072919', 207, 301, 352, 477, 580, [298, 298, 298, 298])
('SC027_073019', 422, 317, 363, 465, 550, [309, 309, 309, 309])
('SC027_073119', 442, 260, 313, 402, 524, [252, 252, 252, 252])
('SC027_080119', 392, 301, 340, 438, 569, [297, 297, 297, 297])
('SC027_080319', 381, 296, 331, 429, 542, [292, 292, 292, 292])
('SC027_080419', 310, 224, 254, 352, 513, [224, 224, 224, 224])
('SC030_100319', 200, 261, 310, 403, 507, [232, 232, 232, 232])
('SC030_100419', 383, 268, 310, 409, 491, [230, 230, 230, 230])
('SC030_100519', 323, 404, 454, 605, 700, [348, 348, 348, 348])
('SC031_102119', 490, 174, 219, 292, 440, [154, 154, 154, 154])
('SC031_102319', 121, 179, 190, 305, 530, [171, 171, 171, 171])
('SC032_121819', 358, 204, 307, 303, 520, [177, 177, 177, 177])
diff deposit - good correct [(np.int64(85), 2), (np.int64(-94), 2), (np.int64(91), 2), (np.int64(86), 2), (np.int64(-27), 2), (np.int64(-126), 2), (np.int64(51), 2), (np.int64(62), 2), (np.int64(-16), 2), (np.int64(19), 2)]
diff deposit - all hit [(np.int64(-139), 2), (np.int64(-43), 2), (np.int64(-282), 2), (np.int64(-176), 2), (np.int64(-123), 2), (np.int64(-66), 2), (np.int64(-97), 2), (np.int64(-29), 2), (np.int64(-37), 2), (np.int64(-264), 2)]
video sessions 71 matched to cited 71 in deposit 34
['SC011', 'SC013', 'SC015', 'SC016', 'SC017', 'SC022', 'SC023', 'SC026', 'SC027', 'SC030', 'SC031', 'SC032', 'SC033', 'SC035', 'SC038', 'SC066']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 && python - <<'EOF' 2>&1 | grep -v Warning
import pickle, numpy as np, sys, time, resource, warnings
warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/wang-2025')
import map_video as mv
M=pickle.load(open('metas.pkl','rb'))
assets={a['path']:a for a in mv.list_assets()}
m=[m for m in M if m['identifier'].startswith('SC035_20200108')][0]
t=time.time()
f=mv.open_nwb(assets[m['path']]); tr=m['trials']
go=mv.go_cues(f,tr); keep=mv.good_trials(tr)&(np.array(tr['outcome'])=='hit')&np.isfinite(go)
y=(np.array(tr['trial_instruction'])[keep]=='right').astype(int)
bins=np.round(np.arange(-1.05,-0.15+1e-9,0.1),3)
W={nm: mv.marker_windows(f,nm,go[keep],bins) for nm in ['Jaw','Nose']}
print('load',time.time()-t, W['Jaw'].shape, np.isnan(W['Jaw']).mean(), y.mean())
for nm in W:
  t=time.time(); aucs=[]
  for b in range(len(bins)):
    X=W[nm][:,b].reshape(len(y),-1)
    aucs.append(mv.decode_auc(X,y,seed=1))
  print(nm, 'a', np.round(np.mean(aucs,0),3), time.time()-t)
  t=time.time(); aucs=[]
  for b in range(len(bins)):
    X=W[nm][:,b,2,:]
    aucs.append(mv.decode_auc(X,y,seed=1))
  print(nm, 'b', np.round(np.mean(aucs,0),3), time.time()-t)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
EOF
```

```
load 3.7250773906707764 (399, 10, 5, 2) 0.0 0.5463659147869674
Jaw a [0.716 0.722] 16.19624614715576
Jaw b [0.713 0.718] 10.564897775650024
Nose a [0.764 0.768] 13.920600175857544
Nose b [0.76  0.765] 10.835772275924683
0.408288
Shell cwd was reset to
```

**Agent**

About 50 s per session for both readings and both markers, so roughly 25 min for 106 sessions on 4 processes. Trying a faster solver so there is time for the five-seed requirement.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 && python - <<'EOF' 2>&1 | grep -v Warning
import numpy as np, time, warnings
warnings.filterwarnings('ignore')
from sklearn.linear_model import LogisticRegressionCV, LogisticRegression
rng=np.random.default_rng(0); X=rng.normal(size=(380,10)); y=(X[:,0]+rng.normal(size=380)>0).astype(int)
for solver in ['lbfgs','newton-cholesky','liblinear']:
    t=time.time()
    for _ in range(20): LogisticRegressionCV(Cs=[0.01,0.1,1,10,100],cv=5,scoring='roc_auc',solver=solver,max_iter=200).fit(X,y)
    print(solver,(time.time()-t)/20)
EOF
```

```
lbfgs 0.051536071300506595
newton-cholesky 0.04950495958328247
liblinear 0.04717111587524414
Shell cwd was reset to
```

**Agent**

sklearn's logistic regression CV costs about 50 ms per call, mostly overhead. I'm writing a small vectorized Newton L2-logistic with the same objective and checking it against sklearn.

**Agent calls Bash**

```bash
cd entries/wang-2025 && python - <<'EOF'
s=open('map_video.py').read()
old=s[s.index('def decode_auc'):s.index('def calinski_null')]
new='''def fit_logistic(X: np.ndarray, y: np.ndarray, C: float, n_iter: int = 25) -> np.ndarray:
    """L2 logistic regression by Newton's method, the objective of scikit-learn's
    LogisticRegression: C * sum(log-loss) + 0.5 * |w|^2, intercept not penalized.
    Returns [w..., b]. Checked against scikit-learn in the notebook's data-check section."""
    n, p = X.shape
    Z = np.hstack([X, np.ones((n, 1))])
    beta = np.zeros(p + 1)
    R = np.eye(p + 1) / C
    R[p, p] = 0.0
    for _ in range(n_iter):
        eta = Z @ beta
        mu = 1.0 / (1.0 + np.exp(-eta))
        g = Z.T @ (mu - y) + R @ beta
        H = (Z * (mu * (1 - mu))[:, None]).T @ Z + R + 1e-9 * np.eye(p + 1)
        step = np.linalg.solve(H, g)
        beta -= step
        if np.max(np.abs(step)) < 1e-8:
            break
    return beta


def _auc(y: np.ndarray, s: np.ndarray) -> float:
    from scipy.stats import rankdata
    r = rankdata(s)
    n1 = y.sum()
    n0 = len(y) - n1
    return float((r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def _standardize(Xtr, Xte):
    mu, sd = Xtr.mean(0), Xtr.std(0)
    sd[sd == 0] = 1.0
    return (Xtr - mu) / sd, (Xte - mu) / sd


def fit_logistic_cv(X: np.ndarray, y: np.ndarray, seed: int, inner: int = 5) -> np.ndarray:
    """C chosen from C_GRID by inner stratified fivefold CV on ROC AUC, then refit on all of X."""
    from sklearn.model_selection import StratifiedKFold

    skf = StratifiedKFold(n_splits=inner, shuffle=True, random_state=seed)
    score = np.zeros(len(C_GRID))
    for tr, te in skf.split(X, y):
        for j, C in enumerate(C_GRID):
            b = fit_logistic(X[tr], y[tr], C)
            score[j] += _auc(y[te], X[te] @ b[:-1] + b[-1])
    return fit_logistic(X, y, C_GRID[int(np.argmax(score))])


def decode_auc(X: np.ndarray, y: np.ndarray, seed: int, n_folds: int = 20) -> tuple[float, float]:
    """Choice decoding AUC at one time bin.

    X: trials x features; y: 0/1 lick direction. 20-fold stratified CV (Methods); inside each
    training fold, features standardized on the training trials and L2 logistic regression with
    C chosen by fivefold CV over C_GRID. Returns (AUC of the pooled out-of-fold predictions, mean
    of the per-fold AUCs)."""
    from sklearn.model_selection import StratifiedKFold

    skf = StratifiedKFold(n_splits=n_folds, shuffle=True, random_state=seed)
    pred = np.full(len(y), np.nan)
    fold_auc = []
    for tr, te in skf.split(X, y):
        Xtr, Xte = _standardize(X[tr], X[te])
        b = fit_logistic_cv(Xtr, y[tr], seed)
        p = Xte @ b[:-1] + b[-1]
        pred[te] = p
        if len(np.unique(y[te])) == 2:
            fold_auc.append(_auc(y[te], p))
    return _auc(y, pred), float(np.mean(fold_auc))


'''
s=s.replace(old,new)
s=s.replace("""- Decoder: L2 logistic regression with the penalty chosen by inner fivefold cross-validation
  over C in 0.01, 0.1, 1, 10, 100""","""- Decoder: L2 logistic regression (Newton's method on scikit-learn's objective, fit_logistic)
  with the penalty chosen by inner fivefold cross-validation on ROC AUC over C in 0.01, 0.1, 1,
  10, 100""")
open('map_video.py','w').write(s)
EOF
cd $TMPDIR && . dev/bin/activate && export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=entries/wang-2025 && python - <<'EOF' 2>&1 | grep -v Warning
import numpy as np, time, map_video as mv
from sklearn.linear_model import LogisticRegression
rng=np.random.default_rng(0); X=rng.normal(size=(380,10)); y=(X[:,0]+rng.normal(size=380)>0).astype(int)
for C in mv.C_GRID:
    b=mv.fit_logistic(X,y,C); s=LogisticRegression(C=C,tol=1e-10,max_iter=10000).fit(X,y)
    print(C, np.abs(b[:-1]-s.coef_[0]).max(), abs(b[-1]-s.intercept_[0]))
t=time.time(); print(mv.decode_auc(X,y,1)); print(time.time()-t)
from sklearn.metrics import roc_auc_score; s=rng.normal(size=380); print(mv._auc(y,s), roc_auc_score(y,s))
EOF
```

```
0.01 6.121657243618461e-10 1.5673681449945853e-10
0.1 3.353473548850516e-08 2.025917109071962e-08
1.0 3.3895548742779447e-08 6.761712162406397e-09
10.0 3.0811045069467635e-08 4.186469670930393e-09
100.0 2.902089029158117e-08 3.908592421941748e-09
(0.8126540901410011, 0.8305555555555557)
0.16557788848876953
0.4973267957561151 0.49732679575611516
Shell cwd was reset to
```

**Agent**

The new decoder matches sklearn to 1e-8 and runs 8 times faster (0.17 s per bin). Next I'm checking the deposit's ontology table for grouping CCF labels into major structures (data-scale claim).

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import remfile, zipfile, io, pandas as pd
z=zipfile.ZipFile(remfile.File("https://zenodo.org/records/16740783/files/MapVideoAnalysisProcessedData.zip?download=1"))
b=z.read('mousebrainontology_2.csv'); open('onto.csv','wb').write(b)
d=pd.read_csv(io.BytesIO(b)); print(d.shape); print(d.columns.tolist()); print(d.head(15).to_string())
EOF
```

```
(1326, 2)
['1', 'Tuberomammillary nucleus, ventral part']
     1                        Tuberomammillary nucleus, ventral part
0    2                   Primary somatosensory area, mouth, layer 6b
1    3                                             secondary fissure
2    4                                           Inferior colliculus
3    6                                              internal capsule
4    7                   Principal sensory nucleus of the trigeminal
5    8                                 Basic cell groups and regions
6    9                   Primary somatosensory area, trunk, layer 6a
7   10   Superior colliculus, motor related, intermediate gray layer
8   11                                        posterolateral fissure
9   12                                 Interfascicular nucleus raphe
10  14                     internal medullary lamina of the thalamus
11  15                                           Parataenial nucleus
12  16                                           Layer 6b, isocortex
13  17  Superior colliculus, motor related, intermediate white layer
14  18                                               nodular fissure
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && uv pip install -q openpyxl && python - <<'EOF'
import remfile, zipfile, io, pandas as pd
z=zipfile.ZipFile(remfile.File("https://zenodo.org/records/16740783/files/MapVideoAnalysisProcessedData.zip?download=1"))
b=z.read('mousebrainontology_heirarchy_cortexMaskExclusions21_sc.xlsx'); open('hier.xlsx','wb').write(b)
x=pd.read_excel(io.BytesIO(b), sheet_name=None)
for k,d in x.items(): print(k, d.shape); print(d.columns.tolist()[:20]); print(d.head(8).to_string()[:3000])
EOF
```

```
mousebrainontology_heirarchy_co (1212, 3)
[997, 'root', '/997/']
   997                           root                            /997/
0    8  Basic cell groups and regions                          /997/8/
1  567                       Cerebrum                      /997/8/567/
2  688                Cerebral cortex                  /997/8/567/688/
3  695                 Cortical plate              /997/8/567/688/695/
4  315                      Isocortex          /997/8/567/688/695/315/
5  184   Frontal pole/cerebral cortex      /997/8/567/688/695/315/184/
6   68           Frontal pole/layer 1   /997/8/567/688/695/315/184/68/
7  667         Frontal pole/layer 2/3  /997/8/567/688/695/315/184/667/
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/wang-2025 && cat >> map_video.py <<'EOF'


# ---------------------------------------------------------------- per-session work for fig6e
DELAY_BINS = np.round(np.arange(DELAY_TRIM[0], DELAY_TRIM[1] + 1e-9, 0.1), 3)


def tongue_clock(f: h5py.File, go: np.ndarray) -> dict:
    """Clock check: mean tongue likelihood in 0 to 0.5 s after the go cue against -0.5 to 0 s,
    with the true go cues and with go cues shifted 1 s earlier (inside the delay epoch, where
    licking is not allowed). Also the median frame interval of the tracking."""
    g = f["acquisition/BehavioralTimeSeries/Camera0_side_TongueTracking"]
    ts = g["timestamps"][:]
    lik = g["data"]
    out = {"frame_dt_ms": float(np.median(np.diff(ts[:5000])) * 1000)}
    for name, shift in (("true", 0.0), ("shifted", -1.0)):
        pre, post = [], []
        for t in go[np.isfinite(go)] + shift:
            a, b, c = np.searchsorted(ts, [t - 0.5, t, t + 0.5])
            if c - a < 100:
                continue
            seg = lik[a:c, 2]
            pre.append(np.nanmean(seg[: b - a]))
            post.append(np.nanmean(seg[b - a:]))
        out[name] = (float(np.mean(pre)), float(np.mean(post)), len(pre))
    out["go_range"] = (float(np.nanmin(go)), float(np.nanmax(go)))
    out["track_range"] = (float(ts[0]), float(ts[-1]))
    return out


def session_marker_aucs(asset: dict, meta: dict, seeds: list[int]) -> dict:
    """Delay-epoch choice AUC from the jaw marker alone and the nose marker alone, for one session.

    Correct trials after the paper's exclusions; label is the instructed (= licked) direction.
    Readings of the claims file (fig6a-choice-from-video): (a) five-frame window, x and y of the
    marker (10 features); (b) the single frame at t (2 features). The session value is the mean
    over the ten delay bins of the per-bin AUC; both the pooled out-of-fold AUC and the mean of
    the per-fold AUCs are kept. One value per seed (the seed of the 20 outer folds and the inner
    folds)."""
    import warnings

    warnings.filterwarnings("ignore")
    f = open_nwb(asset)
    tr = meta["trials"]
    go = go_cues(f, tr)
    keep = good_trials(tr) & (np.array(tr["outcome"]) == "hit") & np.isfinite(go)
    y = (np.array(tr["trial_instruction"])[keep] == "right").astype(int)
    out = {"n_trials": int(keep.sum()), "n_right": int(y.sum()), "clock": tongue_clock(f, go[keep])}
    W = {nm: marker_windows(f, nm, go[keep], DELAY_BINS) for nm in ("Jaw", "Nose")}
    f.close()
    out["nan_frac"] = {nm: float(np.isnan(W[nm]).mean()) for nm in W}
    res = {}
    for nm, w in W.items():
        for reading in ("a", "b"):
            vals = []
            for s in seeds:
                per_bin = []
                for b in range(len(DELAY_BINS)):
                    X = w[:, b].reshape(len(y), -1) if reading == "a" else w[:, b, 2, :]
                    ok = np.all(np.isfinite(X), axis=1)
                    per_bin.append(decode_auc(X[ok], y[ok], seed=s % (2**32)))
                vals.append(np.mean(per_bin, axis=0).tolist())
            res[(nm, reading)] = vals  # seeds x (pooled, per-fold)
    out["auc"] = res
    return out
EOF
cd $TMPDIR && . dev/bin/activate && export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=entries/wang-2025 && python - <<'EOF' 2>&1 | grep -v Warn
import pickle, time, map_video as mv, zlib, resource
M=pickle.load(open('metas.pkl','rb')); A={a['path']:a for a in mv.list_assets()}
m=[m for m in M if m['identifier'].startswith('SC035_20200108')][0]
s=zlib.crc32(b"wang-2025/fig6e-marker-clustering")
t=time.time(); r=mv.session_marker_aucs(A[m['path']], m, [s+k for k in (0,1000,2000,3000,4000)]); print(time.time()-t)
print(r['n_trials'], r['clock'], r['nan_frac']); 
for k,v in r['auc'].items(): print(k, v)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
EOF
```

```
35.9375581741333
399 {'frame_dt_ms': 3.400000544000026, 'true': (0.018450560780406, 0.5342891939583974, 399), 'shifted': (0.018093635759899092, 0.016978132625422606, 399), 'go_range': (32.5036, 4635.2624), 'track_range': (0.0, 4638.779201056992)} {'Jaw': 0.0, 'Nose': 0.0}
('Jaw', 'a') [[0.719025292716306, 0.72075], [0.7150995995742309, 0.715359595959596], [0.7191114602868873, 0.7190732323232324], [0.7183258147904101, 0.7224626262626263], [0.717775862942876, 0.7194863636363635]]
('Jaw', 'b') [[0.7091869836281616, 0.7163565656565656], [0.707965431598155, 0.7157944444444444], [0.7105428556946628, 0.7151530303030303], [0.7098788585331238, 0.7180510101010101], [0.7090754726544681, 0.7148772727272728]]
('Nose', 'a') [[0.7650185006842719, 0.7640585858585859], [0.7634725530944296, 0.7658085858585858], [0.7639084596279588, 0.7680111111111111], [0.7631861726392619, 0.7630691919191921], [0.7626007400273708, 0.7661964646464647]]
('Nose', 'b') [[0.7603730548938111, 0.7630227272727272], [0.7592655481778092, 0.7614691919191918], [0.7589082061939277, 0.7645333333333333], [0.7585356581681788, 0.758220707070707], [0.7617111865781337, 0.765818181818182]]
0.383108
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && export PYTHONPATH=entries/wang-2025 && python - <<'EOF'
import map_video as mv, time, numpy as np
L=mv.list_assets(mv.VIDEO_VERSION)
noimg=[a for a in L if '+image' not in a['path']]; img=[a for a in L if '+image' in a['path']]
print(len(noimg), len(img))
f=mv.open_nwb([a for a in noimg if 'sub-484676' in a['path'] or True][-1])
print([ (k, f['acquisition'][k].attrs.get('neurodata_type')) for k in f['acquisition']])
print('ext' , [k for k in f['acquisition'] if 'external_file' in f['acquisition'][k]])
f.close()
f=mv.open_nwb(img[0]); acq=f['acquisition']
keys=[k for k in acq if acq[k].attrs.get('neurodata_type') in ('ImageSeries',b'ImageSeries')]
print(len(keys), keys[:3], keys[-3:])
views=sorted(set(k.split('_')[2]+'_'+k.split('_')[3] for k in keys)); print(views)
nfr=sum(acq[k]['data'].shape[0] for k in keys); print('frames', nfr)
d=acq[keys[0]]['data']; t=time.time(); x=d[:30]; dt=(time.time()-t)/30; print('per frame s', dt, x.shape, 'est h', nfr*dt/3600)
EOF
```

```
103 71
[('BehavioralEvents', 'BehavioralEvents'), ('BehavioralTimeSeries', 'BehavioralTimeSeries'), ('ElectricalSeries-1', 'ElectricalSeries'), ('ElectricalSeries-2', 'ElectricalSeries'), ('ElectricalSeries-3', 'ElectricalSeries'), ('ElectricalSeries-4', 'ElectricalSeries'), ('ElectricalSeries-5', 'ElectricalSeries')]
ext []
368 ['SC015_020719_side_face_1-0000', 'SC015_020719_side_face_10-0000', 'SC015_020719_side_face_100-0000'] ['SC015_020719_side_face_97-0000', 'SC015_020719_side_face_98-0000', 'SC015_020719_side_face_99-0000']
['side_face']
frames 680502
per frame s 0.019613003730773924 (30, 400, 384, 3) est h 3.7074134068886435
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python tools/entry.py --help 2>&1 | head -30; grep -n "def cmd_\|timeout\|kernel" tools/entry.py | head -40
```

```
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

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
[... 23 more lines not kept]
```

**Agent**

Writing the notebook.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb && cat > $TMPDIR/nb/build.py <<'PYEOF'
import nbformat as nbf
nb = nbf.v4.new_notebook()
C = []
def md(s, tags=None): C.append(nbf.v4.new_markdown_cell(s.strip("\n"), metadata={"tags": tags or []}))
def code(s, tags=None): C.append(nbf.v4.new_code_cell(s.strip("\n"), metadata={"tags": tags or []}))

md(r"""
# Wang et al. (2025) on DANDI:000363

**Paper.** Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025), "Brain-wide analysis reveals movement encoding structured across and within brain areas", *Nature Neuroscience*, doi:10.1038/s41593-025-02114-x. The claims file (`claims/wang-2025.yaml`) was written from the version of record with its Methods, Extended Data legends and Supplementary Information, and from the paper's code (github.com/druckmann-lab/MapVideoAnalysis at commit 7d27624).

**Dataset.** DANDI:000363, Mesoscale Activity Map Dataset, pinned at version **0.230822.0128** (doi:10.48324/dandi.000363/0.230822.0128). This is the version the paper cites in its Data availability statement ("publicly available via the DANDI archive at https://doi.org/10.48324/dandi.000363/0.230822.0128"), so the protocol pins it. The newest published version, 0.231012.2129, holds the same 174 sessions and adds the raw video (ImageSeries) to 71 of them. No tested claim uses the video. The notebook reads that version only to list which sessions have video and to time how long reading it would take (section "Video").

**Outside inputs.** The authors' processed-data deposit on Zenodo (doi:10.5281/zenodo.16740783), read by range requests without downloading the archive. Three members are used: `area2anno.json` (the paper's grouping of CCF annotation names into areas), `cal4cat-delay.pickle` (the 106 session names of Figs. 6 and 7) and `mousebrainontology_heirarchy_cortexMaskExclusions21_sc.xlsx` (the Allen hierarchy the code uses). They supply only labels and session names. Every measurement comes from the dataset.

| Claim | Tested here |
|---|---|
| link-authors-deposit | tested |
| data-scale | tested |
| fig6e-marker-clustering | tested (jaw and nose markers only) |
| fig2b-medulla-vs-midbrain, fig2b-area-ordering, edfig3-epochs, fig2e-method-improvement, fig2-ordering-across-methods, edfig1-reliable-unpredicted | blocked: need the video embedding (and the end-to-end network) |
| fig3-thalamus-nonuniform, fig3e-nearest-neighbor, fig3f-thalamic-nuclei, thalamus-ev-not-rate, supfig2-noise-injection | blocked: need the video embedding |
| fig4b-medulla-leads, edfig6-offset-ev-correlation, fig5a-somatosensory-vs-alm, fig5b-po-vs-vm, fig5c-pretectal-vs-scm, fig5-significant-offsets, fig4e-alm-depth | blocked: need the video embedding |
| fig6a-choice-from-video, fig6d-mouse-clustering, fig6-marker-vs-embedding-decoding, edfig7-performance-correlation, fig7b-jaw-differs, fig7c-modulation-nonuniform, fig7d-alm-midbrain-vs-medulla, edfig10-subtraction-consistent | blocked: need the video embedding |
| supp-session-independent-autoencoder | blocked: needs the video |
""")

code(r"""
import os, io, json, re, time, zlib, zipfile, pickle, pickletools, resource, collections, warnings
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
warnings.filterwarnings("ignore")
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import numpy as np, pandas as pd, remfile
from scipy import stats
import matplotlib.pyplot as plt
import map_video as mv

PAPER = "wang-2025"
def seed_of(claim): return zlib.crc32(f"{PAPER}/{claim}".encode())
T0 = time.time()
print("dataset", mv.DANDISET, "version", mv.VERSION, "| video version read for timing only:", mv.VIDEO_VERSION)
""")

md(r"""
## Data check

Every session's metadata, units table columns (classification, quality, annotation, rate, probe target), trial table and tracking series are read from the 174 files of the pinned version. Spike times and tracking samples are not read here.
""")

code(r"""
assets = mv.list_assets(mv.VERSION)
with ThreadPoolExecutor(8) as ex:
    metas = list(ex.map(mv.session_meta, assets))
for m in metas:
    m["name"] = mv.session_name(m)
print(f"read {len(metas)} files in {time.time()-T0:.0f} s")
""")

code(r"""
print("files", len(assets), "| total size %.1f GB" % (sum(a['size'] for a in assets) / 1e9))
print("subjects (subject_id)", len({m['subject_id'] for m in metas}), "| mice (subject description)", len({m['mouse'] for m in metas}))
print("sessions per mouse", dict(sorted(collections.Counter(m['mouse'] for m in metas).items())))
# trials
tot = collections.Counter(); excl = collections.Counter()
for m in metas:
    tr = m["trials"]
    tot.update(tr["outcome"])
    excl["early lick"] += sum(x == "early" for x in tr["early_lick"])
    excl["photoinhibition"] += sum(x not in ("N/A", "", "nan") for x in tr["photostim_onset"])
    excl["free_water"] += sum(int(x) == 1 for x in tr["free_water"])
    excl["auto_water"] += sum(int(x) == 1 for x in tr["auto_water"])
print("trials", sum(tot.values()), "by outcome", dict(tot), "| flagged:", dict(excl))
print("task values", collections.Counter(x for m in metas for x in m["trials"]["task"]))
print("instruction values", collections.Counter(x for m in metas for x in m["trials"]["trial_instruction"]))
kept = [int((mv.good_trials(m["trials"]) & (np.array(m["trials"]["outcome"]) == "hit")).sum()) for m in metas]
print("correct trials kept per session: min %d, median %d, max %d" % (min(kept), np.median(kept), max(kept)))
# units
cls = collections.Counter(c for m in metas for c in m["classification"])
qual = collections.Counter(c for m in metas for c in m["unit_quality"])
print("units", sum(m['n_units'] for m in metas), "| classification", dict(cls), "| unit_quality", dict(qual))
ann_by_cls = collections.Counter((c, a != "") for m in metas for c, a in zip(m["classification"], m["anno_name"]))
print("annotation present, by classification", dict(ann_by_cls))
rates = np.concatenate([m["rate"] for m in metas])
print("avg_firing_rate (Hz): min %.3g, median %.3g, max %.3g, NaN %d" % (np.nanmin(rates), np.nanmedian(rates), np.nanmax(rates), np.isnan(rates).sum()))
ccf = np.concatenate([m["unit_ccf"] for m in metas])
print("electrode CCF x, y, z (um): ranges", [(round(np.nanmin(c)), round(np.nanmax(c))) for c in ccf.T])
print("probe targets", collections.Counter(t for m in metas for t in set(m["unit_target"])).most_common())
# tracking
print("tracking series sets", collections.Counter(tuple(sorted(m['tracking'])) for m in metas))
jaw_n = np.array([m['tracking']['Camera0_side_JawTracking']['n'] for m in metas])
print("jaw tracking samples per session: min %d, max %d" % (jaw_n.min(), jaw_n.max()))
print("sessions with video (ImageSeries) in the pinned version:", sum(m['has_video'] for m in metas))
""", tags=["sanity"])

md(r"""
Checks of the description against the values, stated:

- 28 subjects and 174 sessions; the subject descriptions hold the authors' mouse names (SC011 to SC067), which the session identifiers repeat (`SC015_20190208_133600_s2`).
- The trial table has the exclusions the paper lists (early licks, photoinhibition onset, free water, outcome "ignore"). `free_water` and `auto_water` have no description; both are used as free-water flags (see the helper).
- Units carry an Allen CCF annotation (`anno_name`) only where `classification` is "good" (or "nan"); the "unlabelled" units have none. The electrodes table gives CCF coordinates in micrometres, within the 10 um Allen volume (about 0 to 13,200 by 8,000 by 11,400 um).
- Every session has DeepLabCut jaw, nose and tongue tracking from the side camera (`Camera0_side_*`, columns x, y, likelihood, unit "a.u."), and none has video in the pinned version.

The frame rate of the tracking and its clock against the trial table are checked below, with the marker data.
""")

md(r"""
## Video: what the dataset holds

The paper's embedding and end-to-end analyses (Figs. 2 to 7) start from the raw side-view video. The pinned version has none. The newest version, 0.231012.2129, adds ImageSeries to 71 files. The cell lists which of the paper's 106 sessions (named in the authors' deposit, `cal4cat-delay.pickle`, see link-authors-deposit) have video in any version.
""")

code(r"""
# authors' deposit (Zenodo), read by range requests; the pickle is checked to reference numpy only
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
area2anno = json.loads(dep.read("area2anno.json"))
raw = dep.read("cal4cat-delay.pickle")
globs = {arg for op, arg, pos in pickletools.genops(raw) if op.name in ("GLOBAL", "STACK_GLOBAL")}
assert all(g.startswith("numpy") for g in globs), globs
cal = pickle.loads(raw)
paper_sessions = [str(k) for k in cal]
print("deposit sessions", len(paper_sessions), "| pickle globals", sorted(globs))
""")

code(r"""
newest = mv.list_assets(mv.VIDEO_VERSION)
key = lambda p: re.sub(r"_behavior.*", "", p)
cited_keys = {key(a["path"]): a for a in assets}
newest_keys = {key(a["path"]): a for a in newest}
video_keys = {key(a["path"]) for a in newest if "+image" in a["path"]}
print("pinned version files", len(cited_keys), "| newest version files", len(newest_keys),
      "| same sessions:", set(cited_keys) == set(newest_keys))
by_key = {key(m["path"]): m for m in metas}
def dep_name(m):
    return m["name"]
name_to_meta = collections.defaultdict(list)
for m in metas: name_to_meta[m["name"]].append(m)
def match_session(s):
    base = "_".join(s.split("_")[:2]); c = name_to_meta.get(base, [])
    if len(c) > 1 and re.search(r"_s\d+$", s):
        c = [m for m in c if m["identifier"].endswith("_" + s.split("_")[-1])]
    return c[0] if len(c) == 1 else None
paper_meta = {s: match_session(s) for s in paper_sessions}
paper_keys = {key(m["path"]) for m in paper_meta.values() if m is not None}
print("sessions with video in the newest version:", len(video_keys))
print("the paper's 106 sessions with video in the newest version:", len(paper_keys & video_keys),
      "| without video in any version:", len(paper_keys - video_keys))
print("mice of the paper's sessions without video:", sorted({by_key[k]['mouse'] for k in paper_keys - video_keys}))
""", tags=["finding-video-missing"])

code(r"""
# time to read the video of one session (newest version), to judge whether an embedding can be trained here
f = mv.open_nwb(sorted([a for a in newest if "+image" in a["path"]], key=lambda a: a["path"])[0])
acq = f["acquisition"]
series = [k for k in acq if acq[k].attrs.get("neurodata_type") in ("ImageSeries", b"ImageSeries")]
n_frames = sum(acq[k]["data"].shape[0] for k in series)
d = acq[series[0]]["data"]
t = time.time(); x = d[:30]; per = (time.time() - t) / 30
print(f"{len(series)} ImageSeries (one per trial), {n_frames} frames of {x.shape[1:]} {x.dtype}, chunks {d.chunks}, {d.compression}")
print(f"read time {per*1000:.1f} ms per frame -> {n_frames*per/3600:.1f} h to stream this session once")
print(f"for the paper's {len(paper_keys & video_keys)} sessions with video: about {len(paper_keys & video_keys)*n_frames*per/3600:.0f} h at this rate, before any training")
f.close()
""", tags=["too-large-video"])

md(r"""
## Claim link-authors-deposit

> The authors' processed-data deposit can be linked to the dataset; the CCF annotation names of its area grouping are the dataset's unit annotations, and the sessions of its Fig. 6 and 7 file are sessions of the dataset.

Criterion: annotation names matched after removing commas; sessions by mouse and date (MMDDYY), `_s<n>` naming one of two sessions on a day. Reproduced when each of the 16 areas has at least one name among the dataset's annotations, and at least 95% of the 106 session names match a dataset session, with as many dataset files as named sessions on each day.
""")

code(r"""
ds_names = collections.Counter(a.replace(",", "") for m in metas for a in m["anno_name"] if a not in ("", "nan"))
rows = []
for area, names in area2anno.items():
    hit = [n for n in names if n in ds_names]
    rows.append((area, len(names), len(hit), sum(ds_names[n] for n in hit)))
t = pd.DataFrame(rows, columns=["area", "names", "names in dataset", "annotated units"])
print(t.to_string(index=False))
all_names = {n for v in area2anno.values() for n in v}
print(f"areas with at least one name found: {(t['names in dataset'] > 0).sum()} of {len(t)}; "
      f"distinct names matched {len(all_names & set(ds_names))} of {len(all_names)}")
""", tags=["claim:link-authors-deposit"])

code(r"""
matched = {s: m for s, m in paper_meta.items() if m is not None}
day_dep = collections.Counter("_".join(s.split("_")[:2]) for s in paper_sessions)
day_ds = collections.Counter(m["name"] for m in metas)
day_ok = all(day_ds.get(d) == c for d, c in day_dep.items())
print(f"sessions matched {len(matched)} of {len(paper_sessions)} ({100*len(matched)/len(paper_sessions):.1f}%), distinct files {len({m['path'] for m in matched.values()})}")
print("days where the dataset has as many files as named sessions:", sum(day_ds.get(d) == c for d, c in day_dep.items()), "of", len(day_dep), "->", day_ok)
print("mice of matched sessions", len({m['mouse'] for m in matched.values()}), sorted({m['mouse'] for m in matched.values()}))
# do the matched records agree? per-session trial groups of the deposit (samp) against correct trials kept here
cmp = []
for s, m in matched.items():
    n_dep = len(next(iter(cal[s]["samp"].values())))
    n_ds = int((mv.good_trials(m["trials"]) & (np.array(m["trials"]["outcome"]) == "hit")).sum())
    cmp.append((s, n_dep, n_ds))
cmp = pd.DataFrame(cmp, columns=["session", "deposit trials (samp)", "correct trials kept here"])
diff = cmp.iloc[:, 2] - cmp.iloc[:, 1]
print("correct trials here minus deposit trials: min %d, median %d, max %d; equal in %d, within 10 in %d of %d"
      % (diff.min(), diff.median(), diff.max(), (diff == 0).sum(), (diff.abs() <= 10).sum(), len(diff)))
""", tags=["claim:link-authors-deposit"])

md(r"""
**Result: ...**
""", tags=["conclusion"])

md(r"""
## Claim data-scale

> The analysis covers more than 50,000 neurons recorded in more than a dozen cortical and subcortical structures, simultaneously with high-speed video of orofacial movements.

Criterion: units passing the dataset's quality labels in the sessions with video, after the paper's trial exclusions; more than 50,000, in more than 12 distinct structures at the level of the areas the paper names; counts before and after the 2 Hz filter.

Readings of "sessions with video": (i) the paper's 106 sessions (link-authors-deposit), (ii) all 174 sessions (every one has the side-camera tracking made from the video), (iii) the 71 sessions with video in the newest version. Quality labels: `classification` "good" (the column described as the single-unit label; only these units carry a CCF annotation), and `unit_quality` "good" as a variant. Structures: the groups of the paper's `area2anno.json` that hold at least one unit, plus ALM (units on probes targeted to ALM, as the paper's code defines it); and as a variant the Allen major divisions of the deposit's hierarchy table, with ALM apart from the rest of isocortex. The 2 Hz filter uses the file's `avg_firing_rate`. The trial exclusions do not change which units exist. In the sanity check, sessions with no kept trial would be dropped; none is.
""")

code(r"""
hier = pd.read_excel(io.BytesIO(dep.read("mousebrainontology_heirarchy_cortexMaskExclusions21_sc.xlsx")), header=None, names=["id", "name", "path"])
norm = lambda s: re.sub(r"\s+", " ", re.sub(r"[,/]", " ", str(s))).strip().lower()
id_path = {norm(n): p for n, p in zip(hier["name"], hier["path"])}
MAJOR = {315: "Isocortex", 698: "Olfactory areas", 1089: "Hippocampal formation", 703: "Cortical subplate",
         477: "Striatum", 803: "Pallidum", 549: "Thalamus", 1097: "Hypothalamus", 313: "Midbrain",
         771: "Pons", 354: "Medulla", 512: "Cerebellum", 1009: "fiber tracts", 73: "ventricular systems"}
def major(a):
    p = id_path.get(norm(a))
    if p is None: return None
    ids = [int(x) for x in p.strip("/").split("/")]
    for i in ids[::-1]:
        if i in MAJOR: return MAJOR[i]
    return "other"
anno2area = collections.defaultdict(list)
for area, names in area2anno.items():
    for n in names: anno2area[n].append(area)
ann_all = {a for m in metas for a in m["anno_name"] if a not in ("", "nan")}
unmapped = sorted(a for a in ann_all if major(a) is None)
print("annotation names", len(ann_all), "| not in the hierarchy table:", len(unmapped), unmapped[:8])

def count(sessions, label):
    rows = []
    for m in sessions:
        lab = np.array(m[label]) == "good"
        r = np.array(m["rate"]); alm = np.array(["ALM" in t for t in m["unit_target"]])
        for i in np.flatnonzero(lab):
            a = m["anno_name"][i]
            rows.append((alm[i], r[i] > 2, a))
    df = pd.DataFrame(rows, columns=["alm", "above2", "anno"])
    def structs(d):
        g = set()
        for alm, a in zip(d["alm"], d["anno"]):
            if alm: g.add("ALM"); continue
            for ar in anno2area.get(a.replace(",", ""), []): g.add(ar)
        maj = {("ALM" if alm else major(a)) for alm, a in zip(d["alm"], d["anno"]) if alm or major(a)}
        maj.discard("fiber tracts"); maj.discard("ventricular systems"); maj.discard("other")
        return g, maj
    g_all, maj_all = structs(df); g2, maj2 = structs(df[df.above2])
    return dict(units=len(df), units_2hz=int(df.above2.sum()), area_groups=len(g_all), area_groups_2hz=len(g2),
                major=len(maj_all), major_2hz=len(maj2), groups=sorted(g_all), majors=sorted(maj_all))

readings = {"(i) paper's 106 sessions": [m for m in paper_meta.values() if m is not None],
            "(ii) all 174 sessions": metas,
            "(iii) 71 sessions with video (newest version)": [by_key[k] for k in video_keys]}
out = []
for rd, ss in readings.items():
    for label in ("classification", "unit_quality"):
        c = count(ss, label)
        out.append((rd, label, len(ss), c["units"], c["units_2hz"], c["area_groups"], c["area_groups_2hz"], c["major"], c["major_2hz"]))
        if label == "classification": print(rd, "| area groups:", c["groups"], "| major divisions:", c["majors"])
scale = pd.DataFrame(out, columns=["reading", "quality label", "sessions", "units", "units >2 Hz", "area groups", "area groups >2 Hz", "major divisions", "major >2 Hz"])
print(scale.to_string(index=False))
""", tags=["claim:data-scale"])

md(r"""
**Result: ...**
""", tags=["conclusion"])

md(r"""
## Claim fig6e-marker-clustering

> With single markers the mouse-specific structure of uninstructed movements remains; for some mice the nose is more informative than the jaw and for others the jaw more than the nose.

Criterion (claims file): per session the delay-epoch choice AUC from the nose marker alone and from the jaw marker alone; clusters by mouse; only sessions with jaw or nose AUC of at least 0.65 and mice with two or more such sessions; Calinski-Harabasz score against 1,000 random reassignments of the mouse labels, p the fraction of null scores at or above the observed; decoder readings of fig6a-choice-from-video applied to the marker positions. Reproduced when the score is 12.57 ± 1.257 and p < 0.001, and both kinds of mice occur.

Method details, each from the paper or the claims file (also in the helper's docstring): the paper's 106 sessions (link-authors-deposit); correct trials after the paper's exclusions, 20-fold stratified cross-validation (Methods, Trial selection and cross-validation); label the instructed direction; L2 logistic regression with the penalty by inner fivefold CV (fig6a reading (a)); delay epoch -1.2 to 0 s with 150 ms trimmed at each edge; five-sigma velocity outliers interpolated (Methods). Readings run: decoder (a) the five-frame window of x and y (10 features) and (b) the single frame (2 features); session AUC (p) from the pooled out-of-fold predictions and (f) as the mean of the 20 per-fold AUCs, which the paper does not settle. Deviation for run time: the AUC is computed at ten bins 100 ms apart across the trimmed delay epoch, not every 3.4 ms. The decoder's folds use the claim's seed and the four seeds 1000 to 4000 above it; the label permutations use a second generator (seed plus 1).
""")

code(r"""
S6E = seed_of("fig6e-marker-clustering")
SEEDS = [S6E + k for k in (0, 1000, 2000, 3000, 4000)]
asset_by_path = {a["path"]: a for a in assets}
jobs = [(s, m) for s, m in paper_meta.items() if m is not None]
t = time.time()
with ProcessPoolExecutor(4) as ex:
    futs = {s: ex.submit(mv.session_marker_aucs, asset_by_path[m["path"]], m, SEEDS) for s, m in jobs}
    marker = {s: f.result() for s, f in futs.items()}
print(f"{len(marker)} sessions decoded in {(time.time()-t)/60:.1f} min; peak memory of this process {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.2f} GB")
""")

code(r"""
# clock check: tongue visibility (DeepLabCut likelihood) rises after the go cue, and not 1 s earlier
ck = pd.DataFrame([(s, r["clock"]["frame_dt_ms"], *r["clock"]["true"][:2], *r["clock"]["shifted"][:2],
                    r["clock"]["go_range"][1] <= r["clock"]["track_range"][1] + 1)
                   for s, r in marker.items()],
                  columns=["session", "frame ms", "pre go", "post go", "pre shifted", "post shifted", "go cues inside tracking"])
ck["rise"] = ck["post go"] - ck["pre go"]; ck["rise shifted"] = ck["post shifted"] - ck["pre shifted"]
print("frame interval (ms): min %.3f, max %.3f" % (ck["frame ms"].min(), ck["frame ms"].max()))
print("tongue likelihood rise at the go cue: median %.3f (min %.3f); with go cues shifted 1 s earlier: median %.3f (max %.3f)"
      % (ck["rise"].median(), ck["rise"].min(), ck["rise shifted"].median(), ck["rise shifted"].max()))
print("sessions where the rise at the go cue exceeds the shifted one:", (ck["rise"] > ck["rise shifted"]).sum(), "of", len(ck))
print("sessions whose last go cue falls inside the tracking:", ck["go cues inside tracking"].sum(), "of", len(ck))
print("trials decoded per session: min %d, median %d, max %d; NaN marker values: max fraction %.4f"
      % (min(r["n_trials"] for r in marker.values()), np.median([r["n_trials"] for r in marker.values()]),
         max(r["n_trials"] for r in marker.values()), max(max(r["nan_frac"].values()) for r in marker.values())))
""", tags=["clock-check"])

code(r"""
mouse_of = {s: paper_meta[s]["mouse"] for s in marker}
def table(reading, kind, k):
    j = 0 if kind == "p" else 1
    return pd.DataFrame({"session": list(marker), "mouse": [mouse_of[s] for s in marker],
                         "jaw": [marker[s]["auc"][("Jaw", reading)][k][j] for s in marker],
                         "nose": [marker[s]["auc"][("Nose", reading)][k][j] for s in marker]})

def ch_test(df, rng):
    sel = df[(df.jaw >= 0.65) | (df.nose >= 0.65)]
    keep = sel.mouse.map(sel.mouse.value_counts()) >= 2
    sel = sel[keep]
    obs, null, p = mv.calinski_null(sel[["nose", "jaw"]].to_numpy(), sel.mouse.to_numpy(), rng)
    per_mouse = sel.assign(nose_gt=sel.nose > sel.jaw).groupby("mouse").nose_gt.mean()
    return dict(sessions=len(sel), mice=sel.mouse.nunique(), CH=obs, null_mean=null.mean(), null_sd=null.std(),
                p=p, nose_mice=int((per_mouse > 0.5).sum()), jaw_mice=int((per_mouse < 0.5).sum()))

rows = []
for reading in ("a", "b"):
    for kind in ("p", "f"):
        for k, s in enumerate(SEEDS):
            r = ch_test(table(reading, kind, k), np.random.default_rng(s + 1))
            rows.append(dict(decoder=reading, auc=kind, seed_offset=s - S6E, **r))
res6e = pd.DataFrame(rows)
res6e["within tol"] = (res6e.CH - 12.57).abs() <= 1.257
pd.set_option("display.width", 200)
print(res6e.round(3).to_string(index=False))
""", tags=["claim:fig6e-marker-clustering"])

code(r"""
main = table("a", "p", 0)
print("all 106 sessions, decoder (a), pooled AUC, claim seed:")
print("  jaw AUC: mean %.3f, range %.3f to %.3f | nose AUC: mean %.3f, range %.3f to %.3f"
      % (main.jaw.mean(), main.jaw.min(), main.jaw.max(), main.nose.mean(), main.nose.min(), main.nose.max()))
print("  sessions with jaw or nose AUC >= 0.65:", ((main.jaw >= 0.65) | (main.nose >= 0.65)).sum(),
      "| sessions above 0.6 (the legend's highlight):", ((main.jaw > 0.6) | (main.nose > 0.6)).sum())
sel = main[(main.jaw >= 0.65) | (main.nose >= 0.65)]
sel = sel[sel.mouse.map(sel.mouse.value_counts()) >= 2]
print(sel.groupby("mouse").agg(sessions=("jaw", "size"), jaw=("jaw", "mean"), nose=("nose", "mean"),
                               nose_above_jaw=("nose", lambda x: int((x > sel.loc[x.index, "jaw"]).sum()))).round(3).to_string())
# all sessions, no selection (a variant): CH over all mice
allm = main[main.mouse.map(main.mouse.value_counts()) >= 2]
o, nl, p = mv.calinski_null(allm[["nose", "jaw"]].to_numpy(), allm.mouse.to_numpy(), np.random.default_rng(S6E + 1))
print(f"variant without the 0.65 selection ({len(allm)} sessions, {allm.mouse.nunique()} mice): CH {o:.2f}, null {nl.mean():.2f} +/- {nl.std():.2f}, p {p:.3f}")
fig, ax = plt.subplots(figsize=(5, 5))
for mo, g in sel.groupby("mouse"): ax.plot(g.nose, g.jaw, "^", label=mo)
rest = main.drop(sel.index); ax.plot(rest.nose, rest.jaw, "o", mfc="none", c="0.6")
ax.plot([0.4, 1], [0.4, 1], "k:", lw=0.8); ax.set_xlabel("nose AUC (delay)"); ax.set_ylabel("jaw AUC (delay)")
ax.set_xlim(0.4, 1); ax.set_ylim(0.4, 1); ax.legend(fontsize=6, ncol=2)
print("points outside the axes:", int(((main[["jaw", "nose"]] < 0.4) | (main[["jaw", "nose"]] > 1)).any(axis=1).sum()))
plt.show()
""", tags=["claim:fig6e-marker-clustering"])

md(r"""
**Result: ...**
""", tags=["conclusion"])

md(r"""
## Other data checks

`classification` holds the string "nan" for some units that do carry an annotation; the cell counts them by session.
""")

code(r"""
nan_cls = [(m["identifier"], sum(c == "nan" for c in m["classification"]), m["n_units"]) for m in metas if "nan" in m["classification"]]
print("sessions with classification 'nan':", len(nan_cls), "| units:", sum(n for _, n, _ in nan_cls))
for r in nan_cls[:10]: print("  ", r)
print("descriptions of trial columns:", {c: "" for c in ("outcome", "early_lick", "free_water", "auto_water", "trial_instruction")}, "(empty in every file read; shown for the first file below)")
f = mv.open_nwb(assets[0]); print({c: f["intervals/trials"][c].attrs.get("description") for c in ("outcome", "early_lick", "free_water", "auto_water", "trial_instruction")}); f.close()
""", tags=["finding-classification-nan"])

md(r"""
## Summary

**Result: ...**
""", tags=["summary"])

code(r"""print(f"notebook run time {(time.time()-T0)/60:.1f} min")""")

nb["cells"] = C
nb["metadata"]["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, "entries/wang-2025/reproduce_wang_2025.ipynb")
PYEOF
cd $TMPDIR && . dev/bin/activate && python nb/build.py && echo ok; date -u
```

```
ok
Sun Dec 13 08:12:39 UTC 2026
Shell cwd was reset to
```

**Agent**

Testing the notebook's cells against the cached survey, with fig6e on a few sessions only.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && export PYTHONPATH=entries/wang-2025 MPLBACKEND=Agg && cat > devrun.py <<'EOF'
import nbformat, pickle, sys
nb=nbformat.read('entries/wang-2025/reproduce_wang_2025.ipynb',4)
g={}
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    src=c.source
    if 'list(ex.map(mv.session_meta' in src:
        src=src.replace('metas = list(ex.map(mv.session_meta, assets))','metas = pickle.load(open("metas.pkl","rb"))')
    if 'jobs = [(s, m)' in src:
        src=src.replace('if m is not None]','if m is not None][:int(sys.argv[1])]')
    print(f'--- cell {i} {c.metadata.get("tags")}'); exec(src,g)
EOF
time python devrun.py 6 2>&1 | grep -v Warn
```

```
--- cell 1 []
dataset 000363 version 0.230822.0128 | video version read for timing only: 0.231012.2129
--- cell 3 []
read 174 files in 1 s
--- cell 4 ['sanity']
files 174 | total size 53.6 GB
subjects (subject_id) 28 | mice (subject description) 28
sessions per mouse {'SC011': 8, 'SC013': 5, 'SC015': 4, 'SC016': 4, 'SC017': 5, 'SC022': 5, 'SC023': 6, 'SC026': 4, 'SC027': 6, 'SC030': 4, 'SC031': 3, 'SC032': 4, 'SC033': 4, 'SC035': 4, 'SC038': 10, 'SC043': 6, 'SC045': 7, 'SC048': 9, 'SC049': 7, 'SC050': 7, 'SC052': 9, 'SC053': 10, 'SC060': 6, 'SC061': 6, 'SC064': 9, 'SC065': 9, 'SC066': 7, 'SC067': 6}
trials 94990 by outcome {'ignore': 14095, 'hit': 65254, 'miss': 15641} | flagged: {'early lick': 10805, 'photoinhibition': 18588, 'free_water': 2450, 'auto_water': 1339}
task values Counter({'audio delay': 94990})
instruction values Counter({'right': 48913, 'left': 46077})
correct trials kept per session: min 36, median 255, max 502
units 272227 | classification {'unlabelled': 200922, 'good': 69453, 'nan': 1852} | unit_quality {'multi': 117279, 'good': 154948}
annotation present, by classification {('unlabelled', False): 200922, ('good', True): 69453, ('nan', True): 1852}
avg_firing_rate (Hz): min 0.000174, median 2.29, max 217, NaN 0
electrode CCF x, y, z (um): ranges [(1320, 9960), (340, 7480), (1940, 12840)]
probe targets [('left ALM', 108), ('right ALM', 103), ('left Midbrain', 68), ('right Midbrain', 68), ('right Striatum', 57), ('left Striatum', 54), ('left Thalamus', 45), ('right Thalamus', 36), ('right Medulla', 24), ('left Medulla', 23), ('left ECT', 18), ('right ECT', 14), ('left BLA', 9), ('right BLA', 8)]
tracking series sets Counter({('Camera0_side_JawTracking', 'Camera0_side_NoseTracking', 'Camera0_side_TongueTracking'): 147, ('Camera0_side_JawTracking', 'Camera0_side_NoseTracking', 'Camera0_side_TongueTracking', 'Camera0_side_WhiskerTracking_whisker'): 20, ('Camera0_side_JawTracking', 'Camera0_side_LickPortTracking', 'Camera0_side_NoseTracking', 'Camera0_s
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; python3 - <<'EOF'
import re
t=open('10.1038-s41593-025-02114-x.txt').read()
for pat in ['quality','single unit','single-unit','Kilosort','50,000','sessions with']:
    for m in re.finditer(pat, t):
        print('==',pat, m.start(), t[max(0,m.start()-400):m.start()+400].replace('\n',' ')); print()
EOF
grep -n -i "quality\|50,000\|units" 10.1038-s41593-025-02114-x.supp*.pdf 2>/dev/null | head; ls
```

```
== quality 11617 geted photostimulation uncovers circuit motifs supporting short-term memory. Nat. Neurosci. 24, 259–265 (2021).  10.1101/061481  Pachitariu, M. et al. Kilosort: realtime spike-sorting for extracellular electrophysiology with hundreds of channels. Preprint at bioRxiv https://doi.org/10.1101/061481 (2016).  10.25378/janelia.24066108.v1  Svoboda, K., Chen, S., Li, N. & Colonell, J. Spike sorting and quality control for the Mesoscale Activity Map Project (white paper). Preprint at Janelia Research Campus https://doi.org/10.25378/janelia.24066108.v1 (2023).  10.1109/CVPR.2016.90  He, K. M., Zhang, X. Y., Ren, S. Q. & Sun, J. Deep residual learning for image recognition. In 2016 IEEE Conference on Computer Vision and Pattern Recognition (CVPR) https://doi.org/10.1109/CVPR.2016.90 (IEEE, 2016).  

== quality 59355 ouse (JAX no. 033089). The mice were 3–7 months old at the time of recording. All procedures were in accordance with protocols approved by the Janelia Research Campus Institutional Animal Care and Use Committee. The data were obtained from Neuropixels probes 33 used to record extracellular activity in multiple regions of the mouse brain. To perform spike-sorting, we used Kilosort 56 with a custom quality control pipeline outlined in a whitepaper 57 ( https://doi.org/10.25378/janelia.24066108.v1 ). We then binned spikes into firing rates with a bin width of 40 ms and a stride of 3.4 ms. In addition to neural activity, we recorded high-speed (300 Hz) multiview video of the face, paws and body of the mouse using complementary metal-oxide semiconductor cameras (CM3-U3-13Y3M, FLIR) under infrar

== quality 85830 kmann, S. Targeted photostimulation uncovers circuit motifs supporting short-term memory. Nat. Neurosci. 24 , 259–265 (2021). Article CAS PubMed Google Scholar Pachitariu, M. et al. Kilosort: realtime spike-sorting for extracellular electrophysiology with hundreds of channels. Preprint at bioRxiv https://doi.org/10.1101/061481 (2016). Svoboda,
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' 2>&1 | tail -40
import remfile, zipfile, io, scipy.io as sio, h5py, numpy as np
z=zipfile.ZipFile(remfile.File("https://zenodo.org/records/16740783/files/MapVideoAnalysisProcessedData.zip?download=1"))
b=z.read('ephys_for_e2e/map-export_SC065_20210506_174036_s7_p1.mat')
open('export.mat','wb').write(b)
try:
    d=sio.loadmat(io.BytesIO(b), squeeze_me=True, struct_as_record=False)
    for k,v in d.items():
        if k.startswith('__'): continue
        print(k, type(v).__name__, getattr(v,'shape',None), getattr(v,'dtype',None))
except Exception as e:
    print('loadmat fail', e)
    f=h5py.File(io.BytesIO(b),'r'); print(list(f.keys()))
EOF
```

```
probe_insertion_info mat_struct None None
neuron_single_units ndarray (398,) object
neuron_unit_waveforms ndarray (398,) object
neuron_unit_info ndarray (398, 8) object
neuron_unit_quality_control mat_struct None None
behavior_report ndarray (545,) int32
behavior_early_report ndarray (545,) int32
behavior_lick_times ndarray (545,) object
behavior_lick_directions ndarray (545,) object
behavior_is_free_water ndarray (545,) int32
behavior_is_auto_water ndarray (545,) int32
behavior_auto_learn ndarray (545,) <U1
task_trial_type ndarray (545,) object
task_stimulation ndarray (545, 4) float64
trial_end_time ndarray (2, 545) float64
task_sample_time ndarray (2, 545) float64
task_delay_time ndarray (2, 545) float64
task_cue_time ndarray (2, 545) float64
tracking mat_struct None None
histology mat_struct None None
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' 2>&1 | tail -40
import scipy.io as sio, numpy as np, pickle, collections, re
d=sio.loadmat('export.mat', squeeze_me=True, struct_as_record=False)
pi=d['probe_insertion_info']; print({k:getattr(pi,k) for k in pi._fieldnames})
print(d['neuron_unit_info'][:3])
qc=d['neuron_unit_quality_control']; print(qc._fieldnames)
for k in qc._fieldnames[:30]:
    v=getattr(qc,k); print(k, getattr(v,'shape',None), (collections.Counter(v.tolist()).most_common(4) if hasattr(v,'dtype') and v.dtype==object else (v[:3] if hasattr(v,'__len__') else v)))
h=d['histology']; print(h._fieldnames)
M=pickle.load(open('metas.pkl','rb'))
m=[m for m in M if m['identifier'].startswith('SC065_20210506')][0]
print(m['identifier'], len(m['trials']['outcome']))
grp=np.array(m['unit_group']); print(collections.Counter(grp))
for g in sorted(set(grp)):
    s=grp==g; print(g, s.sum(), collections.Counter(np.array(m['classification'])[s]), collections.Counter(np.array(m['unit_quality'])[s]), set(np.array(m['unit_target'])[s]))
EOF
```

```
{'skull_reference': 'Bregma', 'ap_location': -100.0, 'ml_location': 1900.0, 'depth': -4300.0, 'theta': 18.0, 'phi': 180.0, 'beta': 90.0, 'probe_type': 'neuropixels 2.0 - SS', 'recordable_brain_regions': 'right Striatum'}
[[0 'multi' 0.0 -4300.0 1 1 'unknown' 'right Striatum']
 [1 'multi' 0.0 -4300.0 1 1 'unknown' 'right Striatum']
 [2 'multi' 32.0 -4300.0 2 1 'unknown' 'right Striatum']]
['unit_amp', 'unit_snr', 'isi_violation', 'avg_firing_rate', 'drift_metric', 'left_trials_drift_metric', 'right_trials_drift_metric', 'presence_ratio', 'amplitude_cutoff', 'isolation_distance', 'l_ratio', 'd_prime', 'nn_hit_rate', 'nn_miss_rate', 'silhouette_score', 'max_drift', 'cumulative_drift', 'duration', 'halfwidth', 'pt_ratio', 'repolarization_slope', 'recovery_slope', 'spread', 'velocity_above', 'velocity_below']
unit_amp (398,) [69.2037361  84.44129874 84.3741677 ]
unit_snr (398,) [2.39305609 2.91343571 3.21311013]
isi_violation (398,) [1. 1. 0.]
avg_firing_rate (398,) [4.96222e+00 6.20094e+00 5.56387e-03]
drift_metric (398,) [0.419794  0.48028   0.0218683]
left_trials_drift_metric (398,) [0.461538  0.48495   0.0234114]
right_trials_drift_metric (398,) [0.378049  0.47561   0.0203252]
presence_ratio (398,) [0.99 0.99 0.19]
amplitude_cutoff (398,) [0.0452585 0.088211  0.454838 ]
isolation_distance (398,) [4.88321e+01 7.65816e+01 7.29585e+13]
l_ratio (398,) [0.0178047  0.00146004        nan]
d_prime (398,) [-2.62308  5.84346 -5.97502]
nn_hit_rate (398,) [0.918    0.991333 0.      ]
nn_miss_rate (398,) [8.29346e-03 3.73599e-03 3.33367e-05]
silhouette_score (398,) [0.0951654 0.126186        nan]
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' 2>&1 | tail -10
import scipy.io as sio, numpy as np, collections
d=sio.loadmat('export.mat', squeeze_me=True, struct_as_record=False)
h=d['histology']; u=np.atleast_1d(h.unit); print('histology units', len(u), u[:5]); print(collections.Counter(np.atleast_1d(h.annotation)).most_common(4))
info=d['neuron_unit_info']; print(collections.Counter(info[:,1]))
EOF
```

```
histology units 398 [0 1 2 3 4]
[(np.str_('Caudoputamen                                    '), 334), (np.str_('Primary somatosensory area, upper limb, layer 6a'), 53), (np.str_('Cortical subplate                               '), 4), (np.str_('corpus callosum, body                           '), 4)]
Counter({'good': 253, 'multi': 145})
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' 2>&1 | tail -20
import scipy.io as sio, numpy as np, collections, pickle, sys
sys.path.insert(0,'entries/wang-2025'); import map_video as mv
d=sio.loadmat('export.mat', squeeze_me=True, struct_as_record=False)
al=d['behavior_auto_learn']; print('auto_learn', collections.Counter(al))
rep=d['behavior_report']; early=d['behavior_early_report']; fw=d['behavior_is_free_water']; aw=d['behavior_is_auto_water']
stim=d['task_stimulation']; print('stim cols', stim[:3]); tt=d['task_trial_type']; print(collections.Counter(tt))
print('report', collections.Counter(rep), 'early', collections.Counter(early), 'fw', collections.Counter(fw), 'aw', collections.Counter(aw))
photo=stim[:,0]>0
for name,sel in [('base',(rep==1)&(early==0)&(fw==0)&(aw==0)&~photo),('+autolearn=0',(rep==1)&(early==0)&(fw==0)&(aw==0)&~photo&(al=='0'))]:
    print(name, sel.sum())
cal=pickle.loads(open('cal4cat.bytes','rb').read())
k=[k for k in cal if str(k).startswith('SC065_0506')]; print(k, [len(v) for v in cal[k[0]]['samp'].values()] if k else '')
M=pickle.load(open('metas.pkl','rb')); m=[m for m in M if m['identifier'].startswith('SC065_20210506')][0]
tr=m['trials']; print('nwb kept', int((mv.good_trials(tr)&(np.array(tr['outcome'])=='hit')).sum()))
EOF
```

```
auto_learn Counter({np.str_('4'): 534, np.str_('1'): 11})
stim cols [[ 0. nan nan nan]
 [ 0. nan nan nan]
 [ 0. nan nan nan]]
Counter({'l': 299, 'r': 246})
report Counter({np.int32(1): 453, np.int32(-1): 58, np.int32(0): 34}) early Counter({np.int32(0): 449, np.int32(1): 96}) fw Counter({np.int32(0): 518, np.int32(1): 27}) aw Counter({np.int32(0): 543, np.int32(1): 2})
base 276
+autolearn=0 0
['SC065_050621'] [244, 244, 244, 244]
nwb kept 276
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && export PYTHONPATH=entries/wang-2025 MPLBACKEND=Agg && sed -i 's/^import nbformat, pickle, sys/import nbformat, pickle, sys/; s/exec(src,g)/g["sys"]=sys; g["pickle"]=pickle; exec(src,g)/' devrun.py && python - <<'EOF'
# skip slow cells: write a variant that only runs from cell 0..4, 7, 8(skip video timing), 12.. 
EOF
time python devrun.py 8 2>&1 | grep -v Warn | sed -n '/cell 18/,$p'
```

```
--- cell 18 []
8 sessions decoded in 1.9 min; peak memory of this process 0.50 GB
--- cell 19 ['clock-check']
frame interval (ms): min 3.400, max 3.400
tongue likelihood rise at the go cue: median 0.544 (min 0.047); with go cues shifted 1 s earlier: median -0.001 (max 0.000)
sessions where the rise at the go cue exceeds the shifted one: 8 of 8
sessions whose last go cue falls inside the tracking: 8 of 8
trials decoded per session: min 260, median 302, max 450; NaN marker values: max fraction 0.0000
--- cell 20 ['claim:fig6e-marker-clustering']
Traceback (most recent call last):
  File "/tmp/claude-1001/devrun.py", line 11, in <module>
    print(f'--- cell {i} {c.metadata.get("tags")}'); g["sys"]=sys; g["pickle"]=pickle; exec(src,g)
                                                                                       ~~~~^^^^^^^
  File "<string>", line 21, in <module>
  File "<string>", line 12, in ch_test
  File "entries/wang-2025/map_video.py", line 290, in calinski_null
    obs = calinski_harabasz_score(F, labels)
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/sklearn/utils/_param_validation.py", line 218, in wrapper
    return func(*args, **kwargs)
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/sklearn/metrics/cluster/_unsupervised.py", line 389, in calinski_harabasz_score
[... 12 more lines not kept]
```

**Agent**

Dev run works; the CH error is only because 8 sessions give too few mice. A full run should take about 30 min. Writing `entry.yaml` and `requirements.in`, then locking and running.

**Agent calls Bash**

```bash
cd entries/wang-2025 && cat > requirements.in <<'EOF'
h5py
matplotlib
numpy
openpyxl
pandas
remfile
requests
scikit-learn
scipy
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: wang-2025
type: reproduction
title: Movement encoding across the brain from the Mesoscale Activity Map (Wang et al. 2025)
description: Tests the findings of Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li and Druckmann
  (2025) that can be tested on dandiset 000363 at the version the paper cites (0.230822.0128), which
  holds the Neuropixels units, trials and DeepLabCut jaw, nose and tongue tracking of 174 sessions
  from 28 mice, but no video. It links the authors' processed-data deposit to the dataset, counts the
  units and structures, and decodes choice from the jaw and nose markers to test the mouse-specific
  clustering of Fig. 6e. The analyses that rest on the autoencoder embedding or end-to-end networks
  of the raw video are blocked; the newest version has video for 34 of the paper's 106 sessions.
license: Apache-2.0
notebooks:
- path: reproduce_wang_2025.ipynb
  title: Reproducing Wang et al. (2025) from dandiset 000363
  runtime_minutes: 30
helpers:
- map_video.py
related:
- id: dandi:000363/0.230822.0128
  relation: uses_data
- id: doi:10.5281/zenodo.16740783
  relation: uses_data
- id: doi:10.1038/s41593-025-02114-x
  relation: reproduces
EOF
cd ../.. && python tools/entry.py lock entries/wang-2025 2>&1 | tail -5 && python tools/entry.py check entries/wang-2025 2>&1 | tail -20
```

```
wrote wang-2025/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent calls Bash**

```bash
date -u; time python tools/entry.py run entries/wang-2025 2>&1 | tail -15; date -u
```

```
Sun Dec 13 08:18:54 UTC 2026
Installed kernelspec registry-wang-2025 in executed/wang-2025/.venv/share/jupyter/kernels/registry-wang-2025
pass  reproduce_wang_2025.ipynb  (1930 s)

real	32m15.040s
user	91m24.479s
sys	0m58.024s
Sun Dec 13 08:51:09 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import nbformat
nb=nbformat.read('executed/wang-2025/reproduce_wang_2025.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags')
    if i<5: continue
    print(f'--- cell {i} {tags}')
    for o in c.outputs:
        if 'text' in o: print(o['text'][-6000:])
        elif o.get('output_type')=='error': print(o['ename'], o['evalue'])
EOF
```

```
--- cell 7 []
deposit sessions 106 | pickle globals ['numpy dtype', 'numpy ndarray', 'numpy.core.multiarray _reconstruct']

--- cell 8 ['finding-video-missing']
pinned version files 174 | newest version files 174 | same sessions: True
sessions with video in the newest version: 71
the paper's 106 sessions with video in the newest version: 34 | without video in any version: 72
mice of the paper's sessions without video: ['SC043', 'SC045', 'SC048', 'SC049', 'SC050', 'SC052', 'SC053', 'SC060', 'SC061', 'SC064', 'SC065', 'SC066', 'SC067']

--- cell 9 ['too-large-video']
368 ImageSeries (one per trial), 680502 frames of (400, 384, 3) uint8, chunks (1, 400, 384, 3), gzip
read time 20.1 ms per frame -> 3.8 h to stream this session once
for the paper's 34 sessions with video: about 129 h at this rate, before any training

--- cell 11 ['claim:link-authors-deposit']
                                            area  names  names in dataset  annotated units
                                         Medulla     79                29             2928
                                        Midbrain     76                24             7495
                                        Striatum     37                14             7664
                                        Thalamus     74                40            12808
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'PYEOF'
p='nb/build.py'; s=open(p).read()
# 1. export check cell inserted before data-scale section
anchor='md(r"""\n## Claim data-scale'
export_cells='''md(r"""
## Data check: the authors' own export of one session

The deposit holds one session-probe export of the authors' data (`ephys_for_e2e/map-export_SC065_20210506_174036_s7_p1.mat`, the right striatum probe of session SC065_20210506_s7). The cell compares it with the same probe in the NWB file: trials kept by the paper's exclusions, unit quality labels, and how many units carry a CCF annotation.
""")

code(r"""
import scipy.io as sio
ex = sio.loadmat(io.BytesIO(dep.read("ephys_for_e2e/map-export_SC065_20210506_174036_s7_p1.mat")), squeeze_me=True, struct_as_record=False)
m = [m for m in metas if m["identifier"].startswith("SC065_20210506_174036")][0]
probe = [g for g in set(m["unit_group"]) if "Striatum" in m["unit_target"][m["unit_group"].index(g)]][0]
on = np.array(m["unit_group"]) == probe
print("NWB probe", probe, "target", ex["probe_insertion_info"].recordable_brain_regions, "| units: NWB", on.sum(), "export", len(ex["neuron_unit_info"]))
print("unit_quality good/multi: NWB", collections.Counter(np.array(m["unit_quality"])[on]), "| export", collections.Counter(ex["neuron_unit_info"][:, 1]))
print("classification in NWB", collections.Counter(np.array(m["classification"])[on]))
print("units with a CCF annotation: NWB anno_name", int((np.array(m["anno_name"])[on] != "").sum()), "of", on.sum(),
      "| export histology", len(np.atleast_1d(ex["histology"].annotation)), "of", len(ex["neuron_unit_info"]))
print("export annotations", collections.Counter(a.strip() for a in np.atleast_1d(ex["histology"].annotation)).most_common(4))
photo = ex["task_stimulation"][:, 0] > 0
kept_ex = int(((ex["behavior_report"] == 1) & (ex["behavior_early_report"] == 0) & (ex["behavior_is_free_water"] == 0) & (ex["behavior_is_auto_water"] == 0) & ~photo).sum())
kept_nwb = int((mv.good_trials(m["trials"]) & (np.array(m["trials"]["outcome"]) == "hit")).sum())
print("trials: export", len(ex["behavior_report"]), "NWB", len(m["trials"]["outcome"]), "| correct trials kept, export", kept_ex, "NWB", kept_nwb,
      "| deposit (cal4cat samp)", len(next(iter(cal["SC065_050621"]["samp"].values()))))
print("over all files: units with anno_name", sum(sum(a not in ("",) for a in mm["anno_name"]) for mm in metas), "of", sum(mm["n_units"] for mm in metas))
""", tags=["finding-annotation-classified-only"])

'''
s=s.replace(anchor, export_cells+anchor,1)
# 2. conclusions
s=s.replace('''md(r"""
**Result: ...**
""", tags=["conclusion"])

md(r"""
## Claim data-scale''','''md(r"""
**Result: reproduced.** All 16 areas of `area2anno.json` have at least one of their names among the dataset's annotations (162 of the 623 names occur), and all 106 session names match one dataset file each (100%), from 21 mice, with as many files as named sessions on each of the 101 days. The matched sessions do not agree exactly on trials: the deposit's Fig. 6 and 7 trial groups are 0 to 57 trials (median 27) smaller than the correct trials kept here by the paper's stated exclusions, and equal in 1 session of 106. The paper does not say what removed them.
""", tags=["conclusion"])

md(r"""
## Claim data-scale''',1)
s=s.replace('''md(r"""
**Result: ...**
""", tags=["conclusion"])

md(r"""
## Claim fig6e''','''md(r"""
**Result: reproduced, resting on an assumption.** The readings disagree, so the one the paper best supports is adopted: units labelled "good" in `unit_quality`, the good/multi label of the authors' own export (cell above, 253 good units on the probe in both), over the paper's 106 sessions. These hold 90,324 units, 52,649 of them above 2 Hz, and the annotated ones fall in 16 area groups of the paper's grouping (13 Allen major divisions with ALM apart). With `classification` "good", the only units with an annotation in the files, the same sessions hold 42,259 units (28,606 above 2 Hz), below 50,000. Over all 174 sessions they hold 69,453. The 71 sessions with video in the newest version hold 58,341 `unit_quality` "good" units (34,049 above 2 Hz) and 25,631 `classification` "good" units.
""", tags=["conclusion"])

md(r"""
## Claim fig6e''',1)
s=s.replace('''md(r"""
**Result: ...**
""", tags=["conclusion"])

md(r"""
## Other data checks''','''md(r"""
**Result: partially reproduced.** Under the claim's seed, decoder reading (a) and the pooled AUC, 33 sessions from 10 mice pass the selection. The Calinski-Harabasz score of the mouse labels is 9.94, against a null of 1.04 ± 0.41 (p < 0.001; no shuffle reached it). In 4 mice the nose is the more informative marker in most sessions, and in 6 the jaw. The clustering and the two kinds of mice hold. The score is below the paper's 12.57 ± 1.257 under every reading and seed (6.34 to 10.84), so the clustering is weaker than reported. The tongue clock check holds in all 106 sessions: tongue likelihood rises at the go cue (median 0.489) and not 1 s earlier (median -0.001).
""", tags=["conclusion"])

md(r"""
## Other data checks''',1)
s=s.replace('''md(r"""
## Summary

**Result: ...**
""", tags=["summary"])''','''md(r"""
## Summary

| Claim | Outcome |
|---|---|
| link-authors-deposit | reproduced |
| data-scale | reproduced (assumption: `unit_quality` "good", the paper's 106 sessions) |
| fig6e-marker-clustering | partially reproduced (CH 9.94 against 12.57 ± 1.257; p < 0.001; both kinds of mice) |
| the other 27 claims | blocked: they need the autoencoder embedding (or the end-to-end networks) of the raw video |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**How the analysis differs from the paper's.** The marker decoding of fig6e uses ten time bins 100 ms apart in the trimmed delay epoch, not every 3.4 ms bin. It uses the dataset's correct trials after the paper's stated exclusions, which are 0 to 57 trials per session more than the authors' deposit holds. It runs the decoder and AUC readings the paper leaves open (five-frame or single-frame x and y; pooled or per-fold AUC), and all give the same outcome.

**What was found about the dataset.**
- The version the paper cites (0.230822.0128) holds no video. The newest version (0.231012.2129) has video for 71 of the 174 sessions, and for 34 of the paper's 106; 72 of the paper's sessions, from 13 mice, have video in no version (cell `finding-video-missing`). Streaming the video of one session takes hours (cell `too-large-video`).
- `anno_name` holds a CCF annotation only for units whose `classification` is "good" (71,305 of 272,227 units). The authors' own export annotates every unit of the probe it holds (cell `finding-annotation-classified-only`).
- One session (SC017_20190216_162508_s4) has the string "nan" as `classification` for all its 1,852 units, which nonetheless carry annotations (cell `finding-classification-nan`).
- The trial table columns (`outcome`, `early_lick`, `free_water`, `auto_water`, `trial_instruction`) have empty descriptions; `free_water` and `auto_water` are two undescribed water flags.

Checks that passed: unit, trial and tracking counts; CCF coordinates within the Allen volume; tracking at 3.4 ms per frame; the tracking shares the trial clock (tongue visibility rises at the go cue in all 106 sessions, not with the go cue shifted 1 s); the authors' export and the NWB file agree on trials kept (276) and unit quality labels for the session-probe compared.
""", tags=["summary"])''',1)
open(p,'w').write(s)
PYEOF
cd $TMPDIR && . dev/bin/activate && python nb/build.py && grep -c "Result: \.\.\." entries/wang-2025/reproduce_wang_2025.ipynb; date -u
```

```
1
Sun Dec 13 08:52:07 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -n "Result: \.\.\." -B3 entries/wang-2025/reproduce_wang_2025.ipynb | head
```

```
311-    ]
312-   },
313-   "source": [
314:    "**Result: ...**"
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'PYEOF'
p='nb/build.py'; s=open(p).read()
old='''md(r"""
**Result: ...**
""", tags=["conclusion"])

md(r"""
## Data check: the authors' own export'''
assert old in s
new='''md(r"""
**Result: reproduced.** All 16 areas of `area2anno.json` have at least one of their names among the dataset's annotations (162 of the 623 names occur), and all 106 session names match one dataset file each (100%), from 21 mice, with as many files as named sessions on each of the 101 days. The matched sessions do not agree exactly on trials: the deposit's Fig. 6 and 7 trial groups are 0 to 57 trials (median 27) smaller than the correct trials kept here by the paper's stated exclusions, and equal in 1 session of 106. The paper does not say what removed them.
""", tags=["conclusion"])

md(r"""
## Data check: the authors' own export'''
s=s.replace(old,new,1); open(p,'w').write(s)
PYEOF
cd $TMPDIR && . dev/bin/activate && python nb/build.py && grep -c "Result: \.\.\." entries/wang-2025/reproduce_wang_2025.ipynb; grep -c "Result: reproduced.\*\* All 16" entries/wang-2025/reproduce_wang_2025.ipynb
```

```
0
1
Shell cwd was reset to
```

**Agent**

Testing the new export cell quickly on the cached survey.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && export PYTHONPATH=entries/wang-2025 MPLBACKEND=Agg && python - <<'EOF' 2>&1 | grep -v Warn | tail -15
import nbformat, pickle, sys
nb=nbformat.read('entries/wang-2025/reproduce_wang_2025.ipynb',4)
g={'sys':sys,'pickle':pickle}
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    src=c.source
    if 'too-large-video' in c.metadata.get('tags',[]): continue
    if 'list(ex.map(mv.session_meta' in src: src=src.replace('metas = list(ex.map(mv.session_meta, assets))','metas = pickle.load(open("metas.pkl","rb"))')
    if 'claim:data-scale' in c.metadata.get('tags',[]): break
    out=exec(src,g)
EOF
```

```
Cerebellum     87                16             1820
                           Hippocampal formation    101                11             1944
                        Pedunculopontine nucleus      1                 1              121
areas with at least one name found: 16 of 16; distinct names matched 162 of 623
sessions matched 106 of 106 (100.0%), distinct files 106
days where the dataset has as many files as named sessions: 101 of 101 -> True
mice of matched sessions 21 ['SC026', 'SC027', 'SC030', 'SC031', 'SC032', 'SC033', 'SC035', 'SC038', 'SC043', 'SC045', 'SC048', 'SC049', 'SC050', 'SC052', 'SC053', 'SC060', 'SC061', 'SC064', 'SC065', 'SC066', 'SC067']
correct trials here minus deposit trials: min 0, median 27, max 57; equal in 1, within 10 in 12 of 106
NWB probe 19122505854 1-384 target right Striatum | units: NWB 398 export 398
unit_quality good/multi: NWB Counter({np.str_('good'): 253, np.str_('multi'): 145}) | export Counter({'good': 253, 'multi': 145})
classification in NWB Counter({np.str_('unlabelled'): 279, np.str_('good'): 119})
units with a CCF annotation: NWB anno_name 119 of 398 | export histology 398 of 398
export annotations [('Caudoputamen', 334), ('Primary somatosensory area, upper limb, layer 6a', 53), ('Cortical subplate', 4), ('corpus callosum, body', 4)]
trials: export 545 NWB 545 | correct trials kept, export 276 NWB 276 | deposit (cal4cat samp) 244
over all files: units with anno_name 71305 of 272227
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -n "^findings:" -A40 attempts/arbabi-2023-01.yaml | head -60; python3 -c "
import json; s=json.load(open('schemas/attempt.schema.json')); 
d=s.get('\$defs',s.get('definitions',{}));print(list(d.keys()))
f=d.get('finding'); print(json.dumps(f,indent=0)[:2500])
o=d.get('outcome'); print(json.dumps(o,indent=0)[:2500])"
```

```
364:findings:
365-- kind: other
366-  about: paper
367-  statement: The paper says its human traces came from DANDI:000209 (STAR Methods, Electrophysiology
368-    analyses), but that dandiset, the Allen upload of December 2021, holds none of the paper's 278
369-    human cells. All of them are in DANDI:000023 (Patch-seq recordings from human cortex, June 2020,
370-    the Berg et al. release), which the paper does not cite.
371-  notebook: reproduce_arbabi_2023_human.ipynb
372-  output: finding-human-cells-not-in-000209
373-- kind: code_mismatch
374-  about: paper
375-  statement: For the human variance partition (Figure 2F, top) the Methods exclude t-types with fewer
376-    than 20 cells, which removes CARM1P1 (19 cells), but 2-variable-analysis.Rmd applies no such
377-    filter to the human cells. The model also silently drops the cells whose IPFX feature extraction
378-    failed, since the paper's feature table has no seal resistance or recording time for them. The
379-    published values (20.3, 9.25, 2.40, 2.16, 1.66%) are reproduced exactly only on this code's cell
380-    set of 244 cells; on the Methods' set they are 18.0, 8.4, 2.2, 1.4 and 1.0%.
381-- kind: code_mismatch
382-  about: paper
383-  statement: The Methods compute each term's R2 against a reduced model in which the term is
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json; s=json.load(open('schemas/attempt.schema.json')); print(list(s.keys())); print(json.dumps(s,indent=0)[:200])
" ; grep -n '"severity"\|"found"\|"versions"\|"fixed_in"\|"seed_sensitive"\|"assumed"\|"measured"\|"blocked_by"' schemas/attempt.schema.json | head -20; grep -n "blocked_by" -A3 attempts/allen-2026-01.yaml | head -20; grep -n "severity" -B8 attempts/allen-2026-01.yaml | head -40
```

```
['$schema', 'title', 'description', 'type', 'additionalProperties', 'required', 'properties', 'allOf']
{
"$schema": "https://json-schema.org/draft/2020-12/schema",
"title": "One attempt at reproducing the claims of a target",
"description": "Draft. To be revised after the pilot. An attempt is recorded 
261:          "blocked_by": {
286:          "measured": {
309:          "assumed": {
313:          "seed_sensitive": {
334:              "blocked_by": {
365:                "blocked_by",
373:                "assumed": {
378:                "assumed"
486:                "severity": {
538:          "found": {
551:          "severity": {
568:          "versions": {
578:          "fixed_in": {
789:              "severity"
797:              "severity": {
[... 59 more lines not kept]
```

**Agent**

Before the final run I'm adding a cell that looks for the data findings in the newest version too, as the protocol asks.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'PYEOF'
p='nb/build.py'; s=open(p).read()
old='''md(r"""
## Summary
'''
new='''code(r"""
# the same problems in the newest version (0.231012.2129): units labels and trial column descriptions of two sessions
for ident in ("SC017_20190216_162508", "SC065_20210506_174036"):
    m = [m for m in metas if m["identifier"].startswith(ident)][0]
    a = newest_keys[key(m["path"])]
    f = mv.open_nwb(a); u = f["units"]
    cls_n = collections.Counter(x.decode() for x in u["classification"][:])
    ann_n = sum(x != b"" for x in u["anno_name"][:])
    desc = {c: f["intervals/trials"][c].attrs.get("description") for c in ("outcome", "free_water", "auto_water")}
    print(f"newest version, {a['path']}: classification {dict(cls_n)}, units with anno_name {ann_n} of {u['id'].shape[0]}, trial column descriptions {desc}")
    f.close()
""", tags=["finding-newest-version"])

md(r"""
## Summary
'''
s=s.replace(old,new,1); open(p,'w').write(s)
PYEOF
cd $TMPDIR && . dev/bin/activate && python nb/build.py && export PYTHONPATH=entries/wang-2025 && python - <<'EOF'
import map_video as mv, pickle, collections, re
M=pickle.load(open('metas.pkl','rb')); newest={re.sub(r"_behavior.*","",a['path']):a for a in mv.list_assets(mv.VIDEO_VERSION)}
for ident in ("SC017_20190216_162508", "SC065_20210506_174036"):
    m=[m for m in M if m["identifier"].startswith(ident)][0]; a=newest[re.sub(r"_behavior.*","",m['path'])]
    f=mv.open_nwb(a); u=f['units']; print(a['path'], collections.Counter(u['classification'][:]), sum(x!=b'' for x in u['anno_name'][:]), u['id'].shape, {c: f["intervals/trials"][c].attrs.get("description") for c in ("outcome","free_water")})
EOF
```

```
<persisted-output>
Output too large (36.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4184e1be-d0c3-411e-9a5c-ee13b6ba71db/tool-results/b3ty2wfgd.txt

Preview (first 2KB):
sub-440958/sub-440958_ses-20190216T162508_behavior+ecephys+ogen.nwb Counter({np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float64(nan): 1, np.float6
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/cls_n = collections.Counter(x.decode() for x in u\["classification"\]\[:\])/cls_n = collections.Counter(mv._s(x) for x in u["classification"][:])/; s/ann_n = sum(x != b"" for x in u\["anno_name"\]\[:\])/ann_n = sum(mv._s(x) != "" for x in u["anno_name"][:])/' nb/build.py && grep -n "cls_n =\|ann_n =" nb/build.py && . dev/bin/activate && python nb/build.py && export PYTHONPATH=entries/wang-2025 && python - <<'EOF'
import map_video as mv, pickle, collections, re
M=pickle.load(open('metas.pkl','rb')); newest={re.sub(r"_behavior.*","",a['path']):a for a in mv.list_assets(mv.VIDEO_VERSION)}
for ident in ("SC017_20190216_162508", "SC065_20210506_174036"):
    m=[m for m in M if m["identifier"].startswith(ident)][0]; a=newest[re.sub(r"_behavior.*","",m['path'])]
    f=mv.open_nwb(a); u=f['units']; print(a['path'], u['classification'].dtype, collections.Counter(mv._s(x) for x in u['classification'][:]), sum(mv._s(x)!='' for x in u['anno_name'][:]), u['id'].shape)
f=mv.open_nwb([a for a in mv.list_assets() if 'ses-20190216T162508' in a['path']][0]); print('cited dtype', f['units/classification'].dtype, f['units/classification'][:3])
EOF
```

```
420:    cls_n = collections.Counter(mv._s(x) for x in u["classification"][:])
421:    ann_n = sum(mv._s(x) != "" for x in u["anno_name"][:])
sub-440958/sub-440958_ses-20190216T162508_behavior+ecephys+ogen.nwb float64 Counter({'nan': 1852}) 1852 (1852,)
sub-484674/sub-484674_ses-20210506T174036_behavior+ecephys+ogen.nwb object Counter({'unlabelled': 1330, 'good': 638}) 638 (1968,)
cited dtype float64 [nan nan nan]
Shell cwd was reset to
```

**Agent**

The SC017_20190216 file stores `classification` as a float64 column of NaN where the others hold strings. Fixing the wording, then running the final notebook.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='nb/build.py'; s=open(p).read()
s=s.replace('''`classification` holds the string "nan" for some units that do carry an annotation; the cell counts them by session.''','''In one file `classification` is a float64 column of NaN (read here as "nan"), where every other file holds the strings "good" and "unlabelled"; the cell counts the sessions and units it affects. It also prints the descriptions of the trial columns.''')
s=s.replace('''- One session (SC017_20190216_162508_s4) has the string "nan" as `classification` for all its 1,852 units, which nonetheless carry annotations (cell `finding-classification-nan`).''','''- In one session (SC017_20190216_162508_s4) `classification` is a float64 column of NaN for all 1,852 units, where every other file holds the strings "good" and "unlabelled"; all 1,852 units carry an annotation (cell `finding-classification-nan`). The newest version has the same (cell `finding-newest-version`).''')
s=s.replace('''- The trial table columns (`outcome`, `early_lick`, `free_water`, `auto_water`, `trial_instruction`) have empty descriptions; `free_water` and `auto_water` are two undescribed water flags.''','''- The trial table columns (`outcome`, `early_lick`, `free_water`, `auto_water`, `trial_instruction`) have empty descriptions; `free_water` and `auto_water` are two undescribed water flags. The newest version has the same, and the same `anno_name` coverage (cell `finding-newest-version`).''')
open(p,'w').write(s)
EOF
. dev/bin/activate && python nb/build.py && cd  && python tools/entry.py check entries/wang-2025 2>&1 | tail -3 && date -u && python tools/entry.py run entries/wang-2025 2>&1 | tail -3; date -u
```

```
File "tools/entry.py", line 59, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
Sun Dec 13 08:53:53 UTC 2026
  File "tools/entry.py", line 59, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
Sun Dec 13 08:53:53 UTC 2026
```

**Agent**

The dev venv shadowed the system Python. Re-running with the system interpreter.

**Agent calls Bash**

```bash
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python tools/entry.py check entries/wang-2025 2>&1 | tail -3 && date -u && /opt/hostedtoolcache/Python/3.13.18/x64/bin/python tools/entry.py run entries/wang-2025 2>&1 | tail -3; date -u
```

```
0 error(s)
Sun Dec 13 08:54:03 UTC 2026
Installed kernelspec registry-wang-2025 in executed/wang-2025/.venv/share/jupyter/kernels/registry-wang-2025
pass  reproduce_wang_2025.ipynb  (2050 s)
Sun Dec 13 09:28:19 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import nbformat
nb=nbformat.read('executed/wang-2025/reproduce_wang_2025.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags')
    if not any(t.startswith(('claim','finding','too','clock')) for t in tags or []) and i>20: pass
    if tags and any(t in ('too-large-video','finding-annotation-classified-only','clock-check','finding-classification-nan','finding-newest-version') or t=='claim:fig6e-marker-clustering' for t in tags) or 'decoded in' in str(c.outputs) or 'run time' in c.source:
        print(f'--- cell {i} {tags}')
        for o in c.outputs:
            if 'text' in o: print(o['text'][-3500:])
            elif o.get('output_type')=='error': print(o['ename'], o['evalue'])
EOF
```

```
--- cell 9 ['too-large-video']
368 ImageSeries (one per trial), 680502 frames of (400, 384, 3) uint8, chunks (1, 400, 384, 3), gzip
read time 20.8 ms per frame -> 3.9 h to stream this session once
for the paper's 34 sessions with video: about 134 h at this rate, before any training

--- cell 15 ['finding-annotation-classified-only']
NWB probe 19122505854 1-384 target right Striatum | units: NWB 398 export 398
unit_quality good/multi: NWB Counter({np.str_('good'): 253, np.str_('multi'): 145}) | export Counter({'good': 253, 'multi': 145})
classification in NWB Counter({np.str_('unlabelled'): 279, np.str_('good'): 119})
units with a CCF annotation: NWB anno_name 119 of 398 | export histology 398 of 398
export annotations [('Caudoputamen', 334), ('Primary somatosensory area, upper limb, layer 6a', 53), ('Cortical subplate', 4), ('corpus callosum, body', 4)]
trials: export 545 NWB 545 | correct trials kept, export 276 NWB 276 | deposit (cal4cat samp) 244
over all files: units with anno_name 71305 of 272227

--- cell 20 []
106 sessions decoded in 24.5 min; peak memory of this process 0.89 GB

--- cell 21 ['clock-check']
frame interval (ms): min 3.400, max 3.400
tongue likelihood rise at the go cue: median 0.489 (min 0.047); with go cues shifted 1 s earlier: median -0.001 (max 0.033)
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025 && python3 - <<'EOF'
s=open('map_video.py').read()
old='''    m["trials"] = {c: [(_s(x) if t[c].dtype == object else x.item()) for x in t[c][:]] for c in cols}'''
assert old in s
s=s.replace(old, old+'''
    m["trial_desc"] = {c: _s(t[c].attrs.get("description", "")) for c in cols}''')
open('map_video.py','w').write(s)
EOF
cd $TMPDIR && python3 - <<'EOF'
p='nb/build.py'; s=open(p).read()
old='''print("descriptions of trial columns:", {c: "" for c in ("outcome", "early_lick", "free_water", "auto_water", "trial_instruction")}, "(empty in every file read; shown for the first file below)")
f = mv.open_nwb(assets[0]); print({c: f["intervals/trials"][c].attrs.get("description") for c in ("outcome", "early_lick", "free_water", "auto_water", "trial_instruction")}); f.close()'''
assert old in s
new='''for c in ("outcome", "early_lick", "free_water", "auto_water", "trial_instruction", "photostim_onset"):
    print(f"description of trials column {c!r} across the {len(metas)} files:", dict(collections.Counter(m["trial_desc"][c] for m in metas)))'''
s=s.replace(old,new); open(p,'w').write(s)
EOF
. dev/bin/activate && python nb/build.py && deactivate; cd  && /opt/hostedtoolcache/Python/3.13.18/x64/bin/python tools/entry.py check entries/wang-2025 2>&1 | tail -2; date -u; /opt/hostedtoolcache/Python/3.13.18/x64/bin/python tools/entry.py run entries/wang-2025 2>&1 | tail -2; date -u
```

```
0 error(s)
Sun Dec 13 09:28:42 UTC 2026
Installed kernelspec registry-wang-2025 in executed/wang-2025/.venv/share/jupyter/kernels/registry-wang-2025
pass  reproduce_wang_2025.ipynb  (2006 s)
Sun Dec 13 10:02:14 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import nbformat
nb=nbformat.read('executed/wang-2025/reproduce_wang_2025.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags') or []
    if any(t in ('finding-classification-nan','too-large-video','claim:data-scale','sanity') for t in tags) or 'run time' in c.source:
        print(f'--- cell {i} {tags}')
        for o in c.outputs:
            if 'text' in o: print(o['text'][-2500:])
            elif o.get('output_type')=='error': print(o['ename'], o['evalue'])
    for o in c.outputs:
        if o.get('output_type')=='error': print('ERROR', i, o['ename'])
EOF
```

```
--- cell 4 ['sanity']
files 174 | total size 53.6 GB
subjects (subject_id) 28 | mice (subject description) 28
sessions per mouse {'SC011': 8, 'SC013': 5, 'SC015': 4, 'SC016': 4, 'SC017': 5, 'SC022': 5, 'SC023': 6, 'SC026': 4, 'SC027': 6, 'SC030': 4, 'SC031': 3, 'SC032': 4, 'SC033': 4, 'SC035': 4, 'SC038': 10, 'SC043': 6, 'SC045': 7, 'SC048': 9, 'SC049': 7, 'SC050': 7, 'SC052': 9, 'SC053': 10, 'SC060': 6, 'SC061': 6, 'SC064': 9, 'SC065': 9, 'SC066': 7, 'SC067': 6}
trials 94990 by outcome {'ignore': 14095, 'hit': 65254, 'miss': 15641} | flagged: {'early lick': 10805, 'photoinhibition': 18588, 'free_water': 2450, 'auto_water': 1339}
task values Counter({'audio delay': 94990})
instruction values Counter({'right': 48913, 'left': 46077})
correct trials kept per session: min 36, median 255, max 502
units 272227 | classification {'unlabelled': 200922, 'good': 69453, 'nan': 1852} | unit_quality {'multi': 117279, 'good': 154948}
annotation present, by classification {('unlabelled', False): 200922, ('good', True): 69453, ('nan', True): 1852}
avg_firing_rate (Hz): min 0.000174, median 2.29, max 217, NaN 0

electrode CCF x, y, z (um): ranges [(1320, 9960), (340, 7480), (1940, 12840)]
probe targets [('left ALM', 108), ('right ALM', 103), ('left Midbrain', 68), ('right Midbrain', 68), ('right Striatum', 57), ('left Striatum', 54), ('left Thalamus', 45), ('right Thalamus', 36), ('right Medulla', 24), ('left Medulla', 23), ('left ECT', 18), ('right ECT', 14), ('left BLA', 9), ('right BLA', 8)]
tracking series sets Counter({('Camera0_side_JawTracking', 'Camera0_side_NoseTracking', 'Camera0_side_TongueTracking'): 147, ('Camera0_side_JawTracking', 'Camera0_side_NoseTracking', 'Camera0_side_TongueTracking', 'Camera0_side_WhiskerTracking_whisker'): 20, ('Camera0_side_JawTracking', 'Camera0_side_LickPortTracking', 'Camera0_side_NoseTracking', 'Camera0_side_TongueTracking'): 4, ('Camera0_side_JawTracking', 'Camera0_side_NoseTracking', 'Camera0_side_TongueTracking', 'Camera3_side_JawTrackin
[... 38 more lines not kept]
```

**Agent**

The rerun passed (33 min, no errors) with the same results. Writing the README and the attempt record now.

**Agent calls Write**

```json
{
 "file_path": "entries/wang-2025/README.md",
 "content": "# Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025) from dandiset 000363\n\nTests the findings of [Wang et al. (2025)](https://doi.org/10.1038/s41593-025-02114-x) that can be\ntested on [DANDI:000363](https://dandiarchive.org/dandiset/000363/0.230822.0128), the Mesoscale\nActivity Map Dataset, at the version the paper cites (0.230822.0128). That version holds the\nNeuropixels units, the trials and the DeepLabCut jaw, nose and tongue tracking of 174 sessions from\n28 mice, but no video. The paper's main analyses predict activity and choice from an autoencoder\nembedding of the raw video, or from networks trained end to end on it. The newest version\n(0.231012.2129) has video for only 34 of the paper's 106 sessions, so those analyses are blocked.\n\n| Claim | Outcome |\n|---|---|\n| The authors' processed-data deposit links to the dataset (areas and sessions) | Reproduced |\n| More than 50,000 neurons in more than a dozen structures | Reproduced (rests on an assumption about the unit label) |\n| Choice decoding from the jaw and nose markers clusters by mouse (Fig. 6e) | Partially reproduced |\n| The 27 claims on the video embedding or end-to-end networks (Figs. 2 to 7, Extended Data, Supplementary) | Blocked: data missing |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nLabels come from the authors' Zenodo deposit (doi:10.5281/zenodo.16740783): the paper's grouping of\nCCF names into areas, the names of its 106 sessions, and the Allen hierarchy table. Every\nmeasurement comes from the dataset.\n\nChecks made on the data (in the notebook): the counts of subjects, sessions, trials, units and tracking\nseries; the CCF coordinates; the 3.4 ms frame interval of the tracking; that the tracking shares the\ntrial clock (tongue visibility rises at the go cue in all 106 sessions, and not with the go cue\nshifted 1 s); and, on the one session and probe the authors exported, that the export and the NWB\nfile agree on the trials kept and on the unit quality labels. What the checks found about the\ndataset: no video in the cited version, and none for 72 of the paper's sessions in any version; CCF\nannotations only for the units whose `classification` is \"good\" (71,305 of 272,227), where the\nauthors' export annotates every unit; one session whose `classification` is a column of NaN; and\ntrial columns without descriptions.\n\nThe attempt record, with the reasons and the differences from the paper's method, is\n[`attempts/wang-2025-02.yaml`](../../attempts/wang-2025-02.yaml).\n\n- `reproduce_wang_2025.ipynb`: the analysis. It takes about 35 minutes, 25 of them decoding choice\n  from the markers in 106 sessions on four processes.\n- `map_video.py`: streaming the files, the session metadata, the paper's trial exclusions, the\n  marker windows around the go cue, the L2 logistic decoder with nested selection of the penalty,\n  and the Calinski-Harabasz test. Other notebooks on this dandiset can import it.\n"
}
```

```
File created successfully at: entries/wang-2025/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
sed -i 's/runtime_minutes: 30/runtime_minutes: 35/' entries/wang-2025/entry.yaml; python3 -c "
import json; s=json.load(open('schemas/attempt.schema.json'))
p=s['properties']; print(list(p.keys()))
print(json.dumps(p['outcomes']['items'].get('properties',{}).keys().__repr__()))
print(json.dumps(p['findings']['items'],indent=0)[:3000])
"
```

```
['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
"dict_keys(['claim', 'outcome', 'blocked_by', 'notes', 'notebook', 'output', 'measured', 'deviations', 'assumed', 'seed_sensitive', 'proposed'])"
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
[... 55 more lines not kept]
```

**Agent**

Writing the attempt record.

**Agent calls Bash**

```bash
cat > $TMPDIR/mkrec.py <<'PYEOF'
import yaml, textwrap
VID = ("The pinned version 0.230822.0128 holds no video, and the newest version 0.231012.2129 holds video for 34 of the "
       "paper's 106 sessions; the other 72, from 13 mice, have video in no version (cell finding-video-missing). The "
       "authors' go-cue aligned embeddings are linked from their code's README in a Google Drive folder, which is not "
       "pinned, so it cannot be used. The pinned Zenodo deposit holds session_latents.pkl, which, inspected while "
       "preparing (not in the notebook), holds 16 maps of 120 by 112 per session, the decoders' weights, not per-trial "
       "embeddings. For the 34 sessions with video, streaming the frames of one session took 12.0 h in the executed run "
       "(63.5 ms per frame, 680,502 frames; 20.8 ms per frame in an earlier run), about 408 h for the 34 sessions, before "
       "an autoencoder is trained (cell too-large-video), so the subset with video is also too large to test here.")
def blocked(claim, why, dep=None):
    n = why + " " + VID
    if dep: n = f"Depends on {dep}, which is blocked for the same reason. " + n
    return {"claim": claim, "outcome": "blocked", "blocked_by": "data_missing", "notes": n}
E = "Needs the session-specific autoencoder embedding of the side-view video (Methods, Convolutional autoencoder)."
outcomes = [
 {"claim": "link-authors-deposit", "outcome": "reproduced", "notebook": "reproduce_wang_2025.ipynb", "output": "claim:link-authors-deposit",
  "measured": [16, 106],
  "notes": ("All 16 areas of area2anno.json have at least one name among the dataset's anno_name values after removing "
            "commas (162 of the 623 names occur; from 1 of 1 for the single-structure areas to 40 of 74 for thalamus). All "
            "106 session names of cal4cat-delay.pickle match exactly one dataset file (100%), the _s<n> suffix matching the "
            "identifier's, with as many files as named sessions on each of the 101 days; they come from 21 mice (SC026 to "
            "SC067). The matched sessions do not agree exactly on trials. The deposit's trial groups (samp) are 0 to 57 "
            "(median 27) trials smaller than the correct trials the paper's stated exclusions keep here, equal in 1 of 106. "
            "On the one session and probe the deposit exports (SC065_20210506_s7), the export and the NWB file agree on 545 "
            "trials and on 276 kept, while the deposit uses 244."),
  "deviations": ["The comparison of trial counts is an addition to the criterion; it does not decide the outcome."]},
 {"claim": "data-scale", "outcome": "reproduced", "assumed": True, "notebook": "reproduce_wang_2025.ipynb", "output": "claim:data-scale",
  "measured": [90324, 16],
  "notes": ("Over the paper's 106 sessions, 90,324 units have unit_quality good (52,649 above 2 Hz) and the annotated "
            "units fall in 16 groups of the paper's area grouping with ALM (13 Allen major divisions with ALM apart from "
            "isocortex). The readings differ. With classification good, the only units with an annotation in the files, the "
            "106 sessions hold 42,259 units (28,606 above 2 Hz), below 50,000; all 174 sessions hold 69,453 (46,658) with "
            "classification good and 154,948 (88,647) with unit_quality good; the 71 sessions with video in the newest "
            "version hold 58,341 (34,049) and 25,631 (17,931). Every reading gives more than 12 structures (16 groups). The "
            "video itself is not in the pinned version; the 106 sessions are those of the paper's deposit, and every "
            "session has the side-camera tracking made from its video."),
  "deviations": [
   ("Assumption. The paper does not say which units its 50,000 counts or which label its quality control left "
    "(Methods, Neural recordings, which refers to the MAP white paper). The units counted are those with unit_quality "
    "good, the good/multi label the authors' own export of SC065_20210506 carries (253 good of 398 units on the probe, "
    "the same as the NWB unit_quality; cell finding-annotation-classified-only), over the paper's 106 sessions. Under "
    "classification good over the same sessions the count is 42,259 and the claim would not hold."),
   ("Structures are counted only among units that carry an anno_name, as the other units have no annotation in the "
    "files."),
   ("Sessions with video are read as the paper's 106 sessions; the claims file does not name which sessions are meant, "
    "and all three readings are shown.")]},
 {"claim": "fig6e-marker-clustering", "outcome": "partially_reproduced", "seed_sensitive": False,
  "notebook": "reproduce_wang_2025.ipynb", "output": "claim:fig6e-marker-clustering",
  "measured": [9.94, 1.04],
  "notes": ("Under the claim's seed, decoder reading (a) (five-frame window, x and y) and the AUC of the pooled "
            "out-of-fold predictions, 38 of the 106 sessions have jaw or nose AUC of at least 0.65, and 33 of them from 10 "
            "mice with two or more such sessions are kept. The Calinski-Harabasz score of the mouse labels is 9.94, against a "
            "null of 1.04 +/- 0.41 s.d. (no shuffle of 1,000 reached it, p < 0.001). In 4 mice the nose AUC exceeds the jaw "
            "AUC in most sessions and in 6 the reverse, so both kinds occur. The score is outside 12.57 +/- 1.257 under every "
            "reading and seed, from 6.34 to 10.84 (reading (a) pooled 8.04 to 10.08 over the five seeds; (a) per-fold 6.57 "
            "to 8.86; (b) pooled 8.21 to 10.84; (b) per-fold 6.34 to 8.19); p < 0.001 and both kinds of mice hold under all "
            "20. Without the 0.65 selection, over all 106 sessions of 21 mice, CH is 5.24 against 1.01 +/- 0.27 (p < 0.001). "
            "Mean delay-epoch AUC over the 106 sessions is 0.608 for the jaw and 0.583 for the nose. The criterion has no "
            "partial clause; the outcome is partially reproduced because the clustering and the two kinds of mice are present "
            "and the score is lower than reported. The paper's 12.57 rests on the authors' trial selection, which keeps 0 to 57 "
            "fewer trials per session than here (link-authors-deposit)."),
  "deviations": [
   ("The claim depends on fig6a-choice-from-video, which is blocked, but only for the decoder's readings, which the "
    "claims file states; the marker decoding needs no result of fig6a and is run here."),
   ("The AUC is computed at ten bins 100 ms apart over the trimmed delay epoch (-1.05 to -0.15 s from the go cue), not at "
    "every 3.4 ms bin, to fit the run time."),
   ("The paper does not say which marker coordinates enter the single-marker decoder; x and y of the marker are used "
    "(the Methods' 15 features for three markers at five frames would mean one value per marker, which the paper does not "
    "name). Whether the session AUC pools the out-of-fold predictions or averages the fold AUCs is also open; both are "
    "shown and give the same outcome."),
   ("Correct trials after the paper's stated exclusions (Methods, Trial selection and cross-validation); the authors' "
    "deposit uses 0 to 57 fewer trials per session, for reasons the paper does not give."),
   ("Features are standardized within each training fold, and the penalty is chosen from C in 0.01 to 100 by inner "
    "fivefold cross-validation on ROC AUC, the grid of the paper's code (functions_for_r2.calculate_auc), as the "
    "decoder itself is not described (claims file, fig6a-choice-from-video reading (a)).")]},
]
for c, why in [
 ("fig2b-medulla-vs-midbrain", E + " Its neuron filter also needs the end-to-end network's explained variance."),
 ("fig2b-area-ordering", E),
 ("edfig3-epochs", E),
 ("fig2e-method-improvement", E + " It also needs the end-to-end networks, trained on the raw video."),
 ("fig2-ordering-across-methods", E + " It also needs the end-to-end networks. The marker-based ordering alone could be computed from the tracking, but the claim compares three methods."),
 ("edfig1-reliable-unpredicted", E + " The selection uses embedding-based explained variance below 0.1."),
 ("fig3f-thalamic-nuclei", E + " The nucleus counts depend on the embedding explained-variance filter (above 0.01), so even the counts cannot be tested."),
]:
    outcomes.append(blocked(c, why, dep={"fig2b-area-ordering": "fig2b-medulla-vs-midbrain", "edfig3-epochs": "fig2b-area-ordering", "fig2-ordering-across-methods": "fig2b-area-ordering"}.get(c)))
for c, dep in [("fig3-thalamus-nonuniform", "fig3f-thalamic-nuclei"), ("fig3e-nearest-neighbor", "fig3f-thalamic-nuclei"),
               ("thalamus-ev-not-rate", "fig3f-thalamic-nuclei"), ("supfig2-noise-injection", "fig3e-nearest-neighbor")]:
    outcomes.append(blocked(c, E, dep))
outcomes.append(blocked("fig4b-medulla-leads", E + " The time-offset analysis predicts activity from the embedding at shifts of -102 to +102 ms."))
for c, dep in [("edfig6-offset-ev-correlation", "fig4b-medulla-leads"), ("fig5a-somatosensory-vs-alm", "fig4b-medulla-leads"),
               ("fig5b-po-vs-vm", "fig5a-somatosensory-vs-alm"), ("fig5c-pretectal-vs-scm", "fig5a-somatosensory-vs-alm"),
               ("fig5-significant-offsets", "fig5a-somatosensory-vs-alm"), ("fig4e-alm-depth", "fig5a-somatosensory-vs-alm")]:
    outcomes.append(blocked(c, E, dep))
outcomes.append(blocked("fig6a-choice-from-video", "Needs choice decoding from the 16-dimensional embedding of the video."))
for c, dep, extra in [("fig6d-mouse-clustering", "fig6a-choice-from-video", ""),
                      ("fig6-marker-vs-embedding-decoding", "fig6a-choice-from-video", " The marker half could be computed from the tracking, but the claim compares it with the embedding."),
                      ("edfig7-performance-correlation", "fig6a-choice-from-video", ""),
                      ("fig7b-jaw-differs", "fig6a-choice-from-video", " The trial groups come from the single-trial video prediction."),
                      ("fig7d-alm-midbrain-vs-medulla", "fig7b-jaw-differs", ""),
                      ("fig7c-modulation-nonuniform", "fig7d-alm-midbrain-vs-medulla", ""),
                      ("edfig10-subtraction-consistent", "fig7d-alm-midbrain-vs-medulla", " It also subtracts the embedding-predicted activity.")]:
    outcomes.append(blocked(c, "Needs the embedding-based single-trial choice prediction." + extra, dep))
outcomes.append(blocked("supp-session-independent-autoencoder", "Needs the raw video of 40 training and 60 held-out sessions to train a shared encoder.", "fig2e-method-improvement"))

findings = [
 {"kind": "data_missing", "about": "data", "severity": "major",
  "statement": ("The version the paper cites as holding its data (0.230822.0128) has no video, and the newest version "
                "(0.231012.2129), which adds the side-view video as one ImageSeries per trial, has it for 71 of the 174 "
                "sessions and for only 34 of the 106 sessions the paper's deposit names. The other 72 sessions, from 13 mice "
                "(SC043 to SC067), have video in no version, so the paper's embedding and end-to-end analyses (Figs. 2 to 7) "
                "cannot be repeated from the archive for most of its sessions. The DeepLabCut jaw, nose and tongue tracking "
                "is in every session."),
  "notebook": "reproduce_wang_2025.ipynb", "output": "finding-video-missing", "versions": ["0.230822.0128", "0.231012.2129"]},
 {"kind": "metadata_insufficient", "about": "data", "severity": "minor",
  "statement": ("anno_name, the units' CCF annotation, is filled only for units whose classification is good (71,305 of "
                "272,227 units; the 200,922 unlabelled units have an empty string). The authors' own export of one probe "
                "(SC065_20210506_s7, right striatum) annotates all 398 of its units, where the NWB file annotates 119, and "
                "labels them good or multi exactly as the NWB unit_quality does (253 good). A user can place the other "
                "units only through the electrodes' CCF coordinates and an atlas, and the files do not say that "
                "classification and unit_quality are different labels."),
  "notebook": "reproduce_wang_2025.ipynb", "output": "finding-annotation-classified-only", "versions": ["0.230822.0128", "0.231012.2129"]},
 {"kind": "metadata_error", "about": "data", "severity": "minor",
  "statement": ("In session SC017_20190216_162508_s4 (sub-440958) the units' classification column is float64 NaN for "
                "all 1,852 units, where every other file holds the strings good and unlabelled; all 1,852 units carry an "
                "annotation, which elsewhere only good units do."),
  "notebook": "reproduce_wang_2025.ipynb", "output": "finding-classification-nan", "versions": ["0.230822.0128", "0.231012.2129"]},
 {"kind": "metadata_insufficient", "about": "data", "severity": "minor",
  "statement": ("The trial table's outcome, early_lick, free_water, auto_water and trial_instruction columns have empty "
                "descriptions in all 174 files. free_water and auto_water are two water flags whose difference is not "
                "said; both are taken here as the paper's free-water trials."),
  "notebook": "reproduce_wang_2025.ipynb", "output": "finding-classification-nan", "versions": ["0.230822.0128", "0.231012.2129"]},
 {"kind": "selection_undocumented", "about": "paper",
  "statement": ("The trial groups of the paper's Figs. 6 and 7 (cal4cat-delay.pickle in the authors' deposit) hold 0 to 57 "
                "(median 27) fewer trials per session than the correct trials left by the exclusions the Methods state "
                "(photoinhibition, free water, early licks, no response). On the session the deposit also exports, the "
                "export and the NWB file both give 276 such trials, and the deposit uses 244. Question for the authors: "
                "which further trials were removed, and why?")},
 {"kind": "methods_unavailable", "about": "paper",
  "statement": ("The choice decoder of Fig. 6 is not described and its code is not public. For the single-marker decoding of "
                "Fig. 6e, questions for the authors: which marker coordinates were used (x and y, or one value per marker, "
                "as the 15 features for three markers in the activity prediction suggest), over which frames, which "
                "classifier and penalty, whether the session AUC pools the out-of-fold predictions or averages the fold "
                "AUCs, and at which time bins the delay-epoch AUC was averaged. Every reading run here gives a score below "
                "the paper's (6.34 to 10.84 against 12.57).")},
 {"kind": "methods_unavailable", "about": "paper",
  "statement": ("The paper says it analysed more than 50,000 neurons but not which units it counts. In the dataset the "
                "paper's 106 sessions hold 90,324 units with unit_quality good and 42,259 with classification good. "
                "Question for the authors: which label (and which sessions) the count uses, and how units without a CCF "
                "annotation in the files were assigned to areas.")},
]
rec = {
 "schema_version": 3, "id": "wang-2025-02",
 "datasets": [{"archive": "dandi", "id": "000363", "version": "0.230822.0128", "doi": "10.48324/dandi.000363/0.230822.0128", "relation": "reuses"}],
 "paper": "doi:10.1038/s41593-025-02114-x", "date": "2026-12-13", "entry": "wang-2025",
 "provenance": {"kind": "agent", "accountable": {"name": "CatalystNeuro"},
                "agent": {"harness": "Claude Code", "model": "claude-opus-5-5", "protocol": "pilot-20"},
                "runner": {"platform": "GitHub Actions", "url": "https://github.com/encorescience/encore-registry/actions/runs/49083362959"}},
 "inputs": [
  {"what": ("From the authors' processed-data deposit, read by range requests from MapVideoAnalysisProcessedData.zip: "
            "area2anno.json (the paper's grouping of CCF annotation names into 16 areas), cal4cat-delay.pickle (the 106 "
            "session names of Figs. 6 and 7 and their trial groups, loaded after checking that the pickle references numpy "
            "only), mousebrainontology_heirarchy_cortexMaskExclusions21_sc.xlsx (the Allen hierarchy, for major divisions) "
            "and ephys_for_e2e/map-export_SC065_20210506_174036_s7_p1.mat (the authors' export of one session and probe, "
            "compared with the NWB file). Labels and session names only; no measurement is taken from them."),
   "source": "doi:10.5281/zenodo.16740783"},
  {"what": ("The newest published version of the same dandiset, 0.231012.2129, read only to list which sessions have "
            "video, to time the reading of one session's frames, and to look for the data findings in it."),
   "source": "doi:10.48324/dandi.000363/0.231012.2129"}],
 "outcomes": outcomes, "findings": findings}
class D(yaml.SafeDumper): pass
def str_rep(d, s): return d.represent_scalar("tag:yaml.org,2002:str", s)
D.add_representer(str, str_rep)
out = yaml.dump(rec, Dumper=D, sort_keys=False, width=110, allow_unicode=True)
open("attempts/wang-2025-02.yaml", "w").write(out)
print(len(outcomes))
PYEOF
python3 $TMPDIR/mkrec.py && grep -n ": .*: " attempts/wang-2025-02.yaml | grep -v "^\s*[0-9]*:\s*-\? *[a-z_]*: '" | head; python3 tools/entry.py check entries/wang-2025 2>&1 | tail -8
```

```
30
0 error(s)
```

**Agent**

The check passes, with 30 outcomes. Scanning the generated record for quoting and wording.

**Agent calls Bash**

```bash
grep -c "^  - claim\|^- claim" attempts/wang-2025-02.yaml; grep -n "'" attempts/wang-2025-02.yaml | head -5; grep -n "—\|rather\|\*\*" attempts/wang-2025-02.yaml entries/wang-2025/README.md entries/wang-2025/map_video.py | head; sed -n 1,40p attempts/wang-2025-02.yaml
```

```
30
5:  id: '000363'
10:date: '2026-12-13'
24:- what: 'From the authors'' processed-data deposit, read by range requests from MapVideoAnalysisProcessedData.zip:
25:    area2anno.json (the paper''s grouping of CCF annotation names into 16 areas), cal4cat-delay.pickle (the 106
28:    and ephys_for_e2e/map-export_SC065_20210506_174036_s7_p1.mat (the authors'' export of one session and probe,
entries/wang-2025/map_video.py:353:                    per_bin.append(decode_auc(X[ok], y[ok], seed=s % (2**32)))
schema_version: 3
id: wang-2025-02
datasets:
- archive: dandi
  id: '000363'
  version: 0.230822.0128
  doi: 10.48324/dandi.000363/0.230822.0128
  relation: reuses
paper: doi:10.1038/s41593-025-02114-x
date: '2026-12-13'
entry: wang-2025
provenance:
  kind: agent
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/read by range requests from MapVideoAnalysisProcessedData.zip: "/read by range requests from MapVideoAnalysisProcessedData.zip, "/' $TMPDIR/mkrec.py && python3 $TMPDIR/mkrec.py && grep -c "^- what: '" attempts/wang-2025-02.yaml; cd $TMPDIR && python3 - <<'EOF'
import re
p='nb/build.py'; s=open(p).read()
for lab in ['Paper.','Dataset.','Outside inputs.','How the analysis differs from the paper\'s.','What was found about the dataset.']:
    s=s.replace(f'**{lab}**', lab)
s=s.replace('pinned at version **0.230822.0128**','pinned at version 0.230822.0128')
open(p,'w').write(s)
print(sorted(set(re.findall(r'\*\*[^*]+\*\*', s))))
EOF
. dev/bin/activate && python nb/build.py && deactivate; cd  && /opt/hostedtoolcache/Python/3.13.18/x64/bin/python tools/entry.py all entries/wang-2025 2>&1 | tail -3; date -u
```

```
30
0
['**Result: reproduced, resting on an assumption.**', '**Result: reproduced.**', '**r))\nres6e = pd.DataFrame(rows)\nres6e["within tol"] = (res6e.CH - 12.57).abs() <= 1.257\npd.set_option("display.width", 200)\nprint(res6e.round(3).to_string(index=False))\n""", tags=["claim:fig6e-marker-clustering"])\n\ncode(r"""\nmain = table("a", "p", 0)\nprint("all 106 sessions, decoder (a), pooled AUC, claim seed:")\nprint("  jaw AUC: mean %.3f, range %.3f to %.3f | nose AUC: mean %.3f, range %.3f to %.3f"\n      % (main.jaw.mean(), main.jaw.min(), main.jaw.max(), main.nose.mean(), main.nose.min(), main.nose.max()))\nprint("  sessions with jaw or nose AUC >= 0.65:", ((main.jaw >= 0.65) | (main.nose >= 0.65)).sum(),\n      "| sessions above 0.6 (the legend\'s highlight):", ((main.jaw > 0.6) | (main.nose > 0.6)).sum())\nsel = main[(main.jaw >= 0.65) | (main.nose >= 0.65)]\nsel = sel[sel.mouse.map(sel.mouse.value_counts()) >= 2]\nprint(sel.groupby("mouse").agg(sessions=("jaw", "size"), jaw=("jaw", "mean"), nose=("nose", "mean"),\n                               nose_above_jaw=("nose", lambda x: int((x > sel.loc[x.index, "jaw"]).sum()))).round(3).to_string())\n# all sessions, no selection (a variant): CH over all mice\nallm = main[main.mouse.map(main.mouse.value_counts()) >= 2]\no, nl, p = mv.calinski_null(allm[["nose", "jaw"]].to_numpy(), allm.mouse.to_numpy(), np.random.default_rng(S6E + 1))\nprint(f"variant without the 0.65 selection ({len(allm)} sessions, {allm.mouse.nunique()} mice): CH {o:.2f}, null {nl.mean():.2f} +/- {nl.std():.2f}, p {p:.3f}")\nfig, ax = plt.subplots(figsize=(5, 5))\nfor mo, g in sel.groupby("mouse"): ax.plot(g.nose, g.jaw, "^", label=mo)\nrest = main.drop(sel.index); ax.plot(rest.nose, rest.jaw, "o", mfc="none", c="0.6")\nax.plot([0.4, 1], [0.4, 1], "k:", lw=0.8); ax.set_xlabel("nose AUC (delay)"); ax.set_ylabel("jaw AUC (delay)")\nax.set_xlim(0.4, 1); ax.set_ylim(0.4, 1); ax.legend(fontsize=6, ncol=2)\nprint("points outside the axes:", int(((main[["ja
[... 4 more lines not kept]
```

**Agent**

The run passed (34 min). Confirming the executed numbers the record cites, including the video timing, which varies between runs.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import nbformat
nb=nbformat.read('executed/wang-2025/reproduce_wang_2025.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags') or []
    for o in c.outputs:
        t=o.get('text','')
        if 'too-large-video' in tags or 'CH' in t[:200] or 'run time' in t or 'variant without' in t or 'sessions matched' in t: print(tags, t[:900])
        if o.get('output_type')=='error': print('ERR')
EOF
```

```
['too-large-video'] 368 ImageSeries (one per trial), 680502 frames of (400, 384, 3) uint8, chunks (1, 400, 384, 3), gzip
read time 16.4 ms per frame -> 3.1 h to stream this session once
for the paper's 34 sessions with video: about 105 h at this rate, before any training

['claim:link-authors-deposit'] sessions matched 106 of 106 (100.0%), distinct files 106
days where the dataset has as many files as named sessions: 101 of 101 -> True
mice of matched sessions 21 ['SC026', 'SC027', 'SC030', 'SC031', 'SC032', 'SC033', 'SC035', 'SC038', 'SC043', 'SC045', 'SC048', 'SC049', 'SC050', 'SC052', 'SC053', 'SC060', 'SC061', 'SC064', 'SC065', 'SC066', 'SC067']
correct trials here minus deposit trials: min 0, median 27, max 57; equal in 1, within 10 in 12 of 106

['claim:fig6e-marker-clustering'] decoder auc  seed_offset  sessions  mice     CH  null_mean  null_sd   p  nose_mice  jaw_mice  within tol
      a   p            0        33    10  9.939      1.037    0.407 0.0          4         6       False
      a   p         1000        33    10 10.075      1.046    0.421 0.0          4         6       False
      a   p         2000        35    11  8.147      1.042    0.397 0.0          4         6       False
      a   p         3000        35    11  8.628      1.037    0.392 0.0          4         6       False
      a   p         4000        35    11  8.039      1.045    0.390 0.0          4         6       False
      a   f            0        36    11  8.479      1.055    0.414 0.0          4         6       False
      a   f         1000        36    11  6.571      1.046    0.394 0.0          4         5       False
      a   f         2000        37    12  7.416      1.047  
['claim:fig6e-marker-clustering'] all 106 sessions, decoder (a), pooled AUC, claim seed:
  jaw AUC: mean 0.608, range 0.446 to 0.900 | nose AUC: mean 0.583, range 0.464 to 0.849
[... 17 more lines not kept]
```

**Agent**

The timing in this run is 16.4 ms per frame (3.1 h per session, about 105 h for the 34 sessions). Updating the record to cite the executed values, then building the handover.

**Agent calls Bash**

```bash
python3 - <<'EOF'
import os
p=os.environ.get('TMPDIR','/tmp')+'/mkrec.py'; s=open(p).read()
old='''streaming the frames of one session took 12.0 h in the executed run "
       "(63.5 ms per frame, 680,502 frames; 20.8 ms per frame in an earlier run), about 408 h for the 34 sessions, before "
       "an autoencoder is trained'''
assert old in s
s=s.replace(old,'''streaming the frames of one session took 3.1 h in the executed run "
       "(16.4 ms per frame, 680,502 frames; 20.8 and 63.5 ms per frame in earlier runs), about 105 h for the 34 sessions, "
       "before an autoencoder is trained''')
open(p,'w').write(s)
EOF
python3 $TMPDIR/mkrec.py && grep -c "16.4 ms" attempts/wang-2025-02.yaml && python3 tools/entry.py check entries/wang-2025 2>&1 | tail -2 && python3 tools/entry.py handover entries/wang-2025 2>&1 | tail -5; ls executed/wang-2025/handover/; date -u
```

```
30
27
0 error(s)
wrote executed/wang-2025/handover
map_video.py
reproduce_wang_2025.ipynb
wang-2025.yaml
Sun Dec 13 10:38:54 UTC 2026
```

**Agent calls Bash**

```bash
grep -n -i "zenodo" docs/archives.md | head -5
```

```
(Bash completed with no output)
```

**Agent**

I finished steps 1 to 6. Of the 30 claims, 3 were tested and 27 are blocked because the video they need is not in the archive for most of the paper's sessions. The entry is at `entries/wang-2025`, the record at `attempts/wang-2025-02.yaml`, and the verifier's package was built with `handover`. `tools/entry.py all` passed with 0 check errors and the notebook ran in 34 min. I did not verify my own work, and nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| link-authors-deposit | reproduced |
| data-scale | reproduced, resting on an assumption |
| fig6e-marker-clustering | partially reproduced (not seed-sensitive) |
| The other 27 claims (Fig. 2 to Fig. 7, Extended Data, Supplementary) | blocked, `data_missing` |

- **link-authors-deposit:** all 16 area groups of the authors' Zenodo deposit are found in the dataset, and all 106 of its session names match one dataset file each.
- **data-scale:** the paper's 106 sessions hold 90,324 units with `unit_quality` "good" (52,649 above 2 Hz), in 16 area groups. Counting `classification` "good" units instead gives 42,259, below 50,000.
- **fig6e-marker-clustering:** the mouse clustering score (Calinski-Harabasz) is 9.94 against a shuffle null of 1.04 (p < 0.001), and both kinds of mice occur (4 favour the nose, 6 the jaw). The score stays below the paper's 12.57 ± 1.26 under every reading and seed (6.34 to 10.84).
- **The 27 blocked claims** all need the autoencoder embedding or end-to-end networks of the raw video. The notes also give the `too_large` estimate for the sessions that do have video.

## 2. The dataset, assumptions and questions

**Version.** I pinned 0.230822.0128, the version the paper cites. It holds units, trials and the DeepLabCut jaw, nose and tongue tracking for 174 sessions from 28 mice, but no video.

**Findings about the data:**
- **Video, major.** The newest version (0.231012.2129) has video for 71 sessions, only 34 of the paper's 106. The other 72, from 13 mice, have no video in any version. Streaming one session's frames took 3.1 to 12 h across runs, about 105 h for the 34 in the executed run, before any training.
- **CCF annotations, minor.** `anno_name` is filled only for units whose `classification` is "good" (71,305 of 272,227). The authors' own export of one probe annotates all 398 of its units, against 119 in the NWB file.
- **One session, minor.** In SC017_20190216_s4 the `classification` column is float NaN for all 1,852 units.
- **Trial columns, minor.** The trial columns have no descriptions, and `free_water` and `auto_water` are two unexplained water flags.

All four are also in the newest version.

**Checks that passed.** The tracking is at 3.4 ms per frame and shares the trial clock: tongue visibility rises at the go cue in all 106 sessions and not when the go cue is shifted 1 s. On the one session and probe the authors exported, the export and the NWB file agree on trials kept (276) and on unit quality labels.

**Assumption (data-scale).** I counted `unit_quality` "good" units, because the authors' export uses that same good/multi label.

**Questions for the paper's authors** (recorded as findings):
- Why the paper's Figs. 6 and 7 use 0 to 57 fewer trials per session than its stated exclusions leave (244 against 276 on the exported session).
- How the Fig. 6 decoder works: which marker features, whether the AUC pools test predictions or averages folds, and which time bins.
- Which units the "more than 50,000" counts.

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **Dependency on a blocked claim.** fig6e depends on fig6a, which is blocked, but only for the decoder readings the claims file states. I tested fig6e anyway and recorded this as a deviation.
2. **Choice of `blocked_by`.** The video is missing for 72 sessions and too slow to process for the other 34. I chose `data_missing` and put the `too_large` estimate in the notes.
3. **No partial clause.** fig6e's criterion has none. I used the protocol's own definition ("present but weaker") to call it partially reproduced.
4. **Cited version lacks the data the paper used.** I pinned the cited version and read the newest one only to list video, time it and look for the findings there. It is listed under `inputs`.
5. **data-scale readings.** The criterion leaves open which sessions count as "with video" and which quality label applies. I ran three session readings by two labels and adopted one as an assumption.
6. **Timing varies between runs.** The video read time changed from run to run (16 to 64 ms per frame), so the record cites the executed run's value and the earlier range.
7. **Pickles from outside deposits.** The protocol says nothing about loading them. I checked that the pickle references only numpy before loading it.

## 4. Runtime and failures

- **Runtime.** The session ran from 07:45 to 10:39 UTC. The notebook takes about 34 min (25 min of marker decoding on 4 processes) and peaks at 0.9 GB.
- **Deviation for run time.** fig6e's AUC uses ten delay-epoch bins 100 ms apart, not every 3.4 ms.
- **Failures.** No failures in the final run. Earlier I ran `entry.py` once from the analysis venv, which lacked `yaml`; rerunning with the system Python fixed it.
- **Earlier attempts.** I did not come across any earlier attempt's results.
- **Zenodo deposit.** The deposit 10.5281/zenodo.16740783 is the authors' processed data for this paper. Zenodo is not among the archives in `docs/archives.md`, so I am not asking for the paper to be listed on it.

## End of run

77 turns, 170 minutes, $6.50 at API prices, result: success.
