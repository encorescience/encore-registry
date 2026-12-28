# dominguez-alvaro-2019 · author · run 52174883840

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper entries claims attempts docs docs/archives | head -100
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/ebrains.md; cat claims/dominguez-alvaro-2019.yaml; ls -la paper; wc paper/*
```

```
<persisted-output>
Output too large (50.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f026e42a-be97-4c28-8c4b-ee4c186cd37b/tool-results/b43wqwekq.txt

Preview (first 2KB):
Sun Dec 27 21:53:53 UTC 2026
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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,330p docs/protocol.md | tail -c +1800 | head -c 28000
```

**Agent calls Bash**

```bash
tail -c +29700 docs/protocol.md; ls . paper entries claims attempts docs docs/archives | head -100
```

```
flows/attempt.yml) workflow, one role at a time:
`author`, `author-answers` when a reader answered a question on the claims
file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
[... 280 more lines not kept]
```

````
- Quote a bound or an effect size for every variant you show, not only the
     main one.
   - End with a short conclusion beginning "**Result: ...**". Every sentence
     in it must be backed by a number printed above it. Analyses run outside
     the notebook, while preparing, may be mentioned as not run here, but
     never decide an outcome or supply a number in the record.
4. **Summary.** A table of all claims and outcomes, how the analysis differs
   from the paper's, and what was found about the dataset.

### 4. Lock, check and run

```bash
python tools/entry.py lock entries/<name>
python tools/entry.py all  entries/<name>    # check, then run from a clean environment
```

`lock` pins every package, with its hashes, for the entry's Python version, and records that version as
`python` in entry.yaml (the registry's current one for a new entry). Commit notebooks without outputs. Read the executed copy in
`executed/<name>/` and confirm the conclusions still match the numbers: counts
near a threshold can move when a random split changes.
[... 426 more lines not kept]
````

**Agent calls Bash**

```bash
cat claims/dominguez-alvaro-2019.yaml; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/ebrains.md | head -c 29000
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
[... 481 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 30200 docs/protocol.md | tail -c 700; echo; echo =====; python3 - <<'E'
s=open('docs/protocol.md').read()
i=s.index("When the readings give different outcomes, or the paper does not settle"); j=s.index("### 4. Lock, check and run")
print(len(s),i,j); print(s[i:j])
E
```

```
s null or reference where the conclusion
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
   from the paper's, and what was found ab
=====
50016 20690 30218
When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 claims/dominguez-alvaro-2019.yaml
```

```
# Claims for Dominguez-Alvaro et al. (2019), "3D Electron Microscopy Study of Synaptic Organization of
# the Normal Human Transentorhinal Cortex and Its Possible Alterations in Alzheimer's Disease",
# eNeuro, doi:10.1523/eneuro.0140-19.2019. Dataset: EBRAINS 10.25493/QDQJ-V0Z.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: the article as served by PubMed Central (PMC6620390, open access JATS, flattened to
# text): main text, Methods, legends, Tables 1 to 6 and the review synthesis. Supplement read: the
# four extended data tables (2-1, 2-2, 2-3, 4-1; DOCX). No PDF was supplied, so the figures were not
# seen; their legends were read. Movie 1 was not seen.
#
# Code: the paper links no analysis code. It names EspINA 2.1.9
# (http://cajalbbp.cesvima.upm.es/espina/) for segmentation and measurement, and GraphPad Prism 5.00
# and SPSS v24 for the tests. No code was read.
#
# Data the paper used (as it reports them). Neuropil of Layer II of the human transentorhinal cortex
# (TEC), autopsy tissue, postmortem delay under 4 h. Five control cases: AB1 (male, 45), AB2
# (female, 53), IF10 (male, 66), M16 (male, 40), M17 (male, 36). Five Alzheimer's disease (AD)
# cases: IF1 (female, 80), IF2 (female, 94), IF6 (male, 85), VK11 (female, 87), VK22 (female, 86).
# Three FIB/SEM stacks per case, 30 in all; 5 nm/pixel in xy, 20 nm sections, 2048 x 1536 pixels, 149
[... 563 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 claims/dominguez-alvaro-2019.yaml | head -c 28000
```

```
pine necks (0.7%
    for AS and 0.1% for SS
  expected:
  - quantity: AD AS on spine heads, of all synapses
    value: 46.1
    tolerance: 4.61
    unit: '%'
  - quantity: AD AS on dendritic shafts, of all synapses
    value: 45.1
    tolerance: 4.51
    unit: '%'
  - quantity: AD SS on dendritic shafts, of all synapses
    value: 7.3
    tolerance: 0.73
    unit: '%'
  - quantity: AD SS on spines, of all synapses
    value: 0.7
    tolerance: 0.07
    unit: '%'
  - quantity: AD AS on spine necks, of all synapses
[... 626 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 claims/dominguez-alvaro-2019.yaml; wc paper/*; ls -la questions papers/datasets/dominguez* | head; cat papers/datasets/dominguez*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; ls entries/fouke-2025; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md} attempts/fouke-2025-01.yaml; ls entries/fouke-2025/*; ls papers/author-notes/ 2>/dev/null | grep -i domin; which uv python python3; python3 -c "import fsspec,pandas,scipy,h5py"
```

```
Exit code 1
Sun Dec 27 21:54:05 UTC 2026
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
[... 172 more lines not kept]
```

**Agent calls Bash**

```bash
U=cbe4dcac-3fb5-4499-aeec-94f43ed50483; curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/$U?limit=500" | head -c 9000; echo; curl -s https://search.kg.ebrains.eu/api/groups/public/documents/$U | head -c 9000; python3 - <<'E'
import json
d=json.load(open('targets/ebrains.json'))
def f(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'qdqj' in v.lower() for v in o.values()): print(json.dumps(o)[:4000]); return
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)
E
```

**Agent calls Bash**

```bash
sed -n 1,420p paper/*.txt | cut -c1-3000 | head -c 29000
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 420,2000p paper/*.txt | tr -s '\n' | python3 -c "
import sys;s=sys.stdin.read();i=s.find('## References');print(len(s),i);print(s[:29000])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cd $TMPDIR/w && uv venv -q --python 3.12 v && uv pip install -q --python v/bin/python numpy scipy pandas xlrd fsspec aiohttp requests matplotlib pypdf nbformat pyyaml jsonschema statsmodels 2>&1 | tail -3
cat > ls.py <<'E'
import requests
U="cbe4dcac-3fb5-4499-aeec-94f43ed50483"
o=requests.get(f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{U}?limit=500").json()["objects"]
for x in o: 
    if x["bytes"]: print(x["bytes"],x["hash"][:8],x["name"])
E
v/bin/python -I ls.py
cat > dd.py <<'E'
import fsspec,io,pypdf
U="cbe4dcac-3fb5-4499-aeec-94f43ed50483"
b=fsspec.open(f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{U}/DataDescriptor_FIBSEM-HumanTEC-layer2.pdf").open().read()
for p in pypdf.PdfReader(io.BytesIO(b)).pages: print(p.extract_text())
E
v/bin/python -I dd.py
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
d=json.load(open('targets/ebrains.json'))
def f(o):
    if isinstance(o,dict):
        if 'name' in o and isinstance(o['name'],str) and ('synap' in o['name'].lower() or 'entorhinal' in o['name'].lower()): print(o.get('id'),o.get('kg_id'),o['name'],json.dumps(o.get('papers'))[:300]); 
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)
E
curl -s -G "https://api.datacite.org/dois" --data-urlencode "query=prefix:10.25493 AND (transentorhinal OR \"trans entorhinal\" OR (synapses AND Alzheimer))" --data-urlencode "page[size]=100" | python3 -c "
import json,sys
for r in json.load(sys.stdin)['data']:
    a=r['attributes']; print(r['id'],a['titles'][0]['title'][:160], [x['relatedIdentifier'] for x in a['relatedIdentifiers']][:4])"
```

```
47616 b5096409 AB1/AB1 TEC L2 S1/AB1-TEC-L2-Stack1-Raw information-Morfologia y Post.xls
44544 024a51fa AB1/AB1 TEC L2 S1/AB1-TEC-L2-Stack1-Raw information-espacial.xls
434 02e19f3c AB1/AB1 TEC L2 S1/CF_Data_TEC-AB1-Layer2-Stack1-alineado.tif.txt
439 3004a05c AB1/AB1 TEC L2 S1/CF_Ortogonal_Data_TEC-AB1-Layer2-Stack1-alineado.tif.txt
21879376 911e4532 AB1/AB1 TEC L2 S1/TEC-AB1-Layer2-Stack1-segmented-post.seg
46736254 cadf3cc1 AB1/AB1 TEC L2 S2/AB1-L2-serie2-completa-alineada-segmented-CF-Post.seg
39424 32196933 AB1/AB1 TEC L2 S2/AB1-TEC-L2-Stack2- Raw information-Morfologia y Post.xls
63488 15a036e1 AB1/AB1 TEC L2 S2/AB1-TEC-L2-Stack2-Raw information-Espacial.xls
433 13b6afdf AB1/AB1 TEC L2 S2/CF_Data_AB1-L2-serie2-completa-alineada-GB2.tif.txt
444 e7088fab AB1/AB1 TEC L2 S2/CF_ortogonal_Data_AB1-L2-serie2-completa-alineada-GB2.tif.txt
33266668 470a7e9c AB1/AB1 TEC L2 S3/AB1-L2-serie3-completa-alineada-segmented-CF-post.seg
40448 179b1550 AB1/AB1 TEC L2 S3/AB1-TEC-L2-Stack3-Raw information-Espacial.xls
38400 4ae078fc AB1/AB1 TEC L2 S3/AB1-TEC-L2-Stack3-Raw information-Morfologia y Post.xls
434 cbaf3fb3 AB1/AB1 TEC L2 S3/CF_Data_AB1-L2-serie3-completa-alineada-GB2.tif.txt
442 726d688b AB1/AB1 TEC L2 S3/CF_ortogonal_Data_AB1-L2-serie3-completa-alineada-GB2.tif.txt
42114706 bed872b7 AB2/AB2 TEC L2 S1/AB2 TEC L2-serie5-segmented-CF.seg
61952 a6d32a41 AB2/AB2 TEC L2 S1/AB2-TEC-L2-Serie5-Raw information-Espacial.xls
64512 4678b9fe AB2/AB2 TEC L2 S1/AB2-TEC-L2-Serie5-Raw information-Morfologia y Post.xls
433 8c7b1ef7 AB2/AB2 TEC L2 S1/CF_Data_AB2 TEC L2-serie5-alineado-GB2.tif.txt
444 84c5c437 AB2/AB2 TEC L2 S1/CF_ortogonal_Data_AB2 TEC L2-serie5-alineado-GB2.tif.txt
[... 137 more lines not kept]
```

Result: the fetched text is not kept.

**Agent**

The dataset holds the five control cases only (15 stacks), and I found no EBRAINS deposit for the AD cases, so the AD claims look blocked. Next I'm inspecting the spreadsheets.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n -i -E "availab|deposit|ebrains|zenodo|repository" ~/work/encore-registry/encore-registry/paper/*.txt | cut -c1-400 | head
cat > sv.py <<'E'
import requests,fsspec,io,pickle,xlrd,sys
from urllib.parse import quote
U="cbe4dcac-3fb5-4499-aeec-94f43ed50483"; B=f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{U}"
o=requests.get(B+"?limit=500").json()["objects"]
def rd(n): return fsspec.open(B+"/"+quote(n)).open().read()
for x in o:
    n=x["name"]
    if n.endswith(".txt") and ('AB1 TEC L2 S1' in n or 'M17 TEC L2 S3' in n): print(n); print(rd(n).decode('latin1'))
    if n.endswith(".xls"):
        b=xlrd.open_workbook(file_contents=rd(n))
        print("##",n)
        for s in b.sheets(): print("   ",repr(s.name),s.nrows,s.ncols,[str(c)[:60] for c in s.row_values(0)] if s.nrows else '')
E
v/bin/python -I sv.py > sv.txt; wc sv.txt; head -c 25000 sv.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The data sheets are small, so I'll fetch them concurrently from here on.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > tg.py <<'E'
import requests,fsspec,io,xlrd,collections
import pandas as pd
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote
U="cbe4dcac-3fb5-4499-aeec-94f43ed50483"; B=f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{U}"
def rd(n): return fsspec.open(B+"/"+quote(n)).open().read()
o=[x["name"] for x in requests.get(B+"?limit=500").json()["objects"] if x["name"].endswith(".xls")]
with ThreadPoolExecutor(8) as ex: raw=dict(zip(o,ex.map(rd,o)))
tags=collections.Counter()
for n in o:
    b=xlrd.open_workbook(file_contents=raw[n])
    for s in b.sheets():
        if not s.name.startswith("Syn"): continue
        R=[s.row_values(i) for i in range(s.nrows)]
        if "Morfo" in n:
            print("##",n.split("/")[1],s.name,s.nrows-1, "headers",R[0][1:]); 
            for r in R[1:3]+R[-3:]: print("    ",r)
            h=R[0]; 
            for r in R[1:]: tags[(s.name[8:11],r[h.index("Tags")])]+=1
            print("    CF",dict(collections.Counter(repr(r[-1]) for r in R[1:])), "types", dict(collections.Counter(type(r[1]).__name__ for r in R[1:])))
for k,v in tags.most_common(): print(v,k)
E
time v/bin/python -I tg.py > tg.txt; wc tg.txt; head -c 28000 tg.txt
```

```
real	0m10.823s
user	0m1.242s
sys	0m0.112s
  327  2642 27102 tg.txt
## AB1 TEC L2 S1 Synapse>Asymmetric 164 headers ['SAS Area', 'SAS Perimeter', 'SAS Area Ratio', 'Tags', 'Inc. Global CF']
     ['Asymmetric 3', 26806.80668331066, 683.9080802721521, 0.04333986305020521, '', 0.0]
     ['Asymmetric 4', 176514.66841365924, 1774.1295012749176, 0.039568165565392555, '', 0.0]
     ['Asymmetric 240', 74753.45504667559, 1500.2585158726038, 0.022613508844535057, 'macular;unknown', 1.0]
     ['Asymmetric 241', 147015.62683757395, 1852.389823023133, 0.030485232405528473, 'incluida;macular;shaft', 0.0]
     ['Asymmetric 242', 204668.63414171065, 2075.536661565304, 0.059704947777110884, 'macular;unknown', 1.0]
    CF {'0.0': 52, '1.0': 112} types {'float': 164}
## AB1 TEC L2 S1 Synapse>Symmetric 12 headers ['SAS Area', 'SAS Perimeter', 'SAS Area Ratio', 'Tags', 'Inc. Global CF', 'Inc. Global (1) CF']
     ['Symmetric 42', 115075.73987159219, 1851.796213100938, 0.03103746420363196, 'comparte espina con asimetrica 181;head;herradura', 1.0, 'Unavailable']
     ['Symmetric 45', 42316.8029512306, 995.0094558148974, 0.02966750705951038, '', 0.0, 'Unavailable']
     ['Symmetric 224', 90472.17389166194, 1814.242497817459, 0.013839231878445823, 'incluida;macular;shaft espinoso', 'Unavailable', 1.0]
     ['Symmetric 226', 84744.56128958892, 2411.0306872675496, 0.33955952887455254, '', 'Unavailable', 0.0]
     ['Symmetric 227', 35708.221688700054, 810.5876417994364, 0.03448357781616784, 'incluida;macular;unknown', 'Unavailable', 1.0]
    CF {"'Unavailable'": 4, '1.0': 5, '0.0': 3} types {'float': 12}
## AB1 TEC L2 S2 Synapse>Asymmetric 237 headers ['SAS Area', 'SAS Perimeter', 'SAS Area Ratio', 'Tags', 'Inc. Global CF']
     ['Asymmetric 1', 64608.95759204639, 1182.401995997845, 0.035913502046416745, '', 0.0]
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'E'
import zipfile,re,glob
for f in sorted(glob.glob('paper/*.docx')):
    x=zipfile.ZipFile(f).read('word/document.xml').decode()
    print('##',f)
    for r in re.findall(r'<w:tr[ >].*?</w:tr>',x,re.S):
        print(' | '.join(''.join(re.findall(r'<w:t(?: [^>]*)?>([^<]*)',c)) for c in re.findall(r'<w:tc>.*?</w:tc>',r,re.S)))
E
cd $TMPDIR/w; cat > an.py <<'E'
import requests,fsspec,io,xlrd,collections,pickle,re
import pandas as pd, numpy as np
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote
U="cbe4dcac-3fb5-4499-aeec-94f43ed50483"; B=f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{U}"
def rd(n): return fsspec.open(B+"/"+quote(n)).open().read()
o=[x["name"] for x in requests.get(B+"?limit=500").json()["objects"] if x["name"].endswith(".xls")]
with ThreadPoolExecutor(8) as ex: raw=dict(zip(o,ex.map(rd,o)))
rows=[];esp=[]
for n in o:
    b=xlrd.open_workbook(file_contents=raw[n])
    for s in b.sheets():
        if not s.name.startswith("Syn"): continue
        h=s.row_values(0); case=n.split("/")[0]; stack=n.split("/")[1][-2:]
        for i in range(1,s.nrows):
            r=dict(zip(h,s.row_values(i)))
            cf=[v for k,v in r.items() if k.startswith("Inc.")]
            d=dict(case=case,stack=stack,type=s.name[8:],name=r["Name"],cf=max([v for v in cf if isinstance(v,float)],default=np.nan))
            if "Morfo" in n:
                num=lambda v: v if isinstance(v,float) else np.nan
                d.update(area=num(r.get("SAS Area",r.get("Area"))),perim=num(r.get("SAS Perimeter",r.get("Perimeter"))),curv=num(r.get("SAS Area Ratio",r.get("Area Ratio"))),rawarea=r.get("SAS Area",r.get("Area")),tags=r["Tags"],notes=r.get("Notes","")); rows.append(d)
            else:
                d.update(x=r["Centroid X"],y=r["Centroid Y"],z=r["Centroid Z"]); esp.append(d)
m=pd.DataFrame(rows);e=pd.DataFrame(esp)
m.to_pickle("m.pkl"); e.to_pickle("e.pkl")
E
v/bin/python -I an.py
cat > a2.py <<'E'
import pandas as pd,numpy as np
pd.set_option("display.width",220,"display.max_rows",500,"display.max_columns",30,"display.max_colwidth",90)
m=pd.read_pickle("m.pkl")
def shape(t):
    for k,v in dict(macular="macular",perforada="perforated",herradura="horseshoe",fragment="fragmented").items():
        if k in t: return v
    return ""
def targ(t):
    ts=[a.strip() for a in t.replace(",",";").split(";")]
    if "head" in ts: return "head"
    if "neck" in ts: return "neck"
    if "shaft espinoso" in ts: return "spiny"
    if "shaft" in ts or "shaft terminal" in ts: return "aspiny"
    if "unknown" in ts: return "unknown"
    return ""
m["shape"]=m.tags.map(shape); m["target"]=m.tags.map(targ)
print(pd.crosstab([m.type,m.cf],m["shape"].replace("","none")))
i=m[m.cf==1]
for c in ("shape","target"): print(pd.crosstab([i.type,i.case],i[c].replace("","none"),margins=True))
print(pd.crosstab([i.type,i.case,i.stack],i["target"].replace("","none"),margins=True))
print(m[(m.cf==1)&((m["shape"]=="")|(m.target==""))][["case","stack","name","tags","notes"]])
print(m[(m.cf==0)&(m.tags!="")][["case","stack","name","tags","notes"]])
print("notes",m[m.notes!=""][["case","stack","name","tags","notes"]])
print("noSAS",m[m.area.isna()][["case","stack","name","tags","rawarea"]])
print("dup values",m[m.duplicated(["area","perim"],keep=False)&m.area.notna()][["case","stack","name","area","tags"]])
print("dup names",m[m.duplicated(["case","stack","type","name"],keep=False)][["case","stack","name","tags"]])
for f in (1,1/.933):
    s=i.assign(area=i.area*f,perim=i.perim*f**.5,target=i.target.replace(dict(spiny="shaft",aspiny="shaft")))
    for c in ("shape","target"): print(f,s.groupby(["type",c])[["area","perim","curv"]].agg(["mean","sem","count"]).round(3))
print(i.describe())
E
v/bin/python -I a2.py
```

Result: not kept, because it reads the paper's text.

**Agent**

The deposited tags reproduce the paper's per-case counts almost exactly (AS shapes 2144/302/99/16 against 2145/302/98/16). Now the sizes and the anomalies.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i '/i.case,i.stack\],i\["target"\]/d' a2.py; v/bin/python -I a2.py | tail -n +38
```

```
617    AB2    S1   Asymmetric 21                                                                                     
741    AB2    S1  Asymmetric 159                                                                                     
876    AB2    S1  Asymmetric 302  comparte espina con asimetrica 168;comparte espina con asimetrica 204;macular      
1108   AB2    S3   Asymmetric 48                                                                                     
1275  IF10    S1  Asymmetric 126                                                                                     
1652  IF10    S3   Asymmetric 87                                                                                     
2284   M16    S3   Asymmetric 93                                                           salta slides;unknown      
2551   M17    S1   Asymmetric 68                                                      no deberia estar incluida      
2757   M17    S1  Asymmetric 316                                                                                     
3465   M17    S3  Asymmetric 306                                                      no deberia estar incluida      
      case stack             name                               tags notes
21     AB1    S1    Asymmetric 33                             dudosa      
98     AB1    S1   Asymmetric 137                  herradura;unknown      
113    AB1    S1   Asymmetric 154                       head;macular      
134    AB1    S1   Asymmetric 196                             dudosa      
162    AB1    S1   Asymmetric 241             incluida;macular;shaft      
166    AB1    S1    Symmetric 176                   corregida;dudosa      
167    AB1    S1    Symmetric 202                   corregida;dudosa      
169    AB1    S1    Symmetric 219                    macular;unknown      
171    AB1    S1    Symmetric 222           incluida;macular;unknown      
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > a3.py <<'E'
import pandas as pd,numpy as np,re
pd.set_option("display.width",220,"display.max_rows",500,"display.max_columns",30,"display.max_colwidth",110)
src=open("a2.py").read().split("print(pd.crosstab")[0]; exec(src)
i=m[m.cf==1]
print(i.groupby(["case","stack","type","target"]).size().unstack(fill_value=0))
print(i[(i["shape"]=="")][["case","stack","type","name","tags","target","area"]])
# odd tags
odd=m[m.tags.str.contains("misma|mimsa|duplic|dos cab|bifur|terminal|unknown, |posible|salta|neck;shaft|compart")|m.notes.str.contains("compart")]
print(odd[["case","stack","name","cf","tags","notes"]])
s=m.set_index(["case","stack","name"])
print(s.loc[("M16","S3")].loc[["Asymmetric 232","Asymmetric 313"]] if "Asymmetric 313" in s.loc[("M16","S3")].index else "")
e=pd.read_pickle("e.pkl")
j=m.merge(e,on=["case","stack","type","name"],how="outer",suffixes=("","_e"),indicator=True)
print(j.groupby(["case","stack"])._merge.value_counts().unstack()); 
b=j[j._merge=="both"]; print("cf disagree",(b.cf!=b.cf_e).sum()); print(b[b.cf!=b.cf_e][["case","stack","name","cf","cf_e","tags"]])
print("espacial only",j[j._merge=="right_only"][["case","stack","type","name","cf_e"]])
print("morph only incl",j[j._merge=="left_only"][["case","stack","type","name","cf","tags"]].groupby(["case","stack","type","cf"]).size())
print(e[["x","y","z"]].describe()); print("dup centroid",e[e.duplicated(["x","y","z"],keep=False)])
# exponent area~perimeter: curvature extremes
print(i.groupby(["case","type"])[["area","perim","curv"]].mean())
E
v/bin/python -I a3.py &
cat > seg.py <<'E'
import fsspec,io,zipfile
from urllib.parse import quote
U="cbe4dcac-3fb5-4499-aeec-94f43ed50483"
n="AB2/AB2 TEC L2 S3/AB2 TEC L2-serie3 alineada-GB2-segmented-CF.seg"
b=fsspec.open(f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{U}/"+quote(n)).open().read()
print(b[:40]); z=zipfile.ZipFile(io.BytesIO(b)); N=z.namelist(); print(len(N))
import collections; print(collections.Counter(x.split("/")[0]+"|"+x.rsplit(".",1)[-1][-12:] for x in N).most_common(30))
small=[x for x in z.infolist() if not x.filename.split("/")[-1][:1].isdigit()]
for x in N[:25]+N[-15:]: print(x,z.getinfo(x).file_size)
for x in N:
    if x.lower().endswith((".txt",".dot",".ini",".csv",".xml")) or "tag" in x.lower() or "setting" in x.lower(): print("==",x,z.read(x)[:900])
E
v/bin/python -I seg.py > seg.txt 2>&1 & wait; echo SEG; head -c 9000 seg.txt
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'])
for c in n['cells'][:7]: print('-----',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:2200])
E
sed -n 1,30p entries/fouke-2025/omr.py; grep -n -A22 "^findings" attempts/fouke-2025-01.yaml; grep -n -B1 -A12 "outcome: blocked" attempts/fouke-2025-01.yaml | head -40; python3 tools/entry.py --help | head -30; ls schemas; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')); print(json.dumps(s)[:14000])
E
grep -n -i "embed\|literal\|savefig\|install\|colab\|tag" tools/entry.py | head -60
```

```
target                    aspiny  head  neck  spiny  unknown
case stack type                                             
AB1  S1    Asymmetric  1      18    35     1      7       50
           Symmetric   0       2     1     0      2        1
     S2    Asymmetric  2      30    66     1     26       52
           Symmetric   0       4     1     0      6        0
     S3    Asymmetric  0       9    51     0      8       47
           Symmetric   0       2     1     0      3        2
AB2  S1    Asymmetric  3      14    65     1     25      120
           Symmetric   0       3     0     1      4        0
     S2    Asymmetric  0      13    19     0      5       94
           Symmetric   0       6     0     0      1        0
     S3    Asymmetric  1      17     7     0      5       47
           Symmetric   0       1     0     0      0        0
IF10 S1    Asymmetric  1      32    44     1     17       35
           Symmetric   0       3     0     0      5        1
     S2    Asymmetric  0      21    51     1     26       39
           Symmetric   0       5     1     0      4        0
     S3    Asymmetric  1      17    51     0     43       35
           Symmetric   0       3     0     0      4        0
[... 255 more lines not kept]
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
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

[... 277 more lines not kept]
```

```
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was published with; reuses: data the paper reuses from another study.", "enum": ["primary", "reuses"]}}, "if": {"properties": {"archive": {"const": "dandi"}}}, "then": {"prop
[... 34 more lines not kept]
```

**Agent**

Two things to pin down before writing: the counting-frame columns of the two spreadsheets of each stack disagree for 805 synapses, and how spine-sharing is encoded.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > a4.py <<'E'
import pandas as pd,numpy as np,re,requests,fsspec
from urllib.parse import quote
from concurrent.futures import ThreadPoolExecutor
pd.set_option("display.width",220,"display.max_rows",500,"display.max_columns",30,"display.max_colwidth",110)
exec(open("a2.py").read().split("print(pd.crosstab")[0]); e=pd.read_pickle("e.pkl")
U="cbe4dcac-3fb5-4499-aeec-94f43ed50483"; B=f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{U}"
o=[x["name"] for x in requests.get(B+"?limit=500").json()["objects"] if x["name"].endswith(".txt")]
def rd(n): return fsspec.open(B+"/"+quote(n)).open().read().decode("latin1")
with ThreadPoolExecutor(8) as ex: T=dict(zip(o,ex.map(rd,o)))
R=[]
for n,t in T.items():
    d=dict(case=n.split("/")[0],stack=n.split("/")[1][-2:],kind=re.search(r"Type: (\w+)",t)[1])
    v=re.findall(r"(\d+) voxel\s+([\d.]+) nm",t); d["tot"],d["inc"]=float(v[0][1])/1e9,float(v[1][1])/1e9; d["vox"]=float(v[0][1])/float(v[0][0])
    for k in "Left Top Right Bottom Front Back".split(): d[k]=float(re.search(k+r" ([\d.]+) nm",t)[1])
    R.append(d)
R=pd.DataFrame(R).sort_values(["kind","case","stack"]); print(R)
j=m.merge(e,on=["case","stack","type","name"],suffixes=("","_e"))
for (c,s),g in j.groupby(["case","stack"]):
    r=R[(R.case==c)&(R.stack==s)&(R.kind=="Orthogonal")].iloc[0]; ext=[g.x.max(),g.y.max(),g.z.max()]
    L=[2048*5,1536*5]; 
    ex1=g[g.cf_e==1]; 
    print(c,s,"morph inc",int(m[(m.case==c)&(m.stack==s)&(m.cf==1)].shape[0]),"esp inc",int(e[(e.case==c)&(e.stack==s)&(e.cf==1)].shape[0]),"both",pd.crosstab(g.cf,g.cf_e).values.tolist(),"esp-inc x",ex1.x.min().round(),ex1.x.max().round(),"y",ex1.y.min().round(),ex1.y.max().round(),"z",ex1.z.min().round(),ex1.z.max().round(),"ext",np.round(ext),"margins",r.Left,r.Top,r.Front)
# near duplicates
for (c,s),g in j.groupby(["case","stack"]):
    P=g[["x","y","z"]].values; D=np.linalg.norm(P[:,None]-P[None],axis=2); a,b=np.where(np.triu(D<120,1))
    for p,q in zip(a,b): print("near",c,s,g.name.iloc[p],g.name.iloc[q],D[p,q].round(1),g.tags.iloc[p],"|",g.tags.iloc[q],g.cf.iloc[p],g.cf.iloc[q],g.area.iloc[p].round(),g.area.iloc[q].round())
g=j[(j.case=="AB1")&(j.stack=="S2")]; print(g[g.name.isin(["Asymmetric 180","Asymmetric 263"])]); g=j[(j.case=="M16")&(j.stack=="S3")]; print(g[g.name.isin(["Asymmetric 232","Asymmetric 313"])])
# sharing
i=m[m.cf==1]; txt=i.tags+";"+i.notes
E={}
par={}
def f(x):
    while par.setdefault(x,x)!=x: x=par[x]
    return x
oneway=0
key=set(zip(i.case,i.stack,i.name))
for c,s,n,t in zip(i.case,i.stack,i.name,txt):
    for ty,k in re.findall(r"con (asim\w+|sim\w+) (\d+)",t):
        o2=(c,s,("Asymmetric " if ty.startswith("asim") else "Symmetric ")+k)
        if o2 not in key: print("missing partner",c,s,n,t); continue
        par[f((c,s,n))]=f(o2)
import collections
gr=collections.defaultdict(list)
for k in list(par): gr[f(k)].append(k)
print(collections.Counter("+".join(sorted(x[2][0] for x in v)) for v in gr.values()))
heads=i[i.target=="head"]; print(len(heads),heads.type.value_counts().to_dict())
E
v/bin/python -I a4.py
```

```
Exit code 1
    case stack        kind          tot         inc    vox    Left     Top   Right  Bottom  Front  Back
0    AB1    S1    Adaptive   429.907399  311.961971  500.0   457.5   662.5    52.5    52.5  850.0  10.0
2    AB1    S2    Adaptive   516.563338  431.943443  500.0   317.5   517.5     7.5     7.5  450.0  30.0
4    AB1    S3    Adaptive   419.289339  323.286054  500.0   592.5   357.5    17.5    12.5  710.0  30.0
6    AB2    S1    Adaptive   479.547766  409.063974  500.0   442.5   447.5    32.5    32.5  250.0  30.0
8    AB2    S2    Adaptive   337.083645  281.587759  500.0    52.5   687.5    37.5    32.5  270.0  30.0
10   AB2    S3    Adaptive   235.838953  172.936681  500.0   772.5   297.5    37.5    37.5  470.0  30.0
12  IF10    S1    Adaptive   466.403599  354.356647  500.0   337.5   602.5    12.5    12.5  830.0  30.0
14  IF10    S2    Adaptive   438.357659  345.983358  500.0   482.5   472.5    12.5    12.5  610.0  30.0
16  IF10    S3    Adaptive   474.331158  368.842355  500.0   747.5   607.5    12.5    12.5  490.0  30.0
18   M16    S1    Adaptive   488.454404  388.503207  500.0   707.5   437.5    17.5    17.5  530.0  30.0
20   M16    S2    Adaptive   455.401508  371.856618  500.0   497.5   462.5    17.5    17.5  450.0  30.0
22   M16    S3    Adaptive   741.469008  630.740471  500.0   442.5   472.5    22.5    12.5  430.0  30.0
24   M17    S1    Adaptive   448.839758  329.036704  500.0   497.5   932.5    32.5    32.5  630.0  30.0
26   M17    S2    Adaptive   359.661534  249.816944  500.0   527.5   992.5    27.5    27.5  670.0  30.0
28   M17    S3    Adaptive   447.624702  342.220556  500.0   507.5   537.5    27.5    22.5  710.0  30.0
1    AB1    S1  Orthogonal   604.117536  251.642160  500.0   432.5  2912.5   332.5  2887.5   10.0  10.0
3    AB1    S2  Orthogonal   716.367561  316.989855  500.0  2042.5  1342.5  1857.5  1317.5  450.0  30.0
5    AB1    S3  Orthogonal   518.637621  275.075400  500.0   927.5  1237.5   942.5  1027.5  710.0  30.0
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/R\.stack==/R["stack"]==/g; s/m\.stack==/m["stack"]==/g; s/e\.stack==/e["stack"]==/g; s/j\.stack==/j["stack"]==/g; s/i\.stack,/i["stack"],/g' a4.py; v/bin/python -I a4.py | tail -n +32
```

```
AB1 S1 morph inc 118 esp inc 91 both [[35, 23], [50, 68]] esp-inc x 438.0 10067.0 y 2674.0 7542.0 z 50.0 5121.0 ext [10481. 10400.  5387.] margins 432.5 2912.5 10.0
AB1 S2 morph inc 188 esp inc 153 both [[58, 4], [37, 149]] esp-inc x 1877.0 10043.0 y 1166.0 7557.0 z 334.0 6378.0 ext [11837.  8649.  6542.] margins 2042.5 1342.5 450.0
AB1 S3 morph inc 123 esp inc 106 both [[47, 1], [15, 103]] esp-inc x 907.0 9938.0 y 1139.0 7488.0 z 539.0 5075.0 ext [10488.  8385.  5308.] margins 927.5 1237.5 710.0
AB2 S1 morph inc 236 esp inc 119 both [[56, 1], [115, 116]] esp-inc x 2385.0 10072.0 y 2570.0 7525.0 z 223.0 5960.0 ext [12142. 10145.  6020.] margins 2527.5 2672.5 250.0
AB2 S2 morph inc 138 esp inc 113 both [[35, 1], [25, 112]] esp-inc x 1557.0 10125.0 y 855.0 7471.0 z 120.0 3989.0 ext [11640.  8283.  4210.] margins 1657.5 877.5 250.0
AB2 S3 morph inc 78 esp inc 57 both [[35, 3], [24, 54]] esp-inc x 2284.0 10020.0 y 1242.0 7566.0 z 233.0 2792.0 ext [12166.  8728.  2954.] margins 2412.5 1322.5 310.0
IF10 S1 morph inc 139 esp inc 142 both [[58, 17], [13, 125]] esp-inc x 961.0 9867.0 y 747.0 7394.0 z 312.0 5805.0 ext [10585.  8160.  5917.] margins 1062.5 1097.5 510.0
IF10 S2 morph inc 148 esp inc 128 both [[30, 2], [19, 124]] esp-inc x 570.0 10015.0 y 826.0 7440.0 z 427.0 5449.0 ext [10619.  8148.  5549.] margins 832.5 897.5 610.0
IF10 S3 morph inc 154 esp inc 123 both [[32, 3], [33, 120]] esp-inc x 1206.0 10094.0 y 1470.0 7538.0 z 431.0 5760.0 ext [11025.  8478.  5964.] margins 1197.5 1647.5 490.0
M16 S1 morph inc 212 esp inc 127 both [[64, 0], [80, 127]] esp-inc x 1711.0 10016.0 y 2693.0 7593.0 z 445.0 5942.0 ext [11123.  9969.  6162.] margins 1827.5 2782.5 530.0
M16 S2 morph inc 128 esp inc 100 both [[33, 1], [29, 99]] esp-inc x 1198.0 9964.0 y 1233.0 7462.0 z 358.0 5575.0 ext [10612.  8467.  5780.] margins 1272.5 1297.5 450.0
M16 S3 morph inc 279 esp inc 134 both [[19, 2], [142, 132]] esp-inc x 3574.0 9957.0 y 1597.0 7484.0 z 389.0 9290.0 ext [13471.  9134.  9381.] margi
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
q(){ curl -s -m 40 -G "https://api.datacite.org/dois" --data-urlencode "query=$1" --data-urlencode "page[size]=40" | python3 -c "
import json,sys
d=json.load(sys.stdin); print('##',sys.argv[1],d['meta']['total'])
for r in d['data']:
    a=r['attributes']; print('  ',r['id'],a['types'].get('resourceTypeGeneral'),a['titles'][0]['title'][:130])" "$1"; }
q 'titles.title:(transentorhinal) AND types.resourceTypeGeneral:Dataset' & q 'creators.name:(DeFelipe) AND (Alzheimer) AND types.resourceTypeGeneral:Dataset' & q 'prefix:10.25493 AND creators.name:(DeFelipe OR "Alonso-Nanclares")' & q 'relatedIdentifiers.relatedIdentifier:"10.1523/eneuro.0140-19.2019"' & q 'relatedIdentifiers.relatedIdentifier:"10.1186/s40478-018-0520-6"' & wait
cd ~/work/encore-registry/encore-registry; python3 -c "
import yaml;d=yaml.safe_load(open('claims/dominguez-alvaro-2019.yaml'));print(len(d['claims']),[c['id'] for c in d['claims']])"; python3 -c "import json;print(json.dumps(json.load(open('schemas/entry.schema.json')))[:3500])"; grep -n "ebrains" tools/*.py | head -20
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

Result: the fetched text is not kept.

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/9896c45d336465a0cb3d9b4230874d7d/dataviz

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
grep -n -i -E "#[0-9a-f]{6}" /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | head -40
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
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/dominguez-alvaro-2019; cd entries/dominguez-alvaro-2019
cat > tec_synapses.py <<'E'
"""Loading and measures for the synapse tables of EBRAINS dataset 10.25493/QDQJ-V0Z, version v1.

Dominguez-Alvaro et al. (2019), eNeuro, doi:10.1523/eneuro.0140-19.2019. The dataset holds, for five
control cases (AB1, AB2, IF10, M16, M17) and three FIB/SEM stacks per case, two spreadsheets exported
from EspINA, two text files describing counting frames, and the EspINA session (.seg). The files are
streamed into memory through the EBRAINS data proxy; nothing is written to disk.

Where the choices come from:

- Synapses counted: those the adaptive counting frame includes (the "Inc. ... CF" column of the
  "Morfologia y Post" sheets). Claims file, opening comment, from Methods, Synaptic 3D analysis, last
  paragraph ("All objects within the CF are counted, as are those intersecting any of the acceptance
  planes").
- Shape and target: the Spanish free-text tags. The descriptor does not define them. They are read by
  plain translation: macular, perforada (perforated), herradura (horseshoe), fragmentada (fragmented);
  head, neck, shaft (aspiny shaft), shaft espinoso (spiny shaft), unknown. The notebook checks the reading against
  the counts of Extended Data Tables 2-1 and 4-1.
- A synapse with no shape tag is left out of the shape counts, and one with no target tag, or tagged
  unknown, out of the target counts (Methods: truncated elements "were labeled as 'unknown'").
- ASSUMPTION. One symmetric synapse (M16, stack 3, Symmetric 35) is tagged both "neck" and "shaft
  espinoso". It is counted on a spiny shaft, because Extended Data Table 2-1 gives M16 no symmetric
  synapse on a neck and 18 on spiny shafts, which is the count reached only this way.
  `both_as="neck"` gives the other reading.
- Shrinkage: area / 0.933 and perimeter / sqrt(0.933) (claims file; Methods, Tissue preparation).
- Curvature is the column "SAS Area Ratio" (the paper's "curvature (ratio)", taken from EspINA).
- Chi-square: 2 x 4 without correction, 2 x 2 with Yates' correction (claims file, opening comment).
- Dunn's test: mean-rank differences with the tie correction, Bonferroni over all pairs. The paper does
  not name it; the claims file gives it as one of two readings.
"""
import io
import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from urllib.parse import quote

import fsspec
import numpy as np
import pandas as pd
import xlrd
from scipy import stats

DATASET_ID = "ebrains:qdqj-v0z"
DATASET_VERSION = "v1"
KG_ID = "cbe4dcac-3fb5-4499-aeec-94f43ed50483"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
AREA_SHRINKAGE = 0.933
SHAPES = ["macular", "perforated", "horseshoe", "fragmented"]
TARGETS = ["head", "neck", "aspiny", "spiny"]
CASES = ["AB1", "AB2", "IF10", "M16", "M17"]
MEASURES = ["area", "perimeter", "curvature"]


def read(name):
    with fsspec.open(f"{BASE}/{quote(name)}") as f:
        return f.read()


def list_files():
    with fsspec.open(f"{BASE}?limit=500") as f:
        return [o for o in json.loads(f.read())["objects"] if o["bytes"]]


def shape_of(tags):
    for word, shape in (("macular", "macular"), ("perforada", "perforated"), ("herradura", "horseshoe"),
                        ("fragment", "fragmented")):
        if word in tags:
            return shape
    return "none"


def target_of(tags, both_as="spiny"):
    t = [x.strip() for x in re.split("[;,]", tags)]
    if "neck" in t and "shaft espinoso" in t:
        return both_as
    for word, target in (("head", "head"), ("neck", "neck"), ("shaft espinoso", "spiny"), ("shaft", "aspiny"),
                         ("shaft terminal", "aspiny"), ("unknown", "unknown")):
        if word in t:
            return target
    return "none"


def _rows(name, raw):
    case, folder = name.split("/")[:2]
    out = []
    for sheet in xlrd.open_workbook(file_contents=raw).sheets():
        if not sheet.name.startswith("Synapse>"):
            continue
        head = sheet.row_values(0)
        for i in range(1, sheet.nrows):
            r = dict(zip(head, sheet.row_values(i)))
            # one sheet has two frame columns, each "Unavailable" for the synapses of the other
            frame = [v for k, v in r.items() if k.startswith("Inc.") and isinstance(v, float)]
            row = {"case": case, "stack": folder[-2:], "type": "AS" if "Asym" in sheet.name else "SS",
                   "name": r["Name"], "included": max(frame) == 1}
            if "Tags" in r:
                num = lambda k: next((v if isinstance(v, float) else np.nan for v in (r.get("SAS " + k), r.get(k))
                                      if v is not None), np.nan)
                row |= {"raw_area": num("Area"), "raw_perimeter": num("Perimeter"), "curvature": num("Area Ratio"),
                        "tags": r["Tags"], "notes": r.get("Notes", "")}
            else:
                row |= {k: r["Centroid " + k.upper()] for k in "xyz"}
            out.append(row)
    return out


def load():
    """Two tables, one row per synapse: morphology and target (with sizes), and centroids."""
    names = [o["name"] for o in list_files() if o["name"].endswith(".xls")]
    with ThreadPoolExecutor(6) as pool:
        raw = list(pool.map(read, names))
    morph, space = [], []
    for n, b in zip(names, raw):
        (morph if "Morfologia" in n else space).extend(_rows(n, b))
    m = pd.DataFrame(morph)
    m["shape_"] = m.tags.map(shape_of)
    m["target"] = m.tags.map(target_of)
    m["target_neck"] = m.tags.map(lambda t: target_of(t, both_as="neck"))
    m["area"] = m.raw_area / AREA_SHRINKAGE
    m["perimeter"] = m.raw_perimeter / np.sqrt(AREA_SHRINKAGE)
    return m, pd.DataFrame(space)


def load_frames():
    rows = []
    for o in list_files():
        if o["name"].endswith(".txt"):
            t = read(o["name"]).decode("latin1")
            vol = re.findall(r"(\d+) voxel\s+([\d.]+) nm", t)
            case, folder = o["name"].split("/")[:2]
            rows.append({"case": case, "stack": folder[-2:], "kind": re.search(r"Type: (\w+)", t)[1],
                         "id": re.search(r"CF id : (.*)", t)[1].strip(),
                         "voxel_nm3": float(vol[0][1]) / float(vol[0][0]), "total_um3": float(vol[0][1]) / 1e9,
                         "included_um3": float(vol[1][1]) / 1e9,
                         **{k: float(re.search(k + r" ([\d.]+) nm", t)[1]) for k in ("Left", "Top", "Front")}})
    return pd.DataFrame(rows).sort_values(["kind", "case", "stack"]).reset_index(drop=True)


def compare(rows):
    """Print measured against the paper's value and the claim's tolerance; return the measured values."""
    t = pd.DataFrame(rows, columns=["quantity", "measured", "paper", "tolerance"])
    t["within"] = (t.measured - t.paper).abs() <= t.tolerance + 1e-12
    print(t.to_string(index=False, float_format=lambda v: f"{v:.4g}" if abs(v) < 1000 else f"{v:.0f}"))
    print(f"within tolerance: {int(t.within.sum())} of {len(t)}")
    print("measured:", [round(float(v), 4) for v in t.measured])
    return t


def chi2(table, yates):
    r = stats.chi2_contingency(np.asarray(table), correction=yates)
    return r.statistic, r.dof, r.pvalue


def two_by_two(rows_a, rows_b, label=""):
    """[in category, not in category] for two groups: Yates (main) and uncorrected (variant), odds ratio."""
    table = np.array([rows_a, rows_b])
    y, u = chi2(table, True), chi2(table, False)
    expected = stats.contingency.expected_freq(table)
    odds = table[0, 0] * table[1, 1] / (table[0, 1] * table[1, 0])
    print(f"{label}: table {table.tolist()}, expected {expected.round(1).tolist()}\n"
          f"   Yates chi2 = {y[0]:.2f}, p = {y[2]:.2g}; uncorrected chi2 = {u[0]:.2f}, p = {u[2]:.2g}; "
          f"odds ratio {odds:.2f}")
    return y[2], table, expected


def kruskal(groups):
    r = stats.kruskal(*groups)
    return r.statistic, r.pvalue


def dunn(groups):
    """Dunn's test on a dict of samples: {(a, b): (z, p unadjusted, p Bonferroni)}."""
    names, values = list(groups), np.concatenate(list(groups.values()))
    ranks, n = stats.rankdata(values), len(values)
    ends = np.cumsum([len(g) for g in groups.values()])
    mean = {k: r.mean() for k, r in zip(names, np.split(ranks, ends[:-1]))}
    _, c = np.unique(values, return_counts=True)
    var = n * (n + 1) / 12 - (c**3 - c).sum() / (12 * (n - 1))
    pairs, out = list(combinations(names, 2)), {}
    for a, b in pairs:
        z = (mean[a] - mean[b]) / np.sqrt(var * (1 / len(groups[a]) + 1 / len(groups[b])))
        p = 2 * stats.norm.sf(abs(z))
        out[a, b] = (z, p, min(1, p * len(pairs)))
    return out


def shared_heads(m, use_notes=True):
    """Groups of synapses annotated as sharing a spine ("comparte espina con asimetrica 181")."""
    parent = {}

    def find(x):
        while parent.setdefault(x, x) != x:
            x = parent[x]
        return x

    known = set(zip(m.case, m["stack"], m.name))
    lost = []
    for case, stack, name, tags, notes in zip(m.case, m["stack"], m["name"], m.tags, m.notes):
        for kind, number in re.findall(r"con (a?sim)\w+ (\d+)", tags + ";" + (notes if use_notes else "")):
            other = (case, stack, ("Asymmetric " if kind == "asim" else "Symmetric ") + number)
            (parent.__setitem__(find((case, stack, name)), find(other)) if other in known
             else lost.append((case, stack, name, other[2])))
    groups = {}
    for k in list(parent):
        groups.setdefault(find(k), []).append(k)
    return list(groups.values()), lost


def seg_tags(name):
    """Tags of each segmentation in an EspINA session file (a zip of XML and binary parts)."""
    import zipfile
    out = {}
    with zipfile.ZipFile(io.BytesIO(read(name))) as z:
        for part in z.namelist():
            if part.startswith("Extensions/") and part.endswith(".xml"):
                x = z.read(part).decode("utf8", "replace")
                seg = re.search(r'<Segmentation Name="([^"]+)"', x)
                if seg:
                    t = re.search(r'Type="SegmentationTags"[^>]*>(.*?)</Extension>', x, re.S)
                    out[seg[1]] = re.sub(r"<[^>]+>", "", t[1]).strip() if t else ""
    return out
E
sed -i 's/m\["stack"\], m\.name))/m["stack"], m["name"]))/' tec_synapses.py
printf 'aiohttp\nfsspec\nmatplotlib\nnumpy\npandas\nrequests\nscipy\nxlrd\n' > requirements.in
$TMPDIR/w/v/bin/python - <<'E'
import tec_synapses as t
m,s=t.load(); i=m[m.included]
print(len(m),len(s),i.groupby("type").shape_.value_counts().unstack())
for n in (True,False): g,l=t.shared_heads(i,n); print(len(g),l)
x=t.seg_tags("AB2/AB2 TEC L2 S3/AB2 TEC L2-serie3 alineada-GB2-segmented-CF.seg")
q=m[(m.case=="AB2")&(m["stack"]=="S3")]; print(len(x),list(x.items())[40:46])
import collections; print(collections.Counter((x.get(n)==tg) for n,tg in zip(q.name,q.tags)), [(n,tg,x.get(n)) for n,tg in zip(q["name"],q.tags) if x.get(n)!=tg][:5])
E
```

```
3477 3440 shape_  fragmented  horseshoe  macular  none  perforated
type                                                    
AS            16.0       99.0   2144.0  12.0       302.0
SS             NaN       15.0    106.0   NaN         6.0
27 []
23 []
116 [('Asymmetric 42', 'AAAACgAAAAAeAG0AYQBjAHUAbABhAHIAOwB1AG4AawBuAG8AdwBu\n        macular;unknown'), ('Asymmetric 43', 'AAAACgAAAAAeAG0AYQBjAHUAbABhAHIAOwB1AG4AawBuAG8AdwBu\n        macular;unknown'), ('Asymmetric 44', 'AAAACgAAAAAYAGgAZQBhAGQAOwBtAGEAYwB1AGwAYQBy\n        head;macular'), ('Asymmetric 45', 'AAAACgAAAAAaAG0AYQBjAHUAbABhAHIAOwBzAGgAYQBmAHQ=\n        macular;shaft'), ('Asymmetric 46', 'AAAACgAAAAAeAG0AYQBjAHUAbABhAHIAOwB1AG4AawBuAG8AdwBu\n        macular;unknown'), ('Asymmetric 47', 'AAAACgAAAAAaAG0AYQBjAHUAbABhAHIAOwBzAGgAYQBmAHQ=\n        macular;shaft')]
Counter({False: 116}) [('Asymmetric 1', '', 'AAAAAgAAAAAA'), ('Asymmetric 2', '', 'AAAAAgAAAAAA'), ('Asymmetric 3', '', 'AAAAAgAAAAAA'), ('Asymmetric 4', '', 'AAAAAgAAAAAA'), ('Asymmetric 5', '', 'AAAAAgAAAAAA')]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/dominguez-alvaro-2019
python3 - <<'E'
p='tec_synapses.py'; s=open(p).read()
s=s.replace('''out[seg[1]] = re.sub(r"<[^>]+>", "", t[1]).strip() if t else ""''','''# an encoded value, then the tags as text
                    text = re.sub(r"<[^>]+>", "", t[1]).split(maxsplit=1) if t else []
                    out[seg[1]] = text[1].strip() if len(text) > 1 else ""''')
open(p,'w').write(s)
E
cat > $TMPDIR/w/code.py <<'E'
# ordered (kind, tag, key, source)
C=[]
def code(key,src,*tags): C.append(("code",list(tags),key,src.strip("\n")))
def md(key): C.append(("md",[],key,""))
md("header")
code("load",'''
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import tec_synapses as tec

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)

files = tec.list_files()
m, space = tec.load()      # m: shape, target and size of each synapse; space: centroids
frames = tec.load_frames()
s = m[m.included]          # the synapses the paper counts
AS, SS = s[s.type == "AS"], s[s.type == "SS"]
print(f"{tec.DATASET_ID}/{tec.DATASET_VERSION}: {len(files)} files; {len(m)} segmented synapses, {len(s)} in the counting frames")
''')
md("check")
code("sanity1",'''
print("Files by type:", pd.Series([f["name"].rsplit(".", 1)[-1] for f in files]).value_counts().to_dict())
print("Cases:", sorted(m.case.unique()), "; stacks per case:", m.groupby("case")["stack"].nunique().to_dict())
print("\\nSegmented and included synapses per stack:")
print(m.groupby(["case", "stack", "type"]).included.agg(["size", "sum"]).unstack().to_string())
print("\\nIncluded synapses by shape (none: no shape tag):")
print(pd.crosstab([s.type, s.case], s.shape_, margins=True).to_string())
print("\\nIncluded synapses by target (none: no target tag):")
print(pd.crosstab([s.type, s.case], s.target, margins=True).to_string())
print("\\nShare of included synapses whose target is unknown, by case:")
print((s.target == "unknown").groupby(s.case).mean().round(3).to_dict())
''',"sanity")
md("check1")
code("sanity2",'''
print("Raw ranges of the included synapses (nm2, nm, ratio):")
print(s[["raw_area", "raw_perimeter", "curvature"]].describe().round(3).to_string())
print("Synapses without SAS values:", s.raw_area.isna().sum())
iso = 4 * np.pi * s.raw_area / s.raw_perimeter**2
print(f"4 pi area / perimeter^2: median {iso.median():.2f}, max {iso.max():.2f} (a flat disc gives 1, so nm2 and nm fit together)")
print("Voxel volume in the frame files (5 x 5 x 20 nm = 500 nm3):", frames.voxel_nm3.unique())
a = s[(s.type == "AS") & (s.shape_ == "macular")]
print(f"Macular AS mean area: {a.raw_area.mean():.0f} as stored, {a.area.mean():.0f} divided by 0.933; Table 5: 88272")
print("Two synapses with the same area and perimeter:", int(m[m.raw_area.notna()].duplicated(["raw_area", "raw_perimeter"]).sum()))
print("Two synapses with the same centroid:", int(space.duplicated(["x", "y", "z"]).sum()))
seg = tec.seg_tags("AB2/AB2 TEC L2 S3/AB2 TEC L2-serie3 alineada-GB2-segmented-CF.seg")
q = m[(m.case == "AB2") & (m["stack"] == "S3")]
print("AB2 stack 3, tags in the EspINA session equal to those in the spreadsheet:",
      sum(seg.get(n) == t for n, t in zip(q["name"], q.tags)), "of", len(q))
''',"sanity")
md("check2")
code("f_frame",'''
both = m.merge(space, on=["case", "stack", "type", "name"], suffixes=("", "_space"))
print("Synapses in both spreadsheets of a stack:", len(both))
print("Included according to 'Morfologia y Post' (rows) and 'Espacial' (columns):")
print(pd.crosstab(both.included, both.included_space).to_string())
print("The two disagree for", int((both.included != both.included_space).sum()), "synapses")
print("Included in all:", int(m.included.sum()), "in 'Morfologia y Post',", int(space.included.sum()), "in 'Espacial'")
edge = both[both.included_space].groupby(["case", "stack"])[["x", "y"]].min().round(0)
for kind in ("Adaptive", "Orthogonal"):
    f = frames[frames.kind == kind].set_index(["case", "stack"])[["Left", "Top"]]
    edge[[f"{kind} left", f"{kind} top"]] = f
print("\\nSmallest centroid x and y (nm) of the synapses 'Espacial' includes, against the frames' margins:")
print(edge.to_string())
print("\\nNames of the two frames in the text files:", frames.groupby("kind").id.unique().to_dict())
''',"finding-two-counting-frames")
code("f_tags",'''
t = s.tags.str.split(";").explode().str.strip()
print("Tag values among included synapses (partner numbers removed):")
print(t.str.replace(r"\\d+", "N", regex=True).value_counts().to_string())
''',"finding-tags-undefined")
code("f_annot",'''
cols = ["case", "stack", "name", "type", "tags", "raw_area"]
print("Included, but no shape tag:")
print(s[s.shape_ == "none"][cols].to_string(index=False))
print("\\nIncluded, tagged with both a spine neck and a spiny shaft:")
print(s[s.target != s.target_neck][cols].to_string(index=False))
print("\\nIncluded, annotated as the same synapse as another:")
print(s[(s.case == "M16") & (s["stack"] == "S3") & s["name"].isin(["Asymmetric 232", "Asymmetric 313"])][cols].to_string(index=False))
print("\\nIncluded, no SAS measured:")
print(s[s.raw_area.isna()][cols].to_string(index=False))
print("\\nTagged with a shape but outside the frame:", int((~m.included & (m.shape_ != "none")).sum()))
''',"finding-annotation-gaps")
code("f_diff",'''
paper_shape = {"AB1": [318, 56, 26, 1, 21, 0, 4, 0], "AB2": [383, 32, 17, 1, 13, 0, 3, 0], "IF10": [348, 55, 10, 0, 22, 0, 4, 0],
               "M16": [524, 46, 18, 2, 24, 2, 2, 0], "M17": [572, 113, 27, 12, 26, 3, 3, 0]}      # Extended Data Table 4-1
paper_target = {"AB1": [153, 2, 56, 41, 3, 0, 8, 11], "AB2": [91, 1, 44, 35, 0, 1, 10, 5], "IF10": [150, 2, 70, 86, 1, 0, 11, 13],
                "M16": [238, 2, 70, 96, 2, 0, 4, 18], "M17": [193, 0, 38, 28, 2, 0, 10, 13]}      # Extended Data Table 2-1
for title, col, names, paper in (("shape", "shape_", tec.SHAPES, paper_shape), ("target", "target", tec.TARGETS, paper_target)):
    got = {c: [int(((s.case == c) & (s.type == t) & (s[col] == n)).sum()) for t in ("AS", "SS") for n in names] for c in tec.CASES}
    d = pd.DataFrame(got).T - pd.DataFrame(paper).T
    d.columns = [f"{t} {n}" for t in ("AS", "SS") for n in names]
    print(f"Counts by {title}, dataset minus paper:")
    print(d.to_string(), f"\\n   cells that differ: {int((d != 0).sum().sum())} of {d.size}\\n")
''',"finding-counts-differ")
md("check3")

def claim(cid,src): 
    md("q:"+cid); code("c:"+cid,src,"claim:"+cid); md("r:"+cid)
code("defs",'''
def share(d, col, value, base=None):
    """Percentage of the rows of d whose col is one of the values, over the rows with any of base."""
    values = [value] if isinstance(value, str) else value
    d = d[d[col].isin(base)] if base is not None else d
    return 100 * d[col].isin(values).mean()

SHAFTS, SPINES = ["aspiny", "spiny"], ["head", "neck"]
known = s[s.target.isin(tec.TARGETS)]
known_neck = s[s.target_neck.isin(tec.TARGETS)]

def by_case(d, col, names):
    t = pd.crosstab(d.case, d[col]).reindex(columns=names, fill_value=0)
    print("By case (counts, then %):")
    print(pd.concat([t, (100 * t.div(t.sum(axis=1), axis=0)).round(1)], axis=1, keys=["n", "%"]).to_string())
''')
claim("table2-control-as-targets",'''
a = known[known.type == "AS"]
tec.compare([("AS on spine heads, %", share(a, "target", "head"), 59.1, 5.91), ("AS on spine necks, %", share(a, "target", "neck"), 0.5, 0.05),
             ("AS on shafts, %", share(a, "target", SHAFTS), 40.4, 4.04), ("AS on aspiny shafts, %", share(a, "target", "aspiny"), 19.9, 1.99),
             ("AS on spiny shafts, %", share(a, "target", "spiny"), 20.5, 2.05), ("AS with a target", len(a), 1396, 139.6)])
by_case(a, "target", tec.TARGETS)
print("AS left out: unknown target", int((AS.target == "unknown").sum()), ", no target tag", int((AS.target == "none").sum()))
''')
claim("table2-control-ss-targets",'''
for label, d, col in (("Adopted: Symmetric 35 of M16 stack 3 on a spiny shaft", known, "target"), ("Variant: the same synapse on a spine neck", known_neck, "target_neck")):
    b = d[d.type == "SS"]
    print(label)
    tec.compare([("SS on shafts, %", share(b, col, SHAFTS), 92, 9.2), ("SS on spiny shafts, %", share(b, col, "spiny"), 53.6, 5.36),
                 ("SS on aspiny shafts, %", share(b, col, "aspiny"), 38.4, 3.84), ("SS on spine heads, %", share(b, col, "head"), 7.1, 0.71),
                 ("SS on spine necks, %", share(b, col, "neck"), 0.9, 0.09), ("SS with a target", len(b), 112, 11.2)])
    print()
by_case(known[known.type == "SS"], "target", tec.TARGETS)
print("SS left out: unknown target", int((SS.target == "unknown").sum()), ", no target tag", int((SS.target == "none").sum()))
''')
claim("table2-1-control-cases",'''
a = known[known.type == "AS"]
paper = {"AB1": 60.7, "AB2": 53.2, "IF10": 48.7, "M16": 58.6, "M17": 74.5}
tec.compare([(f"{c} AS on spine heads, %", share(a[a.case == c], "target", "head"), v, round(v / 10, 2)) for c, v in paper.items()])
by_case(a, "target", tec.TARGETS)
t = pd.crosstab(a.case, a.target)
print("Largest AS target per case:", t.idxmax(axis=1).to_dict())
b = known[known.type == "SS"]
print("SS on shafts per case, %:", {c: round(share(b[b.case == c], "target", SHAFTS), 1) for c in tec.CASES})
''')
claim("table2-2-control-type-target-association",'''
for label, d, col in (("Adopted", known, "target"), ("Variant, Symmetric 35 on a neck", known_neck, "target_neck")):
    t = pd.crosstab(d.type, d[col])[tec.TARGETS]
    x, dof, p = tec.chi2(t, False)
    print(f"{label}: Pearson chi2 = {x:.2f}, df = {dof}, p = {p:.2g}, Cramer's V = {np.sqrt(x / t.values.sum()):.3f}")
    print(t.to_string())
tec.compare([("Pearson chi-square", tec.chi2(pd.crosstab(known.type, known.target)[tec.TARGETS], False)[0], 117.06, 11.706)])
print("By case:", {c: tuple(float(f"{v:.3g}") for v in tec.chi2(pd.crosstab(g.type, g.target), False)[::2]) for c, g in known.groupby("case")}, "(chi2, p)")
''')
claim("control-as-prefer-spine-heads",'''
def preference(d, target):
    """Synapse type by one target against all others, AS row first."""
    n = lambda t, inside: int(((d.type == t) & (d.target.isin([target]) == inside)).sum())
    return [n("AS", True), n("AS", False)], [n("SS", True), n("SS", False)]

p, table, expected = tec.two_by_two(*preference(known, "head"), "AS and SS by spine head")
h = known[known.target == "head"]
tec.compare([("AS share on spine heads, %", 100 * (h.type == "AS").mean(), 99.0, 9.9), ("SS share on spine heads, %", 100 * (h.type == "SS").mean(), 1.0, 0.1)])
for c, g in known.groupby("case"):
    tec.two_by_two(*preference(g, "head"), c)
''')
claim("control-ss-prefer-shafts",'''
rows = []
for target, a_, s_ in (("aspiny", 86.6, 13.4), ("spiny", 82.7, 17.3)):
    tec.two_by_two(*preference(known, target), f"AS and SS by {target} shaft")
    d = known[known.target == target]
    rows += [(f"AS share on {target} shafts, %", 100 * (d.type == "AS").mean(), a_, round(a_ / 10, 2)),
             (f"SS share on {target} shafts, %", 100 * (d.type == "SS").mean(), s_, round(s_ / 10, 2))]
tec.compare(rows)
print("SS share per case, %:", {t: {c: round(100 * (g[g.target == t].type == "SS").mean(), 1) for c, g in known.groupby("case")} for t in SHAFTS})
''')
claim("fig4-control-type-by-target",'''
def of_all(d, col, kind, values):
    return 100 * ((d.type == kind) & d[col].isin(values)).mean()

for label, d, col in (("Adopted", known, "target"), ("Variant, Symmetric 35 on a neck", known_neck, "target_neck")):
    print(label, "- synapses with a target:", len(d))
    tec.compare([("AS on heads", of_all(d, col, "AS", ["head"]), 54.7, 5.47), ("AS on shafts", of_all(d, col, "AS", SHAFTS), 37.4, 3.74),
                 ("SS on shafts", of_all(d, col, "SS", SHAFTS), 6.8, 0.68), ("SS on heads", of_all(d, col, "SS", ["head"]), 0.5, 0.05),
                 ("AS on necks", of_all(d, col, "AS", ["neck"]), 0.5, 0.05), ("SS on necks", of_all(d, col, "SS", ["neck"]), 0.1, 0.05),
                 ("on spines", 100 * d[col].isin(SPINES).mean(), 56, 5.6), ("on shafts", 100 * d[col].isin(SHAFTS).mean(), 44, 4.4)])
by_case(known.assign(k=known.type + " " + known.target.replace({"aspiny": "shaft", "spiny": "shaft"})), "k",
        ["AS head", "AS shaft", "SS shaft", "SS head", "AS neck", "SS neck"])
''')
claim("fig5-control-single-multiple",'''
def multiplicity(use_notes, double=False):
    groups, lost = tec.shared_heads(s, use_notes)
    if double:      # variant: "dos cabezas (N)", two heads of one spine, counted as one shared head
        d = s[s.tags.str.contains("dos cabezas")]
        groups = groups + [[k] for k in range(len(d) // 2)]
    kinds = pd.Series(["+".join(sorted(k[2][0] for k in g)) if len(g) > 1 else "A+A" for g in groups]).value_counts().to_dict()
    aa, asym, aaa = kinds.get("A+A", 0), kinds.get("A+S", 0), kinds.get("A+A+A", 0)
    members = {k for g in groups for k in g if isinstance(k, tuple)}
    heads = {(c, k, n) for c, k, n, t in zip(s.case, s["stack"], s["name"], s.target) if t == "head"} | members
    n, multi = len(heads), 2 * aa + 2 * asym + 3 * aaa
    n_heads = n - multi + aa + asym + aaa
    return dict(synapses=n, AA=aa, AS=asym, AAA=aaa, multi=multi, n_heads=n_heads, lost=len(lost))

r = multiplicity(True)
print("Annotated groups (tags and notes):", r)
tec.compare([("single, % of synapses", 100 * (1 - r["multi"] / r["synapses"]), 94.5, 9.45), ("multiple", 100 * r["multi"] / r["synapses"], 5.5, 0.55),
             ("two AS", 200 * r["AA"] / r["synapses"], 3.6, 0.36), ("one AS and one SS", 200 * r["AS"] / r["synapses"], 1.9, 0.19)])
print("Three AS on one head, % of synapses:", round(300 * r["AAA"] / r["synapses"], 2))
print("The paper's percentages correspond to 787, 30 and 16 of 833 synapses (claims file).")
for label, v in (("tags only, without the Notes column", multiplicity(False)), ("the four pairs tagged 'dos cabezas' counted as shared", multiplicity(True, True))):
    print(f"Variant, {label}: {v}; multiple {100 * v['multi'] / v['synapses']:.2f}, two AS {200 * v['AA'] / v['synapses']:.2f}, AS+SS {200 * v['AS'] / v['synapses']:.2f}")
h = r["n_heads"]
print(f"Variant, % of the {h} heads: multiple {100 * (r['AA'] + r['AS'] + r['AAA']) / h:.2f}, two AS {100 * r['AA'] / h:.2f}, AS+SS {100 * r['AS'] / h:.2f}")
print("Pairs with an AS+SS or AS+AS partner, by case:", pd.Series([g[0][0] for g in tec.shared_heads(s)[0]]).value_counts().to_dict())
''')
claim("fig6-control-curvature-by-target",'''
at = known[(known.type == "AS") & known.area.notna()].copy()
at["place"] = at.target.replace({"aspiny": "shaft", "spiny": "shaft"})
g = {k: at[at.place == k].curvature.values for k in ("head", "neck", "shaft")}
tec.compare([("mean curvature, heads", g["head"].mean(), 0.05, 0.005), ("mean curvature, shafts", g["shaft"].mean(), 0.04, 0.005)])
print("n:", {k: len(v) for k, v in g.items()}, "medians:", {k: round(float(np.median(v)), 4) for k, v in g.items()})
print("(a) KW over heads, necks, shafts: H = %.1f, p = %.2g" % tec.kruskal(list(g.values())))
z, p, padj = tec.dunn(g)["head", "shaft"]
print(f"    Dunn, heads against shafts: z = {z:.2f}, p = {p:.2g}, Bonferroni p = {padj:.2g}")
print("(b) KW on heads and shafts: H = %.1f, p = %.2g" % tec.kruskal([g["head"], g["shaft"]]))
u = stats.mannwhitneyu(g["head"], g["shaft"]).statistic / (len(g["head"]) * len(g["shaft"]))
print(f"Probability that a head synapse is more curved than a shaft synapse: {u:.3f} (0.5 is no difference)")
c = at.pivot_table(index="case", columns="place", values="curvature").round(4)
c["KW p, head/shaft"] = [tec.kruskal([d[d.place == k].curvature for k in ("head", "shaft")])[1] for _, d in at.groupby("case")]
print("Mean by case:\\n" + c.to_string(float_format="%.3g"))
''')
TBL='''
def size_table(d, col, groups, paper):
    """Mean area, perimeter and curvature per type and group against the paper's (value, tolerance)."""
    rows = []
    for (kind, name), values in paper.items():
        x = d[(d.type == kind) & d[col].isin(groups[name])]
        for k, (v, tol) in zip(tec.MEASURES, values):
            rows.append((f"{kind} {name} {k} (n={x[k].notna().sum()})", x[k].mean(), v, tol))
    return tec.compare(rows)
'''
code("sizefn",TBL)
claim("table3-control-sas-by-target",'''
groups = {"head": ["head"], "neck": ["neck"], "shaft": SHAFTS}
paper3 = {("AS", "head"): [(145013, 4103), (1877, 38), (0.05, 0.005)], ("SS", "head"): [(81295, 12011), (1380, 138), (0.05, 0.01)],
          ("AS", "neck"): [(82219, 23461), (1413, 255), (0.04, 0.005)], ("SS", "neck"): [(19199, 1919.9), (627.7, 62.77), (0.04, 0.005)],
          ("AS", "shaft"): [(115703, 2845), (1613, 24), (0.04, 0.005)], ("SS", "shaft"): [(76129, 4299), (1442, 51), (0.06, 0.005)]}
print("Adopted: Symmetric 35 on a spiny shaft")
size_table(known, "target", groups, paper3)
print("\\nVariant: Symmetric 35 on a spine neck")
size_table(known_neck, "target_neck", groups, paper3)
print("\\nVariant: perimeter not corrected for shrinkage, mean nm:")
print(known.assign(place=known.target.replace({"aspiny": "shaft", "spiny": "shaft"})).groupby(["type", "place"]).raw_perimeter.mean().round(0).to_dict())
print("\\nAS area by case, nm2:")
print(at.pivot_table(index="case", columns="place", values="area").round(0).to_string())
print("Synapses with a target but no SAS:", int(known.area.isna().sum()))
''')
claim("table6-cross-species-pattern",'''
# The other species, as Table 6 of the paper prints them (claims file, criterion): the outside input.
other = pd.DataFrame({"monkey II-III": [54.9, 27.7, 11.4, 6.0], "monkey all": [53.0, 30.0, 11.9, 5.1], "cat II": [71.2, 13.3, 10.8, 4.7],
                      "cat all": [66.4, 17.6, 10.6, 5.3], "rat all": [73.0, 12.9, 9.3, 4.8]}, index=["AS spines", "AS shafts", "SS shafts", "SS spines"])
for label, d, col in (("Adopted", known, "target"), ("Variant, Symmetric 35 on a neck", known_neck, "target_neck")):
    human = [of_all(d, col, "AS", SPINES), of_all(d, col, "AS", SHAFTS), of_all(d, col, "SS", SHAFTS), of_all(d, col, "SS", SPINES)]
    print(label)
    tec.compare(list(zip(other.index, human, [55.2, 37.4, 6.7, 0.61], [5.52, 3.74, 0.67, 0.061])))
    t = other.assign(human=human)
    print("Order kept in every column:", bool((t.diff().dropna() < 0).all().all()), "; human largest for AS on shafts:", t.loc["AS shafts"].idxmax() == "human",
          "; human smallest for SS on spines:", t.loc["SS spines"].idxmin() == "human", "\\n")
print(other.assign(human=human).round(2).to_string())
''')
claim("table4-control-as-shapes",'''
a = AS[AS.shape_ != "none"]
tec.compare([("macular, %", share(a, "shape_", "macular"), 83.8, 8.38), ("perforated, %", share(a, "shape_", "perforated"), 11.8, 1.18),
             ("horseshoe, %", share(a, "shape_", "horseshoe"), 3.8, 0.38), ("fragmented, %", share(a, "shape_", "fragmented"), 0.6, 0.06), ("AS", len(a), 2561, 256.1)])
by_case(a, "shape_", tec.SHAPES)
print("AS in the frames without a shape tag, left out:", int((AS.shape_ == "none").sum()))
''')
claim("table4-control-ss-shapes",'''
b = SS[SS.shape_ != "none"]
tec.compare([("macular, %", share(b, "shape_", "macular"), 83.5, 8.35), ("perforated, %", share(b, "shape_", "perforated"), 3.9, 0.39),
             ("horseshoe, %", share(b, "shape_", "horseshoe"), 12.6, 1.26), ("fragmented, %", share(b, "shape_", "fragmented"), 0.0, 0.05), ("SS", len(b), 127, 12.7)])
by_case(b, "shape_", tec.SHAPES)
print("Table 4-1 gives AB1 21 macular, 0 perforated and 4 horseshoe-shaped SS. The perforated one here:")
print(b[(b.case == "AB1") & (b.shape_ == "perforated")][["case", "stack", "name", "tags"]].to_string(index=False))
''')
claim("table4-1-control-cases",'''
a = AS[AS.shape_ != "none"]
paper = {"AB1": (79.3, 13.9), "AB2": (88.5, 7.4), "IF10": (84.3, 13.3), "M16": (88.8, 7.8), "M17": (79.0, 15.6)}
tec.compare([(f"{c} {k}, %", share(a[a.case == c], "shape_", k), v, round(v / 10, 2)) for c, vs in paper.items() for k, v in zip(("macular", "perforated"), vs)])
by_case(a, "shape_", tec.SHAPES)
print("Second most frequent shape:", {c: g.shape_.value_counts().index[1] for c, g in a.groupby("case")})
''')
claim("fig1c-control-horseshoe-more-in-ss",'''
sh = s[s.shape_ != "none"]
t = pd.crosstab(sh.type, sh.shape_)[tec.SHAPES]
print("Omnibus 2 x 4: chi2 = %.2f, df = %d, p = %.2g" % tec.chi2(t, False))
n = lambda d, k: (int((d.shape_ == k).sum()), int((d.shape_ != k).sum()))
tec.two_by_two(n(sh[sh.type == "AS"], "horseshoe"), n(sh[sh.type == "SS"], "horseshoe"), "AS and SS by horseshoe shape")
h = sh[sh.shape_ == "horseshoe"]
tec.compare([("AS share of horseshoe-shaped, %", 100 * (h.type == "AS").mean(), 86.0, 8.6), ("SS share of horseshoe-shaped, %", 100 * (h.type == "SS").mean(), 14, 1.4)])
print("Horseshoe-shaped, % of AS and of SS:", {c: tuple(round(100 * (g[g.type == k].shape_ == "horseshoe").mean(), 1) for k in ("AS", "SS")) for c, g in list(sh.groupby("case")) + [("all", sh)]})
''')
claim("fig1c-control-type-share-by-shape",'''
q = {k: 100 * (sh[sh.shape_ == k].type == "AS").mean() for k in tec.SHAPES}
tec.compare([("AS of macular, %", q["macular"], 95.3, 9.53), ("SS of macular, %", 100 - q["macular"], 4.7, 0.47), ("AS of perforated, %", q["perforated"], 98.4, 9.84),
             ("SS of perforated, %", 100 - q["perforated"], 1.6, 0.16), ("AS of fragmented, %", q["fragmented"], 100, 0)])
print(pd.crosstab([sh.case, sh.type], sh.shape_)[tec.SHAPES].to_string())
''')
claim("fig8-control-macular-as-smaller",'''
az = AS[(AS.shape_ != "none") & AS.area.notna()]
print("n:", az.shape_.value_counts().to_dict())
for k in tec.MEASURES:
    g = {n: az[az.shape_ == n][k].values for n in tec.SHAPES}
    H, p = tec.kruskal(list(g.values()))
    print(f"\\n{k}: means {({n: float(f'{v.mean():.4g}') for n, v in g.items()})}; KW over four shapes H = {H:.1f}, p = {p:.2g}")
    d = tec.dunn(g)
    for n in tec.SHAPES[1:]:
        z, p1, p2 = d["macular", n]
        u = stats.mannwhitneyu(g[n], g["macular"]).statistic / (len(g[n]) * len(g["macular"]))
        print(f"   macular against {n}: (a) Dunn p = {p1:.2g}, Bonferroni {p2:.2g}; (b) KW on the two p = {tec.kruskal([g['macular'], g[n]])[1]:.2g}; P({n} larger) = {u:.2f}")
print("\\nMeans by case:")
print(az.pivot_table(index="case", columns="shape_", values=tec.MEASURES).round(3).to_string())
''')
code("fig",'''
colors = ["#257de0", "#f47230", "#00b894", "#f2a600"]
fig, axes = plt.subplots(2, 3, figsize=(11, 6), constrained_layout=True)
sets = [("by shape", az, "shape_", tec.SHAPES), ("by target", at, "place", ["head", "neck", "shaft"])]
for row, (title, d, col, names) in zip(axes, sets):
    for ax, k in zip(row, tec.MEASURES):
        top = d[k].quantile(0.995)
        for color, n in zip(colors, names):
            v = np.sort(d[d[col] == n][k])
            ax.step(v, np.arange(1, len(v) + 1) / len(v), where="post", color=color, lw=2, label=f"{n} (n={len(v)})")
        ax.set(xlim=(0, top), ylim=(0, 1), title=f"AS {title}: {k}", xlabel={"area": "nm²", "perimeter": "nm", "curvature": "ratio"}[k])
        ax.grid(color="#e5e5e5", lw=0.6)
        ax.spines[["top", "right"]].set_visible(False)
        print(f"{title}, {k}: {int((d[k] > top).sum())} of {len(d)} values beyond the axis, largest {d[k].max():.4g}")
    row[0].set_ylabel("cumulative share of synapses")
    row[0].legend(frameon=False, loc="lower right")
plt.show()
''')
claim("table5-control-macular-ss-smaller",'''
b = SS[(SS.shape_ != "none") & SS.area.notna()]
t = b.groupby("shape_")[tec.MEASURES].agg(["mean", "sem"])
print(b.shape_.value_counts().to_dict())
print(t.round(3).to_string())
for k in tec.MEASURES:
    x = t[k]["mean"]
    print(f"{k}: macular below perforated by {100 * (1 - x['macular'] / x['perforated']):.0f}%, below horseshoe by {100 * (1 - x['macular'] / x['horseshoe']):.0f}%")
print("Means by case:\\n" + b.pivot_table(index="case", columns="shape_", values=["area", "perimeter"]).round(0).to_string())
''')
claim("table5-control-sas-by-shape",'''
paper5 = {("AS", "macular"): [(88272, 1283), (1352, 11), (0.04, 0.005)], ("AS", "perforated"): [(264960, 6606), (2914, 58), (0.07, 0.005)],
          ("AS", "horseshoe"): [(262251, 13757), (3725, 163), (0.09, 0.007)], ("AS", "fragmented"): [(360245, 34068), (3735, 435), (0.14, 0.025)],
          ("SS", "macular"): [(70960, 3764), (1306, 40), (0.05, 0.005)], ("SS", "perforated"): [(108320, 22066), (2080, 279), (0.07, 0.016)],
          ("SS", "horseshoe"): [(88466, 13204), (1876, 153), (0.06, 0.011)]}
size_table(s, "shape_", {n: [n] for n in tec.SHAPES}, paper5)
print("\\nVariant: perimeter not corrected for shrinkage, mean nm:")
print(s[s.shape_ != "none"].groupby(["type", "shape_"]).raw_perimeter.mean().round(0).to_dict())
print("\\nMacular AS by case:")
print(az[az.shape_ == "macular"].groupby("case")[tec.MEASURES].agg(["mean", "count"]).round(3).to_string())
print("Synapses with a shape but no SAS:", int(s[s.shape_ != "none"].area.isna().sum()))
''')
md("robust"); 
code("robust",'''
tagged = m[m.shape_ != "none"]
print("Every synapse with a shape tag, inside the frame or not:", len(tagged), "against", len(sh))
for kind in ("AS", "SS"):
    for label, d in (("in the frame", sh), ("all tagged", tagged)):
        d = d[d.type == kind]
        print(kind, label, "| shape %:", {n: round(share(d, "shape_", n), 2) for n in tec.SHAPES}, "| target %:", {n: round(share(d, "target", n, tec.TARGETS), 2) for n in tec.TARGETS})
''')
md("summary")
E
cat > $TMPDIR/w/build.py <<'E'
import nbformat as nb,sys,yaml,os
W=os.environ["TMPDIR"]+"/w/"; ns={}; exec(open(W+"code.py").read(),ns)
T={}
if os.path.exists(W+"text.py"): exec(open(W+"text.py").read(),{"T":T})
cl={c["id"]:c for c in yaml.safe_load(open("../../claims/dominguez-alvaro-2019.yaml"))["claims"]}
n=nb.v4.new_notebook(); n.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}}
for k,(kind,tags,key,src) in enumerate(ns["C"]):
    if kind=="code": c=nb.v4.new_code_cell(src); 
    else:
        t=T.get(key)
        if key.startswith("q:"):
            q=cl[key[2:]]; t=f"## {key[2:]}\n\n> {' '.join(q['statement'].split())}\n\nSource: {q['source']}."+("\n\n"+T[key] if key in T else "")
        if t is None: print("MISSING",key); t="TODO "+key
        c=nb.v4.new_markdown_cell(t.strip())
    if tags: c.metadata["tags"]=tags
    c["id"]=f"cell-{k:03d}"; n.cells.append(c)
nb.write(n,"reproduce_dominguez_alvaro_2019.ipynb")
E
cat > $TMPDIR/w/dev.py <<'E'
import os,sys,contextlib
sys.path.insert(0,os.getcwd()); import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
W=os.environ["TMPDIR"]+"/w/"; ns={}; exec(open(W+"code.py").read(),ns); g={}
plt.show=lambda:plt.savefig(W+"fig.png",dpi=70)
for kind,tags,key,src in ns["C"]:
    if kind=="code": print("\n=====",key,tags); exec(src,g)
E
time $TMPDIR/w/v/bin/python $TMPDIR/w/dev.py > $TMPDIR/w/out.txt 2>&1; wc $TMPDIR/w/out.txt; head -c 27000 $TMPDIR/w/out.txt
```

**Agent calls Bash**

```bash
tail -c +27001 $TMPDIR/w/out.txt
```

```
real	0m54.911s
user	0m2.702s
sys	0m0.212s
  693  4987 41848 /tmp/claude-1001/w/out.txt

===== load []
ebrains:qdqj-v0z/v1: 77 files; 3477 segmented synapses, 2700 in the counting frames

===== sanity1 ['sanity']
Files by type: {'xls': 30, 'txt': 30, 'seg': 15, 'pdf': 2}
Cases: ['AB1', 'AB2', 'IF10', 'M16', 'M17'] ; stacks per case: {'AB1': 3, 'AB2': 3, 'IF10': 3, 'M16': 3, 'M17': 3}

Segmented and included synapses per stack:
           size      sum    
type         AS  SS   AS  SS
case stack                  
AB1  S1     164  12  112   6
     S2     237  13  177  11
     S3     162   9  115   8
AB2  S1     285   8  228   8
[... 471 more lines not kept]
```

```
13.3     17.6     12.9  37.57
SS shafts           11.4        11.9    10.8     10.6      9.3   6.78
SS spines            6.0         5.1     4.7      5.3      4.8   0.66

===== c:table4-control-as-shapes ['claim:table4-control-as-shapes']
     quantity  measured  paper  tolerance  within
   macular, %     83.72   83.8       8.38    True
perforated, %     11.79   11.8       1.18    True
 horseshoe, %     3.866    3.8       0.38    True
fragmented, %    0.6248    0.6       0.06    True
           AS      2561   2561      256.1    True
within tolerance: 5 of 5
measured: [83.7173, 11.7923, 3.8657, 0.6248, 2561.0]
By case (counts, then %):
             n                                       %                                
shape_ macular perforated horseshoe fragmented macular perforated horseshoe fragmented
case                                                                                  
AB1        318         56        26          1    79.3       14.0       6.5        0.2
AB2        383         32        17          1    88.5        7.4       3.9        0.2
IF10       347         55        11          0    84.0       13.3       2.7        0.0
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/dominguez-alvaro-2019
python3 - <<'E'
import os
p='tec_synapses.py'; s=open(p).read()
s=s.replace("import re\nfrom concurrent","import re\nfrom functools import lru_cache\nfrom concurrent").replace("from functools import lru_cache\nfrom concurrent.futures import ThreadPoolExecutor\n","from concurrent.futures import ThreadPoolExecutor\nfrom functools import lru_cache\n")
s=s.replace("def list_files():","@lru_cache\ndef list_files():")
s=s.replace('''    rows = []
    for o in list_files():
        if o["name"].endswith(".txt"):
            t = read(o["name"]).decode("latin1")
            vol = re.findall(r"(\\d+) voxel\\s+([\\d.]+) nm", t)
            case, folder = o["name"].split("/")[:2]
            rows.append({"case": case, "stack": folder[-2:], "kind": re.search(r"Type: (\\w+)", t)[1],
                         "id": re.search(r"CF id : (.*)", t)[1].strip(),
                         "voxel_nm3": float(vol[0][1]) / float(vol[0][0]), "total_um3": float(vol[0][1]) / 1e9,
                         "included_um3": float(vol[1][1]) / 1e9,
                         **{k: float(re.search(k + r" ([\\d.]+) nm", t)[1]) for k in ("Left", "Top", "Front")}})
''','''    """The two counting frames of each stack, from the text files."""
    names = [o["name"] for o in list_files() if o["name"].endswith(".txt")]
    with ThreadPoolExecutor(6) as pool:
        texts = [b.decode("latin1") for b in pool.map(read, names)]
    rows = []
    for name, t in zip(names, texts):
        vol = re.findall(r"(\\d+) voxel\\s+([\\d.]+) nm", t)
        case, folder = name.split("/")[:2]
        rows.append({"case": case, "stack": folder[-2:], "kind": re.search(r"Type: (\\w+)", t)[1],
                     "id": re.search(r"CF id : (.*)", t)[1].strip(),
                     "voxel_nm3": float(vol[0][1]) / float(vol[0][0]), "total_um3": float(vol[0][1]) / 1e9,
                     "included_um3": float(vol[1][1]) / 1e9,
                     **{k: float(re.search(k + r" ([\\d.]+) nm", t)[1]) for k in ("Left", "Top", "Front")}})
''')
s=s.replace("    odds = table[0, 0] * table[1, 1] / (table[0, 1] * table[1, 0])\n","    cross = table[0, 1] * table[1, 0]\n    odds = table[0, 0] * table[1, 1] / cross if cross else np.inf\n")
open(p,'w').write(s)
p=os.environ["TMPDIR"]+"/w/code.py"; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
r('return 100 * d[col].isin(values).mean()','return float(100 * d[col].isin(values).mean())')
r('round(100 * (g[g.target == t].type == "SS").mean(), 1)','round(float(100 * (g[g.target == t].type == "SS").mean()), 1)')
r('round(100 * (g[g.type == k].shape_ == "horseshoe").mean(), 1)','round(float(100 * (g[g.type == k].shape_ == "horseshoe").mean()), 1)')
r('frames.groupby("kind").id.unique().to_dict()','{k: list(g.id.unique()) for k, g in frames.groupby("kind")}')
r('''      sum(seg.get(n) == t for n, t in zip(q["name"], q.tags)), "of", len(q))
''','''      sum(seg.get(n) == t for n, t in zip(q["name"], q.tags)), "of", len(q))
print("Those that differ (name, session, spreadsheet):", [(n, seg.get(n), t) for n, t in zip(q["name"], q.tags) if seg.get(n) != t])
''')
r('''    t = other.assign(human=human)
''','''    t = other.assign(human=human)
    if col == "target":
        print(t.round(2).to_string())
''')
r('''print(other.assign(human=human).round(2).to_string())
''','')
r('def multiplicity(use_notes, double=False):\n    groups, lost = tec.shared_heads(s, use_notes)','def multiplicity(use_notes, double=False, d=s):\n    groups, lost = tec.shared_heads(d, use_notes)')
r('''        d = s[s.tags.str.contains("dos cabezas")]
        groups = groups + [[k] for k in range(len(d) // 2)]''','''        groups = groups + [[k] for k in range(int(s.tags.str.contains("dos cabezas").sum()) // 2)]''')
r("the four pairs tagged 'dos cabezas'","the three pairs tagged 'dos cabezas'")
r('''multiplicity(True, True))):''','''multiplicity(True, True)),
                 ("without the notes of M16 stack 3", multiplicity(True, d=s.assign(notes=s.notes.where(~((s.case == "M16") & (s["stack"] == "S3")), ""))))):''')
r('''AS+SS {200 * v['AS'] / v['synapses']:.2f}")
h =''','''AS+SS {200 * v['AS'] / v['synapses']:.2f}")
print("Pairs recorded only in the Notes column:", s[s.notes.str.contains("comparte")].groupby(["case", "stack", "type"]).size().to_dict())
h =''')
r('''print("Synapses with a shape but no SAS:", int(s[s.shape_ != "none"].area.isna().sum()))
''','''print("Synapses with a shape but no SAS:", int(s[s.shape_ != "none"].area.isna().sum()))
print("\\nWhich SS counts do the means of Table 5 fit? Table 4 has 5 perforated and 16 horseshoe-shaped SS, the tags 6 and 15.")
b5 = SS[SS.area.notna()].copy()
print("As tagged (6, 15):", b5.groupby("shape_").area.mean().round(0).to_dict())
b5.loc[(b5.case == "AB1") & (b5["name"] == "Symmetric 262"), "shape_"] = "horseshoe"
print("Symmetric 262 of AB1 counted as horseshoe-shaped (5, 16):", b5.groupby("shape_").area.mean().round(0).to_dict())
print("Table 5: perforated 108320, horseshoe-shaped 88466")
''')
open(p,'w').write(s)
E
time $TMPDIR/w/v/bin/python $TMPDIR/w/dev.py > $TMPDIR/w/out2.txt 2>&1; grep -n -A3 -E "Those that differ|Variant, |recorded only|two frames in|Which SS|Symmetric 262 of|Order kept|Traceback|Error" $TMPDIR/w/out2.txt | cut -c1-900
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig.png"
}
```

```
real	0m21.901s
user	0m2.216s
sys	0m0.200s
80:Those that differ (name, session, spreadsheet): [('Asymmetric 36', None, 'macular;unknown'), ('Asymmetric 62', None, 'macular;unknown'), ('Asymmetric 68', None, 'macular;unknown'), ('Asymmetric 72', None, 'macular;unknown'), ('Asymmetric 80', None, 'macular;unknown'), ('Asymmetric 88', None, 'macular;shaft'), ('Asymmetric 95', None, 'macular;unknown'), ('Asymmetric 112', None, 'macular;unknown'), ('Symmetric 10', None, '')]
81-
82-===== f_frame ['finding-two-counting-frames']
83-Synapses in both spreadsheets of a stack: 3423
--
111:Names of the two frames in the text files: {'Adaptive': ['Global'], 'Orthogonal': ['Global']}
112-
113-===== f_tags ['finding-tags-undefined']
114-Tag values among included synapses (partner numbers removed):
--
282:Variant, Symmetric 35 on a neck: Pearson chi2 = 116.27, df = 3, p = 4.9e-25, Cramer's V = 0.278
283-target_neck  head  neck  aspiny  spiny
284-type                                  
285-AS            820     7     279    286
--
339:Variant, Symmetric 35 on a neck - synapses with a target: 1504
340-    quantity  measured  paper  tolerance  within
[... 30 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/dominguez-alvaro-2019
cat > $TMPDIR/w/patch.py <<'E'
import os
p=os.environ["TMPDIR"]+"/w/code.py"; s=open(p).read()
s=s.replace('print("\nWhich SS','print("\\\\nWhich SS')
s=s.replace('''        top = d[k].quantile(0.995)
''','''        d = d.assign(area=d.area / 1000) if k == "area" else d
        top = d[k].quantile(0.995)
''').replace('{"area": "nm²"','{"area": "10³ nm²"').replace('row[0].legend(frameon=False','row[2].legend(frameon=False')
s=s.replace('''md("check3")''','''code("f_ad",\'\'\'
paper_cases = {"control": ["AB1", "AB2", "IF10", "M16", "M17"], "AD": ["IF1", "IF2", "IF6", "VK11", "VK22"]}      # Table 1
for group, cases in paper_cases.items():
    print(group, {c: sum(f["name"].startswith(c + "/") for f in files) for c in cases}, "files per case")
\'\'\',"finding-no-ad-cases")
md("check3")''')
open(p,"w").write(s)
E
python3 $TMPDIR/w/patch.py; sed -i 's/, k in "area"//' $TMPDIR/w/code.py
cat > $TMPDIR/w/text.py <<'E'
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
T["header"]="""
# Reproducing Dominguez-Alvaro et al. (2019) from EBRAINS dataset QDQJ-V0Z

**Paper.** Dominguez-Alvaro M, Montero-Crespo M, Blazquez-Llorca L, DeFelipe J, Alonso-Nanclares L (2019). 3D Electron
Microscopy Study of Synaptic Organization of the Normal Human Transentorhinal Cortex and Its Possible Alterations in
Alzheimer's Disease. *eNeuro*. [doi:10.1523/eneuro.0140-19.2019](https://doi.org/10.1523/eneuro.0140-19.2019). The claims
file was written from the full text in PubMed Central (PMC6620390) and the four extended data tables.

**Dataset.** [EBRAINS 10.25493/QDQJ-V0Z](https://doi.org/10.25493/QDQJ-V0Z), version v1, released 2020-03-06. The paper cites
no dataset. v1 is the only published version, so it is the one pinned.

**What it holds.** The five control cases of the paper, three FIB/SEM stacks each, as tables of segmented synapses with
type, shape, postsynaptic target and size. The five Alzheimer's disease (AD) cases are not in it, so every claim about AD
patients, alone or against controls, is blocked. The image stacks are not in it either, so shape and target are taken as the authors
tagged them.

**Outside input.** One claim compares the human values with published percentages for monkey, cat and rat, as Table 6 of
the paper prints them.

No random numbers are drawn in this notebook.

TABLE_STATUS
"""
T["check"]="## Data check\n\nEach check of the metadata against the values is stated under its output. The `finding-` cells each show one problem."
T["check1"]="""
Five cases with three stacks each, as the title and the paper say. Inside the counting frames there are 2573 AS and 127 SS.
Twelve AS carry no shape tag; without them there are 2561 AS, the paper's number. The target is unknown for a
quarter of the synapses in IF10 and for about 60% in AB2 and M17, so the target results rest on fewer than six in ten synapses overall."""
T["check2"]="""
The spreadsheets state no units. The values fit nm2 and nm: the ratio of area to squared perimeter is close to or below that of a flat disc, and the frames'
voxel volume is that of 5 x 5 x 20 nm voxels, as in the Methods. The stored sizes are not corrected for shrinkage: macular
AS reach the mean area of Table 5 only after division by 0.933. No synapse appears twice, by size or by position. In the one EspINA
session read here (AB2, stack 3), all 107 synapses for which a tag record was found carry the tags of the spreadsheet; no record was found for the other nine.

The cells below show the problems found."""
T["check3"]="""
- The two spreadsheets of a stack use one heading, "Inc. Global CF", for two different frames. The synapses that "Espacial"
  includes begin near the margins of the orthogonal frame, so that sheet is consistent with the orthogonal frame and "Morfologia y Post" with the adaptive one. Only the latter gives
  the paper's counts, and it is used here.
- The tags are Spanish free text without definitions. Read by plain translation they give the paper's counts by case in 36
  of 40 cells for shape and 37 of 40 for target, which supports the reading.
- A few synapses are untagged, tagged twice, or lack a size. One, Symmetric 35 of M16 stack 3, is tagged as on a neck and on a spiny shaft.
  It is counted on a spiny shaft, as an assumption, because Extended Data Table 2-1 gives M16 no SS on necks and
  18 on spiny shafts. Each claim it touches also shows the other reading.
- The counts differ from the paper's by at most four synapses in any cell."""
R={
"table2-control-as-targets":"**Result: reproduced.** Of 1392 AS with a known target (paper 1396), 58.9% are on spine heads, 0.5% on necks and 40.6% on shafts (20.0% aspiny, 20.5% spiny). All six values are within tolerance. The share on heads runs from 48.0% (IF10) to 74.5% (M17).",
"table2-control-ss-targets":"**Result: reproduced, resting on an assumption.** Of 112 SS, 92.0% are on shafts (53.6% spiny, 38.4% aspiny), 7.1% on heads and 0.9% on necks, all within tolerance. This counts the doubly tagged Symmetric 35 on a spiny shaft. On a neck it would raise necks to 1.8%, outside tolerance, and the claim would be partially reproduced.",
"table2-1-control-cases":"**Result: reproduced.** The five percentages are within tolerance (largest difference 0.7 points, IF10). Spine heads are the largest AS target in every case, and 86.4 to 96.0% of SS are on shafts.",
"table2-2-control-type-target-association":"**Result: reproduced.** Pearson chi-square is 116.20 (paper 117.06), df 3, p = 5e-25, with Cramer's V 0.28. The other reading of Symmetric 35 gives 116.27. The association is present in each case (p at most 0.0003).",
"control-as-prefer-spine-heads":"**Result: reproduced.** On spine heads 99.0% of synapses are AS and 1.0% SS. There are 820 AS on heads against 766 expected, p = 9e-26 with Yates' correction and 3e-26 without. The direction is the same in all five cases.",
"control-ss-prefer-shafts":"**Result: reproduced.** SS exceed the expected count on aspiny shafts (43 against 24.0, p = 9e-06) and on spiny shafts (60 against 25.8, p = 4e-15). Their shares, 13.4% and 17.3%, are within tolerance, as are those of AS.",
"fig4-control-type-by-target":"**Result: reproduced.** All eight percentages of the 1504 synapses are within tolerance, under both readings of Symmetric 35. AS on heads are 54.5%, AS on shafts 37.6%, SS on shafts 6.8% and SS on heads 0.5%; 55.6% of synapses are on spines and 44.4% on shafts.",
"fig5-control-single-multiple":"**Result: partially reproduced.** Most synapses on heads are single (93.4%, within tolerance; paper 94.5%), and 1.9% are pairs of one AS and one SS, as in the paper. Pairs of two AS are 4.3% (paper 3.6%, tolerance 0.36) and multiple synapses 6.6% (paper 5.5%, tolerance 0.55), both outside tolerance. The annotations give 18 pairs of two AS where the paper's percentage fits 15. Three of the 18 are written only in the Notes column of M16 stack 3; without those notes there are 15, and 3.6% and 1.9% match, with multiple synapses at 5.9%. There is also one head with three AS (0.36% of synapses), which the paper's text does not list.",
"fig6-control-curvature-by-target":"**Result: reproduced.** Mean curvature of AS is 0.052 on heads and 0.041 on shafts, both within tolerance. Heads against shafts gives p = 2e-09 after Kruskal-Wallis on three groups (Dunn, Bonferroni) and 7e-10 on the two groups alone. The effect is modest: a head synapse is the more curved one of a pair with probability 0.60. The mean is higher on heads in all five cases, but the difference is significant alone only in AB1 and M16.",
"table3-control-sas-by-target":"**Result: reproduced, resting on an assumption.** All 18 means are within tolerance; AS measure 145,335 nm2 on heads and 115,177 nm2 on shafts. This counts Symmetric 35 on a spiny shaft, which leaves one SS on a neck, of 19,189 nm2 (paper 19,199). On a neck it would put the three SS neck means outside tolerance, 15 of 18 would hold, and the claim would be partially reproduced.",
"table6-cross-species-pattern":"**Result: reproduced.** The human values are 55.0% AS on spines, 37.6% AS on shafts, 6.8% SS on shafts and 0.60% SS on spines, all within tolerance. The order is the stated one in every column, and the human values are the largest for AS on shafts and the smallest for SS on spines. Both readings of Symmetric 35 agree.",
"table4-control-as-shapes":"**Result: reproduced.** Of 2561 AS, exactly the paper's number, 83.7% are macular, 11.8% perforated, 3.9% horseshoe-shaped and 0.6% fragmented. All are within tolerance.",
"table4-control-ss-shapes":"**Result: partially reproduced.** Of 127 SS, 83.5% are macular, 11.8% horseshoe-shaped and none fragmented, within tolerance and in the stated order. Perforated SS are 4.7% (6 synapses) against 3.9% (5), outside the tolerance of 0.39. One synapse makes the difference: AB1 has one perforated and three horseshoe-shaped SS in the tags, and none and four in Table 4-1.",
"table4-1-control-cases":"**Result: reproduced.** All ten percentages are within tolerance; macular AS are 79.0 to 88.8% and perforated AS 7.4 to 15.6%. Perforated is the second most frequent shape in every case.",
"fig1c-control-horseshoe-more-in-ss":"**Result: reproduced.** Horseshoe-shaped synapses are 11.8% of SS and 3.9% of AS (p = 4e-05 with Yates' correction, 1e-05 without). Of the horseshoe-shaped synapses 86.8% are AS and 13.2% SS, within tolerance. The share is higher among SS in all five cases.",
"fig1c-control-type-share-by-shape":"**Result: partially reproduced.** AS are 95.3% of macular, 98.1% of perforated and 100% of fragmented synapses, within tolerance. The SS share of perforated synapses is 1.9% (6 of 308) against 1.6%, outside the tolerance of 0.16. It is the same single AB1 synapse as in the previous shape claim on SS.",
"fig8-control-macular-as-smaller":"**Result: reproduced.** For area, perimeter and curvature the four-shape test gives p at most 3e-44, macular AS have the smallest mean, and they differ from each other shape under both readings (largest p 3e-06). A perforated AS is larger in area than a macular one with probability 0.94; for curvature it is 0.70. By case, curvature departs from the order in AB1 (one fragmented synapse, 0.015) and IF10 (horseshoe-shaped 0.035 against 0.039).",
"table5-control-macular-ss-smaller":"**Result: reproduced.** Macular SS have a mean area 34% below perforated and 20% below horseshoe-shaped SS, and a mean perimeter 37% and 30% below. Curvature, which does not decide, follows the same order. These are means of 104, 6 and 15 synapses. In M16 the horseshoe-shaped SS are smaller in area than the macular ones.",
"table5-control-sas-by-shape":"**Result: reproduced.** All 21 means are within tolerance; macular AS measure 88,183 nm2 and perforated AS 264,821 nm2. The SS means of Table 5 (108,320 perforated, 88,466 horseshoe-shaped) fit six and 15 synapses, as tagged (108,263 and 88,419), and not the five and 16 of Table 4 (113,164 and 88,128).",
}
for k,v in R.items(): T["r:"+k]=v
T["q:fig5-control-single-multiple"]="Synapses that share a spine are annotated in the tags, or in M16 stacks 2 and 3 in a Notes column (\"comparte espina con asimetrica 181\": shares a spine with asymmetric 181). Every annotation is used, with both members counted once. \"Dos cabezas\" (two heads) marks two heads of one spine and is not counted as sharing a head; the variant counts it."
T["q:fig6-control-curvature-by-target"]="Reading (a) is a Kruskal-Wallis test over the three groups with Dunn's comparison; reading (b) is the test on heads and shafts alone."
T["q:fig8-control-macular-as-smaller"]="Reading (a) is Dunn's comparison after the four-shape test; reading (b) is a Kruskal-Wallis test on macular and the other shape alone."
T["q:table6-cross-species-pattern"]="The non-human values are the outside input."
T["robust"]="## How much the counting frame matters\n\nThe claims use synapses inside the adaptive frame. A few synapses outside it are tagged too."
T["summary"]="""
## Summary

TABLE_OUTCOMES

Nineteen claims on control cases were tested: sixteen reproduced, two of them resting on the assumption about one doubly tagged synapse, and three partially
reproduced. Two of the three partial outcomes come from one SS that the tags call perforated. The third comes from three spine-sharing pairs
noted in one stack. Twenty-three claims need the AD cases and are blocked.

"""+FAIL+"""

**Differences from the paper's method.** Shape and target are the authors' own tags, so this tests the counts and
statistics, not the classification. Pairs of groups after Kruskal-Wallis are compared in two ways, since the paper does not say how it did it; both agree.
As in the paper, synapses are pooled over cases, so the p-values treat synapses of one person as independent.

**About the dataset.** It holds what its title says, and its tags give the paper's control tables to within a few synapses.
Problems found: the AD cases of the paper are absent; two spreadsheets use one column heading for two counting frames, and disagree on 805 of 3423 synapses; the
Spanish tags and the size columns are not defined; a few synapses are untagged, doubly tagged or without a size.
"""
E
cat > $TMPDIR/w/record.py <<'E'
import yaml,os,re,sys,subprocess
W=os.environ["TMPDIR"]+"/w/"; T={}; ns={"T":T}; exec(open(W+"text.py").read(),ns); R=ns["R"]
cl=yaml.safe_load(open("../../claims/dominguez-alvaro-2019.yaml"))["claims"]
out=subprocess.run(["cat",W+"out3.txt"],capture_output=True,text=True).stdout
meas={}
for sec in out.split("\n===== c:")[1:]:
    cid=sec.split(" ")[0]; f=re.search(r"^measured: (\[.*\])",sec,re.M)
    if f: meas[cid]=eval(f[1])
NB="reproduce_dominguez_alvaro_2019.ipynb"
IMG="Shape and target are the authors' tags in the spreadsheets, read by plain translation from Spanish; the image stacks are not in the dataset, so the classification was not repeated."
SYM="Assumption. Symmetric 35 of M16 stack 3 is tagged both neck and shaft espinoso, and the paper does not say how such a synapse is counted (Methods, Synaptic 3D analysis: \"we further recorded the position of the synapse on the head or neck. We also determined whether the target dendrite was a spiny dendrite or a non-spiny one\"). It is counted on a spiny shaft because Extended Data Table 2-1 gives M16 0 SS on necks and 18 on spiny shafts, which is reached only this way. This uses the paper's own count to settle the reading."
KW="The paper does not say how two categories were compared after the Kruskal-Wallis test. Both readings of the criterion were run and agree."
Q=" Question for the paper's authors. Was this synapse counted on a spiny shaft, and is that the rule for a synapse at the base of a spine?"
extra={"table2-control-ss-targets":[SYM],"table3-control-sas-by-target":[SYM,"The perimeter is divided by sqrt(0.933), as the claims file says; without it the AS head mean is 1817 nm."],
"fig6-control-curvature-by-target":[KW],"fig8-control-macular-as-smaller":[KW],
"fig5-control-single-multiple":["Synapses sharing a spine are found from the authors' annotations in the Tags and Notes columns. The paper does not describe how sharing was recorded or whether a spine with two heads (tag dos cabezas) counts; it is not counted as sharing a head, and the variant that does so gives 7.4% multiple."],
"table6-cross-species-pattern":["The values for monkey, cat and rat are those Table 6 of the paper prints; the original publications were not read."]}
partial={"fig5-control-single-multiple","table4-control-ss-shapes","fig1c-control-type-share-by-shape"}
half={"fig7-ad-fewer-as-on-spine-heads":"The control share, 58.9% of AS on spine heads, matches the paper's 59.1%.",
"fig7-ad-more-as-on-shafts":"The control share, 40.6% of AS on shafts, matches the paper's 40.4%.",
"fig7-spine-necks-no-difference":"The control share is 0.5% of AS (7 synapses), as in the paper.",
"fig7-ss-targets-similar":"The control shares, 7.1% of SS on heads and 92.0% on shafts, match the paper's.",
"fig1b-ad-more-fragmented-as":"The control share, 0.62% of AS fragmented, matches the paper's 0.6%.",
"fig1b-other-shapes-not-different":"The control shares (83.7% macular, 11.8% perforated, 3.9% horseshoe-shaped AS) match Table 4.",
"sas-size-by-target-control-vs-ad":"The control means match Table 3 (table3-control-sas-by-target).",
"fig8-as-size-control-vs-ad":"The control means match Table 5 (table5-control-sas-by-shape).",
"ad-interindividual-variability":"The comparison with controls has only its control side here, 48.0 to 74.5% of AS on heads."}
outs=[];rows=[]
for c in cl:
    i=c["id"]
    if i in R:
        o="partially_reproduced" if i in partial else "reproduced"
        d={"claim":i,"outcome":o,"notebook":NB,"output":"claim:"+i}
        if i in meas and c.get("expected"):
            assert len(meas[i])==len(c["expected"]),(i,len(meas[i]),len(c["expected"])); d["measured"]=meas[i]
        note=re.sub(r"^\*\*Result: .*?\*\* ","",R[i]); note=note.replace("the previous shape claim on SS","table4-control-ss-shapes")
        a=i in("table2-control-ss-targets","table3-control-sas-by-target")
        if a: d["assumed"]=True; note+=Q
        if i=="fig5-control-single-multiple": note+=" Question for the paper's authors. Were the pairs noted in M16 stack 3 (221 and 222, 235 and 236, 270 and 289), and the head with three AS in AB2 stack 1 (168, 204 and 302), left out of Figure 5?"
        d["notes"]=note; d["deviations"]=[IMG]+extra.get(i,[])
        outs.append(d); rows.append((i,"tested",o.replace("_"," ").capitalize()+(" (assumption)" if a else "")))
    else:
        n="Needs the five AD cases (IF1, IF2, IF6, VK11, VK22). The dataset holds the five control cases only. The paper names no deposit of its data, and no dataset of the AD stacks was found through DataCite (EBRAINS datasets of these authors, datasets on the transentorhinal cortex, and records that cite the paper or its 2018 companion), searched on 2026-12-27."
        if i in half: n+=" "+half[i]
        outs.append({"claim":i,"outcome":"blocked","blocked_by":"data_missing","notes":n}); rows.append((i,"blocked (data missing)","Blocked: data missing"))
f=lambda kind,st,**k: {"kind":kind,**k,"statement":st}
S=lambda t:{"notebook":NB,"output":"finding-"+t}
F=[
f("data_missing","The dataset holds the five control cases of the paper and none of its five Alzheimer's disease cases (IF1, IF2, IF6, VK11, VK22). Its title and description say so, but it is linked to a paper whose main result compares the two groups. Twenty-three of the paper's 42 claims cannot be tested.",about="data",severity="major",**S("no-ad-cases")),
f("metadata_insufficient","The two spreadsheets of each stack have a column with the same heading, Inc. Global CF, that marks different synapses. They disagree for 805 of the 3423 synapses found in both; Morfologia y Post includes 2700 and Espacial 1989. The included centroids suggest that Espacial uses the orthogonal counting frame and the other sheet the adaptive one; both frames are named Global in the text files, and the data descriptor does not mention that there are two. Counts or densities that mix a sheet with the other frame's volume come out wrong.",about="data",severity="major",**S("two-counting-frames")),
f("metadata_insufficient","The shape, postsynaptic target and spine sharing of each synapse are free-text tags in Spanish (herradura, perforada, shaft espinoso, comparte espina con asimetrica N) that the data descriptor does not define, with spelling variants (fragmentda, asimeterica, mimsa). In M16 stacks 2 and 3 spine sharing is in a separate Notes column. The size columns have no units, SAS Area Ratio is not said to be the paper's curvature, and the sizes are not said to be uncorrected for shrinkage. Read by plain translation, the tags give the paper's counts.",about="data",severity="minor",**S("tags-undefined")),
f("other","Some synapses inside the counting frame are incompletely or ambiguously annotated. Twelve asymmetric ones have no shape tag, two of them tagged as not to be included; one (M16 stack 3, Symmetric 35) is tagged as on both a spine neck and a spiny shaft; one (M16 stack 3, Asymmetric 232) is tagged as the same synapse as Asymmetric 313, and both are counted; four have no SAS size. Another 24 synapses outside the frame carry shape tags.",about="data",severity="minor",**S("annotation-gaps")),
f("other","The tags give slightly different counts from the paper's. By case and type, 4 of 40 shape counts differ, by one synapse each (AB1 and IF10), and 3 of 40 target counts, by up to four (IF10 has 146 AS on spine heads, the paper 150).",about="data",severity="minor",**S("counts-differ")),
f("metadata_error","The data descriptor's methods say the stacks come from \"the temporal cortex (layer 3)\", while its title and abstract, the file names and the paper say Layer II of the transentorhinal cortex. It also lists .csv files with the volumes, which are .txt files.",about="data",severity="minor"),
f("paper_inconsistency","Table 4 and the Results count 5 perforated and 16 horseshoe-shaped symmetric synapses in controls, but the means of Table 5 fit 6 and 15. The deposited tags have 6 and 15 and give mean areas of 108,263 and 88,419 nm2 (Table 5 prints 108,320 and 88,466); moving the one synapse in question, Symmetric 262 of AB1 stack 2, gives 113,164 and 88,128."),
f("methods_unavailable","The paper does not say how a synapse recorded both on a spine neck and on a spiny shaft is counted. Was Symmetric 35 of M16 stack 3 counted on a spiny shaft, as Extended Data Table 2-1 suggests? Two outcomes rest on this (table2-control-ss-targets and table3-control-sas-by-target)."),
f("methods_unavailable","The paper does not say how synapses sharing a spine head were counted for Figure 5. The deposited annotations have 18 pairs of two AS and one head with three AS, while the printed 3.6% fits 15 pairs. Were the three pairs noted in M16 stack 3 and the triple in AB2 stack 1 left out?"),
]
rec={"schema_version":3,"id":"dominguez-alvaro-2019-01","datasets":[{"archive":"ebrains","id":"qdqj-v0z","version":"v1","doi":"10.25493/QDQJ-V0Z","relation":"primary"}],
"paper":"doi:10.1523/eneuro.0140-19.2019","date":__import__("datetime").date(2026,12,27),"entry":"dominguez-alvaro-2019",
"provenance":{"kind":"agent","accountable":{"name":"CatalystNeuro"},"agent":{"harness":"Claude Code","model":"claude-opus-5-6","protocol":"pilot-20"},"runner":{"platform":"GitHub Actions","url":"https://github.com/encorescience/encore-registry/actions/runs/52174883840"}},
"inputs":[{"what":"Percentages of AS and SS on spines and dendritic shafts in monkey striate, cat visual and rat somatosensory cortex, as printed in Table 6 of the paper (from Beaulieu et al. 1992, Beaulieu and Colonnier 1985, and Micheva and Beaulieu 1996). Used for table6-cross-species-pattern only.","source":"doi:10.1523/eneuro.0140-19.2019, Table 6"}],
"outcomes":outs,"findings":F}
tab=lambda h,k:"\n".join([f"| Claim | {h} |","|---|---|"]+[f"| {r[0]} | {r[k]} |" for r in rows])
open("../../attempts/dominguez-alvaro-2019-01.yaml","w").write(yaml.safe_dump(rec,sort_keys=False,allow_unicode=True,width=100))
yaml.safe_dump({"schema_version":1,"name":"dominguez-alvaro-2019","type":"reproduction","title":"Synapses of the human transentorhinal cortex, control cases (Dominguez-Alvaro et al. 2019)",
"description":"Tests the findings of Dominguez-Alvaro et al. (2019) on EBRAINS dataset QDQJ-V0Z, which holds 3477 synapses segmented in 15 FIB/SEM stacks from Layer II of the transentorhinal cortex of five control cases. It recomputes the postsynaptic targets, shapes and sizes of asymmetric and symmetric synapses and the tests on them. The paper's five Alzheimer's disease cases are not in the dataset.",
"license":"Apache-2.0","notebooks":[{"path":NB,"title":"Reproducing Dominguez-Alvaro et al. (2019) from EBRAINS QDQJ-V0Z","runtime_minutes":1}],"helpers":["tec_synapses.py"],
"related":[{"id":"ebrains:qdqj-v0z/v1","relation":"uses_data"},{"id":"doi:10.1523/eneuro.0140-19.2019","relation":"reproduces"}]},open("entry.yaml.new","w"),sort_keys=False,width=100)
old=yaml.safe_load(open("entry.yaml")) if os.path.exists("entry.yaml") else {}
new=yaml.safe_load(open("entry.yaml.new")); os.remove("entry.yaml.new")
if "python" in old: new["python"]=old["python"]
yaml.safe_dump(new,open("entry.yaml","w"),sort_keys=False,width=100)
import nbformat
n=nbformat.read(NB,4)
for c in n.cells: c.source=c.source.replace("TABLE_STATUS",tab("Status",1)).replace("TABLE_OUTCOMES",tab("Outcome",2))
nbformat.write(n,NB)
open("README.md","w").write(f"""# Dominguez-Alvaro et al. (2019) from EBRAINS QDQJ-V0Z

Tests the findings of [Dominguez-Alvaro et al. (2019)](https://doi.org/10.1523/eneuro.0140-19.2019) on
[EBRAINS QDQJ-V0Z](https://doi.org/10.25493/QDQJ-V0Z), version v1: tables of 3477 synapses from 15 FIB/SEM stacks of
Layer II of the human transentorhinal cortex, in five control cases. The paper's five Alzheimer's disease cases are not in it.

{tab("Outcome",2)}

{ns["FAIL"]}

Checks made on the data: number of cases, stacks and synapses; units and voxel size; whether sizes are corrected for
shrinkage (they are not); repeated synapses (none); the tags against the paper's counts by case; the counting frame of each
spreadsheet; and, in one stack, the tags of the EspINA session against the spreadsheet.

- `{NB}`: the analysis, about a minute, most of it reading files.
- `tec_synapses.py`: loading, tags, chi-square, Kruskal-Wallis and Dunn's tests, and shared spines.

The record is [`attempts/dominguez-alvaro-2019-01.yaml`](../../attempts/dominguez-alvaro-2019-01.yaml).
""")
import collections; print(collections.Counter(o["outcome"] for o in outs))
E
P=$TMPDIR/w/v/bin/python; $P $TMPDIR/w/dev.py > $TMPDIR/w/out3.txt 2>&1; grep -n -A4 -E "Which SS|Traceback|files per case" $TMPDIR/w/out3.txt; $P $TMPDIR/w/build.py && $P $TMPDIR/w/record.py && cd ../.. && python3 tools/entry.py lock entries/dominguez-alvaro-2019 2>&1 | tail -5; python3 tools/entry.py all entries/dominguez-alvaro-2019 2>&1 | tail -20; date -u
```

```
199:control {'AB1': 15, 'AB2': 15, 'IF10': 15, 'M16': 15, 'M17': 15} files per case
200:AD {'IF1': 0, 'IF2': 0, 'IF6': 0, 'VK11': 0, 'VK22': 0} files per case
201-
202-===== defs []
203-
204-===== c:table2-control-as-targets ['claim:table2-control-as-targets']
--
650:Traceback (most recent call last):
651-  File "/tmp/claude-1001/w/dev.py", line 7, in <module>
652-    if kind=="code": print("\n=====",key,tags); exec(src,g)
653-                                                ^^^^^^^^^^^
654-  File "<string>", line 11
Counter({'blocked': 23, 'reproduced': 16, 'partially_reproduced': 3})
wrote dominguez-alvaro-2019/requirements.lock.txt (Python 3.13, with hashes)
print("Synapses with a shape but no SAS:", int(s[s.shape_ != "none"].area.isna().sum()))
print("
Which SS counts do the means of Table 5 fit? Table 4 has 5 perforated and 16 horseshoe-shaped SS, the tags 6 and 15.")
b5 = SS[SS.area.notna()].copy()
print("As tagged (6, 15):", b5.groupby("shape_").area.mean().round(0).to_dict())
b5.loc[(b5.case == "AB1") & (b5["name"] == "Symmetric 262"), "shape_"] = "horseshoe"
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/dominguez-alvaro-2019; sed -i 's/print("\\nWhich SS/print("\\\\nWhich SS/' $TMPDIR/w/code.py
P=$TMPDIR/w/v/bin/python; $P $TMPDIR/w/dev.py > $TMPDIR/w/out3.txt 2>&1; grep -n -A4 -E "Which SS|Traceback" $TMPDIR/w/out3.txt; $P $TMPDIR/w/build.py && $P $TMPDIR/w/record.py && cd ../.. && python3 tools/entry.py all entries/dominguez-alvaro-2019 2>&1 | tail -20; python3 tools/entry.py handover entries/dominguez-alvaro-2019; grep -rnE "—|\brather\b|TODO" entries/dominguez-alvaro-2019/*.{py,md,ipynb,yaml} attempts/dominguez-alvaro-2019-01.yaml | head; git status --short; date -u
```

```
689:Which SS counts do the means of Table 5 fit? Table 4 has 5 perforated and 16 horseshoe-shaped SS, the tags 6 and 15.
690-As tagged (6, 15): {'horseshoe': 88419.0, 'macular': 70923.0, 'perforated': 108263.0}
691-Symmetric 262 of AB1 counted as horseshoe-shaped (5, 16): {'horseshoe': 88128.0, 'macular': 70923.0, 'perforated': 113164.0}
692-Table 5: perforated 108320, horseshoe-shaped 88466
693-
Counter({'blocked': 23, 'reproduced': 16, 'partially_reproduced': 3})
Installed kernelspec registry-dominguez-alvaro-2019 in executed/dominguez-alvaro-2019/.venv/share/jupyter/kernels/registry-dominguez-alvaro-2019
0 error(s)
pass  reproduce_dominguez_alvaro_2019.ipynb  (26 s)
wrote executed/dominguez-alvaro-2019/handover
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
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
ls -R executed/dominguez-alvaro-2019 --ignore=.venv | head -20; python3 - <<'E'
import json,re,os,base64
n=json.load(open('executed/dominguez-alvaro-2019/reproduce_dominguez_alvaro_2019.ipynb'))
W=os.environ["TMPDIR"]+"/w/"; ref=set(re.findall(r"^measured: .*",open(W+"out3.txt").read(),re.M)); got=[]
for c in n['cells']:
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])); got+=re.findall(r"^measured: .*",t,re.M)
        if o.get('name')=='stderr': print("STDERR",t[:300])
        if 'image/png' in o.get('data',{}): open(W+"ex.png","wb").write(base64.b64decode(o['data']['image/png']))
print(len(got),set(got)==ref)
h=json.load(open([os.path.join(d,f) for d,_,fs in os.walk('executed/dominguez-alvaro-2019/handover') for f in fs if f.endswith('.ipynb')][0]))
s=json.dumps(h); print("Result:" in s, "## Summary" in s)
E
git diff --stat; head -60 attempts/dominguez-alvaro-2019-01.yaml
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex.png"
}
```

```
executed/dominguez-alvaro-2019:
handover
reproduce_dominguez_alvaro_2019.ipynb
result.json

executed/dominguez-alvaro-2019/handover:
dominguez-alvaro-2019.yaml
reproduce_dominguez_alvaro_2019.ipynb
tec_synapses.py
21 True
False False
schema_version: 3
id: dominguez-alvaro-2019-01
datasets:
- archive: ebrains
  id: qdqj-v0z
  version: v1
  doi: 10.25493/QDQJ-V0Z
  relation: primary
paper: doi:10.1523/eneuro.0140-19.2019
[... 51 more lines not kept]
```

Result: no output.

**Agent**

I finished steps 1 to 6: the entry passes its checks, runs clean, and the verifier's package is built. Of the 42 claims, 16 are reproduced, 3 partially reproduced and 23 blocked. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| table2-control-as-targets | Reproduced |
| table2-control-ss-targets | Reproduced, on an assumption |
| table2-1-control-cases | Reproduced |
| table2-2-control-type-target-association | Reproduced (chi-square 116.20, paper 117.06) |
| control-as-prefer-spine-heads | Reproduced |
| control-ss-prefer-shafts | Reproduced |
| fig4-control-type-by-target | Reproduced |
| fig5-control-single-multiple | Partially reproduced (two AS on one head 4.3%, paper 3.6%; multiple 6.6%, paper 5.5%) |
| fig6-control-curvature-by-target | Reproduced |
| table3-control-sas-by-target | Reproduced, on an assumption (18 of 18 means) |
| table6-cross-species-pattern (with inputs) | Reproduced |
| table4-control-as-shapes | Reproduced (2561 AS, the paper's number) |
| table4-control-ss-shapes | Partially reproduced (perforated 4.7%, paper 3.9%; one synapse) |
| table4-1-control-cases | Reproduced |
| fig1c-control-horseshoe-more-in-ss | Reproduced |
| fig1c-control-type-share-by-shape | Partially reproduced (SS share of perforated 1.9%, paper 1.6%; the same synapse) |
| fig8-control-macular-as-smaller | Reproduced |
| table5-control-macular-ss-smaller | Reproduced |
| table5-control-sas-by-shape | Reproduced (21 of 21 means) |
| **All 23 claims that need Alzheimer's cases:** table2-ad-as-targets, table2-ad-ss-targets, ad-as-prefer-spine-heads, ad-ss-prefer-shafts, fig4-ad-type-by-target, fig5-ad-single-multiple, fig6-ad-curvature-by-target, table3-ad-sas-by-target, fig7-ad-fewer-as-on-spine-heads, fig7-ad-more-as-on-shafts, fig7-spine-necks-no-difference, fig7-ss-targets-similar, sas-size-by-target-control-vs-ad, ad-interindividual-variability, table4-ad-as-shapes, table4-ad-ss-shapes, fig1d-ad-type-share-by-shape, fig1b-ad-more-fragmented-as, fig1b-other-shapes-not-different, fig8-ad-macular-as-smaller, table5-ad-macular-ss-smaller, table5-ad-sas-by-shape, fig8-as-size-control-vs-ad | Blocked: data missing |

## 2. Dataset, assumptions and questions

**Findings about the dataset (v1, the only published version):**
- **AD cases (major):** the five Alzheimer's cases are absent. A DataCite search found no deposit of them.
- **Counting frames (major):** the two spreadsheets of each stack use one column heading, "Inc. Global CF", for what appear to be two different counting frames. They disagree for 805 of 3423 synapses.
- **Undefined tags (minor):** shape and target are undefined Spanish tags. The size columns have no units and are not marked as uncorrected for shrinkage.
- **Annotation gaps (minor):** a few synapses are untagged, doubly tagged or have no size.
- **Count differences (minor):** 7 of 80 per-case counts differ from the paper, by at most four synapses.
- **Data descriptor (minor):** its methods name the wrong region and layer.

**Finding about the paper:** Table 4 counts 5 perforated and 16 horseshoe-shaped SS in controls, but the Table 5 means fit 6 and 15, as the tags have them.

**Assumption:** one SS (Symmetric 35, M16 stack 3) is tagged both "neck" and "spiny shaft". I counted it on a spiny shaft because Table 2-1 fits only that. This uses the paper's own count to choose the reading. Counted on a neck, both claims marked "on an assumption" would be partially reproduced.

**Questions for the paper's authors:**
- Was that synapse counted on a spiny shaft, and is that the general rule?
- Were three spine-sharing pairs (M16 stack 3) and one head with three AS (AB2 stack 1) left out of Figure 5?

**Questions to a reader:** none.

## 3. Protocol points

1. **Settling a reading from the paper's results.** The protocol does not say whether a reading may be chosen because it matches the paper's own table. I did so, marked it as an assumption and showed the other reading.
2. **No outcome given for a partial match.** Several criteria say only "reproduced when every value is within tolerance". I used "partially reproduced" where the main pattern held and some values missed.
3. **Tight tolerances on small counts.** 10% of a 3.9% share is less than one synapse, so two partial outcomes rest on a single synapse. I applied the criteria as written.
4. **Claims comparing controls with AD.** The protocol has no outcome for "half testable". I blocked them and gave the control half in the notes where useful.
5. **Outside values printed in the paper itself.** The Table 6 species values have no separate source to pin. I listed the paper's table as the input and typed the values into the notebook.
6. **Protocol version.** The newest entry I was pointed to for formats follows pilot-5, so it lacks finding severity and tagged finding cells. I followed the protocol text and the schema.

## 4. Runtime and failures

- The notebook runs in 26 seconds from a clean environment, and the whole session took under half an hour.
- The first full run failed on a syntax error in one cell. I fixed it and the rerun passed with 0 errors.
- I compared tags with the original EspINA session file for one stack only. The 107 synapses with a tag record matched; no record was found for the other 9.

The record is `attempts/dominguez-alvaro-2019-01.yaml` and the entry is `entries/dominguez-alvaro-2019/`. `git status` also lists untracked items I did not create, such as `.bashrc`, `.mcp.json` and `scripts`. The dotfiles look like sandbox placeholders. The workflow should stage only the record and the entry.

## End of run

39 turns, 14 minutes, $3.93 at API prices, result: success.
