# buffolo-2021 · author · run 52055076941

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper claims entries docs docs/archives tools
```

```
<persisted-output>
Output too large (69.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/95567e04-268c-4031-a4d5-de47cff087ef/tool-results/b6tx5qyma.txt

Preview (first 2KB):
Sun Dec 27 04:17:13 UTC 2026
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
cat claims/buffolo-2021.yaml; cat docs/archives/zenodo.md
```

```
<persisted-output>
Output too large (71.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/95567e04-268c-4031-a4d5-de47cff087ef/tool-results/b72uf5xe7.txt

Preview (first 2KB):
# Claims for Buffolo, Petrosino, Albini et al. (2021), Cell Death & Disease 12:180, on ZENODO:17805854.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: the version of record, full text with Methods and figure legends (Europe PMC JATS,
# PMC7884694), and the supplement (41419_2021_3465_MOESM1_ESM.docx, Supplementary Figures 1 to 3
# with legends). The significance marks are printed only in the figures, so Figures 1 to 6 were read
# in the PMC open-access PDF and Supplementary Figures 1 to 3 in the docx. The correction of
# 2023-05-08 (doi:10.1038/s41419-023-05805-0) was read too: it changes the funding statement only.
# The paper links no analysis code, so none was read. It names Minianalysis, Prism 7, SigmaStat 13
# and ImageJ. Of the dataset only the title and description on Zenodo were read; they say that it is
# the dataset of this paper, without listing experiments.
#
# The data the paper used, as it reports them (all in vitro, mouse):
# - N2a neuroblastoma cells, differentiated 3 days in retinoic acid, 24 h in supernatant of activated
#   (Stim) or non-activated (NS) T cells (Figure 1a to 1d), or treated with IL-1beta (Suppl. Figure 1).
[... 9 more lines not kept]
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
 "file_path": "claims/buffolo-2021.yaml",
 "allow_large": true
}
```

```
1	# Claims for Buffolo, Petrosino, Albini et al. (2021), Cell Death & Disease 12:180, on ZENODO:17805854.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
3	# protocol as stated in docs/protocol.md (pilot-20).
4	#
5	# Text read: the version of record, full text with Methods and figure legends (Europe PMC JATS,
6	# PMC7884694), and the supplement (41419_2021_3465_MOESM1_ESM.docx, Supplementary Figures 1 to 3
7	# with legends). The significance marks are printed only in the figures, so Figures 1 to 6 were read
8	# in the PMC open-access PDF and Supplementary Figures 1 to 3 in the docx. The correction of
9	# 2023-05-08 (doi:10.1038/s41419-023-05805-0) was read too: it changes the funding statement only.
10	# The paper links no analysis code, so none was read. It names Minianalysis, Prism 7, SigmaStat 13
11	# and ImageJ. Of the dataset only the title and description on Zenodo were read; they say that it is
12	# the dataset of this paper, without listing experiments.
13	#
14	# The data the paper used, as it reports them (all in vitro, mouse):
15	# - N2a neuroblastoma cells, differentiated 3 days in retinoic acid, 24 h in supernatant of activated
16	#   (Stim) or non-activated (NS) T cells (Figure 1a to 1d), or treated with IL-1beta (Suppl. Figure 1).
17	# - Primary cortical neurons, C57BL/6J, embryonic day 17. T cell supernatant from 7 to 8 DIV
18	#   (Figure 1e to 1h); contactless co-culture for 24 h with LPS-activated or vehicle-treated microglia
19	#   from 14 DIV (Figure 2); TNF-alpha, IL-1beta, IFN-gamma, IL-6 or their mix, 20 ng/ml each, from
20	#   7 DIV for 24 h, and IL-1beta for 20 min to 72 h (Figure 3); IL-1beta for 24 h (Figure 4a, 4b) or
[... 923 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/zenodo.md; ls . paper claims entries docs docs/archives tools; git status --short | head
```

```
# Zenodo

- **Datasets.** A record on Zenodo (`zenodo.org`), CERN's general-purpose
  repository, named by its record id: `https://zenodo.org/records/3924718`,
  DOI `10.5281/zenodo.3924718`, is `ZENODO:3924718`, in folders
  `zenodo-3924718`. Zenodo holds every GitHub release archived through its
  integration, posters and slides as well as data, so the registry's list,
  `targets/zenodo.json`, is built from chosen record ids by
  `tools/build_zenodo_targets.py`, which reads each record's metadata, files
  and versions from Zenodo's public REST API and keeps records whose
  `resource_type` is a dataset. The papers are the record's related
  identifiers marked `isSupplementTo`, `isDescribedBy` or `isCitedBy` that
  are journal articles or preprints; otherwise give the paper's DOI to the
  builder (`<record id>=<paper DOI>`), from the paper's data statement.
  Related identifiers marked `isSupplementTo` a GitHub repository are listed
  under `code`.
- **Versions.** Each version of a deposit is a record of its own, with its
  own id and DOI, and a deposit's concept record (`conceptrecid`, with its
  concept DOI) resolves to the latest version. A record id therefore pins a
  version, and `published_version` is the record id. The target list also
[... 1402 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md | cut -c1-600 | head -150; cat papers/datasets/buffolo-2021.yaml; ls papers/author-notes questions | grep -i buff; python3 - <<'E'
import json
d=json.load(open('targets/zenodo.json'))
L=d if isinstance(d,list) else next(v for v in d.values() if isinstance(v,list))
for t in L:
    if '17805854' in json.dumps(t): print(json.dumps(t,indent=1)[:15000])
E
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
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
wc docs/design.md; cut -c1-500 docs/design.md | head -170; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md
```

```
300  2355 15114 docs/design.md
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
   reproduced, with the reason, tells the data owner and the archive what is
   missing.
2. **Give analysts a starting point.** Someone who wants to test a new
[... 220 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | cut -c1-1200 | head -330; python tools/entry.py --help
```

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 60000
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
[... 377 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/95567e04-268c-4031-a4d5-de47cff087ef/tool-results/b2wedynf8.txt; grep -n "^#" $P; grep -niE "statistic|legend|Fig\. ?[0-9]|normaliz|normalis|Kolmogorov|outlier|Bonferroni" $P | cut -c1-2500
```

```
9:## Abstract
15:## Introduction
27:## Materials and methods
29:## Preparation and treatment of N2a cultures
33:## Preparation of activated T cell supernatant
37:## Preparation and treatments of primary neurons
41:## Microglia–neuron co-cultures
45:## RNA isolation and real-time PCR analysis
59:## Western blotting analysis
63:## Subcellular fractionation
67:## Patch-clamp electrophysiology
71:## Calcium imaging
75:## Cell viability
79:## Immunofluorescence
83:## Statistical analysis
87:## Results
89:## Exposure to supernatant from activated T cells differentially regulates REST isoform expression in N2a cells and primary cortical neurons
95:## Exposure to activated T cell supernatant differentially regulates alternative splicing of REST in N2a cells and primary cortical neurons.
101:## Exposure to stimulated microglia-conditioned medium increases REST expression in primary cortical neurons
107:## Contactless co-cultures of neurons and stimulated microglia increases the neuronal expression of REST.
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; python3 -c "import fsspec,openpyxl,scipy,pandas" ; cat > dump.py <<'E'
import fsspec,io,hashlib,openpyxl,urllib.parse,json
b="https://zenodo.org/api/records/17805854"
j=json.load(fsspec.open(b).open()); print(j['metadata']['title'],j['files'],j.get('metadata').get('version'),j['metadata'].get('relations'))
k=j['files'][0]['key']
r=fsspec.open(b+"/files/"+urllib.parse.quote(k)+"/content",block_size=2**20).open().read()
print(len(r),hashlib.md5(r).hexdigest())
w=openpyxl.load_workbook(io.BytesIO(r))
for s in w:
    print("=====",s.title,s.dimensions,s.sheet_state,"merged",s.merged_cells.ranges)
    for row in s.iter_rows():
        c=[(x.coordinate,x.value) for x in row if x.value is not None]
        if c: print(*[f"{a}={v!r}" for a,v in c])
        for x in row:
            if x.comment: print("COMMENT",x.coordinate,x.comment.text)
E
uv run --no-project --with fsspec,aiohttp,requests,openpyxl python -I dump.py
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fsspec,openpyxl,scipy,pandas
ModuleNotFoundError: No module named 'fsspec'
Downloading aiohttp (1.8MiB)
 Downloaded aiohttp
Installed 16 packages in 10ms
Dataset from Buffolo et al., Neuroinflammation induces synaptic scaling through IL-1β-mediated activation of the transcriptional repressor REST/NRSF. Cell Death Dis. 2021 Feb 15;12(2):180. doi: 10.1038/s41419-021-03465-6. PMID: 33589593; PMCID: PMC7884694. [{'id': '1bc381a9-4fd0-4ad0-97dc-aab28b2c140d', 'key': 'Buffolo et al, 2021 Cell Death Dis - deposited data.xlsx', 'size': 15225, 'checksum': 'md5:438883e9eef6813bde3f38e845a74575', 'links': {'self': 'https://zenodo.org/api/records/17805854/files/Buffolo%20et%20al,%202021%20Cell%20Death%20Dis%20-%20deposited%20data.xlsx/content'}}] None {'version': [{'index': 0, 'is_last': True, 'parent': {'pid_type': 'recid', 'pid_value': '17805853'}}]}
15225 438883e9eef6813bde3f38e845a74575
===== Neurons- surnatante A1:E43 visible merged {<MergedCellRange B1:C1>, <MergedCellRange D1:E1>}
A1='Fig. 1 ' B1='REST Protein 24h' D1='Beta catenin  (nuclear fraction'
B2='Unstimulated' C2='Stimulated' D2='Unstimulated' E2='Stimulated'
B3=0.9227769752850422 C3=0.9990414704251585 D3=1.3938291072176239 E3=1.4047191080553163
B4=0.9592320812186752 C4=1.4739787306903323 D4=1.2958260996789308 E4=2.2758621750663215
B5=1.180587077346103 C5=1.451926189551224 D5=0.8058080619852356 E5=3.560799273907637
B6=1.0993052738056097 C6=1.5387412653709902 D6=0.9147010703616208 E6=1.3607881046760084
B7=0.9042007171483128 C7=0.8648824901489948 D7=0.8711430670110053 E7=1.2354520950347767
B8=0.9338978751962568 C8=1.270990112247799 D8=0.7186930552840813 E8=0.8952550688657747
D9=1.0026860771296984 E9=1.7457481342883183
D10=1.333930102610008 E10=1.7278421329109337
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for u in "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41419-021-03465-6/MediaObjects/41419_2021_3465_Fig1_HTML.png" "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41419-021-03465-6/MediaObjects/41419_2021_3465_Fig6_HTML.png" "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41419-021-03465-6/MediaObjects/41419_2021_3465_Fig3_HTML.png"; do curl -sSL -m 60 -o $(basename $u) -w "%{http_code} %{size_download}\n" "$u"; done; ls -la
```

```
503 8739
503 8739
503 8739
total 48
drwxr-xr-x 2 runner runner 4096 Dec 27 04:18 .
drwx------ 7 runner runner 4096 Dec 27 04:17 ..
-rw-r--r-- 1 runner runner 8739 Dec 27 04:18 41419_2021_3465_Fig1_HTML.png
-rw-r--r-- 1 runner runner 8739 Dec 27 04:18 41419_2021_3465_Fig3_HTML.png
-rw-r--r-- 1 runner runner 8739 Dec 27 04:18 41419_2021_3465_Fig6_HTML.png
-rw-r--r-- 1 runner runner  773 Dec 27 04:17 dump.py
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ex.py <<'E'
import fsspec,io,urllib.parse,numpy as np,pandas as pd
from scipy import stats
import statsmodels.formula.api as smf, statsmodels.api as sm
from statsmodels.stats.diagnostic import lilliefors
k="Buffolo et al, 2021 Cell Death Dis - deposited data.xlsx"
r=fsspec.open("https://zenodo.org/api/records/17805854/files/"+urllib.parse.quote(k)+"/content").open().read()
S=pd.read_excel(io.BytesIO(r),sheet_name=None,header=None)
s=list(S.values())
g=lambda i,c:pd.to_numeric(s[i].iloc[2:,c],errors='coerce').dropna().to_numpy(float)
for n,i,a,b in [("rest prot",0,1,2),("bcat",0,3,4),("mrna",1,1,2),("il prot",1,3,4)]:
    x,y=g(i,a),g(i,b)
    print(n,len(x),len(y),x.mean(),y.mean(),"t",stats.ttest_ind(y,x),stats.ttest_ind(y,x,equal_var=False).pvalue)
    for m in("exact","asymptotic"):
        print(m,[stats.mannwhitneyu(y,x,method=m,use_continuity=c).pvalue for c in(0,1)])
    for z in(x,y):
        if z.std()>0: print("KS",stats.kstest(z,'norm',(z.mean(),z.std(ddof=1))).pvalue,lilliefors(z)[1],stats.shapiro(z).pvalue)
v=pd.concat([pd.DataFrame(dict(y=g(2,c),V=V,T=T)) for c,V,T in[(1,"d","v"),(2,"d","i"),(3,"c","v"),(4,"c","i")]])
print(v.groupby(["V","T"]).y.agg(["size","mean","sem","median"]))
m=smf.ols("y~C(V,Sum)*C(T,Sum)",v).fit(); print(sm.stats.anova_lm(m,typ=3)); print(sm.stats.anova_lm(m,typ=2))
def pc(a,b):
    A=v[(v.V==a[0])&(v['T']==a[1])].y;B=v[(v.V==b[0])&(v['T']==b[1])].y
    d=B.mean()-A.mean();t=d/np.sqrt(m.mse_resid*(1/len(A)+1/len(B)));return d,t,2*stats.t.sf(abs(t),m.df_resid),stats.ttest_ind(B,A).pvalue,stats.mannwhitneyu(B,A).pvalue
print(pc("dv","di"),pc("cv","ci"),pc("dv","cv"),sep="\n")
E
uv run --no-project --with fsspec,aiohttp,requests,openpyxl,scipy,statsmodels,pandas python -I ex.py
```

```
Exit code 1
Downloading scipy (33.7MiB)
Downloading numpy (15.0MiB)
Downloading pandas (11.4MiB)
Downloading statsmodels (11.5MiB)
 Downloaded pandas
 Downloaded statsmodels
 Downloaded numpy
 Downloaded scipy
Installed 29 packages in 69ms
rest prot 6 6 0.9999999999999999 1.2665933764057498 t TtestResult(statistic=np.float64(2.1814767984615604), pvalue=np.float64(0.05411023400267378), df=np.float64(10.0)) 0.06775418317417942
exact [np.float64(0.13203463203463203), np.float64(0.13203463203463203)]
asymptotic [np.float64(0.10931457620866636), np.float64(0.12820527503039147)]
Traceback (most recent call last):
  File "/tmp/claude-1001/w/ex.py", line 16, in <module>
    if z.std()>0: print("KS",stats.kstest(z,'norm',(z.mean(),z.std(ddof=1))).pvalue,lilliefors(z)[1],stats.shapiro(z).pvalue)
                             ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.cache/uv/archive-v0/LxoKNU1-WP5af1Cj/lib/python3.13/site-packages/scipy/stats/_axis_nan_policy.py", line 601, in axis_nan_policy_wrapper
    res = hypotest_fun_out(*samples, **kwds)
  File "/home/runner/.cache/uv/archive-v0/LxoKNU1-WP5af1Cj/lib/python3.13/site-packages/scipy/_lib/_util.py", line 882, in wrapper
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i "s/stats.kstest(z,'norm',(z.mean(),z.std(ddof=1))).pvalue/stats.kstest((z-z.mean())\/z.std(ddof=1),'norm').pvalue/" ex.py
cat >> ex.py <<'E'
print("il1 24h mRNA diff vs 1", stats.ttest_1samp(g(1,2),1), stats.ttest_1samp(g(1,4),1))
def denom(col,lo=0):
    for q in range(1,41):
        pass
# batches by integer counts
D,E=g(0,3),g(0,4)
for n,z in(("D",D),("E",E)):
    for name,u in(("b1",D[:6].mean()),("b2",D[6:].mean())): pass
    print(n,[ (round(a*551/6,3),round(a*2234/20,3)) for a in z])
print(D[:6].mean(),D[6:].mean())
raw=s[2].iloc[2:,1:5].apply(pd.to_numeric,errors='coerce').to_numpy(float)
for i,row in enumerate(raw): print(i+3,[ [round(x*u,3) for u in(23/8,11,19/9)] if x==x else None for x in row])
E
uv run --no-project --with fsspec,aiohttp,requests,openpyxl,scipy,statsmodels,pandas python -I ex.py
```

```
/home/runner/.cache/uv/archive-v0/LxoKNU1-WP5af1Cj/lib/python3.13/site-packages/scipy/stats/_axis_nan_policy.py:601: RuntimeWarning: Precision loss occurred in moment calculation due to catastrophic cancellation. This occurs when the data are nearly identical. Results may be unreliable.
  res = hypotest_fun_out(*samples, **kwds)
rest prot 6 6 0.9999999999999999 1.2665933764057498 t TtestResult(statistic=np.float64(2.1814767984615604), pvalue=np.float64(0.05411023400267378), df=np.float64(10.0)) 0.06775418317417942
exact [np.float64(0.13203463203463203), np.float64(0.13203463203463203)]
asymptotic [np.float64(0.10931457620866636), np.float64(0.12820527503039147)]
KS 0.5224073946418242 0.07623115673340256 0.1024399658825686
KS 0.7772779803806784 0.3157095519515815 0.2825582899718405
bcat 26 30 1.0000000000000002 1.5511377526516226 t TtestResult(statistic=np.float64(3.771783519195285), pvalue=np.float64(0.00040399440772690646), df=np.float64(54.0)) 0.0003319755345118103
exact [np.float64(0.00019928146253550511), np.float64(0.00019928146253550511)]
asymptotic [np.float64(0.0002912235904736548), np.float64(0.0003006157263094548)]
KS 0.6026327207180647 0.18637088914499267 0.031008377310050093
KS 0.631922063237412 0.21018185800253592 0.005510917161555962
mrna 8 5 0.9999999999999999 1.277333164884953 t TtestResult(statistic=np.float64(5.484782953106878), pvalue=np.float64(0.00019055707120246816), df=np.float64(11.0)) 0.0034984583329384037
exact [np.float64(0.003108003108003108), np.float64(0.003108003108003108)]
asymptotic [np.float64(0.0034388195054274313), np.float64(0.004392145593845467)]
KS 0.07436045903736233 0.0009999999999998899 0.0015357425577149908
KS 0.956617627585394 0.7436994942676176 0.8863100592890174
il prot 6 4 1.0 1.3769922873811953 t TtestResult(statistic=np.float64(4.082728304768293), pvalue=np.float64(0.0035208252028003702), df=np.float64(8.0)) 0.04830099347312114
exact [np.float64(0.009523809523809525), np.float64(0.009523809523809525)]
asymptotic [np.f
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/95567e04-268c-4031-a4d5-de47cff087ef/tool-results/b2wedynf8.txt; sed -n '67,81p;93p' $P; ls -la schemas; python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'],len(n['cells']))
for c in n['cells'][:6]+n['cells'][-2:]: print('-----',c['cell_type'],c.get('id'),c['metadata']);print(''.join(c['source'])[:3500])
E
head -60 entries/fouke-2025/omr.py; grep -n "def check\|problems.append\|errors.append\|fail(" tools/entry.py | cut -c1-220 | head -90
curl -s "https://zenodo.org/api/records?q=Buffolo%20REST%20IL-1&size=10" | python3 -c "
import json,sys
d=json.load(sys.stdin)['hits'];print(d['total']);[print(h['id'],h['metadata']['title'][:150]) for h in d['hits']]"
```

**Agent calls Bash**

```bash
cat schemas/attempt*; ls questions | head -3; date -u
```

Result: the fetched text is not kept.

```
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
    "id": {
[... 832 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/b24f8140fe1bef455a60a484620f4f63/dataviz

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
sed -n 60,420p tools/entry.py; cat schemas/entry.schema.json | head -80
```

```
from jsonschema import Draft202012Validator

sys.path.insert(0, str(Path(__file__).resolve().parent))
from roots import PROTOCOL, REGISTRY  # noqa: E402

ROOT = REGISTRY   # the records (tools/roots.py)
PYTHON_VERSION = "3.13"
HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
RUN_VERSION = 1                           # raise when `run` changes in a way that changes what a run produces
REUSE_DAYS = 30                           # executed copies older than this are made again
MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"

EMBEDDED_IMAGE = re.compile(r"data:image/|iVBORw0KGgo|/9j/4AAQ")
READS_A_FIGURE = re.compile(r"""(imread|Image\.open|IPython\.display\.Image|display\.Image)\s*\(""")
LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)


class Report:
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz && grep -n "#" references/palette.md | head -40; mkdir -p $TMPDIR/w; cd - ; mkdir -p entries/buffolo-2021
cat > entries/buffolo-2021/entry.yaml <<'E'
schema_version: 1
name: buffolo-2021
type: reproduction
title: REST, nuclear β-catenin and excitatory synapses in inflamed neurons (Buffolo et al. 2021)
description: Tests the findings of Buffolo, Petrosino, Albini et al. (2021) on Zenodo record 17805854,
  one Excel workbook with the values behind parts of Figures 1, 3 and 6 for cultured mouse cortical
  neurons. It compares REST protein and nuclear β-catenin after supernatant of activated T cells, and
  the density of VGLUT1/Homer1 synapses in REST knockout and control neurons with and without IL-1β.
  The electrophysiology, calcium imaging, N2a cell and inhibitory synapse data are not in the record.
license: Apache-2.0
notebooks:
- path: reproduce_buffolo_2021.ipynb
  title: Reproducing Buffolo et al. (2021) from Zenodo record 17805854
  runtime_minutes: 1
helpers:
- deposited.py
related:
- id: zenodo:17805854/17805854
  relation: uses_data
- id: doi:10.1038/s41419-021-03465-6
  relation: reproduces
E
printf '%s\n' aiohttp fsspec matplotlib numpy openpyxl pandas requests scipy statsmodels > entries/buffolo-2021/requirements.in
cat > entries/buffolo-2021/deposited.py <<'E'
"""Loading and tests for the deposited values of Buffolo et al. (2021), Zenodo record 17805854.

Buffolo, Petrosino, Albini et al. (2021), Cell Death & Disease 12:180, doi:10.1038/s41419-021-03465-6.

The record holds one Excel workbook of three sheets. It is read from Zenodo into memory, its MD5 is
checked against the record's, and nothing is written to disk.

Where the choices come from:

- Which column is which panel is not in the paper. `COLUMNS` gives the mapping used, from the
  sheets' titles and headings (the notebook's data check says why for each).
- Two groups: the Student's t test and the Mann-Whitney test, exact and by normal approximation, are
  the readings the claims' criteria name. The rule that picks one (t when the Kolmogorov-Smirnov test
  finds both groups normal) is in the paper's Methods, "Statistical analysis". Its form is open, so
  the plain test with the sample's mean and SD and the Lilliefors correction are both run.
- Four groups: two-way ANOVA with Bonferroni's tests (Figure 6 legend). The comparisons use the
  ANOVA's residual variance, as Bonferroni's tests after an ANOVA do (standard form). The three
  families are those of the criteria. The uncorrected p is a lower bound for any family.
- The exact Mann-Whitney p is conditional on the observed ties (midranks), computed by counting.
- `STEPS`: the smallest nonzero value in each block of the VGLUT sheet, as an exact fraction. They
  were found by looking at the data, and the notebook checks them on every value.
"""

from __future__ import annotations

import hashlib
import io
from fractions import Fraction
from urllib.parse import quote

import fsspec
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.stats.diagnostic import lilliefors

RECORD = "17805854"   # the only version of the deposit; its record id is its version
KEY = "Buffolo et al, 2021 Cell Death Dis - deposited data.xlsx"
MD5 = "438883e9eef6813bde3f38e845a74575"
URL = f"https://zenodo.org/api/records/{RECORD}/files/{quote(KEY)}/content"

# measure: (sheet number, {group: column letter})
COLUMNS = {
    "REST protein, T cell supernatant": (0, {"NS": "B", "Stim": "C"}),
    "nuclear beta-catenin, T cell supernatant": (0, {"NS": "D", "Stim": "E"}),
    "REST mRNA, IL-1b 24 h": (1, {"Veh": "B", "IL-1b": "C"}),
    "REST protein, IL-1b 24 h": (1, {"Veh": "D", "IL-1b": "E"}),
    "VGLUT puncta": (2, {"dCre Veh": "B", "dCre IL-1b": "C", "Cre Veh": "D", "Cre IL-1b": "E"}),
}
FIRST_ROW = 3   # values start in spreadsheet row 3, under the two heading rows

GROUPS = ["dCre Veh", "dCre IL-1b", "Cre Veh", "Cre IL-1b"]
FAMILIES = {   # the readings of the criteria
    "(a) all six pairs": 6,
    "(b) the three the text discusses": 3,
    "(c) two within the factor": 2,
}
STEPS = {1: Fraction(8, 23), 2: Fraction(1, 11), 3: Fraction(9, 19)}


def load() -> dict[str, pd.DataFrame]:
    """The workbook's sheets as raw tables, indexed by spreadsheet row and column letter."""
    with fsspec.open(URL, block_size=2**20) as f:
        raw = f.read()
    found = hashlib.md5(raw).hexdigest()
    if found != MD5:
        raise ValueError(f"MD5 {found}, expected {MD5}")
    sheets = pd.read_excel(io.BytesIO(raw), sheet_name=None, header=None)
    for t in sheets.values():
        t.index = np.arange(1, len(t) + 1)
        t.columns = [chr(ord("A") + i) for i in range(t.shape[1])]
    return sheets


def groups(sheets: dict[str, pd.DataFrame], measure: str) -> dict[str, pd.Series]:
    """The values of a measure by group, indexed by spreadsheet row; blank cells are left out."""
    number, cols = COLUMNS[measure]
    table = list(sheets.values())[number]
    return {g: table.loc[FIRST_ROW:, c].dropna().astype(float) for g, c in cols.items()}


def exact_mann_whitney(x, y) -> float:
    """Two-sided exact p of the rank sum, given the ties: P(|W - E W| >= observed) over all splits."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    ranks = np.rint(2 * stats.rankdata(np.concatenate([x, y]))).astype(int)   # doubled midranks are whole
    n, total = len(x), int(ranks.sum())
    ways = [[0] * (total + 1) for _ in range(n + 1)]   # ways[k][s]: subsets of size k with rank sum s
    ways[0][0] = 1
    for r in ranks:
        for k in range(n, 0, -1):
            below, here = ways[k - 1], ways[k]
            for s in range(total, r - 1, -1):
                if below[s - r]:
                    here[s] += below[s - r]
    centre = n * total / len(ranks)
    seen = abs(ranks[:n].sum() - centre)
    hits = sum(w for s, w in enumerate(ways[n]) if abs(s - centre) >= seen - 1e-9)
    return hits / sum(ways[n])


def normality(x) -> dict[str, float]:
    x = np.asarray(x, float)
    z = (x - x.mean()) / x.std(ddof=1)
    return {"KS p, plain": stats.kstest(z, "norm").pvalue, "KS p, Lilliefors": lilliefors(x)[1]}


def two_group(control, treated) -> dict[str, float]:
    """Difference of means (treated minus control), its 95% CI, and every reading of the test."""
    c, t = np.asarray(control, float), np.asarray(treated, float)
    test = stats.ttest_ind(t, c)
    ci = test.confidence_interval(0.95)
    return {
        "n control": len(c), "n treated": len(t), "mean control": c.mean(), "mean treated": t.mean(),
        "difference": t.mean() - c.mean(), "CI low": ci.low, "CI high": ci.high,
        "t": test.statistic, "p, Student t": test.pvalue,
        "p, Mann-Whitney exact": exact_mann_whitney(c, t),
        "p, Mann-Whitney normal": stats.mannwhitneyu(t, c, method="asymptotic", use_continuity=False).pvalue,
        "p, Mann-Whitney normal, continuity": stats.mannwhitneyu(t, c, method="asymptotic").pvalue,
    }


def long_table(by_group: dict[str, pd.Series]) -> pd.DataFrame:
    """One row per value, with its group, virus, treatment and spreadsheet row."""
    out = pd.concat([pd.DataFrame({"y": s.to_numpy(), "row": s.index, "group": g}) for g, s in by_group.items()],
                    ignore_index=True)
    out[["virus", "treatment"]] = out["group"].str.split(" ", n=1, expand=True)
    return out


def two_way(table: pd.DataFrame, block: bool = False):
    """The fitted two-way ANOVA (virus by treatment, sum contrasts) and its table with type III sums of
    squares; with `block`, the block of the sheet is added as a factor."""
    formula = "y ~ C(virus, Sum) * C(treatment, Sum)" + (" + C(block, Sum)" if block else "")
    fit = smf.ols(formula, table).fit()
    return fit, sm.stats.anova_lm(fit, typ=3)


def compare(table: pd.DataFrame, a: str, b: str) -> dict[str, float]:
    """Group b minus group a on the ANOVA's residual variance: difference, 95% CI, uncorrected p, and the
    Bonferroni p of each family."""
    fit, _ = two_way(table)
    x, y = table.y[table.group == a], table.y[table.group == b]
    d = y.mean() - x.mean()
    se = np.sqrt(fit.mse_resid * (1 / len(x) + 1 / len(y)))
    p = 2 * stats.t.sf(abs(d / se), fit.df_resid)
    half = stats.t.ppf(0.975, fit.df_resid) * se
    return {"mean a": x.mean(), "mean b": y.mean(), "difference": d, "CI low": d - half, "CI high": d + half,
            "uncorrected p": p, **{k: min(1.0, m * p) for k, m in FAMILIES.items()}}


def dunn(table: pd.DataFrame, a: str, b: str) -> float:
    """Uncorrected two-sided p of Dunn's test for two groups, with the tie correction."""
    r = pd.Series(stats.rankdata(table.y), index=table.index)
    n = len(r)
    ties = table.y.value_counts()
    var = n * (n + 1) / 12 - (ties**3 - ties).sum() / (12 * (n - 1))
    x, y = r[table.group == a], r[table.group == b]
    return 2 * stats.norm.sf(abs(y.mean() - x.mean()) / np.sqrt(var * (1 / len(x) + 1 / len(y))))


def blocks_of(value: float) -> list[int]:
    """The blocks of the VGLUT sheet whose step divides a value into a whole number."""
    return [b for b, s in STEPS.items() if abs(value / float(s) - round(value / float(s))) < 1e-6]


def add_blocks(table: pd.DataFrame, unsettled: int = 2) -> pd.DataFrame:
    """Block and whole-number count per value. A zero fits every block and takes that of its nearest
    nonzero neighbours in the column; two zeros of the dCre IL-1b column (rows 18 and 19) lie between
    blocks 2 and 3 and take `unsettled`."""
    out = table.copy()
    out["block"] = [blocks_of(v)[0] if v > 0 else np.nan for v in out.y]
    for i in out.index[out.block.isna()]:
        near = out[(out.group == out.group[i]) & out.block.notna()]
        before, after = near[near.row < out.row[i]], near[near.row > out.row[i]]
        fits = {before.block.iloc[-1] if len(before) else after.block.iloc[0],
                after.block.iloc[0] if len(after) else before.block.iloc[-1]}
        if out.row[i] in (4,) and len(before):   # row 4 follows a block 1 value directly, blanks come after it
            fits = {before.block.iloc[-1]}
        out.loc[i, "block"] = fits.pop() if len(fits) == 1 else unsettled
    out["block"] = out.block.astype(int)
    out["count"] = [round(v / float(STEPS[b])) for v, b in zip(out.y, out.block)]
    return out
E
```

```
1:# Reference palette
8:## How to use these values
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
47:## Categorical palette
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/build.py <<'PY'
import nbformat as nbf, yaml, sys
cl={c['id']:c for c in yaml.safe_load(open('claims/buffolo-2021.yaml'))['claims']}
T=['fig1e-neuron-rest-protein-up','fig1h-neuron-nuclear-bcatenin-up','fig6b-control-excitatory-density-down','fig6b-rest-ko-occludes-excitatory-density']
O={T[0]:'not reproduced',T[1]:'reproduced (rests on an assumption)',T[2]:'not reproduced (rests on an assumption)',T[3]:'reproduced (rests on an assumption)'}
PART={'fig3a-il1b-selective-rest-mrna':'the other cytokines and the mix are not in the record',
'fig3b-il1b-selective-rest-protein':'the other cytokines and the mix are not in the record',
'fig3c-il1b-rest-mrna-fast':'the 20 min, 48 h and 72 h groups are not in the record',
'fig3d-il1b-rest-protein-24h':'the 20 min group is not in the record',
'fig6bd-rest-ko-synapse-density-up':'the inhibitory synapse counts are not in the record'}
def why(i): return PART.get(i,'no data for it in the record')
C=[]
md=lambda s:C.append(nbf.v4.new_markdown_cell(s.strip()))
def code(s,*t):
    c=nbf.v4.new_code_cell(s.strip())
    if t:c.metadata['tags']=list(t)
    C.append(c)
q=lambda i:"> "+cl[i]['statement']+f" ({cl[i]['source']})"
rows="\n".join(f"| {i} | {'tested' if i in T else 'blocked, data missing: '+why(i)} |" for i in cl)
md(f"""# Reproducing Buffolo et al. (2021) from Zenodo record 17805854

**Paper.** Buffolo F, Petrosino V, Albini M, et al. (2021). Neuroinflammation induces synaptic scaling
through IL-1β-mediated activation of the transcriptional repressor REST/NRSF. *Cell Death & Disease*
12:180. [doi:10.1038/s41419-021-03465-6](https://doi.org/10.1038/s41419-021-03465-6). The claims file
was written from the version of record (full text and supplement).

**Dataset.** [ZENODO:17805854](https://zenodo.org/records/17805854), doi:10.5281/zenodo.17805854,
published 2025-12-03. The paper cites no deposit. This is the only published version, so it is the one
pinned. It holds one file, read here from Zenodo into memory:

| File | Bytes | MD5 |
|---|---|---|
| Buffolo et al, 2021 Cell Death Dis - deposited data.xlsx | 15225 | 438883e9eef6813bde3f38e845a74575 |

**What the record holds.** Five measures in cultured cortical neurons, one value per row, in three
sheets. There is no README. A search of Zenodo for the paper's subject found no other record of it, and
the paper's data statement says that data are available from the corresponding author on request.

No random numbers are drawn in this notebook.

| Claim | Status |
|---|---|
{rows}""")
code("""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import deposited as dep

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)

sheets = dep.load()
print(f"Zenodo record {dep.RECORD}: {dep.KEY}, MD5 {dep.MD5} confirmed")

INK, MUTED, BLUE, ORANGE = "#191919", "#666666", "#257de0", "#f47230"   # control blue, treated orange


def strip(ax, by_group, title, ylabel):
    \"\"\"Every value as a point, with the mean as a bar; y starts at 0 and covers every value.\"\"\"
    for i, (g, s) in enumerate(by_group.items()):
        x = i + 0.28 * (((np.arange(len(s)) * 0.618) % 1) - 0.5)   # a fixed spread, so points do not overlap
        ax.scatter(x, s, s=34, color=BLUE if i % 2 == 0 else ORANGE, edgecolor="white", linewidth=1, zorder=2)
        ax.plot([i - 0.25, i + 0.25], [s.mean()] * 2, color=INK, lw=2, zorder=3)
    ax.set_xticks(range(len(by_group)), [f"{g}\\nn = {len(s)}" for g, s in by_group.items()], color=INK)
    ax.set_ylim(0, 1.08 * max(s.max() for s in by_group.values()))
    ax.set_title(title, loc="left", color=INK, fontsize=10)
    ax.set_ylabel(ylabel, color=MUTED)
    ax.tick_params(colors=MUTED)
    ax.spines[["top", "right"]].set_visible(False)
""")
md("## Data check\n\nWhat each sheet holds, and which panel of the paper it can belong to.")
code("""
for name, t in sheets.items():
    print(f"Sheet {name!r}, headings:")
    for r in (1, 2):
        print("   ", {c: v for c, v in t.loc[r].items() if isinstance(v, str)})
rows = []
for measure in dep.COLUMNS:
    for g, s in dep.groups(sheets, measure).items():
        rows.append({"measure": measure, "group": g, "n": len(s), "min": s.min(), "max": s.max(), "mean": s.mean(),
                     "median": s.median(), "distinct values": s.nunique(), "zeros": int((s == 0).sum())})
print("\\nValues loaded (relative to control, no unit given):")
print(pd.DataFrame(rows).round(4).to_string(index=False))
""","sanity")
md("""
How the columns were matched to panels (the record gives no mapping to the paper):

- Sheet 1, "Neurons- surnatante" (Italian for supernatant), "Fig. 1". Neurons with supernatant are Figure 1e
  to 1h. "REST Protein 24h" is Figure 1e, right, and "Beta catenin (nuclear fraction" is Figure 1h, the only
  nuclear β-catenin panel with neurons and supernatant.
- Sheet 2, "N2A -Neuronsi IL1beta ", "Fig. 2". Both headings say "24h Neurons". In the published paper IL-1β in
  neurons is Figure 3, and Figure 2 is the microglia co-culture. The values can belong to the IL-1β 24 h group
  of Figure 3a and 3c (mRNA), and 3b and 3d (protein). Despite the sheet's name it has no N2a data.
- Sheet 3, "VGLUT puncta ", "Fig. 4", with virus and IL-1β groups. In the published paper this is Figure 6b.

The control means of the first four measures are 1, as values relative to control should be. The VGLUT
control mean is not 1; the finding on blank cells below shows why.
""")
code("""
have = {
    "Figure 1a-d (N2a)": "none", "Figure 1e-h (neurons, supernatant)": "REST protein; nuclear beta-catenin",
    "Figure 2 (microglia)": "none", "Figure 3a-d (IL-1b, REST)": "control and IL-1b 24 h only",
    "Figure 3e-g (REST4, targets)": "none", "Figure 4 (beta-catenin, pCREB, mEPSCs)": "none",
    "Figure 5 (mEPSCs, mIPSCs)": "none", "Figure 6b (VGLUT/Homer1)": "all four groups",
    "Figure 6d, 6e (VGAT/Gephyrin, calcium)": "none", "Supplementary Figures 1 to 3": "none",
}
print("Sheets in the workbook:", list(sheets))
for k, v in have.items():
    print(f"{k:42s} {v}")
""","finding-missing-data")
md("""
Most of the paper's figures have no data in the record: there are no recordings or per-cell values of
synaptic currents, no calcium imaging, no N2a data and no inhibitory synapse counts.
""")
code("""
import deposited as dep

sheets = dep.load()
for name, t in sheets.items():
    print(repr(name), "->", repr(t.loc[1, "A"]), "|", [v for v in t.loc[1, "B":] if isinstance(v, str)])
""","finding-figure-labels")
md("The sheets' figure numbers for the IL-1β and VGLUT data (2 and 4) are not the published ones (3 and 6).")
code("""
import deposited as dep

# Each value times the whole-number total of its block's controls should be whole if the values are whole
# numbers (such as grey levels) divided by the mean of the block's controls.
bcat = dep.groups(dep.load(), "nuclear beta-catenin, T cell supernatant")
steps = {1: 6 / 551, 2: 20 / 2234}   # controls per block / sum of their whole numbers
print("mean of controls, rows 3-8:", round(bcat["NS"].loc[3:8].mean(), 6), " rows 9-28:", round(bcat["NS"].loc[9:].mean(), 6))
bcat_block = {}
for g, s in bcat.items():
    bcat_block[g] = s.map(lambda v: [b for b, st in steps.items() if abs(v / st - round(v / st)) < 1e-3])
    print(g, "blocks that fit each value:", bcat_block[g].map(str).value_counts().to_dict(),
          "; rows of block 1:", [r for r, b in bcat_block[g].items() if b == [1]])
""","finding-no-experiment-ids")
md("""
The nuclear β-catenin values are whole numbers divided by the mean of their control group, in two blocks:
6 NS and 3 Stim values in the first, 20 and 27 in the second. Every value fits exactly one block. So the
values were normalised in two groups. The Figure 1 legend gives at least three independent experiments. The
record names no experiment, preparation, coverslip or cell for any value, in this or any other sheet.
""")
code("""
import deposited as dep

table = dep.add_blocks(dep.long_table(dep.groups(dep.load(), "VGLUT puncta")))
nonzero = table[table.y > 0]
print("nonzero values that fit exactly one block:", sum(len(dep.blocks_of(v)) == 1 for v in nonzero.y), "of", len(nonzero))
print("\\nWhole-number counts of dCre Veh by spreadsheet row, blank cells shown as '-':")
control = table[table.group == "dCre Veh"].set_index("row")
for b, rows in {1: range(3, 11), 2: range(11, 16), 3: range(16, 25)}.items():
    step = dep.STEPS[b]
    shown = [str(control["count"].get(r, "-")) for r in rows]
    present = control["count"].reindex(rows).dropna()
    print(f"  block {b}, rows {rows[0]}-{rows[-1]}: {' '.join(shown)}  -> {len(present)} values, sum {int(present.sum())};"
          f" the divisor 1/step is {1 / step} = {step.denominator} / {step.numerator}")
print("\\nzeros kept in each group:", {g: int((table.y[table.group == g] == 0).sum()) for g in dep.GROUPS})
print("mean of dCre Veh as deposited:", round(control.y.mean(), 4))
filled = list(control.y) + [float(dep.STEPS[1]), 0, 0, 0]
print("mean with the four missing values that the divisors imply (counts 1, 0, 0, 0):", round(sum(filled) / len(filled), 4), "n =", len(filled))
""","finding-blank-controls")
md("""
The VGLUT values are whole-number counts divided by a number that differs between three blocks. In block 2 the
divisor (11) is the mean of the five dCre Veh counts. In blocks 1 and 3 it is not the mean of the counts that
are there (22/6 and 19/7), but it is their mean if the blank cells of the column are filled: 23/8 needs two more
counts that sum to 1, and 19/9 needs two more zeros. The column has exactly the matching number of rows (8, 5
and 9). This is consistent with four dCre Veh counts (1, 0, 0 and 0) having been used for the normalisation
and then left out of the deposited column. Zeros are kept in the IL-1β groups. The record says nothing about
the blanks. The other columns also have blank cells, whose content cannot be inferred.
""")
code("""
import deposited as dep

sheets = dep.load()
m = dep.groups(sheets, "REST mRNA, IL-1b 24 h")
base = m["Veh"].mode()[0]
print("REST mRNA control values:", m["Veh"].round(6).tolist())
print("divided by the repeated value:", (m["Veh"] / base).round(4).tolist())
print("IL-1b values divided by it:   ", (m["IL-1b"] / base).round(4).tolist())
print("REST protein control values:", dep.groups(sheets, "REST protein, IL-1b 24 h")["Veh"].tolist())
""","finding-fixed-controls")
md("""
Six of the eight REST mRNA controls are the same number, and all six REST protein controls are 1. This is what
results when each experiment's control is set to 1 (reading (ii) of the Figure 3 criteria), for the mRNA followed
by a division by the control mean. The spread of the controls is then not in the data, so tests against them
understate the variance.
""")
# claim 1
md(f"## REST protein after T cell supernatant (Figure 1e, right)\n\n{q(T[0])}\n\nThe criterion asks for a higher mean in Stim with p < 0.05, by the t test when the Kolmogorov-Smirnov test finds both\ngroups normal (Methods, \"Statistical analysis\") and Mann-Whitney otherwise.")
code("""
rest = dep.groups(sheets, "REST protein, T cell supernatant")
print("Normality:", {g: {k: round(p, 3) for k, p in dep.normality(s).items()} for g, s in rest.items()})
print(pd.Series(dep.two_group(rest["NS"], rest["Stim"])).round(4).to_string())
print("\\nVariants, which do not decide:")
print("  Welch t test p =", round(stats.ttest_ind(rest["Stim"], rest["NS"], equal_var=False).pvalue, 4))
print("  t test taking each row as a pair p =", round(stats.ttest_rel(rest["Stim"].to_numpy(), rest["NS"].to_numpy()).pvalue, 4))
print("  one-tailed Student t p =", round(stats.ttest_ind(rest["Stim"], rest["NS"], alternative="greater").pvalue, 4))
print("  Student t p leaving out one Stim value:", {round(v, 3): round(stats.ttest_ind(rest["Stim"].drop(r), rest["NS"]).pvalue, 4)
                                                for r, v in rest["Stim"].items()})
fig, ax = plt.subplots(figsize=(4, 3.2))
strip(ax, rest, "REST protein (Figure 1e)", "relative to control")
plt.show()
""","claim:"+T[0])
md("""@@R0""")
md(f"## Nuclear β-catenin after T cell supernatant (Figure 1h)\n\n{q(T[1])}\n\nThe criterion asks for a higher mean in Stim with p < 0.05. The claims file reads four points per group in the figure;\nthe record has 26 and 30 values, with nothing that groups them into four. Each deposited value is taken as a data point,\nwhich is an assumption. The two blocks found above are used for the variants.")
code("""
print("Normality:", {g: {k: round(p, 3) for k, p in dep.normality(s).items()} for g, s in bcat.items()})
print(pd.Series(dep.two_group(bcat["NS"], bcat["Stim"])).round(6).to_string())
print("\\nVariants, which do not decide:")
means = {}
for b in (1, 2):
    c, t = (bcat[g][bcat_block[g].map(lambda x: x == [b])] for g in ("NS", "Stim"))
    r = dep.two_group(c, t)
    means[b] = (c.mean(), t.mean())
    print(f"  block {b} alone: n = {len(c)} and {len(t)}, means {c.mean():.3f} and {t.mean():.3f}, difference "
          f"{r['difference']:.3f} (95% CI {r['CI low']:.3f} to {r['CI high']:.3f}), t test p = {r['p, Student t']:.4g}, "
          f"Mann-Whitney exact p = {r['p, Mann-Whitney exact']:.4g}")
r = dep.two_group(*zip(*means.values()))
print(f"  means of the two blocks (n = 2 and 2): difference {r['difference']:.3f} (95% CI {r['CI low']:.3f} to {r['CI high']:.3f}), t test p = {r['p, Student t']:.3f}")
fig, ax = plt.subplots(figsize=(4, 3.2))
strip(ax, bcat, "Nuclear β-catenin (Figure 1h)", "relative to control")
plt.show()
""","claim:"+T[1])
md("@@R1")
md(f"""## Excitatory synapse density (Figure 6b)

{q(T[2])}

{q(T[3])}

Two-way ANOVA (virus by treatment) with Bonferroni's tests, as the Figure 6 legend names, under the three families of the
criteria. The legend's points come from "independent coverslips"; the record does not name coverslips, so each deposited
value is taken as a data point (reading (i)) and the mean per coverslip (reading (ii)) cannot be computed. This is an
assumption.""")
code("""
vglut = dep.groups(sheets, "VGLUT puncta")
table = dep.add_blocks(dep.long_table(vglut))
fit, anova = dep.two_way(table)
print(table.groupby("group").y.agg(["size", "mean", "sem", "median", "min", "max"]).loc[dep.GROUPS].round(3).to_string())
print("\\nTwo-way ANOVA (type III):")
print(anova.round(4).to_string())
print("\\nNormality, Lilliefors p:", {g: round(dep.normality(s)["KS p, Lilliefors"], 4) for g, s in vglut.items()})
fig, ax = plt.subplots(figsize=(6, 3.4))
strip(ax, vglut, "VGLUT1/Homer1 puncta (Figure 6b)", "relative to dCre Veh")
plt.show()
""")
code("""
PAIRS = {"IL-1b vs Veh in dCre": ("dCre Veh", "dCre IL-1b"), "IL-1b vs Veh in Cre": ("Cre Veh", "Cre IL-1b")}


def variants(pair):
    \"\"\"The comparison under other treatments of the same values; none of them decides.\"\"\"
    a, b = pair
    filled = pd.concat([dep.long_table(vglut), pd.DataFrame({"y": [float(dep.STEPS[1]), 0.0, 0.0, 0.0], "group": "dCre Veh",
                        "virus": "dCre", "treatment": "Veh"})], ignore_index=True)
    block_means = {u: dep.add_blocks(dep.long_table(vglut), u).groupby(["group", "virus", "treatment", "block"]).y.mean().reset_index()
                   for u in (2, 3)}
    out = {
        "as deposited": table,
        "with the four missing controls": filled,
        "whole-number counts": table.assign(y=table["count"]),
        "without the dCre Veh value 5.21": table[~((table.group == "dCre Veh") & (table.y > 5))],
        "means of the three blocks": block_means[2],
        "same, zeros of rows 18-19 in block 3": block_means[3],
    }
    rows = {k: dep.compare(t, a, b) for k, t in out.items()}
    print(pd.DataFrame(rows).T.round(4).to_string())
    x, y = vglut[a], vglut[b]
    print(f"These two groups alone, uncorrected: Student t p = {stats.ttest_ind(y, x).pvalue:.4f}, "
          f"Mann-Whitney exact p = {dep.exact_mann_whitney(x, y):.4f}")
    d = dep.dunn(table, a, b)
    print(f"Kruskal-Wallis over the four groups p = {stats.kruskal(*vglut.values()).pvalue:.2g}; Dunn's test for this pair: "
          f"uncorrected p = {d:.4f}, times 6, 3, 2 = {', '.join(f'{min(1, m * d):.4f}' for m in dep.FAMILIES.values())}")


print("IL-1b vs Veh in dCre neurons, by the paper's test:")
print(pd.Series(dep.compare(table, *PAIRS["IL-1b vs Veh in dCre"])).round(4).to_string())
print("\\nVariants:")
variants(PAIRS["IL-1b vs Veh in dCre"])
print("\\nBy block (means, n):")
print(table.pivot_table(index="block", columns="group", values="y", aggfunc=["mean", "size"]).round(3).to_string())
""","claim:"+T[2])
md("@@R2")
code("""
print("IL-1b vs Veh in Cre neurons, by the paper's test:")
print(pd.Series(dep.compare(table, *PAIRS["IL-1b vs Veh in Cre"])).round(4).to_string())
inside = dep.compare(table, *PAIRS["IL-1b vs Veh in dCre"])
print(f"\\nBeside it, in dCre neurons: difference {inside['difference']:.3f}, uncorrected p = {inside['uncorrected p']:.4f}")
print(f"Interaction of the ANOVA: F = {anova.loc['C(virus, Sum):C(treatment, Sum)', 'F']:.3f}, "
      f"p = {anova.loc['C(virus, Sum):C(treatment, Sum)', 'PR(>F)']:.3f}")
print("Relative change with IL-1b:", {k: f"{100 * (vglut[b].mean() / vglut[a].mean() - 1):.0f}%" for k, (a, b) in PAIRS.items()})
print("\\nVariants:")
variants(PAIRS["IL-1b vs Veh in Cre"])
""","claim:"+T[3])
md("@@R3")
md("""## What the record shows of claims it cannot settle

Five blocked claims have some of their groups in the record. The comparisons that can be made are shown here. They do not
decide the claims, because the groups the criteria need are missing, and with them the ANOVA the paper ran.""")
code("""
for measure, claims in {"REST mRNA, IL-1b 24 h": "Figure 3a, 3c", "REST protein, IL-1b 24 h": "Figure 3b, 3d"}.items():
    g = dep.groups(sheets, measure)
    r = dep.two_group(g["Veh"], g["IL-1b"])
    print(f"{measure} ({claims}): n = {r['n control']} and {r['n treated']}, difference {r['difference']:.3f} "
          f"(95% CI {r['CI low']:.3f} to {r['CI high']:.3f}), Student t p = {r['p, Student t']:.4g}, "
          f"Mann-Whitney exact p = {r['p, Mann-Whitney exact']:.4g}, one-sample t against 1 p = {stats.ttest_1samp(g['IL-1b'], 1).pvalue:.4g}")
print("\\nFigure 6b, REST deletion under vehicle (Cre Veh minus dCre Veh), excitatory synapses only:")
print(pd.Series(dep.compare(table, "dCre Veh", "Cre Veh")).round(4).to_string())
""","blocked-claims-partial")
md("""
With IL-1β for 24 h, REST mRNA and protein are both above control in the two groups that are there. For REST
deletion, the excitatory density is higher, and significantly so only without a correction for multiple comparisons.
""")
other=[i for i in cl if i not in T]
md("""## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| {i} | {O.get(i,'blocked: data missing')} |" for i in cl)+"\n\n@@SUM")
nb=nbf.v4.new_notebook(cells=C,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
import json,os
texts=json.load(open(sys.argv[1])) if len(sys.argv)>1 else {}
for i,c in enumerate(nb.cells):
    c['id']=f"cell-{i:02d}"
    for k,v in texts.items(): c.source=c.source.replace('@@'+k,v)
nbf.write(nb,'entries/buffolo-2021/reproduce_buffolo_2021.ipynb')
print(len(cl),len(other))
PY
python3 $TMPDIR/w/build.py && python3 tools/entry.py lock entries/buffolo-2021 && python3 tools/entry.py run entries/buffolo-2021
cat > $TMPDIR/w/show.py <<'E'
import nbformat,base64,os
n=nbformat.read('executed/buffolo-2021/reproduce_buffolo_2021.ipynb',4);k=0
for c in n.cells:
    if c.cell_type=='code':
        print('=====',c.metadata.get('tags'))
        for o in c.outputs:
            if 'text' in o: print(o.text)
            if 'data' in o and 'image/png' in o.data: k+=1; open(f"{os.environ['TMPDIR']}/w/p{k}.png",'wb').write(base64.b64decode(o.data['image/png']))
E
python3 $TMPDIR/w/show.py
```

```
42 38
wrote buffolo-2021/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-buffolo-2021 in executed/buffolo-2021/.venv/share/jupyter/kernels/registry-buffolo-2021
pass  reproduce_buffolo_2021.ipynb  (15 s)
===== None
Zenodo record 17805854: Buffolo et al, 2021 Cell Death Dis - deposited data.xlsx, MD5 438883e9eef6813bde3f38e845a74575 confirmed

===== ['sanity']
Sheet 'Neurons- surnatante', headings:
    {'A': 'Fig. 1 ', 'B': 'REST Protein 24h', 'D': 'Beta catenin  (nuclear fraction'}
    {'B': 'Unstimulated', 'C': 'Stimulated', 'D': 'Unstimulated', 'E': 'Stimulated'}
Sheet 'N2A -Neuronsi IL1beta ', headings:
    {'A': 'Fig. 2', 'B': 'REST mRNA 24h Neurons', 'D': 'REST Protein 24h Neurons'}
    {'B': 'VEICH', 'C': 'IL1 beta', 'D': 'Unstimulated', 'E': 'Stimulated'}
Sheet 'Vglut synaptic puncta', headings:
    {'A': 'Fig. 4', 'B': 'VGLUT puncta '}
    {'B': 'D-CRE', 'C': 'D-CRE+IL1Beta', 'D': 'CRE', 'E': 'CRE+IL1Beta'}

Values loaded (relative to control, no unit given):
                                 measure      group  n    min    max   mean  median  distinct values  zeros
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/texts.py <<'E'
import json,os
t={}
t['R0']="""**Result: not reproduced.** REST protein is higher with supernatant of activated T cells (1.267 against 1.000, difference
0.267, 95% CI -0.006 to 0.539, 6 values per group), and the difference is not significant by any reading of the paper's
test. Both groups pass the Kolmogorov-Smirnov test, so the Student's t test is the one the Methods' rule picks (p = 0.054);
Mann-Whitney gives 0.11 to 0.13. The paper prints p < 0.05. The direction agrees and the t test misses the threshold by
little: a one-tailed t test (p = 0.027) or one that takes the rows as pairs (p = 0.028) would pass, but the paper states
an unpaired two-tailed test."""
t['R1']="""**Result: reproduced, resting on an assumption.** Nuclear β-catenin is higher in Stim (1.551 against 1.000, difference 0.551,
95% CI 0.258 to 0.844, 26 and 30 values). Both groups pass the Kolmogorov-Smirnov test, and the t test gives p = 0.0004;
Mann-Whitney gives p = 0.0002 to 0.0003. The increase is there in each of the two blocks alone (p = 0.015 and 0.003). The
assumption is that each deposited value is a data point. With one mean per block (2 against 2) the t test gives p = 0.19,
so the significance depends on the unit."""
t['R2']="""**Result: not reproduced, resting on an assumption.** Synapse density is lower with IL-1β in ΔCre neurons (0.518 against 1.203,
difference -0.685, 95% CI -1.638 to 0.267), and the paper's test does not find the difference significant: the uncorrected
p is 0.157 and the Bonferroni p is 0.31, 0.47 or 0.94 by family. No treatment of the values listed above changes
this, nor does Dunn's test (uncorrected p = 0.064). The large spread of the Cre groups enters the ANOVA's
residual variance. A test of the two ΔCre groups alone, uncorrected and not the paper's, gives p = 0.038 (t) and 0.033
(Mann-Whitney). The assumption is that each deposited value is a data point; means per coverslip cannot be computed."""
t['R3']="""**Result: reproduced, resting on an assumption.** In Cre neurons IL-1β gives no significant change (1.547 against 2.047,
difference -0.501, 95% CI -1.174 to 0.173, uncorrected p = 0.143, Bonferroni p 0.29 to 0.86), which is what the
criterion for this claim of absence asks. It is weak support for occlusion: the same test finds no significant change in
ΔCre neurons either (difference -0.685), and the interaction is not significant (p = 0.754). The assumption about the data
point is the same as above."""
t['SUM']="""Of 42 claims, 4 are tested: 2 reproduced and 2 not reproduced. The other 38 are blocked because their data are not in
the record.

**How the analysis differs from the paper's.** The tests are those of the Methods and the legends. The match of columns to
panels was made here from the sheets' headings. Each deposited value is taken as a data point, although the Figure 6 legend
speaks of coverslips and the claims file reads four points per group in Figure 1h. The paper does not give the family of its
Bonferroni comparisons; all three readings were run and agree.

**What was found about the dataset.**

- It holds the values of five measures, behind parts of Figures 1, 3 and 6. The electrophysiology, calcium imaging, N2a cell,
  microglia, inhibitory synapse and supplementary data are missing, and so are the other groups of Figure 3a to 3d.
- No value is tied to an experiment, preparation, coverslip or cell, and there is no description of how values were
  normalised. The nuclear β-catenin values were normalised in two blocks, the VGLUT values in three.
- Four blank cells among the ΔCre vehicle VGLUT values stand where the normalisation implies counts of 1, 0, 0 and 0. Without
  them the control mean is 1.20 in place of 1.
- With the deposited values, the paper's tests do not give the p < 0.05 printed for REST protein in Figure 1e and for the
  IL-1β effect on excitatory synapses in Figure 6b.
- The IL-1β and VGLUT sheets carry figure numbers (2 and 4) that are not the published ones (3 and 6).
- Controls of the IL-1β measures are fixed at one value (6 of 8 for mRNA, 6 of 6 for protein), so their spread is lost.

**About the paper.** The deposited VGLUT values fail the Kolmogorov-Smirnov test in three of four groups, where the Methods call
for Kruskal-Wallis and Dunn's tests; the Figure 6 legend names a two-way ANOVA. Both give the same outcomes here."""
json.dump(t,open(os.environ['TMPDIR']+'/w/t.json','w'))
E
python3 $TMPDIR/w/texts.py; sed -i 's/{k: round(p, 3) for/{k: round(float(p), 3) for/; s/round(dep.normality(s)\["KS p, Lilliefors"\], 4)/round(float(dep.normality(s)["KS p, Lilliefors"]), 4)/; s/: round(stats.ttest_ind(rest\["Stim"\].drop(r), rest\["NS"\]).pvalue, 4)/: round(float(stats.ttest_ind(rest["Stim"].drop(r), rest["NS"]).pvalue), 4)/' $TMPDIR/w/build.py
python3 $TMPDIR/w/build.py $TMPDIR/w/t.json
cat > $TMPDIR/w/rec.py <<'E'
import yaml
exec(open(__import__('os').environ['TMPDIR']+'/w/build.py').read().split("def why")[0])
NB='reproduce_buffolo_2021.ipynb'
UNIT6=("Assumption. Each deposited value is taken as one data point. The Figure 6 legend says 'individual points from independent coverslips' and the record names no coverslip, so the criterion's reading (ii), the mean per coverslip, could not be run. The means of the sheet's three normalisation blocks were run as a variant and give the same outcome.")
FAM="The paper does not give the family of the Bonferroni comparisons. The three readings of the criterion were run and agree."
KW="The deposited values are not normal by the Kolmogorov-Smirnov test in three of four groups, where Methods, Statistical analysis, call for 'Kruskal–Wallis/Dunn’s tests'. The two-way ANOVA of the Figure 6 legend decides, as the criterion says; Dunn's test is a variant and agrees."
MAP="The record does not map its columns to the paper's panels. "
ASK=" Question for the paper's authors. What is one data point of Figure 6b, a dendrite, a cell or a coverslip mean, and which deposited values belong to the same coverslip?"
o={T[0]:dict(outcome='not_reproduced',notes="REST protein is higher in Stim, 1.267 against 1.000 (difference 0.267, 95% CI -0.006 to 0.539, 6 values per group), and not significantly so by any reading. Both groups pass the Kolmogorov-Smirnov test (plain p 0.52 and 0.78, Lilliefors 0.076 and 0.32), so the Student's t test is the Methods' choice, p = 0.054. Mann-Whitney gives p = 0.132 exact and 0.109 or 0.128 by normal approximation. The paper prints p < 0.05. The direction agrees with the paper and the t test misses the threshold by little. Variants that are not the paper's test pass it, a one-tailed t test (p = 0.027) and a t test with the rows as pairs (p = 0.028).",
 deviations=[MAP+"The column 'REST Protein 24h' of the sheet 'Neurons- surnatante' is taken as Figure 1e, right, the only panel of REST protein in neurons treated with supernatant.","The form of the Kolmogorov-Smirnov test is open in the paper. The plain test and the Lilliefors form were run and pick the same test."]),
T[1]:dict(outcome='reproduced',assumed=True,notes="Nuclear beta-catenin is higher in Stim, 1.551 against 1.000 (difference 0.551, 95% CI 0.258 to 0.844, 26 and 30 values). Both groups pass the Kolmogorov-Smirnov test; Student's t test p = 0.0004, Mann-Whitney p = 0.0002 (exact) and 0.0003. The increase holds in each of the two normalisation blocks alone (n = 6 and 3, p = 0.015; n = 20 and 27, p = 0.003). With one mean per block (2 against 2) the t test gives p = 0.19, so the significance depends on the unit. Question for the paper's authors. What is one data point of Figure 1h, which the claims file reads as four per group, and how do the 26 and 30 deposited values make them?",
 deviations=["Assumption. Each deposited value is taken as one data point. The claims file reads four points per group in the figure, and the record gives no experiment that would group its values. The Figure 1 legend says only 'mean ± sem of at least n = 3 independent experiments with individual data points'.",MAP+"The column 'Beta catenin (nuclear fraction' of the sheet 'Neurons- surnatante' is taken as Figure 1h, the only panel of nuclear beta-catenin in neurons treated with supernatant.","The form of the Kolmogorov-Smirnov test is open in the paper. The plain test and the Lilliefors form were run and pick the same test."]),
T[2]:dict(outcome='not_reproduced',assumed=True,notes="Density is lower with IL-1beta in dCre neurons, 0.518 (n = 16) against 1.203 (n = 18), difference -0.685 (95% CI -1.638 to 0.267), and not significantly so. The uncorrected p of the comparison after the two-way ANOVA is 0.157, and the Bonferroni p is 0.94 (all pairs), 0.47 (three comparisons) and 0.31 (two within the factor). The outcome is the same with the four missing control values filled in, on whole-number counts, without the control value of 5.21, on block means, and by Dunn's test (uncorrected p = 0.064). A test of these two groups alone, which is not the paper's, gives an uncorrected p of 0.038 (t) and 0.033 (Mann-Whitney)."+ASK,
 deviations=[UNIT6,FAM,KW,"The values are counts divided by a control mean, block by block, where the paper's figure gives boutons per 30 um. The recovered whole-number counts were run as a variant."]),
T[3]:dict(outcome='reproduced',assumed=True,notes="In Cre neurons IL-1beta gives 1.547 (n = 36) against 2.047 (n = 32), difference -0.501 (95% CI -1.174 to 0.173), uncorrected p = 0.143, Bonferroni p 0.86, 0.43 and 0.29 by family. The criterion for this claim of absence is met. It is weak support for occlusion, because the same test finds no significant change in dCre neurons either (difference -0.685, uncorrected p = 0.157) and the interaction is not significant (F = 0.099, p = 0.754)."+ASK,
 deviations=[UNIT6,FAM,KW])}
GEN="The record's one file has no values for this. The paper's data statement says that data are available from the corresponding author on request, and a search of Zenodo found no other record of this paper."
part={
'fig3a-il1b-selective-rest-mrna':"Only a control and an IL-1beta 24 h group are in the record; TNF-alpha, IFN-gamma, IL-6 and the mix are missing, so neither the selectivity nor the ANOVA can be tested. The two groups differ, 1.277 (n = 5) against 1.000 (n = 8), Student's t test p = 0.0002.",
'fig3b-il1b-selective-rest-protein':"Only a control and an IL-1beta 24 h group are in the record; TNF-alpha, IFN-gamma, IL-6 and the mix are missing, so neither the selectivity nor the ANOVA can be tested. The two groups differ, 1.377 (n = 4) against controls that are all 1 (n = 6), Student's t test p = 0.0035, one-sample t test against 1 p = 0.048.",
'fig3c-il1b-rest-mrna-fast':"The 20 min group that the claim rests on is missing, as are 48 and 72 h. The deposited 24 h group is above control, 1.277 against 1.000, Student's t test p = 0.0002.",
'fig3d-il1b-rest-protein-24h':"The 20 min group is missing, so the claim's contrast of times and the ANOVA cannot be tested. The deposited 24 h group is above control, 1.377 against 1, Student's t test p = 0.0035.",
'fig6bd-rest-ko-synapse-density-up':"The inhibitory (VGAT/Gephyrin) counts are missing, so the claim cannot be settled. For excitatory synapses Cre vehicle is above dCre vehicle, 2.047 against 1.203 (difference 0.844, 95% CI 0.028 to 1.661); the uncorrected p is 0.043 and the Bonferroni p is 0.26, 0.13 or 0.086 by family."}
outs=[]
for i in cl:
    if i in o: outs.append(dict(claim=i,outcome=o[i]['outcome'],notebook=NB,output='claim:'+i,**{k:v for k,v in o[i].items() if k!='outcome'}))
    elif i in part: outs.append(dict(claim=i,outcome='blocked',blocked_by='data_missing',notes=part[i]+" The missing values are not public elsewhere, as far as a search of Zenodo and the paper's data statement show."))
    else: outs.append(dict(claim=i,outcome='blocked',blocked_by='data_missing',notes=GEN))
def f(kind,st,sev=None,out=None,about=None):
    d=dict(kind=kind,statement=st)
    if about:d['about']=about
    if sev:d['severity']=sev
    if out:d.update(notebook=NB,output=out)
    return d
F=[
f('data_missing',"The record is described as the dataset of the paper and holds the values of five measures, behind parts of Figures 1e, 1h, 3a to 3d and 6b. It has no data for the N2a cells, the microglia co-culture, REST4 and nSR100, the REST target genes, Figure 4, the synaptic currents of Figures 4 and 5, inhibitory synapses, calcium imaging or the supplementary figures. For Figure 3a to 3d it has only the control and the IL-1beta 24 h group. 38 of the 42 claims cannot be tested.",'major','finding-missing-data'),
f('metadata_insufficient',"No value is tied to an experiment, preparation, coverslip or cell, and there is no README or note on what one value is or how it was normalised. The nuclear beta-catenin values are whole numbers divided by the control mean in two blocks (6 and 3 values, 20 and 27 values), where the Figure 1 legend gives at least three independent experiments. The unit decides whether that comparison is significant.",'major','finding-no-experiment-ids'),
f('selection_undocumented',"The dCre vehicle column of the VGLUT sheet has blank cells where the normalisation implies further values. The values are counts divided by 23/8, 11 and 19/9 in three blocks, which are the control means of 8, 5 and 9 counts, and only 6, 5 and 7 are there. This is consistent with four counts (1, 0, 0 and 0) used for the normalisation and then left out. Without them the control mean is 1.20 in place of 1, while zeros are kept in the IL-1beta groups. Other columns have blank cells too, whose content cannot be inferred. The record does not mention them.",'major','finding-blank-controls','data'),
f('other',"The deposited VGLUT values do not give the p < 0.05 of Figure 6b for IL-1beta against vehicle in dCre neurons by the test of the legend. The uncorrected p after the two-way ANOVA is 0.157, and 0.31 to 0.94 with Bonferroni's correction.",'major','claim:'+T[2],'data'),
f('other',"The deposited REST protein values of neurons treated with T cell supernatant give p = 0.054 by the Student's t test and 0.11 to 0.13 by Mann-Whitney, where Figure 1e prints p < 0.05.",'minor','claim:'+T[0],'data'),
f('metadata_error',"The IL-1beta and VGLUT sheets are labelled Fig. 2 and Fig. 4, and in the published paper these data are in Figures 3 and 6. The sheet named 'N2A -Neuronsi IL1beta' holds only data headed as neurons.",'minor','finding-figure-labels'),
f('metadata_insufficient',"Six of the eight REST mRNA controls of the IL-1beta sheet are the same number and all six REST protein controls are 1, as when each experiment's control is set to 1. The record does not say so. The spread of the controls is lost, and tests against them understate the variance.",'minor','finding-fixed-controls'),
f('methods_unavailable',"The paper does not say what one data point of Figures 1h and 6b is. The Figure 6 legend speaks of points from independent coverslips, and the Methods of boutons counted on 30 um stretches of neurites in 10 fields per sample. The record holds 26 and 30 values for Figure 1h, where the claims file reads four points per group, and 16 to 36 per group for Figure 6b. Is each deposited value a cell, a dendrite or a field, and which values belong to one coverslip or preparation? Were values left out of the dCre vehicle group of Figure 6b? This attempt took each value as a data point."),
f('paper_inconsistency',"Methods, Statistical analysis, call for Kruskal-Wallis and Dunn's tests when data are not normal by the Kolmogorov-Smirnov test, and the Figure 6 legend names a two-way ANOVA with Bonferroni's tests. The deposited values of Figure 6b fail that test in three of four groups (Lilliefors p = 0.001). The outcomes here are the same by both."),
]
r=dict(schema_version=3,id='buffolo-2021-01',datasets=[dict(archive='zenodo',id='17805854',version='17805854',doi='10.5281/zenodo.17805854',relation='primary')],paper='doi:10.1038/s41419-021-03465-6',date='2026-12-27',entry='buffolo-2021',
provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52055076941')),outcomes=outs,findings=F)
yaml.safe_dump(r,open('attempts/buffolo-2021-01.yaml','w'),sort_keys=False,allow_unicode=True,width=100)
open('entries/buffolo-2021/README.md','w').write(f"""# Buffolo et al. (2021) from Zenodo record 17805854

Tests the findings of [Buffolo, Petrosino, Albini et al. (2021)](https://doi.org/10.1038/s41419-021-03465-6)
that can be tested on [ZENODO:17805854](https://zenodo.org/records/17805854), one Excel workbook with the
values behind parts of Figures 1, 3 and 6 for cultured mouse cortical neurons.

| Claim | Outcome |
|---|---|
| T cell supernatant raises REST protein in neurons (Figure 1e) | Not reproduced |
| T cell supernatant raises nuclear β-catenin in neurons (Figure 1h) | Reproduced, on an assumption |
| IL-1β lowers excitatory synapse density in ΔCre neurons (Figure 6b) | Not reproduced, on an assumption |
| IL-1β no longer lowers it in REST-knockout neurons (Figure 6b) | Reproduced, on an assumption |
| The other 38 claims | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

REST protein is higher with supernatant, as in the paper, with p = 0.054 by the paper's test. Excitatory
synapse density is lower with IL-1β in ΔCre neurons, as in the paper, and not significantly so by the
paper's test (uncorrected p = 0.157). The assumption is that each deposited value is one data point; the
record does not say what a value is.

Checks made: the file's MD5; the groups, counts and ranges of every measure; that values are relative to
control (the control means are 1, except for VGLUT); that every nonzero VGLUT and β-catenin value is a whole
number divided by the control mean of one block. The attempt record is
[`attempts/buffolo-2021-01.yaml`](../../attempts/buffolo-2021-01.yaml).

- `reproduce_buffolo_2021.ipynb`: the analysis. It takes less than a minute.
- `deposited.py`: loads the workbook by measure and group, and holds the tests.
""")
E
python3 $TMPDIR/w/rec.py; grep -c "outcome: blocked" attempts/buffolo-2021-01.yaml
python3 tools/entry.py all entries/buffolo-2021 && python3 tools/entry.py handover entries/buffolo-2021; python3 $TMPDIR/w/show.py | grep -A3 -E "Normality|leaving"
grep -nE "—|\brather\b" entries/buffolo-2021/* attempts/buffolo-2021-01.yaml | grep -v lock | head; git status --short | grep buff; date -u
```

```
42 38
38
Installed kernelspec registry-buffolo-2021 in executed/buffolo-2021/.venv/share/jupyter/kernels/registry-buffolo-2021
0 error(s)
pass  reproduce_buffolo_2021.ipynb  (14 s)
wrote executed/buffolo-2021/handover
Normality: {'NS': {'KS p, plain': 0.522, 'KS p, Lilliefors': 0.076}, 'Stim': {'KS p, plain': 0.777, 'KS p, Lilliefors': 0.316}}
n control                             6.0000
n treated                             6.0000
mean control                          1.0000
--
  Student t p leaving out one Stim value: {0.999: 0.0271, 1.474: 0.1103, 1.452: 0.1083, 1.539: 0.1133, 0.865: 0.0078, 1.271: 0.0808}

===== ['claim:fig1h-neuron-nuclear-bcatenin-up']
Normality: {'NS': {'KS p, plain': 0.603, 'KS p, Lilliefors': 0.186}, 'Stim': {'KS p, plain': 0.632, 'KS p, Lilliefors': 0.21}}

n control                             26.000000
n treated                             30.000000
--
Normality, Lilliefors p: {'dCre Veh': 0.001, 'dCre IL-1b': 0.1604, 'Cre Veh': 0.001, 'Cre IL-1b': 0.001}
[... 7 more lines not kept]
```

**Agent**

The entry passes its checks and a clean run. Last, I'm looking at the three plots and the handover package.

**Agent calls Bash**

```bash
cd $TMPDIR/w && uv run --no-project --with pillow python -c "
from PIL import Image
a=[Image.open(f'p{i}.png').convert('RGB') for i in (1,2,3)]
o=Image.new('RGB',(sum(i.width for i in a),max(i.height for i in a)),'white');x=0
for i in a:o.paste(i,(x,0));x+=i.width
o.save('all.png')"; cd - >/dev/null; rm -rf entries/buffolo-2021/__pycache__; ls executed/buffolo-2021/handover; grep -c "Result:" executed/buffolo-2021/handover/*.ipynb; echo $TMPDIR; git status --short claims questions
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/all.png"
}
```

```
Installed 1 package in 3ms
buffolo-2021.yaml
deposited.py
reproduce_buffolo_2021.ipynb
0
/tmp/claude-1001
```

Result: no output.

**Agent**

I tested 4 of the 42 claims: 2 are reproduced and 2 are not. The other 38 are blocked because the Zenodo record does not hold their data. The entry passes `tools/entry.py all`, and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| `fig1e-neuron-rest-protein-up` | not reproduced | 1.267 vs 1.000, n = 6 and 6; t test p = 0.054, Mann-Whitney 0.11 to 0.13 (paper prints p < 0.05) |
| `fig1h-neuron-nuclear-bcatenin-up` | reproduced, on an assumption | 1.551 vs 1.000, n = 30 and 26; t test p = 0.0004 |
| `fig6b-control-excitatory-density-down` | not reproduced, on an assumption | 0.518 vs 1.203; uncorrected p = 0.157, Bonferroni 0.31 to 0.94 |
| `fig6b-rest-ko-occludes-excitatory-density` | reproduced, on an assumption | uncorrected p = 0.143, Bonferroni 0.29 to 0.86; interaction p = 0.75, so weak support for occlusion |
| `fig3a`, `fig3b`, `fig3c`, `fig3d`, `fig6bd` | blocked, `data_missing` | some of their groups are deposited; those comparisons are shown but decide nothing |
| the other 33 | blocked, `data_missing` | no data in the record |

Both claims that were not reproduced go in the paper's direction.

## 2. Dataset, assumptions and questions

**Dataset**
- **Contents:** the record is one 15 kB workbook with five measures, behind parts of Figures 1e, 1h, 3a to 3d and 6b. It has only one version, which I pinned.
- **Missing identifiers:** no value is tied to an experiment, preparation, coverslip or cell, and nothing says how values were normalised.
- **Blank control cells:** four cells are blank in the ΔCre vehicle column of the VGLUT sheet. The normalisation implies counts of 1, 0, 0 and 0 there. Without them the control mean is 1.20 instead of 1. Filling them in does not change either Figure 6b outcome.
- **Figure labels:** two sheets carry figure numbers that differ from the published ones.
- **Fixed controls:** most IL-1β controls are set to one fixed value, so their spread is lost.
- **About the paper:** the Figure 6b values are not normal in three of four groups, where the Methods call for Kruskal-Wallis and Dunn's tests. The legend names a two-way ANOVA. Both give the same outcomes.

**Assumption:** each deposited value is one data point. For Figure 1h this matters: with one mean per normalisation block (2 vs 2), p = 0.19.

**Questions for the paper's authors:**
- What is one data point in Figures 1h and 6b, and which values share a coverslip or preparation?
- Were values left out of the ΔCre vehicle group?

I asked a reader no questions.

## 3. Points on the protocol

1. **Unit differs from the figure.** The claims file takes the plotted point as the unit, but the record has 26 and 30 values where it reads four points per group. I used each value and marked the outcome as assumed.
2. **Partly present data.** The protocol does not say what to do when only some groups of a claim are deposited. I blocked those claims and showed the possible comparisons in a separate section.
3. **Absence claims that depend on a failed claim.** The occlusion claim counts as reproduced even though the effect it should abolish was not found. I followed the criterion and said so in the notes.
4. **Deposited values that miss the printed p-value.** No finding kind fits this. I used `other`, about the data.
5. **Mapping columns to panels.** The protocol does not say how to record a mapping inferred from sheet headings. I recorded it as a deviation for Figures 1e and 1h; for Figure 6b it is only in the notebook's data check.
6. **No figures under `paper/`.** It holds only text and the supplement. The publisher's image server returned 503, so I relied on the claims file's description of the figures.
7. **`docs/design.md` is out of date.** It describes DANDI only and lists fewer blocking reasons than the protocol.

## 4. Runtime and failures

The notebook runs in about 14 seconds from a clean environment, and the whole session took about 10 minutes. Apart from the figure download, the only failure was an error in an exploratory script, which I fixed. A harmless SciPy precision warning remains in the output for the REST protein controls that are all 1.

The files are in `entries/buffolo-2021/` and `attempts/buffolo-2021-01.yaml`.

## End of run

25 turns, 7 minutes, $2.60 at API prices, result: success.
