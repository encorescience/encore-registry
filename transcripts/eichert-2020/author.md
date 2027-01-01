# eichert-2020 · author · run 52914564455

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper; wc docs/*.md README.md claims/eichert-2020.yaml paper/*; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/eichert-2020.yaml docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (61.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f70699c1-85b4-4a20-86ed-36b09d49d295/tool-results/byr983s81.txt

Preview (first 2KB):
# Claims for Eichert, Papp, Mars & Watkins (2020), "Mapping Human Laryngeal Motor Cortex during
# Vocalization", Cerebral Cortex, doi:10.1093/cercor/bhaa182, on OpenNeuro ds002634.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC7610685, JATS flattened to text: main text,
# Methods, legends) and the supplement (EMS122731-supplement-Supplementary_Data.docx: Figures S1 to
# S3, Table S1, ROI definitions). The images of main Figures 1 to 5 were not supplied; what is said of
# them comes from the text and legends. The supplement is not in the text the quote checker reads, so
# findings stated only there carry an "inferred" note, or, where the main text states part of the
# finding, a quote of that part with the supplement named under source.
#
# Code read: git.fmrib.ox.ac.uk/neichert/project_larynx at 844974f (single commit, 2020-07-07):
# breathing traces, audio scoring, count maps (func_task_surf.sh), individual peaks (func_ROIs.sh),
# reliability, MPM surface mapping, Figure 5 values (func_plot_MPM_values.py), statistics
# (mpm_stats.r). It holds no FEAT design files, no ROI masks, no script that reads values out at the
[... 11 more lines not kept]
```

Result: not kept, because it reads the paper's text.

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
 "file_path": "claims/eichert-2020.yaml",
 "limit": 370
}
```

```
1	# Claims for Eichert, Papp, Mars & Watkins (2020), "Mapping Human Laryngeal Motor Cortex during
2	# Vocalization", Cerebral Cortex, doi:10.1093/cercor/bhaa182, on OpenNeuro ds002634.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the full text as served by PubMed Central (PMC7610685, JATS flattened to text: main text,
7	# Methods, legends) and the supplement (EMS122731-supplement-Supplementary_Data.docx: Figures S1 to
8	# S3, Table S1, ROI definitions). The images of main Figures 1 to 5 were not supplied; what is said of
9	# them comes from the text and legends. The supplement is not in the text the quote checker reads, so
10	# findings stated only there carry an "inferred" note, or, where the main text states part of the
11	# finding, a quote of that part with the supplement named under source.
12	#
13	# Code read: git.fmrib.ox.ac.uk/neichert/project_larynx at 844974f (single commit, 2020-07-07):
14	# breathing traces, audio scoring, count maps (func_task_surf.sh), individual peaks (func_ROIs.sh),
15	# reliability, MPM surface mapping, Figure 5 values (func_plot_MPM_values.py), statistics
16	# (mpm_stats.r). It holds no FEAT design files, no ROI masks, no script that reads values out at the
17	# peaks, and no discriminant analysis. func_ROIs.sh as published lacks a closing "fi" and does not run.
18	# Subject numbers differ between scripts: func_task_surf.sh lists 01 to 21 without 10, the others 01 to
19	# 20, so "subject 19" of the Figure 5 code need not be sub-19 of the dataset.
20	# Seen of the dataset: its title and the registry's archive record, which names two tasks (ArtVoc and
[... 350 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/eichert-2020.yaml",
 "offset": 371
}
```

```
371	    dorsal gyral activation when contrasting the "covert speech" condition, which involved instructed
372	    breathing, but with no overt movement, to the resting baseline with normal breathing
373	  expected:
374	  - {quantity: breathing only against rest x, value: 55, tolerance: 5, unit: mm}
375	  - {quantity: breathing only against rest y, value: 0, tolerance: 5, unit: mm}
376	  - {quantity: breathing only against rest z, value: 43, tolerance: 5, unit: mm}
377	  criterion: Breathing only against rest (task 2) and covert speech against rest (task 1), M1 and M2. The
378	    paper does not say which group map gave the coordinate, or at what threshold. Readings are (a) the
379	    volumetric group map of M3 at z > 3.5 and (b) the count maps of M4 at n > 4, with individual maps cut
380	    at z = 1.96 for breathing only (Figure S1 legend; func_task_surf.sh). Reproduced when, under one
381	    reading, both contrasts activate the right dorsal precentral gyrus (z 30 to 50, as in O2) and the
382	    breathing maximum there is within tolerance (O3); partially reproduced when both activate it but the maximum is not.
383	- id: figs1-vowel-gyral-is-breathing
384	  statement: Vowel production shows the dorsal gyral activity only against rest. Against breathing only,
385	    just the sulcal part of the dorsal activity remains, at MNI (43, -13, 38), which suggests that the
386	    gyral part is related to breathing and not specific to the larynx.
387	  source: Discussion, paragraph on Brown et al. (2008); Supplementary Figure S1B
388	  quote: We also find this dorsal gyral activity during vowel production, but only when we assess it
389	    relative to the resting baseline with normal breathing ... When we assess vowel production relative to
390	    the "breathing only" activity, only the sulcal portion of the dorsal activity, which we also found in
[... 365 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhaa182.txt"
}
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; cat docs/design.md
```

Result: not kept, because it reads the paper's text.

```
# OpenNeuro

- **Datasets.** An OpenNeuro dataset, named by its accession number:
  `https://openneuro.org/datasets/ds002778` is `OPENNEURO:ds002778`, in folders
  `openneuro-ds002778`. Every dataset is in BIDS, mostly human MRI, EEG, MEG
  and iEEG. The registry's list, `targets/openneuro.json`, is built from
  chosen accession numbers by `tools/build_openneuro_targets.py`, which reads
  each snapshot's metadata and file tree from OpenNeuro's GraphQL API and
  records its layout (how many files of each BIDS kind, with their sizes),
  the BIDS validator's errors, whether it has events files and derivatives,
  and its top-level files with their checksums; for now it holds three
  datasets with a paper in PubMed Central, one each of scalp EEG, iEEG and
  fMRI, to test the pipeline on OpenNeuro. A dataset names its paper in
  several places, none required: the paper DOI fields of OpenNeuro's metadata
  (`associatedPaperDOI`, and `openneuroPaperDOI`, which is often a whole
  citation), and `ReferencesAndLinks` and `HowToAcknowledge` in
  `dataset_description.json`, as DOIs, PubMed links, journal links or bare
  citations. The builder reads DOIs, PubMed ids and Nature links from all of
  them; otherwise give the paper's DOI to the builder (`<id>=<paper DOI>`).
- **Versions.** A snapshot, tagged `1.0.5` (older datasets also have
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; ls -R entries/fouke-2025 | head -50; cat attempts/fouke-2025-01.yaml | cut -c1-1500; nproc; free -g; df -h .
```

```
<persisted-output>
Output too large (46KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f70699c1-85b4-4a20-86ed-36b09d49d295/tool-results/bgefwro47.txt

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
cd  echo $TMPDIR; mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import requests,json,sys,os,collections,re
q='{ snapshot(datasetId: "ds002634", tag: "3.0.0") { tag created description { Name ReferencesAndLinks HowToAcknowledge DatasetDOI} files(recursive: true) { filename size annexed directory id urls } } }'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}); d=r.json()
json.dump(d,open(os.environ["TMPDIR"]+"/w/files.json","w"))
s=d["data"]["snapshot"]; print(s["description"],s["created"])
f=[x for x in s["files"] if not x["directory"]]
print(len(f),sum(x["size"] or 0 for x in f)/1e9)
c=collections.defaultdict(list)
for x in f: c[re.sub(r"sub-\d+","sub-XX",x["filename"])].append(x["size"])
for k,v in sorted(c.items()): print(len(v),round(sum(v)/len(v)/1e6,3),k)
q='{ dataset(id:"ds002634"){ snapshots{tag created} } }'
print(requests.post("https://openneuro.org/crn/graphql",json={"query":q}).text)
E
python3 $TMPDIR/w/ls.py | head -400; date -u
```

```
/tmp/claude-1001
Traceback (most recent call last):
  File "/tmp/claude-1001/w/ls.py", line 1, in <module>
    import requests,json,sys,os,collections,re
ModuleNotFoundError: No module named 'requests'
Thu Dec 31 06:25:03 UTC 2026
```

**Agent calls Bash**

```bash
cd  ls -la entries/fouke-2025; cat entries/fouke-2025/{entry.yaml,requirements.in}; head -c 9000 attempts/fouke-2025-01.yaml; nproc; free -g; df -h . $TMPDIR; cat papers/datasets/eichert-2020.yaml; ls papers/author-notes questions | head -30; python3 -V; which docker R fslversion flirt
```

```
Exit code 1
total 156
drwxr-xr-x   2 runner runner  4096 Dec 31 06:17 .
drwxr-xr-x 760 runner runner 32768 Dec 31 06:17 ..
-rw-r--r--   1 runner runner  2144 Dec 31 06:17 README.md
-rw-r--r--   1 runner runner   907 Dec 31 06:17 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 31 06:17 omr.py
-rw-r--r--   1 runner runner 79403 Dec 31 06:17 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 31 06:17 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 31 06:17 requirements.lock.txt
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
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv venv -q --python 3.12 v && . v/bin/activate && uv pip install -q numpy scipy pandas nibabel requests fsspec aiohttp matplotlib nilearn statsmodels 2>&1 | tail -3; python ls.py; date -u
```

```
{'Name': 'Project_larynx', 'ReferencesAndLinks': ['Eichert et al. 2020, eLife: https://elifesciences.org/articles/53232', 'Eichert et al. 2020, Cerebral Cortex: https://doi.org/10.1093/cercor/bhaa182', 'Eichert et al. 2020, Brain Struct Funct: https://doi.org/10.1007/s00429-020-02180-w'], 'HowToAcknowledge': "Data in this repository has been used in multiple projects.\nWhen using this dataset, please include the following message: 'This data was obtained from the OpenNeuro database under the accession number ds002634'.\n,Please also reference the relevant data papers, as indicated in the README file, depending on which data you use.", 'DatasetDOI': '10.18112/openneuro.ds002634.v3.0.0'} 2020-12-18T15:48:57.000Z
984 30.820774947
1 0.0 .bidsignore
1 0.0 .datalad/.gitattributes
1 0.0 .datalad/config
1 0.0 .gitattributes
1 0.0 CHANGES
1 0.006 README
1 0.001 dataset_description.json
1 0.01 derivatives/group/anat/dorsal_mask_L.nii.gz
1 0.01 derivatives/group/anat/dorsal_mask_R.nii.gz
1 3.649 derivatives/group/anat/group.L.inflated.164k_fs_LR.surf.gii
1 0.742 derivatives/group/anat/group.L.inflated.32k_fs_LR.surf.gii
1 3.526 derivatives/group/anat/group.R.inflated.164k_fs_LR.surf.gii
1 0.73 derivatives/group/anat/group.R.inflated.32k_fs_LR.surf.gii
1 0.689 derivatives/group/anat/group_T1vsT2_avg_L.164k_fs_LR.func.gii
1 0.723 derivatives/group/anat/group_T1vsT2_avg_R.164k_fs_LR.func.gii
1 0.714 derivatives/group/anat/group_thickness_avg_L.164k_fs_LR.func.gii
1 0.745 derivatives/group/anat/group_thickness_avg_R.164k_fs_LR.func.gii
1 0.089 derivatives/group/anat/sulci/anatomical_quantifications.csv
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > d.py <<'E'
import json,os,io,requests,pandas as pd,nibabel as nib,gzip,numpy as np
W=os.environ.get("TMPDIR","/tmp/claude-1001")+"/w/"
F={x["filename"]:x for x in json.load(open(W+"files.json"))["data"]["snapshot"]["files"]}
def get(n):
    r=requests.get(F[n]["urls"][0]); r.raise_for_status(); return r.content
def gii(n): return nib.gifti.GiftiImage.from_bytes(get(n))
def nii(n):
    b=get(n); return nib.Nifti1Image.from_bytes(gzip.decompress(b) if n.endswith("gz") else b)
E
cat > a.py <<'E'
from d import *
for n in ["README","CHANGES","dataset_description.json","task-ArtVoc_events.json","task-Factorial_events.json","sub-01/func/sub-01_task-ArtVoc_events.tsv","sub-01/func/sub-01_task-Factorial_events.tsv","sub-01/func/sub-01_task-ArtVoc_bold.json","sub-01/fmap/sub-01_phasediff.json"]:
    print("=====",n); print(get(n).decode())
print([n for n in F if n.startswith("sub-") and n.count("/")==0])
E
python a.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > b.py <<'E'
from d import *
for n in F:
    if n.endswith(".csv"):
        b=get(n); t=pd.read_csv(io.BytesIO(b)); print("=====",n,t.shape); print(t.head(12).to_string()[:3000])
        print({c:(t[c].unique()[:30].tolist() if t[c].nunique()<30 else t[c].nunique()) for c in t.columns})
s="sub-01"
for n in F:
    if (n.startswith("derivatives/sub-01/") or "group/" in n) and n.endswith(".gii"):
        g=gii(n); print(n,[ (a.data.shape,a.intent,a.meta.get("Name"),a.data.dtype, np.unique(a.data).size, float(np.nanmin(a.data)),float(np.nanmax(a.data)), int((a.data!=0).sum())) for a in g.darrays][:12], g.labeltable.get_labels_as_dict() if g.labeltable.labels and len(g.labeltable.labels)<60 else "")
    if n.startswith("derivatives/group") and n.endswith("nii.gz") and ("func" in n or "mask" in n):
        i=nii(n);x=i.get_fdata(); print(n,i.shape,i.header.get_zooms(),x.min(),x.max(),(x!=0).sum())
import pickle
E
python b.py
```

```
===== README
# General information:
- Data in this repository has been acquired as part of Nicole Eichert's PhD project at the University of Oxford, which was supervised by Rogier B. Mars and Kate E. Watkins.

- Funding for this project was provided by the Wellcome Trust [203730/Z/16/Z]

- Data in this repository has been used in multiple projects that involved different collaborators. For project-specific authorship and acknowledgements, please refer to the relevant references.

- Main data papers:
    - Eichert N, Robinson EC, Bryant KL, Jbabdi S, Jenkinson M, Li L, Krug K, Watkins KE, Mars RB. 2020. Cross-species cortical alignment identifies different types of anatomical reorganization in the primate temporal lobe. eLife 9. doi:10.7554/eLife.53232
    - Eichert N, Papp D, Mars RB, Watkins KE. 2020. Mapping Human Laryngeal Motor Cortex during Vocalization. Cerebral Cortex 30:6254–6269. doi:10.1093/cercor/bhaa182
    - Eichert N, Watkins KE, Mars RB, Petrides M. 2020. Morphological and functional variability in central and subcentral motor cortex of the human brain. Brain Structure and Function (accepted). doi:10.1007/s00429-020-02180-w

- not all scripts in the related code repositories run directly on the OpenNeuro dataset because it does not contain all intermediate data

- all missing intermediate data can, in principle, be reconstructed using the provided code, but file paths might have to be adapted

# Data related to Eichert et al. 2020 eLife:
- related processing code and result scene files can be found at [https://git.fmrib.ox.ac.uk/neichert/project_msm](https://git.fmrib.ox.ac.uk/neichert/project_msm/-/tree/master/)
- relevant data are subfolder /dwi, surface reconstructions and T1w/T2w myelin maps
[... 412 more lines not kept]
```

```
===== derivatives/group/mpm/mpm_ROIs_zvals.csv (759, 6)
   hemi              ROI     map     value        colour_ROI        colour_map
0     L   dorsal\nlarynx  T1vsT2  3.623463           [0 0 1]  [0.68 0.5  0.  ]
1     R   dorsal\nlarynx  T1vsT2  2.604203           [0 0 1]  [0.68 0.5  0.  ]
2     L              lip  T1vsT2  2.303140     [0.  0.7 0. ]  [0.68 0.5  0.  ]
3     R              lip  T1vsT2  2.257508     [0.  0.7 0. ]  [0.68 0.5  0.  ]
4     L           tongue  T1vsT2  1.375441  [1.   0.37 0.34]  [0.68 0.5  0.  ]
5     R           tongue  T1vsT2  2.566225  [1.   0.37 0.34]  [0.68 0.5  0.  ]
6     L  ventral\nlarynx  T1vsT2  1.232630     [0.  0.6 1. ]  [0.68 0.5  0.  ]
7     R  ventral\nlarynx  T1vsT2  1.490317     [0.  0.6 1. ]  [0.68 0.5  0.  ]
8     L       precentral  T1vsT2  0.323194     [0.  0.6 1. ]  [0.68 0.5  0.  ]
9     R       precentral  T1vsT2  1.604005     [0.  0.6 1. ]  [0.68 0.5  0.  ]
10    L   dorsal\nlarynx  T1vsT2  0.778930           [0 0 1]  [0.68 0.5  0.  ]
11    R   dorsal\nlarynx  T1vsT2 -0.336535           [0 0 1]  [0.68 0.5  0.  ]
{'hemi': ['L', 'R'], 'ROI': ['dorsal\nlarynx', 'lip', 'tongue', 'ventral\nlarynx', 'precentral'], 'map': ['T1vsT2', 'MT', 'R1', 'R2s_OLS'], 'value': 755, 'colour_ROI': ['[0 0 1]', '[0.  0.7 0. ]', '[1.   0.37 0.34]', '[0.  0.6 1. ]'], 'colour_map': ['[0.68 0.5  0.  ]', '[0 0 1]', '[1.   0.37 0.34]', '[0.  0.7 0. ]']}
===== derivatives/group/mpm/mpm_ROIs_zvals_gr_2.csv (663, 6)
   hemi              ROI     map     value        colour_ROI        colour_map
0     L   dorsal\nlarynx  T1vsT2  3.536160           [0 0 1]  [0.68 0.5  0.  ]
1     R   dorsal\nlarynx  T1vsT2  2.544642           [0 0 1]  [0.68 0.5  0.  ]
2     R              lip  T1vsT2  2.207383     [0.  0.7 0. ]  [0.68 0.5  0.  ]
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > c.py <<'E'
from d import *
import fsspec,pickletools,scipy.io as sio,collections
def hdr(n):
    with fsspec.open(F[n]["urls"][0],block_size=2**16) as f:
        b=f.read(20000)
    import zlib
    if n.endswith("gz"): b=zlib.decompressobj(31).decompress(b)
    return nib.Nifti1Header.from_fileobj(io.BytesIO(b),check=False)
ev={}
for t in ["ArtVoc","Factorial"]:
  for s in range(1,21):
    n=f"sub-{s:02d}/func/sub-{s:02d}_task-{t}_bold.nii.gz"; h=hdr(n)
    e=get(n.replace("bold.nii.gz","events.tsv")).decode(); ev.setdefault((t,e),[]).append(s)
    print(t,s,h.get_data_shape(),h.get_zooms(),h.get_data_dtype(),F[n]["size"],h["scl_slope"],np.round(h.get_best_affine()[:3,3],1))
for k,v in ev.items(): print(k[0],v,collections.Counter(l.split("\t")[2] for l in k[1].strip().split("\n")[1:]), k[1][:80].replace("\n","|"))
b=get("derivatives/sub-01/beh/sub-01_breathing-traces.pkl")
ops=list(pickletools.genops(b)); print([ (o.name,a) for o,a,p in ops if o.name in("GLOBAL","STACK_GLOBAL","SHORT_BINUNICODE","BINUNICODE")][:80]); 
m=sio.loadmat(io.BytesIO(get("sub-01/beh/sub-01_biopac.mat")))
for k,v in m.items(): print(k, getattr(v,"shape",v), getattr(v,"dtype",""), v.ravel()[:5] if hasattr(v,"ravel") else "")
E
python c.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import zipfile,re
z=zipfile.ZipFile("paper/10.1093-cercor-bhaa182.supp-EMS122731-supplement-Supplementary_Data.docx")
x=z.read("word/document.xml").decode()
x=re.sub(r"</w:p>","\n",x); print(re.sub(r"<[^>]+>","",x)); print([ (i.filename,i.file_size) for i in z.infolist()])
E
for u in https://git.fmrib.ox.ac.uk/neichert/project_larynx/-/tree/master https://pypi.org/simple/antspyx/ https://templateflow.s3.amazonaws.com/tpl-fsLR/template_description.json https://osf.io https://raw.githubusercontent.com/nilearn/nilearn/main/README.rst https://templateflow.s3.amazonaws.com/?prefix=tpl-fsLR; do echo $u; curl -s -o /dev/null -m 20 -w "%{http_code}\n" "$u"; done
```

```
ArtVoc 1 (90, 90, 60, 625) (np.float32(2.4), np.float32(2.4), np.float32(2.3999999), np.float32(0.8)) float32 565981243 0.0 [111.9 -96.5 -83.7]
ArtVoc 2 (90, 90, 60, 625) (np.float32(2.4), np.float32(2.4), np.float32(2.3999999), np.float32(0.8)) float32 567837350 0.0 [110.  -87.6 -62. ]
ArtVoc 3 (90, 90, 60, 625) (np.float32(2.4), np.float32(2.4), np.float32(2.4), np.float32(0.8)) float32 581429800 0.0 [111.8 -83.  -56.6]
ArtVoc 4 (90, 90, 60, 625) (np.float32(2.4), np.float32(2.4), np.float32(2.4), np.float32(0.8)) float32 577030803 0.0 [106.7 -84.2 -74.9]
ArtVoc 5 (90, 90, 60, 625) (np.float32(2.4), np.float32(2.4), np.float32(2.3999999), np.float32(0.8)) float32 554196468 0.0 [ 110.4  -89.3 -112.4]
ArtVoc 6 (90, 90, 60, 625) (np.float32(2.4), np.float32(2.4), np.float32(2.3999999), np.float32(0.8)) float32 570349296 0.0 [106.1 -93.2 -62.7]
ArtVoc 7 (90, 90, 60, 625) (np.float32(2.4), np.float32(2.4), np.float32(2.4), np.float32(0.8)) float32 583797226 0.0 [ 105.9  -78.8 -134.5]
ArtVoc 8 (90, 90, 60, 625) (np.float32(2.4), np.float32(2.4), np.float32(2.3999999), np.float32(0.8)) float32 612004119 0.0 [109.3 -88.3 -45.9]
ArtVoc 9 (90, 90, 60, 625) (np.float32(2.4), np.float32(2.4), np.float32(2.3999999), np.float32(0.8)) float32 560950298 0.0 [106.  -97.3 -67.4]
ArtVoc 10 (90, 90, 60, 625) (np.float32(2.4), np.float32(2.4), np.float32(2.4), np.float32(0.8)) float32 549428664 0.0 [105.2 -80.8 -98.3]
ArtVoc 11 (90, 90, 60, 625) (np.float32(2.4), np.float32(2.4), np.float32(2.3999999), np.float32(0.8)) float32 534744977 0.0 [109.8 -92.3 -58.3]
ArtVoc 12 (90, 90, 60, 625) (np.float32(2.4), np.float32(2.4), np.float32(2.4), np.float32(0.8)) float32 566998326 0.0 [107.2 -93.2 -85.6]
ArtVoc 13 (90, 90, 60, 625) (np.float32(2.4), np.float32(2.4), np.float32(2.3999999), np.float32(0.8)) float32 556287374 0.0 [107.3 -83.3 -78.6]
ArtVoc 14 (90, 90, 60, 625) (np.float32(2.4), np.float32(2.4), np.float32(2.3999999), np.float32(0.8)) float32 575217345 0.0 [106.7 -87.  -89.9]
Art
[... 39 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f70699c1-85b4-4a20-86ed-36b09d49d295/tool-results/bfr3k27lv.txt; tail -c +1900 $f | head -c 16000; echo; tail -20 $f | cut -c1-300
```

```
plicit breathing instruction (these are also shown in Figure 3B). 


Task activations in supplementary motor area 

The two main contrasts for articulation and vocalization - at a lower voxel-wise threshold of z &gt; 2 - revealed activity bilaterally in SMA (Figure S2). A somatotopic arrangement was observed with vocalization activating a more anterior and more dorsal part of cortex. The representations of the effectors during the basic localizer task also show a clear somatotopy: In dorsal-to-ventral direction we first find the representation of the larynx, which is also most anterior, then of the lip and then of the tongue. Only one single representation of the larynx was found in SMA in both the main contrast for vocalization and in the vowel condition. 

The location of the representation of the speech effectors is in line with previous accounts in the literature ADDIN CSL_CITATION {"citationItems":[{"id":"ITEM-1","itemData":{"DOI":"10.1093/cercor/6.3.342","ISSN":"10473211","PMID":"8670662","abstract":"Our goal in this review is to provide an anatomical framework for the analysis of the motor functions of the medial wall of the hemisphere in humans and laboratory primates. Converging evidence indicates that this region of the frontal lobe contains multiple areas involved in motor control. In the monkey, the medial wall contains four promotor areas that project directly to both the primary motor cortex and the spinal cord. These are the supplementary motor area (SMA) on the superior frontal gyrus and three motor areas buried within the cingulate sulcus. In addition, there is evidence that a fifth motor field, the pre-SMA, lies rostral to the SMA proper. Recent physiological observations provide evidence for functional differences among these motor fields. In the human, no consensus exists on the number of distinct motor fields on the medial wall. In this review, we summarize the results of positron emission tomography (PET) studies that examined functional activa
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; mkdir -p code; for f in "" ; do curl -s -m 25 "https://git.fmrib.ox.ac.uk/api/v4/projects/neichert%2Fproject_larynx/repository/tree?recursive=true&per_page=100&ref=844974f" | head -c 5000; done; echo; curl -s -m 20 -I https://git.fmrib.ox.ac.uk/neichert/project_larynx | head -5; curl -s -m 20 "https://templateflow.s3.amazonaws.com/?prefix=tpl-fsLR/&max-keys=400" | grep -o "<Key>[^<]*" | cut -c6-; curl -s -m 20 "https://templateflow.s3.amazonaws.com/?prefix=tpl-fsaverage/&max-keys=400" | grep -o "<Key>[^<]*" | cut -c6-; nslookup pypi.org | tail -2
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; uv pip install -q antspyx 2>&1 | tail -2; python -c "import ants;print(ants.__version__)"; python - <<'E'
from d import *
import time,zlib,threading
n="sub-01/func/sub-01_task-ArtVoc_bold.nii.gz"
t=time.time(); r=requests.get(F[n]["urls"][0],stream=True); k=0; d=zlib.decompressobj(31); td=0
for c in r.iter_content(1<<20):
    k+=len(c); a=time.time(); d.decompress(c); td+=time.time()-a
    if k>2e8: break
print("200MB",time.time()-t,"of which gunzip",td)
E
```

```
0.6.3
200MB 2.3412177562713623 of which gunzip 1.7655022144317627
Shell cwd was reset to
```

**Agent**

Downloads run at about 85 MB/s per stream, so re-analysing all 40 BOLD runs is feasible. Next: the supplement's ROI rules and the authors' code.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import zipfile,re
z=zipfile.ZipFile("paper/10.1093-cercor-bhaa182.supp-EMS122731-supplement-Supplementary_Data.docx")
x=z.read("word/document.xml").decode()
x=re.sub(r"<w:instrText[^>]*>.*?</w:instrText>","",x,flags=re.S)
x=re.sub(r"</w:p>","\n",x); x=re.sub(r"<[^>]+>","",x); x=re.sub(r"ADDIN CSL_CITATION \{.*?citation\.json\"\}","",x); i=x.find("Taken together"); 
i=x.find("Figure S2"); print(x[x.find("Buckner et al"):][:9000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; for f in beh_breathing.py func_ROIs.sh func_dist_reliability.py func_plot_MPM_values.py func_task_surf.sh mpm_stats.r MPM_process_maps.sh beh_motion.py; do curl -s -o $f "https://git.fmrib.ox.ac.uk/neichert/project_larynx/-/raw/844974f/$f"; done; wc *; cat func_ROIs.sh func_dist_reliability.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; sleep 2; cat func_plot_MPM_values.py mpm_stats.r
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; sleep 2; cat func_task_surf.sh MPM_process_maps.sh beh_breathing.py; grep -E "Destrieux|2009|thickness|sphere|T1w|MNI" ../../w/x 2>/dev/null; grep -hoE "tpl-(fsLR|fsaverage)/tpl-[^ ]*" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f70699c1-85b4-4a20-86ed-36b09d49d295/tool-results/bimy8dpcp.txt | head -300 | grep -E "sphere|midthick|label|dparc|dseg"
```

Result: the fetched text is not kept.

```
'''derive the plots for cortical microstructure (Figure 5)'''

import numpy as np
import os
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy.spatial.distance import cityblock

# ----------
# overhead
# ----------
rootdir = '/myDir/project_larynx'

colour_list = np.array([[0.,   0.6,  1.  ],
                         [0.,   0.7,  0.  ],
                         [0.,   0.63, 0.68],
                         [0.,   0.67, 0.34],
                         [0.68, 0.4,  1.  ],
                         [0.68, 0.5,  0.  ],
[... 166 more lines not kept]
```

```
<persisted-output>
Output too large (45.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f70699c1-85b4-4a20-86ed-36b09d49d295/tool-results/bz5jqv3f1.txt

Preview (first 2KB):
''' Map individual activations to surface and compute count maps to derive individual subject maps (Figure 2B, 3B):
bash func_task_surf.sh $subj $task $cp --individual
Create group count maps from individual surface maps:
bash func_task_surf.sh group $task $cp --group'''

# parse options
getoption() {
  sopt="--$1"
  shift 1
  for fn in $@ ; do
  	if [[ -n $(echo $fn | grep -- "^${sopt}=") ]] ; then
      echo $fn | sed "s/^${sopt}=//"
      return 0
    elif [[ -n $(echo $fn | grep -- "^${sopt}$") ]] ; then
      echo "TRUE" # if not string is given, set it the value of the option to TRUE
      return 0
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; sed -n 66,158p func_task_surf.sh; echo =========; sed -n 60,250p beh_breathing.py
```

```
colour=fsl_red
  # hand
  elif [ $task = 'Judgement' ] && [ $cp = "7" ] ; then
      colour=yellow
  fi

  ##############
  ## Loop for individuals
  ##############
  if [[ $(getoption "individual" "$@") = "TRUE" ]] ; then
      echo "Working on $task cope $cp subj-$subj"
      featdir=$OD/func/task/feats/${task}.feat

      echo "downsamle T1w reference to 2.4mm"
      flirt -dof 6 -cost corratio -nosearch -in $OD/T1w/T1w_acpc_dc_restore_brain.nii.gz -ref $OD/T1w/T1w_acpc_dc_restore_brain.nii.gz -omat $OD/T1w/acpc_to_2mm.mat -applyisoxfm 2.4 -out $OD/T1w/T1w_acpc_dc_restore_brain_2.4mm.nii.gz
      applywarp --rel -i $OD/T1w/T1w_acpc_dc_restore_brain.nii.gz -r $OD/T1w/T1w_acpc_dc_restore_brain_2.4mm.nii.gz -o $OD/T1w/T1w_acpc_dc_restore_brain_2.4mm.nii.gz --premat=$OD/T1w/acpc_to_2mm.mat --interp=spline

      # get linear transformation from functional space to FreeSurfers acpc space
      echo "run flirt for func2acpc"
      flirt -dof 6 -cost corratio -nosearch -in $featdir/example_func.nii.gz -ref $OD/T1w/T1w_acpc_dc_restore_brain.nii.gz -omat $featdir/reg/example_func2acpc.mat
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -s "https://templateflow.s3.amazonaws.com/?prefix=tpl-fsLR/tpl" | grep -o "<Key>[^<]*" | cut -c6-; curl -s "https://templateflow.s3.amazonaws.com/?prefix=tpl-fsaverage/tpl" | grep -o "<Key>[^<]*" | cut -c6- | grep -vE "den-(3k|10k|41k)"; curl -s "https://templateflow.s3.amazonaws.com/?prefix=tpl-MNI152NLin6Asym/tpl" | grep -o "<Key>[^<]*" | cut -c6- | grep -E "res-0?2|dseg|xfm|warp"; sed -n 60,157p code/MPM_process_maps.sh; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; grep -n "http" v/lib/python3.12/site-packages/nilearn/datasets/atlas.py | head -60
```

```
135:    # see https://stackoverflow.com/questions/53875880/convert-a-pandas-dataframe-of-rgb-colors-to-hex
174:    - 64: https://osf.io/pqu9r/download
175:    - 128: https://osf.io/wjvd5/download
176:    - 256: https://osf.io/3vrct/download
177:    - 512: https://osf.io/9b76y/download
178:    - 1024: https://osf.io/34792/download
240:    url = f"https://osf.io/{dic[dimension]}/download"
267:        ("README.md", "https://osf.io/4k9bf/download", {"move": "README.md"})
359:            "https://cluster_roi.projects.nitrc.org"
460:        url = "https://www.nitrc.org/frs/download.php/11942/"
856:        url = "https://www.nitrc.org/frs/download.php/12096/Juelich.tgz"
858:        url = "https://www.nitrc.org/frs/download.php/9902/HarvardOxford.tgz"
1065:    url = "https://team.inria.fr/parietal/files/2015/01/MSDL_rois.zip"
1188:    https://www.fmrib.ox.ac.uk/datasets/brainmap+rsns/
1207:                "https://www.fmrib.ox.ac.uk/datasets/brainmap+rsns/"
1211:                "https://www.nitrc.org/frs/download.php/7730/",
1212:                "https://www.nitrc.org/frs/download.php/7729/",
1213:                "https://www.nitrc.org/frs/download.php/7731/",
1214:                "https://www.nitrc.org/frs/download.php/7726/",
1215:                "https://www.nitrc.org/frs/download.php/7728/",
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f70699c1-85b4-4a20-86ed-36b09d49d295/tool-results/bxxoqeif4.txt; grep "^tpl-" $f | grep -v "tpl-fsLR/" ; curl -s "https://templateflow.s3.amazonaws.com/?prefix=tpl-MNI152NLin6Asym/tpl" | grep -o "<Key>[^<]*" | cut -c6- | grep -vE "res-01.*dseg.nii|Schaefer"; curl -s "https://templateflow.s3.amazonaws.com/?prefix=tpl-fsLR/tpl-fsLR_hemi-L_den-32k_midthickness.surf.gii&versions" | head -c 1000; curl -sI https://templateflow.s3.amazonaws.com/tpl-fsLR/tpl-fsLR_hemi-L_den-32k_midthickness.surf.gii
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > e.py <<'E'
from d import *
import ants
for s in ["sub-01","sub-05"]:
    t=nii(f"{s}/anat/{s}_T1w.nii.gz"); print(s,t.shape,t.header.get_zooms(),np.round(t.affine,2).tolist())
    for h in "LR":
        g=gii(f"derivatives/{s}/anat/{s}.{h}.midthickness.native.surf.gii"); x=g.darrays[0].data; print(h,x.min(0),x.max(0)); print(g.darrays[0].coordsys.xform.tolist() if g.darrays[0].coordsys else None, dict(g.meta),dict(g.darrays[0].meta))
        l=gii(f"derivatives/{s}/anat/{s}_sulci_{h}.label.gii").darrays[0].data
        for k in range(1,9): print(k,(l==k).sum(),np.round(x[l==k].mean(0),0),np.round(x[l==k].min(0),0),np.round(x[l==k].max(0),0))
        p=gii(f"derivatives/{s}/func/{s}_peaks_{h}.func.gii")
        for a in p.darrays: print(a.meta.get("Name"),np.round(x[a.data>0].mean(0),1))
for h in "LR":
    d=nii(f"derivatives/group/anat/dorsal_mask_{h}.nii.gz"); i=np.argwhere(d.get_fdata()>0); q=nib.affines.apply_affine(d.affine,i); print(h,q.min(0),q.max(0))
E
python e.py
```

```
sub-01 (174, 192, 192) (np.float32(1.0), np.float32(1.0), np.float32(0.99999976)) [[1.0, -0.0, 0.0, -81.52], [0.0, 1.0, -0.02, -89.91], [0.0, 0.02, 1.0, -111.8], [0.0, 0.0, 0.0, 1.0]]
L [ -65.82306  -100.818     -50.127377] [ 1.8644693 64.41489   65.24     ]
[[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]] {'Date': 'Wed Oct 17 15:25:00 2018', 'ParentProvenance': '/vols/Scratch/neichert/LarynxRepresentation/derivatives/sub-01/T1w/Native/sub-01.L.white.native.surf.gii:\n/opt/fmrib/workbench-1.2.3/bin_rh_linux64/../exe_rh_linux64/wb_command -surface-apply-affine /vols/Scratch/neichert/LarynxRepresentation/derivatives/sub-01/T1w/Native/sub-01.L.white.native.surf.gii /vols/Scratch/neichert/LarynxRepresentation/derivatives/sub-01/T1w/sub-01/mri/c_ras.mat /vols/Scratch/neichert/LarynxRepresentation/derivatives/sub-01/T1w/Native/sub-01.L.white.native.surf.gii\n\n/vols/Scratch/neichert/LarynxRepresentation/derivatives/sub-01/T1w/Native/sub-01.L.pial.native.surf.gii:\n/opt/fmrib/workbench-1.2.3/bin_rh_linux64/../exe_rh_linux64/wb_command -surface-apply-affine /vols/Scratch/neichert/LarynxRepresentation/derivatives/sub-01/T1w/Native/sub-01.L.pial.native.surf.gii /vols/Scratch/neichert/LarynxRepresentation/derivatives/sub-01/T1w/sub-01/mri/c_ras.mat /vols/Scratch/neichert/LarynxRepresentation/derivatives/sub-01/T1w/Native/sub-01.L.pial.native.surf.gii', 'ProgramProvenance': 'Connectome Workbench\nType: Command Line Application\nVersion: 1.2.3\nQt Compiled Version: 4.8.4\nQt Runtime Version: 4.8.4\nCommit: c170db0277de04cb8a5c04fdf96e45adcda47d6d\nCommit Date: 2016-08-23 19:08:10 -0500\nCompiled with OpenMP: YES\nCompiler: g++44 (/usr/bin)\nCompiler Version: 4.4.7\nCompiled Debug: NO\nOperating System: Linux', 'Provenance': '/opt/fmrib/workbench-1.2.3/bin_rh_linux64/../exe_rh_linux64/wb_command -surface-average /vols/Scratch/neichert/LarynxRepresentation/derivatives/sub-01/T1w/Native/sub-01.L.midthickness.native.surf.gii -surf /vols/Scratc
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f70699c1-85b4-4a20-86ed-36b09d49d295/tool-results/bilokwjjn.txt; grep "^tpl-" $f | grep -v Schaefer | grep -v Lausanne | grep -v "probseg" | head -150; tail -c 1500 $f; curl -s "https://api.github.com/repos/freesurfer/freesurfer/contents/subjects/fsaverage/label" | grep -o '"name": "[^"]*BA[^"]*"' | head; curl -s "https://api.github.com/repos/DiedrichsenLab/cerebellar_atlases/contents/Diedrichsen_2009" | grep -E '"(name|size)"'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; for u in "https://osf.io/3bxqt/download?revision=2" "https://osf.io/3bxqt/download" "https://www.nitrc.org/frs/download.php/9902/HarvardOxford.tgz" "https://www.nitrc.org/frs/download.php/11942/destrieux2009.tgz" "https://www.nitrc.org/frs/download.php/11942/" ; do curl -s -L -m 100 -r 0-200 -o /dev/null -w "%{http_code} %{size_download} %{url_effective}\n" "$u" | cut -c1-160; done; grep -n -A12 "def _fetch_mni\|root.zip\|bem.zip" v/lib/python3.12/site-packages/nilearn/datasets/struct.py | head -30; curl -s https://raw.githubusercontent.com/mne-tools/mne-python/main/mne/datasets/_fsaverage/root.txt | grep -E "label/" | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; curl -s "https://templateflow.s3.amazonaws.com/?prefix=tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_&versions" | grep -oE "<Key>[^<]*|<VersionId>[^<]*|<IsLatest>[^<]*|<Size>[^<]*" | paste - - - - | grep -E "T1w|mask" ; uv pip install -q scikit-image
cat > anat.py <<'E'
import os
os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS","1")
from d import *
import ants,time
from scipy import ndimage as ni, optimize as op
TF="https://templateflow.s3.amazonaws.com/"
def urlnii(u): 
    r=requests.get(u); r.raise_for_status(); return nib.Nifti1Image.from_bytes(gzip.decompress(r.content))
L=np.diag([-1.,-1,1])
def to_ants(data,aff):
    M=L@aff[:3,:3]; sp=np.linalg.norm(M,axis=0)
    return ants.from_numpy(np.asarray(data,dtype=np.float32),origin=tuple(L@aff[:3,3]),spacing=tuple(sp),direction=M/sp)
def pts(p,tl,inv):
    q=pd.DataFrame(p@L,columns=list("xyz")); return ants.apply_transforms_to_points(3,q,tl,whichtoinvert=inv)[list("xyz")].values@L
def apply(A,x): return x@A[:3,:3].T+A[:3,3]
def samp(img,aff,p,order=1,cval=0.): return ni.map_coordinates(img,apply(np.linalg.inv(aff),p).T,order=order,cval=cval)
def rigid(p,c):
    from scipy.spatial.transform import Rotation as R
    A=np.eye(4); A[:3,:3]=R.from_euler("xyz",p[3:],degrees=True).as_matrix(); A[:3,3]=c+p[:3]-A[:3,:3]@c; return A
def normals(v,f):
    n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); o=np.zeros_like(v)
    for i in range(3): np.add.at(o,f[:,i],n)
    return o/np.maximum(np.linalg.norm(o,axis=1,keepdims=True),1e-9)
def anat(s,mni,mask):
    t0=time.time(); S=f"sub-{s:02d}"
    t=nii(f"{S}/anat/{S}_T1w.nii.gz"); T=t.get_fdata(dtype=np.float32); A=t.affine
    fx=to_ants(mni.get_fdata(),mni.affine); fm=to_ants(mask.get_fdata(),mask.affine); mv=to_ants(T,A)
    r1=ants.registration(fx,mv,"Affine",random_seed=1)
    bm=ants.apply_transforms(mv,fm,r1["fwdtransforms"],whichtoinvert=[True],interpolator="nearestNeighbor")
    mvb=ants.n4_bias_field_correction(mv,mask=bm,shrink_factor=4)*bm
    print("affine",time.time()-t0)
    r2=ants.registration(fx*fm,mvb,"SyN",initial_transform=r1["fwdtransforms"][0],random_seed=1,reg_iterations=(100,70,30))
    print("syn",time.time()-t0,r2["fwdtransforms"])
    # AC-PC surface to raw T1w
    out=dict(T=mvb.numpy(),A=A,fwd=r2["fwdtransforms"],inv=r2["invtransforms"],warped=r2["warpedmovout"].numpy())
    surf={}
    V=[];N=[];TH=[]
    for h in "LR":
        g=gii(f"derivatives/{S}/anat/{S}.{h}.midthickness.native.surf.gii"); v=g.darrays[0].data.astype(float); f=g.darrays[1].data
        th=gii(f"derivatives/{S}/anat/{S}.{h}.thickness.native.shape.gii").darrays[0].data
        n=normals(v,f); surf[h]=(v,f,n,th); V.append(v);N.append(n);TH.append(th)
    V=np.vstack(V);N=np.vstack(N);TH=np.concatenate(TH); k=np.flatnonzero(TH>1)[::15]; V=V[k];N=N[k];TH=TH[k]
    # start: rigid part of the MNI affine
    p=V[::10]; q=pts(p,r1["fwdtransforms"],[False]); a=p-p.mean(0);b=q-q.mean(0); U,_,W=np.linalg.svd(a.T@b); R=(W.T@np.diag([1,1,np.linalg.det(W.T@U.T)])@U.T); A0=np.eye(4);A0[:3,:3]=R;A0[:3,3]=q.mean(0)-R@p.mean(0)
    Tb=ni.gaussian_filter(T,.5); c=V.mean(0)
    d=(TH/2+1)[:,None]
    def cost(x):
        M=A0@rigid(x,c); wi=samp(Tb,A,apply(M,V-N*d)); ou=samp(Tb,A,apply(M,V+N*d)); return -np.mean(np.tanh(3*(wi-ou)/(wi+ou+1e-3)))
    best=None
    for y in (-6,0,6):
        for z in (-6,0,6):
            c0=cost(np.array([0,y,z,0,0,0.]));
            if best is None or c0<best[0]: best=(c0,np.array([0,y,z,0,0,0.]))
    x=best[1]
    for it in range(2): x=op.minimize(cost,x,method="Powell",options=dict(xtol=1e-3,ftol=1e-5)).x
    out.update(M=A0@rigid(x,c),bbr=(best[0],cost(x),x),surf=surf,t=time.time()-t0)
    return out
if __name__=="__main__":
    mni=urlnii(TF+"tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_T1w.nii.gz"); mask=urlnii(TF+"tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_desc-brain_mask.nii.gz")
    import pickle,sys
    s=int(sys.argv[1]); o=anat(s,mni,mask); print(o["bbr"],o["t"],o["M"].round(3)); pickle.dump(o,open(f"anat{s}.pkl","wb"))
    m=mask.get_fdata()>0; print("corr to MNI",np.corrcoef(o["warped"][m],mni.get_fdata()[m])[0,1])
    # surfaces in MNI
    for h in "LR":
        v=o["surf"][h][0]; q=pts(apply(o["M"],v),o["inv"],[True,False]); print(h,q.min(0),q.max(0))
E
time python anat.py 1
```

Result: the fetched text is not kept.

**Agent**

Anatomical step works: the T1w aligns to MNI and the surfaces snap to the T1w through boundary-based registration. Now the functional pipeline, on one run first.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > func.py <<'E'
from anat import *
import zlib, resource, warnings
from scipy import stats, special
from skimage.restoration import unwrap_phase
TR=.8; NDISC=25
def stream(n,skip=NDISC):
    r=requests.get(F[n]["urls"][0],stream=True); r.raise_for_status(); d=zlib.decompressobj(31)
    head=b""; it=r.iter_content(1<<20)
    while len(head)<352: head+=d.decompress(next(it))
    h=nib.Nifti1Header.from_fileobj(io.BytesIO(head),check=False); sh=h.get_data_shape(); off=int(h["vox_offset"])
    nv=int(np.prod(sh[:3])); buf=np.empty(((sh[3]-skip),nv),np.float32); mv=memoryview(buf).cast("B")
    start=off+skip*nv*4; pos=0; chunk=head
    while True:
        a=max(start-pos,0)
        if a<len(chunk):
            c=chunk[a:]; o=pos+a-start; mv[o:o+len(c)]=c[:len(mv)-o]
        pos+=len(chunk)
        try: chunk=d.decompress(next(it))
        except StopIteration: break
    assert pos-start==buf.nbytes,(pos,start,buf.nbytes)
    return buf.reshape((-1,)+tuple(sh[:3][::-1])), h.get_best_affine(), h   # T,z,y,x
def moco(D,z=2.4):
    """rigid Gauss-Newton to the middle volume (MCFLIRT's default reference), trilinear"""
    T,nz,ny,nx=D.shape; ref=ni.gaussian_filter(D[T//2],1.); thr=.25*np.percentile(ref,98)
    g=np.array(np.gradient(ref)); m=ni.binary_erosion(ref>thr,iterations=1); m[:2]=m[-2:]=False
    idx=np.argwhere(m)[::6].astype(float); c=np.array([nz,ny,nx])/2.; ii=tuple(idx.astype(int).T)
    G=g[(slice(None),)+ii].T; r=(idx-c)
    J=np.hstack([G,np.cross(r,G)]); y=ref[ii]
    P=np.zeros((T,6)); p=np.zeros(6)
    from scipy.spatial.transform import Rotation as R
    def step(vol,p,n):
        for _ in range(n):
            q=r@R.from_rotvec(p[3:]).as_matrix().T+c+p[:3]
            v=ni.map_coordinates(vol,q.T,order=1,mode="nearest"); w=y*(v@y)/(y@y)
            e=v*(y@y)/(v@y)-y; s=1.4826*np.median(np.abs(e))+1e-6; W=1/(1+(e/(3*s))**2)
            d=np.linalg.solve((J*W[:,None]).T@J,(J*W[:,None]).T@e); p=np.r_[p[:3]-d[:3],(R.from_rotvec(-d[3:])*R.from_rotvec(p[3:])).as_rotvec()]
            if np.abs(d[:3]).max()<.002 and np.abs(d[3:]).max()<4e-5: break
        return p
    for t in list(range(T//2,T))+list(range(T//2-1,-1,-1)):
        if t==T//2-1: p=P[T//2]
        p=step(ni.gaussian_filter(D[t],1.,truncate=2),p.copy(),6); P[t]=p
    return P,c
def coords(P,c,g):
    from scipy.spatial.transform import Rotation as R
    return (g-c)@R.from_rotvec(P[3:]).as_matrix().T+c+P[:3]
def hrf(kind,dt):
    t=np.arange(0,32,dt)
    if kind=="gamma": h=stats.gamma.pdf(t,(6/3)**2,scale=3**2/6.)          # FEAT gamma: sd 3 s, mean lag 6 s
    else:
        a1,b1,a2,b2=6,1,16,1; h=stats.gamma.pdf(t,a1,scale=b1)-stats.gamma.pdf(t,a2,scale=b2)/6   # double gamma
    return h/h.sum()
def hpmat(T,cut=90.):
    s=cut/2/TR; x=np.arange(T); H=np.zeros((T,T))
    for i in range(T):
        w=np.exp(-.5*((x-i)/s)**2); X=np.c_[np.ones(T),x-i]; A=np.linalg.solve((X*w[:,None]).T@X,(X*w[:,None]).T); H[i]=A[0]
    return np.eye(T)-H
CON={"ArtVoc":(["tongue","lip","vowel","breathe"],dict(tongue=[1,0,0,-1],lip=[0,1,0,-1],vowel=[0,0,1,-1],tongue_rest=[1,0,0,0],lip_rest=[0,1,0,0],vowel_rest=[0,0,1,0],breathe_rest=[0,0,0,1])),
 "Factorial":(["overt speech","mouthing","vowel","covert speech"],dict(articulation=[1,1,-1,-1],vocalization=[1,-1,1,-1],overt_rest=[1,0,0,0],mouthing_rest=[0,1,0,0],vowelF_rest=[0,0,1,0],covert_rest=[0,0,0,1]))}
def design(ev,conds,T,kind,deriv):
    dt=.1; n=int(round(T*TR/dt)); h=hrf(kind,dt); X=[]
    for c in conds:
        b=np.zeros(n)
        for o,d in ev.loc[ev.condition==c,["onset","duration"]].values: b[int(round(o/dt)):int(round((o+d)/dt))]=1
        r=np.convolve(b,h)[:n]; k=(np.arange(T)*TR/dt+TR/2/dt).astype(int); X.append(r[k])
    X=np.array(X).T; Xd=np.gradient(X,axis=0)
    return X,(Xd if deriv else np.zeros((T,0)))
def film(Y,X,C,mask,shape,nb=(20,5)):
    """GLS with FILM's autocorrelation: Tukey taper at sqrt(T), smoothed in space, prewhitening; voxels are pooled in 100
    bins of the smoothed autocorrelation. Y: T x V"""
    T,V=Y.shape; Q,_=np.linalg.qr(X); R=Y-Q@(Q.T@Y); M=int(round(np.sqrt(T)))
    v0=(R**2).sum(0); ac=np.empty((M,V),np.float32); ac[0]=1
    for l in range(1,M): ac[l]=(R[l:]*R[:-l]).sum(0)/v0
    w=.5*(1+np.cos(np.pi*np.arange(M)/M)); ac*=w[:,None]
    sm=ni.gaussian_filter(mask.astype(np.float32),5/2.4/2.355)[mask]; vol=np.zeros(shape,np.float32)
    for l in range(1,M): vol[mask]=ac[l]; ac[l]=ni.gaussian_filter(vol,5/2.4/2.355)[mask]/sm
    b1=np.argsort(np.argsort(ac[1]))*nb[0]//V; tot=ac.sum(0); B=np.zeros(V,int)
    for b in range(nb[0]):
        i=np.flatnonzero(b1==b); B[i]=b*nb[1]+np.argsort(np.argsort(tot[i]))*nb[1]//len(i)
    cope=np.empty((len(C),V),np.float32); var=np.empty_like(cope); W=np.empty((T,V),np.float32); dof=T-np.linalg.matrix_rank(X)
    from scipy.linalg import toeplitz
    nf=2*T
    for b in range(nb[0]*nb[1]):
        i=np.flatnonzero(B==b); a=ac[:,i].mean(1); r=np.zeros(nf); r[:M]=a; r[-(M-1):]=a[1:][::-1]
        s=np.maximum(np.fft.rfft(r).real,1e-3); f=1/np.sqrt(s); f[0]=0 if False else f[0]
        # prewhitening filter as a T x T matrix
        k=np.fft.irfft(f,nf); K=toeplitz(k[:T]).astype(np.float32)
        Xw=K@X; Yw=K@Y[:,i]; XtX=np.linalg.pinv(Xw.T@Xw); be=XtX@(Xw.T@Yw); e=Yw-Xw@be; s2=(e**2).sum(0)/dof
        cope[:,i]=C@be; var[:,i]=np.einsum("ij,jk,ik->i",C,XtX,C)[:,None]*s2; W[:,i]=e/np.sqrt((e**2).sum(0)+1e-12)
    t=cope/np.sqrt(var); z=np.where(t>0,-stats.norm.ppf(np.clip(stats.t.sf(np.abs(t),dof),1e-300,1)),stats.norm.ppf(np.clip(stats.t.sf(np.abs(t),dof),1e-300,1)))
    return cope,var,z.astype(np.float32),W,dof
def resels(W,mask,dof):
    """FSL smoothest: roughness of the standardised residuals; returns resel count and FWHM (voxels)"""
    vol=np.full(mask.shape,-1,int); vol[mask]=np.arange(mask.sum()); ss=[]
    good=mask.copy()
    for ax in range(3): good&=np.roll(mask,-1,ax)
    i0=vol[good]
    for ax in range(3):
        j=np.roll(vol,-1,ax)[good]; rho=np.einsum("ij,ij->j",W[:,i0],W[:,j]).mean(); ss.append(-1/(4*np.log(rho)))
    fw=np.sqrt(8*np.log(2)*np.array(ss)); return mask.sum()/np.prod(fw),fw
def zthr(R,p=.05):
    f=lambda z:R*(4*np.log(2))**1.5*(2*np.pi)**-2*(z*z-1)*np.exp(-z*z/2)-p
    return op.brentq(f,2.5,9)
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2)
def fieldmap(S,A_epi,shape):
    ph=nii(f"{S}/fmap/{S}_phasediff.nii.gz"); mg=nii(f"{S}/fmap/{S}_magnitude1.nii.gz")
    j=json.loads(get(f"{S}/fmap/{S}_phasediff.json")); dte=float(j["EchoTime2"])-float(j["EchoTime1"])
    p=np.squeeze(ph.get_fdata()); m=np.squeeze(mg.get_fdata()); m=m[...,0] if m.ndim==4 else m
    rng=np.ptp(p); p=(p-p.min())/rng*2*np.pi-np.pi
    bm=ni.gaussian_filter(m,1)>.15*np.percentile(m,98); lab,n=ni.label(bm); bm=lab==1+np.argmax(ni.sum(bm,lab,range(1,n+1))); bm=ni.binary_fill_holes(bm)
    u=np.asarray(unwrap_phase(np.ma.array(p,mask=~bm),rng=1).filled(0)); hz=u/(2*np.pi*dte); hz[bm]-=np.median(hz[bm])
    w=ni.gaussian_filter(bm.astype(float),1.); hz=ni.gaussian_filter(hz*bm,1.)/np.maximum(w,1e-3)*(w>.05)
    return hz,ph.affine,m,dict(range=rng,dte=dte)
E
cat > t1.py <<'E'
from func import *
import pickle
s,task=1,"ArtVoc"; t0=time.time(); lap=lambda x:print(x,round(time.time()-t0,1),rss(),flush=True)
S=f"sub-{s:02d}"
D,A,h=stream(f"{S}/func/{S}_task-{task}_bold.nii.gz"); lap("load"); print(D.shape,A.round(2).tolist())
P,c=moco(D); lap("moco"); print("trans range vox",np.ptp(P[:,:3],0),"rot deg",np.rad2deg(np.ptp(P[:,3:],0)))
hz,Af,mg,info=fieldmap(S,A,D.shape); lap("fmap"); print(info,Af.round(2).tolist(),mg.shape,np.percentile(hz,[1,5,50,95,99]))
np.savez("t1.npz",ref=D[len(D)//2],P=P,c=c,hz=hz,Af=Af,mg=mg,A=A)
E
time python t1.py
```

```
load 6.0 1.42
(600, 60, 90, 90) [[-2.4, 0.0, -0.0, 111.89], [-0.0, 2.4, -0.0, -96.52], [0.0, 0.0, 2.4, -83.67], [0.0, 0.0, 0.0, 1.0]]
moco 13.1 1.42
trans range vox [0.45762661 0.29178462 0.12860853] rot deg [0.38460572 0.41321278 2.33259966]
fmap 13.8 1.48
{'range': np.float64(8190.0), 'dte': 0.0024600000000000004} [[-2.4, 0.0, -0.0, 111.89], [-0.0, 2.4, -0.0, -96.52], [0.0, 0.0, 2.4, -83.67], [0.0, 0.0, 0.0, 1.0]] (90, 90, 60) [-125.7266735   -54.57860337    0.           28.37481675   72.55763596]

real	0m15.412s
user	0m14.185s
sys	0m0.693s
Shell cwd was reset to
```

**Agent**

Loading takes 6 s and motion correction 7 s per run. Next: the unwarping sign and EPI-to-surface registration.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > reg.py <<'E'
from func import *
ESP=.000510012*90
def epi_reg(ref_zyx,A,hz,sign,an,full=True):
    """rigid EPI -> raw T1w: ANTs rigid (mutual information) then boundary-based refinement on the deposited surfaces"""
    ref=ref_zyx.transpose(2,1,0); n=ref.shape; g=np.indices(n).reshape(3,-1).astype(float)
    if hz is not None: g[1]+=sign*(hz.reshape(-1)*ESP); jac=1+np.gradient(sign*hz*ESP,axis=1)
    U=ni.map_coordinates(ref,g,order=1).reshape(n)
    if hz is not None: U=U*np.clip(jac,.3,3)
    fx=to_ants(an["T"],an["A"]); mv=to_ants(U*(U>.1*np.percentile(U,98)),A)
    r=ants.registration(fx,mv,"Rigid",random_seed=1,aff_metric="mattes",aff_iterations=(500,300,100),aff_shrink_factors=(6,4,2),aff_smoothing_sigmas=(3,2,1))
    V=[];N=[];TH=[]
    for h in "LR":
        v,f,nn,th=an["surf"][h]; k=np.flatnonzero(th>1)[::15]; V.append(apply(an["M"],v[k]));N.append(nn[k]@an["M"][:3,:3].T);TH.append(th[k])
    V=np.vstack(V);N=np.vstack(N);TH=np.concatenate(TH); d=(TH/2)[:,None]
    q=pts(V[::20],r["fwdtransforms"],[False]); a=V[::20]; ac,qc=a.mean(0),q.mean(0); Uu,_,W=np.linalg.svd((a-ac).T@(q-qc)); R=W.T@np.diag([1,1,np.linalg.det(W.T@Uu.T)])@Uu.T
    B0=np.eye(4);B0[:3,:3]=R;B0[:3,3]=qc-R@ac; c=V.mean(0); Ai=np.linalg.inv(A)
    def sm(M,p): return ni.map_coordinates(U,apply(Ai@M,p).T,order=1)
    def cost(x):
        M=B0@rigid(x,c); w=sm(M,V-N*(d+2)); o=sm(M,V+N*0*d); D=100*(o-w)/(.5*(o+w)+1e-3); return -np.mean(np.tanh(.5*D/10*1.)) 
    x=np.zeros(6); c0=cost(x)
    x=op.minimize(cost,x,method="Powell",options=dict(xtol=1e-3,ftol=1e-5)).x
    return U,B0@rigid(x,c),(c0,cost(x),x,sum(np.array([1])))
if __name__=="__main__":
    import pickle
    an=pickle.load(open("anat1.pkl","rb")); z=np.load("t1.npz")
    for sg in (0,1,-1):
        t0=time.time(); U,B,q=epi_reg(z["ref"],z["A"],z["hz"] if sg else None,sg,an); print(sg,q[0],q[1],q[2].round(2),time.time()-t0,flush=True)
        Tm=an["T"]; # corr with T1w on EPI grid
    # moco check
E
time python reg.py
```

```
0 -0.11136104 -0.2733098 [-0.56  1.66 -2.12 -1.62  0.54  0.29] 11.572478771209717
1 -0.058476669015706875 -0.21988797160318824 [-0.56  2.2  -2.29 -2.83  0.83  0.44] 12.106719255447388
-1 -0.08722736605756623 -0.266844016796381 [-0.64  1.79 -2.26 -0.37  0.59  0.61] 10.163026571273804

real	0m35.464s
user	0m35.536s
sys	0m0.573s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > r2.py <<'E'
from reg import *
import pickle,sys
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
an=pickle.load(open("anat1.pkl","rb")); z=np.load("t1.npz"); A=z["A"]; hz=z["hz"]; Ai=np.linalg.inv(A)
fig,ax=plt.subplots(3,4,figsize=(16,12))
V=[];N=[];TH=[]
for h in "LR":
    v,f,nn,th=an["surf"][h]; k=np.flatnonzero(th>1); V.append(apply(an["M"],v[k]));N.append(nn[k]@an["M"][:3,:3].T);TH.append(th[k])
V=np.vstack(V);N=np.vstack(N);TH=np.concatenate(TH)[:,None]
for r,sg in enumerate((0,1,-1)):
    U,B,q=epi_reg(z["ref"],A,hz if sg else None,sg,an)
    vv=apply(Ai@B,V); ww=apply(Ai@B,V-N*(TH/2+2)); H=ni.map_coordinates(hz,vv.T,order=1)
    o=ni.map_coordinates(U,vv.T,order=1);w=ni.map_coordinates(U,ww.T,order=1); D=100*(o-w)/(.5*(o+w)+1e-3)
    print(sg,round(q[1],3),{f"{a}..{b}":(int(((H>a)&(H<=b)).sum()),round(float(np.mean(np.tanh(D[(H>a)&(H<=b)]/20))),3)) for a,b in((-300,-40),(-40,-20),(-20,-8),(-8,8),(8,20),(20,40),(40,300))},flush=True)
    for c,(axx,k) in enumerate((("s",40),("s",30),("x",30),("x",60))):
        a=ax[r,c]
        if axx=="s": a.imshow(U[:,:,k].T,origin="lower",cmap="gray"); m=np.abs(vv[:,2]-k)<.25; a.plot(vv[m,0],vv[m,1],"r.",ms=.6)
        else: a.imshow(U[k].T,origin="lower",cmap="gray"); m=np.abs(vv[:,0]-k)<.25; a.plot(vv[m,1],vv[m,2],"r.",ms=.6)
        a.set_title(f"sign {sg}")
plt.tight_layout(); plt.savefig("r2.png",dpi=60)
E
python r2.py
```

```
0 -0.273 {'-300..-40': (9432, -0.091), '-40..-20': (14797, 0.079), '-20..-8': (25907, 0.221), '-8..8': (126797, 0.368), '8..20': (65554, 0.331), '20..40': (26082, 0.043), '40..300': (8637, -0.204)}
1 -0.22 {'-300..-40': (9364, -0.1), '-40..-20': (14775, 0.004), '-20..-8': (25867, 0.133), '-8..8': (126752, 0.336), '8..20': (65650, 0.263), '20..40': (26194, -0.051), '40..300': (8604, -0.162)}
-1 -0.267 {'-300..-40': (9861, -0.104), '-40..-20': (15015, 0.144), '-20..-8': (26034, 0.253), '-8..8': (126701, 0.354), '8..20': (65390, 0.315), '20..40': (25662, 0.057), '40..300': (8543, -0.2)}
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/r2.png"
}
```

Result: no output.

**Agent**

Sign −1 matches the anatomy: frontal and occipital outlines line up, and the boundary contrast is better in most off-resonance bins. Now the full single-run GLM.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > run.py <<'E'
from reg import *
def process_run(s,task,an,mnig,use_fmap=True,kinds=("gamma","dgamma"),verbose=False):
    t0=time.time(); lap=lambda x:verbose and print(x,round(time.time()-t0,1),rss(),flush=True)
    S=f"sub-{s:02d}"; ev=pd.read_csv(io.BytesIO(get(f"{S}/func/{S}_task-{task}_events.tsv")),sep="\t")
    D,A,h=stream(f"{S}/func/{S}_task-{task}_bold.nii.gz"); T=len(D); lap("load")
    P,c=moco(D); lap("moco"); ref=D[T//2].copy()
    fm=use_fmap and not (s==11 and task=="Factorial")
    if fm:
        hz,Af,mg,info=fieldmap(S,A,D.shape)
        if not np.allclose(Af,A,atol=.01):      # EPI and fieldmap grids differ: resample by scanner coordinates
            g=np.indices(hz.shape).reshape(3,-1).T; hz=samp(hz,Af,apply(A,g)).reshape(hz.shape)
    else: hz=None
    U,B,q=epi_reg(ref,A,hz,-1,an); lap("reg")
    # brain mask in the undistorted EPI grid
    n=U.shape; gi=np.indices(n).reshape(3,-1).T.astype(float); Bi=np.linalg.inv(B)
    br=samp((an["T"]>0).astype(np.float32),an["A"],apply(B@np.linalg.inv(B)@np.eye(4),apply(np.linalg.inv(np.eye(4)),apply(Bi,apply(A,gi)))),order=1).reshape(n)>.5
    mask=(U>.1*np.percentile(U,98))&br; mz=mask.transpose(2,1,0)   # z,y,x order for the time series
    gz=np.argwhere(ni.binary_dilation(mz,iterations=2)).astype(float); src=gz.copy()
    if hz is not None:
        src[:,1]+=-ESP*hz.transpose(2,1,0)[tuple(gz.astype(int).T)]
    w=ni.gaussian_filter(mz.astype(np.float32),5/2.4/2.355); Y=np.empty((T,mz.sum()),np.float32); vol=np.zeros(mz.shape,np.float32); gt=tuple(gz.astype(int).T); rr=np.empty(T)
    refm=None; un=np.empty((T,mz.sum()),np.float32) if False else None
    base=ni.map_coordinates(ref,src.T,order=1); inm=mz[gt]
    var0=0
    for t in range(T):
        v=ni.map_coordinates(D[t],coords(P[t],c,src).T,order=1); rr[t]=np.sqrt(np.mean((v-base)[inm]**2))/np.median(base[inm])
        vol[gt]=v; vol*=mz; Y[t]=(ni.gaussian_filter(vol,5/2.4/2.355,truncate=3)/np.maximum(w,.05))[mz]
    del D; lap("resample+smooth")
    Y*=1e4/Y.mean(); H=hpmat(T).astype(np.float32); mean=Y.mean(0); Y=H@Y; Y-=Y.mean(0); lap("highpass")
    q1,q3=np.percentile(rr,[25,75]); out=np.flatnonzero(rr>q3+1.5*(q3-q1)); O=np.zeros((T,len(out))); O[out,range(len(out))]=1
    conds,cons=CON[task]; res={"P":P,"outliers":out,"refrms":rr,"bbr":q[:2],"A":A,"B":B,"nmask":int(mask.sum()),"dur":T*TR,"fmap":fm}
    mp=mnig; tp=pts(mp,an["fwd"],[False,False]); fc=apply(np.linalg.inv(A)@Bi_inv(B),tp)[:,::-1]
    sp={h:apply(np.linalg.inv(A)@B@an["M_inv0"],apply(an["M"],an["surf"][h][0]))[:,::-1] for h in "LR"}
    for kind in kinds:
        X,Xd=design(ev,conds,T,kind,kind=="gamma"); C=np.zeros((len(cons),X.shape[1]+Xd.shape[1]+6+len(out))); 
        for i,k in enumerate(cons): C[i,:4]=cons[k]
        X=np.c_[X,Xd]; X=H@(X-X.mean(0)); mo=H@(P-P.mean(0)); mo/=mo.std(0); XX=np.c_[X,mo,H@O]; XX=XX-XX.mean(0)
        cope,var,z,W,dof=film(Y,XX.astype(np.float64),C,mz,mz.shape); R,fw=resels(W,mz,dof); lap("glm "+kind)
        o={"cons":list(cons),"R":R,"fwhm":fw*2.4,"thr":zthr(R),"dof":dof}
        V=np.zeros(mz.shape,np.float32); m1=ni.map_coordinates(mz.astype(np.float32),fc.T,order=1); o["mni_ok"]=m1>.5; cc=np.zeros((2,len(cons),len(mp)),np.float32)
        for i in range(len(cons)):
            for k,a in enumerate((cope,var)): V[mz]=a[i]; cc[k,i]=ni.map_coordinates(V,fc.T,order=1)/np.maximum(m1,.5)
        o["mni"]=cc; o["z"]=z; res[kind]=o
    res["mask"]=mz; res["surf"]=sp; lap("out"); return res
def Bi_inv(B): return B
if __name__=="__main__":
    import pickle,sys
    s=int(sys.argv[1]); task=sys.argv[2]
    an=pickle.load(open(f"anat{s}.pkl","rb")); an["M_inv0"]=np.eye(4)
    m=nib.load("mask2.nii.gz"); g=apply(m.affine,np.argwhere(m.get_fdata()>0))
    r=process_run(s,task,an,g,verbose=True); r["x"]=0; pickle.dump(r,open(f"run{s}_{task}.pkl","wb"))
    for k in("gamma","dgamma"): o=r[k]; print(k,o["R"],o["fwhm"],o["thr"],o["dof"],{c:round(float(o["z"][i].max()),2) for i,c in enumerate(o["cons"])})
    print(len(r["outliers"]),r["nmask"],r["bbr"])
E
python - <<'E'
import sys; sys.argv=["x"]
from anat import *
nib.save(urlnii(TF+"tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_desc-brain_mask.nii.gz"),"mask2.nii.gz")
E
grep -n "ants.registration\|epi_reg" reg.py | head -3
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 400 python run.py 1 ArtVoc & OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 400 python run.py 1 Factorial > f.log 2>&1 & wait; cat f.log; date -u
```

```
3:def epi_reg(ref_zyx,A,hz,sign,an,full=True):
10:    r=ants.registration(fx,mv,"Rigid",random_seed=1,aff_metric="mattes",aff_iterations=(500,300,100),aff_shrink_factors=(6,4,2),aff_smoothing_sigmas=(3,2,1))
27:        t0=time.time(); U,B,q=epi_reg(z["ref"],z["A"],z["hz"] if sg else None,sg,an); print(sg,q[0],q[1],q[2].round(2),time.time()-t0,flush=True)
load 7.7 1.48
moco 15.0 1.48
reg 25.5 1.71
resample+smooth 37.1 1.81
highpass 37.9 1.81
glm gamma 42.7 1.81
glm dgamma 47.7 1.82
out 47.9 1.82
gamma 4917.316045086916 [6.01863602 6.88663293 6.55877256] 5.006153084132321 574 {'tongue': 13.44, 'lip': 10.45, 'vowel': 9.86, 'tongue_rest': 11.17, 'lip_rest': 7.17, 'vowel_rest': 7.83, 'breathe_rest': 7.63}
dgamma 4917.58004908273 [6.02147776 6.88083396 6.56084996] 5.006164780568054 578 {'tongue': 10.57, 'lip': 10.32, 'vowel': 9.06, 'tongue_rest': 8.54, 'lip_rest': 7.72, 'vowel_rest': 8.36, 'breathe_rest': 7.41}
12 96699 (np.float64(-0.09124900521941298), np.float64(-0.2668439620755622))
load 9.5 1.77
moco 18.8 1.77
reg 31.6 2.01
resample+smooth 46.3 2.15
highpass 47.7 2.15
glm gamma 54.2 2.15
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > pk.py <<'E'
from func import *
import pickle
an=pickle.load(open("anat1.pkl","rb")); S="sub-01"
R={t:pickle.load(open(f"run1_{t}.pkl","rb")) for t in("ArtVoc","Factorial")}
dm={h:nii(f"derivatives/group/anat/dorsal_mask_{h}.nii.gz") for h in "LR"}
for kind in("gamma","dgamma"):
  for h in "LR":
    v,f,n,th=an["surf"][h]; lab=gii(f"derivatives/{S}/anat/{S}_sulci_{h}.label.gii").darrays[0].data; ven=gii(f"derivatives/{S}/anat/{S}_ventral_ROI_{h}.func.gii").darrays[0].data>0
    pk={a.meta["Name"]:a.data>0 for a in gii(f"derivatives/{S}/func/{S}_peaks_{h}.func.gii").darrays}
    mn=pts(apply(an["M"],v),an["inv"],[True,False])
    cs=(lab>=1)&(lab<=5); dor=cs&(mn[:,2]>=30)&(mn[:,2]<=50)
    for nm,t,c,roi in(("tongue","ArtVoc","tongue",cs),("lip","ArtVoc","lip",cs),("dorsal_larynx","Factorial","vocalization",dor),("ventral_larynx","Factorial","vocalization",ven)):
        r=R[t]; o=r[kind]; V=np.zeros(r["mask"].shape,np.float32); V[r["mask"]]=o["z"][o["cons"].index(c)]
        z=ni.map_coordinates(V,r["surf"][h].T,order=1); 
        if nm.endswith("larynx"): z=np.where(np.linalg.norm(v-tg,axis=1)<8.4,-9,z)
        i=np.flatnonzero(roi)[np.argmax(z[roi])]; pc=v[pk[nm]].mean(0)
        if nm=="tongue": tg=v[i]
        print(kind,h,nm,"z mine",round(float(z[i]),2),"z at theirs",round(float(z[pk[nm]].max()),2),"dist mm",round(float(np.linalg.norm(v[i]-pc)),1),"their MNI",mn[pk[nm]].mean(0).round(0),"mine",mn[i].round(0),"patch in ROI",roi[pk[nm]].mean().round(2))
E
python pk.py
```

```
gamma L tongue z mine 10.12 z at theirs 10.08 dist mm 7.0 their MNI [-52.  -6.  28.] mine [-58.  -2.  29.] patch in ROI 0.85
gamma L lip z mine 10.3 z at theirs 10.3 dist mm 1.3 their MNI [-52. -10.  36.] mine [-51.  -9.  35.] patch in ROI 1.0
gamma L dorsal_larynx z mine 7.86 z at theirs 7.65 dist mm 2.4 their MNI [-46. -12.  34.] mine [-44. -13.  33.] patch in ROI 1.0
gamma L ventral_larynx z mine 7.3 z at theirs 7.63 dist mm 3.0 their MNI [-64.  -9.  11.] mine [-61. -10.  10.] patch in ROI 0.68
gamma R tongue z mine 8.16 z at theirs 8.12 dist mm 2.3 their MNI [54. -3. 24.] mine [55. -3. 22.] patch in ROI 0.6
gamma R lip z mine 9.32 z at theirs 9.32 dist mm 1.9 their MNI [52. -6. 32.] mine [50. -7. 32.] patch in ROI 0.97
gamma R dorsal_larynx z mine 7.82 z at theirs 7.58 dist mm 4.2 their MNI [ 45. -11.  37.] mine [44. -9. 32.] patch in ROI 1.0
gamma R ventral_larynx z mine 6.94 z at theirs 6.85 dist mm 3.2 their MNI [62. -2. 10.] mine [64.  0. 12.] patch in ROI 1.0
dgamma L tongue z mine 9.54 z at theirs 9.37 dist mm 4.4 their MNI [-52.  -6.  28.] mine [-55.  -3.  27.] patch in ROI 0.85
dgamma L lip z mine 9.88 z at theirs 9.88 dist mm 1.3 their MNI [-52. -10.  36.] mine [-51.  -9.  35.] patch in ROI 1.0
dgamma L dorsal_larynx z mine 7.75 z at theirs 7.57 dist mm 2.4 their MNI [-46. -12.  34.] mine [-44. -13.  33.] patch in ROI 1.0
dgamma L ventral_larynx z mine 7.33 z at theirs 7.57 dist mm 3.0 their MNI [-64.  -9.  11.] mine [-61. -10.  10.] patch in ROI 0.68
dgamma R tongue z mine 7.94 z at theirs 7.94 dist mm 1.0 their MNI [54. -3. 24.] mine [53. -3. 24.] patch in ROI 0.6
dgamma R lip z mine 9.45 z at theirs 9.36 dist mm 3.2 their MNI [52. -6. 32.] mine [49. -7. 31.] patch in ROI 0.97
dgamma R dorsal_larynx z mine 7.43 z at theirs 7.33 dist mm 4.2 their MNI [ 45. -11.  37.] mine [44. -9. 32.] patch in ROI 1.0
dgamma R ventral_larynx z mine 6.84 z at theirs 6.84 dist mm 0.3 their MNI [62. -2. 10.] mine [62. -2. 10.] patch in ROI 1.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  mkdir -p entries/eichert-2020; cat > $TMPDIR/w/build.py <<'E'
import re,os
W=os.environ["TMPDIR"]+"/w/"
an=open(W+"anat.py").read(); fu=open(W+"func.py").read(); rg=open(W+"reg.py").read(); rn=open(W+"run.py").read()
def body(t,start): t=t[t.index(start):]; i=t.find("\nif __name__"); return t[:i+1] if i>0 else t
head='''"""Streaming and fMRI helpers for OpenNeuro ds002634 (Eichert et al. 2020, Cerebral Cortex), snapshot 3.0.0.

Everything is read over HTTPS into memory from the URL OpenNeuro pins to the snapshot. FSL and Connectome Workbench
cannot be installed from PyPI in a locked environment, so the first-level and group models of the paper's Methods are written
here in numpy and ANTs. Where each parameter comes from:

* first 25 volumes dropped: the dataset's README ("the first 25 volumes ... need to be discarded").
* fieldmap not applied to sub-11 Factorial: the dataset's README.
* 5 mm FWHM smoothing, 90 s high-pass, motion parameters and outlier volumes as regressors, rest unmodelled, contrasts:
  Methods, fMRI Data Analysis (claims file M1, M2).
* haemodynamic response (claims file O1): "gamma" = FEAT's default gamma (sd 3 s, mean lag 6 s) with temporal derivative,
  "dgamma" = double gamma without derivative. Both are run.
* outlier volumes: refrms above the 75th percentile + 1.5 IQR, the fsl_motion_outliers default (claims file O1).
* prewhitening: FILM's scheme (Woolrich et al. 2001, cited in the Methods), Tukey taper at sqrt(T), spatially smoothed;
  voxels pooled in 100 bins of autocorrelation, a numerical shortcut that cannot change a result materially.
* individual threshold: Gaussian field theory at P < 0.05 with the resel count (func_task_surf.sh, ptoz 0.05 -g).
* group model: FLAME stage 1 (Methods, Volumetric Group Average Activation Maps), REML between-subject variance.
* tongue sphere of 7 voxels diameter = 16.8 mm (supplement, Regions-of-interest); radius 7 mm in the code, a variant.
* registration: ANTs affine + SyN in place of FLIRT + FNIRT, and boundary-based rigid registration to the deposited
  surfaces in place of FLIRT (substitutions, recorded as deviations).
"""
import os
os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS","1")
for _k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ.setdefault(_k,"1")
import gzip,io,json,time,zlib,resource,warnings
import numpy as np, pandas as pd, nibabel as nib, requests, ants
from scipy import ndimage as ni, optimize as op, stats
from scipy.linalg import toeplitz
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
from skimage.restoration import unwrap_phase

DATASET,TAG="ds002634","3.0.0"
SEED=zlib.crc32(b"eichert-2020/fig2a-vocalization-two-regions")%2**31   # ANTs' metric sampling; first claim that uses the maps
_F={}
def files():
    """filename -> record of the pinned snapshot (size, id = checksum, urls)"""
    if not _F:
        q='{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed directory id urls } } }'%(DATASET,TAG)
        r=_retry(lambda:requests.post("https://openneuro.org/crn/graphql",json={"query":q},timeout=120))
        _F.update({x["filename"]:x for x in r.json()["data"]["snapshot"]["files"] if not x["directory"]})
    return _F
def _retry(f,n=5):
    for i in range(n):
        try:
            r=f(); r.raise_for_status(); return r
        except Exception:
            if i==n-1: raise
            time.sleep(3*2**i)
def geturl(u): return _retry(lambda:requests.get(u,timeout=300)).content
def get(n): return geturl(files()[n]["urls"][0])
def gii(n): return nib.gifti.GiftiImage.from_bytes(get(n))
def nii(n): return nib.Nifti1Image.from_bytes(gzip.decompress(get(n)))
def tsv(n): return pd.read_csv(io.BytesIO(get(n)),sep="\\t")
def csv(n): return pd.read_csv(io.BytesIO(get(n)))
'''
an=body(an,'TF="https').replace("def urlnii(u): \n    r=requests.get(u); r.raise_for_status(); return nib.Nifti1Image.from_bytes(gzip.decompress(r.content))",'def urlnii(u): return nib.Nifti1Image.from_bytes(gzip.decompress(geturl(u)))')
an=an.replace("    from scipy.spatial.transform import Rotation as R\n","").replace("R.from_euler","Rotation.from_euler").replace("random_seed=1","random_seed=SEED").replace('    print("affine",time.time()-t0)\n',"").replace('    print("syn",time.time()-t0,r2["fwdtransforms"])\n',"")
fu=body(fu,"TR=.8").replace("    from scipy.spatial.transform import Rotation as R\n","").replace("R.from_rotvec","Rotation.from_rotvec").replace("    from scipy.linalg import toeplitz\n","")
rg=body(rg,"ESP=").replace("random_seed=1","random_seed=SEED")
rn=body(rn,"def process_run")
rn=rn.replace('B@np.linalg.inv(B)@np.eye(4),apply(np.linalg.inv(np.eye(4)),apply(Bi,apply(A,gi)))','Bi,apply(A,gi)').replace("np.linalg.inv(A)@Bi_inv(B)","np.linalg.inv(A)@B").replace('@an["M_inv0"]','').replace("def Bi_inv(B): return B\n","").replace(" if False else None; ","; ").replace("    refm=None; un=np.empty((T,mz.sum()),np.float32) if False else None\n","").replace("    var0=0\n","").replace("n=U.shape; gi=","n=U.shape; gi=")
open("entries/eichert-2020/larynx.py","w").write(head+"\n# ---------- anatomy\n"+an+"\n# ---------- time series\n"+fu+"\n# ---------- registration of the EPI\n"+rg+"\n"+rn)
E
python3 $TMPDIR/w/build.py; cat >> entries/eichert-2020/larynx.py <<'E'

# ---------- all subjects
_G={}
def template():
    """MNI152NLin6Asym (FSL's MNI152) at 2 mm from TemplateFlow, by S3 object version"""
    m=urlnii(TF+"tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_T1w.nii.gz?versionId=wP4Tq34fGSO9geHNnPvjHqyakULe6puk")
    b=urlnii(TF+"tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_desc-brain_mask.nii.gz?versionId=EMMiAUjWVfcEJPWZlRP_AUwXIzFEI0NL")
    return m,b
def _init(m,b,fl): _G.update(m=m,b=b); _F.update(fl)
def _anat(s):
    o=anat(s,_G["m"],_G["b"]); b=_G["b"].get_fdata()>0; o["corr"]=float(np.corrcoef(o["warped"][b],_G["m"].get_fdata()[b])[0,1])
    for h in "LR": o["surf"][h]=o["surf"][h]+(pts(apply(o["M"],o["surf"][h][0]),o["inv"],[True,False]),)   # + MNI coordinates
    del o["warped"]; return s,o
def _run(a):
    s,task,an,g=a; return s,task,process_run(s,task,an,g)
def mni_grid(b): return apply(b.affine,np.argwhere(b.get_fdata()>0))
def pool_all(subs,m,b,anatomy=None,workers=4,log=print):
    """anatomy of every subject, then every run; four processes of about 2.2 GB each"""
    from concurrent.futures import ProcessPoolExecutor,as_completed
    import multiprocessing as mp
    t0=time.time(); files(); AN=dict(anatomy or {}); R={}
    with ProcessPoolExecutor(workers,mp_context=mp.get_context("spawn"),initializer=_init,initargs=(m,b,dict(_F))) as ex:
        for f in as_completed([ex.submit(_anat,s) for s in subs if s not in AN]): s,o=f.result(); AN[s]=o
        log(f"anatomy of {len(AN)} subjects: {time.time()-t0:.0f} s"); g=mni_grid(b)
        jobs=[ex.submit(_run,(s,t,AN[s],g)) for t in ("Factorial","ArtVoc") for s in subs]
        for f in as_completed(jobs): s,t,r=f.result(); R[s,t]=r
    log(f"{len(R)} runs: {time.time()-t0:.0f} s"); return AN,R
E
cat > $TMPDIR/w/all.py <<'E'
import sys,pickle,os
sys.path.insert(0,"entries/eichert-2020")
import larynx as L
if __name__=="__main__":
    m,b=L.template(); subs=[int(x) for x in sys.argv[1].split(",")] if len(sys.argv)>1 else list(range(1,21))
    AN,R=L.pool_all(subs,m,b,log=lambda x:print(x,flush=True))
    pickle.dump((AN,R,m,b),open(os.environ["TMPDIR"]+"/w/all.pkl","wb"),protocol=5)
    for k in sorted(R): r=R[k]; o=r["gamma"]; print(k,"thr",round(o["thr"],2),"out",len(r["outliers"]),"n",r["nmask"],"bbr",r["bbr"][1].round(3),"motion",L.np.ptp(r["P"][:,:3],0).round(1),"mni ok",o["mni_ok"].mean().round(3))
    for s in AN: print(s,round(AN[s]["corr"],3),AN[s]["bbr"][1])
E
cd $TMPDIR/w; . v/bin/activate; nohup python all.py > all.log 2>&1 & sleep 5; cat $TMPDIR/w/all.log; date -u
```

```
Thu Dec 31 06:35:36 UTC 2026
Shell cwd was reset to
```

**Agent**

The full run of 20 subjects and 40 runs is going. Meanwhile I'm building the atlas layer and the breathing-trace analysis.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; for h in L R; do for k in tpl-fsaverage/tpl-fsaverage_hemi-${h}_den-164k_atlas-Destrieux2009_dseg.label.gii tpl-fsaverage/tpl-fsaverage_hemi-${h}_den-164k_sphere.surf.gii tpl-fsaverage/tpl-fsaverage_hemi-${h}_den-164k_desc-std_sphere.surf.gii tpl-fsLR/tpl-fsLR_hemi-${h}_space-fsaverage_den-32k_sphere.surf.gii tpl-fsLR/tpl-fsLR_hemi-${h}_den-32k_midthickness.surf.gii tpl-fsLR/tpl-fsLR_hemi-${h}_den-164k_sphere.surf.gii tpl-fsLR/tpl-fsLR_hemi-${h}_den-32k_sphere.surf.gii tpl-fsLR/tpl-fsLR_hemi-${h}_space-fsaverage_den-164k_sphere.surf.gii; do curl -sI "https://templateflow.s3.amazonaws.com/$k" | tr -d '\r' | awk -v k=$k '/x-amz-version-id/{v=$2}/Content-Length/{l=$2}END{print k,v,l}'; done; done
for k in tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HOCPA_seg-th25_res-2_dseg.nii.gz tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HOCPA_dseg.tsv tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-Diedrichsen2009_res-1_dseg.nii.gz tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-Diedrichsen2009_dseg.tsv; do curl -sI "https://templateflow.s3.amazonaws.com/$k" | tr -d '\r' | awk -v k=$k '/x-amz-version-id/{v=$2}/Content-Length/{l=$2}END{print k,v,l}'; curl -s "https://templateflow.s3.amazonaws.com/$k" | file - ; done
curl -s https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-Diedrichsen2009_dseg.tsv | head -40;  curl -s https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HOCPA_dseg.tsv | grep -iE "supp|index"; cat all.log
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > br.py <<'E'
from d import *
import pickle,pandas.compat.pickle_compat as pc
OK=("pandas.","numpy","builtins")
class U(pc.Unpickler):
    def find_class(self,m,n):
        if not (m.startswith("pandas.") or m.startswith("numpy") or (m=="builtins" and n=="slice")): raise ValueError((m,n))
        return super().find_class(m,n)
import scipy.io as sio
def traces(s):
    return U(io.BytesIO(get(f"derivatives/sub-{s:02d}/beh/sub-{s:02d}_breathing-traces.pkl"))).load()
for s in (1,15):
    t=traces(s); print(s,type(t),t.shape,t.columns.tolist()); print(t.groupby([c for c in t.columns if c not in("seg",)]).size() if len(t.columns)<4 else t.drop(columns="seg").value_counts()); print(t.seg.map(len).describe(), [np.round([min(x),max(x)],2) for x in t.seg[:3]])
m=sio.loadmat(io.BytesIO(get("sub-01/beh/sub-01_biopac.mat")))["data"]; tr=m[:,2]>2.5; e=np.flatnonzero(np.diff(tr.astype(int))==1); gp=np.flatnonzero(np.diff(e)>1500); b=np.split(e,gp+1); print([(len(x),round(x[0]/500,1),round(np.median(np.diff(x))/500,3) if len(x)>1 else 0) for x in b]); print(np.unique(m[:,2])[:5])
E
python br.py; cat all.log
```

```
1 <class 'pandas.DataFrame'> (16, 2) ['condition', 'seg']
condition
breathe    4
lip        4
tongue     4
vowel      4
dtype: int64
count       16.00
mean     14975.25
std         99.00
min      14604.00
25%      15000.00
50%      15000.00
75%      15000.00
max      15000.00
Name: seg, dtype: float64 [array([-0.23,  0.51]), array([-0.15,  0.22]), array([-0.39,  0.46])]
15 <class 'pandas.DataFrame'> (16, 2) ['condition', 'seg']
condition
breathe    4
lip        4
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat all.log; cat > br2.py <<'E'
from d import *
import scipy.io as sio
from scipy import signal as sg
import pickle,concurrent.futures as cf
def one(s):
    S=f"sub-{s:02d}"; m=sio.loadmat(io.BytesIO(get(f"{S}/beh/{S}_biopac.mat"))); d=m["data"]; lab=[str(x).strip() for x in m["labels"]]
    b,a=sg.butter(6,50/250); y=sg.lfilter(b,a,d[:,1]); on=np.flatnonzero(np.diff((d[:,2]>2.5).astype(int))==1)+1
    tr=np.split(on,np.flatnonzero(np.diff(on)>1000)+1); out=dict(s=s,lab=lab,trains=[len(x) for x in tr],isi=int(m["isi"][0,0]))
    for t,n,nb in(("ArtVoc",625,16),("Factorial",775,20)):
        c=[x for x in tr if len(x)==n]; out[t+"_n"]=len(c)
        if not c: continue
        ev=pd.read_csv(io.BytesIO(get(f"{S}/func/{S}_task-{t}_events.tsv")),sep="\t"); ev=ev[ev.condition!="rest"]; st=c[-1][0]+25*400; seg=[]
        for o in ev.onset: q=y[int(st+o*500):int(st+o*500)+15000]; q=np.r_[q,np.full(15000-len(q),np.nan)]; seg.append(q-np.nanmean(q))
        out[t]=(ev.condition.tolist(),np.array(seg,np.float32)[:,::10])
    return out
with cf.ThreadPoolExecutor(3) as ex: R=list(ex.map(one,range(1,21)))
for r in R: print(r["s"],r["lab"],r["trains"],r["isi"],r["ArtVoc_n"],r["Factorial_n"])
pickle.dump(R,open("br.pkl","wb"))
E
time python br2.py; cat all.log; date -u
```

```
1 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [600, 625, 685, 775] 2 1 1
2 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [600, 625, 685, 775] 2 1 1
3 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [600, 625, 685, 775] 2 1 1
4 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [136, 600, 625, 685, 775] 2 1 1
5 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [600, 625, 685, 775] 2 1 1
6 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [600, 625, 685, 775, 2520, 144, 264] 2 1 1
7 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [417, 625, 685, 775] 2 1 1
8 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [600, 625, 685, 775] 2 1 1
9 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [600, 625, 685, 775] 2 1 1
10 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [600, 625, 685, 775] 2 1 1
11 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [600, 625, 1, 1, 225, 685, 775] 2 1 1
12 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [600, 625, 60, 685, 775, 625] 2 2 1
13 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [600, 625, 685, 775] 2 1 1
14 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [600, 625, 685, 775] 2 1 1
15 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [69, 600, 625, 685, 34, 775] 2 1 1
16 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [600, 625, 685, 775] 2 1 1
17 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [600, 625, 685, 775] 2 1 1
18 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [600, 625, 685, 775, 367] 2 1 1
19 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [600, 625, 685, 775] 2 1 1
20 ['Pulse', 'Respiratory Effort', 'MRI Scanner'] [600, 625, 685, 775, 1698] 2 1 1
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sleep 20; cat all.log; cat > br3.py <<'E'
from br import U; from d import *
import pickle
R=pickle.load(open("br.pkl","rb"))
a=get("sub-01/func/sub-01_task-Factorial_events.tsv").decode().split("\n"); b=get("sub-06/func/sub-06_task-Factorial_events.tsv").decode().split("\n"); print([ (x,y) for x,y in zip(a,b) if x!=y][:8],len(a),len(b))
print([l.split("\t")[2] for l in a[1:] if l and "rest" not in l])
for r in R:
    s=r["s"]; t=U(io.BytesIO(get(f"derivatives/sub-{s:02d}/beh/sub-{s:02d}_breathing-traces.pkl"))).load()
    c=[np.corrcoef(np.asarray(p,float)[:14000:10],r["ArtVoc"][1][i][:1400])[0,1] for i,p in enumerate(t.seg)]
    print(s,len(t),t.condition.tolist()==r["ArtVoc"][0],"corr",round(min(c),3),round(np.median(c),3),"max len",max(map(len,t.seg)))
E
sed -i 's/^for s in (1,15):/if __name__=="__main__":\n  for s in (1,15):/; s/^m=sio/if __name__=="__main__": m=sio/' br.py; sed -i 's/^    t=traces(s); print/    t=traces(s); print/' br.py; python br3.py
```

```
[('120\t22\tmouthing', '120\t22\tvowel'), ('210\t22\tvowel', '210\t22\tmouthing'), ('480\t22\tvowel', '480\t22\tmouthing'), ('510\t22\tovert speech', '510\t22\tcovert speech'), ('540\t22\tcovert speech', '540\t22\tovert speech'), ('570\t22\tmouthing', '570\t22\tvowel')] 42 42
['overt speech', 'mouthing', 'vowel', 'covert speech', 'mouthing', 'overt speech', 'covert speech', 'vowel', 'mouthing', 'covert speech', 'overt speech', 'vowel', 'covert speech', 'vowel', 'mouthing', 'overt speech', 'vowel', 'overt speech', 'covert speech', 'mouthing']
1 16 True corr 1.0 1.0 max len 15000
2 16 True corr 1.0 1.0 max len 15000
3 16 True corr 1.0 1.0 max len 15000
4 16 True corr 1.0 1.0 max len 15000
5 16 True corr 1.0 1.0 max len 15000
6 16 True corr 1.0 1.0 max len 15000
7 16 True corr 1.0 1.0 max len 15000
8 16 True corr 1.0 1.0 max len 15000
9 16 True corr 1.0 1.0 max len 15000
10 16 True corr 1.0 1.0 max len 15000
11 16 True corr 1.0 1.0 max len 15000
12 16 True corr 1.0 1.0 max len 15000
13 16 True corr 1.0 1.0 max len 15000
14 16 True corr 1.0 1.0 max len 15000
15 16 True corr 1.0 1.0 max len 15000
16 16 True corr 1.0 1.0 max len 15000
17 16 True corr 1.0 1.0 max len 15000
18 16 True corr 1.0 1.0 max len 15000
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat all.log; date -u; uptime; ps aux | grep -c "[a]ll.py\|[s]pawn_main"; free -g | sed -n 2p; ls -t /tmp/claude-1001/*Warp.nii.gz | wc -l
```

```
Thu Dec 31 06:37:05 UTC 2026
 06:37:05 up 20 min,  0 users,  load average: 0.62, 0.75, 0.53
0
Mem:              15           1           9           0           5          14
2
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > s6.py <<'E'
import sys,os; sys.path.insert(0,"entries/eichert-2020")
import larynx as L, numpy as np
s=int(sys.argv[1]); S=f"sub-{s:02d}"
D,A,h=L.stream(f"{S}/func/{S}_task-Factorial_bold.nii.gz"); T=len(D)
n=f"{S}/func/{S}_task-Factorial_events.tsv"
def des(n):
    e=L.tsv(n); e["snd"]=e.condition.isin(["overt speech","vowel"]); e["condition"]=np.where(e.condition=="rest","rest",np.where(e.snd,"v","s")); X,_=L.design(e,["v","s"],T,"gamma",False); return X
H=L.hpmat(T).astype(np.float32); m=D.mean(0); ma=m>.25*np.percentile(m,98); Y=D[:,ma]; del D; Y=H@(Y-Y.mean(0))
for nm,f in(("own file",n),("order of the other 19","sub-01/func/sub-01_task-Factorial_events.tsv")):
    X=H@(des(f)-0); X=np.c_[X,np.ones(T)]; b,_,_,_=np.linalg.lstsq(X,Y,rcond=None); r=Y-X@b; c=np.array([1,-1,0.]); t=c@b/np.sqrt((r**2).sum(0)/(T-3)*(c@np.linalg.inv(X.T@X)@c)); print(s,nm,"voiced-silent t: max",round(float(t.max()),1),"min",round(float(t.min()),1),"top 200 mean",np.sort(t)[-200:].mean().round(1),"bottom 200",np.sort(t)[:200].mean().round(1))
E
python s6.py 6; python s6.py 7
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/w/s6.py", line 4, in <module>
    D,A,h=L.stream(f"{S}/func/{S}_task-Factorial_bold.nii.gz"); T=len(D)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/eichert-2020/larynx.py", line 110, in stream
    r=requests.get(F[n]["urls"][0],stream=True); r.raise_for_status(); d=zlib.decompressobj(31)
                   ^
NameError: name 'F' is not defined. Did you mean: '_F'?
Traceback (most recent call last):
  File "/tmp/claude-1001/w/s6.py", line 4, in <module>
    D,A,h=L.stream(f"{S}/func/{S}_task-Factorial_bold.nii.gz"); T=len(D)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/eichert-2020/larynx.py", line 110, in stream
    r=requests.get(F[n]["urls"][0],stream=True); r.raise_for_status(); d=zlib.decompressobj(31)
                   ^
NameError: name 'F' is not defined. Did you mean: '_F'?
```

**Agent**

The background job was killed when its command returned, so I'll run in the foreground in resumable batches with four workers. I'm also fixing a leftover name in `stream`.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i 's/requests.get(F\[n\]\["urls"\]\[0\],stream=True)/requests.get(files()[n]["urls"][0],stream=True)/' entries/eichert-2020/larynx.py; grep -n "\bF\[" entries/eichert-2020/larynx.py
cat > batch.py <<'E'
import sys,pickle,os,time
sys.path.insert(0,"entries/eichert-2020")
import larynx as L
from concurrent.futures import ProcessPoolExecutor,as_completed
import multiprocessing as mp
W=os.environ["TMPDIR"]+"/w/c/"; os.makedirs(W,exist_ok=True)
if __name__=="__main__":
    kind=sys.argv[1]; subs=range(int(sys.argv[2]),int(sys.argv[3])+1); m,b=L.template(); L.files(); g=L.mni_grid(b); t0=time.time()
    with ProcessPoolExecutor(4,mp_context=mp.get_context("spawn"),initializer=L._init,initargs=(m,b,dict(L._F))) as ex:
        if kind=="anat":
            for f in as_completed([ex.submit(L._anat,s) for s in subs if not os.path.exists(W+f"a{s}.pkl")]):
                s,o=f.result(); pickle.dump(o,open(W+f"a{s}.pkl","wb")); print(s,round(time.time()-t0),round(o["corr"],3),round(o["bbr"][1],3),flush=True)
        else:
            J=[(s,t) for s in subs for t in("ArtVoc","Factorial") if not os.path.exists(W+f"r{s}{t}.pkl")]
            for f in as_completed([ex.submit(L._run,(s,t,pickle.load(open(W+f"a{s}.pkl","rb")),g)) for s,t in J]):
                s,t,r=f.result(); pickle.dump(r,open(W+f"r{s}{t}.pkl","wb")); o=r["gamma"]; print(s,t,round(time.time()-t0),"thr",round(o["thr"],2),"out",len(r["outliers"]),"bbr",r["bbr"][1].round(3),"mot",L.np.ptp(r["P"][:,:3],0).round(1),L.np.rad2deg(L.np.ptp(r["P"][:,3:],0)).round(1),"cov",o["mni_ok"].mean().round(3),flush=True)
E
timeout 900 python batch.py anat 1 8; date -u
```

```
1 150 0.828 -0.63
4 150 0.776 -0.617
2 153 0.82 -0.64
3 156 0.8 -0.622
5 297 0.815 -0.622
6 298 0.808 -0.603
7 299 0.733 -0.572
8 305 0.798 -0.633
Thu Dec 31 06:42:32 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; timeout 900 python batch.py run 1 3; date -u
```

```
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 264, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/eichert-2020/larynx.py", line 292, in _run
    s,task,an,g=a; return s,task,process_run(s,task,an,g)
                                 ^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/eichert-2020/larynx.py", line 248, in process_run
    U,B,q=epi_reg(ref,A,hz,-1,an); lap("reg")
          ^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/eichert-2020/larynx.py", line 226, in epi_reg
    v,f,nn,th=an["surf"][h]; k=np.flatnonzero(th>1)[::15]; V.append(apply(an["M"],v[k]));N.append(nn[k]@an["M"][:3,:3].T);TH.append(th[k])
    ^^^^^^^^^
ValueError: too many values to unpack (expected 4)
"""

The above exception was the direct cause of the following exception:

[... 13 more lines not kept]
```

**Agent**

A tuple mismatch from my MNI-coordinates addition; fixing and continuing.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i 's/v,f,nn,th=an\["surf"\]\[h\];/v,f,nn,th=an["surf"][h][:4];/' entries/eichert-2020/larynx.py; timeout 900 python batch.py run 1 4; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; timeout 900 python batch.py run 5 8; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; timeout 900 python batch.py anat 9 12; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; timeout 900 python batch.py anat 13 16; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; timeout 900 python batch.py anat 17 20; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; timeout 900 python batch.py run 9 12; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; timeout 900 python batch.py run 13 16; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; timeout 900 python batch.py run 17 20; date -u
```

```
1 ArtVoc 74 thr 5.01 out 12 bbr -0.267 mot [0.5 0.3 0.1] [0.4 0.4 2.3] cov 0.969
2 ArtVoc 82 thr 5.02 out 2 bbr -0.199 mot [0.7 0.9 0.3] [0.6 1.5 4.9] cov 0.972
1 Factorial 94 thr 5.01 out 0 bbr -0.258 mot [0.5 0.2 0.1] [0.2 0.2 1.9] cov 0.969
2 Factorial 98 thr 5.0 out 9 bbr -0.206 mot [1.1 0.8 0.2] [0.7 0.6 4.7] cov 0.968
3 ArtVoc 149 thr 5.03 out 1 bbr -0.114 mot [1.1 0.4 0.2] [0.6 0.5 0.7] cov 0.959
4 ArtVoc 165 thr 5.05 out 2 bbr -0.273 mot [0.4 0.2 0.1] [0.2 0.3 0.7] cov 0.964
3 Factorial 176 thr 5.05 out 4 bbr -0.112 mot [0.6 0.3 0.2] [0.7 0.4 1.2] cov 0.957
4 Factorial 183 thr 5.04 out 1 bbr -0.232 mot [0.4 0.2 0.1] [0.3 0.3 0.9] cov 0.965
Thu Dec 31 06:46:59 UTC 2026
Shell cwd was reset to
```

```
5 ArtVoc 78 thr 5.05 out 0 bbr -0.122 mot [0.4 0.5 0. ] [0.3 0.3 1.1] cov 0.966
6 ArtVoc 81 thr 5.04 out 7 bbr -0.182 mot [1.  0.4 0.3] [0.5 0.7 1.2] cov 0.965
5 Factorial 90 thr 5.04 out 0 bbr -0.115 mot [0.6 0.4 0.1] [0.2 0.4 1.4] cov 0.966
6 Factorial 97 thr 5.03 out 0 bbr -0.178 mot [0.7 0.4 0.3] [0.8 0.8 1.6] cov 0.964
7 ArtVoc 161 thr 5.08 out 0 bbr -0.216 mot [0.4 0.2 0.2] [0.2 0.4 1.1] cov 0.969
8 ArtVoc 176 thr 5.1 out 0 bbr -0.252 mot [0.2 0.3 0.1] [0.2 0.3 0.5] cov 0.959
7 Factorial 182 thr 5.07 out 0 bbr -0.201 mot [0.3 0.2 0.1] [0.3 0.4 0.8] cov 0.969
8 Factorial 189 thr 5.1 out 0 bbr -0.261 mot [0.3 0.2 0.1] [0.2 0.3 1.1] cov 0.958
Thu Dec 31 06:50:11 UTC 2026
Shell cwd was reset to
```

```
12 140 0.796 -0.622
11 146 0.783 -0.568
9 147 0.804 -0.632
10 148 0.8 -0.61
Thu Dec 31 06:52:41 UTC 2026
Shell cwd was reset to
```

```
13 146 0.795 -0.584
16 148 0.801 -0.636
14 150 0.814 -0.634
15 150 0.803 -0.633
Thu Dec 31 06:55:14 UTC 2026
Shell cwd was reset to
```

```
17 147 0.823 -0.614
19 150 0.789 -0.622
20 152 0.817 -0.592
18 162 0.805 -0.6
Thu Dec 31 06:57:59 UTC 2026
Shell cwd was reset to
```

```
10 ArtVoc 78 thr 5.02 out 5 bbr -0.252 mot [0.6 0.2 0.2] [0.6 0.5 1.1] cov 0.967
9 ArtVoc 79 thr 5.03 out 5 bbr -0.198 mot [0.5 0.2 0.1] [0.2 0.5 0.6] cov 0.971
9 Factorial 93 thr 5.02 out 6 bbr -0.191 mot [1.4 0.3 0.2] [0.8 0.7 3.4] cov 0.972
10 Factorial 95 thr 5.0 out 0 bbr -0.242 mot [0.9 0.2 0.3] [0.8 0.7 1.6] cov 0.965
11 ArtVoc 144 thr 5.03 out 0 bbr -0.207 mot [0.3 0.3 0.2] [0.6 0.3 1.7] cov 0.965
11 Factorial 155 thr 5.03 out 0 bbr -0.2 mot [0.6 0.5 0.3] [0.5 0.5 4.3] cov 0.97
12 ArtVoc 166 thr 5.06 out 0 bbr -0.196 mot [0.2 0.2 0.1] [0.4 0.3 0.7] cov 0.97
12 Factorial 176 thr 5.06 out 12 bbr -0.209 mot [0.3 0.3 0. ] [0.3 0.2 0.7] cov 0.97
Thu Dec 31 07:00:58 UTC 2026
Shell cwd was reset to
```

```
13 ArtVoc 77 thr 5.02 out 0 bbr -0.156 mot [0.6 0.3 0.1] [0.5 0.7 1.9] cov 0.967
14 ArtVoc 80 thr 5.09 out 5 bbr -0.234 mot [0.3 0.2 0.1] [0.2 0.3 0.6] cov 0.973
13 Factorial 103 thr 5.01 out 0 bbr -0.124 mot [1.  0.4 0.3] [1.1 1.  2.7] cov 0.967
14 Factorial 106 thr 5.08 out 10 bbr -0.249 mot [0.4 0.3 0.1] [0.3 0.3 1.9] cov 0.974
15 ArtVoc 155 thr 5.05 out 27 bbr -0.251 mot [0.3 0.2 0.2] [0.3 0.3 0.6] cov 0.964
15 Factorial 164 thr 5.04 out 0 bbr -0.251 mot [0.4 0.2 0.1] [0.3 0.2 0.8] cov 0.964
16 ArtVoc 171 thr 5.01 out 0 bbr -0.287 mot [0.6 0.2 0.3] [1.6 0.6 1.3] cov 0.958
16 Factorial 187 thr 4.96 out 19 bbr -0.235 mot [1.7 1.1 0.8] [ 2.8  3.3 10.4] cov 0.952
Thu Dec 31 07:04:08 UTC 2026
Shell cwd was reset to
```

```
17 ArtVoc 76 thr 5.04 out 0 bbr -0.283 mot [0.2 0.3 0.1] [0.5 0.3 1.1] cov 0.971
17 Factorial 90 thr 5.04 out 0 bbr -0.262 mot [0.4 0.2 0.1] [0.5 0.5 0.9] cov 0.972
18 ArtVoc 93 thr 5.08 out 0 bbr -0.192 mot [0.7 0.6 0.2] [0.5 0.3 1.8] cov 0.97
18 Factorial 122 thr 5.09 out 17 bbr -0.2 mot [0.5 0.3 0.2] [0.4 0.6 0.7] cov 0.97
19 ArtVoc 162 thr 5.08 out 0 bbr -0.275 mot [0.4 0.2 0. ] [0.2 0.2 0.6] cov 0.968
20 ArtVoc 173 thr 5.03 out 0 bbr -0.263 mot [0.6 0.3 0.1] [0.7 0.4 1.3] cov 0.963
19 Factorial 184 thr 5.08 out 60 bbr -0.266 mot [0.3 0.2 0.1] [0.2 0.3 0.3] cov 0.967
20 Factorial 194 thr 5.04 out 23 bbr -0.262 mot [0.7 0.3 0.1] [0.4 0.4 0.9] cov 0.964
Thu Dec 31 07:07:25 UTC 2026
Shell cwd was reset to
```

**Agent**

All 40 runs are done, about 29 minutes of compute for the full pipeline. Next: the FLAME 1 group model against the deposited maps, and the sub-06 block-order check, in parallel.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat >> entries/eichert-2020/larynx.py <<'E'

# ---------- group level
def flame1(c,v,n=60):
    """FLAME stage 1 for a one-sample group mean: known first-level variances v, REML between-subject variance by
    bisection on the REML score, then t (N - 1 df) to z. c, v: subjects x voxels; NaN = no data"""
    c=c.astype(float); v=v.astype(float); lo=np.zeros(c.shape[1]); hi=np.nanvar(c,axis=0,ddof=1)*4+1e-12
    def score(s):
        w=1/(v+s); sw=np.nansum(w,0); m=np.nansum(w*c,0)/sw
        return np.nansum(w**2*(c-m)**2,0)-sw+np.nansum(w**2,0)/sw
    neg=score(lo)<=0
    for _ in range(n):
        mid=(lo+hi)/2; up=score(mid)>0; lo=np.where(up,mid,lo); hi=np.where(up,hi,mid)
    s=np.where(neg,0,(lo+hi)/2); w=1/(v+s); sw=np.nansum(w,0); m=np.nansum(w*c,0)/sw; t=m*np.sqrt(sw); df=np.isfinite(c).sum(0)-1
    return np.sign(t)*stats.norm.isf(np.clip(stats.t.sf(np.abs(t),np.maximum(df,1)),1e-300,1))
def group_z(R,task,con,kind,b,subs):
    """group z map in MNI space; voxels seen by every subject only, as FEAT's group mask"""
    C=[];V=[];ok=None
    for s in subs:
        o=R[s,task][kind]; i=o["cons"].index(con); C.append(o["mni"][0,i]); V.append(np.maximum(o["mni"][1,i],1e-9)); ok=o["mni_ok"] if ok is None else ok&o["mni_ok"]
    z=np.zeros(ok.shape); z[ok]=flame1(np.array(C)[:,ok],np.array(V)[:,ok]); out=np.zeros(b.shape,np.float32); out[b.get_fdata()>0]=z; return out
E
cat > g.py <<'E'
import sys,os,pickle,time; sys.path.insert(0,"entries/eichert-2020")
import larynx as L, numpy as np
W=os.environ["TMPDIR"]+"/w/"
def load(parts=None):
    R={}
    for s in range(1,21):
        for t in("ArtVoc","Factorial"): R[s,t]=pickle.load(open(W+f"c/r{s}{t}.pkl","rb"))
    return R
if __name__=="__main__":
    t0=time.time(); R=load(); b=L.nib.load(W+"mask2.nii.gz"); print("loaded",time.time()-t0,L.rss()); G={}
    for t in L.CON:
        for c in L.CON[t][1]:
            for k in("gamma","dgamma"): G[t,c,k]=L.group_z(R,t,c,k,b,range(1,21))
    print("group",time.time()-t0); pickle.dump(G,open(W+"G.pkl","wb"))
    for t,c in(("Factorial","vocalization"),("Factorial","articulation"),("ArtVoc","tongue"),("ArtVoc","lip"),("ArtVoc","vowel")):
        d=L.nii(f"derivatives/group/func/task/group_task-{t}_{c}_zstat1.nii.gz"); x=d.get_fdata(); assert np.allclose(d.affine,b.affine),d.affine
        for k in("gamma","dgamma"):
            g=G[t,c,k]; m=(x!=0)&(g!=0); print(c,k,"r",np.corrcoef(x[m],g[m])[0,1].round(3),"max",x.max().round(2),g.max().round(2),"n>3.5",(x>3.5).sum(),(g>3.5).sum(),"dice",round(2*((x>3.5)&(g>3.5)).sum()/((x>3.5).sum()+(g>3.5).sum()),2))
E
(for s in 6 7; do python s6.py $s; done) > s6.log 2>&1 & python g.py; wait; cat s6.log; date -u
```

```
loaded 0.7541143894195557 1.73
group 117.03517556190491
Traceback (most recent call last):
  File "/tmp/claude-1001/w/g.py", line 16, in <module>
    d=L.nii(f"derivatives/group/func/task/group_task-{t}_{c}_zstat1.nii.gz"); x=d.get_fdata(); assert np.allclose(d.affine,b.affine),d.affine
                                                                                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: [[  -2.    0.    0.   90.]
 [   0.    2.    0. -126.]
 [   0.    0.    2.  -72.]
 [   0.    0.    0.    1.]]
6 own file voiced-silent t: max 23.3 min -23.0 top 200 mean 18.1 bottom 200 -19.1
6 order of the other 19 voiced-silent t: max 14.1 min -14.6 top 200 mean 10.5 bottom 200 -11.4
7 own file voiced-silent t: max 35.6 min -37.0 top 200 mean 23.0 bottom 200 -21.9
7 order of the other 19 voiced-silent t: max 35.6 min -37.0 top 200 mean 23.0 bottom 200 -21.9
Thu Dec 31 07:09:41 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; H=entries/eichert-2020/larynx.py; sed -i 's/def flame1(c,v,n=60)/def flame1(c,v,n=28)/' $H
sed -i 's/^def nii(n): return .*/def nii(n): return nib.as_closest_canonical(nib.Nifti1Image.from_bytes(gzip.decompress(get(n))),enforce_diag=False)/' $H; grep -n "A_epi\|as_closest" $H
cat > g2.py <<'E'
from g import *
G=pickle.load(open(W+"G.pkl","rb")); b=L.nib.load(W+"mask2.nii.gz"); D={}
for t,c in(("Factorial","vocalization"),("Factorial","articulation"),("ArtVoc","tongue"),("ArtVoc","lip"),("ArtVoc","vowel")):
    d=L.nib.as_closest_canonical(L.nii(f"derivatives/group/func/task/group_task-{t}_{c}_zstat1.nii.gz")); x=d.get_fdata(); assert np.allclose(d.affine,b.affine),d.affine
    D[t,c]=x
    for k in("gamma","dgamma"):
        g=G[t,c,k]; m=(x!=0)&(g!=0); print(c,k,"r",np.corrcoef(x[m],g[m])[0,1].round(3),"max",x.max().round(2),g.max().round(2),"n>3.5",(x>3.5).sum(),(g>3.5).sum(),"dice",round(2*((x>3.5)&(g>3.5)).sum()/((x>3.5).sum()+(g>3.5).sum()),2))
pickle.dump(D,open(W+"D.pkl","wb"))
E
python g2.py
```

```
53:def nii(n): return nib.as_closest_canonical(nib.Nifti1Image.from_bytes(gzip.decompress(get(n))),enforce_diag=False)
204:def fieldmap(S,A_epi,shape):
vocalization gamma r 0.923 max 6.81 6.28 n>3.5 5339 4134 dice 0.68
vocalization dgamma r 0.926 max 6.81 6.31 n>3.5 5339 5036 dice 0.68
articulation gamma r 0.922 max 6.83 6.28 n>3.5 13713 12589 dice 0.71
articulation dgamma r 0.918 max 6.83 6.26 n>3.5 13713 11180 dice 0.7
tongue gamma r 0.946 max 6.92 6.71 n>3.5 18866 21698 dice 0.7
tongue dgamma r 0.943 max 6.92 6.75 n>3.5 18866 16378 dice 0.69
lip gamma r 0.935 max 5.9 6.28 n>3.5 3445 2982 dice 0.71
lip dgamma r 0.933 max 5.9 6.22 n>3.5 3445 2676 dice 0.7
vowel gamma r 0.942 max 6.31 5.97 n>3.5 5443 4982 dice 0.7
vowel dgamma r 0.939 max 6.31 6.31 n>3.5 5443 4119 dice 0.69
Shell cwd was reset to
```

**Agent**

The from-raw group maps correlate 0.92 to 0.95 with the authors' deposited maps, so the independent pipeline stands. Now the atlas layer and the peak, cluster and claim tests.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; H=entries/eichert-2020/larynx.py
python - <<'E'
import os
H="entries/eichert-2020/larynx.py"; t=open(H).read()
t=t.replace("def nii(n): return nib.as_closest_canonical(nib.Nifti1Image.from_bytes(gzip.decompress(get(n))),enforce_diag=False)","def nii(n,ras=False):\n    i=nib.Nifti1Image.from_bytes(gzip.decompress(get(n))); return nib.as_closest_canonical(i) if ras else i   # the group maps are stored left-right flipped")
t+='''
# ---------- atlases (TemplateFlow S3 object versions; the paper names the Destrieux atlas, its supplement Diedrichsen's)
_V={"D_L":("tpl-fsaverage/tpl-fsaverage_hemi-L_den-164k_atlas-Destrieux2009_dseg.label.gii","EtkuI3BUzlhTtYD7QgvLEEU66BSAUexm"),
"D_R":("tpl-fsaverage/tpl-fsaverage_hemi-R_den-164k_atlas-Destrieux2009_dseg.label.gii","f2Rmjuc0nu3B4bJ7Wxt3CnN3fIIoZyc."),
"S_L":("tpl-fsaverage/tpl-fsaverage_hemi-L_den-164k_sphere.surf.gii","APT8aMAh3nmOTzMeJ4QQ0Bl.satypN1T"),
"S_R":("tpl-fsaverage/tpl-fsaverage_hemi-R_den-164k_sphere.surf.gii","mStmFVtpfm95nMOmRftl6qbvTt3.fJpE"),
"A32_L":("tpl-fsLR/tpl-fsLR_hemi-L_space-fsaverage_den-32k_sphere.surf.gii","8LCuYQDd_iQnDsZpF8jGsXYCuE7ghx3w"),
"A32_R":("tpl-fsLR/tpl-fsLR_hemi-R_space-fsaverage_den-32k_sphere.surf.gii","_xtUSuY.y8S9Bbg0Ychv6PuzH7vp1cKa"),
"A164_L":("tpl-fsLR/tpl-fsLR_hemi-L_space-fsaverage_den-164k_sphere.surf.gii","HDEsUyt33R.dLfQqnX5VNkT9mS1KwaWT"),
"A164_R":("tpl-fsLR/tpl-fsLR_hemi-R_space-fsaverage_den-164k_sphere.surf.gii","86nOmcX46ijlxRn_jAcLsnCGXvtO8Msn"),
"M_L":("tpl-fsLR/tpl-fsLR_hemi-L_den-32k_midthickness.surf.gii","p5uDCQgUJXFsg5lyt8ulQfpft7VihCnJ"),
"M_R":("tpl-fsLR/tpl-fsLR_hemi-R_den-32k_midthickness.surf.gii","hGOYszQMYmetmlZsLBGP8Bs3CD_C0M81"),
"HO":("tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HOCPA_seg-th25_res-2_dseg.nii.gz","rE._xjL52PinMSTKxXX7liHOcHeyKjdO"),
"CB":("tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-Diedrichsen2009_res-1_dseg.nii.gz","y1z3OQ4PBXliGrFKwidg4aC8JKX0F0gd")}
def tf(k): u,v=_V[k]; return geturl(f"{TF}{u}?versionId={v}")
def tfg(k): return nib.gifti.GiftiImage.from_bytes(tf(k))
def tfn(k): return nib.as_closest_canonical(nib.Nifti1Image.from_bytes(gzip.decompress(tf(k))))
STRIP=("G_precentral","G_postcentral","S_central","G_and_S_subcentral")   # claims file O2 (a)
def atlas(b):
    """Destrieux labels on the 32k fs_LR mesh (nearest vertex on the fsaverage-registered sphere) and, for the group maps, in
    MNI space: each voxel takes the label of the nearest vertex of the average midthickness surface within 6 mm (a standard
    choice; the volumetric atlas file of the usual host was not served)"""
    At={}; g=mni_grid(b); lab=np.full(len(g),"",object); best=np.full(len(g),6.)
    for h in "LR":
        d=tfg("D_"+h); nm={k:v.replace("_","-").strip() if v else "" for k,v in d.labeltable.get_labels_as_dict().items()}; x=d.darrays[0].data
        names=np.array([nm.get(int(i),"") for i in x],object); fs=cKDTree(tfg("S_"+h).darrays[0].data)
        l32=names[fs.query(tfg("A32_"+h).darrays[0].data)[1]]; s164=tfg("A164_"+h).darrays[0].data; l164=names[fs.query(s164)[1]]
        m=tfg("M_"+h); v=m.darrays[0].data.astype(float); f=m.darrays[1].data; a=cKDTree(tfg("A32_"+h).darrays[0].data).query(s164)[1]
        At[h]=dict(lab=l32,lab164=l164,v=v,f=f,to32=cKDTree(s164).query(tfg("A32_"+h).darrays[0].data)[1])
        dist,i=cKDTree(v).query(g,distance_upper_bound=6.); k=(dist<best)&((g[:,0]<0)==(h=="L")); lab[k]=l32[i[k]]; best[k]=dist[k]
    At["mni"]=lab; At["g"]=g; return At
'''
open(H,"w").write(t)
E
cat > at.py <<'E'
from g import *
b=L.nib.load(W+"mask2.nii.gz"); A=L.atlas(b); pickle.dump(A,open(W+"A.pkl","wb"))
print(sorted(set(A["L"]["lab"])))
for h in "LR": print(h,L.pd.Series(A[h]["lab"]).value_counts().filter(regex="central").to_dict(), A[h]["v"].min(0),A[h]["v"].max(0))
E
python at.py
```

```
['G-Ins-lg-and-S-cent-ins', 'G-and-S-cingul-Ant', 'G-and-S-cingul-Mid-Ant', 'G-and-S-cingul-Mid-Post', 'G-and-S-frontomargin', 'G-and-S-occipital-inf', 'G-and-S-paracentral', 'G-and-S-subcentral', 'G-and-S-transv-frontopol', 'G-cingul-Post-dorsal', 'G-cingul-Post-ventral', 'G-cuneus', 'G-front-inf-Opercular', 'G-front-inf-Orbital', 'G-front-inf-Triangul', 'G-front-middle', 'G-front-sup', 'G-insular-short', 'G-oc-temp-lat-fusifor', 'G-oc-temp-med-Lingual', 'G-oc-temp-med-Parahip', 'G-occipital-middle', 'G-occipital-sup', 'G-orbital', 'G-pariet-inf-Angular', 'G-pariet-inf-Supramar', 'G-parietal-sup', 'G-postcentral', 'G-precentral', 'G-precuneus', 'G-rectus', 'G-subcallosal', 'G-temp-sup-G-T-transv', 'G-temp-sup-Lateral', 'G-temp-sup-Plan-polar', 'G-temp-sup-Plan-tempo', 'G-temporal-inf', 'G-temporal-middle', 'Lat-Fis-ant-Horizont', 'Lat-Fis-ant-Vertical', 'Lat-Fis-post', 'Pole-occipital', 'Pole-temporal', 'S-calcarine', 'S-central', 'S-cingul-Marginalis', 'S-circular-insula-ant', 'S-circular-insula-inf', 'S-circular-insula-sup', 'S-collat-transv-ant', 'S-collat-transv-post', 'S-front-inf', 'S-front-middle', 'S-front-sup', 'S-interm-prim-Jensen', 'S-intrapariet-and-P-trans', 'S-oc-middle-and-Lunatus', 'S-oc-sup-and-transversal', 'S-oc-temp-lat', 'S-oc-temp-med-and-Lingual', 'S-occipital-ant', 'S-orbital-H-Shaped', 'S-orbital-lateral', 'S-orbital-med-olfact', 'S-parieto-occipital', 'S-pericallosal', 'S-postcentral', 'S-precentral-inf-part', 'S-precentral-sup-part', 'S-suborbital', 'S-subparietal', 'S-temporal-inf', 'S-temporal-sup', 'S-temporal-transverse', 'Unknown']
L {'S-central': 996, 'S-postcentral': 936, 'G-precentral': 693, 'G-postcentral': 651, 'G-and-S-subcentral': 494, 'G-and-S-paracentral': 397, 'S-precentral-inf-part': 369, 'S-precentral-sup-part': 338} [ -66.3094101  -103.55913544  -45.90224457] [ 1.43748295 68.67338562 77.02856445]
R {'S-central': 1019, 'S-postcentral': 870, 'G-precentral': 743, 'G-postcentral': 624, 'G-and-S-subcentral': 411, 'S-precentr
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; H=entries/eichert-2020/larynx.py
sed -i 's/^STRIP=.*/STRIP=("G-precentral","G-postcentral","S-central","G-and-S-subcentral")   # claims file O2 (a)/' $H
cat >> $H <<'E'
def region(At,labels,hemi=None,zmin=-99,zmax=99):
    """boolean over MNI brain-mask voxels"""
    g=At["g"]; k=np.isin(At["mni"],labels)&(g[:,2]>=zmin)&(g[:,2]<=zmax); return k if hemi is None else k&((g[:,0]<0)==(hemi=="L"))
def clusters(x,thr=3.5): return ni.label(x>thr,np.ones((3,3,3)))[0]      # 26-neighbour, FSL cluster's default
def local_maxima(x): return (x==ni.maximum_filter(x,size=3))&(x>0)
def peak(x,b,k):
    """highest voxel of map x within region k (O2 a): (MNI mm, value)"""
    v=x[b.get_fdata()>0]; i=np.flatnonzero(k); j=i[np.argmax(v[i])]; return mni_grid(b)[j],float(v[j])
def nearest_max(x,b,xyz):
    """local maximum nearest a printed coordinate (O2 b)"""
    m=b.get_fdata()>0; k=np.flatnonzero(local_maxima(x)[m]); g=mni_grid(b)[k]; j=np.argmin(np.linalg.norm(g-xyz,axis=1)); return g[j],float(x[m][k[j]])
def cl_at(cl,b,p): return int(cl[tuple(np.round(apply(np.linalg.inv(b.affine),np.atleast_2d(p))[0]).astype(int))])
E
cat > cg.py <<'E'
from g import *
b=L.nib.load(W+"mask2.nii.gz"); A=pickle.load(open(W+"A.pkl","rb")); G=pickle.load(open(W+"G.pkl","rb")); D=pickle.load(open(W+"D.pkl","rb"))
def maps(t,c): return {"deposited":D.get((t,c)),"gamma":G[t,c,"gamma"],"dgamma":G[t,c,"dgamma"]}
ST=L.STRIP
def show(t,c,regs):
    for n,x in maps(t,c).items():
        if x is None: continue
        cl=L.clusters(x); print(f"{t} {c} [{n}]")
        for nm,(h,z0,z1,pr) in regs.items():
            p,z=L.peak(x,b,L.region(A,ST,h,z0,z1)); q,zq=L.nearest_max(x,b,np.array(pr))
            print(f"   {nm:10s} printed {pr}  (a) {p.astype(int).tolist()} z {z:.2f} d {np.linalg.norm(p-pr):.1f} maxdiff {np.abs(p-pr).max():.0f} cl {L.cl_at(cl,b,p)} | (b) {q.astype(int).tolist()} z {zq:.2f} d {np.linalg.norm(q-pr):.1f} maxdiff {np.abs(q-pr).max():.0f} cl {L.cl_at(cl,b,q)}")
if __name__=="__main__":
    vv=lambda a,b_,c,d:{"L dorsal":("L",30,50,a),"R dorsal":("R",30,50,b_),"L ventral":("L",-99,29,c),"R ventral":("R",-99,29,d)}
    show("Factorial","vocalization",vv([-40,-16,36],[43,-13,38],[-58,-2,18],[60,-2,16]))
    show("ArtVoc","vowel",vv([-42,-16,40],[50,-6,40],[-58,-2,20],[58,-4,18]))
    show("Factorial","articulation",{"L":("L",-99,99,[-50,-12,32]),"R":("R",-99,99,[54,-2,32])})
    show("ArtVoc","lip",{"L":("L",-99,99,[-48,-10,40]),"R":("R",-99,99,[50,-8,36])})
    show("ArtVoc","tongue",{"L":("L",-99,99,[-52,-11,28]),"R":("R",-99,99,[56,-4,30])})
    for t,c in(("Factorial","vocalization"),("ArtVoc","vowel")):
        for n,x in maps(t,c).items():
            v=x[b.get_fdata()>0]; print(c,n,{h:int((v[L.region(A,[l for l in set(A['mni']) if l.startswith(('G-temp-sup','S-temporal-sup'))],h)]>3.5).sum()) for h in "LR"},{h:int((v[L.region(A,['G-temp-sup-Lateral','G-temp-sup-Plan-tempo','G-temp-sup-G-T-transv','G-temp-sup-Plan-polar'],h)]>3.5).sum()) for h in "LR"})
E
python cg.py
```

```
Factorial vocalization [deposited]
   L dorsal   printed [-40, -16, 36]  (a) [-38, -16, 32] z 4.22 d 4.5 maxdiff 4 cl 7 | (b) [-40, -14, 38] z 4.14 d 2.8 maxdiff 2 cl 7
   R dorsal   printed [43, -13, 38]  (a) [54, 8, 48] z 4.10 d 25.7 maxdiff 21 cl 54 | (b) [42, -12, 38] z 3.89 d 1.4 maxdiff 1 cl 47
   L ventral  printed [-58, -2, 18]  (a) [-58, -2, 18] z 4.86 d 0.0 maxdiff 0 cl 2 | (b) [-58, -2, 18] z 4.86 d 0.0 maxdiff 0 cl 2
   R ventral  printed [60, -2, 16]  (a) [58, -4, 16] z 4.58 d 2.8 maxdiff 2 cl 41 | (b) [58, -4, 16] z 4.58 d 2.8 maxdiff 2 cl 41
Factorial vocalization [gamma]
   L dorsal   printed [-40, -16, 36]  (a) [-40, -18, 34] z 4.22 d 2.8 maxdiff 2 cl 3 | (b) [-40, -18, 34] z 4.22 d 2.8 maxdiff 2 cl 3
   R dorsal   printed [43, -13, 38]  (a) [50, -6, 40] z 4.52 d 10.1 maxdiff 7 cl 24 | (b) [42, -10, 36] z 3.90 d 3.7 maxdiff 3 cl 24
   L ventral  printed [-58, -2, 18]  (a) [-58, -4, 18] z 4.44 d 2.0 maxdiff 2 cl 2 | (b) [-58, -4, 18] z 4.44 d 2.0 maxdiff 2 cl 2
   R ventral  printed [60, -2, 16]  (a) [60, -10, 8] z 4.72 d 11.3 maxdiff 8 cl 22 | (b) [60, -4, 16] z 4.19 d 2.0 maxdiff 2 cl 22
Factorial vocalization [dgamma]
   L dorsal   printed [-40, -16, 36]  (a) [-40, -18, 34] z 4.50 d 2.8 maxdiff 2 cl 3 | (b) [-40, -18, 34] z 4.50 d 2.8 maxdiff 2 cl 3
   R dorsal   printed [43, -13, 38]  (a) [50, -6, 40] z 4.79 d 10.1 maxdiff 7 cl 22 | (b) [42, -10, 36] z 4.11 d 3.7 maxdiff 3 cl 22
   L ventral  printed [-58, -2, 18]  (a) [-58, -4, 18] z 4.84 d 2.0 maxdiff 2 cl 2 | (b) [-58, -4, 18] z 4.84 d 2.0 maxdiff 2 cl 2
   R ventral  printed [60, -2, 16]  (a) [60, -10, 8] z 4.96 d 11.3 maxdiff 8 cl 22 | (b) [60, -4, 18] z 4.42 d 2.8 maxdiff 2 cl 22
ArtVoc vowel [deposited]
   L dorsal   printed [-42, -16, 40]  (a) [-42, -16, 40] z 4.67 d 0.0 maxdiff 0 cl 3 | (b) [-42, -16, 40] z 4.67 d 0.0 maxdiff 0 cl 3
   R dorsal   printed [50, -6, 40]  (a) [56, -2, 46] z 4.60 d 9.4 maxdiff 6 cl 41 | (b) [50, -6, 40] z 4.43 d 0.0 maxdiff 0 cl 41
   L ventral  printed [-58,
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > mp.py <<'E'
from g import *
import concurrent.futures as cf, pandas as pd
def sub(s):
    S=f"sub-{s:02d}"; o=[]; meta=[]
    for h in "LR":
        P=L.gii(f"derivatives/{S}/func/{S}_peaks_{h}.func.gii"); M={m:L.gii(f"derivatives/{S}/anat/{S}.{h}.{m}.native.func.gii").darrays[0].data for m in("T1vsT2","MT","R1","R2")}; M["thickness"]=L.gii(f"derivatives/{S}/anat/{S}.{h}.thickness.native.shape.gii").darrays[0].data
        v=L.gii(f"derivatives/{S}/anat/{S}.{h}.midthickness.native.surf.gii").darrays[0].data
        for a in P.darrays:
            k=a.data>0; c=v[k].mean(0) if k.any() else [np.nan]*3
            for m,x in M.items(): o.append(dict(s=s,h=h,roi=a.meta["Name"],map=m,value=float(x[k].mean()),n=int(k.sum()),nv=len(x),x=c[0],y=c[1],z=c[2],ctr=float(x[k][np.argmin(np.linalg.norm(v[k]-c,axis=1))])))
        meta.append((s,h,{m:(float(np.median(x)),float(np.percentile(x,99))) for m,x in M.items()}))
    return o,meta
if __name__=="__main__":
    with cf.ThreadPoolExecutor(6) as ex: R=list(ex.map(sub,range(1,21)))
    d=pd.DataFrame([r for o,_ in R for r in o]); d.to_pickle("mp.pkl")
    print(d.groupby(["h","roi"]).s.nunique()); print(d.groupby("map").value.describe()); print("nan/zero",d[(d.value.isna())|(d.value==0)])
    for o,m in R: print([ (a,b,{k:round(x[0],3) for k,x in c.items()}) for a,b,c in m])
    c=L.csv("derivatives/group/mpm/mpm_ROIs_zvals.csv"); c["roi"]=c.ROI.str.replace("\n","_"); mp={"T1vsT2":"T1vsT2","MT":"MT","R1":"R1","R2s_OLS":"R2"}; c["map"]=c["map"].map(mp)
    print(c.groupby(["map","roi","hemi"]).size().unstack())
    for m in("T1vsT2","MT","R1","R2"):
        for r in("dorsal_larynx","lip","tongue","ventral_larynx"):
            for h in "LR":
                a=c[(c["map"]==m)&(c.roi==r)&(c.hemi==h)].value.values; b_=d[(d["map"]==m)&(d.roi==r)&(d.h==h)].sort_values("s").value.values
                q=[(round(np.corrcoef(a,np.delete(b_,i))[0,1],3) if len(a)==19 else np.nan,i+1) for i in range(20)] if len(b_)==20 else []; print(m,r,h,len(a),len(b_),max(q) if q else None, end=" | ")
        print()
E
python mp.py
```

```
h  roi           
L  dorsal_larynx     20
   hand              20
   lip               20
   tongue            20
   ventral_larynx    20
R  dorsal_larynx     20
   lip               20
   tongue            20
   ventral_larynx    20
Name: s, dtype: int64
           count       mean       std  ...        50%        75%        max
map                                    ...                                 
MT         180.0   0.935694  0.074682  ...   0.942753   0.984906   1.088748
R1         180.0   0.653683  0.053177  ...   0.663180   0.685199   0.765105
R2         180.0  18.346871  1.421942  ...  18.246569  19.155575  25.345579
T1vsT2     180.0   0.318106  0.028111  ...   0.317081   0.332722   0.426744
thickness  180.0   2.589729  0.533309  ...   2.620666   2.945448   3.620890

[5 rows x 8 columns]
[... 50 more lines not kept]
```

**Agent**

The deposited CSV values don't line up with the patch means in subject order. The subjects may be ordered differently in the CSV, so I'm trying to match them by profile.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > mt.py <<'E'
import pandas as pd,numpy as np
from g import L
from scipy.optimize import linear_sum_assignment as lsa
d=pd.read_pickle("mp.pkl"); R=["dorsal_larynx","lip","tongue","ventral_larynx"]; M=["T1vsT2","MT","R1","R2"]
c=L.csv("derivatives/group/mpm/mpm_ROIs_zvals.csv"); c["roi"]=c.ROI.str.replace("\n","_"); c["map"]=c["map"].replace({"R2s_OLS":"R2"})
def blocks(q):   # subject index = position in the file, counted by repeats of the first cell
    out=[]
    for m in M:
        x=q[q["map"]==m].reset_index(drop=True); k=-1; last=99; order={(r,h):i for i,(r,h) in enumerate([(r,h) for r in R+["precentral"] for h in "LR"])}
        for _,w in x.iterrows():
            o=order[w.roi,w.hemi]; k+=o<=last; last=o; out.append((k,m,w.roi,w.hemi,w.value))
    return pd.DataFrame(out,columns=["k","map","roi","h","v"])
B=blocks(c); print(B.groupby("map").k.nunique())
C=B[B.roi!="precentral"].pivot_table(index="k",columns=["map","roi","h"],values="v")
for col in("value","ctr"):
    V=d[d.roi.isin(R)].pivot_table(index="s",columns=["map","roi","h"],values=col)[C.columns]; 
    for ms in (["MT","R1","R2"],["T1vsT2"],["MT"],["R1"],["R2"]):
        keep=[k for k in C.columns if k[0] in ms]
        Z=lambda X:(X-X.stack([1,2],future_stack=True).mean()/1 if False else X)
        a=C[keep]; v=V[keep].copy()
        for m in ms: 
            v[m]=((v[m]-v[m].values.mean())/v[m].values.std()).values
        a=a.fillna(0); cost=((a.values[:,None]-v.values[None])**2).mean(2); i,j=lsa(cost); print(col,ms,"match",(j+1).tolist(),"rms matched",np.sqrt(cost[i,j].mean()).round(3),"r",np.corrcoef(a.values.ravel(),v.values[j].ravel())[0,1].round(3),"identity rms",np.sqrt(np.mean([cost[x,x] for x in range(18)])).round(3))
E
python mt.py
```

```
map
MT        19
R1        19
R2        19
T1vsT2    19
Name: k, dtype: int64
value ['MT', 'R1', 'R2'] match [6, 20, 4, 1, 13, 11, 5, 8, 15, 12, 19, 3, 18, 9, 14, 17, 7, 10, 2] rms matched 0.15 r 0.991 identity rms 1.16
value ['T1vsT2'] match [6, 20, 4, 1, 13, 11, 5, 8, 15, 12, 19, 3, 18, 9, 14, 17, 7, 10, 2] rms matched 0.163 r 0.994 identity rms 1.247
value ['MT'] match [6, 20, 4, 1, 13, 11, 5, 8, 15, 12, 19, 3, 18, 9, 14, 17, 7, 10, 2] rms matched 0.146 r 0.99 identity rms 1.135
value ['R1'] match [6, 20, 4, 1, 13, 11, 5, 8, 15, 12, 19, 3, 18, 9, 14, 17, 7, 10, 2] rms matched 0.144 r 0.996 identity rms 1.138
value ['R2'] match [6, 20, 4, 1, 13, 11, 5, 8, 15, 12, 19, 3, 18, 9, 14, 17, 7, 10, 2] rms matched 0.158 r 0.993 identity rms 1.206
ctr ['MT', 'R1', 'R2'] match [6, 20, 4, 1, 13, 11, 5, 8, 15, 12, 19, 3, 18, 9, 14, 17, 7, 10, 2] rms matched 0.343 r 0.941 identity rms 1.182
ctr ['T1vsT2'] match [6, 20, 4, 1, 13, 11, 5, 8, 15, 12, 16, 3, 18, 9, 14, 17, 7, 10, 2] rms matched 0.333 r 0.946 identity rms 1.228
ctr ['MT'] match [6, 20, 4, 1, 13, 11, 5, 8, 15, 12, 19, 3, 18, 9, 14, 17, 7, 10, 2] rms matched 0.371 r 0.93 identity rms 1.175
ctr ['R1'] match [6, 20, 4, 1, 13, 11, 5, 8, 15, 12, 19, 3, 18, 9, 14, 17, 7, 10, 2] rms matched 0.269 r 0.969 identity rms 1.137
ctr ['R2'] match [6, 12, 4, 1, 13, 11, 5, 8, 15, 20, 19, 3, 18, 9, 14, 17, 7, 10, 2] rms matched 0.336 r 0.944 identity rms 1.232
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; uv pip install -q scikit-learn; cat >> entries/eichert-2020/larynx.py <<'E'

# ---------- statistics (mpm_stats.r: lmerTest with a random intercept per subject, Type III anova, emmeans with Tukey)
def _sum(x,lev):
    m=np.zeros((len(x),len(lev)-1)); x=np.asarray(x)
    for i,l in enumerate(lev[:-1]): m[x==l,i]=1
    m[x==lev[-1]]=-1; return m
class LMM:
    """REML random-intercept model with Satterthwaite degrees of freedom, as lmerTest's default"""
    def __init__(s,d,y,facs,group):
        from itertools import combinations
        s.lev={f:sorted(d[f].unique()) for f in facs}; B={f:_sum(d[f],s.lev[f]) for f in facs}; X=[np.ones((len(d),1))]; s.term={}; p=1
        for k in range(1,len(facs)+1):
            for c in combinations(facs,k):
                m=B[c[0]]
                for f in c[1:]: m=(m[:,:,None]*B[f][:,None,:]).reshape(len(d),-1)
                X.append(m); s.term[":".join(c)]=np.arange(p,p+m.shape[1]); p+=m.shape[1]
        s.X=np.hstack(X); s.y=d[y].values.astype(float); s.n,s.p=s.X.shape; g=pd.factorize(d[group])[0]; s.G=[np.flatnonzero(g==i) for i in range(g.max()+1)]
        r=s.y-s.X@np.linalg.lstsq(s.X,s.y,rcond=None)[0]; v=r@r/(s.n-s.p)
        o=min((op.minimize(lambda t:s.dev(np.exp(t)),np.log([v,v*k]),method="Nelder-Mead",options=dict(xatol=1e-6,fatol=1e-8,maxiter=2000)) for k in(.3,.01)),key=lambda o:o.fun)
        s.th=np.exp(o.x); s.singular=s.th[1]<1e-5*s.th[0]
        if s.singular: s.th=np.array([v,0.])
        s.C=s.cov(s.th); s.b=s.C@s._xy; s.A=np.linalg.inv(s.hess()/2) if not s.singular else None
    def cov(s,t):
        a=np.zeros((s.p,s.p)); b=np.zeros(s.p); s._ld=0; s._yy=0
        for i in s.G:
            n=len(i); k=t[1]/(t[0]+n*t[1]); X=s.X[i]; y=s.y[i]; sx=X.sum(0); sy=y.sum(); a+=(X.T@X-k*np.outer(sx,sx))/t[0]; b+=(X.T@y-k*sx*sy)/t[0]; s._yy+=(y@y-k*sy*sy)/t[0]; s._ld+=(n-1)*np.log(t[0])+np.log(t[0]+n*t[1])
        s._xy=b; s._a=a; return np.linalg.inv(a)
    def dev(s,t): C=s.cov(t); return s._ld+np.linalg.slogdet(s._a)[1]+s._yy-s._xy@C@s._xy
    def hess(s):
        h=s.th*1e-3; H=np.zeros((2,2)); f=s.dev
        for i in range(2):
            for j in range(2):
                e=np.zeros(2); e[i]=h[i]; g=np.zeros(2); g[j]=h[j]; H[i,j]=(f(s.th+e+g)-f(s.th+e-g)-f(s.th-e+g)+f(s.th-e-g))/(4*h[i]*h[j])
        s.cov(s.th); return H
    def df(s,l):
        if s.singular: return float(s.n-s.p)
        h=s.th*1e-3; g=[]
        for i in range(2): e=np.zeros(2); e[i]=h[i]; g.append((l@s.cov(s.th+e)@l-l@s.cov(s.th-e)@l)/(2*h[i]))
        g=np.array(g); return float(2*(l@s.C@l)**2/(g@s.A@g))
    def anova(s):
        out=[]
        for t,i in s.term.items():
            b=s.b[i]; V=s.C[np.ix_(i,i)]; F=b@np.linalg.solve(V,b)/len(i); w,P=np.linalg.eigh(V); nu=[]
            for k in range(len(i)): l=np.zeros(s.p); l[i]=P[:,k]; nu.append(s.df(l))
            nu=np.array(nu); q=len(i); E=(nu[nu>2]/(nu[nu>2]-2)).sum(); d=nu[0] if q==1 else 2*E/(E-q)
            out.append((t,q,round(d,1),F,stats.f.sf(F,q,d)))
        return pd.DataFrame(out,columns=["term","df","den df","F","p"]).set_index("term")
    def L(s,**at):
        """estimated marginal mean as a row vector over the coefficients, averaged equally over factors not given"""
        l=np.zeros(s.p); l[0]=1; e={f:_sum([v],s.lev[f])[0] for f,v in at.items()}
        for t,i in s.term.items():
            fs=t.split(":")
            if all(f in e for f in fs):
                m=e[fs[0]]
                for f in fs[1:]: m=np.outer(m,e[f]).ravel()
                l[i]=m
        return l
    def pairs(s,f):
        k=s.lev[f]; o=[]
        for i in range(len(k)):
            for j in range(i+1,len(k)):
                l=s.L(**{f:k[i]})-s.L(**{f:k[j]}); d=l@s.b; se=np.sqrt(l@s.C@l); nu=s.df(l); t=d/se; o.append((k[i],k[j],d,se,nu,t,float(stats.studentized_range.sf(abs(t)*2**.5,len(k),nu)) if len(k)>2 else float(2*stats.t.sf(abs(t),nu))))
        return pd.DataFrame(o,columns=["a","b","a - b","SE","df","t","p (Tukey)"])
    def emm(s,**at): return float(s.L(**at)@s.b)
E
cat > st.py <<'E'
from g import *; import pandas as pd
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA
from sklearn.model_selection import StratifiedKFold,LeaveOneGroupOut,cross_val_score
d=pd.read_pickle("mp.pkl"); R=["dorsal_larynx","lip","tongue","ventral_larynx"]; M=["T1vsT2","MT","R1","R2"]
pd.set_option("display.width",200)
def prep(d,drop,clean,col="value",hand=True):
    x=d[~d.s.isin(drop)].copy(); x["v"]=x[col]
    if clean: t=x[(x["map"]=="thickness")&(x.v<2)][["s","h","roi"]]; k=set(map(tuple,t.values)); x=x[[tuple(r) not in k for r in x[["s","h","roi"]].values]]
    if not hand: x=x[x.roi!="hand"]
    x["zs"]=x.groupby("map").v.transform(lambda v:(v-v.mean())/v.std(ddof=0)); return x
def rep(x,facs,y="zs"):
    m=L.LMM(x,y,facs,"s"); print("n",m.n,"singular",m.singular,"th",m.th.round(4)); print(m.anova().round(4).to_string()); print(m.pairs("roi").round(4).to_string()); return m
for drop in([16],[19]):
    for clean in(False,True):
        x=prep(d,drop,clean); q=x[x.roi.isin(R)&x["map"].isin(M)]; print("=== drop",drop,"clean",clean); m=rep(q,["roi","h","map"])
        print({(r,h):round(m.emm(roi=r,h=h),2) for r in R for h in "LR"})
    t=x[(x["map"]=="thickness")&x.roi.isin(R)]; print("--thickness"); m=rep(t,["roi","h"],"v"); print({r:round(m.emm(roi=r),3) for r in R},{r:round(m.emm(h=r),3) for r in "LR"})
    w=x[x.roi.isin(["dorsal_larynx","ventral_larynx"])&x["map"].isin(M)].pivot_table(index=["s","h","roi"],columns="map",values="zs")[M].reset_index(); y=(w.roi=="ventral_larynx").astype(int).values; X=w[M].values; f=LDA(solver="svd").fit(X,y)
    print("LDA n",len(y),y.sum(),"w",dict(zip(M,f.coef_[0].round(2))),"b",f.intercept_.round(2),"acc",f.score(X,y).round(3),"loso",(lambda p:p)(np.mean([LDA().fit(X[a],y[a]).predict(X[b]).tolist()==0 for a,b in []]) if 0 else np.mean(np.concatenate([LDA().fit(X[a],y[a]).predict(X[b])==y[b] for a,b in LeaveOneGroupOut().split(X,y,w.s)]))).round(3),"5fold",[round(cross_val_score(LDA(),X,y,cv=StratifiedKFold(5,shuffle=True,random_state=k)).mean(),3) for k in range(5)])
E
python st.py
```

```
Exit code 1
=== drop [16] clean False
n 608 singular False th [0.6596 0.1034]
           df  den df        F       p
term                                  
roi         3   558.0  53.4445  0.0000
h           1   558.0  37.9183  0.0000
map         3   558.0   0.1708  0.9161
roi:h       3   558.0   5.2753  0.0014
roi:map     9   558.0   0.9633  0.4695
h:map       3   558.0  12.0182  0.0000
roi:h:map   9   558.0   1.4658  0.1572
               a               b   a - b      SE        df        t  p (Tukey)
0  dorsal_larynx             lip  0.3637  0.0932  558.0034   3.9040     0.0006
1  dorsal_larynx          tongue  0.1364  0.0932  558.0034   1.4636     0.4603
2  dorsal_larynx  ventral_larynx  1.0820  0.0932  558.0034  11.6135     0.0000
3            lip          tongue -0.2274  0.0932  558.0034  -2.4404     0.0708
4            lip  ventral_larynx  0.7182  0.0932  558.0034   7.7095     0.0000
5         tongue  ventral_larynx  0.9456  0.0932  558.0034  10.1498     0.0000
{('dorsal_larynx', 'L'): 0.25, ('dorsal_larynx', 'R'): 0.5, ('lip', 'L'): -0.37, ('lip', 'R'): 0.39, ('tongue', 'L'): -0.03, ('tongue', 'R'): 0.5, ('ventral_larynx', 'L'): -0.75, ('ventral_larynx', 'R'): -0.67}
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i 's/(lambda p:p)(np.mean(\[LDA.*for a,b in \[\]\]) if 0 else np.mean(\(.*\)))\.round(3),"5fold"/round(float(np.mean(\1)),3),"5fold"/' st.py; grep -c 'round(float(np.mean(np.concat' st.py
cat > cs.py <<'E'
from st0 import *
from mt import blocks,B
order=[6,20,4,1,13,11,5,8,15,12,19,3,18,9,14,17,7,10,2]
B2=blocks(L.csv("derivatives/group/mpm/mpm_ROIs_zvals_gr_2.csv").assign(roi=lambda c:c.ROI.str.replace("\n","_"),map=lambda c:c["map"].replace({"R2s_OLS":"R2"})))
C=B.rename(columns={"k":"s","v":"zs"}); C["s"]=[order[k] for k in C.s]; print("NaN rows",C[C.zs.isna()])
x=C[C.roi.isin(R)].dropna(); print("AUTHORS' z, 4 ROIs"); m=rep(x,["roi","h","map"]); m=rep(x,["roi","h"])
print({(r,h):round(m.emm(roi=r,h=h),2) for r in R for h in "LR"})
y=prep(d,[16],False); y=y[y.roi.isin(R)&y["map"].isin(M)]
j=x.merge(y[["s","h","roi","map","value","ctr","zs"]],on=["s","h","roi","map"],suffixes=("_a","_m")); 
for mm in M:
    q=j[j["map"]==mm]; p=np.polyfit(q.value,q.zs_a,1); e=q.zs_a-np.polyval(p,q.value); print(mm,"r",np.corrcoef(q.value,q.zs_a)[0,1].round(4),"max resid",np.abs(e).max().round(2)); print(q.assign(e=e).loc[np.abs(e)>.4,["s","h","roi","value","zs_a","e"]].round(2).to_string())
print("mine, without map"); rep(y,["roi","h"])
g=pd.read_csv if 0 else None
print("gr2 rows by roi",B2[B2.roi!="precentral"].groupby(["map","roi","h"]).size().unstack().to_string())
E
python - <<'E'
t=open("st.py").read(); i=t.index("for drop in"); open("st0.py","w").write(t[:i])
E
sed -i 's/^for col in/if __name__=="__main__":\n for col in/; ' mt.py; python - <<'E'
t=open("mt.py").read(); i=t.index('if __name__'); h,b=t[:i],t[i:]; l=b.split("\n"); open("mt.py","w").write(h+"\n".join([l[0]]+[" "+x if k>1 else x for k,x in enumerate(l[1:],1)]))
E
python cs.py; python st.py | grep -A1 "LDA\|==="
```

```
1
map
MT        19
R1        19
R2        19
T1vsT2    19
Name: k, dtype: int64
NaN rows Empty DataFrame
Columns: [s, map, roi, h, zs]
Index: []
AUTHORS' z, 4 ROIs
n 607 singular False th [0.6111 0.0992]
           df  den df        F       p
term                                  
roi         3   557.0  60.6078  0.0000
h           1   557.0  44.5689  0.0000
map         3   557.0   0.5907  0.6213
roi:h       3   557.0   3.9118  0.0088
roi:map     9   557.0   1.0611  0.3900
h:map       3   557.0  13.7629  0.0000
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > ld.py <<'E'
from st0 import *; import zlib
def lda(x,cv=True):
    w=x[x.roi.isin(["dorsal_larynx","ventral_larynx"])&x["map"].isin(M)].pivot_table(index=["s","h","roi"],columns="map",values="zs")[M].dropna().reset_index(); y=(w.roi=="ventral_larynx").astype(int).values; X=w[M].values; f=LDA(solver="svd").fit(X,y)
    lo=np.mean(np.concatenate([LDA().fit(X[a],y[a]).predict(X[b])==y[b] for a,b in LeaveOneGroupOut().split(X,y,w.s)])); sd=zlib.crc32(b"eichert-2020/lda-larynx-accuracy")
    print("n",len(y),y.sum(),dict(zip(M,f.coef_[0].round(2))),f.intercept_.round(2),"fit",round(float(f.score(X,y)),3),"loso",round(float(lo),3),"5fold",[round(float(cross_val_score(LDA(),X,y,cv=StratifiedKFold(5,shuffle=True,random_state=(sd+k)%2**32)).mean()),3) for k in(0,1000,2000,3000,4000)],"unshuffled",round(float(cross_val_score(LDA(),X,y,cv=5).mean()),3))
for dr in([16],[19],[]):
    for cl in(True,False): print(dr,cl,end=" "); lda(prep(d,dr,cl))
from mt import blocks
o=[6,20,4,1,13,11,5,8,15,12,19,3,18,9,14,17,7,10,2]
B2=blocks(L.csv("derivatives/group/mpm/mpm_ROIs_zvals_gr_2.csv").assign(roi=lambda c:c.ROI.str.replace("\n","_"),map=lambda c:c["map"].replace({"R2s_OLS":"R2"}))).rename(columns={"k":"s","v":"zs"}); 
print("subjects per map in gr2",B2.groupby("map").s.nunique().to_dict())
# assign subjects in gr2 through the full file is not needed for the fit: rows are in the same order in each map
z=[]
for r in("dorsal_larynx","ventral_larynx"):
    for h in "LR": q=np.array([B2[(B2["map"]==m)&(B2.roi==r)&(B2.h==h)].zs.values for m in M]).T; z.append((q,np.full(len(q),int(r[0]=="v"))))
X=np.vstack([a for a,_ in z]);y=np.concatenate([b for _,b in z]);f=LDA().fit(X,y); print("authors' z >2mm:",len(y),dict(zip(M,f.coef_[0].round(2))),f.intercept_.round(2),"fit",round(float(f.score(X,y)),3),"5fold",[round(float(cross_val_score(LDA(),X,y,cv=StratifiedKFold(5,shuffle=True,random_state=k)).mean()),3) for k in range(5)])
x=prep(d,[16],True); x=x[x["map"].isin(M)]; RR=["hand"]+R; V=x.pivot_table(index=["s","h","roi"],columns="map",values="value")[M]; K=np.full((2,5,5,20),np.nan)
for hi,h in enumerate("LR"):
    for i,a in enumerate(RR):
        for j,b_ in enumerate(RR):
            for s in range(1,21):
                if (s,h,a) in V.index and (s,h,b_) in V.index: K[hi,i,j,s-1]=np.abs(V.loc[(s,h,a)]-V.loc[(s,h,b_)]).sum()
D=np.nanmean(np.nanmean(K,3),0); print(pd.DataFrame(D,RR,RR).round(2)); D[np.diag_indices(5)]=np.nan; print("mean dist hand",dict(zip(RR,np.nanmean(D,1).round(2))),"no hand",dict(zip(R,np.nanmean(D[1:,1:],1).round(2))))
E
python ld.py
```

```
/tmp/claude-1001/w/ld.py:23: RuntimeWarning: Mean of empty slice
  D=np.nanmean(np.nanmean(K,3),0); print(pd.DataFrame(D,RR,RR).round(2)); D[np.diag_indices(5)]=np.nan; print("mean dist hand",dict(zip(RR,np.nanmean(D,1).round(2))),"no hand",dict(zip(R,np.nanmean(D[1:,1:],1).round(2))))
[16] True n 67 37 {'T1vsT2': np.float64(-0.55), 'MT': np.float64(-1.52), 'R1': np.float64(-0.68), 'R2': np.float64(-0.82)} [-0.43] fit 0.851 loso 0.791 5fold [0.836, 0.804, 0.808, 0.835, 0.803] unshuffled 0.791
[16] False n 76 38 {'T1vsT2': np.float64(-0.6), 'MT': np.float64(-1.11), 'R1': np.float64(-0.73), 'R2': np.float64(-0.56)} [-0.56] fit 0.816 loso 0.789 5fold [0.79, 0.761, 0.763, 0.788, 0.788] unshuffled 0.762
[19] True n 68 37 {'T1vsT2': np.float64(-0.63), 'MT': np.float64(-1.22), 'R1': np.float64(-0.67), 'R2': np.float64(-0.96)} [-0.42] fit 0.824 loso 0.794 5fold [0.809, 0.823, 0.826, 0.825, 0.796] unshuffled 0.778
[19] False n 76 38 {'T1vsT2': np.float64(-0.63), 'MT': np.float64(-1.0), 'R1': np.float64(-0.67), 'R2': np.float64(-0.69)} [-0.55] fit 0.816 loso 0.776 5fold [0.776, 0.788, 0.789, 0.774, 0.788] unshuffled 0.749
[] True n 71 39 {'T1vsT2': np.float64(-0.72), 'MT': np.float64(-1.19), 'R1': np.float64(-0.64), 'R2': np.float64(-0.95)} [-0.37] fit 0.831 loso 0.803 5fold [0.83, 0.83, 0.831, 0.802, 0.83] unshuffled 0.787
[] False n 80 40 {'T1vsT2': np.float64(-0.71), 'MT': np.float64(-0.92), 'R1': np.float64(-0.63), 'R2': np.float64(-0.68)} [-0.52] fit 0.8 loso 0.787 5fold [0.775, 0.787, 0.8, 0.775, 0.775] unshuffled 0.762
map
MT        19
R1        19
R2        19
T1vsT2    19
Name: k, dtype: int64
subjects per map in gr2 {'MT': 19, 'R1': 19, 'R2': 19, 'T1vsT2': 19}
authors' z >2mm: 67 {'T1vsT2': np.float64(-0.71), 'MT': np.float64(-1.68), 'R1': np.float64(-0.82), 'R2': np.float64(-0.82)} [-0.16] fit 0.851 5fold [0.834, 0.79, 0.854, 0.849, 0.852]
                hand  dorsal_larynx   lip  tongue  ventral_larynx
hand            0.00           0.83  1.23    0.98            
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > sm.py <<'E'
from cg import *
m=b.get_fdata()>0; g=A["g"]; HO=L.tfn("HO"); assert np.allclose(HO.affine,b.affine); sma=(HO.get_fdata()[m]==26); print("SMA vox",sma.sum(),g[sma].min(0),g[sma].max(0))
cb=L.tfn("CB"); cbl=L.samp(np.asarray(cb.dataobj).astype(np.float32),cb.affine,g,order=0); 
E3={("Factorial","vocalization"):2.,("ArtVoc","vowel"):3.5,("ArtVoc","lip"):3.5,("ArtVoc","tongue"):3.5,("Factorial","articulation"):3.5}
def sub(x,k): y=np.zeros(x.shape,np.float32); v=x[m].copy(); v[~k]=0; y[m]=v; return y
for (t,c),th in E3.items():
    for n,x in maps(t,c).items():
        out=[]
        for thr in sorted({3.5,th}):
            cl=L.clusters(sub(x,sma),thr); sz=np.bincount(cl[cl>0]) if cl.max() else []; cl2=L.clusters(x,thr)[m]; w=np.unique(cl2[sma&(x[m]>thr)]); out.append((thr,[int(i) for i in sz if i],len(w)))
        o=[(h,L.peak(x,b,sma&((g[:,0]<0) if h=="L" else (g[:,0]>=0)))) for h in "LR"]; p=L.peak(x,b,sma)
        print(c,n,"SMA max",p[0].astype(int),round(p[1],2),[(h,q[0].astype(int).tolist(),round(q[1],2)) for h,q in o],"clusters (thr,sizes,whole-brain cl)",out)
lc=(cbl>0)&(g[:,0]<-2)&(cbl!=6)
import json
for t,c in E3:
    for n,x in maps(t,c).items():
        y=sub(x,(cbl>0)&(g[:,0]<=0)); lm=L.local_maxima(y)&(y>3.5); i=np.argwhere(lm); z=y[lm]; cl=L.clusters(y); P=[(L.apply(b.affine,a[None])[0].astype(int).tolist(),round(float(v),2),int(cl[tuple(a)]),int(cbl[np.flatnonzero((g==L.apply(b.affine,a[None])[0]).all(1))[0]])) for a,v in sorted(zip(i,z),key=lambda q:-q[1])][:7]
        print(c,n,"CB-L maxima",P)
E
python sm.py
```

```
SMA vox 1484 [-12. -14.  40.] [12.  8. 74.]
vocalization deposited SMA max [ 2  6 66] 2.86 [('L', [-10, 6, 42], 1.78), ('R', [2, 6, 66], 2.86)] clusters (thr,sizes,whole-brain cl) [(2.0, [31], 1), (3.5, [], 0)]
vocalization gamma SMA max [ 4  6 68] 3.07 [('L', [-2, 0, 68], 2.51), ('R', [4, 6, 68], 3.07)] clusters (thr,sizes,whole-brain cl) [(2.0, [72], 1), (3.5, [], 0)]
vocalization dgamma SMA max [ 2  4 66] 3.03 [('L', [-2, 0, 68], 2.28), ('R', [2, 4, 66], 3.03)] clusters (thr,sizes,whole-brain cl) [(2.0, [60], 1), (3.5, [], 0)]
vowel deposited SMA max [ 0  4 64] 4.69 [('L', [-2, 2, 66], 4.61), ('R', [0, 4, 64], 4.69)] clusters (thr,sizes,whole-brain cl) [(3.5, [113, 1], 2)]
vowel gamma SMA max [-2  2 66] 4.49 [('L', [-2, 2, 66], 4.49), ('R', [0, 2, 66], 4.42)] clusters (thr,sizes,whole-brain cl) [(3.5, [143], 1)]
vowel dgamma SMA max [-2  2 66] 4.21 [('L', [-2, 2, 66], 4.21), ('R', [0, 2, 66], 4.14)] clusters (thr,sizes,whole-brain cl) [(3.5, [70], 1)]
lip deposited SMA max [-4 -2 58] 4.57 [('L', [-4, -2, 58], 4.57), ('R', [6, 0, 64], 4.12)] clusters (thr,sizes,whole-brain cl) [(3.5, [168], 1)]
lip gamma SMA max [-4 -4 60] 4.64 [('L', [-4, -4, 60], 4.64), ('R', [0, -4, 64], 4.23)] clusters (thr,sizes,whole-brain cl) [(3.5, [279], 1)]
lip dgamma SMA max [-4 -4 60] 4.51 [('L', [-4, -4, 60], 4.51), ('R', [0, -4, 62], 3.97)] clusters (thr,sizes,whole-brain cl) [(3.5, [175], 1)]
tongue deposited SMA max [-6  0 54] 5.31 [('L', [-6, 0, 54], 5.31), ('R', [0, 2, 52], 4.46)] clusters (thr,sizes,whole-brain cl) [(3.5, [501], 1)]
tongue gamma SMA max [-6 -2 60] 5.7 [('L', [-6, -2, 60], 5.7), ('R', [6, -2, 58], 4.89)] clusters (thr,sizes,whole-brain cl) [(3.5, [618], 1)]
tongue dgamma SMA max [-6 -2 60] 5.51 [('L', [-6, -2, 60], 5.51), ('R', [6, -2, 58], 4.5)] clusters (thr,sizes,whole-brain cl) [(3.5, [395, 2], 1)]
articulation deposited SMA max [ 8  0 58] 4.16 [('L', [-4, -6, 58], 4.15), ('R', [8, 0, 58], 4.16)] clusters (thr,sizes,whole-brain cl) [(3.5, [8, 11], 2)]
articul
[... 17 more lines not kept]
```

**Agent**

Cerebellar and SMA coordinates match nearly exactly. Now the condition-against-rest claims, overlaps and count maps, then the individual maxima.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > rest.py <<'E'
from cg import *
m=b.get_fdata()>0; g=A["g"]; R=load(); mg=A["mni"]
def desc(x,labs,h,z0,z1,thr=3.5):
    k=L.region(A,labs,h,z0,z1); p,z=L.peak(x,b,k); return p.astype(int).tolist(),round(z,2),int((x[m][k]>thr).sum())
for t,c in(("ArtVoc","breathe_rest"),("Factorial","covert_rest"),("ArtVoc","vowel_rest"),("ArtVoc","vowel")):
    for n in("deposited","gamma","dgamma"):
        x=maps(t,c)[n] if (t,c) in D or n!="deposited" else None
        if x is None: continue
        near=np.linalg.norm(g-np.array([55,0,43]),axis=1); gy=near<10; gy&=np.isin(mg,["G-precentral"]); q=L.nearest_max(x,b,np.array([55,0,43])); q2=L.nearest_max(x,b,np.array([43,-13,38]))
        print(c,n,"R precentral z30-50",desc(x,["G-precentral"],"R",30,50),"L",desc(x,["G-precentral"],"L",30,50),"| within 10mm of (55,0,43) max",round(float(x[m][gy].max()),2),"| near max",q[0].astype(int).tolist(),round(q[1],2),"| CS",desc(x,["S-central"],"R",30,50),"near(43,-13,38)",q2[0].astype(int).tolist(),round(q2[1],2),"| strip R",desc(x,ST,"R",30,50))
# volumetric count maps
def count(t,c,k,thr=None):
    n=np.zeros(len(g),int)
    for s in range(1,21):
        o=R[s,t][k]; i=o["cons"].index(c); z=o["mni"][0,i]/np.sqrt(np.maximum(o["mni"][1,i],1e-9)); n+=((z>(thr or o["thr"]))&o["mni_ok"])
    x=np.zeros(b.shape,np.float32); x[m]=n; return x
for t,c,th in(("ArtVoc","breathe_rest",1.96),("Factorial","covert_rest",None),("ArtVoc","vowel_rest",None),("ArtVoc","vowel",None),("Factorial","articulation",None),("ArtVoc","tongue",None),("ArtVoc","lip",None),("Factorial","vocalization",None)):
    for k in("gamma","dgamma"):
        x=count(t,c,k,th); near=np.linalg.norm(g-np.array([55,0,43]),axis=1)<10
        print("count",c,k,"R preC",desc(x,["G-precentral"],"R",30,50,4),"near55 max",x[m][near&(mg=="G-precentral")].max(),"R CS",desc(x,["S-central"],"R",30,50,4),"CS both max",x[m][L.region(A,["S-central"])].max(), "strip",x[m][L.region(A,ST)].max())
# overlap
for n in("deposited","gamma","dgamma"):
    X=maps("ArtVoc","tongue")[n];Y=maps("Factorial","articulation")[n]
    for h in "LR":
        k=L.region(A,ST,h); u=X[m]>3.5;v=Y[m]>3.5; px,_=L.peak(X,b,k);py,_=L.peak(Y,b,k); ix=int(np.flatnonzero((g==px).all(1))[0]);iy=int(np.flatnonzero((g==py).all(1))[0]); print("overlap",n,h,"shared",(u&v&k).sum(),"dice",round(2*(u&v&k).sum()/((u&k).sum()+(v&k).sum()),2),"tongue max z in artic",Y[m][ix].round(2),"artic max z in tongue",X[m][iy].round(2))
for n in("deposited","gamma","dgamma"):
    x=maps("ArtVoc","vowel")[n]
    print("vowel",n,{h:dict(CSd=desc(x,["S-central"],h,30,50),PrG=desc(x,["G-precentral"],h,30,50),ven=desc(x,["G-precentral","G-and-S-subcentral"],h,-99,29.9),STG=desc(x,[l for l in set(mg) if l.startswith("G-temp-sup")],h,-99,99)) for h in "LR"})
x=D["ArtVoc","vowel"]; HO=L.tfn("HO").get_fdata()==26; cl=L.clusters(x); w=[i for i in np.unique(cl[HO&(cl>0)])]
for i in w: a=np.argwhere(cl==i); p=a[np.argmax(x[cl==i])]; print("SMA cluster",i,"size",len(a),"in SMA",int((HO&(cl==i)).sum()),"peak",L.apply(b.affine,p[None])[0],x[tuple(p)].round(2),"voxel",L.apply(b.affine,np.argwhere(HO&(cl==i))[:1]))
E
python rest.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > cnt.py <<'E'
from g import *
import scipy.sparse as sp
from scipy.sparse.csgraph import connected_components as cc
A=pickle.load(open(W+"A.pkl","rb"))
N={("ArtVoc","lip"),("ArtVoc","tongue"),("ArtVoc","vowel"),("Factorial","articulation"),("Factorial","vocalization")}
def comps(f,k):
    e=np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]); e=e[k[e].all(1)]; n=len(k); l=cc(sp.coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)),directed=False)[1]; return np.where(k,l,-1)
for t,c in sorted(N):
    for h in "LR":
        x=L.gii(f"derivatives/group/func/task/group_task-{t}_{c}_count_{h}.32k_fs_LR.func.gii").darrays[0].data; a=A[h]; v=a["v"]; st=np.isin(a["lab"],L.STRIP); cs=a["lab"]=="S-central"
        dor=st&(v[:,2]>=30)&(v[:,2]<=50); ven=st&(v[:,2]<30); l=comps(a["f"],(x>4)&st); l2=comps(a["f"],x>4)
        def pk(k): i=np.flatnonzero(k)[np.argmax(x[k])]; return int(x[i]),v[i].round(0).tolist(),a["lab"][i],int(l[i]),int(l2[i])
        sz={int(i):(int((l==i).sum()),v[l==i][:,2].min().round(0),v[l==i][:,2].max().round(0),int(x[l==i].max())) for i in np.unique(l[l>=0]) if (l==i).sum()>5}
        print(c,h,"CS max",int(x[cs].max()),"strip max",pk(st),"dorsal",pk(dor),"ventral",pk(ven),"comps",sz)
E
python cnt.py
```

```
breathe_rest gamma R precentral z30-50 ([56, 4, 46], 2.46, 0) L ([-48, -8, 50], 2.27, 0) | within 10mm of (55,0,43) max 2.46 | near max [56, 4, 46] 2.46 | CS ([40, -20, 32], 1.17, 0) near(43,-13,38) [40, -22, 32] 1.46 | strip R ([56, 4, 46], 2.46, 0)
breathe_rest dgamma R precentral z30-50 ([50, -2, 44], 3.12, 0) L ([-48, -8, 50], 2.6, 0) | within 10mm of (55,0,43) max 3.12 | near max [54, 6, 44] 2.45 | CS ([36, -22, 50], 2.63, 0) near(43,-13,38) [40, -22, 32] 1.88 | strip R ([50, -2, 44], 3.12, 0)
covert_rest gamma R precentral z30-50 ([56, 4, 42], 4.73, 128) L ([-48, -8, 48], 4.99, 156) | within 10mm of (55,0,43) max 4.73 | near max [56, 4, 42] 4.73 | CS ([38, -22, 50], 3.02, 0) near(43,-13,38) [48, -10, 46] 3.39 | strip R ([56, 4, 42], 4.73, 128)
covert_rest dgamma R precentral z30-50 ([56, 6, 44], 4.73, 177) L ([-48, -8, 48], 5.23, 211) | within 10mm of (55,0,43) max 4.73 | near max [56, 6, 44] 4.73 | CS ([38, -24, 50], 3.5, 0) near(43,-13,38) [40, -24, 34] 2.81 | strip R ([56, 6, 44], 4.73, 177)
vowel_rest gamma R precentral z30-50 ([56, 6, 44], 4.18, 46) L ([-48, -10, 46], 3.8, 16) | within 10mm of (55,0,43) max 4.18 | near max [56, 2, 44] 4.16 | CS ([48, -8, 42], 3.59, 1) near(43,-13,38) [48, -8, 42] 3.59 | strip R ([56, 6, 44], 4.18, 47)
vowel_rest dgamma R precentral z30-50 ([56, 6, 44], 4.11, 39) L ([-46, -12, 44], 3.76, 12) | within 10mm of (55,0,43) max 4.11 | near max [56, 2, 44] 4.04 | CS ([48, -8, 42], 3.51, 1) near(43,-13,38) [48, -8, 42] 3.51 | strip R ([56, 6, 44], 4.11, 40)
vowel deposited R precentral z30-50 ([56, -2, 46], 4.6, 87) L ([-46, -10, 44], 4.28, 36) | within 10mm of (55,0,43) max 4.6 | near max [56, -2, 46] 4.6 | CS ([50, -6, 40], 4.43, 41) near(43,-13,38) [50, -6, 40] 4.43 | strip R ([56, -2, 46], 4.6, 128)
vowel gamma R precentral z30-50 ([50, -8, 40], 4.51, 97) L ([-48, -10, 44], 4.05, 22) | within 10mm of (55,0,43) max 4.51 | near max [58, -2, 44] 4.27 | CS ([50, -6, 40], 4.45, 50) near(43,-13,38) [50, -8, 40] 4.51 | strip R ([50, 
[... 29 more lines not kept]
```

```
lip L CS max 14 strip max (14, [-47.0, -16.0, 34.0], 'S-central', 2, 2) dorsal (14, [-47.0, -16.0, 34.0], 'S-central', 2, 2) ventral (11, [-46.0, -13.0, 30.0], 'S-central', 2, 2) comps {2: (315, np.float64(26.0), np.float64(48.0), 14)}
lip R CS max 15 strip max (15, [49.0, -11.0, 31.0], 'S-central', 6744, 6744) dorsal (15, [49.0, -11.0, 31.0], 'S-central', 6744, 6744) ventral (13, [48.0, -11.0, 29.0], 'S-central', 6744, 6744) comps {6744: (330, np.float64(25.0), np.float64(45.0), 15)}
tongue L CS max 20 strip max (20, [-51.0, -11.0, 28.0], 'S-central', 2, 2) dorsal (19, [-56.0, -9.0, 30.0], 'S-central', 2, 2) ventral (20, [-51.0, -11.0, 28.0], 'S-central', 2, 2) comps {2: (551, np.float64(16.0), np.float64(52.0), 20), 5278: (55, np.float64(54.0), np.float64(64.0), 9)}
tongue R CS max 20 strip max (20, [52.0, -5.0, 23.0], 'S-central', 16592, 16567) dorsal (17, [55.0, -3.0, 30.0], 'G-precentral', 16592, 16567) ventral (20, [52.0, -5.0, 23.0], 'S-central', 16592, 16567) comps {16592: (481, np.float64(13.0), np.float64(42.0), 20)}
vowel L CS max 9 strip max (9, [-41.0, -18.0, 34.0], 'S-central', 2, 2) dorsal (9, [-41.0, -18.0, 34.0], 'S-central', 2, 2) ventral (8, [-52.0, -7.0, 22.0], 'S-central', 16559, 16473) comps {2: (52, np.float64(32.0), np.float64(51.0), 9), 16559: (34, np.float64(20.0), np.float64(25.0), 8)}
vowel R CS max 9 strip max (10, [55.0, -4.0, 44.0], 'G-precentral', 6738, 6738) dorsal (10, [55.0, -4.0, 44.0], 'G-precentral', 6738, 6738) ventral (7, [59.0, -3.0, 18.0], 'G-and-S-subcentral', 16590, 16464) comps {6738: (87, np.float64(30.0), np.float64(48.0), 10), 16590: (17, np.float64(15.0), np.float64(21.0), 7)}
articulation L CS max 19 strip max (19, [-50.0, -12.0, 28.0], 'S-central', 6735, 6735) dorsal (17, [-53.0, -12.0, 32.0], 'S-central', 6735, 6735) ventral (19, [-50.0, -12.0, 28.0], 'S-central', 6735, 6735) comps {6735: (408, np.float64(15.0), np.float64(45.0), 19)}
articulation R CS max 16 strip max (16, [58.0, -1.0, 22.0], 'G-and-S-subcentral',
[... 3 more lines not kept]
```

**Agent**

Group-level claims are settled. Next: individual maxima from my z-maps, cross-task reliability, surface count maps for the condition-against-rest contrasts, and the surface-map claims.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat >> entries/eichert-2020/larynx.py <<'E'

# ---------- individual maxima and surface distances
import scipy.sparse as sp
from scipy.sparse.csgraph import dijkstra,connected_components
def edges(f): return np.unique(np.sort(np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1),axis=0)
def graph(v,f):
    """mesh graph for geodesic distances: edges plus the unfolded diagonal across each pair of triangles (the scheme of
    wb_command -surface-geodesic-distance)"""
    e=edges(f); d=np.linalg.norm(v[e[:,0]]-v[e[:,1]],axis=1); T=np.vstack([f[:,[0,1,2]],f[:,[1,2,0]],f[:,[2,0,1]]]); k=np.sort(T[:,:2],1); o=np.lexsort((k[:,1],k[:,0])); k=k[o]; T=T[o]
    s=np.flatnonzero((k[1:]==k[:-1]).all(1)); a,b=v[k[s,0]],v[k[s,1]]; p,q=T[s,2],T[s+1,2]; u=b-a; n=np.maximum(np.linalg.norm(u,axis=1),1e-9); u=u/n[:,None]
    def fl(w): x=((w-a)*u).sum(1); return x,np.linalg.norm(w-a-x[:,None]*u,axis=1)
    x1,y1=fl(v[p]); x2,y2=fl(v[q]); c=x1+(x2-x1)*y1/np.maximum(y1+y2,1e-9); ok=(c>=0)&(c<=n); i=np.r_[e[:,0],p[ok]]; j=np.r_[e[:,1],q[ok]]; w=np.r_[d,np.hypot(x2-x1,y1+y2)[ok]]
    return sp.csr_matrix((np.maximum(w,1e-6),(i,j)),(len(v),len(v)))
def geo(gr,src,limit=np.inf): return dijkstra(gr,directed=False,indices=src,limit=limit)
def comps(f,k):
    """connected component of each vertex of mask k (-1 outside); joined when they share an edge"""
    e=edges(f); e=e[k[e].all(1)]; return np.where(k,connected_components(sp.coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(len(k),)*2),directed=False)[1],-1)
def zvol(r,kind,con):
    o=r[kind]; V=np.full(r["mask"].shape,np.nan,np.float32); V[r["mask"]]=o["z"][o["cons"].index(con)]; return V
def zsurf(r,kind,con,h):
    """z map at the native midthickness vertices (trilinear)"""
    V=np.nan_to_num(zvol(r,kind,con)); return ni.map_coordinates(V,r["surf"][h].T,order=1)
def ribbon_vox(r,an,h,k):
    """voxels (z,y,x) of the run's grid that hold the cortical ribbon under vertices k: midthickness +- half the thickness"""
    v,f,n,th,_=an["surf"][h]; M=np.linalg.inv(r["A"])@r["B"]@an["M"]; q=[apply(M,v[k]+n[k]*(th[k]*x)[:,None]) for x in(-.5,-.25,0,.25,.5)]
    return np.unique(np.round(np.vstack(q)[:,::-1]).astype(int),axis=0)
def vox2surf(r,an,i):  # voxel centres in the surface (AC-PC) space
    return apply(np.linalg.inv(np.linalg.inv(r["A"])@r["B"]@an["M"]),np.asarray(i,float)[:,::-1])
def maxima(s,an,r1,r2,kind,dorsal,cs=None,sphere=8.4):
    """individual maxima as the Methods and func_ROIs.sh define them: highest voxel of the z image in each ROI.
    r1 = Factorial, r2 = ArtVoc. ROIs: central sulcus (the authors' own sulcal labels cs_1 to cs_5, or labels passed in cs);
    dorsal larynx = that sulcus inside the deposited dorsal mask (MNI z 30 to 50); ventral larynx = the deposited hand-drawn ROI"""
    S=f"sub-{s:02d}"; out={}
    for h in "LR":
        v,f,n,th,mn=an["surf"][h]; lab=gii(f"derivatives/{S}/anat/{S}_sulci_{h}.label.gii").darrays[0].data; c=(lab>=1)&(lab<=5) if cs is None else cs[h]
        dm=dorsal[h]; dor=c&(samp(np.asarray(dm.dataobj).astype(np.float32),dm.affine,mn,order=0)>0); ven=gii(f"derivatives/{S}/anat/{S}_ventral_ROI_{h}.func.gii").darrays[0].data>0; tree=cKDTree(v)
        def mx(r,con,roi,avoid=None):
            i=ribbon_vox(r,an,h,roi); i=i[((i>=0)&(i<np.array(r["mask"].shape))).all(1)]; p=vox2surf(r,an,i); z=zvol(r,kind,con)[tuple(i.T)]
            if avoid is not None: z=np.where(np.linalg.norm(p-avoid,axis=1)<=sphere,np.nan,z)
            j=np.nanargmax(z); return dict(z=float(z[j]),xyz=p[j],vert=int(tree.query(p[j])[1]),n=int(np.isfinite(z).sum()),thr=r[kind]["thr"])
        o={"tongue":mx(r2,"tongue",c),"lip":mx(r2,"lip",c)}; t=o["tongue"]["xyz"]
        o["dorsal_larynx"]=mx(r1,"vocalization",dor,t); o["ventral_larynx"]=mx(r1,"vocalization",ven,t)
        o["vowel_dorsal"]=mx(r2,"vowel",dor); o["vowel_ventral"]=mx(r2,"vowel",ven); o["articulation"]=mx(r1,"articulation",c)
        for k,q in o.items(): q["mni"]=mn[q["vert"]]; out[h,k]=q
    return out
def to_native(An,mn,h,what="lab"):
    """atlas labels on a native surface: label of the nearest vertex of the average midthickness surface in MNI space"""
    return An[h][what][cKDTree(An[h]["v"]).query(mn)[1]]
E
cat > ind.py <<'E'
from g import *
import pandas as pd
from concurrent.futures import ProcessPoolExecutor
A=pickle.load(open(W+"A.pkl","rb"))
def one(s):
    an=pickle.load(open(W+f"c/a{s}.pkl","rb")); r1=pickle.load(open(W+f"c/r{s}Factorial.pkl","rb")); r2=pickle.load(open(W+f"c/r{s}ArtVoc.pkl","rb")); dm={h:L.nii(f"derivatives/group/anat/dorsal_mask_{h}.nii.gz") for h in "LR"}; S=f"sub-{s:02d}"; rows=[]; rel=[]; ar=[]
    GR={h:L.graph(*an["surf"][h][:2]) for h in "LR"}; pk={h:{a.meta["Name"]:a.data>0 for a in L.gii(f"derivatives/{S}/func/{S}_peaks_{h}.func.gii").darrays} for h in "LR"}
    des={h:L.to_native(A,an["surf"][h][4],h) for h in "LR"}
    for kind in("gamma","dgamma"):
        for nm,kw in(("main",{}),("destrieux",dict(cs={h:des[h]=="S-central" for h in "LR"})),("r7",dict(sphere=7.))):
            mx=L.maxima(s,an,r1,r2,kind,dm,**kw)
            for (h,k),q in mx.items():
                d=dict(s=s,kind=kind,v=nm,h=h,roi=k,z=q["z"],thr=q["thr"],x=q["mni"][0],y=q["mni"][1],zz=q["mni"][2])
                if k in pk[h] and nm=="main":
                    p=pk[h][k]; c=an["surf"][h][0][p].mean(0); d["dist"]=np.linalg.norm(q["xyz"]-c); con={"tongue":"tongue","lip":"lip"}.get(k,"vocalization"); d["z_dep"]=float(L.zsurf(r1 if con=="vocalization" else r2,kind,con,h)[p].max())
                rows.append(d)
            for h in "LR":
                for a,b_,n in(("dorsal_larynx","vowel_dorsal","dorsal"),("ventral_larynx","vowel_ventral","ventral"),("articulation","tongue","tongue")):
                    g=L.geo(GR[h],mx[h,a]["vert"]); p2=L.geo(GR[h],mx[h,b_]["vert"],limit=3.)<3.; rel.append(dict(s=s,kind=kind,v=nm,h=h,roi=n,d=float(g[p2].mean())))
        for h in "LR":
            v,f=an["surf"][h][:2]; a=np.linalg.norm(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),axis=1)/6; va=np.bincount(f.ravel(),np.repeat(a,3),len(v)); st=np.isin(des[h],L.STRIP)
            for c in("vocalization","articulation"): z=L.zsurf(r1,kind,c,h); ar.append(dict(s=s,kind=kind,h=h,c=c,area=float(va[st&(z>r1[kind]["thr"])].sum())))
    # counts on fs_LR through the nearest native vertex in MNI space
    cnt={}
    for h in "LR":
        i=L.cKDTree(an["surf"][h][4]).query(A[h]["v"])[1]
        for kind in("gamma","dgamma"):
            for r in(r1,r2):
                for c in r[kind]["cons"]: cnt[h,kind,c]=(L.zsurf(r,kind,c,h)[i]>(1.96 if c=="breathe_rest" else r[kind]["thr"]))
    return rows,rel,ar,cnt
if __name__=="__main__":
    import time; t0=time.time()
    with ProcessPoolExecutor(4) as ex: O=list(ex.map(one,range(1,21)))
    print(time.time()-t0); C={k:sum(o[3][k].astype(int) for o in O) for k in O[0][3]}
    pickle.dump(([r for o in O for r in o[0]],[r for o in O for r in o[1]],[r for o in O for r in o[2]],C),open("ind.pkl","wb"))
E
python ind.py
```

```
72.97897386550903
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; date -u; cat > ind2.py <<'E'
from g import *; import pandas as pd
A=pickle.load(open(W+"A.pkl","rb")); rows,rel,ar,C=pickle.load(open("ind.pkl","rb")); d=pd.DataFrame(rows); rel=pd.DataFrame(rel); ar=pd.DataFrame(ar); pd.set_option("display.width",220)
x=d[(d.v=="main")]; print(x.groupby(["kind","roi","h"]).dist.agg(["median","max",lambda q:(q<6).sum()]).dropna().round(1).unstack().to_string())
d["below"]=d.z<=d.thr; print(d.groupby(["v","kind","h","roi"]).below.sum().unstack().to_string())
q=x.dropna(subset=["z_dep"]).assign(b=lambda t:t.z_dep<=t.thr); print("at deposited peaks"); print(q.groupby(["kind","h","roi"]).b.sum().unstack().to_string())
print(rel.groupby(["v","kind","h","roi"]).d.median().unstack().round(1).to_string())
print(ar.groupby(["kind","h","c"]).area.median().unstack().round(0).to_string())
for t,c in(("ArtVoc","lip"),("ArtVoc","tongue"),("ArtVoc","vowel"),("Factorial","articulation"),("Factorial","vocalization")):
    for h in "LR":
        y=L.gii(f"derivatives/group/func/task/group_task-{t}_{c}_count_{h}.32k_fs_LR.func.gii").darrays[0].data; st=np.isin(A[h]["lab"],L.STRIP); print(c,h,"dep strip max",int(y[st].max()),{k:(int(C[h,k,c][st].max()),round(np.corrcoef(y,C[h,k,c])[0,1],2)) for k in("gamma","dgamma")},end=" | ")
    print()
for c in("breathe_rest","covert_rest","vowel_rest","vowel"):
    for k in("gamma","dgamma"):
        a=A["R"]; v=a["v"]; y=C["R",k,c]; g=(a["lab"]=="G-precentral")&(v[:,2]>=30)&(v[:,2]<=50); cs=(a["lab"]=="S-central")&(v[:,2]>=30)&(v[:,2]<=50); m=y[g].max(); t=np.flatnonzero(g&(y==m)); nr=g&(np.linalg.norm(v-[55,0,43],axis=1)<10)
        print(c,k,"preC max",m,"at",v[t].round(0).tolist()[:6],len(t),"| near55",y[nr].max(),int((y[nr]>4).sum()),"/",nr.sum(),"| CS max",y[cs].max(),v[np.flatnonzero(cs)[np.argmax(y[cs])]].round(0))
E
python ind2.py
```

```
Thu Dec 31 07:15:46 UTC 2026
                      median        max       <lambda_0>    
h                          L    R     L     R          L   R
kind   roi                                                  
dgamma dorsal_larynx     2.6  3.3  17.3  18.3         15  14
       lip               3.2  4.7  10.9  18.5         15  12
       tongue            3.2  4.8  33.5  12.9         14  15
       ventral_larynx    3.3  3.3  18.2  18.4         13  14
gamma  dorsal_larynx     3.6  3.3  19.8  18.3         12  14
       lip               3.3  7.8  10.9  18.5         15   9
       tongue            2.6  4.0  17.1  13.7         17  15
       ventral_larynx    3.9  3.3  18.2  18.4         14  14
roi                 articulation  dorsal_larynx  lip  tongue  ventral_larynx  vowel_dorsal  vowel_ventral
v         kind   h                                                                                       
destrieux dgamma L             1              8    1       1               6            10              6
                 R             2              5    2       1               3            11              9
          gamma  L             1              8    1       0               4             9              3
                 R             1              4    1       1               3             7              6
main      dgamma L             1              8    0       0               6             6              6
                 R             1              5    2       1               4             6              9
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > ba.py <<'E'
from g import *
import fsspec,zipfile,time
t0=time.time()
u="https://osf.io/3bxqt/download?version=2"
r=L.requests.head(u,allow_redirects=True); print(r.status_code,r.headers.get("Content-Length"),r.headers.get("ETag"),r.headers.get("Content-Disposition"))
f=fsspec.open(u,block_size=2**20).open(); z=zipfile.ZipFile(f); out={}
for h in("lh","rh"):
    for a in("3a","3b","4a","4p"):
        x=z.read(f"fsaverage/label/{h}.BA{a}.label").decode().split("\n"); q=np.array([[float(k) for k in l.split()] for l in x[2:] if l.strip()]); out[h[0].upper(),a]=(q[:,0].astype(int),q[:,4]); print(h,a,len(q),q[:,4].min(),q[:,4].max(),x[0][:80])
print([n for n in z.namelist() if "BA" in n and "thresh" in n][:5]); pickle.dump(out,open("ba.pkl","wb")); print(time.time()-t0)
E
python ba.py
cat > sf.py <<'E'
from g import *; import pandas as pd
A=pickle.load(open(W+"A.pkl","rb")); BA=pickle.load(open("ba.pkl","rb"))
P={m:{h:L.gii(p.format(h)).darrays[0].data for h in "LR"} for m,p in dict(T1T2="derivatives/group/anat/group_T1vsT2_avg_{}.164k_fs_LR.func.gii",MT="derivatives/group/mpm/group_MT_avg_{}.164k_fs_LR.func.gii",R1="derivatives/group/mpm/group_R1_avg_{}.164k_fs_LR.func.gii",R2="derivatives/group/mpm/group_R2_avg_{}.164k_fs_LR.func.gii",thickness="derivatives/group/anat/group_thickness_avg_{}.164k_fs_LR.func.gii").items()}
pickle.dump(P,open("P.pkl","wb"))
for h in "LR":
    lab=A[h]["lab164"]; ctx=~np.isin(lab,["Unknown",""]); 
    for m in P:
        x=P[m][h]; reg={r:x[(lab==r)&(x>0)].mean() for r in("S-central","G-precentral","G-postcentral")}; al=np.isin(lab,list(reg)); rest=x[ctx&~al&(x>0)].mean(); print(h,m,"three",round(x[al&(x>0)].mean(),4),"rest",round(rest,4),{k:round(v,4) for k,v in reg.items()},"zeros in ctx",int((ctx&(x==0)).sum()))
    print("corr",pd.DataFrame({m:P[m][h][ctx] for m in P}).corr().round(2).to_string())
    fs=L.cKDTree(L.tfg("S_"+h).darrays[0].data).query(L.tfg("A164_"+h).darrays[0].data)[1]
    pr={}
    for a in("3a","3b","4a","4p"):
        p=np.zeros(163842); i,v=BA[h,a]; p[i]=np.maximum(v,1e-3) ; pr[a]=p[fs]
    Q=np.array([pr[a] for a in("3a","3b","4a","4p")]); w=np.where(Q.max(0)>0,Q.argmax(0),-1); t=P["thickness"][h]
    post,ant,pc=np.isin(w,[0,1]),np.isin(w,[2,3]),lab=="G-precentral"; print("thickness",h,"3a3b",t[post].mean().round(3),"4a4p",t[ant].mean().round(3),"preC",t[pc].mean().round(3),"by area",[t[w==i].mean().round(3) for i in range(4)],"max-prob>0.5",[t[(w==i)&(Q[i]>.5)].mean().round(3) if ((w==i)&(Q[i]>.5)).any() else None for i in range(4)], (post&pc).sum())
E
python sf.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > brs.py <<'E'
import pickle,numpy as np,pandas as pd
from scipy import signal as sg
R=pickle.load(open("br.pkl","rb")); fs=50.; O={"ArtVoc":["tongue","lip","vowel","breathe"],"Factorial":["overt speech","mouthing","vowel","covert speech"]}
def means(fixed=False):
    T={}
    for t in O:
        for c in O[t]:
            S=[]
            for r in R:
                con=(R[0][t][0] if fixed else r[t][0]); k=[i for i,x in enumerate(con) if x==c]
                if r["s"]==15 and t=="Factorial" and c=="vowel": k=k[1:]
                q=r[t][1][k]; q=q/np.nanmax(q,1)[:,None]; S.append(np.nanmean(q,0))
            T[t,c]=np.array(S)
    return T
T=means(); B=[0,5.5,11,16.5]
for k,S in T.items():
    g=np.nanmean(S,0); n=int(22*fs); y=g[:n+25]; pk,pr=sg.find_peaks(y[:n],prominence=.1*np.ptp(y[:n]))
    sl=np.gradient(g)*fs; steep=[];ft=[]
    for b in B:
        a=int(b*fs); w=g[a:a+int(5.5*fs)+15]; p=np.argmax(w[:int(3.5*fs)]); tr=p+np.argmin(w[p:]); steep.append(sl[a+p:a+tr+1].min()); ft.append((tr-p)/fs)
    ind=[len(sg.find_peaks(s[:n],prominence=.1*np.ptp(s[:n]))[0]) for s in S]
    print(k,"peaks",len(pk),(pk/fs).round(1),"steepest",round(min(steep),3),"mean",round(np.mean(steep),3),"fall time",round(np.mean(ft),2),np.round(ft,1),"subj with 4 peaks",ind.count(4))
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
f,a=plt.subplots(2,4,figsize=(16,6))
for x,(k,S) in zip(a.ravel(),T.items()): x.plot(np.arange(S.shape[1])/fs,S.T,c=".8",lw=.6); x.plot(np.arange(S.shape[1])/fs,np.nanmean(S,0),"k"); x.set_title(k[0]+" "+k[1]); x.axvline(22)
plt.savefig("br.png",dpi=50)
E
python brs.py
```

```
Exit code 1
200 195858394 "da39a3ee5e6b4b0d3255bfef95601890afd80709" None
Traceback (most recent call last):
  File "/tmp/claude-1001/w/ba.py", line 6, in <module>
    f=fsspec.open(u,block_size=2**20).open(); z=zipfile.ZipFile(f); out={}
                                                ^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/zipfile/__init__.py", line 1396, in __init__
    self._RealGetContents()
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/zipfile/__init__.py", line 1463, in _RealGetContents
    raise BadZipFile("File is not a zip file")
zipfile.BadZipFile: File is not a zip file
Traceback (most recent call last):
  File "/tmp/claude-1001/w/sf.py", line 2, in <module>
    A=pickle.load(open(W+"A.pkl","rb")); BA=pickle.load(open("ba.pkl","rb"))
                                                        ^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'ba.pkl'
```

```
('ArtVoc', 'tongue') peaks 4 [ 2.2  7.5 13.  18.4] steepest -0.502 mean -0.452 fall time 3.72 [3.6 3.8 3.7 3.8] subj with 4 peaks 15
('ArtVoc', 'lip') peaks 4 [ 2.1  7.5 13.  18.4] steepest -0.549 mean -0.504 fall time 3.55 [3.5 3.7 3.4 3.5] subj with 4 peaks 18
('ArtVoc', 'vowel') peaks 4 [ 2.2  7.6 13.1 18.6] steepest -0.567 mean -0.504 fall time 3.66 [3.6 3.7 3.7 3.7] subj with 4 peaks 19
('ArtVoc', 'breathe') peaks 4 [ 2.1  7.5 13.  18.4] steepest -0.665 mean -0.586 fall time 3.12 [3.2 3.1 3.  3.1] subj with 4 peaks 18
('Factorial', 'overt speech') peaks 4 [ 2.3  7.7 13.  18.5] steepest -0.487 mean -0.46 fall time 3.58 [3.3 3.6 3.6 3.7] subj with 4 peaks 20
('Factorial', 'mouthing') peaks 4 [ 2.1  7.5 12.9 18.2] steepest -0.474 mean -0.392 fall time 3.64 [3.7 3.6 3.5 3.8] subj with 4 peaks 19
('Factorial', 'vowel') peaks 4 [ 2.2  7.6 13.1 18.6] steepest -0.536 mean -0.461 fall time 3.66 [3.6 3.7 3.6 3.7] subj with 4 peaks 18
('Factorial', 'covert speech') peaks 4 [ 2.2  7.6 13.1 18.4] steepest -0.489 mean -0.466 fall time 3.42 [3.3 3.7 3.2 3.4] subj with 4 peaks 17
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/br.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import requests,io,zipfile,time
t=time.time(); r=requests.get("https://osf.io/3bxqt/download?version=2"); print(r.status_code,len(r.content),r.content[:8],time.time()-t)
import hashlib; print(hashlib.md5(r.content).hexdigest())
try:
    z=zipfile.ZipFile(io.BytesIO(r.content)); print([n for n in z.namelist() if "BA" in n][:20])
except Exception as e: print(e)
E
curl -s "https://raw.githubusercontent.com/mne-tools/mne-python/main/mne/datasets/_fsaverage/base.py" | grep -n "osf\|hash\|url" | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i 's#https://osf.io/3bxqt/download?version=2#https://github.com/mne-tools/mne-data/releases/download/fsaverage-1.1/fsaverage-root.zip#' ba.py; python ba.py && python sf.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > f4.py <<'E'
from g import *; import pandas as pd
A=pickle.load(open(W+"A.pkl","rb")); GR={h:L.graph(A[h]["v"],A[h]["f"]) for h in "LR"}; rows=[]
for s in range(1,21):
    an=pickle.load(open(W+f"c/a{s}.pkl","rb")); S=f"sub-{s:02d}"
    for h in "LR":
        mn=an["surf"][h][4]
        for a in L.gii(f"derivatives/{S}/func/{S}_peaks_{h}.func.gii").darrays: c=mn[a.data>0].mean(0); rows.append(dict(s=s,h=h,roi=a.meta["Name"],x=c[0],y=c[1],z=c[2],vert=int(L.cKDTree(A[h]["v"]).query(c)[1])))
d=pd.DataFrame(rows); d.to_pickle("pk.pkl"); pdn=L.csv("derivatives/group/anat/sulci/peak_distances.csv"); print(pdn.groupby(["registration_type","ROI","hemi"]).distance.agg(["mean","median","count"]).unstack().round(1).to_string())
out=[]
for (h,r),q in d.groupby(["h","roi"]):
    P=q[["x","y","z"]].values; G=L.geo(GR[h],q.vert.values); c=G.sum(0).argmin(); m=G[:,q.vert.values].sum(0).argmin(); out.append(dict(h=h,roi=r,geo=G[:,c].mean(),medoid=G[:,q.vert.values[m]].mean(),cen=np.linalg.norm(P-P.mean(0),axis=1).mean(),MNI=P.mean(0).round(0)))
print(pd.DataFrame(out).round(2).to_string())
E
python f4.py
```

```
200 195649271 "0x8DF351FD5341DA1" attachment; filename=fsaverage-root.zip
lh 3a 4077 0.111111 1.0 #!ascii label  , from subject  vox2ras=TkReg 
lh 3b 5983 0.111111 1.0 #!ascii label  , from subject  vox2ras=TkReg 
lh 4a 5784 0.125 1.0 #!ascii label  , from subject  vox2ras=TkReg 
lh 4p 4070 0.125 1.0 #!ascii label  , from subject  vox2ras=TkReg 
rh 3a 3980 0.111111 1.0 #!ascii label  , from subject  vox2ras=TkReg 
rh 3b 4522 0.111111 1.0 #!ascii label  , from subject  vox2ras=TkReg 
rh 4a 5747 0.125 1.0 #!ascii label  , from subject  vox2ras=TkReg 
rh 4p 4473 0.125 1.0 #!ascii label  , from subject  vox2ras=TkReg 
[]
0.5633621215820312
L T1T2 three 0.3042 rest 0.2756 {'S-central': np.float32(0.3173), 'G-precentral': np.float32(0.2952), 'G-postcentral': np.float32(0.2943)} zeros in ctx 0
L MT three 0.9206 rest 0.8454 {'S-central': np.float32(0.9271), 'G-precentral': np.float32(0.9272), 'G-postcentral': np.float32(0.9064)} zeros in ctx 0
L R1 three 0.6363 rest 0.6149 {'S-central': np.float32(0.6501), 'G-precentral': np.float32(0.6277), 'G-postcentral': np.float32(0.6252)} zeros in ctx 0
L R2 three 17.9636 rest 16.8407 {'S-central': np.float32(18.2956), 'G-precentral': np.float32(17.643), 'G-postcentral': np.float32(17.7969)} zeros in ctx 0
L thickness three 2.3426 rest 2.488 {'S-central': np.float32(2.1831), 'G-precentral': np.float32(2.7787), 'G-postcentral': np.float32(2.1801)} zeros in ctx 0
corr            T1T2    MT    R1    R2  thickness
T1T2       1.00  0.45  0.42  0.34      -0.22
MT         0.45  1.00  0.69  0.29      -0.09
R1         0.42  0.69  1.00  0.36      -0.32
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > bd.py <<'E'
from g import *
A=pickle.load(open(W+"A.pkl","rb")); 
P={m:{h:L.gii(p.format(h)).darrays[0].data for h in "LR"} for m,p in dict(T1T2="derivatives/group/anat/group_T1vsT2_avg_{}.164k_fs_LR.func.gii",MT="derivatives/group/mpm/group_MT_avg_{}.164k_fs_LR.func.gii",R1="derivatives/group/mpm/group_R1_avg_{}.164k_fs_LR.func.gii",R2="derivatives/group/mpm/group_R2_avg_{}.164k_fs_LR.func.gii",thickness="derivatives/group/anat/group_thickness_avg_{}.164k_fs_LR.func.gii").items()}
from scipy.ndimage import gaussian_filter1d as gf
for sl in (("G-and-S-subcentral","S-central","G-postcentral","G-precentral"),("S-central","G-and-S-subcentral")):
  for m in P:
    r={}
    for h in "LR":
        a=A[h]; x=P[m][h][a["to32"]]; v=a["v"]; sub=a["lab"]=="G-and-S-subcentral"; y0,y1=np.percentile(v[sub][:,1],[2.5,97.5]); 
        k=(np.isin(a["lab"],sl)|np.isin(a["lab"],["Lat-Fis-post","S-circular-insula-sup"]))&(v[:,1]>=y0)&(v[:,1]<=y1)&(np.abs(v[:,0])>35)&(x>0)
        if m=="thickness": k&=(np.isin(a["lab"],["S-central","G-postcentral","G-and-S-subcentral","Lat-Fis-post","S-circular-insula-sup"]))
        bi=np.arange(0,51,2.); c=(bi[:-1]+bi[1:])/2; pr=np.array([x[k&(v[:,2]>=lo)&(v[:,2]<lo+2)].mean() if (k&(v[:,2]>=lo)&(v[:,2]<lo+2)).sum()>2 else np.nan for lo in bi[:-1]]); pr=np.interp(c,c[~np.isnan(pr)],pr[~np.isnan(pr)]); s=gf(pr,1); g=np.gradient(s,2.); sg=-1 if m=="thickness" else 1
        j=np.argmax((sg*g)[:16]); hi=s[(c>30)].mean(); lo=s[:3].mean(); half=(hi+lo)/2; ab=sg*(s-half)>0; q=len(c)-1
        while q>0 and ab[q-1]: q-=1
        r[h]=(c[j],round(float(c[q]),1),round(hi,3),round(lo,3))
    print(sl[0][:6],m,r,"R lower (a)",r["R"][0]<r["L"][0],"(b)",r["R"][1]<r["L"][1])
E
python bd.py
```

```
mean       median        count       
hemi                                 L     R      L     R      L      R
registration_type ROI                                                  
FS                dorsal_larynx   13.7  13.0   12.8  11.6  190.0  190.0
                  hand            18.3   NaN   17.7   NaN  190.0    NaN
                  lip             19.1  16.2   17.6  15.7  190.0  190.0
                  tongue          14.5  11.3   14.5  10.5  190.0  190.0
                  ventral_larynx  20.0  14.9   20.0  12.7  190.0  190.0
sulcal_depth      dorsal_larynx   13.4  12.1   12.2  10.9  190.0  190.0
                  hand            18.9   NaN   19.2   NaN  190.0    NaN
                  lip             19.4  14.8   17.9  13.6  190.0  190.0
                  tongue          13.5  11.5   13.9  10.5  190.0  190.0
                  ventral_larynx  19.3  14.9   18.7  12.8  190.0  190.0
sulcal_labels     dorsal_larynx   14.5  15.0   12.4  13.6  190.0  190.0
                  hand            19.9   NaN   17.8   NaN  190.0    NaN
                  lip             21.8  15.7   21.8  13.9  190.0  190.0
                  tongue          13.7  13.8   13.2  13.2  190.0  190.0
                  ventral_larynx  17.9  17.0   16.5  14.6  190.0  190.0
   h             roi    geo  medoid   cen                   MNI
0  L   dorsal_larynx   7.93    7.99  6.06  [-43.0, -16.0, 38.0]
[... 9 more lines not kept]
```

```
G-and- T1T2 {'L': (np.float64(7.0), 13.0, np.float64(0.302), np.float64(0.268)), 'R': (np.float64(17.0), 17.0, np.float64(0.301), np.float64(0.264))} R lower (a) False (b) False
G-and- MT {'L': (np.float64(25.0), 19.0, np.float64(0.894), np.float64(0.805)), 'R': (np.float64(23.0), 21.0, np.float64(0.917), np.float64(0.817))} R lower (a) True (b) False
G-and- R1 {'L': (np.float64(27.0), 25.0, np.float64(0.632), np.float64(0.586)), 'R': (np.float64(21.0), 21.0, np.float64(0.667), np.float64(0.614))} R lower (a) True (b) True
G-and- R2 {'L': (np.float64(17.0), 17.0, np.float64(17.453), np.float64(14.669)), 'R': (np.float64(9.0), 15.0, np.float64(18.064), np.float64(15.213))} R lower (a) True (b) True
G-and- thickness {'L': (np.float64(29.0), 23.0, np.float64(2.189), np.float64(2.869)), 'R': (np.float64(21.0), 23.0, np.float64(2.2), np.float64(2.781))} R lower (a) True (b) False
S-cent T1T2 {'L': (np.float64(7.0), 19.0, np.float64(0.318), np.float64(0.268)), 'R': (np.float64(27.0), 21.0, np.float64(0.319), np.float64(0.264))} R lower (a) False (b) False
S-cent MT {'L': (np.float64(25.0), 23.0, np.float64(0.916), np.float64(0.805)), 'R': (np.float64(23.0), 23.0, np.float64(0.943), np.float64(0.817))} R lower (a) True (b) False
S-cent R1 {'L': (np.float64(27.0), 27.0, np.float64(0.645), np.float64(0.586)), 'R': (np.float64(21.0), 21.0, np.float64(0.676), np.float64(0.614))} R lower (a) True (b) True
S-cent R2 {'L': (np.float64(19.0), 19.0, np.float64(18.028), np.float64(14.669)), 'R': (np.float64(9.0), 17.0, np.float64(18.584), np.float64(15.213))} R lower (a) True (b) True
S-cent thickness {'L': (np.float64(29.0), 25.0, np.float64(2.197), np.float64(2.869)), 'R': (np.float64(21.0), 23.0, np.float64(2.222), np.float64(2.781))} R lower (a) True (b) True
Shell cwd was reset to
```

**Agent**

All claims are prototyped. Before writing the entry I'm checking the notebook conventions (install cell, tags, metadata) and the entry tool.

**Agent calls Bash**

```bash
cd  date -u; python3 - <<'E'
import json
n=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb")); print(n["metadata"],n["nbformat"],n["nbformat_minor"])
for c in n["cells"][:7]+n["cells"][-3:]: print("-----",c["cell_type"],c.get("metadata"),c.get("id")); print("".join(c["source"])[:1500])
E
cat entries/fouke-2025/README.md; sed -n 1,60p tools/entry.py; grep -n "def \|timeout\|embedded\|literal\|local path\|/tmp\|open(" tools/entry.py | head -120
```

```
Thu Dec 31 07:17:40 UTC 2026
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
----- markdown {} 55a2264c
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
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -45 attempts/fouke-2025-01.yaml; ls schemas; python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d)[:9000])"; head -40 questions/README.md; grep -l "openneuro:" entries/*/entry.yaml | wc -l
```

```
response: No change needed.
  - claim: fig3e-longer-swims
    agrees: true
    outcome: blocked
    reason: Agree (data_missing).
    response: No change needed.
  - claim: fig3cd-zf-turn-more
    agrees: true
    outcome: blocked
    reason: Agree (data_missing).
    response: No change needed.
  - claim: fig4f-longer-on-duration
    agrees: true
    outcome: blocked
    reason: Agree (data_missing).
    response: No change needed.
  - claim: fig4hi-vspn-lateralized
    agrees: true
    outcome: blocked
    reason: Agree (data_missing).
[... 43 more lines not kept]
```

**Agent**

I have what I need. Now finalising the helper module (clock check, unwarping-sign check, individual analysis, breathing, patch values) before writing the notebook.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
H="entries/eichert-2020/larynx.py"; t=open(H).read()
def rep(a,b,n=1):
    global t
    assert t.count(a)>=1,a[:80]; t=t.replace(a,b)
# float32 surfaces, clock check, sign check
rep('an["surf"][h][:4]','an["surf"][h][:4]')
rep('''    for h in "LR": o["surf"][h]=o["surf"][h]+(pts(apply(o["M"],o["surf"][h][0]),o["inv"],[True,False]),)   # + MNI coordinates''','''    for h in "LR": o["surf"][h]=tuple(np.asarray(x,np.int32 if i==1 else np.float32) for i,x in enumerate(o["surf"][h]+(pts(apply(o["M"],o["surf"][h][0]),o["inv"],[True,False]),)))   # + MNI coordinates''')
rep('''    q1,q3=np.percentile(rr,[25,75])''','''    res0={"shift":{x:fit_r2(Y,ev,CON[task][0],H,x) for x in (-20,-10,-5,0,5,10)},"order":None,"sign":None}
    common=tsv(f"sub-01/func/sub-01_task-{task}_events.tsv")
    if not common.equals(ev): res0["order"]=(fit_r2(Y,ev,CON[task][0],H,0),fit_r2(Y,common,CON[task][0],H,0))
    if fm and task=="ArtVoc": res0["sign"]=(float(q[1]),float(epi_reg(ref,A,hz,+1,an)[2][1]))
    q1,q3=np.percentile(rr,[25,75])''')
rep('''res={"P":P,''','''res={**res0,"P":P,''')
rep('''def process_run(''','''def fit_r2(Y,ev,conds,H,shift):
    """99th percentile over voxels of the variance explained by the four conditions with the onsets moved by shift seconds:
    the check that the event times and the volumes share a clock (time 0 = the 26th volume of the file)"""
    e=ev.copy(); e["onset"]=e.onset+shift; T=len(Y); n=int(round(T*TR)); e=e[(e.onset>=0)&(e.onset+e.duration<=n)]; X,_=design(e,conds,T,"gamma",False); X=H@(X-X.mean(0)); X=X-X.mean(0); y=Y[:,::7]; Q,_=np.linalg.qr(X); return float(np.percentile(((Q.T@y)**2).sum(0)/np.maximum((y**2).sum(0),1e-9),99))
def process_run(''')
rep('''def pool_all(subs,m,b,anatomy=None,workers=4,log=print):
    """anatomy of every subject, then every run; four processes of about 2.2 GB each"""''','''def pool_all(subs,m,b,anatomy=None,workers=4,log=print):
    """anatomy of every subject, then every run; four processes of about 2.2 GB each. Volumes are dropped once used."""''')
rep('''    log(f"{len(R)} runs: {time.time()-t0:.0f} s"); return AN,R''','''    log(f"{len(R)} runs: {time.time()-t0:.0f} s")
    for o in AN.values(): o.pop("T",None)
    return AN,R''')
t+='''
def individual(s,an,r1,r2,At,dorsal):
    """everything taken from one subject's own maps: maxima, distances between tasks, suprathreshold area, surface counts"""
    S=f"sub-{s:02d}"; rows=[]; rel=[]; ar=[]; cnt={}; GR={h:graph(np.asarray(an["surf"][h][0],float),an["surf"][h][1]) for h in "LR"}
    pk={h:{a.meta["Name"]:a.data>0 for a in gii(f"derivatives/{S}/func/{S}_peaks_{h}.func.gii").darrays} for h in "LR"}; des={h:to_native(At,an["surf"][h][4],h) for h in "LR"}
    for kind in ("gamma","dgamma"):
        for roi,kw in (("authors' sulcal labels",{}),("Destrieux",dict(cs={h:des[h]=="S-central" for h in "LR"})),("sphere 7 mm radius",dict(sphere=7.))):
            mx=maxima(s,an,r1,r2,kind,dorsal,**kw)
            for (h,k),q in mx.items():
                d=dict(s=s,hrf=kind,sulcus=roi,h=h,roi=k,z=q["z"],thr=q["thr"],dist=np.nan,z_dep=np.nan)
                if k in pk[h] and not kw:
                    p=pk[h][k]; d["dist"]=np.linalg.norm(q["xyz"]-an["surf"][h][0][p].mean(0)); c=k if k in("tongue","lip") else "vocalization"; d["z_dep"]=float(zsurf(r1 if c=="vocalization" else r2,kind,c,h)[p].max())
                rows.append(d)
            for h in "LR":
                for a,b_,n in (("dorsal_larynx","vowel_dorsal","dorsal larynx"),("ventral_larynx","vowel_ventral","ventral larynx"),("articulation","tongue","tongue")):
                    g=geo(GR[h],mx[h,a]["vert"]); p2=geo(GR[h],mx[h,b_]["vert"],limit=3.)<3.; rel.append(dict(s=s,hrf=kind,sulcus=roi,h=h,roi=n,d=float(g[p2].mean())))
                    if not kw and n!="tongue": rel.append(dict(s=s,hrf=kind,sulcus="deposited task 1 maximum",h=h,roi=n,d=float(geo(GR[h],int(np.flatnonzero(pk[h][a])[0]))[p2].mean())))
        for h in "LR":
            v,f=np.asarray(an["surf"][h][0],float),an["surf"][h][1]; a=np.linalg.norm(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),axis=1)/6; va=np.bincount(f.ravel(),np.repeat(a,3),len(v)); st=np.isin(des[h],STRIP)
            for c in ("vocalization","articulation"): ar.append(dict(s=s,hrf=kind,h=h,contrast=c,mm2=float(va[st&(zsurf(r1,kind,c,h)>r1[kind]["thr"])].sum())))
            i=cKDTree(an["surf"][h][4]).query(At[h]["v"])[1]
            for r in (r1,r2):
                for c in r[kind]["cons"]: cnt[h,kind,c]=zsurf(r,kind,c,h)[i]>(1.96 if c=="breathe_rest" else r[kind]["thr"])
    return rows,rel,ar,cnt
def _ind(a): return individual(*a)
def pool_individual(AN,R,At,workers=4):
    """returns three tables and the count maps on the 32k fs_LR mesh (native vertex nearest in MNI space; the registration
    spheres are not in the dataset)"""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    dm={h:nii(f"derivatives/group/anat/dorsal_mask_{h}.nii.gz") for h in "LR"}; b=nib.Nifti1Image(np.zeros((2,2,2),np.uint8),np.eye(4))
    with ProcessPoolExecutor(workers,mp_context=mp.get_context("spawn"),initializer=_init,initargs=(b,b,dict(_F))) as ex: O=list(ex.map(_ind,[(s,AN[s],R[s,"Factorial"],R[s,"ArtVoc"],At,dm) for s in sorted(AN)]))
    return [pd.DataFrame([r for o in O for r in o[i]]) for i in range(3)]+[{k:sum(o[3][k].astype(int) for o in O) for k in O[0][3]}]

# ---------- breathing, microstructure, area labels
import pickle
import pandas.compat.pickle_compat as _pc
class _Safe(_pc.Unpickler):
    """a pickle can run code: only pandas and numpy classes are allowed"""
    def find_class(self,m,n):
        if not (m.startswith("pandas.") or m.startswith("numpy") or (m=="builtins" and n=="slice")): raise ValueError(f"{m}.{n}")
        return super().find_class(m,n)
def breathing_pickle(s): return _Safe(io.BytesIO(get(f"derivatives/sub-{s:02d}/beh/sub-{s:02d}_breathing-traces.pkl"))).load()
def biopac(s):
    """belt trace of both tasks cut in 30 s segments from block onset and demeaned, as beh_breathing.py: 50 Hz low-pass (order
    6), first 25 volumes dropped. The task is the last train of 625 (ArtVoc) or 775 (Factorial) scanner pulses. 500 Hz to 50 Hz."""
    from scipy.io import loadmat
    from scipy import signal
    S=f"sub-{s:02d}"; m=loadmat(io.BytesIO(get(f"{S}/beh/{S}_biopac.mat"))); d=m["data"]; b,a=signal.butter(6,50/250); y=signal.lfilter(b,a,d[:,1]); on=np.flatnonzero(np.diff((d[:,2]>2.5).astype(int))==1)+1; tr=np.split(on,np.flatnonzero(np.diff(on)>1000)+1); out=dict(s=s,trains=[len(x) for x in tr],tr=float(np.median(np.diff(on))/500))
    for t,n in (("ArtVoc",625),("Factorial",775)):
        ev=tsv(f"{S}/func/{S}_task-{t}_events.tsv"); ev=ev[ev.condition!="rest"]; st=[x for x in tr if len(x)==n][-1][0]+int(NDISC*TR*500); G=[]
        for o in ev.onset: q=y[int(st+o*500):int(st+o*500)+15000]; q=np.r_[q,np.full(15000-len(q),np.nan)]; G.append(q-np.nanmean(q))
        out[t]=(ev.condition.tolist(),np.array(G,np.float32)[:,::10])
    return out
def patches(s):
    """mean of each deposited native surface map within the deposited patch of each activation maximum (Methods, Cortical
    Surface Features), and the value at the patch's central vertex (claims file O6)"""
    S=f"sub-{s:02d}"; o=[]
    for h in "LR":
        M={m:gii(f"derivatives/{S}/anat/{S}.{h}.{m}.native.func.gii").darrays[0].data for m in("T1vsT2","MT","R1","R2")}; M["thickness"]=gii(f"derivatives/{S}/anat/{S}.{h}.thickness.native.shape.gii").darrays[0].data; v=gii(f"derivatives/{S}/anat/{S}.{h}.midthickness.native.surf.gii").darrays[0].data
        for a in gii(f"derivatives/{S}/func/{S}_peaks_{h}.func.gii").darrays:
            k=a.data>0; c=np.argmin(np.linalg.norm(v[k]-v[k].mean(0),axis=1)); o+=[dict(s=s,h=h,roi=a.meta["Name"],map=m,value=float(x[k].mean()),centre=float(x[k][c]),nvert=int(k.sum())) for m,x in M.items()]
    return o
def csv_values(n):
    """an authors' value table with its subject position: rows run over ROI and hemisphere within subject, without a subject column"""
    c=csv(n); c["roi"]=c.ROI.str.replace("\\n","_"); c["map"]=c["map"].replace({"R2s_OLS":"R2"}); R=["dorsal_larynx","lip","tongue","ventral_larynx","precentral"]; o={(r,h):i for i,(r,h) in enumerate((r,h) for r in R for h in "LR")}; pos=[]
    for m,q in c.groupby("map",sort=False):
        k,last=-1,99
        for r,h in zip(q.roi,q.hemi): k+=o[r,h]<=last; last=o[r,h]; pos.append(k)
    return c.assign(pos=pos).rename(columns={"hemi":"h"})[["pos","map","roi","h","value"]]
BA_URL="https://github.com/mne-tools/mne-data/releases/download/fsaverage-1.1/fsaverage-root.zip"
def areas(h):
    """FreeSurfer's probabilistic areas 3a, 3b, 4a, 4p on the 164k fs_LR mesh: each vertex takes the most probable area"""
    import fsspec,zipfile
    Q=[]; fs=cKDTree(tfg("S_"+h).darrays[0].data).query(tfg("A164_"+h).darrays[0].data)[1]
    with fsspec.open(BA_URL,block_size=2**20) as f:
        z=zipfile.ZipFile(f)
        for a in ("3a","3b","4a","4p"):
            q=np.array([l.split() for l in z.read(f"fsaverage/label/{h.lower()}h.BA{a}.label").decode().split("\\n")[2:] if l.strip()],float); p=np.zeros(163842); p[q[:,0].astype(int)]=q[:,4]; Q.append(p[fs])
    Q=np.array(Q); return np.where(Q.max(0)>0,Q.argmax(0),-1)
MAPS={"T1w/T2w":"derivatives/group/anat/group_T1vsT2_avg_{}.164k_fs_LR.func.gii","MT":"derivatives/group/mpm/group_MT_avg_{}.164k_fs_LR.func.gii","R1":"derivatives/group/mpm/group_R1_avg_{}.164k_fs_LR.func.gii","R2*":"derivatives/group/mpm/group_R2_avg_{}.164k_fs_LR.func.gii","thickness":"derivatives/group/anat/group_thickness_avg_{}.164k_fs_LR.func.gii"}
'''
open(H,"w").write(t)
E
grep -n "epi_reg(ref,A,hz" entries/eichert-2020/larynx.py; cd $TMPDIR/w; . v/bin/activate; cat > t2.py <<'E'
import pickle,sys
from g import L,W
import numpy as np, time
b=L.nib.load(W+"mask2.nii.gz"); an=pickle.load(open(W+"c/a6.pkl","rb")); t=time.time()
r=L.process_run(6,sys.argv[1],an,L.mni_grid(b)); o=pickle.load(open(W+f"c/r6{sys.argv[1]}.pkl","rb")); print(sys.argv[1],r["shift"],r["order"],r["sign"],"max diff z",np.abs(r["gamma"]["z"]-o["gamma"]["z"]).max(),time.time()-t,L.rss())
E
python t2.py ArtVoc & python t2.py Factorial & wait
```

```
253:    U,B,q=epi_reg(ref,A,hz,-1,an); lap("reg")
271:    if fm and task=="ArtVoc": res0["sign"]=(float(q[1]),float(epi_reg(ref,A,hz,+1,an)[2][1]))
Traceback (most recent call last):
  File "/tmp/claude-1001/w/t2.py", line 5, in <module>
    r=L.process_run(6,sys.argv[1],an,L.mni_grid(b)); o=pickle.load(open(W+f"c/r6{sys.argv[1]}.pkl","rb")); print(sys.argv[1],r["shift"],r["order"],r["sign"],"max diff z",np.abs(r["gamma"]["z"]-o["gamma"]["z"]).max(),time.time()-t,L.rss())
                                                                                                                                                                                 ~~~~~~~~~~~~~~~^~~~~~~~~~~~~~~~
ValueError: operands could not be broadcast together with shapes (7,94262) (7,94266) 
Traceback (most recent call last):
  File "/tmp/claude-1001/w/t2.py", line 5, in <module>
    r=L.process_run(6,sys.argv[1],an,L.mni_grid(b)); o=pickle.load(open(W+f"c/r6{sys.argv[1]}.pkl","rb")); print(sys.argv[1],r["shift"],r["order"],r["sign"],"max diff z",np.abs(r["gamma"]["z"]-o["gamma"]["z"]).max(),time.time()-t,L.rss())
                                                                                                                                                                                 ~~~~~~~~~~~~~~~^~~~~~~~~~~~~~~~
ValueError: operands could not be broadcast together with shapes (6,94240) (6,94243)
Shell cwd was reset to
```

**Agent**

The mask differs by 4 voxels of 94,000 between runs, so something isn't deterministic. I'll find it before the official run, since the written conclusions must match a re-run.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > det.py <<'E'
import pickle,numpy as np
from g import L,W
an=pickle.load(open(W+"c/a1.pkl","rb")); z=np.load("t1.npz")
fx=L.to_ants(an["T"],an["A"]); U=z["ref"].transpose(2,1,0); mv=L.to_ants(U,z["A"])
def g(**k): return L.ants.read_transform(L.ants.registration(fx,mv,"Rigid",aff_metric="mattes",aff_iterations=(500,300,100),aff_shrink_factors=(6,4,2),aff_smoothing_sigmas=(3,2,1),**k)["fwdtransforms"][0]).parameters
a=[g(random_seed=L.SEED) for _ in range(2)]; b=[g(random_seed=L.SEED,singleprecision=False) for _ in range(2)]; print(np.abs(a[0]-a[1]).max(),np.abs(b[0]-b[1]).max())
c=[g(random_seed=1) for _ in range(2)]; print("seed1",np.abs(c[0]-c[1]).max(), "seed effect",np.abs(a[0]-c[0]).max()); print(L.SEED)
A=[L.epi_reg(z["ref"],z["A"],z["hz"],-1,an)[1] for _ in range(2)]; print("epi_reg",np.abs(A[0]-A[1]).max())
E
python det.py > d1.txt & python det.py > d2.txt & wait; cat d1.txt d2.txt; diff d1.txt d2.txt && echo same
```

```
Exit code 1
0.1252155303955078 0.04447042942047119
seed1 0.08742821216583252 seed effect 0.07131385803222656
1123502010
epi_reg 0.00041221387988565894
0.08168792724609375 0.039247989654541016
seed1 0.040225982666015625 seed effect 0.02781522274017334
1123502010
epi_reg 0.0009781522718963487
1,2c1,2
< 0.1252155303955078 0.04447042942047119
< seed1 0.08742821216583252 seed effect 0.07131385803222656
---
> 0.08168792724609375 0.039247989654541016
> seed1 0.040225982666015625 seed effect 0.02781522274017334
4c4
< epi_reg 0.00041221387988565894
---
> epi_reg 0.0009781522718963487
```

**Agent**

ANTs' sampled Mattes metric ignores its seed. Testing dense sampling as a deterministic option.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > det2.py <<'E'
import pickle,numpy as np,time,sys,inspect
from g import L,W
an=pickle.load(open(W+"c/a1.pkl","rb")); z=np.load("t1.npz")
if sys.argv[1]=="src":
    s=inspect.getsource(L.ants.registration); i=s.find("random_seed"); 
    import re; print([l for l in s.split("\n") if "sampling" in l or "random" in l][:40])
fx=L.to_ants(an["T"],an["A"]); U=z["ref"].transpose(2,1,0); mv=L.to_ants(U,z["A"])
def g(**k): t=time.time(); p=L.ants.read_transform(L.ants.registration(fx,mv,"Rigid",aff_metric="mattes",aff_iterations=(500,300,100),aff_shrink_factors=(6,4,2),aff_smoothing_sigmas=(3,2,1),random_seed=L.SEED,**k)["fwdtransforms"][0]).parameters; return p,time.time()-t
for k in (dict(aff_random_sampling_rate=1.0),dict(aff_metric_="x"))[:1]:
    a=[g(**k) for _ in range(2)]; print(k,np.abs(a[0][0]-a[1][0]).max(),a[0][1],a[0][0][-3:].round(4))
E
python det2.py src & python det2.py x & wait
```

```
['    aff_sampling=32,', '    aff_random_sampling_rate=0.2,', '    syn_sampling=32,', '    aff_sampling : scalar', '    aff_random_sampling_rate : scalar', '    syn_sampling : scalar', '        samplingParam. the list of lists should be of the form ( (', "                        Employs dense sampling during metric estimation.'", '        aff_random_sampling_rate = 1.0', '            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),', '            "--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),', '            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),', '            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),', '            "--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),', '            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),', '            "--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),', '            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),', '            "--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),', '            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),', '            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),', '            "--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),', '                "--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),', '                metric_sampling = multivariate_extras[mve_idx][4]', '                    metric_sampl
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
H="entries/eichert-2020/larynx.py"; t=open(H).read()
i=t.index("def anat(s,mni,mask):"); j=t.index("    # AC-PC surface to raw T1w")
t=t[:i]+'''def affine12(p,c):
    """rigid part, then scales and shears about c"""
    A=rigid(p[:6],c); S=np.eye(3)+np.array([[p[6],p[9],p[10]],[0,p[7],p[11]],[0,0,p[8]]]); B=np.eye(4); B[:3,:3]=S; B[:3,3]=c-S@c; return A@B
def mi_reg(fix,fA,mov,mA,M0,dof=6,step=(8.,4.),mask=None):
    """linear registration by mutual information (32 bins, all points of a regular grid, Powell). Returns the matrix from
    fixed to moving scanner coordinates. ANTs' own linear stages draw jittered samples and do not repeat to the voxel."""
    M=M0; mm=np.percentile(mov,99.5); fm=np.percentile(fix,99.5)
    for st in step:
        vs=np.linalg.norm(fA[:3,:3],axis=0); F=ni.gaussian_filter(fix.astype(np.float32),st/2.355/vs); V=ni.gaussian_filter(mov.astype(np.float32),st/2.355/np.linalg.norm(mA[:3,:3],axis=0)); sl=tuple(slice(0,None,max(1,int(round(st/v)))) for v in vs)
        g=np.stack(np.meshgrid(*[np.arange(n)[s] for n,s in zip(fix.shape,sl)],indexing="ij"),-1).reshape(-1,3); k=(mask[tuple(g.T)] if mask is not None else F[tuple(g.T)]>.05*fm); g=g[k]
        a=np.clip(F[tuple(g.T)]/fm*31,0,31); q=apply(fA,g.astype(float)); c=q.mean(0); inv=np.linalg.inv(mA); ai=a.astype(int)
        def cost(x):
            w=ni.map_coordinates(V,apply(inv@M@(rigid if dof==6 else affine12)(x*sc,c),q).T,order=1,cval=0.); b=np.clip(w/mm*30,0,30); bi=b.astype(int); fr=b-bi
            h=np.bincount(ai*32+bi,1-fr,1024)+np.bincount(ai*32+bi+1,fr,1024); h=h.reshape(32,32)/len(q); e=lambda p:-(p[p>0]*np.log(p[p>0])).sum(); return -(e(h.sum(0))+e(h.sum(1)))/e(h)
        sc=np.r_[np.ones(6),np.full(6,.01)][:dof]; x=op.minimize(cost,np.zeros(dof),method="Powell",options=dict(xtol=1e-2,ftol=1e-6,maxiter=12)).x; M=M@(rigid if dof==6 else affine12)(x*sc,c)
    return M
def aff_file(M):
    """scanner-space matrix (fixed to moving) as an ANTs transform file"""
    import tempfile
    A=np.diag([-1.,-1,1,1])@M@np.diag([-1.,-1,1,1]); x=ants.create_ants_transform(transform_type="AffineTransform",dimension=3,matrix=A[:3,:3],offset=A[:3,3]); f=tempfile.mktemp(suffix=".mat"); ants.write_transform(x,f); return f
def anat(s,mni,mask):
    """bias correction, 12-parameter affine and SyN to MNI152; boundary-based rigid fit of the AC-PC surfaces to the raw T1w"""
    t0=time.time(); S=f"sub-{s:02d}"; t=nii(f"{S}/anat/{S}_T1w.nii.gz"); T=t.get_fdata(dtype=np.float32); A=t.affine; X=mni.get_fdata(dtype=np.float32); bm=mask.get_fdata()>0
    com=lambda x,a:apply(a,np.array([ni.center_of_mass(x>.2*np.percentile(x,99))]))[0]; M0=np.eye(4); M0[:3,3]=com(T,A)-com(X,mni.affine)
    M1=mi_reg(X,mni.affine,T,A,M0,6,(8.,)); M1=mi_reg(X,mni.affine,T,A,M1,12,(8.,4.)); M1=mi_reg(X,mni.affine,T,A,M1,12,(4.,),mask=ni.binary_dilation(bm,iterations=1))
    g=np.indices(T.shape).reshape(3,-1).T.astype(np.float32); br=(ni.map_coordinates(bm.astype(np.float32),apply(np.linalg.inv(mni.affine)@np.linalg.inv(M1)@A,g).T,order=1)>.5).reshape(T.shape)
    mv=to_ants(T,A); mvb=ants.n4_bias_field_correction(mv,mask=to_ants(br,A),shrink_factor=4)*to_ants(br,A); fx=to_ants(X*bm,mni.affine)
    r2=ants.registration(fx,mvb,"SyNOnly",initial_transform=aff_file(M1),syn_metric="mattes",syn_sampling=32,reg_iterations=(100,70,30),random_seed=SEED)
    out=dict(T=mvb.numpy(),A=A,fwd=r2["fwdtransforms"],inv=r2["invtransforms"],warped=r2["warpedmovout"].numpy()); r1=dict(fwdtransforms=[aff_file(M1)])
    surf={}; V=[];N=[];TH=[]
'''+t[j:]
t=t.replace('''    # AC-PC surface to raw T1w
    out=dict(T=mvb.numpy(),A=A,fwd=r2["fwdtransforms"],inv=r2["invtransforms"],warped=r2["warpedmovout"].numpy())
    surf={}
    V=[];N=[];TH=[]
''','')
a=t.index("    fx=to_ants(an[\"T\"],an[\"A\"]); mv=to_ants(U*(U>"); b=t.index("    V=[];N=[];TH=[]",a)
t=t[:a]+'''    B1=mi_reg(an["T"],an["A"],U,A,np.eye(4),6,(8.,4.),mask=an["T"]>0)      # same scanner session: starts from the headers
'''+t[b:]
a=t.index('    q=pts(V[::20],r["fwdtransforms"]'); b=t.index("c=V.mean(0); Ai=",a)
t=t[:a]+"    B0=B1; "+t[b:]
t=t.replace("""* registration: ANTs affine + SyN in place of FLIRT + FNIRT, and boundary-based rigid registration to the deposited
  surfaces in place of FLIRT (substitutions, recorded as deviations).""","""* registration: a mutual-information affine and ANTs SyN in place of FLIRT + FNIRT, and boundary-based rigid registration to
  the deposited surfaces in place of FLIRT (substitutions, recorded as deviations). No step draws random numbers.""").replace('SEED=zlib.crc32(b"eichert-2020/fig2a-vocalization-two-regions")%2**31   # ANTs\' metric sampling; first claim that uses the maps','SEED=zlib.crc32(b"eichert-2020/fig2a-vocalization-two-regions")%2**31   # passed to ANTs, whose deformable stage does not sample')
open(H,"w").write(t)
E
grep -n "r1\[" entries/eichert-2020/larynx.py | head; cd $TMPDIR/w; . v/bin/activate; cat > t3.py <<'E'
import pickle,sys,time
from g import L,W
import numpy as np
s=int(sys.argv[1]); m,b=L.template(); L._init(m,b,L.files()); t=time.time(); _,o=L._anat(s); ta=time.time()-t; old=pickle.load(open(W+f"c/a{s}.pkl","rb"))
h=np.concatenate([o["surf"][k][4] for k in "LR"]); g=np.concatenate([old["surf"][k][4] for k in "LR"]); print(s,sys.argv[2],"anat",round(ta),"corr",o["corr"],old["corr"],"bbr",o["bbr"][1],old["bbr"][1],"MNI diff median/99",np.percentile(np.linalg.norm(h-g,axis=1),[50,99]).round(2)); pickle.dump(o,open(W+f"n{s}{sys.argv[2]}.pkl","wb"))
E
python t3.py 1 a & python t3.py 1 b & python t3.py 7 a & wait
python - <<'E'
import pickle,numpy as np
a,b=[pickle.load(open(f"n1{k}.pkl","rb")) for k in "ab"]; print("repeat diff",max(np.abs(a["surf"][h][4]-b["surf"][h][4]).max() for h in "LR"), np.abs(a["M"]-b["M"]).max())
E
date -u
```

```
111:    p=V[::10]; q=pts(p,r1["fwdtransforms"],[False]); a=p-p.mean(0);b=q-q.mean(0); U,_,W=np.linalg.svd(a.T@b); R=(W.T@np.diag([1,1,np.linalg.det(W.T@U.T)])@U.T); A0=np.eye(4);A0[:3,:3]=R;A0[:3,3]=q.mean(0)-R@p.mean(0)
526:            for c in ("vocalization","articulation"): ar.append(dict(s=s,hrf=kind,h=h,contrast=c,mm2=float(va[st&(zsurf(r1,kind,c,h)>r1[kind]["thr"])].sum())))
7 a anat 127 corr 0.7535907417282336 0.7329532293049238 bbr -0.57154775 -0.57154775 MNI diff median/99 [0.71 2.13]
1 b anat 135 corr 0.8169369833117007 0.8279739869006483 bbr -0.6303245 -0.63032454 MNI diff median/99 [1.17 5.71]
1 a anat 148 corr 0.8169369833117007 0.8279739869006483 bbr -0.6303245 -0.63032454 MNI diff median/99 [1.17 5.71]
repeat diff 0.0 0.0
Thu Dec 31 07:25:50 UTC 2026
Shell cwd was reset to
```

**Agent**

Fully deterministic now: the repeat difference is exactly 0. One refinement: do the last affine step on the bias-corrected brain. Then I'll recompute everything with the final helper.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
H="entries/eichert-2020/larynx.py"; t=open(H).read()
a='M1=mi_reg(X,mni.affine,T,A,M1,12,(8.,4.)); M1=mi_reg(X,mni.affine,T,A,M1,12,(4.,),mask=ni.binary_dilation(bm,iterations=1))'
assert a in t; t=t.replace(a,'M1=mi_reg(X,mni.affine,T,A,M1,12,(8.,),mask=ni.binary_dilation(bm,iterations=3))')
a='fx=to_ants(X*bm,mni.affine)\n'; assert a in t; t=t.replace(a,'fx=to_ants(X*bm,mni.affine)\n    M1=mi_reg(X*bm,mni.affine,mvb.numpy(),A,M1,12,(4.,),mask=ni.binary_dilation(bm,iterations=2))\n')
open(H,"w").write(t)
E
cd $TMPDIR/w; . v/bin/activate; python t3.py 1 a & python t3.py 7 a & python t3.py 3 a & python t3.py 16 a & wait; date -u
```

```
16 a anat 139 corr 0.8134769222402238 0.8013085765259588 bbr -0.6358742 -0.6358743 MNI diff median/99 [0.96 3.86]
7 a anat 140 corr 0.7504911750497656 0.7329532293049238 bbr -0.57154775 -0.57154775 MNI diff median/99 [1.06 3.18]
1 a anat 140 corr 0.8151761777581165 0.8279739869006483 bbr -0.63032454 -0.63032454 MNI diff median/99 [1.63 6.41]
3 a anat 142 corr 0.7971369793849041 0.8000021762786772 bbr -0.6217876 -0.6217877 MNI diff median/99 [1.61 6.4 ]
Thu Dec 31 07:28:22 UTC 2026
Shell cwd was reset to
```

**Agent**

Good and repeatable. Now writing the notebook; I'll debug its cells against the cached earlier results, then do the official clean run.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w/nb; cd $TMPDIR/w/nb; cat > cells.py <<'E'
# (kind, tag, source) ; results text is filled from results.py
C=[]
def md(s): C.append(("md",None,s.strip("\n")))
def code(tag,s): C.append(("code",tag,s.strip("\n")))
def res(k): C.append(("res",None,k))

md("@HEADER@")
code(None,'''
import time, warnings
import numpy as np, pandas as pd, matplotlib.pyplot as plt
import larynx as L
warnings.filterwarnings("ignore"); pd.set_option("display.width", 220); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)
started = time.time(); SUBS = range(1, 21)
template, brain = L.template(); files = L.files()
print(f"ds002634 snapshot {L.TAG}: {len(files)} files, {sum(f['size'] for f in files.values())/1e9:.1f} GB")
AN, R = L.pool_all(SUBS, template, brain)          # anatomy of 20 subjects, then 40 BOLD runs, streamed and modelled
A = L.atlas(brain); G = A["g"]; inb = brain.get_fdata() > 0
print(f"memory of this process {L.rss()} GB, {time.time()-started:.0f} s")
''')
code(None,'''
CONTRASTS = [("Factorial", "vocalization"), ("Factorial", "articulation"), ("ArtVoc", "vowel"), ("ArtVoc", "lip"), ("ArtVoc", "tongue")]
REST = [("ArtVoc", "breathe_rest"), ("Factorial", "covert_rest"), ("ArtVoc", "vowel_rest")]
Z = {}                                             # group z maps: the authors' deposited FEAT/FLAME map, and this entry's from the raw BOLD
for t, c in CONTRASTS:
    Z[c, "deposited"] = L.nii(f"derivatives/group/func/task/group_task-{t}_{c}_zstat1.nii.gz", ras=True).get_fdata()
for t, c in CONTRASTS + REST:
    for k in ("gamma", "dgamma"): Z[c, k] = L.group_z(R, t, c, k, brain, SUBS)
SRC = ("deposited", "gamma", "dgamma")
MAX, REL, AREA, COUNT = L.pool_individual(AN, R, A)
print(f"{time.time()-started:.0f} s")
''')
md('''
## Data check

The first cell counts what was loaded and checks the description against the values. The next ones check the clocks, the unwarping
and the re-analysis against the authors' deposited maps and peaks.
''')
code("sanity",'''
kinds = pd.Series([n.split("/")[-1] for n in files]).str.replace(r"sub-\\d+", "sub-XX", regex=True).str.replace(r"^(sub-XX)\\.[LR]\\.", r"\\1.H.", regex=True)
print("Files per subject-level kind:"); print(kinds[kinds.str.startswith("sub-XX")].value_counts().to_string())
print("\\nBOLD tasks in the snapshot:", sorted({n.split("task-")[1].split("_")[0] for n in files if n.endswith("_bold.nii.gz")}), "| audio files:", sum(n.lower().endswith((".wav", ".mp3", ".flac")) for n in files), "| participants.tsv:", "participants.tsv" in files)
tab = []
for (s, t), r in sorted(R.items()):
    o = r["gamma"]; tab.append(dict(sub=s, task=t, seconds=r["dur"], dof=o["dof"], outliers=len(r["outliers"]), shift_mm=np.ptp(r["P"][:, :3], 0).max()*2.4, rot_deg=np.rad2deg(np.ptp(r["P"][:, 3:], 0)).max(), fwhm_mm=o["fwhm"].mean(), resels=o["R"], z_corrected=o["thr"], fieldmap=r["fmap"]))
tab = pd.DataFrame(tab); print("\\nRuns (after the first 25 volumes are dropped, as the README asks):"); print(tab.round(2).to_string(index=False))
ev = {t: {s: L.tsv(f"sub-{s:02d}/func/sub-{s:02d}_task-{t}_events.tsv") for s in SUBS} for t in ("ArtVoc", "Factorial")}
for t in ev: print("\\n", t, "blocks per condition:", ev[t][1].condition.value_counts().to_dict(), "| subjects whose block order differs from sub-01:", [s for s in SUBS if not ev[t][s].equals(ev[t][1])])
ids = {v["id"] for v in files.values()}; big = [v["id"] for n, v in files.items() if n.endswith(("_bold.nii.gz", "_T1w.nii.gz", "biopac.mat"))]
print("\\nDuplicate files among BOLD, T1w and Biopac recordings (same checksum):", len(big) - len(set(big)))
used = [n for n in files if n.endswith(("_bold.nii.gz", "_T1w.nii.gz", "biopac.mat", "_phasediff.nii.gz"))]
print("Checksums (id) of the recordings read:"); print("\\n".join(f"{n.split('/')[-1]} {files[n]['id']}" for n in used))
''')
code("sanity",'''
print("Registration: correlation of each T1w with the template in the brain:", {s: round(AN[s]["corr"], 2) for s in SUBS})
sg = pd.DataFrame([r["sign"] for r in R.values() if r["sign"]], columns=["sign used", "opposite sign"])
print(f"Fieldmap direction: mean boundary contrast {-sg['sign used'].mean():.3f} with the sign used, {-sg['opposite sign'].mean():.3f} with the other; better in {(sg['sign used'] < sg['opposite sign']).sum()} of {len(sg)} subjects")
rows = []
for t, c in CONTRASTS:
    d = Z[c, "deposited"]
    for k in ("gamma", "dgamma"):
        z = Z[c, k]; m = (d != 0) & (z != 0); rows.append(dict(contrast=c, hrf=k, r=np.corrcoef(d[m], z[m])[0, 1], max_deposited=d.max(), max_here=z.max(), n_deposited=(d > 3.5).sum(), n_here=(z > 3.5).sum(), dice=2*((d > 3.5) & (z > 3.5)).sum()/((d > 3.5).sum() + (z > 3.5).sum())))
print("\\nGroup z maps from the raw BOLD against the authors' deposited maps:"); print(pd.DataFrame(rows).round(3).to_string(index=False))
q = MAX.dropna(subset=["dist"]); print("\\nDistance (mm) from this entry's individual maxima to the authors' deposited peak patches, 20 subjects:")
print(q.groupby(["hrf", "roi", "h"]).dist.agg(["median", "max", lambda x: (x < 6).sum()]).rename(columns={"<lambda_0>": "within 6 mm"}).round(1).to_string())
''')
md('''
The two response functions of reading O1 are named by their shape: `gamma` is FEAT's default gamma with temporal derivative, `dgamma`
the double gamma without it.
''')
code("finding-events-clock",'''
# events.tsv onsets are counted from the 26th volume of the BOLD file, not from its first. Move the onsets and see how much variance the task explains.
sh = pd.DataFrame({k: r["shift"] for k, r in R.items()}).T; sh.columns = [f"{c:+d} s" for c in sh.columns]
print("99th percentile over voxels of the variance explained, by shift of the onsets. 0 s: event time 0 = volume 26; -20 s: event time 0 = volume 1, as BIDS defines it")
print(sh.groupby(level=1).mean().round(3).to_string()); best = sh.idxmax(axis=1); print("\\nBest shift, number of runs:", best.value_counts().to_dict())
print("Runs where 0 s explains more than -20 s:", int((sh["+0 s"] > sh["-20 s"]).sum()), "of", len(sh))
n = L.nib.Nifti1Header
print("Volumes in the files: 625 and 775; last event ends at", {t: int((e[1].onset + e[1].duration).max()) for t, e in ev.items()}, "s =", {t: int((e[1].onset + e[1].duration).max()/.8) for t, e in ev.items()}, "volumes")
''')
code("sanity",'''
own, common = R[6, "Factorial"]["order"]
print("sub-06 has its own block order in the syllable task. Variance explained (99th percentile) with its own events file", round(own, 3), "and with the order of the other 19 subjects", round(common, 3))
diff = ev["Factorial"][6].compare(ev["Factorial"][1]); print(diff.to_string())
''')
md('''
sub-06's own order fits its BOLD better, so its events file is right. The authors' `beh_breathing.py` has one order for all
subjects, which would mislabel some of sub-06's breathing traces.
''')
code("finding-missing-data",'''
runs = pd.Series([n for n in files if n.startswith("sub-01/")]); print(runs.to_string())
b1 = L.biopac(1); print("\\nScanner pulse trains in sub-01's Biopac file:", b1["trains"], "- 685 pulses is the hand localizer (9 min), which has no BOLD or events file")
print("Raw multi-parameter mapping images (PDw, MTw, T1w multi-echo, B1):", sum("mpm" in n.lower() and n.startswith("sub-") for n in files))
''')
code("finding-breathing-pickle",'''
p = {s: L.breathing_pickle(s) for s in (1, 6, 15)}
for s, d in p.items(): print(f"sub-{s:02d}_breathing-traces.pkl: {len(d)} segments, conditions {d.condition.value_counts().to_dict()}")
BIO = [L.biopac(s) for s in SUBS]
c = [np.corrcoef(np.asarray(L.breathing_pickle(b["s"]).seg.iloc[0], float)[:14000:10], b["ArtVoc"][1][0][:1400])[0, 1] for b in BIO]
print("Correlation of the deposited first segment with the one cut from the raw Biopac file, 20 subjects: min", round(min(c), 4), "| pulse period", {round(b["tr"], 3) for b in BIO}, "s")
''')
md('''
## Which subject the paper left out of the MPM analysis

The Methods exclude one subject for motion blur, and the code drops "19", in a numbering the dataset does not use. The authors' value
table has no subject column. Matching its rows to the values under the deposited peak patches identifies every row.
''')
code("finding-mpm-subject",'''
from scipy.optimize import linear_sum_assignment
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(6) as ex: V = pd.DataFrame([r for o in ex.map(L.patches, SUBS) for r in o])
LAR = ["dorsal_larynx", "lip", "tongue", "ventral_larynx"]; MPM = ["T1vsT2", "MT", "R1", "R2"]
csv = L.csv_values("derivatives/group/mpm/mpm_ROIs_zvals.csv"); print("Columns of mpm_ROIs_zvals.csv:", L.csv("derivatives/group/mpm/mpm_ROIs_zvals.csv").columns.tolist(), "| ROIs:", csv.roi.unique().tolist(), "| subjects:", csv.pos.nunique())
a = csv[csv.roi.isin(LAR)].pivot_table(index="pos", columns=["map", "roi", "h"], values="value"); v = V.pivot_table(index="s", columns=["map", "roi", "h"], values="value")[a.columns]
for m in MPM: v[m] = ((v[m] - v[m].values.mean())/v[m].values.std()).values
cost = ((a.fillna(0).values[:, None] - v.values[None])**2).mean(2); i, j = linear_sum_assignment(cost); ORDER = [int(v.index[x]) for x in j]
print("Subject of each block of rows:", ORDER); print("Subject with no rows:", sorted(set(SUBS) - set(ORDER)))
q = a.values.ravel(); w = v.values[j].ravel(); k = np.isfinite(q); print(f"Correlation of the table with the matched values {np.corrcoef(q[k], w[k])[0,1]:.3f}; in the order sub-01, sub-02, ... {np.corrcoef(q[k], v.values[:19].ravel()[k])[0,1]:.3f}")
second = np.sort(np.sqrt(cost), 1)[:, :2]; print("RMS difference, matched subject", second[:, 0].max().round(2), "at most; next best subject", second[:, 1].min().round(2), "at least")
OUT = sorted(set(SUBS) - set(ORDER)); csv["s"] = [ORDER[p] for p in csv.pos]
full = {(m, r, h) for m in MPM for r in LAR for h in "LR"}; have = csv.groupby("s")[["map", "roi", "h"]].apply(lambda d: set(map(tuple, d.values))); print("Rows missing from the table:", [(s, full - x) for s, x in have.items() if full - x])
''')

# ---------------- claims
md('''
## Behaviour

### fig1c-four-breathing-cycles

> "As expected for all conditions in both tasks, four breathing cycles were visible in the first 22 s, during which breathing was instructed."

Traces come from the raw Biopac files, cut as `beh_breathing.py` does. A peak needs a prominence of a tenth of the trace's range (a
standard choice). One vowel block of sub-15 in the syllable task is dropped, as in the code.
''')
code("claim:fig1c-four-breathing-cycles",'''
from scipy.signal import find_peaks
FS = 50; CONDS = [("ArtVoc", c) for c in ("tongue", "lip", "vowel", "breathe")] + [("Factorial", c) for c in ("overt speech", "mouthing", "vowel", "covert speech")]
def traces(t, c, fixed=False):
    out = []
    for b in BIO:
        k = [i for i, x in enumerate((BIO[0] if fixed else b)[t][0]) if x == c]
        if b["s"] == 15 and t == "Factorial" and c == "vowel": k = k[1:]
        q = b[t][1][k]; out.append(np.nanmean(q/np.nanmax(q, 1)[:, None], 0))
    return np.array(out)
TR = {k: traces(*k) for k in CONDS}; n22 = 22*FS; fig, ax = plt.subplots(2, 4, figsize=(15, 5), sharex=True)
for x, (k, S) in zip(ax.ravel(), TR.items()):
    g = np.nanmean(S, 0); pk = find_peaks(g[:n22], prominence=.1*np.ptp(g[:n22]))[0]; ns = [len(find_peaks(s[:n22], prominence=.1*np.ptp(s[:n22]))[0]) for s in S]
    print(f"{k[0]:10s}{k[1]:14s} peaks in the group mean: {len(pk)} at {np.round(pk/FS, 1)} s | subjects with four: {ns.count(4)}, others {[n for n in ns if n != 4]} | range {g.min():.2f} to {g.max():.2f}")
    x.plot(np.arange(S.shape[1])/FS, S.T, c=".8", lw=.6); x.plot(np.arange(len(g))/FS, g, "k"); x.axvline(22, ls="--", c="k", lw=.8); x.set_title(f"{k[0]}: {k[1]}")
fig.supxlabel("s from block onset"); fig.supylabel("belt, fraction of block maximum"); plt.tight_layout(); plt.show(); print("subject traces range", round(min(np.nanmin(s) for s in TR.values()), 2), "to", round(max(np.nanmax(s) for s in TR.values()), 2), "; none is cut by the axes")
''')
res("fig1c-four-breathing-cycles")
md('''
### fig1c-breathing-shape

> "in the vowel production condition of the basic localizer task, exhalation was more gradual and less rapid than in the other four conditions. All four conditions in the syllable production task showed a more gradual exhalation pattern than in the basic localizer task."

Reading (a) is the steepest fall of the group mean within the exhalations, (b) the time from peak to trough, averaged over the four cycles.
A variant divides each fall by its own peak-to-trough height.
''')
code("claim:fig1c-breathing-shape",'''
def shape(S):
    g = np.nanmean(S, 0); sl = np.gradient(g)*FS; st, ft, rl = [], [], []
    for b in (0, 5.5, 11, 16.5):
        a = int(b*FS); w = g[a:a + int(5.8*FS)]; p = np.argmax(w[:int(3.5*FS)]); e = p + np.argmin(w[p:]); s = -sl[a+p:a+e+1].min(); st.append(s); ft.append((e-p)/FS); rl.append(s/(w[p]-w[e]))
    return dict(steepest=max(st), fall_s=np.mean(ft), relative=np.mean(rl))
def judge(T):
    t = pd.DataFrame({k: shape(v) for k, v in T.items()}).T; b = t.loc["ArtVoc"]; f = t.loc["Factorial"]; print(t.round(3).to_string())
    for m, s in (("steepest", 1), ("fall_s", -1), ("relative", 1)):
        print(f"  {m:9s} vowel most gradual of the localizer: {(s*b[m]).idxmin() == 'vowel'} | syllable conditions more gradual than the localizer mean {b[m].mean():.3f}: {(s*f[m] < s*b[m].mean()).to_dict()} | than each localizer condition: {int((s*f[m].values[:, None] < s*b[m].values).sum())} of 16 pairs")
judge(TR); print("\\nWith the authors' single block order for every subject, sub-06 included:"); judge({k: traces(*k, fixed=True) for k in CONDS})
''')
res("fig1c-breathing-shape")
md('''
## Group activation maps

Every contrast is tested on three maps: the authors' deposited FEAT/FLAME map, and this entry's two from the raw BOLD. The deposited map is
the output of the method the criterion names, so it decides the outcome; the re-analysis uses substitutes for FSL and shows whether the
finding depends on that. Where no map was deposited (conditions against rest) the re-analysis decides.

Peaks follow reading O2: (a) the highest voxel of the somatomotor strip in the region (dorsal z 30 to 50, ventral below 30), (b) the
local maximum nearest the printed coordinate. Tolerance is 5 mm on each axis.
''')
code(None,'''
def peaks(c, regions, src=SRC, thr=3.5):
    rows = []
    for k in src:
        z = Z[c, k]; cl = L.clusters(z, thr)
        for name, (h, lo, hi, xyz) in regions.items():
            xyz = np.array(xyz); a, za = L.peak(z, brain, L.region(A, L.STRIP, h, lo, hi)); b, zb = L.nearest_max(z, brain, xyz)
            for rd, p, zz in (("a", a, za), ("b", b, zb)):
                rows.append(dict(map=k, reading=rd, peak=name, printed=tuple(int(x) for x in xyz), found=tuple(int(x) for x in p), z=round(zz, 2), dist=round(float(np.linalg.norm(p - xyz)), 1), within=bool((np.abs(p - xyz) <= 5).all()) and zz > thr, cluster=L.cl_at(cl, brain, p)))
    return pd.DataFrame(rows)
def tally(t):
    g = t.groupby(["map", "reading"], sort=False); print(pd.DataFrame({"within tolerance": g.within.sum(), "of": g.size(), "within 10 mm": g.dist.apply(lambda d: int((d < 10).sum()))}).to_string())
def four(ld, rd, lv, rv): return {"L dorsal": ("L", 30, 50, ld), "R dorsal": ("R", 30, 50, rd), "L ventral": ("L", -99, 29, lv), "R ventral": ("R", -99, 29, rv)}
def two(l, r): return {"L": ("L", -99, 99, l), "R": ("R", -99, 99, r)}
def inside(z, labels, h, lo=-99, hi=99): return int((z[inb][L.region(A, labels, h, lo, hi)] > 3.5).sum())
STG = [l for l in np.unique(A["mni"].astype(str)) if l.startswith("G-temp-sup")]; print("Superior temporal gyrus labels:", STG)
vox = A["mni"]; print("Strip voxels:", {l: int((vox == l).sum()) for l in L.STRIP})
''')
md('''
### fig2a-vocalization-two-regions

> "The main contrast for vocalization showed activity in two somatomotor regions in both hemispheres ... The dorsal and ventral activations were separate and did not appear to be connected."
''')
code("claim:fig2a-vocalization-two-regions",'''
VOC = peaks("vocalization", four([-40, -16, 36], [43, -13, 38], [-58, -2, 18], [60, -2, 16])); print(VOC.to_string(index=False))
for (k, rd), t in VOC.groupby(["map", "reading"], sort=False):
    t = t.set_index("peak"); print(f"{k:10s}({rd})", {h: dict(both=bool(t.z[f"{h} dorsal"] > 3.5 and t.z[f"{h} ventral"] > 3.5), separate=bool(t.cluster[f"{h} dorsal"] != t.cluster[f"{h} ventral"]), ventral_anterior=bool(t.found[f"{h} ventral"][1] > t.found[f"{h} dorsal"][1])) for h in "LR"})
''')
res("fig2a-vocalization-two-regions")
md('''
### tables1-vocalization-peaks

Coordinates of the vocalization maxima (Supplementary Table S1). A third reading restricts the dorsal peaks to the central sulcus, where the
Results place that region ("within a dorsal region of central sulcus") and the supplement's dorsal ROI lies.
''')
code("claim:tables1-vocalization-peaks",'''
tally(VOC)
for k in SRC:
    for h, xyz in (("L", (-40, -16, 36)), ("R", (43, -13, 38))):
        p, z = L.peak(Z["vocalization", k], brain, L.region(A, ["S-central"], h, 30, 50)); print(f"central sulcus only, {k:10s} {h}: {p.astype(int).tolist()} z {z:.2f}, largest axis difference {np.abs(p - xyz).max():.0f} mm")
''')
res("tables1-vocalization-peaks")
md('''
### fig2a-vocalization-auditory

> "Portions of the superior temporal gyrus were also activated during vocalization."
''')
code("claim:fig2a-vocalization-auditory",'''
for k in SRC: print(f"{k:10s} voxels above z 3.5 in the superior temporal gyrus:", {h: inside(Z["vocalization", k], STG, h) for h in "LR"}, "| highest", {h: round(L.peak(Z["vocalization", k], brain, L.region(A, STG, h))[1], 2) for h in "LR"})
''')
res("fig2a-vocalization-auditory")
md('''
### fig2a-articulation-midportion

> "The main contrast for articulation showed activity in the midportion of the central gyrus."
''')
code("claim:fig2a-articulation-midportion",'''
t = peaks("articulation", two([-50, -12, 32], [54, -2, 32])); print(t.to_string(index=False)); tally(t)
''')
res("fig2a-articulation-midportion")
md('''
### fig3a-lip-tongue-somatotopy

> "We found distinct activation peaks that followed the predicted somatotopic organization ... with the tongue representation more ventral than the lip representation in both hemispheres"
''')
code("claim:fig3a-lip-tongue-somatotopy",'''
LT = pd.concat([peaks("lip", two([-48, -10, 40], [50, -8, 36])).assign(contrast="lip"), peaks("tongue", two([-52, -11, 28], [56, -4, 30])).assign(contrast="tongue")]); w = LT.assign(zc=LT.found.str[2]).pivot_table(index=["map", "reading", "peak"], columns="contrast", values=["zc", "z"], sort=False); w["tongue lower"] = w["zc"]["tongue"] < w["zc"]["lip"]; print(w.to_string())
''')
res("fig3a-lip-tongue-somatotopy")
md("### tables1-lip-tongue-peaks\n\nCoordinates of the lip and tongue maxima (Supplementary Table S1).")
code("claim:tables1-lip-tongue-peaks",'''
print(LT.to_string(index=False)); tally(LT)
''')
res("tables1-lip-tongue-peaks")
md('''
### fig3a-tongue-overlaps-articulation

> "The location of the activity during tongue movement overlapped with the result of the main contrast for articulation in the syllable production task"
''')
code("claim:fig3a-tongue-overlaps-articulation",'''
for k in SRC:
    X, Y = Z["tongue", k], Z["articulation", k]
    for h in "LR":
        r = L.region(A, L.STRIP, h); u, v = X[inb] > 3.5, Y[inb] > 3.5; px, zx = L.peak(X, brain, r); py, zy = L.peak(Y, brain, r); at = lambda M, p: float(M[inb][(G == p).all(1)][0])
        print(f"{k:10s} {h}: shared voxels {(u & v & r).sum()}, Dice {2*(u & v & r).sum()/((u & r).sum() + (v & r).sum()):.2f} | articulation z at the tongue maximum {at(Y, px):.2f}, tongue z at the articulation maximum {at(X, py):.2f}")
''')
res("fig3a-tongue-overlaps-articulation")
md('''
### fig3a-vowel-regions

> "Vowel production induced activity bilaterally in a central dorsal region, a ventral region anterior to the central sulcus, and in superior temporal cortex. Within the dorsal region, activation is found both in the central sulcus and on the precentral gyrus."
''')
code("claim:fig3a-vowel-regions",'''
for k in SRC:
    z = Z["vowel", k]; print(k, "voxels above 3.5:", {h: dict(dorsal_sulcus=inside(z, ["S-central"], h, 30, 50), dorsal_precentral=inside(z, ["G-precentral"], h, 30, 50), ventral_anterior=inside(z, ["G-precentral", "G-and-S-subcentral"], h, -99, 29), superior_temporal=inside(z, STG, h)) for h in "LR"})
''')
res("fig3a-vowel-regions")
md('''
### fig3a-vowel-connected

> "In the group average map, and at the statistical threshold used, the dorsal and ventral larynx representations appeared to be connected, with residual activity along the ventral central sulcus."
''')
code("claim:fig3a-vowel-connected",'''
VOW = peaks("vowel", four([-42, -16, 40], [50, -6, 40], [-58, -2, 20], [58, -4, 18])); print(VOW.to_string(index=False))
for (k, rd), t in VOW.groupby(["map", "reading"], sort=False): t = t.set_index("peak"); print(f"{k:10s}({rd}) dorsal and ventral in one cluster:", {h: bool(t.cluster[f"{h} dorsal"] == t.cluster[f"{h} ventral"] > 0) for h in "LR"})
for k in SRC: print(f"{k:10s} voxels above 3.5 in the ventral central sulcus (z below 30):", {h: inside(Z["vowel", k], ["S-central"], h, -99, 29) for h in "LR"})
''')
res("fig3a-vowel-connected")
md("### tables1-vowel-peaks\n\nCoordinates of the vowel maxima (Supplementary Table S1).")
code("claim:tables1-vowel-peaks",'''
tally(VOW)
for name, xyz in {"L dorsal": (-42, -16, 40), "R dorsal": (50, -6, 40), "L ventral": (-58, -2, 20), "R ventral": (58, -4, 18)}.items(): print(name, "z of the deposited map at the printed coordinate:", round(float(Z["vowel", "deposited"][inb][(G == np.array(xyz)).all(1)][0]), 2))
''')
res("tables1-vowel-peaks")
md('''
## Breathing and the dorsal gyral activity

No map against rest was deposited, so these two claims rest on the raw BOLD. Reading (a) is the group map at z > 3.5, (b) the count of
subjects above their own threshold (z = 1.96 for breathing only) at n > 4, on the fs_LR surface.

### figs1-breathing-dorsal-gyral

> "we found activity in a dorsal gyral region ( x = 55, y = 0, z = 43) ... Similarly, we found the dorsal gyral activation when contrasting the "covert speech" condition"
''')
code("claim:figs1-breathing-dorsal-gyral",'''
RV = A["R"]["v"]; gyr = (A["R"]["lab"] == "G-precentral") & (RV[:, 2] >= 30) & (RV[:, 2] <= 50); sul = (A["R"]["lab"] == "S-central") & (RV[:, 2] >= 30) & (RV[:, 2] <= 50); TARGET = np.array([55, 0, 43]); vt = L.cKDTree(G)
def gyral(c, k):
    p, z = L.peak(Z[c, k], brain, L.region(A, ["G-precentral"], "R", 30, 50)); n = COUNT["R", k, c]; m = n[gyr].max(); tie = np.flatnonzero(gyr & (n == m)); gz = Z[c, k][inb][vt.query(RV[tie])[1]]; q = RV[tie[np.argmax(gz)]]   # ties are broken by the group z
    ok = [bool((np.abs(RV[i] - TARGET) <= 5).all()) for i in tie]
    print(f"{c:13s}{k:7s} (a) max {p.astype(int).tolist()} z {z:.2f}, within tolerance {bool((np.abs(p - TARGET) <= 5).all())} | (b) max count {m} at {len(tie)} vertices ({sum(ok)} within tolerance); of these the highest group z is at {q.round(0).astype(int).tolist()}, within tolerance {bool((np.abs(q - TARGET) <= 5).all())}; vertices with n > 4: {(n[gyr] > 4).sum()} of {gyr.sum()}")
for c in ("breathe_rest", "covert_rest"):
    for k in ("gamma", "dgamma"): gyral(c, k)
''')
res("figs1-breathing-dorsal-gyral")
md('''
### figs1-vowel-gyral-is-breathing

> "We also find this dorsal gyral activity during vowel production, but only when we assess it relative to the resting baseline ... relative to the "breathing only" activity, only the sulcal portion of the dorsal activity ... remains ( x = 43, y = -13, z = 38)."
''')
code("claim:figs1-vowel-gyral-is-breathing",'''
near = gyr & (np.linalg.norm(RV - TARGET, axis=1) < 10); nearv = (A["mni"] == "G-precentral") & (np.linalg.norm(G - TARGET, axis=1) < 10); SUL = np.array([43, -13, 38])
for c, what in (("vowel_rest", "against rest"), ("vowel", "against breathing only")):
    for k in (("deposited",) if c == "vowel" else ()) + ("gamma", "dgamma"):
        z = Z[c, k]; p, zp = L.nearest_max(z, brain, SUL); s = f"{what:23s}{k:10s} (a) gyrus within 10 mm of (55, 0, 43): max z {z[inb][nearv].max():.2f}; local maximum nearest (43, -13, 38): {p.astype(int).tolist()} z {zp:.2f}, within tolerance {bool((np.abs(p - SUL) <= 5).all())}"
        if k != "deposited":
            n = COUNT["R", k, c]; i = np.flatnonzero(sul)[np.argmax(n[sul])]; s += f" | (b) gyrus max count {n[near].max()}, vertices with n > 4 {(n[near] > 4).sum()}; sulcus max {n[sul].max()} at {RV[i].round(0).astype(int).tolist()}, within tolerance {bool((np.abs(RV[i] - SUL) <= 5).all())}"
        print(s)
y = L.gii("derivatives/group/func/task/group_task-ArtVoc_vowel_count_R.32k_fs_LR.func.gii").darrays[0].data; print("deposited count map, against breathing only: gyrus max", int(y[near].max()), "| sulcus max", int(y[sul].max()), "at", RV[np.flatnonzero(sul)[np.argmax(y[sul])]].round(0).astype(int).tolist())
''')
res("figs1-vowel-gyral-is-breathing")
md('''
## Supplementary motor area and cerebellum

### figs2-sma-larynx

> "In SMA, one single representation for laryngeal activity during vocalization was observed"

The SMA is the Harvard-Oxford supplementary motor label (a standard choice named in the criterion). The vocalization contrast is cut at z > 2, as in the legend of Figure S2.
''')
code("claim:figs2-sma-larynx",'''
HO = L.tfn("HO"); sma = np.asarray(HO.dataobj) == 26; S2 = {}
for c, thr in (("vocalization", 2.), ("vowel", 3.5), ("lip", 3.5), ("tongue", 3.5)):
    for k in SRC:
        z = np.where(sma, Z[c, k], 0); p, zz = L.peak(z, brain, sma[inb]); cl = L.clusters(z, thr); sizes = sorted(np.bincount(cl[cl > 0])[1:].tolist(), reverse=True) if cl.max() else []; S2[c, k] = p
        print(f"{c:13s}{k:10s} maximum {p.astype(int).tolist()} z {zz:.2f} | clusters above {thr}: {sizes} voxels" + (f" | above 3.5: {int((z > 3.5).sum())} voxels" if thr < 3 else ""))
for k in SRC:
    print(k, {c: dict(y_and_z_within=bool((np.abs(S2[c, k][1:] - np.array(w)) <= 5).all()), anterior_and_dorsal_to_lip_and_tongue=bool(all(S2[c, k][a] > S2[o, k][a] for a in (1, 2) for o in ("lip", "tongue")))) for c, w in (("vocalization", (6, 64)), ("vowel", (4, 64)))})
''')
res("figs2-sma-larynx")
md('''
### figs2-cerebellum-larynx

> "in cerebellum, two distinct representations were found"
''')
code("claim:figs2-cerebellum-larynx",'''
CB = L.tfn("CB"); lob = L.samp(np.asarray(CB.dataobj).astype(np.float32), CB.affine, G, order=0); left = (lob > 0) & (G[:, 0] <= 0); full = np.zeros(brain.shape, bool); full[inb] = left
def lobule(p): return {5: "left VI", 6: "vermis VI", 7: "right VI"}.get(int(lob[(G == p).all(1)][0]), "other")
for k in SRC:
    mid = {c: L.peak(np.where(full, Z[c, k], 0), brain, left) for c in ("lip", "tongue")}; print(k, "| lip and tongue maxima:", {c: (p.astype(int).tolist(), round(z, 2)) for c, (p, z) in mid.items()})
    for c, pr in (("vocalization", ((-10, -64, -16), (-22, -60, -24))), ("vowel", ((-10, -66, -16), (-24, -62, -24)))):
        z = np.where(full, Z[c, k], 0); cl = L.clusters(z); f = [L.nearest_max(z, brain, np.array(p)) for p in pr]
        print(f"   {c:13s}", [dict(printed=q, found=p.astype(int).tolist(), z=round(v, 2), dist=round(float(np.linalg.norm(p - q)), 1), z_within=bool(abs(p[2] - q[2]) <= 5), lobule=lobule(p)) for q, (p, v) in zip(pr, f)], "| separate clusters:", L.cl_at(cl, brain, f[0][0]) != L.cl_at(cl, brain, f[1][0]), "| lip and tongue between them in z:", all(f[1][0][2] < m[0][2] < f[0][0][2] for m in mid.values()))
''')
res("figs2-cerebellum-larynx")
md('''
## Surface count maps

The authors' count maps are deposited on the 32k fs_LR mesh. The counts from the raw BOLD are shown beside them.
''')
code(None,'''
DEP = {(h, c): L.gii(f"derivatives/group/func/task/group_task-{t}_{c}_count_{h}.32k_fs_LR.func.gii").darrays[0].data for t, c in CONTRASTS for h in "LR"}
def cmap(c, h, k): return DEP[h, c] if k == "deposited" else COUNT[h, k, c]
ST = {h: np.isin(A[h]["lab"], L.STRIP) for h in "LR"}; CS = {h: A[h]["lab"] == "S-central" for h in "LR"}
def top(n, h, m): i = np.flatnonzero(m)[np.argmax(n[m])]; return int(n[i]), A[h]["v"][i].round(0).astype(int).tolist(), str(A[h]["lab"][i])
for h in "LR": print(h, "correlation of the counts from the raw BOLD with the deposited ones:", {c: [round(float(np.corrcoef(DEP[h, c], COUNT[h, k, c])[0, 1]), 2) for k in ("gamma", "dgamma")] for _, c in CONTRASTS})
def regions_of(c, h, k):
    """clusters of the count map at n > 4 inside the strip that hold its dorsal and its ventral maximum"""
    n = cmap(c, h, k); v = A[h]["v"]; cl = L.comps(A[h]["f"], (n > 4) & ST[h]); d = ST[h] & (v[:, 2] >= 30) & (v[:, 2] <= 50); w = ST[h] & (v[:, 2] < 30); a = np.flatnonzero(d)[np.argmax(n[d])]; b = np.flatnonzero(w)[np.argmax(n[w])]
    return dict(dorsal=int(n[a]), ventral=int(n[b]), both=bool(n[a] > 4 and n[b] > 4), separate=bool(cl[a] != cl[b]), sizes=(int((cl == cl[a]).sum()), int((cl == cl[b]).sum())))
''')
md('''
### fig2b-articulation-overlap

> "several vertices in the midportion of the central sulcus were commonly activated during articulation in 19 of 20 subjects"
''')
code("claim:fig2b-articulation-overlap",'''
for k in SRC: print(f"{k:10s} highest count in the central sulcus:", {h: top(cmap("articulation", h, k), h, CS[h]) for h in "LR"})
''')
res("fig2b-articulation-overlap")
md('''
### fig2b-vocalization-count-map

> "The group count map for vocalization showed separate dorsal and ventral regions robustly activated across the group. ... there was greater variability ... and the areas activated in individuals were smaller than for the main contrast for articulation."
''')
code("claim:fig2b-vocalization-count-map",'''
for k in SRC:
    for h in "LR": print(f"{k:10s} {h} vocalization {regions_of('vocalization', h, k)} | highest count in the strip: vocalization {top(cmap('vocalization', h, k), h, ST[h])[0]}, articulation {top(cmap('articulation', h, k), h, ST[h])[0]}")
w = AREA.pivot_table(index=["hrf", "h", "s"], columns="contrast", values="mm2"); print("\\nArea above the individual threshold in the strip, native surface, mm2:"); print(w.groupby(level=[0, 1]).agg(["median", "min", "max"]).round(0).to_string()); print("subjects with the smaller area for vocalization:", (w.vocalization < w.articulation).groupby(level=[0, 1]).sum().to_dict())
''')
res("fig2b-vocalization-count-map")
md('''
### fig3b-tongue-lip-overlap

> "maximum overlap was achieved for all 20 subjects ... Complete overlap of activated vertices was not achieved for the lip condition ... (maximum ... 15 subjects)"
''')
code("claim:fig3b-tongue-lip-overlap",'''
for k in SRC: print(f"{k:10s}", {c: {h: top(cmap(c, h, k), h, CS[h]) for h in "LR"} for c in ("tongue", "lip")})
''')
res("fig3b-tongue-lip-overlap")
md('''
### fig3b-vowel-count-map

> "the count maps ... show the dorsal and ventral representations activated by vowel production to be clearly separate. ... The highest overlap was achieved in the right dorsal larynx representation in 11 subjects."
''')
code("claim:fig3b-vowel-count-map",'''
for k in SRC: print(f"{k:10s}", {h: (regions_of("vowel", h, k), "strip maximum", top(cmap("vowel", h, k), h, ST[h])) for h in "LR"})
''')
res("fig3b-vowel-count-map")
md('''
## Individual activation maxima

The authors' peak patches, the hand-drawn ventral ROIs and the dorsal mask are deposited, so reading O4 (a) applies.

### fig4a-ventral-larynx-variable

> "the location of the peaks for the different movement types is highly consistent with similar inter-individual variability. For the ventral larynx representation, particularly in the left hemisphere, however, the location of the maxima appears to be more variable."

The subjects' registration spheres are not deposited. Reading (a) uses the pairwise geodesic distances between subjects' maxima that the
authors deposited for the FreeSurfer registration (`peak_distances.csv`), with the subject nearest all others as the central vertex. A
variant places the peaks on the average surface through MNI space. Reading (b) is the distance to the centroid in MNI space.
''')
code("claim:fig4a-ventral-larynx-variable",'''
pdist = L.csv("derivatives/group/anat/sulci/peak_distances.csv"); rows = []; pk = []
for s in SUBS:
    for h in "LR":
        for a in L.gii(f"derivatives/sub-{s:02d}/func/sub-{s:02d}_peaks_{h}.func.gii").darrays: pk.append((s, h, a.meta["Name"], *AN[s]["surf"][h][4][a.data > 0].mean(0)))
pk = pd.DataFrame(pk, columns=["s", "h", "roi", "x", "y", "z"]); GRF = {h: L.graph(A[h]["v"], A[h]["f"]) for h in "LR"}
for (h, roi), q in pk.groupby(["h", "roi"]):
    d = pdist[(pdist.hemi == h) & (pdist.ROI == roi) & (pdist.registration_type == "FS")]; names = sorted(set(d.subject1) | set(d.subject2)); M = pd.DataFrame(0., names, names)
    for a, b, x in zip(d.subject1, d.subject2, d.distance): M.loc[a, b] = M.loc[b, a] = x
    P = q[["x", "y", "z"]].values; g = L.geo(GRF[h], L.cKDTree(A[h]["v"]).query(P)[1])
    rows.append(dict(h=h, roi=roi, n=len(names), a_geodesic_to_central=M.sum().min()/len(names), mean_pairwise=d.distance.mean(), variant_average_surface=g.mean(0).min(), b_to_MNI_centroid=np.linalg.norm(P - P.mean(0), axis=1).mean(), centroid=P.mean(0).round(0).astype(int).tolist()))
SP = pd.DataFrame(rows); print(SP.round(1).to_string(index=False)); cols = [c for c in SP if c[0] in "amvb" and c != "h"]
for c in cols: o = SP.sort_values(c, ascending=False); print(f"{c:26s} largest: {o.h.iloc[0]} {o.roi.iloc[0]} {o[c].iloc[0]:.2f}, then {o.h.iloc[1]} {o.roi.iloc[1]} {o[c].iloc[1]:.2f} | largest within the right hemisphere: {o[o.h == 'R'].roi.iloc[0]}")
''')
res("fig4a-ventral-larynx-variable")
md('''
### maxima-below-threshold

> "for some subjects this local maximum did not achieve the corrected voxel-wise significance threshold"

Maxima are taken from this entry's individual z maps, in the authors' ROIs.
''')
code("claim:maxima-below-threshold",'''
MAX["below"] = MAX.z <= MAX.thr; b = MAX[MAX.roi.isin(LAR)].groupby(["sulcus", "hrf", "h", "roi"], sort=False).below.sum().unstack()[LAR]; print("Subjects whose maximum is below their corrected threshold (paper: left dorsal 6, ventral 5; right dorsal 5, ventral 4; lip and tongue none):"); print(b.to_string())
print("\\nCorrected thresholds: z", round(MAX.thr.min(), 2), "to", round(MAX.thr.max(), 2)); near5 = MAX[(MAX.sulcus == "authors' sulcal labels") & MAX.roi.str.contains("larynx")]; print("Larynx maxima within 0.5 of the threshold:", (abs(near5.z - near5.thr) < .5).groupby([near5.hrf, near5.h, near5.roi]).sum().to_dict())
q = MAX.dropna(subset=["z_dep"]); print("\\nThe same count at the deposited peak patches:"); print((q.z_dep <= q.thr).groupby([q.hrf, q.h, q.roi]).sum().unstack()[LAR].to_string())
''')
res("maxima-below-threshold")
md('''
### reliability-across-tasks

> "Reliability was high with a median distance across subjects of < 10 mm for the three ROIs in both hemispheres."

The central sulcus ROI is the authors' own sulcal label, or the Destrieux label carried over from the average surface. A variant starts from the deposited task 1 maximum.
''')
code("claim:reliability-across-tasks",'''
w = REL.groupby(["sulcus", "hrf", "roi", "h"], sort=False).d.median().unstack([2, 3]).round(1); w["medians below 10 mm"] = (w < 10).sum(1).astype(str) + " of " + w.notna().sum(1).astype(str); print("Median geodesic distance between the tasks' maxima, mm:"); print(w.to_string())
m = REL[(REL.sulcus == "authors' sulcal labels") & (REL.hrf == "gamma")]; print("\\nSubjects below 10 mm (gamma, authors' labels):", (m.d < 10).groupby([m.roi, m.h]).sum().to_dict()); print("Range:", m.groupby(["roi", "h"]).d.agg(["min", "max"]).round(1).to_dict("index"))
''')
res("reliability-across-tasks")
md('''
## Surface maps of microstructure

### fig4c-myelin-maps

> "In all four maps, the central sulcus as well as precentral and postcentral gyrus is characteristically high in myelin"
''')
code("claim:fig4c-myelin-maps",'''
GM = {m: {h: L.gii(p.format(h)).darrays[0].data for h in "LR"} for m, p in L.MAPS.items()}; THREE = ["S-central", "G-precentral", "G-postcentral"]; rows = []
for h in "LR":
    lab = A[h]["lab164"]; ctx = ~np.isin(lab, ["Unknown", ""]); three = np.isin(lab, THREE)
    for m in list(GM)[:4]:
        x = GM[m][h]; r = x[ctx & ~three].mean(); rows.append(dict(h=h, map=m, three_regions=x[three].mean(), rest=r, **{l: x[lab == l].mean() for l in THREE}, reading_a=x[three].mean() > r, reading_b=all(x[lab == l].mean() > r for l in THREE)))
    print(h, "correlations between the maps over cortex:"); print(pd.DataFrame({m: GM[m][h][ctx] for m in GM}).corr().round(2).to_string())
print(pd.DataFrame(rows).round(3).to_string(index=False))
''')
res("fig4c-myelin-maps")
md('''
### fig4c-boundary-more-ventral-right

> "this boundary is consistently more ventrally located in the right compared with the left hemisphere. ... The same hemispheric difference can be observed with the somatomotor boundary being located further ventrally in the right hemisphere."

The profile of each map runs along MNI z in 2 mm steps, over the strip and the opercular cortex below it, between the anterior and posterior
limits of the subcentral region. (a) is the steepest gradient between z = 0 and 32; (b) the lowest step of the strip still above the value halfway
between its interior (z above 30) and the cortex below (z 0 to 6). For thickness the strip is thinner than the cortex below, so the signs reverse, and the precentral gyrus is
left out.
''')
code("claim:fig4c-boundary-more-ventral-right",'''
from scipy.ndimage import gaussian_filter1d
def boundary(m, h, step=2., smooth=1.):
    a = A[h]; x = GM[m][h][a["to32"]]; v = a["v"]; lab = a["lab"]; y0, y1 = np.percentile(v[lab == "G-and-S-subcentral"][:, 1], [2.5, 97.5]); strip = [l for l in L.STRIP if m != "thickness" or l != "G-precentral"]
    k = np.isin(lab, strip + ["Lat-Fis-post", "S-circular-insula-sup"]) & (v[:, 1] >= y0) & (v[:, 1] <= y1) & (np.abs(v[:, 0]) > 35); lo = np.arange(0, 50, step); c = lo + step/2; n = [(k & (v[:, 2] >= l) & (v[:, 2] < l + step)).sum() for l in lo]
    p = np.array([x[k & (v[:, 2] >= l) & (v[:, 2] < l + step)].mean() if q > 2 else np.nan for l, q in zip(lo, n)]); ok = ~np.isnan(p); s = gaussian_filter1d(np.interp(c, c[ok], p[ok]), smooth)*(-1 if m == "thickness" else 1); g = np.gradient(s, step)
    j = np.argmax(np.where(c < 32, g, -9)); half = (s[c > 30].mean() + s[c < 6].mean())/2; q = len(c) - 1
    while q > 0 and s[q-1] > half: q -= 1
    return c[j], c[q]
for st, sm in ((2., 1.), (2., 2.), (3., 1.)):
    t = pd.DataFrame([dict(map=m, **{f"({r}) {h}": boundary(m, h, st, sm)[i] for i, r in enumerate("ab") for h in "LR"}) for m in GM]); t["a: right lower"] = t["(a) R"] < t["(a) L"]; t["b: right lower"] = t["(b) R"] < t["(b) L"]
    print(f"step {st} mm, smoothing {sm} steps" + (" (main)" if (st, sm) == (2., 1.) else " (variant)")); print(t.to_string(index=False)); print("maps with the right boundary lower: (a)", int(t["a: right lower"].sum()), "(b)", int(t["b: right lower"].sum()), "of 5\\n")
''')
res("fig4c-boundary-more-ventral-right")
md('''
### fig4b-thickness-pattern

> "a prominent strip of low values (i.e., thinner cortex) can be observed at the posterior bank of the central sulcus ... Cortical thickness values are high ... in the anterior bank of the central sulcus and in the precentral gyrus"
''')
code("claim:fig4b-thickness-pattern",'''
for h in "LR":
    ar = L.areas(h); t = GM["thickness"][h]; pre = A[h]["lab164"] == "G-precentral"; print(h, dict(posterior_3a_3b=round(float(t[np.isin(ar, [0, 1])].mean()), 2), anterior_4a_4p=round(float(t[np.isin(ar, [2, 3])].mean()), 2), precentral_gyrus=round(float(t[pre].mean()), 2)), "mm | by area", {n: round(float(t[ar == i].mean()), 2) for i, n in enumerate(("3a", "3b", "4a", "4p"))})
''')
res("fig4b-thickness-pattern")
md('''
## Microstructure at the activation maxima

Values are the means of the deposited native maps within the deposited peak patches (M7), z-scored within each map over subjects, hemispheres and
ROIs, the hand included, as the code does. The excluded subject is the one identified above. The model is the code's (M8), fitted here by REML with Satterthwaite degrees
of freedom. The authors' own deposited z-scores go through the same model as a second source.
''')
code(None,'''
def values(drop=OUT, clean=False, col="value", hand=True):
    x = V[~V.s.isin(drop)].copy(); x["v"] = x[col]
    if clean:
        bad = set(map(tuple, x[(x["map"] == "thickness") & (x["value"] < 2)][["s", "h", "roi"]].values)); x = x[[tuple(k) not in bad for k in x[["s", "h", "roi"]].values]]
    if not hand: x = x[x.roi != "hand"]
    x["zs"] = x.groupby("map").v.transform(lambda q: (q - q.mean())/q.std(ddof=0)); return x
def mpm(x): return x[x.roi.isin(LAR) & x["map"].isin(MPM)]
def fit(x, y="zs", f=("roi", "h", "map")): return L.LMM(x, y, list(f), "s")
csv_main = csv[csv.roi.isin(LAR)].rename(columns={"value": "zs"}); g2 = L.csv_values("derivatives/group/mpm/mpm_ROIs_zvals_gr_2.csv"); g2["s"] = [ORDER[p] for p in g2.pos]; csv_clean = g2[g2.roi.isin(LAR)].rename(columns={"value": "zs"})
FULL = {"this entry": fit(mpm(values())), "authors' z-scores": fit(csv_main), "variant: value at the central vertex": fit(mpm(values(col="centre"))), "variant: hand left out of the z-scores": fit(mpm(values(hand=False))), "variant: sub-19 dropped instead": fit(mpm(values([19])))}
CLEAN = {"this entry": fit(mpm(values(clean=True))), "authors' z-scores": fit(csv_clean), "variant: value at the central vertex": fit(mpm(values(clean=True, col="centre"))), "variant: hand left out of the z-scores": fit(mpm(values(clean=True, hand=False))), "variant: sub-19 dropped instead": fit(mpm(values([19], clean=True)))}
def term(M, t): print(pd.DataFrame({k: m.anova().loc[t] for k, m in M.items()}).T.assign(rows=[m.n for m in M.values()]).to_string(float_format=lambda v: f"{v:.4g}"))
def side(M): print({k: round(m.emm(h="R") - m.emm(h="L"), 3) for k, m in M.items()})
''')
md('''
### fig5a-ventral-larynx-lower-myelin

> "The significant effect of ROI reflects that values for the ventral larynx are lower than in the other ROIs (post hoc pair-wise t -tests with Tukey adjustment, P < 0.001)" (F(3, 600) = 60.69)
''')
code("claim:fig5a-ventral-larynx-lower-myelin",'''
term(FULL, "roi")
for k in ("this entry", "authors' z-scores"): p = FULL[k].pairs("roi"); print("\\n", k); print(p[p.b == "ventral_larynx"].round(5).to_string(index=False))
print("\\nEvery variant, largest adjusted p of the three pairs with the ventral larynx:", {k: float(m.pairs("roi").query("b == 'ventral_larynx'")["p (Tukey)"].max()) for k, m in FULL.items()}); print("Random intercept variance:", {k: round(float(m.th[1]), 3) for k, m in FULL.items()})
''')
res("fig5a-ventral-larynx-lower-myelin")
md('''
### fig5a-dorsal-larynx-like-articulators

> "the values for dorsal larynx representation, lip, and tongue were not significantly different"
''')
code("claim:fig5a-dorsal-larynx-like-articulators",'''
for k, m in FULL.items(): p = m.pairs("roi"); print(k); print(p[p.b != "ventral_larynx"].round(4).to_string(index=False))
''')
res("fig5a-dorsal-larynx-like-articulators")
md('''
### fig5a-right-hemisphere-higher

> "The main effect of hemisphere reflects higher values in the right hemisphere ( P < 0.001)." (F(1, 600) = 43.54)
''')
code("claim:fig5a-right-hemisphere-higher",'''
term(FULL, "h"); print("Right minus left, estimated means (z):", end=" "); side(FULL)
x = mpm(values()); print("By map:", x.groupby(["map", "h"]).zs.mean().unstack().round(2).to_dict("index"))
''')
res("fig5a-right-hemisphere-higher")
md('''
### fig5a-roi-hemisphere-interaction

> "The interaction between ROI and hemisphere was significant ( F (3, 600) = 3.93, P = 0.009), indicating that the difference between the ventral larynx representation and the other motor representations was greater on the right hemisphere than on the left."
''')
code("claim:fig5a-roi-hemisphere-interaction",'''
def gap(m): return {h: round(np.mean([m.emm(roi=r, h=h) for r in LAR[:3]]) - m.emm(roi="ventral_larynx", h=h), 2) for h in "LR"}
term(FULL, "roi:h"); print("Mean of the other three ROIs minus the ventral larynx:", {k: gap(m) for k, m in FULL.items()})
''')
res("fig5a-roi-hemisphere-interaction")
md('''
### fig5b-thickness-variability

> "Cortical thickness values show a high inter-individual variability for hand, dorsal larynx, tongue, and lip ROIs ... Variability in the right hemisphere is lower"
''')
code("claim:fig5b-thickness-variability",'''
t = values(); t = t[t["map"] == "thickness"]; sd = t.groupby(["roi", "h"]).v.agg(["std", "mean", "min", "max", lambda q: (q < 2).sum()]).rename(columns={"<lambda_0>": "below 2 mm"}); print(sd.round(2).to_string())
w = t[t.roi.isin(LAR[:3])]; print("Three ROIs taken together: SD", w.groupby("h").v.std().round(3).to_dict(), "| pooled within ROI", {h: round(float(np.sqrt(np.mean([sd.loc[(r, h), "std"]**2 for r in LAR[:3]]))), 3) for h in "LR"})
''')
res("fig5b-thickness-variability")
md('''
### fig5b-ventral-larynx-thinner

> "the comparison of cortical thickness values shows a marginally nonsignificant effect of ROI ( F (3,120) = 2.53, P < 0.061) ... driven by the ventral larynx representation having lower cortical thickness values compared to the other ROIs ( P < 0.068)"
''')
code("claim:fig5b-ventral-larynx-thinner",'''
def thick(drop=OUT): x = values(drop); x = x[(x["map"] == "thickness") & x.roi.isin(LAR) & (x["value"] > 2)]; return fit(x, "v", ("roi", "h"))
TH = {"this entry": thick(), "variant: sub-19 dropped instead": thick([19]), "variant: all 20 subjects": thick([])}
c = L.csv_values("derivatives/group/mpm/thickness_ROIs_gr_2.csv"); print("Maxima kept per ROI:", values()[lambda x: (x["map"] == "thickness") & (x["value"] > 2) & x.roi.isin(LAR)].groupby("roi").size().to_dict(), "| rows of the authors' table:", c[c.roi.isin(LAR)].groupby("roi").size().to_dict())
term(TH, "roi"); print(TH["this entry"].pairs("roi").round(4).to_string(index=False)); print("Estimated means, mm:", {r: round(TH["this entry"].emm(roi=r), 3) for r in LAR})
''')
res("fig5b-ventral-larynx-thinner")
md("### fig5b-thickness-no-hemisphere-effect\n\n> \"but not of hemisphere ( F (1, 120) < 1)\"")
code("claim:fig5b-thickness-no-hemisphere-effect",'''
term(TH, "h"); print("Right minus left, mm:", end=" "); side(TH)
''')
res("fig5b-thickness-no-hemisphere-effect")
md('''
### clean-ventral-larynx-lower-myelin

> "The significant main effects of ROI ( F (3,480) = 73.62, P < 0.001) and hemisphere ( F (1,480) = 20.81, P < 0.001) were stronger than reported above. As reported above, the main effect of ROI is due to decreased values in the ventral larynx representation"
''')
code("claim:clean-ventral-larynx-lower-myelin",'''
term(CLEAN, "roi"); print("F before exclusion:", {k: round(m.anova().F["roi"], 2) for k, m in FULL.items()})
for k in ("this entry", "authors' z-scores"): print(k); print(CLEAN[k].pairs("roi").round(4).to_string(index=False))
''')
res("clean-ventral-larynx-lower-myelin")
md("### clean-right-hemisphere-higher\n\n> \"the hemispheric effect due to increased values in the right hemisphere\" (F(1, 480) = 20.81)")
code("claim:clean-right-hemisphere-higher",'''
term(CLEAN, "h"); print("Right minus left, estimated means (z):", end=" "); side(CLEAN)
''')
res("clean-right-hemisphere-higher")
md("### clean-no-interaction\n\n> \"The interaction effect of ROI and hemisphere ( F (3, 480) = 2.26, P = 0.08) was no longer significant\"")
code("claim:clean-no-interaction",'''
term(CLEAN, "roi:h"); print("Mean of the other three ROIs minus the ventral larynx:", {k: gap(m) for k, m in CLEAN.items()})
''')
res("clean-no-interaction")
md('''
### fig5c-ventral-larynx-most-dissimilar

> "The dissimilarity matrix reflects the effect of the ventral larynx representation being most dissimilar from the other motor representations"
''')
code("claim:fig5c-ventral-larynx-most-dissimilar",'''
x = values(clean=True); w = x[x["map"].isin(MPM)].pivot_table(index=["s", "h", "roi"], columns="map", values="value")[MPM]
def rdm(maps, rois):
    K = np.full((2, len(rois), len(rois), 21), np.nan)
    for i, h in enumerate("LR"):
        for a, r in enumerate(rois):
            for b, q in enumerate(rois):
                for s in SUBS:
                    if (s, h, r) in w.index and (s, h, q) in w.index and a != b: K[i, a, b, s] = np.abs(w.loc[(s, h, r), maps] - w.loc[(s, h, q), maps]).sum()
    return pd.DataFrame(np.nanmean(np.nanmean(K, 3), 0), rois, rois)
for name, maps, rois in (("with the hand", MPM, ["hand"] + LAR), ("without the hand", MPM, LAR), ("variant: R2* left out", MPM[:3], LAR)):
    D = rdm(maps, rois); print(name); print(D.round(3).to_string()); print("  (a) mean distance to the others:", D.mean().round(3).to_dict(), "| (b) most distant from each other ROI:", {r: D[r].idxmax() for r in rois if r != "ventral_larynx"})
print("Share of the distance that comes from each map:", (sum(np.abs(w.loc[(s, h, "dorsal_larynx")] - w.loc[(s, h, "ventral_larynx")]) for s in SUBS for h in "LR" if (s, h, "dorsal_larynx") in w.index and (s, h, "ventral_larynx") in w.index).pipe(lambda q: q/q.sum())).round(3).to_dict())
''')
res("fig5c-ventral-larynx-most-dissimilar")
md('''
### lda-larynx-accuracy

> "The mean performance accuracy of the classifier is 0.94 (while 0.5 indicates chance level performance)."
''')
code("claim:lda-larynx-accuracy",'''
import zlib
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA
from sklearn.model_selection import StratifiedKFold, LeaveOneGroupOut, cross_val_score
SEED = zlib.crc32(b"eichert-2020/lda-larynx-accuracy")
def lda(x):
    w = x[x.roi.isin(["dorsal_larynx", "ventral_larynx"]) & x["map"].isin(MPM)].pivot_table(index=["s", "h", "roi"], columns="map", values="zs")[MPM].dropna().reset_index(); y = (w.roi == "ventral_larynx").astype(int).values; X = w[MPM].values; f = LDA(solver="svd").fit(X, y)
    loo = np.concatenate([LDA(solver="svd").fit(X[a], y[a]).predict(X[b]) == y[b] for a, b in LeaveOneGroupOut().split(X, y, w.s)]); cv = [cross_val_score(LDA(solver="svd"), X, y, cv=StratifiedKFold(5, shuffle=True, random_state=(SEED + k) % 2**32)).mean() for k in (0, 1000, 2000, 3000, 4000)]
    side = {h: round(float(LDA(solver="svd").fit(X[(w.h == h).values], y[(w.h == h).values]).score(X[(w.h == h).values], y[(w.h == h).values])), 3) for h in "LR"}
    return f, dict(n=len(y), ventral=int(y.sum()), a_fitted=f.score(X, y), b_leave_subject_out=loo.mean(), c_5fold=cv[0], c_five_seeds=f"{min(cv):.3f} to {max(cv):.3f}", majority=max(y.mean(), 1 - y.mean()), one_model_per_hemisphere=side)
FITS = {"this entry": lda(values(clean=True)), "authors' z-scores": lda(csv_clean), "variant: value at the central vertex": lda(values(clean=True, col="centre")), "variant: no exclusion": lda(values()), "variant: sub-19 dropped instead": lda(values([19], clean=True))}
print(pd.DataFrame({k: v[1] for k, v in FITS.items()}).T.to_string(float_format=lambda v: f"{v:.4f}")); print("Tolerance: 0.846 to 1")
''')
res("lda-larynx-accuracy")
md('''
### lda-larynx-weights

> "The formula indicates that MPMMT and MPMR1 are the most informative measures to discriminate the two larynx representations (largest weighting)." (weights -0.28 T1w/T2w, -2.82 MT, -3.03 R1, -0.47 R2*)
''')
code("claim:lda-larynx-weights",'''
W = pd.DataFrame({k: dict(zip(MPM, v[0].coef_[0])) | {"intercept": v[0].intercept_[0]} for k, v in FITS.items()}).T; W["order by size"] = [" > ".join(r[MPM].astype(float).abs().sort_values(ascending=False).index) for _, r in W.iterrows()]; print(W.to_string(float_format=lambda v: f"{v:.3f}"))
x = values(clean=True); w = x[x.roi.isin(["dorsal_larynx", "ventral_larynx"]) & x["map"].isin(MPM)].pivot_table(index=["s", "h", "roi"], columns="map", values="zs")[MPM]; print("\\nCorrelations between the measures at the larynx maxima:"); print(w.corr().round(2).to_string())
rng = [np.delete(np.arange(19), i) for i in range(19)]; subs = sorted(x.s.unique()); lead = pd.Series([" > ".join(pd.Series(lda(x[x.s != s])[0].coef_[0], MPM).abs().sort_values(ascending=False).index[:2]) for s in subs]).value_counts(); print("\\nTwo largest weights when each subject is left out in turn:", lead.to_dict())
''')
res("lda-larynx-weights")
md("@SUMMARY@")
code(None,'print(f"notebook runtime {(time.time()-started)/60:.0f} min")')
E
cat > dev.py <<'E'
import sys,os,pickle,io,contextlib,traceback
sys.path.insert(0,"entries/eichert-2020")
os.environ["MPLBACKEND"]="Agg"
import larynx as L
W=os.environ["TMPDIR"]+"/w/"
def pool_all(subs,m,b,**k):
    AN={s:pickle.load(open(W+f"c/a{s}.pkl","rb")) for s in subs}; R={(s,t):pickle.load(open(W+f"c/r{s}{t}.pkl","rb")) for s in subs for t in("ArtVoc","Factorial")}
    for r in R.values(): r.setdefault("shift",{x:float(-abs(x)) for x in(-20,-10,-5,0,5,10)}); r.setdefault("sign",(-.2,-.1)); r.setdefault("order",(1.,.5))
    return AN,R
L.pool_all=pool_all
exec(open("cells.py").read())
if __name__=="__main__":
    ns={"__name__":"nb"}; import time
    for i,(k,t,s) in enumerate(C):
        if k!="code": continue
        t0=time.time(); print(f"\n######## {i} {t}",flush=True)
        try: exec(compile(s,f"cell{i}","exec"),ns)
        except Exception: traceback.print_exc(file=sys.stdout)
        if time.time()-t0>15: print("   took",round(time.time()-t0))
E
. ../v/bin/activate; python dev.py > dev.log 2>&1; grep -n "Traceback\|Error\|took" dev.log; wc dev.log; date -u
```

```
8:   took 124
300:   took 38
  946  8389 73774 dev.log
Thu Dec 31 07:34:45 UTC 2026
Shell cwd was reset to
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
The user's single request (verbatim essentials):
- "You are the author of a reproduction attempt in the reproduction registry... Follow docs/protocol.md exactly; it is the whole method... do not read docs/pilot-notes.md or other attempts" (only entries/fouke-2025, claims/fouke-2025.yaml, attempts/fouke-2025-01.yaml as format examples).
- Target: paper doi:10.1093/cercor/bhaa182 (Eichert et al. 2020), dataset OPENNEURO:ds002634, pinned snapshot **3.0.0**, DOI 10.18112/openneuro.ds002634.v3.0.0. Claims file `claims/eichert-2020.yaml` binds: "do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6)".
- Read files anonymously via OpenNeuro GraphQL listing and `urls[0]`, into memory. "Do not download files to disk, and do not read the bucket's unversioned keys". "Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. **Do not commit or push: the workflow commits your changes.**"
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol version from docs/protocol.md = **pilot-20**; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52914564455". Date **2026-12-31**.
- Prose rules: "no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)."
- Ambiguity: make a reasonable choice and record it; never choose a claim's method silently; where the paper leaves it open follow step 1.6 (run every reading, adopt best-supported as stated assumption (`assumed: true` + deviation) or block; add `methods_unavailable` finding asking the paper's authors). "Ask a reader only when you believe the claims file misreads the paper."
- Final message = report with: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions made, questions for the paper's authors, questions to a reader if any; (3) every point where the protocol was unclear, wrong or missing something, numbered, each with what I did; (4) runtime and anything that failed. Be concise.
- "Run every command in the foreground and wait for it to finish". Time long commands on a subset first.
- Time: run started 06:17 UTC, hard stop 11:17 UTC; **at 10:32 UTC stop analysing and finish** (record untested claims as blocked, `too_large` if computation stopped it, write the record, run the checks). Check with `date -u`. Last clock seen: 07:28 UTC.
- System/harness constraints: use they/them for people of unstated pronouns; keep user/project details out of outside requests; default sandbox, use `$TMPDIR` (=/tmp/claude-1001) for temp files; never stage/commit/delete sandbox placeholder files; don't `dangerouslyDisableSandbox` unless a sandbox failure is evident. Untrusted downloads: treat as data (pickles only through the whitelisted unpickler). A repeated system note asks that slow commands be made to finish sooner, by splitting independent parts and running them in parallel within one call, without dropping checks or overloading the machine; another asks to keep the user updated with brief texts.

## 2. Key Technical Concepts
FEAT-equivalent pipeline in Python (own rigid moco, fieldmap unwarp, 5 mm smoothing, 90 s high-pass, FILM-style prewhitening, GRF thresholds, FLAME 1), MI linear registration + ANTs SyNOnly, boundary-based registration (BBR) to deposited surfaces, Destrieux atlas on fs_LR via TemplateFlow, geodesic distances, lmerTest-like REML/Satterthwaite/Tukey model, LDA. Entry = `entries/eichert-2020/` (entry.yaml, requirements.in, lock, larynx.py helper, notebook, README.md) + `attempts/eichert-2020-01.yaml`.

Protocol points to remember: notebook order = header (paper, dataset, version and why, text read, claims table; file ids) → `sanity`-tagged data check → one section per tested claim with cell tag `claim:<id>`, quoting the claim, ending in "**Result: ...**" → Summary table (heading "## Summary"). Finding cells tagged `finding-<short-name>` (short, self-contained). Commit notebook without outputs. Notebook under 60 min; ≤4 CPU/16 GB. No embedded arrays >200 numbers, no local paths, helper/notebook must name dataset id and version. If any outcome not/partially reproduced, README.md and notebook summary carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." Seeds: `zlib.crc32(b"eichert-2020/<claim id>")`, plus +1000,+2000,+3000,+4000 for random results. entry.yaml `related`: `openneuro:ds002634/3.0.0` uses_data, `doi:10.1093/cercor/bhaa182` reproduces. Attempt schema_version 3 (fields: id, datasets [archive openneuro, id ds002634, version 3.0.0, doi, relation primary], paper, date, entry, provenance, inputs [what/source], outcomes [claim,outcome,blocked_by,notes,notebook,output,measured,deviations,assumed], findings [kind, about, statement?, severity, notebook, output — check attempt.schema.json for exact finding fields]); see attempts/fouke-2025-01.yaml for style; entry.yaml format as fouke (schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks path/title/runtime_minutes, helpers, related). Finding severities critical/major/minor per protocol table; critical/major need notebook+output cell.

## 3. Files and Code Sections
**Created (all mine; nothing pre-existing in the repo was modified):**
- `entries/eichert-2020/larynx.py` (helper module; only file in the entry so far). Contents: docstring with parameter sources; `files/get/gii/nii(n,ras=False)/tsv/csv/geturl`; template() (MNI152NLin6Asym res-02 T1w & brain mask by S3 versionId); `rigid, affine12, mi_reg, aff_file, anat, normals, samp, apply, pts, to_ants`; `stream, moco, coords, hrf, hpmat, CON, design, film, resels, zthr, fieldmap`; `epi_reg(ref,A,hz,sign,an)`→(U,B,(c0,cost,x,..)); `fit_r2` (clock check with shifted onsets); `process_run` (returns shift/order/sign checks, P, outliers, refrms, bbr, A, B, mask, surf, and per HRF kind "gamma"/"dgamma": cons, R, fwhm, thr, dof, mni [cope,var], mni_ok, z); `_init,_anat,_run,mni_grid,pool_all(subs,m,b,workers=4)` (drops T afterwards); `flame1(n=28), group_z(R,task,con,kind,b,subs)`; atlas: `_V` versionIds, `tf/tfg/tfn, STRIP=("G-precentral","G-postcentral","S-central","G-and-S-subcentral"), atlas(b), region, clusters, local_maxima, peak (O2 a), nearest_max (O2 b), cl_at`; stats: `LMM(d,y,facs,group)` with `.anova() .pairs(f) .emm(**at) .singular .n .th`; surface: `edges, graph, geo, comps, zvol, zsurf, ribbon_vox, vox2surf, maxima, to_native`; `individual, pool_individual(AN,R,At)`→[rows, rel, areas, counts]; `breathing_pickle (safe unpickler), biopac(s), patches(s), csv_values(n), areas(h) (BA 3a/3b/4a/4p from GitHub release mne-data fsaverage-1.1 fsaverage-root.zip), MAPS`.
  Contrast names: ArtVoc tongue, lip, vowel, tongue_rest, lip_rest, vowel_rest, breathe_rest; Factorial articulation, vocalization, overt_rest, mouthing_rest, vowelF_rest, covert_rest.
  Known detail: in `anat`, `r1=dict(fwdtransforms=[aff_file(M1)])` is set after registration (used for the BBR start); some functions (e.g. epi_reg) had leftover ANTs variables removed; new `epi_reg` with `mi_reg` from identity header start has NOT yet been run on a full run since the edit.
- Dev scratch in `/tmp/claude-1001/w/` (venv `v/`, scripts g.py, cg.py, rest.py, cnt.py, ind.py/ind2.py, st0.py/st.py, cs.py, mt.py, ld.py, sm.py, f4.py, bd.py, sf.py, ba.py, brs.py, br2.py, batch.py, t2.py, t3.py; authors' code in `code/`). Cache `c/a{s}.pkl` and `c/r{s}{task}.pkl` = 20 anatomies + 40 runs from the OLD (non-deterministic ANTs-linear) helper; `n{1,3,7,16}a.pkl` = new-anat outputs; G.pkl (group maps), D.pkl (deposited maps), A.pkl (atlas), ind.pkl, mp.pkl, pk.pkl, br.pkl. `batch.py anat|run i j` runs batches and skips existing cache files (delete/redirect the cache dir to recompute with the new helper).
  Venv packages used: numpy scipy pandas nibabel requests fsspec aiohttp matplotlib antspyx(0.6.3) scikit-image scikit-learn (nilearn, statsmodels installed but not needed) → requirements.in should list numpy scipy pandas nibabel requests fsspec aiohttp matplotlib antspyx scikit-image scikit-learn (Python 3.12 used; the lock tool sets python).

**Read:** docs/protocol.md, docs/design.md, README.md (partly), docs/archives/openneuro.md, claims file, paper text and supplement, fouke-2025 entry/attempt, tools/entry.py header, attempt schema, authors' code at git.fmrib.ox.ac.uk/neichert/project_larynx commit 844974f (func_ROIs.sh, func_task_surf.sh, func_dist_reliability.py, func_plot_MPM_values.py, mpm_stats.r, beh_breathing.py, MPM_process_maps.sh).

## 4. Errors and fixes
- `requests` missing → venv. Background `nohup` job died when its call ended → run in foreground batches.
- `F` name leftover in stream; `surf` tuple grew to 5 (use `[:4]`) → fixed.
- Deposited group maps stored LAS → `nii(...,ras=True)` for those.
- nitrc Destrieux volume served HTML → atlas built from fs_LR surface labels (nearest vertex ≤6 mm). OSF fsaverage zip range-reads failed → GitHub release fsaverage-1.1 (works with fsspec range reads).
- ANTs linear stages (sampled Mattes) not repeatable even with a seed or dense sampling → replaced by own deterministic `mi_reg` + SyNOnly; verified repeat difference 0.0 for sub-01 (two separate processes) for anatomy. Then the last affine step was moved to the N4 brain; repeatability of this last version and of full runs not yet re-verified.
- LDA print bug (float.round) fixed.

## 5. Problem Solving: checks run and results (dev values, old-anatomy cache unless noted)
**Dataset facts:** 984 files, 30.8 GB; snapshots 1.0.0,1.0.1,2.0.0,2.0.1,2.1.0,3.0.0 (3.0.0 newest, the only one with peaks/ROIs/individual sulcal labels; individual task scans added 2.1.0). BOLD 625/775 volumes, TR 0.8, 2.4 mm; README says drop first 25 volumes and that sub-11's fieldmap applies only to ArtVoc. Events: 16/20 blocks as in the paper. No participants.tsv, no audio, no hand (Judgement) task BOLD/events, no raw MPM images/B1. Deposited: group z maps, count maps (32k), peak patches (hand, dorsal_larynx, tongue, lip, ventral_larynx), ventral ROIs, dorsal mask (z 31.2 to 50.4), sulcal labels, native T1vsT2/MT/R1/R2/thickness and midthickness surfaces (AC-PC rigid space), 164k averages, CSV value tables, peak_distances.csv.
**Checks:** sub-01 pipeline maxima 0.3 to 7 mm from deposited patches; over 20 subjects medians 2.6 to 7.8 mm. Unwarp sign −1 better than +1 (BBR −0.267 vs −0.220, sub-01) and visually. Individual thresholds z 4.96 to 5.10. From-raw group maps vs deposited r = 0.92 to 0.95, Dice ~0.7 (gamma slightly better or equal). Biopac traces equal the deposited pickles (r = 1.000, all 20; sub-12 has two 625-pulse trains, the last is the one used); deposited pickle holds only ArtVoc (16 blocks), Factorial missing. Sub-06 Factorial block order differs from the other 19; its own file is right (auditory t max 23.3 with own order vs 14.1 with the common order) while beh_breathing.py applies one fixed order to all. CSV tables (no subject column; ROIs include "precentral", no hand) match my patch means r = 0.99 with subject order [6,20,4,1,13,11,5,8,15,12,19,3,18,9,14,17,7,10,2]; the excluded MPM subject is **sub-16** in dataset numbering (code says 19); MPM maps of sub-16 are deposited unflagged. CSV has 759 rows (one missing: T1vsT2 tongue L).

**Decision rule announced to the user:** each claim is judged on the authors' deposited FEAT maps where they exist (exactly the paper's method), with the independent re-analysis from raw BOLD (both HRFs) shown beside it; where nothing is deposited, the re-analysis alone decides, with HRF "gamma" adopted as assumption (FEAT default, best match to deposited maps). O2 reading (b) (local maximum nearest printed coordinate) adopted as assumption where (a) and (b) differ.

**Prospective outcomes (37 claims; confirm on the final run):**
- audio-compliance: blocked data_missing. tables1-hand-peak: blocked data_missing (hand task not deposited; only hand patches).
- fig1c-four-breathing-cycles: reproduced (4 peaks in all 8 conditions).
- fig1c-breathing-shape: not_reproduced under the literal criterion. Steepest falls: tongue −.502, lip −.549, vowel −.567, breathe −.665 | overt −.487, mouthing −.474, vowel −.536, covert −.489; fall times 3.72, 3.55, 3.66, 3.12 | 3.58, 3.64, 3.66, 3.42 (localizer mean 3.51, covert fails). Vowel looks more gradual by eye; add amplitude-relative variant. sub-15 first Factorial vowel block dropped; each segment divided by max; sub-06 fixed-order variant.
- fig2a-vocalization-two-regions: reproduced (deposited clusters separate both hemispheres; raw gamma separate, dgamma connected on R); assumed (b).
- tables1-vocalization-peaks: (b) 4/4 within 5 mm → reproduced, assumed; (a) 3/4 (R dorsal max at (54,8,48)). Deposited (b): (-40,-14,38),(42,-12,38),(-58,-2,18),(58,-4,16).
- fig2a-vocalization-auditory: reproduced (deposited STG voxels L 589 to 600, R 958 to 1015).
- fig2a-articulation-midportion: reproduced (deposited exact (-50,-12,32),(54,-2,32)); raw (b) within 4 mm.
- fig2b-articulation-overlap: reproduced (19). fig2b-vocalization-count-map: reproduced (separate clusters both hemispheres; max 9/10 vs 19/16; median area gamma L 107 vs 607, R 155 vs 475 mm²).
- fig3a-lip-tongue-somatotopy: reproduced (lip z 40/36, tongue 28/30). tables1-lip-tongue-peaks: reproduced (deposited (-46,-12,40),(50,-8,36),(-50,-10,28),(56,-4,30)).
- fig3a-tongue-overlaps-articulation: reproduced (Dice .74/.73, maxima mutually inside).
- fig3a-vowel-regions: reproduced. fig3a-vowel-connected: reproduced (both hemispheres).
- tables1-vowel-peaks: partially_reproduced under (b) (3/4; L ventral nearest max (-52,-6,26)), (a) 1/4 → assumed.
- fig3b-tongue-lip-overlap: reproduced (20, 15). fig3b-vowel-count-map: reproduced (10 at (55,-4,44), R dorsal; separate clusters).
- figs1-breathing-dorsal-gyral (raw only): (a) fails (breathing z 2.46/3.12 <3.5; covert 4.73); (b) surface counts gamma: breathing max 7 tied over 13 vertices some within tolerance of (55,0,43), dgamma max 9 at (45,3,50); covert max 9. Need tie-break by group z (gamma group max (56,4,46), within tolerance): reproduced with assumption, or partial; decide after computing.
- figs1-vowel-gyral-is-breathing: partially_reproduced under (b) (gyral count 12→8 gamma, 11→5 dgamma; sulcal max at (45,-11,38)); (a) not (deposited 4.60 vs rest 4.18).
- figs2-sma-larynx: deposited vocalization (2,6,66) z 2.86, one cluster at z>2; vowel (0,4,64) 4.69 with 113-voxel cluster + a lone voxel (-6,-6,68) z 3.54; lip (-4,-2,58), tongue (-6,0,54). Literal criterion → partially_reproduced (raw gives one cluster in both HRFs → would be reproduced); note it.
- figs2-cerebellum-larynx: reproduced under (b) separate local maxima (deposited vocalization (-22,-60,-24),(-10,-64,-16); vowel (-24,-62,-24),(-10,-66,-16); lip/tongue z −20), not (a) separate clusters → assumed.
- fig4a-ventral-larynx-variable: (b) centroid distance L ventral 7.69 < L hand 7.88; R ventral largest in R; (a) use medoid distance from deposited FS-registered peak_distances.csv (mean pairwise L ventral 20.0 largest, L lip 19.1; compute medoid); my MNI-projected geodesic gave L lip 11.8 largest → likely partially_reproduced.
- maxima-below-threshold: reproduced (gamma L dorsal 7, L ventral 4, R dorsal 4, R ventral 3 vs 6,5,5,4; dgamma 8,6,5,4; hand not tested; lip/tongue 0 under gamma).
- reliability-across-tasks: gamma medians dorsal L 16.4 R 5.1, tongue L 8.3 R 6.8, ventral L 10.5 R 12.2 → 3/6 partial; Destrieux gamma 4/6 partial; dgamma 2/6 (Destrieux dgamma 5/6) → partially_reproduced, assumed.
- fig4c-myelin-maps: reproduced (all four maps, both hemispheres, both readings). fig4c-boundary-more-ventral-right: partially_reproduced ((a) 4/5 maps, (b) 2 to 3/5). fig4b-thickness-pattern: reproduced (3a/3b 2.08/1.96, 4a/4p 2.75/2.74, precentral 2.78/2.84).
- Fig 5 (sub-16 excluded, 608 rows): F ROI 53.44, hemi 37.92, ROI×hemi 5.28 (p .0014); on authors' CSV z: 60.61, 44.57, 3.91 (p .0088) vs paper 60.69, 43.54, 3.93. fig5a-ventral-larynx-lower-myelin reproduced; fig5a-dorsal-larynx-like-articulators **not_reproduced** (dorsal vs lip Tukey p .0006; authors' z .0008); fig5a-right-hemisphere-higher reproduced; fig5a-roi-hemisphere-interaction reproduced (check EMM gap larger on R).
- fig5b-thickness-variability: SDs still to compute (19 subjects, without sub-16). fig5b-ventral-larynx-thinner: reproduced (F 2.5345, p .0608, tongue-ventral p .0679, n=128; exact match to paper). fig5b-thickness-no-hemisphere-effect: reproduced (F .81, p .37).
- clean: F ROI 64.61 (> 53.44), ventral lower all p<.001 → clean-ventral-larynx-lower-myelin reproduced; hemi F 17.10 p<.001 → reproduced; clean-no-interaction: ROI×hemi F 3.21 p .0229 → **not_reproduced**.
- fig5c-ventral-larynx-most-dissimilar: reproduced (mean distance 1.87 with hand / 1.84 without; ventral most distant for each ROI).
- lda-larynx-accuracy: fit accuracy 57/67 = .851 (tolerance lower bound .846) → reproduced under reading (a) only (LOSO .791; 5-fold .80 to .84), assumed; lda-larynx-weights: MT −1.52, R2* −.82, R1 −.68, T1w/T2w −.55 → partially_reproduced (MT largest, R1 not second); authors' z: MT −1.68, R1 −.82, R2 −.82, T1 −.71.
- Paper df 600/480/120 = rows minus 8 (ROI×hemi cells: 608−8, 488−8, 128−8).

**Candidate findings:** data: events onsets relative to the 26th volume, not the file start (20 s; README mentions discarding only; major); audio recordings and hand localizer missing (major); excluded MPM subject sub-16 not identified, maps unflagged, code says 19 (major); CSV tables lack subject column, include undocumented "precentral" ROI, lack hand and <2 mm maxima, one row missing (major/minor); Factorial breathing traces missing from pickle (minor); no participants.tsv (minor); phasediff JSON echo times as strings (minor); README paths wrong (e.g. derivatives/sub/mpm; minor); raw MPM not deposited (minor/major); group maps LAS fine. Paper: dorsal vs lip difference contradicts text (paper_inconsistency); "other four conditions" slip; vowel gyral contradiction; df; LDA accuracy/weights evaluation unclear; code: func_ROIs.sh missing `fi`, single block order for sub-06, 7-mm radius vs 7-voxel diameter, subject 19 vs sub-16 (code_mismatch); methods_unavailable questions: HRF, somatomotor strip, how peaks chosen, how LDA accuracy measured, SMA bounds, threshold of (55,0,43). No reader question identified so far.

**Inputs to list:** authors' code repo @844974f; TemplateFlow S3 object versions (Destrieux fsaverage, spheres, fs_LR midthickness, HO, Diedrichsen, MNI152NLin6Asym); mne-data fsaverage-1.1 zip (BA labels, md5 edad902f15196bdd0c98521e657f41b6).

## 6. All user messages
- One user message: the author-task prompt summarised in section 1 (with the context reminders on git status, branch attempt/eichert-2020, attribution lines for commits "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>", only relevant if committing, which is forbidden here). Constraints preserved verbatim: "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot."; "Do not commit or push: the workflow commits your changes."; "do not read docs/pilot-notes.md or other attempts"; "do not change a claim's statement, expected values or criterion"; "Do not verify your own work."
- The latest message only asked for this summary (text only).

## 7. Pending Tasks
1. Validate the edited helper (new `anat`, `epi_reg`) on full runs, check determinism and memory/time (anat ~140 s per subject with 4 in parallel; runs ~50 to 65 s each; whole pipeline estimated ~30 to 35 min; parent + 4 workers must stay under ~15 GB).
2. Build notebook (e.g. `reproduce_eichert_2020.ipynb`) with header, sanity, finding cells, claim cells, Results, Summary; requirements.in; entry.yaml; README.md.
3. `python tools/entry.py lock entries/eichert-2020`, `... all entries/eichert-2020` (tool needs pyyaml, jsonschema, nbformat), read the executed copy, make conclusions match, rerun if edited.
4. Write `attempts/eichert-2020-01.yaml` (one outcome per claim, deviations, assumed, measured, findings, inputs, provenance), run check.
5. `python tools/entry.py handover entries/eichert-2020`.
6. Final report as specified.

## 8. Current Work
Just finished replacing ANTs' non-repeatable linear registration in larynx.py by `mi_reg`, moving the final affine to the N4-corrected brain. Last test (`t3.py`, 07:28 UTC): sub-16, 7, 1, 3 anat ~140 s each, corr with MNI .813/.750/.815/.797 (old .801/.733/.828/.800), BBR identical to before, median MNI coordinate change 0.96 to 1.63 mm. That is acceptable. New `epi_reg` (MI from headers then BBR) still untested on a complete run.

## 9. Optional Next Step
Run `t2.py`-style tests of `process_run` with the new helper (e.g. sub-06 ArtVoc/Factorial and sub-01, comparing BBR cost with cached values and repeating once for determinism), then recompute all subjects with the final helper into a new cache dir (foreground, 4 workers) or go directly to building the notebook, using cached data to debug cells, then one official `entry.py all` run. As stated last: "Then I'll recompute everything with the final helper." Watch the clock (stop analysing at 10:32 UTC).

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f70699c1-85b4-4a20-86ed-36b09d49d295.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

All the cells ran without errors on the cached data. I'll read the output before writing any conclusions.

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; cut -c1-420 dev.log | sed -n '1,470p' | grep -v "^sub-.* [A-Za-z0-9=/+]\{20,\}$" | head -c 48000
```

```
<persisted-output>
Output too large (33KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f70699c1-85b4-4a20-86ed-36b09d49d295/tool-results/bo6zqo2k0.txt

Preview (first 2KB):
######## 1 None
ds002634 snapshot 3.0.0: 984 files, 30.8 GB
memory of this process 2.95 GB, 5 s

######## 2 None
128 s
   took 124

######## 4 sanity
Files per subject-level kind:
sub-XX.H.MT.native.func.gii              40
sub-XX.H.R1.native.func.gii              40
sub-XX.H.R2.native.func.gii              40
sub-XX.H.T1vsT2.native.func.gii          40
sub-XX.H.midthickness.native.surf.gii    40
sub-XX.H.thickness.native.shape.gii      40
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; cut -c1-420 dev.log | sed -n '471,946p' | head -c 48000
```

```
<persisted-output>
Output too large (38.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f70699c1-85b4-4a20-86ed-36b09d49d295/tool-results/beyi88fvk.txt

Preview (first 2KB):
   dgamma       a    R   (56, -4, 30)   (56, -4, 28) 6.75   2.0    True       46   tongue
   dgamma       b    R   (56, -4, 30)   (56, -4, 28) 6.75   2.0    True       46   tongue
                   within tolerance  of  within 10 mm
map       reading                                    
deposited a                       4   4             4
          b                       4   4             4
gamma     a                       3   4             4
          b                       4   4             4
dgamma    a                       4   4             4
          b                       4   4             4

######## 41 claim:fig3a-tongue-overlaps-articulation
deposited  L: shared voxels 1291, Dice 0.74 | articulation z at the tongue maximum 5.95, tongue z at the articulation maximum 5.34
deposited  R: shared voxels 1013, Dice 0.73 | articulation z at the tongue maximum 6.55, tongue z at the articulation maximum 6.44
gamma      L: shared voxels 1100, Dice 0.72 | articulation z at the tongue maximum 5.12, tongue z at the articulation maximum 5.50
gamma      R: shared voxels 876, Dice 0.74 | articulation z at the tongue maximum 5.60, tongue z at the articulation maximum 6.53
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; ls; ls c | head -80 | tr '\n' ' '; cat batch.py; ls -la --time-sort=yes c 2>/dev/null | head -3; ls -lat nb c | head -20; free -g | head -2; nproc; date -u
```

```
A.pkl
D.pkl
G.pkl
P.pkl
__pycache__
a.py
all.log
all.py
anat.py
anat1.pkl
at.py
b.py
ba.pkl
ba.py
batch.py
bd.py
br.pkl
br.png
br.py
br2.py
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; export OMP_NUM_THREADS=1; sed 's#"/w/c/"#"/w/c2/"#' batch.py > batch2.py; date -u; python batch2.py anat 1 20 > b2a.log 2>&1; tail -3 b2a.log; date -u; python batch2.py run 1 20 > b2r.log 2>&1; tail -3 b2r.log; date -u; cd nb; sed 's#c/a{s}#c2/a{s}#; s#c/r{s}{t}#c2/r{s}{t}#' dev.py > dev2.py; python dev2.py > dev2.log 2>&1; grep -n "Traceback\|Error" dev2.log; date -u; ls ../c2 | wc -l
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f70699c1-85b4-4a20-86ed-36b09d49d295/tool-results/beyi88fvk.txt"
}
```

```
Thu Dec 31 07:36:08 UTC 2026
20 705 0.814 -0.592
19 706 0.782 -0.622
18 711 0.8 -0.6
Thu Dec 31 07:48:01 UTC 2026
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 401, in __get_result
    raise self._exception
IndexError: index -1 is out of bounds for axis 0 with size 0
Thu Dec 31 08:01:09 UTC 2026
4:Traceback (most recent call last):
12:FileNotFoundError: [Errno 2] No such file or directory: '/tmp/claude-1001/w/c2/r12Factorial.pkl'
15:Traceback (most recent call last):
20:NameError: name 'R' is not defined
66:Traceback (most recent call last):
71:NameError: name 'R' is not defined
74:Traceback (most recent call last):
79:NameError: name 'AN' is not defined
82:Traceback (most recent call last):
87:NameError: name 'R' is not defined
90:Traceback (most recent call last):
[... 56 more lines not kept]
```

```
1	   dgamma       a    R   (56, -4, 30)   (56, -4, 28) 6.75   2.0    True       46   tongue
2	   dgamma       b    R   (56, -4, 30)   (56, -4, 28) 6.75   2.0    True       46   tongue
3	                   within tolerance  of  within 10 mm
4	map       reading                                    
5	deposited a                       4   4             4
6	          b                       4   4             4
7	gamma     a                       3   4             4
8	          b                       4   4             4
9	dgamma    a                       4   4             4
10	          b                       4   4             4
11	
12	######## 41 claim:fig3a-tongue-overlaps-articulation
13	deposited  L: shared voxels 1291, Dice 0.74 | articulation z at the tongue maximum 5.95, tongue z at the articulation maximum 5.34
14	deposited  R: shared voxels 1013, Dice 0.73 | articulation z at the tongue maximum 6.55, tongue z at the articulation maximum 6.44
15	gamma      L: shared voxels 1100, Dice 0.72 | articulation z at the tongue maximum 5.12, tongue z at the articulation maximum 5.50
16	gamma      R: shared voxels 876, Dice 0.74 | articulation z at the tongue maximum 5.60, tongue z at the articulation maximum 6.53
17	dgamma     L: shared voxels 1051, Dice 0.73 | articulation z at the tongue maximum 5.47, tongue z at the articulation maximum 5.41
18	dgamma     R: shared voxels 828, Dice 0.77 | articulation z at the tongue maximum 5.61, tongue z at the articulation maximum 6.67
19	
20	######## 44 claim:fig3a-vowel-regions
[... 457 more lines not kept]
```

**Agent**

One run, sub-12's syllable task, crashed in the new helper. I'll look at the traceback.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -v "^[0-9]" b2r.log | head -40; grep -c "^[0-9]" b2r.log; ls c2 | grep r12; grep -n "def epi_reg" -A32 entries/eichert-2020/larynx.py
```

```
/tmp/claude-1001/w/v/lib/python3.12/site-packages/numpy/_core/fromnumeric.py:3860: RuntimeWarning: Mean of empty slice.
  return _methods._mean(a, axis=axis, dtype=dtype,
/tmp/claude-1001/w/v/lib/python3.12/site-packages/numpy/_core/_methods.py:144: RuntimeWarning: invalid value encountered in divide
  ret = ret.dtype.type(ret / rcount)
entries/eichert-2020/larynx.py:284: RuntimeWarning: Mean of empty slice.
  Y*=1e4/Y.mean(); H=hpmat(T).astype(np.float32); mean=Y.mean(0); Y=H@Y; Y-=Y.mean(0); lap("highpass")
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 264, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/eichert-2020/larynx.py", line 318, in _run
    s,task,an,g=a; return s,task,process_run(s,task,an,g)
                                 ^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/eichert-2020/larynx.py", line 285, in process_run
    res0={"shift":{x:fit_r2(Y,ev,CON[task][0],H,x) for x in (-20,-10,-5,0,5,10)},"order":None,"sign":None}
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/eichert-2020/larynx.py", line 258, in fit_r2
    e=ev.copy(); e["onset"]=e.onset+shift; T=len(Y); n=int(round(T*TR)); e=e[(e.onset>=0)&(e.onset+e.duration<=n)]; X,_=design(e,conds,T,"gamma",False); X=H@(X-X.mean(0)); X=X-X.mean(0); y=Y[:,::7]; Q,_=np.linalg.qr(X); return float(np.percentile(((Q.T@y)**2).sum(0)/np.maximum((y**2).sum(0),1e-9),99))
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep "^[0-9]" b2r.log | cut -c1-170; grep -n "def process_run" -A75 entries/eichert-2020/larynx.py
```

```
1 ArtVoc 67 thr 5.0 out 16 bbr -0.267 mot [0.5 0.3 0.1] [0.4 0.4 2.3] cov 0.968
2 ArtVoc 77 thr 5.0 out 2 bbr -0.199 mot [0.7 0.9 0.3] [0.6 1.5 4.9] cov 0.967
1 Factorial 84 thr 5.0 out 0 bbr -0.258 mot [0.5 0.2 0.1] [0.2 0.2 1.9] cov 0.968
2 Factorial 88 thr 4.99 out 9 bbr -0.206 mot [1.1 0.8 0.2] [0.7 0.6 4.7] cov 0.964
3 ArtVoc 150 thr 5.02 out 3 bbr -0.016 mot [1.1 0.4 0.2] [0.6 0.5 0.7] cov 0.925
4 ArtVoc 155 thr 5.05 out 7 bbr -0.273 mot [0.4 0.2 0.1] [0.2 0.3 0.7] cov 0.962
3 Factorial 168 thr 5.03 out 9 bbr -0.001 mot [0.6 0.3 0.2] [0.7 0.4 1.2] cov 0.913
4 Factorial 173 thr 5.04 out 3 bbr -0.232 mot [0.4 0.2 0.1] [0.3 0.3 0.9] cov 0.962
5 Factorial 224 thr 4.91 out 0 bbr -0.043 mot [0.6 0.4 0.1] [0.2 0.4 1.4] cov 0.513
5 ArtVoc 227 thr 5.04 out 1 bbr 0.009 mot [0.4 0.5 0. ] [0.3 0.3 1.1] cov 0.905
6 ArtVoc 240 thr 5.02 out 12 bbr -0.182 mot [1.  0.4 0.3] [0.5 0.7 1.2] cov 0.958
6 Factorial 249 thr 5.01 out 0 bbr -0.178 mot [0.7 0.4 0.3] [0.8 0.8 1.6] cov 0.958
7 ArtVoc 309 thr 5.06 out 0 bbr -0.051 mot [0.4 0.2 0.2] [0.2 0.4 1.1] cov 0.882
8 ArtVoc 317 thr 5.09 out 0 bbr -0.252 mot [0.2 0.3 0.1] [0.2 0.3 0.5] cov 0.954
7 Factorial 319 thr 5.05 out 0 bbr -0.047 mot [0.3 0.2 0.1] [0.3 0.4 0.8] cov 0.866
8 Factorial 338 thr 5.09 out 0 bbr -0.261 mot [0.3 0.2 0.1] [0.2 0.3 1.1] cov 0.952
9 ArtVoc 380 thr 5.03 out 5 bbr -0.198 mot [0.5 0.2 0.1] [0.2 0.5 0.6] cov 0.97
10 ArtVoc 385 thr 5.02 out 5 bbr -0.252 mot [0.6 0.2 0.2] [0.6 0.5 1.1] cov 0.965
9 Factorial 397 thr 5.02 out 6 bbr -0.191 mot [1.4 0.3 0.2] [0.8 0.7 3.4] cov 0.97
10 Factorial 415 thr 5.0 out 0 bbr -0.242 mot [0.9 0.2 0.3] [0.8 0.7 1.6] cov 0.965
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "def mi_reg" -B2 -A32 entries/eichert-2020/larynx.py; grep -n "def stream" -A22 entries/eichert-2020/larynx.py; grep -n "def fieldmap" -A14 entries/eichert-2020/larynx.py
cat > oldnew.py <<'E'
import pickle,os,numpy as np
from concurrent.futures import ThreadPoolExecutor
def f(k):
    s,t=k; o=pickle.load(open(f"c/r{s}{t}.pkl","rb")); p=f"c2/r{s}{t}.pkl"
    if not os.path.exists(p): return k,np.round(o["bbr"],3),None,None
    n=pickle.load(open(p,"rb")); M=n["B"]@np.linalg.inv(o["B"]); c=np.array([[0,0,0],[50,0,0],[-50,0,0],[0,50,0],[0,-50,0],[0,0,50]])@np.eye(3)+o["surf"]["L"].mean(0)*0; d=np.linalg.norm(c@M[:3,:3].T+M[:3,3]-c,axis=1); return k,np.round(o["bbr"],3),np.round(n["bbr"],3),d.max().round(1)
for s in range(1,21):
    for t in("ArtVoc","Factorial"): print(*f((s,t)),flush=True)
E
. v/bin/activate; python oldnew.py
```

```
76-    """rigid part, then scales and shears about c"""
77-    A=rigid(p[:6],c); S=np.eye(3)+np.array([[p[6],p[9],p[10]],[0,p[7],p[11]],[0,0,p[8]]]); B=np.eye(4); B[:3,:3]=S; B[:3,3]=c-S@c; return A@B
78:def mi_reg(fix,fA,mov,mA,M0,dof=6,step=(8.,4.),mask=None):
79-    """linear registration by mutual information (32 bins, all points of a regular grid, Powell). Returns the matrix from
80-    fixed to moving scanner coordinates. ANTs' own linear stages draw jittered samples and do not repeat to the voxel."""
81-    M=M0; mm=np.percentile(mov,99.5); fm=np.percentile(fix,99.5)
82-    for st in step:
83-        vs=np.linalg.norm(fA[:3,:3],axis=0); F=ni.gaussian_filter(fix.astype(np.float32),st/2.355/vs); V=ni.gaussian_filter(mov.astype(np.float32),st/2.355/np.linalg.norm(mA[:3,:3],axis=0)); sl=tuple(slice(0,None,max(1,int(round(st/v)))) for v in vs)
84-        g=np.stack(np.meshgrid(*[np.arange(n)[s] for n,s in zip(fix.shape,sl)],indexing="ij"),-1).reshape(-1,3); k=(mask[tuple(g.T)] if mask is not None else F[tuple(g.T)]>.05*fm); g=g[k]
85-        a=np.clip(F[tuple(g.T)]/fm*31,0,31); q=apply(fA,g.astype(float)); c=q.mean(0); inv=np.linalg.inv(mA); ai=a.astype(int)
86-        def cost(x):
87-            w=ni.map_coordinates(V,apply(inv@M@(rigid if dof==6 else affine12)(x*sc,c),q).T,order=1,cval=0.); b=np.clip(w/mm*30,0,30); bi=b.astype(int); fr=b-bi
88-            h=np.bincount(ai*32+bi,1-fr,1024)+np.bincount(ai*32+bi+1,fr,1024); h=h.reshape(32,32)/len(q); e=lambda p:-(p[p>0]*np.log(p[p>0])).sum(); return -(e(h.sum(0))+e(h.sum(1)))/e(h)
89-        sc=np.r_[np.ones(6),np.full(6,.01)][:dof]; x=op.minimize(cost,np.zeros(dof),method="Powell",options=dict(xtol=1e-2,ftol=1e-6,maxiter=12)).x; M=M@(rigid if dof==6 else affine12)(x*sc,c)
90-    return M
91-def aff_file(M):
92-    """scanner-space matrix (fixed to moving) as an ANTs transform file"""
93-    import tempfile
94-    A=np.diag([-1.,-1,1,1])@M@np.diag([-1.,-1,1,1]); x=ants.create_ants_transform(transform_type="AffineTr
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; export OMP_NUM_THREADS=1; mkdir -p refs; grep -n "^def rigid" -A6 entries/eichert-2020/larynx.py
cat > getref.py <<'E'
import sys,os,pickle,numpy as np
sys.path.insert(0,"entries/eichert-2020")
import larynx as L
from concurrent.futures import ProcessPoolExecutor
def f(k):
    s,t=k; p=f"refs/{s}{t}.pkl"
    if os.path.exists(p): return
    S=f"sub-{s:02d}"; D,A,h=L.stream(f"{S}/func/{S}_task-{t}_bold.nii.gz"); ref=D[len(D)//2].copy(); hz=None
    if not(s==11 and t=="Factorial"):
        hz,Af,mg,i=L.fieldmap(S,A,D.shape)
        if not np.allclose(Af,A,atol=.01): g=np.indices(hz.shape).reshape(3,-1).T; hz=L.samp(hz,Af,L.apply(A,g)).reshape(hz.shape)
    pickle.dump((ref,A,hz),open(p,"wb"))
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: list(ex.map(f,[(s,t) for s in range(1,21) for t in("ArtVoc","Factorial")]))
E
time python getref.py 2>&1 | tail -3; ls refs | wc -l
cat > epi2.py <<'E'
import sys,os,pickle,numpy as np,time,itertools
sys.path.insert(0,"entries/eichert-2020")
import larynx as L
from concurrent.futures import ProcessPoolExecutor
def f(k):
    s,t=k; ref,A,hz=pickle.load(open(f"refs/{s}{t}.pkl","rb")); an=pickle.load(open(f"c2/a{s}.pkl","rb")); old=pickle.load(open(f"c/r{s}{t}.pkl","rb")); t0=time.time()
    U,B,q=L.epi_reg(ref,A,hz,-1,an); P=an["surf"]["L"][0][::50]; P=np.r_[P,an["surf"]["R"][0][::50]]; P=L.apply(an["M"],P); d=np.linalg.norm(L.apply(B,P)-L.apply(old["B"],P),axis=1)
    hd=np.linalg.norm(L.apply(old["B"],P)-P,axis=1)
    return s,t,"old",old["bbr"][1].round(3),"new",np.round(q[:2],3),"diff mm",d.max().round(2),"header off mm",hd.max().round(1),"sec",round(time.time()-t0)
if __name__=="__main__":
    J=[(int(a),b) for a in sys.argv[1].split(",") for b in("ArtVoc","Factorial")]
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(f,J): print(*r,flush=True)
E
time python epi2.py 3,5,12,19
```

```
69:def rigid(p,c):
70-    A=np.eye(4); A[:3,:3]=Rotation.from_euler("xyz",p[3:],degrees=True).as_matrix(); A[:3,3]=c+p[:3]-A[:3,:3]@c; return A
71-def normals(v,f):
72-    n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); o=np.zeros_like(v)
73-    for i in range(3): np.add.at(o,f[:,i],n)
74-    return o/np.maximum(np.linalg.norm(o,axis=1,keepdims=True),1e-9)
75-def affine12(p,c):

real	1m44.052s
user	5m4.879s
sys	0m39.552s
40
3 ArtVoc old -0.114 new [ 0.05  -0.016] diff mm 17.44 header off mm 10.3 sec 10
3 Factorial old -0.112 new [ 0.098 -0.001] diff mm 23.44 header off mm 13.1 sec 10
5 ArtVoc old -0.122 new [0.115 0.009] diff mm 23.72 header off mm 1.9 sec 11
5 Factorial old -0.115 new [ 0.077 -0.043] diff mm 140.43 header off mm 2.6 sec 11
12 ArtVoc old -0.196 new [-0.042 -0.196] diff mm 0.01 header off mm 5.0 sec 4
12 Factorial old -0.209 new [-0.065 -0.209] diff mm 0.0 header off mm 3.9 sec 4
19 ArtVoc old -0.275 new [-0.067 -0.275] diff mm 0.0 header off mm 1.9 sec 3
19 Factorial old -0.266 new [-0.068 -0.266] diff mm 0.0 header off mm 2.0 sec 3
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; export OMP_NUM_THREADS=1; cat > patch.py <<'E'
p="entries/eichert-2020/larynx.py"; s=open(p).read()
s=s.replace('''"""rigid EPI -> raw T1w: ANTs rigid (mutual information) then boundary-based refinement on the deposited surfaces"""''','''"""rigid EPI -> raw T1w: boundary-based fit on the deposited surfaces, from three starts (the scanner headers, and
    mutual information within the brain and within the brain plus an 8 mm rim); the lowest boundary cost is kept"""''')
s=s.replace('''    B1=mi_reg(an["T"],an["A"],U,A,np.eye(4),6,(8.,4.),mask=an["T"]>0)      # same scanner session: starts from the headers
''','''    bm=an["T"]>0; rim=ni.binary_dilation(bm,iterations=int(round(8/np.linalg.norm(an["A"][:3,0]))))
    starts=[np.eye(4)]+[mi_reg(an["T"],an["A"],U,A,np.eye(4),6,(8.,4.),mask=k) for k in (bm,rim)]
''')
a=s.index("    B0=B1; c=V.mean(0)"); b=s.index("def fit_r2")
s=s[:a]+'''    c=V.mean(0); Ai=np.linalg.inv(A); best=None
    def sm(M,p): return ni.map_coordinates(U,apply(Ai@M,p).T,order=1)
    for B0 in starts:
        def cost(x):
            M=B0@rigid(x,c); w=sm(M,V-N*(d+2)); o=sm(M,V); D=100*(o-w)/(.5*(o+w)+1e-3); return -np.mean(np.tanh(.05*D))
        x=op.minimize(cost,np.zeros(6),method="Powell",options=dict(xtol=1e-3,ftol=1e-5)).x; q=(cost(np.zeros(6)),cost(x),B0@rigid(x,c))
        if best is None or q[1]<best[1]: best=q
    return U,best[2],best[:2]

'''+s[b:]
open(p,"w").write(s)
E
python patch.py; sed -n 236,262p entries/eichert-2020/larynx.py; time python epi2.py 3,5,7,11,12,13,19,1; date -u
```

```
def epi_reg(ref_zyx,A,hz,sign,an,full=True):
    """rigid EPI -> raw T1w: boundary-based fit on the deposited surfaces, from three starts (the scanner headers, and
    mutual information within the brain and within the brain plus an 8 mm rim); the lowest boundary cost is kept"""
    ref=ref_zyx.transpose(2,1,0); n=ref.shape; g=np.indices(n).reshape(3,-1).astype(float)
    if hz is not None: g[1]+=sign*(hz.reshape(-1)*ESP); jac=1+np.gradient(sign*hz*ESP,axis=1)
    U=ni.map_coordinates(ref,g,order=1).reshape(n)
    if hz is not None: U=U*np.clip(jac,.3,3)
    bm=an["T"]>0; rim=ni.binary_dilation(bm,iterations=int(round(8/np.linalg.norm(an["A"][:3,0]))))
    starts=[np.eye(4)]+[mi_reg(an["T"],an["A"],U,A,np.eye(4),6,(8.,4.),mask=k) for k in (bm,rim)]
    V=[];N=[];TH=[]
    for h in "LR":
        v,f,nn,th=an["surf"][h][:4]; k=np.flatnonzero(th>1)[::15]; V.append(apply(an["M"],v[k]));N.append(nn[k]@an["M"][:3,:3].T);TH.append(th[k])
    V=np.vstack(V);N=np.vstack(N);TH=np.concatenate(TH); d=(TH/2)[:,None]
    c=V.mean(0); Ai=np.linalg.inv(A); best=None
    def sm(M,p): return ni.map_coordinates(U,apply(Ai@M,p).T,order=1)
    for B0 in starts:
        def cost(x):
            M=B0@rigid(x,c); w=sm(M,V-N*(d+2)); o=sm(M,V); D=100*(o-w)/(.5*(o+w)+1e-3); return -np.mean(np.tanh(.05*D))
        x=op.minimize(cost,np.zeros(6),method="Powell",options=dict(xtol=1e-3,ftol=1e-5)).x; q=(cost(np.zeros(6)),cost(x),B0@rigid(x,c))
        if best is None or q[1]<best[1]: best=q
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; export OMP_NUM_THREADS=1; cat > patch2.py <<'E'
p="entries/eichert-2020/larynx.py"; s=open(p).read()
s=s.replace('''from three starts (the scanner headers, and
    mutual information within the brain and within the brain plus an 8 mm rim); the lowest boundary cost is kept"""''','''from five starts (the scanner headers, mutual
    information within the brain and within the brain plus an 8 mm rim, and the two best offsets of a coarse grid around
    the headers); the lowest boundary cost is kept"""''')
s=s.replace('''    for B0 in starts:
        def cost(x):
            M=B0@rigid(x,c); w=sm(M,V-N*(d+2)); o=sm(M,V); D=100*(o-w)/(.5*(o+w)+1e-3); return -np.mean(np.tanh(.05*D))
        x=op.minimize(cost,''','''    def bcost(M,j=slice(None)): w=sm(M,(V-N*(d+2))[j]); o=sm(M,V[j]); D=100*(o-w)/(.5*(o+w)+1e-3); return -np.mean(np.tanh(.05*D))
    grid=[rigid(np.array([x,y,z,r,0,0.]),c) for x in (-5,0,5) for y in range(-20,21,5) for z in range(-20,21,5) for r in (-10,-5,0,5,10)]
    gc=[bcost(M,slice(None,None,4)) for M in grid]; starts+=[grid[i] for i in np.argsort(gc,kind="stable")[:2]]
    for B0 in starts:
        cost=lambda x:bcost(B0@rigid(x,c))
        x=op.minimize(cost,''')
open(p,"w").write(s)
E
python patch2.py; time python epi2.py 3,2,4,6,8,9,10,14,15,16,17,18,20; time python epi2.py 5,7,11,12,13,19,1 | cut -c1-90; date -u
```

```
3 ArtVoc old -0.114 new [ 0.069 -0.114] diff mm 0.01 header off mm 10.3 sec 34
3 Factorial old -0.112 new [-0.031 -0.054] diff mm 15.78 header off mm 13.1 sec 44
2 ArtVoc old -0.199 new [ 0.071 -0.199] diff mm 0.0 header off mm 2.6 sec 17
2 Factorial old -0.206 new [ 0.062 -0.206] diff mm 0.0 header off mm 3.5 sec 18
4 ArtVoc old -0.273 new [-0.251 -0.273] diff mm 0.0 header off mm 1.7 sec 20
4 Factorial old -0.232 new [-0.132 -0.232] diff mm 0.0 header off mm 3.6 sec 30
6 ArtVoc old -0.182 new [-0.105 -0.182] diff mm 0.0 header off mm 3.3 sec 14
6 Factorial old -0.178 new [-0.084 -0.178] diff mm 0.0 header off mm 3.1 sec 16
8 ArtVoc old -0.252 new [-0.094 -0.252] diff mm 0.0 header off mm 2.4 sec 21
8 Factorial old -0.261 new [-0.219 -0.261] diff mm 0.0 header off mm 2.6 sec 21
9 ArtVoc old -0.198 new [-0.168 -0.198] diff mm 0.0 header off mm 1.3 sec 17
9 Factorial old -0.191 new [-0.001 -0.191] diff mm 0.01 header off mm 1.6 sec 17
10 ArtVoc old -0.252 new [-0.078 -0.252] diff mm 0.0 header off mm 1.6 sec 15
10 Factorial old -0.242 new [-0.091 -0.242] diff mm 0.01 header off mm 3.6 sec 15
14 ArtVoc old -0.234 new [-0.095 -0.234] diff mm 0.01 header off mm 6.4 sec 16
14 Factorial old -0.249 new [-0.03  -0.249] diff mm 0.0 header off mm 6.8 sec 17
15 ArtVoc old -0.251 new [-0.1   -0.251] diff mm 0.0 header off mm 7.8 sec 16
15 Factorial old -0.251 new [-0.052 -0.251] diff mm 0.0 header off mm 7.7 sec 16
16 ArtVoc old -0.287 new [-0.102 -0.287] diff mm 0.0 header off mm 2.6 sec 15
16 Factorial old -0.235 new [ 0.036 -0.235] diff mm 0.01 header off mm 6.9 sec 18
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; export OMP_NUM_THREADS=1; cat > patch3.py <<'E'
p="entries/eichert-2020/larynx.py"; s=open(p).read()
s=s.replace("from five starts (the scanner headers, mutual\n    information within the brain and within the brain plus an 8 mm rim, and the two best offsets of a coarse grid around\n    the headers); the lowest boundary cost is kept","from four starts (the scanner headers, mutual\n    information within the brain and within the brain plus an 8 mm rim, and the latter again from the best offset of a coarse\n    grid); the lowest boundary cost is kept")
a=s.index("    grid=[rigid(np.array([x,y,z,r"); b=s.index("    for B0 in starts:",a); s=s[:a]+s[b:]
s=s.replace('''A,np.eye(4),6,(8.,4.),mask=k) for k in (bm,rim)]
''','''A,np.eye(4),6,(8.,4.),mask=k,grid=g) for k,g in ((bm,None),(rim,None),(rim,GRID))]
''')
s=s.replace("def epi_reg(",'''GRID=[np.array([x,y,z,r,0,0.]) for x in (-5,0,5) for y in range(-20,21,5) for z in range(-20,21,5) for r in (-10,-5,0,5,10)]
def epi_reg(''')
s=s.replace("step=(8.,4.),mask=None):","step=(8.,4.),mask=None,grid=None):")
s=s.replace("x=op.minimize(cost,np.zeros(dof),method","x0=np.zeros(dof) if grid is None or st!=step[0] else min(grid,key=cost); x=op.minimize(cost,x0,method")
open(p,"w").write(s)
E
python patch3.py; time python epi2.py 3,5,7,11,13; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; export OMP_NUM_THREADS=1; python epi2.py 1,2,4,6,8,9,10,12 | cut -c1-90; python epi2.py 14,15,16,17,18,19,20 | cut -c1-90;  date -u
```

```
3 ArtVoc old -0.114 new [ 0.069 -0.114] diff mm 0.01 header off mm 10.3 sec 29
3 Factorial old -0.112 new [ 0.098 -0.024] diff mm 22.76 header off mm 13.1 sec 37
5 ArtVoc old -0.122 new [-0.083 -0.122] diff mm 0.0 header off mm 1.9 sec 23
5 Factorial old -0.115 new [-0.039 -0.115] diff mm 0.0 header off mm 2.6 sec 23
7 ArtVoc old -0.216 new [ 0.006 -0.216] diff mm 0.01 header off mm 4.0 sec 21
7 Factorial old -0.201 new [-0.046 -0.201] diff mm 0.0 header off mm 4.2 sec 21
11 ArtVoc old -0.207 new [ 0.034 -0.207] diff mm 0.01 header off mm 7.1 sec 15
11 Factorial old -0.2 new [ 0.033 -0.2  ] diff mm 0.0 header off mm 19.1 sec 14
13 ArtVoc old -0.156 new [-0.087 -0.156] diff mm 0.0 header off mm 2.8 sec 11
13 Factorial old -0.124 new [ 0.057 -0.124] diff mm 0.02 header off mm 3.2 sec 13

real	0m58.992s
user	3m24.063s
sys	0m1.431s
Thu Dec 31 08:10:45 UTC 2026
Shell cwd was reset to
```

```
1 ArtVoc old -0.267 new [-0.142 -0.267] diff mm 0.0 header off mm 3.7 sec 15
1 Factorial old -0.258 new [-0.053 -0.258] diff mm 0.0 header off mm 4.3 sec 25
2 ArtVoc old -0.199 new [ 0.071 -0.199] diff mm 0.0 header off mm 2.6 sec 17
2 Factorial old -0.206 new [ 0.062 -0.206] diff mm 0.0 header off mm 3.5 sec 17
4 ArtVoc old -0.273 new [-0.251 -0.273] diff mm 0.0 header off mm 1.7 sec 23
4 Factorial old -0.232 new [-0.132 -0.232] diff mm 0.0 header off mm 3.6 sec 33
6 ArtVoc old -0.182 new [-0.105 -0.182] diff mm 0.0 header off mm 3.3 sec 14
6 Factorial old -0.178 new [-0.084 -0.178] diff mm 0.0 header off mm 3.1 sec 15
8 ArtVoc old -0.252 new [-0.218 -0.252] diff mm 0.0 header off mm 2.4 sec 23
8 Factorial old -0.261 new [-0.219 -0.261] diff mm 0.0 header off mm 2.6 sec 26
9 ArtVoc old -0.198 new [-0.004 -0.198] diff mm 0.0 header off mm 1.3 sec 17
9 Factorial old -0.191 new [-0.004 -0.191] diff mm 0.0 header off mm 1.6 sec 17
10 ArtVoc old -0.252 new [ 0.024 -0.252] diff mm 0.0 header off mm 1.6 sec 16
10 Factorial old -0.242 new [ 0.027 -0.242] diff mm 0.0 header off mm 3.6 sec 15
12 ArtVoc old -0.196 new [ 0.007 -0.196] diff mm 0.0 header off mm 5.0 sec 11
12 Factorial old -0.209 new [-0.065 -0.209] diff mm 0.0 header off mm 3.9 sec 10
14 ArtVoc old -0.234 new [-0.03  -0.234] diff mm 0.01 header off mm 6.4 sec 16
14 Factorial old -0.249 new [-0.03  -0.249] diff mm 0.0 header off mm 6.8 sec 16
15 ArtVoc old -0.251 new [-0.048 -0.251] diff mm 0.0 header off mm 7.8 sec 16
15 Factorial old -0.251 new [-0.052 -0.251] diff mm 0.0 header off mm 7.7 sec 16
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > s3.py <<'E'
import sys,os,pickle,numpy as np
sys.path.insert(0,"entries/eichert-2020")
import larynx as L, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import scipy.ndimage as ni
an=pickle.load(open("c2/a3.pkl","rb")); T=an["T"]; fA=an["A"]; g=np.argwhere(ni.binary_dilation(T>0,iterations=8))[::41].astype(float); q=L.apply(fA,g); a=ni.gaussian_filter(T,3)[tuple(g.astype(int).T)]
fig,ax=plt.subplots(2,3,figsize=(15,10))
for r,t in enumerate(("ArtVoc","Factorial")):
    ref,A,hz=pickle.load(open(f"refs/3{t}.pkl","rb")); old=pickle.load(open(f"c/r3{t}.pkl","rb"))["B"]; U,B,qq=L.epi_reg(ref,A,hz,-1,an); com=lambda x,M:L.apply(M,np.array([ni.center_of_mass(x>.2*np.percentile(x,99))]))[0]
    print(t,"old rel. to header\n",old.round(3),"\nnew\n",B.round(3),"\ncom T",com(T,fA).round(1),"com EPI",com(U,A).round(1),"epi grid",U.shape,A.round(2).tolist())
    k=[int(T.shape[0]*.5)]; yy,zz=np.mgrid[0:T.shape[1],0:T.shape[2]]; p=np.c_[np.full(yy.size,k[0]),yy.ravel(),zz.ravel()].astype(float); w=L.apply(fA,p)
    ax[r,0].imshow(T[k[0]].T,origin="lower",cmap="gray")
    for c,M in ((1,old),(2,B)): ax[r,c].imshow(ni.map_coordinates(U,L.apply(np.linalg.inv(A)@M,w).T,order=1).reshape(yy.shape).T,origin="lower",cmap="gray"); ax[r,c].contour(ni.gaussian_filter(T[k[0]],2).T>50,[.5],colors="r",linewidths=.6); ax[r,c].set_title(t+(" old"," new")[c-1])
plt.tight_layout(); plt.savefig("s3.png",dpi=55)
E
python s3.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/s3.png"
}
```

```
ArtVoc old rel. to header
 [[ 9.99e-01  4.00e-03  4.30e-02  1.53e-01]
 [-5.00e-03  1.00e+00  1.80e-02 -1.01e+00]
 [-4.30e-02 -1.80e-02  9.99e-01 -6.93e+00]
 [ 0.00e+00  0.00e+00  0.00e+00  1.00e+00]] 
new
 [[ 9.990e-01  4.000e-03  4.300e-02  1.540e-01]
 [-4.000e-03  1.000e+00  1.800e-02 -1.006e+00]
 [-4.300e-02 -1.800e-02  9.990e-01 -6.930e+00]
 [ 0.000e+00  0.000e+00  0.000e+00  1.000e+00]] 
com T [-2.7 -0.5 21. ] com EPI [-2.1 -0.2 17.2] epi grid (90, 90, 60) [[-2.39, 0.0, -0.24, 111.76], [0.05, 2.34, -0.53, -82.95], [-0.24, 0.53, 2.33, -56.59], [0.0, 0.0, 0.0, 1.0]]
Factorial old rel. to header
 [[ 9.980e-01 -1.000e-03  5.500e-02  5.520e-01]
 [-1.000e-03  9.990e-01  3.400e-02 -1.563e+00]
 [-5.500e-02 -3.400e-02  9.980e-01 -8.107e+00]
 [ 0.000e+00  0.000e+00  0.000e+00  1.000e+00]] 
new
 [[ 0.999  0.023  0.023 10.258]
 [-0.02   0.994 -0.111 -1.079]
 [-0.026  0.11   0.994 -2.236]
[... 3 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; export OMP_NUM_THREADS=1; cat > patch4.py <<'E'
p="entries/eichert-2020/larynx.py"; s=open(p).read()
i=s.index("GRID=["); s=s[:i]+s[s.index("def epi_reg("):]
s=s.replace("from four starts (the scanner headers, mutual\n    information within the brain and within the brain plus an 8 mm rim, and the latter again from the best offset of a coarse\n    grid); the lowest boundary cost is kept","from seven starts (the scanner headers, the\n    headers moved 8 mm up, down, forward or back, and mutual information within the brain and within the brain plus an 8 mm\n    rim); the lowest boundary cost is kept")
s=s.replace("starts=[np.eye(4)]+[mi_reg(","starts=[rigid(np.array([0,y,z,0,0,0.]),np.zeros(3)) for y,z in ((0,0),(0,8),(0,-8),(8,0),(-8,0))]+[mi_reg(").replace("mask=k,grid=g) for k,g in ((bm,None),(rim,None),(rim,GRID))]","mask=k) for k in (bm,rim)]")
s=s.replace("step=(8.,4.),mask=None,grid=None):","step=(8.,4.),mask=None):").replace("x0=np.zeros(dof) if grid is None or st!=step[0] else min(grid,key=cost); x=op.minimize(cost,x0,method","x=op.minimize(cost,np.zeros(dof),method")
open(p,"w").write(s)
E
python patch4.py; grep -n "grid=\|GRID" entries/eichert-2020/larynx.py; python epi2.py 3,5,7,11,12,13,16,14,15,1 ; date -u;  python epi2.py 2,4,6,8,9,10,17,18,19,20; date -u
```

```
3 ArtVoc old -0.114 new [-0.025 -0.114] diff mm 0.02 header off mm 10.3 sec 36
3 Factorial old -0.112 new [ 0.009 -0.112] diff mm 0.01 header off mm 13.1 sec 50
5 ArtVoc old -0.122 new [-0.083 -0.122] diff mm 0.0 header off mm 1.9 sec 41
5 Factorial old -0.115 new [-0.039 -0.115] diff mm 0.0 header off mm 2.6 sec 46
7 ArtVoc old -0.216 new [-0.069 -0.216] diff mm 0.0 header off mm 4.0 sec 36
7 Factorial old -0.201 new [-0.046 -0.201] diff mm 0.0 header off mm 4.2 sec 32
11 ArtVoc old -0.207 new [ 0.034 -0.207] diff mm 0.01 header off mm 7.1 sec 20
11 Factorial old -0.2 new [ 0.05 -0.2 ] diff mm 0.0 header off mm 19.1 sec 40
12 ArtVoc old -0.196 new [ 0.007 -0.196] diff mm 0.0 header off mm 5.0 sec 18
12 Factorial old -0.209 new [-0.065 -0.209] diff mm 0.0 header off mm 3.9 sec 30
13 ArtVoc old -0.156 new [-0.087 -0.156] diff mm 0.0 header off mm 2.8 sec 31
13 Factorial old -0.124 new [ 0.057 -0.124] diff mm 0.02 header off mm 3.2 sec 27
16 ArtVoc old -0.287 new [ 0.022 -0.287] diff mm 0.0 header off mm 2.6 sec 28
16 Factorial old -0.235 new [ 0.036 -0.235] diff mm 0.01 header off mm 6.9 sec 35
14 ArtVoc old -0.234 new [-0.116 -0.234] diff mm 0.01 header off mm 6.4 sec 21
14 Factorial old -0.249 new [-0.03  -0.249] diff mm 0.0 header off mm 6.8 sec 27
15 ArtVoc old -0.251 new [-0.048 -0.251] diff mm 0.0 header off mm 7.8 sec 24
15 Factorial old -0.251 new [-0.052 -0.251] diff mm 0.0 header off mm 7.7 sec 20
1 ArtVoc old -0.267 new [-0.142 -0.267] diff mm 0.0 header off mm 3.7 sec 19
1 Factorial old -0.258 new [-0.053 -0.258] diff mm 0.0 header off mm 4.3 sec 16
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; export OMP_NUM_THREADS=1; python - <<'E'
p="entries/eichert-2020/larynx.py"; s=open(p).read()
s=s.replace("def epi_reg(ref_zyx,A,hz,sign,an,full=True):","def epi_reg(ref_zyx,A,hz,sign,an,starts=None):")
s=s.replace("    starts=[rigid(np.array([0,y,z","    if starts is None: starts=[rigid(np.array([0,y,z")
s=s.replace("float(epi_reg(ref,A,hz,+1,an)[2][1])","float(epi_reg(ref,A,hz,+1,an,[B])[2][1])")
open(p,"w").write(s)
E
cd c2; rm -f r3*.pkl r5*.pkl r7*.pkl r11Factorial.pkl r13*.pkl; cd ..; python batch2.py run 1 20 > b2r.log 2>&1; grep "^[0-9]" b2r.log | cut -c1-120; grep -c "Traceback" b2r.log; ls c2 | wc -l; date -u; cd nb; python dev2.py > dev2.log 2>&1; grep -n "Traceback\|Error" dev2.log; date -u
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in; sed -n 1,400p attempts/fouke-2025-01.yaml | cut -c1-900 | head -c 26000
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,glob
nb=json.load(open(glob.glob("entries/fouke-2025/*.ipynb")[0]))
c=nb["cells"]; print(len(c))
for i in list(range(0,2))+list(range(len(c)-3,len(c))): print("-----",i,c[i]["cell_type"],c[i]["metadata"]); print("".join(c[i]["source"])[:5000])
for x in c:
    s="".join(x["source"])
    if s.startswith("**Result"): print("\n>>",s[:600]); break
E
python3 -c "
import json;s=json.load(open('$(ls schema*/attempt.schema.json attempt.schema.json tools/attempt.schema.json 2>/dev/null | head -1)'));print(json.dumps(s)[:14000])"; date -u
```

**Agent calls Bash**

```bash
wc docs/protocol.md; sed -n '/Author/,$p' docs/protocol.md | head -c 45000
```

```
3 ArtVoc 102 thr 5.02 out 1 bbr -0.114 mot [1.1 0.4 0.2] [0.6 0.5 0.7] cov 0.951
5 ArtVoc 105 thr 5.05 out 1 bbr -0.122 mot [0.4 0.5 0. ] [0.3 0.3 1.1] cov 0.964
5 Factorial 126 thr 5.04 out 0 bbr -0.115 mot [0.6 0.4 0.1] [0.2 0.4 1.4] cov 0.964
3 Factorial 134 thr 5.03 out 4 bbr -0.112 mot [0.6 0.3 0.2] [0.7 0.4 1.2] cov 0.95
7 ArtVoc 211 thr 5.08 out 0 bbr -0.216 mot [0.4 0.2 0.2] [0.2 0.4 1.1] cov 0.966
7 Factorial 224 thr 5.07 out 0 bbr -0.201 mot [0.3 0.2 0.1] [0.3 0.4 0.8] cov 0.967
12 Factorial 238 thr 5.06 out 14 bbr -0.209 mot [0.3 0.3 0. ] [0.3 0.2 0.7] cov 0.967
11 Factorial 238 thr 5.03 out 0 bbr -0.2 mot [0.6 0.5 0.3] [0.5 0.5 4.3] cov 0.974
13 ArtVoc 303 thr 5.02 out 0 bbr -0.156 mot [0.6 0.3 0.1] [0.5 0.7 1.9] cov 0.966
13 Factorial 324 thr 5.01 out 0 bbr -0.124 mot [1.  0.4 0.3] [1.1 1.  2.7] cov 0.966
14 ArtVoc 325 thr 5.09 out 11 bbr -0.234 mot [0.3 0.2 0.1] [0.2 0.3 0.6] cov 0.967
14 Factorial 346 thr 5.08 out 11 bbr -0.249 mot [0.4 0.3 0.1] [0.3 0.3 1.9] cov 0.969
15 ArtVoc 392 thr 5.05 out 25 bbr -0.251 mot [0.3 0.2 0.2] [0.3 0.3 0.6] cov 0.965
16 ArtVoc 415 thr 5.01 out 0 bbr -0.287 mot [0.6 0.2 0.3] [1.6 0.6 1.3] cov 0.957
15 Factorial 423 thr 5.05 out 0 bbr -0.251 mot [0.4 0.2 0.1] [0.3 0.2 0.8] cov 0.965
16 Factorial 458 thr 4.96 out 19 bbr -0.235 mot [1.7 1.1 0.8] [ 2.8  3.3 10.4] cov 0.952
17 ArtVoc 482 thr 5.03 out 0 bbr -0.283 mot [0.2 0.3 0.1] [0.5 0.3 1.1] cov 0.97
17 Factorial 512 thr 5.03 out 0 bbr -0.262 mot [0.4 0.2 0.1] [0.5 0.5 0.9] cov 0.972
18 ArtVoc 533 thr 5.07 out 0 bbr -0.192 mot [0.7 0.6 0.2] [0.5 0.3 1.8] cov 0.962
19 ArtVoc 585 thr 5.07 out 0 bbr -0.275 mot [0.4 0.2 0. ] [0.2 0.2 0.6] cov 0.966
[... 9 more lines not kept]
```

```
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
helpers:
- omr.py
related:
- id: dandi:001453/0.250518.1950
  relation: uses_data
- id: doi:10.1016/j.cub.2025.04.027
[... 443 more lines not kept]
```

```
59
----- 0 markdown {}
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

[... 134 more lines not kept]
```

```
<persisted-output>
Output too large (36.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f70699c1-85b4-4a20-86ed-36b09d49d295/tool-results/b4hczm9ba.txt

Preview (first 2KB):
  819  8295 50016 docs/protocol.md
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
[... 21 more lines not kept]
```

**Agent**

All 40 runs now register well. Next I'll read the author section of the protocol again and the final output, which I'll write up from.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f70699c1-85b4-4a20-86ed-36b09d49d295/tool-results/b4hczm9ba.txt",
 "offset": 30
}
```

```
30	   assumption and also give results per session.
31	3. Choose the version to pin. Pin the version the paper cites, as the claims
32	   file gives it. If it cites none, pin the most recent published version,
33	   unless an earlier one matches the claims file's description better. Say
34	   why in the notebook's header. If versions differ in content the analysis
35	   uses, show the difference. When the version you pin is not the newest
36	   published one, look for each problem you find in the data in the newest
37	   version too, and record which versions have it (step 5, `findings`): a
38	   problem that a later version fixed matters for the paper, and no longer
39	   for someone who takes the dataset today.
40	4. Decide what comes from outside the dataset. Data from elsewhere may be
41	   used only when the claims file says the paper relies on it, it is public,
42	   and it is pinned: a DOI, or a repository at a commit. Record each under
43	   `inputs` in the attempt. A claim whose outside input is not public is
44	   blocked with `data_missing`, and its notes say where you looked.
45	
46	   The registry judges the dataset, so claims that use outside data are
47	   kept apart:
48	   - Each claim says what its test uses: `data: dataset` (the default),
49	     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
[... 574 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; cut -c1-700 dev2.log | grep -v "^sub-[0-9]*_.* [0-9a-f]\{40\}$\|^sub-[0-9]*_[^ ]* [A-Za-z0-9+/=:-]\{20,\}$\|^sub-XX" > d2.txt; wc -c d2.txt; head -c 29000 d2.txt
```

```
72060 d2.txt

######## 1 None
ds002634 snapshot 3.0.0: 984 files, 30.8 GB
memory of this process 2.71 GB, 6 s

######## 2 None
128 s
   took 122

######## 4 sanity
Files per subject-level kind:

BOLD tasks in the snapshot: ['ArtVoc', 'Factorial'] | audio files: 0 | participants.tsv: False

Runs (after the first 25 volumes are dropped, as the README asks):
 sub      task  seconds  dof  outliers  shift_mm  rot_deg  fwhm_mm  resels  z_corrected  fieldmap
   1    ArtVoc    480.0  570        16      1.10     2.33     6.45 4711.43         5.00      True
   1 Factorial    600.0  736         0      1.09     1.88     6.37 4889.23         5.00      True
   2    ArtVoc    480.0  584         2      2.24     4.88     6.47 4778.22         5.00      True
[... 370 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; tail -c +29001 d2.txt | head -c 29500
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; diff <(sed -n '/fig4c-myelin/,$p' dev.log) <(sed -n '/fig4c-myelin/,$p' dev2.log) | head -20
```

```
2   2             2

######## 35 claim:fig3a-lip-tongue-somatotopy
                          zc            z        tongue lower
contrast                 lip tongue   lip tongue             
map       reading peak                                       
deposited a       L     40.0   28.0  5.90   6.44         True
                  R     36.0   30.0  5.76   6.92         True
          b       L     40.0   28.0  5.90   6.44         True
                  R     36.0   30.0  5.76   6.92         True
gamma     a       L     44.0   34.0  6.17   6.16         True
                  R     40.0   28.0  6.38   6.64         True
          b       L     44.0   34.0  6.17   6.16         True
                  R     40.0   28.0  6.38   6.64         True
dgamma    a       L     44.0   30.0  6.11   6.17         True
                  R     40.0   28.0  6.34   6.77         True
          b       L     44.0   30.0  6.11   6.17         True
                  R     40.0   28.0  6.34   6.67         True

######## 38 claim:tables1-lip-tongue-peaks
[... 316 more lines not kept]
```

```
Shell cwd was reset to
```

**Agent**

The microstructure results are identical under both helpers, and the group results changed only slightly. I'll re-read the exact criteria for the borderline claims before fixing outcomes.

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open("claims/eichert-2020.yaml").read()
ids="fig1c-breathing-shape figs1-breathing-dorsal-gyral figs1-vowel-gyral-is-breathing figs2-sma-larynx figs2-cerebellum-larynx fig4a-ventral-larynx-variable reliability-across-tasks fig4c-boundary-more-ventral-right lda-larynx-weights lda-larynx-accuracy fig5b-thickness-variability tables1-vowel-peaks maxima-below-threshold fig3a-vowel-connected fig2a-vocalization-two-regions fig3b-tongue-lip-overlap fig3b-vowel-count-map".split()
P=re.split(r"(?m)^- id: ",t)
print(P[0][:3500]); 
for p in P[1:]:
    if p.split("\n")[0].strip() in ids: print("- id:",p)
print([p.split("\n")[0] for p in P[1:]])
E
grep -n "O1\|O2\|O3\|O4\|M7\|M8" claims/eichert-2020.yaml | cut -c1-160 | head -40
```

```
<persisted-output>
Output too large (33.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f70699c1-85b4-4a20-86ed-36b09d49d295/tool-results/bhxqt1j6x.txt

Preview (first 2KB):
# Claims for Eichert, Papp, Mars & Watkins (2020), "Mapping Human Laryngeal Motor Cortex during
# Vocalization", Cerebral Cortex, doi:10.1093/cercor/bhaa182, on OpenNeuro ds002634.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC7610685, JATS flattened to text: main text,
# Methods, legends) and the supplement (EMS122731-supplement-Supplementary_Data.docx: Figures S1 to
# S3, Table S1, ROI definitions). The images of main Figures 1 to 5 were not supplied; what is said of
# them comes from the text and legends. The supplement is not in the text the quote checker reads, so
# findings stated only there carry an "inferred" note, or, where the main text states part of the
# finding, a quote of that part with the supplement named under source.
#
# Code read: git.fmrib.ox.ac.uk/neichert/project_larynx at 844974f (single commit, 2020-07-07):
# breathing traces, audio scoring, count maps (func_task_surf.sh), individual peaks (func_ROIs.sh),
# reliability, MPM surface mapping, Figure 5 values (func_plot_MPM_values.py), statistics
# (mpm_stats.r). It holds no FEAT design files, no ROI masks, no script that reads values out at the
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; sed -n '/######## 11[0-2]/,/######## 114/p;/######## 12[89]/,$p' dev2.log | cut -c1-600 | head -30; grep -n -i "excluded\|exclusion\|one subject" paper/*.txt | cut -c1-300 | head; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f70699c1-85b4-4a20-86ed-36b09d49d295/tool-results/bhxqt1j6x.txt",
 "offset": 25
}
```

```
25	# - 20 adults (12 female, 18 to 40 years, 5 left-handed). MPM data of one subject were excluded for
26	#   motion (the code drops subject 19 from all Figure 5 analyses), so n = 19 in Figure 5.
27	# - Task 1, syllable production (Factorial): 750 volumes, 10 min. Overt speech, silent mouthing, vowel
28	#   production, covert speech; 22 s blocks (four cycles of 1.5 s inhale and 4 s exhale), each followed
29	#   by 8 s rest with normal breathing; five blocks per condition.
30	# - Task 2, basic localizer (ArtVoc): 600 volumes, 8 min. Tongue retraction, lip protrusion, vowel /i/,
31	#   breathing only; same timing; four blocks per condition.
32	# - Hand localizer: a phonological and semantic judgement task of 9 min with right-hand button presses.
33	#   The code (timing_file_to_BIDS_events.py) names three conditions: phonological, semantic and visual.
34	# - fMRI: 3 T, TR 0.8 s, multiband 6, 2.4 mm, with fieldmap. Structural: T1w and T2w at 1 mm; MPM
35	#   (PDw, MTw, T1w multi-echo, with B1 and B0 maps) at 1 mm.
36	# - Respiratory belt and pulse (500 Hz); audio recordings in both vocal tasks (22050 Hz).
37	#
38	# Shared methods, cited in the criteria by letter.
39	# M1 First level (Methods, fMRI Data Analysis): FSL FEAT; MCFLIRT, BET, 5 mm FWHM smoothing, grand-mean
40	#    scaling, 90 s high-pass, fieldmap unwarping; FILM GLM with motion parameters and one regressor per
41	#    outlier volume from fsl_motion_outliers. Rest is the unmodelled baseline.
42	# M2 Contrasts (same section). Articulation = (overt - vowel) + (mouthing - covert). Vocalization =
43	#    (overt - mouthing) + (vowel - covert). Task 2: tongue, lip and vowel, each minus breathing only.
44	#  
[... 353 more lines not kept]
```

**Agent**

The criteria settle the outcomes. Before writing, I'll check the README passages I plan to cite as findings and how the claims list is worded.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import sys; sys.path.insert(0,"entries/eichert-2020")
import larynx as L
f=L.files(); r=[n for n in f if "readme" in n.lower()]; print(r)
for n in r: print(n,"\n",L.get(n).decode()[:7000])
print(L.get("dataset_description.json").decode()[:1500]); print(L.get("sub-01/fmap/sub-01_phasediff.json").decode()[:900])
print([n for n in f if n.count("/")==0]); print(sorted({"/".join(n.split("/")[:-1]).replace("sub-01","sub-XX") for n in f if "sub-01" in n or "/sub-" not in n})[:60])
E
sed -n '/^- id: audio-comp/,/^- id: fig1c-four/p;/^- id: tables1-hand/,/^- id: fig3a-tongue-ov/p' claims/eichert-2020.yaml
```

**Agent calls Bash**

```bash
sed -n 38,112p claims/eichert-2020.yaml; head -60 entries/eichert-2020/larynx.py | cut -c1-260; git log --format=%an -3; ls papers/datasets | grep -i eich && cat papers/datasets/eichert-2020.yaml; grep -n "data:" claims/eichert-2020.yaml | sort | uniq -c | head
```

```
['README']
README 
 # General information:
- Data in this repository has been acquired as part of Nicole Eichert's PhD project at the University of Oxford, which was supervised by Rogier B. Mars and Kate E. Watkins.

- Funding for this project was provided by the Wellcome Trust [203730/Z/16/Z]

- Data in this repository has been used in multiple projects that involved different collaborators. For project-specific authorship and acknowledgements, please refer to the relevant references.

- Main data papers:
    - Eichert N, Robinson EC, Bryant KL, Jbabdi S, Jenkinson M, Li L, Krug K, Watkins KE, Mars RB. 2020. Cross-species cortical alignment identifies different types of anatomical reorganization in the primate temporal lobe. eLife 9. doi:10.7554/eLife.53232
    - Eichert N, Papp D, Mars RB, Watkins KE. 2020. Mapping Human Laryngeal Motor Cortex during Vocalization. Cerebral Cortex 30:6254–6269. doi:10.1093/cercor/bhaa182
    - Eichert N, Watkins KE, Mars RB, Petrides M. 2020. Morphological and functional variability in central and subcentral motor cortex of the human brain. Brain Structure and Function (accepted). doi:10.1007/s00429-020-02180-w

- not all scripts in the related code repositories run directly on the OpenNeuro dataset because it does not contain all intermediate data

- all missing intermediate data can, in principle, be reconstructed using the provided code, but file paths might have to be adapted

# Data related to Eichert et al. 2020 eLife:
- related processing code and result scene files can be found at [https://git.fmrib.ox.ac.uk/neichert/project_msm](https://git.fmrib.ox.ac.uk/neichert/project_msm/-/tree/master/)
[... 138 more lines not kept]
```

```
# Shared methods, cited in the criteria by letter.
# M1 First level (Methods, fMRI Data Analysis): FSL FEAT; MCFLIRT, BET, 5 mm FWHM smoothing, grand-mean
#    scaling, 90 s high-pass, fieldmap unwarping; FILM GLM with motion parameters and one regressor per
#    outlier volume from fsl_motion_outliers. Rest is the unmodelled baseline.
# M2 Contrasts (same section). Articulation = (overt - vowel) + (mouthing - covert). Vocalization =
#    (overt - mouthing) + (vowel - covert). Task 2: tongue, lip and vowel, each minus breathing only.
#    Hand: all button-press conditions against rest. Figure S1 also has each condition against rest.
# M3 Group maps (Methods, Volumetric Group Average Activation Maps): FLIRT and FNIRT to MNI152 2 mm,
#    FLAME stage 1 mixed effects, voxelwise z > 3.5 uncorrected. "Separate" means that the two peaks
#    are in different suprathreshold clusters (26-neighbour connectivity, the FSL cluster default, a
#    standard choice).
# M4 Count maps (Methods, Surface Group Count Maps): each subject's z map thresholded voxelwise at P <
#    0.05 corrected (ptoz with the resel count in func_task_surf.sh), projected to the native
#    midthickness surface, resampled to 32k fs_LR, binarized, summed, shown at n > 4 subjects. The code
#    projects and resamples the z map first and thresholds afterwards; that order is a variant.
# M5 Individual maxima (Methods, Individual Surface Activation Maxima; supplement, Regions-of-interest):
#    voxel of highest uncorrected z in an ROI in functional space. Hand, lip, tongue: FreeSurfer
#    Destrieux central sulcus. Dorsal larynx: that ROI between MNI z = 30 and 50. Ventral larynx: a
#    hand-drawn ROI (O4). Larynx maxima come from the vocalization contrast, with a sphere around the
#    subject's tongue maximum masked out (O5). The maximum is mapped to the native surface, smoothed at
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "openneuro\|ds002634" paper/*.txt | cut -c1-500; . $TMPDIR/w/v/bin/activate; python - <<'E'
import os
p="entries/eichert-2020/larynx.py"; s=open(p).read()
s=s.replace("def stream(n,skip=NDISC):\n","def stream(n,skip=NDISC):\n    \"\"\"the BOLD volumes after the first skip, decompressed as they arrive; a broken connection starts the file again\"\"\"\n    for i in range(4):\n        try: return _stream(n,skip)\n        except (requests.RequestException,AssertionError,StopIteration,zlib.error):\n            if i==3: raise\n            time.sleep(5*2**i)\ndef _stream(n,skip):\n",1)
s=s.replace("r=requests.get(files()[n][\"urls\"][0],stream=True)","r=requests.get(files()[n][\"urls\"][0],stream=True,timeout=300)")
open(p,"w").write(s)
q=os.environ["TMPDIR"]+"/w/nb/cells.py"; c=open(q).read()
a=c.index("n = L.nib.Nifti1Header"); b=c.index("''')",a)
c=c[:a]+'''vols = {t: {round(r["dur"]/.8) + 25 for k, r in R.items() if k[1] == t} for t in ev}
print("Volumes in the files:", vols, "| last event ends after", {t: {round((e.onset + e.duration).max()/.8) for e in ev[t].values()} for t in ev}, "volumes; the difference is the 25 volumes to discard")
print("README:", [l for l in L.get("README").decode().splitlines() if "25 volumes" in l][0]); print("events.json:", L.get("task-ArtVoc_events.json").decode())
'''+c[b:]
c=c.replace('''csv["s"] = [ORDER[p] for p in csv.pos]
''','''csv["s"] = [ORDER[p] for p in csv.pos]
print("Microstructure maps deposited for the subject with no rows:", [n.split("/")[-1] for n in files if f"sub-{OUT[0]:02d}" in n and any(k in n for k in (".MT.", ".R1.", ".R2."))], "| README lines that mention an exclusion:", [l for l in L.get("README").decode().splitlines() if "exclu" in l.lower()])
''')
c=c.replace('''md(\'\'\'
## Which subject the paper left out''','''code("finding-readme-paths",\'\'\'
import re
txt = L.get("README").decode(); paths = sorted(set(re.findall(r"`(/?(?:derivatives|sub-)[^`*]+)`", txt))); fill = lambda p: p.strip("/").replace("{sub}", "01").replace("{hemi}", "L").replace("{task}", "ArtVoc").replace("{contrast}", "lip")
for p in paths: q = fill(p); print("found  " if any(n == q or n.startswith(q + "/") for n in files) else "MISSING", p)
j = L.json.loads(L.get("sub-01/fmap/sub-01_phasediff.json")); print("\\\\nphasediff.json echo times:", repr(j["EchoTime1"]), repr(j["EchoTime2"]), "(text, where BIDS asks for numbers) | participants.tsv in the snapshot:", "participants.tsv" in files)
\'\'\')
md(\'\'\'
## Which subject the paper left out''')
c=c.replace("{h: round(np.mean([m.emm(roi=r, h=h) for r in LAR[:3]]) - m.emm(roi=\"ventral_larynx\", h=h), 2) for h in \"LR\"}","{h: round(float(np.mean([m.emm(roi=r, h=h) for r in LAR[:3]]) - m.emm(roi=\"ventral_larynx\", h=h)), 2) for h in \"LR\"}")
c=c.replace("{k: round(m.anova().F[\"roi\"], 2)","{k: round(float(m.anova().F[\"roi\"]), 2)").replace("STG = [l for l in","STG = [str(l) for l in")
open(q,"w").write(c)
E
cat > $TMPDIR/w/nb/one.py <<'E'
import sys; from dev2 import *
want=sys.argv[1].split(","); ns={"__name__":"nb"}
ns.update(R={})
for k,t,s in C[:2]: 
    if k=="code": exec(s.replace("AN, R = L.pool_all(SUBS, template, brain)","AN,R={},{}").split("A = L.atlas")[0],ns)
for k,t,s in C:
    if t in want: print("##",t); exec(s,ns)
E
cd $TMPDIR/w/nb; python one.py finding-readme-paths
```

Result: not kept, because it reads the paper's text.

**Agent**

Next, the results text. It's one source that feeds the notebook, the README and the attempt record, so the three can't drift apart.

**Agent calls Bash**

```bash
cd  grep -n -i "data availab\|repository\|are available\|made available" paper/*.txt | cut -c1-500; cat > $TMPDIR/w/nb/results.py <<'E'
# claim -> (outcome, text for notebook and notes, dict(measured, deviations, assumed, blocked_by))
MAPD="The outcome is read from the group map the authors deposited (their FEAT and FLAME output); this entry's re-analysis from the raw BOLD replaces FSL by Python code and ANTs and is shown beside it."
CNTD="The outcome is read from the authors' deposited count map on the 32k fs_LR mesh; the counts from the raw BOLD, made with substitutes for FSL, are shown beside it."
O2D="Assumed that a printed maximum is the local maximum nearest the printed coordinate (reading O2 b), because the paper reports a dorsal and a ventral peak within one strip and does not say how it bounded the search. The highest voxel of the strip (reading a) is shown too."
FSL="First-level and individual analyses use Python and ANTs in place of FSL (own motion correction, FILM-style prewhitening, boundary-based registration to the deposited surfaces, SyN in place of FNIRT), as FSL cannot be installed in a locked environment from PyPI."
HRF="The paper names no haemodynamic response. FEAT's default gamma with temporal derivative is the main analysis and a double gamma is the second reading (O1)."
S16="The subject the paper excludes for motion blur is taken to be sub-16, the only one with no rows in the authors' value table; the code calls it 19."
LMMD="The mixed model is fitted by REML with Satterthwaite degrees of freedom in Python in place of lmerTest and emmeans."
DEST="Regions are Destrieux labels carried to MNI space from the fs_LR average surface, a standard substitute for the FreeSurfer volume."
R={}
def r(k,o,t,**kw): R[k]=(o," ".join(t.split()),kw)
B="blocked"; Y="reproduced"; P="partially_reproduced"; N="not_reproduced"
r("audio-compliance",B,"The claim is scored by listening to the audio recorded in each block. The snapshot has no audio file, and the authors' code repository holds the scoring script without recordings or scores. The breathing belt recordings that are deposited do not show whether a subject vocalized.",blocked_by="data_missing")
r("tables1-hand-peak",B,"The hand localizer (the Judgement task, 9 min) has no BOLD run, events file or group map in the snapshot; only its pulse train in the Biopac files and the individual hand peak patches are there. A group maximum cannot be made from the patches.",blocked_by="data_missing")
r("fig1c-four-breathing-cycles",Y,"The group mean trace has four peaks within the first 22 s in all eight conditions, near 2, 7.5, 13 and 18.5 s. By subject, 15 to 20 of 20 traces per condition have exactly four peaks.",deviations=["A peak needs a prominence of a tenth of the trace's range, a standard choice; the paper counts by eye."])
r("fig1c-breathing-shape",N,"Vowel production is not the most gradual condition of the localizer under either reading. Its steepest fall is 0.567 per s, against 0.502 (tongue), 0.549 (lip) and 0.665 (breathing only), and its fall lasts 3.67 s against 3.73 s for the tongue. The second difference holds under (a) only. All four syllable conditions fall less steeply than the localizer mean (0.474 to 0.536 against 0.571), but under (b) covert speech falls faster (3.43 s against 3.52 s). When each fall is divided by its own height, both differences hold (vowel 0.595, others 0.605 to 0.692), so what the paper saw may be the shape relative to its amplitude. Giving sub-06 the common block order, as the authors' code does, changes no comparison with the localizer mean.",deviations=["The paper judged the traces by eye. The two measures are those of the criterion; the amplitude-relative one is a variant chosen here.","sub-06's own block order is used in the syllable task; the authors' code applies one order to every subject."])
r("fig2a-vocalization-two-regions",Y,"In the authors' map both hemispheres have a suprathreshold dorsal peak (z 4.14 left, 3.89 right) and a more anterior ventral peak (4.86 and 4.58) in different clusters, with the peaks nearest the printed coordinates. With the highest voxel of the strip, the right dorsal maximum is on the precentral gyrus at (54, 8, 48), so the ventral one is no longer anterior to it. The re-analysis from raw BOLD also separates the clusters in both hemispheres with the gamma response; with the double gamma they join on the left.",assumed=True,deviations=[MAPD,O2D,HRF,DEST])
r("tables1-vocalization-peaks",Y,"The local maxima nearest the printed coordinates are at (-40, -14, 38), (42, -12, 38), (-58, -2, 18) and (58, -4, 16), all within 5 mm on every axis, and all four are within tolerance in both re-analyses too. With the highest voxel of the strip 3 of 4 match, as the right dorsal maximum moves to (54, 8, 48). Limiting the dorsal search to the central sulcus, where the Results place the region, brings it back to (42, -12, 38).",measured=[-40,-14,38,42,-12,38,-58,-2,18,58,-4,16],assumed=True,deviations=[MAPD,O2D])
r("fig2a-vocalization-auditory",Y,"The superior temporal gyrus holds 589 voxels above z 3.5 on the left and 958 on the right (highest z 5.68 and 6.81). The re-analyses give 621 and 754, and 693 and 812.",deviations=[MAPD,DEST])
r("fig2a-articulation-midportion",Y,"The maxima of the authors' map are at (-50, -12, 32) and (54, -2, 32), z 6.45 and 6.83, exactly as printed, under both readings. The re-analyses are within 5 mm on every axis as well.",measured=[-50,-12,32,54,-2,32],deviations=[MAPD,DEST])
r("fig2b-articulation-overlap",Y,"The highest count in the central sulcus is 19 subjects, on the left at (-50, -12, 28); the right reaches 16. The counts from the raw BOLD give 19 and 15 with either response function.",measured=19,deviations=[CNTD])
r("fig2b-vocalization-count-map",Y,"In both hemispheres the deposited count map has a dorsal and a ventral cluster above n = 4 that do not touch (maxima 9 and 8 left, 10 and 10 right). The vocalization maximum is 9 and 10 against 19 and 16 for articulation. The median activated area, from the raw BOLD, is 134 against 610 mm2 on the left and 145 against 477 mm2 on the right; it is smaller for vocalization in 17 and 15 of 20 subjects.",deviations=[CNTD,"The areas come from the raw BOLD re-analysis, as no individual z map is deposited.",FSL,HRF])
r("fig3a-lip-tongue-somatotopy",Y,"The tongue maximum is lower than the lip maximum in both hemispheres (z 28 against 40 left, 30 against 36 right), under both readings and in both re-analyses.",deviations=[MAPD,DEST])
r("tables1-lip-tongue-peaks",Y,"The maxima are at (-46, -12, 40) and (50, -8, 36) for the lips and (-50, -10, 28) and (56, -4, 30) for the tongue, all within tolerance under both readings. The re-analysis with the gamma response puts the left tongue maximum 6 mm too high (3 of 4 within tolerance); with the double gamma all four match.",measured=[-46,-12,40,50,-8,36,-50,-10,28,56,-4,30],deviations=[MAPD,DEST])
r("fig3a-tongue-overlaps-articulation",Y,"In the strip the two maps share 1291 voxels on the left and 1013 on the right (Dice 0.74 and 0.73), and each maximum is suprathreshold in the other map (z 5.34 to 6.55).",deviations=[MAPD,DEST])
r("fig3a-vowel-regions",Y,"In both hemispheres vowel production has voxels above z 3.5 in the dorsal central sulcus (139 left, 41 right), the dorsal precentral gyrus (36, 87), the ventral precentral or subcentral gyrus (65, 139) and the superior temporal gyrus (699, 764). Both re-analyses agree.",deviations=[MAPD,DEST])
r("fig3a-vowel-connected",Y,"The dorsal and ventral vowel peaks are in one cluster in both hemispheres (reading a, so b as well), and the ventral central sulcus holds 130 and 67 voxels above z 3.5. In the re-analyses they are connected in both hemispheres too, except with the double gamma response and the highest voxel of the strip.",deviations=[MAPD,DEST])
r("tables1-vowel-peaks",P,"Three of four maxima are within tolerance. The nearest local maximum on the left ventral side is at (-52, -6, 26), 9.4 mm from the printed (-58, -2, 20), where the authors' own map has z 4.74 and no maximum. With the highest voxel of the strip only the left dorsal maximum matches and three of four are within 10 mm. Both re-analyses give the same counts within tolerance.",measured=[-42,-16,40,50,-6,40,-52,-6,26,58,-4,18],assumed=True,deviations=[MAPD,O2D])
r("fig3b-tongue-lip-overlap",Y,"The tongue map reaches 20 subjects in both hemispheres and the lip map 15 on the right and 14 on the left. The counts from the raw BOLD reach 19 and 15 with the gamma response, and 18 and 13 with the double gamma.",measured=[20,15],deviations=[CNTD])
r("fig3b-vowel-count-map",Y,"The dorsal and ventral clusters are present and separate in both hemispheres, and the maximum over the strip is 10 subjects (paper 11), in the right dorsal region at (55, -4, 44). The left reaches 9. In the counts from the raw BOLD the clusters are separate too with the gamma response, but the maximum is 9 on the left ventral side and the right dorsal region reaches 7.",measured=10,deviations=[CNTD])
r("figs1-breathing-dorsal-gyral",P,"By subject counts (reading b) both contrasts activate the right dorsal precentral gyrus, with either response function: breathing only reaches 8 or 9 subjects and covert speech 8 or 5. The breathing maximum is not within 5 mm of (55, 0, 43); it lies at about (46, 4, 50), with the ties settled by the group z. In the group map (reading a) the breathing maximum is at (50, 0, 44), within tolerance, but its z is 2.60, or 3.49 at (48, 0, 44) with the double gamma, below 3.5. Covert speech passes 3.5 (z 4.47 and 4.62).",measured=[46,4,50],deviations=["No map against rest is deposited, so the test rests on the re-analysis from raw BOLD.",FSL,HRF,DEST])
r("figs1-vowel-gyral-is-breathing",N,"The gyral activity does not go away when vowel production is compared with breathing only. In the group maps it is higher then than against rest (z 4.51 against 3.82), the authors' deposited map has z 4.60 there, and their count map reaches 10 subjects on the gyrus and 9 in the sulcus. In the counts from the raw BOLD the gyrus reaches 7 subjects in both contrasts, over fewer vertices against breathing only (31 against 42). With the double gamma the count falls from 7 to 5, still above threshold, which would make the claim partially reproduced. A sulcal count maximum within tolerance is there, at (45, -11, 40). This agrees with the paper's own Results and Table S1, which report the gyral peak for this contrast, and not with its Discussion.",measured=[45,-11,40],assumed=True,deviations=["Assumed FEAT's default gamma response with temporal derivative, the default of the software the paper names; it and the double gamma fit the authors' deposited maps equally well (r 0.89 to 0.94 for both). With the double gamma the outcome would be partially reproduced.","No map against rest is deposited, so that contrast rests on the re-analysis from raw BOLD.",FSL,DEST])
r("figs2-sma-larynx",P,"Both maxima are within tolerance, (2, 6, 66) for vocalization and (0, 4, 64) for the vowel, and both are anterior and dorsal to the lip (-4, -2, 58) and tongue (-6, 0, 54) maxima. Vocalization has one cluster at z > 2. The vowel has one of 113 voxels and a second of a single voxel, so the criterion's single cluster fails by one voxel in the authors' map. In the re-analyses each contrast has one cluster; the vocalization maximum has z 2.86 and does not reach 3.5 in any map.",measured=[6,66,4,64],deviations=[MAPD,"The SMA is the Harvard-Oxford supplementary motor label, a standard choice named in the criterion."])
r("figs2-cerebellum-larynx",Y,"In the authors' maps both contrasts have local maxima exactly at the four printed places, all in left lobule VI, and the lip and tongue maxima (z -20) lie between them. The two maxima are in one cluster in every case, so the claim holds under reading (b) and not (a). In the re-analyses all four maxima are within tolerance, but the lip or tongue maximum does not lie between them.",measured=[-16,-24,-16,-24],assumed=True,deviations=[MAPD,"Assumed that two representations means two local maxima in one cluster (reading b): the authors' own maps have one cluster at the paper's threshold, so separate clusters cannot be what was meant.","The left cerebellum is taken from the Diedrichsen atlas."])
r("fig4a-ventral-larynx-variable",P,"By geodesic distance to the most central subject the left ventral larynx has the largest spread, 14.1 mm, before the left lip at 13.0 mm. By distance to the centroid in MNI space the left hand is a little larger (7.90 against 7.84 mm). On the right the lip has the largest geodesic spread, 11.4 against 10.6 mm. In a variant that carries the peaks to the average surface through MNI space, the left hand is largest (11.3 mm) and the left ventral larynx third (9.6 mm).",deviations=["The subjects' registration spheres are not deposited, so reading (a) uses the authors' deposited table of geodesic distances between subjects' maxima, with the subject nearest all others as the central vertex."])
r("maxima-below-threshold",Y,"The larynx maximum is below the corrected threshold in 6 and 4 subjects dorsally (left, right) and 5 and 3 ventrally, against 6, 5, 5 and 4 in the paper. With the double gamma the counts are 8, 5, 6 and 3, also within tolerance. No lip or tongue maximum is below threshold with the gamma response; with the double gamma 2 right lip and 1 right tongue maxima are. The hand is not tested, as its task is not deposited.",deviations=["The left hand count is not tested; the hand localizer is not in the dataset.","The values are counts from this entry's individual z maps, as none is deposited.",FSL,HRF,"The authors' deposited ventral ROIs, dorsal mask and sulcal labels are used."])
r("reliability-across-tasks",P,"Three of six medians are below 10 mm: dorsal larynx right 5.1, tongue left 8.5 and right 6.7. Dorsal larynx left is 17.6, ventral larynx left 12.0 and right 10.2 mm. The number is also three with the double gamma, and three to five with the Destrieux sulcus. Two of the failing medians are within 2 mm of the limit, but the left dorsal larynx is not.",deviations=["The maxima come from this entry's individual z maps, as only one set of peaks is deposited and not one per task.",FSL,HRF])
r("fig4c-myelin-maps",Y,"In all four maps and both hemispheres the central sulcus, precentral and postcentral gyri are higher than the rest of cortex, taken together and one by one (for example T1w/T2w 0.304 against 0.276 left, MT 0.939 against 0.846 right).",deviations=["The authors' deposited group average maps are used as they are."])
r("fig4c-boundary-more-ventral-right",P,"By the steepest gradient the right boundary is lower in 4 of 5 maps (MT 23 against 25 mm, R1 21 against 27, R2* 9 against 17, thickness 21 against 29) and higher in T1w/T2w (17 against 7 mm). By the half-way value it is lower in 2 of 5. Other step sizes and smoothing give 3 or 4 maps under (a) and 2 or 3 under (b). T1w/T2w goes the other way in every variant.",deviations=["The paper places the boundary by eye. The profile along MNI z and its limits were chosen here."])
r("fig4b-thickness-pattern",Y,"The posterior bank (areas 3a and 3b) averages 2.08 mm on the left and 1.96 mm on the right, against 2.75 and 2.74 mm on the anterior bank (4a and 4p) and 2.78 and 2.84 mm on the precentral gyrus.",deviations=["The banks are told apart by FreeSurfer's Brodmann area labels on fsaverage, an input from outside the dataset."])
r("fig5a-ventral-larynx-lower-myelin",Y,"The effect of ROI has F = 53.4, p = 2e-30 (paper F = 60.69). The ventral larynx is lower than each other ROI (0.72 to 1.08 z, adjusted p below 1e-8 in every variant). The authors' own z-scores through the same model give F = 60.6.",deviations=[LMMD,S16,"The denominator degrees of freedom are 558 (Satterthwaite) on 608 rows, where the paper prints 600."])
r("fig5a-dorsal-larynx-like-articulators",N,"The dorsal larynx is higher than the lip, by 0.36 z with adjusted p = 0.0006. The dorsal larynx and tongue (p = 0.46) and the lip and tongue (p = 0.07) do not differ. The authors' own deposited z-scores give the same, 0.34 z with p = 0.0008, so the difference is not due to this entry's values. All five variants have the dorsal larynx above the lip (p 0.0006 to 0.0031).",deviations=[LMMD,S16])
r("fig5a-right-hemisphere-higher",Y,"The effect of hemisphere has F = 37.9, p = 1.4e-09 (paper F = 43.54), with the right 0.41 z higher. The authors' z-scores give F = 44.6. The effect comes from R1, MT and R2*; T1w/T2w is slightly lower on the right (-0.08 against 0.03 z).",deviations=[LMMD,S16])
r("fig5a-roi-hemisphere-interaction",Y,"The interaction has F = 5.28, p = 0.0014 (paper F = 3.93, p = 0.009; the authors' z-scores give F = 3.91, p = 0.0088). The ventral larynx is 1.14 z below the mean of the other three on the right and 0.70 z on the left.",deviations=[LMMD,S16])
r("fig5b-thickness-variability",Y,"The standard deviation over the 19 subjects is lower on the right for the dorsal larynx (0.44 against 0.62 mm), lip (0.49 against 0.74) and tongue (0.49 against 0.60), and for the three together (0.46 against 0.66). The left hand has 0.59 mm.",deviations=[S16,"The standard deviation is a standard choice named in the criterion; the paper gives no measure."])
r("fig5b-ventral-larynx-thinner",Y,"The effect of ROI is F = 2.53, p = 0.0608 on 128 maxima, and the ventral larynx is the thinnest ROI (2.61 mm against 2.74 to 2.82), with p = 0.068 against the tongue. These match the printed F = 2.53, p < 0.061 and p < 0.068. The other two comparisons with the ventral larynx have p = 0.14 and 0.46. Dropping sub-19 in place of sub-16 gives F = 3.74, p = 0.013, which supports sub-16 as the excluded subject.",deviations=[LMMD,S16])
r("fig5b-thickness-no-hemisphere-effect",Y,"The effect of hemisphere is F = 0.81, p = 0.37, with the right 0.06 mm thinner.",deviations=[LMMD,S16])
r("clean-ventral-larynx-lower-myelin",Y,"After the maxima thinner than 2 mm are removed the effect of ROI is F = 64.6, up from 53.4 (paper 73.62 and 60.69), and the ventral larynx is lower than each other ROI (0.90 to 1.21 z, adjusted p below 0.0001). The authors' z-scores give F = 73.4.",deviations=[LMMD,S16])
r("clean-right-hemisphere-higher",Y,"The effect of hemisphere is F = 17.1, p = 4e-05, with the right 0.29 z higher (paper F = 20.81; the authors' z-scores give 21.3). It is weaker than before exclusion, in the paper's numbers too, although the text calls it stronger.",deviations=[LMMD,S16])
r("clean-no-interaction",N,"The interaction is still significant with the values read here from the deposited maps, F = 3.21, p = 0.023 (paper F = 2.26, p = 0.08). The result is fragile. The authors' own z-scores give F = 2.23, p = 0.083, as printed, and taking the value at the central vertex of each patch gives p = 0.063. The two sets of values correlate at 0.99, so small differences in how a patch is averaged decide it. The interaction is weaker than before exclusion in both sources.",deviations=[LMMD,S16,"The values are means of the deposited native maps in the deposited patches; the script that made the authors' values is not in their repository."])
r("fig5c-ventral-larynx-most-dissimilar",Y,"The ventral larynx has the largest mean distance to the other ROIs (1.87 with the hand, others 1.11 to 1.25; 1.84 without it, others 1.16 to 1.26) and is the most distant from each of them. R2* makes up 90% of the distance between the two larynx regions, as the maps are not on one scale; without R2* the order is the same.",deviations=[S16])
r("lda-larynx-accuracy",Y,"On the data it was fitted to, the classifier is right for 57 of 67 maxima, 0.851, just inside the tolerance (0.846). Leaving one subject out gives 0.791, and 5-fold cross-validation 0.836 (0.803 to 0.836 over five seeds), both below it; the majority class alone gives 0.552. The authors' z-scores give 0.851, 0.836 and 0.836. No reading reaches 0.94, and one model per hemisphere gives 0.84 and 0.89.",measured=0.851,deviations=[S16,"The paper does not say on which data accuracy was measured; the criterion accepts any of three readings, and it is met only by accuracy on the fitted data, which overstates performance on new subjects."])
r("lda-larynx-weights",P,"All weights are negative and MT has the largest (-1.52), but R1 (-0.68) comes after R2* (-0.82); T1w/T2w has -0.55. The printed weights are -2.82 (MT), -3.03 (R1), -0.47 (R2*) and -0.28 (T1w/T2w). The authors' z-scores give -1.68, -0.82, -0.82 and -0.71. MT stays in the two largest when any one subject is left out, but R1 is second in one case of 19.",deviations=[S16])
E
python3 - <<'E'
import sys,os,re; sys.path.insert(0,os.environ["TMPDIR"]+"/w/nb"); from results import R; from collections import Counter
ids=re.findall(r"(?m)^- id: (\S+)",open("claims/eichert-2020.yaml").read()); print(set(ids)^set(R),len(ids),Counter(v[0] for v in R.values()))
print([k for k in R if "—" in R[k][1] or " rather" in R[k][1]]); 
E
```

Result: not kept, because it reads the paper's text.

**Agent**

The outcomes cover all 41 claims: 28 reproduced, 7 partial, 4 not reproduced and 2 blocked. Next comes the build script, which writes the notebook, README, entry file and attempt record.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb/build.py <<'E'
import os,re,textwrap,json,sys,yaml,nbformat as nf
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); ROOT=""
E=ROOT+"entries/eichert-2020/"; NB="reproduce_eichert_2020.ipynb"
exec(open(W+"/cells.py").read()); from results import R; RUN=int(sys.argv[1]) if len(sys.argv)>1 else 40
ids=re.findall(r"(?m)^- id: (\S+)",open(ROOT+"claims/eichert-2020.yaml").read()); wr=lambda s,w=110:"\n".join(textwrap.wrap(s,w,break_long_words=False,break_on_hyphens=False))
word=lambda k:R[k][0].replace("_"," ")+(": data missing" if R[k][0]=="blocked" else "")
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
SRC={}
for k in ids:
    d=k.split("-")[0]
    SRC[k]="-" if R[k][0]=="blocked" else "raw Biopac recordings" if d=="fig1c" else "raw BOLD" if k in("figs1-breathing-dorsal-gyral","maxima-below-threshold","reliability-across-tasks") else "raw BOLD and deposited maps" if k in("figs1-vowel-gyral-is-breathing","fig2b-vocalization-count-map") else "deposited group maps" if d in("fig2a","fig2b","fig3a","fig3b","tables1","figs2") else "deposited peaks" if d=="fig4a" else "deposited average maps" if d in("fig4b","fig4c") else "deposited subject maps and peaks"
HEADER=f"""# Reproducing Eichert et al. (2020) from OpenNeuro ds002634

**Paper.** Eichert N, Papp D, Mars RB, Watkins KE (2020). Mapping Human Laryngeal Motor Cortex during Vocalization.
*Cerebral Cortex*. [doi:10.1093/cercor/bhaa182](https://doi.org/10.1093/cercor/bhaa182). The claims file was written from the full
text in PubMed Central (PMC7610685) and the supplement; the same text was used here.

**Dataset.** [OpenNeuro ds002634](https://openneuro.org/datasets/ds002634/versions/3.0.0), snapshot 3.0.0
(doi:10.18112/openneuro.ds002634.v3.0.0). The text of the paper names no snapshot. 3.0.0 is the newest of the six published, and
the only one that holds the individual activation peaks, the ventral ROIs and the individual sulcal labels that several claims need. Files are read
into memory from the address OpenNeuro pins to the snapshot, never from the bucket's unversioned keys.

**What the dataset holds.** 20 subjects with T1w, T2w, diffusion and field map images, BOLD for the two vocal tasks and Biopac recordings (breathing
belt, scanner pulses). The authors also deposited their group maps, surface count maps, individual peak patches, native surfaces and
microstructure maps, and the value tables behind Figure 5. The hand localizer, the audio recordings and the raw multi-parameter mapping images are not in it.

**How claims are judged.** Where the authors deposited the map a criterion names, that map decides, since it is the output of the paper's own
method. The same claim is then tested on group maps made here from the raw BOLD, under both response functions of reading O1. Where nothing is
deposited, the raw data decide. FSL cannot be installed from PyPI, so the re-analysis uses Python and ANTs; `larynx.py` says where each parameter comes from.

**Outside inputs.** The authors' code (git.fmrib.ox.ac.uk/neichert/project_larynx, commit 844974f) for method details; atlases and template from TemplateFlow, read by S3
object version (MNI152NLin6Asym, fsaverage and fs_LR surfaces, Destrieux, Harvard-Oxford and Diedrichsen atlases); Brodmann area labels of fsaverage from the
mne-data release fsaverage-1.1. They bring in no measurements.

**Random numbers.** Only the 5-fold cross-validation of `lda-larynx-accuracy` draws any. Its seed is the CRC-32 of `eichert-2020/lda-larynx-accuracy`, and it is repeated with 1000, 2000, 3000 and 4000 added.

| Claim | Data that decide | Status |
|---|---|---|
"""+"\n".join(f"| {k} | {SRC[k]} | {'blocked: data missing' if R[k][0]=='blocked' else 'tested'} |" for k in ids)
Fm="reproduce_eichert_2020.ipynb"
F=[ # kind, about, severity, cell, statement
("metadata_error","data","major","finding-events-clock","The event onsets of all 40 BOLD runs are counted from the 26th volume of the file, not from its first as BIDS defines them. The README says to discard the first 25 volumes (20 s) but not that the onsets already assume it, so a BIDS tool that reads the files as they are models every block 20 s early. The last event ends after 600 and 750 volumes in files of 625 and 775."),
("data_missing","data","major","finding-missing-data","The hand localizer (phonological and semantic judgement task, 9 min) has no BOLD run, events file or group map, the audio recordings of the two vocal tasks are missing, and the raw multi-parameter mapping images (PDw, MTw, T1w multi-echo, B1) are not deposited. The hand maximum of Table S1 and the vocal compliance of the subjects cannot be tested."),
("metadata_insufficient","data","major","finding-mpm-subject","The paper excludes the multi-parameter maps of one subject for motion blur. The dataset does not say which. It is sub-16, the only subject with no rows in the authors' value tables, and that subject's MT, R1 and R2* maps are deposited with no flag. The authors' code calls the subject 19."),
("identifier_missing","data","major","finding-mpm-subject","The value tables behind Figure 5 (mpm_ROIs_zvals.csv and the others in derivatives/group/mpm) have no subject column, and their 19 blocks of rows are not in the order of the subject numbers. The order had to be recovered by matching the values to the deposited maps (r = 0.99 when matched, 0.31 in numerical order)."),
("metadata_insufficient","data","minor","finding-mpm-subject","mpm_ROIs_zvals.csv includes a ROI named precentral that neither the README nor the paper describes, leaves out the hand, and lacks one row (T1w/T2w at the left tongue maximum of sub-20)."),
("data_missing","data","minor","finding-breathing-pickle","The README offers the breathing-traces.pkl files as the traces of Figure 1C, which shows both tasks. The three files opened here hold only the 16 blocks of the basic localizer. The syllable task has to be cut from the raw Biopac files, which are complete."),
("metadata_error","data","minor","finding-readme-paths","Several paths in the README do not exist in the snapshot, among them derivatives/sub-XX/mpm, derivatives/group/sulci with its two tables, and the names it gives for the sulcal labels, peak patches, ventral ROIs, count maps and Biopac files. The files are there under other names or folders, except that derivatives/group/sulci and the subject mpm folders do not exist."),
("metadata_error","data","minor","finding-readme-paths","The echo times in the phasediff.json files are text where BIDS asks for numbers, so software that takes their difference fails until they are converted. There is no participants.tsv, so the age, sex and handedness the paper reports are not in the dataset."),
("paper_inconsistency","paper",None,"claim:fig5a-dorsal-larynx-like-articulators","The Results say that the dorsal larynx, lip and tongue do not differ in the myelin-related values. The authors' own deposited z-scores, in their own model, give the dorsal larynx higher than the lip (0.34 z, Tukey-adjusted p = 0.0008), as this attempt's values do (p = 0.0006)."),
("paper_inconsistency","paper",None,"claim:figs1-vowel-gyral-is-breathing","The Discussion says that against breathing only just the sulcal part of the dorsal activity for vowel production remains, at (43, -13, 38). The Results and Table S1 report gyral activity for that contrast, with its maximum at (50, -6, 40), and the deposited maps show it (z 4.60 near (55, 0, 43), 10 of 20 subjects)."),
("paper_inconsistency","paper",None,"claim:clean-right-hemisphere-higher","The Results call the effects of ROI and hemisphere stronger after the exclusion of thin maxima. The F value of hemisphere falls, from 43.54 to 20.81 in the paper and from 37.9 to 17.1 here."),
("paper_inconsistency","paper",None,None,"The Methods say that values were z-scored in each map and each ROI, which would set every ROI mean to zero and leave no ROI effect. The code z-scores within each map over all ROIs, and only that gives the published results."),
("code_mismatch","paper",None,None,"beh_breathing.py applies one block order of the syllable task to every subject. sub-06 has its own order (six blocks differ, and its BOLD fits its own events file better), so six of its breathing traces are averaged under the wrong condition. The effect on the group mean is small."),
("code_mismatch","paper",None,None,"func_ROIs.sh, which finds the individual maxima, lacks a closing fi and does not run as published. It also masks a tongue sphere of 7 mm radius where the supplement gives a diameter of 7 voxels (16.8 mm)."),
("methods_unavailable","paper",None,"claim:figs1-vowel-gyral-is-breathing","Question to the authors. Which haemodynamic response function was used in FEAT, and were temporal derivatives added? Neither the paper nor the code says. FEAT's default gamma with temporal derivative was assumed. The choice changes the outcome of figs1-vowel-gyral-is-breathing only."),
("methods_unavailable","paper",None,"claim:tables1-vocalization-peaks","Question to the authors. How were the group maxima of Table S1 chosen, and what bounds the somatomotor strip? In the deposited vocalization map the highest right dorsal voxel is at (54, 8, 48), and in the vowel map there is no local maximum within 9 mm of the printed left ventral (-58, -2, 20). The local maximum nearest each printed coordinate was assumed."),
("methods_unavailable","paper",None,"claim:figs1-breathing-dorsal-gyral","Question to the authors. Which map and threshold gave the dorsal gyral peak for breathing at (55, 0, 43)? From the raw BOLD the group z there stays below the paper's threshold of 3.5."),
("methods_unavailable","paper",None,"claim:figs2-cerebellum-larynx","Question to the authors. What made the cerebellar activity two representations and the SMA activity one? In the deposited maps the cerebellar maxima are in one cluster at z > 3.5. Two local maxima in one cluster were assumed to count as two representations."),
("methods_unavailable","paper",None,"claim:lda-larynx-accuracy","Question to the authors. On which data was the classifier's accuracy of 0.94 measured, and was one model fitted to both hemispheres? The analysis is not in the code. Accuracy on the fitted data is 0.85 and by cross-validation 0.79 to 0.84, and neither the accuracy nor the order of the weights (R1 first) is recovered from the authors' own z-scores."),
]
tab="| Claim | Data that decide | Outcome |\n|---|---|---|\n"+"\n".join(f"| {k} | {SRC[k]} | {word(k)}{' (assumed)' if R[k][2].get('assumed') else ''} |" for k in ids)
SUMMARY=f"""## Summary

{wr(SENT)}

{tab}

"Assumed" marks an outcome that rests on a choice the paper leaves open, named in the claim's section.

**How the analysis differs from the paper's.**

- Claims on group and count maps are read from the authors' deposited maps. The re-analysis from raw BOLD replaces FSL with Python and ANTs. Its group maps
  correlate with the deposited ones at 0.89 to 0.94, and its individual maxima lie a median of 2 to 5 mm from the deposited patches.
- The response function is not in the paper; both readings are run.
- Peaks are the local maxima nearest the printed coordinates; the highest voxel of the strip is shown beside them.
- The mixed models are fitted in Python, with Satterthwaite degrees of freedom of 558, 465 and 105 where the paper prints 600, 480 and 120.
- The boundary, spread and breathing measures follow the criteria, as the paper judged these by eye.

**What was found about the dataset.**

"""+"\n".join(textwrap.fill(f[4],110,initial_indent="- ",subsequent_indent="  ",break_long_words=False,break_on_hyphens=False) for f in F if f[1]=="data")+"\n\n**What was found about the paper and its code.**\n\n"+"\n".join(textwrap.fill(f[4],110,initial_indent="- ",subsequent_indent="  ",break_long_words=False,break_on_hyphens=False) for f in F if f[1]=="paper")
cells=[]
for i,(k,t,s) in enumerate(C):
    s=s.replace("@HEADER@",HEADER).replace("@SUMMARY@",SUMMARY)
    if k=="res": s=wr(f"**Result: {word(s)}.** {R[s][1]}"+(" The outcome rests on an assumption: "+next(d for d in R[s][2]["deviations"] if d.startswith("Assumed"))[8:] if R[s][2].get("assumed") else "")); k="md"
    c=nf.v4.new_markdown_cell(s) if k=="md" else nf.v4.new_code_cell(s); c["id"]=f"c{i:03d}"
    if t: c.metadata["tags"]=[t]
    cells.append(c)
nb=nf.v4.new_notebook(cells=cells,metadata=dict(kernelspec=dict(name="python3",display_name="Python 3",language="python"),language_info=dict(name="python"))); nf.write(nb,E+NB)
open(E+"requirements.in","w").write("\n".join("aiohttp antspyx fsspec matplotlib nibabel numpy pandas requests scikit-image scikit-learn scipy".split())+"\n")
class D(yaml.SafeDumper): pass
D.increase_indent=lambda self,flow=False,indentless=False:yaml.SafeDumper.increase_indent(self,flow,False) if False else yaml.SafeDumper.increase_indent(self,flow,indentless)
dump=lambda o:yaml.dump(o,Dumper=D,sort_keys=False,allow_unicode=True,width=100)
old=yaml.safe_load(open(E+"entry.yaml")) if os.path.exists(E+"entry.yaml") else {}
ent=dict(schema_version=1,name="eichert-2020",type="reproduction",title="Laryngeal motor cortex during vocalization (Eichert et al. 2020)",description="Tests the findings of Eichert, Papp, Mars and Watkins (2020) on OpenNeuro ds002634. It checks the group and count maps of vocalization, articulation, lip, tongue and vowel production, the individual activation maxima and their microstructure, on the maps the authors deposited and on a re-analysis of the raw BOLD of 20 subjects. The hand localizer and the audio recordings are not in the dataset.",license="Apache-2.0",notebooks=[dict(path=NB,title="Reproducing Eichert et al. (2020) from OpenNeuro ds002634",runtime_minutes=RUN)],helpers=["larynx.py"],related=[dict(id="openneuro:ds002634/3.0.0",relation="uses_data"),dict(id="doi:10.1093/cercor/bhaa182",relation="reproduces")])
if "python" in old: ent["python"]=old["python"]
open(E+"entry.yaml","w").write(dump(ent))
st={m.group(1):" ".join(m.group(2).split()) for m in re.finditer(r"(?ms)^- id: (\S+)\n  statement: (.*?)\n  [a-z_]+:",open(ROOT+"claims/eichert-2020.yaml").read())}
cap=lambda k:word(k)[0].upper()+word(k)[1:]
open(E+"README.md","w").write(f"""# Eichert, Papp, Mars & Watkins (2020) from OpenNeuro ds002634

{wr("Tests the findings of [Eichert et al. (2020)](https://doi.org/10.1093/cercor/bhaa182) on [OpenNeuro ds002634](https://openneuro.org/datasets/ds002634/versions/3.0.0), snapshot 3.0.0. The dataset holds the BOLD runs of 20 subjects in two vocal tasks and the group maps, individual peaks and microstructure maps the authors made from them.",100)}

| Claim | What it states | Outcome |
|---|---|---|
"""+"\n".join(f"| {k} | {st[k]} | {cap(k)} |" for k in ids)+f"""

{wr(SENT,100)}

{wr("Where the authors deposited the map a claim is about, that map decides the outcome, and a re-analysis from the raw BOLD is shown beside it. The attempt record, with the reasons and the differences from the paper's method, is [`attempts/eichert-2020-01.yaml`](../../attempts/eichert-2020-01.yaml).",100)}

{wr("Checks made on the data: the clock of the events against the BOLD (they start at the 26th volume), sub-06's own block order, duplicate recordings by checksum (none), the direction of the field map, the raw breathing recordings against the deposited traces, the re-analysis against the authors' group maps and peaks, and the authors' value table against the deposited maps.",100)}

- `{NB}`: the analysis. It takes about {RUN} minutes, most of it streaming and modelling the 40 BOLD runs with four processes (up to 12 GB of memory).
- `larynx.py`: loading, motion correction, unwarping, registration, first-level and group models, surface measures and the mixed model. Other notebooks on this dataset can import it.
""")
O=[]
for k in ids:
    o,t,x=R[k]; d=dict(claim=k,outcome=o)
    if o=="blocked": d.update(blocked_by=x["blocked_by"],notes=t)
    else:
        d.update(notebook=NB,output=f"claim:{k}")
        if "measured" in x: d["measured"]=x["measured"]
        d["notes"]=t+(" The question is put to the authors in the findings." if x.get("assumed") else "")
        if x.get("deviations"): d["deviations"]=x["deviations"]
        if x.get("assumed"): d["assumed"]=True
    O.append(d)
FF=[]
for kind,ab,sev,cell,s in F:
    d=dict(kind=kind,about=ab,statement=s)
    if sev: d["severity"]=sev
    if cell: d.update(notebook=NB,output=cell)
    FF.append(d)
att=dict(schema_version=3,id="eichert-2020-01",datasets=[dict(archive="openneuro",id="ds002634",version="3.0.0",doi="10.18112/openneuro.ds002634.v3.0.0",relation="primary")],paper="doi:10.1093/cercor/bhaa182",date="2026-12-31",entry="eichert-2020",provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52914564455")),
 inputs=[dict(what="Method details the paper does not give (count maps, individual maxima, reliability, values at maxima, mixed model, breathing traces), read from the paper's code. No numbers are taken from it.",source="https://git.fmrib.ox.ac.uk/neichert/project_larynx at commit 844974f"),
 dict(what="Template and atlases (MNI152NLin6Asym T1w and brain mask, fsaverage and fs_LR surfaces and spheres, Destrieux, Harvard-Oxford and Diedrichsen cerebellar atlas), used to name regions.",source="https://www.templateflow.org, S3 objects read by the version ids listed in larynx.py"),
 dict(what="FreeSurfer's Brodmann area labels 3a, 3b, 4a and 4p on fsaverage, used in fig4b-thickness-pattern to tell the banks of the central sulcus apart.",source="https://github.com/mne-tools/mne-data, release fsaverage-1.1, fsaverage-root.zip (md5 edad902f15196bdd0c98521e657f41b6)")],outcomes=O,findings=FF)
s=dump(att).replace("date: '2026-12-31'","date: 2026-12-31"); open(ROOT+"attempts/eichert-2020-01.yaml","w").write(s)
allt=s+open(E+"README.md").read()+HEADER+SUMMARY+"".join(c.source for c in cells)
print("em dash",allt.count("\u2014"),"rather",len(re.findall(r"\brather\b",allt)),"colon in text",[x[1][:40] for x in R.values() if ": " in x[1]],[f[4][:40] for f in F if ": " in f[4]],[d[:50] for x in R.values() for d in x[2].get("deviations",[]) if ": " in d]); print(len(cells),"cells")
E
cd  grep -rhoE "github.com/[a-zA-Z-]*/[a-zA-Z.-]*/releases[^\"' ]*" entries/eichert-2020/larynx.py | head; sed -n '/^# Attempt\|^import\|^try/p' tools/entry.py | head -30; python3 -c "import yaml,nbformat,jsonschema" ; uv --version
```

```
github.com/mne-tools/mne-data/releases/download/fsaverage-1.1/fsaverage-root.zip
import argparse
import functools
import json
import os
import re
import shutil
import subprocess
import sys
import time
import nbformat
import yaml
uv 0.14.0 (x86_64-unknown-linux-gnu)
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/w/nb/build.py 40 && time python3 tools/entry.py lock entries/eichert-2020 2>&1 | tail -5; python3 tools/entry.py check entries/eichert-2020 2>&1 | tail -20; cat entries/eichert-2020/entry.yaml | tail -12; git status --short; date -u
```

```
em dash 0 rather 0 colon in text ['By subject counts (reading b) both contr', 'Three of six medians are below 10 mm: do'] [] ['Assumed that two representations means two local m']
140 cells
wrote eichert-2020/requirements.lock.txt (Python 3.13, with hashes)

real	0m0.377s
user	0m0.294s
sys	0m0.104s
0 error(s)
python: "3.13"
notebooks:
- path: reproduce_eichert_2020.ipynb
  title: Reproducing Eichert et al. (2020) from OpenNeuro ds002634
  runtime_minutes: 40
helpers:
- larynx.py
related:
- id: openneuro:ds002634/3.0.0
  relation: uses_data
- id: doi:10.1093/cercor/bhaa182
  relation: reproduces
[... 14 more lines not kept]
```

**Agent**

The check passes. I'll fix two stray colons and start the full run, logging memory alongside it.

**Agent calls Bash**

```bash
cd  sed -i 's/with either response function: breathing only reaches/with either response function. Breathing only reaches/; s/below 10 mm: dorsal larynx right 5.1/below 10 mm, dorsal larynx right 5.1/; s/in one cluster (reading b): the authors/in one cluster (reading b), because the authors/' $TMPDIR/w/nb/results.py; python3 $TMPDIR/w/nb/build.py 40; rm -f $TMPDIR/mem.log; ( while true; do free -m | awk 'NR==2{print $3}' >> $TMPDIR/mem.log; sleep 5; done ) & M=$!; time python3 tools/entry.py all entries/eichert-2020 > $TMPDIR/all.log 2>&1; kill $M; tail -15 $TMPDIR/all.log; echo peak MB $(sort -n $TMPDIR/mem.log | tail -1) base $(head -1 $TMPDIR/mem.log); ls executed/eichert-2020; date -u
```

```
em dash 0 rather 0 colon in text [] [] []
140 cells

real	33m53.686s
user	114m31.820s
sys	3m10.902s
Installed kernelspec registry-eichert-2020 in executed/eichert-2020/.venv/share/jupyter/kernels/registry-eichert-2020
0 error(s)
pass  reproduce_eichert_2020.ipynb  (2006 s)
peak MB 10045 base 1217
reproduce_eichert_2020.ipynb
result.json
Thu Dec 31 09:12:30 UTC 2026
```

**Agent**

It passed in 33 minutes, with total memory peaking at 10 GB. Now I'll compare the executed output with the numbers I wrote from.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import nbformat,os,difflib,re
nb=nbformat.read("executed/eichert-2020/reproduce_eichert_2020.ipynb",4); o={}
for i,c in enumerate(nb.cells):
    if c.cell_type=="code": o[i]=((c.metadata.get("tags") or ["None"])[0],"".join(x.get("text","") if x.output_type=="stream" else x.get("data",{}).get("text/plain","")+"\n" for x in c.outputs),[x.output_type for x in c.outputs])
D=os.environ["TMPDIR"]+"/w/nb/"; open(D+"exec.txt","w").write("\n".join(f"######## {t}\n{s}" for t,s,_ in o.values()))
d=re.split(r"\n######## \d+ ",open(D+"dev2.log").read()); dev={}
for x in d: t,_,s=x.partition("\n"); dev.setdefault(t,"") ; dev[t]+=s
ex={}
for t,s,k in o.values(): ex.setdefault(t,""); ex[t]+=s
for t in ex:
    a=[l.rstrip() for l in dev.get(t,"").splitlines() if l.strip() and not l.startswith("   took")]; b=[l.rstrip() for l in ex[t].splitlines() if l.strip()]
    df=[l for l in difflib.unified_diff(a,b,lineterm="",n=0) if not l.startswith(("---","+++","@@"))]
    if df: print("==",t,len(df)); print("\n".join(l[:330] for l in df[:24]))
print([k for _,_,k in o.values() if "error" in k])
E
```

```
== None 12
-memory of this process 2.71 GB, 6 s
-128 s
-Superior temporal gyrus labels: [np.str_('G-temp-sup-G-T-transv'), np.str_('G-temp-sup-Lateral'), np.str_('G-temp-sup-Plan-polar'), np.str_('G-temp-sup-Plan-tempo')]
+anatomy of 20 subjects: 716 s
+40 runs: 1760 s
+memory of this process 2.66 GB, 1765 s
+1898 s
+Superior temporal gyrus labels: ['G-temp-sup-G-T-transv', 'G-temp-sup-Lateral', 'G-temp-sup-Plan-polar', 'G-temp-sup-Plan-tempo']
-L correlation of the counts from the raw BOLD with the deposited ones: {'vocalization': [0.86, 0.86], 'articulation': [0.9, 0.91], 'vowel': [0.75, 0.71], 'lip': [0.87, 0.88], 'tongue': [0.85, 0.87]}
+L correlation of the counts from the raw BOLD with the deposited ones: {'vocalization': [0.85, 0.86], 'articulation': [0.9, 0.91], 'vowel': [0.75, 0.71], 'lip': [0.87, 0.88], 'tongue': [0.85, 0.87]}
-notebook runtime 3 min
+notebook runtime 33 min
== sanity 48
-   1    ArtVoc    480.0  570        16      1.10     2.33     6.45 4711.43         5.00      True
+   1    ArtVoc    480.0  570        16      1.10     2.33     6.45 4711.38         5.00      True
-   2 Factorial    600.0  727         9      2.62     4.66     6.60 4505.09         4.99      True
+   2 Factorial    600.0  727         9      2.62     4.66     6.60 4504.93         4.99      True
-   4    ArtVoc    480.0  579         7      1.08     0.73     6.13 6087.47         5.05      True
-   4 Factorial    600.0  733         3      0.99     0.87     6.21 5872.33         5.04      True
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import nbformat,os,base64
nb=nbformat.read("executed/eichert-2020/reproduce_eichert_2020.ipynb",4)
for c in nb.cells:
    if c.cell_type=="code":
        for x in c.outputs:
            if "image/png" in x.get("data",{}): open(os.environ["TMPDIR"]+"/fig.png","wb").write(base64.b64decode(x["data"]["image/png"]))
print("\n\n".join(c.source for c in nb.cells if c.cell_type=="markdown" and not c.source.startswith("# Repro"))[:16000])
print(nb.cells[-2].source[-7500:])
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig.png"
}
```

```
## Data check

The first cell counts what was loaded and checks the description against the values. The next ones check the clocks, the unwarping
and the re-analysis against the authors' deposited maps and peaks.

The two response functions of reading O1 are named by their shape: `gamma` is FEAT's default gamma with temporal derivative, `dgamma`
the double gamma without it.

sub-06's own order fits its BOLD better, so its events file is right. The authors' `beh_breathing.py` has one order for all
subjects, which would mislabel some of sub-06's breathing traces.

## Which subject the paper left out of the MPM analysis

The Methods exclude one subject for motion blur, and the code drops "19", in a numbering the dataset does not use. The authors' value
table has no subject column. Matching its rows to the values under the deposited peak patches identifies every row.

## Behaviour

### fig1c-four-breathing-cycles

[... 314 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
D=os.environ["TMPDIR"]+"/w/nb/"
def sub(f,*prs):
    s=open(D+f).read()
    for a,b in prs: assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
    open(D+f,"w").write(s)
sub("results.py",("the vocalization maximum has z 2.86 and does not reach 3.5 in any map","the vocalization maximum has z 2.86 to 3.06 over the three maps and never reaches 3.5"),("and three to five with the Destrieux sulcus","and three or four with the Destrieux sulcus"),("Two of the failing medians are within 2 mm of the limit","The two ventral larynx medians are within about 2 mm of the limit"))
sub("cells.py",('''p = {s: L.breathing_pickle(s) for s in (1, 6, 15)}
for s, d in p.items(): print(f"sub-{s:02d}_breathing-traces.pkl: {len(d)} segments, conditions {d.condition.value_counts().to_dict()}")''','''p = {s: L.breathing_pickle(s) for s in SUBS}
print("Segments and conditions in the breathing-traces.pkl files, number of subjects:", pd.Series([f"{len(d)} segments, {d.condition.value_counts().sort_index().to_dict()}" for d in p.values()]).value_counts().to_dict())'''),("np.asarray(L.breathing_pickle(b[\"s\"]).seg.iloc[0], float)","np.asarray(p[b[\"s\"]].seg.iloc[0], float)"))
sub("build.py",("The three files opened here hold only the 16 blocks","The files of all 20 subjects hold only the 16 blocks"),("The last event ends after 600 and 750 volumes in files of 625 and 775.","The last event ends after 600 and 750 volumes in files of 625 and 775, and in 35 of 40 runs the task explains more variance with the onsets taken this way than as BIDS defines them."),("(up to 12 GB of memory)","(about 9 GB of memory)"))
E
cd $TMPDIR/w/nb; . ../v/bin/activate; python one.py finding-breathing-pickle; deactivate; cd -; python3 $TMPDIR/w/nb/build.py 34 && python3 tools/entry.py all entries/eichert-2020 > $TMPDIR/all.log 2>&1; tail -3 $TMPDIR/all.log; date -u
```

```
ds002634 snapshot 3.0.0: 984 files, 30.8 GB
## finding-breathing-pickle
Segments and conditions in the breathing-traces.pkl files, number of subjects: {"16 segments, {'breathe': 4, 'lip': 4, 'tongue': 4, 'vowel': 4}": 20}
Correlation of the deposited first segment with the one cut from the raw Biopac file, 20 subjects: min 1.0 | pulse period {0.8, 0.5} s

em dash 0 rather 0 colon in text [] [] []
140 cells
Installed kernelspec registry-eichert-2020 in executed/eichert-2020/.venv/share/jupyter/kernels/registry-eichert-2020
0 error(s)
pass  reproduce_eichert_2020.ipynb  (1970 s)
Thu Dec 31 09:46:58 UTC 2026
```

**Agent**

Passed again. Last steps: check that this run gives the same numbers as the previous one, then the repo-wide check and the handover.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import nbformat,os,difflib
nb=nbformat.read("executed/eichert-2020/reproduce_eichert_2020.ipynb",4); D=os.environ["TMPDIR"]+"/w/nb/"
new="\n".join(f"######## {(c.metadata.get('tags') or ['None'])[0]}\n"+"".join(x.get("text","") if x.output_type=="stream" else x.get("data",{}).get("text/plain","")+"\n" for x in c.outputs) for c in nb.cells if c.cell_type=="code")
a=open(D+"exec.txt").read().splitlines(); b=new.splitlines()
print("\n".join(l[:260] for l in difflib.unified_diff(a,b,lineterm="",n=0)))
s=nbformat.read("entries/eichert-2020/reproduce_eichert_2020.ipynb",4); print("outputs in committed notebook:",sum(len(c.outputs) for c in s.cells if c.cell_type=="code"))
E
python3 tools/entry.py check entries/eichert-2020; python3 tools/entry.py --help | head -20; python3 tools/entry.py handover entries/eichert-2020; ls -la executed/eichert-2020/handover; python3 -c "
import yaml,json,jsonschema,glob;from collections import Counter
s=json.load(open([p for p in glob.glob('**/attempt.schema.json',recursive=True)][0]));a=yaml.safe_load(open('attempts/eichert-2020-01.yaml'));a['date']=str(a['date']);jsonschema.validate(a,s);print('schema ok',len(a['outcomes']),Counter(o['outcome'] for o in a['outcomes']),[o['claim'] for o in a['outcomes'] if o.get('assumed')],len(a['findings']))"
git status --short | grep -v '^?? \.'; git check-ignore executed; date -u
```

```
<persisted-output>
Output too large (91.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f70699c1-85b4-4a20-86ed-36b09d49d295/tool-results/bqalvji1z.txt

Preview (first 2KB):
--- 
+++ 
@@ -3,3 +3,3 @@
-anatomy of 20 subjects: 716 s
-40 runs: 1760 s
-memory of this process 2.66 GB, 1765 s
+anatomy of 20 subjects: 707 s
+40 runs: 1736 s
+memory of this process 2.82 GB, 1740 s
@@ -8 +8 @@
-1898 s
+1875 s
@@ -79 +79 @@
-  12    ArtVoc    480.0  586         0      0.57     0.75     5.97 6174.95         5.06      True
+  12    ArtVoc    480.0  586         0      0.57     0.75     5.97 6174.97         5.06      True
@@ -215,2 +215,2 @@
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -v "^sub-\|^######" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f70699c1-85b4-4a20-86ed-36b09d49d295/tool-results/bqalvji1z.txt | tail -32 | cut -c1-600; ls -la executed/eichert-2020/handover; grep -c "Result" executed/eichert-2020/handover/*.ipynb; git status --short | grep -v '^?? \.'; ls -la scripts | head -3; git diff --stat
```

```
"paper's threshold of 3.5.",
                   'notebook': 'reproduce_eichert_2020.ipynb',
                   'output': 'claim:figs1-breathing-dorsal-gyral'},
                  {'kind': 'methods_unavailable',
                   'about': 'paper',
                   'statement': 'Question to the authors. What made the '
                                'cerebellar activity two representations '
                                'and the SMA activity one? In the '
                                'deposited maps the cerebellar maxima are '
                                'in one cluster at z > 3.5. Two local '
                                'maxima in one cluster were assumed to '
                                'count as two representations.',
                   'notebook': 'reproduce_eichert_2020.ipynb',
                   'output': 'claim:figs2-cerebellum-larynx'},
                  {'kind': 'methods_unavailable',
                   'about': 'paper',
                   'statement': 'Question to the authors. On which data '
                                "was the classifier's accuracy of 0.94 "
                                'measured, and was one model fitted to '
                                'both hemispheres? The analysis is not in '
[... 23 more lines not kept]
```

**Agent**

The handover is built, but my own schema check raised an error. I'll find out whether that's my snippet or the record.

**Agent calls Bash**

```bash
cd  find . -name "attempt*.schema.json" -not -path "./executed/*"; ls tools | head -40; python3 - <<'E'
import yaml,json,jsonschema,subprocess
from collections import Counter
p=[x for x in subprocess.run("find . -name attempt.schema.json -not -path './executed/*'",shell=True,capture_output=True,text=True).stdout.split()][0]
s=json.load(open(p)); a=yaml.safe_load(open("attempts/eichert-2020-01.yaml")); a["date"]=str(a["date"])
for e in jsonschema.Draft202012Validator(s).iter_errors(a): print("/".join(map(str,e.absolute_path)),"|",e.message[:200])
print(len(a["outcomes"]),Counter(o["outcome"] for o in a["outcomes"]),[o["claim"] for o in a["outcomes"] if o.get("assumed")],len(a["findings"]))
import nbformat; nb=nbformat.read("executed/eichert-2020/handover/reproduce_eichert_2020.ipynb",4); print([c.source[:60] for c in nb.cells if "**Result" in c.source or c.source.startswith("## Summary")])
c=[c for c in nb.cells if "claim:reliability-across-tasks" in c.metadata.get("tags",[])][0]; print(c.outputs[0].text[:1700])
E
```

```
./tools/api_schemas/attempt.schema.json
./schemas/attempt.schema.json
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
[... 558 more lines not kept]
```

**Agent**

The snippet had picked up the website's API schema by mistake. I'll check against the attempt schema instead.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml,json,jsonschema
s=json.load(open("schemas/attempt.schema.json")); a=yaml.safe_load(open("attempts/eichert-2020-01.yaml")); a["date"]=str(a["date"])
print("errors:",[e.message[:200] for e in jsonschema.Draft202012Validator(s).iter_errors(a)])
E
grep -n "attempts\b\|attempt.schema" tools/entry.py | head -8; grep -nE "^[^'\"#]*: [^'\"|>].*: " attempts/eichert-2020-01.yaml entries/eichert-2020/entry.yaml | head; date -u
```

```
errors: []
254:    # Claims and attempts that go with this entry.
270:    mine = [p for p in sorted((ROOT / "attempts").glob("*.yaml"))
272:    for path in sorted((ROOT / "attempts").glob("*.yaml")):
278:        # The entry streams the versions of its latest attempt; earlier attempts keep the versions they used.
287:            earlier = load(Report(), ROOT / "attempts" / f"{rec.get('earlier')}.yaml")
364:            # the attempt record). Earlier attempts were not asked.
Thu Dec 31 09:48:32 UTC 2026
```

**Agent**

The attempt on Eichert et al. (2020) is finished, locked and handed over for verification. Of its 41 claims, 28 are reproduced, 7 partially reproduced, 4 not reproduced and 2 blocked. `entry.py all` passes with 0 errors, the attempt record is valid against its schema, and nothing is committed or pushed.

## 1. Outcomes
"Assumed" means the outcome depends on a choice the paper leaves open.

| Claim | Outcome | Key result |
|---|---|---|
| audio-compliance | blocked, data missing | no audio deposited |
| fig1c-four-breathing-cycles | reproduced | 4 peaks in all 8 conditions |
| fig1c-breathing-shape | not reproduced | vowel is not the most gradual under either reading |
| fig2a-vocalization-two-regions | reproduced (assumed) | separate clusters in both hemispheres |
| tables1-vocalization-peaks | reproduced (assumed) | 4 of 4 peaks within 5 mm |
| fig2a-vocalization-auditory | reproduced | 589 and 958 voxels |
| fig2a-articulation-midportion | reproduced | printed coordinates matched exactly |
| fig2b-articulation-overlap | reproduced | 19 subjects |
| fig2b-vocalization-count-map | reproduced | separate clusters, smaller areas |
| fig3a-lip-tongue-somatotopy | reproduced | tongue below lip in both hemispheres |
| tables1-lip-tongue-peaks | reproduced | 4 of 4 peaks |
| tables1-hand-peak | blocked, data missing | hand task not deposited |
| fig3a-tongue-overlaps-articulation | reproduced | Dice 0.74 and 0.73 |
| fig3a-vowel-regions | reproduced | all regions active in both hemispheres |
| fig3a-vowel-connected | reproduced | one cluster in both hemispheres |
| tables1-vowel-peaks | partial (assumed) | 3 of 4; left ventral peak is 9.4 mm away |
| fig3b-tongue-lip-overlap | reproduced | 20 and 15 subjects |
| fig3b-vowel-count-map | reproduced | 10 subjects (paper 11) |
| figs1-breathing-dorsal-gyral | partial | both active, but the peak is outside tolerance |
| figs1-vowel-gyral-is-breathing | not reproduced (assumed) | gyral activity stays against breathing only |
| figs2-sma-larynx | partial | fails on one stray voxel in the authors' map |
| figs2-cerebellum-larynx | reproduced (assumed) | two maxima within one cluster |
| fig4a-ventral-larynx-variable | partial | largest spread under one of two readings |
| maxima-below-threshold | reproduced | 6, 5, 4, 3 (paper 6, 5, 5, 4) |
| reliability-across-tasks | partial | 3 of 6 medians below 10 mm |
| fig4c-myelin-maps | reproduced | all four maps, both hemispheres |
| fig4c-boundary-more-ventral-right | partial | 4 of 5 maps under one reading, 2 under the other |
| fig4b-thickness-pattern | reproduced | about 2.0 against 2.75 mm |
| fig5a-ventral-larynx-lower-myelin | reproduced | F 53.4 (paper 60.69) |
| fig5a-dorsal-larynx-like-articulators | not reproduced | dorsal larynx above lip, p = 0.0006 |
| fig5a-right-hemisphere-higher | reproduced | F 37.9 (43.54) |
| fig5a-roi-hemisphere-interaction | reproduced | F 5.28 (3.93) |
| fig5b-thickness-variability | reproduced | SD lower on the right for all three ROIs |
| fig5b-ventral-larynx-thinner | reproduced | F 2.53, p 0.061, as printed |
| fig5b-thickness-no-hemisphere-effect | reproduced | F 0.81 |
| clean-ventral-larynx-lower-myelin | reproduced | F 64.6 (73.62) |
| clean-right-hemisphere-higher | reproduced | F 17.1 (20.81) |
| clean-no-interaction | not reproduced | p = 0.023; fragile, the authors' own values give 0.083 |
| fig5c-ventral-larynx-most-dissimilar | reproduced | most distant from every other ROI |
| lda-larynx-accuracy | reproduced | 0.851 (paper 0.94), on fitted data only |
| lda-larynx-weights | partial | MT largest, R1 not second |

## 2. What I found
**Dataset**
- **Event timing:** onsets count from the 26th volume, not the start of the file. Software that follows BIDS would model every block 20 s early.
- **Missing data:** the hand task, the audio, the raw multi-parameter mapping (MPM) images and `participants.tsv`.
- **Excluded MPM subject:** the paper does not name it. It is sub-16, whose maps are deposited with no flag; the authors' code says 19.
- **Figure 5 tables:** they have no subject column. I recovered the order by matching values (r = 0.99).
- **Minor:** the deposited breathing traces cover only one task, several README paths don't exist, and the field map echo times are stored as text.

**Paper and code**
- The authors' own values also show the dorsal larynx above the lip (p = 0.0008), which contradicts the text.
- The Discussion and Results disagree on gyral activity for vowels.
- The authors' breathing script uses one block order for everyone, but sub-06 had a different one.

**Assumptions**
- Printed peaks are the local maxima nearest the printed coordinates.
- FEAT's default gamma response was used. Only figs1-vowel-gyral-is-breathing depends on this; a double gamma would make it partial.
- Two maxima in one cluster count as two representations.

**Questions for the paper's authors**
1. Which haemodynamic response function was used?
2. How were the Table S1 peaks chosen, and what bounds the somatomotor strip?
3. Which map and threshold gave the peak at (55, 0, 43)?
4. What made the cerebellar activity two representations and the supplementary motor area (SMA) activity one?
5. On which data was the 0.94 accuracy measured?

I have no questions for a reader.

## 3. Protocol points
1. **Deposited results against raw data:** the protocol doesn't say which decides. I let the authors' deposited maps decide where they exist and showed the raw re-analysis beside them.
2. **Two deposited sources that disagree** (clean-no-interaction): there is no rule for this. I used values computed from the maps and reported the authors' table as a second source.
3. **Criteria that list readings without saying how they combine** (cerebellum, group peaks): I adopted one and marked it assumed.
4. **Failure on a technicality** (the single SMA voxel): I applied the criterion literally and said so.
5. **Software that can't be installed (FSL):** the protocol covers blocking, not substitution. I substituted Python and ANTs and recorded it as a deviation.
6. **"Compute every result from the data":** it is unclear whether deposited derivatives count as data. I treated them as data.

## 4. Runtime and failures
- **Runtime:** the notebook takes 33 minutes. Memory on the machine peaked at 10 GB in the first full run.
- **Registration failure, fixed:** my first repeatable registration misaligned several runs and crashed on one. I rewrote it, and all 40 runs now match the earlier good alignment within 0.02 mm.
- **Repeatability:** two full runs gave the same outcomes, but some raw-data values differ in the last digit (for example 5211 against 5212 voxels). It is not bit-identical, and I did not trace the cause.

## End of run

126 turns, 204 minutes, $11.84 at API prices, result: success.
