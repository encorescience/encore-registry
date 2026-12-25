# zhu-2026 · author · run 51847961614

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls entries claims attempts paper; cat docs/protocol.md
```

```
<persisted-output>
Output too large (78.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f8272dc5-28bd-4517-a671-ae7c57c86599/tool-results/b2flppmzx.txt

Preview (first 2KB):
Fri Dec 25 21:27:22 UTC 2026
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
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/zhu-2026.yaml; ls -laR /tmp/dryad/7m0cfxq94/414567/ | head -80; wc paper/* 2>/dev/null; nproc; free -g
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc docs/protocol.md; head -c 29000 docs/protocol.md
```

**Agent calls Bash**

```bash
head -c 29500 claims/zhu-2026.yaml
```

```
# Claims for Zhu, Oh, Trepka, Chen & Moore, eLife, "Dependence of contextual modulation in macaque
# V1 on interlaminar signal flow", doi:10.7554/elife.103255.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record, as JATS text from Europe PMC (PMC12774416): main text, Methods,
# and the legends of Figures 1 to 5, Figure 1-figure supplement 1 and Figure 4-figure supplement 1.
# Not available to this run: Supplementary files 1 to 3 (tables: selective neurons per recording;
# CCG asymmetries per recording; the GLMs), of which the text gives only the titles, and any PDF or
# figure image. The main numbers of files 1 and 3 are printed in the Results. The numbers of file 2
# and of Figure 4-figure supplement 1 are not, so the claims on them carry no expected values.
#
# Code read. https://github.com/szhu-007/zhu_v1_interlaminar-signal-flow, commit
# 7df0a2a9703785e801fed8da69ae15ff22c68c6c. It holds bo_modulation_index.m (Figure 2E: histogram,
# sign test and depth plot of a stored index), analyze_ccgs.m, jitter.m, ccg_to_attributes_V1.m and
# get_significant_ccgs.m (CCGs, their jitter correction and selection), CCG_CRF_vs_nCRF.m (Figures 3D
# and 4) and CCG_asym_vs_bo.m (Figure 5, regressions and GLMs). It does not hold the code that
# computes the ownership index, its ANOVA, the CCG smoothing, the asymmetry, the pair indices, the
# orientation tuning, the choice of trials, or the values passed as `flag` (time window, jitter
# window, number of SDs). The figure scripts load these quantities ready made.
[... 485 more lines not kept]
```

```
819  8295 50016 docs/protocol.md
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
[... 443 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 claims/zhu-2026.yaml; ls -laR /tmp/dryad/7m0cfxq94/414567/ | head -50; ls -la paper; nproc; free -g; df -h /tmp
```

```
sign test at 0.05. Reproduced when none of the four has p <
    0.05 and the medians are within tolerance; partially reproduced when no test is significant but a
    median is outside tolerance; not reproduced when any test is significant.
- id: fig3d-asymmetry-pen1
  statement: In pen1 CCG asymmetries differ between CRF and nCRF stimulation in all four interlaminar
    combinations, each shifted during nCRF stimulation in favour of neurons in the FHi compartments
    (shifts of the median of -0.04, -0.051, -0.034 and -0.04).
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 3; Figure
    3D, bottom row
  quote: "In each case, the distribution of asymmetries during nCRF stimulation shifted to favor neurons in
    FHi laminar compartments, when compared to CRF stimulation (4C-2/3: CRF Asym = 0.036, nCRF Asym =
    –0.004, Δ =–0.04, p<10–6; 4A/B-2/3: CRF Asym = 0.046, nCRF Asym = –0.005, Δ =–0.051, p<10–11; 4C-5/6:
    CRF Asym = –0.010, nCRF Asym = –0.044, Δ =–0.034, p=0.0015; 4A/B-5/6: CRF Asym = 0.012, nCRF Asym =
    –0.028, Δ =–0.04, p<10–5; Wilcoxon rank-sum test)"
  statistics:
  - about: 4C-2/3, CRF against nCRF
    test: Wilcoxon rank-sum test
    p: 1.0e-6
    p_relation: "<"
  - about: 4A/B-2/3, CRF against nCRF
[... 416 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 docs/protocol.md; cat /tmp/dryad/7m0cfxq94/414567/README.md
```

**Agent calls Bash**

```bash
head -c 29900 paper/*.txt
```

Result: not kept, because it reads the paper's text.

```
** Quote the claim. The cells that show the
   result carry the tag `claim:<id>`.
   - Print the numbers the conclusion rests on; a figure alone is not enough.
   - Give the range of every plotted quantity, or say how many points fall
     outside the axes.
   - When cells or trials come from several animals, break the result down by
     animal, or by session when there is one subject.
   - When a threshold or criterion is a choice, show how the result changes
     with it. Give every number its null or reference where the conclusion
     compares it with chance.
   - Report how much was dropped: units, trials, features, and fits that
     failed, did not converge or had nothing to fit.
   - Quote a bound or an effect size for every variant you show, not only the
     main one.
   - End with a short conclusion beginning "**Result: ...**". Every sentence
     in it must be backed by a number printed above it. Analyses run outside
     the notebook, while preparing, may be mentioned as not run here, but
     never decide an outcome or supply a number in the record.
4. **Summary.** A table of all claims and outcomes, how the analysis differs
   from the paper's, and what was found about the dataset.
[... 397 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29900 paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/archives/dryad.md; cat docs/design.md | head -c 12000; ls entries/fouke-2025; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; cat papers/datasets/zhu-2026.yaml; ls papers/author-notes questions | grep -i zhu; wc attempts/fouke-2025-01.yaml entries/fouke-2025/*
```

```
# Dryad

- **Datasets.** A Dryad dataset, named by its DOI's suffix without the
  `dryad.` prefix: `10.5061/dryad.bvq83bkk9` is `DRYAD:bvq83bkk9`, in folders
  `dryad-bvq83bkk9` (Dryad DOIs ignore case). The registry's list,
  `targets/dryad.json`, is built from chosen DOIs by
  `tools/build_dryad_targets.py`, which reads each dataset's metadata, latest
  version and file list from the public API v2; for now it holds three datasets
  outside neuroscience, to test the pipeline on a general-purpose repository.
  The papers are the dataset's related works marked `primary_article` (and
  `preprint`); related works marked `software` are the paper's code, usually on
  Zenodo.
- **Versions.** The DOI always resolves to the latest version, and versions
  have no DOIs of their own. Each version has an id in the API
  (`/api/v2/versions/<id>`), which is `published_version` in the target list
  and pins it; a version's number (`versionNumber`) counts metadata edits as
  well as file changes, so it is not a pin. Record the version id under
  `dataset: version` and the DOI under `dataset: doi`, and give in the notebook
  header the digest of each file read that the file list gives: its SHA-256,
  or for an older file that Dryad lists with an MD5 only, its MD5.
[... 367 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58900 paper/*.txt | head -c 26000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 28000 attempts/fouke-2025-01.yaml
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
[... 441 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'])
for c in nb['cells'][:9]+nb['cells'][-3:]:
    print('=====',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:3500])
E
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
===== markdown {} 55a2264c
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

[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/look.py <<'E'
import scipy.io,glob,numpy as np
D='/tmp/dryad/7m0cfxq94/414567/'
for f in sorted(glob.glob(D+'*.mat')):
    print(f, open(f,'rb').read(120))
    try:
        m=scipy.io.loadmat(f,squeeze_me=False,struct_as_record=False)
        for k,v in m.items():
            if k[0]=='_':continue
            print(k,type(v),v.shape); s=v[0,0]
            for n in s._fieldnames:
                a=getattr(s,n); print('  ',n,a.shape,a.dtype, (np.nanmin(a),np.nanmax(a),np.isnan(a.astype(float)).sum()) if a.dtype.kind in'fiu' else a)
    except Exception as e: print(repr(e))
E
which uv; uv run --no-project --with scipy --with h5py --with pandas python -I $TMPDIR/look.py; grep -n "def \|sha256\|/tmp/dryad" tools/entry.py | head -80
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Downloading h5py (5.2MiB)
Downloading scipy (33.7MiB)
Downloading numpy (15.0MiB)
Downloading pandas (11.4MiB)
 Downloaded h5py
 Downloaded pandas
 Downloaded numpy
 Downloaded scipy
Installed 6 packages in 39ms
/tmp/dryad/7m0cfxq94/414567/data_BO_session1.mat b'MATLAB 7.3 MAT-file, Platform: MACI64, Created on: Wed Dec  3 14:30:49 2025 HDF5 schema 1.00 .                      \x00\x00\x00\x00'
NotImplementedError('Please use HDF reader for matlab v7.3 files, e.g. h5py')
/tmp/dryad/7m0cfxq94/414567/data_BO_session2.mat b'MATLAB 7.3 MAT-file, Platform: MACI64, Created on: Wed Dec  3 14:32:12 2025 HDF5 schema 1.00 .                      \x00\x00\x00\x00'
NotImplementedError('Please use HDF reader for matlab v7.3 files, e.g. h5py')
/tmp/dryad/7m0cfxq94/414567/data_BO_session3.mat b'MATLAB 7.3 MAT-file, Platform: MACI64, Created on: Wed Dec  3 14:32:55 2025 HDF5 schema 1.00 .                      \x00\x00\x00\x00'
NotImplementedError('Please use HDF reader for matlab v7.3 files, e.g. h5py')
/tmp/dryad/7m0cfxq94/414567/data_BO_session4.mat b'MATLAB 7.3 MAT-file, Platform: MACI64, Created on: Wed Dec  3 14:33:33 2025 HDF5 schema 1.00 .                      \x00\x00\x00\x00'
NotImplementedError('Please use HDF reader for matlab v7.3 files, e.g. h5py')
/tmp/dryad/7m0cfxq94/414567/data_ccg_CRF.mat b'MATLAB 7.3 MAT-file, Platform: MACI64, Created on: Wed Dec  3 14:19:42 2025 HDF5 schema 1.00 .                      \x00\x00\x00\x00'
NotImplementedError('Please use HDF reader for matlab v7.3 files, e.g. h5py')
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/look.py <<'E'
import h5py,glob,numpy as np
D='/tmp/dryad/7m0cfxq94/414567/'
for f in sorted(glob.glob(D+'*.mat')):
    print('##',f)
    with h5py.File(f,'r') as h:
        print(list(h.keys()))
        def v(n,o):
            if isinstance(o,h5py.Dataset):
                if o.size<5e7 and o.dtype.kind in 'fiu':
                    a=o[()]; fl=a.astype(float) if a.size<5e6 else a[:5].astype(float)
                    print(n,o.shape,o.dtype,dict(o.attrs).get('MATLAB_class'),'min',np.nanmin(fl),'max',np.nanmax(fl),'nan',np.isnan(fl).sum(), np.unique(fl)[:12] if len(np.unique(fl))<30 else '')
                else: print(n,o.shape,o.dtype)
            else: print(n,'group')
        h.visititems(v)
E
uv run --no-project --with scipy --with h5py --with pandas python -I $TMPDIR/look.py; curl -s https://datadryad.org/api/v2/versions/414567/files | head -c 6000; echo; curl -s "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.7m0cfxq94/versions" | head -c 6000
```

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p code && cd code && git clone -q https://github.com/szhu-007/zhu_v1_interlaminar-signal-flow r; cd r && git checkout -q 7df0a2a9703785e801fed8da69ae15ff22c68c6c; ls -la; wc *; cat bo_modulation_index.m CCG_CRF_vs_nCRF.m CCG_asym_vs_bo.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; for f in analyze_ccgs.m jitter.m ccg_to_attributes_V1.m get_significant_ccgs.m; do echo "### $f"; cat $(find . -name $f); done
```

**Agent calls Bash**

```bash
cd  sed -n 182,506p tools/entry.py; ls schemas; ls -d entries/dryad* 2>/dev/null; grep -l "dryad:" entries/*/entry.yaml | head
```

Result: the fetched text is not kept.

```
Exit code 3
total 68
drwxr-xr-x 7 runner runner  4096 Dec 25 21:27 .
drwxr-xr-x 3 runner runner  4096 Dec 25 21:27 ..
drwxr-xr-x 7 runner runner  4096 Dec 25 21:27 .git
drwxr-xr-x 2 runner runner  4096 Dec 25 21:27 Figure 2
drwxr-xr-x 3 runner runner  4096 Dec 25 21:27 Figure 3
drwxr-xr-x 2 runner runner  4096 Dec 25 21:27 Figure 4
drwxr-xr-x 2 runner runner  4096 Dec 25 21:27 Figure 5
-rw-r--r-- 1 runner runner 35149 Dec 25 21:27 LICENSE
-rw-r--r-- 1 runner runner   909 Dec 25 21:27 README.md
      0       0       0 Figure 2
wc: 'Figure 2': Is a directory
      0       0       0 Figure 3
wc: 'Figure 3': Is a directory
      0       0       0 Figure 4
wc: 'Figure 4': Is a directory
      0       0       0 Figure 5
wc: 'Figure 5': Is a directory
    674    5644   35149 LICENSE
[... 5 more lines not kept]
```

```
Exit code 3
### analyze_ccgs.m
cat: ./Figure: No such file or directory
cat: 3/CCG: No such file or directory
cat: calculation/analyze_ccgs.m: No such file or directory
### jitter.m
cat: ./Figure: No such file or directory
cat: 3/CCG: No such file or directory
cat: calculation/jitter.m: No such file or directory
### ccg_to_attributes_V1.m
cat: ./Figure: No such file or directory
cat: 3/CCG: No such file or directory
cat: calculation/ccg_to_attributes_V1.m: No such file or directory
### get_significant_ccgs.m
cat: ./Figure: No such file or directory
cat: 3/CCG: No such file or directory
cat: calculation/get_significant_ccgs.m: No such file or directory
```

```
def check(entry_dir: Path) -> Report:
    report = Report()
    rel = entry_dir.relative_to(ROOT)
    entry = validate(report, entry_dir / "entry.yaml", "entry")
    if entry is None:
        return report
    if entry.get("name") != entry_dir.name:
        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")

    listed = [n["path"] for n in entry.get("notebooks", [])]
    present = sorted(p.name for p in entry_dir.glob("*.ipynb"))
    for name in sorted(set(present) - set(listed)):
        report.error(rel / name, "notebook is not listed in entry.yaml")
    for name in sorted(set(listed) - set(present)):
        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
    helpers = entry.get("helpers", [])
    for name in helpers:
        if not (entry_dir / name).is_file():
            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")

[... 321 more lines not kept]
```

**Agent**

The files are MATLAB 7.3: per-neuron spikes and indices for nCRF stimulation, plus stored CCGs of significant pairs. Next I'm checking the remaining structure and the paper's code.

**Agent calls Bash**

```bash
cat > $TMPDIR/look2.py <<'E'
import h5py,glob,numpy as np
D='/tmp/dryad/7m0cfxq94/414567/'
def s(h,o):
    a=o[()]
    if o.dtype==object:
        return [''.join(map(chr,h[r][()].ravel())) if h[r].dtype.kind=='u' else h[r][()] for r in a.ravel()]
    return a
for f in sorted(glob.glob(D+'*.mat')):
    print('##',f.split('/')[-1])
    with h5py.File(f,'r') as h:
        for k in h:
            if k[0]=='#':continue
            for n,o in h[k].items():
                if isinstance(o,h5py.Group): print(n,'group',list(o)[:10]);continue
                a=s(h,o)
                if o.dtype==object: print(n,o.shape,str(a[:8])[:1200]); continue
                if n=='spiketrain': print(n,o.shape,np.unique(a[:,::50])[:8],'chunks',o.chunks,'sum',a.sum()); continue
                u=np.unique(a)
                print(n,o.shape,o.dtype,'min',np.nanmin(a),'max',np.nanmax(a),'nan',np.isnan(a).sum(),u if len(u)<12 else '')
E
uv run --no-project --with h5py python -I $TMPDIR/look2.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; find . -name "*.m" -not -path './.git/*'; cat README.md; cat "Figure 2"/*.m "Figure 4"/*.m "Figure 5"/*.m; find . -name "*.m" -path "*Figure 3*" -print0 | while IFS= read -r -d '' f; do echo "### $f"; cat "$f"; done
```

**Agent calls Bash**

```bash
cd  curl -s https://datadryad.org/api/v2/versions/414567/files | python3 -c "
import json,sys
for f in json.load(sys.stdin)['_embedded']['stash:files']: print(f['path'],f['size'],f.get('digestType'),f.get('digest'))"; curl -s "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.7m0cfxq94/versions" | python3 -c "
import json,sys
for v in json.load(sys.stdin)['_embedded']['stash:versions']: print({k:v.get(k) for k in ('id','versionNumber','versionStatus','curationStatus','publicationDate','lastModificationDate','versionChanges','changedFields','title')},v.get('_links',{}).get('self'))"; cat entries/lenz-2023/entry.yaml; ls entries/lenz-2023; head -60 entries/lenz-2023/*.py; ls questions | head -3; grep -n "LOCAL_PATH\s*=\|MAX_LITERAL" -A4 tools/entry.py
```

```
Installed 2 packages in 23ms
## data_BO_session1.mat
BO_index (1, 142) float64 min -0.42857142857142844 max 0.7 nan 0 
LC_index (1, 142) float64 min -0.5833333333333335 max 0.9444444444444444 nan 0 
cluster_depth (1, 142) float64 min -1136.1334375894974 max 1185.1624550117344 nan 0 
cluster_layerID (1, 142) float64 min 1.0 max 5.0 nan 0 [1. 2. 3. 4. 5.]
cluster_layerID_label (1, 1) ['1= Layers 5/6, 2= Layer 4C, 3= Layers 4A/B, 4= Layers 2/3, 5= white matter']
layer_depth (1, 5) float64 min -1170.0 max 640.0 nan 0 [-1170.  -700.     0.   310.   640.]
p_anova (3, 142) float64 min 2.3247394328996057e-16 max 1.0 nan 3 
p_anova_label (1, 1) ['N_cluster by 3 factors (Side, LC, Interaction)']
psth_label (1, 1) ['Count spikes from -0.3 to 0.5s with a 0.001s bin size']
psth_size (1, 1) float64 min 0.001 max 0.001 nan 0 [0.001]
psth_window (2, 1) float64 min -0.3 max 0.5 nan 0 [-0.3  0.5]
spiketrain (142, 800, 640) [0. 1. 2.] chunks (142, 1, 106) sum 70517.0
spiketrain_label (1, 1) ['N_trials * N_time bins * N_neurons']
trial_condition_ID (4, 640) float64 min 1.0 max 4.0 nan 0 [1. 2. 3. 4.]
trial_condition_ID_label (1, 1) ['N_trials * 4 factors, Column 1= Side, Column 2= Local Contrast, Column3= Orientation, Column4= Size (4 deg is 1, 8 deg is 2)']
## data_BO_session2.mat
BO_index (1, 179) float64 min -0.65 max 0.692307692307692 nan 0 
LC_index (1, 179) float64 min -0.8289473684210528 max 0.8333333333333334 nan 0 
[... 65 more lines not kept]
```

```
./Figure 2/bo_modulation_index.m
./Figure 3/CCG calculation/analyze_ccgs.m
./Figure 3/CCG calculation/ccg_to_attributes_V1.m
./Figure 3/CCG calculation/jitter.m
./Figure 3/CCG calculation/get_significant_ccgs.m
./Figure 4/CCG_CRF_vs_nCRF.m
./Figure 5/CCG_asym_vs_bo.m
# Zhu_V1_interlaminar-signal-flow
This repository contains the custom analysis functions supporting Zhu, Oh, Trepka, Chen & Moore, 2024 https://doi.org/10.7554/eLife.103255.

./Figure 2/bo_modulation_index.m plot boder ownership modulation index, for each recording session, the histogram and scatter plot of individual neuron against its recorded cortical depth.

./Figure 3/CCG calculation is the function used to compute the firing-rate normalized and jitter corrected CCGs for each neuronal pair in each recording session, during CRF(grating,ori) and nCRF (border ownership) stimulation conditions. 

./Figure 4/CCG_CRF_vs_nCRF.m is the key comparison used in Figure 3D and Figure 4, to compare the interlaminar CCG asymmetry shift between CRF and nCRF stimulation conditions.

./Figure 5/CCG_asym_vs_bo.m is used in Figure 5, to demonstrate the dependence of nCRF modulation on interlaminar signal flow.
clear all
close all
clc
[... 388 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/e1.py <<'E'
import h5py,numpy as np,pandas as pd
D='/tmp/dryad/7m0cfxq94/414567/'
def dec(h,o): return np.array([''.join(map(chr,h[r][()].ravel())) for r in o[()].ravel()])
pd.set_option('display.width',220)
for f in ('CRF','nCRF'):
    with h5py.File(D+f'data_ccg_{f}.mat') as h:
        g=h[[k for k in h if k[0]!='#'][0]]
        d=pd.DataFrame({k:(dec(h,g[k]) if g[k].dtype==object else g[k][()].ravel()) for k in g if g[k].shape[0]==1})
        c=g['CCG'][()].T.astype(float); s=g['CCG_smoothed'][()].T.astype(float)
    print(f,pd.crosstab(d.id_session,[d.first_ref_neuron_layer,d.second_tgt_neuron_layer]))
    lag=np.arange(-100,101)
    ker=np.array([.05,.25,.4,.25,.05]); ss=np.apply_along_axis(lambda x:np.convolve(x,ker,'same'),1,c)
    print('smooth diff',abs(ss-s)[:,2:-2].max(),abs(ss-s).max())
    asym=s[:,100:114].sum(1)-s[:,87:101].sum(1)
    print('asym +',abs(asym-d.Asymmetry).max(),' flipped',abs(asym+d.Asymmetry).max())
    pk=s.argmax(1)-100; print('peaklag + match',(pk==d.PeakLag).mean(),(pk==-d.PeakLag).mean(), abs(s.max(1)-d.Peak).max())
    fl=np.abs(lag)>=50; z=(d.Peak-s[:,fl].mean(1))/s[:,fl].std(1,ddof=1); z=np.array(z)
    print('z min',z.min(),(z>7).mean(),(z>10).mean(), 'code flank',)
    fl2=np.r_[0:50,150:201]; z2=(d.Peak-s[:,fl2].mean(1))/s[:,fl2].std(1,ddof=1); print('zmin code',z2.min())
    print('dups CCG',len(c)-len(np.unique(c,axis=0)), 'dup asym',d.duplicated(['Asymmetry','Peak']).sum())
    print(d.groupby(['id_session','first_ref_neuron_layer','second_tgt_neuron_layer'])[['PeakLag','Asymmetry']].median().unstack(0))
    print(d.groupby(['first_ref_neuron_layer','second_tgt_neuron_layer'])[['PeakLag','Asymmetry']].median())
for s in range(1,5):
    with h5py.File(D+f'data_BO_session{s}.mat') as h:
        g=h['data_BO']; sp=g['spiketrain'][()]; T=g['trial_condition_ID'][()].T.astype(int); p=g['p_anova'][()].T; bo=g['BO_index'][()].ravel(); lc=g['LC_index'][()].ravel(); L=g['cluster_layerID'][()].ravel(); dep=g['cluster_depth'][()].ravel(); ld=g['layer_depth'][()].ravel()
    print('\nSESSION',s,pd.DataFrame(T).groupby([3,2,1,0]).size().unique(),'nan p',np.where(np.isnan(p).any(1))[0], 'layers',np.unique(L,return_counts=True))
    print('sig',(p[:,0]<.05).sum(),(p[:,0]<.05).mean(),'median',np.median(bo), 'LCdep',((p[:,0]<.05)&(p[:,1]<.05)).sum(), 'int',((p[:,0]<.05)&(p[:,2]<.05)).sum())
    print('layer depth ranges',[(l,dep[L==l].min(),dep[L==l].max()) for l in np.unique(L)],ld)
    print('depth order monotone',(np.diff(dep)>=0).all(),(np.diff(dep)<=0).all())
    for w0,w1 in ((350,800),(350,799),(351,800),(300,800)):
        r=sp[:,w0:w1].sum(1).astype(float).T
        for size in (1,2):
            m=np.array([[[r[(T[:,0]==a)&(T[:,1]==b)&(T[:,2]==o)&(T[:,3]==size)].mean(0) for o in (1,2,3,4)] for b in (1,2)] for a in (1,2)]) # side,lc,ori,n
            rm=m.max((0,1,2)); 
            for o in range(4):
                b=(m[0,:,o].mean(0)-m[1,:,o].mean(0))/rm; l=(m[:,0,o].mean(0)-m[:,1,o].mean(0))/rm
                print(w0,w1,'size',size,'ori',o+1,'BO maxdiff %.3g'%np.nanmax(abs(b-bo)),'r %.3f'%np.corrcoef(b,bo)[0,1],'LC %.3g'%np.nanmax(abs(l-lc)),'popmean %.3f'%m[:,:,o].mean())
E
uv run --no-project --with h5py --with pandas python -I $TMPDIR/w/e1.py
```

```
Installed 5 packages in 34ms
CRF first_ref_neuron_layer   4AB        4C     
second_tgt_neuron_layer   23   56   23   56
id_session                                 
1.0                      248   97   59   30
2.0                      424  221   94   81
3.0                      300  320  147  132
4.0                        0  200    0  220
smooth diff 4.6566128730773926e-09 4.6566128730773926e-09
asym + 5.606852937489748e-08  flipped 0.8454167183372192
peaklag + match 1.0 0.17567042363000387 0.0
z min 7.002319153923501 1.0 0.518460940536339 code flank
zmin code 6.967581255053752
dups CCG 0 dup asym 0
                                               PeakLag  ...          
id_session                                         1.0  ...       4.0
first_ref_neuron_layer second_tgt_neuron_layer          ...          
4AB                    23                          2.0  ...       NaN
                       56                         -0.0  ... -0.029854
4C                     23                          2.0  ...       NaN
[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e2.py <<'E'
import h5py,numpy as np,pandas as pd,itertools
from scipy import stats
D='/tmp/dryad/7m0cfxq94/414567/'
def dec(h,o): return np.array([''.join(map(chr,h[r][()].ravel())) for r in o[()].ravel()])
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
def an(y,a,b): # balanced; y trials x n
    N=len(y); g=y.mean(0); c=np.array([[y[(a==i)&(b==j)].mean(0) for j in(1,2)] for i in(1,2)]); n=N/4
    sse=sum(((y[(a==i)&(b==j)]-c[i-1,j-1])**2).sum(0) for i in(1,2) for j in(1,2))
    A=2*n*((c.mean(1)-g)**2).sum(0);B=2*n*((c.mean(0)-g)**2).sum(0);I=n*((c-g)**2).sum((0,1))-A-B
    with np.errstate(all='ignore'): return np.array([stats.f.sf(x/(sse/(N-4)),1,N-4) for x in(A,B,I)]).T
S={}
for s in range(1,5):
    with h5py.File(D+f'data_BO_session{s}.mat') as h:
        g=h['data_BO']; S[s]=dict(sp=g['spiketrain'][()].transpose(2,1,0),T=g['trial_condition_ID'][()].T.astype(int),p=g['p_anova'][()].T,bo=g['BO_index'][()].ravel(),lc=g['LC_index'][()].ravel(),L=g['cluster_layerID'][()].ravel().astype(int),d=g['cluster_depth'][()].ravel())
best={1:1,2:2,3:1,4:4}
for s,q in S.items():
    r=q['sp'][:,350:800].sum(1).astype(float)/.45; T=q['T']
    print('S',s,'bins with >1:',(q['sp']>1).sum(),'of',q['sp'].sum())
    pop=[]
    for o in range(1,5):
        k=(T[:,2]==o)&(T[:,3]==2); p=an(r[k],T[k,0],T[k,1])
        pre=r[k].mean(0); pop.append(pre)
        m=np.array([[[r[(T[:,0]==a)&(T[:,1]==b)&(T[:,2]==oo)&(T[:,3]==2)].mean(0) for oo in (1,2,3,4)] for b in (1,2)] for a in (1,2)]); rm=m.max((0,1,2))
        with np.errstate(all='ignore'): bi=(m[0,:,o-1].mean(0)-m[1,:,o-1].mean(0))/rm
        nz=bi[bi!=0]; 
        print(' ori',o,'sig',(p[:,0]<.05).sum(),'median BO %.3f'%np.nanmedian(bi),'sign p %.2g'%stats.binomtest(int((nz>0).sum()),len(nz)).pvalue,'pop rate %.2f'%pre.mean(), 'pmaxdiff',np.nanmax(abs(p-q['p'])), 'maxcond pop',m[:,:,o-1].mean(-1).max())
    pop=np.array(pop); print(' n preferring each ori (mean)',np.bincount(pop.argmax(0),minlength=4),'(max cond)',np.bincount(m.max((0,1)).argmax(0),minlength=4),'norm mean',(pop/ (rm+1e-9)).mean(1).round(3))
    psth=q['sp'].mean((0,2))*1000; print(' psth 50ms bins',psth.reshape(16,50).mean(1).round(2))
    pre=q['sp'][:,0:300].sum(1)/.3; post=q['sp'][:,300:800].sum(1)/.5; t=stats.ttest_rel(post,pre); print(' responsive p<.01 & up',((t.pvalue<.01)&(t.statistic>0)).sum(),'p<.01',(t.pvalue<.01).sum(),'of',len(q['bo']), 'big only', (lambda u:((u.pvalue<.01)&(u.statistic>0)).sum())(stats.ttest_rel(post[T[:,3]==2],pre[T[:,3]==2])), 'median rate',np.median(r.mean(0)))
    x=(q['sp']>0).transpose(2,0,1).reshape(len(q['bo']),-1).astype(np.float32); C=x@x.T; n=np.diag(C); F=C/np.minimum.outer(n,n); np.fill_diagonal(F,0); i,j=np.where(np.triu(F)>.2); print(' dup-ish',[(a,b,round(float(F[a,b]),2),int(n[a]),int(n[b])) for a,b in zip(i,j)][:10],'max',F.max())
    for size in (2,None):
        for name,(w0,w1) in {'.25-.5':(550,800),'.05-.5':(350,800)}.items():
            k=T[:,3]==2 if size else np.ones(len(T),bool); rr=q['sp'][k][:,w0:w1].astype(bool).sum(1).mean(0)/((w1-w0)/1000); gm=np.sqrt(np.outer(rr,rr))[np.triu_indices(len(rr),1)]; print(' pairs gm>.5',size,name,(gm>.5).sum(),'of',len(gm))
P=np.vstack([q['p'] for q in S.values()]); L=np.concatenate([q['L'] for q in S.values()]); sig=P[:,0]<.05
print(pd.DataFrame(dict(L=L,sig=sig,dep=sig&(P[:,1]<.05),ind=sig&~(P[:,1]<.05),inter=sig&(P[:,2]<.05))).groupby('L').agg(['sum','size']))
print(sig.sum(),(sig&(P[:,1]<.05)).sum(),(sig&(P[:,2]<.05)).sum())
E
cat > $TMPDIR/w/e3.py <<'E'
exec(open(__import__('sys').argv[1]).read().split("best=")[0])
import statsmodels.formula.api as smf
C={}
for f in ('CRF','nCRF'):
    with h5py.File(D+f'data_ccg_{f}.mat') as h:
        g=h[[k for k in h if k[0]!='#'][0]]
        d=pd.DataFrame({k:(dec(h,g[k]) if g[k].dtype==object else g[k][()].ravel().astype(float)) for k in g if g[k].shape[0]==1})
        d['c']=list(g['CCG'][()].T.astype(float)); d['s']=list(g['CCG_smoothed'][()].T.astype(float))
    d=d.rename(columns={'first_ref_neuron_layer':'j','second_tgt_neuron_layer':'k','id_session':'pen'}); d['combo']=d.j+'-'+d.k
    s=np.stack(d.s); fl=abs(np.arange(-100,101))>=50; d['z']=(d.Peak-s[:,fl].mean(1))/s[:,fl].std(1,ddof=1); C[f]=d
combos=['4C-23','4AB-23','4C-56','4AB-56']
def st(x):
    x=x[x!=0]; return stats.binomtest(int((x>0).sum()),len(x)).pvalue if len(x) else np.nan
def cmp(a,b,v,lab):
    print(lab)
    for c in combos:
        x,y=a[a.combo==c][v],b[b.combo==c][v]
        if len(x)==0 or len(y)==0: print('  ',c,'none',len(x),len(y));continue
        u=stats.mannwhitneyu(x,y,method='asymptotic'); r=stats.rankdata(np.r_[x,y]); print('  ',c,len(x),len(y),'med %.4f %.4f'%(x.median(),y.median()),'p %.3g'%u.pvalue,'meanrank %.1f %.1f'%(r[:len(x)].mean(),r[len(x):].mean()),'mean %.3f %.3f'%(x.mean(),y.mean()),'sign p %.3g %.3g'%(st(x),st(y)))
a,b=C['CRF'],C['nCRF']
for v in('PeakLag','Asymmetry'):
    for p in (1,2,3,4,None): cmp(a if p is None else a[a.pen==p],b if p is None else b[b.pen==p],v,f'{v} pen {p}')
    cmp(a[a.z>10],b[b.z>10],v,f'{v} 10SD all')
for p in (1,2,3,4):
    x,y=a[a.pen==p].Asymmetry,b[b.pen==p].Asymmetry; print('pooled combos pen',p,x.median(),y.median(),stats.mannwhitneyu(x,y).pvalue)
for m in('MI_BO','MI_LC'):
    for p in (None,1,2,3,4):
        q=b if p is None else b[b.pen==p]; r=stats.linregress(q.Asymmetry,q[m]); print(m,p,len(q),'slope %.4f p %.3g r2 %.3f'%(r.slope,r.pvalue,r.rvalue**2))
    f=smf.ols(f'{m} ~ Asymmetry + C(combo)+C(pen)',b).fit(); print(f.params['Asymmetry'],f.pvalues['Asymmetry'],f.rsquared,f.rsquared_adj,f.nobs)
print('zero MI',(b.MI_BO==0).sum())
# pair id
code={'56':1,'4C':2,'4AB':3,'23':4}
tot={}
ids=[]
for i,r in b.iterrows():
    q=S[int(r.pen)]; J=np.where(q['L']==code[r.j])[0]; K=np.where(q['L']==code[r.k])[0]
    e=abs(np.sqrt(abs(np.outer(q['bo'][J],q['bo'][K])))-r.MI_BO)+abs(np.sqrt(abs(np.outer(q['lc'][J],q['lc'][K])))-r.MI_LC)
    w=np.argwhere(e<1e-9); ids.append([(J[x],K[y]) for x,y in w]); 
n=np.array([len(x) for x in ids]); print('matches per pair',np.bincount(n))
b['ids']=ids
# ccg from spikes .25-.5
import collections
def ccg(x,y,ml=100):
    x=x.astype(float);y=y.astype(float);N=x.shape[1];l=25
    def jit(u):
        ps=u.mean(0); B=u.reshape(len(u),N//l,l).sum(2); pj=ps.reshape(N//l,l).sum(1); pj[pj==0]=1e-9
        return np.repeat(B/pj,l,1)*ps
    xj,yj=jit(x),jit(y); out=[]
    for t in range(-ml,ml+1):
        a_,b_=(slice(0,N-t),slice(t,N)) if t>=0 else (slice(-t,N),slice(0,N+t))
        q=lambda u,v:(u[:,a_]*v[:,b_]).sum()/np.sqrt(u[:,a_].sum()*v[:,b_].sum()) if u[:,a_].sum()*v[:,b_].sum()>0 else 0
        out.append(q(x,y)-q(xj,yj))
    return np.array(out)
for p in (1,2,3,4):
    u=b[(b.pen==p)&(n==1)]; u=u.sort_values('Peak',ascending=False).iloc[:25]; q=S[p]
    res=[]
    for sel in ('8','all'):
        k=(q['T'][:,3]==2) if sel=='8' else slice(None); sp=q['sp'][k][:,550:800]>0
        cc=[ccg(sp[:,:,r.ids[0][0]],sp[:,:,r.ids[0][1]]) for _,r in u.iterrows()]
        w=slice(80,121); f=[np.corrcoef(x[w],np.array(r.c)[w])[0,1] for x,(_,r) in zip(cc,u.iterrows())]; g=[np.corrcoef(x[::-1][w],np.array(r.c)[w])[0,1] for x,(_,r) in zip(cc,u.iterrows())]
        nn=lambda x:x[86:115].mean()
        print('pen',p,sel,'corr as labelled %.3f reversed %.3f'%(np.nanmedian(f),np.nanmedian(g)),'n better',sum(np.array(f)>np.array(g)))
E
P="uv run --no-project --with h5py --with pandas --with scipy --with statsmodels python -I"
$P $TMPDIR/w/e2.py; time $P $TMPDIR/w/e3.py $TMPDIR/w/e2.py
```

```
Exit code 1
Downloading statsmodels (11.5MiB)
 Downloaded statsmodels
Installed 14 packages in 69ms
S 1 bins with >1: 941 of 70517.0
 ori 1 sig 40 median BO 0.137 sign p 1.1e-13 pop rate 1.49 pmaxdiff 6.711622502209025e-08 maxcond pop 2.5899843505477302
 ori 2 sig 29 median BO 0.107 sign p 1.9e-08 pop rate 1.88 pmaxdiff 0.9988546173117011 maxcond pop 2.683098591549296
 ori 3 sig 13 median BO 0.027 sign p 0.027 pop rate 1.26 pmaxdiff 0.9993375932292954 maxcond pop 1.57433489827856
 ori 4 sig 13 median BO 0.000 sign p 0.93 pop rate 1.00 pmaxdiff 0.999972952907749 maxcond pop 1.5876369327073554
 n preferring each ori (mean) [58 61 15  8] (max cond) [56 55 17 14] norm mean [0.357 0.385 0.277 0.226]
 psth 50ms bins [0.56 0.26 0.18 0.2  0.16 0.17 0.19 0.22 4.94 3.88 1.49 0.88 0.59 0.65
 0.65 0.51]
 responsive p<.01 & up 139 p<.01 139 of 142 big only 130 median rate 0.7864583333333333
 dup-ish [(np.int64(40), np.int64(46), 0.21, 80, 379), (np.int64(41), np.int64(113), 0.22, 51, 2519), (np.int64(76), np.int64(77), 0.79, 967, 199), (np.int64(80), np.int64(86), 0.27, 1571, 60), (np.int64(86), np.int64(93), 0.22, 60, 1823), (np.int64(89), np.int64(91), 0.95, 386, 576), (np.int64(93), np.int64(96), 0.28, 1823, 67), (np.int64(95), np.int64(102), 0.2, 59, 2161), (np.int64(96), np.int64(102), 0.3, 67, 2161), (np.int64(98), np.int64(102), 0.26, 464, 2161)] max 0.94559586
 pairs gm>.5 2 .25-.5 1787 of 10011
 pairs gm>.5 2 .05-.5 6974 of 10011
 pairs gm>.5 None .25-.5 2476 of 10011
 pairs gm>.5 None .05-.5 7449 of 10011
S 2 bins with >1: 2685 of 199927.0
 ori 1 sig 42 median BO -0.013 sign p 0.71 pop rate 2.53 pmaxdiff 0.9950010201736047 maxcond pop 3.463066418373681
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/\bC={}/CC={}/; s/C\[f\]=d$/CC[f]=d/; s/a,b=C\[/a,b=CC[/; s/,C\[.nCRF.\]/,CC["nCRF"]/' e3.py; grep -n "CC" e3.py
cat > e4.py <<'E'
exec(open(__import__('sys').argv[1]).read().split("best=")[0])
for s,q in S.items():
    x=(q['sp']>0).transpose(2,0,1).reshape(len(q['bo']),-1).astype(np.float32); C=x@x.T; n=np.diag(C).copy(); T=x.shape[1]
    F=C/np.minimum.outer(n,n); np.fill_diagonal(F,0)
    y=x.reshape(len(n),-1,800); 
    for i,j in zip(*np.where(np.triu(F)>.35)):
        lags=[float((y[i][:,max(0,-l):800-max(0,l)]*y[j][:,max(0,l):800-max(0,-l)]).sum()/min(n[i],n[j])) for l in range(-3,4)]
        # chance: trial shift within condition
        sh=(y[i]*np.roll(y[j],1,0)).sum()/min(n[i],n[j])
        print(s,i,j,'frac %.2f'%F[i,j],'spk',n[i],n[j],'depth %.1f %.1f'%(q['d'][i],q['d'][j]),'L',q['L'][i],q['L'][j],'lags',np.round(lags,2),'shift',round(float(sh),3),'BO',q['bo'][[i,j]].round(3),'LC',q['lc'][[i,j]].round(3))
E
P="uv run --no-project --with h5py --with pandas --with scipy --with statsmodels python -I"
$P e4.py e2.py; $P e2.py | tail -22; $P e3.py e2.py > e3.out 2>&1; head -c 9000 e3.out; echo; echo -----; tail -30 e3.out
```

```
3:CC={}
8:        d['c']=list(g['CCG'][()].T.astype(float)); d['s']=list(g['CCG_smoothed'][()].T.astype(float))
10:    s=np.stack(d.s); fl=abs(np.arange(-100,101))>=50; d['z']=(d.Peak-s[:,fl].mean(1))/s[:,fl].std(1,ddof=1); CC[f]=d
20:a,b=CC['CRF'],CC["nCRF"]
1 76 77 frac 0.79 spk 967.0 199.0 depth 177.1 186.0 L 2 2 lags [0.   0.   0.   0.79 0.16 0.   0.  ] shift 0.005 BO [0.137 0.   ] LC [0.627 0.267]
1 89 91 frac 0.95 spk 386.0 576.0 depth 274.3 289.8 L 2 2 lags [0.04 0.06 0.01 0.95 0.04 0.08 0.04] shift 0.005 BO [0.181 0.148] LC [0.042 0.049]
1 113 114 frac 0.64 spk 2519.0 88.0 depth 673.5 678.5 L 4 4 lags [0.1  0.09 0.24 0.64 0.11 0.08 0.11] shift 0.011 BO [ 0.257 -0.026] LC [ 0.62  -0.132]
1 118 119 frac 0.41 spk 134.0 90.0 depth 804.0 812.1 L 4 4 lags [0.01 0.   0.   0.41 0.01 0.   0.01] shift 0.0 BO [0.292 0.5  ] LC [0.375 0.389]
1 127 134 frac 0.36 spk 340.0 1614.0 depth 904.1 987.1 L 4 4 lags [0.11 0.11 0.12 0.36 0.2  0.11 0.11] shift 0.006 BO [0.35  0.342] LC [ 0.383 -0.013]
2 25 27 frac 0.36 spk 821.0 4150.0 depth -359.6 -307.7 L 1 1 lags [0.1  0.12 0.12 0.36 0.15 0.1  0.1 ] shift 0.019 BO [0.3   0.106] LC [-0.033 -0.142]
2 85 92 frac 0.48 spk 341.0 115.0 depth 284.9 325.0 L 2 3 lags [0.03 0.   0.01 0.48 0.01 0.03 0.01] shift 0.009 BO [-0.024 -0.286] LC [0.738 0.429]
3 35 38 frac 0.40 spk 2043.0 82.0 depth 321.3 283.0 L 3 3 lags [0.13 0.18 0.34 0.4  0.43 0.29 0.29] shift 0.049 BO [-0.292 -0.625] LC [0.509 0.375]
3 95 104 frac 0.39 spk 113.0 59.0 depth 34.7 -20.6 L 2 1 lags [0.   0.   0.   0.39 0.07 0.   0.  ] shift 0.0 BO [-0.167 -0.25 ] LC [-0.    0.25]
3 100 110 frac 0.77 spk 149.0 231.0 depth 3.8 -75.8 L 2 1 lags [0.   0.01 0.05 0.77 0.   0.   0.01] shift 0.0 BO [-0.333 -0.409] LC [0.167 0.5  ]
3 100 125 frac 0.58 spk 149.0 188.0 depth 3.8 -147.8 L 2 1 lags [0.   0.01 0.1  0.58 0.   0.   0.01] shift 0.0 BO [-0.333 -0.409] LC [0.167 0.5  ]
3 105 116 frac 0.65 spk 77.0 172.0 depth -23.0 -101.2 L 1 1 lags [0.01 0.01 0.01 0.65 0.   0.01 0.03] shift 0.013 B
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w
cat > e5.py <<'E'
exec(open(__import__('sys').argv[1]).read().split("best=")[0])
import diptest
best={1:1,2:2,3:1,4:4}
rows=[]
for s,q in S.items():
    T=q['T'];r=q['sp'][:,350:800].sum(1)/.45; o=best[s]
    c=np.array([[r[(T[:,0]==a)&(T[:,1]==b)&(T[:,2]==o)&(T[:,3]==2)].mean(0) for b in(1,2)] for a in(1,2)])
    for i in range(len(q['bo'])): rows.append(dict(pen=s,n=i,L=q['L'][i],d=q['d'][i],bo=q['bo'][i],lc=q['lc'][i],pS=q['p'][i,0],pL=q['p'][i,1],pI=q['p'][i,2],a11=c[0,0,i],a12=c[0,1,i],a21=c[1,0,i],a22=c[1,1,i]))
d=pd.DataFrame(rows)
print('smallest pS\n',d.sort_values('pS').head(14).round(20).to_string())
print('p .014\n',d[(d.pS.round(3)==.014)].to_string())
c4=d[(d.pS<1e-3)&(d.bo>0)&(d.a11>d.a21)&(d.a12>d.a22)]; print('neuron4 cands',len(c4),(c4.pL<.05).sum(),(c4.lc>0).sum()); print(c4[c4.pS>1e-4].to_string())
for s,g in d.groupby('pen'):
    sig=g.pS<.05; m=g.bo.median(); e=np.arange(-1.05,1.06,.1); h=np.histogram(g.bo,e)[0]; hs=np.histogram(g.bo[sig],e)[0]
    x=(g.bo-m).abs(); print(s,'med',m,'\n h ',h,'\n hs',hs); 
    print(' |dev| sig %.3f non %.3f'%(x[sig].median(),x[~sig].median()),stats.mannwhitneyu(x[sig],x[~sig]).pvalue,'dip',diptest.diptest(g.bo.values), 'sig split',(g.bo[sig]<m).sum(),(g.bo[sig]>m).sum())
E
sed 's/^for p in (1,2,3,4):$/for p in ():/' e3.py > e6.py
cat >> e6.py <<'E'
print('-----E6')
b['dd']=[abs(S[int(p)]['d'][i[0][0]]-S[int(p)]['d'][i[0][1]]) if len(i)==1 else np.nan for p,i in zip(b.pen,b.ids)]
for p in (1,2,3,4):
    u=b[(b.pen==p)&b.dd.notna()]; print('nCRF |PL| vs depth diff pen',p,len(u),stats.spearmanr(u.PeakLag.abs(),u.dd))
cen={c:np.median(S[1]['d'][S[1]['L']==v]) for c,v in code.items()}
u=a[a.pen==1].copy(); u['cd']=[abs(cen[j]-cen[k]) for j,k in zip(u.j,u.k)]; print(u.groupby('combo').agg(cd=('cd','first'),pl=('PeakLag',lambda x:x.abs().mean()),n=('cd','size'))); print(stats.spearmanr(u.PeakLag.abs(),u.cd))
dup=[(3,100,110),(3,100,125),(3,110,125),(3,95,104)]
for i,r in b.iterrows():
    for (p,x,y) in dup:
        if r.pen==p and (x,y) in [(int(m),int(n_)) for m,n_ in r.ids]: print('dup pair among stored',p,x,y,r.combo,r.PeakLag,r.Peak,r.Asymmetry,len(r.ids))
fl2=np.r_[0:50,150:201]
for nm,q in CC.items():
    s=np.stack(q.s); z2=(q.Peak-s[:,fl2].mean(1))/s[:,fl2].std(1,ddof=1); print(nm,'10sd methods',(q.z>10).sum(),'code',(z2>10).sum())
print('neurons per combination used',{p:len({(m) for i in b.ids[(b.pen==p)&(n==1)] for m in i[0]}) for p in (1,2,3,4)})
E
P="uv run --no-project --with h5py --with pandas --with scipy --with statsmodels --with diptest python -I"
$P e5.py e2.py & $P e6.py e2.py > e6.out 2>&1; wait; echo; sed -n '/-----E6/,$p' e6.out | tail -40; cd - >/dev/null; date -u
```

```
Installed 15 packages in 69ms
smallest pS
      pen    n  L           d        bo        lc            pS            pL            pI        a11        a12        a21       a22
269    2  127  4  678.594138  0.379310  0.594828  1.942080e-15  0.000000e+00  7.245100e-16  12.888888   0.222222   3.000000  0.333333
283    2  141  4  829.125894 -0.377419  0.441935  3.190793e-12  6.258140e-15  4.608284e-10   2.111111   0.111111  14.222224  1.000000
210    2   68  2  199.373638  0.362385  0.500000  3.388434e-11  8.505000e-17  8.015558e-11  12.111113   1.777777   3.444444  1.666667
267    2  125  4  666.859351  0.368421  0.481203  5.134249e-11  1.719770e-15  2.083401e-13  14.777778   1.333333   3.000000  2.222222
12     1   12  5 -844.954313  0.488372  0.511628  7.137848e-09  1.883612e-09  7.137848e-09   4.777777   0.000000   0.111111  0.000000
374    3   53  2  206.050126 -0.458333  0.513889  1.010232e-07  8.947709e-09  1.010232e-07   0.666667   0.222222   8.000001  0.222222
264    2  122  3  648.048274  0.348214  0.468750  1.053794e-07  1.649848e-11  1.670059e-10  24.888893   2.333333   5.333333  4.555556
207    2   65  2  180.000000 -0.271186  0.508475  4.905793e-06  4.986100e-14  4.905793e-06   1.666667   0.111111   5.222222  0.111111
437    3  116  1 -101.202489 -0.666667  0.333333  2.763958e-05  2.169165e-02  2.169165e-02   0.000000   0.000000   2.666667  0.888889
364    3   43  2  241.672232 -0.337838  0.337838  3.008122e-05  3.008122e-05  2.901996e-06   0.666667   1.111111   6.666667  0.666667
379    3   58  2  184.009856 -0.529412  0.470588  3.355628e-05  1.626706e-04  1.626706e-04   0.000000   0.000000   3.777778  0.222222
263    2  121  3  629.997277  0.298429  0.554974  6.489285e-05  2.008492e-11  3.012408e-06  21.222223   1.888889   7.333333  3.111111
231    2   89  2  309.635833  0.428571  0.571429  8.408889e-05  4.142916e-07  8.408889e-05   3.888889   0.000000   0.555556  0.000000
551    4   78  2   65.053233  0.304054 -0.331081  1.039561e-04  3.235646e-05  2.4
[... 47 more lines not kept]
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/98561d89bbf006a23e1a4c515510a362/dataviz

# Data Visualization

A chart is **read by people and executed by you**. This skill turns "make it look
good" into a procedure with checks, so the result is right by construction rather
than by taste.

**The method here is design-system-agnostic.** Nothing in the procedure, the form
heuristic, the six checks, or the mark specs is specific to one product. A design
system supplies a small set of *parameters* (its ramps, a categorical order, a
diverging pair, a status palette, a texture, its surfaces, its filter components);
the method consumes them unchanged. A **validated default palette** is the
reference instance, fully specified in `references/palette.md`. To target your
brand, read that file's structure and substitute its values - touch nothing else.

> The single most important habit: **the color part is computable, so compute it.**
> Never eyeball whether a palette is colorblind-safe - run `scripts/validate_palette.js`.

## The procedure - do these in order

Color comes LAST. Most bad charts pick colors first. In a `show_widget` widget, the chart
module of its `read_me` wins: no validator or table view there.

1. **Pick the form.** What is the data's job - magnitude, identity, polarity, a
   single headline, change-over-time? The job picks the chart type, and sometimes
   the answer is *not a chart* (a stat tile or hero number). -> `references/choosing-a-form.md`
2. **Assign color by the job it does.** Categorical (identity), sequential
   (magnitude), diverging (polarity), or status (state) - each has one rule.
   Assign categorical hues in fixed order, never cycled. -> `references/color-formula.md`
3. **VALIDATE the palette - run the script, don't reason about Delta E.**
   `node scripts/validate_palette.js "<hex,hex,...>" --mode light` (relative to
   this skill's base directory - or load it as `<script type="module">` in the
   chart's own page, where it reads
   `data-palette` off `<body>` and logs a `console.table` report). It returns
   pass/fail on the lightness band, chroma floor, adjacent-pair CVD separation,
   the normal-vision floor, and contrast. Fix anything that FAILs before continuing. Re-run for
   `--mode dark --surface <its surface>`; a static image needs only the run for its own
   background. The
   default slots, in order from the first, are already validated on the default surfaces (at
   most three for scatter, bubble, map or small multiples): `references/palette.md` has the
   results and the relief rule.
4. **Apply mark specs & spacers.** Thin marks, 4px rounded data-ends anchored to
   the baseline, 2px lines, >=8px markers, a 2px surface gap between fills (stacked
   segments and adjacent bars alike) and a 2px surface ring on overlapping marks,
   selective direct labels. -> `references/marks-and-anatomy.md`
5. **Add the hover layer - by default.** An HTML/SVG chart *is* interactive; ship
   a crosshair+tooltip on line/area and a per-mark hover tooltip on bar/dot/cell.
   Only a bare stat tile with no plot, or a static image (PNG, PDF, print), skips it.
   Hit targets bigger than the mark; filters in one row above the charts. -> `references/interaction.md`
6. **Final accessibility pass.** For >= 2 series a legend is present and <= 4
   are also direct-labeled (no legend for one series, or for lines or areas all named
   at ends that sit well apart), so identity is never color-alone; a table view exists; dark mode is **selected** - its own
   steps from the same ramps, validated against the dark surface, not an automatic
   flip; texture is available for the CVD/print/forced-colors case. In a static image,
   the axis and direct labels stand in for the table view, and one mode is enough.
   One exception to direct name labels: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
7. **Render it and look at it.** The validator checks color, not layout - open or
   screenshot the output and eyeball it for label collisions, geometry, and overflow
   before calling it done.

Then check the result against **`references/anti-patterns.md`** - it is the catalog
of what goes wrong. If your chart matches an entry, it's wrong.

## Non-negotiables (true in every design system)

- **Assign categorical hues in fixed order, never cycled.** A 9th series is never a
  generated hue - it folds into "Other," small multiples, or composite encoding.
- **One axis.** Never a dual-axis chart (two y-scales). Two measures of different
  scale -> two charts, small multiples, or indexed to a common base. *(This is the
  #1 chart mistake - see anti-patterns.)*
- **Color follows the entity, never its rank.** A filter that changes the series
  count must not repaint the survivors.
- **Sequential = one hue, light->dark. Diverging = two hues + a neutral gray
  midpoint.** Never a rainbow; never a hue at the diverging midpoint.
- **Run the validator before shipping any categorical palette** that step 3 doesn't call
  validated. CVD Delta E >= 8 is the
  target (OKLab ×100); 6-8 is a floor that is legal ONLY with secondary encoding. A
  normal-vision floor below 15 is a hard FAIL - full-color readers can't tell the
  pair apart; re-step it on the adjacent pairlist (secondary encoding does not excuse
  this one); under `--pairs all` cut series or facet instead - see check 4. A contrast WARN
  obligates visible labels or a table view - it is not dismissable.
- **Thin marks; a legend for >= 2 series (none for one, or for lines or areas all named
  at well-apart ends), with selective direct labels (never a number on every point);
  recessive grid/axes.**
  One exception, legend kept: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
- **Text wears text tokens, never the series color** - values, labels, and legends
  stay in the system's text inks; a colored mark beside them carries identity.
- **Status colors are reserved** (good/warning/serious/critical) and never reused
  for "series 4"; they ship with an icon + label, never color alone.
- **Plot the data you have.** Summary numbers (mean, SD, n, r, a few known points)
  support a summary form; if you simulate points, bins or gaps to fit them, the
  figure itself says "simulated" - a note in chat or a comment does not travel with it.

## Plugging in a design system

The method is invariant; only these parameters change per system. The reference
instance - every value filled in - is `references/palette.md`.

| Parameter | What the system provides |
|---|---|
| **Ramps** | the hue scales (named steps) the palette draws from |
| **Categorical theme** | the fixed hue order (a named theme); default + alternates |
| **Sequential hue** | the default single hue for magnitude |
| **Diverging pair** | two warm/cool poles + a neutral midpoint |
| **Status palette** | good / warning / serious / critical - steps distinct from categorical, except that dark-mode good is the series green |
| **Texture fill** | one directional hand-drawn fill, used at 45° / 135° |
| **Surfaces** | light & dark chart-surface colors (the validator needs these) |
| **Filter controls** | date-range & dimension controls (behavioral spec in `interaction.md`) |

To onboard a new system: fill those rows, feed its ramps to the validator, and let
it snap each slot to the nearest passing step. Structure and rules stay as written.

## Reference files

| File | What it answers |
|------|-----------------|
| `references/choosing-a-form.md` | Which chart type / is it even a chart? |
| `references/color-formula.md` | The four jobs, the six checks, snap-to-passing |
| `references/marks-and-anatomy.md` | Mark specs, spacers, labels, figures, hero number |
| `references/interaction.md` | Tooltips & hover, filters & time ranges |
| `references/components.md` | The pieces a chart is made of - build each in plain HTML |
| `references/anti-patterns.md` | **What goes wrong - check every chart against this** |
| `references/palette.md` | **The reference palette instance** - every parameter, filled in; swap for your brand's |
| `scripts/validate_palette.js` | Runnable six-checks validator (run it; don't eyeball) |

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('schemas/attempt.schema.json')); print(json.dumps(d)[:9000])
E
cat schemas/entry.schema.json | head -c 5000; sed -n 507,545p tools/entry.py; sed -n 688,735p tools/entry.py; git status --short | head; head -40 entries/lenz-2023/README.md; ls attempts | grep zhu; date -u
```

```
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was published with; reuses: data the paper reuses from another study.", "enum": ["primary", "reuses"]}}, "if": {"properties": {"archive": {"const": "dandi"}}}, "then": {"prop
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "categorical" -A14 /tmp/claude-1001/bundled-skills/2.1.354/98561d89bbf006a23e1a4c515510a362/dataviz/references/palette.md | head -40
mkdir -p entries/zhu-2026
cat > entries/zhu-2026/entry.yaml <<'E'
schema_version: 1
name: zhu-2026
type: reproduction
title: Border ownership and interlaminar signal flow in macaque V1 (Zhu et al. 2026)
description: Tests the findings of Zhu, Oh, Trepka, Chen and Moore (eLife) on Dryad 7m0cfxq94, which holds
  binned spikes and border ownership indices of 621 V1 neurons from four Neuropixels penetrations and the
  significant interlaminar cross-correlograms during grating and border ownership stimulation. It
  recomputes the indices and their ANOVA from the spikes, and peak lag, asymmetry and significance from
  the correlograms, then repeats the paper's comparisons, regressions and linear models.
license: Apache-2.0
notebooks:
- path: reproduce_zhu_2026.ipynb
  title: Reproducing Zhu et al. (2026) from Dryad 7m0cfxq94
  runtime_minutes: 1
helpers:
- v1flow.py
related:
- id: dryad:7m0cfxq94/414567
  relation: uses_data
- id: doi:10.7554/elife.103255
  relation: reproduces
E
printf 'diptest\nh5py\nmatplotlib\nnumpy\npandas\nscipy\nstatsmodels\n' > entries/zhu-2026/requirements.in
cat > entries/zhu-2026/v1flow.py <<'E'
"""Loading and measures for Zhu et al., eLife 103255 (Dryad 7m0cfxq94, version id 414567).

The registry stages the files at /tmp/dryad/<id>/<version id>/ (docs/archives/dryad.md); they are read
there, in place, into memory. They are MATLAB 7.3 files (HDF5), so arrays come out transposed.

Where the parameters come from:
- Rate window 0.05 to 0.5 s, 8x8 dva objects, index formulas, two-factor ANOVA per trial: the claims
  file's header (INDEX, ANOVA), from Methods, "Modulation index for border ownership".
- CCG smoothing kernel, flanks 50 to 100 ms, 7 (or 10) SD, 10 ms limit, 13 ms asymmetry window: the
  header (CCG), from Methods, "Cross-correlograms (CCGs)".
- Jitter-corrected CCG: Methods, same section, and the paper's code (analyze_ccgs.m, jitter.m).
- SD of the flanks with n - 1: MATLAB's std, as in get_significant_ccgs.m.
- Sign test: exact binomial, zeros dropped. MATLAB's signtest uses the exact form below 100 values and a
  normal approximation above; a standard choice, both are available here (`method`).
- Rank-sum test: normal approximation with tie and continuity correction, MATLAB's form for these sizes.
"""
import hashlib
import json
import urllib.request
from pathlib import Path

import h5py
import numpy as np
import pandas as pd
from scipy import stats

DATASET, VERSION = "7m0cfxq94", "414567"
ROOT = Path("/tmp") / "dryad" / DATASET / VERSION  # where the registry stages Dryad files
API = "https://datadryad.org/api/v2/versions"
PENS = (1, 2, 3, 4)
LAYER = {1: "5/6", 2: "4C", 3: "4A/B", 4: "2/3", 5: "WM"}          # the files' cluster_layerID_label
CCG_LAYER = {"56": "5/6", "4C": "4C", "4AB": "4A/B", "23": "2/3", "WM": "WM"}
COMBOS = ("4C-2/3", "4A/B-2/3", "4C-5/6", "4A/B-5/6")
LAGS = np.arange(-100, 101)
KERNEL = np.array([0.05, 0.25, 0.4, 0.25, 0.05])
FLANK = np.abs(LAGS) >= 50                                         # Methods: 100 >= |lag| >= 50 ms
CODE_FLANK = (LAGS <= -51) | (LAGS >= 50)                          # get_significant_ccgs.m, columns 1:50 and 151:201
T0 = 0.3                                                           # s of blank before onset in `spiketrain`


# ---------------------------------------------------------------- loading

def published_digests():
    """{file name: SHA-256} from Dryad's public file list of the pinned version."""
    with urllib.request.urlopen(f"{API}/{VERSION}/files", timeout=60) as r:
        files = json.load(r)["_embedded"]["stash:files"]
    return {f["path"]: f["digest"] for f in files}


def sha256(name):
    return hashlib.sha256((ROOT / name).read_bytes()).hexdigest()


def _text(h, ref):
    return "".join(map(chr, h[ref][()].ravel()))


def load_session(pen):
    """One penetration: spikes (trials, 1 ms bins, neurons), the trial table, stored values per neuron."""
    with h5py.File(ROOT / f"data_BO_session{pen}.mat", "r") as h:
        g = h["data_BO"]
        trials = pd.DataFrame(g["trial_condition_ID"][()].T.astype(int), columns=["side", "lc", "ori", "size"])
        p = g["p_anova"][()].T
        neurons = pd.DataFrame({"pen": pen, "neuron": np.arange(p.shape[0]), "depth": g["cluster_depth"][()].ravel(),
                                "layer": [LAYER[int(i)] for i in g["cluster_layerID"][()].ravel()],
                                "bo": g["BO_index"][()].ravel(), "lci": g["LC_index"][()].ravel(),
                                "p_side": p[:, 0], "p_lc": p[:, 1], "p_int": p[:, 2]})
        return {"pen": pen, "spikes": g["spiketrain"][()].transpose(2, 1, 0), "trials": trials, "neurons": neurons,
                "layer_depth": g["layer_depth"][()].ravel(),
                "labels": {k: _text(h, g[k][()].ravel()[0]) for k in g if k.endswith("_label")}}


def load_ccgs(condition):
    """The stored significant pairs of a condition ("CRF" or "nCRF"): a table, raw and smoothed CCGs."""
    with h5py.File(ROOT / f"data_ccg_{condition}.mat", "r") as h:
        g = h[[k for k in h if not k.startswith("#")][0]]
        fields = sorted(g)
        columns = {}
        for k in fields:
            if g[k].shape[0] == 1:
                v = g[k][()].ravel()
                columns[k] = [_text(h, r) for r in v] if g[k].dtype == object else v.astype(float)
        raw, smooth = g["CCG"][()].T.astype(float), g["CCG_smoothed"][()].T.astype(float)
    t = pd.DataFrame(columns).rename(columns={"id_session": "pen", "PeakLag": "pl", "Asymmetry": "asym"})
    t["pen"] = t.pen.astype(int)
    t["ref"] = t.first_ref_neuron_layer.map(CCG_LAYER)
    t["target"] = t.second_tgt_neuron_layer.map(CCG_LAYER)
    t["combo"] = t.ref + "-" + t.target
    return t, raw, smooth, fields


# ---------------------------------------------------------------- border ownership from spikes

def rates(session, start=0.05, stop=0.5):
    """Spike rate per trial and neuron in a window after stimulus onset."""
    a, b = round((T0 + start) * 1000), round((T0 + stop) * 1000)
    return session["spikes"][:, a:b].sum(1).astype(float) / (stop - start)


def condition_means(session, r, size=2):
    """Mean rate per side, local contrast, orientation and neuron (size code 2 is 8x8 dva)."""
    t = session["trials"]
    return np.array([[[r[((t.side == s) & (t.lc == c) & (t.ori == o) & (t["size"] == size)).values].mean(0)
                       for o in (1, 2, 3, 4)] for c in (1, 2)] for s in (1, 2)])


def indices(means, ori):
    """Ownership and local contrast index at one orientation code; Rmax over all 16 conditions of 8x8 dva."""
    m, rmax = means[:, :, ori - 1], means.max((0, 1, 2))
    with np.errstate(divide="ignore", invalid="ignore"):
        return (m[0].mean(0) - m[1].mean(0)) / rmax, (m[:, 0].mean(0) - m[:, 1].mean(0)) / rmax


def anova(session, r, ori):
    """p of side, local contrast and interaction per neuron, one value per trial (balanced two-way ANOVA)."""
    t = session["trials"]
    k = ((t.ori == ori) & (t["size"] == 2)).values
    y, s, c = r[k], t.side[k].values, t.lc[k].values
    cells = [[y[(s == i) & (c == j)] for j in (1, 2)] for i in (1, 2)]
    n = len(y) // 4
    assert all(len(x) == n for row in cells for x in row), "unbalanced"
    m, grand = np.array([[x.mean(0) for x in row] for row in cells]), y.mean(0)
    sse = sum(((x - x.mean(0)) ** 2).sum(0) for row in cells for x in row)
    ss_side = 2 * n * ((m.mean(1) - grand) ** 2).sum(0)
    ss_lc = 2 * n * ((m.mean(0) - grand) ** 2).sum(0)
    ss_int = n * ((m - grand) ** 2).sum((0, 1)) - ss_side - ss_lc
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.array([stats.f.sf(np.maximum(x, 0) / (sse / (4 * n - 4)), 1, 4 * n - 4)
                         for x in (ss_side, ss_lc, ss_int)]).T


def shared_spikes(session):
    """Fraction of the smaller unit's 1 ms bins with a spike that also hold one of the other unit's, per pair,
    and the same after shifting one unit by a trial (the chance level)."""
    x = (session["spikes"] > 0).transpose(2, 0, 1).astype(np.float32)
    flat, moved = x.reshape(len(x), -1), np.roll(x, 1, axis=1).reshape(len(x), -1)
    n = flat.sum(1)
    least = np.minimum.outer(n, n)
    return flat @ flat.T / least, flat @ moved.T / least, n


# ---------------------------------------------------------------- CCGs

def smooth(raw):
    return np.apply_along_axis(np.convolve, 1, raw, KERNEL, "same")


def asymmetry(s):
    """Sum over 0 to 13 ms minus sum over -13 to 0 ms."""
    return s[:, (LAGS >= 0) & (LAGS <= 13)].sum(1) - s[:, (LAGS >= -13) & (LAGS <= 0)].sum(1)


def peak_sd(s, flank=FLANK):
    """Height of the peak above the flank mean, in SD of the flanks."""
    return (s.max(1) - s[:, flank].mean(1)) / s[:, flank].std(1, ddof=1)


def _jittered(x, width=25):
    psth = x.mean(0)
    counts = x.reshape(len(x), -1, width).sum(2)
    expected = psth.reshape(-1, width).sum(1)
    expected[expected == 0] = 1e-9
    return np.repeat(counts / expected, width, axis=1) * psth


def ccg(x, y):
    """Jitter-corrected CCG of two binary (trials, bins) arrays; positive lag means x leads y."""
    x, y = x.astype(float), y.astype(float)
    xj, yj, n = _jittered(x), _jittered(y), x.shape[1]
    out = []
    for lag in LAGS:
        a, b = (slice(0, n - lag), slice(lag, n)) if lag >= 0 else (slice(-lag, n), slice(0, n + lag))
        value = 0.0
        for sign, u, v in ((1, x, y), (-1, xj, yj)):
            norm = np.sqrt(u[:, a].sum() * v[:, b].sum())
            value += sign * (u[:, a] * v[:, b]).sum() / norm if norm > 0 else 0.0
        out.append(value)
    return np.array(out)


def identify_pairs(table, neurons, tol=1e-9):
    """For each stored nCRF pair, the (reference, target) neurons of its layers whose indices give the stored
    geometric means MI_BO and MI_LC: a list per pair, of length 1 when the pair is identified."""
    found = []
    by = {(p, l): g for (p, l), g in neurons.groupby(["pen", "layer"])}
    for r in table.itertuples():
        j, k = by[(r.pen, r.ref)], by[(r.pen, r.target)]
        miss = (np.abs(np.sqrt(np.abs(np.outer(j.bo, k.bo))) - r.MI_BO)
                + np.abs(np.sqrt(np.abs(np.outer(j.lci, k.lci))) - r.MI_LC))
        found.append([(int(j.neuron.values[a]), int(k.neuron.values[b])) for a, b in np.argwhere(miss < tol)])
    return found


# ---------------------------------------------------------------- tests

def sign_test(x, method="exact"):
    x = np.asarray(x, float)
    x = x[np.isfinite(x) & (x != 0)]
    up, n = int((x > 0).sum()), len(x)
    if n == 0:
        return np.nan
    if method == "exact":
        return stats.binomtest(up, n).pvalue
    d = 2 * up - n
    return 2 * stats.norm.sf(abs(d - np.sign(d)) / np.sqrt(n))


def compare(crf, ncrf, column, combos=COMBOS):
    """CRF against nCRF per combination: medians, mean ranks and the two-sided rank-sum test."""
    rows = []
    for c in combos:
        x, y = crf.loc[crf.combo == c, column].values, ncrf.loc[ncrf.combo == c, column].values
        if len(x) == 0 or len(y) == 0:
            rows.append({"combo": c, "n_crf": len(x), "n_ncrf": len(y)})
            continue
        rank = stats.rankdata(np.r_[x, y])
        mx, my = np.median(x), np.median(y)
        rx, ry = rank[:len(x)].mean(), rank[len(x):].mean()
        rows.append({"combo": c, "n_crf": len(x), "n_ncrf": len(y), "crf": mx, "ncrf": my, "shift": my - mx,
                     "rank_crf": rx, "rank_ncrf": ry,
                     "p": stats.mannwhitneyu(x, y, alternative="two-sided", method="asymptotic").pvalue,
                     "lower": my < mx or (my == mx and ry < rx)})
    return pd.DataFrame(rows)


def within(value, expected, tolerance):
    return bool(abs(value - expected) <= tolerance + 1e-12)
E
```

```
21:  --series-1:       #257de0;   /* categorical slot 1 */
22-  /* ...only the roles this chart uses */
23-}
24-@media (prefers-color-scheme: dark) {
25-  :root:where(:not([data-theme="light"])) .viz-root {
26-    color-scheme: dark;
27-    --surface-1:      #191919;
28-    --text-primary:   #efefef;
29-    --text-secondary: #9c9c9c;
30-    --series-1:       #338ced;
31-  }
32-}
33-:root[data-theme="dark"] .viz-root {
34-  color-scheme: dark;
35-  --surface-1:      #191919;
--
47:## Categorical palette
48-
49-Both modes are selected. The dark column is the same eight hues stepped for the
50-dark surface, not a separate palette:
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/build.py <<'PYEOF'
import nbformat as nbf, yaml, sys, zlib
R=''
claims={c['id']:c for c in yaml.safe_load(open(R+'claims/zhu-2026.yaml'))['claims']}
cells=[]
def cid(s): return '%08x'%zlib.crc32((str(len(cells))+s).encode())
def md(s): c=nbf.v4.new_markdown_cell(s.strip()); c['id']=cid(s); cells.append(c)
def code(s,*tags):
    c=nbf.v4.new_code_cell(s.strip()); c['id']=cid(s)
    if tags: c.metadata['tags']=list(tags)
    cells.append(c)
def claim(i,extra=''):
    c=claims[i]; md(f"### `{i}`\n\n> {c['statement'].strip()}\n\n*{c['source'].strip()}.*"+("\n\n"+extra.strip() if extra else ''))
exec(open(sys.argv[1]).read())
nb=nbf.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
nbf.validate(nb); nbf.write(nb,R+'entries/zhu-2026/reproduce_zhu_2026.ipynb')
PYEOF
cat > $TMPDIR/w/cells.py <<'PYEOF'
md("""
# Reproducing Zhu et al. (eLife 103255) from Dryad 7m0cfxq94

**Paper.** Zhu S, Oh Y, Trepka E, Chen X, Moore T. Dependence of contextual modulation in macaque V1 on
interlaminar signal flow. *eLife*. [doi:10.7554/elife.103255](https://doi.org/10.7554/elife.103255). The claims
file was written from the version of record (Europe PMC, PMC12774416) and the paper's code
(github.com/szhu-007/zhu_v1_interlaminar-signal-flow, commit 7df0a2a). Supplementary files 1 to 3 and the figure
images were not available.

**Dataset.** [Dryad 7m0cfxq94](https://doi.org/10.5061/dryad.7m0cfxq94), version id 414567. The paper cites the
DOI without a version. This is the only published version the archive lists (version number 2, 2025-12-17), so it is
the one pinned. The registry staged the files and the notebook reads them in place; their SHA-256 are printed and
compared with Dryad's list below.

| File | SHA-256 |
|---|---|
| data_BO_session1.mat | 352b1ce7795d013145b09cf96054e3e2ae7ab874bb9a09e623cdd142362cbc4c |
| data_BO_session2.mat | 0586a0a3d4c7260dfe3dbefaa2addd7c731848b18b52cddf3bc7f8e13d81931a |
| data_BO_session3.mat | 5bca60511d4fde0b38e51514cc59602ccb9b7e3ceb03602f3e3246e178f2d318 |
| data_BO_session4.mat | a33280df701323603645d14b1ec0ae1a8bf268d5330a2b4630bef9986c6947db |
| data_ccg_CRF.mat | 9f7f09ee8759a8d91e260c37cea0c6baa779e95965c70db314d15c881f8ef5d7 |
| data_ccg_nCRF.mat | 57e0c1030756561eb7b09482dd6444b68e5869d326b45ca53f1f4f55dd68cc37 |

**What it holds.** For border ownership (nCRF) stimulation, the spikes of 621 neurons in four penetrations in 1 ms
bins from 0.3 s before to 0.5 s after stimulus onset, with the trial table, depth, compartment, indices and ANOVA
p-values. For both nCRF and grating (CRF) stimulation, the CCGs of the *significant* pairs in the four interlaminar
combinations. It does not hold the spikes during gratings or receptive field mapping, the spikes from 0.5 to 1 s, or
the pairs that were not significant or lie in other combinations. So the ownership claims are computed here from
spikes, and the CCG claims start from the paper's stored raw CCGs.

No random numbers are drawn anywhere in this notebook.

| Claims | Status |
|---|---|
| fig2cd-example-neurons, fig2e-bown-fraction, bown-all-compartments, bown-local-contrast-dependence, fig2e-unimodal-continuum, fig2e-shared-side-preference | tested, from spikes |
| fig3d-pl-crf, fig3d-pl-ncrf, fig3d-asymmetry-pen1, fig4-interlaminar-pair-counts, the four fig4-asymmetry claims, asymmetry-shift-each-recording, fig4s1a-peak-lag-shift, fig4s1cd-stricter-criterion | tested, from the stored CCGs |
| fig5a-bown-vs-asymmetry, fig5a-bown-vs-asymmetry-sessions, fig5b-lc-vs-asymmetry, fig5b-lc-inconsistent-sessions, glm-bown-asymmetry, glm-lc-asymmetry | tested, from the stored CCGs and indices |
| fig1c-crfs-overlap, fig1d-orientation-column | blocked: data missing (no mapping or grating spikes) |
| fig3ab-lag-distance-and-order | blocked: data missing (other pairs of pen1, and the depths of the stored CRF pairs) |
| significant-ccg-fraction, fig4s1b-all-pairs-shift | blocked: data missing (pairs that are not significant) |
""")
code("""
import warnings

import diptest
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

import v1flow as v

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
BLUE, ORANGE, INK, MUTED = "#257de0", "#f47230", "#222222", "#9c9c9c"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9, "axes.edgecolor": MUTED})

sessions = {p: v.load_session(p) for p in v.PENS}
neurons = pd.concat([s["neurons"] for s in sessions.values()], ignore_index=True)
crf, crf_raw, crf_smooth, crf_fields = v.load_ccgs("CRF")
ncrf, ncrf_raw, ncrf_smooth, ncrf_fields = v.load_ccgs("nCRF")
print(f"{len(neurons)} neurons, {len(crf)} CRF pairs and {len(ncrf)} nCRF pairs from Dryad {v.DATASET}, version {v.VERSION}")
""")
md("## Data check\n\nEach check of the description (the paper's Methods and the dataset's README) against the values is stated under its output.")
code("""
listed = v.published_digests()
for name in sorted(listed):
    if name.endswith(".mat"):
        print(name, v.sha256(name), "matches Dryad's list:", v.sha256(name) == listed[name])
rows = []
for p, s in sessions.items():
    t = s["trials"]
    reps = t.groupby(["side", "lc", "ori", "size"]).size()
    rows.append({"pen": p, "trials": len(t), "conditions": len(reps), "repeats": sorted(reps.unique()), "bins": s["spikes"].shape[1],
                 "neurons": len(s["neurons"]), "spikes": int(s["spikes"].sum()), "bins with > 1 spike": int((s["spikes"] > 1).sum()),
                 "depth um": f"{s['neurons'].depth.min():.0f} to {s['neurons'].depth.max():.0f}",
                 "layer_depth": s["layer_depth"].round().astype(int).tolist(), "p_side missing": int(s["neurons"].p_side.isna().sum())})
print("\\nPaper: 142, 179, 152 and 148 neurons; 10 or 20 repeats")
print(pd.DataFrame(rows).to_string(index=False))
print("\\nLabels in the files:", sessions[1]["labels"])
print("\\nNeurons per compartment:")
print(pd.crosstab(neurons.pen, neurons.layer)[list(v.LAYER.values())].to_string())
print("\\nDepth range (um) per compartment:")
print(neurons.groupby(["pen", "layer"]).depth.agg(["min", "max"]).round(0).unstack(0).to_string())
print("\\nRanges: index", neurons.bo.min().round(3), neurons.bo.max().round(3), "; LC index", neurons.lci.min().round(3), neurons.lci.max().round(3))
""","sanity")
md("""
Neuron counts, repeats and conditions are as the paper gives them. Compartments follow depth, with 4C starting at 0 as
the README says. Pen 4 has no neuron in layers 2/3. 52 neurons are labelled white matter. The five values of
`layer_depth` are not described in the README, and the 0 that marks the 4C border is the third value in pens 1 and 2
and the second in pens 3 and 4. One neuron of pen 1 has no ANOVA p-value (it does not fire at the orientation used).
""")
code("""
# Clock and responsiveness: the population response around onset, and the paper's paired t test with the deposited window.
for p, s in sessions.items():
    psth = s["spikes"].mean((0, 2)) * 1000
    blank, stim = s["spikes"][:, :300].sum(1) / 0.3, s["spikes"][:, 300:].sum(1) / 0.5
    t = stats.ttest_rel(stim, blank)
    print(f"pen{p}: spikes/s per 50 ms from -0.3 s:", psth.reshape(16, 50).mean(1).round(1).tolist(),
          f"| response above blank at p < 0.01: {int(((t.pvalue < 0.01) & (t.statistic > 0)).sum())} of {len(s['neurons'])}")

# Which orientation the stored indices use, and whether indices and p-values follow from the spikes.
print("\\nStored values against those computed from spikes (0.05 to 0.5 s, 8x8 dva), per orientation code:")
rows, STORED_ORI, computed = [], {}, {}
for p, s in sessions.items():
    r, n = v.rates(s), s["neurons"]
    m = v.condition_means(s, r)
    mean_rate = m.mean((0, 1))                       # orientation, neuron
    for o in (1, 2, 3, 4):
        bo, lc = v.indices(m, o)
        pv = v.anova(s, r, o)
        computed[p, o] = {"bo": np.nan_to_num(bo), "lci": np.nan_to_num(lc), "p": pv}
        rows.append({"pen": p, "ori": o, "max |index - stored|": np.nanmax(abs(bo - n.bo)), "max |LC - stored|": np.nanmax(abs(lc - n.lci)),
                     "max |p - stored|": np.nanmax(abs(pv - n[["p_side", "p_lc", "p_int"]].values)),
                     "population rate": mean_rate[o - 1].mean(), "neurons preferring it": int((mean_rate.argmax(0) == o - 1).sum())})
        if rows[-1]["max |index - stored|"] < 1e-9:
            STORED_ORI[p] = o
check = pd.DataFrame(rows)
print(check.to_string(index=False, float_format=lambda x: f"{x:.3g}"))
print("\\nOrientation code of the stored indices:", STORED_ORI)
LARGEST = {p: int(g.set_index("ori")["population rate"].idxmax()) for p, g in check.groupby("pen")}
print("Orientation code with the largest population mean response (reading O1 b):", LARGEST)
""","sanity")
md("""
The response starts 50 to 100 ms after bin 300 or just before it in every penetration, so the spikes and the trial table are aligned to
stimulus onset. In every penetration the stored indices equal, to rounding, those computed from the spikes at exactly
one orientation, and the stored ANOVA p-values agree to 1e-7. So the trial labels, the window, the size selection, Rmax
over 8x8 dva conditions, and one value per trial as the ANOVA's observation (O2) are confirmed.

That also shows which orientation the authors used. The paper does not say how the population's optimal orientation is
found (O1). In pens 2 and 4 it is the one with the largest mean response to these stimuli (reading b); in pens 1 and 3
it is not. Reading (a), the orientation preferred to gratings, cannot be computed, as the grating responses are not
in the dataset. The claims are judged on the stored orientation, the paper's own, as its code does. Reading (b) is shown as a variant.
""")
code("""
# The stored CCG measures against those computed from the stored raw CCGs.
for name, t, raw, sm_ in (("CRF", crf, crf_raw, crf_smooth), ("nCRF", ncrf, ncrf_raw, ncrf_smooth)):
    s = v.smooth(raw)
    t["asym_calc"], t["pl_calc"], t["z"], t["z_code"] = v.asymmetry(s), v.LAGS[s.argmax(1)], v.peak_sd(s), v.peak_sd(s, v.CODE_FLANK)
    print(f"{name}: smoothed CCG differs by at most {abs(s - sm_).max():.1e}, asymmetry {abs(t.asym_calc - t.asym).max():.1e}, "
          f"peak {abs(s.max(1) - t.Peak).max():.1e}; peak lag equal in {(t.pl_calc == t.pl).mean():.1%}; |lag| <= {abs(t.pl).max():.0f} ms; "
          f"lowest peak {t.z.min():.3f} SD (flanks as in the Methods), {t.z_code.min():.3f} (columns of the code); "
          f"repeated CCGs {len(raw) - len(np.unique(raw, axis=0))}")
    print("   fields:", t.columns[:0].tolist() or (crf_fields if name == "CRF" else ncrf_fields))
    print(pd.crosstab(t.pen, t.combo)[list(v.COMBOS)].assign(total=t.groupby("pen").size()).to_string())
""","sanity")
code("""
# Which neurons each stored nCRF pair joins (from MI_BO and MI_LC), and the direction of the CCG, from the spikes.
ncrf["pairs"] = v.identify_pairs(ncrf, neurons)
ncrf["n_match"] = ncrf.pairs.map(len)
print("nCRF pairs whose MI_BO and MI_LC match no / one / several pairs of neurons of their layers:",
      (ncrf.n_match == 0).sum(), (ncrf.n_match == 1).sum(), (ncrf.n_match > 1).sum())
near = (v.LAGS >= -20) & (v.LAGS <= 20)
print("\\nCCG recomputed from 0.25 to 0.5 s (the deposited part of the 0.25 to 1 s window), 25 highest identified peaks per pen,")
print("correlation with the stored raw CCG over +-20 ms (median), as labelled and with the lag reversed:")
for p, s in sessions.items():
    top = ncrf[(ncrf.pen == p) & (ncrf.n_match == 1)].sort_values("Peak", ascending=False).head(25)
    for what, keep in (("8x8 dva trials", (s["trials"]["size"] == 2).values), ("all trials", np.ones(len(s["trials"]), bool))):
        x = s["spikes"][keep][:, 550:800] > 0
        same, flipped = [], []
        for i, (j, k) in zip(top.index, top.pairs.str[0]):
            c = v.ccg(x[:, :, j], x[:, :, k])
            same.append(np.corrcoef(c[near], ncrf_raw[i][near])[0, 1])
            flipped.append(np.corrcoef(c[::-1][near], ncrf_raw[i][near])[0, 1])
        print(f"  pen{p}, {what}: {np.nanmedian(same):.2f} as labelled, {np.nanmedian(flipped):.2f} reversed; "
              f"better as labelled in {int((np.array(same) > np.array(flipped)).sum())} of {len(top)}")
""","sanity")
md("""
Smoothing, asymmetry, peak and peak lag follow from the stored raw CCGs as the Methods describe. Every pair passes 7 SD with
the flanks of the Methods. Every nCRF pair's stored geometric means are those of neurons in the stated layers and penetration.
CCGs recomputed from the spikes fit the stored ones better as labelled than reversed, so a positive lag
means that the reference (input layer) neuron leads, as the paper defines it. The CRF pairs carry no indices, neuron numbers
or depths, and no grating spikes are deposited, so their labels cannot be checked in this way.
""")
md("### Problems found in the data\n\nEach cell shows one problem by itself.")
code("""
print("Fields of the CRF file: ", crf_fields)
print("Fields of the nCRF file:", ncrf_fields)
for p, s in sessions.items():
    print(f"pen{p}: spikes end {s['spikes'].shape[1] / 1000 - v.T0:.1f} s after onset (stimulus 1 s, CCG window 0.25 to 1 s)")
print("Pairs in the files:", len(crf), "CRF and", len(ncrf), "nCRF, against 41,759 and 28,430 computed and 6937 and 4826 significant in the paper")
print("Pairs below 7 SD:", int((crf.z < 7).sum() + (ncrf.z < 7).sum()), "; combinations:", sorted(set(crf.combo) | set(ncrf.combo)))
""","finding-data-not-deposited")
code("""
rows = []
for p, s in sessions.items():
    f, chance, n = v.shared_spikes(s)
    d, layer = s["neurons"].depth.values, s["neurons"].layer.values
    for i, j in zip(*np.where(np.triu(f, 1) > 0.5)):
        rows.append({"pen": p, "unit_a": i, "unit_b": j, "shared": f[i, j], "after trial shift": chance[i, j], "spikes_a": int(n[i]),
                     "spikes_b": int(n[j]), "um apart": abs(d[i] - d[j]), "layers": f"{layer[i]}, {layer[j]}"})
shared = pd.DataFrame(rows).sort_values("shared", ascending=False)
print("Unit pairs (0-based positions) that share more than half of the smaller unit's spikes within the same 1 ms bin:")
print(shared.to_string(index=False, float_format=lambda x: f"{x:.3f}"))
""","finding-shared-spikes")
code("""
drop = {(r.pen, r.unit_a if r.spikes_a < r.spikes_b else r.unit_b) for r in shared.itertuples()}
kept = neurons[[(a, b) not in drop for a, b in zip(neurons.pen, neurons.neuron)]]
print(f"Without the smaller unit of each such pair ({len(drop)} units): {(kept.p_side < 0.05).sum()} of {len(kept)} selective "
      f"({(kept.p_side < 0.05).mean():.1%}), median index per pen", kept.groupby('pen').bo.median().round(3).tolist())
hit = [any((p, j) in drop or (p, k) in drop for j, k in m) for p, m in zip(ncrf.pen, ncrf.pairs)]
q = ncrf[~np.array(hit)]
fit = stats.linregress(q.asym, q.MI_BO)
print(f"nCRF pairs that may include one of them: {sum(hit)}; slope of ownership index on asymmetry without those: {fit.slope:.3f} (p = {fit.pvalue:.1e}, n = {len(q)})")
""","sanity")
md("""
Nine or so unit pairs share most of the smaller unit's spikes to the millisecond, where a shift by one trial leaves almost none. This is what one
neuron split over two templates, or spikes counted twice, looks like; without waveforms or finer spike times it cannot be
proved. The Methods remove such double counts within 50 um. Leaving the smaller units out changes no
result noticeably.
""")

md("## Border ownership")
code("""
sig = neurons.p_side < 0.05                 # the missing p-value counts as not significant
neurons["sig"] = sig
neurons["sig_calc"] = np.concatenate([computed[p, STORED_ORI[p]]["p"][:, 0] < 0.05 for p in v.PENS])
print("Significance from stored and from recomputed p-values agrees for", int((neurons.sig == neurons.sig_calc).sum()), "of", len(neurons))

def ownership(ori):
    rows = []
    for p in v.PENS:
        c = computed[p, ori[p]]
        s = c["p"][:, 0] < 0.05
        rows.append({"pen": p, "ori": ori[p], "n": len(s), "selective": int(s.sum()), "percent": 100 * s.mean(), "median index": np.median(c["bo"]),
                     "sign test p": v.sign_test(c["bo"]), "p (normal approx.)": v.sign_test(c["bo"], "normal")})
    return pd.DataFrame(rows)

own, own_b = ownership(STORED_ORI), ownership(LARGEST)
fmt = lambda x: f"{x:.3g}"
print("\\nAt the stored orientation:"); print(own.to_string(index=False, float_format=fmt))
print("\\nVariant, reading O1 (b), orientation with the largest population response:"); print(own_b.to_string(index=False, float_format=fmt))
print("\\nEvery orientation:")
print(pd.concat([ownership({p: o for p in v.PENS}) for o in (1, 2, 3, 4)]).sort_values(["pen", "ori"]).to_string(index=False, float_format=fmt))
""","sanity")
claim('fig2cd-example-neurons')
code("""
cond = []
for p, s in sessions.items():
    m = v.condition_means(s, v.rates(s))[:, :, STORED_ORI[p] - 1]
    cond.append(pd.DataFrame({"s1_lc1": m[0, 0], "s1_lc2": m[0, 1], "s2_lc1": m[1, 0], "s2_lc2": m[1, 1]}))
ex = pd.concat([neurons, pd.concat(cond, ignore_index=True)], axis=1)
ex["prefers"] = np.where(ex.p_lc < 0.05, np.where(ex.lci > 0, "LC1", "LC2"), "none")
show = ["pen", "neuron", "layer", "bo", "lci", "p_side", "p_lc", "s1_lc1", "s1_lc2", "s2_lc1", "s2_lc2", "prefers"]
sets = {"neuron 1 (p < 1e-14, Side 1)": ex[(ex.p_side < 1e-14) & (ex.bo > 0)],
        "neuron 2 (p < 1e-10, Side 1)": ex[(ex.p_side < 1e-10) & (ex.bo > 0)],
        "neuron 4 (p < 1e-3, Side 1 at both contrasts)": ex[(ex.p_side < 1e-3) & (ex.bo > 0) & (ex.s1_lc1 > ex.s2_lc1) & (ex.s1_lc2 > ex.s2_lc2)],
        "neuron 3 (p = 0.014, Side 2)": ex[(ex.p_side.round(3) == 0.014) & (ex.bo < 0)]}
for k, g in sets.items():
    print(f"{k}: {len(g)} candidates"); print(g[show].sort_values("p_side").to_string(index=False, float_format=lambda x: f"{x:.3g}"), "\\n")
import itertools
g = [list(zip(q.pen, q.neuron, q.prefers)) for q in sets.values()]
full = [c for c in itertools.product(*g) if len({x[:2] for x in c}) == 4 and sorted(x[2] for x in c) == ["LC1", "LC1", "LC2", "LC2"]]
print("Sets of four different neurons that meet every printed value, two preferring each contrast:", len(full))
print("first:", full[:2])
""","claim:fig2cd-example-neurons")
md("""
**Result: reproduced, as existence.** RESULT_CD
""")
claim('fig2e-bown-fraction')
code("""
n_sig, share = int(sig.sum()), 100 * sig.mean()
print(f"All: {n_sig} of {len(neurons)} ({share:.1f}%); paper 133 (21.4%), within tolerance: {v.within(n_sig, 133, 13.3)}, {v.within(share, 21.4, 2.14)}")
for p, want, tol in ((1, 28.2, 2.82), (2, 27.9, 2.79), (3, 18.4, 1.84), (4, 8.4, 0.84)):
    g = neurons[neurons.pen == p]
    x = 100 * g.sig.mean()
    print(f"pen{p}: {int(g.sig.sum())} of {len(g)} = {x:.1f}% (paper {want}%), within tolerance: {v.within(x, want, tol)}")
k = int(neurons[neurons.pen == 4].sig.sum())
print(f"pen4, reading (b): {k} / 179 = {100 * k / 179:.1f}%, within tolerance: {v.within(100 * k / 179, 8.4, 0.84)}")
for a in (0.01, 0.05, 0.1):
    print(f"threshold {a}: {int((neurons.p_side < a).sum())} neurons ({(neurons.p_side < a).mean():.1%}); expected by chance {a:.0%}")
b = own_b.selective.sum()
print(f"Variant, reading O1 (b): {b} ({100 * b / len(neurons):.1f}%); per pen", own_b.percent.round(1).tolist())
""","claim:fig2e-bown-fraction")
md("""
**Result: reproduced.** 133 of 621 neurons (21.4%) are selective, and pens 1 to 3 give 28.2, 27.9 and 18.4%. Pen 4 has 15 of 148,
10.1%, not the printed 8.4%, which is 15 divided by 179, the size of pen 2 (reading b). The chance level of the test is 5%.
With the orientation of the largest population response the total is OWNB (OWNBP%), close to the paper's, but the split over penetrations changes.
""")
claim('bown-all-compartments')
code("""
main = neurons[neurons.layer != "WM"]
tab = main.groupby("layer").sig.agg(["sum", "size"]).loc[["5/6", "4C", "4A/B", "2/3"]]
tab["percent"] = 100 * tab["sum"] / tab["size"]
tab["paper"] = [19.4, 22.6, 16.7, 28.3]
tab["within"] = [v.within(a, b, t) for a, b, t in zip(tab.percent, tab.paper, (1.94, 2.26, 1.67, 2.83))]
chi = stats.chi2_contingency(np.c_[tab["sum"], tab["size"] - tab["sum"]], correction=False)
print(tab.round(1).to_string())
print(f"chi-square({chi.dof}) = {chi.statistic:.2f}, p = {chi.pvalue:.2f} (paper 4.78, 0.19)")
wm = neurons[neurons.layer == "WM"]
print(f"Outside the four compartments: {len(wm)} neurons labelled white matter, {int(wm.sig.sum())} selective ({wm.sig.mean():.1%})")
print("\\nSelective / all, per penetration:")
print(neurons.groupby(["layer", "pen"]).sig.agg(lambda x: f"{int(x.sum())}/{len(x)}").unstack(fill_value="0/0").to_string())
""","claim:bown-all-compartments")
md("""
**Result: reproduced.** The four fractions are 19.4, 22.6, 16.7 and 28.3%, and the test finds no dependence on compartment (chi-square 4.78, p = 0.19).
The 52 neurons that the paper's compartment counts leave out are labelled white matter in the files; 10 of them are among the 133 selective ones.
""")
claim('bown-local-contrast-dependence')
code("""
dep, ind = sig & (neurons.p_lc < 0.05), sig & ~(neurons.p_lc < 0.05)
for name, x, n0, t0, f0, u0 in (("dependent on local contrast", dep, 96, 9.6, 15.5, 1.55), ("independent", ind, 37, 3.7, 6.0, 0.6)):
    print(f"{name}: {int(x.sum())} ({100 * x.mean():.1f}%), paper {n0} ({f0}%), within: {v.within(x.sum(), n0, t0)}, {v.within(100 * x.mean(), f0, u0)}")
by = pd.DataFrame({"layer": neurons.layer, "pen": neurons.pen, "dependent": dep, "independent": ind})
print("\\nPercent by compartment (paper: dependent 11.1, 17.9, 14.0, 20.2; independent 8.3, 4.7, 2.6, 8.1):")
print((100 * by.groupby("layer")[["dependent", "independent"]].mean()).round(1).loc[["5/6", "4C", "4A/B", "2/3", "WM"]].T.to_string())
print("\\nCounts per penetration:"); print(by.groupby("pen")[["dependent", "independent"]].sum().T.to_string())
inter = sig & (neurons.p_int < 0.05)
print(f"\\nVariant, side by contrast interaction p < 0.05: {int(inter.sum())} with, {int((sig & ~inter).sum())} without")
print(f"Of the {int(dep.sum())} dependent by the main effect, {int((dep & ~inter).sum())} show no interaction; of the {int(ind.sum())} independent, {int((ind & inter).sum())} show one")
""","claim:bown-local-contrast-dependence")
md("""
**Result: reproduced.** 96 selective neurons (15.5%) have a main effect of local contrast and 37 (6.0%) do not. The main effect says that the rate
depends on contrast, not that ownership does; split by the interaction, 79 of the 133 depend on contrast and 54 do not, so the first group is still the larger but
the second is not as rare.
""")
claim('fig2e-unimodal-continuum',"Unimodality is judged here with Hartigan's dip test, the field's standard test of it, as an assumption: the paper judges by eye and names no test. The strict reading, a histogram without any second local maximum, is shown beside it.")
code("""
edges = np.round(np.arange(-1.05, 1.06, 0.1), 2)
centres = (edges[:-1] + edges[1:]) / 2
fig, axes = plt.subplots(1, 4, figsize=(11, 2.6), sharey=True)
for p, ax in zip(v.PENS, axes):
    g = neurons[neurons.pen == p]
    h, hs = np.histogram(g.bo, edges)[0], np.histogram(g.bo[g.sig], edges)[0]
    padded = np.r_[0, h, 0]
    peaks = [i for i in range(len(h)) if padded[i + 1] > padded[i] and padded[i + 1] > padded[i + 2]]
    dev = (g.bo - g.bo.median()).abs()
    dip, pdip = diptest.diptest(g.bo.values)
    print(f"pen{p}: counts {h.tolist()}\\n      selective {hs.tolist()}")
    print(f"      dip = {dip:.4f}, p = {pdip:.2f}; local maxima (centre: neurons, selective): "
          + ", ".join(f"{centres[i]:.1f}: {h[i]}, {hs[i]}" for i in peaks))
    print(f"      median distance from the median index: selective {dev[g.sig].median():.3f}, others {dev[~g.sig].median():.3f} "
          f"(rank-sum p = {stats.mannwhitneyu(dev[g.sig], dev[~g.sig]).pvalue:.1e}); selective below / above the median: "
          f"{int((g.bo[g.sig] < g.bo.median()).sum())} / {int((g.bo[g.sig] > g.bo.median()).sum())}")
    ax.bar(centres, h - hs, 0.085, color=BLUE, label="not selective")
    ax.bar(centres, hs, 0.085, bottom=h - hs, color=ORANGE, edgecolor="white", linewidth=0.8, label="selective")
    ax.axvline(g.bo.median(), color=INK, lw=1, ls="--")
    ax.set(title=f"pen{p}, median {g.bo.median():.2f}", xlabel="ownership index", xlim=(-1, 1))
axes[0].set_ylabel("neurons"); axes[0].legend(frameon=False, fontsize=8)
fig.tight_layout(); plt.show()
print("All indices lie inside the axes:", bool(neurons.bo.abs().max() < 1))
""","claim:fig2e-unimodal-continuum")
md("""
**Result: reproduced, on an assumption.** RESULT_UNI
""")
claim('fig2e-shared-side-preference')
code("""
for r, want, tol in zip(own.itertuples(), (0.14, 0.08, -0.18, 0.10), (0.014, 0.008, 0.018, 0.01)):
    g = neurons[neurons.pen == r.pen]
    print(f"pen{r.pen}: median {r._6:.4f} (paper {want}), within: {v.within(r._6, want, tol)}; sign test p = {r._7:.2g} exact, {r._8:.2g} normal; "
          f"Side 1 {int((g.bo > 0).sum())}, Side 2 {int((g.bo < 0).sum())}, zero {int((g.bo == 0).sum())}")
print("Medians with reading O1 (b):", own_b["median index"].round(3).tolist(), "p:", [f"{x:.1g}" for x in own_b["sign test p"]])
print("\\nMedian per compartment:"); print(neurons.pivot_table(index="layer", columns="pen", values="bo", aggfunc="median").round(3).to_string())
""","claim:fig2e-shared-side-preference")
md("""
**Result: reproduced.** The medians are 0.137, 0.075, -0.175 and 0.102, each within tolerance, and each sign test is below 0.05 (pen 2 narrowly).
RESULT_SIDE
""")

md("## CCGs during CRF and nCRF stimulation\n\nThe analysis starts from the stored raw CCGs of the significant pairs. Peak lag, asymmetry and the 7 and 10 SD criteria are computed from them. Input compartment first (reference), so a positive lag or asymmetry means that the input layer leads.")
code("""
for t in (crf, ncrf):
    t["pl"], t["asym"] = t.pl_calc.astype(float), t.asym_calc
pen1 = {"CRF": crf[crf.pen == 1], "nCRF": ncrf[ncrf.pen == 1]}

def lag_table(t, want, alpha=0.05):
    rows = []
    for c, w in zip(("4C-2/3", "4A/B-2/3", "4C-5/6", "4A/B-5/6"), want):
        x = t[t.combo == c].pl
        rows.append({"combo": c, "pairs": len(x), "median": x.median(), "paper": w, "within": v.within(x.median(), w, 0.25), "mean": x.mean(),
                     "lead": int((x > 0).sum()), "zero": int((x == 0).sum()), "lag": int((x < 0).sum()),
                     "sign test p": v.sign_test(x), "p (normal approx.)": v.sign_test(x, "normal")})
    return pd.DataFrame(rows).to_string(index=False, float_format=lambda x: f"{x:.3g}")
""")
claim('fig3d-pl-crf')
code("""print(lag_table(pen1["CRF"], (2, 2, 0, 0)))\nprint("paper p: < 1e-7, < 1e-28, 0.52, 0.64")""","claim:fig3d-pl-crf")
md("**Result: reproduced.** Input neurons lead layers 2/3 by a median of 2 ms in both pairings (p = 2.3e-08 and 2.2e-33), and the median lag to layers 5/6 is 0 ms (p = 0.52 and 0.64).")
claim('fig3d-pl-ncrf')
code("""print(lag_table(pen1["nCRF"], (0, 0, -2.5, 0)))\nprint("paper p: 0.80, 0.70, 0.11, 0.56")""","claim:fig3d-pl-ncrf")
md("**Result: reproduced.** The medians are 0, 0, -2.5 and 0 ms and no sign test is significant (p = 0.80, 0.70, 0.11, 0.56). The groups are small (28 to 82 pairs).")
claim('fig3d-asymmetry-pen1')
code("""
def show_compare(a, b, column="asym", want=None):
    t = v.compare(a, b, column)
    if want:
        t["paper_crf"], t["paper_ncrf"] = [w[0] for w in want], [w[1] for w in want]
        t["within"] = [v.within(x, w[0], w[2]) and v.within(y, w[1], w[3]) for x, y, w in zip(t.crf, t.ncrf, want)]
    return t

f3 = show_compare(pen1["CRF"], pen1["nCRF"], want=[(0.036, -0.004, 0.0036, 0.0005), (0.046, -0.005, 0.0046, 0.0005),
                                                 (-0.010, -0.044, 0.001, 0.0044), (0.012, -0.028, 0.0012, 0.0028)])
print(f3.to_string(index=False, float_format=lambda x: f"{x:.4g}"))
print("paper p: < 1e-6, < 1e-11, 0.0015, < 1e-5")
""","claim:fig3d-asymmetry-pen1")
md("**Result: reproduced.** All eight medians are within tolerance, the nCRF median is lower in each combination, and the rank-sum p-values are 2.8e-07, 7.5e-12, 0.0015 and 2.1e-06.")
claim('fig4-interlaminar-pair-counts')
code("""
print("CRF ", len(crf), "(paper 2573), within:", v.within(len(crf), 2573, 257.3), "; per pen", crf.groupby("pen").size().tolist(), "paper 274, 1187, 560, 302 (sum", 274 + 1187 + 560 + 302, ")")
print("nCRF", len(ncrf), "(paper 2118), within:", v.within(len(ncrf), 2118, 211.8), "; per pen", ncrf.groupby("pen").size().tolist(), "paper 210, 1226, 382, 300 (sum", 210 + 1226 + 382 + 300, ")")
print("Reading (b), each CRF count within 10%:", [v.within(a, b, 0.1 * b) for a, b in zip(crf.groupby("pen").size(), (274, 1187, 560, 302))])
""","claim:fig4-interlaminar-pair-counts")
md("""
**Result: reproduced, under reading (a).** The files hold 2573 CRF and 2118 nCRF pairs, the paper's totals. The nCRF counts per penetration also match.
The CRF counts per penetration are 434, 820, 899 and 420, which sum to 2573, against the printed 274, 1187, 560 and 302, which do not, so reading (b) fails.
""")
md("### The four combinations over all recordings\n\nOne table serves the next four claims; each has its own cell.")
code("""
want4 = {"4C-2/3": (0.028, 0.012, 0.0028, 0.0012), "4A/B-2/3": (0.038, 0.022, 0.0038, 0.0022),
         "4C-5/6": (-0.033, -0.047, 0.0033, 0.0047), "4A/B-5/6": (-0.018, -0.05, 0.0018, 0.005)}
paper_p = {"4C-2/3": "< 1e-9", "4A/B-2/3": "< 1e-9", "4C-5/6": "< 1e-5", "4A/B-5/6": "< 1e-20"}
f4 = show_compare(crf, ncrf, want=[want4[c] for c in v.COMBOS]).set_index("combo")
per_pen = pd.concat([v.compare(crf[crf.pen == p], ncrf[ncrf.pen == p], "asym").assign(pen=p) for p in v.PENS])

def one(c):
    r = f4.loc[c]
    print(f"{c}: CRF {r.crf:.4f} (paper {r.paper_crf}, n {r.n_crf}), nCRF {r.ncrf:.4f} (paper {r.paper_ncrf}, n {r.n_ncrf}); shift {r['shift']:.4f}; "
          f"rank-sum p = {r.p:.2g} (paper {paper_p[c]}); medians within tolerance: {r.within}")
    print(per_pen[per_pen.combo == c][["pen", "n_crf", "n_ncrf", "crf", "ncrf", "shift", "p"]].to_string(index=False, float_format=lambda x: f"{x:.3g}"))

bins = np.arange(-0.19, 0.2, 0.02)
fig, axes = plt.subplots(1, 4, figsize=(11, 2.6), sharey=True)
for c, ax in zip(v.COMBOS, axes):
    for t, col, name in ((crf, BLUE, "CRF"), (ncrf, ORANGE, "nCRF")):
        x = t[t.combo == c].asym
        ax.hist(x, bins, weights=np.full(len(x), 1 / len(x)), histtype="step", color=col, lw=2, label=name)
        ax.axvline(x.median(), color=col, lw=1.2, ls="--")
    out = sum(int((t[t.combo == c].asym.abs() > 0.19).sum()) for t in (crf, ncrf))
    ax.set(title=c, xlabel="CCG asymmetry"); print(f"{c}: {out} pairs outside the axes")
axes[0].set_ylabel("share of pairs"); axes[0].legend(frameon=False, fontsize=8)
fig.tight_layout(); plt.show()
""")
res4={'fig4-asymmetry-4c-23':('4C-2/3',"The median falls from 0.028 to 0.012 (p = 2.5e-10). By penetration the fall is clear in pens 1 and 2; pen 3 goes the other way without significance (0.017 to 0.033, p = 0.29), and pen 4 has no layer 2/3 neurons."),
'fig4-asymmetry-4ab-23':('4A/B-2/3',"The median falls from 0.038 to 0.022 (p = 3.3e-10). By penetration only pen 1 is significant on its own (pen 2 p = 0.066, pen 3 p = 0.99), and pen 4 has no such pairs."),
'fig4-asymmetry-4c-56':('4C-5/6',"The median falls from -0.033 to -0.047 (p = 5.1e-06), and it falls in each of the four penetrations with p < 0.05."),
'fig4-asymmetry-4ab-56':('4A/B-5/6',"The median falls from -0.018 to -0.050 (p = 3.4e-21). It falls in all four penetrations, in pen 2 without significance (p = 0.059).")}
for i,(c,t) in res4.items():
    claim(i); code(f'one("{c}")',f'claim:{i}'); md(f"**Result: reproduced.** {t}")
claim('asymmetry-shift-each-recording')
code("""
print(per_pen[["pen", "combo", "n_crf", "n_ncrf", "crf", "ncrf", "shift", "p", "lower"]].to_string(index=False, float_format=lambda x: f"{x:.3g}"))
have = per_pen.dropna(subset=["p"])
print(f"\\nReading (a): lower during nCRF in {int(have.lower.astype(bool).sum())} of {len(have)} comparisons that can be made (16 in the criterion); p < 0.05 as well in {int((have.lower.astype(bool) & (have.p < 0.05)).sum())}")
print("Reading (b), the four combinations pooled within a recording:")
for p in v.PENS:
    x, y = crf[crf.pen == p].asym, ncrf[ncrf.pen == p].asym
    s = have[have.pen == p]["shift"]
    print(f"  pen{p}: {x.median():.4f} to {y.median():.4f}, p = {stats.mannwhitneyu(x, y).pvalue:.1e}; mean of its {len(s)} shifts, each combination weighted alike: {s.mean():.4f}; "
          f"share of 2/3 pairs {crf[crf.pen == p].target.eq('2/3').mean():.0%} CRF, {ncrf[ncrf.pen == p].target.eq('2/3').mean():.0%} nCRF")
""","claim:asymmetry-shift-each-recording")
md("""
**Result: reproduced, under reading (b).** With the combinations pooled, the median is lower during nCRF stimulation in each recording (p at most 1.5e-12).
Combination by combination (reading a) it is lower in 12 of 14: in pen 3 both pairings with layers 2/3 do not shift, and pen 4 has no layer 2/3 neurons.
Pooling also mixes in a change in the share of 2/3 pairs (57% to 29% there... see above), but the shifts averaged with equal weight are negative in every recording too.
""")
claim('fig4s1a-peak-lag-shift')
code("""
print(v.compare(crf, ncrf, "pl").to_string(index=False, float_format=lambda x: f"{x:.3g}"))
print("\\nPer penetration:")
print(pd.concat([v.compare(crf[crf.pen == p], ncrf[ncrf.pen == p], "pl").assign(pen=p) for p in v.PENS])[["pen", "combo", "crf", "ncrf", "p", "lower"]].to_string(index=False, float_format=lambda x: f"{x:.3g}"))
""","claim:fig4s1a-peak-lag-shift")
md("""
**Result: reproduced.** Peak lags are lower during nCRF stimulation in all four combinations (p from 2.1e-17 to 2.2e-05). The medians go from 2 to 1, 1 to 1, -1 to -3 and 0 to -2 ms;
the tie for 4A/B-2/3 is decided by the mean rank (810 against 710), as the criterion says.
""")
claim('fig4s1cd-stricter-criterion')
code("""
for name, col in (("flanks of the Methods", "z"), ("flank columns of the code", "z_code")):
    a, b = crf[crf[col] > 10], ncrf[ncrf[col] > 10]
    print(f"10 SD, {name}: {len(a)} CRF and {len(b)} nCRF pairs")
    for what in ("pl", "asym"):
        print(what); print(v.compare(a, b, what).to_string(index=False, float_format=lambda x: f"{x:.3g}"))
""","claim:fig4s1cd-stricter-criterion")
md("""
**Result: reproduced.** Of the pairs, 1334 CRF and 1236 nCRF pass 10 SD. All eight tests are below 0.05 with nCRF lower: peak lag p = 0.00065, 0.036, 5.9e-06 and 4.0e-08, asymmetry p from 1.3e-10 to 7.0e-05.
The weakest is peak lag for 4A/B-2/3, where both medians are 1 ms and the mean rank decides.
""")

md("## Ownership index and signal flow\n\nThe pair's index is the stored geometric mean of the absolute indices of its neurons, which the data check matched to the neurons. The file holds only the four combinations, so the code's fit of every row and the Methods' selection are the same.")
code("""
def slopes(column, want, tol):
    out = []
    for p, w, t in zip((None, 1, 2, 3, 4), want, tol):
        g = ncrf if p is None else ncrf[ncrf.pen == p]
        f = stats.linregress(g.asym, g[column])
        ci = stats.t.ppf(0.975, len(g) - 2) * f.stderr
        out.append({"recordings": "all" if p is None else f"pen{p}", "pairs": len(g), "slope": f.slope, "ci_low": f.slope - ci, "ci_high": f.slope + ci,
                    "p": f.pvalue, "r2": f.rvalue ** 2, "paper": w, "within": v.within(f.slope, w, t)})
    return pd.DataFrame(out).set_index("recordings")
bo_fit = slopes("MI_BO", (-0.32, -0.52, -0.06, -0.25, -0.20), (0.032, 0.052, 0.006, 0.025, 0.02))
lc_fit = slopes("MI_LC", (0.46, -0.30, 0.33, 0.23, 0.14), (0.046, 0.03, 0.033, 0.023, 0.014))
fig, axes = plt.subplots(1, 2, figsize=(8, 3))
for ax, col, fit, name in ((axes[0], "MI_BO", bo_fit, "ownership index of the pair"), (axes[1], "MI_LC", lc_fit, "local contrast index of the pair")):
    ax.scatter(ncrf.asym, ncrf[col], s=8, color=BLUE, alpha=0.35, linewidths=0)
    x = np.array([ncrf.asym.min(), ncrf.asym.max()])
    ax.plot(x, ncrf[col].mean() + fit.slope["all"] * (x - ncrf.asym.mean()), color=INK, lw=2)
    ax.set(xlabel="CCG asymmetry (nCRF)", ylabel=name)
fig.tight_layout(); plt.show()
print("Plotted in full: asymmetry", ncrf.asym.min().round(3), "to", ncrf.asym.max().round(3), "; ownership 0 to", ncrf.MI_BO.max().round(3), "; contrast 0 to", ncrf.MI_LC.max().round(3))
# Variant, reading O1 (b): indices at the orientation of the largest population response, for the pairs whose neurons are identified.
known = ncrf[ncrf.n_match == 1].copy()
for col, key in (("MI_BO", "bo"), ("MI_LC", "lci")):
    known[col + "_b"] = [np.sqrt(abs(computed[p, LARGEST[p]][key][j] * computed[p, LARGEST[p]][key][k])) for p, (j, k) in zip(known.pen, known.pairs.str[0])]
def variant_b(col):
    print(f"Variant, reading O1 (b), {len(known)} identified pairs (slope, p); beside it the stored index on the same pairs:")
    for p in (None, 1, 2, 3, 4):
        g = known if p is None else known[known.pen == p]
        a, b = stats.linregress(g.asym, g[col + "_b"]), stats.linregress(g.asym, g[col])
        print(f"  {'all ' if p is None else f'pen{p}'}: {a.slope:.3f}, {a.pvalue:.1e}   stored: {b.slope:.3f}, {b.pvalue:.1e}")
""")
claim('fig5a-bown-vs-asymmetry')
code("""print(bo_fit.loc[["all"]].to_string(float_format=lambda x: f"{x:.3g}"))\nvariant_b("MI_BO")""","claim:fig5a-bown-vs-asymmetry")
md("**Result: reproduced.** The slope is -0.316 (p = 1.4e-28, 2118 pairs), within tolerance of -0.32. Asymmetry explains 5.6% of the variance. V5A")
claim('fig5a-bown-vs-asymmetry-sessions')
code("""print(bo_fit.drop("all").to_string(float_format=lambda x: f"{x:.3g}"))\nprint("paper p: < 1e-5, 0.14, < 1e-4, 0.008")""","claim:fig5a-bown-vs-asymmetry-sessions")
md("**Result: reproduced.** The slopes are -0.517, -0.064, -0.247 and -0.197, each within tolerance, with p = 3.1e-06, 0.14, 7.6e-05 and 0.008. In pen 2, which holds 1226 of the 2118 pairs, the slope is not significant.")
claim('fig5b-lc-vs-asymmetry',"The stored LC index equals the ownership formula with the factors exchanged (data check), the reading the criterion names.")
code("""print(lc_fit.loc[["all"]].to_string(float_format=lambda x: f"{x:.3g}"))\nvariant_b("MI_LC")""","claim:fig5b-lc-vs-asymmetry")
md("**Result: reproduced.** The slope is 0.465 (p = 2.6e-29), within tolerance of 0.46.")
claim('fig5b-lc-inconsistent-sessions')
code("""print(lc_fit.drop("all").to_string(float_format=lambda x: f"{x:.3g}"))\nprint("paper p: 0.09, < 1e-5, 0.006, 0.04")""","claim:fig5b-lc-inconsistent-sessions")
md("**Result: reproduced.** The slopes are -0.299, 0.333, 0.230 and 0.137, each within tolerance, with p = 0.091, 1.2e-06, 0.0056 and 0.042.")
claim('glm-bown-asymmetry')
code("""
def glm(col, terms=("combo", "pen")):
    X = pd.concat([ncrf[["asym"]]] + [pd.get_dummies(ncrf[t].astype(str), prefix=t, drop_first=True, dtype=float) for t in terms], axis=1)
    return sm.OLS(ncrf[col], sm.add_constant(X)).fit()
def show_glm(col):
    for terms in (("combo", "pen"), ("combo",), ("pen",)):
        f = glm(col, terms)
        print(f"asymmetry + {' + '.join(terms)}: coefficient {f.params['asym']:.4f} (95% CI {f.conf_int().loc['asym', 0]:.3f} to {f.conf_int().loc['asym', 1]:.3f}), p = {f.pvalues['asym']:.2g}, "
              f"R2 {f.rsquared:.3f}, adjusted {f.rsquared_adj:.3f}, n = {int(f.nobs)}")
show_glm("MI_BO")
g = glm("MI_BO"); print("within: coefficient", v.within(g.params["asym"], -0.16, 0.016), ", R2", v.within(g.rsquared, 0.11, 0.011), ", adjusted", v.within(g.rsquared_adj, 0.11, 0.011))
""","claim:glm-bown-asymmetry")
md("**Result: reproduced.** The coefficient is -0.158 (p = 1.1e-06) and R2 is 0.110 (adjusted 0.107), all within tolerance.")
claim('glm-lc-asymmetry')
code("""
show_glm("MI_LC")
g = glm("MI_LC"); print("within: coefficient", v.within(g.params["asym"], -0.04, 0.005), ", R2", v.within(g.rsquared, 0.27, 0.027), ", adjusted", v.within(g.rsquared_adj, 0.27, 0.027))
""","claim:glm-lc-asymmetry")
md("**Result: reproduced.** The coefficient is -0.044 (p = 0.30) and R2 is 0.265 (adjusted 0.263), all within tolerance.")

md("""
## Claims that cannot be tested

- `fig1c-crfs-overlap` and `fig1d-orientation-column` need the responses to the mapping stimuli and the gratings. Neither is in the dataset, and the paper names no other deposit of data.
- `significant-ccg-fraction` and `fig4s1b-all-pairs-shift` need the pairs that are not significant, or the spikes. The files hold significant pairs of four combinations only, no grating spikes, and nCRF spikes only to 0.5 s of the 0.25 to 1 s window.
- `fig3ab-lag-distance-and-order` has two parts. The second, that layer 4 leads layers 2/3 in pen 1, holds (fig3d-pl-crf). The first needs the depth difference of all significant CRF pairs of pen 1. The file holds 434 of the 1099, without depths or neuron numbers. The next cell shows what can be seen, in the wrong condition or coarsely; it decides nothing.
""")
code("""
n_pairs = 0
for p, s in sessions.items():
    x = (s["spikes"][:, 550:800] > 0).sum(1).mean(0) / 0.25
    gm = np.sqrt(np.outer(x, x))[np.triu_indices(len(x), 1)]
    n_pairs += int((gm > 0.5).sum())
print(f"nCRF pairs above 0.5 spikes/s in 0.25 to 0.5 s, all sizes: {n_pairs} (paper 28,430 in 0.25 to 1 s)")
depth = {(a, b): c for a, b, c in zip(neurons.pen, neurons.neuron, neurons.depth)}
u = ncrf[(ncrf.pen == 1) & (ncrf.n_match == 1)]
dd = [abs(depth[1, j] - depth[1, k]) for j, k in u.pairs.str[0]]
r = stats.spearmanr(u.pl.abs(), dd)
print(f"pen1, nCRF, {len(u)} identified pairs: Spearman of |peak lag| with depth difference {r.statistic:.2f}, p = {r.pvalue:.3f}")
centre = neurons[neurons.pen == 1].groupby("layer").depth.median()
u = crf[crf.pen == 1]
r = stats.spearmanr(u.pl.abs(), [abs(centre[a] - centre[b]) for a, b in zip(u.ref, u.target)])
print(f"pen1, CRF, {len(u)} interlaminar pairs: Spearman of |peak lag| with the distance between compartment medians {r.statistic:.2f}, p = {r.pvalue:.3f}")
""","context:fig3ab-lag-distance-and-order")
md(open(sys.argv[2]).read())
PYEOF
echo "## Summary" > $TMPDIR/w/summary.md
cd $TMPDIR/w && uv run --no-project --with nbformat --with pyyaml python build.py cells.py summary.md && cd  && python tools/entry.py lock entries/zhu-2026 && time python tools/entry.py run entries/zhu-2026 2>&1 | tail -20
```

```
wrote zhu-2026/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-zhu-2026 in executed/zhu-2026/.venv/share/jupyter/kernels/registry-zhu-2026
pass  reproduce_zhu_2026.ipynb  (31 s)

real	0m34.784s
user	0m35.512s
sys	0m4.801s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/dump.py <<'E'
import json,sys,base64
nb=json.load(open('executed/zhu-2026/reproduce_zhu_2026.ipynb')); k=0
for c in nb['cells']:
    if c['cell_type']!='code':continue
    print('=====',c['metadata'].get('tags'))
    for o in c['outputs']:
        if 'text' in o: print(''.join(o['text']))
        elif 'image/png' in o.get('data',{}):
            open(f"{sys.argv[1]}/fig{k}.png",'wb').write(base64.b64decode(o['data']['image/png'])); k+=1; print('[fig]')
E
python3 $TMPDIR/w/dump.py $TMPDIR/w > $TMPDIR/w/out.txt; wc -c $TMPDIR/w/out.txt; head -c 28000 $TMPDIR/w/out.txt
```

```
32793 /tmp/claude-1001/w/out.txt
===== None
621 neurons, 2573 CRF pairs and 2118 nCRF pairs from Dryad 7m0cfxq94, version 414567

===== ['sanity']
data_BO_session1.mat 352b1ce7795d013145b09cf96054e3e2ae7ab874bb9a09e623cdd142362cbc4c matches Dryad's list: True
data_BO_session2.mat 0586a0a3d4c7260dfe3dbefaa2addd7c731848b18b52cddf3bc7f8e13d81931a matches Dryad's list: True
data_BO_session3.mat 5bca60511d4fde0b38e51514cc59602ccb9b7e3ceb03602f3e3246e178f2d318 matches Dryad's list: True
data_BO_session4.mat a33280df701323603645d14b1ec0ae1a8bf268d5330a2b4630bef9986c6947db matches Dryad's list: True

data_ccg_CRF.mat 9f7f09ee8759a8d91e260c37cea0c6baa779e95965c70db314d15c881f8ef5d7 matches Dryad's list: True
data_ccg_nCRF.mat 57e0c1030756561eb7b09482dd6444b68e5869d326b45ca53f1f4f55dd68cc37 matches Dryad's list: True


Paper: 142, 179, 152 and 148 neurons; 10 or 20 repeats
 pen  trials  conditions repeats  bins  neurons  spikes  bins with > 1 spike      depth um                layer_depth  p_side missing
   1     640          32    [20]   800      142   70517                  941 -1136 to 1185 [-1170, -700, 0, 310, 640]               1
   2     640          32    [20]   800      179  199927                 2685  -945 to 1257 [-1020, -660, 0, 310, 660]               0
   3     320          32    [10]   800      152   43980                  466   -674 to 751   [-400, 0, 260, 620, 800]               0
   4     320          32    [10]   800      148   47038                  628   -831 to 605   [-420, 0, 280, 630, 640]               0
[... 403 more lines not kept]
```

**Agent calls Bash**

```bash
sleep 1; tail -c +28001 $TMPDIR/w/out.txt
```

```
92  0.0219 -0.0373       224        151 1.33e-10   True
4A/B-2/3    492     410  0.0442  0.0273 -0.0169       489        407 2.25e-06   True
  4C-5/6    259     225 -0.0403 -0.0579 -0.0176       266        215 6.95e-05   True
4A/B-5/6    459     373  -0.026 -0.0552 -0.0292       456        368 1.64e-07   True
10 SD, flank columns of the code: 1334 CRF and 1240 nCRF pairs
pl
   combo  n_crf  n_ncrf  crf  ncrf  shift  rank_crf  rank_ncrf        p  lower
  4C-2/3    124     227  1.5     1   -0.5       200        163  0.00086   True
4A/B-2/3    494     410    1     1      0       469        433   0.0389   True
  4C-5/6    258     225   -1    -3     -2       269        211 6.18e-06   True
4A/B-5/6    458     378    0    -2     -2       459        369 5.45e-08   True
asym
   combo  n_crf  n_ncrf     crf    ncrf   shift  rank_crf  rank_ncrf        p  lower
  4C-2/3    124     227  0.0592  0.0216 -0.0376       223        150 1.63e-10   True
4A/B-2/3    494     410  0.0439  0.0273 -0.0166       489        408 3.79e-06   True
  4C-5/6    258     225 -0.0404 -0.0579 -0.0175       265        215 7.76e-05   True
4A/B-5/6    458     378  -0.026 -0.0552 -0.0292       459        370 1.23e-07   True

===== None
[fig]
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e7.py <<'E'
exec(open(__import__('sys').argv[1]).read().split("best=")[0])
for s,q in S.items():
    m=q['sp'].mean((0,2))*1000; print(s,'10ms bins from 0 to 200:',m[300:500].reshape(-1,10).mean(1).round(2).tolist(),'blank',m[200:300].mean().round(2),m[200:300].std().round(2))
    b=m[200:300]; k=np.convolve(m,np.ones(5)/5,'same'); thr=b.mean()+4*np.convolve(m[150:300],np.ones(5)/5,'valid').std(); i=np.where(k[300:]>thr)[0][0]; print('  first 5ms-mean over blank+4sd at',i,'ms; peak',m[300:].argmax())
    L=q['L']; 
    for l in np.unique(L): 
        z=np.convolve(q['sp'][:,:,L==l].mean((0,2))*1000,np.ones(9)/9,'same'); bb=z[150:290]; h=(z[300:].max()+bb.mean())/2; print('   L',l,'half-max latency',np.where(z[300:]>h)[0][0])
    # side/LC effects in latency windows
    T=q['T']; 
    for w0,w1 in((300,350),(350,400),(400,450),(450,500)):
        r=q['sp'][:,w0:w1].sum(1); k=(T[:,3]==2); y=r[k]; g=T[k,1]*10+T[k,2]
        F=stats.f_oneway(*[y[g==u] for u in np.unique(g)]).pvalue; print('   win',w0-300,'frac neurons cond-dependent p<.01: %.3f'%np.nanmean(F<.01),end='')
    print()
E
uv run --no-project --with h5py --with pandas --with scipy python -I $TMPDIR/w/e7.py $TMPDIR/w/e2.py 2>/dev/null; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig2.png"
}
```

```
1 10ms bins from 0 to 200: [0.15000000596046448, 0.20000000298023224, 0.20999999344348907, 0.18000000715255737, 0.1899999976158142, 0.18000000715255737, 0.14000000059604645, 0.17000000178813934, 0.1899999976158142, 0.41999998688697815, 1.7799999713897705, 4.639999866485596, 6.679999828338623, 5.650000095367432, 5.940000057220459, 5.710000038146973, 5.099999904632568, 3.7100000381469727, 2.869999885559082, 2.0199999809265137] blank 0.17 0.05
  first 5ms-mean over blank+4sd at 93 ms; peak 122
   L 1 half-max latency 116
   L 2 half-max latency 108
   L 3 half-max latency 114
   L 4 half-max latency 134
   L 5 half-max latency 116
   win 0 frac neurons cond-dependent p<.01: 0.000   win 50 frac neurons cond-dependent p<.01: 0.000   win 100 frac neurons cond-dependent p<.01: 0.556   win 150 frac neurons cond-dependent p<.01: 0.528
2 10ms bins from 0 to 200: [0.8600000143051147, 0.8999999761581421, 1.0299999713897705, 1.25, 1.3600000143051147, 1.25, 0.8500000238418579, 0.8299999833106995, 0.8899999856948853, 1.1299999952316284, 1.75, 2.9000000953674316, 5.099999904632568, 6.929999828338623, 8.34000015258789, 9.180000305175781, 10.390000343322754, 9.640000343322754, 7.460000038146973, 5.630000114440918] blank 0.95 0.14
  first 5ms-mean over blank+4sd at 37 ms; peak 165
   L 1 half-max latency 123
   L 2 half-max latency 120
   L 3 half-max latency 135
   L 4 half-max latency 141
   L 5 half-max latency 148
   win 0 frac neurons cond-dependent p<.01: 0.022   win 50 frac neurons cond-dependent p<.01: 0.011   win 100 frac neurons cond-dependent p<.01: 0.408   win 150 frac neurons cond-dependent p<.01: 0.425
3 10ms bins from 0 to 200: [0.4699999988079071, 0.4099999964237213, 0.36000001430511475, 0.6299999952316284, 0.6800000071525574, 0.4699999988079071, 0.3700000047683716, 0.5699999928474426, 0.46000000834465027, 1.0, 1.409999966621399, 1.850000023841858, 3.200000047683716, 3.6600000858306885, 4.440000057220459, 4.670000076293945, 4.179999828338623, 4.0, 4.070000171661377, 3.
[... 15 more lines not kept]
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch.py <<'PYEOF'
import sys
f=sys.argv[1]; s=open(f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,(a[:60]); s=s.replace(a,b)
r('''psth = s["spikes"].mean((0, 2)) * 1000''','''psth = s["spikes"].mean((0, 2)).astype(float) * 1000''')
r('''psth.reshape(16, 50).mean(1).round(1).tolist()''','''[round(float(x), 1) for x in psth.reshape(16, 50).mean(1)]''')
r('''The response starts 50 to 100 ms after bin 300 or just before it in every penetration, so the spikes and the trial table are aligned to
stimulus onset. In''','''The population response rises in the bin from 100 to 150 ms after the labelled onset in every penetration, so the trials are aligned to a common event;
when the response starts is looked at below. In''')
r('''print("   fields:", t.columns[:0].tolist() or (crf_fields if name == "CRF" else ncrf_fields))\n    ''','''''')
# self-contained finding cells
r('''print("Fields of the CRF file: ", crf_fields)
print("Fields of the nCRF file:", ncrf_fields)
for p, s in sessions.items():
    print(f"pen{p}: spikes end''','''import v1flow as v
tables = {}
for name in ("CRF", "nCRF"):
    tables[name], _, smoothed, fields = v.load_ccgs(name)
    print(f"{name} file: {len(tables[name])} pairs, {int((v.peak_sd(smoothed) < 7).sum())} below 7 SD, combinations {sorted(set(tables[name].combo))}\\n   fields {fields}")
print("Paper: 41,759 CRF and 28,430 nCRF pairs computed, 6937 and 4826 of them significant")
for p in v.PENS:
    s = v.load_session(p)
    print(f"pen{p}: spikes end''')
r('''
print("Pairs in the files:", len(crf), "CRF and", len(ncrf), "nCRF, against 41,759 and 28,430 computed and 6937 and 4826 significant in the paper")
print("Pairs below 7 SD:", int((crf.z < 7).sum() + (ncrf.z < 7).sum()), "; combinations:", sorted(set(crf.combo) | set(ncrf.combo)))
''','\n')
r('''code("""
rows = []
for p, s in sessions.items():
    f, chance''','''code("""
import v1flow as v
for p in v.PENS:
    s = v.load_session(p)
    rate = s["spikes"].mean((0, 2)).astype(float) * 1000                       # spikes/s per neuron in 1 ms bins; bin 300 is onset
    blank = rate[200:300].reshape(-1, 10).mean(1)
    print(f"pen{p}: blank {blank.mean():.2f}; from onset, per 10 ms to 200 ms:", [round(float(x), 1) for x in rate[300:500].reshape(-1, 10).mean(1)])
    c4 = s["spikes"][:, :, (s["neurons"].layer == "4C").values].mean((0, 2)).astype(float) * 1000
    c4 = np.convolve(c4, np.ones(9) / 9, "same")
    base = c4[150:290].mean()
    print(f"      layer 4C reaches half of its peak {int(np.argmax(c4[300:] > (c4[300:].max() + base) / 2))} ms after onset")
""","finding-late-response")
code("""
import v1flow as v
for p in v.PENS:
    s = v.load_session(p)
    m = v.condition_means(s, v.rates(s))
    same = [o for o in (1, 2, 3, 4) if np.allclose(np.nan_to_num(v.indices(m, o)[0]), s["neurons"].bo)]
    print(f"pen{p}: stored index is at orientation code {same}; population response per code {m.mean((0, 1, 3)).round(2).tolist()} spikes/s")
print("Files' label:", s["labels"]["trial_condition_ID_label"])
""","finding-orientation-codes")
code("""
import v1flow as v
rows = []
for p in v.PENS:
    s = v.load_session(p)
    f, chance''')
r('''Nine or so unit pairs share most of the smaller unit's spikes to the millisecond, where a shift by one trial leaves almost none. This''','''**Late response.** The response begins 90 to 100 ms after the labelled onset in every penetration, layer 4C included, and nothing is seen from 50 to 90 ms.
That is late for V1 (the first spikes in layer 4C usually come within about 50 to 70 ms). The files do not say whether onset is the photodiode's signal or the
stimulus command. A constant offset cannot be shown from these files, but absolute latencies should not be read from them. The indices use the authors' window on the same time base, so no claim is affected.

**Orientation codes.** The files give no angle for the four codes, and neither they nor the README say which code the indices and p-values use.

**Shared spikes.** Ten unit pairs share more than half of the smaller unit's spikes to the millisecond, where a shift by one trial leaves at most 2%. This''')
r("Leaving the smaller units out changes no\nresult noticeably.","Leaving the 8 smaller units out changes the\nselective share from 21.4 to 20.9% and the slope of Figure 5A from -0.315 to -0.314.")
r("RESULT_CD","Four sets of four neurons meet every printed value. The p < 1e-14 is met by one neuron of the 621 (pen 2, position 127), the p < 1e-10 by two others (pen 2, 68 and 125),\nthe Side 2 neuron with p = 0.014 that prefers LC2 is pen 2, 41, and the neuron that prefers Side 1 at both contrasts and LC2 is pen 4, 78 or 86. The paper does not name its\nneurons, so this shows that such neurons exist, not that they are the ones drawn.")
r("OWNB (OWNBP%)","145 (23.3%)")
r("RESULT_UNI","The dip test finds no departure from one mode in any recording (p = 0.67, 0.99, 0.47 and 0.15), and the selective neurons lie further from the\nmedian index in all four (0.220 against 0.117, 0.305 against 0.125, 0.233 against 0.104, 0.412 against 0.176). Read strictly, each histogram has a second local maximum. Those of 2 or 3 neurons in the tails\n(pens 1, 2 and 3) hold about half selective neurons, and the larger ones, at 0.3 in pens 1 and 4 and -0.2 in pen 4, hold 10 of 22, 3 of 24 and 0 of 16. Under that reading the claim would hold only in part.")
r("RESULT_SIDE","At the orientation of the largest population response pen 3 has a median of 0.294 in place of -0.175, so the preferred side and its strength depend on the orientation used; the shift from zero does not.")
r('''print("Medians with reading O1 (b):"''','''print("Medians with reading O1 (b):"''')
r("Pooling also mixes in a change in the share of 2/3 pairs (57% to 29% there... see above), but the shifts averaged with equal weight are negative in every recording too.","In pen 3 the share of 2/3 pairs also falls, from 50 to 29%, which adds to the pooled shift; the shifts averaged with equal weight are negative in every recording too (-0.041, -0.014, -0.018 and -0.055).")
r("The slope is -0.316 (p","The slope is -0.315 (p")
r(" V5A"," With indices at the orientation of the largest population response the slope over the identified pairs is the same (-0.315).")
r("In pen 2, which holds 1226 of the 2118 pairs, the slope is not significant.","In pen 2, which holds 1226 of the 2118 pairs, the slope is not significant.\nThis claim depends on the orientation the authors chose: with the indices at the orientation of the largest population response (cell above, identified pairs) the slope is 0.000 in pen 1 and -0.118 (p = 0.057) in pen 3.")
r('''def glm(col, terms=("combo", "pen")):
    X = pd.concat([ncrf[["asym"]]] + [pd.get_dummies(ncrf[t].astype(str), prefix=t, drop_first=True, dtype=float) for t in terms], axis=1)
    return sm.OLS(ncrf[col], sm.add_constant(X)).fit()''','''def glm(col, terms=("combo", "pen"), table=ncrf):
    X = pd.concat([table[["asym"]]] + [pd.get_dummies(table[t].astype(str), prefix=t, drop_first=True, dtype=float) for t in terms], axis=1)
    return sm.OLS(table[col], sm.add_constant(X)).fit()
def glm_b(col):
    a, b = glm(col + "_b", table=known), glm(col, table=known)
    print(f"Variant, reading O1 (b), {len(known)} identified pairs: coefficient {a.params['asym']:.4f}, p = {a.pvalues['asym']:.2g}, R2 {a.rsquared:.3f}; "
          f"stored index on the same pairs: {b.params['asym']:.4f}, p = {b.pvalues['asym']:.2g}, R2 {b.rsquared:.3f}")''')
r('''v.within(g.rsquared_adj, 0.11, 0.011))''','''v.within(g.rsquared_adj, 0.11, 0.011))\nglm_b("MI_BO")''')
r('''v.within(g.rsquared_adj, 0.27, 0.027))''','''v.within(g.rsquared_adj, 0.27, 0.027))\nglm_b("MI_LC")''')
open(f,'w').write(s)
PYEOF
cd $TMPDIR/w && python3 patch.py cells.py && uv run --no-project --with nbformat --with pyyaml python build.py cells.py summary.md && cd  && python tools/entry.py run entries/zhu-2026 2>&1 | tail -5; python3 $TMPDIR/w/dump.py $TMPDIR/w > $TMPDIR/w/out.txt; grep -n "Variant, reading O1 (b), 1974 id" -A0 $TMPDIR/w/out.txt; sed -n "/finding-data/,/at the stored/Ip" $TMPDIR/w/out.txt | head -80
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/build.py", line 13, in <module>
    exec(open(sys.argv[1]).read())
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 552
    md("**Result: reproduced.** The slopes are -0.517, -0.064, -0.247 and -0.197, each within tolerance, with p = 3.1e-06, 0.14, 7.6e-05 and 0.008. In pen 2, which holds 1226 of the 2118 pairs, the slope is not significant.
       ^
SyntaxError: unterminated string literal (detected at line 552)
Traceback (most recent call last):
  File "/tmp/claude-1001/w/dump.py", line 2, in <module>
    nb=json.load(open('executed/zhu-2026/reproduce_zhu_2026.ipynb')); k=0
                 ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'executed/zhu-2026/reproduce_zhu_2026.ipynb'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
s=open('cells.py').read()
s=s.replace("the slope is not significant.\nThis claim depends","the slope is not significant. This claim depends")
open('cells.py','w').write(s)
E
uv run --no-project --with nbformat --with pyyaml python build.py cells.py summary.md && cd  && python tools/entry.py run entries/zhu-2026 2>&1 | tail -5; python3 $TMPDIR/w/dump.py $TMPDIR/w > $TMPDIR/w/out.txt; grep "Variant, reading O1 (b), 1974 id" $TMPDIR/w/out.txt; sed -n "/finding-data/,/At the stored/p" $TMPDIR/w/out.txt
```

```
[31mSyntaxError[39m[31m:[39m unterminated f-string literal (detected at line 5)



FAIL  reproduce_zhu_2026.ipynb  (26 s)
Variant, reading O1 (b), 1974 identified pairs (slope, p); beside it the stored index on the same pairs:
Variant, reading O1 (b), 1974 identified pairs (slope, p); beside it the stored index on the same pairs:
===== ['finding-data-not-deposited']
Fields of the CRF file:  ['Asymmetry', 'CCG', 'CCG_smoothed', 'Peak', 'PeakLag', 'first_ref_neuron_layer', 'id_session', 'second_tgt_neuron_layer']
Fields of the nCRF file: ['Asymmetry', 'CCG', 'CCG_smoothed', 'MI_BO', 'MI_LC', 'Peak', 'PeakLag', 'first_ref_neuron_layer', 'id_session', 'second_tgt_neuron_layer']
pen1: spikes end 0.5 s after onset (stimulus 1 s, CCG window 0.25 to 1 s)
pen2: spikes end 0.5 s after onset (stimulus 1 s, CCG window 0.25 to 1 s)
pen3: spikes end 0.5 s after onset (stimulus 1 s, CCG window 0.25 to 1 s)
pen4: spikes end 0.5 s after onset (stimulus 1 s, CCG window 0.25 to 1 s)
Pairs in the files: 2573 CRF and 2118 nCRF, against 41,759 and 28,430 computed and 6937 and 4826 significant in the paper
Pairs below 7 SD: 0 ; combinations: ['4A/B-2/3', '4A/B-5/6', '4C-2/3', '4C-5/6']

===== ['finding-shared-spikes']
Unit pairs (0-based positions) that share more than half of the smaller unit's spikes within the same 1 ms bin:
 pen  unit_a  unit_b  shared  after trial shift  spikes_a  spikes_b  um apart     layers
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
s=open('cells.py').read()
s=s.replace("{sorted(set(tables[name].combo))}\n   fields {fields}","{sorted(set(tables[name].combo))}; fields {fields}")
open('cells.py','w').write(s)
b=open('build.py').read()
if 'compile(' not in b:
    b=b.replace("nb=nbf.v4.new","[compile(c.source,'cell','exec') for c in cells if c.cell_type=='code']\nnb=nbf.v4.new",1); open('build.py','w').write(b)
E
uv run --no-project --with nbformat --with pyyaml python build.py cells.py summary.md && cd  && python tools/entry.py run entries/zhu-2026 2>&1 | tail -5; python3 $TMPDIR/w/dump.py $TMPDIR/w > $TMPDIR/w/out.txt; grep "identified pairs:" $TMPDIR/w/out.txt; sed -n "/spikes\/s per 50/p;/finding-data/,/finding-shared/p" $TMPDIR/w/out.txt
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/build.py", line 14, in <module>
    [compile(c.source,'cell','exec') for c in cells if c.cell_type=='code']
     ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell", line 5
    print(f"{name} file: {len(tables[name])} pairs, {int((v.peak_sd(smoothed) < 7).sum())} below 7 SD, combinations {sorted(set(tables[name].combo))}
          ^
SyntaxError: unterminated f-string literal (detected at line 5)
Traceback (most recent call last):
  File "/tmp/claude-1001/w/dump.py", line 2, in <module>
    nb=json.load(open('executed/zhu-2026/reproduce_zhu_2026.ipynb')); k=0
                 ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'executed/zhu-2026/reproduce_zhu_2026.ipynb'
Shell cwd was reset to
```

**Agent**

The compile check now catches this without a full run. Fixing the escape itself.

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
s=open('cells.py').read()
s=s.replace("combo))}\\n   fields {fields}","combo))}; fields {fields}")
open('cells.py','w').write(s)
E
uv run --no-project --with nbformat --with pyyaml python build.py cells.py summary.md; cd  && python tools/entry.py run entries/zhu-2026 2>&1 | tail -5; python3 $TMPDIR/w/dump.py $TMPDIR/w > $TMPDIR/w/out.txt; grep "identified pairs:" $TMPDIR/w/out.txt; sed -n "/spikes\/s per 50/p;/finding-data/,/finding-shared/p" $TMPDIR/w/out.txt
```

```
Installed kernelspec registry-zhu-2026 in executed/zhu-2026/.venv/share/jupyter/kernels/registry-zhu-2026
pass  reproduce_zhu_2026.ipynb  (36 s)
Variant, reading O1 (b), 1974 identified pairs: coefficient -0.0719, p = 0.022, R2 0.365; stored index on the same pairs: -0.1491, p = 4.6e-06, R2 0.125
Variant, reading O1 (b), 1974 identified pairs: coefficient -0.0139, p = 0.72, R2 0.377; stored index on the same pairs: -0.0647, p = 0.13, R2 0.269
pen1, nCRF, 187 identified pairs: Spearman of |peak lag| with depth difference 0.18, p = 0.014
pen1: spikes/s per 50 ms from -0.3 s: [0.6, 0.3, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 4.9, 3.9, 1.5, 0.9, 0.6, 0.6, 0.6, 0.5] | response above blank at p < 0.01: 139 of 142
pen2: spikes/s per 50 ms from -0.3 s: [1.7, 1.4, 1.1, 1.0, 1.0, 0.9, 1.1, 1.0, 5.0, 8.5, 3.7, 1.8, 1.4, 1.8, 1.8, 1.7] | response above blank at p < 0.01: 173 of 179
pen3: spikes/s per 50 ms from -0.3 s: [0.7, 0.6, 0.6, 0.4, 0.5, 0.5, 0.5, 0.6, 2.9, 4.0, 2.1, 1.3, 1.1, 1.0, 0.7, 0.7] | response above blank at p < 0.01: 143 of 152
pen4: spikes/s per 50 ms from -0.3 s: [0.9, 0.8, 0.7, 0.6, 0.7, 0.5, 0.7, 0.8, 1.8, 3.5, 2.1, 1.8, 1.7, 1.3, 1.1, 0.9] | response above blank at p < 0.01: 133 of 148
===== ['finding-data-not-deposited']
CRF file: 2573 pairs, 0 below 7 SD, combinations ['4A/B-2/3', '4A/B-5/6', '4C-2/3', '4C-5/6']; fields ['Asymmetry', 'CCG', 'CCG_smoothed', 'Peak', 'PeakLag', 'first_ref_neuron_layer', 'id_session', 'second_tgt_neuron_layer']

nCRF file: 2118 pairs, 0 below 7 SD, combinations ['4A/B-2/3', '4A/B-5/6', '4C-2/3', '4C-5/6']; fields ['Asymmetry', 'CCG', 'CCG_smoothed', 'MI_BO', 'MI_LC', 'Peak', 'PeakLag', 'first_ref_neuron_layer', 'id_session', 'second_tgt_neuron_layer']
Paper: 41,759 CRF and 28,430 nCRF pairs computed, 6937 and 4826 of them significant

pen1: spikes end 0.5 s after onset (stimulus 1 s, CCG window 0.25 to 1 s)

pen2: spikes end 0.5 s after onset (stimulus 1 s, CCG window 0.25 to 1 s)
pen3: spikes end 0.5 s after onset (stimulus 1 s, CCG
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
s=open('cells.py').read()
s=s.replace("R2 is 0.110 (adjusted 0.107), all within tolerance.","R2 is 0.110 (adjusted 0.107), all within tolerance. With indices at the orientation of the largest population response, on the identified pairs, the coefficient is -0.072 (p = 0.022), half of what the stored index gives on the same pairs (-0.149).")
open('cells.py','w').write(s)
E
cat > summary.md <<'E'
## Summary

| Claim | Outcome |
|---|---|
| fig2cd-example-neurons | reproduced, as existence (assumption: the neurons are among the 621) |
| fig2e-bown-fraction | reproduced |
| bown-all-compartments | reproduced |
| bown-local-contrast-dependence | reproduced |
| fig2e-unimodal-continuum | reproduced, on an assumption (dip test) |
| fig2e-shared-side-preference | reproduced |
| fig3d-pl-crf, fig3d-pl-ncrf, fig3d-asymmetry-pen1 | reproduced |
| fig4-interlaminar-pair-counts | reproduced (totals; the printed CRF counts per recording do not match) |
| fig4-asymmetry-4c-23, -4ab-23, -4c-56, -4ab-56 | reproduced |
| asymmetry-shift-each-recording | reproduced (combinations pooled; 12 of 14 one by one) |
| fig4s1a-peak-lag-shift, fig4s1cd-stricter-criterion | reproduced |
| fig5a-bown-vs-asymmetry, fig5a-bown-vs-asymmetry-sessions | reproduced |
| fig5b-lc-vs-asymmetry, fig5b-lc-inconsistent-sessions | reproduced |
| glm-bown-asymmetry, glm-lc-asymmetry | reproduced |
| fig1c-crfs-overlap, fig1d-orientation-column | blocked: data missing |
| fig3ab-lag-distance-and-order | blocked: data missing |
| significant-ccg-fraction, fig4s1b-all-pairs-shift | blocked: data missing |

**How far this goes.** The ownership results are computed from the deposited spikes. The CCG results start from the paper's stored raw CCGs of
pairs it had already selected, so they check the measures and the statistics, not the computation of the CCGs, their jitter correction or which pairs were left out.
Spike sorting, compartments and visual responsiveness are taken as deposited.

**How the analysis differs from the paper's.** The sign test is exact at every sample size. Unimodality is judged with a dip test, where the paper judges by eye.

**What was found about the dataset.**

- It lacks the grating and mapping responses, the spikes after 0.5 s, and every pair that is not significant or not in the four combinations.
- Ten unit pairs share 53 to 95% of the smaller unit's spikes to the millisecond.
- The population response begins 90 to 100 ms after the labelled onset.
- The orientation codes have no angles, and the code used for the stored indices is not stated (it is 1, 2, 1 and 4).
- The README gives layer numbers for the CCG files, which hold text labels, and does not describe `layer_depth`.

**What was found about the paper.**

- It does not say how each recording's optimal orientation was chosen. In pens 1 and 3 it is not the one with the largest population response. With that one, the slope of ownership on
  asymmetry within pen 1 is 0.000 and within pen 3 -0.118 (p = 0.057), the pooled slope is unchanged, and the linear model's coefficient halves.
- The printed CRF pair counts per recording (274, 1187, 560, 302) do not sum to the printed total 2573; the files give 434, 820, 899 and 420, which do.
- The 8.4% for pen 4 is 15 divided by the size of pen 2; 15 of 148 is 10.1%.
- 52 of the 621 "V1 neurons", 10 of them selective, are labelled white matter in the files.
- Pen 4 has no neurons in layers 2/3, so half of the "each recording" comparison cannot be made there, and in pen 3 the pairings with layers 2/3 do not shift.
- The published bo_modulation_index.m loops over `idx` and loads with `idx_session`, which is not defined.
E
uv run --no-project --with nbformat --with pyyaml python build.py cells.py summary.md
cd 
cat > entries/zhu-2026/README.md <<'E'
# Zhu et al. (eLife 103255) from Dryad 7m0cfxq94

Tests the findings of [Zhu, Oh, Trepka, Chen and Moore](https://doi.org/10.7554/elife.103255) on
[Dryad 7m0cfxq94](https://doi.org/10.5061/dryad.7m0cfxq94), version id 414567, which holds binned spikes of 621
macaque V1 neurons during border ownership stimulation, their indices, and the significant interlaminar
cross-correlograms (CCGs) during grating (CRF) and border ownership (nCRF) stimulation.

| Claim | Outcome |
|---|---|
| `fig2cd-example-neurons` | Reproduced, on an assumption |
| `fig2e-bown-fraction` | Reproduced |
| `bown-all-compartments` | Reproduced |
| `bown-local-contrast-dependence` | Reproduced |
| `fig2e-unimodal-continuum` | Reproduced, on an assumption |
| `fig2e-shared-side-preference` | Reproduced |
| `fig3d-pl-crf`, `fig3d-pl-ncrf`, `fig3d-asymmetry-pen1` | Reproduced |
| `fig4-interlaminar-pair-counts` | Reproduced |
| `fig4-asymmetry-4c-23`, `-4ab-23`, `-4c-56`, `-4ab-56` | Reproduced |
| `asymmetry-shift-each-recording` | Reproduced |
| `fig4s1a-peak-lag-shift`, `fig4s1cd-stricter-criterion` | Reproduced |
| `fig5a-bown-vs-asymmetry`, `fig5a-bown-vs-asymmetry-sessions` | Reproduced |
| `fig5b-lc-vs-asymmetry`, `fig5b-lc-inconsistent-sessions` | Reproduced |
| `glm-bown-asymmetry`, `glm-lc-asymmetry` | Reproduced |
| `fig1c-crfs-overlap`, `fig1d-orientation-column` | Blocked: data missing |
| `fig3ab-lag-distance-and-order` | Blocked: data missing |
| `significant-ccg-fraction`, `fig4s1b-all-pairs-shift` | Blocked: data missing |

The ownership results are computed from spikes. The CCG results start from the paper's stored raw CCGs of pairs it had
already selected, so they check the measures and statistics, not the computation of the CCGs. The dependence of
ownership on asymmetry within pens 1 and 3 rests on the orientation the authors chose, which the paper does not explain.

Checks made on the data: file digests; counts of neurons, trials and repeats; compartments against depth; indices and
ANOVA p-values against the spikes; smoothing, asymmetry, peak, peak lag and significance against the raw CCGs; each nCRF
pair against the neurons of its layers; the direction of the CCGs against the spikes; units that share spikes.

- `reproduce_zhu_2026.ipynb`: the analysis, under a minute.
- `v1flow.py`: loading, indices, ANOVA, CCG measures and tests. Other notebooks on this dataset can import it.

The attempt record is [`attempts/zhu-2026-01.yaml`](../../attempts/zhu-2026-01.yaml).
E
cat > $TMPDIR/w/rec.py <<'PYEOF'
import yaml
NB='reproduce_zhu_2026.ipynb'
def o(c,out,notes,**k):
    d={'claim':c,'outcome':out}
    if out!='blocked': d.update(notebook=NB,output='claim:'+c)
    d.update(k); d['notes']=notes; return d
R='reproduced'; stored='Starts from the stored raw CCGs of the significant pairs; smoothing, peak lag, asymmetry and the significance criterion are recomputed from them, but the CCGs themselves and the choice of pairs are the paper\'s.'
sign='The sign test is exact at every sample size (a standard choice); the normal approximation MATLAB uses from 100 values on is shown beside it and gives the same decisions.'
ori='The orientation is the one the stored indices use, found by recomputing them from the spikes; the paper does not say how it was chosen (O1). Reading (a), from the gratings, cannot be computed; reading (b), the largest population response, is shown as a variant.'
q='Question for the authors: how was each recording\'s optimal orientation chosen? (Methods, Modulation index for border ownership, "we only selected the optimal orientation for each recording population".)'
outs=[
o('fig1c-crfs-overlap','blocked','The responses to the 10x10 mapping stimuli are not in the dataset, and the paper names no other deposit of data (Data availability). The files hold no receptive field positions either.',blocked_by='data_missing'),
o('fig1d-orientation-column','blocked','The responses to the gratings are not in the dataset; the only grating data are CCGs of significant pairs. No preferred orientations are given.',blocked_by='data_missing'),
o('fig2cd-example-neurons',R,'Four sets of four different neurons meet every printed value. p < 1e-14 is met by one of 621 neurons (pen 2, 0-based position 127, p = 1.9e-15, prefers LC1), p < 1e-10 by two more (pen 2, 68 and 125, LC1), p = 0.014 with Side 2 and LC2 by pen 2, 41, and p < 1e-3 with Side 1 at both contrasts and LC2 by pen 4, 78 or 86. The match shows that such neurons exist, not that they are the ones drawn. Question for the authors: which neurons are shown in Figure 2C and D?',deviations=['Assumption: the four neurons are looked for among the 621 by their printed p-values and preferences, as the claims file sets out, because the paper does not identify them.','The contrast preference is judged by the main effect of local contrast at p < 0.05, the Methods\' rule for dependence on local contrast.'],assumed=True),
o('fig2e-bown-fraction',R,'133 of 621 neurons (21.4%); 40 of 142, 50 of 179, 28 of 152 and 15 of 148. Pen 4 is 10.1% of its own neurons, outside the tolerance of 8.4% (reading a), and 8.4% when divided by 179, the size of pen 2 (reading b). ANOVA p-values recomputed from the spikes agree with the stored ones to 1e-7, and all 621 decisions agree. At the orientation of the largest population response (O1 b) 145 are selective (20.4, 27.9, 33.6 and 10.1%).',measured=[133,21.4,28.2,27.9,18.4,8.4],deviations=['The paper\'s fraction for pen 4 is ambiguous; it matches under reading (b), its count divided by the size of pen 2, and not under reading (a).',ori]),
o('bown-all-compartments',R,'28 of 144 (19.4%), 48 of 212 (22.6%), 19 of 114 (16.7%) and 28 of 99 (28.3%); chi-square(3) = 4.78, p = 0.19. The 52 neurons outside the four compartments are labelled white matter in the files, and 10 of them are selective. Pen 4 has no neurons in layers 2/3.',measured=[19.4,22.6,16.7,28.3,4.78]),
o('bown-local-contrast-dependence',R,'96 dependent (15.5%) and 37 independent (6.0%); the percentages by compartment equal the printed ones. By the side by contrast interaction the split is 79 and 54. The main effect says that the rate depends on contrast, not that ownership does; 25 of the 96 show no interaction and 8 of the 37 do.',measured=[96,37,15.5,6.0]),
o('fig2e-unimodal-continuum',R,'Hartigan\'s dip test finds no departure from one mode (p = 0.67, 0.99, 0.47, 0.15 for pen 1 to pen 4), and selective neurons lie further from the recording\'s median index in all four (median distance 0.220 against 0.117, 0.305 against 0.125, 0.233 against 0.104, 0.412 against 0.176). Read strictly, every histogram has a second local maximum, some of 2 or 3 neurons in the tails, and one of 22 neurons in pen 1 of which 10 are selective; under that reading the claim would hold only in part. Question for the authors: was unimodality tested, and how are the tails defined?',deviations=['Assumption: a histogram counts as having one peak when the dip test does not reject one mode at 0.05. The paper says that the distributions "generally appeared unimodal" and names no test; the dip test is the standard one. Every local maximum is listed beside it.'],assumed=True),
o('fig2e-shared-side-preference',R,'Medians 0.137, 0.075, -0.175 and 0.102; sign test p = 1.1e-13, 0.049, 5.4e-18 and 4.2e-06. At the orientation of the largest population response (O1 b) the medians are 0.107, 0.075, 0.294 and 0.102, all still different from zero, but pen 3 then prefers Side 1. '+q,measured=[0.137,0.075,-0.175,0.102],deviations=[ori,sign]),
o('fig3ab-lag-distance-and-order','blocked','Part (1) needs the depth difference of every significant CRF pair of pen 1. The file holds 434 of the 1099, those of the four interlaminar combinations, without neuron numbers or depths, and no grating spikes. Part (2) holds (fig3d-pl-crf, median lag 2 ms for both pairings with 2/3). What can be seen of part (1) does not settle it. During nCRF stimulation the absolute lag grows weakly with depth difference (187 identified pairs, Spearman 0.18, p = 0.014); during CRF stimulation it does not grow with the distance between compartment medians (434 pairs, -0.12, p = 0.014).',blocked_by='data_missing',notebook=NB,output='context:fig3ab-lag-distance-and-order'),
o('significant-ccg-fraction','blocked','The files hold significant pairs of the four interlaminar combinations only (2573 of 6937 and 2118 of 4826). The fractions need the other pairs or the spikes. No grating spikes are deposited, and nCRF spikes end 0.5 s after onset while the CCG window is 0.25 to 1 s.',blocked_by='data_missing'),
o('fig3d-pl-crf',R,'Medians 2, 2, 0 and 0 ms; sign test p = 2.3e-08, 2.2e-33, 0.52 and 0.64 (59, 248, 30 and 97 pairs).',measured=[2,2,0,0],deviations=[stored,sign]),
o('fig3d-pl-ncrf',R,'Medians 0, 0, -2.5 and 0 ms; sign test p = 0.80, 0.70, 0.11 and 0.56 (67, 82, 28 and 33 pairs).',measured=[0,0,-2.5,0],deviations=[stored,sign]),
o('fig3d-asymmetry-pen1',R,'All eight medians are within tolerance and the nCRF median is lower in each combination; rank-sum p = 2.8e-07, 7.5e-12, 0.0015 and 2.1e-06.',measured=[0.0357,-0.0038,0.0456,-0.0047,-0.0102,-0.0435,0.0118,-0.0277],deviations=[stored]),
o('fig4-interlaminar-pair-counts',R,'2573 CRF and 2118 nCRF pairs, all above 7 SD. Reading (a) matches. Reading (b) does not; the files give 434, 820, 899 and 420 CRF pairs for pen 1 to pen 4, against the printed 274, 1187, 560 and 302. The nCRF counts per recording are the printed ones. The pen 1 medians of Figure 3D come from the 434 pairs.',measured=[2573,2118],deviations=[stored,'The printed CRF counts disagree with their total; the total (reading a) matches and the counts per recording (reading b) do not.']),
]
f4={'fig4-asymmetry-4c-23':('Median 0.0278 to 0.0121, p = 2.5e-10 (300 and 429 pairs). Lower in pen 1 and pen 2; in pen 3 0.017 to 0.033 (p = 0.29). Pen 4 has no layer 2/3 neurons.',[0.0278,0.0121]),
'fig4-asymmetry-4ab-23':('Median 0.0380 to 0.0220, p = 3.3e-10 (972 and 573 pairs). By recording, pen 1 p = 7.5e-12, pen 2 lower with p = 0.066, pen 3 no shift (0.049 to 0.052, p = 0.99), pen 4 no pairs.',[0.0380,0.0220]),
'fig4-asymmetry-4c-56':('Median -0.0327 to -0.0466, p = 5.1e-06 (463 and 483 pairs). Lower in each recording with p < 0.05.',[-0.0327,-0.0466]),
'fig4-asymmetry-4ab-56':('Median -0.0176 to -0.0498, p = 3.4e-21 (838 and 633 pairs). Lower in each recording, in pen 2 with p = 0.059.',[-0.0176,-0.0498])}
for c,(n,m) in f4.items(): outs.append(o(c,R,n,measured=m,deviations=[stored]))
outs+=[
o('asymmetry-shift-each-recording',R,'Reading (b) holds. With the four combinations pooled the median falls in every recording (0.031 to -0.020, 0.013 to -0.001, 0.007 to -0.043, -0.038 to -0.090; p at most 1.5e-12). Reading (a) does not; the median is lower in 12 of the 14 comparisons that can be made, 10 of them with p < 0.05. Both pairings with layers 2/3 fail in pen 3, and pen 4 has no layer 2/3 neurons. In pen 3 the share of 2/3 pairs also falls (50 to 29%), which adds to the pooled shift; the shifts averaged with equal weight are negative in every recording (-0.041, -0.014, -0.018, -0.055).',deviations=[stored,'14 comparisons where the criterion counts 16, as pen 4 has no neurons in layers 2/3.','The paper does not say what counts as consistent; the readings of the criterion disagree, and it is met under (b).']),
o('fig4s1a-peak-lag-shift',R,'Medians 2 to 1, 1 to 1, -1 to -3 and 0 to -2 ms for 4C-2/3, 4A/B-2/3, 4C-5/6 and 4A/B-5/6; p = 2.2e-05, 1.7e-05, 6.7e-10 and 2.1e-17. The tie is decided by the mean rank (810 against 710), as the criterion says.',deviations=[stored]),
o('fig4s1b-all-pairs-shift','blocked','The files hold significant pairs only (lowest peak 7.0 SD), and the CCGs of the others cannot be computed; no grating spikes are deposited, and nCRF spikes end at 0.5 s of the 0.25 to 1 s window.',blocked_by='data_missing'),
o('fig4s1cd-stricter-criterion',R,'1334 CRF and 1236 nCRF pairs pass 10 SD. Peak lag p = 0.00065, 0.036, 5.9e-06 and 4.0e-08 (medians 1.5 to 1, 1 to 1, -1 to -3, 0 to -2 ms; the tie decided by mean rank, 468 against 432); asymmetry p = 1.3e-10, 2.3e-06, 7.0e-05 and 1.6e-07, each nCRF median lower. The flank columns of the paper\'s code (1334 and 1240 pairs) give the same.',deviations=[stored]),
o('fig5a-bown-vs-asymmetry',R,'Slope -0.315 (95% CI -0.370 to -0.260), p = 1.4e-28, R2 0.056, 2118 pairs. With indices at the orientation of the largest population response (O1 b), on the 1974 pairs whose neurons are identified, the slope is also -0.315.',measured=[-0.3155],deviations=[stored,ori]),
o('fig5a-bown-vs-asymmetry-sessions',R,'Slopes -0.517, -0.064, -0.247 and -0.197; p = 3.1e-06, 0.14, 7.6e-05 and 0.008. The result depends on the orientation the authors chose. At the orientation of the largest population response (O1 b), on identified pairs, the slope is 0.000 in pen 1 and -0.118 (p = 0.057) in pen 3; pen 2 and pen 4 use the same orientation under both. '+q,measured=[-0.517,-0.0639,-0.247,-0.197],deviations=[stored,ori]),
o('fig5b-lc-vs-asymmetry',R,'Slope 0.465 (95% CI 0.385 to 0.545), p = 2.6e-29. The stored LC index equals the ownership formula with the factors exchanged. Under O1 (b), on identified pairs, 0.562.',measured=[0.4647],deviations=[stored,ori]),
o('fig5b-lc-inconsistent-sessions',R,'Slopes -0.299, 0.333, 0.230 and 0.137; p = 0.091, 1.2e-06, 0.0056 and 0.042. Under O1 (b), on identified pairs, pen 1 is positive (0.225, p = 0.13), so the inconsistency also depends on the orientation chosen.',measured=[-0.299,0.333,0.230,0.137],deviations=[stored,ori]),
o('glm-bown-asymmetry',R,'Coefficient -0.158 (95% CI -0.221 to -0.094), p = 1.1e-06, R2 0.110, adjusted 0.107. Under O1 (b), on identified pairs, -0.072 (p = 0.022), against -0.149 for the stored index on the same pairs.',measured=[-0.1575,0.110],deviations=[stored,ori]),
o('glm-lc-asymmetry',R,'Coefficient -0.044 (95% CI -0.128 to 0.039), p = 0.30, R2 0.265, adjusted 0.263. Under O1 (b), on identified pairs, -0.014 (p = 0.72).',measured=[-0.0442,0.265],deviations=[stored,ori]),
]
def fd(kind,st,sev=None,out=None,about=None):
    d={'kind':kind}
    if about: d['about']=about
    d['statement']=st
    if sev: d['severity']=sev
    if out: d.update(notebook=NB,output=out)
    return d
finds=[
fd('data_missing','The dataset lacks the spikes during grating and receptive field mapping stimulation, the nCRF spikes from 0.5 to 1 s after onset (the CCG window is 0.25 to 1 s), and every pair that is not significant or lies outside the four interlaminar combinations. The CRF pairs carry no neuron numbers or depths. The CCGs cannot be recomputed as the paper did, and five claims cannot be tested, although the paper says that all raw data are deposited.','major','finding-data-not-deposited'),
fd('other','Ten pairs of units share 53 to 95% of the smaller unit\'s spikes within the same millisecond, where a shift by one trial leaves at most 2%. The strongest are units 89 and 91 of session 1 (95%, 16 um apart) and 110 and 125 of session 3 (90%, 72 um apart), counted from 0. This is what one neuron split in two or spikes counted twice look like; without waveforms it cannot be proved. The Methods say that double-counted spikes within 50 um were removed. Leaving out the 8 smaller units changes the selective share from 21.4 to 20.9% and the slope of Figure 5A from -0.315 to -0.314.','major','finding-shared-spikes','data'),
fd('metadata_insufficient','The orientation codes 1 to 4 have no angles, and neither the files nor the README say which code the stored indices and p-values use. Recomputing them from the spikes shows that it is 1, 2, 1 and 4 for sessions 1 to 4.','minor','finding-orientation-codes'),
fd('metadata_insufficient','The population response begins 90 to 100 ms after the labelled stimulus onset in every session, layer 4C included, which is late for V1. The files do not say whether onset is the photodiode\'s signal or the stimulus command, so absolute latencies should not be read from them. The paper\'s measures use the same time base and are not affected.','minor','finding-late-response'),
fd('metadata_error','The README gives numbers for the layers of the CCG files (2 and 3 for 4C and 4A/B, 1 and 4 for 5/6 and 2/3), and the files hold the text labels 4C, 4AB, 56 and 23. The `layer_depth` array is not described; its zero, the 4C border, is the third value in sessions 1 and 2 and the second in sessions 3 and 4.','minor'),
fd('methods_unavailable','How was each recording\'s optimal orientation chosen? The Methods say only that "we only selected the optimal orientation for each recording population". The stored indices use the orientation with the largest population response in pen 2 and pen 4, and another in pen 1 (1.49 against 1.88 spikes/s) and pen 3 (1.31 against 1.36). With the largest response instead, 51 of 152 neurons of pen 3 are selective in place of 28, and its median index is 0.294 in place of -0.175. The slope of ownership on asymmetry becomes 0.000 in pen 1 and -0.118 (p = 0.057) in pen 3. If the gratings decided it, their responses would show it.'),
fd('methods_unavailable','Was the unimodality of the index distributions tested, and how are their tails defined? The Results say that they "generally appeared unimodal". Which neurons and recordings are the four examples of Figure 2C and D?'),
fd('paper_inconsistency','The CRF pairs printed for each recording (274, 1187, 560 and 302) sum to 2323, not to the printed total of 2573. The deposited file holds 434, 820, 899 and 420, which sum to 2573.'),
fd('paper_inconsistency','The 8.4% of selective neurons printed for pen 4 is its count, 15, divided by 179, the size of pen 2. Of its own 148 neurons it is 10.1%.'),
fd('selection_undocumented','52 of the 621 neurons called V1 neurons are labelled white matter in the files, 10 of the 133 selective ones among them. The paper counts them in the totals, says that each neuron was assigned to one of four compartments, and leaves them out of the counts by compartment without saying so.',about='paper'),
fd('other','The shift of asymmetry is said to be consistent across individual recordings. Pen 4 has no neurons in layers 2/3, which the text does not say, and in pen 3 neither pairing with layers 2/3 shifts (p = 0.29 and 0.99).',about='paper'),
fd('other','Ownership is called dependent on local contrast when the main effect of contrast is significant, which tests whether the rate depends on contrast. By the side by contrast interaction, which tests whether ownership does, 79 selective neurons depend on contrast and 54 do not, against the printed 96 and 37.',about='paper'),
fd('code_mismatch','The published bo_modulation_index.m loops over `idx` and loads files with `idx_session`, which it never defines, so it does not run as published. The code for the ownership index, its ANOVA, the choice of orientation and the choice of trials is not in the repository.'),
]
order=[c['id'] for c in yaml.safe_load(open('claims/zhu-2026.yaml'))['claims']]
outs.sort(key=lambda x:order.index(x['claim']))
keys=('claim','outcome','blocked_by','notebook','output','measured','assumed','notes','deviations')
outs=[{k:x[k] for k in keys if k in x} for x in outs]
rec={'schema_version':3,'id':'zhu-2026-01','datasets':[{'archive':'dryad','id':'7m0cfxq94','version':'414567','doi':'10.5061/dryad.7m0cfxq94','relation':'primary'}],
'paper':'doi:10.7554/elife.103255','date':'2026-12-25','entry':'zhu-2026',
'provenance':{'kind':'agent','accountable':{'name':'CatalystNeuro'},'agent':{'harness':'Claude Code','model':'claude-opus-5-6','protocol':'pilot-20'},'runner':{'platform':'GitHub Actions','url':'https://github.com/encorescience/encore-registry/actions/runs/51847961614'}},
'outcomes':outs,'findings':finds}
class D(yaml.SafeDumper):
    def ignore_aliases(self,d): return True
open('attempts/zhu-2026-01.yaml','w').write(yaml.dump(rec,Dumper=D,sort_keys=False,width=105,allow_unicode=True))
PYEOF
uv run --no-project --with pyyaml python $TMPDIR/w/rec.py
grep -niE "—|–|\brather\b" entries/zhu-2026/{README.md,v1flow.py,reproduce_zhu_2026.ipynb,entry.yaml} attempts/zhu-2026-01.yaml | head
python tools/entry.py all entries/zhu-2026 2>&1 | tail -15 && python tools/entry.py handover entries/zhu-2026; git status --short | grep -v '^?? \.'; date -u
```

```
Installed kernelspec registry-zhu-2026 in executed/zhu-2026/.venv/share/jupyter/kernels/registry-zhu-2026
0 error(s)
pass  reproduce_zhu_2026.ipynb  (37 s)
wrote executed/zhu-2026/handover
 M tools/build_site.py
 M tools/site_assets/app.css
 M tools/site_assets/list.js
?? attempts/zhu-2026-01.yaml
?? entries/zhu-2026/
?? scripts
Fri Dec 25 21:40:49 UTC 2026
```

**Agent**

One sentence about the late response is too strong: pen 2 has a small bump at 20 to 60 ms. I'll correct it and rerun so the executed copy and handover match.

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
s=open('cells.py').read()
a="layer 4C included, and nothing is seen from 50 to 90 ms."
assert a in s
s=s.replace(a,"layer 4C included, with no rise from 60 to 90 ms (pen 2 has a small bump from 20 to 60 ms).")
open('cells.py','w').write(s)
E
uv run --no-project --with nbformat --with pyyaml python build.py cells.py summary.md
cd  python tools/entry.py all entries/zhu-2026 2>&1 | tail -3 && python tools/entry.py handover entries/zhu-2026
python3 $TMPDIR/w/dump.py $TMPDIR/w > $TMPDIR/w/out2.txt; diff <(grep -v '^$' $TMPDIR/w/out.txt) <(grep -v '^$' $TMPDIR/w/out2.txt) | head; ls -la scripts | head -5; git log --oneline -2 -- scripts; ls entries/zhu-2026 executed/zhu-2026/handover; date -u
```

```
Installed kernelspec registry-zhu-2026 in executed/zhu-2026/.venv/share/jupyter/kernels/registry-zhu-2026
0 error(s)
pass  reproduce_zhu_2026.ipynb  (36 s)
wrote executed/zhu-2026/handover
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 25 21:06 scripts
entries/zhu-2026:
README.md
__pycache__
entry.yaml
reproduce_zhu_2026.ipynb
requirements.in
requirements.lock.txt
v1flow.py

executed/zhu-2026/handover:
reproduce_zhu_2026.ipynb
v1flow.py
zhu-2026.yaml
Fri Dec 25 21:42:26 UTC 2026
```

**Agent calls Bash**

```bash
git check-ignore entries/zhu-2026/__pycache__ executed/zhu-2026 || ls entries/zhu-2026/__pycache__
```

```
entries/zhu-2026/__pycache__
executed/zhu-2026
```

**Agent**

The author run for zhu-2026 is finished: 23 of the 28 claims are reproduced and 5 are blocked because the data are missing. The entry passes its checks with 0 errors and is ready for the verifier. I committed nothing.

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| fig1c-crfs-overlap | blocked, data missing | no mapping responses |
| fig1d-orientation-column | blocked, data missing | no grating responses |
| fig2cd-example-neurons | reproduced, assumed | four sets of neurons fit every printed value |
| fig2e-bown-fraction | reproduced | 133 of 621 (21.4%) |
| bown-all-compartments | reproduced | chi-square 4.78, p = 0.19 |
| bown-local-contrast-dependence | reproduced | 96 and 37 |
| fig2e-unimodal-continuum | reproduced, assumed | dip test p from 0.15 to 0.99 |
| fig2e-shared-side-preference | reproduced | medians 0.137, 0.075, -0.175, 0.102 |
| fig3ab-lag-distance-and-order | blocked, data missing | the layer 4 lead over layers 2/3 holds; the distance part cannot be tested |
| significant-ccg-fraction | blocked, data missing | only significant pairs deposited |
| fig3d-pl-crf | reproduced | 2, 2, 0, 0 ms |
| fig3d-pl-ncrf | reproduced | 0, 0, -2.5, 0 ms |
| fig3d-asymmetry-pen1 | reproduced | all 8 medians within tolerance |
| fig4-interlaminar-pair-counts | reproduced | 2573 and 2118 |
| fig4-asymmetry (4 claims) | reproduced | all 8 medians within tolerance |
| asymmetry-shift-each-recording | reproduced | holds with combinations pooled; 12 of 14 one by one |
| fig4s1a-peak-lag-shift | reproduced | all 4 tests significant |
| fig4s1b-all-pairs-shift | blocked, data missing | only significant pairs deposited |
| fig4s1cd-stricter-criterion | reproduced | all 8 tests significant |
| fig5a (pooled, sessions) | reproduced | pooled slope -0.315 |
| fig5b (pooled, sessions) | reproduced | pooled slope 0.465 |
| glm-bown-asymmetry | reproduced | -0.158, R2 0.110 |
| glm-lc-asymmetry | reproduced | -0.044, p = 0.30, R2 0.265 |

The ownership results are computed from the deposited spikes. The CCG results start from the paper's stored raw CCGs of pairs it had already selected. They check the measures and statistics, not how the CCGs were computed.

## 2. Findings, assumptions and questions

**Dataset**
- **Missing data (major):** there are no grating or mapping spikes, no spikes after 0.5 s, and no non-significant pairs.
- **Shared spikes (major):** ten unit pairs share 53 to 95% of the smaller unit's spikes to the millisecond. They may be double-counted neurons, but this cannot be proved from the files. Removing the smaller units barely changes the results.
- **Minor:**
  - The orientation codes have no angles.
  - Responses begin 90 to 100 ms after the labelled onset.
  - The README's layer labels do not match the files.

**Paper**
- The printed CRF pair counts per recording do not sum to the printed total; the files' counts do.
- The 8.4% for pen 4 is its count divided by pen 2's size; its own fraction is 10.1%.
- 52 of the 621 neurons are labelled white matter.
- Pen 4 has no layer 2/3 neurons.
- The paper calls ownership contrast-dependent from the main effect of contrast. The interaction gives 79 and 54, not 96 and 37.
- One published script does not run as written.

**Assumptions**
- The four example neurons are looked for among the 621 by their printed values.
- Unimodality is judged by a dip test.

**Questions for the paper's authors**
- **How was each recording's optimal orientation chosen?** This matters most. In pens 1 and 3 it is not the one with the largest population response. Using that one, the ownership slope is 0.000 in pen 1 and -0.118 (p = 0.057) in pen 3. The pooled slope does not change.
- Was unimodality tested, and how are the tails defined?
- Which neurons are the four examples?

I asked no reader questions.

## 3. Protocol points

1. "Stream the data, do not read local paths" conflicts with Dryad's staged files. I followed `docs/archives/dryad.md`.
2. The protocol does not say how to treat stored intermediate results. I recomputed what I could and recorded the rest as a deviation.
3. It does not say whether a claim is `assumed` when the authors' stored values settle a choice the paper leaves open. I did not mark these, and I showed the other reading as a variant.
4. It does not cover a claim with one testable half. I blocked fig3ab and reported the half that holds.
5. A criterion can count comparisons the data cannot supply (16, where 14 exist). I judged those available and recorded a deviation.
6. It is unclear whether a printed count that disagrees with the files is about the data or the paper. I filed the CRF counts under the paper, because its own numbers do not add up.
7. The severity table lists a unit deposited twice as `critical`, but caps unproven problems at `major`. I used `major`.

## 4. Runtime and failures

The notebook runs in about 36 s, and the whole session took about 15 minutes. Two notebook builds and one run failed on syntax errors of mine, since fixed. The final run is clean. No random numbers are used.

The files are `entries/zhu-2026/`, `attempts/zhu-2026-01.yaml` and the handover in `executed/zhu-2026/handover/`. The changes to `tools/build_site.py` and `tools/site_assets/` were there before I started, and I left them alone. Sandbox placeholders such as `scripts` and `.bashrc` also show as untracked and should not be committed.

## End of run

43 turns, 15 minutes, $4.48 at API prices, result: success.
