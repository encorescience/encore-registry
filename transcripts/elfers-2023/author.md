# elfers-2023 · author · run 52006929151

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries attempts claims docs docs/archives tools; cat docs/protocol.md
```

```
<persisted-output>
Output too large (82.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/67797766-fc87-45d8-af88-fcfefa139b14/tool-results/bemnk69xu.txt

Preview (first 2KB):
Sat Dec 26 20:57:33 UTC 2026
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
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/elfers-2023.yaml; wc paper/*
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
 "file_path": "claims/elfers-2023.yaml"
}
```

```
1	# Claims for Elfers et al. (2023), "Distension evoked mucosal secretion in human and porcine colon in
2	# vitro", doi:10.1371/journal.pone.0282732, on SPARC:330.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-26, protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read: paper/10.1371-journal.pone.0282732.txt, the article as served by Europe PMC (PMC10101454,
8	# open access JATS, flattened), with the main text, Methods, Table 1 and figure legends. No PDF was
9	# supplied, so no figure was seen. The p-values and n that the paper prints only inside Figures 2 to 8
10	# are therefore not recorded here.
11	# Supplement: S1 Fig (photograph of a porcine intestine) and S1 and S2 Videos (distension with and
12	# without the filter), known from their legends only. No reported number rests on them. The text read
13	# has no data availability statement.
14	#
15	# Code read: the one item the paper links, doi:10.26275/4QVR-KWZQ (SPARC:68, version 1), file
16	# files/docs/pressure11.txt, the Arduino program of the syringe pump. It has no commit; it is pinned by
17	# the dataset version. It drives the pump to a set pressure, holds for a wait time typed in by the user,
18	# and returns. It holds no analysis and none of the experiments' settings, so it settles no detail below.
19	# Analysis was done in GraphPad Prism 9.0.0 (Methods, Statistical analysis); no analysis code is linked.
20	#
[... 762 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper docs docs/archives tools entries/fouke-2025; ls targets questions queue | grep -i -A2 -B2 elfers; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/archives/sparc.md; cat README.md | head -150; cat papers/datasets/elfers-2023.yaml; ls papers/author-notes | grep elf; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; cat attempts/fouke-2025-01.yaml
```

```
<persisted-output>
Output too large (52.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/67797766-fc87-45d8-af88-fcfefa139b14/tool-results/bevlepw73.txt

Preview (first 2KB):
# SPARC

- **Datasets.** A dataset on the SPARC Portal (`sparc.science`), the data
  portal of the NIH SPARC program on the peripheral nervous system and the
  organs it controls. SPARC publishes through Pennsieve Discover, and a
  dataset is named by its Pennsieve Discover id:
  `https://sparc.science/datasets/206` is `SPARC:206`, in folders
  `sparc-206`. Many SPARC datasets are computational models, scaffolds or
  tools, not experiments. So the registry's list, `targets/sparc.json`, is
  built from chosen ids by `tools/build_sparc_targets.py`. For now it holds
  three experimental datasets whose paper is in PubMed Central, to test the
  pipeline on SPARC. The builder reads each dataset's metadata, versions and
  file list from Pennsieve Discover's public API
  (`https://api.pennsieve.io/discover/datasets/<id>`). The papers are the
  dataset's related publications marked `IsDescribedBy` (and
  `IsReferencedBy`, `IsSupplementTo` or `IsDocumentedBy`). SPARC's own DOIs
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,140p paper/*.txt | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/design.md | head -c 14000; cat entries/fouke-2025/omr.py | head -120; python3 -c "
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'])
for c in nb['cells'][:9]+nb['cells'][-3:]:
  print('-----',c['cell_type'],c.get('metadata'),c.get('id'));print(''.join(c['source'])[:1800])"
```

```
<persisted-output>
Output too large (33KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/67797766-fc87-45d8-af88-fcfefa139b14/tool-results/bj833w2bi.txt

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
cd $TMPDIR; curl -s "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/330/manifest.json?versionId=NlNRAW7DItyZqiYVRtMUNlK9lCE_d4IR" -o m.json; python3 -c "
import json
m=json.load(open('m.json'));print({k:v for k,v in m.items() if k!='files'});print(m['files'][0]);print(len(m['files']))
for f in m['files'][:400]:print(f['size'],f['path'])"
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/67797766-fc87-45d8-af88-fcfefa139b14/tool-results/bre63el02.txt",
 "limit": 130
}
```

```
1	{'datePublished': '2023-08-18', 'pennsieveDatasetId': 330, 'version': 1, 'name': 'Ussing chamber experiments for distension evoked secretion in human colon', 'description': 'Distention evoked secretion in human colon', 'creator': {'first_name': 'Klaus', 'last_name': 'Michel', 'orcid': '0000-0003-2359-6428'}, 'contributors': [{'first_name': 'Michael', 'last_name': 'Schemann', 'orcid': '0000-0003-1007-9843'}, {'first_name': 'Stephanie', 'last_name': 'Schäuffele'}, {'first_name': 'Klaus', 'last_name': 'Michel', 'orcid': '0000-0003-2359-6428'}, {'first_name': 'Gemma', 'last_name': 'Mazzuoli-Weber', 'degree': 'D.V.M.', 'orcid': '0000-0001-7803-3556'}], 'sourceOrganization': 'SPARC', 'keywords': ['enteric nervous system', 'mechanosensitivity', 'human', 'secretion', 'ussing chamber', 'colon'], 'license': 'Creative Commons Attribution', '@id': 'https://doi.org/10.26275/pa9i-likc', 'publisher': 'The University of Pennsylvania', '@context': 'http://schema.org/', '@type': 'Dataset', 'schemaVersion': 'http://schema.org/version/3.7/', 'relatedPublications': [{'doi': '10.17504/protocols.io.8epv5joqdl1b/v1', 'relationshipType': 'IsSupplementedBy'}, {'doi': '10.1371/journal.pone.0282732', 'relationshipType': 'IsDescribedBy'}, {'doi': '10.26275/4qvr-kwzq', 'relationshipType': 'IsDocumentedBy'}], 'pennsieveSchemaVersion': '4.0'}
2	{'name': 'animal_subject.csv', 'path': 'metadata/records/animal_subject.csv', 'size': 11650, 'fileType': 'CSV', 's3VersionId': 'g0D2PRIe_IS5hue3Pcwy9H2iZ9GhofTC', 'sha256': 'znMFEUh7OYG3w9XFc4J1304FDm2mBKInvNcSCRjYXfg='}
3	881
4	11650 metadata/records/animal_subject.csv
5	65 metadata/records/award.csv
6	27061 banner.jpg
7	24 changelog.md
8	15244 files/dataset_description.xlsx
9	149484 metadata/records/file.csv
10	335 metadata/records/human_subject.csv
11	414270 manifest.json
12	40184 files/primary/manifest.xlsx
13	334 metadata/records/protocol.csv
14	4655 readme.md
15	789 metadata/records/researcher.csv
16	2653531 files/primary/sub-ED101081/sam-ED101081-C
[... 114 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/67797766-fc87-45d8-af88-fcfefa139b14/tool-results/bevlepw73.txt",
 "offset": 30
}
```

```
30	  dataset has a `manifest.json`, which lists every file with its `path`,
31	  `size`, `s3VersionId` and `sha256`. The target list gives the object
32	  version of the pinned version's manifest as `manifest_version`, so the
33	  manifest is at
34	  `https://<bucket>.s3.amazonaws.com/<id>/manifest.json?versionId=<manifest_version>`.
35	  Each file is at
36	  `https://<bucket>.s3.amazonaws.com/<id>/<path>?versionId=<s3VersionId>`.
37	  Open files with `fsspec.open(url, block_size=2**20)`, which reads ranges,
38	  and read only what a claim needs. A key without `versionId` holds the
39	  latest version, which may not be the pinned one. Pennsieve's API also lists
40	  one folder at a time, with the same object versions:
41	  `/discover/datasets/<id>/versions/<n>/files/browse?path=<folder>`. Its
42	  download endpoints need an account, and are not needed.
43	- **Checksums.** The manifest gives each file's SHA-256 in base64. The
44	  target list gives it in hex. Give in the notebook header the SHA-256 of
45	  each file read.
46	- **SPARC Data Structure.** Every dataset follows the SPARC Data Structure
47	  (SDS). Start from `readme.md` (the dataset's description), and
48	  `files/README.txt` when there is one. Then read the sheets at the top of
49	  `files/`: `dataset_description.xlsx` (the study, its contributors, its
[... 888 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 140,200p paper/*.txt | cut -c1-5000; cd $TMPDIR; cat > get.py <<'E'
import json,sys,urllib.request,io
from urllib.parse import quote
m=json.load(open('m.json'))
D={f['path']:f for f in m['files']}
B='https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/330/'
def get(p): return urllib.request.urlopen(B+quote(p)+'?versionId='+D[p]['s3VersionId']).read()
E
python3 -c "
from get import *
print(get('readme.md').decode());print(get('changelog.md').decode())
print(sum(f['size'] for f in m['files']))
for p in ['metadata/records/human_subject.csv','metadata/records/protocol.csv','metadata/records/animal_subject.csv','metadata/records/file.csv']: print(p, get(p).decode()[:1500])
import collections
print(collections.Counter(tuple(p.split('/')[:2])+(p.rsplit('.')[-1],) for p in D))
print([p for p in D if 'primary' not in p])"; curl -s https://api.pennsieve.io/discover/datasets/330/versions | head -c 1500
```

Result: the fetched text is not kept.

**Agent**

Only human data, about 430 recordings (0.9 GB). Next I'll read the metadata sheets and some recordings.

**Agent calls Bash**

```bash
cd $TMPDIR; pwd; uv venv -q v --python 3.12 && uv pip install -q --python v/bin/python pandas numpy scipy openpyxl python-calamine matplotlib fsspec aiohttp requests; cat > look.py <<'E'
from get import *
import pandas as pd
pd.set_option('display.width',250,'display.max_columns',60,'display.max_colwidth',120)
for p in ['files/dataset_description.xlsx','files/subjects.xlsx','files/samples.xlsx','files/primary/manifest.xlsx']:
    for n,d in pd.read_excel(io.BytesIO(get(p)),sheet_name=None,engine='calamine',header=None).items():
        print('=====',p,n,d.shape); print(d.head(45 if 'desc' in p else 6).dropna(axis=1,how='all').to_string()[:7000])
ps=[p for p in D if 'primary/sub' in p]
for p in ps[:2]+ps[-2:]:
    for n,d in pd.read_excel(io.BytesIO(get(p)),sheet_name=None,engine='calamine',header=None).items():
        print('=====',p,n,d.shape); print(d.head(40).to_string()[:6000])
E
v/bin/python look.py
```

```
<persisted-output>
Output too large (30KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/67797766-fc87-45d8-af88-fcfefa139b14/tool-results/btdjbn3ef.txt

Preview (first 2KB):
/tmp/claude-1001
===== files/dataset_description.xlsx Sheet1 (30, 8)
                                         0                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   1                                                                                                                                                                                 2                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import re
t=open('/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/67797766-fc87-45d8-af88-fcfefa139b14/tool-results/btdjbn3ef.txt').read()
t=re.sub(r' {3,}','  ',t); print(t[:16000])
E
```

```
/tmp/claude-1001
===== files/dataset_description.xlsx Sheet1 (30, 8)
  0  1  2  3  4  5  6  7
0  Metadata element  Description  Example  Value  Value 2  Value 3  Value n  NaN
1  Metadata Version  2.0.0  2.0.0  
===== files/subjects.xlsx Sheet1 (96, 15)
  0  1  2  3  4  5  6  7  8  9  10  11  12  13  14
0  subject id  pool id  subject experimental group  age  sex  species  strain  RRID for strain  age category  also in dataset  member of  Primary Condition that led to surgery  Body weight (kg)  YOB  Experimental date
1  sub-ED101081  NaN  Ussing chamber  80 years  female  Homo sapiens  NaN  NaN  prime adult stage  NaN  NaN  Sigma CA  64  1938  2018-11-12 00:00:00
2  sub-ED118462882  NaN  Ussing chamber  66 years  female  Homo sapiens  NaN  NaN  prime adult stage  NaN  NaN  Diverticulitis  57  1952  2018-11-07 00:00:00
3  sub-ED118481704  NaN  Ussing chamber  67 years  female  Homo sapiens  NaN  NaN  prime adult stage  NaN  NaN  Diverticulitis  62  1951  2018-11-19 00:00:00
4  sub-ED118498240  NaN  Ussing chamber  54 years  male  Homo sapiens  NaN  NaN  prime adult stage  NaN  NaN  Rectum CA  75  1964  2018-11-26 00:00:00
5  sub-ED118531493  NaN  Ussing chamber  62 years  male  Homo sapiens  NaN  NaN  prime adult stage  NaN  NaN  Sigma diverticulitis  99  1956  2018-12-17 00:00:00
===== files/samples.xlsx Sheet1 (434, 16)
  0  1  2  3  4  5  6  7  8  9  10  11  12  13  14  15
0  sample id  subject id  was derived from  pool id  sample experimental group  sample type  sample anatomical location  also in dataset  member of  laboratory internal id  date of derivation  experimental log file path  reference atlas  pathology  Body weight (kg)  YOB
1  sam-MD992-Ch2  sub-MD992  NaN  NaN  NaN  tissue  Colon ascendens  NaN  NaN  NaN  2018-06-07 00:00:00  NaN  NaN  Colon Cancer (CA)  61  1934
2  sam-MD992-Ch3  sub-MD992  NaN  NaN  NaN  tissue  Colon ascendens  NaN  NaN  NaN  2018-06-07 00:00:00  NaN  NaN  Colon Cancer (CA)  61  1934
3  sam-MD992-Ch5  sub-MD992  NaN  NaN  NaN  ti
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > load.py <<'E'
from get import *
import numpy as np, pandas as pd, pickle, time, hashlib, resource
from concurrent.futures import ProcessPoolExecutor
from python_calamine import CalamineWorkbook
def one(p):
    t0=time.time()
    try:
        b=get(p); wb=CalamineWorkbook.from_filelike(io.BytesIO(b))
        out=dict(path=p,sheets=[(s.name) for s in wb.sheets_metadata])
        rows=wb.get_sheet_by_index(0).to_python(skip_empty_area=False)
        hdr=rows[0]; out['hdr']=hdr; out['n']=len(rows)-1
        num=lambda v: v if isinstance(v,(int,float)) else np.nan
        A=np.array([[num(r[0]),num(r[1]),num(r[2])] for r in rows[1:]],float)
        out['nonnum']=[(i,r[:3]) for i,r in enumerate(rows[1:]) if not all(isinstance(v,(int,float)) for v in r[:3])][:10]
        out['comments']=[(r[0],)+tuple(r[3:]) for r in rows[1:] if any(x!='' for x in r[3:])]
        dt=np.diff(A[:,0]); out['dt']=(np.nanmin(dt),np.nanmedian(dt),np.nanmax(dt)); out['nan']=np.isnan(A).sum(0)
        out['jumps']=[(i,A[i,0],A[i+1,0]) for i in np.where(~(np.abs(dt-.1)<.02))[0][:20]]
        out['hash']=(hashlib.md5(A[:,1].tobytes()).hexdigest(),hashlib.md5(A[:,2].tobytes()).hexdigest())
        n=len(A)//10*10
        import warnings; warnings.simplefilter('ignore')
        out['x']=np.nanmean(A[:n].reshape(-1,10,3),1).astype('f4'); out['pmax']=np.nanmax(A[:n,2].reshape(-1,10),1).astype('f4')
        out['t']=time.time()-t0; out['rss']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        return out
    except Exception as e: return dict(path=p,err=repr(e))
if __name__=='__main__':
    ps=[p for p in D if 'primary/sub' in p and 'egend' not in p]
    if len(sys.argv)>1: ps=ps[:int(sys.argv[1])]
    print(len(ps)); t=time.time()
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(one,ps))
    pickle.dump(R,open('red.pkl','wb')); print(time.time()-t, [ (r['path'],r['err']) for r in R if 'err' in r], max(r.get('rss',0) for r in R))
E
v/bin/python load.py 8 && v/bin/python load.py; date -u
```

```
8
3.0215861797332764 [] 164748
434
118.43291711807251 [('files/primary/sub-MD1085/sam-MD1085-Ch7/sam-MD1085_ch7-Tabelle1.xlsx', "IndexError('list index out of range')")] 211316
Sat Dec 26 21:00:15 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s1.py <<'E'
import pickle,collections,re
R=[r for r in pickle.load(open('red.pkl','rb')) if 'err' not in r]
C=collections.Counter
print('sheets',C(len(r['sheets']) for r in R)); print('hdr',C(tuple(map(str,r['hdr'])) for r in R).most_common(40))
print('dt med',C(round(r['dt'][1],3) for r in R)); print('irregular',[(r['path'][-60:],r['dt'],r['jumps'][:3]) for r in R if r['jumps']][:15], sum(bool(r['jumps']) for r in R))
print('nan',[(r['path'][-60:],r['nan'],r['nonnum'][:2]) for r in R if r['nan'].any()][:15])
print('nocomments',[r['path'][-60:] for r in R if not r['comments']])
h=collections.defaultdict(list)
for r in R: h[r['hash'][0]].append(r['path'].split('/')[-1])
print('DUP',[v for v in h.values() if len(v)>1])
c=C(re.sub(r'\s+',' ',re.sub(r'#\d','#N',str(x))).strip() for r in R for co in r['comments'] for x in co[1:] if x!='')
print(len(c)); 
for k,v in c.most_common(): print(v,k)
E
v/bin/python s1.py > s1.txt; wc s1.txt; head -c 28000 s1.txt
```

```
1000  5477 32371 s1.txt
sheets Counter({1: 433})
hdr [(('Time in seconds', 'Channel 3', 'Channel 8', 'Comments'), 72), (('Time in seconds', 'Channel 2', 'Channel 8', 'Comments'), 71), (('Time in seconds', 'Channel 4', 'Channel 8', 'Comments'), 63), (('Time in seconds', 'Channel 1', 'Channel 8', 'Comments'), 61), (('Time in seconds', 'Channel 5', 'Channel 8', 'Comments'), 59), (('Time in seconds', 'Channel 6', 'Channel 8', 'Comments'), 54), (('Time in seconds', 'Channel 7', 'Channel 8', 'Comments'), 43), (('Time in seconds', 'Channel 5', 'Channel 7', 'Channel 8', 'Comments'), 2), (('time in seconds', 'Channel 5', 'Channel 8', 'Comments'), 2), (('Interval=', '0,1 s', '', ''), 1), (('Time in seconds', 'Channel 4', 'Channel 6', 'Channel 8', 'Comments'), 1), (('Time of seconds', 'Channel 2', 'Channel 8', 'Comments'), 1), (('Time in seconds', 'Channel 1', 'Comments', ''), 1), (('Time in seconds', 'Channel 3', 'Channel 7', 'Channel 8', 'Comments'), 1), (('ChannelTitle=', 'Channel 4', 'Channel 8', ''), 1)]
dt med Counter({np.float64(0.1): 433})
irregular [('40-Ch1/sam-ED118498240_ch1-2018_11_26_ED118498240_sigma.xlsx', (np.float64(0.09999999999854481), np.float64(0.10000000000002274), np.float64(0.1000000000003638)), [(np.int64(110122), np.float64(11012.2), np.float64(nan)), (np.int64(110123), np.float64(nan), np.float64(nan)), (np.int64(110124), np.float64(nan), np.float64(nan))]), ('40-Ch2/sam-ED118498240_ch2-2018_11_26_ED118498240_sigma.xlsx', (np.float64(0.09999999999854481), np.float64(0.10000000000002274), np.float64(0.1000000000003638)), [(np.int64(110122), np.float64(11012.2), np.float64(nan)), (np.int64(110123), np.float64(nan), np.float64(nan)), (np.int64(110124), np.float64(nan), np.float64(nan))]), ('40-Ch3/sam-ED118498240_ch3-2018_11_26_ED118498240_sigma.xlsx', (np.float64(0.09999999999854481), np.float64(0.10000000000002274), np.float64(0.1000000000003638)), [(np.int64(110122), np.float64(11012.2), np.float64(nan)), (np.int64(110123), np.float64(nan), np.float
[... 862 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
from get import *
import pandas as pd
rd=lambda p,**k: pd.read_excel(io.BytesIO(get(p)),engine='calamine',**k)
s=rd('files/samples.xlsx'); print(s['sample anatomical location'].value_counts(dropna=False)); print(s['sample id'].duplicated().sum(), s['subject id'].nunique(), s['pathology'].value_counts())
print(s.groupby('sample anatomical location')['subject id'].nunique())
u=rd('files/subjects.xlsx'); print(u.sex.value_counts(),len(u))
for a in s.columns:
    if s[a].notna().any() and s[a].nunique()<40: print(a,s[a].unique()[:40])
P=[p for p in D if 'primary/sub' in p]
fold={p.split('/')[3] for p in P if 'egend' not in p}
print('samples not in files',set(s['sample id'])-fold,'files not in samples',fold-set(s['sample id']))
leg=set(p.split('/')[3] for p in P if 'egend' in p); print('no legend',fold-leg)
L=rd([p for p in P if 'egend' in p][0],header=None); print(L.to_csv(index=False))
for p in P:
    if 'sub-MD1085' in p: print(p,D[p]['size'])
x=pd.read_excel(io.BytesIO(get('files/primary/sub-MD1085/sam-MD1085-Ch7/sam-MD1085_ch7-Tabelle1.xlsx')),sheet_name=None,engine='calamine',header=None)
print({k:(v.shape,v.head(5)) for k,v in x.items()})
import hashlib,collections
h=collections.defaultdict(list)
for p in P: h[D[p]['sha256']].append(p)
print([v for v in h.values() if len(v)>1 and 'egend' not in v[0]])
d=rd('files/dataset_description.xlsx',header=None); 
for r in d.values.tolist(): print([str(x)[:300] for x in [r[0]]+r[3:] if str(x)!='nan'])
E
```

```
sample anatomical location
Sigma                211
Colon ascendens       74
Colon transversum     67
Colon descendens      60
Colon asc.             7
Sigma                  5
Rektum                 5
Rectum                 4
Name: count, dtype: int64
0 95 pathology
Colon CA                                    66
Sigma CA                                    50
Diverticulitis                              47
CA                                          32
Sigma diverticulitis                        29
Rectum CA                                   27
Deep rectum CA                              13
Ulcerative colitis                          10
Stenosing CA upper rectum                    7
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s2.py <<'E'
import pickle,collections,re
from get import *
R=[r for r in pickle.load(open('red.pkl','rb')) if 'err' not in r]
for r in R:
    if r['hdr'][3:]!=['Comments'] or len(r['jumps']): print(r['path'].split('/')[-1],r['hdr'],r['n'],r['nan'],[(int(a),float(b),float(c)) for a,b,c in r['jumps'][:12]],r['nonnum'][:9] if r['nan'].any() else '')
print()
for i in (0,30,100,200,300,400):
    r=R[i]; print(r['path'].split('/')[-1],r['n']/600)
    for c in r['comments'][:60]: print('   ',c)
print([p for p in D if re.search('filt|xlsm|membr',p,re.I)])
E
v/bin/python s2.py | cut -c1-900
```

```
sam-ED118498240_ch1-2018_11_26_ED118498240_sigma.xlsx ['Time in seconds', 'Channel 1', 'Channel 8', 'Comments'] 179579 [9 6 7] [(110122, 11012.2, nan), (110123, nan, nan), (110124, nan, nan), (110125, nan, nan), (110126, nan, nan), (110127, nan, nan), (110128, nan, nan), (110129, nan, nan), (110130, nan, nan), (110131, nan, 0.0)] [(110123, ['Interval=', '0,100000 s', '']), (110124, ['ExcelDateTime=', 43430.8487823709, '']), (110125, ['TimeFormat=', 'StartOfBlock', '']), (110126, ['DateFormat=', '', '']), (110127, ['ChannelTitle=', 'Channel 1', 'Channel 8']), (110128, ['Range=', '10,000 V', '5,000 V']), (110129, ['UnitName=', 'µA', 'mmHg']), (110130, ['TopValue=', 1000.0, 284.1]), (110131, ['BottomValue=', -1000.0, -412.7])]
sam-ED118498240_ch2-2018_11_26_ED118498240_sigma.xlsx ['Time in seconds', 'Channel 2', 'Channel 8', 'Comments'] 179579 [9 7 7] [(110122, 11012.2, nan), (110123, nan, nan), (110124, nan, nan), (110125, nan, nan), (110126, nan, nan), (110127, nan, nan), (110128, nan, nan), (110129, nan, nan), (110130, nan, nan), (110131, nan, 0.0)] [(110123, ['Interval=', '', '']), (110124, ['ExcelDateTime=', datetime.datetime(2018, 11, 26, 20, 22, 14, 797000), '']), (110125, ['TimeFormat=', '', '']), (110126, ['DateFormat=', '', '']), (110127, ['ChannelTitle=', 'Channel 2', 'Channel 8']), (110128, ['Range=', '10,000 V', '5,000 V']), (110129, ['UnitName=', 'µA', 'mmHg']), (110130, ['TopValue=', 997.6, 284.1]), (110131, ['BottomValue=', -997.6, -412.7])]
sam-ED118498240_ch3-2018_11_26_ED118498240_sigma.xlsx ['Time in seconds', 'Channel 3', 'Channel 8', 'Comments'] 179579 [9 7 7] [(110122, 11012.2, nan), (110123, nan, nan), (110124, nan, nan), (110125, nan, nan), (110126, nan, nan), (110127, nan, nan), (110128, nan, nan), (110129, nan, nan), (110130, nan, nan), (110131, nan, 0.0)] [(110123, ['Interval=', '', '']), (110124, ['ExcelDateTime=', '', '']), (110125, ['TimeFormat=', '', '']), (110126, ['DateFormat=', '', '']), (110127, ['ChannelTitle=', 'Channel 3', 'Channe
[... 153 more lines not kept]
```

**Agent calls WebFetch**

```json
{
 "url": "https://www.protocols.io/view/ussing-chamber-experiments-for-distension-evoked-s-8epv5joqdl1b/v1",
 "prompt": "Reproduce the protocol text in full, especially anything on filters, pressures, volumes, buffers, calculation of amplitude, repeated distensions, drug incubation and paired design."
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p entries/elfers-2023; cat > entries/elfers-2023/ussing.py <<'E'
"""Load SPARC:330 (Ussing chamber recordings of human colon) and measure the responses to distension.

Every file is one tissue: short circuit current (Isc, "Channel 1" to "Channel 7", uA per cm2), pump
pressure ("Channel 8", mmHg) and typed comments, every 0.1 s. Files are streamed from the public bucket
at the pinned version, reduced to 1 s means as they load, and never written to disk.

Where each parameter comes from:

- Event marks. The Legend sheet deposited with each recording defines them: the comment that starts a
  stimulus, "max" (the maximum of the response, "amplitude is calculated als delta of uA at application
  start to maximum"), "corr" or "korr" (a point as long before the onset as the maximum is after it, whose
  drift to the onset is subtracted from the amplitude), and "Integral end" (the "end of secretion
  response", with "?" when estimated).
- A1, A2 (claims file, open A): Isc at the maximum, or at the end of the 60 s application, minus Isc before
  the onset. "Before" is the mean of the last 10 s, the claims file's standard choice.
- A1 uses the depositors' "max" mark for the time of the maximum. `d_a1auto` finds the maximum without it.
- d_a1corr is A1 with the drift correction of the Legend. The paper does not mention it, so it is
  a variant.
- Standard choices that cannot matter much: 1 s bins; Isc at a mark is the mean of the 3 s around it; A2 is
  the mean of seconds 55 to 60; the automatic maximum is taken on a 5 s running mean, up to the marked end or
  600 s or the next stimulus or drug.
- Conditions are read from the comments in order. A buffer change back to Krebs or a washout removes the drugs,
  but a tissue is only "naive" (drug-free, the control of open B) before its first drug or buffer change.
"""
import hashlib
import base64
import io
import json
import re
import warnings
from concurrent.futures import ProcessPoolExecutor
from urllib.parse import quote

import fsspec
import numpy as np
import pandas as pd
from python_calamine import CalamineWorkbook
from scipy import stats

BUCKET = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/330/"
MANIFEST_VERSION = "NlNRAW7DItyZqiYVRtMUNlK9lCE_d4IR"  # version 1, doi:10.26275/pa9i-likc


def read(url):
    for attempt in range(4):
        try:
            with fsspec.open(url, block_size=2**20) as f:
                return f.read()
        except Exception:
            if attempt == 3:
                raise


def manifest():
    """The pinned version's files, path -> entry (size, s3VersionId, sha256)."""
    m = json.loads(read(f"{BUCKET}manifest.json?versionId={MANIFEST_VERSION}"))
    return {f["path"]: f for f in m["files"]}


def fetch(entry):
    """A file's bytes at its pinned version, checked against the manifest's SHA-256."""
    b = read(f"{BUCKET}{quote(entry['path'])}?versionId={entry['s3VersionId']}")
    if base64.b64encode(hashlib.sha256(b).digest()).decode() != entry["sha256"]:
        raise ValueError("checksum differs: " + entry["path"])
    return b


def sheet(entry, **kw):
    return pd.read_excel(io.BytesIO(fetch(entry)), engine="calamine", **kw)


def data_paths(files):
    """Recordings: files under primary/sub-* that are not legends ("Tabelle1" is a legend under another name)."""
    return [p for p in files if "/primary/sub-" in p and not re.search(r"legend|tabelle1", p, re.I)]


def load_recording(entry):
    """One recording, as 1 s means, with its comments placed by row (some files restart their clock)."""
    rows = CalamineWorkbook.from_filelike(io.BytesIO(fetch(entry))).get_sheet_by_index(0).to_python(
        skip_empty_area=False)
    # Header: the first of the leading rows that names channels.
    h = next(i for i, r in enumerate(rows[:12]) if any(re.fullmatch(r"Channel \d", str(c).strip()) for c in r))
    header = [str(c).strip() for c in rows[h]]
    chan = {int(c[-1]): j for j, c in enumerate(header) if re.fullmatch(r"Channel \d", c)}
    named_pressure = 8 in chan
    if not named_pressure:  # one file leaves the pressure column's header out: it is the third column
        chan[8] = 2
    ncol = max(chan.values()) + 1
    num = (int, float)
    body = [r for r in rows if isinstance(r[0], num) and not isinstance(r[0], bool)]
    nonnumeric = len(rows) - len(body)
    x = np.array([[v if isinstance(v, num) else np.nan for v in r[:ncol]] for r in body], float)
    comments = [(i, str(c).strip()) for i, r in enumerate(body) for c in r[ncol:]
                if isinstance(c, str) and c.strip()]
    step = np.diff(x[:, 0])
    breaks = np.where(np.abs(step - 0.1) > 0.02)[0] + 1
    n = len(x) // 10
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        sec = lambda j: np.nanmean(x[: n * 10, j].reshape(n, 10), axis=1).astype("f4")
        isc = {k: sec(j) for k, j in chan.items() if k != 8}
        pmax = np.nanmax(x[: n * 10, chan[8]].reshape(n, 10), axis=1).astype("f4")
    main = next(k for k in chan if k != 8)
    p = entry["path"].split("/")
    return dict(path=entry["path"], subject=p[2], sample=p[3], isc=isc, pressure=sec(chan[8]), pmax=pmax,
                comments=comments, breaks=[int(b) for b in breaks], step=float(np.median(step)), header=header,
                nonnumeric=nonnumeric, named_pressure=named_pressure, seconds=n,
                trace_hash=hashlib.md5(np.nan_to_num(x[:, chan[main]]).tobytes()).hexdigest())


def load_all(files, workers=4):
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(load_recording, [files[p] for p in data_paths(files)], chunksize=4))


# --- comments -> events -------------------------------------------------------------------------------

DRUGS = [("TTX", r"\bttx\b"), ("piroxicam", r"piroxicam"), ("neostigmine", r"neostigmin"),
         ("conotoxin", r"conotoxin"), ("tropisetron", r"tropisetron"), ("gadolinium", r"gadolinium"),
         ("atropine", r"atropin|\batr\b"), ("forskolin", r"forskolin"), ("cilansetron", r"cilansetron"),
         ("PGE2", r"pge2"), ("PGD2", r"\bpgd2?\b"), ("kainate", r"kainat"), ("ampa", r"\bampa\b"),
         ("cyclothiazide", r"cyclothiazid"), ("caraway", r"k.mmel|\bhk\b"), ("peppermint", r"pfefferminz|\bhl\b")]


def classify(text):
    """(kind, detail) of one comment, without its "#n" channel tag."""
    t = re.sub(r"\s+", " ", text.lower())
    if re.search(r"int(egral|\.)? ?(end|ende)\b|\bin end\b", t):
        return "end", {"estimated": "?" in t}
    if re.search(r"\b(corr|korr)\b", t):
        return "corr", {}
    if re.search(r"el\. ?stim", t):
        return "efs", {}
    if re.search(r"\bmaxc?\b|\bma$|\b[a-z]\d+ m$", t):
        return "max", {}
    if re.search(r"amilorid", t):
        return "amiloride", {}
    if "calibration" in t or "stalled" in t:
        return "note", {}
    if re.search(r"(buffer|buffe|krebs|chlorid|hepes)", t) and re.search(r"change|krebs|clamp", t):
        if re.search(r"bicarbon|bicabon", t):
            return "buffer", {"buffer": "Cl/HCO3-free"}
        if re.search(r"chlorid|\bcl\b", t):
            return "buffer", {"buffer": "Cl-free"}
        return "buffer", {"buffer": "Krebs"}
    if re.search(r"wash ?out", t):
        return "washout", {}
    for name, rx in DRUGS:
        if re.search(rx, t):
            dose = re.search(r"(\d+)\s*(nm|µm|mm)\b", t)
            return "drug", {"drug": name, "dose": dose.group(0).replace(" ", "") if dose else ""}
    if re.search(r"mount|insert|remov", t):
        return "mount", {}
    m = re.search(r"(-?\d+) ?mm?hg", t)
    if m:
        side = "serosal" if re.search(r"\bser", t) else "mucosal" if re.search(r"\bmuc", t) else ""
        mode = ("pulse" if "puls" in t else "fast" if "fast" in t or "5000" in t else
                "slow" if "slow" in t or re.search(r"\b(500|250)\b", t) else "standard")
        # codes run into the pressure in one comment ("n320mmHg" is n3, 20 mmHg)
        run_in = re.search(r"\b[a-z](\d)(\d\d)mmhg", t)
        return "pressure", {"mmHg": int(run_in.group(2)) if run_in else int(m.group(1)), "side": side, "mode": mode}
    return "other", {}


def parse(rec):
    """The comments of one recording as (row, channel, kind, detail, text), in order."""
    out = []
    for row, text in rec["comments"]:
        parts = re.findall(r"#\s*([\d*])\s*([^#]*)", text) or [("*", text)]
        for ch, t in parts:
            kind, detail = classify(t)
            out.append((row, ch, kind, detail, t.strip()))
    return out


def _running(x, w=5):
    return pd.Series(x).rolling(w, center=True, min_periods=1).mean().to_numpy()


def responses(rec):
    """One row per stimulus (pressure, EFS or PGE2) with its condition and its response."""
    ev = parse(rec)
    segments = np.concatenate([[0], rec["breaks"], [10**9]])
    rows, active, buffer, naive, tissue, used = [], [], "Krebs", True, 0, False
    since_change = None
    for i, (row, ch, kind, det, text) in enumerate(ev):
        if kind == "mount":
            if used:
                tissue, used = tissue + 1, False
            active, buffer, naive = [], "Krebs", True
        stimulus = kind in ("pressure", "efs") or (kind == "drug" and det["drug"] == "PGE2")
        if stimulus:
            used = True
            channel = int(ch) if ch.isdigit() and int(ch) in rec["isc"] else next(iter(rec["isc"]))
            isc = rec["isc"][channel]
            t0 = row / 10
            seg_end = segments[np.searchsorted(segments, row, side="right")] / 10
            nxt = next((e for e in ev[i + 1:] if e[0] > row and e[2] in ("pressure", "efs", "drug", "buffer",
                                                                         "washout", "mount")), None)
            stop = min(nxt[0] / 10 if nxt else 1e9, seg_end, len(isc))
            later = [e for e in ev[i + 1:] if e[0] / 10 < stop or (e[2] == "end" and e[0] / 10 <= stop)]
            mx = next((e for e in later if e[2] == "max"), None)
            en = next((e for e in later if e[2] == "end"), None)
            prev = ev[i - 1] if i else None
            co = prev if prev and prev[2] == "corr" and prev[0] / 10 > 0 else None
            at = lambda t, a=1.5, b=1.5: (np.nanmean(isc[max(0, int(round(t - a))):int(round(t + b))])
                                          if t + b <= len(isc) and t - a >= 0 else np.nan)
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                base = np.nanmean(isc[max(0, int(t0) - 10):max(1, int(t0))])
                t_max = mx[0] / 10 if mx else np.nan
                t_end = en[0] / 10 if en else np.nan
                peak = at(t_max) if mx else np.nan
                a2 = np.nanmean(isc[int(t0) + 55:int(t0) + 60]) if stop >= t0 + 60 else np.nan
                lim = int(min(stop, t_end if en else t0 + 600))
                w = _running(isc[int(t0):lim]) if lim > t0 + 5 else np.array([np.nan])
                j = int(np.nanargmax(w)) if np.isfinite(w).any() else 0
                drift = base - at(co[0] / 10, 5, 5) if co else np.nan
                p = rec["pressure"][int(t0) + 5:int(t0) + 55]
                p0 = np.nanmedian(rec["pressure"][max(0, int(t0) - 30):max(1, int(t0) - 3)])
                over = rec["pressure"][int(t0):int(t0) + 120] - p0
                # first rise: Isc leaves the baseline by 3 SD of the 10 s before (5 s mean), a stated assumption
                sd = np.nanstd(isc[max(0, int(t0) - 10):max(1, int(t0))])
                up = np.where(w > base + max(3 * sd, 0.3))[0]
            rows.append(dict(
                subject=rec["subject"], sample=rec["sample"], tissue=f"{rec['sample']}/{tissue}", channel=channel,
                order=len(rows), kind="PGE2" if kind == "drug" else kind, text=text, t0=t0,
                mmHg=det.get("mmHg", np.nan), side=det.get("side", ""), mode=det.get("mode", ""), buffer=buffer,
                drugs="+".join(sorted(set(active))), naive=naive, since_change=since_change,
                t_peak=t_max - t0, t_peak_auto=float(j), duration=t_end - t0, estimated_end=bool(en and en[3]["estimated"]),
                rise=float(up[0]) if len(up) else np.nan, base=base, d_a1=peak - base, d_a2=a2 - base,
                d_a1auto=w[j] - base, d_a1corr=peak - base - drift, corr_lead=t0 - co[0] / 10 if co else np.nan,
                p_level=np.nanmedian(p) - p0 if len(p) else np.nan, p_seconds=float((over > 5).sum()),
                has_max=mx is not None, has_end=en is not None))
        if kind == "drug":
            label = det["drug"] + ("" if det["drug"] not in ("neostigmine", "conotoxin") else ":" + det["dose"])
            active, naive, since_change = active + [label], False, label
        elif kind == "buffer":
            if not (det["buffer"] == "Krebs" and buffer == "Krebs" and naive):
                naive = False
            buffer, active, since_change = det["buffer"], [], det["buffer"]
        elif kind == "washout":
            active, since_change = [], "washout"
    return rows


def region(location):
    s = str(location).strip().lower()
    if s.startswith("colon asc"):
        return "ascending"
    if s.startswith("colon trans"):
        return "transverse"
    if s.startswith("colon desc"):
        return "descending"
    return "sigma" if s == "sigma" else "rectum" if s in ("rektum", "rectum") else "unknown"


def table(recs, samples):
    df = pd.DataFrame([r for rec in recs for r in responses(rec)])
    loc = samples.set_index("sample id")["sample anatomical location"].map(region)
    df["region"] = df["sample"].map(loc)
    df["region4"] = df["region"].replace({"sigma": "sigma/rectum", "rectum": "sigma/rectum"})
    return df
E
cat > $TMPDIR/c1.py <<'E'
import sys,pickle; sys.path.insert(0,sys.argv[1])
import ussing as u, collections
if __name__=='__main__':
    f=u.manifest(); import time; t=time.time()
    recs=u.load_all(f); print(time.time()-t,len(recs))
    pickle.dump((recs,u.sheet(f['files/samples.xlsx']),u.sheet(f['files/subjects.xlsx'])),open('recs.pkl','wb'))
E
E=$PWD/entries/elfers-2023; cd $TMPDIR; time v/bin/python c1.py $E; ls -la recs.pkl
cat > c2.py <<'E'
import sys,pickle; sys.path.insert(0,'entries/elfers-2023')
import ussing as u, collections,pandas as pd,numpy as np
pd.set_option('display.width',220,'display.max_columns',60,'display.max_rows',300)
recs,samples,subs=pickle.load(open('recs.pkl','rb'))
df=u.table(recs,samples)
E
cat > c3.py <<'E'
from c2 import *
C=collections.Counter((k,str(d),) for r in recs for _,_,k,d,t in u.parse(r) if k not in('efs','max','end','corr','amiloride'))
for k,v in C.most_common(): print(v,k)
print(collections.Counter(t for r in recs for _,_,k,d,t in u.parse(r) if k in('other','note')))
print(collections.Counter(t for r in recs for _,_,k,d,t in u.parse(r) if k in('mount',)))
print([ (r['sample'],r['header']) for r in recs if not r['named_pressure']])
P=df[df.kind=='pressure']
print(P.groupby(['mmHg','side','mode']).size())
print(P[P.naive&(P['mode']=='standard')].groupby(['mmHg','side','region4']).agg(n=('tissue','size'),tis=('tissue','nunique'),sub=('subject','nunique')))
s=P[(P.mmHg==20)&(P['mode']=='standard')]
print(s[['p_level','p_seconds','t_peak','t_peak_auto','duration','d_a1','d_a2','d_a1auto','d_a1corr','corr_lead','has_max','has_end']].describe())
print(s.groupby(['buffer','drugs','side']).tissue.nunique())
print(df[df.kind=='PGE2'][['tissue','text','drugs','region4','naive','d_a1','d_a1auto','has_max']])
E
v/bin/python c3.py
```

```
103.2217173576355 433

real	1m45.933s
user	5m49.716s
sys	0m9.185s
-rw-r--r-- 1 runner runner 73969064 Dec 26 21:03 recs.pkl
918 ('pressure', "{'mmHg': 20, 'side': 'serosal', 'mode': 'standard'}")
321 ('drug', "{'drug': 'TTX', 'dose': '1µm'}")
252 ('other', '{}')
215 ('pressure', "{'mmHg': 20, 'side': 'mucosal', 'mode': 'standard'}")
125 ('pressure', "{'mmHg': 20, 'side': 'serosal', 'mode': 'pulse'}")
98 ('pressure', "{'mmHg': 20, 'side': 'mucosal', 'mode': 'pulse'}")
46 ('buffer', "{'buffer': 'Krebs'}")
45 ('drug', "{'drug': 'piroxicam', 'dose': '10µm'}")
37 ('mount', '{}')
30 ('drug', "{'drug': 'neostigmine', 'dose': '1µm'}")
24 ('pressure', "{'mmHg': 20, 'side': 'serosal', 'mode': 'fast'}")
23 ('buffer', "{'buffer': 'Cl/HCO3-free'}")
22 ('buffer', "{'buffer': 'Cl-free'}")
22 ('drug', "{'drug': 'gadolinium', 'dose': '100µm'}")
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > c4.py <<'E'
from c2 import *
P=df[(df.kind=='pressure')]
S=P[(P.mmHg==20)&(P['mode']=='standard')&(P.side!='')]
print('p outliers'); print(S[(S.p_level<15)|(S.p_level>27)|(S.p_seconds<50)][['tissue','text','t0','p_level','p_seconds','d_a1','side']].to_string())
print(S.groupby('side').p_level.describe())
# duplicates
k=df[df.has_max&df.has_end].copy(); k['key']=list(zip(k.t_peak.round(1),k.duration.round(1),k.d_a1.round(2)))
g=k.groupby('key').tissue.agg(lambda x:sorted(set(x))); print('dup events',g[g.map(len)>1].to_string())
import re
names=collections.Counter((re.sub(r'.*?(20\d\d_\d\d_\d\d.*)\.xls.',r'\1',r['path'].split('/')[-1]),tuple(r['isc'])) for r in recs); print('same rec+ch',[k for k,v in names.items() if v>1])
al=collections.defaultdict(list)
for r in recs:
    for c,x in r['isc'].items():
        if len(x)>3100: al[np.round(np.nan_to_num(x[3000:3060]),2).tobytes()].append((r['sample'],c))
print('aligned dup',[v for v in al.values() if len(v)>1])
# file name subject vs folder
print([ (r['sample'],r['path'].split('/')[-1]) for r in recs if not re.search(re.escape(r['subject'][4:]),re.sub(r'^sam-(Sigma_)?[A-Z]+\d+','',r['path'].split('/')[-1])) ])
# rec grouping: pressure trace shared by files of different subjects
ph=collections.defaultdict(set)
for r in recs: ph[np.round(np.nan_to_num(r['pressure'][2000:4000]),2).tobytes()].add(r['subject'])
print('pressure shared across subjects',[v for v in ph.values() if len(v)>1])
# EFS
e=df[df.kind=='efs']; ne=e[e.naive]; f=ne.groupby('tissue').first()
print('EFS naive tissues',len(f),'resp>0',(f.d_a1>0).sum(),'nomax',f.d_a1.isna().sum(),f.d_a1.describe())
allt=set(S.tissue); print('pressure tissues',len(allt),'with naive EFS',len(allt&set(f.index)),'neg',[ (t,round(f.d_a1[t],2)) for t in f.index if f.d_a1[t]<=0])
print('no efs at all',sorted(allt-set(e.tissue)))
print('PRESS other'); print(P[~P.mmHg.isin([20])][['tissue','text','naive','region4','t0','p_level','p_seconds','t_peak','duration','d_a1','d_a2','drugs']].to_string())
# marks
print('corr lead vs t_peak', (S.corr_lead-S.t_peak).abs().describe()); print('auto vs mark',(S.t_peak-S.t_peak_auto).abs().describe(),(S.d_a1-S.d_a1auto).abs().describe())
E
v/bin/python c4.py
cat > c5.py <<'E'
from c2 import *
# pressure steps on channel 8: per distinct recording, plateaus of >=20 s
seen=set(); out=[]
lab=df[df.kind=='pressure']
byrec=collections.defaultdict(list)
for r in recs: byrec[(np.round(np.nan_to_num(r['pressure'][2000:4000]),2).tobytes())].append(r)
for rs in byrec.values():
    r=max(rs,key=lambda q:q['seconds']); p=r['pressure']; b=pd.Series(p).rolling(601,center=True,min_periods=50).median().to_numpy(); q=p-b
    on=q>1.5; i=0
    while i<len(q):
        if on[i]:
            j=i
            while j<len(q) and on[j]: j+=1
            if 40<=j-i<=110:
                L=np.median(q[i+5:max(j-10,i+6)]); sd=q[i+15:i+50].std()
                l=[t for s in rs for t in lab[lab['sample']==s['sample']][['t0','text']].values.tolist() if abs(t[0]-i)<20]
                out.append((r['sample'],i,j-i,round(float(L),1),round(float(sd),1),l[:2]))
            i=j
        else: i+=1
o=pd.DataFrame(out,columns=['s','t','dur','lev','sd','lab']); print(len(o)); print(np.histogram(o.lev,[0,3,5,8,12,16,18,25,30,40,55,70,200]))
print(o[((o.lev<17)|(o.lev>26))&(o.sd<4)].to_string()); un=o[(o.lab.map(len)==0)]; print('unlabelled',len(un)); print(un.head(60).to_string())
E
v/bin/python c5.py
```

```
<persisted-output>
Output too large (52.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/67797766-fc87-45d8-af88-fcfefa139b14/tool-results/bk5y2mhpu.txt

Preview (first 2KB):
p outliers
                         tissue                                 text       t0    p_level  p_seconds       d_a1     side
224   sam-ED119155142-Ch5and7/0           j3 20mmHg serosal pressure  16066.0   1.960000       18.0        NaN  serosal
704        sam-FS84033390-Ch5/0            j3 20mhg serosal pressure   9154.9  12.060000       66.0  14.666664  serosal
707        sam-FS84033390-Ch5/1           j9 20mmhg serosal pressure  16210.6 -21.924999        0.0  24.884338  serosal
831        sam-FS85004888-Ch5/0           j7 20mmHg mucosal pressure   8513.5  11.230000       50.0   5.987999  mucosal
1696           sam-MD1034-Ch2/0              20mmHg mucosal pressure   4784.5   5.730000       30.0        NaN  mucosal
1697           sam-MD1034-Ch2/0  20mmHg mucosal pressure- plug leaks   4784.5   5.730000       30.0        NaN  mucosal
1741           sam-MD1036-Ch3/0           q7 20mmHg serosal pressure   7990.0  10.795001       57.0  34.475998  serosal
1744           sam-MD1038-Ch2/0           w3 20mmHg serosal pressure   5205.0  14.945000       66.0  12.401000  serosal
1752           sam-MD1038-Ch3/0           q9 20mmHg mucosal pressure  13217.0  11.890000       65.0   0.949000  mucosal
1765           sam-MD1038-Ch6/0           n5 20mmHg mucosal pressure   7586.0  14.995001       67.0   8.641003  mucosal
2227           sam-MD1040-Ch1/0           y3 20mmHg serosal pressure   5192.5  13.699999       73.0  22.286001  serosal
         count       mean       std        min       25%        50%        75%        max
side                                                                                     
mucosal  215.0  20.916884  2.624894   5.730000  19.95750  21.059999  22.282500  25.830000
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/67797766-fc87-45d8-af88-fcfefa139b14/tool-results/bk5y2mhpu.txt; sed -n 24,400p $F | cut -c1-1500 | head -c 26000
```

```
mean      26.804157
std       28.260601
min     -111.334007
25%        9.858259
50%       20.495331
75%       36.974995
max      193.129654
Name: d_a1, dtype: float64
pressure tissues 331 with naive EFS 328 neg [('sam-ED118498240-Ch5/0', np.float32(-0.14)), ('sam-ED119028280-Ch4/0', np.float32(-3.28)), ('sam-ED119522927-Ch7/0', np.float32(-1.05)), ('sam-ED119526850-Ch5/0', np.float32(-0.96)), ('sam-ED120201867-Ch7/0', np.float32(-0.31)), ('sam-ED120218034-Ch7/0', np.float32(-0.72)), ('sam-ED120268970-Ch4/0', np.float32(-1.4)), ('sam-FS1306161-Ch4/0', np.float32(-1.21)), ('sam-FS84031970-Ch7/0', np.float32(-0.55)), ('sam-FS84040461-Ch4/0', np.float32(-0.18)), ('sam-FS85020149-Ch5/0', np.float32(-0.49)), ('sam-FS85037923-Ch3/0', np.float32(-0.19)), ('sam-FS85039630-Ch4/0', np.float32(-0.07)), ('sam-FS85047438-Ch2/0', np.float32(-0.83)), ('sam-FS85047438-Ch6/0', np.float32(-0.36)), ('sam-FS86032994-Ch2/0', np.float32(-1.05)), ('sam-FS86036561-Ch3/0', np.float32(-0.16)), ('sam-FS86036561-Ch4/0', np.float32(-84.93)), ('sam-FS86036561-Ch6/0', np.float32(-111.33)), ('sam-MD1003-Ch3/0', np.float32(-0.11)), ('sam-MD1038-Ch5/0', np.float32(-0.17)), ('sam-MD1049-Ch2/0', np.float32(-0.81)), ('sam-MD1049-Ch4/0', np.float32(-0.63)), ('sam-MD1049-Ch5/0', np.float32(-0.47)), ('sam-MD1051-Ch5/0', np.float32(-0.08)), ('sam-MD1051-Ch6-02/0', np.float32(-0.52)), ('sam-MD1058-Ch1/0', np.float32(-0.44)), ('sam-MD1060-Ch2/0', np.float32(-0.38)), ('sam-MD1064-Ch7/0', np.float32(-0.79)), ('sam-MD1067-Ch5/0', np.float32(-1.54))]
no efs at all ['sam-ED119155142-Ch5and7/1', 'sam-MD1024-Ch3and7/1', 'sam-MD1079-Ch5and7/1']
PRESS other
                    tissue                                                text  naive       region4       t0    p_level  p_seconds  t_peak  duration        d_a1        d_a2 drugs
2       sam-ED101081-Ch1/0                         y5 -20mmHg serosal pressure   True  sigma/rectum   9850.5   1.200000        0.0   300.5    1097.5   35.235001    0.509000      
13      s
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > c6.py <<'E'
from c2 import *
ex={'sam-ED119155142-Ch5and7','sam-MD1034-Ch2','sam-ED101081-Ch1'}
for r in recs:
    ev=u.parse(r); t=' '.join(x[4].lower() for x in ev)
    if 'turned' in t or 'human 2' in t or any(k=='mount' for _,_,k,_,_ in ev) or r['sample'] in ex or re.search(r'10mmhg|60mmhg|50mmhg serosal pressure$',t):
        print(r['sample'],r['breaks'],list(r['isc'])); print('   ',' | '.join(f"{a/10:.0f} #{b} {e}" for a,b,c,d,e in ev if c not in('end','corr') and e!='-')[:1100])
E
sed -i '1a import re' c6.py; v/bin/python c6.py | head -c 24000
```

```
sam-ED101081-Ch1 [] [1]
    5142 #1 y1 El. Stim. Ch. 1,10Hz, 10sec, 20V | 5214 #1 y2 max | 7348 #1 y3 20mmHg serosal pressure | 7474 #1 y4 max | 9850 #1 y5 -20mmHg serosal pressure | 10151 #1 y6 max | 13000 #1 TTX 1µM serosal administration | 15084 #1 y7 20mmHg serosal pressure | 15194 #1 y8 max | 17078 #1 y9 20mmHg mucosal pressure | 17145 #1 y10 max
sam-ED119007763-Ch2 [] [2]
    4095 #2 w1 El. Stim. Ch. 2, 10Hz, 10sec, 20V | 4190 #2 w2 max | 5224 #2 change cable | 6134 #2 w3 20mmHg serosal pressure | 6270 #2 w4 max | 7982 #2 w5 20mmHg serosal pressure | 8095 #2 w6 max | 9847 #2 1µM TTX ser | 11794 #2 w7 20mmHg serosal pressure | 11904 #2 w8 max | 13754 #2 remove tissue | 15582 #2 Mounting Tissue ED2
sam-ED119007763-Ch3 [] [3]
    4134 #3 q1 El. Stim. Ch. 3, 10Hz, 10sec, 20V | 4226 #3 q2 max | 6282 #3 q3 20mmHg mucosal pressure | 6296 #3 q4 max | 6490 #3 q4 max | 8123 #3 q5 20mmHg serosal pressure | 8228 #3 q6 max | 9935 #3 q7 20mmHg mucosal pressure | 9952 #3 q8 max | 11939 #3 q9 20mmHg serosal pressure | 12042 #3 q10 max | 14138 #3 remove tissue
sam-ED119007763-Ch4 [] [4]
    4174 #4 g1 El. Stim. Ch. 4, 10Hz, 10sec, 20V | 4256 #4 g2 max | 6432 #4 g3 20mmHg serosal pulse pressure | 6543 #4 g4 max | 8257 #4 g5 20mmHg serosal pulse pressure | 8364 #4 g6 max | 10082 #4 1µM TTX ser | 12084 #4 g7 20mmHg serosal pulse pressure | 12184 #4 g8 max | 14608 #4 Remove tissue
sam-ED119155142-Ch5and7 [] [5, 7]
    11240 #5 Mounting human 2 | 13993 #5 GP El. Stim. Ch. 5, 10Hz, 10sec, 20V | 14203 #5 j1 El. Stim. Ch. 5, 10Hz, 10sec, 20V | 14268 #5 j2 max | 16066 #5 j3 20mmHg serosal pressure | 16458 #5 leaking- remove tissue | 16568 #7 Mounting from Ch 5 | 18554 #7 z1 20mmHg mucosal pressure | 18699 #7 z2 max | 20618 #7 z3 20mmHg serosal pressure | 20712 #7 z4 max | 22142 #7 z5 20mmHg mucosal pressure | 22277 #7 z6 max | 23812 #7 TTX 1µM serosal administration | 25666 #7 z7 20mmHg mucosal pressure | 25782 #7 z8 max | 27240 #7 z9 20mmHg serosal pressure | 27326 #7 z10 max
sam-ED11
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/67797766-fc87-45d8-af88-fcfefa139b14/tool-results/bk5y2mhpu.txt; sed -n 14,26p $F | cut -c1-9000; v/bin/python - <<'E'
from c2 import *
import re
def fr(f):
    f=f.lower(); f=re.sub(r'^sam-(sigma_)?','',f)
    for k,rx in dict(ascending=r'asc|col.*_as\b|_as\.|_as_|colon_as',transverse='trans?|colontra',descending='des',sigma='sigma',rectum='re[ck]t').items():
        if re.search(rx,f): return k
    return None
loc=samples.set_index('sample id')['sample anatomical location'].map(u.region)
bad=[(r['sample'],loc[r['sample']],r['path'].split('/')[-1]) for r in recs if fr(r['path'].split('/')[-1]) not in (loc[r['sample']],)]
print(len(bad)); [print(b) for b in bad]
m=samples.merge(subs,left_on='subject id',right_on='subject id',suffixes=('','_s'))
print(m.columns.tolist())
d=pd.to_datetime(m['date of derivation'],errors='coerce'); d2=pd.to_datetime(m['Experimental date'],errors='coerce'); print('date mismatch',(d!=d2).sum()); print(m[d!=d2][['sample id','date of derivation','Experimental date']].drop_duplicates().head(20).to_string())
import re
fd={r['sample']:re.search(r'(20\d\d)_(\d\d)_(\d\d)',r['path'].split('/')[-1]) for r in recs}
print('file date vs',[ (s,'-'.join(v.groups()),str(x)[:10]) for s,x in zip(m['sample id'],m['date of derivation']) if (v:=fd[s]) and '-'.join(v.groups())!=str(x)[:10]][:20])
age=m['age'].astype(str).str.extract(r'(\d+)')[0].astype(float); print('age vs YOB', (d2.dt.year-m['YOB_s'].astype(float)-age).describe())
g=m.groupby('subject id')['sample anatomical location'].nunique(); print('multi-region subjects',g[g>1])
print(subs.duplicated(subset=['age','sex','YOB','Experimental date','Body weight (kg)'],keep=False).sum())
E
```

```
count       mean       std        min       25%        50%        75%        max
side                                                                                     
mucosal  215.0  20.916884  2.624894   5.730000  19.95750  21.059999  22.282500  25.830000
serosal  918.0  21.633949  2.525935 -21.924999  20.42625  21.607499  23.199999  26.299999
dup events Series([], )
same rec+ch [('2020_07_29_ED120489224_Sigma', (5,)), ('2020_07_27_FS86016851_Colondesd', (2,)), ('2020_07_27_FS86016851_Colondesd', (3,)), ('2020_07_27_FS86016851_Colondesd', (7,))]
aligned dup [[('sam-ED119155142-Ch5and7', 7), ('sam-ED120489224-Ch5-02', 5), ('sam-FS85020149-Ch4and6', 6), ('sam-MD1024-Ch3and7', 7), ('sam-MD1079-Ch5and7', 7)]]
[('sam-FS86032994-Ch1', 'sam-FS86032994_ch1-2020_10_29_ED120625268__Casc_FS.xlsx'), ('sam-FS86032994-Ch2', 'sam-FS86032994_ch2-2020_10_29_ED120625268__Casc_FS.xlsx'), ('sam-FS86032994-Ch4', 'sam-FS86032994_ch4-2020_10_29_ED120625268__Casc_FS.xlsx'), ('sam-FS86032994-Ch6', 'sam-FS86032994_ch6-2020_10_29_ED120625268__Casc_FS.xlsx'), ('sam-FS86014936-Ch2', 'sam-Fs86014936_ch2-2020_05_14_Fs86014936_Colondesc.xlsx'), ('sam-FS86014936-Ch3', 'sam-Fs86014936_ch3-2020_05_14_Fs86014936_Colondesc.xlsx'), ('sam-FS86014936-Ch4', 'sam-Fs86014936_ch4-2020_05_14_Fs86014936_Colondesc.xlsx'), ('sam-FS86014936-Ch6', 'sam-Fs86014936_ch6-2020_05_14_Fs86014936_Colondesc.xlsx'), ('sam-FS86014936-Ch7', 'sam-Fs86014936_ch7-2020_05_14_Fs86014936_Colondesc.xlsx'), ('sam-MD1038-Ch2', 'sam-MD1038_ch2.xlsm'), ('sam-MD1064-Ch7', 'sam-MD1064_ch7-2020_02_20_ED120269437_Sigma_MD.xlsx'), ('sam-MD1040-Ch2-02', 'sam-Md1040_02_ch2-2019_05_07__02_Md1040_colonasc.xlsx'), ('sam-MD1040-Ch1', 'sam-Md1040_ch1-2019_05_07_Md1040_colonasc.xlsx'), ('sam-MD1040-Ch1-02', 'sam-Md1040_ch1_02-2019_05_07__02_Md1040_colonasc.xlsx'), ('sam-MD1040-Ch2', 'sam-Md1040_ch2-2019_05_07_Md1040_colonasc.xlsx'), ('sam-MD1040-Ch3', 'sam-Md1040_ch3-2019_05_07_Md1040_colonasc.xlsx'), ('sam-MD1040-Ch3-02', 'sam-Md1040_ch3_02-201
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
from c2 import *
for s in ['sub-ED120625268','sub-FS86032994','sub-MD1064','sub-ED120269437','sub-MD1040','sub-FS85016833']:
    print(subs[subs['subject id']==s][['subject id','age','sex','Primary Condition that led to surgery','Experimental date']].to_string(header=False)); print(samples[samples['subject id']==s][['sample id','sample anatomical location','pathology']].to_string(header=False))
rr={r['sample']:r for r in recs}
for s in rr:
    if any(k in s for k in ('ED120625268','FS86032994')):
        r=rr[s]; print(s,r['seconds'],' | '.join(f"{a/10:.0f} #{b} {e}" for a,b,c,d,e in u.parse(r) if c not in('end','corr','max') and e!='-')[:700])
for a,b in [('sam-ED120489224-Ch5','sam-ED120489224-Ch5-02')]+[(f'sam-FS86016851-Ch{k}',f'sam-FS86016851-Ch{k}-02') for k in (2,3,7)]:
    A,B=rr.get(a),rr.get(b)
    if A and B:
        x,y=[next(iter(q['isc'].values())) for q in (A,B)]; n=min(len(x),len(y)); print(a,len(x),len(y),'equal nonzero s',int(((x[:n]==y[:n])&(x[:n]!=0)).sum()), A['comments'][-1],B['comments'][0])
    else: print(a,b,A is None,B is None,[s for s in rr if a[:15] in s])
# channel swap check: same recording neighbours equal? correlate traces within recording
import itertools
g=collections.defaultdict(list)
for r in recs: g[np.round(np.nan_to_num(r['pressure'][2000:4000]),2).tobytes()].append(r)
hi=[]
for rs in g.values():
    for a,b in itertools.combinations(rs,2):
        x,y=[np.nan_to_num(next(iter(q['isc'].values()))) for q in (a,b)]; n=min(len(x),len(y)); 
        c=np.corrcoef(np.diff(x[:n:5]),np.diff(y[:n:5]))[0,1]; e=np.mean((x[:n]==y[:n])&(x[:n]!=0)); hi.append((round(float(e),3),round(float(c),2),a['sample'],b['sample']))
print(sorted(hi,reverse=True)[:8]); print(sorted(hi,key=lambda t:-t[1])[:8])
E
```

```
25  sub-ED120625268  65 years  male  Colon CA 2020-10-29
425  sam-ED120625268-Ch5  Colon ascendens  Colon CA
426  sam-ED120625268-Ch7  Colon ascendens  Colon CA
60  sub-FS86032994  61 years  male  Sigma volvulus 2020-10-29
421  sam-FS86032994-Ch1  Sigma  Sigmavolvulus
422  sam-FS86032994-Ch2  Sigma  Sigmavolvulus
423  sam-FS86032994-Ch4  Sigma  Sigmavolvulus
424  sam-FS86032994-Ch6  Sigma  Sigmavolvulus
83  sub-MD1064  38 years  male  Diverticulitis 2020-02-20
298  sam-MD1064-Ch6  Sigma  Diverticulitis
299  sam-MD1064-Ch7  Sigma  Diverticulitis
19  sub-ED120269437  52 years  male  Diverticulitis 2020-02-20
297  sam-ED120269437-Ch1  Sigma  Diverticulitis
74  sub-MD1040  69 years  female  Colon CA 2019-05-07
159     sam-MD1040-Ch1  Colon ascendens  Colon CA
160     sam-MD1040-Ch2  Colon ascendens  Colon CA
161     sam-MD1040-Ch3  Colon ascendens  Colon CA
162  sam-MD1040-Ch1-02  Colon ascendens  Colon CA
163  sam-MD1040-Ch2-02  Colon ascendens  Colon CA
164  sam-MD1040-Ch3-02  Colon ascendens  Colon CA
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/elfers-2023; python3 - <<'E'
s=open('ussing.py').read()
s=s.replace('''        if kind == "mount":
            if used:''','''        if kind == "mount" and len(rec["isc"]) == 1:  # with two channels, the same tissue moved to another chamber
            if used:''')
s=s.replace('''        if stimulus:
            used = True
''','''        if stimulus and not (rows and rows[-1]["t0"] == row / 10):  # one stimulus has its comment twice
            used = True
''')
s=s.replace('''    for i, (row, ch, kind, det, text) in enumerate(ev):
''','''    turned = max([row for row, _, _, _, text in ev if "turned tissue" in text.lower()], default=-1)
    for i, (row, ch, kind, det, text) in enumerate(ev):
''',1)
s=s.replace('''has_max=mx is not None, has_end''','''turned_later=row < turned, has_max=mx is not None, has_end''')
s=s.replace('''    df["region4"] =''','''    # Viability (Methods: "Only tissues exhibiting an EFS-induced increase in Isc"): the first drug-free EFS. Three
    # tissues were mounted the wrong way round and turned after it, so their EFS response has its sign reversed.
    efs = df[(df.kind == "efs") & df.naive & df.has_max].drop_duplicates("tissue").set_index("tissue")
    df["efs"] = df["tissue"].map(efs.d_a1 * np.where(efs.turned_later, -1, 1))
    df["viable"] = df["efs"] > 0
    df["region4"] =''')
open('ussing.py','w').write(s)
E
cat > prismstats.py <<'E'
"""The paper's tests (Methods, Statistical analysis: GraphPad Prism 9), written out where scipy lacks them.

Two-sided throughout, as the claims file states. Dunn's adjusted p is the z-test p times the number of comparisons,
as Prism computes it. After the repeated measures ANOVA the comparisons use the ANOVA's residual, as Prism does when
sphericity is assumed.
"""
from itertools import combinations

import numpy as np
from scipy import stats


def med(x):
    q = np.percentile(x, [25, 50, 75])
    return f"{q[1]:.1f} [{q[0]:.1f}/{q[2]:.1f}]"


def dunn_kw(groups, pairs=None):
    """Kruskal-Wallis p and Dunn's adjusted p, {(a, b): p}, for a dict of independent groups."""
    names = list(groups)
    x = np.concatenate([groups[k] for k in names])
    r = stats.rankdata(x)
    n = len(x)
    edges = np.cumsum([0] + [len(groups[k]) for k in names])
    mean = {k: r[edges[i]:edges[i + 1]].mean() for i, k in enumerate(names)}
    _, c = np.unique(x, return_counts=True)
    var = n * (n + 1) / 12 - (c**3 - c).sum() / (12 * (n - 1))
    pairs = pairs or list(combinations(names, 2))
    out = {}
    for a, b in pairs:
        z = abs(mean[a] - mean[b]) / np.sqrt(var * (1 / len(groups[a]) + 1 / len(groups[b])))
        out[a, b] = min(1.0, 2 * stats.norm.sf(z) * len(pairs))
    return stats.kruskal(*groups.values()).pvalue, out


def dunn_friedman(x, pairs):
    """Friedman p and Dunn's adjusted p for matched data x (blocks by conditions)."""
    n, k = x.shape
    s = np.apply_along_axis(stats.rankdata, 1, x).sum(0)
    out = {}
    for a, b in pairs:
        z = abs(s[a] - s[b]) / np.sqrt(n * k * (k + 1) / 6)
        out[a, b] = min(1.0, 2 * stats.norm.sf(z) * len(pairs))
    return stats.friedmanchisquare(*x.T).pvalue, out


def rm_anova(x):
    """Repeated measures ANOVA: p, Geisser-Greenhouse p, and Holm-Sidak adjusted p for all pairs."""
    n, k = x.shape
    res = x - x.mean(0) - x.mean(1, keepdims=True) + x.mean()
    df1, df2 = k - 1, (k - 1) * (n - 1)
    ms = (res**2).sum() / df2
    f = n * ((x.mean(0) - x.mean()) ** 2).sum() / df1 / ms
    s = np.cov(x.T)
    c = s - s.mean(0) - s.mean(1, keepdims=True) + s.mean()
    eps = np.trace(c) ** 2 / ((k - 1) * (c**2).sum())
    pairs = list(combinations(range(k), 2))
    raw = np.array([2 * stats.t.sf(abs(x[:, a].mean() - x[:, b].mean()) / np.sqrt(2 * ms / n), df2) for a, b in pairs])
    order, adj, run = np.argsort(raw), np.empty(len(raw)), 0.0
    for i, j in enumerate(order):
        run = max(run, 1 - (1 - raw[j]) ** (len(raw) - i))
        adj[j] = run
    return stats.f.sf(f, df1, df2), stats.f.sf(f, df1 * eps, df2 * eps), dict(zip(pairs, adj))


def paired(a, b, reading="D1"):
    """Paired t test or Wilcoxon, chosen by Shapiro-Wilk on the differences (D1) or on each condition (D2)."""
    if reading == "D1":
        normal = stats.shapiro(b - a).pvalue >= 0.05
    else:
        normal = min(stats.shapiro(a).pvalue, stats.shapiro(b).pvalue) >= 0.05
    return ("t", stats.ttest_rel(a, b).pvalue) if normal else ("W", stats.wilcoxon(a, b).pvalue)


def reductions(a, b, matched=True):
    """Per cent reduction from a to b by the readings of open E."""
    out = {"E1": 100 * (1 - np.median(b) / np.median(a)), "E3": 100 * (1 - np.mean(b) / np.mean(a))}
    if matched:
        each = 100 * (1 - b / a)
        out |= {"E2": np.median(each), "E4": np.mean(each)}
    return dict(sorted(out.items()))
E
cat > $TMPDIR/c7.py <<'E'
from c2 import *
from prismstats import *
from scipy import stats
AA=['d_a1','d_a2','d_a1corr','d_a1auto']
P=df[(df.kind=='pressure')&(df['mode']=='standard')&(df.mmHg==20)&(df.side!='')]
print('viable tissues',P.drop_duplicates('tissue').viable.sum(),'of',P.tissue.nunique())
V=P[P.viable]; N=V[V.naive]
def B(d,a,how,by='tissue'):
    d=d.dropna(subset=[a])
    if how=='B3': return d
    if how=='B1': return d.drop_duplicates('tissue')
    x=d.groupby('tissue').agg({a:'mean','region':'first','region4':'first','subject':'first'}); return x.reset_index()
R4=['ascending','transverse','descending','sigma/rectum']
print('=== times')
for side in ('serosal','mucosal'):
    n=N[N.side==side]
    for m in ('t_peak','t_peak_auto','duration'):
        for b in ('B1','B2','B3'):
            x=B(n,m,b); print(side,m,b,[f"{r[:5]} {med(x[(x.region4==r)|(x.region==r)][m])} n={((x.region4==r)|(x.region==r)).sum()}" for r in R4+['sigma']])
    n=n.assign(dr=n.duration-n.rise); x=B(n,'dr','B1'); print(side,'dur from rise',[f"{med(x[(x.region4==r)|(x.region==r)].dr)}" for r in R4+['sigma']])
print('=== fig2a')
for a in AA:
    for b in ('B1','B2','B3'):
        s,m=B(N[N.side=='serosal'],a,b),B(N[N.side=='mucosal'],a,b); o=[]
        for r in R4:
            x,y=s[s.region4==r][a],m[m.region4==r][a]; o.append(f"{r[:4]} {np.median(x):.1f}({len(x)}) v {np.median(y):.1f}({len(y)}) p={stats.mannwhitneyu(x,y,alternative='two-sided').pvalue:.2g}")
        print(a,b,' | '.join(o))
        for lab,d in (('ser',s),('both',pd.concat([s,m]))):
            g={r:d[d.region4==r][a].to_numpy() for r in R4}; 
            kw,al=dunn_kw(g); _,t3=dunn_kw(g,[('transverse',q) for q in R4 if q!='transverse'])
            print('    ',lab,'KW',f"{kw:.2g}",{k[0][:3]+k[1][:3]:round(v,3) for k,v in al.items()},'3:',{k[1][:3]:round(v,3) for k,v in t3.items()})
print('=== fig3a')
Q=df[(df.kind=='pressure')&(df['mode']=='standard')&df.viable&df.naive&(df.side=='serosal')]
print(df[(df.kind=='pressure')&df.mmHg.isin([10,60])].drop_duplicates('tissue')[['tissue','efs','viable']])
for a in AA:
    for b in ('B1','B2','B3'):
        g={p:B(Q[Q.mmHg==p],a,b)[a].to_numpy() for p in (10,20,60)}; kw,d=dunn_kw(g); print(a,b,{p:(med(v),len(v)) for p,v in g.items()},f"{kw:.2g}",{k:round(v,4) for k,v in d.items()})
        g={p:B(Q[Q.mmHg==p],a,b)[a].to_numpy() for p in (10,20,50,60)}; print('     r',[stats.pearsonr([10,20,50,60],[f(v) for v in g.values()]) for f in (np.median,np.mean)], stats.pearsonr(np.concatenate([[p]*len(v) for p,v in g.items()]),np.concatenate(list(g.values()))))
print('=== repro')
T=N[(N.side=='serosal')]
for a in AA:
    for r in R4:
        x=[g[a].to_numpy()[:3] for _,g in T[T.region4==r].dropna(subset=[a]).groupby('tissue') if len(g)>=3]
        if len(x)>2:
            x=np.array(x); p,gg,h=rm_anova(x); print(a,r,len(x),x.mean(0).round(1),f"p={p:.3f} gg={gg:.3f}",{k:round(v,3) for k,v in h.items()},'fried',round(stats.friedmanchisquare(*x.T).pvalue,3))
        else: print(a,r,len(x))
E
cp $TMPDIR/c7.py /dev/null; cd $TMPDIR; v/bin/python c7.py
```

```
viable tissues 295 of 328
=== times
serosal t_peak B1 ['ascen 108.2 [99.4/123.1] n=42', 'trans 108.8 [99.1/135.0] n=42', 'desce 101.8 [94.0/111.9] n=37', 'sigma 104.5 [93.5/124.1] n=118', 'sigma 104.5 [93.5/124.8] n=113']
serosal t_peak B2 ['ascen 108.3 [99.2/123.9] n=42', 'trans 106.2 [97.2/130.7] n=42', 'desce 101.8 [93.2/114.2] n=37', 'sigma 103.3 [93.8/125.5] n=118', 'sigma 103.0 [93.8/126.3] n=113']
serosal t_peak B3 ['ascen 110.0 [100.5/125.0] n=73', 'trans 107.0 [98.2/128.4] n=79', 'desce 99.8 [92.4/112.5] n=72', 'sigma 102.9 [92.8/121.5] n=212', 'sigma 102.9 [92.4/122.0] n=202']
serosal t_peak_auto B1 ['ascen 107.5 [98.0/123.8] n=42', 'trans 107.0 [96.0/136.0] n=43', 'desce 101.0 [94.2/114.0] n=38', 'sigma 103.5 [90.8/127.2] n=120', 'sigma 103.0 [90.0/127.0] n=115']
serosal t_peak_auto B2 ['ascen 109.5 [98.1/124.8] n=42', 'trans 105.0 [93.2/130.2] n=43', 'desce 101.0 [93.6/114.8] n=38', 'sigma 104.0 [90.2/130.0] n=120', 'sigma 104.0 [89.2/129.0] n=115']
serosal t_peak_auto B3 ['ascen 110.0 [98.0/127.0] n=73', 'trans 106.0 [95.0/128.0] n=81', 'desce 100.0 [91.2/115.8] n=74', 'sigma 102.0 [89.0/127.0] n=223', 'sigma 102.0 [88.0/127.0] n=213']
serosal duration B1 ['ascen 755.0 [557.0/892.3] n=41', 'trans 868.0 [707.0/1100.0] n=43', 'desce 600.2 [482.2/707.0] n=35', 'sigma 649.0 [489.8/915.0] n=115', 'sigma 644.2 [489.6/925.0] n=110']
serosal duration B2 ['ascen 722.0 [547.0/855.7] n=41', 'trans 812.5 [603.4/1015.2] n=43', 'desce 585.5 [462.9/708.4] n=35', 'sigma 635.6 [478.2/877.1] n=115', 'sigma 636.7 [478.1/899.1] n=110']
serosal duration B3 ['ascen 702.8 [550.1/889.0] n=70', 'trans 796.3 [644.0/991.1] n=78', 'desce 592.8 [431.4/716.0] n=68', 'sigma 596.0 [429.0/840.5] n=205', 'sigma 588.2 [429.0/854.0] n=195']
serosal dur from rise ['749.0 [523.0/874.0]', '844.0 [650.8/1094.0]', '577.2 [432.8/672.2]', '627.0 [471.8/876.5]', '623.8 [473.6/889.3]']
mucosal t_peak B1 ['ascen 135.2 [106.5/171.5] n=10', 'trans 144.0 [127.7/186.4] n=11', 'desce 139.5 [87.5/190.3] 
[... 96 more lines not kept]
```

**Agent**

The region, peak-time and duration values come out close to the paper's. Now the drug, buffer and PGE2 claims.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > c8.py <<'E'
from c2 import *
from prismstats import *
AA=['d_a1','d_a2','d_a1corr','d_a1auto']
P=df[(df.kind=='pressure')&(df['mode']=='standard')&(df.mmHg==20)&(df.side!='')]
V=P[P.viable]
print('unmarked efs excluded',sorted(set(P[P.efs.isna()].tissue)))
def cond(d,drugs,buffer='Krebs'): return d[(d.drugs==drugs)&(d.buffer==buffer)&~d.naive]
def ctrl(d,b):
    n=d[d.naive]
    return n
def c1(d,a,drugs,buffer='Krebs',b='last',strict=True):
    """same tissue"""
    d=d.dropna(subset=[a]); T=cond(d,drugs,buffer)
    if strict: T=T[T.prior_ok] if 'prior_ok' in T else T
    T=T.drop_duplicates('tissue').set_index('tissue')
    n=d[d.naive]; g=n.groupby('tissue')[a]; c={'last':g.last(),'first':g.first(),'mean':g.mean()}[b]
    j=T.index.intersection(c.index); return c[j].to_numpy(),T.loc[j,a].to_numpy(),T.loc[j]
def c2(d,a,drugs,buffer='Krebs'):
    d=d.dropna(subset=[a]); T=cond(d,drugs,buffer).drop_duplicates('tissue'); n=d[d.naive].drop_duplicates('tissue')
    x=[];y=[]
    for _,r in T.iterrows():
        o=n[(n.subject==r.subject)&(n.tissue!=r.tissue)]
        if len(o): x.append(o[a].mean());y.append(r[a])
    return np.array(x),np.array(y),None
def rep(name,x,y):
    if len(x)<4: print(name,'n',len(x),x,y);return
    R=reductions(x,y); print(f"{name} n={len(x)} {med(x)} -> {med(y)} W={stats.wilcoxon(x,y).pvalue:.3g} t={stats.ttest_rel(x,y).pvalue:.3g} D1={paired(x,y)[0]} D2={paired(x,y,'D2')[0]}",{k:round(float(v),1) for k,v in R.items()})
S=V[V.side=='serosal'];M=V[V.side=='mucosal']
R4=['ascending','transverse','descending','sigma/rectum']
def run(lab,d,drugs,buffer='Krebs',aa=AA):
    for a in aa:
        for b in ('last','first','mean'): rep(f"{lab} {a} C1 {b}",*c1(d,a,drugs,buffer,b)[:2])
        rep(f"{lab} {a} C2",*c2(d,a,drugs,buffer)[:2])
run('Cl',S,'','Cl-free'); run('ClHCO3',S,'','Cl/HCO3-free')
for r in R4: run('TTX '+r[:5],S[S.region4==r],'TTX')
run('Pmuc TTX',M,'TTX')
for r in R4: run('PmucTTX '+r[:5],M[M.region4==r],'TTX',aa=['d_a1'])
for d in ('conotoxin:500nm',): run('ctx',S,d)
run('neo',S,'neostigmine:1µm')
def trip(lab,d,m1,m2):
    for a in AA:
        for b in ('last','first','mean'):
            x,y,t=c1(d,a,m1,b=b); z=cond(d,m2).dropna(subset=[a]).drop_duplicates('tissue').set_index('tissue')[a]
            k=[i for i,q in enumerate(t.index) if q in z.index]; X=np.c_[x[k],y[k],z[t.index[k]].to_numpy()]
            f,d3=dunn_friedman(X,[(0,1),(0,2),(1,2)]); _,d2=dunn_friedman(X,[(0,1),(1,2)])
            print(lab,a,b,len(X),[med(q) for q in X.T],f"F={f:.3g}",{k:round(float(v),4) for k,v in d3.items()},'2:',{k:round(float(v),4) for k,v in d2.items()},'red1',{k:round(float(v),1) for k,v in reductions(X[:,0],X[:,1]).items()},'red2a',{k:round(float(v),1) for k,v in reductions(X[:,1],X[:,2]).items()},'tot',{k:round(float(v),1) for k,v in reductions(X[:,0],X[:,2]).items()})
trip('piro',S,'piroxicam','TTX+piroxicam'); trip('neo',S,'neostigmine:1µm','TTX+neostigmine:1µm')
trip('neoALLefs',P[P.side=='serosal'],'neostigmine:1µm','TTX+neostigmine:1µm')
G=df[(df.kind=='PGE2')]; 
for a in ('d_a1','d_a1auto','d_a1corr'):
    x=G[G.drugs==''].set_index('subject')[a]; y=G[G.drugs=='TTX'].set_index('subject')[a]; rep('PGE2 '+a,x.to_numpy(),y[x.index].to_numpy())
print(G[['tissue','efs','viable']].to_string())
E
v/bin/python c8.py
```

```
<persisted-output>
Output too large (35.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/67797766-fc87-45d8-af88-fcfefa139b14/tool-results/b4u9bqdc8.txt

Preview (first 2KB):
unmarked efs excluded ['sam-ED119053790-Ch1/0', 'sam-ED119053790-Ch2/0', 'sam-ED119053790-Ch3/0', 'sam-ED119053790-Ch6/0', 'sam-ED119053790-Ch7/0', 'sam-ED119540321-Ch2/0', 'sam-ED120625268-Ch5/0', 'sam-ED120625268-Ch7/0', 'sam-MD1053-Ch1/0', 'sam-MD1053-Ch2/0', 'sam-MD1053-Ch3/0', 'sam-MD1058-Ch5/0', 'sam-MD1084-Ch6/0']
Cl d_a1 C1 last n=18 24.3 [17.0/30.9] -> 7.4 [3.4/12.2] W=1.53e-05 t=4.63e-05 D1=t D2=W {'E1': 69.5, 'E2': 71.3, 'E3': 68.7, 'E4': 65.6}
Cl d_a1 C1 first n=18 24.3 [17.0/30.9] -> 7.4 [3.4/12.2] W=1.53e-05 t=4.63e-05 D1=t D2=W {'E1': 69.5, 'E2': 71.3, 'E3': 68.7, 'E4': 65.6}
Cl d_a1 C1 mean n=18 24.3 [17.0/30.9] -> 7.4 [3.4/12.2] W=1.53e-05 t=4.63e-05 D1=t D2=W {'E1': 69.5, 'E2': 71.3, 'E3': 68.7, 'E4': 65.6}
Cl d_a1 C2 n=19 21.3 [17.6/28.7] -> 6.7 [3.3/12.1] W=1.91e-05 t=2.08e-05 D1=t D2=W {'E1': 68.5, 'E2': 67.5, 'E3': 65.3, 'E4': 61.4}
Cl d_a2 C1 last n=20 7.7 [4.5/17.7] -> 3.0 [1.0/5.4] W=0.000395 t=0.00115 D1=t D2=t {'E1': 61.3, 'E2': 70.1, 'E3': 68.6, 'E4': 81.2}
Cl d_a2 C1 first n=20 7.7 [4.5/17.7] -> 3.0 [1.0/5.4] W=0.000395 t=0.00115 D1=t D2=t {'E1': 61.3, 'E2': 70.1, 'E3': 68.6, 'E4': 81.2}
Cl d_a2 C1 mean n=20 7.7 [4.5/17.7] -> 3.0 [1.0/5.4] W=0.000395 t=0.00115 D1=t D2=t {'E1': 61.3, 'E2': 70.1, 'E3': 68.6, 'E4': 81.2}
Cl d_a2 C2 n=20 11.5 [5.6/15.1] -> 3.0 [1.0/5.4] W=0.00021 t=0.000517 D1=t D2=W {'E1': 74.0, 'E2': 71.7, 'E3': 69.2, 'E4': 64.1}
Cl d_a1corr C1 last n=17 23.1 [15.6/31.4] -> 8.2 [3.2/12.3] W=1.53e-05 t=0.000101 D1=W D2=W {'E1': 64.4, 'E2': 70.2, 'E3': 70.5, 'E4': 66.7}
Cl d_a1corr C1 first n=17 23.1 [15.6/31.4] -> 8.2 [3.2/12.3] W=1.53e-05 t=0.000101 D1=W D2=W {'E1': 64.4, 'E2': 70.2, 'E3': 70.5, 'E4': 66.7}
Cl d_a1corr C1 mean n=17 23.1 [15.6/31.4] -> 8.2 [3.2/12.3] W=1.53e-05 t=0.000101 D1=W 
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/67797766-fc87-45d8-af88-fcfefa139b14/tool-results/b4u9bqdc8.txt; grep -v -e 'd_a1auto' $F | grep -v ' first ' | sed -n 8,200p | cut -c1-420; v/bin/python - <<'E'
from c2 import *
e=df[(df.kind=='efs')&df.naive]
for t in ['sam-ED119053790-Ch1/0','sam-ED119053790-Ch2/0','sam-MD1053-Ch1/0','sam-MD1053-Ch2/0','sam-MD1058-Ch5/0','sam-MD1053-Ch3/0','sam-ED119053790-Ch6/0']:
    r=next(q for q in recs if q['sample']==t.split('/')[0]); x=e[e.tissue==t].iloc[0]; i=next(iter(r['isc'].values())); k=int(x.t0); print(t,x.t0,np.round(i[k-10:k+130:10]-i[k-10:k].mean(),1))
E
```

```
Cl d_a1corr C1 last n=17 23.1 [15.6/31.4] -> 8.2 [3.2/12.3] W=1.53e-05 t=0.000101 D1=W D2=W {'E1': 64.4, 'E2': 70.2, 'E3': 70.5, 'E4': 66.7}
Cl d_a1corr C1 mean n=17 23.1 [15.6/31.4] -> 8.2 [3.2/12.3] W=1.53e-05 t=0.000101 D1=W D2=W {'E1': 64.4, 'E2': 70.2, 'E3': 70.5, 'E4': 66.7}
Cl d_a1corr C2 n=17 21.1 [18.3/29.5] -> 5.8 [3.1/9.6] W=1.53e-05 t=1.23e-05 D1=t D2=W {'E1': 72.5, 'E2': 75.2, 'E3': 70.7, 'E4': 67.5}
ClHCO3 d_a1 C1 last n=20 26.2 [15.3/33.0] -> 0.1 [-0.4/0.7] W=1.91e-06 t=3.2e-07 D1=t D2=W {'E1': 99.5, 'E2': 99.7, 'E3': 99.0, 'E4': 102.2}
ClHCO3 d_a1 C1 mean n=20 26.2 [15.3/33.0] -> 0.1 [-0.4/0.7] W=1.91e-06 t=3.2e-07 D1=t D2=W {'E1': 99.5, 'E2': 99.7, 'E3': 99.0, 'E4': 102.2}
ClHCO3 d_a1 C2 n=19 26.0 [18.6/42.7] -> 0.2 [-0.4/1.0] W=3.81e-06 t=1.96e-07 D1=t D2=W {'E1': 99.4, 'E2': 99.7, 'E3': 99.1, 'E4': 100.2}
ClHCO3 d_a2 C1 last n=20 11.8 [3.5/17.3] -> 0.0 [-0.6/0.9] W=1.91e-06 t=6.81e-07 D1=t D2=W {'E1': 99.9, 'E2': 99.1, 'E3': 105.1, 'E4': -137.0}
ClHCO3 d_a2 C1 mean n=20 11.8 [3.5/17.3] -> 0.0 [-0.6/0.9] W=1.91e-06 t=6.81e-07 D1=t D2=W {'E1': 99.9, 'E2': 99.1, 'E3': 105.1, 'E4': -137.0}
ClHCO3 d_a2 C2 n=19 10.7 [6.1/17.9] -> -0.0 [-0.6/0.9] W=3.81e-06 t=1.37e-05 D1=W D2=W {'E1': 100.4, 'E2': 100.3, 'E3': 104.7, 'E4': 113.5}
ClHCO3 d_a1corr C1 last n=20 26.4 [14.9/33.4] -> 0.2 [-0.1/0.8] W=1.91e-06 t=3.12e-07 D1=t D2=W {'E1': 99.1, 'E2': 98.9, 'E3': 98.1, 'E4': 100.7}
ClHCO3 d_a1corr C1 mean n=20 26.4 [14.9/33.4] -> 0.2 [-0.1/0.8] W=1.91e-06 t=3.12e-07 D1=t D2=W {'E1': 99.1, 'E2': 98.9, 'E3': 98.1, 'E4': 100.7}
ClHCO3 d_a1corr C2 n=19 26.1 [18.7/43.0] -> 0.2 [-0.1/1.1] W=3.81e-06 t=1.92e-07 D1=W D2=t {'E1': 99.1, 'E2': 99.1, 'E3': 98.3, 'E4': 99.2}
TTX ascen d_a1 C1 last n=12 18.9 [13.4/30.8] -> 14.5 [10.0/22.5] W=0.00684 t=0.0269 D1=W D2=t {'E1': 23.3, 'E2': 15.9, 'E3': 22.4, 'E4': 20.2}
TTX ascen d_a1 C1 mean n=12 20.5 [13.8/30.4] -> 14.5 [10.0/22.5] W=0.000977 t=0.0279 D1=W D2=t {'E1': 29.5, 'E2': 17.3, 'E3': 28.7, 'E4': 24.3}
TTX ascen d_a1 C2 n
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/elfers-2023; python3 - <<'E'
s=open('ussing.py').read()
s=s.replace('''    since_change = None
''','''    history = []
''').replace("naive=naive, since_change=since_change,","naive=naive, history=\">\".join(history),")
s=s.replace('''            active, naive, since_change = active + [label], False, label
''','''            active, naive = active + [label], False
            history = history + [label]
''')
s=s.replace('''                naive = False
            buffer, active, since_change = det["buffer"], [], det["buffer"]
''','''                naive = False
                history = history + [det["buffer"]]
            buffer, active = det["buffer"], []
''')
s=s.replace('''            active, since_change = [], "washout"
''','''            active, history = [], history + ["washout"]
''')
s=s.replace('''            active, buffer, naive = [], "Krebs", True
        stim''','''            active, buffer, naive, history = [], "Krebs", True, []
        stim''')
a=s.index('    # Viability'); b=s.index('    df["region4"] =')
s=s[:a]+'''    # Viability (Methods: "Only tissues exhibiting an EFS-induced increase in Isc"): the first drug-free EFS. Its
    # amplitude is at the depositors' "max" mark; where the mark is missing, Isc must leave the baseline (`rise`).
    # Three tissues were mounted the wrong way round and turned after it, so their response has its sign reversed.
    efs = df[(df.kind == "efs") & df.naive].copy()
    efs["amp"] = np.where(efs.has_max, efs.d_a1 * np.where(efs.turned_later, -1, 1),
                          np.where(efs.rise.notna(), efs.d_a1auto, 0.0))
    efs = efs.sort_values("has_max", ascending=False, kind="stable").drop_duplicates("tissue").set_index("tissue")
    df["efs"] = df["tissue"].map(efs.amp)
    df["viable"] = df["efs"] > 0
'''+s[b:]
open('ussing.py','w').write(s)
E
grep -n "since_change" ussing.py; cd $TMPDIR
sed -i "s/def cond(d,drugs,buffer='Krebs'): .*/def cond(d,drugs,buffer='Krebs'):\n    h=buffer if buffer!='Krebs' else '>'.join(sorted(drugs.split('+'),key=lambda z:z=='TTX'))\n    return d[(d.history==h)]/" c8.py
cat > c9.py <<'E'
from c2 import *
P=df[(df.kind=='pressure')&(df['mode']=='standard')&(df.mmHg==20)&(df.side!='')]
f=P.drop_duplicates('tissue'); print('viable',f.viable.sum(),'nonviable',(f.efs<=0).sum(),'no efs',f.efs.isna().sum(), sorted(f[f.efs.isna()].tissue))
print(P.groupby(['history','side']).tissue.nunique().to_string())
g=P[P.naive].groupby('tissue').t0.apply(lambda x: np.diff(x)/60); print('interval min',np.percentile(np.concatenate(g.values),[0,25,50,75,100]))
E
v/bin/python c9.py; v/bin/python c7.py > o7.txt; v/bin/python c8.py > o8.txt; grep -v -e d_a1auto o7.txt | grep -e '^d_a1 ' -e '^ser' -e '^muc' -e '    ' | grep -v auto | cut -c1-420 | head -60; echo; grep -E '^(Cl|ClHCO3|TTX|Pmuc TTX|ctx|neo|piro)[^:]* ?(d_a1|d_a1corr) ' o8.txt | grep -v first
```

```
viable 306 nonviable 22 no efs 0 []
history                                          side   
                                                 mucosal     68
                                                 serosal    270
Cl-free                                          serosal     21
Cl-free>Krebs                                    serosal     19
Cl-free>Krebs>conotoxin:500nm                    serosal      1
Cl/HCO3-free                                     serosal     22
Cl/HCO3-free>Krebs                               serosal     21
Cl/HCO3-free>Krebs>Krebs                         serosal      1
Cl/HCO3-free>Krebs>conotoxin:400nm               serosal      1
PGD2                                             serosal      1
PGE2                                             serosal      2
TTX                                              mucosal     34
                                                 serosal     70
TTX>PGD2                                         serosal      1
TTX>PGE2                                         serosal      1
TTX>TTX                                          mucosal      1
                                                 serosal      1
TTX>tropisetron                                  mucosal      1
[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/=== repro/,$p' o7.txt; grep -E '^(TTX|Pmuc TTX|piro|PGE2)[^:]* ?d_a2 ' o8.txt | grep -v first | cut -c1-260; grep PGE2 o8.txt | head -3; cat >> c8.py <<'E'
E
cat > c10.py <<'E'
from c2 import *
P=df[(df.kind=='pressure')]
for t in P[P.history=='conotoxin:500nm'].tissue.unique():
    x=P[(P.tissue==t)]; print(t,x.region.iloc[0],x.viable.iloc[0],[(h or 'naive',s[:3],m,round(float(a),1),round(float(c),1),round(float(v),1)) for h,s,m,a,c,v in zip(x.history,x.side,x['mode'],x.d_a1,x.d_a1corr,x.d_a2)])
N=P[P.naive&(P['mode']=='standard')&(P.mmHg==20)&(P.side=='serosal')&P.viable]
c=N.groupby('tissue').size(); print('naive distensions per tissue',c.value_counts().to_dict())
for t in c[c>=3].index[:40]:
    x=N[N.tissue==t]; print(t,x.region4.iloc[0],x.t0.tolist(),x.d_a1.round(1).tolist(),x.d_a1auto.round(1).tolist())
# low naive response -> possible filter tissues?
low=N.drop_duplicates('tissue'); print('naive first resp <1.5',low[low.d_a1auto<2][['tissue','d_a1','d_a1auto','efs']].to_string())
E
v/bin/python c10.py
```

```
=== repro
d_a1 ascending 7 [30.1 23.8 24.5] p=0.149 gg=0.182 {(0, 1): np.float64(0.216), (0, 2): np.float64(0.216), (1, 2): np.float64(0.841)} fried 0.066
d_a1 transverse 4 [48.5 44.4 50.2] p=0.161 gg=0.191 {(0, 1): np.float64(0.313), (0, 2): np.float64(0.558), (1, 2): np.float64(0.202)} fried 0.174
d_a1 descending 9 [14.2  9.4 15.5] p=0.071 gg=0.107 {(0, 1): np.float64(0.15), (0, 2): np.float64(0.637), (1, 2): np.float64(0.09)} fried 0.032
d_a1 sigma/rectum 14 [23.  20.8 20.8] p=0.094 gg=0.105 {(0, 1): np.float64(0.158), (0, 2): np.float64(0.158), (1, 2): np.float64(0.95)} fried 0.032
d_a2 ascending 7 [14.4  9.5 10.1] p=0.149 gg=0.180 {(0, 1): np.float64(0.213), (0, 2): np.float64(0.214), (1, 2): np.float64(0.823)} fried 0.156
d_a2 transverse 4 [30.9 32.  36.3] p=0.005 gg=0.006 {(0, 1): np.float64(0.328), (0, 2): np.float64(0.006), (1, 2): np.float64(0.012)} fried 0.05
d_a2 descending 9 [6.  2.  1.4] p=0.033 gg=0.065 {(0, 1): np.float64(0.062), (0, 2): np.float64(0.05), (1, 2): np.float64(0.763)} fried 0.016
d_a2 sigma/rectum 19 [7.2 5.4 4.1] p=0.015 gg=0.026 {(0, 1): np.float64(0.167), (0, 2): np.float64(0.013), (1, 2): np.float64(0.203)} fried 0.008
d_a1corr ascending 4 [40.7 32.  32.6] p=0.314 gg=0.320 {(0, 1): np.float64(0.453), (0, 2): np.float64(0.453), (1, 2): np.float64(0.916)} fried 0.174
d_a1corr transverse 4 [48.3 43.7 48.7] p=0.211 gg=0.238 {(0, 1): np.float64(0.316), (0, 2): np.float64(0.885), (1, 2): np.float64(0.316)} fried 0.174
d_a1corr descending 9 [14.2  9.3 15.5] p=0.074 gg=0.109 {(0, 1): np.float64(0.156), (0, 2): np.float64(0.625), (1, 2): np.float64(0.091)} fried 0.032
d_a1corr sigma/rectum 12 [22.3 20.2 19.8] p=0.148 gg=0.155 {(0, 1): np.float64(0.233), (0, 2): np.float64(0.197), (1, 2): np.float64(0.766)} fried 0.013
d_a1auto ascending 7 [30.2 23.9 24.6] p=0.151 gg=0.183 {(0, 1): np.float64(0.217), (0, 2): np.float64(0.217), (1, 2): np.float64(0.835)} fried 0.066
d_a1auto transverse 4 [48.6 45.6 50.2] p=0.262 gg=0.279 {(0, 1): np.float64(0.
[... 87 more lines not kept]
```

**Agent**

I have results for every claim, so I'm ready to write the notebook. The dataviz skill applies to its figures, so I'm loading that first, along with a look at what the entry checker enforces.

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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/a8c4005899f1714d75e0b1436293a9bd/dataviz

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
date -u; grep -nE "problem|error|fail|raise|re\.(search|compile|match)" tools/entry.py | head -120; ls schemas; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s)[:9000])"; python3 - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'],nb['nbformat'],nb['nbformat_minor'])
for c in nb['cells'][:6]+nb['cells'][-2:]: print('---',c['cell_type'],c.get('metadata'),c.get('id'));print(''.join(c['source'])[:1500])
E
```

```
Sat Dec 26 21:08:36 UTC 2026
29:that takes longer than --max-minutes fails, even if it ran without error.
69:RUN_VERSION = 1                           # raise when `run` changes in a way that changes what a run produces
73:EMBEDDED_IMAGE = re.compile(r"data:image/|iVBORw0KGgo|/9j/4AAQ")
74:READS_A_FIGURE = re.compile(r"""(imread|Image\.open|IPython\.display\.Image|display\.Image)\s*\(""")
75:LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
76:LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)
81:        self.errors: list[str] = []
83:    def error(self, where, message: str) -> None:
84:        self.errors.append(f"{where}: {message}")
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
144:                 for err in sorted(schema(schema_name).iter_errors(_plain(data)), key=lambda e: list(e.path)))
149:    data, problem = _parsed(path.read_text())
150:    if problem:
151:        report.error(path.relative_to(ROOT), problem)
159:    for message in _schema_errors(path.read_text(), schema_name):
160:        report.error(path.relative_to(ROOT), message)
189:        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")
194:        report.error(rel / name, "notebook is not listed in entry.yaml")
196:        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
[... 228 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/bundled-skills/2.1.354/a8c4005899f1714d75e0b1436293a9bd/dataviz/references; grep -nE "#[0-9a-fA-F]{6}" palette.md | head -40
```

```
18:  --surface-1:      #ffffff;   /* chart surface */
19:  --text-primary:   #191919;
20:  --text-secondary: #666666;
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
28:    --text-primary:   #efefef;
29:    --text-secondary: #9c9c9c;
30:    --series-1:       #338ced;
35:  --surface-1:      #191919;
36:  --text-primary:   #efefef;
37:  --text-secondary: #9c9c9c;
38:  --series-1:       #338ced;
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
59:| 6 | green | `#008a17` | `#0aac23` |
60:| 7 | violet | `#6a4ce2` | `#9887ef` |
61:| 8 | red | `#ec4647` | `#eb6263` |
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for q in "porcine colon secretion" "ussing chamber" "Schemann" "pig colon distension"; do curl -s "https://api.pennsieve.io/discover/search/datasets?limit=25&query=$(echo $q|sed 's/ /%20/g')" | python3 -c "
import json,sys
d=json.load(sys.stdin);print('##',d.get('totalCount'))
for x in d.get('datasets',[]):print(x['id'],x['name'][:110],[c['lastName'] for c in x['contributors']][:4])"; done
curl -sL "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0282732" | python3 -c "
import sys,re
t=re.sub(r'<[^>]+>',' ',sys.stdin.read());i=t.find('Data Availability');print(len(t),re.sub(r'\s+',' ',t[i:i+700]))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat >> entries/elfers-2023/ussing.py <<'E'


# --- which distensions are compared ---------------------------------------------------------------------
# Letters are the claims file's open details. B: which distension stands for a tissue. C: how a drug and its
# control are paired. Results rest on tissues whose first treatment is the one named (`history`).

AMPLITUDES = {"A1": "d_a1", "A2": "d_a2", "A1 drift-corrected": "d_a1corr", "A1 without marks": "d_a1auto"}


def per_tissue(d, column, how="B1"):
    """Open B: a tissue's first distension with a value (B1), the mean of its distensions (B2), or all (B3)."""
    d = d.dropna(subset=[column])
    if how == "B3":
        return d
    if how == "B1":
        return d.drop_duplicates("tissue")
    return d.groupby("tissue", sort=False).agg(
        {column: "mean", "region": "first", "region4": "first", "subject": "first"}).reset_index()


def same_tissue(d, column, history, control="last"):
    """Open C1: each tissue's first distension in `history` and its drug-free control (the last one before)."""
    d = d.dropna(subset=[column])
    treated = d[d.history == history].drop_duplicates("tissue").set_index("tissue")
    drug_free = d[d.naive].groupby("tissue")[column].agg(control)
    both = treated.index.intersection(drug_free.index)
    return pd.DataFrame({"control": drug_free[both], "treated": treated.loc[both, column],
                         "subject": treated.loc[both, "subject"], "region4": treated.loc[both, "region4"]})


def other_tissue(d, column, history):
    """Open C2: the control is the mean first drug-free response of the patient's other tissues."""
    d = d.dropna(subset=[column])
    treated = d[d.history == history].drop_duplicates("tissue")
    first = d[d.naive].drop_duplicates("tissue")
    rows = {}
    for r in treated.itertuples():
        c = first[(first.subject == r.subject) & (first.tissue != r.tissue)][column]
        if len(c):
            rows[r.tissue] = dict(control=c.mean(), treated=getattr(r, column), subject=r.subject, region4=r.region4)
    return pd.DataFrame.from_dict(rows, orient="index", columns=["control", "treated", "subject", "region4"])


def three_conditions(d, column, first, second, pairing="C1", control="last"):
    """Control, first treatment, and second treatment, for the tissues that have all three."""
    x = same_tissue(d, column, first, control) if pairing == "C1" else other_tissue(d, column, first)
    z = d[d.history == second].dropna(subset=[column]).drop_duplicates("tissue").set_index("tissue")[column]
    both = x.index.intersection(z.index)
    return x.loc[both].assign(second=z[both])
E
cat > entries/elfers-2023/requirements.in <<'E'
aiohttp
fsspec
matplotlib
numpy
pandas
python-calamine
requests
scipy
E
cat > entries/elfers-2023/entry.yaml <<'E'
schema_version: 1
name: elfers-2023
type: reproduction
title: Distension evoked secretion in human colon (Elfers et al. 2023)
description: Tests the human findings of Elfers et al. (2023) on SPARC dataset 330, which holds Ussing
  chamber recordings of 433 mucosa/submucosa samples from 95 patients. It measures the short circuit
  current response to serosal and mucosal pressure by region, its time course, its repeatability, and
  the effect of chloride- and bicarbonate-free buffers, TTX, piroxicam, PGE2, omega-conotoxin and
  neostigmine. The porcine recordings, the distension volumes and the filter experiments of the paper
  are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_elfers_2023.ipynb
  title: Reproducing Elfers et al. (2023) from SPARC dataset 330
  runtime_minutes: 4
helpers:
- ussing.py
- prismstats.py
related:
- id: sparc:330/1
  relation: uses_data
- id: doi:10.1371/journal.pone.0282732
  relation: reproduces
E
python tools/entry.py lock entries/elfers-2023 2>&1 | tail -3
```

```
wrote elfers-2023/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build.py <<'PYEOF'
import json,sys,os
OUT='entries/elfers-2023/reproduce_elfers_2023.ipynb'
cells=[]
def md(s,tags=None): cells.append(('markdown',s.strip('\n'),tags))
def code(s,*tags): cells.append(('code',s.strip('\n'),list(tags)))
T=json.load(open(os.path.join(os.path.dirname(__file__),'texts.json'))) if os.path.exists(os.path.join(os.path.dirname(__file__),'texts.json')) else {}
def claim(cid,title,quote,method,src):
    md(f"## {title}\n\n`{cid}`. \"{quote}\"\n\n{method}")
    code(src,f"claim:{cid}")
    md(T.get(cid,"**Result: TODO.**"))

md(T.get('header','# header'))
code('''
import base64
import re
import time
import warnings
from collections import Counter, defaultdict

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import ussing as u
from prismstats import dunn_friedman, dunn_kw, med, paired, reductions, rm_anova

pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 500, "display.max_colwidth", 90)
warnings.filterwarnings("ignore", category=RuntimeWarning)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9, "axes.edgecolor": "#666666",
                     "axes.labelcolor": "#191919", "xtick.color": "#666666", "ytick.color": "#666666"})
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"

if __name__ == "__main__":
    started = time.time()
    files = u.manifest()
    recs = u.load_all(files)  # every file is checked against the manifest's SHA-256
    samples = u.sheet(files["files/samples.xlsx"])
    subjects = u.sheet(files["files/subjects.xlsx"])
    df = u.table(recs, samples)
    print(f"{len(recs)} recordings of {df.subject.nunique()} patients loaded in {time.time() - started:.0f} s")
    print("SHA-256 of the sheets read:")
    for p in ("files/samples.xlsx", "files/subjects.xlsx"):
        print("  ", p, base64.b64decode(files[p]["sha256"]).hex())
''')
md('''## Data check

What was loaded, and each description used by the analysis against the values.''')
code('''
print("Samples per region (patients in brackets):")
region = samples.assign(region=samples["sample anatomical location"].map(u.region)).groupby("region")
print("  ", {k: f"{len(g)} ({g['subject id'].nunique()})" for k, g in region})
print("Labels merged into these regions:", samples["sample anatomical location"].value_counts().to_dict())
print("Patients:", subjects.sex.value_counts().to_dict(), "| species:", subjects.species.unique().tolist())
print("Paper: 540 samples of 108 patients, 60 male and 48 female")

print("\\nSampling step (s) over all files:", sorted({round(r["step"], 3) for r in recs}), "(Legend: 0.1 s)")
hours = np.array([r["seconds"] for r in recs]) / 3600
print(f"Length of the recordings: {hours.min():.1f} to {hours.max():.1f} h")

press = df[(df.kind == "pressure") & (df["mode"] == "standard") & (df.mmHg == 20) & (df.side != "")]
print("\\nPump pressure during distensions labelled 20 mmHg, 60 s (Channel 8, above its level before):")
print(press.groupby("side").p_level.describe().round(1).to_string())
print("Seconds with pressure more than 5 mmHg above that level (includes the ramps):",
      np.percentile(press.p_seconds, [5, 50, 95]).round(0).tolist())
shifted = []
for r in recs:
    for e in [e for e in u.parse(r) if e[2] == "pressure" and e[3]["mmHg"] == 20 and e[3]["mode"] == "standard"]:
        p, t = r["pressure"], e[0] // 10
        step = lambda s: np.nanmean(p[max(0, s + 10):s + 50]) - np.nanmean(p[max(0, s - 40):max(1, s - 5)])
        if t + 400 < len(p):
            shifted.append([step(t), step(t + 300)])
shifted = np.array(shifted)
print(f"Clock: the pressure step at the comment is above 10 mmHg in {np.mean(shifted[:, 0] > 10):.1%} of {len(shifted)} "
      f"distensions, and in {np.mean(shifted[:, 1] > 10):.1%} with the comments moved 5 min later")

m = press[press.has_max]
print(f"\\n'max' marks: {len(m)} of {len(press)} of these distensions. Against the maximum found without the mark: "
      f"time differs by a median {(m.t_peak - m.t_peak_auto).abs().median():.0f} s, amplitude by {(m.d_a1 - m.d_a1auto).abs().median():.2f} uA/cm2")
lead = (m.corr_lead - m.t_peak).abs()
print(f"'corr' marks lie as long before the onset as 'max' after it: median difference {lead.median():.1f} s ({lead.notna().sum()} marks)")
print("Isc before the onset, uA/cm2, 1st to 99th percentile:", np.nanpercentile(press.base, [1, 99]).round(0).tolist())

one = press.drop_duplicates("tissue")
print(f"\\nEFS viability: {one.viable.sum()} of {len(one)} tissues with a 20 mmHg distension have an EFS-induced increase; the others are left out")
print("Naive (drug-free) 20 mmHg distensions per viable tissue:",
      press[press.viable & press.naive].groupby(["tissue", "side"]).size().groupby("side").value_counts().unstack().to_dict("index"))
gap = press[press.naive].groupby("tissue").t0.diff().dropna() / 60
print("Minutes between them, quartiles:", np.percentile(gap, [25, 50, 75]).round(0).tolist(), "(paper: 30 min)")

hashes = Counter(r["trace_hash"] for r in recs)
events = df[df.has_max & df.has_end].groupby([df.t_peak.round(1), df.duration.round(1), df.d_a1.round(2)])["sample"].nunique()
print("\\nRecordings deposited twice: identical traces", sum(v > 1 for v in hashes.values()),
      "| responses with the same peak time, duration and amplitude in two files", int((events > 1).sum()))
''',"sanity")
md('''The pressure channel confirms what the comments say about the 20 mmHg distensions and puts them on the same clock. The depositors'
"max" marks agree with a maximum found without them. "Tissue" below means one mounted preparation; the paper's n counts these.

Treatments, by the order in which each tissue received them (first drug or buffer first):''')
code('''
print(press.groupby(["history", "side"]).agg(tissues=("tissue", "nunique"), patients=("subject", "nunique")).to_string())
viable = press[press.viable]
naive = viable[viable.naive]
print("\\nViable tissues by region, first drug-free distension:")
print(naive.drop_duplicates(["tissue", "side"]).groupby(["side", "region4"]).agg(tissues=("tissue", "nunique"), patients=("subject", "nunique")).to_string())
''',"sanity")

md("## Problems found in the data\n\nEach cell below shows one of them.")
code('''
print("Columns over all recordings:", dict(Counter(re.sub(r"\\d", "n", c) if c != "Channel 8" else c for r in recs for c in r["header"] if c)))
words = [t for r in recs for _, t in r["comments"]]
print("Comments:", len(words), "| naming a filter:", sum("filt" in t.lower() for t in words),
      "| naming a volume:", sum(bool(re.search(r"volum|\\d ?ml\\b", t.lower())) for t in words),
      "| naming pig or porcine:", sum(bool(re.search(r"\\bpig|porc|schwein", t.lower())) for t in words))
print("Files naming a filter:", sum("filt" in p.lower() for p in files))
p = df[df.kind == "pressure"]
print("Tissues by labelled pressure (mmHg), 60 s standard or fast pump:", p[p["mode"].isin(["standard", "fast"])].groupby("mmHg").tissue.nunique().to_dict())
print("Species:", subjects.species.unique().tolist())
''',"finding-missing-experiments")
code('''
n = subjects.sex.value_counts()
print(f"Dataset: {len(samples)} samples, {len(subjects)} patients, {n['female']} female, {n['male']} male")
print("Paper (Methods, Human tissue): 540 samples, 108 patients, 48 female, 60 male")
''',"finding-counts")
code('''
units = []
for path in ["files/primary/sub-FS85027578/sam-FS85027578-Ch2/sam-FS85027578_ch2-2019_07_16_FS85027578_Colontran.xlsx"]:
    raw = u.sheet(files[path], header=None)
    print(path)
    print(raw[raw[0].isin(["UnitName=", "ChannelTitle="])].to_string(header=False))
legend = u.sheet(files["files/primary/sub-FS85027578/sam-FS85027578-Ch2/sam-FS85027578_ch2-Legend.xlsx"], header=None)
print("Legend:", legend[legend[0].astype(str).str.startswith("Channel 1")].values.tolist())
print("Chamber area 1.08 cm2 (Methods), so the two readings differ by 8%")
''',"finding-current-unit")
code('''
odd = [(r["sample"], r["nonnumeric"] - 1, len(r["breaks"]), r["header"][:3]) for r in recs
       if r["nonnumeric"] > 1 or r["breaks"] or not r["named_pressure"] or not r["header"][0].lower().startswith("time")]
print(f"{len(odd)} of {len(recs)} files have rows of another header among the samples, a clock that restarts, or a wrong header")
print(pd.DataFrame(odd, columns=["sample", "extra rows", "clock restarts", "first header cells"]).to_string(index=False))
have = {p.split("/")[3] for p in files if p.endswith("-Legend.xlsx")}
print("Samples without a file named Legend:", sorted(set(samples["sample id"]) - have))
''',"finding-file-format")
code('''
print("Distensions labelled 20 mmHg, 60 s, whose pressure trace is below 15 mmHg:")
print(press[press.p_level < 15][["tissue", "t0", "text", "p_level"]].round(1).to_string(index=False))
bare = [(r["sample"], e[4]) for r in recs for e in u.parse(r) if e[2] == "other" and re.fullmatch(r"[a-z]\\d+", e[4].lower())]
print("Comments that hold only an event number:", len(bare), "in", len({b[0] for b in bare}), "files")
print("Pressure comments with no side:", int((df[df.kind == "pressure"].side == "").sum()))
print("20 mmHg distensions without a 'max' mark:", int((~press.has_max).sum()), "of", len(press))
''',"finding-labels")
code('''
rows = samples[["sample id", "date of derivation"]].copy()
name = {r["sample"]: re.search(r"(20\\d\\d)_(\\d\\d)_(\\d\\d)", r["path"].split("/")[-1]) for r in recs}
rows["file name"] = [pd.Timestamp("-".join(name[s].groups())) if name[s] else pd.NaT for s in rows["sample id"]]
rows["date of derivation"] = pd.to_datetime(rows["date of derivation"])
print(rows[rows["file name"].notna() & (rows["file name"] != rows["date of derivation"])].to_string(index=False))
print("Columns of samples.xlsx with no value:", [c for c in samples if samples[c].isna().all()])
''',"finding-sample-table")

md('''## How the claims are measured

- **Selection.** Viable tissues; 60 s distensions labelled 20 mmHg at the standard pump speed. Pulsed, fast, slow and suction
  distensions are left out.
- **A1**, the amplitude that decides: Isc at the depositors' "max" mark minus the mean of the 10 s before the onset. **A2**: Isc
  at 55 to 60 s in its place. Two variants of A1 are shown: with the drift correction that the dataset's Legend describes, and with a
  maximum found without the marks.
- **B1** (a tissue's first distension) counts tissues, as the paper's n does. **B2** is the mean of its distensions, **B3** counts all.
- **C1** compares a treated tissue with its own last distension before the treatment. **C2** compares it with other
  tissues of the same patient.
- The choice of A1 as deciding was made before any claim was computed. Where the drift-corrected amplitude gives another outcome, the
  outcome is marked as resting on an assumption.''')
code('''
REGIONS = ["ascending", "transverse", "descending", "sigma/rectum"]
A = u.AMPLITUDES
ser, muc = viable[viable.side == "serosal"], viable[viable.side == "mucosal"]


def times(side, column, expected, tolerance):
    """Median per region under B1 to B3, with sigma alone and sigma with rectum, against the paper."""
    d = naive[naive.side == side]
    out = []
    for how in ("B1", "B2", "B3"):
        x = u.per_tissue(d, column, how)
        for i, r in enumerate(REGIONS + ["sigma"]):
            v = x[(x.region4 == r) | (x.region == r)]
            k = min(i, 3)
            out.append(dict(reading=how, region=r, n=len(v), patients=v.subject.nunique(), median=med(v[column]), paper=expected[k],
                            tolerance=tolerance[k], within=abs(v[column].median() - expected[k]) <= tolerance[k]))
    print(pd.DataFrame(out).to_string(index=False))


def drug_table(d, history, test, tolerance=None, expected=None, regions=None):
    """Drug against control under every reading, with the reductions of open E."""
    out = []
    for name, col in A.items():
        for pairing, x in (("C1", u.same_tissue(d, col, history)), ("C1, mean control", u.same_tissue(d, col, history, "mean")),
                           ("C2", u.other_tissue(d, col, history))):
            a, b = x.control.to_numpy(), x.treated.to_numpy()
            if len(a) < 4:
                continue
            row = dict(amplitude=name, pairing=pairing, n=len(a), control=med(a), treated=med(b))
            if test == "auto":
                row |= {f"p {k}": "{0} {1:.3g}".format(*paired(a, b, k)) for k in ("D1", "D2")}
            else:
                row["p"] = (stats.ttest_rel if test == "t" else stats.wilcoxon)(a, b).pvalue
            red = reductions(a, b)
            row |= {k: round(v, 1) for k, v in red.items()}
            if expected is not None:
                row["within"] = ",".join(k for k, v in red.items() if abs(v - expected) <= tolerance)
            out.append(row)
    print(pd.DataFrame(out).to_string(index=False, float_format=lambda v: f"{v:.3g}"))


def by_patient(x, a="control", b="treated"):
    """One value per patient: how many fall, and a Wilcoxon test on patients."""
    g = x.groupby("subject")[[a, b]].mean()
    if len(g) > 4:
        print(f"By patient (A1, C1): {b} below {a} in {(g[b] < g[a]).sum()} of {len(g)}, Wilcoxon p = {stats.wilcoxon(g[a], g[b]).pvalue:.3g}")


def all_tissues(history, side="serosal", regions=REGIONS):
    x = u.same_tissue(press[(press.side == side) & press.region4.isin(regions)], "d_a1", history)
    print(f"Without the EFS selection (A1, C1): n = {len(x)}, {med(x.control)} against {med(x.treated)}, "
          f"Wilcoxon p = {stats.wilcoxon(x.control, x.treated).pvalue:.3g}")


def paired_plot(ax, x, columns, labels, title):
    v = x[columns].to_numpy()
    ax.plot(range(len(columns)), v.T, color="#9dc8f7", lw=1, zorder=1)
    ax.plot(range(len(columns)), np.median(v, 0), color=BLUE, lw=2, marker="o", ms=8, zorder=2)
    ax.axhline(0, color="#d9d9d9", lw=0.8, zorder=0)
    ax.set_xticks(range(len(columns)), labels)
    ax.set_xlim(-0.3, len(columns) - 0.7)
    ax.set_title(f"{title} (n = {len(x)})", loc="left", fontsize=9)
    ax.set_ylabel("Delta Isc (uA/cm2)")
    print(f"Plotted range, {title}: {v.min():.1f} to {v.max():.1f} uA/cm2; blue line is the median")
''')

claim('human-response-outlasts-pressure','The response goes on after the pressure is released',
 'Pressure application in the serosal or mucosal bath ... evoked a gradual increase in ISC during pressure application and kept increasing even after pressure has been released',
 'Criterion: at 20 mmHg, regions pooled, median Delta Isc (A1) above zero and median peak time later than 60 s, for each side.','''
for side in ("serosal", "mucosal"):
    for how in ("B1", "B2", "B3"):
        x = u.per_tissue(naive[(naive.side == side)], "d_a1", how)
        t = u.per_tissue(naive[(naive.side == side)], "t_peak", how).t_peak
        print(f"{side} {how}: n = {len(x)}, Delta Isc {med(x.d_a1)}, above zero in {np.mean(x.d_a1 > 0):.0%}; "
              f"peak {med(t)} s, later than 60 s in {np.mean(t > 60):.0%}")
    x = u.per_tissue(naive[naive.side == side], "t_peak")
    print("   median peak time by region (s):", x.groupby("region4").t_peak.median().round(0).to_dict(),
          "| without the marks:", u.per_tissue(naive[naive.side == side], "t_peak_auto").t_peak_auto.median())
fig, axes = plt.subplots(1, 2, figsize=(9, 3), sharey=True, constrained_layout=True)
trace = {r["sample"]: r for r in recs}
for ax, side in zip(axes, ("serosal", "mucosal")):
    x = naive[(naive.side == side) & naive.has_max].drop_duplicates("tissue")
    w = []
    for e in x.itertuples():
        i = trace[e.sample]["isc"][e.channel][int(e.t0) - 60:int(e.t0) + 600]
        if len(i) == 660:
            w.append(i - e.base)
    lo, mid, hi = np.nanpercentile(w, [25, 50, 75], axis=0)
    ax.axvspan(0, 60, color="#efefef", lw=0)
    ax.fill_between(np.arange(-60, 600), lo, hi, color="#cce3fd", lw=0)
    ax.plot(np.arange(-60, 600), mid, color=BLUE, lw=2)
    ax.set_title(f"{side.capitalize()} pressure, median and quartiles (n = {len(w)})", loc="left", fontsize=9)
    ax.set_xlabel("Time from onset (s); pressure in grey")
    print(f"Plotted, {side}: quartiles from {lo.min():.1f} to {hi.max():.1f} uA/cm2; median at 60 s {mid[118:122].mean():.1f}, largest {mid.max():.1f} at {mid.argmax() - 60} s")
axes[0].set_ylabel("Isc change (uA/cm2)")
plt.show()''')
claim('human-pser-peak-time','Peak time, serosal pressure',
 'The peak response occurred 105 [97/120] sec (n = 29), 110 [98/139] sec (n = 41), 102 [94/115] sec (n = 30) and 108 [97/126] sec (n = 93) after onset of Pser (20 mmHg) in human ascending, transverse, descending and sigmoid colon, respectively',
 'Criterion: all four medians within tolerance. The first table uses the "max" marks, the second a maximum found without them.','''
times("serosal", "t_peak", [105, 110, 102, 108], [11.5, 20.5, 10.5, 14.5])
print()
times("serosal", "t_peak_auto", [105, 110, 102, 108], [11.5, 20.5, 10.5, 14.5])''')
claim('human-pmuc-peak-time','Peak time, mucosal pressure',
 'the corresponding values for Pmuc were 143.5 [127/204] sec (n = 18), 147 [129/195] sec (n = 8), 139 [90/218] sec (n = 27) and 150 [74/185] sec (n = 27)',
 'Criterion: all four medians within tolerance.','''
times("mucosal", "t_peak", [143.5, 147, 139, 150], [38.5, 33, 64, 55.5])
print()
times("mucosal", "t_peak_auto", [143.5, 147, 139, 150], [38.5, 33, 64, 55.5])''')
DUR='''
times("{s}", "duration", {e}, {t})
d = naive[naive.side == "{s}"].assign(from_rise=lambda x: x.duration - x.rise)
print("\\nReading (b), from the first rise of Isc:")
naive_all, naive = naive, naive.assign(from_rise=naive.duration - naive.rise)
times("{s}", "from_rise", {e}, {t})
naive = naive_all
x = u.per_tissue(naive[naive.side == "{s}"], "duration")
sure = x[~x.estimated_end]
print(f"\\nEnds marked as estimated ('?'): {{x.estimated_end.sum()}} of {{len(x)}}; medians without them:", sure.groupby("region4").duration.median().round(0).to_dict())
i = [(r["isc"][e.channel], e) for r in recs for e in x[x["sample"] == r["sample"]].itertuples()]
left = [(np.nanmean(v[int(e.t0 + e.duration) - 5:int(e.t0 + e.duration) + 5]) - e.base) / e.d_a1 for v, e in i if e.has_max and e.d_a1 > 2]
print(f"Isc at the marked end, as a fraction of the peak amplitude: {{np.median(left):.2f}} [{{np.percentile(left, 25):.2f}}/{{np.percentile(left, 75):.2f}}]")'''
claim('human-pser-duration','Duration, serosal pressure',
 'The response was always monophasic and lasted 769 [654/899] sec (n = 40), 973 [750/1105] sec (n = 44), 585 [485/785] sec (n = 33) and 680 [513/884] sec (n = 99) in the human ascending, transverse, descending and sigmoid colon',
 'Criterion: all four medians within tolerance, counting from (a) the onset or (b) the first rise. The end is the depositors\' "Integral end" mark, which their Legend defines as the "end of secretion response".',
 DUR.format(s='serosal',e='[769, 973, 585, 680]',t='[122.5, 177.5, 150, 185.5]').replace('d = naive[naive.side == "serosal"].assign(from_rise=lambda x: x.duration - x.rise)\n',''))
claim('human-pmuc-duration','Duration, mucosal pressure',
 'The corresponding data for Pmuc were 789 [633/1083] sec (n = 18), 707 [488/988] sec (n = 6), 538 [277/781] sec (n = 9), 624 [331/794] sec (n = 29) in the different human colonic segments',
 'Criterion: as for serosal pressure.',
 DUR.format(s='mucosal',e='[789, 707, 538, 624]',t='[225, 250, 252, 231.5]').replace('d = naive[naive.side == "mucosal"].assign(from_rise=lambda x: x.duration - x.rise)\n',''))
claim('fig2a-pser-larger-than-pmuc','Figure 2A: serosal against mucosal pressure',
 'Responses to Pser 20 mmHg were significantly greater than those Pmuc application in all colonic regions investigated despite of the descending colon',
 'Criterion: two-sided Mann-Whitney test per region, p < 0.05 with the serosal median larger in ascending, transverse and sigma/rectum.','''
def sides(regions):
    out = []
    for name, col in A.items():
        for how in ("B1", "B2", "B3"):
            s, m = (u.per_tissue(naive[naive.side == k], col, how) for k in ("serosal", "mucosal"))
            for r in regions:
                x, y = s[s.region4 == r][col], m[m.region4 == r][col]
                out.append(dict(amplitude=name, reading=how, region=r, serosal=med(x), n_s=len(x), mucosal=med(y), n_m=len(y),
                                p=stats.mannwhitneyu(x, y, alternative="two-sided").pvalue))
    return pd.DataFrame(out)


t = sides(["ascending", "transverse", "sigma/rectum"])
print(t.to_string(index=False, float_format=lambda v: f"{v:.2g}"))
s, m = (naive[naive.side == k].drop_duplicates("tissue").groupby(["region4", "subject"]).d_a1.mean() for k in ("serosal", "mucosal"))
for r in ("ascending", "transverse", "sigma/rectum"):
    print(f"One value per patient, {r}: {s[r].median():.1f} (n = {s[r].notna().sum()}) against {m[r].median():.1f} (n = {m[r].notna().sum()}), "
          f"p = {stats.mannwhitneyu(s[r].dropna(), m[r].dropna()).pvalue:.2g}")
fig, ax = plt.subplots(figsize=(7, 3), constrained_layout=True)
for k, (side, c) in enumerate((("serosal", BLUE), ("mucosal", ORANGE))):
    v = u.per_tissue(naive[naive.side == side], "d_a1")
    b = ax.boxplot([v[v.region4 == r].d_a1 for r in REGIONS], positions=np.arange(4) + 0.36 * k - 0.18, widths=0.28, whis=(0, 100),
                   patch_artist=True, medianprops=dict(color="#191919"), boxprops=dict(facecolor=c, edgecolor="white"),
                   whiskerprops=dict(color="#666666"), capprops=dict(color="#666666"))
    b["boxes"][0].set_label(f"{side} 20 mmHg")
    print(f"Plotted range, {side}: {v.d_a1.min():.1f} to {v.d_a1.max():.1f} uA/cm2 (whiskers reach the extremes)")
ax.set_xticks(range(4), REGIONS)
ax.set_ylabel("Delta Isc (uA/cm2)")
ax.legend(frameon=False)
plt.show()''')
claim('fig2a-descending-no-difference','Figure 2A: descending colon',
 'In human tissues, Pser evoked in all regions, except from the descending colon, a larger response than Pmuc',
 'Criterion, a claim of absence: the same test in descending colon, judged on A1 and B1; reproduced when p is 0.05 or more.','''
print(sides(["descending"]).to_string(index=False, float_format=lambda v: f"{v:.2g}"))''')
claim('fig2a-transverse-largest','Figure 2A: transverse colon against the other regions',
 'In the transverse colon the distension-induced secretory response was significantly greater than in all other regions (top brackets, Kruskal-Wallis (p < 0.001) test with Dunn\'s multiple comparison test and p values above brackets)',
 'Criterion: Kruskal-Wallis p < 0.05, and transverse larger than all three regions with adjusted p < 0.05 (Dunn). Readings: (a) serosal responses, (b) both sides pooled; Dunn\'s family of all six pairs or of the three with transverse colon.','''
out = []
others = [r for r in REGIONS if r != "transverse"]
for name, col in A.items():
    for how in ("B1", "B2", "B3"):
        both = [u.per_tissue(naive[naive.side == k], col, how) for k in ("serosal", "mucosal")]
        for lab, d in (("(a) serosal", both[0]), ("(b) pooled", pd.concat(both))):
            g = {r: d[d.region4 == r][col].to_numpy() for r in REGIONS}
            for fam, pairs in (("six", None), ("three", [("transverse", r) for r in others])):
                p, adj = dunn_kw(g, pairs)
                adj = {frozenset(k): v for k, v in adj.items()}
                row = dict(amplitude=name, reading=how, data=lab, family=fam, KW=p) | {f"vs {r}": adj[frozenset(("transverse", r))] for r in others}
                out.append(row | {"regions below": sum(row[f"vs {r}"] < 0.05 and np.median(g[r]) < np.median(g["transverse"]) for r in others)})
print(pd.DataFrame(out).to_string(index=False, float_format=lambda v: f"{v:.2g}"))
x = u.per_tissue(naive[naive.side == "serosal"], "d_a1")
print("\\nSerosal medians, A1, B1:", {r: f"{med(x[x.region4 == r].d_a1)} n = {(x.region4 == r).sum()}" for r in REGIONS})
g = x.groupby(["region4", "subject"]).d_a1.mean()
p, adj = dunn_kw({r: g[r].to_numpy() for r in REGIONS})
print("One value per patient: KW p =", f"{p:.2g};", {" / ".join(k): round(float(v), 3) for k, v in adj.items() if "transverse" in k})''')
claim('fig3a-pressure-dependence','Figure 3A: 10, 20 and 60 mmHg',
 'Pser in human colon at pressures of 10 mmHg, 20 mmHg and 60 mmHg evoked increasing secretory responses of 4.9 [2.6/8.8], 18.8 [10.0/25.5] and 69.9 [29.1/119.2] uA cm-2, respectively. Both, secretory responses to the 20 and the 60 mmHg stimulus, were significantly greater than the response to the 10 mmHg stimulus',
 'Criterion: Kruskal-Wallis p < 0.05, both comparisons with 10 mmHg with Dunn-adjusted p < 0.05, and the three medians within tolerance. No tissue received 10 mmHg and another pressure, so the series of reading (a) cannot be formed; this is reading (b), all tissues tested at each pressure.','''
series = df[(df.kind == "pressure") & (df["mode"] == "standard") & df.naive & (df.side == "serosal") & df.mmHg.isin([10, 20, 50, 60])]
print("Tissues at 10, 50 and 60 mmHg, viable or not:")
print(series[series.mmHg != 20][["tissue", "region", "mmHg", "viable", "t0", "p_level", "d_a1", "d_a2"]].round(1).to_string(index=False))
expected = {10: (4.9, 3.1), 20: (18.8, 7.75), 60: (69.9, 45.05)}
out = []
for name, col in A.items():
    for how in ("B1", "B2", "B3"):
        g = {p: u.per_tissue(series[series.viable & (series.mmHg == p)], col, how)[col].to_numpy() for p in expected}
        kw, adj = dunn_kw(g)
        out.append(dict(amplitude=name, reading=how) | {f"{p} mmHg": f"{med(v)} n={len(v)}" for p, v in g.items()}
                   | dict(KW=kw, p10_20=adj[10, 20], p10_60=adj[10, 60], p20_60=adj[20, 60],
                          within=",".join(str(p) for p, v in g.items() if abs(np.median(v) - expected[p][0]) <= expected[p][1])))
print(pd.DataFrame(out).to_string(index=False, float_format=lambda v: f"{v:.2g}"))''')
claim('human-pressure-correlation','Correlation of the response with pressure',
 'We found responses at pressures as low as 2 mmHg which gradually increased with larger pressure values. There was a highly significant correlation between pressure and secretory response (p < 0.001, Pearson r = 0.99)',
 'Criterion: Pearson r within 0.099 of 0.99 and p < 0.05 over the serosal series from 2 to 60 mmHg. The dataset has no 60 s distension below 10 mmHg, so only the levels 10, 20, 50 and 60 mmHg can be used.','''
out = []
for name, col in A.items():
    for how in ("B1", "B2", "B3"):
        g = {p: u.per_tissue(series[series.viable & (series.mmHg == p)], col, how)[col].to_numpy() for p in (10, 20, 50, 60)}
        x = list(g)
        a, b = (stats.pearsonr(x, [f(v) for v in g.values()]) for f in (np.median, np.mean))
        c = stats.pearsonr(np.repeat(x, [len(v) for v in g.values()]), np.concatenate(list(g.values())))
        out.append(dict(amplitude=name, reading=how, n="/".join(str(len(v)) for v in g.values()), r_a=a.statistic, p_a=a.pvalue,
                        r_b=b.statistic, p_b=b.pvalue, r_c=c.statistic, p_c=c.pvalue))
print("(a) level medians, (b) level means, (c) one point per tissue and pressure; n at 10/20/50/60 mmHg")
print(pd.DataFrame(out).to_string(index=False, float_format=lambda v: f"{v:.2g}"))
print("Lowest labelled pressure in the dataset:", df[(df.kind == "pressure") & (df.mmHg > 0)].mmHg.min(), "mmHg")''')
claim('fig4a-human-reproducible','Figure 4A: three distensions in a row',
 'responses to three times repeated Pser 20 mmHg (human) and 60 mmHg (porcine) were not significantly different from each other (human ... Repeated measures ANOVA ... n.s. with Holm-Sidak\'s comparison test ... n.s.',
 'Criterion, a claim of absence, judged on A1: per region, no repeated measures ANOVA and no Holm-Sidak comparison with p < 0.05 over the first three drug-free serosal distensions of a tissue.','''
out = []
for name, col in A.items():
    for r in REGIONS:
        d = naive[(naive.side == "serosal") & (naive.region4 == r)].dropna(subset=[col])
        g = [v for _, v in d.groupby("tissue") if len(v) >= 3]
        x = np.array([v[col].to_numpy()[:3] for v in g])
        p, gg, adj = rm_anova(x)
        out.append(dict(amplitude=name, region=r, n=len(x), patients=len({v.subject.iloc[0] for v in g}), means=" ".join(f"{v:.1f}" for v in x.mean(0)),
                        change=f"{100 * (x[:, 2].mean() / x[:, 0].mean() - 1):+.0f}%", ANOVA=p, GG=gg, p12=adj[0, 1], p13=adj[0, 2], p23=adj[1, 2],
                        Friedman=stats.friedmanchisquare(*x.T).pvalue))
print(pd.DataFrame(out).to_string(index=False, float_format=lambda v: f"{v:.2g}"))
print("change: mean of the third distension against the first")''')
claim('fig5a-human-cl-free','Figure 5A: Cl-free buffer',
 'in Cl- free buffer solution, the secretory response to Pser at 20 mmHg was reduced by 71% in the human colon',
 'Criterion: two-sided Wilcoxon signed rank test, p < 0.05 with a lower median, and a reduction within 7.1 points of 71%. E1 to E4 are the claims file\'s four ways to compute a reduction.','''
drug_table(ser, "Cl-free", "W", 7.1, 71)
x = u.same_tissue(ser, "d_a1", "Cl-free")
by_patient(x)
all_tissues("Cl-free")
fig, axes = plt.subplots(1, 2, figsize=(7, 3), sharey=True, constrained_layout=True)
paired_plot(axes[0], x, ["control", "treated"], ["control", "Cl-free"], "Cl-free")
paired_plot(axes[1], u.same_tissue(ser, "d_a1", "Cl/HCO3-free"), ["control", "treated"], ["control", "Cl/HCO3-free"], "Cl- and HCO3-free")
plt.show()''')
claim('fig5a-human-cl-hco3-free','Figure 5A: buffer free of Cl and HCO3',
 'Cl- and HCO3- depleted buffer solution caused a more pronounced reduction in the distension induced secretion in human colon',
 'Criterion: two-sided Wilcoxon signed rank test, p < 0.05 with a lower median, and a larger reduction than in Cl-free buffer under the same reading of E.','''
drug_table(ser, "Cl/HCO3-free", "W")
a, b = (u.same_tissue(ser, "d_a1", h) for h in ("Cl-free", "Cl/HCO3-free"))
print("Reductions, A1, C1:  Cl-free", {k: round(v, 1) for k, v in reductions(a.control, a.treated).items()},
      "| Cl- and HCO3-free", {k: round(v, 1) for k, v in reductions(b.control, b.treated).items()})
by_patient(b)
all_tissues("Cl/HCO3-free")
back = u.same_tissue(ser, "d_a1", "Cl/HCO3-free>Krebs")
print(f"Back in Krebs solution (n = {len(back)}): {med(back.treated)} against {med(back.control)} before")''')
claim('fig6a-ttx-ascending','Figure 6A: TTX in ascending colon',
 'We found only in ascending colon a significant TTX sensitive component of about 27%',
 'Criterion: paired test chosen by Shapiro-Wilk (D1 on the differences, D2 on each condition), p < 0.05 with a lower median, and a reduction within 2.7 points of 27%.','''
drug_table(ser[ser.region4 == "ascending"], "TTX", "auto", 2.7, 27)
print("t: paired t test, W: Wilcoxon signed rank test")
x = u.same_tissue(ser[ser.region4 == "ascending"], "d_a1", "TTX")
print(f"Both tests on A1, C1: t p = {stats.ttest_rel(x.control, x.treated).pvalue:.3f}, W p = {stats.wilcoxon(x.control, x.treated).pvalue:.3f}; "
      f"lower in {(x.treated < x.control).sum()} of {len(x)} tissues")
by_patient(x)
all_tissues("TTX", regions=["ascending"])
fig, axes = plt.subplots(1, 4, figsize=(11, 3), constrained_layout=True)
for ax, r in zip(axes, REGIONS):
    paired_plot(ax, u.same_tissue(ser[ser.region4 == r], "d_a1", "TTX"), ["control", "treated"], ["control", "TTX"], r)
plt.show()''')
claim('fig6a-ttx-other-regions','Figure 6A: TTX in the other regions',
 'In human transverse, descending and sigmoid colon TTX insignificantly reduced Pser evoked secretion by 1.7%, 17.1% and 6.7%, respectively',
 'Criterion, a claim of absence, judged on A1, C1 and D1: p of 0.05 or more in all three regions. The reductions are reported and do not decide.','''
for r, e, t in (("transverse", 1.7, 0.17), ("descending", 17.1, 1.71), ("sigma/rectum", 6.7, 0.67)):
    print(f"\\n{r} (paper {e}%)")
    drug_table(ser[ser.region4 == r], "TTX", "auto", t, e)
    x = u.same_tissue(ser[ser.region4 == r], "d_a1", "TTX")
    print(f"Median change per tissue {np.median(x.treated - x.control):+.1f} uA/cm2, lower in {(x.treated < x.control).sum()} of {len(x)}")
    by_patient(x)''')
claim('human-pmuc-ttx-insensitive','TTX and mucosal pressure',
 'Secretion evoked by Pmuc was TTX insensitive in all colonic regions (11.8 [5.3/17.3] uA cm-2 vs. [9.9/16.9] uA cm-2, p = 0.74, Wilcoxon test, pooled data)',
 'Criterion, a claim of absence, judged on A1 and C1: two-sided Wilcoxon signed rank test, p of 0.05 or more, regions pooled.','''
drug_table(muc, "TTX", "W")
x = u.same_tissue(muc, "d_a1", "TTX")
print(f"Median change per tissue {np.median(x.treated - x.control):+.1f} uA/cm2, lower in {(x.treated < x.control).sum()} of {len(x)}")
by_patient(x)
for r in REGIONS:
    v = x[x.region4 == r]
    print(f"{r}: n = {len(v)}, {med(v.control)} against {med(v.treated)}, p = {stats.wilcoxon(v.control, v.treated).pvalue:.2f}")''')
TR='''
def friedman_table(first, second):
    """Friedman and Dunn over control, first and second treatment; families of all three pairs and of consecutive pairs."""
    out = []
    for name, col in A.items():
        for lab, x in (("C1", u.three_conditions(ser, col, first, second)), ("C1, mean control", u.three_conditions(ser, col, first, second, control="mean")),
                       ("C2", u.three_conditions(ser, col, first, second, "C2"))):
            v = x[["control", "treated", "second"]].to_numpy()
            p, three = dunn_friedman(v, [(0, 1), (0, 2), (1, 2)])
            _, two = dunn_friedman(v, [(0, 1), (1, 2)])
            r1, r2 = reductions(v[:, 0], v[:, 1]), reductions(v[:, 1], v[:, 2])
            r3 = reductions(v[:, 0], v[:, 2])
            out.append(dict(amplitude=name, pairing=lab, n=len(v), medians=" -> ".join(f"{m:.1f}" for m in np.median(v, 0)), Friedman=p, p12_three=three[0, 1],
                            p12_two=two[0, 1], p23_three=three[1, 2], p23_two=two[1, 2], first=" ".join(f"{q:.0f}" for q in r1.values()),
                            further=" ".join(f"{q:.0f}" for q in r2.values()), points=" ".join(f"{r3[k] - r1[k]:.0f}" for k in r1)))
    print(pd.DataFrame(out).to_string(index=False, float_format=lambda v: f"{v:.2g}"))
    print("p12: control against the first treatment, p23: first against second. first: reduction by the first treatment (%, E1 to E4);")
    print("further: reduction from the first to the second (%); points: the same in points of the control response")


'''
claim('fig7a-piroxicam-human','Figure 7A: piroxicam',
 'addition of piroxicam significantly reduced Pser evoked secretion in both, human and porcine colon (Fig 7). The PG mediated response amounted to 42% and 52% in human and porcine colon, respectively',
 'Criterion: Friedman test over control, piroxicam, and piroxicam with TTX, then Dunn; adjusted p < 0.05 for control against piroxicam with a lower median, and a reduction within 4.2 points of 42%.',TR.lstrip('\n')+'''friedman_table("piroxicam", "piroxicam>TTX")
x = u.three_conditions(ser, "d_a1", "piroxicam", "piroxicam>TTX")
print("Exact A1, C1 reductions by piroxicam:", {k: round(v, 1) for k, v in reductions(x.control, x.treated).items()}, "| quartiles:", med(x.control), "->", med(x.treated), "->", med(x.second))
print("By region:", {r: f"{v.control.median():.1f} -> {v.treated.median():.1f} -> {v.second.median():.1f} (n = {len(v)})" for r, v in x.groupby("region4")})
print(f"Lower with piroxicam in {(x.treated < x.control).sum()} of {len(x)} tissues")
by_patient(x)
fig, axes = plt.subplots(1, 2, figsize=(8, 3), constrained_layout=True)
paired_plot(axes[0], x, ["control", "treated", "second"], ["control", "piroxicam", "+ TTX"], "Piroxicam")
paired_plot(axes[1], u.three_conditions(ser, "d_a1", "neostigmine:1µm", "neostigmine:1µm>TTX"), ["control", "treated", "second"],
            ["control", "neostigmine", "+ TTX"], "Neostigmine")
plt.show()''')
claim('fig7a-piroxicam-ttx-human','Figure 7A: TTX after piroxicam',
 'In human colon, piroxicam unmasked a small but significant TTX sensitive response (Fig 7A) with a reduction by 18.6%',
 'Criterion: the same tests for piroxicam against piroxicam with TTX; adjusted p < 0.05 with a lower median and a reduction within 1.86 points of 18.6%, relative to the response in piroxicam or in points of the control response.','''
friedman_table("piroxicam", "piroxicam>TTX")
x = u.three_conditions(ser, "d_a1", "piroxicam", "piroxicam>TTX")
r1, r2, r3 = (reductions(x[a], x[b]) for a, b in (("control", "treated"), ("treated", "second"), ("control", "second")))
print("A1, C1, further reduction (a):", {k: round(v, 1) for k, v in r2.items()}, "| (b), points:", {k: round(r3[k] - r1[k], 1) for k in r1})
print(f"Lower with TTX in {(x.second < x.treated).sum()} of {len(x)} tissues; a Wilcoxon test on this pair alone gives p = {stats.wilcoxon(x.treated, x.second).pvalue:.2f}")
by_patient(x, "treated", "second")''')
claim('human-pge2-ttx','PGE2 with and without TTX',
 'TTX had no effect on PGE2 induced secretion (human: 85.5 [64.4/121.7] uA cm-2 vs. 87.6 [47.1/107.6] uA cm-2, n = 14, Wilcoxon test, p = 0.86',
 'Criterion, a claim of absence: two-sided Wilcoxon signed rank test, p of 0.05 or more. No tissue received PGE2 both without and with TTX, so tissues are paired by patient (C2), as the claims file provides. The medians are reported and do not decide.','''
pge = df[(df.kind == "PGE2") & df.viable]
print("PGE2 applications by treatment before it:", pge.groupby("history").tissue.nunique().to_dict(), "| tissues with both:",
      int((pge.groupby("tissue").history.nunique() > 1).sum()))
for name in ("A1", "A1 without marks"):
    x = pge.pivot_table(index="subject", columns="history", values=A[name], aggfunc="first").dropna()
    print(f"{name}: n = {len(x)} patients, without TTX {med(x[''])}, with TTX {med(x['TTX'])}, Wilcoxon p = {stats.wilcoxon(x[''], x['TTX']).pvalue:.2f}, "
          f"median change {np.median(x['TTX'] - x['']):+.1f} uA/cm2")
print("Paper: 85.5 (tolerance 28.65) and 87.6 (tolerance 30.25)")
print(x.round(1).rename(columns={"": "PGE2", "TTX": "PGE2 with TTX"}).to_string())''')
claim('human-conotoxin','Omega-conotoxin GVIA',
 'Pser induced secretion in human colonic tissue was significantly smaller (15% reduction) in the presence of omega-conotoxin GVIA (15.3 [24.6/11.4] uA cm-2 vs. 13.1 [7.7/15.5] uA cm-2; n = 12, paired t-test, p = 0.02)',
 'Criterion: two-sided paired t test, p < 0.05 with a smaller response in the toxin, medians within 6.6 of 15.3 and 3.9 of 13.1, and a reduction within 1.5 points of 15%. The toxin at 500 nM, the paper\'s dose.','''
drug_table(ser, "conotoxin:500nm", "t", 1.5, 15)
x = u.same_tissue(ser, "d_a1", "conotoxin:500nm")
print(x.assign(change=x.treated - x.control).round(1).to_string())
print(f"Lower with the toxin in {(x.treated < x.control).sum()} of {len(x)} tissues; Wilcoxon p = {stats.wilcoxon(x.control, x.treated).pvalue:.2f}")
print("Leaving out one tissue at a time, t test p from", " to ".join(f"{p:.3f}" for p in np.percentile(
    [stats.ttest_rel(x.control.drop(i), x.treated.drop(i)).pvalue for i in x.index], [0, 100])))
by_patient(x)''')
claim('human-neostigmine','Neostigmine',
 'serosal application of the cholinesterase inhibitor neostigmine (1 uM) enhanced the Pser induced secretion (15.4 [5.2/40.2] uA cm-2 vs. 21.9 [8.4/40.3] uA cm-2 (n = 19, Friedman test followed by Dunn\'s multiple comparison test, p = 0.04)',
 'Criterion: Friedman test over control, neostigmine, and neostigmine with TTX, then Dunn; adjusted p < 0.05 for control against neostigmine with a larger median, and medians within 17.5 of 15.4 and 15.95 of 21.9.','''
friedman_table("neostigmine:1µm", "neostigmine:1µm>TTX")
x = u.three_conditions(ser, "d_a1", "neostigmine:1µm", "neostigmine:1µm>TTX")
print("A1, C1:", med(x.control), "->", med(x.treated), "->", med(x.second))
print(f"Higher with neostigmine in {(x.treated > x.control).sum()} of {len(x)} tissues")
by_patient(x)''')
claim('human-neostigmine-ttx','TTX after neostigmine',
 'which was not affected by addition of TTX (23.4 [7.3/26.0] uA cm-2)',
 'Criterion, a claim of absence, judged on A1, C1 and all three pairs: adjusted p of 0.05 or more for neostigmine against neostigmine with TTX.','''
friedman_table("neostigmine:1µm", "neostigmine:1µm>TTX")
x = u.three_conditions(ser, "d_a1", "neostigmine:1µm", "neostigmine:1µm>TTX")
print(f"Neostigmine {med(x.treated)}, with TTX {med(x.second)} (paper 23.4, tolerance 9.35); lower with TTX in {(x.second < x.treated).sum()} of {len(x)} tissues")
by_patient(x, "treated", "second")''')
md(T.get('blocked','## Blocked claims\n\nTODO'))
md(T.get('summary','## Summary\n\nTODO'))
nb=dict(nbformat=4,nbformat_minor=5,metadata=dict(kernelspec=dict(display_name='Python 3',language='python',name='python3')),cells=[])
for i,(t,s,tags) in enumerate(cells):
    c=dict(id=f'cell-{i:02d}',cell_type=t,metadata=({'tags':tags} if tags else {}),source=s.splitlines(True))
    if t=='code': c.update(outputs=[],execution_count=None)
    nb['cells'].append(c)
json.dump(nb,open(OUT,'w'),indent=1,ensure_ascii=False)
if len(sys.argv)>1:  # development run on the cached reduction
    src=['import sys,pickle; sys.path.insert(0,%r)'%os.path.dirname(OUT),'import matplotlib; matplotlib.use("Agg")']
    n=0
    for t,s,tags in cells:
        if t!='code': continue
        if 'recs = u.load_all(files)' in s:
            s=s.replace('recs = u.load_all(files)','recs = pickle.load(open("recs.pkl","rb"))[0]')
        s=s.replace('plt.show()','plt.savefig(f"fig_{len(__import__(\'glob\').glob(\'fig_*\')):02d}.png",dpi=80); plt.close()')
        src.append(f'print("\\n######## {tags}")\n'+s)
    open(os.path.join(os.path.dirname(__file__),'dev.py'),'w').write('\n'.join(src))
PYEOF
cd $TMPDIR; rm -f fig_*; python3 build.py dev && time v/bin/python dev.py > dev.txt 2>&1; wc dev.txt; head -c 27000 dev.txt
```

```
real	0m10.243s
user	0m10.007s
sys	0m0.376s
  790  8518 68784 dev.txt

######## []
433 recordings of 95 patients loaded in 1 s
SHA-256 of the sheets read:
   files/samples.xlsx 995118a86efc9cebbb4efd2397e73744104828515a88d9f7bee0fbeb10abc61d
   files/subjects.xlsx d62b711e70f144ec784395f63b051a777cf3392400312e270462d9d24a913ae0

######## ['sanity']
Samples per region (patients in brackets):
   {'ascending': '81 (19)', 'descending': '60 (12)', 'rectum': '9 (3)', 'sigma': '216 (47)', 'transverse': '67 (14)'}
Labels merged into these regions: {'Sigma': 211, 'Colon ascendens': 74, 'Colon transversum': 67, 'Colon descendens': 60, 'Colon asc.': 7, 'Sigma ': 5, 'Rektum': 5, 'Rectum': 4}
Patients: {'female': 50, 'male': 45} | species: ['Homo sapiens']
Paper: 540 samples of 108 patients, 60 male and 48 female

Sampling step (s) over all files: [0.1] (Legend: 0.1 s)
Length of the recordings: 2.1 to 7.8 h
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
t=open('dev.txt').read(); i=t.index("######## ['claim:fig2a-descending"); print(t[i:i+29000])
E
```

```
######## ['claim:fig2a-descending-no-difference']
         amplitude reading     region         serosal  n_s         mucosal  n_m     p
                A1      B1 descending 13.0 [8.3/20.3]   37  9.6 [5.2/13.4]    8 0.088
                A1      B2 descending 13.1 [8.8/21.6]   37 10.7 [7.7/12.7]    8  0.26
                A1      B3 descending 12.3 [7.8/19.8]   72 11.7 [7.9/13.9]   18  0.54
                A2      B1 descending   3.2 [0.1/5.8]   38   4.8 [3.1/7.2]    8  0.27
                A2      B2 descending  2.4 [-0.5/6.7]   38   5.6 [3.1/7.2]    8  0.14
                A2      B3 descending  2.5 [-0.7/5.8]   74   5.7 [2.9/7.8]   18 0.014
A1 drift-corrected      B1 descending 14.1 [8.7/21.8]   37 11.0 [7.4/13.6]    8   0.1
A1 drift-corrected      B2 descending 12.9 [9.1/21.8]   37 10.8 [8.2/12.6]    8   0.3
A1 drift-corrected      B3 descending 11.9 [7.9/19.5]   72 11.3 [8.3/15.0]   18  0.53
  A1 without marks      B1 descending 13.8 [8.3/20.2]   38  9.6 [5.2/13.4]    8 0.065
  A1 without marks      B2 descending 12.8 [8.9/21.6]   38 10.8 [8.3/12.6]    8  0.22
  A1 without marks      B3 descending 12.5 [7.9/19.9]   74 12.0 [8.0/14.0]   18  0.36

######## ['claim:fig2a-transverse-largest']
         amplitude reading        data family      KW  vs ascending  vs descending  vs sigma/rectum  regions below
                A1      B1 (a) serosal    six   9e-09         0.077        3.2e-07            3e-07              2
                A1      B1 (a) serosal  three   9e-09         0.039        1.6e-07          1.5e-07              3
                A1      B1  (b) pooled    six 1.6e-07          0.23        1.2e-05            2e-06              2
[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
t=open('dev.txt').read(); i=t.index("######## ['claim:fig2a-descending"); print(t[i+29000:])
E
v/bin/python -c "
import matplotlib.pyplot as p,glob
fs=sorted(glob.glob('fig_*.png'));f,a=p.subplots(len(fs),1,figsize=(10,3.6*len(fs)))
for x,n in zip(a,fs): x.imshow(p.imread(n));x.axis('off')
f.savefig('all.png',dpi=90,bbox_inches='tight')"; ls fig_*
```

```
is the median

######## ['claim:fig7a-piroxicam-ttx-human']
         amplitude          pairing  n              medians  Friedman  p12_three  p12_two  p23_three  p23_two           first        further          points
                A1               C1 35 13.1 -> 13.1 -> 10.9   0.00037     0.0057   0.0038          1        1     -0 17 33 14      17 4 8 -0        17 9 5 5
                A1 C1, mean control 35 14.1 -> 13.1 -> 10.9      0.23        0.7     0.46          1        1      7 11 30 17      17 4 8 -0       16 17 5 5
                A1               C2 31 20.2 -> 12.8 -> 10.6     0.004      0.023    0.015          1        1     37 50 38 34      17 4 7 -1        11 1 5 1
                A2               C1 40    0.5 -> 1.4 -> 1.4      0.34       0.44     0.29          1     0.74 -163 25 106 133  -2 -5 -917 29      -5 8 58 -3
                A2 C1, mean control 40    0.9 -> 1.4 -> 1.4      0.93          1        1          1        1   -65 40 106 39  -2 -5 -917 29       -3 2 52 8
                A2               C2 37    4.0 -> 1.1 -> 1.5    0.0088      0.011   0.0073          1        1   72 95 108 110 -36 -4 -359 36 -10 -16 30 -936
A1 drift-corrected               C1 35 15.2 -> 13.2 -> 10.9   0.00037     0.0057   0.0038          1        1      13 22 33 6       17 3 9 2       15 6 6 15
A1 drift-corrected C1, mean control 35 14.4 -> 13.2 -> 10.9       0.2       0.85     0.56          1     0.95      8 27 32 26       17 3 9 2      16 12 6 -0
A1 drift-corrected               C2 30 23.3 -> 12.7 -> 10.9   0.00029     0.0024   0.0016          1        1     46 51 42 21       14 3 8 0         7 1 5 7
  A1 without marks               C1 40 14.0 -> 13.0 -> 10.8   0.00019     0.0052   0.0035          1     0.87       7 18 32 7      17 4 3 -5       15 3 2 11
  A1 without marks C1, mean control 40 13.8 -> 13.0 -> 10.8       0.1       0.66     0.44          1     0.74      6 13 31 -2      17 4 3 -5        16 2 2 9
  A1 without marks               C2 37 18.1 -> 12.8 -> 1
[... 105 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of a reproduction attempt in the reproduction registry (repo cwd ` branch `attempt/elfers-2023`). Follow `docs/protocol.md` (version `pilot-20`) exactly: do Author steps 1 to 5, then `python tools/entry.py handover entries/elfers-2023` (step 6). Target: paper doi:10.1371/journal.pone.0282732 on SPARC:330 version 1 (DOI 10.26275/pa9i-likc). See section 6 for the full instruction text and constraints.

Final message must be a concise report with: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions made and questions for the paper's authors, questions asked of a reader (none so far); (3) every point where the protocol was unclear/wrong/missing, numbered, with what I did; (4) runtime and anything that failed.

Time: run started 20:52 UTC, hard stop 01:52 UTC; stop analysing at 01:07 UTC. Last clock check: 21:08:36 UTC (well within time).

## 2. Key Technical Concepts
- Ussing chamber recordings: 433 xlsx files (time, Isc channel 1-7, pressure channel 8, comments, 0.1 s). Authors' event marks in comments: `corr`/`korr`, stimulus, `max`, `Integral end`. The Legend sheet defines amplitude (onset to max, with drift correction by `corr`), and "Integral end" = "end of secretion response" ("?" = estimated).
- Claims file "open" readings: A1 (peak) / A2 (end of 60 s); B1 first / B2 mean / B3 all distensions; C1 same tissue / C2 other tissue of same patient; D1/D2 Shapiro on differences/each condition; E1-E4 reductions (group medians, median of pair reductions, group means, mean of pair reductions); F regions pooled.
- Rule fixed BEFORE computing results: literal **A1** (at "max" mark, minus mean of last 10 s) decides; the Legend's drift-corrected amplitude is shown beside it; where it gives another outcome, mark `assumed: true`.
- Stats: Prism-style Dunn (KW and Friedman), RM ANOVA + Holm-Sidak with pooled residual, Shapiro-chosen paired tests, two-sided (standard choice, record as deviation). No random numbers used, so no seeds needed.
- Tools: python-calamine, fsspec, `tools/entry.py lock|check|run|all|handover`; Python 3.13 lock.

## 3. Files and Code Sections
Created by me (all in the repo, untracked):
- `entries/elfers-2023/ussing.py`: loader/helper (manifest, fetch with SHA-256 check, `load_all`, `classify`, `parse`, `responses`, `region`, `table`, `AMPLITUDES`, `per_tissue`, `same_tissue`, `other_tissue`, `three_conditions`). Docstring says where each parameter comes from. Event rows have `history` (ordered treatments joined with ">"), `naive`, `viable`, `efs`, d_a1, d_a2, d_a1corr, d_a1auto, t_peak, t_peak_auto, duration, rise, p_level, etc.
- `entries/elfers-2023/prismstats.py`: `med`, `dunn_kw`, `dunn_friedman`, `rm_anova`, `paired`, `reductions`.
- `entries/elfers-2023/requirements.in`, `requirements.lock.txt` (locked OK, Python 3.13), `entry.yaml` (name, type reproduction, title, description, license Apache-2.0, notebook `reproduce_elfers_2023.ipynb` runtime_minutes 4, helpers ussing.py/prismstats.py, related `sparc:330/1` uses_data and `doi:10.1371/journal.pone.0282732` reproduces).
- `entries/elfers-2023/reproduce_elfers_2023.ipynb`: generated by the builder with placeholder text (TODO) for header, Result cells, blocked section, summary.

Scratch in `$TMPDIR` (/tmp/claude-1001):
- `build.py`: the notebook builder. Conclusion text comes from `texts.json` in the same directory (NOT YET WRITTEN), keys: `header`, each tested claim id (text beginning "**Result: ...**"), `blocked`, `summary`. `python3 build.py dev` writes the notebook plus `dev.py`, which runs all cells on the cached `recs.pkl` (`v/bin/python dev.py > dev.txt`, about 10 s; saves figures `fig_NN.png`; delete old `fig_*` first). `python3 build.py` alone writes only the notebook.
- `recs.pkl` (cached reduced data), venv `v/`, exploratory scripts c1-c10, `dev.txt` (latest dev output, 790 lines; I read up to the start of the fig2a-pser-larger table; the rest has not been read).

Notebook tags: `sanity` (2 cells), finding cells `finding-missing-experiments`, `finding-counts`, `finding-current-unit`, `finding-file-format`, `finding-labels`, `finding-sample-table`, and `claim:<id>` for the 23 tested human claims.

Still to write: `texts.json`, `entries/elfers-2023/README.md`, `attempts/elfers-2023-01.yaml`. Attempt-format reference: `attempts/fouke-2025-01.yaml` (schema_version 3; id; datasets with archive sparc, id '330', version '1', doi 10.26275/pa9i-likc, relation primary; paper; date; entry; provenance; outcomes; findings). `inputs` is not needed (no outside data). `about` only for kinds `selection_undocumented`/`other`; `severity` for data findings; `notebook` + `output` cell for major/critical findings (and minor where useful).

I changed nothing that I did not create. Do not commit or push.

## 4. Errors and fixes
- Two system notes said a command was slow: from now on make slow commands finish sooner (run independent parts in parallel, scripts about a minute), still run every check. Hence dev runs use the cached reduction; the full load takes about 100-120 s.
- First loader failed on `sam-MD1085_ch7-Tabelle1.xlsx`: it is a legend under another name; now excluded from recordings.
- Viability rule first dropped tissues with a clear EFS response but no "max" mark (e.g. sub-ED119053790): fixed (unmarked EFS counts if Isc leaves baseline). Turned tissues (3, comment "Turned Tissue") have their EFS sign reversed; tissue moved between chambers (two-channel files) stays one tissue; doubled comment dropped; `history` replaced `since_change`.
- `_running`/auto maximum can pick artefacts, so "max" marks are used for the main result.
- protocols.io page: only the abstract was readable (Steps not captured).

## 5. Problem Solving: checks run and results
**Dataset checks**: only version 1 exists. 433 recordings, 95 patients (50 F, 45 M; paper 540 samples, 108 patients, 60 M, 48 F, so the dataset has more women than the paper), human only. No duplicates (identical traces 0; same-event tuples 0; aligned-trace and within-recording checks clean). Pressure trace in 20 mmHg distensions median 21.6/21.1 mmHg, about 71 s above 5 mmHg; clock check: pressure step at comment in 97.9% against 17.0% with comments shifted 5 min. "max" marks 1076 of 1132, agree with automatic maximum (median 3 s, 0.05 uA/cm2). 306 of 328 tissues EFS-viable. Intervals between distensions 22/28/31 min. Region labels vs file names agree; recordings with two patients (ED120625268/FS86032994, MD1064/ED120269437, MD1040/FS85016833) show no provable mislabel. Pennsieve Discover search: no porcine dataset by these authors. PLOS page gave no data availability text.
**Findings to record (data)**:
 1. `data_missing`, major, `finding-missing-experiments`: no distension volumes, no recording marked with a filter (no comment, file name, legend or sheet), no 60 s distension below 10 mmHg (few at 10: 4 tissues incl. fast pump, 60: 2 tissues), no porcine recordings (in no archive found); the readme says 2-60 mmHg and filters are covered and "This dataset is complete".
 2. counts/sex differ (`finding-counts`), minor (433 is about 80% of 540, may be EFS responders; 50 female exceeds the paper's 48), kind other (about: data) or metadata_error.
 3. unit conflict µA (embedded LabChart header "UnitName= µA") against µA/cm² (Legend), 8% for 1.08 cm² (`finding-current-unit`), metadata_insufficient, major (rubric: small-factor scale).
 4. file format (`finding-file-format`): 35 of 433 files with extra header rows mid-data, clock restarts, or wrong/missing headers; 3 samples without a file named Legend (one is Tabelle1); minor, format_error.
 5. labels (`finding-labels`): 10 distensions labelled 20 mmHg with trace below 15 mmHg (one at -21.9), 22 number-only comments in 16 files, 12 pressure comments with no side, 56 of 1132 without max mark; minor.
 6. sample table (`finding-sample-table`): sub-ED120544080 dated 2020-09-15 but file names 2020-09-16; `sample experimental group` empty so treatments are only in comments; region labels in several spellings; minor.
**Findings about the paper (questions for authors)**: `methods_unavailable`: whether amplitudes include the Legend's drift correction (Methods do not mention it); which tissues/pairing were used for conotoxin (and which paired design per experiment), Shapiro basis; Dunn family in Fig 2A; which distension stands for a tissue distended repeatedly / n in Fig 3; possibly `paper_inconsistency` (abstract vs Results on TTX in ascending colon).

**Results and intended outcomes (A1; confirm against the unread rest of dev.txt and the executed notebook)**:
- human-response-outlasts-pressure: reproduced (serosal 19.8, peak 105.7 s, n=245; mucosal 8.3, 144.0 s, n=60).
- human-pser-peak-time: reproduced (109.2, 108.8, 101.8, 104.8 s; sigma alone 104.5).
- human-pmuc-peak-time: reproduced (143.7, 144.0, 139.5, 144.0).
- human-pser-duration: reproduced (700, 868, 600.2, 649; all in tolerance; reading b from onset rise B1 also; B2/B3 transverse fails under b only); end from "Integral end" mark (deviation: the depositors' mark replaces the missing threshold).
- human-pmuc-duration: reproduced (754.5, 705.8, 519.0, 587.9).
- fig2a-pser-larger-than-pmuc: reproduced (p 0.012, 0.0037, 1.7e-6 A1 B1; drift-corrected also; A2 fails in sigma/rectum p 0.17); rests on A1, documented by Legend; likely mark assumed for open A.
- fig2a-descending-no-difference: reproduced (13.0 vs 9.6, p=0.088, n 37 v 8).
- fig2a-transverse-largest: partially_reproduced, assumed (serosal, all six pairs = Prism default: asc adj p 0.077; three-pair family 0.039 would give reproduced; desc and sigma/rectum p<0.001; KW 9e-9; drift-corrected asc 0.40).
- fig3a-pressure-dependence: partially_reproduced, assumed B1 (medians 5.0 n=2 / 19.8 n=245 / 119.4 n=2; KW 0.011; 10v20 p=0.12, 10v60 p=0.008; B3 meets all criteria with 4.1/19.6/56.6, p 0.0024/0.0001).
- human-pressure-correlation: partially_reproduced (levels 10/20/50/60 only; level medians r=0.98 p=0.020; per-tissue r=0.45; B3 medians r=0.78 p=0.22; nothing below 10 mmHg).
- human-volume-correlation, human-volume-at-20-mmhg: blocked data_missing (no volume; response median about 19.8 can be mentioned).
- fig4a-human-reproducible: reproduced (ANOVA p 0.149, 0.161, 0.071, 0.094; n 7, 4, 9, 14; no Holm-Sidak < 0.05; A2 fails in some regions; Friedman 0.032 in descending and sigma/rectum).
- fig5a-human-cl-free: reproduced (n=18, 24.3 to 7.4, W p=1.5e-5, reductions 69.5/71.3/68.7/65.6).
- fig5a-human-cl-hco3-free: reproduced (n=21, 26.6 to 0.2, p=9.5e-7, 99%).
- fig6a-ttx-ascending: partially_reproduced, assumed D1 (n=12, 18.9 to 14.5, W p=0.034, t p=0.061 under D2; reductions 23.3/13.2/19.5/17.5; drift-corrected p 0.098 n=9; C2 p=0.003, 22-41%).
- fig6a-ttx-other-regions: reproduced (A1 C1 D1: transverse W 0.195 n=8; descending t 0.142 n=12; sigma/rectum W 1.0 n=21).
- human-pmuc-ttx-insensitive: reproduced (n=28, 12.0 vs 10.1, p=0.60; C2 0.073).
- fig7a-piroxicam-human: partially_reproduced (n=35, Friedman 0.0004, Dunn 0.0057/0.0038; reductions 0/17.5/32.6/14.4, not 42; mean-control and A2 not significant; medians 13.1, 13.1, 10.9), likely assumed.
- fig7a-piroxicam-ttx-human: not_reproduced (Dunn p=1.0; further reduction 16.8/4.4/7.9/-0.2%).
- human-pge2-ttx: reproduced (n=14 patients by C2, 91.6 vs 95.9, p=0.95).
- human-conotoxin: not_reproduced, assumed C1 (n=12, 15.9 to 14.2, t p=0.38, reductions 10.3/12.0/12.9/5.4; C2 n=11 p=0.015, 28-34% would be partial).
- human-neostigmine: reproduced, assumed (n=20, 12.9 to 22.8, Friedman 0.0045, Dunn 0.013/0.009; drift-corrected 0.12, not significant).
- human-neostigmine-ttx: not_reproduced, assumed (22.8 to 16.6, Dunn p=0.013; drift-corrected 0.081 would be reproduced).
- fig8a-filter-human: blocked data_missing (no recording marked with a filter; alternatively unlabelled).
- All 14 porcine claims blocked data_missing: porcine-response-time, fig2b-porcine-pmuc-larger, fig3b-porcine-pressure-dependence, species-same-pressure, species-comparable-60-and-20, porcine-volume-at-60-mmhg, porcine-volume-correlation, fig4b-porcine-reproducible, fig5b-porcine-cl, fig6b-porcine-ttx, fig7b-piroxicam-porcine, fig7b-piroxicam-ttx-porcine, porcine-pge2-ttx, fig8b-filter-porcine.

**Protocol points to report so far**: criterion readings that decide a claim vs readings that give different outcomes (Dunn family); no rule for claims only partly met when the "partially" condition of the criterion does not cover the case (fig3a); header asks SHA-256 of each file read (433 files), handled by checking every file against the manifest in the loader and printing hashes only for the sheets; dataset's own Legend as a method source is not in the protocol's order of sources; paper-side data with unlabelled condition (filter) sits between data_missing and metadata_insufficient; the claims file gives the unit etc.; the protocol does not say how to treat data-side units conflicts.

## 6. All user messages
- System/context reminders (git status; attribution: end commit messages with `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>`; PR line), then the main request. Its key text, preserved: "You are the author of a reproduction attempt in the reproduction registry... Follow docs/protocol.md exactly... Read it first, then README.md and docs/design.md for context. Look at the newest entry (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats, but do not read docs/pilot-notes.md or other attempts". "do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage". "Read the files of the pinned version ... anonymously from the public S3 bucket". "Do not download whole files to disk, and do not read keys without a versionId, which hold the latest version. Use a pinned published version of each dataset and record in the notebook header why you chose it." "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Do not commit or push: the workflow commits your changes." "Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52006929151". Date 2026-12-26." "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently: when the claims file does not give it, take it from the paper and cite the passage; where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper." "Your final message is a report with: (1)...(4)... Be concise." "Run every command in the foreground and wait for it to finish... Before a command that may take long, time it on a subset and estimate the whole". Time limits as in section 1.
- Organization instructions (system prompt) that apply: plain prose, no em dashes, no "rather", "genuinely", "delve", "actually", "worth noting", "That said"; no secrets or client data in public; check facts against sources; drafts never sent; they/them pronouns; do not put user/project details in requests to outside services.
- Security/sandbox constraints: stay within the sandbox, use `$TMPDIR`; do not set `dangerouslyDisableSandbox` unless a sandbox failure is evident; never stage or commit sandbox placeholders; treat downloaded data as untrusted.
- Dataviz skill text was loaded as a user turn (palette: blue #257de0, orange #f47230, aqua #00b894; render and look at figures; static images need no hover).

## 7. Pending Tasks
1. Read the rest of `$TMPDIR/dev.txt` (from the fig2a table on) and look at the `fig_*.png` figures.
2. Write `texts.json` (header with table of claims tested/blocked, version choice and reason, SHA-256 note; every "**Result: ...**" cell backed by printed numbers; blocked section; summary with the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."). Figures/tables all 38 claims.
3. Rebuild the notebook, write README.md (same sentence, which data checks were made, outcomes table) and `attempts/elfers-2023-01.yaml` (all 38 outcomes, deviations citing passages incl. two-sided tests, 10 s baseline, A1 choice; findings; provenance).
4. `python tools/entry.py all entries/elfers-2023`, read `executed/elfers-2023/`, confirm conclusions match numbers, then `python tools/entry.py handover entries/elfers-2023`.
5. Final report.

## 8. Current Work
I had just built the notebook (`build.py dev`) and run it on the cached reduction. The dev run finished in 10 s; the part of the output I read shows no error, and every claim cell up to fig2a gave the numbers above. I have not yet confirmed that the remaining cells ran without error (check the end of `dev.txt` for a traceback). The notebook in the entry currently holds TODO placeholders in the text cells. The full `entry.py all` run has not been done.

## 9. Optional Next Step
Read the rest of `$TMPDIR/dev.txt` and the figures, then write `texts.json`, the README and the attempt record, in line with the request: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/67797766-fc87-45d8-af88-fcfefa139b14.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/all.png"
}
```

Result: no output.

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
 "file_path": "claims/elfers-2023.yaml",
 "allow_large": true
}
```

```
1	# Claims for Elfers et al. (2023), "Distension evoked mucosal secretion in human and porcine colon in
2	# vitro", doi:10.1371/journal.pone.0282732, on SPARC:330.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-26, protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read: paper/10.1371-journal.pone.0282732.txt, the article as served by Europe PMC (PMC10101454,
8	# open access JATS, flattened), with the main text, Methods, Table 1 and figure legends. No PDF was
9	# supplied, so no figure was seen. The p-values and n that the paper prints only inside Figures 2 to 8
10	# are therefore not recorded here.
11	# Supplement: S1 Fig (photograph of a porcine intestine) and S1 and S2 Videos (distension with and
12	# without the filter), known from their legends only. No reported number rests on them. The text read
13	# has no data availability statement.
14	#
15	# Code read: the one item the paper links, doi:10.26275/4QVR-KWZQ (SPARC:68, version 1), file
16	# files/docs/pressure11.txt, the Arduino program of the syringe pump. It has no commit; it is pinned by
17	# the dataset version. It drives the pump to a set pressure, holds for a wait time typed in by the user,
18	# and returns. It holds no analysis and none of the experiments' settings, so it settles no detail below.
19	# Analysis was done in GraphPad Prism 9.0.0 (Methods, Statistical analysis); no analysis code is linked.
20	#
[... 762 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml; cat entries/fouke-2025/README.md; date -u
```

**Agent calls Bash**

```bash
cat $TMPDIR/build.py
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/67797766-fc87-45d8-af88-fcfefa139b14/tool-results/bajq8ivlm.txt

Preview (first 2KB):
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
[... 29 more lines not kept]
```

```
<persisted-output>
Output too large (40.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/67797766-fc87-45d8-af88-fcfefa139b14/tool-results/b5i1f2c0w.txt

Preview (first 2KB):
import json,sys,os
OUT='entries/elfers-2023/reproduce_elfers_2023.ipynb'
cells=[]
def md(s,tags=None): cells.append(('markdown',s.strip('\n'),tags))
def code(s,*tags): cells.append(('code',s.strip('\n'),list(tags)))
T=json.load(open(os.path.join(os.path.dirname(__file__),'texts.json'))) if os.path.exists(os.path.join(os.path.dirname(__file__),'texts.json')) else {}
def claim(cid,title,quote,method,src):
    md(f"## {title}\n\n`{cid}`. \"{quote}\"\n\n{method}")
    code(src,f"claim:{cid}")
    md(T.get(cid,"**Result: TODO.**"))

md(T.get('header','# header'))
code('''
import base64
import re
import time
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; wc -l build.py; sed -n '/fig7a-piroxicam-human/,/human-pge2-ttx/p' build.py; grep -n "def three_conditions" -A45 entries/elfers-2023/ussing.py; grep -n "def three\|def show_three\|def thr" -A40 build.py | head -80
```

```
558 build.py
claim('fig7a-piroxicam-human','Figure 7A: piroxicam',
 'addition of piroxicam significantly reduced Pser evoked secretion in both, human and porcine colon (Fig 7). The PG mediated response amounted to 42% and 52% in human and porcine colon, respectively',
 'Criterion: Friedman test over control, piroxicam, and piroxicam with TTX, then Dunn; adjusted p < 0.05 for control against piroxicam with a lower median, and a reduction within 4.2 points of 42%.',TR.lstrip('\n')+'''friedman_table("piroxicam", "piroxicam>TTX")
x = u.three_conditions(ser, "d_a1", "piroxicam", "piroxicam>TTX")
print("Exact A1, C1 reductions by piroxicam:", {k: round(v, 1) for k, v in reductions(x.control, x.treated).items()}, "| quartiles:", med(x.control), "->", med(x.treated), "->", med(x.second))
print("By region:", {r: f"{v.control.median():.1f} -> {v.treated.median():.1f} -> {v.second.median():.1f} (n = {len(v)})" for r, v in x.groupby("region4")})
print(f"Lower with piroxicam in {(x.treated < x.control).sum()} of {len(x)} tissues")
by_patient(x)
fig, axes = plt.subplots(1, 2, figsize=(8, 3), constrained_layout=True)
paired_plot(axes[0], x, ["control", "treated", "second"], ["control", "piroxicam", "+ TTX"], "Piroxicam")
paired_plot(axes[1], u.three_conditions(ser, "d_a1", "neostigmine:1µm", "neostigmine:1µm>TTX"), ["control", "treated", "second"],
            ["control", "neostigmine", "+ TTX"], "Neostigmine")
plt.show()''')
claim('fig7a-piroxicam-ttx-human','Figure 7A: TTX after piroxicam',
 'In human colon, piroxicam unmasked a small but significant TTX sensitive response (Fig 7A) with a reduction by 18.6%',
 'Criterion: the same tests for piroxicam against piroxicam with TTX; adjusted p < 0.05 with a lower median and a reduction within 1.86 points of 18.6%, relative to the response in piroxicam or in points of the control response.','''
friedman_table("piroxicam", "piroxicam>TTX")
x = u.three_conditions(ser, "d_a1", "piroxicam", "piroxicam>TTX")
r1, r2, r3 = (reductions(x[a], 
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/fouke-2025/README.md; ls executed docs/../questions 2>/dev/null; python3 - <<'E'
t=open('attempts/fouke-2025-01.yaml').read()
i=t.index('- claim: stimulus-code-link'); print(t[i:i+5000]); j=t.index('\nfindings:'); print(t[j:j+4500])
E
grep -n "outcome\|TODO\|paper/" tools/entry.py | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "def friedman_table" -B2 -A32 build.py; grep -n "round(v, 1)" build.py | cut -c1-160; cat > ck.py <<'E'
import sys,pickle
sys.path.insert(0,'entries/elfers-2023')
E
head -c 1500 dev.py; grep -n "recs.pkl" *.py; grep -n "^ser\b\|^ser =" build.py; cat entries/elfers-2023/prismstats.py; grep -n "^AMPL" -A8 entries/elfers-2023/ussing.py; sed -n 270,325p entries/elfers-2023/ussing.py
```

```
460-    print(f"{r}: n = {len(v)}, {med(v.control)} against {med(v.treated)}, p = {stats.wilcoxon(v.control, v.treated).pvalue:.2f}")''')
461-TR='''
462:def friedman_table(first, second):
463-    """Friedman and Dunn over control, first and second treatment; families of all three pairs and of consecutive pairs."""
464-    out = []
465-    for name, col in A.items():
466-        for lab, x in (("C1", u.three_conditions(ser, col, first, second)), ("C1, mean control", u.three_conditions(ser, col, first, second, control="mean")),
467-                       ("C2", u.three_conditions(ser, col, first, second, "C2"))):
468-            v = x[["control", "treated", "second"]].to_numpy()
469-            p, three = dunn_friedman(v, [(0, 1), (0, 2), (1, 2)])
470-            _, two = dunn_friedman(v, [(0, 1), (1, 2)])
471-            r1, r2 = reductions(v[:, 0], v[:, 1]), reductions(v[:, 1], v[:, 2])
472-            r3 = reductions(v[:, 0], v[:, 2])
473-            out.append(dict(amplitude=name, pairing=lab, n=len(v), medians=" -> ".join(f"{m:.1f}" for m in np.median(v, 0)), Friedman=p, p12_three=three[0, 1],
474-                            p12_two=two[0, 1], p23_three=three[1, 2], p23_two=two[1, 2], first=" ".join(f"{q:.0f}" for q in r1.values()),
475-                            further=" ".join(f"{q:.0f}" for q in r2.values()), points=" ".join(f"{r3[k] - r1[k]:.0f}" for k in r1)))
476-    print(pd.DataFrame(out).to_string(index=False, float_format=lambda v: f"{v:.2g}"))
477-    print("p12: control against the first treatment, p23: first against second. first: reduction by the first treatment (%, E1 to E4);")
478-    print("further: reduction from the first to the second (%); points: the same in points of the control response")
479-
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
s=open('build.py').read()
s=s.replace('def friedman_table(first, second):','def friedman_table(first, second, target=None):')
s=s.replace('''first=" ".join(f"{q:.0f}" for q in r1.values()),
''','''first=" ".join(f"{q:.1f}" for q in r1.values()),
''')
s=s.replace('''further=" ".join(f"{q:.0f}" for q in r2.values()), points=" ".join(f"{r3[k] - r1[k]:.0f}" for k in r1)))''','''further=" ".join(f"{q:.1f}" for q in r2.values()), points=" ".join(f"{r3[k] - r1[k]:.1f}" for k in r1)))
            if target:
                value, tolerance = target
                out[-1]["within"] = ",".join(k for k, q in r1.items() if abs(q - value) <= tolerance)''')
s=s.replace('''\'''friedman_table("piroxicam", "piroxicam>TTX")
x = u.three''','''\'''friedman_table("piroxicam", "piroxicam>TTX", target=(42, 4.2))
x = u.three''')
s=s.replace('{k: round(v, 1) for k, v','{k: round(float(v), 1) for k, v').replace('{k: round(r3[k] - r1[k], 1)','{k: round(float(r3[k] - r1[k]), 1)')
open('build.py','w').write(s)
E
grep -c "target=(42" build.py; rm -f fig_*; python3 build.py dev && time v/bin/python dev.py > dev.txt; python3 - <<'E'
t=open('dev.txt').read(); i=t.index("######## ['claim:fig7a-piroxicam-human"); print(t[i:i+4200])
E
```

```
1

real	0m9.306s
user	0m9.233s
sys	0m0.323s
######## ['claim:fig7a-piroxicam-human']
         amplitude          pairing  n              medians  Friedman  p12_three  p12_two  p23_three  p23_two                   first                further                  points within
                A1               C1 35 13.1 -> 13.1 -> 10.9   0.00037     0.0057   0.0038          1        1     -0.0 17.5 32.6 14.4      16.8 4.4 7.9 -0.2        16.8 8.7 5.3 5.2       
                A1 C1, mean control 35 14.1 -> 13.1 -> 10.9      0.23        0.7     0.46          1        1      7.2 11.5 30.3 17.3      16.8 4.4 7.9 -0.2       15.6 17.2 5.5 4.8       
                A1               C2 31 20.2 -> 12.8 -> 10.6     0.004      0.023    0.015          1        1     36.6 50.0 37.6 34.4      17.1 4.4 7.4 -0.8        10.8 1.5 4.6 0.8       
                A2               C1 40    0.5 -> 1.4 -> 1.4      0.34       0.44     0.29          1     0.74 -162.8 25.3 106.4 133.3  -1.8 -4.9 -917.4 29.2      -4.9 7.9 58.4 -3.4       
                A2 C1, mean control 40    0.9 -> 1.4 -> 1.4      0.93          1        1          1        1   -65.1 39.9 105.6 38.8  -1.8 -4.9 -917.4 29.2       -3.1 1.6 51.7 8.2  E2,E4
                A2               C2 37    4.0 -> 1.1 -> 1.5    0.0088      0.011   0.0073          1        1   72.4 95.0 108.3 109.8 -36.4 -4.0 -358.7 36.0 -10.0 -15.5 29.7 -936.5       
A1 drift-corrected               C1 35 15.2 -> 13.2 -> 10.9   0.00037     0.0057   0.0038          1        1      12.8 22.0 33.5 6.5       17.3 3.1 9.4 2.0       15.1 6.1 6.3 14.7       
A1 drift-corrected C1, mean control 35 14.4 -> 13.2 -> 10.9       0.2       0.85     0.56          1     0.95      8.1 27.4 31.8 25.8       17.3 3.1 9.4 2.0      15.9 11.8 6.4 -0.3       
A1 drift-corrected               C2 30 23.3 -> 12.7 -> 10.9   0.00029     0.0024   0.0016          1        1     45.7 51.5 41.8 21.0       13.7 2.7 8.3 0.3         7.4 0.5 4.8 6.6  E1,E3
  A1 without marks               C1
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
t=open('dev.txt').read(); i=t.index("######## ['claim:fig2a-descending"); t=t[:i]; print(len(t)); print(t[:28000])
E
```

```
28157

######## []
433 recordings of 95 patients loaded in 1 s
SHA-256 of the sheets read:
   files/samples.xlsx 995118a86efc9cebbb4efd2397e73744104828515a88d9f7bee0fbeb10abc61d
   files/subjects.xlsx d62b711e70f144ec784395f63b051a777cf3392400312e270462d9d24a913ae0

######## ['sanity']
Samples per region (patients in brackets):
   {'ascending': '81 (19)', 'descending': '60 (12)', 'rectum': '9 (3)', 'sigma': '216 (47)', 'transverse': '67 (14)'}
Labels merged into these regions: {'Sigma': 211, 'Colon ascendens': 74, 'Colon transversum': 67, 'Colon descendens': 60, 'Colon asc.': 7, 'Sigma ': 5, 'Rektum': 5, 'Rectum': 4}
Patients: {'female': 50, 'male': 45} | species: ['Homo sapiens']
Paper: 540 samples of 108 patients, 60 male and 48 female

Sampling step (s) over all files: [0.1] (Legend: 0.1 s)
Length of the recordings: 2.1 to 7.8 h

Pump pressure during distensions labelled 20 mmHg, 60 s (Channel 8, above its level before):
         count  mean  std   min   25%   50%   75%   max
[... 364 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
t=open('dev.txt').read(); i=t.index("######## ['claim:fig2a-descending"); print(t[28000:i][:28000])
E
```

```
.1e-05
Plotted range, serosal: -11.2 to 106.1 uA/cm2 (whiskers reach the extremes)
Plotted range, mucosal: 0.7 to 73.1 uA/cm2 (whiskers reach the extremes)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 40,170p build.py
```

```
df = u.table(recs, samples)
    print(f"{len(recs)} recordings of {df.subject.nunique()} patients loaded in {time.time() - started:.0f} s")
    print("SHA-256 of the sheets read:")
    for p in ("files/samples.xlsx", "files/subjects.xlsx"):
        print("  ", p, base64.b64decode(files[p]["sha256"]).hex())
''')
md('''## Data check

What was loaded, and each description used by the analysis against the values.''')
code('''
print("Samples per region (patients in brackets):")
region = samples.assign(region=samples["sample anatomical location"].map(u.region)).groupby("region")
print("  ", {k: f"{len(g)} ({g['subject id'].nunique()})" for k, g in region})
print("Labels merged into these regions:", samples["sample anatomical location"].value_counts().to_dict())
print("Patients:", subjects.sex.value_counts().to_dict(), "| species:", subjects.species.unique().tolist())
print("Paper: 540 samples of 108 patients, 60 male and 48 female")

print("\\nSampling step (s) over all files:", sorted({round(r["step"], 3) for r in recs}), "(Legend: 0.1 s)")
hours = np.array([r["seconds"] for r in recs]) / 3600
print(f"Length of the recordings: {hours.min():.1f} to {hours.max():.1f} h")
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,281p entries/elfers-2023/ussing.py; cat entries/elfers-2023/entry.yaml
```

```
"""Load SPARC:330 (Ussing chamber recordings of human colon) and measure the responses to distension.

Every file is one tissue: short circuit current (Isc, "Channel 1" to "Channel 7", uA per cm2), pump
pressure ("Channel 8", mmHg) and typed comments, every 0.1 s. Files are streamed from the public bucket
at the pinned version, reduced to 1 s means as they load, and never written to disk.

Where each parameter comes from:

- Event marks. The Legend sheet deposited with each recording defines them: the comment that starts a
  stimulus, "max" (the maximum of the response, "amplitude is calculated als delta of uA at application
  start to maximum"), "corr" or "korr" (a point as long before the onset as the maximum is after it, whose
  drift to the onset is subtracted from the amplitude), and "Integral end" (the "end of secretion
  response", with "?" when estimated).
- A1, A2 (claims file, open A): Isc at the maximum, or at the end of the 60 s application, minus Isc before
  the onset. "Before" is the mean of the last 10 s, the claims file's standard choice.
- A1 uses the depositors' "max" mark for the time of the maximum. `d_a1auto` finds the maximum without it.
- d_a1corr is A1 with the drift correction of the Legend. The paper does not mention it, so it is
  a variant.
- Standard choices that cannot matter much: 1 s bins; Isc at a mark is the mean of the 3 s around it; A2 is
  the mean of seconds 55 to 60; the automatic maximum is taken on a 5 s running mean, up to the marked end or
[... 285 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > rd.py <<'E'
import sys; sys.path.insert(0,'entries/elfers-2023')
import ussing as u
f=u.manifest()
for p in f:
    if 'primary/sub-' not in p: print(p,f[p]['size'])
for p in f:
    if 'readme' in p.lower(): print(u.fetch(f[p])[:4000].decode(errors='replace'))
E
v/bin/python rd.py; sed -n 170,200p build.py; grep -n "blocked\|summary" build.py | tail; grep -n "Statistical analysis" -A12 paper/*0282732.txt | cut -c1-900 | head -40; ls papers/author-notes | grep -i elfers
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
s=open('build.py').read()
a='''print("Species:", subjects.species.unique().tolist())
\'\'\',"finding-missing-experiments")'''
assert a in s
s=s.replace(a,'''print("Species:", subjects.species.unique().tolist())
print("What the dataset's readme.md says:")
for sentence in re.split(r"(?<=[.])\\\\s+", u.fetch(files["readme.md"]).decode()):
    if re.search(r"filter|volume|mmHg|complete", sentence):
        print("  -", sentence)
\'\'\',"finding-missing-experiments")''')
open('build.py','w').write(s)
E
rm -f fig_*; python3 build.py dev && v/bin/python dev.py > dev.txt; grep -n -A12 "What the dataset's readme" dev.txt; tail -3 dev.txt
```

```
100:What the dataset's readme.md says:
101-  - Distension volume and pressure were precisely controlled by a custom injection system, and we used a pharmacological approach to identify ion channels and pathways that are involved in the secretory responses.
102-  - Reduction of distension by increasing compression via incorporation of filters showed that the pressure-induced secretory response is mediated primarily by distension rather than compression.
103-  - In addition, higher pressures of 2-60 mmHg also elicited higher secretory responses in human tissues.
104-  - **Completeness:** This dataset is complete.
105-  - **Primary vs derivative data:** Primary data is organized in folders by the subject ID and then sample ID and consists of tabular data showing secretion response of the tissue measured in µA/cm^2 and pressure in mmHg, stimulation of all channels are shown in .xlsx file format.
106-
107-######## ['finding-counts']
108-Dataset: 433 samples, 95 patients, 50 female, 45 male
109-Paper (Methods, Human tissue): 540 samples, 108 patients, 48 female, 60 male
110-
111-######## ['finding-current-unit']
112-files/primary/sub-FS85027578/sam-FS85027578-Ch2/sam-FS85027578_ch2-2019_07_16_FS85027578_Colontran.xlsx
further: reduction from the first to the second (%); points: the same in points of the control response
Neostigmine 22.8 [8.6/34.1], with TTX 16.6 [7.3/25.4] (paper 23.4, tolerance 9.35); lower with TTX in 15 of 20 tissues
By patient (A1, C1): second below treated in 14 of 17, Wilcoxon p = 0.00385
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  grep -n -i "abstract" -A4 paper/*0282732.txt | cut -c1-2500 | head -20; grep -n -o -i ".\{200\}still significant.\{200\}" paper/*0282732.txt; sed -n 87p paper/*0282732.txt | cut -c850-2500; grep -n -i "neostigmin\|conotoxin" paper/*0282732.txt | cut -c1-600 | head -12; python3 -c "import yaml;print(yaml.__version__)"; sed -n 300,480p tools/entry.py; ls docs/*.schema* schema* 2>/dev/null; ls papers/datasets/elfers-2023.yaml && cat papers/datasets/elfers-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

Now I'm writing the conclusions, README and attempt record from a single script, so the outcomes match in all three.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > gen.py <<'E'
import json, yaml, textwrap
R=''
NB='reproduce_elfers_2023.ipynb'
SENT=("A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the "
      "differences from the paper's method.")
claims=yaml.safe_load(open(R+'claims/elfers-2023.yaml'))['claims']
LAB={'reproduced':'Reproduced','partially_reproduced':'Partially reproduced','not_reproduced':'Not reproduced','blocked':'Blocked: data missing'}

# deviations shared by several claims
SIDED="The paper does not say whether its tests are one- or two-sided. Two-sided is a standard choice."
BASE="The value before the onset is the mean of the last 10 s. The paper gives no window (Methods, Statistical analysis, \"before and after serosal and mucosal pressure application\"), so this is a standard choice."
SAMPLE="The dataset holds 433 samples of 95 patients, where the paper used 540 samples of 108 patients."
VIAB="Viable tissues are those whose first drug-free electrical stimulation raised Isc (Methods, \"Only tissues exhibiting an EFS-induced increase in Isc\"). The paper gives no threshold; any increase counts. Three tissues that the comments say were turned have the sign of that response reversed."
MARK="The peak is read at the depositors' \"max\" mark, which the dataset's Legend sheets define. A maximum found without the marks is shown beside it."
def A1(why): return ("Assumed that the amplitude is the peak of Isc minus Isc before the onset (reading A1), without the drift correction that the dataset's Legend describes. The Methods give \"before and after\" only and do not mention a correction. "+why)
AMP=[BASE,MARK]
O={}
def add(cid,outcome,short,result,notes,dev=(),measured=None,assumed=False,blocked=None):
    O[cid]=dict(outcome=outcome,short=short,result=result,notes=notes,dev=list(dev),measured=measured,assumed=assumed,blocked=blocked)

add('human-response-outlasts-pressure','reproduced','Isc keeps rising after the pressure is released',
 "**Result: reproduced.** The median response is above zero and peaks after the 60 s of pressure on both sides: 19.8 uA/cm2 at 105.7 s for serosal pressure (245 tissues) and 8.3 uA/cm2 at 144.0 s for mucosal pressure (60 tissues). The peak is later than 60 s in 99% and 85% of tissues. The mean of a tissue's distensions (B2) and all distensions counted (B3) agree.",
 "Serosal pressure, n = 245, median 19.8 uA/cm2, peak at 105.7 s. Mucosal pressure, n = 60, median 8.3 uA/cm2, peak at 144.0 s. The peak falls after 60 s in 99% and 85% of tissues. B2 and B3 agree, and so does the maximum found without the marks (106.0 and 145.5 s).",
 [*AMP,VIAB,SAMPLE])
add('human-pser-peak-time','reproduced','Serosal response peaks at 105, 110, 102 and 108 s',
 "**Result: reproduced.** The medians are 109.2, 108.8, 101.8 and 104.8 s in ascending, transverse, descending and sigma/rectum, against 105, 110, 102 and 108 s. Sigma alone gives 104.5 s. Every reading of open B is within tolerance, with the marks and without them.",
 "Medians by B1 with n = 46, 42, 37 and 120 tissues. Sigma alone 104.5 s (n = 115). All readings of open B and of \"sigmoid\" are within tolerance, with and without the depositors' marks.",
 [MARK,VIAB,"\"Sigmoid\" may or may not include the rectum. Both readings are shown and both match; the pooled sigma/rectum group is given as measured."],[109.2,108.8,101.8,104.8])
add('human-pmuc-peak-time','reproduced','Mucosal response peaks at 143.5, 147, 139 and 150 s',
 "**Result: reproduced.** The medians are 143.7, 144.0, 139.5 and 144.0 s, against 143.5, 147, 139 and 150 s, and all readings of open B agree. Found without the depositors' marks, the transverse median is 184.0 s under B1, outside tolerance; the other three stay within it.",
 "Medians by B1 with n = 12, 11, 8 and 29 tissues. All readings of open B are within tolerance. With a maximum found without the marks, transverse under B1 is 184.0 s (tolerance 114 to 180 s) and all others are within tolerance.",
 [MARK,VIAB,"\"Sigmoid\" is read as sigma/rectum and as sigma alone (145.5 s); both match."],[143.7,144.0,139.5,144.0])
END="Assumed that the response ends at the depositors' \"Integral end\" mark, which the dataset's Legend defines as the end of the secretion response. The paper speaks of a return to basal Isc (Methods, \"to reach basal Isc values again\") and gives no threshold."
add('human-pser-duration','reproduced','Serosal response lasts 769, 973, 585 and 680 s',
 "**Result: reproduced, resting on the depositors' mark for the end of the response.** From pressure onset the medians are 700.0, 868.0, 600.2 and 649.0 s, against 769, 973, 585 and 680 s, all within tolerance. Counted from the first rise of Isc they are 673.0, 844.0, 577.2 and 627.0 s, also within tolerance under B1, while the transverse median falls outside it under B2 and B3 (795.3 and 776.5 s). At the marked end Isc is back at a median of 0.03 of the peak amplitude.",
 "Reading (a), from pressure onset, B1, n = 45, 43, 35 and 117. All four medians are within tolerance under B1, B2 and B3. Reading (b), from the first rise, gives 673.0, 844.0, 577.2 and 627.0 s under B1; transverse is outside tolerance under B2 and B3. Nine of 240 ends are marked as estimated, and leaving them out changes the medians by at most 16 s. \"Monophasic\" has no measure in the paper; the median trace has one peak.",
 [END,"The first rise in reading (b) is where the 5 s mean of Isc leaves the baseline by 3 SD and at least 0.3 uA/cm2. The paper gives no rule for it.",VIAB],[700.0,868.0,600.2,649.0],True)
add('human-pmuc-duration','reproduced','Mucosal response lasts 789, 707, 538 and 624 s',
 "**Result: reproduced, resting on the depositors' mark for the end of the response.** The medians are 754.5, 705.8, 519.0 and 587.9 s from pressure onset, against 789, 707, 538 and 624 s. All readings of the start and of open B are within tolerance.",
 "Reading (a), B1, n = 12, 11, 8 and 29. All readings are within tolerance. Three of 60 ends are marked as estimated. At the marked end Isc is at a median of 0.14 of the peak amplitude.",
 [END,VIAB],[754.5,705.8,519.0,587.9],True)
add('fig2a-pser-larger-than-pmuc','reproduced','Serosal pressure evokes more than mucosal in ascending, transverse and sigma/rectum',
 "**Result: reproduced, resting on the peak as the amplitude.** Serosal against mucosal medians are 25.8 and 9.0 (p = 0.012) in ascending, 39.7 and 9.6 (p = 0.0037) in transverse and 17.5 and 7.0 uA/cm2 (p = 1.7e-06) in sigma/rectum. One value per patient gives p = 0.015, 0.025 and 8.1e-05. With Isc at the end of the 60 s (A2) the difference holds in ascending and transverse and not in sigma/rectum (p = 0.17).",
 "Mann-Whitney, A1 and B1, n = 46 against 12, 42 against 11 and 120 against 29. B2, B3 and the drift-corrected amplitude agree in all three regions. Under A2 sigma/rectum has p = 0.17, 0.76 and 0.43 (B1, B2, B3), which would be partially reproduced.",
 ["Assumed that the amplitude is the peak response (reading A1), which the Results' \"peak response\" and the dataset's Legend both support. The end of the 60 s (A2) gives another outcome.",SIDED,BASE,MARK,VIAB],None,True)
add('fig2a-descending-no-difference','reproduced','No difference between the sides in descending colon',
 "**Result: reproduced.** The medians are 13.0 (37 tissues) and 9.6 uA/cm2 (8 tissues), p = 0.088. The mucosal group is small, so the test could miss a difference of this size. Only one of the readings shown finds a difference (A2 with all distensions counted, p = 0.014, mucosal larger).",
 "Mann-Whitney, A1 and B1, 13.0 [8.3/20.3] against 9.6 [5.2/13.4] uA/cm2, n = 37 against 8, p = 0.088. A2 with B3 gives p = 0.014 with the mucosal response larger; every other reading has p of 0.065 or more. The dataset has 8 viable mucosal tissues in this region.",
 [SIDED,*AMP,VIAB])
add('fig2a-transverse-largest','partially_reproduced','The response is largest in transverse colon',
 "**Result: partially reproduced.** The regions differ (Kruskal-Wallis p = 9e-09) and transverse has the largest median, 39.7 uA/cm2, against 25.8 in ascending, 13.0 in descending and 17.5 in sigma/rectum. Dunn's test over all six pairs separates transverse from descending (3.2e-07) and sigma/rectum (3e-07) and not from ascending (0.077). With a family of three pairs ascending has p = 0.039, and the claim would be reproduced; with the drift-corrected amplitude it has 0.45 or 0.22. The medians in ascending and transverse are larger than in descending and sigma/rectum, as the abstract says.",
 "Serosal responses, A1, B1, all six pairs, n = 46, 42, 37 and 120. Ascending against transverse has adjusted p = 0.077 over six pairs and 0.039 over three. Counting all distensions (B3) gives 0.0036. The drift-corrected amplitude gives 0.45 (six pairs) and 0.22 (three). Sides pooled give 0.23 and 0.12. One value per patient, ascending against transverse p = 0.37.",
 ["Assumed that Dunn's test covers all six pairs of regions, which is what comparing every column with every other gives in Prism. The legend does not give the family; three pairs with transverse would give reproduced.",
  "Assumed that the test is on the serosal responses (reading a), the paper's standard human stimulus.",A1("With it, transverse and ascending do not differ under B1 or B2."),SIDED,VIAB],None,True)
add('fig3a-pressure-dependence','partially_reproduced','Response grows over 10, 20 and 60 mmHg (4.9, 18.8, 69.9 uA/cm2)',
 "**Result: partially reproduced.** The medians rise from 5.0 (10 mmHg) to 19.8 (20 mmHg) and 119.4 uA/cm2 (60 mmHg), Kruskal-Wallis p = 0.011, but only two viable tissues were tested at 10 mmHg and two at 60 mmHg. With one value per tissue, 60 against 10 mmHg is significant (0.0078), 20 against 10 mmHg is not (0.12), and the 60 mmHg median is above the paper's range. Counting every distension (B3) gives 4.1, 19.6 and 56.6 uA/cm2 with p = 0.0024 and 0.00011, which meets every part of the criterion.",
 "A1, B1, n = 2, 245 and 2 tissues. 10 against 20 mmHg p = 0.12, 10 against 60 mmHg p = 0.0078, 20 against 60 mmHg p = 0.083. B3 (n = 5, 446 and 3 distensions) meets the whole criterion. The criterion's condition for a partial result (tests hold, a median does not) is not met under B1 either; the outcome is partial because the medians rise in order and one of the two tests holds.",
 ["Assumed that a tissue counts once, by its first distension (B1), as the paper says that n counts tissue preparations. Counting every distension gives reproduced.",
  "Reading (b), all tissues tested at each pressure. The dataset does not mark the tissues of the pressure series, and has two viable tissues at 10 mmHg and two at 60 mmHg.",SIDED,*AMP,VIAB],[5.0,19.8,119.4],True)
add('human-pressure-correlation','partially_reproduced','Response correlates with pressure (r = 0.99), from 2 mmHg up',
 "**Result: partially reproduced.** Over the four levels in the dataset (10, 20, 50 and 60 mmHg) the level medians correlate with pressure at r = 0.98, p = 0.020, and the level means at r = 0.98, p = 0.017. The lowest labelled pressure is 10 mmHg, so the lower part of the series and the responses at 2 mmHg cannot be tested, and three of the four levels rest on one or two tissues. One point per tissue and pressure gives r = 0.45.",
 "A1, B1, n = 2, 245, 1 and 2 tissues at 10, 20, 50 and 60 mmHg. (a) level medians r = 0.98, p = 0.020; (b) level means r = 0.98, p = 0.017; (c) per tissue r = 0.45, p = 6.3e-14. Under B3 reading (a) has r = 0.78, p = 0.22. The value of r meets the criterion, but the criterion asks for the series from 2 mmHg and nothing below 10 mmHg is in the dataset, so the claim is held to be shown only in part.",
 ["Pressure levels of 10, 20, 50 and 60 mmHg in place of the paper's series from 2 mmHg.","The outcome is lowered from reproduced because the lower part of the pressure series is missing.",*AMP,VIAB],0.98)
add('fig4a-human-reproducible','reproduced','Three distensions 30 min apart do not differ',
 "**Result: reproduced.** The repeated measures ANOVA has p = 0.15, 0.16, 0.071 and 0.094 in ascending, transverse, descending and sigma/rectum, and no Holm-Sidak comparison is below 0.05. The mean of the third distension differs from the first by -19%, +3%, +9% and -9%. The groups are small (7, 4, 9 and 14 tissues). A Friedman test gives p = 0.032 in both descending and sigma/rectum, and with Isc at the end of the 60 s (A2) transverse, descending and sigma/rectum differ.",
 "A1. ANOVA p = 0.15, 0.16, 0.071 and 0.094 with n = 7, 4, 9 and 14 tissues (5, 4, 6 and 13 patients); the smallest adjusted pairwise p is 0.09. Geisser-Greenhouse p from 0.10 to 0.19. Drift-corrected p from 0.074 to 0.31. A2 gives p = 0.0045, 0.033 and 0.015 in transverse, descending and sigma/rectum. Friedman p = 0.032 in descending and sigma/rectum.",
 ["No sphericity correction, as the claims file sets; the Geisser-Greenhouse result is shown.","The Holm-Sidak comparisons use the residual of the ANOVA. The paper does not say; it is what Prism does when sphericity is assumed.",*AMP,VIAB])
add('fig5a-human-cl-free','reproduced','Cl-free buffer reduces the response by 71%',
 "**Result: reproduced.** In 18 tissues the median falls from 24.3 to 7.4 uA/cm2 (Wilcoxon p = 1.53e-05). The reduction is 69.5% from the medians, 71.3% as the median of the pairs, 68.7% from the means and 65.6% as the mean of the pairs, against 71%. All are within tolerance.",
 "A1, C1, regions pooled, n = 18. Reductions E1 to E4 of 69.5, 71.3, 68.7 and 65.6%. A2 and C2 also meet the criterion under two or more readings of open E, and so does the drift-corrected amplitude.",
 [SIDED,"The paper does not say how the reduction is computed; four readings are shown and all are within tolerance. The first is given as measured.",*AMP,VIAB],69.5)
add('fig5a-human-cl-hco3-free','reproduced','Removing HCO3 as well reduces it more',
 "**Result: reproduced.** In 21 tissues the median falls from 26.6 to 0.2 uA/cm2 (Wilcoxon p = 9.54e-07), a reduction of 99.4%, against 69.5% in Cl-free buffer. The other three ways to compute the reduction give the same order. Back in Krebs solution the response returns to 17.4 uA/cm2.",
 "A1, C1, regions pooled, n = 21. Reductions of 99.4, 99.6, 99.1 and 102.0%, against 69.5, 71.3, 68.7 and 65.6% in Cl-free buffer. The response falls in every patient (21 of 21).",
 [SIDED,*AMP,VIAB])
add('fig6a-ttx-ascending','partially_reproduced','TTX reduces the response by about 27% in ascending colon',
 "**Result: partially reproduced.** In 12 tissues the median falls from 18.9 to 14.5 uA/cm2, Wilcoxon p = 0.034. The reduction is 23.3, 13.2, 19.5 or 17.5% depending on how it is computed, below the paper's 27% (tolerance 24.3 to 29.7%). The test depends on the choice: with the Shapiro-Wilk test on each condition a paired t test is used and gives p = 0.061. Against other tissues of the same patient the reduction is 22 to 41% (p = 0.0031), and with the drift-corrected amplitude p is 0.098 in 9 tissues.",
 "A1, C1, D1, n = 12 (9 patients). Wilcoxon p = 0.034, paired t test p = 0.061; lower in 9 of 12 tissues. C2 gives p = 0.0031 with reductions of 33.0, 41.3, 40.9 and 22.3% (n = 14). No combination of the readings the claims file names has both p < 0.05 and a reduction within tolerance. Using the mean of the drug-free distensions as control, which it does not name, gives p = 0.0034 and 29.5%.",
 ["Assumed that the Shapiro-Wilk test is run on the paired differences (D1), the quantity whose normality a paired t test needs. The Methods do not say. On each condition's values (D2) the t test is used and the effect is not significant.",
  A1("With it the result is not significant (p = 0.098, n = 9)."),"C1 (same tissue) and C2 (other tissue of the patient) are both shown and give the same outcome.",SIDED,BASE,VIAB],23.3,True)
add('fig6a-ttx-other-regions','reproduced','TTX has no significant effect in the other regions',
 "**Result: reproduced.** TTX does not change the response in transverse (30.9 to 27.9 uA/cm2, 8 tissues, p = 0.195), descending (14.4 to 11.9, 12 tissues, p = 0.142) or sigma/rectum (15.2 to 15.0, 21 tissues, p = 1). From the medians the reductions are 9.6, 17.4 and 1.5%, against the paper's 1.7, 17.1 and 6.7%. In descending colon the response was lower with TTX in only 4 of 12 tissues. No reading gives p below 0.05.",
 "A1, C1, D1. Wilcoxon p = 0.195 in transverse, paired t test p = 0.142 in descending, Wilcoxon p = 1 in sigma/rectum. Every reading of open A, C and D has p of 0.077 or more. The reductions vary with the reading of open E; only descending by E1 is within the paper's tolerance.",
 ["\"Sigmoid\" is read as the pooled sigma/rectum group.",SIDED,*AMP,VIAB],[9.6,17.4,1.5])
add('human-pmuc-ttx-insensitive','reproduced','The response to mucosal pressure is not changed by TTX',
 "**Result: reproduced.** In 28 tissues the median is 12.0 [8.1/17.0] before and 10.1 [5.7/16.7] uA/cm2 after TTX, Wilcoxon p = 0.598. The paper gives 11.8 [5.3/17.3] before TTX and p = 0.74. The response was lower with TTX in 15 of 28 tissues, and no region shows p below 0.05.",
 "A1, C1, regions pooled, n = 28 (27 patients). By region p is 1.00, 0.09, 0.62 and 0.89 with 5, 6, 4 and 13 tissues. C2 gives p = 0.073 (n = 15), and 0.029 when the maximum is found without the marks (n = 16).",
 [SIDED,*AMP,VIAB])
PAIR="Assumed that a tissue is compared with its own distension before the drug (C1), the first of the two designs the Methods name. They do not say which experiment used which."
add('fig7a-piroxicam-human','partially_reproduced','Piroxicam reduces the response by 42%',
 "**Result: partially reproduced.** In 35 tissues Dunn's test finds a lower response with piroxicam (Friedman p = 0.00037, adjusted p = 0.0057; lower in 26 of 35), but the size does not match. The median is 13.1 uA/cm2 both before and with piroxicam, and the other three ways to compute the reduction give 17.5, 32.6 and 14.4%, against 42%. Against other tissues of the same patient (C2) the median falls from 20.2 to 12.8 uA/cm2 with adjusted p = 0.023, and the reductions are 34.4 to 50.0%, none inside the tolerance of 37.8 to 46.2%. The drift-corrected amplitude under C2 does give reductions within it (45.7 and 41.8%). With the end of the 60 s (A2) and C1 there is no effect.",
 "A1, C1, n = 35 (26 patients). Reductions E1 to E4 of 0.0, 17.5, 32.6 and 14.4%. C2 (n = 31) gives 36.6, 50.0, 37.6 and 34.4% with adjusted p = 0.023 over three pairs and 0.015 over two. Drift-corrected with C2 (n = 30) gives 45.7, 51.5, 41.8 and 21.0% with p = 0.0024, which would be reproduced. Under C1 the group median is not lower with piroxicam, so the partial outcome there rests on the paired ranks; under C2 the median is lower. A2 with C1 gives adjusted p = 0.44.",
 [PAIR+" Both designs give the same outcome with A1.",A1("With it and the cross-chamber pairing the claim would be reproduced."),
  "Dunn's family is read as all three pairs and as consecutive pairs; both give the same outcome.",SIDED,BASE,VIAB],0.0,True)
add('fig7a-piroxicam-ttx-human','not_reproduced','After piroxicam, TTX reduces the response by a further 18.6%',
 "**Result: not reproduced.** TTX after piroxicam does not lower the response significantly (adjusted p = 1, 35 tissues, lower in 19). The median goes from 13.1 to 10.9 uA/cm2, 16.8%, close to the paper's 18.6%, but the median reduction of the pairs is 4.4% and their mean reduction is -0.2%. A Wilcoxon test on this pair alone gives p = 0.21. No reading of the amplitude, the pairing or the Dunn family gives p below 0.05.",
 "A1, C1, n = 35 (26 patients). Reductions relative to piroxicam of 16.8, 4.4, 7.9 and -0.2%; in points of the control response 16.8, 8.7, 5.3 and 5.2. The smallest adjusted p over all readings is 0.4. The reduction of the group medians is within tolerance of 18.6%, but the test does not hold.",
 [SIDED,"Both readings of the base of the 18.6% are shown.",*AMP,VIAB],16.8)
add('human-pge2-ttx','reproduced','TTX has no effect on PGE2 induced secretion',
 "**Result: reproduced.** In 14 patients the median response to PGE2 is 91.6 uA/cm2 without and 95.9 uA/cm2 with TTX, Wilcoxon p = 0.95. The paper gives 85.5 and 87.6 uA/cm2, n = 14, p = 0.86. Both medians are within tolerance.",
 "No tissue received PGE2 both without and with TTX, so pairs come from different tissues of the same patient (C2), as the criterion provides. n = 14 pairs, one per patient, median change +8.1 uA/cm2.",
 ["Judged on C2, as no tissue has both conditions.","The response is the peak of Isc after PGE2 minus Isc before it, as the criterion reads it.",SIDED,BASE,MARK],[91.6,95.9])
add('human-conotoxin','not_reproduced','Omega-conotoxin GVIA reduces the response by 15%',
 "**Result: not reproduced, resting on the pairing.** In 12 tissues, the paper's n, the median goes from 15.9 to 14.2 uA/cm2 (paper 15.3 to 13.1), and the paired t test gives p = 0.381 (paper 0.02). The reduction is 10.3, 12.0, 12.9 or 5.4%, against 15%. The response was lower in 8 of 12 tissues, and leaving out any one tissue gives p from 0.209 to 0.852. Against other tissues of the same patient (C2, 11 tissues) p is 0.015 with reductions of 28 to 34%, which would be partially reproduced.",
 "A1, C1, 500 nM, n = 12 tissues of 12 patients. Both medians are within the paper's tolerance; the test and the reduction are not. C2 gives 18.0 to 12.9 uA/cm2, p = 0.0154, reductions of 28.3, 33.8, 32.5 and 30.4%. With A2 the test holds (p = 0.011) and the medians (2.9 and 0.9 uA/cm2) do not match.",
 [PAIR+" With C1 the number of tissues is the paper's 12, and the medians are close to the paper's. C2 gives partially reproduced.",
  "Assumed that the amplitude is the peak response (A1). A2 gives partially reproduced.",SIDED,BASE,MARK,VIAB],[15.9,14.2,10.3],True)
add('human-neostigmine','reproduced','Neostigmine enhances the response (15.4 to 21.9 uA/cm2)',
 "**Result: reproduced, resting on the amplitude and the pairing.** In 20 tissues the median rises from 12.9 to 22.8 uA/cm2 with neostigmine (Friedman p = 0.0045, Dunn p = 0.013 over three pairs and 0.0089 over two), higher in 17 of 20 tissues. The paper gives 15.4 and 21.9 uA/cm2, n = 19, p = 0.04. With the drift-corrected amplitude Dunn's p is 0.12, and against other tissues of the same patient (16 tissues) it is 1.",
 "A1, C1, 1 uM, n = 20 (17 patients). Both medians are within tolerance. The drift-corrected amplitude gives 12.3 to 22.4 uA/cm2 with p = 0.12 (three pairs) and 0.08 (two), C2 gives p = 1, and A2 gives p = 0.10.",
 [PAIR+" C2 gives not reproduced.",A1("With it Dunn's test is not significant (p = 0.12), and the outcome would be not reproduced."),SIDED,BASE,VIAB],[12.9,22.8],True)
add('human-neostigmine-ttx','not_reproduced','TTX does not affect the neostigmine-enhanced response',
 "**Result: not reproduced, resting on the amplitude.** With TTX the median falls from 22.8 to 16.6 uA/cm2, Dunn p = 0.013, lower in 15 of 20 tissues, so the paper's test finds an effect where the paper reports none. The median with TTX is within tolerance of the paper's 23.4 uA/cm2 (9.35). With the drift-corrected amplitude p is 0.081, and against other tissues of the same patient for the control 0.23; both would be reproduced.",
 "A1, C1, all three pairs, n = 20 (17 patients). Reductions of 27, 24, 34 and 21% by E1 to E4. A Wilcoxon test over patients gives p = 0.0039. Drift-corrected p = 0.081 over three pairs and 0.054 over two. The conclusion is close to the threshold and depends on the amplitude.",
 [A1("With it Dunn's test has p = 0.081, and the outcome would be reproduced."),SIDED,BASE,VIAB],16.6,True)

PORC="The dataset holds human tissue only: all 95 subjects are Homo sapiens and no file or comment names porcine tissue. The paper names no archive for the porcine data, and a search of the SPARC/Pennsieve catalogue found no porcine dataset by its authors."
VOL="No recording holds the injected volume. The columns are time, Isc, pressure and comments, and no comment names a volume."
add('human-volume-correlation','blocked','Response correlates with distension volume',None,VOL,blocked='data_missing')
add('human-volume-at-20-mmhg','blocked','20 mmHg takes 290 ul and evokes 18.7 uA/cm2',None,VOL+" The median response at 20 mmHg over all viable tissues is 19.8 uA/cm2, within the claim's tolerance, but the claim is about tissues with a recorded volume.",blocked='data_missing')
add('fig8a-filter-human','blocked','A filter that prevents distension reduces the response by 89%',None,"No comment, file name or column names a filter. If filter recordings are among the files they are not marked, so they cannot be found. The dataset's description reports a filter result.",blocked='data_missing')
PS={'porcine-response-time':'Porcine response peaks at 48 s','fig2b-porcine-pmuc-larger':'Porcine mucosal response larger than serosal','fig3b-porcine-pressure-dependence':'Porcine response larger at 60 than at 20 mmHg',
'species-same-pressure':'Porcine response smaller than human at the same pressure','species-comparable-60-and-20':'Porcine at 60 mmHg comparable to human at 20 mmHg','porcine-volume-at-60-mmhg':'Porcine volume at 60 mmHg',
'porcine-volume-correlation':'Porcine response correlates with volume','fig4b-porcine-reproducible':'Porcine distensions reproducible','fig5b-porcine-cl':'Cl-free buffer, porcine','fig6b-porcine-ttx':'TTX, porcine',
'fig7b-piroxicam-porcine':'Piroxicam, porcine','fig7b-piroxicam-ttx-porcine':'Piroxicam with TTX, porcine','porcine-pge2-ttx':'PGE2 and TTX, porcine','fig8b-filter-porcine':'Filter, porcine'}
for k,v in PS.items(): add(k,'blocked',v,None,PORC,blocked='data_missing')
ids=[c['id'] for c in claims]; assert set(ids)==set(O),set(ids)^set(O)
from collections import Counter
cnt=Counter(o['outcome'] for o in O.values()); print(cnt)
nb=lambda k: f"{cnt[k]}"
def table(star=True):
    rows=["| Claim | Outcome |","|---|---|"]
    for i in ids:
        if O[i]['outcome']!='blocked': rows.append(f"| {O[i]['short']} (`{i}`) | {LAB[O[i]['outcome']]}{', on an assumption' if O[i]['assumed'] else ''} |")
    rows.append("| Distension volume in human colon (`human-volume-correlation`, `human-volume-at-20-mmhg`) | Blocked: data missing |")
    rows.append("| Filter in human colon (`fig8a-filter-human`) | Blocked: data missing |")
    rows.append("| Porcine colon, 14 claims | Blocked: data missing |")
    return "\n".join(rows)
T={i:O[i]['result'] for i in ids if O[i]['result']}
T['header']=f"""# Distension evoked secretion in human colon (Elfers et al. 2023)

Tests the findings of Elfers et al. (2023), "Distension evoked mucosal secretion in human and porcine colon in vitro",
[doi:10.1371/journal.pone.0282732](https://doi.org/10.1371/journal.pone.0282732), on SPARC dataset 330, version 1
([doi:10.26275/pa9i-likc](https://doi.org/10.26275/pa9i-likc)).

- **Version.** The text read names no dataset version. Version 1 is the only published version.
- **Claims.** From `claims/elfers-2023.yaml`, written from the article as served by Europe PMC (PMC10101454): main text, Methods,
  Table 1 and legends, without the PDF or the figures.
- **Data.** Every file is streamed from the public bucket at its version id. The SHA-256 of every one of the 433 recordings and of
  the sheets is checked against the manifest of the version as it loads, and a mismatch stops the notebook.
- **Tested.** {len(T)-0} of 38 claims. The other {cnt['blocked']} are blocked, as the dataset has no porcine recordings, no distension volumes and
  no recording marked as made with a filter.

| Claim | |
|---|---|
""".replace("- **Version.**","- Version.").replace("- **Claims.**","- Claims.").replace("- **Data.**","- Data.").replace("- **Tested.**","- Tested.")+"\n".join(f"| `{i}` | {'blocked, data missing' if O[i]['outcome']=='blocked' else 'tested'} |" for i in ids)
T['blocked']=f"""## Blocked claims

All 17 are blocked because the data are missing (`finding-missing-experiments` above).

- Porcine colon, 14 claims ({', '.join(f'`{k}`' for k in PS)}). All subjects are human, and no comment names porcine tissue. The paper names no
  archive for the porcine data. A search of the SPARC catalogue, not run here, found no porcine dataset by the authors.
- Distension volume, 2 claims (`human-volume-correlation`, `human-volume-at-20-mmhg`). No column or comment holds a volume.
- Filter, 1 claim (`fig8a-filter-human`). No comment or file name marks a recording as made with a filter."""
T['summary']=f"""## Summary

{table()}

{SENT}

Of the 23 claims tested, {cnt['reproduced']} are reproduced, {cnt['partially_reproduced']} partially and {cnt['not_reproduced']} not. "On an assumption" marks an outcome that
another defensible reading of the paper's method would change, or that rests on a mark in place of a rule the paper does not give.

Differences from the paper's method:

- The dataset holds 433 samples of 95 patients; the paper used 540 of 108.
- The amplitude is Isc at the depositors' "max" mark minus the mean of the 10 s before the onset. The Legend sheets also describe
  a drift correction that the Methods do not mention. With it, the enhancement by neostigmine is not significant, the effect of TTX after
  neostigmine is not either, and TTX in ascending colon has p = 0.098.
- The end of a response is the depositors' "Integral end" mark, as the paper gives no threshold.
- A tissue is compared with its own last distension before a drug. The Methods also allow another tissue of the same patient, which changes the
  outcome for omega-conotoxin and neostigmine.
- Tests are two-sided.

Found about the dataset:

- It has no porcine recordings, no distension volumes, no 60 s distension below 10 mmHg and no recording marked with a filter, while its readme
  mentions filters and pressures of 2 to 60 mmHg and says that it is complete.
- It has 50 female and 45 male patients, where the paper has 48 and 60.
- One recording's embedded header gives Isc in µA, and the Legend sheets give µA/cm2, an 8% difference for a 1.08 cm2 chamber.
- 35 of 433 files have extra header rows, a clock that restarts or a wrong header, and three samples have no file named Legend.
- Ten distensions labelled 20 mmHg have a pressure trace below 15 mmHg, one of them at -21.9 mmHg.
- Treatments are only in free-text comments; the column for the experimental group is empty."""
json.dump(T,open('texts.json','w'),ensure_ascii=False)

readme=f"""# Elfers et al. (2023) from SPARC dataset 330

Tests the findings of [Elfers et al. (2023)](https://doi.org/10.1371/journal.pone.0282732) on
[SPARC:330, version 1](https://doi.org/10.26275/pa9i-likc), which holds Ussing chamber recordings of 433 human colon
samples from 95 patients. The paper's porcine recordings, distension volumes and filter experiments are not in it.

{table()}

{SENT}

"On an assumption" marks an outcome that rests on a method detail the paper leaves open. The two that matter most are
whether the amplitude is corrected for drift, as the dataset's Legend sheets describe and the Methods do not, and whether a drug is
compared with the same tissue or with another tissue of the same patient. The notebook shows every reading. The attempt record,
with the reasons and the questions for the paper's authors, is [`attempts/elfers-2023-01.yaml`](../../attempts/elfers-2023-01.yaml).

Data checks made in the notebook:

- counts of samples, patients, regions and sexes against the paper;
- the sampling step, and the pressure channel against the labelled pressure and duration;
- the clock of the comments against the pressure steps, with the comments shifted as a control;
- the depositors' "max" marks against a maximum found without them;
- electrical stimulation responses (viability), the interval between distensions, and recordings deposited twice (none found);
- every file's SHA-256 against the manifest.

Files:

- `{NB}`: the analysis. It takes about four minutes, most of it streaming the files.
- `ussing.py`: loads the recordings, turns their comments into stimuli and treatments, and measures the responses. Other notebooks
  on this dataset can import it.
- `prismstats.py`: Dunn's test after Kruskal-Wallis and Friedman tests, the repeated measures ANOVA with Holm-Sidak, and the paired
  tests, as the paper's software computes them.
"""
open(R+'entries/elfers-2023/README.md','w').write(readme)

F=[]
def fd(kind,statement,sev=None,cell=None,about=None):
    d=dict(kind=kind)
    if about: d['about']=about
    if sev: d['severity']=sev
    if cell: d['notebook']=NB; d['output']=cell
    d['statement']=statement; F.append(d)
fd('data_missing',"The dataset lacks several of the paper's experiments. It has no distension volumes, no 60 s distension labelled below 10 mmHg, few at other pressures than 20 mmHg (tissues, viable or not, 4 at 10, 9 at 50 and 2 at 60 mmHg), no recording marked as made with a filter, and no porcine recordings. Its readme describes controlled volumes, filters and pressures of 2 to 60 mmHg, and says \"This dataset is complete\". The filter recordings may be present without a label. 17 of the paper's 38 claims cannot be tested.",'major','finding-missing-experiments')
fd('other',"The dataset holds 433 samples of 95 patients, 50 female and 45 male. The paper reports 540 samples of 108 patients, 48 female and 60 male. The files say nothing about which samples were left out, and the dataset has more female patients than the paper, so it is not a subset of the paper's patients as described, or a count or a sex is wrong in one of the two.",'minor','finding-counts','data')
fd('metadata_insufficient',"The unit of Isc is given in two ways. The Legend sheets and the readme say µA/cm2, while the acquisition header left inside a recording (sam-FS85027578-Ch2) says µA. For the 1.08 cm2 chamber the two differ by 8%, too little to tell from the values.",'major','finding-current-unit')
fd('format_error',"35 of the 433 recordings do not follow the common layout. Most have nine or more header rows of a second acquisition block among the samples and a clock that restarts there; one lacks the header of its pressure column and one has an acquisition header in place of the time header. Three samples have no file named Legend (sam-ED119522927-Ch7, sam-FS85026756-Ch5, sam-MD1085-Ch7).",'minor','finding-file-format')
fd('metadata_error',"Some event comments do not fit the recordings. Ten distensions labelled 20 mmHg have a pressure trace below 15 mmHg (2.0, 5.7 and -21.9 mmHg in the clearest cases), 22 comments in 16 files hold only an event number, 12 pressure comments give no side, and 56 of 1132 distensions at 20 mmHg have no \"max\" mark.",'minor','finding-labels')
fd('metadata_insufficient',"samples.xlsx does not say which treatment a sample received; its column for the experimental group is empty, and treatments can be read only from free-text comments with varying spelling. Regions are spelled in several ways (\"Colon ascendens\" and \"Colon asc.\", \"Rektum\" and \"Rectum\"). The seven samples of sub-ED120544080 are dated 2020-09-15 in the sheet and 2020-09-16 in their file names.",'minor','finding-sample-table')
fd('methods_unavailable',"Question for the authors. Were the reported amplitudes corrected for baseline drift? The dataset's Legend describes a \"corr\" point whose drift is subtracted from the amplitude; the Methods give the difference of Isc \"before and after\" pressure application and mention no correction. This attempt used the uncorrected peak. With the correction the effect of neostigmine (p = 0.12) and of TTX after neostigmine (p = 0.081) are not significant, TTX in ascending colon has p = 0.098, and transverse and ascending colon do not differ (p = 0.45).")
fd('methods_unavailable',"Question for the authors. Which drug experiments compared a tissue with itself before the drug, and which compared tissues of the same patient in different chambers? The Methods allow both. This attempt compared a tissue with itself. The other design changes the outcome for omega-conotoxin (p = 0.015 in place of 0.38) and neostigmine (p = 1 in place of 0.013), and brings the piroxicam reduction near the paper's 42%.")
fd('methods_unavailable',"Question for the authors. For paired data, was the Shapiro-Wilk test run on the differences or on each condition? The Methods do not say. It decides between the Wilcoxon test (p = 0.034) and the paired t test (p = 0.061) for TTX in ascending colon. This attempt tested the differences.")
fd('methods_unavailable',"Question for the authors. In Figure 2A, was the comparison of regions made on the serosal responses, and did Dunn's test cover all six pairs or only the three with transverse colon? The legend does not say. Transverse against ascending has p = 0.077 over six pairs, which this attempt used, and 0.039 over three.")
fd('methods_unavailable',"Question for the authors. How does a tissue distended more than once enter a comparison, and how many tissues are behind Figure 3A? The paper says that n counts preparations and gives no n for the figure. This attempt used each tissue's first distension, and 20 against 10 mmHg is not significant (p = 0.12, two tissues at 10 mmHg); with every distension counted it is (p = 0.0024).")
fd('methods_unavailable',"Question for the authors. What rule set the end of a response? The paper gives durations and no threshold for the return to basal Isc. This attempt used the \"Integral end\" marks of the dataset, which give durations within tolerance of the paper's.")
fd('paper_inconsistency',"The abstract says that TTX sensitivity in human colon appeared only after piroxicam, while the Results report a significant TTX sensitive component of about 27% in ascending colon without piroxicam.")
rec=dict(schema_version=3,id='elfers-2023-01',datasets=[dict(archive='sparc',id='330',version='1',doi='10.26275/pa9i-likc',relation='primary')],
 paper='doi:10.1371/journal.pone.0282732',date='2026-12-26',entry='elfers-2023',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),
  runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52006929151')),outcomes=[],findings=F)
for i in ids:
    o=O[i]; d=dict(claim=i,outcome=o['outcome'])
    if o['blocked']: d['blocked_by']=o['blocked']
    else: d['notebook']=NB; d['output']='claim:'+i
    if o['assumed']: d['assumed']=True
    if o['measured'] is not None: d['measured']=o['measured']
    d['notes']=o['notes']
    if o['dev']: d['deviations']=o['dev']
    rec['outcomes'].append(d)
import datetime; rec['date']=datetime.date(2026,12,26)
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a: True
open(R+'attempts/elfers-2023-01.yaml','w').write(yaml.dump(rec,Dumper=D,sort_keys=False,allow_unicode=True,width=100))
import re
for n,t in [('json',json.dumps(T,ensure_ascii=False)),('readme',readme),('yaml',yaml.dump(rec,allow_unicode=True))]:
    print(n,re.findall(r"—|\brather\b|\bactually\b|\bgenuinely\b",t))
E
python3 gen.py && sed -n 9p paper/*0282732.txt | cut -c600-1800 && python3 build.py && cd  && python tools/entry.py check entries/elfers-2023; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file has 39 claims, not 38: 22 tested and 17 blocked. The hard-coded counts were wrong, so I'm computing them now, then doing the full clean run.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/of 38 claims/of {len(ids)} claims/; s/Of the 23 claims tested/Of the {len(ids)-cnt["blocked"]} claims tested/; s/All 17 are blocked/All {cnt["blocked"]} are blocked/; s/17 of the paper'"'"'s 38 claims/17 of the 39 claims read from the paper/' gen.py; grep -n '38 claims\|23 claims\|Of the {len' gen.py; python3 gen.py && python3 build.py && cd  && grep -c TODO entries/elfers-2023/reproduce_elfers_2023.ipynb; time python tools/entry.py all entries/elfers-2023 2>&1 | tail -15; ls -la executed/elfers-2023
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/chk.py <<'E'
import nbformat,re,yaml,os,base64
nb=nbformat.read('executed/elfers-2023/reproduce_elfers_2023.ipynb',4)
rec=yaml.safe_load(open('attempts/elfers-2023-01.yaml'))
dev=open(os.environ['TMPDIR']+'/dev.txt').read()
out={};res={};last=None;alltext='';n=0
for c in nb.cells:
    if c.cell_type=='code':
        t=''.join(o.get('text','') for o in c.outputs if o.output_type=='stream')
        for o in c.outputs:
            if o.output_type=='stream' and o.name=='stderr': print('STDERR',o.text[:300])
        miss=[l for l in t.splitlines() if l.strip() and l not in dev]
        if miss: print('differs from dev:',miss[:3])
        alltext+=t
        for tag in c.metadata.get('tags',[]): out[tag]=out.get(tag,'')+t; last=tag
    elif c.source.startswith('**Result'): res[last]=c.source
norm=lambda s:set(re.findall(r'\d+\.?\d*(?:e-\d+)?',s))
def bad(text,t):
    have=norm(t); vals=[float(x) for x in have]
    r=[]
    for x in re.findall(r'\d+\.?\d*(?:e-\d+)?',text):
        if x in have: continue
        d=len(x.split('.')[1]) if '.' in x and 'e' not in x else 0
        f=float(x)
        if any(abs(v-f)<=0.5*10**-d*1.001 or ('e' in x and abs(v-f)<.06*f) for v in vals): continue
        r.append(x)
    return r
for o in rec['outcomes']:
    k='claim:'+o['claim']
    if k in out:
        print(o['claim'],'| result',bad(res[k],out[k]),'| notes',bad(o['notes'],out[k]))
E
$TMPDIR/v/bin/python $TMPDIR/chk.py 2>&1 || executed/elfers-2023/.venv/bin/python $TMPDIR/chk.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/chk.py", line 1, in <module>
    import nbformat,re,yaml,os,base64
ModuleNotFoundError: No module named 'nbformat'
Traceback (most recent call last):
  File "/tmp/claude-1001/chk.py", line 1, in <module>
    import nbformat,re,yaml,os,base64
ModuleNotFoundError: No module named 'yaml'
```

**Agent calls Bash**

```bash
cd  time python tools/entry.py handover entries/elfers-2023; ls executed/elfers-2023/handover; git status --short; sed -n 1,60p attempts/elfers-2023-01.yaml
```

```
wrote executed/elfers-2023/handover

real	0m40.153s
user	0m40.054s
sys	0m0.097s
elfers-2023.yaml
prismstats.py
reproduce_elfers_2023.ipynb
ussing.py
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
?? attempts/elfers-2023-01.yaml
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/chk.py; ls -ld scripts; cp executed/elfers-2023/reproduce_elfers_2023.ipynb $TMPDIR/full.ipynb
```

```
differs from dev: ['433 recordings of 95 patients loaded in 110 s']
human-response-outlasts-pressure | result [] | notes []
human-pser-peak-time | result [] | notes []
human-pmuc-peak-time | result [] | notes ['114']
human-pser-duration | result [] | notes ['16']
human-pmuc-duration | result [] | notes []
fig2a-pser-larger-than-pmuc | result ['60'] | notes []
fig2a-descending-no-difference | result [] | notes []
fig2a-transverse-largest | result [] | notes []
fig3a-pressure-dependence | result [] | notes []
human-pressure-correlation | result [] | notes []
fig4a-human-reproducible | result ['60'] | notes []
fig5a-human-cl-free | result [] | notes []
fig5a-human-cl-hco3-free | result [] | notes []
fig6a-ttx-ascending | result ['24.3', '29.7'] | notes []
fig6a-ttx-other-regions | result ['0.05'] | notes []
human-pmuc-ttx-insensitive | result ['11.8', '17.3', '0.74', '0.05'] | notes []
fig7a-piroxicam-human | result ['37.8', '46.2', '60'] | notes []
fig7a-piroxicam-ttx-human | result ['18.6', '0.05'] | notes ['18.6']
human-pge2-ttx | result ['0.86'] | notes []
[... 4 more lines not kept]
```

**Agent**

I finished Author steps 1 to 6 for elfers-2023. `entry.py all` passes with 0 errors, and the notebook ran from a clean environment in 127 s. Of 39 claims, 14 are reproduced, 5 partially reproduced, 3 not reproduced and 17 blocked. The handover is in `executed/elfers-2023/handover/`, and nothing is committed.

## 1. Outcomes

"Assumed" means the outcome rests on a method detail the paper leaves open.

| Claim | Outcome | Key numbers |
|---|---|---|
| human-response-outlasts-pressure | reproduced | peaks at 105.7 s (serosal) and 144.0 s (mucosal) |
| human-pser-peak-time | reproduced | 109.2, 108.8, 101.8, 104.8 s |
| human-pmuc-peak-time | reproduced | 143.7, 144.0, 139.5, 144.0 s |
| human-pser-duration | reproduced, assumed | 700, 868, 600, 649 s |
| human-pmuc-duration | reproduced, assumed | 754.5, 705.8, 519, 587.9 s |
| fig2a-pser-larger-than-pmuc | reproduced, assumed | p = 0.012, 0.0037, 1.7e-6 |
| fig2a-descending-no-difference | reproduced | p = 0.088, only 8 mucosal tissues |
| fig2a-transverse-largest | partially, assumed | not separated from ascending (p = 0.077) |
| fig3a-pressure-dependence | partially, assumed | 2 tissues each at 10 and 60 mmHg |
| human-pressure-correlation | partially | r = 0.98 over 4 levels, none below 10 mmHg |
| fig4a-human-reproducible | reproduced | ANOVA p from 0.071 to 0.16 |
| fig5a-human-cl-free | reproduced | 69.5% reduction (paper 71%) |
| fig5a-human-cl-hco3-free | reproduced | 99.4% reduction |
| fig6a-ttx-ascending | partially, assumed | p = 0.034, 23.3% (paper 27%) |
| fig6a-ttx-other-regions | reproduced | p = 0.195, 0.142, 1 |
| human-pmuc-ttx-insensitive | reproduced | p = 0.60 |
| fig7a-piroxicam-human | partially, assumed | p = 0.0057, reduction 0 to 33% (paper 42%) |
| fig7a-piroxicam-ttx-human | not reproduced | adjusted p = 1 |
| human-pge2-ttx | reproduced | p = 0.95, n = 14 |
| human-conotoxin | not reproduced, assumed | p = 0.38, n = 12 (paper p = 0.02) |
| human-neostigmine | reproduced, assumed | 12.9 to 22.8 uA/cm2, p = 0.013 |
| human-neostigmine-ttx | not reproduced, assumed | p = 0.013 where the paper reports no effect |
| human-volume-correlation, human-volume-at-20-mmhg, fig8a-filter-human | blocked, data missing | no volumes, no recording marked with a filter |
| 14 porcine claims | blocked, data missing | human tissue only |

## 2. Dataset, assumptions and questions

**Dataset (version 1, the only one)**
- **Missing experiments (major):** there are no volumes, filter labels, porcine recordings or 60 s distensions below 10 mmHg. The readme says the dataset is complete.
- **Current unit (major):** one recording's embedded header says µA, while the Legend sheets say µA/cm², an 8% difference.
- **Minor problems:**
  - It has 433 samples from 95 patients (50 female), where the paper has 540 from 108 (48 female).
  - 35 files have an irregular layout.
  - Ten distensions labelled 20 mmHg have a pressure trace below 15 mmHg.
  - Treatments appear only in free-text comments, and one patient's dates conflict.
- No recording was deposited twice.

**Main assumptions**
- The amplitude is the uncorrected peak at the depositors' "max" mark.
- Each tissue is compared with itself before the drug.
- A tissue counts once, by its first distension.
- A response ends at the depositors' "Integral end" mark.

**Questions for the paper's authors** (recorded as findings)
1. Were amplitudes corrected for baseline drift, as the dataset's Legend describes? With the correction, neither neostigmine result would be significant.
2. Which drug experiments paired the same tissue, and which paired different tissues of one patient? This decides the conotoxin and neostigmine outcomes.
3. Was the Shapiro-Wilk test run on the differences or on each condition?
4. In Figure 2A, which side was tested, and which pairs did Dunn's test cover?
5. How do repeated distensions of one tissue count, and what is n in Figure 3A?
6. What rule set the end of a response?

I also recorded that the abstract and the Results disagree on TTX in ascending colon. I asked a reader nothing.

## 3. Protocol points

1. **Dataset documentation as a method source:** the order of sources does not cover it. The Legend's drift correction is absent from the paper, so I showed it as a variant and marked an outcome as assumed where it changed the result.
2. **Several readings:** "reproduced under any reading" applies to ambiguous numbers, and "the outcome all readings give" applies to methods. Many criteria mix the two. I fixed one main reading before computing any claim and marked the outcomes that depend on it.
3. **fig3a:** its result fits neither the "reproduced" nor the "partially" condition of its criterion. I used the protocol's general definition of partial.
4. **human-pressure-correlation:** r meets the criterion, but the pressure series it asks for is incomplete. I lowered the outcome to partial.
5. **Unlabelled conditions:** possible unlabelled filter recordings sit between `data_missing` and `metadata_insufficient`. I used `data_missing`.
6. **Conflicting units in a dataset:** there is no clear severity rule. I rated it major, as a small-factor scale that the values cannot settle.
7. **SHA-256 of every file:** printing 433 hashes in the header is impractical. The loader checks each file against the manifest and stops on a mismatch.

## 4. Runtime and failures

- The full lock-environment check and run took 2 min 23 s, and the handover took 40 s. The run was well inside the time limit.
- During development the loader failed on one Legend sheet saved under another name, and an early viability rule dropped valid tissues. Both are fixed.
- Only the abstract of the protocols.io page was readable, so its steps were not used.

## End of run

62 turns, 23 minutes, $7.52 at API prices, result: success.
