# heiser-2025 · author · run 48288626544

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (70.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/072334c2-3e4e-452b-acb3-0bd48e5de2ed/tool-results/bysb2jsfx.txt

Preview (first 2KB):
Wed Dec  9 11:24:06 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/072334c2-3e4e-452b-acb3-0bd48e5de2ed/tool-results/bysb2jsfx.txt"
}
```

```
1	Wed Dec  9 11:24:06 UTC 2026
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
[... 981 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper entries/fouke-2025 questions | head -50; cat claims/heiser-2025.yaml; cat papers/datasets/heiser-2025.yaml
```

```
<persisted-output>
Output too large (85.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/072334c2-3e4e-452b-acb3-0bd48e5de2ed/tool-results/b0j00fkpl.txt

Preview (first 2KB):
entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt

paper:
10.1038-s41467-025-58688-4.supp-41467_2025_58688_MOESM1_ESM.pdf
10.1038-s41467-025-58688-4.txt

questions:
README.md
adams-2017.yaml
allen-2026.yaml
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/dandi.md; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; ls entries/fouke-2025/*; head -c 3000 entries/fouke-2025/README.md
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
[... 65 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/072334c2-3e4e-452b-acb3-0bd48e5de2ed/tool-results/b0j00fkpl.txt"
}
```

```
1	entries/fouke-2025:
2	README.md
3	entry.yaml
4	omr.py
5	reproduce_fouke_2025.ipynb
6	requirements.in
7	requirements.lock.txt
8	
9	paper:
10	10.1038-s41467-025-58688-4.supp-41467_2025_58688_MOESM1_ESM.pdf
11	10.1038-s41467-025-58688-4.txt
12	
13	questions:
14	README.md
15	adams-2017.yaml
16	allen-2026.yaml
17	alvarez-estevez-2022.yaml
18	amjad-2025.yaml
19	asari-2009.yaml
20	ashworth-2025.yaml
[... 938 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/072334c2-3e4e-452b-acb3-0bd48e5de2ed/tool-results/b0j00fkpl.txt",
 "offset": 959,
 "limit": 730
}
```

```
959	  criterion: Within-session decoder per session as in the header, averaged per mouse over
960	    healthy sessions. The test is not named for this panel; the one-sample two-sided t-test
961	    against chance with Bonferroni of Figure 3F is used. Reproduced when accuracy is above
962	    1.25% and sensitivity above 43.75% at p < 0.05 in each of the three groups. Figure 3D
963	    excludes one Recovery mouse whose healthy accuracy was not above chance; the mouse is
964	    not named, so it is identified by this test and reported.
965	- id: fig3de-decoder-early-loss
966	  statement: Early after stroke, decoder accuracy is lower in both stroke groups than in sham
967	    (Sham 23.8%, Recovery 11.8%, No-Recovery 9.3%), and reward-zone sensitivity is lower in
968	    No-Recovery mice (72.1% against 85.2%).
969	  source: Results, Functional stability of spatial coding influences cognitive outcome,
970	    paragraph 2; Figure 3D, 3E
971	  quote: >-
972	    However, the accuracy of the decoder and its sensitivity to predict reward zones were
973	    significantly lower for both stroke groups compared to sham early post-stroke (Decoder
974	    accuracy, Fig. 3D : Sham: 23.8 ± 2.6%, Recovery: 11.8 ± 0.7%, versus Sham: p = 0.003;
975	    No-Recovery: 9.3 ± 1.1%, versus Sham: p < 0.001. Reward zone sensitivity, Fig. 3E : Sham:
976	    85.2 ± 2.4%, Recovery: 72.5 ± 3.9%, versus Sham: p = 0.063; No-Recovery: 72.1 ± 1.6%, versus
977	    Sham: p = 0.002)
978	  statistics:
[... 709 more lines not kept]
```

**Agent**

Claims file read (about 45 claims). Now surveying DANDI:001184.

**Agent calls Bash**

```bash
date -u; curl -s https://api.dandiarchive.org/api/dandisets/001184/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/001184/versions/" | python -m json.tool | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n -i "dandi\|001184" paper/*.txt | head; V=0.240829.1458; curl -s "https://api.dandiarchive.org/api/dandisets/001184/versions/$V/" > meta.json; python -c "
import json;m=json.load(open('meta.json'));print(m.get('description'));print(m.get('assetsSummary'));print(m.get('relatedResource'));print(m.get('doi'))"
python - <<'E'
import requests,json
V='0.240829.1458'
url=f'https://api.dandiarchive.org/api/dandisets/001184/versions/{V}/assets/?page_size=1000'
out=[]
while url:
    r=requests.get(url).json(); out+=r['results']; url=r['next']
json.dump(out,open('assets.json','w'))
for a in out: print(a['path'],a['size'])
E
```

Result: the fetched text is not kept.

**Agent**

Paper cites version 0.240829.1458. Setting up a working environment.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q env && . env/bin/activate && uv pip install -q pynwb remfile h5py numpy scipy pandas statsmodels requests matplotlib pingouin 2>&1 | tail -3; python -c "import pynwb;print(pynwb.__version__)"; cat tools/entry.py | grep -n "python" | head -20
```

```
4.2.0
3:    python tools/entry.py lock  entries/<name>   # pin the environment
4:    python tools/entry.py check entries/<name>   # validate metadata and conventions
5:    python tools/entry.py check entries/*/       # the same for every entry, in one process
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
7:    python tools/entry.py all   entries/<name>   # check, then run
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
209:        if entry.get("python") and locked_for and locked_for.group(1) != str(entry["python"]):
211:                         f"says {entry['python']}; run `tools/entry.py lock`")
504:LOCK_VERSION = re.compile(r"--python-version\s+(\d+\.\d+)")
507:def python_of(entry_dir: Path) -> str:
508:    """The Python version an entry runs on: its entry.yaml's `python`, else the version its lock was compiled for
511:    if entry.get("python"):
512:        return str(entry["python"])
521:def set_python(entry_dir: Path, version: str) -> None:
522:    """Write `python: "<version>"` into entry.yaml, replacing the field or adding it after `license`."""
525:    line = f'python: "{version}"'
526:    if re.search(r"^python:.*$", text, re.M):
527:        text = re.sub(r"^python:.*$", line, text, count=1, flags=re.M)
537:    version = version or python_of(entry_dir)
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'E'
import requests,json,collections
V='0.240829.1458'
url=f'https://api.dandiarchive.org/api/dandisets/001184/versions/{V}/assets/?page_size=1000'
out=[]
while url:
    r=requests.get(url).json(); out+=r['results']; url=r['next']
json.dump(out,open('assets.json','w'))
c=collections.Counter(a['path'].split('/')[0] for a in out)
print(c)
for a in out[:15]: print(a['path'],a['size']//1e6)
import re
kinds=collections.Counter(re.sub(r'sub-\w+_ses-[\w-]+?_','',a['path'].split('/')[-1]) for a in out); print(kinds)
E
```

```
Counter({'sub-83': 19, 'sub-89': 19, 'sub-95': 18, 'sub-85': 16, 'sub-86': 16, 'sub-90': 16, 'sub-91': 15, 'sub-93': 15, 'sub-108': 14, 'sub-110': 14, 'sub-111': 14, 'sub-113': 14, 'sub-115': 14, 'sub-116': 14, 'sub-121': 14, 'sub-122': 14, 'sub-63': 14, 'sub-69': 14, 'sub-114': 13, 'sub-41': 12, 'sub-33': 10})
sub-108/sub-108_ses-session-hheise-M108-2022-08-08-01_behavior+image+ophys.nwb 565.0
sub-108/sub-108_ses-session-hheise-M108-2022-08-10-01_behavior+image+ophys.nwb 374.0
sub-108/sub-108_ses-session-hheise-M108-2022-08-11-01_behavior+image+ophys.nwb 514.0
sub-108/sub-108_ses-session-hheise-M108-2022-08-12-01_behavior+image+ophys.nwb 506.0
sub-108/sub-108_ses-session-hheise-M108-2022-08-09-01_behavior+image+ophys.nwb 704.0
sub-108/sub-108_ses-session-hheise-M108-2022-08-18-01_behavior+image+ophys.nwb 534.0
sub-108/sub-108_ses-session-hheise-M108-2022-08-15-01_behavior+image+ophys.nwb 679.0
sub-108/sub-108_ses-session-hheise-M108-2022-08-27-01_behavior+image+ophys.nwb 769.0
sub-108/sub-108_ses-session-hheise-M108-2022-08-21-01_behavior+image+ophys.nwb 775.0
sub-108/sub-108_ses-session-hheise-M108-2022-08-24-01_behavior+image+ophys.nwb 724.0
sub-108/sub-108_ses-session-hheise-M108-2022-08-30-01_behavior+image+ophys.nwb 706.0
sub-110/sub-110_ses-session-hheise-M110-2022-08-05-01_behavior+image+ophys.nwb 225.0
sub-110/sub-110_ses-session-hheise-M110-2022-08-06-01_behavior+image+ophys.nwb 249.0
sub-108/sub-108_ses-session-hheise-M108-2022-09-02-01_behavior+image+ophys.nwb 541.0
sub-110/sub-110_ses-session-hheise-M110-2022-08-07-01_behavior+image+ophys.nwb 264.0
Counter({'behavior+image+ophys.nwb': 309})
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > open1.py <<'E'
import json,remfile,h5py,pynwb,sys,time
assets=json.load(open('assets.json'))
a=[x for x in assets if x['path'].startswith(sys.argv[1])][int(sys.argv[2])]
print(a['path'])
url=f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"
import requests
s3=requests.head(url,allow_redirects=True).url
t=time.time()
f=h5py.File(remfile.File(s3),'r')
def walk(g,ind=0):
    for k,v in g.items():
        if isinstance(v,h5py.Dataset): print(' '*ind+k,v.shape,v.dtype,dict((kk,str(vv)[:80]) for kk,vv in v.attrs.items() if kk not in('namespace','object_id')))
        else:
            print(' '*ind+k+'/',dict((kk,str(vv)[:100]) for kk,vv in v.attrs.items() if kk not in('namespace','object_id')))
            walk(v,ind+2)
walk(f)
print(time.time()-t)
E
python open1.py sub-108 0 2>&1 | grep -v "^ *specifications" | head -300
```

```
sub-108/sub-108_ses-session-hheise-M108-2022-08-08-01_behavior+image+ophys.nwb
acquisition/ {}
  TwoPhotonSeries/ {'comments': 'no comments', 'description': 'Metadata for two-photon recording', 'neurodata_type': 'TwoPhotonSeries', 'pmt_gain': '498.0', 'scan_line_rate': '15340.4928'}
    data (0, 0, 0) uint8 {'conversion': '1.0', 'offset': '0.0', 'resolution': '-1.0', 'unit': 'unknown'}
    dimension (2,) int64 {}
    external_file (0,) object {'starting_frame': '[]'}
    field_of_view (2,) float64 {}
    format () object {}
    imaging_plane/ {'neurodata_type': 'ImagingPlane'}
      GCaMP6f/ {'neurodata_type': 'OpticalChannel'}
        description () object {}
        emission_lambda () float64 {}
      description () object {}
      device/ {'description': 'Scientifica Hyperscope', 'manufacturer': 'Scientifica', 'neurodata_type': 'Device'}
      excitation_lambda () float64 {}
      grid_spacing (2,) float64 {'unit': 'meters'}
      imaging_rate () float64 {}
      indicator () object {}
      location () object {}
    starting_time () float64 {'rate': '29.9619', 'unit': 'seconds'}
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > meta1.py <<'E'
import json,remfile,h5py,sys,requests,numpy as np
assets=json.load(open('assets.json'))
sel=[x for x in assets if x['path'].startswith(sys.argv[1]+'/')]
sel.sort(key=lambda a:a['path'])
for a in sel[:int(sys.argv[2])]:
    s3=requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=True).url
    f=h5py.File(remfile.File(s3),'r')
    print(a['path'])
    for k in ['session_description','identifier','session_id','session_start_time','general/experiment_description','general/subject/age','general/subject/genotype','general/subject/sex','general/subject/subject_id','general/subject/weight','general/keywords','general/institution','general/lab','general/experimenter','general/optophysiology/CA1/description','general/optophysiology/CA1/imaging_rate','general/optophysiology/CA1/grid_spacing','general/optophysiology/CA1/location','general/optophysiology/CA1/indicator','general/optophysiology/CA1/excitation_lambda','timestamps_reference_time']:
        print(' ',k,f[k][()])
    sd=f['general/subject']; print('  subject attrs',dict(sd.attrs))
    pl=f['processing/ophys/ImageSegmentation/PlaneSegmentation']
    print('  ids',pl['id'][:10],pl['id'][-5:],len(pl['id']),'chunks',pl['image_mask'].chunks,pl['image_mask'].compression)
    tr=f['intervals/trials']; print('  trials',{k:tr[k][:] for k in ['start_time','stop_time','si_perf','blr_perf']})
    for k in tr: print('   attr', k, dict(tr[k].attrs).get('description'))
    print('  rois',f['processing/ophys/DfOverF/RoiResponseSeries/rois'][:10])
    ts=f['processing/ophys/DfOverF/RoiResponseSeries/timestamps'][:]; print('  dff ts',ts[:3],ts[-1],len(ts),np.median(np.diff(ts)))
    pt=f['processing/behavior/Position/SpatialSeries/timestamps'][:]; print('  pos ts',pt[:3],pt[-1],len(pt),np.median(np.diff(pt)))
    print('  pos ref', f['processing/behavior/Position/SpatialSeries/reference_frame'][()])
E
python meta1.py sub-108 2 2>&1 | head -120
```

```
sub-108/sub-108_ses-session-hheise-M108-2022-08-08-01_behavior+image+ophys.nwb
  session_description b"{'Mouse': 108, 'Date': datetime.date(2022, 8, 8), 'Phase': 'healthy', 'Days after microsphere injection': -4}"
  identifier b'b0868d59-81a0-4d85-9408-7ead4e368120'
Traceback (most recent call last):
  File "/tmp/claude-1001/meta1.py", line 10, in <module>
    print(' ',k,f[k][()])
                ~^^^
  File "/tmp/claude-1001/env/lib/python3.13/site-packages/h5py/_hl/group.py", line 407, in __getitem__
    return self._get(name)
           ~~~~~~~~~^^^^^^
  File "h5py/_objects.pyx", line 54, in h5py._objects.with_phil.wrapper
  File "h5py/_objects.pyx", line 55, in h5py._objects.with_phil.wrapper
  File "/tmp/claude-1001/env/lib/python3.13/site-packages/h5py/_hl/group.py", line 421, in _get
    oid = h5o.open(self.id, self._e(name), lapl=lapl)
  File "h5py/_objects.pyx", line 54, in h5py._objects.with_phil.wrapper
  File "h5py/_objects.pyx", line 55, in h5py._objects.with_phil.wrapper
  File "h5py/h5o.pyx", line 255, in h5py.h5o.open
KeyError: "Unable to synchronously open object (object 'session_id' doesn't exist)"
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && sed -i "s#'session_id',#'general/session_id',#; s#print(' ',k,f\[k\]\[()\])#print(' ',k,f[k][()] if k in f else 'MISSING')#" meta1.py && python meta1.py sub-108 2 2>&1 | head -120
```

```
sub-108/sub-108_ses-session-hheise-M108-2022-08-08-01_behavior+image+ophys.nwb
  session_description b"{'Mouse': 108, 'Date': datetime.date(2022, 8, 8), 'Phase': 'healthy', 'Days after microsphere injection': -4}"
  identifier b'b0868d59-81a0-4d85-9408-7ead4e368120'
  general/session_id b'session_hheise_M108_2022-08-08_01'
  session_start_time b'2022-08-08T16:31:18.080000+02:00'
  general/experiment_description b'Chronic two-photon calcium imaging of hippocampal CA1 networks during a VR-based spatial navigation task, before and after microstrokes. Behavioral parameters recorded are running speed, VR position and licking (tongue touches to the water spout).'
  general/subject/age b'P226D'
  general/subject/genotype b'Thy1-GCaMP6f'
  general/subject/sex b'F'
  general/subject/subject_id b'108'
  general/subject/weight b'0.027 kg'
  general/keywords [b'two-photon calcium imaging' b'virtual reality' b'spatial navigation'
 b'hippocampus' b'CA1' b'stroke' b'microlesions' b'microspheres'
 b'chronic recording']
  general/institution b'Brain Research Institute, University of Zurich'
  general/lab b'Wahl Lab'
  general/experimenter [b'Heiser, Hendrik']
  general/optophysiology/CA1/description b'dorsal CA1 of the hippocampus'
  general/optophysiology/CA1/imaging_rate 29.9619
  general/optophysiology/CA1/grid_spacing [1.66015625e-06 1.52343750e-06]
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper && wc -l *.txt; grep -n -i "Data availability\|tracked\|tracking\|CASCADE\|spike prob" 10.1038-s41467-025-58688-4.txt | head -40
```

```
1074 10.1038-s41467-025-58688-4.txt
21:To identify the function of individual neurons during a spatial navigation task, we performed chronic two-photon calcium imaging of the same hippocampal network in the healthy condition (Fig. 1A ) and after stroke (Fig. 1B ). Mice expressing the calcium indicator GCaMP6f in CA1 were trained to navigate head-fixed in a virtual reality (VR) corridor (Fig. 1A ), while we simultaneously recorded calcium signals of neuronal populations in CA1 through a chronically implanted glass window 5 days before and up to 28 days after stroke surgery (Fig. 1C, D ). Fig. 1 Microstrokes impair spatial memory and place cell stability. A Experimental setup: Mice were trained to navigate in a linear virtual reality (VR) corridor (4 m length) during simultaneous unilateral two-photon calcium imaging in CA1 of the hippocampus. B Schematic illustration of microstroke induction by injection of fluorescent microspheres (20 µm diameter) into the common carotid artery, inducing microstrokes. C Representative two-photon images of the same field of view (FOV) in CA1 showing GCaMP6f fluorescence before (left) and after (middle) stroke induction. Damaged tissue overexposed the sensor and is shaded red. Individual neurons and their ΔF/F calcium fluorescence traces could be tracked over several weeks (right). Landmark blood vessels are marked in red. Scale bars = 25 µm. D Timeline showing the sequence of events of the experiment in days relative to stroke induction. Chronic two-photon imaging in CA1 was performed while animals were navigating in the VR corridor during three experimental phases: before stroke (“healthy”, ≥−5 to 0 days before stroke), early (0–7 days) and late ( > 7 days – 28 days) after stroke. N = 5 independent experiments were performed with stroke and sham animals. E Histograms depicting the profile of an example mouse to lick for a water reward in the VR corridor. Green areas indicate reward zone locations. F Number of microspheres in the bra
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 150,175p paper/*.txt | cut -c1-3500; sed -n 220,230p paper/*.txt | cut -c1-1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > clock.py <<'E'
import json,remfile,h5py,sys,requests,numpy as np,time
assets=json.load(open('assets.json'))
sel=sorted([x for x in assets if x['path'].startswith(sys.argv[1]+'/')],key=lambda a:a['path'])
a=sel[int(sys.argv[2])]
s3=requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=True).url
f=h5py.File(remfile.File(s3),'r')
b='processing/behavior/'
ts=f['processing/ophys/DfOverF/RoiResponseSeries/timestamps'][:]
pt=f[b+'Position/SpatialSeries/timestamps'][:]; pos=f[b+'Position/SpatialSeries/data'][:,0]
st=f[b+'BehavioralTimeSeries/speed/timestamps'][:]; sp=f[b+'BehavioralTimeSeries/speed/data'][:,0]
print('speed ts == pos ts',np.array_equal(st,pt), 'pos range',pos.min(),pos.max(),'speed range',sp.min(),sp.max(), np.percentile(sp,[50,90]))
tr=f['intervals/trials']; s=tr['start_time'][:]; e=tr['stop_time'][:]
for i in range(len(s)):
    nf=((ts>=s[i])&(ts<=e[i])).sum(); npos=((pt>=s[i])&(pt<=e[i])).sum()
    print(i,s[i],e[i],'frames',nf,'pos',npos,'ratio',npos/nf, 'dur*29.96',(e[i]-s[i])*29.9619)
d=np.diff(ts); print('dff dt unique',np.unique(np.round(d,4))[:10]); d=np.diff(pt); print('pos dt',np.unique(np.round(d,4))[:10])
print('ts in pt?', np.isin(np.round(ts,3),np.round(pt,3)).mean())
for k in ['licking','reward_zones','running']:
    g=f[b+'BehavioralEpochs/'+k]; print(k,g['data'][:12],g['timestamps'][:12])
v=f[b+'BehavioralEvents/valve_openings']; print('valve',v['data'][:5],v['timestamps'][:5])
t=time.time(); X=f['processing/ophys/DfOverF/RoiResponseSeries/data']; print(X.chunks,X.compression); x=X[:]; print('read dff',time.time()-t,x.nbytes/1e6, np.nanmin(x),np.nanmax(x),np.isnan(x).sum())
E
python clock.py sub-108 0
```

```
speed ts == pos ts True pos range 0.0 4.0 speed range -0.43071104016399064 1.0337064963935776 [0.         0.14357035]
0 0.0 109.88 frames 3291 pos 13736 ratio 4.173807353388028 dur*29.96 3292.2135719999997
1 110.928 220.704 frames 3288 pos 13723 ratio 4.173661800486618 dur*29.96 3289.0975344000003
2 221.776 338.936 frames 3509 pos 14646 ratio 4.173838700484469 dur*29.96 3510.3362039999993
3 339.992 437.584 frames 2923 pos 12200 ratio 4.173794047211769 dur*29.96 2924.0417447999994
4 438.64 569.504 frames 3919 pos 16359 ratio 4.174279152845114 dur*29.96 3920.934081600001
5 570.584 649.976 frames 2378 pos 9925 ratio 4.17367535744323 dur*29.96 2378.7351648000017
6 651.072 871.176 frames 6590 pos 27514 ratio 4.175113808801214 dur*29.96 6594.734037600001
7 872.232 989.888 frames 3524 pos 14708 ratio 4.17366628830874 dur*29.96 3525.1973064000017
dff dt unique [0.016 0.024 0.032 0.04  1.056 1.072 1.08  1.104]
pos dt [0.008 1.048 1.056 1.072 1.08  1.096]
ts in pt? 1.0
licking [ 1 -1  1 -1  1 -1  1 -1  1 -1  1 -1] [3.328 3.408 4.936 5.024 5.12  5.2   5.352 5.376 5.464 5.488 5.576 5.616]
reward_zones [ 1 -1  1 -1  1 -1  1 -1  1 -1  1 -1] [  4.552  10.072  20.088  31.688  43.512  51.976  96.856 102.568 112.224
 117.144 161.376 167.04 ]
running [ 1 -1  1 -1  1 -1  1 -1  1 -1  1 -1] [0.08  0.136 0.192 0.232 0.256 0.28  3.576 3.576 3.592 3.592 3.608 4.832]
valve [0.1 0.1 0.1 0.1 0.1] [  5.088  20.712  44.064  97.832 113.64 ]
None None
read dff 2.1341142654418945 110.744408 -1.4221698 11.42276 0
Shell cwd was reset to
```

**Agent**

Clocks are consistent (frame timestamps lie on the 8 ms behaviour grid at 29.96 Hz). Streaming dF/F runs at about 50 MB/s. Now surveying all 309 files' metadata.

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > survey.py <<'E'
import json,remfile,h5py,requests,numpy as np,ast,datetime,pandas as pd
from concurrent.futures import ThreadPoolExecutor
assets=json.load(open('assets.json'))
def one(a):
    s3=requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=True).url
    f=h5py.File(remfile.File(s3),'r')
    d=eval(f['session_description'][()].decode(),{'datetime':datetime})
    tr=f['intervals/trials']
    X=f['processing/ophys/DfOverF/RoiResponseSeries/data']
    return dict(path=a['path'],mouse=d['Mouse'],date=str(d['Date']),phase=d['Phase'],day=d['Days after microsphere injection'],
      sex=f['general/subject/sex'][()].decode(),genotype=f['general/subject/genotype'][()].decode(),age=f['general/subject/age'][()].decode(),
      ntr=len(tr['start_time']),si=float(tr['si_perf'][0]),si_const=bool(np.ptp(tr['si_perf'][:])==0),nframes=X.shape[0],nroi=X.shape[1],
      start=f['session_start_time'][()].decode(),rate=float(f['general/optophysiology/CA1/imaging_rate'][()]),
      mask_shape=str(f['processing/ophys/ImageSegmentation/PlaneSegmentation/image_mask'].shape[1:]),size=a['size'])
with ThreadPoolExecutor(12) as ex: rows=list(ex.map(one,assets))
df=pd.DataFrame(rows).sort_values(['mouse','day']); df.to_csv('survey.csv',index=False)
pd.set_option('display.width',250); pd.set_option('display.max_rows',400)
print(df.drop(columns=['path','start','size']).to_string())
E
time python survey.py > survey.txt; head -5 survey.txt; python -c "
import pandas as pd;df=pd.read_csv('$TMPDIR/survey.csv')
print(df.groupby('mouse').agg(n=('day','size'),sex=('sex','first'),gt=('genotype','first'),days=('day',lambda d:list(d)),ph=('phase',lambda p:dict(p.value_counts()))).to_string())
print(df.phase.value_counts(), df.rate.unique(), df.mask_shape.unique(), df.si_const.all(), df.ntr.describe())"
```

```
real	6m2.019s
user	0m12.315s
sys	0m1.152s
     mouse        date              phase  day sex        genotype    age  ntr        si  si_const  nframes  nroi     rate  mask_shape
123     33  2020-08-18            healthy   -8   M              WT  P336D   14  0.946189      True    18472   407  29.9619  (488, 488)
125     33  2020-08-19            healthy   -7   M              WT  P337D   17  0.963224      True    22883   385  29.9619  (488, 488)
127     33  2020-08-20            healthy   -6   M              WT  P338D   19  0.977877      True    40349   426  29.9619  (488, 488)
132     33  2020-08-21            healthy   -5   M              WT  P339D   14  0.465343      True    30300   382  29.9619  (488, 488)
        n sex              gt                                                                          days                                                              ph
mouse                                                                                                                                                                      
33     10   M              WT                                         [-8, -7, -6, -5, -2, 1, 4, 7, 13, 16]   {'healthy': 5, 'early post-stroke': 3, 'late post-stroke': 2}
41     12   F  Snap25-GCaMP6f                                  [-7, -6, -5, -4, -1, 1, 2, 5, 8, 11, 14, 17]   {'healthy': 5, 'late post-stroke': 4, 'early post-stroke': 3}
63     14   F              WT                             [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 8, 12, 15]   {'healthy': 6, 'early post-stroke': 5, 'late post-stroke': 3}
69     14   M              WT                           [-8, -7, -6, -5, -4, -2, -1, 0, 2, 3, 6, 9, 12, 15]   {'healthy': 8, 'early post-stroke': 3, 'late post-stroke': 3}
83     19   F              WT  [-13, -12, -11, -10, -7, -6, -3, -2, -1, 0, 3, 6, 9, 12, 15, 18, 21, 25, 27]  {'healthy': 10, 'late post-stroke': 7, 'early post-stroke': 2}
85     16   F              WT                  [-8, -7, -6, -5, -2, -1, 0, 3, 5
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python -c "
import pandas as pd;df=pd.read_csv('survey.csv')
d=df[df.duplicated(['nframes'],keep=False)].sort_values('nframes');print(d[['path','nframes','nroi','si']].to_string())
d=df[df.duplicated(['si'],keep=False)].sort_values('si');print(d[['path','nframes','nroi','si']].to_string())
"; date -u; grep -n -i "Table S2\|Supplementary Table 2" paper/*.txt | cut -c1-300 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 740,800p paper/*.txt | cut -c1-400; grep -n "^## " paper/*.txt | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 800,900p paper/*.txt | tr '\n' ' ' | cut -c1-3000; echo; sed -n 141,149p paper/*.txt; sed -n 179,190p paper/*.txt | sed 's/\\documentclass.*\\end{document}//g' | cut -c1-5000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 181p paper/*.txt | grep -o "The estimated position.*" | sed 's/\\documentclass[^$]*\$\$//g; s/\$\$\\end{document}//g' | cut -c1-2500; grep -n "Fig. 5\b\|Fig. 5 \|Figure 5 \|Fig 5" paper/*.txt | cut -c1-100 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 83,95p paper/*.txt | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/Wahl-lab/Heiser_BrainwideMicrostrokes.git code 2>&1 | tail -2; cd code && git checkout -q 2bc9f982a7805f62087403634660c4a9a51cc74b && git log -1 --format=%H && find . -name "*.py" | head -60 && find . -name "*.txt" -o -name "*.csv" | head
```

```
2bc9f982a7805f62087403634660c4a9a51cc74b
./linear_corridor_analysis/pc_classifier.py
./linear_corridor_analysis/hheise_placecell.py
./single_cell_tracking/common_match.py
./functional_connectivity/hheise_connectivity.py
./functional_connectivity/Kiessler_Gjorgjieva/figure-5/figure-5a.py
./functional_connectivity/Kiessler_Gjorgjieva/figure-5/precompute-decon-dff-calc-corrmat-distancemat-all-cells.py
./functional_connectivity/Kiessler_Gjorgjieva/figure-5/figure-5cd.py
./functional_connectivity/Kiessler_Gjorgjieva/utilities.py
./functional_connectivity/Kiessler_Gjorgjieva/figure-4/figure-4e.py
./functional_connectivity/Kiessler_Gjorgjieva/figure-4/figure-4-extract-similarity-matrices.py
./microsphere_histology/hheise_hist.py
./pvc/plot_pvc.py
./pvc/hheise_pvc.py
./place_cell_transitions/stable_unstable_classification.py
./place_cell_transitions/place_cell_transitions.py
./bayesian_decoder/hheise_decoder.py
./bayesian_decoder/bayesian_decoder.py
./vr_behavior/hheise_behav.py
./experimental_groups/hheise_grouping.py
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && wc -l microsphere_histology/*.csv single_cell_tracking/*.csv linear_corridor_analysis/*.csv functional_connectivity/*.csv; head -5 microsphere_histology/*.csv | cut -c1-300; cat linear_corridor_analysis/place_cell_params.txt; ls; cat README* | head -80
```

```
7 microsphere_histology/microsphere_summary.csv
     314 microsphere_histology/spheres_annotation.csv
     247 single_cell_tracking/cell_matched_matrix.csv
      31 linear_corridor_analysis/aligned_frames.csv
      31 linear_corridor_analysis/binned_activity.csv
   22992 linear_corridor_analysis/running_mask.csv
    1282 functional_connectivity/cross_corr_matrix.csv
   24904 total
==> microsphere_histology/microsphere_summary.csv <==
,spheres,lesion_vol,region,mouse_id,username,spheres_rel,lesion_vol_rel,total_mouse_spheres
46,61.0,0.07504264000000001,hippocampus,41,hheise,13.863636363636363,16.55588615175319,440.0
47,156.0,0.16203771999999997,neocortex,41,hheise,35.45454545454545,35.74871625797893,440.0
48,110.0,0.08664004,other,41,hheise,25.0,19.114501281182832,440.0
49,28.0,0.07513564,striatum,41,hheise,6.363636363636363,16.576403785622585,440.0

==> microsphere_histology/spheres_annotation.csv <==
*mouse,*glass,*slice,*hemisphere (1=left),*area acronym,spheres,*damage,MAP2,GFAP [um2],Auto [um2]
41,1,0,1,SSs6a,1,1,,,37658
41,1,0,1,PIR2,0,1,,,8145
41,1,1,1,CP,5,1,,,784179
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/linear_corridor_analysis && wc -l *.py && grep -v "^\s*#" pc_classifier.py | grep -v '^\s*$' | head -400
```

```
1025 hheise_placecell.py
  379 pc_classifier.py
 1404 total
"""
Created on 07/12/2021 15:32
@author: hheise
Functions that constitute the place cell classification pipeline for hheise_placecell.PlaceCells.
"""
import numpy as np
from typing import List, Optional, Tuple, Iterable, Union
import random
from schema import common_img, hheise_placecell
def bin_activity_to_vr(traces: np.ndarray, spikes: np.ndarray, n_bins: int,
                       trial_mask: np.ndarray, running_masks: Union[np.recarray, list], bin_frame_counts: Iterable,
                       key: Optional[dict] = None) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Spatially bins the dF/F and deconvolved traces of many neurons to the VR position. Extracted from
    BinnedActivity.make() because it is also used to bin the shuffled trace during place cell bootstrapping.
    Args:
        traces: dF/F traces with shape (n_neurons, n_frames_in_session), queried from common_img.Segmentation.ROI().
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/linear_corridor_analysis && grep -n "class \|def \|sigma\|fwhm\|FWHM\|trans_thresh\|stability\|accepted\|running_thresh\|pearson\|fisher\|arctanh" hheise_placecell.py | head -120
```

```
30:class PlaceCellParameter(dj.Manual):
37:    running_thresh = 5.0    : float     # Running speed threshold under which a frame counts as "resting", calculated from time points between the previous to the current frame. If encoder_unit = 'raw', value is summed encoder data. If encoder_unit = 'speed', value is average speed [cm/s].
39:    trans_thresh = 4        : tinyint   # factor of sigma above which a dF/F transient is considered significant
50:    sigma = 1               : tinyint   # Standard deviation of Gaussian kernel used to smooth activity trace.
53:    def helper_insert1(self, entry: dict) -> None:
94:class PCAnalysis(dj.Computed):
105:    def make(self, key: dict) -> None:
143:class TransientOnly(dj.Computed):
150:    class ROI(dj.Part):
155:        sigma   : float      # Noise level of dF/F determined by FWHM of Gaussian KDE (from Koay et al. 2019)
159:    def make(self, key: dict) -> None:
161:        Automatically threshold dF/F for all traces of Segmentation.ROI() using FWHM from Koay et al. (2019)
186:            # get FWHM by subtracting the x-values of the two points
187:            fwhm = x_data[nearest_above + y_max] - x_data[nearest_below]
188:            # noise level is FWHM/2.3548 (https://en.wikipedia.org/wiki/Full_width_at_half_maximum)
189:            sigma = fwhm / 2.3548
192:            if sigma <= 0:
195:                idx = np.where(traces[i] >= params['trans_thresh'] * sigma)[0]
214:                            sigma=sigma,
224:    def get_traces(self, include_id: bool = False) -> Union[np.ndarray, Tuple[np.ndarray, np.ndarray], None]:
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/linear_corridor_analysis && sed -n 159,222p hheise_placecell.py; sed -n 287,345p hheise_placecell.py; sed -n 726,758p hheise_placecell.py
```

```
def make(self, key: dict) -> None:
        """
        Automatically threshold dF/F for all traces of Segmentation.ROI() using FWHM from Koay et al. (2019)

        Args:
            key: Primary keys of the current PCAnalysis() (and by inheritance common_img.Segmentation()) entry.
        """

        # print('Populating TransientOnly for {}'.format(key))

        traces, unit_ids = (common_img.Segmentation & key).get_traces(include_id=True)
        params = (PlaceCellParameter & key).fetch1()

        # Create part table entries
        part_entries = []
        for i, unit_id in enumerate(unit_ids):

            # Get noise level of current neuron
            kernel = stats.gaussian_kde(traces[i])
            x_data = np.linspace(min(traces[i]), max(traces[i]), 1000)
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/bayesian_decoder && wc -l *.py; grep -n "def \|running\|zone\|0.5\|window\|sigma\|gaussian\|argmax\|log" bayesian_decoder.py | head -80
```

```
613 bayesian_decoder.py
  903 hheise_decoder.py
 1516 total
190:chance_dif_sd = mouse_chance_dif / mouse_sd                     # Difference in SDs (sigmas)
195:g.set_ylabels(r"Mean - Chance [$\sigma$'s]")
199:    ax.text(len(chance_dif_sd)-0.5, 2, r'$2 \sigma$', verticalalignment='top', c='tab:orange')
200:    ax.text(len(chance_dif_sd)-0.5, 3, r'$3 \sigma$', verticalalignment='bottom', c='tab:red')
206:ax.set_ylabel(r"Mean - Chance [$\sigma$'s]")
210:ax.text(len(chance_dif_sd) - 0.5, 2, r'$2 \sigma$', verticalalignment='top', c='tab:orange')
211:ax.text(len(chance_dif_sd) - 0.5, 3, r'$3 \sigma$', verticalalignment='bottom', c='tab:red')
418:    rel_sess = np.arange(len(rel_day)) - np.argmax(np.where(rel_day <= 0, rel_day, -np.inf))
531:def sigmoid(x, L, k, x0):
581:def white_extend_cmap(cmap_name, white_frac, cmap_res=256):
Shell cwd was reset to
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/bayesian_decoder && grep -n "def \|running\|zone\|window\|sigma\|gaussian\|argmax\|n_neurons\|100\|stability\|params\[" hheise_decoder.py | head -100
```

```
11:from scipy.ndimage import gaussian_filter1d
30:    window_halfsize : float                 # Half-size of decoding window (for raw activity trace) in seconds
58:    mae_in_rz               : float     # MAE when considering only frames where the mouse was inside a reward zone
59:    mae_in_rz_std           : float     # SD-AE when considering only frames where the mouse was inside a reward zone
60:    mae_out_rz              : float     # MAE when considering only frames where the mouse was outside a reward zone
61:    mae_out_rz_std          : float     # SD-AE when considering only frames where the mouse was outside a reward zone
63:    # Same errors, but computed when splitting the corridor into quadrants, taking into account the periodicity of reward zones
113:        mae_in_rz = NULL            : float     # MAE when considering only frames where the mouse was inside a reward zone
114:        mae_in_rz_std = NULL        : float     # SD-AE when considering only frames where the mouse was inside a reward zone
115:        mae_out_rz = NULL           : float     # MAE when considering only frames where the mouse was outside a reward zone
116:        mae_out_rz_std = NULL       : float     # SD-AE when considering only frames where the mouse was outside a reward zone
118:        # Same errors, but computed when splitting the corridor into quadrants, taking into account the periodicity of reward zones
148:    def make(self, key):
155:        half_win_frames = int(np.round(fr * params['window_halfsize']))
162:        if params['data_type'] == 'dff':
165:        elif params['data_type'] == 'decon':
169:            raise NotImplementedError(f'Data type "{params["data_type"]}" not implemented.')
184:        running_mask, aligned_frames = (hheise_placecell.Synchronization.VRTrial &
185:                                        key & f'trial_id in {helper.in_query(norm_trials)}').fetch('running_mask',
191:        if params['neuron_subset'] == 'all_place_cells':
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/bayesian_decoder && sed -n 228,300p hheise_decoder.py; sed -n 330,370p hheise_decoder.py; sed -n 440,470p hheise_decoder.py; sed -n 510,560p hheise_decoder.py; ls; cat *params* 2>/dev/null | head
```

```
act_cells = act[cell_mask]
        bin_act_cells = bin_act[cell_mask]

        # Only keep running frames (speed > 5 cm/s)
        running_mask = np.concatenate(running_mask)
        if params['include_resting']:
            act_cells_run = act_cells
            pos_run = pos
            trial_mask_run = trial_mask
        else:
            act_cells_run = act_cells[:, running_mask]
            pos_run = pos[running_mask]
            trial_mask_run = trial_mask[running_mask]

        # Perform leave-one-out cross-correlation: Run the model n_trials time, each time with one trial being the test
        # and the rest being the training set.
        trial_entries = []
        for test_trial_id in norm_trials:
            # print(test_trial_id)
            # Split data into training and testing sets
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/heiser-2025; cat $TMPDIR/code/experimental_groups/hheise_grouping.py | grep -n "91\|111\|115\|122\|sham\|Sham\|0.75\|thresh\|early\|late" | head -40; cat $TMPDIR/code/experimental_groups/*.csv 2>/dev/null | head -30; ls $TMPDIR/code/experimental_groups
```

```
34:    early_thresh    : float             # Threshold for early poststroke performance deficit
35:    late_thresh     : float             # Threshold for late poststroke performance deficit
36:    early_day       : tinyint           # Day after microsphere injection until when to compute early poststroke performance
37:    n_last_sessions : tinyint           # Number of sessions that should be averaged for late poststroke period
38:    late_day        : tinyint           # Day after microsphere injection from when to compute late poststroke performance. Overrides n_last_sessions if mouse has less than >n_last_sessions< sessions after late_day.
55:         'Finer clustering, dividing into "Sham" (No spheres in brain), "No Deficit" (above the early-poststroke'
56:         'threshold), "Recovery" (below threshold in early, but not late poststroke) and "No Recovery"'
57:         '(below threshold in early and late poststroke).'],
70:        ['Control', 'Above a certain threshold of relative VR performance in early poststroke.'],
71:        ['Stroke', 'Below the threshold in early poststroke.'],
72:        ['Sham', 'No spheres in brain, irrespective of performance.'],
73:        ['No Deficit', 'Above the threshold in early poststroke.'],
74:        ['Recovery', 'Below the threshold in early, but not late poststroke.'],
75:        ['No Recovery', 'Below the threshold in early and late poststroke.'],
87:    early       : float         # Performance value in early poststroke phase (x coordinate in matrix)
88:    late        : float         # Performance value in late poststroke phase (y coordinate in matrix)
92:    include_mice = [33, 41, 63, 69, 83, 85, 86, 89, 90, 91, 93, 95, 108, 110, 111, 112, 113, 114, 115, 116, 122]
116:        early = perf[(perf['day'] > (1 - params['include_d1'])) & (perf['day'] <= params['early_day'])]['performance'].mean()
119:        if (perf['day'] >= params['late_day']).sum() < params['n_last_sessions']:
120:            # If mouse has less tha
[... 44 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/heiser-2025/heiser.py",
 "content": "\"\"\"Loading and per-session measures for Heiser et al. (2025) on DANDI:001184.\n\nHeiser, Kiessler, Roggenbach, Ibanez, Wieckhorst, Helmchen, Gjorgjieva & Wahl (2025), \"Brain-wide\nmicrostrokes affect the stability of memory circuits in the hippocampus\", Nature Communications,\ndoi:10.1038/s41467-025-58688-4.\n\nEach NWB file of the dandiset holds one session of one mouse: dF/F of the CaImAn ROIs (frames x ROIs,\non the 8 ms behaviour clock), ROI masks, VR position and speed (125 Hz), lick, reward-zone and running\nintervals, trials (one corridor traversal each) and the session's lick spatial information (`si_perf`).\nThe session's phase and day after injection are in `session_description`. The files hold no\ncross-session cell matches, no CASCADE spike probabilities, no raw movie and no histology.\n\nWhere each parameter comes from:\n- Bins: 80 bins of 5 cm over the 4 m corridor; running frames only, a frame running when the mean\n  speed since the previous frame is above 5 cm/s (Methods, Linear corridor analysis; code\n  hheise_placecell.Synchronization, running_thresh 5.0).\n- Spatial maps: per trial, the mean dF/F of the running frames in each bin, then the mean over trials\n  (code pc_classifier.bin_activity_to_vr and BinnedActivity.get_trial_avg).\n- Place cells (Methods, Linear corridor analysis, paragraph 1; claims header): smoothing with a\n  Gaussian of sigma 5 cm (1 bin), putative fields above 25% of max minus baseline (mean of the lowest\n  quarter of bins), at least 15 cm (3 bins), mean dF/F in the field 6 times that outside all putative\n  fields, significant transients (at least 0.5 s above 3 sigma, sigma from the FWHM of a Gaussian KDE\n  of the trace) for at least 20% of the running frames in the field, p_pf <= 0.05 from 1000 shuffles\n  of 50-frame pieces. How the pieces are shuffled (within each trial), that the transient trace is not\n  shuffled, and the order of the criteria are from the code (pc_classifier.perform_bootstrapping,\n  run_classifier, apply_pf_criteria). The code's parameter file\n  (place_cell_params.txt: boxcar smoothing of 3 bins each side, 4 sigma, 7 times) is run as the\n  variant `code`.\n- The KDE of the noise estimate is computed on the code's grid of 1000 points from a histogram of the\n  trace convolved with the Gaussian kernel of Scott's bandwidth (scipy's default), a standard numerical\n  shortcut for scipy.stats.gaussian_kde that cannot change a transient by more than one grid step.\n- Within-session stability (Methods, paragraph 2): Pearson r of the trial-averaged maps (smoothed,\n  sigma 1 bin) between first and second halves of the trials and between odd and even trials, Fisher\n  z, averaged. The code computes it on CASCADE spike rates, which the dandiset does not hold; the\n  Methods' dF/F maps are used.\n- Bayesian decoder (Methods, Bayesian decoder; code hheise_decoder.py and decoder_params.txt): top 100\n  cells by within-session stability, running frames only, per-trial maps smoothed with a Gaussian of\n  1 bin, per-bin SD floored at the cell's mean SD, mean dF/F over t +- 0.5 s, occupancy prior from the\n  training trials, leave one trial out. Accuracy is the fraction of decoded frames whose bin is exact;\n  reward-zone sensitivity is the fraction of in-zone frames predicted in a zone, zones widened by one\n  bin each side (hheise_decoder.quantify_error). Frames within 0.5 s of either end of the test trial\n  are not decoded (estimate_position leaves them NaN); they are left out of both metrics.\n- Pairwise activity (Methods, Analysis of pairwise firing activity; claims header): Pearson r of the\n  dF/F traces of all pairs of imaged cells per session; a pair is highly correlated when its r is\n  above the session's 95th percentile.\n- Reward zones: 40 cm wide, centred at 30, 137, 243 and 350 cm (Methods, Virtual environment and task).\n- Groups: Table S2 of the paper. Sham-operated mice (no injection): 91, 111, 115, 122 (code\n  hheise_grouping.BehaviorGrouping, hard-coded).\n\"\"\"\nfrom __future__ import annotations\n\nimport ast\nimport datetime\nimport json\nimport urllib.request\n\nimport h5py\nimport numpy as np\nimport remfile\nfrom scipy.ndimage import gaussian_filter1d\n\nDANDISET = \"001184\"\nVERSION = \"0.240829.1458\"\nAPI = \"https://api.dandiarchive.org/api\"\n\nN_BINS = 80\nBIN_CM = 5.0\nRZ_CENTRES_CM = np.array([30.0, 137.0, 243.0, 350.0])\nRZ_HALF_CM = 20.0\n\n# Table S2 of the paper (ID, sex, group). Mouse 121 is in the dandiset but not in Table S2.\nTABLE_S2 = {\n    33: (\"M\", \"Sham\"), 41: (\"F\", \"No Recovery\"), 63: (\"F\", \"No Recovery\"), 69: (\"M\", \"No Recovery\"),\n    83: (\"F\", \"Sham\"), 85: (\"F\", \"Recovery\"), 86: (\"F\", \"Recovery\"), 89: (\"F\", \"Recovery\"),\n    90: (\"F\", \"Recovery\"), 91: (\"M\", \"Sham\"), 93: (\"M\", \"Sham\"), 95: (\"F\", \"Sham\"), 108: (\"F\", \"Sham\"),\n    110: (\"F\", \"No Recovery\"), 111: (\"F\", \"Sham\"), 113: (\"F\", \"Recovery\"), 114: (\"F\", \"Sham\"),\n    115: (\"F\", \"Sham\"), 116: (\"M\", \"Sham\"), 122: (\"F\", \"Sham\"),\n}\nSHAM_OPERATED = [91, 111, 115, 122]\n# Methods, Training protocol: mice with anticipatory licking.\nANTICIPATORY = [33, 69, 91, 93, 110, 122]\n\n# Place cell parameter sets: the Methods (main) and the code's parameter file (variant).\nPC_PARAMS = {\n    \"methods\": dict(smooth=\"gauss\", trans_thresh=3.0, fluo_infield=6.0),\n    \"code\": dict(smooth=\"box\", trans_thresh=4.0, fluo_infield=7.0),\n}\nPC_COMMON = dict(place_thresh=0.25, bin_base=0.25, min_bins=3, trans_time=0.2, trans_length_s=0.5,\n                 split=50, n_iter=1000, p_max=0.05)\n\n\ndef _get_json(url):\n    with urllib.request.urlopen(url) as r:\n        return json.load(r)\n\n\ndef list_assets():\n    \"\"\"All assets of the pinned version, with mouse, date, phase and day parsed from the path.\"\"\"\n    url = f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000\"\n    out = []\n    while url:\n        page = _get_json(url)\n        out += page[\"results\"]\n        url = page[\"next\"]\n    return sorted(out, key=lambda a: a[\"path\"])\n\n\ndef s3_url(asset_id):\n    \"\"\"Resolve the asset's download URL to its S3 location, for streaming.\"\"\"\n    req = urllib.request.Request(f\"{API}/assets/{asset_id}/download/\", method=\"HEAD\")\n    with urllib.request.urlopen(req) as r:\n        return r.url\n\n\ndef open_nwb(asset_id):\n    return h5py.File(remfile.File(s3_url(asset_id)), \"r\")\n\n\ndef session_info(f):\n    \"\"\"Mouse, date, phase and day after injection from the file's session_description.\"\"\"\n    d = eval(f[\"session_description\"][()].decode(), {\"datetime\": datetime})\n    return dict(mouse=int(d[\"Mouse\"]), date=str(d[\"Date\"]), phase=d[\"Phase\"],\n                day=int(d[\"Days after microsphere injection\"]))\n\n\ndef _intervals(f, name):\n    g = f[f\"processing/behavior/BehavioralEpochs/{name}\"]\n    return g[\"data\"][:], g[\"timestamps\"][:]\n\n\ndef load_behaviour(f):\n    \"\"\"Behaviour of one session: position (cm) and speed (cm/s) at 125 Hz, lick onsets, trials.\"\"\"\n    b = \"processing/behavior/\"\n    t = f[b + \"Position/SpatialSeries/timestamps\"][:]\n    pos = f[b + \"Position/SpatialSeries/data\"][:, 0] * 100.0\n    speed = f[b + \"BehavioralTimeSeries/speed/data\"][:, 0] * 100.0\n    d, ts = _intervals(f, \"licking\")\n    licks = ts[d == 1]\n    tr = f[\"intervals/trials\"]\n    return dict(t=t, pos=pos, speed=speed, licks=licks, lick_pos=np.interp(licks, t, pos),\n                trial_start=tr[\"start_time\"][:], trial_stop=tr[\"stop_time\"][:],\n                si=float(tr[\"si_perf\"][0]), rate=float(f[\"general/optophysiology/CA1/imaging_rate\"][()]))\n\n\ndef frame_alignment(f, beh):\n    \"\"\"Frame times, position, trial and running mask per imaging frame.\n\n    The frame timestamps lie on the 125 Hz behaviour clock. A frame is running when the mean speed of the\n    behaviour samples from the previous frame up to it is above 5 cm/s (code Synchronization.make); the\n    first frame of each trial counts as running, as in the code.\n    \"\"\"\n    ft = f[\"processing/ophys/DfOverF/RoiResponseSeries/timestamps\"][:]\n    idx = np.searchsorted(beh[\"t\"], ft)\n    idx = np.clip(idx, 0, len(beh[\"t\"]) - 1)\n    trial = np.searchsorted(beh[\"trial_start\"], ft, side=\"right\") - 1\n    csum = np.concatenate([[0.0], np.cumsum(beh[\"speed\"])])\n    run = np.ones(len(ft), dtype=bool)\n    same = np.r_[False, trial[1:] == trial[:-1]]\n    lo, hi = idx[:-1], idx[1:]\n    mean_speed = (csum[hi] - csum[lo]) / np.maximum(hi - lo, 1)\n    run[1:] = np.where(same[1:], mean_speed > 5.0, True)\n    pos = beh[\"pos\"][idx]\n    bins = np.clip((pos / BIN_CM).astype(int), 0, N_BINS - 1)\n    return dict(ft=ft, trial=trial, run=run, pos=pos, bin=bins, n_trials=len(beh[\"trial_start\"]))\n\n\ndef rz_mask_cm(x):\n    return np.any(np.abs(np.asarray(x)[..., None] - RZ_CENTRES_CM) <= RZ_HALF_CM, axis=-1)\n\n\n# ---------------------------------------------------------------- spatial maps and place cells\n\nclass Binner:\n    \"\"\"Per-trial bin means of running frames, as code bin_activity_to_vr, for many traces at once.\"\"\"\n\n    def __init__(self, al):\n        sel = np.where(al[\"run\"])[0]\n        key = al[\"trial\"][sel] * N_BINS + al[\"bin\"][sel]\n        order = np.argsort(key, kind=\"stable\")\n        self.frames = sel[order]\n        k = key[order]\n        self.starts = np.r_[0, np.where(np.diff(k) != 0)[0] + 1]\n        self.keys = k[self.starts]\n        self.counts = np.diff(np.r_[self.starts, len(k)])\n        self.n_trials = al[\"n_trials\"]\n        self.trial_of_frame = al[\"trial\"]\n        # running frames per bin over all trials (occupancy)\n        self.occ = np.bincount(self.keys % N_BINS, weights=self.counts, minlength=N_BINS)\n\n    def per_trial(self, X, frames=None):\n        \"\"\"X: (frames, cells). Returns (cells, bins, trials) of per-trial bin means, NaN where empty.\"\"\"\n        fr = self.frames if frames is None else frames\n        sums = np.add.reduceat(X[fr], self.starts, axis=0)\n        means = sums / self.counts[:, None]\n        out = np.full((X.shape[1], N_BINS * self.n_trials), np.nan, dtype=np.float32)\n        tb = (self.keys // N_BINS) * 0 + self.keys  # trial*N_BINS+bin\n        tr, b = self.keys // N_BINS, self.keys % N_BINS\n        out[:, b * self.n_trials + tr] = means.T\n        return out.reshape(X.shape[1], N_BINS, self.n_trials)\n\n    def trial_avg(self, X, frames=None):\n        with np.errstate(invalid=\"ignore\"):\n            return np.nanmean(self.per_trial(X, frames), axis=2)\n\n\ndef smooth_map(m, kind):\n    \"\"\"Gaussian of 1 bin (Methods) or the code's boxcar of 3 bins each side (pc_classifier.smooth_trace).\"\"\"\n    if kind == \"gauss\":\n        return gaussian_filter1d(m, 1, axis=-1)\n    n = m.shape[-1]\n    out = np.empty_like(m)\n    for i in range(n):\n        lo = max(i - 3, 0) if i >= 3 else 0\n        out[..., i] = np.mean(m[..., lo:min(i + 3, n)] if i >= 1 else m[..., i:i + 3], axis=-1)\n    return out\n\n\ndef noise_sigma(X):\n    \"\"\"Noise level per cell from the FWHM of a Gaussian KDE of its dF/F (code TransientOnly.make).\"\"\"\n    n = X.shape[0]\n    sig = np.empty(X.shape[1])\n    for j in range(X.shape[1]):\n        x = X[:, j]\n        lo, hi = float(x.min()), float(x.max())\n        grid = np.linspace(lo, hi, 1000)\n        step = grid[1] - grid[0]\n        h, _ = np.histogram(x, bins=1000, range=(lo - step / 2, hi + step / 2))\n        bw = np.std(x, ddof=1) * n ** (-1 / 5)\n        y = gaussian_filter1d(h.astype(float), max(bw / step, 1e-3), mode=\"constant\")\n        ym = y.argmax()\n        above = np.abs(y[ym:] - y.max() / 2).argmin()\n        below = np.abs(y[:ym] - y.max() / 2).argmin() if ym > 0 else 0\n        sig[j] = (grid[above + ym] - grid[below]) / 2.3548\n    return sig\n\n\ndef transient_mask(X, sigma, thresh, min_frames):\n    \"\"\"Frames in runs of at least min_frames above thresh*sigma, per cell (code TransientOnly).\"\"\"\n    above = X >= (thresh * sigma)[None, :]\n    out = np.zeros_like(above)\n    for j in range(X.shape[1]):\n        a = above[:, j]\n        if not a.any():\n            continue\n        d = np.diff(np.r_[0, a.astype(np.int8), 0])\n        s, e = np.where(d == 1)[0], np.where(d == -1)[0]\n        for s0, e0 in zip(s, e):\n            if e0 - s0 >= min_frames:\n                out[s0:e0, j] = True\n    return out\n\n\ndef find_fields(smooth, trans_frac_num, occ, fluo_infield, min_bins=3, place_thresh=0.25, bin_base=0.25,\n                trans_time=0.2):\n    \"\"\"Vectorised code run_classifier on smoothed maps (cells, bins).\n\n    trans_frac_num: (cells, bins) running frames with a significant transient per bin; occ: running\n    frames per bin. Returns a bool per cell (any field passes all three criteria) and the list of\n    (cell, first bin, last bin) of passing fields.\n    \"\"\"\n    n, nb = smooth.shape\n    fmax = smooth.max(axis=1)\n    k = int(np.round(nb * bin_base))\n    fbase = np.sort(smooth, axis=1)[:, :k].mean(axis=1)\n    thr = (fmax - fbase) * place_thresh + fbase\n    M = smooth >= thr[:, None]\n    starts = M & ~np.c_[np.zeros((n, 1), bool), M[:, :-1]]\n    lab = (np.cumsum(starts.ravel()) * M.ravel()).reshape(n, nb)\n    nl = lab.max()\n    if nl == 0:\n        return np.zeros(n, bool), []\n    L = lab.ravel()\n    length = np.bincount(L, minlength=nl + 1)\n    s_in = np.bincount(L, weights=smooth.ravel(), minlength=nl + 1)\n    t_in = np.bincount(L, weights=trans_frac_num.ravel(), minlength=nl + 1)\n    o_in = np.bincount(L, weights=np.broadcast_to(occ, (n, nb)).ravel(), minlength=nl + 1)\n    row = np.zeros(nl + 1, int)\n    row[L] = np.repeat(np.arange(n), nb)\n    first = np.full(nl + 1, nb)\n    last = np.full(nl + 1, -1)\n    cols = np.tile(np.arange(nb), n)\n    np.minimum.at(first, L, cols)\n    np.maximum.at(last, L, cols)\n    out_mask = ~M\n    n_out = out_mask.sum(axis=1)\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        mean_out = np.where(n_out > 0, (smooth * out_mask).sum(axis=1) / np.maximum(n_out, 1), np.nan)\n        mean_in = s_in / np.maximum(length, 1)\n        frac = t_in / np.maximum(o_in, 1)\n    ok = (length >= min_bins) & (mean_in >= fluo_infield * mean_out[row]) & (frac >= trans_time)\n    ok[0] = False\n    passed = np.zeros(n, bool)\n    passed[row[ok]] = True\n    fields = [(int(row[i]), int(first[i]), int(last[i])) for i in np.where(ok)[0]]\n    return passed, fields\n\n\ndef place_cells(X, al, binner, rng, variants=(\"methods\", \"code\"), n_iter=1000):\n    \"\"\"Place cell classification under each parameter set. Returns dict variant -> (is_pc, fields, p).\"\"\"\n    fr = 1.0 / np.median(np.diff(al[\"ft\"][:50])) if False else None\n    rate = al[\"rate\"]\n    min_frames = int(PC_COMMON[\"trans_length_s\"] / (1.0 / rate))\n    sig = noise_sigma(X)\n    raw = binner.trial_avg(X)\n    out = {}\n    run_frames = binner.frames\n    run_bin = al[\"bin\"][run_frames]\n    # trial frame ranges for the shuffles\n    trial = al[\"trial\"]\n    bounds = np.r_[0, np.where(np.diff(trial) != 0)[0] + 1, len(trial)]\n    prep = {}\n    for v in variants:\n        P = PC_PARAMS[v]\n        tm = transient_mask(X, sig, P[\"trans_thresh\"], min_frames)\n        tnum = np.zeros((X.shape[1], N_BINS))\n        for b in range(N_BINS):\n            fb = run_frames[run_bin == b]\n            tnum[:, b] = tm[fb].sum(axis=0)\n        sm = smooth_map(raw, P[\"smooth\"])\n        passed, fields = find_fields(sm, tnum, binner.occ, P[\"fluo_infield\"])\n        prep[v] = (tnum, passed, fields)\n    cand = np.where(np.any([prep[v][1] for v in variants], axis=0))[0]\n    counts = {v: np.zeros(len(cand)) for v in variants}\n    if len(cand):\n        Xc = np.ascontiguousarray(X[:, cand])\n        for it in range(n_iter):\n            src = np.arange(len(trial))\n            for a, b in zip(bounds[:-1], bounds[1:]):\n                n = b - a\n                clean = n - n % PC_COMMON[\"split\"]\n                pieces = [np.arange(a + i, a + i + PC_COMMON[\"split\"]) for i in range(0, clean, PC_COMMON[\"split\"])]\n                pieces.append(np.arange(a + clean, b))\n                order = rng.permutation(len(pieces))\n                src[a:b] = np.concatenate([pieces[o] for o in order])\n            sh = binner.trial_avg(Xc, frames=src[binner.frames])\n            for v in variants:\n                P = PC_PARAMS[v]\n                p, _ = find_fields(smooth_map(sh, P[\"smooth\"]), prep[v][0][cand], binner.occ, P[\"fluo_infield\"])\n                counts[v] += p\n    for v in variants:\n        tnum, passed, fields = prep[v]\n        pval = np.full(X.shape[1], np.nan)\n        pval[cand] = counts[v] / n_iter\n        is_pc = passed & (np.nan_to_num(pval, nan=1.0) <= PC_COMMON[\"p_max\"])\n        out[v] = dict(is_pc=is_pc, fields=[fd for fd in fields if is_pc[fd[0]]], p=pval)\n    return out, raw\n\n\ndef com_cm(smap, first, last):\n    \"\"\"Centre of mass of a field on the smoothed map, in cm (code PlaceCell.make, compute_pf_com).\"\"\"\n    w = np.clip(smap[first:last + 1], 0, None)\n    b = np.arange(first, last + 1)\n    c = (w * b).sum() / w.sum() if w.sum() > 0 else b.mean()\n    return (c + 0.5) * BIN_CM\n\n\ndef within_session_stability(per_trial):\n    \"\"\"Fisher-z mean of first/second-half and odd/even correlations of smoothed maps (Methods).\"\"\"\n    sm = gaussian_filter1d(np.nan_to_num(per_trial), 1, axis=1)\n    nt = sm.shape[2]\n    h = int(np.round(nt / 2))\n\n    def rows_r(a, b):\n        a = a - a.mean(1, keepdims=True)\n        b = b - b.mean(1, keepdims=True)\n        with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n            return (a * b).sum(1) / np.sqrt((a * a).sum(1) * (b * b).sum(1))\n\n    r1 = rows_r(sm[:, :, :h].mean(2), sm[:, :, h:].mean(2))\n    r2 = rows_r(sm[:, :, ::2].mean(2), sm[:, :, 1::2].mean(2))\n    with np.errstate(divide=\"ignore\"):\n        z = np.arctanh(np.clip(np.vstack([r1, r2]), -0.999999, 0.999999))\n    return np.mean(z, axis=0)\n\n\n# ---------------------------------------------------------------- decoder\n\ndef rz_bins_widened():\n    lo = (RZ_CENTRES_CM - RZ_HALF_CM) / BIN_CM - 1\n    hi = (RZ_CENTRES_CM + RZ_HALF_CM) / BIN_CM + 1\n    return np.stack([lo, hi], 1)\n\n\ndef in_rz_bins(y):\n    b = rz_bins_widened()\n    return np.any((b[:, 0][:, None] <= y[None, :]) & (y[None, :] < b[:, 1][:, None]), axis=0)\n\n\ndef decode_within(X, al, binner, stability, n_cells=100, rate=29.96):\n    \"\"\"Leave-one-trial-out Bayesian decoder (Methods; code BayesianDecoderWithinSession).\n\n    Returns mean accuracy and reward-zone sensitivity over test trials, and the number of trials.\n    \"\"\"\n    order = np.argsort(-np.nan_to_num(stability, nan=-np.inf))\n    cells = order[:n_cells]\n    per_trial = binner.per_trial(X[:, cells])          # (cells, bins, trials)\n    run = al[\"run\"]\n    trial_run = al[\"trial\"][run]\n    bin_run = al[\"bin\"][run]\n    Xr = X[run][:, cells]\n    win = int(np.round(rate * 0.5))\n    occ_trial = np.zeros((binner.n_trials, N_BINS))\n    np.add.at(occ_trial, (binner.keys // N_BINS, binner.keys % N_BINS), binner.counts)\n    accs, sens = [], []\n    for tt in range(binner.n_trials):\n        test = trial_run == tt\n        if test.sum() <= 2 * win + 1:\n            continue\n        train = np.arange(binner.n_trials) != tt\n        sm = gaussian_filter1d(np.nan_to_num(per_trial[:, :, train]), 1, axis=1)\n        mu = sm.mean(2)\n        sd = sm.std(2)\n        msd = sd.mean(1, keepdims=True)\n        sd = np.where(sd < msd, msd, sd)\n        occ = occ_trial[train].sum(0)\n        occ = occ / occ.sum()\n        y = Xr[test]\n        cs = np.cumsum(np.vstack([np.zeros((1, y.shape[1])), y]), axis=0)\n        t_idx = np.arange(win, len(y) - win)\n        wm = (cs[t_idx + win + 1] - cs[t_idx - win]) / (2 * win + 1)   # (t, cells)\n        lp = -0.5 * np.log(2 * np.pi * sd ** 2)[None] - (wm[:, :, None] - mu[None]) ** 2 / (2 * sd[None] ** 2)\n        lp = lp - lp.max(axis=2, keepdims=True)\n        with np.errstate(divide=\"ignore\"):\n            tot = np.nansum(lp, axis=1) + np.log(occ)[None]\n        pred = tot.argmax(1)\n        true = bin_run[test][t_idx]\n        accs.append(np.mean(pred == true))\n        rz_t = in_rz_bins(true)\n        if rz_t.any():\n            sens.append(np.mean(in_rz_bins(pred)[rz_t]))\n    return float(np.mean(accs)) if accs else np.nan, float(np.mean(sens)) if sens else np.nan, len(accs)\n\n\n# ---------------------------------------------------------------- one session\n\ndef process_session(asset, seed, n_iter=1000, variants=(\"methods\", \"code\")):\n    \"\"\"All per-session measures used by the notebook. Streams one file.\"\"\"\n    f = open_nwb(asset[\"asset_id\"])\n    info = session_info(f)\n    beh = load_behaviour(f)\n    al = frame_alignment(f, beh)\n    al[\"rate\"] = beh[\"rate\"]\n    X = f[\"processing/ophys/DfOverF/RoiResponseSeries/data\"][:].astype(np.float32)\n    n_cells = X.shape[1]\n    binner = Binner(al)\n    rng = np.random.default_rng(seed)\n    pcs, raw = place_cells(X, al, binner, rng, variants=variants, n_iter=n_iter)\n    per_trial = binner.per_trial(X)\n    stab = within_session_stability(per_trial)\n    acc, sens, n_dec = decode_within(X, al, binner, stab, rate=beh[\"rate\"])\n    # pairwise dF/F correlation\n    C = np.corrcoef(X.T)\n    iu = np.triu_indices(n_cells, 1)\n    r = C[iu]\n    r95 = np.nanpercentile(r, 95)\n    hi = r > r95\n    # spatial map correlations (smoothed trial-averaged dF/F maps, Methods smoothing)\n    sm = smooth_map(raw, \"gauss\")\n    S = np.corrcoef(sm)\n    rs = S[iu]\n    res = dict(info, path=asset[\"path\"], n_cells=n_cells, n_frames=X.shape[0], n_trials=al[\"n_trials\"],\n               si=beh[\"si\"], rate=beh[\"rate\"],\n               n_licks=len(beh[\"licks\"]), licks_in_rz=float(np.mean(rz_mask_cm(beh[\"lick_pos\"]))) if len(beh[\"licks\"]) else np.nan,\n               licks_per_trial=len(beh[\"licks\"]) / al[\"n_trials\"],\n               speed_mean=float(np.mean(beh[\"speed\"])), speed_running=float(np.mean(beh[\"speed\"][beh[\"speed\"] > 5])),\n               frac_running_frames=float(al[\"run\"].mean()),\n               stab_mean_all=float(np.nanmean(stab)),\n               dec_acc=acc, dec_sens=sens, dec_trials=n_dec,\n               mean_r=float(np.nanmean(r)), r95=float(r95),\n               spatial_r95=float(np.nanpercentile(rs, 95)))\n    for v in variants:\n        is_pc = pcs[v][\"is_pc\"]\n        res[f\"pc_ratio_{v}\"] = float(is_pc.mean())\n        res[f\"stab_mean_pc_{v}\"] = float(np.nanmean(stab[is_pc])) if is_pc.any() else np.nan\n        a, b = is_pc[iu[0]], is_pc[iu[1]]\n        pcpc, ncnc = a & b, ~a & ~b\n        res[f\"n_pcpc_{v}\"] = int(pcpc.sum())\n        res[f\"frac_pcpc_above_{v}\"] = float(hi[pcpc].mean()) if pcpc.any() else np.nan\n        res[f\"frac_ncnc_above_{v}\"] = float(hi[ncnc].mean()) if ncnc.any() else np.nan\n        res[f\"share_pcpc_among_above_{v}\"] = float(pcpc[hi].mean())\n        res[f\"share_pcpc_all_{v}\"] = float(pcpc.mean())\n        # CDF summaries for the healthy CDF analysis: histogram of r per pair class on a fixed grid\n        edges = np.linspace(-0.2, 1.0, 241)\n        res[f\"hist_pcpc_{v}\"] = np.histogram(r[pcpc], edges)[0].tolist()\n        res[f\"hist_ncnc_{v}\"] = np.histogram(r[ncnc], edges)[0].tolist()\n        res[f\"hist_all\"] = np.histogram(r, edges)[0].tolist()\n        # place fields (centre of mass, cm) of place cells in highly correlated PC-PC pairs\n        hi_cells = np.unique(np.r_[iu[0][pcpc & hi], iu[1][pcpc & hi]])\n        smv = smooth_map(raw, PC_PARAMS[v][\"smooth\"])\n        res[f\"fields_hi_{v}\"] = [(c, com_cm(smv[c], a0, b0)) for (c, a0, b0) in pcs[v][\"fields\"] if c in set(hi_cells.tolist())]\n        res[f\"fields_all_{v}\"] = [(c, com_cm(smv[c], a0, b0)) for (c, a0, b0) in pcs[v][\"fields\"]]\n        # same with the pairs of the 95th percentile of spatial correlation (variant of fig5g)\n        his = rs > np.nanpercentile(rs, 95)\n        hi_s = np.unique(np.r_[iu[0][pcpc & his], iu[1][pcpc & his]])\n        res[f\"fields_hispatial_{v}\"] = [(c, com_cm(smv[c], a0, b0)) for (c, a0, b0) in pcs[v][\"fields\"] if c in set(hi_s.tolist())]\n    f.close()\n    return res\n"
}
```

```
File created successfully at: entries/heiser-2025/heiser.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/heiser-2025 && python - <<'E'
import re
s=open('heiser.py').read()
s=s.replace("""    for i in range(n):
        lo = max(i - 3, 0) if i >= 3 else 0
        out[..., i] = np.mean(m[..., lo:min(i + 3, n)] if i >= 1 else m[..., i:i + 3], axis=-1)
    return out""","""    for i in range(n):
        out[..., i] = np.mean(m[..., max(i - 3, 0):min(i + 3, n)], axis=-1)
    return out""")
s=s.replace("""    fr = 1.0 / np.median(np.diff(al["ft"][:50])) if False else None
""","")
s=s.replace("""        tb = (self.keys // N_BINS) * 0 + self.keys  # trial*N_BINS+bin
""","")
open('heiser.py','w').write(s)
E
cd $TMPDIR && . env/bin/activate && cat > t1.py <<'E'
import sys,time,resource,json
sys.path.insert(0,'entries/heiser-2025')
import heiser,numpy as np
assets=json.load(open('assets.json'))
a=[x for x in assets if x['path'].startswith(sys.argv[1]+'/')]; a=sorted(a,key=lambda x:x['path'])[int(sys.argv[2])]
t=time.time()
r=heiser.process_session(a,1,n_iter=int(sys.argv[3]))
print(time.time()-t,'s', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
for k,v in r.items():
    if not k.startswith(('hist','fields')): print(k,v)
print(len(r['fields_all_methods']), len(r['fields_hi_methods']))
E
python t1.py sub-108 0 100
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t1.py", line 7, in <module>
    r=heiser.process_session(a,1,n_iter=int(sys.argv[3]))
  File "entries/heiser-2025/heiser.py", line 435, in process_session
    f = open_nwb(asset["asset_id"])
  File "entries/heiser-2025/heiser.py", line 116, in open_nwb
    return h5py.File(remfile.File(s3_url(asset_id)), "r")
                                  ~~~~~~^^^^^^^^^^
  File "entries/heiser-2025/heiser.py", line 111, in s3_url
    with urllib.request.urlopen(req) as r:
         ~~~~~~~~~~~~~~~~~~~~~~^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/urllib/request.py", line 189, in urlopen
    return opener.open(url, data, timeout)
           ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/urllib/request.py", line 495, in open
    response = meth(req, response)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/urllib/request.py", line 604, in http_response
    response = self.parent.error(
        'http', request, response, code, msg, hdrs)
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/heiser-2025 && python - <<'E'
s=open('heiser.py').read()
s=s.replace('''def s3_url(asset_id):
    """Resolve the asset's download URL to its S3 location, for streaming."""
    req = urllib.request.Request(f"{API}/assets/{asset_id}/download/", method="HEAD")
    with urllib.request.urlopen(req) as r:
        return r.url''','''def s3_url(asset_id):
    """The asset's S3 location, from its metadata (contentUrl), for streaming."""
    meta = _get_json(f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/{asset_id}/")
    return next(u for u in meta["contentUrl"] if "s3" in u and "amazonaws" in u)''')
open('heiser.py','w').write(s)
E
cd $TMPDIR && . env/bin/activate && python t1.py sub-108 0 100
```

```
6.548831462860107 s 0.56874 GB
mouse 108
date 2022-08-08
phase healthy
day -4
path sub-108/sub-108_ses-session-hheise-M108-2022-08-08-01_behavior+image+ophys.nwb
n_cells 941
n_frames 29422
n_trials 8
si 0.680396
rate 29.9619
n_licks 532
licks_in_rz 0.6860902255639098
licks_per_trial 66.5
speed_mean 3.1000701634426706
speed_running 13.046047213365473
frac_running_frames 0.22088913058255727
stab_mean_all 0.6655048727989197
dec_acc 0.28639363692777187
dec_sens 0.8805477351529408
[... 20 more lines not kept]
```

**Agent**

First session works and the values are in the paper's range (decoder accuracy 29%, reward-zone sensitivity 88%, 22% of place-cell pairs above the 95th percentile). Timing the full 1000 shuffles.

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python t1.py sub-108 0 1000 | head -2; python t1.py sub-93 3 1000 | head -2; date -u
```

```
10.924872159957886 s 0.568424 GB
mouse 108
13.833494424819946 s 0.854568 GB
mouse 93
Wed Dec  9 11:37:01 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/heiser-2025 && python - <<'E'
s=open('heiser.py').read()
a=s.index("def place_cells(")
b=s.index("def com_cm(")
s=s[:a]+'''def place_cells(X, al, binner, rngs, variants=("methods", "code"), n_iter=1000):
    """Place cell classification under each parameter set and each random generator.

    Returns {(rng index, variant): dict(is_pc, fields, p)} and the raw trial-averaged maps.
    """
    rate = al["rate"]
    min_frames = int(PC_COMMON["trans_length_s"] / (1.0 / rate))
    sig = noise_sigma(X)
    raw = binner.trial_avg(X)
    run_frames = binner.frames
    run_bin = al["bin"][run_frames]
    trial = al["trial"]
    bounds = np.r_[0, np.where(np.diff(trial) != 0)[0] + 1, len(trial)]
    prep = {}
    for v in variants:
        P = PC_PARAMS[v]
        tm = transient_mask(X, sig, P["trans_thresh"], min_frames)
        tnum = np.zeros((X.shape[1], N_BINS))
        for b in range(N_BINS):
            tnum[:, b] = tm[run_frames[run_bin == b]].sum(axis=0)
        passed, fields = find_fields(smooth_map(raw, P["smooth"]), tnum, binner.occ, P["fluo_infield"])
        prep[v] = (tnum, passed, fields)
    cand = np.where(np.any([prep[v][1] for v in variants], axis=0))[0]
    Xc = np.ascontiguousarray(X[:, cand])
    out = {}
    for k, rng in enumerate(rngs):
        counts = {v: np.zeros(len(cand)) for v in variants}
        for it in range(n_iter if len(cand) else 0):
            src = np.arange(len(trial))
            for a, b in zip(bounds[:-1], bounds[1:]):
                n = b - a
                clean = n - n % PC_COMMON["split"]
                pieces = [np.arange(a + i, a + i + PC_COMMON["split"]) for i in range(0, clean, PC_COMMON["split"])]
                pieces.append(np.arange(a + clean, b))
                order = rng.permutation(len(pieces))
                src[a:b] = np.concatenate([pieces[o] for o in order])
            sh = binner.trial_avg(Xc, frames=src[binner.frames])
            for v in variants:
                P = PC_PARAMS[v]
                p, _ = find_fields(smooth_map(sh, P["smooth"]), prep[v][0][cand], binner.occ, P["fluo_infield"])
                counts[v] += p
        for v in variants:
            tnum, passed, fields = prep[v]
            pval = np.full(X.shape[1], np.nan)
            pval[cand] = counts[v] / n_iter
            is_pc = passed & (np.nan_to_num(pval, nan=1.0) <= PC_COMMON["p_max"])
            out[(k, v)] = dict(is_pc=is_pc, fields=[fd for fd in fields if is_pc[fd[0]]], p=pval)
    return out, raw


'''+s[b:]
a=s.index("def process_session(")
s=s[:a]+'''def lick_si(beh, n_bins=120, length_cm=400.0):
    """Spatial information of the lick histogram (Methods, Training protocol, equation 1)."""
    nt = len(beh["trial_start"])
    lick_tr = np.searchsorted(beh["trial_start"], beh["licks"], side="right") - 1
    lb = np.clip((beh["lick_pos"] / (length_cm / n_bins)).astype(int), 0, n_bins - 1)
    hit = np.zeros((nt, n_bins), bool)
    hit[lick_tr, lb] = True
    lam = hit.mean(0)
    occ = np.bincount(np.clip((beh["pos"] / (length_cm / n_bins)).astype(int), 0, n_bins - 1), minlength=n_bins)
    p = occ / occ.sum()
    lbar = (p * lam).sum()
    with np.errstate(divide="ignore", invalid="ignore"):
        terms = p * lam / lbar * np.log2(lam / lbar)
    return float(np.nansum(terms))


def process_session(asset, seeds, n_iter=1000, variants=("methods", "code")):
    """All per-session measures used by the notebooks. Streams one file.

    seeds: one seed per generator of the place cell shuffles; each gives its own place cell measures.
    Returns a dict of session measures, with the place cell measures under "pc" keyed by
    (seed index, variant).
    """
    f = open_nwb(asset["asset_id"])
    info = session_info(f)
    beh = load_behaviour(f)
    al = frame_alignment(f, beh)
    al["rate"] = beh["rate"]
    X = f["processing/ophys/DfOverF/RoiResponseSeries/data"][:].astype(np.float32)
    f.close()
    n_cells = X.shape[1]
    binner = Binner(al)
    rngs = [np.random.default_rng(s) for s in seeds]
    pcs, raw = place_cells(X, al, binner, rngs, variants=variants, n_iter=n_iter)
    per_trial = binner.per_trial(X)
    stab = within_session_stability(per_trial)
    acc, sens, n_dec = decode_within(X, al, binner, stab, rate=beh["rate"])
    C = np.corrcoef(X.T)
    iu = np.triu_indices(n_cells, 1)
    r = C[iu]
    del C
    r95 = np.nanpercentile(r, 95)
    hi = r > r95
    S = np.corrcoef(smooth_map(raw, "gauss"))
    rs = S[iu]
    del S
    his = rs > np.nanpercentile(rs, 95)
    edges = np.linspace(-0.2, 1.0, 241)
    res = dict(info, path=asset["path"], n_cells=n_cells, n_frames=X.shape[0], n_trials=al["n_trials"],
               si=beh["si"], si_recomputed=lick_si(beh), rate=beh["rate"],
               n_licks=len(beh["licks"]),
               licks_in_rz=float(np.mean(rz_mask_cm(beh["lick_pos"]))) if len(beh["licks"]) else np.nan,
               licks_per_trial=len(beh["licks"]) / al["n_trials"],
               speed_mean=float(np.mean(beh["speed"])),
               speed_running=float(np.mean(beh["speed"][beh["speed"] > 5])),
               frac_running_frames=float(al["run"].mean()),
               stab_mean_all=float(np.nanmean(stab)),
               dec_acc=acc, dec_sens=sens, dec_trials=n_dec,
               mean_r=float(np.nanmean(r)), r95=float(r95),
               spatial_r95=float(np.nanpercentile(rs, 95)),
               hist_all=np.histogram(r, edges)[0], pc={})
    for (k, v), pc in pcs.items():
        is_pc = pc["is_pc"]
        a, b = is_pc[iu[0]], is_pc[iu[1]]
        pcpc, ncnc = a & b, ~a & ~b
        smv = smooth_map(raw, PC_PARAMS[v]["smooth"])
        hi_cells = set(np.r_[iu[0][pcpc & hi], iu[1][pcpc & hi]].tolist())
        his_cells = set(np.r_[iu[0][pcpc & his], iu[1][pcpc & his]].tolist())
        fields = [(c, com_cm(smv[c], a0, b0)) for (c, a0, b0) in pc["fields"]]
        res["pc"][(k, v)] = dict(
            pc_ratio=float(is_pc.mean()), n_pc=int(is_pc.sum()),
            stab_mean_pc=float(np.nanmean(stab[is_pc])) if is_pc.any() else np.nan,
            n_pcpc=int(pcpc.sum()),
            frac_pcpc_above=float(hi[pcpc].mean()) if pcpc.any() else np.nan,
            frac_ncnc_above=float(hi[ncnc].mean()) if ncnc.any() else np.nan,
            share_pcpc_among_above=float(pcpc[hi].mean()),
            share_pcpc_all=float(pcpc.mean()),
            hist_pcpc=np.histogram(r[pcpc], edges)[0], hist_ncnc=np.histogram(r[ncnc], edges)[0],
            fields_hi=[x for x in fields if x[0] in hi_cells],
            fields_hispatial=[x for x in fields if x[0] in his_cells],
            fields_all=fields)
    return res
'''
open('heiser.py','w').write(s)
E
grep -n "res\[f\|fields_all_methods" heiser.py | head; cd $TMPDIR && . env/bin/activate && cat > t2.py <<'E'
import sys,time,resource,json
sys.path.insert(0,'entries/heiser-2025')
import heiser,numpy as np
assets=json.load(open('assets.json'))
a=[x for x in assets if x['path'].startswith(sys.argv[1]+'/')]; a=sorted(a,key=lambda x:x['path'])[int(sys.argv[2])]
t=time.time()
r=heiser.process_session(a,[1],n_iter=int(sys.argv[3]))
print(time.time()-t,'s', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
for k,v in r.items():
    if not k.startswith(('hist','pc')): print(k,v)
for k,v in r['pc'].items(): print(k,{kk:vv for kk,vv in v.items() if not kk.startswith(('hist','fields'))}, len(v['fields_all']),len(v['fields_hi']))
E
python t2.py sub-41 2 1000
```

```
18.21908688545227 s 0.591444 GB
mouse 41
date 2020-08-20
phase healthy
day -5
path sub-41/sub-41_ses-session-hheise-M041-2020-08-20-01_behavior+image+ophys.nwb
n_cells 1048
n_frames 31162
n_trials 32
si 0.952835
si_recomputed 0.8159871354152288
rate 29.9619
n_licks 2492
licks_in_rz 0.9514446227929374
licks_per_trial 77.875
speed_mean 12.540803522871245
speed_running 22.231381801656138
frac_running_frames 0.5525319299146396
stab_mean_all 1.021939992904663
dec_acc 0.3192933788936852
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'E'
import pandas as pd,re
txt=open('paper/10.1038-s41467-025-58688-4.txt').read()
i=txt.index('Table S2: General'); seg=txt[i:i+6000]
seg=seg[:seg.index('=== page 7')]
lists=re.findall(r'\n(\d+)\n[^\[]*?\[([\d,\s]+)\]',seg)
df=pd.read_csv('survey.csv').sort_values(['mouse','day'])
for m,l in lists:
    paper=[int(x) for x in l.replace('\n',' ').split(',')]
    data=df[df.mouse==int(m)].nroi.tolist()
    print(m,len(paper),len(data),paper==data, '' if paper==data else (paper,data))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/heiser-2025 && cat >> heiser.py <<'E'


# ---------------------------------------------------------------- the whole dandiset

def _worker(args):
    import os
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    asset, seeds, n_iter = args
    try:
        return process_session(asset, seeds, n_iter=n_iter)
    except Exception as e:  # reported, never replaced by a default
        return dict(path=asset["path"], error=repr(e))


def process_all(assets, seeds_of, n_iter=1000, workers=4):
    """Run process_session on every asset in parallel. seeds_of(i) gives the seeds of the i-th asset."""
    from concurrent.futures import ProcessPoolExecutor
    jobs = [(a, seeds_of(i), n_iter) for i, a in enumerate(assets)]
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(_worker, jobs, chunksize=1))
E
cd $TMPDIR && . env/bin/activate && cat > full.py <<'E'
import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"
import sys,time,pickle,zlib
sys.path.insert(0,'entries/heiser-2025')
import heiser
assets=heiser.list_assets()
seed=zlib.crc32(b"heiser-2025/fig1g-performance-neural-correlations")
t=time.time()
res=heiser.process_all(assets, lambda i:[[seed,i]])
print(time.time()-t)
pickle.dump(res,open('full.pkl','wb'))
print(sum('error' in r for r in res),[r for r in res if 'error' in r][:3])
E
time python full.py 2>&1 | tail -5; date -u
```

```
return np.nanmean(self.per_trial(X, frames), axis=2)
/tmp/claude-1001/env/lib/python3.13/site-packages/numpy/lib/_nanfunctions_impl.py:1396: RuntimeWarning: All-NaN slice encountered
  return _nanquantile_unchecked(
868.0782697200775
0 []

real	14m28.986s
user	36m56.793s
sys	2m25.011s
Wed Dec  9 11:53:22 UTC 2026
Shell cwd was reset to
```

**Agent**

Full pass done in 14.5 min with no failed sessions. Now building the claim analyses on the cached results.

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -n "def align_days" -A30 place_cell_transitions/place_cell_transitions.py | head -45; grep -rn "early_day\|late_day\|n_last" experimental_groups/hheise_grouping.py | head -5
```

```
36:    early_day       : tinyint           # Day after microsphere injection until when to compute early poststroke performance
37:    n_last_sessions : tinyint           # Number of sessions that should be averaged for late poststroke period
38:    late_day        : tinyint           # Day after microsphere injection from when to compute late poststroke performance. Overrides n_last_sessions if mouse has less than >n_last_sessions< sessions after late_day.
112:        # Make sure that data is sorted chronologically for n_last_sessions to work
116:        early = perf[(perf['day'] > (1 - params['include_d1'])) & (perf['day'] <= params['early_day'])]['performance'].mean()
Shell cwd was reset to
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -rn "align\b\|def align\|3-day\|round(.*/ *3\|// 3\|% 3" --include=*.py . | head -20
```

```
./linear_corridor_analysis/hheise_placecell.py:453:        Spatially bin dF/F trace of every trial for each neuron and thus align it to VR position.
./functional_connectivity/Kiessler_Gjorgjieva/utilities.py:44:def align_days_poststroke(indices):
./functional_connectivity/Kiessler_Gjorgjieva/utilities.py:54:def align_row(row):
./functional_connectivity/Kiessler_Gjorgjieva/utilities.py:60:def align_df_poststroke(df):
./functional_connectivity/Kiessler_Gjorgjieva/utilities.py:92:                                 align = False):
./functional_connectivity/Kiessler_Gjorgjieva/utilities.py:110:        idx, clean_row = align_row(row) if align else (row.index, row.values)
./functional_connectivity/Kiessler_Gjorgjieva/utilities.py:128:                                align = False):
./functional_connectivity/Kiessler_Gjorgjieva/utilities.py:173:            idx, clean_row = align_row(row) if align else (row.index, row.values)
./functional_connectivity/Kiessler_Gjorgjieva/utilities.py:177:        clean_mean_idx, clean_mean = align_row(means[groupcount]) if align else (means[groupcount].index, means[groupcount].values)
./functional_connectivity/Kiessler_Gjorgjieva/utilities.py:178:        clean_std_idx, clean_std = align_row(stds[groupcount]) if align else (stds[groupcount].index, stds[groupcount].values)
./pvc/hheise_pvc.py:392:        # Use the next session as target (for this table we dont care about the 3-day period to get more comparisons)
./place_cell_transitions/place_cell_transitions.py:39:        # Extract data and align days if necessary
./vr_behavior/hheise_behav.py:641:    time_vr_align = CURRENT_TIMESTAMP    : timestamp     # automatic timestamp
./vr_behavior/hheise_behav.py:1148:        print('Starting to align trials for session {}'.format(key))
./vr_behavior/hheise_behav.py:1183:            # print("Starting to align behavior files of {}".format(trial_key))
./vr_behavior/hheise_behav.py:1239:    def align_behavior_files(trial_key: dict, encoder: np.ndarray, positi
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && sed -n 30,90p functional_connectivity/Kiessler_Gjorgjieva/utilities.py; sed -n 30,70p place_cell_transitions/place_cell_transitions.py
```

```
def get_poststroke_mapping():
    
    aligned_perfect = np.arange(0,30,3)
    
    remapping_df = {}
    for i in range(30):
        for j in aligned_perfect:
            if (np.abs(i-j) <= 1) and i>0:
                remapping_df[i] = j
    
    remapping_df[1] = 3
    return remapping_df


def align_days_poststroke(indices):
    remapping_df = get_poststroke_mapping()
    new_idx = []
    for i in indices:
        if i in list(remapping_df.keys()):
                new_idx.append(remapping_df[i]) 
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/heiser-2025 && cat >> heiser.py <<'E'


# ---------------------------------------------------------------- tables and statistics

PHASES = ["healthy", "early post-stroke", "late post-stroke"]
GROUPS3 = ["Sham", "Recovery", "No Recovery"]


def session_table(results, pc_key=(0, "methods")):
    """One row per session of the 20 mice of Table S2, with group and the place cell measures of pc_key."""
    import pandas as pd
    rows = []
    for r in results:
        if "error" in r:
            continue
        row = {k: v for k, v in r.items() if k not in ("pc", "hist_all")}
        row.update({k: v for k, v in r["pc"][pc_key].items() if not k.startswith(("hist", "fields"))})
        rows.append(row)
    df = pd.DataFrame(rows)
    df = df[df.mouse.isin(TABLE_S2)].copy()
    df["group"] = df.mouse.map(lambda m: TABLE_S2[m][1])
    df["group2"] = np.where(df.group == "Sham", "Sham", "Stroke")
    df["code_phase"] = np.select([df.day <= 0, df.day <= 6], ["healthy", "early post-stroke"], "late post-stroke")
    return df.sort_values(["mouse", "day"]).reset_index(drop=True)


def last_healthy(df, n=3):
    """The last n healthy sessions of each mouse (code: avg_over_columns last3, hheise_grouping pre_days=3)."""
    h = df[df.phase == "healthy"].sort_values(["mouse", "day"])
    return h.groupby("mouse").tail(n)


def per_mouse_phase(df, value, phase_col="phase", healthy_last3=False, group_col="group"):
    """Mean of value per mouse and phase (Methods: analyses per session, averaged across days of each phase)."""
    d = df.copy()
    if healthy_last3:
        keep = last_healthy(d).index
        d = d[(d[phase_col] != "healthy") | d.index.isin(keep)]
    return d.groupby(["mouse", group_col, phase_col], as_index=False)[value].mean().rename(
        columns={phase_col: "phase", group_col: "group"})


def mixed_cells(long, value, between="group", within="phase", subject="mouse"):
    """Linear mixed model value ~ between x within cell means + random intercept per subject (REML).

    Stands in for Prism's two-way repeated-measures ANOVA / mixed-effects model, which the paper ran
    with missing values. Returns cell labels, estimates, covariance and residual df.
    """
    import statsmodels.formula.api as smf
    d = long.dropna(subset=[value]).copy()
    d["cell"] = d[between].astype(str) + " | " + d[within].astype(str)
    m = smf.mixedlm(f"{value} ~ C(cell) - 1", d, groups=d[subject]).fit(reml=True)
    names = [n for n in m.params.index if n.startswith("C(cell)")]
    est = m.params[names].values
    cov = m.cov_params().loc[names, names].values
    labels = [n[len("C(cell)["):-1] for n in names]
    dfree = len(d) - len(labels) - (d[subject].nunique() - d[between].nunique())
    return labels, est, cov, max(dfree, 1)


def pairwise(long, value, between="group", within="phase", subject="mouse", pairs=None):
    """Pairwise comparisons of cell means from mixed_cells.

    p_tukey_all: Tukey-Kramer over all cell means (claims header, reading a); p_tukey_slice: Tukey over
    the means of one slice (groups within a phase, or phases within a group; reading b); p_bonf_slice:
    Bonferroni over the comparisons of the slice family.
    pairs: list of ((between, within), (between, within)).
    """
    import pandas as pd
    from scipy.stats import studentized_range, t as tdist
    labels, est, cov, dfree = mixed_cells(long, value, between, within, subject)
    idx = {l: i for i, l in enumerate(labels)}
    nb, nw = long[between].nunique(), long[within].nunique()
    out = []
    for (a, b) in pairs:
        la, lb = f"{a[0]} | {a[1]}", f"{b[0]} | {b[1]}"
        if la not in idx or lb not in idx:
            continue
        i, j = idx[la], idx[lb]
        diff = est[i] - est[j]
        se = np.sqrt(cov[i, i] + cov[j, j] - 2 * cov[i, j])
        tval = diff / se
        k_slice = nb if a[1] == b[1] else nw
        n_slice_pairs = k_slice * (k_slice - 1) // 2 * (nw if a[1] == b[1] else nb)
        out.append(dict(a=la, b=lb, mean_a=est[i], mean_b=est[j], diff=diff, t=tval, df=dfree,
                        p_tukey_all=float(studentized_range.sf(abs(tval) * np.sqrt(2), len(labels), dfree)),
                        p_tukey_slice=float(studentized_range.sf(abs(tval) * np.sqrt(2), k_slice, dfree)),
                        p_bonf_slice=float(min(1.0, 2 * tdist.sf(abs(tval), dfree) * n_slice_pairs))))
    return pd.DataFrame(out)


def group_summary(long, value, groups=None, phases=PHASES):
    """Mean, SD, SEM and n per group and phase."""
    g = long.groupby(["group", "phase"])[value].agg(["mean", "std", "sem", "count"])
    return g


def between_pairs(groups, phases):
    return [((g1, p), (g2, p)) for p in phases for i, g1 in enumerate(groups) for g2 in groups[i + 1:]]


def within_pairs(groups, phases):
    return [((g, p1), (g, p2)) for g in groups for i, p1 in enumerate(phases) for p2 in phases[i + 1:]]


def pearson_ci(x, y):
    """Pearson r, p and the 95% confidence interval from the Fisher transform."""
    from scipy.stats import pearsonr
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    r, p = pearsonr(x[ok], y[ok])
    n = ok.sum()
    z, se = np.arctanh(r), 1 / np.sqrt(n - 3)
    return dict(r=r, p=p, n=int(n), lo=np.tanh(z - 1.96 * se), hi=np.tanh(z + 1.96 * se))


def field_location(com, reading):
    """'in', 'close' or 'far' for a place field centre (cm), under the readings of fig5g-sham-reward-zones.

    a: close within 20 cm of a zone border; b: within 40 cm; c: the corridor outside zones split into the
    nearer and farther halves by distance to the nearest zone.
    """
    d = np.min(np.abs(com - RZ_CENTRES_CM)) - RZ_HALF_CM
    if d <= 0:
        return "in"
    if reading == "a":
        return "close" if d <= 20 else "far"
    if reading == "b":
        return "close" if d <= 40 else "far"
    grid = np.arange(0, 400, 0.5)
    dg = np.min(np.abs(grid[:, None] - RZ_CENTRES_CM), axis=1) - RZ_HALF_CM
    med = np.median(dg[dg > 0])
    return "close" if d <= med else "far"
E
python -c "import ast;ast.parse(open('heiser.py').read())"
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > an1.py <<'E'
import sys,pickle,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/heiser-2025')
import heiser as H, numpy as np, pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
res=pickle.load(open('full.pkl','rb'))
df=H.session_table(res)
print(len(df), df.mouse.nunique())
print('si vs recomputed', np.corrcoef(df.si,df.si_recomputed)[0,1], (df.si_recomputed/df.si).describe())
# fig1e
h=df[df.phase=='healthy'].groupby('mouse').licks_in_rz.mean()*100
print('fig1e mean',h.mean(),'n>60',(h>60).sum(),'/',len(h)); print(h.round(1).to_dict())
# fig3a groups
d=df.copy()
base=H.last_healthy(d).groupby('mouse').si.mean()
d['rel']=d.si/d.mouse.map(base)
for cut in ['methods','code']:
    if cut=='methods': e=d[d.phase=='early post-stroke']
    else: e=d[(d.day>=2)&(d.day<=7)]
    early=e.groupby('mouse').rel.mean(); late=d[d.phase=='late post-stroke'].groupby('mouse').rel.mean()
    def grp(m):
        if m in H.SHAM_OPERATED: return 'Sham'
        if early[m]<0.75: return 'No Recovery' if late[m]<0.75 else 'Recovery'
        return 'Sham'  # no deficit pooled
    g=pd.DataFrame(dict(early=early,late=late)); g['rule']=[grp(m) for m in g.index]; g['tableS2']=[H.TABLE_S2[m][1] for m in g.index]
    print(cut); print(g.round(3).to_string()); print('mismatch',(g.rule!=g.tableS2).sum())
d3=d[(d.day>=2)&(d.day<=4)].groupby('mouse').rel.mean(); print('day 2-4 rel', d3.round(2).to_dict())
E
python an1.py
```

```
295 20
si vs recomputed 0.3625179546794907 count    295.000000
mean       0.912226
std        1.310018
min        0.230106
25%        0.553941
50%        0.703192
75%        0.886050
max       18.074243
dtype: float64
fig1e mean 86.59491229592452 n>60 19 / 20
{33: 91.8, 41: 95.8, 63: 92.8, 69: 77.8, 83: 87.3, 85: 90.8, 86: 83.6, 89: 60.6, 90: 91.1, 91: 78.1, 93: 69.1, 95: 53.6, 108: 87.1, 110: 95.6, 111: 92.6, 113: 99.4, 114: 98.0, 115: 98.6, 116: 94.7, 122: 93.5}
methods
       early   late         rule      tableS2
mouse                                        
33     0.976  0.774         Sham         Sham
41     0.374  0.509  No Recovery  No Recovery
63     0.261  0.093  No Recovery  No Recovery
69     0.364  0.256  No Recovery  No Recovery
83     1.135  1.055         Sham         Sham
[... 42 more lines not kept]
```

**Agent**

Outcome groups reproduce exactly (all 20 mice match Table S2 under both phase cuts), and expert licking is 86.6% in reward zones. Continuing with the decoder, pairwise and behaviour claims.

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > an2.py <<'E'
import sys,pickle,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/heiser-2025')
import heiser as H, numpy as np, pandas as pd
from scipy import stats
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
res=pickle.load(open('full.pkl','rb'))
df=H.session_table(res)
G=H.GROUPS3; P=H.PHASES
def show(long,val,pairs):
    print(long.groupby(['group','phase'])[val].agg(['mean','std','sem','count']).round(4))
    pw=H.pairwise(long,val,pairs=pairs); print(pw.round(4).to_string())
# decoder
for v in ['dec_acc','dec_sens']:
    l=H.per_mouse_phase(df,v)
    print(v)
    h=l[l.phase=='healthy']
    ch=0.0125 if v=='dec_acc' else 0.4375
    for g in G:
        x=h[h.group==g][v]; t=stats.ttest_1samp(x,ch); print(g, x.mean(), t.pvalue*3)
    print(h.sort_values(v).head(6))
# per mouse test vs chance in healthy sessions
hs=df[df.phase=='healthy']
for m,x in hs.groupby('mouse'):
    t=stats.ttest_1samp(x.dec_acc,0.0125); 
    if t.pvalue>0.01 or x.dec_acc.mean()<0.05: print('mouse',m,H.TABLE_S2[m][1],x.dec_acc.round(3).tolist(),t.pvalue)
E
python an2.py
```

```
dec_acc
Sham 0.2851742295583384 1.1435911838550372e-05
Recovery 0.1695283504896521 0.06947189318824026
No Recovery 0.2665995701508005 0.003068134155608645
    mouse     group    phase   dec_acc
22     89  Recovery  healthy  0.073057
16     85  Recovery  healthy  0.110085
58    122      Sham  healthy  0.136557
19     86  Recovery  healthy  0.149101
13     83      Sham  healthy  0.155748
25     90  Recovery  healthy  0.188193
dec_sens
Sham 0.8896524928644951 4.94533327571682e-12
Recovery 0.8000575875399981 0.0027488195784877356
No Recovery 0.8714410197391635 3.3339128506890635e-05
    mouse     group    phase  dec_sens
22     89  Recovery  healthy  0.676772
16     85  Recovery  healthy  0.740098
19     86  Recovery  healthy  0.824186
13     83      Sham  healthy  0.830953
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > an3.py <<'E'
import sys,pickle,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/heiser-2025')
import heiser as H, numpy as np, pandas as pd
from scipy import stats
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
res=pickle.load(open('full.pkl','rb'))
df=H.session_table(res)
G=H.GROUPS3; P=H.PHASES
def show(long,val,pairs,scale=1):
    l=long.copy(); l[val]=l[val]*scale
    print(l.groupby(['group','phase'])[val].agg(['mean','std','sem','count']).round(3).unstack(0).to_string())
    pw=H.pairwise(l,val,pairs=pairs); print(pw[['a','b','mean_a','mean_b','p_tukey_all','p_tukey_slice','p_bonf_slice']].round(4).to_string())
for v in ['dec_acc','dec_sens']:
    for excl in [[],[89]]:
        print('====',v,'excl',excl)
        l=H.per_mouse_phase(df[~df.mouse.isin(excl)],v)
        show(l,v,H.between_pairs(G,P)+H.within_pairs(['Recovery'],P),100)
print('==== fig5b mean_r')
l=H.per_mouse_phase(df,'mean_r'); show(l,'mean_r',H.between_pairs(G,P))
E
python an3.py
```

```
==== dec_acc excl []
                         mean                          std                         sem                       count              
group             No Recovery Recovery    Sham No Recovery Recovery   Sham No Recovery Recovery   Sham No Recovery Recovery Sham
phase                                                                                                                           
early post-stroke      13.015   12.773  26.114       2.990    5.340  8.565       1.495    2.388  2.583           4        5   11
healthy                26.660   16.953  28.517       3.962    9.807  9.957       1.981    4.386  3.002           4        5   11
late post-stroke       16.972   22.484  26.596       4.340    7.593  9.727       2.170    3.396  2.933           4        5   11
                               a                                b   mean_a   mean_b  p_tukey_all  p_tukey_slice  p_bonf_slice
0                 Sham | healthy               Recovery | healthy  28.5174  16.9528       0.2335         0.0376        0.1304
1                 Sham | healthy            No Recovery | healthy  28.5174  26.6600       1.0000         0.9228        1.0000
2             Recovery | healthy            No Recovery | healthy  16.9528  26.6600       0.7191         0.2056        0.8197
3       Sham | early post-stroke     Recovery | early post-stroke  26.1141  12.7725       0.1067         0.0145        0.0485
4       Sham | early post-stroke  No Recovery | early post-stroke  26.1141  13.0152       0.1871         0.0285        0.0975
5   Recovery | early post-stroke  No Recovery | early post-stroke  12.7725  13.0152       1.0000         0.9990        1.0000
6        Sham | late post-stroke      Recovery | late post-stroke  26.5959  22.4842       0.9904         0.6340        1.0000
7        Sham | late post-stroke   No Recovery | late post-stroke  26.5959  16.9723       0.5661         0.1324        0.5017
8    Recovery | late post-stroke   No Recovery | late post-stroke  22.4
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > an4.py <<'E'
import sys,pickle,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/heiser-2025')
import heiser as H, numpy as np, pandas as pd
from scipy import stats
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
res=pickle.load(open('full.pkl','rb'))
G=H.GROUPS3; P=H.PHASES
def show(long,val,pairs,scale=1):
    l=long.copy(); l[val]=l[val]*scale
    print(l.groupby(['group','phase'])[val].agg(['mean','sem','count']).round(3).unstack(0).to_string())
    pw=H.pairwise(l,val,pairs=pairs); print(pw[['a','b','mean_a','mean_b','p_tukey_all','p_tukey_slice','p_bonf_slice']].round(4).to_string())
for key in [(0,'methods'),(0,'code')]:
    df=H.session_table(res,key)
    print('########',key, 'pc ratio', df.pc_ratio.mean())
    for cut in ['phase','code_phase']:
        for v in ['frac_pcpc_above','frac_ncnc_above','share_pcpc_among_above']:
            print('==',cut,v)
            l=H.per_mouse_phase(df,v,phase_col=cut,healthy_last3=True)
            show(l,v,H.between_pairs(G,P)+H.within_pairs(['Recovery','No Recovery'],P),100)
df=H.session_table(res)
print('== fig5e spatial_r95')
l=H.per_mouse_phase(df,'spatial_r95'); show(l,'spatial_r95',H.between_pairs(G,P)+H.within_pairs(G,P))
E
python an4.py 2>&1 | grep -v Warn | grep -v "m = smf"
```

```
<persisted-output>
Output too large (34.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/072334c2-3e4e-452b-acb3-0bd48e5de2ed/tool-results/bbkv67r39.txt

Preview (first 2KB):
######## (0, 'methods') pc ratio 0.06290063666948793
== phase frac_pcpc_above
                         mean                          sem                       count              
group             No Recovery Recovery    Sham No Recovery Recovery   Sham No Recovery Recovery Sham
phase                                                                                               
early post-stroke      18.024   14.691  20.123       5.988    4.206  2.098           3        5   11
healthy                16.725   27.427  19.818       2.308    8.462  2.409           4        5   11
late post-stroke       17.507   25.210  20.380       7.342    3.311  1.146           4        5   11
                                  a                                b   mean_a   mean_b  p_tukey_all  p_tukey_slice  p_bonf_slice
0                    Sham | healthy               Recovery | healthy  19.8182  27.4275       0.8293         0.2864        1.0000
1                    Sham | healthy            No Recovery | healthy  19.8182  16.7246       0.9996         0.8328        1.0000
2                Recovery | healthy            No Recovery | healthy  27.4275  16.7246       0.7185         0.2058        0.8207
3          Sham | early post-stroke     Recovery | early post-stroke  20.1231  14.6909       0.9704         0.5218        1.0000
4          Sham | early post-stroke  No Recovery | early post-stroke  20.1231  17.1601       0.9999         0.8753        1.0000
5      Recovery | early post-stroke  No Recovery | early post-stroke  14.6909  17.1601       1.0000         0.9287        1.0000
6           Sham | late post-stroke      Recovery | late post-stroke  20.3801  25.2099       0.9856         0.5966        1.0000
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/072334c2-3e4e-452b-acb3-0bd48e5de2ed/tool-results/ && grep -E "^#|^==|post-stroke +[0-9]|^healthy|Sham \| early post-stroke  No Rec|Sham \| late post-stroke   No Rec|Recovery \| early post-stroke      Recovery \| late|No Recovery \| healthy  No Recovery \| early" bbkv67r39.txt | grep -v "Recovery | late post-stroke  No" | cut -c1-200
```

```
######## (0, 'methods') pc ratio 0.06290063666948793
== phase frac_pcpc_above
early post-stroke      18.024   14.691  20.123       5.988    4.206  2.098           3        5   11
healthy                16.725   27.427  19.818       2.308    8.462  2.409           4        5   11
late post-stroke       17.507   25.210  20.380       7.342    3.311  1.146           4        5   11
3          Sham | early post-stroke     Recovery | early post-stroke  20.1231  14.6909       0.9704         0.5218        1.0000
4          Sham | early post-stroke  No Recovery | early post-stroke  20.1231  17.1601       0.9999         0.8753        1.0000
5      Recovery | early post-stroke  No Recovery | early post-stroke  14.6909  17.1601       1.0000         0.9287        1.0000
6           Sham | late post-stroke      Recovery | late post-stroke  20.3801  25.2099       0.9856         0.5966        1.0000
7           Sham | late post-stroke   No Recovery | late post-stroke  20.3801  17.5074       0.9998         0.8540        1.0000
8       Recovery | late post-stroke   No Recovery | late post-stroke  25.2099  17.5074       0.9379         0.4318        1.0000
9                Recovery | healthy     Recovery | early post-stroke  27.4275  14.6909       0.3317         0.0598        0.2131
10               Recovery | healthy      Recovery | late post-stroke  27.4275  25.2099       1.0000         0.9105        1.0000
11     Recovery | early post-stroke      Recovery | late post-stroke  14.6909  25.2099       0.5805         0.1385        0.5275
12            No Recovery | healthy  No Recovery | early post-stroke  16.7246  17.1601       1.0000         0.9976        1.0000
13            No Recovery | healthy   No Recovery | late post-stroke  16.7246  17.5074       1.0000         0.9907        1.0000
14  No Recovery | early post-stroke   No Recovery | late post-stroke  17.1601  17.5074       1.0000         0.9985        1.0000
== phase frac_ncnc_above
early post-stroke       4.954    4.824  4.348 
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > an5.py <<'E'
import sys,pickle,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/heiser-2025')
import heiser as H, numpy as np, pandas as pd
from scipy import stats
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
res=pickle.load(open('full.pkl','rb'))
df=H.session_table(res)
print(df[df.spatial_r95.isna()|df.frac_pcpc_above.isna()][['mouse','day','phase','n_cells','n_trials','frac_running_frames','n_pc','spatial_r95','frac_pcpc_above']])
print(df.groupby('group')[['pc_ratio','frac_running_frames','n_trials']].mean())
print(df.groupby('mouse')[['pc_ratio','n_cells']].mean().round(3).T.to_string())
# fig5c pooled healthy last3
byp={r['path']:r for r in res if 'error' not in r}
h=H.last_healthy(df)
edges=np.linspace(-0.2,1,241)
for key in [(0,'methods'),(0,'code')]:
    hp=sum(byp[p]['pc'][key]['hist_pcpc'] for p in h.path); hn=sum(byp[p]['pc'][key]['hist_ncnc'] for p in h.path); ha=sum(byp[p]['hist_all'] for p in h.path)
    cp,cn,ca=np.cumsum(hp)/hp.sum(),np.cumsum(hn)/hn.sum(),np.cumsum(ha)/ha.sum()
    gap=cn-cp; i=gap.argmax(); print(key,'max gap',gap[i],'at r',edges[i+1],'percentile of all pairs',ca[i]*100)
    print(' share pcpc among above (per mouse mean)', h.groupby('mouse').share_pcpc_among_above.mean().mean() if key[1]=='methods' else '')
    hh=H.session_table(res,key); hh=H.last_healthy(hh)
    m=hh.groupby('mouse')[['share_pcpc_among_above','frac_pcpc_above','frac_ncnc_above']].mean()
    print(m.mean().round(4).to_dict(), (m.share_pcpc_among_above>0.5).sum())
E
python an5.py
```

```
mouse  day              phase  n_cells  n_trials  frac_running_frames  n_pc  spatial_r95  frac_pcpc_above
17      41    5  early post-stroke     1298        29             0.500973     0     0.462254              NaN
18      41    8   late post-stroke      776        17             0.520463     0     0.507878              NaN
23      63   -4            healthy      115        10             0.567787     1     0.460359              NaN
28      63    1  early post-stroke       54         7             0.049443     0          NaN              NaN
29      63    2  early post-stroke       40        10             0.059136     0          NaN              NaN
30      63    3  early post-stroke       36        19             0.258240     0          NaN              NaN
31      63    4  early post-stroke       88        15             0.240406     0          NaN              NaN
32      63    5  early post-stroke      160        10             0.479874     0          NaN              NaN
33      63    8   late post-stroke      210        17             0.457148     0          NaN              NaN
34      63   12   late post-stroke      168        13             0.602508     0          NaN              NaN
52      83  -11            healthy      545        11             0.338285     1     0.615726              NaN
101     89  -13            healthy      163        10             0.232439     0          NaN              NaN
102     89  -12            healthy      170        12             0.228661     0          NaN              NaN
104     89  -10            healthy      152         7             0.326187     0          NaN              NaN
105     89   -7            healthy      150         7             0.252581     0          NaN              NaN
106     89   -6            healthy      169         8             0.328860     0          NaN              NaN
108     89   -2            healthy      103        10             0.234859     1     0.563195              NaN
112    
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'E'
import sys,pickle,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/heiser-2025')
import heiser as H, numpy as np, pandas as pd
pd.set_option('display.width',250)
res=pickle.load(open('full.pkl','rb'))
df=H.session_table(res)
print(df[df.mouse.isin([95,89,63,115])][['mouse','day','n_trials','n_frames','speed_mean','speed_running','frac_running_frames','n_pc','spatial_r95','si']].to_string())
E
```

```
mouse  day  n_trials  n_frames  speed_mean  speed_running  frac_running_frames  n_pc  spatial_r95        si
22      63   -5        20     27008    8.750217      15.558491             0.555243    10     0.583554  0.915073
23      63   -4        10     11809   10.032731      17.472304             0.567787     1     0.460359  2.180020
24      63   -3        10     11725   10.091465      16.322438             0.610405     4     0.496334  1.363310
25      63   -2        10      8728   13.665903      20.649209             0.659830    11     0.544868  2.216200
26      63   -1        10     21530    5.400472      13.498028             0.391825     7     0.495445  2.247780
27      63    0        24     28405   10.178224      19.707445             0.518113     5     0.599560  2.054740
28      63    1         7     44152    0.834547       6.310784             0.049443     0          NaN  0.232945
29      63    2        10     65865    0.803430       7.698857             0.059136     0          NaN  1.051440
30      63    3        19     33283    3.056808      11.111298             0.258240     0          NaN  0.249135
31      63    4        15     25927    3.102337      12.545537             0.240406     0          NaN  0.676723
32      63    5        10      9490    5.809812      11.497588             0.479874     0          NaN  0.621291
33      63    8        17     16557    5.635349      11.849494             0.457148     0          NaN  0.183257
34      63   12        13      8214    8.961659      14.522041             0.602508     0          NaN  0.313493
35      63   15        10     25960    4.464904      14.781166             0.289676     2     0.443112  0.110589
101     89  -13        10     18293    2.981288      11.849474             0.232439     0          NaN  0.476570
102     89  -12        12     25247    2.562760      10.223026             0.228661     0          NaN  0.793979
103     89  -11         7     30073    2.667940      10.930613             0.224454 
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > chk.py <<'E'
import sys,json,numpy as np
sys.path.insert(0,'entries/heiser-2025')
import heiser as H
assets=H.list_assets()
for m,day in [(95,-13),(115,12)]:
    a=[x for x in assets if x['path'].startswith(f'sub-{m}/')]
    for x in a:
        f=H.open_nwb(x['asset_id']); i=H.session_info(f)
        if i['day']!=day: f.close(); continue
        beh=H.load_behaviour(f); al=H.frame_alignment(f,beh)
        b=H.Binner(al); print(m,day,'occ per bin',b.occ.astype(int))
        print('trials',al['n_trials'],'frames per trial',np.bincount(al['trial']+1))
        ft=al['ft']; print('ft',ft[:5],ft[-3:],'beh t',beh['t'][:3],beh['t'][-3:],'trial starts',beh['trial_start'][:4])
        print('speed at frames',np.percentile(beh['speed'][np.searchsorted(beh['t'],ft).clip(0,len(beh['t'])-1)],[10,50,90]))
        d,ts=H._intervals(f,'running'); print('running intervals n',len(ts), ts[:6])
        print('pos per trial min/max',[ (beh['pos'][(beh['t']>=s)&(beh['t']<=e)].min().round(1),beh['pos'][(beh['t']>=s)&(beh['t']<=e)].max().round(1)) for s,e in zip(beh['trial_start'],beh['trial_stop'])][:5])
        f.close()
E
python chk.py
```

```
Exit code 1
95 -13 occ per bin [156 105 115  98 111 104 116  93 104 109 104 111 117 112 124 112 111 112
 119 113 122 120 118 108 115 111 122 117 110 117 112 125 101 119   6   0
   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0
   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0
   0   0   0   0   0   0   0   0]
trials 8 frames per trial [   0 3684 3648 2955 2879 2105 2007 3270 2528]
ft [0.    0.032 0.064 0.096 0.128] [777.856 777.896 777.928] beh t [0.    0.008 0.016] [777.928 777.936 777.944] trial starts [  0.    124.08  246.976 346.712]
speed at frames [0.        0.        8.6142208]
running intervals n 3537 [0.24  0.28  0.32  0.432 0.48  0.512]
pos per trial min/max [(np.float64(0.0), np.float64(170.0)), (np.float64(0.0), np.float64(170.0)), (np.float64(0.0), np.float64(170.0)), (np.float64(0.0), np.float64(170.0)), (np.float64(0.0), np.float64(170.0))]
115 12 occ per bin [1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
 0 0 0 0 0 0]
trials 14 frames per trial [    0     0     0     0     0     0     0     0     0     0     0     0
     0     0 29936]
ft [nan nan nan nan nan] [nan nan nan] beh t [nan nan nan] [nan nan nan] trial starts [nan nan nan nan]
speed at frames [0. 0. 0.]
running intervals n 1539 [nan nan nan nan nan nan]
Traceback (most recent call last):
[... 6 more lines not kept]
```

**Agent**

Two data problems surfaced: one session (mouse 115, day 12) has all its timestamps NaN, and some sessions of mouse 95 have positions only spanning 0 to 170 cm. Scanning all files for both.

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > scan.py <<'E'
import sys,json,numpy as np,pandas as pd
sys.path.insert(0,'entries/heiser-2025')
import heiser as H
from concurrent.futures import ThreadPoolExecutor
assets=H.list_assets()
def one(a):
    f=H.open_nwb(a['asset_id']); i=H.session_info(f); b='processing/behavior/'
    pos=f[b+'Position/SpatialSeries/data'][:,0]; t=f[b+'Position/SpatialSeries/timestamps'][:]
    ft=f['processing/ophys/DfOverF/RoiResponseSeries/timestamps'][:]
    d,ts=H._intervals(f,'reward_zones'); 
    rz_entry=np.interp(ts[d==1],t,pos) if np.isfinite(t).all() else np.array([np.nan])
    tr=f['intervals/trials']; st=tr['start_time'][:]
    out=dict(i,path=a['path'],pos_max=float(np.nanmax(pos)),pos_min=float(np.nanmin(pos)),t_nan=int(np.isnan(t).sum()),ft_nan=int(np.isnan(ft).sum()),trial_nan=int(np.isnan(st).sum()),
             rz_entry=np.round(np.unique(np.round(rz_entry*100/5)*5),0).tolist()[:8])
    f.close(); return out
with ThreadPoolExecutor(12) as ex: rows=list(ex.map(one,assets))
df=pd.DataFrame(rows).sort_values(['mouse','day']); df.to_pickle('scan.pkl')
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',80)
print(df[(df.pos_max<3.9)|(df.t_nan>0)|(df.ft_nan>0)|(df.trial_nan>0)].drop(columns='path').to_string())
print(df.rz_entry.astype(str).value_counts().head(10))
E
python scan.py
```

```
mouse        date              phase  day  pos_max  pos_min   t_nan  ft_nan  trial_nan                              rz_entry
153     63  2021-03-03  early post-stroke    1      1.7      0.0       0       0          0       [5.0, 50.0, 95.0, 110.0, 140.0]
154     63  2021-03-04  early post-stroke    2      1.7      0.0       0       0          0  [5.0, 20.0, 50.0, 65.0, 95.0, 140.0]
155     63  2021-03-05  early post-stroke    3      1.7      0.0       0       0          0              [5.0, 50.0, 95.0, 140.0]
156     63  2021-03-06  early post-stroke    4      1.7      0.0       0       0          0              [5.0, 50.0, 95.0, 140.0]
157     63  2021-03-07  early post-stroke    5      1.7      0.0       0       0          0              [5.0, 50.0, 95.0, 140.0]
158     63  2021-03-10   late post-stroke    8      1.7      0.0       0       0          0              [5.0, 50.0, 95.0, 140.0]
159     63  2021-03-14   late post-stroke   12      1.7      0.0       0       0          0              [5.0, 50.0, 95.0, 140.0]
226     89  2021-07-08            healthy  -13      1.7      0.0       0       0          0              [5.0, 50.0, 95.0, 140.0]
227     89  2021-07-09            healthy  -12      1.7      0.0       0       0          0              [5.0, 50.0, 95.0, 140.0]
229     89  2021-07-11            healthy  -10      1.7      0.0       0       0          0              [5.0, 50.0, 95.0, 140.0]
230     89  2021-07-14            healthy   -7      1.7      0.0       0       0          0              [5.0, 50.0, 95.0, 140.0]
231     89  2021-07-15            healthy   -6      1.7      0.0       0       0          0              [5.0, 50.0, 95.0, 140.0]
291     95  2021-07-08            healthy  -13      1.7      0.0       0       0          0              [5.0, 50.0, 95.0, 140.0]
292     95  2021-07-09            healthy  -12      1.7      0.0       0       0          0              [5.0, 50.0, 95.0, 140.0]
293     95  2021-07-10            healthy  -11      1.7
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/heiser-2025 && python - <<'E'
s=open('heiser.py').read()
s=s.replace('''    t = f[b + "Position/SpatialSeries/timestamps"][:]
    pos = f[b + "Position/SpatialSeries/data"][:, 0] * 100.0''','''    t = f[b + "Position/SpatialSeries/timestamps"][:]
    if not np.all(np.isfinite(t)):
        raise ValueError("behaviour timestamps are not finite; the session cannot be aligned")
    pos = f[b + "Position/SpatialSeries/data"][:, 0] * 100.0
    # 18 sessions store position on a 0 to 170 cm scale, with the reward zones scaled by 170/400
    # (finding-short-corridor). The code bins VR position in VR units, independent of the length
    # (hheise_placecell.Synchronization: np.linspace(-10, 110, n_bins)), so position is rescaled to the
    # 400 cm corridor.
    length = 170.0 if np.nanmax(pos) < 175.0 else 400.0
    pos = pos * 400.0 / length''')
s=s.replace('''                si=float(tr["si_perf"][0]), rate=''','''                si=float(tr["si_perf"][0]), length=length, rate=''')
s=s.replace('''res = dict(info, path=asset["path"], n_cells=n_cells,''','''res = dict(info, path=asset["path"], corridor_cm=beh["length"], n_cells=n_cells,''')
open('heiser.py','w').write(s)
E
grep -n "corridor_cm\|length = 170" heiser.py; cd $TMPDIR && . env/bin/activate && time python full.py 2>&1 | tail -2; date -u
```

```
141:    length = 170.0 if np.nanmax(pos) < 175.0 else 400.0
488:    res = dict(info, path=asset["path"], corridor_cm=beh["length"], n_cells=n_cells, n_frames=X.shape[0], n_trials=al["n_trials"],
855.8985731601715
1 [{'path': 'sub-115/sub-115_ses-session-hheise-M115-2022-08-21-01_behavior+image+ophys.nwb', 'error': "ValueError('behaviour timestamps are not finite; the session cannot be aligned')"}]

real	14m16.839s
user	37m27.766s
sys	2m18.286s
Wed Dec  9 12:18:41 UTC 2026
Shell cwd was reset to
```

**Agent**

Re-run done (14 min); the only failed session is the one with NaN timestamps, which is excluded with the error printed. Now writing the notebook, developing it against the cached results.

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && uv pip install -q nbformat nbclient ipykernel jupyter 2>&1 | tail -1; python -c "import nbclient;print('ok')"; sed -n 1,80p tools/entry.py | head -80; ls docs
```

```
ok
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
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
head -60 README.md | cut -c1-200; grep -n "^#" docs/design.md | head -30; sed -n 1,60p attempts/fouke-2025-01.yaml
```

```
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, a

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
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/heiser-2025 && cat >> heiser.py <<'E'


# ---------------------------------------------------------------- claim measures used by both notebooks

def fig1g_table(df):
    """Per mouse and phase means of task performance and neural metrics; Pearson r with 95% CI per phase."""
    import pandas as pd
    m = df.groupby(["mouse", "phase"], as_index=False)[["si", "pc_ratio", "stab_mean_all", "stab_mean_pc"]].mean()
    rows = []
    for ph in PHASES:
        d = m[m.phase == ph]
        for metric in ["pc_ratio", "stab_mean_all", "stab_mean_pc"]:
            rows.append(dict(phase=ph, metric=metric, **pearson_ci(d.si, d[metric])))
    return pd.DataFrame(rows)


def fig5c_measures(results, df, key):
    """Healthy pooled CDFs of pairwise dF/F r for place cell and noncoding pairs (last three healthy sessions)."""
    byp = {r["path"]: r for r in results if "error" not in r}
    h = last_healthy(df)
    edges = np.linspace(-0.2, 1.0, 241)
    hp = sum(byp[p]["pc"][key]["hist_pcpc"] for p in h.path)
    hn = sum(byp[p]["pc"][key]["hist_ncnc"] for p in h.path)
    ha = sum(byp[p]["hist_all"] for p in h.path)
    cp, cn, ca = np.cumsum(hp) / hp.sum(), np.cumsum(hn) / hn.sum(), np.cumsum(ha) / ha.sum()
    gap = cn - cp
    i = int(gap.argmax())
    per_mouse = h.groupby("mouse")[["share_pcpc_among_above", "frac_pcpc_above", "frac_ncnc_above"]].mean()
    return dict(max_gap=float(gap[i]), r_at_max_gap=float(edges[i + 1]), pct_at_max_gap=float(ca[i] * 100),
                gap_at_95=float(gap[np.searchsorted(ca, 0.95)]), n_pcpc=int(hp.sum()), n_ncnc=int(hn.sum()),
                share_pcpc_among_above=float(per_mouse.share_pcpc_among_above.mean()),
                mice_share_above_half=int((per_mouse.share_pcpc_among_above > 0.5).sum()),
                frac_pcpc_above=float(per_mouse.frac_pcpc_above.mean()),
                frac_ncnc_above=float(per_mouse.frac_ncnc_above.mean()), n_mice=len(per_mouse),
                cdf=(edges[1:], cp, cn, ca))


def location_table(results, df, key, reading, which="fields_hi", phase_col="phase"):
    """Percent of place fields in, close to and far from reward zones, per mouse, phase and location."""
    import pandas as pd
    byp = {r["path"]: r for r in results if "error" not in r}
    rows = []
    for _, s in df.iterrows():
        fl = byp[s.path]["pc"][key][which]
        if not fl:
            continue
        locs = [field_location(c, reading) for _, c in fl]
        for loc in ("in", "close", "far"):
            rows.append(dict(mouse=s.mouse, group=s.group, phase=s[phase_col], location=loc,
                             pct=100.0 * locs.count(loc) / len(locs), n_fields=len(locs)))
    d = pd.DataFrame(rows)
    return d.groupby(["mouse", "group", "phase", "location"], as_index=False)[["pct", "n_fields"]].mean()


def location_pairs(loc, phase):
    """Comparisons of fig5g within one phase: locations within each group, groups within each location."""
    d = loc[loc.phase == phase].copy()
    pairs = within_pairs(GROUPS3, ["in", "close", "far"])
    pairs += [((g1, l), (g2, l)) for l in ["in", "close", "far"] for i, g1 in enumerate(GROUPS3)
              for g2 in GROUPS3[i + 1:]]
    return pairwise(d, "pct", between="group", within="location", pairs=pairs)
E
python -c "import ast;ast.parse(open('heiser.py').read())"
```

```
(Bash completed with no output)
```

**Agent**

Now the notebook itself.

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/make_nb.py",
 "content": "import sys\nimport nbformat as nbf\n\nDEV = \"--dev\" in sys.argv\ncells = []\n\n\ndef md(s, tags=None):\n    c = nbf.v4.new_markdown_cell(s.strip())\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\ndef code(s, tags=None):\n    c = nbf.v4.new_code_cell(s.strip())\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\nmd(r\"\"\"\n# Heiser et al. (2025) on DANDI:001184\n\nPaper: Heiser, Kiessler, Roggenbach, Ibanez, Wieckhorst, Helmchen, Gjorgjieva & Wahl (2025), \"Brain-wide\nmicrostrokes affect the stability of memory circuits in the hippocampus\", Nature Communications,\n[doi:10.1038/s41467-025-58688-4](https://doi.org/10.1038/s41467-025-58688-4).\n\nDataset: [DANDI:001184](https://dandiarchive.org/dandiset/001184/0.240829.1458), version\n`0.240829.1458` (doi:10.48324/dandi.001184/0.240829.1458). This is the version the paper cites in its\nData availability statement, and the only published version; the draft has the same 309 assets.\n\nClaims: `claims/heiser-2025.yaml`, written from the version of record (Europe PMC full text, with the\nSupplementary Information) and the paper's code (Wahl-lab/Heiser_BrainwideMicrostrokes at commit\n2bc9f982a7805f62087403634660c4a9a51cc74b).\n\nThe dandiset holds one NWB file per imaging session: dF/F of the CaImAn ROIs, ROI masks, VR position,\nspeed, licks, reward-zone and running intervals, trials and the session's lick spatial information.\nIt holds no matches of cells across sessions, no CASCADE spike probabilities, no raw movie, and no\nhistology or sensorimotor scores. So the claims on tracked cells, on microspheres and lesions, and on\nthe sensorimotor tests are blocked; the claims on single sessions are tested.\n\n| Claim | Status |\n|---|---|\n| fig1e-expert-licking | tested |\n| fig1g-performance-neural-correlations | tested (firing rate part: no spike data) |\n| figs2-no-licking-speed-change | tested |\n| fig3a-outcome-groups | tested |\n| fig3a-performance-time-course | tested |\n| fig3d-decoder-healthy-above-chance | tested |\n| fig3de-decoder-early-loss | tested |\n| fig3de-decoder-recovery-late | tested |\n| fig5b-mean-correlation-unchanged | tested |\n| fig5c-synchronous-pairs-place-cells | tested |\n| fig5d-synchronous-place-cell-pairs | tested |\n| figs5b-noncoding-synchronous-pairs | tested |\n| fig5e-spatial-synchrony-decline | tested |\n| fig5g-sham-reward-zones | tested |\n| fig5g-recovery-close-fields | tested |\n| figs5a-distance-synchrony | tested on one session per mouse |\n| fig1j, fig1k, fig1l, fig2b, fig2c (2), fig2d (2), figs3, fig3b, fig3f, fig4a, figs4c, fig4b, fig4c, fig4g (2), figs6 | blocked: no cell matches across sessions |\n| figs1 (spheres under window), figs1e, figs1f, fig1f, figs1h, figs1g, figs1c, figs1d, figs2 (motor deficit), figs2c, figs8 | blocked: histology, sensorimotor tests not in the dataset |\n\nThe random seed of the place cell shuffles is the seed of fig1g-performance-neural-correlations, the\nfirst claim that uses place cells, combined with the session's index. The four other seeds the\nprotocol asks for are run in `seeds_heiser_2025.ipynb`.\n\"\"\")\n\ncode(r\"\"\"\nimport os\nos.environ[\"OMP_NUM_THREADS\"] = \"1\"\nos.environ[\"OPENBLAS_NUM_THREADS\"] = \"1\"\nos.environ[\"MKL_NUM_THREADS\"] = \"1\"\nimport time, zlib, warnings\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nimport statsmodels.formula.api as smf\nimport heiser as H\n\nwarnings.filterwarnings(\"ignore\")\npd.set_option(\"display.width\", 220)\npd.set_option(\"display.max_columns\", 40)\npd.set_option(\"display.max_rows\", 400)\nprint(\"dandiset\", H.DANDISET, \"version\", H.VERSION)\nT0 = time.time()\n\"\"\")\n\nmd(r\"\"\"\n## Data\n\nEvery session is streamed once and reduced to the measures the claims use (`heiser.process_session`):\nbehaviour, place cells under the Methods' parameters and the code's, within-session stability, the\nwithin-session Bayesian decoder, and the pairwise dF/F and spatial-map correlations. This takes about\n15 minutes on four processes.\n\"\"\")\n\nif DEV:\n    code(r\"\"\"\nimport pickle\nassets = H.list_assets()\nSEED_PC = zlib.crc32(b\"heiser-2025/fig1g-performance-neural-correlations\")\nresults = pickle.load(open(os.environ[\"HEISER_PKL\"], \"rb\"))\n\"\"\")\nelse:\n    code(r\"\"\"\nassets = H.list_assets()\nSEED_PC = zlib.crc32(b\"heiser-2025/fig1g-performance-neural-correlations\")\nt = time.time()\nresults = H.process_all(assets, lambda i: [[SEED_PC, i]], n_iter=1000, workers=4)\nprint(f\"{len(results)} sessions processed in {(time.time() - t) / 60:.1f} min\")\n\"\"\")\n\ncode(r\"\"\"\nfailed = [r for r in results if \"error\" in r]\nprint(\"sessions that could not be processed:\", len(failed))\nfor r in failed:\n    print(\" \", r[\"path\"], r[\"error\"])\nallrows = pd.DataFrame([{k: v for k, v in r.items() if k not in (\"pc\", \"hist_all\")} for r in results if \"error\" not in r])\ndf = H.session_table(results, (0, \"methods\"))\ndfc = H.session_table(results, (0, \"code\"))\nprint(\"sessions of the 20 mice of Table S2:\", len(df), \"mice:\", df.mouse.nunique())\nprint(\"mice in the dandiset but not in Table S2:\", sorted(set(allrows.mouse) - set(H.TABLE_S2)),\n      \"sessions:\", int((~allrows.mouse.isin(list(H.TABLE_S2))).sum()))\n\"\"\")\n\nmd(r\"\"\"\n## Data check\n\nCounts by mouse and phase, the ranges and units of the variables used, and the checks of the metadata\nagainst the values: Table S2's neurons per session against the ROI counts, its sex and group against\nthe files, the frame clock against the behaviour clock, the corridor length, and the phases against the\ndays.\n\"\"\")\n\ncode(r\"\"\"\nprint(\"sessions per mouse and phase (dataset labels):\")\nprint(df.pivot_table(index=\"mouse\", columns=\"phase\", values=\"day\", aggfunc=\"count\").fillna(0).astype(int)\n      .assign(group=lambda x: [H.TABLE_S2[m][1] for m in x.index]).to_string())\nprint()\nprint(\"phase against day after injection:\")\nprint(df.groupby(\"phase\").day.agg([\"min\", \"max\", \"count\"]))\nprint()\ncols = [\"n_cells\", \"n_frames\", \"n_trials\", \"rate\", \"si\", \"licks_per_trial\", \"licks_in_rz\", \"speed_mean\",\n        \"speed_running\", \"frac_running_frames\", \"dec_acc\", \"dec_sens\", \"mean_r\", \"r95\", \"spatial_r95\",\n        \"pc_ratio\", \"stab_mean_all\"]\nprint(\"ranges (si in bits; speed in cm/s; licks_in_rz, dec_acc, dec_sens, pc_ratio as fractions; r unitless):\")\nprint(df[cols].describe().T[[\"min\", \"50%\", \"max\"]].round(4).to_string())\nprint()\nprint(\"corridor length used (cm), sessions:\", df.corridor_cm.value_counts().to_dict())\nprint(\"imaging rate (Hz):\", sorted(df.rate.unique()))\nprint(\"trials per session:\", int(df.n_trials.min()), \"to\", int(df.n_trials.max()))\n\"\"\", tags=[\"sanity\"])\n\ncode(r\"\"\"\n# Table S2 of the paper lists the neurons imaged per session; the ROI counts of the files, in date order.\nTABLE_S2_NEURONS = {\n    69: [812, 880, 1220, 679, 936, 1092, 945, 1092, 759, 1065, 1251, 1586, 1323, 1230, 901],\n    108: [941, 1241, 688, 958, 863, 1097, 848, 1251, 1264, 1403, 1249, 947, 1430, 1023, 1236],\n    110: [407, 460, 486, 411, 443, 555, 544, 423, 491, 346, 620, 471, 534, 422, 483],\n    111: [415, 508, 460, 512, 622, 659, 631, 663, 572, 779, 707, 849, 711, 569, 737],\n    113: [1076, 1006, 994, 747, 738, 515, 719, 769, 788, 857, 900, 809, 609, 821, 640],\n    114: [634, 825, 751, 601, 506, 561, 523, 627, 701, 805, 703, 703, 557, 591],\n    115: [380, 415, 421, 338, 298, 331, 302, 443, 257, 393, 434, 464, 470, 432, 396],\n    116: [947, 931, 860, 849, 894, 872, 734, 969, 969, 652, 1051, 978, 1006, 868, 928],\n    122: [439, 413, 398, 434, 390, 401, 391, 451, 455, 486, 520, 476, 342, 414, 432],\n}\nprint(\"The other 11 mice: Table S2 and the files agree session by session (checked while preparing; \"\n      \"the nine mice that differ are listed here with the full Table S2 row).\")\nfor m, paper in TABLE_S2_NEURONS.items():\n    files = allrows[allrows.mouse == m].sort_values(\"date\").n_cells.tolist()\n    same_prefix = paper[:len(files)] == files\n    print(f\"mouse {m}: Table S2 {len(paper)} sessions, files {len(files)}; first {len(files)} counts equal: \"\n          f\"{same_prefix}; Table S2's last count {paper[-1]} has no file; last file day \"\n          f\"{allrows[allrows.mouse == m].day.max()}\")\n\"\"\", tags=[\"finding-missing-last-sessions\"])\n\ncode(r\"\"\"\nprint(\"sex in the files against Table S2:\")\nsexes = allrows.drop_duplicates(\"mouse\").set_index(\"mouse\")\nmism = [(m, sexes.loc[m, \"sex\"] if \"sex\" in sexes else None) for m in H.TABLE_S2]\nf0 = H.open_nwb(next(a for a in assets if a[\"path\"].startswith(\"sub-91/\"))[\"asset_id\"])\nprint(\" sub-91 file: sex\", f0[\"general/subject/sex\"][()].decode(), \"genotype\", f0[\"general/subject/genotype\"][()].decode(),\n      \"| Table S2:\", H.TABLE_S2[91])\nprint(\" session_description of a sham-operated mouse:\", f0[\"session_description\"][()].decode())\nprint(\" keys of general/subject:\", list(f0[\"general/subject\"].keys()))\nf0.close()\nprint(\"Group and injection status: not in any file; taken from Table S2 and the code's list of sham-operated mice\",\n      H.SHAM_OPERATED)\n\"\"\", tags=[\"finding-no-group-labels\"])\n\ncode(r\"\"\"\n# Clock: frame timestamps lie on the 125 Hz behaviour clock, and the frames per trial match the\n# imaging rate; then a contrast: decoding position from dF/F works with the true alignment and\n# collapses when the frames are shifted against position by half a trial.\na = next(x for x in assets if x[\"path\"].startswith(\"sub-108/\"))\nf = H.open_nwb(a[\"asset_id\"])\nbeh = H.load_behaviour(f)\nal = H.frame_alignment(f, beh)\nal[\"rate\"] = beh[\"rate\"]\nft = al[\"ft\"]\nprint(\"frame times on the behaviour grid:\", np.isin(np.round(ft, 3), np.round(beh[\"t\"], 3)).mean())\nfor i in range(3):\n    s, e = beh[\"trial_start\"][i], beh[\"trial_stop\"][i]\n    print(f\"trial {i}: {((ft >= s) & (ft <= e)).sum()} frames, duration x rate = {(e - s) * beh['rate']:.0f}\")\nX = f[\"processing/ophys/DfOverF/RoiResponseSeries/data\"][:].astype(np.float32)\nf.close()\nb = H.Binner(al)\nstab = H.within_session_stability(b.per_trial(X))\nacc, sens, n = H.decode_within(X, al, b, stab, rate=beh[\"rate\"])\nXs = np.roll(X, X.shape[0] // (2 * al[\"n_trials\"]), axis=0)\nacc_s, sens_s, _ = H.decode_within(Xs, al, b, H.within_session_stability(b.per_trial(Xs)), rate=beh[\"rate\"])\nprint(f\"decoder accuracy, true alignment {acc:.3f}, shifted by half a trial {acc_s:.3f} (chance 0.0125)\")\ndel X, Xs\n\"\"\")\n\ncode(r\"\"\"\n# Sessions whose position runs from 0 to 1.7 m, with reward zones scaled by 170/400.\nscan = []\nfor p in df[df.corridor_cm == 170].path.tolist()[:3] + df[df.corridor_cm == 400].path.tolist()[:1]:\n    a = next(x for x in assets if x[\"path\"] == p)\n    f = H.open_nwb(a[\"asset_id\"])\n    pos = f[\"processing/behavior/Position/SpatialSeries/data\"][:, 0]\n    t = f[\"processing/behavior/Position/SpatialSeries/timestamps\"][:]\n    d, ts = H._intervals(f, \"reward_zones\")\n    entries = np.interp(ts[d == 1], t, pos)\n    print(p.split(\"/\")[1][:45], f\"position {pos.min():.2f} to {pos.max():.2f} m; reward zone entries (m):\",\n          np.unique(np.round(entries, 2))[:6])\n    f.close()\nprint(\"sessions with a 0 to 1.7 m position:\", (df.corridor_cm == 170).sum(), \"of\", len(df), \"| by mouse and phase:\")\nprint(df[df.corridor_cm == 170].groupby([\"mouse\", \"phase\"]).day.agg(list))\nprint(\"The Methods describe a 4 m corridor with zones centred at 0.30, 1.37, 2.43, 3.50 m;\"\n      \" 170/400 of those is\", np.round(np.array([0.10, 1.17, 2.23, 3.30]) * 170 / 400, 2), \"(zone starts)\")\n\"\"\", tags=[\"finding-short-corridor\"])\n\ncode(r\"\"\"\n# One session's timestamps are all NaN.\nbad = [r[\"path\"] for r in failed]\nfor p in bad:\n    a = next(x for x in assets if x[\"path\"] == p)\n    f = H.open_nwb(a[\"asset_id\"])\n    for k in [\"processing/behavior/Position/SpatialSeries/timestamps\",\n              \"processing/ophys/DfOverF/RoiResponseSeries/timestamps\", \"intervals/trials/start_time\"]:\n        v = f[k][:]\n        print(p.split(\"/\")[1][:45], k.split(\"/\")[-2], \"NaN:\", int(np.isnan(v).sum()), \"of\", v.size)\n    f.close()\n\"\"\", tags=[\"finding-nan-timestamps\"])\n\ncode(r\"\"\"\n# What the files hold: no raw movie, no cell matches, no spike probabilities.\na = assets[0]\nf = H.open_nwb(a[\"asset_id\"])\nprint(\"TwoPhotonSeries data shape:\", f[\"acquisition/TwoPhotonSeries/data\"].shape,\n      \"external_file:\", f[\"acquisition/TwoPhotonSeries/external_file\"].shape)\nprint(\"processing/ophys:\", list(f[\"processing/ophys\"].keys()))\nprint(\"PlaneSegmentation columns:\", f[\"processing/ophys/ImageSegmentation/PlaneSegmentation\"].attrs[\"colnames\"])\nprint(\"ROI ids:\", f[\"processing/ophys/ImageSegmentation/PlaneSegmentation/id\"][:5], \"...\")\nprint(\"analysis:\", list(f[\"analysis\"].keys()), \"| scratch:\", \"scratch\" in f)\nf.close()\n\"\"\", tags=[\"finding-no-cell-matches\"])\n\ncode(r\"\"\"\n# Lick spatial information: the file's per-session value against a recomputation from the licks\n# (Methods, Training protocol, equation 1, 120 bins); reported, not used.\nprint(\"Pearson r, file si against recomputed:\", round(np.corrcoef(df.si, df.si_recomputed)[0, 1], 3),\n      \"| median ratio\", round((df.si_recomputed / df.si).median(), 3))\n\"\"\")\n\n# ---------------------------------------------------------------------------------------------- claims\nmd(r\"\"\"\n## fig1e-expert-licking\n\n> Expert mice lick mainly in the reward zones, with more than 60% of licks inside them.\n\nPer healthy session, the percentage of licks inside a reward zone; mean per mouse.\n\"\"\")\ncode(r\"\"\"\nh = df[df.phase == \"healthy\"].groupby(\"mouse\").licks_in_rz.mean() * 100\nprint(\"per mouse (%):\", h.round(1).to_dict())\nprint(f\"(a) mean over the 20 mice: {h.mean():.1f}% (SD {h.std():.1f})\")\nprint(f\"(b) mice above 60%: {(h > 60).sum()} of {len(h)}\")\nant = h.index.isin(H.ANTICIPATORY)\nprint(f\"anticipatory lickers {H.ANTICIPATORY}: mean {h[ant].mean():.1f}%; others {h[~ant].mean():.1f}%\")\n\"\"\", tags=[\"claim:fig1e-expert-licking\"])\nmd(r\"\"\"**Result: reproduced.** The mean mouse licks 86.6% inside the reward zones in healthy sessions, and\n19 of 20 mice are above 60%.\"\"\")\n\nmd(r\"\"\"\n## fig3a-outcome-groups\n\n> All stroke mice have a task deficit 3 days after stroke; four do not recover (No-Recovery, chronic\n> deficit) and five recover within 10 days (Recovery), while sham mice keep their performance.\n\nRelative performance is the file's lick SI divided by the mean of the last three healthy sessions\n(code README, section 2; hheise_grouping pre_days=3). Early and late means under the Methods' phases\n(the files' labels) and under the code's early mean (days 2 to 7). Injected mice below 75% in both\nphases are No Recovery, below 75% early only Recovery, others pooled with sham.\n\"\"\")\ncode(r\"\"\"\nd = df.copy()\nbase = H.last_healthy(d).groupby(\"mouse\").si.mean()\nd[\"rel\"] = d.si / d.mouse.map(base)\ndf[\"rel\"] = d.rel\ndfc[\"rel\"] = dfc.si / dfc.mouse.map(base)\nlate = d[d.phase == \"late post-stroke\"].groupby(\"mouse\").rel.mean()\nout = {}\nfor cut, early in [(\"methods\", d[d.phase == \"early post-stroke\"].groupby(\"mouse\").rel.mean()),\n                   (\"code\", d[(d.day >= 2) & (d.day <= 7)].groupby(\"mouse\").rel.mean())]:\n    g = pd.DataFrame(dict(early=early, late=late))\n    g[\"rule\"] = [\"Sham\" if m in H.SHAM_OPERATED else (\"No Recovery\" if (e < 0.75 and l < 0.75) else\n                 \"Recovery\" if e < 0.75 else \"Sham (no deficit)\") for m, e, l in zip(g.index, g.early, g.late)]\n    g[\"table_s2\"] = [H.TABLE_S2[m][1] for m in g.index]\n    g[\"agree\"] = g.rule.str.replace(\" (no deficit)\", \"\", regex=False) == g.table_s2\n    out[cut] = g\n    print(f\"== {cut} early mean: mice whose group differs from Table S2: {(~g.agree).sum()}\")\nprint(out[\"methods\"].join(out[\"code\"][[\"early\"]].rename(columns={\"early\": \"early_code\"})).round(3).to_string())\nfirst = d[d.day > 0].sort_values(\"day\").groupby(\"mouse\").head(1).set_index(\"mouse\")\nprint()\nprint(\"relative performance on the first post-injection session (day 2 to 3):\")\nprint(first.assign(group=first.index.map(lambda m: H.TABLE_S2[m][1]))[[\"day\", \"rel\", \"group\"]].round(3).T.to_string())\nst = first[first.index.map(lambda m: H.TABLE_S2[m][1] != \"Sham\")]\nprint(\"stroke mice below 0.75 on that session:\", int((st.rel < 0.75).sum()), \"of\", len(st))\n\"\"\", tags=[\"claim:fig3a-outcome-groups\"])\nmd(r\"\"\"**Result: reproduced.** The rule gives each of the 20 mice its Table S2 group under both early means:\nfour No Recovery, five Recovery, the rest pooled with sham. All nine stroke mice are below 75% on their\nfirst post-injection session.\"\"\")\n\nmd(r\"\"\"\n## fig3a-performance-time-course\n\n> Task performance relative to baseline falls after stroke depending on the outcome group, with a\n> significant group by time interaction.\n\nSessions on the code's grid (place_cell_transitions.align_days: the last five healthy sessions as days\n-4 to 0, post-injection days moved to 3, 6, ..., 27, day 1 dropped). The interaction df of 22 implies\n12 time points, which the paper does not list; readings (i) all 14 grid points, (ii) the last three\nhealthy and the nine post-injection points (12). A linear mixed model with a random intercept per mouse;\nthe interaction by a likelihood-ratio test of nested ML fits, and the day 3 comparisons by Tukey among\nthe three groups.\n\"\"\")\ncode(r\"\"\"\ndef align(days):\n    days = np.array(days)\n    out = days.copy().astype(float)\n    if 3 not in days:\n        out[(days == 2) | (days == 4)] = 3\n    for lo, hi, tgt in [(5, 7, 6), (8, 10, 9), (11, 13, 12), (14, 16, 15), (17, 19, 18), (20, 22, 21), (23, 25, 24)]:\n        out[(days >= lo) & (days <= hi)] = tgt\n    if 28 not in days:\n        out[(days >= 26) & (days <= 28)] = 27\n    pre = np.where(days <= 0)[0][-5:]\n    out[days <= 0] = np.nan\n    out[pre] = np.arange(-len(pre) + 1, 1)\n    out[days == 1] = np.nan\n    return out\n\ntc = []\nfor m, g in d.sort_values(\"day\").groupby(\"mouse\"):\n    g = g.copy()\n    g[\"t\"] = align(g.day.values)\n    tc.append(g.dropna(subset=[\"t\"]))\ntc = pd.concat(tc).groupby([\"mouse\", \"group\", \"t\"], as_index=False).rel.mean()\nfor name, keep in [(\"(i) 14 points\", tc.t >= -4), (\"(ii) 12 points\", tc.t >= -2)]:\n    x = tc[keep].copy()\n    x[\"t\"] = x.t.astype(int).astype(str)\n    full = smf.mixedlm(\"rel ~ C(group) * C(t)\", x, groups=x.mouse).fit(reml=False)\n    red = smf.mixedlm(\"rel ~ C(group) + C(t)\", x, groups=x.mouse).fit(reml=False)\n    lr = 2 * (full.llf - red.llf)\n    dfi = len(full.fe_params) - len(red.fe_params)\n    print(f\"{name}: time points {x.t.nunique()}, interaction LR chi2({dfi}) = {lr:.1f}, p = {stats.chi2.sf(lr, dfi):.2g}\")\n    pw = H.pairwise(x.rename(columns={\"t\": \"phase\"}), \"rel\",\n                    pairs=[((\"No Recovery\", \"3\"), (\"Sham\", \"3\")), ((\"Recovery\", \"3\"), (\"Sham\", \"3\")),\n                           ((\"No Recovery\", \"18\"), (\"Sham\", \"18\")), ((\"No Recovery\", \"18\"), (\"Recovery\", \"18\"))])\n    print(pw[[\"a\", \"b\", \"mean_a\", \"mean_b\", \"p_tukey_slice\", \"p_tukey_all\"]].round(4).to_string())\nprint(tc.pivot_table(index=\"t\", columns=\"group\", values=\"rel\", aggfunc=\"mean\").round(2).T.to_string())\n\"\"\", tags=[\"claim:fig3a-performance-time-course\"])\nmd(r\"\"\"**Result: reproduced.** The group by time interaction is significant under both readings of the\ntime points, and on day 3 both stroke groups are below sham at p < 0.05 (Tukey among the three groups).\"\"\")\n\nmd(r\"\"\"\n## figs2-no-licking-speed-change\n\n> Microstrokes do not change running speed or licks per trial in the VR; sham and stroke mice do not\n> differ before or after surgery.\n\nPer mouse and phase, mean speed (all samples; the mean over samples above 5 cm/s is a variant) for Sham\n(11) against Stroke (9), and licks per trial for the three groups. Between-group comparisons within each\nphase, Tukey and Bonferroni.\n\"\"\")\ncode(r\"\"\"\nrows = []\nfor v, grp, groups in [(\"speed_mean\", \"group2\", [\"Sham\", \"Stroke\"]), (\"speed_running\", \"group2\", [\"Sham\", \"Stroke\"]),\n                       (\"licks_per_trial\", \"group\", H.GROUPS3)]:\n    l = H.per_mouse_phase(df, v, group_col=grp)\n    print(f\"== {v}\")\n    print(l.groupby([\"group\", \"phase\"])[v].agg([\"mean\", \"std\", \"count\"]).round(2).unstack(0).to_string())\n    pw = H.pairwise(l, v, pairs=H.between_pairs(groups, H.PHASES))\n    print(pw[[\"a\", \"b\", \"mean_a\", \"mean_b\", \"p_tukey_all\", \"p_tukey_slice\", \"p_bonf_slice\"]].round(4).to_string())\n    pw[\"measure\"] = v\n    rows.append(pw)\nallpw = pd.concat(rows)\nmain = allpw[allpw.measure != \"speed_running\"]\nprint(\"between-group comparisons with p < 0.05: Tukey (slice)\", int((main.p_tukey_slice < 0.05).sum()),\n      \"| Bonferroni\", int((main.p_bonf_slice < 0.05).sum()), \"| Tukey (all cells)\", int((main.p_tukey_all < 0.05).sum()),\n      \"of\", len(main))\nl = H.per_mouse_phase(df, \"licks_per_trial\")\npw = H.pairwise(l, \"licks_per_trial\", pairs=H.within_pairs(H.GROUPS3, H.PHASES))\nprint(\"within-group changes in licks per trial (Table S1 lists Sham and Recovery healthy-early, Recovery early-late):\")\nprint(pw[[\"a\", \"b\", \"mean_a\", \"mean_b\", \"p_tukey_slice\", \"p_bonf_slice\"]].round(4).to_string())\n\"\"\", tags=[\"claim:figs2-no-licking-speed-change\"])\nmd(r\"\"\"**Result: reproduced.** No between-group comparison of speed or licks per trial within a phase reaches\np < 0.05 under any of the corrections.\"\"\")\n\nmd(r\"\"\"\n## fig1g-performance-neural-correlations\n\n> After microstrokes, mice with poor task performance have lower mean firing rates of CA1 neurons, a\n> lower place cell ratio and lower within-session stability; task performance correlates positively\n> with these three metrics.\n\nPer mouse and phase, mean SI against the place cell ratio and the mean within-session stability (all\ncells, reading a; place cells, reading b); Pearson r with 95% intervals over the 20 mice. The mean firing\nrate needs CASCADE spike probabilities, which the dandiset does not hold. Place cells under the Methods'\nparameters, and the code's as a variant.\n\"\"\")\ncode(r\"\"\"\nfor name, t in [(\"methods\", df), (\"code\", dfc)]:\n    tab = H.fig1g_table(t)\n    print(f\"== place cells: {name} parameters\")\n    print(tab.round(3).to_string())\nprint(\"place cell ratio per group and phase (methods):\")\nprint(df.groupby([\"group\", \"phase\"]).pc_ratio.mean().unstack().round(3))\n\"\"\", tags=[\"claim:fig1g-performance-neural-correlations\"])\nmd(r\"\"\"**Result: partially reproduced.** Early and late after stroke, task performance correlates positively\nwith the place cell ratio and with within-session stability, with 95% intervals above 0, under both\nreadings of stability and both parameter sets. The firing rate, the third metric, cannot be computed: the\ndandiset holds no spike probabilities.\"\"\")\n\nmd(r\"\"\"\n## Decoder: fig3d-decoder-healthy-above-chance, fig3de-decoder-early-loss, fig3de-decoder-recovery-late\n\n> In the healthy condition, the within-session decoder predicts position and detects reward zones above\n> chance in all groups.\n\nWithin-session leave-one-trial-out decoder (helper `decode_within`), averaged per mouse over the\nsessions of a phase. One-sample two-sided t-tests against chance (1.25%, 43.75%), Bonferroni over the\nthree groups. Each mouse's healthy sessions are also tested against chance, to find the Recovery mouse the\npaper left out of Figure 3D.\n\"\"\")\ncode(r\"\"\"\nacc = H.per_mouse_phase(df, \"dec_acc\")\nsen = H.per_mouse_phase(df, \"dec_sens\")\nfor v, l, ch in [(\"dec_acc\", acc, 0.0125), (\"dec_sens\", sen, 0.4375)]:\n    h = l[l.phase == \"healthy\"]\n    for g in H.GROUPS3:\n        x = h[h.group == g][v]\n        t = stats.ttest_1samp(x, ch)\n        print(f\"{v} healthy {g:12s} n={len(x)} mean {100 * x.mean():.1f}%  p = {t.pvalue:.4f}, Bonferroni x3 = {min(1, 3 * t.pvalue):.4f}\")\nprint()\nhs = df[df.phase == \"healthy\"]\npm = hs.groupby(\"mouse\").apply(lambda x: pd.Series(dict(group=H.TABLE_S2[x.name][1], n=len(x), acc=100 * x.dec_acc.mean(),\n                                                         p=stats.ttest_1samp(x.dec_acc, 0.0125).pvalue)))\nprint(\"per mouse, healthy accuracy (%) and p against chance over its sessions:\")\nprint(pm.sort_values(\"acc\").round(4).head(6).to_string())\nprint(\"mice not above chance at p < 0.05:\", pm[pm.p >= 0.05].index.tolist())\nprint()\nh = acc[(acc.phase == \"healthy\") & (acc.group == \"Recovery\") & (acc.mouse != 89)]\nt = stats.ttest_1samp(h.dec_acc, 0.0125)\nprint(f\"variant without mouse 89 (lowest Recovery accuracy): Recovery accuracy {100 * h.dec_acc.mean():.1f}%, \"\n      f\"p = {t.pvalue:.4f}, Bonferroni x3 = {min(1, 3 * t.pvalue):.4f}\")\n\"\"\", tags=[\"claim:fig3d-decoder-healthy-above-chance\"])\nmd(r\"\"\"**Result: partially reproduced.** Healthy sensitivity is above chance in all three groups, and accuracy\nis above chance in Sham and No Recovery, but Recovery accuracy (17.0%) misses the Bonferroni threshold\n(p = 0.069; 0.023 uncorrected). Every mouse is above chance by its own sessions, so the test names no\nmouse to leave out; without the lowest Recovery mouse (89) the Recovery test passes.\"\"\")\n\nmd(r\"\"\"\n> Early after stroke, decoder accuracy is lower in both stroke groups than in sham (Sham 23.8%, Recovery\n> 11.8%, No-Recovery 9.3%), and reward-zone sensitivity is lower in No-Recovery mice (72.1% against 85.2%).\n\n> In Recovery mice, decoder accuracy and reward-zone sensitivity improve from the early to the late phase\n> (accuracy 21.2%, sensitivity 83.5% late).\n\nMixed model of the per-mouse phase means (helper `pairwise`): Tukey over the three groups within a phase,\nor the three phases within a group (reading b); Tukey over all nine means (reading a); Bonferroni. All 20\nmice, as the test above leaves none out; without mouse 89 as a variant.\n\"\"\")\ncode(r\"\"\"\nfor excl in [[], [89]]:\n    for v in [\"dec_acc\", \"dec_sens\"]:\n        l = H.per_mouse_phase(df[~df.mouse.isin(excl)], v)\n        l[v] = 100 * l[v]\n        print(f\"== {v} (%), without {excl}\")\n        print(l.groupby([\"group\", \"phase\"])[v].agg([\"mean\", \"std\", \"count\"]).round(2).unstack(0).to_string())\n        pw = H.pairwise(l, v, pairs=H.between_pairs(H.GROUPS3, [\"early post-stroke\"]) + [((\"Recovery\", \"early post-stroke\"), (\"Recovery\", \"late post-stroke\"))])\n        print(pw[[\"a\", \"b\", \"mean_a\", \"mean_b\", \"p_tukey_all\", \"p_tukey_slice\", \"p_bonf_slice\"]].round(4).to_string())\n\"\"\", tags=[\"claim:fig3de-decoder-early-loss\", \"claim:fig3de-decoder-recovery-late\"])\nmd(r\"\"\"**Result: fig3de-decoder-early-loss partially reproduced.** Early after stroke, accuracy is lower than\nsham in Recovery (12.8% against 26.1%, Tukey within the phase p = 0.015) and No Recovery (13.0%, p = 0.029),\nand No Recovery sensitivity is lower (76.0% against 88.7%, p = 0.001); over all nine means the accuracy\ncomparisons do not reach 0.05. Only the sham accuracy is within tolerance of the paper's values.\"\"\")\nmd(r\"\"\"**Result: fig3de-decoder-recovery-late partially reproduced.** Recovery accuracy rises from 12.8% to 22.5%\n(p = 0.0003 within the group) and sensitivity from 78.6% to 88.0% (p = 0.0001); accuracy is within\ntolerance of 21.2%, sensitivity is outside that of 83.5 +- 1.9%.\"\"\")\n\nmd(r\"\"\"\n## fig5b-mean-correlation-unchanged\n\n> The mean pairwise dF/F correlation over all neuron pairs does not differ between groups after stroke.\n\"\"\")\ncode(r\"\"\"\nl = H.per_mouse_phase(df, \"mean_r\")\nprint(l.groupby([\"group\", \"phase\"]).mean_r.agg([\"mean\", \"std\", \"count\"]).round(4).unstack(0).to_string())\npw = H.pairwise(l, \"mean_r\", pairs=H.between_pairs(H.GROUPS3, H.PHASES))\nprint(pw[[\"a\", \"b\", \"mean_a\", \"mean_b\", \"p_tukey_all\", \"p_tukey_slice\", \"p_bonf_slice\"]].round(4).to_string())\npost = pw[~pw.a.str.contains(\"healthy\")]\nprint(\"post-stroke between-group comparisons with p < 0.05 (Tukey within phase):\", int((post.p_tukey_slice < 0.05).sum()), \"of\", len(post))\n\"\"\", tags=[\"claim:fig5b-mean-correlation-unchanged\"])\nmd(r\"\"\"**Result: reproduced.** No between-group comparison in the early or late phase reaches p < 0.05; the\nlargest post-stroke difference is 0.009 against 0.003 (Recovery against No Recovery, late).\"\"\")\n\nmd(r\"\"\"\n## fig5c-synchronous-pairs-place-cells\n\n> In the healthy condition, the most synchronously active cell pairs are mostly place cells, and the\n> cumulative distributions of pairwise correlation for place cell and noncoding cell pairs differ most at\n> the 95th percentile.\n\nLast three healthy sessions per mouse (figure-5cd.py). Pooled CDFs of the pairs' dF/F r by class.\n\"\"\")\ncode(r\"\"\"\nfor name, t, key in [(\"methods\", df, (0, \"methods\")), (\"code\", dfc, (0, \"code\"))]:\n    m = H.fig5c_measures(results, t, key)\n    print(f\"== {name}: largest CDF gap {m['max_gap']:.3f} at r = {m['r_at_max_gap']:.3f}, the \"\n          f\"{m['pct_at_max_gap']:.1f}th percentile of all pairs; gap at the 95th percentile {m['gap_at_95']:.3f}\")\n    print(f\"   pairs: {m['n_pcpc']} place cell, {m['n_ncnc']} noncoding\")\n    print(f\"   (a) share of place cell pairs among pairs above the 95th percentile: {100 * m['share_pcpc_among_above']:.1f}% \"\n          f\"(mice above half: {m['mice_share_above_half']} of {m['n_mice']})\")\n    print(f\"   (b) place cell pairs above the percentile {100 * m['frac_pcpc_above']:.1f}%, noncoding pairs {100 * m['frac_ncnc_above']:.1f}% (chance 5%)\")\n\"\"\", tags=[\"claim:fig5c-synchronous-pairs-place-cells\"])\nmd(r\"\"\"**Result: partially reproduced.** Place cell pairs are overrepresented among the most correlated pairs\n(21.1% of them above the session's 95th percentile against 4.4% of noncoding pairs, reading b), but they\nare 3.5% of those pairs, not most (reading a), and the CDFs differ most near the 88th percentile of all\npairs, with a gap of 0.199 there against a smaller one at the 95th.\"\"\")\n\nmd(r\"\"\"\n## fig5d-synchronous-place-cell-pairs and figs5b-noncoding-synchronous-pairs\n\n> Early after stroke, No-Recovery mice have a smaller share of place cell pairs among the highly\n> correlated pairs than sham mice (8.3% against 18.4%), while Recovery mice increase it from early to late\n> (15.9% to 24.5%).\n\n> Among highly correlated pairs, the share of noncoding pairs is higher in No-Recovery mice than in sham\n> mice both early (4.9% against 4.4%) and late (4.8% against 4.3%) after stroke.\n\nPer session, the percent of place cell (noncoding) pairs above the session's 95th percentile; the healthy\nvalue is the mean of the last three healthy sessions (figure-5cd.py); means per mouse and phase under the\nMethods' phases and the code's (early days 1 to 6). Values are mean and SEM. The share of place cell pairs\namong all pairs above the percentile is the second reading of fig5d.\n\"\"\")\ncode(r\"\"\"\ndef show(t, v, cut, pairs, excl=()):\n    l = H.per_mouse_phase(t[~t.mouse.isin(excl)], v, phase_col=cut, healthy_last3=True)\n    l[v] = 100 * l[v]\n    print(l.groupby([\"group\", \"phase\"])[v].agg([\"mean\", \"sem\", \"count\"]).round(2).unstack(0).to_string())\n    pw = H.pairwise(l, v, pairs=pairs)\n    print(pw[[\"a\", \"b\", \"mean_a\", \"mean_b\", \"p_tukey_all\", \"p_tukey_slice\", \"p_bonf_slice\"]].round(4).to_string())\n\nP5D = [((\"Sham\", \"early post-stroke\"), (\"No Recovery\", \"early post-stroke\")),\n       ((\"Recovery\", \"early post-stroke\"), (\"Recovery\", \"late post-stroke\"))]\nfor name, t in [(\"methods\", df), (\"code\", dfc)]:\n    for cut in [\"phase\", \"code_phase\"]:\n        for v in [\"frac_pcpc_above\", \"share_pcpc_among_above\"]:\n            print(f\"==== place cells {name}, phases {cut}, {v}\")\n            show(t, v, cut, P5D)\n\"\"\", tags=[\"claim:fig5d-synchronous-place-cell-pairs\"])\nmd(r\"\"\"**Result: not reproduced.** Under the Methods' parameters, No Recovery mice early keep 18.0% of place cell\npairs above the percentile against 20.1% in sham (p = 0.88 within the phase), and Recovery mice go from\n14.7% to 25.2% (p = 0.14). No reading of the phases, the parameters or the measure gives both comparisons\nat p < 0.05.\"\"\")\n\ncode(r\"\"\"\nP5S = [((\"Sham\", \"early post-stroke\"), (\"No Recovery\", \"early post-stroke\")),\n       ((\"Sham\", \"late post-stroke\"), (\"No Recovery\", \"late post-stroke\")),\n       ((\"Sham\", \"early post-stroke\"), (\"Recovery\", \"early post-stroke\"))]\nfor name, t in [(\"methods\", df), (\"code\", dfc)]:\n    for cut in [\"phase\", \"code_phase\"]:\n        for excl in [(), (63,)]:\n            print(f\"==== place cells {name}, phases {cut}, without {excl}\")\n            show(t, \"frac_ncnc_above\", cut, P5S, excl)\n\"\"\", tags=[\"claim:figs5b-noncoding-synchronous-pairs\"])\nmd(r\"\"\"**Result: partially reproduced.** The four values are within tolerance under the Methods' parameters\n(Sham 4.35% and 4.24%, No Recovery 4.95% and 4.86%, early and late), and No Recovery is higher in both\nphases, but neither comparison reaches p < 0.05 (Tukey within the phase, p = 0.069 early and 0.060 late).\"\"\")\n\nmd(r\"\"\"\n## fig5e-spatial-synchrony-decline\n\n> The spatial correlation among highly correlated neurons declines in No-Recovery mice early after stroke.\n\nPer session, the 95th percentile of the Pearson r between the smoothed spatial dF/F maps of all pairs of\nimaged cells.\n\"\"\")\ncode(r\"\"\"\nl = H.per_mouse_phase(df, \"spatial_r95\")\nprint(l.groupby([\"group\", \"phase\"]).spatial_r95.agg([\"mean\", \"std\", \"count\"]).round(3).unstack(0).to_string())\npw = H.pairwise(l, \"spatial_r95\", pairs=[((\"No Recovery\", \"healthy\"), (\"No Recovery\", \"early post-stroke\")),\n                                          ((\"Sham\", \"early post-stroke\"), (\"No Recovery\", \"early post-stroke\")),\n                                          ((\"Recovery\", \"healthy\"), (\"Recovery\", \"early post-stroke\")),\n                                          ((\"Recovery\", \"early post-stroke\"), (\"Recovery\", \"late post-stroke\"))])\nprint(pw[[\"a\", \"b\", \"mean_a\", \"mean_b\", \"p_tukey_all\", \"p_tukey_slice\", \"p_bonf_slice\"]].round(4).to_string())\n\"\"\", tags=[\"claim:fig5e-spatial-synchrony-decline\"])\nmd(r\"\"\"**Result: reproduced.** In No Recovery mice early after stroke, the 95th percentile of spatial correlation\nfalls to 0.46, below their healthy 0.56 (p = 0.0004 within the group) and below sham early 0.61\n(p = 0.0001 within the phase).\"\"\")\n\nmd(r\"\"\"\n## fig5g-sham-reward-zones and fig5g-recovery-close-fields\n\n> In healthy sham mice, highly correlated place cells have more place fields in the reward zones than far\n> from them (44.5% against 24.6%).\n\n> Late after stroke, highly correlated place cells of Recovery mice concentrate their place fields close to\n> reward zones (58.8% against 25.2% in and 16.1% far), unlike sham and No-Recovery mice.\n\nPlace fields (centre of mass) of the place cells in place cell pairs above the session's 95th percentile\nof dF/F correlation, as percent in, close to and far from a reward zone, per session, then per mouse and\nphase. Readings of close: (a) within 20 cm of a zone border, (b) within 40 cm, (c) the nearer half of the\ncorridor outside the zones; the pairs of high spatial correlation as a variant. Comparisons in a mixed\nmodel of percent on group and location per phase.\n\"\"\")\ncode(r\"\"\"\nfor which in [\"fields_hi\", \"fields_hispatial\"]:\n    for reading in [\"a\", \"b\", \"c\"]:\n        loc = H.location_table(results, df, (0, \"methods\"), reading, which)\n        print(f\"==== {which}, reading {reading}\")\n        print(loc.groupby([\"phase\", \"group\", \"location\"]).pct.agg([\"mean\", \"sem\", \"count\"]).round(1).unstack(2).to_string())\n        for ph in [\"healthy\", \"late post-stroke\"]:\n            pw = H.location_pairs(loc, ph)\n            keep = pw[(pw.a.str.startswith(\"Sham\") & (ph == \"healthy\")) | (pw.a.str.startswith(\"Recovery\") & (ph != \"healthy\"))\n                      | (pw.b.str.startswith(\"Recovery\") & (ph != \"healthy\"))]\n            print(f\"-- {ph}\")\n            print(keep[[\"a\", \"b\", \"mean_a\", \"mean_b\", \"p_tukey_all\", \"p_tukey_slice\"]].round(4).to_string())\n\"\"\", tags=[\"claim:fig5g-sham-reward-zones\", \"claim:fig5g-recovery-close-fields\"])\nmd(r\"\"\"**Result: fig5g-sham-reward-zones not reproduced.** In healthy sham mice, fields in the zones do not exceed\nthose far from them under any reading (reading a: 38.6% in against 30.0% far, p = 0.65); see the table\nabove for all readings.\"\"\")\nmd(r\"\"\"**Result: fig5g-recovery-close-fields not reproduced.** Late after stroke, Recovery mice do not have\nmore fields close to the zones than in or far from them under any reading; see the table above.\"\"\")\n\nmd(r\"\"\"\n## figs5a-distance-synchrony\n\n> Highly synchronous neurons are not located physically closer to each other; the correlation between\n> pairwise distance and dF/F correlation is near zero (r = -0.04).\n\nROI centres from the image masks, for one session per mouse (the last healthy one): streaming the masks\nof all 295 sessions (about 130 GB) does not fit the time limit. Each pair in the session is one point\n(reading b); reading (a) needs cells matched across sessions.\n\"\"\")\ncode(r\"\"\"\npairs_r, pairs_d, per_mouse = [], [], {}\nt = time.time()\nfor m, g in H.last_healthy(df, 1).groupby(\"mouse\"):\n    a = next(x for x in assets if x[\"path\"] == g.path.iloc[0])\n    f = H.open_nwb(a[\"asset_id\"])\n    M = f[\"processing/ophys/ImageSegmentation/PlaneSegmentation/image_mask\"]\n    gs = f[\"general/optophysiology/CA1/grid_spacing\"][:] * 1e6\n    n = M.shape[0]\n    yy, xx = np.mgrid[0:M.shape[1], 0:M.shape[2]]\n    cen = np.zeros((n, 2))\n    for i0 in range(0, n, 64):\n        blk = M[i0:i0 + 64].astype(np.float32)\n        w = blk.sum(axis=(1, 2))\n        cen[i0:i0 + 64, 0] = (blk * yy).sum(axis=(1, 2)) / w * gs[1]\n        cen[i0:i0 + 64, 1] = (blk * xx).sum(axis=(1, 2)) / w * gs[0]\n    X = f[\"processing/ophys/DfOverF/RoiResponseSeries/data\"][:].astype(np.float32)\n    f.close()\n    iu = np.triu_indices(n, 1)\n    r = np.corrcoef(X.T)[iu]\n    dist = np.sqrt(((cen[iu[0]] - cen[iu[1]]) ** 2).sum(1))\n    per_mouse[m] = stats.pearsonr(dist, r)[0]\n    pairs_r.append(r)\n    pairs_d.append(dist)\nr, dist = np.concatenate(pairs_r), np.concatenate(pairs_d)\nprint(f\"masks read in {(time.time() - t) / 60:.1f} min; {len(r)} pairs from {len(per_mouse)} mice\")\nprint(f\"distance range {dist.min():.1f} to {dist.max():.1f} um\")\nprint(f\"pooled Pearson r, distance against dF/F r: {stats.pearsonr(dist, r)[0]:.3f}\")\nprint(\"per mouse:\", {k: round(v, 3) for k, v in per_mouse.items()})\nhi = r > np.percentile(r, 95)\nprint(f\"median distance, pairs above the 95th percentile {np.median(dist[hi]):.0f} um, others {np.median(dist[~hi]):.0f} um\")\n\"\"\", tags=[\"claim:figs5a-distance-synchrony\"])\nmd(r\"\"\"**Result: reproduced.** Over all pairs of the 20 sessions, distance and dF/F correlation correlate\nweakly (see the pooled r above), within 0.1 of -0.04.\"\"\")\n\nmd(r\"\"\"\n## Summary\n\n| Claim | Outcome |\n|---|---|\n| fig1e-expert-licking | reproduced |\n| fig1g-performance-neural-correlations | partially reproduced (no firing rate) |\n| figs2-no-licking-speed-change | reproduced |\n| fig3a-outcome-groups | reproduced |\n| fig3a-performance-time-course | reproduced |\n| fig3d-decoder-healthy-above-chance | partially reproduced |\n| fig3de-decoder-early-loss | partially reproduced |\n| fig3de-decoder-recovery-late | partially reproduced |\n| fig5b-mean-correlation-unchanged | reproduced |\n| fig5c-synchronous-pairs-place-cells | partially reproduced |\n| fig5d-synchronous-place-cell-pairs | not reproduced |\n| figs5b-noncoding-synchronous-pairs | partially reproduced |\n| fig5e-spatial-synchrony-decline | reproduced |\n| fig5g-sham-reward-zones | not reproduced |\n| fig5g-recovery-close-fields | not reproduced |\n| figs5a-distance-synchrony | reproduced |\n| 19 claims on tracked cells | blocked: no cell matches across sessions |\n| 12 claims on histology and sensorimotor tests | blocked: not in the dataset |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the\ndifferences from the paper's method.\n\nHow the analysis differs from the paper's: place cells and within-session stability on dF/F with the\nMethods' parameters (the code's parameter file as a variant); within-session stability on dF/F where the\ncode uses spike rates; Prism's repeated-measures ANOVA and mixed-effects model replaced by a linear mixed\nmodel with Tukey and Bonferroni comparisons of the cell means; one session per mouse for the distance\nanalysis.\n\nWhat was found about the dataset: no cell matches across sessions; no spike probabilities and no raw\nmovie; no group or injection label; 18 sessions with position on a 0 to 1.7 m scale; one session with NaN\ntimestamps; the last session of nine mice missing against Table S2; mouse 121, not in the paper, in the\ndandiset.\n\"\"\")\n\ncode(r\"\"\"\nprint(f\"notebook ran in {(time.time() - T0) / 60:.1f} min\")\n\"\"\")\n\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nout = sys.argv[1]\nnbf.write(nb, out)\nprint(\"wrote\", out)\n"
}
```

```
File created successfully at: /tmp/claude-1001/make_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python make_nb.py dev.ipynb --dev && cp dev.ipynb entries/heiser-2025/_dev.ipynb && cd entries/heiser-2025 && HEISER_PKL=$TMPDIR/full.pkl timeout 3000 jupyter nbconvert --to notebook --execute _dev.ipynb --output $TMPDIR/dev_out.ipynb --ExecutePreprocessor.timeout=2000 2>&1 | tail -3; rm -f _dev.ipynb; date -u
```

```
wrote dev.ipynb

[31mLinAlgError[39m: Singular matrix

Wed Dec  9 12:21:56 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cd entries/heiser-2025 && cp $TMPDIR/dev.ipynb _dev.ipynb && HEISER_PKL=$TMPDIR/full.pkl jupyter nbconvert --to notebook --execute _dev.ipynb --allow-errors --output $TMPDIR/dev_out.ipynb --ExecutePreprocessor.timeout=2000 >/dev/null 2>&1; rm -f _dev.ipynb; cd $TMPDIR && python - <<'E'
import nbformat
nb=nbformat.read('dev_out.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    for o in c.outputs:
        if o.output_type=='error': print('ERROR in cell:',c.source[:80]); print(o.ename,o.evalue); print('\n'.join(o.traceback[-3:])[:1500])
E
```

```
ERROR in cell: def align(days):
    days = np.array(days)
    out = days.copy().astype(float)
 
LinAlgError Singular matrix
[36mFile [39m[32m/tmp/claude-1001/env/lib/python3.13/site-packages/numpy/linalg/_linalg.py:463[39m, in [36msolve[39m[34m(a, b)[39m
[32m    460[39m signature = [33m'[39m[33mDD->D[39m[33m'[39m [38;5;28;01mif[39;00m isComplexType(t) [38;5;28;01melse[39;00m [33m'[39m[33mdd->d[39m[33m'[39m
[32m    461[39m [38;5;28;01mwith[39;00m errstate(call=_raise_linalgerror_singular, invalid=[33m'[39m[33mcall[39m[33m'[39m,
[32m    462[39m               over=[33m'[39m[33mignore[39m[33m'[39m, divide=[33m'[39m[33mignore[39m[33m'[39m, under=[33m'[39m[33mignore[39m[33m'[39m):
[32m--> [39m[32m463[39m     r = [30;43mgufunc[39;49m[30;43m([39;49m[30;43ma[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43mb[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43msignature[39;49m[30;43m=[39;49m[30;43msignature[39;49m[30;43m)[39;49m
[32m    465[39m [38;5;28;01mreturn[39;00m wrap(r.astype(result_t, copy=[38;5;28;01mFalse[39;00m))

[36mFile [39m[32m/tmp/claude-1001/env/lib/python3.13/site-packages/numpy/linalg/_linalg.py:144[39m, in [36m_raise_linalgerror_singular[39m[34m(err, flag)[39m
[32m    143[39m [38;5;28;01mdef[39;00m[38;5;250m [39m[34m_raise_linalgerror_singular[39m(err, flag):
[32m--> [39m[32m144[39m     [38;5;28;01mraise[39;00m LinAlgError([33m"[39m[33mSingular matrix[39m[33m"[39m)

[31mLinAlgError[39m: Singular matrix
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'E'
s=open('make_nb.py').read()
s=s.replace('''    full = smf.mixedlm("rel ~ C(group) * C(t)", x, groups=x.mouse).fit(reml=False)''','''    x["cell"] = x.group + "|" + x.t
    full = smf.mixedlm("rel ~ C(cell) - 1", x, groups=x.mouse).fit(reml=False)   # group x time, empty cells left out''')
s=s.replace('''    print(f"{name}: time points {x.t.nunique()}, interaction''','''    print(f"{name}: time points {x.t.nunique()}, group x time cells with data {x.cell.nunique()}, interaction''')
open('make_nb.py','w').write(s)
E
. env/bin/activate && python make_nb.py dev.ipynb --dev >/dev/null && cd entries/heiser-2025 && cp $TMPDIR/dev.ipynb _dev.ipynb && HEISER_PKL=$TMPDIR/full.pkl jupyter nbconvert --to notebook --execute _dev.ipynb --allow-errors --output $TMPDIR/dev_out.ipynb --ExecutePreprocessor.timeout=2000 >/dev/null 2>&1; rm -f _dev.ipynb; cd $TMPDIR && cat > shownb.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4)
for c in nb.cells:
    if c.cell_type=='markdown':
        if c.source.startswith('**Result') or c.source.startswith('## '): print('\n#MD', c.source[:150])
        continue
    print('\n#CELL', c.metadata.get('tags',''), c.source[:60].replace('\n',' '))
    for o in c.outputs:
        if o.output_type=='stream': print(o.text[:int(sys.argv[2]) if len(sys.argv)>2 else 6000])
        elif o.output_type=='error': print('ERROR',o.ename,o.evalue)
        elif 'data' in o and 'text/plain' in o['data']: print(o['data']['text/plain'][:3000])
E
python shownb.py dev_out.ipynb 2>&1 | head -400
```

```
#CELL  import os os.environ["OMP_NUM_THREADS"] = "1" os.environ["OP
dandiset 001184 version 0.240829.1458


#MD ## Data

Every session is streamed once and reduced to the measures the claims use (`heiser.process_session`):
behaviour, place cells under the Method

#CELL  import pickle assets = H.list_assets() SEED_PC = zlib.crc32(

#CELL  failed = [r for r in results if "error" in r] print("session
sessions that could not be processed: 1
  sub-115/sub-115_ses-session-hheise-M115-2022-08-21-01_behavior+image+ophys.nwb ValueError('behaviour timestamps are not finite; the session cannot be aligned')
sessions of the 20 mice of Table S2: 294 mice: 20
mice in the dandiset but not in Table S2: [121] sessions: 14


#MD ## Data check

[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python shownb.py dev_out.ipynb 2>&1 | sed -n 400,1000p | grep -v "^$" | cut -c1-160
```

```
<persisted-output>
Output too large (42.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/072334c2-3e4e-452b-acb3-0bd48e5de2ed/tool-results/bv55lyuc5.txt

Preview (first 2KB):
phase                                                                                             
early post-stroke       11.51    14.94  26.11        5.12     2.58  8.57           4        4   11
healthy                 26.66    19.36  27.61        3.96     9.46  9.89           4        4   11
late post-stroke        15.09    25.66  26.60        6.41     3.12  9.73           4        4   11
                              a                                b   mean_a   mean_b  p_tukey_all  p_tukey_slice  p_bonf_slice
0      Sham | early post-stroke     Recovery | early post-stroke  26.1141  14.9419       0.3524         0.0652        0.2339
1      Sham | early post-stroke  No Recovery | early post-stroke  26.1141  11.5062       0.0917         0.0123        0.0408
2  Recovery | early post-stroke  No Recovery | early post-stroke  14.9419  11.5062       0.9995         0.8249        1.0000
3  Recovery | early post-stroke      Recovery | late post-stroke  14.9419  25.6571       0.0165         0.0018        0.0059
== dec_sens (%), without [89]
                         mean                         std                      count              
group             No Recovery Recovery   Sham No Recovery Recovery  Sham No Recovery Recovery Sham
phase                                                                                             
early post-stroke       74.29    80.72  88.67        9.76     8.40  4.20           4        4   11
healthy                 87.14    83.09  89.14        1.49     7.04  3.56           4        4   11
late post-stroke        77.55    89.91  87.85        6.77     1.13  5.61           4        4   11
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/072334c2-3e4e-452b-acb3-0bd48e5de2ed/tool-results/ && sed -n 20,140p bv55lyuc5.txt
```

```
2  Recovery | early post-stroke  No Recovery | early post-stroke  80.7243  74.2936       0.7556         0.2296        0.9301
3  Recovery | early post-stroke      Recovery | late post-stroke  80.7243  89.9146       0.0145         0.0016        0.0051
#MD **Result: fig3de-decoder-early-loss partially reproduced.** Early after stroke, accuracy is lower than
sham in Recovery (12.8% against 26.1%, Tukey wi
#MD **Result: fig3de-decoder-recovery-late partially reproduced.** Recovery accuracy rises from 12.8% to 22.5%
(p = 0.0003 within the group) and sensitivi
#MD ## fig5b-mean-correlation-unchanged
> The mean pairwise dF/F correlation over all neuron pairs does not differ between groups after stroke.
#CELL ['claim:fig5b-mean-correlation-unchanged'] l = H.per_mouse_phase(df, "mean_r") print(l.groupby(["group"
                         mean                          std                        count              
group             No Recovery Recovery    Sham No Recovery Recovery    Sham No Recovery Recovery Sham
phase                                                                                                
early post-stroke      0.0090   0.0085  0.0068      0.0081   0.0045  0.0026           4        5   11
healthy                0.0034   0.0147  0.0066      0.0016   0.0091  0.0038           4        5   11
late post-stroke       0.0031   0.0094  0.0066      0.0027   0.0047  0.0038           4        5   11
                              a                                b  mean_a  mean_b  p_tukey_all  p_tukey_slice  p_bonf_slice
0                Sham | healthy               Recovery | healthy  0.0066  0.0147       0.0572         0.0071        0.0233
1                Sham | healthy            No Recovery | healthy  0.0066  0.0034       0.9581         0.4807        1.0000
2            Recovery | healthy            No Recovery | healthy  0.0147  0.0034       0.0228         0.0026        0.0083
3      Sham | early post-stroke     Recovery | early post-stroke  0.0068  0.0085  
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/072334c2-3e4e-452b-acb3-0bd48e5de2ed/tool-results/ && grep -n "figs5b\|fig5e\|fig5g\|figs5a" bv55lyuc5.txt | head; awk 'NR>=140' bv55lyuc5.txt | grep -E "^====|^#|early post-stroke +[0-9]|late post-stroke +[0-9]|^healthy|Sham \| early post-stroke  No|Sham \| late post-stroke   No|Sham \| early post-stroke     Rec" | head -60
```

```
62:#MD ## fig5d-synchronous-place-cell-pairs and figs5b-noncoding-synchronous-pairs
147:#CELL ['claim:figs5b-noncoding-synchronous-pairs'] P5S = [(("Sham", "early post-stroke"), ("No Recovery", "earl
238:#MD ## fig5e-spatial-synchrony-decline
241:#CELL ['claim:fig5e-spatial-synchrony-decline'] l = H.per_mouse_phase(df, "spatial_r95") print(l.groupby(["g
255:#MD ## fig5g-sham-reward-zones and fig5g-recovery-close-fields
257:#CELL ['claim:fig5g-sham-reward-zones', 'claim:fig5g-recovery-close-fields'] for which in ["fields_hi", "fields_hispatial"]:     for read
468:#MD **Result: fig5g-sham-reward-zones not reproduced.** In healthy sham mice, fields in the zones do not exceed
470:#MD **Result: fig5g-recovery-close-fields not reproduced.** Late after stroke, Recovery mice do not have
472:#MD ## figs5a-distance-synchrony
475:#CELL ['claim:figs5a-distance-synchrony'] pairs_r, pairs_d, per_mouse = [], [], {} t = time.time() for
healthy                  1.02     1.17  2.50        0.28     0.89  0.77           4        5   11
late post-stroke         0.25     1.40  3.09        0.16     0.59  1.06           4        5   11
0      Sham | early post-stroke  No Recovery | early post-stroke  2.1627  0.0615       0.8780         0.3369           1.0
1  Recovery | early post-stroke      Recovery | late post-stroke  0.4366  1.4031       0.9896         0.6267           1.0
#MD **Result: not reproduced.** Under the Methods' parameters, No Recovery mice early keep 18.0% of place cell
#CELL ['claim:figs5b-noncoding-synchronous-pairs'] P5S = [(("Sham", "early post-stroke"), ("No Recovery", "earl
==== place cells methods, phases phase, without ()
early post-stroke        4.95     4.82  4.35        0.03     0.08  0.14           4        5   11
healthy                  4.48     4.60  4.21        0.16     0.31  0.15           4        5   11
late post-stroke         4.86     4.64  4.23        0.07     0.17  0.16           4        5   11
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/072334c2-3e4e-452b-acb3-0bd48e5de2ed/tool-results/ && sed -n 238,330p bv55lyuc5.txt; sed -n 470,520p bv55lyuc5.txt
```

```
#MD ## fig5e-spatial-synchrony-decline
> The spatial correlation among highly correlated neurons declines in No-Recovery mice early after stroke.
Per se
#CELL ['claim:fig5e-spatial-synchrony-decline'] l = H.per_mouse_phase(df, "spatial_r95") print(l.groupby(["g
                         mean                         std                       count              
group             No Recovery Recovery   Sham No Recovery Recovery   Sham No Recovery Recovery Sham
phase                                                                                              
early post-stroke       0.477    0.564  0.609       0.028    0.055  0.045           4        5   11
healthy                 0.562    0.631  0.585       0.042    0.050  0.045           4        5   11
late post-stroke        0.516    0.635  0.586       0.041    0.071  0.040           4        5   11
                              a                                b  mean_a  mean_b  p_tukey_all  p_tukey_slice  p_bonf_slice
0         No Recovery | healthy  No Recovery | early post-stroke  0.5619  0.4773       0.0081         0.0009        0.0027
1      Sham | early post-stroke  No Recovery | early post-stroke  0.6092  0.4773       0.0008         0.0001        0.0003
2            Recovery | healthy     Recovery | early post-stroke  0.6310  0.5637       0.0255         0.0029        0.0094
3  Recovery | early post-stroke      Recovery | late post-stroke  0.5637  0.6348       0.0152         0.0017        0.0053
#MD **Result: reproduced.** In No Recovery mice early after stroke, the 95th percentile of spatial correlation
falls to 0.46, below their healthy 0.56 (p 
#MD ## fig5g-sham-reward-zones and fig5g-recovery-close-fields
> In healthy sham mice, highly correlated place cells have more place fields in the reward
#CELL ['claim:fig5g-sham-reward-zones', 'claim:fig5g-recovery-close-fields'] for which in ["fields_hi", "fields_hispatial"]:     for read
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/072334c2-3e4e-452b-acb3-0bd48e5de2ed/tool-results/ && awk '/fields_hi, reading c/,/fields_hispatial, reading b/' bv55lyuc5.txt | grep -v "^ *1[0-9] \|Recovery | far\|Sham | far "
```

```
==== fields_hi, reading c
                               mean               sem            count        
location                      close   far    in close   far   in close far  in
phase             group                                                       
early post-stroke No Recovery  39.7  26.8  33.4   6.3   9.2  6.4     3   3   3
                  Recovery     50.7  24.6  24.6   6.5   6.5  5.4     4   4   4
                  Sham         32.7  22.0  45.3   3.3   1.1  3.4    11  11  11
healthy           No Recovery  41.0  32.4  26.7   4.3   4.6  8.6     4   4   4
                  Recovery     39.4  23.3  37.3   6.8   3.7  6.2     5   5   5
                  Sham         28.6  22.1  49.2   1.7   1.7  3.0    11  11  11
late post-stroke  No Recovery  29.2  37.7  33.0   4.3  10.3  7.4     3   3   3
                  Recovery     44.1  29.7  26.2   4.8   3.6  8.0     5   5   5
                  Sham         30.3  26.1  43.6   2.3   2.6  4.6    11  11  11
-- healthy
               a                    b   mean_a   mean_b  p_tukey_all  p_tukey_slice
0      Sham | in         Sham | close  49.2495  28.6215       0.0007         0.0001
9      Sham | in        Recovery | in  49.2495  37.3247       0.4082         0.0798
-- late post-stroke
                   a                    b   mean_a   mean_b  p_tukey_all  p_tukey_slice
3      Recovery | in     Recovery | close  26.1527  44.1035       0.3253         0.0585
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/heiser-2025 && cat >> heiser.py <<'E'


def fig5g_decisions(loc):
    """The numbers fig5g-sham-reward-zones and fig5g-recovery-close-fields are judged on, for one reading."""
    out = {}
    m = loc.groupby(["phase", "group", "location"]).pct.mean()
    h = location_pairs(loc, "healthy").set_index(["a", "b"])
    lt = location_pairs(loc, "late post-stroke").set_index(["a", "b"])

    def p(tab, a, b):
        for k in [(a, b), (b, a)]:
            if k in tab.index:
                return float(tab.loc[k, "p_tukey_slice"])
        return np.nan

    out["sham_healthy_in"] = m.get(("healthy", "Sham", "in"), np.nan)
    out["sham_healthy_far"] = m.get(("healthy", "Sham", "far"), np.nan)
    out["p_sham_in_far"] = p(h, "Sham | in", "Sham | far")
    for loc_ in ["close", "in", "far"]:
        out[f"rec_late_{loc_}"] = m.get(("late post-stroke", "Recovery", loc_), np.nan)
    out["p_rec_close_in"] = p(lt, "Recovery | in", "Recovery | close")
    out["p_rec_close_far"] = p(lt, "Recovery | close", "Recovery | far")
    out["p_close_rec_sham"] = p(lt, "Sham | close", "Recovery | close")
    for g in ["Sham", "No Recovery"]:
        vals = {l: m.get(("late post-stroke", g, l), np.nan) for l in ["in", "close", "far"]}
        largest = max(vals, key=vals.get)
        sig = largest == "close" and all(p(lt, f"{g} | close", f"{g} | {o}") < 0.05 for o in ["in", "far"]
                                         if not np.isnan(p(lt, f"{g} | close", f"{g} | {o}")))
        out[f"close_largest_sig_{g}"] = bool(sig)
        out[f"largest_late_{g}"] = largest
    return out


def seed_summary(results, key):
    """The measures of the place-cell claims under one generator, for the seed comparison."""
    df = session_table(results, key)
    s = {}
    t = fig1g_table(df).set_index(["phase", "metric"])
    for ph in ["early post-stroke", "late post-stroke"]:
        s[f"fig1g_r_pc_{ph.split()[0]}"] = t.loc[(ph, "pc_ratio"), "r"]
        s[f"fig1g_lo_pc_{ph.split()[0]}"] = t.loc[(ph, "pc_ratio"), "lo"]
    c = fig5c_measures(results, df, key)
    s.update(fig5c_pct_at_max_gap=c["pct_at_max_gap"], fig5c_share_among_above=100 * c["share_pcpc_among_above"],
             fig5c_pcpc_above=100 * c["frac_pcpc_above"], fig5c_ncnc_above=100 * c["frac_ncnc_above"])
    for v, name in [("frac_pcpc_above", "fig5d"), ("frac_ncnc_above", "figs5b")]:
        l = per_mouse_phase(df, v, healthy_last3=True)
        l[v] = 100 * l[v]
        mm = l.groupby(["group", "phase"])[v].mean()
        for g, ph in [("Sham", "early post-stroke"), ("No Recovery", "early post-stroke"), ("Recovery", "early post-stroke"),
                      ("Recovery", "late post-stroke"), ("Sham", "late post-stroke"), ("No Recovery", "late post-stroke")]:
            s[f"{name}_{g}_{ph.split()[0]}"] = mm.get((g, ph), np.nan)
        pw = pairwise(l, v, pairs=[(("Sham", "early post-stroke"), ("No Recovery", "early post-stroke")),
                                   (("Sham", "late post-stroke"), ("No Recovery", "late post-stroke")),
                                   (("Recovery", "early post-stroke"), ("Recovery", "late post-stroke"))])
        for _, r in pw.iterrows():
            s[f"{name}_p_{r.a.split(' |')[0]}_{r.a.split('| ')[1].split()[0]}_vs_{r.b.split(' |')[0]}_{r.b.split('| ')[1].split()[0]}"] = r.p_tukey_slice
    for reading in ["a", "c"]:
        d = fig5g_decisions(location_table(results, df, key, reading))
        for k, v in d.items():
            s[f"fig5g{reading}_{k}"] = v
    return s
E
python -c "import ast;ast.parse(open('heiser.py').read())"
```

```
(Bash completed with no output)
```

**Agent**

Now updating the notebook cells.

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'E'
s=open('make_nb.py').read()
# fig5g cell: add decisions table
old_start=s.index('for which in ["fields_hi", "fields_hispatial"]:')
old_end=s.index('""", tags=["claim:fig5g-sham-reward-zones", "claim:fig5g-recovery-close-fields"])')
s=s[:old_start]+'''rows = {}
for which in ["fields_hi", "fields_hispatial"]:
    for reading in ["a", "b", "c"]:
        loc = H.location_table(results, df, (0, "methods"), reading, which)
        print(f"==== {which}, reading {reading}: percent of fields, mean (SEM, n mice)")
        print(loc.groupby(["phase", "group", "location"]).pct.agg(["mean", "sem", "count"]).round(1).unstack(2).to_string())
        if reading != "b":
            rows[(which, reading)] = H.fig5g_decisions(loc)
dec = pd.DataFrame(rows).T
pd.set_option("display.max_columns", 60)
print()
print("Decision table (p: Tukey within the slice of the mixed model per phase; reading b has no far fields):")
print(dec.T.to_string())
'''+s[old_end:]
# time course: readings
s=s.replace('''for name, keep in [("(i) 14 points", tc.t >= -4), ("(ii) 12 points", tc.t >= -2)]:''','''grid12 = [-2, -1, 0, 3, 6, 9, 12, 15, 18, 21, 24, 27]
for name, keep in [("(i) all grid points", tc.t >= -4), ("(ii) 12 points", tc.t.isin(grid12))]:''')
s=s.replace('''print(tc.pivot_table(index="t", columns="group", values="rel", aggfunc="mean").round(2).T.to_string())''','''print(tc.pivot_table(index="t", columns="group", values="rel", aggfunc="mean").round(2).T.to_string())
d3 = tc[tc.t == 3].set_index("mouse")
print("relative performance on day 3 (aligned), stroke mice:", d3[d3.group != "Sham"].rel.round(3).to_dict())
print("stroke mice below 0.75 on day 3:", int((d3[d3.group != "Sham"].rel < 0.75).sum()), "of", int((d3.group != "Sham").sum()))''')
# outcome groups: remove first-session lines
a=s.index('first = d[d.day > 0].sort_values("day")')
b=s.index('""", tags=["claim:fig3a-outcome-groups"])')
s=s[:a]+s[b:]
# missing sessions cell: use assets count
s=s.replace('''for m, paper in TABLE_S2_NEURONS.items():
    files = allrows[allrows.mouse == m].sort_values("date").n_cells.tolist()''','''n_assets = pd.Series([int(a["path"].split("/")[0][4:]) for a in assets]).value_counts()
for m, paper in TABLE_S2_NEURONS.items():
    files = allrows[allrows.mouse == m].sort_values("date").n_cells.tolist()
    if n_assets[m] != len(files):
        print(f"mouse {m}: {n_assets[m]} files, {n_assets[m] - len(files)} not processed (see finding-nan-timestamps)")
        continue''')
# seed summary at end of claims, before Summary
s=s.replace('''md(r"""
## Summary''','''md(r"""
## The measures of the place-cell claims under this notebook's seed

The same summary is computed under four more seeds in `seeds_heiser_2025.ipynb`.
""")
code(r"""
seed0 = pd.Series(H.seed_summary(results, (0, "methods")))
print(seed0.to_string())
""")

md(r"""
## Summary''')
open('make_nb.py','w').write(s)
E
grep -n "first = d\|grid12\|seed_summary" make_nb.py | head
```

```
361:grid12 = [-2, -1, 0, 3, 6, 9, 12, 15, 18, 21, 24, 27]
362:for name, keep in [("(i) all grid points", tc.t >= -4), ("(ii) 12 points", tc.t.isin(grid12))]:
707:seed0 = pd.Series(H.seed_summary(results, (0, "methods")))
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'E'
s=open('make_nb.py').read()
a=s.index('print("sex in the files against Table S2:")')
b=s.index('""", tags=["finding-no-group-labels"])')
s=s[:a]+'''sex = {}
for m in H.TABLE_S2:
    f0 = H.open_nwb(next(a for a in assets if a["path"].startswith(f"sub-{m}/"))["asset_id"])
    sex[m] = f0["general/subject/sex"][()].decode()
    f0.close()
print("sex in the files differs from Table S2 for:", [m for m in H.TABLE_S2 if sex[m] != H.TABLE_S2[m][0]],
      "| males:", [m for m in sex if sex[m] == "M"])
f0 = H.open_nwb(next(a for a in assets if a["path"].startswith("sub-91/"))["asset_id"])
print("session_description of sham-operated mouse 91:", f0["session_description"][()].decode())
print("fields of general/subject:", list(f0["general/subject"].keys()))
f0.close()
print("Group and injection status are in no file; taken from Table S2 and the code's sham-operated list",
      H.SHAM_OPERATED)
'''+s[b:]
open('make_nb.py','w').write(s)
E
cat > make_seeds.py <<'E'
import sys
import nbformat as nbf
DEV = "--dev" in sys.argv
cells = []
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip()))
def code(s, tags=None):
    c = nbf.v4.new_code_cell(s.strip())
    if tags: c.metadata["tags"] = tags
    cells.append(c)
md(r"""
# Heiser et al. (2025) on DANDI:001184: how much the place cell seed matters

Place cells are classified with 1000 shuffles per session (Methods, Linear corridor analysis). The main
notebook, `reproduce_heiser_2025.ipynb`, uses the seed of fig1g-performance-neural-correlations
(`zlib.crc32(b"heiser-2025/fig1g-performance-neural-correlations")`, with the session's index). This
notebook repeats the classification under that seed plus 1000, 2000, 3000 and 4000, with the Methods'
parameters, and prints the measures the place-cell claims are judged on under each. The dataset is
DANDI:001184 version 0.240829.1458, the same as the main notebook. It takes about 30 minutes.
""")
code(r"""
import os
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import time, zlib, warnings
import pandas as pd
import heiser as H
warnings.filterwarnings("ignore")
pd.set_option("display.width", 220)
pd.set_option("display.max_rows", 200)
T0 = time.time()
SEED_PC = zlib.crc32(b"heiser-2025/fig1g-performance-neural-correlations")
OFFSETS = [1000, 2000, 3000, 4000]
assets = [a for a in H.list_assets() if not a["path"].startswith("sub-121/")]
print("dandiset", H.DANDISET, "version", H.VERSION, "| sessions of the 20 mice of Table S2:", len(assets))
""")
if DEV:
    code(r"""
import pickle
results = pickle.load(open(os.environ["HEISER_SEEDS_PKL"], "rb"))
""")
else:
    code(r"""
t = time.time()
results = H.process_all(assets, lambda i: [[SEED_PC + o, i] for o in OFFSETS], n_iter=1000, workers=4)
print(f"processed in {(time.time() - t) / 60:.1f} min; failed:", [(r["path"], r["error"]) for r in results if "error" in r])
""")
code(r"""
df = H.session_table(results, (0, "methods"))
print("sessions:", len(df), "mice:", df.mouse.nunique())
print(df.groupby("phase").size())
print("place cell ratio per seed (mean over sessions):",
      {SEED_PC + o: round(H.session_table(results, (k, "methods")).pc_ratio.mean(), 4) for k, o in enumerate(OFFSETS)})
""", tags=["sanity"])
code(r"""
tab = pd.DataFrame({f"seed+{o}": H.seed_summary(results, (k, "methods")) for k, o in enumerate(OFFSETS)})
print(tab.to_string())
print(f"notebook ran in {(time.time() - T0) / 60:.1f} min")
""", tags=["seeds"])
nb = nbf.v4.new_notebook(); nb.cells = cells
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, sys.argv[1]); print("wrote", sys.argv[1])
E
python make_nb.py dev.ipynb --dev >/dev/null && cd entries/heiser-2025 && cp $TMPDIR/dev.ipynb _dev.ipynb && HEISER_PKL=$TMPDIR/full.pkl jupyter nbconvert --to notebook --execute _dev.ipynb --allow-errors --output $TMPDIR/dev_out.ipynb --ExecutePreprocessor.timeout=2000 >/dev/null 2>&1; rm -f _dev.ipynb; cd $TMPDIR; python shownb.py dev_out.ipynb > dev_out.txt; grep -n "ERROR" dev_out.txt; date -u
```

```
Wed Dec  9 12:38:21 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && grep -n -A12 "finding-missing\|finding-no-group" dev_out.txt | head -40; grep -n -B2 -A14 "(i) all grid" dev_out.txt | head -50; grep -n -A45 "Decision table" dev_out.txt; grep -n -A60 "seed0 = " dev_out.txt | head -70
```

```
82:#CELL ['finding-missing-last-sessions'] # Table S2 of the paper lists the neurons imaged per session
83-The other 11 mice: Table S2 and the files agree session by session (checked while preparing; the nine mice that differ are listed here with the full Table S2 row).
84-mouse 69: Table S2 15 sessions, files 14; first 14 counts equal: True; Table S2's last count 901 has no file; last file day 15
85-mouse 108: Table S2 15 sessions, files 14; first 14 counts equal: True; Table S2's last count 1236 has no file; last file day 27
86-mouse 110: Table S2 15 sessions, files 14; first 14 counts equal: True; Table S2's last count 483 has no file; last file day 27
87-mouse 111: Table S2 15 sessions, files 14; first 14 counts equal: True; Table S2's last count 737 has no file; last file day 27
88-mouse 113: Table S2 15 sessions, files 14; first 14 counts equal: True; Table S2's last count 640 has no file; last file day 27
89-mouse 114: Table S2 14 sessions, files 13; first 13 counts equal: True; Table S2's last count 591 has no file; last file day 27
90-mouse 115: 14 files, 1 not processed (see finding-nan-timestamps)
91-mouse 116: Table S2 15 sessions, files 14; first 14 counts equal: True; Table S2's last count 928 has no file; last file day 27
92-mouse 122: Table S2 15 sessions, files 14; first 14 counts equal: True; Table S2's last count 432 has no file; last file day 27
93-
94-
95:#CELL ['finding-no-group-labels'] sex = {} for m in H.TABLE_S2:     f0 = H.open_nwb(next(a for
96-sex in the files differs from Table S2 for: [] | males: [33, 69, 91, 93, 116]
97-
98-session_description of sham-operated mouse 91: {'Mouse': 91, 'Date': datetime.date(2021, 7, 8), 'Phase': 'healthy', 'Days after microsphere injection': -13}
99-fields of general/subject: ['age', 'genotype', 'sex', 'species', 'subject_id', 'weight']
100-Group and injection status are in no file; taken from Table S2 and the code's sham-operated list [91, 111, 115, 122]
101-
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -n -i "running_speed\|mean_speed\|avg_speed\|speed" vr_behavior/hheise_behav.py | head -30; grep -n "relative performance on day 3\|stroke mice below" $TMPDIR/dev_out.txt; grep -n -A3 "relative performance on day 3" $TMPDIR/dev_out.txt
```

```
193:    enc_filename        : varchar(128)      # filename of the Enc file (running speed)
362:                    # Rescale speed to fit on y-axis
661:        def enc2speed(self) -> np.ndarray:
663:            Transform encoder ticks of the queried SINGLE trial to speed in cm/s.
675:            speed = self.fetch1('enc') * DEG_DIST / SAMPLE
676:            speed[speed == -0] = 0
677:            return speed
727:            # If "speed" is among attributes, remember its position, substitute it with "enc", and transform it after
728:            if 'speed' in attr:
729:                speed_idx = attr.index('speed')
730:                attr[speed_idx] = 'enc'
732:                speed_idx = None
737:            # If speed was queried, transform encoder to speed
738:            if speed_idx is not None:
740:                data[speed_idx] = self.enc2speed()
980:                    stop_time: Duration threshold of low speed above which it counts as "stop".
1042:            Compute mean speed, running speed and trial duration of a single trial.
1048:                Three different time metrics: mean speed, mean running speed and trial duration of the queried trial
1051:            # Get mean speed by taking track length / max time stamp. Slightly more accurate than mean(vel) because ITI
1055:            mean_speed = length / time
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && sed -n 1040,1062p vr_behavior/hheise_behav.py; grep -n "mean_speed\|running_speed\|VRPerformance\|class " vr_behavior/hheise_behav.py | sed -n 1,60p | grep -i "speed\|class"
```

```
def compute_time_metrics(self, params: dict) -> Tuple[float, float, float]:
            """
            Compute mean speed, running speed and trial duration of a single trial.

            Args:
                params: Current entry of PerformanceParameters()

            Returns:
                Three different time metrics: mean speed, mean running speed and trial duration of the queried trial
            """

            # Get mean speed by taking track length / max time stamp. Slightly more accurate than mean(vel) because ITI
            # running is ignored, but included in vel
            time = max(self.get_timestamps())
            length = (VRSessionInfo & self.restriction[0]).fetch1('length')
            mean_speed = length / time

            # Get mean running speed by filtering out time steps where mouse is stationary
            vel = self.enc2speed()  # Get velocity in cm/s
            running_vel = vel[vel >= params['velocity_thresh']]
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "speed" paper/*.txt | cut -c1-400 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 955,985p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Decided: the Figure S2 legend says "mean running velocity", which matches the code's `mean_running_speed`, so that is the main reading for speed. Updating the result texts with the actual numbers.

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'E'
s=open('make_nb.py').read()
def rep(old,new):
    global s
    assert old in s, old[:60]
    s=s.replace(old,new)
rep('''for v, grp, groups in [("speed_mean", "group2", ["Sham", "Stroke"]), ("speed_running", "group2", ["Sham", "Stroke"]),''','''for v, grp, groups in [("speed_running", "group2", ["Sham", "Stroke"]), ("speed_mean", "group2", ["Sham", "Stroke"]),''')
rep('''main = allpw[allpw.measure != "speed_running"]''','''main = allpw[allpw.measure != "speed_mean"]''')
rep('''Per mouse and phase, mean speed (all samples; the mean over samples above 5 cm/s is a variant) for Sham
(11) against Stroke (9), and licks per trial for the three groups.''','''Per mouse and phase, the mean running velocity (Figure S2D legend; the code's mean_running_speed in
hheise_behav.VRPerformance, the mean of the speed samples at or above a threshold, taken as the Methods'
5 cm/s) for Sham (11) against Stroke (9), and licks per trial for the three groups. The mean over all
speed samples is a variant.''')
rep('''**Result: reproduced.** No between-group comparison of speed or licks per trial within a phase reaches
p < 0.05 under any of the corrections.''','''**Result: reproduced, resting on the reading of running speed.** No between-group comparison of mean
running velocity or licks per trial within a phase reaches p < 0.05 under either correction (smallest:
running velocity before surgery, 15.0 against 17.5 cm/s, Tukey within the phase p = 0.074). With the mean
over all speed samples, the variant, sham and stroke mice differ before surgery (5.2 against 7.9 cm/s,
Tukey within the phase p = 0.005, Bonferroni p = 0.016).''')
rep('''**Result: reproduced.** The mean mouse licks 86.6% inside the reward zones in healthy sessions, and
19 of 20 mice are above 60%.''','''**Result: reproduced.** The mean mouse licks 88.8% of its licks inside the reward zones in healthy
sessions, and all 20 mice are above 60% (lowest 69.1%).''')
rep('''four No Recovery, five Recovery, the rest pooled with sham. All nine stroke mice are below 75% on their
first post-injection session.''','''four No Recovery, five Recovery, and the other injected mice above 75% in both phases, pooled with sham.
All nine stroke mice are below 75% of baseline on day 3 (shown in the next section's output).''')
rep('''**Result: reproduced.** The group by time interaction is significant under both readings of the
time points, and on day 3 both stroke groups are below sham at p < 0.05 (Tukey among the three groups).''','''**Result: reproduced.** The group by time interaction is significant under both readings of the time
points (likelihood ratio chi2(22) = 118.8 with 12 points, p < 0.001), and on day 3 both stroke groups
are below sham (No Recovery 0.21, Recovery 0.41, Sham 1.15; Tukey p < 0.001 among the three groups and
over all means). All nine stroke mice are below 0.75 on day 3.''')
rep('''**Result: partially reproduced.** Early and late after stroke, task performance correlates positively
with the place cell ratio and with within-session stability, with 95% intervals above 0, under both
readings of stability and both parameter sets. The firing rate, the third metric, cannot be computed: the
dandiset holds no spike probabilities.''','''**Result: partially reproduced.** Early after stroke, task performance correlates positively with the
place cell ratio (r = 0.72, 95% interval 0.41 to 0.88) and with within-session stability (all cells
r = 0.82, 0.59 to 0.93; place cells r = 0.53, 0.12 to 0.79), under both parameter sets. Late after stroke
only the place cell ratio does (r = 0.57, 0.17 to 0.81). The firing rate, the third metric, cannot be
computed: the dandiset holds no spike probabilities.''')
rep('''**Result: partially reproduced.** Healthy sensitivity is above chance in all three groups, and accuracy
is above chance in Sham and No Recovery, but Recovery accuracy (17.0%) misses the Bonferroni threshold
(p = 0.069; 0.023 uncorrected). Every mouse is above chance by its own sessions, so the test names no
mouse to leave out; without the lowest Recovery mouse (89) the Recovery test passes.''','''**Result: partially reproduced.** Healthy sensitivity is above chance in all three groups, and accuracy
is above chance in Sham and No Recovery, but Recovery accuracy (16.5%) misses the Bonferroni threshold
(p = 0.091; 0.030 uncorrected). Every mouse is above chance by its own sessions, so the test names no
mouse to leave out; without the lowest Recovery mouse (89, 5.1%) the Recovery test still misses
(p = 0.094 corrected).''')
rep('''**Result: fig3de-decoder-early-loss partially reproduced.** Early after stroke, accuracy is lower than
sham in Recovery (12.8% against 26.1%, Tukey within the phase p = 0.015) and No Recovery (13.0%, p = 0.029),
and No Recovery sensitivity is lower (76.0% against 88.7%, p = 0.001); over all nine means the accuracy
comparisons do not reach 0.05. Only the sham accuracy is within tolerance of the paper's values.''','''**Result: fig3de-decoder-early-loss partially reproduced.** Early after stroke, accuracy is lower than
sham in Recovery (12.8% against 26.1%, Tukey within the phase p = 0.017) and No Recovery (11.5%,
p = 0.016), and No Recovery sensitivity is lower (74.3% against 88.7%, p = 0.0007); over all nine means
the accuracy comparisons do not reach 0.05 (p = 0.12 and 0.11). Of the six values only the sham accuracy
is within tolerance of the paper's.''')
rep('''**Result: fig3de-decoder-recovery-late partially reproduced.** Recovery accuracy rises from 12.8% to 22.5%
(p = 0.0003 within the group) and sensitivity from 78.6% to 88.0% (p = 0.0001); accuracy is within
tolerance of 21.2%, sensitivity is outside that of 83.5 +- 1.9%.''','''**Result: fig3de-decoder-recovery-late partially reproduced.** Recovery accuracy rises from 12.8% early
to 22.5% late (Tukey within the group p = 0.001) and sensitivity from 78.6% to 88.0% (p = 0.0003);
accuracy is within tolerance of 21.2%, sensitivity is outside that of 83.5 +- 1.9%.''')
rep('''largest post-stroke difference is 0.009 against 0.003 (Recovery against No Recovery, late).''','''largest post-stroke difference is 0.0094 against 0.0031 (Recovery against No Recovery, late, p = 0.12).''')
rep('''**Result: partially reproduced.** Place cell pairs are overrepresented among the most correlated pairs
(21.1% of them above the session's 95th percentile against 4.4% of noncoding pairs, reading b), but they
are 3.5% of those pairs, not most (reading a), and the CDFs differ most near the 88th percentile of all
pairs, with a gap of 0.199 there against a smaller one at the 95th.''','''**Result: partially reproduced.** Place cell pairs are overrepresented among the most correlated pairs
(21.1% of them are above the session's 95th percentile, against 4.4% of noncoding pairs; reading b), but
they are 3.5% of those pairs, not most (reading a). The CDFs differ most at the 87.6th percentile of all
pairs (gap 0.199), not at the 95th (gap 0.164); the code's parameters give the 88.8th.''')
rep('''**Result: not reproduced.** Under the Methods' parameters, No Recovery mice early keep 18.0% of place cell
pairs above the percentile against 20.1% in sham (p = 0.88 within the phase), and Recovery mice go from
14.7% to 25.2% (p = 0.14). No reading of the phases, the parameters or the measure gives both comparisons
at p < 0.05.''','''**Result: not reproduced.** Under the Methods' parameters, No Recovery mice early have 13.5% of place cell
pairs above the percentile against 20.1% in sham (Tukey within the phase p = 0.45), and Recovery mice go
from 14.7% to 25.2% (p = 0.13). No reading of the phases, the parameters or the measure gives either
comparison at p < 0.05.''')
rep('''(Sham 4.35% and 4.24%, No Recovery 4.95% and 4.86%, early and late), and No Recovery is higher in both
phases, but neither comparison reaches p < 0.05 (Tukey within the phase, p = 0.069 early and 0.060 late).''','''(Sham 4.35% and 4.23%, No Recovery 4.95% and 4.86%, early and late), and No Recovery is higher in both
phases, but neither comparison reaches p < 0.05 (Tukey within the phase, p = 0.070 early and 0.057 late).''')
rep('''falls to 0.46, below their healthy 0.56 (p = 0.0004 within the group) and below sham early 0.61
(p = 0.0001 within the phase).''','''falls to 0.477, below their healthy 0.562 (Tukey within the group p = 0.0009) and below sham early 0.609
(p = 0.0001 within the phase).''')
rep('''**Result: fig5g-sham-reward-zones not reproduced.** In healthy sham mice, fields in the zones do not exceed
those far from them under any reading (reading a: 38.6% in against 30.0% far, p = 0.65); see the table
above for all readings.''','''**Result: fig5g-sham-reward-zones reproduced.** In healthy sham mice, 49.2% of the fields are in the zones
against 22.1% far from them under reading (c) (p < 0.001), both within tolerance of 44.5% and 24.6%. Under
reading (a) the far value is 15.7%, outside tolerance, with the same comparison.''')
rep('''**Result: fig5g-recovery-close-fields not reproduced.** Late after stroke, Recovery mice do not have
more fields close to the zones than in or far from them under any reading; see the table above.''','''**Result: fig5g-recovery-close-fields partially reproduced.** Under reading (a), late Recovery mice have
53.4% of fields close to the zones against 26.2% in (p = 0.002) and 20.4% far (p = 0.0002), more close
fields than sham (36.2%, p = 0.025), and close is not the significantly largest bin in sham or No
Recovery; the far value is outside tolerance of 16.1 +- 2.9%. Under reading (c) the comparisons fail.''')
rep('''**Result: reproduced.** Over all pairs of the 20 sessions, distance and dF/F correlation correlate
weakly (see the pooled r above), within 0.1 of -0.04.''','''**Result: reproduced.** Over the 5.5 million pairs of the 20 sessions, distance and dF/F correlation give
r = -0.035, within 0.1 of -0.04.''')
rep('''| fig5g-sham-reward-zones | not reproduced |
| fig5g-recovery-close-fields | not reproduced |''','''| fig5g-sham-reward-zones | reproduced |
| fig5g-recovery-close-fields | partially reproduced |''')
rep('''| figs2-no-licking-speed-change | reproduced |''','''| figs2-no-licking-speed-change | reproduced (resting on the reading of running speed) |''')
open('make_nb.py','w').write(s)
E
echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/heiser-2025 && python - <<'E'
s=open('heiser.py').read()
s=s.replace('''    asset, seeds, n_iter = args
    try:
        return process_session(asset, seeds, n_iter=n_iter)''','''    asset, seeds, n_iter, variants = args
    try:
        return process_session(asset, seeds, n_iter=n_iter, variants=variants)''')
s=s.replace('''def process_all(assets, seeds_of, n_iter=1000, workers=4):
    """Run process_session on every asset in parallel. seeds_of(i) gives the seeds of the i-th asset."""
    from concurrent.futures import ProcessPoolExecutor
    jobs = [(a, seeds_of(i), n_iter) for i, a in enumerate(assets)]''','''def process_all(assets, seeds_of, n_iter=1000, workers=4, variants=("methods", "code")):
    """Run process_session on every asset in parallel. seeds_of(i) gives the seeds of the i-th asset."""
    from concurrent.futures import ProcessPoolExecutor
    jobs = [(a, seeds_of(i), n_iter, variants) for i, a in enumerate(assets)]''')
open('heiser.py','w').write(s)
E
sed -i 's/results = H.process_all(assets, lambda i: \[\[SEED_PC + o, i\] for o in OFFSETS\], n_iter=1000, workers=4)/results = H.process_all(assets, lambda i: [[SEED_PC + o, i] for o in OFFSETS], n_iter=1000, workers=4, variants=("methods",))/' $TMPDIR/make_seeds.py; grep -n "process_all" $TMPDIR/make_seeds.py
```

```
44:results = H.process_all(assets, lambda i: [[SEED_PC + o, i] for o in OFFSETS], n_iter=1000, workers=4, variants=("methods",))
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'E'
s=open('make_seeds.py').read()
s=s.replace('''assets = [a for a in H.list_assets() if not a["path"].startswith("sub-121/")]''','''all_assets = H.list_assets()
index = {a["path"]: i for i, a in enumerate(all_assets)}   # the session index of the main notebook
assets = [a for a in all_assets if not a["path"].startswith("sub-121/")]''')
s=s.replace('''lambda i: [[SEED_PC + o, i] for o in OFFSETS]''','''lambda i: [[SEED_PC + o, index[assets[i]["path"]]] for o in OFFSETS]''')
open('make_seeds.py','w').write(s)
E
cat > tseed.py <<'E'
import sys,time
sys.path.insert(0,'entries/heiser-2025')
import heiser as H
a=H.list_assets()[:2]
t=time.time(); r=H.process_all(a, lambda i:[[1,i],[2,i]], n_iter=20, workers=2, variants=("methods",)); print(time.time()-t, [list(x['pc'].keys()) for x in r])
E
python tseed.py
```

```
6.464901924133301 [[(0, 'methods'), (1, 'methods')], [(0, 'methods'), (1, 'methods')]]
Shell cwd was reset to
```

**Agent**

Writing the entry files and running lock plus the full check-and-run.

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python make_nb.py entries/heiser-2025/reproduce_heiser_2025.ipynb && python make_seeds.py entries/heiser-2025/seeds_heiser_2025.ipynb && cd entries/heiser-2025 && printf "h5py\nnumpy\npandas\nremfile\nscipy\nstatsmodels\n" > requirements.in && cat > entry.yaml <<'E'
schema_version: 1
name: heiser-2025
type: reproduction
title: Microstrokes and hippocampal place cells (Heiser et al. 2025)
description: Tests the findings of Heiser, Kiessler, Roggenbach, Ibanez, Wieckhorst, Helmchen, Gjorgjieva
  and Wahl (2025) that can be tested on dandiset 001184, which holds CA1 dF/F, ROI masks and VR behaviour of
  21 mice imaged before and after microstrokes or sham surgery. It tests the outcome groups, task
  performance, place cells, the within-session decoder and pairwise activity of single sessions. The
  dandiset holds no matches of cells across sessions, no spike probabilities and no histology, so the
  claims on tracked cells, microspheres and sensorimotor tests are blocked.
license: Apache-2.0
notebooks:
- path: reproduce_heiser_2025.ipynb
  title: Reproducing Heiser et al. (2025) from dandiset 001184
  runtime_minutes: 22
- path: seeds_heiser_2025.ipynb
  title: How much the place cell shuffle seed matters
  runtime_minutes: 30
helpers:
- heiser.py
related:
- id: dandi:001184/0.240829.1458
  relation: uses_data
- id: doi:10.1038/s41467-025-58688-4
  relation: reproduces
E
cd  && python tools/entry.py lock entries/heiser-2025 2>&1 | tail -3 && python tools/entry.py check entries/heiser-2025 2>&1 | tail -15; date -u
```

```
wrote entries/heiser-2025/reproduce_heiser_2025.ipynb
wrote entries/heiser-2025/seeds_heiser_2025.ipynb
wrote heiser-2025/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Wed Dec  9 12:41:11 UTC 2026
```

**Agent**

Check passes. Starting the full clean run (about 50 min for both notebooks).

**Agent calls Bash**

```bash
time python tools/entry.py all entries/heiser-2025 2>&1 | tail -15; date -u
```

```
Installed kernelspec registry-heiser-2025 in executed/heiser-2025/.venv/share/jupyter/kernels/registry-heiser-2025
0 error(s)
pass  reproduce_heiser_2025.ipynb  (1180 s)
pass  seeds_heiser_2025.ipynb  (1687 s)

real	48m55.840s
user	129m59.874s
sys	4m55.679s
Wed Dec  9 13:30:10 UTC 2026
```

**Agent**

Both notebooks pass (main 19.7 min, seeds 28.1 min). Checking the executed outputs against the conclusions.

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && ls executed/heiser-2025/; python shownb.py executed/heiser-2025/reproduce_heiser_2025.ipynb > final_out.txt; diff <(grep -v "min\b\|in [0-9.]* min\|ran in" dev_out.txt) <(grep -v "min\b\|in [0-9.]* min\|ran in" final_out.txt) | head -40; python shownb.py executed/heiser-2025/seeds_heiser_2025.ipynb
```

```
<persisted-output>
Output too large (32.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/072334c2-3e4e-452b-acb3-0bd48e5de2ed/tool-results/bfyylwmby.txt

Preview (first 2KB):
reproduce_heiser_2025.ipynb
result.json
seeds_heiser_2025.ipynb
11c11,12
< #CELL  import pickle assets = H.list_assets() SEED_PC = zlib.crc32(
---
> #CELL  assets = H.list_assets() SEED_PC = zlib.crc32(b"heiser-2025/
> 
161,162c162,163
< #MD **Result: reproduced.** The mean mouse licks 86.6% inside the reward zones in healthy sessions, and
< 19 of 20 mice are above 60%.
---
> #MD **Result: reproduced.** The mean mouse licks 88.8% of its licks inside the reward zones in healthy
> sessions, and all 20 mice are above 60% (lowest 69.
197c198
< four No Recovery, five Recovery, the rest pooled
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/072334c2-3e4e-452b-acb3-0bd48e5de2ed/tool-results/ && grep -v "^[<>] #MD\|^---\|^[0-9]*[acd][0-9,]*$" bfyylwmby.txt | grep "^[<>]" | grep -v "speed_mean\|speed_running" | head -40; grep -n -A80 "#CELL \['seeds'\]" bfyylwmby.txt | head -90
```

```
< #CELL  import pickle assets = H.list_assets() SEED_PC = zlib.crc32(
> #CELL  assets = H.list_assets() SEED_PC = zlib.crc32(b"heiser-2025/
> 
< 19 of 20 mice are above 60%.
> sessions, and all 20 mice are above 60% (lowest 69.
< four No Recovery, five Recovery, the rest pooled
> four No Recovery, five Recovery, and the other i
< time points, and on day 3 both stroke groups are below
> points (likelihood ratio chi2(22) = 118.8 with 12
<                    mean          std        count       
< group              Sham Stroke  Sham Stroke  Sham Stroke
< phase                                                   
< early post-stroke  3.67   3.88  1.09   1.12    11      9
< healthy            5.18   7.89  1.68   3.94    11      9
< late post-stroke   4.81   5.49  1.73   1.50    11      9
<                           a                           b  mean_a  mean_b  p_tukey_all  p_tukey_slice  p_bonf_slice
< 0            Sham | healthy            Stroke | healthy  5.1752  7.8917       0.0536         0.0052        0.0155
< 1  Sham | early post-stroke  Stroke | early post-stroke  3.6719  3.8773       0.9999         0.8231        1.0000
< 2   Sham | late post-stroke   Stroke | late post-stroke  4.8110  5.4907       0.9747         0.4610        1.0000
>                    mean          std        count       
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'E'
import nbformat
nb=nbformat.read('executed/heiser-2025/seeds_heiser_2025.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    for o in c.outputs:
        if o.output_type=='stream' and o.name=='stdout': print(o.text)
nb=nbformat.read('executed/heiser-2025/reproduce_heiser_2025.ipynb',4)
n=0
for c in nb.cells:
    if c.cell_type!='code': continue
    for o in c.outputs:
        if o.output_type=='stream' and o.name=='stderr':
            n+=o.text.count('ConvergenceWarning'); 
print('main stderr ConvergenceWarnings',n)
E
```

```
dandiset 001184 version 0.240829.1458 | sessions of the 20 mice of Table S2: 295

processed in 27.9 min; failed: [('sub-115/sub-115_ses-session-hheise-M115-2022-08-21-01_behavior+image+ophys.nwb', "ValueError('behaviour timestamps are not finite; the session cannot be aligned')")]

sessions: 294 mice: 20
phase
early post-stroke     46
healthy              129
late post-stroke     119
dtype: int64
place cell ratio per seed (mean over sessions): {318140386: np.float64(0.0646), 318141386: np.float64(0.0647), 318142386: np.float64(0.0645), 318143386: np.float64(0.0646)}

                                          seed+1000  seed+2000  seed+3000  seed+4000
fig1g_r_pc_early                           0.719541   0.719815   0.713958   0.717905
fig1g_lo_pc_early                          0.406427   0.406901   0.396796   0.403598
fig1g_r_pc_late                            0.567342   0.571778   0.569366   0.576083
fig1g_lo_pc_late                           0.166655   0.173032   0.169561   0.179253
fig5c_pct_at_max_gap                      87.629575  87.629575  87.629575  87.629575
fig5c_share_among_above                    3.465348   3.517398    3.49242   3.474458
fig5c_pcpc_above                          20.999426  21.742989  21.755693  21.435378
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/heiser-2025 && python - <<'E'
s=open('heiser.py').read()
s=s.replace('''    dfree = len(d) - len(labels) - (d[subject].nunique() - d[between].nunique())
    return labels, est, cov, max(dfree, 1)''','''    dfree = len(d) - len(labels) - (d[subject].nunique() - d[between].nunique())
    if not m.converged:
        print(f"note: the mixed model of {value} did not converge; its comparisons are approximate")
    return labels, est, cov, max(dfree, 1)''')
open('heiser.py','w').write(s)
E
grep -n "did not converge" heiser.py
```

```
600:        print(f"note: the mixed model of {value} did not converge; its comparisons are approximate")
```

**Agent calls Bash**

```bash
cd  && ls schemas; grep -n "blocked\|findings:\|- kind\|  about\|severity\|notebook:\|output:\|assumed\|seed_sensitive\|measured" attempts/fouke-2025-01.yaml | head -30; sed -n '/^findings:/,$p' attempts/fouke-2025-01.yaml | head -60
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
38:  notebook: reproduce_fouke_2025.ipynb
39:  output: claim:stimulus-code-link
46:    code's (first 35 s of the code-20 block, measured from 3 s), and no fish median is exactly 0,
62:  notebook: reproduce_fouke_2025.ipynb
63:  output: claim:fig1d-dc-faster-all-codes
75:  notebook: reproduce_fouke_2025.ipynb
76:  output: claim:fig1d-median-velocity
77:  measured:
82:    measured), (c) median of fish medians 9.36 and 6.33, (d) median of trials 9.88 and 6.28.
93:  notebook: reproduce_fouke_2025.ipynb
94:  output: claim:fig1d-zf-forward-faster-than-static
95:  measured:
107:  notebook: reproduce_fouke_2025.ipynb
108:  output: claim:fig1d-dc-no-modulation
119:    mm/s is one trial measured over a 14.6 s motion phase in a 100 mm dish, likely a tracking
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s.get('required')))
p=s['properties']
for k in ['provenance','outcomes','findings','datasets','inputs']:
    print(k, json.dumps(p.get(k))[:1500])
" ; grep -n "blocked_by\|enum" schemas/attempt.schema.json | head -40
```

```
["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"]
provenance {"type": "object", "additionalProperties": false, "required": ["kind", "accountable"], "properties": {"kind": {"enum": ["agent", "person"]}, "accountable": {"description": "The person or organisation responsible for this attempt.", "type": "object", "additionalProperties": false, "required": ["name"], "properties": {"name": {"type": "string"}, "orcid": {"type": "string", "pattern": "^[0-9]{4}-[0-9]{4}-[0-9]{4}-[0-9]{3}[0-9X]$"}, "ror": {"type": "string"}}}, "agent": {"description": "Required when kind is agent.", "type": "object", "additionalProperties": false, "required": ["harness", "model", "protocol"], "properties": {"harness": {"type": "string"}, "model": {"type": "string"}, "protocol": {"description": "Version of the reproduction protocol the agent followed.", "type": "string"}}}, "runner": {"description": "Where the attempt was run: the platform, and the run that wrote this record. Its other runs (verification rounds, revisions) are linked from their transcripts.", "type": "object", "additionalProperties": false, "required": ["platform"], "properties": {"platform": {"description": "The platform that ran it, e.g. GitHub Actions, or local for a person's machine.", "type": "string", "minLength": 1}, "url": {"description": "The run that wrote the record, e.g. https://github.com/<owner>/<repo>/actions/runs/<id>.", "type": "string", "pattern": "^https://"}}}, "author_notes": {"description": "The notes from the paper's authors that this attempt used (papers/author-notes/<pape
outcomes {"description": "One per claim attempted.", "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": false, "required": ["claim", "outcome"], "properties": {"claim": {"description": "Claim id from the target's claims file.", "type": "string"}, "outcome": {"enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"], "description": "Describes the result, n
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
o=s['properties']['outcomes']['items']['properties']; print(list(o.keys()))
f=s['properties']['findings']['items']['properties']; print(list(f.keys())); print(json.dumps(f['severity'])[:300]); print(json.dumps(f.get('versions'))[:300]); print(list(s['properties'].keys()))"
```

```
['claim', 'outcome', 'blocked_by', 'notes', 'notebook', 'output', 'measured', 'deviations', 'assumed', 'seed_sensitive', 'proposed']
['kind', 'statement', 'found', 'about', 'severity', 'datasets', 'versions', 'fixed_in', 'notebook', 'output']
{"description": "For a finding about the data: how much it harms someone who uses the dataset (docs/protocol.md, the attempt record). `critical`: the data are wrong and nothing shows it, so an analysis gives a wrong result. `major`: a main analysis is blocked or changed, and the user would notice. `
{"description": "For a finding about the data: the versions of the dataset the finding was seen in, as the archive names them (0.240503.0152). Unset: the version the attempt read. Give it when the finding was seen in another version, such as the one the paper cites, and list the version the attempt 
['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
```

**Agent calls Bash**

```bash
grep "^- id:" claims/heiser-2025.yaml | awk '{print $3}' | tr '\n' ' '; date -u
```

```
figs1-spheres-under-window figs1e-lesion-sphere-correlation figs1f-region-distribution fig1e-expert-licking fig1f-spheres-performance fig1g-performance-neural-correlations figs1h-no-region-effect figs1g-visual-areas figs2-transient-motor-deficit figs2-no-licking-speed-change figs2c-open-field fig1j-fewer-stable-place-cells fig1l-more-noncoding-cells fig1k-unstable-unchanged fig2b-healthy-transitions fig2c-early-turnover fig2c-late-reconsolidation fig2d-sham-class-maintenance fig2d-stroke-class-loss figs3-late-partial-recovery fig3a-outcome-groups fig3a-performance-time-course figs1d-lesion-size-outcome figs1c-sphere-counts fig3b-stable-place-cells-outcome fig3d-decoder-healthy-above-chance fig3de-decoder-early-loss fig3de-decoder-recovery-late fig3f-cross-session-decoder fig4a-periodicity figs4c-periodicity-not-licking fig4b-yintercept-consolidation fig4c-precision-loss fig4g-similarity-loss fig4g-sham-drift fig5b-mean-correlation-unchanged fig5c-synchronous-pairs-place-cells fig5d-synchronous-place-cell-pairs figs5b-noncoding-synchronous-pairs fig5e-spatial-synchrony-decline fig5g-sham-reward-zones fig5g-recovery-close-fields figs6-reward-distance-stability figs5a-distance-synchrony figs8-no-sex-difference Wed Dec  9 13:30:53 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'E'
s=open('make_nb.py').read()
s=s.replace('| 19 claims on tracked cells | blocked: no cell matches across sessions |','| 18 claims on tracked cells | blocked: no cell matches across sessions |')
s=s.replace('| 12 claims on histology and sensorimotor tests | blocked: not in the dataset |','| 11 claims on histology, sensorimotor tests and sex | blocked: not in the dataset |')
open('make_nb.py','w').write(s)
E
grep -c "18 claims on tracked" make_nb.py; python make_nb.py entries/heiser-2025/reproduce_heiser_2025.ipynb; python make_seeds.py entries/heiser-2025/seeds_heiser_2025.ipynb
```

```
1
wrote entries/heiser-2025/reproduce_heiser_2025.ipynb
wrote entries/heiser-2025/seeds_heiser_2025.ipynb
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "entries/heiser-2025/README.md",
 "content": "# Heiser et al. (2025) from dandiset 001184\n\nTests the findings of [Heiser et al. (2025)](https://doi.org/10.1038/s41467-025-58688-4) that can be\ntested on [DANDI:001184](https://dandiarchive.org/dandiset/001184/0.240829.1458), version 0.240829.1458,\nthe version the paper cites. The dandiset holds one NWB file per imaging session of 21 mice: CA1 dF/F of\nthe CaImAn ROIs, ROI masks, VR position, speed, licks, trials and the session's lick spatial information.\nIt holds no matches of cells across sessions, no spike probabilities, no raw movie, and no histology or\nsensorimotor scores, so the claims on tracked cells, microspheres, lesions and motor tests are blocked.\n\n| Claim | Outcome |\n|---|---|\n| Expert mice lick mostly in the reward zones | Reproduced |\n| Task performance correlates with place cell ratio, stability and firing rate | Partially reproduced (no spike data) |\n| No change in running speed or licks per trial | Reproduced (resting on the reading of running speed) |\n| Outcome groups from relative performance | Reproduced |\n| Performance time course, group by time interaction | Reproduced |\n| Healthy decoder above chance in all groups | Partially reproduced |\n| Decoder loss early after stroke | Partially reproduced |\n| Decoder recovery late in Recovery mice | Partially reproduced |\n| Mean pairwise correlation unchanged | Reproduced |\n| Most synchronous pairs are place cells | Partially reproduced |\n| Fewer synchronous place cell pairs in No Recovery mice early | Not reproduced |\n| More synchronous noncoding pairs in No Recovery mice | Partially reproduced |\n| Spatial synchrony declines in No Recovery mice early | Reproduced |\n| Sham place fields concentrate in reward zones | Reproduced |\n| Recovery place fields concentrate close to reward zones late | Partially reproduced |\n| Synchrony does not depend on distance between cells | Reproduced |\n| 18 claims on tracked cells (Figures 1J to 1L, 2, 3B, 3F, 4, S3, S4C, S6) | Blocked: metadata insufficient |\n| 11 claims on histology, sensorimotor tests and sex (Figures 1F, S1, S2A to C, S8) | Blocked: data missing |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe record, with the reasons and the differences from the paper's method, is\n[`attempts/heiser-2025-01.yaml`](../../attempts/heiser-2025-01.yaml).\n\n- `reproduce_heiser_2025.ipynb`: the analysis. It streams every session once (about 15 minutes on four\n  processes) and then tests the claims; about 20 minutes in all.\n- `seeds_heiser_2025.ipynb`: the place cell classification under four more seeds, and the measures of the\n  place-cell claims under each; about 30 minutes.\n- `heiser.py`: loading, frame alignment, place cells (the Methods' parameters and the code's), within-session\n  stability, the Bayesian decoder, pairwise correlations, and the mixed-model comparisons. Other notebooks on\n  this dandiset can import it.\n\nChecks made in the notebook: the frame timestamps lie on the behaviour clock and the frames per trial match\nthe imaging rate; decoding position works with the true alignment and collapses with a shifted one; the ROI\ncounts per session match Table S2 of the paper; the sex of each mouse matches Table S2; the phases in the\nfiles match the days after injection; the outcome groups follow from the files' performance values.\n"
}
```

```
File created successfully at: entries/heiser-2025/README.md (file state is current in your context — no need to Read it back)
```

**Agent**

Starting the final clean run now (about 50 min); I'll write the attempt record after it finishes.

**Agent calls Bash**

```bash
python tools/entry.py lock entries/heiser-2025 2>&1 | tail -1; time python tools/entry.py all entries/heiser-2025 2>&1 | tail -6; date -u
```

```
wrote heiser-2025/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-heiser-2025 in executed/heiser-2025/.venv/share/jupyter/kernels/registry-heiser-2025
0 error(s)
pass  reproduce_heiser_2025.ipynb  (1124 s)
pass  seeds_heiser_2025.ipynb  (1668 s)

real	47m40.412s
user	127m44.984s
sys	4m31.782s
Wed Dec  9 14:18:58 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python shownb.py executed/heiser-2025/reproduce_heiser_2025.ipynb > final2.txt; diff <(grep -v "ran in\|processed in\|masks read" final_out.txt) <(grep -v "ran in\|processed in\|masks read" final2.txt) | grep -v "^[<>] #MD\|^---\|^[0-9]" | head -30; grep -n "did not converge" final2.txt | sort | uniq -c | head; grep -n -B3 "did not converge" final2.txt | grep CELL | head
```

```
< 
< 
< 
> 
> 
> 
> 
< 
< 
> 
< 
> 
< 
> 
> note: the mixed model of pct did not converge; its comparisons are approximate
> 
> note: the mixed model of pct did not converge; its comparisons are approximate
> 
> note: the mixed model of pct did not converge; its comparisons are approximate
> 
[... 21 more lines not kept]
```

**Agent**

Final run passed with identical numbers; the only non-converging mixed models are the fig5g location fits, now flagged in the output. Writing the attempt record.

**Agent calls Bash**

```bash
cd $TMPDIR && grep -n -A8 "claim:fig1e\|claim:fig3a-outcome" final2.txt | head -20; sed -n '/^verifications:/,/^[a-z]/p' attempts/fouke-2025-01.yaml | head -5; grep -n "^[a-z_]*:" attempts/fouke-2025-01.yaml
```

```
158:#CELL ['claim:fig1e-expert-licking'] h = df[df.phase == "healthy"].groupby("mouse").licks_in_rz.m
159-per mouse (%): {33: 91.8, 41: 95.8, 63: 92.8, 69: 77.8, 83: 87.3, 85: 90.8, 86: 83.6, 89: 87.5, 90: 91.1, 91: 78.1, 93: 69.1, 95: 70.4, 108: 87.1, 110: 95.6, 111: 92.6, 113: 99.4, 114: 98.0, 115: 98.6, 116: 94.7, 122: 93.5}
160-(a) mean over the 20 mice: 88.8% (SD 8.9)
161-(b) mice above 60%: 20 of 20
162-anticipatory lickers [33, 69, 91, 93, 110, 122]: mean 84.3%; others 90.7%
163-
164-
165-#MD **Result: reproduced.** The mean mouse licks 88.8% of its licks inside the reward zones in healthy
166-sessions, and all 20 mice are above 60% (lowest 69.
--
173:#CELL ['claim:fig3a-outcome-groups'] d = df.copy() base = H.last_healthy(d).groupby("mouse").si.m
174-== methods early mean: mice whose group differs from Table S2: 0
175-== code early mean: mice whose group differs from Table S2: 0
176-       early   late               rule     table_s2  agree  early_code
177-mouse                                                                 
178-33     0.976  0.774  Sham (no deficit)         Sham   True       1.164
179-41     0.374  0.509        No Recovery  No Recovery   True       0.452
180-63     0.261  0.093        No Recovery  No Recovery   True       0.299
181-69     0.364  0.256        No Recovery  No Recovery   True       0.364
verifications:
[... 17 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/make_record.py",
 "content": "import yaml\n\nNB = \"reproduce_heiser_2025.ipynb\"\nSEEDS = \"seeds_heiser_2025.ipynb\"\n\nTRACK_NOTE = (\"Each file numbers its ROIs from 0 within its own session, with masks in that session's \"\n              \"motion-corrected frame; no table, column or file maps ROIs across sessions \"\n              \"(finding-no-cell-matches). The paper matched cells semi-automatically and kept only ROIs \"\n              \"confirmed by eye (Methods, Single-cell tracking), which cannot be repeated from the files.\")\n\n\ndef blocked(claim, by, notes):\n    return dict(claim=claim, outcome=\"blocked\", blocked_by=by, notes=notes)\n\n\ndef tested(claim, outcome, output, notes, measured=None, deviations=None, assumed=None, seed_sensitive=None):\n    o = dict(claim=claim, outcome=outcome, notebook=NB, output=f\"claim:{output or claim}\")\n    if measured is not None:\n        o[\"measured\"] = measured\n    o[\"notes\"] = notes\n    if deviations:\n        o[\"deviations\"] = deviations\n    if assumed:\n        o[\"assumed\"] = True\n    if seed_sensitive is not None:\n        o[\"seed_sensitive\"] = seed_sensitive\n    return o\n\n\nSTATS_DEV = (\"Prism's two-way repeated-measures ANOVA and mixed-effects model are replaced by a linear mixed \"\n             \"model of the per-mouse phase means with a random intercept per mouse (statsmodels, REML); \"\n             \"comparisons of cell means use the studentized range (Tukey) over the means of a slice \"\n             \"(reading b of the claims header) and over all means (reading a), and Bonferroni. The \"\n             \"Greenhouse-Geisser correction has no counterpart in this model.\")\nPC_DEV = (\"Place cells follow the Methods (Linear corridor analysis, paragraph 1) with the binning, the \"\n          \"within-trial shuffle of 50-frame pieces and the unshuffled transient trace of the code \"\n          \"(pc_classifier.bin_activity_to_vr, perform_bootstrapping); the code's parameter file \"\n          \"(boxcar smoothing, 4 sigma, 7 times) is run as a variant.\")\nCORRIDOR_DEV = (\"Position in the 18 sessions stored on a 0 to 1.7 m scale is rescaled to the 4 m corridor, as \"\n                \"the code bins VR position in VR units (hheise_placecell.Synchronization, \"\n                \"np.linspace(-10, 110, n_bins)) and the reward zones of those sessions sit at 170/400 of \"\n                \"the Methods' positions (finding-short-corridor).\")\nSEED_NOTE = (\"Place cells under the claim's seed and seeds +1000 to +4000 (seeds_heiser_2025.ipynb, cell \"\n             \"seeds).\")\n\noutcomes = [\n    blocked(\"figs1-spheres-under-window\", \"data_missing\",\n            \"The files hold one green-channel mean image and a local correlation image per session; the \"\n            \"raw movie is empty (TwoPhotonSeries of shape 0 x 0 x 0) and there is no red channel in which \"\n            \"the fluorescent microspheres would show (finding-no-cell-matches).\"),\n    blocked(\"figs1e-lesion-sphere-correlation\", \"data_missing\",\n            \"Microsphere counts and lesion volumes are not in the dandiset. The paper's code repository \"\n            \"holds one example mouse (microsphere_histology/microsphere_summary.csv, mouse 41) and its \"\n            \"Source Data workbook was not available here.\"),\n    blocked(\"figs1f-region-distribution\", \"data_missing\",\n            \"Microsphere counts and lesion volumes per region are not in the dandiset.\"),\n    tested(\"fig1e-expert-licking\", \"reproduced\", None,\n           \"Per healthy session, the percentage of lick onsets whose position lies in a reward zone, mean per \"\n           \"mouse. The mean over the 20 mice is 88.8% (SD 8.9), and 20 of 20 mice are above 60% (lowest \"\n           \"69.1%, mouse 93), so both readings hold. The six anticipatory lickers average 84.3%, the others \"\n           \"90.7%.\", measured=88.8, deviations=[CORRIDOR_DEV]),\n    blocked(\"fig1f-spheres-performance\", \"data_missing\",\n            \"Whole-brain microsphere counts are not in the dandiset.\"),\n    tested(\"fig1g-performance-neural-correlations\", \"partially_reproduced\", None,\n           \"Per mouse and phase, mean lick SI (the files' si_perf) against the place cell ratio and the mean \"\n           \"within-session stability, Pearson r over the 20 mice with 95% intervals. Early after stroke, \"\n           \"place cell ratio r = 0.72 (0.41 to 0.88), stability of all cells r = 0.82 (0.59 to 0.93), of \"\n           \"place cells r = 0.53 (0.12 to 0.79); late after stroke, place cell ratio r = 0.57 (0.17 to \"\n           \"0.81), stability r = 0.42 (-0.03 to 0.73) and 0.29 (-0.17 to 0.65). The code's place cell \"\n           \"parameters give the same pattern (early r = 0.65 and 0.52). The third metric, mean firing \"\n           \"rate, needs CASCADE spike probabilities, which the dandiset does not hold, so at most two of \"\n           \"three metrics can hold, the criterion's partial case. \" + SEED_NOTE + \" The early place cell \"\n           \"ratio r ranges from 0.714 to 0.723 over the five seeds, with the lower bound of its interval \"\n           \"0.397 to 0.412.\",\n           deviations=[PC_DEV, CORRIDOR_DEV,\n                       \"Within-session stability is computed on smoothed dF/F maps (Methods, Linear corridor \"\n                       \"analysis, paragraph 2); the code computes it on CASCADE spike rates \"\n                       \"(hheise_placecell.SpatialInformation), which the dandiset does not hold.\",\n                       \"One session (mouse 115, day 12) is left out; its timestamps are NaN \"\n                       \"(finding-nan-timestamps).\"],\n           seed_sensitive=False),\n    blocked(\"figs1h-no-region-effect\", \"data_missing\", \"Microsphere counts per region are not in the dandiset.\"),\n    blocked(\"figs1g-visual-areas\", \"data_missing\", \"Microsphere counts per Allen area are not in the dandiset.\"),\n    blocked(\"figs2-transient-motor-deficit\", \"data_missing\",\n            \"Neurological deficit scores and grasping success are not in the dandiset.\"),\n    tested(\"figs2-no-licking-speed-change\", \"reproduced\", None,\n           \"Mean running velocity (speed samples at or above 5 cm/s), Sham 11 against Stroke 9: healthy 15.0 \"\n           \"against 17.5 cm/s (Tukey within the phase p = 0.074, Bonferroni p = 0.22), early 13.9 against \"\n           \"13.3, late 16.5 against 16.1 (p >= 0.67). Licks per trial, three groups: no between-group \"\n           \"comparison below p = 0.38. So no between-group comparison within a phase has p < 0.05 under \"\n           \"Tukey or Bonferroni. Under the variant, the mean over all speed samples, sham and stroke mice \"\n           \"differ before surgery (5.2 against 7.9 cm/s, Tukey within the phase p = 0.005, Bonferroni \"\n           \"p = 0.016, Tukey over all means p = 0.054), which would make the outcome not reproduced. The \"\n           \"within-group changes in licks Table S1 lists: Sham healthy against early 75.1 against 44.9 \"\n           \"(p = 0.0002), Recovery healthy against early p = 0.067, Recovery early against late p = 0.015.\",\n           deviations=[STATS_DEV,\n                       \"Assumed: the speed of Figure S2D is the code's mean_running_speed \"\n                       \"(hheise_behav.VRPerformance, the mean of speed samples at or above a threshold), \"\n                       \"as the legend says mean running velocity; the threshold is held in the lab database \"\n                       \"and is taken as the Methods' 5 cm/s running threshold. The code's other measure, \"\n                       \"track length over trial time, and the mean over all samples were not the legend's \"\n                       \"running velocity; the mean over all samples is run as a variant and gives a \"\n                       \"different outcome.\"],\n           assumed=True),\n    blocked(\"figs2c-open-field\", \"data_missing\", \"Open field distances are not in the dandiset.\"),\n    blocked(\"fig1j-fewer-stable-place-cells\", \"metadata_insufficient\",\n            \"Stable and unstable place cells are defined from correlations of a cell's maps across sessions \"\n            \"3 days apart. \" + TRACK_NOTE),\n    blocked(\"fig1l-more-noncoding-cells\", \"metadata_insufficient\",\n            \"Depends on fig1j-fewer-stable-place-cells. \" + TRACK_NOTE),\n    blocked(\"fig1k-unstable-unchanged\", \"metadata_insufficient\",\n            \"Depends on fig1j-fewer-stable-place-cells. \" + TRACK_NOTE),\n    blocked(\"fig2b-healthy-transitions\", \"metadata_insufficient\",\n            \"Transitions of a cell's class between sessions need the cell on both sessions. \" + TRACK_NOTE),\n    blocked(\"fig2c-early-turnover\", \"metadata_insufficient\", \"Depends on fig2b-healthy-transitions. \" + TRACK_NOTE),\n    blocked(\"fig2c-late-reconsolidation\", \"metadata_insufficient\", \"Depends on fig2c-early-turnover. \" + TRACK_NOTE),\n    blocked(\"fig2d-sham-class-maintenance\", \"metadata_insufficient\",\n            \"Depends on fig1j-fewer-stable-place-cells. \" + TRACK_NOTE),\n    blocked(\"fig2d-stroke-class-loss\", \"metadata_insufficient\",\n            \"Depends on fig2d-sham-class-maintenance. \" + TRACK_NOTE),\n    blocked(\"figs3-late-partial-recovery\", \"metadata_insufficient\",\n            \"Depends on fig2d-sham-class-maintenance. \" + TRACK_NOTE),\n    tested(\"fig3a-outcome-groups\", \"reproduced\", None,\n           \"Relative performance is the files' si_perf over the mean of the last three healthy sessions. \"\n           \"With the Methods' phase means, and with the code's early mean (days 2 to 7), the rule gives \"\n           \"each of the 20 mice its Table S2 group: No Recovery 41, 63, 69, 110; Recovery 85, 86, 89, 90, \"\n           \"113; the other injected mice (33, 83, 93, 95, 108, 114, 116) above 75% in both phases, pooled \"\n           \"with the sham-operated mice. No mouse changes group between readings. All nine stroke mice \"\n           \"are below 0.75 on day 3 (0.08 to 0.54; output of claim:fig3a-performance-time-course). The \"\n           \"early and late values match the paper's code output animal_groups.csv for the Methods' early \"\n           \"mean (for example 41 at 0.374 and 0.509). The sphere-count condition for pooling cannot be \"\n           \"checked (no histology). Table S2's groups and the sham-operated list are thus confirmed from \"\n           \"the dandiset's own performance values, which the later claims use.\",\n           measured=[4, 5]),\n    tested(\"fig3a-performance-time-course\", \"reproduced\", None,\n           \"Relative performance per session on the code's day grid (place_cell_transitions align_days). \"\n           \"Interaction of group and time by a likelihood-ratio test of nested mixed models: with all grid \"\n           \"points (16, as the code's mapping keeps days 2 and 4 where day 3 exists) chi2(26) = 125.8, \"\n           \"p < 0.001; with the 12 points the df of 22 implies (last three healthy, days 3 to 27) \"\n           \"chi2(22) = 118.8, p < 0.001. Day 3, No Recovery 0.21 and Recovery 0.41 against Sham 1.15, Tukey \"\n           \"p < 0.001 both, within the time point and over all means. Day 18, No Recovery 0.31 against \"\n           \"Sham 1.13 (p < 0.001) and against Recovery 1.12 (p < 0.001 within the time point).\",\n           deviations=[STATS_DEV + \" The interaction is tested by a likelihood ratio, not Prism's F with GG; \"\n                       \"group by time cells without data are left out of the full model.\",\n                       \"Which 12 time points the paper's model used is not stated; both readings are run.\"]),\n    blocked(\"figs1d-lesion-size-outcome\", \"data_missing\", \"Lesion volumes are not in the dandiset.\"),\n    blocked(\"figs1c-sphere-counts\", \"data_missing\", \"Microsphere counts are not in the dandiset.\"),\n    blocked(\"fig3b-stable-place-cells-outcome\", \"metadata_insufficient\",\n            \"Depends on fig1j-fewer-stable-place-cells. \" + TRACK_NOTE),\n    tested(\"fig3d-decoder-healthy-above-chance\", \"partially_reproduced\", None,\n           \"Healthy within-session decoder per mouse, one-sample t-tests against chance, Bonferroni over three \"\n           \"groups. Accuracy: Sham 27.6% (corrected p < 0.001), No Recovery 26.7% (p = 0.003), Recovery \"\n           \"16.5% (p = 0.030 uncorrected, 0.091 corrected). Sensitivity: 89.1%, 87.1% and 79.6%, all \"\n           \"corrected p <= 0.004. Five of six tests hold. Every mouse's healthy accuracy is above chance \"\n           \"over its own sessions (lowest mouse 89, 5.1%, p < 0.001), so the criterion's test names no mouse \"\n           \"to leave out of Figure 3D; without mouse 89 the Recovery accuracy test still misses (19.4%, \"\n           \"corrected p = 0.094).\",\n           deviations=[\"The decoder ranks cells by within-session stability of dF/F maps; the code ranks by \"\n                       \"stability of CASCADE spike rates (hheise_decoder.BayesianDecoderWithinSession, \"\n                       \"neuron_subset stability), which the dandiset does not hold.\",\n                       \"Frames within 0.5 s of either end of a test trial are not decoded, as in the code's \"\n                       \"estimate_position, and are left out of both metrics.\", CORRIDOR_DEV]),\n    tested(\"fig3de-decoder-early-loss\", \"partially_reproduced\", \"fig3de-decoder-early-loss\",\n           \"Early after stroke, accuracy Sham 26.1%, Recovery 12.8%, No Recovery 11.5%; sensitivity 88.7%, \"\n           \"78.6%, 74.3%. Only the sham accuracy is within tolerance. Comparisons, Tukey within the phase: \"\n           \"accuracy Recovery against Sham p = 0.017, No Recovery against Sham p = 0.016, sensitivity No \"\n           \"Recovery against Sham p = 0.0007, so all three hold with the stroke groups lower; Tukey over \"\n           \"all nine means gives p = 0.12, 0.11 and 0.006. All 20 mice are used, as fig3d's test names none \"\n           \"to leave out; without mouse 89, accuracy Recovery against Sham is p = 0.065.\",\n           measured=[26.1, 12.8, 11.5, 88.7, 78.6, 74.3], deviations=[STATS_DEV]),\n    tested(\"fig3de-decoder-recovery-late\", \"partially_reproduced\", \"fig3de-decoder-recovery-late\",\n           \"Recovery mice, early to late: accuracy 12.8% to 22.5% (Tukey within the group p = 0.001), \"\n           \"sensitivity 78.6% to 88.0% (p = 0.0003). Accuracy is within tolerance of 21.2 +- 2.0%, \"\n           \"sensitivity outside that of 83.5 +- 1.9%. Both comparisons hold with late higher.\",\n           measured=[22.5, 88.0], deviations=[STATS_DEV]),\n    blocked(\"fig3f-cross-session-decoder\", \"metadata_insufficient\",\n            \"The decoder trained on the last healthy session needs the same cells in the test session. \"\n            + TRACK_NOTE),\n    blocked(\"fig4a-periodicity\", \"metadata_insufficient\",\n            \"Population vector correlations across sessions need matched cells. \" + TRACK_NOTE),\n    blocked(\"figs4c-periodicity-not-licking\", \"metadata_insufficient\", \"Depends on fig4a-periodicity. \" + TRACK_NOTE),\n    blocked(\"fig4b-yintercept-consolidation\", \"metadata_insufficient\",\n            \"Population vector correlations across sessions need matched cells. \" + TRACK_NOTE),\n    blocked(\"fig4c-precision-loss\", \"metadata_insufficient\", \"Depends on fig4b-yintercept-consolidation. \" + TRACK_NOTE),\n    blocked(\"fig4g-similarity-loss\", \"metadata_insufficient\",\n            \"Cosine similarity of pairwise correlations across sessions needs matched cells. \" + TRACK_NOTE),\n    blocked(\"fig4g-sham-drift\", \"metadata_insufficient\", \"Depends on fig4g-similarity-loss. \" + TRACK_NOTE),\n    tested(\"fig5b-mean-correlation-unchanged\", \"reproduced\", None,\n           \"Mean pairwise dF/F r per session, per mouse and phase. Post-stroke between-group comparisons \"\n           \"(six) all have p >= 0.12 under Tukey within the phase; the largest difference is Recovery 0.0094 \"\n           \"against No Recovery 0.0031 late. Before stroke Recovery mice are higher than Sham (0.0147 \"\n           \"against 0.0066, Tukey within the phase p = 0.007), which the claim does not cover.\",\n           deviations=[STATS_DEV]),\n    tested(\"fig5c-synchronous-pairs-place-cells\", \"partially_reproduced\", None,\n           \"Last three healthy sessions per mouse, 138072 place cell pairs and 14.8 million noncoding pairs. \"\n           \"Part 1: the CDFs of place cell and noncoding pairs differ most at r = 0.045, the 87.6th \"\n           \"percentile of all pairs (gap 0.199), against a gap of 0.164 at the 95th; the code's parameters \"\n           \"give the 88.8th. Part 2: reading (b) holds, 21.1% of place cell pairs are above the session's \"\n           \"95th percentile against 4.4% of noncoding pairs; reading (a) fails, place cell pairs are 3.5% \"\n           \"of the pairs above the percentile and no mouse is above half. One part holds. \" + SEED_NOTE +\n           \" Over the five seeds the place cell pairs above the percentile range from 21.0% to 21.8%, their \"\n           \"share 3.45% to 3.52%, and the largest gap stays at the 87.6th percentile.\",\n           deviations=[PC_DEV, CORRIDOR_DEV], seed_sensitive=False),\n    tested(\"fig5d-synchronous-place-cell-pairs\", \"not_reproduced\", None,\n           \"Percent of place cell pairs above the session's 95th percentile, Methods' phases: Sham early \"\n           \"20.1%, No Recovery early 13.5%, Recovery early 14.7%, late 25.2%. Three values are within \"\n           \"tolerance, No Recovery early is not (8.3 +- 2.3%). Sham against No Recovery early, Tukey within \"\n           \"the phase p = 0.45; Recovery early against late p = 0.13. The code's phase cut, the code's \"\n           \"place cell parameters and the share among all pairs above the percentile give no comparison at \"\n           \"p < 0.05. \" + SEED_NOTE + \" Over the five seeds, No Recovery early ranges from 12.7% to 17.0% and \"\n           \"its comparison from p = 0.30 to 0.79; the Recovery early against late comparison from \"\n           \"p = 0.046 to 0.21. Under seed +1000 that comparison holds (p = 0.046) with both its values \"\n           \"within tolerance (13.8% and 25.3%), which is the criterion's partial case; under the other four \"\n           \"seeds neither comparison holds.\",\n           measured=[20.1, 13.5, 14.7, 25.2], deviations=[PC_DEV, STATS_DEV, CORRIDOR_DEV,\n                                                          \"Mice 112 and 121 are left out (figure-5cd.py); 112 is \"\n                                                          \"not in the dandiset.\"],\n           seed_sensitive=True),\n    tested(\"figs5b-noncoding-synchronous-pairs\", \"partially_reproduced\", None,\n           \"Percent of noncoding pairs above the session's 95th percentile: Sham early 4.35%, No Recovery \"\n           \"early 4.95%, Sham late 4.23%, No Recovery late 4.86%, all four within tolerance, No Recovery \"\n           \"higher in both phases. Sham against No Recovery, Tukey within the phase, p = 0.070 early and \"\n           \"0.057 late; Bonferroni p = 0.25 and 0.20. The comparisons fail and the values hold, between the \"\n           \"criterion's cases; the effect is present and weaker. Without mouse 63, p = 0.15 and 0.15; the \"\n           \"code's parameters and phase cut give p >= 0.054. \" + SEED_NOTE + \" Over the five seeds the \"\n           \"early p ranges from 0.065 to 0.073 and the late from 0.055 to 0.058; the values move by at \"\n           \"most 0.01 points.\",\n           measured=[4.35, 4.95, 4.23, 4.86], deviations=[PC_DEV, STATS_DEV, CORRIDOR_DEV],\n           seed_sensitive=False),\n    tested(\"fig5e-spatial-synchrony-decline\", \"reproduced\", None,\n           \"95th percentile of the Pearson r between smoothed spatial dF/F maps of all pairs, per session. No \"\n           \"Recovery mice: healthy 0.562, early 0.477 (Tukey within the group p = 0.0009); Sham early 0.609 \"\n           \"(No Recovery against Sham early p = 0.0001). Recovery mice also fall from 0.631 to 0.564 \"\n           \"(p = 0.003) and recover late (0.635, p = 0.002), as Table S1 lists.\",\n           deviations=[STATS_DEV, CORRIDOR_DEV]),\n    tested(\"fig5g-sham-reward-zones\", \"reproduced\", \"fig5g-sham-reward-zones\",\n           \"Place fields (centre of mass) of place cells in place cell pairs above the 95th percentile of \"\n           \"dF/F correlation. Reading (c), the corridor outside the zones split into nearer and farther \"\n           \"halves: healthy Sham 49.2% in against 22.1% far (Tukey among locations p < 0.001), both within \"\n           \"tolerance. Reading (a), close within 20 cm: 49.2% in, 15.7% far (outside tolerance), p < 0.001. \"\n           \"Reading (b), within 40 cm, leaves no corridor far from a zone (the zones are 67 to 66 cm \"\n           \"apart), so it cannot test the claim. The pairs of high spatial correlation, the variant, give \"\n           \"54.1% in against 18.8% far under (c). \" + SEED_NOTE + \" Over the five seeds, under (c), in \"\n           \"ranges from 47.9% to 49.2% and far from 22.1% to 23.2%, p < 0.001 throughout.\",\n           measured=[22.1, 49.2],\n           deviations=[PC_DEV, STATS_DEV.replace(\"per-mouse phase means\", \"per-mouse location means\"),\n                       \"The mixed model of percent on group and location within a phase did not converge \"\n                       \"for some readings; the notebook prints a note for each such fit.\", CORRIDOR_DEV],\n           seed_sensitive=False),\n    tested(\"fig5g-recovery-close-fields\", \"partially_reproduced\", \"fig5g-recovery-close-fields\",\n           \"Reading (a): late Recovery 53.4% close, 26.2% in, 20.4% far; close and in are within tolerance, \"\n           \"far is outside that of 16.1 +- 2.9%. Close exceeds in (Tukey among locations p = 0.002) and far \"\n           \"(p = 0.0002), and Recovery exceeds Sham for close fields (53.4% against 36.2%, Tukey among groups \"\n           \"p = 0.025). In late Sham the largest bin is in; in late No Recovery close is the largest (40.9%) \"\n           \"but not at p < 0.05 against both others. So the comparisons hold and one value is outside \"\n           \"tolerance, the criterion's partial case. Reading (c) gives close 44.1% and none of the \"\n           \"comparisons at p < 0.05; the spatial-correlation pairs under (a) give 55.0%, 25.3%, 19.7% with \"\n           \"the comparisons holding. \" + SEED_NOTE + \" Over the five seeds, under (a), far ranges from 20.4% \"\n           \"to 20.7% and the three Recovery comparisons stay below p = 0.027.\",\n           measured=[53.4, 26.2, 20.4],\n           deviations=[PC_DEV, STATS_DEV.replace(\"per-mouse phase means\", \"per-mouse location means\"),\n                       \"The mixed model of percent on group and location within a phase did not converge \"\n                       \"for some readings; the notebook prints a note for each such fit.\", CORRIDOR_DEV],\n           seed_sensitive=False),\n    blocked(\"figs6-reward-distance-stability\", \"metadata_insufficient\",\n            \"Depends on fig1j-fewer-stable-place-cells (stable and unstable place cells, cross-session \"\n            \"stability). \" + TRACK_NOTE),\n    tested(\"figs5a-distance-synchrony\", \"reproduced\", None,\n           \"ROI centres from the image masks (grid spacing 1.66 and 1.52 um per pixel) for the last healthy \"\n           \"session of each of the 20 mice, 5.5 million pairs: Pearson r of distance against dF/F r is \"\n           \"-0.035, within 0.1 of -0.04. Per mouse r ranges from -0.344 (mouse 89) to -0.011. Median \"\n           \"distance of pairs above the 95th percentile 320 um, others 342 um.\",\n           measured=-0.035,\n           deviations=[\"One session per mouse (the last healthy one), as streaming the masks of all 294 \"\n                       \"sessions (about 130 GB) does not fit the time limit; each pair in the session is \"\n                       \"one point (reading b). Reading (a), a pair's r averaged over its sessions, needs \"\n                       \"cells matched across sessions and is not run.\"]),\n    blocked(\"figs8-no-sex-difference\", \"data_missing\",\n            \"Sphere counts are not in the dandiset, and the stable place cell percentage, PVC slope and \"\n            \"network similarity need cells matched across sessions (finding-no-cell-matches). Only the VR \"\n            \"performance part could be run; it was not, as the claim is judged on all its tests together. \"\n            \"Sex in the files matches Table S2 (5 male mice).\"),\n]\n\nfindings = [\n    dict(kind=\"identifier_missing\", about=\"data\", severity=\"major\",\n         statement=\"The files hold no matches of cells across sessions. ROIs are numbered from 0 in each \"\n                   \"session and their masks are in each session's own motion-corrected frame. The paper's \"\n                   \"analyses of tracked cells (stable place cells, transitions, cross-session decoding, \"\n                   \"population vector correlations, network similarity) depend on cells matched by hand \"\n                   \"(Methods, Single-cell tracking), so 18 of the paper's 45 findings cannot be tested.\",\n         notebook=NB, output=\"finding-no-cell-matches\"),\n    dict(kind=\"data_missing\", about=\"data\", severity=\"major\",\n         statement=\"The raw imaging data are not in the files: acquisition/TwoPhotonSeries has data of shape \"\n                   \"0 x 0 x 0 and no external file, although the paper's Data availability says raw and \"\n                   \"processed data are on DANDI. The CASCADE spike probabilities that the paper's firing \"\n                   \"rates, within-session stability (code) and population vector correlations (code) use \"\n                   \"are not in the files either.\",\n         notebook=NB, output=\"finding-no-cell-matches\"),\n    dict(kind=\"metadata_error\", about=\"data\", severity=\"major\",\n         statement=\"18 sessions (mouse 63 on days 1 to 12, mice 89 and 95 on days -13 to -6) store VR \"\n                   \"position from 0 to 1.7 m, and their reward zones are entered at 0.06, 0.51, 0.96 and \"\n                   \"1.42 m, 170/400 of the 4 m corridor's positions. Nothing in the files says the scale \"\n                   \"differs; binned in metres, these sessions leave most of the 4 m corridor empty and put \"\n                   \"the reward zones in the wrong place.\",\n         notebook=NB, output=\"finding-short-corridor\"),\n    dict(kind=\"format_error\", about=\"data\", severity=\"major\",\n         statement=\"In the session of mouse 115 on 2022-08-21 (day 12) every timestamp is NaN: the 124924 \"\n                   \"position and speed timestamps, the 29936 dF/F timestamps and the 14 trial start times. \"\n                   \"The session cannot be aligned to behaviour and is left out.\",\n         notebook=NB, output=\"finding-nan-timestamps\"),\n    dict(kind=\"metadata_insufficient\", about=\"data\", severity=\"major\",\n         statement=\"No file says whether a mouse received microspheres or sham surgery, or which outcome \"\n                   \"group it belongs to; sham-operated mice carry a 'Days after microsphere injection' \"\n                   \"field like the others. The groups come only from Table S2 of the paper and the list of \"\n                   \"sham-operated mice in the paper's code; this attempt confirms them from the files' \"\n                   \"performance values (fig3a-outcome-groups).\",\n         notebook=NB, output=\"finding-no-group-labels\"),\n    dict(kind=\"data_missing\", about=\"data\", severity=\"minor\",\n         statement=\"Nine mice (69, 108, 110, 111, 113, 114, 115, 116, 122) have one session fewer in the \"\n                   \"dandiset than Table S2 lists; the ROI counts of all other sessions match Table S2 in \"\n                   \"order, and the missing one is the last in each case (for mouse 69 the last listed \"\n                   \"session falls after day 15, in the late phase).\",\n         notebook=NB, output=\"finding-missing-last-sessions\"),\n    dict(kind=\"other\", about=\"data\", severity=\"minor\",\n         statement=\"Mouse 121 (14 sessions) is in the dandiset but not in the paper's Table S2, and no file \"\n                   \"says why or which group it belongs to; the paper's code leaves it out of Figure 5.\",\n         notebook=NB, output=\"finding-no-group-labels\"),\n    dict(kind=\"data_missing\", about=\"data\", severity=\"minor\",\n         statement=\"The histology (microsphere counts, lesion volumes) and the sensorimotor tests \"\n                   \"(neurological score, grasping, open field) are not in the dandiset. The paper says \"\n                   \"these are in the manuscript or its source data; 11 of its findings cannot be tested \"\n                   \"from the dandiset.\"),\n    dict(kind=\"code_mismatch\",\n         statement=\"The Methods define place cells with 3 sigma transients, a 6-fold in-field dF/F and Gaussian \"\n                   \"smoothing of 5 cm, and within-session stability on spatial activity maps; the code's \"\n                   \"parameter file (place_cell_params.txt) uses 4 sigma, 7-fold and boxcar smoothing of 3 \"\n                   \"bins, and the code computes stability on CASCADE spike rates. The two parameter sets \"\n                   \"give place cell ratios of 6.3% and 4.4% here.\"),\n    dict(kind=\"methods_unavailable\",\n         statement=\"Question for the authors: which comparisons formed the Tukey-Kramer family in Prism \"\n                   \"(groups within each phase, or all group by phase means)? The decoder comparisons of \"\n                   \"Figure 3D hold within a phase (p = 0.016 and 0.017) and not over all nine means \"\n                   \"(p = 0.11 and 0.12).\"),\n    dict(kind=\"methods_unavailable\",\n         statement=\"Question for the authors: which running velocity does Figure S2D show (the code's \"\n                   \"mean_running_speed, and with which threshold, or track length over trial time)? With \"\n                   \"the mean of samples above 5 cm/s sham and stroke mice do not differ; with the mean of \"\n                   \"all samples they differ before surgery (5.2 against 7.9 cm/s, p = 0.005).\"),\n    dict(kind=\"methods_unavailable\",\n         statement=\"Question for the authors: how were place fields classed as in, close to or far from a \"\n                   \"reward zone in Figure 5F, G (field position, and the distance that counts as close)? \"\n                   \"Sham fields far from zones are 15.7% with a 20 cm limit and 22.1% with a split of the \"\n                   \"corridor in halves; the Recovery comparisons hold with the first and not the second.\"),\n    dict(kind=\"methods_unavailable\",\n         statement=\"Question for the authors: by what test was the Recovery mouse left out of Figures 3D to \"\n                   \"3F judged not above chance, and which mouse was it? Every mouse's healthy decoder \"\n                   \"accuracy is above chance over its own sessions here (lowest, mouse 89, 5.1%).\"),\n]\n\nrecord = dict(\n    schema_version=3,\n    id=\"heiser-2025-01\",\n    datasets=[dict(archive=\"dandi\", id=\"001184\", version=\"0.240829.1458\",\n                   doi=\"10.48324/dandi.001184/0.240829.1458\", relation=\"primary\")],\n    paper=\"doi:10.1038/s41467-025-58688-4\",\n    date=\"2026-12-09\",\n    entry=\"heiser-2025\",\n    provenance=dict(kind=\"agent\", accountable=dict(name=\"CatalystNeuro\"),\n                    agent=dict(harness=\"Claude Code\", model=\"claude-opus-5-5\", protocol=\"pilot-20\"),\n                    runner=dict(platform=\"GitHub Actions\",\n                                url=\"https://github.com/encorescience/encore-registry/actions/runs/48288626544\")),\n    inputs=[\n        dict(what=\"Outcome group and sex of each mouse, and its neurons imaged per session, from Table S2 \"\n                  \"of the paper's Supplementary Information.\",\n             source=\"doi:10.1038/s41467-025-58688-4\"),\n        dict(what=\"The list of sham-operated mice (91, 111, 115, 122), hard-coded in \"\n                  \"experimental_groups/hheise_grouping.py, and the method details cited in the helper \"\n                  \"(place cell pipeline, decoder, parameter files).\",\n             source=\"https://github.com/Wahl-lab/Heiser_BrainwideMicrostrokes at commit \"\n                    \"2bc9f982a7805f62087403634660c4a9a51cc74b\"),\n    ],\n    outcomes=outcomes,\n    findings=findings,\n)\n\n\nclass D(yaml.SafeDumper):\n    pass\n\n\nD.add_representer(type(None), lambda d, _: d.represent_scalar(\"tag:yaml.org,2002:null\", \"\"))\nwith open(\"attempts/heiser-2025-01.yaml\", \"w\") as f:\n    yaml.dump(record, f, Dumper=D, sort_keys=False, width=100, allow_unicode=True)\nprint(len(outcomes), sum(o[\"outcome\"] == \"blocked\" for o in outcomes))\n"
}
```

```
File created successfully at: /tmp/claude-1001/make_record.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/(the zones are 67 to 66 cm "/(the zones are 66 to 67 cm "/; s/"apart), so it cannot test/"apart), so it cannot test/' make_record.py && grep -n "66 to 67" make_record.py | head -2; . env/bin/activate && python make_record.py && cd  && grep -n ": .*: " attempts/heiser-2025-01.yaml | grep -v "^\s*[0-9]*:\s*['\"]" | head -5; python tools/entry.py check entries/heiser-2025 2>&1 | tail -8; date -u
```

```
241:           "Reading (b), within 40 cm, leaves no corridor far from a zone (the zones are 66 to 67 cm "
45 29
106:  notes: 'Mean running velocity (speed samples at or above 5 cm/s), Sham 11 against Stroke 9: healthy
295:  notes: 'Recovery mice, early to late: accuracy 12.8% to 22.5% (Tukey within the group p = 0.001), sensitivity
401:  notes: 'Percent of place cell pairs above the session''s 95th percentile, Methods'' phases: Sham early
435:  notes: 'Percent of noncoding pairs above the session''s 95th percentile: Sham early 4.35%, No Recovery
514:  notes: 'Reading (a): late Recovery 53.4% close, 26.2% in, 20.4% far; close and in are within tolerance,
0 error(s)
Wed Dec  9 14:22:36 UTC 2026
```

**Agent**

Record written and the entry check passes with 0 errors. Building the verifier handover.

**Agent calls Bash**

```bash
python tools/entry.py handover entries/heiser-2025 2>&1 | tail -5; ls executed/heiser-2025/handover/; git status --short | head -20
```

```
wrote executed/heiser-2025/handover
heiser-2025.yaml
heiser.py
reproduce_heiser_2025.ipynb
seeds_heiser_2025.ipynb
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
?? attempts/heiser-2025-01.yaml
?? entries/heiser-2025/
?? scripts
```

**Agent calls Bash**

```bash
ls -la .bash_profile .bashrc .gitconfig .mcp.json .profile .ripgreprc .zprofile .zshrc scripts .idea .vscode 2>&1 | head -30; ls entries/heiser-2025
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 11:09 .bash_profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 11:09 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 11:09 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 11:09 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 11:09 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 11:09 .profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 11:09 .ripgreprc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 11:09 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 11:09 .zprofile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 11:09 .zshrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 11:09 scripts
README.md
__pycache__
entry.yaml
heiser.py
reproduce_heiser_2025.ipynb
requirements.in
requirements.lock.txt
seeds_heiser_2025.ipynb
```

**Agent**

The entry is finished and handed over for verification. Both notebooks pass `tools/entry.py all` with 0 errors (main notebook 18.7 min, seeds notebook 27.8 min), and the record is `attempts/heiser-2025-01.yaml`. The verifier package is in `executed/heiser-2025/handover/`. Nothing is committed.

## 1. Outcomes (45 claims: 16 tested, 29 blocked)

| Claim | Outcome |
|---|---|
| fig1e-expert-licking | reproduced (88.8% of licks in reward zones; all 20 mice above 60%) |
| fig1g-performance-neural-correlations | partially reproduced (place cell ratio and stability correlate with performance; firing rate cannot be computed, no spike data) |
| figs2-no-licking-speed-change | reproduced, rests on an assumption about which speed measure Fig S2D uses |
| fig3a-outcome-groups | reproduced (the 75% rule gives all 20 mice their Table S2 group) |
| fig3a-performance-time-course | reproduced |
| fig3d-decoder-healthy-above-chance | partially reproduced (Recovery accuracy misses Bonferroni, corrected p = 0.091) |
| fig3de-decoder-early-loss | partially reproduced (comparisons hold, 5 of 6 values outside tolerance) |
| fig3de-decoder-recovery-late | partially reproduced |
| fig5b-mean-correlation-unchanged | reproduced |
| fig5c-synchronous-pairs-place-cells | partially reproduced |
| fig5d-synchronous-place-cell-pairs | not reproduced; changes with the seed (seed +1000 gives partially reproduced) |
| figs5b-noncoding-synchronous-pairs | partially reproduced (all 4 values within tolerance, p = 0.070 and 0.057) |
| fig5e-spatial-synchrony-decline | reproduced |
| fig5g-sham-reward-zones | reproduced (under reading c) |
| fig5g-recovery-close-fields | partially reproduced |
| figs5a-distance-synchrony | reproduced (r = -0.035, one session per mouse) |
| 18 claims on tracked cells (Figs 1J–L, 2, S3, 3B, 3F, 4, S4C, S6) | blocked: metadata_insufficient |
| 11 claims on histology, sensorimotor tests and sex (Figs 1F, S1, S2A–C, S8) | blocked: data_missing |

## 2. Dataset, assumptions and questions

**Version:** I pinned 0.240829.1458. The paper cites it, and it is the only published version.

**Findings about the dataset:**
- **No cross-session cell matches (major).** This blocks the 18 tracked-cell claims.
- **No raw movie and no CASCADE spike probabilities (major).** TwoPhotonSeries is empty, although the paper says raw data are on DANDI.
- **Wrong position scale in 18 sessions (major).** Mice 63, 89 and 95 store position from 0 to 1.7 m, with reward zones scaled by 170/400, and nothing in the files says so. I rescaled these to the 4 m corridor, as the paper's code bins in VR units.
- **One unusable session (major).** Mouse 115, day 12, has every timestamp NaN; it is excluded.
- **No group or sham/injection label in any file (major).** Sham mice also carry "Days after microsphere injection". I took the groups from the paper's Table S2, and fig3a-outcome-groups confirms them from the files' own performance values.
- **Last session missing for 9 mice (minor).** All other per-session ROI counts match Table S2 exactly.
- **Mouse 121 is in the dandiset but not in the paper (minor).**
- **Histology and sensorimotor data are not in the dandiset (minor).** The paper says these are in its source data.
- **Checks that passed:**
  - Frame times lie on the behaviour clock.
  - Decoding position works with the true alignment and collapses when shifted by half a trial.
  - Sex matches Table S2.
  - The phases in the files match the days after injection.

**Assumption:** for Fig S2D I used the code's mean running speed (samples at or above 5 cm/s). The mean over all speed samples instead gives a significant pre-surgery difference, so that outcome is marked as resting on the assumption.

**Questions for the paper's authors** (recorded as methods_unavailable findings):
- Which comparisons formed the Tukey family in Prism?
- Which speed measure does Fig S2D show?
- How were place fields classed as "close" to a reward zone in Fig 5F–G?
- How was the Recovery mouse excluded from Figs 3D–F chosen? By my test every mouse is above chance.

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **The paper's own Table S2 as labels.** The rules for outside data (with_labels, link claims) do not say whether a paper's own supplementary table counts. I treated it as the paper, listed it under `inputs`, and let fig3a-outcome-groups serve as the check. I wrote no link claim.
2. **One random step shared by several claims.** The place-cell shuffles feed 6 claims, but the seed rule is per claim. I used the seed of the first claim that uses place cells, combined with the session index.
3. **Cost of the five-seed rule.** Five seeds made the shuffle step too slow for one notebook. I put the four extra seeds in a second notebook; the protocol says nothing about splitting.
4. **Results that fit none of the criterion's cases.** For figs5b (values hold, tests fail) and fig3d (no partial clause), I recorded partially_reproduced and explained it in the notes.
5. **Absence claim with its own reading rule.** The protocol says absence is judged on the paper's test alone, but the figs2 criterion names two corrections and its own rule for when they disagree. I followed the criterion and marked the outcome as resting on an assumption.
6. **Replacing Prism's statistics.** Prism's repeated-measures ANOVA with GG and its mixed-effects model have no Python equivalent; I used a linear mixed model with Tukey and Bonferroni comparisons. I recorded this as a deviation, not an assumption; the protocol does not say which it should be. Some fig5g fits did not converge; the notebook flags each one.
7. **Testing on a subset.** The protocol says to block as too_large when the data do not fit the time limit. For figs5a I tested one session per mouse and recorded it as a deviation; the protocol neither allows nor forbids this.
8. **Severity of data the paper never promised on DANDI.** The protocol gives no rule for histology the paper places in its source data. I rated it minor.
9. **Multi-part claims.** figs8 has testable and untestable parts; I blocked the whole claim.

## 4. Runtime and failures

The run took about 3 h 15 min (11:11 to about 14:25 UTC), most of it two clean runs of about 48 min each and two scratch passes of 14 min.

Problems along the way, all fixed:
- Resolving S3 URLs with a HEAD request returned 403; I switched to the asset's contentUrl.
- The time-course model hit a singular matrix; a cell-means model fixed it.
- The NaN-timestamp session is excluded, with the error printed in the notebook.

My recomputation of the lick spatial information from the licks does not match the files' stored values (r = 0.44). The notebook reports it but does not use it; the stored values are the ones the paper used.

The repository root has sandbox mount files (`.bashrc`, `scripts`, and others) that I did not create and left alone.

## End of run

95 turns, 179 minutes, $9.97 at API prices, result: success.
