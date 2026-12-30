# ramirez-haro-2026 · author · run 52606865706

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper docs entries claims attempts tools; wc docs/protocol.md README.md docs/design.md claims/ramirez-haro-2026.yaml paper/*
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/ramirez-haro-2026.yaml"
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

```
1	# Claims for Ramirez-Haro et al. (2026), "The neural processes of illusory occlusion in object
2	# recognition", Journal of Vision 26(8):4, doi:10.1167/jov.26.8.4, tested on OPENNEURO:ds009134.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
4	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
5	#
6	# Text read. The published article as served by PubMed Central (PMC13505799, JATS flattened),
7	# paper/10.1167-jov.26.8.4.txt, main text and Methods. It cites no supplement. No PDF was supplied, so the
8	# published figures were not seen, only their legends. The authors' notebook (below) holds
9	# drafts of Figures 3 and 4, which were looked at.
10	#
11	# Seen of the dataset: the sentences of its archive description quoted in
12	# papers/match/openneuro-ds009134.yaml, and that record's remark that it holds raw EEG (28 subject
13	# folders, 27 events files) and not the two online experiments. No data or file was opened.
14	#
15	# Data the paper used.
16	#   EEG experiment. 29 participants analysed (one more excluded for a technical error; the code names it
17	#   as subject 22). BioSemi, 64+2 electrodes, 2048 Hz. 360 stimuli, which are 90 grayscale object images
18	#   (30 objects, 3 exemplars each, in 10 categories, half biological) by partial or full image by aligned or
19	#   misaligned Kanizsa inducers. 200 ms on, 200 ms off, 24 sequences of 180 stimuli, 12 repetitions of each
20	#   stimulus. Two to eight targets per sequence (Kanizsa figures without an object) were counted by the
[... 336 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls paper/ questions | head -30; cat paper/10.1167-jov.26.8.4.txt | cut -c1-6000; cat docs/archives/openneuro.md; ls papers | head; cat papers/datasets/ramirez-haro-2026.yaml papers/match/openneuro-ds009134.yaml; ls papers/author-notes 2>/dev/null | grep ramirez
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md docs/design.md | head -330; ls -la entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml
```

```
<persisted-output>
Output too large (56.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/809bc2f2-a61d-410e-94f8-93ecf2278345/tool-results/bp37dxp1v.txt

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
ls entries/fouke-2025; python3 - <<'E'
import json,glob
for f in glob.glob('entries/fouke-2025/*.ipynb'):
    d=json.load(open(f))
    print(f,d['metadata'],d['nbformat'],d['nbformat_minor'])
    for c in d['cells'][:9]+d['cells'][-3:]:
        print('---',c['cell_type'],c.get('id'),c['metadata']);print(''.join(c['source'])[:2500])
E
python3 tools/entry.py --help; nproc; free -g; date -u
```

```
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
entries/fouke-2025/reproduce_fouke_2025.ipynb {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
--- markdown 55a2264c {}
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
[... 291 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1167-jov.26.8.4.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md papers/datasets/ramirez-haro-2026.yaml papers/match/openneuro-ds009134.yaml; ls papers/author-notes 2>/dev/null | grep ramirez; cat questions/README.md | head -60
```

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
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 14000 attempts/fouke-2025-01.yaml; ls schemas; grep -l openneuro entries/*/entry.yaml | head -3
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
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import requests,json,os
q='query{snapshot(datasetId:"ds009134",tag:"1.0.0"){created hexsha description{Name DatasetDOI Authors} files(recursive:true){filename size annexed id urls}}}'
r=requests.post('https://openneuro.org/crn/graphql',json={'query':q});d=r.json()
json.dump(d,open(os.environ['TMPDIR']+'/files.json','w'))
s=d['data']['snapshot'];print(s['created'],s['hexsha'],s['description'])
for f in s['files']: print(f['filename'],f['size'],f['annexed'])
print(s['files'][-1]['urls'])
q='query{dataset(id:"ds009134"){snapshots{tag created}}}'
print(requests.post('https://openneuro.org/crn/graphql',json={'query':q}).text)
E
uv run --with requests python $TMPDIR/ls.py
```

```
Installed 5 packages in 3ms
2026-11-23T10:21:56.000Z a3b7ac8fa6040df3a36edd3f988af432565f976b {'Name': 'The neural processes of illusory occlusion in object recognition', 'DatasetDOI': 'doi:10.18112/openneuro.ds009134.v1.0.0', 'Authors': ['Almudena Ramírez-Haro', 'Denise Moerel', 'Genevieve L. Quek', 'Manuel Varlet', 'Tijl Grootswagers']}
CHANGES 29 False
dataset_description.json 1735 False
.gitattributes 615 False
README.txt 741 False
participants.json 414 False
participants.tsv 527 False
task-detection_eeg.json 1621 False
task-detection_events.json 1537 False
sub-30/eeg/sub-30_task-detection_eeg.bdf 984439296 True
sub-30/eeg/sub-30_task-detection_events.tsv 677685 False
sub-29/eeg/sub-29_task-detection_eeg.bdf 962474496 True
sub-29/eeg/sub-29_task-detection_events.tsv 677370 False
sub-28/eeg/sub-28_task-detection_eeg.bdf 930126336 True
sub-28/eeg/sub-28_task-detection_events.tsv 678075 False
sub-27/eeg/sub-27_task-detection_eeg.bdf 830685696 True
sub-27/eeg/sub-27_task-detection_events.tsv 676440 False
sub-26/eeg/sub-26_task-detection_eeg.bdf 935614976 True
sub-26/eeg/sub-26_task-detection_events.tsv 678425 False
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > meta.py <<'E'
import json,os,requests,pandas as pd,io
fs={f['filename']:f for f in json.load(open('files.json'))['data']['snapshot']['files']}
for n in ['CHANGES','dataset_description.json','README.txt','participants.json','participants.tsv','task-detection_eeg.json','task-detection_events.json']:
    print('=====',n);print(requests.get(fs[n]['urls'][0]).text)
print(fs['sub-30/eeg/sub-30_task-detection_eeg.bdf'])
for s in ['01','30']:
    d=pd.read_csv(fs[f'sub-{s}/eeg/sub-{s}_task-detection_events.tsv']['urls'][0],sep='\t')
    print(d.shape);print(d.dtypes);print(d.head(4).T.to_string());print(d.nunique())
E
uv run --with requests,pandas python meta.py
for f in eeg/data/functions.py eeg/data/statistics.R; do echo "=== $f"; curl -sSL https://raw.githubusercontent.com/Almudena607/illusory-occlusion/6749109915937bd66b5042d21cb221cf0eed0e22/$f; done
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/809bc2f2-a61d-410e-94f8-93ecf2278345/tool-results/binkidc4p.txt",
 "offset": 50
}
```

```
50	            "Version": "1.8.0",
51	            "Description": "Used for preprocessing and subsequent data analyses."
52	        }
53	    ],
54	    "SourceDatasets": []
55	}
56	
57	===== README.txt
58	We studied the interaction of the neural dynamics of grouping, in the way of Kanizsa shapes as âoccludersâ, and filling-in of partial images. We ran two behavioural and one EEG experiment.
59	
60	We recorded EEG data from 30 participants while they looked at a fast-rate stream of the stimuli (Kanizsa shapes with partial images). They were instructed to press a button every time they saw the target (Kanizsa shapes without partial images). 
61	
62	More information: 
63	    Publication: RamÃ­rez-Haro, A., Moerel, D., Quek, G. L., Varlet, M., & Grootswagers, T. (2026). The neural processes of illusory occlusion in object recognition. Journal of Vision, 26(8), 4-4. doi: https://doi.org/10.1167/jov.26.8.4
64	    Code and stimuli: https://osf.io/x6fv9/
65	===== participants.json
66	{
67	    "participant_id": {
68	        "Description": "Unique participant identifier"
69	    },
[... 1072 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > surv.py <<'E'
import json,os,requests,pandas as pd,numpy as np,fsspec,time
fs={f['filename']:f for f in json.load(open('files.json'))['data']['snapshot']['files']}
rows=[];ref=None
for s in range(1,31):
    k=f'sub-{s:02d}/eeg/sub-{s:02d}_task-detection_eeg.bdf'
    if k not in fs: print('no bdf',s); continue
    h=requests.get(fs[k]['urls'][0],headers={'Range':'bytes=0-40000'}).content
    ns=int(h[252:256]);nrec=int(h[236:244]);dur=float(h[244:252]);
    lab=[h[256+16*i:272+16*i].decode().strip() for i in range(ns)]
    o=256+ns*(16+80+8)
    pm=[h[o+8*i:o+8*i+8].decode().strip() for i in range(ns)]
    spr={h[256+ns*216+8*i:264+ns*216+8*i].decode().strip() for i in range(ns)}
    pre={h[256+ns*136+80*i:256+ns*136+80*i+80].decode().strip() for i in range(ns)}
    r=dict(s=s,ns=ns,nrec=nrec,dur=dur,spr=spr,date=h[168:184].decode(),pat=h[8:88].decode().strip(),lab=lab[0]+'..'+lab[63]+' +'+','.join(lab[64:]),pmin=set(pm[:64]),pre=pre)
    e=k.replace('eeg.bdf','events.tsv')
    if e in fs:
        d=pd.read_csv(fs[e]['urls'][0],sep='\t')
        nt=d[d.istarget==0]
        base=nt.stimpath.str.split('\\').str[-1]
        r.update(n=len(d),tgt=int(d.istarget.sum()),sub=d.subjectnr.unique(),seqs=d.sequencenumber.nunique(),blk=d.blocksequencenumber.nunique(),perseq=set(nt.groupby('sequencenumber').size()),reps=set(base.value_counts()),nstim=base.nunique(),tps=(d.groupby('sequencenumber').istarget.sum().min(),d.groupby('sequencenumber').istarget.sum().max()),
          drift=np.ptp(d.onset-d.time_stimon),mism=np.abs(np.diff(d.onset)-np.diff(d.time_stimon)).max(),dup=d.onsetsample.duplicated().sum(),mono=(np.diff(d.onsetsample)>0).all(),last=d.onset.iloc[-1],
          order=hash(tuple(base[:50])), seqblk=d.groupby('blocksequencenumber').sequencenumber.nunique().unique(), cols=len(d.columns),blkbal=set(nt.assign(b=base.str.contains('_behind_valid_')).groupby('sequencenumber').b.sum()))
        if s==1: print(d[d.istarget==1].stimpath.unique()); print(sorted(base.unique())[:8]);cat=base.str[:3]; print(cat.nunique(),cat.value_counts().unique());print(base.str.replace(r'^(\d+)_(bio|artif)_([a-z]+)\d_.*',r'\1'[:0]+r'\3',regex=True).groupby(cat).unique())
        fn=set(base.unique()); ref=ref or fn; r['samestim']=fn==ref
    rows.append(r)
pd.set_option('display.width',250,'display.max_columns',50,'display.max_colwidth',60)
D=pd.DataFrame(rows).set_index('s');print(D.iloc[:,:9].to_string());print(D.iloc[:,9:].to_string())
u=fs['sub-01/eeg/sub-01_task-detection_eeg.bdf']['urls'][0]
from concurrent.futures import ThreadPoolExecutor
S=requests.Session();t=time.time();n=16*2**20
with ThreadPoolExecutor(12) as ex: L=sum(ex.map(lambda i:len(S.get(u,headers={'Range':f'bytes={i*n}-{(i+1)*n-1}'}).content),range(24)))
print(L/1e6/(time.time()-t),'MB/s')
E
uv run --with requests,pandas,fsspec python surv.py; date -u
```

```
Installed 10 packages in 40ms
<StringArray>
[  'targets\valid_triangle4.png',   'targets\valid_triangle1.png',
   'targets\valid_triangle3.png',   'targets\valid_triangle2.png',
 'targets\invalid_triangle4.png',     'targets\valid_square1.png',
   'targets\invalid_square2.png',   'targets\invalid_square1.png',
   'targets\invalid_square3.png',   'targets\invalid_square4.png',
     'targets\valid_square4.png', 'targets\invalid_triangle2.png',
     'targets\valid_square2.png', 'targets\invalid_triangle1.png',
     'targets\valid_square3.png', 'targets\invalid_triangle3.png']
Length: 16, dtype: str
['0111000_artif_glasses1_behind_valid_triangle.png', '0111010_artif_glasses1_behind_invalid_triangle.png', '0111100_artif_glasses1_front_valid_triangle.png', '0111110_artif_glasses1_front_invalid_triangle.png', '0112001_artif_glasses2_behind_valid_square.png', '0112011_artif_glasses2_behind_invalid_square.png', '0112101_artif_glasses2_front_valid_square.png', '0112111_artif_glasses2_front_invalid_square.png']
30 [144]
stimpath
011      [glasses]
012          [hat]
013        [socks]
021       [closet]
022         [sofa]
023        [table]
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/ramirez-haro-2026; cd entries/ramirez-haro-2026; cat > kanizsa_eeg.py <<'E'
"""Load OpenNeuro ds009134 (snapshot 1.0.0), preprocess its EEG, decode it, and compute Bayes factors.

Where each parameter comes from. Letters are the shared methods in the opening comment of
claims/ramirez-haro-2026.yaml, which cites the paper (doi:10.1167/jov.26.8.4) and its code
(github.com/Almudena607/illusory-occlusion at 6749109915937bd66b5042d21cb221cf0eed0e22).

- Preprocessing (P): Methods, "EEG recording and preprocessing". Common average reference, 0.1 to 100 Hz,
  epochs of -100 to 800 ms, baseline -100 to 0 ms, then down-sampling to 1000 Hz. The order (reference,
  filter, epoch, resample), the 64 scalp channels and MNE's default filter and resampling settings
  are those of run_preprocess in eeg/data/functions.py.
- Labels (L): the file name in `stimpath`, as functions.py reads it.
- Decoding (D): Methods, "EEG decoding analyses", and functions.py. Linear discriminant analysis with equal
  priors at each sample, leaving one sequence out, balanced accuracy averaged over folds.
  The pooled covariance is solved directly, which gives the same classifier as scikit-learn's default (SVD)
  solver; `lda_check` compares the two. The average reference makes the 64 channels sum to zero, so one
  channel is dropped before solving; LDA does not change under an invertible linear map of the remaining 63.
- Smoothing (S): centered rolling mean of 10 samples, min_periods 1, from the paper's notebook.
- Bayes factors (B): Methods, "Statistical analysis", and statistics.R. Cauchy prior of width 0.707,
  truncated to the stated interval, against the point null.

Recordings are read into memory from the snapshot's pinned addresses, one at a time; nothing is written
to disk.
"""
import io
import re
from concurrent.futures import ThreadPoolExecutor

import mne
import numpy as np
import pandas as pd
import requests
from scipy import integrate, stats
from threadpoolctl import threadpool_limits

DATASET = "ds009134"
VERSION = "1.0.0"
RELATED = "openneuro:ds009134/1.0.0"
SFREQ = 2048
RSCALE = np.sqrt(2) / 2  # "medium" in the BayesFactor package, 0.707 in the Methods
CHANCE = {"alignment": 1 / 2, "category": 1 / 2, "object": 1 / 30}
WORKERS = 4
mne.set_log_level("ERROR")


def list_files():
    """The snapshot's files: filename -> {size, id, urls}."""
    query = ('query { snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed id urls } } }' % (DATASET, VERSION))
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": query}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}


def get(url, start=None, stop=None):
    """Bytes start to stop (exclusive) of an address, or all of it, with retries."""
    headers = {} if start is None else {"Range": f"bytes={start}-{stop - 1}"}
    for attempt in range(6):
        try:
            r = requests.get(url, headers=headers, timeout=120)
            r.raise_for_status()
            if start is None or len(r.content) == stop - start:
                return r.content
        except requests.RequestException:
            if attempt == 5:
                raise
    raise OSError(f"incomplete read of {url}")


def bdf_name(sub):
    return f"{sub}/eeg/{sub}_task-detection_eeg.bdf"


def events_name(sub):
    return f"{sub}/eeg/{sub}_task-detection_events.tsv"


def load_events(files, sub):
    """The events table with the labels of (L) added."""
    ev = pd.read_csv(io.BytesIO(get(files[events_name(sub)]["urls"][0])), sep="\t")
    name = ev.stimpath.str.split("\\").str[-1]
    ev["stimulus"] = name
    ev["aligned"] = name.str.contains("_valid_")
    ev["partial"] = name.str.contains("_behind_")
    code = name.str.extract(r"^(\d{7})_")[0]
    ev["category"] = pd.to_numeric(code.str[0])   # first digit, 0 nonbiological and 1 biological
    ev["object"] = pd.to_numeric(code.str[:3])    # first three digits, 30 objects
    return ev


def bdf_header(url):
    h = get(url, 0, 256 * 100)
    ns = int(h[252:256])

    def field(offset, width):
        base = 256 + ns * offset
        return [h[base + width * i: base + width * (i + 1)].decode("latin1").strip() for i in range(ns)]

    phys = np.array(field(104, 8), float), np.array(field(112, 8), float)
    dig = np.array(field(120, 8), float), np.array(field(128, 8), float)
    return {"labels": field(0, 16), "unit": field(96, 8), "samples": int(field(216, 8)[0]),
            "gain": (phys[1] - phys[0]) / (dig[1] - dig[0]), "records": int(h[236:244]),
            "seconds": float(h[244:252]), "bytes": int(h[184:192]), "ns": ns, "start": h[168:184].decode()}


def load_bdf(files, sub):
    """(int32 array of the 64 scalp channels by sample, status channel, header)."""
    f = files[bdf_name(sub)]
    url = f["urls"][0]
    head = bdf_header(url)
    ns, spr, nrec = head["ns"], head["samples"], head["records"]
    assert spr * head["seconds"] ** -1 == SFREQ
    assert head["bytes"] + nrec * ns * spr * 3 == int(f["size"])
    status_at = head["labels"].index("Status")
    eeg = np.empty((64, nrec * spr), np.int32)
    status = np.empty(nrec * spr, np.int32)
    step = 48  # one-second records per request

    def part(first):
        last = min(first + step, nrec)
        size = ns * spr * 3
        raw = get(url, head["bytes"] + first * size, head["bytes"] + last * size)
        b = np.frombuffer(raw, np.uint8).reshape(last - first, ns, spr, 3)
        span = slice(first * spr, last * spr)
        for ch in list(range(64)) + [status_at]:
            v = np.zeros((last - first, spr, 4), np.uint8)
            v[..., 1:] = b[:, ch]
            v = (v.reshape(-1, 4).view("<i4")[:, 0]) >> 8
            if ch == status_at:
                status[span] = v
            else:
                eeg[ch, span] = v

    with ThreadPoolExecutor(8) as pool:
        list(pool.map(part, range(0, nrec, step)))
    return eeg, status, head


def trigger_onsets(status):
    """Samples where the 16 trigger bits change, and their new values (functions.py, run_preprocess)."""
    v = status & 0xFFFF
    at = 1 + np.flatnonzero(np.diff(v))
    return at, v[at]


def preprocess(eeg, gain, onsets):
    """(P). Epochs in microvolts, trial by channel by time (float32), and times in s."""
    mean = np.zeros(eeg.shape[1])
    for row in eeg:
        mean += row
    mean /= len(eeg)
    first, last = round(-0.1 * SFREQ), round(0.8 * SFREQ)
    index = onsets[:, None] + np.arange(first, last + 1)[None]
    info = mne.create_info(1, SFREQ, "eeg")

    def channel(ch):
        x = (eeg[ch] - mean) * gain
        x = mne.filter.filter_data(x, SFREQ, 0.1, 100, n_jobs=1)
        ep = mne.EpochsArray(x[index][:, None], info, tmin=first / SFREQ, baseline=(-0.1, 0), proj=False)
        ep.resample(1000, n_jobs=1)
        return ep.get_data(copy=False)[:, 0].astype(np.float32), ep.times

    with threadpool_limits(1), ThreadPoolExecutor(WORKERS) as pool:
        out = list(pool.map(channel, range(len(eeg))))
    return np.stack([o[0] for o in out], 1), out[0][1]


def lda_time_course(x, y, groups, samples=None):
    """(D). Balanced accuracy at each sample, averaged over the leave-one-group-out folds."""
    classes, y = np.unique(y, return_inverse=True)
    folds, g = np.unique(groups, return_inverse=True)
    n_k, n_g = len(classes), len(folds)
    counts = np.zeros((n_g, n_k))
    np.add.at(counts, (g, y), 1)
    train_n = counts.sum(0) - counts
    assert (train_n > 0).all()
    order = np.argsort(g * n_k + y, kind="stable")
    x, y, g = x[order], y[order], g[order]
    cell = np.zeros((len(y), n_g * n_k))
    cell[np.arange(len(y)), g * n_k + y] = 1
    bounds = np.searchsorted(g, np.arange(n_g + 1))
    samples = range(x.shape[2]) if samples is None else samples

    def at(t):
        d = x[:, :-1, t].astype(float)
        d -= d.mean(0)
        sums = (cell.T @ d).reshape(n_g, n_k, -1)
        scatter = np.stack([d[a:b].T @ d[a:b] for a, b in zip(bounds[:-1], bounds[1:])])
        means = (sums.sum(0) - sums) / train_n[..., None]
        within = scatter.sum(0) - scatter - np.einsum("gk,gki,gkj->gij", train_n, means, means, optimize=True)
        w = np.linalg.solve(within, means.transpose(0, 2, 1))
        b = -0.5 * np.einsum("gki,gik->gk", means, w)
        hit = np.empty(len(y))
        for f, (a, z) in enumerate(zip(bounds[:-1], bounds[1:])):
            hit[a:z] = np.argmax(d[a:z] @ w[f] + b[f], 1) == y[a:z]
        right = np.bincount(g * n_k + y, hit, n_g * n_k).reshape(n_g, n_k)
        with np.errstate(invalid="ignore"):
            return np.nanmean(right / counts, 1).mean()

    with threadpool_limits(1), ThreadPoolExecutor(WORKERS) as pool:
        return np.array(list(pool.map(at, samples)))


def lda_check(x, y, groups, samples):
    """The same accuracies from scikit-learn, as functions.py computes them (all 64 channels, SVD solver)."""
    from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
    from sklearn.model_selection import LeaveOneGroupOut, cross_val_score
    k = len(np.unique(y))
    clf = LinearDiscriminantAnalysis(priors=np.ones(k) / k)
    with threadpool_limits(1):
        return np.array([cross_val_score(clf, x[:, :, t].astype(float), y, groups=groups, cv=LeaveOneGroupOut(),
                                         scoring="balanced_accuracy", n_jobs=1).mean() for t in samples])


def smooth(acc):
    """(S). Participant by time array, smoothed over time."""
    return pd.DataFrame(np.asarray(acc).T).rolling(10, center=True, min_periods=1).mean().to_numpy().T


def _bf(t, n, intervals):
    """Bayes factor of a Cauchy(0, RSCALE) prior truncated to `intervals`, against delta = 0, for each t."""
    t = np.atleast_1d(np.asarray(t, float))
    total, mass = np.zeros_like(t), 0.0
    for low, high in intervals:
        # delta = tan(u) maps the interval onto a finite one.
        u = np.linspace(np.arctan(low), np.arctan(high), 1501)[1:-1] if np.isinf([low, high]).any() \
            else np.linspace(np.arctan(low), np.arctan(high), 1501)
        d = np.tan(u)
        weight = stats.cauchy.pdf(d, scale=RSCALE) * (1 + d ** 2)
        keep = np.abs(d) < 15  # effect sizes beyond this have no likelihood here
        like = np.zeros((len(t), len(d)))
        like[:, keep] = np.nan_to_num(stats.nct.pdf(t[:, None], n - 1, d[keep][None] * np.sqrt(n)))
        total += integrate.simpson(like * weight, x=u, axis=1)
        mass += stats.cauchy.cdf(high, scale=RSCALE) - stats.cauchy.cdf(low, scale=RSCALE)
    return total / mass / stats.t.pdf(t, n - 1)


def t_stat(x):
    return x.mean(0) / (x.std(0, ddof=1) / np.sqrt(len(x)))


def bf_chance(acc, chance):
    """(B), against chance: effects of 0.5 and larger against the point null."""
    return _bf(t_stat(acc - chance), len(acc), [(0.5, np.inf)])


def bf_difference(a, b):
    """(B), paired: effects below -0.5 or above 0.5 against the point null."""
    return _bf(t_stat(a - b), len(a), [(-np.inf, -0.5), (0.5, np.inf)])


def runs(flag, ms, minimum=9, start=0, stop=800):
    """Runs of at least `minimum` consecutive samples from start to stop: (first ms, last ms, samples)."""
    inside = np.flatnonzero((ms >= start - 0.5) & (ms <= stop + 0.5))
    out, begin = [], None
    for i in list(inside) + [None]:
        if i is not None and flag[i]:
            begin = i if begin is None else begin
            end = i
        elif begin is not None:
            if end - begin + 1 >= minimum:
                out.append((float(round(ms[begin], 1)), float(round(ms[end], 1)), int(end - begin + 1)))
            begin = None
    return out


def onset(run_list, earliest=50):
    """First sample of the first run that starts after 50 ms (T), or nan."""
    later = [r[0] for r in run_list if r[0] > earliest]
    return later[0] if later else np.nan
E
cat > $TMPDIR/t1.py <<'E'
import sys,time,resource;sys.path.insert(0,'.')
import numpy as np,kanizsa_eeg as k
T=time.time()
def tick(m):
    global T;print(m,round(time.time()-T,1),'s',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000,'MB',flush=True);T=time.time()
F=k.list_files();s=sys.argv[1];ev=k.load_events(F,s);e,st,h=k.load_bdf(F,s);tick('load')
at,v=k.trigger_onsets(st);u,c=np.unique(v,return_counts=True);print(h['labels'][64:],set(h['unit'][:64]),set(h['gain'][:64]),dict(zip(u.tolist(),c.tolist())))
for code in u: 
    m=np.isin(ev.onsetsample,at[v==code]).mean()
    if m>.1: print('code',code,'frac of tsv onsets',m)
x,t=k.preprocess(e,h['gain'][0],ev.onsetsample.to_numpy());del e;tick('prep')
print(x.shape,t[:2],t[-1],'sd per chan',np.round(np.percentile(x.std((0,2)),[0,50,100]),1), 'sum0',np.abs(x.sum(1)).max())
nt=(ev.istarget==0).to_numpy();a=k.lda_time_course(x[nt],ev.aligned[nt],ev.sequencenumber[nt]);tick('align')
print('align',np.round(a[::50],3))
p=nt&(ev.partial&ev.aligned).to_numpy()
for l in('category','object'):
    b=k.lda_time_course(x[p],ev[l][p],ev.sequencenumber[p]);tick(l);print(np.round(b[::50],3))
    S=[150,250,400];print('sk',k.lda_check(x[p],ev[l][p].to_numpy(),ev.sequencenumber[p].to_numpy(),S),b[S]);tick('sk')
S=[250,400];print('sk',k.lda_check(x[nt],ev.aligned[nt].to_numpy(),ev.sequencenumber[nt].to_numpy(),S),a[S])
if s=='sub-01':
    r=np.array([-2,0,1.5,3,5,9.]);T=time.time();print(k._bf(r,27,[(.5,np.inf)]),k._bf(r,27,[(-np.inf,-.5),(.5,np.inf)]),k._bf(r,27,[(-np.inf,np.inf)]));tick('bf')
E
W="uv run --no-project --with mne,scikit-learn,pandas,requests,threadpoolctl python -W ignore $TMPDIR/t1.py"
$W sub-01; $W sub-26; date -u
```

```
Downloading fonttools (6.4MiB)
Downloading pillow (6.8MiB)
Downloading kiwisolver (1.4MiB)
Downloading scipy (33.7MiB)
Downloading matplotlib (9.4MiB)
Downloading scikit-learn (9.1MiB)
Downloading mne (7.3MiB)
 Downloaded kiwisolver
 Downloaded fonttools
 Downloaded pillow
 Downloaded mne
 Downloaded matplotlib
 Downloaded scikit-learn
 Downloaded scipy
Installed 31 packages in 70ms
load 6.3 s 1501 MB
['Status'] {'uV'} {np.float64(0.031249942257996932)} {4: 2, 20740: 2, 32516: 4510, 32772: 1, 34564: 24, 36612: 24, 40708: 4459, 65284: 2}
code 40708 frac of tsv onsets 1.0
prep 96.0 s 3576 MB
(4459, 64, 900) [-0.10009766 -0.09909766] 0.79890234375 sd per chan [  6.4  12.1 109.1] sum0 0.0013885498
[... 39 more lines not kept]
```

**Agent**

Decoding matches scikit-learn exactly. Preprocessing takes 96 s per subject, about 43 min for everyone, so I'm profiling it for an equivalent faster route.

**Agent calls Bash**

```bash
cd entries/ramirez-haro-2026; cat > $TMPDIR/t2.py <<'E'
import time,numpy as np,mne
from scipy import fft
from threadpoolctl import threadpool_limits
mne.set_log_level('ERROR')
SF=2048
with threadpool_limits(1):
    r=np.random.default_rng(0);n=2181*SF;x=np.cumsum(r.normal(size=n))*.1+r.normal(size=n)*5+3000
    t=time.time();y=mne.filter.filter_data(x,SF,.1,100,n_jobs=1);print('mne filter',time.time()-t)
    t=time.time();h=mne.filter.create_filter(x,SF,.1,100);print('design',time.time()-t,len(h))
    half=(len(h)-1)//2
    t=time.time();ne=min(len(h),n)-1
    # MNE pads by reflect_limited n_edge each side
    p=mne.cuda._smart_pad if hasattr(mne.cuda,'_smart_pad') else None
    left=2*x[0]-x[ne:0:-1];right=2*x[-1]-x[-2:-ne-2:-1]
    z=np.concatenate([left,x,right]);N=fft.next_fast_len(len(z)+len(h),real=True)
    H=fft.rfft(h,N);Y=fft.irfft(fft.rfft(z,N)*H,N)[ne+half:ne+half+n];print('fft',time.time()-t,'maxdiff',abs(Y-y).max(),y.std())
    on=np.sort(r.integers(5000,n-5000,4460));idx=on[:,None]+np.arange(-205,1639)
    info=mne.create_info(1,SF,'eeg')
    def ep(d):
        e=mne.EpochsArray(d[:,None],info,tmin=-205/SF,baseline=(-.1,0),proj=False);e.resample(1000,n_jobs=1);return e.get_data(copy=False)[:,0]
    t=time.time();E=y[idx];print('index',time.time()-t)
    t=time.time();A=ep(E);print('ep mne',time.time()-t)
    t=time.time();R=ep(np.eye(1844));print('R',time.time()-t,R.shape);t=time.time();B=E@R;print('matmul',time.time()-t,'maxdiff',abs(A-B).max(),A.std())
E
uv run --no-project --with mne,scikit-learn,pandas,requests,threadpoolctl python -W ignore $TMPDIR/t2.py
```

```
mne filter 0.8552145957946777
design 0.10818290710449219 67585
fft 0.29041123390197754 maxdiff 2.1010415629518775e-12 4.6931262769016415
index 0.012403011322021484
ep mne 0.6004486083984375
R 0.23592472076416016 (1844, 900)
matmul 0.32128071784973145 maxdiff 3.552713678800501e-14 3.1575438604057946
```

**Agent**

Both steps have equivalent forms, agreeing to 1e-12, that are much faster. I'll put them in the helper along with a function that checks them against MNE itself.

**Agent calls Bash**

```bash
cd entries/ramirez-haro-2026; python3 - <<'E'
s=open('kanizsa_eeg.py').read()
a=s.index('def preprocess(');b=s.index('def lda_time_course(')
new='''FIRST, LAST = round(-0.1 * SFREQ), round(0.8 * SFREQ)


def mne_epochs(x):
    """Baseline-correct and resample epochs (trial by sample) of one channel with MNE."""
    info = mne.create_info(1, SFREQ, "eeg")
    ep = mne.EpochsArray(x[:, None], info, tmin=FIRST / SFREQ, baseline=(-0.1, 0), proj=False)
    ep.resample(1000, n_jobs=1)
    return ep.get_data(copy=False)[:, 0], ep.times


def preprocess(eeg, gain, onsets, channels=range(64)):
    """(P). Epochs in microvolts, trial by channel by time (float32), and times in s.

    MNE's filter is applied as one FFT product, and MNE's baseline correction and resampling, which are linear,
    as the matrix they give for unit impulses. `mne_check` compares the result with MNE called directly.
    """
    mean = np.zeros(eeg.shape[1])
    for row in eeg:
        mean += row
    mean /= len(eeg)
    index = onsets[:, None] + np.arange(FIRST, LAST + 1)[None]
    n = eeg.shape[1]
    kernel = mne.filter.create_filter(np.zeros(n), SFREQ, 0.1, 100)
    edge, half = len(kernel) - 1, (len(kernel) - 1) // 2
    size = fft.next_fast_len(n + 2 * edge + len(kernel), real=True)
    kernel_f = fft.rfft(kernel, size)
    resampler, times = mne_epochs(np.eye(LAST - FIRST + 1))
    out = np.empty((len(onsets), len(channels), len(times)), np.float32)

    def channel(i):
        x = (eeg[channels[i]] - mean) * gain
        padded = np.concatenate([2 * x[0] - x[edge:0:-1], x, 2 * x[-1] - x[-2:-edge - 2:-1]])
        y = fft.irfft(fft.rfft(padded, size) * kernel_f, size)[edge + half:edge + half + n]
        out[:, i] = y[index] @ resampler

    with threadpool_limits(1), ThreadPoolExecutor(WORKERS) as pool:
        list(pool.map(channel, range(len(channels))))
    return out, times


def mne_check(eeg, gain, onsets, ch):
    """One channel's epochs from MNE's own filter, baseline and resampling."""
    x = (eeg[ch] - eeg.mean(0)) * gain
    y = mne.filter.filter_data(x, SFREQ, 0.1, 100, n_jobs=1)
    return mne_epochs(y[onsets[:, None] + np.arange(FIRST, LAST + 1)[None]])[0]


'''
s=s[:a]+new+s[b:]
s=s.replace("from scipy import integrate, stats","from scipy import fft, integrate, stats").replace("import io\nimport re\n","import io\n")
open('kanizsa_eeg.py','w').write(s)
t=open(__import__('os').environ['TMPDIR']+'/t1.py').read()
t=t.replace(";del e;tick('prep')",";tick('prep');q=k.mne_check(e,h['gain'][0],ev.onsetsample.to_numpy(),47);print('mne maxdiff',abs(q-x[:,47]).max(),q.std());del e;tick('chk')")
open(__import__('os').environ['TMPDIR']+'/t1.py','w').write(t)
E
uv run --no-project --with mne,scikit-learn,pandas,requests,threadpoolctl python -W ignore $TMPDIR/t1.py sub-02; date -u
```

```
load 9.9 s 1491 MB
['Status'] {'uV'} {np.float64(0.031249942257996932)} {4: 2, 516: 1, 32516: 4515, 34564: 24, 36612: 24, 40708: 4465}
code 40708 frac of tsv onsets 1.0
prep 18.4 s 3597 MB
mne maxdiff 3.80169385039153e-06 7.965064900835507
chk 1.1 s 3597 MB
(4465, 64, 900) [-0.10009766 -0.09909766] 0.79890234375 sd per chan [ 6.   9.6 31.8] sum0 0.0004196167
align 3.0 s 3597 MB
align [0.479 0.5   0.506 0.477 0.499 0.502 0.51  0.499 0.505 0.498 0.512 0.501
 0.515 0.507 0.518 0.506 0.503 0.521]
category 1.6 s 3597 MB
[0.5   0.5   0.485 0.487 0.495 0.518 0.501 0.504 0.517 0.487 0.502 0.483
 0.473 0.469 0.471 0.49  0.506 0.489]
sk [0.48742333 0.51787507 0.51652286] [0.48742333 0.51787507 0.51652286]
sk 0.8 s 3597 MB
object 2.6 s 3597 MB
[0.037 0.028 0.037 0.035 0.024 0.032 0.038 0.03  0.041 0.033 0.025 0.041
 0.046 0.027 0.037 0.034 0.04  0.029]
sk [0.03528238 0.03171081 0.04050948] [0.03528238 0.03171081 0.04050948]
sk 0.5 s 3597 MB
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ramirez-haro-2026; cat >> kanizsa_eeg.py <<'E'


def usable_subjects(files):
    """Subjects with both a recording and an events table."""
    subs = sorted({f.split("/")[0] for f in files if f.startswith("sub-")})
    return [s for s in subs if bdf_name(s) in files and events_name(s) in files]


def decode_subject(ev, raw):
    """All decoding time courses of one subject, and the numbers used to check its recording.

    Keys of the accuracies: (label, trials, folds). Folds are the 24 sequences (Methods) or, as a variant for
    category and object, the 12 values of `blocksequencenumber` (functions.py, run_main_decoding).
    The label "partial", partial against full image, is not a claim of the paper. It is the code's
    "position" control and serves here to check that the events and the EEG share a clock.
    """
    eeg, status, head = raw
    onsets = ev.onsetsample.to_numpy()
    at, value = trigger_onsets(status)
    stim = at[value == 40708]  # the stimulus-onset code of run_preprocess
    x, times = preprocess(eeg, head["gain"][0], onsets)
    sd = x.std((0, 2))
    info = {"start": head["start"], "seconds": eeg.shape[1] / SFREQ, "extra channels": head["ns"] - 65,
            "onset triggers": len(stim), "events": len(ev), "events on a trigger": int(np.isin(onsets, stim).sum()),
            "channel SD median uV": float(np.median(sd)), "channel SD max uV": float(sd.max())}
    shown = (ev.istarget == 0).to_numpy()
    aligned, partial = ev.aligned.to_numpy(), ev.partial.to_numpy()
    acc = {}

    def run(label, trials, mask, folds="sequencenumber"):
        acc[label, trials, ev[folds].nunique()] = lda_time_course(
            x[mask], ev[label].to_numpy()[mask], ev[folds].to_numpy()[mask])

    run("partial", "all", shown)
    run("aligned", "all", shown)
    run("aligned", "partial only", shown & partial)
    for name, side in (("aligned", aligned), ("misaligned", ~aligned)):
        for label in ("category", "object"):
            for folds in ("sequencenumber", "blocksequencenumber"):
                run(label, name, shown & partial & side, folds)
    return acc, info, times, x


def decode_all(files, subjects, check=None, log=print):
    """Decode every subject, one recording at a time while the next one loads.

    Returns {key: subject by time array}, a table of checks, the times in ms, and, for the subject `check`, the
    comparison of the fast routines with MNE and scikit-learn.
    """
    import time
    accs, infos, compared = [], [], None
    with ThreadPoolExecutor(1) as ahead:
        nxt = ahead.submit(load_bdf, files, subjects[0])
        for i, sub in enumerate(subjects):
            began = time.time()
            raw = nxt.result()
            if i + 1 < len(subjects):
                nxt = ahead.submit(load_bdf, files, subjects[i + 1])
            ev = load_events(files, sub)
            acc, info, times, x = decode_subject(ev, raw)
            if sub == check:
                compared = compare_routines(ev, raw, x, acc)
            accs.append(acc)
            infos.append({"subject": sub, **info})
            del raw, x
            log(f"{sub} {time.time() - began:.0f} s", end="; ", flush=True)
    return ({k: np.stack([a[k] for a in accs]) for k in accs[0]}, pd.DataFrame(infos).set_index("subject"),
            times * 1000, compared)


def compare_routines(ev, raw, x, acc):
    """Largest differences between this module's preprocessing and decoding and MNE's and scikit-learn's."""
    eeg, _, head = raw
    own = x[:, 47]
    direct = mne_check(eeg, head["gain"][0], ev.onsetsample.to_numpy(), 47)
    out = [("epochs of channel 48, uV, against MNE", float(np.abs(own - direct).max()), float(direct.std()))]
    shown = (ev.istarget == 0).to_numpy()
    mask = shown & (ev.partial & ev.aligned).to_numpy()
    samples = [150, 250, 400, 600]
    for label, key, m in (("aligned", "all", shown), ("category", "aligned", mask), ("object", "aligned", mask)):
        sk = lda_check(x[m], ev[label].to_numpy()[m], ev.sequencenumber.to_numpy()[m], samples)
        out.append((f"accuracy, {label}, 4 samples, against scikit-learn",
                    float(np.abs(sk - acc[label, key, 24][samples]).max()), float(sk.mean())))
    return pd.DataFrame(out, columns=["what", "largest difference", "SD or mean of the values"])
E
cat > $TMPDIR/full.py <<'E'
import sys,os,pickle;sys.path.insert(0,'.')
import kanizsa_eeg as k
k.WORKERS=2;i=int(sys.argv[1]);F=k.list_files();S=k.usable_subjects(F)[i::2]
r=k.decode_all(F,S,check='sub-01');print(r[3]);pickle.dump((S,)+r,open(os.environ['TMPDIR']+f'/acc{i}.pkl','wb'))
E
R="uv run --no-project --with mne,scikit-learn,pandas,requests,threadpoolctl python -W ignore $TMPDIR/full.py"
time ( $R 0 > $TMPDIR/l0 2>&1 & $R 1 > $TMPDIR/l1 2>&1 & 
curl -s "https://api.github.com/repos/Almudena607/illusory-occlusion/git/trees/6749109915937bd66b5042d21cb221cf0eed0e22?recursive=1" | python3 -c "
import json,sys
for t in json.load(sys.stdin)['tree']:
    if t['type']=='blob' and not t['path'].endswith(('.png','.jpg')): print(t['path'],t['size'])" | head -60
curl -s "https://api.github.com/repos/Almudena607/illusory-occlusion/commits?per_page=3" | grep -E '"date"|"sha"' | head -4
curl -s "https://api.osf.io/v2/nodes/x6fv9/files/" | head -c 600; curl -s "https://api.osf.io/v2/nodes/x6fv9/children/" | head -c 300
wait ); cat $TMPDIR/l0 $TMPDIR/l1; date -u
```

**Agent calls Bash**

```bash
cd  grep -n "add_argument\|default=" tools/entry.py | head -30; cat schemas/attempt.schema.json | head -c 9000; cat .gitignore; sed -n 1,60p entries/hassall-2022/entry.yaml
```

Result: the fetched text is not kept.

```
261:                                                  default="")
735:    parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
736:    parser.add_argument("entry", type=Path, nargs="+",
738:    parser.add_argument("--output-dir", type=Path, help="where executed notebooks go")
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740:    parser.add_argument("--max-minutes", type=float, default=60,
742:    parser.add_argument("--fresh", action="store_true",
744:    parser.add_argument("--python", help="lock: the Python version to lock for (default: the entry's); "
746:    parser.add_argument("--before", type=Path, help="upgrade-python: the executed notebooks to compare with "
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
[... 357 more lines not kept]
```

**Agent**

The even half finished, but the other stopped at sub-12: its file is smaller than its own header says. I'm checking every recording's size against its header and the last event.

**Agent calls Bash**

```bash
cd entries/ramirez-haro-2026; cat > $TMPDIR/sz.py <<'E'
import sys;sys.path.insert(0,'.')
import kanizsa_eeg as k
from concurrent.futures import ThreadPoolExecutor
F=k.list_files()
def f(s):
    f_=F[k.bdf_name(s)];h=k.bdf_header(f_['urls'][0]);rec=(int(f_['size'])-h['bytes'])/(h['ns']*h['samples']*3)
    o=[s,h['records'],round(rec,3)]
    if k.events_name(s) in F:
        e=k.load_events(F,s);o+=[round(e.onset.max(),1),int((e.onset+.8>rec).sum()),sorted(set(e.sequencenumber[e.onset+.8>rec]))]
    return o
S=sorted({x.split('/')[0] for x in F if x.endswith('.bdf')})
with ThreadPoolExecutor(8) as p:
    for r in p.map(f,S): print(*r,'<<<' if r[1]!=r[2] else '')
h=k.requests.head(F[k.bdf_name('sub-12')]['urls'][0]);print(h.headers.get('Content-Length'),F[k.bdf_name('sub-12')]['id'])
E
uv run --no-project --with mne,scikit-learn,pandas,requests,threadpoolctl python -W ignore $TMPDIR/sz.py
sed -n 1,400p <(curl -s https://raw.githubusercontent.com/Almudena607/illusory-occlusion/6749109915937bd66b5042d21cb221cf0eed0e22/eeg/data/steps.ipynb | python3 -c "
import json,sys
for i,c in enumerate(json.load(sys.stdin)['cells']):
    print('#####',i,c['cell_type']);print(''.join(c['source'])[:3500])
    for o in c.get('outputs',[]):
        print('>>',''.join(o.get('text',o.get('data',{}).get('text/plain','')))[:700])")
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/ramirez-haro-2026; python3 - <<'E'
s=open('kanizsa_eeg.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
r('''    assert head["bytes"] + nrec * ns * spr * 3 == int(f["size"])
''','''    # A file can hold fewer records than its header declares (sub-12); only complete ones are read.
    held = (int(f["size"]) - head["bytes"]) / (ns * spr * 3)
    head["records held"] = held
    nrec = min(nrec, int(held))
''')
r('''    The label "partial",''','''    Only sequences recorded to the end are used, which matters for sub-12, whose file is cut short.
    The label "partial",''')
r('''    Keys of the accuracies: (label, trials, folds). Folds are the 24 sequences (Methods) or, as a variant for
    category and object, the 12 values of `blocksequencenumber`''','''    Keys of the accuracies: (label, trials, folds). Folds are "sequences", the 24 sequences (Methods), or, as a
    variant for category and object, "blocks", the 12 values of `blocksequencenumber`''')
r('''    onsets = ev.onsetsample.to_numpy()
    at, value''','''    cut = ev.onsetsample + LAST >= eeg.shape[1]
    all_events, ev = len(ev), ev[~ev.sequencenumber.isin(ev.sequencenumber[cut])]
    onsets = ev.onsetsample.to_numpy()
    at, value''')
r('''"events": len(ev), "events on''','''"events": all_events, "events used": len(ev),
            "sequences used": ev.sequencenumber.nunique(), "used events on''')
r('''        acc[label, trials, ev[folds].nunique()] = lda''','''        acc[label, trials, "blocks" if folds.startswith("block") else "sequences"] = lda''')
r('acc[label, key, 24]','acc[label, key, "sequences"]')
r('"seconds": eeg.shape[1] / SFREQ,','"seconds declared": head["records"] * head["seconds"],\n            "seconds held": round(head["records held"] * head["seconds"], 1),')
open('kanizsa_eeg.py','w').write(s)
import os
p=os.environ['TMPDIR']+'/full.py';t=open(p).read()
t=t.replace("F)[i::2]","F)[::2][i-2::2]");open(p,'w').write(t)
E
R="uv run --no-project --with mne,scikit-learn,pandas,requests,threadpoolctl python -W ignore $TMPDIR/full.py"
$R 2 > $TMPDIR/l2 2>&1 & $R 3 > $TMPDIR/l3 2>&1 & wait; cat $TMPDIR/l2 $TMPDIR/l3; date -u
```

```
sub-01 87 s; sub-05 70 s; sub-10 64 s; sub-14 69 s; sub-18 70 s; sub-24 69 s; sub-28 60 s;                                                 what  ...  SD or mean of the values
0              epochs of channel 48, uV, against MNE  ...                  7.490094
1  accuracy, aligned, 4 samples, against scikit-l...  ...                  0.500343
2  accuracy, category, 4 samples, against scikit-...  ...                  0.490150
3  accuracy, object, 4 samples, against scikit-learn  ...                  0.033079

[4 rows x 3 columns]
sub-03 79 s; sub-08 69 s; sub-12 55 s; sub-16 74 s; sub-20 69 s; sub-26 67 s; sub-30 68 s; None
Tue Dec 29 21:10:53 UTC 2026
```

**Agent**

Both halves are done. Next I'm evaluating every criterion on the interim accuracies, before writing the notebook.

**Agent calls Bash**

```bash
cd entries/ramirez-haro-2026; cat > $TMPDIR/an.py <<'E'
import sys,os,pickle;sys.path.insert(0,'.')
import numpy as np,pandas as pd,kanizsa_eeg as k
D=os.environ['TMPDIR'];S=[];A={};I=[]
for i in(1,2,3):
    s,a,info,ms,_=pickle.load(open(f'{D}/acc{i}.pkl','rb'));S+=s;I.append(info)
    for key,v in a.items():
        key=(key[0],key[1],{24:'sequences',12:'blocks'}.get(key[2],key[2]));A.setdefault(key,[]).append(v)
o=np.argsort(S);A={q:np.concatenate(v)[o] for q,v in A.items()};S=np.array(S)[o]
pickle.dump((S,A,ms),open(D+'/all.pkl','wb'))
pd.set_option('display.width',250,'display.max_columns',30);print(pd.concat(I).sort_index().to_string())
se=lambda x:x.std(0)/np.sqrt(len(x))
def show(tag,keep,sm=True):
    print('=======',tag)
    B={q:(k.smooth(v[keep]) if sm else v[keep]) for q,v in A.items()}
    for q,v in B.items():
        ch=.5 if q[0]!='object' else 1/30
        bf=k.bf_chance(v,ch);m=v.mean(0);c=m-se(v)>ch
        print(q,'peak %.4f@%d'%(m[(ms>=0)].max(),ms[ms>=0][m[ms>=0].argmax()]),'maxBF %.3g@%d'%(bf[ms>=0].max(),ms[ms>=0][bf[ms>=0].argmax()]))
        print('   T1',k.runs(bf>2,ms));print('   T2',k.runs(bf>6,ms))
        print('   c ',k.runs(c,ms))
        w1=(ms>=100)&(ms<=350);w2=(ms>350);w3=(ms>=100)&(ms<=400);w4=ms>400
        print('   share abc',[[round(float(f[w].mean()),2) for w in(w1,w2,w3,w4)] for f in(m>ch,c,bf>1)])
    for l in('category','object'):
        for f in('sequences','blocks'):
            a,b=B[l,'aligned',f],B[l,'misaligned',f];d=k.bf_difference(a,b);z=ms>=0;i=np.flatnonzero(z)[d[z].argmax()]
            print('DIFF',l,f,'max %.2f@%d diff(al-mis) %.4f'%(d[i],ms[i],(a-b).mean(0)[i]),'T3',k.runs(d>=3,ms),'<1 %.2f <1/3 %.2f'%((d[z]<1).mean(),(d[z]<1/3).mean()),'>1:',k.runs(d>1,ms,1))
            for w in((90,121),(200,300),(200,800)):
                q=np.flatnonzero((ms>=w[0])&(ms<=w[1]));j=q[d[q].argmax()];print('    win',w,'%.2f@%d mis-al %.4f'%(d[j],ms[j],(b-a).mean(0)[j]))
al=np.ones(27,bool);show('all',al);show('no12',S!='sub-12');show('unsmoothed',al,False)
p=A['partial','all','sequences'];z=ms<0;pk=p[:,ms>0].max(1);print('partial ctrl',dict(zip(S,zip(pk.round(3),ms[ms>0][p[:,ms>0].argmax(1)].round(),p[:,z].max(1).round(3)))))
E
uv run --no-project --with mne,scikit-learn,pandas,requests,threadpoolctl python -W ignore $TMPDIR/an.py
```

```
start  seconds  extra channels  onset triggers  events  events on a trigger  channel SD median uV  channel SD max uV  seconds declared  seconds held  events used  sequences used  used events on a trigger
subject                                                                                                                                                                                                                        
sub-01   19.12.2310.53.05      NaN               0            4459    4459                  NaN             12.143919         109.080200            2181.0        2181.0       4459.0            24.0                    4459.0
sub-02   19.12.2317.18.58   2234.0               0            4465    4465               4465.0              9.602151          31.827318               NaN           NaN          NaN             NaN                       NaN
sub-03   18.01.2414.42.03      NaN               0            4457    4457                  NaN              8.803190          23.682306            2294.0        2294.0       4457.0            24.0                    4457.0
sub-04   24.01.2415.30.08   2265.0               0            4460    4460               4460.0              6.346710          22.362616               NaN           NaN          NaN             NaN                       NaN
sub-05   25.01.2418.47.05      NaN               0            4475    4475                  NaN              8.605135          18.389851            2149.0        2149.0       4475.0            24.0                    4475.0
sub-07   31.01.2416.39.01   2272.0               0            4459    4459               4459.0              5.160504          12.153190               NaN           NaN          NaN             NaN                       NaN
sub-08   01.02.2411.18.48      NaN               0            4462    4462                  NaN              8.793581          39.437214            2544.0        2544.0       4462.0            24.0                    4462.0
sub-
[... 236 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ramirez-haro-2026; cat > $TMPDIR/an2.py <<'E'
import sys,os,pickle;sys.path.insert(0,'.')
import numpy as np,pandas as pd,kanizsa_eeg as k,io
S,A,ms=pickle.load(open(os.environ['TMPDIR']+'/all.pkl','rb'))
for tag,kp in(('all',S==S),('no12',S!='sub-12')):
    B={q:k.smooth(v[kp]) for q,v in A.items()};z=ms>-.5
    pk=lambda c:(ms[z][c[z].argmax()].round(1),c[z].max().round(4))
    print(tag,'align',pk(B['aligned','all','sequences'].mean(0)))
    for l in('category','object'):
        for f in('sequences','blocks'):
            a,b=B[l,'aligned',f],B[l,'misaligned',f];print(l,f,'al',pk(a.mean(0)),'mis',pk(b.mean(0)),'mean',pk((a+b).mean(0)/2))
    for l in('aligned','category','object'):
        for s,d in(('all',1),) if l=='aligned' else (('aligned',3),('misaligned',4)):
            v=B[l,s,'sequences'];ch=k.CHANCE.get(l,.5);n=len(v)
            print(l,s,'curve onsets ddof0,ddof1,narrow',[k.onset(k.runs(v.mean(0)-v.std(0,ddof=dd)/np.sqrt(n*m)>ch,ms)) for dd,m in((0,1),(1,1),(0,d))])
F=k.list_files();p=pd.read_csv(io.BytesIO(k.get(F['participants.tsv']['urls'][0])),sep='\t');q=p[p.participant_id!='sub-22']
print(p.gender.value_counts().to_dict(),p.age.mean(),p.age.std(),q.gender.value_counts().to_dict(),q.age.mean(),q.age.std(),q.age.std(ddof=0));r=q[~q.participant_id.isin(['sub-06','sub-23'])];print(r.gender.value_counts().to_dict(),r.age.mean())
e,st,h=k.load_bdf(F,'sub-22');at,v=k.trigger_onsets(st);u,c=np.unique(v,return_counts=True);print(dict(zip(u.tolist(),c.tolist())),h['start']);on=at[v==40708]/2048;print(on[:3],on[-3:],np.round(np.sort(np.diff(on))[-30:],1))
E
uv run --no-project --with mne,scikit-learn,pandas,requests,threadpoolctl python -W ignore $TMPDIR/an2.py; cd ../..; sed -n 1,30p questions/fouke-2025.yaml; python3 - <<'E'
import json;d=json.load(open('schemas/attempt.schema.json'))['properties'];print(json.dumps(d['findings'])[:3500]);print(list(d['outcomes']['items']['properties']))
E
date -u
```

```
all align (np.float64(436.9), np.float64(0.5058))
category sequences al (np.float64(561.9), np.float64(0.5086)) mis (np.float64(233.9), np.float64(0.5113)) mean (np.float64(233.9), np.float64(0.5083))
category blocks al (np.float64(561.9), np.float64(0.5097)) mis (np.float64(227.9), np.float64(0.5094)) mean (np.float64(236.9), np.float64(0.5075))
object sequences al (np.float64(298.9), np.float64(0.0386)) mis (np.float64(106.9), np.float64(0.0388)) mean (np.float64(93.9), np.float64(0.0371))
object blocks al (np.float64(298.9), np.float64(0.0385)) mis (np.float64(118.9), np.float64(0.0386)) mean (np.float64(118.9), np.float64(0.0377))
aligned all curve onsets ddof0,ddof1,narrow [63.9, 138.9, 63.9]
category aligned curve onsets ddof0,ddof1,narrow [112.9, 112.9, 105.9]
category misaligned curve onsets ddof0,ddof1,narrow [114.9, 114.9, 113.9]
object aligned curve onsets ddof0,ddof1,narrow [71.9, 71.9, 50.9]
object misaligned curve onsets ddof0,ddof1,narrow [76.9, 76.9, 74.9]
no12 align (np.float64(205.9), np.float64(0.5055))
category sequences al (np.float64(561.9), np.float64(0.5085)) mis (np.float64(233.9), np.float64(0.5125)) mean (np.float64(233.9), np.float64(0.509))
category blocks al (np.float64(561.9), np.float64(0.5093)) mis (np.float64(227.9), np.float64(0.5107)) mean (np.float64(238.9), np.float64(0.5085))
object sequences al (np.float64(298.9), np.float64(0.0385)) mis (np.float64(106.9), np.float64(0.039)) mean (np.float64(93.9), np.float64(0.0371))
object blocks al (np.float64(298.9), np.float64(0.0385)) mis (np.float64(104.9), np.float64(0.0389)) mean (np.float64(118.9), np.float64(0.0379))
aligned all curve onsets ddof0,ddof1,narrow [138.9, 138.9, 138.9]
category aligned curve onsets ddof0,ddof1,narrow [114.9, 114.9, 110.9]
category misaligned curve onsets ddof0,ddof1,narrow [114.9, 114.9, 112.9]
object aligned curve onsets ddof0,ddof1,narrow [71.9, 71.9, 50.9]
object misaligned curve onsets ddof0,ddof1,narrow [75.9, 75.9, 73.9]
[... 10 more lines not kept]
```

**Agent**

Every criterion can now be evaluated. The notebook will have two figures, so I'm loading the chart guidance first.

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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/41b5b61efd74e8ea9ebfec7115b97524/dataviz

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
cd /tmp/claude-1001/bundled-skills/2.1.354/41b5b61efd74e8ea9ebfec7115b97524/dataviz/references; grep -n -i -m30 "slot\|surface\|ink\|grid" palette.md | cut -c1-220
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
35:  --surface-1:      #191919;
50:dark surface, not a separate palette:
52:| Slot | Hue | Light | Dark |
70:chart forms carry a series cap: **the first three slots validate all-pairs
73:facet: the fourth slot puts yellow and orange on screen
76:both modes, so re-ordering cannot raise the cap. Four light-mode slots (orange,
77:aqua, yellow, magenta) sit below 3:1 contrast on the light surface: the
79:steps sit in the dark band (OKLCH L ~ 0.48-0.70), clear 3:1 on the dark surface,
83:The slot **ordering** is the CVD-safety mechanism, not cosmetic - candidate
93:once, the second takes the next categorical slot's hue (orange), each as its own
105:to recede toward the surface. For an **ordinal** ramp (discrete ordered marks -
106:funnel stages, tiers - validated with `--ordinal`), the step nearest the surface
119:| role | hex | light-surface contrast | dark-surface contrast |
126:Dark: same four steps - all clear 3:1 on the dark surface (`#191919`), and good
127:is the same green as dark slot 6. On the light surface, warning and
130:deliberately distinct from the categorical slots so a status color never
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 50,68p /tmp/claude-1001/bundled-skills/2.1.354/41b5b61efd74e8ea9ebfec7115b97524/dataviz/references/palette.md; sed -n 161,175p /tmp/claude-1001/bundled-skills/2.1.354/41b5b61efd74e8ea9ebfec7115b97524/dataviz/references/palette.md
cd entries/ramirez-haro-2026
cat >> kanizsa_eeg.py <<'E'


def se(acc):
    """(S). Standard error over participants, with the standard deviation numpy gives by default, as in the paper's notebook."""
    return acc.std(0) / np.sqrt(len(acc))


def above_chance(acc, chance, ms):
    """Runs of at least 9 samples above chance from 0 to 800 ms under each reading of the claims file.

    T1 and T2 are Bayes factors above 2 and above 6; curve is the group mean minus its standard error above chance.
    """
    bf = bf_chance(acc, chance)
    return {"T1": runs(bf > 2, ms), "T2": runs(bf > 6, ms), "curve": runs(acc.mean(0) - se(acc) > chance, ms)}
E
cat > $TMPDIR/build.py <<'E'
import nbformat as nbf
C=[]
def md(s): C.append(nbf.v4.new_markdown_cell(s.strip('\n')))
def code(s,*tags):
    c=nbf.v4.new_code_cell(s.strip('\n'))
    if tags: c.metadata['tags']=list(tags)
    C.append(c)
md('''
# Reproducing Ramírez-Haro et al. (2026) from OpenNeuro ds009134

**Paper.** Ramírez-Haro A, Moerel D, Quek GL, Varlet M, Grootswagers T (2026). The neural processes of
illusory occlusion in object recognition. *Journal of Vision* 26(8):4.
[doi:10.1167/jov.26.8.4](https://doi.org/10.1167/jov.26.8.4). The claims file was written from the published
article as served by PubMed Central (PMC13505799), and from the authors' code
(`github.com/Almudena607/illusory-occlusion`, commit 6749109).

**Dataset.** [OpenNeuro ds009134](https://openneuro.org/datasets/ds009134/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds009134.v1.0.0. The paper cites no version. This is the only published snapshot, so
it is the one pinned. The `id` (checksum) of every file read is printed below.

**What the dataset holds.** Raw BioSemi EEG of the paper's EEG experiment: 28 recordings, 27 of them with an events
table, where the paper analyses 29 participants. One recording (sub-12) is cut short. The two online behavioral
experiments (Figure 2) are not in it.

No random numbers are drawn anywhere in this notebook.

| Claim | Status |
|---|---|
| fig2a-exp1-accuracy, fig2a-exp1-rt, fig2b-exp2-accuracy, fig2b-exp2-rt | blocked: data missing |
| fig3-alignment-decodable | tested |
| fig4a-category-above-chance | tested |
| fig4a-object-above-chance | tested |
| fig4a-category-time-course | tested |
| fig4a-object-time-course | tested |
| fig4c-category-no-alignment-effect | tested |
| fig4c-object-no-sustained-effect | tested |
| fig4c-object-brief-misaligned-advantage | tested |
| objects-decoded-before-illusion | tested |
| object-category-peak-after-illusion | tested |

**Method.** Letters (P), (L), (D), (S), (B) and (T) are the shared methods in the opening comment of
`claims/ramirez-haro-2026.yaml`. The helper `kanizsa_eeg.py` implements them and says where each parameter comes from.
In short: common average reference, 0.1 to 100 Hz, epochs of -100 to 800 ms, 1000 Hz; linear discriminant analysis at each
sample, leaving one sequence out; accuracies smoothed over 10 samples; Bayes factors with a Cauchy prior
truncated to effects of 0.5 and larger. The paper gives no threshold for "above chance", so
the claims file reads it as a Bayes factor above 2 (T1) or above 6 (T2) for at least 9 consecutive samples,
or as the group mean minus its standard error above chance ("curve").
''')
code('''
import io
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import integrate, stats

import kanizsa_eeg as ke

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_colwidth", 90)

files = ke.list_files()
subjects = ke.usable_subjects(files)
print(f"OpenNeuro {ke.DATASET} snapshot {ke.VERSION}: {len(files)} files; {len(subjects)} subjects with EEG and events")
began = time.time()
raw_acc, checks, ms, compared = ke.decode_all(files, subjects, check="sub-01")
print(f"\\nloaded, preprocessed and decoded in {(time.time() - began) / 60:.1f} min")
''')
md('''
## Data check

Each check of the metadata against the values is stated under its output.
''')
code('''
print(checks.to_string())
print("\\nEvents used that fall on a stimulus-onset trigger (code 40708):",
      checks["used events on a trigger"].sum(), "of", checks["events used"].sum())
print("Samples per epoch:", len(ms), "from", round(ms[0], 1), "to", round(ms[-1], 1), "ms")
print("\\nFile ids:")
for sub in subjects:
    print(sub, files[ke.bdf_name(sub)]["id"], files[ke.events_name(sub)]["id"])
''', 'sanity')
code('''
events = {s: ke.load_events(files, s) for s in subjects}
rows = []
for s, ev in events.items():
    shown = ev[ev.istarget == 0]
    rows.append({"subject": s, "events": len(ev), "targets": int(ev.istarget.sum()), "stimuli": shown.stimulus.nunique(),
                 "repeats": sorted(shown.stimulus.value_counts().unique().tolist()),
                 "sequences": ev.sequencenumber.nunique(),
                 "per sequence": sorted(shown.groupby("sequencenumber").size().unique().tolist()),
                 "sequences per block": sorted(ev.groupby("blocksequencenumber").sequencenumber.nunique().unique().tolist()),
                 "aligned": int(shown.aligned.sum()), "partial": int(shown.partial.sum()),
                 "biological": int(shown.category.sum()), "objects": shown.object.nunique(),
                 "median onset step ms": round(1000 * ev.onset.diff().median(), 1),
                 "subjectnr matches": bool((ev.subjectnr == int(s[-2:])).all())})
design = pd.DataFrame(rows).set_index("subject")
print(design.to_string())
targets = pd.concat([ev.groupby("sequencenumber").istarget.sum() for ev in events.values()])
print("\\nTargets per sequence:", targets.min(), "to", targets.max(), "(Methods: 2 to 8)")
orders = [tuple(ev.stimulus[:300]) for ev in events.values()]
print("Distinct stimulus orders (first 300 events):", len(set(orders)), "of", len(orders),
      "; distinct recording start times:", checks.start.nunique(), "; distinct file ids:",
      len({files[ke.bdf_name(s)]["id"] for s in subjects}))
one = events["sub-01"][events["sub-01"].istarget == 0]
print("\\nObject codes and names:", one.assign(name=one.stimulus.str.extract(r"_([a-z]+)\\\\d_")[0]).groupby("object").name.unique().str[0].to_dict())
''', 'sanity')
md('''
The design is the paper's: 360 stimuli (half aligned, half partial, half biological, 30 objects), each shown 12 times in
24 sequences of 180, at 2.5 Hz. Every event used falls on a stimulus-onset trigger in the recording's own
Status channel, so the events and the EEG share a clock. No two recordings or stimulus orders are the
same. Sequences hold 4 to 8 targets, inside the 2 to 8 the Methods state. sub-12's recording ends early, and only
its 19 complete sequences are used.
''')
code('''
partial = ke.smooth(raw_acc["partial", "all", "sequences"])
before, after = ms < 0, (ms >= 100) & (ms <= 400)
control = pd.DataFrame({"mean, -100 to 0 ms": partial[:, before].mean(1), "largest, -100 to 0 ms": partial[:, before].max(1),
                        "mean, 100 to 400 ms": partial[:, after].mean(1), "largest, 100 to 400 ms": partial[:, after].max(1)},
                       index=subjects)
print("Partial against full image, balanced accuracy (chance 0.5):")
print(control.round(3).to_string())
print("\\nSubjects whose mean from 100 to 400 ms is above their largest value before onset:",
      int((control["mean, 100 to 400 ms"] > control["largest, -100 to 0 ms"]).sum()), "of", len(control))
print("Subjects whose largest value from 100 to 400 ms is above their largest value before onset:",
      int((control["largest, 100 to 400 ms"] > control["largest, -100 to 0 ms"]).sum()), "of", len(control))
print("Runs with a Bayes factor above 6:", ke.above_chance(partial, 0.5, ms)["T2"])
''', 'sanity')
md('''
Whether an image is partial or full is a strong low-level contrast that the paper's code also decodes ("position").
It is at chance before onset and rises from 68 ms in the group, and every subject's best accuracy after onset exceeds
its best before, so the stimulus labels and the EEG line up in every recording.
''')
code('''
print(compared.to_string(index=False))

# The Bayes factor routine over the whole line, against the JZS integral of Rouder et al. (2009).
def jzs(t, n, r=ke.RSCALE):
    v = n - 1
    top = integrate.quad(lambda g: (1 + n * g * r**2) ** -0.5 * (1 + t**2 / ((1 + n * g * r**2) * v)) ** (-(v + 1) / 2)
                         * (2 * np.pi) ** -0.5 * g ** -1.5 * np.exp(-1 / (2 * g)), 0, np.inf)[0]
    return top / (1 + t**2 / v) ** (-(v + 1) / 2)

t = np.array([0.0, 1.0, 2.0, 3.0, 5.0])
whole, inside = ke._bf(t, 27, [(-np.inf, np.inf)]), ke._bf(t, 27, [(-0.5, 0.5)])
outside = ke._bf(t, 27, [(-np.inf, -0.5), (0.5, np.inf)])
mass = stats.cauchy.cdf(0.5, scale=ke.RSCALE) - stats.cauchy.cdf(-0.5, scale=ke.RSCALE)
print("\\nt statistic, 27 participants:        ", t)
print("whole line, this module:             ", whole.round(4))
print("whole line, JZS integral:            ", np.array([jzs(x, 27) for x in t]).round(4))
print("inside and outside 0.5, recombined:  ", (mass * inside + (1 - mass) * outside).round(4))
print("beyond 0.5 only (the paper's test):  ", outside.round(4))
''', 'sanity')
md('''
The faster preprocessing and decoding used here give the values of MNE and scikit-learn, which the paper used, and the
Bayes factor routine gives the standard result when the prior is not truncated.
''')
code('''
print("Channel SD over all epochs, uV: median over subjects of the median channel",
      round(checks["channel SD median uV"].median(), 1), "; largest channel per subject from",
      round(checks["channel SD max uV"].min(), 1), "to", round(checks["channel SD max uV"].max(), 1))
print("Subjects with a channel above 100 uV:", checks.index[checks["channel SD max uV"] > 100].tolist())
people = pd.read_csv(io.BytesIO(ke.get(files["participants.tsv"]["urls"][0])), sep="\\t").set_index("participant_id")
for name, group in (("all 30 rows", people), ("without sub-22", people.drop("sub-22")), ("the 27 analysed here", people.loc[subjects])):
    print(f"{name}: age {group.age.mean():.1f} (SD {group.age.std():.1f}), {group.gender.value_counts().to_dict()}")
print("Paper, 29 participants: age 28.3 (SD 7.8), 23 female and 1 nonbinary")
''', 'sanity')
md('''
Some recordings have a very noisy channel. The paper describes no artifact or channel rejection and its code has
none, so none is applied. The ages without sub-22 (28.2) fit the paper's 28.3. The paper's 23 women fit all
30 rows; without sub-22 there are 22.

## Problems found in the dataset

Each cell loads only what it needs.
''')
code('''
f = files[ke.bdf_name("sub-12")]
head = ke.bdf_header(f["urls"][0])
held = (int(f["size"]) - head["bytes"]) / (head["ns"] * head["samples"] * 3) * head["seconds"]
ev = ke.load_events(files, "sub-12")
lost = ev.onset + 0.8 > held
print(f"sub-12: header declares {head['records'] * head['seconds']:.0f} s, the file holds {held:.1f} s")
print(f"events: {len(ev)}, last at {ev.onset.max():.1f} s; {lost.sum()} have no complete epoch in the file, in sequences",
      sorted(ev.sequencenumber[lost].unique().tolist()))
whole = [s for s in subjects if checks.loc[s, "seconds declared"] == checks.loc[s, "seconds held"]]
print("Recordings whose size matches their header:", len(whole), "of", len(subjects))
''', 'finding-sub12-truncated')
code('''
kinds = pd.Series([n.split("_")[-1] if n.startswith("sub-") else n for n in files]).value_counts()
print(kinds.to_string())
print("Files with 'beh', 'online' or 'exp' in their name:", [n for n in files if any(w in n.lower() for w in ("beh", "online", "exp"))])
''', 'finding-behavior-missing')
code('''
people = pd.read_csv(io.BytesIO(ke.get(files["participants.tsv"]["urls"][0])), sep="\\t")
listed = people.participant_id.tolist()
print("participants.tsv:", len(listed), "rows")
print("no recording:", [s for s in listed if ke.bdf_name(s) not in files])
print("recording without events:", [s for s in listed if ke.bdf_name(s) in files and ke.events_name(s) not in files])
print("recording and events:", len(ke.usable_subjects(files)), "(paper: 29 participants analysed)")
''', 'finding-participants-missing')
code('''
_, status, head = ke.load_bdf(files, "sub-22")
at, value = ke.trigger_onsets(status)
print("sub-22, recorded", head["start"], "; triggers by code:", {int(v): int((value == v).sum()) for v in np.unique(value)})
print("A stimulus-onset trigger has one code (40708) whatever the stimulus, so the stimuli cannot be read from the recording.")
for name in ("README.txt", "CHANGES", "participants.json"):
    print(name, "mentions sub-22 or an exclusion:", any(w in ke.get(files[name]["urls"][0]).decode("utf-8").lower() for w in ("22", "exclu", "technical")))
del status
''', 'finding-sub22-no-events')
code('''
sidecar = ke.requests.get(files["task-detection_events.json"]["urls"][0]).json()
print("time_stimon:", sidecar["time_stimon"]["Description"])
offset = pd.DataFrame({s: (ev.onset - ev.time_stimon).agg(["min", "max"]) for s, ev in
                       ((s, ke.load_events(files, s)) for s in ke.usable_subjects(files))}).T
print("onset minus time_stimon, s, first 5 subjects:")
print(offset.head().round(2).to_string())
print(f"over subjects: {offset['min'].min():.1f} to {offset['max'].max():.1f} s; largest change within a subject {(offset['max'] - offset['min']).max():.3f} s")
''', 'finding-stimulus-clock')
code('''
sidecar = ke.requests.get(files["task-detection_events.json"]["urls"][0]).json()
people = ke.requests.get(files["participants.json"]["urls"][0]).json()
columns = pd.read_csv(io.BytesIO(ke.get(files[ke.events_name("sub-01")]["urls"][0])), sep="\\t").columns
print("events columns with no description:", [c for c in columns if c not in sidecar])
print("described but not in the events:", [c for c in sidecar if c not in columns])
print("participants columns with no description:", [c for c in pd.read_csv(io.BytesIO(ke.get(files["participants.tsv"]["urls"][0])), sep="\\t").columns if c not in people])
print("stimpath:", sidecar["stimpath"], "e.g.", ke.load_events(files, "sub-01").stimpath[0])
print("channel labels:", ke.bdf_header(files[ke.bdf_name("sub-01")]["urls"][0])["labels"][:4], "...; channels.tsv or electrodes.tsv files:",
      sum(n.endswith(("channels.tsv", "electrodes.tsv")) for n in files))
print("sub-26 also has:", ke.bdf_header(files[ke.bdf_name("sub-26")]["urls"][0])["labels"][64:-1])
''', 'finding-undocumented-columns')
code('''
print(ke.get(files["README.txt"]["urls"][0]).decode("utf-8")[190:470])
print("task-detection_eeg.json:", ke.requests.get(files["task-detection_eeg.json"]["urls"][0]).json()["Instructions"])
print("events columns:", list(pd.read_csv(io.BytesIO(ke.get(files[ke.events_name("sub-01")]["urls"][0])), sep="\\t").columns))
''', 'finding-task-description')
md('''
The paper says participants counted the targets and typed the number after each sequence; the README and the EEG
sidecar say they pressed a button at every target. The events hold no responses of either kind. The targets
are not analysed, so nothing below depends on this.

## Decoding results used by the claims

Smoothed accuracies (S), participant by time. The main set is all 27 participants with leave-one-sequence-out folds.
''')
code('''
acc = {k: ke.smooth(v) for k, v in raw_acc.items()}
keep = np.array(subjects) != "sub-12"
LEVEL = {"aligned": 0.5, "partial": 0.5, "category": 0.5, "object": 1 / 30}
SIDES = ("aligned", "misaligned")

def table(label, trials, folds="sequences"):
    """Runs above chance in the main set and in the variants."""
    chance = LEVEL[label]
    sets = {"main": acc[label, trials, folds], "without sub-12": acc[label, trials, folds][keep],
            "unsmoothed": raw_acc[label, trials, folds]}
    if (label, trials, "blocks") in acc and folds == "sequences":
        sets["12 folds (code)"] = acc[label, trials, "blocks"]
    return {name: ke.above_chance(a, chance, ms) for name, a in sets.items()}

def show(runs):
    for name, readings in runs.items():
        for reading, found in readings.items():
            print(f"  {name:16s} {reading:6s} onset {ke.onset(found):6.1f} ms; runs:",
                  ", ".join(f"{a:.0f}-{b:.0f}" for a, b, _ in found) or "none")

def style(ax, title, ylabel):
    ax.set_title(title, loc="left", fontsize=10)
    ax.set_ylabel(ylabel)
    ax.axvline(0, color="#bbbbbb", lw=0.8, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_xlim(-100, 800)

COLOR = {"aligned": "#257de0", "misaligned": "ORANGE"}
print("Participants:", len(subjects), "; without sub-12:", keep.sum())
''')
# fig3
md('''
## fig3-alignment-decodable

> Whether the inducers were aligned (an illusory shape) or misaligned could be decoded from the EEG, consistently from
> 150 ms after stimulus onset.

Expected onset 150 ms, tolerance 15 ms. All non-target trials, partial and full images together.
''')
code('''
a = acc["aligned", "all", "sequences"]
bf = ke.bf_chance(a, 0.5)
align_runs = table("aligned", "all")
show(align_runs)
print("\\nPartial images only (variant):")
show({"partial only": ke.above_chance(acc["aligned", "partial only", "sequences"], 0.5, ms)})
post = ms >= 0
print(f"\\nLargest accuracy {a.mean(0)[post].max():.4f} at {ms[post][a.mean(0)[post].argmax()]:.0f} ms; largest Bayes factor {bf[post].max():.1f} at {ms[post][bf[post].argmax()]:.0f} ms")
print("\\nOnset by Bayes factor threshold and minimum run (samples):")
print(pd.DataFrame({m: {f"BF > {c}": ke.onset(ke.runs(bf > c, ms, m)) for c in (1, 2, 3, 6, 10)} for m in (5, 9, 10, 15, 20)}).to_string())
loo = [ke.onset(ke.runs(ke.bf_chance(np.delete(a, i, 0), 0.5) > 2, ms)) for i in range(len(a))]
print("\\nOnset (T1) leaving out one participant at a time:", pd.Series(loo).round(1).value_counts().sort_index().to_dict())
w = (ms >= 150) & (ms <= 250)
each = a[:, w].mean(1)
print(f"Mean accuracy 150 to 250 ms per participant: {each.min():.4f} to {each.max():.4f}, mean {each.mean():.4f}, above 0.5 in {(each > 0.5).sum()} of {len(each)}")
print(pd.Series(each, subjects).round(4).to_dict())
''', 'claim:fig3-alignment-decodable')
code('''
fig, axes = plt.subplots(2, 1, figsize=(8, 5), sharex=True)
m, s = a.mean(0), ke.se(a)
axes[0].axhline(0.5, color="#888888", lw=0.8)
axes[0].fill_between(ms, m - s, m + s, color=COLOR["aligned"], alpha=0.2, lw=0)
axes[0].plot(ms, m, color=COLOR["aligned"], lw=2)
style(axes[0], "Aligned against misaligned inducers, mean and standard error, 27 participants", "Balanced accuracy")
axes[1].axhline(1, color="#888888", lw=0.8)
axes[1].plot(ms, bf, color=COLOR["aligned"], lw=2)
axes[1].set_yscale("log")
style(axes[1], "Bayes factor against chance (gray line at 1)", "Bayes factor")
axes[1].set_xlabel("Time from stimulus onset (ms)")
plt.tight_layout()
plt.show()
print(f"accuracy {m.min():.4f} to {m.max():.4f}; Bayes factor {bf.min():.2g} to {bf.max():.3g}")
''')
md('''
**Result: reproduced.** The first run above chance after 50 ms starts at 149 ms with a Bayes factor above 2 and at 150 ms above 6,
against the paper's 150 ms. Later runs reach 443 ms (T1), with gaps. Accuracy is low (at most 0.506), as is the evidence in single
samples (largest Bayes factor 86). Without sub-12 the onset is 147 ms (T1) or 150 ms (T2). Two variants differ. The unsmoothed
accuracies have no run of 9 samples, and partial images alone give a later onset, 177 ms.
''')
for lab,q,res in (('category','''> For partial images, category (biological or nonbiological) could be decoded above chance from about 100 ms after
> stimulus onset, with aligned and with misaligned inducers.''','''
**Result: partially reproduced.** Category is above chance in both conditions, but the onsets do not match 100 ± 10 ms under any
reading. With a Bayes factor above 2 the first runs start at 558 ms (aligned) and 190 ms (misaligned); above 6 there is a run only for
misaligned inducers (221 ms). The curve reading is close and just out of tolerance, 113 ms (aligned) and 115 ms (misaligned). With the
code's 12 folds the aligned onset (T1) is 151 ms, near the 149 ms that the paper's notebook prints, and the misaligned one 223 ms (219 there).
'''),('object','''> For partial images, object identity (one of 30) could be decoded above chance from about 100 ms after stimulus onset, with
> aligned and with misaligned inducers.''','''
**Result: partially reproduced.** Object identity is above chance in both conditions, with strong evidence, but earlier than the paper's
rounded 100 ms: 77 ms (aligned) and 86 ms (misaligned) with a Bayes factor above 2, 79 and 89 ms above 6, and 72 and 77 ms on the curve,
where the tolerance is 90 to 110 ms. A run at 49 to 59 ms (misaligned) is left out by the claims file's 50 ms limit; counting it would move
that onset further from 100 ms. With the code's 12 folds the onsets (T1) are 84 and 85 ms, and the paper's notebook prints 83 and 85 ms, so the
result agrees with the paper's own computation and differs from the approximate number in its text.
''')):
    md(f'## fig4a-{lab}-above-chance\n\n{q}\n\nExpected onsets 100 ms, tolerance 10 ms. Partial images only, each condition decoded on its own.')
    code(f'''
{lab}_runs = {{side: table("{lab}", side) for side in SIDES}}
for side in SIDES:
    a = acc["{lab}", side, "sequences"]
    bf = ke.bf_chance(a, LEVEL["{lab}"])
    print(f"\\n{lab}, {{side}}: largest accuracy {{a.mean(0)[post].max():.4f}} at {{ms[post][a.mean(0)[post].argmax()]:.0f}} ms (chance {{LEVEL['{lab}']:.4f}}); largest Bayes factor {{bf[post].max():.3g}} at {{ms[post][bf[post].argmax()]:.0f}} ms")
    show({lab}_runs[side])
    print("  onset by Bayes factor threshold (runs of 9):", {{c: ke.onset(ke.runs(bf > c, ms)) for c in (1, 2, 3, 6, 10)}})
    narrow = np.sqrt({{"aligned": 3, "misaligned": 4}}[side])  # the notebook's standard error, see (S)
    print("  curve onset with the notebook's narrower bands:", ke.onset(ke.runs(a.mean(0) - ke.se(a) / narrow > LEVEL["{lab}"], ms)))
    each = a[:, (ms >= 100) & (ms <= 350)].mean(1)
    print(f"  mean accuracy 100 to 350 ms per participant: {{each.min():.4f}} to {{each.max():.4f}}, mean {{each.mean():.4f}}, above chance in {{(each > LEVEL['{lab}']).sum()}} of {{len(each)}}")
''',f'claim:fig4a-{lab}-above-chance')
    if lab=='object': 
        FIG=len(C)
    md(res)
md('''
## Figure 4, as computed here
''')
code('''
fig, axes = plt.subplots(3, 2, figsize=(11, 8), sharex=True)
for col, label in enumerate(("category", "object")):
    pair = [acc[label, side, "sequences"] for side in SIDES]
    axes[0, col].axhline(LEVEL[label], color="#888888", lw=0.8)
    for side, a in zip(SIDES, pair):
        m, s = a.mean(0), ke.se(a)
        axes[0, col].fill_between(ms, m - s, m + s, color=COLOR[side], alpha=0.2, lw=0)
        axes[0, col].plot(ms, m, color=COLOR[side], lw=2, label=side)
        axes[1, col].plot(ms, ke.bf_chance(a, LEVEL[label]), color=COLOR[side], lw=2, label=side)
        print(f"{label}, {side}: accuracy {m.min():.4f} to {m.max():.4f}; Bayes factor against chance {ke.bf_chance(a, LEVEL[label]).min():.2g} to {ke.bf_chance(a, LEVEL[label]).max():.3g}")
    diff = ke.bf_difference(*pair)
    print(f"{label}: Bayes factor of the difference {diff.min():.2g} to {diff.max():.3g}")
    axes[2, col].plot(ms, diff, color="#444444", lw=1.5)
    style(axes[0, col], f"{label.capitalize()} decoding, partial images, mean and standard error", "Balanced accuracy")
    style(axes[1, col], "Bayes factor against chance", "Bayes factor")
    style(axes[2, col], "Bayes factor, aligned against misaligned", "Bayes factor")
    for ax in axes[1:, col]:
        ax.set_yscale("log")
        ax.axhline(1, color="#888888", lw=0.8)
    axes[0, col].legend(frameon=False, fontsize=8)
    axes[2, col].set_xlabel("Time from stimulus onset (ms)")
plt.tight_layout()
plt.show()
''')
md('''
## fig4a-category-time-course

> Category decoding stayed above chance and roughly constant with aligned inducers, but dropped around 350 ms with
> misaligned inducers.

The measure is the claims file's: the share of samples above chance from 100 to 350 ms and from 350 to 800 ms.
''')
code('''
def shares(label, windows, folds="sequences", who=slice(None)):
    rows = {}
    for side in SIDES:
        a, c = acc[label, side, folds][who], LEVEL[label]
        flags = {"(a) mean": a.mean(0) > c, "(b) mean - SE": a.mean(0) - ke.se(a) > c, "(c) BF > 1": ke.bf_chance(a, c) > 1}
        for name, flag in flags.items():
            rows[side, name] = {f"{lo}-{hi} ms": flag[(ms >= lo) & (ms <= hi)].mean() for lo, hi in windows}
    return pd.DataFrame(rows).T.round(2)

W = [(100, 350), (350, 800)]
print("Share of samples above chance, main:\\n", shares("category", W).to_string())
print("\\nWithout sub-12:\\n", shares("category", W, who=keep).to_string())
print("\\n12 folds (code):\\n", shares("category", W, "blocks").to_string())
for side in SIDES:
    a = acc["category", side, "sequences"]
    v = [a[:, (ms >= lo) & (ms <= hi)].mean(1) for lo, hi in W]
    print(f"\\n{side}: mean accuracy {v[0].mean():.4f} from 100 to 350 ms and {v[1].mean():.4f} from 350 to 800 ms; participants above 0.5: {(v[0] > 0.5).sum()} and {(v[1] > 0.5).sum()} of {len(a)}")
''','claim:fig4a-category-time-course')
md('''
**Result: reproduced.** Under readings (a) and (b) the aligned condition is above chance at over half the samples in both windows (0.97 and
0.98 by the mean, 0.60 and 0.71 by the mean minus its standard error), and the misaligned one in the first only (0.91 then 0.29, and 0.66 then
0.06). It does not hold under (c), as Bayes factors above 1 are rare in both conditions. The outcome rests on the claims
file's measure, since the paper describes the curves without one. Removing sub-12 or using 12 folds gives the same.

## fig4a-object-time-course

> Object decoding followed a similar course with aligned and misaligned inducers, above chance and then dropping before 400 ms.
''')
code('''
for side in SIDES:
    for name in object_runs[side]:
        last = {r: (object_runs[side][name][r] or [(np.nan,) * 3])[-1][1] for r in ("T1", "T2")}
        print(f"(a) {side:10s} {name:16s} last run above chance ends at {last['T1']:.0f} ms (T1), {last['T2']:.0f} ms (T2); limit 440 ms")
W = [(100, 400), (400, 800)]
print("\\n(b) Share of samples above chance, main (the criterion uses mean - SE):\\n", shares("object", W).to_string())
print("\\nWithout sub-12:\\n", shares("object", W, who=keep).to_string())
print("\\n12 folds (code):\\n", shares("object", W, "blocks").to_string())
''','claim:fig4a-object-time-course')
md('''
**Result: reproduced.** Both conditions meet reading (a) with a Bayes factor above 6 (last runs end at 360 and 274 ms) and reading (b) (0.86 then
0.21 of samples for aligned, 0.99 then 0.42 for misaligned). With a Bayes factor above 2 only the aligned condition meets (a), because
misaligned has a short last run at 458 to 468 ms. The outcome rests on the claims file's measure of the drop. Without sub-12
the misaligned run near 460 ms also passes 6, so there reading (b) alone carries it.

## fig4c-category-no-alignment-effect

> Category decoding of partial images did not differ between aligned and misaligned inducers; the Bayes factors favored the null, with
> only very small and unsustained effects around 200 and 500 to 600 ms.

A claim of absence: reproduced when no run of at least 9 samples has a Bayes factor of at least 3.
''')
code('''
def difference(label):
    sets = {"main": [acc[label, s, "sequences"] for s in SIDES], "without sub-12": [acc[label, s, "sequences"][keep] for s in SIDES],
            "unsmoothed": [raw_acc[label, s, "sequences"] for s in SIDES], "12 folds (code)": [acc[label, s, "blocks"] for s in SIDES],
            "12 folds, unsmoothed": [raw_acc[label, s, "blocks"] for s in SIDES]}
    for name, (al, mis) in sets.items():
        d = ke.bf_difference(al, mis)
        i = np.flatnonzero(post)[d[post].argmax()]
        print(f"{name}: runs with BF >= 3 for 9 samples: {ke.runs(d >= 3, ms) or 'none'}")
        print(f"   largest BF {d[i]:.2f} at {ms[i]:.0f} ms, aligned minus misaligned {(al - mis).mean(0)[i]:+.4f}; share of samples below 1: {(d[post] < 1).mean():.2f}, below 1/3: {(d[post] < 1 / 3).mean():.2f}")
        above = ke.runs(d > 1, ms, 1)
        print("   above 1 at:", ", ".join(f"{a:.0f}-{b:.0f}" if b > a else f"{a:.0f}" for a, b, _ in above))
    al, mis = sets["main"]
    d = ke.bf_difference(al, mis)
    print("longest run (samples) by threshold, main:", {c: max([r[2] for r in ke.runs(d >= c, ms, 1)] or [0]) for c in (1, 3, 6, 10)})
    return d, al, mis

d, al, mis = difference("category")
near = (ms >= 180) & (ms <= 220)
print(f"largest BF from 180 to 220 ms: {d[near].max():.3f}")
''','claim:fig4c-category-no-alignment-effect')
md('''
**Result: reproduced.** No run reaches a Bayes factor of 3 for 9 samples. The Bayes factor is below 1 at 96% of samples and below 1/3 at 89%;
its largest value is 3.43, at 516 ms, with aligned higher by 0.0095. The samples above 1 lie at 349 to 353 and 480 to 564 ms, which fits the
paper's 500 to 600 ms, while nothing stands out near 200 ms. The code's 12 folds would change the outcome: they give two runs of 10 samples, at 527 to
536 and 556 to 565 ms, with aligned higher (largest Bayes factor 19). Those runs vanish without smoothing.

## fig4c-object-no-sustained-effect

> The effect of inducer alignment on object decoding of partial images was not sustained enough to count as a difference.

A claim of absence, judged by the same rule.
''')
code('''
d, al, mis = difference("object")
early = (ms >= 98.5) & (ms <= 111.5)
each = (mis - al)[:, early].mean(1)
print(f"\\n99 to 111 ms, misaligned minus aligned per participant: mean {each.mean():+.4f}, positive in {(each > 0).sum()} of {len(each)}")
print(pd.Series(each, subjects).round(4).to_dict())
loo = [max([r[2] for r in ke.runs(ke.bf_difference(np.delete(al, i, 0), np.delete(mis, i, 0)) >= 3, ms, 1)] or [0]) for i in range(len(al))]
print("Longest run with BF >= 3 leaving out one participant at a time:", min(loo), "to", max(loo), "samples")
''','claim:fig4c-object-no-sustained-effect')
md('''
**Result: not reproduced.** One run passes the claims file's rule: 99 to 111 ms, 13 samples with a Bayes factor of at least 3 (largest 902 at 105 ms), with
misaligned higher by 0.0050. This is the brief effect the paper itself reports "around 100 to 110 ms" and calls "not sustained enough", so
the data agree with the paper's description, and the disagreement is over what counts as sustained. The paper gives no duration. The
rule of 9 samples comes from its notebook, whose own search printed no such run. The effect is short: the Bayes factor is below 1 at 94% of samples,
and no run of 9 is left without smoothing. The outcome rests on that rule, and a reader is asked about it.

## fig4c-object-brief-misaligned-advantage

> There was brief evidence of a difference in object decoding around 100 to 110 ms and after 200 ms, with higher accuracy for misaligned than
> for aligned inducers.
''')
code('''
for name, folds, who in (("main", "sequences", slice(None)), ("without sub-12", "sequences", keep), ("12 folds (code)", "blocks", slice(None))):
    al, mis = (acc["object", s, folds][who] for s in SIDES)
    d = ke.bf_difference(al, mis)
    for window, (lo, hi) in {"early, 90-121 ms": (90, 121), "(a) 200-300 ms": (200, 300), "(b) 200-800 ms": (200, 800)}.items():
        idx = np.flatnonzero((ms >= lo) & (ms <= hi))
        i = idx[d[idx].argmax()]
        gap = (mis - al).mean(0)[i]
        print(f"{name:16s} {window:17s} largest BF {d[i]:7.1f} at {ms[i]:.0f} ms, misaligned minus aligned {gap:+.4f}; holds with (c) BF > 1: {d[i] > 1 and gap > 0}, (d) BF >= 3: {d[i] >= 3 and gap > 0}; samples with BF >= 3: {(d[idx] >= 3).sum()}")
''','claim:fig4c-object-brief-misaligned-advantage')
md('''
**Result: reproduced.** Both windows hold under every reading. The largest Bayes factor is 902 at 105 ms and 491 at 222 ms, with misaligned higher by 0.0050
and 0.0036. The same holds without sub-12 and with the code's 12 folds.

## objects-decoded-before-illusion

> Information about the partial object arose earlier in the EEG signal than information about the illusory shape, by about 50 ms.

Expected difference 50 ms, tolerance 25 ms, for both inducer conditions under one reading.
''')
code('''
rows = []
for name in ("main", "without sub-12", "unsmoothed"):
    for reading in ("T1", "T2", "curve"):
        illusion = ke.onset(align_runs[name][reading])
        row = {"set": name, "reading": reading, "illusion": illusion}
        for side in SIDES:
            o = ke.onset(object_runs[side][name][reading])
            row[f"object, {side}"], row[f"difference, {side}"] = o, illusion - o
        for side in SIDES:
            row[f"category, {side}"] = ke.onset(category_runs[side][name][reading])
        row["within 25-75 ms"] = all(25 <= row[f"difference, {s}"] <= 75 for s in SIDES)
        rows.append(row)
print(pd.DataFrame(rows).round(1).to_string(index=False))
a = acc["aligned", "all", "sequences"]
sample = ke.onset(ke.runs(a.mean(0) - a.std(0, ddof=1) / np.sqrt(len(a)) > 0.5, ms))
print(f"\\nCurve onset of the illusion with the sample standard deviation (n - 1): {sample:.1f} ms")
''','claim:objects-decoded-before-illusion')
md('''
**Result: reproduced.** With a Bayes factor above 2 the object onsets come 72 ms (aligned) and 63 ms (misaligned) before the illusion's, and above 6, 71 and 61
ms, all within 25 to 75 ms. The curve reading does not give this: the alignment curve has a run of 12 samples starting at 64 ms, before the object
curves. That run depends on the standard deviation used; with n - 1 the alignment curve starts at 139 ms. The outcome therefore rests on taking the onsets from the
Bayes factors. The category onsets do not come first (T1 558 and 190 ms), so the Discussion's remark that category also arose earlier than the
illusion does not hold on the Bayes factors, though it does on the curves without sub-12 (115 ms in both conditions against 139 ms).

## object-category-peak-after-illusion

> Object and category decoding of partial images both peaked later than the recognition of the illusory shape.
''')
code('''
def peak(curve):
    return ms[post][curve[post].argmax()]

for name, folds, who in (("main", "sequences", slice(None)), ("without sub-12", "sequences", keep), ("12 folds (code)", "blocks", slice(None))):
    illusion = acc["aligned", "all", "sequences"][who]
    start, top = ke.onset(ke.above_chance(illusion, 0.5, ms)["T1"]), peak(illusion.mean(0))
    print(f"{name}: illusion (a) onset {start:.0f} ms, (b) peak {top:.0f} ms")
    for label in ("object", "category"):
        al, mis = (acc[label, s, folds][who] for s in SIDES)
        each, both = [peak(al.mean(0)), peak(mis.mean(0))], peak((al + mis).mean(0) / 2)
        print(f"   {label:8s} (c) peaks {each[0]:.0f} (aligned) and {each[1]:.0f} ms (misaligned), (d) of the mean {both:.0f} ms; later than:",
              {f"{x}{y}": bool(np.min(v) > ref) for x, ref in (("a", start), ("b", top)) for y, v in (("c", each), ("d", both))})
''','claim:object-category-peak-after-illusion')
md('''
**Result: partially reproduced.** Taking the illusion's recognition as its onset (149 ms), category peaks later in both conditions (562 and 234 ms) and in their
mean (234 ms). Object decoding does not: it peaks at 299 ms with aligned inducers but at 107 ms with misaligned ones, and the mean of the two at 94
ms. Against the peak of alignment decoding (437 ms) neither is later. The curves are flat, so their peak times are not well determined; without sub-12 the alignment
peak moves to 206 ms.

## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

| Claim | Outcome |
|---|---|
| fig2a-exp1-accuracy, fig2a-exp1-rt, fig2b-exp2-accuracy, fig2b-exp2-rt | blocked: data missing |
| fig3-alignment-decodable | reproduced |
| fig4a-category-above-chance | partially reproduced |
| fig4a-object-above-chance | partially reproduced |
| fig4a-category-time-course | reproduced (rests on an assumption) |
| fig4a-object-time-course | reproduced (rests on an assumption) |
| fig4c-category-no-alignment-effect | reproduced (rests on an assumption) |
| fig4c-object-no-sustained-effect | not reproduced (rests on an assumption) |
| fig4c-object-brief-misaligned-advantage | reproduced |
| objects-decoded-before-illusion | reproduced (rests on an assumption) |
| object-category-peak-after-illusion | partially reproduced |

**How the analysis differs from the paper's.** It has 27 participants, not 29, and 19 of 24 sequences for sub-12. Folds are the 24 sequences, as the
Methods say; the code uses 12 folds for category and object, shown as a variant. The paper states no Bayes factor threshold, no minimum duration and
no measure for the time courses, so those are the claims file's readings. The Bayes factors are computed in Python, not with the R package.

**What was found about the dataset.**

- The two online behavioral experiments are not in it.
- sub-12's recording is cut short: 1987.3 s of the 2508 s its header declares, with 926 of 4458 events after the end.
- sub-06 and sub-23 are listed as participants but have no files, and sub-22 has a recording but no events and no note why.
- `time_stimon` and `time_stimoff` are on the stimulus computer's clock, not relative to the start of the recording as described.
- Several columns, the stimulus file names and the channel labels are not described, or are described under other names.
- The README and EEG sidecar describe a button press at each target; the paper describes counting. No responses are deposited.
''')
nb=nbf.v4.new_notebook(cells=C);nb.metadata['kernelspec']={'display_name':'Python 3','language':'python','name':'python3'}
import sys
for i,c in enumerate(nb.cells): c['id']=f'cell-{i:02d}'; c.source=c.source.replace('"ORANGE"','"%s"'%sys.argv[1])
nbf.write(nb,'reproduce_ramirez_haro_2026.ipynb')
E
date -u
```

```
dark surface, not a separate palette:

| Slot | Hue | Light | Dark |
|------|-----|-------|------|
| 1 | blue | `#257de0` | `#338ced` |
| 2 | orange | `#f47230` | `#e76624` |
| 3 | aqua | `#00b894` | `#00a888` |
| 4 | yellow | `#f2a600` | `#d28e05` |
| 5 | magenta | `#ee7fac` | `#e24d8b` |
| 6 | green | `#008a17` | `#0aac23` |
| 7 | violet | `#6a4ce2` | `#9887ef` |
| 8 | red | `#ec4647` | `#eb6263` |

This order passes every hard gate in both modes on the default *adjacent*
pairlist (stacks, bars, lines): worst adjacent CVD Delta E 11.8 light / 10.1 dark
(OKLab ×100, >=8 target), worst adjacent normal-vision Delta E 20.5 light / 21.1
dark (>=15 floor). Under `--pairs all` (scatter, bubble, choropleth, small
multiples) the full eight cannot clear the floors - with all 28 pairs in
play no ordering can (the pairlist no longer depends on order), and
## Chart chrome & ink
[... 15 more lines not kept]
```

**Agent**

Before the full run, I'm dry-running every notebook cell on the interim accuracies and locking the environment alongside it.

**Agent calls Bash**

```bash
cd entries/ramirez-haro-2026
cat > entry.yaml <<'E'
schema_version: 1
name: ramirez-haro-2026
type: reproduction
title: EEG decoding of partly hidden objects behind illusory shapes (Ramírez-Haro et al. 2026)
description: Tests the EEG findings of Ramírez-Haro, Moerel, Quek, Varlet and Grootswagers (2026) on
  OpenNeuro ds009134, which holds the raw EEG of 27 participants with events. It decodes the alignment
  of Kanizsa inducers, and the category and identity of partial object images, at each millisecond, and
  tests with Bayes factors when each can be decoded and whether alignment matters. The two online
  behavioral experiments are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_ramirez_haro_2026.ipynb
  title: Reproducing Ramírez-Haro et al. (2026) from OpenNeuro ds009134
  runtime_minutes: 25
helpers:
- kanizsa_eeg.py
related:
- id: openneuro:ds009134/1.0.0
  relation: uses_data
- id: doi:10.1167/jov.26.8.4
  relation: reproduces
E
printf 'matplotlib\nmne\nnumpy\npandas\nrequests\nscikit-learn\nscipy\nthreadpoolctl\n' > requirements.in
cat > $TMPDIR/dry.py <<'E'
import sys,os,pickle;sys.path.insert(0,'.')
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt,nbformat,pandas as pd,numpy as np,kanizsa_eeg as ke
T=os.environ['TMPDIR'];S,A,ms=pickle.load(open(T+'/all.pkl','rb'))
I=pd.concat([pickle.load(open(f'{T}/acc{i}.pkl','rb'))[2] for i in(1,2,3)]).sort_index()
I['events used']=I['events used'].fillna(I['events']);I['used events on a trigger']=I['used events on a trigger'].fillna(I['events on a trigger'])
for c in('seconds declared','seconds held'):I[c]=I[c].fillna(I['seconds'])
ke.decode_all=lambda *a,**k:(A,I,ms,pickle.load(open(T+'/acc2.pkl','rb'))[4])
n=[0]
def sh(): n[0]+=1;plt.savefig(f'{T}/fig{n[0]}.png',dpi=70);plt.close()
plt.show=sh
g={}
for c in nbformat.read('reproduce_ramirez_haro_2026.ipynb',4).cells:
    if c.cell_type=='code': print('\n#####',c.metadata.get('tags'));exec(c.source,g)
E
(cd ../..; python tools/entry.py lock entries/ramirez-haro-2026 > $TMPDIR/lock 2>&1) &
uv run --no-project --with nbformat python $TMPDIR/build.py '#f47230' && uv run --no-project --with mne,scikit-learn,pandas,requests,threadpoolctl,nbformat python -W ignore $TMPDIR/dry.py > $TMPDIR/dry.out 2>&1; wait; tail -5 $TMPDIR/lock; grep -v "SHA256E" $TMPDIR/dry.out | cut -c1-420; date -u
```

```
<persisted-output>
Output too large (39KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/809bc2f2-a61d-410e-94f8-93ecf2278345/tool-results/b9xe1qtjv.txt

Preview (first 2KB):
wrote ramirez-haro-2026/requirements.lock.txt (Python 3.13, with hashes)
Installed 40 packages in 90ms

##### None
OpenNeuro ds009134 snapshot 1.0.0: 64 files; 27 subjects with EEG and events

loaded, preprocessed and decoded in 0.0 min

##### ['sanity']
                    start  seconds  extra channels  onset triggers  events  events on a trigger  channel SD median uV  channel SD max uV  seconds declared  seconds held  events used  sequences used  used events on a trigger
subject                                                                                                                                                                                                                        
sub-01   19.12.2310.53.05      NaN               0            4459    4459                  NaN             12.143919         109.080200            2181.0        2181.0       4459.0            24.0                    4459.0
sub-02   19.12.2317.18.58   2234.0               0            4465    4465               4465.0              9.602151          31.827318            2234.0        2234.0       4465.0             NaN                    4465.0
sub-03   18.01.2414.42.03      NaN               0            4457    4457                  NaN              8.803190          23.682306            2294.0        2294.0       4457.0            24.0                    4457.0
sub-04   24.01.2415.30.08   2265.0               0            4460    4460               4460.0              6.346710          22.362616            2265.0        2265.0       4460.0             NaN                    4460.0
sub-05   25.01.2418.47.05      NaN               0            4475    4475                  NaN              8.605135          18.389851            2149.0        2149.0 
[... 2 more lines not kept]
```

**Agent**

The dry run worked, so I'm starting the real clean-environment run (about 20 min). While it runs, I'll print the dry-run output so I can check my written conclusions against it.

**Agent calls Bash**

```bash
cd  (python tools/entry.py run entries/ramirez-haro-2026 > $TMPDIR/run.log 2>&1); tail -15 $TMPDIR/run.log; date -u
```

**Agent calls Bash**

```bash
grep -v "SHA256E" $TMPDIR/dry.out | cut -c1-330 | sed -n '/Partial against full/,/finding-stimulus/p' | head -120
```

**Agent calls Bash**

```bash
grep -v "SHA256E" $TMPDIR/dry.out | cut -c1-600 | sed -n '/finding-stimulus/,/fig4c-category/p'
```

**Agent calls Bash**

```bash
grep -v "SHA256E" $TMPDIR/dry.out | cut -c1-560 | sed -n '/fig4c-category/,$p'
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.png"
}
```

```
Installed kernelspec registry-ramirez-haro-2026 in executed/ramirez-haro-2026/.venv/share/jupyter/kernels/registry-ramirez-haro-2026
pass  reproduce_ramirez_haro_2026.ipynb  (1547 s)
Tue Dec 29 21:49:39 UTC 2026
```

```
Partial against full image, balanced accuracy (chance 0.5):
        mean, -100 to 0 ms  largest, -100 to 0 ms  mean, 100 to 400 ms  largest, 100 to 400 ms
sub-01               0.502                  0.521                0.530                   0.560
sub-02               0.497                  0.509                0.540                   0.575
sub-03               0.500                  0.511                0.535                   0.560
sub-04               0.500                  0.511                0.528                   0.550
sub-05               0.500                  0.511                0.580                   0.627
sub-07               0.494                  0.509                0.553                   0.583
sub-08               0.496                  0.510                0.541                   0.561
sub-09               0.500                  0.508                0.550                   0.573
sub-10               0.497                  0.508                0.545                   0.569
sub-11               0.497                  0.507                0.528                   0.566
sub-12               0.498                  0.514                0.530                   0.553
sub-13               0.498                  0.506                0.525                   0.547
sub-14               0.498                  0.509                0.552                   0.591
sub-15               0.500                  0.512                0.515                   0.537
sub-16               0.494                  0.506                0.531                   0.580
sub-17               0.503                  0.513                0.530                   0.554
sub-18               0.495                  0.504                0.555                   0.592
sub-19               0.500                  0.509                0.565                   0.597
[... 68 more lines not kept]
```

```
##### ['finding-stimulus-clock']
time_stimon: Time in seconds when the stimulus turned on, relative to the start of the EEG recording.
onset minus time_stimon, s, first 5 subjects:
          min    max
sub-01  21.87  21.90
sub-02   8.15   8.19
sub-03 -36.77 -36.76
sub-04 -11.88 -11.84
sub-05 -11.25 -11.21
over subjects: -98.1 to 235.5 s; largest change within a subject 0.046 s

##### ['finding-undocumented-columns']
events columns with no description: ['onset', 'duration', 'presentation_number', 'stimduration']
described but not in the events: ['presentationnumber', 'stimdur']
participants columns with no description: ['gender']
stimpath: {'Description': 'Relative file path to the stimulus presented.'} e.g. stim\0131010_artif_socks1_behind_invalid_triangle.png
channel labels: ['A1', 'A2', 'A3', 'A4'] ...; channels.tsv or electrodes.tsv files: 0
sub-26 also has: ['EXG1', 'EXG2', 'EXG3', 'EXG4', 'EXG5', 'EXG6', 'EXG7', 'EXG8']

##### ['finding-task-description']
[... 193 more lines not kept]
```

```
##### ['claim:fig4c-category-no-alignment-effect']
main: runs with BF >= 3 for 9 samples: none
   largest BF 3.43 at 516 ms, aligned minus misaligned +0.0095; share of samples below 1: 0.96, below 1/3: 0.89
   above 1 at: 349-353, 480-483, 511-520, 527-535, 556-558, 561-564
without sub-12: runs with BF >= 3 for 9 samples: none
   largest BF 1.78 at 530 ms, aligned minus misaligned +0.0099; share of samples below 1: 0.98, below 1/3: 0.92
   above 1 at: 481, 514-519, 527-534, 562-563
unsmoothed: runs with BF >= 3 for 9 samples: none
   largest BF 8.13 at 560 ms, aligned minus misaligned +0.0111; share of samples below 1: 0.96, below 1/3: 0.91
   above 1 at: 131, 351-353, 447, 477-478, 480, 485, 514-518, 526-528, 531, 545-547, 554, 558-560, 566, 571, 600, 645, 733-734, 771, 774, 796
12 folds (code): runs with BF >= 3 for 9 samples: [(526.9, 535.9, 10), (555.9, 564.9, 10)]
   largest BF 19.26 at 563 ms, aligned minus misaligned +0.0103; share of samples below 1: 0.92, below 1/3: 0.85
   above 1 at: 346-354, 480-483, 525-571
12 folds, unsmoothed: runs with BF >= 3 for 9 samples: none
   largest BF 30.35 at 560 ms, aligned minus misaligned +0.0146; share of samples below 1: 0.93, below 1/3: 0.88
   above 1 at: 193, 343-344, 346, 351-352, 450-452, 477-478, 480, 526-532, 535-537, 539, 544-552, 559-561, 565-566, 571-573, 593, 599, 601, 623-624, 644-645, 654, 673, 685-686, 734, 770-771
longest run (samples) by threshold, main: {1: 10, 3: 2, 6: 0, 10: 0}
largest BF from 180 to 220 ms: 0.110

##### ['claim:fig4c-object-no-sustained-effect']
[... 56 more lines not kept]
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd entries/ramirez-haro-2026; python3 - <<'E'
import os
s=open('kanizsa_eeg.py').read()
a=s.index("        # delta = tan(u) maps");b=s.index("        total += integrate.simpson")
s=s[:a]+'''        # Effect sizes beyond 15 have no likelihood here, so an infinite end is integrated to 15.
        # delta = tan(u) spreads the points over the interval.
        u = np.linspace(np.arctan(max(low, -15)), np.arctan(min(high, 15)), 1501)
        d = np.tan(u)
        weight = stats.cauchy.pdf(d, scale=RSCALE) * (1 + d ** 2)
        like = np.nan_to_num(stats.nct.pdf(t[:, None], n - 1, d[None] * np.sqrt(n)))
'''+s[b:]
open('kanizsa_eeg.py','w').write(s)
p=os.environ['TMPDIR']+'/build.py';t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
r('''print(ke.get(files["README.txt"]["urls"][0]).decode("utf-8")[190:470])''','''print(ke.get(files["README.txt"]["urls"][0]).decode("utf-8").splitlines()[2])''')
r("It does not hold under (c), as Bayes factors above 1 are rare in both conditions.","It does not hold under (c), as Bayes factors above 1 cover at most a third of the samples in any window.")
r('''    print("longest run (samples) by threshold, main:"''','''    pre = ms < 0
    print(f"before stimulus onset (-100 to 0 ms, no true difference), main: largest BF {d[pre].max():.2f}, longest run with BF >= 3: {max([r[2] for r in ke.runs(d >= 3, ms, 1, -100, 0)] or [0])} samples")
    print("longest run (samples) by threshold, main:"''')
r('''print("\\nPartial images only (variant):")''','''print(f"before stimulus onset, main: largest BF {bf[ms < 0].max():.2f}, runs above 2 of 9 samples: {ke.runs(bf > 2, ms, 9, -100, 0) or 'none'}")
print("\\nPartial images only (variant):")''')
r('''    show({lab}_runs[side])''','''    show({lab}_runs[side])
    print(f"  before stimulus onset, main: largest BF {{bf[ms < 0].max():.2f}}, runs above 2 of 9 samples: {{ke.runs(bf > 2, ms, 9, -100, 0) or 'none'}}")''')
r("ms (misaligned). With the\ncode's 12 folds","ms (misaligned). With the\ncode's 12 folds") if 0 else None
open(p,'w').write(t)
E
sed -i 's/runtime_minutes: 25/runtime_minutes: 26/' entry.yaml
uv run --no-project --with nbformat python $TMPDIR/build.py '#f47230' && uv run --no-project --with mne,scikit-learn,pandas,requests,threadpoolctl,nbformat python -W ignore $TMPDIR/dry.py > $TMPDIR/dry2.out 2>&1; diff $TMPDIR/dry.out $TMPDIR/dry2.out | cut -c1-300; tail -2 $TMPDIR/dry2.out | cut -c1-200
cd ../..; head -30 questions/hassall-2022.yaml questions/asari-2009.yaml; cat entries/fouke-2025/README.md | head -60
```

```
Traceback (most recent call last):
  File "<stdin>", line 21, in <module>
  File "<stdin>", line 15, in r
AssertionError: (0, 'print("\\nPartial images only (variant):")')
1d0
< Installed 40 packages in 90ms
140c139
< Runs with a Bayes factor above 6: [(67.9, 634.9, 568), (641.9, 653.9, 13), (667.9, 722.9, 56), (758.9, 768.9, 11)]
---
> Runs with a Bayes factor above 6: [(67.9, 634.9, 568), (641.9, 653.9, 13), (664.9, 722.9, 59), (758.9, 768.9, 11)]
152,153c151,152
< inside and outside 0.5, recombined:   [2.03700e-01 3.20300e-01 1.13610e+00 7.29880e+00 7.09986e+02]
< beyond 0.5 only (the paper's test):   [2.0000000e-03 2.0400000e-02 3.9990000e-01 6.6254000e+00 1.1173638e+03]
---
> inside and outside 0.5, recombined:   [2.037000e-01 3.205000e-01 1.137700e+00 7.311900e+00 7.102504e+02]
> beyond 0.5 only (the paper's test):   [2.1000000e-03 2.0600000e-02 4.0240000e-01 6.6470000e+00 1.1177985e+03]
241c240
< Largest accuracy 0.5058 at 437 ms; largest Bayes factor 86.3 at 159 ms
---
> Largest accuracy 0.5058 at 437 ms; largest Bayes factor 86.5 at 159 ms
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
import os
p=os.environ['TMPDIR']+'/build.py';t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
r('''print(ke.get(files["README.txt"]["urls"][0]).decode("utf-8")[190:470])''','''print(ke.get(files["README.txt"]["urls"][0]).decode("utf-8").splitlines()[2])''')
r("It does not hold under (c), as Bayes factors above 1 are rare in both conditions.","It does not hold under (c), as Bayes factors above 1 cover at most a third of the samples in any window.")
r('''    print("longest run (samples) by threshold, main:"''','''    pre = ms < 0
    print(f"before stimulus onset (-100 to 0 ms, no true difference), main: largest BF {d[pre].max():.2f}, longest run with BF >= 3: {max([r[2] for r in ke.runs(d >= 3, ms, 1, -100, 0)] or [0])} samples")
    print("longest run (samples) by threshold, main:"''')
r(r'''print("\\nPartial images only (variant):")''',r'''print(f"before stimulus onset, main: largest BF {bf[ms < 0].max():.2f}, runs above 2 of 9 samples: {ke.runs(bf > 2, ms, 9, -100, 0) or 'none'}")
print("\\nPartial images only (variant):")''')
r('''    show({lab}_runs[side])''','''    show({lab}_runs[side])
    print(f"  before stimulus onset, main: largest BF {{bf[ms < 0].max():.2f}}, runs above 2 of 9 samples: {{ke.runs(bf > 2, ms, 9, -100, 0) or 'none'}}")''')
r("79 and 89 ms above 6","78 and 89 ms above 6")
r("above 6, 71 and 61\nms","above 6, 72 and 61\nms")
r("below 1 at 96% of samples","below 1 at 95% of samples")
r("largest value is 3.43","largest value is 3.44")
r("The samples above 1 lie at 349 to 353 and 480 to 564 ms, which fits the","Apart from 349 to 353 and 774 ms, the samples above 1 lie between 480 and 564 ms, which fits the")
r("and 491 at 222 ms","and 492 at 222 ms")
r("(largest Bayes factor 86)","(largest Bayes factor 86.5)")
open(p,'w').write(t)
E
python3 $TMPDIR/ed.py && cd entries/ramirez-haro-2026 && uv run --no-project --with nbformat python $TMPDIR/build.py '#f47230' && uv run --no-project --with mne,scikit-learn,pandas,requests,threadpoolctl,nbformat python -W ignore $TMPDIR/dry.py > $TMPDIR/dry3.out 2>&1; grep -n "before stimulus\|Error\|instructed" $TMPDIR/dry3.out | cut -c1-260; tail -1 $TMPDIR/dry3.out|cut -c1-100
cd ../..; grep -n -A12 '"dataset\|required' schemas/record.schema.json | head -5; grep -rn "questions/" tools/entry.py | head -5; sed -n 1,12p questions/bakker-2025.yaml
```

```
214:We recorded EEG data from 30 participants while they looked at a fast-rate stream of the stimuli (Kanizsa shapes with partial images). They were instructed to press a button every time they saw the target (Kanizsa shapes without partial images). 
231:before stimulus onset, main: largest BF 0.13, runs above 2 of 9 samples: none
270:  before stimulus onset, main: largest BF 0.12, runs above 2 of 9 samples: none
288:  before stimulus onset, main: largest BF 0.68, runs above 2 of 9 samples: none
308:  before stimulus onset, main: largest BF 0.49, runs above 2 of 9 samples: none
326:  before stimulus onset, main: largest BF 11.58, runs above 2 of 9 samples: [(-35.1, -27.1, 9)]
424:before stimulus onset (-100 to 0 ms, no true difference), main: largest BF 2.32, longest run with BF >= 3: 0 samples
444:before stimulus onset (-100 to 0 ms, no true difference), main: largest BF 11.90, longest run with BF >= 3: 4 samples
   category (c) peaks 562 (aligned) and 228 ms (misaligned), (d) of the mean 237 ms; later than: {'a
7:  "required": ["schema", "run", "registration", "tool", "protocol", "registry", "model", "paper", "dataset", "code",
8-               "attempt", "outcomes", "claims", "findings", "files"],
9-  "properties": {
10-    "schema": {"const": "encore-record/1"},
11-    "run": {
# Questions from attempt bakker-2025-02 (author revision after verifier round 1, 2026-12-13) about
# the claims file claims/bakker-2025.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: dandi:001210
paper: doi:10.1117/1.nph.12.s1.s14606
questions:
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed2.py <<'E'
import os
p=os.environ['TMPDIR']+'/build.py';t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
r("that onset further from 100 ms. With","that onset further from 100 ms. Isolated short runs carry little weight: before the stimulus, where nothing can be decoded, the misaligned condition has a\nrun of 9 samples above 2, with a Bayes factor up to 11.6. With")
r("The same holds without sub-12 and with the code's 12 folds.\n","The largest value before stimulus onset, where there is no true difference, is 11.9. The same holds without sub-12 and with the code's 12 folds.\n")
open(p,'w').write(t)
E
python3 $TMPDIR/ed2.py; cd entries/ramirez-haro-2026 && uv run --no-project --with nbformat python $TMPDIR/build.py '#f47230'; rm -rf __pycache__
cat > README.md <<'E'
# Ramírez-Haro, Moerel, Quek, Varlet & Grootswagers (2026) from OpenNeuro ds009134

Tests the EEG findings of [Ramírez-Haro et al. (2026)](https://doi.org/10.1167/jov.26.8.4) on
[OpenNeuro ds009134](https://openneuro.org/datasets/ds009134/versions/1.0.0), snapshot 1.0.0, the raw EEG of
27 participants with events (the paper analyses 29). The two online behavioral experiments are not in it.

| Claim | Outcome |
|---|---|
| Accuracy and reaction times in the two behavioral experiments (four claims) | Blocked: data missing |
| Inducer alignment can be decoded from 150 ms | Reproduced (149 ms) |
| Category of partial images is above chance from about 100 ms | Partially reproduced: above chance, other onsets |
| Object identity of partial images is above chance from about 100 ms | Partially reproduced: above chance from 77 and 86 ms |
| Category decoding lasts with aligned inducers and drops with misaligned ones | Reproduced, on an assumed measure |
| Object decoding drops before 400 ms in both conditions | Reproduced, on an assumed measure |
| No effect of alignment on category decoding | Reproduced, on an assumed threshold |
| The effect of alignment on object decoding is not sustained | Not reproduced, on an assumed threshold |
| Brief advantage of misaligned inducers for objects near 105 ms and after 200 ms | Reproduced |
| Objects are decoded about 50 ms before the illusion | Reproduced, on an assumed onset rule |
| Object and category decoding peak after the illusion is recognized | Partially reproduced: category only |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The one claim not reproduced is a matter of definition. The effect found, from 99 to 111 ms, is the one the paper
reports around 100 to 110 ms. The paper calls it not sustained without saying how long an effect must last.

Checks made on the data: every event used falls on a stimulus-onset trigger in the recording; the design has the paper's
counts of stimuli, repeats, sequences and conditions; no recording or stimulus order occurs twice; partial against full
images can be decoded after onset, and not before, in every participant; the preprocessing and decoding give the
values of MNE and scikit-learn; and each recording's size was compared with its header, which showed that sub-12 is cut short.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/ramirez-haro-2026-01.yaml`](../../attempts/ramirez-haro-2026-01.yaml).

- `reproduce_ramirez_haro_2026.ipynb`: the analysis. It takes about 26 minutes, most of it streaming and decoding 24 GB of EEG.
- `kanizsa_eeg.py`: reads the recordings into memory, preprocesses and decodes them, and computes the truncated-prior Bayes
  factors. Other notebooks on this dataset can import it.
E
cd ../..
cat > questions/ramirez-haro-2026.yaml <<'E'
# Questions from attempt ramirez-haro-2026-01 (author, 2026-12-29) about the claims file
# claims/ramirez-haro-2026.yaml. The attempt applied the criterion as written.
dataset: openneuro:ds009134
paper: doi:10.1167/jov.26.8.4
questions:
- claim: fig4c-object-no-sustained-effect
  asked: 2026-12-29
  question: The claim is that the effect of alignment on object decoding was "not sustained enough". The
    criterion makes it not reproduced when any run of at least 9 samples (9 ms) has a Bayes factor of at
    least 3. The same paragraph of the paper reports evidence of a difference "around 100 to 110 ms", which is
    about 11 samples at 1000 Hz, and still calls it not sustained. Does a limit of 9 samples then count
    as sustained an effect as long as the one the paper describes as unsustained? Should the
    criterion ask for a run longer than the paper's own, or treat the claim as one about duration?
  passage: Results, EEG experiment, paragraph 2, "there was evidence of a difference in alignment of the inducers
    around 100 to 110 ms and after 200 ms ... However, this effect was also not sustained enough to make a
    confident case for a difference."
  why: The attempt finds one run, 99 to 111 ms (13 samples, misaligned higher), which matches the effect the paper
    reports, and no other run of 9 samples. As written the claim is not reproduced. With a limit
    longer than 13 samples it would be reproduced.
E
cat > attempts/ramirez-haro-2026-01.yaml <<'E'
schema_version: 3
id: ramirez-haro-2026-01
datasets:
- archive: openneuro
  id: ds009134
  version: 1.0.0
  doi: 10.18112/openneuro.ds009134.v1.0.0
  relation: primary
paper: doi:10.1167/jov.26.8.4
date: 2026-12-29
entry: ramirez-haro-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
    platform: GitHub Actions
    url: https://github.com/encorescience/encore-registry/actions/runs/52606865706
outcomes:
- claim: fig2a-exp1-accuracy
  outcome: blocked
  blocked_by: data_missing
  notes: &nobehav The dataset holds only the EEG experiment (28 recordings and 27 events tables). The online
    behavioral experiments are not in it, nor in the paper's OSF project x6fv9 (no files in its own storage listing and
    no components) or its GitHub repository (scripts and notebooks, no participants' data). The paper says data will be
    made public and names no archive.
- claim: fig2a-exp1-rt
  outcome: blocked
  blocked_by: data_missing
  notes: *nobehav
- claim: fig2b-exp2-accuracy
  outcome: blocked
  blocked_by: data_missing
  notes: *nobehav
- claim: fig2b-exp2-rt
  outcome: blocked
  blocked_by: data_missing
  notes: *nobehav
- claim: fig3-alignment-decodable
  outcome: reproduced
  notebook: reproduce_ramirez_haro_2026.ipynb
  output: claim:fig3-alignment-decodable
  measured: 148.9
  notes: Onset 148.9 ms with a Bayes factor above 2 (T1, given as measured) and 149.9 ms above 6 (T2). T1 runs are 149-177,
    180-193, 198-222, 317-327, 331-339, 408-421 and 434-443 ms. The largest group accuracy is 0.5058 (437 ms) and the largest Bayes
    factor 86.5 (159 ms); from 150 to 250 ms 19 of 27 participants are above 0.5. Leaving out one participant at a time gives onsets
    of 144.9 to 149.9 ms. No run passes before stimulus onset. Without sub-12 the onset is 146.9 ms (T1) and 149.9 ms (T2), with an
    earlier run at 1 to 10 ms. Unsmoothed accuracies have no run of 9 samples, and partial images alone give 176.9 ms.
  deviations: &common
  - 27 participants, where the paper has 29 (sub-06 and sub-23 are not in the dataset).
  - sub-12's recording is cut short, so its 19 complete sequences of 24 are used, with 19 folds. Results without sub-12 are
    shown.
  - The filter, resampling and classifier are computed by faster routines that match MNE and scikit-learn, and the Bayes factors in
    Python, not with the R package BayesFactor.
- claim: fig4a-category-above-chance
  outcome: partially_reproduced
  notebook: reproduce_ramirez_haro_2026.ipynb
  output: claim:fig4a-category-above-chance
  measured:
  - 557.9
  - 189.9
  notes: Above chance in both conditions, but no reading puts both onsets, or either, within 90 to 110 ms. (a) T1 557.9 ms (aligned) and
    189.9 ms (misaligned), given as measured; (b) T2 no run (aligned) and 220.9 ms (misaligned); (c) curve 112.9 and 114.9 ms. The code's 12
    folds give 150.9 and 222.9 ms (T1), near the 149 and 219 ms the paper's notebook prints. Without sub-12 T1 gives 150.9 and
    188.9 ms. The largest accuracies are 0.5086 and 0.5113.
  deviations: *common
- claim: fig4a-object-above-chance
  outcome: partially_reproduced
  notebook: reproduce_ramirez_haro_2026.ipynb
  output: claim:fig4a-object-above-chance
  measured:
  - 76.9
  - 85.9
  notes: Above chance in both conditions (largest Bayes factors 1.5e4 and 2.7e8), earlier than the tolerance of 90 to 110 ms. (a) T1 76.9 ms
    (aligned) and 85.9 ms (misaligned), given as measured; (b) T2 77.9 and 88.9 ms; (c) curve 71.9 and 76.9 ms. The code's 12 folds
    give 83.9 and 84.9 ms (T1), and the paper's notebook prints 83 and 85 ms, so the result agrees with the paper's computation and
    differs from its rounded "approximately 100 ms". A T1 run at 49 to 59 ms (misaligned) is left out by the 50 ms limit. Before
    stimulus onset the misaligned condition has one run of 9 samples above 2 (Bayes factor up to 11.6), so isolated short runs carry
    little weight.
  deviations: *common
- claim: fig4a-category-time-course
  outcome: reproduced
  assumed: true
  notebook: reproduce_ramirez_haro_2026.ipynb
  output: claim:fig4a-category-time-course
  notes: Share of samples above chance from 100 to 350 and from 350 to 800 ms. (a) mean, aligned 0.97 and 0.98, misaligned 0.91 and 0.29; (b) mean minus
    standard error, aligned 0.60 and 0.71, misaligned 0.66 and 0.06; (c) Bayes factor above 1, aligned 0.06 and 0.14, misaligned 0.32 and
    0. The claim holds under (a) and (b), not (c). Without sub-12, and with 12 folds, (a) and (b) hold too. The question for the paper's
    authors is how "constant" and "dropped" were judged.
  deviations:
  - The paper gives no measure of the time course (Results, EEG experiment, paragraph 2). The share of samples above chance in two windows is the
    claims file's assumption.
  - 27 participants, where the paper has 29, and 19 of 24 sequences for sub-12.
- claim: fig4a-object-time-course
  outcome: reproduced
  assumed: true
  notebook: reproduce_ramirez_haro_2026.ipynb
  output: claim:fig4a-object-time-course
  notes: (a) The last run above chance ends at 360 ms (aligned) and 274 ms (misaligned) with a Bayes factor above 6, within the 440 ms limit; above 2, at
    415 and 468 ms, so misaligned fails. (b) Share of samples from 100 to 400 and 400 to 800 ms, aligned 0.86 and 0.21, misaligned 0.99 and
    0.42, which holds. Without sub-12 the misaligned T2 run also ends late (467 ms) and reading (b) alone holds. With 12 folds both readings hold. The
    question for the paper's authors is how the drop "before 400 ms" was judged.
  deviations:
  - The paper gives no measure of the drop (Results, EEG experiment, paragraph 2). Both readings are the claims file's assumption.
  - 27 participants, where the paper has 29, and 19 of 24 sequences for sub-12.
- claim: fig4c-category-no-alignment-effect
  outcome: reproduced
  assumed: true
  notebook: reproduce_ramirez_haro_2026.ipynb
  output: claim:fig4c-category-no-alignment-effect
  notes: No run of 9 samples has a Bayes factor of at least 3. The largest is 3.44 at 516 ms, aligned higher by 0.0095. The Bayes factor is below 1
    at 95% of samples and below 1/3 at 89%. It is above 1 at 349-353, 480-483, 511-520, 527-535, 556-558, 561-564 and 774 ms, which fits
    the paper's 500 to 600 ms; near 200 ms the largest is 0.11. The code's 12 folds would change the outcome, with runs of 10 samples
    at 527-536 and 556-565 ms (aligned higher, largest Bayes factor 19.3); without smoothing those runs are gone. The question for the
    paper's authors is what threshold and duration count as a sustained effect.
  deviations:
  - The paper names no threshold and no duration for a sustained effect. At least 3 for 9 consecutive samples, from the paper's notebook, is
    the claims file's assumption.
  - Folds are the 24 sequences, as the Methods say. The code uses 12 folds of two sequences, shown as a variant.
  - 27 participants, where the paper has 29, and 19 of 24 sequences for sub-12.
- claim: fig4c-object-no-sustained-effect
  outcome: not_reproduced
  assumed: true
  notebook: reproduce_ramirez_haro_2026.ipynb
  output: claim:fig4c-object-no-sustained-effect
  notes: One run passes the rule, 99 to 111 ms, 13 samples with a Bayes factor of at least 3 (largest 902 at 105 ms, misaligned higher by 0.0050; 23 of 27
    participants in that direction). It is the effect the paper itself reports "around 100 to 110 ms" and calls not sustained, so the
    data agree with the paper's description and the outcome turns on the rule of 9 samples. The Bayes factor is below 1 at 94% of samples and
    below 1/3 at 88%. It is above 1 at 98-112, 138, 150-160, 205-209, 212, 218-226, 643 and 786-787 ms. The run is there without sub-12 (13
    samples) and with 12 folds (9 samples), and not without smoothing. A limit longer than 13 samples would make the claim reproduced. A
    reader is asked about the criterion (questions/ramirez-haro-2026.yaml), and the paper's authors what counts as sustained.
  deviations:
  - The paper names no threshold and no duration for a sustained effect. At least 3 for 9 consecutive samples, from the paper's notebook, is
    the claims file's assumption.
  - Folds are the 24 sequences, as the Methods say. The code uses 12 folds of two sequences, shown as a variant.
  - 27 participants, where the paper has 29, and 19 of 24 sequences for sub-12.
- claim: fig4c-object-brief-misaligned-advantage
  outcome: reproduced
  notebook: reproduce_ramirez_haro_2026.ipynb
  output: claim:fig4c-object-brief-misaligned-advantage
  notes: Both windows hold under every reading. From 90 to 121 ms the largest Bayes factor is 902 at 105 ms (misaligned higher by 0.0050), and after 200 ms it is
    492 at 222 ms (by 0.0036), whether the window ends at 300 or 800 ms. Before stimulus onset the largest is 11.9. The same holds without
    sub-12 and with 12 folds.
  deviations: *common
- claim: objects-decoded-before-illusion
  outcome: reproduced
  assumed: true
  notebook: reproduce_ramirez_haro_2026.ipynb
  output: claim:objects-decoded-before-illusion
  measured: 72.0
  notes: The difference is 72.0 ms (aligned, given as measured) and 63.0 ms (misaligned) under T1, and 72.0 and 61.0 ms under T2, all within 25 to 75 ms.
    Under the curve reading it is -8 and -13 ms, because the alignment curve has a run of 12 samples from 63.9 ms; with the sample standard
    deviation (n - 1) that curve starts at 138.9 ms. The category onsets (T1 557.9 and 189.9 ms) are later than the illusion's, so the Discussion's
    remark that category also arose earlier does not hold on the Bayes factors. The question for the paper's authors is how
    the onsets were read.
  deviations:
  - The paper compares the onsets by eye and gives no rule for an onset. Taking them from the Bayes factors (Figures 3B and 4B), and not from the curves, is
    an assumption, as is the claims file's 50 ms limit, which matters for the misaligned condition under T1.
  - 27 participants, where the paper has 29, and 19 of 24 sequences for sub-12.
- claim: object-category-peak-after-illusion
  outcome: partially_reproduced
  notebook: reproduce_ramirez_haro_2026.ipynb
  output: claim:object-category-peak-after-illusion
  notes: Against the illusion's onset (148.9 ms), category peaks later (562 ms aligned, 234 ms misaligned, 234 ms for their mean) and object does not (299
    ms aligned, 107 ms misaligned, 94 ms for their mean). Against the peak of alignment decoding (437 ms) neither does. No combination
    of readings has both later. The curves are flat and their peaks unstable; without sub-12 the alignment peak is at 206 ms, and
    category is then later under every combination.
  deviations: *common
findings:
- kind: data_missing
  severity: major
  statement: The two online behavioral experiments of the paper (Figure 2, 138 and 61 participants) are not in the dataset, though its README
    says two behavioral experiments were run. No other public copy was found. Four claims cannot be tested.
  notebook: reproduce_ramirez_haro_2026.ipynb
  output: finding-behavior-missing
- kind: format_error
  severity: major
  statement: The recording of sub-12 is cut short. Its header declares 2508 s and the file holds 1987.3 s, ending inside a record. 926 of its 4458
    events, in sequences 19 to 23 (counted from 0), have no complete epoch in the file. The other 26 recordings with events match their headers.
  notebook: reproduce_ramirez_haro_2026.ipynb
  output: finding-sub12-truncated
- kind: data_missing
  severity: minor
  statement: sub-06 and sub-23 are listed in participants.tsv but have no recording or events, and nothing says why. The dataset gives 27 usable
    participants, where the paper analyses 29.
  notebook: reproduce_ramirez_haro_2026.ipynb
  output: finding-participants-missing
- kind: metadata_insufficient
  severity: minor
  statement: sub-22 has a recording but no events file, and no file says why. The paper's code names it as the participant excluded for a technical
    error. Its triggers mark stimulus onsets with one code, so the stimuli cannot be recovered from the recording.
  notebook: reproduce_ramirez_haro_2026.ipynb
  output: finding-sub22-no-events
- kind: metadata_error
  severity: minor
  statement: time_stimon and time_stimoff are described as relative to the start of the EEG recording, but are on another clock, consistent with that
    of the stimulus computer. They differ from onset by -98 to 235 s, by a nearly constant amount within each participant. The onset and
    onsetsample columns are right.
  notebook: reproduce_ramirez_haro_2026.ipynb
  output: finding-stimulus-clock
- kind: metadata_insufficient
  severity: minor
  statement: The events sidecar describes presentationnumber and stimdur, while the columns are presentation_number and stimduration, and participants.json
    describes sex, while the column is gender. The stimulus file names carry the conditions (behind or front, valid or invalid, a seven-digit
    code) with no key. The channels are labelled A1 to B32 with no channels.tsv, and sub-26 has eight external channels that are not
    described.
  notebook: reproduce_ramirez_haro_2026.ipynb
  output: finding-undocumented-columns
- kind: metadata_error
  severity: minor
  statement: The README and the EEG sidecar say participants pressed a button at every target, while the paper says they counted the targets and
    typed the number after each sequence. No responses of either kind are in the events files.
  notebook: reproduce_ramirez_haro_2026.ipynb
  output: finding-task-description
- kind: methods_unavailable
  about: paper
  statement: The paper states no Bayes factor threshold and no minimum duration for decoding to be above chance or for a difference to be sustained, and no
    rule for an onset, a drop or a peak. Question for the authors, which threshold, duration and curve give the onsets of 100 and 150 ms, the drops
    around 350 and before 400 ms, and the judgement that the object effect at 100 to 110 ms is not sustained?
- kind: code_mismatch
  about: paper
  statement: The Methods say the classifier left out one of 24 sequences. The code does so for the alignment decoding, but for category and object it groups by
    blocksequencenumber, which gives 12 folds of two sequences. Here the 12 folds bring the object onsets to those the paper's notebook prints, and
    give two short runs of a difference in category decoding that 24 folds do not. Question for the authors, which was used for Figure 4?
- kind: paper_inconsistency
  about: paper
  statement: The paper gives 23 women and 1 nonbinary among 29 participants after one exclusion. participants.tsv has 23 women and 1 nonbinary among all 30, and
    22 women without sub-22, the participant the code names as excluded, so the counts seem to include that participant.
E
date -u; python tools/entry.py all entries/ramirez-haro-2026 2>&1 | tail -20; date -u
```

```
Tue Dec 29 22:06:29 UTC 2026
Installed kernelspec registry-ramirez-haro-2026 in executed/ramirez-haro-2026/.venv/share/jupyter/kernels/registry-ramirez-haro-2026
0 error(s)
pass  reproduce_ramirez_haro_2026.ipynb  (1571 s)
Tue Dec 29 22:32:59 UTC 2026
```

**Agent**

Checks pass with 0 errors. Now I'm comparing the executed notebook with the dry run my text was based on, confirming the OSF storage is empty, checking the prose style, and building the handover.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('executed/ramirez-haro-2026/reproduce_ramirez_haro_2026.ipynb'));o=''
for c in d['cells']:
    if c['cell_type']=='code':
        o+='\n#####'+str(c['metadata'].get('tags'))+'\n'
        for x in c['outputs']: o+=''.join(x.get('text',[]))+('ERR' if x['output_type']=='error' else '')
import os;open(os.environ['TMPDIR']+'/exec.out','w').write(o)
E
sed -n '/^sub-12 \|Events used that/p;/^print/p' $TMPDIR/exec.out | cut -c1-250
diff <(grep -v SHA256E $TMPDIR/dry3.out | sed -n '/instructed/,$p') <(grep -v SHA256E $TMPDIR/exec.out| sed -n '/instructed/,$p') | cut -c1-200 | grep -v '^[<>] *\(#####\|$\)' | head -40
grep -m3 "onset minus\|over subjects" -A1 $TMPDIR/exec.out; grep -n "loaded, pre\|Warning" $TMPDIR/exec.out
curl -s https://api.osf.io/v2/nodes/x6fv9/files/osfstorage/ | head -c 300; echo; curl -s https://api.osf.io/v2/nodes/x6fv9/linked_nodes/ | head -c 100; echo
grep -nP "—|\brather\b" entries/ramirez-haro-2026/* attempts/ramirez-haro-2026-01.yaml questions/ramirez-haro-2026.yaml | grep -v lock.txt | head
python tools/entry.py handover entries/ramirez-haro-2026; python tools/entry.py check entries/ramirez-haro-2026; git status --short; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
ls -la scripts | head -5; git check-ignore -v scripts
python3 - <<'E'
p='entries/ramirez-haro-2026/kanizsa_eeg.py';s=open(p).read()
a='''    with threadpool_limits(1):
        return np.array([cross_val_score('''
assert s.count(a)==1
s=s.replace(a,'''    with threadpool_limits(1), warnings.catch_warnings():
        # A left-out sequence need not hold every object; balanced accuracy averages over those it holds.
        warnings.filterwarnings("ignore", message="y_pred contains classes not in y_true")
        return np.array([cross_val_score(''').replace("import io\nfrom","import io\nimport warnings\nfrom")
open(p,'w').write(s)
E
rm -rf entries/ramirez-haro-2026/__pycache__
python tools/entry.py all entries/ramirez-haro-2026 2>&1 | tail -3 && python tools/entry.py handover entries/ramirez-haro-2026
python3 - <<'E'
import json,os
d=json.load(open('executed/ramirez-haro-2026/reproduce_ramirez_haro_2026.ipynb'));o=''
for c in d['cells']:
    if c['cell_type']=='code':
        o+='\n#####'+str(c['metadata'].get('tags'))+'\n'
        for x in c['outputs']: o+=''.join(x.get('text',[]))
old=open(os.environ['TMPDIR']+'/exec.out').read()
k='##### [' if 0 else "#####['sanity']"
print('same as previous run after loading:',o[o.index(k):]==old[old.index(k):],'| warnings:',o.count('Warning'))
E
rm -rf entries/ramirez-haro-2026/__pycache__; ls entries/ramirez-haro-2026 executed/ramirez-haro-2026/handover; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 20:26 scripts
Installed kernelspec registry-ramirez-haro-2026 in executed/ramirez-haro-2026/.venv/share/jupyter/kernels/registry-ramirez-haro-2026
0 error(s)
pass  reproduce_ramirez_haro_2026.ipynb  (1560 s)
wrote executed/ramirez-haro-2026/handover
same as previous run after loading: True | warnings: 0
entries/ramirez-haro-2026:
README.md
entry.yaml
kanizsa_eeg.py
reproduce_ramirez_haro_2026.ipynb
requirements.in
requirements.lock.txt

executed/ramirez-haro-2026/handover:
kanizsa_eeg.py
ramirez-haro-2026.yaml
reproduce_ramirez_haro_2026.ipynb
Tue Dec 29 23:01:28 UTC 2026
```

**Agent**

The attempt on ramirez-haro-2026 is finished through step 6. Six claims are reproduced, three partially, one is not reproduced, and four are blocked. The entry is locked, its checks give 0 errors, the clean run passes and the handover is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Main result |
|---|---|---|
| fig2a-exp1-accuracy, fig2a-exp1-rt, fig2b-exp2-accuracy, fig2b-exp2-rt | blocked (`data_missing`) | The online experiments are not in the dataset, OSF or GitHub |
| fig3-alignment-decodable | reproduced | Onset 149 ms (paper: 150) |
| fig4a-category-above-chance | partially reproduced | Above chance, but onsets are 558 ms (aligned) and 190 ms (misaligned); 113 and 115 ms on the curve reading |
| fig4a-object-above-chance | partially reproduced | Onsets 77 and 86 ms, earlier than the 90 to 110 ms tolerance |
| fig4a-category-time-course | reproduced, assumed | Stays above chance with aligned inducers, drops with misaligned |
| fig4a-object-time-course | reproduced, assumed | Drops in both conditions |
| fig4c-category-no-alignment-effect | reproduced, assumed | No sustained run; largest Bayes factor 3.4 |
| fig4c-object-no-sustained-effect | not reproduced, assumed | One 13 ms run, 99 to 111 ms |
| fig4c-object-brief-misaligned-advantage | reproduced | Bayes factors 902 (105 ms) and 492 (222 ms) |
| objects-decoded-before-illusion | reproduced, assumed | Objects lead by 72 and 63 ms |
| object-category-peak-after-illusion | partially reproduced | Holds for category only |

The claim not reproduced turns on a definition. The effect found is the one the paper itself reports at "around 100 to 110 ms" and calls not sustained.

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Major:** the two behavioral experiments are missing.
- **Major:** sub-12's recording is cut short. It holds 1987 s of the 2508 s its header declares, and 926 of 4458 events are affected. I used its 19 complete sequences and show results without it.
- **Minor:**
  - sub-06 and sub-23 have no files, so 27 participants are usable against the paper's 29.
  - sub-22 has no events file and no explanation.
  - `time_stimon` and `time_stimoff` are not on the recording's clock, as their description says.
  - Some columns, stimulus names and channel labels are undocumented.
  - The README describes button presses, where the paper describes counting.

**Assumptions**
- The five outcomes marked "assumed" rest on the claims file's readings, because the paper gives no threshold, duration, onset rule or drop measure.
- For objects-decoded-before-illusion, I took the onsets from the Bayes factors. The curve reading does not support that claim.

**Questions for the paper's authors**
- Which threshold, duration and onset rule did they use?
- Did Figure 4 use 24 folds (Methods) or 12 (code)? With 12 folds, the object onsets match those their notebook prints, but the category "no difference" claim would fail.

I also recorded that the paper's participant counts seem to include the excluded person.

**Question for a reader:** one, on fig4c-object-no-sustained-effect. Its 9-sample limit counts as sustained an effect as long as the one the paper calls unsustained.

## 3. Protocol points

1. **Absence claims with an open threshold.** The several-readings rule is switched off for these claims, but the paper gives no threshold. I applied the claims file's rule and marked the outcome assumed.
2. **When to set `assumed`.** It is unclear whether it applies when the assumption sits in the criterion itself. I set it where the open choice could change the outcome.
3. **`measured` with several values.** One expected value can apply to two conditions. I recorded the aligned value and put the other in the notes.
4. **Truncated files.** No finding kind or severity example covers them. I used `format_error`, major.
5. **Missing participants.** This fits both "trials missing" (major) and "small difference in counts" (minor). I chose minor.
6. **Asking a reader.** This is allowed only for a misreading. My question is about a criterion that conflicts with the paper's own description, and I asked it anyway.
7. **Equivalent faster routines.** The protocol does not mention them. I list them as a deviation and check them in the notebook against MNE and scikit-learn.
8. **File formats.** The question file's `dataset`, `paper` and `asked` fields are not in `questions/README.md`. I copied them from existing question files, opening the first lines of three (hassall-2022, asari-2009, bakker-2025). They contain other attempts' questions, but nothing on this paper.

## 4. Runtime and failures

- The notebook takes 26 minutes, and work ended at 23:01 UTC.
- One preparatory run stopped on sub-12's short file, which is how the truncation was found.
- I ran the full notebook three times: the first run, one after correcting a 0.1% error in the Bayes factor integration (no outcome changed), and one to silence a repeated warning (identical numbers).
- `git status` lists `scripts` and several dotfiles that I did not create. `scripts` is a sandbox placeholder and the dotfiles look the same, so the workflow should stage files by name.

## End of run

39 turns, 139 minutes, $4.07 at API prices, result: success.
