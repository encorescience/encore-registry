# cano-astorga-2021 · author · run 52164221035

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs docs/archives paper entries claims attempts tools; wc docs/*.md paper/* claims/cano*; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/cano-astorga-2021.yaml docs/archives/ebrains.md
```

```
<persisted-output>
Output too large (57.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/006a1c65-bd7f-41e9-8fab-478d40b150cd/tool-results/bzdmgrv2e.txt

Preview (first 2KB):
# Claims for Cano-Astorga, DeFelipe & Alonso-Nanclares (2021), "Three-Dimensional Synaptic
# Organization of Layer III of the Human Temporal Neocortex", Cerebral Cortex,
# doi:10.1093/cercor/bhab120. Dataset: EBRAINS 10.25493/5F04-N97, named in the paper's data statement.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: the article as served by PubMed Central (PMC8408440, open access JATS, flattened to
# text): main text, Methods, figure legends and Tables 1 to 8. Supplement read from its PDF (11
# pages): Supplementary Tables 1 to 4 and Supplementary Figures 1 to 6 with legends. The main
# figures were not available as images; their legends were read. The movies were not read.
#
# Code: the paper links no analysis code. It names EspINA 2.1.9 (https://cajalbbp.es/espina/) for
# segmentation and measurement, GraphPad Prism 8.00 for the tests and the Spatstat package in R for
# the spatial analysis. No code was read.
#
# Data the paper used (as it reports them). Layer IIIA neuropil of Brodmann's area 21 (middle temporal
[... 10 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc docs/*.md docs/archives/ebrains.md paper/* claims/cano*; head -c 28000 docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 28000 claims/cano-astorga-2021.yaml
```

```
# Claims for Cano-Astorga, DeFelipe & Alonso-Nanclares (2021), "Three-Dimensional Synaptic
# Organization of Layer III of the Human Temporal Neocortex", Cerebral Cortex,
# doi:10.1093/cercor/bhab120. Dataset: EBRAINS 10.25493/5F04-N97, named in the paper's data statement.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: the article as served by PubMed Central (PMC8408440, open access JATS, flattened to
# text): main text, Methods, figure legends and Tables 1 to 8. Supplement read from its PDF (11
# pages): Supplementary Tables 1 to 4 and Supplementary Figures 1 to 6 with legends. The main
# figures were not available as images; their legends were read. The movies were not read.
#
# Code: the paper links no analysis code. It names EspINA 2.1.9 (https://cajalbbp.es/espina/) for
# segmentation and measurement, GraphPad Prism 8.00 for the tests and the Spatstat package in R for
# the spatial analysis. No code was read.
#
# Data the paper used (as it reports them). Layer IIIA neuropil of Brodmann's area 21 (middle temporal
# gyrus, T2), 8 human cases. Autopsy: AB1 (male, 45), AB2 (female, 53), AB3 (male, 53), postmortem
# delay under 4 h. Biopsy, temporal lobe epilepsy: H38 (male, 24), H18 (female, 31), H60 (male, 36),
# H47 (female, 41), H94 (male, 27). 22 FIB/SEM stacks, three per case in six cases and two in two
# cases; 5 nm/pixel in xy, 20 nm sections, 2048 x 1536 pixels, 259 to 317 sections. Per synapse:
[... 549 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 claims/cano-astorga-2021.yaml; cat docs/archives/ebrains.md
```

```
<persisted-output>
Output too large (30.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/006a1c65-bd7f-41e9-8fab-478d40b150cd/tool-results/b2huuga7s.txt

Preview (first 2KB):
5085
    unit: nm2
  - quantity: mean SAS area of AS, H60
    value: 106981
    tolerance: 1509
    unit: nm2
  - quantity: mean SAS area of SS, H60
    value: 78535
    tolerance: 7711
    unit: nm2
  - quantity: mean SAS area of AS, H47
    value: 130042
    tolerance: 1680
    unit: nm2
  - quantity: mean SAS area of SS, H47
    value: 93887
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 docs/protocol.md
```

```
s, and run it on the whole dataset once, when it
  works; do not re-run whole notebooks to test a change. Time the subset and
  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
  in kilobytes on Linux), and estimate the whole. If the estimate is over the
  notebook limit, over the time left (see "Time" above), or over 12 GB of
  memory, record the claim as blocked, `too_large`, with the estimate, and do
  not run it. To survey the dataset, read each file's
  metadata and array shapes, not its data.

The notebook has these parts, in this order:

1. **Header.** The paper, the dataset and version, the text the claims file
   was written from, and a table of the claims saying which are tested and which blocked.
2. **Data check.** A cell tagged `sanity` that prints what was loaded: counts
   by subject, session and condition, and the ranges and units of every
   variable used. State each check of the metadata against the data.
3. **One section per tested claim.** Quote the claim. The cells that show the
   result carry the tag `claim:<id>`.
   - Print the numbers the conclusion rests on; a figure alone is not enough.
   - Give the range of every plotted quantity, or say how many points fall
[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 claims/cano-astorga-2021.yaml | head -c 15000
```

```
5085
    unit: nm2
  - quantity: mean SAS area of AS, H60
    value: 106981
    tolerance: 1509
    unit: nm2
  - quantity: mean SAS area of SS, H60
    value: 78535
    tolerance: 7711
    unit: nm2
  - quantity: mean SAS area of AS, H47
    value: 130042
    tolerance: 1680
    unit: nm2
  - quantity: mean SAS area of SS, H47
    value: 93887
    tolerance: 7308
    unit: nm2
  - quantity: mean SAS area of AS, H94
    value: 106746
[... 308 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +43001 claims/cano-astorga-2021.yaml; cat docs/archives/ebrains.md
```

```
eads, biopsy
    value: 71.63
    tolerance: 7.163
    unit: "%"
  - quantity: AS on dendritic shafts, biopsy
    value: 19.36
    tolerance: 1.936
    unit: "%"
  - quantity: SS on dendritic shafts, biopsy
    value: 7.29
    tolerance: 0.729
    unit: "%"
  criterion: Percentages of all synapses with an identified target, pooled over the cases of each
    group. Spine heads include fully and nonfully reconstructed ones, and shafts those with and
    without spines (Figure 9 legend). Reproduced when the six values are within tolerance; partially
    reproduced when their order is the same and some value is outside. The percentages below 2% (AS
    on necks, SS on heads and necks) are reported next to the paper's.
- id: fig10-as-prefer-spines-ss-shafts
  statement: AS prefer spine heads and SS prefer dendritic shafts, in both groups. 68.19% of autopsy and
    78.19% of biopsy AS are on spine heads, and 81.16% and 86.92% of SS are on dendritic shafts.
[... 293 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import urllib.request,json
b="https://data-proxy.ebrains.eu/api/v1/public/datasets/020ce3e4-64e6-4901-b715-aa82f264fcc6"
r=json.load(urllib.request.urlopen(b+"?limit=1000"))
print({k:v for k,v in r.items() if k!='objects'})
for o in r['objects']: print(o['bytes'],o['name'],o.get('last_modified'))
E
ls -la entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; ls papers papers/datasets/cano* papers/author-notes questions | head -40
```

```
{'container': 'p63ea6-hbp-d000004_FIBSEM-HumanNeocortex_pub', 'prefix': None, 'delimiter': None, 'marker': None, 'limit': 1000}
587312 00_DataDescriptor_d000004_FIBSEM-HumanNeocortex.pdf 2025-01-24T13:39:45
0 AB1-T2-L3 2025-02-27T09:22:23
0 AB1-T2-L3/AB1-T2-L3-S1 2025-02-27T09:22:23
96768 AB1-T2-L3/AB1-T2-L3-S1/AB1-T2-L3-S1-Raw information.xls 2025-01-24T13:39:45
19065018 AB1-T2-L3/AB1-T2-L3-S1/AB1-T2-L3-S1.seg 2025-01-24T13:39:49
0 AB1-T2-L3/AB1-T2-L3-S2 2025-02-27T09:22:23
43520 AB1-T2-L3/AB1-T2-L3-S2/AB1-T2-L3-S2-Raw information.xls 2025-01-24T13:39:45
4707639 AB1-T2-L3/AB1-T2-L3-S2/AB1-T2-L3-S2.seg 2025-01-24T13:39:45
0 AB1-T2-L3/AB1-T2-L3-S3 2025-02-27T09:22:24
109056 AB1-T2-L3/AB1-T2-L3-S3/AB1-T2-L3-S3-Raw information.xls 2025-01-24T13:39:45
18185775 AB1-T2-L3/AB1-T2-L3-S3/AB1-T2-L3-S3.seg 2025-01-24T13:39:49
0 AB2-T2-L3 2025-02-27T09:22:24
0 AB2-T2-L3/AB2-T2-L3-S1 2025-02-27T09:22:24
139264 AB2-T2-L3/AB2-T2-L3-S1/AB2-T2-L3-S1-Raw information.xls 2025-01-24T13:39:45
34382266 AB2-T2-L3/AB2-T2-L3-S1/AB2-T2-Layer3-S1-GB2.seg 2025-01-24T13:39:51
0 AB2-T2-L3/AB2-T2-L3-S2 2025-02-27T09:22:24
134656 AB2-T2-L3/AB2-T2-L3-S2/AB2-T2-L3-S2-Raw information.xls 2025-01-24T13:39:45
31690718 AB2-T2-L3/AB2-T2-L3-S2/AB2-T2-Layer3-S2.seg 2025-01-24T13:39:51
0 AB3-T2-L3 2025-02-27T09:22:25
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/cano-astorga-2021.yaml; cat attempts/fouke-2025-01.yaml | head -c 14000; cat entries/fouke-2025/README.md
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1093/cercor/bhab120
title: Three-Dimensional Synaptic Organization of Layer III of the Human Temporal Neocortex
datasets:
- archive: ebrains
  id: 5f04-n97
  relation: primary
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
[... 256 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('targets/ebrains.json'))
l=d if isinstance(d,list) else d.get('targets',d)
for t in l:
  if '5F04' in json.dumps(t): print(json.dumps(t,indent=1)[:7000])"
which python3 uv; ls ~/.cache/uv 2>/dev/null | head; ls schemas; which pdftotext R
```

```
Exit code 1
{
 "id": "5f04-n97",
 "kg_id": "020ce3e4-64e6-4901-b715-aa82f264fcc6",
 "name": "Densities and 3D distributions of synapses using FIB/SEM imaging in the human neocortex (Temporal cortex, T2)",
 "url": "https://search.kg.ebrains.eu/instances/020ce3e4-64e6-4901-b715-aa82f264fcc6",
 "doi": "10.25493/5F04-N97",
 "published_version": "v1",
 "latest": true,
 "versions": [
  "10.25493/5F04-N97"
 ],
 "released": "2020-02-08",
 "license": "Creative Commons Attribution 4.0 International",
 "description": "Synapses have been identified, segmented and quantified in the human neocortex (Temporal cortex, T2) with 3D electron microscopy (FIB-SEM). Layer III of the Temporal cortex (T2 or Brodmann\u2019s area 21) has been studied. 5 cases have been used (AB1, AB2, AB3, H18 and H38) to achieve a total of 9 valid images stacks. Data obtained include the number of asymmetric and symmetric synapses, their sizes and their spatial distribution.",
 "data_descriptor": "https://data-proxy.ebrains.eu/api/v1/buckets/p63ea6-hbp-d000004_FIBSEM-HumanNeocortex_pub/00_DataDescriptor_d000004_FIBSEM-HumanNeocortex.pdf",
 "asset_count": 37,
 "size_gb": 0.2381,
 "data_standards": [
  "Excel",
[... 232 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://search.kg.ebrains.eu/api/groups/public/documents/020ce3e4-64e6-4901-b715-aa82f264fcc6 | head -c 9000; echo; curl -s "https://api.datacite.org/dois/10.25493/5F04-N97" | head -c 5000
```

**Agent calls Bash**

```bash
grep -n -i "Methods\|^Results\|Discussion\|Statist" paper/*.txt | head -60
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 123,193p paper/*.txt; sed -n 195,305p paper/*.txt | tr '\n' ' ' | head -c 6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v && uv pip install -q -p v/bin/python pypdf xlrd pandas numpy scipy statsmodels fsspec aiohttp requests matplotlib 2>&1 | tail -3
cat > dd.py <<'E'
import urllib.request,io,pypdf,sys
b="https://data-proxy.ebrains.eu/api/v1/public/datasets/020ce3e4-64e6-4901-b715-aa82f264fcc6/"
r=pypdf.PdfReader(io.BytesIO(urllib.request.urlopen(b+"00_DataDescriptor_d000004_FIBSEM-HumanNeocortex.pdf").read()))
print("\n".join(p.extract_text() for p in r.pages))
E
v/bin/python dd.py
v/bin/python -c "
import pypdf,glob
r=pypdf.PdfReader(glob.glob('paper/*.pdf')[0])
print('\n=====\n'.join(p.extract_text() for p in r.pages))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > ls.py <<'E'
import urllib.request,io,xlrd,urllib.parse,json
b="https://data-proxy.ebrains.eu/api/v1/public/datasets/020ce3e4-64e6-4901-b715-aa82f264fcc6"
names=[o['name'] for o in json.load(urllib.request.urlopen(b+"?limit=500"))['objects']]
for n in names:
    if n.endswith('.xls'):
        w=xlrd.open_workbook(file_contents=urllib.request.urlopen(b+"/"+urllib.parse.quote(n)).read())
        print("=====",n)
        for s in w.sheets():
            print(" --",repr(s.name),s.nrows,s.ncols)
            k=6 if 'AB1-T2-L3-S1' in n else 3
            for r in range(min(k,s.nrows)): print("    ",[c for c in s.row_values(r)][:40])
E
v/bin/python ls.py
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > seg.py <<'E'
import urllib.request,io,urllib.parse,zipfile,collections
b="https://data-proxy.ebrains.eu/api/v1/public/datasets/020ce3e4-64e6-4901-b715-aa82f264fcc6/"
d=urllib.request.urlopen(b+urllib.parse.quote("AB1-T2-L3/AB1-T2-L3-S2/AB1-T2-L3-S2.seg")).read()
print(d[:8])
z=zipfile.ZipFile(io.BytesIO(d))
L=z.infolist();print(len(L))
import re
c=collections.Counter(re.sub(r'\d+','#',re.sub(r'\{?[0-9a-f]{8}-[0-9a-f-]+\}?','UUID',i.filename)) for i in L)
for k,v in c.most_common(80): print(v,k)
for i in L:
    if i.filename.endswith(('.xml','.dot','.info','.txt','.ini','.csv')) or i.file_size<200: 
        pass
for i in L[:25]: print(i.filename,i.file_size)
for i in L[-25:]: print(i.filename,i.file_size)
E
v/bin/python seg.py
```

```
===== AB1-T2-L3/AB1-T2-L3-S1/AB1-T2-L3-S1-Raw information.xls
 -- 'Synapse>Asymmetric' 207 18
     ['Name', 'Left Distance', 'Right Distance', 'Top Distance', 'Bottom Distance', 'Front Distance', 'Back Distance', 'Size', 'Physical Size', 'Centroid X', 'Centroid Y', 'Centroid Z', 'Feret Diameter', 'Equivalent Ellipsoid Diameter X', 'Equivalent Ellipsoid Diameter Y', 'Equivalent Ellipsoid Diameter Z', 'Surface Area', 'Category']
     ['Asymmetric 1', 3001.3496963866105, 6458.98598852792, 3315.5024129081853, 3452.840316319305, 1400.0, 4180.0, 5946.0, 2973000.0, 3764.159939455096, 5645.875378405652, 1525.8594012781703, 498.92384188370875, 52.576427383471525, 253.79948803194523, 425.5146070640449, 286811.71314726793, 'Asymmetric']
     ['Asymmetric 2', 3762.0373469703886, 5784.838480891234, 1947.6973584209636, 4714.260944198995, 1340.0, 3920.0, 18499.0, 9249500.0, 4562.158224768907, 4206.463322341748, 1595.8592356343588, 700.8744538075275, 115.00598932158772, 299.00781156905134, 513.7083698419937, 670777.8260644035, 'Asymmetric']
     ['Asymmetric 3', 5598.332340974408, 3995.642157400985, 1779.0323914982548, 5111.032796803402, 1520.0, 4020.0, 5257.0, 2628500.0, 6413.734068860567, 3892.3891953585694, 1653.8824424576753, 401.27920454466613, 65.50101692766215, 250.4600486261762, 306.0010071243795, 258872.47428018673, 'Asymmetric']
     ['Asymmetric 4', 7388.716058964507, 2348.596655451932, 1128.0514172678477, 5601.098664547876, 1520.0, 3920.0, 9328.0, 4664000.0, 8215.36127787307, 3279.6494425385936, 1694.982847341338, 526.5928218272634, 66.5243069942688, 304.19367750484, 440.179058471932, 360216.2877647186, 'Asymmetric']
     ['Asymmetric 5', 6533.691529296436, 2790.9418213212543, 2695.441754147175, 4070.092904345059, 1040.0, 4180.0, 14143.0, 7071500.0, 7398.846425793679, 4990.9934243088455, 1363.1054231775438, 742.7314454094427, 76.65857163850532, 328.8625718644375, 535.7198661479049, 656147.2652321347, 'Asymmetric']
===== AB1-T2-L3/AB1-T2-L3-S2/AB1-T2-L3-S2-Raw informatio
[... 79 more lines not kept]
```

```
b'PK\x03\x04\x14\x00\x08\x00'
1517
666 Filters/UUID/#_VolumetricData_#.mhd
666 Filters/UUID/#_VolumetricData_#.raw
58 Filters/UUID/outputs.xml
56 Filters/UUID/#_MeshData.vtp
56 Filters/UUID/sgs_roi.bin
10 Extensions/UUID.xml
1 formatInfo.ini
1 classification.xml
1 content.dot
1 relations.dot
1 Settings/SessionSettings.ini
formatInfo.ini 39
classification.xml 695
content.dot 17263
relations.dot 8474
Filters/{dcf3bc37-603e-4d8c-8504-4949da621554}/outputs.xml 309
Extensions/{db0e11e9-9074-448a-844c-0cd5db8ef800}.xml 199
Filters/{0a92ef2e-377c-4741-a76a-ac8f01308932}/outputs.xml 309
[... 44 more lines not kept]
```

**Agent**

The `.xls` tables lack SAS areas, shapes, targets and counting-frame flags, so I'm checking whether the `.seg` archives contain them.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > sg.py <<'E'
import urllib.request,io,urllib.parse,zipfile,json,time
from concurrent.futures import ThreadPoolExecutor
b="https://data-proxy.ebrains.eu/api/v1/public/datasets/020ce3e4-64e6-4901-b715-aa82f264fcc6"
def get(n): return urllib.request.urlopen(b+"/"+urllib.parse.quote(n)).read()
def names(): return [o['name'] for o in json.load(urllib.request.urlopen(b+"?limit=500"))['objects']]
def segs():
    N=[n for n in names() if n.endswith('.seg')]
    with ThreadPoolExecutor(5) as e: D=list(e.map(get,N))
    return {n.split('/')[1]:zipfile.ZipFile(io.BytesIO(d)) for n,d in zip(N,D)}
E
cat > a.py <<'E'
from sg import *
import collections,re
t=time.time();S=segs();print("dl",time.time()-t)
z=S['AB1-T2-L3-S2']
for f in ['formatInfo.ini','classification.xml','Settings/SessionSettings.ini']: print('##',f);print(z.read(f).decode(errors='replace')[:2600])
print(z.read('content.dot').decode(errors='replace')[:5000]);print('...');print(z.read('content.dot').decode(errors='replace')[-1500:])
print(z.read('relations.dot').decode(errors='replace')[:1500])
for n in z.namelist():
    if n.startswith('Extensions') : print('##',n,z.getinfo(n).file_size, z.read(n).decode(errors='replace')[:500])
k=[n for n in z.namelist() if n.endswith('outputs.xml')]
for n in k[:4]: print(n,z.read(n).decode(errors='replace')[:1200])
for s,z in S.items():
    c=collections.Counter(re.sub(r'\d+','#',re.sub(r'\{[0-9a-f-]+\}','U',i.filename)) for i in z.infolist())
    print(s,dict(c)); print(z.read('formatInfo.ini').decode().split())
    print(z.read('classification.xml').decode(errors='replace'))
E
time v/bin/python a.py
```

```
dl 9.913160800933838
## formatInfo.ini
SegFile Version=6
ESPINA Version=2.2.1

## classification.xml
<?xml version="1.0" encoding="UTF-8"?>
<classification name="">
    <category name="Axon" color="#00ff6a" Dim_X="500" Dim_Y="500" Dim_Z="500"/>
    <category name="Dendrite" color="#ff7700" Dim_X="500" Dim_Y="500" Dim_Z="500"/>
    <category name="Mitochondrion" color="#e200ff" Dim_X="500" Dim_Y="500" Dim_Z="500"/>
    <category name="Synapse" color="#ff0000" Dim_X="500" Dim_Y="500" Dim_Z="500">
        <category name="Asymmetric" color="#00ff00" Dim_X="500" Dim_Y="500" Dim_Z="500"/>
        <category name="Symmetric" color="#ff0000" Dim_X="500" Dim_Y="500" Dim_Z="500"/>
    </category>
    <category name="Vesicle" color="#b7ff00" Dim_X="100" Dim_Y="100" Dim_Z="100"/>
</classification>

## Settings/SessionSettings.ini
[StackExplorer]
[... 724 more lines not kept]
```

**Agent**

The archives do contain per-synapse volumes and meshes. Now I'm looking for stored counting frames, SAS objects and any shape or target tags across all ten.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > b.py <<'E'
from sg import *
import collections,re,base64
S=segs()
for s,z in S.items():
    print("=====",s)
    txt=z.read('content.dot').decode(errors='replace')
    lines=txt.split('\n')
    # nodes: id,shape,name,state
    T=collections.Counter();cat=collections.Counter()
    for i,l in enumerate(lines):
        if l.strip() in('box','trapezium','ellipse','invtriangle') :
            T[(l.strip(),re.sub(r'[\d]+','#',lines[i+1])[:60])]+=1
        m=re.search('Category=([^;]*);',l)
        if m: cat[m.group(1)]+=1
    print(T.most_common(25)); print(cat)
    ft=collections.Counter()
    for n in z.namelist():
        if n.endswith('outputs.xml'):
            x=z.read(n).decode(errors='replace'); t=re.search('Filter Type="([^"]*)"',x).group(1); ft[t]+=1
            if 'Channel' in t: print(re.findall('bounds="[^"]*" spacing="[^"]*"',x))
            elif ft[t]==1 and t!='SeedGrowSegmentation': print(x[:500])
    print(ft)
    et=collections.Counter();tags=collections.Counter()
    for n in z.namelist():
        if n.startswith('Extensions'):
            x=z.read(n).decode(errors='replace')
            for t,body in re.findall(r'<Extension Type="([^"]*)".*?>(.*?)</Extension>',x,re.S):
                et[t]+=1
                if et[t]==1: print('EXT',t,x[:1500])
                st=re.search('<State>(.*?)</State>',body,re.S)
                if 'Tags' in t or 'Notes' in t: tags[st.group(1) if st else body[:80]]+=1
                if 'ounting' in t or 'tereo' in t: print('CF',x[:1500]) if et[t]<4 else 0
    print(et,tags)
    for n in z.namelist():
        if n.startswith('Extra'): 
            x=z.read(n).decode(errors='replace'); print(n,len(x)); print(x[:1500])
E
time v/bin/python b.py
```

```
===== AB1-T2-L3-S1
[(('box', 'SeedGrowSegmentation'), 206), (('ellipse', 'Asymmetric #'), 194), (('ellipse', 'Axon #'), 12), (('box', 'ChannelReader::VolumetricStreamReader'), 2), (('invtriangle', 'Unknown Sample'), 1), (('trapezium', 'AB#-T#-Layer#-S#-GB#.tif'), 1), (('trapezium', 'AB#-T#-Layer#-S#-reg.tif'), 1)]
Counter({'Synapse/Asymmetric': 206})
['bounds="{[-2.5,11012.5),[-2.5,9942.5),[-10,5830)}" spacing="{5,5,20}"']
['bounds="{[-2.5,11012.5),[-2.5,9942.5),[-10,5830)}" spacing="{5,5,20}"']
Counter({'SeedGrowSegmentation': 206, 'ChannelReader::VolumetricStreamReader': 2})
EXT AdaptiveEdges <?xml version="1.0" encoding="UTF-8"?>
<Channel Name="AB1-T2-Layer3-S1-GB2.tif">
    <Extension Type="AdaptiveEdges" InvalidateOnChange="1">
        <State>0,0,10</State>
    </Extension>
</Channel>

EXT SegmentationTags <?xml version="1.0" encoding="UTF-8"?>
<Segmentation Name="Asymmetric 14">
    <Extension Type="SegmentationTags" InvalidateOnChange="0">
        <Info Name="Tags">AAAACgAAAAAIAGUAZABpAHQ=</Info>
        <State>edit</State>
    </Extension>
</Segmentation>
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && date -u && cat > c.py <<'E'
from sg import *
import xlrd,pandas as pd,numpy as np,re
pd.set_option('display.width',250);pd.set_option('display.max_columns',40)
def tabs():
    N=[n for n in names() if n.endswith('.xls')]
    with ThreadPoolExecutor(5) as e: D=list(e.map(get,N))
    out=[]
    for n,d in zip(N,D):
        for s in xlrd.open_workbook(file_contents=d).sheets():
            r=[s.row_values(i) for i in range(s.nrows)]
            t=pd.DataFrame(r[1:],columns=r[0]);t['sheet']=s.name;t['stack']=n.split('/')[1];out.append(t)
    return pd.concat(out,ignore_index=True)
if __name__=='__main__':
    T=tabs();T.to_pickle('T.pkl')
    print(T.groupby(['stack','sheet','Category']).size().unstack([1,2]))
    print(T.isna().sum().sum(), T.duplicated(['stack','Name']).sum(), T.duplicated(['Centroid X','Centroid Y','Centroid Z']).sum())
    for a in ['X','Y','Z']: print(T.groupby('stack')['Centroid '+a].describe().round(0))
    for s,g in T.groupby('stack'):
        print(s,'z hist per um',np.histogram(g['Centroid Z'],np.arange(0,6500,500))[0])
        L,R=g['Left Distance'],g['Right Distance']
        print('  touch edges: ',{c:int((g[c]<=0).sum()) for c in g.columns if 'Distance' in c})
        # extents along each axis: left+right+width
        for a,b in [('Left','Right'),('Top','Bottom'),('Front','Back')]:
            print('   ',a,(g[a+' Distance']+g[b+' Distance']).describe()[['min','50%','max']].round(0).tolist())
        print('   tags of names',g.Name.str.replace(r'\d+','#',regex=True).value_counts().to_dict())
E
v/bin/python c.py &
curl -s "https://api.datacite.org/dois?query=relatedIdentifiers.relatedIdentifier:%2210.1093/cercor/bhab120%22&page%5Bsize%5D=50" | python3 -c "
import json,sys
for d in json.load(sys.stdin)['data']: a=d['attributes'];print(a['doi'],a['titles'][0]['title'],a['publicationYear'],[r for r in a['relatedIdentifiers'] if 'bhab120' in r['relatedIdentifier']])"
curl -s "https://api.datacite.org/dois?query=prefix:10.25493%20AND%20creators.name:*Nanclares*&page%5Bsize%5D=100" | python3 -c "
import json,sys
for d in json.load(sys.stdin)['data']: a=d['attributes'];print(a['doi'],a['titles'][0]['title'],a['publicationYear'],[r['relatedIdentifier'] for r in a['relatedIdentifiers']])"
wait
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > d.py <<'E'
from sg import *
import re,numpy as np
S={}
n=[x for x in names() if x.endswith('AB2-T2-Layer3-S1-GB2.seg')][0]
z=zipfile.ZipFile(io.BytesIO(get(n)))
fs=sorted({x.split('/')[1] for x in z.namelist() if x.startswith('Filters')})
f=fs[5]
k=[x for x in z.namelist() if f in x]
for x in k: print(x,z.getinfo(x).file_size)
print(z.read([x for x in k if x.endswith('outputs.xml')][0]).decode())
for x in [x for x in k if x.endswith('.mhd')][:3]: print(z.read(x).decode())
r=[x for x in k if x.endswith('.raw')][0];a=np.frombuffer(z.read(r),np.uint8);print(a.size,np.unique(a,return_counts=True))
v=[x for x in k if x.endswith('.vtp')][0];print(z.read(v)[:1500])
E
v/bin/python d.py
```

Result: the fetched text is not kept.

```
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_MeshData.vtp 337959
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_0.mhd 356
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_0.raw 15625
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_1.mhd 356
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_1.raw 15625
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_2.mhd 356
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_2.raw 15625
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_3.mhd 356
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_3.raw 15625
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_4.mhd 356
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_4.raw 15625
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_5.mhd 356
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_5.raw 15625
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_6.mhd 356
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_6.raw 15625
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_7.mhd 356
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_7.raw 15625
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_8.mhd 356
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_8.raw 15625
Filters/{0620d8d6-6485-4c67-b9f2-e1f1fdd72c24}/0_VolumetricData_9.mhd 356
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=morales%20synaptic%20apposition%20surface%20espina%202013%20three-dimensional%20analysis%20synapses&format=json&pageSize=8" | python3 -c "
import json,sys
for r in json.load(sys.stdin)['resultList']['result']: print(r.get('pmcid'),r.get('doi'),r['title'],r.get('pubYear'))"
grep -n -i "Morales" paper/*.txt | grep -i "2013\|Synaptic apposition" | tail -3 | cut -c1-600
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > vox.py <<'E'
from sg import *
import re,numpy as np,pandas as pd,time
from scipy import ndimage as ndi
def seginfo(z):
    """segmentation uuid-> name,category, filter uuid via relations/content.dot"""
    L=z.read('content.dot').decode('utf8','replace').split('\n')
    nodes=[]
    i=0
    # nodes: uuid line, shape, name, state
    for i,l in enumerate(L):
        if re.fullmatch(r'\{[0-9a-f-]{36}\}',l.strip()):
            nodes.append((l.strip(),L[i+1].strip(),L[i+2].strip(),L[i+3].strip()))
    edges=[]
    e=[i for i,l in enumerate(L) if l.strip()=='e']
    for l in L[e[-1]+1:]:
        m=re.match(r'\s*(\d+) (\d+)\s+(\S+)',l)
        if m: edges.append((int(m[1]),int(m[2]),m[3]))
    return nodes,edges
def voxels(z,fid,names=None):
    P=[]
    pre='Filters/%s/'%fid
    for n in names:
        if re.search(r'/0_VolumetricData_\d+\.mhd$',n):
            h=z.read(n).decode()
            off=np.array(re.search('Offset = (.*)',h)[1].split(),float);dim=np.array(re.search('DimSize = (.*)',h)[1].split(),int)
            a=np.frombuffer(z.read(n[:-3]+'raw'),np.uint8).reshape(dim[::-1])
            k,j,i=np.nonzero(a)
            P.append(np.c_[i,j,k]+np.round(off/[5,5,20]).astype(int))
    return np.concatenate(P) if P else np.zeros((0,3),int)
E
cat > e.py <<'E'
from vox import *
T=pd.read_pickle('T.pkl')
S=segs()
import collections
for s,z in S.items():
    nodes,edges=seginfo(z)
    F=collections.defaultdict(list)
    for n in z.namelist():
        if n.startswith('Filters'): F[n.split('/')[1]].append(n)
    src={b:a for a,b,_ in edges if nodes[b][1]=='ellipse' and nodes[a][1]=='box'}
    t0=time.time();R=[]
    for b,a in src.items():
        nm,st=nodes[b][2],nodes[b][3]
        c=re.search('Category=([^;]*)',st)[1]; al=re.search('Alias=([^;]*)',st)[1]
        v=voxels(z,nodes[a][0],F[nodes[a][0]])
        R.append((nm,al,c,len(v),*(v.mean(0)*[5,5,20] if len(v) else [np.nan]*3)))
    R=pd.DataFrame(R,columns='name alias cat n x y z'.split())
    t=T[T.stack==s] if False else T[T['stack']==s]
    from scipy.spatial import cKDTree
    d,i=cKDTree(R[['x','y','z']].fillna(-1e6)).query(t[['Centroid X','Centroid Y','Centroid Z']].values.astype(float))
    print(s,len(src),len(t),'nodes ell',sum(n[1]=='ellipse' for n in nodes),'empty',(R.n==0).sum(),'max centroid dist',np.round(np.sort(d)[-4:],2),'unique',len(set(i)),'size equal',np.mean(R.n.values[i]==t['Size'].values),'cat eq',(R.cat.str.split('/').str[-1].values[i]==t.Category.values).mean(),'unmatched',R.loc[~R.index.isin(i)].cat.value_counts().to_dict(),round(time.time()-t0,1))
    if (d>1).any(): print(t.assign(d=d,m=R.name.values[i],n=R.n.values[i])[d>1][['Name','Size','d','m','n']].head())
E
v/bin/python e.py
```

```
AB1-T2-L3-S1 206 206 nodes ell 206 empty 0 max centroid dist [0. 0. 0. 0.] unique 206 size equal 1.0 cat eq 1.0 unmatched {} 0.5
AB1-T2-L3-S2 56 56 nodes ell 56 empty 0 max centroid dist [0. 0. 0. 0.] unique 56 size equal 1.0 cat eq 1.0 unmatched {} 0.1
AB1-T2-L3-S3 240 238 nodes ell 240 empty 0 max centroid dist [0. 0. 0. 0.] unique 238 size equal 1.0 cat eq 1.0 unmatched {'Synapse/Dudosas': 2} 0.4
AB2-T2-L3-S1 322 322 nodes ell 322 empty 0 max centroid dist [0. 0. 0. 0.] unique 322 size equal 1.0 cat eq 1.0 unmatched {} 0.7
AB2-T2-L3-S2 309 309 nodes ell 309 empty 0 max centroid dist [0. 0. 0. 0.] unique 309 size equal 1.0 cat eq 1.0 unmatched {} 0.6
AB3-T2-L3-S1 230 226 nodes ell 230 empty 0 max centroid dist [0. 0. 0. 0.] unique 226 size equal 1.0 cat eq 1.0 unmatched {'Synapse/Dudosas': 4} 0.5
AB3-T2-L3-S2 205 205 nodes ell 205 empty 0 max centroid dist [0. 0. 0. 0.] unique 205 size equal 1.0 cat eq 1.0 unmatched {} 0.4
H18-T2-L3-S1 291 286 nodes ell 291 empty 0 max centroid dist [0. 0. 0. 0.] unique 286 size equal 1.0 cat eq 1.0 unmatched {'Synapse/Dudosas': 5} 0.5
H38-T2-L3-S1 194 178 nodes ell 194 empty 0 max centroid dist [0. 0. 0. 0.] unique 178 size equal 1.0 cat eq 1.0 unmatched {'Synapse/Dudosas': 16} 0.5
H38-T2-L3-S2 237 229 nodes ell 237 empty 0 max centroid dist [0. 0. 0. 0.] unique 229 size equal 1.0 cat eq 1.0 unmatched {'Synapse/Dudosas': 8} 0.6
Shell cwd was reset to
```

**Agent**

Voxel parsing is exact: every size and centroid matches the tables. Next: the SAS method paper, a first SAS computation, and counting-frame counts, all in parallel.

**Agent calls Bash**

```bash
cd $TMPDIR && id=$(curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.3389/fnana.2013.00020&format=json" | python3 -c "
import json,sys
r=json.load(sys.stdin)['resultList']['result'];print(r[0]['title'],file=sys.stderr);print(r[0].get('pmcid'))"); echo $id; curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/$id/fullTextXML" | python3 -c "
import sys,re
t=re.sub(r'<[^>]+>',' ',sys.stdin.read());t=re.sub(r'\s+',' ',t)
i=t.find('Materials and methods');i=t.lower().find('sas extraction') if i<0 else i
print(len(t));print(t[i:i+14000])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > sas.py <<'E'
from vox import *
import collections
from multiprocessing import Pool
def sas(v,h=10.,sm=1.):
    """mid-surface height field over principal plane"""
    p=v*np.array([5,5,20.]);c=p.mean(0);q=p-c
    w,V=np.linalg.eigh(np.cov(q.T)+np.diag([25/12,25/12,400/12]))
    # subsample voxels in z to 5 nm
    q=np.concatenate([q+[0,0,d] for d in(-7.5,-2.5,2.5,7.5)])
    r=q@V[:,::-1]
    u=np.floor((r[:,0]-r[:,0].min())/h).astype(int)+2;s=np.floor((r[:,1]-r[:,1].min())/h).astype(int)+2
    H=np.full((u.max()+3,s.max()+3),-np.inf);L=-H
    np.maximum.at(H,(u,s),r[:,2]);np.minimum.at(L,(u,s),r[:,2])
    M=np.isfinite(H);mid=np.where(M,(H+L)/2,0)
    W=ndi.gaussian_filter(M.astype(float),sm);Z=np.where(M,ndi.gaussian_filter(mid,sm)/np.maximum(W,1e-9),np.nan)
    def g(Z,ax):
        f=(np.roll(Z,-1,ax)-np.roll(Z,1,ax))/(2*h);a=(np.roll(Z,-1,ax)-Z)/h;b=(Z-np.roll(Z,1,ax))/h
        return np.where(np.isfinite(f),f,np.where(np.isfinite(a),a,np.where(np.isfinite(b),b,0)))
    A=np.where(M,np.sqrt(1+g(Z,0)**2+g(Z,1)**2),0).sum()*h*h
    M2=ndi.binary_closing(M)
    lab,n=ndi.label(~M2);sz=ndi.sum(~M2,lab,range(1,n+1))*h*h
    holes=sorted([x for x in sz if x<max(sz)],reverse=True)
    d=v-v.min(0)+1;B=np.zeros(d.max(0)+2,bool);B[tuple(d.T)]=1
    cl,k=ndi.label(B,np.ones((3,3,3)));cs=sorted(np.bincount(cl.ravel())[1:],reverse=True)
    return A,M.sum()*h*h,holes[0] if holes else 0,len(holes),k,(cs[1]/cs[0] if k>1 else 0),(H-L)[M].mean()
def one(a): return sas(a)
if __name__=='__main__':
    S=segs();out=[]
    with Pool(4) as pool:
      for s,z in S.items():
        t=time.time();nodes,edges=seginfo(z);F=collections.defaultdict(list)
        for n in z.namelist():
            if n.startswith('Filters'): F[n.split('/')[1]].append(n)
        src=[(b,a) for a,b,_ in edges if nodes[b][1]=='ellipse' and nodes[a][1]=='box']
        VV=[voxels(z,nodes[a][0],F[nodes[a][0]]) for b,a in src]
        r=pool.map(one,VV,chunksize=8)
        for (b,a),v,x in zip(src,VV,r):
            st=nodes[b][3];mn=v.min(0)*[5,5,20]-[2.5,2.5,10];mx=v.max(0)*[5,5,20]+[2.5,2.5,10]
            out.append((s,nodes[b][2],re.search('Category=([^;]*)',st)[1].split('/')[1],len(v),*(v.mean(0)*[5,5,20]),*mn,*mx,*x))
        print(s,len(VV),round(time.time()-t,1),flush=True)
    D=pd.DataFrame(out,columns='stack name cat n x y z x0 y0 z0 x1 y1 z1 sas proj hole nh comp frag thick'.split());D.to_pickle('D.pkl')
    D['case']=D.stack.str.split('-').str[0]
    pub={'AB1':79289,'AB2':108002,'AB3':122857,'H38':105976,'H18':84376}
    print(D[D.cat=='Asymmetric'].groupby('case')[['sas','proj','thick','n']].mean().assign(pub=pd.Series(pub)))
    print(D[D.cat=='Asymmetric'].groupby('stack')[['sas','proj']].agg(['mean','median','size']))
    print(D[D.cat=='Symmetric'].groupby('case')[['sas']].agg(['mean','size']))
E
time v/bin/python sas.py
```

```
Exit code 1
/tmp/claude-1001/sas.py:14: RuntimeWarning: invalid value encountered in add
  M=np.isfinite(H);mid=np.where(M,(H+L)/2,0)
/tmp/claude-1001/sas.py:14: RuntimeWarning: invalid value encountered in add
  M=np.isfinite(H);mid=np.where(M,(H+L)/2,0)
/tmp/claude-1001/sas.py:14: RuntimeWarning: invalid value encountered in add
  M=np.isfinite(H);mid=np.where(M,(H+L)/2,0)
/tmp/claude-1001/sas.py:14: RuntimeWarning: invalid value encountered in add
  M=np.isfinite(H);mid=np.where(M,(H+L)/2,0)
AB1-T2-L3-S1 206 0.8
AB1-T2-L3-S2 56 0.2
AB1-T2-L3-S3 240 0.7
AB2-T2-L3-S1 322 1.6
AB2-T2-L3-S2 309 1.5
AB3-T2-L3-S1 230 1.4
AB3-T2-L3-S2 205 1.1
H18-T2-L3-S1 291 1.1
H38-T2-L3-S1 194 1.3
H38-T2-L3-S2 237 1.2
Traceback (most recent call last):
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > f.py <<'E'
import pandas as pd,numpy as np
D=pd.read_pickle('D.pkl');D['case']=D['stack'].str.split('-').str[0]
pub={'AB1':79289,'AB2':108002,'AB3':122857,'H38':105976,'H18':84376}
A=D[D.cat=='Asymmetric']
print(A.groupby('case')[['sas','proj','thick','n']].mean().assign(pub=pd.Series(pub)).round(0))
print(A.groupby('stack')[['sas','proj']].agg(['mean','median','size']).round(0))
print(D[D.cat=='Symmetric'].groupby('case')['sas'].agg(['mean','size']))
for c,g in A.groupby('case'):
    print(c,'frac comp>1',(g.comp>1).mean().round(3),'frag>.1',(g.frag>.1).mean().round(3),'hole>0',(g.hole>0).mean().round(3),*[(t,round((g.hole>t).mean(),3)) for t in(500,1000,2000,4000)])
# image extent vs centroid/extent
B={'AB1-T2-L3-S1':(11012.5,9942.5,5830),'AB1-T2-L3-S2':(12747.5,12902.5,5810),'AB1-T2-L3-S3':(12067.5,10927.5,5830),'AB2-T2-L3-S1':(13792.5,11517.5,6330),'AB2-T2-L3-S2':(11087.5,9157.5,6210),'AB3-T2-L3-S1':(10567.5,8052.5,5870),'AB3-T2-L3-S2':(12257.5,9217.5,5950),'H18-T2-L3-S1':(11797.5,8302.5,5490),'H38-T2-L3-S1':(11727.5,8602.5,5690),'H38-T2-L3-S2':(11747.5,8432.5,5490)}
for s,g in D.groupby('stack'):
    print(s,B[s],'extent',g[['x0','x1','y0','y1','z0','z1']].agg({'x0':'min','x1':'max','y0':'min','y1':'max','z0':'min','z1':'max'}).round(0).tolist(), 'sections',B[s][2]/20+.5)
E
v/bin/python f.py
```

```
sas      proj  thick       n     pub
case                                           
AB1    87158.0   80347.0   35.0  5704.0   79289
AB2   108057.0   98091.0   40.0  7831.0  108002
AB3   118771.0  111519.0   38.0  8973.0  122857
H18   102196.0   93263.0   36.0  6628.0   84376
H38   135215.0  123278.0   36.0  8935.0  105976
                   sas                     proj               
                  mean    median size      mean    median size
stack                                                         
AB1-T2-L3-S1   99287.0   80558.0  206   91432.0   74750.0  206
AB1-T2-L3-S2   89118.0   75821.0   55   81876.0   70800.0   55
AB1-T2-L3-S3   76161.0   62404.0  237   70357.0   59500.0  237
AB2-T2-L3-S1  108797.0   82786.0  300   98083.0   76150.0  300
AB2-T2-L3-S2  107269.0   84044.0  282   98101.0   80150.0  282
AB3-T2-L3-S1  129918.0  111280.0  223  122299.0  103900.0  223
AB3-T2-L3-S2  106216.0   83003.0  198   99377.0   77500.0  198
H18-T2-L3-S1  102196.0   76537.0  277   93263.0   70200.0  277
H38-T2-L3-S1  138943.0  115516.0  171  125885.0  110100.0  171
H38-T2-L3-S2  132407.0  111492.0  227  121314.0  105500.0  227
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > g.py <<'E'
import pandas as pd,numpy as np
D=pd.read_pickle('D.pkl');T=pd.read_pickle('T.pkl')
from scipy.spatial import cKDTree
W,H=10240,7680
for s,t in T.groupby('stack'):
    d=D[D['stack']==s]
    _,i=cKDTree(d[['x','y','z']]).query(t[['Centroid X','Centroid Y','Centroid Z']].values.astype(float));d=d.iloc[i].reset_index();t=t.reset_index()
    el=d.x0-t['Left Distance'];er=d.x1+t['Right Distance'];et=d.y0-t['Top Distance'];eb=d.y1+t['Bottom Distance']
    print(s,'n',len(t)); 
    for nm,a in [('L',el),('R-W',er-W),('T',et),('B-H',eb-H)]:
        b=np.digitize(d.z,np.arange(0,6500,800));print('  ',nm,[f"{np.median(a[b==k]):.0f}±{(np.percentile(a[b==k],90)-np.percentile(a[b==k],10)):.0f}" for k in np.unique(b)])
    print('   z: front',np.abs(d.z0+10-t['Front Distance']).describe()[['50%','max']].tolist(),'back',(d.z1+t['Back Distance']).describe()[['min','50%','max']].tolist())
E
v/bin/python g.py
```

```
AB1-T2-L3-S1 n 206
   L ['473±124', '586±62', '648±62', '730±48', '761±15', '749±54', '653±103', '578±75']
   R-W ['30±59', '143±195', '414±367', '663±209', '721±181', '629±272', '395±131', '359±6']
   T ['2253±18', '2193±119', '1974±212', '1720±453', '1553±408', '1097±455', '649±436', '672±175']
   B-H ['2114±394', '1845±406', '1367±464', '964±592', '861±497', '353±377', '83±187', '13±2']
   z: front [0.0, 130.55435600552755] back [5830.0, 5830.0, 6109.284743000844]
AB1-T2-L3-S2 n 56
   L ['1859±625', '2025±205', '2166±172', '2349±184']
   R-W ['58±259', '357±903', '747±1366', '1554±1597']
   T ['5201±265', '5018±402', '4672±629', '4334±1024']
   B-H ['4142±1517', '3588±1715', '2641±1775', '2141±1367']
   z: front [0.0, 560.1050950825929] back [5810.0, 5818.892536540794, 7198.166070913242]
AB1-T2-L3-S3 n 238
   L ['1003±28', '989±132', '1122±208', '1328±311', '1549±171', '1652±143', '1786±95', '1822±2']
   R-W ['19±22', '85±244', '277±620', '762±683', '1111±484', '1376±595', '1648±339', '1737±259']
   T ['3222±36', '3165±239', '2945±841', '2479±1139', '1534±1108', '1320±858', '664±454', '657±445']
   B-H ['2391±545', '2086±587', '1558±615', '1137±809', '548±637', '295±398', '64±98', '13±4']
   z: front [0.0, 560.4414284094628] back [5830.0, 5830.0, 6265.436543716143]
AB2-T2-L3-S1 n 322
   L ['3087±719', '3277±274', '3430±64', '3475±72', '3539±24', '3425±1362', '2898±3028', '2537±2942']
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/cano-astorga-2021 && cat > entries/cano-astorga-2021/fibsem_synapses.py <<'E'
"""Load the synapses of EBRAINS 10.25493/5F04-N97 (FIB/SEM stacks segmented with EspINA) and measure
them as Cano-Astorga, DeFelipe & Alonso-Nanclares (2021, doi:10.1093/cercor/bhab120) describe.

Each stack has an .xls table (one row per synapse, exported by EspINA) and a .seg file, a zip archive
with the voxels of every segmented synapse. Both are streamed into memory; nothing is written to disk.

Where the parameters come from
------------------------------
- Voxel 5 x 5 x 20 nm, image 2048 x 1536 pixels: Methods, Three-Dimensional Electron Microscopy.
- Shrinkage factors 0.90 (volume), 0.93 (area), 0.97 (linear): the claims file's opening comment,
  from the same section.
- Counting frame rule (three exclusion and three acceptance planes): Methods, Direct Counting Method.
  The position of the planes is not in the paper or the files. It is an ASSUMPTION, see `FRAMES`.
- SAS (synaptic apposition surface): the algorithm the paper cites, Morales et al. 2013,
  doi:10.3389/fnana.2013.00020, section "SAS extraction" (distance map, Gaussian smoothing with
  c_s = 0.67, planar template on the oriented bounding box, deformation along the normal by the
  gradient, clipping by the segmentation). The files hold no SAS areas. The grid spacing (10 nm) and
  the step schedule of the deformation are standard numerical choices.
- F, G and K functions: Methods, Spatial Distribution Analysis of Synapses. Kaplan-Meier edge
  correction for F and G and translation correction for K, the choices `envelope` makes in Spatstat
  for F3est, G3est ("km") and K3est ("translation"), are standard choices, as the criterion says.
"""

import collections
import io
import json
import re
import urllib.parse
import zipfile
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd
import scipy.ndimage as ndi
import scipy.stats as st
import xlrd

KG_ID = "020ce3e4-64e6-4901-b715-aa82f264fcc6"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
VOXEL = np.array([5.0, 5.0, 20.0])  # nm
IMAGE = np.array([2048 * 5.0, 1536 * 5.0])  # nm, x and y
SHRINK_VOLUME, SHRINK_AREA, SHRINK_LINEAR = 0.90, 0.93, 0.97
AUTOPSY, BIOPSY = ["AB1", "AB2", "AB3"], ["H18", "H38"]

# Margins (nm) between the image borders and the planes of the counting frame, (x and y, z), on each
# side. ASSUMPTION, as the paper does not print them. "A": 520 nm in x and y gives the frame area the
# paper prints for its disectors (60.69 um2, Methods, Disector Method); 200 nm in z then gives the CF
# volumes of Supplementary Table 1 to within a few percent. "B": 500 nm on every side. "C": 300 nm on
# every side, which gives about the same volume as A with another shape.
FRAMES = {"A": (520.0, 200.0), "B": (500.0, 500.0), "C": (300.0, 300.0)}


# ---------------------------------------------------------------- loading
def list_files():
    with fsspec.open(BASE + "?limit=500") as f:
        return json.loads(f.read())["objects"]


def read_file(name):
    with fsspec.open(BASE + "/" + urllib.parse.quote(name)) as f:
        return io.BytesIO(f.read())


def read_table(buffer, stack):
    """All rows of an EspINA .xls export."""
    tables = []
    for sheet in xlrd.open_workbook(file_contents=buffer.getvalue()).sheets():
        rows = [sheet.row_values(i) for i in range(sheet.nrows)]
        tables.append(pd.DataFrame(rows[1:], columns=rows[0]).assign(sheet=sheet.name))
    return pd.concat(tables, ignore_index=True).assign(stack=stack, case=stack.split("-")[0])


def read_segmentations(buffer):
    """Name, category and voxel indices (x, y, z) of every object in a .seg file, and the stack bounds."""
    archive = zipfile.ZipFile(buffer)
    lines = archive.read("content.dot").decode("utf8", "replace").split("\n")
    nodes = [
        [x.strip() for x in lines[i : i + 4]]
        for i, line in enumerate(lines)
        if re.fullmatch(r"\{[0-9a-f-]{36}\}", line.strip())
    ]
    start = max(i for i, line in enumerate(lines) if line.strip() == "e")
    edges = [m for m in (re.match(r"\s*(\d+) (\d+)\s+\S+", x) for x in lines[start + 1 :]) if m]
    files = collections.defaultdict(list)
    for name in archive.namelist():
        if re.search(r"/\d+_VolumetricData_\d+\.mhd$", name):
            files[name.split("/")[1]].append(name)
    objects = []
    for m in edges:
        a, b = int(m[1]), int(m[2])
        if nodes[a][1] != "box" or nodes[b][1] != "ellipse":
            continue
        parts = []
        for name in files[nodes[a][0]]:
            header = archive.read(name).decode()
            offset = np.array(re.search("Offset = (.*)", header)[1].split(), float)
            dims = np.array(re.search("DimSize = (.*)", header)[1].split(), int)
            block = np.frombuffer(archive.read(name[:-3] + "raw"), np.uint8).reshape(dims[::-1])
            k, j, i = np.nonzero(block)
            parts.append(np.c_[i, j, k] + np.round(offset / VOXEL).astype(int))
        category = re.search("Category=([^;]*)", nodes[b][3])[1].split("/")[-1]
        objects.append((nodes[b][2], category, np.concatenate(parts)))
    channel = next(n[0] for n in nodes if n[1] == "box" and n[2].startswith("ChannelReader"))
    xml = archive.read(f"Filters/{channel}/outputs.xml").decode()
    bounds = [float(x) for x in re.findall(r"-?[\d.]+", re.search('bounds="([^"]*)"', xml)[1])]
    return objects, np.array(bounds).reshape(3, 2)


def load(workers=5):
    """(synapses, stacks). One row per synapse of the tables, with its voxels, and one per stack."""
    names = [o["name"] for o in list_files()]
    xls = sorted(n for n in names if n.endswith(".xls"))
    seg = sorted(n for n in names if n.endswith(".seg"))
    with ThreadPoolExecutor(workers) as pool:
        buffers = dict(zip(xls + seg, pool.map(read_file, xls + seg)))
    synapses, stacks = [], []
    for x, s in zip(xls, seg):
        stack = x.split("/")[1]
        assert s.split("/")[1] == stack
        table = read_table(buffers.pop(x), stack)
        objects, bounds = read_segmentations(buffers.pop(s))
        centroid = {tuple(np.round(v.mean(0) * VOXEL, 1)): i for i, (_, _, v) in enumerate(objects)}
        keys = table[["Centroid X", "Centroid Y", "Centroid Z"]].astype(float).round(1)
        index = [centroid[tuple(k)] for k in keys.values]  # a KeyError means that a row has no voxels
        assert len(set(index)) == len(index)
        table["voxels"] = [objects[i][2] for i in index]
        table["seg_category"] = [objects[i][1] for i in index]
        synapses.append(table)
        doubtful = [o for i, o in enumerate(objects) if i not in set(index)]
        stacks.append(
            dict(stack=stack, case=stack.split("-")[0], sections=int(round((bounds[2, 1] - bounds[2, 0]) / 20)),
                 bounds=bounds, segmented=len(objects), not_in_table=len(doubtful),
                 not_in_table_categories=sorted({o[1] for o in doubtful}))
        )
    synapses = pd.concat(synapses, ignore_index=True)
    low = np.array([v.min(0) * VOXEL - VOXEL / 2 for v in synapses.voxels])
    high = np.array([v.max(0) * VOXEL + VOXEL / 2 for v in synapses.voxels])
    for i, a in enumerate("xyz"):
        synapses[a] = synapses[f"Centroid {a.upper()}"].astype(float)
        synapses[a + "0"], synapses[a + "1"] = low[:, i], high[:, i]
    return synapses, pd.DataFrame(stacks).set_index("stack")


# ---------------------------------------------------------------- image position and counting frame
def image_offset(synapses, stacks, stack):
    """Position (nm) of the image in x and y in every section of the registered stack.

    Registration shifts each section, and the files hold no images. EspINA exports the distance d of
    each synapse to each image border. The border surface cannot enter the ball of radius d around any
    voxel of the synapse, so each synapse bounds the border from one side: from above for the left and
    top borders, from below for the right and bottom ones, which lie one image size further. The
    tightest bounds are taken over all synapses, together with the bounds of the stack itself. Returns
    the midpoint, and the gap between the bounds."""
    g = synapses[synapses["stack"] == stack]
    n = stacks.loc[stack, "sections"]
    z = np.arange(n) * 20.0
    offsets, gaps = [], []
    for axis, (near, far) in enumerate([("Left", "Right"), ("Top", "Bottom")]):
        span = stacks.loc[stack, "bounds"][axis]
        upper = np.full(n, span[1] - IMAGE[axis])
        lower = np.full(n, span[0])
        for v, dn, df in zip(g.voxels, g[near + " Distance"], g[far + " Distance"]):
            p = v * VOXEL
            # per section of the synapse, its extreme voxels suffice
            for pick, d, sign in ((np.argmin, dn, 1), (np.argmax, df, -1)):
                q = p[pick(p[:, axis])]
                inside = np.abs(z - q[2]) < d
                reach = np.sqrt(d**2 - (z[inside] - q[2]) ** 2)
                if sign == 1:
                    upper[inside] = np.minimum(upper[inside], q[axis] - reach)
                else:
                    lower[inside] = np.maximum(lower[inside], q[axis] + reach - IMAGE[axis])
        offsets.append((upper + lower) / 2)
        gaps.append(upper - lower)
    return np.array(offsets).T, np.array(gaps).T


def frame_position(synapses, stacks):
    """Lowest and highest coordinate of each synapse within the image, in x, y and z (nm)."""
    out = np.zeros((len(synapses), 6))
    for stack in stacks.index:
        offset, _ = image_offset(synapses, stacks, stack)
        for i in np.flatnonzero(synapses["stack"] == stack):
            v = synapses.voxels.iloc[i]
            p = v * VOXEL
            p[:, :2] -= offset[np.clip(v[:, 2], 0, len(offset) - 1)]
            out[i] = np.r_[p.min(0) - VOXEL / 2, p.max(0) + VOXEL / 2]
    return out


def counted(position, sections, frame, exclusion="low"):
    """Direct counting rule. A synapse is counted when it meets the frame and touches no exclusion plane.
    `exclusion` says which three faces exclude, those at the low or the high coordinates; the paper
    does not say, and both are unbiased."""
    margin = np.array([frame[0], frame[0], frame[1]])
    size = np.c_[np.full(len(sections), IMAGE[0]), np.full(len(sections), IMAGE[1]), np.asarray(sections) * 20.0]
    position = position + [0, 0, 10.0, 0, 0, 10.0]  # sections start at z = -10 nm
    low, high = position[:, :3], position[:, 3:]
    if exclusion == "low":
        return ((low > margin) & (low < size - margin)).all(1)
    return ((high < size - margin) & (high > margin)).all(1)


def frame_volume(sections, frame):
    """Volume of the counting frame in um3, not corrected for shrinkage."""
    return np.prod(IMAGE - 2 * frame[0]) * (np.asarray(sections) * 20.0 - 2 * frame[1]) / 1e9


# ---------------------------------------------------------------- size and topology
def sas(voxels, spacing=10.0, cs=0.67, iterations=400):
    """Area (nm2, not corrected) of the synaptic apposition surface, after Morales et al. (2013), and
    the area of its largest hole and the number of separate parts of the segmentation."""
    pad = np.array([12, 12, 4])
    origin = voxels.min(0) - pad
    mask = np.zeros(voxels.max(0) - origin + pad + 1, bool)
    mask[tuple((voxels - origin).T)] = True
    distance = ndi.distance_transform_edt(mask, VOXEL) - ndi.distance_transform_edt(~mask, VOXEL)
    # voxel centres next to the border are half a voxel inside or outside; the zero level is between
    smooth = ndi.gaussian_filter(distance, cs * distance.max() / VOXEL)
    points = (voxels - origin) * VOXEL
    # oriented bounding box from the covariance of the object, as vtkOBBTree computes it
    _, axes = np.linalg.eigh(np.cov(points.T) + np.diag(VOXEL**2 / 12))
    normal, e1, e2 = axes[:, 0], axes[:, 2], axes[:, 1]
    centre = np.argwhere(smooth >= smooth.max() - 1e-6).mean(0) * VOXEL
    a, b = (points - centre) @ e1, (points - centre) @ e2
    u = np.arange(a.min() - 20, a.max() + 20 + spacing, spacing)
    w = np.arange(b.min() - 20, b.max() + 20 + spacing, spacing)
    base = centre + u[:, None, None] * e1 + w[None, :, None] * e2
    slope = np.stack(np.gradient(smooth, *VOXEL)).transpose(1, 2, 3, 0) @ normal
    height = np.zeros(base.shape[:2])

    def sample(volume, h, order=1):
        q = (base + h[..., None] * normal) / VOXEL
        return ndi.map_coordinates(volume, q.transpose(2, 0, 1), order=order, mode="nearest")

    for k in range(iterations):
        move = sample(slope, height) * max(1.0, 5.0 * (1 - k / (iterations / 2)))
        height += move
        if np.abs(move).mean() < 0.01:
            break
    # clip: the parts outside the segmentation are removed, on a grid four times finer
    fine = 4
    uu = (np.arange((len(u) - 1) * fine) + 0.5) / fine
    ww = (np.arange((len(w) - 1) * fine) + 0.5) / fine
    grid = np.meshgrid(uu, ww, indexing="ij")
    hf = ndi.map_coordinates(height, grid, order=1)
    q = centre + (u[0] + grid[0] * spacing)[..., None] * e1 + (w[0] + grid[1] * spacing)[..., None] * e2
    q = (q + hf[..., None] * normal) / VOXEL
    inside = ndi.map_coordinates(mask.astype(np.uint8), q.transpose(2, 0, 1), order=0, mode="constant") > 0
    g0, g1 = np.gradient(hf, spacing / fine)
    cell = np.sqrt(1 + g0**2 + g1**2) * (spacing / fine) ** 2
    outside, count = ndi.label(~inside)
    holes = [0.0]
    if count > 1:
        border = set(np.unique(np.r_[outside[0], outside[-1], outside[:, 0], outside[:, -1]]))
        sizes = np.bincount(outside.ravel(), cell.ravel())
        holes += [sizes[i] for i in range(1, count + 1) if i not in border]
    parts = np.sort(np.bincount(ndi.label(mask, np.ones((3, 3, 3)))[0].ravel())[1:])[::-1]
    second = parts[1] / parts[0] if len(parts) > 1 else 0.0
    return float(cell[inside].sum()), float(max(holes)), len(parts), float(second)


# ---------------------------------------------------------------- statistics
def chi2_2x2(a, b, c, d):
    """P values of a chi-square test on [[a, b], [c, d]], without and with Yates' correction."""
    table = [[a, b], [c, d]]
    if min(np.sum(table, 0)) == 0 or min(np.sum(table, 1)) == 0:
        return np.nan, np.nan
    return tuple(st.chi2_contingency(table, correction=c)[1] for c in (False, True))


def csr_functions(points, box, r, grid):
    """F, G (Kaplan-Meier) and K (translation) of points in a box with a corner at 0."""
    from scipy.spatial import cKDTree

    tree = cKDTree(points)
    volume, n = np.prod(box), len(points)
    border = np.minimum(points, box - points).min(1)
    nearest = tree.query(points, k=2)[0][:, 1]
    to_point = tree.query(grid)[0]
    grid_border = np.minimum(grid, box - grid).min(1)

    def km(d, c):
        time, seen = np.minimum(d, c), d <= c
        bins = np.r_[r, np.inf]
        events = np.histogram(time[seen], bins)[0]
        leaving = np.histogram(time, bins)[0]
        at_risk = len(time) - np.r_[0, np.cumsum(leaving)[:-1]]
        hazard = np.where(at_risk > 0, events / np.maximum(at_risk, 1), 0)
        return np.r_[0, 1 - np.cumprod(1 - hazard)[:-1]]

    pairs = tree.query_pairs(r[-1], output_type="ndarray")
    delta = np.abs(points[pairs[:, 0]] - points[pairs[:, 1]])
    weight = 2 / np.prod(box - delta, axis=1)
    lengths = np.sqrt((delta**2).sum(1))
    sums = np.histogram(lengths, np.r_[r, np.inf], weights=weight)[0]
    k = np.r_[0, np.cumsum(sums)[:-1]] * volume**2 / (n * (n - 1))
    return km(to_point, grid_border), km(nearest, border), k
E
cat > $TMPDIR/h.py <<'E'
import sys,time;sys.path.insert(0,'entries/cano-astorga-2021')
from fibsem_synapses import *
from multiprocessing import Pool
t=time.time();S,K=load();print('load',time.time()-t,len(S)); print(K.drop(columns='bounds'))
for s in K.index:
    o,g=image_offset(S,K,s);print(s,'gap x med/max',np.median(g[:,0]).round(),g[:,0].max().round(),g[:,0].min().round(),'y',np.median(g[:,1]).round(),g[:,1].max().round(),g[:,1].min().round(),'range',(o.max(0)-o.min(0)).round(), 'expected',(K.loc[s,'bounds'][:2,1]-K.loc[s,'bounds'][:2,0]-IMAGE).round())
P=frame_position(S,K);print('pos',time.time()-t)
sec=S['stack'].map(K.sections).values
print('outside image',(P[:,:2]<-20).any(1).sum(),(P[:,3:5]>IMAGE+20).any(1).sum())
with Pool(4) as p: R=p.map(sas,list(S.voxels),chunksize=8)
S[['sas','hole','parts','second']]=R;print('sas',time.time()-t)
for f,m in FRAMES.items():
    for e in('low','high'): S[f+e]=counted(P,sec,m,e)
S[['px0','py0','pz0','px1','py1','pz1']]=P
S.drop(columns='voxels').to_pickle('S.pkl');K.to_pickle('K.pkl')
E
cd $TMPDIR && time v/bin/python h.py
```

```
load 20.351089239120483 2255
             case  sections  segmented  not_in_table not_in_table_categories
stack                                                                       
AB1-T2-L3-S1  AB1       292        206             0                      []
AB1-T2-L3-S2  AB1       291         56             0                      []
AB1-T2-L3-S3  AB1       292        240             2               [Dudosas]
AB2-T2-L3-S1  AB2       317        322             0                      []
AB2-T2-L3-S2  AB2       311        309             0                      []
AB3-T2-L3-S1  AB3       294        230             4               [Dudosas]
AB3-T2-L3-S2  AB3       298        205             0                      []
H18-T2-L3-S1  H18       275        291             5               [Dudosas]
H38-T2-L3-S1  H38       285        194            16               [Dudosas]
H38-T2-L3-S2  H38       275        237             8               [Dudosas]
AB1-T2-L3-S1 gap x med/max -5.0 306.0 -16.0 y 85.0 356.0 22.0 range [ 600. 2041.] expected [ 775. 2265.]
AB1-T2-L3-S2 gap x med/max 221.0 1949.0 -23.0 y 535.0 5225.0 108.0 range [1436. 2290.] expected [2510. 5225.]
AB1-T2-L3-S3 gap x med/max 23.0 968.0 -30.0 y 87.0 672.0 39.0 range [1305. 2937.] expected [1830. 3250.]
AB2-T2-L3-S1 gap x med/max 14.0 474.0 -1064.0 y -229.0 267.0 -875.0 range [3414. 3429.] expected [3555. 3840.]
AB2-T2-L3-S2 gap x med/max -7.0 145.0 -19.0 y 57.0 123.0 3.0 range [ 757. 1402.] expected [ 850. 1480.]
AB3-T2-L3-S1 gap x med/max -7.0 63.0 -23.0 y 60.0 130.0 39.0 range [297. 286.] expected [330. 375.]
AB3-T2-L3-S2 gap x med/max 79.0 882.0 -15.0 y 163.0 598.0 53.0 range [1450. 1219.] expected [2020. 1540.]
[... 11 more lines not kept]
```

**Agent**

The image position is pinned to within about 100 nm for most sections. Now the results tables.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > r.py <<'E'
import sys;sys.path.insert(0,'entries/cano-astorga-2021')
from fibsem_synapses import *
S=pd.read_pickle('S.pkl');K=pd.read_pickle('K.pkl');S['AS']=S.Category=='Asymmetric'
pd.set_option('display.width',250);pd.set_option('display.max_columns',40)
print('outside by stack',S[(S.px0<-20)|(S.py0<-20)|(S.px1>IMAGE[0]+20)|(S.py1>IMAGE[1]+20)].groupby('stack').size().to_dict())
pubN={'AB1':(605,576,29,1032,.54),'AB2':(395,372,23,715,.50),'AB3':(337,307,30,688,.44),'H18':(684,638,46,977,.63),'H38':(661,614,47,915,.66)}
for f,m in FRAMES.items():
    K['V'+f]=frame_volume(K.sections,m)
    for e in('low','high'):
        c=S[S[f+e]];n=c.groupby('stack').size();K['n'+f+e]=n;K['d'+f+e]=n/K['V'+f]*.9
print(K[[c for c in K if c[0] in'Vdn' and c!='not_in_table' and c!='not_in_table_categories']].round(2).T)
for f in FRAMES:
    print(f,K.groupby('case')[['V'+f,'n'+f+'low','n'+f+'high','d'+f+'low']].agg({'V'+f:'sum','n'+f+'low':'sum','n'+f+'high':'sum','d'+f+'low':['mean','std']}).round(2).assign(pub=pd.Series(pubN)))
print(S[S.Alow].groupby(['case','AS']).size().unstack())
print(S.groupby(['case','AS']).size().unstack())
pub={'AB1':79289,'AB2':108002,'AB3':122857,'H38':105976,'H18':84376};pubs={'AB1':35181,'AB2':53190,'AB3':78145,'H38':76629,'H18':49594}
for lab,g in [('all',S),('CF',S[S.Alow])]:
    x=g[g.AS].groupby('case').sas.agg(['mean','median','sem','size']).assign(pub=pd.Series(pub));y=g[~g.AS].groupby('case').sas.agg(['mean','size']).assign(pub=pd.Series(pubs));print(lab);print(x.round(0));print(y.round(0))
    print(g[g.AS].groupby('stack').sas.agg(['mean','size']).round(0).T)
g=S[S.Alow&S.AS]
P=pd.DataFrame({'AB1':(9.5,1.0),'AB2':(18.3,1.3),'AB3':(19.5,.7),'H38':(8,2),'H18':(13.6,.5)},index=['perf','frag']).T
for t in (0,250,500,1000,2000,4000): P[f'h{t}']=g.groupby('case').hole.apply(lambda h:100*(h>t).mean())
for t in (0,.05,.1,.2): P[f'f{t}']=g.groupby('case').second.apply(lambda h:100*(h>t).mean())
print(P.round(1))
E
v/bin/python r.py; date -u
```

```
/tmp/claude-1001/r.py:13: Pandas4Warning: Setting a new column on a DataFrame with a MultiIndex using a key that is not a full-length tuple is deprecated and will raise in a future version. DataFrame.assign cannot take a tuple key; use df[('pub', '')] = ... instead.
  print(f,K.groupby('case')[['V'+f,'n'+f+'low','n'+f+'high','d'+f+'low']].agg({'V'+f:'sum','n'+f+'low':'sum','n'+f+'high':'sum','d'+f+'low':['mean','std']}).round(2).assign(pub=pd.Series(pubN)))
/tmp/claude-1001/r.py:13: Pandas4Warning: Setting a new column on a DataFrame with a MultiIndex using a key that is not a full-length tuple is deprecated and will raise in a future version. DataFrame.assign cannot take a tuple key; use df[('pub', '')] = ... instead.
  print(f,K.groupby('case')[['V'+f,'n'+f+'low','n'+f+'high','d'+f+'low']].agg({'V'+f:'sum','n'+f+'low':'sum','n'+f+'high':'sum','d'+f+'low':['mean','std']}).round(2).assign(pub=pd.Series(pubN)))
/tmp/claude-1001/r.py:13: Pandas4Warning: Setting a new column on a DataFrame with a MultiIndex using a key that is not a full-length tuple is deprecated and will raise in a future version. DataFrame.assign cannot take a tuple key; use df[('pub', '')] = ... instead.
  print(f,K.groupby('case')[['V'+f,'n'+f+'low','n'+f+'high','d'+f+'low']].agg({'V'+f:'sum','n'+f+'low':'sum','n'+f+'high':'sum','d'+f+'low':['mean','std']}).round(2).assign(pub=pd.Series(pubN)))
outside by stack {'AB1-T2-L3-S2': 1, 'AB2-T2-L3-S1': 19, 'AB2-T2-L3-S2': 3, 'H18-T2-L3-S1': 14, 'H38-T2-L3-S1': 3, 'H38-T2-L3-S2': 1}
stack   AB1-T2-L3-S1  AB1-T2-L3-S2  AB1-T2-L3-S3  AB2-T2-L3-S1  AB2-T2-L3-S2  AB3-T2-L3-S1  AB3-T2-L3-S2  H18-T2-L3-S1  H38-T2-L3-S1  H38-T2-L3-S2
VA            332.32        331.10        332.32        362.86        355.53        334.76        339.65        311.55        323.77        311.55
nAlow         166.00         54.00        192.00        237.00        232.00        184.00        170.00        196.00        133.00        171.00
dAlow           0.45          0.15     
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > n.py <<'E'
import sys;sys.path.insert(0,'entries/cano-astorga-2021')
from fibsem_synapses import *
from scipy.spatial import cKDTree
S=pd.read_pickle('S.pkl');K=pd.read_pickle('K.pkl')
C=S[['x','y','z']].values
pub={'AB1':(835,58),'AB2':(760,86),'AB3':(857,94),'H38':(707,72),'H18':(721,59)}
S['nnall']=np.nan
for s in K.index:
    i=np.flatnonzero(S['stack']==s);S.loc[i,'nnall']=cKDTree(C[i]).query(C[i],k=2)[0][:,1]/.97
    for f in 'ABC':
        j=i[S[f+'low'].values[i]];S.loc[j,'nn'+f]=cKDTree(C[j]).query(C[j],k=2)[0][:,1]/.97
for f in 'ABC':
    g=S[S[f+'low']]; st_=g.groupby('stack')[['nn'+f,'nnall']].mean(); 
    if f=='A': print(st_.round(0).T)
    r=st_.groupby(lambda s:s.split('-')[0]).mean().add_suffix(' stacks').join(g.groupby('case')[['nn'+f,'nnall']].mean().add_suffix(' pooled'));r['pub']=pd.Series(pub);print(f);print(r.round(0))
print('phys',(S['Physical Size']/S['Size']).describe()[['min','max']].tolist(), 'feret',S.groupby('stack')['Feret Diameter'].mean().round().to_dict())
print(S.groupby('stack')['nnall'].min().round())
E
cat > o.py <<'E'
import sys;sys.path.insert(0,'entries/cano-astorga-2021')
from fibsem_synapses import *
import base64
S,K=load()
for s in K.index:
    g=S[S['stack']==s];O={};pairs=collections.Counter()
    for n,v in zip(g.index,g.voxels):
        for k in map(tuple,v):
            for m in O.setdefault(k,[]): pairs[(m,n)]+=1
            O[k].append(n)
    big=[(S.Name[a],S.Name[b],c,S['Size'][a],S['Size'][b]) for (a,b),c in pairs.items() if c>.2*min(S['Size'][a],S['Size'][b])]
    print(s,'overlapping pairs',len(pairs),'>20%:',big[:8])
for o in list_files():
    if o['name'].endswith('.seg') and 'H38' in o['name']:
        z=zipfile.ZipFile(read_file(o['name']))
        for n in z.namelist():
            if n.startswith('Extensions'):
                x=z.read(n).decode()
                m=re.search('Name="Notes">([^<]*)',x)
                if m: print(o['name'][-12:],re.search('Segmentation Name="([^"]*)',x)[1],':',base64.b64decode(m[1])[9:].decode('utf-16-be','replace'))
E
cat > p.py <<'E'
import sys;sys.path.insert(0,'entries/cano-astorga-2021')
import fibsem_synapses as F;from fibsem_synapses import *
from multiprocessing import Pool
src=open(F.__file__).read()
i=src.index('def sas(');j=src.index('# ----',i)
base=src[i:j]
line='    inside = ndi.map_coordinates(mask.astype(np.uint8), q.transpose(2, 0, 1), order=0, mode="constant") > 0\n'
assert line in base
v1=base.replace('def sas(','def sas1(').replace(line,'    inside = ndi.map_coordinates(distance, q.transpose(2, 0, 1), order=1) > 0\n')
v2=base.replace('def sas(','def sas2(').replace(line,'    inside = ndi.map_coordinates(smooth, q.transpose(2, 0, 1), order=1) > 0\n')
exec(v1+v2)
def both(v): return sas(v)[:2]+sas1(v)[:2]+sas2(v)[:2]
if __name__=='__main__':
    S,K=load();S=S.groupby('stack').sample(n=50,random_state=0)
    with Pool(3) as p: R=np.array(p.map(both,list(S.voxels),chunksize=8))
    S[['vox','hv','lin','hl','smo','hs']]=R;S=S[S.Category=='Asymmetric']
    print(S[['vox','lin','smo']].mean(),(S.lin/S.vox).describe(),(S.smo/S.vox).describe())
    print(S.groupby('stack')[['vox','lin','smo']].mean().round(0))
    print({k:[(S[k]>t).mean().round(3) for t in(0,500,2000)] for k in('hv','hl','hs')})
E
v/bin/python n.py > n.out 2>&1 & v/bin/python o.py > o.out 2>&1 & v/bin/python p.py > p.out 2>&1 & wait; cat n.out o.out p.out
```

```
stack  AB1-T2-L3-S1  AB1-T2-L3-S2  ...  H38-T2-L3-S1  H38-T2-L3-S2
nnA           784.0         824.0  ...         755.0         732.0
nnall         761.0         824.0  ...         720.0         703.0

[2 rows x 10 columns]
A
       nnA stacks  nnall stacks  nnA pooled  nnall pooled        pub
stack                                                               
AB1         778.0         763.0       763.0         743.0  (835, 58)
AB2         722.0         692.0       722.0         692.0  (760, 86)
AB3         764.0         744.0       764.0         744.0  (857, 94)
H18         768.0         732.0       768.0         732.0  (721, 59)
H38         743.0         712.0       742.0         711.0  (707, 72)
B
       nnB stacks  nnall stacks  nnB pooled  nnall pooled        pub
stack                                                               
AB1         776.0         750.0       765.0         734.0  (835, 58)
AB2         727.0         689.0       727.0         689.0  (760, 86)
AB3         767.0         742.0       767.0         742.0  (857, 94)
H18         772.0         727.0       772.0         727.0  (721, 59)
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > q.py <<'E'
import sys,time,zlib;sys.path.insert(0,'entries/cano-astorga-2021')
from fibsem_synapses import *
from multiprocessing import Pool
S=pd.read_pickle('S.pkl');K=pd.read_pickle('K.pkl')
R=np.linspace(0,2000,101)
def pts(s,mode):
    g=S[S['stack']==s];m=np.array([520,520,200.]);box=np.r_[IMAGE,K.sections[s]*20.]
    # position within image of centroid
    c=np.c_[g.x-(g.x0-g.px0),g.y-(g.y0-g.py0),g.z+10]
    if mode=='a': c=c[g.Alow.values]-m;box=box-2*m
    k=((c>0)&(c<box)).all(1);return c[k],box,(~k).sum()
def env(a):
    s,mode,seed,null=a
    rng=np.random.default_rng(seed);p,box,dr=pts(s,mode)
    if null: p=rng.uniform(size=p.shape)*box
    ax=[ (np.arange(n)+.5)/n*b for n,b in zip((30,24,18),box)];grid=np.stack(np.meshgrid(*ax,indexing='ij'),-1).reshape(-1,3)
    o=csr_functions(p,box,R,grid);sim=[csr_functions(rng.uniform(size=p.shape)*box,box,R,grid) for _ in range(99)]
    out=[]
    for i in range(3):
        a_=np.array([x[i] for x in sim]);out.append(((o[i]>a_.max(0)+1e-12),(o[i]<a_.min(0)-1e-12)))
    return s,mode,len(p),dr,out
if __name__=='__main__':
    t=time.time()
    J=[(s,m,zlib.crc32(b"cano-astorga-2021/suppfig4-random-spatial-distribution")+j,n) for j,s in enumerate(K.index) for m in 'ab' for n in (0,1)]
    with Pool(4) as p: r=p.map(env,J,chunksize=1)
    for j,(s,m,n,dr,o) in zip(J,r):
        fr=S[S['stack']==s]['Feret Diameter'].mean()
        print(s,m,'null' if j[3] else 'data',n,dr,*[f"{k}: up {R[u].min() if u.any() else '-'}..{R[u].max() if u.any() else '-'} ({u.sum()}) dn {R[d].min() if d.any() else '-'}..{R[d].max() if d.any() else '-'} ({d.sum()})" for k,(u,d) in zip('FGK',o)])
    print(time.time()-t)
E
cat > s.py <<'E'
import sys;sys.path.insert(0,'entries/cano-astorga-2021')
from fibsem_synapses import *
S=pd.read_pickle('S.pkl');S['AS']=S.Category=='Asymmetric';S['aut']=S.case.isin(AUTOPSY);S['area']=S.sas/.93
for lab,g in {'A':S[S.Alow],'A-noS2':S[S.Alow&(S['stack']!='AB1-T2-L3-S2')],'B':S[S.Blow],'C':S[S.Clow],'Ahigh':S[S.Ahigh],'all':S}.items():
    print('##',lab)
    t=pd.crosstab(g.aut,g.AS);print(t.values.tolist(),'chi2',chi2_2x2(*t.values.ravel()))
    pc=g.groupby('stack').AS.mean().mul(100);print('AS% stacks',pc.groupby(lambda s:s[:3]).mean().round(1).to_dict(),'pooled',g.groupby('case').AS.mean().mul(100).round(1).to_dict())
    for a in(True,False):
        h=g[g.aut==a];x,y=h[h.AS].area,h[~h.AS].area
        print('aut' if a else 'bio',len(x),len(y),'case mean AS %.0f SS %.0f'%(h[h.AS].groupby('case').area.mean().mean(),h[~h.AS].groupby('case').area.mean().mean()),'MW',st.mannwhitneyu(x,y).pvalue,'KS',st.ks_2samp(x,y).pvalue,'med',x.median().round(),y.median().round())
    x,y=g[g.AS&g.aut],g[g.AS&~g.aut]
    print('AS a vs b: KS',st.ks_2samp(x.area,y.area),'MWsyn',st.mannwhitneyu(x.area,y.area).pvalue,'MWcase',st.mannwhitneyu(x.groupby('case').area.mean(),y.groupby('case').area.mean()).pvalue,'noH38',st.ks_2samp(x.area,y[y.case=='H18'].area).pvalue)
E
v/bin/python q.py >q.out 2>&1 & v/bin/python s.py > s.out 2>&1& wait; cat q.out s.out
```

```
AB1-T2-L3-S1 a data 159 7 F: up 460.0..1000.0 (26) dn -..- (0) G: up -..- (0) dn 400.0..400.0 (1) K: up -..- (0) dn 340.0..380.0 (3)
AB1-T2-L3-S1 a null 159 7 F: up -..- (0) dn -..- (0) G: up -..- (0) dn -..- (0) K: up -..- (0) dn -..- (0)
AB1-T2-L3-S1 b data 206 0 F: up 280.0..1300.0 (51) dn -..- (0) G: up 1080.0..1080.0 (1) dn 360.0..400.0 (3) K: up 1800.0..1940.0 (8) dn 320.0..400.0 (5)
AB1-T2-L3-S1 b null 206 0 F: up -..- (0) dn -..- (0) G: up 560.0..600.0 (2) dn -..- (0) K: up -..- (0) dn -..- (0)
AB1-T2-L3-S2 a data 54 0 F: up 200.0..200.0 (1) dn 1320.0..1400.0 (5) G: up -..- (0) dn -..- (0) K: up 60.0..2000.0 (60) dn -..- (0)
AB1-T2-L3-S2 a null 54 0 F: up -..- (0) dn -..- (0) G: up -..- (0) dn -..- (0) K: up -..- (0) dn -..- (0)
AB1-T2-L3-S2 b data 56 0 F: up 240.0..720.0 (24) dn -..- (0) G: up 60.0..1280.0 (27) dn -..- (0) K: up 60.0..2000.0 (68) dn -..- (0)
AB1-T2-L3-S2 b null 56 0 F: up -..- (0) dn -..- (0) G: up -..- (0) dn -..- (0) K: up -..- (0) dn -..- (0)
AB1-T2-L3-S3 a data 181 11 F: up 180.0..980.0 (33) dn -..- (0) G: up -..- (0) dn -..- (0) K: up -..- (0) dn -..- (0)
AB1-T2-L3-S3 a null 181 11 F: up -..- (0) dn 140.0..140.0 (1) G: up -..- (0) dn -..- (0) K: up -..- (0) dn -..- (0)
AB1-T2-L3-S3 b data 238 0 F: up 200.0..980.0 (36) dn -..- (0) G: up -..- (0) dn -..- (0) K: up 1220.0..2000.0 (40) dn -..- (0)
AB1-T2-L3-S3 b null 238 0 F: up -..- (0) dn -..- (0) G: up -..- (0) dn -..- (0) K: up -..- (0) dn -..- (0)
AB2-T2-L3-S1 a data 227 10 F: up -..- (0) dn -..- (0) G: up -..- (0) dn -..- (0) K: up -..- (0) dn -..- (0)
AB2-T2-L3-S1 a null 227 10 F: up 240.0..240.0 (1) dn -..- (0) G: up 280.0..380.0 (6) dn -..- (0) K: up 280.0..380.0 (6) dn -..- (0)
AB2-T2-L3-S1 b data 315 7 F: up 200.0..520.0 (5) dn -..- (0) G: up -..- (0) dn 300.0..440.0 (5) K: up -..- (0) dn 320.0..540.0 (11)
AB2-T2-L3-S1 b null 315 7 F: up -..- (0) dn -..- (0) G: up -..- (0) dn -..- (0) K: up -..- (0) dn -..- (0)
AB2-T2-L3-S2 a data 221 11 F: up 200.0..200.0 (1) dn -..- (0) G: up 
[... 61 more lines not kept]
```

**Agent**

The analysis picture is settled. Before writing the notebook I'll check the schema and the entry tool's rules.

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s,indent=0)[:14000])
E
grep -n "def check\|error(\|errors.append\|fail(" tools/entry.py | head -80
```

```
Sun Dec 27 20:34:58 UTC 2026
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
[... 662 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'],n['nbformat'],n['nbformat_minor'])
for i,c in enumerate(n['cells']):
    print('---',i,c['cell_type'],c.get('id'),c['metadata'],''.join(c['source'])[:(1800 if i<3 else 260)])
print(''.join(n['cells'][-1]['source'])[:3000])
E
sed -n 1,30p questions/README.md; ls tests | head; git status --short | head
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
--- 0 markdown 55a2264c {} # Reproducing Fouke et al. (2025) from dandiset 001453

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

**Outside inputs.** The stimulus codes in the files have no names. The names come from the paper's
[... 363 more lines not kept]
```

**Agent**

Plan is fixed. I'm adding the remaining helpers (annotator notes, height-field SAS check, randomness test with its own false-rejection rate), then building the notebook.

**Agent calls Bash**

```bash
cd entries/cano-astorga-2021 && python3 - <<'E'
p='fibsem_synapses.py';s=open(p).read()
s=s.replace('''    channel = next(n[0]''','''    notes = {}
    for name in archive.namelist():
        if name.startswith("Extensions/"):
            text = archive.read(name).decode()
            found = re.search(r'Name="Notes">([^<]*)<', text)
            if found:  # a Qt variant: 9 bytes of header, then UTF-16
                owner = re.search('Segmentation Name="([^"]*)"', text)[1]
                notes[owner] = base64.b64decode(found[1])[9:].decode("utf-16-be", "replace").strip()
    channel = next(n[0]''')
s=s.replace('return objects, np.array(bounds).reshape(3, 2)','return objects, np.array(bounds).reshape(3, 2), notes')
s=s.replace('objects, bounds = read_seg','objects, bounds, notes = read_seg').replace('segmented=len(objects),','notes=notes, segmented=len(objects),')
s=s.replace('import collections\n','import base64\nimport collections\n')
s=s.replace('''name, category and voxel''','''name, category and voxel''')
s=s.replace('''and the stack bounds."""''','''the stack bounds and the annotators' notes."""''')
s=s.replace('''# ---------------------------------------------------------------- statistics
''','''def mid_surface(voxels, spacing=10.0):
    """Check on `sas`: area of the surface midway between the two faces of the segmentation, as a height
    field over its principal plane. It is clipped by the outline of the object seen face on."""
    p = voxels * VOXEL
    _, axes = np.linalg.eigh(np.cov(p.T) + np.diag(VOXEL**2 / 12))
    p = np.concatenate([p + [0, 0, d] for d in (-7.5, -2.5, 2.5, 7.5)])
    q = (p - p.mean(0)) @ axes[:, ::-1]
    i, j = (np.floor((q[:, k] - q[:, k].min()) / spacing).astype(int) + 2 for k in (0, 1))
    shape = (i.max() + 3, j.max() + 3)
    top, bottom = np.full(shape, -1e9), np.full(shape, 1e9)
    np.maximum.at(top, (i, j), q[:, 2])
    np.minimum.at(bottom, (i, j), q[:, 2])
    mask = top > -1e8
    weight = ndi.gaussian_filter(mask.astype(float), 1.0)
    height = ndi.gaussian_filter(np.where(mask, (top + bottom) / 2, 0), 1.0) / np.maximum(weight, 1e-9)
    slopes = []
    for axis in (0, 1):
        ahead, behind = np.roll(mask, -1, axis), np.roll(mask, 1, axis)
        up = np.where(ahead, np.roll(height, -1, axis) - height, 0)
        down = np.where(behind, height - np.roll(height, 1, axis), 0)
        slopes.append((up + down) / np.maximum(ahead.astype(int) + behind, 1) / spacing)
    return float(np.sqrt(1 + slopes[0] ** 2 + slopes[1] ** 2)[mask].sum() * spacing**2)


def measure(voxels):
    return sas(voxels) + (mid_surface(voxels),)


# ---------------------------------------------------------------- statistics
''')
s+='''

R = np.linspace(0, 2000, 101)  # nm, the axis of Supplementary Figure 4


def csr_test(job):
    """Pointwise envelopes of F, G and K from 99 uniform patterns of as many points in the same box
    (Supplementary Figure 4 legend). Returns, for each function, where the data lie above and below,
    and the share of the 99 patterns that would themselves leave the envelope of the other 98, without
    and with the dead space of G (distances below `dead`) ignored."""
    points, box, dead, seed = job
    rng = np.random.default_rng(seed)
    axes = [(np.arange(n) + 0.5) / n * b for n, b in zip((30, 24, 18), box)]
    grid = np.stack(np.meshgrid(*axes, indexing="ij"), -1).reshape(-1, 3)
    data = np.array(csr_functions(points, box, R, grid))
    sims = np.array([csr_functions(rng.uniform(size=points.shape) * box, box, R, grid) for _ in range(99)])
    eps = 1e-12
    above, below = data > sims.max(0) + eps, data < sims.min(0) - eps
    order = np.sort(sims, axis=0)
    high = np.where(sims == order[-1], order[-2], order[-1])
    low = np.where(sims == order[0], order[1], order[0])
    out_high, out_low = sims > high + eps, sims < low - eps
    keep = np.ones((3, len(R)), bool)
    keep[1] = R >= dead
    strict = (out_high | out_low).any((1, 2)).mean()
    lenient = (out_high | (out_low & keep)).any((1, 2)).mean()
    return dict(above=above, below=below, strict=not (above | below).any(),
                lenient=not (above | (below & keep)).any(), null_strict=strict, null_lenient=lenient)
'''
open(p,'w').write(s)
E
cat > entry.yaml <<'E'
schema_version: 1
name: cano-astorga-2021
type: reproduction
title: 3D synaptic organization of layer III of the human temporal cortex (Cano-Astorga et al. 2021)
description: Tests the density, type, size and spatial distribution findings of Cano-Astorga, DeFelipe
  and Alonso-Nanclares (2021) on EBRAINS 10.25493/5F04-N97, which holds EspINA segmentations of 10 of
  the paper's 22 FIB/SEM stacks, from 5 of its 8 cases. The synaptic apposition surface is computed
  from the segmented voxels. Synaptic shapes, postsynaptic targets and the images are not in the
  dataset.
license: Apache-2.0
notebooks:
- path: reproduce_cano_astorga_2021.ipynb
  title: Reproducing Cano-Astorga et al. (2021) from EBRAINS 5F04-N97
  runtime_minutes: 4
helpers:
- fibsem_synapses.py
related:
- id: ebrains:5f04-n97/v1
  relation: uses_data
- id: doi:10.1093/cercor/bhab120
  relation: reproduces
E
printf 'aiohttp\nfsspec\nmatplotlib\nnumpy\npandas\nrequests\nscipy\nxlrd\n' > requirements.in
cd ../.. && (python tools/entry.py lock entries/cano-astorga-2021 2>&1 | tail -5); sed -n 220,250p tools/entry.py; grep -rl "ebrains:" entries/*/entry.yaml | head -3 | xargs grep -h "ebrains:"; python3 -c "
import yaml
for c in yaml.safe_load(open('claims/cano-astorga-2021.yaml'))['claims']: print(c['id'],c.get('data',''))"
```

```
wrote cano-astorga-2021/requirements.lock.txt (Python 3.13, with hashes)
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
                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
    helper_code = "\n".join((entry_dir / h).read_text() for h in helpers if (entry_dir / h).is_file())

    for name in [n for n in listed if n in present]:
        path = entry_dir / name
        nb = nbformat.read(path, as_version=4)
        if any(c.cell_type == "code" and (c.get("outputs") or c.get("execution_count")) for c in nb.cells):
            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/^KG_ID = /DATASET, VERSION = "ebrains:5f04-n97", "v1"  # doi:10.25493\/5F04-N97\nKG_ID = /' entries/cano-astorga-2021/fibsem_synapses.py
cat > $TMPDIR/build.py <<'PY'
import yaml,nbformat as nbf,textwrap,json,os,sys
ROOT=''
C={c['id']:c for c in yaml.safe_load(open(ROOT+'claims/cano-astorga-2021.yaml'))['claims']}
cells=[]
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip('\n')))
def code(s,*tags):
    c=nbf.v4.new_code_cell(s.strip('\n'));
    if tags: c.metadata['tags']=list(tags)
    cells.append(c)
def claim(i,extra=''): md(f"## {i}\n\n"+textwrap.fill(C[i]['statement'],96,initial_indent='> ',subsequent_indent='> ')+('\n\n'+extra.strip() if extra else ''))
exec(open(os.path.join(os.path.dirname(__file__),'cells.py')).read())
nb=nbf.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
for k,c in enumerate(nb.cells): c['id']=f"c{k:03d}"
nbf.write(nb,ROOT+'entries/cano-astorga-2021/reproduce_cano_astorga_2021.ipynb')
PY
cat > $TMPDIR/cells.py <<'PY'
md(HEADER if 'HEADER' in globals() else 'HEADER')
code('''
import time
from concurrent.futures import ProcessPoolExecutor
from zlib import crc32

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as st
from scipy.spatial import cKDTree

import fibsem_synapses as fs
from fibsem_synapses import AUTOPSY, BIOPSY, FRAMES, IMAGE, SHRINK_AREA, SHRINK_LINEAR, SHRINK_VOLUME, VOXEL

pd.set_option("display.width", 180)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_colwidth", 120)
started = time.time()
synapses, stacks = fs.load()
print(f"{fs.DATASET}, version {fs.VERSION}: {len(synapses)} synapses in {len(stacks)} stacks, read in "
      f"{time.time() - started:.0f} s")
''')
md('## Data check')
code('''
print("columns of every table:", [c for c in synapses.columns[:18]])
table = stacks[["case", "sections", "segmented", "not_in_table", "not_in_table_categories"]].copy()
table["AS"] = synapses[synapses.Category == "Asymmetric"].groupby("stack").size()
table["SS"] = synapses[synapses.Category == "Symmetric"].groupby("stack").size()
table["SS"] = table.SS.fillna(0).astype(int)
table["z_max_um"] = (synapses.groupby("stack").z1.max() / 1000).round(2)
table["depth_um"] = table.sections * 0.02
print(table.to_string())
print("\\nrows in the tables:", len(synapses), " autopsy:", synapses.case.isin(AUTOPSY).sum(),
      " biopsy:", synapses.case.isin(BIOPSY).sum())

# the tables against the voxels of the .seg files
size = np.array([len(v) for v in synapses.voxels])
centre = np.array([v.mean(0) * VOXEL for v in synapses.voxels])
print("table Size equals the voxel count in", (size == synapses["Size"]).mean() * 100, "% of rows")
print("largest distance between table and voxel centroid (nm):",
      np.abs(centre - synapses[["x", "y", "z"]].values).max().round(3))
print("table category equals .seg category in", (synapses.Category == synapses.seg_category).mean() * 100, "%")
print("Physical Size / Size (nm3 per voxel, 5 x 5 x 20 = 500):",
      sorted((synapses["Physical Size"] / synapses["Size"]).round(6).unique()))
print("sections per stack:", stacks.sections.min(), "to", stacks.sections.max(), "(paper: 259 to 317)")
print("centroids shared by two rows of any stacks:",
      synapses.duplicated(["Centroid X", "Centroid Y", "Centroid Z"]).sum())
print(synapses[["Size", "Feret Diameter", "Surface Area", "x", "y", "z"]].astype(float)
      .describe().loc[["min", "50%", "max"]].round(0).to_string())
''','sanity')
md(TXT.get('sanity1',''))
code('''
# Where is the image in each section? Registration shifts sections; see fs.image_offset.
rows = []
for stack in stacks.index:
    offset, gap = fs.image_offset(synapses, stacks, stack)
    b = stacks.loc[stack, "bounds"]
    rows.append([stack, *np.median(gap, 0), *np.percentile(gap, 90, axis=0), *np.ptp(offset, 0),
                 *(b[:2, 1] - b[:2, 0] - IMAGE)])
print(pd.DataFrame(rows, columns=["stack", "gap_x", "gap_y", "gap_x_p90", "gap_y_p90", "drift_x", "drift_y",
                                  "bounds_minus_image_x", "bounds_minus_image_y"]).round(0).to_string(index=False))
position = fs.frame_position(synapses, stacks)
beyond = (position[:, :2] < -20).any(1) | (position[:, 3:5] > IMAGE + 20).any(1)
print("synapses more than 20 nm outside the recovered image:", beyond.sum(), "of", len(synapses),
      synapses[beyond].groupby("stack").size().to_dict())

sections = synapses["stack"].map(stacks.sections).values
for name, margins in FRAMES.items():
    synapses["in_" + name] = fs.counted(position, sections, margins)
synapses["in_A_high"] = fs.counted(position, sections, FRAMES["A"], "high")
SUPP_CF = {"AB1": 1032, "AB2": 715, "AB3": 688}  # Supplementary Table 1, um3, not corrected, all stacks present
for name, margins in FRAMES.items():
    volume = pd.Series(fs.frame_volume(stacks.sections, margins), stacks.index).groupby(stacks.case).sum()
    print(f"frame {name} (margins xy {margins[0]:.0f}, z {margins[1]:.0f} nm): area "
          f"{np.prod(IMAGE - 2 * margins[0]) / 1e6:.2f} um2 (disector frame 60.69); CF volume / Supp. Table 1:",
          {c: round(volume[c] / v, 2) for c, v in SUPP_CF.items()})
''','sanity')
md(TXT.get('sanity2',''))
code('''
# SAS of every synapse, and two tests of the measure on objects of known area.
grid = np.stack(np.meshgrid(np.arange(-60, 61), np.arange(-60, 61), np.arange(-15, 16), indexing="ij"), -1).reshape(-1, 3)
xyz = grid * VOXEL
def tilted_disk(angle, radius=200.0, thickness=40.0):
    n = np.array([0, np.sin(angle), np.cos(angle)])
    h = xyz @ n
    return grid[(np.abs(h) < thickness / 2) & (np.linalg.norm(xyz - h[:, None] * n, axis=1) < radius)]
for degrees in (0, 30, 60, 90):
    a, *_, m = fs.measure(tilted_disk(np.radians(degrees)))
    print(f"disk tilted by {degrees:2d} deg, true area {np.pi * 200**2:.0f}: sas {a:.0f}, mid surface {m:.0f}")

started = time.time()
with ProcessPoolExecutor(4) as pool:
    result = list(pool.map(fs.measure, synapses.voxels, chunksize=8))
synapses[["sas_raw", "hole", "parts", "second_part", "mid_raw"]] = result
synapses["sas"] = synapses.sas_raw / SHRINK_AREA
synapses["mid"] = synapses.mid_raw / SHRINK_AREA
synapses["AS"] = synapses.Category == "Asymmetric"
print(f"{len(synapses)} surfaces in {time.time() - started:.0f} s; zero areas: {(synapses.sas == 0).sum()}")
SUPP_AS = {"AB1": 79289, "AB2": 108002, "AB3": 122857, "H18": 84376, "H38": 105976}  # Supp. Table 2, not corrected
g = synapses[synapses.AS & synapses.in_A].groupby("case")
print(pd.DataFrame({"paper": SUPP_AS, "sas": g.sas_raw.mean(), "mid_surface": g.mid_raw.mean(), "n": g.size(),
                    "sas/paper": g.sas_raw.mean() / pd.Series(SUPP_AS),
                    "mid/paper": g.mid_raw.mean() / pd.Series(SUPP_AS)}).round(2).to_string())
''','sanity')
md(TXT.get('sanity3',''))
code('''
# Problem: nothing is segmented in the upper half of AB1-T2-L3-S2.
z = synapses[["stack", "z"]].copy()
z["third"] = np.minimum(3 * (z.z + 10) / (20 * z["stack"].map(stacks.sections)), 2.999).astype(int)
print("synapses per third of the depth of each stack:")
print(z.groupby(["stack", "third"]).size().unstack(fill_value=0).to_string())
''','finding-ab1-s2-incomplete')
code('''
# Problem: hardly any symmetric synapse in the stacks of AB1, AB3, H18 and H38.
SUPP_SS = {"AB1": (29, 605), "AB2": (23, 395), "AB3": (30, 337), "H18": (46, 684), "H38": (47, 661)}  # Supp. Table 1
t = synapses.groupby("case").AS.agg(rows="size", SS=lambda s: (~s).sum())
t["SS_%"] = 100 * t.SS / t.rows
t["stacks_here"] = stacks.groupby("case").size()
t["paper_SS_counted"] = {c: v[0] for c, v in SUPP_SS.items()}
t["paper_SS_%"] = {c: 100 * v[0] / v[1] for c, v in SUPP_SS.items()}
print(t.round(1).to_string())
print("symmetric per stack:", synapses[~synapses.AS].groupby("stack").size().reindex(stacks.index, fill_value=0).to_dict())
''','finding-few-symmetric')
code('''
# Problem: the .seg files carry the annotators' open questions and doubtful objects ("Dudosas").
for stack, notes in stacks.notes.items():
    for name, note in notes.items():
        print(f"{stack} {name}: {note}")
print("\\ndoubtful objects left out of the tables:", stacks.not_in_table[stacks.not_in_table > 0].to_dict())
print("notes that ask for a review (revisar):",
      sum("revis" in n.lower() for notes in stacks.notes for n in notes.values()), "of",
      sum(len(n) for n in stacks.notes))
''','finding-working-files')
code('''
# Problem: what the paper measures and the files do not hold.
objects = [o["name"] for o in fs.list_files() if o["bytes"] > 0]
print("cases:", sorted(stacks.case.unique()), "stacks:", len(stacks), "(paper: 8 cases, 22 stacks)")
print("file types:", pd.Series([o.rsplit(".", 1)[-1] for o in objects]).value_counts().to_dict())
wanted = ["SAS", "Apposition", "Shape", "Perforated", "Macular", "Spine", "Dendri", "Target", "CF", "Frame"]
print("table columns about SAS, shape, target or counting frame:",
      [c for c in synapses.columns[:18] if any(w.lower() in c.lower() for w in wanted)])
print("categories:", sorted(synapses.Category.unique()))
''','finding-missing-measures')
code('''
# Problem: the archive's description says 9 stacks; the files (and the data descriptor) have 10.
import json
import re
import fsspec
with fsspec.open(f"https://search.kg.ebrains.eu/api/groups/public/documents/{fs.KG_ID}") as f:
    description = json.loads(f.read())["fields"]["description"]["value"]
print(re.search(r"[^.]*stacks", description)[0].strip())
print("stacks with a table and a .seg file:", len(stacks))
''','finding-stack-count')

md('''## Counts and density

`AB1-T2-L3-S2` has no synapse in its upper part, so a density over its whole frame means nothing. It is
left out of the density and neighbour claims, and the results with it are shown as a variant.''')
code('''
def densities(frame="A", exclusion="low", drop=("AB1-T2-L3-S2",)):
    """Synapses per um3 corrected for shrinkage, by case: mean over stacks, pooled, and SD over stacks."""
    flag = "in_A_high" if exclusion == "high" else "in_" + frame
    t = pd.DataFrame({"case": stacks.case, "n": synapses[synapses[flag]].groupby("stack").size(),
                      "volume": fs.frame_volume(stacks.sections, FRAMES[frame]) / SHRINK_VOLUME})
    t = t.drop(index=list(drop))
    t["density"] = t.n / t.volume
    g = t.groupby("case")
    return t, pd.DataFrame({"stacks": g.size(), "mean": g.density.mean(), "sd": g.density.std(),
                            "pooled": g.n.sum() / g.volume.sum()}), t.n.sum() / t.volume.sum()

per_stack, _, _ = densities(drop=())
print(per_stack.round(3).to_string())
''')
claim('table2-density-overall')
code('''
def variants():
    yield "A (main)", densities()
    yield "A, high faces exclude", densities(exclusion="high")
    yield "B", densities("B")
    yield "C", densities("C")
    yield "A, with AB1-S2", densities(drop=())

rows = [[name, cases["mean"].mean(), cases["mean"].std(), pooled] for name, (_, cases, pooled) in variants()]
overall = pd.DataFrame(rows, columns=["frame", "(a) mean over cases", "SD over cases", "(b) all synapses / all volume"])
print(overall.round(3).to_string(index=False))
print("tolerance: 0.49 to 0.71")
most = 1 / (1 - 0.094)
print(f"largest artifact correction the paper gives (9.4% of every stack) would multiply these by {most:.3f}: "
      f"(a) {overall.iloc[0, 1] * most:.3f}, (b) {overall.iloc[0, 3] * most:.3f}")
print("the paper's own values for the five cases average", np.mean([0.54, 0.50, 0.44, 0.63, 0.66]).round(3))
''','claim:table2-density-overall')
md(TXT.get('table2-density-overall',''))
claim('supptable1-density-by-case','The five cases in the dataset; H60, H47 and H94 are not in it.')
code('''
PAPER_DENSITY = {"AB1": (0.54, 0.12), "AB2": (0.50, 0.05), "AB3": (0.44, 0.02), "H38": (0.66, 0.17), "H18": (0.63, 0.12)}
print(densities()[1].round(3).to_string(), "\\n")
rows = []
for name, (_, cases, _) in variants():
    for reading in ("mean", "pooled"):
        for artifact, factor in (("none", 1.0), ("9.4%", most)):
            v = cases[reading] * factor
            ok = {c: abs(v[c] - m) <= tol for c, (m, tol) in PAPER_DENSITY.items()}
            rows.append([name, reading, artifact, *[round(v[c], 3) for c in PAPER_DENSITY], sum(ok.values()),
                         " ".join(c for c in ok if ok[c])])
print(pd.DataFrame(rows, columns=["frame", "reading", "artifact", *PAPER_DENSITY, "within", "which"]).to_string(index=False))
''','claim:supptable1-density-by-case')
md(TXT.get('supptable1-density-by-case',''))
claim('supptable1-counts-by-case','Only the autopsy cases have all their stacks here (3, 2 and 2). H18 has one of its three and H38 two\nof its three, so their totals cannot be compared.')
code('''
PAPER_COUNTS = {"AB1": (605, 576, 29), "AB2": (395, 372, 23), "AB3": (337, 307, 30), "H38": (661, 614, 47), "H18": (684, 638, 46)}
for name, flag in (("A (main)", "in_A"), ("A, high faces exclude", "in_A_high"), ("B", "in_B"), ("C", "in_C")):
    s = synapses[synapses[flag]]
    t = pd.DataFrame({"counted": s.groupby("case").size(), "AS": s[s.AS].groupby("case").size(), "SS": s[~s.AS].groupby("case").size()})
    t["paper"], t["paper_AS"], t["paper_SS"] = zip(*[PAPER_COUNTS[c] for c in t.index])
    t["within_10%"] = [(abs(r.counted - r.paper) <= 0.1 * r.paper) if c in AUTOPSY else "stacks missing" for c, r in t.iterrows()]
    print(f"frame {name}\\n{t.to_string()}\\n")
print("all segmented synapses:", synapses.groupby("case").size().to_dict())
''','claim:supptable1-counts-by-case')
md(TXT.get('supptable1-counts-by-case',''))
md('''## table2-density-autopsy-lower and table2-nearest-neighbor-distance (blocked)

Both claims compare 3 autopsy with 5 biopsy cases by a Mann-Whitney test on the case values. The dataset
has 2 of the 5 biopsy cases, with 3 of their 14 stacks... The values that can be computed are shown here.''' if False else TXT.get('groups','## Group comparisons'))
code('''
def neighbours(frame="A", drop=("AB1-T2-L3-S2",), flag=None):
    """Mean distance (nm, corrected) from each counted synapse to its nearest neighbour, by case."""
    rows = []
    for stack in stacks.index.drop(list(drop)):
        s = synapses[synapses["stack"] == stack]
        points, inside = s[["x", "y", "z"]].values, s[flag or "in_" + frame].values
        counted = cKDTree(points[inside]).query(points[inside], k=2)[0][:, 1]
        everyone = cKDTree(points).query(points[inside], k=2)[0][:, 1]
        rows.append(pd.DataFrame({"case": stacks.case[stack], "stack": stack, "counted": counted / SHRINK_LINEAR,
                                  "all": everyone / SHRINK_LINEAR}))
    d = pd.concat(rows)
    by_stack = d.groupby(["case", "stack"])[["counted", "all"]].mean().groupby("case").mean()
    return pd.concat({"mean over stacks": by_stack, "pooled": d.groupby("case")[["counted", "all"]].mean()}, axis=1), d

smallest = 2 / 10  # exact two-sided P of a complete separation of 3 and 2 values: 2 of C(5, 2) = 10 orders
print("smallest two-sided P of a Mann-Whitney test with 3 and 2 cases:",
      st.mannwhitneyu([1, 2, 3], [4, 5], method="exact").pvalue, "=", smallest)
density, distance = densities()[1]["mean"], neighbours()[0]
for name, v in (("density, frame A, without AB1-S2", density), ("density, with AB1-S2", densities(drop=())[1]["mean"]),
                ("nearest neighbour among counted, nm", distance[("mean over stacks", "counted")]),
                ("nearest neighbour among all, nm", distance[("mean over stacks", "all")])):
    a, b = v[AUTOPSY], v[BIOPSY]
    print(f"{name:40s} autopsy {a.mean():8.3f}  biopsy {b.mean():8.3f}  P = {st.mannwhitneyu(a, b).pvalue:.2f}")
''','claim:table2-density-autopsy-lower','claim:table2-nearest-neighbor-distance')
md(TXT.get('groups_result',''))
claim('supptable1-nearest-neighbor-by-case')
code('''
PAPER_NN = {"AB1": (835, 58), "AB2": (760, 86), "AB3": (857, 94), "H38": (707, 72), "H18": (721, 59)}
rows = []
for name, kwargs in (("A (main)", {}), ("A, high faces exclude", dict(flag="in_A_high")), ("B", dict(frame="B")),
                     ("C", dict(frame="C")), ("A, with AB1-S2", dict(drop=()))):
    t, _ = neighbours(**kwargs)
    for case_value in ("mean over stacks", "pooled"):
        for among in ("counted", "all"):
            v = t[(case_value, among)]
            ok = [c for c, (m, tol) in PAPER_NN.items() if abs(v[c] - m) <= tol]
            rows.append([name, among, case_value, *[round(v[c]) for c in PAPER_NN], len(ok), " ".join(ok)])
print(pd.DataFrame(rows, columns=["frame", "neighbours", "case value", *PAPER_NN, "within", "which"]).to_string(index=False))
print("tolerance:", {c: (m - t, m + t) for c, (m, t) in PAPER_NN.items()})
print(neighbours(drop=())[1].groupby("stack")[["counted", "all"]].mean().round(0).to_string())
''','claim:supptable1-nearest-neighbor-by-case')
md(TXT.get('supptable1-nearest-neighbor-by-case',''))

md('## Proportion of asymmetric and symmetric synapses')
claim('table2-as-ss-ratio')
code('''
def type_table(flag):
    s = synapses[synapses[flag]]
    share = 100 * s.groupby("case").AS.mean()
    by_stack = (100 * s.groupby(["case", "stack"]).AS.mean()).groupby("case").mean()
    a, b = s[s.case.isin(AUTOPSY)].AS, s[s.case.isin(BIOPSY)].AS
    p = fs.chi2_2x2(a.sum(), (~a).sum(), b.sum(), (~b).sum())
    return share, by_stack, (a.sum(), (~a).sum(), b.sum(), (~b).sum()), p

for name, flag in (("A (main)", "in_A"), ("A, high faces exclude", "in_A_high"), ("B", "in_B"), ("C", "in_C")):
    share, by_stack, n, p = type_table(flag)
    print(f"frame {name}: AS % mean over cases, autopsy {by_stack[AUTOPSY].mean():.2f} (pooled per case {share[AUTOPSY].mean():.2f}), "
          f"biopsy {by_stack[BIOPSY].mean():.2f} ({share[BIOPSY].mean():.2f}); counts autopsy {n[0]} AS {n[1]} SS, "
          f"biopsy {n[2]} AS {n[3]} SS; pooled difference {100 * (n[2] / (n[2] + n[3]) - n[0] / (n[0] + n[1])):.2f} points; "
          f"chi-square P = {p[0]:.2f}, Yates {p[1]:.2f}")
print("tolerance: autopsy 91.30 to 95.60, biopsy 91.90 to 94.62")
''','claim:table2-as-ss-ratio')
md(TXT.get('table2-as-ss-ratio',''))
claim('supptable1-as-percentage-by-case')
code('''
PAPER_AS = {"AB1": (95.18, 1.63), "AB2": (94.13, 4.09), "AB3": (91.04, 1.55), "H38": (92.83, 5.19), "H18": (93.80, 3.92)}
rows = []
for name, flag in (("A (main)", "in_A"), ("A, high faces exclude", "in_A_high"), ("B", "in_B"), ("C", "in_C")):
    pooled, by_stack, _, _ = type_table(flag)
    for reading, v in (("(a) mean over stacks", by_stack), ("(b) pooled", pooled)):
        ok = [c for c, (m, tol) in PAPER_AS.items() if abs(v[c] - m) <= tol]
        rows.append([name, reading, *[round(v[c], 2) for c in PAPER_AS], len(ok), " ".join(ok)])
print(pd.DataFrame(rows, columns=["frame", "reading", *PAPER_AS, "within", "which"]).to_string(index=False))
print("tolerance:", {c: (round(m - t, 2), round(m + t, 2)) for c, (m, t) in PAPER_AS.items()})
''','claim:supptable1-as-percentage-by-case')
md(TXT.get('supptable1-as-percentage-by-case',''))

claim('suppfig4-random-spatial-distribution',TXT.get('csr_intro',''))
code('''
seed = crc32(b"cano-astorga-2021/suppfig4-random-spatial-distribution")
centroid = synapses[["x", "y", "z"]].values - synapses[["x0", "y0", "z0"]].values + position[:, :3] + [0, 0, 10]
margin = np.array([FRAMES["A"][0], FRAMES["A"][0], FRAMES["A"][1]])

def pattern(stack, which):
    box = np.r_[IMAGE, stacks.sections[stack] * 20.0]
    here = (synapses["stack"] == stack).values
    if which == "a":
        points, box = centroid[here & synapses.in_A.values] - margin, box - 2 * margin
    else:
        points = centroid[here]
    inside = ((points > 0) & (points < box)).all(1)
    return points[inside], box, (~inside).sum()

feret = synapses.groupby("stack")["Feret Diameter"].mean()  # nm, the dead space of G ends below this
jobs, keys = [], []
for shift in (0, 1000, 2000, 3000, 4000):
    for which in "ab":
        for k, stack in enumerate(stacks.index):
            points, box, dropped = pattern(stack, which)
            jobs.append((points, box, feret[stack], [seed + shift, k, ord(which)]))
            keys.append((shift, which, stack, len(points), dropped))
started = time.time()
with ProcessPoolExecutor(4) as pool:
    tests = list(pool.map(fs.csr_test, jobs))
csr = pd.DataFrame(keys, columns=["shift", "points", "stack", "n", "dropped"]).join(
    pd.DataFrame([{k: t[k] for k in ("strict", "lenient", "null_strict", "null_lenient")} for t in tests]))
print(f"{len(jobs)} envelope tests in {time.time() - started:.0f} s")

def span(mask):
    return f"{fs.R[mask].min():.0f}-{fs.R[mask].max():.0f} ({mask.sum()})" if mask.any() else "-"
print("departures under the claim's seed, distance range in nm (number of the 101 distances):")
for (shift, which, stack, n, dropped), t in zip(keys, tests):
    if shift == 0:
        print(f"({which}) {stack} n={n:3d} dropped={dropped:2d} "
              + "  ".join(f"{f} above {span(t['above'][i])} below {span(t['below'][i])}" for i, f in enumerate("FGK")))
''','claim:suppfig4-random-spatial-distribution')
code('''
rows = []
for drop in ([], ["AB1-T2-L3-S2"]):
    c = csr[~csr["stack"].isin(drop)]
    for which in "ab":
        for rule in ("strict", "lenient"):
            s = c[c.points == which]
            fits = s.groupby("shift")[rule].agg(["sum", "size"])
            rows.append([", ".join(drop) or "none", which, rule, " ".join(f"{a}/{b}" for a, b in fits.values),
                         fits["sum"].iloc[0] / fits["size"].iloc[0], 1 - s["null_" + rule].mean()])
print("stacks that fit, under the claim's seed and four more; the last column is the share of uniform random\\n"
      "patterns that would fit by the same rule")
print(pd.DataFrame(rows, columns=["left out", "points", "rule", "fits by seed", "fraction", "random patterns that fit"])
      .round(3).to_string(index=False))

fig, axes = plt.subplots(2, 3, figsize=(11, 6))
for row, stack in zip(axes, ("AB2-T2-L3-S1", "H38-T2-L3-S1")):
    points, box, _ = pattern(stack, "a")
    grid = np.stack(np.meshgrid(*[(np.arange(n) + 0.5) / n * b for n, b in zip((30, 24, 18), box)], indexing="ij"), -1).reshape(-1, 3)
    observed = fs.csr_functions(points, box, fs.R, grid)
    volume = 4 / 3 * np.pi * fs.R**3
    theory = 1 - np.exp(-len(points) / np.prod(box) * volume)
    for ax, o, e, name in zip(row, observed, (theory, theory, volume), "FGK"):
        scale = 1e9 if name == "K" else 1
        ax.plot(fs.R, o / scale, "k", label="observed")
        ax.plot(fs.R, e / scale, "r--", label="Poisson")
        ax.set(title=f"{stack} {name}", xlabel="distance (nm)", ylabel="um3" if name == "K" else "probability")
        print(f"{stack} {name}: plotted {o.min() / scale:.3g} to {o.max() / scale:.3g}; largest |observed - Poisson| "
              f"{np.abs(o - e).max() / scale:.3g}")
axes[0, 0].legend()
plt.tight_layout()
plt.show()
''','claim:suppfig4-random-spatial-distribution')
md(TXT.get('suppfig4-random-spatial-distribution',''))

md(TXT.get('size_intro','## Size'))
claim('table3-as-larger-than-ss')
code('''
SETS = [("A (main)", synapses.in_A), ("A, high faces exclude", synapses.in_A_high), ("B", synapses.in_B),
        ("C", synapses.in_C), ("every segmented synapse", synapses.in_A | True)]
rows = []
for measure in ("sas", "mid"):
    for name, keep in SETS:
        for group, cases in (("autopsy", AUTOPSY), ("biopsy", BIOPSY)):
            s = synapses[keep & synapses.case.isin(cases)]
            x, y = s[s.AS], s[~s.AS]
            rows.append([measure, name, group, len(x), len(y), x.groupby("case")[measure].mean().mean(),
                         y.groupby("case")[measure].mean().mean(), st.mannwhitneyu(x[measure], y[measure]).pvalue,
                         st.mannwhitneyu(x.groupby("stack")[measure].mean(), y.groupby("stack")[measure].mean()).pvalue])
print(pd.DataFrame(rows, columns=["measure", "counted", "group", "n_AS", "n_SS", "AS mean over cases", "SS mean over cases",
                                  "P synapses", "P stack means"])
      .to_string(index=False, float_format=lambda v: f"{v:.0f}" if v > 1 else f"{v:.2g}"))
print("tolerance (nm2): autopsy AS 97414 to 124914, SS 46289 to 73077; biopsy AS 103334 to 116046, SS 73426 to 89182")
''','claim:table3-as-larger-than-ss')
md(TXT.get('table3-as-larger-than-ss',''))
claim('supptable2-sas-area-by-case')
code('''
PAPER_SAS = {"AB1": (85257, 2392, 37829, 3674), "AB2": (116131, 4473, 57193, 9384), "AB3": (132104, 5626, 84027, 10474),
             "H38": (113952, 4266, 82397, 6765), "H18": (90727, 3161, 53326, 5085)}
s = synapses[synapses.in_A]
for measure in ("sas", "mid"):
    for reading in ("(a) all synapses", "(b) mean over stacks"):
        rows = []
        for c, (ma, ta, ms, ts) in PAPER_SAS.items():
            v = []
            for kind in (True, False):
                x = s[(s.case == c) & (s.AS == kind)]
                v.append(x[measure].mean() if reading[1] == "a" else x.groupby("stack")[measure].mean().mean())
            rows.append([c, v[0], ma, abs(v[0] - ma) <= ta, v[1], ms, abs(v[1] - ms) <= ts, v[0] > v[1],
                         ((s.case == c) & ~s.AS).sum()])
        print(measure, reading)
        print(pd.DataFrame(rows, columns=["case", "AS", "paper AS", "AS within", "SS", "paper SS", "SS within", "AS > SS", "n SS"])
              .round(0).to_string(index=False), "\\n")
for name, keep in SETS:
    m = synapses[keep].groupby(["case", "AS"]).sas.mean().unstack()
    print(f"AS > SS in {(m[True] > m[False]).sum()} of {len(m)} cases, counted: {name}")
''','claim:supptable2-sas-area-by-case')
md(TXT.get('supptable2-sas-area-by-case',''))
claim('fig8ab-sas-distribution-as-vs-ss')
code('''
rows = []
for measure in ("sas", "mid"):
    for name, keep in SETS:
        for group, cases in (("autopsy", AUTOPSY), ("biopsy", BIOPSY)):
            s = synapses[keep & synapses.case.isin(cases)]
            x, y = s[s.AS][measure], s[~s.AS][measure]
            ks = st.ks_2samp(x, y)
            rows.append([measure, name, group, len(x), len(y), round(x.median()), round(y.median()), ks.statistic, ks.pvalue])
print(pd.DataFrame(rows, columns=["measure", "counted", "group", "n_AS", "n_SS", "median AS", "median SS", "KS D", "P"])
      .to_string(index=False, float_format=lambda v: f"{v:.3g}"))
print("\\nby case, frame A: AS and SS medians")
print(synapses[synapses.in_A].groupby(["case", "AS"]).sas.median().unstack().rename(columns={True: "AS", False: "SS"}).round(0).to_string())
''','claim:fig8ab-sas-distribution-as-vs-ss')
md(TXT.get('fig8ab-sas-distribution-as-vs-ss',''))
claim('fig8c-as-size-same-autopsy-biopsy')
code('''
rows = []
for measure in ("sas", "mid"):
    for name, keep in SETS:
        s = synapses[keep & synapses.AS]
        x, y = s[s.case.isin(AUTOPSY)], s[s.case.isin(BIOPSY)]
        ks = st.ks_2samp(x[measure], y[measure])
        rows.append([measure, name, x.groupby("case")[measure].mean().mean(), y.groupby("case")[measure].mean().mean(),
                     st.mannwhitneyu(x.groupby("case")[measure].mean(), y.groupby("case")[measure].mean()).pvalue,
                     st.mannwhitneyu(x.groupby("stack")[measure].mean(), y.groupby("stack")[measure].mean()).pvalue,
                     st.mannwhitneyu(x[measure], y[measure]).pvalue, ks.statistic, ks.pvalue])
print(pd.DataFrame(rows, columns=["measure", "counted", "autopsy", "biopsy", "MW cases", "MW stacks", "MW synapses", "KS D", "KS P"])
      .to_string(index=False, float_format=lambda v: f"{v:.0f}" if v > 1 else f"{v:.2g}"))
s = synapses[synapses.in_A & synapses.AS]
print("\\nKS of the autopsy AS against each biopsy case:",
      {c: float(f"{st.ks_2samp(s[s.case.isin(AUTOPSY)].sas, s[s.case == c].sas).pvalue:.2g}") for c in BIOPSY})
print("AS mean by case:", s.groupby("case").sas.mean().round(0).to_dict())

fig, ax = plt.subplots(figsize=(7, 3.5))
for cases, colour, label in ((AUTOPSY, "k", "autopsy"), (BIOPSY, "tab:red", "biopsy")):
    v = np.sort(s[s.case.isin(cases)].sas)
    ax.plot(v, np.linspace(0, 1, len(v)), colour, label=f"{label} (n = {len(v)})")
ax.set(xlim=(0, 500000), xlabel="SAS area of AS (nm2)", ylabel="cumulative fraction")
ax.legend()
print("points beyond the axis:", (s.sas > 500000).sum(), "of", len(s), "; range", s.sas.min().round(), "to", s.sas.max().round())
plt.show()
''','claim:fig8c-as-size-same-autopsy-biopsy')
md(TXT.get('fig8c-as-size-same-autopsy-biopsy',''))

md(TXT.get('blocked','## Blocked'))
code('''
# Shape labels: could the segmented voxels stand in for them? Percent of counted AS with a hole in the SAS
# larger than a threshold, against the perforated share of Supplementary Table 3, and with separate parts.
PERFORATED = {"AB1": 9.5, "AB2": 18.3, "AB3": 19.5, "H18": 13.6, "H38": 8.0}
FRAGMENTED = {"AB1": 1.0, "AB2": 1.3, "AB3": 0.7, "H18": 0.5, "H38": 2.0}
s = synapses[synapses.in_A & synapses.AS].groupby("case")
t = pd.DataFrame({"paper perforated": PERFORATED})
for size in (0, 500, 1000, 2000, 4000, 8000):
    t[f"hole > {size}"] = s.hole.apply(lambda h: 100 * (h > size).mean())
t["paper fragmented"] = pd.Series(FRAGMENTED)
t["parts > 1"] = s.parts.apply(lambda p: 100 * (p > 1).mean())
t["second part > 10%"] = s.second_part.apply(lambda p: 100 * (p > 0.1).mean())
print(t.round(1).to_string())
print(f"\\nstacks here: {len(stacks)} of 22; synapses segmented {stacks.segmented.sum()} (paper 6595), counted in frame A "
      f"{synapses.in_A.sum()} (paper 4945); volume of the stacks, corrected, "
      f"{(np.prod(IMAGE) * stacks.sections * 20 / 1e9 / SHRINK_VOLUME).sum():.0f} um3 (paper 11158)")
''','claim:sample-stacks-and-synapses')
md(TXT.get('summary','## Summary'))
PY
sed -i '1i TXT={}\nimport os as _o\n_p=_o.path.join(_o.path.dirname(__file__),"text.py")\nif _o.path.exists(_p): exec(open(_p).read())' $TMPDIR/cells.py
cd $TMPDIR && v/bin/python -m pip --version >/dev/null 2>&1; uv pip install -q -p v/bin/python nbformat nbclient ipykernel pyyaml && v/bin/python build.py && cd - >/dev/null && time python tools/entry.py run entries/cano-astorga-2021 2>&1 | tail -30; date -u
```

```
Installed kernelspec registry-cano-astorga-2021 in executed/cano-astorga-2021/.venv/share/jupyter/kernels/registry-cano-astorga-2021
pass  reproduce_cano_astorga_2021.ipynb  (116 s)

real	2m0.714s
user	5m14.981s
sys	0m4.992s
Sun Dec 27 20:39:07 UTC 2026
```

**Agent**

The first full run passes in 116 s. Now I'll read every output before writing conclusions.

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import nbformat,sys
nb=nbformat.read('executed/cano-astorga-2021/reproduce_cano_astorga_2021.ipynb',4)
a=[c for c in nb.cells if c.cell_type=='code']
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for c in a[lo:hi]:
    print('=====',c.metadata.get('tags'))
    for o in c.outputs:
        print(o.get('text') or o.get('data',{}).get('text/plain') or o)
E
ls executed/cano-astorga-2021; V=$TMPDIR/v/bin/python; $V $TMPDIR/show.py 0 9
```

**Agent calls Bash**

```bash
V=$TMPDIR/v/bin/python; $V $TMPDIR/show.py 9 19
```

```
reproduce_cano_astorga_2021.ipynb
result.json
===== None
ebrains:5f04-n97, version v1: 2255 synapses in 10 stacks, read in 19 s

===== ['sanity']
columns of every table: ['Name', 'Left Distance', 'Right Distance', 'Top Distance', 'Bottom Distance', 'Front Distance', 'Back Distance', 'Size', 'Physical Size', 'Centroid X', 'Centroid Y', 'Centroid Z', 'Feret Diameter', 'Equivalent Ellipsoid Diameter X', 'Equivalent Ellipsoid Diameter Y', 'Equivalent Ellipsoid Diameter Z', 'Surface Area', 'Category']
             case  sections  segmented  not_in_table not_in_table_categories   AS  SS  z_max_um  depth_um
stack                                                                                                    
AB1-T2-L3-S1  AB1       292        206             0                      []  206   0      5.83      5.84
AB1-T2-L3-S2  AB1       291         56             0                      []   55   1      3.13      5.82
AB1-T2-L3-S3  AB1       292        240             2               [Dudosas]  237   1      5.83      5.84
AB2-T2-L3-S1  AB2       317        322             0                      []  300  22      6.33      6.34
AB2-T2-L3-S2  AB2       311        309             0                      []  282  27      6.21      6.22
AB3-T2-L3-S1  AB3       294        230             4               [Dudosas]  223   3      5.87      5.88
AB3-T2-L3-S2  AB3       298        205             0                      []  198   7      5.95      5.96
H18-T2-L3-S1  H18       275        291             5               [Dudosas]  277   9      5.49      5.50
H38-T2-L3-S1  H38       285        194            16               [Dudosas]  171   7      5.69      5.70
H38-T2-L3-S2  H38       275        237             8               [Dudosas]  227   2      5.49      5.50

[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
V=$TMPDIR/v/bin/python; $V $TMPDIR/show.py 19 40
```

```
===== None
             case    n   volume  density
stack                                   
AB1-T2-L3-S1  AB1  166  369.243    0.450
AB1-T2-L3-S2  AB1   54  367.886    0.147
AB1-T2-L3-S3  AB1  192  369.243    0.520
AB2-T2-L3-S1  AB2  237  403.181    0.588
AB2-T2-L3-S2  AB2  232  395.036    0.587
AB3-T2-L3-S1  AB3  184  371.958    0.495
AB3-T2-L3-S2  AB3  170  377.388    0.450
H18-T2-L3-S1  H18  196  346.165    0.566
H38-T2-L3-S1  H38  133  359.740    0.370
H38-T2-L3-S2  H38  171  346.165    0.494

===== ['claim:table2-density-overall']
                frame  (a) mean over cases  SD over cases  (b) all synapses / all volume
             A (main)                0.509          0.066                          0.504
A, high faces exclude                0.511          0.063                          0.508
                    B                0.500          0.061                          0.498
                    C                0.495          0.066                          0.489
[... 184 more lines not kept]
```

```
===== ['claim:table3-as-larger-than-ss']
measure                 counted   group  n_AS  n_SS  AS mean over cases  SS mean over cases  P synapses  P stack means
    sas                A (main) autopsy  1191    44               95660               33587     2.4e-12         0.0023
    sas                A (main)  biopsy   485    15              106747               62842       0.055            0.2
    sas   A, high faces exclude autopsy  1203    47               95883               32082     3.5e-13         0.0023
    sas   A, high faces exclude  biopsy   483    15              107429               53267      0.0087            0.2
    sas                       B autopsy  1072    42               94972               33804     3.1e-11         0.0023
    sas                       B  biopsy   419    13              108473               63287       0.058            0.2
    sas                       C autopsy  1239    46               95742               34494     5.2e-12         0.0023
    sas                       C  biopsy   508    16              106960               61690       0.027            0.2
    sas every segmented synapse autopsy  1501    61               94405               34326     3.8e-16         0.0023
    sas every segmented synapse  biopsy   675    18              103305               62308       0.019            0.2
    mid                A (main) autopsy  1191    44              113737               42289     4.7e-12         0.0023
    mid                A (main)  biopsy   485    15              130454               87135       0.077            0.2
    mid   A, high faces exclude autopsy  1203    47              114223               40908     7.4e-13         0.0023
    mid   A, high faces exclude  biopsy   483    15              131370               65013      0.0073            0.2
    mid                       B autopsy  1072    42              113003               42577     5.8e-11         0.0023
    mid                       B  biopsy   419    13    
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/cano-astorga-2021/fibsem_synapses.py';s=open(p).read()
s=s.replace('''    return dict(above=above''','''    # A calibrated variant, not in the paper: the largest standardized deviation over all distances, for
    # each function, ranked among the 99 patterns, with a Bonferroni factor for the three functions.
    curves = np.concatenate([data[None], sims])
    sd = curves.std(0)
    deviation = np.where(sd > 1e-9 * curves.max((0, 2))[:, None], np.abs(curves - curves.mean(0)) / np.maximum(sd, 1e-300), 0)
    largest = deviation.max(2)
    p = min(1.0, 3 * (largest >= largest[0] - eps).mean(0).min())
    return dict(p_global=p, above=above''')
s=s.replace('''print. "A": 520 nm in x and y gives the frame area the
# paper prints for its disectors (60.69 um2, Methods, Disector Method); 200 nm in z then gives the CF
# volumes of Supplementary Table 1 to within a few percent. "B": 500 nm on every side. "C": 300 nm on
# every side, which gives about the same volume as A with another shape.''','''print. "A": 520 nm in x and y gives a frame area within 1%
# of the one the paper prints for its disectors (60.69 um2, Methods, Disector Method); 200 nm in z then
# gives the CF volumes of Supplementary Table 1 to within 4% for the three autopsy cases, which have
# all their stacks here. "B": 500 nm on every side (volumes 9 to 13% too small). "C": 300 nm on every
# side (area 12% too large, volumes 4 to 8% too large).''')
s=s.replace('does not print them','does not print them')
open(p,'w').write(s)
p='/'.join([__import__('os').environ['TMPDIR'],'cells.py']);s=open(p).read()
s=s.replace('''pd.set_option("display.width", 180)''','''np.set_printoptions(legacy="1.25")
pd.set_option("display.width", 180)''')
s=s.replace('("strict", "lenient", "null_strict", "null_lenient")','("strict", "lenient", "null_strict", "null_lenient", "p_global")')
s=s.replace('''
fig, axes = plt.subplots(2, 3''','''print("\\\\nvariant with a fixed 5% error rate (largest deviation over all distances; the random expectation is 0.95 or more):")
for which in "ab":
    s = csr[csr.points == which]
    print(f"({which}) stacks not rejected, by seed:", (s.p_global > 0.05).groupby(s["shift"]).sum().tolist(), "of 10;",
          "P under the claim's seed:", dict(zip(s[s["shift"] == 0]["stack"].str.replace("-T2-L3", ""), s[s["shift"] == 0].p_global.round(2))))

fig, axes = plt.subplots(2, 3''')
open(p,'w').write(s)
E
cd $TMPDIR && cat > w.py <<'E'
import sys,time;sys.path.insert(0,'entries/cano-astorga-2021')
import fibsem_synapses as fs,numpy as np
from multiprocessing import Pool
# calibration of the global test on random patterns
def f(i):
    r=np.random.default_rng(900+i);b=np.array([9200.,6640.,5500.]);t=fs.csr_test((r.uniform(size=(180,3))*b,b,430.,i));return t['p_global']>.05,t['strict'],t['lenient']
with Pool(4) as p: print(np.mean(p.map(f,range(120)),0))
E
v/bin/python w.py && v/bin/python build.py && cd - >/dev/null && python tools/entry.py run entries/cano-astorga-2021 2>&1 | tail -3; $TMPDIR/v/bin/python $TMPDIR/show.py 18 20
```

```
[0.98333333 0.44166667 0.44166667]
Installed kernelspec registry-cano-astorga-2021 in executed/cano-astorga-2021/.venv/share/jupyter/kernels/registry-cano-astorga-2021
pass  reproduce_cano_astorga_2021.ipynb  (115 s)
===== ['claim:suppfig4-random-spatial-distribution']
stacks that fit, under the claim's seed and four more; the last column is the share of uniform random
patterns that would fit by the same rule
    left out points    rule             fits by seed  fraction  random patterns that fit
        none      a  strict 0/10 0/10 0/10 0/10 0/10       0.0                     0.396
        none      a lenient 0/10 0/10 0/10 0/10 1/10       0.0                     0.401
        none      b  strict 0/10 0/10 0/10 0/10 0/10       0.0                     0.395
        none      b lenient 0/10 0/10 0/10 0/10 0/10       0.0                     0.401
AB1-T2-L3-S2      a  strict      0/9 0/9 0/9 0/9 0/9       0.0                     0.389
AB1-T2-L3-S2      a lenient      0/9 0/9 0/9 0/9 1/9       0.0                     0.395
AB1-T2-L3-S2      b  strict      0/9 0/9 0/9 0/9 0/9       0.0                     0.385
AB1-T2-L3-S2      b lenient      0/9 0/9 0/9 0/9 0/9       0.0                     0.391

variant with a fixed 5% error rate (largest deviation over all distances; the random expectation is 0.95 or more):
(a) stacks not rejected, by seed: [9, 8, 9, 8, 9] of 10; P under the claim's seed: {'AB1-S1': 0.39, 'AB1-S2': 0.03, 'AB1-S3': 0.12, 'AB2-S1': 0.42, 'AB2-S2': 0.45, 'AB3-S1': 0.15, 'AB3-S2': 0.21, 'H18-S1': 0.33, 'H38-S1': 0.09, 'H38-S2': 0.12}
(b) stacks not rejected, by seed: [8, 9, 10, 9, 9] of 10; P under the claim's seed: {'AB1-S1': 0.12, 'AB1-S2': 0.03, 'AB1-S3': 0.09, 'AB2-S1': 0.72, 'AB2-S2': 0.72, 'AB3-S1': 0.12, 'AB3-S2': 0.06, 'H18-S1': 0.15, 'H38-S1': 0.03, 'H38-S2': 0.06}
AB2-T2-L3-S1 F: plotted 0 to 1; largest |observed - Poisson| 0.0249
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/text.py <<'PY'
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method."
TESTED={
'table2-density-overall':'reproduced','supptable1-density-by-case':'not reproduced','supptable1-counts-by-case':'not reproduced',
'table2-as-ss-ratio':'partially reproduced','supptable1-as-percentage-by-case':'partially reproduced',
'suppfig4-random-spatial-distribution':'not reproduced','supptable1-nearest-neighbor-by-case':'partially reproduced',
'table3-as-larger-than-ss':'partially reproduced','supptable2-sas-area-by-case':'partially reproduced',
'fig8ab-sas-distribution-as-vs-ss':'partially reproduced','fig8c-as-size-same-autopsy-biopsy':'partially reproduced'}
HEADER='''# Reproducing Cano-Astorga et al. (2021) from EBRAINS 5F04-N97

**Paper.** Cano-Astorga N, DeFelipe J, Alonso-Nanclares L (2021). Three-Dimensional Synaptic
Organization of Layer III of the Human Temporal Neocortex. *Cerebral Cortex*.
[doi:10.1093/cercor/bhab120](https://doi.org/10.1093/cercor/bhab120). The claims file was written from
the full text in PubMed Central (PMC8408440) and the supplement.

**Dataset.** EBRAINS [10.25493/5F04-N97](https://doi.org/10.25493/5F04-N97), version v1, released
2020-02-08. The paper names this DOI, and it is the only version.

**What it holds.** EspINA segmentations of 10 FIB/SEM stacks from 5 of the paper's 8 cases: AB1 (3
stacks), AB2 (2) and AB3 (2), all the autopsy stacks, and H18 (1 of 3) and H38 (2 of 3) of the biopsies.
Each stack has a table (position, volume and type of each synapse) and a `.seg` archive with the
voxels. There are no images, synaptic apposition surface (SAS) areas, shapes, postsynaptic targets or
counting frames.

**What had to be assumed.** The position of the counting frame, which neither the paper nor the files
give (frame A below; B and C are shown beside it). The SAS is computed from the voxels with the
algorithm the paper cites (Morales et al. 2013, doi:10.3389/fnana.2013.00020).

Random numbers are drawn only for the spatial analysis, from the claim's seed.

| Claim | Status |
|---|---|
'''+'\n'.join(f"| {i} | {'tested' if i in TESTED else 'blocked'} |" for i in C)
TXT={}
TXT['sanity1']='''The tables and the voxels agree in every row, so the voxels can be used in place of the measures the
tables lack. Distances are in nm and volumes in nm3: the volume per voxel is 500 nm3, as the Methods'
5 x 5 x 20 nm give. The numbers of sections lie within the paper's range. No synapse appears in two stacks.
The largest stack position with a synapse is 3.13 um in `AB1-T2-L3-S2`, whose depth is 5.82 um.'''
TXT['sanity2']='''`Left Distance` and the other distance columns run to the borders of the image, which drift by up to
3.4 um through a registered stack. The bounds they set on the image position leave a median gap below 100 nm in
x for 8 of 10 stacks. The gap is wide in `AB1-T2-L3-S2` and `H38-T2-L3-S1` (x), and in
`AB2-T2-L3-S1` the bounds in y cross (negative gap). 41 synapses fall outside the recovered image, 19
of them in `AB2-T2-L3-S1`.

**Counting frame (assumption).** Frame A has the area of the paper's disector frame to within 1% and
the CF volumes of Supplementary Table 1 to within 4%, before any artifact correction. It is the main
choice. B is 9 to 13% too small in volume, and C 12% too large in area and 4 to 8% in volume.'''
TXT['sanity3']='''The measure returns the area of a disk to within 2% at any tilt. On the data the mean area of AS is
0.81 to 1.08 times the paper's case value (not corrected for shrinkage). The second measure, a mid
surface clipped by the outline seen face on, gives 0.98 to 1.11 for the autopsy cases and 1.25 and 1.30 for the biopsy
cases, of which some stacks are missing. EspINA's own SAS can therefore differ from `sas` by up to about 20%, and both measures are
shown wherever an area is used. The comparison with the paper was not used to choose between them: `sas` is
the published algorithm.'''
TXT['table2-density-overall']='''**Result: reproduced.** Over the five cases the mean density is 0.509 synapses per cubic micrometre
(reading a) and 0.504 pooled (reading b), inside the tolerance of 0.49 to 0.71, at its lower end. Frames B and C give 0.489
to 0.500; the lowest, C pooled, is 0.489, just below the limit of 0.49. The outcome rests on two assumptions, frame A
and leaving out the unfinished stack `AB1-T2-L3-S2`. With that stack the values are 0.486 and 0.468,
below the tolerance.'''
TXT['supptable1-density-by-case']='''**Result: not reproduced.** Two of five cases are within tolerance: AB1 (0.485 against 0.54) and H18
(0.566 against 0.63). AB2 is higher than in the paper (0.588 against 0.50), AB3 slightly higher (0.473
against 0.44, tolerance 0.02) and H38 lower (0.432 against 0.66). Artifact correction at the paper's
largest value does not bring in another case. Frame C, which does not fit the paper's frame area, adds AB3 (3 of 5).'''
TXT['supptable1-counts-by-case']='''**Result: not reproduced.** Of the three cases with all their stacks, one is within 10%: AB3 (354
against 337). AB1 has 412 counted synapses against 605, and even all of its 500 segmented synapses are fewer
than the paper counted. AB2 has more than the paper (469 against 395). Of 82 symmetric synapses
the paper counted in these cases, frame A has 44, 2 of them in AB1 (paper 29). With the smaller frame B, AB2 also comes within 10%.'''
TXT['groups']='''## table2-density-autopsy-lower and table2-nearest-neighbor-distance (blocked)

> Mean synaptic density is lower in autopsy samples (0.49) than in biopsy samples (0.66), and synapses
> are farther apart in autopsy than in biopsy samples (817 against 719 nm).

Both compare 3 autopsy with 5 biopsy cases by a Mann-Whitney test on the case values. The dataset has 2
of the 5 biopsy cases, and 3 of their 14 stacks. What can be computed follows.'''
TXT['groups_result']='''**Result: blocked, data missing.** With 3 and 2 cases the test cannot give P below 0.2, whatever the
values, so it cannot decide either claim. The values here show no difference: density 0.515 in
autopsy and 0.499 in biopsy, nearest neighbour 747 and 755 nm.'''
TXT['supptable1-nearest-neighbor-by-case']='''**Result: partially reproduced.** With neighbours among the counted synapses, four of five cases are
within tolerance (AB2 722, AB3 764, H38 743 and H18 768 nm). AB1 is at 756 nm, below its lower limit of 777. AB3
is within by 1 nm. With neighbours among all segmented synapses three cases are within. AB1 comes within tolerance (778
nm) only when the sparse, unfinished stack `AB1-T2-L3-S2` (824 nm) is included. The autopsy cases do not have larger
distances than the biopsy cases here.'''
TXT['table2-as-ss-ratio']='''**Result: partially reproduced.** The test finds no difference (P = 0.56, 0.66 with Yates' correction; 0.56
percentage points), as in the paper. Both percentages are above tolerance: 96.53% AS in autopsy and
96.86% in biopsy, against 93.45 and 93.26. Symmetric synapses are few in these files (finding below the data
check), so the shares of AS are not those of the finished segmentation.'''
TXT['supptable1-as-percentage-by-case']='''**Result: partially reproduced.** Three of five cases are within tolerance (AB2 92.95, H38 96.78 and H18
96.94%), under both readings and every frame. AB1 (99.21%) and AB3 (97.42%) have too few symmetric synapses.'''
TXT['csr_intro']='''Readings: points (a) counted synapses in frame A, or (b) every segmented synapse in the image volume; rule
(strict) no departure from the envelope of 99 random patterns at any distance, or (lenient) the same
but ignoring values of G below the envelope at distances under the mean Feret diameter of the stack's
synapses, the dead space of the legend. Points whose centroid is outside the box are dropped, and
counted below.'''
TXT['suppfig4-random-spatial-distribution']='''**Result: not reproduced.** Under the four readings no stack stays within the envelopes (0 of 10, paper
21 of 22); one of the four other seeds gives 1 of 10 for one reading. The departures are mostly F
above the envelope (fewer large voids than random) and, in 7 of 10 stacks under reading (a), K above it at larger
distances (clustered).

The rule is stricter than the paper's can have been. Only about 40% of uniform random patterns
pass it, so 21 of 22 stacks would not pass it even if all were random. With a test that has a fixed
5% error rate, 9 of 10 stacks are compatible with randomness under (a) and 8 of 10 under (b), under
the claim's seed, and `AB1-T2-L3-S2`, the unfinished stack, is rejected under both. That variant is not in the
criterion and does not decide the outcome. This outcome is no evidence against the paper's.'''
TXT['size_intro']='''## Size of the synaptic apposition surface

Areas are corrected by 0.93. All ten stacks are used: an unfinished stack lacks synapses, but the
areas of those it has are not affected. `sas` is the main measure and `mid` the check.'''
TXT['table3-as-larger-than-ss']='''**Result: partially reproduced.** AS are larger than SS in both groups. In autopsy the difference is
clear (95660 against 33587 nm2, P = 2.4e-12, 44 SS). In biopsy it is of the reported direction
(106747 against 62842 nm2) with P = 0.055, from 15 SS; it is below 0.05 with frame C, with the high
faces excluding, and over every segmented synapse (0.0087 to 0.027). Of the four means only biopsy AS is
within tolerance. Both SS means are below it.'''
TXT['supptable2-sas-area-by-case']='''**Result: partially reproduced.** AS are larger than SS in all five cases, for every way of counting and
both measures. The means are mostly outside the paper's SEM: under reading (a) H18 AS and H38 SS are
within, and under (b) H18 AS only. AB1 has 2 symmetric synapses, so its comparison rests on very little.'''
TXT['fig8ab-sas-distribution-as-vs-ss']='''**Result: partially reproduced.** In autopsy the distributions differ (D = 0.513, P = 7.2e-11; medians 72441
and 16710 nm2). In biopsy the median of AS is also larger (91176 against 55443 nm2), but with 15 SS the
test gives P = 0.19. It gives P = 0.040 when the high faces of frame A exclude, so the biopsy half depends on
the assumed frame.'''
TXT['fig8c-as-size-same-autopsy-biopsy']='''**Result: partially reproduced.** The case means do not differ (95660 in autopsy and 106747 nm2 in biopsy,
Mann-Whitney P = 0.80), though with 3 and 2 cases this test cannot find a difference. The distributions do
differ (D = 0.10, P = 0.0013), with larger AS in biopsy. The difference comes from H38: H18 alone does not differ from the autopsy AS
(P = 0.52), and H38 does (P = 3.1e-08).'''
TXT['blocked']='''## Blocked claims

- **Whole sample** (sample-stacks-and-synapses): 10 of 22 stacks are here.
- **Disector and size-frequency methods** (suppfig3-disector-matches-direct, disector-as-ss-ratio,
  size-frequency-higher-density): all rest on case H47, which is not in the dataset. The TEM images of the
  last are not public under any identifier the paper gives.
- **Shape** (table4-shape-proportions, macular-share-overall, supptable3-shape-by-case,
  fig4b-shape-autopsy-vs-biopsy, fig4c-perforated-more-as-autopsy, fig4d-no-shape-preference-biopsy,
  suppfig5-macular-as-smaller): the shape was judged by eye in EspINA (Methods, Three-Dimensional Analysis
  of Synapses), and the labels are not in the files. The cell below asks whether the voxels could replace them.
- **Postsynaptic targets** (fig9-target-distribution, fig10-as-prefer-spines-ss-shafts,
  target-as-ss-ratio, targets-overall-as-spines-ss-shafts, supptable4-targets-by-case,
  fig10-as-spine-heads-biopsy-higher, fig11-single-as-per-spine-head, suppfig6-as-spine-heads-larger): the
  targets were followed through the images, and neither the images nor the labels are in the files.'''
OUT='\n'.join(f"| {i} | {TESTED.get(i,'blocked: data missing')} |" for i in C)
TXT['summary']=f'''The share of AS with a hole runs from 84 to 98% down to 8 to 13% as the smallest hole that counts goes from 0 to 8000
nm2, and at no threshold do the five cases follow the paper's shares. The paper gives no size for a hole or an
indentation. The voxels therefore do not replace the labels.

## Summary

{FAIL}

| Claim | Outcome |
|---|---|
{OUT}

**How the analysis differs from the paper's.** Five of eight cases and 10 of 22 stacks are used. The counting
frame is placed by assumption. The SAS is recomputed from the voxels, not read from EspINA. No
correction for the fixation artifact can be made, as its volume per stack is not given. The stack
`AB1-T2-L3-S2` is left out of the density and neighbour claims.

**What was found about the dataset.**

- The files are not the finished segmentations behind the paper. In `AB1-T2-L3-S2` nothing is segmented
  beyond 3.13 of 5.82 um. AB1 has 500 segmented synapses, where the paper counted 605.
- Symmetric synapses are almost absent in AB1 (2 of 500) and few in AB3, H18 and H38 (2 to 3%).
- The two H38 files hold 25 notes in Spanish by the annotators, 13 of them asking for a review, and 35
  doubtful objects are left out of the tables of five stacks.
- SAS areas, shapes, targets, counting frames and images are not in the files, nor are cases H60, H47 and H94.
- The archive's description says 9 stacks. There are 10.'''
PY
cd $TMPDIR && v/bin/python build.py && cd - >/dev/null
cat > entries/cano-astorga-2021/README.md <<'E'
# Cano-Astorga, DeFelipe & Alonso-Nanclares (2021) from EBRAINS 5F04-N97

Tests the findings of [Cano-Astorga et al. (2021)](https://doi.org/10.1093/cercor/bhab120) that can be
tested on [EBRAINS 10.25493/5F04-N97](https://doi.org/10.25493/5F04-N97). The dataset holds EspINA
segmentations of 10 of the paper's 22 FIB/SEM stacks, from 5 of its 8 cases.

| Claim | Outcome |
|---|---|
| Mean density of about 0.60 synapses per cubic micrometre | Reproduced (0.51) |
| Density of each case | Not reproduced |
| Synapses counted in each case | Not reproduced |
| AS:SS ratio of 93:7 in autopsy and biopsy | Partially reproduced |
| Share of AS in each case | Partially reproduced |
| Synapses are placed at random in 21 of 22 stacks | Not reproduced |
| Distance to the nearest neighbour in each case | Partially reproduced |
| AS are larger than SS (means, case means, distributions) | Partially reproduced (three claims) |
| AS have the same size in autopsy and biopsy | Partially reproduced |
| Whole sample, and case values compared between autopsy and biopsy (three claims) | Blocked: data missing |
| Disector and size-frequency methods in case H47 (three claims) | Blocked: data missing |
| Synaptic shape (seven claims) | Blocked: data missing |
| Postsynaptic targets (eight claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The files are not the finished segmentations behind the paper: one stack is segmented in half of its
depth, symmetric synapses are few or absent in most stacks, and the annotators' review notes are still
in two files. The random placement claim fails under a rule that also rejects about 60% of
random patterns, so that outcome says little about the paper.

Checks made: the tables agree with the voxels in every row; the voxel size and the numbers of sections
agree with the paper; no synapse is in two stacks; the area measure returns the area of tilted disks.

- `reproduce_cano_astorga_2021.ipynb`: the analysis. It takes about two minutes.
- `fibsem_synapses.py`: loading of the tables and `.seg` archives, the image position in registered
  stacks, the counting frame, the synaptic apposition surface and the spatial functions.

The attempt record, with the reasons and the assumptions, is
[`attempts/cano-astorga-2021-01.yaml`](../../attempts/cano-astorga-2021-01.yaml).
E
sed -i 's/runtime_minutes: 4/runtime_minutes: 2/' entries/cano-astorga-2021/entry.yaml
cat > $TMPDIR/rec.py <<'PY'
import yaml,textwrap
ROOT=''
ids=[c['id'] for c in yaml.safe_load(open(ROOT+'claims/cano-astorga-2021.yaml'))['claims']]
NB='reproduce_cano_astorga_2021.ipynb'
CASES='Five of the eight cases (AB1, AB2, AB3, H18, H38) and 10 of the 22 stacks; H18 has one of its three stacks and H38 two.'
FRAME=('Assumption. The position of the counting frame is not given. Frame A has margins of 520 nm in x and y and 200 nm in z; its area is within 1% of the 60.69 um2 the paper '
 'prints for its disector frame (Methods, Disector Method) and its volumes within 4% of those of Supplementary Table 1 for the autopsy cases. Frames B (500 nm on every side) and C (300 nm), and '
 'frame A with the other three faces excluding, are shown.')
S2='Assumption. Stack AB1-T2-L3-S2 is left out, as nothing is segmented beyond 3.13 of its 5.82 um; the result with it is shown.'
ART='No correction for the fixation artifact, whose volume per stack is not given (Methods, 0 to 9.4%); the effect of the largest value is shown.'
SAS=('The files hold no SAS areas. They are computed from the segmented voxels with the algorithm the paper cites (Methods, Three-Dimensional Analysis of Synapses, "for details, see Morales et al. 2013"; '
 'doi:10.3389/fnana.2013.00020, section SAS extraction). A second measure, a mid surface clipped by the face-on outline, is shown.')
Q='Question for the authors, '
T={}
def t(i,o,m,n,d,assumed=True): T[i]=dict(claim=i,outcome=o,notebook=NB,output='claim:'+i,**({'measured':m} if m else {}),**({'assumed':True} if assumed else {}),notes=n,deviations=d)
t('table2-density-overall','reproduced',0.509,
 'Mean over five cases 0.509 (reading a), pooled 0.504 (reading b), tolerance 0.49 to 0.71. Frame B gives 0.500 and 0.498, frame C 0.495 and 0.489. With the unfinished stack AB1-T2-L3-S2 the values are 0.486 and 0.468, outside the tolerance, so the outcome rests on leaving it out. '
 "The paper's own values for these five cases average 0.554. "+Q+'what are the margins of the counting frame in each stack?',[CASES,FRAME,S2,ART])
t('supptable1-density-by-case','not_reproduced',None,
 'Within tolerance in 2 of 5 cases, AB1 0.485 (paper 0.54) and H18 0.566 (0.63). Outside, AB2 0.588 (0.50), AB3 0.473 (0.44) and H38 0.432 (0.66). Mean over stacks and pooled values agree to 0.001. Frame C, whose area is 12% larger than the one the paper prints, adds AB3 (3 of 5). With AB1-T2-L3-S2, AB1 falls to 0.372. '
 'The files differ from the finished segmentations (see the findings), which can explain the differences. '+Q+'the margins of the counting frame, as in table2-density-overall. H60, H47 and H94 are not in the dataset, so no measured list is given.',[CASES,FRAME,S2,ART])
t('supptable1-counts-by-case','not_reproduced',None,
 'Judged on the three cases with all their stacks. AB3 354 (paper 337) is within 10%; AB1 412 (605) and AB2 469 (395) are not. AB1 has 500 segmented synapses in all, fewer than the paper counted. AS and SS counted are 410 and 2 (AB1; paper 576 and 29), 436 and 33 (AB2; 372 and 23) and 345 and 9 (AB3; 307 and 30). '
 'With frame B, which is 9 to 13% smaller than the CF volumes of the paper, AB2 (421) is also within, which would make the claim partially reproduced. H18 has 196 and H38 304 in the stacks that are here. '+Q+'the margins of the counting frame, as in table2-density-overall.',[CASES+' Only the autopsy cases are compared.',FRAME])
t('table2-as-ss-ratio','partially_reproduced',[96.53,96.86],
 'No difference between the groups, chi-square P = 0.56 (0.66 with Yates), 0.56 percentage points, from 1191 AS and 44 SS in autopsy and 485 and 15 in biopsy. Both percentages are above tolerance (91.30 to 95.60 and 91.90 to 94.62), as symmetric synapses are few in the files. Every frame gives the same.',[CASES,FRAME],False)
t('supptable1-as-percentage-by-case','partially_reproduced',None,
 'Within tolerance in 3 of 5 cases, AB2 92.95, H38 96.78 and H18 96.94%, under both readings and all frames. AB1 (99.21) and AB3 (97.42) are above it. H60, H47 and H94 are not in the dataset.',[CASES,FRAME],False)
t('suppfig4-random-spatial-distribution','not_reproduced',0.0,
 'No stack stays within the envelopes under any of the four readings (0 of 10; 0 of 9 without AB1-T2-L3-S2). The five seeds give 0, 0, 0, 0 and 1 of 10 for counted synapses with the dead space of G ignored, and 0 of 10 for the other three readings. Departures are mostly F above the envelope and, in 7 of 10 stacks for counted synapses, K above it (clustered). '
 'The rule is stricter than the one the paper can have used, as only about 40% of uniform random patterns pass it. A variant with a fixed 5% error rate, not in the criterion, does not reject 9 of 10 stacks (counted synapses) and 8 of 10 (all), and rejects the unfinished AB1-T2-L3-S2 in both. The outcome is no evidence against the paper. '
 +Q+'by what rule was a stack judged to fit, and which centroids and volume were used?',
 [CASES,FRAME+' It bears on the readings that use counted synapses; those that use all synapses in the image volume give the same outcome.',
  'The functions are written in Python after the definitions of the Methods, not run in Spatstat, with Kaplan-Meier (F, G) and translation (K) edge corrections, the standard choice the criterion allows.',
  'The dead space of G is taken as distances below the mean Feret diameter of the synapses of the stack; the legend gives no limit.'],False)
t('supptable1-nearest-neighbor-by-case','partially_reproduced',None,
 'Neighbours among counted synapses, mean over stacks, AB2 722, AB3 764, H38 743 and H18 768 nm are within tolerance and AB1 (756, limit 777) is not; AB3 is within by 1 nm. Among all segmented synapses AB2, H38 and H18 are within. With AB1-T2-L3-S2, which is sparse, AB1 is 778 nm and all five are within. Autopsy cases do not have larger distances than biopsy cases here. '
 +Q+'can the nearest neighbour lie outside the counting frame?',[CASES,FRAME,S2])
t('table3-as-larger-than-ss','partially_reproduced',[95660,33587,106747,62842],
 'Synapse-level Mann-Whitney P = 2.4e-12 in autopsy (1191 AS, 44 SS) and 0.055 in biopsy (485 AS, 15 SS). The biopsy P is 0.027 with frame C, 0.0087 with the high faces excluding and 0.019 over every segmented synapse. Only the biopsy AS mean is within tolerance, so the outcome is the same under every frame. The second area measure gives 113737, 42289, 130454 and 87135 nm2 with P = 4.7e-12 and 0.077.',[CASES,FRAME,SAS],False)
t('supptable2-sas-area-by-case','partially_reproduced',None,
 'AS exceed SS in all 5 cases under every frame and both measures. Means over synapses, AS and SS, are AB1 79118 and 18946, AB2 94098 and 23742, AB3 113764 and 58072, H38 123475 and 81279, H18 90019 and 44404 nm2; H18 AS and H38 SS are within the SEM of the paper. AB1 has 2 SS. H60, H47 and H94 are not in the dataset.',[CASES,FRAME,SAS],False)
t('fig8ab-sas-distribution-as-vs-ss','partially_reproduced',None,
 'Autopsy D = 0.513, P = 7.2e-11, medians 72441 (AS) and 16710 nm2 (SS). Biopsy D = 0.274, P = 0.19, medians 91176 and 55443 nm2, with 15 SS. The biopsy P is 0.040 when the high faces of frame A exclude, 0.11 and 0.12 with frames B and C and 0.069 over every segmented synapse, so the biopsy half depends on the assumed frame. '+Q+'which three faces of the counting frame exclude?',[CASES,FRAME+' The low faces exclude in the main analysis.',SAS])
t('fig8c-as-size-same-autopsy-biopsy','partially_reproduced',None,
 'Case means 95660 (autopsy) and 106747 nm2 (biopsy), Mann-Whitney P = 0.80; with 3 and 2 cases this test cannot give P below 0.2. Kolmogorov-Smirnov D = 0.10, P = 0.0013, AS larger in biopsy. The difference comes from H38 (P = 3.1e-08 against autopsy; H18 P = 0.52). Mann-Whitney on stack means gives P = 0.38 and on synapses 9.6e-05. Every frame and both measures agree. '+Q+'was the Mann-Whitney test on the average area run on cases, stacks or synapses?',
 [CASES,FRAME,SAS,'Assumption. The Mann-Whitney test is on case means, as the criterion has it, since the paper does not state its unit.'])
def b(ids_,n,out=None,extra={}):
    for i in ids_: T[i]=dict(claim=i,outcome='blocked',blocked_by='data_missing',**({'notebook':NB,'output':'claim:'+i} if out else {}),notes=n)
b(['sample-stacks-and-synapses'],'The dataset holds 10 of the 22 stacks, with 2290 segmented synapses, 1735 of them in the assumed counting frame, in 5121 um3. The other 12 stacks are not public in any archive the paper names, and no other EBRAINS dataset names the paper.',1)
b(['table2-density-autopsy-lower'],'The test compares 3 autopsy with 5 biopsy cases, and 2 of the 5 biopsy cases are here (3 of 14 stacks). With 3 and 2 cases the test cannot give P below 0.2. The values here are 0.515 in autopsy and 0.499 in biopsy.',1)
b(['table2-nearest-neighbor-distance'],'As table2-density-autopsy-lower, 2 of the 5 biopsy cases are here and the test cannot give P below 0.2. The values here are 747 nm in autopsy and 755 in biopsy (neighbours among counted synapses), and 723 and 722 (among all).',1)
b(['suppfig3-disector-matches-direct','disector-as-ss-ratio'],'Rests on the three stacks of case H47, which is not in the dataset.')
b(['size-frequency-higher-density'],'Case H47 is not in the dataset, and the paper names no public deposit of the TEM images of Alonso-Nanclares et al. 2008.')
b('table4-shape-proportions macular-share-overall supptable3-shape-by-case fig4b-shape-autopsy-vs-biopsy fig4c-perforated-more-as-autopsy fig4d-no-shape-preference-biopsy suppfig5-macular-as-smaller'.split(),
 'The shape of each synapse was judged by eye in EspINA (Methods, Three-Dimensional Analysis of Synapses) and the labels are not in the files. The voxels do not replace them. The share of AS with a hole depends on the smallest hole counted (84 to 98% with any hole, 8 to 13% above 8000 nm2), no threshold gives the shares of Supplementary Table 3, and the paper gives no size for a hole or an indentation (also methods_underspecified for that route).')
b('fig9-target-distribution fig10-as-prefer-spines-ss-shafts target-as-ss-ratio targets-overall-as-spines-ss-shafts supptable4-targets-by-case fig10-as-spine-heads-biopsy-higher fig11-single-as-per-spine-head suppfig6-as-spine-heads-larger'.split(),
 'The postsynaptic targets were identified by following each synapse through the images (Methods, Three-Dimensional Analysis of Synapses). Neither the images nor the target labels are in the files.')
def f(kind,s,sev=None,out=None,about=None): return dict(kind=kind,statement=s,**({'about':about} if about else {}),**({'severity':sev} if sev else {}),**({'notebook':NB,'output':out} if out else {}))
F=[
f('data_missing','Stack AB1-T2-L3-S2 is segmented in half of its depth. Its 56 synapses all lie below 3.13 um of 5.82 um, and its density over the whole counting frame is 0.15 per um3 against 0.37 to 0.59 in the other stacks. Case AB1 has 500 segmented synapses, where the paper counted 605. Nothing in the files or the description says that it is unfinished.','major','finding-ab1-s2-incomplete'),
f('data_missing','Symmetric synapses are few or absent in most stacks. AB1 has 2 among 500, AB3 10 among 431, H18 9 among 286 and H38 9 among 407 (0.4 to 3.1%), where the paper counted 4.8 to 8.9%. For AB1 it counted 29. Whether they were not segmented or are labelled asymmetric cannot be told from the files.','major','finding-few-symmetric'),
f('other','The files are working versions, not the segmentations behind the paper. The two H38 .seg files hold 25 notes by the annotators in Spanish, 13 of them asking for a review ("Revisar"), two saying "No sé si es sinapsis" (I do not know if it is a synapse) of objects in the tables as symmetric. The .seg files of five stacks also hold 35 doubtful objects ("Dudosas") that the tables leave out without saying so.','major','finding-working-files','data'),
f('data_missing','The files lack what most of the findings of the paper rest on, namely the SAS areas, the shape and the postsynaptic target of each synapse, the counting frames and the images. Three cases (H60, H47, H94) and 12 of the 22 stacks are also not there, although the data statement of the paper points to this dataset.','major','finding-missing-measures'),
f('metadata_error','The description on EBRAINS says 9 valid image stacks. The files and the data descriptor have 10.','minor','finding-stack-count'),
f('metadata_insufficient','The columns of the tables have no description or units. The voxels show that positions, distances and diameters are in nm and Physical Size in nm3, and that the six distance columns run to the borders of the image, which drift by up to 3.4 um through a registered stack.','minor'),
f('methods_unavailable','Where were the six planes of the counting frame in each stack, and which three excluded? The paper gives CF volumes per case and one frame area (60.69 um2, for the disectors of H47). The densities by case, the counts and the biopsy half of Figure 8B depend on it.'),
f('methods_unavailable','By what rule was a stack judged to fit complete spatial randomness, and which centroids and volume were used? About 60% of random patterns leave a pointwise envelope of 99 simulations at some distance in F, G or K, so 21 of 22 stacks cannot have passed that rule.'),
f('methods_unavailable','Was the Mann-Whitney test on the average SAS area of AS in autopsy and biopsy (Results, Synaptic Size, paragraph 3) run on cases, stacks or synapses? On case means P = 0.80 here, and on synapses 9.6e-05.'),
f('methods_unavailable','Can the nearest neighbour of a counted synapse lie outside the counting frame? The case means differ by 23 to 36 nm between the two readings.'),
f('methods_unavailable','What volume was removed from each stack for the fixation artifact (Methods, 0 to 9.4%)? The densities cannot be corrected without it.'),
]
R=dict(schema_version=3,id='cano-astorga-2021-01',datasets=[dict(archive='ebrains',id='5f04-n97',version='v1',doi='10.25493/5F04-N97',relation='primary')],
 paper='doi:10.1093/cercor/bhab120',date='2026-12-27',entry='cano-astorga-2021',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),
  runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52164221035')),
 outcomes=[T[i] for i in ids],findings=F)
s=yaml.safe_dump(R,sort_keys=False,allow_unicode=True,width=100)
s=s.replace("date: '2026-12-27'","date: 2026-12-27")
open(ROOT+'attempts/cano-astorga-2021-01.yaml','w').write(s)
import collections;print(collections.Counter(o['outcome'] for o in T.values()),len(T),len(ids))
PY
$TMPDIR/v/bin/python $TMPDIR/rec.py; python tools/entry.py all entries/cano-astorga-2021 2>&1 | tail -12; date -u
```

```
Counter({'blocked': 21, 'partially_reproduced': 7, 'not_reproduced': 3, 'reproduced': 1}) 32 32
Installed kernelspec registry-cano-astorga-2021 in executed/cano-astorga-2021/.venv/share/jupyter/kernels/registry-cano-astorga-2021
0 error(s)
pass  reproduce_cano_astorga_2021.ipynb  (114 s)
Sun Dec 27 20:45:52 UTC 2026
```

**Agent**

Everything passes. Before handover, a check of a few statements against the source, plus the figures.

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import pandas as pd,os,nbformat,base64
S=pd.read_pickle(os.environ['TMPDIR']+'/S.pkl');print(S[(S['stack']=='H38-T2-L3-S1')&S.Name.str.contains('21[34]$')][['Name','Category']])
nb=nbformat.read('executed/cano-astorga-2021/reproduce_cano_astorga_2021.ipynb',4);k=0
for c in nb.cells:
    for o in c.get('outputs',[]):
        if 'image/png' in o.get('data',{}): k+=1;open(os.environ['TMPDIR']+f'/fig{k}.png','wb').write(base64.b64decode(o.data['image/png']))
        if o.output_type=='stream' and o.name=='stderr': print('STDERR',o.text[:300])
print(k)
E
grep -n -i "5F04\|data availability\|available" paper/*.txt | cut -c1-500 | head; grep -n "—\|rather" entries/cano-astorga-2021/*.py entries/cano-astorga-2021/*.md entries/cano-astorga-2021/*.ipynb attempts/cano-astorga-2021-01.yaml | cut -c1-160 | head; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -i 's/differ by 23 to 36 nm/differ by 20 to 36 nm/; s/frame C 0.495 and 0.489\. With/frame C 0.495 and 0.489 (the last just below the limit). With/' $TMPDIR/rec.py && $TMPDIR/v/bin/python $TMPDIR/rec.py && python tools/entry.py check entries/cano-astorga-2021 | tail -3 && python tools/entry.py handover entries/cano-astorga-2021 | tail -5; ls executed/cano-astorga-2021/handover; grep -c "Result:" executed/cano-astorga-2021/handover/*.ipynb; git status --short | grep -v "^?? \.\(bash\|git\|idea\|mcp\|prof\|rip\|vsc\|zp\|zs\)"; date -u
```

```
Counter({'blocked': 21, 'partially_reproduced': 7, 'not_reproduced': 3, 'reproduced': 1}) 32 32
0 error(s)
wrote executed/cano-astorga-2021/handover
cano-astorga-2021.yaml
fibsem_synapses.py
reproduce_cano_astorga_2021.ipynb
0
?? attempts/cano-astorga-2021-01.yaml
?? entries/cano-astorga-2021/
?? scripts
Sun Dec 27 20:46:54 UTC 2026
```

**Agent**

The attempt on cano-astorga-2021 is finished through step 6. The entry is locked, its checks give 0 errors, the notebook runs clean, and the handover is built. I have not verified my own work, and nothing is committed.

## 1. Outcomes

There are 32 claims: 1 reproduced, 7 partially reproduced, 3 not reproduced and 21 blocked. AS and SS are asymmetric and symmetric synapses. "Assumed" means the outcome rests on a choice the paper leaves open.

| Claim | Outcome | Main numbers |
|---|---|---|
| table2-density-overall | reproduced (assumed) | 0.509 per µm³ (paper 0.60 ± 0.11) |
| supptable1-density-by-case | not reproduced (assumed) | 2 of 5 cases within tolerance |
| supptable1-counts-by-case | not reproduced (assumed) | 1 of the 3 cases with all stacks |
| table2-as-ss-ratio | partial | P = 0.56, but 96.5 and 96.9% AS (paper 93) |
| supptable1-as-percentage-by-case | partial | 3 of 5 cases |
| suppfig4-random-spatial-distribution | not reproduced | 0 of 10 stacks (paper 21 of 22) |
| supptable1-nearest-neighbor-by-case | partial (assumed) | 4 of 5 cases |
| table3-as-larger-than-ss | partial | autopsy P = 2.4e-12, biopsy P = 0.055 |
| supptable2-sas-area-by-case | partial | AS larger in 5 of 5 cases, most means outside tolerance |
| fig8ab-sas-distribution-as-vs-ss | partial (assumed) | autopsy P = 7e-11, biopsy P = 0.19 with 15 SS |
| fig8c-as-size-same-autopsy-biopsy | partial (assumed) | case means P = 0.80, distributions P = 0.0013, driven by H38 |
| sample-stacks-and-synapses | blocked, data missing | 10 of 22 stacks |
| table2-density-autopsy-lower, table2-nearest-neighbor-distance | blocked, data missing | with 3 against 2 cases, P cannot go below 0.2 |
| suppfig3-disector-matches-direct, disector-as-ss-ratio, size-frequency-higher-density | blocked, data missing | case H47 is absent |
| Seven shape claims | blocked, data missing | no shape labels |
| Eight postsynaptic target claims | blocked, data missing | no target labels or images |

The random-placement outcome is not evidence against the paper. The envelope rule in the criterion also rejects about 60% of truly random patterns. A variant with a fixed 5% error rate does not reject 9 of 10 stacks for counted synapses, or 8 of 10 for all synapses.

## 2. The dataset

**Findings**
- **Not the final segmentations:** the two H38 files still hold 25 annotator notes in Spanish, 13 of them asking for a review. The tables leave out 35 "doubtful" objects without saying so.
- **Unfinished stack:** AB1-T2-L3-S2 is segmented only to 3.13 of 5.82 µm. AB1 has 500 segmented synapses, where the paper counted 605.
- **Few symmetric synapses:** AB1 has 2, where the paper counted 29. AB3, H18 and H38 are also low.
- **Missing data:** SAS (synaptic apposition surface) areas, shapes, targets, counting frames, images, and cases H60, H47 and H94.
- **Minor:** EBRAINS says 9 stacks but there are 10, and the table columns have no units or descriptions.

**Assumptions**
- **Counting frame:** margins of 520 nm in x and y and 200 nm in z. This fits the printed frame area to 1% and the autopsy volumes to 4%. Alternatives are shown.
- **Unfinished stack:** it is left out of the density and neighbour claims. With it, overall density is 0.486 and falls outside tolerance.
- **Mann-Whitney test in fig8c:** run on case means.
- **SAS areas (a substitution):** recomputed from the voxels with the algorithm the paper cites. AS means are 0.81 to 1.08 times the paper's.

**Questions for the paper's authors**
1. Where were the counting frame's planes, and which three excluded?
2. By what rule did a stack "fit" randomness, and on which points and volume?
3. Was the fig8c Mann-Whitney test run on cases, stacks or synapses?
4. Can a nearest neighbour lie outside the frame?
5. How much volume was removed per stack for the fixation artifact?

I asked a reader nothing.

## 3. Protocol points

1. **Partial samples:** it does not say how to judge "every case" or "most cases" when only some cases are in the dataset. I judged the cases present and recorded this as a deviation.
2. **Tests that cannot succeed:** it does not cover a test that cannot reach significance with the cases available. I blocked those as `data_missing` and showed the values.
3. **Criteria that random data fail:** the false-positive rule applies only when the paper states a chance level. I followed the criterion and recorded the caveat.
4. **Unfinished data:** there is no rule for excluding it. I excluded the stack as an assumption and showed both results.
5. **Working files:** no finding kind fits. I used `other`, about the data.
6. **Missing derived measures:** it does not say whether to recompute one with a cited algorithm. I did, with a second measure as a check.
7. **`measured`:** it needs one value per expected value, which fails when cases are absent. I left it out there and put the values in the notes.
8. **Identifier case:** `5F04-N97` and `5f04-n97` both appear. I used lower case in the entry id.

## 4. Runtime and failures

The notebook takes about 2 minutes, and the last clock check was 20:46 UTC. No registry run failed. One exploratory script crashed on a column name and was fixed. The image position is poorly fixed in parts of three stacks (AB1-S2, AB2-S1, H38-S1), and 41 of 2255 synapses fall outside the recovered image.

## End of run

44 turns, 23 minutes, $5.04 at API prices, result: success.
