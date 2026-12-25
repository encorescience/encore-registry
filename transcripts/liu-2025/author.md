# liu-2025 · author · run 49208866680

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs entries claims attempts paper tools | head -80; wc -l docs/protocol.md README.md docs/design.md
```

```
Mon Dec 14 04:02:48 UTC 2026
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
[... 94 more lines not kept]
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
cat README.md | head -80; cat claims/liu-2025.yaml; ls paper; cat papers/datasets/liu-2025.yaml; ls questions | grep liu; ls papers/author-notes | grep liu
```

```
<persisted-output>
Output too large (34.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ddcf6bb2-e9a8-4d14-aed4-4f0ee3a07205/tool-results/bvbtg1r06.txt

Preview (first 2KB):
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
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/liu-2025.yaml; ls -la paper; cat papers/datasets/liu-2025.yaml; ls questions | grep liu; ls papers/author-notes | grep liu
```

```
# Claims for Liu et al. (2025), "Mapping of blood flow and slow speckle tissue dynamics using
# laser speckle contrast imaging", Biomedical Optics Express, doi:10.1364/boe.570754, tested on
# DANDI:001541.
#
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub
# Actions"), 2026-12-08, protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: the version of record, open access, as served by Europe PMC (PMC12684006, JATS XML
# flattened; paper/10.1364-boe.570754.txt): main text, Materials and methods, figure legends,
# Discussion. The paper has no supplement. No PDF was supplied. The flattened text drops the
# three display equations; they were read from the same record's JATS XML on Europe PMC
# (fullTextXML for PMC12684006) and are, as transcribed there (to be checked against the
# version of record before use):
#   Eq. 1  K(T) = std(I(T)) / <I(T)>
#   Eq. 2  K_FSD(T) = beta^0.5 { rho1^2 [e^(-2 sqrt(x1)) (4 x1 + 6 sqrt(x1) + 3) - 3 + 2 x1] / (2 x1^2)
#            + 8 rho1 (1 - rho1) [e^(-sqrt(x1)) (2 x1 + 6 sqrt(x1) + 6) - 6 + x1] / x1^2
#            + (1 - rho1)^2 }^0.5,  x1 = T / tau_c1  (multiple scattering, unordered motion)
#   Eq. 3  K_SSD(T) = beta'^0.5 { rho'^2 [e^(-2 x2) - 1 + 2 x2] / (2 x2^2)
#            + 4 rho' (1 - rho') [e^(-x2) - 1 + x2] / x2^2 + (1 - rho')^2 }^0.5,  x2 = T / tau_c2
#   with beta' = beta (1 - rho1)^2 and rho' = rho2 / (1 - rho1), so rho2 = rho' (1 - rho1).
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/10.1364-boe.570754.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ddcf6bb2-e9a8-4d14-aed4-4f0ee3a07205/tool-results/bqra5uidt.txt"
}
```

```
1	DOI: 10.1364/boe.570754
2	Version: as served by europe_pmc
3	Source: europe_pmc (PMC12684006, open access JATS)
4	Stored: 2026-12-08
5	Extracted: JATS XML flattened
6	------------------------------------------------------------------------
7	Mapping of blood flow and slow speckle tissue dynamics using laser speckle contrast imaging
8	
9	## Abstract
10	
11	Laser speckle contrast imaging (LSCI) is a wide-field optical technique commonly used to monitor cerebral blood flow (CBF). Recently, we have discovered that besides the fast-decorrelating signals from blood flow, LSCI can also detect slow-decorrelating signals associated with cellular activity. The ability to image these signals has significant implications for various research areas such as ischemic stroke, as it enables longitudinal monitoring of both vascular and cellular dynamics, offering new biomarkers for tissue viability, injury progression, and therapeutic response. Here, we demonstrated that epi-illumination LSCI enables the mapping of both slow speckle dynamics (SSD) for evaluating cellular dynamics and traditional fast speckle dynamics (FSD) for evaluating CBF. We found that SSD signals are much more evident with epi-illumination than with conventional oblique illumination LSCI. Using mouse models of ischemic stroke, including both permanent and transient occlusion of the distal middle cerebral artery (dMCA), we demonstrated the system’s ability to track stroke progression from minutes to days post-stroke. This study establishes a powerful, label-free imaging tool for investigating both cellular and vascular health during stroke core evolution.
12	
13	## Introduction
14	
15	Laser speckle contrast imaging (LSCI) has been widely used to image cerebral blood flow (CBF) in the cerebral cortex of mice and other small animals. LSCI quantifies red blood cell (RBC) velocity by analyzing the statistics of speckle patterns, which arise from the interference of scattered photons—where increased flow results in 
[... 112 more lines not kept]
```

**Agent**

Now the example entry and docs on DANDI, plus the design doc quickly.

**Agent calls Bash**

```bash
ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -150; cat docs/archives/dandi.md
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
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/001541/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/001541/versions/" | python -m json.tool
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
V=0.260921.1805; curl -s "https://api.dandiarchive.org/api/dandisets/001541/versions/$V/assets/?page_size=100" | python -c "
import json,sys; d=json.load(sys.stdin)
for a in d['results']: print(a['asset_id'], a['size']/1e6, a['path'])"; curl -s "https://api.dandiarchive.org/api/dandisets/001541/versions/$V/" | python -c "
import json,sys; d=json.load(sys.stdin); print(d.get('description')); print(json.dumps(d.get('relatedResource'),indent=1)); print(d.get('assetsSummary')); print(d.get('doi'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev 2>&1 | tail -1; source dev/bin/activate && uv pip install -q pynwb h5py remfile dandi numpy scipy matplotlib pandas 2>&1 | tail -2; python -c "import pynwb,remfile;print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/survey.py <<'EOF'
import h5py, remfile, requests, sys
V="0.260921.1805"
r=requests.get(f"https://api.dandiarchive.org/api/dandisets/001541/versions/{V}/assets/?page_size=100").json()
for a in sorted(r['results'], key=lambda a:a['path']):
    url=f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"
    f=h5py.File(remfile.File(requests.head(url,allow_redirects=True).url),'r')
    print("=====",a['path'])
    for k in ['session_description','identifier','session_start_time','experiment_description']:
        if k in f: print(k, f[k][()])
    def vis(name,obj):
        if isinstance(obj,h5py.Dataset):
            print("  ",name,obj.shape,obj.dtype, dict((k,(v if not hasattr(v,'shape') or v.size<5 else v.shape)) for k,v in obj.attrs.items() if k not in ('namespace','object_id')))
        else:
            at={k:v for k,v in obj.attrs.items() if k not in ('namespace','object_id')}
            if at: print("  ",name+"/",at)
    f.visititems(vis)
EOF
source $TMPDIR/dev/bin/activate; python $TMPDIR/survey.py 2>&1 | grep -v "specifications\|^   general/subject/" > $TMPDIR/survey.txt; wc -l $TMPDIR/survey.txt; head -150 $TMPDIR/survey.txt
```

```
288 /tmp/claude-1001/survey.txt
===== sub-001/sub-001_ses-20240709_obj-139yriy_image.nwb
session_description b'LSCI SSD imaging of headfixed mouse'
identifier b'Mouse001_07_09_BL13_SSD_Fitting'
session_start_time [b'2024-07-09T00:00:00.000000-04:00']
   file_create_date (1,) object {}
   general/experiment_description () object {}
   general/experimenter (1,) object {}
   general/institution () object {}
   general/keywords (3,) object {}
   general/was_generated_by (1, 2) object {}
   identifier () object {}
   processing/fitting_results/ {'description': 'Contains fitting results', 'neurodata_type': 'ProcessingModule'}
   processing/fitting_results/Beta/ {'comments': 'no comments', 'description': 'Fitting Beta', 'neurodata_type': 'ImageSeries'}
   processing/fitting_results/Beta/data (8, 1440, 1080) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'a.u.'}
   processing/fitting_results/Beta/timestamps (8,) float64 {'interval': np.int64(1), 'unit': 'seconds'}
   processing/fitting_results/R/ {'comments': 'no comments', 'description': 'Fitting R', 'neurodata_type': 'ImageSeries'}
   processing/fitting_results/R/data (8, 1440, 1080) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'a.u.'}
   processing/fitting_results/R/timestamps (8,) float64 {'interval': np.int64(1), 'unit': 'seconds'}
   processing/fitting_results/Rho/ {'comments': 'no comments', 'description': 'Fitting Rho', 'neurodata_type': 'ImageSeries'}
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "=====\|identifier b\|data (" $TMPDIR/survey.txt | sed -n '1,200p' | grep -v "^.*Beta\|Rho\|/R/"
```

```
1:===== sub-001/sub-001_ses-20240709_obj-139yriy_image.nwb
3:identifier b'Mouse001_07_09_BL13_SSD_Fitting'
23:   processing/fitting_results/Tau/data (8, 1440, 1080) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'a.u.'}
28:===== sub-001/sub-001_ses-20240709_obj-1rul5j5_image.nwb
30:identifier b'Mouse001_07_09_BL13_SSD_Contrast'
41:   processing/contrast/K/data (8, 35, 1440, 1080) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'a.u.'}
44:   processing/contrast/Texp/data (35,) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'ms'}
49:===== sub-001/sub-001_ses-20240709_obj-1wcj2w_image.nwb
51:identifier b'Mouse001_07_09_BL13_FSD_Contrast'
62:   processing/contrast/K/data (8, 20, 1440, 1080) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'a.u.'}
65:   processing/contrast/Texp/data (20,) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'ms'}
70:===== sub-001/sub-001_ses-20240709_obj-z6i7uy_image.nwb
72:identifier b'Mouse001_07_09_BL13_FSD_Fitting'
92:   processing/fitting_results/Tau/data (8, 1440, 1080) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'a.u.'}
97:===== sub-002/sub-002_ses-20240722_obj-10006a5_image.nwb
99:identifier b'Mouse002_07_22_BL14_SSD_Contrast'
110:   processing/contrast/K/data (7, 35, 1440, 1080) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'a.u.'}
113:   processing/contrast/Texp/data (35,) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'ms'}
118:===== sub-002/sub-002_ses-20240722_obj-1okhdic_image.nwb
120:identifier b'Mouse002_07_22_BL14_FSD_Contrast'
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/meta.py <<'EOF'
import h5py, remfile, requests, numpy as np
V="0.260921.1805"
r=requests.get(f"https://api.dandiarchive.org/api/dandisets/001541/versions/{V}/assets/?page_size=100").json()
for a in sorted(r['results'], key=lambda a:a['path']):
    url=f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"
    f=h5py.File(remfile.File(requests.head(url,allow_redirects=True).url),'r')
    print("=====",a['path'], f['identifier'][()].decode())
    g=f['general']
    for k in ['experiment_description','experimenter','institution','keywords','was_generated_by']:
        print(' ',k, g[k][()])
    if 'subject' in g:
        for k in g['subject']: print('  subject',k,g['subject'][k][()])
    for mod in f['processing']:
        for s in f['processing'][mod]:
            d=f['processing'][mod][s]
            print('  ',s,'ts',d['timestamps'][()], 'chunks',d['data'].chunks, d['data'].compression)
            if s=='Texp': print('   Texp',d['data'][()])
            for k in d.attrs: 
                if k in ('description','comments'): pass
EOF
source $TMPDIR/dev/bin/activate; python $TMPDIR/meta.py 2>&1
```

```
===== sub-001/sub-001_ses-20240709_obj-139yriy_image.nwb Mouse001_07_09_BL13_SSD_Fitting
  experiment_description b'Post-stroke LSCI imaging of blood flow and slow dynamics'
  experimenter [b'Bingxue Liu']
  institution b'Boston University'
  keywords [b'LSCI' b'Laser speckle' b'Imaging']
  was_generated_by [[b'matnwb' b'2.10.0']]
  subject age b'P31W'
  subject description b'07_09_BL13'
  subject sex b'F'
  subject species b'Mus musculus'
  subject subject_id b'001'
   Beta ts [ 0.   0.5  1.   3.   5.   7.  24.  48. ] chunks (1, 1440, 1080) gzip
   R ts [ 0.   0.5  1.   3.   5.   7.  24.  48. ] chunks (1, 1440, 1080) gzip
   Rho ts [ 0.   0.5  1.   3.   5.   7.  24.  48. ] chunks (1, 1440, 1080) gzip
   Tau ts [ 0.   0.5  1.   3.   5.   7.  24.  48. ] chunks (1, 1440, 1080) gzip
===== sub-001/sub-001_ses-20240709_obj-1rul5j5_image.nwb Mouse001_07_09_BL13_SSD_Contrast
  experiment_description b'Post-stroke LSCI imaging of blood flow and slow dynamics'
  experimenter [b'Bingxue Liu']
  institution b'Boston University'
  keywords [b'LSCI' b'Laser speckle' b'Imaging']
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/t1.py <<'EOF'
import h5py, remfile, requests, numpy as np, time, resource
V="0.260921.1805"
r=requests.get(f"https://api.dandiarchive.org/api/dandisets/001541/versions/{V}/assets/?page_size=100").json()
A={a['path'].split('_obj-')[0].split('/')[1]+'_'+a['path'].split('obj-')[1][:4]:a for a in r['results']}
def op(aid):
    url=f"https://api.dandiarchive.org/api/assets/{aid}/download/"
    return h5py.File(remfile.File(requests.head(url,allow_redirects=True).url),'r')
f=op('fc5a2cb3-6632-42ed-8ac4-ae90f2c367f9')  # sub-001 FSD fit
t=time.time(); fr={k:f['processing/fitting_results'][k]['data'][0] for k in ['Beta','R','Rho','Tau']}; print('fit frame 4 maps',time.time()-t)
for k,v in fr.items(): print(k, np.nanpercentile(v,[0,1,25,50,75,99,100]), np.isnan(v).mean())
f=op('4d9f7d15-effe-4e02-b8e8-7339142d1ddf') # sub-001 FSD contrast
t=time.time(); K=f['processing/contrast/K/data'][0]; print('K chunk',time.time()-t, K.shape)
print(np.nanpercentile(K[0],[0,1,50,99,100]), np.nanpercentile(K[-1],[0,1,50,99,100]), np.isnan(K).mean())
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
EOF
source $TMPDIR/dev/bin/activate; python $TMPDIR/t1.py
```

```
Mon Dec 14 04:04:21 UTC 2026
fit frame 4 maps 1.2807886600494385
Beta [0.69923044 0.69923044 0.69923044 0.69923044 0.69923044 0.69923044
 0.69923044] 0.0
R [0.90387367 0.9575767  0.98309137 0.98990134 0.99438037 0.99905642
 0.99996542] 0.0
Rho [0.76432521 0.90641266 0.93434152 0.94657346 0.9588064  0.9761434
 1.        ] 0.0
Tau [ 0.08206919  0.13077289  0.25926565  0.33332679  0.45791103  0.82643937
 17.73952122] 0.0
K chunk 4.1161909103393555 (20, 1440, 1080)
[0.11309541 0.14164668 0.22688454 0.31316546 0.77215421] [0.01727598 0.02474386 0.05021826 0.08703239 0.21687359] 0.0
0.80506 GB
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t2.py <<'EOF'
import h5py, remfile, requests, numpy as np, time
V="0.260921.1805"
r=requests.get(f"https://api.dandiarchive.org/api/dandisets/001541/versions/{V}/assets/?page_size=100").json()
def op(aid):
    url=f"https://api.dandiarchive.org/api/assets/{aid}/download/"
    return h5py.File(remfile.File(requests.head(url,allow_redirects=True).url),'r')
np.set_printoptions(precision=4, suppress=True, linewidth=200)
store={}
for a in sorted(r['results'], key=lambda a:a['path']):
    f=op(a['asset_id']); ident=f['identifier'][()].decode()
    if 'Fitting' not in ident: continue
    g=f['processing/fitting_results']; ts=g['Tau/timestamps'][()]
    print('=====',ident, a['path'])
    for i,t in enumerate(ts):
        row=[]
        for k in ['Beta','Rho','Tau','R']:
            v=g[k]['data'][i].astype(np.float32); store[(ident,k,i)]=v
            row.append(f"{k}: med {np.nanmedian(v):.4g} mean {np.nanmean(v):.4g} sd {np.nanstd(v):.3g} nan {np.isnan(v).mean():.3f}")
        print(f" t={t}", ' | '.join(row))
np.savez_compressed('/tmp/claude-1001/fits.npz', **{f"{a}|{b}|{c}":v for (a,b,c),v in store.items()})
EOF
source $TMPDIR/dev/bin/activate; time python $TMPDIR/t2.py
```

```
===== Mouse001_07_09_BL13_SSD_Fitting sub-001/sub-001_ses-20240709_obj-139yriy_image.nwb
 t=0.0 Beta: med 0.001389 mean 0.001602 sd 0.000984 nan 0.000 | Rho: med 0.6533 mean 0.6333 sd 0.101 nan 0.000 | Tau: med 2090 mean 2247 sd 777 nan 0.000 | R: med 0.9793 mean 0.9777 sd 0.00973 nan 0.000
 t=0.5 Beta: med 0.009639 mean 0.01064 sd 0.00551 nan 0.000 | Rho: med 0.823 mean 0.818 sd 0.0841 nan 0.000 | Tau: med 3787 mean 3900 sd 913 nan 0.000 | R: med 0.9908 mean 0.9903 sd 0.00312 nan 0.000
 t=1.0 Beta: med 0.01352 mean 0.01485 sd 0.00797 nan 0.000 | Rho: med 0.7616 mean 0.7685 sd 0.0877 nan 0.000 | Tau: med 5887 mean 6330 sd 2.21e+03 nan 0.000 | R: med 0.9945 mean 0.9942 sd 0.00237 nan 0.000
 t=3.0 Beta: med 0.007008 mean 0.007343 sd 0.0031 nan 0.000 | Rho: med 0.7638 mean 0.7603 sd 0.0564 nan 0.000 | Tau: med 3156 mean 3188 sd 591 nan 0.000 | R: med 0.9883 mean 0.9874 sd 0.00399 nan 0.000
 t=5.0 Beta: med 0.005712 mean 0.00584 sd 0.00208 nan 0.000 | Rho: med 0.7519 mean 0.7446 sd 0.0532 nan 0.000 | Tau: med 2201 mean 2203 sd 266 nan 0.000 | R: med 0.979 mean 0.9782 sd 0.00491 nan 0.000
 t=7.0 Beta: med 0.005137 mean 0.005333 sd 0.00202 nan 0.000 | Rho: med 0.6532 mean 0.65 sd 0.0543 nan 0.000 | Tau: med 3215 mean 3220 sd 412 nan 0.000 | R: med 0.9891 mean 0.9889 sd 0.00221 nan 0.000
 t=24.0 Beta: med 0.003721 mean 0.004002 sd 0.00181 nan 0.000 | Rho: med 0.6501 mean 0.646 sd 0.0682 nan 0.000 | Tau: med 2714 mean 2723 sd 372 nan 0.000 | R: med 0.9867 mean 0.9863 sd 0.00288 nan 0.000
 t=48.0 Beta: med 0.002748 mean 0.002898 sd 0.00129 nan 0.000 | Rho: med 0.6837 mean 0.6709 sd 0.0981 nan 0.000 | Tau: med 2815 mean 2863 sd 627 nan 0.000 | R: med 0.9882 mean 0.9872 sd 0.00459 nan 0.000
===== Mouse001_07_09_BL13_FSD_Fitting sub-001/sub-001_ses-20240709_obj-z6i7uy_image.nwb
 t=0.0 Beta: med 0.6992 mean 0.6992 sd 1.19e-07 nan 0.000 | Rho: med 0.9466 mean 0.9458 sd 0.0167 nan 0.000 | Tau: med 0.3333 mean 0.3728 sd 0.168 nan 0.000 | R: med 0.9899 mean 0.9876 sd 0.00919 nan 0.0
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/t3.py <<'EOF'
import numpy as np
from scipy import ndimage
d=np.load('/tmp/claude-1001/fits.npz')
keys=list(d.keys())
def hp(m):
    m=np.log(m); m=m-ndimage.gaussian_filter(m,20); return (m-m.mean())/m.std()
def shift(a,b):
    F=np.fft.fft2(a)*np.conj(np.fft.fft2(b)); c=np.fft.ifft2(F/np.abs(F)).real
    i=np.unravel_index(np.argmax(c),c.shape); s=[(i[k] if i[k]<c.shape[k]//2 else i[k]-c.shape[k]) for k in range(2)]
    return s, c.max()
maps={}
for k in keys:
    ident,var,i=k.split('|')
    if var=='Tau' and 'FSD' in ident: maps[(ident[:8],int(i))]=hp(1/d[k])
for sub in ['Mouse001','Mouse002','Mouse003']:
    base=maps[(sub,0)]
    for (s,i),m in sorted(maps.items()):
        if s!=sub: continue
        sh,pk=shift(m,base); r=np.corrcoef(m.ravel(),base.ravel())[0,1]
        print(sub,i,'shift',sh,'peak %.3f'%pk,'r0 %.3f'%r)
# cross-subject
for a in ['Mouse001','Mouse002','Mouse003']:
    for b in ['Mouse001','Mouse002','Mouse003']:
        if a<b: print(a,b,'baseline r %.3f'%np.corrcoef(maps[(a,0)].ravel(),maps[(b,0)].ravel())[0,1], shift(maps[(a,0)],maps[(b,0)]))
EOF
source $TMPDIR/dev/bin/activate; python $TMPDIR/t3.py
```

```
Mon Dec 14 04:08:04 UTC 2026
Mouse001 0 shift [np.int64(0), np.int64(0)] peak 1.000 r0 1.000
Mouse001 1 shift [np.int64(0), np.int64(0)] peak 0.007 r0 0.509
Mouse001 2 shift [np.int64(0), np.int64(0)] peak 0.011 r0 0.385
Mouse001 3 shift [np.int64(0), np.int64(27)] peak 0.005 r0 0.343
Mouse001 4 shift [np.int64(0), np.int64(0)] peak 0.005 r0 0.391
Mouse001 5 shift [np.int64(0), np.int64(70)] peak 0.005 r0 0.373
Mouse001 6 shift [np.int64(-3), np.int64(0)] peak 0.005 r0 0.392
Mouse001 7 shift [np.int64(0), np.int64(-242)] peak 0.004 r0 0.266
Mouse002 0 shift [np.int64(0), np.int64(0)] peak 1.000 r0 1.000
Mouse002 1 shift [np.int64(0), np.int64(0)] peak 0.006 r0 0.593
Mouse002 2 shift [np.int64(0), np.int64(0)] peak 0.005 r0 0.577
Mouse002 3 shift [np.int64(-393), np.int64(0)] peak 0.004 r0 0.314
Mouse002 4 shift [np.int64(0), np.int64(-304)] peak 0.005 r0 0.389
Mouse002 5 shift [np.int64(292), np.int64(-388)] peak 0.004 r0 0.350
Mouse002 6 shift [np.int64(0), np.int64(-182)] peak 0.004 r0 0.357
Mouse002 7 shift [np.int64(-62), np.int64(0)] peak 0.004 r0 0.308
Mouse003 0 shift [np.int64(0), np.int64(0)] peak 1.000 r0 1.000
Mouse003 1 shift [np.int64(11), np.int64(0)] peak 0.005 r0 0.521
Mouse003 2 shift [np.int64(0), np.int64(0)] peak 0.005 r0 0.509
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t4.py <<'EOF'
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
d=np.load('/tmp/claude-1001/fits.npz')
fig,ax=plt.subplots(3,4,figsize=(16,10))
for r,sub in enumerate(['Mouse001_07_09_BL13','Mouse002_07_22_BL14','Mouse003_08_22_BL18']):
    for c,(var,typ,i) in enumerate([('Tau','FSD',0),('Tau','FSD',7 if r<2 else 10),('Tau','SSD',0),('Rho','FSD',0)]):
        m=d[f'{sub}_{typ}_Fitting|{var}|{i}']; m=1/m if var=='Tau' else m
        ax[r,c].imshow(m,cmap='gray',vmin=np.percentile(m,1),vmax=np.percentile(m,99)); ax[r,c].set_title(f'{sub[:8]} {typ} {var} {i}')
plt.tight_layout(); plt.savefig('/tmp/claude-1001/maps.png',dpi=60)
EOF
source $TMPDIR/dev/bin/activate; python $TMPDIR/t4.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/maps.png"
}
```

```
(Bash completed with no output)
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/t5.py <<'EOF'
import numpy as np
from scipy import ndimage, signal
d=np.load('/tmp/claude-1001/fits.npz')
def prep(m):
    m=np.log(1/m); m=ndimage.gaussian_filter(m,3)-ndimage.gaussian_filter(m,30); return (m-m.mean())/m.std()
for sub,n in [('Mouse001_07_09_BL13',8),('Mouse002_07_22_BL14',8),('Mouse003_08_22_BL18',11)]:
    b=prep(d[f'{sub}_FSD_Fitting|Tau|0'])[::2,::2]
    for i in range(n):
        m=prep(d[f'{sub}_FSD_Fitting|Tau|{i}'])[::2,::2]
        c=signal.fftconvolve(m,b[::-1,::-1],mode='same')/m.size
        cy,cx=np.array(c.shape)//2; w=40
        sub_c=c[cy-w:cy+w,cx-w:cx+w]; iy,ix=np.unravel_index(np.argmax(sub_c),sub_c.shape)
        print(sub[:8],i,'shift(px, full res) dy %d dx %d'%(2*(iy-w),2*(ix-w)),'peak r %.3f'%sub_c.max(),'r at 0 %.3f'%c[cy,cx])
EOF
source $TMPDIR/dev/bin/activate; python $TMPDIR/t5.py
```

```
Mouse001 0 shift(px, full res) dy 0 dx 0 peak r 0.999 r at 0 0.999
Mouse001 1 shift(px, full res) dy 0 dx 0 peak r 0.601 r at 0 0.601
Mouse001 2 shift(px, full res) dy 10 dx -18 peak r 0.448 r at 0 0.403
Mouse001 3 shift(px, full res) dy 0 dx 0 peak r 0.300 r at 0 0.300
Mouse001 4 shift(px, full res) dy 0 dx 0 peak r 0.358 r at 0 0.358
Mouse001 5 shift(px, full res) dy 0 dx 0 peak r 0.338 r at 0 0.338
Mouse001 6 shift(px, full res) dy 0 dx 0 peak r 0.354 r at 0 0.354
Mouse001 7 shift(px, full res) dy -28 dx 0 peak r 0.266 r at 0 0.143
Mouse002 0 shift(px, full res) dy 0 dx 0 peak r 0.999 r at 0 0.999
Mouse002 1 shift(px, full res) dy 2 dx 0 peak r 0.725 r at 0 0.717
Mouse002 2 shift(px, full res) dy 0 dx 0 peak r 0.680 r at 0 0.680
Mouse002 3 shift(px, full res) dy 0 dx 0 peak r 0.164 r at 0 0.164
Mouse002 4 shift(px, full res) dy 0 dx 0 peak r 0.303 r at 0 0.303
Mouse002 5 shift(px, full res) dy 0 dx 0 peak r 0.240 r at 0 0.240
Mouse002 6 shift(px, full res) dy 0 dx 0 peak r 0.257 r at 0 0.257
Mouse002 7 shift(px, full res) dy -26 dx 0 peak r 0.282 r at 0 0.211
Mouse003 0 shift(px, full res) dy 0 dx 0 peak r 1.000 r at 0 1.000
Mouse003 1 shift(px, full res) dy 2 dx 0 peak r 0.599 r at 0 0.597
Mouse003 2 shift(px, full res) dy 6 dx 0 peak r 0.580 r at 0 0.576
Mouse003 3 shift(px, full res) dy 10 dx 0 peak r 0.520 r at 0 0.508
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/t6.py <<'EOF'
import h5py, remfile, requests, numpy as np, time
from scipy.optimize import least_squares
V="0.260921.1805"
r=requests.get(f"https://api.dandiarchive.org/api/dandisets/001541/versions/{V}/assets/?page_size=100").json()
def op(aid):
    url=f"https://api.dandiarchive.org/api/assets/{aid}/download/"
    return h5py.File(remfile.File(requests.head(url,allow_redirects=True).url),'r')
files={}
for a in r['results']:
    f=op(a['asset_id']); files[f['identifier'][()].decode()]=f
def k_fsd(T,beta,rho,tau):
    x=T/tau; s=np.sqrt(x)
    e2=(np.exp(-2*s)*(4*x+6*s+3)-3+2*x)/(2*x**2); e1=(np.exp(-s)*(2*x+6*s+6)-6+x)/x**2
    return np.sqrt(beta*(rho**2*e2+8*rho*(1-rho)*e1+(1-rho)**2))
def k_ssd(T,beta,rho,tau):
    x=T/tau
    return np.sqrt(beta*(rho**2*(np.exp(-2*x)-1+2*x)/(2*x**2)+4*rho*(1-rho)*(np.exp(-x)-1+x)/x**2+(1-rho)**2))
print('x->0 check', k_fsd(np.array([1e-4]),1,0.5,1), k_ssd(np.array([1e-4]),1,0.5,1))
def fit(T,K,model,beta,tau0s):
    best=None
    for t0 in tau0s:
        res=least_squares(lambda p: model(T,beta,p[0],np.exp(p[1]))-K, [0.5,np.log(t0)], bounds=([0,-20],[1,20]))
        if best is None or res.cost<best.cost: best=res
    return best.x[0], np.exp(best.x[1])
rng=np.random.default_rng(0)
for sub in ['Mouse001_07_09_BL13','Mouse002_07_22_BL14','Mouse003_08_22_BL18']:
  for typ in ['FSD','SSD']:
    fc=files[f'{sub}_{typ}_Contrast']; ff=files[f'{sub}_{typ}_Fitting']
    T=fc['processing/contrast/Texp/data'][()]
    t=time.time(); K=fc['processing/contrast/K/data'][0]; tl=time.time()-t
    ys=rng.integers(50,1390,40); xs=rng.integers(50,1030,40)
    sel = T>=1000 if typ=='SSD' else np.ones(len(T),bool)
    Ts=T[sel]
    B=ff['processing/fitting_results/Beta/data'][0]; Rh=ff['processing/fitting_results/Rho/data'][0]; Ta=ff['processing/fitting_results/Tau/data'][0]; R=ff['processing/fitting_results/R/data'][0]
    out=[]
    for y,x in zip(ys,xs):
        k=K[sel,y,x]
        beta = 0.6992 if typ=='FSD' else k[0]**2
        model=k_fsd if typ=='FSD' else k_ssd
        rho,tau=fit(Ts,k,model,B[y,x],[0.1,0.3,1,3] if typ=='FSD' else [300,1000,3000,10000])
        kf=model(Ts,B[y,x],Rh[y,x],Ta[y,x])
        out.append((B[y,x], k[0]**2, rho, Rh[y,x], tau, Ta[y,x], np.corrcoef(k,kf)[0,1], R[y,x]))
    o=np.array(out)
    print(sub[:8],typ,'load %.1fs'%tl,'K[T0] med %.3f'%np.median(K[0]))
    print('  beta stored vs K(first)^2: maxrel %.3g'%np.max(np.abs(o[:,0]-o[:,1])/o[:,1]))
    print('  rho mine vs stored: median abs diff %.4f'%np.median(np.abs(o[:,2]-o[:,3])), ' tau rel diff median %.4f max %.3f'%(np.median(np.abs(o[:,4]/o[:,5]-1)),np.max(np.abs(o[:,4]/o[:,5]-1))))
    print('  R corr(meas, stored-fit) vs stored R: ', np.round(o[:5,6],4), np.round(o[:5,7],4), 'R^2?', np.round(o[:5,6]**2,4))
EOF
source $TMPDIR/dev/bin/activate; python $TMPDIR/t6.py
```

```
Mon Dec 14 04:09:12 UTC 2026
x->0 check [0.99734223] [0.99998333]
Mouse001 FSD load 4.0s K[T0] med 0.227
  beta stored vs K(first)^2: maxrel 36
  rho mine vs stored: median abs diff 0.0030  tau rel diff median 0.0735 max 0.168
  R corr(meas, stored-fit) vs stored R:  [0.9934 0.9937 0.9967 0.9986 0.9981] [0.98   0.9758 0.9906 0.9946 0.992 ] R^2? [0.9868 0.9873 0.9935 0.9972 0.9963]
Mouse001 SSD load 6.3s K[T0] med 0.063
  beta stored vs K(first)^2: maxrel 0
  rho mine vs stored: median abs diff 0.0184  tau rel diff median 0.1346 max 0.300
  R corr(meas, stored-fit) vs stored R:  [0.9948 0.9956 0.9939 0.9959 0.9937] [0.9817 0.9804 0.9853 0.9807 0.9718] R^2? [0.9897 0.9913 0.9879 0.9918 0.9874]
Mouse002 FSD load 4.1s K[T0] med 0.207
  beta stored vs K(first)^2: maxrel 42.9
  rho mine vs stored: median abs diff 0.0007  tau rel diff median 0.0133 max 0.085
  R corr(meas, stored-fit) vs stored R:  [0.9994 0.9994 0.9989 0.9979 0.9985] [0.9988 0.9987 0.9968 0.9952 0.9949] R^2? [0.9988 0.9987 0.9978 0.9957 0.9969]
Mouse002 SSD load 6.4s K[T0] med 0.059
  beta stored vs K(first)^2: maxrel 0
  rho mine vs stored: median abs diff 0.0096  tau rel diff median 0.0413 max 0.241
  R corr(meas, stored-fit) vs stored R:  [0.9967 0.9972 0.9967 0.9958 0.9956] [0.993  0.9905 0.991  0.9866 0.9898] R^2? [0.9934 0.9943 0.9934 0.9915 0.9912]
Mouse003 FSD load 4.2s K[T0] med 0.264
  beta stored vs K(first)^2: maxrel 18
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t7.py <<'EOF'
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy import ndimage
d=np.load('/tmp/claude-1001/fits.npz')
subs=[('Mouse001_07_09_BL13',[0,.5,1,3,5,7,24,48]),('Mouse002_07_22_BL14',[0,.5,1,3,5,7,24,48]),('Mouse003_08_22_BL18',[0,.5,1,1.5,1.5,1.5,3,5,7,24,48])]
fig,ax=plt.subplots(6,11,figsize=(33,22))
for r,(sub,ts) in enumerate(subs):
  for j,typ in enumerate(['FSD','SSD']):
    b=1/d[f'{sub}_{typ}_Fitting|Tau|0']
    for i,t in enumerate(ts):
        m=1/d[f'{sub}_{typ}_Fitting|Tau|{i}']
        q=ndimage.uniform_filter(m,25)/ndimage.uniform_filter(b,25)
        a=ax[2*r+j,i]; im=a.imshow(q,cmap='RdBu_r',vmin=0,vmax=2); a.set_title(f'{sub[:8]} {typ} t={t} med {np.median(q):.2f}')
plt.tight_layout(); plt.savefig('/tmp/claude-1001/ratios.png',dpi=35)
EOF
source $TMPDIR/dev/bin/activate; python $TMPDIR/t7.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/ratios.png"
}
```

```
(Bash completed with no output)
```

Result: no output.

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/t8.py <<'EOF'
import numpy as np
from scipy import ndimage, signal
d=np.load('/tmp/claude-1001/fits.npz')
def prep(m):
    m=ndimage.gaussian_filter(m,3)-ndimage.gaussian_filter(m,30); return (m-m.mean())/m.std()
def sh(a,b,w=40):
    a=prep(a)[::2,::2]; b=prep(b)[::2,::2]
    c=signal.fftconvolve(a,b[::-1,::-1],mode='same')/a.size; cy,cx=np.array(c.shape)//2
    s=c[cy-w:cy+w,cx-w:cx+w]; iy,ix=np.unravel_index(np.argmax(s),s.shape); return 2*(iy-w),2*(ix-w),s.max(),c[cy,cx]
for sub,n in [('Mouse001_07_09_BL13',8),('Mouse002_07_22_BL14',8),('Mouse003_08_22_BL18',11)]:
    for i in range(n):
        f=np.log(1/d[f'{sub}_FSD_Fitting|Tau|{i}']); s=-np.log(d[f'{sub}_SSD_Fitting|Beta|{i}'])
        print(sub[:8],i,'FSD vs SSD(-log beta) shift',sh(s,f))
EOF
source $TMPDIR/dev/bin/activate; python $TMPDIR/t8.py
```

```
Mon Dec 14 04:11:09 UTC 2026
Mouse001 0 FSD vs SSD(-log beta) shift (np.int64(0), np.int64(0), np.float32(0.80462456), np.float32(0.80462456))
Mouse001 1 FSD vs SSD(-log beta) shift (np.int64(0), np.int64(0), np.float32(0.8159807), np.float32(0.8159807))
Mouse001 2 FSD vs SSD(-log beta) shift (np.int64(0), np.int64(0), np.float32(0.7983214), np.float32(0.7983214))
Mouse001 3 FSD vs SSD(-log beta) shift (np.int64(0), np.int64(0), np.float32(0.78347784), np.float32(0.78347784))
Mouse001 4 FSD vs SSD(-log beta) shift (np.int64(0), np.int64(0), np.float32(0.82920206), np.float32(0.82920206))
Mouse001 5 FSD vs SSD(-log beta) shift (np.int64(0), np.int64(0), np.float32(0.84683406), np.float32(0.84683406))
Mouse001 6 FSD vs SSD(-log beta) shift (np.int64(2), np.int64(0), np.float32(0.7796706), np.float32(0.7774904))
Mouse001 7 FSD vs SSD(-log beta) shift (np.int64(0), np.int64(0), np.float32(0.79747427), np.float32(0.79747427))
Mouse002 0 FSD vs SSD(-log beta) shift (np.int64(0), np.int64(0), np.float32(0.89932805), np.float32(0.89932805))
Mouse002 1 FSD vs SSD(-log beta) shift (np.int64(0), np.int64(0), np.float32(0.8315157), np.float32(0.8315157))
Mouse002 2 FSD vs SSD(-log beta) shift (np.int64(0), np.int64(0), np.float32(0.8373851), np.float32(0.8373851))
Mouse002 3 FSD vs SSD(-log beta) shift (np.int64(0), np.int64(-2), np.float32(0.83874255), np.float32(0.8362648))
Mouse002 4 FSD vs SSD(-log beta) shift (np.int64(0), np.int64(0), np.float32(0.87166053), np.float32(0.87166053))
Mouse002 5 FSD vs SSD(-log beta) shift (np.int64(0), np.int64(0), np.float32(0.8988084), np.float32(0.8988084))
Mouse002 6 FSD vs SSD(-log beta) shift (np.int64(0), np.int64(0), np.float32(0.85285336), np.float32(0.85285336))
Mouse002 7 FSD vs SSD(-log beta) shift (np.int64(0), np.int64(0), np.float32(0.87651235), np.float32(0.87651235))
Mouse003 0 FSD vs SSD(-log beta) shift (np.int64(0), np.int64(0), np.float32(0.88613874), np.float32(0.88613874))
Mouse003 1 FSD vs SSD(-log beta) shift (np.in
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/t8.py <<'EOF'
print('cross-time, FSD-based vs SSD-beta-based')
for sub,n in [('Mouse001_07_09_BL13',8),('Mouse002_07_22_BL14',8),('Mouse003_08_22_BL18',11)]:
    f0=np.log(1/d[f'{sub}_FSD_Fitting|Tau|0']); s0=-np.log(d[f'{sub}_SSD_Fitting|Beta|0'])
    for i in range(1,n):
        f=np.log(1/d[f'{sub}_FSD_Fitting|Tau|{i}']); s=-np.log(d[f'{sub}_SSD_Fitting|Beta|{i}'])
        a=sh(f,f0,60); b=sh(s,s0,60)
        print(sub[:8],i,'FSD',a[:2],'%.2f'%a[2],'SSDbeta',b[:2],'%.2f'%b[2])
EOF
sed -i 's/^for sub,n in \[.*\]:\n    for i in range(n):/&/' $TMPDIR/t8.py
source $TMPDIR/dev/bin/activate; python $TMPDIR/t8.py | sed -n '/cross-time/,$p'
```

```
cross-time, FSD-based vs SSD-beta-based
Mouse001 1 FSD (np.int64(0), np.int64(0)) 0.60 SSDbeta (np.int64(4), np.int64(-8)) 0.66
Mouse001 2 FSD (np.int64(10), np.int64(-18)) 0.45 SSDbeta (np.int64(10), np.int64(-16)) 0.53
Mouse001 3 FSD (np.int64(0), np.int64(0)) 0.30 SSDbeta (np.int64(18), np.int64(-26)) 0.31
Mouse001 4 FSD (np.int64(0), np.int64(0)) 0.36 SSDbeta (np.int64(-10), np.int64(0)) 0.33
Mouse001 5 FSD (np.int64(0), np.int64(0)) 0.34 SSDbeta (np.int64(0), np.int64(0)) 0.26
Mouse001 6 FSD (np.int64(0), np.int64(0)) 0.35 SSDbeta (np.int64(0), np.int64(0)) 0.36
Mouse001 7 FSD (np.int64(-28), np.int64(0)) 0.27 SSDbeta (np.int64(-22), np.int64(-20)) 0.22
Mouse002 1 FSD (np.int64(2), np.int64(0)) 0.72 SSDbeta (np.int64(8), np.int64(-6)) 0.80
Mouse002 2 FSD (np.int64(0), np.int64(0)) 0.68 SSDbeta (np.int64(8), np.int64(-12)) 0.77
Mouse002 3 FSD (np.int64(0), np.int64(0)) 0.16 SSDbeta (np.int64(-36), np.int64(42)) 0.13
Mouse002 4 FSD (np.int64(0), np.int64(0)) 0.30 SSDbeta (np.int64(-16), np.int64(0)) 0.25
Mouse002 5 FSD (np.int64(0), np.int64(0)) 0.24 SSDbeta (np.int64(-36), np.int64(24)) 0.19
Mouse002 6 FSD (np.int64(0), np.int64(0)) 0.26 SSDbeta (np.int64(0), np.int64(0)) 0.23
Mouse002 7 FSD (np.int64(-26), np.int64(0)) 0.28 SSDbeta (np.int64(-36), np.int64(20)) 0.28
Mouse003 1 FSD (np.int64(2), np.int64(0)) 0.60 SSDbeta (np.int64(6), np.int64(0)) 0.66
Mouse003 2 FSD (np.int64(6), np.int64(0)) 0.58 SSDbeta (np.int64(8), np.int64(0)) 0.63
Mouse003 3 FSD (np.int64(10), np.int64(0)) 0.52 SSDbeta (np.int64(12), np.int64(-4)) 0.58
Mouse003 4 FSD (np.int64(0), np.int64(0)) 0.60 SSDbeta (np.int64(6), np.int64(-10)) 0.65
Mouse003 5 FSD (np.int64(32), np.int64(0)) 0.55 SSDbeta (np.int64(32), np.int64(0)) 0.56
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
ls tools; python tools/entry.py --help 2>&1 | head -30; cat entries/fouke-2025/README.md | head -60; head -c 3000 entries/fouke-2025/omr.py
```

```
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
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
build_site.py
build_sparc_targets.py
build_targets.py
build_zenodo_targets.py
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas; grep -n "findings:" -A40 attempts/fouke-2025-01.yaml | head -60; grep -n "blocked_by\|assumed" attempts/*.yaml | head -5
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
244:findings:
245-- kind: data_missing
246-  statement: The dandiset holds only the freely swimming tracking of Figure 1 and Figure S1. The
247-    two-photon imaging and the head-fixed tail tracking behind Figures 2 to 4 are not in it, and
248-    the GitLab repository the paper names for all behavioural and imaging data holds analysis
249-    notebooks only. Nine of the paper's main findings cannot be tested.
250-- kind: metadata_insufficient
251-  statement: The stimulus codes 0 to 20 have no names or description in the files or the
252-    dandiset metadata. They can be named only from the paper's analysis notebook and the protocol
253-    file of its stimulus software.
254-- kind: code_mismatch
255-  statement: The paper's analysis notebook labels code 9 as lateral right and 11 as lateral left,
256-    while its conversion of the stimulus software's names gives the reverse (it carries a remap
257-    that swaps them). The data do not settle which is right; zebrafish barely turn to either, and
258-    Danionella turn more to the right for code 11, which fits the stimulus software's assignment
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s,indent=1)[:9000])
EOF
```

```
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
  "provenance",
  "outcomes"
 ],
 "properties": {
  "schema_version": {
   "const": 3
  },
  "id": {
[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
p=s['properties']
for k in ['inputs','findings']:
    print(k, json.dumps(p[k],indent=1)[:3500])
print([k for k in p])
EOF
```

```
inputs {
 "description": "Everything the attempt used that is not in the dataset.",
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "what",
   "source"
  ],
  "properties": {
   "what": {
    "type": "string",
    "minLength": 1
   },
   "source": {
    "description": "A DOI, or a repository URL with the commit read.",
    "type": "string",
    "minLength": 1
   }
[... 80 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/liu-2025/lsci.py",
 "content": "\"\"\"Loading and measures for the laser speckle data of dandiset 001541.\n\nLiu et al. (2025), \"Mapping of blood flow and slow speckle tissue dynamics using laser speckle\ncontrast imaging\", Biomedical Optics Express, doi:10.1364/boe.570754.\n\nThe dandiset holds, per mouse and per kind of recording (FSD, 4.4 ms frames; SSD, 100 ms\nframes), two NWB files written by matnwb: a `Contrast` file with the spatial contrast K at each\nsynthetic exposure time (`processing/contrast/K`, time point x exposure x 1440 x 1080, and\n`Texp` in ms) and a `Fitting` file with the fitted maps (`processing/fitting_results/Beta`,\n`Rho`, `Tau`, `R`, time point x 1440 x 1080). The time points are stored as `timestamps` that\nsay \"seconds\" and hold hours after the occlusion (0 is the pre-stroke baseline). Files are\nstreamed from the archive at the pinned version; nothing is written to disk.\n\nWhere the parameters come from:\n\n- The models are Eqs. 2 and 3 of the paper (Materials and methods, \"Theory and model fitting\n  for fast and slow dynamics\"), as transcribed in the claims file's header. FSD is fit over\n  T from 4.4 to 440 ms with beta fixed, SSD over T from 1 to 40 s with beta' fixed to K^2 at\n  the first fitting time point, rho in [0, 1] (same passage, paragraph 5). `fit_pixel` is used\n  only to check the deposited maps against the deposited contrast; the claims use the\n  deposited maps. Its start values (rho 0.5; tau 0.1, 0.3, 1 and 3 ms for FSD, 0.3, 1, 3 and\n  10 s for SSD, keeping the best) and its least squares on K are a standard choice, as the\n  paper gives none (claims file header, \"Fit details\").\n- rho2 = rho' (1 - rho1) (Eq. 3 and the claims file header). The SSD `Rho` map is taken to\n  be rho' and the FSD `Rho` map rho1; the files do not say so (an assumption, checked in the\n  notebook by refitting: the SSD `Beta` equals K^2 at 1 s, which is beta' of Eq. 3).\n- `register` aligns each time point to the baseline by an integer shift. The paper does not\n  say whether maps were registered; the deposited maps are not (shifts of up to about 50\n  pixels), so per-pixel comparisons need it. Shifts are estimated from the band-passed\n  log 1/tau_c1 map and the band-passed -log beta' map together (sigma 3 and 30 pixels, search\n  +/-60 pixels at half resolution): a standard choice that does not decide an outcome\n  (the notebook shows results with and without it).\n- `vessel_masks`: the paper's Figure 2(c) masks were drawn by hand and are not in the\n  dandiset. Reading (a) is the claims file's fallback (fig1b-oblique-vessel-contamination):\n  vessels are pixels with 1/tau_c1 above the 90th percentile of the baseline map, parenchyma\n  the rest. Reading (b), an assumption made here, removes the large-scale gradient first:\n  vessels are pixels whose band-passed log 1/tau_c1 (sigma 2 minus sigma 25 pixels) is above\n  its 90th percentile, parenchyma those below its median. Pixels outside the cranial window\n  (`window_mask`) are left out of both.\n- `window_mask`: pixels inside the cranial window, those whose baseline FSD fit has R of at\n  least 0.9 and whose 1/tau_c1, smoothed over 51 pixels, is above the 2nd percentile; a\n  standard choice that only drops the dark corners outside the window.\n- `core_box`: the stroke-core ROI of Figures 3 and 4 is a box on the 48-h images whose\n  position and size the paper does not give, and the OCT maps that defined the core are not in\n  the dandiset. It is placed here as an assumption, under two readings of where the core is:\n  (a) where blood flow is most reduced, the minimum of the smoothed (sigma 50 pixels) ratio of\n  1/tau_c1 to baseline averaged over the occlusion measurements of the first hour; (b) where\n  slow dynamics are most reduced, the same for 1/tau_c2. Box sides of 75, 150 (main) and 300\n  pixels are run. The centre is kept 160 pixels from the image edges.\n\"\"\"\n\nfrom __future__ import annotations\n\nfrom functools import lru_cache\n\nimport h5py\nimport numpy as np\nimport remfile\nfrom dandi.dandiapi import DandiAPIClient\nfrom scipy import ndimage, signal\nfrom scipy.optimize import least_squares\n\nDANDISET_ID = \"001541\"\nDANDISET_VERSION = \"0.260921.1805\"\n\nSUBJECTS = [\"001\", \"002\", \"003\"]\nFSD_BETA_PAPER = 0.72          # Methods, paragraph 5: beta' set to 0.72 for FSD\nFSD_RANGE_MS = (4.4, 440.0)    # Methods, paragraph 5\nSSD_RANGE_MS = (1000.0, 40000.0)\nBOX_SIDES = (75, 150, 300)\nBOX_MAIN = 150\nEDGE = 160\n\n\n@lru_cache(maxsize=1)\ndef asset_urls() -> dict:\n    \"\"\"Map each file's NWB identifier (e.g. Mouse001_07_09_BL13_FSD_Fitting) to its S3 URL.\"\"\"\n    client = DandiAPIClient()\n    ds = client.get_dandiset(DANDISET_ID, DANDISET_VERSION)\n    out = {}\n    for asset in ds.get_assets():\n        url = asset.get_content_url(follow_redirects=1, strip_query=True)\n        with h5py.File(remfile.File(url), \"r\") as f:\n            out[f[\"identifier\"][()].decode()] = (asset.path, url)\n    return out\n\n\ndef file_for(subject: str, kind: str, what: str) -> tuple[str, str]:\n    \"\"\"(path, url) of the file of a subject ('001'), kind ('FSD'/'SSD'), what ('Fitting'/'Contrast').\"\"\"\n    for ident, v in asset_urls().items():\n        if ident.startswith(f\"Mouse{subject}_\") and ident.endswith(f\"_{kind}_{what}\"):\n            return v\n    raise KeyError((subject, kind, what))\n\n\ndef open_nwb(subject: str, kind: str, what: str) -> h5py.File:\n    return h5py.File(remfile.File(file_for(subject, kind, what)[1]), \"r\")\n\n\ndef load_fits(subject: str, kind: str, names=(\"Beta\", \"Rho\", \"Tau\", \"R\")) -> dict:\n    \"\"\"All time points of the fitted maps, as float32, with the stored time stamps.\"\"\"\n    with open_nwb(subject, kind, \"Fitting\") as f:\n        g = f[\"processing/fitting_results\"]\n        out = {\"times\": g[\"Tau/timestamps\"][()], \"time_unit\": g[\"Tau/timestamps\"].attrs[\"unit\"]}\n        for n in names:\n            out[n] = g[n][\"data\"][()].astype(np.float32)\n    return out\n\n\ndef load_contrast(subject: str, kind: str, index: int) -> tuple[np.ndarray, np.ndarray]:\n    \"\"\"Exposure times (ms) and K (exposure x 1440 x 1080, float32) at one time point.\"\"\"\n    with open_nwb(subject, kind, \"Contrast\") as f:\n        T = f[\"processing/contrast/Texp/data\"][()]\n        K = f[\"processing/contrast/K/data\"][index].astype(np.float32)\n    return T, K\n\n\ndef contrast_times(subject: str, kind: str) -> np.ndarray:\n    with open_nwb(subject, kind, \"Contrast\") as f:\n        return f[\"processing/contrast/K/timestamps\"][()]\n\n\n# ---- models (Eqs. 2 and 3) ----\n\ndef k_fsd(T, beta, rho, tau):\n    \"\"\"Eq. 2: multiple scattering, unordered motion. T and tau in the same unit.\"\"\"\n    x = np.asarray(T, float) / tau\n    s = np.sqrt(x)\n    e2 = (np.exp(-2 * s) * (4 * x + 6 * s + 3) - 3 + 2 * x) / (2 * x**2)\n    e1 = (np.exp(-s) * (2 * x + 6 * s + 6) - 6 + x) / x**2\n    return np.sqrt(beta * (rho**2 * e2 + 8 * rho * (1 - rho) * e1 + (1 - rho) ** 2))\n\n\ndef k_ssd(T, beta, rho, tau):\n    \"\"\"Eq. 3: single exponential decorrelation of the slow component.\"\"\"\n    x = np.asarray(T, float) / tau\n    return np.sqrt(beta * (rho**2 * (np.exp(-2 * x) - 1 + 2 * x) / (2 * x**2)\n                           + 4 * rho * (1 - rho) * (np.exp(-x) - 1 + x) / x**2 + (1 - rho) ** 2))\n\n\ndef fit_pixel(T, K, kind: str, beta: float) -> tuple[float, float]:\n    \"\"\"Least-squares fit of rho in [0, 1] and tau (same unit as T); see the module docstring.\"\"\"\n    model = k_fsd if kind == \"FSD\" else k_ssd\n    starts = [0.1, 0.3, 1.0, 3.0] if kind == \"FSD\" else [300.0, 1000.0, 3000.0, 10000.0]\n    best = None\n    for t0 in starts:\n        res = least_squares(lambda p: model(T, beta, p[0], np.exp(p[1])) - K,\n                            [0.5, np.log(t0)], bounds=([0, -20], [1, 20]))\n        if best is None or res.cost < best.cost:\n            best = res\n    return float(best.x[0]), float(np.exp(best.x[1]))\n\n\n# ---- registration ----\n\ndef _band(m):\n    m = ndimage.gaussian_filter(m, 3) - ndimage.gaussian_filter(m, 30)\n    return ((m - m.mean()) / m.std())[::2, ::2]\n\n\ndef estimate_shift(maps, refs, search: int = 60) -> tuple[int, int, float]:\n    \"\"\"Integer (dy, dx) that best aligns `maps` to `refs` (lists of 2-D maps, summed surfaces).\"\"\"\n    total = None\n    for m, r in zip(maps, refs):\n        a, b = _band(m), _band(r)\n        c = signal.fftconvolve(a, b[::-1, ::-1], mode=\"same\") / a.size\n        total = c if total is None else total + c\n    total /= len(maps)\n    cy, cx = np.array(total.shape) // 2\n    w = search // 2\n    sub = total[cy - w:cy + w, cx - w:cx + w]\n    iy, ix = np.unravel_index(np.argmax(sub), sub.shape)\n    return 2 * (iy - w), 2 * (ix - w), float(sub.max())\n\n\ndef shift_map(m, dy: int, dx: int):\n    \"\"\"Move a map by (-dy, -dx) so that it lies on the baseline; uncovered pixels are NaN.\"\"\"\n    out = np.full_like(m, np.nan, dtype=np.float32)\n    H, W = m.shape\n    ys, yd = (slice(dy, H), slice(0, H - dy)) if dy >= 0 else (slice(0, H + dy), slice(-dy, H))\n    xs, xd = (slice(dx, W), slice(0, W - dx)) if dx >= 0 else (slice(0, W + dx), slice(-dx, W))\n    out[yd, xd] = m[ys, xs]\n    return out\n\n\ndef register(fsd: dict, ssd: dict) -> list[tuple[int, int, float]]:\n    \"\"\"Estimate each time point's shift to the baseline and apply it to every FSD and SSD map.\"\"\"\n    ref = [np.log(1 / fsd[\"Tau\"][0]), -np.log(ssd[\"Beta\"][0])]\n    shifts = []\n    for i in range(len(fsd[\"times\"])):\n        if i == 0:\n            shifts.append((0, 0, 1.0))\n            continue\n        dy, dx, pk = estimate_shift([np.log(1 / fsd[\"Tau\"][i]), -np.log(ssd[\"Beta\"][i])], ref)\n        shifts.append((dy, dx, pk))\n        for d in (fsd, ssd):\n            for n in (\"Beta\", \"Rho\", \"Tau\", \"R\"):\n                if n in d:\n                    d[n][i] = shift_map(d[n][i], dy, dx)\n    return shifts\n\n\n# ---- masks and ROIs ----\n\ndef window_mask(fsd: dict) -> np.ndarray:\n    rate = 1 / fsd[\"Tau\"][0]\n    sm = ndimage.uniform_filter(rate, 51)\n    return (fsd[\"R\"][0] >= 0.9) & (sm > np.percentile(sm, 2))\n\n\ndef vessel_masks(rate1, window, reading: str):\n    \"\"\"Vessel and parenchyma masks from a baseline 1/tau_c1 map (module docstring).\"\"\"\n    if reading == \"a\":\n        thr = np.percentile(rate1[window], 90)\n        ves = (rate1 > thr) & window\n        par = (rate1 <= thr) & window\n    else:\n        lr = np.log(rate1)\n        bp = ndimage.gaussian_filter(lr, 2) - ndimage.gaussian_filter(lr, 25)\n        ves = (bp > np.percentile(bp[window], 90)) & window\n        par = (bp < np.percentile(bp[window], 50)) & window\n    return ves, par\n\n\ndef smoothed_ratio(maps, base, idx, sigma=50):\n    \"\"\"Smoothed ratio of the mean over time points `idx` to the baseline (NaN-aware).\"\"\"\n    num = np.nanmean(np.stack([maps[i] for i in idx]), axis=0)\n    def sm(m):\n        ok = np.isfinite(m)\n        a = ndimage.gaussian_filter(np.where(ok, m, 0), sigma)\n        w = ndimage.gaussian_filter(ok.astype(float), sigma)\n        return a / np.maximum(w, 1e-6)\n    return sm(num) / sm(base)\n\n\ndef core_center(ratio, window, edge: int = EDGE) -> tuple[int, int]:\n    r = np.where(window, ratio, np.inf)\n    r[:edge] = np.inf\n    r[-edge:] = np.inf\n    r[:, :edge] = np.inf\n    r[:, -edge:] = np.inf\n    iy, ix = np.unravel_index(np.argmin(r), r.shape)\n    return int(iy), int(ix)\n\n\ndef core_box(center, side: int = BOX_MAIN, shape=(1440, 1080)) -> np.ndarray:\n    m = np.zeros(shape, bool)\n    cy, cx = center\n    h = side // 2\n    m[max(cy - h, 0):cy + h, max(cx - h, 0):cx + h] = True\n    return m\n\n\ndef roi_mean(m, box) -> float:\n    return float(np.nanmean(m[box]))\n"
}
```

```
File created successfully at: entries/liu-2025/lsci.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; cd entries/liu-2025 && cat > $TMPDIR/explore.py <<'EOF'
import sys, numpy as np, time, resource
sys.path.insert(0,'.')
import lsci
t=time.time()
for sub in lsci.SUBJECTS:
    fsd=lsci.load_fits(sub,'FSD'); ssd=lsci.load_fits(sub,'SSD')
    sh=lsci.register(fsd,ssd)
    print(sub, fsd['times'], [s[:2] for s in sh])
    win=lsci.window_mask(fsd); print(' window frac %.3f'%win.mean())
    r1=1/fsd['Tau']; r2=1/ssd['Tau']; tt=fsd['times']
    occl=[i for i,x in enumerate(tt) if 0<x<=1.0] + ([3] if sub=='003' else [])
    ca=lsci.core_center(lsci.smoothed_ratio(r1,r1[0],occl),win)
    cb=lsci.core_center(lsci.smoothed_ratio(r2,r2[0],occl),win)
    print(' centres a',ca,'b',cb)
    for lab,c in [('a',ca),('b',cb)]:
        for side in lsci.BOX_SIDES:
            box=lsci.core_box(c,side)
            f1=[lsci.roi_mean(r1[i],box)/lsci.roi_mean(r1[0],box) for i in range(len(tt))]
            f2=[lsci.roi_mean(r2[i],box)/lsci.roi_mean(r2[0],box) for i in range(len(tt))]
            print(f'  {lab} {side} FSD',np.round(f1,2),' SSD',np.round(f2,2))
    rho1=fsd['Rho'][0]; rho2=ssd['Rho'][0]*(1-rho1)
    for rd in 'ab':
        v,p=lsci.vessel_masks(r1[0],win,rd)
        print(f'  mask {rd}: n v {v.sum()} p {p.sum()} rho1 med {np.median(rho1[v]):.3f}/{np.median(rho1[p]):.3f} r1 {np.median(r1[0][v]):.2f}/{np.median(r1[0][p]):.2f} rho2 mean {rho2[v].mean():.4f}/{rho2[p].mean():.4f} r2 mean {np.mean(r2[0][v])*1000:.3f}/{np.mean(r2[0][p])*1000:.3f}  frac rho2>0.0028 {np.mean(rho2[v]>0.0028):.3f}')
    print(' tau1 mean %.3f tau2 mean %.3f s; R med fsd %.4f ssd %.4f'%(fsd['Tau'][0][win].mean(), ssd['Tau'][0][win].mean()/1000, np.median(fsd['R'][0]), np.median(ssd['R'][0])))
    print(' time',time.time()-t,'mem',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
EOF
source $TMPDIR/dev/bin/activate; python $TMPDIR/explore.py
```

```
Mon Dec 14 04:13:31 UTC 2026
entries/liu-2025/lsci.py:227: RuntimeWarning: Mean of empty slice
  num = np.nanmean(np.stack([maps[i] for i in idx]), axis=0)
001 [ 0.   0.5  1.   3.   5.   7.  24.  48. ] [(0, 0), (np.int64(0), np.int64(0)), (np.int64(10), np.int64(-18)), (np.int64(18), np.int64(-26)), (np.int64(0), np.int64(0)), (np.int64(0), np.int64(0)), (np.int64(0), np.int64(0)), (np.int64(-26), np.int64(0))]
 window frac 0.980
 centres a (644, 904) b (787, 919)
  a 75 FSD [1.   0.17 0.18 0.17 0.19 0.15 0.19 0.21]  SSD [1.   0.35 0.23 0.35 0.57 0.38 0.43 0.4 ]
  a 150 FSD [1.   0.18 0.19 0.19 0.22 0.19 0.22 0.25]  SSD [1.   0.33 0.22 0.36 0.58 0.39 0.45 0.41]
  a 300 FSD [1.   0.19 0.21 0.2  0.22 0.19 0.24 0.27]  SSD [1.   0.35 0.22 0.37 0.61 0.41 0.48 0.42]
  b 75 FSD [1.   0.2  0.23 0.22 0.25 0.22 0.29 0.31]  SSD [1.   0.34 0.18 0.39 0.64 0.44 0.5  0.44]
  b 150 FSD [1.   0.19 0.21 0.22 0.24 0.21 0.27 0.29]  SSD [1.   0.35 0.18 0.39 0.64 0.45 0.5  0.47]
  b 300 FSD [1.   0.18 0.19 0.2  0.22 0.19 0.24 0.28]  SSD [1.   0.37 0.2  0.39 0.64 0.45 0.51 0.47]
  mask a: n v 152410 p 1371685 rho1 med 0.970/0.945 r1 5.53/2.90 rho2 mean 0.0187/0.0355 r2 mean 0.614/0.482  frac rho2>0.0028 1.000
  mask b: n v 152409 p 762047 rho1 med 0.965/0.945 r1 4.77/2.78 rho2 mean 0.0215/0.0360 r2 mean 0.545/0.492  frac rho2>0.0028 1.000
 tau1 mean 0.364 tau2 mean 2.203 s; R med fsd 0.9899 ssd 0.9793
 time 34.45296359062195 mem 1.032668
002 [ 0.   0.5  1.   3.   5.   7.  24.  48. ] [(0, 0), (np.int64(4), np.int64(0)), (np.int64(8), np.int64(-10)), (np.int64(0), np.int64(0)), (np.int64(0), np.int64(0)), (np.int64(0), np.int64(0)), (np.int64(0), np.int64(0)), (np.int64(-26), np.int64(0))]
 window frac 0.980
 centres a (584, 331) b (977, 919)
  a 75 FSD [1.   0.15 0.15 0.24 0.34 0.37 0.45 0.55]  SSD [1.   0.87 0.98 1.41 1.35 1.77 1.04 1.44]
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/explore2.py <<'EOF'
import sys, numpy as np
sys.path.insert(0,'.')
import lsci
from scipy import ndimage
for sub in ['001','003','002']:
    fsd=lsci.load_fits(sub,'FSD',('Rho','Tau','R','Beta')); ssd=lsci.load_fits(sub,'SSD',('Beta','Tau'))
    lsci.register(fsd,ssd); win=lsci.window_mask(fsd); tt=fsd['times']
    r1=1/fsd['Tau']; r2=1/ssd['Tau']
    print(sub)
    for sm in [0,25]:
        for thr in [0.5,0.75]:
            areas=[]
            for i in range(len(tt)):
                a=r2[i]; b=r2[0]
                if sm: a=ndimage.uniform_filter(np.nan_to_num(a,nan=np.nanmean(a)),sm); b=ndimage.uniform_filter(b,sm)
                q=a/b; ok=win&np.isfinite(r2[i])
                areas.append(np.mean(q[ok]<thr))
            print(f'  smooth {sm} thr {thr} area frac', np.round(areas,3))
    for rd in 'ab':
        v,p=lsci.vessel_masks(r1[0],win,rd)
        fr=[np.nanmean(r1[i][v])/np.nanmean(r1[0][v]) for i in range(len(tt))]
        print('  vessels',rd,np.round(fr,2))
    for cen in ['a','b']:
        pass
    print('  field medians of pixel ratio FSD', np.round([np.nanmedian((r1[i]/r1[0])[win]) for i in range(len(tt))],2))
    print('  field medians of pixel ratio SSD', np.round([np.nanmedian((r2[i]/r2[0])[win]) for i in range(len(tt))],2))
EOF
source $TMPDIR/dev/bin/activate; python $TMPDIR/explore2.py 2>&1 | grep -v Warn
```

```
Mon Dec 14 04:16:03 UTC 2026
001
  smooth 0 thr 0.5 area frac [0.    0.376 0.759 0.267 0.007 0.225 0.085 0.137]
  smooth 0 thr 0.75 area frac [0.    0.822 0.952 0.606 0.295 0.651 0.447 0.465]
  smooth 25 thr 0.5 area frac [0.    0.354 0.761 0.265 0.    0.214 0.079 0.132]
  smooth 25 thr 0.75 area frac [0.    0.832 0.966 0.616 0.298 0.651 0.437 0.46 ]
  vessels a [1.   0.22 0.24 0.21 0.22 0.2  0.26 0.31]
  vessels b [1.   0.23 0.27 0.25 0.28 0.23 0.3  0.36]
  field medians of pixel ratio FSD [1.   0.27 0.33 0.33 0.38 0.32 0.42 0.48]
  field medians of pixel ratio SSD [1.   0.55 0.34 0.67 0.94 0.65 0.78 0.77]
003
  smooth 0 thr 0.5 area frac [0.    0.448 0.129 0.062 0.362 0.088 0.045 0.036 0.    0.    0.021]
  smooth 0 thr 0.75 area frac [0.    0.888 0.608 0.371 0.622 0.23  0.181 0.626 0.004 0.002 0.153]
  smooth 25 thr 0.5 area frac [0.    0.427 0.081 0.024 0.354 0.084 0.037 0.005 0.    0.    0.013]
  smooth 25 thr 0.75 area frac [0.    0.916 0.587 0.372 0.607 0.209 0.143 0.693 0.001 0.    0.118]
  vessels a [1.   0.27 0.25 0.19 0.53 1.08 1.52 1.44 1.93 1.82 2.11]
  vessels b [1.   0.31 0.27 0.2  0.49 0.96 1.47 1.3  1.76 1.65 1.84]
  field medians of pixel ratio FSD [1.   0.34 0.31 0.24 0.54 1.04 1.79 1.58 2.18 2.11 2.12]
  field medians of pixel ratio SSD [1.   0.52 0.7  0.84 0.64 0.93 0.93 0.71 1.43 1.55 1.08]
002
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; source $TMPDIR/dev/bin/activate; uv pip install -q nbformat nbclient ipykernel 2>&1|tail -1; sed -n 1,80p tools/entry.py | head -5; grep -n "sanity\|claim:\|finding-" tools/entry.py | head -20
```

```
Mon Dec 14 04:18:15 UTC 2026
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
21:- each notebook has a cell tagged `sanity` that prints what was loaded;
239:        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
240:            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
553:            if tag.startswith("claim:"):
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/build_nb.py",
 "content": "import json, sys\nimport nbformat as nbf\n\nCONC = json.load(open('/tmp/claude-1001/conclusions.json')) if len(sys.argv) > 1 else {}\n\nnb = nbf.v4.new_notebook()\ncells = []\n\n\ndef md(s, tags=None):\n    c = nbf.v4.new_markdown_cell(s.strip())\n    if tags:\n        c.metadata['tags'] = tags\n    cells.append(c)\n\n\ndef code(s, tags=None):\n    c = nbf.v4.new_code_cell(s.strip())\n    if tags:\n        c.metadata['tags'] = tags\n    cells.append(c)\n\n\ndef conclusion(cid):\n    md(CONC.get(cid, f\"**Result: (to be written for {cid})**\"), tags=['conclusion'])\n\n\nmd(r\"\"\"\n# Liu et al. (2025) on DANDI:001541: blood flow and slow speckle dynamics\n\nPaper: Liu et al. (2025), \"Mapping of blood flow and slow speckle tissue dynamics using laser\nspeckle contrast imaging\", Biomedical Optics Express, doi:10.1364/boe.570754. The claims file\n`claims/liu-2025.yaml` was written from the version of record (Europe PMC, PMC12684006); the\npaper has no supplement and links no code.\n\nDataset: DANDI:001541, version 0.260921.1805 (doi:10.48324/dandi.001541/0.260921.1805). The\npaper names the dandiset without a version. This is the only published version, and the draft\nhas the same 12 assets and size and was last modified when it was published, so it is pinned.\n\nThe dandiset holds, for three mice, the spatial contrast K(T) at synthetic exposure times and\nthe fitted maps (beta, rho, tau_c, R) of the FSD (4.4 ms frames) and SSD (100 ms frames)\nrecordings at each time point of the stroke experiment. It holds no oblique-illumination\nrecordings, no phantom recording, no OCT and no code.\n\n| Claim | Tested here |\n|---|---|\n| fig1b-oblique-vessel-contamination | blocked: no oblique-illumination data |\n| fig1c-tau-c1-means | blocked: no oblique-illumination data (epi values shown) |\n| fig1c-tau-c2-epi-vs-oblique | blocked: no oblique-illumination data (epi values shown) |\n| fig1d-fit-accuracy | blocked: no oblique-illumination data (epi values shown) |\n| fig1d-epi-higher-kssd | blocked: no oblique-illumination data |\n| beta-calibration | blocked: no phantom recording (stored beta shown) |\n| fig2a-fsd-highest-in-vessels | tested |\n| fig2b-rho2-lower-in-vessels | tested |\n| fig2c-rho2-means | tested |\n| fig2c-rho2-not-zero-in-vessels | tested |\n| fig3a-permanent-fsd-reduced | tested |\n| fig3c-permanent-core-expands | blocked: no OCT |\n| fig3b-permanent-ssd-fourfold-1h | tested |\n| fig3b-permanent-ssd-region-contracts | blocked: depends on fig3c (OCT); the area part is shown |\n| fig3d-permanent-ssd-half-baseline | tested |\n| fig4a-transient-fsd-reduced | tested |\n| fig4b-transient-ssd-region-contracts | tested |\n| fig4-reperfusion-fsd-recovers | tested |\n| fig4b-transient-ssd-falls-then-recovers | tested |\n| fig4d-transient-ssd-half-to-quarter | tested |\n| fig4d-transient-above-baseline-late | tested |\n\nThe claims use the deposited fitted maps. The notebook checks them against the deposited\ncontrast by refitting a grid of pixels with Eqs. 2 and 3. Loading and measures are in `lsci.py`,\nwhose docstring says where each parameter comes from.\n\"\"\")\n\ncode(r\"\"\"\nimport time, resource\nimport numpy as np\nimport matplotlib.pyplot as plt\nfrom scipy import ndimage\nimport lsci\n\nT0 = time.time()\nnp.set_printoptions(precision=4, suppress=True, linewidth=140)\nprint('dandiset', lsci.DANDISET_ID, 'version', lsci.DANDISET_VERSION)\n\"\"\")\n\nmd(\"## Data check\\n\\nThe files, their identifiers, subjects, time stamps and exposure times, as stored.\")\n\ncode(r\"\"\"\nurls = lsci.asset_urls()\nmeta = {}\nfor ident, (path, url) in sorted(urls.items(), key=lambda kv: kv[1][0]):\n    import h5py, remfile\n    with h5py.File(remfile.File(url), 'r') as f:\n        s = f['general/subject']\n        mods = {m: sorted(f['processing'][m].keys()) for m in f['processing']}\n        shapes = {f'{m}/{k}': f['processing'][m][k]['data'].shape for m in mods for k in mods[m]}\n        ts = f['processing'][list(mods)[0]][mods[list(mods)[0]][0]]['timestamps']\n        meta[ident] = dict(path=path, sex=s['sex'][()].decode(), age=s['age'][()].decode(),\n                           times=ts[()], unit=ts.attrs['unit'], shapes=shapes)\n        print(path, '|', ident, '| sex', meta[ident]['sex'], 'age', meta[ident]['age'])\n        print('   modules', mods)\n        print('   shapes', shapes)\n        print('   time stamps', ts[()], 'unit', repr(ts.attrs['unit']))\nprint('files', len(meta), '; subjects', sorted({m['path'].split('/')[0] for m in meta.values()}))\nfor kind in ['FSD', 'SSD']:\n    with lsci.open_nwb('001', kind, 'Contrast') as f:\n        print(kind, 'synthetic exposures (ms):', f['processing/contrast/Texp/data'][()],\n              'unit', f['processing/contrast/Texp/data'].attrs['unit'])\n\"\"\", tags=['sanity'])\n\nmd(r\"\"\"\nWhat the paper describes and what the files hold:\n\n- The paper used two mice, a 17-week-old male and a 21-week-old female, one with a permanent\n  and one with a 90-minute transient dMCA occlusion. The dandiset has three: sub-001 (female,\n  P31W), sub-002 (female, P32W) and sub-003 (male, P17W). Nothing in the files says which\n  stroke each had or which mouse is in which figure.\n- sub-003 has time points 0, 0.5, 1, 1.5, 1.5, 1.5, 3, 5, 7, 24 and 48 (hours), the schedule of\n  the transient model (30-min measurements during the 90-min occlusion, then measurements after\n  release); with its sex and age it is taken as the paper's transient mouse.\n- sub-001 and sub-002 have 0, 0.5, 1, 3, 5, 7, 24 and 48, the permanent schedule. The paper\n  shows one permanent mouse. sub-001 is taken as it (an assumption): its baseline mean tau_c1\n  (below) is the paper's epi value of Figure 1(c), 0.36 ms, so it is one of the paper's mice,\n  and both its files hold the 30-min measurement. sub-002 is shown as a variant throughout.\n\nNext: load the fitted maps of every mouse, register the time points, and check units, ranges\nand the fits against the contrast.\n\"\"\")\n\ncode(r\"\"\"\nD = {}\nfor sub in lsci.SUBJECTS:\n    fsd = lsci.load_fits(sub, 'FSD')\n    ssd = lsci.load_fits(sub, 'SSD', ('Beta', 'Rho', 'Tau', 'R'))\n    raw_tau = (fsd['Tau'].copy(), ssd['Tau'].copy())\n    shifts = lsci.register(fsd, ssd)\n    D[sub] = dict(fsd=fsd, ssd=ssd, shifts=shifts, raw_tau=raw_tau, win=lsci.window_mask(fsd))\n    print(f'sub-{sub}: FSD times {fsd[\"times\"]}, SSD times {ssd[\"times\"]}, unit {fsd[\"time_unit\"]!r}')\n    for kind, d in [('FSD', fsd), ('SSD', ssd)]:\n        for n in ['Beta', 'Rho', 'Tau', 'R']:\n            v = d[n]\n            print(f'   {kind} {n}: shape {v.shape}, range {np.nanmin(v):.4g} to {np.nanmax(v):.4g}, '\n                  f'baseline median {np.nanmedian(v[0]):.4g}, NaN after registration {np.isnan(v).mean():.4f}')\n    print('   window mask keeps', round(D[sub]['win'].mean(), 3), 'of pixels')\nprint('loaded in %.0f s, peak memory %.2f GB' % (time.time() - T0, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6))\n\"\"\", tags=['sanity'])\n\nmd(r\"\"\"\nUnits. `Tau` is stored in \"a.u.\"; its values are milliseconds. The FSD baseline medians are 0.27\nto 0.45 (the paper's tau_c1 is \"on the order of a few milliseconds\" and its mean is 0.36 ms), and\nthe SSD medians are about 2000 to 2900, the paper's 1.8 s; `Texp` is in ms. `R` is between 0.9\nand 1. FSD `Beta` is one constant in every map.\n\"\"\")\n\ncode(r\"\"\"\n# Time stamps: stored with unit 'seconds', values are hours after occlusion (0 = baseline).\nfor sub in lsci.SUBJECTS:\n    f = D[sub]['fsd']\n    print(f'sub-{sub}: unit {f[\"time_unit\"]!r}, values {f[\"times\"]}')\n\"\"\", tags=['finding-timestamps-hours'])\n\ncode(r\"\"\"\n# FSD beta in the files against the paper's 0.72 (Methods, paragraph 5).\nfor sub in lsci.SUBJECTS:\n    b = D[sub]['fsd']['Beta']\n    print(f'sub-{sub}: FSD Beta unique values {np.unique(b[np.isfinite(b)])}; paper: {lsci.FSD_BETA_PAPER}')\n\"\"\", tags=['finding-fsd-beta'])\n\nmd(r\"\"\"\nThe order of the three 1.5-h time points of sub-003 is not labelled. Their field-median FSD rate\n(1/tau_c1, as a fraction of baseline) tells them apart: the first is still occluded (the paper's\n\"90 minute (pre-reperfusion)\" measurement) and the next two are after release.\n\"\"\")\n\ncode(r\"\"\"\nf = D['003']['fsd']; r1 = 1 / f['Tau']; win = D['003']['win']\nfor i, t in enumerate(f['times']):\n    print(f'index {i}, stored time {t}: field median 1/tau_c1 / baseline = {np.nanmedian((r1[i] / r1[0])[win]):.2f}')\n\"\"\", tags=['finding-transient-unlabelled'])\n\nmd(r\"\"\"\nsub-002's contrast files hold 7 time points (no 0.5 h) while its fitting files hold 8. Refitting a\ngrid of pixels from each contrast time point and correlating with each stored FSD tau map shows\nwhich fitted map each contrast stack belongs to.\n\"\"\")\n\ncode(r\"\"\"\ngrid_y, grid_x = np.meshgrid(np.arange(200, 1300, 220), np.arange(150, 1000, 170), indexing='ij')\ngy, gx = grid_y.ravel(), grid_x.ravel()\nprint('grid pixels', gy.size)\nct = lsci.contrast_times('002', 'FSD')\nprint('sub-002 contrast times', ct, '; fitting times', D['002']['fsd']['times'])\ntau_stored = lsci.load_fits('002', 'FSD', ('Tau',))['Tau']   # unregistered, as deposited\nC = np.zeros((len(ct), len(tau_stored)))\nfor j in range(len(ct)):\n    T, K = lsci.load_contrast('002', 'FSD', j)\n    mine = np.array([lsci.fit_pixel(T, K[:, y, x], 'FSD', lsci.FSD_BETA_PAPER * 0 + 0.6992)[1] for y, x in zip(gy, gx)])\n    C[j] = [np.corrcoef(np.log(mine), np.log(tau_stored[i][gy, gx]))[0, 1] for i in range(len(tau_stored))]\n    del K\nprint('correlation of log tau, rows = contrast time points, columns = fitted time points')\nprint(np.round(C, 2))\nprint('best fitted map for each contrast time point:', C.argmax(1))\n\"\"\", tags=['finding-sub002-contrast'])\n\nmd(r\"\"\"\nRefit check at baseline: for a grid of 30 pixels per mouse, Eq. 2 (FSD, T 4.4 to 440 ms, beta\nfixed at the stored value) and Eq. 3 (SSD, T 1 to 40 s, beta' = K^2 at 1 s) are fit to the\ndeposited K(T) and compared with the deposited maps. This checks that the maps follow from the\ncontrast as the Methods describe, that SSD beta' is per pixel (the claims file's open reading (a)),\nand what `R` holds.\n\"\"\")\n\ncode(r\"\"\"\nfor sub in lsci.SUBJECTS:\n    for kind in ['FSD', 'SSD']:\n        T, K = lsci.load_contrast(sub, kind, 0)\n        sel = (T >= lsci.SSD_RANGE_MS[0]) if kind == 'SSD' else (T <= lsci.FSD_RANGE_MS[1])\n        Ts, Ks = T[sel], K[sel]\n        with lsci.open_nwb(sub, kind, 'Fitting') as f:\n            g = f['processing/fitting_results']\n            st = {n: g[n]['data'][0] for n in ['Beta', 'Rho', 'Tau', 'R']}\n        model = lsci.k_fsd if kind == 'FSD' else lsci.k_ssd\n        rows = []\n        for y, x in zip(gy, gx):\n            k = Ks[:, y, x].astype(float)\n            rho, tau = lsci.fit_pixel(Ts, k, kind, float(st['Beta'][y, x]))\n            kf = model(Ts, st['Beta'][y, x], st['Rho'][y, x], st['Tau'][y, x])\n            ss = 1 - np.sum((k - kf) ** 2) / np.sum((k - k.mean()) ** 2)\n            rows.append((st['Beta'][y, x], k[0] ** 2, rho, st['Rho'][y, x], tau, st['Tau'][y, x],\n                         np.corrcoef(k, kf)[0, 1], ss, st['R'][y, x]))\n        o = np.array(rows)\n        print(f'sub-{sub} {kind}: {sel.sum()} exposures from {Ts[0]} to {Ts[-1]} ms')\n        print(f'   stored Beta / K(first T)^2: median {np.median(o[:, 0] / o[:, 1]):.4f}')\n        print(f'   rho refit - stored: median |diff| {np.median(np.abs(o[:, 2] - o[:, 3])):.4f}; '\n              f'tau refit / stored: median {np.median(o[:, 4] / o[:, 5]):.3f}, range {o[:, 4].__truediv__(o[:, 5]).min():.3f} to {o[:, 4].__truediv__(o[:, 5]).max():.3f}')\n        print(f'   stored R median {np.median(o[:, 8]):.4f}; correlation(measured, stored fit) median {np.median(o[:, 6]):.4f}; '\n              f'1 - SSres/SStot median {np.median(o[:, 7]):.4f}')\n        del K\n\"\"\", tags=['refit-check'])\n\nmd(r\"\"\"\nRegistration. The maps of different time points are not aligned to each other in the files.\nThe shift of each time point to the baseline, estimated from the vessel pattern of the\n1/tau_c1 and beta' maps, and the peak correlation (1 at baseline):\n\"\"\")\n\ncode(r\"\"\"\nfor sub in lsci.SUBJECTS:\n    print(f'sub-{sub}:', [(float(t), int(dy), int(dx), round(pk, 2)) for t, (dy, dx, pk) in zip(D[sub]['fsd']['times'], D[sub]['shifts'])])\n\"\"\", tags=['finding-not-registered'])\n\nmd(r\"\"\"\nMissing data. The paper's Figure 1 compares oblique and epi illumination; beta is calibrated on\na static phantom; Figures 3(c) and 4(c) are OCT attenuation maps; the Data availability\nstatement says code is deposited. The processing modules of all 12 files:\n\"\"\")\n\ncode(r\"\"\"\nfrom collections import Counter\nprint(Counter(tuple(sorted(m['shapes'])) for m in meta.values()))\nprint('identifiers:', sorted(meta))\n\"\"\", tags=['finding-missing-data'])\n\nmd(r\"\"\"\nTime base. The files hold one map per time point, so there are no events to align. The time\nlabels agree with the stroke: in every mouse the FSD rate falls at the first time point after 0\nand, in sub-003, recovers after the 1.5-h pre-reperfusion point.\n\"\"\")\n\ncode(r\"\"\"\nfor sub in lsci.SUBJECTS:\n    f = D[sub]['fsd']; s = D[sub]['ssd']; w = D[sub]['win']\n    r1 = 1 / f['Tau']; r2 = 1 / s['Tau']\n    print(f'sub-{sub} field median ratio to baseline, 1/tau_c1:', np.round([np.nanmedian((r1[i] / r1[0])[w]) for i in range(len(r1))], 2))\n    print(f'sub-{sub} field median ratio to baseline, 1/tau_c2:', np.round([np.nanmedian((r2[i] / r2[0])[w]) for i in range(len(r2))], 2))\n\"\"\", tags=['sanity'])\n\ncode(r\"\"\"\nfig, ax = plt.subplots(3, 4, figsize=(14, 11))\nfor r, sub in enumerate(lsci.SUBJECTS):\n    f = D[sub]['fsd']; s = D[sub]['ssd']\n    rho2 = s['Rho'][0] * (1 - f['Rho'][0])\n    for c, (m, name) in enumerate([(1 / f['Tau'][0], '1/tau_c1 (1/ms)'), (f['Rho'][0], 'rho1'),\n                                   (1000 / s['Tau'][0], '1/tau_c2 (1/s)'), (rho2, 'rho2')]):\n        lo, hi = np.nanpercentile(m, [1, 99])\n        ax[r, c].imshow(m, cmap='gray', vmin=lo, vmax=hi); ax[r, c].set_title(f'sub-{sub} baseline {name}\\nshown {lo:.3g} to {hi:.3g}')\n        ax[r, c].axis('off')\nplt.tight_layout(); plt.show()\n\"\"\")\n\n# ---------------- Figure 1 and beta ----------------\nmd(r\"\"\"\n## Figure 1 and beta calibration (blocked)\n\n> fig1b-oblique-vessel-contamination, fig1c-tau-c1-means, fig1c-tau-c2-epi-vs-oblique,\n> fig1d-fit-accuracy, fig1d-epi-higher-kssd, beta-calibration\n\nEvery Figure 1 claim compares oblique with epi illumination, and the dandiset holds no oblique\nrecording; beta-calibration needs the phantom recording, which is not in it. These claims are\nblocked (`data_missing`). The epi values the dandiset can give are printed for the record; they do\nnot decide an outcome. The paper does not say which mouse or session Figure 1 shows, so each\nbaseline is shown.\n\"\"\")\n\ncode(r\"\"\"\nfor sub in lsci.SUBJECTS:\n    f = D[sub]['fsd']; s = D[sub]['ssd']; w = D[sub]['win']\n    t1 = f['Tau'][0]; t2 = s['Tau'][0] / 1000\n    print(f'sub-{sub} baseline: mean tau_c1 {t1.mean():.3f} ms (window {np.nanmean(t1[w]):.3f}); '\n          f'mean tau_c2 {t2.mean():.2f} s (window {np.nanmean(t2[w]):.2f}); fraction tau_c2 < 0.1 s {np.mean(t2 < 0.1):.4f}')\n    print(f'   median stored R: FSD {np.median(f[\"R\"][0]):.4f}, SSD {np.median(s[\"R\"][0]):.4f}; '\n          f'fraction of pixels with R > 0.95: FSD {np.mean(f[\"R\"][0] > 0.95):.3f}, SSD {np.mean(s[\"R\"][0] > 0.95):.3f}')\nprint('FSD beta in the files:', np.unique(D['001']['fsd']['Beta'][0]), '(paper 0.72 +/- 0.072)')\n\"\"\", tags=['claim:fig1c-tau-c1-means', 'claim:fig1c-tau-c2-epi-vs-oblique', 'claim:fig1d-fit-accuracy', 'claim:beta-calibration'])\n\nconclusion('fig1')\n\n# ---------------- Figure 2 ----------------\nmd(r\"\"\"\n## Figure 2: vessels and parenchyma\n\nThe paper's masks were drawn by hand and are not in the dandiset. Two masks are run on each\nmouse's baseline (`lsci.vessel_masks`): (a) the claims file's fallback, vessels above the 90th\npercentile of 1/tau_c1 and parenchyma the rest; (b) vessels above the 90th percentile of the\nband-passed log 1/tau_c1 and parenchyma below its median, which leaves out the pixels between,\nas a hand selection of \"pixels in each compartment\" (Results, Fast and slow dynamics in\nparenchyma and pial vessels) would. The paper does not say which mouse Figure 2 shows; all three\nbaselines are run. rho2 = rho' (1 - rho1), with rho' the SSD `Rho` map and rho1 the FSD `Rho`\nmap.\n\"\"\")\n\ncode(r\"\"\"\nF2 = {}\nfor sub in lsci.SUBJECTS:\n    f = D[sub]['fsd']; s = D[sub]['ssd']; w = D[sub]['win']\n    r1 = 1 / f['Tau'][0]; rho1 = f['Rho'][0]; r2 = 1000 / s['Tau'][0]; rho2 = s['Rho'][0] * (1 - rho1)\n    for rd in 'ab':\n        v, p = lsci.vessel_masks(r1, w, rd)\n        F2[(sub, rd)] = dict(nv=int(v.sum()), np_=int(p.sum()),\n            rho1=(np.median(rho1[v]), np.median(rho1[p])), r1=(np.median(r1[v]), np.median(r1[p])),\n            rho2=(rho2[v].mean(), rho2[p].mean()), rho2_med=(np.median(rho2[v]), np.median(rho2[p])),\n            r2=(r2[v].mean(), r2[p].mean()), r2_med=(np.median(r2[v]), np.median(r2[p])),\n            nz=np.mean(rho2[v] > 0.0028), rho2_v=rho2[v], rho2_p=rho2[p])\n        print(f'sub-{sub} mask {rd}: {v.sum()} vessel and {p.sum()} parenchyma pixels')\n\"\"\")\n\nmd(\"> fig2a-fsd-highest-in-vessels: rho1 and 1/tau_c1 are highest in the pial vessels, where blood flow is fastest and blood volume largest.\")\n\ncode(r\"\"\"\nfor (sub, rd), r in F2.items():\n    ok = r['rho1'][0] > r['rho1'][1] and r['r1'][0] > r['r1'][1]\n    print(f'sub-{sub} mask {rd}: median rho1 vessel {r[\"rho1\"][0]:.4f} vs parenchyma {r[\"rho1\"][1]:.4f}; '\n          f'median 1/tau_c1 {r[\"r1\"][0]:.2f} vs {r[\"r1\"][1]:.2f} 1/ms; both higher in vessels: {ok}')\n\"\"\", tags=['claim:fig2a-fsd-highest-in-vessels'])\n\nconclusion('fig2a-fsd-highest-in-vessels')\n\nmd(\"> fig2b-rho2-lower-in-vessels: rho2 is lower in pial vessels than in the parenchyma, while 1/tau_c2 is similar in the two compartments (criterion: mean 1/tau_c2 within 10% of the parenchyma value).\")\n\ncode(r\"\"\"\nfor (sub, rd), r in F2.items():\n    d = (r['r2'][0] - r['r2'][1]) / r['r2'][1]\n    dm = (r['r2_med'][0] - r['r2_med'][1]) / r['r2_med'][1]\n    print(f'sub-{sub} mask {rd}: mean rho2 vessel {r[\"rho2\"][0]:.4f} < parenchyma {r[\"rho2\"][1]:.4f}: {r[\"rho2\"][0] < r[\"rho2\"][1]}; '\n          f'mean 1/tau_c2 {r[\"r2\"][0]:.3f} vs {r[\"r2\"][1]:.3f} 1/s, difference {100 * d:+.1f}% (within 10%: {abs(d) < 0.1}); '\n          f'medians {100 * dm:+.1f}%')\n\"\"\", tags=['claim:fig2b-rho2-lower-in-vessels'])\n\nconclusion('fig2b-rho2-lower-in-vessels')\n\nmd(\"> fig2c-rho2-means: the vessel region has a lower average rho2 (0.028) than the parenchyma (0.038). Tolerances 0.0028 and 0.0038.\")\n\ncode(r\"\"\"\nfor (sub, rd), r in F2.items():\n    inv = abs(r['rho2'][0] - 0.028) <= 0.0028; inp = abs(r['rho2'][1] - 0.038) <= 0.0038\n    print(f'sub-{sub} mask {rd}: mean rho2 vessel {r[\"rho2\"][0]:.4f} (0.028 +/- 0.0028: {inv}), '\n          f'parenchyma {r[\"rho2\"][1]:.4f} (0.038 +/- 0.0038: {inp}); both: {inv and inp}')\nfig, ax = plt.subplots(1, 3, figsize=(13, 3))\nfor k, sub in enumerate(lsci.SUBJECTS):\n    r = F2[(sub, 'b')]\n    for vals, lab in [(r['rho2_v'], 'vessel'), (r['rho2_p'], 'parenchyma')]:\n        ax[k].hist(vals, bins=np.linspace(0, 0.12, 61), density=True, histtype='step', label=lab)\n    out = np.mean(np.concatenate([r['rho2_v'], r['rho2_p']]) > 0.12)\n    ax[k].set_title(f'sub-{sub}, mask b ({100 * out:.2f}% above 0.12)'); ax[k].set_xlabel('rho2'); ax[k].legend()\nplt.tight_layout(); plt.show()\n\"\"\", tags=['claim:fig2c-rho2-means'])\n\nconclusion('fig2c-rho2-means')\n\nmd(\"> fig2c-rho2-not-zero-in-vessels: for most vessel pixels rho2 does not approach zero (criterion: more than half above 0.0028).\")\n\ncode(r\"\"\"\nfor (sub, rd), r in F2.items():\n    print(f'sub-{sub} mask {rd}: fraction of vessel pixels with rho2 > 0.0028: {r[\"nz\"]:.4f}; '\n          f'vessel rho2 1st percentile {np.percentile(r[\"rho2_v\"], 1):.4f}, minimum {r[\"rho2_v\"].min():.4f}')\n\"\"\", tags=['claim:fig2c-rho2-not-zero-in-vessels'])\n\nconclusion('fig2c-rho2-not-zero-in-vessels')\n\n# ---------------- ROI ----------------\nmd(r\"\"\"\n## Stroke-core ROI (Figures 3 and 4)\n\nThe paper averages over \"a region in the stroke core\", a box on the 48-h images whose position\nand size it does not give; its core is the OCT outline, which is not in the dandiset. Two\nreadings of where the core is are run (`lsci.core_center`): (a) the minimum of the smoothed\n1/tau_c1 ratio to baseline over the occlusion measurements of the first hour (and 90 min for\nsub-003), where blood flow fell most; (b) the same for 1/tau_c2. Reading (b) is adopted as the\nmain one: the paper places the region of reduced SSD \"in and around the stroke core\" and says it\n\"closely match[es] the stroke core\" (Results, transient stroke), while it calls the FSD decrease\n\"widespread\". Box sides of 75, 150 (main) and 300 pixels are run. Ratios are the ROI mean of the\nrate at each time point over the ROI mean at baseline.\n\"\"\")\n\ncode(r\"\"\"\nROI = {}\nfor sub in lsci.SUBJECTS:\n    f = D[sub]['fsd']; s = D[sub]['ssd']; w = D[sub]['win']; tt = f['times']\n    r1 = 1 / f['Tau']; r2 = 1 / s['Tau']\n    occl = [1, 2] + ([3] if sub == '003' else [])\n    cen = {'a': lsci.core_center(lsci.smoothed_ratio(r1, r1[0], occl), w),\n           'b': lsci.core_center(lsci.smoothed_ratio(r2, r2[0], occl), w)}\n    print(f'sub-{sub}: occlusion time points used {tt[occl]}, centre (a) {cen[\"a\"]}, centre (b) {cen[\"b\"]} (row, column; centres are kept 160 px from the edges)')\n    for rd in 'ab':\n        for side in lsci.BOX_SIDES:\n            box = lsci.core_box(cen[rd], side)\n            f1 = np.array([lsci.roi_mean(r1[i], box) / lsci.roi_mean(r1[0], box) for i in range(len(tt))])\n            f2 = np.array([lsci.roi_mean(r2[i], box) / lsci.roi_mean(r2[0], box) for i in range(len(tt))])\n            ROI[(sub, rd, side)] = (f1, f2)\n            print(f'   ({rd}) side {side}: 1/tau_c1 {np.round(f1, 2)}')\n            print(f'   ({rd}) side {side}: 1/tau_c2 {np.round(f2, 2)}')\n    D[sub]['cen'] = cen\nprint('time points (h):', {sub: D[sub]['fsd']['times'] for sub in lsci.SUBJECTS})\n\"\"\", tags=['roi'])\n\ncode(r\"\"\"\nfig, ax = plt.subplots(2, 3, figsize=(14, 7))\nfor k, sub in enumerate(lsci.SUBJECTS):\n    tt = D[sub]['fsd']['times']; x = np.arange(len(tt))\n    for j, name in enumerate(['1/tau_c1', '1/tau_c2']):\n        for rd, ls in [('a', '--'), ('b', '-')]:\n            ax[j, k].plot(x, ROI[(sub, rd, 150)][j], ls, marker='o', label=f'centre ({rd})')\n        ax[j, k].axhline(1, color='k', lw=0.5); ax[j, k].set_xticks(x); ax[j, k].set_xticklabels(tt)\n        ax[j, k].set_title(f'sub-{sub} {name} / baseline (150 px box)'); ax[j, k].legend()\nplt.tight_layout(); plt.show()\nprint('ranges shown:', {sub: [round(float(np.min(ROI[(sub, rd, 150)][j])), 2) for rd in 'ab' for j in (0, 1)] for sub in lsci.SUBJECTS})\n\"\"\")\n\nmd(r\"\"\"\nRegions of reduced SSD: per registered pixel, 1/tau_c2 at a time point over the same pixel's\nbaseline, below one half (reading a) or three quarters (reading b), as a fraction of the pixels\ninside the window. Shown also on maps smoothed over 25 pixels, and without registration.\n\"\"\")\n\ncode(r\"\"\"\nAREA = {}\nfor sub in lsci.SUBJECTS:\n    f = D[sub]['fsd']; s = D[sub]['ssd']; w = D[sub]['win']; tt = f['times']\n    r2 = 1 / s['Tau']; r2raw = 1 / D[sub]['raw_tau'][1]\n    for var, arr in [('registered', r2), ('smoothed', None), ('unregistered', r2raw)]:\n        for thr in (0.5, 0.75):\n            a = []\n            for i in range(len(tt)):\n                if var == 'smoothed':\n                    m = r2[i]; m = ndimage.uniform_filter(np.where(np.isfinite(m), m, np.nanmean(m)), 25)\n                    q = m / ndimage.uniform_filter(r2[0], 25)\n                else:\n                    q = arr[i] / arr[0]\n                ok = w & np.isfinite(q)\n                a.append(np.mean(q[ok] < thr))\n            AREA[(sub, var, thr)] = np.array(a)\n            print(f'sub-{sub} {var:12s} below {thr}: {np.round(a, 3)}')\n\"\"\", tags=['areas'])\n\n# ---------------- Figure 3 ----------------\nmd(r\"\"\"\n## Figure 3: permanent occlusion (sub-001; sub-002 as a variant)\n\n> fig3a-permanent-fsd-reduced: after permanent occlusion 1/tau_c1 is reduced by more than 80% in\n> ischemic regions, and the reduction persists over the 48 hours. Readings: (a) fraction below 0.2\n> at every post-occlusion time point; (b) below 0.2 at the first and below 1 at every time point.\n\"\"\")\n\ncode(r\"\"\"\ndef fig3a(f1):\n    post = f1[1:]\n    return bool(np.all(post < 0.2)), bool(post[0] < 0.2 and np.all(post < 1)), bool(np.all(post < 1))\nfor sub in ['001', '002']:\n    for rd in 'ab':\n        for side in lsci.BOX_SIDES:\n            f1 = ROI[(sub, rd, side)][0]\n            ra, rb, persist = fig3a(f1)\n            print(f'sub-{sub} centre ({rd}) side {side}: post-occlusion 1/tau_c1 fractions {np.round(f1[1:], 3)}; '\n                  f'reading (a) {ra}, reading (b) {rb}, below baseline throughout {persist}')\n\"\"\", tags=['claim:fig3a-permanent-fsd-reduced'])\n\nconclusion('fig3a-permanent-fsd-reduced')\n\nmd(r\"\"\"\n> fig3c-permanent-core-expands: blocked, the OCT attenuation maps are not in the dandiset.\n\n> fig3b-permanent-ssd-fourfold-1h: within 1 h of permanent occlusion 1/tau_c2 falls more than\n> four-fold over an area in and around the stroke core (criterion: core ROI ratio below 0.25 at\n> the 30- or 60-min measurement).\n\"\"\")\n\ncode(r\"\"\"\nfor sub in ['001', '002']:\n    for rd in 'ab':\n        for side in lsci.BOX_SIDES:\n            f2 = ROI[(sub, rd, side)][1]\n            print(f'sub-{sub} centre ({rd}) side {side}: 1/tau_c2 fraction at 0.5 h {f2[1]:.3f}, at 1 h {f2[2]:.3f}; '\n                  f'below 0.25 at one of them: {bool(min(f2[1], f2[2]) < 0.25)}')\n    print(f'sub-{sub} area below 0.25 of baseline at 1 h (registered pixels): '\n          f'{np.mean(((1 / D[sub][\"ssd\"][\"Tau\"][2]) / (1 / D[sub][\"ssd\"][\"Tau\"][0]))[D[sub][\"win\"]] < 0.25):.3f}')\n\"\"\", tags=['claim:fig3b-permanent-ssd-fourfold-1h'])\n\nconclusion('fig3b-permanent-ssd-fourfold-1h')\n\nmd(r\"\"\"\n> fig3b-permanent-ssd-region-contracts: blocked, as it depends on fig3c-permanent-core-expands\n> (the OCT outline). The area part of its criterion (smaller at every time point from 3 h than at\n> 1 h) is shown here for the record; it decides nothing.\n\"\"\")\n\ncode(r\"\"\"\nfor sub in ['001', '002']:\n    tt = D[sub]['fsd']['times']\n    for thr in (0.5, 0.75):\n        a = AREA[(sub, 'registered', thr)]\n        print(f'sub-{sub} below {thr}: area at 1 h {a[2]:.3f}; from 3 h {np.round(a[3:], 3)}; all smaller: {bool(np.all(a[3:] < a[2]))}')\n\"\"\", tags=['claim:fig3b-permanent-ssd-region-contracts'])\n\nmd(r\"\"\"\n> fig3d-permanent-ssd-half-baseline: in the permanent core, while blood flow stays reduced,\n> 1/tau_c2 gradually increases and returns to about half of baseline beyond 3 h (0.5 +/- 0.05).\n> Readings: (a) mean over 3, 5, 7, 24 and 48 h; (b) each time point, a majority within tolerance.\n> Both also need the values above the 1-h value and 1/tau_c1 below baseline at all of them.\n\"\"\")\n\ncode(r\"\"\"\nfor sub in ['001', '002']:\n    for rd in 'ab':\n        for side in lsci.BOX_SIDES:\n            f1, f2 = ROI[(sub, rd, side)]\n            late = f2[3:]; m = late.mean()\n            above1h = bool(np.all(late > f2[2])); fsd_low = bool(np.all(f1[3:] < 1))\n            within = np.abs(late - 0.5) <= 0.05\n            ra = bool(abs(m - 0.5) <= 0.05 and above1h and fsd_low)\n            rb = bool(within.sum() > len(late) / 2 and above1h and fsd_low)\n            print(f'sub-{sub} centre ({rd}) side {side}: 1/tau_c2 from 3 h {np.round(late, 3)}, mean {m:.3f}; '\n                  f'1-h value {f2[2]:.3f}; above it {above1h}; 1/tau_c1 below baseline {fsd_low}; '\n                  f'within tolerance {within.sum()} of {len(late)}; reading (a) {ra}, (b) {rb}')\n\"\"\", tags=['claim:fig3d-permanent-ssd-half-baseline'])\n\nconclusion('fig3d-permanent-ssd-half-baseline')\n\n# ---------------- Figure 4 ----------------\nmd(r\"\"\"\n## Figure 4: transient occlusion (sub-003)\n\nTime points of sub-003, by index: 0 baseline, 1 = 0.5 h, 2 = 1 h, 3 = 1.5 h before release (the\n\"90 minute\" measurement), 4 and 5 = the two 1.5-h measurements after release, 6 = 3 h, 7 = 5 h,\n8 = 7 h, 9 = 24 h, 10 = 48 h. Following the claims file, \"1.5 h (post-reperfusion)\" is the first\nmeasurement after release, index 4; index 5 is shown as a variant.\n\n> fig4a-transient-fsd-reduced: during the 90-minute occlusion, 1/tau_c1 shows widespread\n> decreases of over 80% (criterion: core ROI below 0.2 at 30, 60 and 90 minutes).\n\"\"\")\n\ncode(r\"\"\"\nfor rd in 'ab':\n    for side in lsci.BOX_SIDES:\n        f1 = ROI[('003', rd, side)][0]\n        print(f'centre ({rd}) side {side}: 1/tau_c1 fraction at 0.5, 1, 1.5 h (pre) {np.round(f1[1:4], 3)}; all below 0.2: {bool(np.all(f1[1:4] < 0.2))}')\nr1 = 1 / D['003']['fsd']['Tau']; w = D['003']['win']\nfor i in (1, 2, 3):\n    q = (r1[i] / r1[0])[w & np.isfinite(r1[i])]\n    print(f'index {i}: field median fraction {np.median(q):.3f}; share of pixels below 0.2: {np.mean(q < 0.2):.3f}')\n\"\"\", tags=['claim:fig4a-transient-fsd-reduced'])\n\nconclusion('fig4a-transient-fsd-reduced')\n\nmd(r\"\"\"\n> fig4b-transient-ssd-region-contracts: 1/tau_c2 is reduced in and around the core up to 60\n> minutes, and by about 90 minutes the region of reduced SSD has contracted (criterion: region\n> present at 30 and 60 minutes, smaller at 90 than at 60 minutes; readings one half and three\n> quarters). The match with the OCT core cannot be reported: no OCT is in the dandiset.\n\"\"\")\n\ncode(r\"\"\"\nfor var in ['registered', 'smoothed', 'unregistered']:\n    for thr in (0.5, 0.75):\n        a = AREA[('003', var, thr)]\n        ok = bool(a[1] > 0 and a[2] > 0 and a[3] < a[2])\n        print(f'{var:12s} below {thr}: area at 0.5 h {a[1]:.3f}, 1 h {a[2]:.3f}, 1.5 h pre-release {a[3]:.3f}; criterion holds: {ok}')\n\"\"\", tags=['claim:fig4b-transient-ssd-region-contracts'])\n\nconclusion('fig4b-transient-ssd-region-contracts')\n\nmd(r\"\"\"\n> fig4-reperfusion-fsd-recovers: 1/tau_c1 in the pial vessels recovers to baseline between the\n> 90-minute (pre-reperfusion) and 1.5-h (post-reperfusion) measurements (criterion: vessel mean\n> more than 10% below baseline at 90 minutes and within 10% of it, or above, at 1.5 h). Vessels\n> are masked on the baseline map as in fig2a; the ischemic territory is taken as the whole window,\n> since the decrease is widespread (above), with the core boxes as variants.\n\"\"\")\n\ncode(r\"\"\"\nr1 = 1 / D['003']['fsd']['Tau']; w = D['003']['win']\nfor rd in 'ab':\n    v, _ = lsci.vessel_masks(r1[0], w, rd)\n    regions = {'window': v}\n    for c in 'ab':\n        regions[f'box ({c}) 300'] = v & lsci.core_box(D['003']['cen'][c], 300)\n    for name, m in regions.items():\n        fr = np.array([np.nanmean(r1[i][m]) / np.nanmean(r1[0][m]) for i in range(len(r1))])\n        ok4 = bool(fr[3] < 0.9 and fr[4] >= 0.9); ok5 = bool(fr[3] < 0.9 and fr[5] >= 0.9)\n        print(f'vessel mask {rd}, {name} ({m.sum()} px): fraction at 90 min {fr[3]:.3f}, first after release {fr[4]:.3f}, '\n              f'second after release {fr[5]:.3f}, 3 h {fr[6]:.3f}; criterion with the first {ok4}, with the second {ok5}')\n\"\"\", tags=['claim:fig4-reperfusion-fsd-recovers'])\n\nconclusion('fig4-reperfusion-fsd-recovers')\n\nmd(r\"\"\"\n> fig4b-transient-ssd-falls-then-recovers: SSD 1/tau_c2 decreases further after reperfusion,\n> while the affected region shrinks and returns to baseline within 5 h (criterion: core ROI lower\n> at 1.5 h than at 90 minutes; region area decreasing from 1.5 h to 3 h to 5 h, with less than 10%\n> of its 1.5-h area left at 5 h; readings one half and three quarters).\n\"\"\")\n\ncode(r\"\"\"\nfor rd in 'ab':\n    for side in lsci.BOX_SIDES:\n        f2 = ROI[('003', rd, side)][1]\n        print(f'core centre ({rd}) side {side}: 1/tau_c2 fraction at 90 min {f2[3]:.3f}, first after release {f2[4]:.3f} '\n              f'(lower: {bool(f2[4] < f2[3])}), second after release {f2[5]:.3f}')\nfor var in ['registered', 'smoothed', 'unregistered']:\n    for thr in (0.5, 0.75):\n        a = AREA[('003', var, thr)]\n        dec = bool(a[4] > a[6] > a[7]); left = a[7] / a[4]\n        print(f'{var:12s} below {thr}: area 1.5 h {a[4]:.3f}, 3 h {a[6]:.3f}, 5 h {a[7]:.3f}; decreasing {dec}; '\n              f'5-h area / 1.5-h area {left:.3f} (< 0.1: {bool(left < 0.1)}); with the second 1.5-h point {a[5]:.3f}')\n\"\"\", tags=['claim:fig4b-transient-ssd-falls-then-recovers'])\n\nconclusion('fig4b-transient-ssd-falls-then-recovers')\n\nmd(r\"\"\"\n> fig4d-transient-ssd-half-to-quarter: in the transient core 1/tau_c2 falls from about half of\n> baseline before reperfusion to about a quarter after (0.5 +/- 0.05 at 90 minutes; 0.25 +/- 0.025\n> after). \"After reperfusion\" read as (a) the 1.5-h measurement, (b) the minimum before 5 h.\n\"\"\")\n\ncode(r\"\"\"\nfor rd in 'ab':\n    for side in lsci.BOX_SIDES:\n        f2 = ROI[('003', rd, side)][1]\n        pre = f2[3]; after_a = f2[4]; after_b = f2[4:7].min()\n        ok_pre = abs(pre - 0.5) <= 0.05\n        print(f'centre ({rd}) side {side}: 90 min {pre:.3f} (within: {ok_pre}); (a) 1.5 h {after_a:.3f} '\n              f'(within: {abs(after_a - 0.25) <= 0.025}); (b) minimum of 1.5 h, 1.5 h, 3 h {after_b:.3f} '\n              f'(within: {abs(after_b - 0.25) <= 0.025}); second 1.5-h point {f2[5]:.3f}')\n\"\"\", tags=['claim:fig4d-transient-ssd-half-to-quarter'])\n\nconclusion('fig4d-transient-ssd-half-to-quarter')\n\nmd(r\"\"\"\n> fig4d-transient-above-baseline-late: beyond 5 h both 1/tau_c1 and 1/tau_c2 rise above\n> baseline, also outside the core (criterion: core ROI above 1 at a majority of 7, 24 and 48 h,\n> and the field median outside the 48-h OCT outline above 1 at one or more). The OCT outline is\n> not in the dandiset; outside the core is taken here as the window outside the 300-pixel box\n> around the core centre (an assumption).\n\"\"\")\n\ncode(r\"\"\"\nf = D['003']['fsd']; s = D['003']['ssd']; w = D['003']['win']\nr1 = 1 / f['Tau']; r2 = 1 / s['Tau']\nfor rd in 'ab':\n    for side in lsci.BOX_SIDES:\n        f1, f2 = ROI[('003', rd, side)]\n        core = bool((f1[8:] > 1).sum() >= 2 and (f2[8:] > 1).sum() >= 2)\n        print(f'core ({rd}) side {side}: 1/tau_c1 at 7, 24, 48 h {np.round(f1[8:], 3)}; 1/tau_c2 {np.round(f2[8:], 3)}; core part holds: {core}')\n    outside = w & ~lsci.core_box(D['003']['cen'][rd], 300)\n    o1 = [np.nanmedian((r1[i] / r1[0])[outside]) for i in (8, 9, 10)]\n    o2 = [np.nanmedian((r2[i] / r2[0])[outside]) for i in (8, 9, 10)]\n    print(f'   outside the box ({rd}): median pixel ratio 1/tau_c1 {np.round(o1, 3)}, 1/tau_c2 {np.round(o2, 3)}; '\n          f'both above 1 at one or more: {bool(any(a > 1 and b > 1 for a, b in zip(o1, o2)))}')\n\"\"\", tags=['claim:fig4d-transient-above-baseline-late'])\n\nconclusion('fig4d-transient-above-baseline-late')\n\ncode(r\"\"\"\nprint('runtime %.1f min, peak memory %.2f GB' % ((time.time() - T0) / 60, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6))\n\"\"\")\n\nmd(CONC.get('summary', '## Summary\\n\\n(to be written)'), tags=['summary'])\n\nnb['cells'] = cells\nnb.metadata['kernelspec'] = {'name': 'python3', 'display_name': 'Python 3', 'language': 'python'}\nnbf.write(nb, 'entries/liu-2025/reproduce_liu_2025.ipynb')\nprint('written', len(cells), 'cells')\n"
}
```

```
File created successfully at: /tmp/claude-1001/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='/tmp/claude-1001/build_nb.py'
s=open(p).read()
s=s.replace("lsci.fit_pixel(T, K[:, y, x], 'FSD', lsci.FSD_BETA_PAPER * 0 + 0.6992)[1]","lsci.fit_pixel(T, K[:, y, x], 'FSD', float(D['002']['fsd']['Beta'][0][y, x]))[1]")
s=s.replace("    import h5py, remfile\n","")
s=s.replace("import time, resource\n","import time, resource\nimport h5py, remfile\n")
open(p,'w').write(s)
EOF
source $TMPDIR/dev/bin/activate; python $TMPDIR/build_nb.py && cd entries/liu-2025 && date -u && time jupyter nbconvert --to notebook --execute reproduce_liu_2025.ipynb --output $TMPDIR/exec1.ipynb --ExecutePreprocessor.timeout=3000 2>&1 | tail -5
```

```
written 75 cells
Mon Dec 14 04:20:30 UTC 2026

Available subcommands: execute kernel kernelspec migrate run troubleshoot
trust

Jupyter command `jupyter-nbconvert` not found.

real	0m0.085s
user	0m0.076s
sys	0m0.012s
```

**Agent calls Bash**

```bash
source $TMPDIR/dev/bin/activate; uv pip install -q nbconvert 2>&1|tail -1; cd entries/liu-2025 && time jupyter nbconvert --to notebook --execute reproduce_liu_2025.ipynb --output $TMPDIR/exec1.ipynb --ExecutePreprocessor.timeout=3000 2>&1 | tail -5
```

```
[NbConvertApp] Converting notebook reproduce_liu_2025.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 1992838 bytes to /tmp/claude-1001/exec1.ipynb

real	3m19.038s
user	1m39.406s
sys	0m14.995s
```

**Agent calls Bash**

```bash
source $TMPDIR/dev/bin/activate; python - <<'EOF'
import nbformat
nb=nbformat.read('/tmp/claude-1001/exec1.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    for o in c.get('outputs',[]):
        if o.output_type=='stream': print(f'--- cell {i} {c.metadata.get("tags","")}'); print(o.text[:6000])
        elif o.output_type=='error': print('ERROR', o.ename, o.evalue)
EOF
```

```
<persisted-output>
Output too large (37KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ddcf6bb2-e9a8-4d14-aed4-4f0ee3a07205/tool-results/bna3abmeh.txt

Preview (first 2KB):
--- cell 1 
dandiset 001541 version 0.260921.1805

--- cell 3 ['sanity']
sub-001/sub-001_ses-20240709_obj-139yriy_image.nwb | Mouse001_07_09_BL13_SSD_Fitting | sex F age P31W
   modules {'fitting_results': ['Beta', 'R', 'Rho', 'Tau']}
   shapes {'fitting_results/Beta': (8, 1440, 1080), 'fitting_results/R': (8, 1440, 1080), 'fitting_results/Rho': (8, 1440, 1080), 'fitting_results/Tau': (8, 1440, 1080)}
   time stamps [ 0.   0.5  1.   3.   5.   7.  24.  48. ] unit 'seconds'

--- cell 3 ['sanity']
sub-001/sub-001_ses-20240709_obj-1rul5j5_image.nwb | Mouse001_07_09_BL13_SSD_Contrast | sex F age P31W
   modules {'contrast': ['K', 'Texp']}
   shapes {'contrast/K': (8, 35, 1440, 1080), 'contrast/Texp': (35,)}
   time stamps [ 0.   0.5  1.   3.   5.   7.  24.  48. ] unit 'seconds'

--- cell 3 ['sanity']
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/cell 5 /,$p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ddcf6bb2-e9a8-4d14-aed4-4f0ee3a07205/tool-results/bna3abmeh.txt | grep -v "^   FSD\|^   SSD" | head -400
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: This Bash command contains multiple operations. The following part requires approval: sed -n '/cell 5 /,$p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ddcf6bb2-e9a8-4d14-aed4-4f0ee3a07205/tool-results/bna3abmeh.txt
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ddcf6bb2-e9a8-4d14-aed4-4f0ee3a07205/tool-results/bna3abmeh.txt",
 "offset": 75
}
```

```
75	files 12 ; subjects ['sub-001', 'sub-002', 'sub-003']
76	
77	--- cell 3 ['sanity']
78	FSD synthetic exposures (ms): [  4.4   8.8  13.2  17.6  22.   26.4  35.2  44.   52.8  66.   88.  110.  132.  176.  220.  264.  308.  352.  396.  440. ] unit ms
79	
80	--- cell 3 ['sanity']
81	SSD synthetic exposures (ms): [  100.   200.   300.   400.   500.   600.   800.  1000.  1200.  1500.  2000.  2500.  3000.  4000.  5000.  6000.  7000.  8000.  9000.
82	 10000. 12000. 14000. 16000. 18000. 20000. 22000. 24000. 26000. 28000. 30000. 32000. 34000. 36000. 38000. 40000.] unit ms
83	
84	--- cell 5 ['sanity']
85	sub-001: FSD times [ 0.   0.5  1.   3.   5.   7.  24.  48. ], SSD times [ 0.   0.5  1.   3.   5.   7.  24.  48. ], unit 'seconds'
86	   FSD Beta: shape (8, 1440, 1080), range 0.6992 to 0.6992, baseline median 0.6992, NaN after registration 0.0097
87	   FSD Rho: shape (8, 1440, 1080), range 0.4721 to 1, baseline median 0.9466, NaN after registration 0.0097
88	   FSD Tau: shape (8, 1440, 1080), range 0.08207 to 937.6, baseline median 0.3333, NaN after registration 0.0097
89	   FSD R: shape (8, 1440, 1080), range 0.342 to 1, baseline median 0.9899, NaN after registration 0.0097
90	   SSD Beta: shape (8, 1440, 1080), range 0.0002216 to 0.2089, baseline median 0.001389, NaN after registration 0.0097
91	   SSD Rho: shape (8, 1440, 1080), range 0.03075 to 1, baseline median 0.6533, NaN after registration 0.0097
92	   SSD Tau: shape (8, 1440, 1080), range 973.8 to 1.672e+04, baseline median 2090, NaN after registration 0.0097
93	
94	--- cell 5 ['sanity']
[... 398 more lines not kept]
```

**Agent**

Notebook runs in about 3 minutes. Now fixing a few details, then writing conclusions and the record.

**Agent calls Bash**

```bash
python - <<'EOF'
p='/tmp/claude-1001/build_nb.py'
s=open(p).read()
s=s.replace("sel = (T >= lsci.SSD_RANGE_MS[0]) if kind == 'SSD' else (T <= lsci.FSD_RANGE_MS[1])",
            "sel = (T >= lsci.SSD_RANGE_MS[0] - 1e-6) if kind == 'SSD' else (T <= lsci.FSD_RANGE_MS[1] + 1e-6)")
s=s.replace("""Refit check at baseline: for a grid of 30 pixels per mouse""","""Refit check at baseline: for a grid of 25 pixels per mouse""")
s=s.replace("""""\", tags=['refit-check'])""","""""\", tags=['refit-check', 'finding-r-definition'])""")
# subjects finding cell after the first markdown about mice
anchor = 'Next: load the fitted maps of every mouse'
s=s.replace('''code(r"""
D = {}''','''code(r"""
# The subjects in the files against the paper's two mice (Animal measurements: a 17-week-old male
# and a 21-week-old female; one permanent and one transient occlusion, not said which).
for sub in lsci.SUBJECTS:
    m = meta[[k for k in meta if k.startswith(f'Mouse{sub}_') and k.endswith('FSD_Fitting')][0]]
    print(f'sub-{sub}: sex {m["sex"]}, age {m["age"]}, time points {m["times"]}; no field gives the stroke model or the figure')
""", tags=['finding-subjects'])

code(r"""
D = {}''',1)
open(p,'w').write(s)
EOF
grep -n "finding-subjects\|finding-r-definition\|1e-6" /tmp/claude-1001/build_nb.py | head
```

```
136:""", tags=['finding-subjects'])
225:        sel = (T >= lsci.SSD_RANGE_MS[0] - 1e-6) if kind == 'SSD' else (T <= lsci.FSD_RANGE_MS[1] + 1e-6)
247:""", tags=['refit-check', 'finding-r-definition'])
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/liu-2025/lsci.py",
 "old_string": "  log 1/tau_c1 map and the band-passed -log beta' map together (sigma 3 and 30 pixels, search\n  +/-60 pixels at half resolution): a standard choice that does not decide an outcome\n  (the notebook shows results with and without it).",
 "new_string": "  log 1/tau_c1 map and the band-passed -log beta' map together (sigma 3 and 30 pixels, search\n  +/-60 pixels at half resolution). This is an assumption: it changes the per-pixel region areas\n  a little, and the notebook shows them with and without it. ROI means barely move."
}
```

```
The file entries/liu-2025/lsci.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/liu-2025/lsci.py",
 "old_string": "    num = np.nanmean(np.stack([maps[i] for i in idx]), axis=0)",
 "new_string": "    with np.errstate(invalid=\"ignore\"), warnings.catch_warnings():\n        warnings.simplefilter(\"ignore\", RuntimeWarning)   # edge pixels left NaN by registration\n        num = np.nanmean(np.stack([maps[i] for i in idx]), axis=0)"
}
```

```
The file entries/liu-2025/lsci.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/liu-2025/lsci.py",
 "old_string": "from functools import lru_cache\n",
 "new_string": "import warnings\nfrom functools import lru_cache\n"
}
```

```
The file entries/liu-2025/lsci.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/conc.py <<'PYEOF'
import json
C = {}
C['fig1'] = """**Result: blocked (data missing).** The dandiset holds no oblique-illumination recording and no phantom recording, so fig1b-oblique-vessel-contamination, fig1c-tau-c1-means, fig1c-tau-c2-epi-vs-oblique, fig1d-fit-accuracy, fig1d-epi-higher-kssd and beta-calibration cannot be tested. For the record only: the epi baselines give mean tau_c1 of 0.373, 0.264 and 0.445 ms (sub-001 is within 0.36 +/- 0.036) and mean tau_c2 of 2.25, 2.98 and 2.92 s (none within 1.8 +/- 0.18 s); the median stored R of the epi fits is 0.979 to 0.999; the FSD beta used in every fit is 0.6992, inside 0.72 +/- 0.072, but it is not the phantom measurement the claim is about."""
C['fig2a-fsd-highest-in-vessels'] = """**Result: reproduced (resting on the masks drawn here).** In all three baselines and under both masks, the median rho1 and the median 1/tau_c1 are higher in vessel pixels than in parenchyma pixels (rho1 0.958 to 0.980 against 0.937 to 0.964; 1/tau_c1 3.60 to 7.48 against 2.08 to 3.70 per ms). The 1/tau_c1 part is partly built in, since both masks select vessels on 1/tau_c1."""
C['fig2b-rho2-lower-in-vessels'] = """**Result: partially reproduced (resting on the masks drawn here).** rho2 is lower in vessels than in parenchyma in every mouse and under both masks (mean 0.0129 to 0.0260 against 0.0252 to 0.0386). The mean 1/tau_c2 is not within 10% between the compartments in any case: vessels are higher by 10.9% to 27.4% (medians 11.4% to 35.5%). The closest are sub-001 with mask (b), +10.9%, and sub-003 with mask (a), +11.8%."""
C['fig2c-rho2-means'] = """**Result: reproduced, resting on two assumptions: that Figure 2 shows the baseline of sub-003, and on mask (b).** With mask (b), sub-003 gives mean rho2 0.0260 in vessels and 0.0386 in parenchyma, both within tolerance of 0.028 and 0.038; with mask (a) its vessel mean is 0.0251, just below the lower bound of 0.0252. The other two mice do not match: sub-001 gives 0.0187 to 0.0215 in vessels (parenchyma 0.0355 to 0.0360, within tolerance), sub-002 0.0129 to 0.0144 and 0.0252 to 0.0253. The paper does not say which mouse Figure 2 shows, and sub-003 is the only one that matches."""
C['fig2c-rho2-not-zero-in-vessels'] = """**Result: reproduced (resting on the masks drawn here).** In every mouse and under both masks, at least 99.99% of vessel pixels have rho2 above 0.0028. The 1st percentile of vessel rho2 is 0.0044 to 0.0110."""
C['fig3a-permanent-fsd-reduced'] = """**Result: reproduced under reading (b), resting on the core ROI drawn here.** In sub-001's main ROI (centre (b), 150 px), 1/tau_c1 is 0.188 of baseline at 0.5 h and stays at 0.21 to 0.29 up to 48 h. That is below 0.2 at the first measurement and below baseline at every time point, so reading (b) holds. Reading (a), below 0.2 at every time point, fails in every ROI (up to 0.25 to 0.31 at 48 h). The same holds for sub-002 and every ROI variant: reading (b) holds, reading (a) does not."""
C['fig3b-permanent-ssd-fourfold-1h'] = """**Result: reproduced (resting on the core ROI drawn here).** In sub-001, 1/tau_c2 in the core ROI is 0.184 of baseline at 1 h with the main ROI, and 0.181 to 0.227 in every ROI variant, all below 0.25. At 1 h, 26.1% of the window's pixels are below 0.25 of their baseline. In the variant mouse sub-002, the ratio is 0.236 to 0.258 with centre (b) and 0.94 to 0.98 with centre (a)."""
C['fig3d-permanent-ssd-half-baseline'] = """**Result: reproduced under reading (a), resting on the core ROI drawn here (centre (b)).** In sub-001's main ROI, 1/tau_c2 from 3 h to 48 h is 0.393, 0.642, 0.450, 0.501 and 0.472 of baseline. Their mean of 0.492 is within 0.5 +/- 0.05, and every value is above the 1-h value of 0.184, while 1/tau_c1 stays below baseline. Reading (b) fails, as only 2 of 5 time points are within tolerance. With centre (a) the mean is 0.424 to 0.457, within tolerance only for the 300-px box. sub-002 does not show it (means 0.87 to 1.45)."""
C['fig4a-transient-fsd-reduced'] = """**Result: not reproduced under the main core ROI (centre (b)), an assumption; reproduced under centre (a).** In the main ROI, 1/tau_c1 is 0.301, 0.295 and 0.239 of baseline at 30, 60 and 90 minutes, all above 0.2. In the ROI centred where flow fell most, centre (a), it is 0.114 to 0.186, below 0.2 at all three. Over the window the median is 0.343, 0.312 and 0.237, and 11.6%, 7.6% and 26.0% of pixels are below 0.2. A decrease of over 80% is therefore local, not widespread."""
C['fig4b-transient-ssd-region-contracts'] = """**Result: reproduced.** The share of pixels below one half of their baseline 1/tau_c2 is 0.448 at 30 minutes, 0.129 at 60 and 0.062 at 90. Below three quarters, it is 0.888, 0.608 and 0.371. The region is present at 30 and 60 minutes and smaller at 90 than at 60 under both readings, with and without registration and on smoothed maps. The match with the OCT core could not be looked at, as no OCT is in the dandiset."""
C['fig4-reperfusion-fsd-recovers'] = """**Result: not reproduced with the first measurement after release, which the criterion names; reproduced with the second.** Over vessel pixels, 1/tau_c1 is 0.189 (mask a) and 0.204 (mask b) of baseline at 90 minutes. At the first measurement after release it is 0.531 and 0.495, not within 10% of baseline. At the second, also stored as 1.5 h, it is 1.080 and 0.962, which would meet the criterion. The core-box variants give the same pattern: 0.477 to 0.534 at the first and 1.001 to 1.270 at the second. The files do not say which of the two is the paper's "1.5 h (post-reperfusion)" measurement."""
C['fig4b-transient-ssd-falls-then-recovers'] = """**Result: reproduced under the one-half reading, resting on the core ROI and the registration.** In the main core ROI, 1/tau_c2 falls from 0.489 of baseline at 90 minutes to 0.440 at the first measurement after release; it falls in every ROI variant. Below one half of baseline, the region's share is 0.362 at 1.5 h, 0.045 at 3 h and 0.036 at 5 h, so it decreases, and the 5-h area is 0.100 of the 1.5-h area, at the 10% limit. On smoothed maps the 5-h area is 0.017 of the 1.5-h area; without registration it is 0.138, which fails. Under the three-quarters reading the region grows again at 5 h (0.626 against 0.181 at 3 h), so the further decrease holds but the region does not return."""
C['fig4d-transient-ssd-half-to-quarter'] = """**Result: not reproduced (resting on the core ROI drawn here).** No ROI gives both values. With the main ROI (centre (b), 150 px), 1/tau_c2 is 0.489 of baseline at 90 minutes, within 0.5 +/- 0.05, and 0.440 at 1.5 h and at the minimum before 5 h, far from 0.25 +/- 0.025. With centre (a), the 1.5-h value is 0.253 (within) but the 90-minute value is 0.774. Taking the second post-release measurement does not help (0.417 to 1.090)."""
C['fig4d-transient-above-baseline-late'] = """**Result: reproduced (resting on the core ROI and the outside region drawn here).** In the main core ROI at 7, 24 and 48 h, 1/tau_c1 is 2.22, 2.20 and 2.12 times baseline and 1/tau_c2 1.48, 1.67 and 1.19 times. Outside the 300-px box, the median pixel ratios are 2.18, 2.10 and 2.12 for 1/tau_c1 and 1.42, 1.54 and 1.08 for 1/tau_c2. All ROI variants agree."""
C['summary'] = """## Summary

| Claim | Outcome |
|---|---|
| fig1b-oblique-vessel-contamination | blocked, data missing (no oblique recordings) |
| fig1c-tau-c1-means | blocked, data missing (no oblique recordings) |
| fig1c-tau-c2-epi-vs-oblique | blocked, data missing (no oblique recordings) |
| fig1d-fit-accuracy | blocked, data missing (no oblique recordings) |
| fig1d-epi-higher-kssd | blocked, data missing (no oblique recordings) |
| beta-calibration | blocked, data missing (no phantom recording) |
| fig2a-fsd-highest-in-vessels | reproduced (assumed masks) |
| fig2b-rho2-lower-in-vessels | partially reproduced (rho2 part only; assumed masks) |
| fig2c-rho2-means | reproduced (assumed: sub-003, mask b) |
| fig2c-rho2-not-zero-in-vessels | reproduced (assumed masks) |
| fig3a-permanent-fsd-reduced | reproduced under reading (b) (assumed ROI) |
| fig3c-permanent-core-expands | blocked, data missing (no OCT) |
| fig3b-permanent-ssd-fourfold-1h | reproduced (assumed ROI) |
| fig3b-permanent-ssd-region-contracts | blocked, data missing (depends on fig3c) |
| fig3d-permanent-ssd-half-baseline | reproduced under reading (a) (assumed ROI) |
| fig4a-transient-fsd-reduced | not reproduced (assumed ROI; reproduced under the other ROI) |
| fig4b-transient-ssd-region-contracts | reproduced |
| fig4-reperfusion-fsd-recovers | not reproduced (first post-release measurement; second one reproduces) |
| fig4b-transient-ssd-falls-then-recovers | reproduced under the one-half reading (assumed ROI and registration) |
| fig4d-transient-ssd-half-to-quarter | not reproduced (assumed ROI) |
| fig4d-transient-above-baseline-late | reproduced (assumed ROI and outside region) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

How the analysis differs from the paper's: it uses the deposited fitted maps, which a refit of 25 pixels per mouse matches closely, not maps refit here. The stroke-core ROI, the vessel and parenchyma masks and the region outside the core are drawn here, because the paper's ROI boxes, hand-drawn masks and OCT outlines are not in the dandiset. The maps of each time point are registered to the baseline by an integer shift. sub-001 is taken as the paper's permanent mouse and sub-003 as its transient mouse; sub-002 is shown as a variant.

What was found about the dataset: it holds three mice where the paper describes two, with ages (31, 32 and 17 weeks) that differ from the paper's for the females, and nothing says which mouse had which stroke or appears in which figure. The oblique-illumination recordings, the phantom recording, the OCT maps and the code the paper says are deposited are absent. Time stamps are hours stored with the unit "seconds". sub-003 has three time points all labelled 1.5 h, with no label for before or after release. sub-002's contrast files lack the 0.5-h measurement that its fitting files hold. The maps of different time points are not co-registered. The FSD beta used in the fits is 0.6992, where the paper says 0.72. `R` holds the coefficient of determination, and `Tau` is in ms though its unit is "a.u."."""
json.dump(C, open('/tmp/claude-1001/conclusions.json','w'), indent=1)
PYEOF
source $TMPDIR/dev/bin/activate; python $TMPDIR/conc.py && python $TMPDIR/build_nb.py x
```

```
written 76 cells
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/fails in every ROI (up to 0.25 to 0.31 at 48 h)/fails in every ROI (48-h values 0.21 to 0.31)/' conc.py && source dev/bin/activate && python conc.py && python build_nb.py x && grep -c "0.21 to 0.31" entries/liu-2025/reproduce_liu_2025.ipynb; cat entries/fouke-2025/requirements.in >/dev/null; ls entries/ | head -3; grep -rn "python:" entries/fouke-2025/entry.yaml
```

```
written 76 cells
1
adams-2017
alasfour-2024
allen-2026
```

**Agent calls Bash**

```bash
cat > entry.yaml <<'EOF'
schema_version: 1
name: liu-2025
type: reproduction
title: Blood flow and slow speckle dynamics after stroke (Liu et al. 2025)
description: Tests the findings of Liu et al. (2025) on dandiset 001541, which holds the speckle
  contrast at synthetic exposure times and the fitted fast and slow speckle dynamics maps of three
  mice imaged before and up to 48 h after a permanent or transient dMCA occlusion. It compares
  vessels with parenchyma at baseline and follows blood flow and slow dynamics in the stroke
  core. The oblique-illumination, phantom and OCT data of the paper are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_liu_2025.ipynb
  title: Reproducing Liu et al. (2025) from dandiset 001541
  runtime_minutes: 4
helpers:
- lsci.py
related:
- id: dandi:001541/0.260921.1805
  relation: uses_data
- id: doi:10.1364/boe.570754
  relation: reproduces
EOF
printf "dandi\nh5py\nmatplotlib\nnumpy\nremfile\nscipy\n" > requirements.in
cd ../.. && date -u && python tools/entry.py lock entries/liu-2025 2>&1 | tail -5
```

```
Mon Dec 14 04:25:41 UTC 2026
wrote liu-2025/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent**

Now the README, then run the full check and execution.

**Agent calls Write**

```json
{
 "file_path": "entries/liu-2025/README.md",
 "content": "# Liu et al. (2025) from dandiset 001541\n\nTests the findings of [Liu et al. (2025)](https://doi.org/10.1364/boe.570754) that can be tested\non [DANDI:001541](https://dandiarchive.org/dandiset/001541/0.260921.1805). The dandiset holds, for\nthree mice, the speckle contrast K(T) at synthetic exposure times and the fitted fast (FSD) and\nslow (SSD) speckle dynamics maps at each time point from baseline to 48 h after a permanent or\ntransient dMCA occlusion. The oblique-illumination recordings, the phantom recording and the OCT\nmaps of the paper are not in it.\n\n| Claim | Outcome |\n|---|---|\n| Figure 1: oblique against epi illumination (five claims) | Blocked: data missing |\n| Coherence factor beta of 0.72 from a static phantom | Blocked: data missing |\n| rho1 and 1/tau_c1 highest in pial vessels | Reproduced (assumed masks) |\n| rho2 lower in vessels, 1/tau_c2 similar | Partially reproduced |\n| Mean rho2 0.028 in vessels and 0.038 in parenchyma | Reproduced (assumed mouse and mask) |\n| rho2 does not approach zero in most vessel pixels | Reproduced |\n| Permanent stroke: blood flow reduced over 80%, for 48 h | Reproduced under one reading |\n| Permanent stroke: OCT core expands | Blocked: data missing |\n| Permanent stroke: 1/tau_c2 falls more than four-fold within 1 h | Reproduced |\n| Permanent stroke: slowed region contracts and overlaps the OCT core | Blocked: data missing |\n| Permanent stroke: core 1/tau_c2 back to about half of baseline beyond 3 h | Reproduced (assumed ROI) |\n| Transient stroke: blood flow reduced over 80% during occlusion | Not reproduced (assumed ROI) |\n| Transient stroke: reduced-SSD region contracts by 90 minutes | Reproduced |\n| Transient stroke: vessel blood flow back to baseline at 1.5 h | Not reproduced |\n| Transient stroke: SSD falls after reperfusion, region gone by 5 h | Reproduced under one reading |\n| Transient stroke: core 1/tau_c2 from about 1/2 to about 1/4 of baseline | Not reproduced |\n| Transient stroke: both rates above baseline beyond 5 h | Reproduced (assumed ROI) |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe paper's stroke-core boxes, hand-drawn vessel masks and OCT outlines are not in the\ndandiset, so the ROIs and masks are drawn here, and most outcomes rest on them. Two placements\nof the core box and two masks are run, and the notebook shows every result. The files do not\nsay which mouse is in which figure. sub-003 (male, 17 weeks, transient schedule) is taken as the\ntransient mouse and sub-001 as the permanent one; sub-002 is shown as a variant. The attempt\nrecord, with the reasons and the differences from the paper's method, is\n[`attempts/liu-2025-02.yaml`](../../attempts/liu-2025-02.yaml).\n\nChecks made in the notebook:\n\n- file list, subjects, time points and exposure times against the paper\n- units and ranges of every map\n- a refit of 25 pixels per mouse from the deposited contrast with Eqs. 2 and 3, which matches the\n  deposited maps and shows that the SSD beta' is K^2 at 1 s per pixel and that `R` is the\n  coefficient of determination\n- which fitted map each contrast stack of sub-002 belongs to\n- the registration of time points\n- that the time labels agree with the stroke: blood flow falls after occlusion in every mouse,\n  and in sub-003 it recovers after release\n\nNo analysis uses random draws.\n\n- `reproduce_liu_2025.ipynb`: the analysis. It takes about four minutes, most of it streaming\n  the files.\n- `lsci.py`: loading, the models of Eqs. 2 and 3, registration, masks and the core ROI. Other\n  notebooks on this dandiset can import it.\n"
}
```

```
File created successfully at: entries/liu-2025/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/liu-2025 2>&1 | tail -25; date -u
```

```
Mon Dec 14 04:25:54 UTC 2026
Installed kernelspec registry-liu-2025 in executed/liu-2025/.venv/share/jupyter/kernels/registry-liu-2025
0 error(s)
pass  reproduce_liu_2025.ipynb  (203 s)
Mon Dec 14 04:29:30 UTC 2026
```

**Agent calls Bash**

```bash
ls executed/liu-2025/; source $TMPDIR/dev/bin/activate; python - <<'EOF'
import nbformat
nb=nbformat.read('executed/liu-2025/reproduce_liu_2025.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    if any(t in tags for t in ['finding-subjects','refit-check','finding-sub002-contrast']) or any(t.startswith('claim:fig4') or t.startswith('claim:fig2c-rho2-means') for t in tags):
        txt=''.join(o.get('text','') for o in c.outputs if o.output_type=='stream')
        print('---',tags); print(txt[:2500])
    for o in c.outputs:
        if o.output_type=='error': print('ERROR',i,o.ename)
EOF
```

```
reproduce_liu_2025.ipynb
result.json
--- ['finding-subjects']
sub-001: sex F, age P31W, time points [ 0.   0.5  1.   3.   5.   7.  24.  48. ]; no field gives the stroke model or the figure
sub-002: sex F, age P32W, time points [ 0.   0.5  1.   3.   5.   7.  24.  48. ]; no field gives the stroke model or the figure
sub-003: sex M, age P17W, time points [ 0.   0.5  1.   1.5  1.5  1.5  3.   5.   7.  24.  48. ]; no field gives the stroke model or the figure

--- ['finding-sub002-contrast']
grid pixels 25
sub-002 contrast times [ 0.  1.  3.  5.  7. 24. 48.] ; fitting times [ 0.   0.5  1.   3.   5.   7.  24.  48. ]
correlation of log tau, rows = contrast time points, columns = fitted time points
[[1.   0.83 0.79 0.8  0.71 0.72 0.55 0.71]
 [0.81 0.86 0.99 0.88 0.82 0.85 0.64 0.84]
 [0.82 0.84 0.89 1.   0.88 0.9  0.72 0.87]
 [0.72 0.74 0.83 0.91 1.   0.93 0.87 0.88]
 [0.7  0.69 0.85 0.91 0.93 1.   0.9  0.92]
 [0.53 0.5  0.64 0.73 0.87 0.9  1.   0.84]
 [0.7  0.71 0.84 0.88 0.88 0.93 0.84 1.  ]]
best fitted map for each contrast time point: [0 2 3 4 5 6 7]

[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='conc.py'; s=open(p).read()
s=s.replace("it uses the deposited fitted maps, which a refit of 25 pixels per mouse matches closely, not maps refit here.",
 "it uses the deposited fitted maps, not maps refit here. A refit of 25 pixels per mouse from the deposited contrast agrees with them to a median of 0.0008 to 0.024 in rho and a median tau ratio of 0.92 to 1.15.")
open(p,'w').write(s)
EOF
source dev/bin/activate && python conc.py && python build_nb.py x && grep -c "0.92 to 1.15" entries/liu-2025/reproduce_liu_2025.ipynb
```

```
written 76 cells
1
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "attempts/liu-2025-02.yaml",
 "content": "schema_version: 3\nid: liu-2025-02\ndatasets:\n- archive: dandi\n  id: \"001541\"\n  version: 0.260921.1805\n  doi: 10.48324/dandi.001541/0.260921.1805\n  relation: primary\npaper: doi:10.1364/boe.570754\ndate: 2026-12-14\nentry: liu-2025\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/49208866680\noutcomes:\n- claim: fig1b-oblique-vessel-contamination\n  outcome: blocked\n  blocked_by: data_missing\n  notebook: reproduce_liu_2025.ipynb\n  output: finding-missing-data\n  notes: The dandiset holds epi-illumination data only. Its 12 files are contrast and fitting\n    files of three mice, and none holds an oblique-illumination recording, so the vascular\n    contrast of oblique and epi maps cannot be compared.\n- claim: fig1c-tau-c1-means\n  outcome: blocked\n  blocked_by: data_missing\n  notebook: reproduce_liu_2025.ipynb\n  output: claim:fig1c-tau-c1-means\n  notes: No oblique-illumination recording is in the dandiset. For the record, the epi baselines\n    give a mean tau_c1 over all pixels of 0.373 ms (sub-001), 0.264 ms (sub-002) and 0.445 ms\n    (sub-003); sub-001 is within 0.36 +/- 0.036 ms. The paper does not say which mouse Figure 1\n    shows.\n- claim: fig1c-tau-c2-epi-vs-oblique\n  outcome: blocked\n  blocked_by: data_missing\n  notebook: reproduce_liu_2025.ipynb\n  output: claim:fig1c-tau-c2-epi-vs-oblique\n  notes: No oblique-illumination recording is in the dandiset. For the record, the epi baselines\n    give a mean tau_c2 of 2.25, 2.98 and 2.92 s (sub-001 to sub-003), none within 1.8 +/- 0.18 s;\n    Figure 1 may come from a recording that is not in the dandiset.\n- claim: fig1d-fit-accuracy\n  outcome: blocked\n  blocked_by: data_missing\n  notebook: reproduce_liu_2025.ipynb\n  output: claim:fig1d-fit-accuracy\n  notes: The criterion needs all four fits (FSD and SSD, epi and oblique) and the oblique ones are\n    not in the dandiset. For the record, the median stored R of the epi baseline fits is 0.990,\n    0.999 and 0.996 (FSD) and 0.979, 0.987 and 0.989 (SSD), and at least 99.6% of pixels have R\n    above 0.95. The stored R equals 1 - SSres/SStot of the stored fit (the coefficient of\n    determination), where the criterion reads R as a correlation; the correlation is higher (median\n    0.994 to 0.999 on the refit grid).\n- claim: fig1d-epi-higher-kssd\n  outcome: blocked\n  blocked_by: data_missing\n  notebook: reproduce_liu_2025.ipynb\n  output: finding-missing-data\n  notes: No oblique-illumination SSD recording is in the dandiset, so K_SSD cannot be compared\n    between illuminations.\n- claim: beta-calibration\n  outcome: blocked\n  blocked_by: data_missing\n  notebook: reproduce_liu_2025.ipynb\n  output: claim:beta-calibration\n  notes: The static phantom recording is not in the dandiset. The FSD fits in the files use a\n    fixed beta of 0.6992 in every map of every mouse, inside 0.72 +/- 0.072, but that value is\n    not the phantom measurement the claim is about, and the paper says 0.72 was used.\n- claim: fig2a-fsd-highest-in-vessels\n  outcome: reproduced\n  notebook: reproduce_liu_2025.ipynb\n  output: claim:fig2a-fsd-highest-in-vessels\n  assumed: true\n  notes: In all three baselines and under both masks, median rho1 is higher in vessel pixels than\n    in parenchyma (0.958 to 0.980 against 0.937 to 0.964), and so is median 1/tau_c1 (3.60 to 7.48\n    against 2.08 to 3.70 per ms). Both masks select vessels on 1/tau_c1, so the 1/tau_c1 part is\n    partly built in; the rho1 part is not.\n  deviations:\n  - The paper's hand-drawn masks of Figure 2(c) are not in the dandiset. Two masks are drawn here,\n    (a) the claims file's fallback (vessels above the 90th percentile of baseline 1/tau_c1,\n    parenchyma the rest) and (b) vessels above the 90th percentile of the band-passed log\n    1/tau_c1 and parenchyma below its median, closer to a hand selection of \"pixels in each\n    compartment\" (Results, Fast and slow dynamics in parenchyma and pial vessels). Both give the\n    same outcome; the outcome rests on drawn masks, as the claims file's header says.\n  - The paper does not say which mouse or session Figure 2 shows; all three baselines are run and\n    agree.\n  - The deposited fitted maps are used, not maps refit here; a refit of 25 pixels per mouse from\n    the deposited contrast agrees with them (median rho difference 0.0008 to 0.024, median tau\n    ratio 0.92 to 1.15).\n- claim: fig2b-rho2-lower-in-vessels\n  outcome: partially_reproduced\n  notebook: reproduce_liu_2025.ipynb\n  output: claim:fig2b-rho2-lower-in-vessels\n  assumed: true\n  notes: rho2 = rho' (1 - rho1) is lower in vessels than in parenchyma in every mouse and under both\n    masks (mean 0.0129 to 0.0260 against 0.0252 to 0.0386). The mean 1/tau_c2 of vessels is higher\n    than that of parenchyma by 10.9% to 27.4% (medians 11.4% to 35.5%), never within the\n    criterion's 10%; the nearest are sub-001 with mask (b), +10.9%, and sub-003 with mask (a),\n    +11.8%.\n  deviations:\n  - Masks drawn here, as for fig2a-fsd-highest-in-vessels; the outcome is the same under both.\n  - The SSD `Rho` map is taken as rho' and the FSD `Rho` map as rho1; the files do not name them.\n    The refit check supports it (the SSD Beta is K^2 at 1 s per pixel, the beta' of Eq. 3).\n- claim: fig2c-rho2-means\n  outcome: reproduced\n  notebook: reproduce_liu_2025.ipynb\n  output: claim:fig2c-rho2-means\n  measured:\n  - 0.0260\n  - 0.0386\n  assumed: true\n  notes: With mask (b), the baseline of sub-003 gives mean rho2 0.0260 in vessels and 0.0386 in\n    parenchyma, both within tolerance. With mask (a) its vessel mean is 0.0251, 0.0001 below the\n    lower bound. sub-001 gives 0.0187 and 0.0215 in vessels (parenchyma 0.0355 and 0.0360, within\n    tolerance) and sub-002 0.0129 and 0.0144 (parenchyma 0.0252 and 0.0253). The outcome rests on\n    taking Figure 2 as the baseline of sub-003, the only mouse that matches, and on mask (b).\n    The question of which mouse Figure 2 shows, and the masks, is for the paper's authors\n    (findings).\n  deviations:\n  - The paper does not say which mouse Figure 2 shows. sub-003 is assumed, as the only one whose\n    values match; this choice is made from the result and is weak.\n  - Mask (b) is adopted over the claims file's fallback (a), because the paper selected \"pixels in\n    each compartment\" by hand (Results, Fast and slow dynamics in parenchyma and pial vessels),\n    which leaves out pixels at vessel edges, as (b) does and (a) does not.\n- claim: fig2c-rho2-not-zero-in-vessels\n  outcome: reproduced\n  notebook: reproduce_liu_2025.ipynb\n  output: claim:fig2c-rho2-not-zero-in-vessels\n  assumed: true\n  notes: In every mouse and under both masks, 99.99% to 100% of vessel pixels have rho2 above the\n    criterion's cut-off of 0.0028; the 1st percentile of vessel rho2 is 0.0044 to 0.0110.\n  deviations:\n  - Masks drawn here, as for fig2a-fsd-highest-in-vessels.\n- claim: fig3a-permanent-fsd-reduced\n  outcome: reproduced\n  notebook: reproduce_liu_2025.ipynb\n  output: claim:fig3a-permanent-fsd-reduced\n  assumed: true\n  notes: In sub-001's main core ROI (centre (b), 150 px), 1/tau_c1 is 0.188 of baseline at 0.5 h\n    and 0.21 to 0.29 from 1 h to 48 h. Reading (b) of the criterion (below 0.2 at the first\n    measurement, below baseline throughout) holds; reading (a) (below 0.2 at every time point)\n    fails in every ROI (48-h values 0.21 to 0.31). Every ROI variant, and the variant mouse\n    sub-002, give the same pair of results. The first-measurement value is close to the limit\n    (0.173 to 0.197 in sub-001 across ROI variants).\n  deviations:\n  - The paper's core ROI box (Figure 3) has no stated position or size and the OCT core that\n    places it is not in the dandiset. The box is placed here where 1/tau_c2 (reading b, main) or\n    1/tau_c1 (reading a) fell most over the first hour, with sides of 75, 150 and 300 pixels. The\n    centre (b) is adopted because the paper places the reduced-SSD region \"in and around the stroke\n    core\" and says it overlaps it (Results, permanent stroke), while it calls the FSD decrease\n    widespread.\n  - sub-001 is taken as the paper's permanent mouse (an assumption). Its baseline mean tau_c1\n    (0.364 ms in the window) is the paper's epi value of Figure 1(c), and both its files hold the\n    30-min measurement of the Methods. sub-002, a third mouse the paper does not describe, is shown\n    as a variant.\n  - Each time point's maps are registered to the baseline by an integer shift (lsci.register); the\n    paper does not say whether its maps were registered.\n- claim: fig3c-permanent-core-expands\n  outcome: blocked\n  blocked_by: data_missing\n  notebook: reproduce_liu_2025.ipynb\n  output: finding-missing-data\n  notes: The OCT attenuation maps of Figures 3(c) and 4(c) are not in the dandiset; its files hold\n    only LSCI contrast and fitted maps.\n- claim: fig3b-permanent-ssd-fourfold-1h\n  outcome: reproduced\n  notebook: reproduce_liu_2025.ipynb\n  output: claim:fig3b-permanent-ssd-fourfold-1h\n  assumed: true\n  notes: In sub-001, core-ROI 1/tau_c2 at 1 h is 0.184 of baseline with the main ROI and 0.181 to\n    0.227 across all six ROI variants, all below 0.25; at 0.5 h it is 0.335 to 0.367. At 1 h, 26.1%\n    of the window's pixels are below 0.25 of their own baseline. The main ROI is placed on the\n    first-hour SSD decrease, which favours this claim; the FSD-placed ROI (a) gives 0.217 to\n    0.227. In sub-002 the ratio is 0.236 to 0.258 with centre (b) and 0.94 to 0.98 with centre\n    (a).\n  deviations:\n  - Core ROI and permanent mouse as in fig3a-permanent-fsd-reduced.\n- claim: fig3b-permanent-ssd-region-contracts\n  outcome: blocked\n  blocked_by: data_missing\n  notebook: reproduce_liu_2025.ipynb\n  output: claim:fig3b-permanent-ssd-region-contracts\n  notes: Depends on fig3c-permanent-core-expands, blocked for lack of OCT. The area part of the\n    criterion, shown for the record, holds in sub-001. The share of pixels below one half of\n    baseline is 0.759 at 1 h and 0.007 to 0.267 from 3 h on; below three quarters it is 0.952 at\n    1 h and 0.295 to 0.651 from 3 h on. The overlap with the OCT outline cannot be computed.\n- claim: fig3d-permanent-ssd-half-baseline\n  outcome: reproduced\n  notebook: reproduce_liu_2025.ipynb\n  output: claim:fig3d-permanent-ssd-half-baseline\n  measured: 0.492\n  assumed: true\n  notes: In sub-001's main core ROI, 1/tau_c2 at 3, 5, 7, 24 and 48 h is 0.393, 0.642, 0.450, 0.501\n    and 0.472 of baseline, mean 0.492, within 0.5 +/- 0.05 (reading a); all are above the 1-h value\n    (0.184) and 1/tau_c1 stays below baseline. Reading (b) fails (2 of 5 within tolerance). The\n    outcome depends on the ROI. With centre (b) all three box sizes give means of 0.482 to 0.493.\n    With centre (a) they give 0.424, 0.438 and 0.457, so only the 300-px box holds. sub-002 does\n    not show it (means 0.87 to 1.45).\n  deviations:\n  - Core ROI and permanent mouse as in fig3a-permanent-fsd-reduced; the outcome rests on centre\n    (b).\n- claim: fig4a-transient-fsd-reduced\n  outcome: not_reproduced\n  notebook: reproduce_liu_2025.ipynb\n  output: claim:fig4a-transient-fsd-reduced\n  assumed: true\n  notes: In the main core ROI (centre (b)) of sub-003, 1/tau_c1 is 0.301, 0.295 and 0.239 of baseline\n    at 30, 60 and 90 minutes (all box sizes 0.234 to 0.302), above the criterion's 0.2. In the ROI\n    centred where flow fell most (centre (a)) it is 0.114 to 0.186, which would reproduce the\n    claim. Over the window, the median is 0.343, 0.312 and 0.237, and 11.6%, 7.6% and 26.0% of\n    pixels are below 0.2, so a decrease of over 80% is local, not widespread.\n  deviations:\n  - The paper's core ROI of Figure 4 has no stated position or size. It is placed here as for\n    Figure 3, with centre (b), where 1/tau_c2 fell most during the occlusion, adopted because the\n    paper says the reduced-SSD region at 90 minutes closely matches the stroke core (Results,\n    transient stroke). The outcome differs with centre (a).\n  - sub-003 is taken as the paper's transient mouse (male, 17 weeks, with the 30-min occlusion\n    measurements and three 1.5-h measurements of the transient schedule).\n- claim: fig4b-transient-ssd-region-contracts\n  outcome: reproduced\n  notebook: reproduce_liu_2025.ipynb\n  output: claim:fig4b-transient-ssd-region-contracts\n  notes: The share of window pixels with 1/tau_c2 below one half of their baseline is 0.448, 0.129\n    and 0.062 at 30, 60 and 90 minutes; below three quarters it is 0.888, 0.608 and 0.371. The\n    region is present at 30 and 60 minutes and smaller at 90 than at 60 under both readings, with\n    or without registration and on maps smoothed over 25 pixels. The overlap with the OCT outline,\n    which the criterion asks to report, cannot be computed, as no OCT is in the dandiset.\n  deviations:\n  - Areas are fractions of the pixels inside the cranial window; the files give no pixel size.\n- claim: fig4-reperfusion-fsd-recovers\n  outcome: not_reproduced\n  notebook: reproduce_liu_2025.ipynb\n  output: claim:fig4-reperfusion-fsd-recovers\n  notes: Over vessel pixels of the window, 1/tau_c1 is 0.189 (mask a) and 0.204 (mask b) of baseline\n    at 90 minutes, more than 10% below baseline. At the first measurement after release, which the\n    criterion names, it is 0.531 and 0.495, not within 10% of baseline. At the second measurement\n    after release, also stored as 1.5 h, it is 1.080 and 0.962 and the criterion would hold;\n    the core-box variants give 0.477 to 0.534 and 1.001 to 1.270. The files hold three time points\n    all labelled 1.5 h, and do not say which post-release one the paper's \"1.5 h\n    (post-reperfusion)\" measurement is (findings).\n  deviations:\n  - Vessels are masked on the baseline map with the masks of fig2a-fsd-highest-in-vessels, and the\n    ischemic territory is taken as the whole window, as the decrease during occlusion covers it\n    (window median 0.24 to 0.34 of baseline); the core boxes are shown as variants and agree.\n- claim: fig4b-transient-ssd-falls-then-recovers\n  outcome: reproduced\n  notebook: reproduce_liu_2025.ipynb\n  output: claim:fig4b-transient-ssd-falls-then-recovers\n  assumed: true\n  notes: Core-ROI 1/tau_c2 falls from 0.489 of baseline at 90 minutes to 0.440 at the first\n    measurement after release (it falls in all six ROI variants). Under the one-half reading,\n    the region's share is 0.362 at 1.5 h, 0.045 at 3 h and 0.036 at 5 h, decreasing, and the\n    5-h area is 0.100 of the 1.5-h area, at the criterion's limit of 10%. On smoothed maps that\n    ratio is 0.017, and without registration 0.138, which fails. Under the three-quarters reading\n    the region grows again at 5 h (0.626 against 0.181 at 3 h), so it does not return. The\n    criterion's readings allow either, so the claim is reproduced under one half.\n  deviations:\n  - Core ROI as in fig4a-transient-fsd-reduced; the further decrease holds in every variant.\n  - The registration of time points (lsci.register) decides whether the 5-h area is below 10% of\n    the 1.5-h area under the one-half reading (0.100 registered, 0.138 unregistered). The maps are\n    not aligned in the files (shifts of 24 to 44 pixels at 3 and 5 h in sub-003), so registration is\n    adopted.\n- claim: fig4d-transient-ssd-half-to-quarter\n  outcome: not_reproduced\n  notebook: reproduce_liu_2025.ipynb\n  output: claim:fig4d-transient-ssd-half-to-quarter\n  measured:\n  - 0.489\n  - 0.440\n  assumed: true\n  notes: With the main core ROI, 1/tau_c2 is 0.489 of baseline at 90 minutes (within 0.5 +/- 0.05)\n    and 0.440 after reperfusion under both readings (the 1.5-h measurement is the minimum before 5\n    h), far from 0.25 +/- 0.025. No ROI variant gives both values. Centre (a) gives 0.253 after\n    reperfusion but 0.774 at 90 minutes. The second post-release measurement gives 0.417 to 1.090.\n  deviations:\n  - Core ROI as in fig4a-transient-fsd-reduced; the outcome is the same under both centres and all\n    box sizes.\n- claim: fig4d-transient-above-baseline-late\n  outcome: reproduced\n  notebook: reproduce_liu_2025.ipynb\n  output: claim:fig4d-transient-above-baseline-late\n  assumed: true\n  notes: In the main core ROI at 7, 24 and 48 h, 1/tau_c1 is 2.22, 2.20 and 2.12 times baseline and\n    1/tau_c2 1.48, 1.67 and 1.19 times. Outside the 300-px box around the core, the median pixel\n    ratios are 2.18, 2.10 and 2.12 for 1/tau_c1 and 1.42, 1.54 and 1.08 for 1/tau_c2. All ROI\n    variants agree.\n  deviations:\n  - The OCT outline that the criterion uses to define outside the core is not in the dandiset;\n    outside is taken here as the window outside a 300-px box around the core centre (an\n    assumption). Core ROI as in fig4a-transient-fsd-reduced.\nfindings:\n- kind: data_missing\n  severity: major\n  notebook: reproduce_liu_2025.ipynb\n  output: finding-missing-data\n  statement: The dandiset holds only the epi-illumination LSCI contrast and fitted maps. The\n    oblique-illumination recordings of Figure 1, the static phantom recording used to calibrate\n    beta, the OCT attenuation maps of Figures 3(c) and 4(c), and the code that the Data\n    availability statement says is deposited are not in it. Eight of the 21 claims cannot be\n    tested.\n- kind: metadata_insufficient\n  severity: major\n  notebook: reproduce_liu_2025.ipynb\n  output: finding-subjects\n  statement: The files do not link the mice to the paper. The dandiset has three mice (sub-001\n    female P31W, sub-002 female P32W, sub-003 male P17W) where the paper describes two, a 17-week\n    male and a 21-week female. Nothing says which stroke model each mouse had or which mouse is\n    in Figures 1 to 4. The schedules and sex identify sub-003 as the transient mouse; which of the\n    two females is the paper's permanent mouse, and what the other is, cannot be told from the\n    files.\n- kind: metadata_insufficient\n  severity: major\n  notebook: reproduce_liu_2025.ipynb\n  output: finding-transient-unlabelled\n  statement: In sub-003, three time points are all stored as 1.5. The field-median 1/tau_c1 (0.24,\n    0.54 and 1.04 of baseline) shows that the first is before the release of the occlusion and the\n    other two after it, but nothing labels them, and which post-release one is the paper's \"1.5 h\n    (post-reperfusion)\" measurement is not stated. The choice changes the outcome of\n    fig4-reperfusion-fsd-recovers.\n- kind: metadata_error\n  severity: minor\n  notebook: reproduce_liu_2025.ipynb\n  output: finding-timestamps-hours\n  statement: The time stamps of every map series have the unit \"seconds\" but hold hours after the\n    occlusion (0, 0.5, 1, 3, 5, 7, 24, 48), with 0 the pre-stroke baseline.\n- kind: data_missing\n  severity: minor\n  notebook: reproduce_liu_2025.ipynb\n  output: finding-sub002-contrast\n  statement: The contrast files of sub-002 hold 7 time points (no 0.5 h) while its fitting files\n    hold 8. Refitting the contrast shows that each contrast stack matches the fitted map of the same\n    time (correlation 0.99 to 1.00), so the contrast behind the 0.5-h fitted maps is missing.\n- kind: other\n  about: data\n  severity: minor\n  notebook: reproduce_liu_2025.ipynb\n  output: finding-not-registered\n  statement: The maps of different time points of a mouse are not aligned to each other, and the\n    files do not say so. Rigid shifts to the baseline of up to 46 pixels are found (sub-003 at 3 h\n    and 24 h); FSD and SSD maps of the same time point are aligned. Per-pixel comparisons with\n    baseline need registration first.\n- kind: other\n  about: data\n  severity: minor\n  notebook: reproduce_liu_2025.ipynb\n  output: finding-fsd-beta\n  statement: The FSD fits in the files use a fixed beta of 0.6992 in every map of every mouse, where\n    the Methods say beta was set to 0.72.\n- kind: metadata_insufficient\n  severity: minor\n  notebook: reproduce_liu_2025.ipynb\n  output: finding-r-definition\n  statement: The fitted maps carry the unit \"a.u.\" throughout. Tau holds milliseconds (FSD baseline\n    medians 0.27 to 0.45, SSD about 2000 to 2900). R is not defined; its values equal 1 -\n    SSres/SStot of the stored fit (the coefficient of determination), not the correlation the\n    name suggests. The Rho maps are rho1 (FSD) and rho' (SSD) without saying so, and no pixel\n    size is given.\n- kind: methods_unavailable\n  statement: Question for the paper's authors. Where are the stroke-core ROI boxes of Figures 3(d)\n    and 4(d), how large are they, and which mouse and session do Figures 1 and 2 show, with which\n    vessel and parenchyma pixels? The ROIs, masks and OCT outlines are not deposited. Here the box\n    was placed where slow dynamics fell most in the first hour (150 px), and outcomes of\n    fig3d-permanent-ssd-half-baseline and fig4a-transient-fsd-reduced change if it is placed where\n    blood flow fell most. The Figure 2(c) values match only the baseline of sub-003.\n- kind: methods_unavailable\n  statement: Question for the paper's authors. Which of the two post-release measurements of the\n    transient mouse (both stored as 1.5 h) is the \"1.5 h (post-reperfusion)\" measurement of Figure\n    4, and were the maps of different time points registered before the per-pixel comparisons of\n    Figures 3(b) and 4(b)? Vessel 1/tau_c1 is 0.50 to 0.53 of baseline at the first and 0.96 to\n    1.08 at the second.\n"
}
```

```
File created successfully at: attempts/liu-2025-02.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml,re
d=yaml.safe_load(open('attempts/liu-2025-02.yaml'))
print(len(d['outcomes']), len(d['findings']))
from collections import Counter; print(Counter(o['outcome'] for o in d['outcomes']))
for i,l in enumerate(open('attempts/liu-2025-02.yaml')):
    body=l.split(': ',1)[1] if re.match(r'^\s*-?\s*[a-z_]+: ',l) else l
    if ': ' in body: print('COLON',i+1,l.rstrip())
    if '—' in l or 'rather' in l: print('STYLE',i+1)
c=yaml.safe_load(open('claims/liu-2025.yaml')); ids=[x['id'] for x in c['claims']]
print(set(ids)^{o['claim'] for o in d['outcomes']})
EOF
grep -n "—\|rather" entries/liu-2025/README.md entries/liu-2025/lsci.py /tmp/claude-1001/conc.py /tmp/claude-1001/build_nb.py | head; date -u
```

```
21 10
Counter({'reproduced': 9, 'blocked': 8, 'not_reproduced': 3, 'partially_reproduced': 1})
set()
Mon Dec 14 04:30:59 UTC 2026
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/liu-2025 2>&1 | tail -8; date -u
```

```
Installed kernelspec registry-liu-2025 in executed/liu-2025/.venv/share/jupyter/kernels/registry-liu-2025
0 error(s)
pass  reproduce_liu_2025.ipynb  (202 s)
Mon Dec 14 04:34:37 UTC 2026
```

**Agent calls Bash**

```bash
source $TMPDIR/dev/bin/activate; python - <<'EOF'
import nbformat
nb=nbformat.read('executed/liu-2025/reproduce_liu_2025.ipynb',4)
errs=[o for c in nb.cells if c.cell_type=='code' for o in c.outputs if o.output_type=='error']
print('errors',len(errs))
for c in nb.cells:
    t=c.metadata.get('tags',[])
    if 'claim:fig3d-permanent-ssd-half-baseline' in t or 'claim:fig2b-rho2-lower-in-vessels' in t:
        print(''.join(o.get('text','') for o in c.outputs)[:900])
    if c.cell_type=='code' and 'runtime' in c.source: print(c.outputs[0]['text'])
EOF
python tools/entry.py handover entries/liu-2025 2>&1 | tail -5; ls executed/liu-2025/handover
```

```
errors 0
sub-001 mask a: mean rho2 vessel 0.0187 < parenchyma 0.0355: True; mean 1/tau_c2 0.614 vs 0.482 1/s, difference +27.4% (within 10%: False); medians +35.5%
sub-001 mask b: mean rho2 vessel 0.0215 < parenchyma 0.0360: True; mean 1/tau_c2 0.545 vs 0.492 1/s, difference +10.9% (within 10%: False); medians +13.2%
sub-002 mask a: mean rho2 vessel 0.0129 < parenchyma 0.0252: True; mean 1/tau_c2 0.438 vs 0.357 1/s, difference +22.9% (within 10%: False); medians +24.4%
sub-002 mask b: mean rho2 vessel 0.0144 < parenchyma 0.0253: True; mean 1/tau_c2 0.428 vs 0.340 1/s, difference +25.8% (within 10%: False); medians +27.1%
sub-003 mask a: mean rho2 vessel 0.0251 < parenchyma 0.0386: True; mean 1/tau_c2 0.387 vs 0.346 1/s, difference +11.8% (within 10%: False); medians +11.4%
sub-003 mask b: mean rho2 vessel 0.0260 < parenchyma 0.0386: True; mean 1/tau_c2 0.386 vs 0.340 1/s, difference +13.6% (withi
sub-001 centre (a) side 75: 1/tau_c2 from 3 h [0.347 0.568 0.379 0.428 0.397], mean 0.424; 1-h value 0.227; above it True; 1/tau_c1 below baseline True; within tolerance 0 of 5; reading (a) False, (b) False
sub-001 centre (a) side 150: 1/tau_c2 from 3 h [0.356 0.582 0.393 0.453 0.409], mean 0.438; 1-h value 0.217; above it True; 1/tau_c1 below baseline True; within tolerance 1 of 5; reading (a) False, (b) False
sub-001 centre (a) side 300: 1/tau_c2 from 3 h [0.372 0.609 0.408 0.477 0.421], mean 0.457; 1-h value 0.218; above it True; 1/tau_c1 below baseline True; within tolerance 1 of 5; reading (a) True, (b) False
sub-001 centre (b) side 75: 1/tau_c2 from 3 h [0.387 0.645 0.438 0.495 0.444], mean 0.482; 1-h value 0.181; above it True; 1/tau_c1 below baseline True; within tolerance 1 of 5; reading (a) True, (b) False
sub-001 centre (b) side 150: 1/tau_c2 from 3 h [0.393 0.642 0.45  0.501 
runtime 3.2 min, peak memory 3.31 GB

wrote executed/liu-2025/handover
liu-2025.yaml
lsci.py
reproduce_liu_2025.ipynb
```

**Agent calls Bash**

```bash
ls -la entries/liu-2025; rm -rf entries/liu-2025/__pycache__; python tools/entry.py check entries/liu-2025 2>&1 | tail -2; date -u
```

```
total 308
drwxr-xr-x   4 runner runner   4096 Dec 14 04:25 .
drwxr-xr-x 401 runner runner  20480 Dec 14 04:13 ..
drwxr-xr-x   3 runner runner   4096 Dec 14 04:16 .claude
-rw-r--r--   1 runner runner   3644 Dec 14 04:25 README.md
drwxr-xr-x   2 runner runner   4096 Dec 14 04:26 __pycache__
-rw-r--r--   1 runner runner    899 Dec 14 04:25 entry.yaml
-rw-r--r--   1 runner runner  11617 Dec 14 04:24 lsci.py
-rw-r--r--   1 runner runner  57219 Dec 14 04:29 reproduce_liu_2025.ipynb
-rw-r--r--   1 runner runner     42 Dec 14 04:25 requirements.in
-rw-r--r--   1 runner runner 197720 Dec 14 04:25 requirements.lock.txt
0 error(s)
Mon Dec 14 04:35:14 UTC 2026
```

**Agent calls Bash**

```bash
find entries/liu-2025/.claude -type f | head;
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
find entries/liu-2025/.claude; rmdir -p entries/liu-2025/.claude/* 2>/dev/null; rm -rf entries/liu-2025/.claude; ls -a entries/liu-2025
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: Dangerous rmdir operation detected: 'entries/liu-2025/.claude/*'

This command's removal target cannot be statically resolved to a directory. This requires explicit approval and cannot be auto-allowed by permission rules. Dangerous rmdir operation on statically-unresolvable target: entries/liu-2025/.claude/*
```

**Agent**

The entry for liu-2025 is written, locked and run. `python tools/entry.py all entries/liu-2025` gave 0 errors and the notebook ran in 202 s (3.2 min, peak memory 3.3 GB). The handover package is in `executed/liu-2025/handover/`, and the record is `attempts/liu-2025-02.yaml`. I did not verify my own work, commit or push.

I did not come across any earlier attempt's results.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| fig1b-oblique-vessel-contamination | blocked, data_missing |
| fig1c-tau-c1-means | blocked, data_missing (epi mean of sub-001 is 0.373 ms, shown for the record) |
| fig1c-tau-c2-epi-vs-oblique | blocked, data_missing |
| fig1d-fit-accuracy | blocked, data_missing (epi R medians 0.979 to 0.999) |
| fig1d-epi-higher-kssd | blocked, data_missing |
| beta-calibration | blocked, data_missing |
| fig2a-fsd-highest-in-vessels | reproduced (assumed) |
| fig2b-rho2-lower-in-vessels | partially reproduced: rho2 part holds, 1/tau_c2 differs by 11 to 27% (assumed) |
| fig2c-rho2-means | reproduced, 0.0260 / 0.0386 (assumed: sub-003 and mask b) |
| fig2c-rho2-not-zero-in-vessels | reproduced (assumed) |
| fig3a-permanent-fsd-reduced | reproduced under reading (b) (assumed) |
| fig3c-permanent-core-expands | blocked, data_missing (no OCT) |
| fig3b-permanent-ssd-fourfold-1h | reproduced (assumed) |
| fig3b-permanent-ssd-region-contracts | blocked, data_missing (depends on fig3c) |
| fig3d-permanent-ssd-half-baseline | reproduced, 0.492 (assumed, depends on where the ROI is placed) |
| fig4a-transient-fsd-reduced | not reproduced (assumed; the other ROI placement would reproduce it) |
| fig4b-transient-ssd-region-contracts | reproduced |
| fig4-reperfusion-fsd-recovers | not reproduced with the first post-release point; the second would reproduce it |
| fig4b-transient-ssd-falls-then-recovers | reproduced under the one-half reading (assumed; 5-h area ratio 0.100, right at the limit) |
| fig4d-transient-ssd-half-to-quarter | not reproduced (0.489 / 0.440) |
| fig4d-transient-above-baseline-late | reproduced (assumed) |

Totals: 9 reproduced, 1 partially reproduced, 3 not reproduced, 8 blocked.

**2. Dataset, assumptions and questions**

What the dandiset holds and what is wrong with it:
- **Contents:** it holds per-mouse contrast K(T) stacks and the authors' fitted maps (Beta, Rho, Tau, R). The oblique-illumination recordings, the phantom recording, the OCT maps and the code the paper promises are not there (major).
- **Mice:** there are three mice where the paper describes two, and nothing links them to the stroke models or the figures (major).
- **Transient time points:** in sub-003, three time points are all stored as 1.5 h, with no label for before or after release (major).
- Minor problems:
  - Time stamps say "seconds" but hold hours.
  - sub-002's contrast files lack the 0.5-h measurement that its fitting files have.
  - Maps of different time points are not aligned to each other (shifts up to 46 px).
  - The FSD fits use beta 0.6992, where the paper says 0.72.
  - All maps say "a.u."; Tau is in ms, and `R` is the coefficient of determination.
  - No pixel size is given.
- A refit of 25 pixels per mouse matches the deposited maps. It also shows that the SSD beta' is K² at 1 s per pixel.

Assumptions I made:
- **Mouse identity:** sub-003 is the transient mouse (male, 17 weeks, transient schedule) and sub-001 the permanent one. Its baseline mean tau_c1 matches the paper's 0.36 ms, and both its files hold the 30-min point. sub-002 is shown as a variant.
- **Core ROI:** the paper gives no position or size, so I placed it where 1/tau_c2 fell most in the first hour, with a 150-px main box. The placement where flow fell most, and 75/300-px boxes, are shown alongside.
- **Masks:** two vessel/parenchyma masks are drawn here.
- **Registration:** each time point is aligned to baseline by an integer shift.
- **Outside the core:** for fig4d-transient-above-baseline-late, "outside the core" is the window outside a 300-px box.
- **Figure 2 mouse:** taking sub-003 for fig2c-rho2-means is weak, because it was chosen as the only mouse that matches.

Questions for the paper's authors are recorded as two `methods_unavailable` findings: the ROI boxes, masks and which mouse is in each figure; and which post-release measurement is "1.5 h" and whether maps were registered. I asked no reader questions.

**3. Protocol points**
1. Mouse identity is not a method reading, and the protocol has no rule for choosing among candidate subjects. I treated it as an assumption, with variants shown.
2. Two kinds of readings could disagree: those the criterion lists (where any match counts) and my own ROI readings (where they must agree, or one is adopted). I kept these apart as the protocol says.
3. For blocked claims whose epi half could be tested, the fig1d criterion's partial rule ("holds for the epi fits only") could have been read as partially reproduced. I blocked those claims as data_missing and gave the epi numbers in the notes.
4. A claim that depends on a blocked one must be blocked, even when part of its criterion can run. I blocked fig3b-permanent-ssd-region-contracts and showed the area part for the record.
5. The seed rules do not apply, since no analysis uses random draws.

**4. Runtime and failures**
The full notebook takes about 3.3 minutes. The whole session took about 35 minutes, from 04:00 to 04:35 UTC.
- An empty `.claude/` directory, holding no files, appeared in `entries/liu-2025/`, likely created by the harness when I worked from that directory. My `rmdir` to remove it was denied because it needed approval. It holds no files, so git will not commit it, but it can be deleted by hand.
- One `sed` read of a tool-output file was also denied; I read the file with the Read tool instead.

Nothing else failed.

## End of run

57 turns, 33 minutes, $5.18 at API prices, result: success.
