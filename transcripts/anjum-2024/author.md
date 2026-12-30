# anjum-2024 · author · run 52543875750

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md
```

```
<persisted-output>
Output too large (49.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b5b81d38-34f7-4b34-9ac6-01ccfd102728/tool-results/bgobezl1v.txt

Preview (first 2KB):
Tue Dec 29 15:16:44 UTC 2026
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
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/anjum-2024.yaml README.md docs/design.md; ls -R paper entries attempts claims docs tools | head -80
```

```
<persisted-output>
Output too large (94.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b5b81d38-34f7-4b34-9ac6-01ccfd102728/tool-results/banitzhvy.txt

Preview (first 2KB):
# Claims for Anjum et al. (2024), "Resting-state EEG
# measures cognitive impairment in Parkinson's disease", npj Parkinson's Disease,
# doi:10.1038/s41531-023-00602-0, tested on OpenNeuro ds004584.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record as served by PubMed Central (PMC10764756, open access JATS), main
# text, Methods, legends and tables, in paper/10.1038-s41531-023-00602-0.txt; and the supplement
# (Supplementary Tables 1 and 2, Supplementary Figures 1 to 3, legend and one frame of Supplementary
# Video 1) in the PDF beside it. No PDF of the main text was supplied, so the images of Figures 2 and
# 3 were read from PMC's open access bucket (pmc-oa-opendata, PMC10764756.1). The Reporting Summary was
# read there by the checker; it repeats the Methods and adds that no data were excluded. The video
# itself was not read; no claim rests on it. The reference list is empty in the text.
#
# Code. The paper's Code availability names https://github.com/MDFahimAnjum and
# http://narayanan.lab.uiowa.edu. On 2026-12-29 neither gave the code of this paper. None of the
[... 11 more lines not kept]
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
 "file_path": "claims/anjum-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Anjum et al. (2024), "Resting-state EEG
2	# measures cognitive impairment in Parkinson's disease", npj Parkinson's Disease,
3	# doi:10.1038/s41531-023-00602-0, tested on OpenNeuro ds004584.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
5	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
6	#
7	# Text read. The version of record as served by PubMed Central (PMC10764756, open access JATS), main
8	# text, Methods, legends and tables, in paper/10.1038-s41531-023-00602-0.txt; and the supplement
9	# (Supplementary Tables 1 and 2, Supplementary Figures 1 to 3, legend and one frame of Supplementary
10	# Video 1) in the PDF beside it. No PDF of the main text was supplied, so the images of Figures 2 and
11	# 3 were read from PMC's open access bucket (pmc-oa-opendata, PMC10764756.1). The Reporting Summary was
12	# read there by the checker; it repeats the Methods and adds that no data were excluded. The video
13	# itself was not read; no claim rests on it. The reference list is empty in the text.
14	#
15	# Code. The paper's Code availability names https://github.com/MDFahimAnjum and
16	# http://narayanan.lab.uiowa.edu. On 2026-12-29 neither gave the code of this paper. None of the
17	# GitHub account's repositories holds LEAPD code, and the lab site's link for this paper
18	# (bit.ly/CogPDEEG, a Dropbox zip) says the file was deleted. The same lab page links the code of the
19	# group's 2020 LEAPD paper ("Linear predictive coding distinguishes spectral EEG features of
20	# Parkinson's disease"; bit.ly/2QD3N7j, "Data and Code.zip", folder "sharable code", MATLAB files dated
[... 1270 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c README.md docs/*.md paper/* ; ls entries attempts claims docs paper questions tools targets schemas; cat docs/design.md | head -c 15000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/archives.md docs/archives/openneuro.md; head -c 9000 README.md; nproc; free -g
```

```
# Archives

The registry tests papers against data in public archives. It began with one,
the DANDI Archive. The protocol is written for any archive. What is particular
to an archive (how its datasets are named, versioned and read) is on its own
page, `docs/archives/<key>.md` ([dandi.md](archives/dandi.md) for DANDI), and
an agent is pointed to its archive's page. Older records cite a section of
this file (`docs/archives.md, "Dryad"`): that section is now
[archives/dryad.md](archives/dryad.md).

A dataset is keyed as `<archive>:<id>` and shown as `<LABEL>:<id>`, for example
`DANDI:000003`. Its files in this repository (`claims/`, `questions/`,
`transcripts/`, the `attempt/` branch, the paper store) are under its folder
name: the identifier alone for DANDI, which the registry began with, and
`<archive>-<id>` for any other archive. Each archive is an adapter, a module in `tools/archives/` ("Adding an archive",
below), and `tools/datasets.py` turns one form of a dataset's name into another.
The workflows take a dataset in any of these forms.

## Local and remote (`encore check`)

[... 273 more lines not kept]
```

**Agent**

Now the paper, the format example, and the dataset.

**Agent calls Bash**

```bash
date -u; ls -la entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -c 22000; cat papers/datasets/anjum-2024.yaml; ls questions | head -5; ls papers/author-notes 2>/dev/null | grep anjum
```

```
Tue Dec 29 15:16:51 UTC 2026
total 148
drwxr-xr-x   2 runner runner  4096 Dec 29 14:53 .
drwxr-xr-x 715 runner runner 24576 Dec 29 14:53 ..
-rw-r--r--   1 runner runner  2144 Dec 29 14:53 README.md
-rw-r--r--   1 runner runner   907 Dec 29 14:53 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 29 14:53 omr.py
-rw-r--r--   1 runner runner 79403 Dec 29 14:53 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 29 14:53 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 29 14:53 requirements.lock.txt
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
[... 421 more lines not kept]
```

**Agent calls Bash**

```bash
fold -s -w 400 paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; cat > ls.py <<'E'
import requests,json,collections
q='{ snapshot(datasetId: "ds004584", tag: "1.0.0") { created description{Name ReferencesAndLinks HowToAcknowledge} files(recursive: true) { filename size annexed directory id urls } } }'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q},timeout=120).json()
json.dump(r,open("files.json","w"))
s=r["data"]["snapshot"];print(s["created"],s["description"])
fs=[f for f in s["files"] if not f.get("directory")]
print(len(fs));print(collections.Counter(f["filename"].split("/")[-1].split("_",1)[-1] if "/" in f["filename"] else f["filename"] for f in fs))
for f in fs[:25]:print(f)
r=requests.post("https://openneuro.org/crn/graphql",json={"query":'{dataset(id:"ds004584"){snapshots{tag created}}}'}).json();print(r)
E
python3 -c "import requests" && python3 ls.py; uv --version; python3 --version
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
uv 0.14.0 (x86_64-unknown-linux-gnu)
Python 3.13.18
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
t=open([__import__('glob').glob('paper/*.txt')][0][0]).read()
import re
i=t.find('## Methods'); 
print([ (m.start(),m.group()) for m in re.finditer(r'\n## .*',t)])
m=t[i:]
m=re.sub(r'\\documentclass.*?\\end\{document\}',lambda k:' '+re.sub(r'.*\\begin\{document\}','',k.group(),flags=re.S).replace('\\end{document}','')+' ',m,flags=re.S)
print(m[:24000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; echo $TMPDIR; uv venv -q --python 3.12 v 2>&1; . v/bin/activate; uv pip install -q requests numpy scipy pandas fsspec aiohttp matplotlib statsmodels nbformat pyyaml jsonschema ipykernel numba 2>&1 | tail -3; python ls.py
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/entry.py; grep -n "timeout\|THREADS" tools/entry.py | head -20; python3 -c "import yaml,jsonschema,nbformat"; ls executed 2>/dev/null; ls schemas
```

```
/tmp/claude-1001
2023-05-31T13:49:17.000Z {'Name': 'Rest eyes open', 'ReferencesAndLinks': ['doi: https://doi.org/10.1101/2022.07.26.22278079'], 'HowToAcknowledge': None}
1051
Counter({'task-Rest_channels.tsv': 149, 'task-Rest_coordsystem.json': 149, 'task-Rest_eeg.fdt': 149, 'task-Rest_eeg.json': 149, 'task-Rest_eeg.set': 149, 'task-Rest_electrodes.tsv': 149, 'task-Rest_events.tsv': 149, 'CHANGES': 1, 'README': 1, 'dataset_description.json': 1, '.gitattributes': 1, 'participants.json': 1, 'participants.tsv': 1, 'task-Rest_events.json': 1, 'config': 1})
{'filename': 'CHANGES', 'size': 35, 'annexed': False, 'directory': False, 'id': 'b633f83c8b0eebaaed08c56fcf43123025b56342', 'urls': ['https://s3.amazonaws.com/openneuro.org/ds004584/CHANGES?versionId=ees5_8gBbAk0Hq_FAb3OBf_1kWbUvLxV']}
{'filename': 'README', 'size': 259, 'annexed': False, 'directory': False, 'id': '4f9fc2e6f982d66f4f9255ab21653e9025f49815', 'urls': ['https://s3.amazonaws.com/openneuro.org/ds004584/README?versionId=yYCirJiKhx60lqDicGSfPRjx4Aq1qFs9']}
{'filename': 'dataset_description.json', 'size': 504, 'annexed': False, 'directory': False, 'id': '7625a2ed93e62e013fc8bf232847f97d8c67074b', 'urls': ['https://s3.amazonaws.com/openneuro.org/ds004584/dataset_description.json?versionId=INWnUFW_26cbjocaWyOI8.V1SKkQG02R']}
{'filename': '.gitattributes', 'size': 385, 'annexed': False, 'directory': False, 'id': '89b38f1fc35f86ddd51e24c73748037e139324c9', 'urls': ['https://s3.amazonaws.com/openneuro.org/ds004584/.gitattributes?versionId=jTzHQbbx2EYihektZmCGyIbGe6kr188a']}
{'filename': 'participants.json', 'size': 615, 'annexed': False, 'directory': False, 'id': '985ce0255eb727306fd5cab81de83ac74654782b', 'urls': ['https://s3.amazonaws.com/openneuro.org/ds004584/participants.json?versionId=QKvpfTEEQmNwCbZgyTo2Z0yEZySeHhY3']}
{'filename': 'participants.tsv', 'size': 5915, 'annexed': False, 'directory': False, 'id': 'cd1fd101f869f0300d45172eb6f3b3ed462af7d2', 'urls': ['https://s3.amazonaws.com/openneuro.org/ds0045
[... 21 more lines not kept]
```

```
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
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > meta.py <<'E'
import requests,json,io,pandas as pd,collections,concurrent.futures as cf
fs={f['filename']:f for f in json.load(open("files.json"))["data"]["snapshot"]["files"]}
g=lambda n:requests.get(fs[n]['urls'][0],timeout=60)
for n in ['README','CHANGES','dataset_description.json','participants.json','participants.tsv','task-Rest_events.json']: print('==',n);print(g(n).text)
n=[k for k in fs if 'config' in k];print(n)
s='sub-149/eeg/sub-149_task-Rest_'
for e in ['channels.tsv','eeg.json','events.tsv','coordsystem.json']: print(g(s+e).text)
print(g(s+'electrodes.tsv').text[:400])
for e in ['channels.tsv','electrodes.tsv','events.tsv']:
  print(e,collections.Counter(fs[k]['id'][:8] for k in fs if k.endswith(e)))
ids=collections.Counter(fs[k]['id'] for k in fs if k.endswith('.fdt'));print(len(ids),[k for k,v in ids.items() if v>1])
print(sum(fs[k]['size'] for k in fs if k.endswith('.fdt'))/1e9)
E
python meta.py; nl='## '; cd - >/dev/null; python3 - <<'E'
t=open(__import__('glob').glob('paper/*.txt')[0]).read()
print(t[110400:114500]); print(t[53700:55300])
i=t.find('Supplementary Table 1',114500); print(t[112680:113275]); print(len(t))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > setf.py <<'E'
import requests,json,io,time,numpy as np,scipy.io as sio
fs={f['filename']:f for f in json.load(open("files.json"))["data"]["snapshot"]["files"]}
b=lambda n:requests.get(fs[n]['urls'][0],timeout=60).content
for s in ['001','149']:
    p=f'sub-{s}/eeg/sub-{s}_task-Rest_eeg'
    m=sio.loadmat(io.BytesIO(b(p+'.set')),squeeze_me=True,struct_as_record=False)
    E=m.get('EEG'); 
    d={k:v for k,v in m.items() if not k.startswith('__')} if E is None else E.__dict__
    for k,v in d.items(): print(k,':',repr(v)[:200])
    t=time.time();x=np.frombuffer(b(p+'.fdt'),'<f4').reshape(-1,64).T;print(time.time()-t,x.shape,x.std(1)[:10],x.mean(1)[:10],x[-1][:5])
    ev=d['event'];print([ (e.__dict__) for e in np.atleast_1d(ev)][:5])
E
python setf.py; lscpu | egrep "Model name|Thread|L2|L3|Flags" | cut -c1-200; lscpu | grep -o avx512f
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for u in http://narayanan.lab.uiowa.edu https://narayanan.lab.uiowa.edu/article/datasets https://bit.ly/CogPDEEG https://api.github.com/users/MDFahimAnjum/repos; do echo "== $u"; curl -sL -m 30 "$u" -w '\n%{http_code} %{url_effective}\n' | sed 's/<[^>]*>//g' | grep -v '^\s*$' | grep -iE "eeg|cog|leapd|data|deleted|http|full_name|^[0-9]{3}" | cut -c1-250| head -40; done
curl -s -m 60 https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{ search(q: \"Parkinson exercise EEG Narayanan Iowa\", first: 25) { edges { node { id latestSnapshot { tag description { Name Authors } } } } } }"}' | head -c 5000
```

```
setname : array([], dtype='<U1')
filename : 'sub-001_task-Rest_eeg.set'
filepath : 'Y:\\Data\\Arturo\\All_BIDS\\Rest_BIDS\\sub-001\\eeg'
subject : array([], dtype='<U1')
group : array([], dtype='<U1')
condition : array([], dtype='<U1')
session : array([], dtype=uint8)
comments : 'Original file: PD1001.eeg'
nbchan : 63
trials : 1
pnts : 140830
srate : 500
xmin : 0
xmax : 281.658
times : array([     0,      2,      4, ..., 281654, 281656, 281658],
      shape=(140830,), dtype=int32)
data : 'sub-001_task-Rest_eeg.fdt'
icaact : array([], dtype=uint8)
icawinv : array([], dtype=uint8)
icasphere : array([], dtype=uint8)
[... 40 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; H=https://narayanan.lab.uiowa.edu; curl -sL $H | grep -oE 'href="[^"]*"' | sort -u | grep -iE "data|public|resour|pub" ; for u in $(curl -sL $H | grep -oE 'href="[^"]*"' | sort -u | grep -iE "dataset" | sed 's/href="//;s/"//' | head -3); do case $u in /*) u=$H$u;; esac; echo "== $u"; curl -sL -m 30 $u | sed 's/<script.*<\/script>//' | sed -E 's/href="([^"]*)"/>\1</g;s/<[^>]*>//g' | grep -v '^\s*$' | grep -iE "eeg|cogn|bit.ly|openneuro|parkinson|aerobic|zenodo|dropbox" | cut -c1-400 | head -80; done
```

```
Tue Dec 29 15:18:21 UTC 2026
href="/datasets"
href="https://www.ncbi.nlm.nih.gov/sites/myncbi/nandakumar.narayanan.1/bibliography/40566057/public/?sort=date&amp;direction=descending"
== https://narayanan.lab.uiowa.edu/datasets
                        https://bit.ly/NarayananLabProtocolsProtocols:&nbsp;&nbsp;Lab DatasetsTheta-frequency subthalamic nucleus stimulation increases decision threshold https://pubmed.ncbi.nlm.nih.gov/40374107/Paper https://osf.io/zfdm6/?view_only=eac49c152d634c2c8744578a32020031Behavioral Data https://osf.io/hsz3uModelingAmphetamine increases timing variability by degrading prefrontal temporal
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > surv.py <<'E'
import requests,json,io,time,numpy as np,scipy.io as sio,collections,concurrent.futures as cf,pandas as pd
fs={f['filename']:f for f in json.load(open("files.json"))["data"]["snapshot"]["files"]}
b=lambda n:requests.get(fs[n]['urls'][0],timeout=120).content
def one(i):
    s=f'sub-{i:03d}';p=f'{s}/eeg/{s}_task-Rest_'
    E=sio.loadmat(io.BytesIO(b(p+'eeg.set')),squeeze_me=True,struct_as_record=False)
    E=E.get('EEG',None) and E['EEG'].__dict__ or E
    lab=[c.labels for c in E['chanlocs']]
    ch=pd.read_csv(io.BytesIO(b(p+'channels.tsv')),sep='\t').name.tolist()
    j=json.loads(b(p+'eeg.json'))
    ev=[(str(e.type),float(e.latency)) for e in np.atleast_1d(E['event'])]
    n=E['nbchan'];x=np.frombuffer(b(p+'eeg.fdt'),'<f4').reshape(-1,n).T
    sd=x.std(1);mn=x.mean(1)
    k=[l for l in lab if l not in('Iz','I1','I2','Resp')]
    ii=[lab.index(l) for l in k]
    return dict(s=s,n=n,pnts=E['pnts'],sr=E['srate'],T=x.shape[1],com=str(E['comments']),lab=tuple(lab),chok=ch==lab,k=len(k),dur=j['RecordingDuration'],jn=j['EEGChannelCount'],jsr=j['SamplingFrequency'],ev=ev,nan=int(np.isnan(x).sum()),flat=[l for l,i in zip(k,ii) if sd[i]<1e-3],sdmin=sd[ii].min(),sdmed=np.median(sd[ii]),sdmax=sd[ii].max(),mnmax=np.abs(mn[ii]).max(),fp=x[lab.index('Cz'),5000:15000:10].copy(),absmax=np.abs(x[ii]).max())
t=time.time()
with cf.ThreadPoolExecutor(6) as ex: R=list(ex.map(one,range(1,150)))
print(time.time()-t)
d=pd.DataFrame(R)
print(d[['n','pnts','T','sr','k','dur','jn','jsr','nan','sdmin','sdmed','sdmax','mnmax','absmax']].describe().T.to_string())
print((d.pnts==d['T']).all(),d.chok.all(),(abs(d.dur-d['T']/500)).max())
print(collections.Counter(d['lab']).most_common().__len__()); base=set(R[-1]['lab'])
for L,c in collections.Counter(d['lab']).items(): print(c,len(L),'missing',base-set(L),'extra',set(L)-base, L[-3:])
print(d.flat[d.flat.map(len)>0]); print(collections.Counter(len(e) for e in d.ev), [e for e in d.ev if len(e)>1][:5], d.ev[0])
print(d.com.tolist())
F=np.corrcoef(np.stack(d.fp));np.fill_diagonal(F,0);print('max dup corr',F.max())
print(d.sort_values('T')[['s','T','sdmed']].head(8),d.sort_values('sdmed')[['s','sdmin','sdmed','sdmax','absmax']].iloc[[0,1,2,3,-4,-3,-2,-1]])
d['pd']=np.arange(149)<100;print((d['T']/30000).groupby(d.pd).agg(['mean','std']))
E
python surv.py
```

```
64.1550121307373
        count          mean           std           min           25%           50%           75%           max
n       149.0     63.214765      0.458608     63.000000     63.000000     63.000000     63.000000  6.600000e+01
pnts    149.0  80227.315436  23059.504947  60280.000000  62960.000000  72860.000000  88390.000000  1.713500e+05
T       149.0  80227.315436  23059.504947  60280.000000  62960.000000  72860.000000  88390.000000  1.713500e+05
sr      149.0    500.000000      0.000000    500.000000    500.000000    500.000000    500.000000  5.000000e+02
k       149.0     60.221477      0.787106     60.000000     60.000000     60.000000     60.000000  6.300000e+01
dur     149.0    160.454631     46.119010    120.560000    125.920000    145.720000    176.780000  3.427000e+02
jn      149.0     63.214765      0.458608     63.000000     63.000000     63.000000     63.000000  6.600000e+01
jsr     149.0    500.000000      0.000000    500.000000    500.000000    500.000000    500.000000  5.000000e+02
nan     149.0      0.000000      0.000000      0.000000      0.000000      0.000000      0.000000  0.000000e+00
sdmin   149.0     10.099639     76.744789      0.934191      1.378874      2.080611      4.472497  9.390289e+02
sdmed   149.0     54.606628    274.917114      5.300325     17.916140     22.807549     32.755810  3.365974e+03
sdmax   149.0    521.978333   3647.452148     20.383268     65.461891     98.929375    180.058685  4.405327e+04
mnmax   149.0   6754.433105  81967.164062      2.368164      8.147166     13.293895     22.000340  1.000573e+06
absmax  149.0  10113.169922  85875.218750    128.345764    373.204865    530.178040    968.190552  1.001369e+06
True True 0.0
4
10 63 missing {'Iz', 'Resp', 'I2', 'I1'} extra {'FT9', 'PO3', 'PO4'} ('AF4', 'F2', 'FCz')
109 63 missing {'Resp'} extra set() ('AF4', 'F2', 'FCz')
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > lp.py <<'E'
import numpy as np, numba as nb
from scipy import signal
FS=500.;KMAX=10
def design(bands):
    S=np.zeros((len(bands),6,6));Z=np.zeros((len(bands),6,2))
    for i,(lo,hi) in enumerate(bands):
        s=signal.butter(6,[lo,hi],'bandpass',fs=FS,output='sos');S[i]=s;Z[i]=signal.sosfilt_zi(s)
    return S,Z
L=8;PAD=36
@nb.njit(fastmath={'contract','reassoc','nsz','arcp'},boundscheck=False,error_model='numpy')
def _ff(x,s,zi,buf,out):
    # x[T,L] interleaved; forward then backward through the six sections, MATLAB-style odd reflection
    T=x.shape[0];N=T+2*PAD
    for l in range(L):
        for i in range(PAD):
            buf[i,l]=2*x[0,l]-x[PAD-i,l]; buf[PAD+T+i,l]=2*x[T-1,l]-x[T-2-i,l]
    buf[PAD:PAD+T]=x
    z1=np.empty((6,L));z2=np.empty((6,L));v=np.empty(L)
    for d in range(2):
        a=0 if d==0 else N-1; st=1 if d==0 else -1
        for q in range(6):
            for l in range(L): z1[q,l]=zi[q,0]*buf[a,l]; z2[q,l]=zi[q,1]*buf[a,l]
        for t in range(N):
            n=a+st*t
            for l in range(L): v[l]=buf[n,l]
            for q in range(6):
                b0=s[q,0];b1=s[q,1];b2=s[q,2];a1=s[q,4];a2=s[q,5]
                for l in range(L):
                    u=v[l]; y=b0*u+z1[q,l]
                    z1[q,l]=b1*u-a1*y+z2[q,l]; z2[q,l]=b2*u-a2*y; v[l]=y
            for l in range(L): buf[n,l]=v[l]
    for i in range(0,T,64):
        for l in range(L):
            for t in range(i,min(i+64,T)): out[l,t]=buf[PAD+t,l]
@nb.njit(fastmath={'contract','reassoc','nsz','arcp'},error_model='numpy')
def _dot(a,b):
    s=0.
    for i in range(a.shape[0]): s+=a[i]*b[i]
    return s
@nb.njit(fastmath={'contract','reassoc','nsz','arcp'},error_model='numpy')
def _upd(f,b,k):
    for j in range(f.shape[0]):
        u=f[j];w=b[j]; f[j]=u+k*w; b[j]=w+k*u
@nb.njit(error_model='numpy')
def _burg(y,f,b,refl):
    T=y.shape[0]; f[:T]=y; b[:T]=y
    for m in range(1,KMAX+1):
        ff=f[m:T]; bb=b[:T-m]
        k=-2*_dot(ff,bb)/(_dot(ff,ff)+_dot(bb,bb)); refl[m-1]=k
        _upd(ff,bb,k)
@nb.njit(parallel=True,error_model='numpy')
def extract(X,S,Z,refl,ac,var):
    # X[C,T]; refl[C,B,K], ac[C,B,K+1]
    C,T=X.shape;B=S.shape[0];G=(C+L-1)//L
    for w in nb.prange(G*B):
        g=w//B;b=w-g*B
        xi=np.empty((T,L));
        for l in range(L):
            c=min(g*L+l,C-1)
            for t in range(T): xi[t,l]=X[c,t]
        buf=np.empty((T+2*PAD,L));out=np.empty((L,T));f=np.empty(T);bb=np.empty(T)
        _ff(xi,S[b],Z[b],buf,out)
        for l in range(min(L,C-g*L)):
            c=g*L+l;y=out[l]
            for m in range(KMAX+1): ac[c,b,m]=_dot(y[m:],y[:T-m])
            _burg(y,f,bb,refl[c,b])
def refl2lpc(k):
    """reflection (...,K) -> list of LPC a_1..a_K for each order"""
    out=[];a=k[...,:1]
    out.append(a)
    for m in range(1,k.shape[-1]):
        km=k[...,m:m+1]; a=np.concatenate([a+km*a[...,::-1],km],-1); out.append(a)
    return out
E
cat > t1.py <<'E'
import numpy as np,time,lp
from scipy import signal
rng=np.random.default_rng(0);T=80000
x=signal.lfilter([1],[1,-.97],rng.standard_normal((60,T)))
b=[(2,29),(2,7),(2,10),(29,34)]*2
S,Z=lp.design(b)
r=np.zeros((60,len(b),10));ac=np.zeros((60,len(b),11));v=0
lp.extract(x[:8,:2000].copy(),S[:1],Z[:1],r[:8,:1],ac[:8,:1],None)
t=time.time();lp.extract(x,S,Z,r,ac,None);t=time.time()-t
print('s per recording for 406 bands',t/len(b)*406,'total min',t/len(b)*406*149/60)
def burg(y,K):
    f=y[1:].copy();g=y[:-1].copy();a=np.array([1.]);ks=[]
    for m in range(K):
        k=-2*f@g/(f@f+g@g);ks.append(k);f,g=(f+k*g)[1:],(g+k*f)[:-1]
    return np.array(ks)
for i in range(4):
    y=signal.sosfiltfilt(S[i],x[59],padtype='odd',padlen=36);print(b[i],np.abs(burg(y,10)-r[59,i]).max(),np.abs(burg(y,10)-r[59,i]).round(9)[[1,3,5,7,9]], abs(ac[59,i,0]/(y@y)-1))
E
time python t1.py
```

**Agent calls Bash**

```bash
curl -sL -m 30 https://narayanan.lab.uiowa.edu/datasets | sed 's/<script.*<\/script>//' | sed -E 's/<a[^>]*href="([^"]*)"[^>]*>/ [\1] /g;s/<[^>]*>//g' | tr '\n' ' ' | sed 's/  */ /g' | grep -oiE ".{250}(resting|CogPD|exercise|cognitive impairment).{300}" | head -8
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import requests
u="https://openneuro.org/crn/graphql"
for k in ["Parkinson exercise","Narayanan","NIH toolbox Parkinson"]:
    q='{advancedSearch(query:{bool:{must:[{query_string:{query:"%s"}}]}},datasetType:"All datasets",datasetStatus:"",sortBy:"",first:25){edges{node{id latestSnapshot{description{Name Authors}}}}}}'%k
    r=requests.post(u,json={"query":q},timeout=40).json()
    try:
        for e in r['data']['advancedSearch']['edges']:
            d=e['node']['latestSnapshot']['description'];print(k,e['node']['id'],d['Name'],(d['Authors'] or [])[-2:])
    except Exception as x: print(str(r)[:400])
E
```

```
s per recording for 406 bands 193.2125905752182 total min 479.8112665951252
(2, 29) 8.892886427247504e-14 [0. 0. 0. 0. 0.] 2.220446049250313e-15
(2, 7) 0.00011850600464469174 [0.         0.         0.         0.         0.00011851] 4.218847493575595e-15
(2, 10) 3.057466684275312e-07 [0.00e+00 0.00e+00 0.00e+00 0.00e+00 3.06e-07] 3.9968028886505635e-15
(29, 34) 9.163780845256042e-13 [0. 0. 0. 0. 0.] 9.103828801926284e-15

real	0m12.990s
user	0m14.858s
sys	0m0.614s
Shell cwd was reset to
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > t2.py <<'E'
import numpy as np,time,lp,threading
T=80000;x=np.random.default_rng(0).standard_normal((T,8)).cumsum(0)*.01
S,Z=lp.design([(2,29)]);buf=np.empty((T+72,8));out=np.empty((8,T));f=np.empty(T);b=np.empty(T);r=np.empty(10)
def tm(n,g,k=5):
    g();t=time.time()
    for _ in range(k):g()
    print(n,(time.time()-t)/k*1e3,'ms')
tm('filt x8',lambda:lp._ff(x,S[0],Z[0],buf,out))
print(np.abs(out).max())
tm('burg x1',lambda:lp._burg(out[0],f,b,r))
tm('dot',lambda:lp._dot(f,b),50);tm('upd',lambda:lp._upd(f,b,.1),50)
f[:]=out[0];b[:]=f;tm('upd fresh',lambda:lp._upd(f,b,1e-9),50)
E
python t2.py; nproc; uptime
```

```
filt x8 7.498931884765625 ms
0.16114544585721313
burg x1 0.48775672912597656 ms
dot 0.011529922485351562 ms
upd 0.02089977264404297 ms
upd fresh 0.0205230712890625 ms
4
 15:20:36 up 33 min,  0 users,  load average: 0.29, 0.14, 0.08
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; for e in "A=1" "NUMBA_SLP_VECTORIZE=1" "NUMBA_SLP_VECTORIZE=1 NUMBA_CPU_FEATURES="; do echo "$e"; env $(echo $e| cut -d' ' -f1) python t2.py | head -1; done
sed 's/^def _ff(x,s,zi,buf,out):/def _ff(x,s,zi,buf,out):\n    L=x.shape[1]/' lp.py > lp2.py
sed 's/import lp$/&/;s/numpy as np,time,lp,/numpy as np,time,lp2 as lp,/' t2.py > t3.py; python t3.py | head -1
cat > t4.py <<'E'
# section-by-section pass with scalar-tuple state per lane
import numpy as np,numba as nb,time,lp
from numba import njit
FM={'contract','reassoc','nsz','arcp'}
@njit(fastmath=FM,error_model='numpy')
def sec2(buf,a,n,st,s,zi):
    # one section over time, lanes explicit
    b0,b1,b2,a1,a2=s[0],s[1],s[2],s[4],s[5]
    L=buf.shape[1]
    z1=zi[0]*buf[a];z2=zi[1]*buf[a]
    for t in range(n):
        r=buf[a+st*t]
        for l in range(L):
            u=r[l];y=b0*u+z1[l];z1[l]=b1*u-a1*y+z2[l];z2[l]=b2*u-a2*y;r[l]=y
T=80000;S,Z=lp.design([(2,29)]);b=np.random.standard_normal((T+72,8))
sec2(b,0,T,1,S[0,0],Z[0,0]);t=time.time()
for _ in range(5): sec2(b,0,T,1,S[0,0],Z[0,0])
print('sec',(time.time()-t)/5*1e3*12)
E
python t4.py; NUMBA_SLP_VECTORIZE=1 python t4.py
```

```
A=1
filt x8 7.453107833862305 ms
NUMBA_SLP_VECTORIZE=1
filt x8 7.53326416015625 ms
NUMBA_SLP_VECTORIZE=1 NUMBA_CPU_FEATURES=
filt x8 7.585239410400391 ms
filt x8 3.8048744201660156 ms
sec 5.314064025878906
sec 5.3455352783203125
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > lp3.py <<'E'
import numpy as np, numba as nb
from lp import design,_burg,_dot,KMAX,refl2lpc
FM={'contract','reassoc','nsz','arcp'};PAD=36
@nb.njit(fastmath=FM,error_model='numpy')
def _ff(x,s,zi,buf,z1,z2,v):
    """x[T,L] in, zero-phase result left in buf[PAD:PAD+T]"""
    T,L=x.shape;N=T+2*PAD
    for i in range(PAD):
        for l in range(L):
            buf[i,l]=2*x[0,l]-x[PAD-i,l]; buf[PAD+T+i,l]=2*x[T-1,l]-x[T-2-i,l]
    for t in range(T):
        for l in range(L): buf[PAD+t,l]=x[t,l]
    for d in range(2):
        a=0 if d==0 else N-1; st=1-2*d
        for q in range(6):
            for l in range(L): z1[q,l]=zi[q,0]*buf[a,l]; z2[q,l]=zi[q,1]*buf[a,l]
        for t in range(N):
            r=buf[a+st*t]
            for q in range(6):
                b0=s[q,0];b1=s[q,1];b2=s[q,2];a1=s[q,4];a2=s[q,5];p1=z1[q];p2=z2[q]
                for l in range(L):
                    u=r[l]; y=b0*u+p1[l]
                    p1[l]=b1*u-a1*y+p2[l]; p2[l]=b2*u-a2*y; r[l]=y
@nb.njit(parallel=True,error_model='numpy')
def extract(X,S,Z,refl,ac,L,nt):
    C,T=X.shape;B=S.shape[0];G=(C+L-1)//L
    xi=np.empty((G,T,L))
    for g in nb.prange(G):
        for t in range(T):
            for l in range(L): xi[g,t,l]=X[min(g*L+l,C-1),t]
    W=np.empty((nt,T+2*PAD,L));Y=np.empty((nt,3,T))
    for h in nb.prange(nt):
        z1=np.empty((6,L));z2=np.empty((6,L));v=np.empty(L);buf=W[h];y=Y[h,0]
        for w in range(h,G*B,nt):
            g=w//B;b=w-g*B
            _ff(xi[g],S[b],Z[b],buf,z1,z2,v)
            for l in range(min(L,C-g*L)):
                c=g*L+l
                for t in range(T): y[t]=buf[PAD+t,l]
                for m in range(KMAX+1): ac[c,b,m]=_dot(y[m:],y[:T-m])
                _burg(y,Y[h,1],Y[h,2],refl[c,b])
E
cat > t5.py <<'E'
import numpy as np,time,lp3 as lp
x=np.random.default_rng(0).standard_normal((60,80000)).cumsum(1)
S,Z=lp.design([(2,29),(2,7),(2,10),(29,34)]);n=4
r=np.zeros((60,n,10));ac=np.zeros((60,n,11))
lp.extract(x[:8,:500].copy(),S[:1],Z[:1],r,ac,8,4)
for nt in (4,2):
  for L in (4,6,12,20,30):
    t=time.time();lp.extract(x,S,Z,r,ac,L,nt);t=time.time()-t
    print(nt,L,'total min',round(t/n*406*149/60,1),flush=True)
E
time python t5.py
```

```
4 4 total min 66.1
4 6 total min 65.0
4 12 total min 54.7
4 20 total min 52.9
4 30 total min 50.6
2 4 total min 70.6
2 6 total min 59.1
2 12 total min 45.9
2 20 total min 43.0
2 30 total min 47.3

real	0m8.060s
user	0m12.754s
sys	0m0.379s
Shell cwd was reset to
```

**Agent**

The NumPy-free kernel works but would take about 43 minutes for the full search. I'm tightening the inner loops, and results still have to match a reference implementation.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > lp4.py <<'E'
import numpy as np, numba as nb
from scipy import signal
from lp import refl2lpc
FM={'contract','reassoc','nsz','arcp'};PAD=36;KMAX=10
def design(bands):
    """butter(6, band) as six sections with numerator g(1 - z^-2)"""
    S=np.zeros((len(bands),6,3))
    for i,(lo,hi) in enumerate(bands):
        z,p,k=signal.butter(6,[lo,hi],'bandpass',fs=500.,output='zpk')
        p=p[p.imag>0]; p=p[np.argsort(np.abs(p))]
        S[i,:,0]=k**(1/6);S[i,:,1]=-2*p.real;S[i,:,2]=np.abs(p)**2
    return S
@nb.njit(fastmath=FM,error_model='numpy')
def _ff(x,s,buf,z1,z2,v):
    T,L=x.shape;N=T+2*PAD
    for i in range(PAD):
        for l in range(L):
            buf[i,l]=2*x[0,l]-x[PAD-i,l]; buf[PAD+T+i,l]=2*x[T-1,l]-x[T-2-i,l]
    for t in range(T):
        for l in range(L): buf[PAD+t,l]=x[t,l]
    for d in range(2):
        a=0 if d==0 else N-1; st=1-2*d
        # steady state for a constant input buf[a]: first section passes nothing, the others see 0
        for q in range(6):
            for l in range(L):
                u=buf[a,l] if q==0 else 0.
                z1[q,l]=-s[q,0]*u; z2[q,l]=-s[q,0]*u
        for t in range(N):
            r=buf[a+st*t]
            for q in range(6):
                g=s[q,0];a1=s[q,1];a2=s[q,2];p1=z1[q];p2=z2[q]
                for l in range(L):
                    u=g*r[l]; y=u+p1[l]
                    p1[l]=p2[l]-a1*y; p2[l]=-u-a2*y; r[l]=y
@nb.njit(fastmath=FM,error_model='numpy')
def _step(f,b,k):
    """one lattice step in place; returns the sums the next reflection coefficient needs"""
    n=f.shape[0]; u=f[0];w=b[0]
    f[0]=u+k*w; p=w+k*u; b[0]=p
    num=0.;d1=0.;d2=p*p
    for j in range(1,n):
        u=f[j];w=b[j];x=u+k*w;q=w+k*u
        f[j]=x;b[j]=q
        num+=x*p; d1+=x*x; d2+=q*q
        p=q
    return num,d1+d2-p*p
@nb.njit(fastmath=FM,error_model='numpy')
def _init(y,f,b):
    n=y.shape[0];num=0.;d=0.
    for j in range(n): f[j]=y[j];b[j]=y[j]
    for j in range(n-1): num+=y[j]*y[j+1]; d+=y[j]*y[j]+y[j+1]*y[j+1]
    return num,d
@nb.njit(error_model='numpy')
def _burg(y,f,b,refl):
    T=y.shape[0]; num,den=_init(y,f,b)
    for m in range(1,KMAX+1):
        k=-2*num/den; refl[m-1]=k
        if m<KMAX: num,den=_step(f[m:T],b[:T-m],k)
@nb.njit(fastmath=FM,error_model='numpy')
def _ac(y,out):
    T=y.shape[0];out[:]=0
    for i in range(0,T,1024):
        for m in range(KMAX+1):
            e=min(i+1024,T-m);s=0.
            for t in range(i,e): s+=y[t]*y[t+m]
            out[m]+=s
@nb.njit(parallel=True,error_model='numpy')
def extract(X,S,refl,ac,L,nt):
    C,T=X.shape;B=S.shape[0];G=(C+L-1)//L
    xi=np.empty((G,T,L))
    for g in nb.prange(G):
        for t in range(T):
            for l in range(L): xi[g,t,l]=X[min(g*L+l,C-1),t]
    W=np.empty((nt,T+2*PAD,L));Y=np.empty((nt,3,T))
    for h in nb.prange(nt):
        z1=np.empty((6,L));z2=np.empty((6,L));v=np.empty(L);buf=W[h];y=Y[h,0]
        for w in range(h,G*B,nt):
            g=w//B;b=w-g*B
            _ff(xi[g],S[b],buf,z1,z2,v)
            for l in range(min(L,C-g*L)):
                c=g*L+l
                for t in range(T): y[t]=buf[PAD+t,l]
                _ac(y,ac[c,b]); _burg(y,Y[h,1],Y[h,2],refl[c,b])
E
cat > t6.py <<'E'
import numpy as np,time,lp4 as lp
from scipy import signal
x=np.random.default_rng(0).standard_normal((60,80000)).cumsum(1)
bd=[(2,29),(2,7),(2,10),(29,34)]
S=lp.design(bd);n=4
r=np.zeros((60,n,10));ac=np.zeros((60,n,11))
lp.extract(x[:8,:500].copy(),S[:1],r,ac,8,4)
buf=np.empty((80072,20));z=np.empty((6,20));f=np.empty(80000);b=f.copy()
t=time.time();lp._ff(x[:20].T.copy(),S[0],buf,z,z.copy(),z[0]);print('filt/ch',(time.time()-t)/20*1e3)
t=time.time();[lp._burg(buf[36:-36,0].copy(),f,b,r[0,0]) for _ in range(9)];print('burg',(time.time()-t)/9*1e3)
for nt in (4,3,2):
  for L in (8,12,20,30):
    t=time.time();lp.extract(x,S,r,ac,L,nt);t=time.time()-t
    print(nt,L,'total min',round(t/n*406*149/60,1),flush=True)
def burg(y,K):
    f=y[1:].copy();g=y[:-1].copy();ks=[]
    for m in range(K):
        k=-2*f@g/(f@f+g@g);ks.append(k);f,g=(f+k*g)[1:],(g+k*f)[:-1]
    return np.array(ks)
for i,e in enumerate(bd):
    y=signal.sosfiltfilt(signal.butter(6,e,'bandpass',fs=500,output='sos'),x[59],padtype='odd',padlen=36);print(e,np.abs(burg(y,10)-r[59,i]), abs(ac[59,i,0]/(y@y)-1))
E
python t6.py
```

```
filt/ch 0.7765531539916992
burg 0.6099806891547309
4 8 total min 43.2
4 12 total min 40.4
4 20 total min 37.3
4 30 total min 38.8
3 8 total min 51.2
3 12 total min 46.7
3 20 total min 45.4
3 30 total min 49.5
2 8 total min 53.6
2 12 total min 47.9
2 20 total min 44.3
2 30 total min 47.9
(2, 29) [0.00000000e+00 7.77156117e-16 6.66133815e-16 6.66133815e-16
 1.55431223e-15 9.99200722e-16 0.00000000e+00 1.66533454e-15
 9.88098492e-15 2.53130850e-14] 1.1168843627729075e-13
(2, 7) [2.10942375e-15 5.55111512e-16 6.66133815e-16 2.22044605e-16
 2.22044605e-16 5.55111512e-16 3.37396777e-13 3.20969806e-10
 6.56682988e-07 4.59371391e-04] 5.184741524999481e-13
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
s=open('lp4.py').read()
a=s.index('@nb.njit(fastmath=FM,error_model=\'numpy\')\ndef _step');b=s.index('@nb.njit(fastmath=FM,error_model=\'numpy\')\ndef _init')
new='''@nb.njit(fastmath=FM,error_model='numpy')
def _step(f,b,k):
    """one lattice step in place, in blocks that stay in the L1 cache; returns the next sums"""
    n=f.shape[0];num=0.;den=0.
    for i in range(0,n,1024):
        e=min(i+1024,n)
        for j in range(i,e):
            u=f[j];w=b[j]; f[j]=u+k*w; b[j]=w+k*u
        i1=max(i,1)
        for j in range(i1,e):
            num+=f[j]*b[j-1]; den+=f[j]*f[j]+b[j-1]*b[j-1]
    return num,den
'''
s=s[:a]+new+s[b:]
s='''import os
import llvmlite.binding as _ll
if os.environ.get('W512')=='1':
    os.environ['NUMBA_CPU_NAME']=_ll.get_host_cpu_name(); os.environ['NUMBA_CPU_FEATURES']=_ll.get_host_cpu_features().flatten()+',-prefer-256-bit'
'''+s.replace('from lp import refl2lpc\n','')
open('lp5.py','w').write(s)
t=open('t6.py').read().replace('lp4','lp5').replace('for nt in (4,3,2)','for nt in (4,2)').replace('(8,12,20,30)','(8,16,20,32,60)')
open('t7.py','w').write(t)
E
python t7.py; echo; W512=1 python t7.py
```

```
filt/ch 0.723564624786377
burg 1.2538168165418837
4 8 total min 64.2
4 16 total min 60.7
4 20 total min 59.5
4 32 total min 69.9
4 60 total min 62.4
2 8 total min 71.9
2 16 total min 66.6
2 20 total min 64.9
2 32 total min 71.2
2 60 total min 65.8
(2, 29) [0.00000000e+00 6.66133815e-16 8.88178420e-16 5.77315973e-15
 3.66373598e-15 4.66293670e-15 2.77555756e-15 7.10542736e-15
 1.23234756e-14 2.99760217e-14] 1.1168843627729075e-13
(2, 7) [2.10942375e-15 1.11022302e-16 5.44009282e-15 4.66293670e-15
 4.55191440e-15 6.66133815e-16 3.37840866e-13 3.20964477e-10
 6.56682327e-07 4.59370930e-04] 5.184741524999481e-13
(2, 10) [6.66133815e-16 8.88178420e-16 4.44089210e-15 0.00000000e+00
 4.32986980e-15 2.22044605e-15 2.49023024e-13 9.61331015e-12
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
s=open('lp5.py').read()
a=s.index('@nb.njit(fastmath=FM,error_model=\'numpy\')\ndef _step');b=s.index('@nb.njit(fastmath=FM,error_model=\'numpy\')\ndef _init')
new='''@nb.njit(fastmath=FM,error_model='numpy')
def _upd(f,b,k):
    for j in range(f.shape[0]):
        u=f[j];w=b[j]; f[j]=u+k*w; b[j]=w+k*u
@nb.njit(fastmath=FM,error_model='numpy')
def _sums(f,b):
    p=0.;q=0.;r=0.
    for j in range(f.shape[0]):
        p+=f[j]*b[j]; q+=f[j]*f[j]; r+=b[j]*b[j]
    return p,q+r
@nb.njit(error_model='numpy')
def _step(f,b,k):
    """one lattice step in place, in blocks that stay in the L1 cache; returns the next sums"""
    n=f.shape[0];num=0.;den=0.
    for i in range(0,n,1024):
        e=min(i+1024,n)
        _upd(f[i:e],b[i:e],k)
        i1=max(i,1)
        p,q=_sums(f[i1:e],b[i1-1:e-1]); num+=p;den+=q
    return num,den
'''
s=s[:a]+new+s[b:]
open('lp6.py','w').write(s)
t=open('t7.py').read().replace('lp5','lp6').replace('(8,16,20,32,60)','(8,20)')
t=t.replace("for nt in (4,2)","t=time.time();[lp._ff(X20,S[0],buf,z,z.copy(),z[0]) for _ in range(5)];print('warm filt/ch',(time.time()-t)/100*1e3)\nfor nt in (4,)").replace("t=time.time();lp._ff(","X20=x[:20].T.copy()\nt=time.time();lp._ff(",1)
open('t8.py','w').write(t)
E
python t8.py | head -6; W512=1 python t8.py|head -6
```

```
filt/ch 0.7479190826416016
burg 0.652207268608941
warm filt/ch 0.5111217498779297
4 8 total min 44.6
4 20 total min 38.6
(2, 29) [0.00000000e+00 2.22044605e-16 3.33066907e-16 9.99200722e-16
filt/ch 0.8305788040161133
burg 0.6303257412380643
warm filt/ch 0.599672794342041
4 8 total min 46.0
4 20 total min 39.8
(2, 29) [6.66133815e-16 0.00000000e+00 7.77156117e-16 4.44089210e-16
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; date -u; cat > code.py <<'E'
import requests,re,io,zipfile
r=requests.get("https://bit.ly/2QD3N7j",allow_redirects=True,stream=True,timeout=40);print(r.status_code,r.url,r.headers.get('content-type'),r.headers.get('content-length'));u=r.url;r.close()
u=re.sub(r'dl=0','dl=1',u) if 'dl=' in u else u+('&' if '?' in u else '?')+'dl=1'
r=requests.get(u,stream=True,timeout=40);print(r.status_code,r.url[:90],r.headers.get('content-type'),r.headers.get('content-length'),r.headers.get('accept-ranges'))
final=r.url;r.close()
import fsspec
f=fsspec.open(final,block_size=2**20).open();print(f.size)
z=zipfile.ZipFile(f);n=[i for i in z.infolist() if i.filename.endswith('.m')]
print(len(n));[print(i.filename,i.file_size) for i in n]
for w in ['create_filter.m','FilterDataNewGeneralized.m','YWcalculateGeneralized.m','data_load.m','lpf_smooth_x4.m','display_psdB.m','power_finder.m','psd_signal.m']:
    m=[i for i in n if i.filename.endswith('/'+w)]
    print('\n=====',w,len(m))
    if m: print(z.read(m[0]).decode('latin1')[:3500])
E
timeout 100 python code.py
```

```
Exit code 1
Tue Dec 29 15:23:54 UTC 2026
200 https://www.dropbox.com/scl/fi/lghvbni8j2fkcftu8bhrc/Data-and-Code.zip?rlkey=u2uvhy8emjamdloofcv2d6sap&dl=0 text/html; charset=utf-8 None
200 https://uc2e2acd9b0e4804e9682b2a442c.dl.dropboxusercontent.com/cd/0/get/DOuG3pegdHFs4-eXZE application/binary 8208565407 bytes
8208565407
Traceback (most recent call last):
  File "/tmp/claude-1001/w/code.py", line 8, in <module>
    z=zipfile.ZipFile(f);n=[i for i in z.infolist() if i.filename.endswith('.m')]
      ^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/zipfile/__init__.py", line 1396, in __init__
    self._RealGetContents()
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/zipfile/__init__.py", line 1459, in _RealGetContents
    endrec = _EndRecData(fp)
             ^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/zipfile/__init__.py", line 315, in _EndRecData
    data = fpin.read(sizeEndCentDir)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/fsspec/implementations/http.py", line 649, in read
    return super().read(length)
           ^^^^^^^^^^^^^^^^^^^^
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
s=open('code.py').read()
a=s.index("r=requests.get(u,stream");b=s.index("n=[i for i")
s=s[:a]+'''
class F(io.RawIOBase):
    def __init__(s):
        s.p=0;s.S=requests.Session();r=s.S.get(u,headers={'Range':'bytes=0-1'},timeout=40);print(r.status_code,r.headers.get('content-range'));s.u=r.url;s.n=int(r.headers['content-range'].split('/')[1]);s.c={}
    def seekable(s):return True
    def readable(s):return True
    def tell(s):return s.p
    def seek(s,o,w=0): s.p=[0,s.p,s.n][w]+o;return s.p
    def blk(s,i):
        if i not in s.c:
            B=2**18;h={'Range':f'bytes={i*B}-{min(s.n,(i+1)*B)-1}'}
            r=s.S.get(s.u,headers=h,timeout=40)
            if r.status_code!=206: r=s.S.get(u,headers=h,timeout=40);s.u=r.url
            assert r.status_code==206,r.status_code
            s.c[i]=r.content
        return s.c[i]
    def read(s,k=-1):
        if k<0:k=s.n-s.p
        k=min(k,s.n-s.p);B=2**18;o=b''
        while len(o)<k:
            q=s.p//B;d=s.blk(q)[s.p-q*B:][:k-len(o)];o+=d;s.p+=len(d)
        return o
f=F();z=zipfile.ZipFile(f);'''+s[b:]
open('code.py','w').write(s)
E
timeout 100 python code.py
```

```
<persisted-output>
Output too large (166.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b5b81d38-34f7-4b34-9ac6-01ccfd102728/tool-results/b9t5wnfrm.txt

Preview (first 2KB):
200 https://www.dropbox.com/scl/fi/lghvbni8j2fkcftu8bhrc/Data-and-Code.zip?rlkey=u2uvhy8emjamdloofcv2d6sap&dl=0 text/html; charset=utf-8 None
206 bytes 0-1/8208565407
1516
Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/Contents.m 1507
Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/eeglab.m 114863
Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/@eegobj/display.m 350
Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/@eegobj/eegobj.m 304
Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/@eegobj/fieldnames.m 69
Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/@eegobj/horzcat2.m 149
Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/@eegobj/isfield.m 86
Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/@eegobj/isstruct.m 48
Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/@eegobj/length.m 379
Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/@eegobj/orderfields.m 143
Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/@eegobj/rmfield.m 86
Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/@eegobj/simpletest.m 154
Dataset/IowaDataset/CodesForProcess/eeglab_current/eeglab2019_1/functions/@eegobj/subsasgn.m 2873
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "sharable\|\.m [0-9]*$" $HOME/.claude/projects/-home-runner-work-encore-registry-encore-registry/b5b81d38-34f7-4b34-9ac6-01ccfd102728/tool-results/b9t5wnfrm.txt | grep -iv eeglab | cut -d: -f2 | head -90; cd $TMPDIR/w; . v/bin/activate; sed -i '/^print(len(n))/s/;\[print.*//' code.py; sed -i "s/for w in \[/for w in ['hyperparameter_finder.m','combined_classifier.m','LEAPD_index.m',/" code.py; timeout 100 python code.py | sed -n '3,$p'
```

```
Dataset/IowaDataset/CodesForProcess/EEGProjectDataProcess-master/ImporterWithGUI.m 4444
Dataset/IowaDataset/CodesForProcess/EEGProjectDataProcess-master/OrganizerWithGUI.m 4285
Dataset/UNMDataset/Jim_rest_data_organizer.m 2297
Dataset/UNMDataset/Jim_rest_data_organizerEYESCLOSED.m 3757
Dataset/UNMDataset/Jim_rest_data_organizerEYESOPEN.m 3759
Dataset/UNMDataset_OFF/Jim_rest_data_organizer.m 2592
sharable code/Best Channel Selection OptVer/Code/arburg_ongpu.m 3680
sharable code/Best Channel Selection OptVer/Code/best_channel_finder.m 403
sharable code/Best Channel Selection OptVer/Code/create_filter.m 507
sharable code/Best Channel Selection OptVer/Code/data_formatter.m 714
sharable code/Best Channel Selection OptVer/Code/data_load.m 1003
sharable code/Best Channel Selection OptVer/Code/data_splitter_CV.m 170
sharable code/Best Channel Selection OptVer/Code/file_load.m 972
sharable code/Best Channel Selection OptVer/Code/FilterDataNewGeneralized.m 416
sharable code/Best Channel Selection OptVer/Code/hyperparameter_finder.m 3914
sharable code/Best Channel Selection OptVer/Code/hyperplane_classifier.m 2212
sharable code/Best Channel Selection OptVer/Code/hyperplane_finder.m 979
sharable code/Best Channel Selection OptVer/Code/kfold_cv.m 977
sharable code/Best Channel Selection OptVer/Code/lpf_smooth_x4.m 3599
sharable code/Best Channel Selection OptVer/Code/parfor_wait.m 4486
[... 623 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/anjum-2024; cat > entries/anjum-2024/leapd.py <<'E'
"""Loading OpenNeuro ds004584 (snapshot 1.0.0) and the measures of Anjum et al. (2024).

Where each choice comes from. The letters are those of the header of claims/anjum-2024.yaml. "The
2020 code" is the MATLAB code of the group's 2020 LEAPD paper (bit.ly/2QD3N7j, folder "sharable
code"), used where this paper is silent, as the claims file says.

- 60 electrodes, energy normalization, FFT line-noise removal: E. The replacement of the bins of 57 to
  63, 177 to 183 and 197 to 203 Hz by their neighbours follows lpf_smooth_x4.m.
- Welch spectrum (600-sample Hamming window, 300 overlap, 600-point FFT, no detrending, as MATLAB's
  pwelch) and trapezoidal band power: S.
- Butterworth bandpass, butter(6, band) as second-order sections run forward and backward
  (create_filter.m, FilterDataNewGeneralized.m), and Burg's LPC: L.
- Class subspaces, distances and index: L, equations 2 to 6 of the paper, read as the text has them.
- Folds are stratified by class: V. How participants are dealt to folds is a standard choice.
- Spearman partial correlation given age, two-sided p from t with N - 3 degrees of freedom: R.
"""
import concurrent.futures as cf
import io
import json
import os

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numba as nb
import numpy as np
import pandas as pd
import requests
import scipy.fft as sfft
import scipy.io as sio
from scipy import signal, stats

nb.set_num_threads(min(4, os.cpu_count() or 1))
DATASET, TAG, FS = "ds004584", "1.0.0", 500.0
KMAX = 10
KS = np.arange(2, KMAX + 1)                                   # LPC orders searched (H)
BANDS = [(lo, hi) for lo in range(2, 35) for hi in range(lo + 1, 35) if hi - lo > 4]   # H
CANON = {"delta": (1, 4), "theta": (4, 8), "alpha": (8, 13), "beta": (13, 30), "gamma": (31, 100)}
NOTCH = ((57, 63), (177, 183), (197, 203))
FM = {"contract", "reassoc", "nsz", "arcp"}
PAD = 36                                                      # filtfilt's 3 x filter order


# ---------------------------------------------------------------- loading
def list_files():
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (DATASET, TAG))
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}


def fetch(files, name):
    for k in range(5):
        try:
            r = requests.get(files[name]["urls"][0], timeout=120)
            r.raise_for_status()
            assert len(r.content) == files[name]["size"]
            return r.content
        except Exception:
            if k == 4:
                raise


def participants(files):
    d = pd.read_csv(io.BytesIO(fetch(files, "participants.tsv")), sep="\t")
    d["pd"] = d.GROUP == "PD"
    d["impaired"] = d.MOCA < 26
    return d


def read_recording(files, sub):
    """header facts and the float32 samples [channel, time] of one participant, in memory"""
    p = f"{sub}/eeg/{sub}_task-Rest_"
    E = sio.loadmat(io.BytesIO(fetch(files, p + "eeg.set")), squeeze_me=True, struct_as_record=False)
    labels = [c.labels for c in E["chanlocs"]]
    side = json.loads(fetch(files, p + "eeg.json"))
    chan = pd.read_csv(io.BytesIO(fetch(files, p + "channels.tsv")), sep="\t").name.tolist()
    x = np.frombuffer(fetch(files, p + "eeg.fdt"), "<f4").reshape(-1, len(labels)).T
    ev = np.atleast_1d(E["event"])
    info = dict(sub=sub, original=str(E["comments"]), srate=float(E["srate"]), json_srate=side["SamplingFrequency"],
                pnts=int(E["pnts"]), T=x.shape[1], json_duration=side["RecordingDuration"], labels=labels,
                channels_tsv_agrees=chan == labels, events=[str(e.type) for e in ev],
                reference=side["EEGReference"])
    return info, x


def load_all(files, subs, workers=6):
    """infos and the 60 common electrodes of every participant (float32), Iz, I1 and I2 left out"""
    with cf.ThreadPoolExecutor(workers) as ex:
        got = list(ex.map(lambda s: read_recording(files, s), subs))
    common = set.intersection(*[set(i["labels"]) for i, _ in got]) - {"Iz", "I1", "I2"}
    chans = [c for c in got[0][0]["labels"] if c in common]
    return [i for i, _ in got], chans, [x[[i["labels"].index(c) for c in chans]] for i, x in got]


# ---------------------------------------------------------------- E, preprocessing
def prep(x, demean=False):
    """x [channel, time]; divided by the root of its total energy, then line noise replaced"""
    x = np.asarray(x, float)
    if demean:                                                # variant only
        x = x - x.mean(1, keepdims=True)
    x = x / np.sqrt((x ** 2).sum(1, keepdims=True))
    if x.shape[1] % 2 == 0:                                   # lpf_smooth_x4.m drops the first sample
        x = x[:, 1:]
    n = x.shape[1]
    F = sfft.rfft(x, axis=1, workers=4)
    f = np.arange(F.shape[1]) * FS / n
    for lo, hi in NOTCH:
        b = np.flatnonzero((f >= lo) & (f <= hi))
        h = len(b) // 2
        F[:, b[:h]] = F[:, b[:h] - h]
        F[:, b[-h:]] = F[:, b[-h:] + h]
        if len(b) % 2:
            F[:, b[h]] = (F[:, b[h] - 1] + F[:, b[h] + 1]) / 2
    return sfft.irfft(F, n, axis=1, workers=4)


# ---------------------------------------------------------------- S, spectra
def welch(x):
    return signal.welch(x, FS, window=signal.get_window("hamming", 600, fftbins=False), nperseg=600,
                        noverlap=300, nfft=600, detrend=False, axis=-1)


def band_power(f, P, relative=False):
    """[..., 5] power in the canonical bands; relative divides by the total area first (S-b)"""
    if relative:
        P = P / np.trapezoid(P, axis=-1)[..., None]
    out = []
    for lo, hi in CANON.values():
        k = (f >= lo) & (f <= hi)
        out.append(np.trapezoid(P[..., k], f[k], axis=-1))
    return np.stack(out, -1)


# ---------------------------------------------------------------- L, filter and LPC
def design(bands):
    """butter(6, band) as six sections g (1 - z^-2) / (1 + a1 z^-1 + a2 z^-2): rows g, a1, a2"""
    S = np.zeros((len(bands), 6, 3))
    for i, b in enumerate(bands):
        _, p, k = signal.butter(6, b, "bandpass", fs=FS, output="zpk")
        p = p[p.imag > 0]
        p = p[np.argsort(np.abs(p))]
        S[i] = np.column_stack([np.full(6, k ** (1 / 6)), -2 * p.real, np.abs(p) ** 2])
    return S


@nb.njit(fastmath=FM, error_model="numpy", cache=False)
def _filtfilt(x, s, buf, z1, z2):
    """x [time, lane]; the zero-phase result is buf[PAD:PAD + time] (odd reflection at both ends)"""
    T, L = x.shape
    N = T + 2 * PAD
    for i in range(PAD):
        for l in range(L):
            buf[i, l] = 2 * x[0, l] - x[PAD - i, l]
            buf[PAD + T + i, l] = 2 * x[T - 1, l] - x[T - 2 - i, l]
    for t in range(T):
        for l in range(L):
            buf[PAD + t, l] = x[t, l]
    for d in range(2):
        a = 0 if d == 0 else N - 1
        st = 1 - 2 * d
        for q in range(6):                                    # steady state for the first value
            for l in range(L):
                u = -s[q, 0] * buf[a, l] if q == 0 else 0.0
                z1[q, l] = u
                z2[q, l] = u
        for t in range(N):
            r = buf[a + st * t]
            for q in range(6):
                g = s[q, 0]; a1 = s[q, 1]; a2 = s[q, 2]
                p1 = z1[q]; p2 = z2[q]
                for l in range(L):
                    u = g * r[l]
                    y = u + p1[l]
                    p1[l] = p2[l] - a1 * y
                    p2[l] = -u - a2 * y
                    r[l] = y


@nb.njit(fastmath=FM, error_model="numpy")
def _update(f, b, k):
    for j in range(f.shape[0]):
        u = f[j]; w = b[j]
        f[j] = u + k * w
        b[j] = w + k * u


@nb.njit(fastmath=FM, error_model="numpy")
def _sums(f, b):
    p = 0.0; q = 0.0; r = 0.0
    for j in range(f.shape[0]):
        p += f[j] * b[j]; q += f[j] * f[j]; r += b[j] * b[j]
    return p, q + r


@nb.njit(error_model="numpy")
def _burg(y, f, b, refl):
    """Burg's reflection coefficients of orders 1 to KMAX, in blocks that stay in the cache"""
    T = y.shape[0]
    f[:] = y; b[:] = y
    num, den = _sums(f[1:], b[:T - 1])
    for m in range(1, KMAX + 1):
        k = -2 * num / den
        refl[m - 1] = k
        if m == KMAX:
            break
        n = T - m
        num = 0.0; den = 0.0
        for i in range(0, n, 1024):
            e = min(i + 1024, n)
            _update(f[m + i:m + e], b[i:e], k)
            j = max(i, 1)
            p, q = _sums(f[m + j:m + e], b[j - 1:e - 1])
            num += p; den += q


@nb.njit(fastmath=FM, error_model="numpy")
def _autocorr(y, out):
    T = y.shape[0]
    out[:] = 0
    for i in range(0, T, 1024):
        for m in range(KMAX + 1):
            s = 0.0
            for t in range(i, min(i + 1024, T - m)):
                s += y[t] * y[t + m]
            out[m] += s


@nb.njit(parallel=True, error_model="numpy")
def _extract(X, S, refl, ac, L, nt):
    C, T = X.shape
    B = S.shape[0]
    G = (C + L - 1) // L
    xi = np.empty((G, T, L))
    for g in nb.prange(G):
        for t in range(T):
            for l in range(L):
                xi[g, t, l] = X[min(g * L + l, C - 1), t]
    W = np.empty((nt, T + 2 * PAD, L))
    Y = np.empty((nt, 3, T))
    for h in nb.prange(nt):
        z1 = np.empty((6, L)); z2 = np.empty((6, L))
        buf = W[h]; y = Y[h, 0]
        for w in range(h, G * B, nt):
            g = w // B
            b = w - g * B
            _filtfilt(xi[g], S[b], buf, z1, z2)
            for l in range(min(L, C - g * L)):
                c = g * L + l
                for t in range(T):
                    y[t] = buf[PAD + t, l]
                _autocorr(y, ac[c, b])
                _burg(y, Y[h, 1], Y[h, 2], refl[c, b])


def encode(X, bands):
    """Burg reflection coefficients [channel, band, 10] and autocorrelations [channel, band, 11]"""
    refl = np.empty((len(X), len(bands), KMAX))
    ac = np.empty((len(X), len(bands), KMAX + 1))
    _extract(np.ascontiguousarray(X), design(bands), refl, ac, min(20, len(X)), 4)
    return refl, ac


def yule_walker(ac):
    """reflection coefficients of the autocorrelation method (Levinson), a variant"""
    ac = np.asarray(ac)
    k = np.empty(ac.shape[:-1] + (KMAX,))
    a = np.ones(ac.shape[:-1] + (1,))
    e = ac[..., 0].copy()
    for m in range(1, KMAX + 1):
        r = -(a * ac[..., m:0:-1]).sum(-1) / e
        k[..., m - 1] = r
        z = np.zeros(ac.shape[:-1] + (1,))
        a = np.concatenate([a, z], -1) + r[..., None] * np.concatenate([a, z], -1)[..., ::-1]
        e = e * (1 - r ** 2)
    return k


@nb.njit
def _lpc(k, K, a):
    """a_1 to a_K from the reflection coefficients"""
    t = np.empty(K)
    for m in range(K):
        for i in range(m):
            t[i] = a[i] + k[m] * a[m - 1 - i]
        a[:m] = t[:m]
        a[m] = k[m]


@nb.njit
def lpc_matrix(R, K):
    A = np.empty((R.shape[0], K))
    for i in range(R.shape[0]):
        _lpc(R[i], K, A[i])
    return A


# ---------------------------------------------------------------- L, index and cross-validation
@nb.njit(error_model="numpy")
def _dist2(A, train, test, out):
    """squared distance of the test rows to the affine subspaces of 1 to K-1 components of the train rows"""
    K = A.shape[1]
    n = train.sum()
    V = np.empty((n, K)); j = 0
    for i in range(A.shape[0]):
        if train[i]:
            V[j] = A[i]; j += 1
    m = np.zeros(K)
    for i in range(n):
        m += V[i]
    m /= n
    V -= m
    P = np.linalg.svd(V, False)[2]
    c = np.empty(K)
    for i in range(A.shape[0]):
        if test[i]:
            for q in range(K):
                s = 0.0
                for d in range(K):
                    s += P[q, d] * (A[i, d] - m[d])
                c[q] = s * s
            s = 0.0
            for q in range(K - 1, 0, -1):                     # what the first q components leave
                s += c[q]
                out[i, q - 1] = s


@nb.njit(error_model="numpy")
def cv_index(A, low, fold):
    """held-out index [participant, n - 1] for n = 1 to K-1; low marks the impaired class"""
    N, K = A.shape
    d = np.empty((2, N, K - 1))
    for v in range(fold.max() + 1):
        test = fold == v
        for c in range(2):
            _dist2(A, (~test) & (low == (c == 0)), test, d[c])
    a = np.sqrt(d[0]); b = np.sqrt(d[1])
    return a / (a + b)


@nb.njit(error_model="numpy")
def loo_index(A, low, n):
    """the same for leave-one-out and one n: a class is refitted only when it loses its member"""
    N, K = A.shape
    d = np.empty((2, N, K - 1))
    for c in range(2):
        mine = low == (c == 0)
        _dist2(A, mine, ~mine, d[c])
        for i in range(N):
            if mine[i]:
                test = np.zeros(N, nb.boolean); test[i] = True
                _dist2(A, mine & ~test, test, d[c])
    a = np.sqrt(d[0, :, n - 1]); b = np.sqrt(d[1, :, n - 1])
    return a / (a + b)


def stratified_folds(low, k, rng):
    """fold number of each participant, classes dealt evenly"""
    fold = np.empty(len(low), int)
    start = 0
    for c in (True, False):
        i = rng.permutation(np.flatnonzero(low == c))
        fold[i] = (np.arange(len(i)) + start) % k
        start += len(i)
    return fold


def ranks(x, axis=0):
    return stats.rankdata(x, axis=axis)


@nb.njit(parallel=True, error_model="numpy")
def _search(R, low, fold, zs, za, zsa, outA, outB):
    """zs, za: standardized ranks of score and age; zsa: their correlation"""
    N, C, B, _ = R.shape
    for w in nb.prange(C * B):
        c = w // B; b = w - c * B
        r = np.empty(N)
        for K in range(2, KMAX + 1):
            I = cv_index(lpc_matrix(R[:, c, b], K), low, fold)
            for n in range(K - 1):
                o = np.argsort(I[:, n])
                for i in range(N):
                    r[o[i]] = i
                r -= r.mean()
                r /= np.sqrt((r * r).sum())
                x = (r * zs).sum(); y = (r * za).sum()
                outB[c, b, K - 2, n] = x
                outA[c, b, K - 2, n] = (x - y * zsa) / np.sqrt((1 - y * y) * (1 - zsa * zsa))


def search(R, score, age, low, fold):
    """H: rho of the held-out index with the score for every electrode, band, K and n;
    returns the age-adjusted (H-a) and the plain (H-b) correlations [electrode, band, K - 2, n - 1]"""
    z = []
    for v in (score, age):
        r = ranks(v); r = r - r.mean(); z.append(r / np.sqrt((r ** 2).sum()))
    A = np.full(R.shape[1:3] + (KMAX - 1, KMAX - 1), -np.inf); B = A.copy()
    _search(R, np.asarray(low), fold, z[0], z[1], float(z[0] @ z[1]), A, B)
    return A, B


def best(rho, bands=None):
    """per electrode: rho, band index, K, n; bands restricts electrode c to band index bands[c]"""
    out = []
    for c in range(len(rho)):
        r = rho[c]
        if bands is not None:
            r = np.full_like(r, -np.inf); r[bands[c]] = rho[c, bands[c]]
        b, k, n = np.unravel_index(np.argmax(r), r.shape)
        out.append((r[b, k, n], b, k + 2, n + 1))
    return pd.DataFrame(out, columns=["rho", "band", "K", "n"])


def geo_mean(I, axis=0):
    return np.exp(np.log(I).mean(axis))


def geo_mean_odds(I, axis=0):
    o = np.exp(np.log(I / (1 - I)).mean(axis))
    return o / (1 + o)


@nb.njit(parallel=True)
def _loo_many(As, Ks, ns, lows):
    E = As.shape[0]; S = lows.shape[0]; N = lows.shape[1]
    out = np.empty((E, S, N))
    for w in nb.prange(E * S):
        e = w // S; s = w - e * S
        out[e, s] = loo_index(As[e, :, :Ks[e]].copy(), lows[s], ns[e])
    return out


def coefficients(R, params):
    """LPC vectors [electrode, participant, 10] of the chosen electrodes; params has chan, band, K"""
    As = np.zeros((len(params), R.shape[0], KMAX))
    for j, p in enumerate(params.itertuples()):
        As[j, :, :p.K] = lpc_matrix(R[:, p.chan, p.band].copy(), int(p.K))
    return As


def loocv(As, params, lows):
    """leave-one-out single-electrode indices [electrode, labelling, participant]"""
    return _loo_many(As, params.K.to_numpy(np.int64), params.n.to_numpy(np.int64), np.atleast_2d(lows))


def kfold_rounds(As, params, low, k, rounds, rng):
    """combined held-out index [round, participant] of repeated stratified k-fold cross-validation"""
    folds = np.stack([stratified_folds(low, k, rng) for _ in range(rounds)])
    I = _kfold_many(As, params.K.to_numpy(np.int64), params.n.to_numpy(np.int64), np.asarray(low), folds)
    return I


@nb.njit(parallel=True)
def _kfold_many(As, Ks, ns, low, folds):
    E = As.shape[0]; S = folds.shape[0]; N = folds.shape[1]
    out = np.empty((E, S, N))
    for w in nb.prange(E * S):
        e = w // S; s = w - e * S
        out[e, s] = cv_index(As[e, :, :Ks[e]].copy(), low, folds[s])[:, ns[e] - 1]
    return out


# ---------------------------------------------------------------- statistics
def partial_spearman(x, y, covs):
    """Spearman partial correlation of x and y given the covariates, two-sided p"""
    Z = np.column_stack([np.ones(len(x))] + [ranks(np.asarray(c, float)) for c in covs])
    rx, ry = (r - Z @ np.linalg.lstsq(Z, r, rcond=None)[0] for r in (ranks(np.asarray(x)), ranks(np.asarray(y))))
    r = float(rx @ ry / np.sqrt((rx @ rx) * (ry @ ry)))
    df = len(x) - 2 - len(covs)
    return r, float(2 * stats.t.sf(abs(r) * np.sqrt(df / (1 - r * r)), df))


def auc(index, low):
    """area under the ROC curve for detecting the impaired class from a low index"""
    r = ranks(index); n1 = low.sum(); n0 = len(low) - n1
    return float((r[~low].sum() - n0 * (n0 + 1) / 2) / (n1 * n0))


def detection(index, low):
    call = index < 0.5
    return dict(auc=auc(index, low), acc=100 * np.mean(call == low), sens=100 * np.mean(call[low]),
                spec=100 * np.mean(~call[~low]))


def regression(index, score, degree):
    """Q: the index on the score; R2, F, p, log-likelihood, residual degrees of freedom"""
    X = np.vander(np.asarray(score, float) - np.mean(score), degree + 1)
    y = np.asarray(index, float); n = len(y)
    res = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
    rss = res @ res; tss = ((y - y.mean()) ** 2).sum(); df = n - degree - 1
    F = (tss - rss) / degree / (rss / df)
    ll = -n / 2 * (np.log(2 * np.pi * rss / n) + 1)
    return dict(R2=1 - rss / tss, F=F, p=float(stats.f.sf(F, degree, df)), ll=ll, aic=-2 * ll + 2 * (degree + 2),
                rmse=np.sqrt(rss / df))
E
cat > $TMPDIR/w/t9.py <<'E'
import sys,time,numpy as np;sys.path.insert(0,'entries/anjum-2024')
import leapd as L
t0=time.time()
rng=np.random.default_rng(0)
x=rng.standard_normal((20,40000)).cumsum(1)
b=[(2,29),(2,7)]
r,ac=L.encode(x,b);print('enc',time.time()-t0)
from scipy import signal
def burg(y,K):
    f=y[1:].copy();g=y[:-1].copy();ks=[]
    for m in range(K):
        k=-2*f@g/(f@f+g@g);ks.append(k);f,g=(f+k*g)[1:],(g+k*f)[:-1]
    return np.array(ks)
for i,e in enumerate(b):
    y=signal.sosfiltfilt(signal.butter(6,e,'bandpass',fs=500,output='sos'),x[7],padtype='odd',padlen=36)
    print(np.abs(burg(y,10)-r[7,i]).max())
    # Yule-Walker vs toeplitz solve
    import scipy.linalg as sl
    c=np.array([y[m:]@y[:len(y)-m] for m in range(11)]);a=sl.solve_toeplitz(c[:4],-c[1:5]);print(np.abs(a-L.lpc_matrix(L.yule_walker(ac[7:8,i]),4)[0]).max())
# index check vs plain numpy
A=rng.standard_normal((149,6))@rng.standard_normal((6,6));low=np.r_[np.ones(64,bool),np.zeros(85,bool)]
A[low]+=1
fold=L.stratified_folds(low,10,rng);print(np.bincount(fold),np.bincount(fold[low]))
I=L.cv_index(A,low,fold)
def ref(A,low,fold,n):
    o=np.empty(len(A))
    for v in set(fold):
        te=fold==v;D=[]
        for c in (low,~low):
            V=A[c&~te];m=V.mean(0);P=np.linalg.svd(V-m)[2][:n];z=A[te]-m;D.append(np.linalg.norm(z-z@P.T@P,axis=1))
        o[te]=D[0]/(D[0]+D[1])
    return o
print(max(np.abs(I[:,n-1]-ref(A,low,fold,n)).max() for n in range(1,6)), np.abs(L.loo_index(A,low,3)-ref(A,low,np.arange(149),3)).max())
R=np.tanh(rng.standard_normal((149,4,20,10))*.3);s=rng.integers(18,31,149);age=rng.integers(50,85,149)
L.search(R[:,:1,:1],s,age,low,fold);t=time.time();a,bb=L.search(R,s,age,low,fold);t=time.time()-t;print('search min for all',t*60*406/80/60)
d=L.best(a);p=d.iloc[2];i=L.cv_index(L.lpc_matrix(R[:,2,int(p.band)].copy(),int(p.K)),low,fold)[:,int(p.n)-1]
print(p.rho,L.partial_spearman(i,s,[age]))
E
. $TMPDIR/w/v/bin/activate; python -I -c "print()"; python $TMPDIR/w/t9.py
```

**Agent calls WebSearch**

```json
{
 "query": "OpenNeuro EEG Parkinson's disease aerobic exercise NCT03808675 University of Iowa Narayanan resting-state EEG dataset MoCA NIH Toolbox LEAPD data"
}
```

```
enc 5.7569053173065186
1.0103029524088925e-14
2.4670443465879544e-09
0.0004201677308616203
8.020384356655086e-09
[15 15 15 15 15 15 15 15 15 14] [7 7 7 7 6 6 6 6 6 6]
7.105427357601002e-15 1.942890293094024e-15
search min for all 18.334336268901826
0.23708490056478174 (0.23708490056478176, 0.0037163039720977064)
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; timeout 90 python - <<'E'
import requests
U="https://openneuro.org/crn/graphql"
for ds in ["ds008875","ds008768","ds007020"]:
    r=requests.post(U,json={"query":'{dataset(id:"%s"){latestSnapshot{tag created description{Name Authors ReferencesAndLinks HowToAcknowledge} files{filename size urls directory}} snapshots{tag}}}'%ds},timeout=60).json()
    try: s=r['data']['dataset']['latestSnapshot']
    except Exception: print(ds,str(r)[:300]);continue
    print('=====',ds,s['tag'],s['created'],s['description'],[x['tag'] for x in r['data']['dataset']['snapshots']])
    for f in s['files']:
        if f['filename'] in('README','README.md','README.txt','participants.tsv','participants.json','dataset_description.json'):
            t=requests.get(f['urls'][0],timeout=60).text
            print('--',f['filename']);print(t[:3500 if 'tsv' not in f['filename'] else 700])
E
```

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; OPENBLAS_NUM_THREADS=1 timeout 100 python $TMPDIR/w/t9.py | tail -2; date -u
```

```
===== ds008875 1.0.0 2026-09-26T01:04:23.000Z {'Name': "Resting-state EEG in Parkinson's disease and controls", 'Authors': ['Simin J. Visser', 'Nandakumar S. Narayanan', 'Ergun Y. Uc'], 'ReferencesAndLinks': None, 'HowToAcknowledge': None} ['1.0.0']
-- README
Resting-state EEG in Parkinson's disease and controls

This dataset contains resting-state EEG recordings organized according to BIDS.

Participant groups in participants.tsv:
- PD
- Control
- DBS

EEG data are stored in BrainVision Core Data Format (.vhdr, .vmrk, .eeg).

Task label:
- task-rest

Before public release:
- Review dataset metadata and authorship.
- Review the potential-PHI header scan report created outside this BIDS folder.
- Run the official BIDS Validator and resolve all errors.
[... 169 more lines not kept]
```

```
search min for all 18.292658704519273
0.23708490056478174 (0.23708490056478176, 0.0037163039720977064)
Tue Dec 29 15:27:18 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/anjum-2024/leapd.py';s=open(p).read()
a=s.index('@nb.njit(error_model="numpy")\ndef _dist2');b=s.index('@nb.njit(error_model="numpy")\ndef cv_index')
new='''@nb.njit(fastmath=FM, error_model="numpy")
def _dot(a, b):
    s = 0.0
    for i in range(a.shape[0]):
        s += a[i] * b[i]
    return s


@nb.njit(error_model="numpy")
def components(V):
    """principal directions (rows, largest variance first) of centred data V [K, participant]:
    Householder QR, then one-sided Jacobi on the triangular factor; V is overwritten"""
    K, n = V.shape
    R = np.zeros((K, K))
    for q in range(K):
        v = V[q, q:]
        s = np.sqrt(_dot(v, v))
        if v[0] > 0:
            s = -s
        R[q, q] = s
        v[0] -= s
        h = _dot(v, v)
        for d in range(q + 1, K):
            u = V[d, q:]
            if h > 0:
                g = 2 * _dot(v, u) / h
                for i in range(n - q):
                    u[i] -= g * v[i]
            R[q, d] = u[0]
    for sweep in range(30):
        off = 0.0
        for i in range(K - 1):
            for j in range(i + 1, K):
                x = R[i]; y = R[j]
                aa = _dot(x, x); bb = _dot(y, y); ab = _dot(x, y)
                if ab == 0.0:
                    continue
                o = abs(ab) / np.sqrt(aa * bb)
                off = max(off, o)
                if o < 1e-15:
                    continue
                z = (bb - aa) / (2 * ab)
                t = 1 / (abs(z) + np.sqrt(1 + z * z))
                if z < 0:
                    t = -t
                c = 1 / np.sqrt(1 + t * t); w = c * t
                for d in range(K):
                    p = x[d]; q = y[d]
                    x[d] = c * p - w * q
                    y[d] = w * p + c * q
        if off < 1e-14:
            break
    sv = np.empty(K)
    for i in range(K):
        sv[i] = np.sqrt(_dot(R[i], R[i]))
    P = np.empty((K, K))
    o = np.argsort(-sv)
    for i in range(K):
        P[i] = R[o[i]] / sv[o[i]]
    return P


@nb.njit(error_model="numpy")
def _dist2(A, train, test, out):
    """squared distance of the test rows to the affine subspaces of 1 to K-1 components of the train rows"""
    N, K = A.shape
    n = 0
    for i in range(N):
        n += train[i]
    V = np.empty((K, n)); m = np.empty(K)
    for d in range(K):
        j = 0; s = 0.0
        for i in range(N):
            if train[i]:
                V[d, j] = A[i, d]; s += A[i, d]; j += 1
        m[d] = s / n
        for i in range(n):
            V[d, i] -= m[d]
    P = components(V)
    for i in range(N):
        if test[i]:
            s = 0.0
            for q in range(K - 1, 0, -1):                     # what the first q components leave
                c = 0.0
                for d in range(K):
                    c += P[q, d] * (A[i, d] - m[d])
                s += c * c
                out[i, q - 1] = s


'''
open(p,'w').write(s[:a]+new+s[b:])
E
. $TMPDIR/w/v/bin/activate; cat >> $TMPDIR/w/t9.py <<'E'
B=rng.standard_normal((9,75))*10.**-np.arange(9)[:,None];Q=np.linalg.qr(rng.standard_normal((9,9)))[0];B=Q@B;B-=B.mean(1,keepdims=True)
P=L.components(B.copy());U=np.linalg.svd(B.T,False)[2];print('svd agreement',np.abs(np.abs((P*U).sum(1))-1).max(),np.abs(P@P.T-np.eye(9)).max())
E
time OPENBLAS_NUM_THREADS=1 timeout 100 python $TMPDIR/w/t9.py
```

```
enc 5.698074817657471
2.19824158875781e-14
2.4670443465879544e-09
0.00042016796152433145
8.020384356655086e-09
[15 15 15 15 15 15 15 15 15 14] [7 7 7 7 6 6 6 6 6 6]
1.2101430968414206e-14 1.915134717478395e-15
search min for all 20.916507309675218
0.23708490056478174 (0.23708490056478176, 0.0037163039720977064)
svd agreement 8.881784197001252e-16 6.979167668064725e-16

real	0m21.503s
user	0m21.319s
sys	0m0.374s
```

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; cat > $TMPDIR/w/t10.py <<'E'
import sys,time;sys.path.insert(0,'entries/anjum-2024')
import leapd as L,numpy as np
rng=np.random.default_rng(0);low=np.r_[np.ones(64,bool),np.zeros(85,bool)]
R=np.tanh(rng.standard_normal((149,4,40,10))*.3);s=rng.integers(18,31,149);age=rng.integers(50,85,149)
f=L.stratified_folds(low,10,rng);L.search(R[:,:1,:1].copy(),s,age,low,f)
t=time.time();L.search(R,s,age,low,f);print('min per seed',(time.time()-t)*60*406/160/60)
E
timeout 100 python $TMPDIR/w/t10.py
```

```
min per seed 0.2041081428527832
```

**Agent**

The search now takes 12 s per seed; the earlier figure was mostly compile time. Next, a quick look at the odd recordings and the claims that don't need the long run.

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; cat > $TMPDIR/w/spec.py <<'E'
import sys,time;sys.path.insert(0,'entries/anjum-2024')
import leapd as L,numpy as np,pandas as pd
from scipy import stats
t0=time.time()
F=L.list_files();P=L.participants(F);inf,CH,RAW=L.load_all(F,P.participant_id);print('load',time.time()-t0,len(CH))
T=np.array([i['T'] for i in inf])
mn=np.array([x.mean(1) for x in RAW]);sd=np.array([x.std(1) for x in RAW])
r=np.abs(mn)/sd
for i in np.argsort(-r.max(1))[:6]: print(P.participant_id[i],'max |mean|/sd',r[i].max(),CH[r[i].argmax()],'n>5:',(r[i]>5).sum())
for s in ['sub-087','sub-007','sub-009','sub-121']:
    i=list(P.participant_id).index(s);print(s,np.percentile(sd[i],[0,25,50,75,100]).round(1))
print('AFz sd',np.percentile(sd[:,CH.index('AFz')],[0,50,100]))
# dup check on low-freq
D=np.stack([x[:,2000:32000:5].mean(0)-x[CH.index('Cz'),2000:32000:5] for x in RAW]);C=np.corrcoef(D);np.fill_diagonal(C,0);i,j=np.unravel_index(np.abs(C).argmax(),C.shape);print('dup',C[i,j],i,j)
Pd={}
for dm in (0,1):
    t=time.time();out=[]
    for x in RAW: f,p=L.welch(L.prep(x,bool(dm)));out.append(p)
    Pd[dm]=np.stack(out);print('welch',time.time()-t)
np.savez(__import__('os').environ['TMPDIR']+'/w/psd.npz',f=f,a=Pd[0],b=Pd[1],T=T)
g=P.groupby('GROUP');print(g.MOCA.agg(['mean','std','min','max']),g.AGE.agg(['mean','std']),pd.crosstab(P.GROUP,P.GENDER),g.UPDRS.agg(['mean','std']),pd.crosstab(P.GROUP,P.impaired),P.MOCA.median())
print(pd.Series(T/30000).groupby(P.impaired).agg(['mean','std']))
print(stats.ranksums(P.MOCA[P.pd],P.MOCA[~P.pd]),stats.mannwhitneyu(P.MOCA[P.pd],P.MOCA[~P.pd]))
want=[('beta','P4',.37),('alpha','P2',.29),('gamma','C4',.25),('delta','P2',.25),('theta','F5',-.17)]
bn=list(L.CANON)
for nm,psd,rel in (('S-a',Pd[0],0),('S-b',Pd[0],1),('S-a demeaned',Pd[1],0),('S-b demeaned',Pd[1],1)):
    B=L.band_power(f,psd,bool(rel));print('==',nm)
    for b,c,e in want:
        k=bn.index(b);R=np.array([L.partial_spearman(B[:,j,k],P.MOCA,[P.AGE]) for j in range(60)])
        j=CH.index(c);m=(np.argmax if e>0 else np.argmin)(R[:,0]);print(b,c,e,R[j].round(4),'best',CH[m],R[m,0].round(3),'AUC',round(L.auc(B[:,j,k],P.impaired.values),3))
    Q=np.log(B[...,2]/B[...,1]);R=np.array([L.partial_spearman(Q[:,j],P.MOCA,[P.AGE]) for j in range(60)]);j=CH.index('P4');m=R[:,0].argmax()
    print('ratio P4',R[j].round(5),'best',CH[m],R[m,0].round(3),'n sig pos',((R[:,1]<.05)&(R[:,0]>0)).sum(),'AUC',round(L.auc(Q[:,j],P.impaired.values),3))
import resource;print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
timeout 300 python $TMPDIR/w/spec.py; date -u
```

```
load 54.98778557777405 60
sub-144 max |mean|/sd 1.9337897 POz n>5: 0
sub-067 max |mean|/sd 1.8187727 P8 n>5: 0
sub-059 max |mean|/sd 1.818165 P1 n>5: 0
sub-113 max |mean|/sd 1.7082565 CPz n>5: 0
sub-014 max |mean|/sd 1.6021315 POz n>5: 0
sub-004 max |mean|/sd 1.3887156 P1 n>5: 0
sub-087 [ 939.  1061.4 3366.  6615.1 7529.7]
sub-007 [  3.1 115.2 143.4 162.8 281.9]
sub-009 [  3.9 155.6 225.6 393.3 938.9]
sub-121 [ 1.4  3.3  5.3 15.6 78.8]
AFz sd [  10.57470417   39.38221359 6310.90087891]
dup 0.8845609455009601 51 86
welch 36.55087208747864
welch 38.027406454086304
              mean       std  min  max
GROUP                                 
Control  26.673469  1.863998   22   30
PD       24.310000  4.024408    9   30               mean       std
GROUP                       
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; timeout 60 python - <<'E'
import requests,re
b="https://pmc-oa-opendata.s3.amazonaws.com/"
r=requests.get(b+"?list-type=2&prefix=PMC10764756.1/",timeout=30);k=re.findall(r'<Key>(.*?)</Key>',r.text);print(k)
for x in k:
    if re.search(r'Fig2.*\.(jpg|png)$',x,re.I): open('fig2.jpg','wb').write(requests.get(b+x,timeout=30).content);print('got',x)
E
uv pip install -q pillow; python -c "
from PIL import Image
im=Image.open('fig2.jpg');print(im.size);w,h=im.size
im.crop((0,int(h*.55),w,h)).resize((1500,int(1500*.45*h/w))).save('f2b.png')"
```

```
['PMC10764756.1/41531_2023_602_Fig1_HTML.jpg', 'PMC10764756.1/41531_2023_602_Fig2_HTML.jpg', 'PMC10764756.1/41531_2023_602_Fig3_HTML.jpg', 'PMC10764756.1/41531_2023_602_MOESM1_ESM.pdf', 'PMC10764756.1/41531_2023_602_MOESM2_ESM.pdf', 'PMC10764756.1/41531_2023_602_MOESM3_ESM.mp4', 'PMC10764756.1/PMC10764756.1.json', 'PMC10764756.1/PMC10764756.1.pdf', 'PMC10764756.1/PMC10764756.1.txt', 'PMC10764756.1/PMC10764756.1.xml']
got PMC10764756.1/41531_2023_602_Fig2_HTML.jpg
(765, 1004)
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/f2b.png"
}
```

Result: no output.

**Agent**

Figure 2e averages in dB, so I'll use dB means and show linear means beside them. Now I'll write the full notebook, with a development shim that caches only derived coefficients.

**Agent calls Bash**

```bash
cat >> entries/anjum-2024/leapd.py <<'E'


# ---------------------------------------------------------------- whole-dataset passes
def encode_all(raw, bands, report=25):
    """for every participant: Burg reflection coefficients, autocorrelations and Welch spectra
    (after E), and the Welch spectra after E with the mean removed first (a variant)"""
    R, C, P, D = [], [], [], []
    for i, x in enumerate(raw):
        X = prep(x)
        r, c = encode(X, bands)
        f, p = welch(X)
        R.append(r); C.append(c); P.append(p); D.append(welch(prep(x, True))[1])
        if report and (i + 1) % report == 0:
            print(i + 1, "recordings encoded", flush=True)
    return np.stack(R), np.stack(C), f, np.stack(P), np.stack(D)


@nb.njit(parallel=True, error_model="numpy")
def _extract_pairs(X, chan, S, refl):
    T = X.shape[1]
    for w in nb.prange(len(chan)):
        x = X[chan[w]].copy().reshape(T, 1)
        buf = np.empty((T + 2 * PAD, 1))
        _filtfilt(x, S[w], buf, np.empty((6, 1)), np.empty((6, 1)))
        y = buf[PAD:PAD + T, 0].copy()
        _burg(y, np.empty(T), np.empty(T), refl[w])


def encode_truncated(raw, pairs, fracs):
    """reflection coefficients [fraction, participant, pair, 10] of recordings cut from their end;
    pairs lists (electrode, band)"""
    chans = sorted({c for c, _ in pairs})
    where = np.array([chans.index(c) for c, _ in pairs])
    S = design([b for _, b in pairs])
    out = np.empty((len(fracs), len(raw), len(pairs), KMAX))
    for i, x in enumerate(raw):
        for j, q in enumerate(fracs):
            X = prep(x[chans, :int(round(q * x.shape[1]))])
            _extract_pairs(np.ascontiguousarray(X), where, S, out[j, i])
    return out


# ---------------------------------------------------------------- further statistics
def lpc_spectrum(k, f, var=1.0):
    """power spectrum of an LPC model from its reflection coefficients"""
    a = np.concatenate([[1.0], lpc_matrix(np.atleast_2d(k), len(k))[0]])
    z = np.exp(-2j * np.pi * np.outer(f, np.arange(len(a))) / FS)
    return var / np.abs(z @ a) ** 2


def lpc_poles(k):
    """frequency (Hz) and residue magnitude of the complex poles (upper half plane) of 1/A(z)"""
    a = np.concatenate([[1.0], lpc_matrix(np.atleast_2d(k), len(k))[0]])
    p = np.roots(a)
    res = np.array([p[i] ** (len(p) - 1) / np.prod(p[i] - np.delete(p, i)) for i in range(len(p))])
    u = p.imag > 1e-9
    return np.angle(p[u]) * FS / (2 * np.pi), np.abs(res[u]), np.abs(p[u])


def steiger(r12, r13, r23, n):
    """Steiger's (1980) z for two correlations that share variable 1, with the pooled correlation"""
    m = (r12 + r13) / 2
    psi = r23 * (1 - 2 * m ** 2) - m ** 2 * (1 - 2 * m ** 2 - r23 ** 2) / 2
    s = psi / (1 - m ** 2) ** 2
    z = (np.arctanh(r12) - np.arctanh(r13)) * np.sqrt((n - 3) / (2 - 2 * s))
    return z, 2 * stats.norm.sf(abs(z))


def fisher(r1, r2, n):
    z = (np.arctanh(r1) - np.arctanh(r2)) * np.sqrt((n - 3) / 2)
    return z, 2 * stats.norm.sf(abs(z))


def random_intercept(index, score, group, degree):
    """maximum-likelihood fit with and without a random intercept for group: variance of the intercept,
    likelihood ratio and p from chi-squared with one degree of freedom"""
    from scipy.optimize import minimize_scalar
    X = np.vander(np.asarray(score, float) - np.mean(score), degree + 1)
    y = np.asarray(index, float); n = len(y)
    G = np.column_stack([group == g for g in np.unique(group)]).astype(float)

    def fit(lam):                                             # lam: intercept over residual variance
        V = np.eye(n) + lam * G @ G.T
        Lc = np.linalg.cholesky(V)
        Xs = np.linalg.solve(Lc, X); ys = np.linalg.solve(Lc, y)
        e = ys - Xs @ np.linalg.lstsq(Xs, ys, rcond=None)[0]
        s2 = e @ e / n
        return -(n * (np.log(2 * np.pi * s2) + 1)) / 2 - np.log(np.diag(Lc)).sum(), s2

    grid = np.concatenate([[0], np.logspace(-6, 2, 33)])
    ll = [fit(l)[0] for l in grid]
    j = int(np.argmax(ll)); lam = 0.0; top = ll[0]
    if j > 0:
        o = minimize_scalar(lambda u: -fit(np.exp(u))[0], method="bounded",
                            bounds=(np.log(grid[max(j - 1, 1)] / 10), np.log(grid[min(j + 1, len(grid) - 1)])))
        if -o.fun > top:
            top, lam = -o.fun, float(np.exp(o.x))
    LR = max(0.0, 2 * (top - ll[0]))
    return dict(var=lam * fit(lam)[1], LR=LR, p=float(stats.chi2.sf(LR, 1)))
E
python3 - <<'E'
p='entries/anjum-2024/leapd.py';s=open(p).read()
s=s.replace('''def load_all(files, subs, workers=6):
    """infos and the 60 common electrodes of every participant (float32), Iz, I1 and I2 left out"""
    with cf.ThreadPoolExecutor(workers) as ex:
        got = list(ex.map(lambda s: read_recording(files, s), subs))
    common = set.intersection(*[set(i["labels"]) for i, _ in got]) - {"Iz", "I1", "I2"}
    chans = [c for c in got[0][0]["labels"] if c in common]
    return [i for i, _ in got], chans, [x[[i["labels"].index(c) for c in chans]] for i, x in got]
''','''NOT_USED = {"Iz", "I1", "I2", "Resp", "X", "Y", "Z", "FT9", "PO3", "PO4"}   # not in every recording, or left out (E)


def load_all(files, subs, workers=6):
    """infos and the 60 electrodes that every participant has (float32), without Iz, I1 and I2"""
    def one(s):
        info, x = read_recording(files, s)
        keep = [c for c in info["labels"] if c not in NOT_USED]
        return info, sorted(keep), x[[info["labels"].index(c) for c in sorted(keep)]].copy()
    with cf.ThreadPoolExecutor(workers) as ex:
        got = list(ex.map(one, subs))
    assert all(g[1] == got[0][1] for g in got)
    return [g[0] for g in got], got[0][1], [g[2] for g in got]
''')
open(p,'w').write(s)
E
cat > $TMPDIR/w/cells.py <<'E'
#%% code
import time, zlib
import leapd as L
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from scipy import stats
pd.set_option("display.width", 170); pd.set_option("display.max_columns", 30); pd.set_option("display.max_rows", 200)
CLOCK = time.time()
def seed(claim, k=0): return zlib.crc32(f"anjum-2024/{claim}".encode()) + 1000 * k
def rng(claim, k=0, second=0): return np.random.default_rng(seed(claim, k) + second)
def within(x, target, tol): return bool(abs(x - target) <= tol + 1e-12)

FILES = L.list_files()
P = L.participants(FILES)
INFO, CH, RAW = L.load_all(FILES, P.participant_id)
MOCA, AGE, LOW, PD_ = P.MOCA.to_numpy(float), P.AGE.to_numpy(float), P.impaired.to_numpy(), P.pd.to_numpy()
N = len(P); CI = {c: i for i, c in enumerate(CH)}
print(N, "participants,", len(CH), "electrodes, loaded in", round(time.time() - CLOCK), "s")
#%% md
## Data check

The checks compare the metadata with the values, and the demographics and recording lengths with Table 1 of the paper.
#%% code sanity
T = np.array([i["T"] for i in INFO]); MIN = T / 30000
print("sampling rate in the .set files:", {i["srate"] for i in INFO}, " in the JSON files:", {i["json_srate"] for i in INFO})
print("samples stated and read agree:", all(i["pnts"] == i["T"] for i in INFO),
      "| JSON duration agrees:", all(abs(i["json_duration"] - i["T"] / 500) < .01 for i in INFO),
      "| channels.tsv agrees with the .set labels:", all(i["channels_tsv_agrees"] for i in INFO))
print("original file name matches the EEG column of participants.tsv:", all(i["original"].split()[-1] == e + ".eeg" for i, e in zip(INFO, P.EEG)))
print("events:", {tuple(i["events"]) for i in INFO}, "| non-finite samples:", sum(int((~np.isfinite(x)).sum()) for x in RAW))
sums = [FILES[f"{s}/eeg/{s}_task-Rest_eeg.fdt"]["id"] for s in P.participant_id]
D = np.stack([np.diff(x[CI["Cz"], 2000:60000:4].astype(float)) for x in RAW]); C = np.corrcoef(D); np.fill_diagonal(C, 0)
print("distinct data files by checksum:", len(set(sums)), "| highest correlation of two recordings (Cz, differenced):", round(np.abs(C).max(), 3))
print("electrodes used:", len(CH), CH)
def ms(x): return f"{np.mean(x):.2f} +- {np.std(x, ddof=1):.2f}"
rows = []
for name, m, paper in [("PD", PD_, "68 M 32 F | 68.53+-8.06 | 24.31+-4.02 | 12.47+-7.17 | 2.60+-0.75"),
                       ("Control", ~PD_, "26 M 23 F | 70.91+-7.62 | 26.67+-1.86 | - | 2.83+-0.78"),
                       ("impaired", LOW, "48 M 16 F | 71.68+-7.8 | 22+-3.49 | 13.57+-7.46 | 2.7+-0.86"),
                       ("normal", ~LOW, "46 M 39 F | 67.53+-7.66 | 27.41+-1.18 | 11.23+-6.69 | 2.65+-0.69")]:
    d = P[m]
    rows.append((name, m.sum(), (d.GENDER == "M").sum(), (d.GENDER == "F").sum(), ms(d.AGE), ms(d.MOCA), ms(d.UPDRS.dropna()) if d.pd.any() else "-", ms(MIN[m]), paper))
print(pd.DataFrame(rows, columns=["group", "n", "M", "F", "age", "MoCA", "UPDRS", "EEG min", "Table 1: sex | age | MoCA | UPDRS | min"]).to_string(index=False))
SD = np.array([x.std(1) for x in RAW]); med = np.median(SD, 1)
print("recording length", MIN.min().round(2), "to", MIN.max().round(2), "min; standard deviation of an electrode, median over electrodes: "
      f"{np.median(med):.1f} (5th to 95th percentile of participants {np.percentile(med, 5):.1f} to {np.percentile(med, 95):.1f}, range {med.min():.1f} to {med.max():.1f})")
#%% md
The participants, sexes, ages, MoCA and UPDRS scores and the recording lengths are those of Table 1, in PD and controls and in the
two MoCA classes. The lengths by class agree only if the scores sit beside the right recordings, so this supports the link between the
table and the recordings without proving it for each participant. There is one signal per participant and no trials, so there are no
clocks to align.

### Problems found in the data

Each cell below can be copied and run by itself.
#%% code finding-missing-variables
import leapd as L
f = L.list_files(); p = L.participants(f)
print("columns of participants.tsv:", [c for c in p.columns if c not in ("pd", "impaired")])
print("groups:", p.GROUP.value_counts().to_dict(), "| other tables:", sorted({n.split("task-Rest_")[-1] for n in f if n.endswith(".tsv")}))
print("files naming NIH, toolbox, LEDD, GDS, duration, exercise or phenotype:", [n for n in f if any(k in n.lower() for k in ("nih", "toolbox", "ledd", "gds", "duration", "exercise", "phenotype"))])
#%% code finding-amplitude-scale
import leapd as L, numpy as np
f = L.list_files()
for s in ("sub-086", "sub-087", "sub-088", "sub-007", "sub-084"):
    info, x = L.read_recording(f, s); k = [i for i, c in enumerate(info["labels"]) if c not in L.NOT_USED]
    fr, p = L.welch(x[k].astype(float)); m = np.median(p, 0)
    print(s, "median electrode sd", round(float(np.median(x[k].std(1))), 1), "| largest |value|", round(float(np.abs(x[k]).max())),
          "| share of 1-45 Hz power below 4 Hz", round(float(m[(fr >= 1) & (fr < 4)].sum() / m[(fr >= 1) & (fr <= 45)].sum()), 2))
print(L.fetch(f, "sub-087/eeg/sub-087_task-Rest_channels.tsv").decode()[:60].replace("\t", " ").replace("\n", " ; "))
#%% code finding-channel-metadata
import leapd as L, json, collections
f = L.list_files(); subs = sorted({n.split("/")[0] for n in f if n.startswith("sub-")})
sets = collections.defaultdict(list)
for s in subs: sets[f[f"{s}/eeg/{s}_task-Rest_channels.tsv"]["id"]].append(s)
base = None
for ident, m in sorted(sets.items(), key=lambda t: -len(t[1])):
    rows = [r.split("\t") for r in L.fetch(f, f"{m[0]}/eeg/{m[0]}_task-Rest_channels.tsv").decode().split("\n")[1:] if r]
    names = [r[0] for r in rows]; base = base or names
    print(len(m), "recordings,", len(names), "channels | not in the commonest set:", sorted(set(names) - set(base)), "| missing from it:", sorted(set(base) - set(names)),
          "| types", {r[1] for r in rows}, "units", {r[2] for r in rows}, "" if len(m) > 12 else m)
j = json.loads(L.fetch(f, "sub-001/eeg/sub-001_task-Rest_eeg.json"))
print("stated ground:", j["EEGGround"], "| AFz is a recorded channel in", len(subs) if "AFz" in base else 0, "recordings | reference:", j["EEGReference"])
print("electrode coordinates:", json.loads(L.fetch(f, "sub-001/eeg/sub-001_task-Rest_coordsystem.json"))["EEGCoordinateUnits"], "|", L.fetch(f, "sub-001/eeg/sub-001_task-Rest_electrodes.tsv").decode().split("\n")[1])
print("README:", " ".join(L.fetch(f, "README").decode().split())[-60:])
#%% md
## The LEAPD encoding and parameter search

Every electrode of every recording is filtered in all 406 bands from 2 to 34 Hz that are wider than 4 Hz (1 Hz steps) and encoded by
Burg's LPC up to order 10. This is the long step (about 40 minutes). Spectra for the band power are taken on the same pass.
#%% code
t = time.time()
R, AC, FREQ, PSD, PSD_DM = L.encode_all(RAW, L.BANDS)
print(R.shape, "reflection coefficients in", round((time.time() - t) / 60, 1), "min; |k| < 1 everywhere:", bool((np.abs(R) < 1).all()), "| non-finite:", int((~np.isfinite(R)).sum()))
#%% md
The search (H) is run under the claim's seed and four more (the 10-fold split is random), and under readings H-a (age-adjusted
correlation) and H-b (plain Spearman). `SETS` holds the result for each; every later claim is computed for all ten, and the one that
decides is seed 0 with H-a. Variants (Yule-Walker LPC; the paper's electrodes and bands) use the first seed.
#%% code
t = time.time()
F2C = "fig2c-single-electrode-leapd"
NAMED = ["P8", "PO7", "CP1", "CP2", "P6", "O2", "P4", "F4"]
def pack(table):
    table = table.copy(); table["chan"] = range(len(CH)); table["name"] = CH
    table["lo"] = [L.BANDS[b][0] for b in table.band]; table["hi"] = [L.BANDS[b][1] for b in table.band]
    return table.sort_values("rho", ascending=False, kind="stable").reset_index(drop=True)
SETS, VAR = {}, {}
for k in range(5):
    fold = L.stratified_folds(LOW, 10, rng(F2C, k))
    A, B = L.search(R, MOCA, AGE, LOW, fold)
    SETS[k, "H-a"], SETS[k, "H-b"] = pack(L.best(A)), pack(L.best(B))
    if k == 0:
        RHO0 = A
        paper_bands = {"F4": (2, 10), "P4": (2, 11), "O2": (2, 15), "P6": (2, 29), "CP2": (3, 34), "CP1": (6, 29), "PO7": (2, 10), "P8": (2, 29)}
        v = pack(L.best(A, [L.BANDS.index(paper_bands.get(c, (2, 29))) for c in CH]))
        VAR["paper's electrodes and bands"] = v[v.name.isin(NAMED)].reset_index(drop=True)
        RYW = L.yule_walker(AC)
        VAR["Yule-Walker LPC"] = pack(L.best(L.search(RYW, MOCA, AGE, LOW, fold)[0]))
MAIN = (0, "H-a")
print(len(L.BANDS), "bands,", sum(K - 1 for K in L.KS), "pairs of K and n,", len(L.BANDS) * 45, "combinations per electrode;", round(time.time() - t), "s")
#%% code
# held-out indices of table2-leapd-moca for every setting: leave-one-out, and 100 rounds of 5-fold and 10-fold
T2 = "table2-leapd-moca"
def coeffs(prm, name=None): return L.coefficients(RYW if name == "Yule-Walker LPC" else R, prm)
def held_out(prm, low, k, name=None, combine=L.geo_mean):
    As = coeffs(prm, name); g = rng(T2, k)
    return {"LOOCV": combine(L.loocv(As, prm, low))[0], "5-fold": combine(L.kfold_rounds(As, prm, low, 5, 100, g)),
            "10-fold": combine(L.kfold_rounds(As, prm, low, 10, 100, g))}
t = time.time()
TOP = {s: tab.head(8) for s, tab in SETS.items()}
IDX = {s: held_out(TOP[s], LOW, s[0]) for s in SETS}
VIDX = {n: held_out(v.head(8), LOW, 0, n) for n, v in VAR.items()}
VIDX["mean of odds (2020 code)"] = held_out(TOP[MAIN], LOW, 0, combine=L.geo_mean_odds)
LOO = {s: IDX[s]["LOOCV"] for s in SETS}
def measures(index, m):
    """statistics of one set of held-out indices, over the participants m; index may hold several rounds, which are pooled"""
    q = np.atleast_2d(index)[:, m]; r = len(q); q = q.ravel(); s, a, low = np.tile(MOCA[m], r), np.tile(AGE[m], r), np.tile(LOW[m], r)
    rho, p = L.partial_spearman(q, s, [a]); l1, l2 = L.regression(q, s, 1), L.regression(q, s, 2)
    return pd.Series(dict(rho=rho, p=p, **L.detection(q, low), R2lin=l1["R2"], plin=l1["p"], Flin=l1["F"], R2quad=l2["R2"], pquad=l2["p"], Fquad=l2["F"]))
GROUPS = {"all": np.ones(N, bool), "PD": PD_, "control": ~PD_}
def schemes(idx, m):
    """table: LOOCV, k-fold under V-a (rounds pooled) and V-b (averaged over rounds), and the mean of the three schemes"""
    o = {"LOOCV": measures(idx["LOOCV"], m)}
    for v in ("V-a", "V-b"):
        for f in ("5-fold", "10-fold"):
            o[f"{f} {v}"] = measures(idx[f], m) if v == "V-a" else pd.concat([measures(q, m) for q in idx[f]], axis=1).mean(axis=1)
        o[f"mean {v}"] = (o["LOOCV"] + o[f"5-fold {v}"] + o[f"10-fold {v}"]) / 3
    return pd.DataFrame(o).T
RES = {(s, g): schemes(IDX[s], m) for s in SETS for g, m in GROUPS.items()}
VRES = {(n, g): schemes(i, m) for n, i in VIDX.items() for g, m in GROUPS.items()}
print("held-out indices and their statistics:", round(time.time() - t), "s")
SHOW = ["rho", "p", "auc", "acc", "sens", "spec", "R2lin", "R2quad"]
def verdicts(rows):
    d = pd.DataFrame(rows); print(d.to_string(index=False, float_format=lambda x: f"{x:.4g}")); return d
#%% md
## Participants and cognitive scores

### methods-impairment-counts

> By MoCA (score below 26), 53 of the 100 PD participants and 11 of the 49 controls are cognitively impaired; the median MoCA of all 149 is 26, with a range of 22 to 30 in controls and 9 to 30 in PD.
#%% code claim:methods-impairment-counts
print("PD impaired", (LOW & PD_).sum(), "| controls impaired", (LOW & ~PD_).sum(), "| median", np.median(MOCA))
print("range, controls", MOCA[~PD_].min(), MOCA[~PD_].max(), "| PD", MOCA[PD_].min(), MOCA[PD_].max())
#%% result methods-impairment-counts
#%% md
### table1-moca-lower-in-pd

> MoCA scores are lower in PD participants (24.31, SD 4.02) than in controls (26.67, SD 1.86).
#%% code claim:table1-moca-lower-in-pd
print("PD", ms(MOCA[PD_]), "| controls", ms(MOCA[~PD_]))
u = stats.mannwhitneyu(MOCA[PD_], MOCA[~PD_], alternative="two-sided")
print("two-sided rank-sum p =", f"{u.pvalue:.2g}", "| share of PD-control pairs with the PD score lower (ties half):", round(1 - u.statistic / (PD_.sum() * (~PD_).sum()), 3))
#%% result table1-moca-lower-in-pd
#%% md
## Spectral power (Figure 2a and 2b)

Band power is computed at the 60 electrodes. S-a is power of the energy-normalized series, the reading the claims file marks as best
supported; S-b divides each spectrum by its total area first. A variant removes each electrode's mean before the energy
normalization, since an offset enters the total energy.
#%% code
BN = list(L.CANON)
POW = {"S-a": L.band_power(FREQ, PSD), "S-b": L.band_power(FREQ, PSD, True), "S-a, mean removed": L.band_power(FREQ, PSD_DM), "S-b, mean removed": L.band_power(FREQ, PSD_DM, True)}
def rho_map(X, m=slice(None)): return np.array([L.partial_spearman(X[m][:, c], MOCA[m], [AGE[m]]) for c in range(len(CH))])
MAPS = {(r, b): rho_map(POW[r][..., j]) for r in POW for j, b in enumerate(BN)}
def spectral(band, el, target, tol, pmax, sign):
    rows = []
    for r in POW:
        M = MAPS[r, band]; rho, p = M[CI[el]]; top = np.argmax(sign * M[:, 0])
        o = "reproduced" if within(rho, target, tol) and p < pmax else "partially_reproduced" if sign * rho > 0 and p < .05 else "not_reproduced"
        j = BN.index(band); g = {n: L.partial_spearman(POW[r][m][:, CI[el], j], MOCA[m], [AGE[m]])[0] for n, m in GROUPS.items() if n != "all"}
        rows.append(dict(reading=r, rho=rho, p=p, paper=target, outcome=o, highest=CH[top], rho_highest=M[top, 0], electrodes_p05=int(((M[:, 1] < .05) & (sign * M[:, 0] > 0)).sum()), rho_PD=g["PD"], rho_control=g["control"]))
    verdicts(rows)
    o = np.argsort(-sign * MAPS["S-a", band][:, 0])[:10]; print("ten strongest electrodes, S-a:", ", ".join(f"{CH[i]} {MAPS['S-a', band][i, 0]:.2f}" for i in o))
#%% md
### fig2a-beta-power

> MoCA scores correlate with higher beta (13 to 30 Hz) power in the central-parietal region, most strongly at P4 (rho = 0.37).
#%% code claim:fig2a-beta-power
spectral("beta", "P4", .37, .037, .001, 1)
#%% result fig2a-beta-power
#%% md
### fig2a-alpha-power

> MoCA scores correlate with higher alpha (8 to 13 Hz) power in the parietal region, most strongly at P2 (rho = 0.29).
#%% code claim:fig2a-alpha-power
spectral("alpha", "P2", .29, .029, .001, 1)
#%% result fig2a-alpha-power
#%% md
### fig2a-gamma-power

> MoCA scores correlate with higher gamma (31 to 100 Hz) power in the central-parietal region, most strongly at C4 (rho = 0.25).
#%% code claim:fig2a-gamma-power
spectral("gamma", "C4", .25, .025, .05, 1)
#%% result fig2a-gamma-power
#%% md
### fig2a-delta-power

> MoCA scores correlate with higher delta (1 to 4 Hz) power in the central-parietal region, most strongly at P2 (rho = 0.25).
#%% code claim:fig2a-delta-power
spectral("delta", "P2", .25, .025, .05, 1)
#%% result fig2a-delta-power
#%% md
### fig2a-theta-power

> MoCA scores correlate with lower theta (4 to 8 Hz) power in the left frontal region (F5, rho = -0.17).
#%% code claim:fig2a-theta-power
spectral("theta", "F5", -.17, .017, .05, -1)
#%% result fig2a-theta-power
#%% md
### fig2b-alpha-theta-ratio

> The log ratio of alpha to theta power correlates with MoCA at electrodes in almost all regions, most strongly at P4 (rho = 0.36), the electrode where beta power also correlates best.
#%% code claim:fig2b-alpha-theta-ratio
LR = {r: np.log(POW[r][..., 2] / POW[r][..., 1]) for r in POW}
M = rho_map(LR["S-a"]); sig = (M[:, 1] < .05) & (M[:, 0] > 0)
print("P4 rho", M[CI["P4"], 0].round(3), "p", f"{M[CI['P4'], 1]:.2g}", "| highest", CH[M[:, 0].argmax()], "| positive with p < 0.05 at", sig.sum(), "of 60")
print("not significant:", [c for c, s in zip(CH, sig) if not s], "| same ratio under S-b:", np.allclose(LR["S-a"], LR["S-b"]))
print("P4 by group: PD", np.round(rho_map(LR["S-a"], PD_)[CI["P4"]], 4), "controls", np.round(rho_map(LR["S-a"], ~PD_)[CI["P4"]], 4))
#%% result fig2b-alpha-theta-ratio
#%% md
## Single-electrode LEAPD (Figure 2c to 2f)

### fig2c-single-electrode-leapd

> LEAPD indices of single electrodes correlate with MoCA, with rho above 0.41 at eight electrodes (P8, PO7, CP1, CP2, P6, O2, P4 and F4), which are then used for the combined index.
#%% code claim:fig2c-single-electrode-leapd
rows = []
for (k, h), t_ in SETS.items():
    q = t_.set_index("name").rho; top = list(t_.name[:8]); n369 = int((q[NAMED] > .369).sum()); same = len(set(top) & set(NAMED))
    o = "reproduced" if n369 == 8 and same >= 4 else "partially_reproduced" if n369 >= 4 else "not_reproduced"
    rows.append(dict(seed=k, reading=h, named_above_0369=n369, lowest_named=q[NAMED].min(), named_above_041=int((q[NAMED] > .41).sum()), in_top8=same, electrodes_above_041=int((q > .41).sum()), top8=" ".join(top), outcome=o))
verdicts(rows)
t_ = SETS[MAIN]; print("\nnamed electrodes under the deciding setting (rank among 60, K, n, band):")
print(t_.assign(rank=t_.index + 1)[t_.name.isin(NAMED)][["name", "rank", "rho", "lo", "hi", "K", "n"]].to_string(index=False, float_format="%.3f"))
print("best eight:"); print(t_.head(8)[["name", "rho", "lo", "hi", "K", "n"]].to_string(index=False, float_format="%.3f"))
print("rho over the 60 electrodes:", t_.rho.min().round(3), "to", t_.rho.max().round(3), "median", t_.rho.median().round(3))
v = VAR["Yule-Walker LPC"].set_index("name").rho; print("Yule-Walker variant: named above 0.369:", int((v[NAMED] > .369).sum()), "| best eight:", list(VAR["Yule-Walker LPC"].name[:8]))
v = VAR["paper's electrodes and bands"]; print("the paper's bands, only K and n searched:"); print(v[["name", "rho", "lo", "hi", "K", "n"]].to_string(index=False, float_format="%.3f"))
# what the maximum over the search gives without any relation: scores (and classes) shuffled, whole search repeated
g = rng(F2C, 0, 1); null = []
for _ in range(5):
    o = g.permutation(N); low = LOW[o]; a = L.best(L.search(R, MOCA[o], AGE, low, L.stratified_folds(low, 10, g))[0]).rho
    null.append((a.median(), np.sort(a)[-8], a.max()))
print("search repeated on five shuffles of the scores: median over electrodes, eighth best and best rho:", np.round(null, 3).tolist())
#%% result fig2c-single-electrode-leapd
#%% md
### fig2d-frequency-ranges

> The bands that give the best single-electrode LEAPD correlation are broad at P6, CP1, CP2 and P8, and confined to lower frequencies at PO7, O2, P4 and F4.
#%% code claim:fig2d-frequency-ranges
BROAD, LOWF = ["P6", "CP1", "CP2", "P8"], ["PO7", "O2", "P4", "F4"]
rows = []
for (k, h), t_ in SETS.items():
    q = t_.set_index("name"); ok = [q.hi[c] > 20 for c in BROAD] + [q.hi[c] <= 20 for c in LOWF]
    rows.append(dict(seed=k, reading=h, **{c: f"{q.lo[c]}-{q.hi[c]}" for c in BROAD + LOWF}, on_their_side=sum(ok), outcome="reproduced" if sum(ok) == 8 else "partially_reproduced" if sum(ok) >= 6 else "not_reproduced"))
verdicts(rows)
hi = np.array([b[1] for b in L.BANDS]); b = RHO0.max((2, 3))
print("best rho with the upper edge above 20 Hz and at or below it (first seed, H-a):", {c: (round(b[CI[c], hi > 20].max(), 3), round(b[CI[c], hi <= 20].max(), 3)) for c in BROAD + LOWF})
#%% result fig2d-frequency-ranges
#%% md
### fig2e-spectral-differences

> At a central-parietal electrode (P8), cognitively impaired and normal participants differ in EEG spectral density over a broad range, regardless of whether they have PD, and the LPC spectra show this as shifted theta-alpha (7 to 13 Hz) and beta (13 to 25 Hz) peaks.

Figure 2e has a dB axis, so group means are of dB values; means of linear values are shown beside them.
#%% code claim:fig2e-spectral-differences
p8, b29 = CI["P8"], L.BANDS.index((2, 29)); K7 = R[:, p8, b29, :7]
GRID = np.arange(1, 30.01, .05)
VARN = AC[:, p8, b29, 0] * np.prod(1 - K7 ** 2, 1)                    # Burg's noise variance, up to a common factor
UNIT = np.array([L.lpc_spectrum(k, GRID) for k in K7]); FIT = UNIT * VARN[:, None]
rawP = PSD[:, p8]; fb = (FREQ >= 13) & (FREQ <= 29); f1 = (FREQ >= 1) & (FREQ <= 30)
def peak(f, s, lo, hi):
    """frequency and height of the highest local maximum in the range, or nan"""
    i = np.arange(1, len(f) - 1); i = i[(s[i] > s[i - 1]) & (s[i] >= s[i + 1]) & (f[i] >= lo) & (f[i] <= hi)]
    return (f[i[np.argmax(s[i])]], s[i].max()) if len(i) else (np.nan, np.nan)
def compare(low, m):
    rows = []
    for name, fn, S in [("dB, unit noise", lambda x: 10 * np.log10(x), UNIT), ("dB, fitted noise", lambda x: 10 * np.log10(x), FIT), ("linear, unit noise", lambda x: x, UNIT), ("linear, fitted noise", lambda x: x, FIT)]:
        a, b = fn(S[m & low]).mean(0), fn(S[m & ~low]).mean(0); r1, r0 = fn(rawP[m & low]).mean(0), fn(rawP[m & ~low]).mean(0)
        pa, pb = peak(GRID, a, 7, 13)[0], peak(GRID, b, 7, 13)[0]; up = r0 > r1
        rows.append(dict(means=name, alpha_peak_impaired=pa, alpha_peak_normal=pb, beta_peak_impaired=peak(GRID, a, 13, 25)[0], beta_peak_normal=peak(GRID, b, 13, 25)[0],
                         raw_normal_higher_13_29=f"{(up & fb).sum()} of {fb.sum()}", raw_normal_higher_at=" ".join(f"{x:.0f}" for x in FREQ[up & f1]), outcome=["not_reproduced", "partially_reproduced", "reproduced"][int(pb > pa) + int(up[fb].all())]))
    return pd.DataFrame(rows)
for n, m in GROUPS.items():
    print(n, "| impaired", (LOW & m).sum(), "normal", (~LOW & m).sum(), "" if n == "all" else "(shown, does not decide)"); print(compare(LOW, m).to_string(index=False, float_format="%.2f"))
fig, ax = plt.subplots(1, 2, figsize=(10, 3.4))
for low, c, lab in ((True, "#c0392b", "cognitively impaired"), (False, "#2060b0", "cognitively normal")):
    for a, f, S in ((ax[0], FREQ[f1], rawP[:, f1]), (ax[1], GRID, UNIT)):
        d = 10 * np.log10(S[LOW == low]); mu, se = d.mean(0), d.std(0, ddof=1) / np.sqrt(len(d)); a.plot(f, mu, color=c, label=lab); a.fill_between(f, mu - se, mu + se, color=c, alpha=.2, lw=0)
        print(lab, "plotted mean from", mu.min().round(1), "to", mu.max().round(1), "dB")
ax[0].set(title="P8, Welch spectrum", xlabel="frequency (Hz)", ylabel="power (dB, relative units)"); ax[1].set(title="P8, LPC of order 7 (2 to 29 Hz)", xlabel="frequency (Hz)", ylabel="power (dB, unit noise)"); ax[0].legend(frameon=False); plt.tight_layout(); plt.show()
#%% result fig2e-spectral-differences
#%% md
### fig2f-theta-alpha-frequency

> The frequency of the theta-alpha (7 to 13 Hz) oscillation captured by LPC at P8 rises with MoCA score (slope 0.9 MoCA points per Hz).

Reading (a) takes the highest local maximum of the LPC spectrum between 7 and 13 Hz, (b) the angle of the complex pole there (the one nearest the unit circle if there are two).
#%% code claim:fig2f-theta-alpha-frequency
def modes(lo, hi):
    pk = np.array([peak(GRID, s, lo, hi) for s in UNIT]); out = []
    for k in K7:
        f, a, r = L.lpc_poles(k); i = np.flatnonzero((f >= lo) & (f <= hi)); out.append((f[i[np.argmax(r[i])]], a[i[np.argmax(r[i])]]) if len(i) else (np.nan, np.nan))
    return pk, np.array(out)
def slope(x, m=slice(None)):
    k = np.isfinite(x[m]); o = stats.linregress(x[m][k], MOCA[m][k]); return dict(n=int(k.sum()), left_out=int((~k).sum()), slope=o.slope, p=o.pvalue, r=o.rvalue, x_min=x[m][k].min(), x_max=x[m][k].max())
PKA, POA = modes(7, 13); rows = []
for name, x in (("(a) spectral peak", PKA[:, 0]), ("(b) pole angle", POA[:, 0])):
    for g, m in GROUPS.items():
        d = slope(x, m); rows.append(dict(reading=name, group=g, **d, outcome="" if g != "all" else "reproduced" if within(d["slope"], .9, .09) and d["p"] < .05 else "partially_reproduced" if d["slope"] > 0 and d["p"] < .05 else "not_reproduced"))
verdicts(rows)
#%% result fig2f-theta-alpha-frequency
#%% md
### fig2f-beta-amplitude

> The amplitude of the beta (13 to 25 Hz) oscillation captured by LPC at P8 rises with MoCA score (slope 10.64).
#%% code claim:fig2f-beta-amplitude
PKB, POB = modes(13, 25); rows = []
for name, x in (("(a) peak height, unit noise", PKB[:, 1]), ("(a) peak height, fitted noise", PKB[:, 1] * VARN), ("(a) root of the height, unit noise", np.sqrt(PKB[:, 1])), ("(a) root of the height, fitted noise", np.sqrt(PKB[:, 1] * VARN)),
                ("(b) residue, unit noise", POB[:, 1]), ("(b) residue, fitted noise", POB[:, 1] * np.sqrt(VARN))):
    for g, m in GROUPS.items():
        d = slope(x, m); rho = L.partial_spearman(x[m][np.isfinite(x[m])], MOCA[m][np.isfinite(x[m])], [AGE[m][np.isfinite(x[m])]]) if d["n"] > 10 else (np.nan, np.nan)
        rows.append(dict(reading=name, group=g, **d, slope_per_sd=d["slope"] * np.nanstd(x[m]), age_adjusted_rho=rho[0], outcome="" if g != "all" else "reproduced" if d["slope"] > 0 and d["p"] < .05 else "not_reproduced"))
verdicts(rows)
#%% result fig2f-beta-amplitude
#%% md
## The combined LEAPD index and MoCA (Table 2)

### table2-leapd-moca

> The combined LEAPD index of eight electrodes correlates with MoCA over all 149 participants (rho = 0.68 on average over cross-validation schemes; 0.70 in LOOCV, 0.68 in 10-fold, 0.67 in 5-fold).
#%% code claim:table2-leapd-moca
print("deciding setting (first seed, H-a)"); print(RES[MAIN, "all"][SHOW].round(4).to_string())
def v_rows(fn): return [dict(seed=s[0], H=s[1], V=v, **fn(s, v)) for s in SETS for v in ("V-a", "V-b")]
def t2(s, v):
    t_ = RES[s, "all"]; a, b, p = t_.rho[f"mean {v}"], t_.rho["LOOCV"], t_.p["LOOCV"]
    return dict(mean_rho=a, loocv_rho=b, p_loocv=p, outcome="reproduced" if within(a, .68, .068) and within(b, .7, .07) and p < .001 else "partially_reproduced" if b > .37 and p < .001 else "not_reproduced")
verdicts(v_rows(t2))
print("\nvariants, first seed"); print(pd.DataFrame({n: dict(loocv_rho=VRES[n, "all"].rho["LOOCV"], **{f"mean {v}": VRES[n, "all"].rho[f"mean {v}"] for v in ("V-a", "V-b")}) for n in VIDX}).T.round(3).to_string())
# the parameters were chosen on the participants they are tested on; here the whole search is repeated inside each of ten outer folds
g = rng(T2, 0, 1); outer = L.stratified_folds(LOW, 10, g); nest = np.empty(N)
for v in range(10):
    tr = outer != v; tab = pack(L.best(L.search(R[tr], MOCA[tr], AGE[tr], LOW[tr], L.stratified_folds(LOW[tr], 10, g))[0])).head(8); As = L.coefficients(R, tab)
    nest[~tr] = L.geo_mean(np.stack([L.cv_index(As[j, :, :q.K].copy(), LOW, np.where(tr, 1, 0))[:, q.n - 1] for j, q in enumerate(tab.itertuples())]))[~tr]
r = L.partial_spearman(nest, MOCA, [AGE]); print("\nnot the paper's procedure: search inside each outer fold, rho", round(r[0], 3), "p", f"{r[1]:.2g}", {k: round(x, 2) for k, x in L.detection(nest, LOW).items()})
#%% result table2-leapd-moca
#%% md
### results-leapd-stronger-than-beta

> The LEAPD index correlates with MoCA about twice as strongly as the best spectral feature, beta power at P4 (rho = 0.68 against 0.37), and significantly so.

One is taken from the sample size for the age covariate in Steiger's z.
#%% code claim:results-leapd-stronger-than-beta
rows = []
for s in SETS:
    for r in ("S-a", "S-b"):
        x = POW[r][:, CI["P4"], 3]; a, b, c = (L.partial_spearman(u, v, [AGE])[0] for u, v in ((LOO[s], MOCA), (x, MOCA), (LOO[s], x)))
        z, p = L.steiger(a, b, c, N - 1); zf, pf = L.fisher(a, b, N)
        o = lambda q: "reproduced" if a > b and q < .001 else "partially_reproduced" if a > b and q < .05 else "not_reproduced"
        rows.append(dict(seed=s[0], H=s[1], S=r, rho_leapd=a, rho_beta=b, ratio=a / b, rho_between=c, steiger_z=z, steiger_p=p, outcome_a=o(p), fisher_z=zf, fisher_p=pf, outcome_b=o(pf)))
verdicts(rows)
#%% result results-leapd-stronger-than-beta
#%% md
### table2-moca-pd-and-controls

> The correlation of the LEAPD index with MoCA is similar in PD participants alone (rho = 0.66) and lower in controls (rho = 0.46).
#%% code claim:table2-moca-pd-and-controls
for g in ("PD", "control"): print(g); print(RES[MAIN, g][SHOW].round(4).to_string())
def tg(s, v):
    a, b = RES[s, "PD"], RES[s, "control"]; x, y, p, q = a.rho[f"mean {v}"], b.rho[f"mean {v}"], a.p["LOOCV"], b.p["LOOCV"]
    o = "reproduced" if within(x, .66, .066) and within(y, .46, .046) and max(p, q) < .001 and y < x else "partially_reproduced" if min(x, y, a.rho["LOOCV"], b.rho["LOOCV"]) > 0 and max(p, q) < .05 and y < x else "not_reproduced"
    return dict(PD_mean=x, control_mean=y, PD_loocv=a.rho["LOOCV"], p_PD=p, control_loocv=b.rho["LOOCV"], p_control=q, outcome=o)
verdicts(v_rows(tg))
#%% result table2-moca-pd-and-controls
#%% md
### results-moca-relation-with-confounds (blocked)

> The relation between LEAPD index and MoCA holds in PD and in controls when sex, age, depression score and, in PD, motor score, disease duration and levodopa dose are accounted for.

The depression score, disease duration and levodopa dose are not in the dataset. The cell shows the part that can be computed, with sex, age and (in PD) UPDRS III. It does not decide an outcome.
#%% code
SEX = (P.GENDER == "M").to_numpy(float); UP = P.UPDRS.to_numpy(float)
def anova(y, main, covs, first):
    n = len(y); Z = np.column_stack([np.ones(n)] + covs); rss = lambda X: ((y - X @ np.linalg.lstsq(X, y, rcond=None)[0]) ** 2).sum(); full = np.column_stack([Z, main]); df = n - full.shape[1]
    ss = rss(np.ones((n, 1))) - rss(np.column_stack([np.ones(n), main])) if first else rss(Z) - rss(full); Fv = ss / (rss(full) / df); return f"F(1,{df}) = {Fv:.1f}, p = {stats.f.sf(Fv, 1, df):.1g}"
for g, m, cov in (("PD", PD_, {"sex": SEX, "age": AGE, "UPDRS": UP}), ("control", ~PD_, {"sex": SEX, "age": AGE})):
    c = [x[m] for x in cov.values()]
    for resp, y, x in (("index", LOO[MAIN][m], MOCA[m]), ("MoCA", MOCA[m], LOO[MAIN][m])): print(g, "response", resp, "| main term first", anova(y, x, c, True), "| last", anova(y, x, c, False))
    print("  partial Spearman, one covariate at a time", {n: tuple(float(f"{q:.2g}") for q in L.partial_spearman(LOO[MAIN][m], MOCA[m], [x[m]])) for n, x in cov.items()}, "| all together", tuple(float(f"{q:.2g}") for q in L.partial_spearman(LOO[MAIN][m], MOCA[m], c)))
#%% md
### supptable2-shuffled-moca

> With MoCA scores shuffled among participants, the LEAPD index does not correlate with MoCA (rho = 0.02, p = 0.77).

Scores are shuffled among the participants, the classes follow, and the parameters stay. 100 shuffles are run for each setting.
#%% code claim:supptable2-shuffled-moca
COEF = {s: coeffs(TOP[s]) for s in SETS}
def shuffled(claim, s, count=100):
    """shuffled scores [shuffle, participant], their classes and the combined leave-one-out index"""
    g = rng(claim, s[0]); sc = np.stack([MOCA[g.permutation(N)] for _ in range(count)]); low = sc < 26
    return sc, low, L.geo_mean(L.loocv(COEF[s], TOP[s], low))
rows = []
for s in SETS:
    sc, low, I = shuffled("supptable2-shuffled-moca", s); q = np.array([L.partial_spearman(i, x, [AGE]) for i, x in zip(I, sc)])
    rows.append(dict(seed=s[0], H=s[1], median_p=np.median(q[:, 1]), share_p05=np.mean(q[:, 1] < .05), rho_mean=q[:, 0].mean(), rho_sd=q[:, 0].std(), rho_5=np.percentile(q[:, 0], 5), rho_95=np.percentile(q[:, 0], 95), rho_max=q[:, 0].max(), unshuffled=RES[s, "all"].rho["LOOCV"], outcome="reproduced" if np.median(q[:, 1]) >= .05 else "not_reproduced"))
verdicts(rows)
#%% result supptable2-shuffled-moca
#%% md
## Regression (Table 2 and Figure 3a)

### table2-regression-fit

> Linear and quadratic regressions between the combined LEAPD index and MoCA are both significant in the 149 participants, with R2 of 0.39 and 0.46 on average over the cross-validation schemes, and R2 is higher in PD than in controls.
#%% code claim:table2-regression-fit
for g in GROUPS: print(g); print(RES[MAIN, g][["R2lin", "Flin", "plin", "R2quad", "Fquad", "pquad"]].to_string(float_format=lambda x: f"{x:.3g}"))
def rg(s, v):
    t_ = RES[s, "all"]; a, b = t_.R2lin[f"mean {v}"], t_.R2quad[f"mean {v}"]; pl, cl = RES[s, "PD"].loc["LOOCV"], RES[s, "control"].loc["LOOCV"]
    sig = max(t_.plin["LOOCV"], t_.pquad["LOOCV"]) < .001; pdhi = pl.R2lin > cl.R2lin and pl.R2quad > cl.R2quad
    return dict(R2lin=a, R2quad=b, both_p001=sig, PD_lin=pl.R2lin, control_lin=cl.R2lin, PD_quad=pl.R2quad, control_quad=cl.R2quad, outcome="reproduced" if within(a, .39, .039) and within(b, .46, .046) and sig and pdhi else "partially_reproduced" if sig else "not_reproduced")
verdicts(v_rows(rg))
o = LOO[MAIN]; x = np.linspace(9, 30, 100); fig, ax = plt.subplots(figsize=(5, 3.6))
for m, c, n in ((PD_, "#b8860b", "PD"), (~PD_, "#2060b0", "control")): ax.scatter(MOCA[m], o[m], s=14, color=c, label=n, alpha=.8)
for d, st in ((1, "--"), (2, "-")): ax.plot(x, np.polyval(np.polyfit(MOCA, o, d), x), st, color="k", lw=1.2, label={1: "linear", 2: "quadratic"}[d])
ax.axhline(.5, color="0.7", lw=.8); ax.set(xlabel="MoCA", ylabel="combined LEAPD index, LOOCV"); ax.legend(frameon=False, fontsize=8); plt.tight_layout(); plt.show()
print("plotted index from", o.min().round(3), "to", o.max().round(3), "; MoCA from", MOCA.min(), "to", MOCA.max(), "; no point outside the axes")
#%% result table2-regression-fit
#%% md
### results-quadratic-better

> In the 149 participants the quadratic model fits the relation of LEAPD index and MoCA better than the linear model.
#%% code claim:results-quadratic-better
rows = []
for s in SETS:
    a, b = (L.regression(LOO[s], MOCA, d) for d in (1, 2)); LR_ = 2 * (b["ll"] - a["ll"]); p = stats.chi2.sf(LR_, 1)
    rows.append(dict(seed=s[0], H=s[1], aic_linear=a["aic"], aic_quadratic=b["aic"], LR=LR_, p=p, outcome="reproduced" if p < .001 else "partially_reproduced" if p < .05 else "not_reproduced"))
verdicts(rows)
#%% result results-quadratic-better
#%% md
### results-no-pd-effect

> Having PD does not change the relation between LEAPD index and MoCA; adding it as a random effect does not improve the linear (p = 0.35) or the quadratic model (p = 0.98).
#%% code claim:results-no-pd-effect
rows = []
for s in SETS:
    a, b = (L.random_intercept(LOO[s], MOCA, PD_, d) for d in (1, 2)); e = [LOO[s] - np.polyval(np.polyfit(MOCA, LOO[s], d), MOCA) for d in (1, 2)]
    rows.append(dict(seed=s[0], H=s[1], var_linear=a["var"], LR_linear=a["LR"], p_linear=a["p"], var_quadratic=b["var"], LR_quadratic=b["LR"], p_quadratic=b["p"], PD_minus_control_linear=e[0][PD_].mean() - e[0][~PD_].mean(), PD_minus_control_quadratic=e[1][PD_].mean() - e[1][~PD_].mean(), outcome="reproduced" if min(a["p"], b["p"]) >= .05 else "not_reproduced"))
verdicts(rows)
#%% result results-no-pd-effect
#%% md
### supptable2-shuffled-regression

> With MoCA scores shuffled among participants, neither the linear nor the quadratic regression between LEAPD index and MoCA is significant.
#%% code claim:supptable2-shuffled-regression
rows = []
for s in SETS:
    sc, low, I = shuffled("supptable2-shuffled-regression", s); q = np.array([[L.regression(i, x, d)["p"] for d in (1, 2)] for i, x in zip(I, sc)]); r2 = np.array([[L.regression(i, x, d)["R2"] for d in (1, 2)] for i, x in zip(I, sc)])
    rows.append(dict(seed=s[0], H=s[1], median_p_linear=np.median(q[:, 0]), median_p_quadratic=np.median(q[:, 1]), share_p05_linear=(q[:, 0] < .05).mean(), share_p05_quadratic=(q[:, 1] < .05).mean(), median_R2_linear=np.median(r2[:, 0]), median_R2_quadratic=np.median(r2[:, 1]), unshuffled_R2_linear=RES[s, "all"].R2lin["LOOCV"], outcome="reproduced" if np.median(q, 0).min() >= .05 else "not_reproduced"))
verdicts(rows)
#%% result supptable2-shuffled-regression
#%% md
## Detection of cognitive impairment (Table 2, Figure 3b to 3d)

### table2-detection-all

> In the 149 participants the LEAPD index detects MoCA-defined cognitive impairment with an AUC of 0.90, 80.44% accuracy, 79.52% sensitivity and 81.14% specificity on average over the cross-validation schemes, and is lower in impaired than in normal participants.
#%% code claim:table2-detection-all
def det(s, v):
    m = RES[s, "all"].loc[f"mean {v}"]; p = stats.mannwhitneyu(LOO[s][LOW], LOO[s][~LOW]).pvalue; lower = np.median(LOO[s][LOW]) < np.median(LOO[s][~LOW])
    a = [within(m.auc, .9, .09), within(m.acc, 80.44, 8.04), within(m.sens, 79.52, 7.95), within(m.spec, 81.14, 8.11)]
    return dict(auc=m.auc, acc=m.acc, sens=m.sens, spec=m.spec, ranksum_p=p, impaired_lower=lower, outcome="reproduced" if all(a) and p < .001 and lower else "partially_reproduced" if all(a[:2]) and p < .001 else "not_reproduced")
print(RES[MAIN, "all"][["auc", "acc", "sens", "spec"]].round(3).to_string()); verdicts(v_rows(det))
o = LOO[MAIN]; print("LOOCV index: impaired", ms(o[LOW]), "normal", ms(o[~LOW]), "| calling everyone normal gives", round(100 * np.mean(~LOW), 1), "% accuracy")
print("variants, first seed, V-a means:"); print(pd.DataFrame({n: VRES[n, "all"].loc["mean V-a"][["auc", "acc", "sens", "spec"]] for n in VIDX}).T.round(3).to_string())
#%% result table2-detection-all
#%% md
### fig3c-spectral-auc

> The best traditional spectral features detect cognitive impairment only moderately (AUC 0.68 for the alpha/theta ratio and 0.63 for beta power, both at P4), below LEAPD.
#%% code claim:fig3c-spectral-auc
ar = L.auc(LR["S-a"][:, CI["P4"]], LOW); rows = []
for r in POW:
    ratio = L.auc(LR[r][:, CI["P4"]], LOW); b = L.auc(POW[r][:, CI["P4"], 3], LOW)
    for h in ("H-a", "H-b"):
        l = RES[(0, h), "all"].auc["LOOCV"]; below = max(ratio, b) < l
        rows.append(dict(reading=r, H=h, auc_ratio=ratio, auc_beta=b, auc_leapd=l, lowest_leapd_over_seeds=min(RES[(k, h), "all"].auc["LOOCV"] for k in range(5)), outcome="reproduced" if within(ratio, .68, .068) and within(b, .63, .063) and below else "partially_reproduced" if below else "not_reproduced"))
verdicts(rows)
print("by group, S-a: ratio PD", round(L.auc(LR["S-a"][PD_, CI["P4"]], LOW[PD_]), 3), "control", round(L.auc(LR["S-a"][~PD_, CI["P4"]], LOW[~PD_]), 3), "| beta PD", round(L.auc(POW["S-a"][PD_, CI["P4"], 3], LOW[PD_]), 3), "control", round(L.auc(POW["S-a"][~PD_, CI["P4"], 3], LOW[~PD_]), 3))
#%% result fig3c-spectral-auc
#%% md
### table2-detection-pd-and-controls

> Detection in PD participants alone is similar to that in all participants (AUC 0.90, accuracy 78.90%); in controls alone accuracy (83.59%) and specificity (89.11%) are higher, and AUC (0.85) and sensitivity (64.55%) lower.
#%% code claim:table2-detection-pd-and-controls
TG = dict(PD=dict(auc=(.9, .09), acc=(78.9, 7.89), sens=(82.62, 8.26), spec=(74.7, 7.47)), control=dict(auc=(.85, .085), acc=(83.59, 8.36), sens=(64.55, 6.46), spec=(89.11, 8.91)))
def dg(s, v):
    a, c = RES[s, "all"].loc[f"mean {v}"], RES[s, "control"].loc[f"mean {v}"]; out, ok = {}, []
    for g in TG:
        m = RES[s, g].loc[f"mean {v}"]
        for k, (x, tol) in TG[g].items(): out[f"{g}_{k}"] = m[k]; ok.append(within(m[k], x, tol))
    pattern = c.acc > a.acc and c.spec > a.spec and c.auc < a.auc and c.sens < a.sens
    return dict(**out, within=sum(ok), pattern=pattern, outcome="reproduced" if all(ok) else "partially_reproduced" if pattern else "not_reproduced")
verdicts(v_rows(dg))
o = LOO[MAIN]; print("LOOCV, first seed, H-a: impaired controls called impaired", int((o[LOW & ~PD_] < .5).sum()), "of", (LOW & ~PD_).sum(), "(one participant is", round(100 / 11, 1), "points) | impaired PD", int((o[LOW & PD_] < .5).sum()), "of", (LOW & PD_).sum())
print("all participants, mean V-a:", RES[MAIN, "all"].loc["mean V-a"][["auc", "acc", "sens", "spec"]].round(3).to_dict())
#%% result table2-detection-pd-and-controls
#%% md
### supptable2-shuffled-detection

> With shuffled MoCA scores, detection of cognitive impairment is at chance (50.34% accuracy, AUC 0.49, p = 0.86).
#%% code claim:supptable2-shuffled-detection
rows = []
for s in SETS:
    sc, low, I = shuffled("supptable2-shuffled-detection", s); p = np.array([stats.mannwhitneyu(i[l], i[~l]).pvalue for i, l in zip(I, low)]); d = pd.DataFrame([L.detection(i, l) for i, l in zip(I, low)])
    ok = within(d.acc.mean(), 50.34, 5.03) and within(d.auc.mean(), .49, .049)
    rows.append(dict(seed=s[0], H=s[1], median_p=np.median(p), share_p05=np.mean(p < .05), acc_mean=d.acc.mean(), acc_sd=d.acc.std(), auc_mean=d.auc.mean(), auc_sd=d.auc.std(), outcome="not_reproduced" if np.median(p) < .05 else "reproduced" if ok else "partially_reproduced"))
verdicts(rows)
#%% result supptable2-shuffled-detection
#%% md
### suppfig3-balanced-groups

> With equal numbers of impaired and normal participants, detection is as good as in the full dataset (AUC 0.91, 79.70% accuracy, 79.60% sensitivity, 79.80% specificity).
#%% code claim:suppfig3-balanced-groups
rows = []
for s in SETS:
    g = rng("suppfig3-balanced-groups", s[0]); subs = [np.concatenate([g.choice(np.flatnonzero(LOW), 50, False), g.choice(np.flatnonzero(~LOW), 50, False)]) for _ in range(10)]
    for name in ("(a) after LOOCV on all", "(b) LOOCV within"):
        d = pd.DataFrame([L.detection(LOO[s][i] if name[1] == "a" else L.geo_mean(L.loocv(COEF[s][:, i].copy(), TOP[s], LOW[i]))[0], LOW[i]) for i in subs]); m = d.mean()
        a = [within(m.auc, .91, .091), within(m.acc, 79.7, 7.97), within(m.sens, 79.6, 7.96), within(m.spec, 79.8, 7.98)]
        rows.append(dict(seed=s[0], H=s[1], reading=name, **m, acc_sd=d.acc.std(), outcome="reproduced" if all(a) else "partially_reproduced" if all(a[:2]) else "not_reproduced"))
verdicts(rows)
#%% result suppfig3-balanced-groups
#%% md
## Robustness (Figure 3e)

### fig3e-number-of-electrodes

> Performance rises with the number of electrodes combined and changes little beyond 10; the correlation with MoCA and the AUC peak at 51 electrodes and accuracy at 16.
#%% code claim:fig3e-number-of-electrodes
rows, CURVE = [], {}
for s in SETS:
    I = L.loocv(coeffs(SETS[s]), SETS[s], LOW)[:, 0]; cum = np.exp(np.cumsum(np.log(I), 0) / np.arange(1, 61)[:, None])
    c = CURVE[s] = pd.DataFrame([dict(rho=L.partial_spearman(q, MOCA, [AGE])[0], **{k: v for k, v in L.detection(q, LOW).items() if k in ("auc", "acc")}) for q in cum], index=range(1, 61))
    gain = c.loc[11:].max() / c.loc[10] - 1; up = c.loc[10] > c.loc[1]
    rows.append(dict(seed=s[0], H=s[1], **{f"{k}_1_10_60": "/".join(f"{c[k][n]:.3g}" for n in (1, 10, 60)) for k in c}, **{f"{k}_gain%": 100 * gain[k] for k in c}, **{f"{k}_best_at": int(c[k].idxmax()) for k in c}, outcome="reproduced" if (gain <= .1).all() and up.all() else "not_reproduced"))
verdicts(rows)
print("curve of the deciding setting:"); print(CURVE[MAIN].loc[[1, 2, 4, 6, 8, 10, 12, 16, 20, 30, 40, 51, 60]].T.round(3).to_string())
#%% result fig3e-number-of-electrodes
#%% md
### fig3e-truncation

> Performance rises gradually with the length of EEG used, from AUC 0.65, rho 0.33 and 65.77% accuracy with 10% of each recording (16 s on average) to AUC 0.75, rho 0.5 and 72.48% with 40% (1 min).

The recordings are cut from their end and preprocessed after the cut; electrodes and parameters stay as chosen on the full recordings.
#%% code
t = time.time()
FRACS = np.round(np.arange(.1, 1.001, .05), 2)
PAIRS = sorted({(int(q.chan), int(q.band)) for s in SETS for q in TOP[s].itertuples()})
RT = L.encode_truncated(RAW, [(c, L.BANDS[b]) for c, b in PAIRS], FRACS)
full = np.stack([R[:, c, b] for c, b in PAIRS], 1)
print(len(PAIRS), "pairs of electrode and band at", len(FRACS), "lengths in", round((time.time() - t) / 60, 1), "min; at full length the coefficients equal those above to", f"{np.abs(RT[-1] - full)[..., :6].max():.1g}", "(orders up to 6),", f"{np.abs(RT[-1] - full).max():.1g} (all)")
def cut_coef(s, j):
    As = np.zeros((8, N, L.KMAX))
    for e, q in enumerate(TOP[s].itertuples()): As[e, :, :q.K] = L.lpc_matrix(RT[j][:, PAIRS.index((q.chan, q.band))].copy(), int(q.K))
    return As
#%% code claim:fig3e-truncation
rows, CUT = [], {}
want = {("auc", .1): (.65, .065), ("rho", .1): (.33, .033), ("acc", .1): (65.77, 6.58), ("auc", .4): (.75, .075), ("rho", .4): (.5, .05), ("acc", .4): (72.48, 7.25)}
for s in SETS:
    d = []
    for j, q in enumerate(FRACS):
        i = L.geo_mean(L.loocv(cut_coef(s, j), TOP[s], LOW))[0]; r = L.partial_spearman(i, MOCA, [AGE]); d.append(dict(rho=r[0], p=r[1], **L.detection(i, LOW)))
    c = CUT[s] = pd.DataFrame(d, index=FRACS); tr = {k: stats.spearmanr(FRACS, c[k]) for k in ("rho", "auc", "acc")}
    ok = [within(c[k][q], *w) for (k, q), w in want.items()]; rise = all(x.statistic > 0 and x.pvalue < .05 for x in tr.values())
    rows.append(dict(seed=s[0], H=s[1], **{f"{k}_{int(100 * q)}%": c[k][q] for k, q in want}, within=sum(ok), **{f"trend_{k}": x.statistic for k, x in tr.items()}, largest_trend_p=max(x.pvalue for x in tr.values()), outcome="reproduced" if all(ok) and rise else "partially_reproduced" if rise else "not_reproduced"))
verdicts(rows)
print("mean length at 10% and 40%:", round(6 * MIN.mean(), 1), "s and", round(24 * MIN.mean(), 1), "s"); print("deciding setting:"); print(CUT[MAIN].T.round(3).to_string())
#%% result fig3e-truncation
#%% md
### results-truncation-shuffled

> With shuffled MoCA scores, the performance of LEAPD during data truncation is not statistically significant (45.57% accuracy, AUC 0.44, rho = -0.07).

Each of the 100 shuffles is kept over the 19 lengths.
#%% code claim:results-truncation-shuffled
t = time.time(); rows = []
for s in SETS:
    g = rng("results-truncation-shuffled", s[0]); sc = np.stack([MOCA[g.permutation(N)] for _ in range(100)]); low = sc < 26; d = []
    for j, q in enumerate(FRACS):
        I = L.geo_mean(L.loocv(cut_coef(s, j), TOP[s], low)); r = np.array([L.partial_spearman(i, x, [AGE]) for i, x in zip(I, sc)]); w = np.array([stats.mannwhitneyu(i[l], i[~l]).pvalue for i, l in zip(I, low)]); e = pd.DataFrame([L.detection(i, l) for i, l in zip(I, low)])
        d.append(dict(frac=q, median_p_rho=np.median(r[:, 1]), median_p_classes=np.median(w), share_p05_rho=np.mean(r[:, 1] < .05), rho=r[:, 0].mean(), auc=e.auc.mean(), acc=e.acc.mean()))
    d = pd.DataFrame(d)
    if s == MAIN: SHUF = d
    rows.append(dict(seed=s[0], H=s[1], lowest_median_p_rho=d.median_p_rho.min(), lowest_median_p_classes=d.median_p_classes.min(), highest_share_p05=d.share_p05_rho.max(), mean_rho=d.rho.mean(), mean_auc=d.auc.mean(), mean_acc=d.acc.mean(), outcome="reproduced" if min(d.median_p_rho.min(), d.median_p_classes.min()) >= .05 else "not_reproduced"))
verdicts(rows); print("deciding setting by length:"); print(SHUF.round(3).to_string(index=False)); print(round(time.time() - t), "s")
#%% result results-truncation-shuffled
#%% code
print("whole notebook:", round((time.time() - CLOCK) / 60, 1), "min")
E
cat > $TMPDIR/w/dev.py <<'E'
"""run the cells with derived coefficients cached: dev.py <step of bands>"""
import sys,os,re,time,numpy as np,traceback
sys.path.insert(0,'entries/anjum-2024');W=os.environ['TMPDIR']+'/w/'
import leapd as L,matplotlib;matplotlib.use('Agg')
sub=len(sys.argv)>1 and sys.argv[1]=='sub'
import __main__
if sub: L.BANDS=[b for b in L.BANDS if b in {(2,29),(2,10),(2,11),(2,15),(3,34),(6,29),(2,7),(2,20),(5,14),(8,30)}]
oe=L.encode_all;c=W+('sub.npz' if sub else 'full.npz')
def ea(raw,bands):
    if os.path.exists(c): z=np.load(c);return [z[k] for k in 'abcde']
    o=oe(raw,bands);np.savez(c,**dict(zip('abcde',o)));return o
L.encode_all=ea
if sub:
    ot=L.encode_truncated
    L.encode_truncated=lambda raw,p,f:np.concatenate([ot(raw,p,f[:1])]*(len(f)-1)+[ot(raw,p,f[-1:])])
src=open(W+'cells.py').read();g={}
for part in re.split(r'(?m)^#%% ',src)[1:]:
    h,b=part.split('\n',1)
    if h.startswith('code'):
        print('\n#####',h[5:],flush=True);t=time.time()
        try: exec(compile(b,h,'exec'),g)
        except Exception: traceback.print_exc()
        print(f'[{time.time()-t:.0f}s]',flush=True)
E
. $TMPDIR/w/v/bin/activate; export OPENBLAS_NUM_THREADS=1; date -u; timeout 900 python $TMPDIR/w/dev.py sub > $TMPDIR/w/sub.log 2>&1; date -u; grep -n "Traceback\|Error\|^#####\|^\[" $TMPDIR/w/sub.log
```

```
Tue Dec 29 15:34:49 UTC 2026
Tue Dec 29 15:40:20 UTC 2026
2:##### 
4:[55s]
6:##### sanity
19:[1s]
21:##### finding-missing-variables
25:[1s]
27:##### finding-amplitude-scale
34:[11s]
36:##### finding-channel-metadata
44:[2s]
46:##### 
53:[132s]
55:##### 
57:[10s]
59:##### 
61:[14s]
63:##### claim:methods-impairment-counts
66:[0s]
[... 64 more lines not kept]
```

**Agent**

Every cell ran cleanly on a 10-band subset. The full extraction projects to about 37 minutes. I'll read the subset output before spending that.

**Agent calls Bash**

```bash
cut -c1-330 $TMPDIR/w/sub.log | sed -n 1,60p; sed -n 127,290p $TMPDIR/w/sub.log | cut -c1-260
```

```
##### 
149 participants, 60 electrodes, loaded in 53 s
[55s]

##### sanity
sampling rate in the .set files: {500.0}  in the JSON files: {500}
samples stated and read agree: True | JSON duration agrees: True | channels.tsv agrees with the .set labels: True
original file name matches the EEG column of participants.tsv: True
events: {('boundary',)} | non-finite samples: 0
distinct data files by checksum: 149 | highest correlation of two recordings (Cz, differenced): 0.671
electrodes used: 60 ['AF3', 'AF4', 'AF7', 'AF8', 'AFz', 'C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'CP1', 'CP2', 'CP3', 'CP4', 'CP5', 'CP6', 'CPz', 'Cz', 'F1', 'F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'F8', 'FC1', 'FC2', 'FC3', 'FC4', 'FC5', 'FC6', 'FCz', 'FT10', 'FT7', 'FT8', 'Fp1', 'Fp2', 'Fz', 'O1', 'O2', 'Oz', 'P1', 'P2', 'P3', 'P4', 'P
   group   n  M  F           age          MoCA         UPDRS      EEG min                          Table 1: sex | age | MoCA | UPDRS | min
      PD 100 68 32 68.53 +- 8.06 24.31 +- 4.02 12.47 +- 7.17 2.60 +- 0.75 68 M 32 F | 68.53+-8.06 | 24.31+-4.02 | 12.47+-7.17 | 2.60+-0.75
 Control  49 26 23 70.92 +- 7.62 26.67 +- 1.86             - 2.83 +- 0.79           26 M 23 F | 70.91+-7.62 | 26.67+-1.86 | - | 2.83+-0.78
impaired  64 48 16 71.69 +- 7.80 22.00 +- 3.49 13.57 +- 7.46 2.70 +- 0.86      48 M 16 F | 71.68+-7.8 | 22+-3.49 | 13.57+-7.46 | 2.7+-0.86
  normal  85 46 39 67.53 +- 7.66 27.41 +- 1.18 11.23 +- 6.69 2.65 +- 0.70 46 M 39 F | 67.53+-7.66 | 27.41+-1.18 | 11.23+-6.69 | 2.65+-0.69
recording length 2.01 to 5.71 min; standard deviation of an electrode, median over electrodes: 22.8 (5th to 95th percentile of participants 13.1 to 98.0, range 5.3 to 3366.0)
[1s]

##### finding-missing-variables
[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 354,376p $TMPDIR/w/sub.log | cut -c1-330;sed -n 443,456p $TMPDIR/w/sub.log | cut -c1-330; sed -n 548,672p $TMPDIR/w/sub.log | cut -c1-330
```

```
##### 
PD response index | main term first F(1,95) = 58.4, p = 2e-11 | last F(1,95) = 33.8, p = 8e-08
PD response MoCA | main term first F(1,95) = 52.6, p = 1e-10 | last F(1,95) = 33.8, p = 8e-08
  partial Spearman, one covariate at a time {'sex': (0.59, 1.6e-10), 'age': (0.6, 6.1e-11), 'UPDRS': (0.61, 1.9e-11)} | all together (0.55, 6.7e-09)
control response index | main term first F(1,45) = 23.8, p = 1e-05 | last F(1,45) = 20.0, p = 5e-05
control response MoCA | main term first F(1,45) = 23.3, p = 2e-05 | last F(1,45) = 20.0, p = 5e-05
  partial Spearman, one covariate at a time {'sex': (0.54, 8.3e-05), 'age': (0.54, 7.6e-05)} | all together (0.53, 0.00013)
[0s]

##### claim:supptable2-shuffled-moca
 seed   H  median_p  share_p05  rho_mean  rho_sd   rho_5  rho_95  rho_max  unshuffled    outcome
    0 H-a    0.5186       0.06   0.01232 0.08478 -0.1283  0.1496    0.257      0.6067 reproduced
    0 H-b    0.5186       0.06   0.01232 0.08478 -0.1283  0.1496    0.257      0.6067 reproduced
    1 H-a    0.4556       0.07   -0.0227 0.08689 -0.1602  0.1178    0.213      0.6048 reproduced
    1 H-b    0.4748       0.04  -0.01754 0.08091 -0.1425  0.1085    0.203      0.5978 reproduced
    2 H-a    0.5667       0.05  0.000813 0.08266 -0.1245  0.1297    0.188      0.6579 reproduced
    2 H-b    0.5081       0.05 -0.009684 0.07879 -0.1548  0.1132   0.2034      0.5725 reproduced
    3 H-a    0.4988       0.06 -0.009173 0.08793 -0.1478  0.1274   0.2676      0.6116 reproduced
    3 H-b    0.4933       0.08 -0.003611 0.08916 -0.1597  0.1407   0.2056      0.5535 reproduced
    4 H-a    0.4997       0.08   -0.0119 0.09411 -0.1627  0.1379   0.2578        0.63 reproduced
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
s=open('cells.py').read()
a=s.index("# what the maximum over the search gives");b=s.index("#%% result fig2c-single")
s=s[:a]+'''# reference: the same search on scores shuffled among participants (classes follow), and the combined leave-one-out index it leads to
g = rng(F2C, 0, 1); null = []
for _ in range(10):
    sc = MOCA[g.permutation(N)]; low = sc < 26; tab = pack(L.best(L.search(R, sc, AGE, low, L.stratified_folds(low, 10, g))[0])); i = L.geo_mean(L.loocv(L.coefficients(R, tab.head(8)), tab.head(8), low))[0]
    null.append(dict(median_rho=tab.rho.median(), eighth_best=tab.rho[7], best=tab.rho[0], combined_loocv_rho=L.partial_spearman(i, sc, [AGE])[0], combined_auc=L.auc(i, low)))
NULL = pd.DataFrame(null); print("search repeated on ten shuffles of the scores:"); print(NULL.describe().loc[["mean", "min", "max"]].round(3).to_string())
'''+s[b:]
s=s.replace('# the parameters were chosen on the participants they are tested on;','print("\\nreference: with shuffled scores and the search repeated on them, LOOCV rho of the combined index", NULL.combined_loocv_rho.round(2).tolist())\n# the parameters were chosen on the participants they are tested on;')
open('cells.py','w').write(s)
E
cd - >/dev/null; export OPENBLAS_NUM_THREADS=1; date -u; timeout 6600 python $TMPDIR/w/dev.py > $TMPDIR/w/full.log 2>&1; date -u; grep -n "Traceback\|Error" $TMPDIR/w/full.log; grep -A1 -n "^#####" $TMPDIR/w/full.log | grep -c . ; grep "^\[" $TMPDIR/w/full.log | tr '\n' ' '; grep "min" $TMPDIR/w/full.log | head -20
```

```
Tue Dec 29 15:40:42 UTC 2026
Tue Dec 29 16:28:48 UTC 2026
122
[58s] [1s] [0s] [12s] [2s] [2243s] [74s] [14s] [0s] [0s] [0s] [0s] [0s] [0s] [0s] [0s] [0s] [112s] [0s] [0s] [0s] [0s] [98s] [0s] [0s] [0s] [3s] [0s] [0s] [0s] [3s] [0s] [0s] [0s] [3s] [0s] [0s] [189s] [1s] [68s] [0s]    group   n  M  F           age          MoCA         UPDRS      EEG min                          Table 1: sex | age | MoCA | UPDRS | min
recording length 2.01 to 5.71 min; standard deviation of an electrode, median over electrodes: 22.8 (5th to 95th percentile of participants 13.1 to 98.0, range 5.3 to 3366.0)
files naming NIH, toolbox, LEDD, GDS, duration, exercise or phenotype: []
README: itting in a quiet room with their eyes open for two minutes.
(149, 60, 406, 10) reflection coefficients in 37.4 min; |k| < 1 everywhere: True | non-finite: 0
min        0.319        0.343  0.373               0.596         0.807
          reading   group   n  left_out  slope         p      r  x_min  x_max              outcome
                             reading   group   n  left_out     slope         p       r     x_min     x_max  slope_per_sd  age_adjusted_rho    outcome
 seed   H  var_linear  LR_linear  p_linear  var_quadratic  LR_quadratic  p_quadratic  PD_minus_control_linear  PD_minus_control_quadratic    outcome
33 pairs of electrode and band at 19 lengths in 3.2 min; at full length the coefficients equal those above to 0 (orders up to 6), 0 (all)
whole notebook: 48.1 min
```

**Agent**

The full run finished in 48 minutes with no errors, and the coefficients are cached, so further iteration is quick. Now the results.

**Agent calls Bash**

```bash
L=$TMPDIR/w/full.log; n=$(grep -n "claim:methods-imp" $L|cut -d: -f1); m=$(grep -n "claim:table2-moca-pd" $L|cut -d: -f1); sed -n "${n},${m}p" $L | cut -c1-300 | grep -v '^$' | head -c 29000
```

```
##### claim:methods-impairment-counts
PD impaired 53 | controls impaired 11 | median 26.0
range, controls 22.0 30.0 | PD 9.0 30.0
[0s]
##### claim:table1-moca-lower-in-pd
PD 24.31 +- 4.02 | controls 26.67 +- 1.86
two-sided rank-sum p = 0.00023 | share of PD-control pairs with the PD score lower (ties half): 0.685
[0s]
##### 
[0s]
##### claim:fig2a-beta-power
          reading    rho         p  paper              outcome highest  rho_highest  electrodes_p05  rho_PD  rho_control
              S-a 0.3242 5.814e-05   0.37 partially_reproduced      P4       0.3242              29  0.3317       0.1789
              S-b 0.3664 4.661e-06   0.37           reproduced      P4       0.3664              34  0.3719       0.1909
S-a, mean removed 0.3003 0.0002087   0.37 partially_reproduced      P4       0.3003              27  0.3096       0.1546
S-b, mean removed 0.3458 1.673e-05   0.37           reproduced      P4       0.3458              34  0.3528       0.1834
ten strongest electrodes, S-a: P4 0.32, P2 0.29, C4 0.27, CP5 0.26, Oz 0.26, P6 0.25, PO8 0.25, CP2 0.25, CP4 0.24, P8 0.23
[0s]
##### claim:fig2a-alpha-power
          reading    rho         p  paper    outcome highest  rho_highest  electrodes_p05  rho_PD  rho_control
[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
L=$TMPDIR/w/full.log; m=$(grep -n "claim:table2-moca-pd" $L|cut -d: -f1); m2=$(grep -n "claim:supptable2-shuffled-detection" $L|cut -d: -f1); sed -n "${m},${m2}p" $L | cut -c1-290 | grep -v '^$' | head -c 29500
```

```
##### claim:table2-moca-pd-and-controls
PD
                rho    p     auc      acc     sens     spec   R2lin  R2quad
LOOCV        0.5979  0.0  0.8322  76.0000  86.7925  63.8298  0.2949  0.3423
5-fold V-a   0.5933  0.0  0.8328  75.1400  87.1132  61.6383  0.2948  0.3453
10-fold V-a  0.6038  0.0  0.8361  75.8500  87.2075  63.0426  0.3008  0.3535
mean V-a     0.5983  0.0  0.8337  75.6633  87.0377  62.8369  0.2968  0.3470
5-fold V-b   0.5934  0.0  0.8323  75.1400  87.1132  61.6383  0.2955  0.3464
10-fold V-b  0.6038  0.0  0.8362  75.8500  87.2075  63.0426  0.3012  0.3541
mean V-b     0.5984  0.0  0.8336  75.6633  87.0377  62.8369  0.2972  0.3476
control
                rho    p     auc      acc     sens     spec   R2lin  R2quad
LOOCV        0.6547  0.0  0.8301  81.6327  81.8182  81.5789  0.4241  0.4268
5-fold V-a   0.6340  0.0  0.8389  78.3673  77.3636  78.6579  0.3941  0.3953
10-fold V-a  0.6471  0.0  0.8425  78.7551  77.6364  79.0789  0.4175  0.4183
mean V-a     0.6452  0.0  0.8372  79.5850  78.9394  79.7719  0.4119  0.4135
5-fold V-b   0.6351  0.0  0.8390  78.3673  77.3636  78.6579  0.3964  0.3995
10-fold V-b  0.6479  0.0  0.8430  78.7551  77.6364  79.0789  0.4188  0.4204
mean V-b     0.6459  0.0  0.8374  79.5850  78.9394  79.7719  0.4131  0.4156
 seed   H   V  PD_mean  control_mean  PD_loocv      p_PD  control_loocv  p_control              outcome
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
L=$TMPDIR/w/full.log; m2=$(grep -n "claim:supptable2-shuffled-detection" $L|cut -d: -f1); sed -n "${m2},\$p" $L | cut -c1-310 | grep -v '^$' | head -c 29500; date -u
```

```
##### claim:supptable2-shuffled-detection
 seed   H  median_p  share_p05  acc_mean  acc_sd  auc_mean  auc_sd    outcome
    0 H-a    0.4557       0.12     49.48   4.581    0.5056 0.06222 reproduced
    0 H-b    0.3789       0.15     48.95   4.888    0.5042 0.06131 reproduced
    1 H-a    0.4432       0.06     47.67   4.446    0.4886 0.04963 reproduced
    1 H-b    0.4262        0.1     48.22   4.723    0.4867 0.05355 reproduced
    2 H-a    0.5145       0.06     48.44    3.83    0.4948 0.04697 reproduced
    2 H-b    0.3914       0.01     48.42   4.055    0.4922 0.04679 reproduced
    3 H-a    0.4524       0.06     48.74   4.304    0.5021 0.05257 reproduced
    3 H-b    0.5232       0.09      48.6   4.588    0.4975 0.05076 reproduced
    4 H-a      0.45       0.08     47.95   4.505    0.4955 0.05405 reproduced
    4 H-b    0.4546       0.09      48.6   4.432    0.4971 0.05341 reproduced
[3s]
##### claim:suppfig3-balanced-groups
 seed   H                reading    auc  acc  sens  spec  acc_sd              outcome
    0 H-a (a) after LOOCV on all 0.8291 77.3  84.8  69.8   1.337 partially_reproduced
    0 H-a       (b) LOOCV within 0.8316 75.4  86.4  64.4   2.914 partially_reproduced
    0 H-b (a) after LOOCV on all  0.841 74.7  85.4    64   1.767 partially_reproduced
    0 H-b       (b) LOOCV within 0.8397 75.2  87.4    63    3.36 partially_reproduced
    1 H-a (a) after LOOCV on all  0.832 75.2    88  62.4   1.135 partially_reproduced
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
def show(o,d=0,k=''):
    if d>5: return
    if isinstance(o,dict):
        for a,b in o.items():
            if a in('description',): continue
            if a=='properties':
                for p,q in b.items(): print('  '*d+p, {x:y for x,y in q.items() if x in('type','enum','pattern','maxLength','required','additionalProperties')} if isinstance(q,dict) else q); show({x:y for x,y in q.items() if x in('properties','items','$defs')},d+1)
            elif a in('items','$defs','definitions'): show(b if a=='items' else {'properties':b},d+1)
show(s); print(json.dumps(s.get('allOf',''))[:1500])
E
grep -n "def check\|report.error\|\.error(" tools/entry.py | cut -c1-200 | head -70; grep -c "^- id:" claims/anjum-2024.yaml; cat entries/fouke-2025/entry.yaml | tail -15; python3 - <<'E'
import json;n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'));print(n['metadata'],n['cells'][0]['cell_type'],''.join(n['cells'][0]['source'])[:2500]);print(''.join(n['cells'][-1]['source'])[-1500:])
E
```

```
schema_version {}
id {'type': 'string', 'pattern': '^[a-z0-9]+(-[a-z0-9]+)*$'}
datasets {'type': 'array'}
    archive {'type': 'string', 'pattern': '^[a-z][a-z0-9-]*$'}
    id {'type': 'string'}
    version {'type': 'string'}
    modified {'type': 'string'}
    doi {'type': 'string', 'pattern': '^10\\.[0-9]{4,9}/.+$'}
    relation {'enum': ['primary', 'reuses']}
missing_datasets {'type': 'array'}
    archive {'type': 'string'}
    id {'type': 'string'}
    name {'type': 'string'}
    why {'type': 'string'}
paper {'type': 'string', 'pattern': '^doi:10\\.[0-9]{4,9}/.+$'}
date {'type': 'string'}
entry {'type': 'string'}
deprecated {'type': 'object', 'additionalProperties': False, 'required': ['date', 'reason']}
  date {'type': 'string'}
  reason {'type': 'string'}
[... 234 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/text.py <<'E'
R,PR,NR,B='reproduced','partially_reproduced','not_reproduced','blocked'
AS_S="Rests on an assumption about spectral power. The Methods do not say whether band power is divided by the total power of the spectrum. The claims file marks S-a (power of the energy-normalized series, as the Methods describe) as best supported, and it decides; S-b (divided by the total area, as in a file of the group's 2020 code) is shown."
AS_H="Rests on an assumption about the parameter search. The Methods word the cost function as Spearman's rho, and LEAPD performance as the age-adjusted rho. The claims file marks the age-adjusted one (H-a) as best supported, and it decides; the plain one (H-b) is shown."
SEL="The electrodes and parameters are chosen on the participants that test them, as in the paper; see table2-leapd-moca for what the same procedure gives on shuffled scores."
Q_S="Question for the authors. Was band power divided by the total power of the spectrum? With that step (S-b) the five printed correlations, the electrodes and the AUC of beta power are all met to within 0.01."
NIHB="Needs the NIH-Toolbox scores (PVT, PCPST, DCCST, FICAT, PSMT). participants.tsv has age, sex, MoCA and UPDRS only, and no other file of the snapshot holds scores. The lab site's link for this paper (bit.ly/CogPDEEG) says the file was deleted. Two later OpenNeuro datasets of the group that could be opened (ds008875, ds007020) list no scores, and a third (ds008768) could not be opened."
OOSB="Needs the EEG and MoCA of the 32 participants of trial NCT03808675. The snapshot holds 149 participants, the 100 PD and 49 controls of Table 1. The lab site's link for this paper says the file was deleted. OpenNeuro ds008875 and ds007020, of the same group, name no trial and give no MoCA scores; ds008768 could not be opened."
C={}
def c(i,o,notes,measured=None,dev=(),assumed=False,seed=False,result=None): C[i]=dict(outcome=o,notes=notes,measured=measured,deviations=list(dev),assumed=assumed,seed_sensitive=seed,result=result)
def b(i,notes,why='data_missing'): C[i]=dict(outcome=B,blocked_by=why,notes=notes)

c('methods-impairment-counts',R,"53 PD participants and 11 controls have MoCA below 26, the median of all 149 is 26, and the ranges are 22 to 30 (controls) and 9 to 30 (PD), all as printed.",[53,11,26],
 result="reproduced. 53 of 100 PD participants and 11 of 49 controls score below 26, the median is 26, and the ranges are 22 to 30 and 9 to 30.")
c('table1-moca-lower-in-pd',R,"PD 24.31 (SD 4.02), controls 26.67 (SD 1.86), two-sided rank-sum p = 0.00023.",[24.31,26.67],
 result="reproduced. MoCA is 24.31 in PD and 26.67 in controls, rank-sum p = 0.00023.")
b('table1-nih-lower-in-pd',NIHB)
c('fig2a-beta-power',PR,"At P4 rho = 0.324 (p = 0.00006) under S-a, below the tolerance of 0.333, and 0.366 (p = 0.000005) under S-b, within it. P4 is the strongest electrode under both. In PD alone 0.33, in controls 0.18 (S-a). With each electrode's mean removed first, 0.300 and 0.346. "+Q_S,.324,[AS_S],True,
 result="partially reproduced. MoCA rises with beta power, most strongly at P4, as in the paper. Rho is 0.324 under the deciding reading S-a, just under the tolerance (0.333), and 0.366 under S-b, which matches the printed 0.37. The outcome rests on the choice of S-a.")
c('fig2a-alpha-power',R,"At P2, the strongest electrode, rho = 0.290 (p = 0.0003) under S-a and 0.286 (p = 0.0004) under S-b.",.290,
 result="reproduced. Rho at P2 is 0.290 (S-a) and 0.286 (S-b), both with p < 0.001, and P2 is the strongest electrode.")
c('fig2a-gamma-power',R,"At C4, the strongest electrode, rho = 0.258 (p = 0.0016) under S-a and 0.250 (p = 0.0022) under S-b. In controls alone 0.08 (S-a).",.258,["The width of the removed line-noise bands comes from the group's 2020 code, as the claims file says."],
 result="reproduced. Rho at C4 is 0.258 (S-a) and 0.250 (S-b), p = 0.0016 and 0.0022, and C4 is the strongest electrode.")
c('fig2a-delta-power',R,"At P2, the strongest electrode, rho = 0.244 (p = 0.0028) under S-a and 0.249 (p = 0.0023) under S-b. With each electrode's mean removed before the energy normalization, 0.232 and 0.221.",.244,
 result="reproduced. Rho at P2 is 0.244 (S-a) and 0.249 (S-b), p = 0.0028 and 0.0023, and P2 is the strongest electrode.")
c('fig2a-theta-power',NR,"At F5 rho = -0.154 with p = 0.062 under S-a, so the value is within tolerance and the test is not significant; under S-b rho = -0.170 with p = 0.039, as printed. F5 has the most negative rho under both. "+Q_S,-.154,[AS_S],True,
 result="not reproduced under the deciding reading. Rho at F5 is -0.154 with p = 0.062 (S-a), within the tolerance and not significant. Under S-b it is -0.170 with p = 0.039, the paper's values. The outcome rests on the choice of S-a.")
c('fig2b-alpha-theta-ratio',R,"At P4, the strongest electrode, rho = 0.362 (p = 0.000006). 51 of 60 electrodes have positive rho with p < 0.05; the nine others are frontal (AF3, AF4, AF7, AF8, AFz, F6, F8, Fp1, Fp2). S-a and S-b give the same ratio. In controls alone rho at P4 is 0.22 (p = 0.14).",.362,
 result="reproduced. Rho at P4 is 0.362, the highest of all electrodes, and 51 of 60 electrodes are significant. The nine that are not are all frontal.")
c('fig2c-single-electrode-leapd',PR,"Under H-a and the claim's seed, 7 of the 8 named electrodes have rho above 0.369 (CP1 0.480, P4 0.431, P8 0.406, O2 0.392, P6 0.392, PO7 0.387, CP2 0.380) and F4 has 0.326. Two are above 0.41, and 5 are among the best eight. Over the five seeds 6 or 7 are above 0.369 and 4 or 5 are among the best eight (H-a); H-b gives 6 or 7 and 3 to 5. Every seed and reading gives this outcome. The search takes the best of 18,270 combinations per electrode, and ten searches on shuffled scores give a median electrode rho of 0.32 to 0.34 and an eighth best of 0.34 to 0.37, against 0.356 and 0.392 on the true scores.",None,["The 10-fold split of the paper is not known, so five random splits are shown."],
 result="partially reproduced. Seven of the eight named electrodes reach a rho above 0.369 and F4 does not (0.326), and five are among the best eight. All five seeds and both readings give the same outcome. The values are only a little above those of the same search on shuffled scores, where the eighth best electrode reaches 0.34 to 0.37 (0.392 here).")
c('fig2d-frequency-ranges',PR,"Under H-a and the claim's seed 6 of 8 electrodes fall on their side of 20 Hz. The exceptions are P6 (2 to 17 Hz) and P4 (17 to 27 Hz). Under H-b 5 do. Over the five seeds 6, 5, 3, 7 and 6 (H-a) and 5, 6, 4, 5 and 6 (H-b). The best band of an electrode changes with the split; P4 gives 17 to 27 Hz under four seeds and 5 to 24 Hz under the other (H-a). Bands on either side of 20 Hz often give nearly the same rho (P6 0.384 above and 0.392 below).",None,[AS_H],True,True,
 result="partially reproduced. Six of the eight electrodes fall on their side of 20 Hz under H-a, and five under H-b, so the outcome rests on the choice of H-a. It also depends on the random split, with 3 to 7 electrodes on their side over five seeds.")
c('fig2e-spectral-differences',R,"In the group means (dB) the LPC peak between 7 and 13 Hz is at 9.55 Hz in impaired and 10.75 Hz in normal participants, and the raw density of normal participants is higher at all 19 frequencies from 13 to 29 Hz. Means of linear values and either scale of the LPC spectrum give the same. The beta peak is at 21.80 Hz (impaired) and 21.55 Hz (normal). Within PD both parts hold. Within controls, with 11 impaired, the LPC peak shifts the same way (10.70 to 11.35 Hz) but the raw density is higher at only 5 of 19 frequencies (10 with linear means), so the part of the statement about participants without PD is only partly borne out.",None,["Group means are taken over dB values, as the axis of Figure 2e is in dB; means of linear values are shown and agree."],
 result="reproduced. The LPC theta-alpha peak is at 10.75 Hz in normal and 9.55 Hz in impaired participants, and the raw density of the normal group is higher at every frequency from 13 to 29 Hz. Both hold within PD. In controls, only the peak shift does.")
c('fig2f-theta-alpha-frequency',PR,"MoCA rises by 1.035 points per Hz (p = 0.0000015, n = 145) with the LPC peak frequency and by 1.036 with the pole angle; the upper bound of the tolerance is 0.99. Four participants have no mode between 7 and 13 Hz. In PD the slope is 0.98 (p = 0.0006), in controls 0.37 (p = 0.18).",1.035,
 result="partially reproduced. MoCA rises with the frequency of the theta-alpha mode, and more steeply than printed. The slope is 1.035 (peak) or 1.036 (pole) points per Hz against 0.9, just outside the tolerance (0.99), with p = 0.0000015. Four participants without a mode in the band are left out.")
c('fig2f-beta-amplitude',R,"The slope is positive with p < 0.05 for the peak height (p = 0.0025 with unit noise, 0.016 with fitted noise), its square root (0.0008 and 0.007) and the residue of the pole (0.0015 and 0.0085). All 149 participants have a mode. In controls alone p is 0.09 to 0.59.",None,["The scale of the amplitude is not given in the paper, so the slope of 10.64 is not compared; every reading gives the same outcome."],
 result="reproduced. MoCA rises with the amplitude of the beta mode under all readings of amplitude, with p from 0.0008 to 0.016.")
c('table2-leapd-moca',R,"Under H-a and the claim's seed the mean over the three schemes is 0.656 and LOOCV gives 0.656 (p = 1e-19); V-a and V-b agree. Over the five seeds, which also change the split of the search, the mean is 0.633 to 0.709 and LOOCV 0.634 to 0.729, all within tolerance. H-b gives means of 0.626, 0.619, 0.594, 0.617 and 0.644 and is only partially reproduced for the seeds plus 1000, 2000 and 3000. LOOCV variants, 0.605 with the paper's electrodes and bands, 0.638 with Yule-Walker LPC, 0.674 with the mean of odds of the 2020 code. The correlation is not evidence that the index measures cognition, because electrodes, bands, K and n are chosen on the participants that test them. When the scores are shuffled and the search is repeated on the shuffled scores, the same procedure gives LOOCV rho of 0.60 to 0.72 (ten shuffles, mean 0.66). When the search is repeated inside each of ten outer folds, the held-out rho is 0.223 (p = 0.0065) and the AUC 0.62. Both are this attempt's checks, not the paper's analysis, and the paper's own answer to them, the 32 out-of-sample participants, is not in the dataset. Question for the authors. What do the search and the index give when scores are shuffled before the search?",[.656,.656],["The filter form, Burg's estimator, the 1 Hz steps and the smallest band width come from the group's 2020 code, as the claims file says."],
 result="reproduced, by the paper's procedure. The mean rho over the three schemes is 0.656 and LOOCV gives 0.656, within the tolerances of 0.68 and 0.70, and so it is under all five seeds with H-a (H-b falls short under three). The size of this correlation does not show a relation with cognition. The same procedure on shuffled scores, with the search repeated on them, gives 0.60 to 0.72. With the search kept inside the training folds, rho is 0.22 (p = 0.0065).")
c('results-leapd-stronger-than-beta',R,"LOOCV rho 0.656 against 0.324 for beta power at P4 (S-a), a ratio of 2.0. Steiger's z = 4.37 (p = 0.00001) and Fisher's z = 3.85 (p = 0.0001). Over the five seeds (H-a, S-a) Steiger's z is 4.1 to 5.7 and Fisher's 3.5 to 5.0, all with p < 0.001. With beta power under S-b the ratio is 1.8 and both tests still give p < 0.001 under the claim's seed; Fisher's gives p = 0.0019 under the seed plus 1000. "+SEL+" Beta power at P4 involves no fitted parameters, so the two are not compared on equal terms.",None,["One is taken from the sample size for the age covariate in Steiger's z, a standard choice."],
 result="reproduced. The LEAPD correlation is 2.0 times that of beta power (0.656 against 0.324), with p < 0.001 by both tests (z = 4.37 and 3.85). The LEAPD parameters were chosen on the same participants, while beta power has none to choose.")
c('table2-moca-pd-and-controls',NR,"Under H-a and the claim's seed the mean of the three schemes is 0.598 in PD (tolerance 0.594 to 0.726) and 0.645 in controls (0.414 to 0.506), so controls are not lower. Under H-b they are 0.594 and 0.517, partially reproduced. Over the five seeds (H-a) PD gives 0.598, 0.580, 0.639, 0.634 and 0.693 and controls 0.645, 0.668, 0.663, 0.582 and 0.676; controls are lower only under the last two. All LOOCV correlations have p < 0.01. "+SEL,[.598,.645],[AS_H],True,True,
 result="not reproduced under the deciding reading. The index correlates with MoCA in both groups (0.598 in PD, 0.645 in controls, both p < 0.001 in LOOCV), but controls are not lower. Under H-b they are (0.594 and 0.517). The order of the groups also changes with the random split of the search, so the outcome is fragile.")
b('results-moca-relation-with-confounds',"Needs the depression score (GDS) in both groups, and disease duration and levodopa dose (LEDD) in PD. None is in the snapshot, nor was found elsewhere (see table1-nih-lower-in-pd). With the covariates that are there, shown for information, the main term entered first has F(1,95) = 41.7 in PD (sex, age, UPDRS) and F(1,45) = 35.5 in controls (sex, age), and the partial Spearman correlations are 0.55 to 0.60 and 0.65 to 0.66, all with p < 0.001. The paper's residual degrees of freedom (91 with six covariates and 100 participants) leave one term or participant unexplained.")
c('supptable2-shuffled-moca',R,"Median p over 100 shuffles 0.52, mean rho 0.012 (SD 0.085), 9% of shuffles with p < 0.05, against rho 0.656 unshuffled. Over the five seeds the median p is 0.39 to 0.52 (H-a). The test keeps the electrodes and parameters chosen on the true scores, as in the paper. It therefore cannot show how much of the unshuffled correlation comes from choosing them on the same participants; with the search repeated on the shuffled scores rho is 0.60 to 0.72 (table2-leapd-moca).",None,["100 shuffles and their median, as the claims file sets; the paper reports one shuffle."],
 result="reproduced. With parameters kept, the median p over 100 shuffles is 0.52 and the mean rho 0.012. This control does not cover the choice of the parameters, which was made on the true scores.")
b('table2-out-of-sample-moca',OOSB)
c('table2-regression-fit',PR,"R2 over the three schemes is 0.345 (linear, tolerance from 0.351) and 0.406 (quadratic, from 0.414), and both LOOCV models have p < 1e-14. In LOOCV R2 is higher in controls (0.424 and 0.427) than in PD (0.295 and 0.342), the reverse of the paper. V-a and V-b agree. Over the five seeds (H-a) the linear R2 is 0.319 to 0.377 and the quadratic 0.394 to 0.435; the seed plus 3000 meets every part (reproduced), the others do not. H-b gives the same outcome under all seeds. "+SEL,[.345,.406],[],False,True,
 result="partially reproduced. Both regressions are significant, but R2 is 0.345 (linear) and 0.406 (quadratic), just below the tolerances, and it is higher in controls than in PD, not lower. One of the five seeds meets every part.")
c('results-quadratic-better',R,"Likelihood ratio 14.3, p = 0.00015. Over the five seeds (H-a) p is 0.00015, 0.00002, 0.0001, 0.00101 and 0.0000006; the seed plus 3000 misses 0.001 by a little and would be partially reproduced. H-b gives p = 0.0005 under the claim's seed.",None,[],False,True,
 result="reproduced. The likelihood ratio is 14.3 with p = 0.00015 in favour of the quadratic model. One of five seeds gives p = 0.00101, just above the threshold.")
c('results-no-pd-effect',R,"Linear p = 0.46 (group variance 0.00025), quadratic p = 0.65 (0.00013). Over the five seeds (H-a) the smallest p is 0.36, and the group variance is 0 in three. The mean residual in PD is 0.043 lower than in controls (linear).",None,["Maximum likelihood and a chi-squared reference with one degree of freedom, as the claims file sets. With two groups and a variance bounded at zero this test has little power."],
 result="reproduced. A random intercept for PD improves neither the linear (p = 0.46) nor the quadratic model (p = 0.65). The test has little power with two groups.")
c('supptable2-shuffled-regression',R,"Median p over 100 shuffles 0.44 (linear) and 0.41 (quadratic), median R2 0.004 and 0.012, against 0.345 for the unshuffled linear model. Over the five seeds (H-a) the medians are 0.41 to 0.56. As for supptable2-shuffled-moca, the parameters are those chosen on the true scores.",None,["100 shuffles and their median, as the claims file sets."],
 result="reproduced. The median p over 100 shuffles is 0.44 (linear) and 0.41 (quadratic).")
b('results-out-of-sample-regression',OOSB); b('suppfig1-nih-spectral-power',NIHB); b('table2-nih-leapd',NIHB); b('table2-nih-pd-and-controls',NIHB); b('supptable2-shuffled-nih',NIHB)
c('table2-detection-all',PR,"Mean of the three schemes, AUC 0.847, accuracy 76.95%, sensitivity 85.65%, specificity 70.41% (tolerance from 73.03%); rank-sum p = 6e-13, impaired lower. Over the five seeds (H-a) AUC is 0.835 to 0.863, accuracy 72.5 to 78.0%, sensitivity 85.6 to 93.5% and specificity 61.5 to 70.4%, the same outcome each time, as is H-b. With the mean of odds of the 2020 code all four are within tolerance (0.862, 79.6%, 76.6%, 81.9%). With the search inside each of ten outer folds the AUC is 0.62 and accuracy 53.7%, where calling everyone normal gives 57.0% (table2-leapd-moca).",[.847,76.95,85.65,70.41],
 result="partially reproduced. AUC (0.847), accuracy (76.95%) and sensitivity (85.65%) are within tolerance, and the index is lower in impaired participants (p = 6e-13). Specificity (70.41%) is below it. All seeds and readings agree. With the 2020 code's way of combining electrodes, all four are within tolerance. As for the correlation, the parameters were chosen on the same participants.")
c('fig3c-spectral-auc',R,"AUC 0.680 for the alpha/theta ratio and 0.605 (S-a) or 0.634 (S-b) for beta power at P4, both below LEAPD in LOOCV (0.845; at least 0.835 over all seeds). In controls alone the features are near chance (0.56 and 0.49).",[.680,.605],
 result="reproduced. The AUC is 0.680 for the ratio and 0.605 (S-a) or 0.634 (S-b) for beta power, both below the 0.845 of LEAPD.")
c('table2-detection-pd-and-controls',PR,"PD, AUC 0.834, accuracy 75.66%, sensitivity 87.04%, specificity 62.84%; controls, 0.837, 79.59%, 78.94%, 79.77%. Five of eight are within tolerance (not the specificity in PD, nor the sensitivity and specificity in controls). Against all participants (0.847, 76.95%, 85.65%, 70.41%) controls have higher accuracy and specificity and lower AUC and sensitivity. The pattern holds under none of the four other seeds (H-a), which would be not reproduced; under H-b it holds under three of five. One of the 11 impaired controls moves the sensitivity by 9.1 points; 9 of 11 are detected in LOOCV.",[.834,75.66,87.04,62.84,.837,79.59,78.94,79.77],[],False,True,
 result="partially reproduced. The pattern of the paper holds, with higher accuracy and specificity and lower AUC and sensitivity in controls, but only five of the eight values are within tolerance. The pattern does not hold under the four other seeds, so little rests on it.")
c('supptable2-shuffled-detection',R,"Mean accuracy 49.48% and AUC 0.506 over 100 shuffles, median rank-sum p 0.46. Over the five seeds (H-a) accuracy is 47.7 to 49.5%, AUC 0.489 to 0.506 and the median p 0.44 to 0.51. The parameters are those chosen on the true scores; with the search repeated on shuffled scores the AUC is 0.81 to 0.88 (fig2c-single-electrode-leapd).",[49.48,.506],["100 shuffles, their mean and median, as the claims file sets."],
 result="reproduced. With parameters kept, shuffled scores give 49.48% accuracy, an AUC of 0.506 and a median p of 0.46.")
c('suppfig3-balanced-groups',PR,"(a), subsamples drawn after LOOCV, AUC 0.829, accuracy 77.3%, sensitivity 84.8%, specificity 69.8% (tolerance from 71.8%); (b), LOOCV within each subsample, 0.832, 75.4%, 86.4%, 64.4%. Over the five seeds (H-a) specificity is 62.4 to 73.0% (a) and 54.8 to 66.8% (b), always partially reproduced.",[.829,77.3,84.8,69.8],
 result="partially reproduced. With balanced groups AUC (0.829) and accuracy (77.3%) are within tolerance and close to those of all participants, and specificity (69.8%) is below it. Both readings and all seeds with H-a agree.")
b('table2-out-of-sample-detection',OOSB)
c('fig3e-number-of-electrodes',NR,"From 1 to 10 electrodes rho rises from 0.472 to 0.661, AUC from 0.714 to 0.851 and accuracy from 68.5 to 75.2%. Beyond 10 the correlation keeps rising, to 0.802 at 60 electrodes (21% above its value at 10); AUC gains 9.5% and accuracy 8.0%. The best counts are 60, 60 and 29. Over the five seeds (H-a) the gain in rho is 21, 17, 13, 16 and 5%, and the last would be reproduced; H-b gives 16 to 24% and the same outcome each time.",None,[],False,True,
 result="not reproduced. Performance rises with the number of electrodes, but the correlation gains 21% beyond 10 electrodes (0.661 to 0.802), more than the 10% the criterion allows. AUC and accuracy gain 9.5% and 8.0%. One of five seeds gives a gain under 10%.")
c('fig3e-truncation',PR,"With 10% of the data AUC 0.610, rho 0.234 and accuracy 58.4%; with 40%, 0.758, 0.458 and 65.1%. The two AUCs and the rho at 40% are within tolerance, the others lower than printed. All three measures rise with length (Spearman 0.95 to 0.99 over 19 lengths, p < 1e-9). Over the five seeds (H-a) rho at 10% is 0.23 to 0.39 and accuracy 57.7 to 62.4%, with the same outcome. H-b gives the same under four seeds and meets every part under the seed plus 2000. The mean lengths are 16.0 and 64.2 s, as printed.",[.610,.234,58.39,.758,.458,65.10],["The preprocessing is applied after the cut, a standard choice the claims file names."],
 result="partially reproduced. All three measures rise steadily with the length of EEG. Three of the six printed values are met (both AUCs and the rho at 40%), and the rest are lower (rho 0.234 and accuracy 58.4% at 10%, accuracy 65.1% at 40%).")
c('results-truncation-shuffled',R,"The lowest median p over the 19 lengths is 0.38 for the correlation and 0.40 for the classes; means over lengths and shuffles are rho -0.008, AUC 0.496 and accuracy 48.5%. Over the five seeds (H-a) the lowest median p is 0.32 to 0.38 and 0.35 to 0.40. The parameters are those chosen on the true scores.",None,["100 shuffles and their median, as the claims file sets. The same shuffles are used at every length."],
 result="reproduced. At every length the median p over 100 shuffles is at least 0.38 for the correlation and 0.40 for the classes.")

NB='reproduce_anjum_2024.ipynb'
FIND=[
 dict(kind='data_missing',about='data',severity='major',notebook=NB,output='finding-missing-variables',statement="The NIH-Toolbox scores (PVT, PCPST, DCCST, FICAT, PSMT), disease duration, levodopa equivalent dose and geriatric depression scores that the paper analyses are not in the dataset, which has age, sex, MoCA and UPDRS. The paper's Data availability names this dataset and the lab site, whose link for the paper's data says the file was deleted. Six claims cannot be tested."),
 dict(kind='data_missing',about='data',severity='major',notebook=NB,output='finding-missing-variables',statement="The 32 out-of-sample Parkinson's disease participants (trial NCT03808675) are not in the dataset, and its description does not say so. They are the paper's only test on participants not used to choose the LEAPD parameters, and three claims rest on them."),
 dict(kind='other',about='data',severity='minor',notebook=NB,output='finding-amplitude-scale',statement="The recording of sub-087 is about 150 times larger than the typical one (median electrode standard deviation 3366 against 22.8 over participants; values to 34164), with 82% of its 1 to 45 Hz power below 4 Hz. Nothing in the files marks it. Whether it is an artefact or another scale cannot be told, as no units are given."),
 dict(kind='metadata_insufficient',about='data',severity='minor',notebook=NB,output='finding-channel-metadata',statement="All channels.tsv files give type and units as n/a, including the channels that are not EEG (Resp in 29 recordings, X, Y and Z in sub-068). Amplitudes are of a size that fits microvolts."),
 dict(kind='metadata_error',about='data',severity='minor',notebook=NB,output='finding-channel-metadata',statement="The JSON files give AFz as the ground, but AFz is a recorded channel in all 149 recordings. The electrode coordinates are stated in mm and lie on a unit sphere. The README says EEG was recorded for two minutes; the recordings last 2.0 to 5.7 minutes."),
 dict(kind='metadata_insufficient',about='data',severity='minor',notebook=NB,output='finding-channel-metadata',statement="Ten recordings (sub-001 to sub-008, sub-101 and sub-102) have FT9, PO3 and PO4 where the others have Iz, I1 and I2. The dataset does not mention the second montage. The 60 electrodes the paper uses are in every recording."),
 dict(kind='methods_unavailable',about='paper',statement="The paper does not say whether band power is relative to the total power of the spectrum. Question for the authors. Was each spectrum divided by its total area? Without it (S-a) rho is 0.324 for beta power at P4 and -0.154 (p = 0.062) for theta at F5; with it (S-b) 0.366 and -0.170 (p = 0.039), against 0.37 and -0.17 printed. The outcomes of fig2a-beta-power and fig2a-theta-power depend on it."),
 dict(kind='methods_unavailable',about='paper',statement="The code of this paper is not available (the lab site's link says the file was deleted, and the claims file found none in the GitHub account named). Questions for the authors. Was the correlation maximized in the parameter search adjusted for age? What were the split of the 10-fold round, the LPC order and the subspace dimension of each electrode, the step of the bands and the LPC estimator? The bands chosen, the order of PD and controls, and the gain beyond 10 electrodes change with them here."),
 dict(kind='other',about='paper',notebook=NB,output='claim:table2-leapd-moca',statement="The electrodes, bands, LPC orders and subspace dimensions are chosen by maximizing the correlation with MoCA over the same 149 participants that the cross-validations then test, and the paper's shuffled control keeps them fixed. In this attempt's implementation the same procedure gives a leave-one-out rho of 0.60 to 0.72 on shuffled scores when the search is repeated on them (0.656 on the true scores), and 0.22 on the true scores when the search is kept inside the training folds. The cross-validated correlations and accuracies therefore do not by themselves show that the index measures cognition. The paper's out-of-sample test speaks to this and could not be tested. Question for the authors. What does the full procedure, search included, give on shuffled scores?"),
 dict(kind='paper_inconsistency',about='paper',statement="Equations 5 and 6, as lettered, put the distance to the subspace of normal cognition in the numerator of the index, which would make low values mean normal cognition; the text and the Figure 1 legend say the reverse and are followed. The F-test with six covariates and 100 PD participants is printed with 91 residual degrees of freedom, where 92 are expected."),
]
E
cat > $TMPDIR/w/build.py <<'E'
import re,os,textwrap,yaml,nbformat as nf,sys
W=os.environ['TMPDIR']+'/w/';sys.path.insert(0,W)
from text import *
claims=yaml.safe_load(open('claims/anjum-2024.yaml'))['claims'];ids=[x['id'] for x in claims]
assert set(ids)==set(C),(set(ids)^set(C))
LAB={R:'Reproduced',PR:'Partially reproduced',NR:'Not reproduced',B:'Blocked: data missing'}
def lab(i):
    o=C[i];s=LAB[o['outcome']];e=[]
    if o.get('assumed'): e.append('rests on an assumption')
    if o.get('seed_sensitive'): e.append('depends on the seed')
    return s+(' ('+', '.join(e)+')' if e else '')
SHORT={x['id']:x['statement'].strip() for x in claims}
cnt={k:sum(C[i]['outcome']==k for i in ids) for k in (R,PR,NR,B)};print(cnt)
wrap=lambda s:'\n'.join(textwrap.fill(p,110) for p in s.split('\n'))
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
head=f"""# Reproducing Anjum et al. (2024) from OpenNeuro ds004584

**Paper.** Anjum MF, Espinoza AI, Cole RC, Singh A, May P, Uc EY, Dasgupta S, Narayanan NS (2024). Resting-state EEG measures cognitive impairment in Parkinson's disease. *npj Parkinson's Disease*. [doi:10.1038/s41531-023-00602-0](https://doi.org/10.1038/s41531-023-00602-0). The claims file was written from the version of record (PubMed Central, PMC10764756) with its supplement.

**Dataset.** [OPENNEURO:ds004584](https://openneuro.org/datasets/ds004584/versions/1.0.0), "Rest eyes open", snapshot 1.0.0, doi:10.18112/openneuro.ds004584.v1.0.0. The paper names the dataset without a version. Snapshot 1.0.0 is the only published one, so it is pinned. Files are read into memory at the addresses the archive gives for that snapshot; the second cell prints their identifiers.

**What the dataset holds.** Resting EEG with eyes open of 149 participants (100 with Parkinson's disease, PD, and 49 controls), with age, sex, MoCA and UPDRS. It lacks the NIH-Toolbox scores, disease duration, levodopa dose and depression scores, and the 32 out-of-sample participants.

**Method.** The letters (E, S, R, L, H, G, V, D, Q, X) are those of the header of the claims file, which gives the source of each choice. Where the paper is silent, the claims file follows the code of the group's 2020 LEAPD paper; its code files were read for the details named in `leapd.py`, and none of its data. Where a detail has several readings, all are shown and the one the claims file marks as best supported decides (S-a, H-a, V-a).

**Random numbers.** Every generator is seeded from its claim, and each result that draws random numbers is shown for the claim's seed and four more. For claims on the combined index the five seeds also change the split of the parameter search.

| Claim | Status |
|---|---|
"""+'\n'.join(f"| {i} | {'blocked, data missing' if C[i]['outcome']==B else 'tested'} |" for i in ids)
summ=f"""## Summary

| Claim | Outcome |
|---|---|
"""+'\n'.join(f"| {i} | {lab(i)} |" for i in ids)+f"""

Of {len(ids)} claims, {cnt[R]} are reproduced, {cnt[PR]} partially reproduced, {cnt[NR]} not reproduced and {cnt[B]} blocked. {SENT}

**What the outcomes say.** The spectral results are met closely. Under reading S-b the five band correlations at the named electrodes, the electrodes themselves and the AUC of beta power agree with the paper to within 0.01, so these are the paper's recordings and scores. The LEAPD results are met in the main (rho 0.656 against 0.68 and 0.70, AUC 0.847 against 0.90), and details that depend on the exact search are not (the bands, the order of PD and controls, the gain beyond 10 electrodes).

**What they do not say.** The LEAPD electrodes and parameters are chosen on the participants that test them, as in the paper. In this attempt the same procedure on shuffled scores, with the search repeated, gives rho 0.60 to 0.72, and with the search kept inside the training folds the true scores give 0.22. A reproduced LEAPD claim here means that the paper's procedure gives the paper's number, not that the index has been shown to measure cognition. The out-of-sample test of the paper, which bears on this, cannot be repeated without its 32 participants.

**Differences from the paper's method.**

- The code of the paper is not available. The filter form, Burg's estimator, the notch widths, the Welch settings and the band steps come from the group's 2020 code.
- The random splits of the paper are not known. Five seeds are shown.
- The shuffled controls use 100 shuffles and their median, where the paper reports one shuffle.
- Two readings decide outcomes as assumptions: band power that is not divided by total power (S-a), and a parameter search on the age-adjusted correlation (H-a).

**Found about the dataset.**

- The NIH-Toolbox scores, disease duration, levodopa dose, depression scores and the 32 out-of-sample participants are not in it.
- The recording of sub-087 is about 150 times larger than the typical one, unmarked.
- Channel types and units are given as n/a, also for channels that are not EEG. AFz is stated as the ground and is also a recorded channel. Coordinates stated in mm lie on a unit sphere. The README says two minutes; recordings last 2.0 to 5.7 minutes.
- Ten recordings use a second montage that the dataset does not mention.
"""
src=open(W+'cells.py').read()
cells=[nf.v4.new_markdown_cell(head)]
for part in re.split(r'(?m)^#%% ',src)[1:]:
    h,body=part.split('\n',1);body=body.strip('\n');k=h.split()
    if k[0]=='md': cells.append(nf.v4.new_markdown_cell(body))
    elif k[0]=='result': cells.append(nf.v4.new_markdown_cell(wrap('**Result: '+C[k[1]]['result'].replace('. ','.** ',1) if '. ' in C[k[1]]['result'] else C[k[1]]['result'])))
    else:
        x=nf.v4.new_code_cell(body)
        if len(k)>1: x.metadata['tags']=[k[1]]
        cells.append(x)
cells.append(nf.v4.new_markdown_cell(summ))
for n,x in enumerate(cells): x['id']=f'cell-{n:03d}'
nb=nf.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}})
D='entries/anjum-2024/';nf.write(nb,D+NB)
class Dm(yaml.SafeDumper):
    def increase_indent(s,flow=False,indentless=False): return super().increase_indent(flow,indentless)
dump=lambda o:yaml.dump(o,Dumper=Dm,sort_keys=False,allow_unicode=True,width=100)
old=yaml.safe_load(open(D+'entry.yaml')) if os.path.exists(D+'entry.yaml') else {}
e=dict(schema_version=1,name='anjum-2024',type='reproduction',title="Resting-state EEG and cognitive impairment in Parkinson's disease (Anjum et al. 2024)",
 description="Tests the findings of Anjum et al. (2024) on OpenNeuro ds004584, which holds eyes-open resting EEG of 100 participants with Parkinson's disease and 49 controls. It correlates band power and the LEAPD index, built from linear predictive coding, with MoCA scores, and tests the detection of cognitive impairment, its shuffled controls and its robustness. The NIH-Toolbox scores and the 32 out-of-sample participants are not in the dataset.",
 license='Apache-2.0',notebooks=[dict(path=NB,title='Reproducing Anjum et al. (2024) from OpenNeuro ds004584',runtime_minutes=int(os.environ.get('RT','50')))],helpers=['leapd.py'],
 related=[dict(id='openneuro:ds004584/1.0.0',relation='uses_data'),dict(id='doi:10.1038/s41531-023-00602-0',relation='reproduces')])
if 'python' in old: e['python']=old['python']
open(D+'entry.yaml','w').write(dump(e))
open(D+'requirements.in','w').write('matplotlib\nnumba\nnumpy\npandas\nrequests\nscipy\n')
outs=[]
for i in ids:
    o=C[i];d=dict(claim=i,outcome=o['outcome'])
    if o['outcome']==B: d['blocked_by']=o['blocked_by']
    else:
        d['notebook']=NB;d['output']='claim:'+i
        if o['measured'] is not None: d['measured']=o['measured']
        if o['assumed']: d['assumed']=True
        if o['seed_sensitive']: d['seed_sensitive']=True
    d['notes']=o['notes']
    if o.get('deviations'): d['deviations']=o['deviations']
    outs.append(d)
rec=dict(schema_version=3,id='anjum-2024-01',datasets=[dict(archive='openneuro',id='ds004584',version='1.0.0',doi='10.18112/openneuro.ds004584.v1.0.0',relation='primary')],paper='doi:10.1038/s41531-023-00602-0',date='2026-12-29',entry='anjum-2024',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52543875750')),
 inputs=[dict(what="Method details only, no data. The MATLAB code files of the group's 2020 LEAPD paper (folder \"sharable code\"), read for the filter form, the replacement of line-noise bins, Burg's estimator, the Welch settings, the band integration and the limits of the parameter search, as the claims file directs.",source='https://bit.ly/2QD3N7j ("Data and Code.zip", files dated 2019 and 2020, no commit or DOI)')],
 outcomes=outs,findings=FIND)
open('attempts/anjum-2024-01.yaml','w').write(dump(rec))
open(D+'README.md','w').write(f"""# Anjum et al. (2024) from OpenNeuro ds004584

Tests the findings of [Anjum et al. (2024)](https://doi.org/10.1038/s41531-023-00602-0) on
[OPENNEURO:ds004584](https://openneuro.org/datasets/ds004584/versions/1.0.0) (snapshot 1.0.0), which holds
eyes-open resting EEG of 100 participants with Parkinson's disease and 49 controls, with MoCA and UPDRS scores.

| Claim | Outcome |
|---|---|
"""+'\n'.join(f"| {i} | {lab(i)} |" for i in ids)+"\n\n"+wrap(SENT)+"\n\n"+wrap("The LEAPD electrodes and parameters are chosen on the participants that test them, as in the paper. In this attempt the same procedure gives a similar correlation on shuffled scores when the search is repeated on them (rho 0.60 to 0.72, against 0.656), and 0.22 on the true scores when the search is kept inside the training folds. A reproduced LEAPD claim means that the paper's procedure gives the paper's number.")+"\n\n"+wrap("Checks made on the data: sampling rate, durations and channel names against the sidecar files; original file names against participants.tsv; no repeated recordings, by checksum and by correlation; and group sizes, sex, age, MoCA, UPDRS and recording lengths against Table 1, in PD and controls and in the two MoCA classes. All agree.")+"\n\n"+wrap("The attempt record, with the reasons and the differences from the paper's method, is [`attempts/anjum-2024-01.yaml`](../../attempts/anjum-2024-01.yaml).")+f"""

- `{NB}`: the analysis. It takes about 50 minutes, most of it filtering and encoding every
  electrode in 406 frequency bands.
- `leapd.py`: loading the recordings, the preprocessing, band power, the LPC encoding, the LEAPD index with
  its parameter search and cross-validation, and the statistics.
""")
E
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/w/cells.py';s=open(p).read()
s=s.replace('''print(N, "participants,", len(CH), "electrodes, loaded in", round(time.time() - CLOCK), "s")''','''print(N, "participants,", len(CH), "electrodes, loaded in", round(time.time() - CLOCK), "s")
#%% code
# identifiers of the files read: git blob SHA-1 for small files, SHA-256 git-annex keys for the recordings
import hashlib
print("participants.tsv", FILES["participants.tsv"]["id"])
for end in ("eeg.set", "eeg.fdt", "eeg.json", "channels.tsv"):
    k = [FILES[f"{s}/eeg/{s}_task-Rest_{end}"]["id"] for s in P.participant_id]
    print(end, len(k), "files | first", k[0], "| SHA-256 of all identifiers in order", hashlib.sha256("\\n".join(k).encode()).hexdigest()[:16])''')
s=s.replace('print(RES[MAIN, "all"][SHOW].round(4).to_string())','print(RES[MAIN, "all"][SHOW].to_string(float_format=lambda x: f"{x:.3g}"))').replace('print(RES[MAIN, g][SHOW].round(4).to_string())','print(RES[MAIN, g][SHOW].to_string(float_format=lambda x: f"{x:.3g}"))')
s=s.replace('{k: round(x, 2) for k, x in L.detection(nest, LOW).items()}','{k: round(float(x), 2) for k, x in L.detection(nest, LOW).items()}')
s=s.replace('{c: (round(b[CI[c], hi > 20].max(), 3), round(b[CI[c], hi <= 20].max(), 3)) for c in BROAD + LOWF}','" | ".join(f"{c} {b[CI[c], hi > 20].max():.3f} {b[CI[c], hi <= 20].max():.3f}" for c in BROAD + LOWF)')
s=s.replace('for a, f, S in ((ax[0], FREQ[f1], rawP[:, f1]), (ax[1], GRID, UNIT)):','for a, f, S, what in ((ax[0], FREQ[f1], rawP[:, f1], "Welch"), (ax[1], GRID, UNIT, "LPC")):').replace('print(lab, "plotted mean from"','print(what, lab, "plotted mean from"')
s=s.replace('["auc", "acc", "sens", "spec"]].round(3).to_dict())','["auc", "acc", "sens", "spec"]].round(3).astype(float).to_dict())')
open(p,'w').write(s)
E
. $TMPDIR/w/v/bin/activate; python $TMPDIR/w/build.py; grep -nE "—|\brather\b" -r entries/anjum-2024 attempts/anjum-2024-01.yaml | head; (python tools/entry.py lock entries/anjum-2024 && python tools/entry.py check entries/anjum-2024) 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; export OPENBLAS_NUM_THREADS=1; sleep 5; timeout 1200 python $TMPDIR/w/dev.py > $TMPDIR/w/full2.log 2>&1; date -u; grep -n "Traceback\|Error" $TMPDIR/w/full2.log; diff <(grep -v "^\[" $TMPDIR/w/full.log) <(grep -v "^\[" $TMPDIR/w/full2.log) | cut -c1-260 | head -120
```

```
{'reproduced': 17, 'partially_reproduced': 9, 'not_reproduced': 3, 'blocked': 9}
wrote anjum-2024/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Tue Dec 29 16:32:07 UTC 2026
```

```
Tue Dec 29 16:42:49 UTC 2026
3c3,10
< 149 participants, 60 electrodes, loaded in 57 s
---
> 149 participants, 60 electrodes, loaded in 52 s
> 
> ##### 
> participants.tsv cd1fd101f869f0300d45172eb6f3b3ed462af7d2
> eeg.set 149 files | first SHA256E-s614256--12057f1c22970885f5e76d9069e5bcc0be8b206f7dfd34815987ba7a97c188f0.set | SHA-256 of all identifiers in order 524ece1d9e42c4b2
> eeg.fdt 149 files | first SHA256E-s35489160--7d60ef6f91905ad9f8a25a6151cee31eb3d538e8c0d8c502f1d902c0101d9865.fdt | SHA-256 of all identifiers in order c24146327931508d
> eeg.json 149 files | first 01ec8374b7640c4df35474466f27e339f157b6fe | SHA-256 of all identifiers in order 2a65c3c472aeb882
> channels.tsv 149 files | first 8c4c24d7089736f17b51c2aac7a4c20a64295342 | SHA-256 of all identifiers in order ea4ae767c11e141c
42,47c49
< 25 recordings encoded
< 50 recordings encoded
< 75 recordings encoded
< 100 recordings encoded
< 125 recordings encoded
< (149, 60, 406, 10) reflection coefficients in 37.4 min; |k| < 1 everywhere: True | non-finite: 0
---
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p='text.py';s=open(p).read();s=s.replace("(0.845; at least 0.835 over all seeds)","(0.845; at least 0.834 over all seeds and both searches)");open(p,'w').write(s)
p='build.py';s=open(p).read()
s=s.replace("Anjum MF, Espinoza AI, Cole RC, Singh A, May P, Uc EY, Dasgupta S, Narayanan NS (2024).","Anjum MF and colleagues (2024).").replace("the second cell prints their identifiers","the cell after the loading cell prints their identifiers");open(p,'w').write(s)
s=open('dev.py').read()
s=s.replace("    if h.startswith('code'):","    if h.strip() in ('code','code claim:fig2e-spectral-differences','code claim:table2-regression-fit') and 'encode_truncated' not in b and 'anova' not in b:").replace("src=open","import matplotlib.pyplot as plt\nn=[0]\ndef sh():\n    n[0]+=1;plt.savefig(W+f'fig{n[0]}x.png',dpi=80);plt.close()\nplt.show=sh\nsrc=open",1)
open('figs.py','w').write(s)
E
cd - >/dev/null; . $TMPDIR/w/v/bin/activate; python $TMPDIR/w/build.py; OPENBLAS_NUM_THREADS=1 timeout 500 python $TMPDIR/w/figs.py > $TMPDIR/w/figs.log 2>&1; grep -n Traceback $TMPDIR/w/figs.log; cd $TMPDIR/w; python -c "
from PIL import Image
a=Image.open('fig1x.png').convert('RGB');b=Image.open('fig2x.png').convert('RGB');c=Image.new('RGB',(max(a.width,b.width),a.height+b.height),'white');c.paste(a,(0,0));c.paste(b,(0,a.height));c.save('figs.png')"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs.png"
}
```

```
Exit code 1
{'reproduced': 17, 'partially_reproduced': 9, 'not_reproduced': 3, 'blocked': 9}
55:Traceback (most recent call last):
Traceback (most recent call last):
  File "<string>", line 3, in <module>
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/PIL/Image.py", line 3654, in open
    fp = builtins.open(filename, "rb")
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'fig2x.png'
```

```
File does not exist. Note: your current working directory is  Did you mean /tmp/claude-1001/w/figs.log?
```

**Agent**

That traceback comes from my preview skipping the cell that defines `v_rows`, not from the notebook. I'll view the first figure and draw the scatter with stand-in values.

**Agent calls Bash**

```bash
sed -n 55,75p $TMPDIR/w/figs.log; . $TMPDIR/w/v/bin/activate; cd $TMPDIR/w; python - <<'E'
import re,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
s=open('cells.py').read();a=s.index("o = LOO[MAIN]; x = np.linspace(9, 30");b=s.index("print(\"plotted index from\"",a)
g=np.random.default_rng(0);MOCA=g.integers(12,31,149).astype(float);PD_=np.arange(149)<100;MAIN=0;LOO={0:.2+.012*MOCA+g.normal(0,.1,149)}
plt.show=lambda:plt.savefig('fig2x.png',dpi=80);exec(s[a:b])
from PIL import Image
a=Image.open('fig1x.png').convert('RGB');b=Image.open('fig2x.png').convert('RGB');c=Image.new('RGB',(max(a.width,b.width),a.height+b.height),'white');c.paste(a,(0,0));c.paste(b,(0,a.height));c.save('figs.png')
E
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/figs.py", line 26, in <module>
    try: exec(compile(b,h,'exec'),g)
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "code claim:table2-regression-fit", line 6, in <module>
NameError: name 'v_rows' is not defined
all
             R2lin     Flin     plin  R2quad    Fquad    pquad
LOOCV        0.345     77.4 3.46e-15   0.405     49.7 3.44e-17
5-fold V-a   0.343 7.76e+03        0   0.403 5.02e+03        0
10-fold V-a  0.349 7.98e+03        0   0.412 5.22e+03        0
mean V-a     0.345 5.27e+03 1.15e-15   0.406 3.43e+03 1.15e-17
5-fold V-b   0.343     76.9 2.71e-14   0.403     49.4  3.6e-16
10-fold V-b  0.349     78.9 7.72e-15   0.412     51.3  6.4e-17
mean V-b     0.346     77.7 1.27e-14   0.407     50.1 1.53e-16
PD
             R2lin     Flin     plin  R2quad    Fquad    pquad
LOOCV        0.295       41  5.3e-09   0.342     25.2  1.5e-09
5-fold V-a   0.295 4.18e+03        0   0.345 2.64e+03        0
10-fold V-a  0.301  4.3e+03        0   0.353 2.73e+03        0
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs.png"
}
```

Result: no output.

**Agent**

The figures render well, and the LPC spectra closely resemble the paper's Figure 2e. Starting the clean run from the locked environment, which can't be shortened: about 50 minutes.

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; date -u; python tools/entry.py all entries/anjum-2024 > $TMPDIR/w/all.log 2>&1; echo exit $?; tail -15 $TMPDIR/w/all.log; date -u; ls -la executed/anjum-2024
```

```
Tue Dec 29 16:45:57 UTC 2026
exit 0
Installed kernelspec registry-anjum-2024 in executed/anjum-2024/.venv/share/jupyter/kernels/registry-anjum-2024
0 error(s)
pass  reproduce_anjum_2024.ipynb  (2872 s)
Tue Dec 29 17:34:02 UTC 2026
total 424
drwxr-xr-x 3 runner runner   4096 Dec 29 17:34 .
drwxr-xr-x 3 runner runner   4096 Dec 29 16:46 ..
-rw-r--r-- 1 runner runner    315 Dec 29 17:34 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 29 16:46 .venv
-rw-r--r-- 1 runner runner 411493 Dec 29 17:34 reproduce_anjum_2024.ipynb
-rw-r--r-- 1 runner runner    169 Dec 29 17:34 result.json
```

**Agent**

The clean run passed in 48 minutes. Now I'll compare its outputs with the numbers the record was written from, then build the handover.

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; python - <<'E'
import nbformat as nf,os,re,yaml
nb=nf.read('executed/anjum-2024/reproduce_anjum_2024.ipynb',4)
out='\n'.join(o.get('text','') for c in nb.cells if c.cell_type=='code' for o in c.outputs if o.output_type=='stream' and o.name=='stdout')
err=[o.get('text','')[:300] for c in nb.cells if c.cell_type=='code' for o in c.outputs if o.output_type=='error' or (o.output_type=='stream' and o.name=='stderr')]
print('stderr/errors',err)
L=[re.sub(r'\s+',' ',l).strip() for l in out.split('\n') if l.strip()]
D=set(re.sub(r'\s+',' ',l).strip() for l in open(os.environ['TMPDIR']+'/w/full2.log'))
d=[l for l in L if l not in D];print(len(L),'lines, not in the dev log:',len(d));print('\n'.join(x[:200] for x in d))
# deciding outcomes in the tables against the record
rec=yaml.safe_load(open('attempts/anjum-2024-01.yaml'));o={x['claim']:x['outcome'] for x in rec['outcomes']}
for c in nb.cells:
    t=(c.metadata.get('tags') or [''])[0]
    if t.startswith('claim:') and c.cell_type=='code':
        tx=''.join(q.get('text','') for q in c.outputs if q.output_type=='stream')
        m=[l for l in tx.split('\n') if re.search(r'\b(partially_reproduced|not_reproduced|reproduced)\s*$',l)]
        f=m[0].split()[-1] if m else '-'
        print(t[6:],f,o[t[6:]],'' if f in('-',o[t[6:]]) else '<<< CHECK')
E
python tools/entry.py handover entries/anjum-2024 | tail -4; python tools/entry.py check entries/anjum-2024 | tail -3; python tools/claims_check.py claims/anjum-2024.yaml 2>&1 | tail -2; ls -R executed/anjum-2024/handover | head; grep -rnE "—|\brather\b" entries/anjum-2024/*.{ipynb,md,py,yaml} attempts/anjum-2024-01.yaml; git status --short | head -20; date -u
```

```
stderr/errors []
554 lines, not in the dev log: 11
149 participants, 60 electrodes, loaded in 51 s
25 recordings encoded
50 recordings encoded
75 recordings encoded
100 recordings encoded
125 recordings encoded
(149, 60, 406, 10) reflection coefficients in 37.1 min; |k| < 1 everywhere: True | non-finite: 0
406 bands, 45 pairs of K and n, 18270 combinations per electrode; 75 s
held-out indices and their statistics: 15 s
69 s
whole notebook: 47.7 min
methods-impairment-counts - reproduced 
table1-moca-lower-in-pd - reproduced 
fig2a-beta-power - partially_reproduced 
fig2a-alpha-power - reproduced 
fig2a-gamma-power - reproduced 
fig2a-delta-power - reproduced 
fig2a-theta-power - not_reproduced 
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/anjum-2024 scripts | head -20; git status --short --ignored entries attempts | head; rm -rf entries/anjum-2024/__pycache__; . $TMPDIR/w/v/bin/activate; python tools/entry.py all entries/anjum-2024 | tail -3
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 14:47 scripts

entries/anjum-2024:
total 232
drwxr-xr-x   3 runner runner  4096 Dec 29 16:31 .
drwxr-xr-x 716 runner runner 24576 Dec 29 15:26 ..
-rw-r--r--   1 runner runner  3778 Dec 29 16:43 README.md
drwxr-xr-x   2 runner runner  4096 Dec 29 16:46 __pycache__
-rw-r--r--   1 runner runner   916 Dec 29 16:43 entry.yaml
-rw-r--r--   1 runner runner 24887 Dec 29 15:34 leapd.py
-rw-r--r--   1 runner runner 80313 Dec 29 16:43 reproduce_anjum_2024.ipynb
-rw-r--r--   1 runner runner    45 Dec 29 16:43 requirements.in
-rw-r--r--   1 runner runner 73744 Dec 29 16:31 requirements.lock.txt
?? attempts/anjum-2024-01.yaml
?? entries/anjum-2024/
!! entries/anjum-2024/__pycache__/
0 error(s)
pass  reproduce_anjum_2024.ipynb  (2872 s, reused)
reused the executed copies of 2026-12-29 17:34 UTC: nothing the run reads has changed since (hash 8fdd3629e8ee). Nothing was executed and no environment was built; --fresh runs it again.
```

**Agent**

The attempt on anjum-2024 is finished and ready for verification. All 38 claims have an outcome: 17 reproduced, 9 partially reproduced, 3 not reproduced and 9 blocked. The clean run from the locked environment passes, `entry.py check` gives 0 errors, and the handover is built.

**Main caution:** a reproduced LEAPD claim here means the paper's procedure gives the paper's number. It does not show that the index measures cognition. The paper chooses electrodes and parameters on the same participants that test them:

| Search and scores | LOOCV or held-out rho with MoCA |
|---|---|
| Paper's procedure, true scores | 0.656 |
| Same search repeated on shuffled scores (10 shuffles) | 0.60 to 0.72 |
| Search kept inside the training folds, true scores | 0.22 |

The paper's out-of-sample test speaks to this, but its 32 participants are not in the dataset.

## 1. Outcomes

A = rests on an assumption; S = changes with the random seed.

| Claim | Outcome | Key numbers |
|---|---|---|
| methods-impairment-counts | reproduced | 53, 11, median 26 |
| table1-moca-lower-in-pd | reproduced | 24.31 vs 26.67, p = 0.0002 |
| fig2a-beta-power | partially (A) | rho 0.324 (0.366 with relative power) |
| fig2a-alpha-power | reproduced | 0.290 |
| fig2a-gamma-power | reproduced | 0.258 |
| fig2a-delta-power | reproduced | 0.244 |
| fig2a-theta-power | not reproduced (A) | -0.154, p = 0.062 (-0.170, p = 0.039 with relative power) |
| fig2b-alpha-theta-ratio | reproduced | 0.362; 51 of 60 electrodes |
| fig2c-single-electrode-leapd | partially | 7 of 8 electrodes above 0.369 |
| fig2d-frequency-ranges | partially (A, S) | 6 of 8 on their side |
| fig2e-spectral-differences | reproduced | peak 9.55 vs 10.75 Hz |
| fig2f-theta-alpha-frequency | partially | slope 1.035 vs 0.9 |
| fig2f-beta-amplitude | reproduced | p = 0.0008 to 0.016 |
| table2-leapd-moca | reproduced | mean 0.656, LOOCV 0.656 |
| results-leapd-stronger-than-beta | reproduced | z = 4.37 |
| table2-moca-pd-and-controls | not reproduced (A, S) | PD 0.598, controls 0.645 |
| supptable2-shuffled-moca | reproduced | median p 0.52 |
| table2-regression-fit | partially (S) | R² 0.345 and 0.406 |
| results-quadratic-better | reproduced (S) | p = 0.00015 |
| results-no-pd-effect | reproduced | p = 0.46 and 0.65 |
| supptable2-shuffled-regression | reproduced | median p 0.44 and 0.41 |
| table2-detection-all | partially | AUC 0.847; specificity 70.4% is too low |
| fig3c-spectral-auc | reproduced | 0.680 and 0.605 |
| table2-detection-pd-and-controls | partially (S) | 5 of 8 values within tolerance |
| supptable2-shuffled-detection | reproduced | 49.5%, AUC 0.506 |
| suppfig3-balanced-groups | partially | AUC 0.829; specificity 69.8% |
| fig3e-number-of-electrodes | not reproduced (S) | rho gains 21% beyond 10 electrodes |
| fig3e-truncation | partially | steady rise; 3 of 6 values met |
| results-truncation-shuffled | reproduced | lowest median p 0.38 |
| table1-nih-lower-in-pd, suppfig1-nih-spectral-power, table2-nih-leapd, table2-nih-pd-and-controls, supptable2-shuffled-nih | blocked, `data_missing` | NIH-Toolbox scores absent |
| results-moca-relation-with-confounds | blocked, `data_missing` | GDS, disease duration and LEDD absent |
| table2-out-of-sample-moca, results-out-of-sample-regression, table2-out-of-sample-detection | blocked, `data_missing` | the 32 participants absent |

## 2. Dataset, assumptions and questions

**Dataset**
- **Match to the paper:** group sizes, sex, age, MoCA, UPDRS and recording lengths match Table 1. With relative power, all five band correlations are within 0.01 of the printed values.
- **Missing (two major findings):** the scores and covariates above, and the 32 out-of-sample participants. The lab site's download link says the file was deleted.
- **Minor findings:**
  - sub-087 is about 150 times larger in amplitude than the typical recording, and nothing marks it.
  - Channel types and units are all `n/a`.
  - AFz is listed as the ground but is also a recorded channel.
  - Ten recordings use a second montage that the dataset does not mention.
- **Other datasets from the group:** OpenNeuro ds008875 and ds007020 list no scores. ds008768 refused access; a search result says it lists MoCA, so it is worth checking later.

**Assumptions:** both follow the readings the claims file marks as best supported.
- Band power is not divided by total power.
- The parameter search uses the age-adjusted correlation.

**Questions for the paper's authors**
- Was band power relative to total power?
- Was the search correlation adjusted for age, and what were the fold split and the parameters of each electrode?
- What does the full procedure, search included, give on shuffled scores?

I asked no reader questions.

## 3. Protocol points

1. **Reading fixed before the data:** the claims file's preferred spectral reading decides, even though the other one matches every printed value. I followed the rule and recorded the mismatch.
2. **Selection on the test participants:** the protocol does not say how to report a claim that reproduces only as a procedure. I kept the outcome, added two reference analyses, and recorded a finding about the paper.
3. **Five seeds with dependent claims:** it is unclear whether upstream seeds vary too. I varied the search split and the claim's own draws together.
4. **`seed_sensitive` with several readings:** I set it from the deciding reading only and gave the other in the notes.
5. **Partly testable blocked claims:** for the confounds claim I blocked it and showed the available covariates for information.
6. **Code from an earlier paper, with no commit or DOI:** I listed it under `inputs` as method details only.
7. **Identifiers of each file read:** there are about 600, so the notebook prints a hash of the identifier list for each file type, not every identifier.
8. **Notebook time:** ten minutes is not possible for an exhaustive search. This one takes 48, under the limit of 60.

## 4. Runtime and failures

- **Runtime:** the clean run took 48 minutes, 37 of them encoding every electrode in 406 bands. A full development run gave the same numbers.
- **Failures:** no notebook cell failed in either full run.
- **Possible differences elsewhere:** results on another processor could differ slightly, because high-order LPC in narrow bands is close to rounding precision.

The record is `attempts/anjum-2024-01.yaml` and the entry is `entries/anjum-2024/`. Nothing was committed.

## End of run

55 turns, 139 minutes, $6.43 at API prices, result: success.
