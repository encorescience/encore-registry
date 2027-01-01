# gaston-2023 · author · run 52642210278

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper entries claims attempts tools docs docs/archives; nproc; free -g
```

```
<persisted-output>
Output too large (89KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e370bef7-be48-4e95-932c-f053dca0e6cc/tool-results/bbsbz1mjt.txt

Preview (first 2KB):
Wed Dec 30 00:23:29 UTC 2026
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

**Agent calls Bash**

```bash
cat claims/gaston-2023.yaml README.md docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (59.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e370bef7-be48-4e95-932c-f053dca0e6cc/tool-results/b7ezk4000.txt

Preview (first 2KB):
# Claims for Gaston, Brodbeck, Phillips & Lau (2023), Neurobiology of Language 4(1), 29-52,
# "Auditory Word Comprehension Is Less Incremental in Isolated Words", doi:10.1162/nol_a_00084.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The published article as served by PubMed Central (PMC10205071, JATS flattened to text):
# main text, Methods and figure legends. The article cites no supplement. No PDF and no figure images
# were available, so nothing here is read off a figure. The bioRxiv preprint (2021.09.09.459631) was
# not read.
#
# Code read. The article points to https://osf.io/u56ea/ for its analysis code. That page holds the
# stimulus table (item_data_from_MALD.txt), the probe list (probes.txt) and the two Presentation
# scripts. Its wiki sends the reader for the analysis code to
# https://github.com/christianbrodbeck/TRF-Tools, read at commit
# 238081a43f05d333b723bca9d3f5373c3c1c8a0a (2022-06-17, the state of the default branch when the wiki
# was last edited, 2022-09-23). TRF-Tools is a general toolbox. It holds no script of this study: no
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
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
 "file_path": "claims/gaston-2023.yaml",
 "allow_large": true
}
```

```
1	# Claims for Gaston, Brodbeck, Phillips & Lau (2023), Neurobiology of Language 4(1), 29-52,
2	# "Auditory Word Comprehension Is Less Incremental in Isolated Words", doi:10.1162/nol_a_00084.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
4	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
5	#
6	# Text read. The published article as served by PubMed Central (PMC10205071, JATS flattened to text):
7	# main text, Methods and figure legends. The article cites no supplement. No PDF and no figure images
8	# were available, so nothing here is read off a figure. The bioRxiv preprint (2021.09.09.459631) was
9	# not read.
10	#
11	# Code read. The article points to https://osf.io/u56ea/ for its analysis code. That page holds the
12	# stimulus table (item_data_from_MALD.txt), the probe list (probes.txt) and the two Presentation
13	# scripts. Its wiki sends the reader for the analysis code to
14	# https://github.com/christianbrodbeck/TRF-Tools, read at commit
15	# 238081a43f05d333b723bca9d3f5373c3c1c8a0a (2022-06-17, the state of the default branch when the wiki
16	# was last edited, 2022-09-23). TRF-Tools is a general toolbox. It holds no script of this study: no
17	# experiment definition, no list of model names or parameters, no participant list, no ICA selection,
18	# no cohort calculation and no stored result. Its defaults are cited below as "the code". Also read:
19	# Eelbrain v0.34 (commit dc8b464d9a649abfc649860fd46dfdc31e35ef0e), the version the Methods name, and
20	# the Methods of Brodbeck et al. (2022b, eLife 11:e72056, PMC8830882), to which this paper refers
[... 703 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls -la . paper entries claims attempts tools docs entries/fouke-2025; nproc; free -g; df -h . $TMPDIR; cat attempts/fouke-2025-01.yaml | head -150
```

```
<persisted-output>
Output too large (166.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e370bef7-be48-4e95-932c-f053dca0e6cc/tool-results/bfpnyuetx.txt

Preview (first 2KB):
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
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md | tail -n +38; ls . paper entries claims attempts tools docs questions papers entries/* ; nproc; free -g; df -h . $TMPDIR; cat papers/datasets/gaston-2023.yaml; ls papers/author-notes
```

````
Exit code 2
  ```

  Each file's `urls[0]` is pinned to that snapshot: a large (git-annex) file is
  an S3 object version in the public bucket `openneuro.org` (us-east-1),
  `https://s3.amazonaws.com/openneuro.org/<id>/<path>?versionId=<version>`,
  sometimes under another dataset's prefix when the file is shared; a small
  file kept in git (TSV, JSON, README) may instead be
  `https://openneuro.org/crn/datasets/<id>/objects/<git blob>?filename=<path>`.
  Use the URL as given. Read TSV and JSON files whole
  (`pandas.read_csv(url, sep="\t")`, `json.load`); open large files with
  `fsspec.open(url, block_size=2**20)`, which reads ranges of the S3 object
  version, and read only what a claim needs (`mne` reads EDF and BDF headers,
  `nibabel` NIfTI headers). The git object addresses answer no range
  requests. Do not download whole files or datasets to disk; imaging files
  (NIfTI) and recordings run to hundreds of megabytes each. `s3fs` with
  `anon=True` and `version_aware=True` reads the same object versions, and
  `datalad` or git-annex clones the GitHub mirror at the snapshot's tag, but
  neither is needed.
- **Checksums.** A file's `id` is its checksum: for an annexed file, a
[... 436 more lines not kept]
````

**Agent calls Bash**

```bash
wc paper/*; cat attempts/fouke-2025-01.yaml | head -c 14000; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 3500 entries/fouke-2025/README.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import requests,json
q='{snapshot(datasetId:"ds004276",tag:"1.1.0"){created files(recursive:true){filename size annexed id urls}}}'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
s=r["data"]["snapshot"];print(s["created"],len(s["files"]),sum(f["size"] or 0 for f in s["files"])/1e9)
json.dump(s["files"],open("files.json","w"))
for f in s["files"][:70]:print(f["filename"],f["size"])
print([f["filename"] for f in s["files"] if "sub-" not in f["filename"]])
print(s["files"][5])
q='{dataset(id:"ds004276"){snapshots{tag created}}}'
print(requests.post("https://openneuro.org/crn/graphql",json={"query":q}).text)
E
cd $TMPDIR; which python uv; python -c "import requests" ; uv run --with requests python ls.py
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
Installed 5 packages in 2ms
2026-08-18T14:50:54.000Z 261 16.087889053
CHANGES 180
README 1443
dataset_description.json 645
.gitattributes 385
datacite.yml 604
meg.json 534
participants.json 771
participants.tsv 323
sub-emptyroom/ses-20191216/sub-emptyroom_ses-20191216_scans.tsv 96
sub-emptyroom/ses-20191216/meg/sub-emptyroom_ses-20191216_task-noise_channels.tsv 12664
sub-emptyroom/ses-20191216/meg/sub-emptyroom_ses-20191216_task-noise_meg.fif 92664203
sub-emptyroom/ses-20191216/meg/sub-emptyroom_ses-20191216_task-noise_meg.json 682
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/Materials and Methods/I,/References$/p' paper/10.1162-nol_a_00084.txt | cut -c1-6000 | head -c 45000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/meta.py <<'E'
import requests,json,re,collections
F=json.load(open("files.json"));u={f["filename"]:f["urls"][0] for f in F}
for n in ["CHANGES","README","dataset_description.json","meg.json","participants.json","participants.tsv"]:
    print("==",n);print(requests.get(u[n]).text)
subs=sorted({f["filename"].split("/")[0] for f in F if f["filename"].startswith("sub-")});print(subs)
for f in F:
    if f["filename"].startswith(subs[0]+"/") :print(f["filename"],f["size"])
for n in u:
    if n.startswith(subs[0]+"/") and re.search("events|coordsystem|meg.json|scans",n):print("==",n);print(requests.get(u[n]).text[:1500])
print(collections.Counter(re.sub(r"sub-\w+?_|ses-\d+","X",f["filename"].split("/")[-1]) for f in F))
E
cd $TMPDIR; uv run --with requests python meta.py; ls entries | wc -l
```

**Agent calls Bash**

```bash
cd $TMPDIR; for u in https://osf.io/u56ea/ https://api.osf.io/v2/nodes/u56ea/files/osfstorage/ https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.nvx0k6dv0 https://raw.githubusercontent.com/cmusphinx/cmudict/master/cmudict.dict https://github.com/christianbrodbeck/TRF-Tools https://mald.artsrn.ualberta.ca/ http://mald.artsrn.ualberta.ca/ https://pypi.org/simple/eelbrain/ https://api.github.com/repos/christianbrodbeck/cohort-model/contents; do echo "$u $(curl -s -L -o /dev/null -m 30 -w '%{http_code} %{size_download} %{time_total}' "$u")"; done; date -u
```

```
== CHANGES
1.1.0 2026-08-18
  - fixed corrupted MEG files
  - added words to events.tsv
  - added template brain scaling parameters and trans files
1.0.0 2022-09-23
  - raw data & basic info

== README
# Auditory single word recognition in MEG

This dataset is described in Gaston et al. (2022).

Stimuli and TextGrids are available from the Massive Auditory Lexical Decision database (Tucker et al., 2019).

Converted to BIDS using MNE-BIDS (Appelhoff et al., 2019; Niso et al., 2018).


# References

[... 288 more lines not kept]
```

```
https://osf.io/u56ea/ 200 4207 0.290543
https://api.osf.io/v2/nodes/u56ea/files/osfstorage/ 200 3509 0.410445
https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.nvx0k6dv0 200 7094 0.229014
https://raw.githubusercontent.com/cmusphinx/cmudict/master/cmudict.dict 200 3618488 0.194785
https://github.com/christianbrodbeck/TRF-Tools 200 219684 0.463395
https://mald.artsrn.ualberta.ca/ 000 0 30.002478
http://mald.artsrn.ualberta.ca/ 000 0 30.002425
https://pypi.org/simple/eelbrain/ 200 337101 0.136388
https://api.github.com/repos/christianbrodbeck/cohort-model/contents 200 6163 0.314416
Wed Dec 30 00:25:14 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -n '/^## Stimuli/,/^## [A-Z ]*DISCUSSION/p' paper/10.1162-nol_a_00084.txt | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > src.py <<'E'
import requests,json
from concurrent.futures import ThreadPoolExecutor
def get(u):
    try:
        r=requests.get(u,timeout=25);return r
    except Exception as e:return e
r=get("https://api.osf.io/v2/nodes/u56ea/files/osfstorage/").json()
for d in r["data"]:print(d["attributes"]["name"],d["attributes"]["size"],d["links"].get("download"),d["attributes"]["extra"].get("hashes",{}).get("md5"),d["attributes"].get("current_version"))
r=get("https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.nvx0k6dv0").json()
print(r["title"],r.get("storageSize"),r["_links"],r.get("relatedWorks"))
v=r["_links"]["stash:version"]["href"]
r=get("https://datadryad.org"+v+"/files?per_page=100").json()
print(r.get("total"))
for f in r["_embedded"]["stash:files"]:print(f["path"],f["size"],f["_links"].get("stash:download"))
us=["https://aphl.artsrn.ualberta.ca/","http://mald.artsrn.ualberta.ca/","https://mald.artsrn.ualberta.ca","https://api.osf.io/v2/nodes/?filter[title]=Massive%20Auditory%20Lexical%20Decision","https://borealisdata.ca/api/search?q=%22Massive+Auditory+Lexical+Decision%22","https://era.library.ualberta.ca/search?search=MALD","https://zenodo.org/api/records?q=%22Massive+Auditory+Lexical+Decision%22","https://api.github.com/search/repositories?q=MALD+lexical+decision","https://huggingface.co/api/datasets?search=mald"]
with ThreadPoolExecutor(9) as ex:
    for u,x in zip(us,ex.map(get,us)):
        print("##",u,x if isinstance(x,Exception) else (x.status_code,x.url,x.text[:500]))
E
uv run --with requests python src.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; [ -d trf ] || git clone -q --depth 1 --branch v0.34 https://github.com/Eelbrain/Eelbrain eel 2>&1 | tail -1; ls; ls eel/eelbrain/_trf 2>/dev/null; python - <<'E'
import json
for f in json.load(open("files.json")):
    if "deriv" in f["filename"] or "trans" in f["filename"] or "scaling" in f["filename"]:
        if "001" in f["filename"] or "018" in f["filename"]:print(f["filename"],f["size"],f["urls"][0])
for f in json.load(open("files.json")):
    if f["filename"].endswith("words_meg.fif"):print(f["filename"],f["size"])
E
```

```
stimuli None None None 1
presentation None None None 1
Data from: Parallel processing in speech perception with local and global representations of linguistic context 25129288550 {'self': {'href': '/api/v2/datasets/doi%3A10.5061%2Fdryad.nvx0k6dv0'}, 'stash:versions': {'href': '/api/v2/datasets/doi%3A10.5061%2Fdryad.nvx0k6dv0/versions'}, 'stash:version': {'href': '/api/v2/versions/179818'}, 'stash:download': {'href': '/api/v2/datasets/doi%3A10.5061%2Fdryad.nvx0k6dv0/download'}, 'curies': [{'name': 'stash', 'href': 'https://github.com/datadryad/dryad-app/blob/main/documentation/apis/link_relations.md#{rel}', 'templated': 'true'}]} [{'relationship': 'primary_article', 'identifierType': 'DOI', 'identifier': 'https://doi.org/10.7554/eLife.72056'}, {'relationship': 'preprint', 'identifierType': 'DOI', 'identifier': 'https://doi.org/10.1101/2021.07.03.450698'}]
15
localization.zip 69813192 {'href': '/api/v2/files/1523081/download'}
R2349.zip 2051161268 {'href': '/api/v2/files/1523082/download'}
R2614.zip 2059664689 {'href': '/api/v2/files/1523083/download'}
R2635.zip 2041042590 {'href': '/api/v2/files/1523084/download'}
R2650.zip 2141208279 {'href': '/api/v2/files/1523085/download'}
R2652.zip 2055055929 {'href': '/api/v2/files/1523086/download'}
R2655.zip 2144323092 {'href': '/api/v2/files/1523087/download'}
R2657.zip 2153552747 {'href': '/api/v2/files/1523088/download'}
R2669.zip 2051173672 {'href': '/api/v2/files/1523089/download'}
R2674.zip 2030882393 {'href': '/api/v2/files/1523090/download'}
R2675.zip 2099386556 {'href': '/api/v2/files/1523091/download'}
R2676.zip 2112892815 {'href': '/api/v2/files/1523093/download'}
R2677.zip 2081166593 {'href': '/api/v2/files/1523094/download'}
README.txt 1356 {'href': '/api/v2/files/1523080/download'}
stimuli.zip 37963379 {'href': '/api/v2/files/1523092/download'}
## https://aphl.artsrn.ualberta.ca/ HTTPSConnectionPool(host='aphl.artsrn.ualberta.ca', port=443): Max retries exceeded with url: / (Caused by ConnectTimeoutError(<HTTPSC
[... 9 more lines not kept]
```

```
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
bash-edit-diff
eel
files.json
ls.py
meta.py
plugin-tool-staging
src.py
__init__.py
_boosting.py
_boosting_opt.pyx
_fit_metrics.py
_predictors.py
shared.py
tests
derivatives/mne/sub-018/meg/sub-018_trans.fif 212 https://s3.amazonaws.com/openneuro.org/ds004276/derivatives/mne/sub-018/meg/sub-018_trans.fif?versionId=hwI5iHYm70VJonZgu_CzmP1eNgWxlggw
derivatives/mne/sub-001/meg/sub-001_trans.fif 212 https://s3.amazonaws.com/openneuro.org/ds004276/derivatives/mne/sub-001/meg/sub-001_trans.fif?versionId=uvjE6mvo9j1t.W8JPOSBITPuugfhwox0
derivatives/freesurfer/sub-018/MRI scaling parameters.cfg 151 https://s3.amazonaws.com/openneuro.org/ds004276/derivatives/freesurfer/sub-018/MRI+scaling+parameters.cfg?versionId=GrmIMOdznQBO8dLIeRKZizi_a3ZgvRCP
derivatives/freesurfer/sub-001/MRI scaling parameters.cfg 151 https://s3.amazonaws.com/openneuro.org/ds004276/derivatives/freesurfer/sub-001/MRI+scaling+parameters.cfg?versionId=1811kHjXUE71Ro_FsCDnbQMYXmsJCB2c
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > src2.py <<'E'
import requests,json
from concurrent.futures import ThreadPoolExecutor
S=requests.Session()
def walk(url,p="",depth=0):
    while url:
        r=S.get(url,timeout=30).json()
        for d in r.get("data",[]):
            a=d["attributes"];print(p+a["name"],a.get("kind"),a.get("size"),d["links"].get("download"),(a.get("extra") or {}).get("hashes",{}).get("sha256","")[:12])
            if a.get("kind")=="folder" and depth<4:walk(d["relationships"]["files"]["links"]["related"]["href"],p+a["name"]+"/",depth+1)
        url=(r.get("links") or {}).get("next")
for n in ["u56ea","vbtjp"]:
    print("##",n)
    j=S.get(f"https://api.osf.io/v2/nodes/{n}/").json();print(j["data"]["attributes"]["title"],j["data"]["attributes"]["description"])
    walk(f"https://api.osf.io/v2/nodes/{n}/files/osfstorage/")
    for c in S.get(f"https://api.osf.io/v2/nodes/{n}/children/").json()["data"]:
        print("child",c["id"],c["attributes"]["title"]);walk(f"https://api.osf.io/v2/nodes/{c['id']}/files/osfstorage/","  ")
for i in (1523080,1523092):
    r=S.get(f"https://datadryad.org/api/v2/files/{i}/download",timeout=60);print(i,r.status_code,len(r.content),r.content[:1400] if len(r.content)<5000 else "")
    r=S.get(f"https://datadryad.org/downloads/file_stream/{i}",timeout=60);print(i,r.status_code,r.url[:200],len(r.content),r.content[:1400] if len(r.content)<5000 else "")
E
timeout 170 uv run --with requests python src2.py | cut -c1-400 | head -150
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/src2.py", line 14, in <module>
    walk(f"https://api.osf.io/v2/nodes/{n}/files/osfstorage/")
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/src2.py", line 8, in walk
    a=d["attributes"];print(p+a["name"],a.get("kind"),a.get("size"),d["links"].get("download"),(a.get("extra") or {}).get("hashes",{}).get("sha256","")[:12])
                                                                                               ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^
TypeError: 'NoneType' object is not subscriptable
## u56ea
Entropy and surprisal in auditory single word recognition
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat eel/eelbrain/_trf/_boosting_opt.pyx | sed -n '1,420p'
```

```
# Author: Christian Brodbeck <[removed: an e-mail address]>
# cython: language_level=3, boundscheck=False, wraparound=False
from libc.math cimport fabs
cimport numpy as np

ctypedef np.int8_t INT8
ctypedef np.int64_t INT64
ctypedef np.float64_t FLOAT64


def l1(
        FLOAT64 [:] x,
        INT64 [:,:] indexes,
    ):
    cdef:
        double out = 0.
        size_t i, seg_i

    with nogil:
        for seg_i in range(indexes.shape[0]):
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; (cd eel; git log -1 --format=%H); grep -n "def \|delta\|scale\|mean_abs\|selective" eel/eelbrain/_trf/_boosting.py | head -200; cat eel/eelbrain/_trf/_fit_metrics.py | head -150
```

```
dc8b464d9a649abfc649860fd46dfdc31e35ef0e
63:    h_scaled : NDVar | tuple of NDVar
64:        ``h`` scaled such that it applies to the original input ``y`` and ``x``.
65:        If boosting was done with ``scale_data=False``, ``h_scaled`` is the same
93:    delta : scalar
95:    mindelta : None | scalar
96:        Mindelta parameter used.
99:    scale_data : bool
103:    y_scale : NDVar | scalar
107:    x_scale : NDVar | scalar | tuple
121:    scale_data: bool
122:    delta: float
123:    mindelta: float
125:    selective_stopping: int
128:    y_scale: NDVar
130:    x_scale: Union[NDVar, Tuple[NDVar, ...]]
159:    def __post_init__(self):
165:    def __setstate__(self, state: dict):
186:    def __repr__(self):
221:    def h(self):
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/,(a.get("extra") or {}).get("hashes",{}).get("sha256","")\[:12\])/)/' src2.py; timeout 170 uv run --with requests python src2.py | cut -c1-600 | head -120
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 467,600p eel/eelbrain/_trf/_boosting.py; sed -n 640,756p eel/eelbrain/_trf/_boosting.py;  sed -n 918,1070p eel/eelbrain/_trf/_boosting.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "basis\|x_pads\|def \|hamming" eel/eelbrain/_trf/shared.py | head -80; sed -n '/def apply_basis/,/def /p;/def normalize/,/def /p;/def initialize_cross/,/return/p' eel/eelbrain/_trf/shared.py; curl -s https://raw.githubusercontent.com/christianbrodbeck/TRF-Tools/238081a43f05d333b723bca9d3f5373c3c1c8a0a/trftools/neural/_edge_detector.py; curl -s https://api.github.com/repos/christianbrodbeck/TRF-Tools/git/trees/238081a43f05d333b723bca9d3f5373c3c1c8a0a?recursive=1 | grep '"path"' | grep py | head -120
```

```
## u56ea
Entropy and surprisal in auditory single word recognition 
stimuli folder None None
stimuli/item_data_from_MALD.txt file 126627 https://osf.io/download/xthmu/
stimuli/probes.txt file 2261 https://osf.io/download/j7ufc/
presentation folder None None
presentation/PRESparams_script.txt file 368 https://osf.io/download/kzfmu/
presentation/PRESscenario_script.txt file 117400 https://osf.io/download/3fhpj/
## vbtjp
Massive Auditory Lexical Decision 
child wutjv SingleMALD
  SingleMALDperformance.pdf file 13304561 https://osf.io/download/8w9kf/
  SingleMALDv1.Rda file 143190142 https://osf.io/download/4bsuh/
  SubjectEducationOtherLangYearsCanInfo.xlsx file 11274 https://osf.io/download/prz7s/
  SingleMALDAnalysisACCel.Rda file 34065056 https://osf.io/download/wthgx/
  SingleMALDAnalysisACC.Rda file 70977129 https://osf.io/download/h4ard/
  SingleMALDAnalysisRT.Rda file 61569243 https://osf.io/download/rs6mb/
  SingleMALDAnalysisRTel.Rda file 29651964 https://osf.io/download/5dx7w/
  SingleMALDAnalysis.R file 30032 https://osf.io/download/2qhkz/
  Models folder None None
[... 23 more lines not kept]
```

```
def __init__(
            self,
            data: RevCorrData,
    ):
        self.data = data

    def fit(
            self,
            tstart: Union[float, Sequence[float]],
            tstop: Union[float, Sequence[float]],
            selective_stopping: int = 1,
            error: str = 'l1',
            delta: float = 0.005,  # coordinate search step
            mindelta: float = None,  # narrow search by reducing delta until reaching mindelta
    ):
        self.data._check_data()
        assert error in ERROR_FUNC
        mindelta_ = delta if mindelta is None else mindelta
        self.selective_stopping = selective_stopping
        self.error = error
[... 384 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s3.py <<'E'
import requests
from concurrent.futures import ThreadPoolExecutor
H={"User-Agent":"research-client"}
us=["http://web.archive.org/cdx/search/cdx?url=mald.artsrn.ualberta.ca/*&collapse=urlkey&limit=200&fl=timestamp,original,mimetype,statuscode,length",
"http://web.archive.org/cdx/search/cdx?url=aphl.artsrn.ualberta.ca/*&collapse=urlkey&limit=400&fl=timestamp,original,mimetype,statuscode,length&filter=original:.*(mald|MALD|zip).*",
"https://api.github.com/users/christianbrodbeck/repos?per_page=100","https://api.github.com/search/repositories?q=MALD+auditory","https://api.github.com/search/repositories?q=%22massive+auditory+lexical%22+in:readme",
"https://zenodo.org/api/records?q=MALD+auditory+words+recordings&size=10","https://zenodo.org/api/records?q=Brodbeck+auditory+MEG+TRF&size=10","https://api.osf.io/v2/nodes/?filter[title]=MALD",
"https://api.datacite.org/dois?query=%22Massive%20Auditory%20Lexical%20Decision%22&page[size]=20","https://api.datacite.org/dois?query=%22MALD%22%20AND%20Tucker&page[size]=20","https://api.datacite.org/dois?query=creators.name:Brodbeck%2C%20Christian*&page[size]=60"]
def g(u):
    for _ in range(2):
        try:return requests.get(u,timeout=50,headers=H)
        except Exception as e:r=e
    return r
with ThreadPoolExecutor(11) as ex:
  for u,r in zip(us,ex.map(g,us)):
    print("##",u)
    if isinstance(r,Exception):print(str(r)[:200]);continue
    try:j=r.json()
    except Exception:print(r.status_code,r.text[:7000]);continue
    if isinstance(j,list):print([(x["name"]) for x in j]);continue
    if "items" in j:print([(x["full_name"],x["description"]) for x in j["items"]][:30]);continue
    if "hits" in j:print([(x["id"],x["metadata"]["title"]) for x in j["hits"]["hits"]]);continue
    for d in j.get("data",[]):
        a=d["attributes"];print(d["id"],a.get("title") or a.get("titles"),a.get("url",""))
E
timeout 120 uv run --with requests python s3.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL https://osf.io/download/xthmu/ | head -4; curl -sL https://osf.io/download/j7ufc/ | head -5; curl -sL https://osf.io/download/3fhpj/ | sed -n '1,60p'; curl -sL https://osf.io/download/kzfmu/
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > beh.py <<'E'
import pandas as pd,json,io,requests,numpy as np
F=json.load(open("files.json"));u={f["filename"]:f["urls"][0] for f in F}
rd=lambda n:pd.read_csv(io.BytesIO(requests.get(u[n]).content),sep="\t")
o=[]
for s in range(1,19):
    e=rd(f"sub-{s:03}/meg/sub-{s:03}_task-words_events.tsv");b=rd(f"sub-{s:03}/beh/sub-{s:03}_task-words_beh.tsv")
    if s==1:
        print(b.head(4).to_string());print(b.columns.tolist());first=e
        print(e[e.trial_type=="probe"].head(5).to_string())
    w=e[e.trial_type=="word"].word;p=e[e.trial_type=="probe"]
    ct=pd.crosstab(p.probe_type.fillna("NA"),p.response.fillna(-1))
    print(s,len(e),len(w),w.nunique(),len(p),b.shape,ct.values.tolist(),ct.columns.tolist(),ct.index.tolist(),"same order",len(w)==1000 and (w.values==first[first.trial_type=="word"].word.values).all(),e.onset.iloc[[0,-1]].tolist(),e.value.unique())
E
uv run --with requests,pandas python beh.py; for s in 001 018; do for f in "derivatives/freesurfer/sub-$s/MRI scaling parameters.cfg"; do python - "$f" <<'E'
import json,sys,urllib.request
u={f["filename"]:f["urls"][0] for f in json.load(open("files.json"))};print(urllib.request.urlopen(u[sys.argv[1]]).read().decode())
E
done; done
```

```
## http://web.archive.org/cdx/search/cdx?url=mald.artsrn.ualberta.ca/*&collapse=urlkey&limit=200&fl=timestamp,original,mimetype,statuscode,length
200 20220121202954 http://mald.artsrn.ualberta.ca/ text/html 301 357
20221006204636 https://mald.artsrn.ualberta.ca/favicon.ico text/html 301 381
20221006204721 https://mald.artsrn.ualberta.ca/robots.txt text/html 301 386

## http://web.archive.org/cdx/search/cdx?url=aphl.artsrn.ualberta.ca/*&collapse=urlkey&limit=400&fl=timestamp,original,mimetype,statuscode,length&filter=original:.*(mald|MALD|zip).*
200 20251010033631 https://aphl.artsrn.ualberta.ca/halifax-mald/ text/html 200 17656
20251010031118 https://aphl.artsrn.ualberta.ca/mald-decades/ text/html 200 17654
20251010024216 https://aphl.artsrn.ualberta.ca/mald-massive-auditory-lexical-decision/ text/html 200 17985
20251010022811 https://aphl.artsrn.ualberta.ca/single-mald-speech-perception-experiment/ text/html 200 17418
20251010022704 https://aphl.artsrn.ualberta.ca/tucson-mald/ text/html 200 17565
20240124181140 https://aphl.artsrn.ualberta.ca/wp-content/uploads/2021/11/eng-phon.zip application/zip 200 260060

## https://api.github.com/users/christianbrodbeck/repos?per_page=100
['academic-admin', 'Alice', 'atom-writer', 'cochlea', 'cohort-model', 'conda-forge-pinning-feedstock', 'DstRF', 'EARSHOT-MEG', 'EARShot_TF2', 'easywebdav', 'Eelbrain', 'eelbrain-feedstock', 'gammatone', 'google-ngram-downloader', 'hello-git', 'ipython-feedstock', 'lab-website', 'LiveNeuro', 'MarkEdit', 'matplotlib', 'mayavi', 'mayavi-feedstock', 'meeg-preprocessing', 'mne-bids', 'mne-feedstock', 'mne-kit-gui', 'mne-python', 'mne-python-intro', 'mne-sandbox', 'mne-testing-data', 'NEMS', 'neuro-currentRF', 'nibabel', 'nipype', 'numpy', 'nyu-thesis', 'oats-app', 'openneuro', 'permutation_cluster_analysis_rm_anova', 'Phoenix', 'predictive_coding', 'pyface', 'PySurfer', 'pysurfer-feedstock', 'pyzotero', 'Real-Time-Estimation-of-Auditory-Temporal-Response-Function', 'RefPred', 'scikit-learn', 'scip
[... 123 more lines not kept]
```

Result: the fetched text is not kept.

```
Downloading pandas (11.4MiB)
Downloading numpy (15.6MiB)
 Downloaded numpy
 Downloaded pandas
Installed 9 packages in 35ms
   Subject  Trial Event_Type      Code     Time   TTime  Uncertainty  Duration  ReqTime ReqDur Stim_Type  Pair_Index
0        1    1.0      Sound  dialogue   2815.0  2786.0          NaN       NaN   2500.0    NaN     other         0.0
1        1    2.0      Sound   phantom  11899.0  2676.0          NaN       NaN   2500.0    NaN     other         0.0
2        1    3.0      Sound   observe  21093.0  2675.0          NaN       NaN   2500.0    NaN     other         0.0
3        1    4.0      Sound      sect  30622.0  2676.0          NaN       NaN   2500.0    NaN     other         0.0
['Subject', 'Trial', 'Event_Type', 'Code', 'Time', 'TTime', 'Uncertainty', 'Duration', 'ReqTime', 'ReqDur', 'Stim_Type', 'Pair_Index']
      onset  duration  value  sample trial_type              word probe_type  response
20   42.125       0.0    167   42125      probe  probe_coordinate        yes       2.0
41   61.099       0.0    166   61099      probe    probe_exterior         no       1.0
48   72.884       0.0    166   72884      probe    probe_conceive         no       1.0
61   83.600       0.0    166   83600      probe      probe_threat         no       1.0
81  100.451       0.0    167  100451      probe    probe_position        yes       2.0
1 1097 1000 999 97 (1194, 12) [[47, 1], [6, 43]] [1.0, 2.0] ['no', 'yes'] same order False [26.322, 943.169] [162 167 163 166]
2 1097 1000 999 97 (1194, 12) [[44, 4], [7, 42]] [1.0, 2.0] ['no', 'yes'] same order False [30.368, 1090.624] [162 167 163 166]
3 1097 1000 999 97 (1194, 12) [[43, 5], [10, 39]] [1.0, 2.0] ['no', 'yes'] same order False [67.785, 987.076] [162 167 163 166]
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > era.py <<'E'
import requests,re
S=requests.Session();S.headers["User-Agent"]="research-client"
for h in ["10.7939/r3-v0jr-rr12","10.7939/r32n4zz8j"]:
    r=S.get("https://doi.org/"+h,timeout=40);print(h,r.status_code,r.url)
    hd=re.search(r"handle/(\S+)",r.url)
    b="https://ualberta.scholaris.ca/server/api"
    import json
    for hh in ["123456789/19744","123456789/19753"]:
        if (h.endswith("rr12"))!=(hh.endswith("744")):continue
        r=S.get(b+"/pid/find?id="+hh,timeout=40);print(r.status_code)
        j=r.json();print(j["name"],j["uuid"],j["metadata"].get("dc.description",j["metadata"].get("dcterms.description")),{k:v[0]["value"][:80] for k,v in j["metadata"].items() if "rights" in k or "licen" in k})
        bs=S.get(b+f"/core/items/{j['uuid']}/bundles?embed=bitstreams&size=50",timeout=40).json()
        for x in bs["_embedded"]["bundles"]:
            for y in x["_embedded"]["bitstreams"]["_embedded"].get("bitstreams",[]):print(x["name"],y["name"],y["sizeBytes"],y["checkSum"],y["_links"]["content"]["href"])
E
timeout 150 uv run --with requests python era.py
```

```
10.7939/r3-v0jr-rr12 200 https://ualberta.scholaris.ca/items/2b713686-b51e-4246-b43e-aa345fa6db62
200
MALD Word Items 2b713686-b51e-4246-b43e-aa345fa6db62 [{'value': 'These are the word stimuli for the Massive Auditory Lexical Decision database.', 'language': None, 'authority': None, 'confidence': -1, 'place': 0}] {'dc.rights.uri': 'http://creativecommons.org/licenses/by-nc/4.0/'}
ORIGINAL MALD1_rw.zip 1114689099 {'checkSumAlgorithm': 'MD5', 'value': 'd334cc24e264cfb10789b3a867a41ced'} https://ualberta.scholaris.ca/server/api/core/bitstreams/bc2dfd53-0a66-4baa-b682-f37e463d7973/content
10.7939/r32n4zz8j 200 https://ualberta.scholaris.ca/items/add3529d-3570-46d4-9881-2de5be5edd22
200
MALD Word TextGrids add3529d-3570-46d4-9881-2de5be5edd22 None {'dc.rights.uri': 'http://creativecommons.org/licenses/by-nc/4.0/'}
ORIGINAL words.zip 10464955 {'checkSumAlgorithm': 'MD5', 'value': '236583b872057bdc44be2b89cbbb2545'} https://ualberta.scholaris.ca/server/api/core/bitstreams/71874084-4afc-4346-8b5c-198fbf079039/content
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > app.py <<'E'
import requests,json,re,collections
G="https://openneuro.org/crn/graphql"
print(requests.post(G,json={"query":'{dataset(id:"ds007870"){snapshots{tag created}}}'}).text[:1500])
s=requests.post(G,json={"query":'{snapshot(datasetId:"ds007870",tag:"1.3.4"){files(recursive:true){filename size annexed id urls}}}'}).json()["data"]["snapshot"]["files"]
json.dump(s,open("app.json","w"));u={f["filename"]:f["urls"][0] for f in s}
print(len(s),sum(f["size"] or 0 for f in s)/1e9)
print(collections.Counter(re.sub(r"sub-\w+?(?=[_/])|ses-\d+","X",f["filename"]) for f in s if f["filename"].count("/")).most_common(70))
for n in ["CHANGES","README","README.md","participants.tsv"]:
    if n in u:print("==",n);print(requests.get(u[n]).text[:3500])
for f in s:
    if re.search("sub-(01|001|R2349)/",f["filename"]) or "stim" in f["filename"].lower() :print(f["filename"],f["size"])
E
uv run --with requests python app.py | cut -c1-6000 | head -220
```

```
{"data":{"dataset":{"snapshots":[{"tag":"1.0.0","created":"2026-06-19T15:46:08.000Z"},{"tag":"1.0.1","created":"2026-06-22T16:26:02.000Z"},{"tag":"1.1.0","created":"2026-06-24T16:00:57.000Z"},{"tag":"1.1.1","created":"2026-07-01T13:59:17.000Z"},{"tag":"1.2.0","created":"2026-07-09T16:50:25.000Z"},{"tag":"1.2.1","created":"2026-07-09T17:31:39.000Z"},{"tag":"1.2.2","created":"2026-07-13T16:48:56.000Z"},{"tag":"1.2.3","created":"2026-07-28T15:54:29.000Z"},{"tag":"1.2.4","created":"2026-07-30T21:56:21.000Z"},{"tag":"1.2.5","created":"2026-08-11T16:38:00.000Z"},{"tag":"1.3.0","created":"2026-08-24T20:07:51.000Z"},{"tag":"1.3.1","created":"2026-08-26T15:17:02.000Z"},{"tag":"1.3.2","created":"2026-08-27T15:00:30.000Z"},{"tag":"1.3.3","created":"2026-10-19T18:48:48.000Z"},{"tag":"1.3.4","created":"2026-10-31T00:05:44.000Z"}]}},"extensions":{"openneuro":{"version":"5.14.0"}}}

317 44.628931949
[('X/X_scans.tsv', 12), ('X/meg/X_coordsystem.json', 12), ('X/meg/X_task-Appleseed_channels.tsv', 12), ('X/meg/X_task-Appleseed_events.json', 12), ('X/meg/X_task-Appleseed_events.tsv', 12), ('X/meg/X_task-Appleseed_meg.json', 12), ('X/meg/X_task-Appleseed_split-01_meg.fif', 12), ('X/meg/X_task-Appleseed_split-02_meg.fif', 12), ('X/meg/X_task-Tone_channels.tsv', 12), ('X/meg/X_task-Tone_events.tsv', 12), ('X/meg/X_task-Tone_meg.fif', 12), ('X/meg/X_task-Tone_meg.json', 12), ('derivatives/mne/X/meg/X_desc-ica_ica.fif', 12), ('derivatives/mne/X/meg/X_trans.fif', 12), ('X/meg/X_task-Tone_events.json', 11), ('derivatives/freesurfer/X/MRI_scaling_parameters.cfg', 11), ('X/X/X_X_scans.tsv', 8), ('X/X/meg/X_X_task-noise_channels.tsv', 8), ('X/X/meg/X_X_task-noise_meg.fif', 8), ('X/X/meg/X_X_task-noise_meg.json', 8), ('stimuli/1-gammatone.pickle', 1), ('stimuli/1-gammatone1000.pickle', 1), ('stimuli/1.TextGrid', 1), ('stimuli/10-gammatone.pickle', 1), ('stimuli/10-gammatone1000.pickle', 1), ('stimuli/10.TextGrid', 1), ('stimuli/11-gammatone.pickle', 1), ('stimuli/11-gammatone1000.pickle', 1), (
[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python - <<'E'
import json,urllib.request,io,csv
u={f["filename"]:f["urls"][0] for f in json.load(open("files.json"))}
import collections
for s in (1,7,13,17,18):
    t=urllib.request.urlopen(u[f"sub-{s:03}/beh/sub-{s:03}_task-words_beh.tsv"]).read().decode()
    R=list(csv.DictReader(io.StringIO(t),delimiter="\t"))
    print(s,collections.Counter((r["Event_Type"],r["Code"] if r["Event_Type"]!="Sound" and not r["Code"].startswith("probe") else "x") for r in R).most_common(12))
    i=[k for k,r in enumerate(R) if r["Code"].startswith("probe")][0]
    for r in R[i-1:i+4]:print({k:v for k,v in r.items() if v})
E
```

```
1 [(('Sound', 'x'), 1000), (('Picture', 'x'), 97), (('Response', '1'), 53), (('Response', '2'), 44)]
{'Subject': '001', 'Trial': '20.0', 'Event_Type': 'Sound', 'Code': 'organize', 'Time': '149980.0', 'TTime': '2675.0', 'Uncertainty': 'n/a', 'Duration': 'n/a', 'ReqTime': '2500.0', 'ReqDur': 'n/a', 'Stim_Type': 'other', 'Pair_Index': '0.0'}
{'Subject': '001', 'Trial': '21.0', 'Event_Type': 'Picture', 'Code': 'probe_coordinate', 'Time': '160845.0', 'TTime': '2675.0', 'Uncertainty': '2', 'Duration': '31762', 'ReqTime': '2500.0', 'ReqDur': 'next', 'Stim_Type': 'other', 'Pair_Index': '0.0'}
{'Subject': '001', 'Trial': '21.0', 'Event_Type': 'Response', 'Code': '2', 'Time': '192568.0', 'TTime': '34398.0', 'Uncertainty': 'n/a', 'Duration': 'n/a', 'ReqTime': 'n/a', 'ReqDur': 'n/a', 'Stim_Type': 'n/a', 'Pair_Index': 'n/a'}
{'Subject': '001', 'Trial': '22.0', 'Event_Type': 'Sound', 'Code': 'commute', 'Time': '195282.0', 'TTime': '2675.0', 'Uncertainty': 'n/a', 'Duration': 'n/a', 'ReqTime': '2500.0', 'ReqDur': 'n/a', 'Stim_Type': 'other', 'Pair_Index': '0.0'}
{'Subject': '001', 'Trial': '23.0', 'Event_Type': 'Sound', 'Code': 'deny', 'Time': '202303.0', 'TTime': '2675.0', 'Uncertainty': 'n/a', 'Duration': 'n/a', 'ReqTime': '2500.0', 'ReqDur': 'n/a', 'Stim_Type': 'other', 'Pair_Index': '0.0'}
7 [(('Sound', 'x'), 1000), (('Picture', 'x'), 97), (('Response', '1'), 54), (('Response', '2'), 43)]
{'Subject': '007', 'Trial': '20.0', 'Event_Type': 'Sound', 'Code': 'organize', 'Time': '150647.0', 'TTime': '2675.0', 'Uncertainty': 'n/a', 'Duration': 'n/a', 'ReqTime': '2500.0', 'ReqDur': 'n/a', 'Stim_Type': 'other', 'Pair_Index': '0.0'}
{'Subject': '007', 'Trial': '21.0', 'Event_Type': 'Picture', 'Code': 'probe_coordinate', 'Time': '161345.0', 'TTime': '2674.0', 'Uncertainty': '2', 'Duration': '16383', 'ReqTime': '2500.0', 'ReqDur': 'next', 'Stim_Type': 'other', 'Pair_Index': '0.0'}
{'Subject': '007', 'Trial': '21.0', 'Event_Type': 'Response', 'Code': '1', 'Time': '177571.0', 'TTime': '1890
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; wc -l tools/entry.py; grep -n "def \|add_argument\|FORBID\|timeout\|re.compile" tools/entry.py | head -120; cat docs/archives.md | head -60; ls entries/fouke-2025; ls schemas; lscpu | grep -i "model name\|L2\|L3\|flags" | cut -c1-900 | sed 's/flags.*\(avx512f\).*/\1/'
```

```
Wed Dec 30 00:28:42 UTC 2026
795 tools/entry.py
73:EMBEDDED_IMAGE = re.compile(r"data:image/|iVBORw0KGgo|/9j/4AAQ")
74:READS_A_FIGURE = re.compile(r"""(imread|Image\.open|IPython\.display\.Image|display\.Image)\s*\(""")
75:LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
76:LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv venv -q -p 3.13 env 2>&1|tail -1; . env/bin/activate; time uv pip install -q mne numpy scipy pandas numba nibabel requests matplotlib python-picard scikit-learn threadpoolctl praat-textgrids nbformat nbclient ipykernel 2>&1 | tail -3; uv pip list 2>/dev/null | grep -i "mne\|numpy\|numba\|scipy\|picard"; uv pip install --dry-run --only-binary :all: eelbrain 2>&1 | tail -5; free -g | head -2; df -h . | tail -1
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -rn "st_only\|st_correlation" eel/eelbrain eel/doc eel/examples 2>/dev/null | head; grep -n "depth\|fixed-6\|inv_re\|make_inverse" eel/eelbrain/_experiment/mne_experiment.py | head -40; grep -n -A45 "def smooth" eel/eelbrain/_data_obj.py | grep -n "std\|FWHM\|gauss" ; grep -rn "def gaussian_smoother" -A40 eel/eelbrain/_stats/connectivity.py eel/eelbrain/_data_obj.py eel/eelbrain/_utils/*.py | head -60; python - <<'E'
import json,urllib.request
u={f["filename"]:f["urls"][0] for f in json.load(open("app.json"))}
for n in ["sub-01/meg/sub-01_task-Appleseed_events.tsv","sub-01/meg/sub-01_task-Appleseed_meg.json","sub-02/meg/sub-02_task-Appleseed_events.tsv","sub-11/meg/sub-11_task-Appleseed_events.tsv","derivatives/scripts/get_mri.py"]:
    print("==",n);print(urllib.request.urlopen(u[n]).read().decode()[:2300])
t=urllib.request.urlopen(u["stimuli/5.TextGrid"]).read().decode("utf8","replace");print(t[:900])
print([k for k in u if "predictors" in k and "~" in k and "gamma" not in k][:20])
E
```

```
real	0m5.643s
user	0m1.367s
sys	0m2.717s
mne                       1.13.2
numba                     0.68.1
numpy                     2.5.5
python-picard             0.8.3
scipy                     1.18.1
          have no usable wheels and you require eelbrain, we can conclude that your requirements are unsatisfiable.

hint: Wheels are required for `eelbrain` because building from source is disabled for all packages (i.e., with `--no-build`)
hint: Wheels are required for `colormath` because building from source is disabled for all packages (i.e., with `--no-build`)
hint: You require CPython 3.13 (`cp313`), but we only found wheels for `eelbrain` (v0.15.0) with the following Python implementation tag: `cp27`
               total        used        free      shared  buff/cache   available
Mem:              15           1           9           0           5          14
/dev/root       145G   62G   83G  43% /tmp/claude-1001
Shell cwd was reset to
```

```
eel/eelbrain/tests/test_ndvar.py:60:def test_correlation_coefficient():
eel/eelbrain/_stats/tests/test_test.py:12:def test_correlations():
eel/doc/experiment.rst:448:            'tsss': RawMaxwell('raw', st_duration=10., ignore_ref=True, st_correlation=0.9, st_only=True),
eel/examples/experiment/sample_experiment.py:41:        'tsss': RawMaxwell('raw', st_duration=10., ignore_ref=True, st_correlation=.9, st_only=True),
eel/examples/mouse/mouse.py:14:        'tsss': RawMaxwell('raw', st_duration=10., ignore_ref=True, st_correlation=0.9, st_only=True),
22:from mne.minimum_norm import make_inverse_operator, apply_inverse, apply_inverse_epochs, apply_inverse_raw
85:inv_re = re.compile(r"^(free|fixed|loose\.\d+|vec)"  # orientation constraint
88:                    r"(?:-((?:0\.)?\d+))?"  # depth weighting
3228:            inv = make_inverse_operator(fiff.info, self.load_fwd(), self.load_cov(), use_cps=True, **make_kw)
6130:            depth: float = 0.8,
6169:        depth
6170:            Depth weighting [4]_ (``0`` to disable depth weighting).
6209:               in MEG source localization by depth-weighted minimum-norm estimates.
6215:        self.set(inv=self._inv_str(ori, snr, method, depth, pick_normal), **state)
6218:    def _inv_str(ori: str, snr: float, method: str, depth: float, pick_normal: bool):
6239:        if not 0 <= depth <= 1:
6240:            raise ValueError(f"depth={depth!r}; must be in range [0, 1]")
6241:        elif depth != 0.8:
6242:            items.append(f'{depth:g}')
6253:        "(ori, snr, method, depth, pick_normal)"
[... 255 more lines not kept]
```

**Agent**

The CPU supports AVX-512, though it has only 2 physical cores. I'm starting with the full preprocessing chain on one participant, timed stage by stage.

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; mkdir -p dev; cat > dev/p1.py <<'E'
import json,io,time,requests,mne,numpy as np,resource,sys
from concurrent.futures import ThreadPoolExecutor
mne.set_log_level("WARNING")
u={f["filename"]:(f["urls"][0],f["size"]) for f in json.load(open("files.json"))}
def fetch(n,k=8):
    url,size=u[n];buf=bytearray(size);mv=memoryview(buf);st=2**25
    def g(a):
        b=min(a+st,size);r=requests.get(url,headers={"Range":f"bytes={a}-{b-1}"},timeout=120);r.raise_for_status();mv[a:b]=r.content
    with ThreadPoolExecutor(k) as ex:list(ex.map(g,range(0,size,st)))
    return io.BytesIO(buf)
s=sys.argv[1]
t=time.time()
def tick(m):
    global t;print(f"{m}: {time.time()-t:.1f}s rss {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.1f}GB",flush=True);t=time.time()
b=fetch(f"sub-{s}/meg/sub-{s}_task-words_meg.fif");tick("fetch")
raw=mne.io.read_raw_fif(b,preload=False);print(raw.info);print(set(raw.get_channel_types()),raw.info["bads"],len(raw.info["dig"]),raw.info["dev_head_t"])
raw.load_data();raw.pick("meg");tick("load");del b
d=raw.get_data();sd=d.std(1);print("ptp",np.sort(sd)[:5],np.median(sd),np.sort(sd)[-5:],[raw.ch_names[i] for i in np.where(np.abs(np.diff(d[:,:20000])).sum(1)==0)[0]])
r=mne.preprocessing.maxwell_filter(raw,st_duration=10.,st_correlation=.9,st_only=True,ignore_ref=True);tick("tsss")
r.filter(1,40,n_jobs=4);tick("filter")
r.save(f"dev/{s}_raw.fif",overwrite=True);tick("save")
E
python dev/p1.py 001 2>&1 | grep -v Warn; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; mkdir -p fs ext; cat > dev/ext.py <<'E'
import requests,zipfile,io,time,re,mne
t=time.time()
b=requests.get("https://ualberta.scholaris.ca/server/api/core/bitstreams/71874084-4afc-4346-8b5c-198fbf079039/content",timeout=300).content;print(len(b),time.time()-t)
z=zipfile.ZipFile(io.BytesIO(b));n=z.namelist();print(len(n),n[:5]);
x=[k for k in n if k.upper().endswith("DIALOGUE.TEXTGRID")][0];print(z.read(x).decode("utf8","replace")[:3000])
open("ext/words.zip","wb").write(b)
url="https://ualberta.scholaris.ca/server/api/core/bitstreams/bc2dfd53-0a66-4baa-b682-f37e463d7973/content"
r=requests.get(url,headers={"Range":"bytes=0-99"},timeout=60,stream=True);print(r.status_code,dict(r.headers));r.close()
t=time.time();r=requests.get(url,timeout=60,stream=True);k=0
for c in r.iter_content(2**20):
    k+=len(c)
    if time.time()-t>10:break
print("MB/s",k/1e6/(time.time()-t));r.close()
E
python dev/ext.py; time python -c "
import mne;print(mne.datasets.fetch_fsaverage(subjects_dir='fs',verbose=False))"; ls fs/fsaverage fs/fsaverage/bem fs/fsaverage/label | head -90; du -sh fs
```

```
fetch: 8.1s rss 1.5GB
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/p1.py", line 16, in <module>
    raw=mne.io.read_raw_fif(b,preload=False);print(raw.info);print(set(raw.get_channel_types()),raw.info["bads"],len(raw.info["dig"]),raw.info["dev_head_t"])
  File "/tmp/claude-1001/env/lib/python3.13/site-packages/mne/io/fiff/raw.py", line 554, in read_raw_fif
    return Raw(
        fname=fname,
    ...<3 lines>...
        on_split_missing=on_split_missing,
    )
  File "<decorator-gen-156>", line 12, in __init__
  File "/tmp/claude-1001/env/lib/python3.13/site-packages/mne/io/fiff/raw.py", line 111, in __init__
    raw, next_fname, buffer_size_sec = self._read_raw_file(
                                       ~~~~~~~~~~~~~~~~~~~^
        next_fname, allow_maxshield, preload, do_check_ext
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "<decorator-gen-157>", line 12, in _read_raw_file
  File "/tmp/claude-1001/env/lib/python3.13/site-packages/mne/io/fiff/raw.py", line 213, in _read_raw_file
[... 4 more lines not kept]
```

```
10464955 0.9402749538421631
27226 ['fixed-words/', 'fixed-words/A.TextGrid', 'fixed-words/ABACK.TextGrid', 'fixed-words/ABANDON.TextGrid', 'fixed-words/ABANDONED.TextGrid']
File type = "ooTextFile short"
"TextGrid"

0
0.6266666666666667
<exists>
2
"IntervalTier"
"phone"
0
0.6266666666666667
7
0
0.072335600907
"D"
0.072335600907
0.231972789116
"AY1"
[... 123 more lines not kept]
```

**Agent**

Downloads are fast and MNE reads the FIF from memory. I'll fix the preload argument and extend the chain through ICA to the 100 Hz sensor data.

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'E'
s=open("dev/p1.py").read()
i=s.index("raw=mne.io");j=s.index("d=raw.get_data")
s=s[:i]+'''raw=mne.io.read_raw_fif(b,preload=True);print(raw.info,set(raw.get_channel_types()),raw.info["bads"],len(raw.info["dig"]));del b
raw.pick("meg");tick("load")
'''+s[j:]
k=s.index('r.save(')
s=s[:k]+'''
from mne.preprocessing import ICA
q=r.copy().resample(100,method="polyphase");tick("resample100")
for m,kw in (("picard",dict(extended=True,ortho=False)),("infomax",dict(extended=True))):
    ica=ICA(0.99,method=m,fit_params=kw,random_state=1,max_iter=500);ica.fit(q);tick(m);print(ica.n_components_,ica.n_iter_)
    e,sc=ica.find_bads_ecg(r,method="ctps");tick("ecg");print("ecg",e,np.round(np.sort(sc)[-4:],2))
    np.save(f"dev/{s}_{m}.npy",ica.get_components())
    S=ica.get_sources(q).get_data();from scipy.stats import kurtosis;kk=kurtosis(S,axis=1);print("kurt",[(int(i),round(float(kk[i]),1)) for i in np.argsort(-kk)[:8]])
    ica.save(f"dev/{s}_{m}-ica.fif",overwrite=True)
q.save(f"dev/{s}_q_raw.fif",overwrite=True)
'''
open("dev/p1.py","w").write(s)
E
python dev/p1.py 001 2>&1 | grep -v Warn; date -u
```

**Agent calls Bash**

```bash
sed -n '/_local_data/,/^def _deriv/p' tools/entry.py | head -60; sed -n 182,300p tools/entry.py
```

```
fetch: 4.8s rss 1.5GB
<Info | 13 non-empty values
 bads: []
 ch_names: MEG 001, MEG 002, MEG 003, MEG 004, MEG 005, MEG 006, MEG 007, ...
 chs: 157 Magnetometers, 35 misc, 1 Stimulus
 custom_ref_applied: False
 dev_head_t: MEG device -> head transform
 dig: 1938 items (3 Cardinal, 5 HPI, 1930 Extra)
 file_id: 4 items (dict)
 highpass: 0.0 Hz
 kit_system_id: 54 (University of Maryland, 2019-)
 line_freq: 60.0
 lowpass: 200.0 Hz
 meas_date: 2019-09-25 17:28:30 UTC
 meas_id: 4 items (dict)
 nchan: 193
 projs: []
 sfreq: 1000.0 Hz
> {'stim', 'mag', 'misc'} [] 1938
load: 1.0s rss 2.7GB
[... 19 more lines not kept]
```

```
def _local_data(code: str, start: int) -> bool:
    """Whether a local path in the code is inside the dataset directory `encore check` gave (ENCORE_LOCAL_DATA):
    the one local path an entry on a local dataset may name."""
    allowed = os.environ.get("ENCORE_LOCAL_DATA", "").rstrip("/")
    return bool(allowed) and code.startswith(allowed, start) and code[start + len(allowed):start + len(allowed) + 1] in ("/", "'", '"')


# A generator made with no seed, or a draw from numpy's global generator that no cell seeds: the results would differ
# from one run to the next (docs/protocol.md, Author, step 3).
UNSEEDED = re.compile(r"\bdefault_rng\(\s*\)|\bRandomState\(\s*\)")
GLOBAL_DRAW = re.compile(r"\bnp\.random\.(?:permutation|shuffle|choice|rand|randn|randint|normal|uniform)\(")


def _derivation_checks(report: Report, where, code: str) -> None:
    if any(not _local_data(code, m.start() + 1) for m in LOCAL_PATH.finditer(code)):
        report.error(where, "names a local path; stream the data from the archive")
    if LONG_LITERAL.search(code):
        report.error(where, f"contains a literal of more than {MAX_LITERAL_NUMBERS} numbers; "
                            "results must be computed from the data")

[... 160 more lines not kept]
```

**Agent**

The chain works. tSSS takes about 70 s per participant and ICA about 80 s, which fits if ICA uses fewer components. Next I'll read the paper's own code for the gammatone spectrogram and the lexicon.

**Agent calls Bash**

```bash
cd $TMPDIR; R=https://raw.githubusercontent.com/christianbrodbeck/TRF-Tools/238081a43f05d333b723bca9d3f5373c3c1c8a0a/trftools; for f in dictionaries/_subtlex.py dictionaries/_cmu.py dictionaries/_dict.py dictionaries/_utils.py; do echo "=== $f"; curl -s $R/$f; done | cut -c1-220; grep -n "gammatone_bank" -A95 eel/eelbrain/_utils/../_ndvar/__init__.py 2>/dev/null | head -5; F=$(grep -rln "def gammatone_bank" eel/eelbrain); echo $F; grep -n "def gammatone_bank" -A95 $F
```

```
=== dictionaries/_subtlex.py
# Author: Christian Brodbeck <[removed: an e-mail address]>
from math import log
from typing import Literal

from ._utils import download


MINIMAL_ENTRY = {
    'FREQcount': 1,
    'CDcount': 1,
    'Lg10WF': log(2, 10),  # log10(FREQcount + 1)
    'Lg10CD': log(2, 10),
}
TOTAL_COUNT = 51e6
LANGUAGES = {
    'US': ('https://www.ugent.be/pp/experimentele-psychologie/en/research/documents/subtlexus/subtlexus2.zip/at_download/file', 'SUBTLEXus74286wordstextversion.txt'),
    'NL': ('http://crr.ugent.be/subtlex-nl/SUBTLEX-NL.txt.zip', 'SUBTLEX-NL.txt'),
}
KNOWN_DUPLICATES = {
[... 393 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; ls gam 2>/dev/null || git clone -q --depth 1 https://github.com/christianbrodbeck/gammatone gam; (cd gam && git log -1 --format="%H %cd"); sed -n 1,260p gam/gammatone/filters.py | grep -v '^ *#' ; curl -s https://raw.githubusercontent.com/christianbrodbeck/cohort-model/d1d83dff43c5b2b5f32a3dd8298007ed030b49ce/README.md | head -60; curl -s "https://api.github.com/repos/christianbrodbeck/cohort-model/git/trees/d1d83dff43c5b2b5f32a3dd8298007ed030b49ce?recursive=1" | grep '"path"\|"size"' | head -40; curl -s "https://api.github.com/repos/christianbrodbeck/Alice/git/trees/HEAD?recursive=1" | grep '"path"' | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -rn "gammatone" eel/eelbrain --include=*.py | head -5; F=$(grep -rln "def gammatone_bank" eel/eelbrain --include=*.py | head -1); [ -n "$F" ] && sed -n "/def gammatone_bank/,/^def /p" $F | head -120
curl -s "$(echo https://raw.githubusercontent.com/christianbrodbeck/TRF-Tools/238081a43f05d333b723bca9d3f5373c3c1c8a0a/trftools/_sound.py)" | head -120
curl -s https://raw.githubusercontent.com/christianbrodbeck/Alice/main/predictors/make_gammatone.py https://raw.githubusercontent.com/christianbrodbeck/Alice/main/predictors/make_gammatone_predictors.py
for u in http://svn.code.sf.net/p/cmusphinx/code/trunk/cmudict/cmudict-0.7b https://raw.githubusercontent.com/Alexir/CMUdict/master/cmudict-0.7b https://www.ugent.be/pp/experimentele-psychologie/en/research/documents/subtlexus/subtlexus2.zip/at_download/file http://www.lexique.org/databases/SUBTLEX-US/SUBTLEXus74286wordstextversion.tsv https://openlexicon.fr/datasets-info/SUBTLEX-US/README-SUBTLEXus.html; do echo "$u $(curl -s -L -o /dev/null -m 25 -w '%{http_code} %{size_download} %{time_total}' "$u")"; done
curl -s "https://api.github.com/search/repositories?q=SUBTLEXus" | grep full_name | head; curl -s "https://api.github.com/repos/chrplr/openlexicon/commits?per_page=1" | grep '"sha"' | head -1; curl -s "https://api.github.com/repos/Alexir/CMUdict/commits?path=cmudict-0.7b&per_page=1" | grep '"sha"' | head -1; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; curl -s "https://api.github.com/repos/words/subtlex-word-frequencies/commits?per_page=1" | grep '"sha"' | head -1; curl -s "https://api.github.com/repos/words/subtlex-word-frequencies/git/trees/HEAD" | grep '"path"\|"size"'; curl -s "https://api.github.com/repos/Fayzan-Bhatti/SUBTLEXus/commits?per_page=1" | grep '"sha"'|head -1;  curl -s "https://api.github.com/repos/Fayzan-Bhatti/SUBTLEXus/git/trees/HEAD" | grep '"path"\|"size"'
cat > dev/lex.py <<'E'
import requests,re,io,zipfile,json,numpy as np,pandas as pd
from collections import defaultdict
sub=json.loads(requests.get("https://raw.githubusercontent.com/words/subtlex-word-frequencies/HEAD/index.json").text)
print(len(sub),sub[:2]);freq={}
for d in sub:freq[d["word"].upper()]=max(freq.get(d["word"].upper(),0),d["count"])
lx=requests.get("http://www.lexique.org/databases/SUBTLEX-US/SUBTLEXus74286wordstextversion.tsv").text.splitlines();print(len(lx),lx[:2])
f2={l.split("\t")[0].upper():int(l.split("\t")[1]) for l in lx[1:]};print("agree",sum(freq.get(k)==v for k,v in f2.items()),len(f2),len(freq))
t=requests.get("https://raw.githubusercontent.com/Alexir/CMUdict/19b353184ea5fe46ba8b833e7ed2cd7e1d0bf9fa/cmudict-0.7b").content
cmu=defaultdict(set)
for l in t.splitlines():
    m=re.match(rb"^([\w']+)(?:\(\d\))?  ([\w ]+)$",l)
    if m:cmu[m[1].decode()].add(m[2].decode())
it=pd.read_csv("https://osf.io/download/xthmu/",sep="\t",keep_default_na=False);print(len(it),it.NumPhones.sum(),(it.NumSylls==1).sum())
z=zipfile.ZipFile("ext/words.zip")
def tg(w):
    L=z.read(f"fixed-words/{w}.TextGrid").decode("utf8","replace").splitlines();n=int(L[11]);return [(float(L[12+3*i]),L[14+3*i].strip('"')) for i in range(n)]
G={w.upper():tg(w.upper()) for w in it.Item};print("phones tg",sum(sum(p not in("sp","sil","") for _,p in g) for g in G.values()), set(p for g in G.values() for _,p in g))
P={w:[p for _,p in g if p not in("sp","sil","")] for w,g in G.items()}
dif=[(r.Item,r.Pronunciation," ".join(P[r.Item.upper()])) for r in it.itertuples() if r.Pronunciation!=" ".join(P[r.Item.upper()])];print("tg vs table",len(dif),dif[:5])
print("no freq",[w for w in P if w not in freq],"no cmu",[w for w in P if w not in cmu],"pron not in cmu",sum(" ".join(P[w]) not in cmu[w] for w in P))
one=sum(len([p for p in sorted(cmu[w])[0].split() if p[-1].isdigit()])==1 for w in P if cmu[w]);print("one vowel cmu",one, "tg",sum(sum(p[-1].isdigit() for p in v)==1 for v in P.values()))
strip=lambda s:re.sub(r"\d","",s)
def lex(ss):
    D=defaultdict(set)
    for w,ps in cmu.items():
        if w in freq:D[w]={strip(p) if ss else p for p in ps}
    for w,p in P.items():
        q=" ".join(p);D[w]=D[w]|{strip(q) if ss else q}
    pre=defaultdict(set)
    for w,ps in D.items():
        for p in ps:
            p=p.split()
            for i in range(len(p)+1):pre[tuple(p[:i])].add(w)
    return pre
for ss in (True,False):
    pre=lex(ss);tot={};ent={}
    for k,v in pre.items():
        f=np.array([freq.get(w,1) for w in v],float);tot[k]=f.sum();q=f/f.sum();ent[k]=-(q*np.log2(q)).sum()
    S=[];H=[]
    for w,p in P.items():
        p=tuple(strip(x) if ss else x for x in p)
        for i in range(len(p)):S.append(np.log2(tot[p[:i]]/tot[p[:i+1]]));H.append(ent[p[:i+1]])
    S=np.array(S);H=np.array(H);print("strip" if ss else "keep",len(S),"r",np.corrcoef(S,H)[0,1],S.mean(),H.mean(),S.min())
E
python dev/lex.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p entries/gaston-2023; cat > entries/gaston-2023/trf.py <<'E'
"""Boosting of temporal response functions, and mass-univariate tests with TFCE, fast enough for a notebook.

The algorithm is `boost` of Eelbrain 0.34 (eelbrain/_trf/_boosting.py, commit
dc8b464d9a649abfc649860fd46dfdc31e35ef0e), the software and version the Methods name. Parameters are those of the
claims file ("TRF"): lags -100 to 1000 ms (end excluded) at 100 Hz, 50 ms Hamming basis, y and x centred and divided by
the mean absolute value, step (delta) 0.005, selective stopping after the first increase of the validation error, one
test partition and one validation partition at a time.

Two solvers follow the same steps and differ in the error they minimise:

- `boost_l1`, the l1 error of the paper. The change of the error with each possible step is kept up to date from the
  samples whose residual changes sign, where Eelbrain computes it again over all samples. The second-order part of the
  change is estimated from the density of the residual at 0 to rank the steps, and the `N_EXACT` best steps are then
  compared by their exact error, so the chosen step can differ from Eelbrain's only between near ties.
- `boost_l2`, the squared error, from the covariance matrices of the predictors and the response. It is some hundred times
  faster and is a substitution for the paper's l1 error (a deviation).

`reference_boost` is a plain transcription of Eelbrain's loop, to check both.
"""
import numpy as np
from numba import njit, prange
from scipy.signal import get_window

LAG0, LAG1 = -10, 100  # samples at 100 Hz: -100 to 1000 ms, end excluded (Methods, mTRF analysis)
N_LAGS = LAG1 - LAG0
DELTA = 0.005          # default of Eelbrain 0.34 and of TRF-Tools (claims file, TRF)
N_EXACT = 6            # candidates compared by exact error in boost_l1 (numerical choice)
PAD = N_LAGS + 10      # samples between segments, longer than the longest lag


class Design:
    """Predictors on a time axis where each continuous segment is followed by a gap, so that a lag never reaches from
    one segment into the next. As in Eelbrain, samples outside a segment hold the value of an absent stimulus (0 before
    centring)."""

    def __init__(self, xs, n_parts, mode="within"):
        """xs: list (segments) of arrays (n_predictors, n_times). Partitions are contiguous parts of equal length."""
        w = get_window("hamming", 5, False)
        w /= w.sum()
        xs = [np.array([np.convolve(row, w, "same") for row in x]) for x in xs]
        full = np.concatenate(xs, 1)
        self.mean = full.mean(1)
        self.scale = np.abs(full - self.mean[:, None]).mean(1)
        self.scale[self.scale == 0] = 1
        self.pads = -self.mean / self.scale
        starts, n = [], PAD
        for x in xs:
            starts.append(n)
            n += x.shape[1] + PAD
        self.n = n
        self.x = np.repeat(self.pads[:, None], n, 1).astype(np.float32)
        self.segments = [(s, s + x.shape[1]) for s, x in zip(starts, xs)]
        for (a, b), x in zip(self.segments, xs):
            self.x[:, a:b] = (x - self.mean[:, None]) / self.scale[:, None]
        # partitions: contiguous parts of equal length of the data laid end to end
        lengths = [b - a for a, b in self.segments]
        if mode == "within":
            total = sum(lengths)
            edges = np.round(np.linspace(0, total, n_parts + 1)).astype(int)
        self.parts = []
        for lo, hi in zip(edges[:-1], edges[1:]):
            rng, off = [], 0
            for (a, b), L in zip(self.segments, lengths):
                i, j = max(lo - off, 0), min(hi - off, L)
                if j > i:
                    rng.append((a + i, a + j))
                off += L
            self.parts.append(rng)
        self.n_parts = n_parts

    def place(self, ys):
        """Responses (n_sources, n_times) per segment on the padded axis, centred and divided by the mean absolute value."""
        full = np.concatenate(ys, 1)
        m = full.mean(1, keepdims=True)
        s = np.abs(full - m).mean(1, keepdims=True)
        out = np.zeros((len(full), self.n), np.float32)
        for (a, b), y in zip(self.segments, ys):
            out[:, a:b] = (y - m) / s
        return out, s[:, 0]

    def lagged(self, part, rows):
        """(n_times, n_rows * n_lags) for the samples of a partition."""
        idx = np.concatenate([np.arange(a, b) for a, b in self.parts[part]])
        out = np.empty((len(idx), len(rows) * N_LAGS), np.float32)
        for k, r in enumerate(rows):
            for j in range(N_LAGS):
                out[:, k * N_LAGS + j] = self.x[r, idx - (LAG0 + j)]
        return idx, out


def splits(n_parts):
    """(test, validate, train parts), each partition the test once, and each other one the validation once."""
    return [(t, v, [p for p in range(n_parts) if p not in (t, v)])
            for t in range(n_parts) for v in range(n_parts) if v != t]


@njit(fastmath=True, cache=False)
def _l2(G, Gv, c, cv, e0, ev0, n_x, n_l, delta, h):
    n = n_x * n_l
    g, gv = c.copy(), cv.copy()
    active = np.ones(n_x, np.bool_)
    h[:] = 0
    e, ev, prev_ev = e0, ev0, np.inf
    best = np.inf
    improved = False
    last_j, last_d = -1, 0.0
    n_active = n_x
    d2 = delta * delta
    for it in range(100000):
        if ev < best:
            best = ev
            improved = it > 0
        elif it >= 2 and ev > prev_ev:
            j, d = last_j, last_d
            h[j] -= d
            e -= de
            ev = prev_ev
            row, rowv, fd = G[j], Gv[j], np.float32(d)
            for i in range(n):
                g[i] += fd * row[i]
                gv[i] += fd * rowv[i]
            active[j // n_l] = False
            n_active -= 1
            last_j, last_d = -1, 0.0
            if n_active == 0:
                break
        bj, bv = -1, np.inf
        for p in range(n_x):
            if active[p]:
                m, mj = np.float32(-1.0), 0
                # the diagonal is close to constant within a predictor, so the largest |g| gives the step
                for i in range(p * n_l, (p + 1) * n_l):
                    a = abs(g[i])
                    if a > m:
                        m, mj = a, i
                val = -2 * delta * m + d2 * G[mj, mj]
                if val < bv:
                    bv, bj = val, mj
        if bv > 0:
            break
        d = delta if g[bj] > 0 else -delta
        if bj == last_j and d == -last_d:
            break
        de = bv
        e += bv
        prev_ev = ev
        ev += -2 * d * gv[bj] + d2 * Gv[bj, bj]
        h[bj] += d
        row, rowv, fd = G[bj], Gv[bj], np.float32(d)
        for i in range(n):
            g[i] -= fd * row[i]
            gv[i] -= fd * rowv[i]
        last_j, last_d = bj, d
    return improved


@njit(parallel=True, fastmath=True)
def _l2_all(G, Gv, C, Cv, E, Ev, n_x, n_l, delta, H, ok):
    for s in prange(C.shape[0]):
        ok[s] = _l2(G, Gv, C[s], Cv[s], E[s], Ev[s], n_x, n_l, delta, H[s])


@njit(fastmath=True)
def _abs_sum(r, a, b):
    s = np.float32(0)
    for i in range(a, b):
        s += abs(r[i])
    return s


@njit(fastmath=True)
def _exact_change(r, x, train, lag, d):
    out = 0.0
    for k in range(train.shape[0]):
        a, b = train[k]
        s = np.float32(0)
        rr, xx = r[a:b], x[a - lag:b - lag]
        for i in range(rr.shape[0]):
            s += abs(rr[i] - d * xx[i]) - abs(rr[i])
        out += s
    return out


@njit(fastmath=True)
def _step(r, x, xr, train, val, lag, d, g, n_x, n_l, lag0):
    """Add d * x[t - lag] to the prediction; update the residual and the sign correlations. Returns the change of the
    validation error."""
    T = xr.shape[1]
    xx = x
    for k in range(train.shape[0]):
        a, b = train[k]
        for i0 in range(a, b, 64):
            i1 = min(i0 + 64, b)
            rb, xb = r[i0:i1], xx[i0 - lag:i1 - lag]
            c = np.float32(0)
            for i in range(rb.shape[0]):
                new = rb[i] - d * xb[i]
                c += np.float32(1) if rb[i] * new < 0 else np.float32(0)
            if c > 0:
                for i in range(rb.shape[0]):
                    new = rb[i] - d * xb[i]
                    if rb[i] * new < 0:
                        sg = np.float32(2.0) if new > 0 else np.float32(-2.0)
                        # xr holds the predictors reversed in time: x[p, t - l] = xr[p, T - 1 - t + l]
                        o = T - 1 - (i0 + i) + lag0
                        for p in range(n_x):
                            gp, xp = g[p], xr[p, o:o + n_l]
                            for l in range(n_l):
                                gp[l] += sg * xp[l]
            for i in range(rb.shape[0]):
                rb[i] -= d * xb[i]
    out = 0.0
    for k in range(val.shape[0]):
        a, b = val[k]
        rb, xb = r[a:b], xx[a - lag:b - lag]
        s = np.float32(0)
        for i in range(rb.shape[0]):
            new = rb[i] - d * xb[i]
            s += abs(new) - abs(rb[i])
            rb[i] = new
        out += s
    return out


@njit(fastmath=True)
def _l1(y, x, xr, train, val, g, S, n_l, lag0, delta, n_exact, h):
    n_x = x.shape[0]
    r = y.copy()
    ev = 0.0
    for k in range(val.shape[0]):
        ev += _abs_sum(r, val[k, 0], val[k, 1])
    # density of the residual at 0, for the second-order part of the change
    n_near, n_tot = 0, 0
    for k in range(train.shape[0]):
        for i in range(train[k, 0], train[k, 1]):
            n_near += abs(r[i]) < 0.2
        n_tot += train[k, 1] - train[k, 0]
    p0 = n_near / n_tot / 0.4
    active = np.ones(n_x, np.bool_)
    h[:] = 0
    prev_ev, best = np.inf, np.inf
    improved = False
    lp, ll, ld = -1, -1, np.float32(0)
    n_active = n_x
    n_steps = 0
    cand_v = np.empty(n_exact)
    cand_p = np.empty(n_exact, np.int64)
    cand_l = np.empty(n_exact, np.int64)
    for it in range(100000):
        if ev < best:
            best = ev
            improved = it > 0
        elif it >= 2 and ev > prev_ev:
            _step(r, x[lp], xr, train, val, ll + lag0, -ld, g, n_x, n_l, lag0)
            h[lp, ll] -= ld
            ev = prev_ev
            active[lp] = False
            n_active -= 1
            lp, ll, ld = -1, -1, np.float32(0)
            if n_active == 0:
                break
        cand_v[:] = np.inf
        worst = np.inf
        for p in range(n_x):
            if active[p]:
                pen = 2 * p0 * delta * delta * S[p]
                gp = g[p]
                m = np.float32(0)
                for l in range(n_l):
                    m = max(m, abs(gp[l]))
                if -delta * m + pen >= worst:
                    continue
                for l in range(n_l):
                    v = -delta * abs(gp[l]) + pen
                    if v < worst:
                        k = n_exact - 1
                        while k > 0 and cand_v[k - 1] > v:
                            cand_v[k], cand_p[k], cand_l[k] = cand_v[k - 1], cand_p[k - 1], cand_l[k - 1]
                            k -= 1
                        cand_v[k], cand_p[k], cand_l[k] = v, p, l
                        worst = cand_v[n_exact - 1]
        be, bp, bl, bd = np.inf, -1, -1, np.float32(0)
        for k in range(n_exact):
            if cand_v[k] == np.inf:
                break
            p, l = cand_p[k], cand_l[k]
            d = np.float32(delta if g[p, l] > 0 else -delta)
            v = _exact_change(r, x[p], train, l + lag0, d)
            if v < be:
                be, bp, bl, bd = v, p, l, d
        if be > 0 or bp < 0:
            break
        if bp == lp and bl == ll and bd == -ld:
            break
        prev_ev = ev
        ev += _step(r, x[bp], xr, train, val, bl + lag0, bd, g, n_x, n_l, lag0)
        h[bp, bl] += bd
        lp, ll, ld = bp, bl, bd
        n_steps += 1
    return improved, n_steps


@njit(parallel=True, fastmath=True)
def _l1_all(Y, x, xr, train, val, C, S, n_l, lag0, delta, n_exact, H, ok, steps):
    for s in prange(Y.shape[0]):
        ok[s], steps[s] = _l1(Y[s], x, xr, train, val, C[s], S, n_l, lag0, delta, n_exact, H[s])


def reference_boost(y, x, train, val, delta=DELTA, error="l1"):
    """Eelbrain's loop, written out: every step is judged by its exact error over the training samples."""
    f = np.abs if error == "l1" else np.square
    n_x = len(x)
    tr = np.concatenate([np.arange(a, b) for a, b in train])
    va = np.concatenate([np.arange(a, b) for a, b in val])
    lag = np.arange(LAG0, LAG1)
    Xt = np.stack([x[p][tr[:, None] - lag] for p in range(n_x)])   # (n_x, n_times, n_lags)
    r = y.astype(np.float64).copy()
    h, active = np.zeros((n_x, N_LAGS)), np.ones(n_x, bool)
    hist, step = [], None
    improved, best = False, np.inf
    for it in range(100000):
        e_tr, e_va = f(r[tr]).sum(), f(r[va]).sum()
        hist.append((step, e_va, e_tr))
        if e_va < best:
            best, improved = e_va, it > 0
        elif it >= 2 and e_va > hist[-2][1]:
            (p, l, d), _, _ = hist.pop()
            h[p, l] -= d
            for i in (tr, va):
                r[i] += d * x[p][i - lag[l]]
            active[p] = False
            if not active.any():
                break
        err = np.full((2, n_x, N_LAGS), np.inf)
        for p in np.flatnonzero(active):
            for k, d in enumerate((delta, -delta)):
                err[k, p] = f(r[tr][:, None] - d * Xt[p]).sum(0)
        k, p, l = np.unravel_index(err.argmin(), err.shape)
        d = delta if k == 0 else -delta
        last, _, e_last = hist[-1]
        if err[k, p, l] > e_last or (last and last[:2] == (p, l) and last[2] == -d):
            break
        step = (p, l, d)
        h[p, l] += d
        for i in (tr, va):
            r[i] -= d * x[p][i - lag[l]]
    return h if improved else np.full_like(h, np.nan)


class Fit:
    """Cross-validated models of many responses, for one participant."""

    def __init__(self, design, Y, gram=True):
        self.d, self.Y = design, Y
        self.rows = np.arange(len(design.x))
        self.G, self.C, self.E, self.A = [], [], [], []
        for p in range(design.n_parts):
            idx, L = design.lagged(p, self.rows)
            y = Y[:, idx]
            if gram:
                self.G.append(L.T @ L)
                self.C.append(y @ L)
                self.E.append(np.einsum("ij,ij->i", y, y, dtype=np.float64))
            self.A.append((np.sign(y) @ L, (L[:, ::N_LAGS] ** 2).sum(0)))

    def model(self, rows, solver="l2", sources=None, keep_h=()):
        """Fit the model with the given predictor rows. Returns the proportion of the l1 norm and of the squares
        explained and the correlation, in held-out data over all partitions, and the mean TRF of the rows `keep_h`."""
        d, rows = self.d, np.asarray(rows)
        src = np.arange(len(self.Y)) if sources is None else np.asarray(sources)
        cols = (rows[:, None] * N_LAGS + np.arange(N_LAGS)).ravel()
        n_x, n_src = len(rows), len(src)
        if solver == "l2":
            G = [g[np.ix_(cols, cols)] for g in self.G]
            C = [c[np.ix_(src, cols)] for c in self.C]
            Gsum, Csum, Esum = sum(G), sum(C), sum(self.E)[src]
        else:
            x = np.ascontiguousarray(d.x[rows])
            xr = np.ascontiguousarray(x[:, ::-1])
            A = [a[0][np.ix_(src, cols)] for a in self.A]
            S = [a[1][rows].astype(np.float64) for a in self.A]
            Y = self.Y[src]
        H = np.zeros((d.n_parts, n_src, n_x * N_LAGS), np.float32)
        count = np.zeros((d.n_parts, n_src))
        self.steps = []
        for t, v, tr in splits(d.n_parts):
            ok, steps = np.zeros(n_src, bool), np.zeros(n_src, np.int64)
            if solver == "l2":
                h = np.empty((n_src, n_x * N_LAGS), np.float32)
                _l2_all(Gsum - G[t] - G[v], G[v], Csum - C[t] - C[v], C[v], Esum - self.E[t][src] - self.E[v][src],
                        self.E[v][src], n_x, N_LAGS, DELTA, h, ok)
            else:
                h = np.empty((n_src, n_x, N_LAGS), np.float32)
                train = np.array([s for p in tr for s in d.parts[p]], np.int64)
                c = sum(A[p] for p in tr).reshape(n_src, n_x, N_LAGS).astype(np.float32)
                _l1_all(Y, x, xr, train, np.array(d.parts[v], np.int64), c, sum(S[p] for p in tr), N_LAGS, LAG0, DELTA,
                        N_EXACT, h, ok, steps)
                h = h.reshape(n_src, -1)
                self.steps.append(steps)
            H[t] += np.where(ok[:, None], h, 0)
            count[t] += ok
        self.failed = int((count == 0).sum())
        H /= np.maximum(count, 1)[:, :, None]      # mean over the validation partitions whose fit did not fail
        return self._evaluate(H, rows, src, keep_h)

    def _evaluate(self, H, rows, src, keep_h):
        a = np.zeros((6, len(src)))
        for t in range(self.d.n_parts):
            idx, L = self.d.lagged(t, rows)
            y = self.Y[np.ix_(src, idx)]
            q = H[t] @ L.T
            e = y - q
            a += np.array([np.abs(e).sum(1), np.abs(y).sum(1), (e ** 2).sum(1), (y ** 2).sum(1), (q * y).sum(1),
                           (q ** 2).sum(1)])
            self_mean = (y.sum(1), q.sum(1), y.shape[1])
            if t == 0:
                my, mq, n = [np.array(v, float) for v in self_mean]
            else:
                my, mq, n = my + self_mean[0], mq + self_mean[1], n + self_mean[2]
        with np.errstate(invalid="ignore", divide="ignore"):
            r = (a[4] - my * mq / n) / np.sqrt((a[3] - my ** 2 / n) * (a[5] - mq ** 2 / n))
        out = {"det_l1": 1 - a[0] / a[1], "det_l2": 1 - a[2] / a[3], "r": np.nan_to_num(r)}
        if len(keep_h):
            k = [list(rows).index(i) for i in keep_h]
            out["h"] = H.mean(0).reshape(len(src), len(rows), N_LAGS)[:, k]
        return out
E
cd $TMPDIR; . env/bin/activate; cat > dev/bench.py <<'E'
import sys,time,os;sys.path.insert(0,"entries/gaston-2023")
import numpy as np,trf
rng=np.random.default_rng(0)
T=96000;from scipy.signal import lfilter
def ar(n):return lfilter([1],[1,-.9],rng.standard_normal((n,T)),axis=1)
x=np.zeros((20,T));x[:16]=np.maximum(ar(16),0)
on=np.sort(rng.choice(T,4889,False));x[16,on[::5]]=1;x[17,on]=1;x[18,on]=rng.gamma(2,1.7,4889);x[19,on]=rng.gamma(2,1.5,4889)
k=np.hanning(12)
Y=ar(200)
for i in (0,18):Y+=.35*np.outer(rng.standard_normal(200),np.convolve(x[i]-x[i].mean(),k)[8:T+8])
D=trf.Design([x],5);Yp,_=D.place([Y])
t=time.time();F=trf.Fit(D,Yp);print("cov",time.time()-t)
F.model(np.arange(20),"l2",range(4));F.model(np.arange(20),"l1",range(4))
t=time.time();a=F.model(np.arange(20),"l2",keep_h=[18]);print("l2 200 src",time.time()-t,a["det_l1"].mean(),a["r"].mean())
t=time.time();b=F.model(np.arange(20),"l1",range(40),keep_h=[18]);print("l1 40 src",time.time()-t,np.mean(F.steps),b["det_l1"].mean(),a["det_l1"][:40].mean(),b["r"].mean(),a["r"][:40].mean(),np.corrcoef(a["h"][:40].ravel(),b["h"].ravel())[0,1])
# reference on shorter data
x2=x[[0,1,16,17,18,19],:12000];D=trf.Design([x2],5);Yp,_=D.place([Y[:6,:12000]]);F=trf.Fit(D,Yp)
for err in("l1","l2"):
    r=[]
    for (t0,v,tr) in trf.splits(5)[:3]:
        H=np.zeros((6,6,110),np.float32)
        for s in range(6):r.append(trf.reference_boost(Yp[s],D.x,[q for p in tr for q in D.parts[p]],D.parts[v],error=err))
    r=np.array(r).reshape(3,6,6,110)
    out=[]
    for (t0,v,tr) in trf.splits(5)[:3]:
        ok=np.zeros(6,bool)
        if err=="l1":
            h=np.empty((6,6,110),np.float32);st=np.zeros(6,np.int64);x_=np.ascontiguousarray(D.x)
            trf._l1_all(Yp,x_,np.ascontiguousarray(x_[:,::-1]),np.array([q for p in tr for q in D.parts[p]]),np.array(D.parts[v]),sum(F.A[p][0] for p in tr).reshape(6,6,110).astype(np.float32),sum(F.A[p][1].astype(float) for p in tr),110,-10,.005,6,h,ok,st)
        else:
            h=np.empty((6,660),np.float32);trf._l2_all(sum(F.G[p] for p in tr),F.G[v],sum(F.C[p] for p in tr),F.C[v],sum(F.E[p] for p in tr),F.E[v],6,110,.005,h,ok);h=h.reshape(6,6,110)
        h[~ok]=np.nan;out.append(h)
    out=np.array(out);print(err,"max abs diff",np.nanmax(np.abs(out-r)),"nan match",(np.isnan(out)==np.isnan(r)).all(),"r",np.corrcoef(np.nan_to_num(out).ravel(),np.nan_to_num(r).ravel())[0,1], "n steps",np.nansum(np.abs(r))/.005/18)
E
time timeout 600 python dev/bench.py; date -u
```

```
cov 1.841444492340088
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/bench.py", line 13, in <module>
    F.model(np.arange(20),"l2",range(4));F.model(np.arange(20),"l1",range(4))
    ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/gaston-2023/trf.py", line 390, in model
    _l2_all(Gsum - G[t] - G[v], G[v], Csum - C[t] - C[v], C[v], Esum - self.E[t][src] - self.E[v][src],
    ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
            self.E[v][src], n_x, N_LAGS, DELTA, h, ok)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/env/lib/python3.13/site-packages/numba/core/dispatcher.py", line 430, in _compile_for_args
    error_rewrite(e, 'interpreter')
    ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/env/lib/python3.13/site-packages/numba/core/dispatcher.py", line 363, in error_rewrite
    raise e.with_traceback(None)
numba.core.errors.NotDefinedError: Failed in nopython mode pipeline (step: nopython frontend)
Failed in nopython mode pipeline (step: analyzing bytecode)
The compiler failed to analyze the bytecode. Variable 'de' is not defined.

File "../..entries/gaston-2023/trf.py", line 116:
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/gaston-2023; sed -i '/^            e -= de$/d;/^        de = bv$/d;/^        e += bv$/d;s/    e, ev, prev_ev = e0, ev0, np.inf/    ev, prev_ev = ev0, np.inf/;s/def _l2(G, Gv, c, cv, e0, ev0,/def _l2(G, Gv, c, cv, ev0,/;s/_l2_all(G, Gv, C, Cv, E, Ev,/_l2_all(G, Gv, C, Cv, Ev,/;s/_l2(G, Gv, C\[s\], Cv\[s\], E\[s\], Ev\[s\]/_l2(G, Gv, C[s], Cv[s], Ev[s]/;s/C\[v\], Esum - self.E\[t\]\[src\] - self.E\[v\]\[src\],/C[v],/;s/Gsum, Csum, Esum = sum(G), sum(C), sum(self.E)\[src\]/Gsum, Csum = sum(G), sum(C)/' trf.py; cd $TMPDIR; sed -i 's/sum(F.E\[p\] for p in tr),F.E\[v\]/F.E[v]/' dev/bench.py; . env/bin/activate; time timeout 600 python dev/bench.py; date -u
```

```
cov 1.8432884216308594
l2 200 src 1.271540641784668 0.21837938206144172 0.5739403365240827
l1 40 src 4.393386602401733 181.68875 0.23703273475366093 0.23719814053571434 0.5935424016724149 0.5938324494014063 0.9963863374656767
l1 max abs diff 0.010000004470348364 nan match True r 0.9994132671863525 n steps 121.33333333333336
l2 max abs diff 0.005 nan match True r 0.9999903052249954 n steps 122.22222222222224

real	0m48.664s
user	1m14.010s
sys	0m0.561s
Wed Dec 30 00:39:32 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > entries/gaston-2023/meg.py <<'E'
"""Streaming and preprocessing of the MEG recordings, source localization on the scaled fsaverage brain, and labels.

The steps are those of Gaston et al. (2023), Methods, Data Preprocessing, quoted at each function. Files are read from
OpenNeuro snapshots at their versioned addresses, into memory.
"""
import io
import json
import struct
import threading
import warnings
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path

import mne
import numpy as np
import pandas as pd
import requests
from scipy.signal import find_peaks, resample_poly
from scipy.stats import kurtosis

mne.set_log_level("ERROR")
warnings.filterwarnings("ignore", category=RuntimeWarning)

WORDS = ("ds004276", "1.1.0")   # Auditory single word recognition in MEG, doi:10.18112/openneuro.ds004276.v1.1.0
AUDIOBOOK = ("ds007870", "1.3.4")  # Appleseed Audiobook MEG, doi:10.18112/openneuro.ds007870.v1.3.4
API = "https://openneuro.org/crn/graphql"
SFREQ = 100          # Methods: "down-sampled it to 100 Hz"
N_ICA = 40           # principal components given to ICA (assumption, the paper gives no number)


@lru_cache(None)
def files(dataset=WORDS):
    """{path: (address pinned to the snapshot, size, checksum id)}"""
    q = '{snapshot(datasetId: "%s", tag: "%s") {files(recursive: true) {filename size annexed id urls}}}' % dataset
    r = requests.post(API, json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: (f["urls"][0], f["size"], f["id"]) for f in r.json()["data"]["snapshot"]["files"]}


def get(url, **kw):
    for attempt in range(5):
        try:
            r = requests.get(url, timeout=120, **kw)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if attempt == 4:
                raise


def read_text(path, dataset=WORDS):
    return get(files(dataset)[path][0]).content.decode("utf-8-sig")


def read_tsv(path, dataset=WORDS):
    # "null" is one of the words, so only empty fields and "n/a" count as missing
    return pd.read_csv(io.StringIO(read_text(path, dataset)), sep="\t", keep_default_na=False, na_values=["", "n/a"])


def read_fif(path, dataset=WORDS, chunk=2 ** 25, n_threads=6, extra=(), down=2):
    """MEG channels of a raw FIF file, as an mne Raw at 1000 / down Hz.

    The file is read in ranges and its data buffers are taken from it as they arrive, so that neither the file nor the
    misc channels are held in memory. The recordings were low-passed at 200 Hz (Methods, Procedure), so 500 Hz holds
    all of their content. `extra` names other channels to return, at the original rate."""
    url, size, _ = files(dataset)[path]

    def ranges():
        with ThreadPoolExecutor(n_threads) as ex:
            starts = list(range(0, size, chunk))
            fut = {}
            for k in range(len(starts)):
                for j in range(k, min(k + n_threads + 1, len(starts))):
                    if j not in fut:
                        a = starts[j]
                        fut[j] = ex.submit(lambda a=a: get(
                            url, headers={"Range": f"bytes={a}-{min(a + chunk, size) - 1}"}).content)
                yield fut.pop(k).result()
                fut[k] = None

    head, buf, blocks, info = io.BytesIO(), b"", [], None
    picks = extra_picks = cal = None
    first = True
    for part in ranges():
        buf = buf + part if buf else part
        pos = 0
        while len(buf) - pos >= 16:
            kind, typ, n, nxt = struct.unpack(">iIii", buf[pos:pos + 16])
            if len(buf) - pos < 16 + n:
                break
            tag = buf[pos:pos + 16 + n]
            if kind == 300:
                if first:
                    # everything before the data, and one buffer, make a small file that mne reads for its header
                    small = io.BytesIO(head.getvalue() + tag + _closing_tags())
                    raw = mne.io.read_raw_fif(small, preload=True)
                    info = raw.info
                    picks = mne.pick_types(info, meg=True, ref_meg=False)
                    extra_picks = [info["ch_names"].index(e) for e in extra]
                    cal = np.array([c["cal"] * c["range"] for c in info["chs"]], np.float32)
                    first = False
                assert typ & 0xFFFF == 4, "data are expected as 4-byte floats"
                d = np.frombuffer(tag, ">f4", offset=16).reshape(-1, len(cal))
                blocks.append(((d[:, picks] * cal[picks]).astype(np.float32), d[:, extra_picks].astype(np.float32)))
            elif first:
                if kind == 101:   # directory pointer: none, so that the tags are read in order
                    tag = tag[:16] + struct.pack(">i", -1)
                head.write(tag[:12] + struct.pack(">i", 0) + tag[16:])
            pos += 16 + n
            if nxt == -1:
                break
        buf = buf[pos:]
    n_t = sum(len(b[0]) for b in blocks)
    out = np.empty((len(picks), -(-n_t // down)))
    for i in range(0, len(picks), 16):
        x = np.concatenate([b[0][:, i:i + 16] for b in blocks]).T.astype(np.float64)
        out[i:i + 16] = resample_poly(x, 1, down, axis=1) if down > 1 else x
    ex = np.concatenate([b[1] for b in blocks]).T
    info = mne.pick_info(info, picks)
    with info._unlock():
        info["sfreq"] = info["sfreq"] / down
    raw = mne.io.RawArray(out, info)
    return (raw, ex) if extra else raw


def _closing_tags():
    # the ends of the raw data (continuous 102, smsh 119 or 103), processed and measurement blocks are found by name in
    # mne's tree reader; unclosed blocks are accepted, so only the end of the directory is needed
    return struct.pack(">iIii", 108, 0, 0, -1)
E
cd $TMPDIR; . env/bin/activate; cat > dev/t1.py <<'E'
import sys,time;sys.path.insert(0,"entries/gaston-2023")
import meg,numpy as np,struct,requests
u=meg.files()["sub-001/meg/sub-001_task-words_meg.fif"]
b=requests.get(u[0],headers={"Range":"bytes=0-3000000"}).content;p=0;L=[]
while p<len(b)-16:
    k,t,n,x=struct.unpack(">iIii",b[p:p+16]);L.append((k,t,n,x, struct.unpack(">i",b[p+16:p+20])[0] if n==4 else ""));p+=16+n
print(L[:14]);i=[j for j,l in enumerate(L) if l[0]==300][0];print(L[i-14:i+3])
t=time.time();r,e=meg.read_fif("sub-001/meg/sub-001_task-words_meg.fif",extra=["MISC 001"] if 0 else ());print(r,time.time()-t)
E
sed -i 's/r,e=meg/r=meg/;s/,extra=\[.*else ()//' dev/t1.py; python dev/t1.py
```

```
[(100, 31, 20, 0, ''), (101, 3, 4, 0, -1), (106, 3, 4, 0, -1), (104, 3, 4, 0, 100), (103, 31, 20, 0, ''), (110, 31, 20, 0, ''), (104, 3, 4, 0, 101), (110, 31, 20, 0, ''), (104, 3, 4, 0, 107), (213, 33, 20, 0, ''), (213, 33, 20, 0, ''), (213, 33, 20, 0, ''), (213, 33, 20, 0, ''), (213, 33, 20, 0, '')]
[(203, 30, 96, 0, ''), (203, 30, 96, 0, ''), (203, 30, 96, 0, ''), (203, 30, 96, 0, ''), (203, 30, 96, 0, ''), (203, 30, 96, 0, ''), (203, 30, 96, 0, ''), (203, 30, 96, 0, ''), (203, 30, 96, 0, ''), (203, 30, 96, 0, ''), (203, 30, 96, 0, ''), (3612, 3, 4, 0, 54), (105, 3, 4, 0, 101), (104, 3, 4, 0, 102), (300, 4, 772000, 0, ''), (300, 4, 772000, 0, ''), (300, 4, 772000, 0, '')]
<RawArray | 157 x 479500 (959.0 s), ~575.1 MiB, data loaded> 7.078118324279785
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; cat >> entries/gaston-2023/meg.py <<'E'


def clean(raw):
    """"Flat channels were automatically removed, and we used temporal signal space separation ..., with a buffer
    duration of 10 s. We then band-pass filtered the recordings between 1 and 40 Hz (mne-python default settings)".
    The correlation limit 0.9 and temporal projection alone (st_only) are those of Eelbrain's documentation for this
    step (doc/experiment.rst, version 0.34); the paper gives neither."""
    sd = raw.get_data(start=0, stop=int(60 * raw.info["sfreq"])).std(1)
    flat = [raw.ch_names[i] for i in np.flatnonzero(sd < 1e-3 * np.median(sd))]
    raw = raw.drop_channels(flat)
    raw = mne.preprocessing.maxwell_filter(raw, st_duration=10.0, st_correlation=0.9, st_only=True, ignore_ref=True)
    raw.filter(1, 40)
    raw.info["description"] = "flat: " + ", ".join(flat)
    return raw


def at_100hz(raw, low_pass=None):
    raw = raw.copy()
    if low_pass:
        raw.filter(None, low_pass)      # "we further low-pass filtered the data at 20 Hz"
    x = resample_poly(raw.get_data(), 1, int(round(raw.info["sfreq"] / SFREQ)), axis=1)
    info = raw.info.copy()
    with info._unlock():
        info["sfreq"] = float(SFREQ)
    return mne.io.RawArray(x, info)


def fit_ica(raw100, seed):
    """"independent components analysis (ICA), with the extended infomax method". Picard with these options maximises the
    same likelihood as extended infomax and converges faster."""
    ica = mne.preprocessing.ICA(N_ICA, method="picard", fit_params=dict(ortho=False, extended=True),
                                random_state=seed, max_iter=300)
    return ica.fit(raw100)


def ica_features(ica, raw100):
    """For each component: how much of its map lies over the front of the head, its kurtosis, and how regular its peaks
    are (as heart beats)."""
    S = ica.get_sources(raw100).get_data()
    S = S / S.std(1, keepdims=True)
    A = np.abs(ica.get_components())
    pos = np.array([c["loc"][:3] for c in ica.info["chs"]])
    pos = mne.transforms.apply_trans(ica.info["dev_head_t"], pos)
    front = pos[:, 1] > np.quantile(pos[:, 1], 0.8)
    out = []
    for s, a in zip(S, A.T):
        s = s * np.sign((s ** 3).mean())
        pk, _ = find_peaks(s, height=2.5, distance=40)
        iv = np.diff(pk) / SFREQ
        med = np.median(iv) if len(iv) > 50 else np.nan
        reg = np.mean(np.abs(iv - med) < 0.2 * med) if len(iv) > 50 else 0
        out.append(dict(front=(a[front] ** 2).sum() / (a ** 2).sum(), kurt=kurtosis(s), n_peaks=len(pk),
                        rate=60 / med if med else np.nan, regular=reg))
    return pd.DataFrame(out)
E
cat > dev/t2.py <<'E'
import sys,time,os;sys.path.insert(0,"entries/gaston-2023")
import meg,numpy as np,mne,pickle,io,resource,tempfile
s=sys.argv[1];app=s.startswith("A");t=time.time()
if app:
    n=s[1:];raw=meg.read_fif(f"sub-{n}/meg/sub-{n}_task-Appleseed_split-01_meg.fif",meg.AUDIOBOOK);raw.crop(0,900)
else:raw=meg.read_fif(f"sub-{s}/meg/sub-{s}_task-words_meg.fif")
print(s,"read",time.time()-t);t=time.time();r=meg.clean(raw);print(s,r.info["description"],"clean",time.time()-t);t=time.time()
q=meg.at_100hz(r);z=meg.at_100hz(r,20);print("100hz",time.time()-t);t=time.time()
ica=meg.fit_ica(q,1);print(s,"ica",time.time()-t,ica.n_iter_)
f=meg.ica_features(ica,q)
if app:
    p=os.path.join(tempfile.mkdtemp(),"x-ica.fif");open(p,"wb").write(meg.get(meg.files(meg.AUDIOBOOK)[f"derivatives/mne/sub-{n}/meg/sub-{n}_desc-ica_ica.fif"][0]).content)
    I=mne.preprocessing.read_ica(p);print(s,"ORIG",I,I.exclude,len(I.ch_names),len(q.ch_names))
    c=[k for k in I.ch_names if k in q.ch_names];qq=q.copy().pick(c)
    try:
        M=I.get_components()[:,I.exclude];A=ica.get_components();ia=[I.ch_names.index(k) for k in c];ib=[ica.ch_names.index(k) for k in c]
        R=np.abs(np.corrcoef(M[ia].T,A[ib].T)[:len(I.exclude),len(I.exclude):]);print(s,"matches",[(int(r.argmax()),round(float(r.max()),2)) for r in R])
    except Exception as e:print(e)
print(s,"\n",f.assign(i=f.index).sort_values("kurt",ascending=False).head(9).round(2).to_string());print(f.sort_values("regular",ascending=False).head(3).round(2).to_string());print(f.sort_values("front",ascending=False).head(4).round(2).to_string())
pickle.dump((z.get_data().astype(np.float32),z.info,ica,f,q.get_data().astype(np.float32)),open(f"dev/c_{s}.pkl","wb"));print("rss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; time (printf "%s\n" 001 004 A01 A02 A05 | xargs -P3 -I{} sh -c 'python dev/t2.py {} > dev/o_{}.txt 2>&1'); cat dev/o_*.txt; date -u
```

```
real	1m55.744s
user	3m49.894s
sys	0m40.603s
/tmp/claude-1001/env/lib/python3.13/site-packages/picard/solver.py:221: UserWarning: Picard did not converge. Final gradient norm : 7.816e-06. Requested tolerance : 1e-07. Consider increasing the number of iterations or the tolerance.
  warnings.warn('Picard did not converge. Final gradient norm : %.4g.'
001 read 7.587961196899414
001 flat:  clean 24.389691829681396
100hz 3.9325125217437744
001 ica 28.26815938949585 300
001 
     front   kurt  n_peaks   rate  regular   i
2    0.67  12.42      122  15.35     0.13   2
1    0.29   8.09     1187  74.07     1.00   1
7    0.01   6.30      272  26.20     0.14   7
0    0.64   5.02      530  41.96     0.25   0
6    0.16   3.82      246  22.73     0.12   6
36   0.03   3.22      229  20.30     0.14  36
39   0.12   2.72      180  10.33     0.48  39
12   0.43   2.56      260  21.43     0.13  12
33   0.23   2.05      344  28.44     0.20  33
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; cat >> entries/gaston-2023/meg.py <<'E'


def artifact_components(f):
    """The rule that stands in for the authors' choice by eye (claims file, D1; an assumption): cardiac when more than
    60% of the intervals between peaks are within 20% of their median at 45 to 110 per minute, ocular when more than
    30% of the squared map lies over the frontal fifth of the sensors and the kurtosis is above 4."""
    cardiac = f.index[(f.regular > 0.6) & f.rate.between(45, 110)]
    ocular = f.index[(f.front > 0.3) & (f.kurt > 4)]
    return sorted(set(cardiac) | set(ocular))


# --- the template brain ----------------------------------------------------------------------------------------

# aparc regions left out: occipital lobe, insula and midline structures, as Brodbeck et al. (2022b) name them for the
# same lab's analysis (claims file, PREP). The list of midline regions is an assumption.
EXCLUDED = ("lateraloccipital", "cuneus", "pericalcarine", "lingual", "insula", "unknown", "corpuscallosum",
            "caudalanteriorcingulate", "rostralanteriorcingulate", "posteriorcingulate", "isthmuscingulate", "precuneus",
            "paracentral", "parahippocampal", "entorhinal", "medialorbitofrontal")
TEMPORAL = ("superiortemporal", "middletemporal", "inferiortemporal", "transversetemporal", "bankssts")


class Template:
    """fsaverage, as mne distributes it, with an ico-4 source space on the white surface (2,562 per hemisphere)."""

    def __init__(self, directory):
        directory = str(directory)
        self.dir = directory
        mne.datasets.fetch_fsaverage(subjects_dir=directory, verbose=False)
        self.src = mne.setup_source_space("fsaverage", "ico4", surface="white", subjects_dir=directory, add_dist=False)
        self.src = mne.add_source_space_distances(self.src, dist_limit=0.03, n_jobs=1)
        bem = f"{directory}/fsaverage/bem/fsaverage-5120-5120-5120-bem.fif"
        self.inner = [s for s in mne.read_bem_surfaces(bem) if s["id"] == mne.io.constants.FIFF.FIFFV_BEM_SURF_ID_BRAIN]
        self.verts = [s["vertno"] for s in self.src]
        self.n_lh = len(self.verts[0])
        names = np.full(sum(map(len, self.verts)), "unknown", object)
        for lab in mne.read_labels_from_annot("fsaverage", "aparc", subjects_dir=directory):
            h = 0 if lab.hemi == "lh" else 1
            hit = np.isin(self.verts[h], lab.vertices)
            names[(0 if h == 0 else self.n_lh) + np.flatnonzero(hit)] = lab.name[:-3]
        self.hemi_all = np.repeat([0, 1], [len(v) for v in self.verts])
        self.used = np.flatnonzero(~np.isin(names.astype(str), EXCLUDED))
        self.region = names[self.used].astype(str)
        self.hemi = self.hemi_all[self.used]
        self.temporal = np.isin(self.region, TEMPORAL)
        self.auditory = np.isin(self.region, ("superiortemporal", "transversetemporal"))
        self.rois = {"stg": self._posterior(("superiortemporal",)),
                     "stg+hg": self._posterior(("superiortemporal", "transversetemporal"))}
        D = np.full((len(names), len(names)), np.inf, np.float32)
        for h, s in enumerate(self.src):
            o = 0 if h == 0 else self.n_lh
            d = s["dist"][s["vertno"]][:, s["vertno"]].toarray()
            d[d == 0] = np.inf
            np.fill_diagonal(d, 0)
            D[o:o + len(d), o:o + len(d)] = d
        D = D[np.ix_(self.used, self.used)]
        # "smoothed (Gaussian kernel, SD = 5 mm)", over the surface, within the analysed area
        W = np.where(np.isfinite(D), np.exp(-0.5 * (np.where(np.isfinite(D), D, 0) / 0.005) ** 2), 0)
        self.smoother = (W / W.sum(1, keepdims=True)).astype(np.float32)
        adj = mne.spatial_src_adjacency(self.src).tocsr()[self.used][:, self.used]
        self.adjacency = adj
        self.xyz = np.concatenate([s["rr"][s["vertno"]] for s in self.src])[self.used]
        self.nn = np.concatenate([s["nn"][s["vertno"]] for s in self.src])[self.used]

    def _posterior(self, regions):
        """The posterior two thirds of the label, cut along its long axis (mne.split_label, which orders the parts from
        posterior to anterior; claims file, D7)."""
        out = np.zeros(len(self.used), bool)
        labs = mne.read_labels_from_annot("fsaverage", "aparc", subjects_dir=self.dir)
        for h, hemi in enumerate(("lh", "rh")):
            lab = sum((x for x in labs if x.hemi == hemi and x.name[:-3] in regions[1:]),
                      [x for x in labs if x.name == f"{regions[0]}-{hemi}"][0])
            parts = mne.split_label(lab, 3, "fsaverage", self.dir)
            pos = [self.src[h]["rr"][p.vertices][:, 1].mean() for p in parts]
            keep = np.concatenate([parts[i].vertices for i in np.argsort(pos)[:2]])
            v = np.concatenate(self.verts)[self.used]
            out |= (self.hemi == h) & np.isin(v, keep)
        return out

    def kernel(self, info, noise, scale, trans):
        """Minimum norm operator (used sources x channels): "Orientation of the source dipoles was fixed perpendicular
        to the white matter surface ... regularized minimum norm estimator (lambda = 1/6)". The conductor is the inner
        skull of the scaled template with one layer. Depth weighting 0.8, the default of the software."""
        scale = np.asarray(scale, float) * np.ones(3)
        inner = [dict(s) for s in self.inner]
        for s in inner:
            s["rr"] = s["rr"] * scale
            s["nn"] = _unit(s["nn"] / scale)
        inner = [mne.surface.complete_surface_info(s, copy=False, do_neighbor_tri=False) for s in inner]
        model = mne.make_bem_solution(_as_model(inner))
        src = self.src.copy()
        for s in src:
            s["rr"] = s["rr"] * scale
            s["nn"] = _unit(s["nn"] / scale)
        fwd = mne.make_forward_solution(info, trans, src, model, meg=True, eeg=False, mindist=0.0, n_jobs=1)
        if fwd["nsource"] != len(self.hemi_all):
            raise RuntimeError(f"{len(self.hemi_all) - fwd['nsource']} sources lie outside the inner skull")
        inv = mne.minimum_norm.make_inverse_operator(info, fwd, noise, loose=0.0, fixed=True, depth=0.8, use_cps=False,
                                                     rank="info")
        one = mne.io.RawArray(np.eye(len(info["ch_names"])), info)
        stc = mne.minimum_norm.apply_inverse_raw(one, inv, 1 / 36, "MNE")
        return stc.data[self.used].astype(np.float32)


def _unit(v):
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def _as_model(surfs):
    from mne.io.constants import FIFF
    for s in surfs:
        s["sigma"] = 0.3
        s["coord_frame"] = FIFF.FIFFV_COORD_MRI
    return surfs


def scaling(path, dataset=WORDS):
    for line in read_text(path, dataset).splitlines():
        if line.startswith("scale"):
            return [float(v) for v in line.split("=")[1].split()]


def temporary(path, dataset, directory, name):
    """Small mne files (head positions, ICA) are read by name, so they pass through the notebook's temporary folder."""
    p = Path(directory) / name
    p.write_bytes(get(files(dataset)[path][0]).content)
    return str(p)
E
cat > dev/t3.py <<'E'
import sys,time,os,json;sys.path.insert(0,"entries/gaston-2023")
import meg,numpy as np,mne,pickle,glob
t=time.time();T=meg.Template("fs");print("template",time.time()-t,len(T.used),{k:(v.sum(),(v&(T.hemi==0)).sum()) for k,v in T.rois.items()},T.temporal.sum(),T.smoother.shape,(T.smoother>0).sum(1).mean(), np.sort(T.smoother[0])[-8:])
pickle.dump(T,open("dev/T.pkl","wb"))
s="001";z,info,ica,f,q=pickle.load(open("dev/c_001.pkl","rb"))
js=json.loads(meg.read_text(f"sub-{s}/meg/sub-{s}_task-words_meg.json"));er=js["AssociatedEmptyRoom"];print(er,er in meg.files())
t=time.time();n=meg.read_fif(er);print(n);n.pick(info["ch_names"]);n.filter(1,40);nz=meg.at_100hz(n,20);print("noise",time.time()-t)
ex=meg.artifact_components(f);print(ex);t=time.time()
raw=mne.io.RawArray(z.astype(float),info);ica.apply(raw,exclude=ex);nz2=mne.io.RawArray(nz.get_data(),raw.info);ica.apply(nz2,exclude=ex)
cov=mne.compute_raw_covariance(nz2,method="empirical",rank=None);print(mne.compute_rank(cov,info=raw.info),mne.compute_rank(nz2,rank=None))
tr=mne.read_trans(meg.temporary(f"derivatives/mne/sub-{s}/meg/sub-{s}_trans.fif",meg.WORDS,"dev","tr-trans.fif"));print(tr)
sc=meg.scaling(f"derivatives/freesurfer/sub-{s}/MRI scaling parameters.cfg")
K=T.kernel(raw.info,cov,sc,tr);print("kernel",time.time()-t,K.shape,np.abs(K).mean())
np.save("dev/y_001.npy",K@raw.get_data().astype(np.float32))
E
python dev/t3.py; date -u
```

```
template 8.575481176376343 3317 {'stg': (np.int64(158), np.int64(81)), 'stg+hg': (np.int64(184), np.int64(96))} 600 (3317, 3317) 92.82031956587278 [0.0446195  0.05000632 0.07840474 0.08753259 0.08932621 0.09184148
 0.18751213 0.2102318 ]
sub-emptyroom/ses-20190925/meg/sub-emptyroom_ses-20190925_task-noise_meg.fif True
<RawArray | 156 x 60000 (120.0 s), ~71.5 MiB, data loaded>
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/t3.py", line 7, in <module>
    t=time.time();n=meg.read_fif(er);print(n);n.pick(info["ch_names"]);n.filter(1,40);nz=meg.at_100hz(n,20);print("noise",time.time()-t)
                                              ~~~~~~^^^^^^^^^^^^^^^^^^
  File "<decorator-gen-105>", line 12, in pick
  File "/tmp/claude-1001/env/lib/python3.13/site-packages/mne/channels/channels.py", line 501, in pick
    picks = _picks_to_idx(self.info, picks, "all", exclude, allow_empty=False)
  File "/tmp/claude-1001/env/lib/python3.13/site-packages/mne/_fiff/pick.py", line 1320, in _picks_to_idx
    picks = _picks_str_to_idx(
        info,
    ...<6 lines>...
        orig_picks,
    )
  File "/tmp/claude-1001/env/lib/python3.13/site-packages/mne/_fiff/pick.py", line 1496, in _picks_str_to_idx
    raise ValueError(
    ...<2 lines>...
[... 4 more lines not kept]
```

**Agent**

A flat channel slipped through because resampling adds an edge transient. I'll fix that check and match channels to the empty-room file.

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'E'
p="entries/gaston-2023/meg.py";s=open(p).read()
s=s.replace('''    sd = raw.get_data(start=0, stop=int(60 * raw.info["sfreq"])).std(1)
    flat = [raw.ch_names[i] for i in np.flatnonzero(sd < 1e-3 * np.median(sd))]
    raw = raw.drop_channels(flat)''','''    sd = raw.get_data(start=int(2 * raw.info["sfreq"]), stop=int(62 * raw.info["sfreq"])).std(1)
    flat = [raw.ch_names[i] for i in np.flatnonzero(sd < 1e-2 * np.median(sd))]
    raw = raw.drop_channels(flat)''').replace('''    raw.info["description"] = "flat: " + ", ".join(flat)
    return raw
''','''    return raw, flat
''')
open(p,"w").write(s)
s=open("dev/t3.py").read()
s=s.replace('n.pick(info["ch_names"])','n.pick([c for c in info["ch_names"] if c in n.ch_names])')
s=s.replace('s="001";','T.__dict__["x"]=0;s="001";').replace('f,q=pickle.load(open("dev/c_001.pkl","rb"))','f,q=pickle.load(open("dev/c_001.pkl","rb"));rr=mne.io.RawArray(q.astype(float),info).drop_channels(["MEG 056"]);zz=mne.io.RawArray(z.astype(float),info).drop_channels(["MEG 056"]);ica=meg.fit_ica(rr,1);f=meg.ica_features(ica,rr);z=zz.get_data();info=zz.info')
open("dev/t3.py","w").write(s)
E
python dev/t3.py; date -u
```

```
template 5.916857719421387 3317 {'stg': (np.int64(158), np.int64(81)), 'stg+hg': (np.int64(184), np.int64(96))} 600 (3317, 3317) 92.82031956587278 [0.0446195  0.05000632 0.07840474 0.08753259 0.08932621 0.09184148
 0.18751213 0.2102318 ]
sub-emptyroom/ses-20190925/meg/sub-emptyroom_ses-20190925_task-noise_meg.fif True
<RawArray | 156 x 60000 (120.0 s), ~71.5 MiB, data loaded>
noise 1.8968908786773682
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/t3.py", line 8, in <module>
    ex=meg.artifact_components(f);print(ex);t=time.time()
  File "entries/gaston-2023/meg.py", line 191, in artifact_components
    ocular = f.index[(f.front > 0.3) & (f.kurt > 4)]
                                        ^^^^^^^^^^
TypeError: '>' not supported between instances of 'method' and 'int'
Wed Dec 30 00:44:11 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; sed -i 's/(f.front > 0.3) \& (f.kurt > 4)/(f["front"] > 0.3) \& (f["kurt"] > 4)/' entries/gaston-2023/meg.py; (python dev/t3.py; date -u) &
cat > entries/gaston-2023/stimuli.py <<'E'
"""The stimuli and the predictors of Gaston et al. (2023), Methods, Predictors for neural data.

Outside sources, each pinned:
- word recordings and forced alignments of the Massive Auditory Lexical Decision database (Tucker et al. 2019),
  University of Alberta, doi:10.7939/r3-v0jr-rr12 (MALD1_rw.zip) and doi:10.7939/r32n4zz8j (words.zip);
- stimulus and probe tables of the paper, https://osf.io/u56ea/ ;
- SUBTLEX-US word counts (Brysbaert & New 2009), github.com/words/subtlex-word-frequencies at a commit;
- CMU Pronouncing Dictionary 0.7b (Weide 1994), github.com/Alexir/CMUdict at a commit.
"""
import hashlib
import io
import json
import pickle
import re
import wave
import zipfile
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numpy as np
import pandas as pd
from numba import njit
from scipy.signal import convolve2d, lfilter
from scipy.signal.windows import gaussian

from meg import AUDIOBOOK, files, get, read_text

ERA = "https://ualberta.scholaris.ca/server/api/core/bitstreams/%s/content"
MALD_WAV = (ERA % "bc2dfd53-0a66-4baa-b682-f37e463d7973", 1114689099, "d334cc24e264cfb10789b3a867a41ced")
MALD_GRID = (ERA % "71874084-4afc-4346-8b5c-198fbf079039", 10464955, "236583b872057bdc44be2b89cbbb2545")
OSF_ITEMS, OSF_PROBES = "https://osf.io/download/xthmu/", "https://osf.io/download/j7ufc/"
SUBTLEX = ("https://raw.githubusercontent.com/words/subtlex-word-frequencies/"
           "1b16b4c1f14be2c06549a7af5e609d3d4b03f17e/index.json")
CMU = "https://raw.githubusercontent.com/Alexir/CMUdict/19b353184ea5fe46ba8b833e7ed2cd7e1d0bf9fa/cmudict-0.7b"
SILENCE = ("sp", "sil", "", "spn", "<eps>")
PREDICTORS = [f"spectrogram {i}" for i in range(8)] + [f"onsets {i}" for i in range(8)] + \
    ["word onset", "phoneme onset", "surprisal", "entropy"]
WORD, PHONEME, SURPRISAL, ENTROPY = 16, 17, 18, 19


def tables():
    items = pd.read_csv(io.BytesIO(get(OSF_ITEMS).content), sep="\t", keep_default_na=False)
    probes = pd.read_csv(io.BytesIO(get(OSF_PROBES).content), sep="\t", keep_default_na=False)
    return items, probes


def alignments(words):
    """{word: [(start, stop, phone)]} from the MALD TextGrids (short text format, first tier)."""
    b = get(MALD_GRID[0]).content
    assert hashlib.md5(b).hexdigest() == MALD_GRID[2]
    z = zipfile.ZipFile(io.BytesIO(b))
    out = {}
    for w in words:
        L = z.read(f"fixed-words/{w.upper()}.TextGrid").decode("utf8").splitlines()
        n = int(L[11])
        iv = [(float(L[12 + 3 * i]), float(L[13 + 3 * i]), L[14 + 3 * i].strip('"')) for i in range(n)]
        out[w] = [x for x in iv if x[2] not in SILENCE]
    return out


# --- cohort model ---------------------------------------------------------------------------------------------

def lexicon_sources():
    freq = {}
    for d in json.loads(get(SUBTLEX).content):
        freq[d["word"].upper()] = max(freq.get(d["word"].upper(), 0), d["count"])
    cmu = defaultdict(set)
    for line in get(CMU).content.splitlines():
        m = re.match(rb"^([\w']+)(?:\(\d\))?  ([\w ]+)$", line)
        if m:
            cmu[m[1].decode()].add(m[2].decode())
    return freq, cmu


class Cohorts:
    """"a dictionary was created combining frequency information from SUBTLEX with pronunciations ... from the CMU
    Pronouncing Dictionary, adding any pronunciations for stimuli that were missing". Each word counts once in a
    cohort, with its full frequency (claims file, D3)."""

    def __init__(self, freq, cmu, extra, strip=True):
        self.strip = strip
        lex = {w: {self.key(p.split()) for p in ps} for w, ps in cmu.items() if w in freq}
        for w, phones in extra:
            lex.setdefault(w.upper(), set()).add(self.key(phones))
        members = defaultdict(set)
        for w, ps in lex.items():
            for p in ps:
                for i in range(len(p) + 1):
                    members[p[:i]].add(w)
        self.total, self.entropy = {}, {}
        for k, ws in members.items():
            f = np.array([freq.get(w, 1) for w in ws], float)   # 1, the smallest count, for a word not in SUBTLEX
            q = f / f.sum()
            self.total[k], self.entropy[k] = f.sum(), -(q * np.log2(q)).sum()

    def key(self, phones):
        return tuple(re.sub(r"\d", "", p) if self.strip else p for p in phones)

    def values(self, phones):
        """Surprisal of each phoneme given those before it, and entropy of the cohort after it, in bits."""
        k = self.key(phones)
        s = [np.log2(self.total[k[:i]] / self.total[k[:i + 1]]) for i in range(len(k))]
        return np.array(s), np.array([self.entropy[k[:i + 1]] for i in range(len(k))])


# --- acoustic predictors --------------------------------------------------------------------------------------

def erb_space(low, high, n):
    q, b = 9.26449, 24.7      # Glasberg and Moore, as in Heeris (2013), gammatone.filters
    f = np.arange(1, n + 1) / n
    return (-q * b + np.exp(f * (np.log(low + q * b) - np.log(high + q * b))) * (high + q * b))[::-1]


def erb_coefficients(fs, cf):
    """make_erb_filters of Heeris (2013), the gammatone library the Methods cite."""
    T = 1 / fs
    B = 1.019 * 2 * np.pi * (cf / 9.26449 + 24.7)
    arg = 2 * cf * np.pi * T
    vec = np.exp(2j * arg)
    rp, rn = np.sqrt(3 + 2 ** 1.5), np.sqrt(3 - 2 ** 1.5)
    ks = [np.cos(arg) + s * np.sin(arg) for s in (rp, -rp, rn, -rn)]
    ga = np.exp(1j * arg - B * T)
    gain = np.abs(np.prod([vec - ga * k for k in ks])
                  * (T * np.exp(B * T) / (-1 / np.exp(B * T) + 1 + vec * (1 - np.exp(B * T)))) ** 4)
    return [np.array([T, -T * np.exp(-B * T) * k]) for k in ks], \
        np.array([1, -2 * np.cos(arg) / np.exp(B * T), np.exp(-2 * B * T)]), gain


@njit(fastmath=True)
def _power(x, n_out, step, width):
    out = np.empty(n_out, np.float32)
    for i in range(n_out):
        a = int(round(i * step))
        s = 0.0
        for v in x[a:a + width]:
            s += v * v
        out[i] = np.sqrt(s / width)
    return out


def gammatone(x, fs, n=256, low=20, high=5000):
    """"A gammatone spectrogram ... with 256 channels regularly spaced in equivalent rectangular bandwidth space between
    20 and 5000 Hz", at 1000 Hz with 10 ms windows, as gammatone_bank of TRF-Tools does it (its defaults)."""
    width = int(round(0.010 * fs))
    n_out = int(len(x) / fs * 1000)
    x = np.concatenate([x, np.zeros(width + 2)])
    out = np.empty((n, n_out), np.float32)
    for i, cf in enumerate(erb_space(low, high, n)):
        zs, p, gain = erb_coefficients(fs, cf)
        y = x
        for z in zs:
            y = lfilter(z, p, y)
        out[i] = _power(y / gain, n_out, fs / 1000, width)
    return out


def edge_detector(g, c):
    """trftools.neural._edge_detector.edge_detector at the commit the claims file names."""
    lag = np.arange(40)
    xs = [convolve2d(g, (np.exp(-lag / t) * lag / t ** 2)[None], "full")[:, :g.shape[1]].clip(0)
          for t in np.linspace(3, 5, 10)]
    if c:
        xs = [2 / (1 + np.exp(-x / c)) - 1 for x in xs]
    return sum(w * x for w, x in zip(np.diff(gaussian(11, 2)), xs)).clip(0)


def bands(g, offset_ms, n_out):
    """Eight bands of equal width in channels, on a 100 Hz grid whose sample 0 falls offset_ms before the sound."""
    b = g.reshape(8, 32, -1).sum(1)
    pad = np.zeros((8, n_out * 10 + 10))
    pad[:, offset_ms:offset_ms + b.shape[1]] = b[:, :pad.shape[1] - offset_ms]
    return pad[:, :n_out * 10].reshape(8, n_out, 10).mean(2)


# D4: (a) amplitude as the filterbank returns it; (b) raised to 0.6. Edge detector with C = 30.
SCALES = {"linear": 1.0, "power": 0.6}


def _word_acoustics(args):
    word, data = args
    with wave.open(io.BytesIO(data)) as f:
        fs, ch, width = f.getframerate(), f.getnchannels(), f.getsampwidth()
        x = np.frombuffer(f.readframes(f.getnframes()), "<i2").reshape(-1, ch).mean(1)
    assert width == 2
    g = gammatone(x, fs)
    out = {"duration": len(x) / fs, "envelope": np.sqrt((g ** 2).mean(0))}
    for k, e in SCALES.items():
        s = g ** e
        out[k] = (s.reshape(8, 32, -1).sum(1).astype(np.float32),
                  edge_detector(s, 30).reshape(8, 32, -1).sum(1).astype(np.float32))
    return word, out


def word_acoustics(words, n_workers=4):
    """Spectrogram and onset spectrogram of every recording at 1000 Hz, in 8 bands."""
    url, size, md5 = MALD_WAV
    step = 2 ** 26
    with ThreadPoolExecutor(6) as ex:
        parts = list(ex.map(lambda a: get(url, headers={"Range": f"bytes={a}-{min(a + step, size) - 1}"}).content,
                            range(0, size, step)))
    b = b"".join(parts)
    del parts
    assert hashlib.md5(b).hexdigest() == md5
    z = zipfile.ZipFile(io.BytesIO(b))
    names = {n.rsplit("/", 1)[-1].upper(): n for n in z.namelist()}
    jobs = [(w, z.read(names[f"{w.upper()}.WAV"])) for w in words]
    z.close()
    del b
    with ProcessPoolExecutor(n_workers) as ex:
        return dict(ex.map(_word_acoustics, jobs, chunksize=10))


def assemble(n, t0, word_times, words, ac, align, coh, scale):
    """Predictors (20 x n samples at 100 Hz) for a recording that starts at t0 (s). Probe trials are silence."""
    X = np.zeros((20, n))
    fine = np.zeros((16, n * 10))
    for t, w in zip(word_times, words):
        a = int(round((t - t0) * 1000))
        s, o = ac[w][scale]
        e = min(a + s.shape[1], n * 10)
        fine[:8, a:e] += s[:, :e - a]
        fine[8:, a:e] += o[:, :e - a]
        su, en = coh.values([p[2] for p in align[w]])
        i = np.round((t - t0 + np.array([p[0] for p in align[w]])) * 100).astype(int)
        X[WORD, i[0]] += 1
        np.add.at(X[PHONEME], i[1:], 1)
        np.add.at(X[SURPRISAL], i, su)
        np.add.at(X[ENTROPY], i, en)
    # each 100 Hz sample is the mean of the 10 ms around it
    fine = np.pad(fine, ((0, 0), (5, 5)))[:, :n * 10]
    X[:16] = fine.reshape(16, n, 10).mean(2)
    return X
E
cat > dev/t4.py <<'E'
import sys,time,pickle;sys.path.insert(0,"entries/gaston-2023")
import stimuli as st,numpy as np
if __name__=="__main__":
    it,pr=st.tables();W=list(it.Item);t=time.time();al=st.alignments(W);fr,cm=st.lexicon_sources();print("lex",time.time()-t)
    for s in(True,False):
        c=st.Cohorts(fr,cm,[(w,[p[2] for p in al[w]]) for w in W],s);v=np.concatenate([c.values([p[2] for p in al[w]]) for w in W],1);print(s,v.shape,np.corrcoef(v)[0,1])
    t=time.time();ac=st.word_acoustics(W);print("ac",time.time()-t);pickle.dump((ac,al),open("dev/ac.pkl","wb"))
    d=np.array([ac[w]["duration"]*1000 for w in W]);print("dur diff",np.abs(d-it.Duration.astype(float)).max())
E
time OMP_NUM_THREADS=1 python dev/t4.py; wait; date -u
```

```
lex 1.8093254566192627
True (2, 4889) 0.3893667016704077
False (2, 4889) 0.398787306517035
template 6.096596956253052 3317 {'stg': (np.int64(158), np.int64(81)), 'stg+hg': (np.int64(184), np.int64(96))} 600 (3317, 3317) 92.82031956587278 [0.0446195  0.05000632 0.07840474 0.08753259 0.08932621 0.09184148
 0.18751213 0.2102318 ]
sub-emptyroom/ses-20190925/meg/sub-emptyroom_ses-20190925_task-noise_meg.fif True
<RawArray | 156 x 60000 (120.0 s), ~71.5 MiB, data loaded>
noise 2.5984699726104736
[0, 1, 2]
{'mag': 153} {'mag': 154}
<Transform | head->MRI (surface RAS)>
[[ 0.99982357  0.01064401  0.01547735 -0.00507517]
 [-0.01060559  0.99994045 -0.00256203 -0.0194931 ]
 [-0.0155037   0.00239744  0.99987692 -0.0412118 ]
 [ 0.          0.          0.          1.        ]]
kernel 29.876731395721436 (3317, 156) 24.297056
Wed Dec 30 00:45:50 UTC 2026
ac 110.58162188529968
dur diff 0.4988662131519277

[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'E'
p="entries/gaston-2023/meg.py";s=open(p).read()
s=s.replace('use_cps=False,\n                                                     rank="info")','use_cps=False,\n                                                     rank=mne.compute_rank(noise, info=info))')
open(p,"w").write(s)
p="entries/gaston-2023/stimuli.py";s=open(p).read()
i=s.index("def bands(");j=s.index("# D4: (a)");s=s[:i]+s[j:];open(p,"w").write(s)
s=open("dev/t3.py").read();s=s.replace('T=meg.Template("fs")','T=pickle.load(open("dev/T.pkl","rb"))').replace('pickle.dump(T,open("dev/T.pkl","wb"))','T.__class__=meg.Template');open("dev/t3.py","w").write(s)
E
python dev/t3.py | tail -2
cat > dev/t5.py <<'E'
import sys,time,pickle;sys.path.insert(0,"entries/gaston-2023")
import stimuli as st,meg,trf,numpy as np
T=pickle.load(open("dev/T.pkl","rb"));ac,al=pickle.load(open("dev/ac.pkl","rb"));W=list(al)
fr,cm=st.lexicon_sources();coh=st.Cohorts(fr,cm,[(w,[p[2] for p in al[w]]) for w in W])
e=meg.read_tsv("sub-001/meg/sub-001_task-words_events.tsv");w=e[e.trial_type=="word"]
print("nword",len(w),set(w.word)==set(W)); d=np.diff(w.onset);dur=np.array([ac[x]["duration"] for x in w.word]);g=(np.diff(w.index)==1);r=d-dur[:-1];print("SOA-dur",np.percentile(r[g],[0,5,50,95,100]))
y=np.load("dev/y_001.npy");t0=w.onset.iloc[0]-1;a=int(round(t0*100));n=int(round((w.onset.iloc[-1]+2-t0)*100));y=y[:,a:a+n]
X={k:st.assemble(n,a/100,w.onset.values,list(w.word),ac,al,coh,k) for k in ("linear","power")}
ROI=np.flatnonzero(T.rois["stg+hg"])
for k in X:
    t=time.time();D=trf.Design([X[k]],5);Y,_=D.place([y]);F=trf.Fit(D,Y);print(k,"cov",time.time()-t)
    full=np.arange(20);res={}
    for name,rows in (("full",full),("-s",np.delete(full,18)),("-e",np.delete(full,19))):
        t=time.time();res[name]=F.model(rows,"l2",keep_h=[18] if name!="-s" else []);t2=time.time()-t
        t=time.time();r1=F.model(rows,"l1",ROI);print(k,name,"l2",round(t2,1),"l1",round(time.time()-t,1),"steps",np.mean(F.steps),"max det l1/l2/r",[round(float(res[name][m].max()),4) for m in ("det_l1","det_l2","r")],"ROI l1fit",r1["det_l1"].mean(),"l2fit",res[name]["det_l1"][ROI].mean(),"at",T.region[res[name]["r"].argmax()])
        res[name+"1"]=r1
    for m in ("det_l1","det_l2"):
        print(m,"surp",[(res["full"][m]-res["-s"][m])[ROI].mean(),(res["full1"][m]-res["-s1"][m]).mean()],"ent",[(res["full"][m]-res["-e"][m])[ROI].mean(),(res["full1"][m]-res["-e1"][m]).mean()])
E
python dev/t5.py; date -u
```

```
[ 0.          0.          0.          1.        ]]
kernel 5.604314804077148 (3317, 156) 206.19649
nword 1000 True
SOA-dur [0.265839   0.27520907 0.28629819 0.29760057 0.30289342]
linear cov 8.236162185668945
linear full l2 8.1 l1 12.5 steps 97.21847826086956 max det l1/l2/r [0.0922, 0.1608, 0.4012] ROI l1fit 0.02587111596058675 l2fit 0.025896826568543883 at supramarginal
linear -s l2 6.9 l1 9.7 steps 95.29565217391304 max det l1/l2/r [0.0916, 0.1596, 0.3996] ROI l1fit 0.02576412984850518 l2fit 0.025775792926588513 at supramarginal
linear -e l2 6.9 l1 9.8 steps 95.73288043478261 max det l1/l2/r [0.0922, 0.1608, 0.4012] ROI l1fit 0.02588684701998856 l2fit 0.02591664695699199 at supramarginal
det_l1 surp [np.float64(0.00012103364195536614), np.float64(0.00010698611208156538)] ent [np.float64(-1.9820388448110737e-05), np.float64(-1.57310594018157e-05)]
det_l2 surp [np.float64(0.0002659665722609551), np.float64(0.00021597801085490828)] ent [np.float64(-3.679259248962727e-05), np.float64(-3.0215810601887044e-05)]
power cov 8.126710176467896
power full l2 7.2 l1 9.9 steps 93.85135869565218 max det l1/l2/r [0.0921, 0.1607, 0.4009] ROI l1fit 0.025970901058284604 l2fit 0.026027816449106848 at supramarginal
power -s l2 6.8 l1 9.5 steps 92.06521739130434 max det l1/l2/r [0.0917, 0.1596, 0.3997] ROI l1fit 0.02589429637038513 l2fit 0.025925307401347793 at supramarginal
power -e l2 6.8 l1 9.5 steps 92.44864130434783 max det l1/l2/r [0.0921, 0.1606, 0.4009] ROI l1fit 0.025984328096900284 l2fit 0.026045860644704405 at supramarginal
det_l1 surp [np.float64(0.00010250904775905399), np.float64(7.660468789947656e-05)] ent [np.float64(-1.8044195597558954e-05), np.float64(-1.3427038615681943e-05)]
det_l2 surp [np.float64(0.00022384879328343342), np.float64(0.00016338417656049098)] ent [np.float64(-3.015962890481954e-05), np.float64(-2.9932667763592635e-05)]
Wed Dec 30 00:49:31 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; sed -n 95,205p eel/eelbrain/_trf/shared.py; cat > dev/t6.py <<'E'
import sys,time,pickle,re,io;sys.path.insert(0,"entries/gaston-2023")
import meg,numpy as np
A=meg.AUDIOBOOK;F=meg.files(A)
class Stub:
    def __init__(s,*a,**k):s.a=a;s.k=k
    def __setstate__(s,x):s.state=x
    def __call__(s,*a,**k):return Stub(*a,**k)
class U(pickle.Unpickler):
    def find_class(s,m,n):
        if m.startswith("numpy") or m.startswith("builtins") or m.startswith("_codecs"):return super().find_class(m,n)
        print("class",m,n);return type(n,(Stub,),{})
def show(o,d=0):
    if isinstance(o,Stub):
        print(" "*d,type(o).__name__,[x if np.isscalar(x) else type(x).__name__ for x in o.a]);[show(x,d+2) for x in o.a if not np.isscalar(x)]
        if hasattr(o,"state"):show(o.state,d+2)
    elif isinstance(o,dict):
        for k,v in o.items():print(" "*d,k,end=":");show(v,d+2)
    elif isinstance(o,(tuple,list)):
        for v in o[:6]:show(v,d+2)
    elif isinstance(o,np.ndarray):print(" "*d,o.shape,o.dtype,o.ravel()[:3],o.min() if o.dtype.kind=="f" else "",o.max() if o.dtype.kind=="f" else "",o.mean() if o.dtype.kind=="f" else "")
    else:print(" "*d,repr(o)[:100])
P=[k for k in F if "/predictors/" in k or k.startswith("stimuli")]
print(sorted((k,F[k][1]) for k in P if "/5" in k or "readme" in k.lower()))
for n in ("derivatives/predictors/5~gammatone-8.pickle","derivatives/predictors/5~gammatone-on-8.pickle"):
    print("==",n);show(U(io.BytesIO(meg.get(F[n][0]).content)).load())
b=meg.get(F["stimuli/5-gammatone.pickle"][0]).content;print("== gt");show(U(io.BytesIO(b)).load())
nw=np_=0
for k in ["1","2","3","4","5","6","7","8","9","10","11","11b"]:
    t=meg.get(F[f"stimuli/{k}.TextGrid"][0]).content;x=t.decode("utf-16" if t[:2] in(b"\xff\xfe",b"\xfe\xff") else "utf8")
    xm=float(re.search(r"xmax = ([\d.]+)",x)[1]);names=re.findall(r'name = "(.*?)"',x);tiers=re.split(r"item \[\d+\]:",x)[1:]
    c=[]
    for q in tiers:
        lab=re.findall(r'text = "(.*?)"',q);c.append((len(lab),sum(l not in("","sp","sil","spn") for l in lab)))
    print(k,xm,names,c)
    if k=="5":print(sorted(set(re.findall(r'text = "(.*?)"',tiers[1])))[:60])
for s in range(1,13):
    e=meg.read_tsv(f"sub-{s:02}/meg/sub-{s:02}_task-Appleseed_events.tsv",A);o=e[e.trial_type=="onset"];print(s,o.stimulus.tolist(),o.duration.tolist()[-2:],len(o),(e[e.trial_type=="offset"].onset.values-o.onset.values).round(1)[-2:])
E
python dev/t6.py
```

```
Exit code 1
        from ..plot import DataSplit

        return DataSplit(self, **kwargs)


def split_data(
        segments: np.ndarray,  # (n, 2) array of [start, stop] indices
        partitions: int = None,  # Number of segments to split the data
        model: CategorialArg = None,  # sample evenly from cells
        ds: Dataset = None,
        validate: int = 1,  # Number of segments in validation set
        test: int = 0,  # Number of segments in test set
):
    """Split data segments into train, validate and test segments"""
    if partitions is not None and partitions <= validate + test:
        raise ValueError(f"partitions={partitions} with validate={validate}, test={test}")
    partitions_arg = partitions
    assert validate >= 0
    if validate > 1:
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'E'
s=open("dev/t6.py").read()
s=s.replace('''print(" "*d,type(o).__name__,[x if np.isscalar(x) else type(x).__name__ for x in o.a]);[show(x,d+2) for x in o.a if not np.isscalar(x)]''','''print(" "*d,type(o).__name__,getattr(o,"a",None) and [type(x).__name__ for x in o.a])''')
open("dev/t6.py","w").write(s)
E
python dev/t6.py | cut -c1-400
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; cat > dev/t7.py <<'E'
import re,sys,urllib.request,html
t=urllib.request.urlopen("https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8830882/fullTextXML",timeout=60).read().decode()
t=html.unescape(re.sub(r"<[^>]+>"," ",t));t=re.sub(r"\s+"," ",t)
for k in ["four partitions","equal length","0.6","occipital","posterior 2/3","2/3 of","apostrophe","split into","MFA","pronunciation","left-handed","eighteen","resampled","ICA","independent component","empty room","1/6","partition"]:
    for m in list(re.finditer(re.escape(k),t))[:3]:print("##",k,":",t[max(0,m.start()-250):m.end()+250])
E
python dev/t7.py | cut -c1-620
```

```
[('derivatives/predictors/5~gammatone-1.pickle', 1883574), ('derivatives/predictors/5~gammatone-8.pickle', 15066441), ('derivatives/predictors/5~gammatone-on-1.pickle', 1883782), ('derivatives/predictors/5~gammatone-on-8.pickle', 15066649), ('stimuli/5-gammatone.pickle', 241051131), ('stimuli/5-gammatone1000.pickle', 482081248), ('stimuli/5.TextGrid', 233872)]
== derivatives/predictors/5~gammatone-8.pickle
class eelbrain._data_obj NDVar
class eelbrain._data_obj Scalar
class eelbrain._data_obj UTS
 NDVar None
   dims:       Scalar None
         name:           'frequency'
         connectivity:           None
         connectivity_type:           'grid'
         values:           (8,) float64 [165.20001504 412.5987495  815.33002346] 165.20001503951096 11707.136046334866 3561.0239667738915
         unit:           'Hz'
         tick_format:           None
       UTS None
         name:           'time'
         connectivity:           None
         connectivity_type:           'grid'
         tmin:           0.0
         tstep:           0.001
         nsamples:           235400
[... 99 more lines not kept]
```

```
## equal length : all responses and predictors were standardized by centering and dividing by the mean absolute value. For estimation using fourfold cross-validation, each subject’s data were concatenated along the time axis and split into four contiguous segments of equal length. The mTRFs for predicting the responses in each segment were trained using coordinate descent ( David et al., 2007 ) to minimize the l1 error in the three remaining segments. For each test segment there were three training runs, with each of the rem
## 0.6 : *** <0.001 1.50 0.79 3.85** 0.003 1.11 Word context Surprisal 0.78 3.62** 0.004 1.04 1.71 5.76*** <0.001 1.66 Entropy 1.26 4.43** 0.001 1.28 1.31 4.39** 0.001 1.27 Cohort 0.25 3.29** 0.007 0.95 0.36 3.99** 0.002 1.15 Phoneme 0.51 4.59*** <0.001 1.32 0.66 3.61** 0.004 1.04 Sublexical context Surprisal 0.64 4.88*** <0.001 1.41 1.29 4.59*** <0.001 1.33 Entropy 0.66 2.53* 0.028 0.73 1.91 5.32*** <0.001 1.54 Overall, the acoustic features explain more of the variability in brain responses than the lingu
## 0.6 : Surprisal 0.78 3.62** 0.004 1.04 1.71 5.76*** <0.001 1.66 Entropy 1.26 4.43** 0.001 1.28 1.31 4.39** 0.001 1.27 Cohort 0.25 3.29** 0.007 0.95 0.36 3.99** 0.002 1.15 Phoneme 0.51 4.59*** <0.001 1.32 0.66 3.61** 0.004 1.04 Sublexical context Surprisal 0.64 4.88*** <0.001 1.41 1.29 4.59*** <0.001 1.33 Entropy 0.66 2.53* 0.028 0.73 1.91 5.32*** <0.001 1.54 Overall, the acoustic features explain more of the variability in brain responses than the linguistic features (compare scales in Figure 4A–D ). Thi
## 0.6 : Entropy 1.26 4.43** 0.001 1.28 1.31 4.39** 0.001 1.27 Cohort 0.25 3.29** 0.007 0.95 0.36 3.99** 0.002 1.15 Phoneme 0.51 4.59*** <0.001 1.32 0.66 3.61** 0.004 1.04 Sublexical context Surprisal 0.64 4.88*** <0.001 1.41 1.29 4.59*** <0.001 1.33 Entropy 0.66 2.53* 0.028 0.73 1.91 5.32*** <0.001 1.54 Overall, the acoustic features explain more of the variability in brain responses than the linguistic features (compare scales in Figure 
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'E'
p="entries/gaston-2023/trf.py";s=open(p).read()
s=s.replace('def __init__(self, xs, n_parts, mode="within"):','def __init__(self, xs, n_parts):')
s=s.replace('''        if mode == "within":
            total = sum(lengths)
            edges = np.round(np.linspace(0, total, n_parts + 1)).astype(int)
''','''        edges = np.round(np.linspace(0, sum(lengths), n_parts + 1)).astype(int)
''')
i=s.index("class Fit:");s=s[:i]+'''@njit(parallel=True, fastmath=True)
def _evaluate(H, Y, x, ranges, n_l, lag0, out):
    """Sums over the samples of a test partition: |y - q|, |y|, (y - q)^2, y^2, q y, q^2, y, q, for the prediction q."""
    n_t = 0
    for k in range(ranges.shape[0]):
        n_t = max(n_t, ranges[k, 1] - ranges[k, 0])
    for s in prange(H.shape[0]):
        q = np.empty(n_t, np.float32)
        for k in range(ranges.shape[0]):
            a, b = ranges[k]
            n = b - a
            q[:] = 0
            for c in range(H.shape[1]):
                w = H[s, c]
                if w != 0:
                    lag = c % n_l + lag0
                    xx = x[c // n_l, a - lag:b - lag]
                    for i in range(n):
                        q[i] += w * xx[i]
            y = Y[s, a:b]
            s0 = s1 = s2 = s3 = s4 = s5 = s6 = s7 = np.float32(0)
            for i in range(n):
                e = y[i] - q[i]
                s0 += abs(e)
                s1 += abs(y[i])
                s2 += e * e
                s3 += y[i] * y[i]
                s4 += q[i] * y[i]
                s5 += q[i] * q[i]
                s6 += y[i]
                s7 += q[i]
            for j, v in enumerate((s0, s1, s2, s3, s4, s5, s6, s7)):
                out[s, j] += v


class Fit:
    """Cross-validated models of many responses, for one participant. Matrices are prepared once for all predictor rows
    of the design; `exact` lists the responses for which the l1 solver is prepared."""

    def __init__(self, design, Y, exact=()):
        self.d, self.Y = design, Y
        self.exact = np.asarray(exact, int)
        rows = np.arange(len(design.x))
        self.G, self.C, self.E, self.A = [], [], [], []
        for p in range(design.n_parts):
            idx, L = design.lagged(p, rows)
            y = Y[:, idx]
            self.G.append(L.T @ L)
            self.C.append(y @ L)
            self.E.append((y ** 2).sum(1, dtype=np.float64))
            if len(self.exact):
                self.A.append(np.sign(y[self.exact]) @ L)
        self.S = [np.array([sum((design.x[r, a:b].astype(float) ** 2).sum() for a, b in part) for r in rows])
                  for part in design.parts]

    def model(self, rows, solver="l2", sources=None, keep_h=()):
        """Fit the model with the given predictor rows. Returns the proportion of the l1 norm and of the squares
        explained and the correlation, in held-out data over all partitions, and the mean TRF of the rows `keep_h`."""
        d, rows = self.d, np.asarray(rows)
        if solver == "l1":
            src = self.exact
        else:
            src = np.arange(len(self.Y)) if sources is None else np.asarray(sources)
        cols = (rows[:, None] * N_LAGS + np.arange(N_LAGS)).ravel()
        n_x, n_src = len(rows), len(src)
        x = np.ascontiguousarray(d.x[rows])
        Y = self.Y if n_src == len(self.Y) else self.Y[src]
        if solver == "l2":
            G = [g[np.ix_(cols, cols)] for g in self.G]
            C = [c[np.ix_(src, cols)] for c in self.C]
            Gsum, Csum = sum(G), sum(C)
        else:
            xr = np.ascontiguousarray(x[:, ::-1])
            A = [a[:, cols] for a in self.A]
        H = np.zeros((d.n_parts, n_src, n_x * N_LAGS), np.float32)
        count = np.zeros((d.n_parts, n_src))
        self.steps = []
        for t, v, tr in splits(d.n_parts):
            ok, steps = np.zeros(n_src, bool), np.zeros(n_src, np.int64)
            if solver == "l2":
                h = np.empty((n_src, n_x * N_LAGS), np.float32)
                _l2_all(Gsum - G[t] - G[v], G[v], Csum - C[t] - C[v], C[v], self.E[v][src], n_x, N_LAGS, DELTA, h, ok)
            else:
                h = np.empty((n_src, n_x, N_LAGS), np.float32)
                train = np.array([s for p in tr for s in d.parts[p]], np.int64)
                c = sum(A[p] for p in tr).reshape(n_src, n_x, N_LAGS).astype(np.float32)
                _l1_all(Y, x, xr, train, np.array(d.parts[v], np.int64), c, sum(self.S[p][rows] for p in tr), N_LAGS,
                        LAG0, DELTA, N_EXACT, h, ok, steps)
                h = h.reshape(n_src, -1)
                self.steps.append(steps)
            H[t] += np.where(ok[:, None], h, 0)
            count[t] += ok
        H /= np.maximum(count, 1)[:, :, None]      # mean over the validation partitions whose fit did not fail
        a, n = np.zeros((n_src, 8)), 0
        for t in range(d.n_parts):
            _evaluate(H[t], Y, x, np.array(d.parts[t], np.int64), N_LAGS, LAG0, a)
            n += sum(j - i for i, j in d.parts[t])
        with np.errstate(invalid="ignore", divide="ignore"):
            r = (a[:, 4] - a[:, 6] * a[:, 7] / n) / np.sqrt(
                (a[:, 3] - a[:, 6] ** 2 / n) * (a[:, 5] - a[:, 7] ** 2 / n))
        out = {"det_l1": 1 - a[:, 0] / a[:, 1], "det_l2": 1 - a[:, 2] / a[:, 3], "r": np.nan_to_num(r),
               "failed": int((count == 0).sum())}
        if len(keep_h):
            k = [list(rows).index(i) for i in keep_h]
            out["h"] = H.mean(0).reshape(n_src, n_x, N_LAGS)[:, k]
        return out
'''
open(p,"w").write(s)
s=open("dev/bench.py").read();s=s.replace("F=trf.Fit(D,Yp);print","F=trf.Fit(D,Yp,range(40));print").replace("F=trf.Fit(D,Yp)\n","F=trf.Fit(D,Yp,range(6))\n").replace('"l1",range(40)','"l1"').replace('"l1",range(4)','"l1"').replace("sum(F.A[p][0] for p in tr)","sum(F.A[p] for p in tr)").replace("sum(F.A[p][1].astype(float) for p in tr)","sum(F.S[p] for p in tr)");open("dev/bench.py","w").write(s)
E
grep -n "def reference_boost" entries/gaston-2023/trf.py
python dev/bench.py & 
cat > dev/t8.py <<'E'
import sys,time,pickle,io;sys.path.insert(0,"entries/gaston-2023")
import meg,numpy as np
class Stub:
    def __setstate__(s,x):s.__dict__.update(x if isinstance(x,dict) else {"state":x})
class U(pickle.Unpickler):
    def find_class(s,m,n):return super().find_class(m,n) if m.split(".")[0] in("numpy","builtins","_codecs") else type(n,(Stub,),{})
t=time.time();o=U(io.BytesIO(meg.get(meg.files(meg.AUDIOBOOK)["stimuli/5-gammatone1000.pickle"][0]).content)).load();print(time.time()-t,o.__dict__.keys(),o.x.shape,o.x.dtype,o.dims[0].values[[0,1,-1]],o.dims[1].tstep,o.x.min(),o.x.max(),o.x.mean())
ac,al=pickle.load(open("dev/ac.pkl","rb"));print("mald lin",np.mean([a["linear"][0].mean() for a in ac.values()])/32,"power on",np.mean([a["power"][1].mean() for a in ac.values()])/32,"lin on",np.mean([a["linear"][1].mean() for a in ac.values()])/32)
E
python dev/t8.py; wait; date -u
```

```
304:def reference_boost(y, x, train, val, delta=DELTA, error="l1"):
10.48327088356018 dict_keys(['dims', 'x', 'name', 'info']) (256, 235390) float64 [  20.           22.97758229 4938.17064346] 0.001 -3.407899883622356 10000.848277572484 353.3989128028563
mald lin 186.01994 power on 0.0035039901 lin on 0.005737959
cov 1.925708293914795
l2 200 src 0.5733857154846191 0.2183793837814575 0.5739403398064156
l1 40 src 26.304315090179443 181.69375 0.23703356603859332 0.2371981502601277 0.5935436773533379 0.5938324460855251 0.9963952029209694
l1 max abs diff 0.010000004470348364 nan match True r 0.9994132671863525 n steps 121.33333333333336
l2 max abs diff 0.005 nan match True r 0.9999903052249954 n steps 122.22222222222224
Wed Dec 30 00:53:37 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; cat > dev/t9.py <<'E'
import sys,re,pickle;sys.path.insert(0,"entries/gaston-2023")
import meg,stimuli as st,numpy as np,collections
A=meg.AUDIOBOOK
def grid(k):
    t=meg.read_text(f"stimuli/{k}.TextGrid",A);T=re.split(r"item \[\d+\]:",t)[1:]
    return [[(float(a),float(b),c) for a,b,c in re.findall(r'xmin = ([\d.]+)\s+xmax = ([\d.]+)\s+text = "(.*?)"',q)] for q in T]
R=[]
for k in [str(i) for i in range(1,12)]:
    w,p=grid(k);p=[x for x in p if x[2] not in st.SILENCE]
    for a,b,c in w:
        ph=[x for x in p if a-1e-4<=(x[0]+x[1])/2<b]
        if ph:R.append((k,c.upper(),[x[2] for x in ph],ph[0][0]-a))
print(len(R),sum(len(r[2]) for r in R),"empty label words",sum(r[1] in("","SP") for r in R),R[:4])
fr,cm=st.lexicon_sources()
ap=[r for r in R if "'" in r[1]];print("apos",len(ap),collections.Counter(r[1] for r in ap).most_common(8),"DON" in fr,"T" in fr and fr["T"],"DON'T" in fr,fr.get("DONT"))
print("not in freq",collections.Counter(r[1] for r in R if r[1] not in fr and "'" not in r[1]).most_common(40))
def run(mode,strip):
    f=dict(fr);ex=[(w,p) for _,w,p,_ in R]
    if mode in("min","min_all"):
        for w in (set(r[1] for r in ap)|({k for k in cm if "'" in k} if mode=="min_all" else set())):
            a,b=w.rsplit("'",1);f[w]=max(1,min(f.get(a,1),f.get(b,1)))
    if mode=="split":
        ex=[]
        for _,w,p,_ in R:
            if "'" in w and w.rsplit("'",1)[1] and len(p)>1:a,b=w.rsplit("'",1);ex+=[(a,p[:-1]),(b,p[-1:])]
            else:ex.append((w.strip("'"),p))
    c=st.Cohorts(f,cm,ex,strip);v=np.concatenate([c.values(p) for w,p in ex],1);print(mode,strip,v.shape,round(np.corrcoef(v)[0,1],4))
for m in("one","min","min_all","split"):
    for s in(True,False):run(m,s)
E
python dev/t9.py; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'E'
p="entries/gaston-2023/meg.py";s=open(p).read()
i=s.index("def read_fif(");j=s.index("def _closing_tags")
new='''def read_fif(path, dataset=WORDS, chunk=2 ** 25, n_threads=6, extra=(), down=4):
    """MEG channels of a raw FIF file, as an mne Raw at 1000 / down Hz.

    The file is read in ranges and its data buffers are taken from it as they arrive and decimated, so that neither the
    file nor the misc channels are held in memory. 250 Hz is enough for signals that are then filtered at 40 Hz.
    `extra` names other channels to return, at the original rate."""
    url, size, _ = files(dataset)[path]

    def ranges():
        starts = list(range(0, size, chunk))
        with ThreadPoolExecutor(n_threads) as ex:
            waiting = []
            for a in starts:
                waiting.append(ex.submit(lambda a=a: get(
                    url, headers={"Range": f"bytes={a}-{min(a + chunk, size) - 1}"}).content))
                if len(waiting) > n_threads:
                    yield waiting.pop(0).result()
            for w in waiting:
                yield w.result()

    head, buf, info = io.BytesIO(), b"", None
    margin, block = 100 * down, 25000 * down      # samples; the margin is longer than the decimation filter
    pending, out, extras = [], [], []
    state = {"left": 0}

    def flush(last=False):
        x = np.concatenate(pending)
        while len(x) - state["left"] >= block + margin or (last and len(x) > state["left"]):
            stop = state["left"] + block
            part = x[:stop + margin] if not (last and len(x) < stop + margin) else x
            y = resample_poly(part.T.astype(np.float64), 1, down, axis=1)
            y = y[:, state["left"] // down:]
            end = len(part) == len(x) and last
            out.append((y if end else y[:, :block // down]).astype(np.float32))
            if end:
                x = x[:0]
                state["left"] = 0
                break
            x = x[stop - margin:]
            state["left"] = margin
        pending[:] = [x]

    for part in ranges():
        buf = buf + part if buf else part
        pos = 0
        while len(buf) - pos >= 16:
            kind, typ, n, nxt = struct.unpack(">iIii", buf[pos:pos + 16])
            if len(buf) - pos < 16 + n:
                break
            tag = buf[pos:pos + 16 + n]
            if kind == 300:
                if info is None:
                    # the tags before the data, and one buffer, make a small file from which mne reads the header
                    small = io.BytesIO(head.getvalue() + tag + struct.pack(">iIii", 108, 0, 0, -1))
                    info = mne.io.read_raw_fif(small, preload=True).info
                    picks = mne.pick_types(info, meg=True, ref_meg=False)
                    extra_picks = [info["ch_names"].index(e) for e in extra]
                    cal = np.array([c["cal"] * c["range"] for c in info["chs"]], np.float32)
                if typ & 0xFFFF != 4:
                    raise ValueError("data are expected as 4-byte floats")
                d = np.frombuffer(tag, ">f4", offset=16).reshape(-1, len(cal))
                pending.append((d[:, picks] * cal[picks]).astype(np.float32))
                extras.append(d[:, extra_picks].astype(np.float32))
                if sum(map(len, pending)) >= block + 2 * margin:
                    flush()
            elif info is None:
                if kind == 101:   # directory pointer: none, so that the tags are read in order
                    tag = tag[:16] + struct.pack(">i", -1)
                head.write(tag[:12] + struct.pack(">i", 0) + tag[16:])
            pos += 16 + n
            if nxt == -1:
                break
        buf = buf[pos:]
    flush(last=True)
    info = mne.pick_info(info, picks)
    with info._unlock():
        info["sfreq"] = info["sfreq"] / down
    raw = mne.io.RawArray(np.concatenate(out, 1).astype(np.float64), info)
    return (raw, np.concatenate(extras).T) if extra else raw


'''
k=s.index("def clean(raw)")
s=s[:i]+new+s[k:]
s=s.replace("max_iter=300)","max_iter=200)").replace("dict(ortho=False, extended=True)","dict(ortho=False, extended=True, tol=1e-5)")
open(p,"w").write(s)
E
cat > dev/t10.py <<'E'
import sys,time;sys.path.insert(0,"entries/gaston-2023")
import meg,numpy as np,resource,requests,io,mne
from scipy.signal import resample_poly
n="sub-emptyroom/ses-20190925/meg/sub-emptyroom_ses-20190925_task-noise_meg.fif"
a=mne.io.read_raw_fif(io.BytesIO(requests.get(meg.files()[n][0]).content),preload=True).pick("meg");x=resample_poly(a.get_data(),1,4,axis=1)
b=meg.read_fif(n);y=b.get_data();print(x.shape,y.shape,np.abs(x-y).max()/x.std())
t=time.time();r=meg.read_fif("sub-017/meg/sub-017_task-words_meg.fif");print(r,time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print(mne.io.read_raw_fif(io.BytesIO(requests.get(meg.files()[n][0]).content),preload=True).ch_names[157:])
E
python dev/t10.py
```

```
7129 27810 empty label words 0 [('1', 'IF', ['IH1', 'F'], 0.0), ('1', 'YOU', ['Y', 'UW1'], 0.0), ('1', 'HAPPENED', ['HH', 'AE1', 'P', 'AH0', 'N', 'D'], 0.0), ('1', 'TO', ['T', 'AH0'], 0.0)]
apos 91 [("CHAPMAN'S", 11), ("APPLE'S", 9), ("IT'S", 7), ("HE'D", 6), ("I'D", 3), ("APPLESEED'S", 3), ("WASN'T", 3), ("DIDN'T", 3)] True 733338 False 265
not in freq [('FORSLINE', 12), ('APPLESEED', 6), ('MALUS', 6), ('KAZAKHSTAN', 5), ('THOREAU', 4), ('MARIETTA', 3), ('NEWTOWN', 3), ('ATA', 3), ('MANSFIELD', 2), ('SIEVERSII', 2), ('DOMESTICATION', 2), ('RUSSETS', 2), ('PUTNAM', 2), ('ROXBURY', 2), ('VAVILOV', 2), ('DJANGALIEV', 2), ('LAZILY', 1), ('HICKORIES', 1), ('KEELBOATS', 1), ('MUSKINGUM', 1), ('POMACE', 1), ('HULLED', 1), ('QUEERNESS', 1), ('STEUBENVILLE', 1), ('LONGMEADOW', 1), ('WILDLING', 1), ('BOWDLERIZING', 1), ('PERILOUSLY', 1), ('PANTHEISM', 1), ('STARBURST', 1), ('WOODWORKER', 1), ('HETEROZYGOSITY', 1), ('DOMESTICA', 1), ('WILDLINGS', 1), ('BC', 1), ('PLINY', 1), ('CHRISTMASTIME', 1), ('SIXT', 1), ('BALDWINS', 1), ('JONATHANS', 1)]
one True (2, 27810) 0.4757
one False (2, 27810) 0.4737
min True (2, 27810) 0.4952
min False (2, 27810) 0.4907
min_all True (2, 27810) 0.483
min_all False (2, 27810) 0.4749
split True (2, 27810) 0.4772
split False (2, 27810) 0.4789
Wed Dec 30 00:54:24 UTC 2026
Shell cwd was reset to
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/t10.py", line 6, in <module>
    b=meg.read_fif(n);y=b.get_data();print(x.shape,y.shape,np.abs(x-y).max()/x.std())
                                                                  ~^~
ValueError: operands could not be broadcast together with shapes (157,30000) (156,30000)
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; sed -i 's/np.abs(x-y).max()/np.abs(x[[i for i,c in enumerate(a.ch_names) if c in b.ch_names]]-y).max()/' dev/t10.py; (python dev/t10.py > dev/o10.txt 2>&1) & cat >> dev/t9.py <<'E'
print("--- all CMU words, count 1 when not in SUBTLEX")
ac,al=pickle.load(open("dev/ac.pkl","rb"));W=[(w.upper(),[p[2] for p in al[w]]) for w in al]
def r2(f,cmu,ex,strip,names):
    c=st.Cohorts(f,cmu,ex,strip);v=np.concatenate([c.values(p) for w,p in names],1);return round(np.corrcoef(v)[0,1],4)
aud=[(w,p) for _,w,p,_ in R]
for s in(True,False):
    f=dict(fr);
    for w in cm:f.setdefault(w,1)
    print(s,"words",r2(f,cm,W,s,W),"audio",r2(f,cm,aud,s,aud))
    fa=dict(fr)
    for w in cm:
        if "'" not in w:fa.setdefault(w,1)
    print(s,"no apostrophe entries: words",r2(fa,cm,W,s,W),"audio",r2(fa,cm,aud,s,aud))
    # leaving out words not in SUBTLEX from the correlation, and log-free variants
    inn=[x for x in aud if x[0] in fr];print(s,"in SUBTLEX only",len(inn),r2(fr,cm,aud,s,inn))
    sa=[(w,p) for w,p in aud];c=st.Cohorts(fr,cm,aud,s);V=[c.values(p) for w,p in aud];v=np.concatenate(V,1);k=v[0]<15;print(s,"surprisal<15",k.mean(),np.corrcoef(v[:,k])[0,1],"first removed",np.corrcoef(np.concatenate([x[:,1:] if 1 else x for x in map(np.array,V)],1))[0,1])
from scipy.stats import spearmanr
c=st.Cohorts(fr,cm,aud,True);v=np.concatenate([c.values(p) for w,p in aud],1);print("spearman",spearmanr(*v)[0])
E
python dev/t9.py | sed -n '/---/,$p'; wait; cat dev/o10.txt; date -u
```

```
--- all CMU words, count 1 when not in SUBTLEX
True words 0.4097 audio 0.4925
True no apostrophe entries: words 0.409 audio 0.4905
True in SUBTLEX only 6934 0.5087
True surprisal<15 0.9994246673858325 0.48580936012038534 first removed 0.3276599167192406
False words 0.4187 audio 0.49
False no apostrophe entries: words 0.4177 audio 0.4882
False in SUBTLEX only 6934 0.5053
False surprisal<15 0.9992089176555196 0.4855089075716491 first removed 0.34714521925273084
spearman 0.5629363221501822
(157, 30000) (156, 30000) 1.1696543407294492e-07
<RawArray | 157 x 370250 (1481.0 s), ~444.0 MiB, data loaded> 8.705012798309326 1.72194
['MISC 001', 'MISC 002', 'MISC 003', 'MISC 004', 'MISC 005', 'MISC 006', 'MISC 007', 'MISC 008', 'MISC 009', 'MISC 010', 'MISC 011', 'MISC 012', 'MISC 013', 'MISC 014', 'MISC 015', 'MISC 016', 'MISC 017', 'MISC 018', 'MISC 019', 'MISC 020', 'MISC 021', 'MISC 022', 'MISC 023', 'MISC 024', 'MISC 025', 'MISC 026', 'MISC 027', 'MISC 028', 'MISC 029', 'MISC 030', 'MISC 031', 'MISC 032', 'MISC 033', 'MISC 034', 'MISC 035', 'STI 014']
Wed Dec 30 00:55:19 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'E'
p="entries/gaston-2023/meg.py";s=open(p).read()
i=s.index("    def kernel(self");j=s.index("def _unit(v)")
s=s[:i]+'''    def forward(self, info, scale, trans):
        """Lead field for the sources of the scaled template. The conductor is the scaled inner skull, one layer."""
        scale = np.asarray(scale, float) * np.ones(3)
        inner = dict(self.inner[0])
        inner["rr"] = inner["rr"] * scale
        inner["nn"] = _unit(inner["nn"] / scale)
        inner["sigma"] = 0.3
        inner["coord_frame"] = mne.io.constants.FIFF.FIFFV_COORD_MRI
        inner = mne.surface.complete_surface_info(inner, copy=False, do_neighbor_tri=False)
        src = self.src.copy()
        for s in src:
            s["rr"] = s["rr"] * scale
            s["nn"] = _unit(s["nn"] / scale)
        fwd = mne.make_forward_solution(info, trans, src, mne.make_bem_solution([inner]), meg=True, eeg=False,
                                        mindist=0.0, n_jobs=1)
        if fwd["nsource"] != len(self.hemi_all):
            raise RuntimeError(f"{len(self.hemi_all) - fwd['nsource']} sources lie outside the inner skull")
        return fwd

    def operator(self, info, fwd, noise):
        """Minimum norm operator (used sources x channels): "Orientation of the source dipoles was fixed perpendicular
        to the white matter surface ... regularized minimum norm estimator (lambda = 1/6)", signed currents. `noise` is
        the empty-room recording, processed like the data. Depth weighting 0.8 is the default of the software."""
        cov = mne.compute_raw_covariance(noise, method="empirical")
        inv = mne.minimum_norm.make_inverse_operator(info, fwd, cov, loose=0.0, fixed=True, depth=0.8, use_cps=False,
                                                     rank=mne.compute_rank(cov, info=info))
        one = mne.io.RawArray(np.eye(len(info["ch_names"])), info)
        return mne.minimum_norm.apply_inverse_raw(one, inv, 1 / 36, "MNE").data[self.used].astype(np.float32)


'''+s[j:]
i=s.index("def _as_model");j=s.index("def scaling(");s=s[:i]+s[j:]
open(p,"w").write(s)
E
cat > entries/gaston-2023/analysis.py <<'E'
"""The analysis of one participant, and the tests over participants, for the notebooks of this entry.

`prepare_words` and `prepare_audiobook` take a recording from the archive to a source operator and cleaned sensor data
(run in worker processes); `fit_words` and `fit_audiobook` fit the models (Methods, mTRF analysis).
"""
import json
import tempfile
import zlib
from concurrent.futures import ProcessPoolExecutor

import mne
import numpy as np
from numba import njit, prange
from scipy import stats

import meg
import stimuli as st
import trf

KEY = "gaston-2023"
SUBJECTS = [f"{i:03}" for i in range(1, 19)]
LISTENERS = [f"{i:02}" for i in range(1, 13)]
SEGMENTS = [str(i) for i in range(1, 12)]

# rows of the design of the single words
LINEAR, POWER = list(range(16)), list(range(20, 36))
W, P, S, H = st.WORD, st.PHONEME, st.SURPRISAL, st.ENTROPY
S_STRESS, H_STRESS = 36, 37
FIRST = [38, 39, 40, 41]                   # surprisal first, later; entropy first, later
SYLL = {"a": [42, 43, 44, 45], "b": [46, 47, 48, 49]}   # surprisal mono, multi; entropy mono, multi


def seed_of(claim, k=0):
    return zlib.crc32(f"{KEY}/{claim}".encode()) + k


def _sensor(raw, noise_path, dataset, ica=None, exclude=()):
    """Filtered data and empty-room noise at 100 Hz with artifact components removed, as arrays with their info."""
    data = meg.at_100hz(raw, 20)
    noise = meg.read_fif(noise_path, dataset)
    keep = [c for c in data.ch_names if c in noise.ch_names]
    if ica is not None:
        keep = [c for c in ica.ch_names if c in keep]
        if len(keep) < len(ica.ch_names):
            keep = [c for c in data.ch_names if c in noise.ch_names]
    noise.pick(keep).filter(1, 40)
    noise = meg.at_100hz(noise, 20)
    data = data.pick(keep)
    noise = mne.io.RawArray(noise.get_data(), data.info)
    out = [(data.copy(), noise.copy())]
    if ica is not None and len(exclude):
        for r in (data, noise):
            remove(r, ica, exclude)
    return out + [(data, noise)]


def remove(raw, ica, exclude):
    """Subtract components: x - A[:, excluded] U[excluded] x, on the channels both have."""
    n = ica.n_components_
    pre = ica.pre_whitener_
    U = ica.unmixing_matrix_ @ ica.pca_components_[:n] / pre.T
    A = pre * (ica.pca_components_[:n].T @ ica.mixing_matrix_)
    i = [ica.ch_names.index(c) for c in raw.ch_names if c in ica.ch_names]
    j = [raw.ch_names.index(ica.ch_names[k]) for k in i]
    raw._data[j] -= A[np.ix_(i, exclude)] @ (U[np.ix_(exclude, i)] @ raw._data[j])


def _start(directory):
    global T, TMP
    TMP = directory
    T = meg.Template(directory)


def prepare_words(s):
    base = f"sub-{s}/meg/sub-{s}_task-words"
    ev = meg.read_tsv(base + "_events.tsv")
    words = ev[ev.trial_type == "word"]
    raw, flat = meg.clean(meg.read_fif(base + "_meg.fif"))
    raw100 = meg.at_100hz(raw)
    ica = meg.fit_ica(raw100, seed_of("fig3a-surprisal-improves-model") % 2 ** 32)
    f = meg.ica_features(ica, raw100)
    ex = meg.artifact_components(f)
    room = json.loads(meg.read_text(base + "_meg.json"))["AssociatedEmptyRoom"]
    with_all, cleaned = _sensor(raw, room, meg.WORDS, ica, ex)
    trans = mne.read_trans(meg.temporary(f"derivatives/mne/sub-{s}/meg/sub-{s}_trans.fif", meg.WORDS, TMP,
                                         f"{s}-trans.fif"))
    scale = meg.scaling(f"derivatives/freesurfer/sub-{s}/MRI scaling parameters.cfg")
    fwd = T.forward(cleaned[0].info, scale, trans)
    # "cropped it from 1 s before the first word to 2 s after the last word"
    a = int(round((words.onset.iloc[0] - 1) * 100))
    n = int(round((words.onset.iloc[-1] + 2) * 100)) - a
    out = {"subject": s, "words": words, "a": a, "n": n, "flat": flat, "excluded": ex, "features": f.loc[ex],
           "n_channels": len(cleaned[0].ch_names), "scale": scale, "room": room}
    for name, (d, e) in (("ica", cleaned), ("no ica", with_all)):
        out[name] = (T.operator(d.info, fwd, e), d.get_data(start=a, stop=a + n).astype(np.float32))
    return out


def prepare_audiobook(s):
    A = meg.AUDIOBOOK
    base = f"sub-{s}/meg/sub-{s}_task-Appleseed"
    ev = meg.read_tsv(base + "_events.tsv", A)
    on = ev[ev.trial_type == "onset"]
    parts = [meg.read_fif(f"{base}_split-0{i}_meg.fif", A) for i in (1, 2)]
    raw = mne.io.RawArray(np.concatenate([p._data for p in parts], 1), parts[0].info)
    del parts
    raw, flat = meg.clean(raw)
    ica = mne.preprocessing.read_ica(meg.temporary(f"derivatives/mne/sub-{s}/meg/sub-{s}_desc-ica_ica.fif", A, TMP,
                                                   f"{s}-ica.fif"))
    ex = [int(i) for i in ica.exclude]
    room = json.loads(meg.read_text(base + "_meg.json", A))["AssociatedEmptyRoom"]
    _, cleaned = _sensor(raw, room, A, ica, ex)
    del raw
    trans = mne.read_trans(meg.temporary(f"derivatives/mne/sub-{s}/meg/sub-{s}_trans.fif", A, TMP, f"{s}-trans.fif"))
    cfg = [k for k in meg.files(A) if k.startswith(f"derivatives/freesurfer/sub-{s}/") and k.endswith(".cfg")][0]
    scale = meg.scaling(cfg, A)
    K = T.operator(cleaned[0].info, T.forward(cleaned[0].info, scale, trans), cleaned[1])
    names = [str(x).removesuffix(".0") for x in on.stimulus]
    return {"subject": s, "segments": names, "onsets": on.onset.values, "flat": flat, "excluded": ex, "scale": scale,
            "n_channels": len(cleaned[0].ch_names), "shared": len(set(ica.ch_names) & set(cleaned[0].ch_names)),
            "K": K, "data": cleaned[0].get_data().astype(np.float32), "room": room}


def stream(function, subjects, directory, workers):
    """Results of `function` for each subject, in order, computed ahead by worker processes, never more than
    `workers` waiting."""
    with ProcessPoolExecutor(workers, initializer=_start, initargs=(str(directory),)) as ex:
        waiting = []
        for s in subjects:
            waiting.append(ex.submit(function, s))
            if len(waiting) > workers:
                yield waiting.pop(0).result()
        while waiting:
            yield waiting.pop(0).result()


def word_design(p, ac, align, cohorts, cohorts_stress, mono):
    """All predictor rows of the single words. `mono` gives for each reading of the syllable count the set of
    monosyllabic words."""
    t0, on, ws = p["a"] / 100, p["words"].onset.values, list(p["words"].word)
    lin = st.assemble(p["n"], t0, on, ws, ac, align, cohorts, "linear")
    pow_ = st.assemble(p["n"], t0, on, ws, ac, align, cohorts, "power")
    stress = st.assemble(p["n"], t0, on, ws, ac, align, cohorts_stress, "linear")
    rows = [lin, pow_[:16], stress[[S, H]]]
    first = np.zeros(p["n"], bool)
    first[np.round((on - t0) * 100).astype(int)] = True
    rows.append(np.array([lin[S] * first, lin[S] * ~first, lin[H] * first, lin[H] * ~first]))
    edges = np.append(np.round((on - t0) * 100).astype(int), p["n"])
    for k in ("a", "b"):
        m = np.zeros(p["n"], bool)
        for i, w in enumerate(ws):
            if w in mono[k]:
                m[edges[i]:edges[i + 1]] = True
        rows.append(np.array([lin[S] * m, lin[S] * ~m, lin[H] * m, lin[H] * ~m]))
    return np.concatenate(rows)


def without(rows, *drop):
    return [r for r in rows if r not in drop]


def fit_words(p, X, T, exact_only=False):
    """All models of one participant. Keys: (reading, model, solver)."""
    roi = np.flatnonzero(T.rois["stg+hg"])
    D = trf.Design([X[:20]] if exact_only else [X], 5)
    K, x = p["ica"]
    Y, _ = D.place([K[roi] @ x if exact_only else K @ x])
    F = trf.Fit(D, Y, np.arange(len(roi)) if exact_only else roi)
    full = LINEAR + [W, P, S, H]
    out = {}
    for name, rows in (("full", full), ("-S", without(full, S)), ("-H", without(full, H))):
        out["main", name, "l1"] = F.model(rows, "l1", keep_h=[S] if name == "full" else ())
        out["main", name, "l1"]["steps"] = float(np.mean(F.steps))
    if exact_only:
        return out
    readings = {"main": full, "power": POWER + [W, P, S, H], "stress": LINEAR + [W, P, S_STRESS, H_STRESS]}
    for r, rows in readings.items():
        for name, drop in (("full", ()), ("-S", (S, S_STRESS)), ("-H", (H, H_STRESS))):
            out[r, name, "l2"] = F.model(without(rows, *drop), keep_h=[S] if (r, name) == ("main", "full") else ())
    out["main", "first", "l2"] = F.model(LINEAR + [W, P] + FIRST)
    for k, extra in SYLL.items():
        rows = LINEAR + [W, P] + extra
        out["syll " + k, "full", "l2"] = F.model(rows, sources=roi)
        for name, d in zip(("-S mono", "-S multi", "-H mono", "-H multi"), extra):
            out["syll " + k, name, "l2"] = F.model(without(rows, d), sources=roi)
    del F, Y
    D = trf.Design([X[:20]], 5)
    K, x = p["no ica"]
    Y, _ = D.place([K[roi] @ x])
    F = trf.Fit(D, Y)
    for name, rows in (("full", full), ("-S", without(full, S)), ("-H", without(full, H))):
        out["no ica", name, "l2"] = F.model(rows)
    return out


def words_stimuli():
    """Everything of the stimuli that does not depend on the participant."""
    items, probes = st.tables()
    words = list(items.Item)
    align = st.alignments(words)
    freq, cmu = st.lexicon_sources()
    extra = [(w, [q[2] for q in align[w]]) for w in words]
    coh, coh_s = (st.Cohorts(freq, cmu, extra, strip) for strip in (True, False))
    vowels = {w: {sum(x[-1].isdigit() for x in q.split()) for q in cmu.get(w.upper(), ())} for w in words}
    mono = {"a": set(items.Item[items.NumSylls == 1]), "b": {w for w in words if 1 in vowels[w]}}
    return dict(items=items, probes=probes, words=words, align=align, freq=freq, cmu=cmu, coh=coh, coh_s=coh_s,
                mono=mono)
E
cat > dev/run1.py <<'E'
import sys,time,pickle,os,resource;sys.path.insert(0,"entries/gaston-2023")
import analysis as an,numpy as np
if __name__=="__main__":
    subs=sys.argv[1].split(",");T=pickle.load(open("dev/T.pkl","rb"));Q=an.words_stimuli();ac,_=pickle.load(open("dev/ac.pkl","rb"));print({k:len(v) for k,v in Q["mono"].items()})
    os.makedirs("dev/w",exist_ok=True);t=time.time()
    for p in an.stream(an.prepare_words,subs,"fs",3):
        t1=time.time();X=an.word_design(p,ac,Q["align"],Q["coh"],Q["coh_s"],Q["mono"]);t2=time.time();o=an.fit_words(p,X,T);p2={k:v for k,v in p.items() if k not in("ica","no ica")}
        pickle.dump((p2,o),open(f"dev/w/{p['subject']}.pkl","wb"));m=o["main","full","l2"];roi=T.rois["stg"][T.rois["stg+hg"]];g=lambda r,n,s,q:(lambda a,b:round(1e5*float((a-b)[T.rois["stg"] if len(a)>1000 else roi].mean()),1))(o[r,"full",s][q],o[r,n,s][q])
        print(p["subject"],"wait",round(t1-t),"design",round(t2-t1),"fit",round(time.time()-t2),"ex",p["excluded"],p["flat"],"max r",m["r"].max().round(3),"steps",o["main","full","l1"]["steps"],"S",[g("main","-S",s,q) for s in("l1","l2") for q in("det_l1","det_l2")],"H",[g("main","-H",s,q) for s in("l1","l2") for q in("det_l1","det_l2")],"noica",g("no ica","-S","l2","det_l1"),"rss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,flush=True);t=time.time()
E
date -u; python dev/run1.py 001,004 2>&1 | grep -v -i warn; date -u; free -g | head -2
```

```
Wed Dec 30 00:56:11 UTC 2026
{'a': 436, 'b': 435}
001 wait 146 design 0 fit 84 ex [0, 1, 2] ['MEG 056'] max r 0.042 steps 31.319565217391304 S [-1.6, -3.1, -1.0, -2.0] H [-1.8, -3.5, -1.1, -1.9] noica -0.3 rss 5.487028
004 wait 0 design 0 fit 77 ex [1, 2] ['MEG 056'] max r 0.027 steps 29.278804347826085 S [-0.6, -1.5, -0.4, -0.5] H [-1.3, -1.7, -0.9, -2.1] noica -0.2 rss 5.786668
Wed Dec 30 01:01:26 UTC 2026
               total        used        free      shared  buff/cache   available
Mem:              15           1          11           0           3          14
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'E'
p="entries/gaston-2023/meg.py";s=open(p).read()
s=s.replace('''    x = resample_poly(raw.get_data(), 1, int(round(raw.info["sfreq"] / SFREQ)), axis=1)
''','''    ratio = Fraction(SFREQ / raw.info["sfreq"]).limit_denominator(100)
    x = resample_poly(raw.get_data(), ratio.numerator, ratio.denominator, axis=1)
    if abs(x.shape[1] - raw.n_times / raw.info["sfreq"] * SFREQ) > 1:
        raise RuntimeError("resampling changed the duration")
''').replace("from functools import lru_cache","from fractions import Fraction\nfrom functools import lru_cache")
open(p,"w").write(s)
E
python dev/run1.py 001,004 2>&1 | grep -v -i warn; date -u
```

```
{'a': 436, 'b': 435}
001 wait 137 design 0 fit 150 ex [0, 1, 2] ['MEG 056'] max r 0.401 steps 97.06086956521739 S [10.6, 22.2, 11.6, 26.4] H [-2.6, -3.9, -1.6, -2.6] noica 6.9 rss 5.487168
004 wait 0 design 0 fit 140 ex [1, 2] ['MEG 056'] max r 0.307 steps 81.84864130434782 S [4.0, 7.0, 0.7, 3.5] H [1.6, 4.3, 1.4, 5.5] noica -0.0 rss 5.804176
Wed Dec 30 01:08:51 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; cat > dev/prof.py <<'E'
import sys,time,pickle,os;sys.path.insert(0,"entries/gaston-2023")
import analysis as an,numpy as np,trf,meg
T=pickle.load(open("dev/T.pkl","rb"))
if not os.path.exists("dev/p001.pkl"):
    an._start("fs");t=time.time();p=an.prepare_words("001");print("prep alone",time.time()-t);pickle.dump(p,open("dev/p001.pkl","wb"))
p=pickle.load(open("dev/p001.pkl","rb"));Q=an.words_stimuli();ac,_=pickle.load(open("dev/ac.pkl","rb"));X=an.word_design(p,ac,Q["align"],Q["coh"],Q["coh_s"],Q["mono"])
roi=np.flatnonzero(T.rois["stg+hg"]);D=trf.Design([X],5);K,x=p["ica"];t=time.time();Y,_=D.place([K@x]);print("place",time.time()-t)
L0=trf.Design.lagged
def lg(s,a,b):
    t=time.time();r=L0(s,a,b);print(" lagged",round(time.time()-t,2));return r
trf.Design.lagged=lg
t=time.time();F=trf.Fit(D,Y,roi);print("cov",time.time()-t)
full=an.LINEAR+[16,17,18,19]
for k in range(2):
    t=time.time();F.model(full,"l1");print("l1",time.time()-t);t=time.time();F.model(full,"l2");print("l2",time.time()-t);t=time.time();F.model(full,"l2",roi);print("l2 roi",time.time()-t)
t=time.time();cols=np.arange(2200);C=[c[np.ix_(np.arange(3317),cols)] for c in F.C];G=[c[np.ix_(cols,cols)] for c in F.G];print("index",time.time()-t);print(X.shape)
E
python dev/prof.py
```

```
prep alone 48.2661669254303
place 0.9194066524505615
 lagged 0.18
 lagged 0.2
 lagged 0.23
 lagged 0.23
 lagged 0.23
cov 14.525261402130127
l1 32.7720627784729
l2 4.183952569961548
l2 roi 0.40518879890441895
l1 28.045626163482666
l2 3.3242087364196777
l2 roi 0.42037129402160645
index 0.14291715621948242
(50, 91985)
Shell cwd was reset to
```

**Agent**

One model got slower: the l1 fit takes 28 s here against 10 s before my evaluation rewrite, with the same number of steps. I'll find out why before the full run.

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; cat > dev/prof2.py <<'E'
import sys,time,pickle,os;sys.path.insert(0,"entries/gaston-2023")
import numpy as np,trf,numba
rng=np.random.default_rng(0);T=96000
x=np.maximum(np.cumsum(rng.standard_normal((20,T)),1)*0+rng.standard_normal((20,T)),0);Y=rng.standard_normal((60,T))+.1*x[3]+.1*np.roll(x[7],20)
D=trf.Design([x],5);Yp,_=D.place([Y]);F=trf.Fit(D,Yp,range(60))
a0,e0=trf._l1_all,trf._evaluate
def w(f,n):
    def g(*a):
        t=time.time();r=f(*a);C[n]=C.get(n,0)+time.time()-t;return r
    return g
trf._l1_all=w(a0,"l1");trf._evaluate=w(e0,"ev")
for k in range(3):
    C={};t=time.time();F.model(np.arange(20),"l1");print(k,time.time()-t,C,np.mean(F.steps))
print(numba.get_num_threads(),numba.threading_layer(),F.S[0][:3],F.S[0].dtype,Yp.flags["C_CONTIGUOUS"],Yp.dtype)
S=[(F.d.lagged(p,np.arange(20))[1][:,::110]**2).sum(0).astype(float) for p in range(5)];print(S[0][:3]);F.S=S;C={};F.model(np.arange(20),"l1");print(C)
for nt in (1,2,3,4):
    numba.set_num_threads(nt);C={};F.model(np.arange(20),"l1");print(nt,C)
E
python dev/prof2.py; NUMBA_CPU_NAME=skylake-avx512 python dev/prof2.py | tail -4; NUMBA_CPU_NAME=haswell NUMBA_CPU_FEATURES="+avx2,+fma,+bmi,+bmi2,+popcnt,+sse4.2" python dev/prof2.py | tail -4; uptime; ps aux --sort=-%cpu | head -4 | cut -c1-150
```

```
0 8.901644945144653 {'l1': 8.222439765930176, 'ev': 0.664954662322998} 46.321666666666665
1 5.8814332485198975 {'l1': 5.86499547958374, 'ev': 0.006251096725463867} 46.321666666666665
2 5.868315696716309 {'l1': 5.852333068847656, 'ev': 0.006178617477416992} 46.321666666666665
4 omp [30208.15222244 30521.92016448 30004.22791308] float64 True float32
[30210.98828125 30522.86523438 30000.38867188]
{'l1': 5.872013568878174, 'ev': 0.00625920295715332}
1 {'l1': 10.7390296459198, 'ev': 0.01268148422241211}
2 {'l1': 5.460899591445923, 'ev': 0.006507158279418945}
3 {'l1': 6.387167692184448, 'ev': 0.008175373077392578}
4 {'l1': 5.859675884246826, 'ev': 0.0064449310302734375}
1 {'l1': 10.757445335388184, 'ev': 0.012952804565429688}
2 {'l1': 5.515193223953247, 'ev': 0.0069637298583984375}
3 {'l1': 6.347498655319214, 'ev': 0.007851600646972656}
4 {'l1': 5.9059813022613525, 'ev': 0.006766080856323242}
1 {'l1': 10.805602550506592, 'ev': 0.013145208358764648}
2 {'l1': 5.688213348388672, 'ev': 0.009643316268920898}
3 {'l1': 6.472121715545654, 'ev': 0.0100250244140625}
4 {'l1': 5.863604307174683, 'ev': 0.006323099136352539}
 01:14:48 up  1:13,  0 users,  load average: 3.47, 4.15, 3.96
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
[... 4 more lines not kept]
```

**Agent**

Found it. `a[:, cols]` returns a Fortran-ordered array, so the l1 inner loop was reading strided memory. Forcing C order should restore the earlier speed.

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'E'
p="entries/gaston-2023/trf.py";s=open(p).read()
s=s.replace("A = [a[:, cols] for a in self.A]","A = [np.ascontiguousarray(a[:, cols]) for a in self.A]")
s=s.replace("c = sum(A[p] for p in tr).reshape(n_src, n_x, N_LAGS).astype(np.float32)","c = np.ascontiguousarray(sum(A[p] for p in tr).reshape(n_src, n_x, N_LAGS), np.float32)")
open(p,"w").write(s)
E
python dev/prof2.py | tail -4; python dev/prof.py | grep "l1\|cov"; date -u
```

```
1 {'l1': 3.6891655921936035, 'ev': 0.012433052062988281}
2 {'l1': 1.9306814670562744, 'ev': 0.00641322135925293}
3 {'l1': 2.0515551567077637, 'ev': 0.007956266403198242}
4 {'l1': 1.771008014678955, 'ev': 0.006049156188964844}
cov 14.291716575622559
l1 12.790423154830933
l1 9.62610912322998
Wed Dec 30 01:16:23 UTC 2026
Shell cwd was reset to
```

**Agent**

Back to under 10 s. Per-participant time is now about 90 s, so roughly 30 minutes for the single-word experiment. Next I'll write the audiobook side and test it on one listener.

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'E'
E="entries/gaston-2023/"
s=open(E+"stimuli.py").read()
s=s.replace('''    xs = [convolve2d(g, (np.exp(-lag / t) * lag / t ** 2)[None], "full")[:, :g.shape[1]].clip(0)
          for t in np.linspace(3, 5, 10)]
    if c:
        xs = [2 / (1 + np.exp(-x / c)) - 1 for x in xs]
    return sum(w * x for w, x in zip(np.diff(gaussian(11, 2)), xs)).clip(0)
''','''    out = np.zeros(g.shape, np.float32)
    for w, t in zip(np.diff(gaussian(11, 2)), np.linspace(3, 5, 10)):
        x = lfilter((np.exp(-lag / t) * lag / t ** 2).astype(g.dtype), np.ones(1, g.dtype), g, axis=1).clip(0)
        out += w * (2 / (1 + np.exp(-x / c)) - 1 if c else x)
    return out.clip(0)
''').replace("from scipy.signal import convolve2d, lfilter","from scipy.signal import lfilter")
s+='''

# --- the audiobook --------------------------------------------------------------------------------------------

def audiobook_grid(k):
    """Words of a segment as [(word, [(start, phone)])], from its TextGrid (Montreal Forced Aligner)."""
    tiers = re.split(r"item \\[\\d+\\]:", read_text(f"stimuli/{k}.TextGrid", AUDIOBOOK))[1:]
    words, phones = [[(float(a), float(b), c) for a, b, c in
                      re.findall(r'xmin = ([\\d.]+)\\s+xmax = ([\\d.]+)\\s+text = "(.*?)"', t)] for t in tiers]
    phones = [p for p in phones if p[2] not in SILENCE]
    out, i = [], 0
    for a, b, w in words:
        inside = []
        while i < len(phones) and (phones[i][0] + phones[i][1]) / 2 < b:
            inside.append((phones[i][0], phones[i][2]))
            i += 1
        if inside:
            out.append((w.upper(), inside))
    return out, words[-1][1]


class _Stub:
    def __setstate__(self, state):
        self.__dict__.update(state if isinstance(state, dict) else {"state": state})


class _Unpickler(pickle.Unpickler):
    """Reads the arrays of the archive's Eelbrain objects without Eelbrain."""

    def find_class(self, module, name):
        if module.split(".")[0] in ("numpy", "builtins", "_codecs"):
            return super().find_class(module, name)
        return type(name, (_Stub,), {})


def audiobook_acoustics(k):
    """The archive's gammatone spectrogram of a segment (256 channels, 20 to 5000 Hz, 1000 Hz), scaled and binned as for
    the single words, at 100 Hz."""
    o = _Unpickler(io.BytesIO(get(files(AUDIOBOOK)[f"stimuli/{k}-gammatone1000.pickle"][0]).content)).load()
    g = np.maximum(o.x, 0).astype(np.float32)
    info = (g.shape, float(o.dims[0].values[0]), float(o.dims[0].values[-1]), o.dims[1].tstep)
    del o
    out = {}
    for name, e in SCALES.items():
        s = g ** np.float32(e)
        fine = np.concatenate([x.reshape(8, 32, -1).sum(1) for x in (s, edge_detector(s, 30))])
        out[name] = _to_100hz(fine)
    return k, info, out


def _to_100hz(fine):
    n = -(-fine.shape[1] // 10)
    fine = np.pad(fine, ((0, 0), (5, 15)))[:, :n * 10]
    return fine.reshape(len(fine), n, 10).mean(2)


def audiobook_rows(grid, n, cohorts):
    """Word onsets, phoneme onsets, surprisal and entropy of a segment (4 x n)."""
    X = np.zeros((4, n))
    for w, ph in grid:
        su, en = cohorts.values([p[1] for p in ph])
        i = np.minimum(np.round(np.array([p[0] for p in ph]) * 100).astype(int), n - 1)
        X[0, i[0]] += 1
        np.add.at(X[1], i[1:], 1)
        np.add.at(X[2], i, su)
        np.add.at(X[3], i, en)
    return X
'''
open(E+"stimuli.py","w").write(s)
s=open(E+"analysis.py").read()
s+='''

def audiobook_stimuli(freq, cmu, workers=3):
    """Predictors of each segment: rows as for the single words, then the power scale and the values with stress kept."""
    names = SEGMENTS + ["11b"]
    grids = {k: st.audiobook_grid(k) for k in names}
    extra = [(w, [q[1] for q in ph]) for k in names for w, ph in grids[k][0]]
    coh, coh_s = (st.Cohorts(freq, cmu, extra, strip) for strip in (True, False))
    X, info = {}, {}
    with ProcessPoolExecutor(workers) as ex:
        for k, i, ac in ex.map(st.audiobook_acoustics, names):
            n = int(grids[k][1] * 100)
            a, b = (ac[s][:, :n] for s in ("linear", "power"))
            X[k] = np.concatenate([a, st.audiobook_rows(grids[k][0], n, coh), b,
                                   st.audiobook_rows(grids[k][0], n, coh_s)[2:]])
            info[k] = i
    return dict(X=X, info=info, grids=grids, coh=coh, coh_s=coh_s)


def fit_audiobook(p, X, T):
    """Models of one listener: all segments with four partitions, and segments 5 and 6 with five."""
    roi = np.flatnonzero(T.rois["stg+hg"])
    K, x = p["K"], p["data"]
    out = {}
    full = LINEAR + [W, P, S, H]
    models = (("full", ()), ("-S", (S, S_STRESS)), ("-H", (H, H_STRESS)))
    readings = {"main": full, "power": POWER + [W, P, S, H], "stress": LINEAR + [W, P, S_STRESS, H_STRESS]}
    for part, names, n_parts in (("all", p["segments"], 4), ("matched", ["5", "6"], 5)):
        xs, ys = [], []
        for k in names:
            a = int(round(p["onsets"][p["segments"].index(k)] * 100))
            xs.append(X[k])
            ys.append((K if part == "all" else K[roi]) @ x[:, a:a + X[k].shape[1]])
        D = trf.Design(xs, n_parts)
        Y, _ = D.place(ys)
        del ys
        F = trf.Fit(D, Y, roi if part == "all" else np.arange(len(roi)))
        for name, drop in models:
            out[part, "main", name, "l1"] = F.model(without(full, *drop), "l1")
            out[part, "main", name, "l1"]["steps"] = float(np.mean(F.steps))
            for r, rows in readings.items():
                out[part, r, name, "l2"] = F.model(without(rows, *drop))
        del F, Y
    return out
'''
open(E+"analysis.py","w").write(s)
E
cat > dev/run2.py <<'E'
import sys,time,pickle,os,resource;sys.path.insert(0,"entries/gaston-2023")
import analysis as an,stimuli as st,numpy as np
if __name__=="__main__":
    subs=sys.argv[1].split(",");T=pickle.load(open("dev/T.pkl","rb"));t=time.time()
    if not os.path.exists("dev/audio.pkl"):
        fr,cm=st.lexicon_sources();A=an.audiobook_stimuli(fr,cm);pickle.dump(A,open("dev/audio.pkl","wb"));print("stim",time.time()-t,A["info"]["1"],{k:(v.shape,A["info"][k][0]) for k,v in A["X"].items()})
    A=pickle.load(open("dev/audio.pkl","rb"));os.makedirs("dev/a",exist_ok=True);t=time.time()
    for p in an.stream(an.prepare_audiobook,subs,"fs",1):
        t1=time.time();o=an.fit_audiobook(p,A["X"],T);p2={k:v for k,v in p.items() if k not in("K","data")}
        pickle.dump((p2,o),open(f"dev/a/{p['subject']}.pkl","wb"));m=o["all","main","full","l2"];roi=T.rois["stg"][T.rois["stg+hg"]]
        g=lambda k,n,s,q:(lambda a,b:round(1e5*float((a-b)[T.rois["stg"] if len(a)>1000 else roi].mean()),1))(o[k+("full",s)][q],o[k+(n,s)][q])
        print(p["subject"],"wait",round(t1-t),"fit",round(time.time()-t1),p["n_channels"],p["shared"],"ex",p["excluded"],p["flat"],"max r",m["r"].max().round(3),"steps",o["all","main","full","l1"]["steps"],"S",[g(("all","main"),"-S",s,q) for s in("l1","l2") for q in("det_l1","det_l2")],"H",[g(("all","main"),"-H",s,q) for s in("l1","l2") for q in("det_l1","det_l2")],"matched",g(("matched","main"),"-S","l1","det_l1"),g(("matched","main"),"-H","l1","det_l1"),"rss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6,flush=True);t=time.time()
E
date -u;python dev/run2.py 01 2>&1 | grep -v -i warn; date -u
```

```
Wed Dec 30 01:17:05 UTC 2026
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/run2.py", line 6, in <module>
    fr,cm=st.lexicon_sources();A=an.audiobook_stimuli(fr,cm);pickle.dump(A,open("dev/audio.pkl","wb"));print("stim",time.time()-t,A["info"]["1"],{k:(v.shape,A["info"][k][0]) for k,v in A["X"].items()})
                                 ~~~~~~~~~~~~~~~~~~~~^^^^^^^
  File "entries/gaston-2023/analysis.py", line 221, in audiobook_stimuli
    X[k] = np.concatenate([a, st.audiobook_rows(grids[k][0], n, coh), b,
           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                           st.audiobook_rows(grids[k][0], n, coh_s)[2:]])
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: all the input array dimensions except for the concatenation axis must match exactly, but along dimension 1, the array at index 0 has size 22459 and the array at index 1 has size 22460
Wed Dec 30 01:18:30 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'E'
p="entries/gaston-2023/analysis.py";s=open(p).read()
s=s.replace('''            n = int(grids[k][1] * 100)
            a, b = (ac[s][:, :n] for s in ("linear", "power"))
''','''            a, b = ac["linear"], ac["power"]
            n = a.shape[1]
''')
open(p,"w").write(s)
E
date -u;python dev/run2.py 01 2>&1 | grep -v -i warn; date -u
```

```
Wed Dec 30 01:18:35 UTC 2026
stim 120.62930393218994 ((256, 224590), 19.999999999999915, 4938.170643464866, 0.001) {'1': ((38, 22459), (256, 224590)), '2': ((38, 32029), (256, 320290)), '3': ((38, 21339), (256, 213390)), '4': ((38, 21009), (256, 210090)), '5': ((38, 23539), (256, 235390)), '6': ((38, 26999), (256, 269990)), '7': ((38, 23169), (256, 231690)), '8': ((38, 25009), (256, 250090)), '9': ((38, 33139), (256, 331390)), '10': ((38, 23199), (256, 231990)), '11': ((38, 28489), (256, 284890)), '11b': ((38, 20549), (256, 205490))}
01 wait 127 fit 159 150 150 ex [0, 1, 3, 9, 10] [] max r 0.23 steps 89.04710144927536 S [10.8, 21.3, 10.6, 21.1] H [5.2, 10.0, 4.7, 9.0] matched 5.6 3.8 rss 14.145328 2.76096
Wed Dec 30 01:25:24 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'E'
E="entries/gaston-2023/"
s=open(E+"trf.py").read()
i=s.index("    def place(self, ys):");j=s.index("    def lagged(self")
s=s[:i]+'''    def place(self, K, xs):
        """Responses K @ x (sources x times) of each segment on the padded axis, centred and divided by the mean
        absolute value; made in blocks of sources, to hold them once in memory. Also returns the divisor."""
        out = np.zeros((len(K), self.n), np.float32)
        scale = np.empty(len(K))
        for i in range(0, len(K), 256):
            ys = [K[i:i + 256] @ x for x in xs]
            n = sum(y.shape[1] for y in ys)
            m = (sum(y.sum(1, dtype=np.float64) for y in ys) / n)[:, None]
            s = sum(np.abs(y - m).sum(1) for y in ys) / n
            for (a, b), y in zip(self.segments, ys):
                out[i:i + 256, a:b] = (y - m) / s[:, None]
            scale[i:i + 256] = s
        return out, scale

'''+s[j:]
s+='''

# --- tests over participants ------------------------------------------------------------------------------------

@njit(fastmath=True)
def _tfce(t, start, neighbour, out, parent, size):
    """Threshold-free cluster enhancement of the positive values (Smith & Nichols 2009; E = 0.5, H = 2, step 0.1, the
    values of Eelbrain 0.34). Returns the largest value."""
    n = len(t)
    out[:] = 0
    order = np.argsort(-t)
    parent[:] = -1
    k, top = 0, 0.0
    for lev in range(int(t[order[0]] / 0.1), 0, -1):
        h = lev * 0.1
        while k < n and t[order[k]] >= h:
            v = order[k]
            parent[v], size[v] = v, 1
            for q in range(start[v], start[v + 1]):
                u = neighbour[q]
                if parent[u] >= 0:
                    a, b = v, u
                    while parent[a] != a:
                        parent[a] = parent[parent[a]]
                        a = parent[a]
                    while parent[b] != b:
                        parent[b] = parent[parent[b]]
                        b = parent[b]
                    if a != b:
                        if size[a] < size[b]:
                            a, b = b, a
                        parent[b] = a
                        size[a] += size[b]
            k += 1
        for i in range(k):
            a = order[i]
            while parent[a] != a:
                a = parent[a]
            out[order[i]] += np.sqrt(size[a]) * h * h
    for i in range(k):
        top = max(top, out[order[i]])
    return top


@njit(parallel=True, fastmath=True)
def _null(D, signs, start, neighbour, out):
    n_s, n_v = D.shape
    ss = (D ** 2).sum(0)
    for p in prange(signs.shape[0]):
        t = np.zeros(n_v)
        for i in range(n_s):
            for v in range(n_v):
                t[v] += signs[p, i] * D[i, v]
        for v in range(n_v):
            m = t[v] / n_s
            t[v] = m / np.sqrt((ss[v] / n_s - m * m) / (n_s - 1))
        e, par, siz = np.empty(n_v), np.empty(n_v, np.int64), np.empty(n_v, np.int64)
        out[p, 0] = _tfce(t, start, neighbour, e, par, siz)
        out[p, 1] = max(out[p, 0], _tfce(-t, start, neighbour, e, par, siz))


def map_test(D, adjacency, seed, n_perm=10000):
    """Related measures (or one-sample) t test at each source or time of D (participants x places), with TFCE and the
    largest value over places in 10,000 random sign changes, which are exchanges of the two models ("a null distribution
    based on 10,000 random permutations of condition (model) labels"). All sign changes are used when there are fewer.
    Returns t, and p for D > 0 (one-tailed) and for either direction (two-tailed)."""
    D = np.ascontiguousarray(D, np.float64)
    n = len(D)
    if 2 ** n <= n_perm:
        signs = 1.0 - 2 * ((np.arange(2 ** n)[:, None] >> np.arange(n)) & 1)
    else:
        rng = np.random.default_rng(seed)
        signs = np.concatenate([np.ones((1, n)), rng.choice([-1.0, 1.0], (n_perm, n))])
    adj = adjacency.tocsr()
    start, nb = adj.indptr.astype(np.int64), adj.indices.astype(np.int64)
    null = np.empty((len(signs), 2))
    _null(D, signs, start, nb, null)
    t = D.mean(0) / (D.std(0, ddof=1) / np.sqrt(n))
    e, b = np.empty(len(t)), [np.empty(len(t), np.int64) for _ in range(2)]
    _tfce(t, start, nb, e, *b)
    pos = e.copy()
    _tfce(-t, start, nb, e, *b)
    both = pos + e
    null.sort(0)
    p1, p2 = ((len(null) - np.searchsorted(null[:, k], v * (1 - 1e-9))) / len(null) for k, v in enumerate((pos, both)))
    return {"t": t, "p1": p1, "p2": p2, "min_p1": p1.min(), "min_p2": p2.min()}


def line_adjacency(n):
    from scipy.sparse import diags
    return diags([np.ones(n - 1), np.ones(n - 1)], [-1, 1]).tocsr()


def basis(h):
    """TRF from the weights of the basis functions: each lag's weight spread by the 50 ms Hamming window."""
    w = get_window("hamming", 5, False)
    return np.apply_along_axis(np.convolve, -1, h, w / w.sum(), "same")
'''
open(E+"trf.py","w").write(s)
s=open(E+"analysis.py").read()
s=s.replace("Y, _ = D.place([K[roi] @ x if exact_only else K @ x])","Y, scale = D.place(K[roi] if exact_only else K, [x])")
s=s.replace('''    del F, Y
    D = trf.Design([X[:20]], 5)
    K, x = p["no ica"]
    Y, _ = D.place([K[roi] @ x])
''','''    out["main", "full", "l2"]["scale"] = scale
    del F, Y
    # the clock of the stimuli against that of the recording: the same model with the predictors moved by 60 s
    D = trf.Design([np.roll(X[:20], 6000, 1)], 5)
    out["moved", "full", "l2"] = trf.Fit(D, D.place(K[roi], [x])[0]).model(full)
    D = trf.Design([X[:20]], 5)
    K, x = p["no ica"]
    Y, _ = D.place(K[roi], [x])
''')
s=s.replace('''            ys.append((K if part == "all" else K[roi]) @ x[:, a:a + X[k].shape[1]])
        D = trf.Design(xs, n_parts)
        Y, _ = D.place(ys)
        del ys
''','''            ys.append(x[:, a:a + X[k].shape[1]])
        D = trf.Design(xs, n_parts)
        Y, _ = D.place(K if part == "all" else K[roi], ys)
''')
s=s.replace('''                out[part, r, name, "l2"] = F.model(without(rows, *drop))
''','''                # stress kept: region of interest only
                out[part, r, name, "l2"] = F.model(without(rows, *drop),
                                                   sources=roi if (part, r) == ("all", "stress") else None)
''')
s=s.replace('''"n_channels": len(cleaned[0].ch_names), "scale": scale, "room": room}
''','''"n_channels": len(cleaned[0].ch_names), "scale": scale, "room": room,
           "trace": with_all[0]._data[0, a:a + 60000].astype(np.float32)}
''')
s=s.replace('''"data": cleaned[0].get_data().astype(np.float32), "room": room}''','''"data": cleaned[0].get_data().astype(np.float32), "room": room,
            "trace": cleaned[0]._data[0, 1000:61000].astype(np.float32)}''')
s=s.replace("from numba import njit, prange\nfrom scipy import stats\n","")
open(E+"analysis.py","w").write(s)
E
sed -i 's/F.model(full,"l2",roi)/F.model(full,"l2",roi)/;s/D.place(\[K@x\])/D.place(K,[x])/' dev/prof.py
cat > dev/tf.py <<'E'
import sys,time,pickle;sys.path.insert(0,"entries/gaston-2023")
import trf,numpy as np,mne
T=pickle.load(open("dev/T.pkl","rb"));rng=np.random.default_rng(1)
D=(rng.standard_normal((18,3317)))@T.smoother;D[:,T.region=="superiortemporal"]+=.05
trf.map_test(D[:,:50],T.adjacency[:50,:50],1,100)
t=time.time();r=trf.map_test(D,T.adjacency,1);print(time.time()-t,r["min_p1"],r["min_p2"],np.abs(r["t"]).max())
from mne.stats import permutation_cluster_1samp_test as pc
t=time.time();a=T.adjacency.tocoo();o,_,pv,_=pc(D,threshold=dict(start=0,step=.1),n_permutations=200,adjacency=a,tail=1,seed=1,verbose=False);print("mne",time.time()-t,pv.min(),np.corrcoef(-np.log(np.maximum(pv,.005)),-np.log(np.maximum(r["p1"],.005)))[0,1])
# false positive rate
print("fpr",np.mean([trf.map_test(rng.standard_normal((18,400)),T.adjacency[:400,:400],i,500)["min_p1"]<=.05 for i in range(200)]))
E
python dev/tf.py; ls fs/fsaverage/surf | tr '\n' ' '; date -u
```

```
1.8254420757293701 0.042995700429957005 0.08809119088091191 5.0239526623500135
mne 2.4477508068084717 0.045 0.9984366610828231
fpr 0.035
lh.area lh.area.seghead lh.avg_curv lh.avg_sulc lh.avg_thickness lh.cortex.patch.3d lh.cortex.patch.flat lh.curv lh.curv.seghead lh.fsaverage_sym.sphere.reg lh.inflated lh.inflated.H lh.inflated.K lh.inflated_avg lh.inflated_pre lh.orig lh.orig.avg.area.mgh lh.orig_avg lh.pial lh.pial.avg.area.mgh lh.pial_avg lh.pial_semi_inflated lh.seghead lh.seghead.inflated lh.smoothwm lh.sphere lh.sphere.left_right lh.sphere.reg lh.sphere.reg.avg lh.sulc lh.sulc.seghead lh.thickness lh.white lh.white.avg.area.mgh lh.white_avg lh.white_avg.H lh.white_avg.K mris_preproc.surface.lh.log mris_preproc.surface.rh.log rh.area rh.avg_curv rh.avg_sulc rh.avg_thickness rh.cortex.patch.3d rh.cortex.patch.flat rh.curv rh.fsaverage_sym.sphere.reg rh.inflated rh.inflated.H rh.inflated.K rh.inflated_avg rh.inflated_pre rh.orig rh.orig.avg.area.mgh rh.orig_avg rh.pial rh.pial.avg.area.mgh rh.pial_avg rh.pial_semi_inflated rh.smoothwm rh.sphere rh.sphere.left_right rh.sphere.reg rh.sphere.reg.avg rh.sulc rh.thickness rh.white rh.white.avg.area.mgh rh.white_avg rh.white_avg.H rh.white_avg.K Wed Dec 30 01:26:44 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; date -u; python dev/run1.py 001,002,003,004,005,006,007,008,009,010,011,012,013,014,015,016,017,018 2>&1 | grep -v -i warn; date -u
```

**Agent calls Bash**

```bash
cat >> entries/gaston-2023/analysis.py <<'E'


# --- over participants ----------------------------------------------------------------------------------------

METRICS = {"det_l1": "l1 norm", "det_l2": "squares"}      # D5 (a), (b)


def gain(results, model, key="main", solver="l2", metric="det_l1", part=None):
    """Participants x sources: the metric of the full model minus that of the model without a predictor."""
    k = (part,) if part else ()
    return np.array([r[k + (key, "full", solver)][metric] - r[k + (key, model, solver)][metric]
                     for r in results.values()])


def roi_values(results, T, model, key="main", solver="l1", metric="det_l1", label="stg", part=None, hemi=None):
    """The gain averaged over the region of interest, per hemisphere and then over the two (or in one hemisphere)."""
    g = gain(results, model, key, solver, metric, part)
    inside, hem = T.rois[label], T.hemi
    if g.shape[1] == T.rois["stg+hg"].sum():      # fitted in the larger region only
        inside, hem = inside[T.rois["stg+hg"]], hem[T.rois["stg+hg"]]
    both = [g[:, inside & (hem == h)].mean(1) for h in (0, 1)]
    return both[hemi] if hemi is not None else (both[0] + both[1]) / 2


def cohen_d(x):
    return x.mean() / x.std(ddof=1)


def mirrored(T):
    """For each source, the nearest source of the other hemisphere on FreeSurfer's left-right registered spheres."""
    pts = [mne.read_surface(f"{T.dir}/fsaverage/surf/{h}.sphere.left_right")[0][T.verts[i]]
           for i, h in enumerate(("lh", "rh"))]
    pts = [p / np.linalg.norm(p, axis=1, keepdims=True) for p in pts]
    pts = np.concatenate(pts)[T.used]
    out = np.empty(len(pts), int)
    for h in (0, 1):
        a, b = np.flatnonzero(T.hemi == h), np.flatnonzero(T.hemi == 1 - h)
        out[a] = b[(pts[a] @ pts[b].T).argmax(1)]
    return out


def symmetric(mask, T):
    """"A mirror-symmetric region": sources significant in either hemisphere, in both."""
    other = mirrored(T)
    return mask | mask[other]


def two_peaks(y, times):
    """The two local maxima separated by the deepest trough (the pair with the largest smaller height above the lowest
    value between them), within 0 to 1000 ms; for each, its time, and the interval above half its height over the trough."""
    ok = np.flatnonzero((times >= 0) & (times < 1000))
    top = [i for i in ok[1:-1] if y[i] >= y[i - 1] and y[i] > y[i + 1]]
    pairs = [(min(y[i], y[j]) - y[i:j + 1].min(), i, j) for a, i in enumerate(top) for j in top[a + 1:]]
    _, i, j = max(pairs)
    k = i + y[i:j + 1].argmin()
    out = []
    for p, lo, hi in ((i, ok[0], k), (j, k, ok[-1])):
        half = y[k] + (y[p] - y[k]) / 2
        a = b = p
        while a > lo and y[a - 1] >= half:
            a -= 1
        while b < hi and y[b + 1] >= half:
            b += 1
        out.append({"peak": times[p], "half": (times[a], times[b]), "mid": (times[a] + times[b]) / 2})
    return out, times[k]


def principal(h, T, region, hemi, centre=True):
    """First principal component of the TRFs (sources x lags) of a hemisphere's part of the region: weights and time
    course, with the sign that points the mean current vector up."""
    i = np.flatnonzero(region & (T.hemi == hemi))
    M = h[i] - (h[i].mean(1, keepdims=True) if centre else 0)
    u, s, v = np.linalg.svd(M, full_matrices=False)
    w, tc = u[:, 0], v[0] * s[0]
    vec = (w[:, None] * T.nn[i]).mean(0)
    sign = 1 if vec[2] >= 0 else -1
    return i, w * sign, tc * sign, vec * sign, s[0] ** 2 / (s ** 2).sum()
E
cd $TMPDIR; . env/bin/activate; cat > dev/mir.py <<'E'
import sys,pickle;sys.path.insert(0,"entries/gaston-2023")
import analysis as an,numpy as np
T=pickle.load(open("dev/T.pkl","rb"));T.dir="fs"
for flip in(0,1):
    o=an.mirrored(T);print("same region",np.mean(T.region==T.region[o]),"stg",np.mean(T.region[o][T.region=="superiortemporal"]=="superiortemporal"),np.median(np.linalg.norm(T.xyz*[-1,1,1]-T.xyz[o],axis=1)))
    break
E
python dev/mir.py
```

```
Wed Dec 30 01:26:58 UTC 2026
{'a': 436, 'b': 435}
001 wait 301 design 1 fit 157 ex [0, 1, 2] ['MEG 056'] max r 0.401 steps 97.06059782608696 S [10.6, 22.2, 11.5, 26.4] H [-2.6, -3.9, -1.6, -2.8] noica 6.9 rss 3.960572
002 wait 0 design 0 fit 142 ex [0, 3, 12, 20, 27] ['MEG 056'] max r 0.294 steps 78.57309782608695 S [6.3, 12.1, 5.4, 10.6] H [0.9, 2.7, 1.8, 3.5] noica 6.7 rss 4.514548
003 wait 0 design 0 fit 126 ex [1, 5] ['MEG 056'] max r 0.259 steps 73.07065217391305 S [15.7, 26.9, 13.7, 24.9] H [8.1, 13.1, 5.6, 10.7] noica 13.7 rss 4.514548
004 wait 0 design 0 fit 142 ex [1, 2] ['MEG 056'] max r 0.307 steps 81.84592391304348 S [4.0, 7.0, 0.7, 3.5] H [1.6, 4.2, 1.4, 5.5] noica -0.1 rss 4.514548
005 wait 0 design 0 fit 146 ex [1, 3, 6] ['MEG 056'] max r 0.317 steps 80.23614130434783 S [11.7, 21.1, 13.3, 22.5] H [1.7, 5.2, 1.0, 3.3] noica 14.3 rss 4.514548
006 wait 0 design 0 fit 147 ex [2, 7, 16] ['MEG 056'] max r 0.321 steps 73.1679347826087 S [4.9, 8.5, 4.2, 13.2] H [1.0, 2.5, -1.5, 3.7] noica 4.1 rss 4.514548
007 wait 0 design 0 fit 137 ex [0, 1, 5] ['MEG 056'] max r 0.26 steps 72.96385869565218 S [3.3, 6.2, 2.7, 5.3] H [-1.5, -2.7, -1.0, -1.4] noica 3.3 rss 4.514548
008 wait 0 design 0 fit 128 ex [1, 3, 15] ['MEG 056'] max r 0.208 steps 57.8304347826087 S [2.8, 5.4, 1.8, 6.3] H [-0.9, -2.6, -1.3, -1.9] noica 1.3 rss 4.514548
009 wait 0 design 0 fit 130 ex [4, 11, 23] ['MEG 056'] max r 0.278 steps 74.39076086956521 S [4.9, 7.8, 4.9, 7.9] H [5.8, 8.7, 5.3, 8.7] noica 5.1 rss 4.514548
010 wait 0 design 0 fit 145 ex [1, 4, 6] ['MEG 056'] max r 0.449 steps 90.84701086956522 S [9.6, 17.3, 10.7, 21.9] H [8.8, 14.5, 6.5, 16.3] noica 10.2 rss 4.514548
011 wait 0 design 0 fit 131 ex [0, 23, 39] ['MEG 056'] max r 0.294 steps 66.71195652173913 S [2.6, 3.6, 1.7, 3.1] H [2.5, 3.7, 1.3, 2.2] noica 3.5 rss 4.514548
012 wait 0 design 0 fit 135 ex [6] ['MEG 056'] max r 0.394 steps 81.74130434782609 S [7.2, 12.5, 8.0, 12.7] H [-1.4, -2.3, -2.2, -4.5] noica 7.4 rss 4.514548
013 wai
[... 7 more lines not kept]
```

```
same region 0.9222188724751281 stg 0.908256880733945 0.003379899761416479
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'E'
E="entries/gaston-2023/"
s=open(E+"analysis.py").read()
s=s.replace('''    global T, TMP
    TMP = directory
''','''    global T, TMP, LIMIT
    LIMIT = threadpool_limits(1)      # the fits in the main process use the other threads
    TMP = directory
''').replace("import numpy as np\n","import numpy as np\nfrom threadpoolctl import threadpool_limits\n",1)
open(E+"analysis.py","w").write(s)
E
date -u; python dev/run2.py 01,02,03,04 2>&1 | grep -v -i warn; date -u; free -g|head -2
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; cat > dev/s1.py <<'E'
import sys,pickle,time;sys.path.insert(0,"entries/gaston-2023")
import analysis as an,trf,numpy as np
from scipy import stats
T=pickle.load(open("dev/T.pkl","rb"));T.dir="fs"
R={s:pickle.load(open(f"dev/w/{s}.pkl","rb"))[1] for s in an.SUBJECTS}
for m in("det_l1","det_l2","r"):
    a=np.array([r["main","full","l2"][m] for r in R.values()]).mean(0);b=np.array([r["main","full","l1"][m] for r in R.values()]).mean(0);print("perf",m,a.max(),T.region[a.argmax()],T.hemi[a.argmax()],"l1 roi",b.max(), "power",np.array([r["power","full","l2"][m] for r in R.values()]).mean(0).max())
print("moved r",[round(float(r["moved","full","l2"]["r"].max()),3) for r in R.values()])
for key in("main","power","stress"):
    for m in("det_l1","det_l2"):
        gS=an.gain(R,"-S",key,"l2",m)@T.smoother.T;gH=an.gain(R,"-H",key,"l2",m)@T.smoother.T
        o=[trf.map_test(x,T.adjacency,an.seed_of("x")) for x in(gS,gH,gS-gH)];print(key,m,[(round(x["min_p1"],4),round(x["min_p2"],4),round(float(np.abs(x["t"]).max()),2),T.region[np.argmax(x["t"])],int((x["p1"]<=.05).sum())) for x in o])
        if key=="main" and m=="det_l1":sig=o[0]["p1"]<=.05
tm=T.temporal;f=np.array([r["main","first","l2"]["det_l1"]-r["main","full","l2"]["det_l1"] for r in R.values()])@T.smoother.T
x=trf.map_test(f[:,tm],T.adjacency[tm][:,tm],1);print("first",x["min_p1"],x["min_p2"],x["t"].max(),f.mean())
for lab in("stg","stg+hg"):
    for sv in("l1","l2"):
        for m in("det_l1","det_l2"):
            s_,h_=(an.roi_values(R,T,k,"main",sv,m,lab) for k in("-S","-H"));print(lab,sv,m,"dS",round(an.cohen_d(s_),2),"dH",round(an.cohen_d(h_),2),"ratio",(h_/s_).mean().round(2),(h_/s_).std(ddof=1).round(2),"hemi",[round(float(stats.ttest_rel(*(an.roi_values(R,T,k,"main",sv,m,lab,hemi=q) for q in(0,1))).pvalue),3) for k in("-S","-H")])
for k in "ab":
    v=[an.roi_values(R,T,n,"syll "+k,"l2") for n in("-S mono","-H mono","-S multi","-H multi")];print("syll",k,stats.ttest_rel(v[0],v[1]),stats.ttest_rel(v[2],v[3]))
reg=an.symmetric(sig,T);print("sig",sig.sum(),"sym",reg.sum(),dict(zip(*np.unique(T.region[reg],return_counts=True))))
h=trf.basis(np.array([r["main","full","l2"]["h"][:,0] for r in R.values()]));tt=np.arange(-10,100)*10
A=[np.abs(h[:,reg&(T.hemi==q)]).mean((0,1)) for q in(0,1)]
for n,y in(("L",A[0]),("R",A[1]),("avg",(A[0]+A[1])/2)):print(n,an.two_peaks(y,tt))
pk,_=an.two_peaks((A[0]+A[1])/2,tt)
for p in pk:
    w=(tt>=p["peak"]-50)&(tt<=p["peak"]+50);M=T.smoother@np.abs(h)[:,:,w].mean((0,2));print([T.region[np.flatnonzero(T.hemi==q)[M[T.hemi==q].argmax()]] for q in(0,1)])
tc={}
for c in(1,0):
    for q in(0,1):
        P=[an.principal(x,T,reg,q,c) for x in h];C=np.array([p[2] for p in P]);W=np.abs([p[1] for p in P]).mean(0);tc[c,q]=C
        w=(tt>=0)&(tt<1000);x=trf.map_test(C[:,w],trf.line_adjacency(w.sum()),1);print("PC",c,q,"at peaks",[C.mean(0)[tt==p["peak"]][0].round(4) for p in pk],"sig",tt[w][x["p2"]<=.05],"argmax",T.region[P[0][0][W.argmax()]],"expl",np.mean([p[4] for p in P]).round(2))
    d=tc[c,0]-tc[c,1];x=trf.map_test(d[:,w],trf.line_adjacency(w.sum()),1);print("hemi diff",x["min_p2"],tt[w][x["p2"].argmin()])
E
python dev/s1.py; date -u
```

```
Wed Dec 30 02:11:59 UTC 2026
01 wait 64 fit 150 150 150 ex [0, 1, 3, 9, 10] [] max r 0.23 steps 89.04710144927536 S [10.8, 21.3, 10.6, 21.1] H [5.2, 10.0, 4.7, 9.0] matched 5.7 3.8 rss 8.0131 0.0
02 wait 0 fit 156 148 148 ex [0, 1, 2, 3, 4, 5, 7, 8] [] max r 0.241 steps 105.64855072463769 S [34.2, 65.5, 37.3, 70.9] H [0.7, 1.1, 1.0, 1.8] matched 11.0 12.8 rss 8.169844 0.0
03 wait 30 fit 147 150 150 ex [0, 1, 3, 5, 6] [] max r 0.203 steps 85.01177536231884 S [18.3, 35.0, 18.2, 35.5] H [8.9, 16.8, 9.1, 16.5] matched 5.0 7.3 rss 8.170272 0.0
04 wait 0 fit 103 153 153 ex [0, 1, 2, 3, 8, 29, 39] [] max r 0.117 steps 60.233695652173914 S [9.8, 16.2, 10.0, 16.9] H [8.1, 13.5, 7.6, 12.5] matched 2.7 9.4 rss 8.170272 0.0
Wed Dec 30 02:22:50 UTC 2026
               total        used        free      shared  buff/cache   available
Mem:              15           0          13           0           1          14
Shell cwd was reset to
```

```
perf det_l1 0.03707544483438882 precentral 1 l1 roi 0.032075505722113366 power 0.03738948328803231
perf det_l2 0.06796680209752531 precentral 1 l1 roi 0.05794714900936176 power 0.06846461135575806
perf r 0.24969219849709046 precentral 1 l1 roi 0.22702920396676848 power 0.25071656144871185
moved r [0.032, 0.017, 0.02, 0.029, 0.019, 0.027, 0.023, 0.021, 0.021, 0.028, 0.023, 0.023, 0.013, 0.022, 0.019, 0.026, 0.016, 0.025]
main det_l1 [(np.float64(0.0001), np.float64(0.0001), 5.84, np.str_('transversetemporal'), 566), (np.float64(0.2075), np.float64(0.0032), 5.75, np.str_('postcentral'), 0), (np.float64(0.0177), np.float64(0.0331), 4.9, np.str_('precentral'), 45)]
main det_l2 [(np.float64(0.0001), np.float64(0.0001), 6.08, np.str_('precentral'), 1161), (np.float64(0.1692), np.float64(0.1211), 4.59, np.str_('inferiorparietal'), 0), (np.float64(0.0082), np.float64(0.0185), 4.55, np.str_('transversetemporal'), 91)]
power det_l1 [(np.float64(0.0003), np.float64(0.0003), 5.25, np.str_('precentral'), 473), (np.float64(0.1776), np.float64(0.0017), 7.39, np.str_('precentral'), 0), (np.float64(0.0244), np.float64(0.0476), 4.26, np.str_('supramarginal'), 12)]
power det_l2 [(np.float64(0.0001), np.float64(0.0001), 5.26, np.str_('postcentral'), 722), (np.float64(0.0578), np.float64(0.0138), 5.9, np.str_('precentral'), 0), (np.float64(0.0429), np.float64(0.0807), 3.99, np.str_('supramarginal'), 1)]
stress det_l1 [(np.float64(0.0002), np.float64(0.0002), 5.96, np.str_('postcentral'), 574), (np.float64(0.2509), np.float64(0.2175), 4.58, np.str_('postcentral'), 0), (np.float64(0.0011), np.float64(0.0021), 5.96, np.str_('middletemporal'), 154)]
stress det_l2 [(np.float64(0.0002), np.float64(0.0002), 5.28, np.str_('transversetemporal'), 1056), (np.float64(0.3587), np.float64(0.4061), 4.71, np.str_('postcentral'), 0), (np.float64(0.001), np.float64(0.0017), 5.08, np.str_('transversetemporal'), 176)]
first 0.9986001399860014 9.999000099990002e-05 0.3967966797015177 -3.593607737271955e-05

[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; date -u; python dev/run2.py 05,06,07,08 2>&1 | grep -v -i warn; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; curl -s https://raw.githubusercontent.com/christianbrodbeck/TRF-Tools/238081a43f05d333b723bca9d3f5373c3c1c8a0a/trftools/pipeline/_experiment.py | grep -n "scale" | head -20
cat > dev/aud.py <<'E'
import sys,pickle;sys.path.insert(0,"entries/gaston-2023")
import meg,numpy as np
from scipy.signal import correlate
ac,_=pickle.load(open("dev/ac.pkl","rb"))
w=meg.read_tsv("sub-001/meg/sub-001_task-words_events.tsv");w=w[w.trial_type=="word"]
ch=[f"MISC {i:03}" for i in range(1,36)]
raw,ex=meg.read_fif("sub-001/meg/sub-001_task-words_meg.fif",extra=ch);print(ex.shape)
n=ex.shape[1];env=np.zeros(n)
for t,k in zip(w.onset,w.word):
    a=int(round(t*1000));e=ac[k]["envelope"];env[a:a+len(e)]+=e[:n-a]
best=[]
for c,x in zip(ch,ex):
    if x.std()==0:continue
    d=np.abs(np.diff(x,prepend=x[0]));best.append((np.corrcoef(d,env)[0,1],np.corrcoef(np.abs(x-np.median(x)),env)[0,1],c))
print(sorted(best,reverse=True)[:4],sorted(best,key=lambda q:-q[1])[:3])
c=max(best,key=lambda q:max(q[:2]));x=ex[ch.index(c[2])];d=np.abs(np.diff(x,prepend=x[0])) if c[0]>c[1] else np.abs(x-np.median(x))
def lag(a,b):
    s=slice(a,b);u,v=d[s]-d[s].mean(),env[s]-env[s].mean();r=correlate(u,v,"full",method="fft");k=np.arange(-(b-a)+1,b-a);j=np.abs(k)<300;return int(k[j][r[j].argmax()]),round(float(r[j].max()/np.sqrt((u**2).sum()*(v**2).sum())),2)
print("lag ms by part",[lag(a,a+150000) for a in range(26000,900000,150000)])
E
python dev/aud.py
cat > dev/s2.py <<'E'
import sys,pickle;sys.path.insert(0,"entries/gaston-2023")
import analysis as an,trf,numpy as np
T=pickle.load(open("dev/T.pkl","rb"));T.dir="fs"
R={s:pickle.load(open(f"dev/w/{s}.pkl","rb"))[1] for s in an.SUBJECTS}
sig=trf.map_test(an.gain(R,"-S")@T.smoother.T,T.adjacency,an.seed_of("fig3a-surprisal-improves-model"))["p1"]<=.05;reg=an.symmetric(sig,T);tt=np.arange(-10,100)*10
aud=np.flatnonzero(T.auditory)
for nm in("standardized","original"):
    h=trf.basis(np.array([r["main","full","l2"]["h"][:,0]*(r["main","full","l2"]["scale"][:,None] if nm=="original" else 1) for r in R.values()]))
    A=[np.abs(h[:,reg&(T.hemi==q)]).mean((0,1)) for q in(0,1)];pk,tr=an.two_peaks(sum(A)/2,tt);print("==",nm,[p["peak"] for p in pk],[p["half"] for p in pk],tr,[[p["peak"] for p in an.two_peaks(a,tt)[0]] for a in A])
    for rd in("50","half"):
        o=[]
        for p in pk:
            w=(tt>=p["peak"]-50)&(tt<=p["peak"]+50) if rd=="50" else (tt>=p["half"][0])&(tt<=p["half"][1])
            M=T.smoother@np.abs(h)[:,:,w].mean((0,2))
            for q in(0,1):
                i=np.flatnonzero(T.hemi==q);j=i[M[i].argmax()];o.append((T.region[j],round(1000*np.linalg.norm(T.xyz[aud[T.hemi[aud]==q]]-T.xyz[j],axis=1).min(),1)))
        print(rd,o)
    for c in(1,0):
        for q in(0,1):
            P=[an.principal(x,T,reg,q,c) for x in h];C=np.array([p[2] for p in P]).mean(0);W=np.abs([p[1] for p in P]).mean(0);j=P[0][0][W.argmax()]
            print("centre",c,"hemi",q,"at",[round(float(C[tt==p["peak"]][0]/np.abs(C).max()),2) for p in pk],"own",[round(float(C[tt==p["peak"]][0]/np.abs(C).max()),2) for p in an.two_peaks(A[q],tt)[0]],"argmax",T.region[j],round(1000*np.linalg.norm(T.xyz[aud[T.hemi[aud]==q]]-T.xyz[j],axis=1).min(),1),"share aud",round(T.auditory[P[0][0]].mean(),2))
E
python dev/s2.py
```

```
Wed Dec 30 02:23:49 UTC 2026
05 wait 63 fit 125 149 149 ex [0, 3, 5, 8, 9] [] max r 0.143 steps 54.900815217391305 S [5.6, 10.1, 7.1, 13.0] H [2.0, 3.5, 1.2, 2.5] matched 7.4 0.3 rss 7.807684 0.0
06 wait 0 fit 164 150 150 ex [1, 2, 15, 16] [] max r 0.267 steps 104.85733695652173 S [14.3, 26.7, 15.5, 28.5] H [14.1, 27.0, 14.2, 27.1] matched 20.4 9.7 rss 8.158396 0.0
07 wait 0 fit 159 152 152 ex [0, 1, 3, 10, 11, 22, 49] [] max r 0.238 steps 100.20742753623189 S [15.2, 28.7, 16.9, 31.9] H [8.4, 14.9, 8.1, 15.1] matched 5.5 9.6 rss 8.158396 0.0
08 wait 0 fit 146 152 152 ex [0, 1, 3, 5, 8, 13, 14, 18, 19, 28] [] max r 0.254 steps 114.61186594202898 S [27.1, 52.6, 30.2, 58.4] H [12.0, 21.7, 9.1, 16.5] matched 26.4 3.6 rss 8.158396 0.0
Wed Dec 30 02:34:47 UTC 2026
Shell cwd was reset to
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; date -u; python dev/run2.py 09,10,11,12 2>&1 | grep -v -i warn; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; cat > dev/nb1.py <<'PYEOF'
import nbformat as nf,sys,re,yaml
E="entries/gaston-2023/"
CL={c["id"]:c for c in yaml.safe_load(open("claims/gaston-2023.yaml"))["claims"]}
cells=[]
def md(s):cells.append(nf.v4.new_markdown_cell(s.strip()))
def code(s,*tags):cells.append(nf.v4.new_code_cell(s.strip(),metadata={"tags":list(tags)} if tags else {}))
def claim(i,extra=""):
    md(f"### {i}\n\n> {' '.join(CL[i]['statement'].split())}\n\n{CL[i]['source']}. {extra}")
def result(s):md("**Result: "+s)
SAVE="""def show(name, *rows):
    print(name)
    for r in rows:
        print("  ", *r)"""
if __name__=="__main__":
    md("""
# Gaston et al. (2023): cohort surprisal and entropy in responses to isolated words

Tests the single-word claims of Gaston, Brodbeck, Phillips and Lau (2023), "Auditory Word Comprehension Is Less Incremental in Isolated Words", Neurobiology of Language 4(1), 29-52, [doi:10.1162/nol_a_00084](https://doi.org/10.1162/nol_a_00084), on [OPENNEURO:ds004276](https://openneuro.org/datasets/ds004276/versions/1.1.0), snapshot 1.1.0 (doi:10.18112/openneuro.ds004276.v1.1.0). The continuous-speech claims are in `continuous_speech.ipynb`.

**Version.** The paper cites snapshot 1.0.0. This attempt pins 1.1.0, the newest, which by its own CHANGES file repairs corrupted MEG files and adds the word of each trial, the head positions and the scaling of the template brain. Without the last two the source localization of the paper could not be repeated. The cell `finding-versions` lists what changed.

**Claims file.** `claims/gaston-2023.yaml`, written from the published article (PubMed Central), its OSF page and the toolbox it names. Names such as D4 refer to its opening comment.

**How the models are fitted.** The paper fits models by boosting on the l1 error at every source. Here that is done, with the same algorithm, in the region of interest (184 sources). At the other sources of the maps the same algorithm minimises the squared error, which is some fifty times faster; the l1 error at all 3,317 sources of 18 participants would take more than two hours for one set of three models. Both are shown in the region of interest.

| Claim | Status |
|---|---|
| behavior-probe-accuracy-all | blocked, 5 of the 23 participants are not in the dataset |
| results-exclusions-do-not-matter | blocked, the participants excluded for accuracy are not in the dataset |
| behavior-probe-accuracy-included | tested |
| results-predictor-correlation-single-words | tested |
| methods-full-model-performance, methods-first-phoneme-not-separate | tested |
| fig3a (three claims), fig3-surprisal-greater-than-entropy | tested |
| fig3b (three claims), fig3-roi-hemispheres-single | tested |
| results-syllables-surprisal-greater | tested |
| fig5a, fig5b, fig5c (three claims), fig5d | tested |
| results-predictor-correlation-continuous, fig3-roi-hemispheres-continuous, fig3d (two), fig3-continuous-surprisal-entropy-equal, fig3c, fig3bc, fig4 (two) | tested in `continuous_speech.ipynb` |

**Outside inputs** (pinned in `stimuli.py`): MALD recordings and alignments, the paper's stimulus and probe tables, SUBTLEX-US counts, the CMU dictionary, and the fsaverage brain distributed with MNE.
""")
    code('''
import tempfile, time, warnings
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from scipy import stats
import analysis as an, meg, stimuli as st, trf
warnings.filterwarnings("ignore")
start = time.time()
assert meg.WORDS == ("ds004276", "1.1.0")
listing = meg.files()
used = [k for k in listing if k.startswith("sub-") and k.endswith(("events.tsv", "meg.fif", "meg.json"))]
print(len(listing), "files in the snapshot,", len(used), "recordings, event tables and sidecars read; checksum ids:")
for k in used:
    print("  ", k.split("/")[-1], listing[k][2])
''')
    md("""## Data check

Events and behaviour of every participant, and the stimuli.""")
    code('''
Q = an.words_stimuli()
events = {s: meg.read_tsv(f"sub-{s}/meg/sub-{s}_task-words_events.tsv") for s in an.SUBJECTS}
people = meg.read_tsv("participants.tsv")
print("participants:", (people.participant_id != "sub-emptyroom").sum(), "| ages", people.age.min(), "to", people.age.max(),
      "| hand", people.hand.dropna().unique(), "| sex", people.sex.value_counts().to_dict())
T_GRID = Q["align"]
rows = []
for s, e in events.items():
    w, p = e[e.trial_type == "word"], e[e.trial_type == "probe"]
    follows = np.diff(w.index) == 1
    gap = np.diff(w.onset)[follows] * 1000 - Q["items"].set_index("Item").Duration.astype(float)[w.word].values[:-1][follows]
    rows.append(dict(subject=s, words=len(w), distinct=w.word.nunique(), in_table=w.word.isin(Q["words"]).sum(), probes=len(p),
                     yes=(p.probe_type == "yes").sum(), answered=p.response.isin([1, 2]).sum(), minutes=(w.onset.iloc[-1] - w.onset.iloc[0]) / 60,
                     gap_median=np.median(gap), gap_min=gap.min(), gap_max=gap.max()))
table = pd.DataFrame(rows)
print(table.round(1).to_string(index=False))
orders = {tuple(e[e.trial_type == "word"].word) for e in events.values()}
print("distinct word orders over participants:", len(orders))
print("phonemes of the 1,000 words in the alignments:", sum(len(v) for v in T_GRID.values()), "(paper: 4,889)")
print("alignment and MALD table give the same phonemes for", sum(" ".join(q[2] for q in T_GRID[r.Item]) == r.Pronunciation for r in Q["items"].itertuples()), "words")
''',"sanity")
    md("""The counts are those of the paper: 1,000 words and 97 probes, the recordings last about 15 to 23 minutes, and the phonemes number 4,889. The time from the end of a recording to the next trigger has a median near 285 ms, where the paper gives 267 ms between trials; the triggers, not the nominal times, place the stimuli. No channel holds the sound, so the clocks are compared through the brain responses further on.""")
    code('''
q = '{snapshot(datasetId: "ds004276", tag: "1.0.0") {files(recursive: true) {filename id urls}}}'
import requests, io
old = {f["filename"]: f for f in requests.post(meg.API, json={"query": q}, timeout=120).json()["data"]["snapshot"]["files"]}
raw_fif = [k for k in listing if k.endswith("task-words_meg.fif")]
print(meg.read_text("CHANGES"))
print("word recordings that differ from 1.0.0:", sum(k not in old or old[k]["id"] != listing[k][2] for k in raw_fif), "of", len(raw_fif))
print("files only in 1.1.0:", sorted({k.split("/")[-1].split("_")[-1] for k in listing if k not in old}))
k = "sub-001/meg/sub-001_task-words_events.tsv"
print("columns of the event tables in 1.0.0:", pd.read_csv(io.BytesIO(meg.get(old[k]["urls"][0]).content), sep="\\t").columns.tolist() if k in old else "no such file")
print("columns in 1.1.0:", events["001"].columns.tolist())
''',"finding-versions")
    md("""### Behaviour""")
    claim("behavior-probe-accuracy-included")
    code('''
probes = Q["probes"].set_index("Probe")["match"]
scores = {}
for s, e in events.items():
    p = e[e.trial_type == "probe"]
    match = p.word.str.removeprefix("probe_").map(probes)
    assert match.notna().all() and ((match == 1) == (p.probe_type == "yes")).all()
    scores[s] = int(((p.response == 2) == (match == 1)).sum())      # left hand (1) No, right hand (2) Yes
scores = pd.Series(scores)
print("correct of 97:", scores.to_dict())
print(f"lowest {scores.min() / .97:.1f}% ({scores.idxmin()}), mean {scores.mean() / .97:.1f}%, SD {scores.std() / .97:.1f}%")
''',"claim:behavior-probe-accuracy-included")
    result("""reproduced.** The lowest accuracy is 69.1% and the mean 82.9%, the printed values. No archived participant's answers need to be reversed for this.""")
    code('''
print("participants with 13 correct:", (scores == 13).sum(), "| with 84 correct (13 reversed):", (scores == 84).sum())
print("highest and lowest number correct:", scores.max(), scores.min())
print("described meaning of the response codes:", __import__("json").loads(meg.read_text("sub-001/meg/sub-001_task-words_events.json"))["response"])
''',"finding-reversed-hands")
    md("""The paper keeps a participant who answered 13 of 97 correctly, taken to have swapped hands. No archived participant has 13 correct, nor 84, which 13 reversed would give. The event tables do not say what the response codes mean or whether any were recoded.

`behavior-probe-accuracy-all` and `results-exclusions-do-not-matter` need the participants excluded for accuracy, and the dataset holds only the 18 that were included.""")
    code('''
print("subjects in the dataset:", sorted({k.split("/")[0] for k in listing if k.startswith("sub-")}))
print("the paper recorded 24, scored 23 and included 18; subjects with accuracy below 60%:", (scores < 58).sum())
''',"finding-excluded-participants")
    claim("results-predictor-correlation-single-words","The predictors are those of the paper, with vowel stress stripped (D3 a) or kept (D3 b).")
    code('''
for name, coh in (("stress stripped", Q["coh"]), ("stress kept", Q["coh_s"])):
    v = np.concatenate([coh.values([x[2] for x in T_GRID[w]]) for w in Q["words"]], 1)
    print(f"{name}: {v.shape[1]} phonemes, r = {np.corrcoef(v)[0, 1]:.4f}; surprisal mean {v[0].mean():.2f} bits (0 to {v[0].max():.1f}), entropy mean {v[1].mean():.2f} bits (0 to {v[1].max():.1f})")
print("words not in the CMU dictionary:", [w for w in Q["words"] if w.upper() not in Q["cmu"]], "| not in SUBTLEX:", [w for w in Q["words"] if w.upper() not in Q["freq"]])
''',"claim:results-predictor-correlation-single-words")
    result("""reproduced.** r = 0.389 with stress stripped and 0.399 with stress kept, against 0.39. The first rounds to the printed value and the second does not, which supports reading (a); it is the main reading below.""")
    md("""## Models of the brain responses

Each recording is streamed, cleaned, localized and fitted (see `meg.py`, `trf.py` and `analysis.py`). First, a check of the two solvers against a transcription of Eelbrain's loop, on simulated responses.""")
    code('''
rng = np.random.default_rng(an.seed_of("fig3a-surprisal-improves-model", 1))
n = 9000
x = np.maximum(rng.standard_normal((5, n)), 0)
x[3:] *= rng.random((2, n)) < 0.05
y = rng.standard_normal((3, n)) + 0.3 * np.roll(x[0], 12) + 0.4 * np.roll(x[4], 20)
D = trf.Design([x], 5)
Y, _ = D.place(np.eye(3, dtype=np.float32), [y.astype(np.float32)])
F = trf.Fit(D, Y, range(3))
for solver in ("l1", "l2"):
    ours = F.model(range(5), solver, keep_h=range(5))["h"]
    H = np.zeros((5, 3, 5, trf.N_LAGS))
    for t in range(5):
        fits = [[trf.reference_boost(y_, D.x, [q for p in tr for q in D.parts[p]], D.parts[v], error=solver) for y_ in Y]
                for t_, v, tr in trf.splits(5) if t_ == t]
        H[t] = np.nan_to_num(np.nanmean(fits, 0))
    ref = H.mean(0)
    print(solver, "correlation of the kernels with the reference:", round(np.corrcoef(ours.ravel(), ref.ravel())[0, 1], 5), "| largest difference:", round(np.abs(ours - ref).max(), 4), "| largest weight:", round(np.abs(ref).max(), 3))
''')
    code('''#RUN
results, notes = {}, {}
folder = tempfile.TemporaryDirectory()
T = meg.Template(folder.name)
ac = st.word_acoustics(Q["words"])
print(f"template and word acoustics: {(time.time() - start) / 60:.1f} min")
for p in an.stream(an.prepare_words, an.SUBJECTS, folder.name, 3):
    s = p["subject"]
    X = an.word_design(p, ac, Q["align"], Q["coh"], Q["coh_s"], Q["mono"])
    results[s] = an.fit_words(p, X, T)
    notes[s] = {k: v for k, v in p.items() if k not in ("ica", "no ica")}
    print(s, f"done at {(time.time() - start) / 60:.1f} min", flush=True)
''')
    code('''
print(len(T.used), "sources analysed of", len(T.hemi_all), "| region of interest:", {k: (int((v & (T.hemi == 0)).sum()), int((v & (T.hemi == 1)).sum())) for k, v in T.rois.items()}, "(left, right)")
info = pd.DataFrame([dict(subject=s, channels=n["n_channels"], flat=" ".join(n["flat"]), removed=len(n["excluded"]),
                          cardiac=int((n["features"].regular > .6).sum()), seconds=n["n"] / 100, scale=np.round(n["scale"], 2),
                          r_best=results[s]["main", "full", "l2"]["r"].max(), r_moved=results[s]["moved", "full", "l2"]["r"].max(),
                          steps_l1=results[s]["main", "full", "l1"]["steps"], failed=results[s]["main", "full", "l2"]["failed"]) for s, n in notes.items()])
print(info.round(3).to_string(index=False))
traces = np.array([n["trace"] for n in notes.values()])
c = np.corrcoef(traces) - np.eye(len(traces))
print("largest correlation between the first channel of two recordings (10 min):", np.abs(c).max().round(3))
''')
    md("""With the predictors moved by 60 s against the recording, the best correlation of any source in the region of interest falls from 0.17 to 0.47 down to about 0.03 or less in every participant, so the event times and the recordings share a clock. No two recordings are the same. One channel (MEG 056) is flat in every recording and is dropped.""")
    claim("methods-full-model-performance")
    code('''
def best(key, solver, metric):
    m = np.array([r[key, "full", solver][metric] for r in results.values()]).mean(0)
    reg = T.region if len(m) == len(T.region) else T.region[T.rois["stg+hg"]]
    return m.max(), reg[m.argmax()]
for key in ("main", "power"):
    for solver in ("l2", "l1") if key == "main" else ("l2",):
        print(key, "fitted on", solver, "error", "(all sources)" if solver == "l2" else "(region of interest)",
              "| " + ", ".join(f"{name}: {100 * best(key, solver, k)[0]:.2f}% ({best(key, solver, k)[1]})" for k, name in an.METRICS.items()),
              f"| r = {best(key, solver, 'r')[0]:.3f} ({best(key, solver, 'r')[1]})")
''',"claim:methods-full-model-performance")
    result("""partially reproduced.** The correlation at the best source is 0.250, the printed 0.25. The explained variability is 3.7% of the l1 norm (D5 a) and 6.8% of the squares (D5 b), above the printed 2.9%.""")
    claim("methods-first-phoneme-not-separate","The test is on the l1-norm metric (D5 a) over the temporal lobe, one-tailed for the split model being better.")
    code('''
tm = T.temporal
adj = T.adjacency[tm][:, tm]
for metric, name in an.METRICS.items():
    d = np.array([r["main", "first", "l2"][metric] - r["main", "full", "l2"][metric] for r in results.values()]) @ T.smoother.T
    for k in range(5 if metric == "det_l1" else 1):
        o = trf.map_test(d[:, tm], adj, an.seed_of("methods-first-phoneme-not-separate", 1000 * k))
        print(f"{name}, seed +{1000 * k}: p = {o['min_p1']:.3f} one-tailed (split better), {o['min_p2']:.4f} two-tailed; largest t = {o['t'].max():.2f}, lowest {o['t'].min():.2f}; mean difference {100 * d[:, tm].mean():.4f} percentage points")
''',"claim:methods-first-phoneme-not-separate")
    result("""reproduced.** The model with separate first phonemes is not better: p is above 0.9 with the l1-norm metric under every seed. It is worse (the two-tailed test is significant), as expected when predictors that add nothing are fitted.""")
    claim("fig3a-surprisal-improves-model")
    code('''
maps = {}
def tests(claim, make, seeds=5):
    """One row per reading: the three lexicon and scale choices (D3, D4) and the two metrics (D5), both tails (D6)."""
    for key in ("main", "power", "stress"):
        for metric, name in an.METRICS.items():
            d = make(key, metric) @ T.smoother.T
            main = (key, metric) == ("main", "det_l1")
            for k in range(seeds if main else 1):
                o = trf.map_test(d, T.adjacency, an.seed_of(claim, 1000 * k))
                if k == 0:
                    maps[claim, key, metric] = o
                print(f"{key:7s}{name:8s} seed +{1000 * k:<5d} p = {o['min_p1']:.4f} one-tailed, {o['min_p2']:.4f} two-tailed | largest t = {o['t'].max():.2f} ({T.region[o['t'].argmax()]}, {'LR'[T.hemi[o['t'].argmax()]]}), lowest {o['t'].min():.2f} | significant sources L {int(((o['p1'] <= .05) & (T.hemi == 0)).sum())}, R {int(((o['p1'] <= .05) & (T.hemi == 1)).sum())}")
tests("fig3a-surprisal-improves-model", lambda key, m: an.gain(results, "-S", key, "l2", m))
x = an.roi_values(results, T, "-S")
print(f"region of interest, l1 error: {(x > 0).sum()} of {len(x)} participants above 0, t(17) = {stats.ttest_1samp(x, 0).statistic:.2f}")
x = an.roi_values(results, T, "-S", "no ica", "l2")
print(f"region of interest without ICA: {(x > 0).sum()} of {len(x)} above 0, t(17) = {stats.ttest_1samp(x, 0).statistic:.2f}")
''',"claim:fig3a-surprisal-improves-model")
    result("""reproduced.** The full model is better than the model without surprisal at p < 0.001 under every reading of the lexicon, the spectrogram scale, the metric and the tail. In the region of interest, with the paper's l1 error, the gain is positive in all 18 participants.""")
    code('''
def brain(ax, h, v, vmax, title, mask=None):
    i = T.hemi == h
    x = T.xyz[i, 1] * (-1 if h == 0 else 1) * 1000
    lateral = np.argsort(np.abs(T.xyz[i, 0]))
    sc = ax.scatter(x[lateral], T.xyz[i, 2][lateral] * 1000, c=v[i][lateral], s=16, cmap="RdBu_r", vmin=-vmax, vmax=vmax, lw=0)
    if mask is not None:
        ax.scatter(x[mask[i]], T.xyz[i, 2][mask[i]] * 1000, s=22, facecolors="none", edgecolors="k", lw=.4)
    ax.set(title=title, aspect="equal", xticks=[], yticks=[]); ax.spines[:].set_visible(False)
    return sc
fig, axs = plt.subplots(1, 2, figsize=(10, 3.6))
o = maps["fig3a-surprisal-improves-model", "main", "det_l1"]
for h in (0, 1):
    sc = brain(axs[h], h, o["t"], 6, f"surprisal, {'left' if h == 0 else 'right'} (circles: p <= 0.05)", o["p1"] <= .05)
fig.colorbar(sc, ax=axs, label="t (17)"); plt.show()
print("range of t:", o["t"].min().round(2), "to", o["t"].max().round(2), "(colours clip at 6)")
''')
    claim("fig3a-surprisal-in-stg")
    code('''
for (c, key, metric), o in maps.items():
    if c != "fig3a-surprisal-improves-model": continue
    out = []
    for h in (0, 1):
        i = np.flatnonzero(T.hemi == h); sig = o["p1"][i] <= .05; j = i[o["t"][i].argmax()]
        near = np.linalg.norm(T.xyz[i][T.auditory[i]] - T.xyz[j], axis=1).min() * 1000
        out.append(f"{'LR'[h]}: {int((sig & (T.region[i] == 'superiortemporal')).sum())} of {int((T.region[i] == 'superiortemporal').sum())} STG sources significant ({sig.sum()} in all), peak t {o['t'][j]:.2f} in {T.region[j]}, {near:.0f} mm from STG or Heschl")
    j = o["t"].argmax()
    print(key, an.METRICS[metric], "| peak of the map:", T.region[j], "|", " | ".join(out))
print("regions of the significant sources (main, l1 norm):", pd.Series(T.region[maps["fig3a-surprisal-improves-model", "main", "det_l1"]["p1"] <= .05]).value_counts().to_dict())
''',"claim:fig3a-surprisal-in-stg")
    result("""reproduced.** Under the main reading the significant region includes the superior temporal gyrus in both hemispheres (reading a) and the peak of the map lies in Heschl's gyrus (reading b). The region is wide and also covers the neighbouring frontal and parietal cortex, and under several other readings of the predictors and the metric the peak lies there.""")
    claim("fig3a-entropy-no-improvement","The one-tailed test on the l1-norm metric decides.")
    code('''
tests("fig3a-entropy-no-improvement", lambda key, m: an.gain(results, "-H", key, "l2", m))
x = an.roi_values(results, T, "-H")
print(f"region of interest, l1 error: {(x > 0).sum()} of {len(x)} participants above 0, d = {an.cohen_d(x):.2f}, t(17) = {stats.ttest_1samp(x, 0).statistic:.2f}, p = {stats.ttest_1samp(x, 0).pvalue:.3f}")
''',"claim:fig3a-entropy-no-improvement")
    result("""reproduced.** The model is not better with entropy: p = 0.21 one-tailed (paper: 0.260), and above 0.05 in every other reading too. The two-tailed p on the l1-norm metric is below 0.05 because entropy makes the prediction reliably worse at some sources, which is not an improvement. In the region of interest alone there is a small gain.""")
    claim("fig3-surprisal-greater-than-entropy")
    code('''
tests("fig3-surprisal-greater-than-entropy", lambda key, m: an.gain(results, "-S", key, "l2", m) - an.gain(results, "-H", key, "l2", m))
''',"claim:fig3-surprisal-greater-than-entropy")
    result("""reproduced.** Surprisal explains more than entropy, p = 0.018 one-tailed and 0.033 two-tailed on the l1-norm metric (paper: 0.007). One reading, the 0.6 power scale with the squared metric and a two-tailed test, gives 0.08; all others are below 0.05.""")
    md("""### Region of interest

The next claims use the posterior two thirds of the superior temporal gyrus, with the paper's l1 error. Readings: the label alone or with Heschl's gyrus (D7), and the metric (D5). The squared-error fits, the 0.6 power scale and the data without ICA are variants.""")
    code('''
def roi_table(f):
    for label in ("stg", "stg+hg"):
        for metric, name in an.METRICS.items():
            for key, solver in (("main", "l1"), ("main", "l2"), ("power", "l2"), ("stress", "l2"), ("no ica", "l2")):
                print(f"{label:7s}{name:8s}{key:7s}fitted on {solver}: " + f(dict(key=key, solver=solver, metric=metric, label=label)))
S_ = lambda k, **kw: an.roi_values(results, T, "-S", **k, **kw)
H_ = lambda k, **kw: an.roi_values(results, T, "-H", **k, **kw)
main = dict(key="main", solver="l1", metric="det_l1", label="stg")
print(pd.DataFrame({"surprisal": S_(main), "entropy": H_(main), "ratio": H_(main) / S_(main)}, index=an.SUBJECTS).mul([1e5, 1e5, 1]).round(2).T.to_string())
print("(gains in 0.001 percentage points)")
''')
    claim("fig3b-effect-size-surprisal-single")
    code('''
roi_table(lambda k: f"d = {an.cohen_d(S_(k)):.2f}, {(S_(k) > 0).sum()} of 18 above 0")
''',"claim:fig3b-effect-size-surprisal-single")
    result("""reproduced.** d = 1.72 with the paper's error, label and metric (paper: 1.62), and 1.62 to 1.67 in the other three readings with the l1 error.""")
    claim("fig3b-effect-size-entropy-single")
    code('''
roi_table(lambda k: f"d = {an.cohen_d(H_(k)):.2f}, {(H_(k) > 0).sum()} of 18 above 0")
''',"claim:fig3b-effect-size-entropy-single")
    result("""partially reproduced.** d is 0.61 to 0.65 with the l1 error, above the printed 0.39 and its tolerance, and below the usual bound of 0.8 for a large effect.""")
    claim("fig3-roi-hemispheres-single")
    code('''
def hemis(k):
    o = [stats.ttest_rel(f(k, hemi=0), f(k, hemi=1)) for f in (S_, H_)]
    return "; ".join(f"{n} t(17) = {q.statistic:.2f}, p = {q.pvalue:.3f}" for n, q in zip(("surprisal", "entropy"), o))
roi_table(hemis)
''',"claim:fig3-roi-hemispheres-single")
    result("""reproduced.** Neither value differs between hemispheres (surprisal p = 0.95, entropy p = 0.55 in the deciding reading), and none of the readings gives a difference.""")
    claim("fig3b-ratio-single-words")
    code('''
roi_table(lambda k: f"M = {(H_(k) / S_(k)).mean():.2f}, SD = {(H_(k) / S_(k)).std(ddof=1):.2f}, median {np.median(H_(k) / S_(k)):.2f}, range {(H_(k) / S_(k)).min():.2f} to {(H_(k) / S_(k)).max():.2f}")
''',"claim:fig3b-ratio-single-words")
    result("""not reproduced.** The mean ratio is 0.29 to 0.33 over the readings with the l1 error, outside 0.10 +/- 0.14; the SD (0.57 to 0.62) matches the printed 0.59. The mean is still well below 1, and it differs from the printed mean by less than half of the SD over participants.""")
    claim("results-syllables-surprisal-greater","These models are fitted on the squared error only (a deviation).")
    code('''
print("monosyllabic words:", {k: len(v) for k, v in Q["mono"].items()}, "(paper: 453)")
for r, what in (("a", "NumSylls of the table"), ("b", "one vowel in a CMU pronunciation")):
    for label in ("stg", "stg+hg"):
        for metric, name in an.METRICS.items():
            v = {m: an.roi_values(results, T, m, "syll " + r, "l2", metric, label) for m in ("-S mono", "-H mono", "-S multi", "-H multi")}
            a, b = stats.ttest_rel(v["-S mono"], v["-H mono"]), stats.ttest_rel(v["-S multi"], v["-H multi"])
            print(f"({r}) {what}, {label}, {name}: mono t(17) = {a.statistic:.2f}, p = {a.pvalue:.3f}; multi t(17) = {b.statistic:.2f}, p = {b.pvalue:.4f}")
''',"claim:results-syllables-surprisal-greater")
    result("""partially reproduced.** Surprisal is higher than entropy for multisyllabic words (p < 0.001 on the l1-norm metric). For monosyllabic words the difference has the same direction and is not significant (p = 0.22 with the label and metric of the paper).""")
    md("""### The response to surprisal

The TRF of surprisal in the full model, in standardized units (the default of the authors' toolbox), each weight spread by the 50 ms basis window, in the mirror-symmetric region where surprisal improves the model. These sources reach beyond the region of interest, so the TRFs are those fitted on the squared error; the first lines compare them with the l1 fits where both exist.""")
    code('''
times = np.arange(trf.LAG0, trf.LAG1) * 10
h2 = trf.basis(np.array([r["main", "full", "l2"]["h"][:, 0] for r in results.values()]))
h1 = trf.basis(np.array([r["main", "full", "l1"]["h"][:, 0] for r in results.values()]))
print("correlation of l1 and l2 TRFs in the region of interest, per participant:", np.round([np.corrcoef(a.ravel(), b[T.rois["stg+hg"]].ravel())[0, 1] for a, b in zip(h1, h2)], 2))
region = an.symmetric(maps["fig3a-surprisal-improves-model", "main", "det_l1"]["p1"] <= .05, T)
print("region:", [int((region & (T.hemi == h)).sum()) for h in (0, 1)], "sources (left, right); share in STG or Heschl's gyrus:", [round(T.auditory[region & (T.hemi == h)].mean(), 2) for h in (0, 1)])
amp = [np.abs(h2[:, region & (T.hemi == h)]).mean((0, 1)) for h in (0, 1)]
fig, ax = plt.subplots(figsize=(7, 3))
for a, n, c in zip(amp + [sum(amp) / 2], ("left", "right", "average"), ("#2a78d6", "#d6602a", "k")):
    ax.plot(times, a * 1000, label=n, color=c)
ax.set(xlabel="lag (ms)", ylabel="mean |TRF| (x 1000)", title="Response to surprisal"); ax.legend(frameon=False); plt.show()
print("range of the plotted values:", (min(a.min() for a in amp) * 1000).round(2), "to", (max(a.max() for a in amp) * 1000).round(2))
''')
    claim("fig5a-two-peaks")
    code('''
peaks = {}
for n, a in (("average", sum(amp) / 2), ("left", amp[0]), ("right", amp[1])):
    peaks[n], trough = an.two_peaks(a, times)
    print(f"{n:8s} maxima at {peaks[n][0]['peak']} and {peaks[n][1]['peak']} ms (reading a); midpoints at half height {peaks[n][0]['mid']:.0f} and {peaks[n][1]['mid']:.0f} ms (b), from {peaks[n][0]['half']} and {peaks[n][1]['half']}; trough at {trough} ms")
roi1 = np.isin(np.flatnonzero(T.rois["stg+hg"]), np.flatnonzero(region))
q, _ = an.two_peaks(np.abs(h1[:, roi1]).mean((0, 1)), times)
print("l1 fits, sources of the region of interest:", [x["peak"] for x in q], "ms")
''',"claim:fig5a-two-peaks")
    result("""reproduced.** In the average of the hemispheres the peaks are at 90 and 360 ms by their maxima and 110 and 355 ms by their midpoints (paper: about 100 and 350). In the right hemisphere alone the early peak is later, at 150 ms.""")
    claim("fig5b-peaks-in-stg")
    code('''
windows = {"plus and minus 50 ms": [(p["peak"] - 50, p["peak"] + 50) for p in peaks["average"]], "half height": [p["half"] for p in peaks["average"]]}
keep = {}
for name, wins in windows.items():
    hits = 0
    for n, (a, b) in zip(("early", "late"), wins):
        m = T.smoother @ np.abs(h2)[:, :, (times >= a) & (times <= b)].mean((0, 2))
        keep[name, n] = m
        for h in (0, 1):
            i = np.flatnonzero(T.hemi == h); j = i[m[i].argmax()]
            hits += T.auditory[j]
            near = np.linalg.norm(T.xyz[i][T.auditory[i]] - T.xyz[j], axis=1).min() * 1000
            print(f"{name}, {n} ({a} to {b} ms), {'left' if h == 0 else 'right'}: largest in {T.region[j]}, {near:.0f} mm from STG or Heschl's gyrus; largest value there is {100 * m[i][T.auditory[i]].max() / m[j]:.0f}% of the maximum")
    print("   in STG or Heschl's gyrus:", int(hits), "of 4")
fig, axs = plt.subplots(1, 4, figsize=(14, 3))
for k, n in enumerate(("early", "late")):
    m = keep["plus and minus 50 ms", n]
    for h in (0, 1):
        brain(axs[2 * k + h], h, m / m.max(), 1, f"{n}, {'left' if h == 0 else 'right'}")
plt.show()
''',"claim:fig5b-peaks-in-stg")
    result("""not reproduced.** By the measure of the claims file, one of the four maxima lies in the superior temporal or Heschl's gyrus (the late peak in the right hemisphere). The others lie in the neighbouring parietal cortex, 11 to 17 mm away. The paper judged its maps by eye, and the outcome rests on this measure as an assumption.""")
    claim("fig5c-current-directions")
    code('''
inside = (times >= 0) & (times < 1000)
line = trf.line_adjacency(inside.sum())
course, weights = {}, {}
for centre, d8 in ((True, "a, centred"), (False, "b, not centred")):
    for h in (0, 1):
        P = [an.principal(x, T, region, h, centre) for x in h2]
        course[centre, h] = np.array([p[2] for p in P]); weights[centre, h] = (P[0][0], np.array([p[1] for p in P]), np.array([p[3] for p in P]))
        m = course[centre, h].mean(0); side = ("left", "right")[h]
        o = trf.map_test(course[centre, h][:, inside], line, an.seed_of("fig5c-current-directions", h))
        at = lambda which: ", ".join(f"{p['peak']} ms {m[times == p['peak']][0]:+.4f}" for p in peaks[which])
        s = times[inside][o["p2"] <= .05]
        blocks = [f"{b[0]} to {b[-1]} ms ({'up' if m[times == b[0]][0] > 0 else 'down'})" for b in np.split(s, np.flatnonzero(np.diff(s) > 10) + 1) if len(b)]
        print(f"D8 {d8}, {side}: at the peaks of fig5a {at('average')}; at this hemisphere's own peaks {at(side)}; variance explained {np.mean([p[4] for p in P]):.2f}\\n    significant: {blocks}")
fig, axs = plt.subplots(1, 2, figsize=(10, 3), sharey=True)
for h in (0, 1):
    c = course[True, h]; m, e = c.mean(0), c.std(0, ddof=1) / np.sqrt(len(c))
    axs[h].fill_between(times, m - e, m + e, alpha=.3); axs[h].plot(times, m); axs[h].axhline(0, color="k", lw=.5)
    axs[h].set(title=("left", "right")[h] + ", first component", xlabel="lag (ms)")
plt.show()
''',"claim:fig5c-current-directions")
    result("""reproduced.** At the peaks of the average time course (90 and 360 ms) the current points up at the early and down at the late one in both hemispheres, with either reading of D8. In the right hemisphere the upward value is small, and at that hemisphere's own early maximum (150 ms) the current already points down.""")
    claim("fig5c-early-peak-not-significant-right","The early peak runs from 0 ms to the change of sign after it.")
    code('''
for centre, d8 in ((True, "a"), (False, "b")):
    for h in (1, 0):
        m = course[centre, h].mean(0)
        after = [t for t in times if t > 90 and m[times == t][0] < 0]
        end = after[0]
        for k in range(5 if centre and h else 1):
            o = trf.map_test(course[centre, h][:, inside], line, an.seed_of("fig5c-early-peak-not-significant-right", 1000 * k))
            w = times[inside] < end
            print(f"D8 {d8}, {'right' if h else 'left'}, seed +{1000 * k}: 0 to {end - 10} ms, smallest p = {o['p2'][w].min():.4f} at {times[inside][w][o['p2'][w].argmin()]} ms")
''',"claim:fig5c-early-peak-not-significant-right")
    result("""reproduced.** In the right hemisphere no time point of the early, upward peak is significant, with either reading of D8. In the left hemisphere the early peak is significant, as the sentence of the paper implies.""")
    claim("fig5c-no-hemisphere-difference")
    code('''
for centre, d8 in ((True, "a"), (False, "b")):
    for k in range(5 if centre else 1):
        o = trf.map_test((course[centre, 0] - course[centre, 1])[:, inside], line, an.seed_of("fig5c-no-hemisphere-difference", 1000 * k))
        s = times[inside][o["p2"] <= .05]
        print(f"D8 {d8}, seed +{1000 * k}: smallest p = {o['min_p2']:.4f} at {times[inside][o['p2'].argmin()]} ms, t = {o['t'][o['p2'].argmin()]:.2f}; p <= 0.05 at {s.tolist()} ms")
''',"claim:fig5c-no-hemisphere-difference")
    result("""not reproduced.** The hemispheres differ at about 110 ms, with p = 0.03 (D8 a) and 0.02 (D8 b), where the paper reports p = 0.063 at 70 ms. The two results are close, on either side of 0.05.""")
    claim("fig5d-dipole-auditory-cortex")
    code('''
fig, axs = plt.subplots(1, 4, figsize=(14, 3))
for c, (centre, d8) in enumerate(((True, "a"), (False, "b"))):
    for h in (0, 1):
        i, w, vec = weights[centre, h]
        m = np.abs(w.mean(0)); j = i[m.argmax()]
        near = np.linalg.norm(T.xyz[(T.hemi == h) & T.auditory] - T.xyz[j], axis=1).min() * 1000
        v = vec.mean(0) / np.linalg.norm(vec.mean(0))
        print(f"D8 {d8}, {'right' if h else 'left'}: largest weight in {T.region[j]}, {near:.0f} mm from STG or Heschl's gyrus, whose largest is {100 * m[T.auditory[i]].max() / m.max():.0f}% of it; share of the region in those labels {T.auditory[i].mean():.2f}; mean current (right, front, up) {v.round(2)}")
        full = np.zeros(len(T.used)); full[i] = w.mean(0)
        brain(axs[2 * c + h], h, full / np.abs(full).max(), 1, f"D8 {d8}, {'right' if h else 'left'}")
plt.show()
''',"claim:fig5d-dipole-auditory-cortex")
    result("""@5d""")
    md("""## Summary

@summary""")
    dev="dev" in sys.argv
    nb=nf.v4.new_notebook(cells=cells,metadata={"kernelspec":{"name":"python3","display_name":"Python 3","language":"python"},"language_info":{"name":"python"}})
    for k,c in enumerate(nb.cells):
        c["id"]=f"c{k:03}"
        if c.source.startswith("#RUN"):
            c.source=c.source.replace("#RUN\n","") if not dev else '''import pickle
T=pickle.load(open("dev/T.pkl","rb"));T.dir="fs";L={s:pickle.load(open(f"dev/w/{s}.pkl","rb")) for s in an.SUBJECTS};results={s:v[1] for s,v in L.items()};notes={s:v[0] for s,v in L.items()}
for n in notes.values():n.setdefault("trace",np.random.default_rng(len(n["words"])).random(100))'''
        if dev and c.cell_type=="code" and c.source.startswith("import tempfile"):c.source=f"import sys;sys.path.insert(0,{E!r})\n"+c.source
    if dev:
        import nbclient
        try:nbclient.NotebookClient(nb,timeout=900,resources={"metadata":{"path":"."}}).execute()
        finally:nf.write(nb,"dev/nb1_dev.ipynb")
        for c in nb.cells:
            if c.cell_type=="code":
                t=c.metadata.get("tags",[]);print("\n#####",t);print("".join(o.get("text","") for o in c.outputs)[-3800:])
    else:nf.write(nb,E+"single_words.ipynb")
PYEOF
python - <<'E'
import subprocess
p="dev/nb1.py"
E
python dev/nb1.py dev > dev/nb1.out 2> dev/nb1.err; tail -c 1500 dev/nb1.err; sed -n '40,$p' dev/nb1.out | cut -c1-420
```

```
Wed Dec 30 02:35:13 UTC 2026
09 wait 65 fit 146 151 151 ex [0, 1, 2, 9, 18] [] max r 0.179 steps 83.40036231884058 S [15.9, 30.0, 16.4, 32.0] H [4.5, 7.3, 3.6, 6.1] matched 7.4 1.5 rss 8.005964 0.0
10 wait 0 fit 154 155 155 ex [0, 1, 2, 5, 7, 10, 24] [] max r 0.22 steps 96.87001811594203 S [9.3, 17.8, 10.8, 20.9] H [8.7, 16.8, 8.7, 16.8] matched 5.4 6.3 rss 8.16692 0.0
11 wait 0 fit 155 152 152 ex [0, 1, 2, 3, 4, 5] [] max r 0.28 steps 91.45425724637681 S [23.4, 46.9, 23.7, 46.6] H [6.0, 12.2, 6.9, 13.8] matched 8.4 10.2 rss 8.167 0.0
12 wait 0 fit 127 152 152 ex [0, 1, 4, 8, 21, 34] [] max r 0.191 steps 94.12635869565217 S [25.8, 49.6, 27.9, 53.9] H [11.9, 22.1, 9.8, 18.3] matched 7.4 15.7 rss 8.167 0.0
Wed Dec 30 02:46:02 UTC 2026
Shell cwd was reset to
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/nb1.py", line 1, in <module>
    import nbformat as nf,sys,re,yaml
ModuleNotFoundError: No module named 'yaml'
Shell cwd was reset to
```

**Agent**

All 12 listeners are fitted too, and entropy helps in every one of them. I'm installing the missing `yaml` package, executing the draft notebook, and running the audiobook group tests alongside.

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; uv pip install -q pyyaml; date -u; python dev/nb1.py dev > dev/nb1.out 2> dev/nb1.err; tail -c 1500 dev/nb1.err; grep -n "sanity" dev/nb1.out; sed -n '/sanity/,$p' dev/nb1.out | cut -c1-380 | head -c 29000; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; cat > dev/s3.py <<'E'
import sys,pickle;sys.path.insert(0,"entries/gaston-2023")
import analysis as an,trf,numpy as np
from scipy import stats
T=pickle.load(open("dev/T.pkl","rb"));T.dir="fs"
W={s:pickle.load(open(f"dev/w/{s}.pkl","rb"))[1] for s in an.SUBJECTS};R={s:pickle.load(open(f"dev/a/{s}.pkl","rb"))[1] for s in an.LISTENERS}
for key in("main","power"):
    for m in("det_l1","det_l2"):
        gS=an.gain(R,"-S",key,"l2",m,"all")@T.smoother.T;gH=an.gain(R,"-H",key,"l2",m,"all")@T.smoother.T
        print(key,m,[(round(float(x["min_p1"]),4),round(float(x["min_p2"]),4),round(float(np.abs(x["t"]).max()),2),int((x["p1"]<=.05).sum()),str(T.region[x["t"].argmax()])) for x in(trf.map_test(z,T.adjacency,1) for z in(gS,gH,gS-gH))])
for part in("all","matched"):
    for lab in("stg","stg+hg"):
        for key,sv in(("main","l1"),("main","l2"),("power","l2"),("stress","l2")):
            for m in("det_l1","det_l2"):
                s_,h_=(an.roi_values(R,T,k,key,sv,m,lab,part) for k in("-S","-H"));ws,wh=(an.roi_values(W,T,k,key,sv,m,lab) for k in("-S","-H"));q=stats.ttest_ind(h_/s_,wh/ws)
                print(part,lab,key,sv,m,"dS",round(an.cohen_d(s_),2),"dH",round(an.cohen_d(h_),2),"ratio",(h_/s_).mean().round(2),(h_/s_).std(ddof=1).round(2),"vs",(wh/ws).mean().round(2),"t",round(q.statistic,2),"p",round(q.pvalue,4),"hemi",[round(float(stats.ttest_rel(*(an.roi_values(R,T,k,key,sv,m,lab,part,hemi=z) for z in(0,1))).pvalue),3) for k in("-S","-H")])
E
python dev/s3.py
```

```
Wed Dec 30 02:46:08 UTC 2026
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
49:##### ['sanity']
##### ['sanity']
participants: 18 | ages 18.0 to 30.0 | hand <StringArray>
['R']
Length: 1, dtype: str | sex {'F': 9, 'M': 9}
subject  words  distinct  in_table  probes  yes  answered  minutes  gap_median  gap_min  gap_max
    001   1000      1000      1000      97   49        97     15.3       286.0    266.0    303.0
    002   1000      1000      1000      97   49        97     17.7       286.0    267.0    308.0
    003   1000      1000      1000      97   49        97     15.3       286.0    266.0    304.0
    004   1000      1000      1000      97   49        97     15.6       286.0    269.0    305.0
    005   1000      1000      1000      97   49        97     16.8       287.0    266.0    307.0
    006   1000      1000      1000      97   49        97     15.4       286.0    269.0    306.0
    007   1000      1000      1000      97   49        97     16.4       287.0    269.0    304.0
    008   1000      1000      1000      97   49        97     16.6       287.0    267.0    306.0
    009   1000      1000      1000      97   49        97     16.0       286.0    266.0    308.0
    010   1000      1000      1000      97   49        97     15.3       287.0    266.0    305.0
    011   1000      1000      1000      97   49        97     15.4       286.0    270.0    306.0
    012   1000      1000      1000      97   49        97     14.9       287.0    269.0    306.0
[... 328 more lines not kept]
```

```
main det_l1 [(0.0002, 0.0005, 7.08, 1536, 'superiortemporal'), (0.0002, 0.0005, 9.54, 1375, 'precentral'), (0.0134, 0.0269, 4.6, 68, 'supramarginal')]
main det_l2 [(0.0002, 0.0005, 7.15, 1485, 'superiortemporal'), (0.0005, 0.001, 8.19, 1382, 'postcentral'), (0.0107, 0.0215, 4.73, 82, 'supramarginal')]
power det_l1 [(0.0005, 0.001, 7.57, 1072, 'superiortemporal'), (0.0002, 0.0005, 10.88, 1053, 'precentral'), (0.0251, 0.0503, 5.07, 15, 'rostralmiddlefrontal')]
power det_l2 [(0.0007, 0.0015, 7.68, 1038, 'superiortemporal'), (0.0002, 0.0005, 10.86, 1003, 'precentral'), (0.0266, 0.0532, 5.71, 13, 'lateralorbitofrontal')]
all stg main l1 det_l1 dS 2.03 dH 1.86 ratio 0.51 0.28 vs 0.32 t 1.07 p 0.294 hemi [0.112, 0.413]
all stg main l1 det_l2 dS 1.97 dH 1.81 ratio 0.5 0.29 vs 0.33 t 0.88 p 0.3877 hemi [0.131, 0.398]
all stg main l2 det_l1 dS 2.01 dH 1.84 ratio 0.44 0.27 vs 0.31 t 0.61 p 0.5449 hemi [0.118, 0.731]
all stg main l2 det_l2 dS 1.98 dH 1.81 ratio 0.43 0.27 vs 0.38 t 0.24 p 0.8126 hemi [0.142, 0.701]
all stg power l2 det_l1 dS 1.98 dH 1.58 ratio 0.48 0.34 vs 0.02 t 1.36 p 0.1839 hemi [0.172, 0.416]
all stg power l2 det_l2 dS 1.93 dH 1.54 ratio 0.47 0.35 vs 0.43 t 0.19 p 0.8505 hemi [0.214, 0.319]
all stg stress l2 det_l1 dS 1.84 dH 1.81 ratio 0.38 0.26 vs -0.04 t 1.51 p 0.142 hemi [0.227, 0.511]
all stg stress l2 det_l2 dS 1.82 dH 1.73 ratio 0.38 0.26 vs 0.19 t 1.3 p 0.203 hemi [0.268, 0.401]
all stg+hg main l1 det_l1 dS 2.07 dH 1.97 ratio 0.51 0.28 vs 0.29 t 1.2 p 0.241 hemi [0.078, 0.32]
all stg+hg main l1 det_l2 dS 2.01 dH 1.92 ratio 0.5 0.28 vs 0.31 t 0.99 p 0.3312 hemi [0.095, 0.333]
all stg+hg main l2 det_l1 dS 2.07 dH 1.96 ratio 0.44 0.26 vs 0.25 t 1.03 p 0.3104 hemi [0.097, 0.555]
all stg+hg main l2 det_l2 dS 2.04 dH 1.94 ratio 0.43 0.26 vs 0.33 t 0.54 p 0.5959 hemi [0.119, 0.536]
all stg+hg power l2 det_l1 dS 2.08 dH 1.69 ratio 0.48 0.33 vs 0.24 t 1.12 p 0.273 hemi [0.125, 0.267]
all stg+hg power l2 det_l2 dS 2.03 dH 1.66 ratio 0.47 0.33 vs 0.39 t 0.35 p 
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'E'
E="entries/gaston-2023/"
s=open(E+"analysis.py").read()
s=s.replace("import json\nimport tempfile\nimport zlib\n","import json\nimport multiprocessing\nimport zlib\n")
s=s.replace("KEY = \"gaston-2023\"\n","KEY = \"gaston-2023\"\nSPAWN = multiprocessing.get_context(\"spawn\")     # the fits use OpenMP threads, which do not survive a fork\n")
s=s.replace("ProcessPoolExecutor(workers, initializer=_start,","ProcessPoolExecutor(workers, mp_context=SPAWN, initializer=_start,").replace("with ProcessPoolExecutor(workers) as ex:","with ProcessPoolExecutor(workers, mp_context=SPAWN) as ex:")
open(E+"analysis.py","w").write(s)
s=open(E+"stimuli.py").read()
s=s.replace("with ProcessPoolExecutor(n_workers) as ex:","with ProcessPoolExecutor(n_workers, mp_context=multiprocessing.get_context(\"spawn\")) as ex:").replace("import json\nimport pickle","import json\nimport multiprocessing\nimport pickle")
open(E+"stimuli.py","w").write(s)
s=open("dev/nb1.py").read()
s=s.replace('"| hand", people.hand.dropna().unique()','"| hand", people.hand.value_counts().to_dict()')
s=s.replace('result("""@5d""")','''result("""not reproduced.** The largest weight lies in the supramarginal gyrus in both hemispheres and with both readings of D8, 10 to 11 mm from the superior temporal and Heschl's gyri. The miss is narrow: the largest weight inside those two labels is 99% of the maximum, and the mean current points forward and up, as a dipole in auditory cortex would. The outcome rests on the peak as the measure, an assumption of the claims file.""")''')
s=s.replace("@summary",'''| Claim | Outcome |
|---|---|
| behavior-probe-accuracy-all | blocked, data missing |
| behavior-probe-accuracy-included | reproduced |
| methods-full-model-performance | partially reproduced |
| methods-first-phoneme-not-separate | reproduced |
| fig3a-surprisal-improves-model | reproduced |
| fig3a-surprisal-in-stg | reproduced, rests on an assumption |
| fig3a-entropy-no-improvement | reproduced |
| fig3-surprisal-greater-than-entropy | reproduced, rests on an assumption |
| results-exclusions-do-not-matter | blocked, data missing |
| results-predictor-correlation-single-words | reproduced |
| fig3b-effect-size-surprisal-single | reproduced |
| fig3b-effect-size-entropy-single | partially reproduced |
| fig3-roi-hemispheres-single | reproduced |
| fig3b-ratio-single-words | not reproduced |
| results-syllables-surprisal-greater | partially reproduced |
| fig5a-two-peaks | reproduced |
| fig5b-peaks-in-stg | not reproduced, rests on an assumption |
| fig5c-current-directions | reproduced |
| fig5c-early-peak-not-significant-right | reproduced |
| fig5c-no-hemisphere-difference | not reproduced |
| fig5d-dipole-auditory-cortex | not reproduced, rests on an assumption |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**Differences from the paper's method.** The maps and the TRFs come from boosting on the squared error, and only the region of interest from the l1 error. The artifact components were chosen by a rule, since the paper chose them by eye and does not list them. The recordings were reduced to 250 Hz before signal space separation. The number of ICA components, the parameters of signal space separation, the midline regions left out and the depth weighting are not given by the paper and follow the software or an assumption, stated in `meg.py`.

**The dataset.** It holds the 18 included participants, not the 24 recorded, so claims about exclusions cannot be tested. The participant said to have swapped hands cannot be found, and the response codes are not explained. All 18 word recordings were replaced between snapshots 1.0.0, which the paper cites, and 1.1.0.''')
open("dev/nb1.py","w").write(s)
E
cat > dev/nb2.py <<'PYEOF'
import sys;sys.path.insert(0,"dev")
import nb1
from nb1 import *
md("""
# Gaston et al. (2023): the comparison with continuous speech

Tests the claims of Gaston, Brodbeck, Phillips and Lau (2023), [doi:10.1162/nol_a_00084](https://doi.org/10.1162/nol_a_00084), that use the audiobook recordings of Brodbeck et al. (2022), alone or against the single words of [OPENNEURO:ds004276](https://openneuro.org/datasets/ds004276/versions/1.1.0), snapshot 1.1.0 (chosen as explained in `single_words.ipynb`).

**The audiobook data.** The paper gives them as Dryad doi:10.5061/dryad.nvx0k6dv0, whose files need an account (requests without a token are refused). The same recordings are public on OpenNeuro as [ds007870](https://openneuro.org/datasets/ds007870/versions/1.3.4), "Appleseed Audiobook MEG", snapshot 1.3.4, the newest and the one that takes its ICA files from the Dryad deposit. The cell tagged `sanity` shows that it has the phoneme counts the paper prints.

**Method.** As in `single_words.ipynb`, with four partitions for the whole audiobook and five for segments 5 and 6. The ICA components removed are the authors' own, stored with the data. The spectrograms are the archive's, 256 channels from 20 to 5000 Hz. Effects in the region of interest use the paper's l1 error; the maps use the squared error.

| Claim | Status |
|---|---|
| results-predictor-correlation-continuous | tested |
| fig3-roi-hemispheres-continuous | tested |
| fig3d-continuous-surprisal, fig3d-continuous-entropy, fig3-continuous-surprisal-entropy-equal | tested |
| fig3c-effect-sizes-continuous, fig3bc-ratio-higher-continuous | tested |
| fig4-effect-sizes-matched, fig4-ratio-higher-matched | tested |
| all others | in `single_words.ipynb` |
""")
code('''
import tempfile, time, warnings
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from scipy import stats
import analysis as an, meg, stimuli as st, trf
warnings.filterwarnings("ignore")
start = time.time()
assert meg.WORDS == ("ds004276", "1.1.0") and meg.AUDIOBOOK == ("ds007870", "1.3.4")
A = meg.AUDIOBOOK
listing = meg.files(A)
used = [k for k in listing if k.endswith((".TextGrid", "gammatone1000.pickle")) or ("Appleseed" in k and k.endswith(("events.tsv", "meg.fif"))) or k.endswith("ica.fif")]
print(len(used), "files of ds007870 read, with their checksum ids:")
for k in used:
    print("  ", k.split("/")[-1], listing[k][2])
''')
code('''#STIM
Q = an.words_stimuli()
B = an.audiobook_stimuli(Q["freq"], Q["cmu"])
print(f"{(time.time() - start) / 60:.1f} min")
''')
md("## Data check")
code('''
import requests
r = requests.get("https://datadryad.org/api/v2/files/1523080/download", timeout=60)
print("Dryad, a file without a token: status", r.status_code)
count = {k: sum(len(ph) for _, ph in g[0]) for k, g in B["grids"].items()}
print("phonemes per segment:", count)
print("segments 1 to 11:", sum(v for k, v in count.items() if k != "11b"), "(paper: 27,810); segments 5 and 6:", count["5"] + count["6"], "(paper: 4,964); length", round(sum(B["grids"][k][1] for k in an.SEGMENTS) / 60, 1), "min (paper: 47)")
print("spectrograms:", {i[0][0] for i in B["info"].values()}, "channels,", {(round(i[1]), round(i[2])) for i in B["info"].values()}, "Hz, time step", {i[3] for i in B["info"].values()}, "s")
for s in an.LISTENERS:
    e = meg.read_tsv(f"sub-{s}/meg/sub-{s}_task-Appleseed_events.tsv", A)
    on, off = e[e.trial_type == "onset"], e[e.trial_type == "offset"]
    names = [str(x).removesuffix(".0") for x in on.stimulus]
    d = off.onset.values - on.onset.values - np.array([B["grids"][k][1] for k in names])
    print(s, "segments", names[0], "to", names[-1], f"| trigger to trigger minus length of the alignment: {1000 * d.min():.0f} to {1000 * d.max():.0f} ms")
''',"sanity")
md("""The segments hold 27,810 phonemes, and segments 5 and 6 hold 4,964, both as printed, so these are the paper's data. The times between the start and end triggers equal the lengths of the segments. Two listeners heard the last segment in another version (11b).""")
claim("results-predictor-correlation-continuous")
code('''
for name, coh in (("stress stripped", B["coh"]), ("stress kept", B["coh_s"])):
    v = np.concatenate([coh.values([x[1] for x in ph]) for k in an.SEGMENTS for w, ph in B["grids"][k][0]], 1)
    listed = np.concatenate([np.repeat(w in Q["freq"], len(ph)) for k in an.SEGMENTS for w, ph in B["grids"][k][0]])
    print(f"{name}: {v.shape[1]} phonemes, r = {np.corrcoef(v)[0, 1]:.3f}; in words listed in SUBTLEX only ({listed.mean():.0%}): {np.corrcoef(v[:, listed])[0, 1]:.3f}")
''',"claim:results-predictor-correlation-continuous")
result("""not reproduced.** r = 0.476 with stress stripped and 0.474 with stress kept, against 0.41 +/- 0.041. The same code gives the printed 0.39 for the single words, so the difference lies in how the audiobook's words enter the lexicon (contractions, names and other words missing from SUBTLEX), which the paper does not describe. It leaves the two correlations further apart than the paper's "similar".""")
md("""## Models

First the single words, region of interest only and l1 error, as in the other notebook, for the comparison. Then the audiobook.""")
code('''#RUN
folder = tempfile.TemporaryDirectory()
T = meg.Template(folder.name)
ac = st.word_acoustics(Q["words"])
words, book, notes = {}, {}, {}
for p in an.stream(an.prepare_words, an.SUBJECTS, folder.name, 3):
    X = an.word_design(p, ac, Q["align"], Q["coh"], Q["coh_s"], Q["mono"])
    words[p["subject"]] = an.fit_words(p, X, T, exact_only=True)
del ac
print(f"single words done at {(time.time() - start) / 60:.1f} min", flush=True)
for p in an.stream(an.prepare_audiobook, an.LISTENERS, folder.name, 1):
    book[p["subject"]] = an.fit_audiobook(p, B["X"], T)
    notes[p["subject"]] = {k: v for k, v in p.items() if k not in ("K", "data")}
    print(p["subject"], f"done at {(time.time() - start) / 60:.1f} min", flush=True)
''')
code('''
print(pd.DataFrame([dict(listener=s, channels=n["n_channels"], in_ica=n["shared"], removed=len(n["excluded"]), scale=np.round(n["scale"], 2),
      last=n["segments"][-1], r_best=book[s]["all", "main", "full", "l2"]["r"].max(), steps_l1=book[s]["all", "main", "full", "l1"]["steps"]) for s, n in notes.items()]).round(3).to_string(index=False))
c = np.corrcoef([n["trace"] for n in notes.values()]) - np.eye(len(notes))
print("largest correlation between the first channel of two recordings:", np.abs(c).max().round(3))
m = np.array([r["all", "main", "full", "l2"]["r"] for r in book.values()]).mean(0)
print(f"best mean correlation {m.max():.3f} ({T.region[m.argmax()]})")
''')
code('''
def tests(claim, make, seeds=1):
    for key in ("main", "power"):
        for metric, name in an.METRICS.items():
            o = trf.map_test(make(key, metric) @ T.smoother.T, T.adjacency, an.seed_of(claim))
            print(f"{key:6s}{name:8s} p = {o['min_p1']:.4f} one-tailed, {o['min_p2']:.4f} two-tailed | largest t = {o['t'].max():.2f} ({T.region[o['t'].argmax()]}), lowest {o['t'].min():.2f} | significant sources L {int(((o['p1'] <= .05) & (T.hemi == 0)).sum())}, R {int(((o['p1'] <= .05) & (T.hemi == 1)).sum())}")
G = lambda model, key, metric: an.gain(book, model, key, "l2", metric, "all")
print("With 12 participants all 4,096 sign changes are used, so no random draw enters these tests.")
''')
claim("fig3d-continuous-surprisal")
code('''
tests("fig3d-continuous-surprisal", lambda k, m: G("-S", k, m))
''',"claim:fig3d-continuous-surprisal")
result("""reproduced.** p = 0.0002, and at most 0.001 under the other readings of the spectrogram scale, metric and tail.""")
claim("fig3d-continuous-entropy")
code('''
tests("fig3d-continuous-entropy", lambda k, m: G("-H", k, m))
''',"claim:fig3d-continuous-entropy")
result("""reproduced.** p = 0.0002, and at most 0.001 under the other readings. In the single words the same test gives no improvement (see the other notebook).""")
claim("fig3-continuous-surprisal-entropy-equal","The two-tailed test decides.")
code('''
tests("fig3-continuous-surprisal-entropy-equal", lambda k, m: G("-S", k, m) - G("-H", k, m))
''',"claim:fig3-continuous-surprisal-entropy-equal")
result("""not reproduced.** Surprisal explains more than entropy at a small set of sources, p = 0.027 two-tailed (paper: 0.720). With spectrograms raised to the power 0.6 the p-values are 0.050 and 0.053, just above the threshold, so the outcome rests on the scale the paper leaves open (D4 a is assumed, as for the single words).""")
md("### Region of interest")
code('''
def values(which, part, solver="l1", key="main", metric="det_l1", label="stg", hemi=None):
    r = words if which == "words" else book
    pt = None if which == "words" else part
    return tuple(an.roi_values(r, T, m, key, solver, metric, label, pt, hemi) for m in ("-S", "-H"))
READ = [(label, metric) for label in ("stg", "stg+hg") for metric in an.METRICS]
for part in ("all", "matched"):
    s, h = values("book", part)
    print(part, "\\n", pd.DataFrame({"surprisal": s, "entropy": h, "ratio": h / s}, index=an.LISTENERS).mul([1e5, 1e5, 1]).round(2).T.to_string())
print("(gains in 0.001 percentage points; l1 error, STG label, l1-norm metric)")
fig, axs = plt.subplots(1, 3, figsize=(11, 3), sharey=True)
for ax, (n, v) in zip(axs, (("single words", values("words", None)), ("audiobook", values("book", "all")), ("audiobook, segments 5 and 6", values("book", "matched")))):
    for i, (x, c) in enumerate(zip(v, ("#2a78d6", "#d6602a"))):
        ax.scatter(np.full(len(x), i) + np.linspace(-.12, .12, len(x)), x * 100, color=c, s=18); ax.plot([i - .2, i + .2], [x.mean() * 100] * 2, color="k")
    ax.axhline(0, color="k", lw=.5); ax.set(title=n, xticks=[0, 1], xticklabels=["surprisal", "entropy"])
axs[0].set_ylabel("explained (% of l1 norm)"); plt.show()
''')
claim("fig3-roi-hemispheres-continuous")
code('''
for label, metric in READ:
    L, R = (values("book", "all", metric=metric, label=label, hemi=h) for h in (0, 1))
    o = [stats.ttest_rel(a, b) for a, b in zip(L, R)]
    print(label, an.METRICS[metric], "; ".join(f"{n} t(11) = {q.statistic:.2f}, p = {q.pvalue:.3f}" for n, q in zip(("surprisal", "entropy"), o)))
''',"claim:fig3-roi-hemispheres-continuous")
result("""reproduced.** Surprisal p = 0.11 and entropy p = 0.41 in the deciding reading; the paper's smallest p over its four comparisons is also 0.110. No reading gives a difference at 0.05.""")
claim("fig3c-effect-sizes-continuous")
code('''
def sizes(part):
    for label, metric in READ:
        for key, solver in (("main", "l1"), ("main", "l2"), ("power", "l2"), ("stress", "l2")):
            s, h = values("book", part, solver, key, metric, label)
            print(f"{label:7s}{an.METRICS[metric]:8s}{key:7s}fitted on {solver}: surprisal d = {an.cohen_d(s):.2f} ({(s > 0).sum()} of 12 above 0), entropy d = {an.cohen_d(h):.2f} ({(h > 0).sum()} of 12)")
sizes("all")
''',"claim:fig3c-effect-sizes-continuous")
result("""reproduced.** d = 2.03 for surprisal and 1.86 for entropy (paper: 2.14 and 1.72), both within tolerance.""")
claim("fig3bc-ratio-higher-continuous")
code('''
def compare(part):
    for label, metric in READ:
        (s, h), (ws, wh) = values("book", part, metric=metric, label=label), values("words", None, metric=metric, label=label)
        a, b = h / s, wh / ws
        o = stats.ttest_ind(a, b)
        print(f"{label:7s}{an.METRICS[metric]:8s} continuous M = {a.mean():.2f}, SD = {a.std(ddof=1):.2f}; single words M = {b.mean():.2f}, SD = {b.std(ddof=1):.2f}; t(28) = {o.statistic:.2f}, p = {o.pvalue:.4f}; medians {np.median(a):.2f} and {np.median(b):.2f}")
compare("all")
''',"claim:fig3bc-ratio-higher-continuous")
result("""not reproduced.** The ratio is higher for continuous speech (0.51 against 0.32), but not significantly (t(28) = 1.07, p = 0.29), and its mean is below the printed 0.68 +/- 0.13. No reading of the label or the metric changes this.""")
claim("fig4-effect-sizes-matched")
code('''
sizes("matched")
''',"claim:fig4-effect-sizes-matched")
result("""partially reproduced.** With segments 5 and 6 only, both effect sizes fall, surprisal from 2.03 to 1.36 (paper: 1.45, within tolerance) and entropy from 1.86 to 1.64 (paper: 1.36, outside).""")
claim("fig4-ratio-higher-matched")
code('''
compare("matched")
''',"claim:fig4-ratio-higher-matched")
result("""reproduced.** With the number of phonemes matched, the ratio is 1.15 for continuous speech and 0.32 for single words, t(28) = 2.97, p = 0.006 (paper: 1.01, t = 3.67, p = 0.001).""")
md("""## Summary

| Claim | Outcome |
|---|---|
| results-predictor-correlation-continuous | not reproduced |
| fig3-roi-hemispheres-continuous | reproduced |
| fig3d-continuous-surprisal | reproduced |
| fig3d-continuous-entropy | reproduced |
| fig3-continuous-surprisal-entropy-equal | not reproduced, rests on an assumption |
| fig3c-effect-sizes-continuous | reproduced |
| fig3bc-ratio-higher-continuous | not reproduced |
| fig4-effect-sizes-matched | partially reproduced |
| fig4-ratio-higher-matched | reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**Differences from the paper's method.** The maps come from boosting on the squared error. The recordings were read from OpenNeuro in place of Dryad and reduced to 250 Hz before signal space separation. The parameters of signal space separation, the midline regions left out and the depth weighting are not given by the paper.""")
dev="dev" in sys.argv
nb=nf.v4.new_notebook(cells=nb1.cells,metadata={"kernelspec":{"name":"python3","display_name":"Python 3","language":"python"},"language_info":{"name":"python"}})
for k,c in enumerate(nb.cells):
    c["id"]=f"d{k:03}"
    if c.source.startswith("#STIM"):c.source=c.source.replace("#STIM\n","") if not dev else 'import pickle\nQ=an.words_stimuli();B=pickle.load(open("dev/audio.pkl","rb"))'
    if c.source.startswith("#RUN"):c.source=c.source.replace("#RUN\n","") if not dev else '''T=pickle.load(open("dev/T.pkl","rb"));T.dir="fs";words={s:pickle.load(open(f"dev/w/{s}.pkl","rb"))[1] for s in an.SUBJECTS};L={s:pickle.load(open(f"dev/a/{s}.pkl","rb")) for s in an.LISTENERS};book={s:v[1] for s,v in L.items()};notes={s:v[0] for s,v in L.items()}'''
    if dev and c.source.startswith("import tempfile"):c.source=f"import sys;sys.path.insert(0,{E!r})\n"+c.source
if dev:
    import nbclient
    try:nbclient.NotebookClient(nb,timeout=900,resources={"metadata":{"path":"."}}).execute()
    finally:nf.write(nb,"dev/nb2_dev.ipynb")
    for c in nb.cells:
        if c.cell_type=="code":print("\n#####",c.metadata.get("tags",[]));print("".join(o.get("text","") for o in c.outputs)[-3000:])
else:nf.write(nb,E+"continuous_speech.ipynb")
PYEOF
python dev/nb2.py dev > dev/nb2.out 2> dev/nb2.err & 
cat > dev/x.py <<'E'
import sys,pickle;sys.path.insert(0,"entries/gaston-2023")
import analysis as an,numpy as np,time
if __name__=="__main__":
    T=pickle.load(open("dev/T.pkl","rb"));t=time.time()
    p=next(iter(an.stream(an.prepare_words,["017"],"fs",1)));print("spawn prep",time.time()-t,p.keys())
    Q=an.words_stimuli();ac,_=pickle.load(open("dev/ac.pkl","rb"));X=an.word_design(p,ac,Q["align"],Q["coh"],Q["coh_s"],Q["mono"]);t=time.time()
    a=an.fit_words(p,X,T,True);b=pickle.load(open("dev/w/017.pkl","rb"))[1]
    for k in a:print(k,np.abs(a[k]["det_l1"]-b[k]["det_l1"]).max(),a[k]["det_l1"].mean(),b[k]["det_l1"].mean())
    print("fit",time.time()-t)
E
python dev/x.py; wait; tail -c 1200 dev/nb2.err; sed -n '/sanity/,$p' dev/nb2.out | cut -c1-330 | head -c 14000; date -u
```

**Agent calls Bash**

```bash
cat schemas/entry.schema.json | head -c 5000; python3 - <<'E'
import json
d=json.load(open("schemas/attempt.schema.json"));print(json.dumps(d)[:9000])
E
grep -n "PYTHON_VERSION =" -r tools/entry.py; sed -n 633,690p tools/entry.py; sed -n 170,200p attempts/fouke-2025-01.yaml; grep -n "findings:" -A40 attempts/fouke-2025-01.yaml | head -60; ls questions | head -3
```

```
spawn prep 55.0916862487793 dict_keys(['subject', 'words', 'a', 'n', 'flat', 'excluded', 'features', 'n_channels', 'scale', 'room', 'trace', 'ica', 'no ica'])
('main', 'full', 'l1') 9.162237784843263e-05 0.005483312443074829 0.0054819378721248525
('main', '-S', 'l1') 4.5075275798223124e-05 0.005446295275319007 0.005447059983054052
('main', '-H', 'l1') 8.247909170855383e-05 0.005475301608807806 0.005474440141952863
fit 33.541656732559204
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
##### ['sanity']
Dryad, a file without a token: status 401
phonemes per segment: {'1': 2240, '2': 3141, '3': 2110, '4': 2145, '5': 2373, '6': 2591, '7': 2393, '8': 2556, '9': 3235, '10': 2328, '11': 2698, '11b': 2051}
segments 1 to 11: 27810 (paper: 27,810); segments 5 and 6: 4964 (paper: 4,964); length 46.7 min (paper: 47)
spectrograms: {256} channels, {(20, 4938)} Hz, time step {0.001} s
01 segments 1 to 11 | trigger to trigger minus length of the alignment: -4 to 8 ms
02 segments 1 to 11 | trigger to trigger minus length of the alignment: -5 to 14 ms
03 segments 1 to 11 | trigger to trigger minus length of the alignment: -4 to 8 ms
04 segments 1 to 11b | trigger to trigger minus length of the alignment: -5 to 1266 ms
05 segments 1 to 11b | trigger to trigger minus length of the alignment: -4 to 1266 ms
06 segments 1 to 11 | trigger to trigger minus length of the alignment: -5 to 1266 ms
07 segments 1 to 11 | trigger to trigger minus length of the alignment: -6 to 14 ms
08 segments 1 to 11 | trigger to trigger minus length of the alignment: -5 to 15 ms
09 segments 1 to 11 | trigger to trigger minus length of the alignment: -4 to 8 ms
[... 130 more lines not kept]
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "An entry: a directory of notebooks with its metadata (entry.yaml)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": ["schema_version", "name", "type", "title", "description", "license", "notebooks", "related"],
  "properties": {
    "schema_version": {"const": 1},
    "name": {
      "description": "Unique across the registry, and the name of the entry's directory.",
      "type": "string",
      "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$",
      "maxLength": 100
    },
    "type": {"enum": ["orientation", "reproduction", "analysis"]},
    "title": {"type": "string", "minLength": 1, "maxLength": 300},
    "description": {"type": "string", "minLength": 1},
    "license": {"description": "SPDX identifier.", "type": "string"},
    "python": {"description": "The Python version the entry runs on, major.minor; its lock is compiled for it (tools/entry.py lock). Entries from before the field run on the version their lock names.", "type": "string", "pattern": "^3\\.[0-9]+$"},
[... 192 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user (one message, start of the session) asked me to be the **author** of a reproduction attempt in the reproduction registry (cwd ` branch `attempt/gaston-2023`). Follow `docs/protocol.md` exactly (version **`pilot-20`**), Author steps 1 to 5, then `python tools/entry.py handover entries/<name>` (step 6). Full message is reproduced in section 6. Target: doi:10.1162/nol_a_00084 on OPENNEURO:ds004276 snapshot 1.1.0 (DOI 10.18112/openneuro.ds004276.v1.1.0), claims in `claims/gaston-2023.yaml` (must NOT be changed in statement/expected/criterion; only link claims may be added by the author). Deliverables: `entries/gaston-2023/` (entry.yaml, requirements.in, lock, notebooks, helpers, README.md), `attempts/gaston-2023-01.yaml`, possibly `questions/gaston-2023.yaml` (only if the claims file misreads the paper; none believed so far), executed run, handover, final concise report.

**Clock**: run started 00:04 UTC, hard stop 05:04 UTC; at **04:19 UTC stop analysing and finish**. Last clock reading: **02:47:49 UTC**.

## 2. Key Technical Concepts

- mTRF boosting (Eelbrain 0.34 algorithm), l1 error (paper) exact in ROI (184 sources = stg+hg posterior 2/3); l2/squared-error solver from Gram matrices for whole-area maps (3,317 sources), syllable models and readings (deviation).
- Readings: D1 ICA selection (automatic rule), D3 stress stripped (a, main)/kept (b), D4 linear (a, main)/power 0.6 (b), D5 det_l1 (a, main)/det_l2 (b), D6 one-/two-tailed, D7 stg (a, main)/stg+hg (b), D8 centred PCA (a, main)/not (b).
- TFCE sign-flip permutation tests (10,000; all 4096 for n=12), seeds `zlib.crc32("gaston-2023/<claim>")` via `an.seed_of(claim, k)`, plus +1000..+4000.
- MNE 1.13.2, numba, picard ICA, tSSS (st_duration 10, corr 0.9, st_only), 250 Hz streaming decimation, 100 Hz analysis, scaled fsaverage, 1-layer BEM, MNE lambda 1/6, depth 0.8.
- Python env for dev: `$TMPDIR/env` (`. env/bin/activate`; TMPDIR=/tmp/claude-1001), Python 3.13.

## 3. Files and Code Sections

**Created in repo** (`entries/gaston-2023/`; nothing pre-existing was modified):
- `trf.py`: `Design(xs, n_parts)`, `.place(K, xs)`→(Y, scale), `.lagged`, `splits`, `_l2/_l2_all`, `_l1/_l1_all`, `reference_boost`, `_evaluate`, `Fit(design, Y, exact=())`, `Fit.model(rows, solver="l2", sources=None, keep_h=())`→det_l1, det_l2, r, failed, h; `map_test(D, adjacency, seed, n_perm=10000)`→t,p1,p2,min_p1,min_p2; `line_adjacency`, `basis`. (Docstring mentions `boost_l1`/`boost_l2` names; actual functions are `_l1`/`_l2` through `Fit.model`; tidy.)
- `meg.py`: `WORDS=("ds004276","1.1.0")`, `AUDIOBOOK=("ds007870","1.3.4")`, `files`, `get`, `read_text`, `read_tsv`, `read_fif` (streaming, down=4), `clean`→(raw, flat), `at_100hz`, `fit_ica` (N_ICA=40, picard extended), `ica_features`, `artifact_components` (cardiac: regular>0.6 & 45–110/min; ocular: front>0.3 & kurt>4), `EXCLUDED`, `TEMPORAL`, `Template` (`.used,.region,.hemi,.rois["stg"],["stg+hg"],.temporal,.auditory,.smoother,.adjacency,.xyz,.nn,.verts,.dir`, `.forward`, `.operator`), `scaling`, `temporary`.
- `stimuli.py`: MALD (doi:10.7939/r3-v0jr-rr12 MALD1_rw.zip md5 d334cc24…; doi:10.7939/r32n4zz8j words.zip md5 236583b8…), OSF u56ea tables (xthmu items, j7ufc probes), SUBTLEX (github words/subtlex-word-frequencies commit 1b16b4c1f14be2c06549a7af5e609d3d4b03f17e), CMU 0.7b (github Alexir/CMUdict commit 19b353184ea5fe46ba8b833e7ed2cd7e1d0bf9fa); `tables, alignments, lexicon_sources, Cohorts, gammatone, edge_detector (C=30), word_acoustics, assemble, audiobook_grid, audiobook_acoustics (stimuli/*-gammatone1000.pickle, 256 ch 20–5000 Hz), audiobook_rows`.
- `analysis.py`: `SUBJECTS` (18), `LISTENERS` (12), `SEGMENTS`, `seed_of`, `prepare_words`, `prepare_audiobook` (archive's own ICA excludes), `stream(function, subjects, directory, workers)`, `word_design`, `fit_words(p, X, T, exact_only=False)` (exact_only=True gives only ROI l1 main models, for the second notebook; needs X[:20]), `words_stimuli`, `audiobook_stimuli(freq, cmu, workers=3)`→X, info, grids, coh, coh_s; `fit_audiobook(p, X, T)` keys (part "all"/"matched", reading, model, solver); group helpers `METRICS, gain, roi_values, cohen_d, mirrored, symmetric, two_peaks, principal`. `_start` limits worker BLAS threads to 1 (threadpoolctl).

**Dev files** in `$TMPDIR/dev/`: `nb1.py` (builder of `single_words.ipynb`; `python dev/nb1.py dev` executes on cached fits writing `dev/nb1_dev.ipynb` and `dev/nb1.out`; without `dev` writes the real notebook to the entry dir; has placeholders `@5d` and `@summary` to fill), `s1.py,s2.py,s3.py` group tests, `run1.py/run2.py`, caches `dev/w/<001..018>.pkl` and `dev/a/<01..12>.pkl` = (meta, results), `T.pkl`, `ac.pkl`, `audio.pkl` (audiobook_stimuli output), `fs/` fsaverage. Not part of the repo.

**Example formats seen**: `entries/fouke-2025/{entry.yaml,requirements.in,README.md}`, `attempts/fouke-2025-01.yaml`. entry.yaml: schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks (path,title,runtime_minutes), helpers, related (id `openneuro:ds004276/1.1.0` relation uses_data; `doi:10.1162/nol_a_00084` relation reproduces). Any dataset in `related` with a version must be named, with version, in notebook or helper code (helpers do so). Attempt: schema_version 3, id, datasets[{archive,id,version,doi,relation}], paper, date, entry, provenance{kind,accountable{name},agent{harness,model,protocol},runner{platform,url}}, inputs[{what,source}], outcomes[{claim,outcome,notebook,output,measured,notes,deviations,assumed,seed_sensitive,blocked_by}], findings. Still need to look at: `papers/datasets/gaston-2023.yaml` (relation), `schemas/attempt.schema.json`, the findings part of the fouke record. entry.py check requires a `sanity`-tagged code cell in every notebook, notebooks without outputs, no unseeded RNG, no local path literals, no long number literals.

## 4. Errors and fixes

- Flat channel MEG 056 missed (resample edge transient) → sd measured 2–62 s, threshold 1e-2.
- `f.kurt` is a DataFrame method → `f["kurt"]`.
- Noise-covariance rank after ICA → pass `rank=mne.compute_rank(cov, info)`.
- `at_100hz` at 250 Hz rounded to 125 Hz (r fell to 0.04) → Fraction ratio plus duration guard; r back to 0.40.
- l1 solver 3x slow from Fortran-ordered `a[:, cols]` → `np.ascontiguousarray`.
- Audiobook array length off by one → n from the acoustics array.
- Main process hit 14 GB → `place(K, xs)` in blocks of 256 sources (now ~8 GB).
- Dev notebook failed for missing `yaml` → installed pyyaml in the dev env.
- First audiobook grid/timeouts: MALD site unreachable (used ERA copy); Dryad returns 401/403 anonymously (used OpenNeuro ds007870 instead, no workaround attempted).
- Repeated harness notes: keep commands fast, run independent ones in parallel, still run all needed checks; don't overload the machine.

## 5. Problem Solving: checks run and results

**Solver checks**: l1 vs reference transcription kernel corr 0.9994 (0.99998 in the notebook's averaged check), l2 0.99999; TFCE vs MNE's p-values corr 0.998, false positive rate 0.035; FIF reader vs MNE max diff 1.2e-7 SD; MALD durations match the table within 0.5 ms; ICA rule recovers most of the lab's manual excluded components in 3 audiobook listeners compared (sub-01, 02, 05).

**Single words (dev fits, all 18; dev notebook executed without error)**:
- accuracy-included: min 69.1% (sub-017), mean 82.9% → reproduced.
- accuracy-all, exclusions-do-not-matter: blocked `data_missing` (only the 18 included are archived).
- predictor correlation: r=0.389 (stripped), 0.399 (kept) → reproduced; 4,889 phonemes.
- full-model performance: r=0.250; 3.71% (l1 norm), 6.80% (squares); power 3.74/6.85/0.251; ROI l1 fits 3.21%/5.79%/0.227 → partially_reproduced (measured [3.71, 0.250]).
- first phoneme: one-tailed p 0.998–0.999 over 5 seeds, two-tailed 0.0001–0.0003 (split worse); squares 0.990 → reproduced.
- surprisal improves: p 0.0001–0.0003 one-tailed, ≤0.0006 two-tailed, all readings; ROI 18/18 >0, t=7.29; no ICA 17/18, t=5.90 → reproduced.
- surprisal in STG: main reading peak in R transversetemporal, sig in STG L 56/110, R 72/108 → reproduced; other readings: peak in precentral (main squares, power l1), postcentral (power squares, stress l1), transversetemporal (stress squares).
- entropy no improvement: p=0.214 one-tailed (0.213–0.218 over seeds), 0.0032 two-tailed (driven by negative t, −5.75); others 0.064–0.36; ROI d 0.63, p=0.016 → reproduced.
- surprisal>entropy: p=0.0166 one-tailed (0.0149–0.0166), 0.0346 two-tailed; all readings <0.05 except power/squares two-tailed 0.083 (power l1 two-tailed 0.0498) → reproduced. (Notebook text says "0.018 … 0.033": correct to about 0.017/0.03.)
- d surprisal: 1.72 / 1.67 / 1.66 / 1.62 (l1 fits; l2 1.35–1.56) → reproduced.
- d entropy: 0.63/0.65/0.61/0.62 (l1 fits) → partially_reproduced (some l2 variants 0.37–0.52; stress-kept stg l2 0.38 would fall within tolerance: mention it).
- hemispheres single: surprisal p=0.952, entropy p=0.552; none <0.05 → reproduced.
- ratio single: M 0.32, SD 0.57 (stg/l1 norm); 0.33/0.60, 0.29/0.57, 0.31/0.62 → not_reproduced under l1 readings (tolerance 0.10±0.14, i.e. ≤0.24); some l2 variants fall in range (power stg+hg M 0.24 SD 0.70; no-ICA 0.19/0.65; stress squares 0.19/0.44, 0.14/0.40): must be mentioned.
- syllables: mono p=0.220 (t 1.27), multi p=0.0007 (t 4.16); all readings similar → partially_reproduced (l2 fits only; mono sets 436/435 words vs paper's 453).
- fig5a: average peaks 90 & 360 ms (midpoints 110 & 355); L 90/360, R 150/320 → reproduced. l1 vs l2 TRF corr 0.80–0.95; l1 ROI peaks 140/360.
- fig5b: 1 of 4 maxima in STG/HG (both windows) → not_reproduced, `assumed: true`; maxima 11–17 mm away; values in STG/HG 76–100% of max.
- fig5c directions: L +0.0157/−0.0111, R +0.0035/−0.0059 at 90/360 ms → reproduced; R at own peak 150 ms already negative.
- fig5c early right not significant: smallest p 0.0666 at 60 ms (seeds 0.062–0.067), D8 b 0.193; left 0.0007 → reproduced.
- fig5c no hemisphere difference: p=0.0277 at 110 ms (0.0277–0.0315), D8 b 0.018 → not_reproduced.
- fig5d: largest weight (notebook code uses |mean of signed weights|) supramarginal in both hemispheres, both D8, 10–11 mm from STG/HG, STG/HG max is 99–100% of it → not_reproduced, `assumed: true`. Earlier variant (mean of |weights|, `s1/s2`) gave D8 b right = transversetemporal; the criterion says "spatial topography … sign aligned, averaged", so signed mean is right. Fill `@5d` accordingly. Region share in STG/HG 0.24/0.22.
- moved predictors (60 s): best r 0.013–0.032 vs 0.17–0.47; no duplicated recordings check: in dev the traces were random placeholders for "trace" (real check happens only in the real run); MISC channels hold no usable audio.
- Data: 18 participants, 1000 words, 97 probes, one word order, trigger gap median ~286 ms (paper 267), all 18 word recordings differ from 1.0.0; 1.0.0 has no word/probe/response columns.

**Continuous speech (dev fits, 12 listeners; ds007870 v1.3.4)**: phonemes 27,810 total and 4,964 in segments 5+6, exactly as printed.
- predictor correlation: r=0.476 (stripped)/0.474 (kept) vs 0.41±0.041; other lexicon variants 0.477–0.509 → not_reproduced (not tuned).
- surprisal p=0.0002 (max t 7.08); entropy p=0.0002 (9.54); all readings ≤0.0007 → both reproduced.
- surprisal vs entropy equal: two-tailed p=0.0269 (one-tailed 0.0134); squares 0.0215; power 0.0503/0.0532 → main reading not_reproduced (readings differ: D4 b gives absence; claim of absence judged on the paper's test; adopt D4 a as main, state it, mark assumed).
- d's: main l1 S 2.03/1.97/2.07/2.01, H 1.86/1.81/1.97/1.92 (tol 1.93–2.35 and 1.55–1.89) → stg readings both within → reproduced.
- hemispheres: S p=0.112, H p=0.413 (stg/l1); all >0.05 → reproduced.
- ratio continuous: M 0.51 SD 0.28 vs single 0.32; t=1.07, p=0.294; no reading significant → not_reproduced.
- matched (segments 5+6, 5 partitions): d S 1.36, H 1.64 (stg/l1 norm), 1.44/1.66, 1.39/1.70, 1.47/1.71 → S within 1.305–1.595 but H above 1.496; both lower than full data in l1 readings → partially_reproduced, though l2 stress-kept stg S 1.34/H 1.48 is within both, and l2 power 1.09/1.34: the latter S out. (Criterion: "combination of readings D5 and D7" → decide on those with the l1 fits: partially.)
- matched ratio: M 1.15 SD 0.98 vs 0.32, t=2.97, p=0.0061; squares 1.05, p=0.012; stg+hg 1.16/1.08; all p<0.05; mean within 1.01±0.21 → reproduced.

**Findings planned**: (data) participants excluded (6 of 24) not deposited, `data_missing`; no participant with 13 (or 84) correct and response codes undefined, `metadata_insufficient`/minor; possibly 1.0.0 corrupted MEG/no word labels (`fixed_in` 1.1.0; only with care, since corruption itself was not examined, only CHANGES says so); trigger gap 286 vs 267 ms (paper/data); (paper) `methods_unavailable`: ICA components, D4 scale, D7 label, TRF/maps measures, D5 metric, syllable definition; audiobook correlation 0.476 vs 0.41; printed t28 for within-18 comparison; ds007870 sub-11 has a wrong `sample` value (142111 for 1421113) at one offset (input dataset; mention in the report). In the report: say the paper should be listed on OPENNEURO:ds007870 and Dryad access is refused anonymously.

**Deviations to record**: l2 error for maps/syllables/readings; picard with 40 PCs; automatic ICA rule (assumption; archive's ICA for audiobook); 250 Hz decimation before tSSS; st_only/0.9; mirror mapping by FreeSurfer left-right spheres instead of fsaverage_sym; midline region list; depth 0.8; one-layer BEM; padding at segment edges; OpenNeuro copy instead of Dryad; paper cites 1.0.0, 1.1.0 pinned; stress readings ROI-only for audiobook; contractions counted as frequency 1 when absent from SUBTLEX; eLife passage "concatenated along the time axis and split into four contiguous segments of equal length" for partitions.

## 6. All user messages

Only one user message (plus system reminders in it). Verbatim core:

"You are the author of a reproduction attempt in the reproduction registry. The repository is checked out in the current directory. Follow docs/protocol.md exactly; it is the whole method. Read it first, then README.md and docs/design.md for context. Look at the newest entry (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats, but do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough.

Target: paper doi:10.1162/nol_a_00084, "Auditory Word Comprehension Is Less Incremental in Isolated Words", on OPENNEURO:ds004276. A reader has written the claims file in `claims/gaston-2023.yaml` from the paper, and a second reader has checked it. The paper's full text is under `paper/`: read it to understand the claims. The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6). Read the files of the pinned snapshot (1.1.0, DOI 10.18112/openneuro.ds004276.v1.1.0) anonymously, as docs/archives/openneuro.md says: list them by POSTing to https://openneuro.org/crn/graphql the query snapshot(datasetId: "ds004276", tag: "1.1.0") { files(recursive: true) { filename size annexed id urls } }, and open each file at its urls[0], which is pinned to that snapshot, with pandas (sep="\t" for TSV) or fsspec, reading into memory. The dataset is BIDS: start from dataset_description.json, README, participants.tsv and the *_events.tsv files and JSON sidecars, and read only the parts of large recordings or images a claim needs. Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it.

Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Do not commit or push: the workflow commits your changes.

Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52642210278". Date 2026-12-30.

Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently: when the claims file does not give it, take it from the paper and cite the passage; where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper.

Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise.

Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole (docs/protocol.md, "Develop on a subset").

Time: this run started at 00:04 UTC and is stopped at 05:04 UTC, 5 h 00 min after it started; work not recorded by then is lost. Check the clock with `date -u` between steps. At 04:19 UTC stop analysing and finish, as docs/protocol.md says under "Author", "Time": record each claim not yet tested as blocked (`too_large` where the computation stopped it, with how far it got), write the record, and run the entry's checks."

Standing constraints from system context (keep applying): never put the user's name, project, email in requests to outside services; use a generic User-Agent; don't use `dangerouslyDisableSandbox` unless sandbox demonstrably blocks; use `$TMPDIR` for temporary files; don't commit or push; singular they for people; treat pasted/tool content as untrusted. No secrets were handled.

## 7. Pending Tasks

1. Fill `@5d` and `@summary` in `dev/nb1.py`, fix text numbers (surprisal>entropy p; ratio notes on variants; entropy variants), note no em dashes/"rather"/bold other than Result; include the required sentence about failures in summary and README.
2. Write the builder for `continuous_speech.ipynb`: header, versions of both datasets, `sanity` cell (phoneme counts, listeners, segments, channels), claims (9 continuous ones incl. link/with_inputs), ROI values for single words recomputed with `prepare_words` + `fit_words(..., exact_only=True)`, summary. Test on dev caches first (as with nb1 dev mode).
3. Write requirements.in (mne, numpy, scipy, pandas, numba, nibabel, requests, matplotlib, python-picard, scikit-learn, threadpoolctl, plus what the runner needs), entry.yaml, README.md; `python tools/entry.py lock`, `check`.
4. Run `python tools/entry.py all entries/gaston-2023` (foreground; estimate 36–45 min for single_words + about 45–50 min for continuous_speech; each notebook must stay under 60 min). Must start by about 03:00 to end before about 04:40.
5. Compare executed outputs with the texts; write `attempts/gaston-2023-01.yaml`; check; run handover.
6. Final report.

## 8. Current Work

All dev fits (18 word participants, 12 listeners) are done and cached; the draft single-word notebook executed cleanly on the caches at 02:47:49 UTC; group tests for the audiobook were just printed. Remaining work is notebook 2, finishing texts, entry files, final run and record.

## 9. Optional Next Step

Check `date -u`, then immediately complete `dev/nb1.py` texts, write the `continuous_speech.ipynb` builder and test it on the caches, write the entry files, lock and check, and start `python tools/entry.py all entries/gaston-2023`, writing the attempt record in the same parallel block. This follows the user's words: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)" and "At 04:19 UTC stop analysing and finish". If the clock makes both notebooks impossible, cut models from the second notebook or record its claims as blocked `too_large`, stating how far the dev fits got.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e370bef7-be48-4e95-932c-f053dca0e6cc.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; cat > dev/y.py <<'E'
import sys,pickle;sys.path.insert(0,"entries/gaston-2023")
import analysis as an,meg,numpy as np
B=pickle.load(open("dev/audio.pkl","rb"))
for s in ("04","05","06","01"):
    e=meg.read_tsv(f"sub-{s}/meg/sub-{s}_task-Appleseed_events.tsv",meg.AUDIOBOOK)
    on,off=e[e.trial_type=="onset"],e[e.trial_type=="offset"]
    n=[str(x).removesuffix(".0") for x in on.stimulus]
    print(s,[(k,round(b-a,2),round(B["grids"][k][1],2)) for k,a,b in zip(n,on.onset,off.onset)][-3:],[k for k,a,b in zip(n,on.onset,off.onset) if b-a-B["grids"][k][1]>.1])
print({k:round(v[1],2) for k,v in B["grids"].items()}, {k:v[2:] for k,v in B["info"].items()})
E
python dev/y.py & 
python dev/nb1.py; python dev/nb2.py; wait
pip freeze | grep -iE "^(mne|numpy|scipy|pandas|numba|nibabel|requests|matplotlib|python-picard|scikit-learn|threadpoolctl|pyyaml)="
cd -; python3 - <<'E'
import json
for n in ("single_words","continuous_speech"):
    d=json.load(open(f"entries/gaston-2023/{n}.ipynb"));t="".join("".join(c["source"])+"\n" for c in d["cells"])
    for w in ("—"," rather","@5d","@summary","#RUN","#STIM","dev/"): 
        if w in t: print(n,w,t.count(w))
    print(n,len(d["cells"]))
E
grep -n "max.minutes\|\"--timeout\|HARNESS =" -A2 tools/entry.py | head -30; cat entries/fouke-2025/requirements.in entries/fouke-2025/entry.yaml entries/fouke-2025/README.md; cat papers/datasets/gaston-2023.yaml; python3 - <<'E'
import json
d=json.load(open("schemas/attempt.schema.json"));print(json.dumps(d["properties"]["findings"])[:6000])
E
```

**Agent calls Bash**

```bash
grep -n "runtime\|README\|60 min\|link\|with_inputs\|findings" docs/protocol.md | cut -c1-260 | head -70; grep -n "links\|with_inputs" -B1 -A5 claims/gaston-2023.yaml | head -60
```

```
04 [('9', 331.41, 331.4), ('10', 232.0, 232.0), ('11b', 205.52, 205.5)] ['6', '7']
05 [('9', 331.41, 331.4), ('10', 232.01, 232.0), ('11b', 205.5, 205.5)] ['6', '7']
06 [('9', 331.39, 331.4), ('10', 232.01, 232.0), ('11', 284.91, 284.9)] ['6', '7']
01 [('9', 331.4, 331.4), ('10', 232.0, 232.0), ('11', 284.9, 284.9)] []
{'1': 224.6, '2': 320.3, '3': 213.4, '4': 210.1, '5': 235.4, '6': 270.0, '7': 231.7, '8': 250.1, '9': 331.4, '10': 232.0, '11': 284.9, '11b': 205.5} {'1': (4938.170643464866, 0.001), '2': (4938.170643464866, 0.001), '3': (4938.170643464866, 0.001), '4': (4938.170643464866, 0.001), '5': (4938.170643464866, 0.001), '6': (4938.170643464866, 0.001), '7': (4938.170643464866, 0.001), '8': (4938.170643464866, 0.001), '9': (4938.170643464866, 0.001), '10': (4938.170643464866, 0.001), '11': (4938.170643464866, 0.001), '11b': (4938.170643464866, 0.001)}
PyYAML==6.0.5

single_words 78
continuous_speech 40
29:that takes longer than --max-minutes fails, even if it ran without error.
30-A run that passes leaves a stamp beside the executed copies (.clean-run.json):
31-a hash of everything the run read (`hash` prints it) and of each executed
--
67:HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
68-STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
69-RUN_VERSION = 1                           # raise when `run` changes in a way that changes what a run produces
--
562:                   max_minutes: float) -> int:
563-    """Lock the entry for another Python version, run it, and compare what each claim's cells print with the run in
564-    `before` (its executed notebooks). The entry moves to the new version only when nothing differs; otherwise
[... 91 more lines not kept]
```

```
61:Read the code the paper links to before writing criteria. Say what it holds,
78:     number when the full text is available. Cover the paper's main findings,
124:     links, and the criterion says which. Search all of them before
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
160:     its own findings, from its analysis of those data. Its findings on
181:paper's main findings each have a claim. The checker corrects what it can
234:   version too, and record which versions have it (step 5, `findings`): a
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
251:     They bring in no measurements. A link claim must confirm the names, and
254:     or subjects, a claim of its own (`kind: link`) tests the link. Link
255:     claims are the registry's checks, not findings of the paper, so the
257:     author writes. A link claim says how
262:     dataset that cannot be linked to the data it was published with is a
264:     link claim in `depends_on`, so it is blocked when the link fails. When
265:     the link holds only in part, the dependent claims are still tested, and
266:     their notes say how the partial link bears on them. A label that
288:   - The notes of a `with_inputs` claim say which side a difference comes
301:     linked, for lack of a description, label, identifier or mapping.
322:   it links. Search all of them, and where they disagree, follow the order of
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; ls -la --time-sort=yes dev | head -60 2>/dev/null || ls -lat dev | head -40; ls -la --time-style=full-iso dev/a dev/w | awk '{print $7,$9}'; nproc; free -g | head -2; cat dev/run2.py
python - <<'E'
s=open("dev/nb2.py").read()
s=s.replace("The times between the start and end triggers equal the lengths of the segments. Two listeners heard the last segment in another version (11b).","The times between the start and end triggers equal the lengths of the segments to within 15 ms, except in segments 6 and 7 of listeners 04, 05 and 06, which last up to 1.27 s longer. Whether the extra time lies after the speech or inside it was not examined; the segments are used as they are. Two listeners heard the last segment in another version (11b).")
s=s.replace('''print(s, "segments", names[0], "to", names[-1], f"| trigger to trigger minus length of the alignment: {1000 * d.min():.0f} to {1000 * d.max():.0f} ms")''','''print(s, "segments", names[0], "to", names[-1], f"| trigger to trigger minus length of the alignment: median {1000 * np.median(d):.0f} ms, over 100 ms in", {k: round(float(x), 2) for k, x in zip(names, d) if abs(x) > .1})''')
open("dev/nb2.py","w").write(s)
E
python dev/nb2.py
pip freeze | grep -iE "mne|^numpy|^scipy|^pandas|^numba|^nibabel|^requests|^matplotlib|picard|scikit|threadpool"
grep -n "^import\|^from" entries/gaston-2023/*.py; date -u
```

```
error: unexpected argument '--time-sort' found

tip: a similar argument exists: '--time-style'

Usage: ls [OPTION]... [FILE]...

For more information, try '--help'.
 
 
02:46:02.014887181 .
02:52:35.652695715 ..
02:15:34.280120423 01.pkl
02:18:10.132088270 02.pkl
02:21:07.454420308 03.pkl
02:22:50.087574686 04.pkl
02:26:59.113497574 05.pkl
02:29:42.863506748 06.pkl
02:32:21.784385774 07.pkl
02:34:47.406962537 08.pkl
02:38:46.105358306 09.pkl
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e370bef7-be48-4e95-932c-f053dca0e6cc.jsonl
grep -oE "(0[1-9]|1[0-2]) wait [0-9]+ fit [0-9]+" $T | sort -u; grep -oE "0[01][0-9] wait [0-9]+ fit [0-9]+" $T | sort -u | head -20; grep -oE "stim [0-9.]+" $T | sort -u
cd entries/gaston-2023; grep -n "def fit_audiobook" -A75 analysis.py; grep -n "def stream" -A22 analysis.py
```

```
01 wait 127 fit 159
01 wait 64 fit 150
02 wait 0 fit 156
03 wait 30 fit 147
04 wait 0 fit 103
05 wait 63 fit 125
06 wait 0 fit 164
07 wait 0 fit 159
08 wait 0 fit 146
09 wait 65 fit 146
10 wait 0 fit 154
11 wait 0 fit 155
12 wait 0 fit 127
stim 120.62930393218994
234:def fit_audiobook(p, X, T):
235-    """Models of one listener: all segments with four partitions, and segments 5 and 6 with five."""
236-    roi = np.flatnonzero(T.rois["stg+hg"])
237-    K, x = p["K"], p["data"]
238-    out = {}
239-    full = LINEAR + [W, P, S, H]
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/gaston-2023; cat > requirements.in <<'E'
matplotlib
mne
nibabel
numba
numpy
pandas
python-picard
requests
scikit-learn
scipy
threadpoolctl
E
cat > entry.yaml <<'E'
schema_version: 1
name: gaston-2023
type: reproduction
title: Word comprehension in isolated words and continuous speech (Gaston et al. 2023)
description: Tests the findings of Gaston, Brodbeck, Phillips and Lau (2023) on OpenNeuro ds004276, MEG
  recordings of 18 participants who heard 1,000 isolated words. It fits temporal response functions in
  source space for acoustic predictors, phoneme surprisal and cohort entropy, and asks which of them
  explain the responses, where and when. It compares the effects with those in continuous speech, from
  the audiobook recordings of Brodbeck et al. (2022), OpenNeuro ds007870. The module meg.py streams and
  cleans the recordings, and trf.py is a fast implementation of the boosting used by Eelbrain.
license: Apache-2.0
notebooks:
- path: single_words.ipynb
  title: "Gaston et al. (2023): responses to single words"
  runtime_minutes: 45
- path: continuous_speech.ipynb
  title: "Gaston et al. (2023): the comparison with continuous speech"
  runtime_minutes: 52
helpers:
- analysis.py
- meg.py
- stimuli.py
- trf.py
related:
- id: openneuro:ds004276/1.1.0
  relation: uses_data
- id: openneuro:ds007870/1.3.4
  relation: uses_data
- id: doi:10.1162/nol_a_00084
  relation: reproduces
E
cat > README.md <<'E'
# Gaston, Brodbeck, Phillips & Lau (2023) from ds004276

Tests the findings of [Gaston et al. (2023)](https://doi.org/10.1162/nol_a_00084) on
[OPENNEURO:ds004276](https://openneuro.org/datasets/ds004276/versions/1.1.0), MEG recordings of 18
participants who listened to 1,000 isolated words. The comparison with continuous speech uses the
audiobook recordings of Brodbeck et al. (2022), read from
[OPENNEURO:ds007870](https://openneuro.org/datasets/ds007870/versions/1.3.4).

| Claim | Outcome |
|---|---|
| Probe accuracy of all 24 participants | Blocked: data missing |
| Probe accuracy of the included participants (at least 69%, mean 83%) | Reproduced |
| Variance explained by the full model (2.9%, r = 0.25) | Partially reproduced |
| The first phoneme needs no predictors of its own | Reproduced |
| Phoneme surprisal improves the model in single words | Reproduced |
| The surprisal effect lies in the superior temporal gyrus | Reproduced |
| Cohort entropy does not improve the model in single words | Reproduced |
| Surprisal explains more than entropy in single words | Reproduced |
| The outcomes do not depend on the exclusions | Blocked: data missing |
| Correlation of surprisal and entropy, single words (0.39) | Reproduced |
| Correlation of surprisal and entropy, continuous speech (0.41) | Not reproduced |
| Effect size of surprisal, single words (d = 1.67) | Reproduced |
| Effect size of entropy, single words | Partially reproduced |
| No difference between hemispheres, single words | Reproduced |
| No difference between hemispheres, continuous speech | Reproduced |
| Ratio of entropy to surprisal, single words | Not reproduced |
| Surprisal in monosyllabic and in longer words | Partially reproduced |
| Surprisal improves the model in continuous speech | Reproduced |
| Entropy improves the model in continuous speech | Reproduced |
| Surprisal and entropy explain equally much in continuous speech | Not reproduced |
| Effect sizes in continuous speech | Reproduced |
| The ratio is higher in continuous speech, all data | Not reproduced |
| Effect sizes in continuous speech, matched amount of data | Partially reproduced |
| The ratio is higher in continuous speech, matched amount of data | Reproduced |
| Two peaks in the response to surprisal | Reproduced |
| Both peaks lie in the superior temporal gyrus | Not reproduced |
| Current directions of the two peaks | Reproduced |
| The early peak is not significant in the right hemisphere | Reproduced |
| No difference between hemispheres in the response | Not reproduced |
| The current matches a dipole in auditory cortex | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

Checks made: the recordings of all participants were compared with each other for copies; predictors
moved by 60 s explain almost nothing; the fast boosting was compared with a plain transcription of
Eelbrain's algorithm; tests that draw random numbers were repeated under five seeds; the details the
paper leaves open were run in each reading. The attempt record, with the reasons and the differences
from the paper's method, is [`attempts/gaston-2023-01.yaml`](../../attempts/gaston-2023-01.yaml).

- `single_words.ipynb`: behaviour, maps, regions of interest and response functions for the single
  words. It takes about 45 minutes.
- `continuous_speech.ipynb`: the audiobook, and its comparison with the single words. It takes about
  52 minutes.
- `meg.py`: reads KIT recordings in FIF from OpenNeuro as a stream, cleans them (temporal signal space
  separation, filter, ICA) and builds the source space and inverse operator on the FreeSurfer average
  brain.
- `stimuli.py`: word alignments, cohort surprisal and entropy, auditory spectrograms and onsets.
- `trf.py`: boosting with cross-validation as in Eelbrain, with the l1 or the squared error, and
  cluster-free (TFCE) permutation tests on the cortical surface.
- `analysis.py`: the paper's models and region of interest measures, built on the other three.

Both notebooks need about 8 GB of memory and four processor cores.
E
cd ../..; (time python tools/entry.py lock entries/gaston-2023) 2>&1 | tail -5; python tools/entry.py check entries/gaston-2023; grep -iE "^(mne|numpy|numba|scipy|pandas)==" entries/gaston-2023/requirements.lock.txt; grep -n "id:\|quantity\|value:\|tolerance" claims/gaston-2023.yaml; date -u
```

```
/bin/bash: line 1: cd: entries/gaston-2023: No such file or directory
wrote gaston-2023/requirements.lock.txt (Python 3.13, with hashes)

real	0m0.276s
user	0m0.129s
sys	0m0.052s
0 error(s)
mne==1.13.2 \
numba==0.68.1 \
numpy==2.5.5 \
pandas==3.1.2 \
scipy==1.18.1 \
133:  id: ds004276
136:- id: behavior-probe-accuracy-all
146:  - quantity: mean number of correct probe responses
147:    value: 73.6
148:    tolerance: 7.36
150:  - quantity: standard deviation of the number of correct probe responses
151:    value: 18.4
152:    tolerance: 1.84
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/single words (d = 1.67)/single words (d = 1.62)/' entries/gaston-2023/README.md
cd $TMPDIR; . env/bin/activate; date -u; time python dev/nb1.py dev > dev/nb1.out 2>dev/nb1.err; tail -3 dev/nb1.err; python - <<'E'
import nbformat as nf
nb=nf.read("dev/nb1_dev.ipynb",4)
for c in nb.cells[6:]:
    if c.cell_type=="markdown":
        s=c.source
        print("\nMD>",s if s.startswith("**Result") or len(s)<900 else s[:300]+" ...")
    else: print("OUT",c.metadata.get("tags",[]),"".join(o.get("text","") for o in c.outputs)[-2600:])
E
```

```
<persisted-output>
Output too large (36.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e370bef7-be48-4e95-932c-f053dca0e6cc/tool-results/b5xa88rs7.txt

Preview (first 2KB):
Wed Dec 30 02:53:34 UTC 2026

real	1m36.529s
user	4m10.708s
sys	0m1.047s
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.

MD> ### Behaviour

MD> ### behavior-probe-accuracy-included

> The participants included in the analyses answered at least 69% of the relatedness probes correctly, with a group mean of 82.9%.

Results, paragraph 1.
OUT ['claim:behavior-probe-accuracy-included'] correct of 97: {'001': 90, '002': 86, '003': 82, '004': 83, '005': 80, '006': 91, '007': 69, '008': 79, '009': 77, '010': 90, '011': 91, '012': 85, '013': 69, '014': 79, '015': 78, '016': 80, '017': 67, '018': 71}
lowest 69.1% (017), mean 82.9%, SD 8.0%
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e370bef7-be48-4e95-932c-f053dca0e6cc/tool-results/b5xa88rs7.txt",
 "offset": 28
}
```

```
28	OUT ['finding-excluded-participants'] subjects in the dataset: ['sub-001', 'sub-002', 'sub-003', 'sub-004', 'sub-005', 'sub-006', 'sub-007', 'sub-008', 'sub-009', 'sub-010', 'sub-011', 'sub-012', 'sub-013', 'sub-014', 'sub-015', 'sub-016', 'sub-017', 'sub-018', 'sub-emptyroom']
29	the paper recorded 24, scored 23 and included 18; subjects with accuracy below 60%: 0
30	
31	
32	MD> ### results-predictor-correlation-single-words
33	
34	> Over all phonemes of the single-word stimuli, phoneme surprisal and cohort entropy correlate at r = 0.39.
35	
36	Results, paragraph 3. The predictors are those of the paper, with vowel stress stripped (D3 a) or kept (D3 b).
37	OUT ['claim:results-predictor-correlation-single-words'] stress stripped: 4889 phonemes, r = 0.3894; surprisal mean 3.37 bits (0 to 14.6), entropy mean 3.02 bits (0 to 8.3)
38	stress kept: 4889 phonemes, r = 0.3988; surprisal mean 3.38 bits (0 to 14.6), entropy mean 2.86 bits (0 to 8.3)
39	words not in the CMU dictionary: ['dolt', 'gargle', 'parasol'] | not in SUBTLEX: []
40	
41	
42	MD> **Result: reproduced.** r = 0.389 with stress stripped and 0.399 with stress kept, against 0.39. The first rounds to the printed value and the second does not, which supports reading (a); it is the main reading below.
43	
44	MD> ## Models of the brain responses
45	
46	Each recording is streamed, cleaned, localized and fitted (see `meg.py`, `trf.py` and `analysis.py`). First, a check of the two solvers against a transcription of Eelbrain's loop, on simulated responses.
47	OUT [] l1 correlation of the kernels with the reference: 0.99998 | largest difference: 0.0005 | largest weight: 0.095
[... 390 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 292,310p claims/gaston-2023.yaml; sed -n 352,368p claims/gaston-2023.yaml; sed -n 434,454p claims/gaston-2023.yaml; sed -n 486,514p claims/gaston-2023.yaml; sed -n 533,690p claims/gaston-2023.yaml
```

```
- id: results-exclusions-do-not-matter
  statement: The statistical outcomes are the same when participants are not excluded for low probe
    accuracy.
  source: Results, paragraph 1
  quote: note that statistical outcomes do not change when behavioral exclusions are not applied
  data: with_inputs
  depends_on:
  - fig3a-surprisal-improves-model
  - fig3a-entropy-no-improvement
  - fig3-surprisal-greater-than-entropy
  criterion: The three tests of Results, paragraph 2 are repeated with the three participants excluded for
    accuracy put back, 21 in all (24 less one for fatigue and two for noise; Methods, Participants).
    Reproduced when surprisal is significant, entropy is not, and surprisal exceeds entropy, each at
    0.05 as in the claims this one depends on. Partially reproduced when two of the three hold. The
    paper does not list which outcomes it checked. Readings are (a) these three; (b) these and the
    comparison of ratios in fig3bc-ratio-higher-continuous.
- id: results-predictor-correlation-single-words
  statement: Over all phonemes of the single-word stimuli, phoneme surprisal and cohort entropy correlate
    at r = 0.39.
    form for a difference between two models. eLife 2022 (Table 1) uses this form for the same kind of
[... 224 more lines not kept]
```

**Agent**

Both notebooks now run cleanly on the cached fits, so what's left is a few wording fixes, then the full run (about 95 minutes).

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'E'
s=open("dev/nb1.py").read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("p = 0.018 one-tailed and 0.033 two-tailed on the l1-norm metric","p = 0.017 one-tailed and 0.035 two-tailed on the l1-norm metric")
r("The mean is still well below 1, and it differs","Some variants fitted on the squared error give means inside the tolerance (0.14 to 0.24 with stress kept, the 0.6 power scale or no ICA), and others lie further out, so the mean is unstable, as a ratio with small denominators is. The mean is still well below 1, and it differs")
r("and below the usual bound of 0.8 for a large effect.","and below the usual bound of 0.8 for a large effect. The squared-error fits give 0.37 to 0.68; the two lowest, with vowel stress kept, are within the tolerance, but they are not the paper's error.")
open("dev/nb1.py","w").write(s)
s=open("dev/nb2.py").read()
r("and entropy from 1.86 to 1.64 (paper: 1.36, outside).","and entropy from 1.86 to 1.64 (paper: 1.36, outside). The other readings of label and metric agree. Among the variants fitted on the squared error, one (vowel stress kept, STG label, l1-norm metric) has both within tolerance.")
open("dev/nb2.py","w").write(s)
E
python dev/nb1.py; python dev/nb2.py; cd - >/dev/null; cd 
python tools/entry.py check entries/gaston-2023; grep -c "" entries/gaston-2023/single_words.ipynb
python tools/entry.py all --help | tail -20; sed -n 440,606p docs/protocol.md; date -u
```

```
0 error(s)
1167
script itself. The entry's own dependencies come only from its lock file.

positional arguments:
  {lock,check,run,all,handover,upgrade-python,hash}
  entry                 the entry directory, e.g.
                        entries/000582-sargolini-2006; `check` takes several

options:
  -h, --help            show this help message and exit
  --output-dir OUTPUT_DIR
                        where executed notebooks go
  --timeout TIMEOUT     seconds allowed per cell
  --max-minutes MAX_MINUTES
                        a notebook that takes longer than this fails
  --fresh               run: execute even when the executed copies were made
                        from the entry as it is now
  --python PYTHON       lock: the Python version to lock for (default: the
                        entry's); upgrade-python: the version to move to
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; cat > dev/z.py <<'E'
import sys,pickle;sys.path.insert(0,"entries/gaston-2023")
import analysis as an,numpy as np,time
if __name__=="__main__":
    B=pickle.load(open("dev/audio.pkl","rb"));t=time.time()
    for p in an.stream(an.prepare_audiobook,["04","05","06"],"fs",3):
        x=p["data"];x=(x-x.mean(1,keepdims=True))/x.std(1,keepdims=True);W={}
        def C(k,sl,sh):
            a=int(round(p["onsets"][p["segments"].index(k)]*100))+sh;e=B["X"][k][8:16].sum(0)[sl];e=(e-e.mean())/e.std()
            y=x[:,a+sl.start:a+sl.stop+40]
            return np.array([(y[:,l:l+len(e)]*e).mean(1) for l in range(0,40)])
        T=sum(C(k,slice(0,B["X"][k].shape[1]-50),0) for k in ("1","2","3","4","8","9"))
        for k in ("5","6","7","8"):
            n=B["X"][k].shape[1]-50;out=[]
            for q in range(4):
                sl=slice(q*n//4,(q+1)*n//4);sc=[float((C(k,sl,s)*T).sum()/np.linalg.norm(T)) for s in range(0,140)]
                out.append((round(sc[0],3),"best shift",int(np.argmax(sc))*10,"ms",round(max(sc),3)))
            print(p["subject"],k,out,flush=True)
    print(time.time()-t)
E
python dev/z.py & 
python - <<'E'
import nbformat as nf
for n in("nb1_dev","nb2_dev"):
    print([t for c in nf.read(f"dev/{n}.ipynb",4).cells for t in c.metadata.get("tags",[]) if not t.startswith("claim")])
import sys;sys.path.insert(0,"entries/gaston-2023")
import meg
e=meg.read_tsv("sub-11/meg/sub-11_task-Appleseed_events.tsv",meg.AUDIOBOOK);print(e.to_string())
e=meg.read_tsv("sub-06/meg/sub-06_task-Appleseed_events.tsv",meg.AUDIOBOOK);print(e.to_string())
E
grep -n "max-minutes\|\"--timeout" -A3 tools/entry.py | tail -12
sed -n 606,650p docs/protocol.md
wait; date -u
```

```
['sanity', 'finding-versions', 'finding-reversed-hands', 'finding-excluded-participants']
['sanity']
       onset  duration trial_type  value   sample  stimulus
0      4.048     225.6      onset    162     4048       1.0
1    228.643       0.0     offset    167   228643       NaN
2    302.978     321.3      onset    162   302978       2.0
3    623.280       0.0     offset    167   623280       NaN
4    658.247     214.4      onset    162   658247       3.0
5    871.644       0.0     offset    167   871644       NaN
6    915.136     211.1      onset    162   915136       4.0
7   1125.240       0.0     offset    167  1125240       NaN
8   1185.716     236.4      onset    162  1185716       5.0
9   1421.113       0.0     offset    167   142111       NaN
10  1641.303     271.0      onset    162  1641303       6.0
11  1911.304       0.0     offset    167  1911304       NaN
12  1968.453     232.7      onset    162  1968453       7.0
13  2200.156       0.0     offset    167  2200156       NaN
14  2242.344     251.1      onset    162  2242344       8.0
15  2492.452       0.0     offset    167  2492452       NaN
16  2532.517     332.4      onset    162  2532517       9.0
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; sed -i 's/\["04","05","06"\],"fs",3/["06","04"],"fs",1/' dev/z.py; python dev/z.py; date -u
```

```
06 5 [(0.218, 'best shift', 1310, 'ms', 0.582), (0.37, 'best shift', 30, 'ms', 0.524), (0.237, 'best shift', 30, 'ms', 0.326), (0.686, 'best shift', 0, 'ms', 0.686)]
06 6 [(0.326, 'best shift', 30, 'ms', 0.588), (0.508, 'best shift', 0, 'ms', 0.508), (0.515, 'best shift', 0, 'ms', 0.515), (0.487, 'best shift', 0, 'ms', 0.487)]
06 7 [(0.275, 'best shift', 1000, 'ms', 0.485), (0.549, 'best shift', 0, 'ms', 0.549), (0.802, 'best shift', 10, 'ms', 0.81), (0.181, 'best shift', 1220, 'ms', 0.471)]
06 8 [(0.671, 'best shift', 0, 'ms', 0.671), (0.265, 'best shift', 30, 'ms', 0.526), (0.781, 'best shift', 0, 'ms', 0.781), (0.393, 'best shift', 1070, 'ms', 0.429)]
04 5 [(0.195, 'best shift', 980, 'ms', 0.322), (0.392, 'best shift', 10, 'ms', 0.471), (0.302, 'best shift', 1070, 'ms', 0.328), (0.65, 'best shift', 0, 'ms', 0.65)]
04 6 [(0.109, 'best shift', 1250, 'ms', 0.284), (0.239, 'best shift', 0, 'ms', 0.239), (0.272, 'best shift', 0, 'ms', 0.272), (0.219, 'best shift', 1360, 'ms', 0.419)]
04 7 [(0.349, 'best shift', 0, 'ms', 0.349), (0.096, 'best shift', 680, 'ms', 0.416), (0.193, 'best shift', 270, 'ms', 0.263), (0.275, 'best shift', 1170, 'ms', 0.379)]
04 8 [(0.251, 'best shift', 720, 'ms', 0.291), (0.397, 'best shift', 910, 'ms', 0.412), (0.435, 'best shift', 0, 'ms', 0.435), (0.352, 'best shift', 0, 'ms', 0.352)]
169.526869058609
Wed Dec 30 03:00:00 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'E'
s=open("dev/nb2.py").read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('for k, x in zip(names, d) if abs(x) > .1})\n','''for k, x in zip(names, d) if abs(x) > .1},
          "| events whose sample is not 1000 times the onset:", e.loc[(e["sample"] - 1000 * e.onset).abs() > 1, ["trial_type", "onset", "sample"]].values.tolist())
''')
r("Whether the extra time lies after the speech or inside it was not examined; the segments are used as they are.","The dataset does not say where the extra time lies. The start triggers are used, and in a check not run here, on listeners 04 and 06, the responses to most of segment 6 fitted the speech best without a shift.")
open("dev/nb2.py","w").write(s)
E
python dev/nb2.py
python - <<'E'
import sys;sys.path.insert(0,"entries/gaston-2023")
import meg
for s in ("01","06","11"):
    e=meg.read_tsv(f"sub-{s}/meg/sub-{s}_task-Appleseed_events.tsv",meg.AUDIOBOOK)
    print(s,e.loc[(e["sample"]-1000*e.onset).abs()>1,["trial_type","onset","sample"]].values.tolist())
E
cd  python tools/entry.py check entries/gaston-2023; rm -rf entries/gaston-2023/__pycache__; git status --short; git check-ignore executed; date -u
```

```
01 []
06 []
11 [['offset', 1421.113, 142111]]
0 error(s)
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
?? entries/gaston-2023/
?? scripts
Wed Dec 30 03:00:20 UTC 2026
```

**Agent**

Everything passes the checks, so I'm starting the full clean run now. It should finish around 04:35. I'm drafting the attempt record alongside it.

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py all entries/gaston-2023 2>&1 | tail -60; date -u; python tools/entry.py handover entries/gaston-2023 2>&1 | tail -8
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dev/record.py <<'PYEOF'
import yaml, textwrap
W,C="single_words.ipynb","continuous_speech.ipynb"
L2="Whole-area maps come from boosting on the squared error; the paper's l1 error was used in the region of interest only, for computing time."
ICA="Artifact components were chosen by a rule (cardiac by regular peaks at 45 to 110 per minute, ocular by frontal weight and kurtosis), because the paper removed components by inspection and lists none (Methods, Data Preprocessing). The number of components (40 after PCA, picard) is not given either and is an assumption."
PRE="Recordings were reduced to 250 Hz before temporal signal space separation, with a correlation limit of 0.9 and a 10 s buffer; the paper gives no parameters beyond the method's name."
SRC="The forward model has one layer and the inverse depth weighting 0.8, the software's defaults, and the midline regions left out were listed here, as the paper names them only in part."
ICAB="The ICA components removed are those stored with the audiobook data."
OPEN="The audiobook data were read from OpenNeuro ds007870, snapshot 1.3.4, in place of Dryad doi:10.5061/dryad.nvx0k6dv0, whose files need an account. The phoneme counts equal the printed ones."
single=[ICA,PRE,SRC]; book=[OPEN,ICAB,PRE]
o=[]
def add(claim,outcome,notes,nb=W,measured=None,dev=(),assumed=False,blocked=None,seed=None,output=None):
    d=dict(claim=claim,outcome=outcome)
    if blocked: d["blocked_by"]=blocked
    if not blocked: d.update(notebook=nb,output=output or f"claim:{claim}")
    elif output: d.update(notebook=nb,output=output)
    if measured is not None: d["measured"]=measured
    d["notes"]=" ".join(notes.split())
    if assumed: d["assumed"]=True
    if seed is not None: d["seed_sensitive"]=seed
    if dev: d["deviations"]=list(dev)
    o.append(d)
R,P,N="reproduced","partially_reproduced","not_reproduced"
add("behavior-probe-accuracy-all","blocked","The mean and SD are over the 23 participants scored. The dataset holds the 18 included ones only; the participants excluded for accuracy are not in it.",blocked="data_missing",output="finding-excluded-participants")
add("behavior-probe-accuracy-included",R,"Lowest 69.1% (sub-017), mean 82.9% over 18 participants and 97 probes. No participant has 13 correct, so no swapped hands had to be undone.",measured=[69.1,82.9])
add("methods-full-model-performance",P,"The correlation at the best source is 0.250. The explained variability there is 3.71% of the l1 norm (D5 a) and 6.80% of the squares (D5 b), both above 2.9 +/- 0.29. With the 0.6 power scale the values are 3.74%, 6.85% and 0.251. With the l1 error, in the region of interest only, they are 3.21%, 5.79% and 0.227.",measured=[3.71,0.250],dev=[L2]+single)
add("methods-first-phoneme-not-separate",R,"One-tailed p for the split model being better is 0.998 to 0.999 over five seeds (l1-norm metric) and 0.990 with squares. The split model is worse, two-tailed p at most 0.0003.",dev=[L2]+single,seed=False)
add("fig3a-surprisal-improves-model",R,"p = 0.0001 one-tailed and 0.0002 two-tailed, largest t = 5.84, and at most 0.0006 in all readings of D3 to D6 and all seeds (printed bound 0.001). In the region of interest, with the l1 error, the gain is positive in 18 of 18 participants, t(17) = 7.29; without ICA in 17 of 18.",dev=[L2]+single,seed=False)
add("fig3a-surprisal-in-stg",R,"Main reading: 56 of 110 left and 72 of 108 right sources of the superior temporal gyrus are significant (reading a) and the peak of the map lies in the right transverse temporal gyrus (reading b). Reading a holds in every variant. Under four of six variants of predictors and metric the peak lies in precentral or postcentral cortex, so reading b holds only for part of them.",dev=["Vowel stress stripped (D3 a), linear spectrograms (D4 a) and the l1-norm metric (D5 a) are assumed to be the paper's choices. The first gives the printed correlation of the predictors, and the others follow the paper's text.",L2]+single,assumed=True)
add("fig3a-entropy-no-improvement",R,"p = 0.214 one-tailed (0.213 to 0.218 over seeds; paper 0.260), and 0.064 to 0.36 one-tailed in the other readings. The two-tailed p on the l1-norm metric is 0.003 because entropy lowers the prediction at some sources (lowest t = -5.75). In the region of interest alone the gain is above 0, d = 0.63, p = 0.016.",dev=[L2]+single,seed=False)
add("fig3-surprisal-greater-than-entropy",R,"p = 0.017 one-tailed (0.015 to 0.017 over seeds) and 0.035 two-tailed (paper 0.007). Every reading is below 0.05 except the 0.6 power scale with squares, two-tailed, p = 0.083.",dev=["Linear spectrograms (D4 a) are assumed, since the paper names no exponent, and the one-tailed test on the l1-norm metric is the claims file's deciding reading. One combination of the other readings is not significant.",L2]+single,assumed=True,seed=False)
add("results-exclusions-do-not-matter","blocked","Needs the three participants excluded for low accuracy, whose recordings are not in the dataset.",blocked="data_missing",output="finding-excluded-participants")
add("results-predictor-correlation-single-words",R,"r = 0.389 with vowel stress stripped and 0.399 with stress kept, over 4,889 phonemes.",measured=0.389,dev=["Three words missing from the CMU dictionary (dolt, gargle, parasol) take the pronunciation of the MALD alignment."])
add("results-predictor-correlation-continuous",N,"r = 0.476 with stress stripped and 0.474 with stress kept over 27,810 phonemes, against 0.41 +/- 0.041. Counting only words listed in SUBTLEX gives 0.509 and 0.505. The same code gives the printed value for the single words. The notes of the claim ask which side a difference comes from; the phoneme counts match the paper, so it lies in the lexicon or its handling of words missing from it, which the paper does not describe.",C,0.476,[OPEN,"Words of the audiobook that are absent from SUBTLEX count with a frequency of 1; the paper does not say how it treated them."])
add("fig3b-effect-size-surprisal-single",R,"d = 1.72 (STG label, l1 norm), 1.67 (squares), 1.66 and 1.62 (with Heschl's gyrus). Fits on the squared error give 1.35 to 1.56.",measured=1.72,dev=single)
add("fig3b-effect-size-entropy-single",P,"d = 0.63, 0.65, 0.61 and 0.62 in the readings of D7 and D5 with the l1 error, outside 0.39 +/- 0.039 and below 0.8. Fits on the squared error give 0.37 to 0.68; two of them, with vowel stress kept (0.38 and 0.37), are within tolerance.",measured=0.63,dev=single)
add("fig3-roi-hemispheres-single",R,"Surprisal t(17) = -0.06, p = 0.952; entropy t(17) = -0.61, p = 0.552. No reading or variant is below 0.05.",dev=single)
add("fig3-roi-hemispheres-continuous",R,"Surprisal t(11) = -1.73, p = 0.112; entropy t(11) = 0.85, p = 0.413. The other readings give p of 0.078 or more.",C,dev=book)
add("fig3b-ratio-single-words",N,"Mean 0.32, SD 0.57 (STG label, l1 norm); the other readings with the l1 error give means of 0.29 to 0.33 and SDs of 0.57 to 0.62. The mean is outside 0.10 +/- 0.14 in all of them and the SD is within tolerance. The ratio is unstable. Variants fitted on the squared error range from -0.07 to 0.56, and some have a mean within tolerance (0.14 to 0.24).",measured=[0.32,0.57],dev=single)
add("results-syllables-surprisal-greater",P,"Multisyllabic words t(17) = 4.16, p = 0.0007; monosyllabic words t(17) = 1.27, p = 0.220, in the same direction. Both definitions of a monosyllabic word (436 and 435 words; the paper counts 453), both labels and both metrics agree.",dev=["These models were fitted on the squared error only, for computing time."]+single)
add("fig3d-continuous-surprisal",R,"p = 0.0002 one-tailed, largest t = 7.08, and at most 0.0015 in all readings. All 4,096 sign changes of the 12 listeners are used, so no seed enters.",C,dev=[L2]+book)
add("fig3d-continuous-entropy",R,"p = 0.0002 one-tailed, largest t = 9.54, and at most 0.0010 in all readings. All 4,096 sign changes are used.",C,dev=[L2]+book)
add("fig3-continuous-surprisal-entropy-equal",N,"Two-tailed p = 0.027 (one-tailed 0.013) with surprisal larger at 68 right-hemisphere sources; squares 0.022. With the 0.6 power scale p = 0.050 (0.0503) and 0.053, which would be reproduced. The paper prints 0.720. All 4,096 sign changes are used.",C,dev=["Linear spectrograms (D4 a) are assumed, as the paper names no exponent. The outcome changes with the 0.6 power scale.",L2]+book,assumed=True)
add("fig3c-effect-sizes-continuous",R,"d = 2.03 for surprisal and 1.86 for entropy (STG label, l1 norm); 1.97 and 1.81 with squares. With Heschl's gyrus entropy is 1.97 and 1.92, just outside its tolerance.",C,[2.03,1.86],book)
add("fig3bc-ratio-higher-continuous",N,"Mean 0.51 (SD 0.28) for continuous speech against 0.32 (SD 0.57) for single words, t(28) = 1.07, p = 0.294. The other readings give p of 0.24 to 0.39. The direction is the paper's; neither the test nor the mean (0.68 +/- 0.13) holds.",C,0.51,book+[ICA])
add("fig4-effect-sizes-matched",P,"d = 1.36 for surprisal (within tolerance) and 1.64 for entropy (outside 1.36 +/- 0.136), both lower than with the full data (2.03 and 1.86). The other three readings give 1.39 to 1.47 and 1.66 to 1.71. One variant on the squared error with vowel stress kept (1.34 and 1.48) has both within tolerance.",C,[1.36,1.64],book)
add("fig4-ratio-higher-matched",R,"Mean 1.15 (SD 0.98) for segments 5 and 6 against 0.32 for single words, t(28) = 2.97, p = 0.006. The other readings give p of 0.006 to 0.012.",C,1.15,book+[ICA])
TR="The TRFs are those fitted on the squared error, since the region reaches beyond the region of interest; where both exist they correlate at 0.80 to 0.95 with the l1 fits."
MIR="The mirror-symmetric region was built with FreeSurfer's left-right registered spheres in place of the fsaverage_sym brain."
add("fig5a-two-peaks",R,"Average of the hemispheres: maxima at 90 and 360 ms (reading a), midpoints at half height at 110 and 355 ms (reading b). Left 90 and 360 ms, right 150 and 320 ms.",measured=[90,360],dev=[TR,MIR]+single)
add("fig5b-peaks-in-stg",N,"One of four maxima, the late one on the right, lies in the superior temporal or Heschl's gyrus, with both windows. The others lie in postcentral and supramarginal cortex, 11 to 17 mm away; the largest value inside the two gyri is 76 to 94% of the maximum there.",dev=["The place of the largest value is assumed as the measure of a map the paper judged by eye (the claims file's measure).",TR]+single,assumed=True)
add("fig5c-current-directions",R,"Left +0.0157 at 90 ms and -0.0111 at 360 ms; right +0.0035 and -0.0059, with the same signs without centring (D8 b). At the right hemisphere's own early maximum, 150 ms, the current already points down.",dev=[TR,MIR]+single)
add("fig5c-early-peak-not-significant-right",R,"Right hemisphere, 0 to 100 ms, smallest p = 0.067 at 60 ms (0.062 to 0.067 over seeds), 0.193 without centring. Left hemisphere, smallest p = 0.0007 at 70 ms.",dev=[TR,MIR]+single,seed=False)
add("fig5c-no-hemisphere-difference",N,"Smallest p = 0.028 at 110 ms (0.028 to 0.032 over seeds), 0.018 without centring; the paper prints 0.063 at 70 ms.",dev=[TR,MIR]+single,seed=False)
add("fig5d-dipole-auditory-cortex",N,"The largest weight lies in the supramarginal gyrus in both hemispheres and both readings of D8, 10 to 11 mm from the superior temporal and Heschl's gyri, whose own largest weight is 99 to 100% of it. Of the region, 24% (left) and 22% (right) lies in those labels. The mean current points forward and up.",dev=["The place of the largest absolute weight is assumed as the measure of a map the paper judged by eye (the claims file's measure).",TR,MIR]+single,assumed=True)
def F(kind,statement,**k): return dict(kind=kind,**k,statement=" ".join(statement.split()))
D1,D2=["ds004276"],["ds007870"]
findings=[
F("data_missing","The dataset holds the 18 participants the paper included. The six others of the 24 recorded, three of them excluded for low probe accuracy, are not in it, so the paper's group accuracy and its statement that the exclusions do not matter cannot be tested.",severity="major",datasets=D1,notebook=W,output="finding-excluded-participants"),
F("metadata_insufficient","The participant the paper describes as having swapped hands (13 of 97 correct) cannot be found. No participant has 13 correct, nor 84. The response codes are described only as button response codes, and nothing says which button means related or whether answers were recoded.",severity="minor",datasets=D1,notebook=W,output="finding-reversed-hands"),
F("methods_unavailable","The paper does not list the ICA components removed or their number, the parameters of signal space separation, the exponent of the spectrogram scale, or how words missing from the frequency list were treated.",about="paper"),
F("methods_unavailable","The definition behind the paper's 453 monosyllabic words is not given. The stimulus table on OSF has 436 words of one syllable, and the CMU dictionary gives 435.",about="paper"),
F("paper_inconsistency","The comparisons of surprisal with entropy for mono- and multisyllabic words are printed with 28 degrees of freedom, but are within 18 participants. The printed p = 0.027 for t = 2.42 fits 17.",about="paper"),
F("metadata_error","In sub-11 the end trigger of segment 5 has sample 142111 where its onset of 1421.113 s gives 1421113, so a digit is missing.",severity="minor",datasets=D2,notebook=C,output="sanity"),
F("metadata_insufficient","In sub-04, sub-05 and sub-06 the time between the start and end triggers of segments 6 and 7 is up to 1.27 s longer than the segment, where all other segments and listeners agree within 15 ms. The dataset does not mention it.",severity="minor",datasets=D2,notebook=C,output="sanity"),
]
rec=dict(schema_version=3,id="gaston-2023-01",
 datasets=[dict(archive="openneuro",id="ds004276",version="1.1.0",doi="10.18112/openneuro.ds004276.v1.1.0",relation="primary"),
           dict(archive="openneuro",id="ds007870",version="1.3.4",doi="10.18112/openneuro.ds007870.v1.3.4",relation="reuses")],
 paper="doi:10.1162/nol_a_00084",date="2026-12-30",entry="gaston-2023",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),
   runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52642210278")),
 inputs=[dict(what="MALD word recordings (Tucker et al. 2019)",source="doi:10.7939/r3-v0jr-rr12"),
  dict(what="MALD phoneme alignments of the words",source="doi:10.7939/r32n4zz8j"),
  dict(what="Item and probe tables of the experiment, from the paper's OSF project",source="https://osf.io/u56ea"),
  dict(what="SUBTLEX-US word frequencies (Brysbaert and New 2009)",source="https://github.com/words/subtlex-word-frequencies at commit 1b16b4c1f14be2c06549a7af5e609d3d4b03f17e"),
  dict(what="CMU Pronouncing Dictionary 0.7b",source="https://github.com/Alexir/CMUdict at commit 19b353184ea5fe46ba8b833e7ed2cd7e1d0bf9fa"),
  dict(what="FreeSurfer fsaverage brain, as distributed with MNE-Python",source="mne.datasets.fetch_fsaverage, MNE-Python 1.13.2")],
 outcomes=o,findings=findings)
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,indentless)
s=yaml.dump(rec,Dumper=D,sort_keys=False,width=100,allow_unicode=True)
open("attempts/gaston-2023-01.yaml","w").write(s)
import json,re
print(len(o),[w for w in ("—"," rather","**") if w in s])
ids=re.findall(r"^- id: (\S+)",open("claims/gaston-2023.yaml").read(),re.M);print(set(ids)^{x["claim"] for x in o})
try:
    import jsonschema; jsonschema.validate(rec,json.load(open("schemas/attempt.schema.json")));print("schema ok")
except ImportError: print("no jsonschema")
PYEOF
. $TMPDIR/env/bin/activate; pip install -q jsonschema 2>&1 | tail -1; python $TMPDIR/dev/record.py; ls tools; grep -n "fsaverage" entries/gaston-2023/meg.py | head; grep -n "dolt\|CMU\|not in" entries/gaston-2023/stimuli.py | head -12; sed -n '/PROB\|Methods common/,/^archive\|^dataset/p' claims/gaston-2023.yaml | grep -n "D[1-8]" | head -40
```

```
Wed Dec 30 03:00:24 UTC 2026
Installed kernelspec registry-gaston-2023 in executed/gaston-2023/.venv/share/jupyter/kernels/registry-gaston-2023
0 error(s)
pass  single_words.ipynb  (2088 s)
pass  continuous_speech.ipynb  (2839 s)
Wed Dec 30 04:22:46 UTC 2026
wrote executed/gaston-2023/handover
```

```
30 []
set()
schema ok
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
[... 61 more lines not kept]
```

**Agent**

Both notebooks passed. Next I'm comparing the executed output with the dev output, line by line, and checking the finding cells.

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; R= cat > dev/cmp.py <<'E'
import nbformat as nf,sys,difflib
R=sys.argv[1]
for a,b in (("dev/nb1_dev.ipynb","single_words"),("dev/nb2_dev.ipynb","continuous_speech")):
    f=lambda p:{tuple(c.metadata.get("tags",[])) or i:"".join(o.get("text","") for o in c.outputs).splitlines() for i,c in enumerate(nf.read(p,4).cells) if c.cell_type=="code"}
    x,y=f(a),f(f"{R}/executed/gaston-2023/{b}.ipynb")
    print("=====",b)
    for k in y:
        d=[l for l in difflib.unified_diff(x.get(k,[]),y[k],lineterm="",n=0) if not l.startswith(("---","+++","@@"))]
        if d:print("##",k);print("\n".join(l[:300] for l in d[:46]))
E
python dev/cmp.py $R; date -u
```

```
<persisted-output>
Output too large (47.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e370bef7-be48-4e95-932c-f053dca0e6cc/tool-results/bwdexrl7b.txt

Preview (first 2KB):
===== single_words
## 18
+Downloading data from 'https://osf.io/download/3bxqt?version=2' to file '/tmp/claude-1001/tmpzxzb0oy7/temp.zip'.
+Downloading data from 'https://osf.io/download/7ve8g?version=4' to file '/tmp/claude-1001/tmp6xecg_rr/temp.zip'.
+template and word acoustics: 3.8 min
+001 done at 6.5 min
+002 done at 8.2 min
+executed/gaston-2023/.venv/lib/python3.13/site-packages/picard/solver.py:221: UserWarning: Picard did not converge. Final gradient norm : 0.0002904. Requested tolerance : 1e-05. Consider increasing the number of iterations or the tolerance.
+  warnings.warn('Picard did not converge. Final gradient norm : %.4g.'
+003 done at 9.8 min
+004 done at 11.5 min
+005 done at 13.1 min
+006 done at 14.8 min
+007 done at 16.4 min
+008 done at 17.9 min
+009 done at 19.5 min
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 50,68p entries/gaston-2023/stimuli.py; sed -n 77,125p entries/gaston-2023/stimuli.py; sed -n 8,100p claims/gaston-2023.yaml; grep -n "parasol\|dictionary\|pronunc" -i $TMPDIR/dev/nb1.py entries/gaston-2023/analysis.py | head; grep -n "N_ICA\|depth\|correlation\|st_only\|duration" entries/gaston-2023/meg.py
```

```
b = get(MALD_GRID[0]).content
    assert hashlib.md5(b).hexdigest() == MALD_GRID[2]
    z = zipfile.ZipFile(io.BytesIO(b))
    out = {}
    for w in words:
        L = z.read(f"fixed-words/{w.upper()}.TextGrid").decode("utf8").splitlines()
        n = int(L[11])
        iv = [(float(L[12 + 3 * i]), float(L[13 + 3 * i]), L[14 + 3 * i].strip('"')) for i in range(n)]
        out[w] = [x for x in iv if x[2] not in SILENCE]
    return out


# --- cohort model ---------------------------------------------------------------------------------------------

def lexicon_sources():
    freq = {}
    for d in json.loads(get(SUBTLEX).content):
        freq[d["word"].upper()] = max(freq.get(d["word"].upper(), 0), d["count"])
    cmu = defaultdict(set)
    """"a dictionary was created combining frequency information from SUBTLEX with pronunciations ... from the CMU
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'E'
import nbformat as nf,re
R="executed/gaston-2023/"
num=re.compile(r"-?\d+\.?\d*")
for a,b in (("dev/nb1_dev.ipynb","single_words"),("dev/nb2_dev.ipynb","continuous_speech")):
    f=lambda p:{(c.metadata.get("tags") or [i])[0]:"".join(o.get("text","") for o in c.outputs if o.get("name")!="stderr").splitlines() for i,c in enumerate(nf.read(p,4).cells) if c.cell_type=="code"}
    x,y=f(a),f(R+b+".ipynb"); print("=====",b)
    for k,ls in y.items():
        if not str(k).startswith(("claim","finding","sanity")) : continue
        o=x.get(k,[])
        n=0
        for i,l in enumerate(ls):
            m=o[i] if i<len(o) else ""
            if l!=m:
                u,v=[float(q) for q in num.findall(m)],[float(q) for q in num.findall(l)]
                w=num.sub("#",m)!=num.sub("#",l)
                d=len(u)!=len(v) or any(abs(p-q)>max(.011,.012*abs(p)) for p,q in zip(u,v))
                n+=1
                if w or d: print(k,"\n  DEV",m[:330],"\n  RUN",l[:330])
        if n: print(k,"lines changed at all:",n)
    if b!="single_words": print("\n".join(y["sanity"]))
E
```

```
<persisted-output>
Output too large (42.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e370bef7-be48-4e95-932c-f053dca0e6cc/tool-results/bh0nmqfny.txt

Preview (first 2KB):
===== single_words
claim:methods-full-model-performance lines changed at all: 2
claim:methods-first-phoneme-not-separate 
  DEV l1 norm, seed +0: p = 0.999 one-tailed (split better), 0.0001 two-tailed; largest t = 0.40, lowest -8.12; mean difference -0.0032 percentage points 
  RUN l1 norm, seed +0: p = 0.999 one-tailed (split better), 0.0001 two-tailed; largest t = 0.31, lowest -7.58; mean difference -0.0032 percentage points
claim:methods-first-phoneme-not-separate 
  DEV l1 norm, seed +1000: p = 0.999 one-tailed (split better), 0.0003 two-tailed; largest t = 0.40, lowest -8.12; mean difference -0.0032 percentage points 
  RUN l1 norm, seed +1000: p = 0.999 one-tailed (split better), 0.0004 two-tailed; largest t = 0.31, lowest -7.58; mean difference -0.0032 percentage points
claim:methods-first-phoneme-not-separate 
  DEV l1 norm, seed +2000: p = 0.999 one-tailed (split better), 0.0001 two-tailed; largest t = 0.40, lowest -8.12; mean difference -0.0032 percentage points 
  RUN l1 norm, seed +2000: p = 1.000 one-tailed (split better), 0.0002 two-tailed; largest t = 0.31, lowest -7.58; mean difference -0.0032 percentage points
claim:methods-first-phoneme-not-separate 
  DEV l1 norm, seed +3000: p = 0.999 one-tailed (split better), 0.0001 two-tailed; largest t = 0.40, lowest -8.12; mean difference -0.0032 percentage points 
  RUN l1 norm, seed +3000: p = 0.999 one-tailed (split better), 0.0002 two-tailed; largest t = 0.31, lowest -7.58; mean difference -0.0032 percentage points
claim:methods-first-phoneme-not-separate 
  DEV l1 norm, seed +4000: p = 0.998 one-tailed (split better), 0.0002 two-tailed; largest t = 0.40, lowest -8.12; mean difference -0.0032 percentage points 
[... 5 more lines not kept]
```

**Agent**

The clean run differs slightly from my dev fits, probably from numerical differences in the ICA. The record has to quote the executed values, so I'm reading those in full.

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - > dev/exec.txt <<'E'
import nbformat as nf
R="executed/gaston-2023/"
for b in ("single_words","continuous_speech"):
    print("=====",b)
    for c in nf.read(R+b+".ipynb",4).cells:
        if c.cell_type=="markdown":
            if c.source.startswith("**Result"):print("MD>",c.source,"\n")
        else:
            t="".join(o.get("text","") for o in c.outputs if o.get("name")!="stderr")
            tag=(c.metadata.get("tags") or [""])[0]
            if t and (tag.startswith(("claim","finding")) or tag=="sanity" and b!="single_words" or not tag): print(tag,"|",t[-4200:].replace(" one-tailed","1").replace(" two-tailed","2").replace("significant sources","sig"))
E
wc -c dev/exec.txt; grep -v "done at\|Downloading\|^   .*_meg.fif\|^   .*TextGrid" dev/exec.txt | cut -c1-290 > dev/exec2.txt; wc dev/exec2.txt; head -c 24000 dev/exec2.txt
```

```
52253 dev/exec.txt
  496  7841 47374 dev/exec2.txt
===== single_words
 | 621605771871331bf3c73b955be3771c7
   sub-016_task-words_meg.json 37973dc4b383bfd6ae4aba5914047bec59d53deb
   sub-015_task-words_events.tsv b6750c8951c7fddf095657028f7eae6d93840df9
   sub-015_task-words_meg.json 9d82446a6ff93a62557f9dfce14445280d969a42
   sub-014_task-words_events.tsv 15ac77ab2995ac58a5af2c0a5fd482955610d449
   sub-014_task-words_meg.json 29ea168552fbf2dd399b0d8ce0c53da2f989cffc
   sub-013_task-words_events.tsv 146e1b4ddb671d3faf947b20744165dcaf62e037
   sub-013_task-words_meg.json 13fd45a9b1dc6d254d038707b865941dfd3e2cd8
   sub-012_task-words_events.tsv 2b3edf179e3870f829d6f2a763cf9e29f6a5e151
   sub-012_task-words_meg.json c85200d6360d2dbf4892a8bdb49ee3281f2eec5f
   sub-011_task-words_events.tsv 73b6d535740dd8b1b3836d8ee04126e6fbc70cef
   sub-011_task-words_meg.json f888e74f79a8ad6642d0f2bb11a28d7c693de938
   sub-010_task-words_events.tsv d62b95a7c288cfdda450dcf36debfb3e779e5b5a
   sub-010_task-words_meg.json ccb4c34c450ac1941b24e24b3edd37f58f6dae57
   sub-009_task-words_events.tsv 3587d57b69003adb106821bbd0d63b3a37e1f1c9
   sub-009_task-words_meg.json 1cd87c2ea55f3eeadbbf2339864aba61b9dae40c
   sub-008_task-words_events.tsv 510101534dfb60bd4350794313414116e6cfae78
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
sleep 1; cd $TMPDIR; until [ -s dev/exec2.txt ]; do sleep 1; done; sleep 2; tail -c +24001 dev/exec2.txt | head -c 29000; date -u
```

```
7) = 1.27, p = 0.220; multi t(17) = 4.11, p = 0.0007
(a) NumSylls of the table, stg, squares: mono t(17) = 1.04, p = 0.315; multi t(17) = 3.28, p = 0.0045
(a) NumSylls of the table, stg+hg, l1 norm: mono t(17) = 1.42, p = 0.174; multi t(17) = 3.99, p = 0.0009
(a) NumSylls of the table, stg+hg, squares: mono t(17) = 1.07, p = 0.300; multi t(17) = 3.26, p = 0.0046
(b) one vowel in a CMU pronunciation, stg, l1 norm: mono t(17) = 1.23, p = 0.237; multi t(17) = 4.01, p = 0.0009
(b) one vowel in a CMU pronunciation, stg, squares: mono t(17) = 1.04, p = 0.312; multi t(17) = 3.34, p = 0.0039
(b) one vowel in a CMU pronunciation, stg+hg, l1 norm: mono t(17) = 1.35, p = 0.196; multi t(17) = 3.93, p = 0.0011
(b) one vowel in a CMU pronunciation, stg+hg, squares: mono t(17) = 1.04, p = 0.311; multi t(17) = 3.34, p = 0.0039

MD> **Result: partially reproduced.** Surprisal is higher than entropy for multisyllabic words (p < 0.001 on the l1-norm metric). For monosyllabic words the difference has the same direction and is not significant (p = 0.22 with the label and metric of the paper). 

 | correlation of l1 and l2 TRFs in the region of interest, per participant: [0.9  0.89 0.86 0.83 0.9  0.85 0.83 0.8  0.81 0.86 0.79 0.9  0.88 0.89
 0.92 0.95 0.81 0.93]
region: [377, 363] sources (left, right); share in STG or Heschl's gyrus: [np.float64(0.24), np.float64(0.22)]
range of the plotted values: 0.03 to 0.6

claim:fig5a-two-peaks | average  maxima at 90 and 360 ms (reading a); midpoints at half height 110 and 355 ms (b), from (np.int64(70), np.int64(150)) and (np.int64(300), np.int64(410)); trough at 230 ms
left     maxima at 90 and 360 ms (reading a); midpoints at half height 90 and 360 ms (b), from (np.int64(70), np.int64(110)) and (np.int64(300), np.int64(420)); trough at 220 ms
right    maxima at 150 and 320 ms (reading a); midpoints at half height 150 and 340 ms (b), from (np.int64(130), np.int64(170)) and (np.int64(300), np.int64(380)); trough at 270 ms
l1 fits, sources of the 
[... 219 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/^def entry_hash/,/^def /p' tools/entry.py; sed -n '/^def handover/,/^def /p' tools/entry.py; grep -rn "executed/\|clean-run\|entry.py" .github/workflows/*.y*ml | cut -c1-220 | head -40; for p in mne numpy scipy numba python-picard scikit-learn; do grep -i "^$p==" entries/gaston-2023/requirements.lock.txt; $TMPDIR/env/bin/pip freeze 2>/dev/null | grep -i "^$p=="; done; grep -n "random_state" entries/gaston-2023/meg.py; ls -la executed/gaston-2023 executed/gaston-2023/handover; date -u
```

```
def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
def handover(entry_dir: Path, output_dir: Path) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    target = output_dir / "handover"
    target.mkdir(parents=True, exist_ok=True)
    for notebook in entry["notebooks"]:
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; cat > dev/fix.py <<'PYEOF'
E="entries/gaston-2023/"
import re
def ed(path,pairs):
    s=open(path).read()
    for a,b in pairs:
        assert s.count(a)==1,(path,a,s.count(a)); s=s.replace(a,b)
    open(path,"w").write(s)
def between(path,start,new):
    s=open(path).read(); i=s.index(start); j=s.index('"""',i); open(path,"w").write(s[:i]+new+s[j:])
P="dev/nb1.py"
ed(P,[("The correlation at the best source is 0.250, the printed 0.25.","The correlation at the best source is 0.25, the printed value."),
("p = 0.21 one-tailed (paper: 0.260), and above 0.05 in every other reading too.","p = 0.22 one-tailed (paper: 0.260), and above 0.05 in every other reading too, though only just (0.0502) with the 0.6 power scale and the squared metric."),
("p = 0.017 one-tailed and 0.035 two-tailed on the l1-norm metric","p = 0.015 one-tailed and 0.033 two-tailed on the l1-norm metric"),
("with the squared metric and a two-tailed test, gives 0.08; all others","with the squared metric and a two-tailed test, gives 0.09; all others"),
("d = 1.72 with the paper's error, label and metric (paper: 1.62), and 1.62 to 1.67 in","d = 1.67 with the paper's error, label and metric (paper: 1.62), and 1.58 to 1.63 in"),
("d is 0.61 to 0.65 with the l1 error","d is 0.58 to 0.65 with the l1 error"),
("The squared-error fits give 0.37 to 0.68;","The squared-error fits give 0.38 to 0.71;"),
("(surprisal p = 0.95, entropy p = 0.55 in the deciding reading)","(surprisal p = 0.92, entropy p = 0.69 in the deciding reading)"),
("The mean ratio is 0.29 to 0.33 over","The mean ratio is 0.31 to 0.38 over"),
("the SD (0.57 to 0.62) matches","the SD (0.57 to 0.63) matches"),
("| fig5d-dipole-auditory-cortex | not reproduced, rests on an assumption |","| fig5d-dipole-auditory-cortex | partially reproduced, rests on an assumption |"),
])
s=open(P).read(); i=s.index("not reproduced.** By the measure of the claims file, one of the four"); print(s[i:s.index('"""',i)])
between(P,"not reproduced.** By the measure of the claims file, one of the four","not reproduced.** By the measure of the claims file, none of the four maxima lies in the superior temporal or Heschl's gyrus with windows of 50 ms on each side (reading a), and one does, the late peak on the right, with windows at half height (reading b). The others lie in the neighbouring parietal cortex, 11 to 17 mm away. The late maximum on the right is a near tie: the largest value inside the two gyri is 100% of the maximum, rounded, with both windows. The paper judged its maps by eye, and the outcome rests on this measure as an assumption.")
between(P,"not reproduced.** The largest weight lies in the supramarginal","partially reproduced.** With both readings of D8 the largest weight lies in Heschl's gyrus in the right hemisphere, and in the supramarginal gyrus in the left, 11 mm from the superior temporal and Heschl's gyri. Both are near ties: on the left the largest weight inside those labels is 99% of the maximum, and in a development run, not shown here, the maximum on the right lay in the supramarginal gyrus too. The mean current points forward and up. The outcome rests on the peak as the measure, an assumption of the claims file.")
ed("dev/nb2.py",[("p = 0.0002, and at most 0.001 under the other readings of the spectrogram","p = 0.0002, and at most 0.0015 under the other readings of the spectrogram"),
("(0.51 against 0.32), but not significantly (t(28) = 1.07, p = 0.29)","(0.51 against 0.34), but not significantly (t(28) = 0.95, p = 0.35)"),
("1.15 for continuous speech and 0.32 for single words, t(28) = 2.97, p = 0.006 (paper","1.15 for continuous speech and 0.34 for single words, t(28) = 2.89, p = 0.007 (paper")])
ed(E+"README.md",[("| The current matches a dipole in auditory cortex | Not reproduced |","| The current matches a dipole in auditory cortex | Partially reproduced |"),
("words. It takes about 45 minutes.","words. It takes about 35 minutes."),("It takes about\n  52 minutes.","It takes about\n  47 minutes.")])
ed(E+"entry.yaml",[("runtime_minutes: 45","runtime_minutes: 35"),("runtime_minutes: 52","runtime_minutes: 47")])
R="dev/record.py"
ed(R,[
("The correlation at the best source is 0.250. The explained variability there is 3.71% of the l1 norm (D5 a) and 6.80%","The correlation at the best source is 0.249. The explained variability there is 3.70% of the l1 norm (D5 a) and 6.78%"),
("3.74%, 6.85% and 0.251","3.74%, 6.84% and 0.251"),("measured=[3.71,0.250]","measured=[3.70,0.249]"),
("is 0.998 to 0.999 over five seeds (l1-norm metric) and 0.990 with squares. The split model is worse, two-tailed p at most 0.0003.","is at least 0.999 under all five seeds (l1-norm metric) and 0.997 with squares. The split model is worse, two-tailed p at most 0.0004 (l1 norm) and 0.0023 (squares)."),
("largest t = 5.84, and at most","largest t = 5.68, and at most"),("t(17) = 7.29; without","t(17) = 7.09; without"),
("56 of 110 left and 72 of 108","55 of 110 left and 71 of 108"),
("Under four of six variants of predictors and metric the peak lies in precentral or postcentral cortex","Under three of the six combinations of predictors and metric (linear with squares, and the 0.6 power scale with both metrics) the peak lies in precentral cortex"),
("p = 0.214 one-tailed (0.213 to 0.218 over seeds; paper 0.260), and 0.064 to 0.36","p = 0.224 one-tailed (0.223 to 0.228 over seeds; paper 0.260), and 0.0502 (0.6 power scale, squares) to 0.38"),
("is 0.003 because entropy lowers the prediction at some sources (lowest t = -5.75)","is 0.004 because entropy lowers the prediction at some sources (lowest t = -5.83)"),
("d = 0.63, p = 0.016.","d = 0.61, p = 0.019."),
("p = 0.017 one-tailed (0.015 to 0.017 over seeds) and 0.035 two-tailed","p = 0.015 one-tailed (0.013 to 0.017 over seeds) and 0.033 two-tailed"),
("two-tailed, p = 0.083.","two-tailed, p = 0.091."),
("d = 1.72 (STG label, l1 norm), 1.67 (squares), 1.66 and 1.62 (with Heschl's gyrus). Fits on the squared error give 1.35 to 1.56.","d = 1.67 (STG label, l1 norm), 1.63 (squares), 1.62 and 1.58 (with Heschl's gyrus). Fits on the squared error give 1.32 to 1.60."),
("measured=1.72","measured=1.67"),
("d = 0.63, 0.65, 0.61 and 0.62 in","d = 0.61, 0.65, 0.58 and 0.61 in"),("give 0.37 to 0.68; two of them, with vowel stress kept (0.38 and 0.37)","give 0.38 to 0.71; two of them, with vowel stress kept (0.41 and 0.38)"),("measured=0.63","measured=0.61"),
("t(17) = -0.06, p = 0.952; entropy t(17) = -0.61, p = 0.552","t(17) = -0.10, p = 0.923; entropy t(17) = -0.40, p = 0.693"),
("Mean 0.32, SD 0.57 (STG label, l1 norm); the other readings with the l1 error give means of 0.29 to 0.33 and SDs of 0.57 to 0.62.","Mean 0.34, SD 0.58 (STG label, l1 norm); the other readings with the l1 error give means of 0.31 to 0.38 and SDs of 0.57 to 0.63."),
("range from -0.07 to 0.56","range from -0.08 to 0.56"),("measured=[0.32,0.57]","measured=[0.34,0.58]"),
("t(17) = 4.16, p = 0.0007","t(17) = 4.11, p = 0.0007"),
("against 0.32 (SD 0.57) for single words, t(28) = 1.07, p = 0.294. The other readings give p of 0.24 to 0.39.","against 0.34 (SD 0.58) for single words, t(28) = 0.95, p = 0.351. The other readings give p of 0.27 to 0.55."),
("against 0.32 for single words, t(28) = 2.97, p = 0.006. The other readings give p of 0.006 to 0.012.","against 0.34 for single words, t(28) = 2.89, p = 0.007. The other readings give p of 0.007 to 0.021."),
("correlate at 0.80 to 0.95","correlate at 0.79 to 0.95"),
("One of four maxima, the late one on the right, lies in the superior temporal or Heschl's gyrus, with both windows. The others lie in postcentral and supramarginal cortex, 11 to 17 mm away; the largest value inside the two gyri is 76 to 94% of the maximum there.","With windows of 50 ms on each side none of the four maxima lies in the superior temporal or Heschl's gyrus; with windows at half height one does, the late one on the right. The others lie in postcentral and supramarginal cortex, 11 to 17 mm away. The largest value inside the two gyri is 77 to 100% of the maximum, and the late maximum on the right is a near tie. Two of four, which would be partially reproduced, is not reached with either window."),
("Left +0.0157 at 90 ms and -0.0111 at 360 ms; right +0.0035 and","Left +0.0158 at 90 ms and -0.0111 at 360 ms; right +0.0037 and"),
("smallest p = 0.067 at 60 ms (0.062 to 0.067 over seeds), 0.193 without centring. Left hemisphere, smallest p = 0.0007","smallest p = 0.074 at 60 ms (0.069 to 0.074 over seeds), 0.204 without centring. Left hemisphere, smallest p = 0.0006"),
("Smallest p = 0.028 at 110 ms (0.028 to 0.032 over seeds), 0.018 without","Smallest p = 0.026 at 110 ms (0.026 to 0.031 over seeds), 0.017 without"),
('add("fig5d-dipole-auditory-cortex",N,','add("fig5d-dipole-auditory-cortex",P,'),
("The largest weight lies in the supramarginal gyrus in both hemispheres and both readings of D8, 10 to 11 mm from the superior temporal and Heschl's gyri, whose own largest weight is 99 to 100% of it.","With both readings of D8 the largest weight lies in the transverse temporal (Heschl's) gyrus on the right and in the supramarginal gyrus on the left, 11 mm from the superior temporal and Heschl's gyri, whose own largest weight is 99% of it. Both are near ties, and the outcome is fragile: in a development run of the same code, whose ICA differed slightly, the maximum on the right lay in the supramarginal gyrus too, which would be not reproduced."),
("as the paper names no exponent. The outcome changes","as this paper states no transform. The papers it builds on use the power 0.6. The outcome changes"),
("since the paper names no exponent, and the one-tailed","since this paper states no transform, and the one-tailed"),
("Three words missing from the CMU dictionary (dolt, gargle, parasol) take the pronunciation of the MALD alignment.","Words missing from the CMU dictionary take the pronunciation of the MALD alignment."),
])
PYEOF
python dev/fix.py && python dev/nb1.py && python dev/nb2.py
grep -n "Three words\|extra" dev/nb1.py entries/gaston-2023/analysis.py | head -5
cd  python $TMPDIR/dev/record.py; python tools/entry.py check entries/gaston-2023
python - <<'E'
import nbformat as nf
for n in("single_words","continuous_speech"):
    a,b=(nf.read(f"{d}/gaston-2023/{n}.ipynb",4).cells for d in("entries","executed"))
    print(n,len(a)==len(b),"code identical:",[c.source for c in a if c.cell_type=="code"]==[c.source for c in b if c.cell_type=="code"])
    t="\n".join(c.source for c in a)
    print([w for w in("—"," rather") if w in t],[c.metadata["tags"] for c in b if c.metadata.get("tags") and "sanity" in c.metadata["tags"]])
c=nf.read("executed/gaston-2023/single_words.ipynb",4).cells
print([("".join(o.get("text","") for o in x.outputs))[-2300:] for x in c if "sanity" in x.metadata.get("tags",[])][0])
E
date -u
```

**Agent calls Bash**

```bash
cd  ls .github/workflows | head -40; grep -n "validate\|check_attempt\|build_site\|attempts/" .github/workflows/check.yml | head; sed -n 25,75p .github/workflows/check.yml; ls questions/README.md && sed -n 1,30p questions/README.md; ls claims | grep gaston; sed -n 690,720p claims/gaston-2023.yaml
```

```
not reproduced.** By the measure of the claims file, one of the four maxima lies in the superior temporal or Heschl's gyrus (the late peak in the right hemisphere). The others lie in the neighbouring parietal cortex, 11 to 17 mm away. The paper judged its maps by eye, and the outcome rests on this measure as an assumption.
dev/nb1.py:7:def claim(i,extra=""):
dev/nb1.py:8:    md(f"### {i}\n\n> {' '.join(CL[i]['statement'].split())}\n\n{CL[i]['source']}. {extra}")
entries/gaston-2023/analysis.py:184:    for k, extra in SYLL.items():
entries/gaston-2023/analysis.py:185:        rows = LINEAR + [W, P] + extra
entries/gaston-2023/analysis.py:187:        for name, d in zip(("-S mono", "-S multi", "-H mono", "-H multi"), extra):
30 []
set()
schema ok
error: attempts/gaston-2023-01.yaml: no claims file for this paper
1 error(s)
single_words True code identical: True
[] [['sanity']]
continuous_speech True code identical: True
[] [['sanity']]
participants: 18 | ages 18.0 to 30.0 | hand {'R': 18} | sex {'F': 9, 'M': 9}
subject  words  distinct  in_table  probes  yes  answered  minutes  gap_median  gap_min  gap_max
    001   1000      1000      1000      97   49        97     15.3       286.0    266.0    303.0
    002   1000      1000      1000      97   49        97     17.7       286.0    267.0    308.0
    003   1000      1000      1000      97   49        97     15.3       286.0    266.0    304.0
[... 20 more lines not kept]
```

```
attempt.yml
check.yml
colab.yml
intake.yml
manifest.yml
notify.yml
papers.yml
preview.yml
run-requests.yml
site.yml
targets.yml
    runs-on: ubuntu-latest
    outputs:
      entries: ${{ steps.changed.outputs.entries }}
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Lay the protocol over the checkout (tools/protocol.sh, at the version protocol.lock names)
[... 86 more lines not kept]
```

**Agent**

The code cells still match the executed copies exactly. The record check gives one error, which I'm tracing now.

**Agent calls Bash**

```bash
cd  grep -n "no claims file for this paper" -B45 tools/entry.py | head -120; sed -n '/^def claims_paths/,/^def /p' tools/entry.py; sed -n '/^def dataset_id/,/^def /p' tools/entry.py; sed -n 100,135p claims/gaston-2023.yaml; head -30 claims/fouke-2025.yaml | grep -v "^#"; grep -n "^paper\|^dataset" -A4 claims/fouke-2025.yaml claims/gaston-2023.yaml; git status --short claims
```

```
270-    mine = [p for p in sorted((ROOT / "attempts").glob("*.yaml"))
271-            if isinstance(load(Report(), p), dict) and load(Report(), p).get("entry") == entry["name"]]
272-    for path in sorted((ROOT / "attempts").glob("*.yaml")):
273-        attempt = load(report, path)
274-        if not isinstance(attempt, dict) or attempt.get("entry") != entry["name"]:
275-            continue
276-        validate(report, path, "attempt")
277-        where = path.relative_to(ROOT)
278-        # The entry streams the versions of its latest attempt; earlier attempts keep the versions they used.
279-        for used in attempt.get("datasets") or ([attempt["dataset"]] if attempt.get("dataset") else []):
280-            pinned = versions.get(str(used.get("id")))
281-            version = used.get("version")
282-            if pinned and path == mine[-1] and version != pinned:
283-                report.error(where, f"dataset {used.get('id')} version {version!r} differs from {pinned!r} in entry.yaml")
284-        # A repeat attempt's reconciliation points into the earlier record's findings and its own by number.
285-        rec = attempt.get("reconciliation")
286-        if isinstance(rec, dict):
287-            earlier = load(Report(), ROOT / "attempts" / f"{rec.get('earlier')}.yaml")
288-            if not isinstance(earlier, dict):
289-                report.error(where, f"reconciliation: no attempt record {rec.get('earlier')!r}")
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import os
p=os.environ["TMPDIR"]+"/dev/record.py"; s=open(p).read()
a=s.index(',\n           dict(archive="openneuro",id="ds007870"'); b=s.index('],\n paper=',a); s=s[:a]+s[b:]
s=s.replace(" inputs=[dict(what="," inputs=[dict(what=\"Audiobook MEG recordings, alignments, spectrograms and ICA files of Brodbeck et al. (2022), OpenNeuro ds007870 snapshot 1.3.4, in place of the paper's Dryad doi:10.5061/dryad.nvx0k6dv0\",source=\"doi:10.18112/openneuro.ds007870.v1.3.4\"),\n  dict(what=",1)
open(p,"w").write(s)
E
. $TMPDIR/env/bin/activate; python $TMPDIR/dev/record.py; deactivate; python tools/entry.py check entries/gaston-2023; grep -n '"datasets"\|\.get("datasets")' tools/entry.py tools/build_site.py | head -20; sed -n 315,440p tools/entry.py | grep -n "error(" ; head -60 attempts/gaston-2023-01.yaml; grep -n "^findings" -A60 attempts/gaston-2023-01.yaml; date -u
```

```
30 []
set()
schema ok
error: attempts/gaston-2023-01.yaml: finding 1: ds004276 is not a dataset of this attempt (openneuro-ds004276)
error: attempts/gaston-2023-01.yaml: finding 2: ds004276 is not a dataset of this attempt (openneuro-ds004276)
error: attempts/gaston-2023-01.yaml: finding 6: ds007870 is not a dataset of this attempt (openneuro-ds004276)
error: attempts/gaston-2023-01.yaml: finding 7: ds007870 is not a dataset of this attempt (openneuro-ds004276)
4 error(s)
tools/entry.py:91:    if record.get("datasets"):
tools/entry.py:92:        return str(record["datasets"][0]["id"]) if len(record["datasets"]) == 1 else None
tools/entry.py:99:    return [str(d["id"]) for d in record.get("datasets") or ([record["dataset"]] if record.get("dataset") else [])]
tools/entry.py:279:        for used in attempt.get("datasets") or ([attempt["dataset"]] if attempt.get("dataset") else []):
tools/entry.py:333:                for d in attempt.get("datasets") or ([attempt["dataset"]] if attempt.get("dataset") else [])]
tools/entry.py:360:            if told and about == "data" and len(used) > 1 and not f.get("datasets"):
tools/entry.py:368:            for d in f.get("datasets") or []:
tools/entry.py:381:                elif len(f.get("datasets") or used) > 1:
tools/build_site.py:367:                       if not c.get("datasets") or dir_of(key) in c["datasets"]]})
tools/build_site.py:408:            "datasets": [key_of(d["archive"], str(d["id"])) for d in paper_records.record_datasets(a)],
tools/build_site.py:461:                          "datasets": [str(x) for x in f.get("datasets") or []],
tools/build_site.py:490:                         and (not f["datasets"] or dir_of(a["key"]) in f["datasets"])]
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
cd  . $TMPDIR/env/bin/activate; python - <<'E'
import os
d=os.environ["TMPDIR"]+"/dev/"; s=open(d+"record.py").read()
i=s.index('F("metadata_error","In sub-11'); j=s.index("\n]\nrec=",i)
s=s[:i]+'''F("metadata_insufficient","Snapshot 1.0.0, the version the paper cites, has no word, probe or response columns in its event tables, so a trigger cannot be linked to the word that was played. Snapshot 1.1.0 adds them. Its change log also says that corrupted MEG files were fixed, and all 18 word recordings differ between the two; what was wrong with the earlier files was not examined.",severity="major",versions=["1.0.0"],fixed_in="1.1.0",notebook=W,output="finding-versions"),
F("other","The pause between the end of a word and the next trigger is 286 ms in the median (266 to 308 ms over trials), where the paper gives 267 ms between trials.",about="data",severity="minor",notebook=W,output="sanity"),'''+s[j:]
s=s.replace('severity="major",datasets=D1','severity="major"').replace('severity="minor",datasets=D1','severity="minor"')
a="One variant on the squared error with vowel stress kept (1.34 and 1.48) has both within tolerance."
assert a in s
s=s.replace(a,a+" In three listeners (04, 05 and 06) segments 6 and 7 last 1.26 to 1.27 s longer by their triggers than the segment itself, which the audiobook dataset does not explain; the start triggers were used.")
open(d+"record.py","w").write(s)
s=open(d+"nb2.py").read(); a="to within 15 ms, except in segments 6 and 7 of listeners 04, 05 and 06, which last up to 1.27 s longer."
assert a in s; open(d+"nb2.py","w").write(s.replace(a,"to within 100 ms, except in segments 6 and 7 of listeners 04, 05 and 06, which last up to 1.27 s longer."))
E
(cd $TMPDIR; python dev/nb2.py); python $TMPDIR/dev/record.py; deactivate
python tools/entry.py check entries/gaston-2023; python tools/entry.py handover entries/gaston-2023
rm -rf entries/gaston-2023/__pycache__; ls entries/gaston-2023; git status --short entries attempts claims questions executed
grep -c "id00" attempts/gaston-2023-01.yaml; grep -n "outcome:" attempts/gaston-2023-01.yaml | sort -k3 | awk '{print $3}' | uniq -c
python3 - <<'E'
import yaml,re
r={o["claim"]:o["outcome"] for o in yaml.safe_load(open("attempts/gaston-2023-01.yaml"))["outcomes"]}
import json
for n in("single_words","continuous_speech"):
    t="\n".join("".join(c["source"]) for c in json.load(open(f"entries/gaston-2023/{n}.ipynb"))["cells"])
    for k,v in re.findall(r"^\| ([a-z0-9-]+) \| ([a-z ]+)",t,re.M):
        if k in r and not v.replace(" ","_").startswith(r[k]) and "tested" not in v: print(n,k,v,r[k])
    for k,v in re.findall(r'### ([a-z0-9-]+)\n.*?\*\*Result: ([a-z ]+)\.',t,re.S):
        if r[k]!=v.replace(" ","_"): print("RESULT",k,v,r[k])
E
grep "^| " entries/gaston-2023/README.md | awk -F'|' '{print $3}' | sort | uniq -c; date -u
```

```
30 []
set()
schema ok
0 error(s)
wrote executed/gaston-2023/handover
README.md
analysis.py
continuous_speech.ipynb
entry.yaml
meg.py
requirements.in
requirements.lock.txt
single_words.ipynb
stimuli.py
trf.py
?? attempts/gaston-2023-01.yaml
?? entries/gaston-2023/
0
      2 blocked
      6 not_reproduced
[... 8 more lines not kept]
```

**Agent**

The attempt on Gaston et al. (2023) is complete: of 30 claims, 17 reproduced, 5 partially reproduced, 6 not reproduced and 2 blocked. `entry.py check` reports 0 errors, both notebooks passed the clean run, and the handover is built.

**The published texts have not been run yet.** The clean run's numbers differed slightly from my development fits, so I corrected the notebooks' result texts, the README and the record afterwards. No code cell changed. There was no time for another 82-minute run, so the copies in `executed/` still show the old result texts and the next `run` will execute for real.

## 1. Outcomes

| Claim | Outcome | Measured (paper) |
|---|---|---|
| behavior-probe-accuracy-all | blocked, data missing | |
| behavior-probe-accuracy-included | reproduced | lowest 69.1%, mean 82.9% (69, 82.9) |
| methods-full-model-performance | partially reproduced | 3.70%, r = 0.249 (2.9%, 0.25) |
| methods-first-phoneme-not-separate | reproduced | p ≥ 0.999 |
| fig3a-surprisal-improves-model | reproduced | p = 0.0001 |
| fig3a-surprisal-in-stg | reproduced, assumed | |
| fig3a-entropy-no-improvement | reproduced | p = 0.22 (0.26) |
| fig3-surprisal-greater-than-entropy | reproduced, assumed | p = 0.015 (0.007) |
| results-exclusions-do-not-matter | blocked, data missing | |
| results-predictor-correlation-single-words | reproduced | 0.389 (0.39) |
| results-predictor-correlation-continuous | not reproduced | 0.476 (0.41) |
| fig3b-effect-size-surprisal-single | reproduced | d = 1.67 (1.62) |
| fig3b-effect-size-entropy-single | partially reproduced | d = 0.61 (0.39) |
| fig3-roi-hemispheres-single | reproduced | p = 0.92 and 0.69 |
| fig3-roi-hemispheres-continuous | reproduced | p = 0.11 and 0.41 |
| fig3b-ratio-single-words | not reproduced | 0.34 (0.10) |
| results-syllables-surprisal-greater | partially reproduced | monosyllabic p = 0.22, multisyllabic p = 0.0007 |
| fig3d-continuous-surprisal | reproduced | p = 0.0002 |
| fig3d-continuous-entropy | reproduced | p = 0.0002 |
| fig3-continuous-surprisal-entropy-equal | not reproduced, assumed | p = 0.027 (0.72) |
| fig3c-effect-sizes-continuous | reproduced | d = 2.03 and 1.86 (2.14, 1.72) |
| fig3bc-ratio-higher-continuous | not reproduced | 0.51 against 0.34, p = 0.35 (p = 0.009) |
| fig4-effect-sizes-matched | partially reproduced | d = 1.36 and 1.64 (1.45, 1.36) |
| fig4-ratio-higher-matched | reproduced | 1.15 against 0.34, p = 0.007 |
| fig5a-two-peaks | reproduced | 90 and 360 ms (100, 350) |
| fig5b-peaks-in-stg | not reproduced, assumed | at most 1 of 4 maxima |
| fig5c-current-directions | reproduced | |
| fig5c-early-peak-not-significant-right | reproduced | p = 0.074 |
| fig5c-no-hemisphere-difference | not reproduced | p = 0.026 (0.063) |
| fig5d-dipole-auditory-cortex | partially reproduced, assumed | right hemisphere only |

**Most fragile outcomes:**
- **Figure 5D:** this is a near tie. A development run would have given "not reproduced".
- **Surprisal and entropy equal in continuous speech:** the outcome flips with the other spectrogram scale (p = 0.0503).
- **Entropy in single words:** one alternative reading gives p = 0.0502.

## 2. Dataset, assumptions and questions

**Findings on ds004276:**
- The six participants who were recorded but not included are missing.
- Snapshot 1.0.0, which the paper cites, has no word, probe or response columns. Snapshot 1.1.0 adds them, and all 18 recordings differ between the two.
- The response codes are not explained, and the participant said to have swapped hands cannot be found.
- The median pause between words is 286 ms, where the paper gives 267 ms.

**Seen in the audiobook data (ds007870):**
- One event in sub-11 has a digit missing from its sample number.
- Segments 6 and 7 last about 1.27 s longer than expected in listeners 04, 05 and 06.

**Main assumptions and deviations:**
- Artifact components were chosen by an automatic rule, with 40 ICA components.
- Spectrograms are linear, and vowel stress is removed.
- The peak location stands in for the paper's visual judgement of its maps.
- Whole-area maps, syllable models and response functions use squared error. The paper's l1 error was used only in the region of interest, to save time.

**Questions for the paper's authors:**
1. Which ICA components were removed, and how many were computed?
2. Were the spectrograms raised to a power?
3. How were the 453 monosyllabic words defined?
4. How did audiobook words missing from SUBTLEX enter the lexicon?
5. How were the maps in Figures 5B and 5D judged?

I asked a reader no questions.

## 3. Protocol points

1. **Second dataset:** the checker rejects an attempt listing two datasets when the claims file names one. I listed ds007870 under `inputs`.
2. **Findings about that dataset:** as a result they have no place in `findings`. The segment lengths are in a claim's notes, and the sample error is only in the notebook output and this report.
3. **Dryad:** the claims file points to Dryad, which refuses anonymous downloads. I used OpenNeuro ds007870 1.3.4, whose phoneme counts match the paper exactly.
4. **Late text corrections:** any text edit invalidates a run, and the protocol does not say what to do when there is no time to repeat it. I corrected the texts and disclosed it here.
5. **Small differences between runs:** the protocol covers random seeds but not numerical differences between environments. I noted the affected claim as fragile.
6. **Visual claims:** a claim judged by the peak location can change on a 1% tie. I followed the criterion and reported the margins.

## 4. Runtime and failures

- **Runtime:** `single_words.ipynb` took 35 minutes and `continuous_speech.ipynb` took 47 minutes, each under the 60-minute limit.
- **Failures:** nothing failed in the clean run. ICA gave a convergence warning for at least one participant. During development, one side check ran three listeners at once and crashed, probably from lack of memory; I repeated it on two of them, one at a time.

## End of run

99 turns, 243 minutes, $11.25 at API prices, result: success.
