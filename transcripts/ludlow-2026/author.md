# ludlow-2026 · author · run 48552713631

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper | head -50
```

```
<persisted-output>
Output too large (50.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/40c08fbf-79da-4ac1-a09f-7cce6e32b39c/tool-results/bqh5yqtx2.txt

Preview (first 2KB):
Thu Dec 10 13:17:38 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/40c08fbf-79da-4ac1-a09f-7cce6e32b39c/tool-results/bqh5yqtx2.txt"
}
```

```
1	Thu Dec 10 13:17:38 UTC 2026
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
[... 880 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/ludlow-2026.yaml; ls -la paper/; cat papers/datasets/ludlow-2026.yaml; ls questions | grep ludlow; ls papers/author-notes | grep ludlow
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/40c08fbf-79da-4ac1-a09f-7cce6e32b39c/tool-results/brbqyrxv0.txt"
}
```

```
1	# Claims for Ludlow, Dhawan, Whitehead, Teoh, Ehrhardt, Cowan, Dickerson & Cohen (2026), "A
2	# multi-muscular, redundant strategy for free-flight roll stability", eLife, doi:10.7554/elife.112125,
3	# tested on DANDI:001851.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
5	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
6	#
7	# Text read. The eLife reviewed preprint, version 1 (eLife API, HTML flattened), in
8	# paper/10.7554-elife.112125.txt: eLife assessment and public reviews, main text, Methods and
9	# Materials, the legends of Figures 1 to 6 and of every figure supplement (Figure 1 supplements 1
10	# and 2, Figure 2 supplement 1, Figure 3 supplements 1 and 2, Figure 4 supplements 1 to 4), Data
11	# availability. There is no separate supplementary text. No PDF was supplied, so no figure could be
12	# read. What the extraction lost: the contents of Table 1 (fly stocks) and Table 2 (simulation
13	# constants), every equation (the PI controller, the quasi-steady force, lift and drag coefficients
14	# and torque), and all values printed only in figures (p-values, medians, the order of groups in
15	# Figures 1N-Q, 2J-K and their supplements). The text states no p-value. No claim here needs a
16	# number the text lacks except where noted; the quasi-steady claims take their constants from the
17	# code (below) because Table 2 was not read. The legends name the tests (Kruskal-Wallis with
18	# Bonferroni correction for Figures 1N-Q, 2J-K and their supplements) but the text gives no p-value
19	# or interval, so no claim carries a statistics entry; the tests are named in the criteria.
20	#
[... 456 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/dandi.md; ls entries/fouke-2025/; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 3000 README.md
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
[... 72 more lines not kept]
```

**Agent**

Survey the dandiset now.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://api.dandiarchive.org/api/dandisets/001851/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/001851/versions/" | python -m json.tool
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import requests, json, collections
V="0.260521.0237"
url=f"https://api.dandiarchive.org/api/dandisets/001851/versions/{V}/assets/?page_size=1000"
out=[]
while url:
    r=requests.get(url).json(); out+=r["results"]; url=r["next"]
json.dump(out,open("assets.json","w"))
print(len(out))
for a in out[:10]: print(a["path"], a["size"])
subs=collections.Counter(a["path"].split("/")[0] for a in out)
print(len(subs)); print(list(subs.items())[:40])
import numpy as np; s=np.array([a["size"] for a in out]); print(s.min(), np.median(s), s.max())
EOF
curl -s https://api.dandiarchive.org/api/dandisets/001851/versions/0.260521.0237/ | python -c "import json,sys; d=json.load(sys.stdin); print(d.get('description')); print(json.dumps(d.get('assetsSummary'),indent=1)); print(d.get('doi'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q -p 3.12 venv 2>&1 | tail -2; . venv/bin/activate && uv pip install -q requests h5py remfile pynwb numpy scipy pandas matplotlib 2>&1 | tail -2; python -c "import pynwb,remfile;print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import requests, json, collections
V="0.260521.0237"
url=f"https://api.dandiarchive.org/api/dandisets/001851/versions/{V}/assets/?page_size=1000"
out=[]
while url:
    r=requests.get(url).json(); out+=r["results"]; url=r["next"]
json.dump(out,open("assets.json","w"))
print(len(out))
for a in out[:10]: print(a["path"], a["size"])
subs=collections.Counter(a["path"].split("/")[0] for a in out)
print(len(subs)); print(sorted(subs.items(), key=lambda x:-x[1])[:10])
import numpy as np; s=np.array([a["size"] for a in out]); print(s.min(), np.median(s), s.max())
EOF
```

```
1663
sub-fly-02062021-008/sub-fly-02062021-008_ses-02062021-SS01062-UAS-GtACR1-1-008_behavior+image+ogen.nwb 310244
sub-fly-02062021-016/sub-fly-02062021-016_ses-02062021-SS01062-UAS-GtACR1-1-016_behavior+image+ogen.nwb 310250
sub-fly-02062021-008/sub-fly-02062021-008_ses-02062021-SS01062-UAS-GtACR1-1-008_behavior+image+ogen/064f5de0-1db0-4b42-a534-9019bdaed6f2_external_file_0.mp4 44303528
sub-fly-02062021-037/sub-fly-02062021-037_ses-02062021-SS01062-UAS-GtACR1-1-037_behavior+image+ogen.nwb 310425
sub-fly-02062021-016/sub-fly-02062021-016_ses-02062021-SS01062-UAS-GtACR1-1-016_behavior+image+ogen/166f8ae4-c1e4-48f5-ae53-8b9f717e2e92_external_file_0.mp4 39495349
sub-fly-02062021-037/sub-fly-02062021-037_ses-02062021-SS01062-UAS-GtACR1-1-037_behavior+image+ogen/a943f657-56a1-41fb-ac96-b9e7ab392ae2_external_file_0.mp4 39730215
sub-fly-02062021-039/sub-fly-02062021-039_ses-02062021-SS01062-UAS-GtACR1-1-039_behavior+image+ogen.nwb 310410
sub-fly-02062021-039/sub-fly-02062021-039_ses-02062021-SS01062-UAS-GtACR1-1-039_behavior+image+ogen/160f16ad-9214-4178-a0b0-6df2e21d8753_external_file_0.mp4 39780612
sub-fly-02062021-050/sub-fly-02062021-050_ses-02062021-SS01062-UAS-GtACR1-1-050_behavior+image+ogen.nwb 310280
sub-fly-02062021-050/sub-fly-02062021-050_ses-02062021-SS01062-UAS-GtACR1-1-050_behavior+image+ogen/b9fe995c-3b1d-4dad-84dd-716330ac2d2a_external_file_0.mp4 39898101
797
[('sub-fly-05112024-037', 3), ('sub-fly-06022024-003', 3), ('sub-fly-06022024-013', 3), ('sub-fly-06022024-029', 3), ('sub-fly-06022024-035', 3), ('sub-fly-06022024-040', 3), ('sub-fly-06042025-004', 3), ('sub-fly-06042025-014', 3), ('sub-fly-06042025-022', 3), ('sub-fly-08042025-003', 3)]
270592 310541.0 75880794
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import json, collections, re
out=json.load(open("assets.json"))
nwb=[a for a in out if a["path"].endswith(".nwb")]
print(len(nwb), len(out)-len(nwb))
c=collections.Counter()
for a in nwb:
    ses=a["path"].split("_ses-")[1].split("_")[0]
    m=re.match(r"(\d{8})-(.*)-(\d+)$", ses)
    c[m.group(2)]+=1
for k,v in sorted(c.items()): print(k,v)
EOF
```

```
866 797
SS010162-UAS-CsChrimson-1 310
SS01062-UAS-GtACR1-1 184
SS37246-UAS-CsChrimson-1 47
SS37246-UAS-GtACR1-1 63
SS41039-UAS-CsChrimson-1 62
SS41039-UAS-GtACR1-1 49
SS98650-UAS-GtACR1-1 151
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import json, h5py, remfile, pynwb, requests
out=json.load(open("assets.json"))
a=[a for a in out if a["path"].endswith(".nwb")][0]
url=f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"
s3=requests.head(url,allow_redirects=True).url
f=h5py.File(remfile.File(s3),"r")
def show(n,o):
    if isinstance(o,h5py.Dataset): print(n,o.shape,o.dtype, dict((k,(v if not hasattr(v,'shape') or v.size<5 else v.shape)) for k,v in o.attrs.items()))
    else: print(n+"/", dict(o.attrs))
f.visititems(show)
EOF
```

```
acquisition/ {}
acquisition/BodyOrientation/ {'namespace': 'core', 'neurodata_type': 'CompassDirection', 'object_id': 'c70026f1-5ef8-4965-b00d-149e4b5a1602'}
acquisition/BodyOrientation/SpatialSeriesBodyPitch/ {'comments': 'no comments', 'description': 'Body Pitch angle in the lab reference frame', 'namespace': 'core', 'neurodata_type': 'SpatialSeries', 'object_id': '436d5643-f43e-4426-b4dd-0c03c444b6cc'}
acquisition/BodyOrientation/SpatialSeriesBodyPitch/data (401,) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'degrees'}
acquisition/BodyOrientation/SpatialSeriesBodyPitch/reference_frame () object {}
acquisition/BodyOrientation/SpatialSeriesBodyPitch/timestamps (401,) float64 {'interval': np.int64(1), 'unit': 'seconds'}
acquisition/BodyOrientation/SpatialSeriesBodyRoll/ {'comments': 'no comments', 'description': 'Body Roll angle in the lab reference frame', 'namespace': 'core', 'neurodata_type': 'SpatialSeries', 'object_id': '952f5e2a-f38e-4556-bbff-9f151aafc366'}
acquisition/BodyOrientation/SpatialSeriesBodyRoll/data (401,) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'degrees'}
acquisition/BodyOrientation/SpatialSeriesBodyRoll/reference_frame () object {}
acquisition/BodyOrientation/SpatialSeriesBodyRoll/timestamps (401,) float64 {'interval': np.int64(1), 'unit': 'seconds'}
acquisition/BodyOrientation/SpatialSeriesBodyYaw/ {'comments': 'no comments', 'description': 'Body Yaw angle in the lab reference frame', 'namespace': 'core', 'neurodata_type': 'SpatialSeries', 'object_id': '009303be-02d6-4afd-90c8-0ae3550d1186'}
acquisition/BodyOrientation/SpatialSeriesBodyYaw/data (401,) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'degrees'}
acquisition/BodyOrientation/SpatialSeriesBodyYaw/reference_frame () object {}
acquisition/BodyOrientation/SpatialSeriesBodyYaw/timestamps (401,) float64 
[... 91 more lines not kept]
```

**Agent**

Each NWB file holds only 401 samples per angle. Checking timestamps and metadata.

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import json, h5py, remfile, requests, numpy as np
out=json.load(open("assets.json"))
a=[a for a in out if a["path"].endswith(".nwb")][0]
s3=requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=True).url
f=h5py.File(remfile.File(s3),"r")
for k in ["identifier","session_description","session_start_time","timestamps_reference_time","general/session_id","general/experimenter","general/keywords","general/subject/age","general/subject/description","general/subject/genotype","general/subject/sex","general/subject/strain","general/subject/subject_id","general/optogenetics/OptogeneticStimulusSite/description","general/optogenetics/OptogeneticStimulusSite/excitation_lambda","general/optogenetics/OptogeneticStimulusSite/location","acquisition/OptogeneticSeries/starting_time","acquisition/Video Expr_4_movie_008/external_file","acquisition/BodyOrientation/SpatialSeriesBodyPitch/reference_frame"]:
    print(k, f[k][()])
t=f["acquisition/BodyOrientation/SpatialSeriesBodyPitch/timestamps"][:]
print(t[:5], t[-5:], np.unique(np.round(np.diff(t),8)))
o=f["acquisition/OptogeneticSeries/data"][:]; print(np.unique(o), np.nonzero(o)[0][[0,-1]] if o.any() else None)
for n in ["BodyOrientation/SpatialSeriesBodyPitch","BodyOrientation/SpatialSeriesBodyRoll","BodyOrientation/SpatialSeriesBodyYaw","WingAngles/SpatialSeriesLeftWingStroke","WingAngles/SpatialSeriesLeftWingPitch","WingAngles/SpatialSeriesLeftWingDeviation","WingAngles/SpatialSeriesRightWingStroke"]:
    d=f["acquisition/"+n+"/data"][:]; print(n, np.nanmin(d), np.nanmax(d), np.isnan(d).sum())
print(f["acquisition/WingAngles/SpatialSeriesLeftWingStroke/data"][:60].round(1))
EOF
```

```
identifier b'e68bce11-b8f7-419f-8f97-f0e52e6f9dd0'
session_description b'Free flight optogenetics experiment using UAS-GtACR1 with SS01062 driver. Optogenetic stimulation applied at 1A intensity from 0.0ms to 0.05ms (duration: 0.05ms). High-speed video recording at 8000fps capturing wing and body kinematics during optogenetic manipulation.'
session_start_time b'2021-06-02T00:00:00-04:00'
timestamps_reference_time b'2021-06-02T00:00:00-04:00'
general/session_id b'02062021_SS01062_UAS-GtACR1_1_008'
general/experimenter [b'Leung, Abby' b'Cohen, Itai']
general/keywords [b'Free flight' b'Optogenetics' b'Wing kinematics' b'Body kinematics']
general/subject/age b'P3D/P5D'
general/subject/description b'Female fly, 3-5 days old post-eclosion'
general/subject/genotype b'SS01062/UAS-GtACR1'
general/subject/sex b'F'
general/subject/strain b'SS01062>UAS-UAS-GtACR1'
general/subject/subject_id b'fly_02062021_008'
general/optogenetics/OptogeneticStimulusSite/description b'Optogenetic stimulation site'
general/optogenetics/OptogeneticStimulusSite/excitation_lambda 625.0
general/optogenetics/OptogeneticStimulusSite/location b'TBD'
acquisition/OptogeneticSeries/starting_time 0.0
acquisition/Video Expr_4_movie_008/external_file [b'sub-fly-02062021-008_ses-02062021-SS01062-UAS-GtACR1-1-008_behavior+image+ogen/064f5de0-1db0-4b42-a534-9019bdaed6f2_external_file_0.mp4']
acquisition/BodyOrientation/SpatialSeriesBodyPitch/reference_frame b'lab-centered spherical coordinates'
[-0.01     -0.009875 -0.00975  -0.009625 -0.0095  ] [0.0395   0.039625 0.03975  0.039875 0.04    ] [0.000125]
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; wc -l paper/10.7554-elife.112125.txt; grep -n "^#\|^[A-Z][a-z ]*$" paper/10.7554-elife.112125.txt | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.112125.txt",
 "offset": 40,
 "limit": 300
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.112125.txt",
 "offset": 339,
 "limit": 160
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.112125.txt",
 "offset": 535,
 "limit": 260
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.112125.txt",
 "offset": 795,
 "limit": 190
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Files cover only t = -10 to 40 ms at 8 kHz, with no perturbation marker so far. Surveying all 866 NWB files (metadata and all series; they're small).

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > survey.py <<'EOF'
import json, h5py, remfile, requests, numpy as np, pickle, time
from concurrent.futures import ThreadPoolExecutor
out=json.load(open("assets.json"))
nwb=[a for a in out if a["path"].endswith(".nwb")]
S=["BodyOrientation/SpatialSeriesBodyPitch","BodyOrientation/SpatialSeriesBodyRoll","BodyOrientation/SpatialSeriesBodyYaw"]+[f"WingAngles/SpatialSeries{s}Wing{v}" for s in ["Left","Right"] for v in ["Stroke","Pitch","Deviation"]]
def load(a):
    for k in range(3):
        try:
            url=f"https://api.dandiarchive.org/api/dandisets/001851/versions/0.260521.0237/assets/{a['asset_id']}/download/"
            s3=requests.head(url,allow_redirects=True).url
            f=h5py.File(remfile.File(s3),"r")
            r={"path":a["path"]}
            for k2 in ["session_description","general/session_id","general/subject/genotype","general/subject/strain","general/subject/age","general/subject/description","general/subject/subject_id","general/optogenetics/OptogeneticStimulusSite/excitation_lambda","session_start_time","general/experimenter"]:
                r[k2]=f[k2][()] if k2 in f else None
            r["acq"]=list(f["acquisition"].keys())
            r["t"]=f[f"acquisition/{S[0]}/timestamps"][:]
            for s in S:
                r[s.split("SpatialSeries")[1]]=f[f"acquisition/{s}/data"][:]
                tt=f[f"acquisition/{s}/timestamps"][:]
                r.setdefault("tsame",True); r["tsame"]&= (len(tt)==len(r["t"]) and np.allclose(tt,r["t"]))
            r["opto"]=f["acquisition/OptogeneticSeries/data"][:]
            r["opto_t0"]=f["acquisition/OptogeneticSeries/starting_time"][()]
            r["opto_rate"]=f["acquisition/OptogeneticSeries/starting_time"].attrs["rate"]
            return r
        except Exception as e:
            err=e; time.sleep(2)
    return {"path":a["path"],"err":repr(err)}
t0=time.time()
with ThreadPoolExecutor(16) as ex: res=list(ex.map(load,nwb))
print(time.time()-t0)
pickle.dump(res,open("survey.pkl","wb"))
print(sum("err" in r for r in res))
EOF
python survey.py
```

```
453.9561870098114
0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import pickle, numpy as np, collections, re
res=pickle.load(open("survey.pkl","rb"))
c=collections.Counter()
for r in res:
    sd=r["session_description"].decode()
    sd=re.sub(r"\d","#",sd)
    c[(r["general/subject/genotype"], r["general/subject/strain"], r["general/optogenetics/OptogeneticStimulusSite/excitation_lambda"], sd[:200])]+=1
for k,v in c.items(): print(v,k,"\n")
c2=collections.Counter((len(r["t"]),round(r["t"][0],5),round(r["t"][-1],5),r["tsame"]) for r in res); print(c2)
c3=collections.Counter((tuple(np.unique(r["opto"]).round(4)),r["opto_t0"],r["opto_rate"]==r["opto_rate"]) for r in res); print(c3)
c4=collections.Counter(tuple(r["acq"]) for r in res if True); print(len(c4)); print([k for k in c4][:3])
print(collections.Counter(r["general/subject/age"] for r in res))
print(collections.Counter(tuple(r["general/experimenter"]) for r in res))
EOF
```

```
184 (b'SS01062/UAS-GtACR1', b'SS01062>UAS-UAS-GtACR1', np.float64(625.0), 'Free flight optogenetics experiment using UAS-GtACR# with SS##### driver. Optogenetic stimulation applied at #A intensity from #.#ms to #.##ms (duration: #.##ms). High-speed video recording at ####fps') 

62 (b'SS41039/UAS-CsChrimson', b'SS41039>UAS-UAS-CsChrimson', np.float64(625.0), 'Free flight optogenetics experiment using UAS-CsChrimson with SS##### driver. Optogenetic stimulation applied at #A intensity from #.#ms to #.##ms (duration: #.##ms). High-speed video recording at ###') 

151 (b'SS98650/UAS-GtACR1', b'SS98650>UAS-UAS-GtACR1', np.float64(625.0), 'Free flight optogenetics experiment using UAS-GtACR# with SS##### driver. Optogenetic stimulation applied at #A intensity from #.#ms to #.##ms (duration: #.##ms). High-speed video recording at ####fps') 

63 (b'SS37246/UAS-GtACR1', b'SS37246>UAS-UAS-GtACR1', np.float64(625.0), 'Free flight optogenetics experiment using UAS-GtACR# with SS##### driver. Optogenetic stimulation applied at #A intensity from #.#ms to #.##ms (duration: #.##ms). High-speed video recording at ####fps') 

49 (b'SS41039/UAS-GtACR1', b'SS41039>UAS-UAS-GtACR1', np.float64(625.0), 'Free flight optogenetics experiment using UAS-GtACR# with SS##### driver. Optogenetic stimulation applied at #A intensity from #.#ms to #.##ms (duration: #.##ms). High-speed video recording at ####fps') 

310 (b'SS010162/UAS-CsChrimson', b'SS010162>UAS-UAS-CsChrimson', np.float64(625.0), 'Free flight optogenetics experiment using UAS-CsChrimson with SS###### driver. Optogenetic stimulation applied at #A intensity from #.#ms to #.##ms (duration: #.##ms). High-speed video recording at ##') 

47 (b'SS37246/UAS-CsChrimson', b'SS37246>UAS-UAS-CsChrimson', np.float64(625.0), 'Free flight optogenetics experiment using UAS-CsChrimson with SS##### driver. Optogenetic stimulation applied at #A intensity from #.#ms to #.##ms (duration: #.##ms). High-speed video recording at ###') 

Counter({(401, np.
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import pickle, numpy as np, collections, re, hashlib
res=pickle.load(open("survey.pkl","rb"))
# duplicates by data hash
h=collections.defaultdict(list)
for r in res:
    key=hashlib.md5(np.concatenate([r[k] for k in ["BodyPitch","BodyRoll","LeftWingStroke","RightWingStroke"]]).round(6).tobytes()).hexdigest()
    h[key].append(r["path"].split("/")[1])
d=[v for v in h.values() if len(v)>1]
print("dup groups",len(d), sum(len(v) for v in d))
for v in d[:8]: print(v)
# partial overlap: same first 50 samples of roll
h2=collections.defaultdict(list)
for r in res:
    h2[np.round(r["BodyRoll"][:20],4).tobytes()].append(r["path"].split("/")[1])
print("dup by first roll samples", sum(len(v) for v in h2.values() if len(v)>1))
# subjects with multiple sessions
subs=collections.defaultdict(list)
for r in res: subs[r["path"].split("/")[0]].append(r["path"].split("/")[1])
m=[v for v in subs.values() if len(v)>1]; print(len(m)); print(m[:5])
# date-genotype groups
g=collections.Counter()
for r in res:
    sid=r["general/session_id"].decode(); g[(sid.split("_")[0], r["general/subject/genotype"].decode())]+=1
for k,v in sorted(g.items(), key=lambda x:(x[0][1],x[0][0])): print(k,v)
EOF
```

```
dup groups 69 138
['sub-fly-05112024-037_ses-05112024-SS37246-UAS-GtACR1-1-037_behavior+image+ogen.nwb', 'sub-fly-05112024-037_ses-05112024-SS41039-UAS-GtACR1-1-037_behavior+image+ogen.nwb']
['sub-fly-06022024-003_ses-06022024-SS37246-UAS-GtACR1-1-003_behavior+image+ogen.nwb', 'sub-fly-06022024-003_ses-06022024-SS41039-UAS-GtACR1-1-003_behavior+image+ogen.nwb']
['sub-fly-06022024-013_ses-06022024-SS37246-UAS-GtACR1-1-013_behavior+image+ogen.nwb', 'sub-fly-06022024-013_ses-06022024-SS41039-UAS-GtACR1-1-013_behavior+image+ogen.nwb']
['sub-fly-06022024-029_ses-06022024-SS37246-UAS-GtACR1-1-029_behavior+image+ogen.nwb', 'sub-fly-06022024-029_ses-06022024-SS41039-UAS-GtACR1-1-029_behavior+image+ogen.nwb']
['sub-fly-06022024-035_ses-06022024-SS37246-UAS-GtACR1-1-035_behavior+image+ogen.nwb', 'sub-fly-06022024-035_ses-06022024-SS41039-UAS-GtACR1-1-035_behavior+image+ogen.nwb']
['sub-fly-06022024-040_ses-06022024-SS37246-UAS-GtACR1-1-040_behavior+image+ogen.nwb', 'sub-fly-06022024-040_ses-06022024-SS41039-UAS-GtACR1-1-040_behavior+image+ogen.nwb']
['sub-fly-06042025-004_ses-06042025-SS37246-UAS-GtACR1-1-004_behavior+image+ogen.nwb', 'sub-fly-06042025-004_ses-06042025-SS41039-UAS-GtACR1-1-004_behavior+image+ogen.nwb']
['sub-fly-06042025-014_ses-06042025-SS37246-UAS-GtACR1-1-014_behavior+image+ogen.nwb', 'sub-fly-06042025-014_ses-06042025-SS41039-UAS-GtACR1-1-014_behavior+image+ogen.nwb']
dup by first roll samples 138
69
[['sub-fly-05112024-037_ses-05112024-SS37246-UAS-GtACR1-1-037_behavior+image+ogen.nwb', 'sub-fly-05112024-037_ses-05112024-SS41039-UAS-GtACR1-1-037_behavior+image+ogen.nwb'], ['sub-fly-06022024-003_ses-06022024-SS37246-UAS-GtACR1-1-003_behavior+image+ogen.nwb', 'sub-fly-06022024-003_ses-06022024-SS41039-UAS-GtACR1-1-003_behavior+image+ogen.nwb'], ['sub-fly-06022024-013_ses-06022024-SS37246-UAS-GtACR1-1-013_behavior+image+ogen.nwb', 'sub-fly-06022024-013_ses-06022024-SS41039-UAS-GtACR1-1-013_behavior+image+ogen.nwb'], ['sub-fly-06022024-029_ses-06022024-SS3724
[... 41 more lines not kept]
```

**Agent**

A major finding already: 69 recordings appear twice with identical traces. Checking which genotypes they pair, and detecting roll perturbations from the body roll.

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import pickle, numpy as np, collections
res=pickle.load(open("survey.pkl","rb"))
import hashlib
h=collections.defaultdict(list)
for r in res:
    key=hashlib.md5(np.concatenate([r[k] for k in ["BodyPitch","BodyRoll","LeftWingStroke","RightWingStroke"]]).round(6).tobytes()).hexdigest()
    h[key].append(r)
pairs=collections.Counter(tuple(sorted(x["general/subject/genotype"].decode() for x in v)) for v in h.values() if len(v)>1); print(pairs)
# CsChrimson 25072018 overlap check: correlate roll traces
A=[r for r in res if r["general/session_id"].decode().startswith("25072018")]
print(collections.Counter(r["general/subject/genotype"] for r in A))
ids=collections.defaultdict(list)
for r in A: ids[r["general/session_id"].decode().split("_")[-1]].append(r)
same=0
for k,v in ids.items():
    if len(v)==2:
        a,b=v; n=min(len(a["t"]),len(b["t"]))
        if np.allclose(a["BodyRoll"][:n],b["BodyRoll"][:n]): same+=1
print("25072018 shared movie numbers", sum(len(v)==2 for v in ids.values()), "identical", same)
# perturbation detection
def rate(r,var="BodyRoll"):
    t=r["t"]; x=r[var]; v=np.gradient(x,t)
    return t,v
rows=[]
for v in h.values():
    r=v[0]; t=r["t"]
    if t[-1]<0.03: continue
    x=r["BodyRoll"]
    pre=(t<0.012)&(t>=-0.01); post=(t>=0.015)&(t<=0.03)
    _,vr=rate(r); 
    rows.append((r["general/subject/genotype"].decode(), r["general/session_id"].decode().split("_")[0], np.abs(vr[pre]).max() if pre.any() else np.nan, np.abs(vr[post]).max(), np.ptp(x[post])))
import pandas as pd
df=pd.DataFrame(rows,columns=["g","date","pre","post","ptp"])
df["ratio"]=df.post/df.pre
pd.set_option("display.width",200)
print(df.groupby(["g","date"]).agg(n=("ratio","size"),ratio_med=("ratio","median"),post_med=("post","median"),pre_med=("pre","median"),ptp=("ptp","median")).round(1))
EOF
```

```
Exit code 1
Counter({('SS010162/UAS-CsChrimson', 'SS37246/UAS-CsChrimson'): 47, ('SS37246/UAS-GtACR1', 'SS41039/UAS-GtACR1'): 21, ('SS37246/UAS-GtACR1', 'SS98650/UAS-GtACR1'): 1})
Counter({b'SS010162/UAS-CsChrimson': 47, b'SS37246/UAS-CsChrimson': 47})
25072018 shared movie numbers 47 identical 47
Traceback (most recent call last):
  File "<stdin>", line 31, in <module>
  File "/tmp/claude-1001/venv/lib/python3.12/site-packages/numpy/_core/_methods.py", line 41, in _amax
    return umr_maximum(a, axis, None, out, keepdims, initial, where)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: zero-size array to reduction operation maximum which has no identity
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import pickle, numpy as np, collections, hashlib, pandas as pd
res=pickle.load(open("survey.pkl","rb"))
rows=[]
for r in res:
    t=r["t"]; x=r["BodyRoll"]
    pre=(t<0.012); post=(t>=0.015)&(t<=0.03)
    if pre.sum()<10 or post.sum()<10: continue
    vr=np.gradient(x,t)
    rows.append((r["general/subject/genotype"].decode(), r["general/session_id"].decode().split("_")[0], np.abs(vr[pre]).max(), np.abs(vr[post]).max(), np.ptp(x[post])))
df=pd.DataFrame(rows,columns=["g","date","pre","post","ptp"])
df["ratio"]=df.post/df.pre
pd.set_option("display.width",200); pd.set_option("display.max_rows",200)
print(df.groupby(["g","date"]).agg(n=("ratio","size"),ratio_med=("ratio","median"),post_med=("post","median"),pre_med=("pre","median"),ptp=("ptp","median")).round(1))
EOF
```

```
n  ratio_med  post_med  pre_med   ptp
g                       date                                             
SS010162/UAS-CsChrimson 19032024   16        0.9     633.0    797.6   4.9
                        21032024   52        0.9     739.1    869.8   4.8
                        22082019   66        0.8     598.5    697.3   5.0
                        23082021  124        1.0    1202.7   1110.8   7.4
                        25072018   46        1.3    1029.8    909.3   7.2
SS01062/UAS-GtACR1      02062021    9        7.8    4483.6    758.8  40.4
                        11042019  165        1.0     602.7    645.6   3.8
                        13042025    7        6.4    5853.0    868.9  45.5
                        30072021    1       10.5    4975.3    472.9  39.0
SS37246/UAS-CsChrimson  25072018   46        1.3    1029.8    909.3   7.2
SS37246/UAS-GtACR1      05112024    1        8.7    7397.9    847.4  67.7
                        06022024    5        4.6    4824.2   1376.3  33.6
                        06042025    3        7.2    6597.7    920.1  57.3
                        08042025    1        1.4    1556.5   1129.2   6.7
                        11042025    3        3.6    1849.2    593.4  21.5
                        12082021    2        3.9    4143.3   1446.3  29.9
                        15082024    4        1.6    2134.5   1454.4  20.0
                        16082021    2        6.4    3977.5    648.7  25.4
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && git clone -q https://github.com/itaicohengroup/Fly-Hull-Reconstruction fhr 2>&1 | tail -2; cd fhr && git checkout -q a201b11 && git log -1 --format='%H %cd' && ls; ls aerodynamics "controller fitting" 2>/dev/null
```

```
Thu Dec 10 13:27:30 UTC 2026
a201b11eff90a6f9eacfeb1241e4d769c2489472 Mon Aug 12 16:42:54 2024 -0400
3D viz
LICENSE.txt
README.md
aerodynamics
calc kinematics
camera calibration
cine file handling
controller fitting
core functions
hull_reconstruction_demo.gif
large pert
manual correction
params
path_setup.m
plotting
post processing
simulation
temp_sam_analysis.m
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fhr/aerodynamics && for f in defineQuasiSteadyParams.m quasiSteadyTorque.m quasiSteadyForceAll.m calcQuasiSteadyTerms.m getForceCoeffs.m getWingVecsFromAng.m calcWingTipVelocity.m calcWingRotVel.m predictForceAndTorque.m calcQuasiSteady.m; do echo "=== $f"; grep -v '^\s*%' "$f" | grep -v '^\s*$'; done
```

```
<persisted-output>
Output too large (35.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/40c08fbf-79da-4ac1-a09f-7cce6e32b39c/tool-results/bwv4idxgn.txt

Preview (first 2KB):
=== defineQuasiSteadyParams.m
function qs_params = defineQuasiSteadyParams(varargin)
defaults = {'span', 0.002125 , ...    % meters % was 0.0025
            'r22_S', .313 , ...     % unitless
            'r_hinge', 0.000219 } ;   % meters % was 0.0003 %0.000219
span = get_var('span', 'defaults', defaults, varargin{:}); 
r22_S = get_var('r22_S', 'defaults', defaults, varargin{:});
r_hinge = get_var('r_hinge', 'defaults', defaults, varargin{:});
g = 9.8 ; %m/s^2 
airDensity = 1.2041 ; %kg/m^3
fitType = 'smoothingspline' ; % 'cubicspline' | 'smoothingspline' (for alpha)
wingKinDiffType = 'fit' ; % how to perform differentiation
bodyVelSmoothWin = 51 ; % window size for smoothing body frame velocity
freq = 225 ; % 230 %Hz %was 250
omega = 2*pi*freq ; 
chord = .0007 ; %meters %.001
[... 26 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/40c08fbf-79da-4ac1-a09f-7cce6e32b39c/tool-results/bwv4idxgn.txt"
}
```

```
1	=== defineQuasiSteadyParams.m
2	function qs_params = defineQuasiSteadyParams(varargin)
3	defaults = {'span', 0.002125 , ...    % meters % was 0.0025
4	            'r22_S', .313 , ...     % unitless
5	            'r_hinge', 0.000219 } ;   % meters % was 0.0003 %0.000219
6	span = get_var('span', 'defaults', defaults, varargin{:}); 
7	r22_S = get_var('r22_S', 'defaults', defaults, varargin{:});
8	r_hinge = get_var('r_hinge', 'defaults', defaults, varargin{:});
9	g = 9.8 ; %m/s^2 
10	airDensity = 1.2041 ; %kg/m^3
11	fitType = 'smoothingspline' ; % 'cubicspline' | 'smoothingspline' (for alpha)
12	wingKinDiffType = 'fit' ; % how to perform differentiation
13	bodyVelSmoothWin = 51 ; % window size for smoothing body frame velocity
14	freq = 225 ; % 230 %Hz %was 250
15	omega = 2*pi*freq ; 
16	chord = .0007 ; %meters %.001
17	S = 2.023e-6 + span*1.748e-3 ; % meters^2, formula from (Fry, Sayaman, Dickinson, 2005)
18	r2_S = sqrt(r22_S) ; % non-dimensional radius of 2nd moment of wing area
19	r1_S = (r2_S/0.929).^(1/0.732) ; % non-dimensional radius of 1st moment of wing area
20	r12_S = r1_S.^2 ; % squared 1st moment of wing area
[... 923 more lines not kept]
```

**Agent**

Reading the remaining pieces of the code I need (rotation matrix, wing-angle smoothing, flip detection, controller fit).

**Agent calls Bash**

```bash
cd $TMPDIR/fhr && grep -rl "function.*eulerRotationMatrix\|function.*diffWingEulerAngles\|function.*smoothWingAngles\|function.*interpAngleNans" . ; for f in $(grep -rl "function.*eulerRotationMatrix\|function.*diffWingEulerAngles" .); do echo "=== $f"; grep -v '^\s*%' "$f" | grep -v '^\s*$' | head -80; done
```

```
./util/eulerRotationMatrix.m
./aerodynamics/interpAngleNans.m
=== ./util/eulerRotationMatrix.m
function M = eulerRotationMatrix(phiRad, thetaRad, psiRad)
thetaRad = - thetaRad ;
cph=cos(phiRad)    ; sph=sin(phiRad)   ;
cth=cos(thetaRad)  ; sth=sin(thetaRad) ;
cps=cos(psiRad)    ; sps=sin(psiRad)   ;
M = [cth*cph                    cth*sph         (-sth) ; ...
    (sps*sth*cph-cps*sph) (sps*sth*sph+cps*cph) cth*sps ; ...
    (cps*sth*cph+sps*sph) (cps*sth*sph-sps*cph) cth*cps ] ;
return
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd "$TMPDIR/fhr/controller fitting" && for f in setControllerFitParams.m getControllerKinData.m fitController_dt.m fitControllerGains.m; do echo "=== $f"; grep -v '^\s*%' "$f" | grep -v '^\s*$' | head -150; done
```

```
=== setControllerFitParams.m
function fit_params = setControllerFitParams(pulseTiming)
if ~exist('pulseTiming','var') || isempty(pulseTiming)
    pulseTiming = [0.0, 0.007] ; % in seconds
end
deltaT_min = 0.002 ; % in seconds
deltaT_max = 0.013 ;
deltaT_N = 100 ;
deltaT_minYaw = 0.002 ;
deltaT_NYaw = 200 ;
deltaT_maxYaw = 0.020 ;  % for yaw, delay time is much longer
K_i_guessRoll = 0.7 ; % unitless. from Beatus, 2015
K_p_guessRoll = 0.006 ; % seconds. from Beatus, 2015
deltaTGuessRoll = 0.0046 ; % sec. from Beatus, 2015
K_guessRoll   = 0.0 ; % deg. trying to avoid using this
K_i_guessPitch = 0.5 ; % unitless. from Whitehead, 2015
K_p_guessPitch = 0.008 ; % seconds. from Whitehead, 2015
K_guessPitch   = 0.0 ; % deg. trying to avoid using this
deltaTGuessPitch = 0.007 ; % sec. loosely from Whitehead, 2015 ( i think it was overestimated there)
K_i_guessYaw = 0.7 ;  % unitless
[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import pickle, numpy as np, collections
res=pickle.load(open("survey.pkl","rb"))
c=collections.defaultdict(list)
for r in res:
    v=[a for a in r["acq"] if a.startswith("Video")]
    e=v[0].split("_movie")[0] if v else "none"
    t=r["t"]; x=r["BodyRoll"]; post=(t>=0.015)&(t<=0.03)
    c[(r["general/subject/genotype"].decode(), r["general/session_id"].decode().split("_")[0], e)].append(round(np.ptp(x[post]),0) if post.sum()>5 else None)
for k,v in sorted(c.items()): print(k,len(v),sorted([x for x in v if x is not None])[:12])
EOF
```

```
Thu Dec 10 13:28:13 UTC 2026
('SS010162/UAS-CsChrimson', '19032024', 'Video Expr_108') 16 [np.float64(2.0), np.float64(2.0), np.float64(3.0), np.float64(4.0), np.float64(4.0), np.float64(4.0), np.float64(4.0), np.float64(5.0), np.float64(5.0), np.float64(5.0), np.float64(6.0), np.float64(7.0)]
('SS010162/UAS-CsChrimson', '21032024', 'Video Expr_109') 52 [np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(2.0), np.float64(2.0), np.float64(2.0), np.float64(2.0), np.float64(2.0), np.float64(2.0), np.float64(2.0), np.float64(2.0)]
('SS010162/UAS-CsChrimson', '22082019', 'Video Expr_46') 66 [np.float64(0.0), np.float64(0.0), np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(2.0), np.float64(2.0), np.float64(2.0)]
('SS010162/UAS-CsChrimson', '23082021', 'Video Expr_83') 129 [np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(2.0), np.float64(2.0), np.float64(2.0), np.float64(2.0), np.float64(2.0), np.float64(2.0), np.float64(2.0), np.float64(2.0)]
('SS010162/UAS-CsChrimson', '25072018', 'Video Expr_13') 47 [np.float64(0.0), np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(2.0), np.float64(2.0), np.float64(3.0), np.float64(3.0), np.float64(4.0), np.float64(4.0), np.float64(4.0), np.float64(4.0)]
('SS01062/UAS-GtACR1', '02062021', 'Video Expr_4') 9 [np.float64(21.0), np.float64(24.0), np.float64(26.0), np.float64(37.0), np.float64(40.0), np.float64(42.0), np.float64(51.0), np.float64(61.0), np.float64(70.0)]
('SS01062/UAS-GtACR1', '11042019', 'Video Expr_13') 9 [np.float64(1.0), np.float64(1.0), np.float64(2.0), np.float64(2.0), np.float64(2.0), np.float64(3.0), np.float64(4.0), np.float64(9.0), np.float64(16.0)]
('SS01062/UAS-GtACR1', '11042019', 'Video Expr_15') 17 [np.float64(0.0), np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(3.0), np.float64(3.0), np.float64(3.0), np.float64(3.0), np.float6
[... 37 more lines not kept]
```

**Agent**

Clock is 13:28 (21 min in). Plan settled; now checking wing-angle conventions in the data before writing the helper.

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import pickle, numpy as np
from scipy.signal import savgol_filter
res=pickle.load(open("survey.pkl","rb"))
r=[r for r in res if r["general/session_id"].decode().startswith("11042019")][3]
t=r["t"]
for side in ["Left","Right"]:
    ph=r[side+"WingStroke"]; ps=r[side+"WingPitch"]; dv=r[side+"WingDeviation"]
    a=np.abs(ph); d=np.gradient(a)
    fwd=d<0
    print(side, "pitch fwd sweep mean", ps[fwd].mean().round(1), "back sweep", ps[~fwd].mean().round(1), "dev", dv.mean().round(1), dv.min().round(1), dv.max().round(1))
    # smoothness: compare to SG
    print(" rough stroke", np.abs(ph-savgol_filter(ph,21,7)).mean().round(3), "pitch", np.abs(ps-savgol_filter(ps,11,5)).mean().round(3))
b=r["BodyRoll"]; print("roll rough", np.abs(np.diff(b,2)).mean())
print(r["BodyPitch"][:5], r["BodyYaw"][:5])
# NaN totals
print(sum(np.isnan(np.concatenate([r[k] for k in ["BodyRoll","LeftWingStroke","RightWingPitch"]])).sum() for r in res))
EOF
```

```
Left pitch fwd sweep mean 51.2 back sweep 135.3 dev 20.0 -0.3 50.3
 rough stroke 0.606 pitch 1.53
Right pitch fwd sweep mean 57.0 back sweep 134.5 dev 10.8 -3.2 34.6
 rough stroke 0.75 pitch 1.764
roll rough 0.001250866304191442
[33.9040703  33.93546375 33.96519207 33.99320944 34.01947461] [78.12043585 78.06429895 78.00827848 77.95246806 77.89695999]
0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
mkdir -p entries/ludlow-2026; sed -n 1,80p entries/fouke-2025/omr.py; python tools/entry.py --help 2>&1 | head -20; cat entries/fouke-2025/README.md | head -60
```

```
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
- The names of the stimulus codes combine the protocol file sevenrep_twentyonestim.hdf of the
[... 114 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/ludlow-2026/roll.py",
 "content": "\"\"\"Loading and measures for the free-flight kinematics of dandiset 001851.\n\nLudlow, Dhawan, Whitehead, Teoh, Ehrhardt, Cowan, Dickerson & Cohen (2026), \"A multi-muscular,\nredundant strategy for free-flight roll stability\", eLife, doi:10.7554/elife.112125.\n\nEach NWB file holds one movie (one fly, one flight bout): body pitch, roll and yaw (degrees, lab\nframe) and, per wing, stroke, deviation and wing pitch angles (degrees), all sampled at 8000\nframes/s from t = -10 ms to t = 40 ms, with t = 0 at LED onset. The genotype is in\n`general/subject/genotype`. Nothing marks a magnetic (roll) perturbation; `movie_table` tells the\nroll perturbation movies from the free-flight ones by the body roll they show (see\n`ROLL_PTP_THRESHOLD`). Files are streamed from the archive at the pinned version; nothing is\nwritten to disk.\n\nWhere the parameters come from (claims file `claims/ludlow-2026.yaml`, \"the criterion\"; the paper,\n`paper/10.7554-elife.112125.txt`, \"Methods\"; the code the paper links,\nhttps://github.com/itaicohengroup/Fly-Hull-Reconstruction at commit a201b11, \"the code\"):\n\n- Wing smoothing: Savitzky-Golay, order 7 and 21 frames for stroke, order 5 and 11 frames for\n  deviation and wing pitch (Methods, Flight data selection and kinematic extraction). The body\n  angles in the files are already smooth (the notebook shows it), so they are used as they are;\n  the 100 Hz low-pass of the Methods is applied only before differentiating the roll angle for\n  the controller fit (a 2nd-order Butterworth, zero phase: a standard choice).\n- Wingbeats run from back flip to back flip, the back flip being the frame where wing pitch\n  crosses 90 degrees at the rearmost stroke position (Methods, same section). Here the rearmost\n  position is a local maximum of |stroke| (prominence 20 degrees, at least 2 ms apart: standard\n  choices that only find the peaks), and the flip is the 90-degree crossing of wing pitch nearest\n  to it within 1 ms (the peak itself when there is none).\n- Stroke amplitude per wingbeat, reading O1 of the claims file: (a) maximum minus minimum of\n  |stroke|; (b) the code's, the stroke-angle difference between successive flips (back, front,\n  back), averaged over the two half strokes. Peak wing pitch and wing pitch amplitude, O2: the\n  maximum, and maximum minus minimum, of wing pitch within the wingbeat.\n- Roll perturbation analysis (Methods, Mechanical perturbation experiments, paragraph 4):\n  pre-perturbation wingbeat the last ending before LED onset; peak corrective wingbeat the one\n  within t = 22 to 50 ms with the minimum upper-wing stroke amplitude. The files end at 40 ms, so\n  the window is 22 to 40 ms. Upper wing: the wing uppermost just after the perturbation\n  (Results, paragraph 2), taken from the sign of the roll change (`upper_wing`).\n- Free-flight analysis (Methods, Free-flight optogenetic experiments, paragraph 4): pre-stim the\n  four wingbeats before LED onset, not the one during onset; stim the fourth to seventh wingbeats\n  after onset. The files start at -10 ms, so pre-stim holds the complete wingbeats there are\n  (one or two); see `free_flight_changes`.\n- Controller fit, the code's (controller fitting/getControllerKinData.m, fitController_dt.m,\n  fitControllerGains.m, setControllerFitParams.m): half-stroke amplitudes per wing between\n  successive flips, right minus left at aligned times, smoothed over 3 points; delay grid\n  linspace(2, 13, 100) ms; gains by least squares at each delay (the model is linear in the\n  gains, so this is the minimum Levenberg-Marquardt reaches); the chosen delay is the local\n  minimum of the residual norm nearest 4.6 ms, the global minimum when there is none; fit window\n  from 10 ms before the magnetic pulse (t = 5 ms) to 50 ms, here to 40 ms where the files end.\n- Quasi-steady model (aerodynamics/defineQuasiSteadyParams.m, quasiSteadyForceAll.m,\n  calcQuasiSteadyTerms.m, calcWingTipVelocity.m, calcWingRotVel.m, getWingVecsFromAng.m,\n  quasiSteadyTorque.m, getForceCoeffs.m): constants as the code sets them; wing area the Methods'\n  ellipse (pi R c / 4), the code's area a variant; no added mass (Methods); no body motion (the\n  files hold no centre-of-mass track). The wingbeat is resampled to 50 points (Methods, interp1);\n  derivatives by central differences on that grid over the wingbeat's duration (the code's spline\n  derivative is not in the repository: a standard choice; one time base serves every profile of\n  an analysis, so it scales all torques of a heatmap alike).\n\"\"\"\n\nfrom __future__ import annotations\n\nimport json\nimport urllib.request\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport h5py\nimport numpy as np\nimport pandas as pd\nimport remfile\nfrom scipy.interpolate import CubicSpline\nfrom scipy.signal import butter, filtfilt, find_peaks, savgol_filter\n\nDANDISET_ID = \"001851\"\nDANDISET_VERSION = \"0.260521.0237\"\nAPI = \"https://api.dandiarchive.org/api\"\n\nFS = 8000.0\nSERIES = {\n    \"pitch_b\": \"BodyOrientation/SpatialSeriesBodyPitch\",\n    \"roll_b\": \"BodyOrientation/SpatialSeriesBodyRoll\",\n    \"yaw_b\": \"BodyOrientation/SpatialSeriesBodyYaw\",\n    \"stroke_L\": \"WingAngles/SpatialSeriesLeftWingStroke\",\n    \"dev_L\": \"WingAngles/SpatialSeriesLeftWingDeviation\",\n    \"wpitch_L\": \"WingAngles/SpatialSeriesLeftWingPitch\",\n    \"stroke_R\": \"WingAngles/SpatialSeriesRightWingStroke\",\n    \"dev_R\": \"WingAngles/SpatialSeriesRightWingDeviation\",\n    \"wpitch_R\": \"WingAngles/SpatialSeriesRightWingPitch\",\n}\nMETA = {\n    \"genotype\": \"general/subject/genotype\",\n    \"session_id\": \"general/session_id\",\n    \"session_description\": \"session_description\",\n    \"excitation_lambda\": \"general/optogenetics/OptogeneticStimulusSite/excitation_lambda\",\n    \"subject_id\": \"general/subject/subject_id\",\n}\n# Genotype as filed -> group. SS010162 is how the files spell the control line SS01062 crossed\n# to UAS-CsChrimson (session descriptions and subject ids; the paper has no SS010162).\nGROUPS = {\n    \"SS01062/UAS-GtACR1\": (\"control\", \"GtACR1\"),\n    \"SS010162/UAS-CsChrimson\": (\"control\", \"CsChrimson\"),\n    \"SS41039/UAS-GtACR1\": (\"i1\", \"GtACR1\"),\n    \"SS41039/UAS-CsChrimson\": (\"i1\", \"CsChrimson\"),\n    \"SS37246/UAS-GtACR1\": (\"i2\", \"GtACR1\"),\n    \"SS37246/UAS-CsChrimson\": (\"i2\", \"CsChrimson\"),\n    \"SS98650/UAS-GtACR1\": (\"b3\", \"GtACR1\"),\n    \"SS98650/UAS-CsChrimson\": (\"b3\", \"CsChrimson\"),\n}\n# An experiment (date and Expr number of the video) is a roll perturbation experiment when the\n# median peak-to-peak body roll from 15 to 30 ms over its movies exceeds this (degrees). Free\n# flight experiments have medians of 4 to 9 degrees, perturbation experiments 12 to 68 (the\n# notebook prints them). A standard choice that separates the two.\nROLL_PTP_THRESHOLD = 10.0\n\nPULSE = (0.015, 0.022)      # magnetic pulse, Methods, Mechanical perturbation experiments\nCORR_WINDOW = (0.022, 0.050)  # correction period, same section, paragraph 4\nT_END = 0.040               # last sample of the files\n\n\n# ---------------------------------------------------------------- loading\n\ndef _get(url):\n    with urllib.request.urlopen(url) as r:\n        return json.load(r)\n\n\ndef asset_list() -> list[dict]:\n    \"\"\"Every NWB asset at the pinned version: path, asset id, size.\"\"\"\n    url = f\"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=1000\"\n    out = []\n    while url:\n        page = _get(url)\n        out += page[\"results\"]\n        url = page[\"next\"]\n    return sorted([a for a in out if a[\"path\"].endswith(\".nwb\")], key=lambda a: a[\"path\"])\n\n\ndef _s3_url(asset_id: str) -> str:\n    url = f\"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/{asset_id}/download/\"\n    req = urllib.request.Request(url, method=\"HEAD\")\n    with urllib.request.urlopen(req) as r:\n        return r.geturl()\n\n\ndef _text(v):\n    if isinstance(v, bytes):\n        return v.decode()\n    if isinstance(v, np.ndarray):\n        return [x.decode() if isinstance(x, bytes) else x for x in v]\n    return v\n\n\ndef load_movie(asset: dict) -> dict:\n    \"\"\"Stream one file and return its metadata, time base and the nine angle series.\"\"\"\n    err = None\n    for _ in range(4):\n        try:\n            with h5py.File(remfile.File(_s3_url(asset[\"asset_id\"])), \"r\") as f:\n                rec = {\"path\": asset[\"path\"], \"asset_id\": asset[\"asset_id\"]}\n                for k, p in META.items():\n                    rec[k] = _text(f[p][()])\n                rec[\"videos\"] = [k for k in f[\"acquisition\"].keys() if k.startswith(\"Video\")]\n                rec[\"t\"] = f[f\"acquisition/{SERIES['pitch_b']}/timestamps\"][:]\n                rec[\"same_clock\"] = all(\n                    np.array_equal(f[f\"acquisition/{p}/timestamps\"][:], rec[\"t\"])\n                    for p in SERIES.values())\n                for k, p in SERIES.items():\n                    rec[k] = f[f\"acquisition/{p}/data\"][:]\n                rec[\"units\"] = sorted({_text(f[f\"acquisition/{p}/data\"].attrs[\"unit\"])\n                                       for p in SERIES.values()})\n                o = f[\"acquisition/OptogeneticSeries\"]\n                rec[\"opto\"] = o[\"data\"][:]\n                rec[\"opto_unit\"] = _text(o[\"data\"].attrs[\"unit\"])\n                rec[\"opto_rate\"] = float(o[\"starting_time\"].attrs[\"rate\"])\n                return rec\n        except Exception as e:  # network hiccups: retry\n            err = e\n    raise RuntimeError(f\"{asset['path']}: {err!r}\")\n\n\ndef load_all(assets: list[dict], workers: int = 16) -> list[dict]:\n    with ThreadPoolExecutor(workers) as ex:\n        return list(ex.map(load_movie, assets))\n\n\ndef movie_table(movies: list[dict]) -> pd.DataFrame:\n    \"\"\"One row per file: group, effector, experiment, length, roll excursion, duplicates.\"\"\"\n    rows = []\n    for i, m in enumerate(movies):\n        group, effector = GROUPS[m[\"genotype\"]]\n        sid = m[\"session_id\"]\n        expr = m[\"videos\"][0].split(\"_movie\")[0].replace(\"Video \", \"\") if m[\"videos\"] else \"\"\n        t = m[\"t\"]\n        w = (t >= 0.015) & (t <= 0.030)\n        rows.append(dict(\n            idx=i, path=m[\"path\"], genotype=m[\"genotype\"], group=group, effector=effector,\n            date=sid.split(\"_\")[0], expr=expr, n=len(t), t0=t[0], t1=t[-1],\n            full=bool(len(t) == 401 and abs(t[0] + 0.010) < 1e-9 and abs(t[-1] - T_END) < 1e-9),\n            roll_ptp=float(np.ptp(m[\"roll_b\"][w])) if w.sum() > 5 else np.nan,\n            key=_trace_key(m)))\n    df = pd.DataFrame(rows)\n    df[\"experiment\"] = df.date + \"/\" + df.expr\n    med = df.groupby([\"genotype\", \"experiment\"]).roll_ptp.transform(\"median\")\n    df[\"perturbation\"] = med > ROLL_PTP_THRESHOLD\n    df[\"n_copies\"] = df.groupby(\"key\").idx.transform(\"size\")\n    return df\n\n\ndef _trace_key(m) -> bytes:\n    return np.round(np.concatenate([m[\"roll_b\"][:40], m[\"stroke_L\"][:40]]), 6).tobytes()\n\n\n# ---------------------------------------------------------------- wing kinematics\n\ndef smooth_wings(m: dict) -> dict:\n    \"\"\"Savitzky-Golay smoothing of the wing angles (Methods).\"\"\"\n    out = {}\n    for s in \"LR\":\n        n = len(m[f\"stroke_{s}\"])\n        w1 = min(21, n // 2 * 2 - 1)\n        w2 = min(11, n // 2 * 2 - 1)\n        out[f\"stroke_{s}\"] = savgol_filter(m[f\"stroke_{s}\"], w1, 7) if w1 > 7 else m[f\"stroke_{s}\"]\n        out[f\"dev_{s}\"] = savgol_filter(m[f\"dev_{s}\"], w2, 5) if w2 > 5 else m[f\"dev_{s}\"]\n        out[f\"wpitch_{s}\"] = savgol_filter(m[f\"wpitch_{s}\"], w2, 5) if w2 > 5 else m[f\"wpitch_{s}\"]\n    return out\n\n\ndef flips(t, stroke, wpitch):\n    \"\"\"Back flip times (rearmost stroke, pitch crossing 90) and front flip times.\"\"\"\n    a = np.abs(stroke)\n    back_pk, _ = find_peaks(a, prominence=20, distance=int(0.002 * FS))\n    front_pk, _ = find_peaks(-a, prominence=20, distance=int(0.002 * FS))\n    cross = np.nonzero(np.diff(np.sign(wpitch - 90.0)) != 0)[0]\n    tc = t[cross] + (90.0 - wpitch[cross]) / (wpitch[cross + 1] - wpitch[cross]) * (t[cross + 1] - t[cross])\n    back = []\n    for k in back_pk:\n        if len(tc):\n            j = np.argmin(np.abs(tc - t[k]))\n            back.append(tc[j] if abs(tc[j] - t[k]) <= 0.001 else t[k])\n        else:\n            back.append(t[k])\n    return np.array(back), t[front_pk]\n\n\ndef wingbeats(t, stroke, wpitch, dev):\n    \"\"\"Per wing, one row per complete wingbeat (back flip to back flip) with its measures.\"\"\"\n    back, front = flips(t, stroke, wpitch)\n    cs = CubicSpline(t, stroke)\n    rows = []\n    for a, b in zip(back[:-1], back[1:]):\n        if b - a < 0.0025 or b - a > 0.007:   # not one wingbeat (frequency 140 to 400 Hz)\n            continue\n        sel = (t >= a) & (t <= b)\n        ab = np.abs(stroke[sel])\n        fr = front[(front > a) & (front < b)]\n        if len(fr) == 1:\n            amp_b = 0.5 * (abs(cs(a) - cs(fr[0])) + abs(cs(fr[0]) - cs(b)))\n        else:\n            amp_b = np.nan\n        rows.append(dict(start=a, end=b, amp_a=ab.max() - ab.min(), amp_b=float(amp_b),\n                         pitch_peak=wpitch[sel].max(),\n                         pitch_amp=wpitch[sel].max() - wpitch[sel].min(),\n                         dev_mean=dev[sel].mean()))\n    return pd.DataFrame(rows, columns=[\"start\", \"end\", \"amp_a\", \"amp_b\", \"pitch_peak\",\n                                       \"pitch_amp\", \"dev_mean\"])\n\n\ndef movie_wingbeats(m: dict) -> dict:\n    sm = smooth_wings(m)\n    return {s: wingbeats(m[\"t\"], sm[f\"stroke_{s}\"], sm[f\"wpitch_{s}\"], sm[f\"dev_{s}\"]) for s in \"LR\"}\n\n\n# ---------------------------------------------------------------- roll perturbations\n\ndef roll_change(m: dict) -> float:\n    \"\"\"Roll after the pulse (22 to 26 ms) minus roll before it (12 to 15 ms), degrees.\"\"\"\n    t, r = m[\"t\"], m[\"roll_b\"]\n    return float(r[(t >= 0.022) & (t <= 0.026)].mean() - r[(t >= 0.012) & (t <= 0.015)].mean())\n\n\ndef upper_wing(m: dict) -> str:\n    \"\"\"The wing uppermost after the perturbation.\n\n    In the code's convention (util/eulerRotationMatrix.m with getWingVecsFromAng.m) body +y is\n    the left side and a positive roll angle raises it, so a positive roll change puts the left\n    wing up. Assumed to hold for the files' roll angle, whose sign convention is not documented.\n    \"\"\"\n    return \"L\" if roll_change(m) > 0 else \"R\"\n\n\ndef roll_correction(m: dict, measure: str = \"amp_a\") -> dict | None:\n    \"\"\"Pre-perturbation and peak corrective wingbeats, per wing role (upper, lower).\"\"\"\n    wb = movie_wingbeats(m)\n    up = upper_wing(m)\n    lo = \"R\" if up == \"L\" else \"L\"\n    out = {\"upper\": up, \"roll_change\": roll_change(m)}\n    pre_u = wb[up][wb[up].end <= 0.0]\n    pre_l = wb[lo][wb[lo].end <= 0.0]\n    cor_u = wb[up][(wb[up].start >= CORR_WINDOW[0]) & (wb[up].end <= min(CORR_WINDOW[1], T_END))]\n    if len(pre_u) == 0 or len(pre_l) == 0 or len(cor_u) == 0 or cor_u[measure].isna().all():\n        return None\n    pk = cor_u.loc[cor_u[measure].idxmin()]\n    # the lower wing's wingbeat is the one overlapping most with the upper wing's\n    ov = np.minimum(wb[lo].end, pk.end) - np.maximum(wb[lo].start, pk.start)\n    if len(ov) == 0 or ov.max() <= 0:\n        return None\n    pk_l = wb[lo].loc[ov.idxmax()]\n    out.update(pre_upper=pre_u.iloc[-1], pre_lower=pre_l.iloc[-1], cor_upper=pk, cor_lower=pk_l)\n    return out\n\n\n# ---------------------------------------------------------------- free flight\n\ndef free_flight_changes(m: dict, n_pre: int = 4) -> dict | None:\n    \"\"\"Stim (4th to 7th wingbeats after onset) minus pre-stim (up to four before onset) means.\"\"\"\n    wb = movie_wingbeats(m)\n    out = {}\n    for s in \"LR\":\n        w = wb[s]\n        pre = w[w.end <= 0.0].tail(n_pre)\n        after = w[w.start >= 0.0]\n        stim = after.iloc[3:7]\n        if len(pre) == 0 or len(stim) < 4:\n            return None\n        for k in [\"amp_a\", \"amp_b\", \"pitch_peak\", \"pitch_amp\"]:\n            out[f\"{k}_{s}\"] = stim[k].mean() - pre[k].mean()\n        out[f\"n_pre_{s}\"] = len(pre)\n        out[f\"stim_end_{s}\"] = stim.end.max()\n    t = m[\"t\"]\n    pre_w = (t < 0)\n    st = (t >= out[\"stim_end_L\"] - 0.02) & (t <= max(out[\"stim_end_L\"], out[\"stim_end_R\"]))\n    for b in [\"pitch_b\", \"roll_b\", \"yaw_b\"]:\n        x = np.unwrap(np.deg2rad(m[b])) * 180 / np.pi if b == \"yaw_b\" else m[b]\n        out[f\"{b}_end\"] = x[-1] - x[np.argmin(np.abs(t))]\n        out[f\"{b}_period\"] = x[st].mean() - x[pre_w].mean()\n    return out\n\n\n# ---------------------------------------------------------------- controller fit\n\ndef _lowpass(x, fc=100.0):\n    b, a = butter(2, fc / (FS / 2))\n    return filtfilt(b, a, x)\n\n\ndef half_stroke_amplitudes(t, stroke, wpitch):\n    back, front = flips(t, stroke, wpitch)\n    ft = np.sort(np.concatenate([back, front]))\n    cs = CubicSpline(t, stroke)\n    v = cs(ft)\n    return ft[:-1] + np.diff(ft) / 2, np.abs(np.diff(v))\n\n\ndef controller_fit(m: dict, subtract_initial: bool = True, window=(0.005, 0.050)) -> dict:\n    \"\"\"PI roll controller fit, delta Phi_LR(t) = K_i (rho(t-dT) [- rho_0]) + K_p rho'(t-dT).\"\"\"\n    sm = smooth_wings(m)\n    t = m[\"t\"]\n    tR, aR = half_stroke_amplitudes(t, sm[\"stroke_R\"], sm[\"wpitch_R\"])\n    tL, aL = half_stroke_amplitudes(t, sm[\"stroke_L\"], sm[\"wpitch_L\"])\n    # align right and left half strokes (nearest within 1 ms), as alignFlipTimes does\n    pairs = []\n    for i, x in enumerate(tR):\n        j = np.argmin(np.abs(tL - x)) if len(tL) else None\n        if j is not None and abs(tL[j] - x) < 0.001:\n            pairs.append((0.5 * (x + tL[j]), aR[i] - aL[j]))\n    if len(pairs) < 5:\n        return {\"ok\": False}\n    tt, dphi = map(np.array, zip(*pairs))\n    sel = (tt >= window[0]) & (tt <= min(window[1], T_END))\n    tt, dphi = tt[sel], dphi[sel]\n    if len(tt) < 4:\n        return {\"ok\": False}\n    dphi = pd.Series(dphi).rolling(3, center=True, min_periods=1).mean().to_numpy()\n    rho = _lowpass(m[\"roll_b\"])\n    cr = CubicSpline(t, rho)\n    rho0 = float(cr(PULSE[0])) if subtract_initial else 0.0\n    grid = np.linspace(0.002, 0.013, 100)\n    res = np.full(len(grid), np.nan)\n    gains = np.full((len(grid), 2), np.nan)\n    for k, dT in enumerate(grid):\n        X = np.column_stack([cr(tt - dT) - rho0, cr(tt - dT, 1)])\n        g, *_ = np.linalg.lstsq(X, dphi, rcond=None)\n        gains[k] = g\n        res[k] = np.sum((X @ g - dphi) ** 2)\n    mins, _ = find_peaks(-res)\n    if len(mins) == 0:\n        best = int(np.argmin(res))\n    else:\n        best = int(mins[np.argmin(np.abs(grid[mins] - 0.0046))])\n    return {\"ok\": True, \"K_i\": gains[best, 0], \"K_p\": gains[best, 1], \"dT\": grid[best],\n            \"at_lower_bound\": best == 0, \"n_points\": len(tt)}\n\n\n# ---------------------------------------------------------------- quasi-steady model\n\ndef qs_params(area: str = \"ellipse\") -> dict:\n    span = 0.002125\n    chord = 0.0007\n    r22 = 0.313\n    r2 = np.sqrt(r22)\n    r1 = (r2 / 0.929) ** (1 / 0.732)\n    p = r1 * ((r1 * (1 - r1)) / (r22 - r1 ** 2) - 1)\n    q = (1 - r1) * ((r1 * (1 - r1)) / (r22 - r1 ** 2) - 1)\n    from scipy.special import beta, gamma\n    B = beta(p, q)\n    c2_r_int = ((1 / B ** 2) * gamma(2 * p) * gamma(2 * q - 1)) / gamma(2 * p + 2 * q - 1)\n    S = np.pi * (span / 2) * (chord / 2) if area == \"ellipse\" else 2.023e-6 + span * 1.748e-3\n    return dict(rho=1.2041, span=span, chord=chord, mean_chord=chord / 1.2681, S=S, r22=r22,\n                c2_r_int=c2_r_int, beta0=np.pi / 4, r_hinge=0.000219,\n                C_rot=np.pi * (0.75 - 0.25), CL=1.8, CD0=0.4, CDmax=3.4)\n\n\ndef _euler(phi, theta, psi):\n    theta = -theta\n    cph, sph, cth, sth, cps, sps = np.cos(phi), np.sin(phi), np.cos(theta), np.sin(theta), np.cos(psi), np.sin(psi)\n    return np.array([[cth * cph, cth * sph, -sth],\n                     [sps * sth * cph - cps * sph, sps * sth * sph + cps * cph, cth * sps],\n                     [cps * sth * cph + sps * sph, cps * sth * sph - sps * cph, cth * cps]])\n\n\ndef wing_torque(phi, theta, eta, T, side, P):\n    \"\"\"Wingbeat-averaged torque (body frame x, y, z; N m) of one wing.\n\n    phi, theta, eta: arrays (..., 50) of stroke, deviation and wing pitch in degrees in the\n    files' convention (|stroke| from the front; wing pitch below 90 on the forward sweep, both\n    wings). They are put into the code's convention: the right wing's stroke negative, the left\n    wing's positive and its pitch mirrored (pi - eta), as quasiSteadyForceAll.m does.\n    \"\"\"\n    d2r = np.pi / 180\n    phi = np.abs(phi) * d2r * (-1 if side == \"R\" else 1)\n    theta = theta * d2r\n    eta = eta * d2r\n    dt = T / phi.shape[-1]\n    dphi, dth, deta = (np.gradient(x, dt, axis=-1) for x in (phi, theta, eta))\n    if side == \"L\":\n        eta_m = np.pi - eta\n        deta_m = -deta\n    else:\n        eta_m, deta_m = eta, deta\n    # span and chord (getWingVecsFromAng.m)\n    span = np.stack([np.cos(phi) * np.cos(theta), np.sin(phi) * np.cos(theta), np.sin(theta)], -1)\n    tm = -theta\n    chord = np.stack([np.sin(eta_m) * np.sin(tm) * np.cos(phi) - np.cos(eta_m) * np.sin(phi),\n                      np.sin(eta_m) * np.sin(tm) * np.sin(phi) + np.cos(eta_m) * np.cos(phi),\n                      np.cos(tm) * np.sin(eta_m)], -1)\n    # angular velocities (calcWingRotVel.m)\n    cph, sph = np.cos(phi), np.sin(phi)\n    cth, sth = np.cos(-theta), np.sin(-theta)\n    cps, sps = np.cos(eta_m), np.sin(eta_m)\n    mtd = -dth\n    om_ww_x = deta_m - dphi * sth\n    om_wb = np.stack([deta_m * cth * cph - mtd * sph, deta_m * cth * sph + mtd * cph,\n                      dphi - deta_m * sth], -1)\n    U = np.cross(om_wb, P[\"span\"] * span)\n    Usq = np.sum(U * U, -1)\n    Un = np.sqrt(Usq)\n    Uhat = U / Un[..., None]\n    alpha = np.arccos(np.clip(np.sum(Uhat * chord, -1), -1, 1))\n    CL = P[\"CL\"] * np.sin(2 * alpha)\n    CD = (P[\"CDmax\"] + P[\"CD0\"]) / 2 * (1 - np.cos(2 * alpha))\n    fL = 0.5 * P[\"rho\"] * P[\"S\"] * P[\"r22\"] * Usq * CL\n    fD = 0.5 * P[\"rho\"] * P[\"S\"] * P[\"r22\"] * Usq * CD\n    Lhat = np.cross(Uhat, span)\n    Lhat = Lhat / np.linalg.norm(Lhat, axis=-1, keepdims=True)\n    Lhat = np.where(Lhat[..., 2:3] < 0, -Lhat, Lhat)\n    Ft = fL[..., None] * Lhat - fD[..., None] * Uhat\n    fRot = P[\"C_rot\"] * P[\"rho\"] * Un * np.abs(om_ww_x) * P[\"mean_chord\"] ** 2 * P[\"span\"] * P[\"c2_r_int\"]\n    nrm = np.cross(span, chord)\n    nrm = nrm / np.linalg.norm(nrm, axis=-1, keepdims=True)\n    sgn = np.sign(np.sum(nrm * Ft, -1))\n    F = Ft + (fRot * sgn)[..., None] * nrm\n    sp2body = _euler(0, P[\"beta0\"], 0)\n    F = F @ sp2body.T\n    M2 = _euler(0, -P[\"beta0\"], 0)\n    CoP = (0.7 * P[\"span\"] * span) @ M2  # (M2' * CoP')' = CoP @ M2\n    CoP = CoP + np.array([P[\"r_hinge\"], 0, 0])\n    tq = np.cross(CoP, F)\n    return tq.mean(-2), F.mean(-2)\n\n\ndef resample(t, x, a, b, n=50):\n    \"\"\"A wingbeat from a to b resampled to n points (interp1, Methods).\"\"\"\n    tn = np.linspace(a, b, n, endpoint=False)\n    return np.interp(tn, t, x)\n\n\ndef wingbeat_profiles(m: dict, side: str, start: float, end: float) -> dict:\n    sm = smooth_wings(m)\n    t = m[\"t\"]\n    return {v: resample(t, sm[f\"{v}_{side}\"], start, end) for v in [\"stroke\", \"dev\", \"wpitch\"]}\n\n\ndef contrasts(pre: dict, post: dict, T: float, yvar: tuple, xvars: list, fixed: dict | None = None,\n              P: dict | None = None, n: int = 50) -> dict:\n    \"\"\"Torque contrasts of one heatmap.\n\n    pre and post map (wing slot, variable) -> 50-point profile, slots 'R' and 'L'. yvar is the\n    (slot, variable) varied along y; xvars are varied together along x; every other profile is\n    held at pre (Figure 4) or, when listed in xvars, moves with x (Figure 3). Returns the roll\n    (body x) and z torque at y = 0 and 1 for each of n x values, and the contrasts of reading O6.\n    \"\"\"\n    P = P or qs_params()\n    fr = np.linspace(0, 1, n)\n    out = {}\n    tq = {}\n    for yv in (0.0, 1.0):\n        prof = {}\n        for key in pre:\n            if key == yvar:\n                prof[key] = np.repeat((pre[key] + yv * (post[key] - pre[key]))[None], n, 0)\n            elif key in xvars:\n                prof[key] = pre[key][None] + fr[:, None] * (post[key] - pre[key])[None]\n            else:\n                prof[key] = np.repeat(pre[key][None], n, 0)\n        total = 0\n        for s in \"RL\":\n            tqs, _ = wing_torque(prof[(s, \"stroke\")], prof[(s, \"dev\")], prof[(s, \"wpitch\")], T, s, P)\n            total = total + tqs\n        tq[yv] = total  # (n, 3)\n    for name, ax in ((\"roll\", 0), (\"z\", 2)):\n        y0, y1 = tq[0.0][:, ax], tq[1.0][:, ax]\n        out[f\"{name}_y_mean\"] = float(np.mean(y1 - y0))\n        out[f\"{name}_y_x0\"] = float(y1[0] - y0[0])\n        out[f\"{name}_y_x1\"] = float(y1[-1] - y0[-1])\n        out[f\"{name}_x_mean\"] = float(np.mean(0.5 * (y0[-1] - y0[0]) + 0.5 * (y1[-1] - y1[0])))\n        out[f\"{name}_all\"] = float(y1[-1] - y0[0])\n    return out\n\n\ndef mean_force(prof: dict, T: float, P: dict | None = None) -> np.ndarray:\n    \"\"\"Wingbeat-mean total force of both wings (body frame), for the weight check.\"\"\"\n    P = P or qs_params()\n    F = 0\n    for s in \"RL\":\n        _, f = wing_torque(prof[(s, \"stroke\")], prof[(s, \"dev\")], prof[(s, \"wpitch\")], T, s, P)\n        F = F + f\n    return F\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Switching the contrast function to the full 50 × 50 grid so x-contrasts are averaged properly.

**Agent calls Bash**

```bash
cd entries/ludlow-2026 && python - <<'EOF'
src=open("roll.py").read()
a=src.index("def contrasts(")
b=src.index("def mean_force(")
new='''def contrasts(pre: dict, post: dict, T: float, yvar: tuple, xvars: list,
              P: dict | None = None, n: int = 50) -> dict:
    """Torque contrasts of one heatmap.

    pre and post map (wing slot, variable) -> 50-point profile, slots 'R' and 'L'. yvar is the
    (slot, variable) varied along y; xvars are varied together along x; every other profile is
    held at pre (Figure 4). The wingbeat-averaged torque is computed on the n x n grid of
    fractions from 0 (pre) to 1 (post), and the contrasts of reading O6 are returned, for roll
    (body x) and z torque: the change from y = 0 to y = 1 averaged over x, at x = 0 and at x = 1,
    the change along x averaged over y, and the change with every variable at 1.
    """
    P = P or qs_params()
    fr = np.linspace(0, 1, n)
    Y, X = fr[:, None, None], fr[None, :, None]
    total = 0
    for s in "RL":
        prof = {}
        for v in ("stroke", "dev", "wpitch"):
            key = (s, v)
            d = (post[key] - pre[key])[None, None, :]
            if key == yvar:
                prof[v] = pre[key][None, None, :] + Y * d + 0 * X
            elif key in xvars:
                prof[v] = pre[key][None, None, :] + X * d + 0 * Y
            else:
                prof[v] = np.broadcast_to(pre[key][None, None, :], (n, n, len(pre[key])))
        tq, _ = wing_torque(prof["stroke"], prof["dev"], prof["wpitch"], T, s, P)
        total = total + tq  # (n, n, 3), [y, x, axis]
    out = {"grid": total}
    for name, ax in (("roll", 0), ("z", 2)):
        g = total[:, :, ax]
        out[f"{name}_y_mean"] = float(np.mean(g[-1, :] - g[0, :]))
        out[f"{name}_y_x0"] = float(g[-1, 0] - g[0, 0])
        out[f"{name}_y_x1"] = float(g[-1, -1] - g[0, -1])
        out[f"{name}_x_mean"] = float(np.mean(g[:, -1] - g[:, 0]))
        out[f"{name}_x_y0"] = float(g[0, -1] - g[0, 0])
        out[f"{name}_x_y1"] = float(g[-1, -1] - g[-1, 0])
        out[f"{name}_all"] = float(g[-1, -1] - g[0, 0])
    return out


'''
open("roll.py","w").write(src[:a]+new+src[b:])
EOF
```

```
(Bash completed with no output)
```

**Agent**

Now testing the helper on the cached survey data (dev only).

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > dev.py <<'EOF'
import pickle, sys, numpy as np, pandas as pd
sys.path.insert(0,"entries/ludlow-2026")
import roll
res=pickle.load(open("survey.pkl","rb"))
M={"BodyPitch":"pitch_b","BodyRoll":"roll_b","BodyYaw":"yaw_b","LeftWingStroke":"stroke_L","LeftWingDeviation":"dev_L","LeftWingPitch":"wpitch_L","RightWingStroke":"stroke_R","RightWingDeviation":"dev_R","RightWingPitch":"wpitch_R"}
movies=[]
for r in res:
    m={"path":r["path"],"t":r["t"],"genotype":r["general/subject/genotype"].decode(),"session_id":r["general/session_id"].decode(),"videos":[a for a in r["acq"] if a.startswith("Video")]}
    for k,v in M.items(): m[v]=r[k]
    movies.append(m)
df=roll.movie_table(movies)
EOF
python - <<'EOF'
exec(open("dev.py").read())
print(df.groupby(["genotype","perturbation"]).size())
print(df[df.perturbation].groupby(["group"]).size(), df[(df.perturbation)&(df.n_copies>1)].groupby("group").size())
import time; t0=time.time()
c=[roll.roll_correction(movies[i]) for i in df[df.perturbation&(df.group=="control")].idx]
print(time.time()-t0, sum(x is None for x in c))
for x in c:
    if x: print(x["upper"], round(x["roll_change"],1), round(x["pre_upper"].amp_a,1), round(x["cor_upper"].amp_a,1), round(x["pre_lower"].amp_a,1), round(x["cor_lower"].amp_a,1), round(x["cor_upper"].start*1000,1), "| pitch up", round(x["pre_upper"].pitch_peak,1), round(x["cor_upper"].pitch_peak,1))
EOF
```

```
genotype                 perturbation
SS010162/UAS-CsChrimson  False           310
SS01062/UAS-GtACR1       False           167
                         True             17
SS37246/UAS-CsChrimson   False            47
SS37246/UAS-GtACR1       False            35
                         True             28
SS41039/UAS-CsChrimson   False            55
                         True              7
SS41039/UAS-GtACR1       False            28
                         True             21
SS98650/UAS-GtACR1       False           140
                         True             11
dtype: int64
group
b3         11
control    17
i1         28
i2         28
dtype: int64 group
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
exec(open("dev.py").read())
from scipy.stats import spearmanr
P=roll.qs_params()
# weight check on a free-flight control movie
rows=[]
for grp in [("control",True),("i2",True),("b3",True),("control",False)]:
    ids=df[(df.group==grp[0])&(df.perturbation==grp[1])&(df.effector=="GtACR1")].idx[:30]
    for i in ids:
        m=movies[i]; wb=roll.movie_wingbeats(m); t=m["t"]
        acc=np.gradient(np.gradient(m["roll_b"],t),t)
        for _,w in wb["R"].iterrows():
            ov=np.minimum(wb["L"].end,w.end)-np.maximum(wb["L"].start,w.start)
            if len(ov)==0 or ov.max()<0.6*(w.end-w.start): continue
            wl=wb["L"].loc[ov.idxmax()]
            pr={("R",v):p for v,p in roll.wingbeat_profiles(m,"R",w.start,w.end).items()}
            pr.update({("L",v):p for v,p in roll.wingbeat_profiles(m,"L",wl.start,wl.end).items()})
            T=w.end-w.start
            tq=sum(roll.wing_torque(pr[(s,"stroke")],pr[(s,"dev")],pr[(s,"wpitch")],T,s,P)[0] for s in "RL")
            F=roll.mean_force(pr,T,P)
            sel=(t>=w.start)&(t<=w.end)
            rows.append(dict(grp=str(grp),i=i,t0=w.start,tx=tq[0],tz=tq[2],acc=acc[sel].mean(),Fz=F[2],Fx=F[0]))
r=pd.DataFrame(rows)
mg=(2.796e-7+0.002125*4.982e-4)*9.8
print("mg",mg, "Fz median",r.Fz.median(), "Fx median", r.Fx.median())
for g,x in r.groupby("grp"):
    y=x[(x.t0>0.022)|(g.endswith("False)"))]
    print(g, len(y), spearmanr(y.tx,y.acc), spearmanr(y.tz,y.acc))
EOF
```

```
mg 1.3115095000000002e-05 Fz median 4.7420005317977416e-06 Fx median 5.524875528085983e-06
('b3', True) 37 SignificanceResult(statistic=np.float64(-0.7297297297297297), pvalue=np.float64(2.985024722419755e-07)) SignificanceResult(statistic=np.float64(0.5483641536273115), pvalue=np.float64(0.00044179553658985635))
('control', False) 296 SignificanceResult(statistic=np.float64(-0.004949633763193084), pvalue=np.float64(0.9324228397175459)) SignificanceResult(statistic=np.float64(-0.09915462457835338), pvalue=np.float64(0.08858652199466624))
('control', True) 53 SignificanceResult(statistic=np.float64(-0.8711498145460409), pvalue=np.float64(2.2351335014494073e-17)) SignificanceResult(statistic=np.float64(0.6032897919690372), pvalue=np.float64(1.7419913937692203e-06))
('i2', True) 88 SignificanceResult(statistic=np.float64(-0.7227818674932197), pvalue=np.float64(1.858878854214358e-15)) SignificanceResult(statistic=np.float64(0.5569018350885846), pvalue=np.float64(1.7539178321999416e-08))
Shell cwd was reset to
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/ludlow-2026/roll.py",
 "old_string": "    In the code's convention (util/eulerRotationMatrix.m with getWingVecsFromAng.m) body +y is\n    the left side and a positive roll angle raises it, so a positive roll change puts the left\n    wing up. Assumed to hold for the files' roll angle, whose sign convention is not documented.\n    \"\"\"\n    return \"L\" if roll_change(m) > 0 else \"R\"",
 "new_string": "    The files do not document the sign of the roll angle. The notebook (cell `roll-sign`) finds\n    it from the data: the quasi-steady roll torque of the labelled wings, in the code's geometry\n    (body +y the left side), falls as the measured roll acceleration rises, so a rising roll\n    angle in the files lowers the left side. A positive roll change therefore puts the right wing\n    up. This is the opposite of the code's convention (util/eulerRotationMatrix.m).\n    \"\"\"\n    return \"R\" if roll_change(m) > 0 else \"L\""
}
```

```
The file entries/ludlow-2026/roll.py has been updated successfully.
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
exec(open("dev.py").read())
c=[roll.roll_correction(movies[i]) for i in df[df.perturbation&(df.group=="control")].idx]
d=pd.DataFrame([dict(up=x["upper"],du=x["cor_upper"].amp_a-x["pre_upper"].amp_a, dl=x["cor_lower"].amp_a-x["pre_lower"].amp_a, dpu=x["cor_upper"].pitch_peak-x["pre_upper"].pitch_peak, dal=x["cor_lower"].pitch_amp-x["pre_lower"].pitch_amp, t=x["cor_upper"].start) for x in c if x])
print(d.round(1)); print(d.mean().round(2))
from scipy.stats import wilcoxon
for k in ["du","dl","dpu","dal"]: print(k, wilcoxon(d[k]))
f=[roll.controller_fit(movies[i]) for i in df[df.perturbation&(df.group=="control")].idx]
print(pd.DataFrame(f).round(4))
EOF
```

```
Exit code 1
   up    du    dl   dpu   dal    t
0   L -37.5 -12.8  -4.6  -3.7  0.0
1   R -31.6  -2.0   0.1  -3.0  0.0
2   R -17.8  21.5   4.1 -27.1  0.0
3   R -39.2  25.1  -7.1 -24.1  0.0
4   L -22.8  11.3   6.9 -24.5  0.0
5   L -29.0  17.6 -36.1 -15.4  0.0
6   L -35.2   6.5   1.0  -6.6  0.0
7   L -34.4  -2.4 -22.6 -24.3  0.0
8   L -31.2  -1.2 -12.7 -16.8  0.0
9   L -62.0 -26.2   1.0 -10.3  0.0
10  R -42.3  16.0 -17.9  -9.0  0.0
11  R -50.1  -7.5 -46.6 -40.3  0.0
12  L -40.8  23.2 -12.7 -18.5  0.0
13  R -31.7 -17.8  11.9   6.9  0.0
14  R -29.6  45.7  -5.6 -19.4  0.0
15  R -30.2   9.2  -3.2 -14.2  0.0
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
exec(open("dev.py").read())
c=[roll.roll_correction(movies[i]) for i in df[df.perturbation&(df.group=="control")].idx]
d=pd.DataFrame([dict(du=x["cor_upper"].amp_a-x["pre_upper"].amp_a, dl=x["cor_lower"].amp_a-x["pre_lower"].amp_a, dub=x["cor_upper"].amp_b-x["pre_upper"].amp_b, dlb=x["cor_lower"].amp_b-x["pre_lower"].amp_b,dpu=x["cor_upper"].pitch_peak-x["pre_upper"].pitch_peak, dal=x["cor_lower"].pitch_amp-x["pre_lower"].pitch_amp) for x in c if x])
print(d.mean().round(2))
from scipy.stats import wilcoxon
for k in d: print(k, wilcoxon(d[k].dropna()).pvalue)
import time; t0=time.time()
f=[roll.controller_fit(movies[i]) for i in df[df.perturbation&(df.group=="control")].idx]
print(time.time()-t0); print(pd.DataFrame(f).round(4))
EOF
```

```
du    -35.34
dl      6.64
dub   -34.61
dlb     5.99
dpu    -8.99
dal   -15.64
dtype: float64
du 3.0517578125e-05
dl 0.252227783203125
dub 3.0517578125e-05
dlb 0.21142578125
dpu 0.0443115234375
dal 0.000213623046875
0.10056090354919434
      ok     K_i     K_p      dT  at_lower_bound  n_points
0   True -0.9038 -0.0041  0.0048           False        15
1   True -0.3539 -0.0066  0.0048           False        16
2   True -0.5637 -0.0036  0.0041           False        15
3   True -1.1897 -0.0003  0.0020            True        14
4   True -0.7555 -0.0036  0.0031           False        15
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd entries/ludlow-2026 && python - <<'EOF'
s=open("roll.py").read()
s=s.replace('''    med = df.groupby(["genotype", "experiment"]).roll_ptp.transform("median")
    df["perturbation"] = med > ROLL_PTP_THRESHOLD''','''    med = df.groupby(["genotype", "experiment"]).roll_ptp.transform("median")
    df["experiment_roll_ptp"] = med
    # Roll perturbations were made with GtACR1 flies only (Methods, Mechanical perturbation
    # experiments, paragraph 3); CsChrimson experiments are free flight.
    df["perturbation"] = (df.effector == "GtACR1") & ((med > ROLL_PTP_THRESHOLD)
                                                      | df.experiment.isin(PERTURBATION_EXTRA))''')
s=s.replace('''PULSE = (0.015''','''# One experiment of a single movie, filed under both SS37246 and SS98650, falls below the
# threshold (7 degrees). It is counted as a perturbation movie: its experiment number lies among
# the 2025 perturbation experiments (Expr_212 to Expr_216), and the free-flight counts of both
# genotypes then equal the paper's (34 and 139, Figure 2 and its supplement). An assumption.
PERTURBATION_EXTRA = {"08042025/Expr_213"}

PULSE = (0.015''')
a=s.index("def free_flight_changes(")
b=s.index("# ---------------------------------------------------------------- controller fit")
s=s[:a]+'''def free_flight_changes(m: dict, n_pre: int = 4) -> dict | None:
    """Per wing, stim (4th to 7th wingbeats after onset) minus pre-stim (up to n_pre before onset).

    Body angles: (a) the change from LED onset to the last sample (40 ms), (b) the mean over the
    stim period (start of the 4th to end of the 7th wingbeat after onset, left wing) minus the
    mean over the pre-stim period (start of the first pre-stim wingbeat to onset).
    """
    wb = movie_wingbeats(m)
    out = {}
    for s in "LR":
        w = wb[s]
        pre = w[w.end <= 0.0].tail(n_pre)
        stim = w[w.start >= 0.0].iloc[3:7]
        if len(pre) == 0 or len(stim) < 4:
            return None
        for k in ["amp_a", "amp_b", "pitch_peak", "pitch_amp"]:
            out[f"{k}_{s}"] = stim[k].mean() - pre[k].mean()
        out[f"n_pre_{s}"] = len(pre)
        out[f"pre_start_{s}"] = pre.start.min()
        out[f"stim_start_{s}"], out[f"stim_end_{s}"] = stim.start.min(), stim.end.max()
    t = m["t"]
    pre_w = (t >= out["pre_start_L"]) & (t < 0)
    st = (t >= out["stim_start_L"]) & (t <= out["stim_end_L"])
    i0 = int(np.argmin(np.abs(t)))
    for b in ["pitch_b", "roll_b", "yaw_b"]:
        x = np.unwrap(np.deg2rad(m[b])) * 180 / np.pi if b == "yaw_b" else m[b]
        out[f"{b}_end"] = x[-1] - x[i0]
        out[f"{b}_period"] = x[st].mean() - x[pre_w].mean()
    return out


'''+s[b:]
s=s.replace('''    rho = _lowpass(m["roll_b"])''','''    # The files' roll angle has the opposite sign to the code's (see upper_wing), so it is
    # negated here, which makes the gains positive for a stable system as the Methods say.
    rho = -_lowpass(m["roll_b"])''')
open("roll.py","w").write(s)
EOF
```

```
Thu Dec 10 13:33:31 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
exec(open("dev.py").read())
from scipy.stats import kruskal
print(df.groupby(["group","effector","perturbation"]).size())
ff=df[~df.perturbation]
rows=[]
import time; t0=time.time()
for _,r in ff.iterrows():
    c=roll.free_flight_changes(movies[r.idx])
    if c: c.update(idx=r.idx, group=r.group, eff=r.effector, expr=r.experiment, dup=r.n_copies>1); rows.append(c)
print(time.time()-t0, len(ff), len(rows))
d=pd.DataFrame(rows)
for k in ["amp_a","amp_b","pitch_peak","pitch_amp"]: d[k]=(d[k+"_L"]+d[k+"_R"])/2
d["grp"]=d.group+"_"+d.eff+np.where(d.dup,"_dup","")
print(d.groupby("grp")[["amp_a","amp_b","pitch_peak","pitch_amp","pitch_b_end","pitch_b_period","roll_b_end","yaw_b_end","n_pre_L"]].median().round(2))
print(d.groupby("grp").size())
print(d[d.group=="control"].groupby(["eff","expr"])[["amp_a","pitch_b_end"]].median().round(2))
EOF
```

```
group    effector    perturbation
b3       GtACR1      False           139
                     True             12
control  CsChrimson  False           310
         GtACR1      False           167
                     True             17
i1       CsChrimson  False            62
         GtACR1      False            28
                     True             21
i2       CsChrimson  False            47
         GtACR1      False            34
                     True             29
dtype: int64
3.4467177391052246 787 679
                        amp_a  amp_b  ...  yaw_b_end  n_pre_L
grp                                   ...                    
b3_GtACR1                5.19   4.83  ...      -1.57      1.0
control_CsChrimson      -1.38  -1.76  ...       0.40      1.0
control_CsChrimson_dup -28.48 -28.06  ...       1.86      1.0
control_GtACR1          -0.45  -1.21  ...      -1.11      1.0
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
exec(open("dev.py").read())
import time
P=roll.qs_params()
VARS=[("L","stroke"),("R","stroke"),("R","wpitch"),("L","wpitch"),("R","dev"),("L","dev")]
t0=time.time()
for i in df[df.perturbation&(df.group=="control")].idx[:6]:
    m=movies[i]; c=roll.roll_correction(m)
    if c is None: continue
    up=c["upper"]; lo="L" if up=="R" else "R"
    pre={}; post={}
    for slot,side,a,b in [("R",up,c["pre_upper"],c["cor_upper"]),("L",lo,c["pre_lower"],c["cor_lower"])]:
        p0=roll.wingbeat_profiles(m,side,a.start,a.end); p1=roll.wingbeat_profiles(m,side,b.start,b.end)
        for v in p0: pre[(slot,v)]=p0[v]; post[(slot,v)]=p1[v]
    T=np.mean([c["pre_upper"].end-c["pre_upper"].start,c["cor_upper"].end-c["cor_upper"].start])
    out=[]
    for y in VARS:
        r=roll.contrasts(pre,post,T,y,[v for v in VARS if v!=y],P)
        out.append((y, r["roll_y_mean"]*1e10, r["roll_x_mean"]*1e10, r["z_y_mean"]*1e10, r["roll_all"]*1e10, r["z_all"]*1e10))
    print(i, up)
    for o in out: print("  ",o[0], *[round(x,2) for x in o[1:]])
print(time.time()-t0)
EOF
```

```
0 L
   ('L', 'stroke') -2.03 1.46 3.6 -0.72 0.61
   ('R', 'stroke') 1.31 -1.33 -10.86 -0.72 0.61
   ('R', 'wpitch') 6.86 -7.83 5.76 -0.72 0.61
   ('L', 'wpitch') -2.22 1.47 -1.61 -0.72 0.61
   ('R', 'dev') -2.15 2.26 3.57 -0.72 0.61
   ('L', 'dev') -1.61 1.06 -0.19 -0.72 0.61
1 R
   ('L', 'stroke') 1.73 13.03 4.34 14.77 -2.58
   ('R', 'stroke') 4.13 10.72 -19.94 14.77 -2.58
   ('R', 'wpitch') 8.89 6.01 7.93 14.77 -2.58
   ('L', 'wpitch') 2.04 12.72 2.53 14.77 -2.58
   ('R', 'dev') -1.11 16.09 2.19 14.77 -2.58
   ('L', 'dev') -0.89 15.7 -0.59 14.77 -2.58
2 R
   ('L', 'stroke') 2.76 4.22 -3.78 7.52 -1.98
   ('R', 'stroke') 5.12 2.12 -7.63 7.52 -1.98
   ('R', 'wpitch') -2.17 9.9 -2.04 7.52 -1.98
   ('L', 'wpitch') 3.39 4.25 8.58 7.52 -1.98
   ('R', 'dev') -1.1 8.56 0.9 7.52 -1.98
[... 24 more lines not kept]
```

**Agent**

The quasi-steady model runs at about 1 s per movie. Writing the notebook now: data checks, finding cells, then one section per claim.

**Agent calls Bash**

```bash
cat >> entries/ludlow-2026/roll.py <<'EOF'


# ---------------------------------------------------------------- statistics

def kw_against_control(values: dict, control: str, n_comparisons: int | None = None) -> pd.DataFrame:
    """Reading O3(a): each group against the control by a two-group Kruskal-Wallis test,
    Bonferroni over the number of comparisons (by default the groups tested)."""
    from scipy.stats import kruskal
    others = [g for g in values if g != control]
    k = n_comparisons or len(others)
    rows = []
    for g in others:
        x, c = np.asarray(values[g], float), np.asarray(values[control], float)
        x, c = x[~np.isnan(x)], c[~np.isnan(c)]
        if len(x) < 2:
            rows.append(dict(group=g, n=len(x), median=np.nan, p=np.nan, p_bonf=np.nan))
            continue
        p = kruskal(x, c).pvalue
        rows.append(dict(group=g, n=len(x), median=np.median(x), control_median=np.median(c),
                         p=p, p_bonf=min(1.0, p * k)))
    return pd.DataFrame(rows)


def kw_omnibus(values: dict, n_panels: int = 1) -> tuple[float, float]:
    """Reading O3(b): one Kruskal-Wallis test over all groups, Bonferroni over the panels."""
    from scipy.stats import kruskal
    arrs = [np.asarray(v, float) for v in values.values()]
    arrs = [a[~np.isnan(a)] for a in arrs if np.sum(~np.isnan(a)) >= 2]
    p = kruskal(*arrs).pvalue
    return p, min(1.0, p * n_panels)


def bootstrap_mean_ci(x, rng, n_boot: int = 10000, level: float = 0.95):
    x = np.asarray(x, float)
    x = x[~np.isnan(x)]
    means = rng.choice(x, (n_boot, len(x)), replace=True).mean(1)
    a = (1 - level) / 2
    return float(np.quantile(means, a)), float(np.quantile(means, 1 - a))
EOF
date -u
```

```
Thu Dec 10 13:34:33 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/build_nb.py",
 "content": "import json, sys\n\ncells = []\n\n\ndef md(src):\n    cells.append({\"cell_type\": \"markdown\", \"metadata\": {}, \"source\": src.strip(\"\\n\")})\n\n\ndef code(src, tags=None):\n    c = {\"cell_type\": \"code\", \"metadata\": {}, \"execution_count\": None, \"outputs\": [],\n         \"source\": src.strip(\"\\n\")}\n    if tags:\n        c[\"metadata\"][\"tags\"] = tags\n    cells.append(c)\n\n\nmd(r\"\"\"\n# Reproducing Ludlow et al. (2026) from dandiset 001851\n\nPaper: Ludlow, Dhawan, Whitehead, Teoh, Ehrhardt, Cowan, Dickerson & Cohen (2026), \"A multi-muscular,\nredundant strategy for free-flight roll stability\", eLife, doi:10.7554/elife.112125. The claims\nfile (`claims/ludlow-2026.yaml`) was written from the eLife reviewed preprint, version 1: main\ntext, Methods, figure legends and Data availability. No figure was read.\n\nDataset: DANDI:001851, version **0.260521.0237** (doi:10.48324/dandi.001851/0.260521.0237). The paper\ncites the dandiset without a version. This is the only published version, and it is identical in\nasset count and size to the draft, so it is the one pinned.\n\nThe dataset holds 866 NWB files, one per movie. Each has body pitch, roll and yaw and, per wing,\nstroke, deviation and wing pitch angles, sampled at 8000 frames/s from 10 ms before to 40 ms after\nLED onset. It holds no centre-of-mass track, no marker of the magnetic pulse, and no b1 or b2 data\n(Whitehead et al. 2022) or b3 activation data. Roll perturbation movies are told apart from\nfree-flight movies by the body roll they show (helper, `movie_table`).\n\n| Claim | Tested here |\n|---|---|\n| fig1ij-stroke-amplitude-asymmetry | tested |\n| fig1lm-wing-pitch-changes | tested |\n| fig1n-upper-stroke-unchanged-by-inhibition | tested on i1, i2, b3 (b1, b2 not in the dataset) |\n| fig1o-lower-stroke-unchanged-by-inhibition | tested on i1, i2, b3 |\n| fig1pq-wing-pitch-unchanged-by-inhibition | tested on i1, i2, b3 |\n| figs1-2-controller-gains-unchanged | tested on i1, i2, b3 |\n| fig2abc-i1-activation | tested |\n| fig2def-i2-activation | tested |\n| fig2ghi-b3-inhibition | tested |\n| fig2s1-no-effect-other-manipulations | tested on i1 and i2 inhibition (no b3 activation data) |\n| fig2jk-two-functional-groups | tested on i1, i2, b3 (b1, b2 not in the dataset) |\n| fig3de, fig3f, fig3hj, fig3s2 (quasi-steady, roll perturbation) | tested |\n| fig4cf, fig4gj (quasi-steady, i1 and i2 activation) | tested |\n| fig4kp-stroke-increase-torques | tested on b3 inhibition (b1, b2 not in the dataset) |\n| fig5c-two-input-clusters, fig5d-midline-pathways-cluster | blocked: the BANC connectome, outside the dataset, has no version the paper names |\n\"\"\")\n\ncode(r\"\"\"\nimport os, time, zlib, resource\nos.environ.setdefault(\"OMP_NUM_THREADS\", \"1\")\nimport numpy as np\nimport pandas as pd\nfrom scipy.stats import wilcoxon, spearmanr\nimport roll\n\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 40)\npd.set_option(\"display.max_rows\", 200)\nPAPER = \"ludlow-2026\"\n\nt_start = time.time()\nassets = roll.asset_list()\nmovies = roll.load_all(assets)\ndf = roll.movie_table(movies)\nprint(f\"{len(assets)} NWB files streamed from DANDI:{roll.DANDISET_ID}/{roll.DANDISET_VERSION} \"\n      f\"in {time.time() - t_start:.0f} s; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB\")\n\"\"\")\n\nmd(r\"\"\"\n## Data check\n\nWhat was loaded: counts by genotype, effector and experiment, time base, units, and the optogenetic\nseries. Every file has one time base for its nine angle series (`same_clock`). The body angles in\nthe files are already smooth; the wing angles are not (printed below), so the wing angles are\nsmoothed as the Methods say and the body angles are used as they are.\n\"\"\")\n\ncode(r\"\"\"\nprint(\"files:\", len(movies), \"| subjects:\", len({m['subject_id'] for m in movies}))\nprint(\"\\nfiles by genotype and kind (perturbation = roll perturbation movie):\")\nprint(df.groupby([\"genotype\", \"group\", \"effector\", \"perturbation\"]).size().to_string())\nprint(\"\\nmedian roll excursion, 15 to 30 ms, per experiment (degrees):\")\nprint(df.groupby([\"genotype\", \"experiment\"]).agg(n=(\"idx\", \"size\"), roll_ptp_median=(\"roll_ptp\", \"median\"),\n      perturbation=(\"perturbation\", \"first\")).round(1).to_string())\nprint(\"\\ntime base: first sample\", sorted({round(m['t'][0] * 1000, 2) for m in movies})[:5], \"ms ...;\",\n      \"last sample from\", round(min(m['t'][-1] for m in movies) * 1000, 2), \"to\", round(max(m['t'][-1] for m in movies) * 1000, 2), \"ms\")\ndts = np.unique(np.concatenate([np.round(np.diff(m['t']), 9) for m in movies]))\nprint(\"sample intervals (s):\", dts, \"-> rate\", 1 / dts[0], \"Hz\")\nprint(\"files with all 401 samples from -10 to 40 ms:\", int(df.full.sum()), \"of\", len(df))\nprint(\"all series share the file's time base:\", all(m[\"same_clock\"] for m in movies))\nprint(\"units:\", sorted({u for m in movies for u in m[\"units\"]}))\nprint(\"NaN samples in angle series:\", sum(int(np.isnan(m[k]).sum()) for m in movies for k in roll.SERIES))\nfor k in roll.SERIES:\n    v = np.concatenate([m[k] for m in movies])\n    print(f\"  {k:9s} range {v.min():8.1f} to {v.max():8.1f} degrees\")\nm0 = movies[int(df[df.full].idx.iloc[0])]\nsm0 = roll.smooth_wings(m0)\nprint(\"\\nroughness (mean |second difference|, degrees per sample): body roll\",\n      round(float(np.abs(np.diff(m0['roll_b'], 2)).mean()), 4), \"| raw stroke\",\n      round(float(np.abs(np.diff(m0['stroke_L'], 2)).mean()), 3), \"| smoothed stroke\",\n      round(float(np.abs(np.diff(sm0['stroke_L'], 2)).mean()), 3))\nwb0 = roll.movie_wingbeats(m0)\nprint(\"wingbeat durations in one movie (ms):\", np.round((wb0['L'].end - wb0['L'].start).to_numpy() * 1000, 2))\nfwd = np.gradient(np.abs(sm0['stroke_L'])) < 0\nprint(\"wing pitch, left wing, forward sweep mean\", round(float(sm0['wpitch_L'][fwd].mean()), 1),\n      \"| back sweep mean\", round(float(sm0['wpitch_L'][~fwd].mean()), 1),\n      \"| right wing forward\", round(float(sm0['wpitch_R'][np.gradient(np.abs(sm0['stroke_R'])) < 0].mean()), 1))\nprint(\"stroke sign: left median\", round(float(np.median(m0['stroke_L'])), 1), \"right median\", round(float(np.median(m0['stroke_R'])), 1))\n\"\"\", [\"sanity\"])\n\nmd(r\"\"\"\nChecks of the description against the data. The sampling rate is 8000 frames/s, as the Methods\nsay. All angles are in degrees and in plausible ranges. The left wing's stroke angle is negative\nand the right wing's positive, and both wings share one wing pitch convention: below 90 degrees on\nthe forward sweep, above it on the back sweep. The files hold 50 ms per movie, from -10 to 40 ms,\nsome fewer. The paper's analyses use four wingbeats before onset (Figure 2), t = 22 to 50 ms\n(Figure 1) and t = -20 to 50 ms (Figures 3 and 4). The cells below show each problem found.\n\"\"\")\n\ncode(r\"\"\"\n# Recordings deposited more than once: identical traces under two genotypes.\ndups = df[df.n_copies > 1].groupby(\"key\").agg(genotypes=(\"genotype\", lambda g: \" + \".join(sorted(g))),\n                                              experiment=(\"experiment\", \"first\"), n=(\"idx\", \"size\"))\nprint(dups.groupby([\"genotypes\", \"experiment\"]).size().rename(\"recordings\").to_string())\nprint(\"\\nrecordings deposited twice:\", len(dups), \"| files involved:\", int(df.n_copies.gt(1).sum()))\na, b = [movies[i] for i in df[df.key == dups.index[0]].idx]\nprint(\"example:\", a[\"path\"].split(\"/\")[1], \"and\", b[\"path\"].split(\"/\")[1],\n      \"| max |difference| of all nine series:\", max(float(np.max(np.abs(a[k] - b[k]))) for k in roll.SERIES))\n\"\"\", [\"finding-duplicate-recordings\"])\n\ncode(r\"\"\"\n# Free-flight measures for every free-flight movie (used by this finding and by the Figure 2 claims).\nff_rows = []\nfor _, r in df[~df.perturbation].iterrows():\n    c = roll.free_flight_changes(movies[r.idx])\n    if c is not None:\n        c.update(idx=r.idx, group=r.group, effector=r.effector, experiment=r.experiment, dup=r.n_copies > 1)\n        ff_rows.append(c)\nff = pd.DataFrame(ff_rows)\nfor k in [\"amp_a\", \"amp_b\", \"pitch_peak\", \"pitch_amp\"]:\n    ff[k] = (ff[k + \"_L\"] + ff[k + \"_R\"]) / 2\nprint(\"free-flight movies:\", int((~df.perturbation).sum()), \"| with the pre-stim and stim wingbeats measurable:\", len(ff))\nprint(\"complete pre-stim wingbeats per wing found before onset:\", ff.n_pre_L.value_counts().sort_index().to_dict())\n# The 47 movies filed under both SS37246 > CsChrimson (i2 activation) and the CsChrimson control:\ncs = ff[ff.effector == \"CsChrimson\"]\nprint(\"\\nchange in stroke amplitude (O1a, degrees), CsChrimson movies by experiment:\")\nprint(cs.groupby([\"group\", \"experiment\"]).amp_a.agg([\"size\", \"median\"]).round(1).to_string())\n\"\"\", [\"finding-i2-activation-filed-as-control\"])\n\ncode(r\"\"\"\n# The optogenetic series and stimulus metadata.\nopto_vals = sorted({float(v) for m in movies for v in np.unique(m[\"opto\"])})\nprint(\"OptogeneticSeries values over all files:\", opto_vals, \"| unit:\", {m[\"opto_unit\"] for m in movies},\n      \"| rate:\", {m[\"opto_rate\"] for m in movies} if len({m['opto_rate'] for m in movies}) < 3 else \"varies\")\nprint(\"samples per file equal to the angle samples:\", all(len(m[\"opto\"]) == len(m[\"t\"]) for m in movies))\nprint(\"value before LED onset (t < 0), first file:\", float(movies[0][\"opto\"][movies[0][\"t\"] < 0][0]))\nprint(\"\\nexcitation wavelength by effector (nm):\")\nprint(df.assign(lam=[m[\"excitation_lambda\"] for m in movies]).groupby(\"effector\").lam.unique().to_string())\nprint(\"\\nsession description, one GtACR1 file:\", movies[int(df[df.effector == 'GtACR1'].idx.iloc[0])][\"session_description\"])\n\"\"\", [\"finding-optogenetic-metadata\"])\n\ncode(r\"\"\"\n# Time window held by the files against the windows the paper's analyses use.\nprint(\"first sample (ms):\", sorted({round(m['t'][0] * 1000, 2) for m in movies}))\nprint(\"last sample (ms): max\", round(max(m['t'][-1] for m in movies) * 1000, 2),\n      \"| files ending before 40 ms:\", int((df.t1 < 0.0399).sum()), \"| files starting after -10 ms:\", int((df.t0 > -0.00999).sum()))\nprint(\"paper: pre-stim = 4 wingbeats before onset (about 18 ms at 225 Hz); correction period 22 to 50 ms;\",\n      \"quasi-steady movies in view from -20 to 50 ms\")\nprint(\"complete wingbeats before onset per movie (left wing, free flight):\", ff.n_pre_L.describe()[[\"min\", \"50%\", \"max\"]].to_dict())\n\"\"\", [\"finding-time-window\"])\n\ncode(r\"\"\"\n# Counts per group against the paper's legends, and groups the paper has but the files do not.\npaper_n = {(\"control\", \"CsChrimson\", False): \"195 (Fig 2A, 2J, S1)\", (\"control\", \"GtACR1\", False): \"557 (Fig 2G) or 345 (Fig 2 S1)\",\n           (\"i1\", \"CsChrimson\", False): \"119\", (\"i2\", \"CsChrimson\", False): \"38\", (\"b3\", \"GtACR1\", False): \"139\",\n           (\"i1\", \"GtACR1\", False): \"100\", (\"i2\", \"GtACR1\", False): \"34\", (\"b3\", \"CsChrimson\", False): \"68\",\n           (\"control\", \"GtACR1\", True): \"17 (Fig 1I)\", (\"i1\", \"GtACR1\", True): \"one of 30, 50, 20, 30, 31, 12\",\n           (\"i2\", \"GtACR1\", True): \"one of 30, 50, 20, 30, 31, 12\", (\"b3\", \"GtACR1\", True): \"one of 30, 50, 20, 30, 31, 12\"}\ncnt = df.groupby([\"group\", \"effector\", \"perturbation\"]).size()\nfor k, v in paper_n.items():\n    print(f\"{k[0]:8s} {k[1]:10s} {'roll pert.' if k[2] else 'free flight':11s} files {cnt.get(k, 0):4d} | paper {v}\")\nprint(\"b1 and b2 (Kir2.1 roll perturbations, CsChrimson activation; Whitehead et al. 2022): files 0\")\nprint(\"genotypes in the files:\", sorted(df.genotype.unique()))\n\"\"\", [\"finding-group-counts\"])\n\ncode(r\"\"\"\n# Nothing in the files marks the magnetic pulse or tells perturbation movies from free flight.\nf0 = movies[int(df[df.perturbation].idx.iloc[0])]\nprint(\"acquisition objects:\", [\"BodyOrientation\", \"WingAngles\", \"OptogeneticSeries\"] + f0[\"videos\"])\nprint(\"session description of a roll perturbation movie:\", f0[\"session_description\"])\nprint(\"experiments by median roll excursion 15-30 ms (degrees):\")\ne = df.groupby([\"effector\", \"experiment\"]).agg(n=(\"idx\", \"size\"), ptp=(\"experiment_roll_ptp\", \"first\"))\nprint(\"  GtACR1 free flight:\", e.loc[\"GtACR1\"][e.loc[\"GtACR1\"].ptp <= roll.ROLL_PTP_THRESHOLD].ptp.round(1).to_dict())\nprint(\"  GtACR1 perturbation:\", e.loc[\"GtACR1\"][e.loc[\"GtACR1\"].ptp > roll.ROLL_PTP_THRESHOLD].ptp.round(1).to_dict())\nprint(\"  CsChrimson:\", e.loc[\"CsChrimson\"].ptp.round(1).to_dict())\n\"\"\", [\"finding-no-perturbation-marker\"])\n\ncode(r\"\"\"\n# The sign of the roll angle, which the files do not document. Per wingbeat, the quasi-steady roll\n# torque of the two labelled wings (code geometry: body +y is the left side) against the mean roll\n# acceleration measured over the same wingbeat. Wingbeats after the pulse (start >= 22 ms) of\n# perturbation movies, and all wingbeats of 40 free-flight control movies.\nP = roll.qs_params()\nrs_rows = []\nsel_ids = list(df[df.perturbation].idx) + list(df[(~df.perturbation) & (df.group == \"control\") & (df.effector == \"GtACR1\")].idx[:40])\nfor i in sel_ids:\n    m = movies[i]; t = m[\"t\"]\n    wb = roll.movie_wingbeats(m)\n    acc = np.gradient(np.gradient(m[\"roll_b\"], t), t)\n    for _, w in wb[\"R\"].iterrows():\n        ov = np.minimum(wb[\"L\"].end, w.end) - np.maximum(wb[\"L\"].start, w.start)\n        if len(ov) == 0 or ov.max() < 0.6 * (w.end - w.start):\n            continue\n        wl = wb[\"L\"].loc[ov.idxmax()]\n        tq = sum(roll.wing_torque(*[roll.wingbeat_profiles(m, s, a, b)[v] for v in (\"stroke\", \"dev\", \"wpitch\")],\n                                  b - a, s, P)[0] for s, a, b in ((\"R\", w.start, w.end), (\"L\", wl.start, wl.end)))\n        sel = (t >= w.start) & (t <= w.end)\n        rs_rows.append(dict(pert=bool(df.perturbation[i]), start=w.start, torque_x=tq[0], roll_acc=acc[sel].mean()))\nrs = pd.DataFrame(rs_rows)\nfor name, d in ((\"perturbation, start >= 22 ms\", rs[rs.pert & (rs.start >= 0.022)]), (\"free flight\", rs[~rs.pert])):\n    r = spearmanr(d.torque_x, d.roll_acc)\n    print(f\"{name}: {len(d)} wingbeats, Spearman rho(model roll torque, measured roll acceleration) = {r.statistic:.2f}, p = {r.pvalue:.1e}\")\n\"\"\", [\"roll-sign\", \"finding-roll-sign-undocumented\"])\n\ncode(r\"\"\"\n# Labels: the control line's name, the strain string, age and one experiment date.\nprint(\"genotypes:\", sorted(df.genotype.unique()))\nprint(\"strain strings:\", sorted({m['subject_id'][:0] + movies[i]['genotype'] for i, m in enumerate(movies)})[:0] or \"see genotype\")\nprint(\"CsChrimson control session ids, first:\", movies[int(df[(df.group == 'control') & (df.effector == 'CsChrimson')].idx.iloc[0])][\"session_id\"])\nprint(\"experiment dates of SS98650 > GtACR1:\", sorted(df[df.genotype == 'SS98650/UAS-GtACR1'].date.unique()),\n      \"| experiment numbers:\", sorted(df[df.genotype == 'SS98650/UAS-GtACR1'].expr.unique()))\n\"\"\", [\"finding-labels\"])\n\nmd(r\"\"\"\n### Clock check\n\nThe angle series share one time base in every file. Whether t = 0 is the LED onset, and whether\nthe magnetic pulse falls at 15 to 22 ms, is checked with contrasts. For LED onset: stroke\namplitude per wingbeat for i1 activation and the CsChrimson control, by the wingbeat's start\ntime, should differ only after 0. For the pulse: the mean absolute roll rate in perturbation and\nfree-flight movies, by time bin, should separate only from about 15 ms.\n\"\"\")\n\ncode(r\"\"\"\ndef amp_by_time(ids, bins):\n    rows = []\n    for i in ids:\n        wb = roll.movie_wingbeats(movies[i])\n        for s in \"LR\":\n            w = wb[s]\n            rows += [(b0, a) for b0, a in zip(np.digitize(w.start, bins), w.amp_a)]\n    d = pd.DataFrame(rows, columns=[\"bin\", \"amp\"])\n    return d.groupby(\"bin\").amp.median()\n\nbins = np.array([-0.010, -0.005, 0.0, 0.005, 0.010, 0.015, 0.020, 0.025, 0.030, 0.035])\ni1a = df[(df.group == \"i1\") & (df.effector == \"CsChrimson\")].idx\nctl = df[(df.group == \"control\") & (df.effector == \"CsChrimson\") & (df.n_copies == 1)].idx\ntab = pd.DataFrame({\"i1_activation\": amp_by_time(i1a, bins), \"control\": amp_by_time(ctl, bins)})\ntab.index = [f\"{bins[b - 1] * 1000:.0f} to {bins[b] * 1000 if b < len(bins) else 40:.0f} ms\" if b > 0 else \"< -10 ms\" for b in tab.index]\ntab[\"difference\"] = tab.i1_activation - tab.control\nprint(\"median stroke amplitude (O1a, degrees) of wingbeats starting in each bin:\")\nprint(tab.round(1).to_string())\n\ndef roll_rate(ids):\n    out = []\n    for i in ids:\n        m = movies[i]\n        if len(m[\"t\"]) != 401:\n            continue\n        out.append(np.abs(np.gradient(m[\"roll_b\"], m[\"t\"])))\n    return np.median(np.array(out), 0)\n\ntt = movies[int(df[df.full].idx.iloc[0])][\"t\"]\nrp = roll_rate(df[df.perturbation & (df.n_copies == 1)].idx)\nrf = roll_rate(df[(~df.perturbation) & (df.effector == \"GtACR1\")].idx)\nedges = np.arange(-0.010, 0.0401, 0.005)\nprint(\"\\nmedian |roll rate| (degrees/s) in 5 ms bins:\")\nfor a, b in zip(edges[:-1], edges[1:]):\n    s = (tt >= a) & (tt < b)\n    print(f\"  {a * 1000:5.0f} to {b * 1000:3.0f} ms: perturbation {rp[s].mean():7.0f} | free flight {rf[s].mean():6.0f}\")\n\"\"\", [\"clock-check\"])\n\nmd(r\"\"\"\n## Roll perturbations: per-movie measures\n\nFor every roll perturbation movie: the upper wing (from the sign of the roll change, cell\n`roll-sign`), the pre-perturbation wingbeat (the last ending before LED onset) and the peak\ncorrective wingbeat (minimum upper-wing stroke amplitude among wingbeats within 22 to 40 ms), under\nboth stroke amplitude readings (O1). Movies where these wingbeats cannot be found are dropped.\n\"\"\")\n\ncode(r\"\"\"\npert_rows = []\ndropped = []\nfor _, r in df[df.perturbation].iterrows():\n    m = movies[r.idx]\n    for o1 in (\"amp_a\", \"amp_b\"):\n        c = roll.roll_correction(m, o1)\n        if c is None:\n            dropped.append((r.group, o1, r.path.split('/')[1]))\n            continue\n        pert_rows.append(dict(\n            idx=r.idx, group=r.group, experiment=r.experiment, dup=r.n_copies > 1, o1=o1, upper=c[\"upper\"],\n            roll_change=c[\"roll_change\"], cor_start=c[\"cor_upper\"].start,\n            d_upper=c[\"cor_upper\"][o1] - c[\"pre_upper\"][o1], d_lower=c[\"cor_lower\"][o1] - c[\"pre_lower\"][o1],\n            d_peak_upper=c[\"cor_upper\"].pitch_peak - c[\"pre_upper\"].pitch_peak,\n            d_peak_lower=c[\"cor_lower\"].pitch_peak - c[\"pre_lower\"].pitch_peak,\n            d_pamp_upper=c[\"cor_upper\"].pitch_amp - c[\"pre_upper\"].pitch_amp,\n            d_pamp_lower=c[\"cor_lower\"].pitch_amp - c[\"pre_lower\"].pitch_amp))\npert = pd.DataFrame(pert_rows)\nprint(\"perturbation movies:\", int(df.perturbation.sum()), \"| measured (O1a):\", int((pert.o1 == \"amp_a\").sum()),\n      \"| (O1b):\", int((pert.o1 == \"amp_b\").sum()))\nprint(\"dropped:\", dropped)\nprint(\"\\nby group (O1a): n, upper wing side, median roll change (degrees), median start of the peak corrective wingbeat (ms)\")\npa = pert[pert.o1 == \"amp_a\"]\nprint(pa.groupby(\"group\").agg(n=(\"idx\", \"size\"), upper_left=(\"upper\", lambda u: int((u == \"L\").sum())),\n      roll_change=(\"roll_change\", \"median\"), cor_start_ms=(\"cor_start\", lambda x: 1000 * np.median(x))).round(1).to_string())\n\"\"\")\n\nmd(r\"\"\"\n## fig1ij-stroke-amplitude-asymmetry\n\n> Across roll perturbations of genetic control flies, the upper wing's stroke amplitude decreases\n> markedly from the pre-perturbation to the peak corrective wingbeat, and the lower wing's stroke\n> amplitude increases by a smaller but significant amount.\n\nControl movies: SS01062 > UAS-GtACR1 roll perturbations. The criterion's two readings of the\ncontrol set (all control perturbation movies, or the 17 of Figure 1I) are the same movies here.\nTests: (a) two-sided Wilcoxon signed-rank, (b) 95% bootstrap CI of the mean (10000 resamples, the\nclaim's seed and four more).\n\"\"\")\n\ncode(r\"\"\"\nCLAIM = \"fig1ij-stroke-amplitude-asymmetry\"\nseed = zlib.crc32(f\"{PAPER}/{CLAIM}\".encode())\nctl_p = pert[(pert.group == \"control\")]\nres_1ij = {}\nfor o1 in (\"amp_a\", \"amp_b\"):\n    d = ctl_p[ctl_p.o1 == o1]\n    print(f\"O1 reading {o1}: n = {len(d)} movies\")\n    for col in (\"d_upper\", \"d_lower\"):\n        x = d[col].to_numpy()\n        w = wilcoxon(x)\n        cis = [roll.bootstrap_mean_ci(x, np.random.default_rng(seed + k)) for k in (0, 1000, 2000, 3000, 4000)]\n        res_1ij[(o1, col)] = (x.mean(), w.pvalue, cis[0])\n        print(f\"  {col:8s} mean {x.mean():6.1f}  median {np.median(x):6.1f}  range {x.min():6.1f} to {x.max():6.1f} deg | \"\n              f\"Wilcoxon p = {w.pvalue:.2g} | 95% CI {cis[0][0]:.1f} to {cis[0][1]:.1f}; \"\n              f\"over five seeds lower bound {min(c[0] for c in cis):.1f} to {max(c[0] for c in cis):.1f}, upper bound {min(c[1] for c in cis):.1f} to {max(c[1] for c in cis):.1f}\")\n    print(f\"  movies with upper decrease: {(d.d_upper < 0).sum()} of {len(d)}; with lower increase: {(d.d_lower > 0).sum()} of {len(d)}\")\n    print(f\"  |mean upper change| > |mean lower change|: {abs(d.d_upper.mean()) > abs(d.d_lower.mean())}\")\nprint(\"\\nper experiment (O1a), median change:\")\nprint(ctl_p[ctl_p.o1 == \"amp_a\"].groupby(\"experiment\")[[\"d_upper\", \"d_lower\"]].agg([\"size\", \"median\"]).round(1).to_string())\n\"\"\", [\"claim:fig1ij-stroke-amplitude-asymmetry\"])\n\nmd(r\"\"\"\n**Result: the upper wing's stroke amplitude decreases in every control movie and significantly\nunder both tests and both amplitude readings; the lower wing's mean change is positive but not\nsignificant under either test (Wilcoxon p above 0.05, bootstrap interval including zero). The\nclaim holds only in its upper-wing part, which the criterion calls partially reproduced.**\n\"\"\")\n\nmd(r\"\"\"\n## fig1lm-wing-pitch-changes\n\n> During roll correction in genetic controls the peak wing pitch angle of the upper wing decreases,\n> consistently across perturbations, and the amplitude of the lower wing's pitch angle decreases\n> slightly.\n\"\"\")\n\ncode(r\"\"\"\nCLAIM = \"fig1lm-wing-pitch-changes\"\nseed = zlib.crc32(f\"{PAPER}/{CLAIM}\".encode())\nfor o1 in (\"amp_a\", \"amp_b\"):\n    d = ctl_p[ctl_p.o1 == o1]\n    x, y = d.d_peak_upper.to_numpy(), d.d_pamp_lower.to_numpy()\n    cis = [roll.bootstrap_mean_ci(x, np.random.default_rng(seed + k)) for k in (0, 1000, 2000, 3000, 4000)]\n    print(f\"peak corrective wingbeat chosen under O1 {o1}: n = {len(d)}\")\n    print(f\"  upper peak wing pitch change: mean {x.mean():.1f}, median {np.median(x):.1f}, range {x.min():.1f} to {x.max():.1f} deg;\"\n          f\" Wilcoxon p = {wilcoxon(x).pvalue:.2g}; 95% CI {cis[0][0]:.1f} to {cis[0][1]:.1f}\"\n          f\" (upper bound over five seeds {min(c[1] for c in cis):.2f} to {max(c[1] for c in cis):.2f});\"\n          f\" decreases in {(x < 0).sum()} of {len(x)} movies\")\n    print(f\"  lower wing pitch amplitude change: mean {y.mean():.1f}, median {np.median(y):.1f} deg; Wilcoxon p = {wilcoxon(y).pvalue:.2g}\")\n\"\"\", [\"claim:fig1lm-wing-pitch-changes\"])\n\nmd(r\"\"\"\n**Result: see the numbers above; the outcome is in the summary.**\n\"\"\")\n\nmd(r\"\"\"\n## fig1n-upper-stroke-unchanged-by-inhibition, fig1o, fig1pq\n\n> Inhibiting any one of the i1, i2, b3, b1 or b2 motor neurons leaves the decrease in upper-wing\n> stroke amplitude during roll correction similar to that of controls. (1O: lower wing; 1P, 1Q:\n> peak wing pitch of each wing.)\n\nKruskal-Wallis with Bonferroni correction, alpha 0.05, under O3(a) (each group against control,\nBonferroni over the three groups the dataset has; the paper's five comparisons shown too) and\nO3(b) (one omnibus test, Bonferroni over the four panels N to Q). The b1 and b2 groups are not in\nthe dataset. The 21 i1 perturbation movies are all also filed under i2 (cell\n`finding-duplicate-recordings`): the groups are tested as filed, and with each shared movie\ncounted once, in i2 (i1 then empty) or in i1.\n\"\"\")\n\ncode(r\"\"\"\ndef inhibition_tests(col, o1=\"amp_a\"):\n    d = pert[pert.o1 == o1]\n    variants = {\n        \"as filed\": {g: d[d.group == g][col].to_numpy() for g in [\"control\", \"i1\", \"i2\", \"b3\"]},\n        \"shared movies in i2 only\": {\"control\": d[d.group == \"control\"][col].to_numpy(),\n                                     \"i2\": d[d.group == \"i2\"][col].to_numpy(),\n                                     \"b3\": d[(d.group == \"b3\") & ~d.dup][col].to_numpy()},\n        \"shared movies in i1 only\": {\"control\": d[d.group == \"control\"][col].to_numpy(),\n                                     \"i1\": d[d.group == \"i1\"][col].to_numpy(),\n                                     \"i2\": d[(d.group == \"i2\") & ~d.dup][col].to_numpy(),\n                                     \"b3\": d[(d.group == \"b3\") & ~d.dup][col].to_numpy()},\n    }\n    out = {}\n    for name, vals in variants.items():\n        a = roll.kw_against_control(vals, \"control\")\n        a5 = roll.kw_against_control(vals, \"control\", n_comparisons=5)\n        p, pb = roll.kw_omnibus(vals, n_panels=4)\n        out[name] = (a, p, pb)\n        print(f\"  [{name}] O3(a): \" + \"; \".join(f\"{r.group} n={r.n} median {r.median:.1f} (control {r.control_median:.1f}) p={r.p:.3g} p_bonf={r.p_bonf:.3g} (x5: {min(1, r.p * 5):.3g})\" for r in a.itertuples())\n              + f\" | O3(b) omnibus p={p:.3g}, x4 panels {pb:.3g}\")\n    return out\n\nfig1_results = {}\nfor col, label in [(\"d_upper\", \"1N upper stroke amplitude change\"), (\"d_lower\", \"1O lower stroke amplitude change\"),\n                   (\"d_peak_upper\", \"1P upper peak wing pitch change\"), (\"d_peak_lower\", \"1Q lower peak wing pitch change\")]:\n    for o1 in (\"amp_a\", \"amp_b\"):\n        print(f\"{label}, O1 {o1}:\")\n        fig1_results[(col, o1)] = inhibition_tests(col, o1)\n\"\"\", [\"claim:fig1n-upper-stroke-unchanged-by-inhibition\", \"claim:fig1o-lower-stroke-unchanged-by-inhibition\",\n      \"claim:fig1pq-wing-pitch-unchanged-by-inhibition\"])\n\ncode(r\"\"\"\nprint(\"per experiment, median upper and lower stroke change (O1a):\")\nprint(pert[pert.o1 == \"amp_a\"].groupby([\"group\", \"experiment\"])[[\"d_upper\", \"d_lower\", \"d_peak_upper\"]].median().round(1).to_string())\n\"\"\", [\"claim:fig1n-upper-stroke-unchanged-by-inhibition\"])\n\nmd(r\"\"\"\n**Result: see the numbers above; the outcomes are in the summary.**\n\"\"\")\n\nmd(r\"\"\"\n## figs1-2-controller-gains-unchanged\n\n> Fitting the proportional-integral roll controller of Beatus et al. (2015) to each perturbation,\n> none of its parameters (integral gain, proportional gain, time delay) changes significantly\n> across the motor-neuron inhibition conditions.\n\nThe code's fit (helper `controller_fit`), window 5 to 40 ms (the files end at 40 ms), fits at the\n2 ms lower bound excluded (Methods). Main: rho minus its value at the pulse onset, as the claims\nfile writes the model; variant: rho itself, as the code does for roll.\n\"\"\")\n\ncode(r\"\"\"\nfit_rows = []\nfor _, r in df[df.perturbation].iterrows():\n    for sub in (True, False):\n        f = roll.controller_fit(movies[r.idx], subtract_initial=sub)\n        f.update(idx=r.idx, group=r.group, dup=r.n_copies > 1, subtract=sub)\n        fit_rows.append(f)\nfits = pd.DataFrame(fit_rows)\nfor sub in (True, False):\n    d = fits[fits.subtract == sub]\n    print(f\"model with rho {'minus rho(15 ms)' if sub else 'as is (code)'}: fits {int(d.ok.sum())} of {len(d)};\"\n          f\" at the 2 ms bound (excluded): {int(d.at_lower_bound.fillna(False).sum())}\")\n    k = d[d.ok & ~d.at_lower_bound.fillna(False).astype(bool)]\n    print(k.groupby(\"group\")[[\"K_i\", \"K_p\", \"dT\"]].agg([\"size\", \"median\"]).round(4).to_string())\n    for par in (\"K_i\", \"K_p\", \"dT\"):\n        for name, vals in {\n            \"as filed\": {g: k[k.group == g][par].to_numpy() for g in [\"control\", \"i1\", \"i2\", \"b3\"]},\n            \"shared movies in i2 only\": {\"control\": k[k.group == \"control\"][par].to_numpy(), \"i2\": k[k.group == \"i2\"][par].to_numpy(),\n                                         \"b3\": k[(k.group == \"b3\") & ~k.dup][par].to_numpy()},\n        }.items():\n            a = roll.kw_against_control(vals, \"control\")\n            p, pb = roll.kw_omnibus(vals, n_panels=3)\n            print(f\"  {par} [{name}] O3(a): \" + \"; \".join(f\"{r.group} p_bonf={r.p_bonf:.3g}\" for r in a.itertuples())\n                  + f\" | O3(b) omnibus p={p:.3g}, x3 panels {pb:.3g}\")\n\"\"\", [\"claim:figs1-2-controller-gains-unchanged\"])\n\nmd(r\"\"\"\n**Result: see the numbers above; the outcome is in the summary.**\n\"\"\")\n\nmd(r\"\"\"\n## Free flight (Figure 2): per-movie changes\n\nChanges per movie as O4 defines them: mean over the stim wingbeats (4th to 7th after onset) minus\nmean over the pre-stim wingbeats (the files hold one or two before onset, not four), both wings\naveraged (O4a) or entered as two values (O4b). Body angles: (a) onset to 40 ms (the files end\nthere, not 45 ms), (b) stim-period mean minus pre-stim mean.\n\nControls. The CsChrimson control is read three ways: (A) every file filed as SS010162 > CsChrimson,\n(B) without the 47 recordings also filed as i2 activation, which show the i2 activation phenotype\n(cell `finding-i2-activation-filed-as-control`), (C) experiments Expr_46 and Expr_83 alone, whose\n195 files are the paper's count. B is adopted (each recording counted once, in the group its data\nsupport). The GtACR1 control is the 167 free-flight SS01062 > GtACR1 files.\n\"\"\")\n\ncode(r\"\"\"\ndef fig2_values(group, effector, measure, o4=\"a\", control_reading=\"B\"):\n    d = ff[(ff.group == group) & (ff.effector == effector)]\n    if group == \"control\" and effector == \"CsChrimson\":\n        if control_reading == \"B\":\n            d = d[~d.dup]\n        elif control_reading == \"C\":\n            d = d[d.experiment.isin([\"22082019/Expr_46\", \"23082021/Expr_83\"])]\n    if measure in (\"amp_a\", \"amp_b\", \"pitch_peak\", \"pitch_amp\") and o4 == \"b\":\n        return np.concatenate([d[measure + \"_L\"].to_numpy(), d[measure + \"_R\"].to_numpy()])\n    return d[measure].to_numpy()\n\nprint(\"free-flight movies measured, by group:\")\nprint(ff.groupby([\"group\", \"effector\", \"dup\"]).size().to_string())\n\ndef compare(group, effector, ctl_eff, measures, ncomp=3, control_reading=\"B\", o4s=(\"a\", \"b\")):\n    rows = []\n    for meas in measures:\n        for o4 in (o4s if meas in (\"amp_a\", \"amp_b\", \"pitch_peak\", \"pitch_amp\") else (\"a\",)):\n            x = fig2_values(group, effector, meas, o4)\n            c = fig2_values(\"control\", ctl_eff, meas, o4, control_reading)\n            a = roll.kw_against_control({\"g\": x, \"c\": c}, \"c\", n_comparisons=ncomp).iloc[0]\n            rows.append(dict(measure=meas, o4=o4, n=len(x), mean=np.nanmean(x), median=np.nanmedian(x),\n                             control_n=len(c), control_mean=np.nanmean(c), control_median=np.nanmedian(c),\n                             p=a.p, p_bonf=a.p_bonf))\n    return pd.DataFrame(rows)\n\nMEAS = [\"amp_a\", \"amp_b\", \"pitch_peak\", \"pitch_amp\", \"pitch_b_end\", \"pitch_b_period\", \"roll_b_end\", \"roll_b_period\", \"yaw_b_end\", \"yaw_b_period\"]\n\"\"\")\n\nmd(r\"\"\"\n## fig2abc-i1-activation\n\n> Optogenetic activation of the i1 motor neuron in free flight pitches flies steeply down, leaves\n> body roll and yaw mostly unchanged, and greatly decreases wing stroke amplitude, with decreases in\n> the peak and amplitude of the wing pitch angle.\n\nBonferroni over the three manipulated groups of Figure 2J in the dataset (i1, i2 activation, b3\ninhibition) under O3(a); the omnibus O3(b) is in the fig2jk section.\n\"\"\")\n\ncode(r\"\"\"\nfor cr in (\"B\", \"A\", \"C\"):\n    t = compare(\"i1\", \"CsChrimson\", \"CsChrimson\", MEAS, control_reading=cr)\n    print(f\"i1 activation against CsChrimson control, reading {cr}:\")\n    print(t.round(4).to_string(index=False))\n\"\"\", [\"claim:fig2abc-i1-activation\"])\n\nmd(r\"\"\"\n**Result: see the numbers above; the outcome is in the summary.**\n\"\"\")\n\nmd(r\"\"\"\n## fig2def-i2-activation\n\n> Activation of the i2 motor neuron gives results very similar to i1, a drop in body pitch with\n> decreased stroke amplitude and decreased peak and amplitude of wing pitch.\n\nThe 47 files of i2 activation are the same recordings as 47 of the control files. Under control\nreading A the same recordings sit on both sides of the test.\n\"\"\")\n\ncode(r\"\"\"\nfor cr in (\"B\", \"A\", \"C\"):\n    t = compare(\"i2\", \"CsChrimson\", \"CsChrimson\", MEAS, control_reading=cr)\n    print(f\"i2 activation against CsChrimson control, reading {cr}:\")\n    print(t.round(4).to_string(index=False))\n\"\"\", [\"claim:fig2def-i2-activation\"])\n\nmd(r\"\"\"\n**Result: see the numbers above; the outcome is in the summary.**\n\"\"\")\n\nmd(r\"\"\"\n## fig2ghi-b3-inhibition\n\n> Optogenetic inhibition of the b3 motor neuron has the opposite effect, flies pitch slightly up and\n> increase their stroke amplitude, with a comparatively small effect on wing pitch.\n\nControls: (a) the GtACR1 control (panel G), (b) the CsChrimson control (panel J), reading B.\n\"\"\")\n\ncode(r\"\"\"\nfor ctl_eff in (\"GtACR1\", \"CsChrimson\"):\n    t = compare(\"b3\", \"GtACR1\", ctl_eff, MEAS)\n    print(f\"b3 inhibition against the {ctl_eff} control:\")\n    print(t.round(4).to_string(index=False))\ni1_pk = np.nanmedian(fig2_values(\"i1\", \"CsChrimson\", \"pitch_peak\"))\nb3_pk = np.nanmedian(fig2_values(\"b3\", \"GtACR1\", \"pitch_peak\"))\nprint(f\"\\nmedian change in peak wing pitch: b3 inhibition {b3_pk:.2f}, i1 activation {i1_pk:.2f} deg;\"\n      f\" |b3| < |i1|: {abs(b3_pk) < abs(i1_pk)}\")\n\"\"\", [\"claim:fig2ghi-b3-inhibition\"])\n\nmd(r\"\"\"\n**Result: see the numbers above; the outcome is in the summary.**\n\"\"\")\n\nmd(r\"\"\"\n## fig2s1-no-effect-other-manipulations\n\n> Inhibition of i1 or i2 and activation of b3 have no significant effect on the flies' wing or body\n> motions; in particular b3 activation does not significantly shorten the stroke.\n\nThere are no b3 activation files. i1 and i2 inhibition are tested against the GtACR1 control\n(each group's own effector's control, reading a; and reading b, the GtACR1 control for all, are\nthe same here), Bonferroni over the three groups of the supplement.\n\"\"\")\n\ncode(r\"\"\"\nfor g in (\"i1\", \"i2\"):\n    t = compare(g, \"GtACR1\", \"GtACR1\", [\"amp_a\", \"amp_b\", \"pitch_peak\", \"pitch_b_end\", \"pitch_b_period\"])\n    print(f\"{g} inhibition against the GtACR1 control:\")\n    print(t.round(4).to_string(index=False))\nvals = {g: fig2_values(g, \"GtACR1\", \"amp_a\") for g in (\"control\", \"i1\", \"i2\")}\np, pb = roll.kw_omnibus(vals, n_panels=2)\nprint(f\"\\nomnibus (O3b) over control, i1 and i2 inhibition, stroke amplitude O1a: p = {p:.3g}, x2 panels {pb:.3g}\")\nvals = {g: fig2_values(g, \"GtACR1\", \"pitch_peak\") for g in (\"control\", \"i1\", \"i2\")}\np, pb = roll.kw_omnibus(vals, n_panels=2)\nprint(f\"omnibus (O3b), peak wing pitch: p = {p:.3g}, x2 panels {pb:.3g}\")\n\"\"\", [\"claim:fig2s1-no-effect-other-manipulations\"])\n\nmd(r\"\"\"\n**Result: see the numbers above; the outcome is in the summary.**\n\"\"\")\n\nmd(r\"\"\"\n## fig2jk-two-functional-groups\n\n> The muscles fall into functional groups for the wing stroke, i1, i2 and b3 reduce the stroke\n> amplitude or keep it from increasing, while b1 and b2 increase it; i1 and i2 also change wing\n> pitch in the way seen during roll corrections.\n\nThe b1 and b2 activation data are not in the dataset. Omnibus (O3b) over the groups of panel J\nthat the dataset has, with the panel J control (CsChrimson, reading B).\n\"\"\")\n\ncode(r\"\"\"\nfor meas in (\"amp_a\", \"pitch_peak\"):\n    vals = {\"control\": fig2_values(\"control\", \"CsChrimson\", meas), \"i1\": fig2_values(\"i1\", \"CsChrimson\", meas),\n            \"i2\": fig2_values(\"i2\", \"CsChrimson\", meas), \"b3\": fig2_values(\"b3\", \"GtACR1\", meas)}\n    p, pb = roll.kw_omnibus(vals, n_panels=2)\n    print(f\"{meas}: medians \" + \", \".join(f\"{k} {np.nanmedian(v):.1f} (n={len(v)})\" for k, v in vals.items())\n          + f\" | omnibus p = {p:.3g}, x2 panels {pb:.3g}\")\n\"\"\", [\"claim:fig2jk-two-functional-groups\"])\n\nmd(r\"\"\"\n**Result: see the numbers above; the outcome is in the summary.**\n\"\"\")\n\nmd(r\"\"\"\n## Quasi-steady model (Figures 3 and 4)\n\nModel and constants as the code fixes them, wing area by the Methods' ellipse (the code's area is a\nvariant). A check of the model on the data: the wingbeat-mean force of both wings against the\nfly's weight (body mass from the code, 2.796e-7 + span x 4.982e-4 kg).\n\nMovies by O5: (a) every movie of the condition, judged by the majority; (b) the condition's average\nwingbeats. Criterion 1 of the Methods (in view from -20 to 50 ms) cannot be checked as the files\nhold -10 to 40 ms: full-length files are used. Criterion 2 (no volitional maneuver) has no\ndefinition and is not applied.\n\nContrasts (O6): the y-contrast averaged over x (a), at x = 0 (b), at x = 1 (c); the x-contrast\nlikewise along x (mean over y, at y = 0, at y = 1), paired with (a), (b), (c). \"Little\" is (i)\nbelow 5e-10 N m, or (ii) below a quarter of the largest contrast (y or x, any panel) of the same\ntorque in the same analysis. The corrective sign is that of the torque change with all six\nvariables at 100% in the Figure 3 analysis.\n\"\"\")\n\ncode(r\"\"\"\nP_ell = roll.qs_params(\"ellipse\")\nP_code = roll.qs_params(\"code\")\nVARS6 = [(\"L\", \"stroke\"), (\"R\", \"stroke\"), (\"R\", \"wpitch\"), (\"L\", \"wpitch\"), (\"R\", \"dev\"), (\"L\", \"dev\")]\nNAMES = {(\"L\", \"stroke\"): \"lower stroke (3D)\", (\"R\", \"stroke\"): \"upper stroke (3E)\", (\"R\", \"wpitch\"): \"upper pitch (3F)\",\n         (\"L\", \"wpitch\"): \"lower pitch (S2A)\", (\"R\", \"dev\"): \"upper deviation (S2B)\", (\"L\", \"dev\"): \"lower deviation (S2C)\"}\nREAD = {\"a\": (\"y_mean\", \"x_mean\"), \"b\": (\"y_x0\", \"x_y0\"), \"c\": (\"y_x1\", \"x_y1\")}\nMG = (2.796e-7 + 0.002125 * 4.982e-4) * 9.8\n\ndef fig3_profiles(i):\n    m = movies[i]\n    c = roll.roll_correction(m, \"amp_a\")\n    if c is None:\n        return None\n    up = c[\"upper\"]; lo = \"L\" if up == \"R\" else \"R\"\n    pre, post = {}, {}\n    for slot, side, a, b in ((\"R\", up, c[\"pre_upper\"], c[\"cor_upper\"]), (\"L\", lo, c[\"pre_lower\"], c[\"cor_lower\"])):\n        p0 = roll.wingbeat_profiles(m, side, a.start, a.end)\n        p1 = roll.wingbeat_profiles(m, side, b.start, b.end)\n        for v in p0:\n            pre[(slot, v)], post[(slot, v)] = p0[v], p1[v]\n    T = np.mean([c[\"pre_upper\"].end - c[\"pre_upper\"].start, c[\"cor_upper\"].end - c[\"cor_upper\"].start])\n    return pre, post, T\n\ndef fig3_analysis(pre, post, T, P):\n    out = {}\n    for y in VARS6:\n        out[y] = roll.contrasts(pre, post, T, y, [v for v in VARS6 if v != y], P)\n    return out\n\ndef little(val, largest, rule):\n    return abs(val) < 5e-10 if rule == \"i\" else abs(val) < 0.25 * largest\n\ndef largest_contrast(an, ax, rd):\n    ky, kx = READ[rd]\n    return max(max(abs(r[f\"{ax}_{ky}\"]), abs(r[f\"{ax}_{kx}\"])) for r in an.values())\n\nctl_ids = [i for i in df[df.perturbation & (df.group == \"control\") & df.full].idx]\nf3 = {}\nfor i in ctl_ids:\n    pr = fig3_profiles(i)\n    if pr is not None:\n        f3[i] = pr\nprint(\"control perturbation movies, full length:\", len(ctl_ids), \"| with both wingbeats:\", len(f3))\n# weight check\nFz = [roll.mean_force(pre, T, P_ell) for pre, post, T in f3.values()]\nFc = [roll.mean_force(pre, T, P_code) for pre, post, T in f3.values()]\nmag = lambda F: np.linalg.norm(F)\nprint(f\"wingbeat-mean force / weight, pre-perturbation wingbeats: ellipse area median {np.median([mag(F) / MG for F in Fz]):.2f};\"\n      f\" code's area median {np.median([mag(F) / MG for F in Fc]):.2f}\")\n# average wingbeats (O5b)\navg_pre = {k: np.mean([v[0][k] for v in f3.values()], 0) for k in VARS6 + [(\"R\", \"dev\")]}\navg_post = {k: np.mean([v[1][k] for v in f3.values()], 0) for k in VARS6}\navg_T = float(np.mean([v[2] for v in f3.values()]))\nan3 = {\"b\": {}, \"a\": {}}\nfor area, P in ((\"ellipse\", P_ell), (\"code\", P_code)):\n    an3[\"b\"][area] = fig3_analysis(avg_pre, avg_post, avg_T, P)\n    an3[\"a\"][area] = {i: fig3_analysis(*v, P) for i, v in f3.items()}\nprint(\"\\nO5(b) average wingbeats, ellipse area: contrasts in 1e-10 N m\")\nrows = []\nfor y, r in an3[\"b\"][\"ellipse\"].items():\n    rows.append(dict(variable=NAMES[y], **{k: r[k] * 1e10 for k in r if k != \"grid\"}))\nprint(pd.DataFrame(rows).round(2).to_string(index=False))\n\"\"\", [\"qs-fig3\"])\n\ncode(r\"\"\"\ndef fig3_verdicts(an):\n    # Per analysis (one movie or the average), the four claims' conditions under each O6 reading.\n    roll_sign = np.sign(an[(\"R\", \"stroke\")][\"roll_all\"])\n    z_sign = np.sign(an[(\"R\", \"stroke\")][\"z_all\"])\n    out = {}\n    for rd, (ky, kx) in READ.items():\n        for rule in (\"i\", \"ii\"):\n            L_roll = largest_contrast(an, \"roll\", rd)\n            L_z = largest_contrast(an, \"z\", rd)\n            yc = {v: an[v][f\"roll_{ky}\"] for v in VARS6}\n            xc = {v: an[v][f\"roll_{kx}\"] for v in VARS6}\n            zc = {v: an[v][f\"z_{ky}\"] for v in VARS6}\n            de = all(abs(yc[v]) < abs(xc[v]) for v in ((\"L\", \"stroke\"), (\"R\", \"stroke\")))\n            f = (np.sign(yc[(\"R\", \"wpitch\")]) == roll_sign) and all(abs(yc[(\"R\", \"wpitch\")]) > abs(yc[v]) for v in VARS6 if v != (\"R\", \"wpitch\"))\n            hj = (all(np.sign(zc[v]) == z_sign and not little(zc[v], L_z, rule) for v in ((\"L\", \"stroke\"), (\"R\", \"stroke\")))\n                  and little(zc[(\"R\", \"wpitch\")], L_z, rule))\n            s2 = all(little(yc[v], L_roll, rule) and little(zc[v], L_z, rule) for v in ((\"L\", \"wpitch\"), (\"R\", \"dev\"), (\"L\", \"dev\")))\n            out[(rd, rule)] = dict(fig3de=de, fig3f=f, fig3hj=hj, fig3s2=s2)\n    return out\n\nfor area in (\"ellipse\", \"code\"):\n    print(f\"=== wing area: {area}\")\n    vb = pd.DataFrame(fig3_verdicts(an3[\"b\"][area])).T\n    print(\"O5(b) average wingbeats: condition met, by O6 reading (contrast a/b/c, little i/ii)\")\n    print(vb.to_string())\n    va = {i: fig3_verdicts(a) for i, a in an3[\"a\"][area].items()}\n    frac = pd.DataFrame({k: pd.DataFrame({i: v[k] for i, v in va.items()}).T.mean() for k in vb.index}).T\n    print(f\"O5(a) fraction of the {len(va)} movies meeting each condition (majority = above 0.5):\")\n    print(frac.round(2).to_string())\n\"\"\", [\"claim:fig3de-stroke-amplitude-little-roll-torque\", \"claim:fig3f-upper-wing-pitch-drives-roll-torque\",\n      \"claim:fig3hj-stroke-amplitude-drives-z-torque\", \"claim:fig3s2-other-variables-small-torque\"])\n\ncode(r\"\"\"\n# The contrasts behind the verdicts, per movie (O5a, ellipse area, reading a), in 1e-10 N m.\nrows = []\nfor i, an in an3[\"a\"][\"ellipse\"].items():\n    r = dict(movie=i, roll_all=an[(\"R\", \"stroke\")][\"roll_all\"] * 1e10, z_all=an[(\"R\", \"stroke\")][\"z_all\"] * 1e10)\n    for v in VARS6:\n        r[\"roll \" + NAMES[v].split(\" (\")[0]] = an[v][\"roll_y_mean\"] * 1e10\n        r[\"z \" + NAMES[v].split(\" (\")[0]] = an[v][\"z_y_mean\"] * 1e10\n    rows.append(r)\nprint(pd.DataFrame(rows).round(1).to_string(index=False))\n\"\"\", [\"claim:fig3f-upper-wing-pitch-drives-roll-torque\"])\n\nmd(r\"\"\"\n**Result: see the numbers above; the outcomes are in the summary.**\n\"\"\")\n\nmd(r\"\"\"\n## Figure 4: unilateral application of the optogenetic kinematics\n\nPer movie, the pre-stimulus wingbeat (last before onset) and the post-stimulus wingbeat (the first\ncomplete wingbeat beginning 30 to 40 ms after onset). For i1 and i2 activation the right wing's\nchange is applied to the right slot and the left wing is held at its pre-stimulus wingbeat; for b3\ninhibition the left wing's change is applied to the left slot and the right wing is held. Panels:\ny = stroke with x = deviation and pitch (4C, 4E, 4G, 4I, 4O, 4P); y = wing pitch with x = stroke\nand deviation (4D, 4F, 4H, 4J). Corrective signs from the Figure 3 analysis under the same O5\nreading.\n\"\"\")\n\ncode(r\"\"\"\ndef fig4_profiles(i, side):\n    m = movies[i]\n    wb = roll.movie_wingbeats(m)\n    pre, post = {}, {}\n    w = wb[side]\n    p = w[w.end <= 0.0]\n    q = w[(w.start >= 0.030) & (w.start < 0.040)]\n    other = \"L\" if side == \"R\" else \"R\"\n    wo = wb[other][wb[other].end <= 0.0]\n    if len(p) == 0 or len(q) == 0 or len(wo) == 0:\n        return None\n    p, q, wo = p.iloc[-1], q.iloc[0], wo.iloc[-1]\n    p0 = roll.wingbeat_profiles(m, side, p.start, p.end)\n    p1 = roll.wingbeat_profiles(m, side, q.start, q.end)\n    po = roll.wingbeat_profiles(m, other, wo.start, wo.end)\n    for v in p0:\n        pre[(side, v)], post[(side, v)] = p0[v], p1[v]\n        pre[(other, v)] = post[(other, v)] = po[v]\n    return pre, post, float(np.mean([p.end - p.start, q.end - q.start]))\n\ndef fig4_analysis(pre, post, T, side, P):\n    x_s = [(side, \"dev\"), (side, \"wpitch\")]\n    x_p = [(side, \"stroke\"), (side, \"dev\")]\n    return {\"stroke\": roll.contrasts(pre, post, T, (side, \"stroke\"), x_s, P),\n            \"wpitch\": roll.contrasts(pre, post, T, (side, \"wpitch\"), x_p, P)}\n\nCOND = {\"i1\": (\"i1\", \"CsChrimson\", \"R\"), \"i2\": (\"i2\", \"CsChrimson\", \"R\"), \"b3\": (\"b3\", \"GtACR1\", \"L\")}\nan4 = {}\nfor cond, (g, eff, side) in COND.items():\n    ids = [i for i in df[(~df.perturbation) & (df.group == g) & (df.effector == eff) & df.full].idx]\n    prof = {i: fig4_profiles(i, side) for i in ids}\n    prof = {i: v for i, v in prof.items() if v is not None}\n    keys = list(next(iter(prof.values()))[0].keys())\n    avg = ({k: np.mean([v[0][k] for v in prof.values()], 0) for k in keys},\n           {k: np.mean([v[1][k] for v in prof.values()], 0) for k in keys},\n           float(np.mean([v[2] for v in prof.values()])))\n    for area, P in ((\"ellipse\", P_ell), (\"code\", P_code)):\n        an4[(cond, area, \"b\")] = fig4_analysis(*avg, side, P)\n        an4[(cond, area, \"a\")] = {i: fig4_analysis(*v, side, P) for i, v in prof.items()}\n    print(f\"{cond}: full-length movies {len(ids)}, with both wingbeats {len(prof)}\")\n    s = an4[(cond, 'ellipse', 'b')]\n    print(\"  O5(b), ellipse, 1e-10 N m: \" + \"; \".join(f\"y={k}: roll y(a,b,c)=({s[k]['roll_y_mean']*1e10:.2f}, {s[k]['roll_y_x0']*1e10:.2f}, {s[k]['roll_y_x1']*1e10:.2f}),\"\n          f\" z y(a,b,c)=({s[k]['z_y_mean']*1e10:.2f}, {s[k]['z_y_x0']*1e10:.2f}, {s[k]['z_y_x1']*1e10:.2f}), all: roll {s[k]['roll_all']*1e10:.2f} z {s[k]['z_all']*1e10:.2f}\" for k in s))\n\"\"\", [\"qs-fig4\"])\n\ncode(r\"\"\"\ndef corrective_signs(area, o5, i=None):\n    if o5 == \"b\":\n        an = an3[\"b\"][area]\n        return np.sign(an[(\"R\", \"stroke\")][\"roll_all\"]), np.sign(an[(\"R\", \"stroke\")][\"z_all\"])\n    s = [np.sign(a[(\"R\", \"stroke\")][\"roll_all\"]) for a in an3[\"a\"][area].values()]\n    z = [np.sign(a[(\"R\", \"stroke\")][\"z_all\"]) for a in an3[\"a\"][area].values()]\n    return np.sign(np.sum(s)), np.sign(np.sum(z))\n\ndef fig4_verdicts(a, rs, zs, cond):\n    out = {}\n    for rd, (ky, kx) in READ.items():\n        for rule in (\"i\", \"ii\"):\n            st, wp = a[\"stroke\"], a[\"wpitch\"]\n            L_z = max(abs(st[f\"z_{ky}\"]), abs(st[f\"z_{kx}\"]), abs(wp[f\"z_{ky}\"]), abs(wp[f\"z_{kx}\"]))\n            L_r = max(abs(st[f\"roll_{ky}\"]), abs(st[f\"roll_{kx}\"]), abs(wp[f\"roll_{ky}\"]), abs(wp[f\"roll_{kx}\"]))\n            sr, sz, pr, pz = st[f\"roll_{ky}\"], st[f\"z_{ky}\"], wp[f\"roll_{ky}\"], wp[f\"z_{ky}\"]\n            if cond == \"i1\":\n                ok = (np.sign(sr) == rs and abs(sr) < abs(pr) and abs(sz) > 0.5 * abs(st[\"z_all\"]) and little(pz, L_z, rule))\n            elif cond == \"i2\":\n                ok = (np.sign(sr) == rs and abs(sr) > abs(pr) and np.sign(sz) == zs and not little(sz, L_z, rule) and little(pz, L_z, rule))\n            else:  # b3: roll y-contrast little, z y-contrast corrective and larger than roll\n                ok = little(sr, L_r, rule) and np.sign(sz) == zs and abs(sz) > abs(sr)\n            out[(rd, rule)] = ok\n    return out\n\nclaim_of = {\"i1\": \"fig4cf\", \"i2\": \"fig4gj\", \"b3\": \"fig4kp (b3 pattern)\"}\nfor area in (\"ellipse\", \"code\"):\n    print(f\"=== wing area: {area}\")\n    for cond in (\"i1\", \"i2\", \"b3\"):\n        rs, zs = corrective_signs(area, \"b\")\n        vb = fig4_verdicts(an4[(cond, area, \"b\")], rs, zs, cond)\n        rs_a, zs_a = corrective_signs(area, \"a\")\n        va = pd.DataFrame({i: fig4_verdicts(a, rs_a, zs_a, cond) for i, a in an4[(cond, area, \"a\")].items()}).T.mean()\n        print(f\"{claim_of[cond]}: corrective signs roll {rs:+.0f} z {zs:+.0f} | O5(b) met: \"\n              + \", \".join(f\"{k[0]}/{k[1]}={v}\" for k, v in vb.items())\n              + \" | O5(a) fraction met: \" + \", \".join(f\"{k[0]}/{k[1]}={v:.2f}\" for k, v in va.items()))\n\"\"\", [\"claim:fig4cf-i1-unilateral-torques\", \"claim:fig4gj-i2-unilateral-torques\"])\n\ncode(r\"\"\"\n# fig4kp: ratio of the stroke-amplitude y-contrast magnitude of i1 or i2 over that of b3\n# (b1 and b2 not in the dataset), readings (a) z, (b) roll, (c) the larger of the two per condition;\n# the median over the pairs (i1/b3, i2/b3). O5(b): average wingbeats; O5(a): median magnitude over movies.\ndef mag(cond, area, o5, ax, rd):\n    ky = READ[rd][0]\n    if o5 == \"b\":\n        s = an4[(cond, area, \"b\")][\"stroke\"]\n        return abs(s[f\"{ax}_{ky}\"])\n    return float(np.median([abs(a[\"stroke\"][f\"{ax}_{ky}\"]) for a in an4[(cond, area, \"a\")].values()]))\n\nrows = []\nfor area in (\"ellipse\", \"code\"):\n    for o5 in (\"b\", \"a\"):\n        for rd in (\"a\", \"b\", \"c\"):\n            for tr in (\"z\", \"roll\", \"larger\"):\n                def m_(c):\n                    if tr == \"larger\":\n                        return max(mag(c, area, o5, \"z\", rd), mag(c, area, o5, \"roll\", rd))\n                    return mag(c, area, o5, tr, rd)\n                ratios = [m_(\"i1\") / m_(\"b3\"), m_(\"i2\") / m_(\"b3\")]\n                rows.append(dict(area=area, O5=o5, O6=rd, torque=tr, i1_b3=ratios[0], i2_b3=ratios[1],\n                                 median=float(np.median(ratios)), in_range=1.8 <= np.median(ratios) <= 4.4))\nkp = pd.DataFrame(rows)\nprint(kp.round(2).to_string(index=False))\n\"\"\", [\"claim:fig4kp-stroke-increase-torques\"])\n\nmd(r\"\"\"\n**Result: see the numbers above; the outcomes are in the summary.**\n\"\"\")\n\nmd(r\"\"\"\n## Summary\n\nOutcomes are recorded in `attempts/ludlow-2026-01.yaml`, with the reasoning and the differences\nfrom the paper's method. A failure to reproduce here may be a failure of this attempt, not of the\npaper: see the reasoning and the differences from the paper's method.\n\"\"\")\n\ncode(r\"\"\"\nprint(f\"total run time {time.time() - t_start:.0f} s; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB\")\n\"\"\")\n\nnb = {\"cells\": cells, \"metadata\": {\"kernelspec\": {\"display_name\": \"Python 3\", \"language\": \"python\", \"name\": \"python3\"},\n                                   \"language_info\": {\"name\": \"python\"}}, \"nbformat\": 4, \"nbformat_minor\": 5}\nfor k, c in enumerate(nb[\"cells\"]):\n    c[\"id\"] = f\"c{k:03d}\"\njson.dump(nb, open(sys.argv[1], \"w\"), indent=1)\n"
}
```

```
File created successfully at: /tmp/claude-1001/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
s=open("build_nb.py").read()
s=s.replace('''print("strain strings:", sorted({m['subject_id'][:0] + movies[i]['genotype'] for i, m in enumerate(movies)})[:0] or "see genotype")
''','')
open("build_nb.py","w").write(s)
EOF
python build_nb.py entries/ludlow-2026/reproduce_ludlow_2026.ipynb
cat > devrun.py <<'EOF'
import json, pickle, sys, numpy as np
sys.path.insert(0,"entries/ludlow-2026")
nb=json.load(open("entries/ludlow-2026/reproduce_ludlow_2026.ipynb"))
codes=[ "".join(c["source"]) for c in nb["cells"] if c["cell_type"]=="code"]
res=pickle.load(open("survey.pkl","rb"))
Mp={"BodyPitch":"pitch_b","BodyRoll":"roll_b","BodyYaw":"yaw_b","LeftWingStroke":"stroke_L","LeftWingDeviation":"dev_L","LeftWingPitch":"wpitch_L","RightWingStroke":"stroke_R","RightWingDeviation":"dev_R","RightWingPitch":"wpitch_R"}
def fake():
    out=[]
    for r in res:
        m={"path":r["path"],"t":r["t"],"genotype":r["general/subject/genotype"].decode(),"session_id":r["general/session_id"].decode(),"videos":[a for a in r["acq"] if a.startswith("Video")],
           "subject_id":r["general/subject/subject_id"].decode(),"session_description":r["session_description"].decode(),"excitation_lambda":r["general/optogenetics/OptogeneticStimulusSite/excitation_lambda"],
           "opto":r["opto"],"opto_unit":"watts","opto_rate":r["opto_rate"],"units":["degrees"],"same_clock":r["tsame"]}
        for k,v in Mp.items(): m[v]=r[k]
        out.append(m)
    return sorted(out,key=lambda m:m["path"])
codes[0]=codes[0].replace("assets = roll.asset_list()","assets = list(range(866))").replace("movies = roll.load_all(assets)","movies = FAKE()")
g={"FAKE":fake}
upto=int(sys.argv[1]) if len(sys.argv)>1 else len(codes)
start=int(sys.argv[2]) if len(sys.argv)>2 else 0
import time
for k,c in enumerate(codes[:upto]):
    t0=time.time()
    print(f"----- cell {k}")
    exec(c,g)
    print(f"[{time.time()-t0:.1f}s]")
EOF
python devrun.py 11 2>&1 | tail -150
```

```
20062018/Expr_5     29              4.0         False
                        22052021/Expr_3      2             41.0          True
                        27062018/Expr_7      5              4.6         False
SS41039/UAS-CsChrimson  04042019/Expr_27    55              8.7         False
                        16082019/Expr_45     7             20.9         False
SS41039/UAS-GtACR1      05112024/Expr_203    1             67.7          True
                        06022024/Expr_170    5             33.6          True
                        06042025/Expr_212    3             57.3          True
                        15082024/Expr_198    4             20.0          True
                        20052021/Expr_2      6             27.6          True
                        22052021/Expr_3      2             41.0          True
                        25082019/Expr_27    28              3.9         False
SS98650/UAS-GtACR1      04062024/Expr_188    3             25.8          True
                        06022024/Expr_170    2             26.5          True
                        08042025/Expr_213    1              6.7          True
                        14042025/Expr_216    1             25.0          True
                        19012024/Expr_169    2             57.5          True
                        23032024/Expr_99    51              4.6         False
                        26022024/Expr_175    3             30.2          True
                        26032024/Expr_100   73              3.7         False
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python devrun.py 19 2>&1 | sed -n '/----- cell 11/,$p' | head -300
```

```
----- cell 11
perturbation movies: 79 | measured (O1a): 78 | (O1b): 78
dropped: [('control', 'amp_a', 'sub-fly-02062021-082_ses-02062021-SS01062-UAS-GtACR1-1-082_behavior+image+ogen.nwb'), ('control', 'amp_b', 'sub-fly-02062021-082_ses-02062021-SS01062-UAS-GtACR1-1-082_behavior+image+ogen.nwb')]

by group (O1a): n, upper wing side, median roll change (degrees), median start of the peak corrective wingbeat (ms)
          n  upper_left  roll_change  cor_start_ms
group                                             
b3       12           4          9.2          26.4
control  16           8         -3.9          25.9
i1       21           7         15.0          26.2
i2       29           8         15.0          26.1
[0.7s]
----- cell 12
O1 reading amp_a: n = 16 movies
  d_upper  mean  -35.3  median  -33.0  range  -62.0 to  -17.8 deg | Wilcoxon p = 3.1e-05 | 95% CI -40.6 to -30.7; over five seeds lower bound -40.7 to -40.6, upper bound -30.7 to -30.6
  d_lower  mean    6.6  median    7.8  range  -26.2 to   45.7 deg | Wilcoxon p = 0.25 | 95% CI -2.0 to 15.3; over five seeds lower bound -2.0 to -1.8, upper bound 15.3 to 15.7
  movies with upper decrease: 16 of 16; with lower increase: 9 of 16
  |mean upper change| > |mean lower change|: True
O1 reading amp_b: n = 16 movies
  d_upper  mean  -34.6  median  -32.6  range  -61.0 to  -19.3 deg | Wilcoxon p = 3.1e-05 | 95% CI -39.7 to -30.2; over five seeds lower bound -39.9 to -39.7, upper bound -30.2 to -30.1
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
p="entries/ludlow-2026/roll.py"
s=open(p).read()
s=s.replace('return {"ok": False}','return {"ok": False, "at_lower_bound": False}')
open(p,"w").write(s)
b=open("build_nb.py").read()
b=b.replace('''f" at the 2 ms bound (excluded): {int(d.at_lower_bound.fillna(False).sum())}")
    k = d[d.ok & ~d.at_lower_bound.fillna(False).astype(bool)]''','''f" at the 2 ms bound (excluded): {int(d['at_lower_bound'].astype(bool).sum())}")
    k = d[d['ok'].astype(bool) & ~d['at_lower_bound'].astype(bool)]''')
b=b.replace('''      "| rate:", {m["opto_rate"] for m in movies} if len({m['opto_rate'] for m in movies}) < 3 else "varies")''','''      "| rate (Hz):", "NaN in every file" if all(np.isnan(m["opto_rate"]) for m in movies) else sorted({m["opto_rate"] for m in movies}))''')
open("build_nb.py","w").write(b)
EOF
python build_nb.py entries/ludlow-2026/reproduce_ludlow_2026.ipynb && python devrun.py 40 2>&1 | sed -n '/----- cell 16/,$p' | head -300
```

```
----- cell 16
Traceback (most recent call last):
  File "/tmp/claude-1001/venv/lib/python3.12/site-packages/pandas/core/indexes/base.py", line 3816, in get_loc
    return self._engine.get_loc(casted_key)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "pandas/_libs/index.pyx", line 172, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 180, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 671, in pandas._libs.index.StringObjectEngine._check_type
KeyError: False

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/tmp/claude-1001/devrun.py", line 24, in <module>
    exec(c,g)
  File "<string>", line 9, in <module>
  File "/tmp/claude-1001/venv/lib/python3.12/site-packages/pandas/core/frame.py", line 4330, in __getitem__
    indexer = self.columns.get_loc(key)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/venv/lib/python3.12/site-packages/pandas/core/indexes/base.py", line 3823, in get_loc
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && sed -i 's/f.update(idx=r.idx, group=r.group, dup=r.n_copies > 1, subtract=sub)/f.update(idx=r.idx, group=r.group, dup=r.n_copies > 1, rho0=sub)/; s/d = fits\[fits.subtract == sub\]/d = fits[fits["rho0"] == sub]/' build_nb.py && python build_nb.py entries/ludlow-2026/reproduce_ludlow_2026.ipynb && python devrun.py 40 2>&1 | sed -n '/----- cell 16/,$p' | head -300
```

```
----- cell 16
model with rho minus rho(15 ms): fits 79 of 79; at the 2 ms bound (excluded): 22
         K_i          K_p           dT        
        size  median size  median size  median
group                                         
b3        11  0.7393   11  0.0036   11  0.0039
control   15  0.7169   15  0.0036   15  0.0037
i1        13  0.6201   13  0.0044   13  0.0040
i2        18  0.6305   18  0.0045   18  0.0042
  K_i [as filed] O3(a): i1 p_bonf=1; i2 p_bonf=1; b3 p_bonf=1 | O3(b) omnibus p=0.981, x3 panels 1
  K_i [shared movies in i2 only] O3(a): i2 p_bonf=1; b3 p_bonf=1 | O3(b) omnibus p=0.923, x3 panels 1
  K_p [as filed] O3(a): i1 p_bonf=0.44; i2 p_bonf=0.508; b3 p_bonf=1 | O3(b) omnibus p=0.496, x3 panels 1
  K_p [shared movies in i2 only] O3(a): i2 p_bonf=0.339; b3 p_bonf=1 | O3(b) omnibus p=0.449, x3 panels 1
  dT [as filed] O3(a): i1 p_bonf=1; i2 p_bonf=0.739; b3 p_bonf=1 | O3(b) omnibus p=0.701, x3 panels 1
  dT [shared movies in i2 only] O3(a): i2 p_bonf=0.493; b3 p_bonf=1 | O3(b) omnibus p=0.396, x3 panels 1
model with rho as is (code): fits 79 of 79; at the 2 ms bound (excluded): 10
         K_i          K_p           dT        
        size  median size  median size  median
group                                         
b3        10  0.3280   10  0.0071   10  0.0057
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > diag.py <<'EOF'
exec(open("devrun.py").read().replace("upto=int(sys.argv[1]) if len(sys.argv)>1 else len(codes)","upto=12").replace('print(f"----- cell {k}")','pass').replace('print(f"[{time.time()-t0:.1f}s]")','pass'))
import io,contextlib
EOF
python - <<'EOF' 2>&1 | tail -30
import contextlib, io
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    exec(open("/tmp/claude-1001/diag.py").read())
roll=g["roll"]; df=g["df"]; movies=g["movies"]; np=g["np"]
src=[c for c in g.get("codes")]
# define fig3_profiles from notebook cell 23
exec(src[23].split("ctl_ids =")[0], g)
P=roll.qs_params()
f3={}
for i in df[df.perturbation&(df.group=="control")&df.full].idx:
    pr=g["fig3_profiles"](i)
    if pr: f3[i]=pr
def tq(prof,T):
    return sum(roll.wing_torque(prof[(s,"stroke")],prof[(s,"dev")],prof[(s,"wpitch")],T,s,P)[0] for s in "RL")
per=[(tq(v[0],v[2]),tq(v[1],v[2])) for v in f3.values()]
print("mean per-movie pre roll,z", np.mean([p[0][0] for p in per])*1e10, np.mean([p[0][2] for p in per])*1e10, "post", np.mean([p[1][0] for p in per])*1e10, np.mean([p[1][2] for p in per])*1e10)
K=list(next(iter(f3.values()))[0].keys())
ap={k:np.mean([v[0][k] for v in f3.values()],0) for k in K}; aq={k:np.mean([v[1][k] for v in f3.values()],0) for k in K}
T=np.mean([v[2] for v in f3.values()])
print("avg profile pre", tq(ap,T)[[0,2]]*1e10, "post", tq(aq,T)[[0,2]]*1e10)
# wing pitch at start of each profile (alignment check)
for k in K: print(k, np.round(ap[k][:5],1), np.round(ap[k][24:27],1))
print([np.round(v[0][("R","wpitch")][:3],0) for v in list(f3.values())[:6]])
EOF
```

```
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
TypeError: 'NoneType' object is not iterable
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF' 2>&1 | tail -30
exec(open("dev.py").read())
P=roll.qs_params()
def fig3_profiles(i):
    m = movies[i]
    c = roll.roll_correction(m, "amp_a")
    if c is None: return None
    up = c["upper"]; lo = "L" if up == "R" else "R"
    pre, post = {}, {}
    for slot, side, a, b in (("R", up, c["pre_upper"], c["cor_upper"]), ("L", lo, c["pre_lower"], c["cor_lower"])):
        p0 = roll.wingbeat_profiles(m, side, a.start, a.end); p1 = roll.wingbeat_profiles(m, side, b.start, b.end)
        for v in p0: pre[(slot, v)], post[(slot, v)] = p0[v], p1[v]
    T = np.mean([c["pre_upper"].end - c["pre_upper"].start, c["cor_upper"].end - c["cor_upper"].start])
    return pre, post, T
f3={}
for i in df[df.perturbation&(df.group=="control")&df.full].idx:
    pr=fig3_profiles(i)
    if pr: f3[i]=pr
def tq(prof,T):
    return sum(roll.wing_torque(prof[(s,"stroke")],prof[(s,"dev")],prof[(s,"wpitch")],T,s,P)[0] for s in "RL")
per=[(tq(v[0],v[2]),tq(v[1],v[2])) for v in f3.values()]
print("mean per-movie pre roll,z", np.mean([p[0][0] for p in per])*1e10, np.mean([p[0][2] for p in per])*1e10, "post", np.mean([p[1][0] for p in per])*1e10, np.mean([p[1][2] for p in per])*1e10)
K=list(next(iter(f3.values()))[0].keys())
ap={k:np.mean([v[0][k] for v in f3.values()],0) for k in K}; aq={k:np.mean([v[1][k] for v in f3.values()],0) for k in K}
T=np.mean([v[2] for v in f3.values()])
print("avg profile pre", tq(ap,T)[[0,2]]*1e10, "post", tq(aq,T)[[0,2]]*1e10)
for k in K: print(k, np.round(ap[k][:4],1), np.round(ap[k][23:27],1))
for k in [("R","wpitch"),("R","stroke")]: print(k,[np.round(v[0][k][:2],0) for v in list(f3.values())[:8]])
EOF
```

```
mean per-movie pre roll,z -0.9533241088990154 1.581662020381329 post 15.870135363693706 -7.037159193454028
avg profile pre [-1.27574069 -3.74366202] post [-2.1629061  -4.03133052]
('R', 'stroke') [-1.8 -1.3 -0.7 -0.1] [2.7 2.7 2.5 2.4]
('R', 'dev') [26.1 25.6 24.5 22.5] [ 9.1 10.7 12.8 14.9]
('R', 'wpitch') [90.  76.9 63.2 50.7] [58.  65.3 73.6 83.3]
('L', 'stroke') [1.2 2.2 2.8 3.4] [ 0.5 -0.6 -1.8 -3.1]
('L', 'dev') [28.4 28.5 27.4 25. ] [ 9.2 10.9 13.  15.1]
('L', 'wpitch') [90.  78.2 66.2 54.9] [57.  63.6 71.3 80.3]
('R', 'wpitch') [array([90., 76.]), array([90., 74.]), array([90., 72.]), array([90., 68.]), array([90., 78.]), array([90., 77.]), array([90., 81.]), array([90., 76.])]
('R', 'stroke') [array([-175., -173.]), array([170., 168.]), array([153., 155.]), array([158., 152.]), array([-160., -159.]), array([-158., -157.]), array([-162., -163.]), array([-160., -160.])]
Shell cwd was reset to
```

**Agent**

Found it: the averages mixed the left wing's negative stroke angles with the right wing's positive ones and cancelled. `wingbeat_profiles` will return |stroke|, which the model uses anyway.

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
p="entries/ludlow-2026/roll.py"
s=open(p).read()
old='''    return {v: resample(t, sm[f"{v}_{side}"], start, end) for v in ["stroke", "dev", "wpitch"]}'''
new='''    # |stroke|, so that profiles of the two wings (stroke negative on the left in the files)
    # can be averaged or swapped between slots; the model takes |stroke| in any case.
    out = {v: resample(t, sm[f"{v}_{side}"], start, end) for v in ["stroke", "dev", "wpitch"]}
    out["stroke"] = np.abs(out["stroke"])
    return out'''
assert old in s
s=s.replace(old,new)
open(p,"w").write(s)
EOF
python devrun.py 40 2>&1 | sed -n '/----- cell 23/,$p' | grep -v "^\s*[0-9]\+ \+[-0-9]" | head -150; date -u
```

```
----- cell 23
control perturbation movies, full length: 17 | with both wingbeats: 16
wingbeat-mean force / weight, pre-perturbation wingbeats: ellipse area median 0.50; code's area median 1.89

O5(b) average wingbeats, ellipse area: contrasts in 1e-10 N m
             variable  roll_y_mean  roll_y_x0  roll_y_x1  roll_x_mean  roll_x_y0  roll_x_y1  roll_all  z_y_mean  z_y_x0  z_y_x1  z_x_mean  z_x_y0  z_x_y1  z_all
    lower stroke (3D)         3.08       2.86       3.35        12.79      12.58      13.07     15.93     -5.88   -5.98   -5.83     -3.03   -3.13   -2.98  -8.96
    upper stroke (3E)         5.56       6.53       4.51        10.39      11.42       9.40     15.93    -13.78  -12.18  -15.16      4.55    6.20    3.22  -8.96
     upper pitch (3F)         7.96       9.24       6.73         7.82       9.20       6.69     15.93      6.76    7.44    6.26    -15.99  -15.22  -16.41  -8.96
    lower pitch (S2A)         2.43       2.38       2.49        13.48      13.44      13.55     15.93      4.36    4.31    4.32    -13.24  -13.28  -13.27  -8.96
upper deviation (S2B)        -2.22      -2.23      -2.16        18.06      18.09      18.16     15.93     -0.84   -1.03   -0.56     -8.24   -8.40   -7.93  -8.96
lower deviation (S2C)        -1.15      -1.22      -0.97        17.03      16.90      17.15     15.93      0.07   -0.04    0.16     -9.03   -9.12   -8.92  -8.96
[32.5s]
----- cell 24
=== wing area: ellipse
O5(b) average wingbeats: condition met, by O6 reading (contrast a/b/c, little i/ii)
      fig3de  fig3f  fig3hj  fig3s2
a i     True   True   False    True
  ii    True   True   False   False
b i     True   True   False    True
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
b=open("build_nb.py").read()
R=[
# fig1lm
('''md(r"""
**Result: see the numbers above; the outcome is in the summary.**
""")

md(r"""
## fig1n-upper-stroke-unchanged-by-inhibition, fig1o, fig1pq''','''md(r"""
**Result: the upper wing's peak wing pitch decreases significantly (mean -9.0 degrees, Wilcoxon p =
0.044, bootstrap interval below zero under all five seeds) and in 10 of 16 movies, more than half;
the lower wing's pitch amplitude falls (mean -15.6 degrees). The claim is reproduced.**
""")

md(r"""
## fig1n-upper-stroke-unchanged-by-inhibition, fig1o, fig1pq'''),
# fig1n
('''md(r"""
**Result: see the numbers above; the outcomes are in the summary.**
""")

md(r"""
## figs1-2-controller-gains-unchanged''','''md(r"""
**Result: for all four measures (upper and lower stroke amplitude change, upper and lower peak wing
pitch change), both amplitude readings and all three ways of counting the shared i1 and i2 movies,
no group differs from control under O3(a) (smallest Bonferroni-corrected p 0.23) and no omnibus
test is significant (smallest corrected p 0.56). Within the dataset the absence holds; b1 and b2
are not in it, so each of the three claims is at most partially reproduced. The i1 group consists
only of recordings also filed as i2, so i1 inhibition is not tested on data of its own.**
""")

md(r"""
## figs1-2-controller-gains-unchanged'''),
('''md(r"""
**Result: see the numbers above; the outcome is in the summary.**
""")

md(r"""
## Free flight (Figure 2): per-movie changes''','''md(r"""
**Result: the fits give median gains near those of Beatus et al. (2015) (control K_i 0.72, K_p
0.0036 s, delay 3.7 ms). No parameter differs between groups under O3(a) or O3(b), in either model
variant (smallest corrected p 0.31). b1 and b2 are not in the dataset: partially reproduced.**
""")

md(r"""
## Free flight (Figure 2): per-movie changes'''),
# fig2abc
('''md(r"""
**Result: see the numbers above; the outcome is in the summary.**
""")

md(r"""
## fig2def-i2-activation''','''md(r"""
**Result: under every control reading, i1 activation decreases stroke amplitude (median -29.8
against -1.4 degrees) and peak wing pitch significantly, the mean wing pitch amplitude change is
negative (-9.1 degrees), body pitch falls significantly (-7.7 degrees from onset to 40 ms against
+0.9 for control), and the mean roll and yaw changes are smaller than the pitch change. Reproduced.**
""")

md(r"""
## fig2def-i2-activation'''),
('''md(r"""
**Result: see the numbers above; the outcome is in the summary.**
""")

md(r"""
## fig2ghi-b3-inhibition''','''md(r"""
**Result: i2 activation decreases stroke amplitude significantly (median -28.5 degrees) and peak
wing pitch significantly (both wings entered, corrected p below 0.01 under every control reading),
and the mean wing pitch amplitude change is negative (-1.2 degrees). Body pitch does not fall
significantly against control under either time reading (corrected p 0.32 and 1.0 under reading B).
The stroke amplitude result holds and one other part fails: partially reproduced. The 47 files are
the same recordings as 47 control files.**
""")

md(r"""
## fig2ghi-b3-inhibition'''),
('''md(r"""
**Result: see the numbers above; the outcome is in the summary.**
""")

md(r"""
## fig2s1-no-effect-other-manipulations''','''md(r"""
**Result: b3 inhibition increases stroke amplitude significantly against either control (median
+5.2 degrees). Body pitch rises significantly from onset to 40 ms (corrected p 0.028 and 0.0001),
not in the stim-period reading (corrected p 1.0). The median peak wing pitch change (0.47 degrees)
is smaller than that of i1 activation (-5.86). Reproduced under the first time reading.**
""")

md(r"""
## fig2s1-no-effect-other-manipulations'''),
('''md(r"""
**Result: see the numbers above; the outcome is in the summary.**
""")

md(r"""
## fig2jk-two-functional-groups''','''md(r"""
**Result: i1 inhibition changes nothing. i2 inhibition increases stroke amplitude significantly
against the GtACR1 control (median +2.1 against -0.4 degrees, corrected p 0.025, and under every
amplitude and wing reading), and the omnibus test over the supplement's groups in the dataset is
significant (corrected p 0.037). A difference is found under every reading: not reproduced. There
are no b3 activation files.**
""")

md(r"""
## fig2jk-two-functional-groups'''),
('''md(r"""
**Result: see the numbers above; the outcome is in the summary.**
""")

md(r"""
## Quasi-steady model (Figures 3 and 4)''','''md(r"""
**Result: i1 and i2 activation reduce and b3 inhibition increases stroke amplitude (omnibus p of
order 1e-42), and i1 and i2 reduce peak wing pitch. Of the claims this one depends on, i2
activation is only partially reproduced, and b1 and b2 are not in the dataset: partially
reproduced.**
""")

md(r"""
## Quasi-steady model (Figures 3 and 4)'''),
('''md(r"""
**Result: see the numbers above; the outcomes are in the summary.**
""")

md(r"""
## Figure 4: unilateral''','''md(r"""
**Result: the model gives half the fly's weight with the ellipse area (median 0.50) and 1.89 times
it with the code's area. On the average wingbeats (O5b) the stroke amplitude roll contrasts (3.1
and 5.6 x 1e-10 N m) are smaller than their x-contrasts (12.8, 10.4): fig3de holds, and on most
movies (0.69). The upper wing pitch roll contrast (8.0) is corrective and the largest of the six:
fig3f holds (O5b, and 0.56 of movies under readings a and b). Both stroke z contrasts are
corrective, but the upper pitch z contrast (6.8) is not little under either rule, on the average or
on most movies: fig3hj does not hold. The lower pitch and deviation contrasts are all below 5e-10
N m on the average (rule i): fig3s2 holds there, not under rule ii or on most movies.**
""")

md(r"""
## Figure 4: unilateral'''),
('''md(r"""
**Result: see the numbers above; the outcomes are in the summary.**
""")

md(r"""
## Summary''','''md(r"""
**Result: for i1 activation the stroke amplitude roll contrast (9.6 x 1e-10 N m, O5b, reading a)
is larger than the wing pitch one (7.7), the reverse of the claim, and no reading meets fig4cf (at
most 0.15 of movies). For i2 activation every reading of the average wingbeats meets fig4gj (stroke
roll 9.6 against pitch 5.5, stroke z -13.0, pitch z -0.45), though not most single movies. For
fig4kp the ratio is in range on single movies (medians 1.9 to 3.7) and on the average only for roll
torque at x = 1 (4.30), where the b3 pattern also holds under rule i; b1 and b2 are not in the
dataset.**
""")

md(r"""
## Summary'''),
]
for old,new in R:
    assert old in b, old[:80]
    b=b.replace(old,new,1)
# summary table
old='''md(r"""
## Summary

Outcomes are recorded'''
new='''md(r"""
## Summary

| Claim | Outcome |
|---|---|
| fig1ij-stroke-amplitude-asymmetry | partially reproduced (upper decrease only) |
| fig1lm-wing-pitch-changes | reproduced |
| fig1n-upper-stroke-unchanged-by-inhibition | partially reproduced (no b1, b2) |
| fig1o-lower-stroke-unchanged-by-inhibition | partially reproduced (no b1, b2) |
| fig1pq-wing-pitch-unchanged-by-inhibition | partially reproduced (no b1, b2) |
| figs1-2-controller-gains-unchanged | partially reproduced (no b1, b2) |
| fig2abc-i1-activation | reproduced |
| fig2def-i2-activation | partially reproduced (body pitch not significant) |
| fig2ghi-b3-inhibition | reproduced |
| fig2s1-no-effect-other-manipulations | not reproduced (i2 inhibition raises stroke amplitude) |
| fig2jk-two-functional-groups | partially reproduced |
| fig3de-stroke-amplitude-little-roll-torque | reproduced |
| fig3f-upper-wing-pitch-drives-roll-torque | reproduced |
| fig3hj-stroke-amplitude-drives-z-torque | not reproduced |
| fig3s2-other-variables-small-torque | reproduced |
| fig4cf-i1-unilateral-torques | not reproduced |
| fig4gj-i2-unilateral-torques | reproduced |
| fig4kp-stroke-increase-torques | partially reproduced (b3 only) |
| fig5c-two-input-clusters, fig5d-midline-pathways-cluster | blocked |

How the analysis differs from the paper's: the files hold -10 to 40 ms, so pre-stim has one or two
wingbeats, the correction window ends at 40 ms, and the body-angle end point is 40 ms; roll
perturbation movies are told apart by their roll; the roll sign is taken from the data; b1, b2 and
b3 activation are absent; the quasi-steady analysis uses every full-length movie or the average
wingbeats, not a hand-picked one.

What was found about the dataset: 69 recordings are deposited twice under two genotypes (all 21
i1 roll perturbation movies are also filed as i2; all 47 i2 activation movies are also filed as
CsChrimson controls, and their data show the activation phenotype); no file marks the magnetic
perturbation; the roll sign is undocumented and opposite to the code's; the optogenetic series is
a constant that does not show the stimulus; several counts differ from the paper's.

Outcomes are recorded'''
assert old in b
b=b.replace(old,new)
open("build_nb.py","w").write(b)
EOF
grep -c "see the numbers above" build_nb.py
```

```
0
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/torque on single movies (medians 1.9 to 3.7)/torque on single movies (medians 1.9 to 4.0)/; s/the ratio is in range on single movies (medians 1.9 to 3.7)/the ratio is in range on single movies (medians 1.9 to 4.0)/' build_nb.py && grep -n "1.9 to 4.0" build_nb.py | head -2; python build_nb.py entries/ludlow-2026/reproduce_ludlow_2026.ipynb; cat entries/fouke-2025/requirements.lock.txt | head -5; grep -n "python" entries/fouke-2025/entry.yaml; ls schemas/
```

```
953:fig4kp the ratio is in range on single movies (medians 1.9 to 4.0) and on the average only for roll
# This file was autogenerated by uv via the following command:
#    uv pip compile --python-version 3.13 requirements.in -o requirements.lock.txt
acres==0.5.0
    # via bidsschematools
aiohappyeyeballs==2.7.1
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
Shell cwd was reset to
```

**Agent**

Now the entry files, then lock and run.

**Agent calls Bash**

```bash
cd entries/ludlow-2026 && cat > requirements.in <<'EOF'
h5py
numpy
pandas
remfile
scipy
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: ludlow-2026
type: reproduction
title: Free-flight roll stability and wing steering muscles in Drosophila (Ludlow et al. 2026)
description: Tests the findings of Ludlow, Dhawan, Whitehead, Teoh, Ehrhardt, Cowan, Dickerson and
  Cohen (2026) on dandiset 001851, which holds the body and wing kinematics of free-flight movies of
  flies with i1, i2 and b3 wing steering motor neurons activated or inhibited, some with magnetic
  roll perturbations. It tests the wing kinematics of roll corrections, the effect of inhibiting each
  motor neuron, the free-flight effects of optogenetic activation and inhibition, and the quasi-steady
  torques of Figures 3 and 4. The b1 and b2 data and the b3 activation data are not in the dandiset,
  and the connectome analysis of Figure 5 uses data outside it.
license: Apache-2.0
notebooks:
- path: reproduce_ludlow_2026.ipynb
  title: Reproducing Ludlow et al. (2026) from dandiset 001851
  runtime_minutes: 12
helpers:
- roll.py
related:
- id: dandi:001851/0.260521.0237
  relation: uses_data
- id: doi:10.7554/elife.112125
  relation: reproduces
EOF
cd ../.. && python tools/entry.py lock entries/ludlow-2026 2>&1 | tail -5; date -u
```

```
wrote ludlow-2026/requirements.lock.txt (Python 3.13, with hashes)
Thu Dec 10 13:48:14 UTC 2026
```

**Agent calls Bash**

```bash
time python tools/entry.py run entries/ludlow-2026 2>&1 | tail -20; date -u
```

```
[32m    403[39m     [38;5;28;01mfinally[39;00m:
[32m    404[39m         [38;5;66;03m# Break a reference cycle with the exception in self._exception[39;00m
[32m    405[39m         [38;5;28mself[39m = [38;5;28;01mNone[39;00m

[36mFile [39m[32m/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/thread.py:59[39m, in [36m_WorkItem.run[39m[34m(self)[39m
[32m     56[39m     [38;5;28;01mreturn[39;00m
[32m     58[39m [38;5;28;01mtry[39;00m:
[32m---> [39m[32m59[39m     result = [30;43mself[39;49m[30;43m.[39;49m[30;43mfn[39;49m[30;43m([39;49m[30;43m*[39;49m[30;43mself[39;49m[30;43m.[39;49m[30;43margs[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43m*[39;49m[30;43m*[39;49m[30;43mself[39;49m[30;43m.[39;49m[30;43mkwargs[39;49m[30;43m)[39;49m
[32m     60[39m [38;5;28;01mexcept[39;00m [38;5;167;01mBaseException[39;00m [38;5;28;01mas[39;00m exc:
[32m     61[39m     [38;5;28mself[39m.future.set_exception(exc)

[36mFile [39m[32m~/work/encore-registry/encore-registry/entries/ludlow-2026/roll.py:181[39m, in [36mload_movie[39m[34m(asset)[39m
[32m    179[39m     [38;5;28;01mexcept[39;00m [38;5;167;01mException[39;00m [38;5;28;01mas[39;00m e:  [38;5;66;03m# network hiccups: retry[39;00m
[32m    180[39m         err = e
[32m--> [39m[32m181[39m [38;5;28;01mraise[39;00m [38;5;167;01mRuntimeError[39;00m([33mf[39m[33m"[39m[38;5;132;01m{[39;00masset[[33m'[39m[33mpath[39m[33m'[39m][38;5;132;01m}[39;00m[33m: [39m[38;5;132;01m{[39;00merr[38;5;132;01m!r}[39;00m[33m"[39m)

[31mRuntimeError[39m: sub-fly-02062021-008/sub-fly-02062021-008_ses-02062021-SS01062-UAS-GtACR1-1-008_behavior+image+ogen.nwb: <HTTPError 403: 'Forbidden'>


FAIL  reproduce_ludlow_2026.ipynb  (12 s)
[... 5 more lines not kept]
```

**Agent**

The run failed: the redirect lookup returns HTTP 403 under urllib. Switching to the S3 `contentUrl` in each asset's metadata.

**Agent calls Bash**

```bash
cd entries/ludlow-2026 && python - <<'EOF'
s=open("roll.py").read()
old=s[s.index("def _s3_url("):s.index("def _text(")]
new='''def _s3_url(asset_id: str) -> str:
    """The S3 address of an asset's blob, from its metadata at the pinned version."""
    meta = _get(f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/{asset_id}/")
    return next(u for u in meta["contentUrl"] if "s3.amazonaws.com" in u)


'''
s=s.replace(old,new)
open("roll.py","w").write(s)
EOF
cd ../.. && python -c "
import sys; sys.path.insert(0,'entries/ludlow-2026'); import roll
a=roll.asset_list(); print(len(a)); m=roll.load_movie(a[0]); print(m['genotype'], len(m['t']))"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import sys; sys.path.insert(0,'entries/ludlow-2026'); import roll
                                                          ^^^^^^^^^^^
  File "entries/ludlow-2026/roll.py", line 64, in <module>
    import h5py
ModuleNotFoundError: No module named 'h5py'
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && python -c "
import sys; sys.path.insert(0,'entries/ludlow-2026'); import roll
a=roll.asset_list(); print(len(a)); m=roll.load_movie(a[0]); print(m['genotype'], len(m['t']), m['same_clock'], m['units'])"
```

```
866
SS01062/UAS-GtACR1 401 True ['degrees']
```

**Agent calls Bash**

```bash
time python tools/entry.py run entries/ludlow-2026 2>&1 | tail -5; date -u
```

```
Installed kernelspec registry-ludlow-2026 in executed/ludlow-2026/.venv/share/jupyter/kernels/registry-ludlow-2026
pass  reproduce_ludlow_2026.ipynb  (644 s)

real	10m50.333s
user	2m54.707s
sys	1m3.516s
Thu Dec 10 13:59:39 UTC 2026
```

**Agent**

The full run passed in 644 s. Checking the executed outputs against the numbers in the conclusions.

**Agent calls Bash**

```bash
ls executed/ludlow-2026/; python - <<'EOF'
import json
nb=json.load(open("executed/ludlow-2026/reproduce_ludlow_2026.ipynb"))
for c in nb["cells"]:
    if c["cell_type"]!="code": continue
    txt="".join("".join(o.get("text","")) for o in c["outputs"])
    print("=====", c["metadata"].get("tags"), "\n", txt[:2500])
EOF
```

```
<persisted-output>
Output too large (38.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/40c08fbf-79da-4ac1-a09f-7cce6e32b39c/tool-results/bca4f4r3e.txt

Preview (first 2KB):
reproduce_ludlow_2026.ipynb
result.json
===== None 
 866 NWB files streamed from DANDI:001851/0.260521.0237 in 437 s; peak memory 0.28 GB

===== ['sanity'] 
 files: 866 | subjects: 797

files by genotype and kind (perturbation = roll perturbation movie):
genotype                 group    effector    perturbation
SS010162/UAS-CsChrimson  control  CsChrimson  False           310
SS01062/UAS-GtACR1       control  GtACR1      False           167
                                              True             17
SS37246/UAS-CsChrimson   i2       CsChrimson  False            47
SS37246/UAS-GtACR1       i2       GtACR1      False            34
                                              True             29
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python devrun.py 40 > dev_out.txt 2>&1; python - <<'EOF'
import json,re
nb=json.load(open("executed/ludlow-2026/reproduce_ludlow_2026.ipynb"))
outs=["".join("".join(o.get("text","")) for o in c["outputs"]) for c in nb["cells"] if c["cell_type"]=="code"]
dev=open("dev_out.txt").read()
cells=re.split(r"----- cell \d+\n",dev)[1:]
for k,(a,b) in enumerate(zip(outs,cells)):
    b=re.sub(r"\[\d+\.\ds\]\n?$","",b).strip(); a=a.strip()
    if a!=b:
        al=a.splitlines(); bl=b.splitlines()
        diff=[(x,y) for x,y in zip(al,bl) if x!=y]
        print("cell",k,"differs:",len(diff),"lines", len(al), len(bl)); 
        for x,y in diff[:4]: print("  NB :",x[:150]); print("  DEV:",y[:150])
EOF
```

```
cell 0 differs: 1 lines 1 1
  NB : 866 NWB files streamed from DANDI:001851/0.260521.0237 in 437 s; peak memory 0.28 GB
  DEV: 866 NWB files streamed from DANDI:001851/0.260521.0237 in 0 s; peak memory 0.20 GB
cell 29 differs: 1 lines 1 1
  NB : total run time 639 s; peak memory 0.42 GB
  DEV: total run time 199 s; peak memory 0.34 GB
Shell cwd was reset to
```

**Agent**

Executed outputs match the development run line for line (only the timing lines differ). Spot-checking the quoted numbers:

**Agent calls Bash**

```bash
cd $TMPDIR && grep -E "d_upper  mean|d_lower  mean|upper peak wing pitch change|lower wing pitch amplitude|wingbeat-mean force|perturbation, start|free flight: |omnibus p = |median change in peak" dev_out.txt | head -20; date -u
```

```
GtACR1 free flight: {'08042025/Expr_213': 6.7, '11042019/Expr_13': 2.0, '11042019/Expr_15': 3.0, '11042019/Expr_29': 3.6, '11042019/Expr_62': 3.5, '11042019/Expr_63': 4.4, '20062018/Expr_5': 4.0, '23032024/Expr_99': 4.6, '25082019/Expr_27': 3.9, '26032024/Expr_100': 3.7, '27062018/Expr_7': 4.6, '29012014/Expr_97': 4.9}
perturbation, start >= 22 ms: 251 wingbeats, Spearman rho(model roll torque, measured roll acceleration) = -0.69, p = 2.7e-37
free flight: 394 wingbeats, Spearman rho(model roll torque, measured roll acceleration) = 0.03, p = 5.8e-01
  d_upper  mean  -35.3  median  -33.0  range  -62.0 to  -17.8 deg | Wilcoxon p = 3.1e-05 | 95% CI -40.6 to -30.7; over five seeds lower bound -40.7 to -40.6, upper bound -30.7 to -30.6
  d_lower  mean    6.6  median    7.8  range  -26.2 to   45.7 deg | Wilcoxon p = 0.25 | 95% CI -2.0 to 15.3; over five seeds lower bound -2.0 to -1.8, upper bound 15.3 to 15.7
  d_upper  mean  -34.6  median  -32.6  range  -61.0 to  -19.3 deg | Wilcoxon p = 3.1e-05 | 95% CI -39.7 to -30.2; over five seeds lower bound -39.9 to -39.7, upper bound -30.2 to -30.1
  d_lower  mean    5.9  median    3.2  range  -22.6 to   39.3 deg | Wilcoxon p = 0.23 | 95% CI -1.8 to 13.8; over five seeds lower bound -1.8 to -1.7, upper bound 13.7 to 13.9
  upper peak wing pitch change: mean -9.0, median -5.1, range -46.6 to 11.9 deg; Wilcoxon p = 0.044; 95% CI -16.7 to -2.2 (upper bound over five seeds -2.21 to -2.00); decreases in 10 of 16 movies
  lower wing pitch amplitude change: mean -15.6, median -16.1 deg; Wilcoxon p = 0.00021
  upper peak wing pitch change: mean -8.9, median -5.1, range -46.6 to 11.9 deg; Wilcoxon p = 0.044; 95% CI -16.7 to -2.1 (upper bound over five seeds -2.07 to -1.84); decreases in 10 of 16 movies
  lower wing pitch amplitude change: mean -15.8, median -16.8 deg; Wilcoxon p = 0.00021
1P upper peak wing pitch change, O1 amp_a:
1P upper peak wing pitch change, O1 amp_b:
median change in peak wing pitch: b3 inhibition 0.47, i1 activation
[... 5 more lines not kept]
```

**Agent**

All quoted numbers check out. Next is the attempt record, so I'm reading the format of the newest attempt.

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -150; ls questions | head -3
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
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 150,400p attempts/fouke-2025-01.yaml | grep -n -A12 "blocked\|^findings\|^- kind\|severity" | head -90; python -c "
import json; s=json.load(open('schemas/attempt.schema.json')); print(list(s['properties'].keys())); 
o=s['\$defs'] if '\$defs' in s else s.get('definitions'); print(list(o.keys()))"
```

```
Exit code 1
50:  outcome: blocked
51:  blocked_by: metadata_insufficient
52-  notes: The numbers come from single representative fish and trials. Fig1-S1.ipynb selects them
53-    by the index of a data folder and a trial number (for example DC folder 29, trial 79), and the
54-    dandiset gives no mapping from those folders to its subjects, nor the original file names.
55-- claim: fig2d-shared-architecture
56:  outcome: blocked
57:  blocked_by: data_missing
58-  notes: The two-photon imaging data are not in the dandiset, which holds only freely swimming
59-    tracking. The GitLab repository the paper names for "all behavioral and imaging data" holds
60-    notebooks only, and no other dandiset of this lab or paper was found on the archive.
61-- claim: fig2g-dsi-similar
62:  outcome: blocked
63:  blocked_by: data_missing
64-  notes: Imaging data not in the dandiset, nor found elsewhere (see fig2d-shared-architecture).
65-- claim: fig2h-fewer-motion-responsive
66:  outcome: blocked
67:  blocked_by: data_missing
68-  notes: Imaging data not in the dandiset, nor found elsewhere (see fig2d-shared-architecture).
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
def show(name, d, depth=0):
    if depth>3: return
    if isinstance(d,dict):
        if "properties" in d:
            print("  "*depth+name, "required:", d.get("required"), "props:", list(d["properties"].keys()))
            for k,v in d["properties"].items():
                if isinstance(v,dict) and ("enum" in v): print("  "*(depth+1)+k,"enum",v["enum"])
                show(k, v, depth+1)
        if "items" in d: show(name+"[]", d["items"], depth+1)
show("root", s)
EOF
```

```
root required: ['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes'] props: ['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
    datasets[] required: ['archive', 'id', 'version', 'relation'] props: ['archive', 'id', 'version', 'modified', 'doi', 'relation']
      relation enum ['primary', 'reuses']
    missing_datasets[] required: ['why'] props: ['archive', 'id', 'name', 'why']
  deprecated required: ['date', 'reason'] props: ['date', 'reason', 'superseded_by']
  provenance required: ['kind', 'accountable'] props: ['kind', 'accountable', 'agent', 'runner', 'author_notes']
    kind enum ['agent', 'person']
    accountable required: ['name'] props: ['name', 'orcid', 'ror']
    agent required: ['harness', 'model', 'protocol'] props: ['harness', 'model', 'protocol']
    runner required: ['platform'] props: ['platform', 'url']
    outcomes[] required: ['claim', 'outcome'] props: ['claim', 'outcome', 'blocked_by', 'notes', 'notebook', 'output', 'measured', 'deviations', 'assumed', 'seed_sensitive', 'proposed']
      outcome enum ['reproduced', 'partially_reproduced', 'not_reproduced', 'blocked']
      blocked_by enum ['data_missing', 'metadata_insufficient', 'methods_underspecified', 'data_unreadable', 'dataset_missing', 'too_large', 'not_runnable', 'other']
      proposed required: ['outcome', 'reason'] props: ['outcome', 'blocked_by', 'reason']
        outcome enum ['reproduced', 'partially_reproduced', 'not_reproduced', 'blocked']
        blocked_by enum ['data_missing', 'metadata_insufficient', 'methods_underspecified', 'data_unreadable', 'dataset_missing', 'too_large', 'not_runnable', 'other']
    verifications[] required: ['date', 'kind', 'by', 'results'] props: ['date', 'kind', 'by', 'results', 'reviewed', 'findings']
      kind enum ['agent', 'person', 'paper_author']
    findings[] required
[... 17 more lines not kept]
```

**Agent**

Writing the attempt record.

**Agent calls Write**

```json
{
 "file_path": "attempts/ludlow-2026-01.yaml",
 "content": "schema_version: 3\nid: ludlow-2026-01\ndatasets:\n- archive: dandi\n  id: \"001851\"\n  version: 0.260521.0237\n  doi: 10.48324/dandi.001851/0.260521.0237\n  relation: primary\npaper: doi:10.7554/elife.112125\ndate: 2026-12-10\nentry: ludlow-2026\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/48552713631\ninputs:\n- what: Method details only, no data. The roll controller fit (half-stroke amplitudes, delay grid,\n    delay selection, fit window), the quasi-steady model and its constants, and the sign\n    conventions of the wing and body angles, read from the MATLAB code the paper's Data\n    availability statement links.\n  source: https://github.com/itaicohengroup/Fly-Hull-Reconstruction at commit a201b11eff90a6f9eacfeb1241e4d769c2489472\noutcomes:\n- claim: fig1ij-stroke-amplitude-asymmetry\n  outcome: partially_reproduced\n  notebook: reproduce_ludlow_2026.ipynb\n  output: claim:fig1ij-stroke-amplitude-asymmetry\n  notes: >-\n    16 of the 17 control roll perturbation movies (SS01062 > UAS-GtACR1) are measured; one has no\n    complete pre-perturbation wingbeat. The upper wing's stroke amplitude falls in all 16 (mean\n    -35.3 degrees, range -62.0 to -17.8; Wilcoxon p = 3.1e-05; 95% bootstrap interval -40.6 to\n    -30.7). The lower wing's mean change is +6.6 degrees (median 7.8, increase in 9 of 16), not\n    significant (Wilcoxon p = 0.25; bootstrap interval -2.0 to 15.3, which includes zero under all\n    five seeds, lower bound -2.0 to -1.8). With the code's amplitude (O1b) the values are -34.6 and\n    +5.9 (p = 3.1e-05 and 0.23). The upper decrease is larger than the lower change. The criterion's\n    two readings of the control set (all control perturbation movies, or the 17 of Figure 1I) are\n    the same movies here. Only the upper-wing part holds, which the criterion calls partial.\n  deviations:\n  - The files end at 40 ms, so the peak corrective wingbeat is sought within 22 to 40 ms, not 22 to\n    50 ms (Methods, Mechanical perturbation experiments, paragraph 4).\n  - Nothing in the files marks the roll perturbation movies; they are the GtACR1 experiments whose\n    median roll excursion from 15 to 30 ms exceeds 10 degrees (helper, movie_table).\n  - The upper wing is taken from the sign of the roll change; the files do not document that sign,\n    and the notebook finds it from the data (cell roll-sign), opposite to the convention of the\n    paper's code.\n  - The lower wing's corrective wingbeat is the one overlapping most with the upper wing's peak\n    corrective wingbeat; the Methods define one peak corrective wingbeat without saying how the two\n    wings' wingbeats are paired (a choice that cannot change which wingbeat is used by more than\n    the half-stroke offset between wings).\n- claim: fig1lm-wing-pitch-changes\n  outcome: reproduced\n  notebook: reproduce_ludlow_2026.ipynb\n  output: claim:fig1lm-wing-pitch-changes\n  notes: >-\n    Upper wing peak wing pitch change mean -9.0 degrees (median -5.1, range -46.6 to 11.9),\n    Wilcoxon p = 0.044, 95% bootstrap interval -16.7 to -2.2 (upper bound -2.21 to -2.00 over the\n    five seeds), decrease in 10 of 16 movies, more than half. Lower wing pitch amplitude change\n    mean -15.6 degrees (Wilcoxon p = 0.00021). The same holds with the peak corrective wingbeat\n    chosen under O1b (-8.9, p = 0.044, 10 of 16; -15.8).\n  deviations:\n  - As for fig1ij-stroke-amplitude-asymmetry (window to 40 ms, perturbation movies found by their\n    roll, roll sign from the data).\n- claim: fig1n-upper-stroke-unchanged-by-inhibition\n  outcome: partially_reproduced\n  notebook: reproduce_ludlow_2026.ipynb\n  output: claim:fig1n-upper-stroke-unchanged-by-inhibition\n  notes: >-\n    Groups in the dataset, as filed, control 16, i1 21, i2 29, b3 12 movies (O1a). Median upper\n    stroke change control -33.0, i1 -35.1, i2 -34.7, b3 -24.5 degrees. O3(a), two-group\n    Kruskal-Wallis against control with Bonferroni over three groups, corrected p 1, 1 and 0.23\n    (0.39 for b3 with the paper's five comparisons); O3(b) omnibus p = 0.55, corrected 1. No\n    difference under either reading, either amplitude reading, or any way of counting the 21\n    recordings filed under both i1 and i2. b1 and b2 are not in the dataset, so the claim is at\n    most partially reproduced. All 21 i1 movies are copies of i2 movies, so i1 inhibition is not\n    tested on data of its own.\n  deviations:\n  - b1 and b2 (Kir2.1, Whitehead et al. 2022) are not in the dataset; three of the five groups are\n    tested.\n  - Bonferroni over the three comparisons the dataset allows; the paper's five are shown as a\n    variant.\n  - The criterion's two readings of the control movies are the same 17 movies here.\n- claim: fig1o-lower-stroke-unchanged-by-inhibition\n  outcome: partially_reproduced\n  notebook: reproduce_ludlow_2026.ipynb\n  output: claim:fig1o-lower-stroke-unchanged-by-inhibition\n  notes: >-\n    Median lower stroke change control 7.8, i1 1.5, i2 1.7, b3 6.8 degrees (O1a). O3(a) corrected\n    p all 1 (O1a) and at least 0.28 (O1b); O3(b) omnibus p = 0.80 (O1a) and 0.39 (O1b), corrected\n    1. The smallest corrected omnibus p over the variants of the shared recordings is 0.56. No\n    difference; b1 and b2 missing, so partially reproduced.\n  deviations:\n  - As for fig1n-upper-stroke-unchanged-by-inhibition.\n- claim: fig1pq-wing-pitch-unchanged-by-inhibition\n  outcome: partially_reproduced\n  notebook: reproduce_ludlow_2026.ipynb\n  output: claim:fig1pq-wing-pitch-unchanged-by-inhibition\n  notes: >-\n    Upper wing peak pitch change medians control -5.1, i1 -4.3, i2 -2.5, b3 -4.2 degrees; lower\n    wing control -12.6, i1 -3.9, i2 -4.8, b3 -6.3. O3(a) corrected p at least 0.40 (lower wing, i1)\n    and O3(b) omnibus corrected p 1 for both panels, under every variant. Neither panel shows a\n    difference; the cap for b1 and b2 in fig1n-upper-stroke-unchanged-by-inhibition applies, so\n    partially reproduced.\n  deviations:\n  - As for fig1n-upper-stroke-unchanged-by-inhibition.\n- claim: figs1-2-controller-gains-unchanged\n  outcome: partially_reproduced\n  notebook: reproduce_ludlow_2026.ipynb\n  output: claim:figs1-2-controller-gains-unchanged\n  notes: >-\n    All 79 perturbation movies give a fit; 22 with the delay at the 2 ms bound are excluded (10 in\n    the code's variant). Medians, control K_i 0.72, K_p 0.0036 s, delay 3.7 ms (n = 15); i1 0.62,\n    0.0044, 4.0 ms; i2 0.63, 0.0045, 4.2 ms; b3 0.74, 0.0036, 3.9 ms. No parameter differs under\n    O3(a) (smallest corrected p 0.44) or O3(b) (corrected p 1), and in the code's variant (rho not\n    offset) the smallest corrected p is 0.31. b1 and b2 missing, so partially reproduced.\n  deviations:\n  - Fit window 5 to 40 ms, as the files end at 40 ms (the code's window ends at 50 ms).\n  - The files' roll angle is negated so that the gains are positive for a stable system, as the\n    Methods state; its sign is opposite to the code's (cell roll-sign).\n  - The gains are fit by linear least squares at each delay; the model is linear in them, so this\n    is the minimum the code's Levenberg-Marquardt fit reaches.\n  - Body roll is low-pass filtered at 100 Hz (Methods) with a 2nd-order zero-phase Butterworth\n    filter, a standard choice.\n- claim: fig2abc-i1-activation\n  outcome: reproduced\n  notebook: reproduce_ludlow_2026.ipynb\n  output: claim:fig2abc-i1-activation\n  notes: >-\n    58 of 62 i1 activation movies and 222 control movies (reading B) are measured. Stroke amplitude\n    change median -29.8 against -1.4 degrees (corrected p below 1e-4 under every reading); peak wing\n    pitch -5.9 against -0.4 (p below 1e-4); mean wing pitch amplitude change -9.1. Body pitch from\n    onset to 40 ms mean -7.7 against +0.9 degrees (corrected p below 1e-4), stim minus pre-stim\n    -2.2 against 1.1 (corrected p 0.0033). Mean roll changes 3.3 and 0.35, yaw 0.30 and 0.62,\n    smaller than the pitch changes (7.7 and 2.2). The same holds with the control as filed (A) and\n    with the 195 files of the paper's count (C).\n  deviations:\n  - Pre-stim holds one or two wingbeats (the files start at -10 ms), not four.\n  - The body-angle end point is 40 ms, where the files end, not 45 ms.\n  - The CsChrimson control excludes the 47 recordings also filed as i2 activation (reading B); the\n    filed set (A) and the 195 files of the paper's count (C) are shown and give the same outcome.\n- claim: fig2def-i2-activation\n  outcome: partially_reproduced\n  notebook: reproduce_ludlow_2026.ipynb\n  output: claim:fig2def-i2-activation\n  notes: >-\n    32 of the 47 i2 activation movies are measured. Stroke amplitude change median -28.5 against\n    -1.4 degrees (p below 1e-4); peak wing pitch change mean -4.1, significant with the two wings\n    entered (corrected p 0.0015 under B, 0.0065 under A, 0.0020 under C) and with wings averaged\n    under B and C (0.030, 0.038), not under A (0.070); mean wing pitch amplitude change -1.2. Body\n    pitch does not fall significantly against control, from onset to 40 ms (mean -1.1 against +0.9,\n    corrected p 0.32) or by period (corrected p 1.0). The stroke result holds and the body pitch part\n    fails, so partially reproduced. The 47 files are copies of 47 files filed as CsChrimson\n    controls; under reading A the same recordings are on both sides of the test.\n  deviations:\n  - As for fig2abc-i1-activation.\n- claim: fig2ghi-b3-inhibition\n  outcome: reproduced\n  notebook: reproduce_ludlow_2026.ipynb\n  output: claim:fig2ghi-b3-inhibition\n  notes: >-\n    135 of 139 b3 inhibition movies are measured. Stroke amplitude change median +5.2 against -0.4\n    (GtACR1 control, 141 movies) and -1.4 degrees (CsChrimson control), corrected p below 1e-4 for\n    both. Body pitch from onset to 40 ms mean +4.5 against +2.3 (GtACR1, corrected p 0.028) and\n    +0.9 (CsChrimson, corrected p 0.0001); stim minus pre-stim not significant (corrected p 1.0\n    for both). Median peak wing pitch change +0.47 degrees against -5.86 for i1 activation. The\n    criterion holds under the first time reading and both controls; under the second time reading\n    the body pitch part fails.\n  deviations:\n  - As for fig2abc-i1-activation (pre-stim wingbeats, end point 40 ms).\n- claim: fig2s1-no-effect-other-manipulations\n  outcome: not_reproduced\n  notebook: reproduce_ludlow_2026.ipynb\n  output: claim:fig2s1-no-effect-other-manipulations\n  notes: >-\n    i1 inhibition (26 movies) shows no difference from the GtACR1 control in stroke amplitude, peak\n    wing pitch or body pitch (corrected p 1). i2 inhibition (33 movies) increases stroke amplitude,\n    median +2.1 against -0.4 degrees (mean +2.6 against -0.2), corrected p 0.025 (O1a, wings\n    averaged), 0.014 (two wings), 0.046 and 0.032 (O1b); the omnibus test over control, i1 and i2\n    inhibition gives p = 0.019, corrected over two panels 0.037. Peak wing pitch and body pitch do\n    not differ. A difference is found under every reading, so the absence is not reproduced. There\n    are no b3 activation files, so its part of the claim is not tested.\n  deviations:\n  - No b3 activation data; the supplement's third group is not tested.\n  - The criterion's two control readings are the same here (the GtACR1 control for i1 and i2).\n- claim: fig2jk-two-functional-groups\n  outcome: partially_reproduced\n  notebook: reproduce_ludlow_2026.ipynb\n  output: claim:fig2jk-two-functional-groups\n  notes: >-\n    Median stroke amplitude change control -1.4, i1 -29.8, i2 -28.5, b3 +5.2 degrees (omnibus p =\n    4.2e-42); peak wing pitch control -0.4, i1 -5.9, i2 -3.4, b3 +0.5 (omnibus p = 1.8e-11). Of\n    the claims this one depends on, fig2abc and fig2ghi are reproduced and fig2def is partially\n    reproduced; b1 and b2 are not in the dataset. Partially reproduced.\n  deviations:\n  - b1 and b2 activation (Whitehead et al. 2022) are not in the dataset.\n- claim: fig3de-stroke-amplitude-little-roll-torque\n  outcome: reproduced\n  notebook: reproduce_ludlow_2026.ipynb\n  output: claim:fig3de-stroke-amplitude-little-roll-torque\n  notes: >-\n    16 full-length control perturbation movies. On the average wingbeats (O5b, ellipse area) the\n    roll y-contrasts of lower and upper stroke are 3.1 and 5.6 x 1e-10 N m against x-contrasts of\n    12.8 and 10.4; the condition holds under all three contrast readings, and in 0.69 of the movies\n    (O5a) under each. With the code's wing area it holds on the average under all readings and in\n    0.56 to 0.62 of movies. As a check of the model, the wingbeat-mean force is 0.50 of the fly's\n    weight with the ellipse area and 1.89 with the code's.\n  deviations:\n  - The paper's single hand-picked movie is not identified; the claim's readings, every movie by\n    majority (O5a) and the average wingbeats (O5b), are run.\n  - Selection criterion 1 (in view from -20 to 50 ms) cannot be checked, the files holding -10 to\n    40 ms; full-length files are used. Criterion 2 (no volitional maneuver) has no definition and\n    is not applied.\n  - The maximally corrective wingbeat is sought within 22 to 40 ms, as for Figure 1.\n  - Wing velocities are central differences on the 50-point wingbeat over its duration (the code's\n    spline derivative is not in the repository), and no body motion enters (the files hold no\n    centre-of-mass track; the Methods do not say it was used). A standard choice; one time base\n    serves every profile of a heatmap.\n- claim: fig3f-upper-wing-pitch-drives-roll-torque\n  outcome: reproduced\n  notebook: reproduce_ludlow_2026.ipynb\n  output: claim:fig3f-upper-wing-pitch-drives-roll-torque\n  notes: >-\n    On the average wingbeats the upper wing pitch roll y-contrast is 8.0 x 1e-10 N m (readings a,\n    b, c 8.0, 9.2, 6.7), in the corrective direction (the all-variable change is +15.9) and larger\n    than every other variable's (lower stroke 3.1, upper stroke 5.6, lower pitch 2.4, upper\n    deviation -2.2, lower deviation -1.2). It holds under all readings with the ellipse area, and\n    in 0.56 of the movies under contrast readings a and b (0.38 under c). With the code's area it\n    holds on the average under readings a and b.\n  deviations:\n  - As for fig3de-stroke-amplitude-little-roll-torque.\n- claim: fig3hj-stroke-amplitude-drives-z-torque\n  outcome: not_reproduced\n  notebook: reproduce_ludlow_2026.ipynb\n  output: claim:fig3hj-stroke-amplitude-drives-z-torque\n  notes: >-\n    On the average wingbeats both stroke z y-contrasts are corrective and not little (lower -5.9,\n    upper -13.8 x 1e-10 N m, corrective sign negative, all-variable change -9.0), but the upper\n    wing pitch z y-contrast is 6.8, above 5e-10 N m (rule i) and above a quarter of the largest z\n    contrast, 16.0 (rule ii). The condition fails under every reading on the average, and holds in\n    at most 0.44 of the movies (0.50 with the code's area), never a majority.\n  deviations:\n  - As for fig3de-stroke-amplitude-little-roll-torque.\n- claim: fig3s2-other-variables-small-torque\n  outcome: reproduced\n  notebook: reproduce_ludlow_2026.ipynb\n  output: claim:fig3s2-other-variables-small-torque\n  notes: >-\n    On the average wingbeats the roll and z y-contrasts of lower wing pitch (2.4, 4.4), upper\n    deviation (-2.2, -0.8) and lower deviation (-1.2, 0.1 x 1e-10 N m) are all below 5e-10 N m\n    (rule i), under all three contrast readings. Under rule ii the lower pitch z contrast (4.4)\n    exceeds a quarter of the largest (16.0). On single movies the condition holds in at most 0.25.\n    With the code's area it holds on the average only under contrast reading c and rule ii. The\n    outcome rests on O5b with rule i.\n  deviations:\n  - As for fig3de-stroke-amplitude-little-roll-torque.\n- claim: fig4cf-i1-unilateral-torques\n  outcome: not_reproduced\n  notebook: reproduce_ludlow_2026.ipynb\n  output: claim:fig4cf-i1-unilateral-torques\n  notes: >-\n    46 of 56 full-length i1 activation movies have a pre-stimulus and a post-stimulus wingbeat. On\n    the average wingbeats the right-wing stroke roll y-contrast is 9.6 x 1e-10 N m and the wing\n    pitch one 7.7 (readings b and c 11.5 against 10.8, 7.2 against 4.9): the stroke contributes\n    more roll torque than wing pitch, the reverse of the claim. The stroke z y-contrast (-16.6) is\n    most of the all-variable z change (-20.7) and the pitch z contrast is small (0.04). The\n    condition fails under every reading on the average and holds in at most 0.15 of the movies.\n  deviations:\n  - The post-stimulus wingbeat is the first complete one beginning 30 to 40 ms after onset, in\n    place of one chosen by hand; it must end by 40 ms where the files end.\n  - The corrective signs are those of the Figure 3 analysis under the same O5 reading.\n  - As for fig3de-stroke-amplitude-little-roll-torque (model, derivatives, criterion 1 and 2).\n- claim: fig4gj-i2-unilateral-torques\n  outcome: reproduced\n  notebook: reproduce_ludlow_2026.ipynb\n  output: claim:fig4gj-i2-unilateral-torques\n  notes: >-\n    26 of 34 full-length i2 activation movies are used. On the average wingbeats the stroke roll\n    y-contrast (9.6 x 1e-10 N m) is corrective and larger than the wing pitch one (5.5), the stroke\n    z y-contrast (-13.0) is corrective and not little, and the pitch z y-contrast (-0.45) is little\n    under both rules; this holds under all three contrast readings with the ellipse area. On\n    single movies it holds in at most 0.42. These i2 files are copies of files also filed as\n    CsChrimson controls; their phenotype is that of activation (stroke amplitude -28.5 degrees).\n  deviations:\n  - As for fig4cf-i1-unilateral-torques.\n- claim: fig4kp-stroke-increase-torques\n  outcome: partially_reproduced\n  notebook: reproduce_ludlow_2026.ipynb\n  output: claim:fig4kp-stroke-increase-torques\n  measured: 4.3\n  notes: >-\n    Only b3 inhibition is in the dataset, so the ratio has two pairs (i1/b3, i2/b3), not six. On\n    the average wingbeats (O5b) the median ratio is 7.1 to 7.9 for z torque, 5.5 to 6.5 for roll\n    under contrast readings a and b, and 4.30 for roll under reading c (in range 1.8 to 4.4). On\n    single movies (O5a, median magnitudes) it is 1.9 to 4.0 under every reading, in range. The b3\n    pattern (roll y-contrast little, z y-contrast corrective and larger than roll; roll 1.7, z -1.9\n    x 1e-10 N m on the average) holds on the average under rule i, and in at most 0.33 of movies.\n    Ratio and b3 pattern hold together only on the average wingbeats, roll torque, contrast reading\n    c and rule i (measured 4.30). b1 and b2 missing, so partially reproduced. The result rests on\n    that one combination of readings.\n  deviations:\n  - b1 and b2 (Whitehead et al. 2022) are not in the dataset; the ratio uses two pairs.\n  - Under O5a the ratio uses the median of per-movie contrast magnitudes per condition; the\n    criterion does not say how per-movie values combine.\n  - As for fig4cf-i1-unilateral-torques.\n- claim: fig5c-two-input-clusters\n  outcome: blocked\n  blocked_by: not_runnable\n  notes: >-\n    The claim rests on the BANC (Brain and Nerve Cord) electron-microscopy connectome, outside the\n    dandiset. The paper names no version, materialization or link; the dataset is served through\n    CAVE and Codex, which need a user account and token that this run does not have, so no pinned\n    copy could be read.\n- claim: fig5d-midline-pathways-cluster\n  outcome: blocked\n  blocked_by: not_runnable\n  notes: >-\n    As fig5c-two-input-clusters; the BANC connectome could not be read here, and the paper does not\n    identify the example pathway's neurons.\nfindings:\n- kind: other\n  about: data\n  severity: critical\n  statement: >-\n    69 recordings are deposited twice, with identical traces, under two genotypes. All 21 roll\n    perturbation movies filed as SS41039 > UAS-GtACR1 (i1 inhibition) are also filed as SS37246 >\n    UAS-GtACR1 (i2 inhibition), and one perturbation movie is filed under both SS37246 and SS98650\n    > UAS-GtACR1 (b3). Nothing in the files shows which genotype is right, so an analysis that\n    takes them as given counts the same flights as two motor neuron conditions.\n  notebook: reproduce_ludlow_2026.ipynb\n  output: finding-duplicate-recordings\n- kind: other\n  about: data\n  severity: critical\n  statement: >-\n    All 47 files of i2 activation (SS37246 > UAS-CsChrimson, experiment 25072018/Expr_13) are the\n    same recordings as 47 files filed as the CsChrimson genetic control (SS010162 >\n    UAS-CsChrimson). Their data show the activation phenotype (median stroke amplitude change -28.5\n    degrees, against -4.0 to +1.7 in every other control experiment), so the control set is\n    contaminated with activation flights.\n  notebook: reproduce_ludlow_2026.ipynb\n  output: finding-i2-activation-filed-as-control\n- kind: metadata_insufficient\n  about: data\n  severity: major\n  statement: >-\n    Nothing in the files marks the magnetic roll perturbation. Every file is described as a \"Free\n    flight optogenetics experiment\", the timing of the magnetic pulse is not recorded, and the\n    roll perturbation movies can only be told apart from free-flight movies by the body roll they\n    show (median excursion 20 to 68 degrees per perturbation experiment, 2 to 9 in free flight).\n    One single-movie experiment (08042025/Expr_213, 7 degrees) cannot be classified from the data.\n  notebook: reproduce_ludlow_2026.ipynb\n  output: finding-no-perturbation-marker\n- kind: metadata_insufficient\n  about: data\n  severity: major\n  statement: >-\n    The sign convention of the body roll angle is not documented, and it is the opposite of the\n    convention of the analysis code the paper links. The quasi-steady roll torque of the labelled\n    wings, in the code's geometry, falls as the measured roll acceleration rises (Spearman rho =\n    -0.69 over 251 wingbeats after perturbations). A user who takes the code's convention assigns\n    the upper and lower wings the wrong way round.\n  notebook: reproduce_ludlow_2026.ipynb\n  output: finding-roll-sign-undocumented\n- kind: data_missing\n  about: data\n  severity: major\n  statement: >-\n    The files hold 50 ms per movie, from 10 ms before to 40 ms after LED onset (73 files end\n    earlier). The paper's analyses use the four wingbeats before onset (about 18 ms), a correction\n    window up to 50 ms, flight in view up to 45 ms, and movies in view from -20 to 50 ms for the\n    quasi-steady analysis, so none of these can be repeated as described.\n  notebook: reproduce_ludlow_2026.ipynb\n  output: finding-time-window\n- kind: data_missing\n  about: data\n  severity: major\n  statement: >-\n    The b3 activation flights (SS98650 > UAS-CsChrimson, 68 movies in the paper) are not in the\n    dandiset, although the paper says all behavioral data collected for it are deposited there.\n    Several group counts are far from the paper's legends, for i1 activation 62 files against 119,\n    i1 inhibition 28 against 100, the GtACR1 control 167 against 557 or 345, and the CsChrimson\n    control 310 against 195. The b1 and b2 data the paper reuses from Whitehead et al. (2022) are\n    not in it either.\n  notebook: reproduce_ludlow_2026.ipynb\n  output: finding-group-counts\n- kind: metadata_error\n  about: data\n  severity: major\n  statement: >-\n    The OptogeneticSeries holds the same value, 0.232 W, at every sample from -10 to 40 ms,\n    including before LED onset, with a rate of NaN, so it does not show the 50 ms stimulus. Every\n    file gives an excitation wavelength of 625 nm, including the GtACR1 files, for which the paper\n    used a 565 nm green LED. The session descriptions give the stimulus as \"from 0.0ms to 0.05ms\n    (duration 0.05ms)\", which is 50 ms written in seconds with a millisecond unit, and the\n    stimulus site's location is \"TBD\".\n  notebook: reproduce_ludlow_2026.ipynb\n  output: finding-optogenetic-metadata\n- kind: metadata_error\n  about: data\n  severity: minor\n  statement: >-\n    The genetic control crossed to CsChrimson is filed as SS010162 in its genotype, session ids\n    and file names; the paper's line is SS01062. The strain strings read \"SS01062>UAS-UAS-GtACR1\".\n    One b3 experiment is dated 29012014 (Expr_97, between Expr_99 and Expr_100 of 2024), before\n    these lines were made.\n  notebook: reproduce_ludlow_2026.ipynb\n  output: finding-labels\n- kind: data_missing\n  about: data\n  severity: minor\n  statement: >-\n    The files hold no centre-of-mass position, one of the 12 degrees of freedom the paper's hull\n    reconstruction gives per frame. No analysis tested here needs it.\n- kind: methods_unavailable\n  about: paper\n  statement: >-\n    Questions for the authors, where the paper leaves a method open and this attempt ran each\n    reading. How is stroke amplitude per wingbeat computed (maximum minus minimum stroke angle,\n    or the code's flip-to-flip differences)? How is the Kruskal-Wallis test with Bonferroni\n    correction applied (each group against control, or an omnibus test), and which control movies\n    enter Figure 1N to Q? At what time are the body angle changes of Figure 2 read? Which movies\n    were the representative ones of Figures 3 and 4, and was body motion included in the\n    quasi-steady torques? Which wing area was used (the Methods' ellipse gives half the fly's\n    weight here, the code's area 1.9 times it)?\n- kind: paper_inconsistency\n  about: paper\n  statement: >-\n    The Methods cite panels Figure 1F-H, J-L, O-R, Figure 1S-V and Figure 1T-V, and the legend of\n    Figure 1 supplement 2 refers to panel R, but Figure 1 has panels A to Q. Figure 2J lists one\n    control (N = 195, the CsChrimson control) for all groups, including b3 inhibition, which panel\n    G compares with the GtACR1 control (N = 557); the Figure 2 supplement gives the GtACR1 control\n    as N = 345.\n"
}
```

```
File created successfully at: attempts/ludlow-2026-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; grep -n "—\|rather\|\*\*" attempts/ludlow-2026-01.yaml | head
```

```
Thu Dec 10 14:04:46 UTC 2026
```

**Agent**

Correcting a few numbers in the record against the outputs (fig1o, figs1-2, fig3s2, fig4kp).

**Agent calls Bash**

```bash
cd attempts && python - <<'EOF'
s=open("ludlow-2026-01.yaml").read()
rep=[("p all 1 (O1a) and at least 0.28 (O1b)","p all 1 (O1a) and at least 0.27 (O1b)"),
("No parameter differs under\n    O3(a) (smallest corrected p 0.44)","No parameter differs under\n    O3(a) (smallest corrected p 0.34, K_p of i2 with the shared recordings counted once)"),
("On single movies the condition holds in at most 0.25.","On single movies the condition holds in at most 0.25 (0.31 with the code's area)."),
("the median ratio is 7.1 to 7.9 for z torque","the median ratio is 7.1 to 8.4 for z torque")]
for a,b in rep:
    assert a in s, a
    s=s.replace(a,b)
open("ludlow-2026-01.yaml","w").write(s)
EOF
cd .. && grep -n "smallest corrected p\|7.1 to" attempts/ludlow-2026-01.yaml
```

```
119:    O3(a) (smallest corrected p 0.34, K_p of i2 with the shared recordings counted once) or O3(b) (corrected p 1), and in the code's variant (rho not
120:    offset) the smallest corrected p is 0.31. b1 and b2 missing, so partially reproduced.
297:    the average wingbeats (O5b) the median ratio is 7.1 to 8.4 for z torque, 5.5 to 6.5 for roll
```

**Agent**

Now the README, then the full check and run.

**Agent calls Write**

```json
{
 "file_path": "entries/ludlow-2026/README.md",
 "content": "# Ludlow et al. (2026) from dandiset 001851\n\nTests the findings of [Ludlow et al. (2026)](https://doi.org/10.7554/elife.112125) that can be\ntested on [DANDI:001851](https://dandiarchive.org/dandiset/001851/0.260521.0237). The dandiset holds\nthe body and wing kinematics of 866 free-flight movies of *Drosophila*, some with magnetic roll\nperturbations, with the i1, i2 or b3 wing steering motor neurons activated (CsChrimson) or\ninhibited (GtACR1).\n\n| Claim | Outcome |\n|---|---|\n| Upper wing stroke amplitude falls, lower rises, during roll correction (Fig 1I-J) | Partially reproduced |\n| Upper wing peak pitch and lower wing pitch amplitude fall (Fig 1L-M) | Reproduced |\n| Inhibiting single motor neurons leaves the stroke and pitch changes unchanged (Fig 1N, 1O, 1P-Q) | Partially reproduced (three claims) |\n| Roll controller gains unchanged by inhibition (Fig 1 supplement 2) | Partially reproduced |\n| i1 activation pitches flies down and shortens the stroke (Fig 2A-C) | Reproduced |\n| i2 activation gives similar results (Fig 2D-F) | Partially reproduced |\n| b3 inhibition lengthens the stroke and pitches flies up (Fig 2G-I) | Reproduced |\n| i1, i2 inhibition and b3 activation have no effect (Fig 2 supplement 1) | Not reproduced |\n| Two functional groups of muscles (Fig 2J-K) | Partially reproduced |\n| Quasi-steady roll torque: stroke amplitude adds little, upper wing pitch dominates (Fig 3D-F) | Reproduced (two claims) |\n| Quasi-steady z torque driven by stroke amplitude, not wing pitch (Fig 3H-J) | Not reproduced |\n| Deviation and lower wing pitch give little torque (Fig 3 supplement 2) | Reproduced |\n| i1 unilateral torques (Fig 4C-F) | Not reproduced |\n| i2 unilateral torques (Fig 4G-J) | Reproduced |\n| Stroke increases give 2 to 4 times smaller torques (Fig 4K-P) | Partially reproduced |\n| Connectome clustering in the BANC dataset (Fig 5C, 5D) | Blocked: not runnable |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nWhat was found about the dataset. 69 recordings are deposited twice under two genotypes: every\ni1 roll perturbation movie is also filed as i2, and every i2 activation movie is also filed as a\nCsChrimson control, where its data show the activation phenotype. No file marks the magnetic\nperturbation; the roll sign is undocumented and opposite to the paper's code; the files hold only\n-10 to 40 ms around LED onset; the optogenetic series is a constant; the b3 activation and the b1\nand b2 data are not deposited, and several group counts differ from the paper's.\n\nChecks made: sampling rate and units against the Methods; one time base for all series of a file;\nLED onset at t = 0 (i1 activation and control differ in stroke amplitude only from 5 to 10 ms after\nonset); magnetic pulse near 15 ms (roll rate of perturbation movies separates from free flight from\n15 to 20 ms); roll sign (quasi-steady roll torque against measured roll acceleration); duplicate\nrecordings; group counts against the paper's legends.\n\nThe attempt record, with the reasons and the differences from the paper's method, is\n[`attempts/ludlow-2026-01.yaml`](../../attempts/ludlow-2026-01.yaml).\n\n- `reproduce_ludlow_2026.ipynb`: the analysis. It takes about eleven minutes, seven of them\n  streaming the files.\n- `roll.py`: loading, wingbeat segmentation and measures, the roll controller fit and the\n  quasi-steady model of the paper's code. Other notebooks on this dandiset can import it.\n"
}
```

```
File created successfully at: entries/ludlow-2026/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/ludlow-2026 2>&1 | tail -30; date -u
```

```
0 error(s)
Thu Dec 10 14:05:23 UTC 2026
```

**Agent**

Check passes. Scanning the entry for style rules before the final run.

**Agent calls Bash**

```bash
grep -n "—\|rather\|Rather" entries/ludlow-2026/* attempts/ludlow-2026-01.yaml | head; grep -o "\*\*[^*]*" entries/ludlow-2026/reproduce_ludlow_2026.ipynb | grep -v "Result" | head; grep -n "\*\*" entries/ludlow-2026/README.md | head
```

```
grep: entries/ludlow-2026/__pycache__: Is a directory
**0.260521.0237
** (doi:10.48324/dandi.001851/0.260521.0237). The paper\ncites the dandiset without a version. This is the only published version, and it is identical in\nasset count and size to the draft, so it is the one pinned.\n\nThe dataset holds 866 NWB files, one per movie. Each has body pitch, roll and yaw and, per wing,\nstroke, deviation and wing pitch angles, sampled at 8000 frames/s from 10 ms before to 40 ms after\nLED onset. It holds no centre-of-mass track, no marker of the magnetic pulse, and no b1 or b2 data\n(Whitehead et al. 2022) or b3 activation data. Roll perturbation movies are told apart from\nfree-flight movies by the body roll they show (helper, `movie_table`).\n\n| Claim | Tested here |\n|---|---|\n| fig1ij-stroke-amplitude-asymmetry | tested |\n| fig1lm-wing-pitch-changes | tested |\n| fig1n-upper-stroke-unchanged-by-inhibition | tested on i1, i2, b3 (b1, b2 not in the dataset) |\n| fig1o-lower-stroke-unchanged-by-inhibition | tested on i1, i2, b3 |\n| fig1pq-wing-pitch-unchanged-by-inhibition | tested on i1, i2, b3 |\n| figs1-2-controller-gains-unchanged | tested on i1, i2, b3 |\n| fig2abc-i1-activation | tested |\n| fig2def-i2-activation | tested |\n| fig2ghi-b3-inhibition | tested |\n| fig2s1-no-effect-other-manipulations | tested on i1 and i2 inhibition (no b3 activation data) |\n| fig2jk-two-functional-groups | tested on i1, i2, b3 (b1, b2 not in the dataset) |\n| fig3de, fig3f, fig3hj, fig3s2 (quasi-steady, roll perturbation) | tested |\n| fig4cf, fig4gj (quasi-steady, i1 and i2 activation) | tested |\n| fig4kp-stroke-increase-torques | tested on b3 inhibition (b1, b2 not in the dataset) |\n| fig5c-two-input-clusters, fig5d-midline-pathways-cluster | blocked: the BANC connectome, outside the dataset, has no version the paper names |",
**",
**",
**",
**",
**",
**",
**",
**",
```

**Agent calls Bash**

```bash
sed -i 's/Dataset: DANDI:001851, version \*\*0.260521.0237\*\*/Dataset: DANDI:001851, version 0.260521.0237/' $TMPDIR/build_nb.py && python $TMPDIR/build_nb.py entries/ludlow-2026/reproduce_ludlow_2026.ipynb && rm -rf entries/ludlow-2026/__pycache__ && grep -c '\*\*0.26' entries/ludlow-2026/reproduce_ludlow_2026.ipynb; time python tools/entry.py all entries/ludlow-2026 2>&1 | tail -5; date -u
```

```
0
Installed kernelspec registry-ludlow-2026 in executed/ludlow-2026/.venv/share/jupyter/kernels/registry-ludlow-2026
0 error(s)
pass  reproduce_ludlow_2026.ipynb  (654 s)

real	11m4.465s
user	3m1.895s
sys	1m3.302s
Thu Dec 10 14:16:33 UTC 2026
```

**Agent**

Passed (654 s). Confirming the outputs are unchanged, then building the handover.

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import json,re
nb=json.load(open("executed/ludlow-2026/reproduce_ludlow_2026.ipynb"))
outs=["".join("".join(o.get("text","")) for o in c["outputs"]) for c in nb["cells"] if c["cell_type"]=="code"]
errs=[o for c in nb["cells"] if c["cell_type"]=="code" for o in c["outputs"] if o.get("output_type")=="error"]
dev=open("dev_out.txt").read()
cells=re.split(r"----- cell \d+\n",dev)[1:]
nd=sum(1 for a,b in zip(outs,cells) if a.strip()!=re.sub(r"\[\d+\.\ds\]\n?$","",b).strip())
print("cells differing:",nd,"errors:",len(errs)); print(outs[0]); print(outs[-1])
EOF
cd  && python tools/entry.py handover entries/ludlow-2026 2>&1 | tail -5; git status --short | head -20
```

```
cells differing: 2 errors: 0
866 NWB files streamed from DANDI:001851/0.260521.0237 in 445 s; peak memory 0.28 GB

total run time 648 s; peak memory 0.42 GB

Traceback (most recent call last):
  File "tools/entry.py", line 58, in <module>
    import nbformat
ModuleNotFoundError: No module named 'nbformat'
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
?? attempts/ludlow-2026-01.yaml
[... 2 more lines not kept]
```

**Agent**

Only the two timing lines differ, and no cell errors. The handover tool needs `nbformat`; running it with uv.

**Agent calls Bash**

```bash
uv run --no-project --with nbformat --with pyyaml --with jsonschema python tools/entry.py handover entries/ludlow-2026 2>&1 | tail -5; ls executed/ludlow-2026/handover/
```

```
Installed 12 packages in 13ms
wrote executed/ludlow-2026/handover
ludlow-2026.yaml
reproduce_ludlow_2026.ipynb
roll.py
```

**Agent calls Bash**

```bash
grep -c "Result:" executed/ludlow-2026/handover/reproduce_ludlow_2026.ipynb; grep -c "## Summary" executed/ludlow-2026/handover/reproduce_ludlow_2026.ipynb; date -u
```

```
0
0
Thu Dec 10 14:17:02 UTC 2026
```

**Agent**

I finished steps 1 to 6 of the Author section, ending with the handover. The entry checks with 0 errors and the notebook runs cleanly from a fresh environment in about 11 minutes. Nothing is committed.

The dataset is pinned to version 0.260521.0237. The paper names no version, and this is the only published one; it is identical to the draft.

**(1) Outcomes**

| Claim | Outcome |
|---|---|
| fig1ij-stroke-amplitude-asymmetry | partially reproduced: the upper wing's stroke falls in all 16 movies (−35°, p = 3e-5); the lower wing's rise (+6.6°) is not significant (p = 0.25) |
| fig1lm-wing-pitch-changes | reproduced |
| fig1n, fig1o, fig1pq (inhibition leaves the changes unchanged) | partially reproduced: no difference found, but b1 and b2 are not in the dataset |
| figs1-2-controller-gains-unchanged | partially reproduced: no difference, b1 and b2 missing; gains are close to Beatus et al. (2015) |
| fig2abc-i1-activation | reproduced |
| fig2def-i2-activation | partially reproduced: body pitch does not fall significantly |
| fig2ghi-b3-inhibition | reproduced, under the onset-to-40 ms body-pitch reading only |
| fig2s1-no-effect-other-manipulations | not reproduced: i2 inhibition raises stroke amplitude (+2.1°, corrected p = 0.025); no b3 activation files |
| fig2jk-two-functional-groups | partially reproduced |
| fig3de, fig3f, fig3s2 | reproduced (fig3s2 only on the average wingbeats with the 5e-10 N·m rule) |
| fig3hj-stroke-amplitude-drives-z-torque | not reproduced: upper wing pitch gives z torque that is not "little" |
| fig4cf-i1-unilateral-torques | not reproduced: stroke gives more roll torque than wing pitch, the reverse of the claim |
| fig4gj-i2-unilateral-torques | reproduced |
| fig4kp-stroke-increase-torques | partially reproduced: b3 only, ratio 4.30 under a single combination of readings |
| fig5c, fig5d (BANC connectome) | blocked, `not_runnable`: no version named, and access needs a CAVE/Codex token this run lacks |

**(2) The dataset, assumptions and questions**

Two findings are rated critical:
- **i1 and i2 inhibition overlap.** All 21 i1 roll-perturbation movies are identical copies of i2 movies, and one i2 movie is also filed as b3. So i1 inhibition is never tested on data of its own.
- **i2 activation is filed twice.** All 47 i2 activation movies are identical copies of movies filed as CsChrimson controls. Their data show the activation effect (stroke −28.5°, against −4.0° to +1.7° in every other control experiment), so they are i2 flights. I excluded them from the control and showed the other control readings as well.

Findings rated major:
- Nothing in the files marks the magnetic roll perturbation. I identified those movies by their body roll (median excursion above 10° per experiment).
- The sign of the roll angle is undocumented and opposite to the paper's code. I established this by comparing the model's roll torque with the measured roll acceleration (Spearman −0.69 over 251 wingbeats). It decides which wing counts as "upper".
- The files cover only −10 to 40 ms around LED onset. So the pre-stimulus period has one or two wingbeats instead of four, and every window that runs to 45 or 50 ms is cut at 40.
- The optogenetic series is a constant 0.232 W, with the light shown as already on before onset. All files say 625 nm, including the GtACR1 ones, which used a 565 nm LED.
- The b3 activation data are missing, and several group counts are far from the paper's (for example i1 activation 62 against 119).

Minor findings: the control line is misspelled "SS010162", one experiment is dated 2014, and there is no centre-of-mass track.

Assumption: one single-movie experiment (Expr_213, 7° of roll) is counted as a perturbation movie. With that choice the free-flight counts match the paper's exactly (34 and 139).

Questions for the paper's authors are recorded as a `methods_unavailable` finding: the stroke-amplitude definition, how the Kruskal-Wallis test was applied, the time point for body angles, which movies were used in Figures 3 and 4, and the wing area. On the area: the Methods' ellipse gives 0.5 times the fly's weight, the code's formula 1.9 times. I also recorded a `paper_inconsistency`: the Methods cite Figure 1 panels R to V, which do not exist, and the control counts in Figure 2 conflict. I asked a reader nothing.

**(3) Where the protocol was unclear**
1. Step 1.3 compares the pinned version with "the newest published one", which does not fit a dataset with only one published version. I noted that the version is identical to the draft.
2. Step 2 does not say what to do when a sign convention can only be established through a model. I used the code's own geometry against the measured kinematics and recorded the result as a finding.
3. The protocol has no rule for duplicates when the data themselves show which copy is right. For the i2 activation movies I followed the phenotype. Where the data could not tell (the inhibition duplicates), I ran every assignment.
4. Under data `elsewhere`, the protocol does not cover a public dataset that needs account credentials and has no version. I blocked those claims as `not_runnable`.
5. `tools/entry.py handover` needs `nbformat`, which is not installed by default. I ran it through `uv run --with nbformat`.

**(4) Runtime and failures**
The full notebook run takes 654 s, 445 s of it streaming the files; peak memory is 0.42 GB. The first full run failed with HTTP 403 when resolving the file download address; I switched to the S3 address in each file's metadata. During development I found and fixed a bug in averaging wingbeats (left and right stroke signs cancelled out) before writing any outcome.

Files are in `entries/ludlow-2026/`:
- `reproduce_ludlow_2026.ipynb`
- `roll.py`
- `README.md`
- `entry.yaml`
- `requirements.in`
- `requirements.lock.txt`

The record is `attempts/ludlow-2026-01.yaml`, and the verifier's package is in `executed/ludlow-2026/handover/`.

## End of run

73 turns, 60 minutes, $7.40 at API prices, result: success.
