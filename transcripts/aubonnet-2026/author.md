# aubonnet-2026 · author · run 53117919024

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs docs/archives entries paper claims attempts tools; wc docs/*.md docs/archives/openneuro.md; nproc; free -g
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
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 860 more lines not kept]
```

```
<persisted-output>
Output too large (43.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/10faee17-5b98-4a94-8ab0-6f391ceeb2d1/tool-results/bg5mi04sq.txt

Preview (first 2KB):
Fri Jan  1 09:37:52 UTC 2027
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

**Agent calls Read**

```json
{
 "file_path": "claims/aubonnet-2026.yaml",
 "allow_large": true
}
```

```
1	# Claims for Aubonnet et al. (2026), "What Static Connectivity Misses: Dynamic Alpha-Band Brain
2	# Network States in First-Episode Psychosis", Brain Topography, doi:10.1007/s10548-026-01249-9,
3	# tested on OPENNEURO:ds003944 and OPENNEURO:ds003947.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The article as served by PubMed Central (PMC13569610, JATS flattened to text), with
8	# Methods, and its supplement (MOESM1, docx), with Figures S1 to S12, Tables S1 to S4 and
9	# Appendices 1 to 4. The r and p values printed inside Figures S3 to S10 were read from the images.
10	# No PDF and no image of main Figures 2 to 8 was supplied: the legends were read, but any p or r
11	# value printed inside those figures was not. Claims resting on them record the paper's stated
12	# threshold (alpha = 0.05) as a bound, and |r| > 0.5 as its reporting rule.
13	#
14	# Code. None is linked ("Analysis scripts are available from the corresponding author upon
15	# reasonable request"), so none was read. No data file of either dataset was looked at.
16	#
17	# Data the paper used, as it reports them. 138 people from the two OpenNeuro datasets (versions
18	# 1.0.1 of each), retrieved November 29, 2023: 78 with first-episode psychosis (FEP; 23 female) and
19	# 60 controls (CTR; 26 female). FEP is split into medicated (51) and unmedicated (27, being 14
20	# drug-free and 13 drug-naive, Table S1). One 5 min resting EEG with eyes open per person, 60-channel
[... 1399 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper papers/datasets/aubonnet-2026.yaml papers/author-notes 2>&1 | head -40; cat papers/datasets/aubonnet-2026.yaml; ls questions | head -3; ls questions | grep aub; ls entries | grep -i aub; ls entries/fouke-2025; wc paper/*; nproc; free -g; cat README.md | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/design.md | head -200; cat docs/archives/openneuro.md; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -220
```

```
<persisted-output>
Output too large (30.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/10faee17-5b98-4a94-8ab0-6f391ceeb2d1/tool-results/blgcor8lg.txt

Preview (first 2KB):
# Reproduction registry: design

Status: draft for discussion. "Reproduction registry" is a working name.

## Goal

Agents work through the dandisets on the DANDI Archive that have an associated
paper. For each one, an agent tries to reproduce the paper's key findings and
figures from the open data, writes the analysis as a notebook, and registers it
here. People can deposit too, but most deposits are expected to come from
agents.

This serves two purposes:

1. **Check the data.** A finding that can be reproduced shows the dandiset is
   complete and accurate enough to support it. A finding that cannot be
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper/* | head -50; head -c 60000 $(ls paper/*.txt | head -1)
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.1007-s10548-026-01249-9.txt').read()
i=t.find('## Methods'); j=t.find('## Results')
print(i,j,len(t)); print(t[i:i+24000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md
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
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 22000 attempts/fouke-2025-01.yaml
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
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import zipfile,re
z=zipfile.ZipFile('paper/10.1007-s10548-026-01249-9.supp-10548_2026_1249_MOESM1_ESM.docx')
x=z.read('word/document.xml').decode()
x=re.sub(r'</w:tc>',' | ',x);x=re.sub(r'</w:p>','\n',x);x=re.sub(r'<m:r>',' ',x);x=re.sub(r'<[^>]+>','',x)
x=re.sub(r'\n \| ',' | ',x);x=re.sub(r'\n{2,}','\n',x)
open('/tmp/claude/supp.txt','w').write(x) if __import__('os').path.isdir('/tmp/claude') else None
print(len(x)); print(x[:27000])
print([n for n in z.namelist() if 'media' in n])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import zipfile,re,os
z=zipfile.ZipFile('paper/10.1007-s10548-026-01249-9.supp-10548_2026_1249_MOESM1_ESM.docx')
x=z.read('word/document.xml').decode()
x=re.sub(r'<w:instrText.*?</w:instrText>','',x,flags=re.S)
x=re.sub(r'</w:tc>',' | ',x);x=re.sub(r'</w:p>','\n',x);x=re.sub(r'<m:r>',' ',x);x=re.sub(r'<[^>]+>','',x)
x=re.sub(r'\n{2,}','\n',x)
print(x[x.find('Appendix 3. Microstate-derived measures',3000):])
d=os.environ['TMPDIR']+'/supp'; os.makedirs(d,exist_ok=True)
for n in z.namelist():
    if 'media' in n: open(d+'/'+n.split('/')[-1],'wb').write(z.read(n))
print(d)
t=open('paper/10.1007-s10548-026-01249-9.txt').read()
i=t.find('Materials'); print([m.start() for m in re.finditer('## ',t)], [l for l in t.split('\n') if l.startswith('#')])
E
date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^## Mat|^## Meth/{p=1} /^## Disc/{p=0} p' paper/*.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the data.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; cat > ls.py <<'E'
import json,urllib.request,pickle,io,collections
import sys
def snap(d):
    q='{ snapshot(datasetId: "%s", tag: "1.0.1") { files(recursive: true) { filename size annexed id urls } } }'%d
    r=urllib.request.Request('https://openneuro.org/crn/graphql',json.dumps({'query':q}).encode(),{'Content-Type':'application/json'})
    return json.load(urllib.request.urlopen(r))['data']['snapshot']['files']
for d in ['ds003944','ds003947']:
    f=snap(d); pickle.dump(f,open(d+'.pkl','wb'))
    print(d,len(f),sum(x['size'] or 0 for x in f)/1e9)
    for x in f:
        if '/' not in x['filename']: print(x['filename'],x['size'],x['id'])
    for x in f[:0]: print(x)
    s=[x for x in f if x['filename'].startswith('sub-')]
    subs=sorted({x['filename'].split('/')[0] for x in s}); print(len(subs),subs[:5])
    print(collections.Counter(x['filename'].replace(x['filename'].split('/')[0],'S') for x in s))
    z=[x['size'] for x in s if x['filename'].endswith(('.fdt','.vhdr','.edf','.set','.eeg','.bdf'))]; print(min(z),max(z))
    print(s[3])
E
python3 ls.py; python3 -c "import numpy,pandas,scipy,mne" ; python3 -V; which uv; curl -s ifconfig.me -m 5 >/dev/null; lscpu | grep -i model; df -h . | tail -1
```

```
ds003944 353 6.60639781
CHANGES 119 5e0640aee2e8b08fc820a054b0736cc657232c36
README 1459 7bf89e2415753af7be92c5bf1f1a455d88f37ec5
dataset_description.json 670 0bd478c1080c4fb67bcc5b8c3b449ed754470248
.gitattributes 284 f4b5faabcd70025b58df65a8077562d51ee70247
participants.json 938 cd107ae9c3768e2fc41f302050ac29db97fba972
participants.tsv 4653 f83c8861f7f4ab397e08ed86a6fff4e9c79f28b3
82 ['sub-1448', 'sub-1824', 'sub-1971', 'sub-1983', 'sub-1989']
Counter({'S/eeg/S_task-Rest_channels.tsv': 82, 'S/eeg/S_task-Rest_eeg.eeg': 82, 'S/eeg/S_task-Rest_eeg.json': 82, 'S/eeg/S_task-Rest_eeg.vhdr': 82})
1817 233088000
{'filename': 'sub-2223/eeg/sub-2223_task-Rest_eeg.vhdr', 'size': 1817, 'annexed': True, 'id': 'MD5E-s1817--6f53f7e347c18fcf02d7ae9523497ebd.vhdr', 'urls': ['https://s3.amazonaws.com/openneuro.org/ds003944/sub-2223/eeg/sub-2223_task-Rest_eeg.vhdr?versionId=.239pVWCudEzzBn3Ea_.K5C7ysbpWB5T']}
ds003947 269 13.466592137
CHANGES 119 5e0640aee2e8b08fc820a054b0736cc657232c36
README 1498 3a6022eda8182ee1698caa805e1176781286e362
dataset_description.json 670 7eb936db827c0ac98c2b92c8d7f4123479df9fbf
.gitattributes 284 f4b5faabcd70025b58df65a8077562d51ee70247
participants.json 979 7b2fac59e6f578bac353f627a7f52af1530ec728
participants.tsv 3492 f70c9313e2198faa4f5d6bf2e42439fed80907df
61 ['sub-2235A', 'sub-2237A', 'sub-2238A', 'sub-2240A', 'sub-2245A']
Counter({'S/eeg/S_task-rest_channels.tsv': 61, 'S/eeg/S_task-rest_eeg.eeg': 61, 'S/eeg/S_task-rest_eeg.json': 61, 'S/eeg/S_task-rest_eeg.vhdr': 61})
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv venv -q -p 3.13 $TMPDIR/v && uv pip install -q -p $TMPDIR/v/bin/python numpy scipy pandas matplotlib mne scikit-learn python-picard statsmodels numba fsspec aiohttp requests pyyaml jsonschema nbformat mne-icalabel onnxruntime asrpy meegkit 2>&1 | tail -3; cat > look.py <<'E'
import pickle,pandas as pd,urllib.request,io
pd.set_option('display.width',250,'display.max_columns',50,'display.max_rows',200)
g=lambda u:urllib.request.urlopen(u).read()
for d in ['ds003944','ds003947']:
    f=pickle.load(open(d+'.pkl','rb')); U={x['filename']:x for x in f}
    o=[x for x in U if not x.startswith('sub-')]; print(d,o)
    for n in ['CHANGES','README','dataset_description.json','participants.json']: print(n,g(U[n]['urls'][0]).decode()[:2500])
    p=pd.read_csv(U['participants.tsv']['urls'][0],sep='\t'); print(p.to_string())
    for n in o:
        if n.startswith('phenotype') and n.endswith('.tsv'):
            t=pd.read_csv(U[n]['urls'][0],sep='\t'); print(n,t.shape); print(t.head(3).to_string())
E
$TMPDIR/v/bin/python look.py
```

```
<persisted-output>
Output too large (39.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/10faee17-5b98-4a94-8ab0-6f391ceeb2d1/tool-results/b09aqs22o.txt

Preview (first 2KB):
ds003944 ['CHANGES', 'README', 'dataset_description.json', '.gitattributes', 'participants.json', 'participants.tsv', 'phenotype/bprs.json', 'phenotype/bprs.tsv', 'phenotype/gafgas.json', 'phenotype/gafgas.tsv', 'phenotype/hollingshead.json', 'phenotype/hollingshead.tsv', 'phenotype/matrics.json', 'phenotype/matrics.tsv', 'phenotype/medication.json', 'phenotype/medication.tsv', 'phenotype/sans.json', 'phenotype/sans.tsv', 'phenotype/saps.json', 'phenotype/saps.tsv', 'phenotype/sfs.json', 'phenotype/sfs.tsv', 'phenotype/wasi.json', 'phenotype/wasi.tsv', '.datalad/config']
CHANGES 1.0.1 2022-08-12
  - Added phenotypic files
1.0.0 2021-12-09
  - No changes. First release.
No changes. First release.

README Resting EEG and MEG data was gathered for two independently collected samples of healthy and First Episode Psychosis (FEP) individuals.
To obtain resting data, EEG channels were recorded for 5 minutes using an Elekta Neuromag Vectorview system.
EEG was recorded using a low-impedance 10-10 system 60-channel cap. 
The first collected sample of EEG data is provided here. This sample includes a portion of subjects from the second acquisition (EEG: First Episode Psychosis vs. Control Resting Task 2), since they were collected using the same montage.
The subjects from Task 2 that have been included here are: sub-2140A, sub-2170A, sub-2174A, sub-2176A, sub-2177A, sub-2184A, sub-2193A, sub-2214A, sub-2217A, sub-2221A.

The phenotype directory contains clinical assessment results and data divided by type for all subjects. The assessment results were categorized as follows:
BPRS - Brief Psychiatric Rating Scale,
SANS - Scale for Assessment of Negative Symptoms,
[... 9 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/10faee17-5b98-4a94-8ab0-6f391ceeb2d1/tool-results/b09aqs22o.txt",
 "allow_large": true
}
```

```
1	ds003944 ['CHANGES', 'README', 'dataset_description.json', '.gitattributes', 'participants.json', 'participants.tsv', 'phenotype/bprs.json', 'phenotype/bprs.tsv', 'phenotype/gafgas.json', 'phenotype/gafgas.tsv', 'phenotype/hollingshead.json', 'phenotype/hollingshead.tsv', 'phenotype/matrics.json', 'phenotype/matrics.tsv', 'phenotype/medication.json', 'phenotype/medication.tsv', 'phenotype/sans.json', 'phenotype/sans.tsv', 'phenotype/saps.json', 'phenotype/saps.tsv', 'phenotype/sfs.json', 'phenotype/sfs.tsv', 'phenotype/wasi.json', 'phenotype/wasi.tsv', '.datalad/config']
2	CHANGES 1.0.1 2022-08-12
3	  - Added phenotypic files
4	1.0.0 2021-12-09
5	  - No changes. First release.
6	No changes. First release.
7	
8	README Resting EEG and MEG data was gathered for two independently collected samples of healthy and First Episode Psychosis (FEP) individuals.
9	To obtain resting data, EEG channels were recorded for 5 minutes using an Elekta Neuromag Vectorview system.
10	EEG was recorded using a low-impedance 10-10 system 60-channel cap. 
11	The first collected sample of EEG data is provided here. This sample includes a portion of subjects from the second acquisition (EEG: First Episode Psychosis vs. Control Resting Task 2), since they were collected using the same montage.
12	The subjects from Task 2 that have been included here are: sub-2140A, sub-2170A, sub-2174A, sub-2176A, sub-2177A, sub-2184A, sub-2193A, sub-2214A, sub-2217A, sub-2221A.
13	
14	The phenotype directory contains clinical assessment results and data divided by type for all subjects. The assessment results were categorized as follows:
15	BPRS - Brief Psychiatric Rating Scale,
16	SANS - Scale for Assessment of Negative Symptoms,
17	SAPS - Scale for Assessment of Positive Symptoms,
18	GAFGAS - Global Assessment of Functioning,
19	SFS - Social Functioning Scale,
20	MATRICS - MATRICS Consensus Cognitive Battery,
[... 376 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > meta.py <<'E'
import pickle,pandas as pd,urllib.request,io,numpy as np,json,re,collections
from concurrent.futures import ThreadPoolExecutor as T
g=lambda u:urllib.request.urlopen(u).read()
R=[]
for d in ['ds003944','ds003947']:
    f=pickle.load(open(d+'.pkl','rb')); U={x['filename']:x for x in f}
    subs=sorted({x.split('/')[0] for x in U if x.startswith('sub-')})
    def one(s):
        k=[x for x in U if x.startswith(s+'/')]
        b={x.split('_')[-1]:x for x in k}
        h=g(U[b['eeg.vhdr']]['urls'][0]).decode('utf8','replace'); c=pd.read_csv(U[b['channels.tsv']]['urls'][0],sep='\t'); j=json.loads(g(U[b['eeg.json']]['urls'][0]))
        return dict(d=d,s=s,h=h,c=c,j=j,size=U[b['eeg.eeg']]['size'],key=U[b['eeg.eeg']]['id'],url=U[b['eeg.eeg']]['urls'][0])
    with T(16) as t: R+=list(t.map(one,subs))
pickle.dump(R,open('meta.pkl','wb'))
print(R[0]['h']); print(R[0]['c'].to_string()); print(R[0]['j'])
print(R[-1]['h']); print(R[-1]['j'])
si=[]
for r in R:
    n=int(re.search(r'NumberOfChannels=(\d+)',r['h'])[1]); si_=float(re.search(r'SamplingInterval=([\d.]+)',r['h'])[1]); bf=re.search(r'BinaryFormat=(\S+)',r['h'])[1]; o=re.search(r'DataOrientation=(\S+)',r['h'])[1]
    res=set(re.findall(r'Ch\d+=[^,]*,[^,]*,(.*)',r['h'])); bp=4 if 'FLOAT' in bf else 2
    r['dur']=r['size']/n/bp*si_/1e6; r['n']=n
    si.append((r['d'],n,si_,bf,o,str(res)[:60],r['j'].get('SamplingFrequency'),len(r['c'])))
print(collections.Counter(si))
print(sorted((round(r['dur'],1),r['s'],r['d'][-2:]) for r in R))
print(collections.Counter((r['d'],tuple(r['c']['name'])) for r in R))
k=collections.Counter(r['key'] for r in R); print([x for x in k.items() if x[1]>1])
E
$TMPDIR/v/bin/python meta.py
```

```
Brain Vision Data Exchange Header File Version 1.0
; Data created from the EEGLAB software

[Common Infos]
DataFile=sub-1448_task-Rest_eeg.eeg
DataFormat=BINARY
; Data orientation: VECTORIZED=ch1,pt1, ch1,pt2..., MULTIPLEXED=ch1,pt1, ch2,pt1 ...
DataOrientation=VECTORIZED
DataType=TIMEDOMAIN
NumberOfChannels=64
DataPoints=306000
; Sampling interval in microseconds if time domain (convert to Hertz:
; 1000000 / SamplingInterval) or in Hertz if frequency domain:
SamplingInterval=1000

[Binary Infos]
BinaryFormat=IEEE_FLOAT_32

[Channel Infos]
; Each entry: Ch<Channel number>=<Name>,<Reference channel name>,
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "python\b\|PYTHON\|forbid\|http\|open(\|minutes\|re.compile" tools/entry.py | head -120; wc -l tools/entry.py; $TMPDIR/v/bin/pip --version; $TMPDIR/v/bin/python -c "
import mne,asrpy,mne_icalabel,picard,onnxruntime,meegkit,numpy,numba;print(mne.__version__,numpy.__version__,numba.__version__,mne_icalabel.__version__)"; uv pip install -p $TMPDIR/v/bin/python openmeeg 2>&1 | tail -3
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > dl.py <<'E'
import pickle,time,requests,numpy as np
R=pickle.load(open('meta.pkl','rb')); 
for s in ['sub-1448','sub-2581A']:
    r=[r for r in R if r['s']==s][0]; t=time.time(); b=requests.get(r['url']).content; print(len(b)/1e6/(time.time()-t),'MB/s')
    x=np.frombuffer(b,'<f4').reshape(64,-1); print(x.shape); np.save(s+'.npy',x)
    for n,v in zip(r['c']['name'],x): print(n,'%.3g sd %.3g'%(v.mean(),v.std()),end='; ')
    print()
E
$TMPDIR/v/bin/python dl.py; $TMPDIR/v/bin/python -c "
import mne
print(mne.datasets.fetch_fsaverage(subjects_dir='fs',verbose=True))" ; ls -laR fs | grep -v label | head -60; date -u
```

```
3:    python tools/entry.py lock  entries/<name>   # pin the environment
4:    python tools/entry.py check entries/<name>   # validate metadata and conventions
5:    python tools/entry.py check entries/*/       # the same for every entry, in one process
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
7:    python tools/entry.py all   entries/<name>   # check, then run
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
29:that takes longer than --max-minutes fails, even if it ran without error.
66:PYTHON_VERSION = "3.13"
73:EMBEDDED_IMAGE = re.compile(r"data:image/|iVBORw0KGgo|/9j/4AAQ")
74:READS_A_FIGURE = re.compile(r"""(imread|Image\.open|IPython\.display\.Image|display\.Image)\s*\(""")
75:LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
76:LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)
209:        if entry.get("python") and locked_for and locked_for.group(1) != str(entry["python"]):
211:                         f"says {entry['python']}; run `tools/entry.py lock`")
484:UNSEEDED = re.compile(r"\bdefault_rng\(\s*\)|\bRandomState\(\s*\)")
485:GLOBAL_DRAW = re.compile(r"\bnp\.random\.(?:permutation|shuffle|choice|rand|randn|randint|normal|uniform)\(")
504:LOCK_VERSION = re.compile(r"--python-version\s+(\d+\.\d+)")
508:    """The Python version an entry runs on: its entry.yaml's `python`, else the version its lock was compiled for
509:    (entries from before the field), else the registry's default for new entries, PYTHON_VERSION."""
511:    if entry.get("python"):
[... 44 more lines not kept]
```

```
36.516026435707275 MB/s
(64, 306000)
FP1 21.8 sd 29.9; FPz 63.8 sd 24.4; FP2 21.3 sd 27.6; AF7 27.4 sd 25.1; AF3 67.9 sd 22.4; AF4 20.2 sd 21.8; AF6 31.3 sd 31.1; F7 11.9 sd 19; F5 86.4 sd 18.2; F3 61.3 sd 17.7; F1 57 sd 19.2; Fz 61.9 sd 21.1; F2 33.1 sd 20.5; F4 42.4 sd 18.4; F6 39.2 sd 18.1; F8 60.5 sd 20.4; FT9 64.2 sd 15.5; FT7 68.3 sd 16; FC5 38.1 sd 17.7; FC1 35.4 sd 18.3; FC2 43.1 sd 17.7; FC6 19.6 sd 16.9; FT8 70.6 sd 16.6; FT10 59.9 sd 15.2; T9 42.7 sd 19.2; T7 52.3 sd 16.4; C5 40.3 sd 15.3; C3 10.3 sd 17.6; C1 53 sd 20.7; Cz 46.7 sd 28.8; C2 34.2 sd 18.1; C4 27.2 sd 51.8; C6 13.8 sd 16.2; T8 35.9 sd 15.6; T10 46.7 sd 16.4; TP9 55.6 sd 12.2; TP7 55.6 sd 14.1; CP3 52.5 sd 16.4; CP1 54.3 sd 35.6; CP2 66.2 sd 77.5; CP4 212 sd 57.4; TP8 82.6 sd 17; TP10 66 sd 15; P7 68.9 sd 15.1; P5 78.4 sd 16.2; P3 59.9 sd 15.6; P1 32 sd 51.3; Pz 47.5 sd 27.6; P2 55.4 sd 40; P4 31.4 sd 18.1; P6 48.9 sd 17.5; P8 38.1 sd 17.9; PO7 31.2 sd 18.8; PO3 66.5 sd 19.5; PO4 48.3 sd 32.6; PO8 62.8 sd 19.6; O1 73.5 sd 27.7; Oz 63.2 sd 22; O2 77.7 sd 55.2; Iz 49.1 sd 17.3; VEOG 398 sd 32.1; Misc 278 sd 20.8; ECG 492 sd 42.4; M2 704 sd 0.979; 
43.64573484986165 MB/s
(64, 904500)
Fp1 4.45 sd 83; Fp2 63.4 sd 50.1; AF7 21.4 sd 42.8; AF3 22.3 sd 40; AFz 68.4 sd 38.4; AF4 20.2 sd 36; AF8 21.3 sd 44.9; F7 14.2 sd 38.3; F5 58.6 sd 34.7; F3 35.5 sd 29.9; F1 41 sd 29.5; Fz 45.4 sd 28.9; F2 47.9 sd 28.2; F4 32.4 sd 28; F6 36.8 sd 31.1; F8 50.1 sd 29.8; FT7 32.8 sd 31.2; FC5 79.9 sd 24; FC3 63.1 sd 33.1; FC1 46.6 sd 24.7; FCz 70.2 sd 24; FC2 41.7 sd 25.3; FC4 67.4 sd 24.1; FC6 65.3 sd 24.1; FT8 47.5 sd 23.8; T7 55.9 sd 19.4; C5 30.6 sd 19.1; C3 20.9 sd 23.5; C1 62.6 sd 21.7; Cz 67.4 sd 21.3; C2 37.4 sd 21.1; C4 61.6 sd 21.9; C6 31.8 sd 21.9; T8 33.2 sd 20; TP7 16 sd 15.6; CP5 64.3 sd 17.2; CP3 63.3 sd 24; CP1 44.7 sd 17.9; CP2 51.5 sd 20.2; CP4 71.4 sd 20.4; CP6 46.7 sd 20; TP8 40.6 sd 19.2; P9 53.1 sd 14.8; P7 43.6 sd 17.9; P5 65.2 sd 17.9; P3 50.3 sd 31.3; Pz 35.9 sd 19.1; P4 34.4 sd 18.3; P6 60.9 s
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export HOME=$TMPDIR/home; mkdir -p $HOME; time $TMPDIR/v/bin/python -c "
import mne,pathlib
print(mne.datasets.fetch_fsaverage(subjects_dir=pathlib.Path('fs').absolute(),verbose=True))" 2>&1 | grep -v '%' ; ls -la fs fs/fsaverage fs/fsaverage/bem ; cat $TMPDIR/v/lib/python3.13/site-packages/mne/datasets/_fsaverage/base.py | grep -n "url\|hash\|osf" ; ls $TMPDIR/v/lib/python3.13/site-packages/mne/datasets/_fsaverage/
```

**Agent calls Bash**

```bash
cat $TMPDIR/v/lib/python3.13/site-packages/asrpy/asr.py | head -420; sed -n 1,80p $TMPDIR/v/lib/python3.13/site-packages/mne_icalabel/iclabel/_iclabel.py 2>/dev/null; ls $TMPDIR/v/lib/python3.13/site-packages/mne_icalabel/iclabel $TMPDIR/v/lib/python3.13/site-packages/mne_icalabel/iclabel/network
```

```
Attempting to create new mne-python configuration file:
/tmp/claude-1001[removed: a home directory path]/mne-python.json
Could not read the /tmp/claude-1001[removed: a home directory path]/mne-python.json json file during the writing. Assuming it is empty. Got: Expecting value: line 1 column 1 (char 0)
179 files missing from root.txt in /tmp/claude-1001/w/fs
Downloading missing files remotely
Downloading data from 'https://osf.io/download/3bxqt?version=2' to file '/tmp/claude-1001/tmpbdkny6c9/temp.zip'.
Extracting missing files
Successfully extracted 179 files
10 files missing from bem.txt in /tmp/claude-1001/w/fs/fsaverage
Downloading missing files remotely
Downloading data from 'https://osf.io/download/7ve8g?version=4' to file '/tmp/claude-1001/tmpce70xpd8/temp.zip'.
Extracting missing files
Successfully extracted 10 files
/tmp/claude-1001/w/fs/fsaverage

real	0m20.941s
user	0m6.040s
sys	0m1.717s
fs:
total 12
[... 43 more lines not kept]
```

```
# Authors:  Dirk Gütlin <[removed: an e-mail address]>
#           Nicolas Barascud
#
# License: BSD (3-clause)
"""
In asrpy.asr you can find the original ASR functions (similar to MATLAB)
as well as a high-level ASR object ready to use with MNE-Python raw data.
"""
import logging
import warnings

import numpy as np
from scipy import linalg
from numpy.linalg import pinv

from .asr_utils import (geometric_median, fit_eeg_distribution, yulewalk,
                        yulewalk_filter, ma_filter, block_covariance)


class ASR():
[... 416 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/aubonnet-2026; cat > entries/aubonnet-2026/prep.py <<'E'
"""Loading and preprocessing of one recording, source estimation and dynamic connectivity.

Where each parameter comes from is said beside it: [Methods, <section>] is the paper, [O1] to [O9] are the open details
listed at the head of claims/aubonnet-2026.yaml, [default] is the default of the software the paper names (EEGLAB's
clean_rawdata, ICLabel, Brainstorm), and [standard] a standard choice for a detail that should not change a result.
"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")
import io, json, time, urllib.request, warnings, zlib
import numpy as np
import numba
import scipy.signal as ss

FS = 250                       # Hz, [standard] every recording is resampled to this before ICA; the band studied is 7-13 Hz
BAND = (7.0, 13.0)             # Hz [Methods, Connectivity Computation]
WIN, STEP = 0.6, 0.3           # s, 600 ms windows with 50% overlap [Methods, Connectivity Computation]
NWIN = 979                     # windows per person [Methods, Connectivity Computation]; the first 979 are kept [O2]
NROI = 68
TRIL = np.tril_indices(NROI, -1)   # 2278 values per window [Methods, Brain Network States Clustering]
NAMES = {"FP1": "Fp1", "FP2": "Fp2", "OZ": "Oz"}


# ---------------------------------------------------------------- archive
def snapshot(ds, tag="1.0.1"):
    """{filename: file record} of an OpenNeuro snapshot."""
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }' % (ds, tag)
    r = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                               {"Content-Type": "application/json"})
    return {f["filename"]: f for f in json.load(urllib.request.urlopen(r, timeout=120))["data"]["snapshot"]["files"]}


def fetch(url, tries=4):
    for i in range(tries):
        try:
            return urllib.request.urlopen(url, timeout=180).read()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(3 * (i + 1))


def load_eeg(url, names, sfreq):
    """The 60 EEG channels (microvolts) of a BrainVision file (64 channels, float32, one channel after another), at 250 Hz.
    M2, VEOG, ECG and Misc are left out: they are not in the supplement's lists of the 60 channels."""
    x = np.frombuffer(fetch(url), "<f4").reshape(64, -1)[:60]
    x = x - x.mean(1, keepdims=True)
    down = int(round(sfreq / FS))
    x = ss.resample_poly(x, 1, down, axis=1).astype(float)      # anti-aliased decimation
    return x, [NAMES.get(n, n) for n in names[:60]]


# ---------------------------------------------------------------- preprocessing
def _interp_matrix(pos_from, pos_to):
    from mne.channels.interpolation import _make_interpolation_matrix
    return _make_interpolation_matrix(pos_from, pos_to)          # spherical splines


def bad_channels(x, pos, rng, corr=0.6, line=5.0, flat=5.0):
    """Flat for more than 5 s, line noise above 5 SD, or correlation below 0.6 with the value predicted from other channels
    [Methods, Preprocessing]. The last follows clean_rawdata's clean_channels [default]: RANSAC prediction from 50 random
    quarters of the channels, 5 s windows, bad in more than 40% of them."""
    n, T = x.shape
    bad = np.zeros(n, bool)
    for c in range(n):                                            # flat line
        run = np.diff(np.flatnonzero(np.r_[True, np.abs(np.diff(x[c])) > 1e-8, True]))
        bad[c] = run.max() > flat * FS
    flatline = bad.copy()
    b, a = ss.butter(4, 45 / (FS / 2))                           # line noise: what is above 45 Hz over what is below
    lo = ss.filtfilt(b, a, x, axis=1)
    hi = x - lo
    mad = lambda v: np.median(np.abs(v - np.median(v, -1, keepdims=True)), -1)
    ok = ~bad
    r = np.zeros(n); r[ok] = mad(hi[ok]) / mad(lo[ok])
    z = (r - np.median(r[ok])) / (1.4826 * mad(r[ok]) + 1e-12)
    noisy = ok & (z > line)
    ok &= ~noisy
    idx = np.flatnonzero(ok); W = 5 * FS; nw = T // W
    sub = max(3, int(round(0.25 * len(idx))))
    P = np.zeros((50, len(idx), len(idx)))
    for k in range(50):
        s = rng.choice(len(idx), sub, replace=False)
        P[k][:, s] = _interp_matrix(pos[idx[s]], pos[idx])
    c = np.zeros((nw, len(idx)))
    for w in range(nw):
        d = lo[idx, w * W:(w + 1) * W]
        y = np.sort(P @ d, axis=0)[25]
        c[w] = (d * y).sum(1) / np.sqrt((d ** 2).sum(1) * (y ** 2).sum(1) + 1e-12)
    low = np.zeros(n, bool); low[idx] = (c < corr).mean(0) > 0.4
    return flatline, noisy, low


def asr(x):
    """Artifact subspace reconstruction, burst criterion 20 [O2, default]."""
    from asrpy.asr import asr_calibrate, asr_process, clean_windows
    from asrpy.asr_utils import yulewalk
    f = np.array([0, 2, 3, 13, 16, 40, min(80.0, FS / 2 - 1), FS / 2]) * 2 / FS
    B, A = yulewalk(8, f, np.array([3, .75, .33, .33, 1, 1, 3, 3]))
    clean, _ = clean_windows(x, sfreq=FS, win_len=0.5, win_overlap=0.66, max_bad_chans=0.1)
    M, T = asr_calibrate(clean, sfreq=FS, cutoff=20, ab=(A, B))
    la = int(FS * 0.25)
    y = asr_process(np.concatenate([x, np.zeros((len(x), la))], 1), FS, M, T, 0.5, 0.25, 32, 0.66, (A, B), None, None, None,
                    None, False, "euclid", 3)
    return y[:, la:]


def clean_window_mask(x):
    """clean_rawdata's final step [O2, reading (b), default]: drop 1 s windows where more than 25% of channels exceed 7 SD."""
    from asrpy.asr import clean_windows
    _, m = clean_windows(x, sfreq=FS, win_len=1.0, win_overlap=0.66, max_bad_chans=0.25, zthresholds=(-np.inf, 7))
    return np.asarray(m).ravel().astype(bool)


def ica_reject(x, info, seed, rules):
    """PICARD ICA, ICLabel, and removal of non-brain components [Methods, Preprocessing]; {rule: (cleaned data, kept, n)}.
    rule 'argmax' [O1 a]: the most probable class is not Brain. rule 'flag' [O1 b]: muscle or eye at 0.9 or more."""
    from picard import picard
    from mne_icalabel.iclabel import iclabel_label_components
    import mne
    c = x - x.mean(1, keepdims=True)
    ev, V = np.linalg.eigh(c @ c.T / c.shape[1])
    keep = ev > ev.max() * 1e-7                                   # the data lose rank at each rejection
    ev, V = ev[keep], V[:, keep]
    K = (V / np.sqrt(ev)).T; Kinv = V * np.sqrt(ev)
    _, W, _ = picard(K @ c, ortho=False, extended=False, whiten=False, centering=False, max_iter=300, tol=1e-4,
                     random_state=seed, w_init=np.eye(len(ev)))    # the PICARD plug-in's standard mode
    raw = mne.io.RawArray(c * 1e-6, info, verbose=False)
    n = len(ev)
    ica = mne.preprocessing.ICA(n, method="picard", fit_params=dict(ortho=False))
    # hand the decomposition to MNE's container so that ICLabel's features come from it
    ica.info = info; ica.ch_names = info["ch_names"]; ica.pre_whitener_ = np.ones((len(c), 1)) * 1e-6
    ica.n_components_ = n; ica.pca_mean_ = None
    ica.pca_components_ = V.T; ica.pca_explained_variance_ = ev; ica.n_samples_ = c.shape[1]
    ica.unmixing_matrix_ = W / np.sqrt(ev); ica.mixing_matrix_ = np.linalg.inv(ica.unmixing_matrix_)
    ica.current_fit = "raw"; ica._ica_names = [f"ICA{i:03d}" for i in range(n)]; ica.exclude = []
    ica.reject_ = None; ica.labels_ = {}; ica.n_iter_ = 1
    p = iclabel_label_components(raw, ica, inplace=False, backend="onnx")
    U = W @ K; Ainv = Kinv @ np.linalg.inv(W)
    out = {}
    for rule in rules:
        good = p.argmax(1) == 0 if rule == "argmax" else ~((p[:, 1] >= 0.9) | (p[:, 2] >= 0.9))
        if good.sum() < 2:
            good[np.argsort(-p[:, 0])[:2]] = True
        out[rule] = (Ainv[:, good] @ (U[good] @ c), int(good.sum()), n)
    return out


def preprocess(x, names, montage_pos, seed, rules=("argmax", "flag")):
    """{rule: 60-channel cleaned data} and a log. Order as in the Methods: high-pass, channels, line noise, ASR, ICA, ICLabel,
    interpolation, average reference, second ICA and ICLabel."""
    import mne
    mne.set_log_level("ERROR"); warnings.filterwarnings("ignore")
    rng = np.random.default_rng(seed)
    log = {}
    pos = np.array([montage_pos[n] for n in names]); upos = pos / np.linalg.norm(pos, axis=1, keepdims=True)
    taps = ss.firwin(825 + 1 - 825 % 2 + 1 if False else 825, 1.0, pass_zero=False, fs=FS)     # 1 Hz high-pass, zero phase
    x = ss.fftconvolve(np.pad(x, ((0, 0), (412, 412)), mode="reflect"), taps[None], mode="valid", axes=1)
    flat, noisy, low = bad_channels(x, upos, rng)
    for f0 in (60, 120):                                          # line noise and its harmonic below 125 Hz
        b, a = ss.iirnotch(f0, 30, FS); x = ss.filtfilt(b, a, x, axis=1)
    bad = flat | noisy | low
    log.update(flat=[names[i] for i in np.flatnonzero(flat)], noisy=[names[i] for i in np.flatnonzero(noisy)],
               lowcorr=[names[i] for i in np.flatnonzero(low)])
    g = np.flatnonzero(~bad)
    y = asr(x[g])
    log["asr_changed"] = float((np.abs(y - x[g]).max(0) > 1e-3).mean())
    mask = clean_window_mask(y); log["windows_kept"] = float(mask.mean())
    mk = lambda nm: _info(nm, montage_pos)
    first = ica_reject(y, mk([names[i] for i in g]), seed, rules)
    out = {}
    for rule in rules:
        z, k1, n1 = first[rule]
        full = np.zeros((60, z.shape[1])); full[g] = z
        if bad.any():
            full[bad] = _interp_matrix(upos[g], upos[bad]) @ z
        full -= full.mean(0)
        z2, k2, n2 = ica_reject(full, mk(names), seed + 1, (rule,))[rule]
        out[rule] = z2 - z2.mean(0)
        log[rule] = (k1, n1, k2, n2)
    return out, mask, log


def _info(names, montage_pos):
    import mne
    info = mne.create_info(list(names), FS, "eeg")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        info.set_montage(mne.channels.make_dig_montage({n: montage_pos[n] for n in names}, coord_frame="head"))
    return info


# ---------------------------------------------------------------- connectivity
@numba.njit(fastmath=True, cache=False)
def _wpli(re, im, half, nwin, ii, jj):
    """wPLI of every pair in windows of two half-blocks: |sum Im(S)| / sum |Im(S)| over the window's samples."""
    P = len(ii); out = np.zeros((nwin, P), np.float32)
    nb = nwin + 1
    num = np.zeros(nb); den = np.zeros(nb)
    for p in range(P):
        a, b = ii[p], jj[p]
        for k in range(nb):
            s = 0.0; d = 0.0
            for t in range(k * half, (k + 1) * half):
                v = im[a, t] * re[b, t] - re[a, t] * im[b, t]
                s += v; d += abs(v)
            num[k] = s; den[k] = d
        for w in range(nwin):
            dd = den[w] + den[w + 1]
            out[w, p] = abs(num[w] + num[w + 1]) / dd if dd > 0 else 0.0
    return out


def wpli_hilbert(roi):
    """[O4 a] band-pass 7-13 Hz (zero-phase FIR, [standard]) and Hilbert transform of the whole recording, then windows."""
    taps = ss.firwin(413, BAND, pass_zero=False, fs=FS)
    f = ss.fftconvolve(np.pad(roi, ((0, 0), (206, 206)), mode="reflect"), taps[None], mode="valid", axes=1)
    h = ss.hilbert(f, axis=1)
    half = int(STEP * FS); nwin = min(NWIN, roi.shape[1] // half - 1)
    return _wpli(h.real.copy(), h.imag.copy(), half, nwin, *TRIL)


def wpli_fourier(roi):
    """[O4 b] cross-spectrum within each window: Hann-tapered Fourier coefficients of the 600 ms window at the bins inside
    7-13 Hz (8.3, 10, 11.7 Hz), wPLI over those bins."""
    half = int(STEP * FS); L = 2 * half; nwin = min(NWIN, roi.shape[1] // half - 1)
    fr = np.fft.rfftfreq(L, 1 / FS); k = np.flatnonzero((fr >= BAND[0]) & (fr <= BAND[1]))
    E = np.hanning(L)[None] * np.exp(-2j * np.pi * fr[k][:, None] * np.arange(L)[None] / FS)
    w = np.lib.stride_tricks.sliding_window_view(roi, L, axis=1)[:, ::half][:, :nwin]
    F = w @ E.T                                                   # roi x window x bin
    S = (F[TRIL[0]] * F[TRIL[1]].conj()).imag                     # pair x window x bin
    return (np.abs(S.sum(-1)) / np.maximum(np.abs(S).sum(-1), 1e-30)).T.astype(np.float32)


# ---------------------------------------------------------------- graph metrics
@numba.njit(fastmath=True, cache=False)
def graph_metrics(V, ii, jj, n):
    """Mean node strength, mean weighted clustering coefficient (geometric mean of triangles) and characteristic path length
    of each matrix given as its lower triangle [Supplement, Appendix 2], as the Brain Connectivity Toolbox's strengths_und,
    clustering_coef_wu and charpath do; lengths are the inverse weights [O5]; no threshold [O5]."""
    out = np.zeros((V.shape[0], 3))
    for m in range(V.shape[0]):
        W = np.zeros((n, n)); D = np.full((n, n), np.inf)
        for p in range(len(ii)):
            w = V[m, p]; a, b = ii[p], jj[p]
            W[a, b] = W[b, a] = w
            if w > 0:
                D[a, b] = D[b, a] = 1.0 / w
        out[m, 0] = W.sum() / n
        C = np.cbrt(W); C2 = C @ C; c = 0.0
        for i in range(n):
            k = 0
            for j in range(n):
                if W[i, j] > 0: k += 1
            if k > 1:
                t = 0.0
                for j in range(n): t += C2[i, j] * C[j, i]
                c += t / (k * (k - 1))
        out[m, 1] = c / n
        for i in range(n): D[i, i] = 0.0
        for k in range(n):
            for i in range(n):
                dik = D[i, k]
                for j in range(n):
                    v = dik + D[k, j]
                    if v < D[i, j]: D[i, j] = v
        out[m, 2] = D.sum() / (n * (n - 1))
    return out
E
cat > $TMPDIR/w/t1.py <<'E'
import sys,time,pickle,resource; sys.path.insert(0,'entries/aubonnet-2026')
import prep,numpy as np,mne
R=pickle.load(open('meta.pkl','rb'))
mp=mne.channels.make_standard_montage('standard_1005').get_positions()['ch_pos']
s=sys.argv[1]; r=[r for r in R if r['s']==s][0]
d=np.load(s+'.npy')[:60]; fs=r['j']['SamplingFrequency']
t=time.time(); d=d-d.mean(1,keepdims=True)
x=prep.ss.resample_poly(d,1,int(round(fs/250)),axis=1).astype(float); names=[prep.NAMES.get(n,n) for n in r['c']['name'][:60]]
print('load',time.time()-t,x.shape,[n for n in names if n not in mp])
import cProfile,pstats
p=cProfile.Profile(); p.enable(); t=time.time()
o,m,l=prep.preprocess(x,names,mp,1); p.disable(); print('prep',time.time()-t,l)
pstats.Stats(p).sort_stats('cumtime').print_stats(25)
for k in o: print(k,o[k].std(),x.std())
pickle.dump((o,names),open(s+'.prep.pkl','wb'))
t=time.time(); w=prep.wpli_hilbert(np.random.randn(68,75000).cumsum(1)); print('wpli',time.time()-t,w.shape,w.mean()); t=time.time(); g=prep.graph_metrics(w.astype(float),*prep.TRIL,68); print('graph',time.time()-t,g[0])
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
cd $TMPDIR/w; for s in sub-1448 sub-2581A; do timeout 600 $TMPDIR/v/bin/python t1.py $s > $s.log 2>&1 & done; wait; cut -c1-150 sub-1448.log | head -60; grep -v "^ " sub-2581A.log | head -30
```

```
/tmp/claude-1001/w/t1.py:4: FutureWarning: Montage name 'standard_1005' is deprecated and will be removed in MNE 1.14. Use 'colin27_1005' instead.
  mp=mne.channels.make_standard_montage('standard_1005').get_positions()['ch_pos']
load 0.236907958984375 (60, 76500) ['FPz']
Traceback (most recent call last):
  File "/tmp/claude-1001/w/t1.py", line 12, in <module>
    o,m,l=prep.preprocess(x,names,mp,1); p.disable(); print('prep',time.time()-t,l)
          ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^
  File "entries/aubonnet-2026/prep.py", line 156, in preprocess
    pos = np.array([montage_pos[n] for n in names]); upos = pos / np.linalg.norm(pos, axis=1, keepdims=True)
                    ~~~~~~~~~~~^^^
KeyError: 'FPz'
/tmp/claude-1001/w/t1.py:4: FutureWarning: Montage name 'standard_1005' is deprecated and will be removed in MNE 1.14. Use 'colin27_1005' instead.
load 0.8713645935058594 (60, 75375) []
Traceback (most recent call last):
TypeError: only 0-dimensional arrays can be converted to Python scalars
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > demo.py <<'E'
import pickle,pandas as pd,numpy as np
from scipy import stats
pd.set_option('display.width',250,'display.max_columns',50,'display.max_rows',200)
T=[]
for d in ['ds003944','ds003947']:
    U={x['filename']:x for x in pickle.load(open(d+'.pkl','rb'))}
    p=pd.read_csv(U['participants.tsv']['urls'][0],sep='\t')
    for n in ['matrics','wasi','saps','sans','gafgas','medication']:
        q=pd.read_csv(U[f'phenotype/{n}.tsv']['urls'][0],sep='\t'); p=p.merge(q,on='participant_id',how='left')
    if d=='ds003944':
        import urllib.request
        for n in ['saps','sans','medication','gafgas']: print(n,urllib.request.urlopen(U[f'phenotype/{n}.json']['urls'][0]).read().decode()[:3500])
    p['ds']=d; T.append(p)
p=pd.concat(T,ignore_index=True); p.to_pickle('demo.pkl')
p['base']=p.participant_id.str.rstrip('A')
dup=p[p.base.duplicated(keep=False)].sort_values('base')
c=['participant_id','type','age','CPZ_at_scan','GAS','OVERALLTSCR','SOCCOGTSCR','FULL2IQ','SANS_Q1','SAPS_Q1']; print(dup[c].to_string())
F=p[p.type=='Psychosis']; print(p.type.value_counts(), F.CPZ_at_scan.describe(), (F.CPZ_at_scan>0).sum(),F.CPZ_at_scan.isna().sum(),(F.CPZ_at_scan==0).sum())
print(p[['GAS','OVERALLTSCR','FULL2IQ','SANS_Q1','SAPS_Q1']].isna().groupby(p.type).sum())
E
$TMPDIR/v/bin/python demo.py
```

```
saps {
    "participant_id": {
      "LongName": "Participant identifier",
      "Description": "Unique participant identifier"
    },
    "SAPS_Q1": {
      "Description": "Scale for Assessment of Positive Symptoms (SAPS) - Q1 Auditory Hallucinations (Hallucinations section)",
      "Levels": {
        "0": "none",
        "1": "questionable",
        "2": "mild",
        "3": "moderate",
        "4": "marked",
        "5": "severe"
      }
    },
    "SAPS_Q2": {
      "Description": "Scale for Assessment of Positive Symptoms (SAPS) - Q2 Voices Commenting (Hallucinations section)",
      "Levels": {
        "0": "none",
[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "TypeError" -B14 $TMPDIR/w/sub-2581A.log | cut -c1-170; cd entries/aubonnet-2026; python3 - <<'E'
s=open('prep.py').read()
s=s.replace('ss.firwin(825 + 1 - 825 % 2 + 1 if False else 825, 1.0','ss.firwin(825, 1.0').replace('"FP2": "Fp2",','"FP2": "Fp2", "FPz": "Fpz",')
open('prep.py','w').write(s)
E
sed -i 's/standard_1005/colin27_1005/' $TMPDIR/w/t1.py
sed -n '/^def clean_windows/,/"""$/p' $TMPDIR/v/lib/python3.13/site-packages/asrpy/asr.py | head -20; grep -n "def \|return " $TMPDIR/v/lib/python3.13/site-packages/asrpy/asr.py
cat > $TMPDIR/w/score.py <<'E'
import pandas as pd,numpy as np
p=pd.read_pickle('demo.pkl'); p['base']=p.participant_id.str.rstrip('A'); p=p.drop_duplicates('base'); F=p[p.type=='Psychosis'].copy()
S=lambda n,a,b:F[[f'{n}_Q{i}' for i in range(a,b+1)]].sum(axis=1,min_count=1)
print(F[F.CPZ_at_scan.isna()|F.SANS_Q1.isna()|F.GAS.isna()][['participant_id','CPZ_at_scan','SANS_Q1','SAPS_Q1','GAS','OVERALLTSCR']])
secs={'HALL':('SAPS',1,7),'DELU':('SAPS',8,20),'BIZB':('SAPS',21,25),'PFTD':('SAPS',26,34),'AFB':('SANS',1,7),'ALO':('SANS',8,13),'AVA':('SANS',14,17),'ANA':('SANS',18,22),'ATT':('SANS',23,25)}
import json,urllib.request,pickle
U={x['filename']:x for x in pickle.load(open('ds003944.pkl','rb'))}
for n in ['saps','sans']:
    j=json.loads(urllib.request.urlopen(U[f'phenotype/{n}.json']['urls'][0]).read())
    print([v['Description'].split(' - ')[1] for k,v in j.items() if 'Q' in k])
m=F.CPZ_at_scan>0
for k,(n,a,b) in secs.items():
    for nm,x in [('all',S(n,a,b)),('noglobal',S(n,a,b-1))]:
        print(k,nm,'mean %.1f (%g-%g, %.1f)'%(x.mean(),x.min(),x.max(),x.std()),'n',x.notna().sum(),'med %.1f +%d/%d unm %.1f +%d/%d'%(x[m].mean(),(x[m]>0).sum(),(x[m]==0).sum(),x[~m].mean(),(x[~m]>0).sum(),(x[~m]==0).sum()))
E
cd $TMPDIR/w; $TMPDIR/v/bin/python score.py
```

```
9-    y = asr(x[g])
10-  File "entries/aubonnet-2026/prep.py", line 100, in asr
11-    clean, _ = clean_windows(x, sfreq=FS, win_len=0.5, win_overlap=0.66, max_bad_chans=0.1)
12-               ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
13-  File "/tmp/claude-1001/v/lib/python3.13/site-packages/asrpy/asr.py", line 746, in clean_windows
14-    mu, sig, alpha, beta = fit_eeg_distribution(
15-                           ~~~~~~~~~~~~~~~~~~~~^
16-        Y, min_clean_fraction, max_dropout_fraction, truncate_quant,
17-        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
18-        step_sizes, shape_range)
19-        ^^^^^^^^^^^^^^^^^^^^^^^^
20-  File "/tmp/claude-1001/v/lib/python3.13/site-packages/asrpy/asr_utils.py", line 107, in fit_eeg_distribution
21-    rows = np.arange(0, int(np.round(n * max_width)))
22-                        ~~~^^^^^^^^^^^^^^^^^^^^^^^^^
23:TypeError: only 0-dimensional arrays can be converted to Python scalars
def clean_windows(X, sfreq, max_bad_chans=0.2, zthresholds=[-3.5, 5],
                  win_len=.5, win_overlap=0.66, min_clean_fraction=0.25,
                  max_dropout_fraction=0.1):
    """Remove periods with abnormally high-power content from continuous data.

[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
uv pip install -q -p $TMPDIR/v/bin/python "numpy<2.5"; cd $TMPDIR/w; for s in sub-1448 sub-2581A; do timeout 600 $TMPDIR/v/bin/python t1.py $s > $s.log 2>&1 & done; 
cat >> score.py <<'E'
print('-----')
for k,a,b in [('AFB',1,8),('ALO',9,13)]:
    x=S('SANS',a,b).fillna(0); print(k,x.mean(),x.max(),x[m].mean(),x[~m].mean(),(x[m]>0).sum(),(x[~m]>0).sum())
for k,(n,a,b) in secs.items():
    x=S(n,a,b).fillna(0); print(k,round(x.mean(),2),round(x[m].mean(),2),round(x[~m].mean(),2),(x[m]>0).sum(),(x[~m]>0).sum())
print('GAS',F.GAS.mean(),F.GAS[m].mean(),F.GAS[~m].mean(),F.GAS.fillna(0).mean(),F.GAS[m].fillna(0).mean())
for c,_ in [('GAS',0),('OVERALLTSCR',0),('SOCCOGTSCR',0),('ATT_VIGTSCR',0),('FULL2IQ',0),('MATRIX_TS',0),('VOCAB_TS',0),('RPSTSCR',0)]:
    C=p[p.type=='Control'][c]; print(c,F[c].mean().round(2),F[c].min(),F[c].max(),F[c].std().round(2),F[c].isna().sum(),'CTR',C.mean().round(2),C.std().round(2),C.isna().sum())
E
$TMPDIR/v/bin/python score.py 2>&1| sed -n '/-----/,$p'; wait; cut -c1-150 sub-1448.log | head -60; grep -v "^ " sub-2581A.log | head -30; date -u
```

```
-----
AFB 8.935897435897436 29.0 9.196078431372548 8.444444444444445 42 22
ALO 3.217948717948718 12.0 3.411764705882353 2.8518518518518516 35 16
HALL 6.19 5.29 7.89 35 22
DELU 10.83 10.39 11.67 49 26
BIZB 2.22 2.02 2.59 25 18
PFTD 3.53 3.59 3.41 29 10
AFB 8.49 8.76 7.96 41 22
ALO 3.67 3.84 3.33 36 16
AVA 6.96 7.0 6.89 47 22
ANA 8.27 8.08 8.63 42 22
ATT 3.71 3.94 3.26 40 17
GAS 48.48684210526316 51.08 43.5 47.243589743589745 50.07843137254902
GAS 48.49 23.0 90.0 15.02 2 CTR 86.21 4.44 46
OVERALLTSCR 36.75 1.0 65.0 14.3 2 CTR 50.1 7.98 0
SOCCOGTSCR 44.53 11.0 66.0 11.91 1 CTR 54.1 7.61 0
ATT_VIGTSCR 38.41 11.0 60.0 11.84 2 CTR 47.28 8.55 0
FULL2IQ 105.4 75 132 13.82 0 CTR 109.38 9.25 0
MATRIX_TS 54.08 32 68 8.81 0 CTR 58.72 5.36 0
VOCAB_TS 51.79 32 73 9.81 0 CTR 52.08 7.37 0
[... 27 more lines not kept]
```

**Agent**

The scores match Tables S1 and S2 to the printed digit, once SANS item 8 counts as affective flattening and missing scales count as zero. The ASR package still fails, so I'm looking at why.

**Agent calls Bash**

```bash
sed -n 60,160p $TMPDIR/v/lib/python3.13/site-packages/asrpy/asr_utils.py; sed -n 715,790p $TMPDIR/v/lib/python3.13/site-packages/asrpy/asr.py; $TMPDIR/v/bin/python -c "import numpy;print(numpy.__version__)"
```

```
the second value is the stepping over possible scales (i.e., clean-
        data quantiles) (default=[0.01, 0.01]).
    beta : array
        Range that the clean EEG distribution's shape parameter beta may take.

    Returns
    -------
    mu : array
        Estimated mean of the clean EEG distribution.
    sig : array
        Estimated standard deviation of the clean EEG distribution.
    alpha : float
        Estimated scale parameter of the generalized Gaussian clean EEG
        distribution.
    beta : float
        Estimated shape parameter of the generalized Gaussian clean EEG
        distribution.

    """
    # sort data so we can access quantiles directly
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
uv pip install -q -p $TMPDIR/v/bin/python "numpy<2.4"; cd $TMPDIR/w; export HOME=$TMPDIR/home; for s in sub-1448 sub-2581A; do timeout 600 $TMPDIR/v/bin/python t1.py $s > $s.log 2>&1 & done; wait; cut -c1-150 sub-1448.log | grep -v Deprec | head -60; grep -v "^ " sub-2581A.log | grep "load\|prep\|argmax\|flag\|wpli\|graph\|^[0-9]" | head -30; date -u
```

```
[0;93m2027-01-01 09:42:51.212134664 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNX
load 0.23723673820495605 (60, 76500) []
prep 45.3852961063385 {'flat': [], 'noisy': ['P1', 'Pz', 'P2'], 'lowcorr': [], 'asr_changed': 0.03333333333333333, 'windows_kept': 0.9737254901960785,
         20917175 function calls (20549336 primitive calls) in 44.505 seconds

   Ordered by: cumulative time
   List reduced from 5824 to 25 due to restriction <25>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
       34    0.019    0.001   31.177    0.917 /tmp/claude-1001/v/lib/python3.13/site-packages/matplotlib/font_manager.py:424(ttfFontProperty)
        3    0.032    0.011   20.449    6.816 /tmp/claude-1001/v/lib/python3.13/site-packages/picard/solver.py:16(picard)
        3    6.078    2.026   20.397    6.799 /tmp/claude-1001/v/lib/python3.13/site-packages/picard/_core_picard.py:13(core_picard)
       94    0.001    0.000   16.496    0.175 /tmp/claude-1001/v/lib/python3.13/site-packages/matplotlib/font_manager.py:1269(addfont)
       33    0.001    0.000   15.689    0.475 /tmp/claude-1001/v/lib/python3.13/site-packages/matplotlib/font_manager.py:552(_get_font_alt_names)
      213    4.961    0.023   10.464    0.049 /tmp/claude-1001/v/lib/python3.13/site-packages/picard/_core_picard.py:195(_line_search)
        1    0.006    0.006   10.273   10.273 entries/aubonnet-2026/prep.py:94(asr)
        3    0.000    0.000    8.042    2.681 /tmp/claude-1001/v/lib/python3.13/site-packages/onnxruntime/capi/onnxruntime_inference_collection.py:634
        3    0.002    0.001    7.947    2.649 /tmp/claude-1001/v/lib/python3.13/site-packages/mne_icalabel/iclabel/features.py:25(get_iclabel_features
        3    0.003    0.001    6.491    2.164 /tmp/claude-1001/v/lib/python3.13/site-packages/mne_icalabel/iclabel/features.py:198(_eeg_topoplot)
      136    0.007    0.000    6.444    0.047 /tmp/claude-1001/v/lib/pytho
[... 30 more lines not kept]
```

**Agent**

Preprocessing works at about 25 to 40 s per recording. It peaks at 4.4 GB each, so I'll cut that before running four at once. In parallel I'm testing the OpenMEEG head model at two mesh sizes.

**Agent calls Bash**

```bash
cat > entries/aubonnet-2026/source.py <<'E'
"""Head model and inverse operator on a template head, giving one 68 x 60 matrix per channel array.

Outside input: MNE's fsaverage template (surfaces, three-shell boundary meshes, Desikan-Killiany labels), fetched by
mne.datasets.fetch_fsaverage from osf.io/3bxqt (version 2) and osf.io/7ve8g (version 4) with MNE's own checksums. The paper used
Brainstorm's "standard template MRI" [Methods, Source Estimation], without naming it.
"""
import prep                                                       # sets the thread limits first
import tempfile, pathlib
import numpy as np


def roi_operators(arrays, montage_pos, ico=4, snr=3.0, subjects_dir=None):
    """{array: {'flip': W, 'mean': W}}, labels. W (68 x 60) turns average-referenced EEG into 68 region signals.
    Three-shell OpenMEEG model [Methods, Source Estimation], conductivities 1 : 0.0125 : 1 (Brainstorm's default); eLORETA
    [Methods]; sources constrained to the cortical normal [O3, Brainstorm's default]; identity noise covariance and
    regularisation 1/9 (SNR 3) [O3, default]. 'flip' is the sign-aligned mean over the region's sources [O3 a], 'mean' the
    plain mean [O3 b]. fsaverage's ico-5 surface has 20484 sources, where the paper has 15,000 [standard]."""
    import mne
    mne.set_log_level("ERROR")
    sd = pathlib.Path(subjects_dir or tempfile.mkdtemp())
    mne.datasets.fetch_fsaverage(subjects_dir=sd)
    b = sd / "fsaverage" / "bem"
    bem = mne.make_bem_solution(mne.make_bem_model("fsaverage", ico=ico, conductivity=(1.0, 0.0125, 1.0), subjects_dir=sd),
                                solver="openmeeg")
    src = mne.read_source_spaces(b / "fsaverage-ico-5-src.fif")
    labels = [l for l in mne.read_labels_from_annot("fsaverage", "aparc", subjects_dir=sd) if "unknown" not in l.name]
    out = {}
    for key, names in arrays.items():
        info = prep._info(names, montage_pos)
        # colin27_1005 positions are in the template's MRI frame; "fsaverage" is MNE's stored alignment for them
        info = mne.create_info(list(names), prep.FS, "eeg").set_montage("colin27_1005")
        fwd = mne.make_forward_solution(info, trans="fsaverage", src=src, bem=bem, eeg=True, meg=False, mindist=5.0)
        fwd = mne.convert_forward_solution(fwd, surf_ori=True, force_fixed=True, use_cps=True)
        raw = mne.io.RawArray(np.eye(60), info, first_samp=0)
        raw.set_eeg_reference("average", projection=True)
        cov = mne.make_ad_hoc_cov(raw.info, std=dict(eeg=1.0))
        inv = mne.minimum_norm.make_inverse_operator(raw.info, fwd, cov, fixed=True, depth=None)
        stc = mne.minimum_norm.apply_inverse_raw(raw, inv, 1.0 / snr ** 2, method="eLORETA", pick_ori=None)
        kw = dict(labels=labels, src=inv["src"], return_generator=False)
        out[key] = {"flip": mne.extract_label_time_course(stc, mode="mean_flip", **kw),
                    "mean": mne.extract_label_time_course(stc, mode="mean", **kw)}
        out[key]["nsrc"] = fwd["nsource"]
    return out, [l.name for l in labels]
E
sed -i 's/None, False, "euclid", 3)/None, False, "euclid", 15)/' entries/aubonnet-2026/prep.py
cd $TMPDIR/w; export HOME=$TMPDIR/home
cat > t2.py <<'E'
import sys,time,pickle,resource; sys.path.insert(0,'entries/aubonnet-2026')
import source,prep,mne,numpy as np
R=pickle.load(open('meta.pkl','rb')); mp=mne.channels.make_standard_montage('colin27_1005').get_positions()['ch_pos']
ar={}
for r in R: ar.setdefault(r['d'],[prep.NAMES.get(n,n) for n in r['c']['name'][:60]])
t=time.time(); o,l=source.roi_operators(ar,mp,ico=int(sys.argv[1]),subjects_dir='fs'); print(sys.argv[1],time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump((o,l),open(f'W{sys.argv[1]}.pkl','wb')); print({k:(v['flip'].shape,v['nsrc'],np.linalg.matrix_rank(v['flip'])) for k,v in o.items()},l[:4])
E
(OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3 timeout 300 $TMPDIR/v/bin/python t2.py 4 > t2_4.log 2>&1)& (OMP_NUM_THREADS=1 timeout 100 $TMPDIR/v/bin/python t2.py 3 > t2_3.log 2>&1)& wait; grep -v "Warn\|warn" t2_4.log | tail -5; tail -5 t2_3.log
$TMPDIR/v/bin/python -c "
import pickle,numpy as np
a=pickle.load(open('W4.pkl','rb'))[0];b=pickle.load(open('W3.pkl','rb'))[0]
for k in a:
  for m in ['flip','mean']: print(k,m,np.median([np.corrcoef(x,y)[0,1] for x,y in zip(a[k][m],b[k][m])]))"; date -u
```

```
~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/mne/utils/check.py", line 1339, in _import_nibabel
    raise exp.__class__(f"nibabel is required to {why}, got:\n{exp}") from None
ModuleNotFoundError: nibabel is required to read surface geometry, got:
No module named 'nibabel'
    ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/mne/utils/check.py", line 1339, in _import_nibabel
    raise exp.__class__(f"nibabel is required to {why}, got:\n{exp}") from None
ModuleNotFoundError: nibabel is required to read surface geometry, got:
No module named 'nibabel'
Traceback (most recent call last):
  File "<string>", line 3, in <module>
    a=pickle.load(open('W4.pkl','rb'))[0];b=pickle.load(open('W3.pkl','rb'))[0]
                  ~~~~^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'W4.pkl'
Fri Jan  1 09:43:32 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export HOME=$TMPDIR/home; cat > t3.py <<'E'
import sys,time; sys.path.insert(0,'entries/aubonnet-2026')
import prep,numpy as np,mne,pickle,resource
from picard import picard
R=pickle.load(open('meta.pkl','rb')); r=[r for r in R if r['s']=='sub-1448'][0]
mp=mne.channels.make_standard_montage('colin27_1005').get_positions()['ch_pos']
d=np.load('sub-1448.npy')[:60]; d=d-d.mean(1,keepdims=True); x=prep.ss.resample_poly(d,1,4,axis=1).astype(float); names=[prep.NAMES.get(n,n) for n in r['c']['name'][:60]]
t=time.time(); o,m,l=prep.preprocess(x,names,mp,1); print('prep',time.time()-t,l,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
y=x-x.mean(1,keepdims=True); y=prep.ss.detrend(y); ev,V=np.linalg.eigh(np.cov(y)); z=(V/np.sqrt(ev)).T@y
for tol in (1e-4,1e-6):
    t=time.time(); _,W,_,n=picard(z,ortho=False,extended=False,whiten=False,centering=False,max_iter=300,tol=tol,w_init=np.eye(60),return_n_iter=True); print(tol,n,time.time()-t)
E
$TMPDIR/v/bin/python t3.py 2>&1 | grep -v onnx | tail -4
```

```
prep 34.80578851699829 {'flat': [], 'noisy': ['P1', 'Pz', 'P2'], 'lowcorr': [], 'asr_changed': 0.033751633986928105, 'windows_kept': 0.9682352941176471, 'argmax': (26, 57, 24, 26), 'flag': (52, 57, 52, 52)} 1.303048
0.0001 139 14.803637266159058
1e-06 163 16.970396995544434
Shell cwd was reset to
```

**Agent**

Memory is down to 1.3 GB per recording and PICARD converges. The head model only needs `nibabel`.

**Agent calls Bash**

```bash
uv pip install -q -p $TMPDIR/v/bin/python nibabel; cd $TMPDIR/w; export HOME=$TMPDIR/home
(OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3 timeout 300 $TMPDIR/v/bin/python t2.py 4 > t2_4.log 2>&1)& (OMP_NUM_THREADS=1 timeout 200 $TMPDIR/v/bin/python t2.py 3 > t2_3.log 2>&1)& wait; grep -v "Warn\|warn" t2_4.log | tail -4; tail -4 t2_3.log
$TMPDIR/v/bin/python -c "
import pickle,numpy as np
a=pickle.load(open('W4.pkl','rb'))[0];b=pickle.load(open('W3.pkl','rb'))[0]
for k in a:
  for m in ['flip','mean']: print(k,m,np.median([np.corrcoef(x,y)[0,1] for x,y in zip(a[k][m],b[k][m])]), np.abs(a[k][m]).mean())"; date -u
```

```
Traceback (most recent call last):
  File "<string>", line 3, in <module>
    a=pickle.load(open('W4.pkl','rb'))[0];b=pickle.load(open('W3.pkl','rb'))[0]
                  ~~~~^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'W4.pkl'
Fri Jan  1 09:49:48 UTC 2027
Shell cwd was reset to
```

**Agent**

Both head models timed out, even the small mesh, so I'm timing each stage on fewer sources.

**Agent calls Bash**

```bash
cd $TMPDIR/w; export HOME=$TMPDIR/home; cat > t4.py <<'E'
import sys,time,faulthandler; faulthandler.dump_traceback_later(50,exit=True)
sys.path.insert(0,'entries/aubonnet-2026')
import mne,numpy as np,prep
ico=int(sys.argv[1]); step=int(sys.argv[2]); t=time.time()
def T(m):
    global t; print(m,round(time.time()-t,1),flush=True); t=time.time()
mod=mne.make_bem_model("fsaverage",ico=ico,conductivity=(1.,.0125,1.),subjects_dir='fs'); T('model')
bem=mne.make_bem_solution(mod,solver='openmeeg'); T('sol')
src=mne.read_source_spaces('fs/fsaverage/bem/fsaverage-ico-5-src.fif')
pos=dict(rr=np.concatenate([s['rr'][s['vertno']][::step] for s in src]),nn=np.concatenate([s['nn'][s['vertno']][::step] for s in src]))
sp=mne.setup_volume_source_space(pos=pos); T('src %d'%len(pos['rr']))
info=mne.create_info([n for n in ['Fz','Cz','Pz','Oz','C3','C4']],250,'eeg').set_montage('colin27_1005')
f=mne.make_forward_solution(info,trans='fsaverage',src=sp,bem=bem,meg=False,mindist=0); T('fwd')
E
for a in "3 100" "3 20" "4 100"; do (timeout 60 $TMPDIR/v/bin/python t4.py $a > "t4_${a// /_}.log" 2>&1)& done; wait; for f in t4_*.log; do echo "== $f"; grep -v "^ *Warn" $f | grep "^model\|^sol\|^src\|^fwd\|File" | head -14; done; ls $TMPDIR/v/lib/python3.13/site-packages/openmeeg | head -30
```

```
== t4_3_100.log
model 0.8
sol 27.2
src 206 0.0
fwd 1.6
== t4_3_20.log
model 1.2
sol 39.4
src 1026 0.0
fwd 6.2
== t4_4_100.log
model 1.9
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/openmeeg/_openmeeg_wrapper.py", line 4122 in HeadMat
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/mne/bem.py", line 389 in _fwd_bem_openmeeg_solution
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/mne/bem.py", line 445 in make_bem_solution
  File "<decorator-gen-34>", line 12 in make_bem_solution
  File "/tmp/claude-1001/w/t4.py", line 8 in <module>
__init__.py
__pycache__
_distributor_init.py
[... 12 more lines not kept]
```

**Agent**

The cost is manageable: about 6 ms per source at the 642-vertex mesh. I'll compute one forward model for both arrays together, using four threads, and check it against MNE's own 2562-vertex solution.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/aubonnet-2026/source.py'; s=open(p).read()
a=s.index('    out = {}\n    for key, names'); 
s=s[:a]+'''    union = sorted({n for names in arrays.values() for n in names})
    # colin27_1005 positions are in the template's MRI frame; "fsaverage" is MNE's stored alignment for them
    mk = lambda nm: mne.create_info(list(nm), prep.FS, "eeg").set_montage("colin27_1005")
    fwd_all = mne.make_forward_solution(mk(union), trans="fsaverage", src=src, bem=bem, eeg=True, meg=False, mindist=5.0)
    out = {}
    for key, names in arrays.items():
        info = mk(names)
        fwd = mne.pick_channels_forward(fwd_all, names, ordered=True)
        fwd = mne.convert_forward_solution(fwd, surf_ori=True, force_fixed=True, use_cps=True)
        raw = mne.io.RawArray(np.eye(60), info, first_samp=0)
        raw.set_eeg_reference("average", projection=True)
        cov = mne.make_ad_hoc_cov(raw.info, std=dict(eeg=1.0))
        inv = mne.minimum_norm.make_inverse_operator(raw.info, fwd, cov, fixed=True, depth=None)
        stc = mne.minimum_norm.apply_inverse_raw(raw, inv, 1.0 / snr ** 2, method="eLORETA", pick_ori=None)
        kw = dict(labels=labels, src=inv["src"], return_generator=False)
        out[key] = {"flip": mne.extract_label_time_course(stc, mode="mean_flip", **kw),
                    "mean": mne.extract_label_time_course(stc, mode="mean", **kw), "nsrc": fwd["nsource"]}
    return out, [l.name for l in labels]


def _child(q, *a):
    q.put(roi_operators(*a))


def roi_operators_threaded(arrays, montage_pos, threads=4, **kw):
    """roi_operators in a fresh process that may use `threads` threads (the rest of the entry uses one per process)."""
    import os, multiprocessing as mp
    keys = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS")
    old = {k: os.environ.get(k) for k in keys}
    try:
        os.environ.update({k: str(threads) for k in keys})
        ctx = mp.get_context("spawn"); q = ctx.Queue()
        p = ctx.Process(target=_child, args=(q, arrays, montage_pos)); p.start()
        r = q.get(timeout=1200); p.join()
    finally:
        os.environ.update({k: v for k, v in old.items() if v is not None})
    return r
'''
s=s.replace('ico=4, snr','ico=3, snr').replace('regularisation 1/9 (SNR 3) [O3, default].','regularisation 1/9 (SNR 3) [O3, default]. The boundary meshes have 642 vertices each [standard].').replace('subjects_dir=None):','subjects_dir=None, solver="openmeeg"):')
i=s.index('    bem = mne.make_bem_solution('); j=s.index('    src = mne.read_source_spaces')
s=s[:i]+'''    bem = mne.make_bem_solution(mne.make_bem_model("fsaverage", ico=ico, conductivity=(1.0, 0.0125, 1.0), subjects_dir=sd),
                                solver=solver)
'''+s[j:]
open(p,'w').write(s)
E
cd $TMPDIR/w; export HOME=$TMPDIR/home
sed -i 's/ico=int(sys.argv\[1\])/ico=int(sys.argv[1]),solver=sys.argv[2]/' t2.py
(OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3 timeout 400 $TMPDIR/v/bin/python t2.py 3 openmeeg > t2_3.log 2>&1)& (timeout 400 $TMPDIR/v/bin/python t2.py 4 mne > t2_4.log 2>&1)& wait; tail -4 t2_4.log; tail -4 t2_3.log
$TMPDIR/v/bin/python -c "
import pickle,numpy as np
a=pickle.load(open('W4.pkl','rb'))[0];b=pickle.load(open('W3.pkl','rb'))[0]
for k in a:
  for m in ['flip','mean']: c=[np.corrcoef(x,y)[0,1] for x,y in zip(a[k][m],b[k][m])];print(k,m,np.median(c),min(c), np.abs(a[k][m]).mean(),np.abs(b[k][m]).mean())"; date -u
```

```
4 86.27882242202759 2.177036
{'ds003944': ((68, 60), 20484, np.int64(59)), 'ds003947': ((68, 60), 20484, np.int64(59))} ['bankssts-lh', 'bankssts-rh', 'caudalanteriorcingulate-lh', 'caudalanteriorcingulate-rh']
71 points have been mapped to mesh Head
3 143.3437762260437 2.991656
{'ds003944': ((68, 60), 20484, np.int64(59)), 'ds003947': ((68, 60), 20484, np.int64(59))} ['bankssts-lh', 'bankssts-rh', 'caudalanteriorcingulate-lh', 'caudalanteriorcingulate-rh']
ds003944 flip 0.9997455983666728 0.9990490133033224 8.598214040918862e-07 8.346059059211182e-07
ds003944 mean 0.9997281699629896 0.9990201821641987 5.546395928735831e-07 5.371144299679843e-07
ds003947 flip 0.9997896017831853 0.9989870888613234 8.288297229960731e-07 8.03113788419988e-07
ds003947 mean 0.999773311912112 0.9989568637554647 5.336820225080201e-07 5.164439347889012e-07
Fri Jan  1 09:53:29 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> entries/aubonnet-2026/prep.py <<'E'


# ---------------------------------------------------------------- one recording, every reading
READINGS = {                       # one open detail changed at a time from the main reading
    "main": "non-brain = most probable class, windows kept, sign-aligned mean, band-pass and Hilbert",
    "iclabel_flags": "O1 (b): components removed only when muscle or eye has probability of 0.9 or more",
    "windows_deleted": "O2 (b): bad windows deleted by clean_rawdata's default rule (after cleaning)",
    "plain_mean": "O3 (b): plain mean of the sources of a region",
    "window_spectrum": "O4 (b): cross-spectrum within each window",
}


def process(job):
    """Everything the notebook needs from one recording. job: dict(id, url, names, sfreq, W, pos, seed)."""
    t0 = time.time()
    try:
        x, names = load_eeg(job["url"], job["names"], job["sfreq"])
        t1 = time.time()
        fr, raw_psd = ss.welch(x - x.mean(0), FS, nperseg=2 * FS)
        res = dict(id=job["id"], seconds=x.shape[1] / FS, sd_uV=float(np.median(x.std(1))), load_s=t1 - t0,
                   raw_psd=raw_psd.astype(np.float32), cz=x[names.index("Cz")].astype(np.float32))
        clean, mask, log = preprocess(x, names, job["pos"], job["seed"])
        res["log"] = log; res["clean_psd"] = ss.welch(clean["argmax"], FS, nperseg=2 * FS)[1].astype(np.float32)
        t2 = time.time(); W = job["W"]
        rois = {"main": W["flip"] @ clean["argmax"], "iclabel_flags": W["flip"] @ clean["flag"],
                "plain_mean": W["mean"] @ clean["argmax"]}
        rois["windows_deleted"] = rois["main"][:, mask]
        rois["window_spectrum"] = rois["main"]
        res["V"], res["G"], res["alpha"], res["static"], res["Gstatic"] = {}, {}, {}, {}, {}
        for k in READINGS:
            V = (wpli_fourier if k == "window_spectrum" else wpli_hilbert)(rois[k])
            res["G"][k] = graph_metrics(V.astype(float), *TRIL, NROI).astype(np.float32)
            res["static"][k] = V.mean(0, dtype=float)
            res["Gstatic"][k] = graph_metrics(res["static"][k][None], *TRIL, NROI)[0]
            res["V"][k] = V.astype(np.float16)
            f, p = ss.welch(rois[k], FS, nperseg=2 * FS)          # absolute PSD, 2 s segments with 50% overlap (claims file)
            res["alpha"][k] = p[:, (f >= BAND[0]) & (f <= BAND[1])].mean(1)
        res["times"] = (round(t1 - t0, 1), round(t2 - t1, 1), round(time.time() - t2, 1))
        return res
    except Exception as e:
        import traceback
        return dict(id=job["id"], error=f"{e!r}\n{traceback.format_exc()}")


def run_all(jobs, workers=4):
    """process() over all recordings in `workers` processes (about 1.5 GB each), in the order given."""
    import multiprocessing as mp
    with mp.get_context("spawn").Pool(workers, maxtasksperchild=40) as pool:
        for r in pool.imap(process, jobs, chunksize=1):
            yield r
E
cd $TMPDIR/w; cat > full.py <<'E'
import sys,time,pickle,zlib; sys.path.insert(0,'entries/aubonnet-2026')
import prep,mne,numpy as np
if __name__=='__main__':
    R=pickle.load(open('meta.pkl','rb')); mp=mne.channels.make_standard_montage('colin27_1005').get_positions()['ch_pos']
    W=pickle.load(open('W3.pkl','rb'))[0]; pos={k:np.array(v) for k,v in mp.items()}
    jobs=[dict(id=r['s'],url=r['url'],names=list(r['c']['name']),sfreq=r['j']['SamplingFrequency'],W=W[r['d']],pos=pos,seed=zlib.crc32(b'aubonnet-2026/fig2-static-strength-lower')) for r in R]
    if len(sys.argv)>1: jobs=jobs[2::36]
    t=time.time(); out=[]
    for r in prep.run_all(jobs):
        out.append(r); print(r['id'],round(time.time()-t),r.get('times'),r.get('log'),r.get('error'),flush=True)
    pickle.dump(out,open('full%s.pkl'%(len(sys.argv)>1 and '_t' or ''),'wb'),protocol=5)
E
export HOME=$TMPDIR/home; time timeout 400 $TMPDIR/v/bin/python full.py t 2>&1 | grep -v "onnx\|^$" ; free -g | head -2
```

```
sub-1971 10 None None ValueError('cannot reshape array of size 1493616 into shape (445,3364)')
Traceback (most recent call last):
  File "entries/aubonnet-2026/prep.py", line 290, in process
    clean, mask, log = preprocess(x, names, job["pos"], job["seed"])
                       ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/aubonnet-2026/prep.py", line 166, in preprocess
    y = asr(x[g])
  File "entries/aubonnet-2026/prep.py", line 101, in asr
    M, T = asr_calibrate(clean, sfreq=FS, cutoff=20, ab=(A, B))
           ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/asrpy/asr.py", line 431, in asr_calibrate
    U = block_covariance(X, window=blocksize)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/asrpy/asr_utils.py", line 509, in block_covariance
    U = U + np.reshape(data[idx_range].reshape([-1, 1, n_ch]) *
            ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                       data[idx_range].reshape(-1, n_ch, 1), U.shape)
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/_core/fromnumeric.py", line 324, in reshape
    return _wrapfunc(a, 'reshape', shape, order=order)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/_core/fromnumeric.py", line 57, in _wrapfunc
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export HOME=$TMPDIR/home; cat $TMPDIR/v/lib/python3.13/site-packages/picard/densities.py | sed -n 1,80p; cat > t5.py <<'E'
import sys,time; sys.path.insert(0,'entries/aubonnet-2026')
import prep,numpy as np
from picard import picard
class Fast:
    def log_lik(self,Y):
        a=np.abs(Y); return a+np.log(1+np.exp(-2*a))
    def score_and_der(self,Y):
        s=np.tanh(Y); return s,1-s*s
d=np.load('sub-1448.npy')[:60]; d=d-d.mean(1,keepdims=True); x=prep.ss.resample_poly(d,1,4,axis=1).astype(float)
y=prep.ss.detrend(x); ev,V=np.linalg.eigh(np.cov(y)); z=(V/np.sqrt(ev)).T@y
ref=None
for nm,zz,f in [('std64',z,'tanh'),('fast64',z,Fast()),('fast32',z.astype(np.float32),Fast())]:
    t=time.time(); _,W,_,n=picard(zz,fun=f,ortho=False,extended=False,whiten=False,centering=False,max_iter=300,tol=1e-4,w_init=np.eye(60,dtype=zz.dtype),return_n_iter=True); dt=time.time()-t
    if ref is None: ref=W
    P=np.abs(W@np.linalg.inv(ref)); P/=np.sqrt((P**2).sum(1,keepdims=True)); print(nm,n,round(dt,1),W.dtype,'match',np.sort(P.max(1))[:5])
E
$TMPDIR/v/bin/python t5.py; lscpu | grep -i "thread\|core"
```

```
# Authors: Pierre Ablin <[removed: an e-mail address]>
#          Alexandre Gramfort <[removed: an e-mail address]>
#          Jean-Francois Cardoso <[removed: an e-mail address]>
#
# License: BSD (3-clause)

import numpy as np
try:
    import numexpr as ne
except ImportError:
    ne = None
from scipy.optimize import check_grad
from numpy.testing import assert_allclose


def check_density(density, tol=1e-6, n_test=10, rng=None):
    if rng is None:
        rng = np.random.RandomState(0)
    Y = rng.randn(n_test)

[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/v/lib/python3.13/site-packages/picard/_core_picard.py; grep -n "w_init\|dtype\|core_picard(" -n $TMPDIR/v/lib/python3.13/site-packages/picard/solver.py
```

```
# Authors: Pierre Ablin <[removed: an e-mail address]>
#          Alexandre Gramfort <[removed: an e-mail address]>
#          Jean-Francois Cardoso <[removed: an e-mail address]>
#
# License: BSD (3-clause)
from copy import copy
import numpy as np
from scipy.linalg import expm

from .densities import Tanh


def core_picard(X, density=Tanh(), ortho=False, extended=False, m=7,
                max_iter=500, tol=1e-7, lambda_min=0.01, ls_tries=10,
                verbose=False, covariance=None):
    '''Runs the Picard algorithm

    The algorithm is detailed in::

        Pierre Ablin, Jean-Francois Cardoso, and Alexandre Gramfort
[... 255 more lines not kept]
```

**Agent**

PICARD silently converts back to double precision. I'll make its line search keep single precision, then check that the cleaned signal is unchanged.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/aubonnet-2026/prep.py'; s=open(p).read()
s=s.replace('''def ica_reject(x, info''','''class _Tanh32:
    """PICARD's standard density (log cosh), written so that NumPy's single-precision vector routines are used."""
    def log_lik(self, Y):
        a = np.abs(Y)
        return a + np.log(1 + np.exp(-2 * a))

    def score_and_der(self, Y):
        s = np.tanh(Y)
        return s, 1 - s * s


def _line_search32(Y, W, density, direction, signs, current_loss, ls_tries, verbose, ortho, extended):
    """picard._core_picard._line_search for the standard mode, keeping the signals in single precision (speed only)."""
    loss = lambda Y, W: float(sum(density.log_lik(Y[:, i:i + 8192]).sum(dtype=float) for i in range(0, Y.shape[1], 8192))
                              / Y.shape[1] - np.linalg.slogdet(W)[1])
    if current_loss is None:
        current_loss = loss(Y, W)
    alpha = 1.0
    for _ in range(ls_tries):
        M = np.eye(len(W)) + alpha * direction
        Y2, W2 = M.astype(Y.dtype) @ Y, M @ W
        new = loss(Y2, W2)
        if np.isfinite(new) and new < current_loss:
            return True, Y2, W2, new, alpha * direction
        alpha /= 2
    return False, Y, W, current_loss, np.zeros_like(direction)


def picard32(z):
    """Unmixing matrix of whitened signals z: PICARD, standard mode (not orthogonal, not extended), tolerance 1e-4."""
    import picard._core_picard as cp
    cp._line_search = _line_search32
    _, W, info = cp.core_picard(z.astype(np.float32), density=_Tanh32(), ortho=False, extended=False, max_iter=300, tol=1e-4)
    return W, info


def ica_reject(x, info''')
a=s.index('    _, W, _ = picard(K @ c'); b=s.index('    raw = mne.io.RawArray(c * 1e-6')
s=s[:a]+'    W, _ = picard32(K @ c)                                        # starts from the whitened axes, so no random draw\n'+s[b:]
s=s.replace('    from picard import picard\n','')
s=s.replace('def ica_reject(x, info, seed, rules)','def ica_reject(x, info, rules)').replace('names[i] for i in g]), seed, rules)','names[i] for i in g]), rules)').replace('mk(names), seed + 1, (rule,))','mk(names), (rule,))')
s=s.replace('''    M, T = asr_calibrate(clean,''','''    clean = clean[:, :clean.shape[1] // 100 * 100]                # asrpy fails when its 100-sample blocks do not fit
    M, T = asr_calibrate(clean,''')
open(p,'w').write(s)
E
cd $TMPDIR/w; cat > t6.py <<'E'
import sys,time; sys.path.insert(0,'entries/aubonnet-2026')
import prep,numpy as np
from picard import picard
d=np.load('sub-1448.npy')[:60]; d=d-d.mean(1,keepdims=True); x=prep.ss.resample_poly(d,1,4,axis=1).astype(float)
y=prep.ss.detrend(x); ev,V=np.linalg.eigh(np.cov(y)); z=(V/np.sqrt(ev)).T@y
t=time.time(); W,i=prep.picard32(z); print('32',time.time()-t,i)
t=time.time(); _,R,_=picard(z,ortho=False,extended=False,whiten=False,centering=False,max_iter=300,tol=1e-4,w_init=np.eye(60)); print('64',time.time()-t)
P=np.abs(W@np.linalg.inv(R)); P/=np.sqrt((P**2).sum(1,keepdims=True)); print(np.sort(P.max(1))[:8])
L=lambda W:np.log(np.cosh(np.clip(W@z,-300,300))).mean(1).sum()-np.linalg.slogdet(W)[1]; print(L(W),L(R))
E
export HOME=$TMPDIR/home; $TMPDIR/v/bin/python t6.py; time timeout 400 $TMPDIR/v/bin/python full.py t 2>&1 | grep -v "onnx\|^$"
```

```
32 8.396227598190308 {'converged': True, 'gradient_norm': np.float32(9.6283955e-05), 'n_iterations': 153}
64 13.011926412582397
[0.4322386  0.4325798  0.47068675 0.51849109 0.53153027 0.53889035
 0.55126935 0.60605613]
5.804579610605451 5.804347835181254
sub-1971 62 (2.5, 48.0, 9.7) {'flat': [], 'noisy': ['O2', 'Iz'], 'lowcorr': [], 'asr_changed': 0.16764119601328903, 'windows_kept': 0.9699667774086379, 'argmax': (19, 58, 17, 19), 'flag': (53, 58, 52, 53)} None
sub-2117 66 (2.5, 56.2, 6.4) {'flat': [], 'noisy': ['P7', 'PO3'], 'lowcorr': [], 'asr_changed': 0.2770198675496689, 'windows_kept': 0.9720529801324503, 'argmax': (34, 58, 32, 34), 'flag': (52, 58, 51, 52)} None
sub-2213 66 (2.3, 45.0, 10.5) {'flat': [], 'noisy': [], 'lowcorr': [], 'asr_changed': 0.0632317880794702, 'windows_kept': 0.9811920529801325, 'argmax': (32, 60, 30, 32), 'flag': (55, 60, 51, 55)} None
sub-2384A 66 (6.0, 41.8, 11.1) {'flat': [], 'noisy': ['PO9'], 'lowcorr': [], 'asr_changed': 0.17087520798668884, 'windows_kept': 0.9531447587354409, 'argmax': (22, 59, 21, 22), 'flag': (46, 59, 44, 46)} None

real	1m8.050s
user	3m46.235s
sys	0m9.732s
Shell cwd was reset to
```

**Agent**

Single precision reaches the same optimum but gains little with four workers sharing memory bandwidth. A cache-blocked version of the same iteration should help.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/aubonnet-2026/prep.py'; s=open(p).read()
a=s.index('class _Tanh32:'); b=s.index('def ica_reject(x, info')
s=s[:a]+'''def picard32(z, max_iter=300, tol=1e-4, m=7, block=2048):
    """Unmixing matrix of whitened signals z by PICARD in its standard mode (not orthogonal, not extended, tanh score), the
    PICARD plug-in's mode. Same iteration as picard._core_picard.core_picard, whose Hessian and L-BFGS steps it calls, but
    single precision and in blocks of samples that fit the processor's cache. It starts from the whitened axes: no random draw."""
    import picard._core_picard as cp
    X = np.asfortranarray(z.astype(np.float32)); N, T = X.shape

    def evaluate(W):
        W32 = W.astype(np.float32); G = np.zeros((N, N)); H = np.zeros((N, N)); loss = 0.0
        for i in range(0, T, block):
            Y = W32 @ X[:, i:i + block]
            a = np.abs(Y); e = np.exp(-2 * a)
            loss += float((a + np.log(1 + e)).sum(dtype=float))    # log cosh, up to a constant
            s = np.copysign((1 - e) / (1 + e), Y)                  # tanh
            G += s @ Y.T; H += (1 - s * s) @ (Y * Y).T
        return loss / T - np.linalg.slogdet(W)[1], G / T - np.eye(N), H / T

    W = np.eye(N); off = np.ones(N); S, Yl, Rl = [], [], []
    loss, G, H = evaluate(W); n = 0
    for n in range(max_iter):
        if np.abs(G).max() < tol:
            break
        h = cp._regularize_hessian(H, off, 0.01)
        for d in (cp._l_bfgs_direction(G, h, off, S, Yl, Rl, False), -G):
            alpha, found = 1.0, False
            for _ in range(10):
                W2 = W + alpha * d @ W
                l2, G2, H2 = evaluate(W2)
                if np.isfinite(l2) and l2 < loss:
                    found = True
                    break
                alpha /= 2
            if found:
                break
            S, Yl, Rl = [], [], []
        if not found:
            break
        d = alpha * d; y = G2 - G; sy = float((d * y).sum())
        if sy > 0:
            S, Yl, Rl = (S + [d])[-m:], (Yl + [y])[-m:], (Rl + [1 / sy])[-m:]
        W, loss, G, H = W2, l2, G2, H2
    return W, dict(n_iterations=n, gradient=float(np.abs(G).max()))


'''+s[b:]
open(p,'w').write(s)
E
cd $TMPDIR/w; export HOME=$TMPDIR/home; sed -i 's/^t=time.time(); _,R.*$/R=W/' t6.py; $TMPDIR/v/bin/python t6.py; time timeout 400 $TMPDIR/v/bin/python full.py t 2>&1 | grep -v "onnx\|^$" | cut -c1-60
```

```
32 9.57051968574524 {'n_iterations': 135, 'gradient': 9.390844706616371e-05}
[1. 1. 1. 1. 1. 1. 1. 1.]
5.80008935220323 5.80008935220323
sub-1971 63 (2.4, 49.6, 9.7) {'flat': [], 'noisy': ['O2', 'I
sub-2117 75 (2.4, 65.2, 6.3) {'flat': [], 'noisy': ['P7', 'P
sub-2213 75 (2.4, 47.9, 10.7) {'flat': [], 'noisy': [], 'low
sub-2384A 75 (6.2, 44.8, 11.3) {'flat': [], 'noisy': ['PO9']

real	1m16.795s
user	4m3.416s
sys	0m9.687s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > b.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,time,numba
Y=np.random.randn(60,2048).astype('f'); W=np.eye(60,dtype='f'); F=np.asfortranarray(np.random.randn(60,75000).astype('f'))
def T(n,f,k=200):
    f(); t=time.perf_counter()
    for _ in range(k): f()
    print(n,round((time.perf_counter()-t)/k*36.6*1e3,2),'ms per 75k')
T('gemm',lambda:W@Y); T('gemmF',lambda:W@F[:,2048:4096]); T('gemmT',lambda:Y@Y.T); T('gemmT2',lambda:(Y*Y)@Y.T); T('abs',lambda:np.abs(Y)); T('exp',lambda:np.exp(Y)); T('log',lambda:np.log(1+np.abs(Y))); T('tanh',lambda:np.tanh(Y)); T('copysign',lambda:np.copysign(Y,Y)); T('div',lambda:(1-Y)/(1+Y)); T('sum',lambda:Y.sum(dtype=float)); T('sumf',lambda:Y.sum())
@numba.njit(fastmath=True)
def nb(Y):
    l=0.0; S=np.empty_like(Y); D=np.empty_like(Y)
    for i in range(Y.shape[0]):
        q=np.float32(0)
        for j in range(Y.shape[1]):
            y=Y[i,j]; s=np.tanh(y); S[i,j]=s; D[i,j]=(1-s*s); q+=np.log(np.cosh(y))
        l+=q
    return l,S,D
T('numba',lambda:nb(Y),20)
np.show_config()
from threadpoolctl import threadpool_info; print(threadpool_info())
E
$TMPDIR/v/bin/python b.py 2>&1 | grep -v "^ *}" | grep "ms per\|name\|arch\|found\|version"
```

```
gemm 7.47 ms per 75k
gemmF 7.52 ms per 75k
gemmT 7.73 ms per 75k
gemmT2 9.29 ms per 75k
abs 0.43 ms per 75k
exp 2.05 ms per 75k
log 2.6 ms per 75k
tanh 1.65 ms per 75k
copysign 2.51 ms per 75k
div 1.45 ms per 75k
sum 1.44 ms per 75k
sumf 0.76 ms per 75k
numba 47.02 ms per 75k
    found: true
    name: scipy-openblas
    version: 0.3.30
    found: true
    name: scipy-openblas
    version: 0.3.30
    name: gcc
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export HOME=$TMPDIR/home; mv full_t.pkl full_t_full.pkl; sed -i 's/    W, _ = picard32(K @ c)  .*/    W, _ = picard32(K @ c[:, ::2])                                # fitted on every second sample (speed), applied to all/' ../../../$PWD/x 2>/dev/null; sed -i 's/    W, _ = picard32(K @ c)  .*/    W, _ = picard32(K @ c[:, ::2])      # fitted on every second sample (speed), applied to all; no random draw/' entries/aubonnet-2026/prep.py; grep -n "picard32(K" entries/aubonnet-2026/prep.py
time timeout 400 $TMPDIR/v/bin/python full.py t 2>&1 | grep -v "onnx\|^$" | cut -c1-500
$TMPDIR/v/bin/python - <<'E'
import pickle,numpy as np
a=pickle.load(open('full_t_full.pkl','rb'));b=pickle.load(open('full_t.pkl','rb'))
for x,y in zip(a,b):
    print(x['id'],x['log']['argmax'],y['log']['argmax'])
    for k in ('main','iclabel_flags','plain_mean','window_spectrum'):
        print('  ',k,x['Gstatic'][k].round(3),y['Gstatic'][k].round(3),'static r %.3f'%np.corrcoef(x['static'][k],y['static'][k])[0,1],'V r %.3f'%np.corrcoef(x['V'][k][::20].ravel().astype(float),y['V'][k][::20].ravel().astype(float))[0,1],'alpha %.3g %.3g'%(x['alpha'][k].mean(),y['alpha'][k].mean()))
E
date -u
```

```
170:    W, _ = picard32(K @ c[:, ::2])      # fitted on every second sample (speed), applied to all; no random draw
sub-1971 58 (2.3, 44.3, 9.8) {'flat': [], 'noisy': ['O2', 'Iz'], 'lowcorr': [], 'asr_changed': 0.16764119601328903, 'windows_kept': 0.9699667774086379, 'argmax': (25, 58, 22, 25), 'flag': (53, 58, 53, 53)} None
sub-2117 66 (2.6, 55.7, 6.2) {'flat': [], 'noisy': ['P7', 'PO3'], 'lowcorr': [], 'asr_changed': 0.2770198675496689, 'windows_kept': 0.9720529801324503, 'argmax': (30, 58, 27, 30), 'flag': (52, 58, 51, 52)} None
sub-2213 66 (2.4, 41.1, 10.4) {'flat': [], 'noisy': [], 'lowcorr': [], 'asr_changed': 0.0632317880794702, 'windows_kept': 0.9811920529801325, 'argmax': (37, 60, 32, 37), 'flag': (55, 60, 53, 55)} None
sub-2384A 66 (6.1, 38.8, 11.3) {'flat': [], 'noisy': ['PO9'], 'lowcorr': [], 'asr_changed': 0.17087520798668884, 'windows_kept': 0.9531447587354409, 'argmax': (21, 59, 20, 21), 'flag': (49, 59, 45, 49)} None

real	1m7.103s
user	3m35.660s
sys	0m9.743s
sub-1971 (19, 58, 17, 19) (25, 58, 22, 25)
   main [35.231  0.526  1.903] [35.062  0.523  1.912] static r 0.275 V r 0.218 alpha 1.17e-11 1.02e-11
   iclabel_flags [35.114  0.524  1.909] [35.109  0.524  1.909] static r 0.820 V r 0.781 alpha 2e-11 2.24e-11
   plain_mean [35.189  0.525  1.905] [35.036  0.523  1.913] static r 0.245 V r 0.248 alpha 5.91e-12 5.41e-12
   window_spectrum [48.27   0.72   1.388] [48.05   0.717  1.395] static r 0.144 V r 0.167 alpha 1.17e-11 1.02e-11
sub-2117 (33, 58, 29, 33) (30, 58, 27, 30)
   main [36.695  0.547  1.829] [36.717  0.548  1.828] static r 0.913 V r 0.606 alpha 5.89e-11 5.62e-11
   iclabel_flags [36.469  0.544  1.84 ] [36.466  0.544  1.84 ] static r 0.999 V r 0.998 alpha 7e-11 7.01e-11
   plain_mean [36.526  0.545  1.837] [36.575  0.546  1.835] static r 0.906 V r 0.620 alpha 2.8e-11 2.75e-11
   window_spectrum [48.705  0.727  1.376] [48.727  0.727  1.375] static r 0.734 V r 0.510 alpha 5.89e-11 5.62e-11
sub-2213 (33, 60, 30, 33) (37, 60, 32, 37)
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export HOME=$TMPDIR/home; sed -i 's/picard32(K @ c\[:, ::2\]) .*/picard32(K @ c)                                        # no random draw/' entries/aubonnet-2026/prep.py; sed -i 's/jobs\[2::36\]/jobs[3::12]/' full.py; time timeout 600 $TMPDIR/v/bin/python full.py t 2>&1 | grep -v "onnx\|^$" | cut -c1-50; date -u
```

```
sub-1983 65 (2.5, 51.3, 9.9) {'flat': [], 'noisy':
sub-2025 69 (2.4, 56.4, 8.4) {'flat': [], 'noisy':
sub-2081 69 (2.6, 50.1, 10.7) {'flat': [], 'noisy'
sub-2122 69 (2.5, 51.0, 10.0) {'flat': [], 'noisy'
sub-2140A 127 (6.2, 50.7, 4.7) {'flat': [], 'noisy
sub-2177A 127 (2.7, 45.2, 6.5) {'flat': [], 'noisy
sub-2214A 127 (2.5, 46.8, 6.9) {'flat': [], 'noisy
sub-2246A 127 (2.4, 46.2, 5.8) {'flat': [], 'noisy
sub-2318A 179 (5.8, 47.0, 6.9) {'flat': [], 'noisy
sub-2387A 179 (6.1, 39.5, 7.6) {'flat': [], 'noisy
sub-2448A 184 (6.5, 50.8, 4.0) {'flat': [], 'noisy
sub-2514A 184 (6.3, 43.1, 4.3) {'flat': [], 'noisy
Try calibrating ASR with cleaner data.

real	3m6.966s
user	10m50.434s
sys	0m25.131s
Fri Jan  1 10:04:34 UTC 2027
Shell cwd was reset to
```

**Agent**

Steady state is about 55 s per recording, so 35 min in all. I'm profiling under a full load to see what takes the time.

**Agent calls Bash**

```bash
cd $TMPDIR/w; export HOME=$TMPDIR/home; cat > t7.py <<'E'
import sys,time; sys.path.insert(0,'entries/aubonnet-2026')
import prep,numpy as np,mne,pickle,cProfile,pstats
import mne_icalabel.iclabel, asrpy.asr
mp=mne.channels.make_standard_montage('colin27_1005').get_positions()['ch_pos']
R=pickle.load(open('meta.pkl','rb')); r=[r for r in R if r['s']=='sub-1448'][0]
d=np.load('sub-1448.npy')[:60]; d=d-d.mean(1,keepdims=True); x=prep.ss.resample_poly(d,1,4,axis=1).astype(float); names=[prep.NAMES.get(n,n) for n in r['c']['name'][:60]]
p=cProfile.Profile(); p.enable(); prep.preprocess(x,names,mp,1); p.disable()
pstats.Stats(p).sort_stats('cumtime').print_stats('prep.py|_core_picard|features|asr|onnx|_utils'); pstats.Stats(p).sort_stats('tottime').print_stats(14)
E
for i in 1 2 3 4; do $TMPDIR/v/bin/python t7.py > t7_$i.log 2>&1 & done; wait; grep "^ *[0-9]" t7_1.log | cut -c1-150 | head -60
```

```
18514801 function calls (18499534 primitive calls) in 83.326 seconds
        1   19.218   19.218   45.172   45.172 /tmp/claude-1001/v/lib/python3.13/site-packages/onnxruntime/capi/onnxruntime_inference_collection.py:383
        3    0.024    0.008   21.809    7.270 entries/aubonnet-2026/prep.py:116(picard32)
      384   20.299    0.053   21.334    0.056 entries/aubonnet-2026/prep.py:123(evaluate)
        1    0.007    0.007   18.920   18.920 entries/aubonnet-2026/prep.py:94(asr)
        3    0.001    0.000   16.268    5.423 /tmp/claude-1001/v/lib/python3.13/site-packages/onnxruntime/capi/onnxruntime_inference_collection.py:634
        3    0.003    0.001   16.054    5.351 /tmp/claude-1001/v/lib/python3.13/site-packages/mne_icalabel/iclabel/features.py:25(get_iclabel_features
        3    0.005    0.002   13.585    4.528 /tmp/claude-1001/v/lib/python3.13/site-packages/mne_icalabel/iclabel/features.py:198(_eeg_topoplot)
      139    0.016    0.000   13.515    0.097 /tmp/claude-1001/v/lib/python3.13/site-packages/mne_icalabel/iclabel/features.py:213(_topoplotFast)
      139    3.432    0.025   13.469    0.097 /tmp/claude-1001/v/lib/python3.13/site-packages/mne_icalabel/iclabel/_utils.py:87(_gdatav4)
      171    3.962    0.023   11.908    0.070 /tmp/claude-1001/v/lib/python3.13/site-packages/asrpy/asr_utils.py:15(fit_eeg_distribution)
        2    0.479    0.239    9.316    4.658 /tmp/claude-1001/v/lib/python3.13/site-packages/asrpy/asr.py:666(clean_windows)
        1    0.405    0.405    8.480    8.480 /tmp/claude-1001/v/lib/python3.13/site-packages/asrpy/asr.py:467(asr_process)
       15    3.390    0.226    6.980    0.465 /tmp/claude-1001/v/lib/python3.13/site-packages/asrpy/asr_utils.py:324(ma_filter)
        1    0.262    0.262    5.399    5.399 /tmp/claude-1001/v/lib/python3.13/site-packages/asrpy/asr.py:330(asr_calibrate)
        1    0.000    0.000    4.285    4.285 entries/aubonnet-2026/prep.py:109(clean_window_mask)
        1    0.801    0.801    2.484    2.4
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/v/lib/python3.13/site-packages; sed -n 80,260p mne_icalabel/iclabel/_utils.py; sed -n 195,268p mne_icalabel/iclabel/features.py; sed -n 155,163p asrpy/asr_utils.py
```

```
# ----------------------------------------------------------------------------
def _next_power_of_2(x) -> int:
    """Equivalent to 2^nextpow2 in MATLAB."""
    return 1 if x == 0 else 2 ** (x - 1).bit_length()


# ----------------------------------------------------------------------------
def _gdatav4(
    x: ArrayLike, y: ArrayLike, v: ArrayLike, xq: ArrayLike, yq: ArrayLike
) -> tuple[ArrayLike, ArrayLike, ArrayLike]:
    """GDATAV4 MATLAB 4 GRIDDATA interpolation.

    Parameters
    ----------
    x : array
        x-coordinates
    y : array
        y-coordinates
    v : array
        values
[... 217 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/aubonnet-2026/prep.py'; s=open(p).read()
s=s.replace('''def asr(x):''','''@numba.njit(cache=False)
def _fit_grid(newX, grid, zb, zd, resc, shapes):
    best = np.inf; lo = 0.0; hi = 0.0; kb = 0
    nc = newX.shape[1]
    for m in grid:
        nb = int(np.round(3 * np.log2(1 + m / 2)))
        LQ = np.zeros((nc, nb))
        for c in range(nc):
            sc = nb / newX[m - 1, c]; H = np.zeros(nb)
            for i in range(m):
                h = newX[i, c] * sc
                if h < nb: H[int(h)] += 1
                elif h == nb: H[nb - 1] += 1
            LQ[c] = np.log(H + 0.01)
        for k in range(len(shapes)):
            p = np.empty(nb)
            for j in range(nb):
                p[j] = np.exp(-np.abs(zb[k] + (j + 0.5) / nb * zd[k]) ** shapes[k]) * resc[k]
            p /= p.sum(); lp = np.log(p)
            for c in range(nc):
                kl = (p * (lp - LQ[c])).sum() + np.log(m)
                if kl < best:
                    best = kl; kb = k; lo = c; hi = newX[m - 1, c]
    return kb, int(lo), hi


def _fit_eeg_distribution(X, min_clean_fraction=0.25, max_dropout_fraction=0.1, fit_quantiles=(0.022, 0.6),
                          step_sizes=(0.01, 0.01), shape_range=np.arange(1.7, 3.5, 0.15)):
    """asrpy.asr_utils.fit_eeg_distribution with its grid search compiled (speed only; same result)."""
    from scipy.special import gamma, gammaincinv
    X = np.sort(X); n = len(X); q = np.array(fit_quantiles); b = np.asarray(shape_range)
    z = np.array([np.sign(q - .5) * gammaincinv(1 / k, np.sign(q - .5) * (2 * q - 1)) ** (1 / k) for k in b])
    width = float(q[1] - q[0])
    cols = np.round(n * np.arange(q.min(), q.min() + max_dropout_fraction + step_sizes[0] * 1e-9, step_sizes[0])).astype(int)
    newX = X[np.arange(int(np.round(n * width)))[:, None] + cols]; X1 = newX[0].copy(); newX = newX - X1
    grid = np.round(n * np.arange(width, min_clean_fraction * width, -step_sizes[1])).astype(int)
    k, c, h = _fit_grid(newX, grid, z[:, 0], z[:, 1] - z[:, 0], b / (2 * gamma(1 / b)), b)
    alpha = h / (z[k, 1] - z[k, 0]); mu = X1[c] - z[k, 0] * alpha
    return mu, np.sqrt(alpha ** 2 * gamma(3 / b[k]) / gamma(1 / b[k])), alpha, b[k]


_TOPO = {}
def _gdatav4(x, y, v, xq, yq):
    """mne_icalabel's _gdatav4 (biharmonic spline scalp maps) with the linear map from electrodes to pixels kept (speed only)."""
    key = (x.tobytes(), y.tobytes(), xq.tobytes(), yq.tobytes())
    if key not in _TOPO:
        def green(d):
            with np.errstate(all="ignore"):
                g = d ** 2 * (np.log(d) - 1)
            g[np.isclose(d, 0)] = 0
            return g
        e = np.ravel(x) + 1j * np.ravel(y)
        _TOPO.clear() if len(_TOPO) > 20 else None
        _TOPO[key] = np.linalg.solve(green(np.abs(e[:, None] - e[None])).T,
                                     green(np.abs((xq + 1j * yq).ravel()[:, None] - e[None])).T).T
    return xq, yq, (_TOPO[key] @ np.ravel(v)).reshape(xq.shape)


def use_fast_versions():
    import asrpy.asr
    import mne_icalabel.iclabel.features as F
    asrpy.asr.fit_eeg_distribution = _fit_eeg_distribution
    F._gdatav4 = _gdatav4


def asr(x):''')
s=s.replace('''    rng = np.random.default_rng(seed)
    log = {}''','''    use_fast_versions()
    rng = np.random.default_rng(seed)
    log = {}''')
open(p,'w').write(s)
E
cd $TMPDIR/w; export HOME=$TMPDIR/home; cat > t8.py <<'E'
import sys,time; sys.path.insert(0,'entries/aubonnet-2026')
import prep,numpy as np,asrpy.asr_utils as A, mne_icalabel.iclabel._utils as U, warnings; warnings.filterwarnings('ignore')
r=np.random.default_rng(0); m=0
for i in range(25):
    X=np.abs(r.gamma(20+i,1,1780)+(r.random(1780)<.1)*r.gamma(5,10,1780))
    a=A.fit_eeg_distribution(X,.25,.1,[.022,.6],[.01,.01],np.arange(1.7,3.5,.15)); b=prep._fit_eeg_distribution(X)
    m=max(m,*[abs(float(np.ravel(p)[0])-q)/abs(q) for p,q in zip(a,b)])
print('fit max rel diff',m)
x,y=r.uniform(-.45,.45,(2,57)); g=np.linspace(-.5,.5,32); XQ,YQ=np.meshgrid(g,g); v=r.normal(size=(57,1))
a=U._gdatav4(x,y,v,XQ,YQ)[2]; b=prep._gdatav4(x,y,v,XQ,YQ)[2]; print('topo max diff',np.abs(a-b).max(),np.abs(a).max())
E
$TMPDIR/v/bin/python t8.py; for i in 1 2 3 4; do $TMPDIR/v/bin/python t7.py > t7_$i.log 2>&1 & done; wait; grep "^ *[0-9]" t7_1.log | cut -c1-150 | head -24; date -u
```

```
fit max rel diff 0
topo max diff 1.290771933781798e-10 13.836069330361466
         9199495 function calls (8891321 primitive calls) in 58.020 seconds
        1   12.955   12.955   33.622   33.622 /tmp/claude-1001/v/lib/python3.13/site-packages/onnxruntime/capi/onnxruntime_inference_collection.py:383
        3    0.025    0.008   21.882    7.294 entries/aubonnet-2026/prep.py:181(picard32)
      384   20.356    0.053   21.411    0.056 entries/aubonnet-2026/prep.py:188(evaluate)
        1    0.006    0.006   17.415   17.415 entries/aubonnet-2026/prep.py:159(asr)
        2    0.464    0.232    8.265    4.132 /tmp/claude-1001/v/lib/python3.13/site-packages/asrpy/asr.py:666(clean_windows)
        1    0.412    0.412    8.243    8.243 /tmp/claude-1001/v/lib/python3.13/site-packages/asrpy/asr.py:467(asr_process)
      171    0.315    0.002    7.093    0.041 entries/aubonnet-2026/prep.py:120(_fit_eeg_distributio
       15    3.197    0.213    6.776    0.452 /tmp/claude-1001/v/lib/python3.13/site-packages/asrpy/asr_utils.py:324(ma_filter)
        1    0.771    0.771    2.453    2.453 entries/aubonnet-2026/prep.py:60(bad_channels)
        3    0.007    0.002    2.449    0.816 /tmp/claude-1001/v/lib/python3.13/site-packages/onnxruntime/capi/onnxruntime_inference_collection.py:634
        3    0.003    0.001    2.293    0.764 /tmp/claude-1001/v/lib/python3.13/site-packages/mne_icalabel/iclabel/features.py:25(get_iclabel_features
        1    0.264    0.264    1.426    1.426 /tmp/claude-1001/v/lib/python3.13/site-packages/asrpy/asr.py:330(asr_calibrate)
        3    0.229    0.076    1.155    0.385 /tmp/claude-1001/v/lib/python3.13/site-packages/mne_icalabel/iclabel/features.py:398(_eeg_autocorr_welch
        3    0.000    0.000    0.935    0.312 /tmp/claude-1001/v/lib/python3.13/site-packages/mne_icalabel/iclabel/features.py:269(_eeg_rpsd)
        3    0.457    0.152    0.920    0.307 /tmp/claude-1001/v/lib/python3.13/site-packages/mne_icalabel/iclabel/features.py:323(_eeg_rpsd_
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export HOME=$TMPDIR/home; time timeout 3000 $TMPDIR/v/bin/python full.py > full.log 2>&1; grep -c "^sub" full.log; tail -3 full.log | cut -c1-200; grep -c "Error" full.log; ls -la full.pkl; date -u
```

```
real	26m17.447s
user	91m12.507s
sys	4m27.880s
143
Try calibrating ASR with cleaner data.
Try calibrating ASR with cleaner data.
Try calibrating ASR with cleaner data.
6
-rw-r--r-- 1 runner runner 3181462124 Jan  1 10:33 full.pkl
Fri Jan  1 10:33:44 UTC 2027
Shell cwd was reset to
```

**Agent**

The full pass took 26 min. I'm now checking the 6 logged errors, the quality numbers and the static metrics.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep "Error" full.log | cut -c1-250; cat > a1.py <<'E'
import pickle,numpy as np,pandas as pd,time
t=time.time(); D=pickle.load(open('full.pkl','rb')); 
err=[d for d in D if 'error' in d]; print('err',[(d['id'],d['error'][-300:]) for d in err])
D=[d for d in D if 'error' not in d]
p=pd.read_pickle('demo.pkl'); p['base']=p.participant_id.str.rstrip('A')
V=np.lib.format.open_memmap('V_main.npy','w+','f2',(len(D),979,2278)); nw=[]
for k in ['main','iclabel_flags','windows_deleted','plain_mean','window_spectrum']:
    M=np.lib.format.open_memmap(f'V_{k}.npy','w+','f2',(len(D),979,2278)); n=[]
    for i,d in enumerate(D): v=d['V'][k]; M[i,:len(v)]=v; n.append(len(v))
    nw.append(n); M.flush()
S=[{k:v for k,v in d.items() if k!='V'} for d in D]; pickle.dump((S,np.array(nw)),open('small.pkl','wb'))
print(time.time()-t, np.array(nw).min(1),np.array(nw).max(1),(np.array(nw)<979).sum(1))
L=[d['log'] for d in D]
print('nbad',np.bincount([len(set(l['flat']+l['noisy']+l['lowcorr'])) for l in L])); print('flat',sum(len(l['flat'])>0 for l in L),'low',sum(len(l['lowcorr'])>0 for l in L))
print('argmax kept',np.percentile([l['argmax'][0] for l in L],[0,25,50,75,100]),np.percentile([l['argmax'][2] for l in L],[0,25,50,75,100]),'flag',np.percentile([l['flag'][2] for l in L],[0,25,50,75,100]))
print('windows kept',np.percentile([l['windows_kept'] for l in L],[0,5,25,50]),'asr',np.percentile([l['asr_changed'] for l in L],[0,50,95,100]))
E
$TMPDIR/v/bin/python a1.py; free -g | head -2; date -u
```

```
sub-2124 456 None None ValueError('a must be a positive integer unless no samples are taken')
ValueError: a must be a positive integer unless no samples are taken
sub-2135 521 None None ValueError('a must be a positive integer unless no samples are taken')
ValueError: a must be a positive integer unless no samples are taken
sub-2176A 671 None None ValueError('a must be a positive integer unless no samples are taken')
ValueError: a must be a positive integer unless no samples are taken
/tmp/claude-1001/w/a1.py:5: PerformanceWarning: DataFrame is highly fragmented.  This is usually the result of calling `frame.insert` many times, which has poor performance.  Consider joining all columns at once using pd.concat(axis=1) instead. To get a de-fragmented frame, use `newframe = frame.copy()`
  p=pd.read_pickle('demo.pkl'); p['base']=p.participant_id.str.rstrip('A')
err [('sub-2124', '/encore-registry/encore-registry/entries/aubonnet-2026/prep.py", line 83, in bad_channels\n    s = rng.choice(len(idx), sub, replace=False)\n  File "numpy/random/_generator.pyx", line 864, in numpy.random._generator.Generator.choice\nValueError: a must be a positive integer unless no samples are taken\n'), ('sub-2135', '/encore-registry/encore-registry/entries/aubonnet-2026/prep.py", line 83, in bad_channels\n    s = rng.choice(len(idx), sub, replace=False)\n  File "numpy/random/_generator.pyx", line 864, in numpy.random._generator.Generator.choice\nValueError: a must be a positive integer unless no samples are taken\n'), ('sub-2176A', '/encore-registry/encore-registry/entries/aubonnet-2026/prep.py", line 83, in bad_channels\n    s = rng.choice(len(idx), sub, replace=False)\n  File "numpy/random/_generator.pyx", line 864, in numpy.random._generator.Generator.choice\nValueError: a must be a positive integer unless no samples are taken\n')]
19.93726873397827 [979 979 695 979 979] [979 979 979 979 979] [ 0  0 76  0  0]
nbad [31 31 26 17 14  6  7  4  3  1]
flat 0 low 18
argmax kept [ 7. 22. 27. 32.
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export HOME=$TMPDIR/home; python3 - <<'E'
p='entries/aubonnet-2026/prep.py'; s=open(p).read()
s=s.replace('''    flatline = bad.copy()
''','''    if bad.all():                                                 # clean_flatlines removes none when all are flat [default]
        bad[:] = False
    flatline = bad.copy()
''')
open(p,'w').write(s)
s=open('full.py').read()
s=s.replace("if len(sys.argv)>1: jobs=jobs[3::12]","if len(sys.argv)>1: jobs=[j for j in jobs if j['id'] in ('sub-2124','sub-2135','sub-2176A')]"); open('full3.py','w').write(s)
E
cat > a2.py <<'E'
import pickle,numpy as np,sys; sys.path.insert(0,'entries/aubonnet-2026')
import prep
R={r['s']:r for r in pickle.load(open('meta.pkl','rb'))}
for s in ['sub-2124','sub-2135','sub-2176A']:
    x=np.frombuffer(prep.fetch(R[s]['url']),'<f4').reshape(64,-1)
    d=(np.abs(np.diff(x[:60],axis=1)).max(0)<1e-8); e=np.flatnonzero(np.diff(np.r_[0,d,0])); 
    print(s,x.shape[1]/1000,[(a/1000,b/1000) for a,b in zip(e[::2],e[1::2]) if b-a>200], x[:3,e[0]+5] if len(e) else None)
S,_=pickle.load(open('small.pkl','rb'))
# all pairs of recordings: max normalised cross-correlation of Cz
n=2**18; X=[]
for d in S:
    z=d['cz'][:75000].astype(float); z=prep.ss.sosfiltfilt(prep.ss.butter(4,[2,40],'band',fs=250,output='sos'),z); z=np.clip(z,-5*z.std(),5*z.std()); z/=np.linalg.norm(z); X.append(np.fft.rfft(z,n))
m=[]
for i in range(len(X)):
    for j in range(i): m.append((np.abs(np.fft.irfft(X[i]*X[j].conj(),n)).max(),S[i]['id'],S[j]['id']))
m.sort(reverse=True); print(m[:8])
E
($TMPDIR/v/bin/python a2.py 2>&1 | tail -5)& (timeout 400 $TMPDIR/v/bin/python full3.py t 2>&1 | grep "^sub" | cut -c1-420)& wait; date -u
```

```
sub-2124 327.0 [(np.float64(2.0), np.float64(22.999))] [0. 0. 0.]
sub-2135 318.0 [(np.float64(4.0), np.float64(17.999))] [0. 0. 0.]
sub-2176A 317.0 [(np.float64(1.0), np.float64(11.999))] [0. 0. 0.]
[(np.float64(0.12735677810211338), 'sub-2054', 'sub-2025'), (np.float64(0.12000729153796928), 'sub-2054', 'sub-1990'), (np.float64(0.11162760377906113), 'sub-2269A', 'sub-2054'), (np.float64(0.10982363327308), 'sub-2336A', 'sub-2025'), (np.float64(0.10854558378892146), 'sub-2336A', 'sub-2054'), (np.float64(0.1049628849542028), 'sub-2170A', 'sub-2054'), (np.float64(0.10196996878100478), 'sub-2082', 'sub-2025'), (np.float64(0.10132138344605265), 'sub-2518A', 'sub-2054')]
sub-2124 51 (2.4, 37.7, 9.3) {'flat': [], 'noisy': ['T7'], 'lowcorr': [], 'asr_changed': 0.1874862385321101, 'windows_kept': 0.9804892966360856, 'argmax': (24, 59, 23, 24), 'flag': (44, 59, 43, 44)} None
sub-2135 51 (2.6, 36.5, 10.2) {'flat': [], 'noisy': ['T10', 'TP9'], 'lowcorr': ['T9'], 'asr_changed': 0.19854088050314467, 'windows_kept': 0.8954716981132076, 'argmax': (26, 57, 25, 26), 'flag': (38, 57, 38, 38)} None
sub-2176A 68 (2.6, 57.5, 6.0) {'flat': [], 'noisy': ['T9', 'T10'], 'lowcorr': [], 'asr_changed': 0.05923028391167193, 'windows_kept': 0.9798738170347003, 'argmax': (33, 58, 27, 33), 'flag': (56, 58, 54, 56)} None
Fri Jan  1 10:35:34 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/supp; file *; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/image11.png"
}
```

```
image1.png:  PNG image data, 1419 x 872, 8-bit/color RGBA, non-interlaced
image10.png: PNG image data, 1470 x 1041, 8-bit/color RGBA, non-interlaced
image11.png: PNG image data, 1066 x 1247, 8-bit/color RGBA, non-interlaced
image12.emf: Windows Enhanced Metafile (EMF) image data version 0x10000
image2.png:  PNG image data, 772 x 339, 8-bit/color RGBA, non-interlaced
image3.png:  PNG image data, 1256 x 874, 8-bit/color RGBA, non-interlaced
image4.png:  PNG image data, 1246 x 648, 8-bit/color RGBA, non-interlaced
image5.png:  PNG image data, 1296 x 526, 8-bit/color RGBA, non-interlaced
image6.png:  PNG image data, 1469 x 608, 8-bit/color RGBA, non-interlaced
image7.png:  PNG image data, 1469 x 754, 8-bit/color RGBA, non-interlaced
image8.png:  PNG image data, 2812 x 1374, 8-bit/color RGBA, non-interlaced
image9.png:  PNG image data, 2618 x 1434, 8-bit/color RGBA, non-interlaced
Fri Jan  1 10:36:02 UTC 2027
Shell cwd was reset to
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/image10.png"
}
```

Result: no output.

**Agent**

The S12 table is an EMF file, so I'm reading its text records directly.

**Agent calls Bash**

```bash
cd $TMPDIR/supp; which libreoffice inkscape convert unoconv; cat > ../w/emf.py <<'E'
import struct,collections,sys
b=open(sys.argv[1],'rb').read(); i=0; c=collections.Counter(); T=[]
while i<len(b):
    t,n=struct.unpack('<II',b[i:i+8]); c[t]+=1
    if t in (84,83):
        x,y=struct.unpack('<ii',b[i+36:i+44]); nch,off=struct.unpack('<II',b[i+44:i+52]); s=b[i+off:i+off+nch*(2 if t==84 else 1)]
        T.append((y,x,s.decode('utf-16le' if t==84 else 'latin1','replace')))
    if t in (76,81) : print('bitmap',t,n)
    i+=n
print(c); 
rows=collections.defaultdict(list)
for y,x,s in T: rows[y].append((x,s))
for y in sorted(rows): print(y,' '.join(s if len(s)>1 else s for x,s in sorted(rows[y])))
E
python3 -I ../w/emf.py image12.emf | head -120; ls -la image12.emf
```

```
bitmap 81 6872728
Counter({89: 4066, 88: 2691, 37: 1772, 27: 1375, 59: 1172, 60: 1172, 61: 1037, 19: 834, 62: 834, 67: 286, 40: 154, 39: 149, 64: 52, 95: 5, 1: 1, 70: 1, 17: 1, 10: 1, 9: 1, 12: 1, 11: 1, 22: 1, 18: 1, 21: 1, 13: 1, 75: 1, 81: 1, 14: 1})
-rw-r--r-- 1 runner runner 7798724 Jan  1 09:38 image12.emf
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > a3.py <<'E'
import pickle,numpy as np,pandas as pd
from scipy import stats
S,nw=pickle.load(open('small.pkl','rb')); X=pickle.load(open('full_t.pkl','rb'))
S+= [{k:v for k,v in d.items() if k!='V'} for d in X]
p=pd.read_pickle('demo.pkl').copy().set_index('participant_id')
S={d['id']:d for d in S}; print(len(S))
ids=[i for i in p.index if not (i.endswith('A') and i[:-1] in p.index)]; print(len(ids)); p=p.loc[ids]
fep=(p.type=='Psychosis').values; med=(p.CPZ_at_scan>0).values
for k in ['main','iclabel_flags','windows_deleted','plain_mean','window_spectrum']:
    G=np.array([S[i]['Gstatic'][k] for i in ids]); A=np.array([S[i]['alpha'][k] for i in ids]).mean(1)
    print(k,'sd',G.std(0).round(3))
    for j,m in enumerate(['str','clu','cpl']):
        f=lambda a,b:'t=%.2f p=%.3f'%stats.ttest_ind(a,b)
        print('  ',m,'FEP %.3f CTR %.3f'%(G[fep,j].mean(),G[~fep,j].mean()),f(G[fep,j],G[~fep,j]),'| med-ctr',f(G[med,j],G[~fep,j]),'| un-ctr',f(G[fep&~med,j],G[~fep,j]),'| med-un',f(G[med,j],G[fep&~med,j]))
    ds=(p.ds=='ds003947').values; print('   alpha FEP-CTR',stats.ttest_ind(A[fep],A[~fep]),'ds',stats.ttest_ind(A[ds],A[~ds]), 'str~alpha r %.2f'%np.corrcoef(np.log(A),G[:,0])[0,1])
    St=np.array([S[i]['static'][k] for i in ids]); t=stats.ttest_ind(St[~fep],St[fep]).statistic; print('   edges t>2.5:',(t>2.5).sum(),'t<-2.5:',(t<-2.5).sum(),'mean t %.2f'%t.mean())
E
$TMPDIR/v/bin/python a3.py; date -u
```

```
143
138
main sd [2.03  0.03  0.089]
   str FEP 38.361 CTR 38.963 t=-1.73 p=0.085 | med-ctr t=-1.58 p=0.118 | un-ctr t=-1.15 p=0.252 | med-un t=-0.09 p=0.930
   clu FEP 0.572 CTR 0.581 t=-1.74 p=0.085 | med-ctr t=-1.58 p=0.117 | un-ctr t=-1.15 p=0.252 | med-un t=-0.09 p=0.927
   cpl FEP 1.754 CTR 1.728 t=1.65 p=0.101 | med-ctr t=1.51 p=0.134 | un-ctr t=1.12 p=0.267 | med-un t=0.07 p=0.942
   alpha FEP-CTR TtestResult(statistic=np.float64(-2.2054771327238356), pvalue=np.float64(0.029100159289254895), df=np.float64(136.0)) ds TtestResult(statistic=np.float64(-0.3106006274854148), pvalue=np.float64(0.7565797591429804), df=np.float64(136.0)) str~alpha r 0.64
   edges t>2.5: 75 t<-2.5: 0 mean t 1.37
iclabel_flags sd [1.873 0.028 0.083]
   str FEP 37.915 CTR 38.433 t=-1.62 p=0.109 | med-ctr t=-1.49 p=0.139 | un-ctr t=-1.01 p=0.315 | med-un t=-0.19 p=0.852
   clu FEP 0.566 CTR 0.573 t=-1.62 p=0.108 | med-ctr t=-1.50 p=0.138 | un-ctr t=-1.01 p=0.314 | med-un t=-0.19 p=0.850
   cpl FEP 1.774 CTR 1.752 t=1.52 p=0.130 | med-ctr t=1.42 p=0.159 | un-ctr t=0.96 p=0.342 | med-un t=0.18 p=0.855
   alpha FEP-CTR TtestResult(statistic=np.float64(-2.351727619911931), pvalue=np.float64(0.020121772738932855), df=np.float64(136.0)) ds TtestResult(statistic=np.float64(0.47989879678547537), pvalue=np.float64(0.6320702687643144), df=np.float64(136.0)) str~alpha r 0.57
   edges t>2.5: 80 t<-2.5: 0 mean t 1.23
windows_deleted sd [2.015 0.03  0.089]
   str FEP 38.302 CTR 38.916 t=-1.78 p=0.077 | med-ctr t=-1.57 p=0.119 | un-ctr t=-1.26 p=0.213 | med-un t=0.02 p=0.984
   clu FEP 0.571 CTR 0.581 t=-1.78 p=0.077 | med-ctr t=-1.57 p=0.119 | un-ctr t=-1.25 p=0.213 | med-un t=0.02 p=0.986
   cpl FEP 1.756 CTR 1.730 t=1.70 p=0.091 | med-ctr t=1.51 p=0.134 | un-ctr t=1.22 p=0.227 | med-un t=-0.02 p=0.982
   alpha FEP-CTR TtestResult(statistic=np.float64(-2.393809950089398), pvalue=np.float64(0.018038935380557137), df=np.float64(136.0)) ds TtestResult(statistic=np.float64(-0.367266628011922), pvalue=np.
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > emf2.py <<'E'
import struct,sys,numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.path import Path; from matplotlib.patches import PathPatch
b=open(sys.argv[1],'rb').read(); i=0; fig=plt.figure(figsize=(20,20)); ax=fig.add_axes([0,0,1,1]); V=[];C=[]; L=0; xs=[]
bounds=struct.unpack('<4i',b[8:24]); print(bounds)
org=(0,0); col='k'; brushes={}; cur=(0,0,0)
xf=(1,0,0,1,0,0); stack=[]
def tr(x,y): a,bb,c,d,e,f=xf; return (a*x+c*y+e, bb*x+d*y+f)
k=0
while i<len(b):
    t,n=struct.unpack('<II',b[i:i+8]); r=b[i:i+n]
    if t==33: stack.append(xf)
    if t==34 and stack: xf=stack.pop()
    if t==35: xf=struct.unpack('<6f',r[8:32])
    if t==36:
        m=struct.unpack('<6f',r[8:32]); mode=struct.unpack('<I',r[32:36])[0]
        a,bb,c,d,e,f=m; A,B,CC,D,E_,F=xf
        if mode==2: xf=(a*A+bb*CC,a*B+bb*D,c*A+d*CC,c*B+d*D,e*A+f*CC+E_,e*B+f*D+F)
        elif mode==4: xf=m
    if t==39: brushes[struct.unpack('<I',r[8:12])[0]]=tuple(r[16:19])
    if t==37:
        h=struct.unpack('<I',r[8:12])[0]
        if h in brushes: cur=brushes[h]
        elif h==0x80000000: cur=(255,255,255)
        elif h==0x80000004: cur=(0,0,0)
    if t==59: V=[];C=[]
    if t==27: V.append(tr(*struct.unpack('<2i',r[8:16]))); C.append(1)
    if t==54: V.append(tr(*struct.unpack('<2i',r[8:16]))); C.append(2)
    if t in (88,89,85,87):
        cnt=struct.unpack('<I',r[24:28])[0]; p=struct.unpack('<%d%s'%(2*cnt,'h' if t>=88 else 'i'),r[28:28+cnt*(4 if t>=88 else 8)])
        for q in range(cnt): V.append(tr(*p[2*q:2*q+2])); C.append(4 if t in(88,85) else 2)
    if t==61 and V: V.append(V[-1]); C.append(79)
    if t==62 and V:
        k+=1; ax.add_patch(PathPatch(Path(V,C),fc=np.array(cur)/255,ec='none',zorder=k)); xs+=V
    if t==81:
        off,cb,offb,cbb=struct.unpack('<4I',r[48:64]); w,h,pl,bc=struct.unpack('<iiHH',r[off+4:off+16]); dx,dy=struct.unpack('<2i',r[24:32]); dw,dh=struct.unpack('<2i',r[72:80]); print('bmp',w,h,bc,dx,dy,dw,dh,xf)
        im=np.frombuffer(r[offb:offb+cbb],np.uint8)
        st=(w*bc//8+3)//4*4; im=im[:st*abs(h)].reshape(abs(h),st)[:,:w*bc//8].reshape(abs(h),w,bc//8)[...,:3][...,::-1]; im=im[::-1] if h>0 else im
        plt.imsave('bmp.png',im.copy())
    i+=n
xs=np.array(xs); print(k,xs.min(0),xs.max(0)); ax.set_xlim(xs[:,0].min(),xs[:,0].max()); ax.set_ylim(xs[:,1].max(),xs[:,1].min()); ax.axis('off'); 
ar=(xs.max(0)-xs.min(0)); fig.set_size_inches(16,16*ar[1]/ar[0]); fig.savefig('s12.png',dpi=90)
E
$TMPDIR/v/bin/python emf2.py $TMPDIR/supp/image12.emf; file s12.png bmp.png
```

```
(0, 0, 1333, 750)
bmp 1954 1172 24 4556 1172 8092 4853 (1, 0, 0, 1, 0, 0)
834 [  0 -18] [12799  7198]
s12.png: PNG image data, 1440 x 811, 8-bit/color RGBA, non-interlaced
bmp.png: PNG image data, 1954 x 1172, 8-bit/color RGBA, non-interlaced
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/s12.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/bmp.png"
}
```

Result: no output.

**Agent**

Figure S12 gives the node-to-network table. Next is the states module: modified k-means with many restarts run as one matrix product, GMD backfitting, smoothing and the state metrics.

**Agent calls Bash**

```bash
cat > entries/aubonnet-2026/states.py <<'E'
"""Brain network states: modified k-means, backfitting, smoothing, state metrics, validity criteria, and the network table.

Sources in brackets as in prep.py. All functions take X, windows x 2278, single precision, people one after another."""
import prep                                                       # sets the thread limits first
import numpy as np
import numba
from contextlib import contextmanager


@contextmanager
def threads(n=4):
    """Let the linear algebra of a block use n threads (prep.py sets one per process)."""
    from threadpoolctl import threadpool_limits
    with threadpool_limits(n):
        yield


# Node and network table [Supplement, Figure S12], read from the figure; both hemispheres share a row.
RSN = {"Other": "bankssts entorhinal frontalpole inferiorparietal pericalcarine superiorfrontal superiorparietal temporalpole "
                "transversetemporal",
       "DMN": "isthmuscingulate lateralorbitofrontal medialorbitofrontal parahippocampal posteriorcingulate precuneus "
              "rostralanteriorcingulate",
       "DAN": "caudalanteriorcingulate inferiortemporal middletemporal parsopercularis parsorbitalis parstriangularis",
       "SAN": "caudalmiddlefrontal insula rostralmiddlefrontal supramarginal",
       "AUD": "superiortemporal", "VIS": "cuneus fusiform lateraloccipital lingual", "MOT": "paracentral postcentral precentral"}
NETS = list(RSN)
NODE_NET = {n: k for k, v in RSN.items() for n in v.split()}


def kmeans(X, k, restarts, rng=None, max_iter=1000, tol=1e-6, init=None):
    """Modified k-means [Methods, Brain Network States Clustering; Pascual-Marqui 1995, Poulsen 2018]: a window goes to the state
    with the largest squared projection, a state is the first eigenvector of its windows' product matrix (one power step per
    iteration, which has the same fixed points). All restarts run together. Stops when the residual variance changes by less
    than 1e-6 of itself, the toolbox's default. Starts from windows drawn at random. Returns (centroids, residual) per restart."""
    n, d = X.shape
    if init is None:
        init = np.stack([X[rng.choice(n, k, replace=False)].T for _ in range(restarts)])
    A = np.asarray(init, np.float32); A = A / np.linalg.norm(A, axis=1, keepdims=True)            # restart x d x k
    tot = float((X.astype(np.float32) ** 2).sum(dtype=float)); R = len(A)
    res = np.full(R, np.inf); live = np.arange(R); its = np.zeros(R, int)
    for it in range(max_iter):
        B = A[live].transpose(1, 0, 2).reshape(d, -1)
        Z = X @ B                                                 # n x (live*k)
        Zr = Z.reshape(n, len(live), k); Z2 = Zr * Zr
        lab = Z2.argmax(2)
        best = np.take_along_axis(Z2, lab[..., None], 2)[..., 0].sum(0, dtype=float)
        new = 1 - best / tot
        Zr *= (lab[..., None] == np.arange(k))
        U = (X.T @ Z).reshape(d, len(live), k).transpose(1, 0, 2)
        nu = np.linalg.norm(U, axis=1, keepdims=True)
        A[live] = np.where(nu > 0, U / np.maximum(nu, 1e-30), A[live])
        done = np.abs(res[live] - new) < tol * new
        res[live] = new; its[live] = it + 1
        live = live[~done]
        if not len(live):
            break
    return A, res, its


def cluster(X, k, rng, restarts=200, keep=5, thin=10):
    """Best of `restarts` random starts [Methods: 200 restarts, 1000 iterations]. To fit the time limit the restarts run on every
    `thin`-th window and the best `keep` are then run to convergence on all windows [deviation]."""
    A, r, it = kmeans(X[::thin], k, restarts, rng)
    o = np.argsort(r)[:keep]
    A2, r2, it2 = kmeans(X, k, keep, init=A[o])
    b = int(np.argmin(r2))
    return A2[b].T.copy(), dict(residual=float(r2[b]), all=r2, thin_residuals=r, iterations=(int(it.max()), int(it2.max())))


def unit(X, center=True):
    Y = X - X.mean(1, keepdims=True) if center else X
    return Y / np.maximum(np.linalg.norm(Y, axis=1, keepdims=True), 1e-12)


def backfit(X, C, starts, min_len=5):
    """Label every window by the smallest global map dissimilarity [Methods, Smoothing and Backfitting]: for maps scaled by their
    spatial SD this is the largest spatial correlation. Then segments under five windows go to the neighbouring state of higher
    spatial similarity. starts: first window of each person. Returns labels, smoothed labels, correlation with every state."""
    r = (unit(X) @ unit(C).T).astype(np.float32)
    raw = r.argmax(1)
    lab = raw.copy()
    for a, b in zip(starts[:-1], starts[1:]):
        lab[a:b] = smooth(raw[a:b].copy(), r[a:b], min_len)
    return raw, lab, r


@numba.njit
def smooth(lab, r, min_len):
    """Small-segment rejection: shortest segments first; each is given to the neighbour (before or after) whose map correlates
    better with the segment's windows, until no segment is shorter than min_len. Shortest first is a standard order [the paper
    names the rule, not the order]."""
    n = len(lab)
    for size in range(1, min_len):
        changed = True
        while changed:
            changed = False
            i = 0
            while i < n:
                j = i
                while j < n and lab[j] == lab[i]: j += 1
                if j - i <= size and not (i == 0 and j == n):
                    left = lab[i - 1] if i > 0 else -1
                    right = lab[j] if j < n else -1
                    sl = -9.0; sr = -9.0
                    if left >= 0:
                        sl = 0.0
                        for t in range(i, j): sl += r[t, left]
                    if right >= 0:
                        sr = 0.0
                        for t in range(i, j): sr += r[t, right]
                    lab[i:j] = left if sl >= sr else right
                    changed = True
                i = j
    return lab


METRICS = (["GCP", "GCP_CV", "GCP_SD", "EV", "coverage", "duration", "occurrence"]
           + [f"{m}_{s}" for m in ("strength", "clustering", "CPL") for s in ("mean", "SD", "CV")]
           + ["duration_SD", "duration_CV", "EV_mean"])


def state_metrics(X, G, lab, r, starts, k):
    """{metric: people x k} and total explained variance per person [Methods, BNS Metrics; Supplement, Appendix 3].
    G: strength, clustering and CPL of every window. EV sums corr^2 GCP^2 / sum GCP^2 over the state's windows [O7 a];
    EV_mean averages it [O7 b]. A state a person never enters has coverage, occurrence and EV of 0 and no other value."""
    n = len(starts) - 1
    M = {m: np.full((n, k), np.nan) for m in METRICS}; tot = np.zeros(n); tot_mean = np.zeros(n)
    gcp = X.std(1, dtype=float)
    for p in range(n):
        s = slice(starts[p], starts[p + 1]); l = lab[s]; g = gcp[s]; gg = G[s].astype(float)
        ev = r[s][np.arange(len(l)), l].astype(float) ** 2 * g ** 2 / (g ** 2).sum()
        tot[p] = ev.sum(); tot_mean[p] = ev.mean()
        cut = np.flatnonzero(np.diff(l)) + 1; seg = np.split(l, cut)
        for j in range(k):
            m = l == j
            L = np.array([len(q) for q in seg if q[0] == j], float)
            M["coverage"][p, j] = m.mean(); M["occurrence"][p, j] = len(L); M["EV"][p, j] = ev[m].sum()
            if not m.any():
                continue
            M["EV_mean"][p, j] = ev[m].mean(); M["duration"][p, j] = L.mean() * prep.STEP
            M["GCP"][p, j] = g[m].mean(); M["GCP_SD"][p, j] = g[m].std(ddof=1); M["GCP_CV"][p, j] = g[m].std(ddof=1) / g[m].mean()
            if len(L) > 1:
                M["duration_SD"][p, j] = L.std(ddof=1) * prep.STEP; M["duration_CV"][p, j] = L.std(ddof=1) / L.mean()
            for q, nm in enumerate(("strength", "clustering", "CPL")):
                v = gg[m, q]; sd = v.std(ddof=1)
                M[nm + "_mean"][p, j] = v.mean(); M[nm + "_SD"][p, j] = sd; M[nm + "_CV"][p, j] = sd / v.mean()
    return M, tot, tot_mean


def node_strength(C):
    """Node strength of each state's matrix (k x 68)."""
    S = np.zeros((len(C), prep.NROI)); i, j = prep.TRIL
    for q, c in enumerate(C):
        np.add.at(S[q], i, c); np.add.at(S[q], j, c)
    return S
E
cd $TMPDIR/w; cat > common.py <<'E'
import sys; sys.path.insert(0,'entries/aubonnet-2026')
import prep,states,pickle,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
S,nw=pickle.load(open('small.pkl','rb')); X3=pickle.load(open('full_t.pkl','rb')); rows={d['id']:i for i,d in enumerate(S)}; x3={d['id']:d for d in X3}
A={d['id']:d for d in S+X3}
p=pd.read_pickle('demo.pkl').copy().set_index('participant_id'); ids=[i for i in p.index if not (i.endswith('A') and i[:-1] in p.index)]; p=p.loc[ids]
fep=(p.type=='Psychosis').values; med=(p.CPZ_at_scan>0).values
def getX(k,ids=ids):
    M=np.load(f'V_{k}.npy',mmap_mode='r'); out=[]
    for i in ids:
        if i in x3: out.append(x3[i]['V'][k])
        else: out.append(M[rows[i]][:len(A[i]['G'][k])])
    st=np.r_[0,np.cumsum([len(o) for o in out])]; return np.concatenate(out).astype(np.float32),np.concatenate([A[i]['G'][k] for i in ids]),st
E
cat > a4.py <<'E'
from common import *
import time,zlib
X,G,st=getX('main'); print(X.shape)
_,labs=None,[l.strip() for l in pickle.load(open('W3.pkl','rb'))[1]]
net=np.array([states.NODE_NET[l[:-3]] for l in labs]); hemi=np.array([l[-2:] for l in labs]); print(pd.Series(net).value_counts().to_dict())
with states.threads(4):
  for nm,XX in [('raw',X),('gcpnorm',X/X.std(1,keepdims=True)),('centred',states.unit(X)*48)]:
    t=time.time(); rng=np.random.default_rng(1); C,i=states.cluster(XX,5,rng,restarts=40,keep=3); print(nm,time.time()-t,i['iterations'],i['residual'],np.sort(i['thin_residuals'])[:8])
    raw,lab,r=states.backfit(X,C,st); N=states.node_strength(C)
    print('  raw cover',np.bincount(raw,minlength=5)/len(raw),'smoothed',np.bincount(lab,minlength=5)/len(lab),'max r',r.max(1).mean()); print('  corr between states\n',np.corrcoef(C).round(2))
    for s in range(5):
        v=np.array([N[s][net==q].mean() for q in states.NETS]); z=(v-v.mean())/v.std(ddof=1); LI=(N[s][hemi=='lh'].sum()-N[s][hemi=='rh'].sum())/N[s].sum()
        print('  ',s,dict(zip(states.NETS,z.round(2))),'LI %.3f'%LI)
    M,tot,_=states.state_metrics(X,G,lab,r,st,5); print('  totEV',tot[fep].mean(),tot[~fep].mean(),'occ',np.nanmean(M['occurrence'],0).round(1),'dur',np.nanmean(M['duration'],0).round(1))
E
export HOME=$TMPDIR/home; time $TMPDIR/v/bin/python a4.py; date -u
```

```
(135102, 2278)
{'Other': 18, 'DMN': 14, 'DAN': 12, 'SAN': 8, 'VIS': 8, 'MOT': 6, 'AUD': 2}
raw 10.139889240264893 (80, 10) 0.20550976694270295 [0.20538671 0.20538686 0.20539055 0.20539057 0.2053911  0.20539129
 0.20539198 0.20539267]
  raw cover [0.2055336  0.17084869 0.1933206  0.2295895  0.20070761] smoothed [0.20651804 0.13759974 0.18403873 0.29468106 0.17716244] max r 0.15561007
  corr between states
 [[ 1.   -0.46 -0.32  0.26 -0.08]
 [-0.46  1.   -0.36  0.16 -0.3 ]
 [-0.32 -0.36  1.    0.17 -0.08]
 [ 0.26  0.16  0.17  1.   -0.84]
 [-0.08 -0.3  -0.08 -0.84  1.  ]]
   0 {'Other': np.float64(0.11), 'DMN': np.float64(-0.01), 'DAN': np.float64(-1.07), 'SAN': np.float64(-0.75), 'AUD': np.float64(-0.85), 'VIS': np.float64(0.95), 'MOT': np.float64(1.62)} LI 0.029
   1 {'Other': np.float64(0.1), 'DMN': np.float64(0.04), 'DAN': np.float64(0.51), 'SAN': np.float64(0.21), 'AUD': np.float64(0.63), 'VIS': np.float64(0.71), 'MOT': np.float64(-2.19)} LI -0.003
   2 {'Other': np.float64(0.03), 'DMN': np.float64(0.08), 'DAN': np.float64(-0.77), 'SAN': np.float64(-0.14), 'AUD': np.float64(-1.06), 'VIS': np.float64(-0.2), 'MOT': np.float64(2.05)} LI -0.031
   3 {'Other': np.float64(0.52), 'DMN': np.float64(-0.08), 'DAN': np.float64(-0.69), 'SAN': np.float64(-1.49), 'AUD': np.float64(0.23), 'VIS': np.float64(1.71), 'MOT': np.float64(-0.2)} LI -0.007
   4 {'Other': np.float64(-0.4), 'DMN': np.float64(0.08), 'DAN': np.float64(0.38), 'SAN': np.float64(1.07), 'AUD': np.float64(-0.35), 'VIS': np.float64(-1.83), 'MOT': np.float64(1.04)} LI 0.007
  totEV 0.019901704702526696 0.021081235624457132 occ [19.3 14.1 17.6 22.2 16.4] dur [3.1 2.8 3.  3.8 3. ]
gcpnorm 10.358547925949097 (86, 11) 0.20539556942349568 [0.20523033 0.20523467 0.20523495 0.205235   0.2052355  0.20523579
 0.20524032 0.20524051]
  raw cover [0.20586668 0.17029356 0.19340202 0.23073678 0.19970097] smoothed [0.20620716 0.13750352 0.18414975 0.29615402 0.17598555] max r 0.15562733
[... 33 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/image3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/image8.png"
}
```

Result: no output.

Result: no output.

## Prompt

[Image: original 2812x1374, displayed at 2000x977. Multiply coordinates by 1.41 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/image5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/image1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/image6.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > entries/aubonnet-2026/tests.py <<'E'
"""Permutation tests, correlations, network-based statistic, ANOVA and clustering validity criteria.

Sources in brackets as in prep.py. Tests are two-tailed with pooled variance [O8]. The p-values printed in Figures S3 to S10 are all
multiples of 0.0002, as doubled one-tailed p-values of 10,000 permutations are, which supports two tails."""
import prep                                                       # sets the thread limits first
import numpy as np

NPERM = 10_000                                                    # [Methods, Statistical Analysis]


def _tstat(X, L):
    """Pooled-variance t of group 1 minus group 0 for each column of X (NaN left out), for each row of labels L (perm x n)."""
    M = ~np.isnan(X); Z = np.where(M, X, 0.0); M = M.astype(float); L = L.astype(float)
    n1 = L @ M; n = M.sum(0); n0 = n - n1; s1 = L @ Z; s = Z.sum(0); s0 = s - s1; q = (Z ** 2).sum(0)
    with np.errstate(all="ignore"):
        m1, m0 = s1 / n1, s0 / n0
        v = (q - n1 * m1 ** 2 - n0 * m0 ** 2) / (n - 2)
        return (m1 - m0) / np.sqrt(v * (1 / n1 + 1 / n0))


def perm_ttest(X, g, rng, nperm=NPERM):
    """Two-sample permutation t-test with maximum-statistic FWER over the columns of X (the states) [Methods, Statistical
    Analysis]. g: True for the first group. Returns t and corrected p per column."""
    X = np.asarray(X, float); X = X[:, None] if X.ndim == 1 else X
    X = X - np.nanmean(X, 0)
    t = _tstat(X, g[None])[0]
    L = rng.permuted(np.tile(g, (nperm, 1)), axis=1)
    mx = np.nanmax(np.abs(_tstat(X, L)), 1)
    return t, np.array([(np.sum(mx >= abs(v) - 1e-12) + 1) / (nperm + 1) if np.isfinite(v) else np.nan for v in t])


def residual(y, Z):
    Z = np.column_stack([np.ones(len(y))] + list(Z))
    return y - Z @ np.linalg.lstsq(Z, y, rcond=None)[0]


def perm_corr(X, y, cov, rng, nperm=NPERM):
    """Pearson r between the residuals of X's columns and of y on the covariates [Methods, Statistical Analysis; O9], with
    permutation p corrected over the columns by the maximum statistic. Returns r, p, n."""
    X = np.asarray(X, float); X = X[:, None] if X.ndim == 1 else X
    cov = [np.asarray(c, float) for c in cov]
    base = np.isfinite(y) & np.all([np.isfinite(c) for c in cov], 0)
    K = rng.random((nperm, len(y))); k = X.shape[1]
    r = np.full(k, np.nan); R = np.full((nperm, k), np.nan); n = np.zeros(k, int); cache = {}
    for j in range(k):
        ok = base & np.isfinite(X[:, j]); n[j] = ok.sum()
        if n[j] < 5 + len(cov):
            continue
        key = ok.tobytes()
        if key not in cache:
            yr = residual(y[ok], [c[ok] for c in cov]); yr = yr / np.linalg.norm(yr)
            cache[key] = yr, yr[np.argsort(K[:, ok], 1)]
        yr, P = cache[key]
        x = residual(X[ok, j], [c[ok] for c in cov]); s = np.linalg.norm(x)
        if s < 1e-12:
            continue
        r[j] = x @ yr / s; R[:, j] = P @ x / s
    if not np.isfinite(r).any():
        return r, r.copy(), n
    mx = np.nanmax(np.abs(R), 1)
    return r, np.array([(np.sum(mx >= abs(v) - 1e-12) + 1) / (nperm + 1) if np.isfinite(v) else np.nan for v in r]), n


def nbs(X, hi, rng, nperm=50_000, thr=2.5):
    """Network-based statistic [Methods, Static Connectivity Metrics: t-test, threshold 2.5, 50,000 permutations], contrast
    hi (True) above the rest. Returns the observed edge t, its components [(edges, nodes, p by extent, p by intensity)], and
    the edges passing edge-wise FDR at 0.05 with permutation p-values (the toolbox's third option)."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    i, j = prep.TRIL; n = prep.NROI; X = X - X.mean(0)

    def comps(t):
        e = np.flatnonzero(t > thr)
        if not len(e):
            return []
        _, lab = connected_components(coo_matrix((np.ones(len(e)), (i[e], j[e])), (n, n)), directed=False)
        c = lab[i[e]]; size = np.bincount(c, minlength=n); inten = np.bincount(c, t[e] - thr, minlength=n)
        return [(e[c == q], size[q], inten[q]) for q in np.flatnonzero(size)]
    t = _tstat(X, hi[None])[0]; obs = comps(t)
    ms = np.zeros(nperm); mi = np.zeros(nperm); exceed = np.zeros(len(t))
    for a in range(0, nperm, 2000):
        T = _tstat(X, rng.permuted(np.tile(hi, (min(2000, nperm - a), 1)), axis=1)); exceed += (T >= t).sum(0)
        for q in np.flatnonzero((T > thr).any(1)):
            c = comps(T[q]); ms[a + q] = max(v[1] for v in c); mi[a + q] = max(v[2] for v in c)
    out = [dict(edges=e, n=int(s), nodes=len(set(i[e]) | set(j[e])), p_extent=(np.sum(ms >= s) + 1) / (nperm + 1),
                p_intensity=(np.sum(mi >= w) + 1) / (nperm + 1)) for e, s, w in obs]
    p = (exceed + 1) / (nperm + 1); o = np.sort(p); m = len(p); ok = np.flatnonzero(o <= 0.05 * np.arange(1, m + 1) / m)
    fdr = np.flatnonzero(p <= o[ok[-1]]) if len(ok) else np.array([], int)
    return t, sorted(out, key=lambda d: -d["n"]), fdr


def anova_between(Y, a, b):
    """Between-subject effects of a repeated-measures ANOVA (region repeated), type III sums of squares [Table S3]: these equal
    the two-way ANOVA of each person's mean over regions. Returns {effect: (F, p)}."""
    from scipy import stats
    y = Y.mean(1); y = y / y.std(); A = np.where(a, 1.0, -1.0); B = np.where(b, 1.0, -1.0); n = len(y)
    full = [np.ones(n), A, B, A * B]; rss = lambda c: np.sum((y - np.column_stack(c) @ np.linalg.lstsq(np.column_stack(c), y, rcond=None)[0]) ** 2)
    e = rss(full); out = {}
    for nm, q in (("group", 1), ("array", 2), ("interaction", 3)):
        F = (rss([c for k, c in enumerate(full) if k != q]) - e) / (e / (n - 4)); out[nm] = (F, stats.f.sf(F, 1, n - 4))
    return out


# ---------------------------------------------------------------- number of states
LOW_IS_GOOD = {"CV", "DB2", "S_Dbw", "XB", "WB"}
CRITERIA = ["KL", "KLn", "CV", "CH", "DB2", "PBM", "S_Dbw", "SF", "SV", "XB", "WB"]       # [Table S4], order of Figure S11


def _solution(X, lab, k, resid):
    """Quantities the criteria share, with Euclidean distances to the mean of each state's windows."""
    n, d = X.shape; N = np.bincount(lab, minlength=k); c = np.stack([X[lab == q].mean(0, dtype=float) for q in range(k)])
    m = X.mean(0, dtype=float); D = np.zeros(n); D0 = np.zeros(n); var = np.zeros((k, d))
    for s in range(0, n, 20000):
        x = X[s:s + 20000].astype(float); D[s:s + 20000] = np.linalg.norm(x - c[lab[s:s + 20000]], axis=1)
        D0[s:s + 20000] = np.linalg.norm(x - m, axis=1)
    for q in range(k):
        var[q] = X[lab == q].var(0, dtype=float)
    cc = np.linalg.norm(c[:, None] - c[None], axis=2); off = cc + np.where(np.eye(k), np.inf, 0)
    # S_Dbw: density around midpoints against density at centres, radius = mean SD of the states
    rad = np.sqrt(np.linalg.norm(var, axis=1).sum()) / k
    dens = np.zeros((k, k))
    for a in range(k):
        for b in range(k):
            u = (c[a] + c[b]) / 2; z = X[(lab == a) | (lab == b)]
            dens[a, b] = sum((np.linalg.norm(z[s:s + 20000] - u, axis=1) <= rad).sum() for s in range(0, len(z), 20000))
    return dict(n=n, d=d, k=k, N=N, c=c, m=m, D=D, D0=D0, var=var, cc=cc, off=off, dens=dens, resid=resid, lab=lab,
                W=(D ** 2).sum(), B=(N * ((c - m) ** 2).sum(1)).sum(), total_var=X.var(0, dtype=float))


def criteria(sol):
    """The 11 criteria [Table S4] for every k with neighbours k-1 and k+1 in sol. Krzanowski-Lai, its normalised form and the
    cross-validation criterion as in Poulsen et al. 2018; the others as in Jose-Garcia and Gomez-Flores 2023."""
    out = {}; M = {k: s["W"] * k ** (2 / s["d"]) for k, s in sol.items()}
    for k in sorted(sol):
        if k - 1 not in sol or k + 1 not in sol:
            continue
        s = sol[k]; n, d, N, D = s["n"], s["d"], s["N"], s["D"]; r = {}
        d1, d2 = M[k - 1] - M[k], M[k] - M[k + 1]
        r["KL"] = abs(d1 / d2); r["KLn"] = max(0.0, (d1 - d2) / M[k - 1]) if d1 > 0 else 0.0
        r["CV"] = s["resid"] * ((d - 1) / (d - 1 - k)) ** 2
        r["CH"] = (s["B"] / (k - 1)) / (s["W"] / (n - k))
        S = np.array([D[s["lab"] == q].mean() for q in range(k)]); SS = S[:, None] + S[None]; np.fill_diagonal(SS, -np.inf)
        r["DB2"] = np.mean(SS.max(1) / s["off"].min(1))
        r["PBM"] = (s["D0"].sum() / D.sum() * s["cc"].max() / k) ** 2
        scat = np.linalg.norm(s["var"], axis=1).mean() / np.linalg.norm(s["total_var"]); g = np.diag(s["dens"])
        r["S_Dbw"] = scat + sum(s["dens"][a, b] / max(g[a], g[b]) if max(g[a], g[b]) > 0 else 0.0
                                for a in range(k) for b in range(k) if a != b) / (k * (k - 1))
        bcd = (np.linalg.norm(s["c"] - s["m"], axis=1) * N).sum() / (n * k); r["SF"] = -np.expm1(-np.exp(bcd - S.sum()))
        top = sum(np.sort(D[s["lab"] == q])[-max(1, int(0.1 * N[q])):].sum() / (0.1 * N[q]) for q in range(k))
        r["SV"] = s["off"].min(1).sum() / top
        r["XB"] = s["W"] / (n * s["off"].min() ** 2); r["WB"] = k * s["W"] / s["B"]
        out[k] = r
    return out


def metacriterion(crit, ks, flip, scaled, names):
    """IQM^2 / IQR over criteria [Supplement, Appendix 4] of ranks (1 = lowest) or of values scaled to 0 to 1; flip reverses the
    criteria where low is good."""
    from scipy.stats import rankdata
    V = np.array([[crit[k][c] * (-1 if flip and c in LOW_IS_GOOD else 1) for k in ks] for c in names])
    if scaled:
        V = (V - V.min(1, keepdims=True)) / np.maximum(np.ptp(V, axis=1, keepdims=True), 1e-30)
    else:
        V = np.array([rankdata(v) for v in V])
    q1, q3 = np.percentile(V, [25, 75], axis=0)
    iqm = np.array([v[(v >= a) & (v <= b)].mean() for v, a, b in zip(V.T, q1, q3)])
    with np.errstate(all="ignore"):
        return np.where(q3 > q1, iqm ** 2 / np.maximum(q3 - q1, 1e-12), np.inf)
E
# uncentred variants in states
python3 - <<'E'
p='entries/aubonnet-2026/states.py'; s=open(p).read()
s=s.replace('def backfit(X, C, starts, min_len=5):','def backfit(X, C, starts, min_len=5, center=True):').replace('''spatial similarity. starts:''','''spatial similarity. center=False compares maps without removing their mean, as the k-means does (a variant). starts:''').replace('(unit(X) @ unit(C).T)','(unit(X, center) @ unit(C, center).T)')
s=s.replace('def state_metrics(X, G, lab, r, starts, k):','def state_metrics(X, G, lab, rc, ru, starts, k):')
s=s.replace('''    EV_mean averages it [O7 b].''','''    EV_mean averages it [O7 b]. The similarity in EV is uncentred (ru, main) or Pearson's (rc, EV_centred): the paper writes
    "Corr", but per-state residuals up to 0.2 (Figure S3) with totals within 0.05 of their mean (Figure S8) need a large and
    stable total, which only the uncentred form gives here.''')
s=s.replace('ev = r[s][np.arange(len(l)), l].astype(float) ** 2 * g ** 2 / (g ** 2).sum()','w = g ** 2 / (g ** 2).sum(); i = np.arange(len(l))\n        ev = ru[s][i, l].astype(float) ** 2 * w; evc = rc[s][i, l].astype(float) ** 2 * w')
s=s.replace('tot[p] = ev.sum(); tot_mean[p] = ev.mean()','tot[p] = ev.sum(); tot_c[p] = evc.sum()').replace('tot_mean = np.zeros(n)','tot_c = np.zeros(n)').replace('return M, tot, tot_mean','return M, tot, tot_c')
s=s.replace('M["EV"][p, j] = ev[m].sum()','M["EV"][p, j] = ev[m].sum(); M["EV_centred"][p, j] = evc[m].sum()').replace('"duration_CV", "EV_mean"]','"duration_CV", "EV_mean", "EV_centred"]')
open(p,'w').write(s)
E
mv entries/aubonnet-2026/tests.py entries/aubonnet-2026/stats_tests.py
cd $TMPDIR/w; cat > a5.py <<'E'
from common import *
import stats_tests as T, time, zlib, sys
labs=[l.strip() for l in pickle.load(open('W3.pkl','rb'))[1]]; net=np.array([states.NODE_NET[l[:-3]] for l in labs]); hemi=np.array([l[-2:] for l in labs])
OUT={}
for rd in ['main','iclabel_flags','windows_deleted','plain_mean','window_spectrum']:
  X,G,st=getX(rd); t0=time.time()
  with states.threads(4):
    for nm in (['raw','gcpnorm','centred'] if rd=='main' else ['raw']):
      XX={'raw':lambda:X,'gcpnorm':lambda:X/X.std(1,keepdims=True),'centred':lambda:states.unit(X)*48}[nm]()
      C,i=states.cluster(XX,5,np.random.default_rng(1),restarts=40,keep=3); del XX
      for cen in ([True,False] if nm=='raw' and rd=='main' else [True]):
        raw,lab,r=states.backfit(X,C,st,center=cen); ru=(states.unit(X,False)@states.unit(C,False).T); rc=(states.unit(X)@states.unit(C).T)
        M,tot,totc=states.state_metrics(X,G,lab,rc,ru,st,5); key=(rd,nm,cen); OUT[key]=(C,M,tot,totc,lab)
        N=states.node_strength(C); print('\n==',key,'%.0fs'%(time.time()-t0),'cover',(np.bincount(lab,minlength=5)/len(lab)).round(2),'tot %.3f sd %.3f'%(tot.mean(),tot.std()),'occ',np.nanmean(M['occurrence'],0).round(0))
        if cen:
          for s in range(5):
            v=np.array([N[s][net==q].mean() for q in states.NETS]); z=(v-v.mean())/v.std(ddof=1); LI=(N[s][hemi=='lh'].sum()-N[s][hemi=='rh'].sum())/N[s].sum()
            print('  ',s,' '.join(f'{a}{b:+.1f}' for a,b in zip(states.NETS,z)),'LI %+.3f'%LI)
        rng=np.random.default_rng(0)
        for gn,g1,g0 in [('FEP-CTR',fep,~fep),('med-CTR',med,~fep),('un-CTR',fep&~med,~fep),('med-un',med,fep&~med)]:
            s=g1|g0; h=[]
            for m in states.METRICS:
                t,pv=T.perm_ttest(M[m][s],g1[s],rng,2000); h+=[f'{m}[{j}] t{t[j]:+.1f} p{pv[j]:.3f}' for j in range(5) if pv[j]<.05]
            t,pv=T.perm_ttest(tot[s],g1[s],rng,2000); tc,pc=T.perm_ttest(totc[s],g1[s],rng,2000); print('  ',gn,'totEV t%+.2f p%.3f cen t%+.2f p%.3f'%(t[0],pv[0],tc[0],pc[0]),'CPL_CV t',T.perm_ttest(M['CPL_CV'][s],g1[s],rng,2000)[0].round(2),h)
pickle.dump(OUT,open('states.pkl','wb'))
E
export HOME=$TMPDIR/home; $TMPDIR/v/bin/python a5.py; date -u
```

```
== ('main', 'raw', True) 13s cover [0.21 0.14 0.18 0.29 0.18] tot 0.782 sd 0.013 occ [19. 14. 18. 22. 16.]
   0 Other+0.1 DMN-0.0 DAN-1.1 SAN-0.8 AUD-0.9 VIS+0.9 MOT+1.6 LI +0.029
   1 Other+0.1 DMN+0.0 DAN+0.5 SAN+0.2 AUD+0.6 VIS+0.7 MOT-2.2 LI -0.003
   2 Other+0.0 DMN+0.1 DAN-0.8 SAN-0.1 AUD-1.1 VIS-0.2 MOT+2.1 LI -0.031
   3 Other+0.5 DMN-0.1 DAN-0.7 SAN-1.5 AUD+0.2 VIS+1.7 MOT-0.2 LI -0.007
   4 Other-0.4 DMN+0.1 DAN+0.4 SAN+1.1 AUD-0.3 VIS-1.8 MOT+1.0 LI +0.007
   FEP-CTR totEV t-1.78 p0.072 cen t-1.30 p0.213 CPL_CV t [ 0.21 -0.13  1.01  0.14 -0.26] []
   med-CTR totEV t-1.73 p0.085 cen t-1.58 p0.110 CPL_CV t [-0.99 -0.96  0.33 -0.73 -1.28] []
   un-CTR totEV t-1.01 p0.319 cen t-0.34 p0.744 CPL_CV t [1.55 1.05 2.21 1.31 1.25] ['CPL_SD[2] t+2.3 p0.049']
   med-un totEV t-0.40 p0.685 cen t-0.95 p0.350 CPL_CV t [-2.06 -1.82 -1.11 -1.79 -2.26] ['GCP_CV[4] t-2.6 p0.014', 'GCP_SD[4] t-2.7 p0.017', 'CPL_SD[4] t-2.2 p0.042', 'duration_SD[1] t-2.8 p0.030', 'duration_CV[1] t-2.7 p0.046']

== ('main', 'raw', False) 15s cover [0.24 0.23 0.23 0.15 0.15] tot 0.782 sd 0.013 occ [21. 20. 20. 14. 15.]
   FEP-CTR totEV t-1.80 p0.066 cen t-1.35 p0.197 CPL_CV t [ 0.45 -0.07  0.85  0.53 -0.31] []
   med-CTR totEV t-1.76 p0.081 cen t-1.62 p0.104 CPL_CV t [-0.63 -0.97  0.19 -0.22 -1.46] []
   un-CTR totEV t-1.01 p0.315 cen t-0.37 p0.723 CPL_CV t [1.61 1.19 1.87 1.46 1.42] ['GCP_SD[4] t+2.4 p0.047']
   med-un totEV t-0.42 p0.669 cen t-0.97 p0.352 CPL_CV t [-1.95 -1.83 -1.13 -1.42 -2.58] ['GCP_CV[4] t-2.9 p0.006', 'GCP_SD[4] t-2.9 p0.008', 'strength_SD[4] t-2.6 p0.036', 'strength_CV[4] t-2.6 p0.033', 'clustering_SD[4] t-2.5 p0.046', 'clustering_CV[4] t-2.6 p0.035', 'CPL_SD[4] t-2.5 p0.024', 'CPL_CV[4] t-2.6 p0.032']

== ('main', 'gcpnorm', True) 29s cover [0.21 0.14 0.18 0.3  0.18] tot 0.782 sd 0.013 occ [19. 14. 18. 22. 16.]
   0 Other+0.1 DMN-0.0 DAN-1.1 SAN-0.8 AUD-0.9 VIS+0.9 MOT+1.6 LI +0.029
   1 Other+0.1 DMN+0.1 DAN+0.5 SAN+0.2 AUD+0.6 VIS+0.7 MOT-2.2 LI -0.002
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > a6.py <<'E'
from common import *
import stats_tests as T,time
def S_(n,q): return p[[f'{n}_Q{i}' for i in q]].sum(axis=1,min_count=len(q)).values
sc={'HALL':S_('SAPS',range(1,8)),'DELU':S_('SAPS',range(8,21)),'BIZB':S_('SAPS',range(21,26)),'PFTD':S_('SAPS',range(26,35)),'AFB':S_('SANS',range(1,9)),'ALO':S_('SANS',range(9,14)),'AVA':S_('SANS',range(14,18)),'ANA':S_('SANS',range(18,23)),'ATT':S_('SANS',range(23,26)),'GAS':p.GAS.values.astype(float)}
for k in sc: sc[k]=np.where(sc[k]==0,np.nan,sc[k])
cg={k:p[k].values.astype(float) for k in ['ATT_VIGTSCR','SPEEDTSCR','WMTSCR','VERBTSCR','VISTSCR','RPSTSCR','SOCCOGTSCR','OVERALLTSCR','FULL2IQ','VOCAB_TS','MATRIX_TS']}
age=p.age.values; cpz=p.CPZ_at_scan.values
GR={'FEP':(fep,[age]),'CTR':(~fep,[age]),'med':(med,[age,cpz]),'un':(fep&~med,[age])}
def go(name,mets,nperm=2000):
    rng=np.random.default_rng(0)
    for g,(s,cov) in GR.items():
        h=[];key=[]
        for sn,y in {**cg,**({} if g=='CTR' else sc)}.items():
            for m,X in mets.items():
                r,pv,n=T.perm_corr(X[s],y[s],[c[s] for c in cov],rng,nperm)
                h+=[f'{m}[{j}]~{sn} r{r[j]:+.2f} p{pv[j]:.3f}' for j in range(len(r)) if pv[j]<.05 and abs(r[j])>.5]
                if (g,sn) in [('un','BIZB'),('un','AVA'),('un','ANA'),('med','PFTD'),('FEP','PFTD')] and m in('str','clu','cpl','tot','GCP','strength_mean'): key.append(f'{m}~{sn} '+' '.join(f'{a:+.2f}({b:.2f})' for a,b in zip(r,pv)))
        print(' ',name,g,'HITS',h,'\n      ',key)
if __name__=='__main__':
    for k in ['main','iclabel_flags','windows_deleted','plain_mean','window_spectrum']:
        G=np.array([A[i]['Gstatic'][k] for i in ids]); go('static '+k,dict(zip(('str','clu','cpl'),G.T[:,:,None])))
    O=pickle.load(open('states.pkl','rb'))
    for k,(C,M,tot,totc,lab) in O.items(): 
        if k[1]!='gcpnorm': go('dyn '+str(k),{**{m:M[m] for m in states.METRICS[:16]},'tot':tot[:,None],'totc':totc[:,None]},1000)
E
cat > a7.py <<'E'
from common import *
import stats_tests as T,time
un=fep&~med
for k in ['main','iclabel_flags','windows_deleted','plain_mean','window_spectrum']:
    X=np.array([A[i]['static'][k] for i in ids]); t0=time.time()
    for nm,hi,lo in [('FEP-CTR',~fep,fep)]+([('med-CTR',~fep,med),('un-CTR',~fep,un),('med-un',un,med),('un-med',med,un)] if k=='main' else []):
        s=hi|lo; t,c,f=T.nbs(X[s],hi[s],np.random.default_rng(0),10000); print(k,nm,[(q['n'],q['nodes'],round(q['p_extent'],3),round(q['p_intensity'],3)) for q in c][:3],'fdr',len(f),'%.0fs'%(time.time()-t0),flush=True)
    al=np.array([A[i]['alpha'][k] for i in ids]); print('  anova',T.anova_between(al,fep,(p.ds=='ds003947').values))
E
cat > a8.py <<'E'
from common import *
import stats_tests as T,time
X,G,st=getX('main'); sol={}
with states.threads(2):
    for k in range(2,9):
        t=time.time(); C,i=states.cluster(X,k,np.random.default_rng(1),restarts=40,keep=2); t1=time.time()
        lab=np.concatenate([((X[a:a+20000]@C.T)**2).argmax(1) for a in range(0,len(X),20000)]); sol[k]=T._solution(X,lab,k,i['residual']); print(k,round(t1-t,1),round(time.time()-t1,1),flush=True)
cr=T.criteria(sol); print(pd.DataFrame(cr).to_string())
for names in (T.CRITERIA,[c for c in T.CRITERIA if c!='SV']):
    for flip in (True,False):
        for sc in (False,True): print(len(names),flip,sc,T.metacriterion(cr,range(3,8),flip,sc,names).round(2))
E
export HOME=$TMPDIR/home; (timeout 900 $TMPDIR/v/bin/python a6.py > a6.log 2>&1)& (timeout 900 $TMPDIR/v/bin/python a7.py > a7.log 2>&1)& (timeout 900 $TMPDIR/v/bin/python a8.py > a8.log 2>&1)& wait; cat a7.log a8.log; cut -c1-1500 a6.log; date -u
```

```
main FEP-CTR [(75, 44, np.float64(0.045), np.float64(0.045))] fdr 0 1s
main med-CTR [(48, 34, np.float64(0.062), np.float64(0.067))] fdr 0 3s
main un-CTR [(2, 3, np.float64(0.159), np.float64(0.217)), (1, 2, np.float64(0.223), np.float64(0.22)), (1, 2, np.float64(0.223), np.float64(0.189))] fdr 0 4s
main med-un [] fdr 0 5s
main un-med [] fdr 0 6s
  anova {'group': (np.float64(4.421546518654489), np.float64(0.03735820492183605)), 'array': (np.float64(0.5112580566907569), np.float64(0.47583866906666217)), 'interaction': (np.float64(2.481088328585145), np.float64(0.11758053845192026))}
iclabel_flags FEP-CTR [(80, 42, np.float64(0.042), np.float64(0.044))] fdr 0 1s
  anova {'group': (np.float64(4.9704494677341415), np.float64(0.027448734844710724)), 'array': (np.float64(0.029766432351186634), np.float64(0.8632815754906655)), 'interaction': (np.float64(0.4627387259937539), np.float64(0.4975204080747259))}
windows_deleted FEP-CTR [(89, 46, np.float64(0.039), np.float64(0.04)), (1, 2, np.float64(0.265), np.float64(0.251))] fdr 0 2s
  anova {'group': (np.float64(5.252552806805563), np.float64(0.023473847919086566)), 'array': (np.float64(0.6500440185951287), np.float64(0.4215255016492502)), 'interaction': (np.float64(2.839599668581682), np.float64(0.09429463853709284))}
plain_mean FEP-CTR [(57, 35, np.float64(0.051), np.float64(0.062))] fdr 0 2s
  anova {'group': (np.float64(4.585659676555134), np.float64(0.03404991955411601)), 'array': (np.float64(0.7183885552419864), np.float64(0.39818434582851764)), 'interaction': (np.float64(2.6835634756710256), np.float64(0.10373466891860783))}
window_spectrum FEP-CTR [(49, 35, np.float64(0.049), np.float64(0.055)), (1, 2, np.float64(0.204), np.float64(0.201))] fdr 0 1s
  anova {'group': (np.float64(4.421546518654489), np.float64(0.03735820492183605)), 'array': (np.float64(0.5112580566907569), np.float64(0.47583866906666217)), 'interaction': (np.float64(2.481088328585145), np.float64(0.11758053845192026))}
2 5.9 5.9
3 9.4 6.9
4 9.0 8.3

[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/aubonnet-2026; python3 - <<'E'
p='prep.py'; s=open(p).read()
s=s.replace('''    x = np.frombuffer(fetch(url), "<f4").reshape(64, -1)[:60]
''','''    x = np.frombuffer(fetch(url), "<f4").reshape(64, -1)[:60]
    zero = float((x == 0).all(0).sum() / sfreq)                   # seconds in which every channel is exactly 0
    sd = x.std(1)
''').replace('return x, [NAMES.get(n, n) for n in names[:60]]','return x, [NAMES.get(n, n) for n in names[:60]], zero, sd').replace('x, names = load_eeg(','x, names, zero, sd = load_eeg(').replace('res = dict(id=job["id"],','res = dict(id=job["id"], zero_s=zero, tp9_sd=float(sd[names.index("TP9")]) if "TP9" in names else np.nan,')
open(p,'w').write(s)
E
cat > plots.py <<'E'
"""Small plotting helpers (colours that color-blind readers can tell apart)."""
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GREY = "#0072B2", "#E69F00", "#009E73", "#777777"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9})


def groups(ax, data, title, ylabel):
    """Box plot with every person's value; data: {label: values}."""
    v = [np.asarray(x)[np.isfinite(x)] for x in data.values()]
    ax.boxplot(v, showfliers=False, widths=0.5, medianprops=dict(color="k"))
    for i, (x, c) in enumerate(zip(v, (BLUE, ORANGE, GREEN, GREY))):
        ax.plot(i + 1 + np.linspace(-.18, .18, len(x)), x, "o", ms=3, color=c, alpha=.7)
    ax.set_xticks(range(1, len(v) + 1), [f"{k}\n(n={len(x)})" for k, x in zip(data, v)]); ax.set_title(title, fontsize=9); ax.set_ylabel(ylabel)


def scatter(ax, sets, title, xlabel, ylabel):
    """Residual scatter with fits; sets: {label: (x, y)}."""
    for (k, (x, y)), c in zip(sets.items(), (ORANGE, BLUE)):
        ax.plot(x, y, "o", ms=4, color=c, alpha=.8, label=k); b = np.polyfit(x, y, 1); u = np.array([x.min(), x.max()]); ax.plot(u, np.polyval(b, u), color=c)
    ax.set_title(title, fontsize=9); ax.set_xlabel(xlabel); ax.set_ylabel(ylabel); ax.legend(fontsize=7)
E
cat > entry.yaml <<'E'
schema_version: 1
name: aubonnet-2026
type: reproduction
title: Static and dynamic alpha-band EEG networks in first-episode psychosis (Aubonnet et al. 2026)
description: Tests the findings of Aubonnet et al. (2026) on the two OpenNeuro datasets it pools, ds003944 and ds003947
  (resting EEG of 78 people with first-episode psychosis and 60 controls). It rebuilds the pipeline in Python, from ICA cleaning
  and source estimation to windowed wPLI, graph metrics and k-means brain network states, and runs the readings that the
  Methods leave open.
license: Apache-2.0
notebooks:
- path: reproduce_aubonnet_2026.ipynb
  title: Reproducing Aubonnet et al. (2026) from ds003944 and ds003947
  runtime_minutes: 45
helpers:
- prep.py
- source.py
- states.py
- stats_tests.py
- plots.py
related:
- id: openneuro:ds003944/1.0.1
  relation: uses_data
- id: openneuro:ds003947/1.0.1
  relation: uses_data
- id: doi:10.1007/s10548-026-01249-9
  relation: reproduces
E
cat > requirements.in <<'E'
asrpy
matplotlib
mne
mne-icalabel
nibabel
numba
numpy<2.4
onnxruntime
openmeeg
pandas
python-picard
scipy
threadpoolctl
E
cd ../..; python3 - <<'E'
import json,urllib.request
for d in ['ds003944','ds003947']:
    q='{ dataset(id:"%s"){ snapshots{tag created} } }'%d
    print(d,urllib.request.urlopen(urllib.request.Request('https://openneuro.org/crn/graphql',json.dumps({'query':q}).encode(),{'Content-Type':'application/json'})).read().decode())
E
sed -n 215,300p tools/entry.py; sed -n 395,480p tools/entry.py; grep -n "^- id" claims/aubonnet-2026.yaml | wc -l; ls schemas
```

```
ds003944 {"data":{"dataset":{"snapshots":[{"tag":"1.0.0","created":"2021-12-03T22:42:47.000Z"},{"tag":"1.0.1","created":"2022-08-12T19:48:26.000Z"}]}},"extensions":{"openneuro":{"version":"5.14.0"}}}

ds003947 {"data":{"dataset":{"snapshots":[{"tag":"1.0.0","created":"2021-12-03T22:42:47.000Z"},{"tag":"1.0.1","created":"2022-08-12T19:49:46.000Z"}]}},"extensions":{"openneuro":{"version":"5.14.0"}}}

            name = re.split(r"[=<>!~\[ ;]", line.strip(), maxsplit=1)[0].lower().replace("_", "-")
            if name and not name.startswith("#") and name not in pinned:
                report.error(rel / "requirements.lock.txt", f"{name} is required but not locked; re-run lock")

    # Datasets are related as <archive>:<id>/<version> (docs/archives/<archive>.md); papers as doi:, entries as entry:.
    used = [r["id"].split(":", 1)[1].partition("/")
            for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))]
    archives = {r["id"].split(":", 1)[1].partition("/")[0]: r["id"].split(":", 1)[0]
                for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))}
    dandisets = [d for d, _, _ in used]
    versions = {d: v for d, _, v in used}
    if entry.get("type") in ("orientation", "reproduction"):
        if not dandisets:
            report.error(rel / "entry.yaml", "an orientation or reproduction entry must relate to a dataset")
        for d, v in versions.items():
            if not v:
[... 162 more lines not kept]
```

**Agent**

Version 1.0.1 is the newest snapshot of both datasets. Here is the notebook, generated by a build script.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/build.py <<'PYEOF'
import nbformat as nbf, json, os, sys
OUT='entries/aubonnet-2026/reproduce_aubonnet_2026.ipynb'
T=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'text.json'))) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),'text.json')) else {}
cells=[]
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip('\n')))
def code(s,*tags): cells.append(nbf.v4.new_code_cell(s.strip('\n'),metadata={'tags':list(tags)} if tags else {}))
def claim(cid,title,quote,src,tag=True): md(f'### {title}\n\nClaim `{cid}`. {src}\n\n> {quote}')
def result(cid): md(T.get(cid,f'**Result: TODO {cid}**'))
md(T.get('header','# TODO header'))
code('''
import prep                                       # first: it sets the thread limits before numpy is loaded
import source, states, stats_tests as T
from plots import *
import io, json, time, zlib, warnings
import numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor
from scipy import stats
warnings.filterwarnings("ignore"); pd.set_option("display.width", 200)
t_start = time.time()
VERSION = {"ds003944": "1.0.1", "ds003947": "1.0.1"}
OFFSETS = (0, 1000, 2000, 3000, 4000)             # the claim's seed and four more
def rng_for(claim, off=0, second=0):
    return np.random.default_rng(zlib.crc32(f"aubonnet-2026/{claim}".encode()) + second + off)
''')
md('## Loading the metadata and scores')
code('''
files = {ds: prep.snapshot(ds, v) for ds, v in VERSION.items()}
tsv = lambda ds, f: pd.read_csv(io.BytesIO(prep.fetch(files[ds][f]["urls"][0])), sep="\\t")
people, recs = [], {}
def recording(ds, s):
    b = {f.split("_")[-1]: f for f in files[ds] if f.startswith(s + "/")}
    side = json.loads(prep.fetch(files[ds][b["eeg.json"]]["urls"][0]))
    return s, dict(ds=ds, names=list(tsv(ds, b["channels.tsv"])["name"]), sfreq=side["SamplingFrequency"], ref=side["EEGReference"],
                   url=files[ds][b["eeg.eeg"]]["urls"][0], key=files[ds][b["eeg.eeg"]]["id"], size=files[ds][b["eeg.eeg"]]["size"])
for ds in files:
    d = tsv(ds, "participants.tsv")
    for n in ("matrics", "wasi", "saps", "sans", "gafgas", "medication"):
        d = d.merge(tsv(ds, f"phenotype/{n}.tsv"), on="participant_id", how="left")
    people.append(d.assign(ds=ds))
    with ThreadPoolExecutor(16) as ex:
        recs.update(ex.map(lambda s: recording(ds, s), d.participant_id))
people = pd.concat(people, ignore_index=True).copy().set_index("participant_id")
# five people have two recordings, sub-XXXX and sub-XXXXA (finding below): the first is used, the second is a variant
repeats = [s for s in people.index if s.endswith("A") and s[:-1] in people.index]
ids = [s for s in people.index if s not in repeats]
P = people.loc[ids].copy()
fep = (P.type == "Psychosis").values; ctr = ~fep
med = fep & (P.CPZ_at_scan > 0).values; unmed = fep & ~med       # a missing dose counts as unmedicated: it gives the paper's 51 and 27
def section(name, q):
    return P[[f"{name}_Q{i}" for i in q]].sum(axis=1, min_count=len(q)).values
# item sums with the global rating; SANS item 8 (inappropriate affect) goes to affective flattening, as in the SANS: this gives Table S1's values
SYM = {"HALL": section("SAPS", range(1, 8)), "DELU": section("SAPS", range(8, 21)), "BIZB": section("SAPS", range(21, 26)),
       "PFTD": section("SAPS", range(26, 35)), "AFB": section("SANS", range(1, 9)), "ALO": section("SANS", range(9, 14)),
       "AVA": section("SANS", range(14, 18)), "ANA": section("SANS", range(18, 23)), "ATT": section("SANS", range(23, 26))}
COG = {k: P[c].values.astype(float) for k, c in {"Attention": "ATT_VIGTSCR", "Speed": "SPEEDTSCR", "WM": "WMTSCR", "Verbal": "VERBTSCR",
       "VIS": "VISTSCR", "Reasoning": "RPSTSCR", "SOC COG": "SOCCOGTSCR", "Overall": "OVERALLTSCR", "IQ": "FULL2IQ",
       "Vocabulary": "VOCAB_TS", "Matrix": "MATRIX_TS"}.items()}
# scores for correlations: zeros of symptom scales left out [Methods, Statistical Analysis]
SCORE = {**COG, **{k: np.where(v > 0, v, np.nan) for k, v in SYM.items()}, "GAS": P.GAS.values.astype(float)}
age, cpz = P.age.values, P.CPZ_at_scan.values
GROUP = {"FEP": (fep, [age]), "CTR": (ctr, [age]), "medicated": (med, [age, cpz]), "unmedicated": (unmed, [age])}   # covariates [Methods; O9]
print({ds: (sum(people.ds == ds), "recordings") for ds in files}, "| people:", len(P), "| second sessions:", repeats)
print("file ids read:", {ds: {f: files[ds][f]["id"][:12] for f in files[ds] if f.endswith(".tsv") and "/eeg/" not in f} for ds in files})
''')
md('''## Running the pipeline on every recording

Head model and inverse operators first, then the 143 recordings in four processes. Each recording goes through the preprocessing once per ICLabel rule,
and the five readings below are taken from it. The parameters and where each comes from are in `prep.py`, `source.py` and `states.py`.''')
code('''
import mne
mne.set_log_level("ERROR")
POS = {k: np.array(v) for k, v in mne.channels.make_standard_montage("colin27_1005").get_positions()["ch_pos"].items()}
fix = lambda names: [prep.NAMES.get(n, n) for n in names[:60]]
arrays = {}
for s, r in recs.items():
    arrays.setdefault(r["ds"], fix(r["names"]))
    assert fix(r["names"]) == arrays[r["ds"]]
t = time.time(); W, LABELS = source.roi_operators_threaded(arrays, POS); print(f"head model {time.time() - t:.0f} s,", W["ds003944"]["nsrc"], "sources,", len(LABELS), "regions")
HEMI = np.array([l[-2:] for l in LABELS]); NET = np.array([states.NODE_NET[l[:-3]] for l in LABELS])
prep_seed = zlib.crc32(b"aubonnet-2026/fig2-static-strength-lower")       # preprocessing is shared; it uses the first claim's seed
jobs = [dict(id=s, url=r["url"], names=r["names"], sfreq=r["sfreq"], W=W[r["ds"]], pos=POS, seed=prep_seed) for s, r in recs.items()]
t = time.time(); R = {}
for r in prep.run_all(jobs):
    assert "error" not in r, r
    R[r["id"]] = r
print(f"{len(R)} recordings in {(time.time() - t) / 60:.1f} min")
for k, v in prep.READINGS.items(): print(f"  reading {k}: {v}")
''')
md('## Data check')
code('''
log = [R[s]["log"] for s in R]; q = lambda v: np.round(np.percentile(v, [0, 25, 50, 75, 100]), 2)
print("people by dataset and group\\n", pd.crosstab(P.ds, np.where(ctr, "CTR", np.where(med, "FEP medicated", "FEP unmedicated"))))
print("age range", P.age.min().round(1), P.age.max().round(1), "| sex", P.gender.value_counts().to_dict())
print("FEP without a recorded dose:", list(P.index[fep & np.isnan(cpz)]), "| without SAPS or SANS:", list(P.index[fep & np.isnan(SYM["HALL"])]), "| without GAS:", int(P.GAS[fep].isna().sum()))
print("sampling rate (Hz):", pd.Series({s: round(r["sfreq"]) for s, r in recs.items()}).value_counts().to_dict(), "| the paper says 1000")
print("duration s (min, quartiles, max)", q([R[s]["seconds"] for s in R]), "| EEG SD in microvolts", q([R[s]["sd_uV"] for s in R]))
print("channels per array:", {k: len(set(v)) for k, v in arrays.items()}, "| shared:", len(set(arrays["ds003944"]) & set(arrays["ds003947"])))
print("channels removed and interpolated", q([len(set(l["flat"] + l["noisy"] + l["lowcorr"])) for l in log]), "| samples changed by ASR", q([l["asr_changed"] for l in log]))
print("components kept of those found, second ICA: most-probable-class rule", q([l["argmax"][2] for l in log]), "| flag rule", q([l["flag"][2] for l in log]))
print("share of time kept if bad windows are deleted", q([l["windows_kept"] for l in log]))
print("windows per person, main:", {len(R[s]["V"]["main"]) for s in R}, "| with deletion:", q([len(R[s]["V"]["windows_deleted"]) for s in R]))
# Is the channel order right, and is there alpha? Posterior against frontal alpha power, raw.
occ = lambda s: np.isin(fix(recs[s]["names"]), ["O1", "Oz", "O2", "PO3", "PO4", "PO7", "PO8"]); fro = lambda s: np.isin(fix(recs[s]["names"]), ["F1", "Fz", "F2", "F3", "F4"])
f = np.arange(0, 125.5, .5); al = (f >= 7) & (f <= 13); ref = ((f >= 4) & (f <= 6)) | ((f >= 15) & (f <= 18))
ratio = lambda s, m: np.log10(np.median(R[s]["raw_psd"][m][:, al], 0).mean() / np.median(R[s]["raw_psd"][m][:, ref], 0).mean())
d = np.array([ratio(s, occ(s)) - ratio(s, fro(s)) for s in ids]); print(f"alpha peak larger over posterior than frontal channels in {np.mean(d > 0):.0%} of people, as channel names predict")
# Repeated recordings among different ids: largest cross-correlation of Cz at any lag
n = 2 ** 18; S = list(R); F = []
for s in S:
    z = prep.ss.sosfiltfilt(prep.ss.butter(4, [2, 40], "band", fs=250, output="sos"), R[s]["cz"][:75000].astype(float)); z = np.clip(z, -5 * z.std(), 5 * z.std()); F.append(np.fft.rfft(z / np.linalg.norm(z), n))
m = max((np.abs(np.fft.irfft(F[i] * F[j].conj(), n)).max(), S[i], S[j]) for i in range(len(S)) for j in range(i)); print("most similar pair of recordings:", m[1:], f"r = {m[0]:.2f} (a copy would give 1)")
fig, ax = plt.subplots(1, 2, figsize=(9, 3))
for g, c, l in ((ctr, ORANGE, "CTR"), (fep, BLUE, "FEP")):
    ax[0].semilogy(f[2:90], np.median([R[s]["clean_psd"].mean(0) for s, k in zip(ids, g) if k], 0)[2:90], color=c, label=l)
    ax[1].hist([R[s]["static"]["main"].mean() for s, k in zip(ids, g) if k], 20, color=c, alpha=.6, label=l)
ax[0].axvspan(7, 13, color="0.9"); ax[0].set(title="Cleaned EEG spectrum, median over people (7-13 Hz shaded)", xlabel="Hz", ylabel="uV$^2$/Hz"); ax[1].set(title="Mean static wPLI per person", xlabel="wPLI", ylabel="people"); ax[0].legend(); ax[1].legend(); plt.tight_layout(); plt.show()
''','sanity')
md(T.get('sanity','TODO sanity text'))
md('## Problems found in the data\n\nEach cell below shows one problem and loads only what it needs beyond the tables above.')
code('''
# Five people are in the data twice, under two ids, with nothing that says so
for s in repeats:
    a, b = people.loc[s[:-1]], people.loc[s]; num = [c for c in people.columns if c.split("_")[0] in ("SAPS", "SANS", "OVERALLTSCR", "FULL2IQ", "VOCAB", "MATRIX", "SOCCOGTSCR", "CPZ")]
    same = sum((x == y) or (x != x and y != y) for x, y in zip(a[num], b[num]))
    print(f"{s[:-1]} and {s}: {a.type}, {a.gender}, {a.race}; ages {a.age:.3f} and {b.age:.3f} ({(b.age - a.age) * 365.25:.0f} days apart); {same} of {len(num)} scores identical")
num = people[[c for c in people.columns if c.endswith(("TSCR", "RAW", "_TS", "_RS"))]].astype(float)
Z = ((num - num.mean()) / num.std()).fillna(0).values; idx = list(people.index); D = np.linalg.norm(Z[:, None] - Z[None], axis=2); iu = np.triu_indices(len(idx), 1)
pair = np.array([idx[i].rstrip("A") == idx[j].rstrip("A") for i, j in zip(*iu)])
print("distance between cognitive test profiles: the five pairs", D[iu][pair].round(2), "| nearest other pair", D[iu][~pair].min().round(2))
plt.figure(figsize=(6, 2.6)); plt.hist(D[iu][~pair], 60, color=GREY, label="any two other ids"); plt.plot(D[iu][pair], np.full(pair.sum(), 20), "v", color=ORANGE, label="sub-XXXX and sub-XXXXA")
plt.title("Five pairs of ids have the same cognitive test profile"); plt.xlabel("distance between profiles (z units)"); plt.ylabel("pairs"); plt.legend(); plt.show()
''','finding-repeated-people')
code('''
# Three recordings hold a stretch of exact zeros on every channel, near the start, with nothing that says so
gap = pd.Series({s: R[s]["zero_s"] for s in R}); print("seconds of exact zeros on all 60 channels:", gap[gap > 0.05].round(1).to_dict(), "| other recordings at most", gap[gap <= 0.05].max())
fig, ax = plt.subplots(1, 4, figsize=(12, 2.4), sharey=True)
for a, s in zip(ax, list(gap[gap > 0.05].index)[:3] + ["sub-2122"]):
    a.plot(np.arange(7500) / 250, R[s]["cz"][:7500], lw=.5, color=BLUE if gap[s] < .05 else ORANGE); a.set(title=s + (" (reference)" if gap[s] < .05 else ""), xlabel="s", ylim=(-400, 400))
ax[0].set_ylabel("Cz, mean removed (uV)"); plt.tight_layout(); plt.show()
''','finding-zero-gaps')
code('''
# The sidecars name SANS item 8 as an Alogia item; the SANS and the paper's Table S1 count it with affective flattening
j = json.loads(prep.fetch(files["ds003944"]["phenotype/sans.json"]["urls"][0])); print(j["SANS_Q8"]["Description"])
for nm, a, b in (("as the sidecar groups it", range(1, 8), range(8, 14)), ("item 8 with affective flattening", range(1, 9), range(9, 14))):
    A, B = (np.nan_to_num(section("SANS", r))[fep] for r in (a, b)); print(f"{nm}: affective flattening mean {A.mean():.1f}, alogia mean {B.mean():.1f} (range {B.min():.0f} to {B.max():.0f}) | Table S1: 8.9 and 3.2 (0 to 12)")
''','finding-sans-item')
code('''
# The sidecars name TP9 as the reference, but ds003944 stores an ordinary signal under TP9 and ds003947 has no such channel
print("EEGReference:", {r["ref"] for r in recs.values()}, "| recordings with a TP9 channel:", pd.Series({s: "TP9" in r["names"] for s, r in recs.items()}).groupby(people.ds).sum().to_dict())
v = np.array([R[s]["tp9_sd"] for s in R if np.isfinite(R[s]["tp9_sd"])]); print(f"SD of TP9 in ds003944: median {np.median(v):.1f} uV, smallest {v.min():.1f} uV (a reference channel would be flat)")
print("electrode position files:", sum("electrodes" in f or "coordsystem" in f for ds in files for f in files[ds]))
''','finding-reference')
code('''
# 55 recordings are at 3000 Hz; the paper states 1000 Hz for all
print(pd.crosstab([r["ds"] for r in recs.values()], [round(r["sfreq"]) for r in recs.values()], rownames=["dataset"], colnames=["Hz"]))
''','finding-sampling-rate')
code('''
# Scores missing for people with psychosis, whom the paper's tables count all the same
print(people.loc[(people.type == "Psychosis") & (people.CPZ_at_scan.isna() | people.SANS_Q1.isna() | people.GAS.isna() | people.OVERALLTSCR.isna()), ["CPZ_at_scan", "SANS_Q1", "SAPS_Q1", "GAS", "OVERALLTSCR"]])
''','finding-missing-scores')

md('## Sample, cognition and symptoms')
claim('cohort','The sample','The dataset comprised 78 individuals with FEP (23 female; mean age 22.9 ± 4.8 years) and 60 age-matched CTR (26 female; mean age 22.8 ± 4.9 years) ... medicated (n = 51) and unmedicated (n = 27) subgroups','Methods, Participants.')
code('''
fem = (P.gender == "F").values; vals = [fep.sum(), ctr.sum(), (fep & fem).sum(), (ctr & fem).sum(), med.sum(), unmed.sum(), age[fep].mean(), age[ctr].mean()]
for nm, v, e in zip(("FEP", "CTR", "FEP female", "CTR female", "medicated", "unmedicated", "age FEP", "age CTR"), vals, (78, 60, 23, 26, 51, 27, 22.9, 22.8)): print(f"{nm}: {v:.4g} (paper {e})")
t_, p_ = stats.ttest_ind(age[fep], age[ctr]); print(f"age: pooled t = {t_:.2f}, p = {p_:.2f}; Welch p = {stats.ttest_ind(age[fep], age[ctr], equal_var=False).pvalue:.2f}")
print("sex: chi2 = %.2f, p = %.2f" % stats.chi2_contingency([[sum(fep & fem), sum(fep & ~fem)], [sum(ctr & fem), sum(ctr & ~fem)]], correction=False)[:2])
fig, ax = plt.subplots(figsize=(4, 2.8)); groups(ax, {"FEP": age[fep], "CTR": age[ctr]}, "Age by group (dashed: paper's means)", "years"); ax.axhline(22.9, ls="--", color="k", lw=.7); ax.axhline(22.8, ls="--", color="k", lw=.7); plt.show()
''','claim:cohort'); result('cohort')
claim('tables1-cognition-lower','Cognition is lower in FEP','(From Table S1: FEP lower on all MCCB scores, full IQ and matrix reasoning, not on vocabulary.)','Supplement, Table S1.')
code('''
rows = []
for k, v in COG.items():
    a, b = v[fep], v[ctr]; rows.append(dict(score=k, FEP=np.nanmean(a), CTR=np.nanmean(b), n_FEP=np.isfinite(a).sum(), p_welch=stats.ttest_ind(a, b, equal_var=False, nan_policy="omit").pvalue, t_pooled=stats.ttest_ind(b, a, nan_policy="omit").statistic, p_pooled=stats.ttest_ind(a, b, nan_policy="omit").pvalue))
tab = pd.DataFrame(rows).set_index("score"); print(tab.round(4).to_string())
fig, ax = plt.subplots(figsize=(8, 2.8)); x = np.arange(len(COG)); se = lambda m: [np.nanstd(v[m]) / np.sqrt(np.isfinite(v[m]).sum()) for v in COG.values()]
ax.errorbar(x - .1, tab.FEP, se(fep), fmt="o", color=BLUE, label="FEP"); ax.errorbar(x + .1, tab.CTR, se(ctr), fmt="o", color=ORANGE, label="CTR")
ax.errorbar([7.25, 7.35], [36.8, 50.1], [3.68, 5.01], fmt="_", color="k", label="paper, with tolerance"); ax.errorbar([6.25, 6.35], [44.5, 54.1], [4.45, 5.41], fmt="_", color="k")
ax.set_xticks(x, COG, rotation=30); ax.set_ylabel("mean and SE"); ax.set_title("Cognitive scores by group"); ax.legend(fontsize=7); plt.show()
''','claim:tables1-cognition-lower'); result('tables1-cognition-lower')
claim('tables2-symptoms-not-different','Symptoms do not differ with medication','The distribution of symptom presence/absence did not differ significantly between medicated and unmedicated FEP subgroups, nor did psychopathological symptom scores differ between the two subgroups, regardless of the inclusion or exclusion of zero values','Methods, Statistical Analysis.')
code('''
def symptom_table(missing_as_zero):
    rows = []
    for k, v in SYM.items():
        v = np.nan_to_num(v) if missing_as_zero else v; a, b = (x[np.isfinite(x)] for x in (v[med], v[unmed]))
        w = lambda x, y: stats.ttest_ind(x, y, equal_var=False).pvalue
        rows.append(dict(scale=k, med=f"{(a > 0).sum()}/{(a == 0).sum()}", unmed=f"{(b > 0).sum()}/{(b == 0).sum()}", p_presence=stats.chi2_contingency([[(a > 0).sum(), (a == 0).sum()], [(b > 0).sum(), (b == 0).sum()]], correction=False)[1] if (a == 0).any() or (b == 0).any() else np.nan, p_with_zeros=w(a, b), p_without_zeros=w(a[a > 0], b[b > 0])))
    return pd.DataFrame(rows).set_index("scale")
for z in (True, False): tab = symptom_table(z); print("missing scales counted as 0 (the paper's counts)" if z else "missing scales left out"); print(tab.round(3).to_string()); print("smallest p:", round(tab.iloc[:, 2:].min().min(), 3))
fig, ax = plt.subplots(figsize=(8, 2.8))
for d, m, c, l in ((-.15, med, BLUE, "medicated"), (.15, unmed, ORANGE, "unmedicated")):
    for i, v in enumerate(SYM.values()): v = np.nan_to_num(v[m]); ax.plot(i + d + np.linspace(-.08, .08, len(v)), v, "o", ms=2.5, color=c, alpha=.6, label=l if i == 0 else None); ax.plot([i + d - .12, i + d + .12], [v.mean()] * 2, "k")
ax.set_xticks(range(9), SYM); ax.set_ylabel("score"); ax.set_title("SAPS and SANS scores (bar: mean)"); ax.legend(fontsize=7); plt.show()
''','claim:tables2-symptoms-not-different'); result('tables2-symptoms-not-different')
claim('tables2-gas-higher-medicated','GAS is higher in medicated FEP','(From Table S2: 51 against 43.5, p = 0.015.)','Supplement, Table S2.')
code('''
g = P.GAS.values; w = stats.ttest_ind(g[med], g[unmed], equal_var=False, nan_policy="omit")
print(f"medicated {np.nanmean(g[med]):.1f} (n = {np.isfinite(g[med]).sum()}), unmedicated {np.nanmean(g[unmed]):.1f} (n = {np.isfinite(g[unmed]).sum()}), Welch t({w.df:.0f}) = {w.statistic:.2f}, p = {w.pvalue:.3f}")
fig, ax = plt.subplots(figsize=(4, 2.8)); groups(ax, {"medicated": g[med], "unmedicated": g[unmed]}, "Global Assessment Scale (dashed: paper's means)", "GAS"); [ax.axhline(v, ls="--", color="k", lw=.7) for v in (51, 43.5)]; plt.show()
''','claim:tables2-gas-higher-medicated'); result('tables2-gas-higher-medicated')

md('## Static connectivity')
code('''
READ = list(prep.READINGS)
second = [s + "A" if s + "A" in repeats else s for s in ids]                   # the five people's other session
get = lambda field, rd, who=ids: np.array([R[s][field][rd] for s in who])
GS = {rd: get("Gstatic", rd) for rd in READ}; GS["second_sessions"] = get("Gstatic", "main", second)
COMP = {"FEP - CTR": (fep, ctr), "medicated - CTR": (med, ctr), "unmedicated - CTR": (unmed, ctr), "medicated - unmedicated": (med, unmed)}
def compare(X, pair, rng, nperm=T.NPERM):
    a, b = COMP[pair]; s = a | b
    return T.perm_ttest(np.asarray(X)[s], a[s], rng, nperm)
def static_claim(cid, col, label):
    for rd, G in GS.items():
        t_, p_ = compare(G[:, col], "FEP - CTR", rng_for(cid)); print(f"{rd:17s} FEP {G[fep, col].mean():.3f} (SD {G[fep, col].std(ddof=1):.3f}), CTR {G[ctr, col].mean():.3f} (SD {G[ctr, col].std(ddof=1):.3f}), t = {t_[0]:+.2f}, p = {p_[0]:.4f}")
    print("main reading, five seeds: p =", [round(compare(GS["main"][:, col], "FEP - CTR", rng_for(cid, o))[1][0], 4) for o in OFFSETS])
    for ds in files:
        k = (P.ds == ds).values; x = GS["main"][:, col]; print(f"  {ds} alone: FEP - CTR = {x[fep & k].mean() - x[ctr & k].mean():+.3f}, p = {stats.ttest_ind(x[fep & k], x[ctr & k]).pvalue:.3f}")
    fig, ax = plt.subplots(figsize=(4, 2.8)); groups(ax, {"FEP": GS["main"][fep, col], "CTR": GS["main"][ctr, col]}, f"Static {label}, main reading", label); plt.show()
''')
claim('tables3-array-no-effect','Channel array does not affect alpha power','This analysis confirmed that the different arrays did not influence the ROIs estimation','Methods, EEG Recordings; Table S3.')
code('''
arr = (P.ds == "ds003947").values            # array 2; every recording of a dataset has the same channel names, so readings (a) and (b) of the criterion coincide
print("array by channel names equals dataset:", all(("AFz" in recs[s]["names"]) == a for s, a in zip(ids, arr)))
AOV = {rd: T.anova_between(get("alpha", rd), fep, arr) for rd in READ}
for rd, a in AOV.items(): print(f"{rd:17s}", " | ".join(f"{e}: F(1,134) = {F:.2f}, p = {p:.3f}" for e, (F, p) in a.items()))
A = np.log10(get("alpha", "main").mean(1)); fig, ax = plt.subplots(figsize=(5, 2.8)); groups(ax, {"FEP\\narray 1": A[fep & ~arr], "FEP\\narray 2": A[fep & arr], "CTR\\narray 1": A[ctr & ~arr], "CTR\\narray 2": A[ctr & arr]}, "Alpha power over the 68 regions, by group and array", "log10 power (a.u.)"); plt.show()
''','claim:tables3-array-no-effect'); result('tables3-array-no-effect')
claim('tables3-alpha-power-group','Alpha power differs between groups',"(From Table S3, row 'type': F(1,134) = 5.920, p = 0.016.)",'Supplement, Table S3.')
code('''
a = get("alpha", "main").mean(1); print("group effect by reading:", {rd: f"F = {v['group'][0]:.2f}, p = {v['group'][1]:.3f}" for rd, v in AOV.items()})
print(f"mean alpha power, FEP / CTR = {a[fep].mean() / a[ctr].mean():.2f} (medians {np.median(a[fep]) / np.median(a[ctr]):.2f})")
v2 = T.anova_between(np.log(get("alpha", "main")), fep, arr)["group"]; print(f"variant, log power: F = {v2[0]:.2f}, p = {v2[1]:.3f}")
fig, ax = plt.subplots(figsize=(4, 2.8)); groups(ax, {"FEP": a[fep] / a[ctr].mean(), "CTR": a[ctr] / a[ctr].mean()}, "Alpha power of the regions, by group", "power (CTR mean = 1)"); plt.show()
''','claim:tables3-alpha-power-group'); result('tables3-alpha-power-group')
claim('figs1-nbs-lower-connectivity','One network of lower connectivity','The NBS analysis provided convergent, though exploratory, support for a trend toward lower alpha connectivity in FEP','Supplement, Figure S1; Discussion.')
code('''
cid = "figs1-nbs-lower-connectivity"; NB = {}
for rd in READ:
    X = get("static", rd); t_, c, f_ = T.nbs(X, ctr, rng_for(cid)); NB[rd] = (t_, c)
    print(f"{rd:17s} {(t_ > 2.5).sum()} edges with t > 2.5, {(t_ < -2.5).sum()} with t < -2.5, {(t_ > 0).mean():.0%} of edges lower in FEP |", [f"{q['n']} edges, {q['nodes']} nodes, p = {q['p_extent']:.4f} (extent), {q['p_intensity']:.4f} (intensity)" for q in c[:2]], "| edge-wise FDR:", len(f_), "edges")
X = get("static", "main"); big = lambda o: T.nbs(X, ctr, rng_for(cid, o))[1][0]; print("main, five seeds: p by extent, intensity", [(round(q["p_extent"], 4), round(q["p_intensity"], 4)) for q in map(big, OFFSETS)])
for thr in (1.5, 2.0, 3.0): c = T.nbs(X, ctr, rng_for(cid), 5000, thr)[1]; print(f"threshold {thr}:", [(q["n"], q["nodes"], round(q["p_extent"], 3)) for q in c[:1]])
fig, ax = plt.subplots(1, 2, figsize=(9, 3)); ax[0].hist(NB["main"][0], 60, color=BLUE); ax[0].axvline(2.5, color="k", ls="--"); ax[0].set(title="Edge t-values, CTR - FEP (dashed: threshold 2.5)", xlabel="t", ylabel="edges")
ax[1].bar(range(6), [1694] + [NB[r][1][0]["n"] for r in READ], color=[GREY] + [BLUE] * 5); ax[1].axhspan(1694 - 169.4, 1694 + 169.4, color="0.85", zorder=0); ax[1].set_xticks(range(6), ["paper"] + READ, rotation=25, fontsize=7); ax[1].set(title="Edges in the network (band: tolerance)", ylabel="edges"); plt.tight_layout(); plt.show()
''','claim:figs1-nbs-lower-connectivity'); result('figs1-nbs-lower-connectivity')
Q='FEP exhibited significantly lower clustering coefficient, strength, and edge-wise index than CTR'
claim('fig2-static-strength-lower','Static strength',Q,'Results, Static Connectivity; Figure 2.')
code('static_claim("fig2-static-strength-lower", 0, "node strength")','claim:fig2-static-strength-lower'); result('fig2-static-strength-lower')
claim('fig2-static-clustering-lower','Static clustering coefficient',Q,'Results, Static Connectivity; Figure 2.')
code('static_claim("fig2-static-clustering-lower", 1, "clustering coefficient")','claim:fig2-static-clustering-lower'); result('fig2-static-clustering-lower')
claim('fig2-static-edgeni-lower','Edge-wise index',Q,'Results, Static Connectivity; Figure 2; Appendix 2.')
code('''
cid = "fig2-static-edgeni-lower"; ENI = {}
for rd in READ:
    c = NB[rd][1][0]; x = get("static", rd)[:, c["edges"]].mean(1); ENI[rd] = x; t_, p_ = compare(x, "FEP - CTR", rng_for(cid))
    print(f"{rd:17s} network p = {c['p_extent']:.3f}, {c['n']} edges: FEP {x[fep].mean():.3f}, CTR {x[ctr].mean():.3f}, t = {t_[0]:+.2f}, p = {p_[0]:.4f}")
print("main, five seeds: p =", [round(compare(ENI["main"], "FEP - CTR", rng_for(cid, o))[1][0], 4) for o in OFFSETS])
# How circular is it? The same selection (edges with t > 2.5) and test after shuffling the groups
r_ = rng_for(cid, second=1); X = get("static", "main"); ps = []
for _ in range(300):
    g = r_.permutation(ctr); t_ = T._tstat(X, g[None])[0]; e = t_ > 2.5
    if e.any(): ps.append(stats.ttest_ind(X[g][:, e].mean(1), X[~g][:, e].mean(1)).pvalue)
print(f"with shuffled groups, an index built the same way has p < 0.05 in {np.mean(np.array(ps) < .05):.0%} of the {len(ps)} shuffles that leave any edge")
fig, ax = plt.subplots(figsize=(4, 2.8)); groups(ax, {"FEP": ENI["main"][fep], "CTR": ENI["main"][ctr]}, "Edge-wise index, main reading", "mean wPLI"); plt.show()
''','claim:fig2-static-edgeni-lower'); result('fig2-static-edgeni-lower')
claim('static-cpl-no-difference','Static path length','Characteristic path length (CPL) did not differ between groups','Results, Static Connectivity.')
code('static_claim("static-cpl-no-difference", 2, "path length")','claim:static-cpl-no-difference'); result('static-cpl-no-difference')
claim('static-no-subgroup-difference','No static difference for the subgroups','No significant differences were observed for any subgroup comparison (medicated FEP vs. CTR, unmedicated FEP vs. CTR, medicated FEP vs. unmedicated FEP)','Results, Subgroup Analysis; Figure S1 note.')
code('''
cid = "static-no-subgroup-difference"; SUB = list(COMP)[1:]; rows = []
for rd, G in GS.items():
    for c in SUB:
        for j, m in enumerate(("strength", "clustering", "CPL")): t_, p_ = compare(G[:, j], c, rng_for(cid)); rows.append((rd, c, m, t_[0], p_[0]))
tab = pd.DataFrame(rows, columns=["reading", "comparison", "metric", "t", "p"]); print(tab[tab.reading == "main"].round(3).to_string(index=False)); print("smallest p by reading:", tab.groupby("reading").p.min().round(3).to_dict())
X = get("static", "main")
for o in OFFSETS:
    h = []
    for c in SUB:
        a, b = COMP[c]; s = a | b
        for nm, hi in ((f"{c}, first lower", b), (f"{c}, first higher", a)):
            q = T.nbs(X[s], hi[s], rng_for(cid, o), 50000 if o == 0 else 10000)[1]; h.append((nm, q[0]["n"], round(min(q[0]["p_extent"], q[0]["p_intensity"]), 3)) if q else (nm, 0, None))
    print("NBS, seed +%d:" % o, h)
a, b = COMP["medicated - CTR"]; print("variant, edge-wise index on the whole-group network:", {c: round(compare(ENI["main"], c, rng_for(cid))[1][0], 4) for c in SUB})
fig, ax = plt.subplots(1, 3, figsize=(10, 2.8)); [groups(ax[j], {"medicated": GS["main"][med, j], "unmedicated": GS["main"][unmed, j], "CTR": GS["main"][ctr, j]}, f"Static {m}", m) for j, m in enumerate(("strength", "clustering", "CPL"))]; plt.tight_layout(); plt.show()
''','claim:static-no-subgroup-difference'); result('static-no-subgroup-difference')
code('''
def corr(X, score, group, rng, nperm=T.NPERM):
    m, cov = GROUP[group]; return T.perm_corr(np.asarray(X)[m], SCORE[score][m], [c[m] for c in cov], rng, nperm)
def grid(metrics, scores, group, cid, off=0, skip=()):
    """Correlations of every metric (people x states) with every score; permutation p only where some |r| > 0.5, the paper's rule for reporting. Returns those with |r| > 0.5 and corrected p < 0.05."""
    r_ = rng_for(cid, off); hits = []; top = (0, None)
    for s in scores:
        for m, X in metrics.items():
            if (m, s) in skip: continue
            r, _, n = corr(X, s, group, np.random.default_rng(0), 2); b = np.nanmax(np.abs(r)) if np.isfinite(r).any() else 0
            if b > top[0]: top = (round(float(b), 2), (m, s))
            if b > .5: r, p, n = corr(X, s, group, r_); hits += [f"{m}[{j + 1}] x {s}: r = {r[j]:+.2f}, p = {p[j]:.3f}, n = {n[j]}" for j in range(len(r)) if p[j] < .05 and abs(r[j]) > .5]
    return hits, top
def resid_pair(x, score, group):
    m, cov = GROUP[group]; y = SCORE[score][m]; x = np.asarray(x)[m]; ok = np.isfinite(x) & np.isfinite(y) & np.all([np.isfinite(c[m]) for c in cov], 0); z = [c[m][ok] for c in cov]
    return T.residual(y[ok], z), T.residual(x[ok], z)
STAT = {rd: {"strength": G[:, [0]], "clustering": G[:, [1]], "CPL": G[:, [2]]} for rd, G in GS.items()}
def static_corr(cid, score, group, sign=(-1, -1, 1)):
    """The three static metrics with one score: r, p and how many meet the criterion, in every reading and over five seeds."""
    for rd, M in STAT.items():
        o = [corr(X, score, group, rng_for(cid)) for X in M.values()]; k = sum(r[0] * g > .5 and p[0] < .05 for (r, p, n), g in zip(o, sign)); print(f"{rd:17s}", " | ".join(f"{m} r = {r[0]:+.3f}, p = {p[0]:.4f}" for m, (r, p, n) in zip(M, o)), f"| n = {o[0][2][0]} | meet the criterion: {k} of 3")
    print("main, five seeds: p =", [[round(corr(X, score, group, rng_for(cid, o))[1][0], 4) for X in STAT["main"].values()] for o in OFFSETS])
    fig, ax = plt.subplots(1, 3, figsize=(11, 2.9))
    for a, (m, X) in zip(ax, STAT["main"].items()): scatter(a, {g: resid_pair(X[:, 0], score, g) for g in ("unmedicated", "medicated")}, f"Static {m} and {score}", f"{score} (residual)", f"{m} (residual)")
    plt.tight_layout(); plt.show()
SYMS = list(SYM) + ["GAS"]
''')
claim('static-no-correlation-whole-group','No static correlation in the whole groups','No significant correlations were found between static connectivity metrics and cognitive or psychopathological measures in either FEP or CTR','Results, Correlation Analysis, Static Connectivity.')
code('''
cid = "static-no-correlation-whole-group"
for rd in READ:
    M = {**STAT[rd], "edgeNI": ENI[rd][:, None]}; print(f"{rd:17s} counted (|r| > 0.5, p < 0.05):", {g: grid(M, list(COG) + (SYMS if g == "FEP" else []), g, cid) for g in ("FEP", "CTR")})
r_ = rng_for(cid); small = []; allr = []
for g in ("FEP", "CTR"):
    for s in list(COG) + (SYMS if g == "FEP" else []):
        for m, X in {**STAT["main"], "edgeNI": ENI["main"][:, None]}.items(): r, p, n = corr(X, s, g, r_); allr.append(r[0]); small += [f"{g}: {m} x {s} r = {r[0]:+.2f}, p = {p[0]:.3f}"] * (p[0] < .05)
print(f"main reading, {len(allr)} correlations; p < 0.05 with smaller |r|:", small)
plt.figure(figsize=(5, 2.6)); plt.hist(allr, 30, color=BLUE); [plt.axvline(v, color="k", ls="--") for v in (-.5, .5)]; plt.title("Static metrics with every score, FEP and CTR (dashed: |r| = 0.5)"); plt.xlabel("r"); plt.ylabel("correlations"); plt.show()
''','claim:static-no-correlation-whole-group'); result('static-no-correlation-whole-group')
claim('static-no-cognition-correlation-subgroups','No static correlation with cognition in the subgroups','No significant correlations were observed between static connectivity metrics and cognitive measures','Results, Subgroup Analysis, Cognition.')
code('''
cid = "static-no-cognition-correlation-subgroups"
for rd in STAT: print(f"{rd:17s}", {g: grid(STAT[rd], COG, g, cid) for g in ("medicated", "unmedicated")})
v = {g: [corr(X, s, g, rng_for(cid), 2)[0][0] for s in COG for X in STAT["main"].values()] for g in ("medicated", "unmedicated")}
plt.figure(figsize=(5, 2.6)); plt.hist(list(v.values()), 20, color=[BLUE, ORANGE], label=list(v)); [plt.axvline(x, color="k", ls="--") for x in (-.5, .5)]; plt.title("Static metrics with the 11 cognitive scores (dashed: |r| = 0.5)"); plt.xlabel("r"); plt.ylabel("correlations"); plt.legend(); plt.show()
''','claim:static-no-cognition-correlation-subgroups'); result('static-no-cognition-correlation-subgroups')
for cid,sc,g,t,q,src in [('figs4-static-pftd-medicated','PFTD','medicated','Static metrics and formal thought disorder, medicated FEP','In medicated FEP, strength and clustering coefficient were negatively correlated, and CPL was positively correlated with PFTD','Figure S4, top row (r = -0.5, -0.5, 0.5).'),
  ('figs4-static-bizb-unmedicated','BIZB','unmedicated','Static metrics and bizarre behavior, unmedicated FEP','A similar pattern was observed in unmedicated FEP with bizarre behavior (BIZB) scales','Figure S4, bottom row (r = -0.5, -0.5, 0.5).'),
  ('figs7-static-ana-unmedicated','ANA','unmedicated','Static metrics and anhedonia, unmedicated FEP','In unmedicated FEP, strength and clustering coefficient were negatively correlated, and CPL was positively correlated with anhedonia-asociality (ANA) and avolition-apathy (AVA) scales','Figure S7, top row (r = -0.7, -0.7, 0.7).'),
  ('figs7-static-ava-unmedicated','AVA','unmedicated','Static metrics and avolition, unmedicated FEP','In unmedicated FEP, strength and clustering coefficient were negatively correlated, and CPL was positively correlated with anhedonia-asociality (ANA) and avolition-apathy (AVA) scales','Figure S7, bottom row (r = -0.7, -0.7, 0.6).')]:
    claim(cid,t,q,src); code(f'static_corr("{cid}", "{sc}", "{g}")','claim:'+cid); result(cid)

md('## Brain network states')
code('''
def stack(rd, who=ids):
    v = [R[s]["V"][rd] for s in who]; return np.concatenate(v).astype(np.float32), np.concatenate([R[s]["G"][rd] for s in who]), np.r_[0, np.cumsum([len(x) for x in v])]
def solve(X, G, st, rng, norm="raw", center=True, restarts=200):
    """k = 5 states, backfit, metrics. norm: raw [O6 a], gcp (each window over its GCP) [O6 b], centred (a further variant)."""
    Y = {"raw": lambda: X, "gcp": lambda: X / X.std(1, keepdims=True), "centred": lambda: states.unit(X) * 48}[norm]()
    C, info = states.cluster(Y, 5, rng, restarts=restarts); del Y
    raw, lab, _ = states.backfit(X, C, st, center=center); rc = states.unit(X) @ states.unit(C).T; ru = states.unit(X, False) @ states.unit(C, False).T
    M, tot, totc = states.state_metrics(X, G, lab, rc, ru, st, 5)
    return dict(C=C, info=info, raw=raw, lab=lab, M=M, tot=tot, totc=totc, N=states.node_strength(C))
t = time.time(); SOL = {}; SEEDS = {}; cid = "fig3-bns-topography"
with states.threads(4):
    X, G, st = stack("main")
    for o in OFFSETS: SEEDS[o] = solve(X, G, st, rng_for(cid, o))
    SOL["main"] = SEEDS[0]; SOL["gcp_normalised"] = solve(X, G, st, rng_for(cid), "gcp"); SOL["uncentred_backfit"] = solve(X, G, st, rng_for(cid), center=False)
    SOL["centred_windows"] = solve(X, G, st, rng_for(cid), "centred", restarts=40); MAINX, MAINST = X, st
    for rd in READ[1:]: SOL[rd] = solve(*stack(rd), rng_for(cid))
    SOL["second_sessions"] = solve(*stack("main", second), rng_for(cid))
print(f"{len(SOL) + 4} clusterings in {time.time() - t:.0f} s, {len(MAINX)} windows")
LIST = ["GCP", "GCP_CV", "EV", "coverage", "duration", "occurrence"] + [f"{m}_{s}" for m in ("strength", "clustering", "CPL") for s in ("mean", "SD", "CV")]      # metrics of dynamic-no-other-group-difference
METRICS_OF = lambda s: {**{m: s["M"][m] for m in LIST}, "total EV": s["tot"][:, None]}
i = SOL["main"]["info"]; print("residual variance of the best runs on all windows", np.round(np.sort(i["all"]), 5), "| of the 200 restarts (every tenth window)", q(i["thin_residuals"]), "| most iterations", i["iterations"])
print("total explained variance, mean over people: uncentred", SOL["main"]["tot"].mean().round(3), "(SD", SOL["main"]["tot"].std().round(3), "), with Pearson's correlation", SOL["main"]["totc"].mean().round(3))
m = np.array([R[s]["V"]["main"][::20].astype(float).std() for s in ids[:5]]); print("SD of single-window wPLI", m.mean().round(3), "| of static wPLI across edges", np.mean([R[s]["static"]["main"].std() for s in ids]).round(3))
''')
claim('figs11-five-states','Five states','Five distinct BNS were identified from the EEG dynamic connectivity matrices','Results, Clustering Results; Figure S11B.')
code('''
cid = "figs11-five-states"; ks = range(3, 8); t = time.time()
def scan(X, seed_off, restarts, thin, keep):
    sol = {}
    for k in range(2, 9):                                   # 2 and 8 only as the neighbours that Krzanowski-Lai needs
        C, info = states.cluster(X, k, rng_for(cid, seed_off), restarts=restarts, keep=keep, thin=thin)
        lab = np.concatenate([((X[a:a + 20000] @ C.T) ** 2).argmax(1) for a in range(0, len(X), 20000)]); sol[k] = T._solution(X, lab, k, info["residual"])
    return T.criteria(sol)
def combos(crit, show=True):
    out = {}
    for nm, names in (("11 criteria", T.CRITERIA), ("10 without SV", [c for c in T.CRITERIA if c != "SV"])):
        for flip in (True, False):
            for sc in (False, True):
                v = T.metacriterion(crit, ks, flip, sc, names); out[nm, flip, sc] = (list(ks)[int(np.argmax(v))], list(ks)[1:][int(np.argmax(v[1:]))]); 
                if show: print(f"{nm}, low-is-good {'reversed' if flip else 'as is'}, {'values' if sc else 'ranks'}: {np.round(v, 2)} best k = {out[nm, flip, sc][0]} (k >= 4: {out[nm, flip, sc][1]})")
    return out
with states.threads(4):
    CR = scan(MAINX, 0, 200, 10, 2); print(pd.DataFrame(CR).to_string(float_format=lambda v: f"{v:.4g}")); best = combos(CR)
    for o in OFFSETS[1:]: b = combos(scan(MAINX[::10], o, 40, 1, 1), False); print(f"seed +{o} (every tenth window, 40 restarts): best k", [v[0] for v in b.values()])
print(f"{time.time() - t:.0f} s")
fig, ax = plt.subplots(figsize=(5, 2.8))
for (n_, fl, sc), c in zip([k for k in best if k[1]], (BLUE, ORANGE, GREEN, GREY)): v = T.metacriterion(CR, ks, fl, sc, T.CRITERIA if n_[:2] == "11" else [c_ for c_ in T.CRITERIA if c_ != "SV"]); ax.plot(ks, v / v.max(), "o-", color=c, label=f"{n_}, {'values' if sc else 'ranks'}")
ax.axvline(5, color="k", ls="--", lw=.7); ax.set(title="Meta-criterion, low-is-good criteria reversed (dashed: paper's k)", xlabel="k", ylabel="scaled to its maximum", xticks=list(ks)); ax.legend(fontsize=7); plt.show()
''','claim:figs11-five-states'); result('figs11-five-states')
claim('fig3-bns-topography','What the states are','BNS 2, 4, and 5 were characterized by greater strength in visual regions. BNS 4 was lateralized to the left hemisphere, whereas BNS 5 showed right-hemisphere lateralization ... BNS 2 showed no significant lateralization. BNS 1 and 3 showed greater strength in DMN nodes','Results, Clustering Results; Figure 3.')
code('''
def topography(N):
    Z = np.array([[n[NET == q].mean() for q in states.NETS] for n in N]); z = (Z - Z.mean(1, keepdims=True)) / Z.std(1, ddof=1, keepdims=True)
    return z, (N[:, HEMI == "lh"].sum(1) - N[:, HEMI == "rh"].sum(1)) / N.sum(1)
def describe(N):
    z, li = topography(N); return [f"{states.NETS[int(v.argmax())]}{'*' if v.max() > 1 else ''} ({l:+.3f})" for v, l in zip(z, li)], sum(v.argmax() == states.NETS.index("VIS") for v in z), sum(v.argmax() == states.NETS.index("DMN") for v in z), (z[:, states.NETS.index("VIS")] > 1).sum(), (z[:, states.NETS.index("DMN")] > 1).sum()
z, li = topography(SOL["main"]["N"]); print("main reading: network strength in SD from the mean of the seven networks, and laterality (left - right)/(left + right)"); print(pd.DataFrame(z, columns=states.NETS, index=[f"state {j + 1}" for j in range(5)]).assign(laterality=li, coverage=np.bincount(SOL["main"]["lab"], minlength=5) / len(MAINX)).round(3).to_string())
print("strongest network of each state (* above mean + 1 SD) and laterality; number of states led by VIS, by DMN; number with VIS, DMN prevalent")
for k, s in {**SOL, **{f"seed +{o}": s for o, s in SEEDS.items() if o}}.items(): print(f"  {k:18s}", *describe(s["N"]))
fig, ax = plt.subplots(1, 2, figsize=(11, 3)); im = ax[0].imshow(z, cmap="RdBu_r", vmin=-2.2, vmax=2.2, aspect="auto"); ax[0].set_xticks(range(7), states.NETS); ax[0].set_yticks(range(5), [f"state {j + 1}" for j in range(5)]); ax[0].set_title("Network strength by state (prevalent: above 1)"); plt.colorbar(im, ax=ax[0], label="SD")
N = SOL["main"]["N"]; o = np.argsort(NET, kind="stable"); ax[1].imshow(((N - N.mean(1, keepdims=True)) / N.std(1, keepdims=True))[:, o], cmap="RdBu_r", vmin=-2.5, vmax=2.5, aspect="auto"); e = np.flatnonzero(NET[o][1:] != NET[o][:-1]) + .5; [ax[1].axvline(v, color="k", lw=.6) for v in e]
ax[1].set_xticks([np.mean(np.flatnonzero(NET[o] == q)) for q in dict.fromkeys(NET[o])], dict.fromkeys(NET[o]), fontsize=7); ax[1].set_title("Node strength by state, nodes grouped by network"); plt.tight_layout(); plt.show()
''','claim:fig3-bns-topography'); result('fig3-bns-topography')
claim('dynamic-no-other-group-difference','No other group difference in the states','Among all BNS and graph theory metrics analyzed, the only significant difference between FEP and CTR was a lower coefficient of variation of CPL in BNS 1 for FEP ... these five states were observed in both groups without significant differences in coverage','Results, Pairwise Comparisons; Discussion.')
code('''
def scan_groups(sol, pair, cid, off=0, nperm=T.NPERM):
    r_ = rng_for(cid, off); rows = []
    for m, X in METRICS_OF(sol).items():
        t_, p_ = compare(X, pair, r_, nperm); rows += [(m, j + 1, t_[j], p_[j]) for j in range(len(t_))]
    return pd.DataFrame(rows, columns=["metric", "state", "t", "p"])
def show_scan(pair, cid):
    tab = scan_groups(SOL["main"], pair, cid); print(tab.pivot(index="metric", columns="state", values="p").loc[list(METRICS_OF(SOL["main"]))].round(3).to_string()); f_ = lambda d: [f"{m}[{s}] t = {t_:+.2f}, p = {p_:.3f}" for m, s, t_, p_ in d[d.p < .05].values]
    print("main, significant:", f_(tab)); 
    for o in OFFSETS[1:]: print(f"  seed +{o} (clustering and permutations): ", f_(scan_groups(SEEDS[o], pair, cid, o)))
    for k, s in SOL.items():
        if k != "main": print(f"  {k}:", f_(scan_groups(s, pair, cid)))
    fig, ax = plt.subplots(figsize=(9, 2.8)); ms = list(dict.fromkeys(tab.metric)); ax.axhline(0, color="0.8")
    for j, c in zip(range(1, 6), (BLUE, ORANGE, GREEN, GREY, "#CC79A7")): d = tab[tab.state == j]; ax.scatter([ms.index(m) for m in d.metric], d.t, color=c, s=18, label=f"state {j}", marker="o"); d = d[d.p < .05]; ax.scatter([ms.index(m) for m in d.metric], d.t, s=80, facecolors="none", edgecolors="k")
    ax.set_xticks(range(len(ms)), ms, rotation=40, ha="right", fontsize=7); ax.set(title=f"{pair}: t of every state metric (ring: corrected p < 0.05)", ylabel="t"); ax.legend(fontsize=6, ncol=5); plt.show(); return tab
show_scan("FEP - CTR", "dynamic-no-other-group-difference");
''','claim:dynamic-no-other-group-difference'); result('dynamic-no-other-group-difference')
claim('dynamic-medicated-unmedicated-no-difference','Medicated against unmedicated FEP','No significant differences were observed between medicated and unmedicated FEP','Results, Subgroup Analysis, Pairwise Comparisons.')
code('show_scan("medicated - unmedicated", "dynamic-medicated-unmedicated-no-difference");','claim:dynamic-medicated-unmedicated-no-difference'); result('dynamic-medicated-unmedicated-no-difference')
claim('fig6-medicated-total-ev-lower','Total explained variance in medicated FEP','Medicated FEP exhibited lower total explained variance and a lower coefficient of variation of CPL in BNS 2 compared to CTR','Results, Subgroup Analysis; Figure 6.')
code('''
cid = "fig6-medicated-total-ev-lower"
for k, s in SOL.items():
    a, b = (compare(s[v], "medicated - CTR", rng_for(cid)) for v in ("tot", "totc")); print(f"{k:18s} medicated {s['tot'][med].mean():.4f}, CTR {s['tot'][ctr].mean():.4f}, t = {a[0][0]:+.2f}, p = {a[1][0]:.4f} | with Pearson's correlation in the formula t = {b[0][0]:+.2f}, p = {b[1][0]:.4f}")
print("five seeds: p =", [round(compare(SEEDS[o]["tot"], "medicated - CTR", rng_for(cid, o))[1][0], 4) for o in OFFSETS])
print("unmedicated - CTR: p =", round(compare(SOL["main"]["tot"], "unmedicated - CTR", rng_for(cid))[1][0], 4), "| all FEP - CTR: p =", round(compare(SOL["main"]["tot"], "FEP - CTR", rng_for(cid))[1][0], 4))
fig, ax = plt.subplots(figsize=(5, 2.8)); groups(ax, {"medicated": SOL["main"]["tot"][med], "CTR": SOL["main"]["tot"][ctr], "unmedicated": SOL["main"]["tot"][unmed]}, "Total explained variance, main reading", "proportion"); plt.show()
''','claim:fig6-medicated-total-ev-lower'); result('fig6-medicated-total-ev-lower')
code('''
def total_ev_corr(cid, group):
    for k, s in SOL.items():
        (r, p, n), (rc, pc, _) = (corr(s[v], "PFTD", group, rng_for(cid)) for v in ("tot", "totc")); print(f"{k:18s} r = {r[0]:+.3f}, p = {p[0]:.4f}, n = {n[0]} | with Pearson's correlation in the formula r = {rc[0]:+.3f}, p = {pc[0]:.4f}")
    v = [corr(SEEDS[o]["tot"], "PFTD", group, rng_for(cid, o)) for o in OFFSETS]; print("five seeds:", [(round(r[0], 3), round(p[0], 4)) for r, p, n in v])
    fig, ax = plt.subplots(figsize=(4.5, 2.9)); scatter(ax, {group: resid_pair(SOL["main"]["tot"], "PFTD", group)}, f"Total explained variance and PFTD, {group}", "PFTD (residual)", "total EV (residual)"); plt.show()
''')
claim('fig5b-total-ev-pftd','Total explained variance and formal thought disorder, all FEP','a significant negative correlation was observed between total explained variance and Positive Formal Thought Disorder (PFTD) scores in FEP','Results, Correlation Analysis; Figure 5B.')
code('total_ev_corr("fig5b-total-ev-pftd", "FEP")','claim:fig5b-total-ev-pftd'); result('fig5b-total-ev-pftd')
claim('figs5-total-ev-pftd-medicated','The same in medicated FEP','In medicated FEP, total explained variance was negatively correlated with PFTD','Results, Positive Symptoms; Figure S5 (r = -0.5, p = 0.0094).')
code('total_ev_corr("figs5-total-ev-pftd-medicated", "medicated")','claim:figs5-total-ev-pftd-medicated'); result('figs5-total-ev-pftd-medicated')
claim('dynamic-no-other-correlation-whole-group','No other correlation in the whole groups','No other connectivity-derived features were significantly correlated with cognitive or psychopathological scales','Results, Correlation Analysis, Dynamic Connectivity.')
code('''
cid = "dynamic-no-other-correlation-whole-group"          # fig5a's pair (occurrence and social cognition) and fig5b's are left out as the criterion says; no state is BNS 1, so the first is left out in every state
skip = {("occurrence", "SOC COG"), ("total EV", "PFTD")}
for k, s in {**SOL, **{f"seed +{o}": s for o, s in SEEDS.items() if o}}.items(): print(f"{k:18s}", {g: grid(METRICS_OF(s), list(COG) + (SYMS if g == "FEP" else []), g, cid, int(k[6:]) if k[:4] == "seed" else 0, skip) for g in ("FEP", "CTR")})
for g in ("CTR", "FEP"): r, p, n = corr(SOL["main"]["M"]["occurrence"], "SOC COG", g, rng_for(cid)); print(f"left out: occurrence x SOC COG in {g}: r =", r.round(2), "p =", p.round(3))
v = {g: np.concatenate([corr(X, s, g, rng_for(cid), 2)[0] for s in list(COG) + (SYMS if g == "FEP" else []) for X in METRICS_OF(SOL["main"]).values()]) for g in ("FEP", "CTR")}
plt.figure(figsize=(5, 2.6)); plt.hist(list(v.values()), 40, color=[BLUE, ORANGE], label=[f"{k} ({len(x)})" for k, x in v.items()]); [plt.axvline(x, color="k", ls="--") for x in (-.5, .5)]; plt.title("State metrics with every score (dashed: |r| = 0.5)"); plt.xlabel("r"); plt.ylabel("correlations"); plt.legend(); plt.show()
''','claim:dynamic-no-other-correlation-whole-group'); result('dynamic-no-other-correlation-whole-group')
code('''
def gcp_corr(cid, score):
    """GCP of the five states (corrected over states) and total EV (not corrected) with one score in unmedicated FEP: how many of the six are negative with |r| > 0.5 and p < 0.05."""
    def one(s, o=0):
        r_ = rng_for(cid, o); a = corr(s["M"]["GCP"], score, "unmedicated", r_); b = corr(s["tot"], score, "unmedicated", r_); r, p = np.r_[a[0], b[0]], np.r_[a[1], b[1]]; return r, p, a[2], int(((r < -.5) & (p < .05)).sum())
    for k, s in {**SOL, **{f"seed +{o}": None for o in OFFSETS[1:]}}.items():
        r, p, n, h = one(SEEDS[int(k[6:])], int(k[6:])) if s is None else one(s); print(f"{k:18s} GCP r = {r[:5].round(3)}, p = {p[:5].round(3)} | total EV r = {r[5]:+.3f}, p = {p[5]:.4f} | meet the criterion: {h} of 6")
    fig, ax = plt.subplots(2, 3, figsize=(11, 5.4)); ax = ax.ravel()
    for j in range(5): scatter(ax[j], {g: resid_pair(SOL["main"]["M"]["GCP"][:, j], score, g) for g in ("unmedicated", "medicated")}, f"State {j + 1}", f"{score} (residual)", "GCP (residual)")
    scatter(ax[5], {g: resid_pair(SOL["main"]["tot"], score, g) for g in ("unmedicated", "medicated")}, "Total explained variance", f"{score} (residual)", "total EV (residual)"); plt.tight_layout(); plt.show()
''')
QN='The same directional pattern was observed across most BNS for both connectivity-derived and graph theory metrics, with particularly strong correlations for ANA and AVA'
claim('figs8-gcp-ana-unmedicated','GCP, total explained variance and anhedonia, unmedicated FEP',QN,'Results, Negative Symptoms; Figure S8 (r = -0.6 to -0.7).')
code('gcp_corr("figs8-gcp-ana-unmedicated", "ANA")','claim:figs8-gcp-ana-unmedicated'); result('figs8-gcp-ana-unmedicated')
claim('figs9-gcp-ava-unmedicated','GCP, total explained variance and avolition, unmedicated FEP',QN,'Results, Negative Symptoms; Figure S9 (r = -0.5 to -0.7).')
code('gcp_corr("figs9-gcp-ava-unmedicated", "AVA")','claim:figs9-gcp-ava-unmedicated'); result('figs9-gcp-ava-unmedicated')
claim('figs2-pca-dimensionality','How interdependent the metrics are','The first 5 principal components explained 62%, and the first 10 explained 79% of the total variance; the effective dimensionality of the metric space, estimated as the participation ratio of the eigenvalue spectrum, was 9.6','Methods, Statistical Analysis; Appendix 1; Figure S2.')
code('''
S16 = LIST + ["GCP_SD"]; EXP = ((62, 6.2), (79, 7.9), (9.6, .96))
def pca(sol, names, scale):
    X = np.column_stack([sol["M"][m] for m in names] + [sol["tot"]]); miss = np.isnan(X).sum(); X = np.where(np.isnan(X), np.nanmean(X, 0), X); X = X - X.mean(0); X = X / X.std(0) if scale else X
    e = np.linalg.svd(X, compute_uv=False) ** 2; c = 100 * np.cumsum(e) / e.sum(); return X.shape[1], (c[4], c[9], e.sum() ** 2 / (e ** 2).sum()), c, miss
for k, s in {**SOL, **{f"seed +{o}": s for o, s in SEEDS.items() if o}}.items():
    for nm, names in (("a", S16), ("b", S16 + ["duration_SD", "duration_CV"])):
        for sc in (True, False):
            if k != "main" and (not sc): continue
            n_, v, c, miss = pca(s, names, sc); print(f"{k:18s} ({nm}) {n_} metrics, {'z-scored' if sc else 'unscaled'}: 5 components {v[0]:.1f}%, 10 components {v[1]:.1f}%, participation ratio {v[2]:.2f}, within tolerance: {sum(abs(x - e) <= t_ for x, (e, t_) in zip(v, EXP))} of 3 (missing values set to the mean: {miss})")
c = pca(SOL["main"], S16, True)[2]; plt.figure(figsize=(5, 2.8)); plt.plot(range(1, 31), c[:30], "o-", ms=3, color=BLUE, label="this attempt, (a) z-scored"); plt.errorbar([5, 10], [62, 79], [6.2, 7.9], fmt="s", color=ORANGE, label="paper, with tolerance"); plt.title("Variance explained by the state metrics' components"); plt.xlabel("components"); plt.ylabel("cumulative %"); plt.legend(); plt.show()
''','claim:figs2-pca-dimensionality'); result('figs2-pca-dimensionality')

md(T.get('numbered_intro','## Claims on numbered states'))
code('''
# For each finding on a numbered state: the test in each of the five states, as the criterion defines it. Blocked claims: no outcome is drawn from this table.
CORR = [("fig5a-occurrence-bns1-social-cognition", "occurrence", "SOC COG", "CTR", -1), ("fig7a-coverage-bns2-social-cognition", "coverage", "SOC COG", "unmedicated", -1), ("fig7b-occurrence-bns5-social-cognition", "occurrence", "SOC COG", "unmedicated", 1),
        ("figs3-gcp-ev-cognition", "EV", "SOC COG", "unmedicated", -1), ("figs3-gcp-ev-cognition", "EV", "SOC COG", "unmedicated", 1), ("figs3-gcp-ev-cognition", "GCP_CV", "WM", "unmedicated", -1), ("figs3-gcp-ev-cognition", "EV", "VIS", "medicated", -1),
        ("figs5-gcp-bizb-unmedicated", "GCP", "BIZB", "unmedicated", -1), ("figs5-gcp-cv-bns5-hallucinations", "GCP_CV", "HALL", "unmedicated", -1),
        ("figs6-graph-bizb-unmedicated", "CPL_mean", "BIZB", "unmedicated", 1), ("figs6-graph-bizb-unmedicated", "strength_CV", "BIZB", "unmedicated", 1), ("figs6-graph-bizb-unmedicated", "clustering_CV", "BIZB", "unmedicated", 1), ("figs6-graph-bizb-unmedicated", "strength_mean", "BIZB", "unmedicated", -1), ("figs6-graph-bizb-unmedicated", "clustering_mean", "BIZB", "unmedicated", -1)]
CORR += [("figs10-graph-ava-unmedicated", m, "AVA", "unmedicated", g) for m, g in (("strength_mean", -1), ("clustering_mean", -1), ("CPL_mean", 1))]
CORR += [(c, m, s, gr, g) for c, s, gr in (("fig8a-graph-bns5-alogia", "ALO", "unmedicated"), ("fig8b-graph-bns5-attention", "ATT", "unmedicated"), ("fig8b-graph-bns5-attention", "ATT", "medicated")) for m, g in (("strength_mean", -1), ("clustering_mean", -1), ("CPL_mean", 1))]
CORR += [("fig8b-temporal-bns4-attention", m, "ATT", "medicated", 1) for m in ("coverage", "duration", "occurrence")]
meets = lambda r, p, g: int(((r * g > .5) & (p < .05)).sum())
OTHER = {k: s for k, s in SOL.items() if k != "main"}
print("correlations: r in states 1 to 5 (corrected p), and how many states meet the criterion in the main reading; then in the other readings")
for c, m, s, gr, g in CORR:
    r, p, n = corr(SOL["main"]["M"][m], s, gr, rng_for(c)); o = {k: meets(*corr(v["M"][m], s, gr, rng_for(c), 2000)[:2], g) for k, v in OTHER.items()}
    print(f"{c}: {m} x {s}, {gr}, expected {'+' if g > 0 else '-'}\\n     ", "  ".join(f"{a:+.2f} ({b:.3f})" for a, b in zip(r, p)), f"| {meets(r, p, g)} of 5 | others", list(o.values()))
print("\\nCV of CPL: t in states 1 to 5 (corrected p)")
for c, pair in (("fig4-cpl-cv-bns1-lower", "FEP - CTR"), ("fig6-medicated-cpl-cv-bns2-lower", "medicated - CTR"), ("fig6-unmedicated-cpl-cv-bns1-lower", "unmedicated - CTR"), ("unmedicated-lacks-medicated-differences", "unmedicated - CTR")):
    f_ = lambda s, n_: compare(s["M"]["CPL_CV"], pair, rng_for(c), n_); t_, p_ = f_(SOL["main"], T.NPERM); print(f"{c}: {pair}", "  ".join(f"{a:+.2f} ({b:.3f})" for a, b in zip(t_, p_)), "| states lower with p < 0.05, other readings:", [int(((a < 0) & (b < .05)).sum()) for a, b in (f_(s, 2000) for s in OTHER.values())])
print("order of the other readings:", list(OTHER))
fig, ax = plt.subplots(1, 3, figsize=(11, 2.8)); [groups(ax[i], {f"{j + 1}{g[0]}": SOL["main"]["M"]["CPL_CV"][m, j] for j in js for g, m in (("FEP", fep), ("CTR", ctr))}, f"CV of CPL, states {js[0] + 1} and {js[-1] + 1} (F: FEP, C: CTR)", "CV") for i, js in enumerate(((0, 1), (2, 3), (4,)))]; ax[2].set_title("CV of CPL, state 5 (F: FEP, C: CTR)", fontsize=9); plt.tight_layout(); plt.show()
''','numbered-states')
md(T.get('numbered_text','TODO'))
md(T.get('summary','## Summary\n\nTODO'))
code('print(f"notebook run time {(time.time() - t_start) / 60:.0f} min")')
nb=nbf.v4.new_notebook(cells=cells,metadata={'kernelspec':{'name':'python3','display_name':'Python 3','language':'python'},'language_info':{'name':'python'}})
for i,c in enumerate(nb.cells): c['id']=f'c{i:03d}'
nbf.write(nb,OUT)
PYEOF
cd $TMPDIR/w; cat > dev.py <<'E'
# run the notebook's code with the cached recordings in place of the 26 min stage
import sys,pickle,io,re,contextlib,time,traceback,nbformat; E='entries/aubonnet-2026'; sys.path.insert(0,E)
import prep,source,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
if __name__=='__main__':
    D={d['id']:d for d in pickle.load(open('full.pkl','rb')) if 'error' not in d}; D.update({d['id']:d for d in pickle.load(open('full_t.pkl','rb'))})
    for k,d in D.items(): d.setdefault('zero_s',{'sub-2124':21.,'sub-2135':14.,'sub-2176A':11.}.get(k,0.)); d.setdefault('tp9_sd',12. if not k.endswith('A') else float('nan'))
    def ra(jobs,workers=4):
        for j in jobs: yield D.pop(j['id'])
    prep.run_all=ra; source.roi_operators_threaded=lambda *a,**k: pickle.load(open('W3.pkl','rb'))
    nb=nbformat.read(E+'/reproduce_aubonnet_2026.ipynb',4); ns={'__name__':'nb'}; n=0
    def show(*a,**k):
        global n; n+=1; plt.savefig(f'fig/{cur}_{n}.png',dpi=70); plt.close('all')
    plt.show=show
    for c in nb.cells:
        if c.cell_type!='code': continue
        cur=(c.metadata.get('tags') or [c.id])[0].replace(':','_'); t=time.time(); print(f'\n######## {cur}',flush=True)
        try: exec(compile(c.source,cur,'exec'),ns)
        except Exception: traceback.print_exc(file=sys.stdout)
        print(f'[{time.time()-t:.0f}s]',flush=True)
E
rm -rf fig; mkdir -p fig; $TMPDIR/v/bin/python build.py && HOME=$TMPDIR/home timeout 2400 $TMPDIR/v/bin/python dev.py > dev.log 2>&1; grep -n "Error\|Traceback" dev.log | head -20; grep "^\[" dev.log | tr '\n' ' '; wc dev.log; date -u
```

```
248:Traceback (most recent call last):
253:TypeError: can't multiply sequence by non-int of type 'numpy.bool'
307:Traceback (most recent call last):
312:TypeError: 'list' object is not callable
[0s] [6s] [0s] [53s] [0s] [0s] [0s] [0s] [0s] [0s] [0s] [0s] [0s] [0s] [0s] [0s] [0s] [51s] [0s] [0s] [1s] [0s] [49s] [0s] [0s] [0s] [0s] [0s] [0s] [0s] [430s] [479s] [0s] [5s] [3s] [0s] [0s] [0s] [0s] [2s] [0s] [1s] [1s] [0s] [1s] [0s]   633  8100 53545 dev.log
Fri Jan  1 11:07:36 UTC 2027
Shell cwd was reset to
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user's (single) task message, essentials verbatim:

> You are the author of a reproduction attempt in the reproduction registry. The repository is checked out in the current directory. Follow docs/protocol.md exactly; it is the whole method. [...] do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough.
> Target: paper doi:10.1007/s10548-026-01249-9, "What Static Connectivity Misses: Dynamic Alpha-Band Brain Network States in First-Episode Psychosis", on OPENNEURO:ds003947 and OPENNEURO:ds003944. [...] use every one of them that a claim needs, as each claim's `datasets` says. A reader has written the claims file in `claims/aubonnet-2026.yaml` [...] The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6). Read the files of the pinned snapshot (1.0.1, DOI 10.18112/openneuro.ds003947.v1.0.1 / ds003944.v1.0.1) anonymously [...] with pandas or fsspec, reading into memory. [...] Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it.
> Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Draw the plots the protocol asks for (step 3, "Plots"), and look at each one in the executed copy before you finish: save its image to a temporary file and open it. Do not commit or push: the workflow commits your changes.
> Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md [`pilot-21`]; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53117919024". Date 2027-01-01.
> Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently: when the claims file does not give it, take it from the paper and cite the passage; where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper.
> Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise.
> Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole.
> Time: this run started at 09:17 UTC and is stopped at 14:17 UTC [...] Check the clock with `date -u` between steps. At 13:32 UTC stop analysing and finish, as docs/protocol.md says: record each claim not yet tested as blocked (`too_large` where the computation stopped it, with how far it got), write the record, and run the entry's checks.

Constraints from system/harness still in force:
- Sandbox: default to sandboxed commands; treat given dirs/hosts/credentials as the boundary; use `$TMPDIR` (/tmp/claude-1001) for temp files, not `/tmp`; never stage/commit placeholders. Do not commit or push.
- Private user/project details must not go to outside services; use they/them for people; no sexual/real-person photo editing etc.
- Repeated system reminder (several times): "From now on, make slow commands finish sooner. Still run every test and check you normally would, just as often, including the slow ones. Split slow commands ... into parts that don't depend on each other and run them at the same time in one tool call. When you write a script to check or measure something, make it finish in about a minute, unless you need a longer run to get a reliable answer. Don't save time in a way that could overload the computer, damage the user's project, or make the results less reliable. Before deleting something you didn't create, look at what it contains, and ask first if it holds anything the user didn't mention."
- Give short progress updates when there is something to tell.

## 2. Key Technical Concepts

Protocol points to obey: notebook order (header with versions, why pinned, text read, claims table; `sanity`-tagged cell; one section per tested claim with `claim:<id>` tag, quote claim, print numbers, plot, breakdown, end with "**Result: ...**"; summary table + differences + dataset findings). `finding-<short-name>` tagged cells for data findings (plot for critical/major, or a comment why none). Seeds: `zlib.crc32(b"aubonnet-2026/<claim id>")`, +1 second generator; results also under seed +1000, +2000, +3000, +4000 with range in notes and `seed_sensitive: true` if the outcome differs. No embedded images/long literal number lists, no local paths (`"/tmp/..."`, `"~/..."`), no unseeded rng, no `np.random.<draw>`. Notebook must name each dataset and version 1.0.1. Notebook under 60 min. Notebooks committed without outputs. If any outcome is not/partially reproduced, README and notebook summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." Attempt record `attempts/aubonnet-2026-01.yaml` (schema_version 3, format like attempts/fouke-2025-01.yaml: schema_version, id, datasets list [archive, id, version, doi, relation primary], paper, date, entry, provenance{kind, accountable{name}, agent{harness, model, protocol}, runner{platform,url}}, inputs, outcomes[claim,outcome,blocked_by,notebook,output,measured,assumed,seed_sensitive,notes,deviations], findings[kind,about,statement,severity,datasets,notebook,output,versions...]); validate with schemas/attempt.schema.json. Findings about data need `severity`, `datasets` (openneuro-ds003944 / openneuro-ds003947), and notebook+output tag when critical/major.

Pipeline (main reading + one-at-a-time variants): 250 Hz resample; 1 Hz FIR high-pass; flat/line-noise(5)/corr<0.6 channels; notch 60,120; ASR cutoff 20; PICARD + ICLabel; interpolate; average ref; 2nd ICA; fsaverage 3-shell OpenMEEG, eLORETA; 68 DK regions; wPLI 600 ms/50% overlap, first 979 windows; BCT graph metrics; modified k-means k=5; GMD backfit + <5-window smoothing; max-stat permutation tests.

## 3. Files and Code Sections

Repo (all new, created by me under `entries/aubonnet-2026/`; nothing pre-existing was modified):
- `prep.py`: `snapshot(ds, tag)`, `fetch`, `load_eeg` (returns x, names, zero_seconds, sd), `bad_channels`, `_fit_eeg_distribution`/`_gdatav4` fast versions, `asr`, `clean_window_mask`, `picard32`, `ica_reject(x, info, rules)`, `preprocess`, `_info`, `wpli_hilbert`, `wpli_fourier`, `graph_metrics`, `READINGS` (main, iclabel_flags, windows_deleted, plain_mean, window_spectrum), `process(job)`, `run_all(jobs, workers=4)`; constants FS=250, BAND, STEP=0.3, NWIN=979, NROI=68, TRIL. Job dict: id, url, names, sfreq, W (={"flip","mean"}), pos, seed. Result dict: id, zero_s, tp9_sd, seconds, sd_uV, load_s, raw_psd, cz, log, clean_psd, V{reading: float16 windows x 2278}, G{windows x 3}, alpha{68}, static{2278}, Gstatic{3: strength, clustering, CPL}, times; or id+error. (zero_s/tp9_sd were added after the full cached pass, NOT yet run.)
- `source.py`: `roi_operators_threaded(arrays, montage_pos, threads=4, **kw)` -> (ops{dataset: flip, mean, nsrc}, labels); fetches fsaverage via `mne.datasets.fetch_fsaverage` into a temp dir (osf.io/3bxqt v2 md5 5133fe92b7b8f03ae19219d5f46e4177; osf.io/7ve8g v4 md5 b31509cdcf7908af6a83dc5ee8f49fb1); ~143 s with OpenMEEG ico3. Electrode template montage "colin27_1005". Note `roi_operators_threaded` passes no kw through (only arrays, montage_pos); threaded path itself not yet tested (only `roi_operators` was). `mk(union)` uses names mapped by prep.NAMES.
- `states.py`: `threads(n)` context manager, RSN/NETS/NODE_NET (Figure S12 table), `kmeans`, `cluster(X,k,rng,restarts=200,keep=5,thin=10)` -> (C, info), `unit(X, center)`, `backfit(X,C,starts,min_len=5,center=True)` -> raw, lab, r; `state_metrics(X,G,lab,rc,ru,starts,k)` -> M, tot (uncentred EV), tot_c (Pearson EV); METRICS list = GCP, GCP_CV, GCP_SD, EV, coverage, duration, occurrence, strength/clustering/CPL × _mean/_SD/_CV (first 16), then duration_SD, duration_CV, EV_mean, EV_centred; `node_strength(C)`.
- `stats_tests.py`: `perm_ttest(X,g,rng,nperm)`, `perm_corr(X,y,cov,rng,nperm)` -> r,p,n; `residual`; `nbs(X,hi,rng,nperm=50000,thr=2.5)` -> t, comps, fdr; `anova_between(Y,a,b)`; `_solution`, `criteria(sol)`, `metacriterion(crit,ks,flip,scaled,names)`, CRITERIA, LOW_IS_GOOD. 
- `plots.py`: `groups(ax,data,title,ylabel)`, `scatter(ax,sets,title,xlabel,ylabel)`, colours.
- `entry.yaml` (one notebook `reproduce_aubonnet_2026.ipynb`, runtime_minutes 45, helpers listed, related IDs) and `requirements.in` (asrpy, matplotlib, mne, mne-icalabel, nibabel, numba, numpy<2.4, onnxruntime, openmeeg, pandas, python-picard, scipy, threadpoolctl; may need scikit-learn/ipykernel/nbconvert only if lock/run complains).
- Still missing: the notebook, README.md, lock file, attempt record, (questions file only if needed).

Dev area `$TMPDIR/w` (=/tmp/claude-1001/w), venv python `$TMPDIR/v/bin/python` (set `export HOME=$TMPDIR/home`): `ds003944.pkl`, `ds003947.pkl` (file lists), `meta.pkl` (per-recording d,s,h,c,j,size,key,url), `demo.pkl` (participants+phenotypes, 143 rows, `ds` column), `W3.pkl` (ops, labels), `full.pkl` (3.2 GB, 140 good + 3 errored), `full_t.pkl` (the 3 re-run: sub-2124, sub-2135, sub-2176A), `small.pkl`, `V_<reading>.npy`, `states.pkl`, `common.py` (loads all, `getX(reading)`, `ids`, `p`, `fep`, `med`, `A`), a3–a8 survey scripts. Cached pass used seed `zlib.crc32(b'aubonnet-2026/fig2-static-strength-lower')`; preprocessing code unchanged since, so results are reusable for dev by replacing `prep.run_all` with a cached generator (stub zero_s, tp9_sd).
- Supplement images in `$TMPDIR/supp`; Figures S1, S3, S5, S6, S8, S10, S11, S12 were viewed.

## 4. Errors and fixes
- asrpy needs numpy<2.4 (array-to-scalar TypeError; 2.4.6 also fails) -> pinned numpy<2.4.
- asrpy `block_covariance` fails unless length is a multiple of 100 -> calibration data trimmed.
- asr memory 4.4 GB -> mem_splits 15, now 1.3 GB per process.
- OpenMEEG timeouts -> ico3 mesh, one forward for the union of channels, threads.
- Flat in all channels > 5 s (3 recordings) -> keep all channels as EEGLAB's clean_flatlines does.
- `FPz` name -> `Fpz` mapping; montage standard_1005 deprecated -> colin27_1005.
- k-means "centred" variant's lateralisation index is meaningless (strength sums near 0).
- Mid-task system message about an image: coordinates note only (S8 image shown scaled 1.41); no action needed.

## 5. Problem Solving: checks run and results

Data: 82 + 61 = 143 recordings; 5 people twice (sub-2174/2174A, 2176/2176A, 2177/2177A, 2193/2193A, 2221/2221A; identical scores and CPZ, ages differ by days; max Cz cross-correlation over all pairs 0.127, so separate sessions, no duplicate traces; no duplicate checksums). Dropping the "A" repeat gives 138 people, 78 FEP, 60 CTR, 51 medicated, 27 unmedicated (25 dose 0 + 2 with no dose, sub-2000 and sub-2054). README says the 10 "A" people in ds003944 come from Task 2, not that five are repeats. Main choice: non-A session; A sessions as variant.
- 55 files sampled at 3000 Hz (54 ds003947, 1 ds003944 sub-2140A), paper says 1000 Hz. Durations 300 to 397 s; all ≥ 979 windows.
- Zero-filled gaps in all channels: sub-2124 2.0–23.0 s, sub-2135 4.0–18.0 s, sub-2176A 1.0–12.0 s (undocumented).
- SAPS/SANS missing for sub-2015, sub-2178; paper counts missing as 0 (means and presence counts then match Tables S1/S2 exactly); GAS missing for sub-2015, 2178 (51.08 med, 43.5 unmed). SANS Q8 (Inappropriate Affect) is labelled Alogia in sans.json but the paper counts it in AFB (Q1–8 AFB, Q9–13 ALO; AFB mean 8.94, ALO 3.22 match). Scales are sums including global rating: HALL SAPS 1–7, DELU 8–20, BIZB 21–25, PFTD 26–34, AVA SANS 14–17, ANA 18–22, ATT 23–25.
- Cognitive means match S1 (Overall 36.75/50.10, SocCog 44.53/54.10, FullIQ 105.4/109.38, Matrix 54.08/58.72, Vocab 51.79/52.08). Columns: ATT_VIGTSCR, SPEEDTSCR, WMTSCR, VERBTSCR, VISTSCR, RPSTSCR, SOCCOGTSCR, OVERALLTSCR, FULL2IQ, VOCAB_TS, MATRIX_TS; GAS; CPZ_at_scan.
- EEGReference is "TP9" but ds003944 has a live TP9 channel (sd ~12 µV) and ds003947 has no TP9; no electrode positions; .vhdr channel names are EEG001… not those of channels.tsv. Newest snapshot of both datasets is 1.0.1 (1.0.0 and 1.0.1 only), so pinned = newest = paper's.
- Two channel arrays match dataset exactly (array readings a and b identical).

Validation: fast ASR fit identical to original (0 diff), topo maps 1e-10; operator ico3 OpenMEEG vs MNE ico4 r ≥ 0.999; PICARD same optimum. Edge-level connectivity is sensitive to ICA solution (V r as low as 0.22 in weak-alpha recordings) though mean graph metrics are stable. Full pass: 26 min 17 s, 4 workers; 0 to 9 bad channels; argmax rule keeps median 27 then 24 ICs, flag rule 49. Preprocessing seed only affects RANSAC; five-seed repeat of preprocessing unaffordable (state as deviation).

Survey results (main; seed 0/2000 perms unless noted; final numbers must come from the notebook):
- Static FEP vs CTR: strength 38.36 vs 38.96 t −1.73 p .085; clustering p .085; CPL p .10; all readings p .077–.13 -> strength, clustering not_reproduced; CPL no difference reproduced. Subgroups all p > .1.
- NBS main FEP<CTR: one network 75 edges, 44 nodes, p .045 extent/.045 intensity; FDR 0 edges; others 80/.042, 89/.039, 57/.051 (plain_mean), 49/.049; med-CTR 48 edges p .062; un-CTR p≥.16; med-un none -> figs1 partially_reproduced (assumed); edge index reproduced but circular; static-no-subgroup-difference reproduced.
- ANOVA: group F 4.42 p .037, array F 0.51 p .48, interaction F 2.48 p .12 (all readings same pattern) -> both reproduced.
- Meta-criterion: max at k=5 with flip=True for ranks and scaled, with 11 and 10 criteria; not with flip=False -> reproduced.
- States: no DMN-strongest state in any reading; VIS, MOT (LI +0.03 and −0.03), SAN states; LI ≤ 0.03 -> fig3 not_reproduced; no matching to BNS numbers -> claims on numbered states "cannot be judged": blocked (`blocked_by: other`, saying no state matches), with a table of all five states under each reading. Uncentred EV total 0.78 (sd .013), Pearson EV 0.02; figures S3/S8 ranges support uncentred (adopted main, Pearson as variant); main backfit centred GMD, uncentred as variant.
- Dynamic FEP-CTR: none significant in listed metrics (CPL_CV too; total EV p .07) -> dynamic-no-other-group-difference reproduced; med vs CTR total EV t −1.73 p .085 -> not_reproduced; med vs unmed: some borderline (e.g. CPL_SD[4] p .042) -> likely not_reproduced, seed-sensitive.
- Correlations: whole-group static and dynamic none |r|>.5 -> reproduced; static cognition subgroups none -> reproduced; medicated PFTD static r ≈ −.30/+.31 p .12 -> not; unmedicated BIZB static r −.47/+.46 p ~.05–.06 -> not; unmedicated ANA (−.64,−.64,+.65) and AVA (−.68,−.67,+.66) p ≤ .003 in all readings -> reproduced; fig5b FEP total EV–PFTD r −.29 p .06 -> not; medicated −.32 p .10 -> not; figs8 GCP–ANA: 2 of 5 GCP + total = 3 of 6 -> borderline partially; figs9 GCP–AVA: only total EV -> not (1 of 6). GCP–BIZB unmedicated −.55 to −.59 p<.04 in all five states (would meet figs5-gcp-bizb for any numbering; report in notes).
- window_spectrum reading flips the GCP correlation sign.

Printed p-values in figures are all multiples of 0.0002 (doubled one-tailed p from 10,000 perms), supporting two-tailed.

Claims: 44 total. Tested (29): cohort, tables1-cognition-lower, tables2-symptoms-not-different, tables2-gas-higher-medicated, tables3-array-no-effect, tables3-alpha-power-group, figs1-nbs-lower-connectivity, fig2-static-strength-lower, fig2-static-clustering-lower, fig2-static-edgeni-lower, static-cpl-no-difference, figs11-five-states, fig3-bns-topography, dynamic-no-other-group-difference, static-no-correlation-whole-group, fig5b-total-ev-pftd, dynamic-no-other-correlation-whole-group, static-no-subgroup-difference, fig6-medicated-total-ev-lower, dynamic-medicated-unmedicated-no-difference, static-no-cognition-correlation-subgroups, figs4-static-pftd-medicated, figs4-static-bizb-unmedicated, figs5-total-ev-pftd-medicated, figs7-static-ana-unmedicated, figs7-static-ava-unmedicated, figs8-gcp-ana-unmedicated, figs9-gcp-ava-unmedicated, figs2-pca-dimensionality (PCA not yet run: 81 and 91 metrics, z-scored and unscaled). Planned blocked (15): fig4-cpl-cv-bns1-lower, fig5a-occurrence-bns1-social-cognition, fig6-medicated-cpl-cv-bns2-lower, fig6-unmedicated-cpl-cv-bns1-lower, unmedicated-lacks-medicated-differences, fig7a-coverage-bns2-social-cognition, fig7b-occurrence-bns5-social-cognition, figs3-gcp-ev-cognition, figs5-gcp-bizb-unmedicated, figs6-graph-bizb-unmedicated, figs5-gcp-cv-bns5-hallucinations, figs10-graph-ava-unmedicated, fig8a-graph-bns5-alogia, fig8b-graph-bns5-attention, fig8b-temporal-bns4-attention.

## 6. All user messages
- The task message quoted in section 1.
- "[Image: original 2812x1374, displayed at 2000x977. Multiply coordinates by 1.41 to map to original image.]" (automatic image note).
- This summary request (text only, no tools).

## 7. Pending Tasks
- Write the notebook, README.md, lock, run, inspect plots, write attempt record, handover, final report.
- Deviations to record: Python rebuild of EEGLAB/Brainstorm; 250 Hz resample; fsaverage template; 642-vertex meshes; 20484 sources; windows deleted after cleaning in O2b; restarts on every 10th window then best 5 refined; float precision; preprocessing seed not repeated; repeats excluded; missing scales as zero; missing dose as unmedicated; no neighbour in O6b difference (small); k scan extra seeds on thinned windows with fewer restarts.
- Planned findings (data): five people under two IDs (major); zero-filled gaps in 3 recordings (minor); sampling 3000 Hz in 55 files vs paper's 1000 Hz (minor); SANS Q8 section label (minor); missing CPZ for 2 and SAPS/SANS/GAS for 2 (minor); EEGReference TP9 contradiction and no electrode positions, .vhdr names (minor). Paper: `methods_unavailable` asking O1 to O9 questions plus list of 91 metrics, EV similarity; `paper_inconsistency` items from the claims header (age means swapped, Welch vs df 136, BNS 5 ATT group, outlier notes, S9 legend) and missing scores counted as zero.
- No reader question identified so far.

## 8. Current Work
Just finished adding zero_s/tp9_sd to prep.py and writing plots.py, entry.yaml, requirements.in, and confirming newest snapshots and 44 claims. Last clock reading about 10:46 UTC. Next was writing the notebook through a builder script (nbformat), dev-running its analysis cells against the cached pass, then the one real run.

## 9. Optional Next Step
Build the notebook as last stated: "Now I write the notebook and test its analysis cells on the cached pass, so the 26-minute stage only runs once more." Budget: final run ~45 min (26 min stage + 2.5 min head model + clustering with 200 restarts ×5 seeds ~2 min, variants ~20 s each, k=2..8 scan ~6 min); readings for states: main, 4 O-variants, gcp-normalised k-means, uncentred backfit, second sessions, centred k-means (extra). Use cheap r-first filtering before permutations in the whole grid. Then `python tools/entry.py lock`, `all`, inspect plots, write README and `attempts/aubonnet-2026-01.yaml`, `check`, `handover`. Stop analysing at 13:32 UTC.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/10faee17-5b98-4a94-8ab0-6f391ceeb2d1.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The run showed two small bugs. Next I'm reading the results.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cut -c1-420 dev.log | sed -n 1,330p
```

```
######## c001
[0s]

######## c003
{'ds003944': (82, 'recordings'), 'ds003947': (61, 'recordings')} | people: 138 | second sessions: ['sub-2174A', 'sub-2176A', 'sub-2177A', 'sub-2193A', 'sub-2221A']
file ids read: {'ds003944': {'participants.tsv': 'f83c8861f7f4', 'phenotype/bprs.tsv': '26bfc2d54e48', 'phenotype/gafgas.tsv': '92e6942e901c', 'phenotype/hollingshead.tsv': '90f751507a44', 'phenotype/matrics.tsv': '675c80021b4c', 'phenotype/medication.tsv': '593061742662', 'phenotype/sans.tsv': '6b3294a06e42', 'phenotype/saps.tsv': '08115753e5e4', 'phenotype/sfs.tsv': 'd02e9f1df755', 'phenotype/wasi.tsv': 'b2a1fb2039
[6s]

######## c005
head model 0 s, 20484 sources, 68 regions
143 recordings in 0.0 min
  reading main: non-brain = most probable class, windows kept, sign-aligned mean, band-pass and Hilbert
  reading iclabel_flags: O1 (b): components removed only when muscle or eye has probability of 0.9 or more
  reading windows_deleted: O2 (b): bad windows deleted by clean_rawdata's default rule (after cleaning)
  reading plain_mean: O3 (b): plain mean of the sources of a region
  reading window_spectrum: O4 (b): cross-spectrum within each window
[0s]

######## sanity
people by dataset and group
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cut -c1-520 dev.log | sed -n 330,640p
```

```
11 criteria, low-is-good as is, ranks: [50.    9.38   inf  3.45  2.  ] best k = 5 (k >= 4: 5)
11 criteria, low-is-good as is, values: [9.45 1.89 0.4  0.16 0.  ] best k = 3 (k >= 4: 4)
10 without SV, low-is-good reversed, ranks: [2.72 2.99  inf 4.13 0.54] best k = 5 (k >= 4: 5)
10 without SV, low-is-good reversed, values: [0.34 1.17 2.01 0.65 0.02] best k = 5 (k >= 4: 5)
10 without SV, low-is-good as is, ranks: [  inf 14.06   inf  2.68   inf] best k = 3 (k >= 4: 5)
10 without SV, low-is-good as is, values: [ inf 1.67 0.39 0.12  inf] best k = 3 (k >= 4: 7)
seed +1000 (every tenth window, 40 restarts): best k [6, 5, 3, 3, 6, 5, 3, 3]
seed +2000 (every tenth window, 40 restarts): best k [5, 5, 5, 3, 5, 5, 3, 3]
seed +3000 (every tenth window, 40 restarts): best k [4, 4, 4, 3, 4, 5, 3, 3]
seed +4000 (every tenth window, 40 restarts): best k [5, 5, 3, 3, 5, 5, 3, 3]
479 s
[479s]

######## claim_fig3-bns-topography
main reading: network strength in SD from the mean of the seven networks, and laterality (left - right)/(left + right)
         Other    DMN    DAN    SAN    AUD    VIS    MOT  laterality  coverage
state 1  0.530 -0.052 -0.668 -1.490  0.261  1.704 -0.285      -0.007     0.288
state 2  0.056  0.043  0.559  0.253  0.693  0.586 -2.190       0.001     0.137
state 3 -0.377  0.123  0.333  1.027 -0.391 -1.819  1.103       0.006     0.182
state 4  0.095 -0.058 -1.039 -0.684 -0.894  0.895  1.685       0.028     0.210
[... 285 more lines not kept]
```

**Agent calls Bash**

```bash
wc claims/aubonnet-2026.yaml docs/protocol.md; cat claims/aubonnet-2026.yaml | cut -c1-900 | head -c 60000
```

```
<persisted-output>
Output too large (58.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/10faee17-5b98-4a94-8ab0-6f391ceeb2d1/tool-results/byau0ers1.txt

Preview (first 2KB):
  1418  10553  72481 claims/aubonnet-2026.yaml
   879   9012  53984 docs/protocol.md
  2297  19565 126465 total
# Claims for Aubonnet et al. (2026), "What Static Connectivity Misses: Dynamic Alpha-Band Brain
# Network States in First-Episode Psychosis", Brain Topography, doi:10.1007/s10548-026-01249-9,
# tested on OPENNEURO:ds003944 and OPENNEURO:ds003947.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The article as served by PubMed Central (PMC13569610, JATS flattened to text), with
# Methods, and its supplement (MOESM1, docx), with Figures S1 to S12, Tables S1 to S4 and
# Appendices 1 to 4. The r and p values printed inside Figures S3 to S10 were read from the images.
# No PDF and no image of main Figures 2 to 8 was supplied: the legends were read, but any p or r
# value printed inside those figures was not. Claims resting on them record the paper's stated
# threshold (alpha = 0.05) as a bound, and |r| > 0.5 as its reporting rule.
#
[... 14 more lines not kept]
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
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 860 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 24,420p claims/aubonnet-2026.yaml
```

```
# datasets, so every claim rests on both.
#
# SHARED METHOD, referred to in the criteria as "the shared pipeline".
# P1 Preprocessing (Methods, Preprocessing): EEGLAB with default settings; 1 Hz high-pass; flat
#    channels removed (5 s); line noise criterion 5; channels correlating below 0.6 with their
#    neighbours removed; ASR; PICARD ICA, ICLabel, non-brain components rejected; removed channels
#    interpolated (spherical); average reference; a second ICA, ICLabel and rejection.
# P2 Sources (Methods, Source Estimation): three-shell OpenMEEG head model on a standard template MRI
#    in Brainstorm; eLORETA; 15,000 sources averaged into the 68 Desikan-Killiany regions.
# P3 Connectivity (Methods, Connectivity Computation): wPLI, 7 to 13 Hz, 600 ms windows with 50%
#    overlap, a 68 x 68 x 979 tensor per person; the static matrix is its mean over windows.
# P4 Graph metrics (Methods, Static Connectivity Metrics; Appendix 2): Brain Connectivity Toolbox,
#    weighted undirected; mean node strength, mean weighted clustering coefficient (geometric mean of
#    triangles) and characteristic path length (CPL, mean shortest weighted path).
# P5 States (Methods, Brain Network States Clustering; Smoothing and Backfitting): lower triangles
#    (2278 values) of all windows of all 138 people concatenated; modified k-means, 200 restarts, 1000
#    iterations, k = 5; backfitting by global map dissimilarity; segments under five windows
#    reassigned to the neighbouring state of highest spatial similarity.
# P6 State metrics (Methods, BNS Metrics and Function; Appendix 3): GCP is the standard deviation of
#    the connectivity values in a window; explained variance of window n is
[... 377 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open('claims/aubonnet-2026.yaml').read()
# criterion + expected blocks only, for claims
for b in re.split(r'\n  - id: ',t)[1:]:
    i=b.split('\n')[0]
    m=re.search(r'\n    criterion:(.*?)(?=\n    \w+:|\Z)',b,re.S); e=re.search(r'\n    expected:(.*?)(?=\n    \w+:|\Z)',b,re.S); d=re.search(r'\n    depends_on:(.*?)(?=\n    \w+:|\Z)',b,re.S)
    print('##',i,'| dep',' '.join(d.group(1).split()) if d else '-','| exp',' '.join(e.group(1).split())[:330] if e else '-'); print('  ',' '.join(m.group(1).split()) if m else '-')
E
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E' 2>/dev/null || python3 -c "print('noyaml')"
try:
    import yaml
except ImportError:
    import subprocess,sys; subprocess.run(['uv','pip','install','--python',sys.executable,'pyyaml','-q']); import yaml
d=yaml.safe_load(open('claims/aubonnet-2026.yaml'))
for c in d['claims'][5:]:
    print('##',c['id'],'| dep',c.get('depends_on'),'| exp',[(e['quantity'],e['value'],e.get('tolerance')) for e in c.get('expected',[])]); print('  ',c.get('criterion'))
E
ls paper papers/ entries questions attempts 2>/dev/null | head -40; date -u
```

```
## tables3-alpha-power-group | dep None | exp []
   Absolute power spectral density by Welch's method, 7 to 13 Hz, of the 68 regional time series of steps P1 and P2, in an ANOVA with region as the repeated measure and group and array as between-subject factors, type III sums of squares (Methods, EEG Recordings; Table S3). The paper does not say how a person is assigned an array; the readings are (a) the channel names, matched to the two lists in the supplement; (b) the OpenNeuro dataset. Welch segment length is not given; a standard 2 s with 50% overlap is used. Reproduced when the group effect has p < 0.05. The direction is reported, not judged.
## figs1-nbs-lower-connectivity | dep None | exp [('edges in the network', 1694, 169.4), ('nodes in the network', 68, 6.8)]
   Shared pipeline, steps P1 to P3, then NBS with a t threshold of 2.5 and 50,000 permutations (Methods, Static Connectivity Metrics). The paper names 'FDR correction', but Figure S1A prints a network with its own p, which is the component test. The readings are (a) NBS component test by extent; (b) by intensity; (c) edge-wise FDR in the NBS toolbox. The contrast is CTR above FEP. Reproduced when, under one reading, there is a single network with p at most 0.05 and both sizes are within tolerance. Partially reproduced when such a network exists with another size.
## fig2-static-strength-lower | dep None | exp []
   Shared pipeline, steps P1 to P4, then the test of P7. Reproduced when the FEP mean is lower with p < 0.05, uncorrected across metrics; not reproduced otherwise.
## fig2-static-clustering-lower | dep None | exp []
   Shared pipeline, steps P1 to P4, then the test of P7. Reproduced when the FEP mean is lower with p < 0.05, uncorrected across metrics; not reproduced otherwise.
## fig2-static-edgeni-lower | dep ['figs1-nbs-lower-connectivity'] | exp []
   Per person, the mean static wPLI over the edges of the network found in figs1-nbs-lower-connectivity (Appendix 2), then the test of P7. Reprod
[... 109 more lines not kept]
```

**Agent**

Outcomes hold up across readings. I'll fix the two bugs, then check the plots while writing the text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; $TMPDIR/v/bin/python - <<'E'
s=open('build.py').read()
import re
s=s.replace('q = lambda v: np.round(np.percentile(v, [0, 25, 50, 75, 100]), 2)','five = lambda v: np.round(np.percentile(v, [0, 25, 50, 75, 100]), 2)')
s=re.sub(r'(?<![\w.])q\((\[|i\[)',r'five(\1',s)
s=s.replace('p = {p[0]:.3f}"] * (p[0] < .05)','p = {p[0]:.3f}"] * int(p[0] < .05)')
s=s.replace('warnings.filterwarnings("ignore"); pd','warnings.filterwarnings("ignore"); np.set_printoptions(legacy="1.25"); pd')
s=s.replace('''/ N.sum(1)
def describe''','''/ np.where(np.abs(N).sum(1) > 50 * np.abs(N.sum(1)), np.nan, N.sum(1))      # undefined for centred centroids, which sum to zero
def describe''')
open('build.py','w').write(s)
E
grep -n "five(" build.py | cut -c1-160
cat > sheet.py <<'E'
import glob,sys; from PIL import Image
fs=sorted(glob.glob('fig/*.png'),key=lambda f:int(f.split('_')[-1][:-4])); n=0
for a in range(0,len(fs),6):
    ims=[Image.open(f).convert('RGB') for f in fs[a:a+6]]; H=max(i.height for i in ims); W=max(i.width for i in ims)
    S=Image.new('RGB',(W*2,H*3),'white')
    for k,i in enumerate(ims): S.paste(i,((k%2)*W,(k//2)*H))
    S.save(f'sheet{n}.png'); n+=1
print(n,len(fs),fs)
E
$TMPDIR/v/bin/python sheet.py
```

```
96:print("duration s (min, quartiles, max)", five([R[s]["seconds"] for s in R]), "| EEG SD in microvolts", five([R[s]["sd_uV"] for s in R]))
98:print("channels removed and interpolated", five([len(set(l["flat"] + l["noisy"] + l["lowcorr"])) for l in log]), "| samples changed by ASR", five([l["asr_cha
99:print("components kept of those found, second ICA: most-probable-class rule", five([l["argmax"][2] for l in log]), "| flag rule", five([l["flag"][2] for l in
100:print("share of time kept if bad windows are deleted", five([l["windows_kept"] for l in log]))
101:print("windows per person, main:", {len(R[s]["V"]["main"]) for s in R}, "| with deletion:", five([len(R[s]["V"]["windows_deleted"]) for s in R]))
362:i = SOL["main"]["info"]; print("residual variance of the best runs on all windows", np.round(np.sort(i["all"]), 5), "| of the 200 restarts (every tenth wind
6 32 ['fig/sanity_1.png', 'fig/finding-repeated-people_2.png', 'fig/finding-zero-gaps_3.png', 'fig/claim_cohort_4.png', 'fig/claim_tables1-cognition-lower_5.png', 'fig/claim_tables2-symptoms-not-different_6.png', 'fig/claim_tables2-gas-higher-medicated_7.png', 'fig/claim_tables3-array-no-effect_8.png', 'fig/claim_tables3-alpha-power-group_9.png', 'fig/claim_figs1-nbs-lower-connectivity_10.png', 'fig/claim_fig2-static-strength-lower_11.png', 'fig/claim_fig2-static-clustering-lower_12.png', 'fig/claim_fig2-static-edgeni-lower_13.png', 'fig/claim_static-cpl-no-difference_14.png', 'fig/claim_static-no-subgroup-difference_15.png', 'fig/claim_static-no-cognition-correlation-subgroups_16.png', 'fig/claim_figs4-static-pftd-medicated_17.png', 'fig/claim_figs4-static-bizb-unmedicated_18.png', 'fig/claim_figs7-static-ana-unmedicated_19.png', 'fig/claim_figs7-static-ava-unmedicated_20.png', 'fig/claim_figs11-five-states_21.png', 'fig/claim_fig3-bns-topography_22.png', 'fig/claim_dynamic-no-other-group-difference_23.png', 'fig/claim_dynamic-medicated-unmedicated-no-difference_24.png', 'fig/claim_fig6-medicated-total-ev-low
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet5.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; $TMPDIR/v/bin/python - <<'E'
s=open('build.py').read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r('''ax.plot(ks, v / v.max(), "o-", color=c, label=f"{n_}, {'values' if sc else 'ranks'}")''','''fin = np.where(np.isfinite(v), v, np.nan); ax.plot(ks, fin / np.nanmax(fin), "o-", color=c, label=f"{n_}, {'values' if sc else 'ranks'}"); ax.plot(np.array(ks)[np.isinf(v)], [1.12] * np.isinf(v).sum(), "*", ms=11, color=c)''')
r('title="Meta-criterion, low-is-good criteria reversed (dashed: paper\'s k)", xlabel="k", ylabel="scaled to its maximum"','title="Meta-criterion (star: infinite, as its IQR is 0)", xlabel="k (dashed: paper)", ylabel="over largest finite value"')
r('ax[1].set_title("Node strength by state, nodes grouped by network")','ax[1].set_yticks(range(5), [f"state {j + 1}" for j in range(5)]); ax[1].set_title("Node strength by state (z), nodes grouped by network")')
r('ylabel="t"); ax.legend(fontsize=6, ncol=5)','ylabel="t", ylim=(tab.t.min() - .4, tab.t.max() + .9)); ax.legend(fontsize=6, ncol=5, loc="upper center")')
r('''a, b = COMP["medicated - CTR"]; print("variant''','''for rd in READ[1:]:
    Y = get("static", rd); h = {}
    for c in SUB:
        a, b = COMP[c]; s = a | b; z_ = [T.nbs(Y[s], hi[s], rng_for(cid), 10000)[1] for hi in (b, a)]; h[c] = [(k_[0]["n"], round(min(k_[0]["p_extent"], k_[0]["p_intensity"]), 3)) if k_ else (0, None) for k_ in z_]
    print(f"NBS, {rd} (edges, p; first lower, first higher):", h)
print("variant''')
open('build.py','w').write(s)
d=open('dev.py').read()
d=d.replace("cur=(c.metadata.get('tags') or [c.id])[0].replace(':','_');","cur=(c.metadata.get('tags') or [c.id])[0].replace(':','_')\n        if SEL and not (c.id in ('c001','c003','c005','c030','c055') or any(x in cur for x in SEL)): continue\n        ").replace("if __name__=='__main__':","SEL=sys.argv[1:]\nif __name__=='__main__':",1)
open('dev2.py','w').write(d)
E
$TMPDIR/v/bin/python build.py
(cd  && time python tools/entry.py lock entries/aubonnet-2026 > $TMPDIR/w/lock.log 2>&1; echo lock $?; tail -5 $TMPDIR/w/lock.log) &
HOME=$TMPDIR/home $TMPDIR/v/bin/python dev2.py figs1 static-no fig2-static-edgeni > dev2.log 2>&1
wait
grep -n "Error" dev2.log; grep -A60 "claim_static-no-subgroup" dev2.log | grep "NBS, \|variant" ; grep -A30 "claim_static-no-correlation" dev2.log | cut -c1-900
cat > mt.py <<'E'
import sys; sys.path.insert(0,'entries/aubonnet-2026'); import prep,stats_tests as T,numpy as np
import inspect; print(inspect.getsource(T.metacriterion))
E
$TMPDIR/v/bin/python mt.py; date -u
```

**Agent calls Bash**

```bash
cd  head -70 attempts/fouke-2025-01.yaml | cut -c1-300; ls entries/fouke-2025; cat entries/fouke-2025/README.md | head -40; cat entries/aubonnet-2026/entry.yaml; git status --short; sed -n 1,60p entries/aubonnet-2026/prep.py; grep -n "nearest\|Source\|regular\|SNR\|lambda" entries/aubonnet-2026/source.py | head -20
```

```
real	0m0.294s
user	0m0.166s
sys	0m0.061s
lock 0
wrote aubonnet-2026/requirements.lock.txt (Python 3.13, with hashes)
3:IndentationError: unexpected indent
def metacriterion(crit, ks, flip, scaled, names):
    """IQM^2 / IQR over criteria [Supplement, Appendix 4] of ranks (1 = lowest) or of values scaled to 0 to 1; flip reverses the
    criteria where low is good."""
    from scipy.stats import rankdata
    V = np.array([[crit[k][c] * (-1 if flip and c in LOW_IS_GOOD else 1) for k in ks] for c in names])
    if scaled:
        V = (V - V.min(1, keepdims=True)) / np.maximum(np.ptp(V, axis=1, keepdims=True), 1e-30)
    else:
        V = np.array([rankdata(v) for v in V])
    q1, q3 = np.percentile(V, [25, 75], axis=0)
    iqm = np.array([v[(v >= a) & (v <= b)].mean() for v, a, b in zip(V.T, q1, q3)])
    with np.errstate(all="ignore"):
        return np.where(q3 > q1, iqm ** 2 / np.maximum(q3 - q1, 1e-12), np.inf)

[... 3 more lines not kept]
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
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export HOME=$TMPDIR/home; sed -i 's/^         t=time.time(); print/        t=time.time(); print/' dev2.py; sed -n 18,26p dev2.py
cat > t1.py <<'E'
# the real head-model call and two real recordings, against the cached results
import sys,pickle,time; sys.path.insert(0,'entries/aubonnet-2026')
import prep,source,numpy as np,pandas as pd,zlib
if __name__=='__main__':
    import mne; mne.set_log_level('ERROR')
    W0,l0=pickle.load(open('W3.pkl','rb')); POS={k:np.array(v) for k,v in mne.channels.make_standard_montage("colin27_1005").get_positions()["ch_pos"].items()}
    meta=pickle.load(open('meta.pkl','rb')); M=meta if isinstance(meta,list) else list(meta.values()) if isinstance(meta,dict) else meta.to_dict('records')
    fix=lambda c:[prep.NAMES.get(n,n) for n in c[:60]]
    nm=lambda m: list(m['c']['name']) if hasattr(m['c'],'columns') else list(m['c'])
    A={m['d']:fix(nm(m)) for m in M}
    t=time.time(); W,l=source.roi_operators_threaded(A,POS); print('head',time.time()-t, l==l0)
    for d in W: print(d,[float(np.abs(W[d][k]-W0[d][k]).max()/np.abs(W0[d][k]).max()) for k in ('flip','mean')])
    jobs=[dict(id=m['s'],url=m['url'],names=nm(m),sfreq=m['j']['SamplingFrequency'],W=W0[m['d']],pos=POS,seed=zlib.crc32(b'aubonnet-2026/fig2-static-strength-lower')) for m in M if m['s'] in('sub-2124','sub-2000')]
    R=list(prep.run_all(jobs,2)); C={d['id']:d for f in('full.pkl','full_t.pkl') for d in pickle.load(open(f,'rb')) if 'error' not in d}
    for r in R: print(r['id'],r.get('error'),r.get('zero_s'),r.get('tp9_sd'),np.abs(r['static']['main']-C[r['id']]['static']['main']).max())
E
$TMPDIR/v/bin/python t1.py > t1.log 2>&1 &
$TMPDIR/v/bin/python dev2.py figs1 static-no fig2-static-edgeni > dev2.log 2>&1; wait
grep -n "Error" dev2.log t1.log; tail -12 t1.log | cut -c1-500; grep -A60 "claim_static-no-subgroup" dev2.log | grep "NBS, [a-z]*_\|variant" ; grep -A30 "claim_static-no-correlation" dev2.log | tail -4| cut -c1-900;date -u
```

```
if SEL and not (c.id in ('c001','c003','c005','c030','c055') or any(x in cur for x in SEL)): continue
        t=time.time(); print(f'\n######## {cur}',flush=True)
        try: exec(compile(c.source,cur,'exec'),ns)
        except Exception: traceback.print_exc(file=sys.stdout)
        print(f'[{time.time()-t:.0f}s]',flush=True)
dev2.log:96:NameError: name 'MAINX' is not defined
Downloading data from 'https://osf.io/download/3bxqt?version=2' to file '/tmp/claude-1001/tmpr4j5a8s2/temp.zip'.
Downloading data from 'https://osf.io/download/7ve8g?version=4' to file '/tmp/claude-1001/tmpcq9mbbxd/temp.zip'.
71 points have been mapped to mesh Head
head 180.33646297454834 True
ds003944 [5.070935114538893e-15, 4.0494411264199295e-15]
ds003947 [3.3237316774727785e-15, 4.286441327552575e-15]
[0;93m2027-01-01 11:13:36.438502596 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
[0;93m2027-01-01 11:13:36.565026415 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
sub-2000 None 0.0 15.232278823852539 0.0
sub-2124 None 21.0 16.075164794921875 0.0
NBS, iclabel_flags (edges, p; first lower, first higher): {'medicated - CTR': [(36, 0.065), (0, None)], 'unmedicated - CTR': [(2, 0.18), (0, None)], 'medicated - unmedicated': [(2, 0.282), (0, None)]}
NBS, windows_deleted (edges, p; first lower, first higher): {'medicated - CTR': [(48, 0.056), (0, None)], 'unmedicated - CTR': [(3, 0.138), (0, None)], 'medicated - unmedicated': [(0, None), 
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -A14 "claim_static-no-correlation" dev2.log | grep "main reading" | cut -c1-900
cat > t2.py <<'E'
# meta-criterion plot with the survey's criteria table
import sys; sys.path.insert(0,'entries/aubonnet-2026'); import prep,stats_tests as T,numpy as np,re
from plots import *
import matplotlib.pyplot as plt
src=open('dev.log').read().split('######## claim_figs11-five-states')[1].split('\n')[2:13]; CR={k:{} for k in range(3,8)}
for l in src:
    w=l.split()
    for k,v in zip(range(3,8),w[1:]): CR[k][w[0]]=float(v)
import nbformat; c=[c.source for c in nbformat.read('entries/aubonnet-2026/reproduce_aubonnet_2026.ipynb',4).cells if 'claim:figs11-five-states' in c.metadata.get('tags',[])][0].split('\n')
ks=range(3,8); best={(n,f,s):0 for n in("11 criteria","10 without SV") for f in (True,False) for s in (False,True)}
plt.show=lambda:plt.savefig('mt.png',dpi=80,bbox_inches='tight')
i=[j for j,l in enumerate(c) if l.startswith('fig, ax')][0]; exec('\n'.join(c[i:]))
E
$TMPDIR/v/bin/python t2.py; ls paper | head; grep -n "^def \|restarts\|maxiter\|1000" entries/aubonnet-2026/states.py | head -20; python3 - <<'E'
import json;s=open('schemas/attempt.schema.json').read();d=json.loads(s);print(json.dumps(d['properties'].get('findings',{}))[:2500]);print(json.dumps(d['properties']['outcomes'])[:2500])
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mt.png"
}
```

```
main reading, 128 correlations; p < 0.05 with smaller |r|: ['CTR: CPL x SOC COG r = +0.26, p = 0.040', 'CTR: strength x IQ r = +0.28, p = 0.031', 'CTR: clustering x IQ r = +0.28, p = 0.031', 'CTR: CPL x IQ r = -0.27, p = 0.037', 'CTR: edgeNI x IQ r = +0.28, p = 0.029', 'CTR: strength x Matrix r = +0.26, p = 0.043', 'CTR: clustering x Matrix r = +0.26, p = 0.040', 'CTR: CPL x Matrix r = -0.26, p = 0.041', 'CTR: edgeNI x Matrix r = +0.29, p = 0.026']
ls: cannot access 'paper': No such file or directory
11:def threads(n=4):
30:def kmeans(X, k, restarts, rng=None, max_iter=1000, tol=1e-6, init=None):
33:    iteration, which has the same fixed points). All restarts run together. Stops when the residual variance changes by less
37:        init = np.stack([X[rng.choice(n, k, replace=False)].T for _ in range(restarts)])
60:def cluster(X, k, rng, restarts=200, keep=5, thin=10):
61:    """Best of `restarts` random starts [Methods: 200 restarts, 1000 iterations]. To fit the time limit the restarts run on every
63:    A, r, it = kmeans(X[::thin], k, restarts, rng)
70:def unit(X, center=True):
75:def backfit(X, C, starts, min_len=5, center=True):
88:def smooth(lab, r, min_len):
122:def state_metrics(X, G, lab, rc, ru, starts, k):
153:def node_strength(C):
{"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["kind", "statement"], "properties": {"kind": {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata_insufficient", "selection_undocumented", "methods_unavailable", "format_error", "code_mismatch", "paper_inconsistency", "other"]}, "statement": {"type": "string", "minLength": 1}, "found": {"description": "How the finding was found. Unset: by the attempt itself. `on_prompt`: by the reconcile ste
[... 2 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > rec.py <<'PYEOF'
# one record per claim: title, outcome, assumed, notebook conclusion, extra notes for the attempt record, deviations, measured
R,P,N,B='reproduced','partially_reproduced','not_reproduced','blocked'
PIPE="The shared pipeline is rebuilt in Python with the differences listed in the notebook's summary (resampling to 250 Hz before ICA, asrpy, python-picard, mne-icalabel, and MNE with OpenMEEG on the fsaverage template in place of EEGLAB and Brainstorm)."
OPEN="Open details O1 to O4 were run one at a time against the main reading (most probable ICLabel class, bad windows kept, sign-aligned mean, band-pass and Hilbert transform on the whole recording)."
OPEND="Open details O1 to O4 and O6 and the backfit's centring were run one at a time against the main reading."
ASSUME="Assumed, because the readings of the open details do not all give this outcome. The main reading was adopted as the best supported by the paper's words ('components classified as non-brain activity'; 979 windows for every person) and by the defaults of the software it names."
C={}
def add(cid,title,o,res,assumed=False,notes='',dev=(),measured=None): C[cid]=dict(title=title,o=o,res=res,assumed=assumed,notes=notes,dev=list(dev),measured=measured)
add('cohort','Sample of 78 FEP and 60 CTR, 51 medicated and 27 unmedicated',R,
 "All six counts match (78, 60, 23, 26, 51, 27), the mean ages are 22.84 (FEP) and 22.90 (CTR), and age does not differ (pooled p = 0.95). The counts hold once the second recording of five people is left out and two people without a recorded dose are counted as unmedicated.",
 dev=["The data hold 143 recordings under 143 ids. Five people have two ids (sub-XXXX and sub-XXXXA); each person is counted once, with the id without the A. This gives the paper's 138.","sub-2000 and sub-2054 have no chlorpromazine value. They are counted as unmedicated, which gives the paper's 27."],measured=[78,60,23,26,51,27,22.84,22.90])
add('tables1-cognition-lower','FEP lower on MCCB scores, IQ and matrix reasoning, not vocabulary',R,
 "With Welch's t-test the eight MCCB scores, full IQ (p = 0.045) and matrix reasoning are lower in FEP at p < 0.05 and vocabulary is not (p = 0.84); the four means agree with the paper's. With the pooled test full IQ has p = 0.056.",
 dev=["One person lacks all MCCB scores and another the attention and overall scores; they are left out per score, as the criterion says."],measured=[36.75,50.10,44.53,54.10])
add('tables2-symptoms-not-different','Symptoms do not differ with medication',R,
 "With the two people who have no SAPS or SANS counted as zero, which gives the paper's own counts (35/16 and 22/5 for hallucinations), none of the 27 tests has p < 0.05 (smallest 0.055, hallucinations with zeros). Leaving those two people out gives p = 0.040 for that one test.",
 notes="The printed counts of Table S2 add up to 51 and 27, which is only possible with the two missing people counted as zero, so that reading is the paper's.",
 dev=["sub-2015 and sub-2178 have no SAPS or SANS scores and are counted as zero, as the counts of Table S2 show the paper did.","Scale scores are sums of items with the global rating, and SANS item 8 (inappropriate affect) is counted under affective flattening; this gives the means of Table S1. The paper does not state the scoring."])
add('tables2-gas-higher-medicated','GAS higher in medicated FEP',R,
 "GAS is 51.1 in medicated and 43.5 in unmedicated FEP, Welch t(72) = 2.48, p = 0.015, the paper's numbers.",
 dev=["Two people without a GAS score are left out."],measured=[51.1,43.5])
add('tables3-array-no-effect','Channel array does not affect regional alpha power',R,
 "The array effect is not significant in any reading (main: F(1,134) = 0.51, p = 0.48), nor is the interaction (p = 0.12). Assigning arrays by channel names or by dataset gives the same groups.",
 dev=[PIPE,OPEN])
add('tables3-alpha-power-group','Regional alpha power differs between groups',R,
 "The group effect has p < 0.05 in every reading (main: F(1,134) = 4.42, p = 0.037; range of p 0.023 to 0.037). Mean alpha power in FEP is 0.64 of that in CTR.",
 dev=[PIPE,OPEN])
add('figs1-nbs-lower-connectivity','One network of lower connectivity in FEP',P,
 "One network is lower in FEP with p = 0.044 by extent and by intensity (0.043 to 0.046 over five seeds), but it has 75 edges and 44 nodes against the paper's 1694 and 68. Almost all edges (96%) lean the same way. Edge-wise FDR finds none. With a plain mean over each region's sources the same network just misses (p = 0.052 and 0.063), so the outcome rests on the main reading. A threshold of 1.5 in place of 2.5 gives 1033 edges over all 68 nodes.",True,
 dev=[PIPE,OPEN,ASSUME,"The NBS component test was written in Python (connected components of edges above t = 2.5, 50,000 permutations, one-sided, CTR above FEP)."],measured=[75,44])
STATN="The difference has the paper's direction"
add('fig2-static-strength-lower','Static strength lower in FEP',N,
 f"{STATN} (38.36 in FEP, 38.96 in CTR) but p = 0.087 in the main reading (0.082 to 0.087 over five seeds), and between 0.077 and 0.108 in the others. It comes from ds003944 alone (p = 0.027); in ds003947 there is none (p = 0.91).",dev=[PIPE,OPEN])
add('fig2-static-clustering-lower','Static clustering coefficient lower in FEP',N,
 f"{STATN} (0.572 in FEP, 0.581 in CTR) but p = 0.083 in the main reading (0.083 to 0.088 over five seeds), and between 0.076 and 0.106 in the others.",dev=[PIPE,OPEN])
add('fig2-static-edgeni-lower','Edge-wise index lower in FEP',R,
 "The index over the 75 edges of the network is lower in FEP (0.575 against 0.593, p = 0.0015; 0.0010 to 0.0015 over five seeds). The test is circular: after shuffling the groups, an index built the same way is significant in every shuffle that leaves any edge. It therefore adds nothing to the network result. With the plain mean NBS gives no network at p < 0.05, so the outcome rests on the main reading.",True,
 dev=[PIPE,OPEN,ASSUME])
add('static-cpl-no-difference','Static path length does not differ',R,
 "Path length is 1.754 in FEP and 1.728 in CTR, p = 0.093 (0.093 to 0.103 over five seeds); no reading has p < 0.05. Its difference is about as large as those of strength and clustering (t = 1.65 against -1.73 and -1.74).",dev=[PIPE,OPEN,"Lengths are the inverse of the weights and no threshold is applied (O5)."])
add('static-no-subgroup-difference','No static difference for the subgroups',R,
 "No test of strength, clustering or path length has p < 0.05 in any of the three comparisons and any reading (smallest p = 0.117), and NBS finds no network. The closest is medicated FEP against CTR, 48 edges, p = 0.057 (0.054 to 0.057 over five seeds).",dev=[PIPE,OPEN])
add('static-no-correlation-whole-group','No static correlation with scores in the whole groups',R,
 "No correlation has |r| > 0.5 in FEP or CTR in any reading; the largest in the main reading is 0.29. Nine correlations in CTR have p < 0.05 with |r| of 0.26 to 0.29, mostly with IQ and matrix reasoning.",dev=[PIPE,OPEN])
add('static-no-cognition-correlation-subgroups','No static correlation with cognition in the subgroups',R,
 "No correlation has |r| > 0.5 in either subgroup in any reading (largest 0.31).",dev=[PIPE,OPEN])
add('figs4-static-pftd-medicated','Static metrics and PFTD, medicated FEP',N,
 "The signs are the paper's but the correlations are weaker (r = -0.30, -0.30 and +0.31, n = 29) and not significant (p = 0.099 to 0.109; no reading below 0.077). None of the three meets the criterion.",dev=[PIPE,OPEN])
add('figs4-static-bizb-unmedicated','Static metrics and BIZB, unmedicated FEP',N,
 "The signs are the paper's and the correlations are close to its -0.5, -0.5 and 0.5 (r = -0.47, -0.47 and +0.46, n = 18, p = 0.050 to 0.057), but none exceeds 0.5 in any reading, so none of the three meets the criterion. This is a near miss.",dev=[PIPE,OPEN])
add('figs7-static-ana-unmedicated','Static metrics and ANA, unmedicated FEP',R,
 "All three correlations hold (r = -0.64, -0.64 and +0.65, n = 22, p about 0.001; at most 0.0021 over five seeds), in every reading. Medicated FEP show nothing similar in the plot.",dev=[PIPE,OPEN])
add('figs7-static-ava-unmedicated','Static metrics and AVA, unmedicated FEP',R,
 "All three correlations hold (r = -0.68, -0.67 and +0.66, n = 22, p of 0.0010 or less; at most 0.0016 over five seeds), in every reading.",dev=[PIPE,OPEN])
KS="To fit the time limit the 200 restarts run on every tenth window, and the best few solutions are then refined on all windows."
add('figs11-five-states','Five states by the meta-criterion',R,
 "The maximum is at k = 5 in every combination that reverses the low-is-good criteria, which the aim of agreement implies, and in one that does not. With the ranks the value at k = 5 is infinite because the criteria's interquartile range is zero. The choice is fragile: in the four runs under other seeds the combinations pick k from 3 to 6, though each run has at least one that picks 5.",True,
 dev=[PIPE,KS+" The four extra seeds use every tenth window and 40 restarts.","The scan over k was run on the main reading of O1 to O4 only, for time, so the outcome rests on that reading as an assumption."],measured=5)
add('fig3-bns-topography','Three visual and two default mode states',N,
 "One state is led by the visual network; the others are led by motor (three) and auditory nodes. No state is led by the default mode network in any reading or under any seed. Two motor states lean to one side each, by about 3% (+0.028 and -0.032). No state matches the descriptions of BNS 1 to 5, except that one visual state without lateralisation resembles BNS 2.",
 notes="Claims on numbered states cannot be judged, as the criterion says, since no assignment fits.",dev=[PIPE,OPEND,KS,"The laterality index is the standard one the criterion gives."])
add('dynamic-no-other-group-difference','No other group difference in the state metrics',R,
 "In the main reading none of the 76 values has corrected p < 0.05 (smallest 0.068, total explained variance), nor under the other four seeds. Coverage (p of 0.25 or more) and occurrence (0.20 or more) do not differ. One other reading, the cross-spectrum within windows, gives a single difference (duration of one state, p = 0.041), so the outcome rests on the main reading.",True,
 notes="As no state could be matched to BNS 1, the CV of CPL is shown apart, for every state (cell numbered-states); none differs.",dev=[PIPE,OPEND,KS,ASSUME])
add('dynamic-medicated-unmedicated-no-difference','Medicated and unmedicated FEP do not differ in the state metrics',N,
 "In the main reading the CV of GCP is lower in medicated FEP in one state (t = -2.79, corrected p = 0.015), and a difference of this kind appears under each of the other four seeds. Two readings (ICLabel's flags, the cross-spectrum within windows) find none, so the outcome rests on the main reading. With 76 values tested and no correction across metrics, one such difference is not surprising.",True,
 dev=[PIPE,OPEND,KS,ASSUME])
add('fig6-medicated-total-ev-lower','Total explained variance lower in medicated FEP',N,
 "The direction is the paper's (0.7799 against 0.7843) but p = 0.085 (0.081 to 0.085 over five seeds), and no reading reaches 0.05.",
 dev=[PIPE,OPEND,KS,"The similarity in the explained variance is the uncentred correlation, which gives totals near 0.78 and the range seen in Figure S8; Pearson's correlation, the formula as written, is shown beside it and gives p = 0.11."])
EVD="Explained variance uses the uncentred correlation (totals near 0.78, as the ranges in Figure S8 suggest); Pearson's correlation is shown beside it and gives weaker correlations."
add('fig5b-total-ev-pftd','Total explained variance and PFTD, all FEP',N,
 "The sign is the paper's but r = -0.29 (n = 39) with p = 0.072 (0.070 to 0.075 over five seeds). One reading, with bad windows deleted, has p = 0.043 at r = -0.33, which would be a partial reproduction, so the outcome rests on the main reading.",True,dev=[PIPE,OPEND,KS,ASSUME,EVD])
add('figs5-total-ev-pftd-medicated','Total explained variance and PFTD, medicated FEP',N,
 "The sign is the paper's but r = -0.33 (n = 29) with p = 0.085 (0.084 to 0.087 over five seeds); no reading has p < 0.05.",dev=[PIPE,OPEND,KS,EVD])
add('dynamic-no-other-correlation-whole-group','No other state metric correlates with a score in the whole groups',R,
 "No correlation has |r| > 0.5 in FEP or CTR, in any reading or under any seed (largest 0.49).",
 notes="Occurrence with social cognition, the pair of Figure 5A, is left out in every state, as no state could be matched to BNS 1. It is printed apart and is near zero in CTR (|r| of 0.08 or less).",dev=[PIPE,OPEND,KS])
add('figs8-gcp-ana-unmedicated','GCP, total explained variance and ANA, unmedicated FEP',P,
 "Five of the six correlations meet the criterion in the main reading: GCP in four states (r = -0.50 to -0.53) and total explained variance (r = -0.61, p = 0.003); GCP in the fifth state has r = -0.46, p = 0.057. Under the other seeds four, four, three and four hold, always at least half. Two readings fall to one of six (the cross-spectrum within windows, which turns the sign of the GCP correlations, and centred windows), so the outcome rests on the main reading.",True,dev=[PIPE,OPEND,KS,ASSUME,EVD])
add('figs9-gcp-ava-unmedicated','GCP, total explained variance and AVA, unmedicated FEP',N,
 "Two of the six correlations meet the criterion in the main reading (GCP in one state, r = -0.51, and total explained variance, r = -0.65, p = 0.001), fewer than half; under the other seeds only one does. GCP has the paper's sign in every state (r = -0.41 to -0.51). With ICLabel's flags three of six hold, which would be a partial reproduction, so the outcome rests on the main reading.",True,dev=[PIPE,OPEND,KS,ASSUME,EVD])
add('figs2-pca-dimensionality','First 5 and 10 components explain 62% and 79%, participation ratio 9.6',N,
 "The state metrics are more interdependent here than in the paper: 82.5% and 92.7% of the variance in 5 and 10 components and a participation ratio of 4.3 with 81 metrics, 78.0%, 89.3% and 5.2 with 91. No combination of list, scaling, reading or seed has any of the three values within tolerance.",True,
 dev=[PIPE,OPEND,KS,"Assumed, as the criterion says, that the metrics are those the claims file lists (81, or 91 with SD and CV of duration); the paper does not list its 91.","A few values are undefined (the SD over a single episode or window) and are set to the metric's mean."],measured=[82.5,92.7,4.31])
BL="Blocked because the claim is on a numbered state and no state found here fits the paper's descriptions of its states (fig3-bns-topography): none is led by the default mode network, and the one visual state is not lateralised. The criterion of that claim says that such claims then cannot be judged. "
def blk(cid,title,notes): C[cid]=dict(title=title,o=B,res=None,assumed=False,notes=BL+notes+" All five states are shown in the cell numbered-states.",dev=[],measured=None)
blk('fig4-cpl-cv-bns1-lower','CV of CPL lower in FEP in BNS 1',"The CV of CPL does not differ between FEP and CTR in any of the five states (smallest corrected p = 0.69), nor in any other reading, so no numbering would reproduce it.")
blk('fig5a-occurrence-bns1-social-cognition','Occurrence of BNS 1 and social cognition, CTR',"In CTR the correlation is near zero in all five states (|r| of 0.08 or less), so no numbering would reproduce it.")
blk('fig6-medicated-cpl-cv-bns2-lower','CV of CPL lower in medicated FEP in BNS 2',"The CV of CPL is not lower in medicated FEP than in CTR at corrected p < 0.05 in any state (smallest 0.45). With ICLabel's flags it is lower in three states.")
blk('fig6-unmedicated-cpl-cv-bns1-lower','CV of CPL lower in unmedicated FEP in BNS 1',"The CV of CPL leans higher, not lower, in unmedicated FEP than in CTR in all five states (smallest corrected p = 0.093), so no numbering would reproduce it.")
blk('unmedicated-lacks-medicated-differences','Unmedicated FEP lack the differences of medicated FEP',"Total explained variance does not differ between unmedicated FEP and CTR (p = 0.31), and the CV of CPL in no state (smallest corrected p = 0.096), so the absence would hold under any numbering.")
blk('fig7a-coverage-bns2-social-cognition','Coverage of BNS 2 and social cognition, unmedicated FEP',"No state meets it (the most negative r is -0.23).")
blk('fig7b-occurrence-bns5-social-cognition','Occurrence of BNS 5 and social cognition, unmedicated FEP',"No state meets it (the largest r is 0.34, corrected p = 0.35).")
blk('figs3-gcp-ev-cognition','GCP and explained variance with cognition, subgroups',"None of the four kinds of correlation is met in any state in the main reading.")
blk('figs5-gcp-bizb-unmedicated','GCP and BIZB, unmedicated FEP',"GCP correlates with BIZB in all five states in the main reading (r = -0.54 to -0.61, corrected p = 0.014 to 0.037), so the claim would hold under any numbering; in the other readings it holds in none to five of the states. The variant without outliers was not run.")
blk('figs6-graph-bizb-unmedicated','Graph metrics and BIZB, unmedicated FEP',"Mean CPL correlates with BIZB in two states (r = 0.59 and 0.56). Mean strength and clustering have the expected sign with r down to -0.52 without reaching corrected p < 0.05, and their CVs do not meet the criterion. The variant without outliers was not run.")
blk('figs5-gcp-cv-bns5-hallucinations','CV of GCP in BNS 5 and hallucinations, unmedicated FEP',"The sign is negative in every state (r = -0.34 to -0.43) but no corrected p is below 0.05.")
blk('figs10-graph-ava-unmedicated','Graph metrics and AVA, unmedicated FEP',"Mean strength and clustering meet the criterion in all five states (r = -0.52 to -0.64) and mean CPL in four (r = 0.51 to 0.57; 0.46 in the other), so most of the claim would hold under any numbering. The variant without outliers was not run.")
blk('fig8a-graph-bns5-alogia','Graph metrics of BNS 5 and alogia, unmedicated FEP',"No state meets it for any of the three metrics (|r| of 0.27 or less).")
blk('fig8b-graph-bns5-attention','Graph metrics of BNS 5 and attention symptoms',"No state meets it in either group, and in three of the states strength and clustering lean the other way in unmedicated FEP.")
blk('fig8b-temporal-bns4-attention','Temporal measures of BNS 4 and attention symptoms, medicated FEP',"No state meets it (the largest r is 0.14).")
SEEDS_PREP="Every result under the five seeds repeats the clustering and the permutations, not the preprocessing, whose only random part (the channel check of clean_rawdata) ran under one seed for time."
PYEOF
ls papers | head; find / -name "*01249*" -not -path "/proc/*" 2>/dev/null | head; find /home/runner/work $TMPDIR -maxdepth 4 -iname "paper*" 2>/dev/null | head; python3 - <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR']+'/w'); import rec,collections
print(len(rec.C),collections.Counter(c['o'] for c in rec.C.values()))
import re; t=open('claims/aubonnet-2026.yaml').read(); ids=re.findall(r'^- id: (\S+)',t,re.M); print(len(ids),set(ids)^set(rec.C))
E
```

```
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
paper/10.1007-s10548-026-01249-9.supp-10548_2026_1249_MOESM1_ESM.docx
paper/10.1007-s10548-026-01249-9.txt
papers
schemas/paper-match.schema.json
paper
docs/paper-first.md
tools/paper_keys.py
tools/papers_manifest.py
tools/paper_records.py
tools/paper_match.py
44 Counter({'reproduced': 16, 'blocked': 15, 'not_reproduced': 11, 'partially_reproduced': 2})
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > mk.py <<'PYEOF'
# texts of the notebook, README and attempt record, from rec.py
import json,os,sys,textwrap; from rec import *
import yaml
E=' ID='aubonnet-2026'
L={R:'Reproduced',P:'Partially reproduced',N:'Not reproduced',B:'Blocked: other (no matching state)'}
ids=[l[6:].strip() for l in open(f'{E}/claims/{ID}.yaml') if l.startswith('- id: ')]; assert set(ids)==set(C)
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
T={c:f"**Result: {L[v['o']].lower()}{' (on an assumption)' if v['assumed'] else ''}.** {v['res']}" for c,v in C.items() if v['o']!=B}
T['header']=f'''# Aubonnet et al. (2026): static and dynamic alpha-band networks in first-episode psychosis

**Paper.** "What Static Connectivity Misses: Dynamic Alpha-Band Brain Network States in First-Episode Psychosis", Brain Topography, doi:10.1007/s10548-026-01249-9.

**Data.** OpenNeuro ds003944, version 1.0.1 (doi:10.18112/openneuro.ds003944.v1.0.1) and OpenNeuro ds003947, version 1.0.1 (doi:10.18112/openneuro.ds003947.v1.0.1). Both are pinned to 1.0.1 because the paper cites that version; it is also the newest. Every file is read from the archive into memory by its version id.

**Text read.** The claims file `claims/aubonnet-2026.yaml` was written from the article on PubMed Central (PMC13569610) and its supplement. Method details it lacks were taken from the same texts, and the helpers cite the passage. The open details O1 to O9 are those listed at its head.

**Abbreviations.** FEP is first-episode psychosis, CTR controls, wPLI the weighted phase lag index, CPL characteristic path length, GCP the global connectivity power (SD of the connectivity values of a window), BNS a brain network state, CV the coefficient of variation.

| Claim | Status | Finding |
|---|---|---|
'''+'\n'.join(f"| `{c}` | {'blocked' if C[c]['o']==B else 'tested'} | {C[c]['title']} |" for c in ids)
T['sanity']='''What the checks show. The groups, sexes and ages agree with the paper once each person is counted once (below). Channel names are consistent with the signal: alpha stands out more over posterior than frontal channels in most people. Recordings last at least 300 s, so everyone has the 979 windows the paper states. No two recordings hold the same trace. Cleaned spectra have a clear alpha peak, lower in FEP. The recordings are continuous, without events, so there is no trial clock to check.

What they do not show. The files give no electrode positions, so template positions are used for the channel names.'''
T['numbered_intro']='''## Findings on numbered states (blocked)

Fifteen claims concern a state by its number. No state found here fits the descriptions of the paper's states, so these claims are blocked, as the criterion of `fig3-bns-topography` says. The table shows each test in all five states, so that a reader can see what any numbering would give.'''
T['numbered_text']='''No outcome is drawn from this table. Some findings would come out the same under any numbering. GCP falls with BIZB in all five states in unmedicated FEP, and mean strength and clustering fall with AVA in all five. The CV of CPL is not lower in FEP than in CTR in any state, and occurrence is unrelated to social cognition in CTR in every state.'''
DIFF='''- Preprocessing is a Python rebuild of the EEGLAB steps (asrpy for ASR, python-picard, mne-icalabel, and the channel checks of clean_rawdata rewritten). Recordings are resampled to 250 Hz first. ICLabel was trained on EEGLAB's own decompositions, and single connections depend strongly on the ICA solution, though the averages over the brain are stable.
- The head model is a three-shell OpenMEEG model on the fsaverage template with 20,484 sources, in MNE, in place of Brainstorm's template with 15,000. Each boundary mesh has 642 vertices. Electrode positions are a template's.
- The 200 k-means restarts run on every tenth window and the best five solutions (two in the scan over k) are refined on all windows.
- Bad windows in the variant O2 (b) are deleted after cleaning.
- The preprocessing ran under one seed. The five seeds repeat the clustering and the permutations.
- Five people have two recordings. The first id is used; the other session is the variant `second_sessions`.
- People without SAPS and SANS count as zero in the symptom tables, and those without a dose count as unmedicated, as the paper's counts require.'''
FDATA='''- Five people appear under two ids (sub-2174, 2176, 2177, 2193 and 2221, each also with an A), with the same scores and ages days apart. Nothing in the files says so.
- Three recordings hold 11 to 21 s of exact zeros on every channel near the start.
- 55 recordings are sampled at 3000 Hz, not the 1000 Hz of the paper.
- The sidecar puts SANS item 8 under alogia; the scale and the paper put it under affective flattening.
- The sidecars name TP9 as the reference, but ds003944 stores a signal under TP9, and there are no electrode positions.
- A few people lack a dose, symptom, GAS or cognitive scores, without a note.'''
import collections; n=collections.Counter(v['o'] for v in C.values())
T['summary']=f'''## Summary

{n[R]} claims are reproduced, {n[P]} partially, {n[N]} not, and {n[B]} are blocked, of {len(C)}.

| Claim | Outcome | Rests on an assumption |
|---|---|---|
'''+'\n'.join(f"| {C[c]['title']} (`{c}`) | {L[C[c]['o']]} | {'yes' if C[c]['assumed'] else ''} |" for c in ids)+f'''

{SENT}

The sample, its scores and the alpha power difference match the paper. The static group differences have the paper's direction but do not reach p < 0.05, and the network of lower connectivity is far smaller. The link between static connectivity and negative symptoms (ANA and AVA) in unmedicated FEP holds in every reading. k = 5 is found again, but the five states do not look like the paper's, so the findings on numbered states could not be judged.

### How the analysis differs from the paper's

{DIFF}

### What was found about the datasets

{FDATA}'''
json.dump(T,open('text.json','w'))
short=lambda c:C[c]['title']
open(f'{E}/entries/{ID}/README.md','w').write(f'''# Aubonnet et al. (2026) from OpenNeuro ds003944 and ds003947

Tests the findings of [Aubonnet et al. (2026)](https://doi.org/10.1007/s10548-026-01249-9) on the two
OpenNeuro datasets it pools, [ds003944](https://openneuro.org/datasets/ds003944/versions/1.0.1) and
[ds003947](https://openneuro.org/datasets/ds003947/versions/1.0.1), both at version 1.0.1: resting EEG of 78
people with first-episode psychosis (FEP) and 60 controls (CTR).

| Claim | Outcome |
|---|---|
'''+'\n'.join(f"| {short(c)} | {L[C[c]['o']]}{' (assumption)' if C[c]['assumed'] else ''} |" for c in ids)+f'''

{SENT}

"Assumption" marks an outcome that would differ under another reading of a detail the paper leaves open. The
attempt record, with the reasons and the differences from the paper's method, is
[`attempts/{ID}-01.yaml`](../../attempts/{ID}-01.yaml).

Checks made on the data: counts by group, sex and age; sampling rates and durations; units and amplitude; channel
names against the distribution of alpha; copies among the recordings; missing scores; stretches of zeros.

- `reproduce_aubonnet_2026.ipynb`: the analysis. It takes about 45 minutes, most of it cleaning the 143 recordings.
- `prep.py`: reading a snapshot, cleaning, source time series, wPLI and graph metrics of one recording.
- `source.py`: the head model and the inverse operators of the 68 regions.
- `states.py`: k-means, backfitting and the state metrics.
- `stats_tests.py`: permutation tests, NBS, the ANOVA and the meta-criterion.
- `plots.py`: two small plotting functions.
''')
NB='reproduce_aubonnet_2026.ipynb'; A4,A7='openneuro-ds003944','openneuro-ds003947'
out=[]
for c in ids:
    v=C[c]; o=dict(claim=c,outcome=v['o'])
    if v['o']==B: o['blocked_by']='other'; o['notebook']=NB; o['output']='numbered-states'
    else: o['notebook']=NB; o['output']='claim:'+c
    if v['measured'] is not None: o['measured']=v['measured']
    if v['assumed']: o['assumed']=True
    o['notes']=((v['res'] or '')+' '+v['notes']).strip()
    if v['assumed'] and v['o']!=B: o['notes']+=" Question for the paper's authors: see the methods_unavailable findings."
    d=list(v['dev'])
    if PIPE in d and c not in('tables3-array-no-effect','tables3-alpha-power-group'): d.append(SEEDS_PREP)
    if d: o['deviations']=d
    out.append(o)
def F(kind,st,**k): return dict(kind=kind,**({'about':k.pop('about')} if 'about' in k else {}),statement=st,**k)
fd=lambda tag,sev,ds: dict(severity=sev,datasets=ds,notebook=NB,output='finding-'+tag)
find=[
 F('metadata_error',"Five people appear twice, as sub-2174 and sub-2174A, sub-2176 and sub-2176A, sub-2177 and sub-2177A, sub-2193 and sub-2193A, sub-2221 and sub-2221A. Sex, race and all 67 clinical and cognitive scores compared are the same and the ages differ by 1 to 23 days, while the EEG recordings differ. participants.tsv lists them as separate participants and does not say that they are the same people, so a count of participants, or an analysis that takes them as independent, is wrong by five (82 and 61 recordings are 138 people).",**fd('repeated-people','major',[A4])),
 F('other',"Three recordings hold a stretch in which all 60 EEG channels are exactly zero, near the start, which nothing in the files mentions: sub-2124 (21 s), sub-2135 (14 s) and sub-2176A (11 s). EEGLAB's flat channel rule (5 s) would flag every channel of these recordings.",about='data',**fd('zero-gaps','minor',GAPDS:=[])),
 F('other',"55 of the 143 recordings are sampled at 3000 Hz (54 of 61 in ds003947, one in ds003944), as their sidecars say; the paper states 1000 Hz for all.",about='data',**fd('sampling-rate','minor',[A4,A7])),
 F('metadata_error',"sans.json describes SANS item 8 (inappropriate affect) as part of the alogia section. The scale counts it with affective flattening, and only that grouping gives the affective flattening and alogia means of the paper's Table S1 (8.9 and 3.2).",**fd('sans-item','minor',[A4,A7])),
 F('metadata_insufficient',"The sidecars give TP9 as the reference, but ds003944 stores an ordinary EEG signal under the channel TP9 and ds003947 has no such channel. Neither dataset has electrode positions, and the channel names inside the .vhdr headers (EEG001 and so on) are not those of channels.tsv.",**fd('reference','minor',[A4,A7])),
 F('data_missing',"Scores are missing for some people with psychosis, without a note: the chlorpromazine dose for sub-2000 and sub-2054, SAPS, SANS and GAS for sub-2015 and sub-2178, the overall MCCB score for sub-2015 and sub-2125.",**fd('missing-scores','minor',MISDS:=[])),
 F('methods_unavailable',"Questions on preprocessing and sources. Which ICLabel rule defined a non-brain component: the most probable class, or a probability threshold such as EEGLAB's 0.9 for muscle and eye? Was ASR run at its default threshold of 20, and were bad windows deleted, and if so how does every person have 979 windows? Which template, source orientation and averaging over a region were used? The most probable class, no deletion and a sign-aligned mean of constrained sources were assumed; the network test, the edge-wise index, Figure 5B and Figures S8 and S9 come out differently under another of these readings."),
 F('methods_unavailable',"Was the phase for the wPLI taken from a band-pass filter and Hilbert transform over the whole recording, or from the cross-spectrum within each 600 ms window? The first was assumed. The second turns the sign of the correlations between GCP and negative symptoms, and removes the differences found here between medicated and unmedicated FEP."),
 F('methods_unavailable',"Questions on the states. Was the input of the k-means raw, normalised by GCP or centred, was polarity ignored, and is the spatial correlation in the explained variance and the backfitting centred? Were low-is-good criteria reversed in the meta-criterion of Appendix 4? The centroid matrices of the five states, or their network strengths, would let others match their states to BNS 1 to 5. No state found here fits the published descriptions, which blocks 15 claims."),
 F('methods_unavailable',"The list of the 91 metrics in the principal component analysis is not given, nor whether they were scaled. The text supports 16 metrics per state, 81 in all; the 91 tested here are a guess that adds the SD and CV of duration."),
 F('methods_unavailable',"The tails and variances of the permutation tests, and which variables were residualised, are not stated. Two-tailed tests with equal variances and residuals of both variables were assumed. The p-values printed in the supplement's figures are multiples of 0.0002, which fits doubled one-tailed p-values from 10,000 permutations."),
 F('paper_inconsistency',"The Methods give the mean ages as 22.9 (FEP) and 22.8 (CTR), Table S1 the other way round; the data agree with Table S1 (22.84 and 22.90)."),
 F('paper_inconsistency',"Table S1 names Welch's t-test but prints the 136 degrees of freedom of the pooled test. With the data, the IQ difference has p = 0.045 by Welch's test, the printed value, and 0.056 by the pooled test."),
 F('paper_inconsistency',"The counts of symptom presence in Table S2 (51 medicated and 27 unmedicated in every row) include two people who have no SAPS or SANS scores, as symptom-free. Without them one of the 27 comparisons the paper calls not significant has p = 0.040 (hallucination scores with zeros)."),
 F('paper_inconsistency',"The Results place the correlations of BNS 5 with attention symptoms in unmedicated FEP, the legend of Figure 8 in medicated FEP. The notes under Figures S5, S6 and S10 say a correlation remained not significant without outliers where the figure shows a significant one. The legend of Figure S9 names ANA where its axes say AVA."),
]
GAPDS[:]=[A4]; MISDS[:]=[A4]
rec=dict(schema_version=3,id=f'{ID}-01',datasets=[dict(archive='openneuro',id=d,version='1.0.1',doi=f'10.18112/openneuro.{d}.v1.0.1',relation='primary') for d in('ds003944','ds003947')],paper='doi:10.1007/s10548-026-01249-9',date='2027-01-01',entry=ID,
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-21'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/53117919024')),
 inputs=[dict(what="The fsaverage template anatomy (surfaces, source space and the Desikan-Killiany labels) as MNE-Python distributes it, for the head model. The paper used the software's standard template MRI.",source='https://osf.io/3bxqt (version 2, md5 5133fe92b7b8f03ae19219d5f46e4177) and https://osf.io/7ve8g (version 4, md5 b31509cdcf7908af6a83dc5ee8f49fb1)')],
 outcomes=out,findings=find)
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a:True
s=yaml.dump(rec,Dumper=D,sort_keys=False,width=100,allow_unicode=True).replace("date: '2027-01-01'","date: 2027-01-01")
open(f'{E}/attempts/{ID}-01.yaml','w').write(s)
import re
for nm,t in (('text',json.dumps(T,ensure_ascii=False)),('yaml',s),('readme',open(f'{E}/entries/{ID}/README.md').read())):
    for w in ('\u2014',' rather','\\bRather'): 
        if re.search(w,t): print('STYLE',nm,w)
PYEOF
$TMPDIR/v/bin/python - <<'E'
import pickle,os; w=os.environ['TMPDIR']+'/w/'; p=pickle.load(open(w+'demo.pkl','rb')); p=p if 'participant_id' in p.columns else p.reset_index()
print(p[p.participant_id.str.contains('2174|2176|2177|2193|2221|2124|2135|2000|2054|2015|2178|2125')][['participant_id','ds']].to_string())
E
$TMPDIR/v/bin/python mk.py && $TMPDIR/v/bin/python build.py && cd  && python tools/entry.py check entries/aubonnet-2026; grep -n "archive:" papers/datasets/aubonnet-2026.yaml attempts/*.yaml | grep -i openneuro | head -3; cat papers/datasets/aubonnet-2026.yaml; date -u
```

```
participant_id        ds
8        sub-2000  ds003944
11       sub-2015  ds003944
21       sub-2054  ds003944
40       sub-2124  ds003944
41       sub-2125  ds003944
47       sub-2135  ds003944
56       sub-2174  ds003944
57       sub-2176  ds003944
58       sub-2177  ds003944
59       sub-2178  ds003944
62       sub-2193  ds003944
69       sub-2221  ds003944
74      sub-2174A  ds003944
75      sub-2176A  ds003944
76      sub-2177A  ds003944
78      sub-2193A  ds003944
81      sub-2221A  ds003944
0 error(s)
papers/datasets/aubonnet-2026.yaml:6:- archive: openneuro
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -o ".\{60\}(GCP).\{80\}" paper/*.txt | head -3; grep -o ".\{80\}0\.05.\{40\}" paper/*.txt | head -3 >/dev/null; free -g | head -2; ls executed 2>/dev/null; sed -n 1,40p entries/aubonnet-2026/requirements.in
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  time python tools/entry.py all entries/aubonnet-2026 > $TMPDIR/w/run.log 2>&1; tail -15 $TMPDIR/w/run.log | cut -c1-600; ls -la executed/aubonnet-2026; date -u
```

```
real	47m45.174s
user	149m49.251s
sys	5m53.596s
Installed kernelspec registry-aubonnet-2026 in executed/aubonnet-2026/.venv/share/jupyter/kernels/registry-aubonnet-2026
0 error(s)
pass  reproduce_aubonnet_2026.ipynb  (2846 s)
total 1812
drwxr-xr-x 3 runner runner    4096 Jan  1 12:06 .
drwxr-xr-x 3 runner runner    4096 Jan  1 11:18 ..
-rw-r--r-- 1 runner runner     321 Jan  1 12:06 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  1 11:18 .venv
-rw-r--r-- 1 runner runner 1834120 Jan  1 12:06 reproduce_aubonnet_2026.ipynb
-rw-r--r-- 1 runner runner     175 Jan  1 12:06 result.json
Fri Jan  1 12:06:20 UTC 2027
```

**Agent**

The full run passed in 47 minutes. Now I compare its printed numbers with the dry run and extract the plots.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > cmp.py <<'E'
import nbformat,re,base64,os,io; from PIL import Image
nb=nbformat.read('executed/aubonnet-2026/reproduce_aubonnet_2026.ipynb',4)
def secs(t):
    o={}; 
    for b in t.split('\n######## ')[1:]:
        h,_,r=b.partition('\n'); o[h.strip()]=r
    return o
strip=lambda s: re.sub(r'np\.float64\(([^)]*)\)',r'\1',s)
a=secs('\n'+strip(open('dev.log').read())); a.update({k:v for k,v in secs('\n'+strip(open('dev2.log').read())).items() if 'static-no' in k})
os.makedirs('final',exist_ok=True); n=0; err=0
for c in nb.cells:
    if c.cell_type!='code': continue
    k=(c.metadata.get('tags') or [c.id])[0].replace(':','_'); txt=''
    for o in c.outputs:
        if o.output_type=='error': err+=1
        if o.output_type=='stream': txt+=o.text
        if 'data' in o and 'image/png' in o.data: n+=1; open(f'final/{n:02d}_{k}.png','wb').write(base64.b64decode(o.data['image/png']))
    A=set(l.rstrip() for l in a.get(k,'').split('\n')); new=[l for l in txt.split('\n') if l.rstrip() and l.rstrip() not in A]
    if new: print('##',k); print('\n'.join(l[:330] for l in new[:14]))
print('errors',err,'images',n)
E
$TMPDIR/v/bin/python cmp.py
```

```
## c005
Downloading data from 'https://osf.io/download/3bxqt?version=2' to file '/tmp/claude-1001/tmp6cxybdnn/temp.zip'.
Downloading data from 'https://osf.io/download/7ve8g?version=4' to file '/tmp/claude-1001/tmpesuuft0h/temp.zip'.
71 points have been mapped to mesh Head
head model 163 s, 20484 sources, 68 regions
[0;93m2027-01-01 11:22:16.263829032 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f
[0;93m2027-01-01 11:22:20.666056112 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f
[0;93m2027-01-01 11:22:23.679669510 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f
[0;93m2027-01-01 11:22:23.714577207 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f
Try calibrating ASR with cleaner data.
Try calibrating ASR with cleaner data.
Try calibrating ASR with cleaner data.
Try calibrating ASR with cleaner data.
Try calibrating ASR with cleaner data.
Try calibrating ASR with cleaner data.
## finding-reference
SD of TP9 in ds003944: median 12.4 uV, smallest 4.5 uV (a reference channel would be flat)
## c075
resi
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -rn "Try calibrating" $TMPDIR/v/lib/python*/site-packages/asrpy/ entries/aubonnet-2026/prep.py | head; grep -n "^def asr" -A45 entries/aubonnet-2026/prep.py; grep -o "Try calibrating" executed/aubonnet-2026/reproduce_aubonnet_2026.ipynb | wc -l
cat > sheetf.py <<'E'
import glob; from PIL import Image
fs=sorted(glob.glob('final/*.png')); cols=3
for n,a in enumerate(range(0,len(fs),9)):
    ims=[]
    for f in fs[a:a+9]:
        i=Image.open(f).convert('RGB'); s=640/i.width if i.width>640 else 1; ims.append(i.resize((int(i.width*s),int(i.height*s))))
    rows=[ims[j:j+cols] for j in range(0,len(ims),cols)]; H=[max(i.height for i in r) for r in rows]
    S=Image.new('RGB',(650*cols,sum(H)),'white'); y=0
    for r,h in zip(rows,H):
        for k,i in enumerate(r): S.paste(i,(650*k,y))
        y+=h
    S.save(f'fsheet{n}.png')
print(len(fs))
E
$TMPDIR/v/bin/python sheetf.py
```

```
grep: /tmp/claude-1001/v/lib/python3.13/site-packages/asrpy/__pycache__/asr.cpython-313.pyc: binary file matches
/tmp/claude-1001/v/lib/python3.13/site-packages/asrpy/asr.py:788:        print('Try calibrating ASR with cleaner data.')
163:def asr(x):
164-    """Artifact subspace reconstruction, burst criterion 20 [O2, default]."""
165-    from asrpy.asr import asr_calibrate, asr_process, clean_windows
166-    from asrpy.asr_utils import yulewalk
167-    f = np.array([0, 2, 3, 13, 16, 40, min(80.0, FS / 2 - 1), FS / 2]) * 2 / FS
168-    B, A = yulewalk(8, f, np.array([3, .75, .33, .33, 1, 1, 3, 3]))
169-    clean, _ = clean_windows(x, sfreq=FS, win_len=0.5, win_overlap=0.66, max_bad_chans=0.1)
170-    clean = clean[:, :clean.shape[1] // 100 * 100]                # asrpy fails when its 100-sample blocks do not fit
171-    M, T = asr_calibrate(clean, sfreq=FS, cutoff=20, ab=(A, B))
172-    la = int(FS * 0.25)
173-    y = asr_process(np.concatenate([x, np.zeros((len(x), la))], 1), FS, M, T, 0.5, 0.25, 32, 0.66, (A, B), None, None, None,
174-                    None, False, "euclid", 15)
175-    return y[:, la:]
176-
177-
178-def clean_window_mask(x):
179-    """clean_rawdata's final step [O2, reading (b), default]: drop 1 s windows where more than 25% of channels exceed 7 SD."""
180-    from asrpy.asr import clean_windows
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 770,800p $TMPDIR/v/lib/python3.13/site-packages/asrpy/asr.py; grep -n "def geometric_median\|def asr_process" $TMPDIR/v/lib/python3.13/site-packages/asrpy/*.py; grep -n "nbh\|maxdims\|minz\|rank\|clean_sig" $TMPDIR/v/lib/python3.13/site-packages/asrpy/asr.py | head -20; grep -n "_fit_eeg_distribution" entries/aubonnet-2026/prep.py
```

```
sample_maskidx = np.arange(
                offsets[removed_wins[0][i]], offsets[removed_wins[0][i]] + N)
        else:
            sample_maskidx = np.vstack((
                sample_maskidx,
                np.arange(offsets[removed_wins[0][i]],
                          offsets[removed_wins[0][i]] + N)
            ))

    # delete the bad chunks from the data
    sample_mask2remove = np.unique(sample_maskidx)
    if sample_mask2remove.size:
        clean = np.delete(X, sample_mask2remove, 1)
        sample_mask = np.ones((1, ns), dtype=bool)
        sample_mask[0, sample_mask2remove] = False
    else:
        sample_mask = np.ones((1, ns), dtype=bool)
        clean = X
        print('Try calibrating ASR with cleaner data.')

[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fsheet0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fsheet1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fsheet2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fsheet3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('rec.py').read(); m=open('mk.py').read()
def r(t,a,b): assert t.count(a)==1,a; return t.replace(a,b)
s=r(s,'(duration of one state, p = 0.041)','(duration of one state, p between 0.04 and 0.05)')
m=r(m,"- Bad windows in the variant","- Three recordings are flat on all channels for 11 to 21 s (below). The flat channel rule is not applied to them, as it would remove every channel; EEGLAB's own function also keeps the data in that case.\n- Bad windows in the variant")
m=m.replace('about 45 minutes','about 47 minutes')
open('rec.py','w').write(s); open('mk.py','w').write(m)
E
sed -i 's/runtime_minutes: 45/runtime_minutes: 47/' entries/aubonnet-2026/entry.yaml
$TMPDIR/v/bin/python mk.py && $TMPDIR/v/bin/python build.py; cd  ls tools; python tools/entry.py --help | head -30; $TMPDIR/v/bin/python - <<'E'
import json,yaml,subprocess,sys
try: import jsonschema
except ImportError: subprocess.run(['uv','pip','install','-q','--python',sys.executable,'jsonschema']); import jsonschema
d=yaml.safe_load(open('attempts/aubonnet-2026-01.yaml')); d=json.loads(json.dumps(d,default=str))
v=jsonschema.Draft202012Validator(json.load(open('schemas/attempt.schema.json'))); print([ (list(e.path),e.message[:200]) for e in v.iter_errors(d)])
E
grep -rn ": .*: " attempts/aubonnet-2026-01.yaml | grep -v "'" | head; sed -n 1,75p attempts/aubonnet-2026-01.yaml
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
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "flat" entries/aubonnet-2026/prep.py | head; grep -n "jobs\|python tools" .github/workflows/*.yml | grep -i "tools/" | head -20; python - <<'E'
import json
nb=json.load(open('entries/aubonnet-2026/reproduce_aubonnet_2026.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='markdown' and ('Summary' in ''.join(c['source'])[:20] or 'Result' in ''.join(c['source'])[:12]): print(''.join(c['source'])[:5000]); print('--')
E
```

```
62:def bad_channels(x, pos, rng, corr=0.6, line=5.0, flat=5.0):
68:    for c in range(n):                                            # flat line
69:        run = np.diff(np.flatnonzero(np.r_[True, np.abs(np.diff(x[c])) > 1e-8, True]))
70:        bad[c] = run.max() > flat * FS
71:    if bad.all():                                                 # clean_flatlines removes none when all are flat [default]
73:    flatline = bad.copy()
83:    idx = np.flatnonzero(ok); W = 5 * FS; nw = T // W
95:    return flatline, noisy, low
272:    flat, noisy, low = bad_channels(x, upos, rng)
275:    bad = flat | noisy | low
.github/workflows/check.yml:52:        run: python tools/entry.py check entries/*/
.github/workflows/check.yml:112:          found=$(python tools/paper_records.py datasets "$ENTRY" --available 2>/dev/null | paste -sd' ' - || true)
.github/workflows/check.yml:147:        run: python tools/stage_files.py $FOUND
.github/workflows/check.yml:162:          echo "hash=$(python tools/entry.py hash "entries/${{ matrix.entry }}")" >> "$GITHUB_OUTPUT"
.github/workflows/check.yml:178:        run: python tools/run_entry.py "entries/${{ matrix.entry }}" --max-minutes 120 --timeout 7200
.github/workflows/colab.yml:52:            names=$(python tools/changed_entries.py "$before" HEAD | tr '\n' ' ')
.github/workflows/colab.yml:74:          python tools/colab.py build "$out" $NAMES
.github/workflows/intake.yml:114:            python tools/intake.py --issue-body-env ISSUE_BODY --issue "$ISSUE" "${args[@]}"
.github/workflows/intake.yml:116:            python tools/intake.py "$RUN_URL" --what "${WHAT:-run}" --paper "$PAPER" "${args[@]}"
.github/workflows/manifest.yml:68:          python tools/papers_manifest.py "$RUNNER_TEMP/store"
[... 121 more lines not kept]
```

**Agent**

The record validates and the text matches the outputs. This is the final run.

**Agent calls Bash**

```bash
cd  date -u; time python tools/entry.py all entries/aubonnet-2026 > $TMPDIR/w/run2.log 2>&1; tail -3 $TMPDIR/w/run2.log | cut -c1-600; cp -r $TMPDIR/w/final $TMPDIR/w/final1; $TMPDIR/v/bin/python $TMPDIR/w/cmp.py > $TMPDIR/w/cmp2.log 2>&1; date -u
```

```
Fri Jan  1 12:07:13 UTC 2027

real	48m19.982s
user	150m29.611s
sys	5m54.508s
Installed kernelspec registry-aubonnet-2026 in executed/aubonnet-2026/.venv/share/jupyter/kernels/registry-aubonnet-2026
0 error(s)
pass  reproduce_aubonnet_2026.ipynb  (2875 s)
Fri Jan  1 12:55:34 UTC 2027
```

**Agent calls Bash**

```bash
cd  grep -v "onnx\|calibrating\|^Down" $TMPDIR/w/cmp2.log | cut -c1-260; for f in $TMPDIR/w/final/*.png; do cmp -s $f $TMPDIR/w/final1/$(basename $f) || echo "plot differs: $(basename $f)"; done; python tools/entry.py handover entries/aubonnet-2026; python tools/entry.py check entries/aubonnet-2026; ls executed/aubonnet-2026/handover; git status --short | grep -v "^?? \.\|scripts"; grep -c '"outputs": \[\]' entries/aubonnet-2026/*.ipynb; ls -a entries/aubonnet-2026; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/final/23_claim_fig3-bns-topography.png"
}
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/cmp.py", line 9, in <module>
    a=secs('\n'+strip(open('dev.log').read())); a.update({k:v for k,v in secs('\n'+strip(open('dev2.log').read())).items() if 'static-no' in k})
                      ~~~~^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'dev.log'
wrote executed/aubonnet-2026/handover
0 error(s)
aubonnet-2026.yaml
plots.py
prep.py
reproduce_aubonnet_2026.ipynb
source.py
states.py
stats_tests.py
?? attempts/aubonnet-2026-01.yaml
?? entries/aubonnet-2026/
46
.
..
README.md
[... 11 more lines not kept]
```

Result: no output.

**Agent**

The comparison ran from the wrong folder, so I'm repeating it there. I'm also removing the bytecode folder I created.

**Agent calls Bash**

```bash
cd $TMPDIR/w && $TMPDIR/v/bin/python cmp.py > cmp2.log 2>&1; grep -v "onnx\|calibrating\|^Down" cmp2.log | cut -c1-260; for f in final/*.png; do cmp -s $f final1/$(basename $f) || echo "plot differs: $(basename $f)"; done
cd  git check-ignore entries/aubonnet-2026/__pycache__ executed; rm -r entries/aubonnet-2026/__pycache__; python tools/entry.py check entries/aubonnet-2026; $TMPDIR/v/bin/python -c "
import yaml,collections;d=yaml.safe_load(open('attempts/aubonnet-2026-01.yaml'));print(collections.Counter(o['outcome'] for o in d['outcomes']),len(d['findings']))"
```

```
## c005
71 points have been mapped to mesh Head
head model 163 s, 20484 sources, 68 regions
143 recordings in 26.8 min
## finding-reference
SD of TP9 in ds003944: median 12.4 uV, smallest 4.5 uV (a reference channel would be flat)
## c075
13 clusterings in 436 s, 135102 windows
residual variance of the best runs on all windows [0.20551 0.20551 0.20551 0.20551 0.20551] | of the 200 restarts (every tenth window) [0.21 0.21 0.21 0.21 0.21] | most iterations (101, 11)
total explained variance, mean over people: uncentred 0.782 (SD 0.013 ), with Pearson's correlation 0.02
SD of single-window wPLI 0.306 | of static wPLI across edges 0.024
## claim_figs11-five-states
488 s
## claim_fig3-bns-topography
  centred_windows    ['VIS* (+nan)', 'SAN* (+nan)', 'VIS* (+nan)', 'MOT* (+nan)', 'VIS* (+nan)'] 3 0 3 0
  window_spectrum    ['VIS* (+0.000)', 'MOT* (+0.020)', 'MOT* (-0.021)', 'VIS* (-0.002)', 'DAN (-0.000)'] 2 0 2 0
## claim_dynamic-no-other-group-difference
  window_spectrum: ['duration[4] t = -2.62, p = 0.047']
## claim_fig6-medicated-total-ev-lower
window_spectrum    medicated 0.8509, CTR 0.8541, t = -1.27, p = 0.2088 | with Pearson's correlation in the formula t = -1.29, p = 0.1896
[... 23 more lines not kept]
```

**Agent**

# Attempt on aubonnet-2026: final report

The attempt is finished: of 44 claims, 16 are reproduced, 2 partially reproduced, 11 not reproduced and 15 blocked. The final run passed from a clean environment with no cell errors, the entry check gives 0 errors, and the handover package is built. Nothing is committed.

## 1. Outcomes

An asterisk marks an outcome that rests on a stated assumption. No outcome changes between the five seeds.

| Claim | Outcome | Key result |
|---|---|---|
| `cohort` | Reproduced | 78 FEP, 60 CTR, 51 medicated, 27 unmedicated |
| `tables1-cognition-lower` | Reproduced | All four means match |
| `tables2-symptoms-not-different` | Reproduced | Smallest p = 0.055 |
| `tables2-gas-higher-medicated` | Reproduced | 51.1 against 43.5, p = 0.015 |
| `tables3-array-no-effect` | Reproduced | p = 0.48 |
| `tables3-alpha-power-group` | Reproduced | p = 0.037 |
| `figs1-nbs-lower-connectivity` | Partially* | p = 0.044, but 75 edges against the paper's 1694 |
| `fig2-static-strength-lower` | Not reproduced | p = 0.087, paper's direction |
| `fig2-static-clustering-lower` | Not reproduced | p = 0.083, paper's direction |
| `fig2-static-edgeni-lower` | Reproduced* | p = 0.0015, but the test is circular |
| `static-cpl-no-difference` | Reproduced | p = 0.093 |
| `static-no-subgroup-difference` | Reproduced | Smallest p = 0.117; no network |
| `static-no-correlation-whole-group` | Reproduced | No \|r\| above 0.5 |
| `static-no-cognition-correlation-subgroups` | Reproduced | No \|r\| above 0.5 |
| `figs4-static-pftd-medicated` | Not reproduced | r about 0.3, p about 0.1 |
| `figs4-static-bizb-unmedicated` | Not reproduced | r about 0.47, a near miss of the 0.5 rule |
| `figs7-static-ana-unmedicated` | Reproduced | r about 0.65, in every reading |
| `figs7-static-ava-unmedicated` | Reproduced | r about 0.67, in every reading |
| `figs11-five-states` | Reproduced* | k = 5, but fragile (3 to 6 under other seeds) |
| `fig3-bns-topography` | Not reproduced | No default mode state in any reading |
| `dynamic-no-other-group-difference` | Reproduced* | Smallest corrected p = 0.068 |
| `dynamic-medicated-unmedicated-no-difference` | Not reproduced* | The CV of GCP differs in one state, p = 0.015 |
| `dynamic-no-other-correlation-whole-group` | Reproduced | No \|r\| above 0.5 |
| `fig6-medicated-total-ev-lower` | Not reproduced | p = 0.085 |
| `fig5b-total-ev-pftd` | Not reproduced* | r = -0.29, p = 0.072 |
| `figs5-total-ev-pftd-medicated` | Not reproduced | r = -0.33, p = 0.085 |
| `figs8-gcp-ana-unmedicated` | Partially* | 5 of 6 correlations hold |
| `figs9-gcp-ava-unmedicated` | Not reproduced* | 2 of 6 correlations hold |
| `figs2-pca-dimensionality` | Not reproduced* | 82.5%, 92.7% and 4.3 against 62%, 79% and 9.6 |
| 15 claims on numbered states | Blocked (`other`) | No state found fits the paper's descriptions |

The 15 blocked claims are:
- **Figures 4 and 5A:** `fig4-cpl-cv-bns1-lower`, `fig5a-occurrence-bns1-social-cognition`
- **Figure 6:** `fig6-medicated-cpl-cv-bns2-lower`, `fig6-unmedicated-cpl-cv-bns1-lower`, `unmedicated-lacks-medicated-differences`
- **Figure 7:** `fig7a-coverage-bns2-social-cognition`, `fig7b-occurrence-bns5-social-cognition`
- **Figure 8:** `fig8a-graph-bns5-alogia`, `fig8b-graph-bns5-attention`, `fig8b-temporal-bns4-attention`
- **Supplement:** `figs3-gcp-ev-cognition`, `figs5-gcp-bizb-unmedicated`, `figs5-gcp-cv-bns5-hallucinations`, `figs6-graph-bizb-unmedicated`, `figs10-graph-ava-unmedicated`

The notebook shows these tests in all five states. Some would come out the same under any numbering, and their notes say so.

## 2. Dataset, assumptions and questions

**Found about the data**
- **Repeated people (major):** five people in ds003944 appear under two ids, such as sub-2174 and sub-2174A. Their scores are identical but the recordings differ. Counting each person once gives the paper's 138.
- **Minor problems:**
  - Three recordings have 11 to 21 s of zeros on every channel.
  - 55 recordings are at 3000 Hz, not the paper's 1000 Hz.
  - SANS item 8 is labelled under the wrong section.
  - TP9 is named as the reference but holds a signal in ds003944, and there are no electrode positions.
  - Some doses and scores are missing without a note.

**Main assumptions**
- A component is non-brain when its most probable ICLabel class is not Brain.
- ASR runs at a threshold of 20 and bad windows are kept.
- Each region is the sign-aligned mean of its constrained sources.
- Phase comes from a band-pass filter and Hilbert transform over the whole recording.
- The k-means input is raw vectors.
- Explained variance uses the uncentred correlation.

**Questions for the paper's authors** (five `methods_unavailable` findings)
- The preprocessing and source choices.
- The phase method.
- The k-means, explained variance and meta-criterion details, plus the state centroids.
- The list of 91 metrics and their scaling.
- The tails of the tests and which variables were residualised.

The record also lists four inconsistencies within the paper. I asked a reader no questions.

## 3. Points where the protocol was unclear

1. **Blocking reason:** no `blocked_by` value fits a claim that can't be judged because a parent claim was not reproduced. I used `other`.
2. **Any numbering gives the same answer:** the protocol doesn't say whether such a claim can be judged. I followed the criterion, blocked it, and put the results in the notes.
3. **Claims of absence:** step 3 says several readings don't apply to them, but step 1.6 says to run every reading. I ran them all, judged on the main one, and marked the outcome as assumed where they differed.
4. **Seeds and costly shared steps:** repeating a 27-minute preprocessing five times doesn't fit the time limit. I repeated only the clustering and permutations, and recorded that.
5. **Shared preprocessing seed:** seeds are defined per claim, not for steps that many claims share. I used the seed of `fig2-static-strength-lower`.
6. **Repeated people:** the severity table covers one recording stored as two, not one person under two ids with different recordings. I rated it `major`, because the A suffix is a hint.
7. **Result text needs a full re-run:** conclusions sit in the notebook, so correcting one number cost another 48 minutes.

## 4. Runtime and failures

- **Runtime:** the final notebook took 48 minutes: about 27 for cleaning the recordings, 3 for the head model, and 15 for clustering and the scan over k.
- **Two full runs:** the first also passed, but one sentence quoted p = 0.041 where the run gave 0.047. I corrected it and ran again; all 33 plots came out identical.
- **Small instability:** k-means in one variant (the cross-spectrum within windows) shifts slightly between environments. No outcome changes.
- **Not done:**
  - The variants without outliers for three blocked claims were not run.
  - The scan over k used only the main reading.
  - To save time, the k-means restarts ran on every tenth window and the best solutions were refined on all windows.

## End of run

102 turns, 199 minutes, $9.76 at API prices, result: success.
