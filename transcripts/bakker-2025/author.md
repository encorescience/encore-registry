# bakker-2025 · author · run 49158829737

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cd  ls; wc -l docs/*.md README.md; ls docs/archives entries attempts claims paper tools
```

```
Sun Dec 13 20:33:21 UTC 2026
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
[... 1357 more lines not kept]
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

**Agent calls Read**

```json
{
 "file_path": "claims/bakker-2025.yaml"
}
```

```
1	# Claims for Bakker, Lesage, Vanni et al. (2025), Neurophotonics 12(S1), S14606,
2	# doi:10.1117/1.nph.12.s1.s14606, on DANDI:001210.
3	# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
4	# 2026-12-09, protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, as served by Europe PMC (PMC11792086, JATS
7	# flattened to paper/10.1117-1.nph.12.s1.s14606.txt). Main text, Methods, Results, Discussion,
8	# figure legends and Appendices A to K, which hold the paper's supplementary figures and tables
9	# (Table 1 A and B, Table 2, the Table 3 and 4 legends). No PDF was supplied. The p- and q-values
10	# of Tables 3 and 4 are flattened into a long list in the text and were not used cell by cell;
11	# their legends and the Results state the outcome. Figures were not seen; the claims that rest
12	# on a figure quote its legend or the Results sentence that cites it.
13	#
14	# Code read: github.com/marl1bakker/CaCl_P2 at commit ebeb6fe0711dab42bd3fccc4dfdd55e50273c4e1
15	# (2024-11-11), the MATLAB code the Methods link. It holds the preprocessing (MarkMovedFrames,
16	# MakeOutlierMask, Coregistration, ClusterRois), seeds and timecourses (GetSeeds, GetTimecourses,
17	# CorrMatricesAllAcq), event detection and NVC parameters (GeneralFunctions/GetAverageCurves.m,
18	# GetSpecs inside it; NumberOfActivations.m), the statistics (NVC_in_RS_sham/StatsNVCinRS.m,
19	# Pipeline_CaCl_GCaMP/StatsNVCinCaClvsSham.m, CorrMatricesStats.m, CorrMatricesStatsA1A2A3.m,
20	# CombinedMovementPlot.m), the ultrasound GUI (USGui) and the NWB conversion for DANDI
[... 732 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat docs/archives/dandi.md; ls -R entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -150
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
entries/fouke-2025:
README.md
entry.yaml
omr.py
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 150,400p attempts/fouke-2025-01.yaml | grep -n -A12 "^findings" | head -60; ls schemas; cat papers/datasets/bakker-2025.yaml; ls questions | grep bakker; ls papers/author-notes 2>/dev/null | grep bakker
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
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://api.dandiarchive.org/api/dandisets/001210/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/001210/versions/" | python -m json.tool
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/001210/versions/0.241111.1757/assets/?page_size=100" | python -c "
import json,sys; d=json.load(sys.stdin)
for a in d['results']: print(a['asset_id'], a['path'], a['size'])"; curl -s "https://api.dandiarchive.org/api/dandisets/001210/versions/0.241111.1757/" | python -c "
import json,sys; d=json.load(sys.stdin); print(d.get('description')); print(d.get('assetsSummary')); print(d.get('relatedResource')); print(d.get('doi'))"
```

Result: the fetched text is not kept.

**Agent**

The dataset (published version 0.241111.1757) holds 2 mice, M32 and M34, with three files of about 9.4 GB each. Next I'll open one file and list what it holds.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q env && . env/bin/activate && uv pip install -q pynwb h5py remfile dandi numpy scipy pandas matplotlib statsmodels 2>&1 | tail -3; python -c "import pynwb,remfile;print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > survey.py <<'EOF'
import h5py, remfile, requests, sys
aid = sys.argv[1]
url = requests.get(f"https://api.dandiarchive.org/api/assets/{aid}/download/", allow_redirects=False).headers["Location"]
f = h5py.File(remfile.File(url), "r")
def visit(name, obj):
    if isinstance(obj, h5py.Dataset):
        print(name, obj.shape, obj.dtype, obj.chunks, dict((k, (v if not hasattr(v,'shape') or v.size<5 else v.shape)) for k,v in obj.attrs.items() if k not in ('namespace','object_id','neurodata_type')))
    else:
        a = {k:v for k,v in obj.attrs.items() if k not in ('namespace','object_id')}
        print(name+"/", a)
f.visititems(visit)
EOF
time python survey.py 4075e878-a0c8-4b5e-993b-57de6b5ff606 2>&1 | cut -c1-400
```

```
acquisition/ {}
acquisition/1pInternal/ {'binning': np.uint64(2), 'comments': 'no comments', 'description': 'fluo_567', 'exposure_time': np.float64(14.0), 'neurodata_type': 'OnePhotonSeries'}
acquisition/1pInternal/data (512, 512, 9007) float32 None {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': '-'}
acquisition/1pInternal/starting_time () float64 None {'rate': np.float64(15.0), 'unit': 'seconds'}
analysis/ {}
file_create_date (1,) object (1,) {}
general/ {}
general/devices/ {}
general/devices/Device/ {'description': 'Camera Model: CS2100M on LightTrackOiS200 system', 'manufacturer': 'Labeo Technologies', 'neurodata_type': 'Device'}
general/experimenter (1,) object None {}
general/extracellular_ephys/ {}
general/institution () object None {}
general/intracellular_ephys/ {}
general/optogenetics/ {}
general/optophysiology/ {}
general/optophysiology/imaging_plane/ {'neurodata_type': 'ImagingPlane'}
general/optophysiology/imaging_plane/description () object None {}
general/optophysiology/imaging_plane/excitation_lambda () float64 None {}
general/optophysiology/imaging_plane/imaging_rate () float64 None {}
general/optophysiology/imaging_plane/indicator (1,) object None {}
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > meta.py <<'EOF'
import h5py, remfile, requests, sys
for aid in sys.argv[1:]:
    url = requests.get(f"https://api.dandiarchive.org/api/assets/{aid}/download/", allow_redirects=False).headers["Location"]
    f = h5py.File(remfile.File(url), "r")
    print("=====", aid)
    def visit(name, obj):
        if isinstance(obj, h5py.Dataset) and obj.size < 50:
            print(name, obj[()])
        elif isinstance(obj, h5py.Group) and 'description' in obj.attrs:
            print(name, 'desc=', obj.attrs['description'])
        elif isinstance(obj, h5py.Dataset):
            print(name, obj.shape, obj.dtype, obj.attrs.get('unit'))
    f.visititems(visit)
EOF
python meta.py ac4b499f-db49-48ab-a4bf-4c48106c5bd1 4075e878-a0c8-4b5e-993b-57de6b5ff606 0e7e56d5-ffdd-4429-93fb-e6f2f4a40827 4681c1d3-cacb-498b-b8a0-5f761005655d 3fb6e7fa-dbc5-4aa5-9b30-32c56d8e73e9 b948619d-1f0d-4b31-b9e2-75465d4a8ca8 2>&1 | grep -v "^general/\(extracellular\|intracellular\|optogenetics\)" | cut -c1-300
```

```
===== ac4b499f-db49-48ab-a4bf-4c48106c5bd1
acquisition/1pInternal desc= red
acquisition/1pInternal/data (512, 512, 9007) float32 -
acquisition/1pInternal/starting_time 0.0
file_create_date [b'2024-11-11T11:34:45.461255-05:00']
general/devices/Device desc= Camera Model: CS2100M on LightTrackOiS200 system
general/experimenter [b'Bakker, Marleen']
general/institution b'Institut Cardiologie Montreal'
general/optophysiology/imaging_plane/description b'whole brain'
general/optophysiology/imaging_plane/excitation_lambda 620.0
general/optophysiology/imaging_plane/imaging_rate 15.0
general/optophysiology/imaging_plane/indicator [b'Red']
general/optophysiology/imaging_plane/location b'cortex'
general/optophysiology/imaging_plane/optical_channel/description [b'Red']
general/optophysiology/imaging_plane/optical_channel/emission_lambda 620.0
general/subject/age b'P14W/P19W'
general/subject/description b'Sham'
general/subject/sex b'M'
general/subject/species b'Mus musculus'
general/subject/subject_id b'M32'
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -c paper/*.txt; grep -n -i "filter\|beer\|lambert\|hemodynamic correction\|pathlength\|binn\|downsampl\|mask\|512\|baseline\|ΔF\|dF\|normaliz" paper/*.txt | cut -c1-400 | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 57,132p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > rate.py <<'EOF'
import h5py, remfile, requests, time, numpy as np
aid="4075e878-a0c8-4b5e-993b-57de6b5ff606"
url = requests.get(f"https://api.dandiarchive.org/api/assets/{aid}/download/", allow_redirects=False).headers["Location"]
d = h5py.File(remfile.File(url), "r")["acquisition/1pInternal/data"]
t=time.time(); x = d[256:260,:,:]; dt=time.time()-t
print(x.nbytes/1e6, "MB in", dt, "s", x.nbytes/1e6/dt, "MB/s")
print(np.nanmin(x), np.nanmax(x), np.nanmean(x), np.isnan(x).mean())
print(x[0,::64,0]); print(x[0,256,:20])
print(d.id.get_offset())
EOF
python rate.py
```

```
73.785344 MB in 1.4714035987854004 s 50.14623048421765 MB/s
377.0 23916.0 8559.488 0.0
[  492.  1446.  3866. 10401. 13031. 16291. 19419.  8332.]
[13031. 13000. 13195. 13280. 13202. 13397. 13700. 13545. 13552. 13583.
 13786. 14548. 14611. 14743. 14424. 14307. 14618. 14447. 14190. 14136.]
10240
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > reader.py <<'EOF'
import h5py, remfile, requests, time, numpy as np
from concurrent.futures import ThreadPoolExecutor
def url_of(aid):
    return requests.get(f"https://api.dandiarchive.org/api/assets/{aid}/download/", allow_redirects=False).headers["Location"]
def layout(url):
    d = h5py.File(remfile.File(url), "r")["acquisition/1pInternal/data"]
    return d.id.get_offset(), d.shape, d.dtype, d.compression, d.chunks
S = requests.Session()
def read_rows(url, off, shape, r0, r1):
    nb = shape[1]*shape[2]*4
    def get(r):
        a = off + r*nb
        for k in range(5):
            try:
                resp = S.get(url, headers={"Range": f"bytes={a}-{a+nb-1}"}, timeout=120)
                b = resp.content
                if len(b) == nb: return np.frombuffer(b, "<f4").reshape(shape[1], shape[2])
            except Exception as e: pass
        raise IOError(r)
    with ThreadPoolExecutor(16) as ex:
        return np.stack(list(ex.map(get, range(r0, r1))))
if __name__ == "__main__":
    u = url_of("4075e878-a0c8-4b5e-993b-57de6b5ff606")
    off, shape, dt, c, ch = layout(u); print(off, shape, dt, c, ch)
    t=time.time(); x = read_rows(u, off, shape, 0, 32); dtt=time.time()-t
    print(x.nbytes/1e6/dtt, "MB/s")
    d = h5py.File(remfile.File(u), "r")["acquisition/1pInternal/data"]
    print(np.array_equal(d[5, :, :], x[5]))
EOF
python reader.py
```

```
10240 (512, 512, 9007) float32 None None
219.56442012985613 MB/s
True
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > survey2.py <<'EOF'
from reader import *
import h5py, remfile
A = {"M32": {"gcamp":"4075e878-a0c8-4b5e-993b-57de6b5ff606","green":"0e7e56d5-ffdd-4429-93fb-e6f2f4a40827","red":"ac4b499f-db49-48ab-a4bf-4c48106c5bd1"},
     "M34": {"gcamp":"b948619d-1f0d-4b31-b9e2-75465d4a8ca8","green":"4681c1d3-cacb-498b-b8a0-5f761005655d","red":"3fb6e7fa-dbc5-4aa5-9b30-32c56d8e73e9"}}
out = {}
for m, ch in A.items():
    for c, aid in ch.items():
        u = url_of(aid); off, shape, *_ = layout(u)
        img = np.zeros((128, 512), "f4"); tr = []
        for r0 in range(0, 512, 64):
            x = read_rows(u, off, shape, r0, r0+64)[::4]
            img[r0//4:(r0+64)//4] = x.mean(-1)
            tr.append(x.reshape(-1, shape[2]).mean(0))
        out[f"{m}_{c}"] = img; out[f"{m}_{c}_tr"] = np.mean(tr, 0)
        print(m, c, img.min(), img.max(), flush=True)
    f = h5py.File(remfile.File(url_of(ch["gcamp"])), "r")
    mv = f["processing/behavior/Position/SpatialSeries/data"][:]
    out[f"{m}_mov"] = mv
    print(m, "mov unique", np.unique(mv)[:10], len(np.unique(mv)), mv.min(), mv.max(), (mv==0).sum())
np.savez("survey.npz", **out)
EOF
time python survey2.py
```

```
M32 gcamp 273.8423 41470.72
M32 green 279.9592 65535.004
M32 red 289.07623 60225.71
M32 mov unique [0. 1.] 2 0.0 1.0 507
M34 gcamp 163.00499 24214.617
M34 green 349.74246 61591.406
M34 red 309.2293 57112.89
M34 mov unique [0. 1.] 2 0.0 1.0 959

real	3m37.114s
user	2m12.575s
sys	1m42.426s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python -c "
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
d=np.load('survey.npz')
fig,ax=plt.subplots(2,4,figsize=(16,5))
for i,m in enumerate(['M32','M34']):
    for j,c in enumerate(['gcamp','green','red']):
        im=ax[i,j].imshow(d[f'{m}_{c}'],aspect=4,cmap='gray'); ax[i,j].set_title(f'{m} {c}'); plt.colorbar(im,ax=ax[i,j])
    ax[i,3].plot(d[f'{m}_mov']); 
plt.tight_layout(); plt.savefig('imgs.png',dpi=70)
for m in ['M32','M34']:
  for c in ['gcamp','green','red']:
    tr=d[f'{m}_{c}_tr']; print(m,c,tr[:3],tr.mean(), tr.std(), tr.min(), tr.max())
"
```

```
M32 gcamp [8345.963 8321.186 8414.512] 7552.6943 309.84006 6945.79 9219.852
M32 green [14623.978 14636.249 14609.508] 14468.093 107.111115 13895.057 14877.352
M32 red [13853.177 13850.095 13845.671] 13856.082 73.44575 13592.96 14165.047
M34 gcamp [5720.981  5685.371  5706.5337] 5152.1196 243.78162 4749.6475 6434.792
M34 green [14091.632 14072.031 14094.359] 14174.665 73.76624 13871.675 14377.001
M34 red [11774.314 11764.251 11771.549] 11813.542 65.7967 11684.155 12078.548
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/imgs.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python -c "
import numpy as np
d=np.load('survey.npz')
def pc(a,b):
    a=(a-a.mean());b=(b-b.mean())
    F=np.fft.fft2(a)*np.conj(np.fft.fft2(b)); c=np.fft.ifft2(F/np.abs(F)+1e-9).real
    i=np.unravel_index(np.argmax(c),c.shape); return [(x if x<s//2 else x-s) for x,s in zip(i,c.shape)], c.max()
from scipy.ndimage import sobel
for m in ['M32','M34']:
    g,r,f=[d[f'{m}_{c}'] for c in ['green','red','gcamp']]
    E=lambda x: np.hypot(sobel(np.log(x),0),sobel(np.log(x),1))
    print(m,'green vs red',pc(E(g),E(r)),'green vs gcamp',pc(E(g),E(f)))
"
```

```
M32 green vs red ([np.int64(-2), np.int64(-34)], np.float32(0.048089676)) green vs gcamp ([np.int64(0), np.int64(0)], np.float32(0.13178025))
M34 green vs red ([np.int64(-1), np.int64(-43)], np.float32(0.0659204)) green vs gcamp ([np.int64(0), np.int64(0)], np.float32(0.18519656))
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python -c "
import numpy as np
d=np.load('survey.npz')
for m in ['M32','M34']:
    mv=d[f'{m}_mov']; z=(mv==0).astype(int); e=np.diff(np.r_[0,z,0]); s=np.where(e==1)[0]; t=np.where(e==-1)[0]
    print(m, len(mv), list(zip(s,t-s)))
"; date -u
```

```
M32 9007 [(np.int64(0), np.int64(107)), (np.int64(111), np.int64(35)), (np.int64(4720), np.int64(217)), (np.int64(5513), np.int64(141)), (np.int64(9000), np.int64(7))]
M34 9010 [(np.int64(537), np.int64(62)), (np.int64(981), np.int64(43)), (np.int64(1034), np.int64(102)), (np.int64(3151), np.int64(222)), (np.int64(5441), np.int64(42)), (np.int64(5597), np.int64(244)), (np.int64(6181), np.int64(234)), (np.int64(9000), np.int64(10))]
Sun Dec 13 20:41:00 UTC 2026
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "entries/bakker-2025/nvc.py",
 "content": "\"\"\"Loading and measures for Bakker et al. (2025) on DANDI:001210.\n\nThe dandiset holds, per mouse, three raw image series of one acquisition (A1): GCaMP\nfluorescence and green reflectance (camera 1) and red reflectance (camera 2), 512 x 512 pixels\nat 15 Hz, stored as one contiguous float32 array (rows, columns, frames), and a binary movement\nseries from the treadmill. Everything else (coregistration of the cameras, hemodynamic\ncorrection, filtering, HbO and HbR, the brain mask) is computed here from the raw frames.\n\nWhere each parameter comes from:\n\n- Sampling rate 15 Hz and 512 x 512 pixels: the files, as the paper (Methods, Imaging) states.\n- Coregistration of camera 2 (red) to camera 1: the paper (Methods, Imaging) \"The two cameras had\n  a slight offset, which was corrected through an automatic coregistration of the first frame\n  captured by each camera\". Here a translation found by phase correlation of the gradient\n  magnitude of the mean images (an assumption: the paper does not give the method; the\n  residual is checked in the notebook).\n- Hemodynamic correction: the paper (Methods, Hemodynamic correction) \"the same approach described\n  by Valley et al., in which a linear regression of the reflectance is used to remove the bulk of\n  the interference\". Here, per pixel, the fluorescence (over its mean) is regressed on the green\n  and red reflectance (over their means) with an intercept, and divided by the fit (an\n  assumption on the exact form; the umIT code that does it is not public in the paper's repository).\n- GCaMP dF/F: the paper (Methods, Normalization and filtering) \"A lowpass filter (cutting frequency\n  at 3 Hz) is first applied ... we then normalized it by its own low-frequency content (lowpass\n  filter with cutting frequency at 0.08 Hz)\". HbO and HbR: (Methods, Hemodynamic calculations) \"A\n  lowpass filter of 1 Hz was applied to the green and red channels, after which it was normalized\n  by a lowpass filter at 0.08 Hz\". The filters are 4th-order Butterworth, applied forwards and\n  backwards (a standard choice; the paper gives no order or type).\n- Modified Beer-Lambert law: the paper cites it without coefficients. Extinction coefficients\n  are Prahl's tabulation for haemoglobin (535 nm interpolated between 530 and 540 nm; 620 nm), in\n  cm-1 M-1, and the differential pathlengths are those Ma et al. (2016, Phil Trans R Soc B)\n  give for mouse cortex at about these wavelengths (an assumption; the notebook shows a variant\n  with equal pathlengths). Output in uM.\n- Spontaneous events, z >= 1.95, closing then opening of each frame's binary map, onset frames,\n  the exclusion of onsets in moved or outlier frames and within 5 s of the start or 10 s of\n  the end, the window of 5 s before to 10 s after an onset, outlier frames (> 3 SD of the\n  brain mean) and outlier pixels (spatial outlier on 1000 frames or more): the claims file's\n  common method (its opening comment, from the paper's Methods and code).\n- Pixel grid: every second pixel in each dimension (256 x 256), a choice made here to fit the\n  run's memory and time; each analysed pixel's time series is the file's own. The morphology\n  then acts on this grid (a deviation, with a variant without it for the event counts).\n- Brain mask: the dandiset holds none. Pixels whose mean GCaMP fluorescence is above 30% of the\n  99th percentile of the image, never saturated in any channel, eroded by 5 grid pixels, and\n  the largest connected component (an assumption; the paper's mask is not public).\n\"\"\"\nimport numpy as np\nimport requests\nimport h5py\nimport remfile\nfrom concurrent.futures import ThreadPoolExecutor\nfrom scipy import ndimage, signal\n\nDANDISET = \"001210\"\nVERSION = \"0.241111.1757\"\nAPI = \"https://api.dandiarchive.org/api\"\nFS = 15.0\nSTEP = 2  # analyse every second pixel in each dimension\nPRE, POST = 75, 150  # 5 s before, 10 s after (frames)\nSATURATION = 65535\n\nFILES = {\n    \"M32\": {\"gcamp\": \"sub-M32/sub-M32_behavior+ophys.nwb\",\n            \"green\": \"sub-M32/sub-M32_obj-ur4tf4_ophys.nwb\",\n            \"red\": \"sub-M32/sub-M32_obj-92ofwt_ophys.nwb\"},\n    \"M34\": {\"gcamp\": \"sub-M34/sub-M34_behavior+ophys.nwb\",\n            \"green\": \"sub-M34/sub-M34_obj-1ic7vxb_ophys.nwb\",\n            \"red\": \"sub-M34/sub-M34_obj-1deugk4_ophys.nwb\"},\n}\n\n# Prahl, molar extinction (cm-1 M-1); 535 nm = mean of 530 and 540 nm.\nEPS = {\"HbO\": {535: (39956.8 + 53236.0) / 2, 620: 942.0},\n       \"HbR\": {535: (39036.4 + 46592.0) / 2, 620: 6509.6}}\nPATHLENGTH_CM = {535: 0.0371, 620: 0.3866}  # Ma et al. 2016, mouse cortex (assumption)\n\n_session = requests.Session()\n\n\ndef list_assets():\n    url = f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=100\"\n    return requests.get(url, timeout=60).json()[\"results\"]\n\n\ndef asset_url(path):\n    \"\"\"S3 URL of an asset of the pinned version.\"\"\"\n    r = requests.get(f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/\",\n                     params={\"path\": path}, timeout=60).json()[\"results\"]\n    aid = [a for a in r if a[\"path\"] == path][0][\"asset_id\"]\n    return requests.get(f\"{API}/assets/{aid}/download/\", allow_redirects=False,\n                        timeout=60).headers[\"Location\"]\n\n\ndef open_nwb(path):\n    return h5py.File(remfile.File(asset_url(path)), \"r\")\n\n\nclass Series:\n    \"\"\"The image series of one file, read by rows with parallel byte-range requests.\n\n    The array is contiguous and uncompressed (checked in __init__), so row r of the\n    (rows, columns, frames) array is one block of bytes.\n    \"\"\"\n\n    def __init__(self, path):\n        self.url = asset_url(path)\n        f = h5py.File(remfile.File(self.url), \"r\")\n        d = f[\"acquisition/1pInternal/data\"]\n        assert d.chunks is None and d.compression is None and d.dtype == np.float32\n        self.offset = d.id.get_offset()\n        self.shape = d.shape\n        self.description = d.parent.attrs[\"description\"]\n        self._check = d[3, 100, :50]\n        f.close()\n        assert np.array_equal(self._check, self.rows([3])[0, 100, :50])\n\n    def rows(self, idx):\n        nb = self.shape[1] * self.shape[2] * 4\n\n        def get(r):\n            a = self.offset + int(r) * nb\n            for _ in range(6):\n                try:\n                    b = _session.get(self.url, headers={\"Range\": f\"bytes={a}-{a + nb - 1}\"},\n                                     timeout=120).content\n                    if len(b) == nb:\n                        return np.frombuffer(b, \"<f4\").reshape(self.shape[1], self.shape[2])\n                except requests.RequestException:\n                    pass\n            raise IOError(f\"row {r} of {self.url}\")\n\n        with ThreadPoolExecutor(16) as ex:\n            return np.stack(list(ex.map(get, idx)))\n\n\ndef movement(mouse):\n    \"\"\"Treadmill series (1 = no movement, 0 = movement, as the file's description says).\"\"\"\n    with open_nwb(FILES[mouse][\"gcamp\"]) as f:\n        return f[\"processing/behavior/Position/SpatialSeries/data\"][:]\n\n\ndef mean_images(series, rows=None, block=32):\n    \"\"\"Temporal mean and maximum of every pixel of the given rows (all rows by default).\"\"\"\n    rows = np.arange(series.shape[0]) if rows is None else np.asarray(rows)\n    mean = np.zeros((len(rows), series.shape[1]), \"f4\")\n    mx = np.zeros_like(mean)\n    for i in range(0, len(rows), block):\n        x = series.rows(rows[i:i + block])\n        mean[i:i + block] = x.mean(-1)\n        mx[i:i + block] = x.max(-1)\n    return mean, mx\n\n\ndef _edges(img):\n    lg = np.log(np.maximum(img, 1))\n    return np.hypot(ndimage.sobel(lg, 0), ndimage.sobel(lg, 1))\n\n\ndef find_shift(ref, mov):\n    \"\"\"Integer translation (rows, cols) that maps mov onto ref, by phase correlation of the\n    gradient magnitude. Returns the shift and the peak height.\"\"\"\n    a, b = _edges(ref), _edges(mov)\n    a, b = a - a.mean(), b - b.mean()\n    F = np.fft.fft2(a) * np.conj(np.fft.fft2(b))\n    c = np.fft.ifft2(F / (np.abs(F) + 1e-12)).real\n    i = np.unravel_index(np.argmax(c), c.shape)\n    return tuple(int(x if x < s // 2 else x - s) for x, s in zip(i, c.shape)), float(c.max())\n\n\ndef brain_mask(mean_gcamp, saturated, frac=0.3, erode=5):\n    \"\"\"Brain mask on the analysis grid (assumption, see module docstring).\"\"\"\n    m = (mean_gcamp > frac * np.percentile(mean_gcamp, 99)) & ~saturated\n    m = ndimage.binary_fill_holes(m)\n    m = ndimage.binary_erosion(m, iterations=erode)\n    lab, n = ndimage.label(m)\n    if n > 1:\n        sizes = ndimage.sum(m, lab, range(1, n + 1))\n        m = lab == (1 + int(np.argmax(sizes)))\n    return m\n\n\ndef _lowpass(x, fc):\n    sos = signal.butter(4, fc / (FS / 2), output=\"sos\")\n    return signal.sosfiltfilt(sos, x, axis=-1)\n\n\ndef beer_lambert(dA_green, dA_red, pathlength=None):\n    \"\"\"Changes in HbO and HbR (uM) from changes in absorbance -ln(R/R0) at 535 and 620 nm.\"\"\"\n    L = PATHLENGTH_CM if pathlength is None else pathlength\n    E = np.array([[EPS[\"HbO\"][535] * L[535], EPS[\"HbR\"][535] * L[535]],\n                  [EPS[\"HbO\"][620] * L[620], EPS[\"HbR\"][620] * L[620]]])\n    inv = np.linalg.inv(E) * 1e6  # M -> uM\n    hbo = inv[0, 0] * dA_green + inv[0, 1] * dA_red\n    hbr = inv[1, 0] * dA_green + inv[1, 1] * dA_red\n    return hbo, hbr\n\n\ndef process_mouse(mouse, shift, mask, rows_grid, block=16, pathlength_variant=None):\n    \"\"\"Read the three series of a mouse and return, for the mask pixels of the analysis grid,\n    the filtered and unfiltered GCaMP dF/F, HbO and HbR (float16, pixels x frames).\n\n    shift: (rows, cols) translation of the red image onto the green one.\n    rows_grid: the image rows of the analysis grid; columns are every STEP-th column.\n    \"\"\"\n    ser = {c: Series(p) for c, p in FILES[mouse].items()}\n    T = ser[\"gcamp\"].shape[2]\n    npix = int(mask.sum())\n    names = [\"gcamp\", \"hbo\", \"hbr\", \"gcamp_nf\", \"hbo_nf\", \"hbr_nf\"]\n    if pathlength_variant is not None:\n        names += [\"hbo_L\", \"hbr_L\"]\n    out = {k: np.zeros((npix, T), np.float16) for k in names}\n    k0 = 0\n    dy, dx = shift\n    ncol = ser[\"gcamp\"].shape[1]\n    cols = np.arange(0, ncol, STEP)\n    cols_red = np.clip(cols - dx, 0, ncol - 1)\n    for i in range(0, len(rows_grid), block):\n        rr = rows_grid[i:i + block]\n        mrows = mask[i:i + block]\n        if not mrows.any():\n            continue\n        F = ser[\"gcamp\"].rows(rr)[:, cols][mrows].astype(np.float64)\n        G = ser[\"green\"].rows(rr)[:, cols][mrows].astype(np.float64)\n        rr_red = np.clip(rr - dy, 0, ser[\"red\"].shape[0] - 1)\n        R = ser[\"red\"].rows(rr_red)[:, cols_red][mrows].astype(np.float64)\n        n = F.shape[0]\n        # hemodynamic correction: regress F/mean on [1, G/mean, R/mean], divide by the fit\n        f = F / F.mean(1, keepdims=True)\n        g = G / G.mean(1, keepdims=True)\n        r = R / R.mean(1, keepdims=True)\n        X = np.stack([np.ones_like(g), g, r], -1)  # n, T, 3\n        XtX = np.einsum(\"ntk,ntl->nkl\", X, X)\n        Xty = np.einsum(\"ntk,nt->nk\", X, f)\n        beta = np.linalg.solve(XtX, Xty[..., None])[..., 0]\n        fit = np.einsum(\"ntk,nk->nt\", X, beta)\n        corr = f / fit\n        slow = _lowpass(corr, 0.08)\n        out[\"gcamp\"][k0:k0 + n] = _lowpass(corr, 3.0) / slow - 1\n        out[\"gcamp_nf\"][k0:k0 + n] = corr / slow - 1\n        gs, rs = _lowpass(G, 0.08), _lowpass(R, 0.08)\n        dAg, dAr = -np.log(_lowpass(G, 1.0) / gs), -np.log(_lowpass(R, 1.0) / rs)\n        hbo, hbr = beer_lambert(dAg, dAr)\n        out[\"hbo\"][k0:k0 + n], out[\"hbr\"][k0:k0 + n] = hbo, hbr\n        hbo, hbr = beer_lambert(-np.log(G / gs), -np.log(R / rs))\n        out[\"hbo_nf\"][k0:k0 + n], out[\"hbr_nf\"][k0:k0 + n] = hbo, hbr\n        if pathlength_variant is not None:\n            hbo, hbr = beer_lambert(dAg, dAr, pathlength_variant)\n            out[\"hbo_L\"][k0:k0 + n], out[\"hbr_L\"][k0:k0 + n] = hbo, hbr\n        k0 += n\n    return out\n\n\ndef outlier_frames(x_mean):\n    \"\"\"Frames where the brain mean departs more than 3 SD from its mean (isoutlier 'mean').\"\"\"\n    return np.abs(x_mean - x_mean.mean()) > 3 * x_mean.std()\n\n\ndef outlier_pixels(x, chunk=500, limit=1000):\n    \"\"\"Pixels that are spatial outliers (scaled median rule, 3 scaled MAD) on `limit` frames or\n    more. x: pixels x frames.\"\"\"\n    count = np.zeros(x.shape[0], int)\n    for t0 in range(0, x.shape[1], chunk):\n        v = x[:, t0:t0 + chunk].astype(np.float32)\n        med = np.median(v, 0)\n        mad = 1.4826 * np.median(np.abs(v - med), 0)\n        count += (np.abs(v - med) > 3 * mad).sum(1)\n    return count >= limit\n\n\ndef grid_maps(values, mask):\n    \"\"\"Scatter pixel x frame values back to (frames, rows, cols) maps of the grid.\"\"\"\n    T = values.shape[1]\n    m = np.zeros((T,) + mask.shape, values.dtype)\n    m[:, mask] = values.T\n    return m\n\n\ndef detect_onsets(x, mask, keep_pixels, bad_frames, edge_ok, z_thr=1.95, morphology=True):\n    \"\"\"Onsets of spontaneous events per pixel (common method).\n\n    x: pixels x frames (mask pixels); keep_pixels: bool per pixel (not outlier); bad_frames:\n    frames excluded from the z-score (outlier frames); edge_ok: frames where an onset may count\n    (not moved, not outlier, >= 5 s from the start and 10 s from the end).\n    Returns a bool array pixels x frames of onsets (False for dropped pixels).\n    \"\"\"\n    v = x.astype(np.float32)\n    good = ~bad_frames\n    mu = v[:, good].mean(1, keepdims=True)\n    sd = v[:, good].std(1, keepdims=True)\n    above = (v - mu) / sd >= z_thr\n    above[:, bad_frames] = False\n    above[~keep_pixels] = False\n    if morphology:\n        st = np.ones((3, 3), bool)\n        grid = np.zeros(mask.shape, bool)\n        for t in range(above.shape[1]):\n            grid[:] = False\n            grid[mask] = above[:, t]\n            g = ndimage.binary_opening(ndimage.binary_closing(grid, st), st)\n            above[:, t] = g[mask]\n        above[~keep_pixels] = False\n    on = above.copy()\n    on[:, 1:] &= ~above[:, :-1]\n    on[:, ~edge_ok] = False\n    return on\n\n\ndef event_curves(onsets, signals, chunk=2000):\n    \"\"\"Per-pixel mean of each signal from PRE frames before to POST frames after each onset.\n\n    Returns dict of arrays pixels x (PRE+POST+1) (NaN for pixels without onsets) and the\n    number of onsets per pixel.\"\"\"\n    T = onsets.shape[1]\n    L = int(2 ** np.ceil(np.log2(T + PRE + POST + 1)))\n    n = onsets.sum(1)\n    res = {k: np.full((onsets.shape[0], PRE + POST + 1), np.nan, np.float32) for k in signals}\n    for p0 in range(0, onsets.shape[0], chunk):\n        O = np.fft.rfft(onsets[p0:p0 + chunk].astype(np.float32), L, axis=1)\n        nn = n[p0:p0 + chunk]\n        for k, x in signals.items():\n            X = np.fft.rfft(x[p0:p0 + chunk].astype(np.float32), L, axis=1)\n            c = np.fft.irfft(np.conj(O) * X, L, axis=1)  # c[lag] = sum_t on[t] x[t+lag]\n            lags = np.r_[np.arange(L - PRE, L), np.arange(0, POST + 1)]\n            with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n                res[k][p0:p0 + chunk] = c[:, lags] / nn[:, None]\n    for k in res:\n        res[k][n == 0] = np.nan\n    return res, n\n\n\ndef local_maxima(x):\n    \"\"\"Indices i with x[i-1] < x[i] >= x[i+1] (a plateau counts at its first sample).\"\"\"\n    i = np.arange(1, len(x) - 1)\n    return i[(x[i] > x[i - 1]) & (x[i] >= x[i + 1])]\n\n\ndef local_minima(x):\n    return local_maxima(-np.asarray(x))\n\n\ndef first_max_from(x, start):\n    m = local_maxima(x)\n    m = m[m >= start]\n    return int(m[0]) if len(m) else None\n\n\ndef match_fraction(a, b, after=True, win=30):\n    \"\"\"Fraction of onsets in a (bool pixels x frames) with an onset of b in the same frame or\n    the next `win` frames (after=True) or the `win` frames before (after=False). Per pixel; NaN\n    for pixels without onsets in a or b.\"\"\"\n    T = a.shape[1]\n    cb = np.concatenate([np.zeros((b.shape[0], 1)), np.cumsum(b, 1)], 1)\n    frac = np.full(a.shape[0], np.nan)\n    for p in range(a.shape[0]):\n        t = np.flatnonzero(a[p])\n        if len(t) == 0 or not b[p].any():\n            continue\n        if after:\n            lo, hi = t, np.minimum(t + win, T - 1)\n        else:\n            lo, hi = np.maximum(t - win, 0), t\n        frac[p] = np.mean(cb[p, hi + 1] - cb[p, lo] > 0)\n    return frac\n\n\ndef random_onsets(counts, T, rng):\n    \"\"\"Per pixel, `count` frames drawn uniformly over the recording, duplicates collapsing\n    (NumberOfActivations.m type 'random', round(rand*(N-1))+1).\"\"\"\n    out = np.zeros((len(counts), T), bool)\n    for p, c in enumerate(counts):\n        if c:\n            out[p, np.round(rng.random(c) * (T - 1)).astype(int)] = True\n    return out\n"
}
```

```
File created successfully at: entries/bakker-2025/nvc.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && curl -s -m 20 https://omlc.org/spectra/hemoglobin/summary.html | grep -E "^(53[0-9]|54[0-9]|61[0-9]|62[0-9])\s" | head -30
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/bakker-2025 && python - <<'EOF'
s = open("nvc.py").read()
s = s.replace('''# Prahl, molar extinction (cm-1 M-1); 535 nm = mean of 530 and 540 nm.
EPS = {"HbO": {535: (39956.8 + 53236.0) / 2, 620: 942.0},
       "HbR": {535: (39036.4 + 46592.0) / 2, 620: 6509.6}}
PATHLENGTH_CM = {535: 0.0371, 620: 0.3866}  # Ma et al. 2016, mouse cortex (assumption)''',
'''# Prahl's tabulation (https://omlc.org/spectra/hemoglobin/summary.html), molar extinction in
# cm-1 M-1; 535 nm is the mean of the 534 and 536 nm rows.
EPS = {"HbO": {535: (46924 + 49752) / 2, 620: 942.0},
       "HbR": {535: (42088 + 43592) / 2, 620: 6509.6}}
# Differential pathlengths (cm): assumed values of the order of Monte Carlo estimates for
# rodent cortex, not taken from the paper, which gives none (variant: equal pathlengths).
PATHLENGTH_CM = {535: 0.04, 620: 0.4}
EQUAL_PATHLENGTH_CM = {535: 0.1, 620: 0.1}''')
s = s.replace('''- Modified Beer-Lambert law: the paper cites it without coefficients. Extinction coefficients
  are Prahl's tabulation for haemoglobin (535 nm interpolated between 530 and 540 nm; 620 nm), in
  cm-1 M-1, and the differential pathlengths are those Ma et al. (2016, Phil Trans R Soc B)
  give for mouse cortex at about these wavelengths (an assumption; the notebook shows a variant
  with equal pathlengths). Output in uM.''',
'''- Modified Beer-Lambert law: the paper cites it (and Valley et al.) without coefficients.
  Extinction coefficients are Prahl's tabulation for haemoglobin at 535 and 620 nm, the LED
  wavelengths (single wavelengths, not the LED spectra: an assumption), and the differential
  pathlengths are assumed values (0.04 cm at 535 nm, 0.4 cm at 620 nm); the notebook shows a
  variant with equal pathlengths. Output in uM. The baselines of 60 and 40 uM that the paper
  gives do not enter the change in concentration computed this way.''')
open("nvc.py","w").write(s)
EOF
grep -n "EPS\|PATHLENGTH" nvc.py | head
```

```
72:EPS = {"HbO": {535: (46924 + 49752) / 2, 620: 942.0},
76:PATHLENGTH_CM = {535: 0.04, 620: 0.4}
77:EQUAL_PATHLENGTH_CM = {535: 0.1, 620: 0.1}
191:    L = PATHLENGTH_CM if pathlength is None else pathlength
192:    E = np.array([[EPS["HbO"][535] * L[535], EPS["HbR"][535] * L[535]],
193:                  [EPS["HbO"][620] * L[620], EPS["HbR"][620] * L[620]]])
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > dev1.py <<'EOF'
import sys, time, resource; sys.path.insert(0, "entries/bakker-2025")
import numpy as np, nvc
t=time.time()
res={}
for m in ["M32","M34"]:
    s = {c: nvc.Series(p) for c,p in nvc.FILES[m].items()}
    g, gmax = nvc.mean_images(s["green"]); r, rmax = nvc.mean_images(s["red"])
    f, fmax = nvc.mean_images(s["gcamp"], rows=np.arange(0,512,2))
    sh = nvc.find_shift(g, r)
    print(m, sh, time.time()-t, flush=True)
    res[m]=dict(g=g,r=r,f=f,gmax=gmax,rmax=rmax,fmax=fmax)
np.savez("means.npz", **{f"{m}_{k}":v for m in res for k,v in res[m].items()})
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6, "GB")
EOF
time python dev1.py
```

```
M32 ((-2, -35), 0.043485790491104126) 112.12991166114807
M34 ((-4, -42), 0.05963233858346939) 219.62891697883606
2.260316 GB

real	3m41.028s
user	1m53.327s
sys	1m31.906s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python -c "
import sys; sys.path.insert(0,'entries/bakker-2025')
import numpy as np, nvc, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
d=np.load('means.npz')
fig,ax=plt.subplots(2,3,figsize=(15,10))
for i,m in enumerate(['M32','M34']):
    g,r=d[m+'_g'],d[m+'_r']; s,_=nvc.find_shift(g,r)
    rs=np.roll(r,s,(0,1))
    eg,er=nvc._edges(g),nvc._edges(rs)
    c=lambda a,b: np.corrcoef(a[60:-60,60:-60].ravel(),b[60:-60,60:-60].ravel())[0,1]
    print(m,'edge corr shifted',c(eg,er),'unshifted',c(eg,nvc._edges(r)),'flipLR',nvc.find_shift(g,r[:,::-1]),'flipUD',nvc.find_shift(g,r[::-1]))
    for dy in (-1,0,1):
      print('  ',[round(c(eg,nvc._edges(np.roll(r,(s[0]+dy,s[1]+dx),(0,1)))),3) for dx in (-1,0,1)])
    rgb=np.dstack([eg/np.percentile(eg,99),er/np.percentile(er,99),0*eg]).clip(0,1)
    ax[i,0].imshow(rgb[150:350,150:350]); ax[i,1].imshow(g,cmap='gray'); ax[i,2].imshow(rs,cmap='gray')
    print(m,'sat green px',(d[m+'_gmax']>=65535).sum(),'red',(d[m+'_rmax']>=65535).sum(),'gcamp',(d[m+'_fmax']>=65535).sum())
plt.savefig('align.png',dpi=60)
"
```

```
M32 edge corr shifted 0.34144204067584794 unshifted 0.19601211172754263 flipLR ((-3, -199), 0.020696960389614105) flipUD ((85, 47), 0.02002440206706524)
   [np.float64(0.372), np.float64(0.348), np.float64(0.327)]
   [np.float64(0.363), np.float64(0.341), np.float64(0.322)]
   [np.float64(0.356), np.float64(0.336), np.float64(0.317)]
M32 sat green px 11 red 0 gcamp 0
M34 edge corr shifted 0.5645313997032889 unshifted 0.19822240594952295 flipLR ((-29, -217), 0.01799739897251129) flipUD ((208, -24), 0.015366463921964169)
   [np.float64(0.603), np.float64(0.57), np.float64(0.529)]
   [np.float64(0.588), np.float64(0.565), np.float64(0.528)]
   [np.float64(0.559), np.float64(0.54), np.float64(0.512)]
M34 sat green px 0 red 0 gcamp 0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python -c "
import sys; sys.path.insert(0,'entries/bakker-2025')
import numpy as np, nvc
d=np.load('means.npz')
for m in ['M32','M34']:
    g,r=d[m+'_g'],d[m+'_r']
    for y0 in (96,256):
        print(m,[ (y0,x0,nvc.find_shift(g[y0:y0+160,x0:x0+160], r[y0:y0+160,x0+35:x0+195])) for x0 in (100,250)])
"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/align.png"
}
```

```
M32 [(96, 100, ((-6, -8), 0.17628495395183563)), (96, 250, ((-6, -3), 0.18238668143749237))]
M32 [(256, 100, ((-5, -8), 0.1763705611228943)), (256, 250, ((-5, -1), 0.05711079761385918))]
M34 [(96, 100, ((-6, -8), 0.10516311973333359)), (96, 250, ((-8, -3), 0.05974919721484184))]
M34 [(256, 100, ((-4, -7), 0.16997130215168)), (256, 250, ((-5, -1), 0.0968446359038353))]
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > dev2.py <<'EOF'
import sys, time, resource; sys.path.insert(0, "entries/bakker-2025")
import numpy as np, nvc
d=np.load("means.npz")
m="M32"
f=d[m+"_f"][:, ::2]; sat=(d[m+"_gmax"]>=65535)|(d[m+"_rmax"]>=65535)
sat=sat[::2, ::2]|(d[m+"_fmax"][:, ::2]>=65535)
mask=nvc.brain_mask(f, sat)
print("mask px", mask.sum(), mask.shape)
sh=nvc.find_shift(d[m+"_g"], d[m+"_r"])[0]
rows=np.arange(0,512,2)
sub=slice(100,132)
t=time.time()
out=nvc.process_mouse(m, sh, mask[sub], rows[sub])
dt=time.time()-t
print("subset px", mask[sub].sum(), dt, "s; est total", dt*mask.sum()/mask[sub].sum()/60, "min", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB")
for k,v in out.items(): print(k, v.shape, np.nanmean(v.astype(np.float32)), np.nanstd(v.astype(np.float32)), np.isfinite(v).all())
np.savez("sub.npz", mask=mask, **out)
EOF
python dev2.py
```

```
Exit code 1
mask px 24032 (256, 256)
Traceback (most recent call last):
  File "/tmp/claude-1001/dev2.py", line 13, in <module>
    out=nvc.process_mouse(m, sh, mask[sub], rows[sub])
  File "entries/bakker-2025/nvc.py", line 236, in process_mouse
    beta = np.linalg.solve(XtX, Xty[..., None])[..., 0]
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/env/lib/python3.13/site-packages/numpy/linalg/_linalg.py", line 463, in solve
    r = gufunc(a, b, signature=signature)
  File "/tmp/claude-1001/env/lib/python3.13/site-packages/numpy/linalg/_linalg.py", line 144, in _raise_linalgerror_singular
    raise LinAlgError("Singular matrix")
numpy.linalg.LinAlgError: Singular matrix
```

**Agent calls Bash**

```bash
cd entries/bakker-2025 && python - <<'EOF'
s=open("nvc.py").read()
s=s.replace("""        beta = np.linalg.solve(XtX, Xty[..., None])[..., 0]""","""        beta = np.linalg.solve(XtX + 1e-9 * np.eye(3), Xty[..., None])[..., 0]""")
s=s.replace('''def brain_mask(mean_gcamp, saturated, frac=0.3, erode=5):
    """Brain mask on the analysis grid (assumption, see module docstring)."""
    m = (mean_gcamp > frac * np.percentile(mean_gcamp, 99)) & ~saturated''','''def shifted(img, shift):
    """img moved by shift (rows, cols), as np.roll but with zeros where nothing moves in."""
    out = np.zeros_like(img)
    dy, dx = shift
    H, W = img.shape
    out[max(dy, 0):H + min(dy, 0), max(dx, 0):W + min(dx, 0)] = \\
        img[max(-dy, 0):H + min(-dy, 0), max(-dx, 0):W + min(-dx, 0)]
    return out


def brain_mask(mean_gcamp, saturated, mean_red_shifted, frac=0.3, erode=5):
    """Brain mask on the analysis grid (assumption, see module docstring). Pixels must also be
    lit in the red image moved onto camera 1."""
    m = (mean_gcamp > frac * np.percentile(mean_gcamp, 99)) & ~saturated
    m &= mean_red_shifted > frac * np.percentile(mean_red_shifted, 99)''')
open("nvc.py","w").write(s)
EOF
cd $TMPDIR && . env/bin/activate && sed -i 's/mask=nvc.brain_mask(f, sat)/sh=nvc.find_shift(d[m+"_g"], d[m+"_r"])[0]\nmask=nvc.brain_mask(f, sat, nvc.shifted(d[m+"_r"], sh)[::2, ::2])/' dev2.py && python dev2.py
```

```
mask px 21535 (256, 256)
subset px 4485 22.16242218017578 s; est total 1.773570277406486 min 4.240048 GB
gcamp (4485, 9007) 5.775559e-05 0.02621876 True
hbo (4485, 9007) 0.027877852 4.120354 True
hbr (4485, 9007) -0.009923097 1.4877856 True
gcamp_nf (4485, 9007) 5.735802e-05 0.02827329 True
hbo_nf (4485, 9007) 0.0335139 5.178984 True
hbr_nf (4485, 9007) -0.0083503015 2.1531484 True
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > dev3.py <<'EOF'
import sys, time, resource; sys.path.insert(0, "entries/bakker-2025")
import numpy as np, nvc
d=np.load("sub.npz"); mask=d["mask"].copy(); mask[:100]=False; mask[132:]=False
X={k:d[k] for k in ["gcamp","hbo","hbr","gcamp_nf","hbo_nf","hbr_nf"]}
T=X["gcamp"].shape[1]
mv=nvc.movement("M32")
t=time.time()
of=np.zeros(T,bool)
for k in ["gcamp","hbo","hbr"]:
    of|=nvc.outlier_frames(X[k].astype(np.float32).mean(0))
op=np.zeros(len(X["gcamp"]),bool)
for k in ["gcamp","hbo","hbr"]: op|=nvc.outlier_pixels(X[k])
print("outlier frames", of.sum(), "outlier px", op.sum(), time.time()-t)
moved = mv==0
edge=np.zeros(T,bool); edge[nvc.PRE:T-nvc.POST]=True
ok = edge & ~moved & ~of
on=nvc.detect_onsets(X["gcamp"], mask, ~op, of, ok)
print("gcamp onsets", on.sum(), on.sum(1).mean(), time.time()-t)
onh=nvc.detect_onsets(X["hbo"], mask, ~op, of, ok)
print("hbo onsets", onh.sum(), time.time()-t)
sig={k:X[k] for k in ["gcamp","hbo","hbr"]}; sig["hbt"]=(X["hbo"].astype(np.float32)+X["hbr"])
cur,n=nvc.event_curves(on, sig)
print("curves", time.time()-t)
tt=np.arange(-75,151)/15
for k in cur:
    c=np.nanmean(cur[k],0); print(k, " ".join(f"{tt[i]:.1f}:{c[i]:.4f}" for i in range(0,226,10)))
g=np.nanmean(cur["gcamp"],0); p=nvc.first_max_from(g,75); ph=nvc.first_max_from(np.nanmean(cur["hbo"],0),p)
print("gcamp peak", p, "hbo peak", ph, "delay", (ph-p)/15)
fa=nvc.match_fraction(on,onh,True); fb=nvc.match_fraction(onh,on,False)
print("match", np.nanmean(fa), np.nanmean(fb), time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
EOF
python dev3.py
```

```
outlier frames 228 outlier px 70 3.211354970932007
gcamp onsets 425383 94.84570791527314 17.97508454322815
hbo onsets 144737 32.67516899108887
curves 36.484142541885376
gcamp -5.0:-0.0003 -4.3:-0.0039 -3.7:-0.0014 -3.0:-0.0008 -2.3:-0.0038 -1.7:-0.0088 -1.0:-0.0082 -0.3:0.0122 0.3:0.0364 1.0:-0.0094 1.7:-0.0203 2.3:-0.0075 3.0:0.0006 3.7:0.0003 4.3:-0.0011 5.0:0.0003 5.7:0.0041 6.3:0.0015 7.0:-0.0028 7.7:-0.0016 8.3:-0.0002 9.0:0.0011 9.7:0.0008
hbo -5.0:0.2577 -4.3:0.3608 -3.7:-0.0879 -3.0:-0.4642 -2.3:-0.3341 -1.7:-0.2461 -1.0:-0.5382 -0.3:-1.5954 0.3:0.0154 1.0:3.3798 1.7:1.7599 2.3:-0.8066 3.0:-1.3691 3.7:-0.5682 4.3:-0.0578 5.0:0.0476 5.7:-0.0155 6.3:0.1607 7.0:0.2775 7.7:-0.0887 8.3:-0.1495 9.0:0.0690 9.7:-0.0545
hbr -5.0:-0.1564 -4.3:-0.2025 -3.7:-0.1566 -3.0:0.0938 -2.3:0.1247 -1.7:0.1172 -1.0:0.2711 -0.3:0.7766 0.3:0.7466 1.0:-1.1208 1.7:-1.4869 2.3:-0.4113 3.0:0.4540 3.7:0.5222 4.3:0.3716 5.0:0.2499 5.7:0.1577 6.3:0.0137 7.0:-0.2420 7.7:-0.1989 8.3:-0.1017 9.0:-0.0375 9.7:0.0027
hbt -5.0:0.1012 -4.3:0.1583 -3.7:-0.2446 -3.0:-0.3704 -2.3:-0.2094 -1.7:-0.1289 -1.0:-0.2671 -0.3:-0.8188 0.3:0.7620 1.0:2.2590 1.7:0.2730 2.3:-1.2179 3.0:-0.9151 3.7:-0.0460 4.3:0.3139 5.0:0.2974 5.7:0.1422 6.3:0.1743 7.0:0.0355 7.7:-0.2876 8.3:-0.2512 9.0:0.0315 9.7:-0.0518
gcamp peak 76 hbo peak 91 delay 1.0
match 0.2696049575392419 0.5639534061304611 37.09881663322449 1.712588
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; cd  sed -n 1,80p tools/entry.py | head -80; grep -n "def cmd_\|argparse\|add_parser" tools/entry.py | head -30
```

```
Sun Dec 13 20:48:58 UTC 2026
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
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json; nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:8]+nb['cells'][-3:]:
    print('----',c['cell_type'],c.get('metadata',{}).get('tags')); print(''.join(c['source'])[:1200])
"; cat entries/fouke-2025/README.md | head -60
```

```
---- markdown None
# Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. The draft holds the same 37 files
(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a
`relatedResource` link to the paper), none of which the analysis uses.

**What the dandiset holds.** Freely swimming tracking of 25 zebrafish (ZF) and 12 *D. cerebrum*
(DC) larvae during the optomotor protocol of Figure 1 and Figure S1. The two-photon imaging and the
head-fixed tail tracking of Figures 2 to 4 are not in it.

**Outside inputs.** The stimulus codes in the fil
[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/bakker-2025 && python - <<'EOF'
s=open("nvc.py").read()
s=s.replace('''def process_mouse(mouse, shift, mask, rows_grid, block=16, pathlength_variant=None):
    """Read the three series of a mouse and return, for the mask pixels of the analysis grid,
    the filtered and unfiltered GCaMP dF/F, HbO and HbR (float16, pixels x frames).
''','''def process_mouse(mouse, shift, mask, rows_grid, block=16):
    """Read the three series of a mouse and return, for the mask pixels of the analysis grid,
    the filtered and unfiltered GCaMP dF/F, HbO and HbR (float16, pixels x frames), and two
    variants: GCaMP dF/F without the hemodynamic correction (gcamp_uc), and HbO and HbR with
    equal pathlengths at both wavelengths (hbo_L, hbr_L).
''')
s=s.replace('''    names = ["gcamp", "hbo", "hbr", "gcamp_nf", "hbo_nf", "hbr_nf"]
    if pathlength_variant is not None:
        names += ["hbo_L", "hbr_L"]
''','''    names = ["gcamp", "hbo", "hbr", "gcamp_nf", "hbo_nf", "hbr_nf", "gcamp_uc", "hbo_L", "hbr_L"]
''')
s=s.replace('''        if pathlength_variant is not None:
            hbo, hbr = beer_lambert(dAg, dAr, pathlength_variant)
            out["hbo_L"][k0:k0 + n], out["hbr_L"][k0:k0 + n] = hbo, hbr
''','''        out["gcamp_uc"][k0:k0 + n] = _lowpass(f, 3.0) / _lowpass(f, 0.08) - 1
        hbo, hbr = beer_lambert(dAg, dAr, EQUAL_PATHLENGTH_CM)
        out["hbo_L"][k0:k0 + n], out["hbr_L"][k0:k0 + n] = hbo, hbr
''')
open("nvc.py","w").write(s)
EOF
grep -n "pathlength_variant" nvc.py
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd entries/bakker-2025 && cat >> nvc.py <<'EOF'


def brain_means(x, chunk=4000):
    """Mean over pixels of each frame (pixels x frames, in chunks to limit memory)."""
    acc = np.zeros(x.shape[1])
    for p0 in range(0, x.shape[0], chunk):
        acc += x[p0:p0 + chunk].astype(np.float64).sum(0)
    return acc / x.shape[0]


def analyse_mouse(mouse):
    """The whole pipeline for one mouse: coregistration, mask, signals, frame and pixel
    exclusions, onsets of GCaMP and HbO events and the whole-brain event-locked curves.
    Returns a dict of compact results (curves are means over the pixels with events)."""
    ser = {c: Series(p) for c, p in FILES[mouse].items()}
    rows = np.arange(0, ser["gcamp"].shape[0], STEP)
    g, gmax = mean_images(ser["green"])
    r, rmax = mean_images(ser["red"])
    f, fmax = mean_images(ser["gcamp"], rows=rows)
    shift, peak = find_shift(g, r)
    rs, rsmax = shifted(r, shift), shifted(rmax, shift)
    sat = (gmax[::STEP, ::STEP] >= SATURATION) | (rsmax[::STEP, ::STEP] >= SATURATION) \
        | (fmax[:, ::STEP] >= SATURATION)
    mask = brain_mask(f[:, ::STEP], sat, rs[::STEP, ::STEP])
    X = process_mouse(mouse, shift, mask, rows)
    X["hbt"] = (X["hbo"].astype(np.float32) + X["hbr"]).astype(np.float16)
    X["hbt_nf"] = (X["hbo_nf"].astype(np.float32) + X["hbr_nf"]).astype(np.float16)
    T = X["gcamp"].shape[1]
    mv = movement(mouse)
    moved = mv[:T] == 0
    means = {k: brain_means(X[k]) for k in ("gcamp", "hbo", "hbr")}
    of = {k: outlier_frames(v) for k, v in means.items()}
    bad = of["gcamp"] | of["hbo"] | of["hbr"]
    op = {k: outlier_pixels(X[k]) for k in ("gcamp", "hbo", "hbr")}
    keep = ~(op["gcamp"] | op["hbo"] | op["hbr"])
    edge = np.zeros(T, bool)
    edge[PRE:T - POST] = True
    ok = edge & ~moved & ~bad
    on = {"gcamp": detect_onsets(X["gcamp"], mask, keep, bad, ok),
          "hbo": detect_onsets(X["hbo"], mask, keep, bad, ok),
          "gcamp_nomorph": detect_onsets(X["gcamp"], mask, keep, bad, ok, morphology=False),
          "hbo_nomorph": detect_onsets(X["hbo"], mask, keep, bad, ok, morphology=False)}
    curves = {}
    for lock, keys in (("gcamp", ["gcamp", "hbo", "hbr", "hbt", "gcamp_nf", "hbo_nf", "hbr_nf",
                                  "hbt_nf", "gcamp_uc", "hbo_L", "hbr_L"]),
                       ("hbo", ["gcamp", "hbo", "hbr", "hbt"])):
        res, n = event_curves(on[lock], {k: X[k] for k in keys})
        curves[lock] = {k: np.nanmean(v[n > 0], 0) for k, v in res.items()}
        curves[lock + "_npix"] = int((n > 0).sum())
    stats = {k: (float(np.abs(X[k][keep].astype(np.float32)).max()),
                 float(X[k][keep].astype(np.float32).std())) for k in ("gcamp", "hbo", "hbr")}
    return dict(mouse=mouse, shift=shift, shift_peak=peak, mask=mask, T=T,
                n_pixels=int(mask.sum()), keep=keep, outlier_pixels={k: int(v.sum()) for k, v in op.items()},
                outlier_frames={k: int(v.sum()) for k, v in of.items()}, bad=bad, moved=moved,
                movement=mv, ok=ok, onsets=on, curves=curves, means=means, stats=stats,
                mean_green=g, mean_red_shifted=rs, mean_red=r)
EOF
cd $TMPDIR && . env/bin/activate && cat > dev4.py <<'EOF'
import sys, time, resource, pickle; sys.path.insert(0, "entries/bakker-2025")
import numpy as np, nvc
t=time.time()
R=nvc.analyse_mouse("M32")
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6, "GB")
pickle.dump(R, open("M32.pkl","wb"))
print(R["shift"], R["n_pixels"], R["outlier_pixels"], R["outlier_frames"], R["bad"].sum(), R["moved"].sum(), R["ok"].sum())
for k,v in R["onsets"].items(): print(k, v.sum())
c=R["curves"]["gcamp"]
for k,v in c.items(): print(k, np.round(v[60:110:3],4))
EOF
python dev4.py
```

```
354.67906618118286 7.181396 GB
(-2, -35) 21535 {'gcamp': 131, 'hbo': 60, 'hbr': 59} {'gcamp': 54, 'hbo': 74, 'hbr': 47} 175 507 8225
gcamp 1877113
hbo 714571
gcamp_nomorph 1702440
hbo_nomorph 591172
gcamp [-0.008  -0.0039  0.002   0.0107  0.019   0.0527  0.0525  0.0346  0.0187
  0.004  -0.0069 -0.0149 -0.0185 -0.0198 -0.0195 -0.0168 -0.0128]
hbo [-0.6861 -0.9091 -1.1751 -1.4556 -1.6244 -1.4386 -0.6725  0.6385  2.1134
  3.2604  3.7893  3.7014  3.172   2.398   1.5195  0.6288 -0.1889]
hbr [ 0.2935  0.3942  0.5182  0.6633  0.8102  0.8959  0.823   0.521   0.0135
 -0.578  -1.0992 -1.4417 -1.5739 -1.5213 -1.3293 -1.0417 -0.7006]
hbt [-0.3926 -0.5149 -0.6569 -0.7923 -0.8143 -0.5426  0.1504  1.1595  2.1268
  2.6824  2.6901  2.2597  1.5981  0.8766  0.1902 -0.4129 -0.8895]
gcamp_nf [-0.0081 -0.004   0.0023  0.0105  0.0188  0.0537  0.0518  0.0348  0.0189
  0.0041 -0.0069 -0.0151 -0.0185 -0.0197 -0.0194 -0.0169 -0.0127]
hbo_nf [-0.77   -0.9404 -1.2031 -1.4403 -1.5351 -1.4243 -0.8802  0.6678  2.275
  3.2956  3.7237  3.6045  3.1632  2.3797  1.55    0.6083 -0.148 ]
hbr_nf [ 0.3001  0.4039  0.5293  0.6641  0.7863  0.9084  0.8309  0.5437  0.0101
 -0.5907 -1.0981 -1.435  -1.5669 -1.5117 -1.3325 -1.0371 -0.707 ]
[... 9 more lines not kept]
```

**Agent**

The full pipeline works on one mouse: 6 min and 7.2 GB peak, with an HbO delay of about 1 s on M32. Now writing the notebook.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/build && cat > $TMPDIR/build/build.py <<'PYEOF'
import nbformat as nbf
nb = nbf.v4.new_notebook()
C = []
def md(s): C.append(nbf.v4.new_markdown_cell(s.strip("\n")))
def code(s, tag=None):
    c = nbf.v4.new_code_cell(s.strip("\n"))
    if tag: c.metadata["tags"] = [tag] if isinstance(tag, str) else tag
    C.append(c)

md(r"""
# Reproducing Bakker et al. (2025) from dandiset 001210

**Paper.** Bakker MEA, Lesage F, Vanni MP et al. (2025). Neurovascular coupling over cortical brain
areas and resting state network connectivity with and without rigidified carotid artery.
*Neurophotonics* 12(S1), S14606.
[doi:10.1117/1.nph.12.s1.s14606](https://doi.org/10.1117/1.nph.12.s1.s14606). The claims file was
written from the version of record (open access, Europe PMC PMC11792086), with its appendices A to
K; this attempt read the same text, under `paper/`.

**Dandiset.** [DANDI:001210](https://dandiarchive.org/dandiset/001210/0.241111.1757), version
0.241111.1757. The paper cites no version of the dandiset (its data statement points to the
dandiset without one). This is the only published version, and the draft has the same six assets
(same sizes, modified at the time of publication), so the most recent published version is pinned.

**What the dandiset holds.** Two mice, M32 (Sham) and M34 (CaCl), one acquisition each (A1,
recording "R2"). For each mouse, three raw image series of 512 x 512 pixels at 15 Hz and about
9000 frames: GCaMP fluorescence and green reflectance from camera 1, red reflectance from camera 2,
and a binary movement series from the treadmill. The paper's other 30 or so mice, acquisitions A2
and A3, the ultrasound measurements, the atlas fit and every processed signal (dF/F, HbO, HbR)
are not in it. The claims file describes 34 mice (15 CaCl and 17 Sham analysed) over three
acquisitions.

**This attempt** is a blind repeat: it was made without seeing earlier attempts on this paper.

| Claim | Tested here |
|---|---|
| fig2-nvc-present-rest | tested (one Sham mouse) |
| fig2b-hbo-delay-1s | tested (one Sham mouse) |
| fig2-back-to-baseline-5s | tested (one Sham mouse) |
| fig2a-gcamp-dip-and-undershoot | tested (one Sham mouse) |
| fig10-unfiltered-similar | tested (one Sham mouse) |
| fig4b-hbo-detected-curves | tested (one Sham mouse) |
| fig8cd-detection-matches | tested (one mouse per group) |
| fig8ef-random-matches | tested (one mouse per group) |
| fig8ab-gcamp-more-events | tested (two mice) |
| table1-nvc-differs-between-areas, and the seven fig3c claims | blocked: data missing (one Sham mouse; no atlas) |
| fig9-ultrasound-diameter-change | blocked: data missing |
| table2-nvc-no-group-difference, fig11-nvc-no-group-difference-areas | blocked: data missing |
| fig6a-rsn-homotopic-retrosplenial-visual, fig6a-hbr-higher-connectivity, fig6a-sensory-motor-gcamp-stronger | blocked: metadata insufficient (no atlas or seed positions) |
| table3-rsn-no-group-difference, table4-rsn-stable-over-time, fig13-gsr-same-conclusion | blocked: data missing |
| fig7-movement-no-group-difference | blocked: data missing |

Everything the paper computes before its analyses (coregistration of the two cameras, hemodynamic
correction, filtering and normalisation, HbO and HbR by the modified Beer-Lambert law, a brain
mask, the outlier exclusions) is rebuilt here from the raw frames, as `nvc.py` describes; where the
paper does not fix a detail, the helper's docstring says what was assumed.
""")

code(r"""
import time
import zlib
import resource

import numpy as np
import matplotlib.pyplot as plt
import h5py
import requests

import nvc

started = time.time()
assets = nvc.list_assets()
print(f"dandiset {nvc.DANDISET} version {nvc.VERSION}: {len(assets)} assets")
for a in assets:
    print(f"  {a['path']:45s} {a['size'] / 1e9:6.2f} GB")
meta = requests.get(f"{nvc.API}/dandisets/{nvc.DANDISET}/versions/{nvc.VERSION}/", timeout=60).json()
print("archive summary:", {k: meta["assetsSummary"][k] for k in ("numberOfSubjects", "numberOfFiles", "variableMeasured")})
draft = requests.get(f"{nvc.API}/dandisets/{nvc.DANDISET}/versions/draft/assets/?page_size=100", timeout=60).json()["results"]
print("draft assets identical in path and size:",
      sorted((a["path"], a["size"]) for a in draft) == sorted((a["path"], a["size"]) for a in assets))
""")

md("""
## Data check

First, every object in every file, with its metadata, read from the archive without reading the
image data.
""")

code(r"""
def describe(path):
    rows = {}
    with nvc.open_nwb(path) as f:
        d = f["acquisition/1pInternal/data"]
        ip = f["general/optophysiology/imaging_plane"]
        rows = dict(identifier=f["identifier"][()].decode(), subject=f["general/subject/subject_id"][()].decode(),
                    group=f["general/subject/description"][()].decode(), sex=f["general/subject/sex"][()].decode(),
                    age=f["general/subject/age"][()].decode(), start=f["session_start_time"][0].decode()[:19],
                    series=d.parent.attrs["description"], shape=d.shape, unit=d.attrs["unit"],
                    rate=float(d.parent["starting_time"].attrs["rate"]),
                    excitation=float(ip["excitation_lambda"][()]),
                    emission=float(ip["optical_channel/emission_lambda"][()]),
                    indicator=ip["indicator"][0].decode(), behavior="behavior" in f["processing"],
                    groups=sorted(k for k in f.keys()), processing=sorted(f["processing"].keys()),
                    analysis=sorted(f["analysis"].keys()), intervals=sorted(f["intervals"].keys()))
        if rows["behavior"]:
            s = f["processing/behavior/Position/SpatialSeries"]
            rows["movement"] = dict(shape=s["data"].shape, unit=s["data"].attrs["unit"],
                                    rate=float(s["starting_time"].attrs["rate"]),
                                    module=f["processing/behavior"].attrs["description"])
    return rows

info = {}
for m, ch in nvc.FILES.items():
    for c, p in ch.items():
        info[(m, c)] = describe(p)
        r = info[(m, c)]
        print(f"{p}: {r['identifier']} | {r['subject']} {r['group']} {r['sex']} {r['age']} | start {r['start']} | "
              f"series '{r['series']}' {r['shape']} unit '{r['unit']}' {r['rate']} Hz | excitation {r['excitation']} "
              f"emission {r['emission']} indicator {r['indicator']}")
        print(f"    top-level groups {r['groups']}; processing {r['processing']}; analysis {r['analysis']}; intervals {r['intervals']}")
        if r["behavior"]:
            print(f"    movement series: {r['movement']}")
""", "sanity")

md("""
The files hold, per mouse, one acquisition (the identifiers say A1, recording R2) as three image
series and one movement series; the analysis, intervals and processing groups hold nothing else
(no ROI, mask, atlas, segmentation, dF/F or hemoglobin series). The two reflectance files of a
mouse are listed with an "excitation" wavelength, which for them is the wavelength of the LED
(535 and 620 nm, as the Methods give). The GCaMP series is described as `fluo_567` with an emission
wavelength of 567 nm; the Methods give the GCaMP emission as about 515 nm (camera 1, long-pass
496 nm). The rate (15 Hz) and image size (512 x 512) are those of the Methods.

Then the whole pipeline is run on each mouse (`nvc.analyse_mouse`): mean images of the three series,
the translation of camera 2 (red) onto camera 1, the brain mask, the corrected GCaMP dF/F, HbO and
HbR (and their variants) on every second pixel, the outlier frames and pixels, the event onsets and
the whole-brain event-locked curves. It streams all six files once in full and the GCaMP files a
second time.
""")

code(r"""
R = {}
for m in nvc.FILES:
    t0 = time.time()
    R[m] = nvc.analyse_mouse(m)
    print(f"{m}: done in {(time.time() - t0) / 60:.1f} min; peak memory so far "
          f"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB")
""")

code(r"""
for m, r in R.items():
    print(f"{m} ({info[(m, 'gcamp')]['group']}): frames {r['T']}; red camera moved by {r['shift']} (rows, cols) onto camera 1 "
          f"(phase-correlation peak {r['shift_peak']:.3f})")
    print(f"   brain-mask pixels on the 256 x 256 grid: {r['n_pixels']}; outlier pixels (>= 1000 frames) "
          f"{r['outlier_pixels']}; kept {int(r['keep'].sum())}")
    print(f"   outlier frames (brain mean > 3 SD) {r['outlier_frames']}, union {int(r['bad'].sum())}; "
          f"moved frames {int(r['moved'].sum())}; frames where an onset may count {int(r['ok'].sum())}")
    for k, (mx, sd) in r["stats"].items():
        unit = "dF/F" if k == "gcamp" else "uM"
        print(f"   {k}: SD over pixels and frames {sd:.4g} {unit}, largest absolute value {mx:.4g} {unit}")
    print(f"   brain-mean range: GCaMP {r['means']['gcamp'].min():.4f} to {r['means']['gcamp'].max():.4f} dF/F; "
          f"HbO {r['means']['hbo'].min():.2f} to {r['means']['hbo'].max():.2f} uM; HbR {r['means']['hbr'].min():.2f} to {r['means']['hbr'].max():.2f} uM")
    for k, v in r["onsets"].items():
        n = v.sum(1)
        print(f"   onsets {k}: {int(n.sum())} in total, {np.mean(n[r['keep']]):.1f} per kept pixel "
              f"({np.mean(n[r['keep']]) / (r['ok'].sum() / nvc.FS / 60):.1f} per minute of usable frames)")

fig, ax = plt.subplots(2, 3, figsize=(13, 8))
for i, (m, r) in enumerate(R.items()):
    ax[i, 0].imshow(r["mean_green"], cmap="gray"); ax[i, 0].set_title(f"{m} green, camera 1")
    ax[i, 1].imshow(r["mean_red_shifted"], cmap="gray"); ax[i, 1].set_title(f"{m} red, moved onto camera 1")
    ax[i, 2].imshow(r["mean_green"][::2, ::2], cmap="gray"); ax[i, 2].contour(r["mask"], [0.5], colors="r")
    ax[i, 2].set_title(f"{m} brain mask (grid)")
plt.tight_layout(); plt.show()
""", "sanity")

md("""
The GCaMP dF/F is centred on 0 with a standard deviation of a few percent, and the hemoglobin
changes are of the order of a micromolar, as the paper's Figure 2 shows them; this is consistent
with the units assumed, not a proof of the absolute scale of HbO and HbR, which rests on the
assumed pathlengths.

**Clock.** The three image series of a mouse and its movement series have the same number of
frames and the same rate. Camera 1 and camera 2 are interleaved by the LED sequence, so a shared
clock cannot be checked by frame counts alone. Two checks follow: the brain-mean GCaMP around the
start of each movement period against the same with the movement labels shifted in time, and the
lag of the cross-correlation between the brain-mean GCaMP (camera 1) and HbR (mostly camera 2).
""")

code(r"""
rng_clock = np.random.default_rng(zlib.crc32(b"bakker-2025/clock-check"))
for m, r in R.items():
    mv = r["movement"][:r["T"]]
    starts = np.flatnonzero((mv[1:] == 0) & (mv[:-1] == 1)) + 1
    starts = starts[(starts > 75) & (starts < r["T"] - 150)]
    g = r["means"]["gcamp"]
    def resp(s):
        return np.mean([g[t + 15:t + 75].mean() - g[t - 75:t].mean() for t in s])
    true = resp(starts)
    shifted = [resp((starts + k) % (r["T"] - 300) + 75) for k in rng_clock.integers(600, r["T"] - 600, 200)]
    print(f"{m}: {len(starts)} movement starts inside the edges; GCaMP 1 to 5 s after minus 5 s before: {true:.4f} dF/F; "
          f"labels shifted at random (200 shifts): median {np.median(shifted):.4f}, 95th percentile {np.percentile(shifted, 95):.4f}; "
          f"fraction of shifts >= true {np.mean(np.array(shifted) >= true):.3f}")
    hb = r["means"]["hbr"]; gg = (g - g.mean()) / g.std(); hh = (hb - hb.mean()) / hb.std()
    lags = np.arange(-60, 61)
    xc = np.array([np.mean(gg[max(0, -l):len(gg) - max(0, l)] * hh[max(0, l):len(hh) - max(0, -l)]) for l in lags])
    print(f"   cross-correlation of brain-mean GCaMP and HbR: most negative {xc.min():.3f} at HbR lagging by {lags[np.argmin(xc)] / nvc.FS:.2f} s")
""", "sanity")

md("""
Movement starts are followed by a rise of brain-mean GCaMP well above what the shifted labels give
in both mice (printed above), and HbR falls after GCaMP rises, at a lag of about a second or two.
Both are consistent with one clock for the movement series and the two cameras; they do not show
it to the frame.

**Recordings deposited twice.** The mice differ in frame count (9007 and 9010) and session start
time; the correlations below check that no series is a copy of another.
""")

code(r"""
a, b = R["M32"], R["M34"]
n = min(a["T"], b["T"])
for k in ("gcamp", "hbo", "hbr"):
    print(f"brain-mean {k}: correlation M32 against M34 over the first {n} frames {np.corrcoef(a['means'][k][:n], b['means'][k][:n])[0, 1]:.3f}")
for m, r in R.items():
    print(f"{m}: correlation of mean images green against red (moved) {np.corrcoef(r['mean_green'].ravel(), r['mean_red_shifted'].ravel())[0, 1]:.3f}")
print("mean green images, M32 against M34:", round(np.corrcoef(a["mean_green"].ravel(), b["mean_green"].ravel())[0, 1], 3))
""", "sanity")

md("""
No pair of recordings is a copy: the brain means of the two mice are uncorrelated, and the green
and red images of a mouse differ.

### Findings about the data

Each problem found is shown by a cell of its own.
""")

code(r"""
# The dandiset holds two mice and one acquisition each; the paper analysed 34 mice over three.
subjects = sorted({(info[k]["subject"], info[k]["group"], info[k]["identifier"].split("-")[1]) for k in info})
print("subjects, groups and acquisitions in the files:", subjects)
print("paper (claims file): 34 mice, CaCl n = 15 and Sham n = 17 analysed, acquisitions A1, A2, A3; ultrasound on 7 CaCl and 6 Sham")
""", "finding-two-mice-one-acquisition")

code(r"""
# Camera 2 (red) is not coregistered to camera 1 (green and GCaMP) in the files.
for m, r in R.items():
    g, red = r["mean_green"], r["mean_red"]
    e = lambda x: nvc._edges(x)[60:-60, 60:-60].ravel()
    print(f"{m}: translation of red onto green {r['shift']} pixels (rows, cols); edge correlation unmoved "
          f"{np.corrcoef(e(g), e(red))[0, 1]:.3f}, moved {np.corrcoef(e(g), e(r['mean_red_shifted']))[0, 1]:.3f}")
    for (y0, x0) in ((96, 100), (96, 250), (256, 100), (256, 250)):
        sub = nvc.find_shift(g[y0:y0 + 160, x0:x0 + 160], r["mean_red_shifted"][y0:y0 + 160, x0:x0 + 160])[0]
        print(f"   residual translation in the 160-pixel block at ({y0}, {x0}): {sub}")
""", "finding-red-camera-offset")

md("""
The red images sit about 35 to 42 columns away from the green ones; the Methods coregister the
two cameras, but the files hold the frames before that step, and nothing in them says so. After
the translation, blocks of the image still differ by a few pixels, so the paper's transformation
(affine, checked by hand) is not a pure translation; this attempt uses the translation only.
""")

code(r"""
# The movement series is a binary mask (0 = moving), stored as a SpatialSeries in "meters".
with nvc.open_nwb(nvc.FILES["M32"]["gcamp"]) as f:
    s = f["processing/behavior/Position/SpatialSeries"]
    print("unit:", s["data"].attrs["unit"], "| description:", s.attrs["description"])
for m, r in R.items():
    mv = r["movement"]
    z = np.diff(np.r_[0, (mv == 0).astype(int), 0])
    runs = np.flatnonzero(z == -1) - np.flatnonzero(z == 1)
    print(f"{m}: values {np.unique(mv).tolist()}; moved frames {(mv == 0).sum()}; lengths of moved periods {runs.tolist()}; "
          f"frames from 9000 on marked moved: {(mv[9000:] == 0).sum()} of {len(mv) - 9000}")
""", "finding-movement-binary")

md("""
The movement series holds 0 and 1, as the module's description says, but is stored as a position
in meters. The raw treadmill signal is not in the files, so the paper's threshold (claims file,
MarkMovedFrames.m) cannot be applied; the shortest moved period is 35 frames, longer than the 31
that a single moved frame padded by 1 s on each side gives, so the mask appears to include the
padding (consistent with, not shown). Frames from 9000 on are all marked as moved. The mask is used
as it is.
""")

md("""
## Event-locked curves

The section of each claim uses the whole-brain curves computed above: for each kept pixel, the mean
of each signal from 5 s before to 10 s after each onset of a GCaMP (or HbO) event, then the mean
over the pixels with at least one onset. Frame 75 of the 226 is the detection frame. The Sham group
of the paper (17 mice) is here one mouse, M32; the CaCl mouse M34 is shown beside it.
""")

code(r"""
tt = (np.arange(nvc.PRE + nvc.POST + 1) - nvc.PRE) / nvc.FS
D0 = nvc.PRE

def specs(c, g="gcamp", o="hbo", t="hbt"):
    gp = nvc.first_max_from(c[g], D0)
    hp = nvc.first_max_from(c[o], gp)
    tp = nvc.first_max_from(c[t], gp) if t in c else None
    return gp, hp, tp

fig, ax = plt.subplots(1, 2, figsize=(13, 4))
for i, (m, r) in enumerate(R.items()):
    c = r["curves"]["gcamp"]
    ax[i].plot(tt, c["gcamp"], "g"); ax[i].set_ylabel("GCaMP dF/F")
    a2 = ax[i].twinx()
    for k, col in (("hbo", "r"), ("hbr", "b"), ("hbt", "k")):
        a2.plot(tt, c[k], col, lw=1)
    a2.set_ylabel("uM"); ax[i].set_title(f"{m}, {r['curves']['gcamp_npix']} pixels with events"); ax[i].set_xlabel("s")
    print(m, "plotted ranges:", {k: (round(float(c[k].min()), 4), round(float(c[k].max()), 4)) for k in ("gcamp", "hbo", "hbr", "hbt")})
plt.tight_layout(); plt.show()
""")

md("""
## fig2-nvc-present-rest

> In the resting state, spontaneous GCaMP activations are followed by an increase in HbO and a
> decrease in HbR in the whole-brain average of Sham mice at the first acquisition, and all mice
> show similar dynamics.

Criterion: for each mouse, the HbO peak after the GCaMP peak minus HbO at the detection frame, and
HbR at the HbO peak frame minus HbR at the detection frame; positive and negative in the group
curve and in every mouse.
""")

code(r"""
def nvc_change(c, o="hbo", rr="hbr"):
    gp, hp, _ = specs(c, o=o)
    return c[o][hp] - c[o][D0], c[rr][hp] - c[rr][D0], gp, hp

for m, r in R.items():
    c = r["curves"]["gcamp"]
    dho, dhr, gp, hp = nvc_change(c)
    dho_L, dhr_L, _, hpL = nvc_change(c, "hbo_L", "hbr_L")
    print(f"{m} ({info[(m, 'gcamp')]['group']}): GCaMP peak frame {gp} ({tt[gp]:+.2f} s), HbO peak frame {hp} ({tt[hp]:+.2f} s); "
          f"HbO change {dho:+.3f} uM, HbR change {dhr:+.3f} uM")
    print(f"     equal-pathlength variant: HbO change {dho_L:+.3f} uM, HbR change {dhr_L:+.3f} uM (HbO peak {tt[hpL]:+.2f} s)")
""", "claim:fig2-nvc-present-rest")

md("""
**Result: reproduced (one Sham mouse).** In M32, the only Sham mouse in the dandiset, HbO rises
after the GCaMP peak and HbR is lower at the HbO peak than at the detection frame (values above);
the same holds in the CaCl mouse M34 and with equal pathlengths. "All mice" is one mouse here.
""")

md("""
## fig2b-hbo-delay-1s

> HbO and HbT follow the GCaMP curve with a delay of about 1 s, while HbR follows an inverse
> pattern.

Expected: delay 1.0 s, tolerance 0.25 s, for HbO and HbT; HbR reaches a minimum after the GCaMP
peak. With one Sham mouse, the three readings of the group value (median, mean, delay of the
group curve) are the same number.
""")

code(r"""
for m, r in R.items():
    c = r["curves"]["gcamp"]
    gp, hp, tp = specs(c)
    mins = nvc.local_minima(c["hbr"]); mins = mins[mins > gp]
    hm = int(mins[0]) if len(mins) else None
    print(f"{m}: HbO delay {(hp - gp) / nvc.FS:.3f} s; HbT delay {(tp - gp) / nvc.FS:.3f} s; "
          f"HbR first local minimum after the GCaMP peak at {tt[hm]:+.2f} s, {c['hbr'][hm]:+.3f} uM "
          f"(HbR at the GCaMP peak {c['hbr'][gp]:+.3f} uM)")
    gpL, hpL, _ = specs(c, o="hbo_L", t="none")
    cL = dict(c, hbt_L=c["hbo_L"] + c["hbr_L"])
    tpL = nvc.first_max_from(cL["hbt_L"], gpL)
    print(f"     equal pathlengths: HbO delay {(hpL - gpL) / nvc.FS:.3f} s, HbT delay {(tpL - gpL) / nvc.FS:.3f} s")
    gu = nvc.first_max_from(c["gcamp_uc"], D0)
    print(f"     GCaMP without hemodynamic correction: peak at {tt[gu]:+.2f} s, HbO delay {(nvc.first_max_from(c['hbo'], gu) - gu) / nvc.FS:.3f} s")
""", "claim:fig2b-hbo-delay-1s")

md("""
**Result: see the summary.** The delays of HbO and HbT and the HbR minimum are printed above for
M32 (the Sham mouse) and M34.
""")

md("""
## fig2-back-to-baseline-5s

> Both hemodynamic and GCaMP signals are back around baseline within 5 s of a spontaneous GCaMP
> activation.

Criterion: the absolute value of each signal at +5 s is below 25% of its largest absolute
deviation within 0 to 5 s, for GCaMP, HbO and HbR.
""")

code(r"""
for m, r in R.items():
    c = r["curves"]["gcamp"]
    i5 = D0 + 5 * int(nvc.FS)
    out = []
    for k in ("gcamp", "hbo", "hbr"):
        peak = np.abs(c[k][D0:i5 + 1]).max()
        out.append(f"{k} {abs(c[k][i5]):.4g} / {peak:.4g} = {abs(c[k][i5]) / peak:.3f}")
    print(f"{m} at +5 s, |value| / largest |value| in 0 to 5 s:", "; ".join(out))
    for th in (0.1, 0.25, 0.5):
        print(f"   first time after the peak when all three stay below {th:.0%} of their peak deviation until +10 s:",
              end=" ")
        ok_t = None
        for i in range(D0, len(tt)):
            if all(np.all(np.abs(c[k][i:]) < th * np.abs(c[k][D0:i5 + 1]).max()) for k in ("gcamp", "hbo", "hbr")):
                ok_t = tt[i]; break
        print("never" if ok_t is None else f"{ok_t:+.2f} s")
""", "claim:fig2-back-to-baseline-5s")

md("""
**Result: see the summary.**
""")

md("""
## fig2a-gcamp-dip-and-undershoot

> The GCaMP signal tends to decrease before a quick peak and shows an undershoot after the peak
> before returning to baseline.

Criterion: in the group curve, the last local minimum before the peak and the first local minimum
after it are both below the mean over -5 to -3 s; values relative to 0 as a variant.
""")

code(r"""
def dip_undershoot(x, gp):
    ref = x[0:int(2 * nvc.FS) + 1].mean()
    mins = nvc.local_minima(x)
    before, after = mins[mins < gp], mins[mins > gp]
    b = int(before[-1]) if len(before) else None
    a = int(after[0]) if len(after) else None
    return ref, b, a

for m, r in R.items():
    c = r["curves"]["gcamp"]
    for key, label in (("gcamp", "corrected"), ("gcamp_uc", "without hemodynamic correction")):
        x = c[key]; gp = nvc.first_max_from(x, D0)
        ref, b, a = dip_undershoot(x, gp)
        print(f"{m} GCaMP {label}: reference (-5 to -3 s) {ref:+.4f}; peak {x[gp]:+.4f} at {tt[gp]:+.2f} s; "
              f"last minimum before the peak {x[b]:+.4f} at {tt[b]:+.2f} s (below reference: {x[b] < ref}, below 0: {x[b] < 0}); "
              f"first minimum after {x[a]:+.4f} at {tt[a]:+.2f} s (below reference: {x[a] < ref}, below 0: {x[a] < 0})")
""", "claim:fig2a-gcamp-dip-and-undershoot")

md("""
**Result: see the summary.**
""")

md("""
## fig10-unfiltered-similar

> The oscillations of the event-locked curves are not a filtering effect; unfiltered data give
> very similar curves.

Events are detected on the filtered, corrected GCaMP; the curves are taken from the unfiltered
signals (normalised by the 0.08 Hz low-pass but without the 3 Hz or 1 Hz low-pass). Criterion: the
unfiltered GCaMP curve shows the dip and the undershoot as in fig2a, HbO peaks after the GCaMP
peak, and each unfiltered group curve correlates with the filtered one at 0.8 or more over -5 to
10 s.
""")

code(r"""
fig, ax = plt.subplots(1, 3, figsize=(14, 3.5))
for m, r in R.items():
    c = r["curves"]["gcamp"]
    x = c["gcamp_nf"]; gp = nvc.first_max_from(x, D0)
    ref, b, a = dip_undershoot(x, gp)
    hp = nvc.first_max_from(c["hbo_nf"], gp)
    corr = {k: np.corrcoef(c[k], c[k + "_nf"])[0, 1] for k in ("gcamp", "hbo", "hbr")}
    print(f"{m}: unfiltered GCaMP peak at {tt[gp]:+.2f} s; dip {x[b]:+.4f} at {tt[b]:+.2f} s and undershoot {x[a]:+.4f} at {tt[a]:+.2f} s "
          f"against reference {ref:+.4f} (both below: {x[b] < ref and x[a] < ref}); unfiltered HbO peak at {tt[hp]:+.2f} s "
          f"(after the GCaMP peak: {hp > gp}); correlation filtered against unfiltered: "
          + ", ".join(f"{k} {v:.3f}" for k, v in corr.items()))
    for j, k in enumerate(("gcamp", "hbo", "hbr")):
        ax[j].plot(tt, c[k + "_nf"], label=f"{m} unfiltered"); ax[j].plot(tt, c[k], "--", label=f"{m} filtered"); ax[j].set_title(k)
    print("   plotted ranges (unfiltered):", {k: (round(float(c[k + '_nf'].min()), 4), round(float(c[k + '_nf'].max()), 4)) for k in ("gcamp", "hbo", "hbr")})
ax[0].legend(fontsize=7); plt.tight_layout(); plt.show()
""", "claim:fig10-unfiltered-similar")

md("""
**Result: see the summary.**
""")

md("""
## fig4b-hbo-detected-curves

> Around spontaneous HbO activations the hemodynamic response is larger and the GCaMP response
> smaller than around GCaMP activations, and HbO rises before the GCaMP curve departs from zero.

Criterion: in the curves locked to HbO events, the HbO peak (first local maximum from the detection
frame) is larger and the GCaMP peak (last local maximum before the HbO peak) smaller than in the
GCaMP-locked curves, and HbO at the GCaMP peak frame is above its value 2 s earlier.
""")

code(r"""
fig, ax = plt.subplots(1, 2, figsize=(13, 4))
for i, (m, r) in enumerate(R.items()):
    cg, ch = r["curves"]["gcamp"], r["curves"]["hbo"]
    gp, hp, _ = specs(cg)
    hp2 = nvc.first_max_from(ch["hbo"], D0)
    mx = nvc.local_maxima(ch["gcamp"]); mx = mx[mx < hp2]
    gp2 = int(mx[-1])
    print(f"{m}: HbO-locked ({r['curves']['hbo_npix']} pixels): HbO peak {ch['hbo'][hp2]:.3f} uM at {tt[hp2]:+.2f} s, "
          f"GCaMP peak {ch['gcamp'][gp2]:.4f} at {tt[gp2]:+.2f} s; GCaMP-locked: HbO peak {cg['hbo'][hp]:.3f} uM, GCaMP peak {cg['gcamp'][gp]:.4f}")
    print(f"     HbO larger: {ch['hbo'][hp2] > cg['hbo'][hp]}; GCaMP smaller: {ch['gcamp'][gp2] < cg['gcamp'][gp]}; "
          f"HbO at the GCaMP peak {ch['hbo'][gp2]:+.3f} against 2 s earlier {ch['hbo'][gp2 - 30]:+.3f} (rising: {ch['hbo'][gp2] > ch['hbo'][gp2 - 30]})")
    ax[i].plot(tt, ch["gcamp"], "g"); a2 = ax[i].twinx(); a2.plot(tt, ch["hbo"], "r"); a2.plot(tt, ch["hbr"], "b")
    ax[i].set_title(f"{m}, locked to HbO events")
    print("     plotted ranges:", {k: (round(float(ch[k].min()), 4), round(float(ch[k].max()), 4)) for k in ("gcamp", "hbo", "hbr")})
plt.tight_layout(); plt.show()
""", "claim:fig4b-hbo-detected-curves")

md("""
**Result: see the summary.**
""")

md("""
## fig8cd-detection-matches

> Over the whole brain, a detected spontaneous HbO activation is preceded within 2 s by a detected
> GCaMP activation in 50.5% of cases (Sham 49.6%, CaCl 51.5%), and a detected GCaMP activation is
> followed within 2 s by a detected HbO activation 10.8% of the time (Sham 10.6%, CaCl 11.1%).

Per pixel, the fraction of HbO onsets with a GCaMP onset in the same frame or the 30 before, and of
GCaMP onsets with an HbO onset in the same frame or the 30 after; the mean over pixels with both
kinds of onset; Sham is M32, CaCl is M34, and "all" is the mean of the two. The same without the
morphological closing and opening is shown as a variant.
""")

code(r"""
expected = {"preceded": (50.5, 49.6, 51.5), "followed": (10.8, 10.6, 11.1)}
match = {}
for m, r in R.items():
    for v in ("", "_nomorph"):
        g, h = r["onsets"]["gcamp" + v], r["onsets"]["hbo" + v]
        pre = nvc.match_fraction(h, g, after=False)
        fol = nvc.match_fraction(g, h, after=True)
        match[(m, v)] = (100 * np.nanmean(pre), 100 * np.nanmean(fol), int(np.isfinite(pre).sum()))
for v, label in (("", "main"), ("_nomorph", "without closing and opening")):
    s, c = match[("M32", v)], match[("M34", v)]
    print(f"{label}: pixels with both kinds: M32 {s[2]}, M34 {c[2]}")
    for j, key in enumerate(("preceded", "followed")):
        allv = (s[j] + c[j]) / 2
        e = expected[key]
        print(f"   HbO {key} by GCaMP:" if key == "preceded" else f"   GCaMP {key} by HbO:",
              f"all {allv:.1f}% (paper {e[0]}), Sham M32 {s[j]:.1f}% (paper {e[1]}), CaCl M34 {c[j]:.1f}% (paper {e[2]})")
""", "claim:fig8cd-detection-matches")

md("""
**Result: see the summary.**
""")

md("""
## fig8ef-random-matches

> With randomly timed activations (same number per pixel), random GCaMP timepoints are followed by
> HbO activations 5.1% of the time (Sham 5.2%, CaCl 5.0%) and random HbO timepoints are preceded by
> GCaMP activations 25.8% of the time (Sham 25.7%, CaCl 26.0%), below the observed matches.

Each pixel's onsets of one signal are replaced by as many frames drawn at random over the recording
(duplicates collapsing), matched against the real onsets of the other. Ten draws per seed; the
claim's seed decides, and four more seeds show how much it matters.
""")

code(r"""
seed0 = zlib.crc32(b"bakker-2025/fig8ef-random-matches")
rand = {}
for off in (0, 1000, 2000, 3000, 4000):
    rng = np.random.default_rng(seed0 + off)
    vals = {m: [] for m in R}
    for draw in range(10):
        for m, r in R.items():
            g, h = r["onsets"]["gcamp"], r["onsets"]["hbo"]
            rg = nvc.random_onsets(g.sum(1), r["T"], rng)
            rh = nvc.random_onsets(h.sum(1), r["T"], rng)
            vals[m].append((100 * np.nanmean(nvc.match_fraction(rg, h, after=True)),
                            100 * np.nanmean(nvc.match_fraction(rh, g, after=False))))
    rand[off] = {m: np.array(v) for m, v in vals.items()}
    s, c = rand[off]["M32"].mean(0), rand[off]["M34"].mean(0)
    print(f"seed {seed0 + off}: random GCaMP followed by HbO: all {(s[0] + c[0]) / 2:.2f}%, Sham {s[0]:.2f}%, CaCl {c[0]:.2f}% "
          f"| random HbO preceded by GCaMP: all {(s[1] + c[1]) / 2:.2f}%, Sham {s[1]:.2f}%, CaCl {c[1]:.2f}%")
r0 = rand[0]
for m in R:
    print(f"   claim seed, {m}: range over the 10 draws, followed {r0[m][:, 0].min():.2f} to {r0[m][:, 0].max():.2f}%, "
          f"preceded {r0[m][:, 1].min():.2f} to {r0[m][:, 1].max():.2f}%")
print("observed (fig8cd): HbO preceded by GCaMP, all", round((match[('M32', '')][0] + match[('M34', '')][0]) / 2, 1),
      "%; GCaMP followed by HbO, all", round((match[('M32', '')][1] + match[('M34', '')][1]) / 2, 1), "%")
print("paper: random followed 5.1 (Sham 5.2, CaCl 5.0); random preceded 25.8 (Sham 25.7, CaCl 26.0)")
""", "claim:fig8ef-random-matches")

md("""
**Result: see the summary.**
""")

md("""
## fig8ab-gcamp-more-events

> GCaMP crossed the detection threshold about 10 times more often than HbO.

Expected ratio 10, tolerance 2.5. Readings: (a) ratio of the group means of the counts; (b) mean of
the per-mouse ratios; (c) median of the per-mouse ratios; all mice or Sham only.
""")

code(r"""
counts = {m: (int(r["onsets"]["gcamp"].sum()), int(r["onsets"]["hbo"].sum())) for m, r in R.items()}
counts_nm = {m: (int(r["onsets"]["gcamp_nomorph"].sum()), int(r["onsets"]["hbo_nomorph"].sum())) for m, r in R.items()}
for label, cc in (("main", counts), ("without closing and opening", counts_nm)):
    ratios = {m: g / h for m, (g, h) in cc.items()}
    print(f"{label}: counts (GCaMP, HbO) over kept whole-brain grid pixels {cc}; per-mouse ratios",
          {m: round(v, 2) for m, v in ratios.items()})
    print(f"   (a) all mice {np.mean([g for g, _ in cc.values()]) / np.mean([h for _, h in cc.values()]):.2f}; "
          f"(b) all mice {np.mean(list(ratios.values())):.2f}; (c) all mice {np.median(list(ratios.values())):.2f}; "
          f"Sham only (M32), all readings {ratios['M32']:.2f}")
""", "claim:fig8ab-gcamp-more-events")

md("""
**Result: see the summary.**
""")

md("""
## Blocked claims

The other 18 claims are not tested. A cell lists what the dataset would need.
""")

code(r"""
blocked = {
    "table1-nvc-differs-between-areas and the 7 fig3c claims": "repeated-measures tests over 17 Sham mice and 8 atlas ROIs; one Sham mouse, no atlas fit",
    "fig9-ultrasound-diameter-change": "ultrasound M-mode of 13 mice; none in the dandiset",
    "table2-nvc-no-group-difference, fig11-nvc-no-group-difference-areas": "14 CaCl and 17 Sham mice over A1 to A3; one mouse per group, A1 only",
    "fig6a (3 claims)": "seed positions at the centroids of atlas ROIs; no atlas, bregma or ROI in the files",
    "table3-rsn-no-group-difference, table4-rsn-stable-over-time, fig13-gsr-same-conclusion": "groups of mice over A1 to A3; one mouse per group, A1 only, no seeds",
    "fig7-movement-no-group-difference": "movement counts of 15 CaCl and 17 Sham mice over A1 to A3",
}
for k, v in blocked.items():
    print(f"{k}: needs {v}")
for m, r in R.items():
    print(f"{m} ({info[(m, 'gcamp')]['group']}), A1: moved frames in the file's mask {int((r['movement'] == 0).sum())}")
print(f"total time {(time.time() - started) / 60:.1f} min")
""")

md("""
## Summary

(filled after the run)
""")

nb.cells = C
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, "entries/bakker-2025/reproduce_bakker_2025.ipynb")
PYEOF
cd $TMPDIR && . env/bin/activate && python build/build.py && echo ok
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && uv pip install -q nbformat nbconvert ipykernel && python build/build.py && cat > test_cells.py <<'EOF'
import nbformat, pickle, sys, os, matplotlib
matplotlib.use("Agg")
os.chdir("entries/bakker-2025"); sys.path.insert(0, ".")
nb = nbformat.read("reproduce_bakker_2025.ipynb", 4)
g = {}
for i, c in enumerate(nb.cells):
    if c.cell_type != "code": continue
    src = c.source
    if "nvc.analyse_mouse(m)" in src:
        src = "import pickle\nR={'M32': pickle.load(open('/tmp/claude-1001/M32.pkl','rb'))}\nR['M34']=R['M32']"
    print(f"===== cell {i} {c.metadata.get('tags')}")
    exec(compile(src, f"cell{i}", "exec"), g)
EOF
python test_cells.py 2>&1 | tail -80
```

```
residual translation in the 160-pixel block at (96, 250): (-4, -3)
   residual translation in the 160-pixel block at (256, 100): (-3, -8)
   residual translation in the 160-pixel block at (256, 250): (-3, -1)
===== cell 15 ['finding-movement-binary']
unit: meters | description: no description
M32: values [0.0, 1.0]; moved frames 507; lengths of moved periods [107, 35, 217, 141, 7]; frames from 9000 on marked moved: 7 of 7
M34: values [0.0, 1.0]; moved frames 507; lengths of moved periods [107, 35, 217, 141, 7]; frames from 9000 on marked moved: 7 of 7
===== cell 18 None
M32 plotted ranges: {'gcamp': (-0.02, 0.0589), 'hbo': (-1.6244, 3.8218), 'hbr': (-1.5748, 0.8959), 'hbt': (-1.3266, 2.7453)}
M34 plotted ranges: {'gcamp': (-0.02, 0.0589), 'hbo': (-1.6244, 3.8218), 'hbr': (-1.5748, 0.8959), 'hbt': (-1.3266, 2.7453)}
===== cell 20 ['claim:fig2-nvc-present-rest']
M32 (Sham): GCaMP peak frame 76 (+0.07 s), HbO peak frame 91 (+1.07 s); HbO change +5.260 uM, HbR change -2.132 uM
     equal-pathlength variant: HbO change +8.476 uM, HbR change -8.579 uM (HbO peak +1.47 s)
M34 (CaCl): GCaMP peak frame 76 (+0.07 s), HbO peak frame 91 (+1.07 s); HbO change +5.260 uM, HbR change -2.132 uM
     equal-pathlength variant: HbO change +8.476 uM, HbR change -8.579 uM (HbO peak +1.47 s)
===== cell 23 ['claim:fig2b-hbo-delay-1s']
M32: HbO delay 1.000 s; HbT delay 0.867 s; HbR first local minimum after the GCaMP peak at +1.47 s, -1.575 uM (HbR at the GCaMP peak +0.894 uM)
     equal pathlengths: HbO delay 1.400 s, HbT delay 0.667 s
     GCaMP without hemodynamic correction: peak at +0.07 s, HbO delay 1.000 s
M34: HbO delay 1.000 s; HbT delay 0.867 s; HbR first local minimum after the GCaMP peak at +1.47 s, -1.575 uM (HbR at the GCaMP peak +0.894 uM)
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/bakker-2025 && python - <<'EOF'
s=open("nvc.py").read()
s=s.replace('''          "hbo_nomorph": detect_onsets(X["hbo"], mask, keep, bad, ok, morphology=False)}''','''          "hbo_nomorph": detect_onsets(X["hbo"], mask, keep, bad, ok, morphology=False),
          "hbo_L": detect_onsets(X["hbo_L"], mask, keep, bad, ok)}''')
open("nvc.py","w").write(s)
EOF
cd $TMPDIR && python - <<'EOF'
p="build/build.py"; s=open(p).read()
s=s.replace('''for v, label in (("", "main"), ("_nomorph", "without closing and opening")):
    s, c = match[("M32", v)], match[("M34", v)]''','''for m, r in R.items():
    g, h = r["onsets"]["gcamp"], r["onsets"]["hbo_L"]
    pre, fol = nvc.match_fraction(h, g, after=False), nvc.match_fraction(g, h, after=True)
    match[(m, "_L")] = (100 * np.nanmean(pre), 100 * np.nanmean(fol), int(np.isfinite(pre).sum()))
for v, label in (("", "main"), ("_nomorph", "without closing and opening"), ("_L", "HbO with equal pathlengths")):
    s, c = match[("M32", v)], match[("M34", v)]''')
s=s.replace('''counts_nm = {m: (int(r["onsets"]["gcamp_nomorph"].sum()), int(r["onsets"]["hbo_nomorph"].sum())) for m, r in R.items()}
for label, cc in (("main", counts), ("without closing and opening", counts_nm)):''','''counts_nm = {m: (int(r["onsets"]["gcamp_nomorph"].sum()), int(r["onsets"]["hbo_nomorph"].sum())) for m, r in R.items()}
counts_L = {m: (int(r["onsets"]["gcamp"].sum()), int(r["onsets"]["hbo_L"].sum())) for m, r in R.items()}
for label, cc in (("main", counts), ("without closing and opening", counts_nm), ("HbO with equal pathlengths", counts_L)):''')
open(p,"w").write(s)
EOF
cd $TMPDIR && . env/bin/activate && python build/build.py && echo built; date -u
```

```
built
Sun Dec 13 21:04:45 UTC 2026
Shell cwd was reset to
```

**Agent**

Now entry.yaml, requirements.in, and lock.

**Agent calls Bash**

```bash
cd entries/bakker-2025 && cat > entry.yaml <<'EOF'
schema_version: 1
name: bakker-2025
type: reproduction
title: Neurovascular coupling in the resting mouse cortex (Bakker et al. 2025)
description: Tests the findings of Bakker, Lesage, Vanni et al. (2025) on dandiset 001210, which holds
  the raw GCaMP and intrinsic optical imaging of two mice (one Sham, one CaCl) at the first
  acquisition. The whole-brain event-locked curves and the matching of GCaMP and HbO events are
  rebuilt from the raw frames; the group statistics, the area comparisons, the resting state
  networks and the ultrasound need mice, acquisitions or an atlas the dandiset does not hold.
license: Apache-2.0
notebooks:
- path: reproduce_bakker_2025.ipynb
  title: Reproducing Bakker et al. (2025) from dandiset 001210
  runtime_minutes: 20
helpers:
- nvc.py
related:
- id: dandi:001210/0.241111.1757
  relation: uses_data
- id: doi:10.1117/1.nph.12.s1.s14606
  relation: reproduces
EOF
printf "h5py\nmatplotlib\nnumpy\nremfile\nrequests\nscipy\n" > requirements.in
cd ../.. && python tools/entry.py lock entries/bakker-2025 2>&1 | tail -5 && python tools/entry.py check entries/bakker-2025 2>&1 | tail -20
```

```
wrote bakker-2025/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent calls Bash**

```bash
time python tools/entry.py run entries/bakker-2025 2>&1 | tail -20
```

```
Installed kernelspec registry-bakker-2025 in executed/bakker-2025/.venv/share/jupyter/kernels/registry-bakker-2025
pass  reproduce_bakker_2025.ipynb  (1003 s)

real	16m43.993s
user	10m56.253s
sys	4m31.303s
```

**Agent calls Bash**

```bash
cd  python -c "
import json; nb=json.load(open('executed/bakker-2025/reproduce_bakker_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    for o in c.get('outputs',[]):
        if 'text' in o: print(f'--- cell {i}', c['metadata'].get('tags')); print(''.join(o['text'])[:6000])
"
```

```
--- cell 1 None
dandiset 001210 version 0.241111.1757: 6 assets
  sub-M32/sub-M32_obj-92ofwt_ophys.nwb            9.44 GB
  sub-M32/sub-M32_behavior+ophys.nwb              9.44 GB
  sub-M32/sub-M32_obj-ur4tf4_ophys.nwb            9.44 GB
  sub-M34/sub-M34_obj-1ic7vxb_ophys.nwb           9.45 GB
  sub-M34/sub-M34_obj-1deugk4_ophys.nwb           9.45 GB
  sub-M34/sub-M34_behavior+ophys.nwb              9.45 GB

--- cell 1 None
archive summary: {'numberOfSubjects': 2, 'numberOfFiles': 6, 'variableMeasured': ['OpticalChannel', 'ImagingPlane', 'SpatialSeries', 'Position', 'ProcessingModule']}

--- cell 1 None
draft assets identical in path and size: True

--- cell 3 ['sanity']
sub-M32/sub-M32_behavior+ophys.nwb: M32-A1-R2-GCaMP | M32 Sham M P14W/P19W | start 2023-03-16T15:26:15 | series 'fluo_567' (512, 512, 9007) unit '-' 15.0 Hz | excitation 472.0 emission 567.0 indicator GCaMP
    top-level groups ['acquisition', 'analysis', 'file_create_date', 'general', 'identifier', 'intervals', 'processing', 'scratch', 'session_description', 'session_start_time', 'specifications', 'stimulus', 'timestamps_reference_time']; processing ['behavior']; analysis []; intervals []
    movement series: {'shape': (9007,), 'unit': 'meters', 'rate': 15.0, 'module': 'Additional Acquisition information and movement measured by treadmill, already in binary (0 is movement, 1 is no movement)'}

[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p="build/build.py"; s=open(p).read()
# pathlength sweep helper before fig2 claim cell
s=s.replace('''def nvc_change(c, o="hbo", rr="hbr"):''','''def with_pathlengths(c, ratio):
    """HbO and HbR curves recomputed for pathlengths in the ratio L(620) / L(535) = ratio (the
    curves are linear in the absorbance changes, so this needs no new pass over the data)."""
    def E(L):
        return np.array([[nvc.EPS["HbO"][535] * L[535], nvc.EPS["HbR"][535] * L[535]],
                         [nvc.EPS["HbO"][620] * L[620], nvc.EPS["HbR"][620] * L[620]]])
    M = np.linalg.inv(E({535: nvc.PATHLENGTH_CM[535], 620: nvc.PATHLENGTH_CM[535] * ratio})) @ E(nvc.PATHLENGTH_CM)
    out = dict(c)
    out["hbo"] = M[0, 0] * c["hbo"] + M[0, 1] * c["hbr"]
    out["hbr"] = M[1, 0] * c["hbo"] + M[1, 1] * c["hbr"]
    out["hbt"] = out["hbo"] + out["hbr"]
    return out

RATIOS = (1, 2, 5, 10, 20)  # 10 is the main analysis (0.4 / 0.04 cm), 1 the equal-pathlength variant

def nvc_change(c, o="hbo", rr="hbr"):''')
s=s.replace('''    print(f"     equal-pathlength variant: HbO change {dho_L:+.3f} uM, HbR change {dhr_L:+.3f} uM (HbO peak {tt[hpL]:+.2f} s)")
''','''    print(f"     equal-pathlength variant: HbO change {dho_L:+.3f} uM, HbR change {dhr_L:+.3f} uM (HbO peak {tt[hpL]:+.2f} s)")
    for q in RATIOS:
        a_, b_, _, h_ = nvc_change(with_pathlengths(c, q))
        print(f"     pathlength ratio L620/L535 = {q:2d}: HbO change {a_:+.3f} uM, HbR change {b_:+.3f} uM (HbO peak {tt[h_]:+.2f} s)")
''')
s=s.replace('''    gu = nvc.first_max_from(c["gcamp_uc"], D0)''','''    for q in RATIOS:
        g_, h_, t_ = specs(with_pathlengths(c, q))
        print(f"     pathlength ratio L620/L535 = {q:2d}: HbO delay {(h_ - g_) / nvc.FS:.3f} s, HbT delay {(t_ - g_) / nvc.FS:.3f} s")
    gu = nvc.first_max_from(c["gcamp_uc"], D0)''')
# no-atlas and emission finding cells after movement finding markdown
s=s.replace('''md("""
## Event-locked curves
''','''code(r"""
# No atlas, bregma or lambda, ROI or brain mask, and no processed signal in any file.
for (m, c), r in info.items():
    print(f"{m} {c}: processing {r['processing']}, analysis {r['analysis']}, intervals {r['intervals']}")
print("paper: ROIs from an Allen atlas fitted on bregma and lambda; seeds at ROI centroids; HbO, HbR, dF/F after correction")
""", "finding-no-atlas")

code(r"""
# The GCaMP series is described with an emission wavelength of 567 nm.
for m in nvc.FILES:
    r = info[(m, "gcamp")]
    print(f"{m}: series '{r['series']}', indicator {r['indicator']}, excitation {r['excitation']} nm, emission {r['emission']} nm")
print("paper, Methods, Imaging: camera 1 captures the GCaMP emission (~515 nm) behind a 496 nm long-pass filter")
""", "finding-gcamp-emission")

md("""
## Event-locked curves
''')
open(p,"w").write(s)
EOF
grep -c "with_pathlengths" $TMPDIR/build/build.py
```

```
3
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python build/build.py && python test_cells.py 2>&1 | grep -A12 "fig2-nvc-present\|fig2b-hbo" | head -40
```

```
Exit code 1
  File "/tmp/claude-1001/build/build.py", line 346
    code(r"""
         ^^^^
SyntaxError: invalid syntax. Perhaps you forgot a comma?
```

**Agent calls Bash**

```bash
sed -n 330,350p $TMPDIR/build/build.py
```

```
print(m, "plotted ranges:", {k: (round(float(c[k].min()), 4), round(float(c[k].max()), 4)) for k in ("gcamp", "hbo", "hbr", "hbt")})
plt.tight_layout(); plt.show()
""")

md("""
## fig2-nvc-present-rest

> In the resting state, spontaneous GCaMP activations are followed by an increase in HbO and a
> decrease in HbR in the whole-brain average of Sham mice at the first acquisition, and all mice
> show similar dynamics.

Criterion: for each mouse, the HbO peak after the GCaMP peak minus HbO at the detection frame, and
HbR at the HbO peak frame minus HbR at the detection frame; positive and negative in the group
curve and in every mouse.
""")

code(r"""
def with_pathlengths(c, ratio):
    """HbO and HbR curves recomputed for pathlengths in the ratio L(620) / L(535) = ratio (the
    curves are linear in the absorbance changes, so this needs no new pass over the data)."""
[... 1 more lines not kept]
```

**Agent**

Docstring triple quotes clash with the cell's raw string; switching to a comment.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p="build/build.py"; s=open(p).read()
s=s.replace('''def with_pathlengths(c, ratio):
    """HbO and HbR curves recomputed for pathlengths in the ratio L(620) / L(535) = ratio (the
    curves are linear in the absorbance changes, so this needs no new pass over the data)."""''','''def with_pathlengths(c, ratio):
    # HbO and HbR curves recomputed for pathlengths in the ratio L(620) / L(535) = ratio (the
    # curves are linear in the absorbance changes, so this needs no new pass over the data).''')
open(p,"w").write(s)
EOF
. env/bin/activate && python build/build.py && python test_cells.py 2>&1 | grep -A14 "fig2-nvc-present\|fig2b-hbo\|finding-no\|finding-gcamp" | head -60
```

```
===== cell 17 ['finding-no-atlas']
M32 gcamp: processing ['behavior'], analysis [], intervals []
M32 green: processing [], analysis [], intervals []
M32 red: processing [], analysis [], intervals []
M34 gcamp: processing ['behavior'], analysis [], intervals []
M34 green: processing [], analysis [], intervals []
M34 red: processing [], analysis [], intervals []
paper: ROIs from an Allen atlas fitted on bregma and lambda; seeds at ROI centroids; HbO, HbR, dF/F after correction
===== cell 18 ['finding-gcamp-emission']
M32: series 'fluo_567', indicator GCaMP, excitation 472.0 nm, emission 567.0 nm
M34: series 'fluo_567', indicator GCaMP, excitation 472.0 nm, emission 567.0 nm
paper, Methods, Imaging: camera 1 captures the GCaMP emission (~515 nm) behind a 496 nm long-pass filter
===== cell 20 None
M32 plotted ranges: {'gcamp': (-0.02, 0.0589), 'hbo': (-1.6244, 3.8218), 'hbr': (-1.5748, 0.8959), 'hbt': (-1.3266, 2.7453)}
M34 plotted ranges: {'gcamp': (-0.02, 0.0589), 'hbo': (-1.6244, 3.8218), 'hbr': (-1.5748, 0.8959), 'hbt': (-1.3266, 2.7453)}
===== cell 22 ['claim:fig2-nvc-present-rest']
M32 (Sham): GCaMP peak frame 76 (+0.07 s), HbO peak frame 91 (+1.07 s); HbO change +5.260 uM, HbR change -2.132 uM
     equal-pathlength variant: HbO change +8.476 uM, HbR change -8.579 uM (HbO peak +1.47 s)
     pathlength ratio L620/L535 =  1: HbO change +21.190 uM, HbR change -21.447 uM (HbO peak +1.47 s)
     pathlength ratio L620/L535 =  2: HbO change +11.941 uM, HbR change -10.741 uM (HbO peak +1.40 s)
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > results.py <<'EOF'
p="build/build.py"; s=open(p).read()
R1 = '''**Result: reproduced (one Sham mouse).** In M32, the only Sham mouse in the dandiset, HbO rises
after the GCaMP peak and HbR is lower at the HbO peak than at the detection frame (values above);
the same holds in the CaCl mouse M34 and with equal pathlengths. "All mice" is one mouse here.'''
N1 = '''**Result: reproduced (one Sham mouse; rests on the assumed preprocessing).** In M32 HbO rises by
5.26 uM from the detection frame to its peak at +1.07 s, and HbR is 2.13 uM lower at that frame
than at the detection frame. The same holds in M34 (+3.30 and -1.74 uM) and for every pathlength
ratio from 1 to 20 (in M32, HbO +4.60 to +21.19 uM, HbR -1.29 to -21.45 uM). "Every mouse" is one
Sham mouse here.'''
assert R1 in s; s = s.replace(R1, N1)
texts = [
'''**Result: reproduced (one Sham mouse; rests on the pathlength assumption).** In M32 the HbO delay
is 1.000 s and the HbT delay 0.867 s, both within 0.75 to 1.25 s, and HbR falls from +0.894 uM at
the GCaMP peak to a minimum of -1.575 uM at +1.47 s. In M34 the delays are 0.933 and 0.733 s. In
M32, with pathlength ratios L620/L535 of 5 to 20 the delays stay within the tolerance (HbO 0.933
to 1.133 s, HbT 0.800 to 0.867 s); with ratios of 1 and 2, HbO is at 1.400 and 1.333 s and HbT at
0.667 and 0.733 s, outside it.''',
'''**Result: reproduced (one Sham mouse).** At +5 s, M32's GCaMP, HbO and HbR are at 0.012, 0.075
and 0.180 of their largest deviation within 0 to 5 s, all below 0.25 (M34: 0.066, 0.117 and
0.068). All three stay below 25% of their peak deviation from +4.47 s on (M34 +3.93 s); below 10%
only from +8.40 s (M34 +5.93 s).''',
'''**Result: reproduced (one Sham mouse).** In M32 the GCaMP curve falls to -0.0101 at -1.40 s
before its peak of +0.0589 at +0.07 s, and to -0.0200 at +1.67 s after it, both below the reference
of -0.0023 and below 0. M34 shows the same (-0.0072 and -0.0130 against -0.0018), and so does the
GCaMP without hemodynamic correction in both mice.''',
'''**Result: reproduced (one Sham mouse).** The unfiltered GCaMP curve of M32 shows the dip
(-0.0102 at -1.33 s) and the undershoot (-0.0201 at +1.73 s) below the reference (-0.0023), the
unfiltered HbO peaks at +1.07 s, after the GCaMP peak at +0.07 s, and the filtered and unfiltered
curves correlate at 1.000 (GCaMP), 0.999 (HbO) and 1.000 (HbR); M34 gives the same, with
correlations of 0.998 or more. Averaged over many events and pixels, the low-pass filters change
the curves little, so the correlation threshold is easily met.''',
'''**Result: reproduced (one Sham mouse).** Locked to HbO events, the HbO peak of M32 is 8.77 uM
(3.82 uM locked to GCaMP events) and the GCaMP peak 0.0329 (0.0589); HbO at the GCaMP peak, at
-0.60 s, is +1.11 uM against -1.27 uM 2 s earlier. M34 gives 4.52 against 2.24 uM, 0.0306 against
0.0451, and +0.95 against -0.57 uM.''',
'''**Result: not reproduced (rests on the assumed preprocessing).** HbO events preceded by a GCaMP
event: all 63.3% (paper 50.5, tolerance 5.05), Sham M32 57.9% (49.6), CaCl M34 68.7% (51.5).
GCaMP events followed by an HbO event: all 31.1% (paper 10.8, tolerance 1.08), Sham 29.7%
(10.6), CaCl 32.4% (11.1). Without the closing and opening: 58.2, 54.1 and 62.2%, and 26.2, 25.4
and 27.1%; with equal pathlengths: 63.1, 61.9 and 64.3%, and 36.7, 35.8 and 37.7%. The "followed"
fraction is about three times the paper's under every variant.''',
'''**Result: not reproduced (rests on the assumed preprocessing).** Under the claim's seed, random
GCaMP timepoints are followed by an HbO event in 9.88% (all; paper 5.1, tolerance 0.51), 10.67%
(Sham; 5.2) and 9.09% (CaCl; 5.0) of cases, and random HbO timepoints are preceded by a GCaMP
event in 23.15% (all; 25.8, tolerance 2.58, just outside), 25.39% (Sham; 25.7, within) and 20.90%
(CaCl; 26.0, outside). Both random "all" values are below the observed ones (9.88 against 31.1%,
23.15 against 63.3%). Over the five seeds every value moves by less than 0.05 percentage points.
The random "preceded" value depends only on how often GCaMP events occur, and is near the paper's
in the Sham mouse; the random "followed" value depends only on how often HbO events occur, and is
about twice the paper's.''',
'''**Result: not reproduced (rests on the assumed preprocessing).** GCaMP onsets outnumber HbO onsets
2.63 times in M32 and 2.48 times in M34; the readings give 2.55 to 2.63 (paper about 10, tolerance
2.5). Without the closing and opening the ratio is 2.86 to 2.88, and with equal pathlengths 1.89
to 1.92.''',
]
for t in texts:
    assert "**Result: see the summary.**" in s
    s = s.replace("**Result: see the summary.**", t, 1)
assert "**Result: see the summary.**" not in s
SUM = '''## Summary

(filled after the run)'''
NEW = '''## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

| Claim | Outcome |
|---|---|
| fig2-nvc-present-rest | reproduced (one Sham mouse; assumed) |
| fig2b-hbo-delay-1s | reproduced (one Sham mouse; assumed) |
| fig2-back-to-baseline-5s | reproduced (one Sham mouse; assumed) |
| fig2a-gcamp-dip-and-undershoot | reproduced (one Sham mouse; assumed) |
| fig10-unfiltered-similar | reproduced (one Sham mouse; assumed) |
| fig4b-hbo-detected-curves | reproduced (one Sham mouse; assumed) |
| fig8cd-detection-matches | not reproduced (assumed) |
| fig8ef-random-matches | not reproduced (assumed) |
| fig8ab-gcamp-more-events | not reproduced (assumed) |
| table1-nvc-differs-between-areas and the seven fig3c claims | blocked: data missing |
| fig9-ultrasound-diameter-change | blocked: data missing |
| table2-nvc-no-group-difference, fig11-nvc-no-group-difference-areas | blocked: data missing |
| the three fig6a claims | blocked: metadata insufficient |
| table3-rsn-no-group-difference, table4-rsn-stable-over-time, fig13-gsr-same-conclusion | blocked: data missing |
| fig7-movement-no-group-difference | blocked: data missing |

**How the analysis differs from the paper's.** The paper's group of 17 Sham mice is one mouse
here, and its CaCl group one mouse. The dandiset holds raw frames, so every step before the
paper's analyses is rebuilt from the Methods: the red camera is moved onto camera 1 by a
translation (the paper used an affine transformation checked by hand); the hemodynamic correction
divides the fluorescence by its per-pixel regression on the two reflectances; the filters are
4th-order Butterworth applied forwards and backwards; HbO and HbR use Prahl's extinction
coefficients at the two LED wavelengths and assumed pathlengths (0.04 and 0.4 cm); the brain mask
is drawn from the mean fluorescence. Every second pixel in each dimension is analysed, and the
closing and opening of the event maps act on that grid. The delays depend on the ratio of the
pathlengths (within tolerance for ratios of 5 to 20, outside for 1 and 2). The event counts and
matches of Figure 8 do not depend much on the morphology or the pathlengths: HbO events are about
twice as frequent relative to GCaMP events as the paper's numbers imply, under every variant.

**What was found about the dataset.** It holds 2 of the paper's 34 mice, at the first of three
acquisitions, as raw frames, with no ultrasound, no atlas fit or ROI, no brain mask and no
processed signal. The red camera's frames are not coregistered with camera 1's (35 to 42 columns
apart). The movement series is a binary mask stored as a position in meters, and the GCaMP series
gives an emission wavelength of 567 nm where the paper gives about 515 nm. The files of the two
mice are distinct recordings, and the movement series and both cameras are consistent with one
clock.'''
assert SUM in s; s = s.replace(SUM, NEW)
open(p,"w").write(s)
EOF
python results.py && . env/bin/activate && python build/build.py && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p="build/build.py"; s=open(p).read()
a='''in both mice (printed above), and HbR falls after GCaMP rises, at a lag of about a second or two.'''
assert a in s
s=s.replace(a,'''in both mice (0.0171 and 0.0247 dF/F, against a 95th percentile of 0.0053 and 0.0066 for
shifted labels), and HbR falls after GCaMP rises, with the strongest negative correlation at HbR
lagging by 1.40 s (M32) and 1.20 s (M34).''')
b='''The GCaMP dF/F is centred on 0 with a standard deviation of a few percent, and the hemoglobin
changes are of the order of a micromolar, as the paper's Figure 2 shows them; this is consistent'''
assert b in s
s=s.replace(b,'''The GCaMP dF/F has a standard deviation of about 2.7% over pixels and frames, and HbO and HbR
of 1.3 to 4.2 uM, so the event-locked changes are of a few percent and a few micromolar; this is consistent''')
open(p,"w").write(s)
EOF
. env/bin/activate && python build/build.py && cd  && python tools/entry.py check entries/bakker-2025 2>&1 | tail -5; date -u
```

```
0 error(s)
Sun Dec 13 21:24:10 UTC 2026
```

**Agent calls Bash**

```bash
cd  python -c "
import json; s=json.load(open('schemas/attempt.schema.json'))
print(s.get('required')); print(list(s['properties'].keys()))
d=s.get('\$defs',{})
for k in ['outcome','finding','provenance']:
    if k in d: print(k, d[k].get('required'), list(d[k].get('properties',{}).keys()))
print(list(d.keys()))
"
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
[]
```

**Agent calls Bash**

```bash
cd  python -c "
import json; s=json.load(open('schemas/attempt.schema.json'))
p=s['properties']
print(json.dumps(p['provenance'],indent=0)[:1500]); print(json.dumps(p['outcomes']['items'],indent=0)[:2500]); print(json.dumps(p['findings']['items'],indent=0)[:2500])
"
```

```
{
"type": "object",
"additionalProperties": false,
"required": [
"kind",
"accountable"
],
"properties": {
"kind": {
"enum": [
"agent",
"person"
]
},
"accountable": {
"description": "The person or organisation responsible for this attempt.",
"type": "object",
"additionalProperties": false,
"required": [
"name"
[... 234 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "attempts/bakker-2025-02.yaml",
 "content": "schema_version: 3\nid: bakker-2025-02\ndatasets:\n- archive: dandi\n  id: \"001210\"\n  version: 0.241111.1757\n  doi: 10.48324/dandi.001210/0.241111.1757\n  relation: primary\npaper: doi:10.1117/1.nph.12.s1.s14606\ndate: 2026-12-13\nentry: bakker-2025\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/49158829737\noutcomes:\n- claim: fig2-nvc-present-rest\n  outcome: reproduced\n  notebook: reproduce_bakker_2025.ipynb\n  output: claim:fig2-nvc-present-rest\n  assumed: true\n  notes: In the Sham mouse M32, the only Sham mouse in the dandiset, HbO rises by 5.26 uM from the\n    detection frame to its peak at +1.07 s, and HbR is 2.13 uM lower at that frame than at the\n    detection frame. The CaCl mouse M34 gives +3.30 and -1.74 uM. In M32 both signs hold for every\n    ratio of the two pathlengths from 1 to 20 (HbO +4.60 to +21.19 uM, HbR -1.29 to -21.45 uM).\n    \"Every mouse tested\" is one Sham mouse.\n  deviations:\n  - One Sham mouse of the paper's 17; the dandiset holds no other.\n  - The dandiset holds raw frames. The red camera is moved onto camera 1 by a translation found by\n    phase correlation (Methods, Imaging, \"automatic coregistration of the first frame captured by\n    each camera\"; the paper's transformation and manual check are not available).\n  - Hemodynamic correction (Methods, Hemodynamic correction, \"a linear regression of the\n    reflectance\", after Valley et al.) assumed to be the per-pixel regression of the fluorescence on\n    the green and red reflectance with an intercept, the fluorescence divided by the fit; the umIT\n    code the paper used is not in its repository.\n  - Filters (Methods, Normalization and filtering; Hemodynamic calculations; 3 Hz, 1 Hz and 0.08 Hz\n    low-pass) assumed to be 4th-order Butterworth applied forwards and backwards; the paper gives\n    no type or order.\n  - HbO and HbR by the modified Beer-Lambert law (Methods, Hemodynamic calculations) with Prahl's\n    extinction coefficients at 535 and 620 nm and assumed pathlengths of 0.04 and 0.4 cm; the paper\n    gives neither. The notebook shows pathlength ratios from 1 to 20.\n  - Brain mask drawn from the mean fluorescence (above 30% of its 99th percentile, unsaturated, lit\n    in the moved red image, eroded); the paper's mask is not in the dandiset.\n  - Every second pixel in each dimension is analysed (256 x 256 grid), to fit the memory and time\n    of the run; the closing and opening of the event maps act on that grid.\n  - The movement mask is the file's binary series as it is; the raw treadmill signal and the\n    paper's threshold cannot be applied.\n- claim: fig2b-hbo-delay-1s\n  outcome: reproduced\n  notebook: reproduce_bakker_2025.ipynb\n  output: claim:fig2b-hbo-delay-1s\n  assumed: true\n  measured: 1.0\n  notes: In M32 the HbO delay is 1.000 s and the HbT delay 0.867 s, both within 0.75 to 1.25 s, and\n    HbR falls from +0.894 uM at the GCaMP peak to a minimum of -1.575 uM at +1.47 s. With one Sham\n    mouse the three readings of the group value are the same number. M34 gives 0.933 s (HbO) and\n    0.733 s (HbT). The delays depend on the ratio of the assumed pathlengths. In M32, ratios\n    L620/L535 of 5, 10 and 20 give HbO 1.133, 1.000 and 0.933 s and HbT 0.800, 0.867 and 0.867 s,\n    within the tolerance; ratios of 1 and 2 give HbO 1.400 and 1.333 s and HbT 0.667 and 0.733 s,\n    outside it. Pathlengths at 620 nm several times those at 535 nm are what light absorption in\n    tissue implies, so the main ratio of 10 is the assumption adopted. Without the hemodynamic\n    correction the HbO delay is 1.000 s.\n  deviations:\n  - The same reconstruction of the preprocessing as for fig2-nvc-present-rest (coregistration by\n    translation, assumed form of the hemodynamic correction, assumed filters, assumed pathlengths,\n    mask drawn here, every second pixel); the outcome rests on the pathlength assumption.\n  - One Sham mouse of 17.\n- claim: fig2-back-to-baseline-5s\n  outcome: reproduced\n  notebook: reproduce_bakker_2025.ipynb\n  output: claim:fig2-back-to-baseline-5s\n  assumed: true\n  notes: At +5 s the GCaMP, HbO and HbR curves of M32 are at 0.012, 0.075 and 0.180 of their largest\n    absolute deviation within 0 to 5 s, all below 0.25 (M34 0.066, 0.117 and 0.068). All three stay\n    below 25% from +4.47 s on (M34 +3.93 s), and below 10% only from +8.40 s (M34 +5.93 s).\n  deviations:\n  - The same reconstruction of the preprocessing as for fig2-nvc-present-rest.\n  - One Sham mouse of 17.\n- claim: fig2a-gcamp-dip-and-undershoot\n  outcome: reproduced\n  notebook: reproduce_bakker_2025.ipynb\n  output: claim:fig2a-gcamp-dip-and-undershoot\n  assumed: true\n  notes: In M32 the GCaMP curve falls to -0.0101 at -1.40 s before its peak of +0.0589 at +0.07 s,\n    and to -0.0200 at +1.67 s after it, both below the reference (mean over -5 to -3 s) of -0.0023\n    and below 0 (the variant). M34 shows both (-0.0072 and -0.0130 against -0.0018), so 2 of 2 mice\n    show the dip and the undershoot. Without the hemodynamic correction both mice show them too.\n  deviations:\n  - The same reconstruction of the GCaMP preprocessing as for fig2-nvc-present-rest (assumed form\n    of the hemodynamic correction and filters, mask drawn here, every second pixel).\n  - One Sham mouse of 17.\n- claim: fig10-unfiltered-similar\n  outcome: reproduced\n  notebook: reproduce_bakker_2025.ipynb\n  output: claim:fig10-unfiltered-similar\n  assumed: true\n  notes: Events detected on the filtered corrected GCaMP; curves of the unfiltered signals (divided\n    by their 0.08 Hz low-pass, without the 3 Hz or 1 Hz low-pass). In M32 the unfiltered GCaMP\n    shows the dip (-0.0102 at -1.33 s) and the undershoot (-0.0201 at +1.73 s) below the reference\n    (-0.0023), unfiltered HbO peaks at +1.07 s after the GCaMP peak at +0.07 s, and filtered and\n    unfiltered curves correlate at 1.000 (GCaMP), 0.999 (HbO) and 1.000 (HbR). M34 gives the same,\n    with correlations of 0.998 or more. Averaged over many events and pixels the low-pass filters\n    change the curves little, so the correlation threshold of 0.8 is easily met.\n  deviations:\n  - The paper's unfiltered fluorescence (fluo_nofilt) is not in the dandiset; here it is the\n    corrected fluorescence divided by its 0.08 Hz low-pass, and the unfiltered HbO and HbR are\n    computed from the reflectance divided by its 0.08 Hz low-pass. Keeping the slow normalisation\n    is a choice made here; the paper does not say whether its unfiltered data were normalised.\n  - The same reconstruction of the preprocessing as for fig2-nvc-present-rest.\n  - One Sham mouse of 17.\n- claim: fig4b-hbo-detected-curves\n  outcome: reproduced\n  notebook: reproduce_bakker_2025.ipynb\n  output: claim:fig4b-hbo-detected-curves\n  assumed: true\n  notes: Locked to HbO events, the HbO peak of M32 is 8.77 uM (3.82 uM locked to GCaMP events) and the\n    GCaMP peak 0.0329 (0.0589). HbO at the GCaMP peak, at -0.60 s, is +1.11 uM against -1.27 uM 2 s\n    earlier. M34 gives 4.52 against 2.24 uM, 0.0306 against 0.0451, and +0.95 against -0.57 uM.\n  deviations:\n  - The same reconstruction of the preprocessing as for fig2-nvc-present-rest.\n  - One Sham mouse of 17.\n- claim: fig8cd-detection-matches\n  outcome: not_reproduced\n  notebook: reproduce_bakker_2025.ipynb\n  output: claim:fig8cd-detection-matches\n  assumed: true\n  measured:\n  - 63.3\n  - 57.9\n  - 68.7\n  - 31.1\n  - 10.8\n  - 32.4\n  notes: HbO events preceded by a GCaMP event within 2 s, all 63.3% (paper 50.5, tolerance 5.05),\n    Sham M32 57.9% (49.6), CaCl M34 68.7% (51.5). GCaMP events followed by an HbO event within 2\n    s, all 31.1% (paper 10.8, tolerance 1.08), Sham 29.7% (10.6), CaCl 32.4% (11.1). Without the\n    closing and opening, 58.2, 54.1 and 62.2%, and 26.2, 25.4 and 27.1%. With equal pathlengths,\n    63.1, 61.9 and 64.3%, and 36.7, 35.8 and 37.7%. The \"followed\" fraction is about three times\n    the paper's under every variant. Each group is one mouse. The random baselines of\n    fig8ef-random-matches suggest the difference lies in how often HbO events occur (about twice\n    the rate the paper's numbers imply), with the GCaMP event rate near the paper's in the Sham\n    mouse.\n  deviations:\n  - The same reconstruction of the preprocessing as for fig2-nvc-present-rest; HbO events depend on\n    the assumed filters, coefficients and pathlengths, which the paper does not give.\n  - One mouse per group (the paper has 17 Sham and 14 or 15 CaCl).\n  - The closing and opening act on a grid of every second pixel; a variant without them is shown.\n- claim: fig8ef-random-matches\n  outcome: not_reproduced\n  notebook: reproduce_bakker_2025.ipynb\n  output: claim:fig8ef-random-matches\n  assumed: true\n  measured:\n  - 9.88\n  - 10.67\n  - 9.09\n  - 23.15\n  - 25.39\n  - 20.9\n  notes: Under the claim's seed (mean of 10 draws), random GCaMP timepoints are followed by an HbO\n    event in 9.88% (all; paper 5.1, tolerance 0.51), 10.67% (Sham; 5.2) and 9.09% (CaCl; 5.0), and\n    random HbO timepoints are preceded by a GCaMP event in 23.15% (all; 25.8, tolerance 2.58, just\n    outside), 25.39% (Sham; 25.7, within) and 20.90% (CaCl; 26.0, outside). One of six values is\n    within tolerance. Both random \"all\" values are below the observed ones (9.88 against 31.1%,\n    23.15 against 63.3%), as the claim says. Over the seed and the seed plus 1000 to 4000, the \"all\"\n    values range over 9.87 to 9.88% and 23.13 to 23.17%; the ten draws under the claim's seed span\n    10.64 to 10.71% and 25.30 to 25.49% in M32. The random \"preceded\" value depends only on the\n    GCaMP event rate and is near the paper's in the Sham mouse; the random \"followed\" value depends\n    only on the HbO event rate and is about twice the paper's.\n  deviations:\n  - The same reconstruction of the preprocessing as for fig2-nvc-present-rest.\n  - One mouse per group.\n- claim: fig8ab-gcamp-more-events\n  outcome: not_reproduced\n  notebook: reproduce_bakker_2025.ipynb\n  output: claim:fig8ab-gcamp-more-events\n  assumed: true\n  measured: 2.57\n  notes: GCaMP onsets outnumber HbO onsets 2.63 times in M32 (1877113 against 714571 over the kept\n    grid pixels) and 2.48 times in M34 (1115662 against 450120). Reading (a), the ratio of the mean\n    counts over both mice, is 2.57; (b) 2.55; (c) 2.55; Sham only 2.63 under every reading (paper\n    about 10, tolerance 2.5). Without the closing and opening the ratio is 2.86 to 2.88, and with\n    equal pathlengths 1.89 to 1.92.\n  deviations:\n  - The same reconstruction of the preprocessing as for fig2-nvc-present-rest.\n  - Counts are over every second pixel in each dimension; the ratio does not depend on that\n    sampling, but the closing and opening act on that grid (variant without them shown).\n  - Two mice.\n- claim: table1-nvc-differs-between-areas\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The test is a repeated-measures ANOVA or Friedman test over 17 Sham mice and 8 atlas ROIs.\n    The dandiset holds one Sham mouse, so no test across mice can be run, and it holds no atlas\n    fit, bregma or lambda, or ROI masks to define the 8 areas (also metadata_insufficient).\n- claim: fig3c-gcamp-right-higher-than-left\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on table1-nvc-differs-between-areas; the post hoc tests need 17 Sham mice and the\n    atlas ROIs, and the dandiset holds one Sham mouse and no atlas.\n- claim: fig3c-motor-lowest-gcamp-peak\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on table1-nvc-differs-between-areas; one Sham mouse and no atlas ROIs in the\n    dandiset.\n- claim: fig3c-hbo-sensory-visual-higher\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on table1-nvc-differs-between-areas; one Sham mouse and no atlas ROIs in the\n    dandiset.\n- claim: fig3c-hbr-retrosplenial-highest\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on table1-nvc-differs-between-areas; one Sham mouse and no atlas ROIs in the\n    dandiset.\n- claim: fig3c-no-hemisphere-difference-hemodynamics\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The paper's test is the post hoc of a repeated-measures test over 17 Sham mice and the\n    atlas ROIs; one Sham mouse and no atlas ROIs in the dandiset. The left and right hemispheres\n    are also not identified in the files (no statement of the left-right flip).\n- claim: fig3c-delay-retrosplenial-longest\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on table1-nvc-differs-between-areas; one Sham mouse and no atlas ROIs in the\n    dandiset.\n- claim: fig3c-strength-homotopic-differences\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on table1-nvc-differs-between-areas; one Sham mouse and no atlas ROIs in the\n    dandiset.\n- claim: fig9-ultrasound-diameter-change\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The ultrasound M-mode recordings of 7 CaCl and 6 Sham mice are not in the dandiset, which\n    holds only optical imaging and a movement series, and the paper names no other deposit.\n- claim: table2-nvc-no-group-difference\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The test compares 14 CaCl and 17 Sham mice over acquisitions A1 to A3. The dandiset holds\n    one mouse per group at A1 only.\n- claim: fig11-nvc-no-group-difference-areas\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on table2-nvc-no-group-difference; it also needs the atlas ROIs, which the dandiset\n    does not hold.\n- claim: fig6a-rsn-homotopic-retrosplenial-visual\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: Seeds are 3 x 3 pixels at the centroids of the 8 atlas ROIs, which the paper fits on bregma\n    and lambda. The files hold no atlas fit, bregma or lambda position, ROI or seed, and do not say\n    whether the images were flipped left to right, so the seeds cannot be placed. The image data of\n    one mouse per group at A1 are there.\n- claim: fig6a-hbr-higher-connectivity\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: The same seeds as fig6a-rsn-homotopic-retrosplenial-visual are needed; the files hold no\n    atlas fit, bregma, lambda or seed positions.\n- claim: fig6a-sensory-motor-gcamp-stronger\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: The same seeds as fig6a-rsn-homotopic-retrosplenial-visual are needed; the files hold no\n    atlas fit, bregma, lambda or seed positions.\n- claim: table4-rsn-stable-over-time\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The Friedman test over A1 to A3 needs the second and third acquisitions, which the dandiset\n    does not hold; the seeds cannot be placed either (no atlas).\n- claim: table3-rsn-no-group-difference\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The Mann-Whitney tests compare groups of 14 to 17 mice at A1 to A3; the dandiset holds one\n    mouse per group at A1, and no atlas to place the seeds.\n- claim: fig13-gsr-same-conclusion\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on table3-rsn-no-group-difference and table4-rsn-stable-over-time, both blocked\n    for missing mice and acquisitions.\n- claim: fig7-movement-no-group-difference\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The Kruskal-Wallis tests compare 15 CaCl and 17 Sham mice at A1 to A3. The dandiset holds\n    one mouse per group at A1. The file's movement mask marks 507 frames in M32 (Sham) and 959 in\n    M34 (CaCl); the raw treadmill signal is not there, so the paper's threshold could not be applied\n    either.\nfindings:\n- kind: data_missing\n  about: data\n  severity: major\n  statement: The dandiset holds 2 of the paper's 34 mice (M32 Sham and M34 CaCl), each at the first\n    of three acquisitions only, as raw frames. Acquisitions A2 and A3, the other mice, the ultrasound\n    recordings, and the processed signals the analyses use (corrected dF/F, HbO, HbR) are not\n    there, so 18 of the 27 claims cannot be tested and the others rest on one mouse per group.\n  notebook: reproduce_bakker_2025.ipynb\n  output: finding-two-mice-one-acquisition\n- kind: metadata_insufficient\n  about: data\n  severity: major\n  statement: The red reflectance frames (camera 2) are not coregistered with the GCaMP and green\n    frames (camera 1). They are offset by 35 columns and 2 rows in M32 and 42 columns and 4 rows in\n    M34, with residual offsets of a few pixels across the image after a translation, and nothing in\n    the files says so. HbO and HbR computed per pixel from the files as they are would combine\n    green and red light from different points of the cortex.\n  notebook: reproduce_bakker_2025.ipynb\n  output: finding-red-camera-offset\n- kind: metadata_insufficient\n  about: data\n  severity: major\n  statement: The files hold no atlas fit, bregma or lambda position, ROI, seed or brain mask, and\n    do not say whether the images were flipped left to right as the Methods describe. The area\n    comparisons and the resting state networks, which use the 8 atlas ROIs and seeds at their\n    centroids, cannot be computed, and left and right cannot be told apart.\n  notebook: reproduce_bakker_2025.ipynb\n  output: finding-no-atlas\n- kind: metadata_error\n  about: data\n  severity: minor\n  statement: The movement series is a binary mask (1 no movement, 0 movement, as the processing\n    module's description says) stored as a SpatialSeries of positions in meters. Its periods of\n    movement are 35 frames or longer, which suggests the 1 s padding is already applied, and every\n    frame from 9000 on is marked as moved; neither is documented, and the raw treadmill signal is\n    not included.\n  notebook: reproduce_bakker_2025.ipynb\n  output: finding-movement-binary\n- kind: metadata_error\n  about: data\n  severity: minor\n  statement: The GCaMP series (described as fluo_567) gives an emission wavelength of 567 nm; the\n    Methods give the GCaMP emission as about 515 nm, captured by camera 1 behind a 496 nm long-pass\n    filter.\n  notebook: reproduce_bakker_2025.ipynb\n  output: finding-gcamp-emission\n- kind: methods_unavailable\n  statement: The paper does not give the parameters of its modified Beer-Lambert computation (the\n    extinction coefficients or LED spectra and the pathlengths at 535 and 620 nm), the exact form\n    of the hemodynamic correction after Valley et al., or the type and order of its filters; these\n    run in Labeo's umIT package, which is not in the paper's repository. The delay of\n    fig2b-hbo-delay-1s depends on the ratio of the pathlengths (1.000 s at a ratio of 10, 1.400 s\n    at 1), and the event counts of Figure 8 on the hemoglobin signal. Question for the authors,\n    which coefficients, pathlengths, correction and filters did the pipeline use?\ninputs: []\n"
}
```

```
File created successfully at: attempts/bakker-2025-02.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python - <<'EOF'
p="attempts/bakker-2025-02.yaml"; s=open(p).read()
s=s.replace("  - 31.1\n  - 10.8\n  - 32.4","  - 31.1\n  - 29.7\n  - 32.4")
open(p,"w").write(s)
import yaml; d=yaml.safe_load(open(p)); print(len(d["outcomes"]))
EOF
grep -n "[a-z]: [a-zA-Z0-9]" attempts/bakker-2025-02.yaml | grep -v "^[0-9]*:\s*\(- \)\?[a-z_]*: " | head
```

```
27
```

**Agent**

Now the README, then the clean run.

**Agent calls Write**

```json
{
 "file_path": "entries/bakker-2025/README.md",
 "content": "# Bakker, Lesage, Vanni et al. (2025) from dandiset 001210\n\nTests the findings of [Bakker et al. (2025)](https://doi.org/10.1117/1.nph.12.s1.s14606) that can\nbe tested on [DANDI:001210](https://dandiarchive.org/dandiset/001210/0.241111.1757), which holds the\nraw GCaMP and intrinsic optical imaging of two mice, one Sham (M32) and one CaCl (M34), at the\nfirst of the paper's three acquisitions. The paper analysed 34 mice.\n\n| Claim | Outcome |\n|---|---|\n| Neurovascular coupling is present at rest in the whole-brain average | Reproduced (one Sham mouse) |\n| HbO and HbT follow GCaMP with a delay of about 1 s, HbR inversely | Reproduced (one Sham mouse) |\n| The signals are back around baseline within 5 s | Reproduced (one Sham mouse) |\n| GCaMP dips before its peak and undershoots after it | Reproduced (one Sham mouse) |\n| Unfiltered data give similar curves | Reproduced (one Sham mouse) |\n| Around HbO events the hemodynamic response is larger and the GCaMP response smaller | Reproduced (one Sham mouse) |\n| Matches of HbO and GCaMP events within 2 s (50.5% and 10.8%) | Not reproduced |\n| Matches with randomly timed events (5.1% and 25.8%) | Not reproduced |\n| GCaMP crosses the threshold about 10 times more often than HbO | Not reproduced |\n| Differences between brain areas (Table 1 and seven Figure 3C claims) | Blocked: data missing |\n| Ultrasound diameter change | Blocked: data missing |\n| No group difference in NVC (Table 2, Figure 11) | Blocked: data missing |\n| Resting state network patterns (three Figure 6A claims) | Blocked: metadata insufficient |\n| No group or time difference in networks, also after GSR | Blocked: data missing |\n| No group difference in movement | Blocked: data missing |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning\nand the differences from the paper's method.\n\nEvery outcome rests on assumptions. The dandiset holds raw frames, so the coregistration of the two\ncameras, the hemodynamic correction, the filters, the conversion to HbO and HbR and the brain mask\nare rebuilt from the Methods, with the details the paper does not give (coefficients, pathlengths,\nfilter order, the form of the correction) assumed and stated in `nvc.py`. The HbO delay depends on\nthe assumed ratio of pathlengths. The Figure 8 event counts give about 2.6 GCaMP events per HbO\nevent where the paper has about 10, under every variant tried.\n\nChecks made on the data (in the notebook's data check): the files' metadata against the Methods\n(rate, image size, groups, wavelengths); units and ranges of the computed signals; one clock for\nthe movement series and both cameras (GCaMP rises after movement starts, against shifted labels;\nHbR lags GCaMP); no recording deposited twice. Problems found: only 2 of 34 mice and one acquisition\nare deposited; the red camera is not coregistered with the other (35 to 42 columns apart); there is\nno atlas, ROI or brain mask; the movement mask is stored as a position in meters; the GCaMP emission\nwavelength is given as 567 nm.\n\nThe attempt record, with the reasons and the differences from the paper's method, is\n[`attempts/bakker-2025-02.yaml`](../../attempts/bakker-2025-02.yaml).\n\n- `reproduce_bakker_2025.ipynb`: the analysis. It takes about 17 minutes, most of it streaming the\n  six files of about 9.4 GB each and processing them on every second pixel.\n- `nvc.py`: reading the image series by rows from the archive, coregistration, the brain mask, the\n  corrected GCaMP dF/F, HbO and HbR, the outlier exclusions, event detection, event-locked curves\n  and event matching. Other notebooks on this dandiset can import it.\n"
}
```

```
File created successfully at: entries/bakker-2025/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u && time python tools/entry.py all entries/bakker-2025 2>&1 | tail -15
```

```
Sun Dec 13 21:25:43 UTC 2026
Installed kernelspec registry-bakker-2025 in executed/bakker-2025/.venv/share/jupyter/kernels/registry-bakker-2025
0 error(s)
pass  reproduce_bakker_2025.ipynb  (1008 s)

real	16m54.881s
user	11m4.244s
sys	4m29.816s
```

**Agent**

Clean run passed. Checking that the executed outputs match the conclusions.

**Agent calls Bash**

```bash
cd  python -c "
import json; nb=json.load(open('executed/bakker-2025/reproduce_bakker_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    t=c['metadata'].get('tags') or []
    if not any(x.startswith('claim') or x.startswith('finding') for x in t) and i not in (8,): continue
    txt=''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
    print('---',t); print(txt[:2500])
" | grep -v "^   plotted"
```

```
--- ['sanity']
M32: 3 movement starts inside the edges; GCaMP 1 to 5 s after minus 5 s before: 0.0171 dF/F; labels shifted at random (200 shifts): median -0.0006, 95th percentile 0.0053; fraction of shifts >= true 0.000
   cross-correlation of brain-mean GCaMP and HbR: most negative -0.523 at HbR lagging by 1.40 s
M34: 7 movement starts inside the edges; GCaMP 1 to 5 s after minus 5 s before: 0.0247 dF/F; labels shifted at random (200 shifts): median -0.0001, 95th percentile 0.0066; fraction of shifts >= true 0.000
   cross-correlation of brain-mean GCaMP and HbR: most negative -0.611 at HbR lagging by 1.20 s

--- ['finding-two-mice-one-acquisition']
subjects, groups and acquisitions in the files: [('M32', 'Sham', 'A1'), ('M34', 'CaCl', 'A1')]
paper (claims file): 34 mice, CaCl n = 15 and Sham n = 17 analysed, acquisitions A1, A2, A3; ultrasound on 7 CaCl and 6 Sham

--- ['finding-red-camera-offset']
M32: translation of red onto green (-2, -35) pixels (rows, cols); edge correlation unmoved 0.196, moved 0.341
   residual translation in the 160-pixel block at (96, 100): (-4, -8)
   residual translation in the 160-pixel block at (96, 250): (-4, -3)
   residual translation in the 160-pixel block at (256, 100): (-3, -8)
   residual translation in the 160-pixel block at (256, 250): (-3, -1)
M34: translation of red onto green (-4, -42) pixels (rows, cols); edge correlation unmoved 0.198, moved 0.565
   residual translation in the 160-pixel block at (96, 100): (-2, -1)
   residual translation in the 160-pixel block at (96, 250): (-4, 4)
   residual translation in the 160-pixel block at (256, 100): (0, 0)
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py handover entries/bakker-2025 2>&1 | tail -5; python tools/entry.py check entries/bakker-2025 2>&1 | tail -3; ls executed/bakker-2025/handover; date -u
```

```
wrote executed/bakker-2025/handover
0 error(s)
bakker-2025.yaml
nvc.py
reproduce_bakker_2025.ipynb
Sun Dec 13 21:43:11 UTC 2026
```

**Agent calls Bash**

```bash
cd  ls -a entries/bakker-2025; rm -rf entries/bakker-2025/__pycache__; python tools/entry.py check entries/bakker-2025 2>&1 | tail -1
```

```
.
..
.claude
README.md
__pycache__
entry.yaml
nvc.py
reproduce_bakker_2025.ipynb
requirements.in
requirements.lock.txt
0 error(s)
```

**Agent calls Bash**

```bash
cd  ls -la entries/bakker-2025/.claude; find entries/bakker-2025/.claude | head
```

```
total 12
drwxr-xr-x 3 runner runner 4096 Dec 13 20:42 .
drwxr-xr-x 3 runner runner 4096 Dec 13 21:43 ..
drwx------ 2 runner runner 4096 Dec 13 20:42 .cc-writes
entries/bakker-2025/.claude
entries/bakker-2025/.claude/.cc-writes
```

**Agent**

The entry is written at `entries/bakker-2025` and the record at `attempts/bakker-2025-02.yaml`. `entry.py all` passed with 0 errors and a clean run of 1008 s, and the handover is built. I did not come across any earlier attempt's results.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| fig2-nvc-present-rest | reproduced (one Sham mouse; assumed) |
| fig2b-hbo-delay-1s | reproduced (HbO 1.000 s, HbT 0.867 s; assumed) |
| fig2-back-to-baseline-5s | reproduced (assumed) |
| fig2a-gcamp-dip-and-undershoot | reproduced (assumed) |
| fig10-unfiltered-similar | reproduced (assumed) |
| fig4b-hbo-detected-curves | reproduced (assumed) |
| fig8cd-detection-matches | not reproduced (63.3% / 31.1% vs 50.5% / 10.8%; assumed) |
| fig8ef-random-matches | not reproduced (1 of 6 values within tolerance; assumed) |
| fig8ab-gcamp-more-events | not reproduced (ratio 2.55 to 2.63 vs about 10; assumed) |
| table1 and the 7 fig3c claims, fig9, table2, fig11, table3, table4, fig13, fig7 | blocked: data_missing |
| the 3 fig6a claims | blocked: metadata_insufficient |

That is 6 reproduced, 3 not reproduced and 18 blocked.

**2. Dataset, assumptions, questions**
- **What the dandiset holds:** version 0.241111.1757 is the only published one, and the draft has the same assets. It contains 2 of the paper's 34 mice (M32 Sham, M34 CaCl), at acquisition A1 only. The files are raw frames: GCaMP, green and red reflectance, plus a binary movement series. There is no A2 or A3, no ultrasound, no atlas, ROI or brain mask, and no dF/F, HbO or HbR.
- **Findings recorded:**
  - data missing (major).
  - The red camera is not coregistered with the other camera; the offset is 35 to 42 columns, with a residual of a few pixels after a translation (major).
  - No atlas, bregma, ROI, mask or left-right flip statement (major).
  - The movement mask is stored as a position in "meters", appears to be already padded, and marks every frame from 9000 on as moved (minor).
  - The GCaMP emission is given as 567 nm where the paper says about 515 nm (minor).
- **Checks that passed:** the clock check (GCaMP rises after movement starts, compared with shifted labels; HbR lags GCaMP by 1.2 to 1.4 s) and the duplicate check.
- **Assumptions:** I rebuilt the whole preprocessing from the Methods. Choices the paper leaves open:
  - coregistration by translation only;
  - the hemodynamic correction as a per-pixel regression on green and red, with the fluorescence divided by the fit;
  - 4th-order zero-phase Butterworth filters;
  - Prahl extinction coefficients at the two LED wavelengths;
  - pathlengths assumed at 0.04 and 0.4 cm;
  - a brain mask drawn from the mean fluorescence;
  - analysis on every second pixel in each dimension.
- **Effect of the pathlength assumption:** the HbO delay holds for pathlength ratios of 5 to 20 and falls outside tolerance at ratios of 1 and 2. The Figure 8 results fail under every variant tried. The random baselines point to HbO events about twice as frequent as the paper's numbers imply.
- **Question for the paper's authors** (recorded as a methods_unavailable finding): which coefficients, pathlengths, correction form and filters did the umIT pipeline use?
- **Questions to a reader:** none.

**3. Where the protocol was unclear or did not fit**
1. The dandiset holds raw data, so the whole preprocessing had to be rebuilt from the Methods. The protocol does not say how much reconstruction is acceptable before a claim should count as `methods_underspecified`. I tested the claims, marked every outcome `assumed: true`, and showed variants.
2. Group claims tested on n = 1 per group ("every mouse", "group mean"). I tested them and stated "one Sham mouse" in each outcome.
3. Claims needing both missing mice and a missing atlas have two block reasons. I gave data_missing as the main one and named the other in the notes.
4. The fig8ef criterion asks for the mean of 10 draws, while the protocol asks for five seeds. I did both: 10 draws under each of the five seeds.
5. The 9.4 GB files are uncompressed and stored rows × columns × frames, so reading them through h5py/remfile was slow. I read rows with parallel byte-range requests to the archive's S3 URL. This still streams and downloads nothing to disk, but it is not the `remfile` + `pynwb` route that docs/archives/dandi.md describes.

**4. Runtime and failures**
- The notebook takes about 17 min, with a peak of 7.4 GB.
- The work took about 1 h 25 min in total (20:20 to 21:45 UTC).
- Nothing failed in the final run. During development one singular regression came up, at pixels whose shifted red source fell outside the image. I fixed it by restricting the mask and adding a small ridge term.

## End of run

56 turns, 70 minutes, $5.03 at API prices, result: success.
