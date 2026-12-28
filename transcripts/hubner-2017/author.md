# hubner-2017 · author · run 52098550400

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs docs/archives paper paper/* entries | head -80; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/hubner-2017.yaml; cat docs/archives/zenodo.md; ls -R . --ignore=.git --ignore=.venv | grep -i hubner; nproc; free -g
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (43.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c3aeef3-0640-4186-a0c3-86e452d1deb5/tool-results/brqxdntj2.txt

Preview (first 2KB):
# Claims for Hübner, Verhoeven, Schmid, Müller, Tangermann & Kindermans (2017), PLoS ONE 12(4)
# e0175856, on Zenodo 5831826 ("Raw EEG Data for: Learning from Label Proportions in
# Brain-Computer Interfaces", version 1.0.0).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the version of record as served by Europe PMC (PMC5391120, open access JATS), full
# text with Methods, Results, legends, Table 1 and Discussion
# (paper/10.1371-journal.pone.0175856.txt). The article has no supplement. The stored text drops
# the equations and the figures (among them the mixing matrices and noise amplification factors
# printed inside Figure 2), and no PDF was supplied, so the equations and Figures 2 to 7 were read
# from the publisher's open access copy of the same article (journals.plos.org, 2026-12-27).
# Values said below to be "read from the figure" are readings by eye, except for Figure 6, whose
# coloured squares were counted from the image by a script. Figure 6 draws 62 columns, not 63, in
# both panels, so one of the 63 characters is not shown; counts from it are over 2418 characters
# (62 for each of 39 sentences) and the figure does not say which character is missing.
[... 12 more lines not kept]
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
 "file_path": "claims/hubner-2017.yaml"
}
```

```
1	# Claims for Hübner, Verhoeven, Schmid, Müller, Tangermann & Kindermans (2017), PLoS ONE 12(4)
2	# e0175856, on Zenodo 5831826 ("Raw EEG Data for: Learning from Label Proportions in
3	# Brain-Computer Interfaces", version 1.0.0).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
6	#
7	# Text read: the version of record as served by Europe PMC (PMC5391120, open access JATS), full
8	# text with Methods, Results, legends, Table 1 and Discussion
9	# (paper/10.1371-journal.pone.0175856.txt). The article has no supplement. The stored text drops
10	# the equations and the figures (among them the mixing matrices and noise amplification factors
11	# printed inside Figure 2), and no PDF was supplied, so the equations and Figures 2 to 7 were read
12	# from the publisher's open access copy of the same article (journals.plos.org, 2026-12-27).
13	# Values said below to be "read from the figure" are readings by eye, except for Figure 6, whose
14	# coloured squares were counted from the image by a script. Figure 6 draws 62 columns, not 63, in
15	# both panels, so one of the 63 characters is not shown; counts from it are over 2418 characters
16	# (62 for each of 39 sentences) and the figure does not say which character is missing.
17	#
18	# Data: the paper cites Zenodo 10.5281/zenodo.192684, which its description says holds the
19	# preprocessed, epoched data of the online study (N = 13), the auditory and visual offline data
20	# used for the simulations (N = 5), and sequence.mat, "Sequence data necessary for applying LLP to
[... 557 more lines not kept]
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
 "file_path": "docs/archives/zenodo.md"
}
```

```
1	# Zenodo
2	
3	- **Datasets.** A record on Zenodo (`zenodo.org`), CERN's general-purpose
4	  repository, named by its record id: `https://zenodo.org/records/3924718`,
5	  DOI `10.5281/zenodo.3924718`, is `ZENODO:3924718`, in folders
6	  `zenodo-3924718`. Zenodo holds every GitHub release archived through its
7	  integration, posters and slides as well as data, so the registry's list,
8	  `targets/zenodo.json`, is built from chosen record ids by
9	  `tools/build_zenodo_targets.py`, which reads each record's metadata, files
10	  and versions from Zenodo's public REST API and keeps records whose
11	  `resource_type` is a dataset. The papers are the record's related
12	  identifiers marked `isSupplementTo`, `isDescribedBy` or `isCitedBy` that
13	  are journal articles or preprints; otherwise give the paper's DOI to the
14	  builder (`<record id>=<paper DOI>`), from the paper's data statement.
15	  Related identifiers marked `isSupplementTo` a GitHub repository are listed
16	  under `code`.
17	- **Versions.** Each version of a deposit is a record of its own, with its
18	  own id and DOI, and a deposit's concept record (`conceptrecid`, with its
19	  concept DOI) resolves to the latest version. A record id therefore pins a
20	  version, and `published_version` is the record id. The target list also
[... 21 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0175856.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -d */*hubner* */*/*hubner*; ls -la entries/fouke-2025; nproc; free -g; wc README.md docs/design.md; cat targets/*hubner* | head -150
```

```
claims/hubner-2017.yaml
papers/datasets/hubner-2017.yaml
transcripts/hubner-2017
total 140
drwxr-xr-x   2 runner runner  4096 Dec 27 11:01 .
drwxr-xr-x 622 runner runner 20480 Dec 27 11:01 ..
-rw-r--r--   1 runner runner  2144 Dec 27 11:01 README.md
-rw-r--r--   1 runner runner   907 Dec 27 11:01 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 27 11:01 omr.py
-rw-r--r--   1 runner runner 79403 Dec 27 11:01 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 27 11:01 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 27 11:01 requirements.lock.txt
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          11           0           3          14
Swap:              2           0           2
  158  1429 10245 README.md
  300  2355 15114 docs/design.md
  458  3784 25359 total
cat: 'targets/*hubner*': No such file or directory
```

**Agent calls Bash**

```bash
cat README.md docs/design.md; cat papers/datasets/hubner-2017.yaml; ls transcripts/hubner-2017 questions | head; ls schemas tools; ls papers/author-notes 2>/dev/null | grep -i hub
```

```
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

## Reading the outcomes

An outcome says what one attempt could recover from the data in a dandiset,
[... 519 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/{entry.yaml,README.md,requirements.in}; head -60 entries/fouke-2025/omr.py; cat attempts/fouke-2025-01.yaml | head -330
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
[... 433 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/zenodo.json'))
L=d if isinstance(d,list) else d.get('datasets') or d.get('targets') or list(d.values())
for x in L:
    if isinstance(x,dict) and '5831826' in json.dumps(x):
        print(json.dumps(x,indent=1)[:9000])
E
for r in 5831826 192684; do curl -sS -m 60 https://zenodo.org/api/records/$r > $TMPDIR/$r.json; python3 -c "
import json,sys
d=json.load(open('$TMPDIR/$r.json'));print(d.get('id'),d.get('conceptrecid'),d['metadata']['title'],d['metadata'].get('version'),d['metadata'].get('license'));print(d['metadata']['description'][:5000])
for f in d['files']:print(f['key'],f['size'],f['checksum'])
"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
date -u; df -h . $TMPDIR | cat; python3 --version; sed -n 1,80p tools/entry.py; grep -n "def \|python" tools/entry.py | head -80
cd $TMPDIR && uv venv v -p 3.12 -q 2>&1 | tail -2; uv pip install -q -p v/bin/python numpy scipy pandas fsspec aiohttp requests matplotlib h5py pypdf scikit-learn nbformat ipykernel nbclient pyyaml 2>&1 | tail -3
cat > ls1.py <<'E'
import fsspec,zipfile,time
t=time.time()
f=fsspec.open("https://zenodo.org/api/records/5831826/files/subject01.zip/content",block_size=2**20).open()
z=zipfile.ZipFile(f)
for i in z.infolist(): print(i.filename,i.file_size,i.compress_size,i.compress_type)
n=[i.filename for i in z.infolist() if i.filename.endswith('.vhdr')]
print(z.read(n[0]).decode('latin1'))
m=[i.filename for i in z.infolist() if i.filename.endswith('.vmrk')]
print(z.read(m[0]).decode('latin1')[:6000])
print(time.time()-t)
E
v/bin/python -I ls1.py
```

```
Sun Dec 27 11:07:49 UTC 2026
Filesystem      Size  Used Avail Use% Mounted on
/dev/root       145G   61G   85G  42% 
/dev/root       145G   61G   85G  42% /tmp/claude-1001
Python 3.13.18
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
[... 536 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > mk.py <<'E'
import fsspec,zipfile,time,re,pickle,collections
from concurrent.futures import ThreadPoolExecutor
def one(s):
    f=fsspec.open(f"https://zenodo.org/api/records/5831826/files/subject{s:02d}.zip/content",block_size=2**18,cache_type="readahead").open()
    z=zipfile.ZipFile(f); out={}
    for i in z.infolist():
        if i.filename.endswith(('.vmrk','.vhdr')): out[i.filename]=z.read(i).decode('utf8','replace')
        else: out[i.filename]=i.file_size
    return out
t=time.time()
with ThreadPoolExecutor(3) as p: R=dict(zip(range(1,14),p.map(one,range(1,14))))
pickle.dump(R,open('mk.pkl','wb')); print(time.time()-t)
for s in R:
    v=[k for k in R[s] if k.endswith('.vmrk')]
    print(s,len(v),sum(k.endswith('.eeg') for k in R[s]),[k for k in R[s] if not re.search(r'matrixSpeller_Block[123]_Run[1-9]\.(eeg|vmrk|vhdr)$',k)])
E
v/bin/python -I mk.py
cat > mk2.py <<'E'
import pickle,re,collections
R=pickle.load(open('mk.pkl','rb'))
h=collections.Counter(re.sub(r'(DataFile|MarkerFile)=.*|.*[Ii]mpedance.*(\n.*)*','',t).strip()[:2300] for s in R for k,t in R[s].items() if k.endswith('.vhdr'))
print(len(h),list(h.values()))
C=collections.Counter()
for s in R:
    c=collections.Counter()
    for k,t in R[s].items():
        if k.endswith('.vmrk'):
            for m in re.findall(r'^Mk\d+=([^,]*),([^,]*),(\d+)',t,re.M): c[m[0]+'|'+m[1]]+=1
    C+=c
    print(s,{k:v for k,v in c.items() if not re.search(r'S[12]\d\d',k)}, sum(v for k,v in c.items() if re.search('S1',k)),sum(v for k,v in c.items() if re.search('S2',k)))
print(sorted(C.items()))
t=R[1]['subject01/matrixSpeller_Block1_Run1.vmrk']
L=re.findall(r'^Mk\d+=([^,]*),([^,]*),(\d+)',t,re.M)
print([l for l in L if not re.search('S[12]\d\d',l[1])][:170])
print(L[-30:])
E
v/bin/python -I mk2.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > desc.py <<'E'
import fsspec,io,pypdf,scipy.io
b=fsspec.open("https://zenodo.org/api/records/192684/files/description.pdf/content").open().read()
for p in pypdf.PdfReader(io.BytesIO(b)).pages: print(p.extract_text())
b=fsspec.open("https://zenodo.org/api/records/192684/files/sequence.mat/content").open().read()
m=scipy.io.loadmat(io.BytesIO(b)); print({k:(getattr(v,'shape',v)) for k,v in m.items()}); 
for k,v in m.items():
    if hasattr(v,'shape'): print(k,v.dtype,v[:3])
E
v/bin/python -I desc.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/mk.py", line 11, in <module>
    with ThreadPoolExecutor(3) as p: R=dict(zip(range(1,14),p.map(one,range(1,14))))
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 619, in result_iterator
    yield _result_or_cancel(fs.pop())
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 317, in _result_or_cancel
    return fut.result(timeout)
           ^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 456, in result
    return self.__get_result()
           ^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 401, in __get_result
    raise self._exception
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/thread.py", line 59, in run
    result = self.fn(*self.args, **self.kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/mk.py", line 7, in one
[... 40 more lines not kept]
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/fsspec/implementations/http.py", line 447, in _info
    await _file_info(
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/fsspec/implementations/http.py", line 865, in _file_info
    r.raise_for_status()
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/aiohttp/client_reqrep.py", line 842, in raise_for_status
    raise ClientResponseError(
aiohttp.client_exceptions.ClientResponseError: 429, message='TOO MANY REQUESTS', url='https://zenodo.org/api/records/192684/files/description.pdf/content'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/tmp/claude-1001/desc.py", line 2, in <module>
    b=fsspec.open("https://zenodo.org/api/records/192684/files/description.pdf/content").open().read()
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/fsspec/core.py", line 147, in open
    return self.__enter__()
           ^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/fsspec/core.py", line 105, in __enter__
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; curl -sS -m 30 -D - -o /dev/null https://zenodo.org/api/records/192684 | grep -i -E "HTTP|ratelimit|retry"; curl -sS -m 30 -D - -o /dev/null -r 0-10 https://zenodo.org/api/records/192684/files/sequence.mat/content | grep -i -E "HTTP|ratelimit|retry"; grep -n "429\|retry" -ri docs/archives/*.md | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > io_.py <<'E'
import fsspec,time,hashlib
def get(rec,key,tries=6):
    fs=fsspec.filesystem("http",client_kwargs={})
    for i in range(tries):
        try: return fs.cat_file(f"https://zenodo.org/api/records/{rec}/files/{key}/content")
        except Exception as e:
            print('retry',key,repr(e)[:100]); time.sleep(62)
    raise RuntimeError(key)
E
cat > t1.py <<'E'
import sys,time; sys.path.insert(0,'.')
from io_ import get
import hashlib,io,pypdf,scipy.io,zipfile,pickle
b=get(192684,'description.pdf')
for p in pypdf.PdfReader(io.BytesIO(b)).pages: print(p.extract_text())
m=scipy.io.loadmat(io.BytesIO(get(192684,'sequence.mat')))
for k,v in m.items(): print(k,getattr(v,'shape',v), getattr(v,'dtype',''))
pickle.dump({k:v for k,v in m.items() if hasattr(v,'shape')},open('seq.pkl','wb'))
t=time.time(); b=get(5831826,'subject01.zip'); print('dl s',time.time()-t,len(b),hashlib.md5(b).hexdigest())
z=zipfile.ZipFile(io.BytesIO(b))
pickle.dump({i.filename:z.read(i) for i in z.infolist() if i.filename.endswith(('.vmrk','.vhdr'))},open('mk1.pkl','wb'))
E
v/bin/python t1.py
```

```
retry description.pdf ClientResponseError(RequestInfo(url=URL('https://zenodo.org/api/records/192684/files/description.pdf
Freiburg, Dec. 5, 2016
Information about the Datasets
Two studies are available in this data collection. An EEG experiment utilizing visual ERPs with
N=13 healthy subjects was conducted in addition to a smaller study with N=5 subjects performing
both an auditory and a visual ERP paradigm. They were both recorded at the Brain-State Decoding
Lab at University of Freiburg headed by Dr. Michael Tangermann. Details about the study are
available in:
Hübner D, Verhoeven T, Schmid K, Müller K-R, Tangermann M and Kindermans P-J. 
Learning from Label Proportions in Brain-Computer Interfaces: Online Unsupervised 
Learning with Guarantees. PLOS ONE. 2017. To appear.
We kindly ask you to cite this paper if you use the data. All subjects gave their written consent and
the study was approved by the Ethics Committee of the University Medical Center Freiburg.
Dataset 1: Online Visual ERP Experiment (N=13)
The data of the online study is split into the files 'online_study_1-7.zip'
and 'online_study_8-13.zip', containing the  EEG data of subjects 1-7
and subject 8-13, respectively. The individual datasets are called S1.mat
until  S13.mat.  Data  for  each  subject  was  bandpassed  filtered,  sub-
sampled  to  100  Hz  and  epochs  were  extracted.  12852  epochs  are
available for each subject. The subjects performed a visual spelling task
[... 41 more lines not kept]
```

**Agent**

One whole file takes 93 s on a single connection and its MD5 matches. I'll test whether parallel connections help before fetching the rest. Meanwhile I'm looking at the marker codes.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > m2.py <<'E'
import pickle,re,collections,numpy as np
R={k:v.decode('utf8','replace') for k,v in pickle.load(open('mk1.pkl','rb')).items()}
C=collections.Counter()
for k,t in R.items():
    if k.endswith('vmrk'):
        for a,b,c in re.findall(r'^Mk\d+=([^,]*),([^,]*),(\d+)',t,re.M): C[a+'|'+b]+=1
print({k:v for k,v in sorted(C.items())})
t=R['subject01/matrixSpeller_Block1_Run1.vmrk']
L=re.findall(r'^Mk\d+=([^,]*),([^,]*),(\d+)',t,re.M)
print([l for l in L if not re.search(r'S[12]\d\d',l[1])][:12])
print(L[-20:])
for k in sorted(x for x in R if x.endswith('vmrk'))[:4]:
    L=re.findall(r'^Mk\d+=([^,]*),([^,]*),(\d+)',R[k],re.M)
    print(k,[ (l[1],l[2]) for l in L if l[1] not in('O  1','S 21','S 22') and not re.search(r'S[12]\d\d',l[1])])
# trials: gaps
    ev=[(l[1],int(l[2])) for l in L if l[1] in('S 21','S 22')]
    p=np.array([e[1] for e in ev]); g=np.diff(p); i=np.where(g>1000)[0]; print(len(ev),i+1,g[i], collections.Counter(g[g<1000]).most_common(6))
    o=np.array([int(l[2]) for l in L if l[1]=='O  1']); print(len(o),np.sum(np.diff(o)>1000), (o[None]-p[:,None]).__abs__().min(1)[:20])
s=pickle.load(open('seq.pkl','rb'))['sequence'].ravel(); print(np.unique(s,return_counts=True),s[:68])
E
v/bin/python m2.py
```

```
{'DC Correction|': 1, 'New Segment|': 27, 'Optic|O  1': 12883, 'Stimulus|S 10': 27, 'Stimulus|S 21': 6048, 'Stimulus|S 22': 6804, 'Stimulus|S101': 192, 'Stimulus|S102': 48, 'Stimulus|S104': 48, 'Stimulus|S106': 48, 'Stimulus|S107': 240, 'Stimulus|S109': 96, 'Stimulus|S110': 96, 'Stimulus|S111': 96, 'Stimulus|S112': 144, 'Stimulus|S113': 48, 'Stimulus|S115': 48, 'Stimulus|S116': 96, 'Stimulus|S117': 96, 'Stimulus|S119': 96, 'Stimulus|S120': 96, 'Stimulus|S121': 48, 'Stimulus|S122': 48, 'Stimulus|S124': 336, 'Stimulus|S125': 48, 'Stimulus|S126': 240, 'Stimulus|S127': 144, 'Stimulus|S129': 48, 'Stimulus|S130': 48, 'Stimulus|S131': 48, 'Stimulus|S132': 48, 'Stimulus|S134': 48, 'Stimulus|S135': 384, 'Stimulus|S137': 48, 'Stimulus|S201': 2832, 'Stimulus|S202': 2976, 'Stimulus|S203': 5745, 'Stimulus|S204': 2976, 'Stimulus|S205': 5697, 'Stimulus|S206': 2976, 'Stimulus|S207': 2784, 'Stimulus|S208': 5811, 'Stimulus|S209': 2928, 'Stimulus|S210': 2928, 'Stimulus|S211': 2928, 'Stimulus|S212': 2880, 'Stimulus|S213': 2976, 'Stimulus|S214': 5781, 'Stimulus|S215': 2976, 'Stimulus|S216': 2928, 'Stimulus|S217': 2928, 'Stimulus|S218': 5757, 'Stimulus|S219': 2928, 'Stimulus|S220': 2928, 'Stimulus|S221': 2976, 'Stimulus|S222': 2976, 'Stimulus|S223': 5709, 'Stimulus|S224': 2688, 'Stimulus|S225': 2976, 'Stimulus|S226': 2784, 'Stimulus|S227': 2880, 'Stimulus|S228': 5718, 'Stimulus|S229': 2976, 'Stimulus|S230': 2976, 'Stimulus|S231': 2976, 'Stimulus|S232': 2976, 'Stimulus|S233': 5775, 'Stimulus|S234': 2976, 'Stimulus|S235': 2640, 'Stimulus|S236': 5655, 'Stimulus|S237': 2976, 'Stimulus|S238': 5808, 'Stimulus|S239': 3024, 'Stimulus|S240': 3024, 'Stimulus|S241': 3024, 'Stimulus|S242': 3024}
[('New Segment', '', '1'), ('Optic', 'O  1', '338'), ('Stimulus', 'S 21', '5582'), ('Optic', 'O  1', '5626'), ('Stimulus', 'S 21', '5850'), ('Optic', 'O  1', '5926'), ('Stimulus', 'S 21', '6102'), ('Optic', 'O  1', '6160'), ('Stimulus', 'S 21', '6352'), ('Optic', 'O  1', '6427'), ('Stimulus', 'S 21', '6602')
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > sp.py <<'E'
import requests,time,sys
from concurrent.futures import ThreadPoolExecutor
def g(n):
    t=time.time(); r=requests.get("https://zenodo.org/api/records/5831826/files/subject02.zip/content",headers={'Range':f'bytes={n*25000000}-{(n+1)*25000000-1}'}); return len(r.content)/(time.time()-t)/1e6
for k in (1,4):
    t=time.time()
    with ThreadPoolExecutor(k) as p: v=list(p.map(g,range(k)))
    print(k,[round(x,2) for x in v],'total MB/s',k*25/(time.time()-t))
E
v/bin/python sp.py
```

```
1 [1.05] total MB/s 1.0519539503691093
4 [1.02, 2.09, 1.19, 1.09] total MB/s 4.091090970499822
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sS -m 60 -L "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0033758&type=manuscript" -o em.xml; ls -la em.xml; v/bin/python - <<'E'
import re
t=open('em.xml',encoding='utf8').read()
b=t[t.find('<body'):t.find('</body')]
b=re.sub(r'<(inline-formula|disp-formula)[^>]*>.*?</\1>',lambda m:' [EQ '+' '.join(re.sub('<[^>]+>',' ',m.group(0)).split())+'] ',b,flags=re.S)
b=re.sub(r'</?(p|title|sec)[^>]*>','\n',b); b=re.sub('<[^>]+>','',b); b=re.sub(r'\n\s*\n+','\n',b)
i=b.find('Methods'); print(len(b)); 
import textwrap
for k in ['initiali','bias','regulari','EM iteration','iterations','log likelihood','Expectation','pre-process','preprocess','classifiers']:
    print('==',k,[m.start() for m in re.finditer(k,b)][:20])
open('em.txt','w').write(b)
E
grep -n "" em.txt | cut -c1-1500 | sed -n 20,110p
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > zl.py <<'E'
import fsspec,zipfile
for k in ('online_study_1-7.zip','offline_visual.zip','offline_auditory.zip'):
    f=fsspec.open(f"https://zenodo.org/api/records/192684/files/{k}/content",block_size=2**20).open()
    z=zipfile.ZipFile(f)
    for i in z.infolist(): print(k,i.filename,i.file_size,i.compress_size,i.header_offset)
    with z.open(z.infolist()[-1]) as g: print(g.read(120))
E
v/bin/python zl.py
```

```
online_study_1-7.zip S1.mat 277396471 277396471 0
online_study_1-7.zip S2.mat 277599549 277599549 277396507
online_study_1-7.zip S3.mat 277595704 277595704 554996092
online_study_1-7.zip S4.mat 277680222 277680222 832591832
online_study_1-7.zip S5.mat 277271685 277271685 1110272090
online_study_1-7.zip S6.mat 277514470 277514470 1387543811
online_study_1-7.zip S7.mat 277644834 277644834 1665058317
b'MATLAB 5.0 MAT-file, Platform: GLNXA64, Created on: Mon Dec  5 14:00:58 2016                                        \x00\x00\x00\x00'
offline_visual.zip T1_v.mat 213419188 213419188 0
offline_visual.zip T2_v.mat 213112690 213112690 213419226
offline_visual.zip T3_v.mat 213088297 213088297 426531954
offline_visual.zip T4_v.mat 213219306 213219306 639620289
offline_visual.zip T5_v.mat 213333833 213333833 852839633
b'MATLAB 5.0 MAT-file, Platform: GLNXA64, Created on: Mon Dec  5 15:27:45 2016                                        \x00\x00\x00\x00'
offline_auditory.zip T1_a.mat 331707879 331707879 0
offline_auditory.zip T2_a.mat 331370988 331370988 331707917
offline_auditory.zip T3_a.mat 330837350 330837350 663078943
offline_auditory.zip T4_a.mat 331186752 331186752 993916331
offline_auditory.zip T5_a.mat 331456668 331456668 1325103121
b'MATLAB 5.0 MAT-file, Platform: GLNXA64, Created on: Mon Dec  5 15:24:37 2016                                        \x00\x00\x00\x00'
[... 1 more lines not kept]
```

**Agent**

Next, a parallel downloader that saves only derived data at 100 Hz. I'm also reading the EM methods and equations.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
b=open('em.txt').read()
print(b[16300:23200]); print("#########"); print(b[23200:32000])
E
```

```
rials and Methods
Preprocessing
Preprocessing is an essential part of a BCI system. However, this work focuses on the underlying classifier and not on the preprocessing. For this reason, and in order to reduce computational requirements, preprocessing is kept to a minimum and no subject specific parameters were used in our experiments.
The EEG is processed character by character, allowing the system to be applied online. The preprocessing consists of the following simple steps:
Application of a Common Average Reference filter [26].
Apply a bandpass filter with lower and upper cutoff frequencies of 0.5 Hz and 15 Hz respectively.
Normalization of each EEG channel to zero mean and unit variance.
Dimensionality reduction by subsampling the data by a factor 6. For each of the channels, we retain 10 samples per intensification. These samples are centered at the expected time step of the P300.
Addition of a bias term to the data.
These steps yield a 641 and a 101 dimensional feature vector for each intensification on the BCI Competition datasets and the Akimpech dataset respectively. Please note that the bias term is counted as a feature. The incorporation of this bias term into the preprocessing stage simplifies the discussion of the classifier used in this work (see later).
The Basic Classifier
In this work we have employed a basic linear classifier which is closely related to Bayesian linear regression (BLR) [24], BLDA [24], [27] and FLD [23], [24]. The classifier is defined by the following assumptions: [EQ ]  [EQ ]  [EQ ]  [EQ ] In this model,  [EQ ]  gives us the prior probability of a positive example, i.e. a P300 wave. The prior on the weight vector  [EQ ]  is a multivariate Gaussian distribution with zero mean and isotropic variance. This equals the assumption made by BLDA and the Bayesian formulation of ridge regression. The idea behind this prior is that we add regularization by keeping the weights in the weight vector small and as such the model complexity low.
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
b=open('em.txt').read()
print(b[32000:39800]); print("#########"); print(b[45300:47200]); print(b[50800:53400])
import re
x=open('em.xml',encoding='utf8').read()
print(re.findall(r'<disp-formula.*?</disp-formula>',x,re.S)[:3])
E
curl -sS -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3319551/fullTextXML" | head -c 300; curl -sS -L -m 60 "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0033758&type=printable" -o em.pdf; ls -la em.pdf; v/bin/python -c "
import pypdf
r=pypdf.PdfReader('em.pdf')
for p in r.pages[3:7]: print(p.extract_text()[:7000]); print('=====')"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c3aeef3-0640-4186-a0c3-86e452d1deb5/tool-results/bz72mxlkv.txt; head -c 25000 $F | tail -c 23000 | fold -w 3000
```

```
Our goal with this setup was to find out what performance can be expected from our method when we pose no limits on the online applicability of our system. We used 10 groups to compute the mean of the results. In each group, we had 10 couples of classifiers, one initialized with  [EQ ]  the other one with  [EQ ]  as described above. From each group we selected only one classifier, the one with the highest data log likelihood, to make the predictions, yielding 10 spellers for the final evaluation.
OFF-US-T: Increasing the Amount of Unlabeled Data
The second experiment was designed to show how the performance on the test set can be improved by increasing the amount unlabeled data from previous sessions. The setup is almost completely analogous to the first one, the only difference is that the unsupervised training algorithm now uses both the train and test set. The speller initialization and selection procedure is analogous to the experiment above.
ON-US-T: A Non-adaptive but Unsupervised Online System
The first online experiment uses a classifier OFF-US which is trained unsupervisedly on the train set and tested on unseen data from the same subject. In these experiments we used 15 repetitions per character to do the initial training. Training was done using 10 groups of classifiers. After the training of the classifiers, we chose 1 classifier from each group based on the data log likelihood obtained on the train set. These classifiers were then evaluated on the test set. The importance of this experiment lies in the fact that creating the unlabeled data is easy. One can then simply use the speller. When we are able to use the unseen data to build an (initial) classifier with good performance we can start spelling without a new calibration procedure.
OA-US-T: Improving the Online Spelling Trough Adaptation
Our second experiment re-uses the classifiers from the ON-US-T experiment. This online experiment is representative of repeated usage of the speller. A previous ses
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dl.py <<'E'
# derived epochs at 100 Hz per subject: filter readings x {optic, software markers}; nothing raw is stored
import sys,time,io,zipfile,re,hashlib,numpy as np,os
sys.path.insert(0,'.')
from io_ import get
from scipy.signal import cheby2,lfilter,filtfilt
FILT={'i':(20,False),'ii':(50,False),'iii':(20,True)}
def markers(t): return [(b,int(c)) for a,b,c in re.findall(r'^Mk\d+=([^,]*),([^,]*),(\d+)',t,re.M)]
def sub(s):
    t0=time.time(); b=get(5831826,f'subject{s:02d}.zip'); t1=time.time(); md=hashlib.md5(b).hexdigest()
    z=zipfile.ZipFile(io.BytesIO(b)); names=z.namelist()
    ev=[];E={(k,m):[] for k in FILT for m in 'os'}
    for bl in (1,2,3):
        for r in range(1,10):
            st=f'subject{s:02d}/matrixSpeller_Block{bl}_Run{r}'
            if st+'.eeg' not in names: print('MISSING',st); continue
            L=markers(z.read(st+'.vmrk').decode('utf8','replace')); h=z.read(st+'.vhdr').decode('utf8','replace')
            ch=re.findall(r'^Ch\d+=([^,]*),[^,]*,([\d.]+)',h,re.M)
            x=np.frombuffer(z.read(st+'.eeg'),'<i2').reshape(-1,len(ch))
            keep=[i for i,(n,_) in enumerate(ch) if not n.startswith(('x_','EOG'))]
            x=x[:,keep]*np.array([float(ch[i][1]) for i in keep])
            opt=np.array([p for d,p in L if d=='O  1']); cur=None; evs=[]
            for d,p in L:
                if d in('S 21','S 22'): cur=[int(d[1:])-20,p,-1,[]]; evs.append(cur)
                elif re.match(r'S[12]\d\d',d) and cur is not None:
                    k=int(d[1:]); cur[3].append(k%100)
                    if k<200: cur[2]=k%100
            for c in evs:
                a=opt[opt>c[1]]; m=np.zeros(42,bool); m[[q-1 for q in c[3]]]=1
                ev.append((bl,r,c[0],c[1],a[0] if len(a) else -1,c[2],m))
            p=np.array([[e[1],e[4]] for e in ev[-len(evs):]])-1
            for k,(att,two) in FILT.items():
                B,A=cheby2(3,att,[.5/500,8/500],'bandpass')
                y=(filtfilt if two else lfilter)(B,A,x,axis=0)
                for j,m in enumerate('so'):
                    idx=p[:,j][:,None]+np.arange(-200,701,10)
                    e=y[np.clip(idx,0,len(y)-1)]; e-=e[:,:21].mean(1,keepdims=True); E[k,m].append(e.astype('f4'))
    np.savez(f'ev{s}.npz',bl=[e[0] for e in ev],run=[e[1] for e in ev],seq=[e[2] for e in ev],sw=[e[3] for e in ev],op=[e[4] for e in ev],tgt=[e[5] for e in ev],stim=np.array([e[6] for e in ev]),ch=[ch[i][0] for i in keep])
    for (k,m),v in E.items(): np.save(f'ep_{s}_{k}_{m}.npy',np.concatenate(v))
    print(s,len(ev),md,'dl %.0f proc %.0f'%(t1-t0,time.time()-t1),flush=True)
if __name__=='__main__':
    for s in map(int,sys.argv[1:]): sub(s)
E
(OPENBLAS_NUM_THREADS=1 v/bin/python dl.py 1 & OPENBLAS_NUM_THREADS=1 v/bin/python dl.py 11 & OPENBLAS_NUM_THREADS=1 v/bin/python dl.py 6 & wait); free -g | head -2; date -u
```

```
11 12852 2a41c67fe3ef1c03fdae730f8ffdfb36 dl 71 proc 9
1 12852 24ab766073e777484dc74592e83b7396 dl 111 proc 9
MISSING subject06/matrixSpeller_Block2_Run1
MISSING subject06/matrixSpeller_Block2_Run2
MISSING subject06/matrixSpeller_Block2_Run3
MISSING subject06/matrixSpeller_Block2_Run4
MISSING subject06/matrixSpeller_Block2_Run5
MISSING subject06/matrixSpeller_Block2_Run6
MISSING subject06/matrixSpeller_Block2_Run7
MISSING subject06/matrixSpeller_Block2_Run8
MISSING subject06/matrixSpeller_Block2_Run9
6 8568 17739017a793b790186d7abc0a2c24c4 dl 134 proc 6
               total        used        free      shared  buff/cache   available
Mem:              15           1           7           0           7          14
Sun Dec 27 11:15:55 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; export OPENBLAS_NUM_THREADS=1; (v/bin/python dl.py 2 3 & v/bin/python dl.py 4 5 & v/bin/python dl.py 7 8 & v/bin/python dl.py 9 10 & v/bin/python dl.py 12 13 & wait); date -u; free -g | head -2
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import pypdf,re
r=pypdf.PdfReader('em.pdf')
t='\n'.join(p.extract_text() for p in r.pages)
i=t.find('A! ~TT(z)'); i=t.find('Formally this becomes'); print(t[i:i+3800])
for k in ['is drawn from','to a maximum of','special initialization','resetting the bad','weight vector is reset']:
    for m in re.finditer(k,t): print('==',k,':',t[max(0,m.start()-500):m.start()+900])
E
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > l6.py <<'E'
import fsspec,zipfile
z=zipfile.ZipFile(fsspec.open("https://zenodo.org/api/records/5831826/files/subject06.zip/content",block_size=2**20).open())
for i in sorted(z.infolist(),key=lambda i:i.filename): print(i.filename,i.file_size,i.CRC,i.date_time)
E
v/bin/python l6.py
```

```
12 12852 73edf0c6d76e067a4cd9b0a661e6a7db dl 71 proc 10
4 12852 6490cb0441a7cc272912940828ec306f dl 78 proc 10
2 12852 2d7ba94cfb8ffb81d499a15fe3c12afd dl 86 proc 10
13 12852 6905007c2d4f3fd47b090e2bf4d67e17 dl 57 proc 10
7 12852 452f1b2ee1344c06779409108c26ac26 dl 144 proc 10
9 12852 9ffdaf1bea680fd3d1009d6c0c7cc016 dl 148 proc 10
5 12852 4ab9046c13afe8f721361ec8ccef073a dl 73 proc 9
3 12852 a3402104af491c4e54ae9fe210cb3a5e dl 101 proc 9
10 12852 390425c8bf4fecb001efcecd67e8bab5 dl 67 proc 9
8 12852 33b237dc964c7785a3c9cfabe5fcb6b7 dl 84 proc 9
Sun Dec 27 11:20:10 UTC 2026
               total        used        free      shared  buff/cache   available
Mem:              15           1           4           0          10          14
Shell cwd was reset to
```

```
Formally this becomes: A! ~TT(z) : p( ~TT(z)Dz)~1. The updated weight
vector is actually a sum over all possible ridge regression classifiers,
weighted by the probability that the labels ~TT(z), which were used
in the training, are correct given wp. This brings us back to the
standard supervised training procedure: if z is given (we know the
ground truth, the correct labels T) and we use the update
equation, we obtain ridge regression.
The update for b is as follows:
b{1~v XK
zn~1
p(zn DXn,wp,bp)(xn,r,kw{~ttn,r,k)2wn,r,k :
The updated value for b{1 is again a weighted average. It is the
mean squared error between the predicted (regression) output and
the target labels, weighted by the probability that those target
labels are correct given the current classifier.
The interaction between b and w is easy to see when we
consider a single assignment of target labels. For such a specific
assignment w will be the weight vector which minimizes b{1.A
small value for b{1 indicates that the class conditional Gaussian
distributions are sharply peaked. This will in turn result in a high
[... 169 more lines not kept]
```

```
subject06/ 0 0 (2022, 1, 9, 18, 30, 14)
subject06/block_without_optical/ 0 0 (2022, 1, 9, 18, 30, 14)
subject06/block_without_optical/matrixSpeller_Block2_Run1.eeg 13214920 4227596146 (2016, 9, 12, 11, 3, 26)
subject06/block_without_optical/matrixSpeller_Block2_Run1.vhdr 6594 603073811 (2016, 9, 12, 11, 3, 26)
subject06/block_without_optical/matrixSpeller_Block2_Run1.vmrk 214290 3074282697 (2022, 1, 9, 18, 30, 14)
subject06/block_without_optical/matrixSpeller_Block2_Run2.eeg 13219360 1095116765 (2016, 9, 12, 11, 6, 56)
subject06/block_without_optical/matrixSpeller_Block2_Run2.vhdr 6594 2356522450 (2016, 9, 12, 11, 6, 56)
subject06/block_without_optical/matrixSpeller_Block2_Run2.vmrk 214292 2294159136 (2022, 1, 9, 18, 30, 14)
subject06/block_without_optical/matrixSpeller_Block2_Run3.eeg 13200120 3019317899 (2016, 9, 12, 11, 13, 48)
subject06/block_without_optical/matrixSpeller_Block2_Run3.vhdr 6594 3075331222 (2016, 9, 12, 11, 13, 48)
subject06/block_without_optical/matrixSpeller_Block2_Run3.vmrk 214286 1767639413 (2022, 1, 9, 18, 30, 14)
subject06/block_without_optical/matrixSpeller_Block2_Run4.eeg 13220840 1305568303 (2016, 9, 12, 11, 17, 46)
subject06/block_without_optical/matrixSpeller_Block2_Run4.vhdr 6594 3766892266 (2016, 9, 12, 11, 17, 46)
subject06/block_without_optical/matrixSpeller_Block2_Run4.vmrk 214281 403039583 (2022, 1, 9, 18, 30, 14)
subject06/block_without_optical/matrixSpeller_Block2_Run5.eeg 13257840 3155379854 (2016, 9, 12, 11, 26, 8)
subject06/block_without_optical/matrixSpeller_Block2_Run5.vhdr 6594 495486165 (2019, 12, 9, 16, 28, 58)
subject06/block_without_optical/matrixSpeller_Block2_Run5.vmrk 200064 2915748730 (2022, 1, 9, 18, 30, 14)
subject06/block_without_optical/matrixSpeller_Block2_Run6.eeg 13220840 1504291659 (2016, 9, 12, 11, 29, 50)
subject06/block_without_optical/matrixSpeller_Block2_Run6.vhdr 7417 925559126 (2016, 9, 12, 11, 29, 50)
subject06/block_without_optical/matrixSpeller_Block2_Run6.vmrk 200046 1133100374 (2022, 1, 9, 18, 3
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > d6.py <<'E'
import sys,io,zipfile,re,numpy as np,collections,pickle
sys.path.insert(0,'.')
from io_ import get
from dl import markers
z=zipfile.ZipFile(io.BytesIO(get(5831826,'subject06.zip')))
out={}
for d in ['','block_without_optical/']:
  for b in (1,2,3):
    for r in range(1,10):
        st=f'subject06/{d}matrixSpeller_Block{b}_Run{r}'
        if st+'.eeg' not in z.namelist(): continue
        L=markers(z.read(st+'.vmrk').decode('utf8','replace')); h=z.read(st+'.vhdr').decode('utf8','replace')
        ch=re.findall(r'^Ch\d+=([^,]*),[^,]*,([\d.]+)',h,re.M); x=np.frombuffer(z.read(st+'.eeg'),'<i2').reshape(-1,len(ch))
        sw=np.array([p for d_,p in L if d_ in('S 21','S 22')]); op=np.array([p for d_,p in L if d_=='O  1'])
        o=x[:,[c[0] for c in ch].index('x_Optic')].astype(float)
        dl=np.array([ (op[op>s][0]-s) if (op>s).any() else 9999 for s in sw])
        print(st[10:],len(sw),len(op),'delay med %.0f min %.0f max %.0f'%(np.median(dl),dl.min(),dl.max()),'optic range',o[5000:].min(),o[5000:].max(),'others',{k:v for k,v in collections.Counter(d_ for d_,p in L).items() if not re.match(r'S[12]\d\d',k)})
        out[st]=dict(x=x,ch=ch,L=L)
pickle.dump({k:v for k,v in out.items() if 'Block2' in k},open('s6b2.pkl','wb'))
E
v/bin/python d6.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dly.py <<'E'
import numpy as np
for s in range(1,14):
    e=np.load(f'ev{s}.npz'); d=e['op']-e['sw']
    k=e['bl']*10+e['run']; bad=(d<0)|(d>200)
    print(s,len(d),'delay p1/50/99/max',np.percentile(d,[1,50,99]),d.max(),'n<0|>200',bad.sum(),'sd',round(d[~bad].std(),1),{int(q):int(bad[k==q].sum()) for q in np.unique(k) if bad[k==q].sum()}, 'per run med range',min(np.median(d[k==q]) for q in np.unique(k)),max(np.median(d[k==q]) for q in np.unique(k)))
    print('   tgt marker -1:',(e['tgt']<0).sum(),'n targets',(e['tgt']>0).sum(),'sym/event',np.unique(e['stim'].sum(1),return_counts=True))
q=np.load('ev1.npz'); import pickle; sq=pickle.load(open('seq.pkl','rb'))['sequence'].ravel()
for s in (1,11,5): print(s,(np.load(f'ev{s}.npz')['seq']==sq).mean())
E
v/bin/python dly.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > ref.py <<'E'
# authors' epoched file (range request inside a stored zip member); saved as float32 for development only
import requests,sys,io,scipy.io,numpy as np
off={1:0,6:1387543811,11:None}; s=int(sys.argv[1]); size={1:277396471,6:277514470}[s]
from concurrent.futures import ThreadPoolExecutor
u="https://zenodo.org/api/records/192684/files/online_study_1-7.zip/content"
a0=off[s]; hd=requests.get(u,headers={'Range':f'bytes={a0}-{a0+29}'}).content
n=int.from_bytes(hd[26:28],'little')+int.from_bytes(hd[28:30],'little'); st=a0+30+n
E=np.linspace(0,size,5).astype(int)
with ThreadPoolExecutor(4) as p: b=b''.join(p.map(lambda i:requests.get(u,headers={'Range':f'bytes={st+E[i]}-{st+E[i+1]-1}'}).content,range(4)))
m=scipy.io.loadmat(io.BytesIO(b)); print({k:getattr(v,'shape',v) for k,v in m.items()}); 
k=[q for q in m if not q.startswith('__')]; print(k)
d=m
if k==['epo'] or len(k)==1:
    r=m[k[0]][0,0]; print(r.dtype); d={f:r[f] for f in r.dtype.names}
print(d['t'].ravel()[:3],d['t'].ravel()[-3:],[c[0] for c in d['clab'].ravel()])
np.savez(f'ref{s}.npz',x=d['x'].astype('f4'),y=d['y'],stim=d['stimuli'],t=d['t'].ravel(),ch=[c[0] for c in d['clab'].ravel()])
E
(v/bin/python ref.py 1 & v/bin/python ref.py 6 & wait)
```

```
matrixSpeller_Block1_Run1 476 484 delay med 59 min 41 max 77 optic range -32743.0 -32714.0 others {'': 1, 'O  1': 484, 'S 21': 224, 'S 22': 252, 'S 11': 7, 'S 10': 1}
matrixSpeller_Block1_Run2 476 484 delay med 57 min 25 max 77 optic range -32746.0 -32719.0 others {'': 2, 'O  1': 484, 'S 22': 252, 'S 21': 224, 'S 11': 7, 'S 10': 1}
matrixSpeller_Block1_Run3 476 484 delay med 60 min 41 max 76 optic range -32749.0 -32722.0 others {'': 1, 'O  1': 484, 'S 21': 224, 'S 22': 252, 'S 11': 7, 'S 10': 1}
matrixSpeller_Block1_Run4 476 474 delay med 59 min 24 max 808 optic range -32761.0 -32734.0 others {'': 1, 'O  1': 474, 'S 21': 224, 'S 22': 252, 'S 10': 1}
matrixSpeller_Block1_Run5 476 477 delay med 59 min 24 max 77 optic range -32765.0 -32735.0 others {'': 1, 'O  1': 477, 'S 21': 224, 'S 22': 252, 'S 10': 1}
matrixSpeller_Block1_Run6 476 477 delay med 58 min 25 max 77 optic range -32764.0 -32735.0 others {'': 1, 'O  1': 477, 'S 22': 252, 'S 21': 224, 'S 10': 1}
matrixSpeller_Block1_Run7 476 477 delay med 59 min 40 max 77 optic range -32766.0 -32738.0 others {'': 1, 'O  1': 477, 'S 22': 252, 'S 21': 224, 'S 10': 1}
matrixSpeller_Block1_Run8 476 477 delay med 59 min 56 max 76 optic range -32768.0 -32743.0 others {'': 1, 'O  1': 477, 'S 21': 224, 'S 22': 252, 'S 10': 1}
matrixSpeller_Block1_Run9 476 477 delay med 58 min 39 max 75 optic range -32768.0 -32739.0 others {'': 1, 'O  1': 477, 'S 22': 252, 'S 21': 224, 'S 10': 1}
matrixSpeller_Block3_Run1 476 484 delay med 59 min 24 max 76 optic range -32768.0 -32757.0 others {'': 1, 'O  1': 484, 'S 21': 224, 'S 22': 252, 'S 51': 3, 'S 50': 4, 'S 10': 1}
matrixSpeller_Block3_Run2 476 484 delay med 60 min 41 max 76 optic range -32768.0 -32757.0 others {'': 1, 'O  1': 484, 'S 22': 252, 'S 21': 224, 'S 50': 7, 'S 10': 1}
matrixSpeller_Block3_Run3 476 484 delay med 67 min 41 max 76 optic range -32768.0 -32758.0 others {'': 1, 'O  1': 484, 'S 21': 224, 'S 22': 252, 'S 50': 7, 'S 10': 1}
matrixSpeller_Block3_Run4 476 484 delay med 60 min
[... 15 more lines not kept]
```

```
1 12852 delay p1/50/99/max [26.   58.   75.49] 308 n<0|>200 1 sd 11.3 {32: 1} per run med range 42.0 73.0
   tgt marker -1: 9828 n targets 3024 sym/event (array([12]), array([12852]))
2 12852 delay p1/50/99/max [41. 59. 76.] 137 n<0|>200 0 sd 9.4 {} per run med range 57.0 73.0
   tgt marker -1: 9828 n targets 3024 sym/event (array([12]), array([12852]))
3 12852 delay p1/50/99/max [41. 59. 76.] 324 n<0|>200 1 sd 9.6 {15: 1} per run med range 58.0 73.0
   tgt marker -1: 9828 n targets 3024 sym/event (array([12]), array([12852]))
4 12852 delay p1/50/99/max [41. 59. 76.] 77 n<0|>200 0 sd 9.6 {} per run med range 57.0 73.0
   tgt marker -1: 9828 n targets 3024 sym/event (array([12]), array([12852]))
5 12852 delay p1/50/99/max [33.61 59.   76.  ] 77 n<0|>200 0 sd 10.6 {} per run med range 43.0 73.0
   tgt marker -1: 9828 n targets 3024 sym/event (array([12]), array([12852]))
6 8568 delay p1/50/99/max [40. 59. 76.] 808 n<0|>200 3 sd 10.3 {14: 3} per run med range 57.0 73.0
   tgt marker -1: 6552 n targets 2016 sym/event (array([12]), array([8568]))
7 12852 delay p1/50/99/max [41. 59. 76.] 92 n<0|>200 0 sd 9.9 {} per run med range 42.0 73.0
   tgt marker -1: 9828 n targets 3024 sym/event (array([12]), array([12852]))
8 12852 delay p1/50/99/max [26. 59. 76.] 87 n<0|>200 0 sd 11.9 {} per run med range 43.0 73.0
   tgt marker -1: 9828 n targets 3024 sym/event (array([12]), array([12852]))
9 12852 delay p1/50/99/max [43. 60. 76.] 77 n<0|>200 0 sd 8.8 {} per run med range 58.0 73.5
   tgt marker -1: 9828 n targets 3024 sym/event (array([12]), array([12852]))
10 12852 delay p1/50/99/max [42. 59. 76.] 809 n<0|>200 6 sd 9.3 {28: 2, 29: 1, 31: 3} per run med range 58.0 74.0
   tgt marker -1: 9828 n targets 3024 sym/event (array([12]), array([12852]))
[... 10 more lines not kept]
```

```
{'__header__': b'MATLAB 5.0 MAT-file, Platform: GLNXA64, Created on: Mon Dec  5 14:29:07 2016', '__version__': '1.0', '__globals__': [], 'epo': (1, 1)}
['epo']
[('fs', 'O'), ('clab', 'O'), ('t', 'O'), ('y', 'O'), ('x', 'O'), ('stimuli', 'O')]
[-190 -180 -170] [680 690 700] [np.str_('C3'), np.str_('C4'), np.str_('CP1'), np.str_('CP2'), np.str_('CP5'), np.str_('CP6'), np.str_('Cz'), np.str_('F10'), np.str_('F3'), np.str_('F4'), np.str_('F7'), np.str_('F8'), np.str_('F9'), np.str_('FC1'), np.str_('FC2'), np.str_('FC5'), np.str_('FC6'), np.str_('Fp1'), np.str_('Fp2'), np.str_('Fz'), np.str_('O1'), np.str_('O2'), np.str_('P10'), np.str_('P3'), np.str_('P4'), np.str_('P7'), np.str_('P8'), np.str_('P9'), np.str_('Pz'), np.str_('T7'), np.str_('T8')]
{'__header__': b'MATLAB 5.0 MAT-file, Platform: GLNXA64, Created on: Mon Dec  5 14:00:27 2016', '__version__': '1.0', '__globals__': [], 'epo': (1, 1)}
['epo']
[('fs', 'O'), ('clab', 'O'), ('t', 'O'), ('y', 'O'), ('x', 'O'), ('stimuli', 'O')]
[-190 -180 -170] [680 690 700] [np.str_('C3'), np.str_('C4'), np.str_('CP1'), np.str_('CP2'), np.str_('CP5'), np.str_('CP6'), np.str_('Cz'), np.str_('F10'), np.str_('F3'), np.str_('F4'), np.str_('F7'), np.str_('F8'), np.str_('F9'), np.str_('FC1'), np.str_('FC2'), np.str_('FC5'), np.str_('FC6'), np.str_('Fp1'), np.str_('Fp2'), np.str_('Fz'), np.str_('O1'), np.str_('O2'), np.str_('P10'), np.str_('P3'), np.str_('P4'), np.str_('P7'), np.str_('P8'), np.str_('P9'), np.str_('Pz'), np.str_('T7'), np.str_('T8')]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > mkall.py <<'E'
import fsspec,zipfile,re,pickle,time,collections
from concurrent.futures import ThreadPoolExecutor
def one(s):
    for a in range(5):
        try:
            z=zipfile.ZipFile(fsspec.open(f"https://zenodo.org/api/records/5831826/files/subject{s:02d}.zip/content",block_size=2**17,cache_type='bytes').open()); d={}
            for i in z.infolist():
                d[i.filename]=(i.file_size,i.date_time,i.CRC)
                if i.filename.endswith('.vmrk'): d[i.filename]=z.read(i).decode('utf8','replace'); time.sleep(1.4)
            return d
        except Exception as e: print(s,'retry',repr(e)[:60]); time.sleep(40)
with ThreadPoolExecutor(3) as p: R=dict(zip(range(1,14),p.map(one,range(1,14))))
pickle.dump(R,open('mk.pkl','wb'))
for s in R:
    print(s,'odd files:',[k for k in R[s] if not re.search(r'subject\d+/matrixSpeller_Block[123]_Run[1-9]\.(eeg|vmrk|vhdr)$',k)][:4])
    for k in sorted(R[s]):
        if k.endswith('.vmrk'):
            q=[b.strip() for b in re.findall(r'^Mk\d+=[^,]*,([^,]*),',R[s][k],re.M)]
            c=collections.Counter(b for b in q if not re.match(r'S[12]\d\d|S 2[12]',b)); c.pop('O  1',0)
            f=''.join({'S 50':'+','S 51':'-'}[b] for b in q if b in('S 50','S 51'))
            print('  ',k.split('_',1)[1][:-5],dict(c),f)
E
cat > cmp.py <<'E'
import numpy as np
for s in (1,6):
    r=np.load(f'ref{s}.npz'); e=np.load(f'ev{s}.npz'); x=r['x']; print(s,x.shape,r['t'][[0,1,-1]])
    ch=list(r['ch']); o=[ch.index(c) for c in e['ch']]
    st=r['stim'].T>0
    if s==6: sel=np.r_[0:4284,8568:12852]
    else: sel=np.arange(12852)
    print('stim equal',(st[sel]==e['stim']).mean(),'y equal',((r['y'][0][sel]>0)==(e['tgt']>0)).mean())
    X=x[:,o][:,:,sel].transpose(2,0,1)
    j=np.arange(0,len(sel),7)
    for k in('i','ii','iii'):
        for m in 'os':
            y=np.load(f'ep_{s}_{k}_{m}.npy',mmap_mode='r')[j]
            for off in (0,1):
                a=y[:,off:off+90]; b=X[j]; print(k,m,off,'r %.4f'%np.corrcoef(a.ravel(),b.ravel())[0,1],'rms diff %.2f of %.2f'%(np.sqrt(((a-b)**2).mean()),b.std()))
E
(v/bin/python mkall.py > mkall.txt 2>&1 & v/bin/python cmp.py & wait); cat mkall.txt; date -u
```

```
1 (90, 31, 12852) [-190 -180  700]
stim equal 1.0 y equal 1.0
i o 0 r 0.3833 rms diff 10.79 of 10.39
i o 1 r 0.4084 rms diff 10.58 of 10.39
i s 0 r -0.0035 rms diff 151.69 of 10.39
i s 1 r -0.0028 rms diff 151.72 of 10.39
ii o 0 r 0.0704 rms diff 11.40 of 10.39
ii o 1 r 0.0777 rms diff 11.37 of 10.39
ii s 0 r -0.0005 rms diff 92.15 of 10.39
ii s 1 r 0.0003 rms diff 92.37 of 10.39
iii o 0 r 0.8065 rms diff 6.14 of 10.39
iii o 1 r 0.8080 rms diff 6.12 of 10.39
iii s 0 r -0.0069 rms diff 29.42 of 10.39
iii s 1 r -0.0067 rms diff 29.52 of 10.39
6 (90, 31, 12852) [-190 -180  700]
stim equal 1.0 y equal 1.0
i o 0 r 0.4867 rms diff 12.00 of 12.36
i o 1 r 0.5178 rms diff 11.65 of 12.36
i s 0 r 0.0011 rms diff 110.12 of 12.36
i s 1 r 0.0013 rms diff 110.26 of 12.36
[... 386 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > fs.py <<'E'
import sys,io,zipfile,re,numpy as np,fsspec
from scipy.signal import cheby2,lfilter,filtfilt,butter,lfilter_zi
from dl import markers
z=zipfile.ZipFile(fsspec.open("https://zenodo.org/api/records/5831826/files/subject01.zip/content",block_size=2**22).open())
st='subject01/matrixSpeller_Block1_Run2'
x=np.frombuffer(z.read(st+'.eeg'),'<i2').reshape(-1,37)*0.1; np.save('raw12.npy',x[:,:32].astype('f4'))
E
v/bin/python fs.py
cat > fs2.py <<'E'
import numpy as np
from scipy.signal import cheby2,lfilter,filtfilt,butter
x=np.load('raw12.npy').astype(float); r=np.load('ref1.npz'); e=np.load('ev1.npz'); sel=np.arange(476,952)
rc=list(r['ch']); ch=list(e['ch']); allc="Fp1 Fp2 F3 F4 C3 C4 P3 P4 O1 O2 F7 F8 T7 T8 P7 P8 Fz Cz Pz EOG FC1 FC2 CP1 CP2 FC5 FC6 CP5 CP6 F9 F10 P9 P10".split()
use=['O1','Cz','Fz','P3','T7']; X=r['x'][:,[rc.index(c) for c in use]][:,:,sel].transpose(2,0,1)
print('baseline mean abs (t<=0) of ref',np.abs(X[:,:20].mean(1)).mean(),'overall sd',X.std())
F=np.fft.rfftfreq(90,.01); P=(np.abs(np.fft.rfft((X-X.mean(1,keepdims=True))*np.hanning(90)[None,:,None],axis=1))**2).mean((0,2)); print('ref spectrum',[(round(f,1),'%.1e'%p) for f,p in zip(F[:40:2],P[:40:2])])
x=x[:,[allc.index(c) for c in use]]; op=e['op'][sel]-1
def ep(y,shift=0,jm=False,base=True):
    if jm: 
        c=np.cumsum(np.vstack([np.zeros((1,y.shape[1])),y]),0); g=lambda i:(c[i+1]-c[i-9])/10
    else: g=lambda i:y[i]
    E=g(op[:,None]+np.arange(-190,701,10)+shift)
    return E
def score(E):
    out=[]
    for f in (lambda q:q, lambda q:q-q.mean(1,keepdims=True), lambda q:q-q[:,:20].mean(1,keepdims=True)): out.append(np.corrcoef(f(E).ravel(),f(X).ravel())[0,1])
    return ' '.join('%.4f'%o for o in out)
res=[]
Wn=np.array([.5,8])/500
for name,(B,A) in {'c3_20':cheby2(3,20,Wn,'bandpass'),'c3_30':cheby2(3,30,Wn,'bandpass'),'c3_40':cheby2(3,40,Wn,'bandpass'),'c3_50':cheby2(3,50,Wn,'bandpass'),'c5_20':cheby2(5,20,Wn,'bandpass'),'c3_10':cheby2(3,10,Wn,'bandpass'),'b3':butter(3,Wn,'bandpass'),'c3_3':cheby2(3,3,Wn,'bandpass')}.items():
    for nm,fn in (('fwd',lfilter),('two',filtfilt)):
        for sub in (0,1):
            y=fn(B,A,x-(x[0] if sub else 0),axis=0); res.append((score(ep(y,0,True)),name,nm,'sub' if sub else ''))
for q in sorted(res,key=lambda a:-float(a[0].split()[1]))[:16]: print(q)
E
v/bin/python fs2.py
```

```
baseline mean abs (t<=0) of ref 7.220757e-08 overall sd 10.625677
ref spectrum [(np.float64(0.0), '1.2e+04'), (np.float64(2.2), '2.0e+04'), (np.float64(4.4), '8.4e+03'), (np.float64(6.7), '5.1e+03'), (np.float64(8.9), '6.0e+03'), (np.float64(11.1), '1.0e+04'), (np.float64(13.3), '9.1e+02'), (np.float64(15.6), '6.4e+01'), (np.float64(17.8), '4.5e+00'), (np.float64(20.0), '1.9e-01'), (np.float64(22.2), '3.5e-03'), (np.float64(24.4), '1.0e-03'), (np.float64(26.7), '5.8e-03'), (np.float64(28.9), '1.3e-02'), (np.float64(31.1), '2.1e-02'), (np.float64(33.3), '2.8e-02'), (np.float64(35.6), '2.1e-02'), (np.float64(37.8), '2.4e-02'), (np.float64(40.0), '2.3e-02'), (np.float64(42.2), '2.3e-02')]
('0.7616 0.9050 0.9290', 'b3', 'two', '')
('0.7616 0.9050 0.9290', 'b3', 'two', 'sub')
('0.6428 0.9014 0.9067', 'c3_3', 'two', '')
('0.6428 0.9014 0.9067', 'c3_3', 'two', 'sub')
('0.7113 0.8508 0.8840', 'c3_10', 'two', '')
('0.7113 0.8508 0.8840', 'c3_10', 'two', 'sub')
('0.4715 0.8162 0.8020', 'c3_3', 'fwd', 'sub')
('0.4701 0.8128 0.7959', 'c3_3', 'fwd', '')
('0.6643 0.7955 0.8321', 'c3_20', 'two', '')
('0.6643 0.7955 0.8321', 'c3_20', 'two', 'sub')
('0.5929 0.7247 0.7507', 'c3_30', 'two', '')
('0.5929 0.7247 0.7507', 'c3_30', 'two', 'sub')
('0.5383 0.6750 0.6757', 'c3_10', 'fwd', 'sub')
('0.5381 0.6749 0.6755', 'c3_10', 'fwd', '')
('0.5098 0.6373 0.6544', 'c3_40', 'two', '')
('0.5098 0.6373 0.6544', 'c3_40', 'two', 'sub')
Shell cwd was reset to
```

**Agent**

The authors' epochs carry power up to about 12–15 Hz, more than an 8 Hz stop-band filter would let through. A quick grid search should recover the filter behind them.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > fs3.py <<'E'
import numpy as np,itertools
from scipy.signal import cheby2,lfilter,filtfilt,butter,sosfilt,sosfiltfilt
exec(open('fs2.py').read().split("res=[]")[0].replace('print','(lambda *a:0)'))
def sc(E): 
    f=lambda q:q-q[:,:20].mean(1,keepdims=True); a,b=f(E),f(X); return np.corrcoef(a.ravel(),b.ravel())[0,1], np.sqrt(((a-b)**2).mean())/b.std()
res=[]
def run(tag,y):
    for sh in (0,): 
        for jm in (True,False): c,r=sc(ep(y,sh,jm)); res.append((c,r,tag,'mean10' if jm else 'pick'))
for o in (3,):
  for att in (20,30,40,50):
    for lo in (.05,.1,.2,.3,.5):
      for hi in (8,12,16,20,24,30):
        s=cheby2(o,att,np.array([lo,hi])/500,'bandpass',output='sos'); run(f'bp o{o} {att}dB {lo}-{hi} fwd',sosfilt(s,x-x[0],axis=0)); run(f'bp o{o} {att}dB {lo}-{hi} two',sosfiltfilt(s,x-x[0],axis=0))
res.sort(key=lambda a:-a[0])
for q in res[:12]: print(q)
E
v/bin/python fs3.py
```

```
(np.float64(0.9924936119403964), np.float64(0.1298100450622156), 'bp o3 20dB 0.3-20 two', 'mean10')
(np.float64(0.9910693377915487), np.float64(0.15030923455976386), 'bp o3 30dB 0.2-30 two', 'mean10')
(np.float64(0.9881694144787672), np.float64(0.17329688118941494), 'bp o3 20dB 0.3-24 two', 'mean10')
(np.float64(0.987144125787323), np.float64(0.16125445923083284), 'bp o3 30dB 0.2-24 two', 'mean10')
(np.float64(0.9823320047394954), np.float64(0.1961815461304406), 'bp o3 20dB 0.3-20 two', 'pick')
(np.float64(0.9820620588140092), np.float64(0.19173286950096244), 'bp o3 30dB 0.3-24 two', 'mean10')
(np.float64(0.9810665939581332), np.float64(0.1946637205202473), 'bp o3 30dB 0.3-30 two', 'mean10')
(np.float64(0.9801714488864234), np.float64(0.21601543727880262), 'bp o3 30dB 0.2-30 two', 'pick')
(np.float64(0.9795581101271439), np.float64(0.22908572276752645), 'bp o3 20dB 0.3-30 two', 'mean10')
(np.float64(0.9790853750564582), np.float64(0.20614178431873395), 'bp o3 30dB 0.2-24 two', 'pick')
(np.float64(0.9764503695343797), np.float64(0.21574765148598885), 'bp o3 20dB 0.3-16 two', 'mean10')
(np.float64(0.9762874232860919), np.float64(0.23807192876663685), 'bp o3 20dB 0.3-24 two', 'pick')
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > fs4.py <<'E'
import numpy as np
exec(open('fs3.py').read().split("for o in (3,)")[0])
from scipy.signal import sosfreqz
from scipy.optimize import minimize
def f(p,two=True,show=False):
    att,lo,hi=p[0],np.exp(p[1]),np.exp(p[2]); s=cheby2(3,att,np.array([lo,hi])/500,'bandpass',output='sos')
    c,r=sc(ep((sosfiltfilt if two else sosfilt)(s,x-x[0],axis=0),0,True))
    if show:
        w,h=sosfreqz(s,worN=np.r_[np.linspace(.05,1.5,400),np.linspace(1.5,30,2000)],fs=1000); a=20*np.log10(abs(h)+1e-12); a-=a.max()
        for d in (-1,-1.5,-3,-6): i=np.where(a>=d)[0]; print(d,'dB single pass: %.2f-%.2f Hz'%(w[i[0]],w[i[-1]]))
    return r
for two in (True,False):
  for x0 in ([20,np.log(.3),np.log(20)],[35,np.log(.2),np.log(30)]):
    m=minimize(f,x0,args=(two,),method='Nelder-Mead',options=dict(maxiter=70)); print(two,'att %.1f lo %.3f hi %.2f'%(m.x[0],*np.exp(m.x[1:])),'rel rms %.4f'%m.fun); f(m.x,two,True)
E
v/bin/python fs4.py
```

```
Exit code 1
True att 82.9 lo 0.033 hi 173.46 rel rms 0.1116
-1 dB single pass: 0.59-10.71 Hz
-1.5 dB single pass: 0.55-11.48 Hz
-3 dB single pass: 0.48-13.13 Hz
-6 dB single pass: 0.40-15.59 Hz
True att 79.5 lo 0.037 hi 155.63 rel rms 0.1116
-1 dB single pass: 0.59-10.70 Hz
-1.5 dB single pass: 0.55-11.48 Hz
-3 dB single pass: 0.48-13.13 Hz
-6 dB single pass: 0.40-15.59 Hz
False att 7.9 lo 0.215 hi 43.82 rel rms 0.6027
-1 dB single pass: 0.28-30.00 Hz
-1.5 dB single pass: 0.26-30.00 Hz
-3 dB single pass: 0.24-30.00 Hz
-6 dB single pass: 0.22-30.00 Hz
Traceback (most recent call last):
  File "/tmp/claude-1001/fs4.py", line 14, in <module>
    m=minimize(f,x0,args=(two,),method='Nelder-Mead',options=dict(maxiter=70)); print(two,'att %.1f lo %.3f hi %.2f'%(m.x[0],*np.exp(m.x[1:])),'rel rms %.4f'%m.fun); f(m.x,two,True)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > fs5.py <<'E'
import numpy as np
exec(open('fs4.py').read().split("for two in (True,False)")[0])
from scipy.signal import butter
def g(p,ret=False):
    ah,lo,al,hi=np.clip(p[0],5,80),np.exp(p[1]),np.clip(p[2],5,90),np.exp(p[3])
    s=np.vstack([cheby2(3,al,hi/500,'low',output='sos'),cheby2(3,ah,lo/500,'high',output='sos')])
    r=sc(ep(sosfiltfilt(s,x-x[0],axis=0),0,True))[1]
    if ret:
        w,h=sosfreqz(s,worN=np.r_[np.linspace(.05,1.5,400),np.linspace(1.5,30,2000)],fs=1000); a=20*np.log10(abs(h)+1e-12)
        i=np.where(a>=-3)[0]; print('-3 dB %.2f-%.2f'%(w[i[0]],w[i[-1]]))
    return r
for x0 in ([30,np.log(.2),40,np.log(24)],[20,np.log(.3),20,np.log(22)]):
    m=minimize(g,x0,method='Nelder-Mead',options=dict(maxiter=130)); print('ah %.1f lo %.3f al %.1f hi %.2f'%(m.x[0],np.exp(m.x[1]),m.x[2],np.exp(m.x[3])),'rel rms %.4f'%m.fun); g(m.x,True)
E
v/bin/python fs5.py
```

```
ah 65.7 lo 0.060 al 16.8 hi 18.20 rel rms 0.1067
-3 dB 0.47-12.95
ah 73.8 lo 0.044 al 20.9 hi 20.58 rel rms 0.1062
-3 dB 0.48-13.03
Shell cwd was reset to
```

**Agent calls Bash**

```bash
mkdir -p entries/hubner-2017; cat > entries/hubner-2017/llp.py <<'E'
"""Loading and measures for the visual speller EEG of Zenodo 5831826 (Huebner et al. 2017).

Huebner, Verhoeven, Schmid, Mueller, Tangermann & Kindermans (2017), PLoS ONE 12(4) e0175856.

Each subjectNN.zip holds BrainVision recordings, one per group of 7 characters (3 blocks, one per
spelling of the sentence, of 9 runs). A file is fetched with one request into memory (Zenodo limits
the number of requests), its MD5 is checked, and the zip is read in place. Nothing is written to disk.

Where the parameters come from ("claims header" is the opening comment of claims/hubner-2017.yaml):

- Filter: third order Chebyshev Type II band-pass, 0.5 to 8 Hz [Methods, Preprocessing]. Attenuation
  and direction are open; FILTERS i, ii and iii are the claims header's readings. FILTERS "dep" is
  not a reading of the paper: it is a third order Chebyshev II band-pass whose parameters were fitted
  here to the authors' own epoched data (Zenodo 192684, S1), which are zero phase and pass about 0.5
  to 13 Hz. It is shown as a variant only.
- The first sample of each recording is subtracted before filtering, as the amplifier is DC coupled
  (standard choice). Every tenth sample is kept (standard choice, claims header).
- Epochs -200 to 700 ms, baseline -200 to 0 ms, six intervals, Fp1 and Fp2 dropped [Methods,
  Preprocessing]. Interval ends are both included (claims header, proc_jumpingMeans.m).
- Marker codes are not described in the record. S 21 and S 22 start a highlight of sequence 1 and 2,
  S201 to S242 name the symbols highlighted, and S101 to S142 the symbol to be copied when it is
  highlighted. S 50 and S 51 follow a character that was spelled correctly or wrongly online. The
  notebook's checks support each of these.
- Optical onset: the first "Optic" marker after the software marker. A highlight whose optical marker
  is missing gets the software marker plus the subject's median delay (assumption; count is reported).
- LLP, shrinkage-LDA and Ledoit-Wolf shrinkage: claims header, from Methods, Classification.
- EM decoder: Kindermans et al. 2012 (doi:10.1371/journal.pone.0033758), experiment OA-US.
"""
from __future__ import annotations

import hashlib
import io
import re
import time
import zipfile

import fsspec
import numpy as np
from scipy import stats
from scipy.linalg import cho_factor, cho_solve
from scipy.signal import cheby2, sosfilt, sosfiltfilt

RECORD = "5831826"          # version 1.0.0, the only version of this deposit
EPOCHED_RECORD = "192684"   # the paper's other deposit, cited by the paper
URL = "https://zenodo.org/api/records/{}/files/{}/content"

FILTERS = {"i": (20, .5, 8, False), "ii": (50, .5, 8, False), "iii": (20, .5, 8, True),
           "dep": (80, .036, 160, True)}
TIMES = np.arange(-200, 701, 10)
INTERVALS = [(50, 120), (121, 200), (201, 280), (281, 380), (381, 530), (531, 700)]
AUDITORY_INTERVALS = [(100, 180), (181, 300), (301, 400), (401, 600), (601, 850), (851, 1200)]
SYMBOLS = "AB#C#DE#FGHIJ#KLM#NOPQ#RSTU#VWXY#Z_#.#,!?<"      # 6 x 7 grid, row by row ("_" is the space)
SELECTABLE = np.array([c != "#" for c in SYMBOLS])
PI = np.array([[3 / 8, 5 / 8], [2 / 18, 16 / 18]])
N_EV, N_CHAR = 68, 63


def fetch(record, key, md5=None, tries=8):
    """One file of a Zenodo record, whole and in memory, with its MD5 checked."""
    for i in range(tries):
        try:
            data = fsspec.filesystem("http", skip_instance_cache=True).cat_file(URL.format(record, key))
            digest = hashlib.md5(data).hexdigest()
            if md5 is None or digest == md5:
                return data
        except Exception:                                     # a rate limit clears within a minute
            if i == tries - 1:
                raise
        time.sleep(30 + 10 * i)
    raise IOError(f"{key}: MD5 does not match the record's")


def record_files(record):
    """{file name: MD5} as the record lists them."""
    import json
    with fsspec.open(f"https://zenodo.org/api/records/{record}") as f:
        return {q["key"]: q["checksum"].split(":")[1] for q in json.load(f)["files"]}


def parse_markers(text):
    return [(d.strip(), int(p)) for d, p in re.findall(r"^Mk\d+=[^,]*,([^,]*),(\d+)", text, re.M)]


def interval_means(ep, times, intervals):
    """epochs x time x channel -> epochs x (channel * interval)."""
    return np.stack([ep[:, (times >= a) & (times <= b)].mean(1) for a, b in intervals], 2).reshape(len(ep), -1)


def bootstrap_test(ep, seq, target, keep):
    """Methods, Bootstrapping: distances of each sequence 1 epoch to both sequence means, over 0 to 700 ms."""
    out = {}
    e = ep[:, TIMES >= 0]
    for name, cls in (("target", target), ("non-target", ~target)):
        for label, ch in (("29", keep), ("31", slice(None))):
            a, b = e[cls & (seq == 1)][:, :, ch].astype(float), e[cls & (seq == 2)][:, :, ch].astype(float)
            n = len(a)
            m1 = (a.sum(0)[None] - a) / (n - 1)
            d1, d2 = ((a - m1) ** 2).sum((1, 2)), ((a - b.mean(0)) ** 2).sum((1, 2))
            out[name, label] = dict(paired=stats.ttest_rel(d1, d2).pvalue, two_sample=stats.ttest_ind(d1, d2).pvalue,
                                    diff=float((d1 - d2).mean() / d1.mean()), n1=n, n2=len(b))
    return out


def load_subject(s, md5):
    """Everything the analysis needs from one subject, in a few tens of MB."""
    z = zipfile.ZipFile(io.BytesIO(fetch(RECORD, f"subject{s:02d}.zip", md5)))
    names = z.namelist()
    runs, table, online, info = [], [], [], []
    for block in (1, 2, 3):
        for run in range(1, 10):
            stem = [n[:-5] for n in names if re.search(rf"matrixSpeller_Block{block}_Run{run}\.vmrk$", n)]
            assert len(stem) == 1, (s, block, run, stem)
            marks = parse_markers(z.read(stem[0] + ".vmrk").decode("utf8", "replace"))
            opt = np.array([p for d, p in marks if d == "O  1"])
            ev = []
            for d, p in marks:
                if d in ("S 21", "S 22"):
                    ev.append([p, int(d[1:]) - 20, 0, np.zeros(42, bool)])
                elif re.fullmatch(r"S[12]\d\d", d):
                    ev[-1][3][int(d[2:]) - 1] = True
                    if d[1] == "1":
                        ev[-1][2] = int(d[2:])
                elif d in ("S 50", "S 51"):                   # follows the character it belongs to
                    online.append(((block - 1) * 63 + (run - 1) * 7 + (len(ev) - 1) // N_EV, d == "S 50"))
            for p, q, t, m in ev:
                a = opt[opt > p]
                table.append((block, run, p, a[0] if len(a) and a[0] - p <= 200 else -1, q, t, m))
            runs.append(stem[0])
            info.append((stem[0], len(ev), len(opt)))
    block, run, sw, op, seq, tgt = (np.array([r[i] for r in table]) for i in range(6))
    stim = np.array([r[6] for r in table])
    delay = int(np.median((op - sw)[op > 0]))
    onset = np.where(op > 0, op, sw + delay)
    character = np.arange(len(sw)) // N_EV
    target = tgt > 0
    out = dict(subject=s, block=block, run=run, seq=seq, target=target, stim=stim, char=character, sw=sw, op=op,
               delay=delay, info=info, online=online, feat={}, feat_sw={}, sums={}, boot={},
               attended=np.array([tgt[character == c].max() for c in range(189)]))
    epochs = {k: [] for k in FILTERS}
    software = {k: [] for k in FILTERS}
    for i, stem in enumerate(runs):
        head = z.read(stem + ".vhdr").decode("utf8", "replace")
        ch = re.findall(r"^Ch\d+=([^,]*),[^,]*,([\d.]+)", head, re.M)
        eeg = [j for j, c in enumerate(ch) if not c[0].startswith(("x_", "EOG"))]
        raw = np.frombuffer(z.read(stem + ".eeg"), "<i2").reshape(-1, len(ch))[:, eeg]
        labels = [ch[j][0] for j in eeg]
        if i == 0:
            out["channels"] = labels
            keep = np.array([c not in ("Fp1", "Fp2") for c in labels])
        assert labels == out["channels"] and "SamplingInterval=1000" in head
        x = (raw - raw[0].astype(float)) * np.array([float(ch[j][1]) for j in eeg])
        sel = (block - 1) * 9 + run - 1 == i
        for k, (att, lo, hi, both) in FILTERS.items():
            sos = cheby2(3, att, np.array([lo, hi]) / 500, "bandpass", output="sos")
            y = (sosfiltfilt if both else sosfilt)(sos, x, axis=0)
            for store, t0 in ((epochs, onset[sel]), (software, sw[sel])):
                e = y[t0[:, None] - 1 + TIMES[None]]
                e -= e[:, TIMES <= 0].mean(1, keepdims=True)
                store[k].append(e.astype("f4") if store is epochs else
                                interval_means(e[:, :, keep], TIMES, INTERVALS).astype("f4"))
    for k in FILTERS:
        e = np.concatenate(epochs.pop(k))
        out["feat"][k] = interval_means(e[:, :, keep], TIMES, INTERVALS).astype("f4")
        out["feat_sw"][k] = np.concatenate(software.pop(k))
        g = character * 4 + (seq - 1) * 2 + (~target)         # character x sequence x (target, non-target)
        sums = np.zeros((189 * 4,) + e.shape[1:], "f8")
        np.add.at(sums, g, e)
        out["sums"][k] = sums.reshape(189, 2, 2, *e.shape[1:]).astype("f4")
        out["counts"] = np.bincount(g, minlength=756).reshape(189, 2, 2)
        out["boot"][k] = bootstrap_test(e, seq, target, keep)
    return out


def load_offline(task, md5s):
    """Features and labels of one of the paper's simulation datasets. task is ("visual" or "auditory", 1 to 5)."""
    raise NotImplementedError


# ---------------------------------------------------------------------------------------------- classifiers

def auc(score, target):
    r = stats.rankdata(score)
    n = target.sum()
    return 100 * (r[target].sum() - n * (n + 1) / 2) / (n * (len(target) - n))


def shrunk_cov(xc):
    """Ledoit-Wolf shrinkage of centred data towards mean variance times identity (clsutil_shrinkage.m)."""
    n, d = xc.shape
    g = xc.T @ xc
    c = g / (n - 1)
    nu = np.trace(c) / d
    var = ((np.einsum("ij,ij->i", xc, xc) ** 2).sum() - (g ** 2).sum() / n) / (n - 1)   # summed variance of x_i x_j
    gamma = n / (n - 1) ** 2 * var / ((c - nu * np.eye(d)) ** 2).sum()
    gamma = float(np.clip(gamma, 0, 1))
    return (1 - gamma) * c + gamma * nu * np.eye(d)


def llp_means(m, pi=PI):
    """Class means (target, non-target) from the sequence means."""
    return np.tensordot(np.linalg.pinv(pi), m, 1)


def llp_weights(x, seq):
    mu = llp_means(np.stack([x[seq == 1].mean(0), x[seq == 2].mean(0)]))
    return cho_solve(cho_factor(shrunk_cov(x - x.mean(0))), mu[0] - mu[1])


def lda_weights(x, target):
    m1, m0 = x[target].mean(0), x[~target].mean(0)
    return cho_solve(cho_factor(shrunk_cov(x - np.where(target[:, None], m1, m0))), m1 - m0)


def supervised_auc(x, target, folds=5):
    """5-fold chronological cross-validation: mean of the fold AUCs, and AUC of the pooled outputs."""
    out, per = np.zeros(len(x)), []
    for te in np.array_split(np.arange(len(x)), folds):
        tr = np.setdiff1d(np.arange(len(x)), te)
        out[te] = x[te] @ lda_weights(x[tr], target[tr])
        per.append(auc(out[te], target[te]))
    return np.mean(per), auc(out, target)


def choose(score, stim):
    """Symbol with the highest summed output, blanks excluded. score: chars*68, stim: chars*68 x 42."""
    s = np.einsum("tes,te->ts", stim.reshape(-1, N_EV, 42).astype(float), score.reshape(-1, N_EV))
    s[:, ~SELECTABLE] = -np.inf
    return s.argmax(1) + 1


def llp_sentence(x, seq, stim, target):
    """One sentence spelled online: selections under both readings, post hoc selections, AUC curves."""
    x = x.astype(float)
    a, b, curve, whole = np.zeros(N_CHAR, int), np.zeros(N_CHAR, int), np.zeros(N_CHAR), np.zeros(N_CHAR)
    prev = None
    for c in range(N_CHAR):
        n, now = (c + 1) * N_EV, slice(c * N_EV, (c + 1) * N_EV)
        w = llp_weights(x[:n], seq[:n])
        a[c] = choose(x[now] @ w, stim[now])[0]
        b[c] = choose(x[now] @ prev, stim[now])[0] if prev is not None else 0      # no classifier yet
        curve[c], whole[c] = auc(x[:n] @ w, target[:n]), auc(x @ w, target)
        prev = w
    return dict(a=a, b=b, curve=curve, whole=whole, posthoc=choose(x @ w, stim))


def em_sentence(x, stim, target, seeds, bias=True, pairs=10, iters=3, cap=1e3):
    """Kindermans et al. 2012, OA-US: AUC on the epochs so far after each character, one curve per seed.

    Ten pairs of weight vectors w and -w, w ~ N(0, I), beta = 1, alpha = 0; 3 EM iterations per new
    character; alpha capped at 10^3; the pair member with the higher data log likelihood is kept and the
    other restarted from its negative; the reported classifier is the one with the highest likelihood.
    """
    x = x.astype(float)
    if bias:
        x = np.hstack([x, np.ones((len(x), 1))])
    d, k = x.shape[1], len(seeds) * pairs * 2
    w0 = np.concatenate([np.random.default_rng(q).standard_normal((d, pairs)) for q in seeds], 1)
    w = np.stack([w0, -w0], 2).reshape(d, k)                                       # pair members are adjacent
    alpha, beta = np.zeros(k), np.ones(k)
    y = np.where(stim[:, SELECTABLE], 1., -1.).reshape(N_CHAR, N_EV, -1)           # labels each symbol implies
    c = y.shape[2]
    gram = np.zeros((d, d))
    curves = np.zeros((len(seeds), N_CHAR))

    def estep(p, t):
        q = p.reshape(t, N_EV, k)
        sq = (q ** 2).sum(1)[:, None] - 2 * np.einsum("tes,tek->tsk", y[:t], q, optimize=True) + N_EV
        ll = -beta / 2 * sq + N_EV / 2 * np.log(beta / (2 * np.pi)) - np.log(c)
        top = ll.max(1, keepdims=True)
        r = np.exp(ll - top)
        z = r.sum(1, keepdims=True)
        return r / z, (top + np.log(z))[:, 0].sum(0)

    for t in range(1, N_CHAR + 1):
        xt = x[:t * N_EV]
        new = xt[-N_EV:]
        gram += new.T @ new
        lam, v = np.linalg.eigh(gram)
        ok = lam > lam[-1] * 1e-10                                                  # alpha = 0: minimum norm
        lam, v = lam[ok], v[:, ok]
        xv = xt @ v
        p = xt @ w
        for _ in range(iters):
            r, _ll = estep(p, t)
            ey = np.einsum("tes,tsk->tek", y[:t], r, optimize=True).reshape(-1, k)
            u = (xv.T @ ey) / (lam[:, None] + alpha / beta)
            p = xv @ u
            beta = 1 / np.maximum((p ** 2 - 2 * p * ey + 1).mean(0), 1e-12)
            alpha = np.minimum(d / (u ** 2).sum(0), cap)
        w = v @ u
        _r, ll = estep(p, t)
        g = ll.reshape(len(seeds), -1)
        for j, best in enumerate(g.argmax(1)):
            curves[j, t - 1] = auc(p[:, j * pairs * 2 + best], target[:t * N_EV])
        win = ll.reshape(-1, 2).argmax(1) + 2 * np.arange(k // 2)
        lose = win ^ 1
        w[:, lose], alpha[lose], beta[lose] = -w[:, win], alpha[win], beta[win]
    return curves
E
cat > $TMPDIR/run1.py <<'E'
import sys,os,pickle,time; sys.path.insert(0,'entries/hubner-2017')
os.environ['OPENBLAS_NUM_THREADS']='1'
import llp,multiprocessing as mp,resource
from concurrent.futures import ProcessPoolExecutor
def f(a):
    t=time.time(); d=llp.load_subject(*a); pickle.dump(d,open(f'{os.environ["TMPDIR"]}/d{a[0]}.pkl','wb')); return a[0],time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,d['delay'],(d['op']<0).sum(),len(d['online'])
if __name__=='__main__':
    t=time.time(); m=llp.record_files(llp.RECORD)
    with ProcessPoolExecutor(5,mp_context=mp.get_context('spawn')) as p:
        for r in p.map(f,[(s,m[f'subject{s:02d}.zip']) for s in range(1,14)]): print(r,flush=True)
    print(time.time()-t)
E
$TMPDIR/v/bin/python $TMPDIR/run1.py; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > off.py <<'E'
import requests,io,scipy.io,numpy as np
from concurrent.futures import ThreadPoolExecutor
def member(key,size):
    u=f"https://zenodo.org/api/records/192684/files/{key}/content"; hd=requests.get(u,headers={'Range':'bytes=0-29'}).content
    st=30+int.from_bytes(hd[26:28],'little')+int.from_bytes(hd[28:30],'little'); E=np.linspace(0,size,4).astype(int)
    with ThreadPoolExecutor(3) as p: return b''.join(p.map(lambda i:requests.get(u,headers={'Range':f'bytes={st+E[i]}-{st+E[i+1]-1}'}).content,range(3)))
for k,s in (('offline_visual.zip',213419188),('offline_auditory.zip',331707879)):
    r=scipy.io.loadmat(io.BytesIO(member(k,s)))['epo'][0,0]
    print(k,{f:np.shape(r[f]) for f in r.dtype.names}, r['t'].ravel()[[0,1,-1]],[c[0] for c in r['clab'].ravel()], 'y',r['y'].sum(1), r['stimuli'].ravel()[:12], r['fs'])
    x=r['x']; print('base',np.abs(x[r['t'].ravel()<=0].mean(0)).max(),'sd',x.std(),'targets in first 90',r['y'][0][:90].sum())
E
v/bin/python off.py; date -u
```

```
(1, 107.49480414390564, 2.246092, 58, np.int64(1), 0)
(2, 112.78836417198181, 2.235612, 59, np.int64(0), 0)
(3, 94.88743734359741, 2.219932, 59, np.int64(1), 0)
(4, 121.90711283683777, 2.225128, 59, np.int64(0), 0)
(5, 118.87234354019165, 2.204008, 59, np.int64(0), 0)
(6, 110.7533347606659, 2.219932, 59, np.int64(1907), 126)
(7, 114.16100811958313, 2.246092, 59, np.int64(0), 189)
(8, 123.68955945968628, 2.235612, 59, np.int64(0), 189)
(9, 139.29808354377747, 2.243276, 60, np.int64(0), 189)
(10, 117.5817859172821, 2.25244, 59, np.int64(6), 189)
(11, 108.06768083572388, 2.238568, 59, np.int64(0), 189)
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 264, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 213, in _process_chunk
    return [fn(*args) for args in chunk]
            ^^^^^^^^^
[... 31 more lines not kept]
```

```
offline_visual.zip {'fs': (1, 1), 'clab': (1, 63), 't': (1, 90), 'y': (2, 4860), 'x': (90, 63, 4860), 'stimuli': (4860, 1)} [-190 -180  700] [np.str_('Fp1'), np.str_('Fp2'), np.str_('AF7'), np.str_('AF3'), np.str_('AF4'), np.str_('AF8'), np.str_('F9'), np.str_('F7'), np.str_('F5'), np.str_('F3'), np.str_('F1'), np.str_('Fz'), np.str_('F2'), np.str_('F4'), np.str_('F6'), np.str_('F8'), np.str_('F10'), np.str_('FT7'), np.str_('FC5'), np.str_('FC3'), np.str_('FC1'), np.str_('FCz'), np.str_('FC2'), np.str_('FC4'), np.str_('FC6'), np.str_('FT8'), np.str_('T7'), np.str_('C5'), np.str_('C3'), np.str_('C1'), np.str_('Cz'), np.str_('C2'), np.str_('C4'), np.str_('C6'), np.str_('T8'), np.str_('TP7'), np.str_('CP5'), np.str_('CP3'), np.str_('CP1'), np.str_('CPz'), np.str_('CP2'), np.str_('CP4'), np.str_('CP6'), np.str_('TP8'), np.str_('P9'), np.str_('P7'), np.str_('P5'), np.str_('P3'), np.str_('P1'), np.str_('Pz'), np.str_('P2'), np.str_('P4'), np.str_('P6'), np.str_('P8'), np.str_('P10'), np.str_('PO7'), np.str_('PO5'), np.str_('POz'), np.str_('PO6'), np.str_('PO8'), np.str_('O1'), np.str_('Oz'), np.str_('O2')] y [ 810 4050] [2 6 5 1 3 4 1 6 2 4 5 3] [[100]]
base 10.888895531985842 sd 7.644529493903246 targets in first 90 15
offline_auditory.zip {'fs': (1, 1), 'clab': (1, 63), 't': (1, 140), 'y': (2, 4860), 'x': (140, 63, 4860), 'stimuli': (4860, 1)} [-190 -180 1200] [np.str_('Fp1'), np.str_('Fp2'), np.str_('AF7'), np.str_('AF3'), np.str_('AF4'), np.str_('AF8'), np.str_('F9'), np.str_('F7'), np.str_('F5'), np.str_('F3'), np.str_('F1'), np.str_('Fz'), np.str_('F2'), np.str_('F4'), np.str_('F6'), np.str_('F8'), np.str_('F10'), np.str_('FT7'), np.str_('FC5'), np.str_('FC3'), np.str_('FC1'), np.str_('FCz'), np.str_('FC2'), np.str_('FC4'), np.str_('FC6'), np.str_('FT8'), np.str_('T7'), np.str_('C5'), np.str_('C3'), np.str_('C1'), np.str_('Cz'), np.str_('C2'), np.str_('C4'), np.str_('C6'), np.str_('T8'), np.str_('TP7'), np.str_('CP5'), np.str_('CP3'), np.str_('CP1'), np.str_('CPz'),
[... 3 more lines not kept]
```

**Agent**

Eleven subjects load cleanly. S12's Block 2 Run 8 needs a look: it's the file with only 5 online outcomes, and symbol codes appear before the first highlight marker.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import pickle,re,numpy as np
R=pickle.load(open('mk.pkl','rb'))
from dl import markers
for r in (7,8,9):
    t=R[12][f'subject12/matrixSpeller_Block2_Run{r}.vmrk']; L=markers(t); L=[(a.strip(),b) for a,b in L]
    ev=[b for a,b in L if a in('S 21','S 22')]; g=np.diff(ev); print(r,len(ev),'gaps at',np.where(g>1000)[0]+1,g[g>1000],'last',L[-1],R[12][f'subject12/matrixSpeller_Block2_Run{r}.eeg'][0]/74)
    print(L[:16]); print([l for l in L if l[0] in('S 50','S 51','S 10')])
print(re.findall('.*New Segment.*',t))
# across all subjects: stray codes before first S21/22; events per char not 68; per-run counts
for s in R:
    for k,t in R[s].items():
        if k.endswith('.vmrk') and 'Speller' in k:
            L=[(a.strip(),b) for a,b in markers(t)]; n=0
            for a,b in L:
                if a in('S 21','S 22'): break
                n+=bool(re.fullmatch(r'S[12]\d\d',a))
            c=sum(a in('S 21','S 22') for a,b in L)
            if n or c!=476: print(s,k,'stray',n,'events',c)
E
```

```
7 476 gaps at [ 68 136 204 272 340 408] [8406 8320 8321 8305 8405 8305] last ('S 10', 178916) 179060.0
[('', 1), ('O  1', 262), ('S 22', 5318), ('S203', 5334), ('S205', 5351), ('O  1', 5361), ('S208', 5371), ('S210', 5387), ('S213', 5404), ('S214', 5421), ('S218', 5437), ('S223', 5454), ('S228', 5470), ('S233', 5487), ('S238', 5503), ('S241', 5520)]
[('S 50', 23707), ('S 50', 49110), ('S 50', 74364), ('S 50', 99751), ('S 50', 125255), ('S 50', 150543), ('S 50', 175896), ('S 10', 178916)]
8 476 gaps at [ 68 136 204 272 340 408] [8371 8306 8304 8320 8305 8304] last ('S 10', 178834) 179000.0
[('', 1), ('O  1', 245), ('S 21', 5386), ('S201', 5402), ('S207', 5419), ('S211', 5436), ('S213', 5452), ('O  1', 5462), ('S216', 5472), ('S222', 5489), ('S226', 5506), ('S232', 5522), ('S234', 5539), ('S237', 5556), ('S239', 5572), ('S242', 5589)]
[('S 50', 23808), ('S 50', 49095), ('S 50', 99802), ('S 50', 150459), ('S 50', 175813), ('S 10', 178834)]
9 476 gaps at [ 68 136 204 272 340 408] [8305 8305 8305 8322 8322 8305] last ('S 10', 178391) 178620.0
[('', 1), ('O  1', 218), ('S 22', 5278), ('S203', 5294), ('S205', 5311), ('S208', 5328), ('O  1', 5336), ('S214', 5346), ('S216', 5362), ('S218', 5379), ('S219', 5396), ('S228', 5412), ('S231', 5429), ('S233', 5446), ('S234', 5462), ('S238', 5479)]
[('S 50', 23515), ('S 50', 48819), ('S 50', 74107), ('S 50', 99443), ('S 50', 124747), ('S 50', 150050), ('S 50', 175371), ('S 10', 178391)]
['Mk1=New Segment,,1,1,0,']
12 subject12/matrixSpeller_Block2_Run3.vmrk stray 1 events 476
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/hubner-2017/llp.py'; t=open(p).read()
t=t.replace('''                elif re.fullmatch(r"S[12]\\d\\d", d):
''','''                elif re.fullmatch(r"S[12]\\d\\d", d) and ev:   # S12 Block2_Run3 has one stray code before its first highlight
''')
a=t.index('def load_offline'); b=t.index('# -----',a)
t=t[:a]+'''def load_offline(task):
    """Features and labels of one simulation dataset of Zenodo 192684. task is ("visual" or "auditory", 1 to 5).

    The zips are stored uncompressed, so one member is read with a few range requests; zipfile checks its CRC.
    """
    from scipy.io import loadmat
    kind, s = task
    for i in range(8):
        try:
            with fsspec.open(URL.format(EPOCHED_RECORD, f"offline_{kind}.zip"), block_size=2**26,
                             client_kwargs=dict(trust_env=True), skip_instance_cache=True) as f:
                data = zipfile.ZipFile(f).read(f"T{s}_{kind[0]}.mat")
            break
        except Exception:
            if i == 7:
                raise
            time.sleep(30 + 10 * i)
    epo = loadmat(io.BytesIO(data), variable_names=["epo"])["epo"][0, 0]
    del data
    t = epo["t"].ravel().astype(int)
    x = np.asarray(epo["x"], "f4").transpose(2, 0, 1)
    before = float(np.abs(x[:, t <= 0].mean(1)).mean())        # not baseline corrected in the file
    x = x - x[:, t <= 0].mean(1, keepdims=True)
    return dict(kind=kind, subject=s, target=epo["y"][0].astype(bool), times=(int(t[0]), int(t[-1])), baseline_uv=before,
                stimuli=epo["stimuli"].ravel(), channels=[str(c[0]) for c in epo["clab"].ravel()],
                x=interval_means(x, t, AUDITORY_INTERVALS if kind == "auditory" else INTERVALS))


'''+t[b:]
open(p,'w').write(t)
E
cd $TMPDIR
cat > run2.py <<'E'
import sys,os,pickle,time; sys.path.insert(0,'entries/hubner-2017')
import llp,multiprocessing as mp,resource
from concurrent.futures import ProcessPoolExecutor
T=os.environ["TMPDIR"]
def f(a):
    t=time.time()
    if a[0]=='on': d=llp.load_subject(a[1],a[2]); n=f'd{a[1]}'
    else: d=llp.load_offline(a); n=f'o{a[0][0]}{a[1]}'
    pickle.dump(d,open(f'{T}/{n}.pkl','wb')); return n,round(time.time()-t),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6
if __name__=='__main__':
    t=time.time(); m=llp.record_files(llp.RECORD)
    jobs=[('on',s,m[f'subject{s:02d}.zip']) for s in (12,13)]+[(k,s) for k in('auditory','visual') for s in range(1,6)]
    with ProcessPoolExecutor(4,mp_context=mp.get_context('spawn')) as p:
        for r in p.map(f,jobs): print(r,flush=True)
    print(time.time()-t)
E
OPENBLAS_NUM_THREADS=1 v/bin/python run2.py; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > an1.py <<'E'
import sys,pickle,numpy as np,time,os; sys.path.insert(0,'entries/hubner-2017')
import llp; from llp import *
from concurrent.futures import ProcessPoolExecutor
D={s:pickle.load(open(f'd{s}.pkl','rb')) for s in range(1,12)}
T1={1:(-9.76,150,2.72,340,98.85),2:(-11.11,150,1.48,400,98.73),3:(-5.63,170,1.94,500,98.06),4:(-9.48,160,-.25,500,99.82),5:(-7.59,160,1.15,410,97.05),6:(-12.17,170,.65,470,97.12),7:(-7.79,150,1.13,450,99.92),8:(-3.57,180,3.87,360,91.69),9:(-13.25,140,.11,380,99.56),10:(-12.01,140,3.67,380,99.72),11:(-2.93,180,1.31,300,89.18)}
def a(q): s,k,f=q; d=D[s]; return supervised_auc(d[f][k].astype(float),d['target'])
if __name__=='__main__':
    t=time.time(); jobs=[(s,k,f) for s in D for k in FILTERS for f in('feat','feat_sw')]
    with ProcessPoolExecutor(4) as p: A=dict(zip(jobs,p.map(a,jobs)))
    print('t',time.time()-t)
    for k in FILTERS:
        R=[]
        for s,d in D.items():
            S=d['sums'][k].sum((0,1)); n=d['counts'].sum((0,1)); erp=S/n[:,None,None]; o,c=d['channels'].index('O1'),d['channels'].index('Cz')
            w=(TIMES>=100)&(TIMES<=200); q=(TIMES>=250)&(TIMES<=500)
            R.append([erp[0][w,o].min(),TIMES[w][erp[0][w,o].argmin()],erp[1][w,o].min(),erp[0][q,c].max(),TIMES[q][erp[0][q,c].argmax()],*A[s,k,'feat'],*A[s,k,'feat_sw']])
        R=np.array(R); print(k); print(np.round(np.c_[np.array([T1[s] for s in D]),R],2)); print('mean',np.round(R.mean(0),2),'paper',np.round(np.mean([T1[s] for s in D],0),2))
E
OPENBLAS_NUM_THREADS=1 v/bin/python an1.py
```

```
('d12', 124, 2.199124)
('d13', 91, 2.1841)
('oa1', 155, 1.286864)
('oa2', 116, 1.2891)
('oa3', 146, 2.1841)
('oa4', 143, 1.325476)
('oa5', 135, 2.199124)
('ov1', 94, 1.286864)
('ov2', 114, 2.1841)
('ov3', 118, 1.286864)
('ov4', 89, 2.199124)
('ov5', 63, 1.325476)
368.8297142982483
Sun Dec 27 11:48:18 UTC 2026
Shell cwd was reset to
```

```
t 4.779023885726929
i
[[-9.760e+00  1.500e+02  2.720e+00  3.400e+02  9.885e+01 -4.690e+00
   1.900e+02 -3.100e-01  1.430e+00  2.500e+02  9.824e+01  9.817e+01
   9.772e+01  9.758e+01]
 [-1.111e+01  1.500e+02  1.480e+00  4.000e+02  9.873e+01 -5.610e+00
   1.900e+02 -2.680e+00  1.280e+00  2.500e+02  9.813e+01  9.808e+01
   9.683e+01  9.679e+01]
 [-5.630e+00  1.700e+02  1.940e+00  5.000e+02  9.806e+01 -3.060e+00
   2.000e+02 -7.500e-01  1.580e+00  5.000e+02  9.668e+01  9.657e+01
   9.653e+01  9.645e+01]
 [-9.480e+00  1.600e+02 -2.500e-01  5.000e+02  9.982e+01 -5.030e+00
   2.000e+02 -1.080e+00  1.280e+00  2.500e+02  9.978e+01  9.976e+01
   9.912e+01  9.906e+01]
 [-7.590e+00  1.600e+02  1.150e+00  4.100e+02  9.705e+01 -4.530e+00
   2.000e+02 -1.170e+00  1.420e+00  4.500e+02  9.674e+01  9.673e+01
   9.653e+01  9.654e+01]
 [-1.217e+01  1.700e+02  6.500e-01  4.700e+02  9.712e+01 -8.770e+00
   2.000e+02 -1.040e+00  2.130e+00  2.500e+02  9.944e+01  9.942e+01
   9.899e+01  9.895e+01]
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > chk.py <<'E'
import numpy as np,pickle
for s,tab in ((1,(-9.76,150,2.72,340,98.85)),(6,(-12.17,170,.65,470,97.12))):
    r=np.load(f'ref{s}.npz'); t=r['t']; ch=list(r['ch']); y=r['y'][0]>0; x=r['x']
    for nm,sel in (('all',np.arange(12852)),('b1',np.arange(4284)),('b2',np.arange(4284,8568)),('b3',np.arange(8568,12852))):
        e=x[:,:,sel][:,:,y[sel]].mean(2); w=(t>=100)&(t<=200); q=(t>=250)&(t<=500); o=e[w,ch.index('O1')]; c=e[q,ch.index('Cz')]
        print(s,nm,'N150 %.2f %d P300 %.2f %d'%(o.min(),t[w][o.argmin()],c.max(),t[q][c.argmax()]),'table',tab)
    d=pickle.load(open(f'd{s}.pkl','rb'))
    if s==6: # lag used by authors in runs without optical markers: compare with ours
        S=d['sums']['dep'].sum(2); 
        oc=d['channels'].index('O1')
        for b in (1,2,3):
            for run in range(1,10):
                k=np.arange((b-1)*63+(run-1)*7,(b-1)*63+run*7); m=np.isin(d['char'],k); ta=y&m
                ref=x[:,ch.index('O1')][:,ta].mean(1); mine=d['sums']['dep'][k].sum((0,1))[0][:,oc]/ta.sum()
                print((b,run),'ref peak %d %.1f mine %d %.1f'%(t[w][ref[w].argmin()],ref[w].min(),np.arange(-200,701,10)[30:41][mine[30:41].argmin()],mine[30:41].min()),end='; ')
        print()
E
v/bin/python chk.py
```

```
1 all N150 -11.61 140 P300 2.75 340 table (-9.76, 150, 2.72, 340, 98.85)
1 b1 N150 -13.06 140 P300 3.69 350 table (-9.76, 150, 2.72, 340, 98.85)
1 b2 N150 -10.87 140 P300 2.76 340 table (-9.76, 150, 2.72, 340, 98.85)
1 b3 N150 -10.90 140 P300 2.01 250 table (-9.76, 150, 2.72, 340, 98.85)
6 all N150 -11.92 160 P300 0.66 250 table (-12.17, 170, 0.65, 470, 97.12)
6 b1 N150 -14.57 160 P300 1.23 420 table (-12.17, 170, 0.65, 470, 97.12)
6 b2 N150 -7.83 200 P300 1.50 250 table (-12.17, 170, 0.65, 470, 97.12)
6 b3 N150 -14.98 160 P300 0.52 460 table (-12.17, 170, 0.65, 470, 97.12)
(1, 1) ref peak 160 -14.7 mine 150 -14.8; (1, 2) ref peak 160 -12.5 mine 150 -13.0; (1, 3) ref peak 160 -14.3 mine 150 -14.5; (1, 4) ref peak 160 -13.8 mine 160 -14.2; (1, 5) ref peak 160 -16.5 mine 160 -16.9; (1, 6) ref peak 160 -16.3 mine 160 -16.5; (1, 7) ref peak 170 -14.9 mine 170 -14.9; (1, 8) ref peak 170 -14.5 mine 170 -14.6; (1, 9) ref peak 160 -14.9 mine 160 -15.1; (2, 1) ref peak 160 -15.7 mine 160 -15.9; (2, 2) ref peak 160 -14.8 mine 150 -15.2; (2, 3) ref peak 160 -14.7 mine 160 -14.8; (2, 4) ref peak 160 -15.3 mine 160 -15.4; (2, 5) ref peak 200 -9.5 mine 170 -15.7; (2, 6) ref peak 200 -8.6 mine 170 -15.0; (2, 7) ref peak 200 -5.5 mine 170 -13.0; (2, 8) ref peak 200 -5.7 mine 170 -12.7; (2, 9) ref peak 160 -13.1 mine 160 -13.2; (3, 1) ref peak 160 -16.1 mine 160 -16.3; (3, 2) ref peak 160 -16.2 mine 160 -16.2; (3, 3) ref peak 170 -14.1 mine 160 -14.3; (3, 4) ref peak 170 -14.8 mine 160 -15.0; (3, 5) ref peak 170 -12.6 mine 160 -12.7; (3, 6) ref peak 160 -15.4 mine 160 -15.7; (3, 7) ref peak 160 -15.5 mine 160 -15.7; (3, 8) ref peak 160 -15.2 mine 150 -15.2; (3, 9) ref peak 160 -15.9 mine 150 -16.0;
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/hubner-2017/llp.py'; t=open(p).read()
t=t.replace('''FILTERS = {"i": (20, .5, 8, False), "ii": (50, .5, 8, False), "iii": (20, .5, 8, True),
           "dep": (80, .036, 160, True)}
''','''

def stop_edges(att, lo, hi):
    """Stop-band edges (Hz) of a third order Chebyshev II band-pass with its -3 dB points at lo and hi."""
    def miss(p):
        sos = cheby2(3, att, np.exp(p) / 500, "bandpass", output="sos")
        return 20 * np.log10(np.abs(sosfreqz(sos, [lo, hi], fs=1000)[1])) + 3
    return tuple(np.exp(fsolve(miss, np.log([lo / 2, hi * 2]))))


# attenuation (dB), stop-band edges (Hz), forward and backward
FILTERS = {"i": (20, .5, 8, False), "ii": (50, .5, 8, False), "iii": (20, .5, 8, True),
           "iv": (20, *stop_edges(20, .5, 8), False), "v": (20, *stop_edges(20, .5, 8), True),
           "dep": (80, .036, 160, True)}
MAIN = "iii"
''')
t=t.replace("from scipy.signal import cheby2, sosfilt, sosfiltfilt","from scipy.optimize import fsolve\nfrom scipy.signal import cheby2, sosfilt, sosfiltfilt, sosfreqz")
t=t.replace('''FILTERS i, ii and iii are the claims header's readings. FILTERS "dep" is''','''FILTERS i, ii and iii are the claims header's readings, in which 0.5 and
  8 Hz are the stop-band edges, as the toolbox's cheby2 call takes them. Readings iv (forward) and v
  (forward and backward) take "between 0.5 and 8 Hz" as the pass band (-3 dB points of one pass, 20 dB).
  MAIN is iii: the authors' own epochs of this study (Zenodo 192684, which the paper cites as its data)
  are zero phase, so the offline analysis filtered in both directions. FILTERS "dep" is''')
open(p,'w').write(t)
E
cd $TMPDIR; v/bin/python -c "
import sys; sys.path.insert(0,'entries/hubner-2017')
import llp; print(llp.FILTERS)"
sed -i "s/^    jobs=.*/    jobs=[('on',s,m[f'subject{s:02d}.zip']) for s in range(1,14)]/" run2.py
cat > sim.py <<'E'
import sys,pickle,numpy as np,time,zlib; sys.path.insert(0,'entries/hubner-2017')
from llp import *
from concurrent.futures import ProcessPoolExecutor
MAT={'P1':[[3/8,5/8],[0,1]],'P2':[[3/8,5/8],[2/18,16/18]],'P3':[[3/8,5/8],[2/10,8/10],[2/18,16/18]],'P4':[[2/10,8/10],[2/18,16/18]]}
for k,v in MAT.items(): v=np.array(v); print(k,len(v)*(np.linalg.pinv(v)**2).sum())
NS=[500,800,1200,1700,2400,3200,4000,4860]
def sizes(pi,nt,nn,rd):
    pi=np.array(pi); G=len(pi)
    if rd=='a': g=np.full(G,min(nt/pi[:,0].sum(),nn/pi[:,1].sum()))
    else:
        g=np.linalg.pinv(pi.T)@np.array([nt,nn]) if G==2 else None
        if G==3:
            e=np.full(3,(nt+nn)/3); g=e+np.linalg.pinv(pi.T)@(np.array([nt,nn])-pi.T@e)
    t=np.floor(g*pi[:,0]+1e-9).astype(int); n=np.floor(g*pi[:,1]+1e-9).astype(int); return t,n
def draw(rng,tgt,pi,rd):
    a,b=rng.permutation(np.flatnonzero(tgt)),rng.permutation(np.flatnonzero(~tgt)); t,n=sizes(pi,len(a),len(b),rd)
    lab=np.full(len(tgt),-1); 
    for g,(q,r) in enumerate(zip(np.split(a[:t.sum()],np.cumsum(t)[:-1]),np.split(b[:n.sum()],np.cumsum(n)[:-1]))): lab[q]=g; lab[r]=g
    return lab
def one(q):
    k,s,seed=q; d=pickle.load(open(f'o{k}{s}.pkl','rb')); X,Y=d['x'].astype(float),d['target']; rng=np.random.default_rng([seed,'av'.index(k),s]); out={}; D=20
    for n in NS:
        x,y=X[:n],Y[:n]; sup=[]; res={(m,rd,wh):[] for m in MAT for rd in 'ab' for wh in('whole','train')}
        for te in np.array_split(np.arange(n),5):
            tr=np.setdiff1d(np.arange(n),te); sup.append(auc(x[te]@lda_weights(x[tr],y[tr]),y[te])); c=cho_factor(shrunk_cov(x[tr]-x[tr].mean(0)))
            ti=np.zeros(n,bool); ti[tr]=1; P=cho_solve(c,x[te].T).T   # test projections: P @ (mean difference)
            for m,pi in MAT.items():
                co=np.linalg.pinv(np.array(pi)); co=co[0]-co[1]
                for rd in 'ab':
                    for wh in ('whole','train'):
                        W=np.zeros((n,D))
                        for j in range(D):
                            lab=np.full(n,-1)
                            if wh=='train': lab[tr]=draw(rng,y[tr],pi,rd)
                            else: lab[:]=draw(np.random.default_rng([seed,'av'.index(k),s,n,j,int(m[1]),ord(rd)]),y,pi,rd); lab[te]=-1
                            for g in range(len(pi)): W[lab==g,j]=co[g]/(lab==g).sum()
                        sc=P@(x.T@W); res[m,rd,wh].append(np.mean([auc(sc[:,j],y[te]) for j in range(D)]))
        out[n]=(np.mean(sup),{a:np.mean(b) for a,b in res.items()})
    return out
if __name__=='__main__':
    t=time.time(); J=[(k,s,1) for k in 'av' for s in range(1,6)]
    with ProcessPoolExecutor(3) as p: R=dict(zip(J,p.map(one,J)))
    print('t',time.time()-t); pickle.dump(R,open('sim.pkl','wb'))
    for k in 'av':
        print(k,'sup',[round(np.mean([R[k,s,1][n][0] for s in range(1,6)]),1) for n in NS])
        for rd in 'ab':
            for wh in ('whole','train'):
                for m in MAT: print('  ',rd,wh,m,[round(np.mean([R[k,s,1][n][1][m,rd,wh] for s in range(1,6)]),1) for n in NS])
E
export OPENBLAS_NUM_THREADS=1; (v/bin/python run2.py > run2.txt 2>&1 & v/bin/python sim.py & wait); cat run2.txt; date -u
```

```
{'i': (20, 0.5, 8, False), 'ii': (50, 0.5, 8, False), 'iii': (20, 0.5, 8, True), 'iv': (20, np.float64(0.3366394574434752), np.float64(11.879138289782144), False), 'v': (20, np.float64(0.3366394574434752), np.float64(11.879138289782144), True), 'dep': (80, 0.036, 160, True)}
P1 21.777777777777782
P2 38.30470914127423
P3 55.85204736767015
P4 375.24999999999955
t 31.23553705215454
a sup [np.float64(68.2), np.float64(68.5), np.float64(68.6), np.float64(71.1), np.float64(74.7), np.float64(76.5), np.float64(78.3), np.float64(78.9)]
   a whole P1 [np.float64(59.8), np.float64(60.0), np.float64(60.9), np.float64(62.8), np.float64(66.3), np.float64(68.1), np.float64(70.0), np.float64(71.5)]
   a whole P2 [np.float64(55.4), np.float64(56.5), np.float64(57.2), np.float64(58.9), np.float64(60.9), np.float64(62.8), np.float64(64.4), np.float64(65.6)]
   a whole P3 [np.float64(55.1), np.float64(55.8), np.float64(55.8), np.float64(58.2), np.float64(59.5), np.float64(61.2), np.float64(62.5), np.float64(63.7)]
   a whole P4 [np.float64(52.7), np.float64(52.7), np.float64(53.1), np.float64(54.2), np.float64(54.6), np.float64(55.6), np.float64(56.4), np.float64(57.1)]
   a train P1 [np.float64(59.8), np.float64(60.0), np.float64(60.8), np.float64(63.3), np.float64(66.0), np.float64(68.1), np.float64(70.2), np.float64(71.5)]
   a train P2 [np.float64(56.4), np.float64(56.6), np.float64(56.9), np.float64(58.9), np.float64(61.0), np.float64(62.9), np.float64(64.3), np.float64(65.5)]
   a train P3 [np.float64(55.4), np.float64(54.7), np.float64(56.4), np.float64(57.8), np.float64(59.7), np.float64(61.1), np.float64(62.5), np.float64(64.0)]
   a train P4 [np.float64(52.9), np.float64(53.1), np.float64(52.9), np.float64(53.3), np.float64(54.3), np.float64(55.5), np.float64(56.1), np.float64(57.1)]
   b whole P1 [np.float64(60.4), np.float64(60.9), np.float64(61.3), np.float64(64.1), np.float64(66.7), np.float64(68.8), np.float64(70.9), np.float64(72.3)]
   b whole P2 [np.float64(55.6), np.
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > an2.py <<'E'
import sys,pickle,numpy as np,time,os,itertools; sys.path.insert(0,'entries/hubner-2017')
import llp; from llp import *
from concurrent.futures import ProcessPoolExecutor
D={s:pickle.load(open(f'd{s}.pkl','rb')) for s in range(1,14)}
def sent(q):
    s,b,k,f=q; d=D[s]; i=d['block']==b; return llp_sentence(d[f][k][i],d['seq'][i],d['stim'][i],d['target'][i])
def sup(q): s,k,f=q; d=D[s]; return supervised_auc(d[f][k].astype(float),d['target'])
if __name__=='__main__':
    t=time.time(); J=[(s,b,k,'feat') for s in D for b in(1,2,3) for k in FILTERS]; Q=[(s,k,f) for s in D for k in FILTERS for f in('feat','feat_sw')]
    with ProcessPoolExecutor(4) as p: L=dict(zip(J,p.map(sent,J,chunksize=4))); A=dict(zip(Q,p.map(sup,Q)))
    pickle.dump((L,A),open('an2.pkl','wb')); print('t',time.time()-t)
    from collections import Counter
    print(''.join(SYMBOLS[a-1] for a in D[1]['attended'][:63]))
    att={s:D[s]['attended'].reshape(3,63) for s in D}; rec={s:np.full((3,63),-1) for s in D}
    for s in D:
        for c,v in D[s]['online']: rec[s][c//63,c%63]=v
    for k in FILTERS:
        ok={r:np.array([[L[s,b,k,'feat'][r]==att[s][b-1] for b in(1,2,3)] for s in D]) for r in('a','b','posthoc')}
        R=np.array([rec[s] for s in D]); m=R>=0
        n150=[];
        print('==',k,'supAUC %.2f gain opt-sw %.2f'%(np.mean([A[s,k,'feat'][0] for s in D]),np.mean([A[s,k,'feat'][0]-A[s,k,'feat_sw'][0] for s in D])))
        for r in 'ab':
            o=ok[r]; mix=np.where(m,R,o); print(r,'recomp %.1f after7 %.1f | where recorded: recorded %.1f recomputed %.1f agree %.3f | mixed %.1f after7 %.1f'%(100*o.mean(),100*o[:,:,7:].mean(),100*R[m].mean(),100*o[m].mean(),(o[m]==R[m]).mean(),100*mix.mean(),100*mix[:,:,7:].mean()),'per subj mixed',np.round(100*mix.mean((1,2))).astype(int))
        e=(~ok['posthoc']).sum((1,2)); print('posthoc errs',e,(e<=1).sum())
        C=np.array([[L[s,b,k,'feat']['curve'] for b in(1,2,3)] for s in D]).reshape(39,63); print('curve mean @1,5,20,63',C.mean(0)[[0,4,19,62]].round(1),'min over',C.min().round(1),'sent below50',(C.min(1)<=50).sum(),'@5 range',C[:,4].min().round(1),C[:,4].max().round(1))
        S=[]
        for s in D:
            d=D[s]; e=d['sums'][k].sum((0,1))/d['counts'].sum((0,1))[:,None,None]; o,c=d['channels'].index('O1'),d['channels'].index('Cz'); w=(TIMES>=100)&(TIMES<=200); q=(TIMES>=250)&(TIMES<=500)
            S.append([e[0][w,o].min(),TIMES[w][e[0][w,o].argmin()],e[1][w,o].min(),e[0][q,c].max(),TIMES[q][e[0][q,c].argmax()]])
        print('N150/P300',np.mean(S,0).round(2),'S11 diff rank',np.argsort(np.array(S)[:,2]-np.array(S)[:,0])[:3]+1)
        sg=[[ (s,c) for s in D for c in('target','non-target') if D[s]['boot'][k][c,ch][ty]<.05/13] for ch in('29','31') for ty in('paired','two_sample')]; print('boot',[len(x) for x in sg],sg[0][:30],sg[1])
E
cat > emt.py <<'E'
import sys,pickle,numpy as np,time; sys.path.insert(0,'entries/hubner-2017')
from llp import *
for s,b in ((1,1),(8,1)):
    d=pickle.load(open(f'd{s}.pkl','rb')); i=d['block']==b
    for k in ('iii','dep'):
        for z in (0,1):
            x=d['feat'][k][i].astype(float); 
            if z: x=x/x.std(0)
            t=time.time(); c=em_sentence(x,d['stim'][i],d['target'][i],[1,2,3,4,5]); print(s,k,'scaled' if z else 'uV',round(time.time()-t,1)); print(c[:,[0,2,4,9,19,40,62]].round(0))
E
export OPENBLAS_NUM_THREADS=1; (v/bin/python an2.py > an2.txt 2>&1 & v/bin/python emt.py & wait); cat an2.txt; date -u
```

```
1 iii uV 3.0
[[ 53.  51.  89. 100. 100.  99.  99.]
 [ 55.  59.  51.  99. 100.  99.  99.]
 [ 40.  48.  93. 100. 100.  99.  99.]
 [ 57.  58.  57.  99. 100.  99.  99.]
 [ 55.  51.  50.  99. 100.  99.  99.]]
1 iii scaled 4.1
[[ 33.  48.  95.  99. 100.  99.  99.]
 [ 33.  59.  89.  99. 100.  99.  99.]
 [ 61.  48.  97.  92. 100.  99.  99.]
 [ 61.  49.  40.  92. 100.  99.  99.]
 [ 33.  72.  64.  92. 100.  99.  99.]]
1 dep uV 3.8
[[63. 72. 87. 99. 99. 99. 99.]
 [60. 40. 87. 99. 99. 99. 99.]
 [63. 91. 91. 99. 99. 99. 99.]
 [68. 40. 89. 99. 99. 99. 99.]
 [56. 67. 89. 97. 99. 99. 99.]]
1 dep scaled 4.6
[[ 51.  71.  77.  97.  99.  99.  99.]
[... 74 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/fba3aa2482e247980b84f3d3897da8a1/dataviz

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
cd $TMPDIR; cat > an3.py <<'E'
import sys,pickle,numpy as np; sys.path.insert(0,'entries/hubner-2017')
from llp import *
D={s:pickle.load(open(f'd{s}.pkl','rb')) for s in range(1,14)}; L,A=pickle.load(open('an2.pkl','rb'))
for k in FILTERS:
    print(k,'S11 AUC %.2f S8 %.2f'%(A[11,k,'feat'][0],A[8,k,'feat'][0]),'S6 %.2f sw %.2f'%(A[6,k,'feat'][0],A[6,k,'feat_sw'][0]))
    for ch in('29','31'): print('  ',ch,[(s,c[0],'%.4f'%D[s]['boot'][k][c,ch]['paired']) for s in D for c in('target','non-target') if D[s]['boot'][k][c,ch]['paired']<.02], 'min 2samp %.3f'%min(D[s]['boot'][k][c,ch]['two_sample'] for s in D for c in('target','non-target')))
rec=[[v for c,v in D[s]['online'] if c%63==0] for s in D]; print('recorded first char',sum(map(len,rec)),sum(map(sum,rec)))
for k in FILTERS: print(k,'first char correct under (a), same sentences', sum(L[s,b,k,'feat']['a'][0]==D[s]['attended'][(b-1)*63] for s in D for b in(1,2,3) if (b-1)*63 in dict(D[s]['online'])))
r=np.load('ref6.npz'); x=r['x'].transpose(2,0,1)[:,:,[list(r['ch']).index(c) for c in D[6]['channels']]]; t=r['t']; keep=np.array([c not in('Fp1','Fp2') for c in D[6]['channels']]); y=r['y'][0]>0
f=interval_means(x[:,:,keep],t,INTERVALS).astype(float); print('authors S6 epochs AUC',supervised_auc(f,y))
S=np.zeros((189*4,)+x.shape[1:]); d=D[6]; np.add.at(S,d['char']*4+(d['seq']-1)*2+(~d['target']),x); S=S.reshape(189,2,2,90,31)
for k in FILTERS:
    out=[]
    for lab,ru in (('with',[q for q in range(27) if q not in(13,14,15,16)]),('without',[13,14,15,16])):
        ch=np.concatenate([np.arange(q*7,q*7+7) for q in ru]); a=S[ch]; b=d['sums'][k][ch]
        c={sh:np.corrcoef(a[:,:,:,max(sh,0):90+min(sh,0)].ravel(),b[:,:,:,1+max(-sh,0):91-max(sh,0)].ravel())[0,1] for sh in range(-3,12)}
        m=max(c,key=c.get); out.append((lab,'lag0 %.3f best lag %d ms r %.3f'%(c[0],m*10,c[m])))
    print(k,out)
E
v/bin/python an3.py; python3 -c "
import json
s=json.load(open('schemas/attempt.schema.json')); print(json.dumps(s['properties']['findings'],indent=0)[:3500]); print(json.dumps(s['properties']['inputs'])[:800]); print(json.dumps(s['properties']['outcomes'])[:2500])"
```

```
i S11 AUC 87.95 S8 91.66 S6 99.44 sw 98.99
   29 [(2, 't', '0.0175'), (2, 'n', '0.0134'), (4, 't', '0.0064'), (8, 't', '0.0002'), (9, 't', '0.0030')] min 2samp 0.929
   31 [(2, 't', '0.0138'), (4, 't', '0.0061'), (8, 't', '0.0002'), (9, 't', '0.0027')] min 2samp 0.934
ii S11 AUC 78.34 S8 80.73 S6 98.67 sw 98.17
   29 [(2, 't', '0.0079'), (4, 't', '0.0120'), (5, 'n', '0.0160'), (8, 't', '0.0061'), (9, 't', '0.0031')] min 2samp 0.922
   31 [(2, 't', '0.0131'), (4, 't', '0.0126'), (5, 'n', '0.0190'), (8, 't', '0.0070'), (9, 't', '0.0023')] min 2samp 0.941
iii S11 AUC 87.28 S8 90.44 S6 99.44 sw 99.26
   29 [(2, 'n', '0.0007'), (4, 't', '0.0011'), (8, 't', '0.0001'), (9, 't', '0.0045')] min 2samp 0.863
   31 [(2, 'n', '0.0020'), (4, 't', '0.0011'), (8, 't', '0.0001'), (9, 't', '0.0075')] min 2samp 0.891
iv S11 AUC 88.75 S8 91.73 S6 99.23 sw 99.28
   29 [(2, 't', '0.0159'), (2, 'n', '0.0193'), (4, 't', '0.0026'), (8, 't', '0.0001'), (9, 't', '0.0100')] min 2samp 0.889
   31 [(4, 't', '0.0025'), (8, 't', '0.0001'), (9, 't', '0.0099')] min 2samp 0.894
v S11 AUC 89.21 S8 92.81 S6 99.54 sw 99.20
   29 [(2, 'n', '0.0013'), (4, 't', '0.0005'), (8, 't', '0.0019'), (9, 't', '0.0047')] min 2samp 0.862
   31 [(2, 'n', '0.0065'), (4, 't', '0.0005'), (8, 't', '0.0019'), (9, 't', '0.0102')] min 2samp 0.867
dep S11 AUC 89.45 S8 92.71 S6 99.56 sw 99.02
   29 [(2, 't', '0.0096'), (2, 'n', '0.0006'), (3, 't', '0.0058'), (4, 't', '0.0004'), (8, 't', '0.0015'), (9, 't', '0.0023')] min 2samp 0.869
   31 [(2, 't', '0.0118'), (2, 'n', '0.0033'), (3, 't', '0.0079'), (4, 't', '0.0004'), (8, 't', '0.0016'), (9, 't', '0.0049')] min 2samp 0.873
recorded first char 23 0
i first char correct under (a), same sentences 7
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/hubner-2017/llp.py'; t=open(p).read()
t=t.replace('''    before = float(np.abs(x[:, t <= 0].mean(1)).mean())        # not baseline corrected in the file
    x = x - x[:, t <= 0].mean(1, keepdims=True)
''','''    base = x[:, t <= 0].mean(1)                                # the files are not baseline corrected
''').replace("baseline_uv=before,","base=base,").replace(
'''                x=interval_means(x, t, AUDITORY_INTERVALS if kind == "auditory" else INTERVALS))
''','''                raw=interval_means(x, t, AUDITORY_INTERVALS if kind == "auditory" else INTERVALS))
''')
t=t.replace('''# ---------------------------------------------------------------------------------------------- classifiers
''','''def load_authors_s6():
    """The authors' own epochs of S6 (Zenodo 192684, online_study_1-7.zip): used to check filter and timing."""
    from scipy.io import loadmat
    for i in range(8):
        try:
            with fsspec.open(URL.format(EPOCHED_RECORD, "online_study_1-7.zip"), block_size=2**26,
                             skip_instance_cache=True) as f:
                data = zipfile.ZipFile(f).read("S6.mat")
            break
        except Exception:
            if i == 7:
                raise
            time.sleep(30 + 10 * i)
    epo = loadmat(io.BytesIO(data), variable_names=["epo"])["epo"][0, 0]
    t, x = epo["t"].ravel().astype(int), np.asarray(epo["x"], "f4").transpose(2, 0, 1)
    ch = [str(c[0]) for c in epo["clab"].ravel()]
    keep = [i for i, c in enumerate(ch) if c not in ("Fp1", "Fp2")]
    target = epo["y"][0].astype(bool)
    group = np.arange(len(x)) // N_EV * 2 + ~target
    sums = np.zeros((378,) + x.shape[1:])
    np.add.at(sums, group, x)
    return dict(times=t, channels=ch, target=target, stim=epo["stimuli"].T.astype(bool),
                feat=interval_means(x[:, :, keep], t, INTERVALS), sums=sums.reshape(189, 2, *x.shape[1:]))


def _job(job):
    return dict(online=load_subject, offline=lambda *a: load_offline(a), s6=load_authors_s6)[job[0]](*job[1:])


def pool(function, jobs, workers=4, chunksize=1):
    """Map over jobs in worker processes, each with one linear-algebra thread."""
    import multiprocessing
    import os
    from concurrent.futures import ProcessPoolExecutor
    for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[v] = "1"
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("spawn")) as p:
        return list(p.map(function, jobs, chunksize=chunksize))


def load_everything():
    """All 13 subjects, the ten simulation datasets, and the authors' epochs of S6."""
    md5 = record_files(RECORD)
    jobs = [("online", s, md5[f"subject{s:02d}.zip"]) for s in range(1, 14)]
    jobs += [("offline", k, s) for k in ("auditory", "visual") for s in range(1, 6)] + [("s6",)]
    out = pool(_job, jobs)
    return {s: out[s - 1] for s in range(1, 14)}, {(d["kind"], d["subject"]): d for d in out[13:23]}, out[23], md5


# ------------------------------------------------------------------------------- simulation (Figure 2)

MATRICES = {"P1": [[3 / 8, 5 / 8], [0, 1]], "P2": [[3 / 8, 5 / 8], [2 / 18, 16 / 18]],
            "P3": [[3 / 8, 5 / 8], [2 / 10, 8 / 10], [2 / 18, 16 / 18]], "P4": [[2 / 10, 8 / 10], [2 / 18, 16 / 18]]}
N_EPOCHS = [500, 800, 1200, 1700, 2400, 3200, 4000, 4860]      # 500 to 4860 [Methods]; steps between are a standard choice
DRAWS = 20                                                     # random assignments averaged (standard choice)


def group_sizes(pi, n_target, n_non, reading):
    """Target and non-target epochs per sequence. (a) equal sequences, (b) all epochs used."""
    pi = np.array(pi)
    if reading == "a":
        size = np.full(len(pi), min(n_target / pi[:, 0].sum(), n_non / pi[:, 1].sum()))
    else:                                                      # for P3, the sizes closest to equal
        have = np.array([n_target, n_non])
        equal = np.full(len(pi), have.sum() / len(pi))
        size = equal + np.linalg.pinv(pi.T) @ (have - pi.T @ equal)
    return [np.floor(size * pi[:, i] + 1e-9).astype(int) for i in (0, 1)]


def assign(rng, target, pi, reading):
    label = np.full(len(target), -1)
    n = group_sizes(pi, target.sum(), (~target).sum(), reading)
    for cls, k in zip((target, ~target), n):
        for g, part in enumerate(np.split(rng.permutation(np.flatnonzero(cls))[:k.sum()], np.cumsum(k)[:-1])):
            label[part] = g
    return label


def simulate(job):
    """AUC per number of epochs, matrix and reading, for one dataset. job: (features, target, seed list).

    Assignment "whole": sequences are drawn over all epochs taken, then split in folds; "train": drawn within
    each training set, which then follows the matrix exactly. The pooled covariance is that of the training
    epochs, surplus epochs of reading (a) included, as it needs no labels or sequences.
    """
    x_all, y_all, seed = job
    rng = np.random.default_rng(seed)
    x_all, out = x_all.astype(float), []
    for n in N_EPOCHS:
        x, y = x_all[:n], y_all[:n]
        whole = {(m, r): [assign(rng, y, MATRICES[m], r) for _ in range(DRAWS)] for m in MATRICES for r in "ab"}
        for te in np.array_split(np.arange(n), 5):
            tr = np.setdiff1d(np.arange(n), te)
            out.append((n, "supervised", "", "", auc(x[te] @ lda_weights(x[tr], y[tr]), y[te])))
            proj = cho_solve(cho_factor(shrunk_cov(x[tr] - x[tr].mean(0))), x[te].T).T
            for m, pi in MATRICES.items():
                co = np.linalg.pinv(np.array(pi))
                co = co[0] - co[1]
                for r in "ab":
                    for how in ("whole", "train"):
                        w = np.zeros((n, DRAWS))
                        for j in range(DRAWS):
                            lab = np.full(n, -1)
                            lab[tr] = whole[m, r][j][tr] if how == "whole" else assign(rng, y[tr], pi, r)
                            for g, k in enumerate(co):
                                w[lab == g, j] = k / (lab == g).sum()
                        score = proj @ (x.T @ w)
                        out.append((n, m, r, how, np.mean([auc(score[:, j], y[te]) for j in range(DRAWS)])))
    return out


# ---------------------------------------------------------------------------------------------- classifiers
''')
t=t.replace('def load_offline(task):','def load_offline(task):',1).replace(''',
                             client_kwargs=dict(trust_env=True), skip_instance_cache=True)''',''',
                             skip_instance_cache=True)''')
# lighter memory, file inventory
t=t.replace('''    for k in FILTERS:
        e = np.concatenate(epochs.pop(k))''','''    out["files"] = [(i.filename, i.file_size, i.CRC) for i in z.infolist()]
    del z
    for k in FILTERS:
        e = np.concatenate(epochs.pop(k))''')
open(p,'w').write(t)
E
cd $TMPDIR; cat > load.py <<'E'
import sys,os,pickle,time; sys.path.insert(0,'entries/hubner-2017')
import llp,resource
if __name__=='__main__':
    t=time.time(); r=llp.load_everything(); print('load s',time.time()-t,'child maxrss GB',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
    pickle.dump(r,open(os.environ['TMPDIR']+'/all.pkl','wb')); print(os.path.getsize(os.environ['TMPDIR']+'/all.pkl')/1e9)
    import numpy as np, pandas as pd
    O=r[1]; keep=lambda d:np.repeat([c not in('Fp1','Fp2') for c in d['channels']],6)
    V={'base':lambda d:d['raw']-np.repeat(d['base'],6,1),'nobase':lambda d:d['raw'],'noFp':lambda d:(d['raw']-np.repeat(d['base'],6,1))[:,keep(d)]}
    J=[(v,k) for v in V for k in O]; R=llp.pool(llp.simulate,[(V[v](O[k]),O[k]['target'],[1,k[1]]) for v,k in J])
    T=pd.concat([pd.DataFrame(q,columns=['n','m','r','how','auc']).assign(v=v,kind=k[0],s=k[1]) for (v,k),q in zip(J,R)])
    print(T[T.n.isin([500,4860])].groupby(['kind','v','m','r','how','n']).auc.mean().unstack(['v','n']).round(1).to_string()); print('sim done',time.time()-t)
    print(T[(T.n==4860)&(T.m.isin(['supervised']))].groupby(['kind','v','s']).auc.mean().unstack().round(1))
E
v/bin/python load.py; date -u; grep -n -i "categorical" -A14 /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | head -40
```

```
load s 856.0932455062866 child maxrss GB 2.296164
2.180029736
v                            base        noFp       nobase      
n                            500   4860  500   4860   500   4860
kind     m          r how                                       
auditory P1         a train  59.8  71.6  59.8  71.7   60.2  71.6
                      whole  59.8  71.6  59.7  71.7   60.1  71.7
                    b train  59.8  72.1  59.8  72.2   60.1  72.2
                      whole  59.9  72.3  59.8  72.3   60.3  72.3
         P2         a train  56.1  65.6  56.1  65.7   56.4  65.6
                      whole  55.8  65.4  55.7  65.4   56.0  65.4
                    b train  55.4  65.4  55.4  65.5   55.6  65.5
                      whole  56.1  65.4  56.1  65.5   56.3  65.5
         P3         a train  55.2  63.8  55.1  63.9   55.5  63.8
                      whole  55.4  63.9  55.4  64.0   55.6  63.9
                    b train  53.8  60.1  53.8  60.1   53.8  60.1
                      whole  53.5  60.2  53.6  60.3   53.7  60.2
         P4         a train  52.5  56.9  52.6  56.9   52.6  56.9
                      whole  52.9  56.9  52.8  56.9   53.0  56.9
                    b train  52.6  56.8  52.7  56.9   52.5  56.8
[... 70 more lines not kept]
```

**Agent**

The low auditory P2 value (about 65.5%) holds under every variant. Next is the notebook, which I'll develop against the cached load before the one full streamed run.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/hubner-2017/llp.py'; t=open(p).read()
t=t.replace('''MAIN = "iii"
''','''OFFLINE, ONLINE = "v", "iv"
''')
a=t.index("  MAIN is iii:"); b=t.index('FILTERS "dep" is',a)
t=t[:a]+'''  OFFLINE (v) and ONLINE (iv) are the readings adopted, as an assumption. The authors' own epochs of
  this study (Zenodo 192684, which the paper cites as its data) are zero phase and hold strong activity
  at 8 to 13 Hz, which a filter with its stop band at 8 Hz would remove, so the offline analysis filtered
  both ways and 8 Hz is not the stop-band edge. Online only a forward filter is possible. '''+t[b:]
t+='''

def sentence_job(job):
    return llp_sentence(*job)


def em_job(job):
    return em_sentence(*job)


def auc_job(job):
    return supervised_auc(job[0].astype(float), job[1])
'''
open(p,'w').write(t)
E
cat > entries/hubner-2017/requirements.in <<'E'
aiohttp
fsspec
matplotlib
numpy
pandas
requests
scipy
E
cat > $TMPDIR/build.py <<'E'
import nbformat as nbf,json,os,sys
T=os.environ['TMPDIR']; res=json.load(open(T+'/res.json')) if os.path.exists(T+'/res.json') else {}
import yaml
C={c['id']:c for c in yaml.safe_load(open('claims/hubner-2017.yaml'))['claims']}
nb=nbf.v4.new_notebook(); cells=nb.cells
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip('\n')))
def code(s,*tags): cells.append(nbf.v4.new_code_cell(s.strip('\n'),metadata={'tags':list(tags)} if tags else {}))
def claim(i,src,note=''):
    md(f"### {i}\n\n> {' '.join(C[i]['statement'].split())}\n\n{note}"); code(src,'claim:'+i)
    md('**Result: '+res.get(i,'TODO**'))
exec(open(T+'/cells.py').read())
nbf.write(nb,'entries/hubner-2017/reproduce_hubner_2017.ipynb')
# dev script: cached load
s='\n'.join('print("\\n#### %s")\n'%(c.metadata.get('tags') or '')+c.source for c in cells if c.cell_type=='code')
s=s.replace('llp.load_everything()',"__import__('pickle').load(open(__import__('os').environ['TMPDIR']+'/all.pkl','rb'))").replace('plt.show()',"plt.savefig(__import__('os').environ['TMPDIR']+f'/fig{len(plt.get_fignums())}_{__import__(\"time\").time():.0f}.png',dpi=70); plt.close()")
open(T+'/dev.py','w').write("import sys; sys.path.insert(0,'entries/hubner-2017')\nimport matplotlib; matplotlib.use('Agg')\nif __name__=='__main__':\n"+'\n'.join('    '+l for l in s.split('\n')))
E
cat > $TMPDIR/cells.py <<'E'
md(res.get('header','# header'))
code('''
import time, zlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import llp
from llp import FILTERS, OFFLINE, ONLINE, TIMES, SYMBOLS

pd.set_option("display.width", 200)
start = time.time()
D, SIM, S6REF, MD5 = llp.load_everything()          # Zenodo 5831826 and, for Figure 2 and one check, 192684
S = list(D)
READINGS = ["i", "ii", "iii", "iv", "v"]             # "dep" is a check, not a reading of the paper
def seeds(claim):
    return [zlib.crc32(f"hubner-2017/{claim}".encode()) + k for k in (0, 1000, 2000, 3000, 4000)]
print(f"loaded in {(time.time() - start) / 60:.1f} min")
for k, v in FILTERS.items():
    print(k, f"{v[0]} dB, stop-band edges {v[1]:.3f} and {v[2]:.2f} Hz,", "forward and backward" if v[3] else "forward")
''')
md('''## Data check

What was loaded, and each description that the analysis relies on, checked against the values.''')
code('''
print("MD5 (matches the record's):"); [print("  ", k, v) for k, v in sorted(MD5.items())]
rows = []
for s, d in D.items():
    delay = (d["op"] - d["sw"])[d["op"] > 0]
    text = "".join(SYMBOLS[a - 1] for a in d["attended"])
    shown = d["stim"][np.arange(len(d["stim"])), d["attended"][d["char"]] - 1]
    blank = d["stim"][:, ~llp.SELECTABLE].sum(1)
    att = d["stim"][np.arange(len(d["stim"])), d["attended"][d["char"]] - 1].reshape(189, 68)
    rows.append(dict(S=s, runs=len(d["info"]), epochs=len(d["seq"]), seq1=(d["seq"] == 1).sum(), seq2=(d["seq"] == 2).sum(),
        targets=d["target"].sum(), tgt_seq1=(d["target"] & (d["seq"] == 1)).sum(), tgt_seq2=(d["target"] & (d["seq"] == 2)).sum(),
        same_sentence=text[:63] == text[63:126] == text[126:], target_is_attended=(shown == d["target"]).all(),
        highlighted=f"{d['stim'].sum(1).min()}-{d['stim'].sum(1).max()}", blanks_seq1=blank[d["seq"] == 1].max(), blanks_seq2=round(blank[d["seq"] == 2].mean(), 1),
        channels=len(d["channels"]), delay_ms=f"{np.median(delay):.0f} ({delay.min()}-{delay.max()})", no_optic=(d["op"] < 0).sum(), online_marks=len(d["online"])))
print(pd.DataFrame(rows).to_string(index=False))
print("sentence:", "".join(SYMBOLS[a - 1] for a in D[1]["attended"][:63]))
print("sequence order equal in all subjects:", all((D[s]["seq"] == D[1]["seq"]).all() for s in S))
soa = np.concatenate([np.diff(D[s]["op"].reshape(189, 68), axis=1)[(D[s]["op"].reshape(189, 68)[:, 1:] > 0) & (D[s]["op"].reshape(189, 68)[:, :-1] > 0)] for s in S])
print(f"optical onset asynchrony: median {np.median(soa):.0f} ms, 1st to 99th percentile {np.percentile(soa, 1):.0f} to {np.percentile(soa, 99):.0f} ms")
crc = pd.Series({n: c for s in S for n, z, c in D[s]["files"] if n.endswith(".eeg")})
print(f"{len(crc)} .eeg files, {crc.duplicated().sum()} with the content of another")
sd = {s: np.sqrt((D[s]["feat"][OFFLINE] ** 2).mean()) for s in S}
print("root mean square of the features, uV:", {s: round(float(v), 1) for s, v in sd.items()})
print("simulation data:", {k: (d["raw"].shape, int(d["target"].sum()), d["times"]) for k, d in SIM.items() if k[1] == 1}, "same shape for T1 to T5:", len({(k[0], d["raw"].shape, d["target"].sum()) for k, d in SIM.items()}) == 2)
''','sanity')
md('''The counts are those the paper gives: 12852 epochs, 6048 of sequence 1 (3 of 8 targets) and 6804 of sequence 2 (2 of 18), 12 symbols per highlight, blanks in sequence 2 only, an asynchrony of 250 ms, 31 EEG channels, and the same 63 characters three times. The meaning of the marker codes was inferred, and these checks support it. The clock of the EEG and of the markers is checked by the latency of the responses below (Table 1).

### Problems in the data

Each cell below shows one problem and can be run on its own after the loading cell.''')
code('''
codes = {"S 21 / S 22": "start of a highlight, sequence 1 / 2", "S201-S242": "symbol highlighted (grid position)",
         "S101-S142": "the same, for the symbol to be copied", "S 50 / S 51": "character correct / wrong online"}
print("codes used, none of them described in the record or in the files:", codes)
rec = np.full((13, 3, 63), -1)
for i, s in enumerate(S):
    for c, v in D[s]["online"]:
        rec[i, c // 63, c % 63] = v
print("characters with a recorded online outcome, by subject and sentence"); print(pd.DataFrame((rec >= 0).sum(2), index=S, columns=[1, 2, 3]).T.to_string())
print("correct online where recorded, %"); print(pd.DataFrame(np.where((rec >= 0).any(2), 100 * (rec == 1).sum(2) / np.maximum((rec >= 0).sum(2), 1), np.nan).round(1), index=S, columns=[1, 2, 3]).T.to_string())
''','finding-online-outcome-codes')
code('''
print("run, highlights, optical markers"); [print("  ", *q) for q in D[6]["info"] if "Block2" in q[0]]
print("other subjects with a subfolder of runs:", [s for s in S if any("without_optical" in n for n, *_ in D[s]["files"]) and s != 6])
print("highlights without an optical marker within 200 ms:", {s: int((D[s]["op"] < 0).sum()) for s in S})
print("other files:", sorted({n.split("/", 1)[1] for s in S for n, *_ in D[s]["files"] if "presession/" in n and n[-1] != "/"}), "in subjects", [s for s in S if any("presession" in n for n, *_ in D[s]["files"])])
''','finding-s6-no-optical-markers')
code('''
# the authors' own epochs of S6 (Zenodo 192684) against epochs cut here, per run: best shift and correlation
order = [S6REF["channels"].index(c) for c in D[6]["channels"]]
print("same symbols and labels:", (S6REF["stim"] == D[6]["stim"]).all(), (S6REF["target"] == D[6]["target"]).all())
def compare(k, runs):
    ch = np.concatenate([np.arange(q * 7, q * 7 + 7) for q in runs])
    a, b = S6REF["sums"][ch][..., order], D[6]["sums"][k][ch].sum(1)[:, :, 1:]
    r = {n: np.corrcoef(a[:, :, max(n, 0):90 + min(n, 0)].ravel(), b[:, :, max(-n, 0):90 - max(n, 0)].ravel())[0, 1] for n in range(-5, 13)}
    best = max(r, key=r.get)
    return f"r at 0 ms {r[0]:.3f}, best {r[best]:.3f} at {10 * best} ms"
no = [i for i, q in enumerate(D[6]["info"]) if q[2] == 0]
for k in FILTERS:
    print(f"filter {k:4s} runs with optical markers: {compare(k, [i for i in range(27) if i not in no])}; without: {compare(k, no)}")
f, y = S6REF["feat"].astype(float), S6REF["target"]
print("supervised AUC of S6, authors' epochs: %.2f (folds), %.2f (pooled); epochs cut here: %.2f; Table 1: 97.12" % (*llp.supervised_auc(f, y), llp.supervised_auc(D[6]["feat"][OFFLINE].astype(float), y)[0]))
''','finding-authors-epochs')
md('''In the authors' epochs of S6 the four runs without optical markers are cut 60 ms too early, the usual delay of the software marker, and their supervised AUC is close to Table 1. The other runs match a zero phase filter, best the fitted pass band of about 0.5 to 13 Hz and next reading v. Epochs of these runs are cut here at the software marker plus the subject's median delay.

## Simulations (Figure 2)

These claims use the paper's other deposit, Zenodo 192684. Both readings of how epochs are shared between sequences are run, (a) equal sequences and (b) all epochs used, each with the assignment drawn over all epochs taken or within each training set.''')
code('''
t0 = time.time()
sim_seeds = seeds("fig2-llp-above-chance")
jobs = [(k, q) for q in sim_seeds for k in SIM]
feat = {k: d["raw"] - np.repeat(d["base"], 6, 1) for k, d in SIM.items()}
out = llp.pool(llp.simulate, [(feat[k], SIM[k]["target"], [q, k[1], len(k[0])]) for k, q in jobs])
F2 = pd.concat([pd.DataFrame(o, columns=["n", "m", "share", "drawn", "auc"]).assign(task=k[0], s=k[1], seed=q) for (k, q), o in zip(jobs, out)])
M2 = F2.groupby(["seed", "task", "share", "drawn", "m", "n"]).auc.mean()        # over folds and subjects
sup = {(q, t): M2[q, t, "", "", "supervised"] for q in sim_seeds for t in ("auditory", "visual")}
READ2 = [(a, b) for a in "ab" for b in ("whole", "train")]
curves = {(q, t, *r): M2[q, t, r[0], r[1]].unstack("n") for q in sim_seeds for t in ("auditory", "visual") for r in READ2}
NAF = {m: len(v) * (np.linalg.pinv(np.array(v)) ** 2).sum() for m, v in llp.MATRICES.items()}
print(f"{(time.time() - t0) / 60:.1f} min")
''')
claim('fig2-llp-above-chance','''
for t in ("auditory", "visual"):
    print(t, "supervised", sup[sim_seeds[0], t].round(1).to_dict())
    for r in READ2:
        print("reading", r); print(curves[(sim_seeds[0], t, *r)].round(1).to_string())
low = {(t, *r): [round(curves[(q, t, *r)].values.min(), 2) for q in sim_seeds] for t in ("auditory", "visual") for r in READ2}
print("lowest subject-averaged AUC over matrices and epochs, five seeds"); [print("  ", k, v) for k, v in low.items()]
one = F2[(F2.seed == sim_seeds[0]) & (F2.n == 4860) & (F2.share == "a") & (F2.drawn == "whole")].groupby(["task", "m", "s"]).auc.mean().unstack()
print("per subject at 4860 epochs, reading a, whole"); print(one.round(1).to_string())
''')
code('''
color = {"supervised": "#5f5f5f", "P1": "#257de0", "P2": "#f47230", "P3": "#00b894", "P4": "#f2a600"}
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True, layout="constrained")
for a, t in zip(ax, ("auditory", "visual")):
    c = curves[(sim_seeds[0], t, "a", "whole")]
    for m in color:
        y = sup[sim_seeds[0], t] if m == "supervised" else c.loc[m]
        a.plot(.8 * np.array(llp.N_EPOCHS), y.values, lw=2, color=color[m], label=m if m == "supervised" else f"{m} (NAF {NAF[m]:.0f})")
    a.set(title=t, xlabel="training epochs", ylim=(48, 101)); a.grid(alpha=.25); a.spines[["top", "right"]].set_visible(False)
ax[0].set_ylabel("AUC (%)"); ax[0].legend(frameon=False, fontsize=8, loc="upper left"); plt.show()
print("plotted range", round(min(curves[(sim_seeds[0], t, "a", "whole")].values.min() for t in ("auditory", "visual")), 1), "to", round(max(v.max() for (q, t), v in sup.items() if q == sim_seeds[0]), 1))
''')
claim('fig2-visual-better-than-auditory','''
for r in READ2:
    for q in sim_seeds:
        a, v = curves[(q, "auditory", *r)][4860], curves[(q, "visual", *r)][4860]
        print(r, "auditory", a.round(1).to_dict(), "visual", v.round(1).to_dict(), "| P1, P2 auditory > 70:", bool(a.P1 > 70), bool(a.P2 > 70), "| visual higher, all four:", bool((v > a).all()), "| visual P1 to P3 at least 95:", [bool(v[m] >= 95) for m in ("P1", "P2", "P3")])
# variants with the first seed: no baseline correction (the files have none), and Fp1 and Fp2 dropped
var = {"no baseline": lambda d: d["raw"], "without Fp1, Fp2": lambda d: (d["raw"] - np.repeat(d["base"], 6, 1))[:, np.repeat([c not in ("Fp1", "Fp2") for c in d["channels"]], 6)]}
for name, f in var.items():
    o = llp.pool(llp.simulate, [(f(SIM[k]), SIM[k]["target"], [sim_seeds[0], k[1], len(k[0])]) for k in SIM])
    x = pd.concat([pd.DataFrame(a, columns=["n", "m", "share", "drawn", "auc"]).assign(task=k[0]) for k, a in zip(SIM, o)])
    print("variant", name); print(x[(x.n == 4860) & (x.m != "supervised")].groupby(["task", "share", "drawn", "m"]).auc.mean().unstack().round(1).to_string())
''')
claim('fig2-naf-ranking','''
print("noise amplification factors", {m: round(v, 2) for m, v in NAF.items()}, "paper 22, 38, 56, 375")
for r in READ2:
    for t in ("auditory", "visual"):
        res = []
        for q in sim_seeds:
            c = curves[(q, t, *r)]; down = lambda v: bool((np.diff(v.loc[["P1", "P2", "P3", "P4"]].values) < 0).all())
            res.append((down(c.mean(1)), down(c[4860]), sum(down(c[n]) for n in llp.N_EPOCHS)))
        print(r, t, "order holds (averaged, at 4860, number of 8 points), five seeds:", res)
''')
claim('fig2-llp-needs-more-data','''
for r in READ2:
    for t in ("auditory", "visual"):
        res = []
        for q in sim_seeds:
            c = curves[(q, t, *r)]; gap = sup[q, t] - c
            res.append((round(float(gap.values.min()), 2), round(float((c[4860] - c[500]).min()), 1)))
        print(r, t, "(smallest supervised minus LLP, smallest rise from 500 to 4860 epochs), five seeds:", res)
''')
claim('fig2-two-sequences-beat-three','''
for r in READ2:
    print(r, {t: [round(float((curves[(q, t, *r)].loc["P2"] - curves[(q, t, *r)].loc["P3"]).mean()), 2) for q in sim_seeds] for t in ("auditory", "visual")}, "P2 minus P3, averaged over the numbers of epochs, five seeds")
print("NAF P2 %.1f, P3 %.1f" % (NAF["P2"], NAF["P3"]))
''')
md('''## Evoked responses and supervised classification (Figure 3, Table 1)''')
code('''
def erp(d, k):
    return d["sums"][k].sum((0, 1)) / d["counts"].sum((0, 1))[:, None, None]                   # target, non-target
def peaks(d, k):
    e, o, c = erp(d, k), d["channels"].index("O1"), d["channels"].index("Cz")
    w, q = (TIMES >= 100) & (TIMES <= 200), (TIMES >= 250) & (TIMES <= 500)
    return [e[0][w, o].min(), TIMES[w][e[0][w, o].argmin()], e[1][w, o].min(), e[0][q, c].max(), TIMES[q][e[0][q, c].argmax()]]
P = {k: pd.DataFrame([peaks(D[s], k) for s in S], index=S, columns=["N150", "N150 ms", "N150 non-target", "P300", "P300 ms"]) for k in FILTERS}
TABLE1 = pd.DataFrame({"N150": [-9.76, -11.11, -5.63, -9.48, -7.59, -12.17, -7.79, -3.57, -13.25, -12.01, -2.93, -4.35, -4.10],
    "N150 ms": [150, 150, 170, 160, 160, 170, 150, 180, 140, 140, 180, 150, 160], "P300": [2.72, 1.48, 1.94, -.25, 1.15, .65, 1.13, 3.87, .11, 3.67, 1.31, 3.49, 3.57],
    "P300 ms": [340, 400, 500, 500, 410, 470, 450, 360, 380, 380, 300, 370, 370], "AUC": [98.85, 98.73, 98.06, 99.82, 97.05, 97.12, 99.92, 91.69, 99.56, 99.72, 89.18, 98.89, 98.45]}, index=S)   # the paper's Table 1, to compare with
jobs = [(s, k, f) for s in S for k in FILTERS for f in ("feat", "feat_sw")]
AUC = dict(zip(jobs, llp.pool(llp.auc_job, [(D[s][f][k], D[s]["target"]) for s, k, f in jobs], chunksize=4)))
fig, ax = plt.subplots(figsize=(7, 3.6), layout="constrained")
for ci, (cls, col) in enumerate((("target", "#257de0"), ("non-target", "#f47230"))):
    for ch, lw in (("O1", 2.6), ("Cz", 1.2)):
        g = np.mean([erp(D[s], OFFLINE)[ci][:, D[s]["channels"].index(ch)] for s in S], 0)
        ax.plot(TIMES, g, lw=lw, color=col, label=f"{cls}, {ch}")
        print(f"grand average {cls} {ch}: {g.min():.2f} to {g.max():.2f} uV")
ax.set(xlabel="ms from optical onset", ylabel="uV", title="Grand average, 13 subjects (reading v)"); ax.grid(alpha=.25); ax.spines[["top", "right"]].set_visible(False); ax.legend(frameon=False, fontsize=8); plt.show()
''')
claim('fig3-n150','''
print("reading v and Table 1, per subject"); print(P[OFFLINE].join(TABLE1[["N150", "N150 ms"]], rsuffix=" paper").round(2)[["N150", "N150 paper", "N150 ms", "N150 ms paper", "N150 non-target"]].to_string())
for k in FILTERS:
    m = P[k].mean(); g = [np.mean([erp(D[s], k)[c][:, D[s]["channels"].index("O1")] for s in S], 0)[(TIMES >= 100) & (TIMES <= 200)].min() for c in (0, 1)]
    print(f"{k:4s} N150 {m['N150']:.2f} uV ({abs(m['N150'] + 7.98) <= .798}), {m['N150 ms']:.1f} ms ({abs(m['N150 ms'] - 158.46) <= 15.85}); grand average minimum target {g[0]:.2f}, non-target {g[1]:.2f}, below half: {abs(g[1]) < abs(g[0]) / 2}; correlation with Table 1 over subjects {np.corrcoef(P[k]['N150'], TABLE1['N150'])[0, 1]:.3f}")
''')
claim('fig3-p300','''
print(P[OFFLINE].join(TABLE1[["P300", "P300 ms"]], rsuffix=" paper").round(2)[["P300", "P300 paper", "P300 ms", "P300 ms paper"]].to_string())
for k in FILTERS:
    m = P[k].mean()
    print(f"{k:4s} P300 {m['P300']:.2f} uV ({abs(m['P300'] - 1.91) <= .191}), {m['P300 ms']:.1f} ms ({abs(m['P300 ms'] - 402.31) <= 40.23}); correlation with Table 1 {np.corrcoef(P[k]['P300'], TABLE1['P300'])[0, 1]:.3f}")
''')
claim('table1-supervised-auc','''
tab = pd.DataFrame({k: [AUC[s, k, "feat"][0] for s in S] for k in FILTERS}, index=S); tab["Table 1"] = TABLE1["AUC"]
print(tab.round(2).to_string()); print("mean", tab.mean().round(2).to_dict())
print("mean, outputs pooled over folds", {k: round(np.mean([AUC[s, k, "feat"][1] for s in S]), 2) for k in FILTERS})
''')
claim('optical-markers-improve-auc','''
for k in FILTERS:
    o, w = (np.array([AUC[s, k, f][0] for s in S]) for f in ("feat", "feat_sw")); g = o - w; no6 = np.array(S) != 6
    print(f"{k:4s} optical {o.mean():.2f}, software {w.mean():.2f}: gain {g.mean():.3f} points, relative {100 * (o.mean() / w.mean() - 1):.3f}%; without S6 {g[no6].mean():.3f}; positive in {(g > 0).sum()} of 13; per subject {g.round(2)}")
''')
md('''## Homogeneity (Figure 4)''')
claim('homogeneity-bootstrap','''
alpha = .05 / 13
rows = [(k, ch, t, [f"S{s} {c}" for s in S for c in ("target", "non-target") if D[s]["boot"][k][c, ch][t] < alpha]) for k in FILTERS for ch in ("29", "31") for t in ("paired", "two_sample")]
print(f"significant at {alpha:.5f}"); [print(f"  {k:4s} {ch} channels, {t:10s}: {len(v)} {v}") for k, ch, t, v in rows]
print("p-values, reading v, 31 channels"); print(pd.DataFrame({(c, t): [D[s]["boot"][OFFLINE][c, "31"][t] for s in S] for c in ("target", "non-target") for t in ("paired", "two_sample")}, index=S).round(5).to_string())
print("mean change of the squared distance, sequence 1 mean minus sequence 2 mean, %:", {c: [round(100 * D[s]["boot"][OFFLINE][c, "31"]["diff"], 2) for s in S] for c in ("target", "non-target")})
''')
claim('fig4-s11-sequences-similar','''
win = [(50, 120), (120, 200), (201, 380), (381, 700)]
def seq_erp(d, k):
    return d["sums"][k].sum(0) / d["counts"].sum(0)[..., None, None]                           # sequence x class
on = TIMES >= 0
def corr4(d, k):
    e = seq_erp(d, k)
    return [np.corrcoef(e[0, c][on, d["channels"].index(ch)], e[1, c][on, d["channels"].index(ch)])[0, 1] for c in (0, 1) for ch in ("O1", "Cz")]
cols = ["target O1", "target Cz", "non-target O1", "non-target Cz"]
for k in FILTERS:
    print(f"S11, filter {k:4s}", dict(zip(cols, np.round(corr4(D[11], k), 3))))
print("all subjects, reading v"); print(pd.DataFrame([corr4(D[s], OFFLINE) for s in S], index=S, columns=cols).round(3).to_string())
e = seq_erp(D[11], OFFLINE)
print("S11 scalp pattern correlations between sequences:", {f"{c} {w}": round(np.corrcoef(*[e[q, i][(TIMES >= w[0]) & (TIMES <= w[1])].mean(0) for q in (0, 1)])[0, 1], 3) for i, c in enumerate(("target", "non-target")) for w in win})
''')
md('''## Reconstructed means (Figure 5)''')
claim('fig5ab-reconstructed-means','''
def reconstructed(d, k, chars=slice(None)):
    m = d["sums"][k][chars].sum((0, 2)) / d["counts"][chars].sum((0, 2))[:, None, None]
    return llp.llp_means(m)
for k in FILTERS:
    r, e = reconstructed(D[6], k), erp(D[6], k); o = D[6]["channels"].index("O1"); w = (TIMES >= 100) & (TIMES <= 200)
    print(f"S6 {k:4s} correlation target {np.corrcoef(r[0][on].ravel(), e[0][on].ravel())[0, 1]:.4f}, non-target {np.corrcoef(r[1][on].ravel(), e[1][on].ravel())[0, 1]:.4f}; N150 at O1 reconstructed {r[0][w, o].min():.2f}, true {e[0][w, o].min():.2f} uV")
r, e = reconstructed(D[6], OFFLINE), erp(D[6], OFFLINE)
print("scalp patterns:", {f"{c} {w}": round(np.corrcoef(*[z[i][(TIMES >= w[0]) & (TIMES <= w[1])].mean(0) for z in (r, e)])[0, 1], 3) for i, c in enumerate(("target", "non-target")) for w in win})
print("all subjects, reading v (target, non-target):", {s: tuple(round(np.corrcoef(reconstructed(D[s], OFFLINE)[c][on].ravel(), erp(D[s], OFFLINE)[c][on].ravel())[0, 1], 3) for c in (0, 1)) for s in S})
''')
claim('fig5c-mean-convergence','''
from scipy.stats import spearmanr
NC = [1, 3, 7, 14, 28, 42, 63]; w = (TIMES >= 120) & (TIMES <= 200); d = D[6]; occ = [d["channels"].index(c) for c in ("O1", "O2")]; fc = [d["channels"].index(c) for c in ("Fz", "Cz")]
for k in FILTERS:
    for b in (0, 1, 2):
        pat = np.array([reconstructed(d, k, slice(b * 63, b * 63 + n))[0][w].mean(0) for n in NC])
        for ref in ("sentence", "all"):
            c = slice(b * 63, b * 63 + 63) if ref == "sentence" else slice(None)
            true = (d["sums"][k][c].sum((0, 1)) / d["counts"][c].sum((0, 1))[:, None, None])[0][w].mean(0)
            dist = np.linalg.norm(pat - true, axis=1); neg = pat[:, occ].mean(1)
            ok1 = spearmanr(NC, dist)[0] < 0 and dist[-1] < dist[:3].min(); ok2 = neg[-1] > neg[0] and neg[0] < 0
            if k in READINGS or ref == "all":
                print(f"{k:4s} sentence {b + 1}, against {ref:8s}: distance {dist.round(1)} rho {spearmanr(NC, dist)[0]:.2f} falls {bool(ok1)}; O1 and O2 {neg.round(1)} (true {true[occ].mean():.1f}) weaker {bool(ok2)}" + (f"; Fz {pat[:, fc[0]].round(1)}, Cz {pat[:, fc[1]].round(1)}" if k == OFFLINE and ref == "all" else ""))
''')
md('''## Online spelling (Figure 6)

The recordings mark whether a character was right online for 23 of the 39 sentences. Those outcomes are the paper's own result and are used as they are. For the other 16 sentences, and two characters of S12, the online procedure is recomputed under both readings: (a) a character is decoded by the classifier that includes its own epochs, (b) by the classifier of the characters before it.''')
code('''
jobs = [(s, b, k) for s in S for b in (1, 2, 3) for k in FILTERS]
def part(s, b, k):
    d, i = D[s], D[s]["block"] == b
    return d["feat"][k][i], d["seq"][i], d["stim"][i], d["target"][i]
L = dict(zip(jobs, llp.pool(llp.sentence_job, [part(*j) for j in jobs], chunksize=4)))
ATT = np.array([D[s]["attended"].reshape(3, 63) for s in S])
right = {(k, r): np.array([[L[s, b, k][r] for b in (1, 2, 3)] for s in S]) == ATT for k in FILTERS for r in ("a", "b", "posthoc")}
have = rec >= 0
mixed = {(k, r): np.where(have, rec == 1, right[k, r]) for k in FILTERS for r in "ab"}
print(f"recorded: {have.sum()} characters, {100 * (rec == 1).sum() / have.sum():.1f}% correct; first characters of a sentence: {(rec[:, :, 0] == 1).sum()} of {have[:, :, 0].sum()} correct")
for k in FILTERS:
    for r in "ab":
        x = right[k, r]
        print(f"{k:4s} ({r}) same characters recomputed: {100 * x[have].mean():.1f}% correct, agrees with the record in {100 * (x[have] == (rec[have] == 1)).mean():.1f}%; first characters correct {x[:, :, 0][have[:, :, 0]].sum()}")
ON = mixed[ONLINE, "b"]
''')
claim('fig6a-online-accuracy','''
for (k, r), x in mixed.items():
    print(f"{k:4s} ({r}) recorded where held, else recomputed: {100 * x.mean():.1f}%; all recomputed: {100 * right[k, r].mean():.1f}%")
print(f"chance {100 / llp.SELECTABLE.sum():.1f}% ({llp.SELECTABLE.sum()} symbols); adopted (iv, b): {ON.sum()} of {ON.size}; per sentence {100 * ON.mean((0, 2)).round(3)}")
''')
claim('fig6a-accuracy-after-ramp-up','''
for (k, r), x in mixed.items():
    print(f"{k:4s} ({r}) characters 1 to 7: {100 * x[:, :, :7].mean():.1f}%; from 7, 8, 9 on: {[round(100 * x[:, :, n:].mean(), 1) for n in (6, 7, 8)]}")
print("recorded sentences only, from character 8:", round(100 * (rec[:, :, 7:] == 1).sum() / have[:, :, 7:].sum(), 1))
''')
claim('fig6a-all-but-s11','''
print(pd.DataFrame({f"{k} {r}": 100 * x.mean((1, 2)) for (k, r), x in mixed.items() if k != "dep"}, index=S).round(1).T.to_string())
print("characters recorded online, per subject", dict(zip(S, have.sum((1, 2)).tolist())))
''')
claim('s4-performs-well-despite-violation','''
i4 = S.index(4)
for (k, r), x in mixed.items():
    print(f"{k:4s} ({r}) S4 {100 * x[i4].mean():.1f}%, average {100 * x.mean():.1f}%; post hoc errors of S4 {(~right[k, 'posthoc'][i4]).sum()}")
print("S4 target test, reading v, paired: p =", {ch: round(D[4]["boot"][OFFLINE]["target", ch]["paired"], 5) for ch in ("29", "31")}, "against", round(alpha, 5))
''')
claim('s11-low-snr','''
for k in FILTERS:
    a = pd.Series({s: AUC[s, k, "feat"][0] for s in S}); diff = (P[k]["N150 non-target"] - P[k]["N150"])
    p11 = min(D[11]["boot"][k][c, ch]["paired"] for c in ("target", "non-target") for ch in ("29", "31"))
    print(f"{k:4s} (1) lowest AUC S{a.idxmin()} {a.min():.2f}, next S{a.drop(a.idxmin()).idxmin()} {a.drop(a.idxmin()).min():.2f}, within 3.92 of 89.18: {abs(a[11] - 89.18) <= 3.92}; (2) smallest N150 difference S{diff.idxmin()} {diff.min():.2f} uV, next {diff.drop(diff.idxmin()).min():.2f}; (3) smallest p of S11, any combination {p11:.4f}")
''')
claim('fig6b-post-hoc','''
for k in FILTERS:
    e = (~right[k, "posthoc"]).sum((1, 2)); print(f"{k:4s} errors per subject {dict(zip(S, e.tolist()))}: at most one in {(e <= 1).sum()}; correct {100 * right[k, 'posthoc'].mean():.1f}%")
x = right[OFFLINE, "posthoc"]; print("reading v, errors per sentence", {s: (~x[i]).sum(1).tolist() for i, s in enumerate(S)})
print("last character (the full stop) wrong post hoc in", int((~x[:, :, 62]).sum()), "sentences; subjects with at most one error in characters 1 to 62:", int(((~x[:, :, :62]).sum((1, 2)) <= 1).sum()))
''')
claim('fig6b-resolves-online-errors','''
for (k, r), x in mixed.items():
    k2 = OFFLINE if k == ONLINE else k
    for h in dict.fromkeys((k, k2)):
        p = right[h, "posthoc"]; print(f"online {k:4s} ({r}), post hoc {h:4s}: {(~x).sum()} wrong online, {100 * p[~x].mean():.1f}% of them right post hoc; right online and wrong post hoc {(x & ~p).sum()}")
''')
md('''## LLP against EM (Figure 7)

Both decoders are re-run on the stored epochs, with the offline filter. EM is the OA-US procedure of Kindermans et al. (2012); its parameters are in `llp.em_sentence`. Five seeds are run, those of the claim fig7a-em-dichotomous, for all claims on EM.''')
code('''
t0 = time.time()
em_seeds = seeds("fig7a-em-dichotomous"); SENT = [(s, b) for s in S for b in (1, 2, 3)]
CONF = [(OFFLINE, True, False), (OFFLINE, False, False), (OFFLINE, True, True)] + [(k, True, False) for k in READINGS if k != OFFLINE]
jobs = []
for k, bias, z in CONF:
    for i, (s, b) in enumerate(SENT):
        x, _, st, y = part(s, b, k)
        jobs.append((x / x.std(0) if z else x, st, y, [[q, i] for q in em_seeds], bias))
o = llp.pool(llp.em_job, jobs, chunksize=2)
EM = {c: np.array(o[i * 39:(i + 1) * 39]).transpose(1, 0, 2) for i, c in enumerate(CONF)}          # seed x sentence x character
LLP = {k: np.array([L[s, b, k]["curve"] for s, b in SENT]) for k in FILTERS}
WHOLE = {k: np.array([L[s, b, k]["whole"] for s, b in SENT]) for k in FILTERS}
SUP = {k: np.array([v[0] for v in llp.pool(llp.auc_job, [(part(s, b, k)[0], part(s, b, k)[3]) for s, b in SENT], chunksize=4)]) for k in READINGS}
name = lambda c: f"{c[0]}, {'bias' if c[1] else 'no bias'}{', features scaled to unit variance' if c[2] else ''}"
print(f"{(time.time() - t0) / 60:.1f} min")
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True, layout="constrained")
for a, c, n, col in ((ax[0], LLP[OFFLINE], "LLP", "#257de0"), (ax[1], EM[CONF[0]][0], "EM, first seed", "#f47230")):
    a.plot(np.arange(1, 64), c.T, color=col, lw=.7, alpha=.45); a.plot(np.arange(1, 64), c.mean(0), color="#1a1a1a", lw=2.2, ls="--", label="mean of 39 sentences")
    a.set(title=n, xlabel="characters", ylim=(0, 101)); a.grid(alpha=.25); a.spines[["top", "right"]].set_visible(False); a.legend(frameon=False, loc="lower right")
    print(n, "plotted range", c.min().round(1), "to", c.max().round(1))
ax[0].set_ylabel("AUC (%)"); plt.show()
''')
claim('fig7a-llp-steady-improvement','''
for what, C_ in (("epochs so far", LLP), ("whole sentence", WHOLE)):
    for k in FILTERS:
        c = C_[k]; print(f"{what:14s} {k:4s} mean after 1, 5, 20, 63 characters {c.mean(0)[[0, 4, 19, 62]].round(1)}; lowest value {c.min():.1f}; sentences at or below 50% at some point {(c.min(1) <= 50).sum()}")
''')
claim('fig7a-em-dichotomous','''
for c in CONF:
    x = EM[c][:, :, 9]; hi, lo = (x >= 95).sum(1), (x < 70).sum(1)
    print(f"{name(c)}: after 10 characters, sentences at 95% or more {hi}, below 70% {lo}; both groups in {((hi >= 39 / 4) & (lo >= 4)).sum()} of 5 seeds")
x = EM[CONF[0]][0]; print("first seed, sentences below 70% after 5, 10, 20, 30, 63 characters", [(int((x[:, n - 1] < 70).sum())) for n in (5, 10, 20, 30, 63)])
print("subjects of the sentences below 70% after 10:", sorted(SENT[i][0] for i in np.flatnonzero(x[:, 9] < 70)))
''')
claim('fig7b-after-five-characters','''
for k in FILTERS:
    v = LLP[k][:, 4]; print(f"LLP {k:4s} after 5 characters {v.min():.1f} to {v.max():.1f}; within 65 to 90: {((v >= 65) & (v <= 90)).sum()} of 39; all within 58.5 to 99: {bool(((v >= 58.5) & (v <= 99)).all())}")
for c in CONF:
    x = EM[c][:, :, 4]; v = LLP[c[0]][:, 4]
    print(f"EM {name(c)}: ranges {[(round(a, 1), round(b, 1)) for a, b in zip(x.min(1), x.max(1))]}; below 50: {(x < 50).sum(1)}, 95 or more: {(x >= 95).sum(1)}; all parts hold in {sum((q.min() < 50) & (q.max() >= 95) & (np.ptp(q) > np.ptp(v)) for q in x)} of 5 seeds")
''')
claim('fig7a-em-beats-llp-at-end','''
for c in CONF:
    x = EM[c][:, :, 62]; v = LLP[c[0]][:, 62]; u = SUP[c[0]].mean()
    print(f"{name(c)}: EM above LLP in {(x > v).sum(1)} of 39; mean EM {x.mean(1).round(2)}, LLP {v.mean():.2f}, supervised {u:.2f}; EM within 4.7 points: {[bool(abs(a - u) <= 4.7) for a in x.mean(1)]}")
''')
claim('fig7a-llp-and-em-lead-at-different-times','''
for c in CONF:
    x, v = EM[c].mean(1), LLP[c[0]].mean(0)
    print(f"{name(c)}: characters 1 to 3, LLP {v[:3].mean():.1f}, EM {x[:, :3].mean(1).round(1)}; after 63, LLP {v[62]:.1f}, EM {x[:, 62].round(1)}; EM average above LLP for good from character {[int(np.flatnonzero(q <= v).max() + 2) if (q <= v).any() else 1 for q in x]}")
''')
md(res.get('summary','## Summary'))
code('''print(f"total {(time.time() - start) / 60:.1f} min")''')
E
python3 $TMPDIR/build.py && cd  && time $TMPDIR/v/bin/python $TMPDIR/dev.py > $TMPDIR/dev.txt 2>&1; wc $TMPDIR/dev.txt; tail -3 $TMPDIR/dev.txt; date -u
```

```
real	7m53.106s
user	28m56.848s
sys	0m40.196s
  695  9793 66088 /tmp/claude-1001/dev.txt

#### 
total 7.8 min
Sun Dec 27 12:26:14 UTC 2026
```

**Agent**

The analysis runs cleanly in 8 minutes on cached data. Reading the results now.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 1,330p dev.txt | cut -c1-420
```

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c3aeef3-0640-4186-a0c3-86e452d1deb5/tool-results/bj61zk50j.txt

Preview (first 2KB):
#### 
loaded in 0.0 min
i 20 dB, stop-band edges 0.500 and 8.00 Hz, forward
ii 50 dB, stop-band edges 0.500 and 8.00 Hz, forward
iii 20 dB, stop-band edges 0.500 and 8.00 Hz, forward and backward
iv 20 dB, stop-band edges 0.337 and 11.88 Hz, forward
v 20 dB, stop-band edges 0.337 and 11.88 Hz, forward and backward
dep 80 dB, stop-band edges 0.036 and 160.00 Hz, forward and backward

#### ['sanity']
MD5 (matches the record's):
   subject01.zip 24ab766073e777484dc74592e83b7396
   subject02.zip 2d7ba94cfb8ffb81d499a15fe3c12afd
   subject03.zip a3402104af491c4e54ae9fe210cb3a5e
   subject04.zip 6490cb0441a7cc272912940828ec306f
   subject05.zip 4ab9046c13afe8f721361ec8ccef073a
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 331,700p dev.txt | cut -c1-520
```

```
<persisted-output>
Output too large (34.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c3aeef3-0640-4186-a0c3-86e452d1deb5/tool-results/bbq1o6m0n.txt

Preview (first 2KB):
grand average non-target Cz: -1.21 to 0.81 uV

#### ['claim:fig3-n150']
reading v and Table 1, per subject
     N150  N150 paper  N150 ms  N150 ms paper  N150 non-target
1   -8.24       -9.76      140            150            -0.44
2  -10.06      -11.11      150            150            -2.34
3   -5.15       -5.63      170            170            -0.56
4   -8.51       -9.48      150            160            -0.96
5   -6.93       -7.59      160            160            -1.59
6  -13.26      -12.17      170            170            -0.37
7   -6.79       -7.79      140            150            -0.06
8   -2.86       -3.57      180            180            -0.04
9  -12.08      -13.25      140            140            -2.81
10 -11.34      -12.01      130            140            -1.41
11  -2.61       -2.93      180            180            -2.30
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 40,150p dev.txt | cut -c1-330 | head -c 14500
```

```
sentence: FRANZY_JAGT_IM_KOMPLETT_VERWAHRLOSTEN_TAXI_QUER_DURCH_FREIBURG.
sequence order equal in all subjects: True
optical onset asynchrony: median 267 ms, 1st to 99th percentile 233 to 284 ms
363 .eeg files, 0 with the content of another
root mean square of the features, uV: {1: 9.8, 2: 8.7, 3: 8.6, 4: 7.3, 5: 11.2, 6: 11.6, 7: 8.0, 8: 7.0, 9: 8.1, 10: 8.6, 11: 9.1, 12: 7.6, 13: 10.7}
simulation data: {('auditory', 1): ((4860, 378), 810, (-190, 1200)), ('visual', 1): ((4860, 378), 810, (-190, 700))} same shape for T1 to T5: True

#### ['finding-online-outcome-codes']
codes used, none of them described in the record or in the files: {'S 21 / S 22': 'start of a highlight, sequence 1 / 2', 'S201-S242': 'symbol highlighted (grid position)', 'S101-S142': 'the same, for the symbol to be copied', 'S 50 / S 51': 'character correct / wrong online'}
characters with a recorded online outcome, by subject and sentence
   1   2   3   4   5   6   7   8   9   10  11  12  13
1   0   0   0   0   0   0  63  63  63  63  63  63  63
2   0   0   0   0   0  63  63  63  63  63  63  61  63
3   0   0   0   0   0  63  63  63  63  63  63  63  63
correct online where recorded, %
   1   2   3   4   5     6     7     8     9     10    11    12    13
1 NaN NaN NaN NaN NaN   NaN  88.9  73.0  90.5  95.2  31.7  93.7  87.3
2 NaN NaN NaN NaN NaN  95.2  93.7  74.6  93.7  92.1  27.0  86.9  84.1
3 NaN NaN NaN NaN NaN  95.2  90.5  71.4  96.8  92.1  30.2  88.9  84.1

[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 150,330p dev.txt | cut -c1-430 | head -c 24000 | tail -c 17000
```

```
93.8, 'P3': 91.7, 'P4': 77.5} | P1, P2 auditory > 70: True False | visual higher, all four: True | visual P1 to P3 at least 95: [True, False, False]
('a', 'train') auditory {'P1': 71.7, 'P2': 65.7, 'P3': 63.9, 'P4': 56.9} visual {'P1': 97.8, 'P2': 93.7, 'P3': 91.7, 'P4': 77.5} | P1, P2 auditory > 70: True False | visual higher, all four: True | visual P1 to P3 at least 95: [True, False, False]
('a', 'train') auditory {'P1': 71.7, 'P2': 65.6, 'P3': 63.7, 'P4': 57.1} visual {'P1': 97.8, 'P2': 93.8, 'P3': 91.6, 'P4': 77.2} | P1, P2 auditory > 70: True False | visual higher, all four: True | visual P1 to P3 at least 95: [True, False, False]
('b', 'whole') auditory {'P1': 72.1, 'P2': 65.5, 'P3': 60.3, 'P4': 57.1} visual {'P1': 98.0, 'P2': 93.6, 'P3': 85.7, 'P4': 77.1} | P1, P2 auditory > 70: True False | visual higher, all four: True | visual P1 to P3 at least 95: [True, False, False]
('b', 'whole') auditory {'P1': 72.2, 'P2': 65.6, 'P3': 60.3, 'P4': 56.5} visual {'P1': 98.0, 'P2': 93.5, 'P3': 85.4, 'P4': 76.6} | P1, P2 auditory > 70: True False | visual higher, all four: True | visual P1 to P3 at least 95: [True, False, False]
('b', 'whole') auditory {'P1': 72.5, 'P2': 65.2, 'P3': 60.5, 'P4': 57.1} visual {'P1': 98.0, 'P2': 93.6, 'P3': 85.4, 'P4': 77.1} | P1, P2 auditory > 70: True False | visual higher, all four: True | visual P1 to P3 at least 95: [True, False, False]
('b', 'whole') auditory {'P1': 72.4, 'P2': 65.5, 'P3': 60.1, 'P4': 56.7} visual {'P1': 98.0, 'P2': 93.6, 'P3': 85.4, 'P4': 76.9} | P1, P2 auditory > 70: True False | visual higher, all four: True | visual P1 to P3 at least 95: [True, False, False]
('b', 'whole') auditory {'P1': 72.2, 'P2': 65.3, 'P3': 60.5, 'P4': 56.8} visual {'P1': 98.0, 'P2': 93.6, 'P3': 85.4, 'P4': 76.7} | P1, P2 auditory > 70: True False | visual higher, all four: True | visual P1 to P3 at least 95: [True, False, False]
('b', 'train') auditory {'P1': 72.2, 'P2': 65.3, 'P3': 60.2, 'P4': 56.7} visual {'P1': 98.0, 'P2': 93.6, 'P3': 85.4
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 356,520p dev.txt | cut -c1-430 | head -c 16500
```

```
#### ['claim:fig3-p300']
    P300  P300 paper  P300 ms  P300 ms paper
1   2.58        2.72      330            340
2   1.54        1.48      390            400
3   1.83        1.94      500            500
4   0.19       -0.25      500            500
5   0.89        1.15      400            410
6   0.80        0.65      480            470
7   1.01        1.13      430            450
8   3.79        3.87      350            360
9   0.24        0.11      370            380
10  3.43        3.67      380            380
11  1.16        1.31      300            300
12  3.34        3.49      360            370
13  3.49        3.57      360            370
i    P300 1.47 uV (False), 346.9 ms (False); correlation with Table 1 0.312
ii   P300 0.45 uV (False), 305.4 ms (False); correlation with Table 1 -0.004
iii  P300 1.51 uV (False), 393.8 ms (True); correlation with Table 1 0.979
iv   P300 1.47 uV (False), 380.0 ms (True); correlation with Table 1 0.874
v    P300 1.87 uV (True), 396.2 ms (True); correlation with Table 1 0.993
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 521,700p dev.txt | cut -c1-600 | head -c 20000; ls fig*.png
```

```
dep  sentence 3, against all     : distance [47.8 38.3 17.7 11.4  6.6  5.3  4.3] rho -1.00 falls True; O1 and O2 [-3.1 -2.5 -8.5 -9.3 -8.5 -8.2 -9.5] (true -9.5) weaker False

#### 
recorded: 1447 characters, 80.7% correct; first characters of a sentence: 0 of 23 correct
i    (a) same characters recomputed: 84.8% correct, agrees with the record in 90.4%; first characters correct 7
i    (b) same characters recomputed: 82.0% correct, agrees with the record in 91.2%; first characters correct 0
ii   (a) same characters recomputed: 69.2% correct, agrees with the record in 82.9%; first characters correct 1
ii   (b) same characters recomputed: 68.6% correct, agrees with the record in 82.7%; first characters correct 0
iii  (a) same characters recomputed: 83.9% correct, agrees with the record in 90.2%; first characters correct 4
iii  (b) same characters recomputed: 81.9% correct, agrees with the record in 91.6%; first characters correct 0
iv   (a) same characters recomputed: 83.3% correct, agrees with the record in 92.0%; first characters correct 7
iv   (b) same characters recomputed: 80.7% correct, agrees with the record in 93.9%; first characters correct 0
v    (a) same characters recomputed: 86.0% correct, agrees with the record in 90.7%; first characters correct 7
v    (b) same characters recomputed: 83.2% correct, agrees with the record in 92.5%; first characters correct 0
dep  (a) same characters recomputed: 86.4% correct, agrees with the record in 90.5%; first characters correct 7
dep  (b) same characters recomputed: 84.0% correct, agrees with the record in 92.1%; first characters correct 0

#### ['claim:fig6a-online-accuracy']
i    (a) recorded where held, else recomputed: 84.7%; all recomputed: 87.1%
i    (b) recorded where held, else recomputed: 83.7%; all recomputed: 84.5%
[... 159 more lines not kept]
```

**Agent**

All 26 claims are tested, and most reproduce. One number needs checking first: the optical onset asynchrony has a median of 267 ms where the paper states 250 ms.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import sys,pickle,numpy as np; sys.path.insert(0,'entries/hubner-2017')
D=pickle.load(open('all.pkl','rb'))[0]
for s,d in D.items():
    a=d['sw'].reshape(189,68); o=d['op'].reshape(189,68); ok=(o>0).all(1); g=np.diff(o[ok],axis=1)
    v,c=np.unique(np.round(g/16.667),return_counts=True)
    print(s,'sw mean %.1f med %.0f'%(np.diff(a,axis=1).mean(),np.median(np.diff(a,axis=1))),'optic mean %.1f med %.0f'%(g.mean(),np.median(g)),dict(zip(v.astype(int).tolist(),(c/c.sum()).round(2).tolist())),'trial s %.2f'%((a[:,-1]-a[:,0]).mean()/1000))
E
sed -n 215,300p tools/entry.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1_1798374374.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1_1798374023.png"
}
```

```
1 sw mean 253.4 med 251 optic mean 253.5 med 267 {12: 0.0, 13: 0.02, 14: 0.37, 15: 0.04, 16: 0.54, 17: 0.03, 18: 0.0, 19: 0.0} trial s 16.98
2 sw mean 253.4 med 251 optic mean 253.5 med 267 {10: 0.0, 12: 0.0, 13: 0.01, 14: 0.39, 15: 0.02, 16: 0.57, 17: 0.01, 18: 0.0, 19: 0.0, 20: 0.0} trial s 16.98
3 sw mean 253.5 med 251 optic mean 253.5 med 267 {12: 0.0, 13: 0.01, 14: 0.39, 15: 0.02, 16: 0.56, 17: 0.01, 18: 0.01, 19: 0.0} trial s 16.98
4 sw mean 253.5 med 251 optic mean 253.6 med 267 {13: 0.0, 14: 0.4, 15: 0.01, 16: 0.58, 17: 0.0, 18: 0.01, 19: 0.0} trial s 16.98
5 sw mean 253.5 med 251 optic mean 253.6 med 267 {13: 0.01, 14: 0.39, 15: 0.02, 16: 0.56, 17: 0.01, 18: 0.0, 19: 0.0} trial s 16.98
6 sw mean 253.5 med 251 optic mean 253.5 med 267 {12: 0.0, 13: 0.01, 14: 0.38, 15: 0.03, 16: 0.55, 17: 0.02, 18: 0.0} trial s 16.98
7 sw mean 253.5 med 251 optic mean 253.6 med 267 {12: 0.0, 13: 0.0, 14: 0.39, 15: 0.02, 16: 0.57, 17: 0.01, 18: 0.0, 19: 0.0} trial s 16.98
8 sw mean 253.6 med 251 optic mean 253.7 med 267 {12: 0.0, 13: 0.01, 14: 0.38, 15: 0.03, 16: 0.56, 17: 0.01, 18: 0.01, 19: 0.0} trial s 16.99
9 sw mean 253.6 med 251 optic mean 253.7 med 267 {13: 0.0, 14: 0.4, 15: 0.0, 16: 0.59, 17: 0.0, 18: 0.01} trial s 16.99
10 sw mean 253.5 med 251 optic mean 253.6 med 267 {13: 0.0, 14: 0.4, 15: 0.01, 16: 0.59, 17: 0.0, 18: 0.01} trial s 16.98
11 sw mean 253.5 med 251 optic mean 253.6 med 267 {13: 0.0, 14: 0.39, 15: 0.01, 16: 0.58, 17: 0.01, 18: 0.0, 19: 0.0} trial s 16.98
12 sw mean 253.6 med 251 optic mean 253.7 med 267 {10: 0.0, 12: 0.0, 13: 0.01, 14: 0.38, 15: 0.02, 16: 0.56, 17: 0.02, 18: 0.01, 19: 0.0, 20: 0.0, 21: 0.0, 23: 0.0} trial s 16.99
13 sw mean 253.5 med 251 optic mean 253.6 med 267 {13: 0.0, 14: 0.4, 15: 0.01, 16: 0.58, 17: 0.0, 18: 0.01, 19: 0.0} trial s 16.98
            name = re.split(r"[=<>!~\[ ;]", line.strip(), maxsplit=1)[0].lower().replace("_", "-")
            if name and not name.startswith("#") and name not in pinned:
                report.err
[... 84 more lines not kept]
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
T=os.environ['TMPDIR']; p=T+'/cells.py'; t=open(p).read()
t=t.replace('pd.set_option("display.width", 200)','pd.set_option("display.width", 200); np.set_printoptions(legacy="1.25", suppress=True)')
t=t.replace("c.mean(1)), down(c[4860])","c.mean(axis=1)), down(c[4860])")
t=t.replace('P[OFFLINE].join(TABLE1[["N150", "N150 ms"]], rsuffix=" paper")','P[OFFLINE].join(TABLE1[["N150", "N150 ms"]].add_suffix(" paper"))').replace('P[OFFLINE].join(TABLE1[["P300", "P300 ms"]], rsuffix=" paper")','P[OFFLINE].join(TABLE1[["P300", "P300 ms"]].add_suffix(" paper"))')
t=t.replace('print(f"optical onset asynchrony: median {np.median(soa):.0f} ms, 1st to 99th percentile {np.percentile(soa, 1):.0f} to {np.percentile(soa, 99):.0f} ms")',
 'fr = np.round(soa / (1000 / 60)); print(f"optical onset asynchrony: mean {soa.mean():.1f} ms, median {np.median(soa):.0f} ms; share at 14, 15 and 16 frames of 60 Hz {[round(float((fr == n).mean()), 2) for n in (14, 15, 16)]}")')
t=t.replace("an asynchrony of 250 ms, 31 EEG channels","31 EEG channels").replace("The meaning of the marker codes","The asynchrony is 253.5 ms on average and alternates between about 14 and 16 frames, where the paper gives 250 ms (15 frames). The meaning of the marker codes")
open(p,'w').write(t)
E
cat > $TMPDIR/texts.py <<'E'
import json,os,yaml
T=os.environ['TMPDIR']
O={ # claim: (outcome label, result text)
'fig2-llp-above-chance':('Reproduced',"reproduced.** Under all four readings and all five seeds the subject-averaged AUC of LLP is above 50% for every matrix, task and number of epochs. The lowest value is about 52%, for P4 on the auditory data."),
'fig2-visual-better-than-auditory':('Not reproduced',"not reproduced.** LLP is better on the visual than on the auditory data for all four matrices, and P1 exceeds 70% on the auditory data (71 to 73%). P2 does not. It reaches 65 to 66% at 4860 epochs, under every reading, seed and variant, and the criterion's partial outcome needs both. On the visual data P1 reaches 98%, but P2 (about 94%) and P3 (85 to 92%) stay below the registry's 95%."),
'fig2-naf-ranking':('Reproduced',"reproduced.** The four factors are 21.8, 38.3, 55.9 and 375.2, and the AUC falls in the order P1, P2, P3, P4 in both tasks, averaged and at the largest number of epochs, and at all eight points, under every reading and seed."),
'fig2-llp-needs-more-data':('Reproduced',"reproduced.** The supervised classifier is above LLP for every matrix at every number of epochs in both tasks (by at least 6.4 points on the auditory and 1.0 on the visual data), and every LLP curve is higher at 4860 than at 500 epochs, under every reading and seed."),
'fig2-two-sequences-beat-three':('Reproduced',"reproduced.** P2 has the lower factor (38.3 against 55.9) and the higher AUC in both tasks, by 1 to 4 points on the auditory and 3 to 10 points on the visual data."),
'fig3-n150':('Reproduced, assumed filter',"reproduced, resting on an assumption about the filter.** With the adopted reading v the mean N150 is -7.31 uV at 155.4 ms (paper -7.98 uV at 158.46 ms), and the non-target minimum is below half the target's. The paper's words leave the filter open, and the outcome depends on it. Under readings i, ii and iv neither mean is within tolerance (not reproduced), and under iii only the latency is (partially reproduced)."),
'fig3-p300':('Reproduced, assumed filter',"reproduced, resting on an assumption about the filter.** With reading v the mean P300 is 1.87 uV at 396.2 ms (paper 1.91 uV at 402.31 ms). Under readings iii and iv only the latency is within tolerance, and under i and ii neither value is."),
'table1-supervised-auc':('Reproduced',"reproduced.** The mean AUC is 97.75% with reading v and 94.18 to 97.75% over the five readings, all within tolerance of 97.5%. The largest difference from Table 1 with reading v is S6 (99.54 against 97.12), whose epochs in the authors' own file are cut 60 ms early in four runs (see Data check)."),
'optical-markers-improve-auc':('Partially reproduced',"partially reproduced.** Optical markers give the higher mean AUC under every reading, but the gain is 0.22 points with reading v (0.23% relative) and 0.00, 0.06, 0.35 and 1.03 points with ii, iii, iv and i. None is within 0.05 of 0.5. With reading v the gain is positive in 12 of 13 subjects."),
'homogeneity-bootstrap':('Partially reproduced, assumed test',"partially reproduced, resting on assumptions about the test and the filter.** The target test of S4 is significant, as in the paper, and so is the target test of S8 (p = 0.0019), with a paired t-test over all 31 channels and reading v. With 29 channels S2 non-target is significant too, which would be not reproduced. A two-sample t-test finds nothing under any reading, its smallest p with 31 channels and reading v being 0.87, so it cannot be the test that gave the paper its one significant result."),
'fig4-s11-sequences-similar':('Reproduced, assumed filter',"reproduced, resting on an assumption about the filter.** For S11 the two sequences' time courses correlate at 0.93 to 0.98 for both classes at O1 and Cz with reading v, and above 0.9 with readings i, iii and iv. With reading ii (50 dB) all four are below 0.9. In other subjects some non-target correlations are lower, down to 0.845 in S13."),
'fig5ab-reconstructed-means':('Reproduced, assumed filter',"reproduced, resting on an assumption about the filter.** The LLP means of S6 correlate with the true means at 0.936 for targets and 0.979 for non-targets with reading v. Readings i and iii also pass, iv passes for non-targets only (target 0.874), and ii for neither. The reconstructed N150 at O1 is -14.7 uV against a true -13.3 uV."),
'fig5c-mean-convergence':('Reproduced, assumed filter',"reproduced, resting on an assumption about the filter.** In the second sentence of S6 the distance to the supervised pattern falls from about 57 to 3 uV and the negativity at O1 and O2 goes from -22.6 to -9.0 uV, with reading v. The criterion asks for one sentence. In sentences 1 and 3 the distance falls as well, but the occipital value after one character is positive or near zero, so the course from strong to weak negativity is seen in one sentence of three. With reading i only the distance part holds."),
'fig6a-online-accuracy':('Reproduced',"reproduced.** Taking the recorded outcomes where the files hold them (1447 characters) and recomputing the rest, 83.9% of the characters are correct (paper 84.5%), and 78.8 to 85.2% over all readings. Recomputed under reading iv (b), the recorded characters are correct in 80.7%, the same share as in the record."),
'fig6a-accuracy-after-ramp-up':('Reproduced',"reproduced.** From character 8 on 90.2% are correct (paper 90.2%), against 33.0% over characters 1 to 7. All readings are within tolerance (85.2 to 90.8%)."),
'fig6a-all-but-s11':('Reproduced',"reproduced.** S11 has the lowest accuracy, 29.6%, all of it recorded online, and every other subject is at 65% or more under every reading (S8, recorded, 73.0%)."),
's4-performs-well-despite-violation':('Reproduced',"reproduced.** S4 is at 92.1% against an average of 83.9%, and above the average under every reading, with no post hoc error under readings i, iii, iv and v. S4 is one of the two significant subjects of homogeneity-bootstrap. S4's online outcomes were not recorded, so this rests on the recomputed selections."),
's11-low-snr':('Reproduced, assumed filter',"reproduced, resting on an assumption about the filter.** With reading v S11 has the lowest supervised AUC (89.21, paper 89.18), the smallest target to non-target difference of the N150 (0.30 uV, the next 2.81), and no significant homogeneity test (smallest p 0.13). Readings i, iii and iv agree. Reading ii fails the first two parts."),
'fig6b-post-hoc':('Partially reproduced',"partially reproduced.** Post hoc 96.8% of the characters are correct with reading v, and 8 of 13 subjects have at most one error, where the criterion asks for 9 to 11. S1 has 2 errors and S2 has 3, besides S3, S8 and S11, which are the paper's exceptions. The count is 5 to 8 over the readings, never within tolerance."),
'fig6b-resolves-online-errors':('Reproduced',"reproduced.** Of the 396 characters wrong online 82.6% are right post hoc, and more than 60% under every reading. Ten characters that were right online are wrong post hoc."),
'fig7a-llp-steady-improvement':('Reproduced, assumed scoring',"reproduced, resting on an assumption about the scoring.** Scored on the epochs so far, LLP is above 50% in all 39 sentences at every character (lowest 63.6%), and the mean rises from 79.5% after 5 characters to 86.2% after 20 and 90.7% after 63. Every filter reading agrees. Scored on the whole sentence, reading v still passes, but with the other readings 2 to 7 sentences touch 50% or less early on."),
'fig7a-em-dichotomous':('Reproduced, seed sensitive',"reproduced.** After 10 characters about 30 of 39 sentences have an EM AUC of 95% or more while 3 to 6 are still below 70%. Both groups are present in 4 of 5 seeds with a bias term and in 5 of 5 without. The sentences that stay low are those of S8 and S11 in the first seed, so the late starts go with low signal as well as with the initialisation."),
'fig7b-after-five-characters':('Reproduced',"reproduced.** After 5 characters all 39 LLP values are between 66.9 and 91.8% (38 inside 65 to 90%), while EM runs from below 50% to 100% in every seed, with and without the bias term. With features scaled to unit variance the EM part holds in 3 of 5 seeds."),
'fig7a-em-beats-llp-at-end':('Reproduced',"reproduced.** After 63 characters EM is above LLP in all 39 sentences with the bias term and in 35 or 36 without it. Its mean is 98.4% against 97.5% for the supervised classifier and 90.7% for LLP. Without the bias term the mean is within 4.7 points of the supervised one in 4 of 5 seeds."),
'fig7a-llp-and-em-lead-at-different-times':('Reproduced',"reproduced.** Over characters 1 to 3 the LLP mean is 76.0% against 57 to 60% for EM, and after 63 characters EM leads, 98.4 to 90.7%. EM passes LLP for good at character 5 to 7. All seeds and readings agree."),
}
cl=[c for c in yaml.safe_load(open('claims/hubner-2017.yaml'))['claims']]
assert set(O)=={c['id'] for c in cl},set(O)^{c['id'] for c in cl}
res={k:v[1] for k,v in O.items()}
res['header']='''# Learning from label proportions in a visual ERP speller (Huebner et al. 2017)

Tests the findings of Huebner, Verhoeven, Schmid, Mueller, Tangermann and Kindermans (2017), "Learning from label proportions in brain-computer interfaces: Online unsupervised learning with guarantees", PLoS ONE 12(4) e0175856, [doi:10.1371/journal.pone.0175856](https://doi.org/10.1371/journal.pone.0175856).

- **Dataset.** Zenodo record 5831826, version 1.0.0 ([doi:10.5281/zenodo.5831826](https://doi.org/10.5281/zenodo.5831826)), the raw EEG of the online study with 13 subjects. It is the only version of the deposit, so it is the one pinned. The MD5 of each file is printed in the data check.
- **Second deposit of the paper.** Zenodo record 192684 ([doi:10.5281/zenodo.192684](https://doi.org/10.5281/zenodo.192684)), which the paper cites. Its offline auditory and visual data are used for Figure 2, and its epochs of S6 to check the filter and the timing. Members of its zips are read by range and checked by their CRC.
- **Claims file.** `claims/hubner-2017.yaml`, written from the version of record (Europe PMC full text, with equations and figures read from the publisher's copy).
- **Open methods.** The paper does not fix the filter's attenuation, direction or whether 0.5 and 8 Hz are pass-band or stop-band edges. Five readings are run for every claim on the online study. i, ii and iii are the claims file's; iv (forward) and v (forward and backward) take 0.5 to 8 Hz as the pass band. v is adopted for offline analysis and iv for online decoding, as an assumption: the authors' own epochs are zero phase and hold activity above 8 Hz, and only a forward filter can run online. "dep" is a filter fitted to the authors' epochs, a check and not a reading.

All claims are tested and none is blocked. The five claims on Figure 2 use record 192684; the others use the dataset.

| Claim | Status |
|---|---|
'''+'\n'.join(f"| {c['id']} | tested |" for c in cl)+'''

Loading streams 3.9 GB and 3 GB and takes most of the run time.
'''
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
table='| Claim | Outcome |\n|---|---|\n'+'\n'.join(f"| {c['id']} | {O[c['id']][0]} |" for c in cl)
res['summary']=f'''## Summary

{table}

{SENT}

**How the analysis differs from the paper's**

- The filter is read as a pass band of 0.5 to 8 Hz, in both directions offline and forward online (assumption). The results under the other readings are shown with each claim.
- 16 of 39 sentences have no recorded online outcome and are recomputed, each character decoded by the classifier of the characters before it. The record supports that reading: none of its 23 first characters is correct, and it agrees with 93.9% of the recomputed outcomes.
- Four runs of S6 without optical markers are cut at the software marker plus the subject's median delay.
- The bootstrapping test is read as paired, over all 31 channels (assumption).
- The EM decoder was written here from Kindermans et al. (2012), with five seeds.

**What was found about the data**

- The marker codes are not described. Among them are the online outcomes of S7 to S13 and of two sentences of S6. S1 to S5 and the first sentence of S6 have none.
- Four runs of S6 have no optical markers. The nine runs of that sentence are in a subfolder that the record does not mention.
- In the authors' epoched file of S6 (record 192684) those four runs are cut 60 ms early, and their supervised AUC is that of Table 1.
- The authors' epochs were filtered with a wider pass band than the Methods state, about 0.5 to 13 Hz.
- Highlights are 14 or 16 frames apart, 253.5 ms on average, where the paper gives 15 frames.
'''
json.dump(res,open(T+'/res.json','w'))
open('entries/hubner-2017/README.md','w').write(f'''# Huebner et al. (2017) from Zenodo 5831826

Tests the findings of [Huebner et al. (2017)](https://doi.org/10.1371/journal.pone.0175856) on
[ZENODO:5831826](https://zenodo.org/records/5831826), the raw EEG of 13 subjects spelling a sentence
three times with a visual speller decoded without calibration by learning from label proportions.
The simulations of Figure 2 use the paper's other deposit, [ZENODO:192684](https://zenodo.org/records/192684).

{table}

{SENT}

Checks made on the data: counts of epochs, targets, sequences and symbols; that the target marker is the
symbol to be copied; the same sentence in all blocks; optical against software markers; duplicates among
the recordings; the timing and filter of the authors' own epochs of S6.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/hubner-2017-01.yaml`](../../attempts/hubner-2017-01.yaml).

- `reproduce_hubner_2017.ipynb`: the analysis. Most of its run time is streaming.
- `llp.py`: loading, preprocessing, the LLP, shrinkage-LDA and EM decoders, and the simulations.
''')
open('entries/hubner-2017/entry.yaml','w').write('''schema_version: 1
name: hubner-2017
type: reproduction
title: Learning from label proportions in a visual ERP speller (Huebner et al. 2017)
description: Tests the findings of Huebner et al. (2017) on Zenodo 5831826, the raw EEG of 13 subjects
  using a visual speller decoded without calibration by learning from label proportions (LLP). It covers
  the evoked responses, supervised classification, homogeneity of the two stimulus sequences, online and
  post hoc spelling, and the comparison with an expectation-maximization decoder. The simulations of
  Figure 2 use the paper's epoched deposit, Zenodo 192684.
license: Apache-2.0
notebooks:
- path: reproduce_hubner_2017.ipynb
  title: Reproducing Huebner et al. (2017) from Zenodo 5831826
  runtime_minutes: 25
helpers:
- llp.py
related:
- id: zenodo:5831826/5831826
  relation: uses_data
- id: doi:10.1371/journal.pone.0175856
  relation: reproduces
''')
E
python3 $TMPDIR/texts.py && python3 $TMPDIR/build.py && python tools/entry.py lock entries/hubner-2017 && python tools/entry.py check entries/hubner-2017; free -g|head -2; date -u; python tools/entry.py run entries/hubner-2017; date -u
```

```
wrote hubner-2017/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
               total        used        free      shared  buff/cache   available
Mem:              15           1           5           0           9          14
Sun Dec 27 12:27:53 UTC 2026
Installed kernelspec registry-hubner-2017 in executed/hubner-2017/.venv/share/jupyter/kernels/registry-hubner-2017
pass  reproduce_hubner_2017.ipynb  (1756 s)
Sun Dec 27 12:57:13 UTC 2026
```

**Agent**

The clean run passes in 29 minutes, most of it downloading. I'm comparing its numbers with the development run that the conclusions were written from.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/cmpout.py <<'E'
import nbformat,re,os,glob
T=os.environ['TMPDIR']; nb=nbformat.read('executed/hubner-2017/reproduce_hubner_2017.ipynb',4)
dev=open(T+'/dev.txt').read(); dev=re.sub(r'np\.(float64|int64)\(([^()]*)\)',r'\2',dev)
D=dict(re.findall(r"#### \['(claim:[^']+|finding[^']+|sanity)'\]\n(.*?)(?=\n#### )",dev,re.S))
for c in nb.cells:
    if c.cell_type!='code': continue
    out=''.join(o.get('text','') for o in c.outputs if o.output_type=='stream'); err=[o for o in c.outputs if o.output_type=='stream' and o.name=='stderr']
    if err: print('STDERR',c.metadata.get('tags'),err[0].text[:200])
    for t in c.metadata.get('tags',[]):
        n=lambda s:[float(x) for x in re.findall(r'-?\d+\.?\d*',re.sub(r'/tmp.*\n.*\n','',s))]
        a,b=n(out),n(D.get(t,'')); print(t,len(a),len(b),'max diff',max((abs(x-y) for x,y in zip(a,b)),default=None) if len(a)==len(b) else 'len')
for c in nb.cells:
    if c.cell_type=='code' and not c.metadata.get('tags'): print(''.join(o.get('text','') for o in c.outputs if o.output_type=='stream')[:260].strip()); print('-')
    if c.metadata.get('tags')==['sanity']: print(c.outputs[0].text[-900:])
E
python3 $TMPDIR/cmpout.py
```

```
sanity 410 406 max diff len
finding-online-outcome-codes 104 104 max diff 0.0
finding-s6-no-optical-markers 78 78 max diff 0.0
finding-authors-epochs 54 54 max diff 0.0
claim:fig2-llp-above-chance 478 478 max diff 0.0
claim:fig2-visual-better-than-auditory 514 514 max diff 0.0
claim:fig2-naf-ranking 68 68 max diff 0.0
claim:fig2-llp-needs-more-data 96 96 max diff 0.0
claim:fig2-two-sequences-beat-three 52 52 max diff 0.0
claim:fig3-n150 126 126 max diff 0.0
claim:fig3-p300 99 99 max diff 0.0
claim:table1-supervised-auc 119 119 max diff 0.0
claim:optical-markers-improve-auc 126 126 max diff 0.0
claim:homogeneity-bootstrap 171 171 max diff 0.0
claim:fig4-s11-sequences-similar 134 134 max diff 0.0
claim:fig5ab-reconstructed-means 105 105 max diff 0.0
claim:fig5c-mean-convergence 669 669 max diff 0.0
claim:fig6a-online-accuracy 31 31 max diff 0.0
claim:fig6a-accuracy-after-ramp-up 110 110 max diff 0.0
claim:fig6a-all-but-s11 169 169 max diff 0.0
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
T=os.environ['TMPDIR']; p=T+'/cells.py'; t=open(p).read()
t=t.replace('''f, y = S6REF["feat"].astype(float), S6REF["target"]
''','''ok = np.concatenate([np.arange(q * 7, q * 7 + 7) for q in range(27) if q not in no])
def share(z):                                                     # power at 8 to 13 Hz over power at 1 to 13 Hz
    f = np.fft.rfftfreq(90, .01); p = (np.abs(np.fft.rfft((z - z.mean(2, keepdims=True)) * np.hanning(90)[:, None], axis=2)) ** 2).sum((0, 1, 3))
    return 100 * p[(f > 8) & (f <= 13)].sum() / p[(f >= 1) & (f <= 13)].sum()
print("share of power above 8 Hz in the summed responses of S6, %: authors' epochs", round(share(S6REF["sums"][ok][..., order]), 1), {k: round(share(D[6]["sums"][k][ok].sum(1)[:, :, 1:]), 1) for k in FILTERS})
f, y = S6REF["feat"].astype(float), S6REF["target"]
''').replace("253.5 ms on average","253.6 ms on average")
open(p,'w').write(t)
p=T+'/texts.py'; t=open(p).read()
t=t.replace("253.5 ms","253.6 ms").replace("and only a forward filter can run online.","and only a forward filter can run online. The claims file, written without the data, ranks i first; the outcome under i is given wherever it differs.")
open(p,'w').write(t)
E
python3 $TMPDIR/texts.py && python3 $TMPDIR/build.py
sed -n '1,/claim:fig2-llp-above/p' $TMPDIR/dev.py | sed '$d' | sed '$d' > $TMPDIR/dev2.py; python3 - <<'E'
import os
s=open(os.environ['TMPDIR']+'/dev.py').read(); i=s.index('jobs = [(k, q) for q in sim_seeds'); s=s[:i]; open(os.environ['TMPDIR']+'/dev2.py','w').write(s[:s.rindex('t0 = time')]+'pass\n')
E
$TMPDIR/v/bin/python $TMPDIR/dev2.py | grep -A12 authors-epochs
cat > attempts/hubner-2017-01.yaml <<'E'
schema_version: 3
id: hubner-2017-01
datasets:
- archive: zenodo
  id: '5831826'
  version: '5831826'
  doi: 10.5281/zenodo.5831826
  relation: primary
paper: doi:10.1371/journal.pone.0175856
date: 2026-12-27
entry: hubner-2017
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
    url: https://github.com/encorescience/encore-registry/actions/runs/52098550400
inputs:
- what: The offline auditory and visual epochs of 5 subjects used for the simulations of Figure 2
    (offline_auditory.zip, offline_visual.zip), and the authors' own epochs of S6 of the online study
    (S6.mat in online_study_1-7.zip), used to check the filter and the timing. S1.mat of the same zip
    was used while preparing, to fit the "dep" filter. This is a dataset the authors deposited for
    this paper.
  source: doi:10.5281/zenodo.192684
- what: The EM decoder (model, updates, initialisation, experiment OA-US), from the Methods of
    Kindermans et al. 2012, reference 22 of the paper.
  source: doi:10.1371/journal.pone.0033758
outcomes:
E
cat > $TMPDIR/att.py <<'E'
import json,os,yaml,textwrap
T=os.environ['TMPDIR']; nbn='reproduce_hubner_2017.ipynb'
FILT="The Methods give a third order Chebyshev Type II filter between 0.5 and 8 Hz (Preprocessing) without its attenuation, its direction or whether these are pass-band or stop-band edges. Assumed here is a pass band (-3 dB points of one pass, 20 dB) applied forward and backward (reading v). The authors' own epochs (Zenodo 192684) are zero phase and hold activity above 8 Hz, which a stop band from 8 Hz removes. The claims file, written without the data, ranks reading i (forward, stop-band edges) first."
FNOTE=" The outcome under the filter readings is "
S6="Four runs of S6 have no optical markers; their epochs are cut at the software marker plus the subject's median delay of 59 ms (assumption)."
SIM="How epochs are shared between sequences is open (claims file); equal sequences and all epochs used were both run, each with the assignment drawn over all epochs taken or within each training set. All give the same outcome."
SIM2="20 random assignments are averaged and 8 numbers of epochs from 500 to 4860 are used, both standard choices. The files hold 63 EEG channels, where the Methods state 64."
ONL="The recordings hold the online outcome of 1447 of 2457 characters (markers S 50 and S 51). The others are recomputed with a forward filter (reading iv), each character decoded by the classifier of the characters before it (reading b). The claims file ranks (a) first; the record supports (b), as none of its 23 first characters is correct. All readings of both give the same outcome."
EMD="EM was written from Kindermans et al. 2012 (OA-US). The adopted reading adds a bias term, as that paper's preprocessing does. Without it only reading v was run. Features are in uV, not normalised per channel as that paper does; a normalised variant is shown."
EMS="The seeds are those of fig7a-em-dichotomous, as the claims share the EM runs."
Q={'filter':" Question for the authors. Were 0.5 and 8 Hz the pass-band or the stop-band edges, with what attenuation, and was the offline analysis filtered in both directions?"}
o=[]
def add(c,out,notes,dev=(),measured=None,assumed=False,seed=False):
    d=dict(claim=c,outcome=out,notebook=nbn,output='claim:'+c)
    if measured is not None: d['measured']=measured
    if assumed: d['assumed']=True
    if seed: d['seed_sensitive']=True
    d['notes']=notes
    if dev: d['deviations']=list(dev)
    o.append(d)
R,P,N='reproduced','partially_reproduced','not_reproduced'
add('fig2-llp-above-chance',R,"The lowest subject-averaged AUC over matrices, tasks and numbers of epochs is 51.9 to 52.6% over the four readings and five seeds (P4, auditory).",[SIM,SIM2])
add('fig2-visual-better-than-auditory',N,"At 4860 epochs the auditory AUC is 71.4 to 72.5% for P1 and 65.2 to 65.7% for P2, over four readings and five seeds, so P2 does not exceed 70% and the first part of the criterion fails. The visual AUC is higher than the auditory for all four matrices. On the visual data P1 is 97.8 to 98.0%, P2 93.4 to 93.8% and P3 85.4 to 91.7%, below the registry's 95% for P2 and P3. Leaving out the baseline correction or Fp1 and Fp2 changes nothing. The cause of the lower P2 values was not found.",[SIM,SIM2])
add('fig2-naf-ranking',R,"NAF 21.78, 38.30, 55.85 and 375.25. The order P1, P2, P3, P4 holds averaged, at 4860 epochs and at all 8 points, in both tasks, for all readings and seeds.",[SIM,SIM2],[21.78,38.30,55.85,375.25])
add('fig2-llp-needs-more-data',R,"The supervised AUC exceeds LLP by at least 6.4 points (auditory) and 1.0 points (visual) for every matrix and number of epochs, and every LLP curve rises from 500 to 4860 epochs (by at least 3.4 and 11.5 points), over all readings and seeds.",[SIM,SIM2])
add('fig2-two-sequences-beat-three',R,"P2 minus P3, averaged over the numbers of epochs, is 1.0 to 3.8 points (auditory) and 2.9 to 9.7 points (visual) over readings and seeds. NAF 38.3 against 55.9.",[SIM,SIM2])
add('fig3-n150',R,"Reading v gives -7.31 uV at 155.4 ms, and a grand average minimum of -6.75 uV for targets and -0.58 for non-targets. Per subject the amplitudes correlate with Table 1 at 0.985."+FNOTE+"not reproduced for i (-4.13 uV, 194.6 ms), ii (-0.46, 179.2) and iv (-6.75, 186.2), and partially reproduced for iii (-5.46, 153.8)."+Q['filter'],[FILT,S6],[-7.31,155.4],True)
add('fig3-p300',R,"Reading v gives 1.87 uV at 396.2 ms; per subject the amplitudes correlate with Table 1 at 0.993."+FNOTE+"partially reproduced for iii (1.51 uV, 393.8 ms) and iv (1.47, 380.0), and not reproduced for i (1.47, 346.9) and ii (0.45, 305.4)."+Q['filter'],[FILT,S6],[1.87,396.2],True)
add('table1-supervised-auc',R,"Mean AUC 97.75% (reading v); 97.25, 94.18, 97.27 and 97.42 for i to iv, all within tolerance. Pooled over folds 97.73. The largest difference from Table 1 is S6, 99.54 against 97.12. The authors' own epochs of S6 give 96.90 (folds) and 97.06 (pooled), and four of its runs are cut 60 ms early there.",[FILT+" All readings give the same outcome.",S6],97.75)
add('optical-markers-improve-auc',P,"The gain is 0.22 points (0.23% relative) with reading v, positive in 12 of 13 subjects. It is 1.03, 0.00, 0.06 and 0.35 points for i to iv, and 0.41 with the filter fitted to the authors' epochs. None is within 0.45 to 0.55.",["The size of the gain depends on the filter, which the paper leaves open; every reading gives the same outcome.",S6],0.22)
add('homogeneity-bootstrap',P,"With a paired t-test over all 31 channels and reading v two tests are significant, S4 target (p = 0.0005) and S8 target (p = 0.0019). With 29 channels S2 non-target (p = 0.0013) is a third, which is not reproduced. A two-sample t-test finds none under any reading, which is partially reproduced. With a paired test S4 target and S8 target are the only two for iv; iii adds S2 non-target; i and ii do not find S4. Questions for the authors. Was the t-test paired, and did \"all channels\" include Fp1 and Fp2? The passages are Methods, Bootstrapping (\"using all channels\", \"A two-sided T-test\") and Preprocessing (\"After dismissing channels Fp1 and Fp2\").",["The t-test is assumed to be paired, as both distances come from the same epoch and a two-sample test never gives the one significant result the paper reports.","\"All channels\" is assumed to be the 31 EEG channels, the literal reading of the test's own description; Fp1 and Fp2 are dismissed in the passage on extracting features, which this test does not use.",FILT,S6],2,True)
add('fig4-s11-sequences-similar',R,"With reading v the correlations between sequences are 0.980 and 0.946 for targets and 0.968 and 0.931 for non-targets (O1, Cz)."+FNOTE+"the same for i, iii and iv, and not reproduced for ii (0.796 to 0.898). Over all subjects the lowest is 0.845 (S13, non-target, O1)."+Q['filter'],[FILT],None,True)
add('fig5ab-reconstructed-means',R,"With reading v the correlations are 0.936 (targets) and 0.979 (non-targets). The N150 at O1 is -14.71 uV reconstructed and -13.26 true."+FNOTE+"reproduced for i and iii, partially reproduced for iv (0.874, 0.956) and not reproduced for ii (0.852, 0.853)."+Q['filter'],[FILT,S6],None,True)
add('fig5c-mean-convergence',R,"In sentence 2 with reading v the distance falls from 56.5 to 3.1 uV (rho -0.96) and O1 and O2 go from -22.6 to -9.0 uV. The same holds against the mean of all three sentences. In sentences 1 and 3 the distance falls but the negativity does not weaken (22.5 to -9.1 and -2.4 to -8.8 uV), so the second part holds in one sentence of three."+FNOTE+"reproduced for ii, iii and iv, and partially reproduced for i. Which sentence Figure 5C shows is not stated."+Q['filter'],[FILT,S6,"The sentence and the reference are not stated; all six combinations are shown, and the criterion asks for one."],None,True)
add('fig6a-online-accuracy',R,"83.9% of 2457 characters. Over all readings 78.8 to 85.2%. The recorded characters are 80.7% correct, and recomputed with reading iv (b) also 80.7%, agreeing with the record on 93.9% of them. Recomputing all characters gives 71.6 to 88.3%; the lowest values, 71.6 and 72.2%, are with ii. Question for the authors. Was each character decoded by the classifier trained before it?",[ONL,S6],83.9)
add('fig6a-accuracy-after-ramp-up',R,"90.2% from character 8 on, 33.0% over characters 1 to 7. With 6 and 8 left out 89.8 and 90.5%. Over all readings 85.2 to 90.8%.",[ONL,S6],90.2)
add('fig6a-all-but-s11',R,"S11 29.6%, recorded online for all its characters. The other subjects are at 73.0% (S8, recorded) to 94.7%, and at 65.1% or more under every reading.",[ONL,S6])
add('s4-performs-well-despite-violation',R,"S4 92.1% against an average of 83.9%; above the average under every reading. No post hoc errors with readings i, iii, iv and v, one with ii. In homogeneity-bootstrap S4 target is significant, and so is S8 target. The online outcomes of S4 are not in the files, so its accuracy is recomputed.",[ONL])
add('s11-low-snr',R,"Reading v. S11 has the lowest AUC, 89.21% (next S8, 92.81), the smallest target to non-target difference of the N150 at O1, 0.30 uV (next 2.81), and no significant homogeneity test (smallest p 0.13 over channels and classes)."+FNOTE+"the same for i, iii and iv, and not reproduced for ii (AUC 78.34, smallest difference S6)."+Q['filter'],[FILT],89.21,True)
add('fig6b-post-hoc',P,"8 of 13 subjects have at most one error with reading v (S1 2, S2 3, S3 7, S8 9, S11 57), below the 9 to 11 the criterion allows. The count is 6, 5, 8 and 8 for i to iv. 96.8% of the characters are correct, so the high post hoc performance is there and the count of subjects is lower.",["The post hoc analysis uses the offline filter (reading v). All readings give the same outcome.",S6,"The criterion gives no rule for a partial outcome; it is given as partial because the effect is present and the count falls short by one."],8)
add('fig6b-resolves-online-errors',R,"82.6% of the 396 characters wrong online are right post hoc, and 62.1% or more under every reading. 10 characters are right online and wrong post hoc.",[ONL,S6])
add('fig7a-llp-steady-improvement',R,"Scored on the epochs so far, reading v, the lowest AUC is 63.6% and the mean is 74.0, 79.5, 86.2 and 90.7% after 1, 5, 20 and 63 characters. All filter readings agree. Scored on the whole sentence, reading v gives the same outcome (lowest 50.1%); i, ii, iii and iv have 4, 7, 2 and 3 sentences at or below 50% at some point. Question for the authors. Was \"the training set\" in Comparing LLP to another unsupervised algorithm, paragraph 2, the epochs seen so far?",["\"The performance was evaluated on the training set\" is taken as the epochs seen so far, the claims file's plain reading (assumption); the whole sentence is shown as well.",S6],None,True)
add('fig7a-em-dichotomous',R,"After 10 characters, reading v with bias, 30 to 31 sentences are at 95% or more and 4, 3, 4, 6 and 5 below 70% under the five seeds, so both groups are present in 4 of 5. The seed plus 1000 has 3 sentences below 70%, one short. Without the bias term and with the other filters both groups are present in 4 or 5 of 5 seeds. With the first seed the sentences below 70% are of S8 and S11, the subjects with the lowest supervised AUC.",[EMD,FILT+" All readings give the same outcome.",S6],None,False,True)
add('fig7b-after-five-characters',R,"LLP 66.9 to 91.8%, 38 of 39 within 65 to 90%. EM from 33.6 to 45.4% up to 100% over the five seeds, with 4 to 8 sentences below 50% and 8 to 13 at 95% or more; all parts hold in 5 of 5 seeds, with and without bias and for all filters. With normalised features they hold in 3 of 5.",[EMD,EMS,S6])
add('fig7a-em-beats-llp-at-end',R,"EM is above LLP in 39 of 39 sentences under all five seeds. Means EM 98.43, LLP 90.72, supervised 97.51%. Without the bias term EM is above LLP in 35 or 36 and its mean is 92.7 to 93.6%, within 4.7 points in 4 of 5 seeds. All filter readings agree.",[EMD,EMS,S6])
add('fig7a-llp-and-em-lead-at-different-times',R,"Over characters 1 to 3 LLP 76.0% and EM 57.3 to 60.1% over the seeds; after 63 characters LLP 90.7% and EM 98.4%. EM leads for good from character 5 to 7. All seeds and readings agree.",[EMD,EMS,S6])
F=[]
def fi(kind,st,sev=None,out=None,about=None):
    d=dict(kind=kind)
    if about: d['about']=about
    if sev: d['severity']=sev
    d['statement']=st
    if out: d['notebook']=nbn; d['output']=out
    F.append(d)
fi('metadata_insufficient',"The marker codes are not described in the record or the files. Worked out here, S 21 and S 22 start a highlight of sequence 1 or 2, S201 to S242 name the symbols highlighted, S101 to S142 the same for the symbol to be copied, and S 50 and S 51 mark a character that was right or wrong online. Without them the labels, the sequences and the online results cannot be read.",'major','finding-online-outcome-codes')
fi('data_missing',"The online outcome of each character is marked only for S7 to S13 and sentences 2 and 3 of S6, 23 of 39 sentences, and two characters of S12 lack it. The symbol selected online is not recorded for anyone. The paper's online accuracy of 84.5% cannot be read from the files alone.",'major','finding-online-outcome-codes')
fi('data_missing',"Runs 5 to 8 of Block 2 of S6 (1904 highlights) have no optical markers. All nine runs of that block, five of which have the markers, are in a subfolder, block_without_optical, that the record does not mention, so a reader of the top folder misses a whole sentence. Software markers precede the optical ones by a median of 59 ms.",'major','finding-s6-no-optical-markers')
fi('other',"Highlights are 14 or 16 frames of 60 Hz apart in 96% of cases, 253.6 ms on average, where the paper states 250 ms or 15 frames.",'minor','sanity','data')
fi('metadata_insufficient',"The zips of S8 to S13 hold a folder presession with recordings of eyes open and eyes closed that neither the record nor the paper mentions.",'minor','finding-s6-no-optical-markers')
fi('other',"In the authors' epoched file of S6 (S6.mat in Zenodo 192684, the paper's cited data) the four runs without optical markers are cut 60 ms early, the usual delay of the software marker. The supervised AUC of those epochs is 96.90 to 97.06%, close to the 97.12% of Table 1, against 99.54% with aligned epochs, so Table 1 appears to rest on the misaligned epochs for S6. The problem is in record 192684, not in the dataset tested here.",None,'finding-authors-epochs','paper')
fi('paper_inconsistency',"The authors' epochs of S6 in Zenodo 192684 are not filtered as the Methods state (0.5 to 8 Hz). They match a zero phase band-pass of about 0.5 to 13 Hz (correlation 0.988), better than any reading of the Methods (at most 0.969). Is this the filter behind Table 1 and Figures 3 to 5?",None,'finding-authors-epochs')
fi('methods_unavailable',"Were 0.5 and 8 Hz the pass-band or the stop-band edges of the Chebyshev filter, with what attenuation, and was the offline analysis filtered in both directions? The N150 and P300 of Table 1 match only under a pass band applied in both directions.")
fi('methods_unavailable',"Was the t-test of the bootstrapping test paired, and did \"all channels\" include Fp1 and Fp2? The number of significant tests is 2 or 3 with a paired test and 0 with a two-sample test.")
fi('methods_unavailable',"Was each character online decoded by the classifier trained on the characters before it? None of the 23 recorded first characters is correct, which suggests so, while Methods, Classification, can be read either way.")
fi('methods_unavailable',"Was \"the training set\" on which LLP and EM were scored in Figure 7 the epochs seen so far, or the whole sentence at every step?")
class D_(yaml.SafeDumper): pass
y=yaml.dump(o,Dumper=D_,sort_keys=False,width=100,allow_unicode=True); z=yaml.dump(F,Dumper=D_,sort_keys=False,width=100,allow_unicode=True)
s=open('attempts/hubner-2017-01.yaml').read().split('outcomes:\n')[0]
open('attempts/hubner-2017-01.yaml','w').write(s+'outcomes:\n'+y+'findings:\n'+z)
E
python3 $TMPDIR/att.py; python tools/entry.py check entries/hubner-2017; grep -c "—\|rather" attempts/hubner-2017-01.yaml entries/hubner-2017/*; date -u
```

```
#### ['finding-authors-epochs']
same symbols and labels: True True
filter i    runs with optical markers: r at 0 ms 0.514, best 0.676 at -30 ms; without: r at 0 ms 0.610, best 0.712 at 20 ms
filter ii   runs with optical markers: r at 0 ms -0.146, best 0.014 at 110 ms; without: r at 0 ms 0.054, best 0.178 at -50 ms
filter iii  runs with optical markers: r at 0 ms 0.906, best 0.906 at 0 ms; without: r at 0 ms 0.342, best 0.860 at 60 ms
filter iv   runs with optical markers: r at 0 ms 0.709, best 0.823 at -20 ms; without: r at 0 ms 0.531, best 0.820 at 30 ms
filter v    runs with optical markers: r at 0 ms 0.969, best 0.969 at 0 ms; without: r at 0 ms 0.288, best 0.933 at 60 ms
filter dep  runs with optical markers: r at 0 ms 0.988, best 0.988 at 0 ms; without: r at 0 ms 0.229, best 0.950 at 60 ms
share of power above 8 Hz in the summed responses of S6, %: authors' epochs 6.0 {'i': 0.1, 'ii': 0.0, 'iii': 0.0, 'iv': 1.9, 'v': 0.8, 'dep': 6.0}
supervised AUC of S6, authors' epochs: 96.90 (folds), 97.06 (pooled); epochs cut here: 99.54; Table 1: 97.12

#### 
0 error(s)
attempts/hubner-2017-01.yaml:0
entries/hubner-2017/README.md:0
grep: entries/hubner-2017/__pycache__: Is a directory
entries/hubner-2017/__pycache__:0
entries/hubner-2017/entry.yaml:0
entries/hubner-2017/llp.py:0
entries/hubner-2017/reproduce_hubner_2017.ipynb:0
[... 3 more lines not kept]
```

**Agent**

The new check supports the assumption: 6.0% of the power in the authors' epochs lies above 8 Hz, against 0.0–0.1% if 8 Hz were the stop-band edge. Final run and handover now.

**Agent calls Bash**

```bash
cd  rm -rf entries/hubner-2017/__pycache__
python3 - <<'E'
import os
p='entries/hubner-2017/llp.py'; t=open(p).read()
i=t.index("  are zero phase and hold strong activity\n  at 8 to 13 Hz"); t=t.replace("  are zero phase and hold strong activity\n  at 8 to 13 Hz","  are zero phase and hold power\n  at 8 to 13 Hz"); open(p,'w').write(t)
T=os.environ['TMPDIR']; q=T+'/att.py'; t=open(q).read(); t=t.replace("are zero phase and hold activity above 8 Hz, which a stop band from 8 Hz removes.","are zero phase and have 6.0% of their power (1 to 13 Hz) above 8 Hz, where a stop band from 8 Hz leaves 0.0 to 0.1%."); open(q,'w').write(t)
q='entries/hubner-2017/entry.yaml'; t=open(q).read().replace("runtime_minutes: 25","runtime_minutes: 29"); open(q,'w').write(t)
E
python3 $TMPDIR/att.py; python tools/entry.py all entries/hubner-2017 && python tools/entry.py handover entries/hubner-2017; date -u; python3 $TMPDIR/cmpout.py | grep -v "max diff 0.0" | head; ls executed/hubner-2017/handover; rm -rf entries/hubner-2017/__pycache__; git status --short
```

```
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
ValueError: substring not found
Installed kernelspec registry-hubner-2017 in executed/hubner-2017/.venv/share/jupyter/kernels/registry-hubner-2017
0 error(s)
pass  reproduce_hubner_2017.ipynb  (1392 s)
wrote executed/hubner-2017/handover
Sun Dec 27 13:23:16 UTC 2026
sanity 410 406 max diff len
finding-authors-epochs 63 54 max diff len
loaded in 14.7 min
i 20 dB, stop-band edges 0.500 and 8.00 Hz, forward
ii 50 dB, stop-band edges 0.500 and 8.00 Hz, forward
iii 20 dB, stop-band edges 0.500 and 8.00 Hz, forward and backward
iv 20 dB, stop-band edges 0.337 and 11.88 Hz, forward
v 20 dB, stop-b
-
     3024      2268       756           True                True       12-12            0          8.4        31  59 (24-77)         2           187
hubner-2017.yaml
llp.py
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,48p entries/hubner-2017/llp.py; sed -n 60,82p entries/hubner-2017/llp.py; grep -n "load_offline\|MAIN\|NotImplemented" entries/hubner-2017/llp.py; ls -la scripts | head -4
```

```
"""Loading and measures for the visual speller EEG of Zenodo 5831826 (Huebner et al. 2017).

Huebner, Verhoeven, Schmid, Mueller, Tangermann & Kindermans (2017), PLoS ONE 12(4) e0175856.

Each subjectNN.zip holds BrainVision recordings, one per group of 7 characters (3 blocks, one per
spelling of the sentence, of 9 runs). A file is fetched with one request into memory (Zenodo limits
the number of requests), its MD5 is checked, and the zip is read in place. Nothing is written to disk.

Where the parameters come from ("claims header" is the opening comment of claims/hubner-2017.yaml):

- Filter: third order Chebyshev Type II band-pass, 0.5 to 8 Hz [Methods, Preprocessing]. Attenuation
  and direction are open; FILTERS i, ii and iii are the claims header's readings, in which 0.5 and
  8 Hz are the stop-band edges, as the toolbox's cheby2 call takes them. Readings iv (forward) and v
  (forward and backward) take "between 0.5 and 8 Hz" as the pass band (-3 dB points of one pass, 20 dB).
  OFFLINE (v) and ONLINE (iv) are the readings adopted, as an assumption. The authors' own epochs of
  this study (Zenodo 192684, which the paper cites as its data) are zero phase and hold strong activity
  at 8 to 13 Hz, which a filter with its stop band at 8 Hz would remove, so the offline analysis filtered
  both ways and 8 Hz is not the stop-band edge. Online only a forward filter is possible. FILTERS "dep" is
  not a reading of the paper: it is a third order Chebyshev II band-pass whose parameters were fitted
  here to the authors' own epoched data (Zenodo 192684, S1), which are zero phase and pass about 0.5
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
def sub(p,a,b):
    t=open(p).read(); assert t.count(a)==1,(p,t.count(a)); open(p,'w').write(t.replace(a,b))
T=os.environ['TMPDIR']
sub('entries/hubner-2017/llp.py',"are zero phase and hold strong activity\n  at 8 to 13 Hz, which a filter with its stop band at 8 Hz would remove,","are zero phase and have about 6% of their\n  power (1 to 13 Hz) above 8 Hz, which a filter with its stop band from 8 Hz would remove,")
sub(T+'/att.py',"are zero phase and hold activity above 8 Hz, which a stop band from 8 Hz removes.","are zero phase and have 6.0% of their power (1 to 13 Hz) above 8 Hz, where a stop band from 8 Hz leaves 0.0 to 0.1%.")
sub('entries/hubner-2017/entry.yaml',"runtime_minutes: 25","runtime_minutes: 25")
E
python3 $TMPDIR/att.py; python tools/entry.py all entries/hubner-2017 && python tools/entry.py handover entries/hubner-2017; date -u; python3 $TMPDIR/cmpout.py | grep "max diff" | grep -v "max diff 0.0"; python3 $TMPDIR/cmpout.py | grep -E "^total|STDERR"; rm -rf entries/hubner-2017/__pycache__; python tools/entry.py check entries/hubner-2017; ls entries/hubner-2017 executed/hubner-2017/handover; grep -c "outcome: reproduced" attempts/hubner-2017-01.yaml
```

```
Installed kernelspec registry-hubner-2017 in executed/hubner-2017/.venv/share/jupyter/kernels/registry-hubner-2017
0 error(s)
pass  reproduce_hubner_2017.ipynb  (1550 s)
wrote executed/hubner-2017/handover
Sun Dec 27 13:50:19 UTC 2026
sanity 410 406 max diff len
finding-authors-epochs 63 54 max diff len
total 25.7 min
0 error(s)
entries/hubner-2017:
README.md
entry.yaml
llp.py
reproduce_hubner_2017.ipynb
requirements.in
requirements.lock.txt

executed/hubner-2017/handover:
hubner-2017.yaml
llp.py
[... 2 more lines not kept]
```

**Agent**

All 25 claims were tested and none is blocked: 21 reproduced, 3 partially reproduced and 1 not reproduced. (I said 26 in an earlier message; 25 is the correct count.) The entry, attempt record and handover package are written, `entry.py all` passes, and nothing is committed.

## 1. Outcomes

"Assumed" means the outcome rests on a stated assumption.

| Claim | Outcome | Main numbers (paper) |
|---|---|---|
| fig2-llp-above-chance | reproduced | lowest AUC about 52% |
| fig2-visual-better-than-auditory | **not reproduced** | auditory P2 65–66% (above 70%); visual P2 94%, P3 85–92% (limit 95%) |
| fig2-naf-ranking | reproduced | 21.8, 38.3, 55.9, 375.3 (22, 38, 56, 375) |
| fig2-llp-needs-more-data | reproduced | supervised above LLP at every point |
| fig2-two-sequences-beat-three | reproduced | P2 above P3 in both tasks |
| fig3-n150 | reproduced, assumed | −7.31 µV, 155 ms (−7.98, 158) |
| fig3-p300 | reproduced, assumed | 1.87 µV, 396 ms (1.91, 402) |
| table1-supervised-auc | reproduced | 97.75% (97.5) |
| optical-markers-improve-auc | **partially** | gain 0.22 points (0.5) |
| homogeneity-bootstrap | **partially**, assumed | S4 and S8 significant (S4 only) |
| fig4-s11-sequences-similar | reproduced, assumed | correlations 0.93–0.98 |
| fig5ab-reconstructed-means | reproduced, assumed | correlations 0.936 and 0.979 |
| fig5c-mean-convergence | reproduced, assumed | holds fully in one sentence of three |
| fig6a-online-accuracy | reproduced | 83.9% (84.5) |
| fig6a-accuracy-after-ramp-up | reproduced | 90.2% (90.2) |
| fig6a-all-but-s11 | reproduced | S11 at 29.6%, the others at 73% or more |
| s4-performs-well-despite-violation | reproduced | 92.1% against a mean of 83.9% |
| s11-low-snr | reproduced, assumed | AUC 89.21% (89.18) |
| fig6b-post-hoc | **partially** | 8 of 13 subjects with at most one error (10) |
| fig6b-resolves-online-errors | reproduced | 82.6% corrected |
| fig7a-llp-steady-improvement | reproduced, assumed | 79.5, 86.2, 90.7% after 5, 20, 63 characters |
| fig7a-em-dichotomous | reproduced, seed sensitive | both groups in 4 of 5 seeds |
| fig7b-after-five-characters | reproduced | LLP 67–92%, EM from below 50% to 100% |
| fig7a-em-beats-llp-at-end | reproduced | EM ahead in 39 of 39 sentences |
| fig7a-llp-and-em-lead-at-different-times | reproduced | EM overtakes at characters 5–7 |

I did not find why P2 is lower than in Figure 2; four sharing readings, five seeds and two preprocessing variants all give the same result.

## 2. The dataset, assumptions and questions

**Dataset**
- **Marker codes:** none are described, including the ones for target and sequence.
- **Online outcomes:** the files mark right or wrong per character for 23 of 39 sentences (S6 in part, S7–S13). I recomputed the rest.
- **S6, Block 2:** it sits in an unmentioned subfolder, and runs 5–8 have no optical markers.
- **Minor:** highlights are 14 or 16 frames apart, not 15, and S8–S13 have undocumented resting recordings.

**The paper's other deposit, ZENODO:192684**
- **S6 timing:** the same four S6 runs are cut 60 ms early. Those epochs give an AUC of about 97.0%, close to Table 1's 97.12%; aligned epochs give 99.5%.
- **Filter:** S6's epochs pass about 0.5–13 Hz, not the stated 0.5–8 Hz.
- **Listing:** the paper should also be listed on this record. I used it for Figure 2.

**Assumptions**
- **Filter:** 0.5–8 Hz is the pass band, applied both ways offline and forward only online. The claims file ranks a different reading first. Under that one the N150 and P300 claims would be not reproduced, and fig5c only partially.
- **Bootstrap test:** paired, over all 31 channels. With 29 channels the claim would be not reproduced.
- **Figure 7 scoring:** on the epochs seen so far.
- **S6 runs without optical markers:** cut at the software marker plus the median delay.

**Questions for the authors**
1. What were the filter's edges, attenuation and direction?
2. Was the t-test paired, and over which channels?
3. Was each character decoded by the classifier trained before it? None of the 23 recorded first characters is correct, which suggests so.
4. Which training set was scored in Figure 7?

I asked no reader any questions.

## 3. Protocol points
1. **Second deposit:** the protocol says to use it, but `papers/datasets` lists only one. I put it under `inputs`.
2. **Problems in that deposit:** there is no clear place or severity for them. I recorded them as findings about the paper.
3. **Claims file's ranking of readings:** it is unclear whether an author may adopt a reading the file doesn't list. I did, with evidence from the authors' data, and gave the outcome under the listed readings wherever it differs.
4. **No partial rule:** fig6b-post-hoc has only a tolerance. I judged 8 against a minimum of 9 as partial.
5. **Claims judged over "most seeds":** this doesn't fit the five-seed rule neatly. I used the five seeds and set `seed_sensitive` where single seeds differ.
6. **Shared computations:** several claims use one simulation or EM run, so they share the seed of the first claim.
7. **Zenodo rate limit:** `zenodo.md` doesn't mention it (133 requests a minute). Small range reads failed, so I read each dataset file with one request.

## 4. Runtime and failures
- **Runtime:** the final clean run took 26 minutes, about 15–20 of them streaming. That is above the ten-minute aim but within the sixty-minute limit.
- **Failures:** early rate-limit errors and a parser crash on one stray S12 marker, both fixed. Three full runs passed, with identical claim numbers.
- **Not run:** EM without the bias term was run only under the adopted filter.

## End of run

63 turns, 163 minutes, $6.22 at API prices, result: success.
