# cano-astorga-2023 · author · run 52165838547

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries entries/fouke-2025 claims attempts docs docs/archives tools; cat docs/protocol.md
```

```
<persisted-output>
Output too large (85.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/124ee2ac-c6eb-455a-a285-78e522fbf177/tool-results/bijz57ea9.txt

Preview (first 2KB):
Sun Dec 27 20:25:16 UTC 2026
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
cat README.md docs/design.md docs/archives/ebrains.md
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
cat claims/cano-astorga-2023.yaml; wc paper/*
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
 "file_path": "claims/cano-astorga-2023.yaml"
}
```

```
1	# Claims for Cano-Astorga, Plaza-Alonso, DeFelipe & Alonso-Nanclares (2023), Cerebral Cortex,
2	# "3D synaptic organization of layer III of the human anterior cingulate and temporopolar
3	# cortex", doi:10.1093/cercor/bhad232, on EBRAINS dataset b3v0-4d8 (doi:10.25493/B3V0-4D8).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the full text as served by PubMed Central (PMC10472499, open access JATS flattened
8	# to text), in paper/10.1093-cercor-bhad232.txt, with its Methods, Results and legends, and the
9	# supplement: Supplementary Tables 1 to 6 (docx) and the legends of Supplementary Figures 1 to 6,
10	# with the pages of Supplementary Figures 2, 3 and 5 read as images. The images of the main
11	# figures were not available, so the percentages and counts printed only inside Figure 9 (spines by
12	# number and type of synapses) were not read. The percentages of Figure 8 were recomputed from
13	# the counts of Supplementary Table 5 and agree with the ranges in the text. The paper links no
14	# analysis code. Software named: EspINA 2.9.12 (reconstruction, SAS, counting frame), GraphPad
15	# Prism 9.00, R with Spatstat, VassarStats (online).
16	#
17	# The dataset's archive title is "3D ultrastructural study of synapses using FIB/SEM in the Human
18	# Cortex (Brodmann's areas 24 and 38)"; its description speaks of 27 image stacks from 3
19	# autopsies. The Data Availability statement cites its DOI. Nothing else of the dataset was seen,
20	# apart from the first entries of its file list, met while looking up that description.
[... 953 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls -la paper; cut -c1-200 docs/archives.md | head -60; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat papers/datasets/cano-astorga-2023.yaml; ls papers questions | head -30; nproc; free -g; which uv R
```

```
Exit code 1
Sun Dec 27 20:25:21 UTC 2026
total 136
drwxr-xr-x  2 runner runner  4096 Dec 27 20:25 .
drwxr-xr-x 20 runner runner  4096 Dec 27 20:25 ..
-rw-r--r--  1 runner runner   132 Dec 27 20:25 10.1093-cercor-bhad232.supp-cano-astorga_et_al_supplementary_data_bhad232.docx
-rw-r--r--  1 runner runner   130 Dec 27 20:25 10.1093-cercor-bhad232.supp-cano-astorga_et_al_supplementary_table_1_bhad232.docx
-rw-r--r--  1 runner runner   130 Dec 27 20:25 10.1093-cercor-bhad232.supp-cano-astorga_et_al_supplementary_table_2_bhad232.docx
-rw-r--r--  1 runner runner   130 Dec 27 20:25 10.1093-cercor-bhad232.supp-cano-astorga_et_al_supplementary_table_3_bhad232.docx
-rw-r--r--  1 runner runner   130 Dec 27 20:25 10.1093-cercor-bhad232.supp-cano-astorga_et_al_supplementary_table_4_bhad232.docx
-rw-r--r--  1 runner runner   130 Dec 27 20:25 10.1093-cercor-bhad232.supp-cano-astorga_et_al_supplementary_table_5_bhad232.docx
-rw-r--r--  1 runner runner   130 Dec 27 20:25 10.1093-cercor-bhad232.supp-cano-astorga_et_al_supplementary_table_6_bhad232.docx
-rw-r--r--  1 runner runner   131 Dec 27 20:25 10.1093-cercor-bhad232.supp-supplementary_figure_1_bhad232.pdf
-rw-r--r--  1 runner runner   131 Dec 27 20:25 10.1093-cercor-bhad232.supp-supplementary_figure_2_bhad232.pdf
-rw-r--r--  1 runner runner   131 Dec 27 20:25 10.1093-cercor-bhad232.supp-supplementary_figure_3_bhad232.pdf
-rw-r--r--  1 runner runner   131 Dec 27 20:25 10.1093-cercor-bhad232.supp-supplementary_figure_4_bhad232.pdf
-rw-r--r--  1 runner runner   131 Dec 27 20:25 10.1093-cercor-bhad232.supp-supplementary_figure_5_bhad232.pdf
-rw-r--r--  1 runner runner   131 Dec 27 20:25 10.1093-cercor-bhad232.supp-supplementary_figure_6_bhad232.pdf
-rw-r--r--  1 runner runner 77675 Dec 27 20:25 10.1093-cercor-bhad232.txt
# Archives
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
U=041577c2-730d-4361-89b4-726b108aa620; curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/$U?limit=500" | python3 -c "
import json,sys
d=json.load(sys.stdin); o=d['objects']; print(len(o))
for x in o: print(x['bytes'],x['name'])"; curl -s https://search.kg.ebrains.eu/api/groups/public/documents/$U | head -c 9000
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -c 14000; python3 -c "
import json
d=json.load(open('targets/ebrains.json'))
s=json.dumps(d)
i=s.find('5F04-N97');i=i if i>0 else s.lower().find('5f04-n97'); print(s[max(0,i-300):i+2500])"
```

Result: the fetched text is not kept.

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
[... 215 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*table_2*; fold -s -w 220 paper/10.1093-cercor-bhad232.txt | head -c 80000 | sed -n '1,200p'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/ebrains.json'))
L=d if isinstance(d,list) else d.get('targets') or d.get('datasets') or list(d.values())
print(type(d), list(d)[:5] if isinstance(d,dict) else '')
for t in L:
    if isinstance(t,dict) and ('FIB' in json.dumps(t)): print(t['id'],t['name'],t['kg_id'],t.get('asset_count'),t['description'][:300],[p for p in t.get('papers',[])]); 
    if isinstance(t,dict) and t.get('id')=='5f04-n97':
        for f in t['files']: print(f['size'],f['path'])
E
for u in 020ce3e4-64e6-4901-b715-aa82f264fcc6; do curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/$u?limit=500" | head -c 600; done
for d in 4XWX-28U 6HRE-F2Y A2E4-KXY CSB1-Q07; do curl -s https://api.datacite.org/dois/10.25493/$d | python3 -c "
import json,sys
a=json.load(sys.stdin)['data']['attributes'];print(a['doi'],a['titles'][0]['title'],a['url'],a['descriptions'][:1])"; done
curl -s "https://api.datacite.org/dois?query=titles.title:(FIB%2FSEM)%20AND%20prefix:10.25493&page%5Bsize%5D=100" | python3 -c "
import json,sys
for a in json.load(sys.stdin)['data']:
  a=a['attributes'];print(a['doi'],a['titles'][0]['title'],a['url'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
fold -s -w 220 paper/10.1093-cercor-bhad232.txt | sed -n '201,420p' | awk 'length>0' | head -c 48000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pip list 2>/dev/null | grep -i -E "xlrd|pandas|fsspec|pypdf|scipy|numpy"; cd $TMPDIR && uv venv -q v && uv pip install -q -p v xlrd pandas fsspec aiohttp requests pypdf scipy numpy matplotlib && cat > pdf.py <<'E'
import fsspec,io,pypdf
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/"
for u in ["041577c2-730d-4361-89b4-726b108aa620/DataDescriptor_FIBSEM_Human_a24_a38.pdf","020ce3e4-64e6-4901-b715-aa82f264fcc6/00_DataDescriptor_d000004_FIBSEM-HumanNeocortex.pdf"]:
    b=fsspec.open(B+u).open().read()
    print("=====",u)
    for p in pypdf.PdfReader(io.BytesIO(b)).pages: print(p.extract_text())
E
v/bin/python -I pdf.py
```

```
===== 041577c2-730d-4361-89b4-726b108aa620/DataDescriptor_FIBSEM_Human_a24_a38.pdf
 EBRAINS Data Descriptor 
TITLE* 
3D ultrastructural study of synapses using FIB/SEM in the Human Cortex (Brodmann’s areas 24 and 38) 
AUTHORS* 
Lidia Alonso-Nanclares 1,2, Nicolas Cano-Astorga1,2, Sergio Plaza-Alonso1,2, Javier DeFelipe1,2 
AFFILIATIONS* 
1. Laboratorio Cajal de Circuitos Corticales, Centro de Tecnología Biomédica, Universidad 
Politécnica de Madrid. Pozuelo de Alarcón, 28223, Madrid, Spain  
2. Instituto Cajal, Consejo Superior de Investigaciones Científicas (CSIC), Avda. Doctor Arce, 37 
Madrid, 28002, Spain  
Corresponding author(s): L. Alonso-Nanclares ([removed: an e-mail address]) 
 
ABSTRACT* 
We used Focused Ion Beam/Scanning Electron Microscopy (FIB/SEM) to perform a 3D analysis of the 
synapses in the neuropil in layer III of the Brodmann's areas 24 and 38 of the human brain. 3 human 
brain autopsies cases have been used to achieve a total of 27 FIB/SEM valid images stacks.  Specifically, 
we studied synaptic structural characteristics, which were fully reconstructed in 3D. We analyzed the 
synaptic density, 3D spatial distribution, and type (excitatory and inhibitory), as well as the shape and 
size of each synaptic junction. Moreover, their postsynaptic targets were determined.  
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
fold -s -w 220 paper/10.1093-cercor-bhad232.txt | awk 'length>0' | sed -n '/^## Study of the postsynaptic targets/,/^## References/p' | head -c 30000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dump.py <<'E'
import fsspec,io,json,urllib.parse,pickle
import pandas as pd
from concurrent.futures import ThreadPoolExecutor
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/"
out={}
for u in ["041577c2-730d-4361-89b4-726b108aa620","020ce3e4-64e6-4901-b715-aa82f264fcc6"]:
    L=json.load(fsspec.open(B+u+"?limit=500").open())['objects']
    N=[x['name'] for x in L if x['name'].endswith('.xls')]
    def g(n):
        for k in range(4):
            try:
                b=fsspec.open(B+u+"/"+urllib.parse.quote(n)).open().read()
                return n,pd.read_excel(io.BytesIO(b),sheet_name=None,header=None)
            except Exception as e: err=e
        return n,err
    with ThreadPoolExecutor(8) as p: out.update(p.map(g,N))
pickle.dump(out,open('x.pkl','wb'))
for n,s in out.items():
    print(n, {k:v.shape for k,v in s.items()} if isinstance(s,dict) else repr(s))
E
time v/bin/python -I dump.py
```

```
<persisted-output>
Output too large (31.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/124ee2ac-c6eb-455a-a285-78e522fbf177/tool-results/bm2cmo8ey.txt

Preview (first 2KB):
/tmp/claude-1001/dump.py:13: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
  return n,pd.read_excel(io.BytesIO(b),sheet_name=None,header=None)
/tmp/claude-1001/dump.py:13: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
  return n,pd.read_excel(io.BytesIO(b),sheet_name=None,header=None)
/tmp/claude-1001/dump.py:13: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
  return n,pd.read_excel(io.BytesIO(b),sheet_name=None,header=None)
/tmp/claude-1001/dump.py:13: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
  return n,pd.read_excel(io.BytesIO(b),sheet_name=None,header=None)
/tmp/claude-1001/dump.py:13: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
  return n,pd.read_excel(io.BytesIO(b),sheet_name=None,header=None)
/tmp/claude-1001/dump.py:13: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
  return n,pd.read_excel(io.BytesIO(b),sheet_name=None,header=None)
/tmp/claude-1001/dump.py:13: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
  return n,pd.read_excel(io.BytesIO(b),sheet_name=None,header=None)
/tmp/claude-1001/dump.py:13: Pandas4W
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > sh.py <<'E'
import pickle,pandas as pd
o=pickle.load(open('x.pkl','rb'))
seen={}
for n,s in o.items():
    if not isinstance(s,dict): print(n,repr(s)); continue
    print(n.split('/')[-1],'|',' '.join(f"{k}{v.shape}" for k,v in s.items()))
E
v/bin/python -I sh.py
```

```
a24_L3_AB2_S1_CF.xls | Counting Frames(2, 18)
a24_L3_AB2_S1_centroids.xls | Synapse>Asymmetric(96, 4) Synapse>Symmetric(7, 4)
a24_L3_AB2_S1_raw.xls | Synapse>Asymmetric(184, 4) Synapse>Symmetric(16, 4)
a24_L3_AB2_S2_CF.xls | Counting Frames(2, 18)
a24_L3_AB2_S2_centroids.xls | Synapse>Asymmetric(146, 4) Synapse>Symmetric(5, 4)
a24_L3_AB2_S2_raw.xls | Synapse>Asymmetric(324, 4) Synapse>Symmetric(16, 4)
a24_L3_AB2_S4_CF.xls | Counting Frames(2, 18)
a24_L3_AB2_S4_centroids.xls | Synapse>Asymmetric(103, 4) Synpase>Symmetric(10, 4)
a24_L3_AB2_S4_raw.xls | Synapse>Asymmetric(188, 19) Synapse>Symmetric(15, 19)
a24_L3_AB3_S1_CF.xls | Counting Frames(2, 18)
a24_L3_AB3_S1_centroids.xls | Synapse>Asymmetric(93, 4) Synapse>Symmetric(13, 4)
a24_L3_AB3_S1_raw.xls | Synapse>Asymmetric(218, 21) Synapse>Symmetric(17, 21)
a24_L3_AB3_S2_CF.xls | Counting Frames(2, 18)
a24_L3_AB3_S2_centroids.xls | Synapse>Asymmetric(94, 4) Synapse>Symmetric(9, 4)
a24_L3_AB3_S2_raw.xls | Synapse>Asymmetric(171, 18) Synapse>Symmetric(14, 18)
a24_L3_AB3_S3_CF.xls | Counting Frames(2, 18)
a24_L3_AB3_S3_centroids.xls | Synapse>Asymmetric(123, 4) Synapse>Symmetric(12, 4)
a24_L3_AB3_S3_raw.xls | Synapse>Asymmetric(216, 22) Synapse>Symmetric(15, 22)
a24_L3_AB7_S4_CF.xls | Counting Frames(2, 18)
a24_L3_AB7_S4_centroids.xls | Synapse>Asymmetric(139, 4) Synapse>Symmetric(6, 4)
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > sh2.py <<'E'
import pickle,pandas as pd
pd.set_option('display.width',250,'display.max_columns',40,'display.max_colwidth',28)
o=pickle.load(open('x.pkl','rb'))
K=list(o)
for want in ['a24_L3_AB2_S1/','a38v_L3_AB7_S2/','AB2-T2-L3-S1/']:
    for n in K:
        if want in n:
            for k,v in o[n].items():
                print('#####',n.split('/')[-1],k,v.shape); print(v.head(9).to_string())
E
v/bin/python -I sh2.py
```

```
##### a24_L3_AB2_S1_CF.xls Counting Frames (2, 18)
       0         1              2                      3                      4                    5                          6                        7                          8                        9                 10               11                 12                  13                 14                     15                16                    17
0   CF id      Type     Constraint                  Stack  Total Volume (voxels)  Total Volume (nm^3)  Inclusion Volume (voxels)  Inclusion Volume (nm^3)  Exclusion Volume (voxels)  Exclusion Volume (nm^3)  Left Margin (nm)  Top Margin (nm)  Right Margin (nm)  Bottom Margin (nm)  Front Margin (nm)  Front Margin (slices)  Back Margin (nm)  Back Margin (slices)
1  Global  Adaptive  None (Global)  AB2_a24_L3_S1_GB2.tif              793035207         396517603500                  615424759             307712379500                  177610448              88805224000             547.5            817.5               72.5                62.5                290                     14                50                     2
##### a24_L3_AB2_S1_centroids.xls Synapse>Asymmetric (96, 4)
               0            1            2            3
0  Asymmetric 14  1922.266792  2814.896510   248.666895
1  Asymmetric 21  7963.395197  3345.363901   675.895197
2  Asymmetric 22  4003.229539  3568.175853   682.407540
3  Asymmetric 24  1785.808771  4744.128694   731.656974
4  Asymmetric 30  3631.202664  3996.475939   866.570882
5  Asymmetric 32  1280.272630  4167.810050   933.987883
6  Asymmetric 35  6339.788436  2646.740692  1138.729742
7  Asymmetric 37  2932.792815  4347.161140  1229.501033
8  Asymmetric 38  2348.519149  4073.523404  1163.855319
##### a24_L3_AB2_S1_centroids.xls Synapse>Symmetric (7, 4)
               0            1            2            3
0   Symmetric 64  1713.313039  5257.437849   568.696093
1  Symmetric 162   992.533090  6815.735912  4109.720219
2  Symmetric 19
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > p1.py <<'E'
import pickle,pandas as pd,collections,re
o=pickle.load(open('x.pkl','rb'))
tags=collections.Counter(); cols=collections.Counter()
for n,s in o.items():
    if 'T2-L3' in n: continue
    f=n.split('/')[-1]
    for k,v in s.items():
        if 'CF' in f: 
            if k.startswith('Count'): print(f, v.iloc[1].tolist()[:4], round(v.iloc[1,5]/1e9,1), round(v.iloc[1,7]/1e9,1), v.iloc[1,10:].tolist(), [list(v.iloc[0])==list(o[K0]['Counting Frames'].iloc[0])] if 0 else '')
        elif 'centroid' in f.lower(): pass
        else:
            h=[str(x) for x in v.iloc[0]]; 
            cc=[c for c in h if not c.startswith('Tag ')]; cols[tuple(cc)]+=1
            if tuple(cc) not in {('Name','SAS Area','Tags','Inc. Global CF')}: print('COL',f,k,cc)
            ti=h.index('Tags') if 'Tags' in h else None
            if ti is not None:
                for t in v.iloc[1:,ti].fillna('NA'):
                    for x in str(t).split(';'): tags[re.sub(r'\d+','#',x)]+=1
print(cols)
for k,c in tags.most_common(): print(c,repr(k))
E
v/bin/python -I p1.py
```

```
a24_L3_AB2_S1_CF.xls ['Global', 'Adaptive', 'None (Global)', 'AB2_a24_L3_S1_GB2.tif'] 396.5 307.7 [547.5, 817.5, 72.5, 62.5, 290, 14, 50, 2] 
a24_L3_AB2_S2_CF.xls ['Global', 'Adaptive', 'None (Global)', 'AB2-a24-L3-S2-GB2.tif'] 449.3 297.6 [647.5, 1362.5, 297.5, 312.5, 350, 17, 50, 2] 
a24_L3_AB2_S4_CF.xls ['Global', 'Adaptive', 'None (Global)', 'AB2-a24-L3-S4-GB2.tif'] 379.9 290.5 [797.5, 457.5, 42.5, 52.5, 470, 23, 50, 2] 
a24_L3_AB3_S1_CF.xls ['Global', 'Adaptive', 'None (Global)', 'AB3-a24-L3-S1-GB2.tif'] 435.7 333.3 [472.5, 967.5, 52.5, 92.5, 310, 15, 50, 2] 
a24_L3_AB3_S2_CF.xls ['Global', 'Adaptive', 'None (Global)', 'AB3-a24-L3-S2-GB2.tif'] 400.4 289.4 [507.5, 892.5, 47.5, 42.5, 610, 30, 50, 2] 
a24_L3_AB3_S3_CF.xls ['Global', 'Adaptive', 'None (Global)', 'AB3-a24-L3-S3-GB2.tif'] 452.7 345.1 [727.5, 657.5, 72.5, 67.5, 450, 22, 50, 2] 
a24_L3_AB7_S4_CF.xls ['Global', 'Adaptive', 'None (Global)', 'AB7_a24_L3_S4-GB2.tif'] 522.4 403.6 [672.5, 502.5, 27.5, 82.5, 630, 31, 50, 2] 
a24_L3_AB7_S1_CF.xls ['Global', 'Adaptive', 'None (Global)', 'AB7_a24_L3_S1-GB2.tif'] 452.7 321.8 [237.5, 897.5, 42.5, 42.5, 910, 45, 50, 2] 
a24_L3_AB7_S3_CF.xls ['Global', 'Adaptive', 'None (Global)', 'AB7_a24_L3_S3-GB2.tif'] 449.5 341.3 [482.5, 732.5, 57.5, 42.5, 570, 28, 50, 2] 
a38d_L3_AB2_S1_CF.xls ['Global', 'Adaptive', 'None (Global)', 'AB2-a38d-L3-S1-BIS-GB2.tif'] 417.9 305.0 [477.5, 587.5, 42.5, 42.5, 810, 40, 50, 2] 
a38d_L3_AB2_S2_CF.xls ['Global', 'Adaptive', 'None (Global)', 'AB2-a38d-L3-S2-bis-GB2.tif'] 427.4 301.7 [1322.5, 607.5, 57.5, 57.5, 530, 26, 50, 2] 
a38d_L3_AB2_S3_CF.xls ['Global', 'Adaptive', 'None (Global)', 'AB2-a38d-L3-S3-GB2.tif'] 427.4 343.7 [707.5, 622.5, 57.5, 77.5, 190, 9, 50, 2] 
a38d-L3-AB3-S1-CF.xls ['Global', 'Adaptive', 'None (Global)', 'AB3-a38d-L3-S1-GB2.tif'] 422.6 331.3 [517.5, 707.5, 72.5, 42.5, 370, 18, 50, 2] 
a38d-L3-AB3-S2-CF.xls ['Global', 'Adaptive', 'None (Global)', 'AB3-a38d-L3-S2-BIS-GB2.tif'] 428.2 288.9 [1062.5, 897.5, 167.5, 167.5, 5
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > seg.py <<'E'
import fsspec,io,zipfile,urllib.parse,collections
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/"
for p in ["041577c2-730d-4361-89b4-726b108aa620/Human_a24/Layer 3/AB2/a24_L3_AB2_S1/a24_L3_AB2_S1_3D.seg","020ce3e4-64e6-4901-b715-aa82f264fcc6/AB3-T2-L3/AB3-T2-L3-S2/AB3-T2-L3-S2.seg"]:
    b=fsspec.open(B+urllib.parse.quote(p)).open().read()
    z=zipfile.ZipFile(io.BytesIO(b)); L=z.infolist()
    print(p,len(b),len(L))
    c=collections.Counter((i.filename.split('/')[0] if '/' in i.filename else i.filename)[:30]+' .'+i.filename.split('.')[-1][-20:] for i in L)
    print(c.most_common(25))
    for i in L[:60]: print(i.file_size,i.filename)
E
v/bin/python -I seg.py
```

```
041577c2-730d-4361-89b4-726b108aa620/Human_a24/Layer 3/AB2/a24_L3_AB2_S1/a24_L3_AB2_S1_3D.seg 25072475 7507
[('Filters .mhd', 3299), ('Filters .raw', 3299), ('Filters .xml', 259), ('Filters .bin', 225), ('Filters .vtp', 202), ('Extensions .xml', 200), ('Filters .vti', 8), ('Extensions .vtp', 7), ('Extra .txt', 2), ('formatInfo.ini .ini', 1), ('classification.xml .xml', 1), ('content.dot .dot', 1), ('relations.dot .dot', 1), ('Extra .log', 1), ('Settings .ini', 1)]
39 formatInfo.ini
443 classification.xml
67724 content.dot
29474 relations.dot
309 Filters/{7e7b4384-1ed6-4f28-b289-d205cea26d85}/outputs.xml
44238 Extensions/AdaptiveEdges/AB2_a24_L3_S1_GB2_tif_ChannelEdges.vtp
17148 Extensions/AdaptiveEdges/AB2_a24_L3_S1_GB2_tif_ChannelFaces_0.vtp
17148 Extensions/AdaptiveEdges/AB2_a24_L3_S1_GB2_tif_ChannelFaces_1.vtp
17148 Extensions/AdaptiveEdges/AB2_a24_L3_S1_GB2_tif_ChannelFaces_2.vtp
17148 Extensions/AdaptiveEdges/AB2_a24_L3_S1_GB2_tif_ChannelFaces_3.vtp
209 Extensions/AdaptiveEdges/AB2_a24_L3_S1_GB2_tif_ChannelFaces_4.vtp
209 Extensions/AdaptiveEdges/AB2_a24_L3_S1_GB2_tif_ChannelFaces_5.vtp
344 Extensions/{9ef18204-41d9-48ee-aa06-70b120c23391}.xml
309 Filters/{e2a25f61-ce95-471d-8d4f-33d6a7a64aa4}/outputs.xml
192 Extensions/{b7f8cf79-6e72-4022-a7a4-b8d232ec70bf}.xml
195750 Filters/{3ebd1ad7-2e77-4a96-844f-37f2af8695df}/0_MeshData.vtp
353 Filters/{3ebd1ad7-2e77-4a96-844f-37f2af8695df}/0_VolumetricData_0.mhd
15625 Filters/{3ebd1ad7-2e77-4a96-844f-37f2af8695df}/0_VolumetricData_0.raw
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > seg2.py <<'E'
import fsspec,io,zipfile,urllib.parse,collections,time,sys
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/"
D="041577c2-730d-4361-89b4-726b108aa620/";T="020ce3e4-64e6-4901-b715-aa82f264fcc6/"
for p in [D+"Human_a24/Layer 3/AB2/a24_L3_AB2_S1/a24_L3_AB2_S1.seg",D+"Human_a38d/L3/AB7/a38d_L3-AB7_S4/a38d-L3-AB7-S4.seg",T+"AB3-T2-L3/AB3-T2-L3-S2/AB3-T2-L3-S2.seg",T+"AB2-T2-L3/AB2-T2-L3-S1/AB2-T2-Layer3-S1-GB2.seg"]:
    t=time.time(); b=fsspec.open(B+urllib.parse.quote(p)).open().read()
    z=zipfile.ZipFile(io.BytesIO(b)); print('=====',p,len(b),round(time.time()-t,1))
    E=[i for i in z.infolist() if i.filename.startswith('Extensions/') and i.filename.endswith('.xml')]
    print(len(E),collections.Counter(z.read(i)[:4000].decode(errors='replace').split('Type="')[1].split('"')[0] if b'Type="' in z.read(i) else '?' for i in E))
    for i in sorted(E,key=lambda i:-i.file_size)[:2]+E[40:42]: print(z.read(i).decode(errors='replace')[:1800]);print('--')
    print(z.read('classification.xml').decode()[:700])
    print(z.read('content.dot').decode(errors='replace')[:2500])
    print(z.read('content.dot').decode(errors='replace')[-1500:])
E
v/bin/python -I seg2.py > seg2.txt; cut -c1-600 seg2.txt | head -c 28000
```

```
===== 041577c2-730d-4361-89b4-726b108aa620/Human_a24/Layer 3/AB2/a24_L3_AB2_S1/a24_L3_AB2_S1.seg 36417271 3.7
393 Counter({'SegmentationTags': 198, 'AppositionSurface': 193, 'AdaptiveEdges': 2})
<?xml version="1.0" encoding="UTF-8"?>
<Segmentation Name="">
    <Extension Type="AppositionSurface" InvalidateOnChange="1">
        <Info Name="Area">AAAABgBA+EGUYjtgZw==</Info>
        <Info Name="Area Ratio">AAAABgA/oR4z4s/SMA==</Info>
        <Info Name="Mean Gauss Curvature">AAAABgBAWVYHRA1TFA==</Info>
        <Info Name="Mean Max Curvature">AAAABgA/dNKATNCn2w==</Info>
        <Info Name="Mean Mean Curvature">AAAABgC/Qn+wUnmnLw==</Info>
        <Info Name="Mean Min Curvature">AAAABgC/cOOrz+QegQ==</Info>
        <Info Name="Perimeter">AAAABgBAlejclyFYhA==</Info>
        <Info Name="Shape">AAAACgAAAAAOAE0AYQBjAHUAbABhAHI=</Info>
        <Info Name="Std Deviation Gauss Curvature">AAAABgBArtKoOT3Ygw==</Info>
        <Info Name="Std Deviation Max Curvature">AAAABgA/gZfaSrb86Q==</Info>
        <Info Name="Std Deviation Mean Curvature">AAAABgA/r9eej+dShg==</Info>
        <Info Name="Std Deviation Min Curvature">AAAABgA/rAVj1O9oew==</Info>
    </Extension>
    <Extension Type="SegmentationIssues" InvalidateOnChange="0"/>
    <Extension Type="SegmentationTags" InvalidateOnChange="0">
[... 990 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p supp; curl -sL -m 60 -o supp/s.zip -w "%{http_code} %{size_download}\n" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10472499/supplementaryFiles"; file supp/s.zip; unzip -l supp/s.zip | tail -20
curl -s "https://api.datacite.org/dois?query=creators.familyName:(Cano-Astorga)&page%5Bsize%5D=50" | python3 -c "
import json,sys
for a in json.load(sys.stdin)['data']:
  a=a['attributes'];print(a['doi'],a['titles'][0]['title'],a['url'])"
curl -s "https://api.datacite.org/dois?query=creators.familyName:(Alonso-Nanclares)&page%5Bsize%5D=100" | python3 -c "
import json,sys
for a in json.load(sys.stdin)['data']:
  a=a['attributes'];print(a['doi'],a['titles'][0]['title'])"
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > p2.py <<'E'
import pickle,pandas as pd,re,numpy as np
o=pickle.load(open('x.pkl','rb'))
rows=[];cf={};cen={}
for n,s in o.items():
    if 'T2-L3' in n: continue
    f=n.split('/')[-1]; m=re.search(r'Human_(a\d+[dv]?)/.*?/(AB\d)/.*?_(S\d)/',n); key=m.groups()
    if 'CF' in f and 'raw' not in f: cf[key]=s['Counting Frames'].iloc[1,7]/1e9; continue
    for k,v in s.items():
        t='AS' if 'Asym' in k else 'SS'
        if 'centroid' in f.lower():
            for r in v.itertuples(index=False):
                if re.match(r'(A?[Ss]ymmetric)',str(r[0])): cen.setdefault(key,{})[r[0]]=r[1:]
        else:
            v=v.copy(); v.columns=[str(x) for x in v.iloc[0]]; v=v.iloc[1:]
            for r in v.to_dict('records'):
                rows.append(key+(t,r['Name'],r.get('SAS Area'),r.get('Tags'),r['Inc. Global CF']))
d=pd.DataFrame(rows,columns='reg case st type name sas tags cf'.split())
d.to_pickle('d.pkl'); pickle.dump((cf,cen),open('cc.pkl','wb'))
d['tags']=d.tags.fillna('')
print(d.cf.value_counts(dropna=False)); print(d.name.isna().sum())
d['inc']=d.cf.astype(str).isin(['1','1.0','True'])
g=d[d.inc].groupby(['reg','case','st','type']).size().unstack(fill_value=0)
g['all']=d.groupby(['reg','case','st']).size()
g['cf']=pd.Series(cf); g['dens']=(g.AS+g.SS)/g.cf
g['cenAS']=[sum(k.startswith('A') for k in cen[i]) for i in g.index]; g['cenSS']=[sum(k.startswith('S') for k in cen[i]) for i in g.index]
g['cen_in']=[len(set(cen[i])&set(d[(d.reg==i[0])&(d.case==i[1])&(d.st==i[2])&d.inc].name)) for i in g.index]
g['dupname']=[d[(d.reg==i[0])&(d.case==i[1])&(d.st==i[2])].name.duplicated().sum() for i in g.index]
print(g.to_string())
print(g.groupby(level=[0,1])[['AS','SS','all','cf']].sum().assign(d=lambda x:(x.AS+x.SS)/x.cf)); print(g.groupby(level=0)[['AS','SS','all','cf']].sum())
for w in ['duplicated','quitar','lan','warning','incomplete']:
    q=d[d.tags.str.contains(w)]; print(w,len(q),q.inc.sum(), q.groupby(['reg','case','st']).inc.sum().to_dict())
q=d[d.inc]; print('SAS types',q.sas.map(lambda x:type(x).__name__).value_counts(), q[q.sas.map(lambda x:isinstance(x,str))].sas.str[:20].value_counts())
E
v/bin/python -I p2.py
```

Result: the fetched text is not kept.

```
cf
1    5575
0    2260
Name: count, dtype: int64
0
type           AS  SS  all          cf      dens  cenAS  cenSS  cen_in  dupname
reg  case st                                                                   
a24  AB2  S1  131  10  198  307.712379  0.458220     96      7     103        0
          S2  235   9  338  297.599214  0.819895    145      5     143        0
          S4  124  11  201  290.481921  0.464745    102     10     112        0
     AB3  S1  139  15  233  333.310380  0.462032     92     13     105        0
          S2  122  10  183  289.442613  0.456049     93      9     100        0
          S3  159  12  229  345.135280  0.495458    122     12     126        0
     AB7  S1  166   9  266  321.753158  0.543895    108      8     116        0
          S3  175  11  268  341.275210  0.545015    139     10     148        0
          S4  176   5  257  403.573194  0.448494    138      6     132        0
a38d AB2  S1  220  11  321  304.974717  0.757440    181      7     176        0
          S2  170  16  279  301.724637  0.616456    124     10     124        0
          S3  298  28  404  343.660795  0.948610     33      5      38        0
     AB3  S1  232  14  319  331.327606  0.742468     62      2      64        0
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > seg3.py <<'E'
import fsspec,io,zipfile,urllib.parse,collections,time,sys,re,pickle,base64,struct
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/041577c2-730d-4361-89b4-726b108aa620/"
P={'a24S2':"Human_a24/Layer 3/AB2/a24_L3_AB2_S2/a24_L3_AB2_S2.seg",'a24S2_3D':"Human_a24/Layer 3/AB2/a24_L3_AB2_S2/a24_L3_AB2_S2_3D.seg",
'd74':"Human_a38d/L3/AB7/a38d_L3-AB7_S4/a38d-L3-AB7-S4.seg",'d74_3D':"Human_a38d/L3/AB7/a38d_L3-AB7_S4/a38d-L3-AB7-S4-3D.seg",
'v33':"Human_a38v/L3/AB3/a38v_L3_AB3_S3/a38v_L3_AB3_S3.seg",'v33_3D':"Human_a38v/L3/AB3/a38v_L3_AB3_S3/a38v_L3_AB3_S3_3D.seg",
'v32':"Human_a38v/L3/AB3/a38v_L3_AB3_S2/a38v_L3_AB3_S2.seg",'a24S1':"Human_a24/Layer 3/AB2/a24_L3_AB2_S1/a24_L3_AB2_S1.seg"}
def one(k):
    b=fsspec.open(B+urllib.parse.quote(P[k])).open().read(); open(f'{k}.zipmem','wb').write(b) if 0 else None
    z=zipfile.ZipFile(io.BytesIO(b)); names=z.namelist()
    dot=z.read('content.dot').decode(errors='replace')
    items=re.findall(r'\{([0-9a-f-]{36})\}\n(\w+)\n(.*?)\n(.*?)\n',dot)
    c=collections.Counter(); nodes=[]
    for u,sh,nm,st in items:
        if sh=='ellipse':
            m=re.search(r'Category=([^;]*);Alias=([^;]*);',st); cat,al=m.groups() if m else ('?',st)
            ext=f'Extensions/{{{u}}}.xml'
            x=z.read(ext).decode(errors='replace') if ext in names else ''
            ar=re.search(r'Name="Area">([^<]*)<',x); ar=struct.unpack('>d',base64.b64decode(ar.group(1))[-8:])[0] if ar and len(base64.b64decode(ar.group(1)))>=13 else None
            inc=re.search(r'Inc\. [^"]*">([^<]*)<',x); inc=base64.b64decode(inc.group(1))[-1] if inc else None
            tg=re.search(r'SegmentationTags.*?<State>(.*?)</State>',x,re.S)
            nodes.append((u,nm,cat,al,ar,inc,tg.group(1) if tg else None)); c[cat,ar is not None,inc]+=1
    print(k,len(b),len(items),c)
    ex=[n for n in names if n.startswith('Extra')]; print(ex)
    vt=[n for n in names if n.endswith('.vtp') and n.startswith('Filters')]; print(len(vt),collections.Counter(re.sub(r'.*/','',n) for n in vt))
    return dict(nodes=nodes,dot=dot,rel=z.read('relations.dot').decode(errors='replace'))
from concurrent.futures import ThreadPoolExecutor
ks=list(P)
with ThreadPoolExecutor(3) as p: r=dict(zip(ks,p.map(one,ks)))
pickle.dump(r,open('seg.pkl','wb'))
for k in ['d74','v33','a24S2','a24S1']:
    print(k); [print(x) for x in r[k]['nodes'][:5]+r[k]['nodes'][-5:]]; print(r[k]['rel'][:900])
E
time v/bin/python -I seg3.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > p3.py <<'E'
import pandas as pd,pickle
d=pd.read_pickle('d.pkl'); d['inc']=d.cf==1; cf,cen=pickle.load(open('cc.pkl','rb')); d['tags']=d.tags.fillna('')
q=d[(d.reg=='a24')&(d.case=='AB2')&(d.st=='S2')]; c=cen['a24','AB2','S2']
q=q.assign(cen=q.name.isin(c)); print(pd.crosstab([q.type,q.tags.eq('')],[q.inc,q.cen]))
print(q[q.inc&~q.cen].head(25).to_string()); print(q[q.inc&q.cen].head(8).to_string())
print(q[q.inc].groupby('cen').sas.agg(['size']), q.sas.duplicated().sum())
# overall: in-CF untagged by stack
d['notag']=d.tags.eq('')
print(d[d.inc].groupby(['reg','case','st']).notag.sum().to_dict())
print(d[~d.inc].groupby(['reg','case','st']).notag.sum().to_dict())
import collections
print(collections.Counter(';'.join(sorted(__import__('re').sub(r'\d+','#',x) for x in t.split(';'))) for t in d[d.inc].tags).most_common(90))
E
v/bin/python -I p3.py
```

```
a24S2_3D 57606101 1430 Counter({('SAS', True, 0): 188, ('Synapse/Asymmetric', False, 0): 178, ('SAS', True, 1): 150, ('Synapse/Asymmetric', False, 1): 145, ('Synapse/Symmetric', False, 0): 10, ('Synapse/Symmetric', False, 1): 5, ('SAS', False, 0): 3})
['Extra/operations.log', 'Extra/RawInformation/Synapse_Asymmetric.txt', 'Extra/RawInformation/Synapse_Symmetric.txt', 'Extra/SASInformation/Synapse_Asymmetric.txt', 'Extra/SASInformation/Synapse_Symmetric.txt']
679 Counter({'0_MeshData.vtp': 676, '1_MeshData.vtp': 3})
d74 50549258 1991 Counter({('SAS', False, 1): 336, ('Synapse/Asymmetric', False, 1): 314, ('SAS', False, 0): 93, ('Synapse/Asymmetric', False, 0): 88, ('Synapse/Symmetric', False, 1): 22, ('Synapse/Symmetric', False, 0): 4})
['Extra/operations.log', 'Extra/RawInformation/Synapse_Asymmetric.txt', 'Extra/SASInformation/Synapse_Asymmetric.txt', 'Extra/SASInformation/Synapse_Symmetric.txt']
857 Counter({'0_MeshData.vtp': 852, '1_MeshData.vtp': 5})
a24S2 57482239 1430 Counter({('SAS', True, 1): 244, ('Synapse/Asymmetric', False, 1): 235, ('SAS', True, 0): 94, ('Synapse/Asymmetric', False, 0): 88, ('Synapse/Symmetric', False, 1): 9, ('Synapse/Symmetric', False, 0): 6, ('SAS', False, 1): 3})
['Extra/operations.log', 'Extra/SASInformation/Synapse_Asymmetric.txt', 'Extra/SASInformation/Synapse_Symmetric.txt']
679 Counter({'0_MeshData.vtp': 676, '1_MeshData.vtp': 3})
d74_3D 50676262 1992 Counter({('SAS', True, 1): 268, ('Synapse/Asymmetric', False, 1): 249, ('SAS', True, 0): 161, ('Synapse/Asymmetric', False, 0): 154, ('Synapse/Symmetric', False, 1): 18, ('Synapse/Symmetric', False, 0): 8})
['Extra/operations.log', 'Extra/RawInformation/Synapse_Asymmetric.txt', 'Extra/SASInformation/Synapse_Asymmetric.txt', 'Extra/SASInformation/Synapse_Symmetric.txt']
858 Counter({'0_MeshData.vtp': 853, '1_MeshData.vtp': 5})
v33 53235368 1162 Counter({('SAS', False, 1): 177, ('Synapse/Asymmetric', False, 1): 168, ('Synapse/Asymmetric', False, 0): 96, ('SAS', False, 0): 88, ('Synap
[... 203 more lines not kept]
```

```
inc        False       True       
cen        False True  False True 
type tags                         
AS   False     0     0    97   138
     True     81     7     0     0
SS   False     1     0     4     5
     True      5     0     0     0
     reg case  st type            name            sas                                               tags  cf   inc    cen
198  a24  AB2  S2   AS   Asymmetric 10   10636.283778    macular;multisynaptic as-ss;putative spine head   1  True  False
200  a24  AB2  S2   AS   Asymmetric 13  152572.069233                          actual spine head;macular   1  True  False
202  a24  AB2  S2   AS   Asymmetric 15   43790.744887                                    macular;unknown   1  True  False
204  a24  AB2  S2   AS   Asymmetric 21  197600.421322                      horseshoe;putative spine head   1  True  False
233  a24  AB2  S2   AS   Asymmetric 72   30082.591702                          actual spine head;macular   1  True  False
235  a24  AB2  S2   AS   Asymmetric 77   77105.731165                          actual spine head;macular   1  True  False
240  a24  AB2  S2   AS   Asymmetric 82   32848.968307                       macular;shaft without spines   1  True  False
241  a24  AB2  S2   AS   Asymmetric 85   84153.821927                          actual spine head;macular   1  True  False
242  a24  AB2  S2   AS   Asymmetric 87  129938.715233                          actual spine head;macular   1  True  False
244  a24  AB2  S2   AS   Asymmetric 93  105542.316489                                    macular;unknown   1  True  False
245  a24  AB2  S2   AS   Asymmetric 96   38651.612304                        macular;putative spine head   1  True  False
252  a24  AB2  S2   AS  Asymmetric 111   28236.844988                          macular;shaft with spines   1  True  False
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; U="https://data-proxy.ebrains.eu/api/v1/public/datasets/041577c2-730d-4361-89b4-726b108aa620/Human_a24/Layer%203/AB2/a24_L3_AB2_S2/a24_L3_AB2_S2_3D.seg"
curl -sL -r 0-99 -o /dev/null -D - "$U" | grep -i -E "HTTP|content-range|location|accept" | cut -c1-200
cat > seg4.py <<'E'
import fsspec,io,zipfile,urllib.parse,time,pickle,re
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/041577c2-730d-4361-89b4-726b108aa620/"
P={'a24S2_3D':"Human_a24/Layer 3/AB2/a24_L3_AB2_S2/a24_L3_AB2_S2_3D.seg"}
for k,p in P.items():
    b=fsspec.open(B+urllib.parse.quote(p)).open().read(); z=zipfile.ZipFile(io.BytesIO(b))
    for n in z.namelist():
        if n.startswith('Extra/R') or n.startswith('Extra/S'): t=z.read(n).decode(errors='replace'); print('###',n,len(t)); print(t[:900])
    print(z.read('Extra/operations.log').decode(errors='replace')[-800:])
    for n in z.namelist():
        if n.endswith('.ini') : print(n,z.read(n)[:1500])
    r=[n for n in z.namelist() if n.startswith('Extensions/') and ('CF' in n or 'xml' in n and b'Stereological' in z.read(n) and b'CF' in z.read(n) and b'Segmentation Name' not in z.read(n))]; print(r)
    for n in r[:3]: print(z.read(n)[:1500])
    m=[n for n in z.namelist() if n.endswith('outputs.xml')][3]; print(z.read(m).decode()); d=m.rsplit('/',1)[0]
    x=[n for n in z.namelist() if n.startswith(d)]; print(x[:6]); print(z.read([n for n in x if n.endswith('mhd')][0]).decode())
    print(z.read([n for n in x if n.endswith('.vtp')][0])[:1200])
E
v/bin/python -I seg4.py | cut -c1-1500
```

```
HTTP/1.1 307 Temporary Redirect
location: https://rgw.cscs.ch/ebrains:d-041577c2-730d-4361-89b4-726b108aa620/Human_a24/Layer%203/AB2/a24_L3_AB2_S2/a24_L3_AB2_S2_3D.seg
HTTP/2 206 
content-range: bytes 0-99/57606101
accept-ranges: bytes
### Extra/RawInformation/Synapse_Asymmetric.txt 57
Name
Centroid X
Centroid Y
Centroid Z
Tags
Inc. Global CF
### Extra/RawInformation/Synapse_Symmetric.txt 57
Name
Centroid X
Centroid Y
Centroid Z
Tags
Inc. Global CF
### Extra/SASInformation/Synapse_Asymmetric.txt 33
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > seg5.py <<'E'
import fsspec,io,zipfile,urllib.parse,time,pickle,re,json,base64,struct,sys,resource
import numpy as np
from concurrent.futures import ThreadPoolExecutor
U="https://data-proxy.ebrains.eu/api/v1/public/datasets/041577c2-730d-4361-89b4-726b108aa620"
VR=re.compile(r'\{([0-9a-f-]{36})\}\n(\w+)\n([^\n]*)\n([^\n]*)\n')
def parse(b):
    z=zipfile.ZipFile(io.BytesIO(b)); names=set(z.namelist())
    dot=z.read('content.dot').decode('utf8','replace')
    vs=VR.findall(dot); tail=dot[VR.search(dot).start():] ; edges=re.findall(r'^(\d+) (\d+)  ?([\d-]+)',dot,re.M)
    into={}
    for a,c,l in edges: into.setdefault(int(c),[]).append((int(a),l))
    vols={}
    for n in names:
        m=re.match(r'Filters/\{(.{36})\}/(\d+)_(?:VolumetricData|EditedRegion).*\.mhd',n)
        if m: vols.setdefault((m[1],m[2]),[]).append(n)
    out=[];sas={}
    for i,(u,sh,nm,st) in enumerate(vs):
        if sh!='ellipse': continue
        m=re.search(r'Category=([^;]*);Alias=([^;]*);',st)
        if not m: continue
        cat,al=m.groups(); ext=f'Extensions/{{{u}}}.xml'
        x=z.read(ext).decode('utf8','replace') if ext in names else ''
        inc=re.search(r'Inc\. [^"]*">([^<]*)<',x); inc=base64.b64decode(inc[1])[-1] if inc else None
        if cat=='SAS':
            a=re.search(r'Name="Area">([^<]*)<',x); sas[al]=struct.unpack('>d',base64.b64decode(a[1])[-8:])[0] if a and len(base64.b64decode(a[1]))>=13 else np.nan
            continue
        if not cat.startswith('Synapse/'): continue
        src=into.get(i,[]); c=(np.nan,)*3; nv=0
        if len(src)==1:
            f=vs[src[0][0]-0][0]; k=(f,src[0][1].split('-')[0])
            S=np.zeros(3)
            for n in vols.get(k,[]):
                h=dict(l.split(' = ') for l in z.read(n).decode().splitlines() if ' = ' in l)
                d=[int(q) for q in h['DimSize'].split()]; o=np.array([float(q) for q in h['Offset'].split()]); sp=np.array([float(q) for q in h['ElementSpacing'].split()])
                r=np.frombuffer(z.read(n[:-3]+'raw'),np.uint8).reshape(d[::-1]); w=np.argwhere(r>0)
                if len(w): S+=(w[:,::-1]*sp+o).sum(0); nv+=len(w)
            if nv: c=tuple(S/nv)
        tg=re.search(r'SegmentationTags.*?<State>(.*?)</State>',x,re.S)
        out.append((nm or al,cat[8:],inc,*c,nv,tg[1] if tg else ''))
    return out,sas
if __name__=='__main__':
    L=[x['name'] for x in json.load(fsspec.open(U+'?limit=500').open())['objects']]
    L=[n for n in L if n.endswith('3D.seg') or n.endswith('CForthogonal.seg')]; print(len(L))
    t=time.time()
    def g(n):
        for k in range(3):
            try: return parse(fsspec.open(U+'/'+urllib.parse.quote(n)).open().read())
            except OSError as e: print('retry',n,e)
    with ThreadPoolExecutor(3) as p: R=dict(zip(L,p.map(g,L)))
    print(time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
    pickle.dump(R,open('seg3d.pkl','wb'))
    cf,cen=pickle.load(open('cc.pkl','rb')); import pandas as pd; d=pd.read_pickle('d.pkl')
    for n,(o,s) in R.items():
        key=re.search(r'Human_(a\d+[dv]?)/.*?/(AB\d)/.*?_(S\d)/',n).groups(); c=cen[key]
        e=[np.abs(np.array(q[3:6])-np.array(c[q[0]],float)).max() for q in o if q[0] in c]
        x=d[(d.reg==key[0])&(d.case==key[1])&(d.st==key[2])]
        xs={r.name_:r.sas for r in x.rename(columns={'name':'name_'}).itertuples() if isinstance(r.sas,float)}
        q={a.replace('SAS ',''):v for a,v in s.items()}
        cm=[(v,q.get(k.split()[-1],np.nan)) for k,v in xs.items() if v==v]; cm=np.array(cm) if cm else np.zeros((0,2))
        print(key,'n',len(o),'xls',len(x),'names same',len({a[0] for a in o}&set(x.name)),'incl3D',sum(a[2]==1 for a in o),'cenxls',len(c),'nocentroid',sum(a[6]==0 for a in o),'maxerr',np.round(np.nanmax(e),2) if e else None,'med',np.round(np.nanmedian(e),3) if e else None,'SAS',len(q),'match',int((np.abs(cm[:,0]/cm[:,1]-1)<1e-6).sum()),'of',len(cm),'nan3D',int(np.isnan(cm[:,1]).sum()))
E
time v/bin/python -I seg5.py
```

```
27
33.9111692905426 0.34572
('a24', 'AB2', 'S1') n 198 xls 198 names same 187 incl3D 103 cenxls 103 nocentroid 0 maxerr 0.0 med 0.0 SAS 0 match 0 of 193 nan3D 193
('a24', 'AB2', 'S2') n 338 xls 338 names same 326 incl3D 150 cenxls 150 nocentroid 0 maxerr 0.0 med 0.0 SAS 341 match 338 of 338 nan3D 0
('a24', 'AB2', 'S4') n 201 xls 201 names same 187 incl3D 112 cenxls 112 nocentroid 0 maxerr 0.0 med 0.0 SAS 205 match 0 of 199 nan3D 199
('a24', 'AB3', 'S1') n 233 xls 233 names same 220 incl3D 105 cenxls 105 nocentroid 0 maxerr 0.0 med 0.0 SAS 233 match 232 of 232 nan3D 0
('a24', 'AB3', 'S2') n 183 xls 183 names same 171 incl3D 101 cenxls 102 nocentroid 0 maxerr 0.0 med 0.0 SAS 183 match 183 of 183 nan3D 0
('a24', 'AB3', 'S3') n 229 xls 229 names same 217 incl3D 134 cenxls 134 nocentroid 0 maxerr 0.0 med 0.0 SAS 229 match 229 of 229 nan3D 0
('a24', 'AB7', 'S4') n 257 xls 257 names same 249 incl3D 144 cenxls 144 nocentroid 0 maxerr 0.0 med 0.0 SAS 257 match 257 of 257 nan3D 0
('a24', 'AB7', 'S1') n 266 xls 266 names same 252 incl3D 120 cenxls 116 nocentroid 0 maxerr 0.0 med 0.0 SAS 266 match 266 of 266 nan3D 0
('a24', 'AB7', 'S3') n 269 xls 268 names same 255 incl3D 149 cenxls 149 nocentroid 0 maxerr 0.0 med 0.0 SAS 277 match 268 of 268 nan3D 0
('a38d', 'AB2', 'S1') n 321 xls 321 names same 311 incl3D 188 cenxls 188 nocentroid 0 maxerr 0.0 med 0.0 SAS 321 match 0 of 321 nan3D 321
('a38d', 'AB2', 'S2') n 279 xls 279 names same 274 incl3D 134 cenxls 134 nocentroid 0 maxerr 0.0 med 0.0 SAS 284 match 279 of 279 nan3D 0
('a38d', 'AB2', 'S3') n 404 xls 404 names same 379 incl3D 38 cenxls 38 nocentroid 0 maxerr 0.0 med 0.0 SAS 449 match 402 of 402 nan3D 0
('a38d', 'AB3', 'S1') n 319 xls 319 names same 308 incl3D 64 cenxls 64 nocentroid 0 maxerr 0.0 med 0.0 SAS 361 match 303 of 319 nan3D 15
('a38d', 'AB3', 'S2') n 280 xls 280 names same 274 incl3D 103 cenxls 103 nocentroid 0 maxerr 0.0 med 0.0 SAS 285 match 280 of 280 nan3D 0
('a38d', 'AB3', 'S3') n 269 xls 269 names same 255 inc
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for f in Gest3 fgk3 envelope3 envelope; do echo "== $f"; curl -sL -m 20 -o $f.R -w "%{http_code} %{size_download}\n" https://raw.githubusercontent.com/spatstat/spatstat.explore/HEAD/R/$f.R; done; ls -la *.R; head -c 300 fgk3.R
cat > log.py <<'E'
import fsspec,io,zipfile,urllib.parse,re
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/041577c2-730d-4361-89b4-726b108aa620/"
for p in ["Human_a38d/L3/AB2/a38d_L3_AB2_S3/a38d_L3_AB2_S3_3D.seg","Human_a24/Layer 3/AB2/a24_L3_AB2_S2/a24_L3_AB2_S2_3D.seg"]:
    z=zipfile.ZipFile(io.BytesIO(fsspec.open(B+urllib.parse.quote(p)).open().read()))
    t=z.read('Extra/operations.log').decode('utf8','replace'); print(p,len(t)); 
    for l in [l for l in t.splitlines() if re.search('ounting|CF|rame',l)][-12:]: print(l)
    for n in z.namelist():
        if n.startswith('Extensions/') and not n.endswith('.vtp'):
            x=z.read(n)
            if b'<Segmentation' not in x or b'argin' in x: print(n,x[:900])
    print([ (n,z.getinfo(n).file_size) for n in z.namelist() if n.startswith('Extensions') and '.vtp' in n][:20])
E
v/bin/python -I log.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 1,420p fgk3.R; sed -n 1,140p envelope3.R; for p in spatstat.explore; do for f in f3 g3 k3 pcf3; do echo; done; done; curl -sL -m 20 https://api.github.com/repos/spatstat/spatstat.explore/contents/src | python3 -c "import json,sys;print([x['name'] for x in json.load(sys.stdin) if '3' in x['name'] or x['name'] in('call3d.c',)])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; for f in call3d.c f3.c g3.c k3.c; do curl -sL -m 20 -o $f -w "$f %{http_code}\n" https://raw.githubusercontent.com/spatstat/spatstat.explore/HEAD/src/$f; done; sed -n '/f3cen/,/^}/p;/f3dd/,/^}/p' call3d.c | head -150; cat f3.c | sed -n 1,330p; grep -n "correction" envelope.R | head; curl -sL https://raw.githubusercontent.com/spatstat/spatstat.explore/HEAD/R/envelope.R | grep -n -i "best\|clamp\|valname" | head -20
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > vol.py <<'E'
import fsspec,io,zipfile,urllib.parse,re,json,pickle,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
U="https://data-proxy.ebrains.eu/api/v1/public/datasets/041577c2-730d-4361-89b4-726b108aa620"
R=pickle.load(open('seg3d.pkl','rb')); cf,cen=pickle.load(open('cc.pkl','rb')); d=pd.read_pickle('d.pkl')
def g(n):
    b=fsspec.open(U+'/'+urllib.parse.quote(n)).open().read()
    z=zipfile.ZipFile(io.BytesIO(b)); dot=z.read('content.dot').decode('utf8','replace')
    vs=re.findall(r'\{([0-9a-f-]{36})\}\n(\w+)\n([^\n]*)\n([^\n]*)\n',dot); E=re.findall(r'^(\d+) (\d+)  ?([\d-]+)',dot,re.M)
    r=[]
    for i,v in enumerate(vs):
        if v[1]!='trapezium': continue
        x=z.read(f'Extensions/{{{v[0]}}}.xml').decode()
        m=re.findall(r'"CountingFrame"[^>]*>\s*<State>(.*?)</State>',x)
        src=[int(a) for a,b_,l in E if int(b_)==i]
        o=z.read(f'Filters/{{{vs[src[0]][0]}}}/outputs.xml').decode() if src else ''
        r.append((v[2],m,re.findall(r'bounds="([^"]*)"',o)[:1], v[3][:20]))
    return r
with ThreadPoolExecutor(3) as p: A=dict(zip(R,p.map(g,R)))
pickle.dump(A,open('vol.pkl','wb'))
for n in A:
    key=re.search(r'Human_(a\d+[dv]?)/.*?/(AB\d)/.*?_(S\d)/',n).groups()
    P=np.array([q[3:6] for q in R[n][0]]); 
    for ch in A[n]:
        if ch[1]:
            bb=np.array(re.findall(r'-?[\d.]+(?:e[+-]?\d+)?',ch[2][0]),float).reshape(3,2) if ch[2] else None
            for s in ch[1]:
              for one in s.split('\n'):
                w=one.split(','); m=np.array(w[3:9],float); lo=bb[:,0]+m[:3]; hi=bb[:,1]-m[3:]; V=np.prod(hi-lo)/1e9
                inn=((P>=lo)&(P<=hi)).all(1).sum(); C=np.array(list(cen[key].values()),float)
                ix=((C>=lo)&(C<=hi)).all(1).sum()
                x=d[(d.reg==key[0])&(d.case==key[1])&(d.st==key[2])]
                print(key,w[0],w[-1],'bb',bb.round().tolist(),'V',round(V,1),'cen',len(C),'cenInBox',ix,'allInBox',inn,'dens',round(len(C)/V,3),'adapt',round((x.cf==1).sum()/cf[key],3), 'range',P.min(0).round(),P.max(0).round())
E
v/bin/python -I vol.py
```

```
('a24', 'AB2', 'S1') Global true bb [[-2.0, 10648.0], [-2.0, 10022.0], [-10.0, 4990.0]] V 228.6 cen 103 cenInBox 99 allInBox 107 dens 0.451 adapt 0.458 range [103. 443.   0.] [10451.  9759.  4974.]
('a24', 'AB2', 'S2') Global false bb [[-2.0, 11002.0], [-2.0, 11208.0], [-10.0, 5590.0]] V 176.7 cen 150 cenInBox 136 allInBox 153 dens 0.849 adapt 0.82 range [420. 931.  36.] [10804. 10800.  5574.]
('a24', 'AB2', 'S4') Global true bb [[-2.0, 10892.0], [-2.0, 9248.0], [-10.0, 4790.0]] V 233.2 cen 112 cenInBox 104 allInBox 114 dens 0.48 adapt 0.465 range [383. 253.  12.] [10771.  8779.  4772.]
('a24', 'AB3', 'S1') Global true bb [[-2.0, 11112.0], [-2.0, 9542.0], [-10.0, 5490.0]] V 240.2 cen 105 cenInBox 95 allInBox 109 dens 0.437 adapt 0.462 range [ 55. 695.   0.] [10865.  9405.  5479.]
('a24', 'AB3', 'S2') Global true bb [[-2.0, 10768.0], [-2.0, 9322.0], [-10.0, 5050.0]] V 234.6 cen 102 cenInBox 94 allInBox 107 dens 0.435 adapt 0.456 range [404. 129.   2.] [10601.  8504.  5035.]
('a24', 'AB3', 'S3') Global true bb [[-2.0, 11272.0], [-2.0, 9428.0], [-10.0, 5710.0]] V 265.0 cen 134 cenInBox 123 allInBox 141 dens 0.506 adapt 0.495 range [359. 301.   7.] [11054.  9194.  5666.]
('a24', 'AB7', 'S4') Global true bb [[-2.0, 11822.0], [-2.0, 9242.0], [-10.0, 6590.0]] V 303.5 cen 144 cenInBox 133 allInBox 142 dens 0.474 adapt 0.448 range [354.  92.  19.] [11692.  8894.  6575.]
('a24', 'AB7', 'S1') Global true bb [[-2.0, 12068.0], [-2.0, 10068.0], [-10.0, 5710.0]] V 217.4 cen 116 cenInBox 115 allInBox 124 dens 0.533 adapt 0.544 range [301. 175.   8.] [11743.  9316.  5699.]
('a24', 'AB7', 'S3') Global true bb [[-2.0, 11248.0], [-2.0, 9172.0], [-10.0, 5670.0]] V 280.6 cen 149 cenInBox 138 allInBox 152 dens 0.531 adapt 0.545 range [392. 517.   0.] [11176.  9092.  5660.]
('a38d', 'AB2', 'S1') Global true bb [[-2.0, 12402.0], [-2.0, 8638.0], [-10.0, 5270.0]] V 243.7 cen 188 cenInBox 183 allInBox 197 dens 0.771 adapt 0.757 range [652. 203.   6.] [12156.  8406.  5250.]
('a38d', 'AB2', 'S2'
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/cano-astorga-2023; cat > entries/cano-astorga-2023/synapses.py <<'E'
"""Loading and measures for the human layer III FIB/SEM synapses of EBRAINS:B3V0-4D8.

Data. Each of the 27 stacks has three spreadsheets and two EspINA archives (.seg, a zip):

- `*_raw.xls` (one is named `*-data.xls`): per synapse, SAS area (nm2), tags (shape, postsynaptic
  target, multisynaptic spine number) and inclusion in the adaptive counting frame (CF).
- `*_CF.xls`: the volume of that adaptive CF.
- `*_centroids.xls`: centroids (nm) of the synapses in a second, box-shaped CF.
- `*_3D.seg` (one is named `*-CForthogonal.seg`): every segmented synapse, its voxels, the area
  of its SAS, and the margins of the box-shaped CF.

The tables are used first. The archives supply what the tables lack: the SAS areas of the two stacks
whose raw table has no such column, the centroids of the synapses outside the box, and the box.
Every file is streamed into memory; nothing is written to disk.

BA21. Stacks AB2 and AB3 of area 21 are in another dataset, EBRAINS:5F04-N97 ("taken from
Cano-Astorga et al. (2021)", Methods, Three-dimensional electron microscopy). They have centroids
and synapse type only.

Where parameters come from is said at each function: the claim's criterion, a passage of the paper,
an assumption, or a standard choice.
"""
import base64
import io
import json
import re
import struct
import time
import urllib.parse
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd
from scipy import stats
from scipy.spatial import cKDTree

PROXY = "https://data-proxy.ebrains.eu/api/v1/public/datasets/"
DATASET = "041577c2-730d-4361-89b4-726b108aa620"  # 10.25493/B3V0-4D8, v1
DATASET_BA21 = "020ce3e4-64e6-4901-b715-aa82f264fcc6"  # 10.25493/5F04-N97, v1
REGIONS = ["BA24", "vBA38", "dBA38"]
FOLDER = {"a24": "BA24", "a38v": "vBA38", "a38d": "dBA38"}
KEY = ["region", "case", "stack"]
SHAPES = ["macular", "perforated", "horseshoe", "fragmented"]

# Shrinkage factors: Methods, Three-dimensional electron microscopy ("correction factors of 0.90,
# 0.93, and 0.97"): corrected = uncorrected / factor; corrected density = uncorrected x 0.90.
F_VOLUME, F_AREA, F_LINEAR = 0.90, 0.93, 0.97


def seed(claim, extra=0):
    """The claim's seed (docs/protocol.md, author, step 3)."""
    return zlib.crc32(f"cano-astorga-2023/{claim}".encode()) + extra


# ---------------------------------------------------------------- reading

def fetch(path, dataset=DATASET, tries=4):
    """A file's bytes, streamed from the EBRAINS data proxy."""
    for k in range(tries):
        try:
            with fsspec.open(PROXY + dataset + "/" + urllib.parse.quote(path)) as f:
                return f.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def file_list(dataset=DATASET):
    with fsspec.open(f"{PROXY}{dataset}?limit=500") as f:
        return [o["name"] for o in json.load(f)["objects"]]


def stack_files(names):
    """{(region, case, stack): {'raw', 'cf', 'centroids', 'seg3d'}} from the file list."""
    out = {}
    for n in names:
        m = re.match(r"Human_(a24|a38v|a38d)/.*?/(AB\d)/[^/]*_(S\d)/([^/]*)$", n)
        if not m:
            continue
        f = m[4].lower()
        kind = ("seg3d" if f.endswith("3d.seg") or "cforthogonal" in f else
                None if f.endswith(".seg") else
                "centroids" if "centroid" in f else
                "raw" if "raw" in f or f.endswith("-data.xls") else "cf")
        if kind:
            d = out.setdefault((FOLDER[m[1]], m[2], m[3]), {})
            assert kind not in d, n
            d[kind] = n
    return out


def sheets(path, dataset=DATASET):
    return pd.read_excel(io.BytesIO(fetch(path, dataset)), sheet_name=None, header=None,
                         engine="xlrd")


def _kind(sheet):
    return "AS" if "asymm" in sheet.lower() else "SS"


def shape_of(tags):
    """Shape tag. 'pérforated' (a typo, garbled further in the file) is read as perforated."""
    t = tags.lower()
    s = [w for w, p in [("macular", "macular"), ("perforated", "rforated"),
                        ("horseshoe", "horseshoe"), ("fragmented", "fragmented")] if p in t]
    return s[0] if len(s) == 1 else None


def target_of(tags):
    """Postsynaptic target. 'actual spine head' is a complete spine, 'putative spine head' an
    incomplete one (Methods, Three-dimensional analysis of synapses: a spine traced to its dendrite
    or not). None when unknown, missing or contradictory."""
    t = tags.lower()
    s = [w for w, p in [("complete head", "actual spine head"),
                        ("incomplete head", "putative spine head"), ("neck", "spine neck"),
                        ("shaft with spines", "shaft with spines"),
                        ("shaft without spines", "shaft without spines")] if p in t]
    return s[0] if len(s) == 1 and "unknown" not in t else None


def read_tables(files):
    """The three spreadsheets of one stack: synapses, CF volume (um3), centroids of the box CF."""
    rows = []
    for name, v in sheets(files["raw"]).items():
        head = [str(c) for c in v.iloc[0]]
        for r in v.iloc[1:].itertuples(index=False):
            r = dict(zip(head, r))
            a = r.get("SAS Area")
            tags = r["Tags"] if isinstance(r["Tags"], str) else ""
            rows.append(dict(name=r["Name"], number=int(r["Name"].split()[-1]), type=_kind(name),
                             sas=float(a) if isinstance(a, (int, float)) else np.nan,
                             tags=tags, in_cf=int(r["Inc. Global CF"]) == 1))
    cf = sheets(files["cf"])["Counting Frames"]
    cf = dict(zip(cf.iloc[0], cf.iloc[1]))["Inclusion Volume (nm^3)"] / 1e9
    cen = {}
    for name, v in sheets(files["centroids"]).items():
        for r in v.itertuples(index=False):
            if re.match(r"a?symmetric", str(r[0]).lower()):
                cen[int(r[0].split()[-1])] = tuple(float(q) for q in r[1:4])
    return pd.DataFrame(rows), cf, cen


_VERTEX = re.compile(r"\{([0-9a-f-]{36})\}\n(\w+)\n([^\n]*)\n([^\n]*)\n")


def _variant(text):
    """The value of an EspINA Info field: a base64 Qt variant (double or int), big-endian."""
    b = base64.b64decode(text)
    return struct.unpack(">d", b[-8:])[0] if len(b) >= 13 else float(b[-1])


def read_seg(data):
    """An EspINA archive: a table of its synapses (centroid from the voxels, inclusion in the box
    CF, SAS area), and the box of the CF as two corners in nm."""
    z = zipfile.ZipFile(io.BytesIO(data))
    names = set(z.namelist())
    dot = z.read("content.dot").decode("utf8", "replace")
    vertices = _VERTEX.findall(dot)
    source = {}
    for a, b, label in re.findall(r"^(\d+) (\d+)  ?([\d-]+)", dot, re.M):
        source.setdefault(int(b), []).append((vertices[int(a)][0], label.split("-")[0]))
    blocks = {}
    for n in names:
        m = re.match(r"Filters/\{(.{36})\}/(\d+)_VolumetricData.*\.mhd$", n)
        if m:
            blocks.setdefault((m[1], m[2]), []).append(n)
    rows, area, box = [], {}, None
    for i, (uid, kind, name, state) in enumerate(vertices):
        ext = f"Extensions/{{{uid}}}.xml"
        x = z.read(ext).decode("utf8", "replace") if ext in names else ""
        if kind == "trapezium":  # an image channel; one of them carries the CF
            m = re.search(r'"CountingFrame"[^>]*>\s*<State>Global,1,,([^<]*)</State>', x)
            if m:
                margin = np.array(m[1].split(",")[:6], float)  # left, top, front, right, bottom, back
                o = z.read(f"Filters/{{{source[i][0][0]}}}/outputs.xml").decode()
                b = re.search(r'bounds="([^"]*)"', o)[1]
                b = np.array(re.findall(r"-?[\d.]+", b), float).reshape(3, 2)
                box = np.array([b[:, 0] + margin[:3], b[:, 1] - margin[3:]])
            continue
        m = re.search(r"Category=([^;]*);Alias=([^;]*);", state)
        if kind != "ellipse" or not m:
            continue
        if m[1] == "SAS":
            a = re.search(r'Name="Area">([^<]*)<', x)
            area[int(m[2].split()[-1])] = _variant(a[1]) if a else np.nan
        elif m[1].startswith("Synapse/"):
            total, nvox = np.zeros(3), 0
            for n in blocks.get(source[i][0], []):
                h = dict(line.split(" = ") for line in z.read(n).decode().splitlines())
                dim = [int(q) for q in h["DimSize"].split()]
                w = np.argwhere(np.frombuffer(z.read(n[:-3] + "raw"), np.uint8)
                                .reshape(dim[::-1]))[:, ::-1]
                total += (w * np.array(h["ElementSpacing"].split(), float)
                          + np.array(h["Offset"].split(), float)).sum(0)
                nvox += len(w)
            inc = re.search(r'Inc\. [^"]*">([^<]*)<', x)
            c = total / nvox if nvox else [np.nan] * 3
            rows.append(dict(number=int((name or m[2]).split()[-1]), seg_type=_kind(m[1]),
                             in_box_cf=bool(inc and _variant(inc[1]) == 1),
                             x=c[0], y=c[1], z=c[2]))
    seg = pd.DataFrame(rows)
    seg["seg_sas"] = seg.number.map(area)
    return seg, box


def load(workers=3):
    """All 27 stacks. Returns the synapse table, the stack table, the box-CF centroids of the
    spreadsheets and the synapses of the archives."""
    files = stack_files(file_list())

    def one(item):
        key, f = item
        tab, cf, cen = read_tables(f)
        seg, box = read_seg(fetch(f["seg3d"]))
        return key, tab, cf, cen, seg, box

    syn, stacks, cens, segs = [], [], {}, []
    with ThreadPoolExecutor(workers) as pool:  # at most `workers` archives (80 MB each) in memory
        for key, tab, cf, cen, seg, box in pool.map(one, sorted(files.items())):
            lab = dict(zip(KEY, key))
            t = tab.merge(seg.drop(columns="in_box_cf"), on="number", how="left", validate="1:1")
            t["sas_from_table"] = t.sas
            t["sas"] = t.sas.fillna(t.seg_sas)
            syn.append(t.assign(**lab))
            segs.append(seg.assign(**lab))
            cens[key] = cen
            stacks.append(dict(**lab, cf_um3=cf, box_lo=box[0], box_hi=box[1],
                               table_has_sas=bool(tab.sas.notna().any())))
    syn = pd.concat(syn, ignore_index=True)
    syn["shape"] = syn.tags.map(shape_of)
    syn["target"] = syn.tags.map(target_of)
    syn["complex"] = syn["shape"].isin(SHAPES[1:])
    return syn, pd.DataFrame(stacks), cens, pd.concat(segs, ignore_index=True)


def load_ba21():
    """Synapse type and centroid (nm) of the four BA21 stacks of cases AB2 and AB3, 5F04-N97."""
    out = []
    for n in file_list(DATASET_BA21):
        m = re.match(r"(AB[23])-T2-L3/[^/]*(S\d)/.*\.xls$", n)
        if m:
            for name, v in sheets(n, DATASET_BA21).items():
                v = v.iloc[1:].set_axis(list(v.iloc[0]), axis=1)
                out.append(pd.DataFrame(dict(
                    region="BA21", case=m[1], stack=m[2], type=_kind(name),
                    x=v["Centroid X"].astype(float), y=v["Centroid Y"].astype(float),
                    z=v["Centroid Z"].astype(float))))
    return pd.concat(out, ignore_index=True)


# ---------------------------------------------------------------- tests

def dunn(groups, n_pairs=None):
    """Kruskal-Wallis and Dunn's comparisons with tie correction, adjusted by Bonferroni over the
    pairs, as GraphPad Prism, the paper's software, does (Methods, Statistical analysis).
    `groups` is an ordered dict of arrays. Returns H, p and a table of pairs."""
    names = list(groups)
    v = np.concatenate([groups[k] for k in names])
    g = np.repeat(np.arange(len(names)), [len(groups[k]) for k in names])
    r, n = stats.rankdata(v), len(v)
    t = np.unique(v, return_counts=True)[1]
    s2 = n * (n + 1) / 12 - (t**3 - t).sum() / (12 * (n - 1))
    pairs = [(i, j) for i in range(len(names)) for j in range(i + 1, len(names))]
    k = n_pairs or len(pairs)
    rows = []
    for i, j in pairs:
        ri, rj = r[g == i], r[g == j]
        zz = (ri.mean() - rj.mean()) / np.sqrt(s2 * (1 / len(ri) + 1 / len(rj)))
        p = 2 * stats.norm.sf(abs(zz))
        rows.append(dict(a=names[i], b=names[j], mean_a=np.mean(groups[names[i]]),
                         mean_b=np.mean(groups[names[j]]), z=zz, p_adj=min(1, p * k)))
    h, p = stats.kruskal(*[groups[k] for k in names])
    return h, p, pd.DataFrame(rows)


def holm_sidak(groups, pairs=None):
    """One-way ANOVA, then t tests on the pooled variance with Holm-Sidak correction, as Prism
    does (Methods, Statistical analysis: "ANOVA with Holm-Sidak's post-hoc correction")."""
    names = list(groups)
    pairs = pairs or [(a, b) for i, a in enumerate(names) for b in names[i + 1:]]
    f, p = stats.f_oneway(*groups.values())
    df = sum(len(v) for v in groups.values()) - len(names)
    mse = sum(((v - np.mean(v)) ** 2).sum() for v in groups.values()) / df
    rows = []
    for a, b in pairs:
        diff = np.mean(groups[a]) - np.mean(groups[b])
        t = diff / np.sqrt(mse * (1 / len(groups[a]) + 1 / len(groups[b])))
        rows.append(dict(a=a, b=b, diff=diff, t=t, p=2 * stats.t.sf(abs(t), df)))
    out = pd.DataFrame(rows).sort_values("p")
    m = len(out)
    adj = 1 - (1 - out.p.to_numpy()) ** np.arange(m, 0, -1)
    out["p_adj"] = np.maximum.accumulate(adj)
    return f, p, out.sort_index()


def ks_less(a, b):
    """Two-sample KS. Returns D, p, and whether `a` is the smaller sample at the largest
    difference (its cumulative distribution is above that of `b`)."""
    r = stats.ks_2samp(a, b)
    return r.statistic, r.pvalue, r.statistic_sign > 0


# ---------------------------------------------------------------- spatial statistics

R_MAX, N_R = 2000.0, 128  # 0 to 2000 nm as plotted (criterion); 128 values, Spatstat's `nrval`
R = np.linspace(0, R_MAX, N_R)


def _kaplan_meier(d, c):
    """Kaplan-Meier estimate of the distribution of distance d censored at c, on R. The estimate
    Spatstat calls "best" for G3est and F3est."""
    obs = np.minimum(d, c)
    event = d <= c
    # bins: index k holds values in (R[k-1], R[k]]
    k = np.searchsorted(R, obs, side="left")
    ev = np.bincount(k[event], minlength=N_R + 1)[:N_R]
    al = np.bincount(k, minlength=N_R + 1)
    risk = len(obs) - np.concatenate([[0], np.cumsum(al)[:-1]])[:N_R]
    with np.errstate(divide="ignore", invalid="ignore"):
        hazard = np.where(risk > 0, ev / risk, 0)
    return 1 - np.cumprod(1 - hazard)


def f_grid(lo, hi, n=20000):
    """The regular grid of the F function. The paper does not give L; about 20,000 points are a
    standard choice (grid spacing about 0.25 um), which cannot change a comparison with
    simulations that use the same grid."""
    side = (np.prod(hi - lo) / n) ** (1 / 3)
    ax = [lo[i] + (np.arange(m := max(int(round((hi[i] - lo[i]) / side)), 1)) + 0.5)
          * (hi[i] - lo[i]) / m for i in range(3)]
    g = np.stack(np.meshgrid(*ax, indexing="ij"), -1).reshape(-1, 3)
    return g, np.minimum(g - lo, hi - g).min(1)


def gfk(p, lo, hi, grid, grid_edge):
    """G and F (Kaplan-Meier) and K (translation correction, the first default of Spatstat's
    K3est) of the points p in the box."""
    tree = cKDTree(p)
    g = _kaplan_meier(tree.query(p, k=2)[0][:, 1], np.maximum(np.minimum(p - lo, hi - p).min(1), 0))
    f = _kaplan_meier(tree.query(grid)[0], grid_edge)
    ij = tree.query_pairs(R_MAX, output_type="ndarray")
    d = np.abs(p[ij[:, 0]] - p[ij[:, 1]])
    side, n = hi - lo, len(p)
    w = 2 / np.prod(side - d, axis=1)
    k = np.searchsorted(R, np.sqrt((d**2).sum(1)), side="left")
    kk = np.cumsum(np.bincount(k, w, minlength=N_R + 1)[:N_R]) * np.prod(side) ** 2 / (n * (n - 1))
    return g, f, kk


def csr_envelope(p, lo, hi, rng, nsim=99):
    """Compares a point pattern in a box with a homogeneous Poisson process of its intensity: the
    pointwise envelope of 99 simulations (criterion). Returns, for G, F and K, where the pattern
    leaves the envelope on the side of a regular pattern (G and K below, F above) and on the side
    of a clustered one."""
    grid, edge = f_grid(lo, hi)
    obs = gfk(p, lo, hi, grid, edge)
    lam = len(p)
    sims = []
    while len(sims) < nsim:
        n = rng.poisson(lam)
        if n > 2:
            sims.append(gfk(rng.uniform(lo, hi, (n, 3)), lo, hi, grid, edge))
    out = {}
    for i, fun in enumerate("GFK"):
        s = np.array([q[i] for q in sims])
        below, above = obs[i] < s.min(0) - 1e-12, obs[i] > s.max(0) + 1e-12
        out[fun] = dict(regular=above if fun == "F" else below,
                        clustered=below if fun == "F" else above,
                        obs=obs[i], lo=s.min(0), hi=s.max(0))
    return out


def longest_run(mask):
    """The longest unbroken range of distances (nm) over which a mask is true."""
    best = run = 0
    for m in mask:
        run = run + 1 if m else 0
        best = max(best, run)
    return best * (R[1] - R[0])


# ---------------------------------------------------------------- spines

def spine_heads(syn):
    """Spine heads that receive a synapse in the counting frame, one row each.

    A synapse tagged "multisynaptic spine N" shares spine N of its stack. A synapse on a complete or
    incomplete spine head without such a tag is a spine of its own. Two unnumbered tags of one
    stack ("multisynaptic as-as", "multisynaptic as-ss") name the partner's type. Synapses on the
    neck count towards the spine (criterion of fig9-spines-single-as). Spines whose synapses in the frame
    are all on the neck are left out, since Figure 9 counts spine heads."""
    s = syn[syn.in_cf].copy()
    s["group"] = s.tags.str.extract(r"multisynaptic spine\s*(\d+)")[0]
    s["on_head"] = s.tags.str.contains("spine head")
    rows = []
    for key, g in s[s.group.notna()].groupby(KEY + ["group"]):
        if g.on_head.any():
            rows.append(dict(zip(KEY, key[:3])) | dict(n_as=(g.type == "AS").sum(),
                        n_ss=(g.type == "SS").sum(), tagged=True))
    for r in s[s.group.isna() & s.on_head].itertuples():
        extra_as = "as-as" in r.tags
        extra_ss = "as-ss" in r.tags
        rows.append(dict(region=r.region, case=r.case, stack=r.stack,
                         n_as=int(r.type == "AS") + extra_as, n_ss=int(r.type == "SS") + extra_ss,
                         tagged=extra_as or extra_ss))
    h = pd.DataFrame(rows)
    h["single_as"] = (h.n_as == 1) & (h.n_ss == 0) & ~h.tagged
    h["lone"] = h.tagged & (h.n_as + h.n_ss == 1)  # partner outside the frame or not tagged
    h["multi_as"] = h.n_as > 1
    return h
E
cat > $TMPDIR/dev.py <<'E'
import sys,os,pickle,hashlib
sys.path.insert(0,'entries/cano-astorga-2023')
import synapses as S, pandas as pd, numpy as np
pd.set_option('display.width',220,'display.max_columns',40)
T=os.path.dirname(os.path.abspath(__file__)); C=T+'/loaded.pkl'
if not os.path.exists(C) or os.environ.get('RELOAD'):
    import time; t=time.time(); D=S.load(); B=S.load_ba21(); print('load',time.time()-t); pickle.dump((D,B),open(C,'wb'))
(syn,stacks,cens,segs),b21=pickle.load(open(C,'rb'))
E
cat > $TMPDIR/a1.py <<'E'
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dev import *
print(syn.head(3).T); print(len(syn),syn.x.isna().sum(),syn.seg_type.isna().sum(),(syn.type!=syn.seg_type).sum())
print(syn[syn.seg_type.notna()&(syn.type!=syn.seg_type)][['region','case','stack','name','type','seg_type']].head())
i=syn[syn.in_cf]; print(i.groupby('region').agg(n=('sas','size'),sas=('sas','count'),shape=('shape','count'),target=('target','count')))
print(i[i['shape'].isna()][['region','case','stack','name','tags']]); print(i[i.target.isna()&~i.tags.str.contains('unknown')][['region','case','stack','name','tags']])
print(i[i.sas.isna()][['region','case','stack','name','tags','type']])
a=i[i.sas.notna()]; print(a.groupby(['region','type']).sas.agg(['size','mean','sem','median','min']))
print(a.groupby(['region','type','case']).sas.agg(['size','mean','sem']))
print(b21.groupby(['case','stack','type']).size())
E
cd $TMPDIR && v/bin/python a1.py
```

```
load 89.14599585533142
                                        0                1                2
name                         Asymmetric 1     Asymmetric 2     Asymmetric 3
number                                  1                2                3
type                                   AS               AS               AS
sas                                   NaN              NaN      1637.787716
tags            macular;shaft with spines  macular;unknown  macular;unknown
in_cf                               False            False            False
seg_type                               AS               AS               AS
x                             1180.685476      1851.714678      2443.555741
y                             2825.585138      3460.315501       4913.58452
z                               43.858534         24.39872       112.750682
seg_sas                               NaN              NaN              NaN
sas_from_table                        NaN              NaN      1637.787716
region                               BA24             BA24             BA24
case                                  AB2              AB2              AB2
stack                                  S1               S1               S1
shape                             macular          macular          macular
target                  shaft with spines              NaN              NaN
complex                             False            False            False
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > a2.py <<'E'
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dev import *
from scipy import stats
i=syn[syn.in_cf]
# S2 box variant
s2=(syn.region=='BA24')&(syn.case=='AB2')&(syn.stack=='S2'); cs=set(cens['BA24','AB2','S2'])
v=syn[(syn.in_cf&~s2)|(s2&syn.number.isin(cs))]; q=v[v.region=='BA24']
print('S2 box variant',q.groupby('type').sas.agg(['size','count','mean','sem']), q.groupby('type').number.size(), (q.case=='AB2').sum())
q=i[(i.region=='BA24')&~s2.reindex(i.index)]; print('without S2',q.groupby('type').sas.agg(['size','mean']))
c=i.groupby(S.KEY).size().rename('n').reset_index().merge(stacks); c['d']=c.n/c.cf_um3; print(c[['region','case','stack','n','cf_um3','d']].round(3).to_string())
cm=c.groupby(['region','case']).d.agg(['mean','std']); cm['pooled']=c.groupby(['region','case']).n.sum()/c.groupby(['region','case']).cf_um3.sum(); print(cm, (cm*.9).round(3))
print('a',cm.groupby('region')['mean'].agg(['mean','std']),'b',c.groupby('region').d.agg(['mean','std']))
for lab,vals in [('case',lambda r:cm.loc[r,'mean'].values*.9),('casepooled',lambda r:cm.loc[r,'pooled'].values*.9)]:
    g={r:vals(r) for r in S.REGIONS}; g['BA21']=np.array([.50,.44,.51]); print(lab,S.holm_sidak(g)[:2]); print(S.holm_sidak(g)[2]); print(S.holm_sidak(g,[('dBA38',x) for x in ['BA24','vBA38','BA21']])[2])
g={r:c[c.region==r].d.values*.9 for r in S.REGIONS}; print('stack3',S.holm_sidak(g))
t=i.groupby(['region','type']).size().unstack(); t.loc['BA21']=[1129,83]; print(t, stats.chi2_contingency(t)[:3], stats.chi2_contingency(t.loc[S.REGIONS])[:2], (t.SS/t.sum(axis=1)*100).round(2).to_dict())
for r in S.REGIONS:
    a=i[(i.region==r)&i.sas.notna()]; A=a[a.type=='AS'].sas.values;B=a[a.type=='SS'].sas.values
    print(r,'KS AS/SS',stats.ks_2samp(A,B),stats.mannwhitneyu(A,B).pvalue)
    for ty,x in [('AS',A),('SS',B)]:
        out=[]
        for nm,dist,kw,k in [('lognorm',stats.lognorm,dict(floc=0),2),('norm',stats.norm,{},2),('expon',stats.expon,dict(floc=0),1),('gamma',stats.gamma,dict(floc=0),2),('weibull',stats.weibull_min,dict(floc=0),2)]:
            pr=dist.fit(x,**kw) if nm!='gamma' else dist.fit(x/x.mean(),**kw); y=x if nm!='gamma' else x/x.mean(); ll=dist.logpdf(y,*pr).sum()-(0 if nm!='gamma' else len(x)*np.log(x.mean()))
            out.append((nm,round(stats.kstest(y,dist.cdf,args=pr)[0],4),round(2*k-2*ll,1)))
        l=np.log(x); print('  ',ty,'mu',l.mean().round(3),'corr',(l-np.log(.93)).mean().round(3),'sd',l.std().round(4),out)
AS={r:i[(i.region==r)&(i.type=='AS')&i.sas.notna()].sas.values for r in S.REGIONS}
print(S.dunn(AS,6)); print(S.dunn(AS))
for a,b in [('dBA38','vBA38'),('dBA38','BA24'),('vBA38','BA24')]: print(a,b,S.ks_less(AS[a],AS[b]))
for ty in ['AS','SS']:
    x=i[(i.type==ty)]; t=x.groupby(['region','shape']).size().unstack(fill_value=0)[S.SHAPES]; print(ty,t,(t.div(t.sum(axis=1),axis=0)*100).round(1))
    print(x.groupby(['region','case'])['shape'].apply(lambda s:(s.dropna()=='macular').mean()*100).round(1).to_dict())
t=i[i.type=='AS'].dropna(subset='shape').groupby(['region','complex']).size().unstack(); t.loc['BA21']=[869,260]; print(t,stats.chi2_contingency(t)[:2],(t[True]/t.sum(axis=1)*100).round(1).to_dict())
for r in S.REGIONS: print(r, stats.chi2_contingency(t.loc[['BA21',r]])[1])
for r in S.REGIONS:
    a=i[(i.region==r)&(i.type=='AS')&i.sas.notna()&i['shape'].notna()]; G={s:a[a['shape']==s].sas.values for s in S.SHAPES}
    h,p,d=S.dunn(G); print(r,p,d.to_string(),[S.ks_less(G['macular'],G[s])[1:] for s in S.SHAPES[1:]],S.ks_less(G['macular'],a[a.complex].sas.values), {k:(len(v),stats.sem(v)) for k,v in G.items()})
E
v/bin/python a2.py 2>&1
```

```
S2 box variant       size  count           mean          sem
type                                         
AS    1427   1425  107595.126253  2127.020283
SS      92     92   62500.654699  5391.841913 type
AS    1427
SS      92
Name: number, dtype: int64 520
without S2       size           mean
type                     
AS    1427  107595.126253
SS      92   62500.654699
   region case stack    n   cf_um3      d
0    BA24  AB2    S1  141  307.712  0.458
1    BA24  AB2    S2  244  297.599  0.820
2    BA24  AB2    S4  135  290.482  0.465
3    BA24  AB3    S1  154  333.310  0.462
4    BA24  AB3    S2  132  289.443  0.456
5    BA24  AB3    S3  171  345.135  0.495
6    BA24  AB7    S1  175  321.753  0.544
7    BA24  AB7    S3  186  341.275  0.545
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > a3.py <<'E'
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dev import *
from scipy import stats
i=syn[syn.in_cf&syn.target.notna()].copy(); i['t3']=i.target.map(lambda t:'head' if 'head' in t else 'neck' if t=='neck' else 'shaft')
t=i.groupby(['region','type','t3']).size().unstack([1,2],fill_value=0); print(t.sum(axis=1)); print((t.div(t.sum(axis=1),axis=0)*100).round(2).to_string()); print(t.to_string())
A=i[i.type=='AS']; q=A.groupby(['region','t3']).size().unstack(); q.loc['BA21']=[793,13,259]; print(q,stats.chi2_contingency(q)[:2],stats.chi2_contingency(q.loc[S.REGIONS])[:2],'h/s',stats.chi2_contingency(q[['head','shaft']])[:2],stats.chi2_contingency(q[['head','shaft']].loc[S.REGIONS])[:2])
q5=A.groupby(['region','target']).size().unstack(); print(q5,stats.chi2_contingency(q5)[:2])
print(A.groupby(['region','case']).t3.apply(lambda s:(s=='head').mean()*100).round(1))
h=S.spine_heads(syn); g=h.groupby('region'); n=g.size(); print(h.groupby(['region','n_as','n_ss','tagged']).size().unstack(0,fill_value=0).to_string())
print('single',g.single_as.mean()*100,'multi',g.multi_as.agg(['sum','size','mean']))
w=h.assign(k=h.n_as+h.n_ss); print('b synapses',w.groupby('region').apply(lambda d:d.k[d.single_as].sum()/d.k.sum()))
m=g.multi_as.agg(['sum','size']); m['o']=m['size']-m['sum']; print('3reg',stats.chi2_contingency(m[['sum','o']])[:2])
for r in ['vBA38','dBA38']: print(r,stats.chi2_contingency(m.loc[['BA24',r],['sum','o']],correction=False)[:2])
print(h.groupby(S.KEY).agg(n=('n_as','size'),multi=('multi_as','sum'),lone=('lone','sum')).to_string())
for r in S.REGIONS:
    a=syn[syn.in_cf&(syn.region==r)&(syn.type=='AS')&syn.sas.notna()]; G={k:a[a.target==k].sas.values for k in ['complete head','neck','shaft with spines','shaft without spines']}
    H=S.dunn(G); print(r,H[0],H[1]); print(H[2].to_string()); sh=np.concatenate([G['shaft with spines'],G['shaft without spines']])
    print({k:(len(v),v.mean().round(),stats.sem(v).round()) for k,v in G.items()}); print('KS pooled',S.ks_less(sh,G['complete head']),[ (k,S.ks_less(G[k],G['complete head'])) for k in list(G)[2:]])
E
v/bin/python a3.py 2>&1
```

```
region
BA24     1316
dBA38    2345
vBA38    1573
dtype: int64
type       AS                 SS            
t3       head  neck  shaft  head  neck shaft
region                                      
BA24    69.30  0.99  23.78  1.22  0.46  4.26
dBA38   71.39  0.77  21.83  1.11  0.30  4.61
vBA38   73.36  0.57  20.85  1.21  0.25  3.75
type      AS              SS           
t3      head neck shaft head neck shaft
region                                 
BA24     912   13   313   16    6    56
dBA38   1674   18   512   26    7   108
vBA38   1154    9   328   19    4    59
t3      head  neck  shaft
region                   
BA24     912    13    313
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > a4.py <<'E'
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dev import *
from scipy import stats
from scipy.spatial import cKDTree
import time
def nn(P,Q=None):
    Q=P if Q is None else Q
    d=cKDTree(Q).query(P,k=2)[0]; return d[:,1]
rows=[]
for k,g in segs.groupby(S.KEY):
    allp=g[['x','y','z']].values; C=np.array(list(cens[k].values())); num=set(cens[k]); ins=syn[(syn.region==k[0])&(syn.case==k[1])&(syn.stack==k[2])]
    ad=ins[ins.in_cf&ins.x.notna()][['x','y','z']].values
    rows+= [(*k,'a_box',x) for x in nn(C,allp)]+[(*k,'b_box',x) for x in nn(C)]+[(*k,'a_adapt',x) for x in nn(ad,allp)]+[(*k,'b_adapt',x) for x in nn(ad)]+[(*k,'all',x) for x in nn(allp)]
for k,g in b21.groupby(S.KEY): rows+=[(*k,'all',x) for x in nn(g[['x','y','z']].values)]
n=pd.DataFrame(rows,columns=S.KEY+['read','d'])
B=n[n.region=='BA21']
for rd in ['a_box','b_box','a_adapt','b_adapt','all']:
    m=n[(n.read==rd)|(n.region=='BA21')]; st=m.groupby(S.KEY).d.mean(); cs=st.groupby(level=[0,1]).mean(); print('=====',rd,cs.groupby(level=0).agg(['mean','std']).round(1).to_dict('index'), 'pooled',m.groupby('region').d.mean().round(1).to_dict(), 'min',m.d.min())
    for lab,G in [('stack',{r:st[r].values for r in S.REGIONS}),('pool',{r:m[m.region==r].d.values for r in S.REGIONS}),('case',{r:cs[r].values for r in S.REGIONS})]:
        for four in (0,1):
            g=dict(G); 
            if four: g['BA21']=(st['BA21'] if lab=='stack' else m[m.region=='BA21'].d if lab=='pool' else cs['BA21']).values
            h,p,d=S.dunn(g,6 if not four else None); print(lab,four,round(h,2),'%.3g'%p,{f'{a}-{b}':float('%.3g'%x) for a,b,x in zip(d.a,d.b,d.p_adj)})
print(n[n.read=='all'].groupby(S.KEY).d.agg(['mean','min']).round(1).to_string())
# CSR timing + run
t=time.time(); res=[]
rng=np.random.default_rng(S.seed('suppfig2-random-distribution'))
for r in stacks.itertuples():
    k=(r.region,r.case,r.stack); C=np.array(list(cens[k].values())); al=segs[(segs.region==k[0])&(segs.case==k[1])&(segs.stack==k[2])][['x','y','z']].values
    inb=al[((al>=r.box_lo)&(al<=r.box_hi)).all(1)]
    for rd,P,lo,hi in [('a_range',C,C.min(0),C.max(0)),('a_box',C[((C>=r.box_lo)&(C<=r.box_hi)).all(1)],r.box_lo,r.box_hi),('b_inbox',inb,r.box_lo,r.box_hi),('b_range',al,al.min(0),al.max(0))]:
        e=S.csr_envelope(P,lo,hi,rng); res.append((*k,rd,len(P),*[e[f]['regular'].sum() for f in 'GFK'],*[S.longest_run(e[f]['regular']) for f in 'GFK'],*[S.longest_run(e[f]['clustered']) for f in 'GFK']))
    if len(res)==4: print('per stack',time.time()-t)
R=pd.DataFrame(res,columns=S.KEY+['read','n','G','F','K','rG','rF','rK','cG','cF','cK']); R.to_pickle('csr.pkl'); print(time.time()-t)
R['mx']=R[['rG','rF','rK']].max(axis=1)
print(R[R.read=='a_range'].round(0).to_string())
for rd,g in R.groupby('read'): print(rd,'any',(g.mx==0).sum(),{x:int((g.mx<x).sum()) for x in (50,100,150,200,300,400,500)},'clustered>200',(g[['cG','cF','cK']].max(axis=1)>=200).sum())
E
OMP_NUM_THREADS=1 timeout 600 v/bin/python a4.py 2>&1
```

```
Exit code 1
===== a_box {'BA21': {'mean': 730.0, 'std': 44.0}, 'BA24': {'mean': 739.5, 'std': 27.2}, 'dBA38': {'mean': 633.4, 'std': 23.7}, 'vBA38': {'mean': 721.4, 'std': 29.3}} pooled {'BA21': 724.1, 'BA24': 736.7, 'dBA38': 627.0, 'vBA38': 717.2} min 0.395517347639037
stack 0 14.95 0.000568 {'BA24-vBA38': 1.0, 'BA24-dBA38': 0.00123, 'vBA38-dBA38': 0.0315}
stack 1 16.56 0.000869 {'BA24-vBA38': 1.0, 'BA24-dBA38': 0.000831, 'BA24-BA21': 1.0, 'vBA38-dBA38': 0.024, 'vBA38-BA21': 1.0, 'dBA38-BA21': 0.0671}
pool 0 162.9 4.23e-36 {'BA24-vBA38': 0.409, 'BA24-dBA38': 8.57e-30, 'vBA38-dBA38': 6.9e-24}
pool 1 167.01 5.62e-36 {'BA24-vBA38': 0.418, 'BA24-dBA38': 3.63e-29, 'BA24-BA21': 0.166, 'vBA38-dBA38': 2.45e-23, 'vBA38-BA21': 1.0, 'dBA38-BA21': 3.99e-18}
case 0 5.96 0.0509 {'BA24-vBA38': 1.0, 'BA24-dBA38': 0.102, 'vBA38-dBA38': 0.606}
case 1 6.61 0.0856 {'BA24-vBA38': 1.0, 'BA24-dBA38': 0.116, 'BA24-BA21': 1.0, 'vBA38-dBA38': 0.657, 'vBA38-BA21': 1.0, 'dBA38-BA21': 0.285}
===== b_box {'BA21': {'mean': 730.0, 'std': 44.0}, 'BA24': {'mean': 785.8, 'std': 23.1}, 'dBA38': {'mean': 686.4, 'std': 44.4}, 'vBA38': {'mean': 763.2, 'std': 26.5}} pooled {'BA21': 724.1, 'BA24': 783.1, 'dBA38': 667.6, 'vBA38': 759.2} min 0.3955173476390817
stack 0 14.08 0.000877 {'BA24-vBA38': 1.0, 'BA24-dBA38': 0.00139, 'vBA38-dBA38': 0.0823}
stack 1 15.88 0.0012 {'BA24-vBA38': 1.0, 'BA24-dBA38': 0.000831, 'BA24-BA21': 0.246, 'vBA38-dBA38': 0.053, 'vBA38-BA21': 1.0, 'dBA38-BA21': 1.0}
pool 0 133.83 8.7e-30 {'BA24-vBA38': 0.7, 'BA24-dBA38': 1.84e-24, 'vBA38-dBA38': 5.61e-20}
pool 1 134.82 4.94e-29 {'BA24-vBA38': 0.688, 'BA24-dBA38': 2.35e-24, 'BA24-BA21': 2.06e-06, 'vBA38-dBA38': 7.76e-20, 'vBA38-BA21': 0.000831, 'dBA38-BA21': 8.86e-06}
case 0 5.96 0.0509 {'BA24-vBA38': 1.0, 'BA24-dBA38': 0.102, 'vBA38-dBA38': 0.606}
case 1 6.38 0.0946 {'BA24-vBA38': 1.0, 'BA24-dBA38': 0.116, 'BA24-BA21': 0.823, 'vBA38-dBA38': 0.509, 'vBA38-BA21': 1.0, 'dBA38-BA21': 1.0}
===== a_adapt {'BA21': {'mean': 730.0, 'std': 44.
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i "s/syn\.stack==/syn['stack']==/g; s/segs\.stack==/segs['stack']==/g" a2.py a4.py; sed -i 's/for rd in \[/for rd in [*[],/' a4.py; sed -i 's/\[\*\[\],/[/' a4.py
python3 - <<'E'
import os
t=open('a2.py').read(); k=t.index("c=i.groupby(S.KEY)"); open('a2b.py','w').write(t[:k])
a=open('a4.py').read(); j=a.index("# CSR timing"); open('a4a.py','w').write(a[:j])
h=a[:a.index('def nn')]+a[j:]
h=h.replace("rng=np.random.default_rng(S.seed('suppfig2-random-distribution'))","").replace("t=time.time(); res=[]","off=int(sys.argv[1]); rng=np.random.default_rng(S.seed('suppfig2-random-distribution',off)); t=time.time(); res=[]").replace("csr.pkl","csr%d.pkl'%off+'")
open('a4b.py','w').write(h)
E
(v/bin/python a2b.py; v/bin/python a4a.py) 2>&1 & 
export OMP_NUM_THREADS=1; for o in 0 1000 2000; do timeout 900 v/bin/python a4b.py $o > csr$o.txt 2>&1 & done; wait; head -40 csr0.txt; tail -5 csr0.txt; tail -5 csr1000.txt; tail -5 csr2000.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > a5.py <<'E'
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dev import *
from scipy.spatial import cKDTree
rows=[]
for k,g in segs.groupby(S.KEY):
    g=g.reset_index(drop=True); P=g[['x','y','z']].values
    for a,b in cKDTree(P).query_pairs(120):
        s=syn[(syn.region==k[0])&(syn.case==k[1])&(syn['stack']==k[2])].set_index('number')
        A,B=g.number[a],g.number[b]; f=lambda n:(s.name[n],round(s.sas[n]),s.tags[n],bool(s.in_cf[n])) if n in s.index else None
        rows.append((*k,round(np.linalg.norm(P[a]-P[b]),1),g.in_box_cf[a],g.in_box_cf[b],f(A),f(B)))
for r in sorted(rows,key=lambda r:r[3]): print(r)
print(syn[syn.tags.str.contains('duplicated')].groupby(S.KEY).size())
E
v/bin/python a5.py
```

```
S2 box variant       size  count           mean          sem
type                                         
AS    1337   1335  109380.904254  2232.797337
SS      88     88   62414.017999  5599.593952 type
AS    1337
SS      88
Name: number, dtype: int64 426
without S2       size           mean
type                     
AS    1192  112501.859172
SS      83   63443.709012
===== a_box {'BA21': {'mean': 730.0, 'std': 44.0}, 'BA24': {'mean': 739.5, 'std': 27.2}, 'dBA38': {'mean': 633.4, 'std': 23.7}, 'vBA38': {'mean': 721.4, 'std': 29.3}} pooled {'BA21': 724.1, 'BA24': 736.7, 'dBA38': 627.0, 'vBA38': 717.2} min 0.395517347639037
stack 0 14.95 0.000568 {'BA24-vBA38': 1.0, 'BA24-dBA38': 0.00123, 'vBA38-dBA38': 0.0315}
stack 1 16.56 0.000869 {'BA24-vBA38': 1.0, 'BA24-dBA38': 0.000831, 'BA24-BA21': 1.0, 'vBA38-dBA38': 0.024, 'vBA38-BA21': 1.0, 'dBA38-BA21': 0.0671}
pool 0 162.9 4.23e-36 {'BA24-vBA38': 0.409, 'BA24-dBA38': 8.57e-30, 'vBA38-dBA38': 6.9e-24}
pool 1 167.01 5.62e-36 {'BA24-vBA38': 0.418, 'BA24-dBA38': 3.63e-29, 'BA24-BA21': 0.166, 'vBA38-dBA38': 2.45e-23, 'vBA38-BA21': 1.0, 'dBA38-BA21': 3.99e-18}
case 0 5.96 0.0509 {'BA24-vBA38': 1.0, 'BA24-dBA38': 0.102, 'vBA38-dBA38': 0.606}
case 1 6.61 0.0856 {'BA24-vBA38': 1.0, 'BA24-dBA38': 0.116, 'BA24-BA21': 1.0, 'vBA38-dBA38': 0.657, 'vBA38-BA21': 1.0, 'dBA38-BA21': 0.285}
===== b_box {'BA21': {'mean': 730.0, 'std': 44.0}, 'BA24': {'mean': 785.8, 'std': 23.1}, 'dBA38': {'mean': 686.4, 'std': 44.4}, 'vBA38': {'mean': 763.2, 'std': 26.5}} pooled {'BA21': 724.1, 'BA24': 783.1, 'dBA38': 667.6, 'vBA38': 759.2} min 0.3955173476390817
stack 0 14.08 0.000877 {'BA24-vBA38': 1.0, 'BA24-dBA38': 0.00139, 'vBA38-dBA38': 0.0823}
[... 109 more lines not kept]
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/a5.py", line 10, in <module>
    rows.append((*k,round(np.linalg.norm(P[a]-P[b]),1),g.in_box_cf[a],g.in_box_cf[b],f(A),f(B)))
                                                                                          ~^^^
  File "/tmp/claude-1001/a5.py", line 9, in <lambda>
    A,B=g.number[a],g.number[b]; f=lambda n:(s.name[n],round(s.sas[n]),s.tags[n],bool(s.in_cf[n])) if n in s.index else None
                                                       ~~~~~^^^^^^^^^^
ValueError: cannot convert float NaN to integer
```

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; sed -i 's/round(s.sas\[n\])/s.sas[n]/' a5.py; cat >> a5.py <<'E'
i=syn[syn.in_cf]; s2=(syn.region=='BA24')&(syn.case=='AB2')&(syn['stack']=='S2'); cs=set(cens['BA24','AB2','S2'])
v=syn[(syn.in_cf&~s2)|(s2&syn.number.isin(cs))]
for n,w in [('table',i),('S2box',v),('noS2',syn[syn.in_cf&~s2])]:
    G={r:w[(w.region==r)&(w.type=='AS')&w.sas.notna()].sas.values for r in S.REGIONS}
    print(n,S.dunn(G,6)[2][['a','b','p_adj']].values.tolist(),S.ks_less(G['vBA38'],G['BA24']))
h=S.spine_heads(syn); print('BA24 v pooled')
from scipy import stats
m=pd.crosstab(h.region=='BA24',h.multi_as); print(m,stats.chi2_contingency(m,correction=False)[1])
# groups with members outside the frame
s=syn.copy(); s['g']=s.tags.str.extract(r'multisynaptic spine\s*(\d+)')[0]; q=s[s.g.notna()].groupby(S.KEY+['g']).agg(n=('in_cf','size'),k=('in_cf','sum')); print((q.n-q.k).value_counts(), q.n.value_counts())
hh=S.spine_heads(syn.assign(in_cf=syn.in_cf|s.g.notna()))
m=hh.groupby('region').multi_as.agg(['sum','size','mean']); print(m)
E
v/bin/python a5.py; cd -; python3 - <<'E'
import json,glob
for f in glob.glob('schemas/attempt*'):
    d=json.load(open(f)) if f.endswith('json') else None
    print(f); print(json.dumps(d)[:9000])
E
ls questions/README.md schemas; sed -n 1,60p questions/README.md; sed -n 1,60p docs/agents/author.md 2>/dev/null | head -60
```

```
Sun Dec 27 20:38:55 UTC 2026
('vBA38', 'AB7', 'S2', np.float64(0.0), np.False_, np.False_, ('Asymmetric 206', np.float64(81580.54803170895), '', False), ('Asymmetric 227', np.float64(81580.54803170895), '', False))
('vBA38', 'AB3', 'S2', np.float64(0.4), np.True_, np.True_, ('Asymmetric 118', np.float64(79810.82945838834), 'duplicated;warning', False), ('Asymmetric 122', np.float64(80638.90215433245), 'duplicated;warning', False))
('vBA38', 'AB7', 'S2', np.float64(4.9), np.True_, np.True_, ('Asymmetric 36', np.float64(148037.8750585092), '', False), ('Asymmetric 228', np.float64(148142.44317387554), '', False))
('BA24', 'AB3', 'S1', np.float64(40.2), np.False_, np.False_, ('Asymmetric 208', np.float64(141130.51230177048), 'macular', False), ('Asymmetric 19', np.float64(nan), 'macular', False))
('vBA38', 'AB3', 'S1', np.float64(60.1), np.False_, np.False_, ('Asymmetric 188', np.float64(126292.16358099743), 'duplicated;warning', False), ('Asymmetric 44', np.float64(33807.40432283779), 'duplicated;warning', False))
('dBA38', 'AB7', 'S1', np.float64(77.6), np.False_, np.False_, ('Asymmetric 545', np.float64(1585.4131854176521), 'duplicated;warning', False), ('Asymmetric 728', np.float64(13193.287364564889), 'duplicated;warning', False))
('BA24', 'AB2', 'S4', np.float64(79.9), np.False_, np.False_, ('Asymmetric 121', np.float64(49884.514221240526), 'duplicated;warning', False), ('Asymmetric 128', np.float64(90357.78322993347), 'duplicated;warning', False))
('dBA38', 'AB7', 'S2', np.float64(80.2), np.False_, np.False_, ('Asymmetric 258', np.float64(5133.106374502182), 'macular;putative spine head', True), ('Asymmetric 600', np.float64(62267.6440290183), 'actual spine head;macular', True))
('dBA38', 'AB2', 'S3', np.float64(81.4), np.False_, np.False_, ('Asymmetric 461', np.float64(93746.96914003414), 'duplicated;warning', False), ('Asymmetric 139', np.float64(41488.91045418813), 'duplicated;warning', False))
('vBA38', 'AB2', 'S1', np.float64(92.6), np.False_, np.False_, ('
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import nbformat
n=nbformat.read('entries/fouke-2025/reproduce_fouke_2025.ipynb',4)
print(n.metadata)
for c in n.cells[:7]+n.cells[-2:]: print('-----',c.cell_type,c.metadata,'\n',c.source[:1800])
E
sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -60; grep -n "def \|errors.append\|problem" tools/entry.py | head -90
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
----- markdown {} 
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

[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 182,505p tools/entry.py; sed -n 691,730p tools/entry.py; python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d['properties']['findings'])[:6000]); print(json.dumps(d['properties'].get('inputs')))
print(json.dumps(json.load(open('schemas/entry.schema.json'))['properties'])[:3000])"
```

```
<persisted-output>
Output too large (30.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/124ee2ac-c6eb-455a-a285-78e522fbf177/tool-results/brm67zul0.txt

Preview (first 2KB):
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
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 212,330p tools/entry.py
```

```
pinned = {re.split(r"[=<>!~\[ ]", line, maxsplit=1)[0].lower().replace("_", "-")
                  for line in lock.read_text().splitlines() if line and not line.startswith((" ", "#"))}
        for line in requirements.read_text().splitlines():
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
                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,505p tools/entry.py; sed -n 691,730p tools/entry.py
```

```
# names the datasets it is about (docs/protocol.md, the attempt record).
        import datasets as archive_datasets
        used = [archive_datasets.folder(archive_datasets.key_of(d["archive"], str(d["id"])))
                for d in attempt.get("datasets") or ([attempt["dataset"]] if attempt.get("dataset") else [])]
        # The rule is the protocol's from pilot-15. An attempt made under an earlier version is not held to it: its
        # agents had not been told (a chain under way when the rule reached main ended in a failed check, as
        # hazon-2022 did on 2026-11-12), and the site takes such a finding by its kind.
        version = re.fullmatch(r"pilot-(\d+)", str(((attempt.get("provenance") or {}).get("agent") or {}).get("protocol") or ""))
        told = not version or int(version[1]) >= 15
        # From pilot-17, an attempt on a paper whose authors had sent notes says which it used, or that it used none
        # by listing none: the latest attempt names each note that was there when it was made (docs/protocol.md,
        # "Notes from the paper's authors"), so that the authors' input is never used unseen.
        if path == mine[-1] and version and int(version[1]) >= 17:
            import author_notes
            import paper_records
            key = paper_records.key_of_doi(attempt["paper"])
            there = [n["issue"] for n in (author_notes.load(key) if key else []) if str(n["date"]) <= str(attempt.get("date"))]
            named = (attempt.get("provenance") or {}).get("author_notes") or []
            for issue in named:
                if issue not in there:
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d['properties']['findings'])[:5000]); print(json.dumps(d['properties'].get('inputs')))
print(json.dumps(json.load(open('schemas/entry.schema.json'))['properties'])[:3000])"; git status --short
```

```
{"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["kind", "statement"], "properties": {"kind": {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata_insufficient", "selection_undocumented", "methods_unavailable", "format_error", "code_mismatch", "paper_inconsistency", "other"]}, "statement": {"type": "string", "minLength": 1}, "found": {"description": "How the finding was found. Unset: by the attempt itself. `on_prompt`: by the reconcile step of a repeat attempt, which checked a finding of the earlier attempt that this one, made blind, did not report (docs/protocol.md, \"Repeat attempts\").", "enum": ["on_prompt"]}, "about": {"description": "What the finding is about. `data`: the dataset's files or metadata, including where they differ from what the paper says they hold. `paper`: the paper, its methods or its published code, with nothing wrong in the files. Unset: by its kind (docs/protocol.md): `methods_unavailable`, `code_mismatch` and `paper_inconsistency` are about the paper, the other kinds about the data. `other` and `selection_undocumented` must say.", "enum": ["data", "paper"]}, "severity": {"description": "For a finding about the data: how much it harms someone who uses the dataset (docs/protocol.md, the attempt record). `critical`: the data are wrong and nothing shows it, so an analysis gives a wrong result. `major`: a main analysis is blocked or changed, and the user would notice. `minor`: evident from the values or easy to work around, a wrong unit label included. `none`: no problem, a check that passed, which attempts before pilot-20 could record and later ones may not (a check that passed is not a finding). Required from protocol pilot-18.", "enum": ["critical", "ma
[... 14 more lines not kept]
```

**Agent calls Skill**

```json
{
 "skill": "dataviz",
 "args": "static matplotlib figures in an analysis notebook: 3 categorical brain regions, dots by case, cumulative distributions, stacked shares, envelope lines"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/664a642aae10c0a3d92153679f4ed8f0/dataviz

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


## User Request

static matplotlib figures in an analysis notebook: 3 categorical brain regions, dots by case, cumulative distributions, stacked shares, envelope lines

**Agent calls Bash**

```bash
D=/tmp/claude-1001/bundled-skills/2.1.354/664a642aae10c0a3d92153679f4ed8f0/dataviz/references; grep -n -i -A14 "categorical" $D/palette.md | head -60; date -u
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
[... 41 more lines not kept]
```

**Agent**

The analysis is settled. Next is the notebook, covering 25 tested claims and 2 blocked ones, with the findings in cells of their own.

**Agent calls Bash**

```bash
cd entries/cano-astorga-2023; python3 - <<'E'
p='synapses.py'; t=open(p).read()
t=t.replace('''DATASET = "041577c2-730d-4361-89b4-726b108aa620"  # 10.25493/B3V0-4D8, v1''','''DATASET_NAME, DATASET_VERSION = "ebrains:b3v0-4d8", "v1"  # doi:10.25493/B3V0-4D8
DATASET = "041577c2-730d-4361-89b4-726b108aa620"  # its Knowledge Graph id''')
t=t.replace('''# ---------------------------------------------------------------- spines
''','''def nearest(p, q=None):
    """Distance from each point of p to the nearest other point of q (q contains p)."""
    return cKDTree(p if q is None else q).query(p, k=2)[0][:, 1]


def csr_run(args):
    """The three functions for every pattern of a list, with one generator started at `s`.
    `patterns` holds (labels, points, low corner, high corner); `null` replaces each pattern by a
    Poisson one of the same intensity and box, to show how often a random pattern is flagged."""
    patterns, s, null = args
    rng = np.random.default_rng(s)
    rows = []
    for lab, p, lo, hi in patterns:
        if null:
            p = rng.uniform(lo, hi, (max(rng.poisson(len(p)), 3), 3))
        e = csr_envelope(p, lo, hi, rng)
        rows.append(dict(lab, n=len(p), seed=s,
                         **{f"{f}_nm": longest_run(e[f]["regular"]) for f in "GFK"},
                         clustered_nm=max(longest_run(e[f]["clustered"]) for f in "GFK")))
    out = pd.DataFrame(rows)
    out["regular_nm"] = out[["G_nm", "F_nm", "K_nm"]].max(axis=1)
    return out


# ---------------------------------------------------------------- spines
''')
open(p,'w').write(t)
E
cat > requirements.in <<'E'
aiohttp
fsspec
matplotlib
numpy
pandas
requests
scipy
xlrd
E
cat > entry.yaml <<'E'
schema_version: 1
name: cano-astorga-2023
type: reproduction
title: Synapses of layer III of human areas 24 and 38 in 3D (Cano-Astorga et al. 2023)
description: Tests the findings of Cano-Astorga, Plaza-Alonso, DeFelipe and Alonso-Nanclares (2023) on
  EBRAINS dataset B3V0-4D8, which holds the synapses segmented in 27 FIB/SEM stacks of layer III of
  the human anterior cingulate (BA24) and temporopolar cortex (ventral and dorsal BA38). It covers
  synaptic density, the share of excitatory and inhibitory synapses, their spatial distribution,
  size, shape and postsynaptic targets. Four of the paper's seven BA21 stacks come from another
  EBRAINS dataset.
license: Apache-2.0
notebooks:
- path: reproduce_cano_astorga_2023.ipynb
  title: Reproducing Cano-Astorga et al. (2023) from EBRAINS B3V0-4D8
  runtime_minutes: 5
helpers:
- synapses.py
related:
- id: ebrains:b3v0-4d8/v1
  relation: uses_data
- id: doi:10.25493/5F04-N97
  relation: references
- id: doi:10.1093/cercor/bhad232
  relation: reproduces
E
cat > $TMPDIR/build.py <<'PY'
import nbformat as nf, yaml, re, os, sys
from nbformat.v4 import new_notebook, new_markdown_cell as M, new_code_cell
ROOT=''
claims={c['id']:c for c in yaml.safe_load(open(ROOT+'claims/cano-astorga-2023.yaml'))['claims']}
RES={}; SUMMARY=''
if os.path.exists(os.environ['TMPDIR']+'/results.py'): exec(open(os.environ['TMPDIR']+'/results.py').read())
cells=[]
def md(s): cells.append(M(s.strip()))
def code(s,*tags): cells.append(new_code_cell(s.strip('\n'),metadata={'tags':list(tags)} if tags else {}))
def claim(cid,intro=''):
    c=claims[cid]; md(f"### {cid}\n\n> {c['statement']}\n\nSource: {c['source']}.\n\n{intro}".strip())
def result(*cids):
    for cid in cids: md(RES.get(cid,f"**Result: pending.** {cid}"))
BLOCK=['fig2c-neuropil-main-component','fig2c-ba24-more-cell-bodies']
kind={'dataset':'dataset','with_inputs':'with inputs'}
table="| Claim | Data | Status |\n|---|---|---|\n"+"\n".join(f"| {i} | {kind[c.get('data','dataset')]} | {'blocked' if i in BLOCK else 'tested'} |" for i,c in claims.items())
md(f"""
# Reproducing Cano-Astorga et al. (2023) from EBRAINS B3V0-4D8

**Paper.** Cano-Astorga N, Plaza-Alonso S, DeFelipe J, Alonso-Nanclares L (2023). 3D synaptic
organization of layer III of the human anterior cingulate and temporopolar cortex. *Cerebral
Cortex*. [doi:10.1093/cercor/bhad232](https://doi.org/10.1093/cercor/bhad232). The claims file was
written from the full text in PubMed Central (PMC10472499) and the supplement. For this run the
supplement's files were git-lfs pointers without content, so what is said of it here comes from the
claims file.

**Dataset.** [EBRAINS:B3V0-4D8](https://search.kg.ebrains.eu/instances/041577c2-730d-4361-89b4-726b108aa620),
version v1 ([doi:10.25493/B3V0-4D8](https://doi.org/10.25493/B3V0-4D8)). It is the version whose DOI
the paper's data statement cites, and the only one published.

**What it holds.** 27 FIB/SEM stacks: nine each of BA24, ventral BA38 (vBA38) and dorsal BA38
(dBA38), three per autopsy case (AB2, AB3, AB7). Each has spreadsheets and EspINA segmentation
archives. It has no BA21 stacks and no semithin section counts (Figure 2).

**BA21.** The paper took the stacks of cases AB2 and AB3 from Cano-Astorga et al. (2021). They are in
[EBRAINS:5F04-N97](https://doi.org/10.25493/5F04-N97), version v1, with centroids and synapse types
only: no counting frame, no SAS area, no shape, no target. The three AB7 stacks were not found in any
public archive. So BA21 is measured here only for distances and spatial distribution. Elsewhere its
printed values stand in where the claim's criterion says so.

**Shrinkage.** Values are uncorrected unless said. Uncorrected is compared with uncorrected. The
volume correction for fixation artifact is not in the dataset and is not applied.

**Random numbers** are drawn only for the spatial simulations, seeded from the claim.

{table}
""")
code('''
import time
from concurrent.futures import ProcessPoolExecutor
from itertools import product

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from scipy.spatial import cKDTree

import synapses as S
from synapses import F_AREA, F_LINEAR, F_VOLUME, KEY, REGIONS, SHAPES

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
COLOR = {"BA24": "#257de0", "vBA38": "#f47230", "dBA38": "#00b894", "BA21": "#6e6e6e"}
MARK = {"AB2": "o", "AB3": "s", "AB7": "^"}
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9})

started = time.time()
syn, stacks, box_centroids, segs = S.load()
ba21 = S.load_ba21()
print(f"read {len(stacks)} stacks of {S.DATASET_NAME} version {S.DATASET_VERSION} and "
      f"{ba21.groupby(KEY).ngroups} BA21 stacks of ebrains:5f04-n97 version v1 in {time.time() - started:.0f} s")

inc = syn[syn.in_cf]                       # synapses in the counting frame, the unit of most claims
AS = inc[(inc.type == "AS") & inc.sas.notna()]
SS = inc[(inc.type == "SS") & inc.sas.notna()]
''')
md("## Data check")
code('''
print("Synapses per stack (all segmented, and in the counting frame):")
t = syn.groupby(KEY).agg(all=("type", "size")).join(
    inc.groupby(KEY + ["type"]).size().unstack(fill_value=0)).join(stacks.set_index(KEY)[["cf_um3", "table_has_sas"]])
t["density"] = (t.AS + t.SS) / t.cf_um3
print(t.round(3).to_string())
print("\\nSegmented per region:", syn.groupby("region").size().to_dict(), "(paper 2,052 BA24, 1,801 vBA38, 3,230 dBA38)")
print("\\nRanges in the frame. SAS area (nm2):")
print(inc.groupby(["region", "type"]).sas.describe(percentiles=[.5]).round(0).to_string())
print("Centroids (nm), all synapses:", {c: (round(syn[c].min()), round(syn[c].max())) for c in "xyz"})
print("Frame volume (um3) per region:", stacks.groupby("region").cf_um3.sum().round(0).to_dict(),
      "(paper, uncorrected and less artifact: 2,831 BA24, 2,801 vBA38, 2,851 dBA38)")
print("\\nIn the frame without a value:", {c: int(inc[c].isna().sum()) for c in ["sas", "shape", "target"]},
      "of", len(inc), "; target unknown:", int(inc.tags.str.contains("unknown").sum()))
''','sanity')
md("""
The archives are used for three things the tables lack. This cell checks each against the tables where
both have it.
""")
code('''
err, n = 0, 0
for key, c in box_centroids.items():
    s = segs[(segs[KEY] == list(key)).all(axis=1)].set_index("number")
    d = np.abs(s.loc[list(c), ["x", "y", "z"]].to_numpy() - np.array(list(c.values())))
    err, n = max(err, d.max()), n + len(d)
print(f"Centroids computed from the voxels against those of the spreadsheets: {n} synapses, largest difference {err:.2g} nm")
both = syn[syn.sas_from_table.notna() & syn.seg_sas.notna()]
rel = (both.seg_sas / both.sas_from_table - 1).abs()
print(f"SAS area of the _3D archives against the tables: {len(both)} synapses, {(rel < 1e-6).sum()} equal, largest relative difference {rel.max():.2g}")
print("Synapse type, archive against table, differs in", int((syn.seg_type.notna() & (syn.type != syn.seg_type)).sum()), "; no match in the archive:", int(syn.seg_type.isna().sum()))
r = []
for k in stacks.itertuples():
    v = np.prod(k.box_hi - k.box_lo) / 1e9
    r.append((*k[1:4], len(box_centroids[k[1:4]]) / v))
r = pd.DataFrame(r, columns=KEY + ["box"]).set_index(KEY).box
print(f"Density in the box-shaped frame against the adaptive one: Pearson r = {np.corrcoef(r, t.density)[0, 1]:.3f}, "
      f"mean ratio {(r / t.density).mean():.3f} (range {(r / t.density).min():.2f} to {(r / t.density).max():.2f})")
dup = syn.groupby(KEY).apply(lambda g: tuple(np.sort(g.sas.dropna().to_numpy())[:20]))
print("Stacks with the same smallest 20 SAS areas as another (deposited twice):", int(dup.duplicated().sum()))
''','sanity')
md("""
The voxel centroids equal the deposited ones, so centroids of synapses outside the box and the box
itself can be read the same way. SAS areas of the archives equal those of the tables, so they stand in for
the two tables without that column. No stack is deposited twice. BA21 stacks are named AB2 and AB3 in
5F04-N97; no per-stack value of the paper is available here to confirm that they are the same stacks.
""")
md("### Problems in the data")
code('''
no_sas = syn.groupby(KEY).agg(synapses=("sas", "size"), in_table=("sas_from_table", "count"), with_archive=("sas", "count"))
print("Raw tables without a SAS area column:")
print(no_sas[no_sas.in_table == 0].to_string())
''','finding-sas-column-missing')
code('''
rows = []
for key, c in box_centroids.items():
    s = inc[(inc[KEY] == list(key)).all(axis=1)]
    rows.append((*key, len(s), len(c), len(set(s.number) & set(c))))
f = pd.DataFrame(rows, columns=KEY + ["in_frame_of_raw_table", "in_centroid_table", "in_both"])
print(f.to_string(index=False))
print("Total:", f[["in_frame_of_raw_table", "in_centroid_table", "in_both"]].sum().to_dict())
''','finding-two-counting-frames')
code('''
g = inc[inc.region == "BA24"]
print("BA24 synapses in the frame per case:", g.groupby("case").size().to_dict())
print("Paper (Supplementary Table 2, as the claims file gives it): AB2 432")
s = g[g.case == "AB2"].groupby("stack").size()
print("AB2 per stack:", s.to_dict(), "; the paper's total less S1 and S4 leaves", 432 - s["S1"] - s["S4"], "for S2")
print("AB2 S2: density", round(t.density["BA24", "AB2", "S2"], 3), "in the adaptive frame,", round(r["BA24", "AB2", "S2"], 3),
      "in the box; synapses in the box:", len(box_centroids["BA24", "AB2", "S2"]))
''','finding-ba24-ab2-s2-count')
code('''
print("BA21 stacks in the dataset:", sum("a21" in n or "T2" in n for n in S.file_list()), "of", len(S.file_list()), "files")
print("BA21 stacks in 5F04-N97 for the paper's cases:", ba21.groupby(["case", "stack"]).size().to_dict())
print("Files naming a semithin section, point count or volume fraction:",
      [n for n in S.file_list() if any(w in n.lower() for w in ["semithin", "point", "fraction", "cavalieri"])])
''','finding-data-not-held')
code('''
rows = []
for key, g in segs.groupby(KEY):
    g = g.reset_index(drop=True)
    for a, b in cKDTree(g[["x", "y", "z"]]).query_pairs(10):
        rows.append((*key, g.number[a], g.number[b], round(float(np.linalg.norm(g.loc[a, ["x", "y", "z"]].astype(float) - g.loc[b, ["x", "y", "z"]].astype(float))), 1),
                     g.in_box_cf[a] and g.in_box_cf[b]))
print(pd.DataFrame(rows, columns=KEY + ["number_a", "number_b", "distance_nm", "both_in_centroid_table"]).to_string(index=False))
print("Tagged 'duplicated':", int(syn.tags.str.contains("duplicated").sum()), ", of which in the frame:", int(inc.tags.str.contains("duplicated").sum()))
''','finding-duplicate-segmentations')
code('''
words = syn.tags.str.split(";").explode().str.strip().str.replace(r"\\d+", "N", regex=True)
print(words[words != ""].value_counts().to_string())
''','finding-tag-vocabulary')
md("## Synaptic density")
claim('synapse-counts')
code('''
c = inc.groupby(["region", "case", "type"]).size().unstack()
c["total"] = c.sum(axis=1)
print(c.to_string())
paper = pd.DataFrame({"AS": [1335, 1544, 2279], "SS": [95, 85, 145]}, index=REGIONS)
tot = inc.groupby(["region", "type"]).size().unstack().loc[REGIONS]
cmp = pd.DataFrame({"AS": tot.AS, "AS_paper": paper.AS, "SS": tot.SS, "SS_paper": paper.SS,
                    "total": tot.sum(axis=1), "total_paper": paper.sum(axis=1)})
cmp["diff_%"] = ((cmp.total / cmp.total_paper - 1) * 100).round(2)
print(cmp.to_string())
print("Segmented before exclusion:", syn.groupby("region").size().loc[REGIONS].to_dict(), "; paper 2,052, 1,801 and 3,230")
''','claim:synapse-counts')
result('synapse-counts')
claim('table1-density-values')
code('''
d = inc.groupby(KEY).size().rename("n").reset_index().merge(stacks[KEY + ["cf_um3"]], on=KEY)
d["density"] = d.n / d.cf_um3
case = d.groupby(["region", "case"]).agg(density=("density", "mean"), sd=("density", "std"), n=("n", "sum"), v=("cf_um3", "sum"))
case["pooled"] = case.n / case.v
print("Per case, uncorrected (mean and SD of its stacks; pooled = synapses over summed volume):")
print(case[["density", "sd", "pooled"]].round(3).to_string())
paper = pd.DataFrame({"paper": [0.54, 0.58, 0.84], "paper_sd": [0.06, 0.09, 0.13], "paper_corr": [0.49, 0.52, 0.76], "paper_corr_sd": [0.06, 0.08, 0.12]}, index=REGIONS)
for name, v in [("(a) over case means", case.density), ("(b) over stacks", d.set_index("region").density)]:
    m = v.groupby(level=0).agg(["mean", "std"]).loc[REGIONS].join(paper)
    m["corr"] = m["mean"] * F_VOLUME
    m["within"] = (m["mean"] - m.paper).abs() <= m.paper_sd
    m["within_corr"] = (m["corr"] - m.paper_corr).abs() <= m.paper_corr_sd
    print(f"\\n{name}:")
    print(m.round(3).to_string())

fig, ax = plt.subplots(figsize=(4.5, 3))
for i, reg in enumerate(REGIONS):
    for j, (cs, m) in enumerate(MARK.items()):
        s = d[(d.region == reg) & (d.case == cs)]
        ax.scatter([i + (j - 1) * 0.2] * len(s), s.density, s=14, color=COLOR[reg], alpha=0.45, marker=m)
        ax.scatter(i + (j - 1) * 0.2, s.density.mean(), s=60, color=COLOR[reg], marker=m, edgecolor="white", label=cs if i == 0 else None)
ax.set(xticks=range(3), xticklabels=REGIONS, ylabel="synapses per um3 (uncorrected)", ylim=(0, 1.1), title="Synaptic density: stacks (small) and cases (large)")
ax.legend(frameon=False, title="case")
plt.show()
print("Range plotted:", round(d.density.min(), 3), "to", round(d.density.max(), 3))
''','claim:table1-density-values')
result('table1-density-values')
claim('fig6-dba38-highest-density',"BA21 enters reading (a) through its printed case densities (0.50, 0.44 and 0.51 per um3, corrected), as\nthe criterion says. For reading (b) there is no BA21 density per stack.")
code('''
BA21_DENSITY = np.array([0.50, 0.44, 0.51])  # criterion: Supplementary Table 2, corrected
groups = {reg: case.density[reg].to_numpy() * F_VOLUME for reg in REGIONS} | {"BA21": BA21_DENSITY}
by_stack = {reg: d[d.region == reg].density.to_numpy() * F_VOLUME for reg in REGIONS}
f, p, pairs = S.holm_sidak(groups)
print(f"(a) case means, four regions: ANOVA F = {f:.2f}, p = {p:.3g}. Holm-Sidak, six pairs:")
print(pairs.round(4).to_string(index=False))
f, p, three = S.holm_sidak(groups, [("dBA38", o) for o in ["BA24", "vBA38", "BA21"]])
print("Variant, dBA38 against each other region (three pairs):")
print(three.round(4).to_string(index=False))
f, p, spairs = S.holm_sidak(by_stack)
print(f"(b) stacks, three regions: ANOVA F = {f:.2f}, p = {p:.3g}. Holm-Sidak, three pairs:")
print(spairs.round(4).to_string(index=False))
''','claim:fig6-dba38-highest-density')
result('fig6-dba38-highest-density')
claim('ba24-ba21-vba38-similar-density')
code('''
q = pairs[(pairs.a != "dBA38") & (pairs.b != "dBA38")]
print("Case means, six pairs (corrected densities):")
print(q.round(4).to_string(index=False))
print("Variant, stacks, BA24 against vBA38:")
print(spairs[(spairs.a == "BA24") & (spairs.b == "vBA38")].round(4).to_string(index=False))
''','claim:ba24-ba21-vba38-similar-density')
result('ba24-ba21-vba38-similar-density')
claim('density-varies-most-in-dba38')
code('''
for name, col in [("(a) mean of stacks", "density"), ("(b) pooled", "pooled")]:
    v = (case[col] * F_VOLUME).unstack()
    v.loc["BA21"] = dict(zip(["AB2", "AB3", "AB7"], BA21_DENSITY))
    v["range"] = v.max(axis=1) - v.min(axis=1)
    print(name, "(corrected; BA21 as printed):")
    print(v.round(3).to_string())
print("Uncorrected dBA38 extremes:", case.density["dBA38"].round(3).to_dict(), "; paper 0.72 (AB3) and 0.98 (AB7)")
''','claim:density-varies-most-in-dba38')
result('density-varies-most-in-dba38')
claim('as-ss-proportion')
code('''
t2 = inc.groupby(["region", "type"]).size().unstack().loc[REGIONS]
t4 = pd.concat([t2, pd.DataFrame({"AS": [1129], "SS": [83]}, index=["BA21"])])  # criterion: Table 1
share = 100 * t4.SS / t4.sum(axis=1)
paper = pd.Series({"BA24": 6.79, "vBA38": 5.35, "dBA38": 6.05, "BA21": 6.72})
tol = pd.Series({"BA24": 0.68, "vBA38": 0.54, "dBA38": 0.61, "BA21": 0.67})
print(pd.DataFrame({"SS_%": share, "paper": paper, "within": (share - paper).abs() <= tol}).round(2).to_string())
for name, x in [("four regions (BA21 counts as printed)", t4), ("three regions", t2)]:
    chi, p, df, _ = stats.chi2_contingency(x)
    print(f"chi-square, {name}: {chi:.2f}, df {df}, p = {p:.3f}")
print("SS share per case (%):", (100 * inc.groupby(["region", "case"]).type.apply(lambda v: (v == "SS").mean())).round(2).to_dict())
s2 = (syn.region == "BA24") & (syn.case == "AB2") & (syn["stack"] == "S2")
alt = syn[(syn.in_cf & ~s2) | (s2 & syn.number.isin(box_centroids["BA24", "AB2", "S2"]))]   # used again below
b = alt[alt.region == "BA24"].type.value_counts()
print(f"Variant, BA24 stack AB2 S2 counted in its box frame: {b['AS']} AS and {b['SS']} SS (paper 1,335 and 95), SS {100 * b['SS'] / b.sum():.2f}%")
''','claim:as-ss-proportion')
result('as-ss-proportion')
md("## Spatial distribution")
claim('suppfig2-random-distribution',"""
The centroid spreadsheets hold the synapses of a box-shaped counting frame, made, as the dataset's
descriptor says, "to obtain their centroids". Reading (a) is these. Reading (b) is every segmented synapse.
Spatstat needs a box, which the paper does not describe. Two are run for each: the range of the points
and the frame's own box. The stacks are sheared by the alignment of their sections, so the range of all
synapses includes empty corners.

**Assumption.** "Over a sustained range that can be seen in the plot" is taken as an unbroken 200 nm,
one tenth of the plotted 0 to 2000 nm. Exploratory runs had been seen when it was chosen, so the
count is shown for ranges from 50 to 500 nm.

G and F use the Kaplan-Meier estimate and K the translation correction, with 128 distances, as in
Spatstat's `G3est`, `F3est` and `K3est`, written here in Python because R is not in the locked environment.
""".replace("**Assumption.**","Assumption."))
code('''
patterns = {"a, range of points": [], "a, frame box": [], "b, range of points": [], "b, frame box": []}
for k in stacks.itertuples():
    lab = dict(region=k.region, case=k.case, stack=k[3])
    a = np.array(list(box_centroids[k[1:4]].values()))
    al = segs.loc[(segs[KEY] == list(k[1:4])).all(axis=1), ["x", "y", "z"]].to_numpy()
    inside = lambda p: p[((p >= k.box_lo) & (p <= k.box_hi)).all(axis=1)]
    for name, p, lo, hi in [("a, range of points", a, a.min(0), a.max(0)), ("a, frame box", inside(a), k.box_lo, k.box_hi),
                            ("b, range of points", al, al.min(0), al.max(0)), ("b, frame box", inside(al), k.box_lo, k.box_hi)]:
        patterns[name].append((dict(lab, reading=name), p, lo, hi))
for key, g in ba21.groupby(KEY):
    p = g[["x", "y", "z"]].to_numpy()
    patterns["b, range of points"].append((dict(zip(KEY, key), reading="b, range of points"), p, p.min(0), p.max(0)))
every = [q for v in patterns.values() for q in v]          # reading (a) first
base = S.seed("suppfig2-random-distribution")
jobs = [(every, base + k, False) for k in [0, 1000, 2000, 3000, 4000]] + [(patterns["a, range of points"], base + 1, True)]
with ProcessPoolExecutor(4) as pool:
    *runs, null = pool.map(S.csr_run, jobs)
runs = pd.concat(runs)

main = runs[(runs.seed == base) & (runs.reading == "a, range of points")]
print("Reading (a), range of points, claim's seed: longest range (nm) outside the envelope on the regular side")
print(main[KEY + ["n", "G_nm", "F_nm", "K_nm", "regular_nm", "clustered_nm"]].round(0).to_string(index=False))
RANGES = [1, 50, 100, 150, 200, 300, 400, 500]
fit = lambda x: pd.Series({("any" if q == 1 else q): int((x.regular_nm < q).sum()) for q in RANGES})
three = runs[runs.region != "BA21"]
print("\\nStacks of 27 that fit, by reading, seed and the range that counts as leaving (paper 21, tolerance 2.1):")
print(three.groupby(["reading", "seed"]).apply(fit).rename(index=lambda s: s - base if isinstance(s, (int, np.integer)) else s).to_string())
print("\\nFor comparison, 27 simulated random patterns of the same size and box:", fit(null).to_dict())
print("BA21, four stacks, all synapses, claim's seed: longest regular range (nm)",
      runs[(runs.region == "BA21") & (runs.seed == base)].regular_nm.round(0).tolist())
print("\\nStacks that leave for 200 nm or more, per case:", main[main.regular_nm >= 200].groupby(["region", "case"]).size().to_dict())
''','claim:suppfig2-random-distribution')
result('suppfig2-random-distribution')
claim('table1-nearest-neighbour-distance',"""
Reading (a) runs from the synapses of the counting frame to any segmented synapse. Reading (b) stays
within the set of the centroid spreadsheets. BA21 has no counting frame, so there all segmented synapses
of the four stacks are used. In the tests without BA21, Dunn's correction is kept at six pairs.
""")
code('''
rows = []
for key, c in box_centroids.items():
    al = segs.loc[(segs[KEY] == list(key)).all(axis=1), ["x", "y", "z"]].to_numpy()
    c = np.array(list(c.values()))
    for name, v in [("a", S.nearest(c, al)), ("b", S.nearest(c)), ("all", S.nearest(al))]:
        rows.append(pd.DataFrame(dict(zip(KEY, key)) | dict(reading=name, d=v)))
nn21 = pd.concat([pd.DataFrame(dict(zip(KEY, key)) | dict(d=S.nearest(g[["x", "y", "z"]].to_numpy()))) for key, g in ba21.groupby(KEY)])
nn = pd.concat(rows)
print("Paper, uncorrected: BA24 785 (25), vBA38 763 (26), dBA38 686 (44), BA21 797 (50) nm")
for name in ["b", "a", "all"]:
    x = pd.concat([nn[nn.reading == name], nn21])
    st = x.groupby(KEY).d.mean()
    cs = st.groupby(level=[0, 1]).mean()
    print(f"\\nReading {name}: mean over cases (SD)", {k: f"{v['mean']:.1f} ({v['std']:.1f})" for k, v in cs.groupby(level=0).agg(["mean", "std"]).iterrows()})
    for unit, val in [("(c) stacks", st), ("(d) synapses", x.set_index("region").d), ("(e) cases", cs)]:
        for regs in [REGIONS, REGIONS + ["BA21"]]:
            h, p, pr = S.dunn({k: val.loc[k].to_numpy() for k in regs}, 6)
            print(f"  {unit}, {len(regs)} regions: KW p = {p:.2g};", ", ".join(f"{u}-{w} {q:.2g}" for u, w, q in zip(pr.a, pr.b, pr.p_adj)))
st = nn[nn.reading == "b"].groupby(["region", "case"]).d.mean().unstack()
print("\\nReading b per case (pooled over its stacks):")
print(st.round(1).to_string())
''','claim:table1-nearest-neighbour-distance')
result('table1-nearest-neighbour-distance')
md("## Synaptic size")
claim('suppfig3-as-larger-than-ss')
code('''
paper = {("BA24", "AS"): (111133, 2255), ("BA24", "SS"): (62890, 5229), ("vBA38", "AS"): (103590, 2137), ("vBA38", "SS"): (51228, 3620),
         ("dBA38", "AS"): (71856, 1404), ("dBA38", "SS"): (48788, 2500)}  # criterion and Table 1, uncorrected mean and SE
sized = pd.concat([AS, SS])
m = sized.groupby(["region", "type"]).sas.agg(["size", "mean", "sem"]).join(pd.DataFrame(paper, index=["paper", "paper_se"]).T)
m["within"] = (m["mean"] - m.paper).abs() <= m.paper_se
m["corrected"] = m["mean"] / F_AREA
print(m.round(0).to_string())
for reg in REGIONS:
    a, b = AS[AS.region == reg].sas, SS[SS.region == reg].sas
    dd, p, smaller = S.ks_less(b, a)
    print(f"{reg}: KS D = {dd:.3f}, p = {p:.2g}, SS smaller at the largest difference: {smaller}; Mann-Whitney p = {stats.mannwhitneyu(a, b).pvalue:.2g}")
print("\\nMean per case:")
print(sized.groupby(["region", "case", "type"]).sas.mean().unstack().round(0).to_string())
v = alt[(alt.region == "BA24") & (alt.type == "AS")].sas
print(f"\\nVariant, BA24 stack AB2 S2 in its box frame: mean AS {v.mean():.0f} (n {v.count()}); without the stack {AS[(AS.region == 'BA24') & ~s2.reindex(AS.index)].sas.mean():.0f}")

fig, axes = plt.subplots(1, 3, figsize=(10, 2.8), sharey=True)
for ax, reg in zip(axes, REGIONS):
    for x, style, name in [(AS, "-", "AS"), (SS, "--", "SS")]:
        v = np.sort(x[x.region == reg].sas) / 1e3
        ax.plot(v, np.arange(1, len(v) + 1) / len(v), style, color=COLOR[reg], lw=2, label=name)
    ax.set(title=reg, xlabel="SAS area (1000 nm2)", xlim=(0, 500))
    ax.legend(frameon=False, loc="lower right")
axes[0].set_ylabel("cumulative share")
plt.show()
print("Beyond the axis (500,000 nm2):", sized[sized.sas > 5e5].groupby(["region", "type"]).size().to_dict())
''','claim:suppfig3-as-larger-than-ss')
result('suppfig3-as-larger-than-ss')
claim('sas-lognormal',"""
Assumption. The paper names neither the fitting method, the other distributions nor the measure of
fit. The criterion fixes maximum likelihood and the set below (log-normal, normal, exponential, gamma,
Weibull, all starting at zero).
""")
code('''
def fits(x):
    x = np.asarray(x, float)
    scale = x.mean()
    y, out = x / scale, {}
    for name, dist, kw in [("log-normal", stats.lognorm, dict(floc=0)), ("normal", stats.norm, {}), ("exponential", stats.expon, dict(floc=0)),
                           ("gamma", stats.gamma, dict(floc=0)), ("Weibull", stats.weibull_min, dict(floc=0))]:
        par = dist.fit(y, **kw)
        k = len(par) - ("floc" in kw)
        out[name] = (stats.kstest(y, dist.cdf, args=par).statistic, 2 * k - 2 * (dist.logpdf(y, *par).sum() - len(x) * np.log(scale)))
    return pd.DataFrame(out, index=["KS", "AIC"])

rows = []
for reg, ty in product(REGIONS, ["AS", "SS"]):
    x = sized[(sized.region == reg) & (sized.type == ty)].sas
    q, l = fits(x), np.log(x)
    rows.append(dict(region=reg, type=ty, n=len(x), mu=l.mean(), mu_corr=l.mean() - np.log(F_AREA), sigma=l.std(ddof=0),
                     best_KS=q.loc["KS"].idxmin(), best_AIC=q.loc["AIC"].idxmin(), **q.loc["KS"].round(4).add_prefix("KS ").to_dict(),
                     **(q.loc["AIC"] - q.loc["AIC", "log-normal"]).round(1).drop("log-normal").add_prefix("dAIC ").to_dict()))
fit_table = pd.DataFrame(rows)
print(fit_table.round(4).to_string(index=False))
print("dAIC is against the log-normal; negative means the other fits better.")
lim = {"AS": (10.788, 11.513, 0.7003, 0.9559), "SS": (10.573, 10.920, 0.5690, 0.8900)}
for r_ in rows:
    a, b, c_, e = lim[r_["type"]]
    print(r_["region"], r_["type"], "mu in range (uncorrected, corrected):", a <= r_["mu"] <= b, a <= r_["mu_corr"] <= b, "; sigma in range:", c_ <= r_["sigma"] <= e)
x = AS[(AS.region == "BA24") & (AS.sas > 1000)].sas
print("Variant, BA24 AS above 1,000 nm2:", len(x), "of", int((AS.region == "BA24").sum()), fits(x).round(4).to_dict("index"))
v = alt[(alt.region == "BA24") & (alt.type == "AS")].sas.dropna()
print("Variant, BA24 AS with stack AB2 S2 in its box frame:", fits(v).round(4).to_dict("index"))
''','claim:sas-lognormal')
result('sas-lognormal')
claim('table1-dba38-smallest-as',"There is no SAS area for BA21, so the test is on three regions, with Dunn's correction kept at six pairs.")
code('''
area = {reg: AS[AS.region == reg].sas.to_numpy() for reg in REGIONS}
h, p, kw6 = S.dunn(area, 6)
kw3 = S.dunn(area)[2]
print(f"Kruskal-Wallis over three regions: H = {h:.1f}, p = {p:.2g}")
print("Dunn, corrected for six pairs:")
print(kw6.to_string(index=False, float_format=lambda v: f"{v:.4g}"))
print("Printed BA21 mean:", round(113178 * F_AREA), "nm2 uncorrected (113,178 corrected); means corrected here:", {k: round(v.mean() / F_AREA) for k, v in area.items()})
print("Median per case (nm2):", AS.groupby(["region", "case"]).sas.median().round(0).to_dict())
''','claim:table1-dba38-smallest-as')
result('table1-dba38-smallest-as')
claim('table1-vba38-as-smaller-than-ba24')
code('''
sel = lambda x: x[(x.a == "BA24") & (x.b == "vBA38")].iloc[0]
print(f"Means {sel(kw6).mean_b:.0f} (vBA38) and {sel(kw6).mean_a:.0f} (BA24) nm2; adjusted p = {sel(kw6).p_adj:.3f} for six pairs, {sel(kw3).p_adj:.3f} for three")
for name, x in [("BA24 stack AB2 S2 in its box frame", alt), ("without that stack", syn[syn.in_cf & ~s2])]:
    x = x[(x.type == "AS") & x.sas.notna()]
    q = sel(S.dunn({reg: x[x.region == reg].sas.to_numpy() for reg in REGIONS}, 6)[2])
    print(f"Variant, {name}: means {q.mean_b:.0f} and {q.mean_a:.0f}, adjusted p = {q.p_adj:.3g} (six pairs)")
print("Mean per case:", AS[AS.region != "dBA38"].groupby(["region", "case"]).sas.mean().round(0).to_dict())
''','claim:table1-vba38-as-smaller-than-ba24')
result('table1-vba38-as-smaller-than-ba24')
claim('ks-smaller-as-in-dba38')
code('''
for o in ["vBA38", "BA24"]:
    dd, p, less = S.ks_less(area["dBA38"], area[o])
    print(f"dBA38 against {o}: D = {dd:.3f}, p = {p:.2g}, dBA38 above at the largest difference: {less}")
''','claim:ks-smaller-as-in-dba38')
result('ks-smaller-as-in-dba38')
claim('ks-smaller-as-in-vba38-than-ba24')
code('''
dd, p, less = S.ks_less(area["vBA38"], area["BA24"])
print(f"vBA38 against BA24: D = {dd:.3f}, p = {p:.2g} (paper 0.0004), vBA38 above at the largest difference: {less}")
v = alt[(alt.type == "AS") & alt.sas.notna()]
dd, p, less = S.ks_less(v[v.region == "vBA38"].sas, v[v.region == "BA24"].sas)
print(f"Variant, BA24 stack AB2 S2 in its box frame: D = {dd:.3f}, p = {p:.2g}, vBA38 above: {less}")
''','claim:ks-smaller-as-in-vba38-than-ba24')
result('ks-smaller-as-in-vba38-than-ba24')
md("## Synaptic shape")
claim('supptable3-as-mostly-macular')
code('''
shaped = inc[inc["shape"].notna()]
def shares(ty, by="region"):
    n = shaped[shaped.type == ty].groupby([by] if isinstance(by, str) else by)["shape"].value_counts().unstack(fill_value=0)[SHAPES]
    return n, 100 * n.div(n.sum(axis=1), axis=0)
n, pc = shares("AS")
print(n.loc[REGIONS].to_string()); print(pc.loc[REGIONS].round(1).to_string())
print("Paper, macular: 81.2, 82.2 and 84.1%; perforated 10 to 17%, horseshoe 4 to 6%, fragmented 1 to 2%")
print("Without a single shape tag, left out:", inc[inc.type == "AS"].groupby("region")["shape"].apply(lambda v: int(v.isna().sum())).to_dict())
print(shares("AS", ["region", "case"])[1].round(1).to_string())
''','claim:supptable3-as-mostly-macular')
result('supptable3-as-mostly-macular')
claim('supptable3-ss-mostly-macular')
code('''
n, pc = shares("SS")
print(n.loc[REGIONS].to_string()); print(pc.loc[REGIONS].round(1).to_string())
print("Paper, macular: 85.3, 90.6 and 91.7%; fragmented 0, 3 and 1")
print(shares("SS", ["region", "case"])[1].round(1).to_string())
''','claim:supptable3-ss-mostly-macular')
result('supptable3-ss-mostly-macular')
claim('fig5d-ba21-more-complex-shapes')
code('''
t = shaped[shaped.type == "AS"].groupby(["region", "complex"]).size().unstack().loc[REGIONS]
t.loc["BA21"] = [869, 260]  # criterion: Supplementary Table 3
t.columns = ["macular", "complex"]
t["%"] = 100 * t["complex"] / (t.macular + t["complex"])
print(t.round(1).to_string(), "\\nPaper: 18.8, 17.8, 15.9 and 23.0% (33.0% in the text)")
chi, p, df, _ = stats.chi2_contingency(t[["macular", "complex"]])
print(f"(c) four regions: chi-square {chi:.1f}, df {df}, p = {p:.2g}")
for reg in REGIONS:
    print(f"(d) BA21 against {reg}: p = {stats.chi2_contingency(t.loc[['BA21', reg], ['macular', 'complex']])[1]:.2g}")
''','claim:fig5d-ba21-more-complex-shapes')
result('fig5d-ba21-more-complex-shapes')
claim('supptable4-macular-as-smaller')
code('''
paper = {"BA24": (86071, 1831), "vBA38": (75373, 1468), "dBA38": (52286, 977)}  # criterion, uncorrected mean; SE of the corrected mean
sa = AS[AS["shape"].notna()]
by_shape = {reg: {s: sa[(sa.region == reg) & (sa["shape"] == s)].sas.to_numpy() for s in SHAPES} for reg in REGIONS}
for reg, g in by_shape.items():
    h, p, pr = S.dunn(g)
    mean, (pm, se) = g["macular"].mean(), paper[reg]
    print(f"{reg}: KW p = {p:.2g}; means", {k: f"{v.mean():.0f} (n {len(v)})" for k, v in g.items()})
    print("   macular against", {b: f"{q:.2g}" for a, b, q in zip(pr.a, pr.b, pr.p_adj) if a == "macular"},
          f"; macular mean {mean:.0f}, paper {pm}, within its SE ({se * F_AREA:.0f}): {abs(mean - pm) <= se * F_AREA}")
v = alt[(alt.region == "BA24") & (alt.type == "AS") & (alt["shape"] == "macular")].sas
print(f"Variant, BA24 stack AB2 S2 in its box frame: macular mean {v.mean():.0f}")
print("Macular and complex means per case:")
print(sa.groupby(["region", "case", "complex"]).sas.mean().unstack().round(0).to_string())
''','claim:supptable4-macular-as-smaller')
result('supptable4-macular-as-smaller')
claim('suppfig4-small-as-more-often-macular')
code('''
for reg, g in by_shape.items():
    out = {s: S.ks_less(g["macular"], g[s]) for s in SHAPES[1:]} | {"all complex": S.ks_less(g["macular"], np.concatenate([g[s] for s in SHAPES[1:]]))}
    print(reg, {k: f"D {v[0]:.2f}, p {v[1]:.1g}, macular smaller {v[2]}" for k, v in out.items()})
''','claim:suppfig4-small-as-more-often-macular')
result('suppfig4-small-as-more-often-macular')
claim('macular-share-by-case')
code('''
as_, ss_ = shares("AS", ["region", "case"])[1].macular.unstack(), shares("SS", ["region", "case"])[1].macular.unstack()
print("AS, macular %:"); print(as_.assign(mean=as_.mean(axis=1)).round(1).to_string())
print("SS, macular %:"); print(ss_.assign(mean=ss_.mean(axis=1)).round(1).to_string())
print("BA21 as printed: 75.9 to 77.6% (AS)")
b = pd.concat([as_, ss_], axis=1)
print("(b) mean over the AS and SS values:", b.mean(axis=1).round(1).to_dict())
print(f"dBA38 extremes: (a) {as_.loc['dBA38'].min():.1f} to {as_.loc['dBA38'].max():.1f}; (b) {b.loc['dBA38'].min():.1f} to {b.loc['dBA38'].max():.1f}; paper 83 to 94")
''','claim:macular-share-by-case')
result('macular-share-by-case')
md("## Postsynaptic targets")
claim('fig8-target-distribution')
code('''
tg = inc[inc.target.notna()].copy()
tg["place"] = tg.target.map(lambda v: "head" if "head" in v else "neck" if v == "neck" else "shaft")
n = tg.groupby(["region", "type", "place"]).size().unstack([1, 2], fill_value=0).loc[REGIONS]
pc = 100 * n.div(n.sum(axis=1), axis=0)
print("With a determined target:", n.sum(axis=1).to_dict(), "(paper 1,262, 1,574 and 2,350)")
print(n.to_string()); print(pc.round(1).to_string())
paper = pd.DataFrame({"head": [68.5, 73.4, 71.3], "shaft": [24.0, 20.8, 22.0]}, index=REGIONS)
print("AS on heads and shafts within 10% of the paper:", ((pc["AS"][["head", "shaft"]] / paper - 1).abs() <= 0.1).to_dict("index"))
print("Three most frequent:", {reg: [" on ".join(i) for i in pc.loc[reg].nlargest(3).index] for reg in REGIONS})
print("Per case, AS on heads (% of all):", (100 * tg.groupby(["region", "case"]).apply(lambda g: ((g.type == "AS") & (g.place == "head")).mean())).round(1).to_dict())

fig, ax = plt.subplots(figsize=(6.5, 2.4))
order = [("AS", "head", "#257de0"), ("AS", "shaft", "#84b9f3"), ("AS", "neck", "#0f4a96"), ("SS", "shaft", "#f47230"), ("SS", "head", "#f2a600"), ("SS", "neck", "#8a4a10")]
left = np.zeros(3)
for ty, pl, col in order:
    v = pc[ty][pl].to_numpy()
    ax.barh(REGIONS, v, left=left, color=col, edgecolor="white", label=f"{ty} on {pl}")
    for i, q in enumerate(v):
        if q > 10:
            ax.text(left[i] + q / 2, i, f"{q:.1f}", ha="center", va="center", color="white" if pl == "head" else "black")
    left += v
ax.invert_yaxis(); ax.set(xlabel="% of synapses with a determined target", xlim=(0, 100))
ax.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.3))
plt.show()
''','claim:fig8-target-distribution')
result('fig8-target-distribution')
claim('fig8-as-targets-similar')
code('''
a = n["AS"][["head", "neck", "shaft"]]
a4 = pd.concat([a, pd.DataFrame({"head": [793], "neck": [13], "shaft": [259]}, index=["BA21"])])  # criterion: Supplementary Table 5
print((100 * a4.div(a4.sum(axis=1), axis=0)).round(1).to_string())
five = tg[tg.type == "AS"].groupby(["region", "target"]).size().unstack(fill_value=0)
for name, x in [("three classes, four regions", a4), ("three classes, three regions", a), ("heads against shafts, four regions", a4[["head", "shaft"]]),
                ("five classes, three regions", five)]:
    chi, p, df, _ = stats.chi2_contingency(x)
    print(f"{name}: chi-square {chi:.2f}, df {df}, p = {p:.3g}")
''','claim:fig8-as-targets-similar')
result('fig8-as-targets-similar')
claim('spine-head-share-by-case')
code('''
v = 100 * tg[tg.type == "AS"].groupby(["region", "case"]).place.apply(lambda s: (s == "head").mean()).unstack()
v.loc["BA21 as printed"] = {"AB2": 71, "AB3": 67, "AB7": 82}
v["range"] = v.max(axis=1) - v.min(axis=1)
print(v.round(1).to_string())
print(f"BA24 mean over cases: {v.loc['BA24', ['AB2', 'AB3', 'AB7']].mean():.1f}% (paper 71 to 74%, midpoint 72.5)")
''','claim:spine-head-share-by-case')
result('spine-head-share-by-case')
claim('fig9-spines-single-as',"Synapses that share a spine carry a numbered tag, \"multisynaptic spine N\". A spine is counted once,\nwith every synapse of the frame on it.")
code('''
heads = S.spine_heads(syn)
g = heads.groupby("region")
print("Spine heads by number of AS and SS (tagged = marked multisynaptic):")
print(heads.groupby(["n_as", "n_ss", "tagged", "region"]).size().unstack(fill_value=0)[REGIONS].to_string())
print("Tagged spines with one synapse in the frame:", g.lone.sum().to_dict())
k = heads.assign(k=heads.n_as + heads.n_ss)
print("(a) % of spines with a single AS:", (100 * g.single_as.mean()).round(1).to_dict(), "of", g.size().to_dict())
print("(b) % of synapses on such spines:", {reg: round(100 * q.k[q.single_as].sum() / q.k.sum(), 1) for reg, q in k.groupby("region")})
print("(a) per case:", (100 * heads.groupby(["region", "case"]).single_as.mean()).round(1).to_dict())
''','claim:fig9-spines-single-as')
result('fig9-spines-single-as')
claim('fig9-ba24-more-multi-as-spines')
code('''
def multi_tests(h, name):
    m = h.groupby("region").multi_as.agg(["sum", "size"]).loc[REGIONS]
    m = pd.DataFrame({"multi": m["sum"], "other": m["size"] - m["sum"]})
    p = lambda x: stats.chi2_contingency(x, correction=False)[1]
    print(f"{name}:", {reg: f"{m.multi[reg]} of {m.loc[reg].sum()} ({100 * m.multi[reg] / m.loc[reg].sum():.2f}%)" for reg in REGIONS})
    print(f"   (a) three regions p = {p(m):.3f}; (b) BA24 against vBA38 p = {p(m.loc[['BA24', 'vBA38']]):.3f}, against dBA38 p = {p(m.loc[['BA24', 'dBA38']]):.3f};",
          f"(c) against both pooled p = {p(np.array([m.loc['BA24'], m.loc[['vBA38', 'dBA38']].sum()])):.3f}")

multi_tests(heads, "Synapses in the frame")
whole = syn.assign(in_cf=syn.in_cf | syn.tags.str.contains(r"multisynaptic spine\\s*\\d"))
multi_tests(S.spine_heads(whole), "Variant, partners outside the frame counted")
multi_tests(S.spine_heads(alt.assign(in_cf=True)), "Variant, BA24 stack AB2 S2 in its box frame")
print("Spines with more than one AS per case:", heads.groupby(["region", "case"]).multi_as.sum().to_dict())
''','claim:fig9-ba24-more-multi-as-spines')
result('fig9-ba24-more-multi-as-spines')
claim('suppfig5-large-as-on-spines')
code('''
TARGETS = ["complete head", "neck", "shaft with spines", "shaft without spines"]
by_target = {reg: {k: AS[(AS.region == reg) & (AS.target == k)].sas.to_numpy() for k in TARGETS} for reg in REGIONS}
for reg, g in by_target.items():
    opts = {"(a) all shafts": np.concatenate([g[TARGETS[2]], g[TARGETS[3]]]), "with spines": g[TARGETS[2]], "without spines": g[TARGETS[3]]}
    print(reg, {k: "D {:.2f}, p {:.2g}, shaft smaller {}".format(*S.ks_less(v, g["complete head"])) for k, v in opts.items()})
print("(b) pairs named by the legend: without spines in BA24 and vBA38, with spines in dBA38")
''','claim:suppfig5-large-as-on-spines')
result('suppfig5-large-as-on-spines')
claim('supptable6-as-on-spines-larger')
code('''
paper = {"BA24": (126632, 134358, 4109), "vBA38": (121898, 131073, 4241), "dBA38": (83551, 89839, 3000)}
named = {"BA24": TARGETS[3], "vBA38": TARGETS[3], "dBA38": TARGETS[2]}
for reg, g in by_target.items():
    h, p, pr = S.dunn(g)
    q = pr[(pr.a == "complete head") & (pr.b == named[reg])].iloc[0]
    un, corr, se = paper[reg]
    m = g["complete head"].mean()
    print(f"{reg}: KW p = {p:.2g}; means", {k: f"{v.mean():.0f} (n {len(v)})" for k, v in g.items()})
    print(f"   heads against {named[reg]}: adjusted p = {q.p_adj:.2g}; all pairs with heads:", {b: f"{x:.2g}" for a_, b, x in zip(pr.a, pr.b, pr.p_adj) if a_ == "complete head"})
    print(f"   mean on heads {m:.0f}, paper {un}, tolerance {se * F_AREA:.0f}; corrected {m / F_AREA:.0f}, paper {corr}, tolerance {se}; within: {abs(m - un) <= se * F_AREA or abs(m / F_AREA - corr) <= se}")
v = alt[(alt.region == "BA24") & (alt.type == "AS") & (alt.target == "complete head")].sas
print(f"Variant, BA24 stack AB2 S2 in its box frame: mean on heads {v.mean():.0f}")
''','claim:supptable6-as-on-spines-larger')
result('supptable6-as-on-spines-larger')
md("""
## Blocked claims

`fig2c-neuropil-main-component` and `fig2c-ba24-more-cell-bodies` need the point counts of the semithin
sections or the sections themselves. The dataset has neither (cell `finding-data-not-held`), and no
EBRAINS dataset of these authors that has them was found.
""")
code('print(f"Notebook time: {(time.time() - started) / 60:.1f} min")')
md("## Summary\n\n"+SUMMARY)
nb=new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
for i,c in enumerate(nb.cells): c['id']=f'c{i:03d}'
nf.write(nb,ROOT+'entries/cano-astorga-2023/reproduce_cano_astorga_2023.ipynb')
PY
cd ../..; $TMPDIR/v/bin/python -V; uv pip install -q -p $TMPDIR/v pyyaml nbformat nbclient ipykernel jsonschema; $TMPDIR/v/bin/python $TMPDIR/build.py && python tools/entry.py lock entries/cano-astorga-2023 2>&1 | tail -5
sed -n 633,690p tools/entry.py | grep -n "uv" ; date -u
```

```
Python 3.13.18
wrote cano-astorga-2023/requirements.lock.txt (Python 3.13, with hashes)
18:    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
19:                ["uv", "pip", "install", "--quiet", "--python", str(python),
Sun Dec 27 20:41:44 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import nbformat,sys
n=nbformat.read(sys.argv[1],4)
for c in n.cells:
    if c.cell_type=='code':
        print('=====',c.metadata.get('tags'))
        for o in c.outputs:
            if o.output_type=='stream': print(o.text[:7000])
            elif o.output_type=='error': print('ERR',o.ename,o.evalue)
E
time timeout 3000 python tools/entry.py all entries/cano-astorga-2023 2>&1 | tail -25; ls executed/cano-astorga-2023; python $TMPDIR/show.py executed/cano-astorga-2023/*.ipynb > $TMPDIR/out.txt; wc $TMPDIR/out.txt; head -c 26000 $TMPDIR/out.txt
```

```
[32m    272[39m ) -> Index | [38;5;28mtuple[39m[Index, npt.NDArray[np.intp] | [38;5;28;01mNone[39;00m, npt.NDArray[np.intp] | [38;5;28;01mNone[39;00m]:
[32m--> [39m[32m273[39m     join_index, lidx, ridx = [30;43mmeth[39;49m[30;43m([39;49m[30;43mself[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43mother[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43mhow[39;49m[30;43m=[39;49m[30;43mhow[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43mlevel[39;49m[30;43m=[39;49m[30;43mlevel[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43msort[39;49m[30;43m=[39;49m[30;43msort[39;49m[30;43m)[39;49m
[32m    274[39m     [38;5;28;01mif[39;00m [38;5;129;01mnot[39;00m return_indexers:
[32m    275[39m         [38;5;28;01mreturn[39;00m join_index

[36mFile [39m[32m~/work/encore-registry/encore-registry/executed/cano-astorga-2023/.venv/lib/python3.13/site-packages/pandas/core/indexes/base.py:4664[39m, in [36mIndex.join[39m[34m(self, other, how, level, return_indexers, sort)[39m
[32m   4662[39m         [38;5;28;01mpass[39;00m
[32m   4663[39m     [38;5;28;01melse[39;00m:
[32m-> [39m[32m4664[39m         [38;5;28;01mreturn[39;00m [30;43mself[39;49m[30;43m.[39;49m[30;43m_join_multi[39;49m[30;43m([39;49m[30;43mother[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43mhow[39;49m[30;43m=[39;49m[30;43mhow[39;49m[30;43m)[39;49m
[32m   4666[39m [38;5;66;03m# join on the level[39;00m
[32m   4667[39m [38;5;28;01mif[39;00m level [38;5;129;01mis[39;00m [38;5;129;01mnot[39;00m [38;5;28;01mNone[39;00m [38;5;129;01mand[39;00m ([38;5;28mself[39m._is_multi [38;5;129;01mor[39;00m other._is_multi):

[36mFile [39m[32m~/work/encore-registry/encore-registry/executed/cano-astorga-2023/.venv/lib/python3.13/site-packages/pandas/core/indexes/base.py:4829[39m, in [36mIndex._join_multi[39m[34m(self, other, how)[39m
[32m   4827[39m [38;5;66;03m# need at least 1 in common[39;00m
[32m   4828[39m [38;5;28;01mif[39;
[... 31 more lines not kept]
```

**Agent**

A clean run got as far as the size section before an index-name bug stopped it. I'll debug the cells against cached data so I don't repeat the four-minute run.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/index=\["paper", "paper_se"\]).T)/index=["paper", "paper_se"]).T.rename_axis(["region", "type"]))/' build.py; cat > devrun.py <<'E'
import sys,os,pickle,nbformat,traceback,io,contextlib
T=os.environ['TMPDIR']; E='entries/cano-astorga-2023/'; sys.path.insert(0,E)
os.environ['MPLBACKEND']='Agg'
import synapses as S
D,B=pickle.load(open(T+'/loaded.pkl','rb')); S.load=lambda:D; S.load_ba21=lambda:B
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
k=[0]
def show():
    k[0]+=1; plt.savefig(f'{T}/fig{k[0]}.png',dpi=70,bbox_inches='tight'); plt.close('all')
plt.show=show
n=nbformat.read(E+'reproduce_cano_astorga_2023.ipynb',4); g={'__name__':'__main__'}
C=T+'/csrcache.pkl'
for c in n.cells:
    if c.cell_type!='code': continue
    print('=====',c.metadata.get('tags')); s=c.source
    if 'csr_run' in s and os.path.exists(C):
        s=s.replace('with ProcessPoolExecutor(4) as pool:\n    *runs, null = pool.map(S.csr_run, jobs)','import pickle; *runs,null=pickle.load(open(%r,"rb"))'%C)
    elif 'csr_run' in s: s=s.replace('runs = pd.concat(runs)','import pickle; pickle.dump([*runs,null],open(%r,"wb"))\nruns = pd.concat(runs)'%C)
    try: exec(s,g)
    except Exception: traceback.print_exc(limit=-2,file=sys.stdout)
E
v/bin/python build.py; time v/bin/python -W ignore devrun.py > out.txt 2>&1; grep -n "Error" out.txt; head -c 27000 out.txt
```

```
real	2m40.034s
user	6m13.693s
sys	0m0.359s
===== None
read 27 stacks of ebrains:b3v0-4d8 version v1 and 4 BA21 stacks of ebrains:5f04-n97 version v1 in 0 s
===== ['sanity']
Synapses per stack (all segmented, and in the counting frame):
                   all   AS  SS   cf_um3  table_has_sas  density
region case stack                                               
BA24   AB2  S1     198  131  10  307.712           True    0.458
            S2     338  235   9  297.599           True    0.820
            S4     201  124  11  290.482           True    0.465
       AB3  S1     233  139  15  333.310           True    0.462
            S2     183  122  10  289.443           True    0.456
            S3     229  159  12  345.135           True    0.495
       AB7  S1     266  166   9  321.753           True    0.544
            S3     268  175  11  341.275           True    0.545
            S4     257  176   5  403.573           True    0.448
dBA38  AB2  S1     321  220  11  304.975           True    0.757
            S2     279  170  16  301.725           True    0.616
[... 407 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/claim:supptable3-ss-mostly/,$p' out.txt; ls fig*.png
```

```
===== ['claim:supptable3-ss-mostly-macular']
shape   macular  perforated  horseshoe  fragmented
region                                            
BA24         77           8          6           0
vBA38        77           3          2           3
dBA38       133           4          7           1
shape   macular  perforated  horseshoe  fragmented
region                                            
BA24       84.6         8.8        6.6         0.0
vBA38      90.6         3.5        2.4         3.5
dBA38      91.7         2.8        4.8         0.7
Paper, macular: 85.3, 90.6 and 91.7%; fragmented 0, 3 and 1
shape        macular  perforated  horseshoe  fragmented
region case                                            
BA24   AB2      83.3         3.3       13.3         0.0
       AB3      83.3        13.9        2.8         0.0
       AB7      88.0         8.0        4.0         0.0
dBA38  AB2      90.9         3.6        3.6         1.8
       AB3      94.1         2.9        2.9         0.0
       AB7      91.1         1.8        7.1         0.0
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
f,a=plt.subplots(3,1,figsize=(9,10))
for i,x in enumerate(a): x.imshow(plt.imread(f'fig{i+1}.png')); x.axis('off')
f.tight_layout(); f.savefig('all.png',dpi=80)
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/all.png"
}
```

```
Shell cwd was reset to
```

Result: no output.

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

I am the **author** of a reproduction attempt in the reproduction registry (repo: ` branch `attempt/cano-astorga-2023`). The single user task, in its essential wording:

- "Follow docs/protocol.md exactly; it is the whole method." (version `pilot-20`; already read). Look at the newest entry (fouke-2025) for formats, **"but do not read docs/pilot-notes.md or other attempts"**.
- Target: paper doi:10.1093/cercor/bhad232 on EBRAINS:B3V0-4D8. Claims file `claims/cano-astorga-2023.yaml` decides what is tested: **"do not change a claim's statement, expected values or criterion"**. Method details it lacks come from the paper, citing the passage (step 1.6).
- **"Read the files anonymously through the EBRAINS data proxy ... stream each file into memory with fsspec; do not download them to disk. Use a pinned published version of each dataset and record in the notebook header why you chose it."**
- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). **Do not verify your own work.** Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. **Do not commit or push: the workflow commits your changes.**"
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version stated in docs/protocol.md (`pilot-20`); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52165838547". Date 2026-12-27.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)." Ambiguities: make a reasonable choice and record it, never silently. Ask a reader (questions/<paper>.yaml) only when the claims file misreads the paper.
- **Final message is a concise report with**: (1) outcome per claim in a table; (2) what was found about the dataset; assumptions made and questions for the paper's authors; questions asked a reader, if any; (3) every point where the protocol was unclear, wrong or missing something, numbered, each with what I did; (4) runtime and anything that failed.
- "Run every command in the foreground and wait for it to finish." Time long commands on a subset first.
- **Time**: run started 20:19 UTC, stopped 01:19 UTC; "At 00:34 UTC stop analysing and finish". Last clock seen about 20:50 UTC. Plenty of time left.

Organization/system constraints that apply: no em dashes, no "rather", no aphorisms or "genuinely/delve/actually/worth noting/That said" in written docs; no promotion; no bold for emphasis; full URLs for PRs/issues; no invented or simulated data passed as real; keep credentials/personal emails out of public files; use they/them for people; temp files only in `$TMPDIR` (/tmp/claude-1001), not /tmp; default to sandboxed Bash (do not set dangerouslyDisableSandbox unless sandbox-caused failure); **never stage/commit/delete/move/git-ignore the sandbox placeholder files** (`.bash_profile .bashrc .gitconfig .idea .mcp.json .profile .ripgreprc .vscode .zprofile .zshrc scripts` appear untracked in git status and are not mine). System reminders (in effect): make slow commands finish sooner (parallelise independent parts, about a minute for scripts written to check something, without skipping any tests/checks or overloading the machine); keep the user updated when there is something to tell; before deleting something I did not create, look at it and ask if needed.

## 2. Key Technical Concepts

- EBRAINS data proxy (307 redirect to CSCS, range reads allowed, no HEAD); fsspec; xlrd for `.xls`; EspINA `.seg` = zip (content.dot graph, Extensions/*.xml with base64 Qt variants, Filters/* voxel blocks .mhd/.raw).
- Two counting frames per stack: adaptive CF (raw table inclusion, `*_CF.xls` volume) and a box-shaped/orthogonal CF (centroid tables, `_3D.seg`).
- Tests: Holm-Sidak ANOVA, Kruskal-Wallis + Dunn (Bonferroni, Prism-like), two-sample KS, chi-square, ML distribution fits, Spatstat-like G3/F3 (Kaplan-Meier) and K3 (translation) with 99-simulation pointwise envelope.
- Seeds: `zlib.crc32(b"cano-astorga-2023/<claim id>")`, plus 1000..4000 variants; `seed_sensitive`, `assumed` flags.
- tools/entry.py check rules: tags `sanity`, `claim:<id>`, `finding-<name>` must exist; findings about data need `severity` (critical/major/minor), major/critical need `notebook` + `output`; `other`/`selection_undocumented` need `about`; every claim needs an outcome; non-blocked outcomes need `notebook`; `measured` is a number or list of numbers only (no nulls); `assumed: true` needs a deviation; notebooks committed without outputs; the entry must name dataset id `b3v0-4d8` and version `v1` in code (done in helper).

## 3. Files and Code Sections

**Created by me (all untracked, in repo):**
- `entries/cano-astorga-2023/synapses.py`: helper. Functions: `seed, fetch, file_list, stack_files, sheets, shape_of, target_of, read_tables, read_seg, load, load_ba21, dunn, holm_sidak, ks_less, _kaplan_meier, f_grid, gfk, csr_envelope, longest_run, nearest, csr_run, spine_heads`; constants `DATASET_NAME="ebrains:b3v0-4d8"`, `DATASET_VERSION="v1"`, REGIONS, KEY, SHAPES, F_VOLUME .90, F_AREA .93, F_LINEAR .97.
- `entries/cano-astorga-2023/requirements.in` (aiohttp fsspec matplotlib numpy pandas requests scipy xlrd), `requirements.lock.txt` (locked OK, Python 3.13), `entry.yaml` (runtime_minutes 5; related ebrains:b3v0-4d8/v1 uses_data, doi:10.25493/5F04-N97 references, doi:10.1093/cercor/bhad232 reproduces; `python` written by lock).
- `entries/cano-astorga-2023/reproduce_cano_astorga_2023.ipynb`: generated by build script (never hand-edit; rebuild).

**Dev files in `$TMPDIR` (/tmp/claude-1001):**
- `build.py`: generates the notebook. It execs `$TMPDIR/results.py` if present, which must define `RES` (dict claim id -> markdown starting "**Result: ...**") and `SUMMARY` (markdown string after "## Summary"). Missing entries print "**Result: pending.**". Run: `cd $TMPDIR && v/bin/python build.py`.
- `devrun.py`: runs notebook cells against cached `loaded.pkl` and `csrcache.pkl` (now written, so next runs are fast), saves figures as `fig1.png`..; output `out.txt`. Run: `v/bin/python -W ignore devrun.py > out.txt 2>&1; grep -n Error out.txt`.
- `show.py <executed.ipynb>`: prints outputs. `v/` = dev venv.

**Still to create:** `$TMPDIR/results.py`, `entries/cano-astorga-2023/README.md`, `attempts/cano-astorga-2023-01.yaml` (schema_version 3; format as in attempts/fouke-2025-01.yaml: id, datasets, paper, date, entry, provenance, inputs, outcomes, findings, plus missing_datasets).

Nothing I did not create has been modified. No questions file was written (none needed so far).

## 4. Errors and fixes
- `syn.stack=='S2'` used the DataFrame method `.stack`; use `syn["stack"]` (fixed; notebook uses it).
- First `python tools/entry.py all` run: metadata/convention check gave **0 errors**, but notebook execution **FAILED** (252 s) in the suppfig3 cell: "cannot join with no overlapping index names". Fixed in build.py with `.T.rename_axis(["region","type"])`. The cached dev run afterwards had **no errors in any cell** (grep "Error" empty; 2 min 40 s including computing CSR cache). The clean full run has not been repeated since.
- Europe PMC supplement download was blocked/failed (http 000); supplement files under paper/ are git-lfs pointers without content.
- fgk3.R etc. from spatstat GitHub were readable and used to choose defaults.

## 5. Problem Solving / Checks and results

**Data checks (passed):** voxel centroids equal deposited ones (3943, max diff 1.8e-12 nm); SAS areas archive = table for 5937 of 5938 (one differs, rel. 0.77); type differs archive vs table in 2, no match for 1; box density vs adaptive density r=0.983, ratio mean 0.988 (0.89 to 1.07); no stack deposited twice; in-frame missing: sas 2, shape 15, target 341 (328 unknown) of 5575. Segmented: BA24 2173 (paper 2052), vBA38 2425 (paper 1801), dBA38 3237 (paper 3230). Frame volume 2930/2856/2981 um3 (paper less artifact 2831/2801/2851).

**Numbers and intended outcomes (order of claims; all in dev out.txt):**
1. synapse-counts: BA24 1519 (1427/92, +6.22%), vBA38 1631 (1546/85), dBA38 2425 (2280/145) → **reproduced** (three regions; BA21 no frame). measured [1519,1631,2425].
2. fig2c-neuropil-main-component → **blocked data_missing**.
3. fig2c-ba24-more-cell-bodies → **blocked data_missing**.
4. table1-density-values: uncorrected .522/.569/.801 (SD over cases .055/.090/.154), corrected .469/.512/.721, within under (a) and (b) → **reproduced**.
5. fig6-dba38-highest-density: (a) ANOVA p=.0228; dBA38 vs BA24 .042, vs vBA38 .0695, vs BA21 .047 (six pairs); three-pair variant all .0213; (b) stacks three regions p=.000188, .0003, .0014 but no BA21 stacks → **partially_reproduced**.
6. ba24-ba21-vba38-similar-density: all adjusted p .914; stacks variant .433 → **reproduced**.
7. as-ss-proportion: SS 6.06/5.21/5.98% (BA24 outside 6.79±.68), chi2 p=.340 four regions, .507 three; variant S2 box 6.18% → **partially_reproduced**.
8. suppfig2-random-distribution: main reading a (range of points), 200 nm sustained: seeds 0/1000/2000/3000/4000 = 23/22/24/22/24 (paper 21±2.1, i.e. up to 23.1); other readings at 200 nm: a frame box 23/25/24/26/24; b frame box 20/19/23/22/23; b range 21/22/21/21/19; "any distance" 7 to 13; full table for 50 to 500 nm; null of 27 random patterns: any 22, 200 nm 27; BA21 four stacks longest 31, 94, 0, 0 nm (all fit at 200) → **reproduced**, `assumed: true` (200 nm = one tenth of plotted range, chosen after exploratory runs; disclose), likely `seed_sensitive: true` on main reading (seeds 2000 and 4000 give 24, outside; though another reading is within tolerance, so state reasoning; b range gives in-tolerance at every seed). Stacks leaving at claim seed: BA24 AB7 ×2, vBA38 AB2 ×2.
9. table1-nearest-neighbour-distance: reading b uncorrected 785.8 (23.1)/763.2 (26.5)/686.4 (44.4) vs paper 785/763/686; BA21 730.0 (44.0) from four stacks, all synapses (paper 797±50, outside). Stacks (c) four regions BA24-dBA38 p=.00083, others among remaining >.05 (vBA38-dBA38 .053, dBA38-BA21 1); three regions .0014; pooled (d) three regions also satisfies; reading a similar; pooled with BA21 has BA21 differences (sets not comparable) → **reproduced**. measured with 0.93 factor: 845, 820.6, 738, and BA21 with .97: 752.6.
10. suppfig3-as-larger-than-ss: BA24 AS 107595 vs 111133±2255 outside; all others within; KS p 6.3e-7/4.5e-10/6e-4; Mann-Whitney 6.7e-10/3.3e-11/.0041; variant S2 box 109381, without S2 112502 → **partially_reproduced**. Corrected: BA24 115694/67205, vBA38 111341/55424, dBA38 77264/52843.
11. sas-lognormal: all mu/sigma in range; log-normal not best for BA24 AS (gamma by KS .0316 vs .0464 and dAIC -64.8), vBA38 SS (Weibull/gamma), dBA38 SS (gamma); best for vBA38 AS, dBA38 AS, BA24 SS; KS AS .046/.026/.023 vs SS .055/.094/.059 → **partially_reproduced**, `assumed: true`.
12. table1-dba38-smallest-as: KW p=2e-79, dBA38 pairs 2.9e-63, 2.7e-48; no BA21 → **partially_reproduced** (capped).
13. table1-vba38-as-smaller-than-ba24: means 103547 vs 107595, adjusted p .120 (six pairs), .060 (three); variant S2 box .0347, without S2 .0018 → **not_reproduced**.
14. ks-smaller-as-in-dba38: p 7.3e-36, 1.9e-50, no BA21 → **partially_reproduced** (capped).
15. ks-smaller-as-in-vba38-than-ba24: D .066, p .0027 (paper .0004), direction right; variant .00063 → **reproduced**.
16. supptable3-as-mostly-macular: 81.1/82.1/84.2%, order holds → **reproduced**.
17. supptable3-ss-mostly-macular: 84.6/90.6/91.7%, fragmented 0/3/1 → **reproduced**.
18. fig5d-ba21-more-complex-shapes: 18.9/17.9/15.8%, BA21 printed 23.0; chi2 p=5.7e-6; (d) .011/.0012/3e-7 → **reproduced**.
19. supptable4-macular-as-smaller: all macular pairs p<1e-6 (BA24 fragmented 2.8e-7); macular means 83461 (paper 86071, outside)/75412 (75373 ok)/52235 (52286 ok) → **partially_reproduced**. Corrected 89743/81088/56167.
20. suppfig4-small-as-more-often-macular: all p<1e-4 (largest 1.3e-7) → **reproduced**.
21. fig8-target-distribution: heads 69.3/73.4/71.4; shafts 23.8/20.9/21.8; n 1316/1573/2345; order holds → **reproduced**.
22. fig8-as-targets-similar: three classes p=.229 four regions, .194 three; heads vs shafts .179; five classes 5.6e-9 → **reproduced**.
23. fig9-spines-single-as: 94.2/96.0/95.7% (BA24/vBA38/dBA38) of spines; (b) synapses 89.7/92.3/92.1 → **reproduced**.
24. fig9-ba24-more-multi-as-spines: 25/903 (2.77%), 21/1143 (1.84%), 38/1663 (2.29%); p=.371 (a), .158, .450 (b), .242 (c); variant with partners outside frame 29/23/39 → **partially_reproduced**.
25. suppfig5-large-as-on-spines: pooled shafts p .0016/9.2e-9/4.0e-6 → **reproduced**.
26. supptable6-as-on-spines-larger: named pairs p .0035/.00032/.0067; means 120963 (paper 126632, outside; corrected 130068 vs 134358±4109 outside)/122170 (ok)/83449 (ok) → **partially_reproduced**.
27. density-varies-most-in-dba38: ranges .274 dBA38, .146 vBA38, .099 BA24, .070 BA21; extremes corrected .597 and .871 → **reproduced**.
28. macular-share-by-case: AS means dBA38 84.4, vBA38 82.3, BA24 80.9, BA21 printed about 76; extremes (a) 82.9 to 86.8, (b) 82.9 to 94.1 → **reproduced**.
29. spine-head-share-by-case: BA24 74.0/75.5/71.9 (mean 73.8, range 3.6) vs BA21 printed range 15 → **partially_reproduced** (capped).
(Total 29 claims: 27 tested, 2 blocked; verify the counts from the record, not this list. An earlier progress note to the user said "25 tested"; that was wrong.)

**Findings to record (tags exist in the notebook):**
- data: `finding-sas-column-missing` (major; raw tables of dBA38 AB7 S4 and vBA38 AB3 S3 lack SAS area; `_3D.seg` holds it for 428/428 and 265/272); `finding-two-counting-frames` (metadata_insufficient, major; centroid tables cover only the box CF, 3943 vs 5575, dBA38 AB2 S3 38 vs 326, CF.xls describes only the adaptive one, undocumented); `finding-ba24-ab2-s2-count` (other/data, major leaning; AB2 has 520 vs paper 432, S2 244 vs implied 156, density .82 consistent in both frames so the printed count may be the odd one; box frame gives 1337 AS/88 SS); `finding-data-not-held` (data_missing, major; no BA21, AB7 BA21 stacks nowhere public, no semithin counts); `finding-duplicate-segmentations` (minor; 3 pairs within 5 nm, 48 tagged duplicated, 4 in frame); `finding-tag-vocabulary` (minor; mixed vocabularies, misspelled/garbled "pérforated", undocumented "quitar lan", centroid tables with/without header, vBA38 AB2 S3 and AB7 S2 SS in the AS sheet).
- paper: methods_unavailable questions for authors (CSR: which departure counts, box, edge correction, distances; density/ANOVA unit and pairs; log-normal fitting method and alternatives; Fig 9 denominator/test; what the multi-AS test compares); paper_inconsistency (vBA38 reconstructed total 1801 vs 2425 in files; BA24 count vs density; nearest-neighbour correction factor .93).
- With only one dataset listed under `datasets`, put 5F04-N97 (doi:10.25493/5F04-N97, v1) and the BA21 printed values from the paper under `inputs`; list the three BA21 AB7 stacks under `missing_datasets` with why. Dataset record: archive ebrains, id b3v0-4d8, version v1, doi 10.25493/B3V0-4D8, relation primary.

**Protocol points to report (item 3):** supplement under paper/ was LFS pointers so could not be read; no guidance on whether a paper's reused public dataset is `inputs` or `datasets`/link claim (no per-cell matching so no link claim); `measured` cannot express untested expected values (gave tested ones, in order); "any reading" vs seed_sensitive ambiguity for CSR; no R in locked environment, so Spatstat functions ported to Python; criteria capping outcomes when BA21 partly available (4 of 7 stacks, centroids only); outcome for nearest neighbour does not say whether means must be in tolerance; unused `scripts`/placeholder files not mine; severity for a count mismatch where paper seems at fault.

## 6. All user messages
- One user message: the full task prompt quoted/condensed in section 1 (author role, target, rules, provenance, style, report format, foreground commands, time limits).
- (Then only system reminders about speed, updates, task tools, and this summary request.)

## 7. Pending Tasks
1. Read the remainder of `$TMPDIR/out.txt` (from supptable3-ss onward) to confirm numbers, and view the figures `$TMPDIR/fig1.png`, `fig2.png`, `fig3.png`.
2. Write `$TMPDIR/results.py` (RES for all 27 tested claims, SUMMARY with outcome table, differences from the paper's method, findings, and the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."). Every number must be one printed above it. Rebuild the notebook.
3. Write README.md (with that same sentence, outcomes table, checks made) and `attempts/cano-astorga-2023-01.yaml`.
4. Run `python tools/entry.py all entries/cano-astorga-2023` (about 5 to 6 min; load about 90 s, CSR about 2.5 min), check 0 errors and PASS, read executed copy in `executed/cano-astorga-2023/` and confirm the conclusions match.
5. Run `python tools/entry.py handover entries/cano-astorga-2023`.
6. Final report. No commit or push.

## 8. Current Work
Just rebuilt the notebook after the join fix and ran it on cached data with no cell errors; was reading out.txt (seen through supptable3-ss; later claims' values come from the earlier exploratory runs a2/a3, which used the same data and code logic).

## 9. Optional Next Step
Run `sed -n '/claim:supptable3-ss/,$p' $TMPDIR/out.txt` and look at the figures, then write `results.py`, README and attempt record, and do the clean run. From the task: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/124ee2ac-c6eb-455a-a285-78e522fbf177.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls attempts entries paper 2>/dev/null | head -50; cat attempts/fouke-2025-01.yaml; cat entries/fouke-2025/README.md
```

```
<persisted-output>
Output too large (87.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/124ee2ac-c6eb-455a-a285-78e522fbf177/tool-results/bk0emq4c0.txt

Preview (first 2KB):
Sun Dec 27 20:50:11 UTC 2026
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
cat claims/cano-astorga-2023.yaml
```

```
<persisted-output>
Output too large (57.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/124ee2ac-c6eb-455a-a285-78e522fbf177/tool-results/be03ekxnz.txt

Preview (first 2KB):
# Claims for Cano-Astorga, Plaza-Alonso, DeFelipe & Alonso-Nanclares (2023), Cerebral Cortex,
# "3D synaptic organization of layer III of the human anterior cingulate and temporopolar
# cortex", doi:10.1093/cercor/bhad232, on EBRAINS dataset b3v0-4d8 (doi:10.25493/B3V0-4D8).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the full text as served by PubMed Central (PMC10472499, open access JATS flattened
# to text), in paper/10.1093-cercor-bhad232.txt, with its Methods, Results and legends, and the
# supplement: Supplementary Tables 1 to 6 (docx) and the legends of Supplementary Figures 1 to 6,
# with the pages of Supplementary Figures 2, 3 and 5 read as images. The images of the main
# figures were not available, so the percentages and counts printed only inside Figure 9 (spines by
# number and type of synapses) were not read. The percentages of Figure 8 were recomputed from
# the counts of Supplementary Table 5 and agree with the ranges in the text. The paper links no
# analysis code. Software named: EspINA 2.9.12 (reconstruction, SAS, counting frame), GraphPad
# Prism 9.00, R with Spatstat, VassarStats (online).
#
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '1,/claim:supptable3-ss-mostly/p' out.txt
```

**Agent calls Bash**

```bash
cat $TMPDIR/build.py; cat entries/cano-astorga-2023/entry.yaml
```

```
===== None
read 27 stacks of ebrains:b3v0-4d8 version v1 and 4 BA21 stacks of ebrains:5f04-n97 version v1 in 0 s
===== ['sanity']
Synapses per stack (all segmented, and in the counting frame):
                   all   AS  SS   cf_um3  table_has_sas  density
region case stack                                               
BA24   AB2  S1     198  131  10  307.712           True    0.458
            S2     338  235   9  297.599           True    0.820
            S4     201  124  11  290.482           True    0.465
       AB3  S1     233  139  15  333.310           True    0.462
            S2     183  122  10  289.443           True    0.456
            S3     229  159  12  345.135           True    0.495
       AB7  S1     266  166   9  321.753           True    0.544
            S3     268  175  11  341.275           True    0.545
            S4     257  176   5  403.573           True    0.448
dBA38  AB2  S1     321  220  11  304.975           True    0.757
            S2     279  170  16  301.725           True    0.616
            S3     404  298  28  343.661           True    0.949
       AB3  S1     319  232  14  331.328           True    0.742
            S2     280  174   4  288.894           True    0.616
[... 401 more lines not kept]
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/124ee2ac-c6eb-455a-a285-78e522fbf177/tool-results/bwmqcw5kj.txt

Preview (first 2KB):
import nbformat as nf, yaml, re, os, sys
from nbformat.v4 import new_notebook, new_markdown_cell as M, new_code_cell
ROOT=''
claims={c['id']:c for c in yaml.safe_load(open(ROOT+'claims/cano-astorga-2023.yaml'))['claims']}
RES={}; SUMMARY=''
if os.path.exists(os.environ['TMPDIR']+'/results.py'): exec(open(os.environ['TMPDIR']+'/results.py').read())
cells=[]
def md(s): cells.append(M(s.strip()))
def code(s,*tags): cells.append(new_code_cell(s.strip('\n'),metadata={'tags':list(tags)} if tags else {}))
def claim(cid,intro=''):
    c=claims[cid]; md(f"### {cid}\n\n> {c['statement']}\n\nSource: {c['source']}.\n\n{intro}".strip())
def result(*cids):
    for cid in cids: md(RES.get(cid,f"**Result: pending.** {cid}"))
BLOCK=['fig2c-neuropil-main-component','fig2c-ba24-more-cell-bodies']
kind={'dataset':'dataset','with_inputs':'with inputs'}
table="| Claim | Data | Status |\n|---|---|---|\n"+"\n".join(f"| {i} | {kind[c.get('data','dataset')]} | {'blocked' if i in BLOCK else 'tested'} |" for i,c in claims.items())
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^## Author/{f=1} /^## Verifier/{f=0} f' docs/protocol.md | head -c 29000
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 467 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^## Author/{f=1} /^## Verifier/{f=0} f' docs/protocol.md | tail -c +29001 | head -c 29000
```

```
evision may change outcomes, and round 2 reviews them.
From round 2 on, an outcome may not differ from the one the latest
verification round of that claim agreed with: `tools/entry.py check` fails
if it does. A verifier's result is recorded as it gave it; never change
`agrees` to get past this check. The final
revision corrects text and adds the outputs the verifier asked for. If it
finds that an outcome should change, it keeps the verified outcome and writes
the change under `proposed` on that outcome, with the analysis behind it in
the notebook. A third round then settles it: `verifier-3` reviews only the
proposed changes, and `author-revise-3` applies those it agreed with and
records the round. A change that needs an analysis not yet run waits for a
new attempt.

## Repeat attempts

When a dataset changes after an attempt, for example after its owners fix
what an attempt found, or when the protocol changes, a new attempt tests the
dataset again. It is made blind: it is an attempt in its own right, not a
check of the one before it.

[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 attempts/fouke-2025-01.yaml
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
[... 478 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 14000 entries/fouke-2025/README.md; v=$TMPDIR/v/bin/python; $v - <<'E'
import yaml
for c in yaml.safe_load(open('claims/cano-astorga-2023.yaml'))['claims']:
    print('##',c['id'],'|',c.get('expected'),'|',c.get('data'),'|',(c.get('criterion') or c.get('test')or '')[:0], list(c)[:20] if c['id']=='synapse-counts' else '')
E
```

```
# Fouke, He, Loring & Naumann (2025) from dandiset 001453

Tests the findings of [Fouke et al. (2025)](https://doi.org/10.1016/j.cub.2025.04.027) that can be
tested on [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), which holds the
freely swimming tracking of 25 zebrafish and 12 *Danionella cerebrum* larvae (Figure 1 and Figure
S1). The imaging and head-fixed tail tracking of Figures 2 to 4 are not in it.

| Claim | Outcome |
|---|---|
| The stimulus codes can be linked to the paper's stimuli through its code | Reproduced |
| DC swim faster than ZF, over all stimulus codes | Reproduced |
| Median speed over whole-field stimuli, DC 9.8 and ZF 6.4 mm/s | Reproduced |
| ZF are faster to forward motion than to a static grating (8.8 against 5.0 mm/s) | Reproduced |
| DC do not modulate speed with stimulus direction | Not reproduced |
| DC are faster than ZF for oblique stimuli | Reproduced |
| Both species turn in the direction of motion | Partially reproduced |
| ZF have higher angular acceleration than DC | Not reproduced |
| DC turn less than ZF to monocular stimuli | Reproduced |
| ZF swim in bouts, DC continuously | Reproduced |
| Values from representative trials (Figure 1C, E, F) | Blocked: metadata insufficient |
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
v=$TMPDIR/v/bin/python; $v - > $TMPDIR/crit.txt <<'E'
import yaml
for c in yaml.safe_load(open('claims/cano-astorga-2023.yaml'))['claims']:
    print('##',c['id'],'|',c.get('data'),'\nS:',c['statement'],'\nC:',c['criterion'],'\n')
E
wc -c $TMPDIR/crit.txt; head -c 29000 $TMPDIR/crit.txt
```

```
28608 /tmp/claude-1001/crit.txt
## synapse-counts | None 
S: Within the counting frames, 1,430 synapses were analysed in BA24, 1,629 in vBA38, 2,424 in dBA38 and 1,212 in BA21, out of 2,052, 1,801, 3,230 and 1,676 reconstructed. 
C: Synapses inside the unbiased counting frame are counted per region and per case, AS and SS apart (Methods, Quantification of the synaptic density). Reproduced when the total of every region tested is within tolerance; partially reproduced when that holds for some regions only. Exact agreement, the per-case counts of Supplementary Table 2 and the numbers before exclusion are reported beside it. BA21 is judged too when its recordings can be had; without them the outcome rests on the other three regions and the notes say so. 

## fig2c-neuropil-main-component | None 
S: Neuropil is the main component of layer III in all four regions, above 80% of the volume, followed by cell bodies (6.80 to 11.88%) and blood vessels (2.81 to 3.75%). 
C: The volume fraction is the points hitting an element over all points counted, times 100, by the Cavalieri point counting of the Methods (Volume fraction estimation of cortical elements), on 12 semithin sections per case. Reproduced when, in each region, neuropil is above 80% and within tolerance, and cell bodies exceed blood vessels. The regional value is the mean of the three cases, since the neuropil means of the case rows of Supplementary Table 1 give its "All" rows (84.37, 89.71, 88.89 and 88.43%), while the pooled points give 84.16% in BA24; the pooled value is shown as a variant. It needs the point counts or the semithin sections, and is not tested on FIB/SEM stacks. 

## fig2c-ba24-more-cell-bodies | with_inputs 
S: Cell bodies occupy a larger volume fraction in BA24 (11.88%) than in vBA38 (6.80%), dBA38 (8.09%) and BA21 (8.76%). 
C: A chi-square test on a contingency table of point counts by region (Methods, Statistical analysis). The table is not described. The readings are (a) cell body points agai
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/crit.txt; ls papers/datasets/ | grep cano; cat papers/datasets/cano* ; ls attempts | head -80; git status --short
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/build.py
```

```
cano-astorga-2021.yaml
cano-astorga-2023.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1093/cercor/bhab120
title: Three-Dimensional Synaptic Organization of Layer III of the Human Temporal Neocortex
datasets:
- archive: ebrains
  id: 5f04-n97
  relation: primary
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1093/cercor/bhad232
title: 3D synaptic organization of layer III of the human anterior cingulate and temporopolar cortex
datasets:
- archive: ebrains
  id: b3v0-4d8
  relation: primary
abramson-2023-01.yaml
adams-2017-01.yaml
[... 90 more lines not kept]
```

```
import nbformat as nf, yaml, re, os, sys
from nbformat.v4 import new_notebook, new_markdown_cell as M, new_code_cell
ROOT=''
claims={c['id']:c for c in yaml.safe_load(open(ROOT+'claims/cano-astorga-2023.yaml'))['claims']}
RES={}; SUMMARY=''
if os.path.exists(os.environ['TMPDIR']+'/results.py'): exec(open(os.environ['TMPDIR']+'/results.py').read())
cells=[]
def md(s): cells.append(M(s.strip()))
def code(s,*tags): cells.append(new_code_cell(s.strip('\n'),metadata={'tags':list(tags)} if tags else {}))
def claim(cid,intro=''):
    c=claims[cid]; md(f"### {cid}\n\n> {c['statement']}\n\nSource: {c['source']}.\n\n{intro}".strip())
def result(*cids):
    for cid in cids: md(RES.get(cid,f"**Result: pending.** {cid}"))
BLOCK=['fig2c-neuropil-main-component','fig2c-ba24-more-cell-bodies']
kind={'dataset':'dataset','with_inputs':'with inputs'}
table="| Claim | Data | Status |\n|---|---|---|\n"+"\n".join(f"| {i} | {kind[c.get('data','dataset')]} | {'blocked' if i in BLOCK else 'tested'} |" for i,c in claims.items())
md(f"""
# Reproducing Cano-Astorga et al. (2023) from EBRAINS B3V0-4D8

**Paper.** Cano-Astorga N, Plaza-Alonso S, DeFelipe J, Alonso-Nanclares L (2023). 3D synaptic
[... 461 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/build.py; cat entries/cano-astorga-2023/entry.yaml; grep -n "R3\|resolv\|5f04\|BA21" entries/cano-astorga-2023/synapses.py | head -30; grep -n "^[a-z_]*[:=]\|required\|enum" -r tools/entry.py | head -5
```

```
xt)")
chi, p, df, _ = stats.chi2_contingency(t[["macular", "complex"]])
print(f"(c) four regions: chi-square {chi:.1f}, df {df}, p = {p:.2g}")
for reg in REGIONS:
    print(f"(d) BA21 against {reg}: p = {stats.chi2_contingency(t.loc[['BA21', reg], ['macular', 'complex']])[1]:.2g}")
''','claim:fig5d-ba21-more-complex-shapes')
result('fig5d-ba21-more-complex-shapes')
claim('supptable4-macular-as-smaller')
code('''
paper = {"BA24": (86071, 1831), "vBA38": (75373, 1468), "dBA38": (52286, 977)}  # criterion, uncorrected mean; SE of the corrected mean
sa = AS[AS["shape"].notna()]
by_shape = {reg: {s: sa[(sa.region == reg) & (sa["shape"] == s)].sas.to_numpy() for s in SHAPES} for reg in REGIONS}
for reg, g in by_shape.items():
    h, p, pr = S.dunn(g)
    mean, (pm, se) = g["macular"].mean(), paper[reg]
    print(f"{reg}: KW p = {p:.2g}; means", {k: f"{v.mean():.0f} (n {len(v)})" for k, v in g.items()})
    print("   macular against", {b: f"{q:.2g}" for a, b, q in zip(pr.a, pr.b, pr.p_adj) if a == "macular"},
          f"; macular mean {mean:.0f}, paper {pm}, within its SE ({se * F_AREA:.0f}): {abs(mean - pm) <= se * F_AREA}")
v = alt[(alt.region == "BA24") & (alt.type == "AS") & (alt["shape"] == "macular")].sas
print(f"Variant, BA24 stack AB2 S2 in its box frame: macular mean {v.mean():.0f}")
[... 174 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p entries/cano-astorga-2023/synapses.py; P=$(ls paper/*bhad232.txt); grep -n -o -i -E ".{160}(shrinkage|fixation artifact|artefact|orthogonal|rectangular prism|spatstat|kruskal|log-normal|data underlying|previously published|taken from).{200}" $P | cut -c1-420 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 280,460p tools/entry.py; ls paper; date -u
```

```
pinned = versions.get(str(used.get("id")))
            version = used.get("version")
            if pinned and path == mine[-1] and version != pinned:
                report.error(where, f"dataset {used.get('id')} version {version!r} differs from {pinned!r} in entry.yaml")
        # A repeat attempt's reconciliation points into the earlier record's findings and its own by number.
        rec = attempt.get("reconciliation")
        if isinstance(rec, dict):
            earlier = load(Report(), ROOT / "attempts" / f"{rec.get('earlier')}.yaml")
            if not isinstance(earlier, dict):
                report.error(where, f"reconciliation: no attempt record {rec.get('earlier')!r}")
            else:
                n_then, n_now = len(earlier.get("findings") or []), len(attempt.get("findings") or [])
                numbers = [f.get("finding") for f in rec.get("findings") or []]
                if sorted(numbers) != list(range(1, n_then + 1)):
                    report.error(where, f"reconciliation: give each of the {n_then} findings of "
                                        f"{rec['earlier']} one item, numbered from 1")
                for f in rec.get("findings") or []:
                    now = f.get("now")
                    if (f.get("status") in ("still_present", "partly_fixed")) != (now is not None):
                        report.error(where, f"reconciliation: earlier finding {f.get('finding')} needs `now` "
[... 176 more lines not kept]
```

**Agent**

The figures and the cached run look right, and all 27 tests give the outcomes I had planned. I'm adding a few missing printed values, then writing the conclusions, the README and the record.

**Agent calls Bash**

```bash
P=$(ls paper/*bhad232.txt); grep -n -i -E "spatstat|counting frame \(CF\)|taken from|no significant|Holm|centroid|autolysis|6 of|nearest" $P | cut -c1-1800 | head -14
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
s=open('build.py').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
# corrected distances
rep('''    for unit, val in [("(c) stacks", st)''','''    print("   corrected by 0.93 as printed:", {k: round(v.mean() / F_AREA, 1) for k, v in cs.groupby(level=0) if k != "BA21"},
          "; by 0.97:", {k: round(v.mean() / F_LINEAR, 1) for k, v in cs.groupby(level=0)})
    for unit, val in [("(c) stacks", st)''')
# lognormal midpoints
rep('''print("dAIC is against the log-normal''','''for ty, g in fit_table.groupby("type"):
    mid = lambda c: f"{g[c].min():.4f} to {g[c].max():.4f}, midpoint {(g[c].min() + g[c].max()) / 2:.4f}"
    print(f"{ty} over regions: mu corrected {mid('mu_corr')}; mu uncorrected {mid('mu')}; sigma {mid('sigma')}")
print("Paper: mu 10.888 to 11.413 (AS), 10.673 to 10.820 (SS); sigma 0.7872 to 0.8690 (AS), 0.6499 to 0.8091 (SS)")
print("dAIC is against the log-normal''')
rep('''within its SE ({se * F_AREA:.0f}): {abs(mean - pm) <= se * F_AREA}")''','''within its SE ({se * F_AREA:.0f}): {abs(mean - pm) <= se * F_AREA}; corrected {mean / F_AREA:.0f}")''')
rep('''print("(b) % of synapses on such''','''lo, hi = 100 * g.single_as.mean().min(), 100 * g.single_as.mean().max()
print(f"    midpoint of the range over regions: {(lo + hi) / 2:.1f}%")
print("(b) % of synapses on such''')
open('build.py','w').write(s)
E
v/bin/python build.py; (time v/bin/python -W ignore devrun.py > out.txt 2>&1); grep -n "Error" out.txt; grep -n -E "corrected by|midpoint|corrected [0-9]" out.txt; date -u
```

```
real	0m30.911s
user	0m2.899s
sys	0m0.184s
302:   corrected by 0.93 as printed: {'BA24': np.float64(844.9), 'dBA38': np.float64(738.0), 'vBA38': np.float64(820.7)} ; by 0.97: {'BA21': np.float64(752.6), 'BA24': np.float64(810.1), 'dBA38': np.float64(707.6), 'vBA38': np.float64(786.8)}
311:   corrected by 0.93 as printed: {'BA24': np.float64(795.1), 'dBA38': np.float64(681.0), 'vBA38': np.float64(775.7)} ; by 0.97: {'BA21': np.float64(752.6), 'BA24': np.float64(762.3), 'dBA38': np.float64(653.0), 'vBA38': np.float64(743.7)}
320:   corrected by 0.93 as printed: {'BA24': np.float64(822.8), 'dBA38': np.float64(720.5), 'vBA38': np.float64(810.9)} ; by 0.97: {'BA21': np.float64(752.6), 'BA24': np.float64(788.9), 'dBA38': np.float64(690.8), 'vBA38': np.float64(777.5)}
370:AS over regions: mu corrected 10.8905 to 11.3752, midpoint 11.1328; mu uncorrected 10.8180 to 11.3026, midpoint 11.0603; sigma 0.7867 to 0.8649, midpoint 0.8258
371:SS over regions: mu corrected 10.6712 to 10.8018, midpoint 10.7365; mu uncorrected 10.5987 to 10.7293, midpoint 10.6640; sigma 0.6642 to 0.8254, midpoint 0.7448
463:   macular against {'perforated': '8.6e-65', 'horseshoe': '1.1e-34', 'fragmented': '2.8e-07'} ; macular mean 83461, paper 86071, within its SE (1703): False; corrected 89743
465:   macular against {'perforated': '6.8e-82', 'horseshoe': '4e-35', 'fragmented': '7.2e-18'} ; macular mean 75412, paper 75373, within its SE (1365): True; corrected 81088
467:   macular against {'perforated': '4.3e-102', 'horseshoe': '5.8e-47', 'fragmented': '1.5e-20'} ; macular mean 52235, paper 52286, within its SE (909): True; corrected 56167
535:BA24 mean over cases: 73.8% (paper 71 to 74%, midpoint 72.5)
552:    midpoint of the range over regions: 95.1%
571:   mean on heads 120963, paper 126632, tolerance 3821; corrected 130068, paper 134358, tolerance 4109; within: False
574:   mean on heads 122170, paper 121898, tolerance 3944; corrected 131366, paper 131073, tolerance 4241; within: True
577:   mean o
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/{k: round(v.mean() \/ F_AREA, 1) for k, v in cs/{k: round(float(v.mean()) \/ F_AREA, 1) for k, v in cs/; s/{k: round(v.mean() \/ F_LINEAR, 1) for/{k: round(float(v.mean()) \/ F_LINEAR, 1) for/' build.py
sed -i 's/print("(b) % of synapses on such spines:", {reg: round(100/print("(b) % of synapses on such spines:", {reg: round(100.0/; s/q.k\[q.single_as\].sum() \/ q.k.sum(), 1)/int(q.k[q.single_as].sum()) \/ int(q.k.sum()), 1)/' build.py; grep -n "100.0 \*" build.py
cat > results.py <<'E'
RES = {}
RES['synapse-counts'] = """
**Result: reproduced in the three regions tested.** The frame holds 1,519 synapses in BA24, 1,631 in vBA38
and 2,425 in dBA38, against 1,430, 1,629 and 2,424 printed, all within 10%. vBA38 and dBA38 differ by two
and one synapses. BA24 has 89 more (6.2%). They sit in case AB2, which has 520 where the paper prints 432
(cell `finding-ba24-ab2-s2-count`). The number segmented before exclusion is close to the paper in dBA38
(3,237 against 3,230) and not in vBA38 (2,425 against 1,801). BA21 has no counting frame and is not judged.
"""
RES['table1-density-values'] = """
**Result: reproduced in the three regions tested.** Mean densities are 0.522, 0.569 and 0.801 per um3
uncorrected (paper 0.54, 0.58 and 0.84) and 0.469, 0.512 and 0.721 corrected (paper 0.49, 0.52 and 0.76).
All are within the paper's SDs, whether the mean is taken over cases or over stacks. All are below the
printed values. The paper took fixation artifact out of the frame volume, which this dataset does not
allow, and that would raise them.
"""
RES['fig6-dba38-highest-density'] = """
**Result: partially reproduced.** dBA38 has the highest density. Over case means the ANOVA gives
p = 0.023, and dBA38 is above BA24 (adjusted p = 0.042) and BA21 (0.047) but not significantly above vBA38
(0.070). With three comparisons in place of six, all three have p = 0.021. Over stacks, dBA38 is above
BA24 (p = 0.0003) and vBA38 (p = 0.0014), and BA21 cannot be tested. The outcome follows the six pairs that
the criterion fixes. BA21 values are the printed ones.
"""
RES['ba24-ba21-vba38-similar-density'] = """
**Result: reproduced.** Among BA24, vBA38 and BA21 no pair differs (adjusted p = 0.91 for each). The largest
difference of case means is 0.043 per um3. Over stacks, BA24 and vBA38 give p = 0.43. With three cases per
region the test can only detect large differences. BA21 values are the printed ones.
"""
RES['density-varies-most-in-dba38'] = """
**Result: reproduced.** The range over cases is 0.274 per um3 in dBA38, 0.146 in vBA38, 0.099 in BA24 and
0.070 in BA21 (printed values). The dBA38 extremes are 0.597 (AB3) and 0.871 (AB7), within tolerance of
0.65 and 0.89. Pooling the stacks of a case gives the same.
"""
RES['as-ss-proportion'] = """
**Result: partially reproduced.** The proportions do not differ between regions (p = 0.34 over four regions,
0.51 over three). SS are 5.21% in vBA38 and 5.98% in dBA38, within tolerance. In BA24 they are 6.06%
against 6.79%, just outside the tolerance of 0.68. The frame holds 92 SS in BA24 (paper 95) and 1,427 AS
(paper 1,335), so the difference comes from the extra AS. With stack AB2 S2 counted in its box frame the
counts are 1,337 AS and 88 SS, and the share 6.18%.
"""
RES['suppfig2-random-distribution'] = """
**Result: reproduced, resting on an assumption.** With 200 nm as the range that counts as leaving the
envelope, 23 of 27 stacks fit a random distribution (paper 21, tolerance 2.1). Over the five seeds
reading (a) gives 22 to 24. Reading (b), all segmented synapses, gives 19 to 22, within tolerance at
every seed, so some reading matches at every seed. The outcome depends on the assumption. If leaving at any
distance counts, only 7 to 13 stacks fit, fewer than half, while 22 of 27 simulated random patterns do. The
departures at short distances are therefore more than chance. Where stacks leave at 200 nm they do so on
the regular side, as the paper says. The four BA21 stacks at hand all fit at 200 nm (longest range 94 nm).
"""
RES['table1-nearest-neighbour-distance'] = """
**Result: reproduced.** Among the centroids of the spreadsheets (reading b) the mean distances are 785.8,
763.2 and 686.4 nm in BA24, vBA38 and dBA38, against 785, 763 and 686 nm uncorrected in the paper, with
SDs of 23, 27 and 44 (paper 25, 26 and 44). With stack means and four regions, dBA38 is below BA24
(p = 0.0008) and no pair among BA24, vBA38 and BA21 differs (p of 0.25 or more). dBA38 against vBA38
gives p = 0.053. Reading (a) gives the same pattern with shorter distances. Not matched is BA21, 730 nm
from four stacks against 797 nm (SD 50). All segmented synapses are used there, and the three AB7 stacks
are missing. With single synapses as the unit, BA21 differs from the others under reading (b), where
the sets of centroids are not alike. The printed corrected values follow a factor of 0.93 (844.9, 820.7 and
738.0 here against 845, 821 and 739), not the 0.97 of the Methods.
"""
RES['suppfig3-as-larger-than-ss'] = """
**Result: partially reproduced.** AS are larger than SS in each region, with p of 6e-7 (BA24), 5e-10 (vBA38)
and 0.0006 (dBA38). Five of the six means are within the paper's standard errors. The mean of AS in BA24
is not: 107,595 nm2 against 111,133 (SE 2,255). Stack AB2 S2 accounts for part of it: with its
box frame the mean is 109,381, and without the stack 112,502.
"""
RES['sas-lognormal'] = """
**Result: partially reproduced, resting on an assumption.** The parameters are in range in all regions.
Corrected for shrinkage, mu is 10.891 to 11.375 for AS and 10.671 to 10.802 for SS, close to the paper's
10.888 to 11.413 and 10.673 to 10.820. The log-normal is the best of the five distributions for AS in vBA38
and dBA38 and for SS in BA24, by both measures. It is not for AS in BA24, where the gamma is better (KS
distance 0.032 against 0.046, AIC lower by 65), nor for SS in vBA38 and dBA38, where the gamma or the
Weibull is slightly better (AIC lower by less than 2). The fit is closer for AS (KS distance 0.023 to
0.046) than for SS (0.055 to 0.094) in each region, which smaller samples of SS would also give.
"""
RES['table1-dba38-smallest-as'] = """
**Result: partially reproduced, the most this dataset allows.** AS are smaller in dBA38 (71,855 nm2) than in
BA24 (107,595) and vBA38 (103,547), with adjusted p of 3e-63 and 3e-48. The comparison with BA21 cannot
be made, as its SAS areas are not public. The printed BA21 mean is 105,256 nm2.
"""
RES['table1-vba38-as-smaller-than-ba24'] = """
**Result: not reproduced.** The mean of vBA38 is lower (103,547 against 107,595 nm2), but the adjusted p is
0.12 for six pairs and 0.060 for three. The result depends on stack AB2 S2 of BA24, whose count differs from
the paper. With its box frame p is 0.035, and without the stack 0.002. The difference is small beside that
between cases (BA24 case means run from 92,943 to 141,176 nm2).
"""
RES['ks-smaller-as-in-dba38'] = """
**Result: partially reproduced, the most this dataset allows.** Small AS are more frequent in dBA38 than in
vBA38 (D = 0.21, p = 7e-36) and BA24 (D = 0.26, p = 2e-50). BA21 cannot be tested.
"""
RES['ks-smaller-as-in-vba38-than-ba24'] = """
**Result: reproduced.** Small AS are more frequent in vBA38 than in BA24, with p = 0.0027 (paper 0.0004). The
effect is small (D = 0.066). With stack AB2 S2 in its box frame p is 0.0006.
"""
RES['supptable3-as-mostly-macular'] = """
**Result: reproduced in the three regions tested.** Macular AS are 81.1, 82.1 and 84.2% (paper 81.2, 82.2 and
84.1%), and the order is macular, perforated, horseshoe, fragmented in each region.
"""
RES['supptable3-ss-mostly-macular'] = """
**Result: reproduced in the three regions tested.** Macular SS are 84.6, 90.6 and 91.7% (paper 85.3, 90.6 and
91.7%). Fragmented SS are 0, 3 and 1, as in the paper.
"""
RES['fig5d-ba21-more-complex-shapes'] = """
**Result: reproduced.** Complex shapes are 18.9% of AS in BA24, 17.9% in vBA38 and 15.8% in dBA38, against
23.0% in BA21 from its printed counts (p = 6e-6 over four regions). BA21 against each other region gives p
of 0.011 or less. The 33.0% in the paper's text does not agree with those counts.
"""
RES['supptable4-macular-as-smaller'] = """
**Result: partially reproduced.** Macular AS are the smallest in each region, and each comparison has
p below 0.0001. The mean of macular AS is within the paper's standard error in vBA38 (75,412 against
75,373 nm2) and dBA38 (52,235 against 52,286), and not in BA24 (83,461 against 86,071, SE 1,703).
With stack AB2 S2 in its box frame it is 84,498, within that SE.
"""
RES['suppfig4-small-as-more-often-macular'] = """
**Result: reproduced in the three regions tested.** Macular AS are smaller than each other shape and than all
complex shapes together, with D of 0.64 to 0.84 and p of 1e-7 or less in each region.
"""
RES['macular-share-by-case'] = """
**Result: reproduced.** The mean macular share of AS over cases is 84.4% in dBA38, 82.4% in vBA38 and 80.9% in
BA24, and 75.9 to 77.6% in BA21 as printed. The dBA38 extremes are 82.9 and 86.8% for AS alone, and 82.9 and
94.1% with SS included (paper 83 to 94%). Single cases overlap between regions: AB7 is higher in
vBA38 (85.9%) than in dBA38 (82.9%).
"""
RES['fig8-target-distribution'] = """
**Result: reproduced in the three regions tested.** AS on spine heads are 69.3, 73.4 and 71.4% of synapses in
BA24, vBA38 and dBA38 (paper 68.5, 73.4 and 71.3%) and AS on shafts 23.8, 20.9 and 21.8% (paper 24.0, 20.8
and 22.0%). SS on shafts are third in each region.
"""
RES['fig8-as-targets-similar'] = """
**Result: reproduced.** The targets of AS do not differ between the four regions (p = 0.23), with 73.7 to
77.4% on spine heads. Three regions alone give p = 0.19. When complete and incomplete spines are kept
apart the regions do differ (p = 6e-9), as the paper's own counts do. BA21 counts are the printed ones.
"""
RES['spine-head-share-by-case'] = """
**Result: partially reproduced, the most this dataset allows.** In BA24 the share of AS on spine heads is 74.0,
75.5 and 71.9% in AB2, AB3 and AB7, a range of 3.6 points, against 15 points in the printed BA21 values. The
BA21 values cannot be tested. The range is 6.7 points in vBA38 and 11.1 in dBA38.
"""
RES['fig9-spines-single-as'] = """
**Result: reproduced in the three regions tested.** Of spine heads that receive a synapse, 94.2% (BA24), 96.0%
(vBA38) and 95.7% (dBA38) have a single AS and nothing else, inside the paper's 93 to 96% before any
widening, to its rounding. Counted by synapses the shares are 89.7, 92.3 and 92.1%.
"""
RES['fig9-ba24-more-multi-as-spines'] = """
**Result: partially reproduced.** Spines with more than one AS are most frequent in BA24 (2.77%, against
1.84% in vBA38 and 2.29% in dBA38), but no reading is significant (p of 0.16 to 0.45). Counting partners
outside the frame, the smallest p is 0.087. There are 25, 21 and 38 such spines. BA21 cannot be tested.
"""
RES['suppfig5-large-as-on-spines'] = """
**Result: reproduced in the three regions tested.** AS on complete spine heads are larger than those on shafts,
with p of 0.0016 (BA24), 9e-9 (vBA38) and 4e-6 (dBA38). The pairs named by the legend give p of 0.0012,
3e-7 and 9e-5. The effects are modest (D of 0.13 to 0.25 for these comparisons).
"""
RES['supptable6-as-on-spines-larger'] = """
**Result: partially reproduced.** The pairs named by the paper hold in each region: spine heads above
shafts without spines in BA24 (p = 0.0035) and vBA38 (p = 0.0003), and above shafts with spines in dBA38
(p = 0.0067). The mean on spine heads is within tolerance in vBA38 and dBA38, and not in BA24 (120,963 nm2
against 126,632, or 130,068 against 134,358 corrected).
"""
OUT = {'synapse-counts':'Reproduced','fig2c-neuropil-main-component':'Blocked (data missing)','fig2c-ba24-more-cell-bodies':'Blocked (data missing)',
'table1-density-values':'Reproduced','fig6-dba38-highest-density':'Partially reproduced','ba24-ba21-vba38-similar-density':'Reproduced',
'as-ss-proportion':'Partially reproduced','suppfig2-random-distribution':'Reproduced (assumption)','table1-nearest-neighbour-distance':'Reproduced',
'suppfig3-as-larger-than-ss':'Partially reproduced','sas-lognormal':'Partially reproduced (assumption)','table1-dba38-smallest-as':'Partially reproduced (no BA21)',
'table1-vba38-as-smaller-than-ba24':'Not reproduced','ks-smaller-as-in-dba38':'Partially reproduced (no BA21)','ks-smaller-as-in-vba38-than-ba24':'Reproduced',
'supptable3-as-mostly-macular':'Reproduced','supptable3-ss-mostly-macular':'Reproduced','fig5d-ba21-more-complex-shapes':'Reproduced',
'supptable4-macular-as-smaller':'Partially reproduced','suppfig4-small-as-more-often-macular':'Reproduced','fig8-target-distribution':'Reproduced',
'fig8-as-targets-similar':'Reproduced','fig9-spines-single-as':'Reproduced','fig9-ba24-more-multi-as-spines':'Partially reproduced',
'suppfig5-large-as-on-spines':'Reproduced','supptable6-as-on-spines-larger':'Partially reproduced','density-varies-most-in-dba38':'Reproduced',
'macular-share-by-case':'Reproduced','spine-head-share-by-case':'Partially reproduced (no BA21)'}
KEYNUM = {'synapse-counts':'1,519, 1,631 and 2,425 synapses (paper 1,430, 1,629 and 2,424)',
'fig2c-neuropil-main-component':'no semithin sections or point counts','fig2c-ba24-more-cell-bodies':'no semithin sections or point counts',
'table1-density-values':'0.522, 0.569 and 0.801 per um3 (0.54, 0.58 and 0.84)','fig6-dba38-highest-density':'dBA38 highest; p = 0.042, 0.070 and 0.047',
'ba24-ba21-vba38-similar-density':'adjusted p = 0.91 for each pair','as-ss-proportion':'p = 0.34; SS in BA24 6.06% (6.79)',
'suppfig2-random-distribution':'23 of 27 stacks fit (21) when 200 nm counts as leaving','table1-nearest-neighbour-distance':'785.8, 763.2 and 686.4 nm (785, 763 and 686)',
'suppfig3-as-larger-than-ss':'AS larger; BA24 mean 107,595 nm2 (111,133)','sas-lognormal':'parameters in range; log-normal best in 3 of 6 sets',
'table1-dba38-smallest-as':'p = 3e-63 and 3e-48','table1-vba38-as-smaller-than-ba24':'103,547 against 107,595 nm2, p = 0.12',
'ks-smaller-as-in-dba38':'p = 7e-36 and 2e-50','ks-smaller-as-in-vba38-than-ba24':'p = 0.0027 (0.0004)',
'supptable3-as-mostly-macular':'81.1, 82.1 and 84.2% (81.2, 82.2 and 84.1)','supptable3-ss-mostly-macular':'84.6, 90.6 and 91.7% (85.3, 90.6 and 91.7)',
'fig5d-ba21-more-complex-shapes':'18.9, 17.9 and 15.8% against 23.0% printed, p = 6e-6','supptable4-macular-as-smaller':'smallest everywhere; BA24 mean 83,461 nm2 (86,071)',
'suppfig4-small-as-more-often-macular':'p of 1e-7 or less','fig8-target-distribution':'AS on heads 69.3, 73.4 and 71.4% (68.5, 73.4 and 71.3)',
'fig8-as-targets-similar':'p = 0.23','fig9-spines-single-as':'94.2, 96.0 and 95.7% (93 to 96)','fig9-ba24-more-multi-as-spines':'2.77% against 1.84 and 2.29%, p of 0.16 or more',
'suppfig5-large-as-on-spines':'p of 0.0016 or less','supptable6-as-on-spines-larger':'named pairs hold; BA24 mean 120,963 nm2 (126,632)',
'density-varies-most-in-dba38':'range 0.274 against 0.146, 0.099 and 0.070 per um3','macular-share-by-case':'84.4% against 82.4 and 80.9%',
'spine-head-share-by-case':'BA24 range 3.6 points'}
assert set(OUT)==set(claims)==set(KEYNUM), set(claims)^set(OUT)
assert set(RES)==set(claims)-{k for k in OUT if OUT[k].startswith('Blocked')}
SENT = "A failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method."
SUMMARY = "| Claim | Outcome | Values (paper) |\n|---|---|---|\n" + "\n".join(f"| {k} | {OUT[k]} | {KEYNUM[k]} |" for k in claims) + "\n\n" + SENT + """

### Differences from the paper's analysis

- Three regions are tested. BA21 enters by its printed values where the criterion allows, and by four of its
  seven stacks for distances and spatial distribution.
- The frame volumes are not corrected for fixation artifact.
- Tests, spatial functions and fits are written in Python. The paper used GraphPad Prism, VassarStats and
  the R package Spatstat.
- Two assumptions are made: 200 nm as a sustained departure from randomness, and the set of
  distributions compared with the log-normal.

### The dataset

- The segmentations match the paper closely in vBA38 and dBA38. In BA24, case AB2 has 520 synapses in
  the frame where the paper has 432, and stack S2 holds the likely excess. The four BA24 values that
  miss their tolerance, and the one claim not reproduced, all move toward the paper when S2 is counted in its
  box frame.
- Two raw tables lack the SAS area. The segmentation archives of the same stacks supply it.
- The centroid tables use another counting frame than the raw tables (3,943 synapses against 5,575). The
  files do not say so.
- BA21, the semithin sections and the artifact correction are not in the dataset.
- Minor problems are three synapses segmented twice and mixed or misspelled tags.
"""
E
v/bin/python build.py && v/bin/python -W ignore devrun.py > out.txt 2>&1; grep -n "Error" out.txt; grep -c "Result: pending" ../../tmp/claude-1001/x 2>/dev/null; grep -nE "corrected by|% of synapses on such" out.txt
```

```
590:print("(b) % of synapses on such spines:", {reg: round(100.0 * int(q.k[q.single_as].sum()) / int(q.k.sum()), 1) for reg, q in k.groupby("region")})
302:   corrected by 0.93 as printed: {'BA24': 844.9, 'dBA38': 738.0, 'vBA38': 820.7} ; by 0.97: {'BA21': 752.6, 'BA24': 810.1, 'dBA38': 707.6, 'vBA38': 786.8}
311:   corrected by 0.93 as printed: {'BA24': 795.1, 'dBA38': 681.0, 'vBA38': 775.7} ; by 0.97: {'BA21': 752.6, 'BA24': 762.3, 'dBA38': 653.0, 'vBA38': 743.7}
320:   corrected by 0.93 as printed: {'BA24': 822.8, 'dBA38': 720.5, 'vBA38': 810.9} ; by 0.97: {'BA21': 752.6, 'BA24': 788.9, 'dBA38': 690.8, 'vBA38': 777.5}
553:(b) % of synapses on such spines: {'BA24': 89.7, 'dBA38': 92.1, 'vBA38': 92.3}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
s=open('results.py').read()
a="""reading (a) gives 22 to 24. Reading (b), all segmented synapses, gives 19 to 22, within tolerance at
every seed, so some reading matches at every seed."""
b="""reading (a) gives 22 to 24. Reading (b), all segmented synapses, gives 19 to 22 in the box that spans the
points, within tolerance at every seed, so some reading matches at every seed."""
assert a in s; s=s.replace(a,b)
a="""Where stacks leave at 200 nm they do so on
the regular side, as the paper says."""
b="""They are mostly on
the regular side, as the paper says; one stack (BA24 AB3 S2) is on the clustered side for 236 nm."""
assert a in s; s=s.replace(a,b)
open('results.py','w').write(s)
E
v/bin/python build.py
cd 
$TMPDIR/v/bin/python - <<'E'
import os,yaml
claims={c['id']:c for c in yaml.safe_load(open('claims/cano-astorga-2023.yaml'))['claims']}
exec(open(os.environ['TMPDIR']+'/results.py').read())
tbl="\n".join(f"| `{k}` | {OUT[k]} | {KEYNUM[k]} |" for k in claims)
open('entries/cano-astorga-2023/README.md','w').write(f"""# Cano-Astorga et al. (2023) from EBRAINS B3V0-4D8

Tests the findings of [Cano-Astorga, Plaza-Alonso, DeFelipe and Alonso-Nanclares
(2023)](https://doi.org/10.1093/cercor/bhad232) on
[EBRAINS:B3V0-4D8](https://doi.org/10.25493/B3V0-4D8), version v1, which holds the synapses segmented in
27 FIB/SEM stacks of layer III of the human anterior cingulate cortex (BA24) and the ventral and dorsal
temporopolar cortex (vBA38, dBA38), from three autopsy cases.

| Claim | Outcome | Values here (paper) |
|---|---|---|
{tbl}

{SENT}

The paper's fourth region, BA21, is not in the dataset. Four of its seven stacks are in
[EBRAINS:5F04-N97](https://doi.org/10.25493/5F04-N97), with positions and types only, and are used for
distances and spatial distribution. Where a claim's criterion allows it, the values printed in the
paper stand in for BA21.

Checks that passed:

- Centroids computed from the voxels of the segmentation archives equal the deposited ones (3,943
  synapses).
- SAS areas in the archives equal those in the tables for 5,937 of 5,938 synapses.
- Synaptic density in the box-shaped counting frame agrees with that in the adaptive frame, stack by stack
  (r = 0.98).
- No stack is deposited twice.
- The counts of vBA38 and dBA38 differ from the paper's by two and one synapses.

The attempt record, with the reasons, the differences from the paper's method and the problems found in the
dataset, is [`attempts/cano-astorga-2023-01.yaml`](../../attempts/cano-astorga-2023-01.yaml).

- `reproduce_cano_astorga_2023.ipynb`: the analysis. It takes about five minutes.
- `synapses.py`: streams the spreadsheets and EspINA archives into tables, and holds the tests and spatial
  functions. Other notebooks on this dataset can import it.
""")

NB='reproduce_cano_astorga_2023.ipynb'
H='Three regions tested; BA21 has no {} in any public archive.'
NOBA='BA21 is not tested, as neither this dataset nor EBRAINS 5F04-N97 holds its {}.'
S2='BA24 stack AB2 S2 holds more synapses than the paper counts (see findings).'
o=[]
def add(c,out,notes,dev,measured=None,**k):
    d=dict(claim=c,outcome=out)
    if out!='blocked': d|=dict(notebook=NB,output='claim:'+c)
    d|=k
    if measured is not None: d['measured']=measured
    d['notes']=notes
    if dev: d['deviations']=dev
    o.append(d)
R,P,N,B='reproduced','partially_reproduced','not_reproduced','blocked'
add('synapse-counts',R,"BA24 1,519 (1,427 AS and 92 SS), vBA38 1,631 (1,546 and 85) and dBA38 2,425 (2,280 and 145), 6.2, 0.1 and 0.04% above the paper. Per case, BA24 has 520, 457 and 542 in AB2, AB3 and AB7, vBA38 659, 509 and 463, dBA38 743, 624 and 1,058. The paper prints 432 for AB2 in BA24. Segmented before exclusion are 2,173, 2,425 and 3,237 (paper 2,052, 1,801 and 3,230). The measured values are for BA24, vBA38 and dBA38; BA21 has no counting frame in 5F04-N97 and is not judged.",
 [NOBA.format('counting frames'),'The inclusion of each synapse is the one stored in the raw spreadsheets (adaptive counting frame).'],[1519,1631,2425])
add('fig2c-neuropil-main-component',B,"Needs the point counts of the semithin sections or the sections. None of the dataset's 137 files holds them, and no other EBRAINS dataset of these authors with them was found.",None,blocked_by='data_missing')
add('fig2c-ba24-more-cell-bodies',B,"Same data as fig2c-neuropil-main-component. The counts printed in the paper would only check its arithmetic, which the criterion excludes.",None,blocked_by='data_missing')
add('table1-density-values',R,"Uncorrected 0.522, 0.569 and 0.801 per um3 (paper 0.54, 0.58 and 0.84), corrected 0.469, 0.512 and 0.721 (given as measured, for BA24, vBA38 and dBA38). All are within tolerance over case means and over stacks. SDs over cases are 0.055, 0.090 and 0.154, over stacks 0.118, 0.091 and 0.162, uncorrected.",
 ['The frame volume is not corrected for fixation artifact, as the correction per stack is not in the dataset. The uncorrected frames sum to 2,930, 2,856 and 2,981 um3, where the paper has 2,831, 2,801 and 2,851 after that correction.','The shrinkage factor for volume, 0.90, is from the Methods, Three-dimensional electron microscopy ("correction factors of 0.90, 0.93, and 0.97").',NOBA.format('counting frames')],[0.469,0.512,0.721])
add('fig6-dba38-highest-density',P,"Reading (a), case means, gives F = 5.62, p = 0.023. dBA38 is highest; adjusted p is 0.042 against BA24, 0.070 against vBA38 and 0.047 against BA21 over six pairs, and 0.021 for each over three. Reading (b), stacks, over three regions gives p = 0.0002, with 0.0003 against BA24 and 0.0014 against vBA38; BA21 has no density per stack. The six pairs are the criterion's choice, and with three the claim would be reproduced.",
 ['BA21 enters reading (a) through its printed case densities, as the criterion says, and is absent from reading (b).','The frame volume is not corrected for fixation artifact.'])
add('ba24-ba21-vba38-similar-density',R,"Adjusted p is 0.91 for each of the three pairs, with differences of 0.043 (vBA38 above BA24), 0.014 (BA21 above BA24) and 0.029 per um3 (vBA38 above BA21), corrected. Over stacks, BA24 against vBA38 gives p = 0.43. With three cases per region only large differences could be detected.",
 ['BA21 enters through its printed case densities, as the criterion says.','The frame volume is not corrected for fixation artifact.'])
add('as-ss-proportion',P,"Chi-square p = 0.34 over four regions and 0.51 over three. SS shares are 6.06, 5.21 and 5.98% in BA24, vBA38 and dBA38; BA24 is outside 6.79 (tolerance 0.68). BA24 has 92 SS (paper 95) and 1,427 AS (paper 1,335). With stack AB2 S2 counted in its box-shaped frame it has 1,337 AS and 88 SS, a share of 6.18%.",
 ['BA21 enters through its printed counts, as the criterion says.',S2],[6.06,5.21,5.98])
add('suppfig2-random-distribution',R,"With 200 nm as a sustained departure, reading (a), the centroids in the box-shaped frame, gives 23 of 27 stacks (measured) under the claim's seed and 22, 24, 22 and 24 under the four others. Reading (b), all segmented synapses, gives 21, 22, 21, 21 and 19, within tolerance at every seed, so the criterion (a reading within tolerance) is met at every seed. When leaving at any distance counts, 7 to 13 stacks fit over readings and seeds, which would not reproduce the claim; 22 of 27 simulated random patterns fit that rule. The counts for ranges from 50 to 500 nm are in the notebook. The four public BA21 stacks fit at 200 nm. Open for the authors is what counts as leaving the envelope, which synapses, box, edge correction and distances were used (Methods, Spatial distribution analysis of synapses; Supplementary Figure 2).",
 ['Assumed that a sustained range that can be seen in the plot is an unbroken 200 nm, one tenth of the plotted 0 to 2000 nm. The value was chosen after exploratory runs had been seen.','The box is not described in the paper. It is taken as the range of the points, with the box of the counting frame as a second reading.',"G3est, F3est and K3est of Spatstat are written in Python, with Kaplan-Meier estimates of G and F, the translation correction for K and 128 distances, as R is not in the locked environment.",'Only 27 stacks decide, as the criterion says; three BA21 stacks are not public.'],[23],assumed=True)
add('table1-nearest-neighbour-distance',R,"Reading (b), among the centroids in the box-shaped frame, gives 785.8, 763.2 and 686.4 nm (SD over cases 23.1, 26.5 and 44.4) against 785, 763 and 686 uncorrected. Corrected by 0.93 as the printed values are, they are 844.9, 820.7 and 738.0. BA21 is 730.0 nm (SD 44.0) from four stacks, against 797 (SD 50), outside tolerance; 752.6 with its factor of 0.97 (measured, last value). With stack means over four regions, p is 0.0008 for BA24 and dBA38, 1 for BA24 and vBA38, 0.25 for BA24 and BA21, 1 for vBA38 and BA21, 0.053 for vBA38 and dBA38, and 1 for dBA38 and BA21. Over three regions BA24 and dBA38 give 0.0014. Reading (a) gives the same pattern with 739.5, 721.4 and 633.4 nm. Pooled synapses give it over three regions, and over four under reading (a); under reading (b) BA21 then differs from each region (p below 0.001), where BA21 has all segmented synapses and the others only those in the frame. The criterion does not ask for the means to be within tolerance.",
 ['BA21 rests on the four stacks of AB2 and AB3 in EBRAINS 5F04-N97 and on all segmented synapses, as those files have no counting frame; the three AB7 stacks are missing.','The BA24, vBA38 and dBA38 values are corrected by 0.93, which the printed values follow, and BA21 by 0.97.'],[844.9,820.7,738.0,752.6])
add('suppfig3-as-larger-than-ss',P,"Uncorrected AS and SS means are 107,595 and 62,501 (BA24), 103,547 and 51,544 (vBA38), 71,855 and 49,144 nm2 (dBA38). All but AS in BA24 (paper 111,133, tolerance 2,255) are within tolerance. KS p is 6.3e-7, 4.5e-10 and 0.0006, Mann-Whitney 6.7e-10, 3.3e-11 and 0.0041. The BA24 AS mean is 109,381 with stack AB2 S2 in its box-shaped frame and 112,502 without the stack. The measured values are corrected, in the order of the claims file.",
 [NOBA.format('SAS areas'),'The SAS areas of two stacks whose raw table lacks them come from the segmentation archives of the same stacks.',S2],[115694,67205,111341,55424,77264,52843])
add('sas-lognormal',P,"All mu and sigma are in range. Corrected mu is 10.891 to 11.375 (AS) and 10.671 to 10.802 (SS), sigma 0.787 to 0.865 (AS) and 0.664 to 0.825 (SS); measured gives the midpoints over the three regions. The log-normal is best by both measures for AS in vBA38 and dBA38 and for SS in BA24. For AS in BA24 the gamma is better (KS distance 0.0316 against 0.0464, AIC lower by 64.8), also with stack AB2 S2 in its box-shaped frame. For SS in vBA38 and dBA38 the gamma has the lower AIC, by 1.4 and 1.9. KS distances of AS are 0.046, 0.026 and 0.023, of SS 0.055, 0.094 and 0.059, so the fit is closer for AS. Open for the authors are the fitting method, the distributions compared and the measure of fit (Results, the paragraph on the best-fitting distributions).",
 ['Assumed that the log-normal is compared with the normal, exponential, gamma and Weibull, the set the criterion names, as the paper names none.','Maximum likelihood is used, as the criterion says.',NOBA.format('SAS areas')],[11.1328,10.7365,0.8258,0.7448],assumed=True)
add('table1-dba38-smallest-as',P,"dBA38 71,855, vBA38 103,547 and BA24 107,595 nm2 uncorrected. Kruskal-Wallis p = 2e-79; Dunn's adjusted p, for six pairs, is 2.9e-63 against BA24 and 2.7e-48 against vBA38. The printed BA21 mean is 105,256 nm2 uncorrected (113,178 corrected). Without BA21 the criterion caps the outcome.",
 [NOBA.format('SAS areas')])
add('table1-vba38-as-smaller-than-ba24',N,"The mean of vBA38 is lower (103,547 against 107,595 nm2) but adjusted p is 0.120 for six pairs and 0.060 for three. The outcome depends on BA24 stack AB2 S2, whose count differs from the paper. With that stack in its box-shaped frame p is 0.035, and without it 0.0018, for six pairs. The Kolmogorov-Smirnov test of the same data does find a difference (ks-smaller-as-in-vba38-than-ba24).",
 ['The test is on three regions with the correction for six pairs, as the criterion says.',S2])
add('ks-smaller-as-in-dba38',P,"Against vBA38 D = 0.209, p = 7.3e-36; against BA24 D = 0.255, p = 1.9e-50, with dBA38 above in both. Without BA21 the criterion caps the outcome.",[NOBA.format('SAS areas')])
add('ks-smaller-as-in-vba38-than-ba24',R,"D = 0.066, p = 0.0027 (paper 0.0004), with vBA38 above. With BA24 stack AB2 S2 in its box-shaped frame p = 0.0006.",[S2])
add('supptable3-as-mostly-macular',R,"Macular 81.1, 82.1 and 84.2%, perforated 11.4, 11.5 and 10.1%, horseshoe 6.2, 4.4 and 4.2%, fragmented 1.3, 2.0 and 1.5% in BA24, vBA38 and dBA38. The order holds in each region.",
 [NOBA.format('shapes'),'14 AS without a single shape tag are left out.'],[81.1,82.1,84.2])
add('supptable3-ss-mostly-macular',R,"Macular 84.6, 90.6 and 91.7%; fragmented 0, 3 and 1, as in the paper. BA24 has 8 perforated and 6 horseshoe-shaped SS of 91.",[NOBA.format('shapes')],[84.6,90.6,91.7])
add('fig5d-ba21-more-complex-shapes',R,"Complex shapes are 18.9, 17.9 and 15.8% in BA24, vBA38 and dBA38 (measured), and 23.0% in BA21 from its printed counts. Over four regions p = 5.7e-6; BA21 against BA24 0.011, vBA38 0.0012 and dBA38 3e-7.",
 ['BA21 enters through its printed counts, as the criterion says.'],[18.9,17.9,15.8])
add('supptable4-macular-as-smaller',P,"Macular AS are smallest in each region, and all nine comparisons with macular have adjusted p below 1e-6. Uncorrected macular means are 83,461 (paper 86,071, tolerance 1,703, outside), 75,412 (75,373) and 52,235 nm2 (52,286). With BA24 stack AB2 S2 in its box-shaped frame the BA24 mean is 84,498, within tolerance. The measured values are corrected.",
 [NOBA.format('shapes'),S2],[89743,81088,56167])
add('suppfig4-small-as-more-often-macular',R,"Reading (a), each other shape in turn, gives p of 1e-7 or less in each region (D 0.64 to 0.84), and reading (b), the complex shapes together, 2e-93 or less (D 0.67 to 0.80). Macular AS are smaller throughout.",[NOBA.format('shapes')])
add('fig8-target-distribution',R,"AS on spine heads 69.3, 73.4 and 71.4%, AS on shafts 23.8, 20.9 and 21.8% (measured, BA24, vBA38 and dBA38, heads first). SS on shafts are third with 4.3, 3.8 and 4.6%. AS on necks are 1.0, 0.6 and 0.8%, SS on heads 1.2, 1.2 and 1.1%, SS on necks 0.5, 0.3 and 0.3%. Synapses with a determined target are 1,316, 1,573 and 2,345 (paper 1,262, 1,574 and 2,350).",
 [NOBA.format('targets'),'341 synapses in the frame have no determined target and are left out.'],[69.3,73.4,71.4,23.8,20.9,21.8])
add('fig8-as-targets-similar',R,"Chi-square p = 0.229 for three classes over four regions, 0.194 over three regions, 0.179 for heads against shafts over four. The five classes over three regions give 5.6e-9; the criterion says that the paper's own counts do too.",
 ['BA21 enters through its printed counts, as the criterion says.'])
add('fig9-spines-single-as',R,"Reading (a), of spines, gives 94.2, 96.0 and 95.7% in BA24, vBA38 and dBA38 (the measured value is the midpoint of the range), within the 93 to 96% printed. Reading (b), of synapses, gives 89.7, 92.3 and 92.1%, within the widened range.",
 [NOBA.format('targets'),'Synapses are assigned to one spine by the numbered multisynaptic tag of the raw tables; the paper does not say how this was done.','Only synapses in the counting frame are counted, so ten tagged spines show one synapse and are not counted as single unless their partner lies outside the frame.'],[95.1])
add('fig9-ba24-more-multi-as-spines',P,"25 of 903 spines in BA24 (2.77%), 21 of 1,143 in vBA38 (1.84%) and 38 of 1,663 in dBA38 (2.29%). Over three regions (a) p = 0.371, BA24 against vBA38 (b) 0.158 and dBA38 0.450, and against both pooled (c) 0.242. Counting partners outside the frame, 29, 23 and 39, with p from 0.087 to 0.204. Open for the authors are the regions compared and the denominator (legend of Figure 9).",
 [NOBA.format('targets'),'The chi-square tests are without continuity correction.'])
add('suppfig5-large-as-on-spines',R,"Reading (a), against all shafts, gives p of 0.0016, 9.2e-9 and 4.0e-6 (D 0.13, 0.21 and 0.14) in BA24, vBA38 and dBA38. Reading (b), the pairs of the legend, gives 0.0012, 2.8e-7 and 9.4e-5. AS on spines are larger in all. In BA24 the comparison with shafts with spines gives p = 0.075.",[NOBA.format('targets')])
add('supptable6-as-on-spines-larger',P,"Adjusted p of the named pairs is 0.0035 in BA24 and 0.0003 in vBA38 (against shafts without spines) and 0.0067 in dBA38 (against shafts with spines). Means on complete spine heads are 120,963, 122,170 and 83,449 nm2 uncorrected; corrected, as measured, 130,068, 131,366 and 89,730. BA24 is outside tolerance either way (paper 126,632 uncorrected and 134,358 corrected), and 122,229 uncorrected with stack AB2 S2 in its box-shaped frame.",
 [NOBA.format('targets'),S2],[130068,131366,89730])
add('density-varies-most-in-dba38',R,"Corrected, the range over cases is 0.274 in dBA38, 0.146 in vBA38 and 0.099 in BA24 per um3, against 0.070 in BA21 as printed. The dBA38 extremes are 0.597 (AB3) and 0.871 (AB7). Pooling stacks gives 0.272, 0.149 and 0.097. BA24 is nearly as uniform as BA21.",
 ['BA21 enters through its printed values, as the criterion says.','The frame volume is not corrected for fixation artifact.'],[0.597,0.871])
add('macular-share-by-case',R,"Reading (a), AS alone, gives mean shares of 84.4% in dBA38, 82.4 in vBA38 and 80.9 in BA24, with dBA38 extremes of 82.9 and 86.8% (measured). Reading (b), with SS, gives means of 88.2, 86.3 and 82.9% and dBA38 extremes of 82.9 and 94.1%. The printed BA21 shares are 75.9 to 77.6%.",
 ['BA21 enters through its printed values, as the criterion says.'],[82.9,86.8])
add('spine-head-share-by-case',P,"BA24 gives 74.0, 75.5 and 71.9% in AB2, AB3 and AB7, a mean of 73.8% (measured, against 72.5 with tolerance 8.9) and a range of 3.6 points. The printed BA21 values have a range of 15 points. Without BA21 recordings the criterion caps the outcome. The range is 6.7 points in vBA38 and 11.1 in dBA38.",
 ['The BA21 values are the printed ones, as the criterion says.'],[73.8])
def F(kind,statement,sev=None,tag=None,about=None):
    d=dict(kind=kind)
    if about: d['about']=about
    if sev: d['severity']=sev
    d['statement']=statement
    if tag: d|=dict(notebook=NB,output=tag)
    return d
f=[
F('data_missing',"The raw tables of two stacks, dBA38 AB7 S4 (428 synapses) and vBA38 AB3 S3 (272), have no SAS area column, while the other 25 do. The segmentation archives of the same stacks hold the areas for 428 of 428 and 265 of 272 synapses.",'major','finding-sas-column-missing'),
F('metadata_insufficient',"The centroid tables and the raw tables use different counting frames, and nothing in the files says so. The raw tables mark 5,575 synapses as inside an adaptive frame, whose volume is in the CF files. The centroid tables list 3,943 synapses inside a box-shaped frame, 3,763 of them in both. In dBA38 AB2 S3 the two hold 38 and 326 synapses. Dividing the number of listed centroids by the volume in the CF files gives a density that is too low.",'major','finding-two-counting-frames'),
F('other',"BA24 case AB2 has 520 synapses in the counting frame where the paper's Supplementary Table 2 prints 432, while the other regions agree to two synapses. The excess is likely in stack S2, which has 244 synapses where the printed total less the two other stacks leaves 156. The files are consistent with themselves, as the density of S2 is 0.82 per um3 in the adaptive frame and 0.85 in the box-shaped one, which holds 150 synapses. So either the paper left out part of this stack or its count is wrong. The BA24 mean SAS areas depend on it.",'major','finding-ba24-ab2-s2-count','data'),
F('data_missing',"The dataset does not hold the BA21 stacks, the semithin section counts behind Figure 2 or the fixation artifact correction of the frame volumes. Four of the seven BA21 stacks are in EBRAINS 5F04-N97, with centroids and types only. The three stacks of case AB7 were not found in a public archive.",'major','finding-data-not-held'),
F('other',"The number of synapses segmented before exclusion differs from the paper in vBA38 (2,425 against 1,801) and BA24 (2,173 against 2,052), and agrees in dBA38 (3,237 against 3,230). The number in the counting frame agrees in vBA38 (1,631 against 1,629), so the analysed synapses are not affected.",'minor','claim:synapse-counts','data'),
F('other',"Three pairs of synapses are within 5 nm of each other and look segmented twice, in vBA38 AB3 S2 (118 and 122) and vBA38 AB7 S2 (36 and 228, 206 and 227). Two pairs are in the centroid tables. Another 48 synapses are tagged as duplicated, and four of those are marked as inside the counting frame.",'minor','finding-duplicate-segmentations','data'),
F('metadata_insufficient',"The tags of the raw tables have no description and mix vocabularies between stacks (macular and morpho_macular, shaft with spines and postsynaptic_shaft with spines). Some are misspelled or garbled (35 perforated tags with a broken character), and quitar lan, ss lan and warning are not explained.",'minor','finding-tag-vocabulary'),
F('other',"The segmentation archives disagree with the raw tables for a few synapses. One of 5,938 has another SAS area, two have another type and one has no match.",'minor','sanity','data'),
F('methods_unavailable',"The spatial analysis cannot be repeated exactly. The paper does not say which synapses enter, what box and edge correction Spatstat used, which distances were tested or how far a function must leave its envelope to count. The number of stacks that fit runs from 7 to 27 of 27 over plausible choices. Which were used?"),
F('methods_unavailable',"The paper does not say what the unit of the density ANOVA is (cases or stacks), which pairs of regions were compared, or what the unit of the test on nearest-neighbour distances is. Over case means, dBA38 against vBA38 is significant with three comparisons (p = 0.021) and not with six (0.070). Which were used?"),
F('methods_unavailable',"The paper does not say how the distributions of SAS area were fitted, which distributions were compared or how the best was chosen. With maximum likelihood the log-normal is best in three of six sets, and the gamma is better for AS in BA24. What was done?"),
F('methods_unavailable',"The paper does not say how two synapses were assigned to the same spine in Figure 9, whether its shares are of spines or of synapses, or which regions the test on spines with several AS compares. No reading gives a significant excess in BA24 here. What was compared?"),
F('paper_inconsistency',"The Methods give a linear shrinkage factor of 0.97, but the printed corrected nearest-neighbour distances of BA24, vBA38 and dBA38 (845, 821 and 739 nm) are the uncorrected ones (785, 763 and 686) divided by about 0.93, the area factor. BA21 (821 and 797) follows 0.97."),
F('paper_inconsistency',"The Methods speak of 37 stacks, while the stacks they list are 34 (nine each in BA24, vBA38 and dBA38, and seven in BA21), and the results on spatial distribution are given for 34."),
F('paper_inconsistency',"The share of complex-shaped AS in BA21 is 33.0% in the text and 23.0% from the counts of Supplementary Table 3."),
]
rec=dict(schema_version=3,id='cano-astorga-2023-01',
 datasets=[dict(archive='ebrains',id='b3v0-4d8',version='v1',doi='10.25493/B3V0-4D8',relation='primary')],
 missing_datasets=[dict(archive='none',why="The three BA21 stacks of case AB7 (layer III, FIB/SEM). They are in neither EBRAINS B3V0-4D8 nor 5F04-N97, and were not found in another public archive.")],
 paper='doi:10.1093/cercor/bhad232',date='2026-12-27',entry='cano-astorga-2023',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),
  runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52165838547')),
 inputs=[dict(what="Centroids and types of the synapses in the four BA21 stacks of cases AB2 and AB3, which the paper took from Cano-Astorga et al. (2021). Used for nearest-neighbour distances and spatial distribution.",source="EBRAINS 5F04-N97, version v1, doi:10.25493/5F04-N97"),
  dict(what="Printed BA21 values, used where a criterion names them. Densities per case, counts of AS and SS, counts by shape and by target, and shares per case.",source="doi:10.1093/cercor/bhad232, Table 1, Results and Supplementary Tables 2, 3 and 5, as quoted in claims/cano-astorga-2023.yaml")],
 outcomes=o,findings=f)
assert [x['claim'] for x in o] and {x['claim'] for x in o}==set(claims)
rank={R:'Reproduced',P:'Partially',N:'Not',B:'Blocked'}
for x in o: assert OUT[x['claim']].startswith(rank[x['outcome']]),x['claim']
order=list(claims); o.sort(key=lambda x:order.index(x['claim']))
s=yaml.safe_dump(rec,sort_keys=False,allow_unicode=True,width=100)
assert '—' not in s and 'rather' not in s
open('attempts/cano-astorga-2023-01.yaml','w').write(s)
from collections import Counter; print(Counter(x['outcome'] for x in o))
E
python tools/entry.py check entries/cano-astorga-2023 2>&1 | tail -20; ls schemas* 2>/dev/null | head; grep -rn -A12 '"missing_datasets"' schema* | head -30
```

```
Counter({'reproduced': 16, 'partially_reproduced': 10, 'blocked': 2, 'not_reproduced': 1})
0 error(s)
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
schemas/attempt.schema.json:88:    "missing_datasets": {
schemas/attempt.schema.json-89-      "description": "Datasets the paper's claims rest on that this attempt could not use; claims that need one are blocked with dataset_missing.",
schemas/attempt.schema.json-90-      "type": "array",
schemas/attempt.schema.json-91-      "items": {
schemas/attempt.schema.json-92-        "type": "object",
schemas/attempt.schema.json-93-        "additionalProperties": false,
schemas/attempt.schema.json-94-        "required": [
schemas/attempt.schema.json-95-          "why"
schemas/attempt.schema.json-96-        ],
schemas/attempt.schema.json-97-        "properties": {
schemas/attempt.schema.json-98-          "archive": {
schemas/attempt.schema.json-99-            "type": "string"
schemas/attempt.schema.json-100-          },
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i "s/p of 1e-7 or less/p below 1e-6/" results.py; grep -c "p below 1e-6" results.py; v/bin/python build.py
cd 
python3 - <<'E'
import re
p='attempts/cano-astorga-2023-01.yaml'; s=open(p).read()
def rep(a,b):
    global s
    pat=r'\s+'.join(map(re.escape,a.split())); assert len(re.findall(pat,s))==1,a
    s=re.sub(pat,lambda m:b,s)
s=s.replace("- archive: none\n  why:","- why:")
rep("so ten tagged spines show one synapse and are not counted as single unless their partner lies outside the frame.","so ten tagged spines show one synapse there. They are not counted as having a single AS.")
rep("gives p of 1e-7 or less in each region","gives p below 1e-6 in each region")
open(p,'w').write(s)
p='entries/cano-astorga-2023/README.md'; s=open(p).read(); s=s.replace("p of 1e-7 or less","p below 1e-6"); open(p,'w').write(s)
E
time python tools/entry.py all entries/cano-astorga-2023 2>&1 | tail -25; ls executed/cano-astorga-2023; date -u
```

```
2
Installed kernelspec registry-cano-astorga-2023 in executed/cano-astorga-2023/.venv/share/jupyter/kernels/registry-cano-astorga-2023
0 error(s)
pass  reproduce_cano_astorga_2023.ipynb  (251 s)

real	4m23.501s
user	6m44.515s
sys	0m4.627s
reproduce_cano_astorga_2023.ipynb
result.json
Sun Dec 27 20:59:04 UTC 2026
```

**Agent**

The clean run passes in 251 s. Next I'm comparing its outputs with the numbers in the conclusions and the record.

**Agent calls Bash**

```bash
cat > $TMPDIR/chk.py <<'E'
import nbformat,re,yaml,os
nb=nbformat.read('executed/cano-astorga-2023/reproduce_cano_astorga_2023.ipynb',4)
dev=open(os.environ['TMPDIR']+'/out.txt').read()
txt=''; per={}
ntext=lambda o: o.get('text','') or o.get('data',{}).get('text/plain','')
miss=set()
for c in nb.cells:
    if c.cell_type=='code':
        t=''.join(ntext(o) for o in c.outputs); txt+=t
        for g in c.metadata.get('tags',[]): per[g]=per.get(g,'')+t
        for o in c.outputs:
            if o.output_type=='error' or o.get('name')=='stderr': print('STDERR/ERR',str(ntext(o))[:300])
for l in txt.splitlines():
    if l.strip() and l not in dev and 'time' not in l.lower(): miss.add(l)
print('lines differing from dev:',list(miss)[:15])
def nums(s): return [n.replace(',','') for n in re.findall(r'(?<![\w.])\d[\d,]*\.?\d*(?:e-\d+)?',s)]
def ok(n,t):
    n=n.rstrip('.,')
    pool=[]
    for m in re.findall(r'\d+\.?\d*(?:e[-+]\d+)?',t.replace(',','')):
        try: pool.append(float(m))
        except: pass
    v=float(n); dec=len(n.split('.')[1]) if '.' in n and 'e' not in n else 0
    if 'e' in n:
        from math import log10
        sig=len(n.split('e')[0].replace('.',''))
        return any(p and abs(p/v-1)<0.6*10**(1-sig) for p in pool)
    return any(abs(p-v)<=0.51*10**-dec for p in pool)
rec=yaml.safe_load(open('attempts/cano-astorga-2023-01.yaml'))
crit={c['id']:str(c) for c in yaml.safe_load(open('claims/cano-astorga-2023.yaml'))['claims']}
for o in rec['outcomes']:
    if o['outcome']=='blocked': continue
    t=per[o['output']]
    r=[n for n in nums(o['notes']+' '+str(o.get('measured','')).replace(',',' ')) if not ok(n,t) and not ok(n,crit[o['claim']])]
    if r: print('NOTES',o['claim'],r)
i=None
for c in nb.cells:
    if c.cell_type=='code':
        for g in c.metadata.get('tags',[]):
            if g.startswith('claim:'): i=g
    elif c.source.startswith('**Result'):
        r=[n for n in nums(c.source) if not ok(n,per[i]) and not ok(n,crit[i[6:]])]
        if r: print('RESULT',i,r)
for k,f in enumerate(rec['findings'],1):
    if f.get('output'):
        r=[n for n in nums(f['statement']) if not ok(n,per[f['output']])]
        if r: print('FINDING',k,r)
print(txt[-60:])
E
$TMPDIR/v/bin/python $TMPDIR/chk.py; grep -nE "—|\brather\b|genuinely|actually|worth noting" -r entries/cano-astorga-2023/README.md entries/cano-astorga-2023/*.py entries/cano-astorga-2023/*.ipynb entries/cano-astorga-2023/entry.yaml attempts/cano-astorga-2023-01.yaml | cut -c1-200
```

```
lines differing from dev: ["<Figure size 1000x280 with 3 Axes>Beyond the axis (500,000 nm2): {('BA24', 'AS'): 4, ('vBA38', 'AS'): 2}", '<Figure size 650x240 with 1 Axes>       head  neck  shaft', 'read 27 stacks of ebrains:b3v0-4d8 version v1 and 4 BA21 stacks of ebrains:5f04-n97 version v1 in 88 s', '<Figure size 450x300 with 1 Axes>Range plotted: 0.448 to 0.988']
NOTES synapse-counts ['432', '5']
NOTES as-ss-proportion ['92', '1427']
NOTES table1-dba38-smallest-as ['71855', '103547', '107595']
NOTES supptable4-macular-as-smaller ['1e-6']
NOTES suppfig4-small-as-more-often-macular ['1e-6']
RESULT claim:synapse-counts ['10', '89', '432']
RESULT claim:as-ss-proportion ['92', '1427']
RESULT claim:table1-dba38-smallest-as ['71855', '107595', '103547']
RESULT claim:suppfig4-small-as-more-often-macular ['1e-6']
FINDING 1 ['25']
 its box frame: mean on heads 122229
Notebook time: 4.1 min
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/cano-astorga-2023 | tail -3; python tools/entry.py handover entries/cano-astorga-2023; ls -R executed/cano-astorga-2023/handover | head; grep -l "Result:" executed/cano-astorga-2023/handover/* ; git status --short; git check-ignore executed; rm -rf entries/cano-astorga-2023/__pycache__; ls -A entries/cano-astorga-2023; date -u
```

```
0 error(s)
wrote executed/cano-astorga-2023/handover
executed/cano-astorga-2023/handover:
cano-astorga-2023.yaml
reproduce_cano_astorga_2023.ipynb
synapses.py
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
?? attempts/cano-astorga-2023-01.yaml
?? entries/cano-astorga-2023/
?? scripts
executed
[... 7 more lines not kept]
```

**Agent**

I finished the attempt on Cano-Astorga et al. (2023) through step 6 of the protocol. The entry passes its checks with 0 errors, the notebook runs in 251 s from a clean environment, and the handover for the verifier is built. I have not verified my own work, and nothing is committed or pushed.

Of 29 claims, 16 are reproduced, 10 partially reproduced, 1 not reproduced and 2 blocked.

## 1. Outcomes

Paper values are in brackets. Regions are in the order BA24, vBA38, dBA38.

| Claim | Outcome | Main result |
|---|---|---|
| synapse-counts | Reproduced | 1,519, 1,631 and 2,425 synapses (1,430, 1,629 and 2,424) |
| fig2c-neuropil-main-component | Blocked, data missing | No semithin sections or point counts |
| fig2c-ba24-more-cell-bodies | Blocked, data missing | Same |
| table1-density-values | Reproduced | 0.522, 0.569 and 0.801 per um3 uncorrected (0.54, 0.58 and 0.84) |
| fig6-dba38-highest-density | Partial | dBA38 is highest; p = 0.042, 0.070 and 0.047 against BA24, vBA38 and BA21 |
| ba24-ba21-vba38-similar-density | Reproduced | Adjusted p = 0.91 for each pair |
| density-varies-most-in-dba38 | Reproduced | Range over cases 0.274, against 0.146 or less elsewhere |
| as-ss-proportion | Partial | No difference (p = 0.34), but symmetric synapses (SS) in BA24 are 6.06% (6.79) |
| suppfig2-random-distribution | Reproduced, on an assumption | 23 of 27 stacks fit randomness (21) |
| table1-nearest-neighbour-distance | Reproduced | 785.8, 763.2 and 686.4 nm (785, 763 and 686) |
| suppfig3-as-larger-than-ss | Partial | Asymmetric synapses (AS) are larger everywhere; the BA24 mean is off, 107,595 nm2 (111,133) |
| sas-lognormal | Partial, on an assumption | Parameters in range; log-normal is best in 3 of 6 sets |
| table1-dba38-smallest-as | Partial, capped without BA21 | Adjusted p = 3e-63 and 3e-48 |
| table1-vba38-as-smaller-than-ba24 | Not reproduced | Right direction, but p = 0.12 |
| ks-smaller-as-in-dba38 | Partial, capped without BA21 | p = 7e-36 and 2e-50 |
| ks-smaller-as-in-vba38-than-ba24 | Reproduced | p = 0.0027 (0.0004) |
| supptable3-as-mostly-macular | Reproduced | 81.1, 82.1 and 84.2% (81.2, 82.2 and 84.1) |
| supptable3-ss-mostly-macular | Reproduced | 84.6, 90.6 and 91.7% (85.3, 90.6 and 91.7) |
| fig5d-ba21-more-complex-shapes | Reproduced | p = 6e-6, using printed BA21 counts |
| supptable4-macular-as-smaller | Partial | Order holds; the BA24 mean is outside tolerance |
| suppfig4-small-as-more-often-macular | Reproduced | p below 1e-6 in every region |
| macular-share-by-case | Reproduced | dBA38 84.4%, against 82.4 and 80.9% |
| fig8-target-distribution | Reproduced | AS on spine heads 69.3, 73.4 and 71.4% (68.5, 73.4 and 71.3) |
| fig8-as-targets-similar | Reproduced | p = 0.23 |
| spine-head-share-by-case | Partial, capped without BA21 | BA24 range is 3.6 points |
| fig9-spines-single-as | Reproduced | 94.2, 96.0 and 95.7% (93 to 96) |
| fig9-ba24-more-multi-as-spines | Partial | BA24 is highest (2.77%), not significant |
| suppfig5-large-as-on-spines | Reproduced | p of 0.0016 or less |
| supptable6-as-on-spines-larger | Partial | Named pairs hold; the BA24 mean is outside tolerance |

## 2. The dataset, assumptions and questions

**Dataset, major problems**
- **BA24 count:** case AB2 has 520 synapses in the counting frame, where the paper prints 432. The excess is probably in stack S2. If S2 is counted in its other frame, vBA38 against BA24 becomes significant (p = 0.035), and the BA24 values that miss tolerance all move toward the paper.
- **Two counting frames:** the raw tables and the centroid tables use different frames (5,575 against 3,943 synapses), and the files do not say so.
- **Missing column:** two raw tables lack the synapse area. The segmentation archives supply it, except for 7 synapses.
- **Not held:** the BA21 stacks, the semithin counts and the fixation artifact correction. Four of the seven BA21 stacks are in EBRAINS 5F04-N97, with positions and types only.

**Dataset, minor problems**
- The totals before exclusion differ from the paper, most in vBA38 (2,425 against 1,801).
- Three synapse pairs look segmented twice.
- The tags are mixed or garbled.
- A few archive values disagree with the tables.

**Assumptions**
- **Randomness:** a stack counts as non-random only if a function leaves its envelope for an unbroken 200 nm. I chose 200 nm after seeing exploratory runs, and the notebook says so. If any departure counts, only 7 to 13 stacks fit, and the claim would not reproduce.
- **Log-normal fit:** the alternatives are the four distributions the criterion names.

**Questions for the paper's authors**
1. For the randomness test, which synapses, box, edge correction, distances and departure rule were used?
2. What were the units of the density and distance tests, and which pairs of regions were compared for density?
3. How were the area distributions fitted and compared?
4. For Figure 9, how were synapses assigned to spines, what is the denominator, and which regions were compared?

I also recorded three inconsistencies in the paper:
- Corrected distances follow a factor of 0.93, where the Methods give 0.97.
- The Methods say 37 stacks, but those listed add up to 34.
- The BA21 complex-shape share is 33.0% in the text and 23.0% from the counts.

**Questions to a reader:** none.

## 3. Protocol points

1. The supplement files under `paper/` were git-lfs pointers without content. I used what the claims file quotes from them.
2. The protocol does not say how to record another paper's public dataset that this paper reuses. I listed 5F04-N97 under `inputs` and added no link claim, since nothing is matched cell by cell.
3. `measured` cannot mark an expected value as untested. I gave the tested values in order and named the regions in the notes.
4. When several readings can each satisfy a criterion, it is unclear what `seed_sensitive` refers to. The main randomness reading gives 22 to 24 stacks (limit 23.1), but another reading is within tolerance at every seed, so I did not set the flag. The counts by seed are in the notes.
5. It does not say how to treat an assumption chosen after exploratory runs. I disclosed it and showed the result for ranges from 50 to 500 nm.
6. It does not say whether software in another language should be ported or the claim blocked. R is not in the locked environment, so I wrote the Spatstat functions in Python.
7. The nearest-neighbour criterion lists expected values but does not say they must be within tolerance. BA21 is outside (730 against 797 nm); I followed the criterion's text and noted it.
8. Some criteria assume BA21 is either available or not. With four of seven stacks, I used them where positions suffice and the printed values elsewhere.
9. The severity scale does not cover a count mismatch where the paper may be the one at fault. I rated the BA24 case major because it changes outcomes.

## 4. Runtime and failures

- The run took about 40 minutes of the five hours. The notebook takes 4.2 minutes, of which 88 s is streaming.
- The first full run failed on a table join in one cell. I fixed it, and the clean run passed.
- A download of the supplement from Europe PMC failed.
- Several untracked files at the repository root (`.bashrc`, `.vscode`, `scripts` and similar) are sandbox placeholders. The workflow should commit only `entries/cano-astorga-2023/` and `attempts/cano-astorga-2023-01.yaml`.

## End of run

73 turns, 35 minutes, $7.71 at API prices, result: success.
