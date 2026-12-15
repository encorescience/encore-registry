# cowley-2024 · author-revise-1 · run 48927397235

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls entries/cowley-2024 transcripts/cowley-2024 questions 2>/dev/null; cat transcripts/cowley-2024/verifier-1-report.md
```

```
Sat Dec 12 04:02:03 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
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
[... 322 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -80; ls attempts | grep cowley; ls claims | grep cowley
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 199,676p docs/protocol.md
```

```
## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

### 1. Establish what can be tested

Do this before any analysis.

[... 458 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,42p docs/protocol.md; sed -n 766,830p docs/protocol.md
```

```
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
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/cowley-2024-02.yaml; cat entries/cowley-2024/entry.yaml; wc -l entries/cowley-2024/cowley.py; ls executed/cowley-2024
```

```
schema_version: 3
id: cowley-2024-02
datasets:
- archive: dandi
  id: "000951"
  version: 0.240418.2218
  doi: 10.48324/dandi.000951/0.240418.2218
  relation: primary
paper: doi:10.1038/s41586-024-07451-8
date: 2026-12-11
entry: cowley-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l claims/cowley-2024.yaml; grep -n "^  - id:\|^- id:" claims/cowley-2024.yaml | head -50; sed -n 1,80p claims/cowley-2024.yaml
```

```
983 claims/cowley-2024.yaml
89:- id: methods-courtship-sessions
111:- id: methods-courtship-frames
138:- id: fig1e-distance-changes
165:- id: extfig1c-distance-values
188:- id: extfig1c-blind-larger
217:- id: fig1e-sine-proportion
240:- id: extfig1f-lc10a-lc9-less-song
251:- id: extfig1b-female-in-front
268:- id: extfig1g-control-years
296:- id: fig1f-behaviour-prediction
327:- id: fig1gh-mean-change-prediction
351:- id: extfig4d-ko-beats-do-nok-means
373:- id: extfig3d-ko-vs-do-nok-runs
402:- id: methods-imaging-flies
417:- id: extfig8a-reliable-combinations
447:- id: fig2-artificial-responses
471:- id: fig2e-noise-corrected-r2
498:- id: fig2e-ko-beats-other-networks
521:- id: extfig8b-all-runs
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 80,330p claims/cowley-2024.yaml
```

```
#      at least 4.5 mm/s. Open: whether the angle is averaged as absolute values (a) or signed then
#      made absolute (b); "towards the female" read as the male's velocity projected on the unit
#      vector from male to female.
#   R. Run numbering. The paper's "network run 1" is read as KO_model0 (with DO_model0 and
#      noKO_model0 as its pairs), as the code's figure scripts load it; runs 1 to 10 are models 0
#      to 9.
schema_version: 2
paper: doi:10.1038/s41586-024-07451-8
claims:
- id: methods-courtship-sessions
  statement: >-
    Courtship was recorded and analysed from 459 male-female pairs, 75 control pairs and 13 to 24
    pairs for each of 23 silenced LC types, with no session dropped.
  source: Methods, Courtship experiments, paragraph 1 and the table that follows
  quote: >-
    All flies were used; we did not use any criteria ... to drop fly sessions from analyses. In
    total, behaviour was recorded and analysed from 459 pairs
  expected:
  - quantity: courtship sessions in total
    value: 459
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,420p claims/cowley-2024.yaml; sed -n 614,700p claims/cowley-2024.yaml; sed -n 873,983p claims/cowley-2024.yaml
```

```
significantly with the real mean, for forward velocity and for sine song.
  source: Figure 1g,h and legend; Extended Data Figure 4a
  quote: >-
    The 1-to-1 network also reliably predicts overall mean changes in behaviour across males with
    different silenced LC neuron types, such as forward velocity ( g ) and sine song ( h ).
    Correlation ρ values were significant ( P < 0.002, permutation test; n = 23)
  statistics:
  - test: permutation test of the correlation
    p: 0.002
    p_relation: "<"
    n: 23 LC types
  data: with_inputs
  criterion: >-
    Per LC type, the mean over its held-out courtship frames of the real behaviour and of the KO
    network's prediction with that type's unit knocked out (set to 0, as in training); control
    frames with no unit knocked out are plotted but left out of the correlation (Extended Data
    Figure 4a). Frames per shared detail S, network per R. Pearson correlation across the 23 types
    (the paper writes rho without naming it; Spearman is a variant), significance by permuting the
    pairing of types (1,000 runs here; the paper's P < 0.002 implies at least 500). Reproduced when
    forward velocity and sine song each have rho > 0 with p < 0.002 (or p < 0.001 at 1,000 runs);
[... 269 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/cowley-2024/result.json | head -50; cat questions/cowley-2024.yaml 2>/dev/null; cat questions/README.md | head -40
```

```
{
 "entry": "cowley-2024",
 "python": "3.13",
 "results": [
  {
   "notebook": "01_behaviour_and_data.ipynb",
   "ok": true,
   "seconds": 142,
   "error": null
  },
  {
   "notebook": "02_networks_on_courtship.ipynb",
   "ok": true,
   "seconds": 2352,
   "error": null
  },
  {
   "notebook": "03_networks_on_simple_stimuli.ipynb",
   "ok": true,
   "seconds": 1668,
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py --help 2>&1 | head -30; grep -n "add_argument\|def cmd_\|parallel\|ProcessPool\|Thread" tools/entry.py | head -40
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
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "venv\|nbconvert\|nbclient\|def run" tools/entry.py | head -30; ls -a entries/cowley-2024 executed/cowley-2024; ls ~/.cache 2>/dev/null
```

```
Exit code 2
67:HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
609:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
645:    venv = (output_dir / ".venv").resolve()
646:    python = venv / "bin" / "python"
648:    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
650:    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
663:            [str(python), "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute",
667:            env={**os.environ, "JUPYTER_PATH": str(venv / "share" / "jupyter")})
entries/cowley-2024:
.
..
01_behaviour_and_data.ipynb
02_networks_on_courtship.ipynb
03_networks_on_simple_stimuli.ipynb
04_knockout_simulations.ipynb
README.md
cowley.py
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; python - <<'E'
import json
for nb in ["01_behaviour_and_data.ipynb","02_networks_on_courtship.ipynb","03_networks_on_simple_stimuli.ipynb","04_knockout_simulations.ipynb"]:
    d=json.load(open(nb))
    print("=====",nb)
    for i,c in enumerate(d["cells"]):
        s="".join(c["source"])
        print(f"[{i}] {c['cell_type']} tags={c.get('metadata',{}).get('tags')} :: {s[:150]!r}")
E
```

```
===== 01_behaviour_and_data.ipynb
[0] markdown tags=None :: "# Cowley et al. (2024): courtship behaviour and the dataset's contents (dandiset 000951)\n\nPaper: Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow "
[1] code tags=None :: 'import zlib\nimport numpy as np\nimport pandas as pd\nimport cowley as c\n\npd.set_option("display.width", 200)\npd.set_option("display.max_columns", 40)\npd'
[2] markdown tags=None :: '## Data check'
[3] code tags=['sanity'] :: 'assets = c.list_assets()\ndef kind(p):\n    if p.endswith("_behavior+image.nwb"): return "courtship NWB"\n    if p.endswith(".mp4"): return "courtship vi'
[4] markdown tags=None :: 'Checks of the description against the values:\n\n- Units of positions: the series say "meters", but the values run from about 4.7 to 42.8 and the male\'s'
[5] code tags=['sanity'] :: 'def image_track_lags(row, start=20000, n=1500, lags=(-3, -2, -1, 0, 1, 2, 3)):\n    t = c.load_tracks(row.asset_id)\n    with c.open_h5(row.asset_id) as'
[6] markdown tags=None :: '## Findings in the data'
[7] code tags=['finding-empty-files'] :: 'other = assets[assets.kind == "other NWB"]\nprint(len(other), "NWB files named like sub-X_ses-(-...--).nwb, sizes", sorted(other["size"].unique()))\nwit'
[8] code tags=['finding-position-units'] :: 'with c.open_h5(sessions.asset_id.iloc[0]) as f:\n    d = f[c.JOINTS + "male body position/data"]\n    print("unit attribute:", d.attrs["unit"], "| conve'
[9] code tags=['finding-song-label-rate'] :: 'with c.open_h5(sessions.asset_id.iloc[0]) as f:\n    g = f[c.B + "Song labels/song labels"]\n    print("song labels rate attribute:", g["starting_time"]'
[10] code tags=['finding-angular-jumps'] :: 'print("frames with |angular velocity| > 90 deg/bin: median fraction per session",\n      f"{M.frac_ang_jump.median():.2e}", "| sessions with any:", int'
[11] code tags=['finding-imaging-unlabelled'] :: 'img = assets[assets.kind == "imaging NWB"].sort_values("path")\nprint(len(img), "imaging files;", img.path.str.extrac
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; python - <<'E'
import json
d=json.load(open("02_networks_on_courtship.ipynb"))
for i in [1,3,4,6,7,8]:
    print(f"----[{i}]"); print("".join(d["cells"][i]["source"]))
E
grep -n "^def \|^class \|^[A-Z_]* = " cowley.py
```

```
----[1]
import os, zlib, time, resource
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.linear_model import LinearRegression, RidgeCV
import cowley as c

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
PAPER = "cowley-2024"
def seed(claim):
    return zlib.crc32(f"{PAPER}/{claim}".encode())
N_WINDOWS = 4
----[3]
t0 = time.time()
sessions = c.courtship_sessions(c.list_assets())
seeds = np.random.default_rng(seed("fig1f-behaviour-prediction")).integers(0, 2**31 - 1, len(sessions))
samples = c.sample_all(sessions, seeds, N_WINDOWS, workers=8)
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; sed -n 1,44p cowley.py; sed -n 105,215p cowley.py; sed -n 455,535p cowley.py
```

```
"""Loading and measures for Cowley et al. (2024) on dandiset 000951.

Paper: Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024), "Mapping model units
to visual neurons reveals population code for social behaviour", Nature,
doi:10.1038/s41586-024-07451-8. Claims: claims/cowley-2024.yaml.

Data are streamed from DANDI (remfile + h5py) at the pinned version below; nothing is written to
disk. The trained networks come from the paper's code repository, pinned at a commit
(MODEL_REPO, MODEL_COMMIT), and are read over HTTPS into memory.

Where each parameter comes from:
- FRAME_RATE = 30 Hz: Methods, Courtship experiments ("downsampled to 30 Hz"), and the files'
  starting_time rate.
- Courtship frames (courtship_mask): Methods, Courtship experiments, the four criteria and the 20-s
  centred window; the readings of the angle average (shared detail C of the claims file) are
  both implemented. Windows at the session edges are truncated (a standard choice; it touches the
  first and last 10 s of a session only).
- Velocities: the files' own forward, lateral and angular velocity series, per bin, converted to
  per second with the 30 Hz rate their descriptions give.
- Permutation tests: Methods, Statistical analysis (1,000 runs, two-sided, non-paired unless
[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/cowley-2024; python - <<'E'
import json
d=json.load(open("02_networks_on_courtship.ipynb"))
for i in [3,4,7,12]:
    print(f"----[{i}]")
    for o in d["cells"][i].get("outputs",[]):
        print("".join(o.get("text","")) if "text" in o else o.get("data",{}).get("text/plain",""))
print("".join(d["cells"][12]["source"]))
E
```

```
----[3]
entries/cowley-2024/cowley.py:161: RuntimeWarning: invalid value encountered in divide
  u = u / np.linalg.norm(u, axis=1, keepdims=True)

sessions: 459 | with 4 courtship windows in one chunk: 458 | dropped: ['PDB-control-fly54-210929-1257']
target frames: 164880 | per type (min, max): {'min': 4680, 'max': 26640} = 2.6 to 14.8 min
real outputs per bin (fwd mm, lat mm, ang deg, Pfast, Pslow, sine): mean [ 5.530e-02  1.000e-04 -7.000e-04  4.360e-02  9.050e-02  1.295e-01] | sd [0.1229 0.0602 5.9746 0.2042 0.287  0.3357]
visual parameters: size [0.049 0.389 0.997] | position [-1.  0.  1.] | rotation [-180.    -0.7  180. ]
frame memory 2.65 GB, read in 187 s

----[4]
vision embedding, numpy vs Keras: max abs difference 4.0531158447265625e-06 | max abs value 9.980076789855957

KO_model0 LC responses (164880, 23) in 68 s; mean per unit [0.57 1.02 0.59 0.84 0.77 0.59 0.4  0.38 0.46 0.48 0.46 0.82 0.45 0.48
 0.47 0.8  0.38 0.36 0.86 0.74 0.36 0.4  1.08]

forward_vel corr(real, KO_model0 with knockout) = 0.660
lateral_vel corr(real, KO_model0 with knockout) = 0.407
angular_vel corr(real, KO_model0 with knockout) = 0.311
prob_pfast corr(real, KO_model0 with knockout) = 0.200
[... 48 more lines not kept]
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebSearch,WebFetch",
 "max_results": 2
}
```

Result: no output.

**Agent calls WebSearch**

```json
{
 "query": "FlyWire connectome materialization 630 connections download zenodo"
}
```

**Agent calls WebSearch**

```json
{
 "query": "Calhoun Pillow Murthy 2019 internal states courtship song data availability CSTul blind males dataset"
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/cowley-2024; python - <<'E'
import json
d=json.load(open("01_behaviour_and_data.ipynb"))
print("".join(d["cells"][0]["source"])[:4000])
for i in [3,10,11,15,30]:
    print(f"----[{i}]"); print("".join(d["cells"][i]["source"]))
e=json.load(open("../../executed/cowley-2024/01_behaviour_and_data.ipynb"))
for i in [11,15,30]:
    print(f"----out[{i}]")
    for o in e["cells"][i].get("outputs",[]):
        print("".join(o.get("text","")) if "text" in o else o.get("data",{}).get("text/plain",""))
E
```

```
# Cowley et al. (2024): courtship behaviour and the dataset's contents (dandiset 000951)

Paper: Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024), "Mapping model units to visual neurons reveals population code for social behaviour", Nature, doi:10.1038/s41586-024-07451-8.
Claims: `claims/cowley-2024.yaml`, written from the version of record (Europe PMC open access text, PMC11136655) and the Supplementary Tables PDF.

Dataset: DANDI:000951, version 0.240418.2218 (doi:10.48324/dandi.000951/0.240418.2218). The paper cites the dandiset without a version, and this is the only published version; the draft has the same 1,413 assets and was last modified before this version was published, so the published version is pinned.

This notebook checks the dataset against its description and tests the behavioural claims. The network claims are in `02_networks_on_courtship.ipynb` and `03_networks_on_simple_stimuli.ipynb`.

| claim | here | status |
|---|---|---|
| methods-courtship-sessions | yes | tested |
| methods-courtship-frames | yes | tested |
| fig1e-distance-changes | yes | tested |
| extfig1c-distance-values | yes | tested |
| extfig1c-blind-larger | no | blocked: the CSTul blind and control sessions are not in the dandiset, and the claims file gives no archive |
| fig1e-sine-proportion | yes | tested |
| extfig1f-lc10a-lc9-less-song | yes | tested |
| extfig1b-female-in-front | yes | tested |
| extfig1g-control-years | yes | tested |
[... 102 more lines not kept]
```

**Agent**

Now let me look inside one imaging file's stimulus series and metadata in the dev environment.

**Agent calls Bash**

```bash
cd entries/cowley-2024; date -u; timeout 600 ../../executed/cowley-2024/.venv/bin/python - <<'E'
import cowley as c, h5py, numpy as np
a=c.list_assets(); img=a[a.path.str.endswith("image+ophys.nwb")].sort_values("path")
aid=img.asset_id.iloc[0]
with c.open_h5(aid) as f:
    def show(name,obj):
        if isinstance(obj,h5py.Dataset):
            v = obj[()] if obj.size<5 and obj.dtype.kind in "SOUifb" else None
            print(name, obj.shape, obj.dtype, v if v is not None else "")
    for g in ["general","stimulus/presentation"]:
        f[g].visititems(show) if g=="general" else None
    sp=f["stimulus/presentation"]
    for k in list(sp.keys())[:40]:
        g=sp[k]
        print("SER",k, dict(g.attrs).get("neurodata_type"), {kk:g[kk].shape for kk in g.keys()}, {kk:v for kk,v in g.attrs.items() if kk not in("object_id",)})
        if "timestamps" in g: t=g["timestamps"][:]; print("   ts", t[:3], t[-3:], len(t))
        if "starting_time" in g: print("   st", g["starting_time"][()], dict(g["starting_time"].attrs))
    print(f["processing/ophys/DfOverF/RoiResponseSeries"].keys())
    r=f["processing/ophys/DfOverF/RoiResponseSeries"]
    for kk in r.keys(): print(kk, r[kk].shape)
    if "timestamps" in r: t=r["timestamps"][:]; print(t[:5], np.diff(t)[np.diff(t)>0.1][:10], t[-1])
    print("acq", list(f["acquisition"].keys()))
E
```

```
Sat Dec 12 04:03:57 UTC 2026
experiment_description () object b'Courtship experiment with knockout training'
experimenter (7,) object 
institution () object b'Princeton'
keywords (4,) object [b'optical physiology' b'fly' b'behavior' b'deep learning']
lab () object b'Murthy'
optophysiology/ImagingPlane/Green/description () object b'A 562 nm dichroic split the emission light into red and green channels, which were then passed through a red 545-604 nm and green 485- 555 nm bandpass filter respectively The green channel was the one used for recording.'
optophysiology/ImagingPlane/Green/emission_lambda () float64 500.0
optophysiology/ImagingPlane/OpticalChannel/description () object b'An optical channel of the microscope.'
optophysiology/ImagingPlane/OpticalChannel/emission_lambda () float64 nan
optophysiology/ImagingPlane/description () object b'Imaging plane on the central brain to record the response of LC neuron types.'
optophysiology/ImagingPlane/excitation_lambda () float64 nan
optophysiology/ImagingPlane/indicator () object b'GCaMP6f'
optophysiology/ImagingPlane/location () object b'Central Brain, Optical Glomeruli'
related_publications (1,) object [b'https://doi.org/10.1101/2022.07.18.500505']
subject/age () object b'P4D/P7D'
subject/description () object b'For all experiments, we used 4-7 day old virgin flies harvested from density-controlled bottles seeded with 8 males and 8 females. Fly bottles were kept at 25\xc2\xb0C and 60% relative humidity. Virgined flies were housed individually and kept in behavioral incubators under a 12-12 hr light-dark cycling; individual males were paired with a PIBL (pheromone insensitive and blind) female to encourage longer courtship sessions\xe2\x80\x94see Supplemental Table 1 for more info on genotype. UAS-TNT-C was obtained from the Bloomington stock center. All LC split GAL4 lines and the spGAL4 control line were generously provided by M. Reiser, A. Nern, and G. Rubin\xe2\x80\x94see Supplemental Table 2 for more information. 
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; python - <<'E'
import json
d=json.load(open("03_networks_on_simple_stimuli.ipynb"))
for i in [0,23,24,25,26,27,28,29]:
    print(f"----[{i}]"); print("".join(d["cells"][i]["source"]))
e=json.load(open("../../executed/cowley-2024/03_networks_on_simple_stimuli.ipynb"))
for i in [23,24,25,27]:
    print(f"----out[{i}]")
    for o in e["cells"][i].get("outputs",[]):
        print("".join(o.get("text","")) if "text" in o else o.get("data",{}).get("text/plain",""))
E
sed -n 535,582p cowley.py
```

```
----[0]
# Cowley et al. (2024): the trained networks on the paper's simple stimulus sequences

Paper: doi:10.1038/s41586-024-07451-8. Claims: `claims/cowley-2024.yaml`. These claims rest on the paper's code repository, github.com/murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6: the saved KO, DO and noKO networks (`saved_models/`) and the three simple sequences (`stimuli/simple_seqs/`: vary size, vary position, vary rotation). The claims file marks them `data: elsewhere`; they use no data from dandiset 000951 (DANDI:000951 version 0.240418.2218 is the dataset of this entry, used in notebooks 01 and 02).

| claim | status |
|---|---|
| fig3g-size-encoders | tested |
| fig3g-distributed-code | tested |
| fig4d-size-forward-sufficient-necessary | tested |
| fig4e-pslow-all-but-two | tested |
| fig4f-simple-stimuli-contributors | tested |
| extfig6d-neural-consistency | tested |
| extfig5c-behaviour-consistency | tested |
| fig3e-variance-decomposition | tested |
| fig3d-tuning-examples | tested |
----[23]
PATCHES = c.fetch_patches()
c._init_patches(PATCHES)
sessions = c.courtship_sessions(c.list_assets())
[... 191 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; python - <<'E'
import re
s=open("cowley.py").read()
old_start=s.index("def courtship_mask(")
old_end=s.index("def session_measures(")
new='''def courtship_criteria(t, window_s=20.0):
    """The four courtship criteria of the Methods (Courtship experiments), each over the 20-s
    centred window, as boolean arrays; the angle criterion under both readings of shared detail C
    (angle_a averages |angle|, angle_b averages the signed angle and takes its absolute value)."""
    win = int(round(window_s * FRAME_RATE))
    dist = np.linalg.norm(t["male_body"] - t["female_body"], axis=1)
    song = (t["sine"] | t["pfast"] | t["pslow"]).astype(float)
    ang = female_angle(t)
    vel = np.vstack([[np.nan, np.nan], np.diff(t["male_body"], axis=0)]) * FRAME_RATE
    u = t["female_body"] - t["male_body"]
    u = u / np.linalg.norm(u, axis=1, keepdims=True)
    toward = np.nansum(vel * u, axis=1)
    return dict(dist=_centred_mean(dist, win) < 5.0,
                song=_centred_mean(song, win) > 0.1,
                angle_a=_centred_mean(np.abs(ang), win) <= 45.0,
                angle_b=np.abs(_centred_mean(ang, win)) <= 45.0,
                toward=_centred_mean(toward, win) >= 4.5)


def courtship_mask(t, reading="a", window_s=20.0):
    """Courtship frames (Methods, Courtship experiments): any of the four criteria holds.
    reading a averages |angle|; reading b averages the signed angle and takes its absolute value
    (shared detail C)."""
    k = courtship_criteria(t, window_s)
    return k["dist"] | k["song"] | k["angle_" + reading] | k["toward"]


'''
s=s[:old_start]+new+s[old_end:]
s=s.replace('''    ca = courtship_mask(t, "a")
    cb = courtship_mask(t, "b")
''','''    k = courtship_criteria(t)
    ca = k["dist"] | k["song"] | k["angle_a"] | k["toward"]
    cb = k["dist"] | k["song"] | k["angle_b"] | k["toward"]
''')
s=s.replace('''        n_court_a=int(ca.sum()), n_court_b=int(cb.sum()),
''','''        n_court_a=int(ca.sum()), n_court_b=int(cb.sum()),
        **{f"n_crit_{name}": int(v.sum()) for name, v in k.items()},
        n_only_angle_a=int((k["angle_a"] & ~(k["dist"] | k["song"] | k["toward"])).sum()),
        n_only_angle_b=int((k["angle_b"] & ~(k["dist"] | k["song"] | k["toward"])).sum()),
''')
# sample_session
s=s.replace('''def sample_session(row, rng_seed, n_windows=4):
    """Test windows of one session: n_windows 3-s windows whose 90 target frames are all
    courtship frames (reading a), drawn at random within one randomly chosen image chunk that
    holds enough of them. Returns the cropped frames (n_windows, 99, 64, 228), the real outputs
    per bin and the visual parameters at the target frames."""
    rng = np.random.default_rng(rng_seed)
    t = load_tracks(row.asset_id)
    court = courtship_mask(t, "a")''','''def sample_session(row, rng_seed, n_windows=4, reading="a", avoid_chunk=None):
    """Test windows of one session: n_windows 3-s windows whose 90 target frames are all
    courtship frames (reading a or b of shared detail C), drawn at random within one randomly
    chosen image chunk that holds enough of them, other than avoid_chunk. Returns the cropped
    frames (n_windows, 99, 64, 228), the real outputs per bin and the visual parameters at the
    target frames, and the chunk used."""
    rng = np.random.default_rng(rng_seed)
    t = load_tracks(row.asset_id)
    court = courtship_mask(t, reading)''')
s=s.replace('''        if len(starts) >= n_windows:
            good[k] = starts''','''        if len(starts) >= n_windows and k != avoid_chunk:
            good[k] = starts''')
s=s.replace('''    return dict(frames=frames, real=real, params=visual_params(t)[tg], targets=tg,
                n_blocks_ok=len(good))''','''    return dict(frames=frames, real=real, params=visual_params(t)[tg], targets=tg,
                n_blocks_ok=len(good), chunk=int(k))''')
s=s.replace('''def _sample_one(args):
    row, rng_seed, n_windows = args
    return sample_session(row, rng_seed, n_windows)


def sample_all(sessions, seeds, n_windows, workers=8):
    """sample_session for every session, in worker processes."""
    args = [(sessions.iloc[i], int(seeds[i]), n_windows) for i in range(len(sessions))]''','''def _sample_one(args):
    row, rng_seed, n_windows, reading, avoid = args
    return sample_session(row, rng_seed, n_windows, reading, avoid)


def sample_all(sessions, seeds, n_windows, workers=8, reading="a", avoid_chunks=None):
    """sample_session for every session, in worker processes; avoid_chunks gives, per session,
    a chunk not to draw from (None for none)."""
    avoid = avoid_chunks if avoid_chunks is not None else [None] * len(sessions)
    args = [(sessions.iloc[i], int(seeds[i]), n_windows, reading, avoid[i]) for i in range(len(sessions))]''')
open("cowley.py","w").write(s)
E
grep -n "avoid\|courtship_criteria\|n_crit" cowley.py
```

```
152:def courtship_criteria(t, window_s=20.0):
175:    k = courtship_criteria(t, window_s)
186:    k = courtship_criteria(t)
208:        **{f"n_crit_{name}": int(v.sum()) for name, v in k.items()},
488:def sample_session(row, rng_seed, n_windows=4, reading="a", avoid_chunk=None):
491:    chosen image chunk that holds enough of them, other than avoid_chunk. Returns the cropped
502:        if len(starts) >= n_windows and k != avoid_chunk:
533:    row, rng_seed, n_windows, reading, avoid = args
534:    return sample_session(row, rng_seed, n_windows, reading, avoid)
537:def sample_all(sessions, seeds, n_windows, workers=8, reading="a", avoid_chunks=None):
538:    """sample_session for every session, in worker processes; avoid_chunks gives, per session,
540:    avoid = avoid_chunks if avoid_chunks is not None else [None] * len(sessions)
541:    args = [(sessions.iloc[i], int(seeds[i]), n_windows, reading, avoid[i]) for i in range(len(sessions))]
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; cat > $TMPDIR/img_cell.py <<'E'
img = assets[assets.kind == "imaging NWB"].sort_values("path")
print(len(img), "imaging files;", img.path.str.extract(r"^sub-(\d+)/")[0].nunique(), "subject ids (dates)")

def imaging_meta(a):
    with c.open_h5(a.asset_id) as f:
        g = f["general"]
        txt = lambda k: g[k][()].decode() if k in g else None
        sp = f["stimulus/presentation"]
        starts = {float(sp[k]["starting_time"][()]) for k in sp if "starting_time" in sp[k]}
        has_ts = sum("timestamps" in sp[k] for k in sp)
        ts = f["processing/ophys/DfOverF/RoiResponseSeries/timestamps"][:]
        gaps = np.diff(ts) > 0.1
        mask = f["processing/ophys/ImageSegmentation/PlaneSegmentation/image_mask"][0]
        return dict(path=a.path.split("/")[1][:44], subject=txt("subject/subject_id"),
                    genotype=txt("subject/genotype"), experiment=txt("experiment_description"),
                    plane_location=txt("optophysiology/ImagingPlane/location"),
                    plane_description=(txt("optophysiology/ImagingPlane/description") or "")[:60],
                    subject_description_chars=len(txt("subject/description") or ""),
                    has_intervals="intervals" in f, n_stimuli=len(sp), stim_starting_times=sorted(starts),
                    stim_with_timestamps=has_ts, dff_samples=len(ts), dff_rate_hz=round(1 / np.median(np.diff(ts)), 2),
                    dff_segments=int(gaps.sum()) + 1, roi_mask_pixels=int((mask > 0).sum()), mask_size=mask.size)

IM = pd.DataFrame([imaging_meta(a) for _, a in img.iterrows()])
with c.open_h5(img.asset_id.iloc[0]) as f:
    sp = f["stimulus/presentation"]
    print("stimulus series of the first file (name, frames, starting_time, rate Hz):")
    for k in sp:
        print("  ", k, sp[k]["data"].shape[0], float(sp[k]["starting_time"][()]), float(sp[k]["starting_time"].attrs["rate"]))
for col in ["genotype", "experiment", "plane_location", "plane_description", "subject_description_chars",
            "has_intervals", "n_stimuli", "stim_with_timestamps", "dff_rate_hz", "roi_mask_pixels", "mask_size"]:
    print(f"{col}:", IM[col].astype(str).value_counts().to_dict())
print("stimulus starting times over all files:", sorted({x for s in IM.stim_starting_times for x in s}))
print(IM[["path", "subject", "dff_samples", "dff_segments"]].to_string())
E
date -u; time timeout 900 ../../executed/cowley-2024/.venv/bin/python - <<'E'
import numpy as np, pandas as pd, cowley as c
assets=c.list_assets()
def kind(p):
    if p.endswith("_behavior+image.nwb"): return "courtship NWB"
    if p.endswith(".mp4"): return "courtship video (mp4)"
    if p.endswith("image+ophys.nwb"): return "imaging NWB"
    return "other NWB"
assets["kind"] = assets.path.map(kind)
exec(open(__import__("os").environ["TMPDIR"]+"/img_cell.py").read())
E
```

```
Sat Dec 12 04:05:06 UTC 2026
36 imaging files; 27 subject ids (dates)
stimulus series of the first file (name, frames, starting_time, rate Hz):
   nivexp_backnforth 300 0.0 30.0
   nivexp_looming 300 0.0 30.0
   nivexp_niv_angular_velocity_speed0 70 0.0 30.0
   nivexp_niv_angular_velocity_speed1 80 0.0 30.0
   nivexp_niv_angular_velocity_speed2 100 0.0 30.0
   nivexp_niv_angular_velocity_speed3 140 0.0 30.0
   nivexp_niv_looming_speed0 70 0.0 30.0
   nivexp_niv_looming_speed1 80 0.0 30.0
   nivexp_niv_looming_speed2 90 0.0 30.0
   nivexp_niv_looming_speed3 100 0.0 30.0
   nivexp_niv_sweeping_spot_radius0_speed0 120 0.0 30.0
   nivexp_niv_sweeping_spot_radius0_speed1 120 0.0 30.0
   nivexp_niv_sweeping_spot_radius0_speed2 120 0.0 30.0
   nivexp_niv_sweeping_spot_radius0_speed3 120 0.0 30.0
   nivexp_niv_sweeping_spot_radius0_speed4 120 0.0 30.0
   nivexp_niv_sweeping_spot_radius0_speed5 120 0.0 30.0
   nivexp_niv_sweeping_spot_radius0_speed6 120 0.0 30.0
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; cat > $TMPDIR/fig1f_extra.py <<'E'
# angular wrap frames (finding-angular-jumps) in the test windows, and R2 without them
wrap = np.abs(real[:, 2]) > 90.0
print("test frames with |angular velocity| > 90 deg/bin:", int(wrap.sum()), "of", len(wrap),
      "(%.2e); their share of the angular sum of squares: %.3f" % (wrap.mean(), (real[wrap, 2] ** 2).sum() / ((real[:, 2] - real[:, 2].mean()) ** 2).sum()))
print("angular R2 without them: pooled %.3f, control only %.3f" % (
    c.r2(real[~wrap, 2], Y0[~wrap, 2]), c.r2(real[~wrap & (geno == c.CONTROL), 2], Y0[~wrap & (geno == c.CONTROL), 2])))

# independent draws: new windows from a different image chunk of each session (courtship reading a),
# and windows of courtship frames under reading b of shared detail C
def redraw(reading, s_add, avoid):
    sd = np.random.default_rng(seed("fig1f-behaviour-prediction") + s_add).integers(0, 2**31 - 1, len(sessions))
    smp = c.sample_all(sessions, sd, N_WINDOWS, workers=8, reading=reading, avoid_chunks=avoid)
    ok = [i for i, s in enumerate(smp) if s is not None]
    g = np.concatenate([[sessions.genotype[i]] * (N_WINDOWS * c.WIN) for i in ok])
    rl = np.concatenate([smp[i]["real"] for i in ok])
    lc = np.concatenate([c.window_lc(vis0, smp[i]["frames"], net0) for i in ok])
    for t, k in type_index.items():
        lc[g == t, k] = 0.0
    Y = net0.decision(lc)
    w = np.abs(rl[:, 2]) > 90.0
    per = [[c.r2(rl[g == t, k], Y[g == t, k]) for k in range(3)] for t in c.LC_TYPES + [c.CONTROL]]
    out = pd.DataFrame({"pooled": [c.r2(rl[:, k], Y[:, k]) for k in range(3)],
                        "mean of per-type": np.mean(per, axis=0), "control only": per[-1]},
                       index=["forward", "lateral", "angular"]).T
    print(f"sessions drawn {len(ok)}, target frames {len(rl)}, chunks shared with the main draw:",
          sum(avoid is not None and smp[i]["chunk"] == main_chunk[i] for i in ok) if avoid is not None else "-",
          f"| angular R2 without wrap frames {c.r2(rl[~w, 2], Y[~w, 2]):.3f}")
    print(out.round(3))
    return out

main_chunk = {i: int(samples[i]["targets"][0] // c.CHUNK) for i in kept}
t0 = time.time()
print("\nnew windows from another chunk, courtship reading a (seed + 1):")
R2_other = redraw("a", 1, [main_chunk.get(i) for i in range(len(sessions))])
print("\nnew windows, courtship reading b (seed + 2):")
R2_b = redraw("b", 2, None)
print("redraws in %.0f s; peak memory %.1f GB" % (time.time() - t0, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6))
E
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; cat > $TMPDIR/test02.py <<'E'
import os, zlib, time, resource
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np, pandas as pd
import cowley as c
PAPER="cowley-2024"
def seed(claim): return zlib.crc32(f"{PAPER}/{claim}".encode())
N_WINDOWS=4
sessions = c.courtship_sessions(c.list_assets())
sessions = sessions.groupby("genotype").head(1).head(8).reset_index(drop=True)
sessions = pd.concat([sessions, c.courtship_sessions(c.list_assets()).query("genotype == @c.CONTROL").head(2)]).reset_index(drop=True)
t0=time.time()
seeds = np.random.default_rng(seed("fig1f-behaviour-prediction")).integers(0, 2**31 - 1, len(sessions))
samples = c.sample_all(sessions, seeds, N_WINDOWS, workers=8)
kept = [i for i, s in enumerate(samples) if s is not None]
geno = np.concatenate([[sessions.genotype[i]] * (N_WINDOWS * c.WIN) for i in kept])
real = np.concatenate([samples[i]["real"] for i in kept])
net0 = c.Net("KO", 0); vis0 = c.keras_net(net0)
LC0 = np.concatenate([c.window_lc(vis0, samples[i]["frames"], net0) for i in kept])
type_index = {t: k for k, t in enumerate(c.LC_TYPES)}
lc = LC0.copy()
for t, k in type_index.items(): lc[geno == t, k] = 0.0
Y0 = net0.decision(lc)
print("main", time.time()-t0)
exec(open(os.environ["TMPDIR"]+"/fig1f_extra.py").read())
E
date -u; time timeout 1200 ../../executed/cowley-2024/.venv/bin/python $TMPDIR/test02.py 2>&1 | grep -v Warning
```

```
Sat Dec 12 04:09:25 UTC 2026
Traceback (most recent call last):
  File "/tmp/claude-1001/test02.py", line 4, in <module>
    import cowley as c
ModuleNotFoundError: No module named 'cowley'

real	0m0.368s
user	0m0.643s
sys	0m0.051s
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; time PYTHONPATH=. timeout 1200 ../../executed/cowley-2024/.venv/bin/python $TMPDIR/test02.py 2>&1 | grep -v "Warning\|u = u /"
```

```
main 22.334832191467285
test frames with |angular velocity| > 90 deg/bin: 2 of 3600 (5.56e-04); their share of the angular sum of squares: 0.474
angular R2 without them: pooled 0.189, control only 0.220

new windows from another chunk, courtship reading a (seed + 1):
  return 1 - np.sum((y - yhat) ** 2) / np.sum((y - y.mean()) ** 2)
  ret = ret.dtype.type(ret / rcount)
  return 1 - np.sum((y - yhat) ** 2) / np.sum((y - y.mean()) ** 2)
sessions drawn 10, target frames 3600, chunks shared with the main draw: 0 | angular R2 without wrap frames 0.141
                  forward  lateral  angular
pooled              0.347    0.210    0.108
mean of per-type      NaN      NaN      NaN
control only        0.533    0.157    0.118

new windows, courtship reading b (seed + 2):
  return 1 - np.sum((y - yhat) ** 2) / np.sum((y - y.mean()) ** 2)
  ret = ret.dtype.type(ret / rcount)
  return 1 - np.sum((y - yhat) ** 2) / np.sum((y - y.mean()) ** 2)
sessions drawn 10, target frames 3600, chunks shared with the main draw: - | angular R2 without wrap frames 0.131
                  forward  lateral  angular
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; cat > $TMPDIR/fig3e_var.py <<'E'
# size scale variant: the bank's sizes read on the Methods' scale (1 = 180 degrees), which is
# width = 2 x size on the code's axis (1 = 90 degrees; claims file, opening comment). To keep the
# notebook within its time the variant uses every other value of each parameter (25 x 25 x 25);
# the same coarse grid of the main bank is shown beside it.
sub = (slice(None, None, 2),) * 3
g_s, g_p, g_r = sizes[::2], positions[::2], rotations[::2]
grid2 = [(2 * float(s), float(p), int(np.round(r))) for s in g_s for p in g_p for r in g_r]
t0 = time.time()
emb2 = np.concatenate([c.embed_frames_fast(VIS0, batch) for batch in c.draw_many(grid2, PATCHES, workers=4)])
LCB2 = net0.lc_from_embed(np.repeat(emb2[:, None, :], 10, axis=1)).reshape(25, 25, 25, 23)
print("variant bank:", LCB2.shape, "in %.0f s" % (time.time() - t0))
BANKS = {"width = size, coarse grid": LCB[sub], "width = 2 size, coarse grid": LCB2}
for name, B in BANKS.items():
    Dv = pd.DataFrame([decompose(B[..., k]) for k in range(23)], index=c.LC_TYPES)
    lv = Dv[Dv.total > 0]
    print(f"\n{name}: units with nonzero variance {len(lv)}; mean interaction share {100 * lv.interaction.mean():.1f}%;",
          "mean shares size %.3f, position %.3f, rotation %.3f" % (lv["size"].mean(), lv.position.mean(), lv.rotation.mean()))
    for thr in (0.1, 0.2):
        npos, nsize = int((lv.position >= thr).sum()), int((lv["size"] >= thr).sum())
        parts = {"interaction within tolerance": abs(100 * lv.interaction.mean() - 25) <= 2.5,
                 "more than 11 encode position": npos > 11, "8 to 15 encode size": 8 <= nsize <= 15,
                 "mean rotation share below position and size": lv.rotation.mean() < min(lv.position.mean(), lv["size"].mean())}
        print(f"  share >= {thr}: position {npos}, size {nsize};", {k: bool(v) for k, v in parts.items()})
E
cat > $TMPDIR/fig3d_var.py <<'E'
def example_checks(B, Dv, s_, p_, r_):
    u = lambda name: B[..., c.LC_TYPES.index(name)]
    mp = u("LC31").mean((0, 2)); pk = p_[np.argmax(mp)]
    lc31 = abs(pk) < 0.25 and Dv.loc["LC31", "position"] > max(Dv.loc["LC31", ["size", "rotation", "interaction"]])
    rho = spearmanr(s_, u("LPLC2").mean((1, 2)))[0]
    lplc2 = rho > 0.8 and Dv.loc["LPLC2", "size"] > max(Dv.loc["LPLC2", ["position", "rotation"]])
    R = u("LC10a"); fr_ = np.abs(p_) < 0.25; n5 = len(s_) // 5
    tun = lambda X: X[:, fr_].mean() - X.mean()
    tt, tb = tun(R[-n5:]), tun(R[:n5])
    ta, tw = tun(R[:, :, np.abs(r_) < 45]), tun(R[:, :, np.abs(r_) > 135])
    lc10a = tt > tb and ta > tw
    print(f"  LC31 position peak {pk:.3f}, shares", Dv.loc["LC31", ["size", "position", "rotation", "interaction"]].round(3).to_dict(), "->", lc31)
    print(f"  LPLC2 size rho {rho:.3f}, shares", Dv.loc["LPLC2", ["size", "position", "rotation", "interaction"]].round(3).to_dict(), "->", lplc2)
    print(f"  LC10a front tuning top fifth {tt:.3f} vs bottom {tb:.3f}; facing away {ta:.3f} vs toward {tw:.3f} -> {lc10a}")
    print("  parts holding:", int(lc31) + int(lplc2) + int(lc10a), "of 3")

for name, B in BANKS.items():
    print(name)
    Dv = pd.DataFrame([decompose(B[..., k]) for k in range(23)], index=c.LC_TYPES)
    example_checks(B, Dv, g_s, g_p, g_r)
E
cat > $TMPDIR/test03.py <<'E'
import os, time, numpy as np, pandas as pd
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import cowley as c
from scipy.stats import spearmanr
PATCHES = c.fetch_patches(); c._init_patches(PATCHES)
net0 = c.Net("KO", 0); VIS0 = c.keras_net(net0)
sizes = np.linspace(0.3, 1.1, 50)[::5]; positions = np.linspace(-1, 1, 50)[::5]; rotations = np.linspace(-180, 180, 50)[::5]
grid = [(float(s), float(p), int(np.round(r))) for s in sizes for p in positions for r in rotations]
t0=time.time()
emb = np.concatenate([c.embed_frames_fast(VIS0, b) for b in c.draw_many(grid, PATCHES, workers=4)])
n=len(sizes)
LCB = net0.lc_from_embed(np.repeat(emb[:, None, :], 10, axis=1)).reshape(n,n,n, 23)
print("1000 images", time.time()-t0)
def decompose(R):
    tot = R.var()
    if tot == 0:
        return dict(total=0.0, size=np.nan, position=np.nan, rotation=np.nan, interaction=np.nan)
    ms = R.mean((1, 2)).var() / tot; mp = R.mean((0, 2)).var() / tot; mr = R.mean((0, 1)).var() / tot
    return dict(total=tot, size=ms, position=mp, rotation=mr, interaction=1 - ms - mp - mr)
src=open(os.environ["TMPDIR"]+"/fig3e_var.py").read().replace("(25, 25, 25, 23)","(5,5,5,23)")
exec(src)
exec(open(os.environ["TMPDIR"]+"/fig3d_var.py").read())
E
time PYTHONPATH=. timeout 1200 ../../executed/cowley-2024/.venv/bin/python $TMPDIR/test03.py 2>&1 | grep -v Warning
```

```
1000 images 18.924776554107666
variant bank: (5, 5, 5, 23) in 7 s

width = size, coarse grid: units with nonzero variance 23; mean interaction share 35.0%; mean shares size 0.156, position 0.462, rotation 0.033
  share >= 0.1: position 22, size 13; {'interaction within tolerance': False, 'more than 11 encode position': True, '8 to 15 encode size': True, 'mean rotation share below position and size': True}
  share >= 0.2: position 19, size 7; {'interaction within tolerance': False, 'more than 11 encode position': True, '8 to 15 encode size': False, 'mean rotation share below position and size': True}

width = 2 size, coarse grid: units with nonzero variance 23; mean interaction share 39.9%; mean shares size 0.235, position 0.312, rotation 0.054
  share >= 0.1: position 21, size 17; {'interaction within tolerance': False, 'more than 11 encode position': True, '8 to 15 encode size': False, 'mean rotation share below position and size': True}
  share >= 0.2: position 17, size 14; {'interaction within tolerance': False, 'more than 11 encode position': True, '8 to 15 encode size': True, 'mean rotation share below position and size': True}
width = size, coarse grid
  LC31 position peak 0.224, shares {'size': 0.03200000151991844, 'position': 0.03200000151991844, 'rotation': 0.03200000151991844, 'interaction': 0.902999997138977} -> False
  LPLC2 size rho -1.000, shares {'size': 0.16899999976158142, 'position': 0.640999972820282, 'rotation': 0.04100000113248825, 'interaction': 0.14900000393390656} -> False
  LC10a front tuning top fifth 0.065 vs bottom 0.471; facing away 0.336 vs toward 0.202 -> False
  parts holding: 0 of 3
width = 2 size, coarse grid
  LC31 position peak 0.224, shares {'size': 0.024000000208616257, 'position': 0.06499999761581421, 'rotation': 0.06499999761581421, 'interaction': 0.8460000157356262} -> False
  LPLC2 size rho -1.000, shares {'size': 0.4410000145435333, 'position': 0.3149999976158142, 'rotation': 0.006000000052154064, 'interaction': 0.238000005
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; python - <<'E'
import json, os
T=os.environ["TMPDIR"]
def code(src, tags): return {"cell_type":"code","execution_count":None,"metadata":{"tags":tags},"outputs":[],"source":src}
def md(src): return {"cell_type":"markdown","metadata":{},"source":src}
# NB01
p="01_behaviour_and_data.ipynb"; d=json.load(open(p)); C=d["cells"]
assert "finding-imaging-unlabelled" in C[11]["metadata"]["tags"]
C[11]["source"]=open(T+"/img_cell.py").read()
assert "claim:methods-courtship-frames" in C[15]["metadata"]["tags"]
crit='''# share of all frames admitted by each criterion, pooled over the sessions of a type (all sessions, not examples)
crit = ["dist", "song", "angle_a", "angle_b", "toward"]
G = M.groupby("genotype")[["n_frames", "n_court_a", "n_court_b"] + [f"n_crit_{k}" for k in crit] + ["n_only_angle_a", "n_only_angle_b"]].sum()
S = 100 * G.drop(columns="n_frames").div(G.n_frames, axis=0)
S.columns = ["court a", "court b", "dist<5", "song>0.1", "|angle| a<=45", "|angle| b<=45", "toward>=4.5", "angle a only", "angle b only"]
S.loc["mean over LC types"] = S.loc[c.LC_TYPES].mean()
print("percent of all frames, pooled per genotype")
print(S.loc[[c.CONTROL, "LC9", "mean over LC types"] + [t for t in c.LC_TYPES if t != "LC9"]].round(1).to_string())
'''
C.insert(16, code(crit, ["claim:methods-courtship-frames"]))
json.dump(d, open(p,"w"), indent=1, ensure_ascii=False); open(p,"a").write("\n")
# NB02
p="02_networks_on_courtship.ipynb"; d=json.load(open(p)); C=d["cells"]
assert "claim:fig1f-behaviour-prediction" in C[7]["metadata"]["tags"]
C.insert(8, code(open(T+"/fig1f_extra.py").read(), ["claim:fig1f-behaviour-prediction"]))
json.dump(d, open(p,"w"), indent=1, ensure_ascii=False); open(p,"a").write("\n")
# NB03
p="03_networks_on_simple_stimuli.ipynb"; d=json.load(open(p)); C=d["cells"]
assert "claim:fig3e-variance-decomposition" in C[25]["metadata"]["tags"]
assert "claim:fig3d-tuning-examples" in C[27]["metadata"]["tags"]
C.insert(28, code(open(T+"/fig3d_var.py").read(), ["claim:fig3d-tuning-examples"]))
C.insert(26, code(open(T+"/fig3e_var.py").read(), ["claim:fig3e-variance-decomposition"]))
json.dump(d, open(p,"w"), indent=1, ensure_ascii=False); open(p,"a").write("\n")
E
git -C ../.. status --short 2>/dev/null | head; head -c 300 01_behaviour_and_data.ipynb; grep -n "spearmanr" 03_networks_on_simple_stimuli.ipynb | head -3
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "117f92b4",
   "metadata": {},
   "source": [
    "# Cowley et al. (2024): courtship behaviour and the dataset's contents (dandiset 000951)\n",
    "\n",
    "Paper: Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024), \"Mapping624:    "from scipy.stats import spearmanr\n",
632:    "rho = spearmanr(sizes, msz)[0]\n",
658:   "source": "def example_checks(B, Dv, s_, p_, r_):\n    u = lambda name: B[..., c.LC_TYPES.index(name)]\n    mp = u(\"LC31\").mean((0, 2)); pk = p_[np.argmax(mp)]\n    lc31 = abs(pk) < 0.25 and Dv.loc[\"LC31\", \"position\"] > max(Dv.loc[\"LC31\", [\"size\", \"rotation\", \"interaction\"]])\n    rho = spearmanr(s_, u(\"LPLC2\").mean((1, 2)))[0]\n    lplc2 = rho > 0.8 and Dv.loc[\"LPLC2\", \"size\"] > max(Dv.loc[\"LPLC2\", [\"position\", \"rotation\"]])\n    R = u(\"LC10a\"); fr_ = np.abs(p_) < 0.25; n5 = len(s_) // 5\n    tun = lambda X: X[:, fr_].mean() - X.mean()\n    tt, tb = tun(R[-n5:]), tun(R[:n5])\n    ta, tw = tun(R[:, :, np.abs(r_) < 45]), tun(R[:, :, np.abs(r_) > 135])\n    lc10a = tt > tb and ta > tw\n    print(f\"  LC31 position peak {pk:.3f}, shares\", Dv.loc[\"LC31\", [\"size\", \"position\", \"rotation\", \"interaction\"]].round(3).to_dict(), \"->\", lc31)\n    print(f\"  LPLC2 size rho {rho:.3f}, shares\", Dv.loc[\"LPLC2\", [\"size\", \"position\", \"rotation\", \"interaction\"]].round(3).to_dict(), \"->\", lplc2)\n    print(f\"  LC10a front tuning top fifth {tt:.3f} vs bottom {tb:.3f}; facing away {ta:.3f} vs toward {tw:.3f} -> {lc10a}\")\n    print(\"  parts holding:\", int(lc31) + int(lplc2) + int(lc10a), \"of 3\")\n\nfor name, B in BANKS.items():\n    print(name)\n    Dv = pd.DataFrame([decompose(B[..., k]) for k in range(23)], index=c.LC_TYPES)\n    example_checks(B, Dv, g_s, g_p, g_r)\n"
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; python - <<'E'
import json, uuid
for p in ["01_behaviour_and_data.ipynb","02_networks_on_courtship.ipynb","03_networks_on_simple_stimuli.ipynb"]:
    d=json.load(open(p))
    for c in d["cells"]:
        if "id" not in c: c["id"]=uuid.uuid4().hex[:8]
    json.dump(d, open(p,"w"), indent=1, ensure_ascii=False); open(p,"a").write("\n")
print(d["nbformat"], d["nbformat_minor"])
E
PYTHONPATH=. timeout 600 ../../executed/cowley-2024/.venv/bin/python - <<'E' 2>&1 | grep -v Warn
import numpy as np, pandas as pd, cowley as c
s=c.courtship_sessions(c.list_assets())
s=pd.concat([s[s.genotype==g].head(1) for g in [c.CONTROL,"LC9"]+c.LC_TYPES[:3]]).reset_index(drop=True)
M=c.all_session_measures(s, workers=5)
crit = ["dist", "song", "angle_a", "angle_b", "toward"]
G = M.groupby("genotype")[["n_frames", "n_court_a", "n_court_b"] + [f"n_crit_{k}" for k in crit] + ["n_only_angle_a", "n_only_angle_b"]].sum()
S = 100 * G.drop(columns="n_frames").div(G.n_frames, axis=0)
S.columns = ["court a", "court b", "dist<5", "song>0.1", "|angle| a<=45", "|angle| b<=45", "toward>=4.5", "angle a only", "angle b only"]
print(S.round(1))
print(M[["court_a","court_b"]])
E
```

```
4 5
             court a  court b  ...  angle a only  angle b only
genotype                       ...                            
LC4             83.1     94.1  ...           3.1          14.0
LC6             98.0     99.4  ...           0.8           2.1
LC9             98.3     99.1  ...           0.0           0.8
PDB-control     23.8     63.6  ...          17.9          57.7

[4 rows x 9 columns]
    court_a   court_b
0  0.237665  0.636126
1  0.983158  0.991439
2  0.831451  0.940916
3  0.980418  0.993716
4  0.983158  0.991439
```

**Agent calls Bash**

```bash
cd  date -u; grep -n "def stamp\|def _hash\|def hash\|markdown\|clean-run" tools/entry.py | head -20
```

```
Sat Dec 12 04:12:51 UTC 2026
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
37:markdown cell that begins "**Result:" and everything from the "## Summary"
68:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
696:        if cell.cell_type == "markdown" and text.startswith("## Summary"):
698:        if cell.cell_type == "markdown" and text.startswith("**Result:"):
```

**Agent calls Bash**

```bash
cd  sed -n 25,45p tools/entry.py; grep -n "def entry_hash" -A30 tools/entry.py | head -45
```

```
`run` builds a fresh virtual environment from the lock file and executes each
notebook through a Jupyter kernel installed in that environment, in the entry
directory. The executed copies
go to --output-dir (default: executed/<name>/, which git ignores). A notebook
that takes longer than --max-minutes fails, even if it ran without error.
A run that passes leaves a stamp beside the executed copies (.clean-run.json):
a hash of everything the run read (`hash` prints it) and of each executed
copy. `run` asked again with nothing changed since reuses those copies and says
so, without executing anything; --fresh executes all the same.

`handover` builds what a verifier is given in its first round
(docs/protocol.md): the executed notebooks with the conclusions removed (every
markdown cell that begins "**Result:" and everything from the "## Summary"
heading on), the helper modules and the claims files, in
executed/<name>/handover/. Run the entry first.

Requires `uv` on PATH, and `pyyaml`, `jsonschema` and `nbformat` to run this
script itself. The entry's own dependencies come only from its lock file.
"""

[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; mkdir -p $TMPDIR/dev; ls ../../executed/cowley-2024/.venv/share/jupyter/kernels/; for nb in 01_behaviour_and_data 02_networks_on_courtship 03_networks_on_simple_stimuli; do nohup env JUPYTER_PATH=../../executed/cowley-2024/.venv/share/jupyter ../../executed/cowley-2024/.venv/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=7200 --output-dir $TMPDIR/dev $nb.ipynb > $TMPDIR/dev/$nb.log 2>&1 & done; sleep 5; date -u; cat $TMPDIR/dev/*.log
```

```
python3
registry-cowley-2024
Sat Dec 12 04:13:09 UTC 2026
[NbConvertApp] Converting notebook 01_behaviour_and_data.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Converting notebook 02_networks_on_courtship.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Converting notebook 03_networks_on_simple_stimuli.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
```

**Agent calls Bash**

```bash
pkill -f "nbconvert --to notebook --execute" ; sleep 3; pkill -f ipykernel_launcher; sleep 2; ps aux | grep -c "[n]bconvert"
```

```
Exit code 143
```

**Agent calls Bash**

```bash
ps aux | grep -E "[n]bconvert|[i]pykernel" | wc -l
```

```
0
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; python - <<'E'
import json
p="01_behaviour_and_data.ipynb"; d=json.load(open(p)); C=d["cells"]
s="".join(C[0]["source"])
old1="| extfig1c-blind-larger | no | blocked: the CSTul blind and control sessions are not in the dandiset, and the claims file gives no archive |"
new1="| extfig1c-blind-larger | no | blocked: the CSTul blind and control sessions are not in the dandiset, and the claims file gives no archive. Ref. 9 (Calhoun et al. 2019) deposited its courtship data in Princeton DataSpace (ark:/88435/dsp01rv042w888); whether that deposit holds the blind CSTul sessions was not checked in this attempt |"
old2="| methods-imaging-flies and the imaging claims | yes (data check) | blocked: the imaging files name no LC type and hold no stimulus timing |"
new2="| methods-imaging-flies and the imaging claims | yes (data check) | blocked: the imaging files name no LC type, and their 32 stimulus image series are stimulus templates that all start at time 0, with no presentation onsets (cell `finding-imaging-unlabelled`) |"
assert old1 in s and old2 in s
s=s.replace(old1,new1).replace(old2,new2)
C[0]["source"]=s
json.dump(d, open(p,"w"), indent=1, ensure_ascii=False); open(p,"a").write("\n")
p="03_networks_on_simple_stimuli.ipynb"; d=json.load(open(p)); C=d["cells"]
s="".join(C[0]["source"])
old="| fig3d-tuning-examples | tested |"
assert old in s
s=s.replace(old, old+"\n| fig5bc-connectome-sharing | blocked: not attempted (see the section before the summary) |")
C[0]["source"]=s
i=[k for k,c in enumerate(C) if "".join(c["source"]).startswith("## Summary")][0]
C.insert(i, {"cell_type":"markdown","id":"fig5bcblk","metadata":{},"source":
"## fig5bc-connectome-sharing\n\n> In the FlyWire connectome, 60.2% of presynaptic neuron types project to 2 or more of the LC types and 45.7% to 3 or more; 55.6% of postsynaptic types receive input from 2 or more and 32.5% from 3 or more; Li32 projects to 27 of 28 LC types and DNp35 reads out from 7 of 28.\n\nBlocked, not attempted. The claim uses no data from the dandiset: it needs the synapse table of FlyWire public release 630 with cell types for every neuron. The current FlyWire deposit on Zenodo (doi:10.5281/zenodo.10676866) is release 783, and the release 630 tables are distributed through FlyWire Codex and CAVE, which this attempt did not set up; the cell-type annotations of release 630 (github.com/flyconnectome/flywire_annotations, releases 1.0.0 and 1.1.0) were not checked for the LC types the criterion names. No number here bears on the claim."})
json.dump(d, open(p,"w"), indent=1, ensure_ascii=False); open(p,"a").write("\n")
E
date -u
```

```
Sat Dec 12 04:13:27 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; date -u; for nb in 01_behaviour_and_data 02_networks_on_courtship 03_networks_on_simple_stimuli; do env JUPYTER_PATH=../../executed/cowley-2024/.venv/share/jupyter ../../executed/cowley-2024/.venv/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=7200 --output-dir $TMPDIR/dev $nb.ipynb > $TMPDIR/dev/$nb.log 2>&1 & done; wait; date -u; tail -2 $TMPDIR/dev/*.log
```

```
Exit code 1
Sat Dec 12 04:13:31 UTC 2026
Sat Dec 12 05:41:02 UTC 2026
error: unexpected argument '-2' found

  tip: to pass '-2' as a value, use '-- -2'

Usage: tail [OPTION]... [FILE]...

For more information, try '--help'.
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; for f in *.log; do echo "== $f"; tail -n 3 $f; done; ls -la
```

```
== 01_behaviour_and_data.log
[NbConvertApp] Converting notebook 01_behaviour_and_data.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 70784 bytes to /tmp/claude-1001/dev/01_behaviour_and_data.ipynb
== 02_networks_on_courtship.log
[NbConvertApp] Converting notebook 02_networks_on_courtship.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 61343 bytes to /tmp/claude-1001/dev/02_networks_on_courtship.ipynb
== 03_networks_on_simple_stimuli.log
[NbConvertApp] Converting notebook 03_networks_on_simple_stimuli.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 68657 bytes to /tmp/claude-1001/dev/03_networks_on_simple_stimuli.ipynb
total 220
drwxr-xr-x 2 runner runner  4096 Dec 12 05:41 .
drwx-----T 6 runner runner  4096 Dec 12 05:41 ..
-rw-r--r-- 1 runner runner 70784 Dec 12 04:22 01_behaviour_and_data.ipynb
-rw-r--r-- 1 runner runner   445 Dec 12 04:22 01_behaviour_and_data.log
-rw-r--r-- 1 runner runner 61343 Dec 12 05:41 02_networks_on_courtship.ipynb
-rw-r--r-- 1 runner runner   451 Dec 12 05:41 02_networks_on_courtship.log
-rw-r--r-- 1 runner runner 68657 Dec 12 05:22 03_networks_on_simple_stimuli.ipynb
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; python - <<'E'
import json
def show(nb, idxs):
    d=json.load(open(nb))
    for i in idxs:
        c=d["cells"][i]
        print(f"----[{i}] {c['metadata'].get('tags')}")
        for o in c.get("outputs",[]):
            t = "".join(o.get("text","")) if "text" in o else "".join(o.get("data",{}).get("text/plain","")) if "data" in o else o.get("ename","")+str(o.get("evalue",""))
            print("\n".join(l for l in t.splitlines() if "Warning" not in l and "u = u /" not in l))
show("01_behaviour_and_data.ipynb",[10,11,15,16])
show("02_networks_on_courtship.ipynb",[3,7,8])
show("03_networks_on_simple_stimuli.ipynb",[24,25,26,28,29])
E
```

```
----[10] ['finding-angular-jumps']
frames with |angular velocity| > 90 deg/bin: median fraction per session 4.26e-04 | sessions with any: 449 of 459
largest |angular velocity|, deg/s: 5389.9 = 179.7 deg/bin
mean |angular velocity| over sessions, deg/s: 91.3
----[11] ['finding-imaging-unlabelled']
36 imaging files; 27 subject ids (dates)
stimulus series of the first file (name, frames, starting_time, rate Hz):
   nivexp_backnforth 300 0.0 30.0
   nivexp_looming 300 0.0 30.0
   nivexp_niv_angular_velocity_speed0 70 0.0 30.0
   nivexp_niv_angular_velocity_speed1 80 0.0 30.0
   nivexp_niv_angular_velocity_speed2 100 0.0 30.0
   nivexp_niv_angular_velocity_speed3 140 0.0 30.0
   nivexp_niv_looming_speed0 70 0.0 30.0
   nivexp_niv_looming_speed1 80 0.0 30.0
   nivexp_niv_looming_speed2 90 0.0 30.0
   nivexp_niv_looming_speed3 100 0.0 30.0
   nivexp_niv_sweeping_spot_radius0_speed0 120 0.0 30.0
   nivexp_niv_sweeping_spot_radius0_speed1 120 0.0 30.0
   nivexp_niv_sweeping_spot_radius0_speed2 120 0.0 30.0
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; python - <<'E'
import json
for nb in ["01_behaviour_and_data.ipynb","02_networks_on_courtship.ipynb","03_networks_on_simple_stimuli.ipynb","04_knockout_simulations.ipynb"]:
    d=json.load(open(nb))
    for i,c in enumerate(d["cells"]):
        s="".join(c["source"])
        if c["cell_type"]=="markdown" and (s.startswith("**Result") or s.startswith("## Summary")) and any(k in s for k in ["courtship-frames","Under no reading","LC10a change","forward-velocity R2","32.3","None of the three","Summary","Under all 10"]):
            print("=====",nb,i); print(s)
E
cat README.md
```

```
===== 01_behaviour_and_data.ipynb 14
**Result: reproduced.** The dandiset holds 459 courtship sessions, 75 of them control, and all 24 per-genotype counts match the Methods table.

## methods-courtship-frames

> About 70% of all frames in control sessions are courtship frames; LC9-silenced males have the lowest share, 42%, and the average over LC types is about 70%.

Courtship frames are computed from the tracks by the four criteria of the Methods (shared detail C), with the angle averaged as absolute values (reading a) or signed then made absolute (reading b), and the share is pooled over frames (pooling a) or the mean of per-session shares (pooling b). The share of frames meeting each criterion alone is shown to explain the result.
===== 01_behaviour_and_data.ipynb 17
**Result: not reproduced.** Under no reading are the three shares within tolerance; LC9 is the lowest of the 23 LC types under angle reading a but not under reading b (LC10a lowest), and every reading puts the shares above the paper's (table above).

## fig1e-distance-changes

> Silencing LC10a or LC9 increases the session-averaged male-to-female distance (failures to initiate chasing), while silencing LC6 or LC26 decreases it (stronger, more persistent chasing).

Per session, the mean thorax-to-thorax distance over all frames; each LC type against the 75 controls by a two-sided permutation test with 1,000 runs, difference of means (reading T a) and of medians (reading T b), Benjamini-Hochberg at 0.05 over the 23 types. The head-to-head distance is a variant.
===== 01_behaviour_and_data.ipynb 22
**Result: partially reproduced.** The LC10a change (+1.05 mm, thorax distance) is within tolerance and is the largest increase. The LC6 change (-1.82 mm) is outside the tolerance of -2.15 +- 0.215 mm, and LC6 is not the largest decrease: LC26 (-2.08 mm) and LC15 (-1.85 mm) fall further. With head-to-head distance the LC10a change is +1.03 mm and LC6 is -1.83 mm, with LC26 the largest decrease (-2.22 mm).

## 
[... 146 more lines not kept]
```

**Agent**

Writing the conclusion edits now, then starting the official run.

**Agent calls Bash**

```bash
cd entries/cowley-2024; python - <<'E'
import json
def edit(nb, pairs):
    d=json.load(open(nb))
    for old,new in pairs:
        hit=0
        for c in d["cells"]:
            s="".join(c["source"])
            if old in s:
                c["source"]=s.replace(old,new); hit+=1
        assert hit==1,(nb,old[:60],hit)
    json.dump(d, open(nb,"w"), indent=1, ensure_ascii=False); open(nb,"a").write("\n")
edit("01_behaviour_and_data.ipynb",[
("and every reading puts the shares above the paper's (table above).",
 "and every reading puts the shares above the paper's (first table). Pooled over all sessions of a type (second table), the distance criterion alone admits 53.2% of control frames and 36.5% of LC9 frames, the song criterion 61.4% and 28.8%, and the angle criterion 63.7% and 51.7% under reading a or 83.5% and 83.1% under reading b; the speed criterion admits 5 to 14% for any type. The angle criterion is the one that admits frames no other criterion does (5.4% of control and 15.2% of LC9 frames under reading a, 16.8% and 41.8% under reading b), so the open angle average moves LC9 most."),
("**Result: partially reproduced.** The LC10a change (+1.05 mm",
 "**Result: not reproduced.** The criterion has no partial case, and it fails on LC6. The LC10a change (+1.05 mm"),
("| extfig1c-distance-values | partially reproduced |","| extfig1c-distance-values | not reproduced |"),
("the imaging files carry no LC type, no stimulus timing and a whole-frame ROI mask (`finding-imaging-unlabelled`).",
 "the imaging files carry no LC type and no genotype, their 32 stimulus image series are templates that all start at time 0 with no presentation onsets, their dF/F is sampled at 30 Hz where the paper imaged at 50 Hz, and their ROI mask covers the whole frame (`finding-imaging-unlabelled`)."),
])
edit("02_networks_on_courtship.ipynb",[
("The lateral R2 is within tolerance (0.159 pooled, 0.168 per-type mean) and the angular R2 is below it (0.094 pooled).",
 "The lateral R2 is within tolerance (0.159 pooled, 0.168 per-type mean) and the angular R2 is below it (0.094 pooled). The 75 test frames with angular jumps near 180 degrees per bin carry 0.219 of the angular sum of squares; without them the angular R2 is 0.121 pooled, still below 0.135. New windows from another image chunk of each session give forward R2 0.422 pooled (0.432 per-type mean, 0.385 control), and windows of courtship frames under reading b give 0.328 (0.356, 0.265), so no draw reaches 0.45."),
("Differences from the paper's method: test frames are about 6 min per type",
 "Differences from the paper's method: test frames are four windows from one image chunk per session (2.6 min per LC type, 14.8 min for control) in place of 15 min per type, with two further independent draws for fig1f"),
])
edit("03_networks_on_simple_stimuli.ipynb",[
("**Result: partially reproduced.** The mean interaction share is 32.3%, outside 25 +- 2.5%. The other parts hold under both readings of \"encodes\": 22 or 20 units encode position, 14 or 9 encode size, and the mean rotation share (0.036) is below the mean position (0.483) and size (0.158) shares.",
 "**Result: not reproduced.** The criterion has no partial case, and the mean interaction share is 32.3%, outside 25 +- 2.5%. The other parts hold under both readings of \"encodes\": 22 or 20 units encode position, 14 or 9 encode size, and the mean rotation share (0.036) is below the mean position (0.483) and size (0.158) shares. On the coarse grid (every other value), the bank as drawn gives the same (32.3%), and the other size scale (width = 2 size) gives a mean interaction share of 44.5%, further from 25%."),
("though larger facing away than facing toward (0.385 against 0.264).",
 "though larger facing away than facing toward (0.385 against 0.264). Under the other size scale (width = 2 size, coarse grid) none holds either: LPLC2's size marginal still falls with size (Spearman -1.0) and LC10a's front tuning is 0.001 at the largest sizes against 0.310 at the smallest."),
("| fig3e-variance-decomposition | partially reproduced |","| fig3e-variance-decomposition | not reproduced |"),
("| fig3d-tuning-examples | not reproduced |\n\nA failure",
 "| fig3d-tuning-examples | not reproduced |\n| fig5bc-connectome-sharing | blocked (not attempted) |\n\nA failure"),
])
edit("04_knockout_simulations.ipynb",[
("**Result: partially reproduced.** Under all 10 claim seeds,","**Result: not reproduced.** The criterion has no partial case, and it fails under 9 of the 10 seeds. Under all 10 claim seeds,"),
("| extfig2-simulation-recovery | partially reproduced (seed sensitive) |","| extfig2-simulation-recovery | not reproduced (seed sensitive) |"),
])
s=open("README.md").read()
for o,n in [("| LC10a +1.03 mm and LC6 -2.15 mm, the largest changes | Partially reproduced |","| LC10a +1.03 mm and LC6 -2.15 mm, the largest changes | Not reproduced |"),
 ("| Variance decomposition of tuning maps, 25% interaction | Partially reproduced |","| Variance decomposition of tuning maps, 25% interaction | Not reproduced |"),
 ("| Knockout training recovers silenced units in linear-network simulations | Partially reproduced (seed sensitive) |","| Knockout training recovers silenced units in linear-network simulations | Not reproduced (seed sensitive) |"),
 ("| Connectome sharing (FlyWire 630) | Blocked: not attempted in this run |","| Connectome sharing (FlyWire 630) | Blocked: not attempted |"),
 ("no LC type and hold no stimulus timing, so the neural claims are blocked.","no LC type, and their stimulus image series all start at time 0 with no presentation onsets, so\nthe neural claims are blocked."),
 ("claims. About three minutes.","claims. About seven minutes."),
 ("About 30 minutes, most of it running 30 networks.","About 45 minutes, most of it running 30 networks and drawing two further sets of test windows."),
 ("About 25 minutes, most of it\n  drawing the images.","About 30 minutes, most of it\n  drawing the images."),
]:
    assert o in s, o; s=s.replace(o,n)
open("README.md","w").write(s)
y=open("entry.yaml").read()
y=y.replace("runtime_minutes: 3\n","runtime_minutes: 7\n").replace("runtime_minutes: 31\n","runtime_minutes: 45\n").replace("runtime_minutes: 25\n","runtime_minutes: 30\n")
y=y.replace("The imaging files carry no LC type and no stimulus\n  timing, so the neural claims are blocked.","The imaging files carry no LC type and no stimulus\n  onsets, so the neural claims are blocked.")
open("entry.yaml","w").write(y)
E
grep -n "imaging\|runtime" entry.yaml; date -u
```

```
7:  input of 459 male-female pairs (23 silenced LC types and control) and 36 two-photon imaging
10:  checks the files against their description. The imaging files carry no LC type and no stimulus
17:  runtime_minutes: 7
20:  runtime_minutes: 45
23:  runtime_minutes: 30
26:  runtime_minutes: 10
Sat Dec 12 05:41:43 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; grep -n "stimulus timing\|not attempted in this run" *.ipynb README.md entry.yaml cowley.py | cut -c1-200; cd ../..; python tools/entry.py check entries/cowley-2024 2>&1 | tail -5
```

```
0 error(s)
```

**Agent**

Checks pass. Starting the official run (about 100 minutes, in the foreground).

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py all entries/cowley-2024 2>&1 | tail -15; date -u
```

```
Exit code 143
Command timed out after 2h 0m 0s
Sat Dec 12 05:41:55 UTC 2026
```

**Agent calls Bash**

```bash
date -u; ls -la executed/cowley-2024/; ps aux | grep -E "[n]bconvert|[e]ntry.py" | head
```

```
Sat Dec 12 07:41:57 UTC 2026
total 236
drwxr-xr-x 4 runner runner  4096 Dec 12 05:42 .
drwxr-xr-x 3 runner runner  4096 Dec 12 04:01 ..
drwxr-xr-x 3 runner runner  4096 Dec 12 04:03 .claude
drwxr-xr-x 5 runner runner  4096 Dec 12 05:42 .venv
-rw-r--r-- 1 runner runner 71177 Dec 12 05:51 01_behaviour_and_data.ipynb
-rw-r--r-- 1 runner runner 61602 Dec 12 06:55 02_networks_on_courtship.ipynb
-rw-r--r-- 1 runner runner 69067 Dec 12 07:40 03_networks_on_simple_stimuli.ipynb
-rw-r--r-- 1 runner runner 11310 Dec 12 03:40 04_knockout_simulations.ipynb
-rw-r--r-- 1 runner runner   503 Dec 12 03:40 result.json
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json,os
T=os.environ["TMPDIR"]+"/dev/"
for nb in ["01_behaviour_and_data.ipynb","02_networks_on_courtship.ipynb","03_networks_on_simple_stimuli.ipynb"]:
    a=json.load(open("executed/cowley-2024/"+nb)); b=json.load(open(T+nb))
    diffs=0
    for i,(x,y) in enumerate(zip(a["cells"],b["cells"])):
        if x["cell_type"]!="code": continue
        tx=["".join(o.get("text","")) for o in x.get("outputs",[]) if "text" in o]
        ty=["".join(o.get("text","")) for o in y.get("outputs",[]) if "text" in o]
        if tx!=ty and "time" not in "".join(x["source"])[:0]:
            diffs+=1; print(nb,i,"differs:", [l for l in "".join(tx).splitlines() if l not in "".join(ty).splitlines()][:4])
    errs=[o for c in a["cells"] for o in c.get("outputs",[]) if o.get("output_type")=="error"]
    print(nb,"diff cells",diffs,"errors",len(errs))
E
```

```
01_behaviour_and_data.ipynb 25 differs: []
01_behaviour_and_data.ipynb 27 differs: []
01_behaviour_and_data.ipynb diff cells 2 errors 0
02_networks_on_courtship.ipynb 3 differs: ['frame memory 2.65 GB, read in 399 s']
02_networks_on_courtship.ipynb 4 differs: ['KO_model0 LC responses (164880, 23) in 80 s; mean per unit [0.57 1.02 0.59 0.84 0.77 0.59 0.4  0.38 0.46 0.48 0.46 0.82 0.45 0.48', 'peak memory 4.5 GB']
02_networks_on_courtship.ipynb 7 differs: []
02_networks_on_courtship.ipynb 8 differs: ['redraws in 972 s; peak memory 7.1 GB']
02_networks_on_courtship.ipynb 13 differs: ['KO done, 732 s', 'DO done, 1546 s', 'noKO done, 2358 s']
02_networks_on_courtship.ipynb 23 differs: []
02_networks_on_courtship.ipynb diff cells 6 errors 0
03_networks_on_simple_stimuli.ipynb 3 differs: ['30 networks on 3 sequences in 26 s']
03_networks_on_simple_stimuli.ipynb 23 differs: []
03_networks_on_simple_stimuli.ipynb 24 differs: ['tuning bank: (50, 50, 50, 23) (size, position, rotation, unit) in 2246 s']
03_networks_on_simple_stimuli.ipynb 26 differs: ['variant bank: (25, 25, 25, 23) in 315 s']
03_networks_on_simple_stimuli.ipynb diff cells 4 errors 0
```

**Agent calls Bash**

```bash
cd  ls schemas; grep -n "verifications" -A60 schemas/attempt*.json | grep -v '^\s*$' | head -90
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
400:    "verifications": {
401-      "type": "array",
402-      "items": {
403-        "type": "object",
404-        "additionalProperties": false,
405-        "required": [
406-          "date",
407-          "kind",
408-          "by",
409-          "results"
410-        ],
411-        "properties": {
412-          "date": {
413-            "type": "string",
414-            "format": "date"
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 460,500p schemas/attempt.schema.json; grep -rl "verifications:" attempts | head -2 | xargs -I{} sh -c 'grep -n "verifications:" -A14 {}' | head -30
```

```
}
          },
          "reviewed": {
            "description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.",
            "type": "string"
          },
          "findings": {
            "description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).",
            "type": "array",
            "items": {
              "type": "object",
              "additionalProperties": false,
              "required": [
                "finding",
                "agrees"
              ],
              "properties": {
                "finding": {
                  "description": "The finding's number in this record's `findings`, from 1.",
                  "type": "integer",
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python - <<'E'
import yaml
p="attempts/cowley-2024-02.yaml"; R=yaml.safe_load(open(p))
O={o["claim"]:o for o in R["outcomes"]}
o=O["methods-courtship-frames"]
o["notes"]+=(" Pooled over all sessions of a type, the distance criterion alone admits 53.2% of control and 36.5% of LC9 frames, the song criterion 61.4% and 28.8%, the angle criterion 63.7% and 51.7% under reading a or 83.5% and 83.1% under reading b, and the approach-speed criterion 5.3% and 5.8%. The angle criterion admits the frames no other criterion does (5.4% of control and 15.2% of LC9 frames under reading a, 16.8% and 41.8% under reading b).")
o=O["extfig1c-distance-values"]; o["outcome"]="not_reproduced"
o["notes"]=("LC10a minus control is +1.051 mm (tolerance 0.927 to 1.133), the largest increase. LC6 minus control is -1.819 mm, outside -2.15 +- 0.215, and is the third largest decrease after LC26 (-2.077) and LC15 (-1.847). With head-to-head distance LC10a is +1.029 and LC6 -1.826, with LC26 at -2.218. The criterion names no partial case, so the failure on LC6 makes the claim not reproduced (changed from partially reproduced after verification round 1).")
o=O["extfig1c-blind-larger"]
o["notes"]=("The CSTul blind and control sessions (refs. 9 and 52, 8-microphone chamber) are not in dandiset 000951, which holds only the 459 LC-silenced and control sessions, and the claims file gives no archive or identifier for them. Ref. 9 (Calhoun, Pillow and Murthy 2019) gives Princeton DataSpace ark:/88435/dsp01rv042w888 for its data; this attempt did not check whether that deposit holds the blind CSTul sessions, so the claim is blocked as not attempted, not as data missing.")
o=O["fig1f-behaviour-prediction"]
o["notes"]+=(" The 75 test frames with angular jumps near 180 degrees per bin (finding 5) carry 0.219 of the angular sum of squares; without them the angular R2 is 0.121 pooled and 0.116 on control frames, still below 0.135. Two further independent draws give the same outcome: new windows from a different image chunk of each session (456 sessions) give R2 0.422, 0.138 and 0.084 pooled (0.432, 0.155, 0.088 per-type mean; 0.385, 0.094, 0.076 control), and windows of courtship frames under reading b of shared detail C give 0.328, 0.082 and 0.065 (0.356, 0.134, 0.076; 0.265, 0.035, 0.041).")
o["deviations"][2]=("The seed check redraws half of the windows (five seeds), and two whole new draws are run (another chunk of each session, and courtship reading b), each with its own generator (the claim's seed plus 1 and plus 2).")
for k in ["methods-imaging-flies"]:
    O[k]["notes"]+=(" Across all 36 files there is no subject genotype, the experiment description is the same generic text, the imaging plane location is \"Central Brain, Optical Glomeruli\" in every file, and the dF/F traces are sampled at 30 Hz in 108 to 173 segments.")
O["extfig8a-reliable-combinations"]["notes"]=("Needs the LC type of each imaging session and the onset and identity of each stimulus presentation. The 32 stimulus image series of every file are stimulus templates that all start at time 0 at 30 Hz, with no timestamps and no intervals table, and the dF/F trace is split into 108 to 173 segments with no labels, so repeats cannot be assigned to a sequence or a type. Depends on methods-imaging-flies.")
o=O["fig3e-variance-decomposition"]; o["outcome"]="not_reproduced"
o["notes"]=("The mean interaction share over the 23 units is 32.3%, outside 25 +- 2.5%. The other parts hold under both readings of \"encodes\" (share at least 0.1 or 0.2); 22 or 20 units encode position, 14 or 9 encode size, and the mean rotation share (0.036) is below the mean position (0.483) and size (0.158) shares. On a coarse grid (every other value of each parameter) the bank as drawn gives 32.3% again, and the other size scale (width = 2 x size, the Methods' 180-degree scale on the code's axis) gives 44.5%, with 17 or 13 units encoding size. The criterion names no partial case, so the claim is not reproduced (changed from partially reproduced after verification round 1).")
o["deviations"].append("The other size scale is run on a 25 x 25 x 25 grid (every other value of the criterion's 50), to keep the notebook within its time; the main scale on the same coarse grid gives the same shares as on the full grid to 0.002.")
o=O["fig3d-tuning-examples"]
o["notes"]+=(" Under the other size scale (width = 2 x size, coarse grid) none holds either; LPLC2's size marginal still falls with size (Spearman -1.0) and LC10a's front tuning is 0.001 at the largest sizes against 0.310 at the smallest.")
o=O["fig5bc-connectome-sharing"]
o["notes"]=("Not attempted. The claim needs no data from the dandiset, but the synapse table of FlyWire release 630 with a cell type for every neuron. The FlyWire deposit on Zenodo (doi:10.5281/zenodo.10676866) is release 783; the release 630 tables are served through FlyWire Codex and CAVE, which this attempt did not set up, and the release 630 cell-type annotations (flyconnectome/flywire_annotations 1.0.0 and 1.1.0) were not checked for the LC types the criterion names. Notebook 03 states this in its own section.")
o["notebook"]="03_networks_on_simple_stimuli.ipynb"
o=O["extfig2-simulation-recovery"]; o["outcome"]="not_reproduced"
o["notes"]+=" The criterion names no partial case, so the claim is not reproduced (changed from partially reproduced after verification round 1)."
F=R["findings"]
F[1]["statement"]=("The 36 two-photon imaging files do not say which LC type was imaged (no genotype; the subject description is the same text in every file), and hold no record of when each stimulus was shown; the 32 stimulus image series in each file are templates that all start at time 0 at 30 Hz, with no timestamps or intervals, and the dF/F trace is split into 108 to 173 segments without labels. The dF/F is sampled at 30 Hz, where the paper imaged at 50 Hz. Subject ids are recording dates (27 for 36 files, where the paper reports 25 flies), and the single ROI mask covers the whole 256 x 256 frame in place of the hand-drawn glomerulus ROI. No imaging claim can be tested.")
F[0]  # keep order
q=("(4) For Figure 1f, were frames with angular velocity jumps near 180 degrees per bin (head-tail swaps in tracking) removed from the angular velocity target? Here they are 75 of 164,880 test frames and carry 22% of its variance.")
F[5]["statement"]+=" "+q
V=dict(date="2026-12-12", kind="agent",
 by="Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",
 reviewed=("Round 1. The handover of the first run (executed notebooks with the conclusion cells and the summary removed), the helper module and the claims file, with the paper; the verifier checked the archive for the imaging claims and tested the helpers on synthetic inputs. Report in transcripts/cowley-2024/verifier-1-report.md. Points without a claim of their own, with the response. B3 (the header said the imaging files hold no stimulus timing without showing the 32 stimulus series), the imaging cell now prints every series' name, length, starting time and rate and the metadata of all 36 files; all series start at time 0, so the header now says that. B6 (p = (k+1)/(n+1)), no change; the verifier found no BH outcome changes with k/n. B7 (CLIP ties in fig4e broken by index order), no change; the reading-a failure does not depend on it. B8 (extfig11 candidate pool of 26,640 frames), no change; a larger pool can only add units that work. B10 (extfig1b readings a and b identical), already stated in the deviation; not a misreading of the paper, so not asked. B11 (helpers correct), no change. Cell numbers in the reasons refer to the round-1 notebooks; cells were added since (notebook 01 cell 16, notebook 02 cell 8, notebook 03 cells 26 and 29 and a fig5bc section). The re-run of this revision ran notebooks 01 to 03 and was stopped by the time limit during notebook 04, whose code did not change; notebook 02 took 64 min in that run."))
def r(claim, agrees, outcome, reason, response=None):
    d=dict(claim=claim, agrees=agrees, outcome=outcome, reason=reason)
    if response: d["response"]=response
    return d
res=[
r("methods-courtship-sessions",True,"reproduced","NB01 cell 13: total 459, control 75, all 24 per-genotype counts match."),
r("methods-courtship-frames",True,"not_reproduced","NB01 cell 14: under all four readings the control share is 78 to 90% and LC9 is 59 to 86% (target 42 +- 4.2). LC9 is the lowest only under angle reading a. It asked for per-criterion shares pooled per genotype across all sessions, not two example sessions.","Added the per-criterion shares pooled per genotype over all sessions (notebook 01, second methods-courtship-frames cell); the angle criterion admits most of the extra frames. Outcome unchanged."),
r("fig1e-distance-changes",True,"partially_reproduced","NB01 cell 16, difference of medians: LC10a, LC6 and LC26 are BH-significant in the stated direction, and LC9 has the stated sign (p 0.055). With the difference of means, none of the 23 types survives BH."),
r("extfig1c-distance-values",False,"not_reproduced","NB01 cell 17: LC10a +1.05 mm is within tolerance, but LC6 is -1.82 mm (outside -2.15 +- 0.215), and the largest decrease is LC26 (-2.08), not LC6.","Changed to not reproduced: the criterion names no partial case, and the LC6 part fails."),
r("extfig1c-blind-larger",False,"blocked","The dandiset holds only the 23 LC lines and PDB-control (NB01 cell 3). The CSTul and blind sessions are not in it. It gives the block as data_missing.","Kept as blocked by other. The claim is data elsewhere, for which the protocol does not use data_missing, and ref. 9 names a public deposit (Princeton DataSpace ark:/88435/dsp01rv042w888) that this attempt did not check for the blind sessions; the notes and the notebook header now say so."),
r("fig1e-sine-proportion",True,"partially_reproduced","NB01 cell 18, difference of means, claim seed: 5 of 6 are significant (LPLC1 p 0.023, not significant after BH). Other seeds give 6 of 6 in 3 of 5, so this is borderline."),
r("extfig1f-lc10a-lc9-less-song",True,"reproduced","NB01 cell 19: all 6 comparisons are below control."),
r("extfig1b-female-in-front",True,"reproduced","NB01 cell 20: LC9, LC10a, LC10ad and LC21 are all below control (0.58 to 0.65 vs 0.685). None is significant, which the criterion does not require."),
r("extfig1g-control-years",True,"reproduced","NB01 cell 21, difference of means: only Pfast differs (p 0.032), the same under all 5 seeds. With medians nothing is significant, including Pfast."),
r("fig1f-behaviour-prediction",True,"not_reproduced","NB02 cell 7: forward R2 is 0.431, 0.426 and 0.444 across the three readings, all below 0.45. Lateral (0.16) is within tolerance, angular (0.09) is not. Forward under control-only is 0.006 short, so this is borderline. The angular target was never cleaned of the wrap jumps, which could raise angular R2 towards 0.15; windows come from one chunk per session, courtship reading b is not run, and no fresh windows are drawn.","Added (notebook 02 cell 8) the wrap frames in the test windows (75, 22% of the angular sum of squares) and angular R2 without them (0.121), and two independent whole draws, from another chunk of each session (forward 0.422 pooled, 0.385 control) and under courtship reading b (0.328, 0.265). Outcome unchanged."),
r("fig1gh-mean-change-prediction",True,"reproduced","NB02 cell 9: Pearson r is 0.912 for forward and 0.803 for sine, both p = 0.001, under all seeds and also with Spearman."),
r("extfig4d-ko-beats-do-nok-means",True,"partially_reproduced","NB02 cell 11: KO beats both DO and noKO for Pfast, Pslow and sine only (3 of 6), under all seeds."),
r("extfig3d-ko-vs-do-nok-runs",True,"reproduced","NB02 cell 12, reading b (higher mean R2): KO is above DO in 8 runs and above noKO in 4, both within tolerance. Under reading a the counts are 5 and 1."),
r("methods-imaging-flies",True,"blocked","No LC type in the file names. No asset metadata of the 36 imaging files names an LC type or genotype. There are 27 subject IDs, which are dates, not flies.","The imaging cell now prints the genotype field (absent), experiment description, imaging plane and stimulus series of all 36 files."),
]
for cl in ["extfig8a-reliable-combinations","fig2-artificial-responses","fig2e-noise-corrected-r2","fig2e-ko-beats-other-networks","extfig8b-all-runs","extfig8d-linear-mapping"]:
    res.append(r(cl,True,"blocked","Needs the LC type per file (absent)." if cl=="extfig8a-reliable-combinations" else "Same reason (no LC type per imaging file)."))
res+=[
r("extfig6d-neural-consistency",True,"reproduced","NB03 cell 13, reading a: KO is significantly above DO and noKO for all 3 sequences at the claim seed. Vary position vs noKO has p 0.048, and seed +2000 gives only 2 of 3, so this is fragile."),
r("extfig5c-behaviour-consistency",True,"partially_reproduced","NB03 cell 15: 12 of 18 with inactivation to zero, the minimum for partial. It is 0 of 18 with inactivation to the mean."),
r("fig3a-units-respond",True,"reproduced","NB02 cell 14: under reading a, position (10) and rotation (11) are not above 11. It passes only under reading b (23 of 23 units have nonzero variance), and that reading cannot fail.","Outcome kept, as the claims file names reading b. The point that reading b cannot fail is asked of a reader in questions/cowley-2024.yaml."),
r("fig3b-no-single-unit-code",True,"reproduced","NB02 cell 15: the all-unit R2 values (0.94, 0.87, 0.53) exceed every single unit's, and 11 of 69 unit-parameter values are above 0.30."),
r("fig3e-variance-decomposition",False,"not_reproduced","NB03 cell 18: the mean interaction share is 32.3% (target 25 +- 2.5). The position, size and rotation parts hold. The code-scale size variant the claims file requires was not run.","Changed to not reproduced: the criterion names no partial case. Added the other size scale (width = 2 x size) on a 25-point grid (notebook 03 cell 26); its interaction share is 44.5%, further from 25%."),
r("fig3d-tuning-examples",True,"not_reproduced","NB03 cell 19: none of the three examples holds. LPLC2's size marginal has Spearman rho = -1.0, and LC10a's front tuning is larger at small sizes. Untested under the other size scale.","Added the other size scale (notebook 03 cell 29); none of the three holds there either."),
r("fig3g-size-encoders",True,"partially_reproduced","NB03 cell 6: the 8-unit part holds (7 of 8), as do LC10a and the LC17 lag (peak R2 only 0.096). LC13 fails: speed R2 0.045."),
r("fig3g-distributed-code",True,"reproduced","NB03 cell 7: every feature with any entry above 0.30 has at least 2 units above it, and 18 of 23 units exceed 0.30 for at least 2 features."),
r("extfig11-one-hot",True,"not_reproduced","NB02 cell 16: it works for 21 units under reading a and for 15 under reading b (4 of the named 5 plus 11 others)."),
r("fig4-single-inactivation-small",True,"reproduced","NB02 cell 18: all 138 normalized changes are below 0.30 (largest 0.21), and inactivating all units lowers every output."),
r("fig4bc-clip-contributors",True,"not_reproduced","NB02 cell 19: 2 of 6 parts hold under reading a and 1 of 6 under reading b. The last three units for forward velocity are LC6, LC4 and LC21."),
r("fig4d-size-forward-sufficient-necessary",True,"reproduced","NB03 cell 9: under both readings, the first 10 give 0.07 or 0.06 and the other 13 give 1.11 or 0.93."),
r("fig4e-pslow-all-but-two",True,"not_reproduced","NB03 cell 10: LC25 is 13th in the order, and no third unit raises the change above 0.14."),
r("fig4f-simple-stimuli-contributors",True,"not_reproduced","NB03 cell 11: 1 of 4 parts hold under both readings. LC12 contributes to 9 sequence-output pairs."),
r("fig5bc-connectome-sharing",True,"blocked","No notebook mentions it or gives a reason. The data is FlyWire release 630, outside the dandiset.","Notebook 03 now has a section and a header row saying it was not attempted and why, and the notes say where release 630 is served."),
r("extfig2-simulation-recovery",False,"not_reproduced","NB04 cell 4: the criterion holds for 1 of 10 seeds. The KO-better parts hold in nearly every seed. The failing part is units 9 to 16 below 0.3 for both (KO maximum 0.22 to 0.75).","Changed to not reproduced: the criterion names no partial case."),
]
V["results"]=res
R.setdefault("verifications",[]).append(V)
yaml.safe_dump(R, open(p,"w"), sort_keys=False, width=100, allow_unicode=True)
print(len(res), len(R["outcomes"]))
E
date -u
```

```
Sat Dec 12 07:43:04 UTC 2026
36 36
Sat Dec 12 07:43:04 UTC 2026
```

**Agent calls Bash**

```bash
cd  head -20 questions/yu-2017.yaml
```

```
questions:
- claim: fig4a-swr-counts
  asked: 2026-11-08
  question: >-
    The opening comment's O5 reads the "envelope power" whose histogram is mirrored at its mode as
    either (a) the smoothed Hilbert envelope amplitude or (b) its square, z-scored over immobility.
    Does the paper allow another reading of that distribution, for example a histogram of the
    logarithm of the envelope or of the power, or a mode and mirror taken over the raw envelope
    before z-scoring, that the claims file should list? The same reading is used by every claim that
    rests on detected SWRs (fig3c, fig4a to fig4e and their supplements, and the PFC claims fig5,
    fig5dg, fig5s1d and pfc-regression-joint-swr).
  passage: >-
    We assumed that the full distribution of the envelope power was the result of a lower power
    noise component and a higher power signal component that contributes to the long tail. We
    approximated the noise distribution by finding the mode for the histogrammed consensus envelope
    power and creating a symmetric distribution by mirroring the histogram below the peak around
    the mode. We then used a cutoff (99.99th percentile) (Methods, SWR detection, paragraph 3).
    Left column shows the distribution of normalized SWR-band envelope power (black line) from -2 to
    3 standard deviations from the mean (z-score units). The right column shows the distribution up
    to 30 z, with counts on a log scale (Figure 3, supplement 1 legend).
```

**Agent calls Bash**

```bash
cd  grep -n "majority of model LC units" -i paper/* 2>/dev/null | head -3; cat > questions/cowley-2024.yaml <<'E'
questions:
- claim: fig3a-units-respond
  asked: 2026-12-12
  question: >-
    Reading b of the criterion counts a unit as responding when its response has nonzero variance
    over the sequence. That holds for any unit whose output varies at all, whatever the female's
    position, size or rotation, so it cannot fail and does not test responses to these parameters.
    The paper says the units responded to changes in each parameter. Should reading b be dropped or
    replaced by a reading tied to each parameter, such as reading a (cross-validated R2 above a
    cut) at a stated threshold?
  passage: >-
    We found that the majority of model LC units in the 1-to-1 network responded to changes in
    female position, size and rotation (Results, Visual feature encoding of the model LC units,
    paragraph 1; Figure 3a).
  why: >-
    The claim is reproduced here only under reading b (23 of 23 units). Under reading a, 13 units
    respond to size, 10 to position and 11 to rotation, short of more than 11 for position and
    rotation, which would make the claim not reproduced.
E
python -c "import yaml;yaml.safe_load(open('questions/cowley-2024.yaml'))"; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

Now re-execute notebook 04 alone (about 12 min) so every executed copy matches the entry, then run the checks.

**Agent calls Bash**

```bash
cd entries/cowley-2024; date -u; env JUPYTER_PATH=../../executed/cowley-2024/.venv/share/jupyter timeout 1800 ../../executed/cowley-2024/.venv/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3600 --ExecutePreprocessor.kernel_name=registry-cowley-2024 --output-dir ../../executed/cowley-2024 04_knockout_simulations.ipynb 2>&1 | tail -n 1; date -u
```

```
Sat Dec 12 07:43:16 UTC 2026
[NbConvertApp] Writing 11371 bytes to ../../executed/cowley-2024/04_knockout_simulations.ipynb
Sat Dec 12 08:00:11 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
d=json.load(open("executed/cowley-2024/04_knockout_simulations.ipynb"))
for o in d["cells"][4].get("outputs",[]): print("".join(o.get("text",""))[-900:])
E
python tools/entry.py check entries/cowley-2024 2>&1 | tail -5; date -u
```

```
0.064                  0.666                    0.236  False
1493034135     False                  8                     6                          7                          4              0.774                0.185                  0.679                    0.391  False
    314159      True                  7                     8                          8                          5              0.845                0.071                  0.642                    0.390  False

criterion holds under 1 of 10 claim seeds; under the claim's own seed: False | under the script's seed: False
neural8_KO_better over the 10 seeds: [8, 7, 8, 6, 8, 8, 7, 7, 8, 8]
behaviour8_KO_better over the 10 seeds: [8, 8, 6, 8, 7, 8, 8, 5, 8, 6]
neural16_first8_KO_better over the 10 seeds: [8, 7, 8, 7, 7, 6, 8, 6, 8, 7]
units9to16_both_below_0p3 over the 10 seeds: [6, 6, 5, 5, 2, 8, 7, 5, 6, 4]

0 error(s)
Sat Dec 12 08:00:21 UTC 2026
```

**Agent**

I responded to all 11 points and the "could not check" list in the verifier's report. The re-run was cut short, though. `python tools/entry.py all entries/cowley-2024` hit the 2-hour command limit while it was in notebook 04, so it left no stamp. Notebook 02 took 64 min in that run, over the 60-min limit, and notebook 03 took 45. I then ran notebook 04 by itself in the entry's environment and its numbers are unchanged. All four executed copies now match the entry and `check` gives 0 errors, but the workflow will need a full run, and notebook 02 is too slow for that run to pass as it stands.

**Outcome changes.** Three move from partially reproduced to not reproduced, as the verifier proposed. In each case the criterion has no partial case and one required part fails:
- **`extfig1c-distance-values`:** LC6 is −1.82 mm, outside −2.15 ± 0.215, and is not the largest decrease.
- **`fig3e-variance-decomposition`:** the mean interaction share is 32.3%, against 25 ± 2.5%.
- **`extfig2-simulation-recovery`:** the criterion holds under only 1 of the 10 seeds.

**Outcomes kept, with the disagreement recorded:**
- **`extfig1c-blind-larger`:** still blocked as `other`, not `data_missing`. The claim's data are marked as held elsewhere, and the protocol doesn't allow `data_missing` for those. The paper's reference 9 also gives a public deposit (Princeton DataSpace ark:/88435/dsp01rv042w888) that I didn't check for the blind CSTul sessions. The notes and the notebook header now say this.
- **`fig3a-units-respond`:** still reproduced under the claims file's reading b. I added the verifier's point, that reading b can't fail, to `questions/cowley-2024.yaml` for a reader.

**Outputs added:**
- **Imaging metadata for all 36 files** (in the `finding-imaging-unlabelled` cell):
  - There is no genotype field, and the descriptions are the same generic text in every file.
  - The 32 stimulus series are templates that all start at time 0, with no timestamps and no intervals table. The blocks stand, and the header and finding 2 now say this instead of "no stimulus timing".
  - dF/F is sampled at 30 Hz, where the paper imaged at 50 Hz, and each trace is split into 108 to 173 unlabelled segments.
- **`methods-courtship-frames`:** each of the four criteria's share of frames, pooled per genotype over all sessions. The angle criterion admits most of the frames the others don't: for LC9, 15.2% under reading a and 41.8% under reading b. The outcome is unchanged.
- **`fig1f-behaviour-prediction`:** the outcome is still not reproduced.
  - The 75 angular-jump frames in the test windows carry 22% of the angular variance. Without them angular R² is 0.121, still below 0.135.
  - Two new independent draws both keep forward R² below 0.45. New windows from another chunk of each session give 0.422 pooled. Windows under courtship reading b give 0.328.
- **`fig3e` and `fig3d`:** I added the other size scale (width = 2 × size) on a 25-point grid, to keep the notebook's run time down. On the same coarse grid, the scale I used first reproduces its full-grid shares. The new scale's interaction share is 44.5%, and none of the three tuning examples holds there either.
- **`fig5bc-connectome-sharing`:** notebook 03 now has a section and a header row saying it was not attempted and why.

I also added a fourth question for the paper's authors, on the angular jumps, to the `methods_unavailable` finding. The round is recorded under `verifications`, with all 36 claims, the verifier's reasons and my responses. The README, entry.yaml run times and conclusion text are updated.

**Not done:**
- No full clean run, for the reasons above.
- I didn't attempt the connectome claim or search Princeton DataSpace for the CSTul blind sessions, for lack of time.
- I didn't add a question on the verifier's point 10: the two readings of "in front" in `extfig1b-female-in-front` are the same test, which is redundant but isn't a misreading of the paper.

Sources:
- [FlyWire download notes (Virtual Fly Brain)](https://www.virtualflybrain.org/docs/data/download-connectomes/)
- [flyconnectome/flywire_annotations](https://github.com/flyconnectome/flywire_annotations)
- [Calhoun et al. 2019, Nature Neuroscience](https://www.nature.com/articles/s41593-019-0533-x)
- [Calhoun et al. 2019, PDF](https://pillowlab.princeton.edu/pubs/Calhoun2019_NN.pdf)

## End of run

52 turns, 239 minutes, $6.05 at API prices, result: success.
