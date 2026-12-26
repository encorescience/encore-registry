# fontenele-2024 · author · run 51915039325

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper claims entries attempts tools; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/fontenele-2024.yaml; cat docs/archives/figshare.md README.md
```

```
<persisted-output>
Output too large (80.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/509436a9-f03c-43ca-83e6-cb0949577671/tool-results/bknsqbsn1.txt

Preview (first 2KB):
Sat Dec 26 07:39:08 UTC 2026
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

```
<persisted-output>
Output too large (71.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/509436a9-f03c-43ca-83e6-cb0949577671/tool-results/bcj9yk8t6.txt

Preview (first 2KB):
# Claims for Fontenele, Sooter, Norman, Gautam & Shew (2024), Science Advances, eadj9303, on
# Figshare 25451788.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read. paper/10.1126-sciadv.adj9303.txt, the version of record from PubMed Central
# (PMC11051676), with main text, legends and Materials and Methods. That file names the supplement
# but does not hold it. The supplement (sciadv.adj9303_sm.pdf, 22 pages, md5
# a9918d40131da1dea2396a4248d808bb, Supplementary Text, Figs. S1 to S7, Table S1) and Figures 1 to 4
# were fetched in this run from the PubMed Central open access bucket
# (https://pmc-oa-opendata.s3.amazonaws.com/PMC11051676.1/) and read. They are not under paper/, so
# every quote below is from the main text, and what comes only from the supplement is marked so.
#
# Code. The paper links two deposits. (1) Figshare 24530434 version 1, one file, mhpSim.m (md5
# d06a51eb06b7ef7c26e953974cac5d10), read. It simulates the Hawkes process and returns spike times
# and unit numbers; it holds no avalanche analysis. Its local-connectivity option calls getLocCon,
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
 "file_path": "claims/fontenele-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Fontenele, Sooter, Norman, Gautam & Shew (2024), Science Advances, eadj9303, on
2	# Figshare 25451788.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read. paper/10.1126-sciadv.adj9303.txt, the version of record from PubMed Central
7	# (PMC11051676), with main text, legends and Materials and Methods. That file names the supplement
8	# but does not hold it. The supplement (sciadv.adj9303_sm.pdf, 22 pages, md5
9	# a9918d40131da1dea2396a4248d808bb, Supplementary Text, Figs. S1 to S7, Table S1) and Figures 1 to 4
10	# were fetched in this run from the PubMed Central open access bucket
11	# (https://pmc-oa-opendata.s3.amazonaws.com/PMC11051676.1/) and read. They are not under paper/, so
12	# every quote below is from the main text, and what comes only from the supplement is marked so.
13	#
14	# Code. The paper links two deposits. (1) Figshare 24530434 version 1, one file, mhpSim.m (md5
15	# d06a51eb06b7ef7c26e953974cac5d10), read. It simulates the Hawkes process and returns spike times
16	# and unit numbers; it holds no avalanche analysis. Its local-connectivity option calls getLocCon,
17	# which is not in the deposit. (2) The analysis code, which the paper says is on Figshare 25451788
18	# with the spike data. It was NOT read, because a reader may not open the dataset's files. The
19	# author should read it first. Where it settles a detail named as open below, it is the paper's
20	# code and decides the reading (docs/protocol.md, Reader, steps 2 and 3).
[... 778 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/archives/figshare.md"
}
```

```
1	# Figshare
2	
3	- **Datasets.** A Figshare item of type dataset, named by its article id:
4	  `https://figshare.com/articles/dataset/<title>/24949470` is
5	  `FIGSHARE:24949470`, in folders `figshare-24949470`. Institutional and
6	  publisher portals (`springernature.figshare.com`, `<university>.figshare.com`)
7	  are views of the same repository, with the same ids and API. Most Figshare
8	  items are figures and journals' supplementary tables (PLOS's `S1 Data`, one
9	  table per item), so the registry's list, `targets/figshare.json`, is built
10	  from chosen ids by `tools/build_figshare_targets.py`, which reads each
11	  item's metadata, version and file list from the public API v2; for now it
12	  holds three Scientific Data deposits outside neuroscience and ecology, to
13	  test the pipeline on a general-purpose repository. An item names its paper
14	  only sometimes (a related material marked `IsSupplementTo`, or its
15	  `resource_doi`); otherwise the paper's DOI is given to the builder
16	  (`<id>=<paper DOI>`), from the paper's data statement.
17	- **Versions.** Each version has its own DOI,
18	  `10.6084/m9.figshare.<id>.v<n>`; the DOI without `.v<n>` resolves to the
19	  latest. The version number is `published_version` in the target list and
20	  pins it, with its DOI under `doi`. Record the number under
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls paper papers | head -50; ls papers/datasets | grep -i fonten; cat papers/datasets/fontenele-2024.yaml; ls papers/author-notes questions summaries 2>/dev/null| grep -i fonten; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; ls -la entries/fouke-2025; cat attempts/fouke-2025-01.yaml; ls entries | grep fonten; nproc; free -g; which python uv; python -V
```

```
<persisted-output>
Output too large (39.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/509436a9-f03c-43ca-83e6-cb0949577671/tool-results/bh7xpta5e.txt

Preview (first 2KB):
Sat Dec 26 07:39:14 UTC 2026
paper:
10.1126-sciadv.adj9303.txt

papers:
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
fontenele-2024.yaml
# The datasets this paper is tested on (docs/paper-first.md).
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.figshare.com/v2/articles/25451788/versions; echo; curl -s https://api.figshare.com/v2/articles/25451788/versions/1 | python3 -c "
import json,sys
d=json.load(sys.stdin)
for k,v in d.items():
    if k!='files': print(k,':',str(v)[:1500])
for f in d['files']: print(f['id'],f['name'],f['size'],f['computed_md5'])"; cat docs/design.md | head -150; cat README.md | head -80
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/509436a9-f03c-43ca-83e6-cb0949577671/tool-results/bnsm1a84t.txt",
 "allow_large": true
}
```

```
1	DOI: 10.1126/sciadv.adj9303
2	Version: version of record
3	Source: PubMed Central (NCBI E-utilities) JATS XML (PMC11051676)
4	Stored: 2026-12-20
5	Extracted: JATS XML flattened
6	------------------------------------------------------------------------
7	Low-dimensional criticality embedded in high-dimensional awake brain dynamics
8	
9	Whether cortical neurons operate in a strongly or weakly correlated dynamical regime determines fundamental information processing capabilities and has fueled decades of debate. We offer a resolution of this debate; we show that two important dynamical regimes, typically considered incompatible, can coexist in the same local cortical circuit by separating them into two different subspaces. In awake mouse motor cortex, we find a low-dimensional subspace with large fluctuations consistent with criticality—a dynamical regime with moderate correlations and multi-scale information capacity and transmission. Orthogonal to this critical subspace, we find a high-dimensional subspace containing a desynchronized dynamical regime, which may optimize input discrimination. The critical subspace is apparent only at long timescales, which explains discrepancies among some previous studies. Using a computational model, we show that the emergence of a low-dimensional critical subspace at large timescales agrees with established theory of critical dynamics. Our results suggest that the cortex leverages its high dimensionality to multiplex dynamical regimes across different subspaces.
10	
11	## INTRODUCTION
12	
13	The ongoing dynamics of neuronal populations in the cerebral cortex are high-dimensional and the nature of the dynamics differs across dimensions. Some dimensions contain large amplitude fluctuations, while other dimensions tend to have smaller fluctuations. Accumulating evidence shows that a relatively small fraction of the total possible dimensionality—i.e., a low-dimensional subspace—contains much of the large amplitude collective fluctuat
[... 162 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sL https://ndownloader.figshare.com/files/45190558; echo; which uv; python3 -V; python3 -c "import numpy,scipy,pandas,fsspec" ; for f in 45190042 45190027 45190072 45190078; do echo; curl -sL -r 0-300 https://ndownloader.figshare.com/files/$f; done; curl -sI https://pmc-oa-opendata.s3.amazonaws.com/PMC11051676.1/sciadv.adj9303_sm.pdf | head -5; curl -sL https://ndownloader.figshare.com/files/$(curl -s https://api.figshare.com/v2/articles/24530434/versions/1 | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['files'][0]['id'])")
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/requirements.txt | head -30; head -c 6000 entries/fouke-2025/*.ipynb; sed -n 1,400p attempts/fouke-2025-01.yaml; ls entries/fouke-2025 schemas; free -g; nproc
```

Result: the fetched text is not kept.

```
<persisted-output>
Output too large (30.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/509436a9-f03c-43ca-83e6-cb0949577671/tool-results/bzdjjgz4j.txt

Preview (first 2KB):
cat: entries/fouke-2025/requirements.txt: No such file or directory
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "55a2264c",
   "metadata": {},
   "source": [
    "# Reproducing Fouke et al. (2025) from dandiset 001453\n",
    "\n",
    "**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent\n",
    "visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.\n",
    "[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the\n",
    "full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record\n",
    "is not open access.\n",
    "\n",
[... 18 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/509436a9-f03c-43ca-83e6-cb0949577671/tool-results/bzdjjgz4j.txt",
 "allow_large": true
}
```

```
1	cat: entries/fouke-2025/requirements.txt: No such file or directory
2	{
3	 "cells": [
4	  {
5	   "cell_type": "markdown",
6	   "id": "55a2264c",
7	   "metadata": {},
8	   "source": [
9	    "# Reproducing Fouke et al. (2025) from dandiset 001453\n",
10	    "\n",
11	    "**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent\n",
12	    "visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.\n",
13	    "[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the\n",
14	    "full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record\n",
15	    "is not open access.\n",
16	    "\n",
17	    "**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version\n",
18	    "0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository\n",
19	    "that holds code only). This is the only published version. The draft holds the same 37 files\n",
20	    "(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a\n",
[... 526 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries/fouke-2025 schemas; cat schemas/attempt*.json | head -c 14000; free -g; nproc; cat questions/*.yaml 2>/dev/null | head -20; sed -n 1,80p tools/entry.py; mkdir -p $TMPDIR; echo $TMPDIR; cat .gitignore
```

```
entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt

schemas:
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "One attempt at reproducing the claims of a target",
  "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.",
  "type": "object",
  "additionalProperties": false,
[... 610 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cd $TMPDIR/w && uv venv -q v && uv pip install -q --python v/bin/python numpy scipy pandas fsspec aiohttp requests matplotlib numba scikit-learn pyyaml jupytext nbformat pypdf ipykernel && v/bin/python -V && uv pip list --python v/bin/python 2>/dev/null | grep -iE "numba|numpy|scipy|pandas" && curl -s https://pmc-oa-opendata.s3.amazonaws.com/PMC11051676.1/sciadv.adj9303_sm.pdf | v/bin/python -I -c "
import sys,io,pypdf
r=pypdf.PdfReader(io.BytesIO(sys.stdin.buffer.read()))
for i,p in enumerate(r.pages): print('=====',i+1); print(p.extract_text())"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 25,2000p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/509436a9-f03c-43ca-83e6-cb0949577671/tool-results/beke4dgi1.txt | cut -c1-600 | head -470
```

```
<persisted-output>
Output too large (32.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/509436a9-f03c-43ca-83e6-cb0949577671/tool-results/b3jf5b8dn.txt

Preview (first 2KB):
In the main text, we presented power-law distributed avalanches after sufficient temporal coarse-
graining and claimed that avalanche distributions without coarse-graining were not power laws.  
In Fig S5 we directly support this claim, quantitatively showing that when ΔT is too small, the 
avalanche distributions are better fit by an exponential distribution than a power-law.   We 
compared the quality of the maximum likelihood exponential fit (𝑃𝑃𝑝𝑝𝑒𝑒𝑝𝑝(S) ∝ e−S/a, fitting 
parameter a) to that of the maximum likelihood power-law fit ( (S) ∝ S−τ, fitting parameter 
τ) using the Akaike information criterion (AIC) (49).   
𝐴𝐴𝐼𝐼𝐶𝐶 ≔ 2𝑘𝑘 − 𝑙𝑙̂ + 2𝑘𝑘2 + 2𝑘𝑘 𝑁𝑁 − 𝑘𝑘 − 1
where k = 1 is the number of fitting parameters, N is the number of samples, and 𝑙𝑙̂ is the log-
likelihood at its maximum. Unlike in the power-law fitting algorithm used in the main text, here 
we included all observed avalanches in the fit, without imposing an upper or lower cutoff. Smaller 
AIC means a better fit, so Δ ≔ 𝐴𝐴𝐼𝐼𝐶𝐶𝑝𝑝𝑝𝑝 − 𝐴𝐴𝐼𝐼𝐶𝐶𝑝𝑝𝑒𝑒𝑝𝑝 is greater than zero when the exponential fit is 
better than the power-law fit, and less than zero when the reverse is true.  As shown in Fig S5, the 
exponential was a better fit for all experiments except 1 when ΔT=〈𝐼𝐼𝑆𝑆𝐼𝐼〉 and the power-law was a 
better fit for all experiments when ΔT=30〈𝐼𝐼𝑆𝑆𝐼𝐼〉. 
We also performed fits to log-normal distributions and used Δ ≔ 𝐴𝐴𝐼𝐼𝐶𝐶𝑝𝑝𝑝𝑝 − 𝐴𝐴𝐼𝐼𝐶𝐶𝑝𝑝𝑙𝑙𝑙𝑙𝑙𝑙 to quantify 
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/survey.py <<'E'
import json,urllib.request,io,fsspec,pandas as pd,numpy as np
d=json.load(urllib.request.urlopen("https://api.figshare.com/v2/articles/25451788/versions/1"))
F={f['name']:f['id'] for f in d['files']}
def rd(n):
    with fsspec.open(f"https://ndownloader.figshare.com/files/{F[n]}",block_size=2**22) as f: return pd.read_csv(io.BytesIO(f.read()))
tot=[]
for r in range(11):
    s=rd(f"SPK_Rec_{r}.csv"); w=rd(f"WS_Rec_{r}.csv")
    ids=s.id.unique(); ts=s.ts.values
    n=s.id.value_counts()
    dup=s.duplicated().sum()
    print(r,list(s.columns),"n",len(s),"units",len(ids),"idrange",ids.min(),ids.max(),"nonint",(ids%1!=0).sum(),"nan",s.isna().sum().sum(),"t",ts.min(),ts.max()/60,"sorted",(np.diff(ts)>=0).all(),"rate",n.mean()/ts.max(),"min/max rate",n.min()/ts.max(),n.max()/ts.max(),"dup",dup, "on30k",np.abs(ts*30000-np.round(ts*30000)).max())
    dt=np.diff(w.time.values)
    print("   ws",list(w.columns),len(w),w.time.min(),w.time.max()/60,"dt",dt.min(),np.median(dt),dt.max(),"ws",np.nanpercentile(w.ws,[0,1,50,99,100]),"nan",w.isna().sum().sum(),"run",(w.ws>.15*w.ws.max()).mean(),(w.ws<0).mean())
E
time $TMPDIR/w/v/bin/python -I $TMPDIR/w/survey.py
```

```
0 ['id', 'ts'] n 506287 units 95 idrange 56.0 293.0 nonint 0 nan 0 t 0.0125 40.34631666666667 sorted True rate 2.2014966430662457 min/max rate 0.04213519697584951 9.167296973412277 dup 39 on30k 7.450580596923828e-09
   ws ['time', 'ws'] 19216 0.0625 40.032291666666666 dt 0.125 0.125 0.125 ws [0.07929351 0.10391742 1.90955087 3.82201424 5.76807619] nan 0 run 0.6359283930058285 0.0
1 ['id', 'ts'] n 356802 units 99 idrange 7.0 307.0 nonint 0 nan 0 t 0.0085 25.072685555555555 sorted True rate 2.3957416382293797 min/max rate 0.06780286843358578 9.758959916406598 dup 0 on30k 3.725290298461914e-09
   ws ['time', 'ws'] 11884 0.0625 24.757291666666667 dt 0.125 0.125 0.125 ws [0.05941209 0.09273134 1.9032545  3.99860096 5.73072874] nan 0 run 0.7863513968360821 0.0
2 ['id', 'ts'] n 1159336 units 189 idrange 14.0 349.0 nonint 0 nan 0 t 0.0086 57.416552777777774 sorted True rate 1.7805704143059724 min/max rate 0.0296081864506843 9.416274120330863 dup 60 on30k 7.450580596923828e-09
   ws ['time', 'ws'] 27409 0.0625 57.10104166666667 dt 0.125 0.125 0.125 ws [0.08274774 0.12794117 1.90273686 3.53753552 6.39164522] nan 0 run 0.8974059615454778 0.0
3 ['id', 'ts'] n 378041 units 93 idrange 6.0 148.0 nonint 0 nan 0 t 0.025 47.31845666666666 sorted True rate 1.43177288370539 min/max rate 0.03557456121596527 7.48932569440663 dup 38 on30k 7.450580596923828e-09
   ws ['time', 'ws'] 22562 0.0625 47.003125 dt 0.125 0.125 0.125 ws [0.09774343 0.17650063 2.28868621 3.57156231 5.26766568] nan 0 run 0.966846910734864 0.0
4 ['id', 'ts'] n 636966 units 165 idrange 4.0 289.0 nonint 0 nan 0 t 0.012466666666666666 35.08097277777778 sorted True rate 1.834042642077374 min/max rate 0.04845931755566578 9.983094507815736 dup 1 on30k 7.450580596923828e-09
   ws ['time', 'ws'] 16688 0.0625 34.765625 dt 0.125 0.125 0.125 ws [0.07854402 0.12982551 2.46079537 4.22924772 5.54208485] nan 0 run 0.9536792905081496 0.0
5 ['id', 'ts'] n 465676 units 127 idrange 15.0 369.0 nonint 0 nan 0 t 0.04906666666666667 47.4029
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/509436a9-f03c-43ca-83e6-cb0949577671/tool-results/b3jf5b8dn.txt",
 "limit": 420
}
```

```
1	In the main text, we presented power-law distributed avalanches after sufficient temporal coarse-
2	graining and claimed that avalanche distributions without coarse-graining were not power laws.  
3	In Fig S5 we directly support this claim, quantitatively showing that when ΔT is too small, the 
4	avalanche distributions are better fit by an exponential distribution than a power-law.   We 
5	compared the quality of the maximum likelihood exponential fit (𝑃𝑃𝑝𝑝𝑒𝑒𝑝𝑝(S) ∝ e−S/a, fitting 
6	parameter a) to that of the maximum likelihood power-law fit ( (S) ∝ S−τ, fitting parameter 
7	τ) using the Akaike information criterion (AIC) (49).   
8	𝐴𝐴𝐼𝐼𝐶𝐶 ≔ 2𝑘𝑘 − 𝑙𝑙̂ + 2𝑘𝑘2 + 2𝑘𝑘 𝑁𝑁 − 𝑘𝑘 − 1
9	where k = 1 is the number of fitting parameters, N is the number of samples, and 𝑙𝑙̂ is the log-
10	likelihood at its maximum. Unlike in the power-law fitting algorithm used in the main text, here 
11	we included all observed avalanches in the fit, without imposing an upper or lower cutoff. Smaller 
12	AIC means a better fit, so Δ ≔ 𝐴𝐴𝐼𝐼𝐶𝐶𝑝𝑝𝑝𝑝 − 𝐴𝐴𝐼𝐼𝐶𝐶𝑝𝑝𝑒𝑒𝑝𝑝 is greater than zero when the exponential fit is 
13	better than the power-law fit, and less than zero when the reverse is true.  As shown in Fig S5, the 
14	exponential was a better fit for all experiments except 1 when ΔT=〈𝐼𝐼𝑆𝑆𝐼𝐼〉 and the power-law was a 
15	better fit for all experiments when ΔT=30〈𝐼𝐼𝑆𝑆𝐼𝐼〉. 
16	We also performed fits to log-normal distributions and used Δ ≔ 𝐴𝐴𝐼𝐼𝐶𝐶𝑝𝑝𝑝𝑝 − 𝐴𝐴𝐼𝐼𝐶𝐶𝑝𝑝𝑙𝑙𝑙𝑙𝑙𝑙 to quantify 
17	which was a better fit log-normal or power-law.  With insufficient temporal coarse-graining 
18	(ΔT=〈𝐼𝐼𝑆𝑆𝐼𝐼〉), not surprisingly, the log-normal distribution was always a better fit than a power-law. 
19	With coarse-graining (ΔT=30〈𝐼𝐼𝑆𝑆𝐼𝐼〉), the avalanche distributions were better fit by log-normal 
20	distributions than power-laws.  However, we emphasize that we must be careful with our 
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n "measured\|seed_sensitive\|assumed\|expected" tools/entry.py | head -30; grep -n "figshare\|names the dataset\|identifier" tools/entry.py | head; ls docs/agents tools/archives; ls entries | grep -v dandi | xargs -I{} grep -l "figshare:" entries/{}/entry.yaml | head -3; python3 - <<'E'
import json;s=json.load(open('schemas/attempt.schema.json'))['properties'];print(json.dumps({k:s[k] for k in ('inputs','findings')},indent=0)[:6000])
print(json.dumps(json.load(open('schemas/entry.schema.json'))['properties'])[:4000])
E
```

```
Sat Dec 26 07:41:37 UTC 2026
20:- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
89:    """The identifier of the one dataset a claims file or attempt record is about, in its archive: None for a
98:    """The identifiers of every dataset an attempt record used."""
310:            if not attempt.get("inputs") or not kinds & {"metadata_insufficient", "identifier_missing"}:
313:                                    "(metadata_insufficient or identifier_missing)")
330:        # names the datasets it is about (docs/protocol.md, the attempt record).
docs/agents:
answer.md
author-again.md
author-answers.md
author-revise-3.md
author-revise.md
author.md
claims-check.md
claims.md
paper-match.md
reconcile.md
recorder.md
verifier-1.md
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/fontenele-2024; cat > entries/fontenele-2024/crit.py <<'E'
"""Loading and measures for Fontenele et al. (2024) on Figshare 25451788 version 1.

Where each choice comes from is said beside it. "Methods" is the Materials and Methods of
doi:10.1126/sciadv.adj9303; letters in brackets are the common methods listed at the top of
claims/fontenele-2024.yaml. The paper says its analysis code is on Figshare 25451788; it is not
there, so nothing here comes from that code.
"""

import hashlib
import io
import json
import urllib.request
import zlib

import fsspec
import numpy as np
import pandas as pd
from numba import njit
from scipy import signal, sparse

ARTICLE = 25451788
VERSION = 1
DATASET = f"figshare:{ARTICLE}/{VERSION}"
API = f"https://api.figshare.com/v2/articles/{ARTICLE}/versions/{VERSION}"

DT = 0.05          # s, "The analyses in all panels were done with dT = 50 ms and an 8% threshold" (Figure 1 legend)
THETA = 8.0        # percentile of the population sum (same legend; "some percentile of X", Methods)
CUTOFF = 1.5       # decades, the critical dimension's cut-off (Figure 1J legend)

# Bins of Figure 2 in ms: the standard grid of [H], the paper does not list its own.
DT_MS = [1, 2, 3, 5, 7, 10, 15, 20, 30, 50, 100, 200, 500]
# Bins of Figure 3G in mean interspike intervals: log-spaced over its axis, 0.5 to 100; a standard grid.
MULT = [0.5, 1, 2, 3, 5, 7, 10, 15, 20, 30, 50, 70, 100]


def seeds(claim):
    """The claim's seed and the four more the protocol asks for (docs/protocol.md, Author, step 3)."""
    s = zlib.crc32(f"fontenele-2024/{claim}".encode())
    return [s, s + 1000, s + 2000, s + 3000, s + 4000]


# ---------------------------------------------------------------- loading

def list_files():
    """File name -> (id, size, md5) from the archive's record of the pinned version."""
    with urllib.request.urlopen(API) as r:
        record = json.load(r)
    return {f["name"]: (f["id"], f["size"], f["computed_md5"]) for f in record["files"]}


def read_bytes(files, name):
    """One file, streamed into memory and checked against the archive's MD5."""
    fid, size, md5 = files[name]
    with fsspec.open(f"https://ndownloader.figshare.com/files/{fid}", block_size=2**22) as f:
        data = f.read()
    if len(data) != size or hashlib.md5(data).hexdigest() != md5:
        raise OSError(f"{name}: does not match the archive's size and MD5")
    return data


def load_recording(files, r):
    spk = pd.read_csv(io.BytesIO(read_bytes(files, f"SPK_Rec_{r}.csv")))
    ws = pd.read_csv(io.BytesIO(read_bytes(files, f"WS_Rec_{r}.csv")))
    ids, unit = np.unique(spk["id"].to_numpy(), return_inverse=True)
    return dict(rec=r, ids=ids, unit=unit.astype(np.int32), ts=spk["ts"].to_numpy(),
                T=float(spk["ts"].iloc[-1]), wt=ws["time"].to_numpy(), ws=ws["ws"].to_numpy())


def load_all():
    files = list_files()
    n = sum(name.startswith("SPK") for name in files)
    return [load_recording(files, r) for r in range(n)]


def mean_isi(rec):
    """<ISI>: mean interval between the pooled spikes of all units [G]."""
    return float(np.mean(np.diff(rec["ts"])))


# ---------------------------------------------------------------- counts and PCA

class Counts:
    """Spike counts of one recording at one bin, with PCA [A, B].

    The population sum of a reconstruction Z V V' is Z w with w = V V' 1, so it is summed spike by
    spike and the bins by units matrix is never made dense. PCA is the eigendecomposition of the
    covariance matrix of Z (Methods, PCA), which is what sklearn's decomposition.PCA returns.
    `start` and `stop` select a part of the recording (s).
    """

    def __init__(self, rec, dt, start=0.0, stop=None, units=None):
        stop = rec["T"] if stop is None else stop
        self.dt, self.M = dt, int(np.floor((stop - start) / dt + 1e-9))      # whole bins only
        b = np.floor((rec["ts"] - start) / dt).astype(np.int64)
        keep = (b >= 0) & (b < self.M)
        u, n = rec["unit"], len(rec["ids"])
        if units is not None:                                # a subset of the units, renumbered
            new = np.full(n, -1, np.int32)
            new[units] = np.arange(len(units))
            u, n = new[u], len(units)
            keep &= u >= 0
        self.b, self.u, self.N = b[keep], u[keep], n
        self.X = np.bincount(self.b, minlength=self.M).astype(float)
        self._pca = None

    @property
    def Z(self):
        return sparse.csr_matrix((np.ones(len(self.b)), (self.b, self.u)), shape=(self.M, self.N))

    @property
    def cov(self):
        self.pca()
        return self._cov

    def pca(self):
        if self._pca is None:
            Z = self.Z
            mean = np.asarray(Z.mean(0)).ravel()
            self._cov = ((Z.T @ Z).toarray() - self.M * np.outer(mean, mean)) / (self.M - 1)
            lam, V = np.linalg.eigh(self._cov)
            self._pca = lam[::-1].clip(0), V[:, ::-1]
        return self._pca

    def weights(self, first, last, V=None):
        """w = V V' 1 for PCs first..last (counted from 1, inclusive)."""
        V = (self.pca()[1] if V is None else V)[:, first - 1:last]
        return V @ V.sum(0)

    def project(self, w):
        return np.bincount(self.b, weights=w[self.u], minlength=self.M)

    def psum(self, first=None, last=None):
        """Population sum of the counts, or of the counts rebuilt from PCs first..last."""
        if first is None:
            return self.X
        return self.project(self.weights(first, last))


# ---------------------------------------------------------------- avalanches [C]

@njit(cache=True)
def _runs(X, theta):
    n = len(X)
    S, T = np.empty(n // 2 + 1), np.empty(n // 2 + 1)
    k, s, t = 0, 0.0, 0
    started = X[0] <= theta                   # a run already open at the start is cut: left out
    for i in range(n):
        if X[i] > theta:
            if started:
                s += X[i] - theta
                t += 1
        else:
            if t > 0:
                S[k], T[k] = s, t
                k += 1
            started, s, t = True, 0.0, 0
    return S[:k], T[:k]                       # a run still open at the end is left out


def avalanches(X, pct=THETA, theta=None):
    """Sizes (sum of X minus threshold) and durations (bins) of the excursions above threshold."""
    theta = np.percentile(X, pct) if theta is None else theta
    return _runs(X, float(theta))


# ---------------------------------------------------------------- truncated power-law fit [D]

@njit(cache=True)
def _mean_u(b, R):
    """Mean of u = log(x/xm) under a density proportional to exp(b u) on 0..R; b = 1 - tau."""
    z = b * R
    if abs(z) < 1e-4:
        return R / 2 + b * R * R / 12
    return R / (-np.expm1(-z)) - 1 / b


@njit(cache=True)
def _fit_cont(m, R):
    lo, hi = -60.0 / R, 60.0 / R
    for _ in range(45):
        mid = (lo + hi) / 2
        if _mean_u(mid, R) < m:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


@njit(cache=True)
def _sums(a, m, M):
    """Sum of k^-a and of k^-a log k for k = m..M; direct, then Euler-Maclaurin for the long part.
    Terms are taken relative to m^-a, so that large exponents do not underflow."""
    s0 = s1 = 0.0
    lm = np.log(m)
    end = M if M - m < 24 else m + 11
    for k in range(m, end + 1):
        lk = np.log(k)
        f = np.exp(-a * (lk - lm))
        s0 += f
        s1 += f * lk
    if end < M:
        p, q = float(end + 1), float(M)
        lp, lq = np.log(p), np.log(q)
        fp, fq = np.exp(-a * (lp - lm)), np.exp(-a * (lq - lm))
        c = 1 - a
        if abs(c) < 1e-6:
            sc = np.exp(a * lm)
            i0, i1 = sc * (lq - lp), sc * (lq * lq - lp * lp) / 2
        else:
            i0 = (fq * q - fp * p) / c
            i1 = (fq * q * (lq - 1 / c) - fp * p * (lp - 1 / c)) / c
        s0 += i0 + (fp + fq) / 2 + (-a * fq / q + a * fp / p) / 12
        s1 += i1 + (fp * lp + fq * lq) / 2 + (fq / q * (1 - a * lq) - fp / p * (1 - a * lp)) / 12
    return s0, s1


@njit(cache=True)
def _fit_disc(mlog, m, M):
    lo, hi = -5.0, 25.0
    for _ in range(40):
        mid = (lo + hi) / 2
        s0, s1 = _sums(mid, m, M)
        if s1 / s0 > mlog:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


@njit(cache=True)
def _search(x, cum, los, his, discrete, tol, need, per_decade):
    """Largest log10(xM/xm) over the candidate pairs whose fit passes. x sorted; los and his are
    candidate values, ascending. Returns range, tau, xm, xM, n, F."""
    best = (0.0, np.nan, np.nan, np.nan, 0, np.nan)
    n = len(x)
    for a in range(len(los)):
        xm = los[a]
        i = np.searchsorted(x, xm)
        for c in range(len(his) - 1, -1, -1):
            xM = his[c]
            if xM <= xm:
                break
            r10 = np.log10(xM / xm)
            if r10 <= best[0]:
                break
            j = np.searchsorted(x, xM, side="right")
            k = j - i
            if k < 2:
                continue
            mlog = (cum[j] - cum[i]) / k
            R = np.log(xM / xm)
            if discrete:
                tau = _fit_disc(mlog, int(xm), int(xM))
                tot = _sums(tau, int(xm), int(xM))[0]
            else:
                tau = 1 - _fit_cont(mlog - np.log(xm), R)
            # the data's CDF at 10 log-spaced values per decade, ends included
            p = max(2, int(np.round(per_decade * r10)) + 1)
            ok = 0
            for q in range(p):
                v = xm * np.exp(R * q / (p - 1))
                if discrete:
                    v = np.floor(v + 1e-9)
                    th = _sums(tau, int(xm), int(v))[0] / tot
                else:
                    z = (1 - tau) * R
                    th = q / (p - 1) if abs(z) < 1e-9 else np.expm1(z * q / (p - 1)) / np.expm1(z)
                emp = (np.searchsorted(x, v * (1 + 1e-12), side="right") - i) / k
                if abs(emp - th) <= tol:
                    ok += 1
            if ok / p >= need:
                best = (r10, tau, xm, xM, k, ok / p)
                break
    return best


def candidates(x, grid=40):
    """Observed values used as xm and xM: all of them, or the ones nearest a log grid of `grid`
    values per decade when there are more ([D] allows the grid when it is checked)."""
    v = np.unique(x)
    if grid is None or len(v) <= 1:
        return v
    g = np.arange(np.log10(v[0]), np.log10(v[-1]) + 1 / grid, 1 / grid)
    if len(v) <= len(g):
        return v
    i = np.clip(np.searchsorted(v, 10**g), 0, len(v) - 1)
    return np.unique(np.concatenate([v[i], v[[0, -1]]]))


def fit_power_law(x, discrete=False, grid=40, tol=0.03, need=0.8, per_decade=10):
    """Methods, Avalanche analysis: the truncated power law with the largest range for which at
    least 0.8 of the resampled CDF points lie within 0.03 of the fit. Range 0 when none does or
    when there are fewer than two distinct values."""
    x = np.sort(x[x > 0])
    if len(x) < 2 or x[0] == x[-1]:
        return dict(range=0.0, tau=np.nan, xm=np.nan, xM=np.nan, n=0, F=np.nan)
    cum = np.concatenate([[0.0], np.cumsum(np.log(x))])
    v = candidates(x, grid)
    r = _search(x, cum, v, v, discrete, tol, need, per_decade)
    return dict(zip(("range", "tau", "xm", "xM", "n", "F"), r))


def analyse(X, pct=THETA, theta=None, grid=40, durations=True, max_avalanches=None):
    """Avalanches of X with the size fit (continuous), the duration fit with a discrete (Dd) and a
    continuous (Dc) likelihood, and the slopes of log S on log T [E], for single avalanches (`one`)
    and for the mean size at each duration (`avg`), within each fitted duration range."""
    S, T = avalanches(X, pct, theta)
    if max_avalanches is not None:
        S, T = S[:max_avalanches], T[:max_avalanches]
    out = dict(n=len(S), S=fit_power_law(S, grid=grid))
    if durations:
        out["Dd"] = fit_power_law(T, discrete=True, grid=grid)
        out["Dc"] = fit_power_law(T, discrete=False, grid=grid)
        for k in ("Dd", "Dc"):
            f = out[k]
            keep = (T >= f["xm"]) & (T <= f["xM"]) if f["n"] else np.zeros(len(T), bool)
            if len(np.unique(T[keep])) > 1:
                lt, ls = np.log(T[keep]), np.log(S[keep])
                f["one"] = np.polyfit(lt, ls, 1)[0]
                d, inv = np.unique(T[keep], return_inverse=True)
                f["avg"] = np.polyfit(np.log(d), np.log(np.bincount(inv, S[keep]) / np.bincount(inv)), 1)[0]
            else:
                f["one"] = f["avg"] = np.nan
    return out


def predicted(tau, tau_t, slope):
    """Predicted (tau, tau_t) from the crackling noise law (Methods, Crackling noise scaling law)."""
    return 1 - (1 - tau_t) / slope, 1 - (1 - tau) * slope


# ---------------------------------------------------------------- critical dimension [F]

def removal_ranges(counts, removed, **kw):
    """Size range of the population sum rebuilt from PCs d+1..N, for each d in `removed`."""
    return np.array([fit_power_law(avalanches(counts.psum(d + 1, counts.N))[0], **kw)["range"]
                     for d in removed])


def critical_dimension(ranges):
    """dc from the size range after removing d = 0, 1, 2, ... PCs [F]: (a) the first d below 1.5
    decades; (b) the d from which every larger number removed stays below. nan when the range
    starts below 1.5 or never falls below it."""
    low = np.asarray(ranges) < CUTOFF
    if low[0] or not low.any():
        return np.nan, np.nan
    a = int(np.argmax(low))
    b = int(np.nonzero(~low)[0][-1] + 1) if low[-1] else np.nan
    return a, b


# ---------------------------------------------------------------- Figure 4

def highpass(x, dt=DT, axis=0):
    """Methods, Decorrelated subspace: 0.1 to 100 Hz. At 50 ms the Nyquist frequency is 10 Hz, so only
    the lower edge acts. Zero-phase Butterworth of order 2, a standard choice: type and order are
    not in the paper."""
    sos = signal.butter(2, 0.1, "highpass", fs=1 / dt, output="sos")
    return signal.sosfiltfilt(sos, x, axis=axis)


def autocorrelation(x, nlag):
    x = x - x.mean()
    n = len(x)
    f = np.fft.rfft(x, 2 * n)
    c = np.fft.irfft(np.abs(f) ** 2)[:nlag + 1]
    return c / c[0]


def drop_lag(ac, level=0.1):
    """First lag (in bins) at which the autocorrelation is below `level`."""
    low = ac < level
    return int(np.argmax(low)) if low.any() else np.nan


# ---------------------------------------------------------------- likelihood comparison, Fig. S5

def aic_table(x, discrete):
    """AIC of power law, exponential and log-normal over all avalanches, from the smallest one up
    (Supplementary Text, Temporal coarse-graining reveals power-laws; no upper cut-off). Continuous
    densities on [min, inf), or their discrete forms on the integers from min for durations."""
    from scipy import optimize, special, stats
    x = np.asarray(x, float)
    n, m = len(x), x.min()
    lx = np.log(x)
    if discrete:
        nll_pl = lambda a: a * lx.sum() + n * np.log(special.zeta(a, m))
        r = optimize.minimize_scalar(nll_pl, bounds=(1.0001, 20), method="bounded")
        ll_pl = -r.fun
        p = 1 / (1 + x.mean() - m)
        ll_ex = n * np.log(p) + (x - m).sum() * np.log1p(-p) if p < 1 else 0.0
    else:
        a = 1 + n / np.sum(np.log(x / m))
        ll_pl = n * np.log((a - 1) / m) - a * np.sum(np.log(x / m))
        scale = x.mean() - m
        ll_ex = -n * np.log(scale) - n
    v, c = np.unique(x, return_counts=True)
    lv = np.log(v)

    def nll_ln(q):
        mu, s = q[0], np.exp(q[1])
        if discrete:                # mass between k - 1/2 and k + 1/2, above m - 1/2
            hi, lo = stats.norm.logsf((np.log(v - 0.5) - mu) / s), stats.norm.logsf((np.log(v + 0.5) - mu) / s)
            lp = hi + np.log(-np.expm1(np.minimum(lo - hi, -1e-300)))
            tail = stats.norm.logsf((np.log(m - 0.5) - mu) / s)
        else:
            lp = -lv - np.log(s) - 0.5 * np.log(2 * np.pi) - (lv - mu)**2 / (2 * s * s)
            tail = stats.norm.logsf((np.log(m) - mu) / s)
        val = -np.sum(c * (lp - tail))
        return val if np.isfinite(val) else 1e300

    fits = [optimize.minimize(nll_ln, q0, method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-5, fatol=1e-6))
            for q0 in ([lx.mean(), np.log(lx.std())], [lx.mean() - 2 * lx.std(), np.log(2 * lx.std())])]
    ll_ln = -min(f.fun for f in fits)
    aic = lambda ll, k: 2 * k - 2 * ll + (2 * k * k + 2 * k) / (n - k - 1)
    return dict(n=n, pl=aic(ll_pl, 1), exp=aic(ll_ex, 1), ln1=aic(ll_ln, 1), ln2=aic(ll_ln, 2))
E
cat > $TMPDIR/w/dev1.py <<'E'
import sys,time,pickle,os
sys.path.insert(0,'entries/fontenele-2024')
import numpy as np, crit
t=time.time(); P=os.environ['TMPDIR']+'/w/recs.pkl'
recs=pickle.load(open(P,'rb')) if os.path.exists(P) else crit.load_all()
pickle.dump(recs,open(P,'wb')); print('load',time.time()-t)
# synth test of fit
g=np.random.default_rng(0); u=g.random(5000); x=(1-u*(1-1000**-.5))**(-2); print(crit.fit_power_law(x))
k=np.arange(1,1001);p=k**-1.8;p/=p.sum(); print(crit.fit_power_law(g.choice(k,5000,p=p).astype(float),discrete=True))
print(crit._sums(1.7,3,900),(np.arange(3,901)**-1.7/3**-1.7).sum(),(np.arange(3,901)**-1.7/3**-1.7*np.log(np.arange(3,901))).sum())
print(crit.fit_power_law(g.exponential(100,5000)))
for r in recs:
    t=time.time(); c=crit.Counts(r,.05); a=crit.analyse(c.X); 
    a2=crit.analyse(crit.Counts(r,.05).psum(1,5)); t1=time.time()-t
    full=crit.fit_power_law(crit.avalanches(c.X)[0],grid=None)['range'] if a['n']<4000 else None
    rr=crit.removal_ranges(c,range(0,25))
    lam=c.pca()[0]; n95=(np.searchsorted(np.cumsum(lam)/lam.sum(),.95)+1)/c.N
    print(r['rec'],c.N,a['n'],{k:(round(a[k]['range'],2),round(a[k]['tau'],2),a[k]['n']) for k in('S','Dd','Dc')},'slope',round(a['Dd']['one'],2),round(a['Dd']['avg'],2),'full',full,'P5',round(a2['S']['range'],2),round(a2['Dd']['range'],2),'n95',round(n95,3),'dc',crit.critical_dimension(rr),np.round(rr[:14],1),round(t1,2),round(time.time()-t,2))
E
$TMPDIR/w/v/bin/python $TMPDIR/w/dev1.py
```

```
load 23.593290328979492
{'range': 2.988370250256413, 'tau': 1.5008241539134572, 'xm': 1.000368088043367, 'xM': 973.9352382246984, 'n': 5000, 'F': 1.0}
{'range': 2.9995654882259823, 'tau': 1.7984383497287126, 'xm': 1.0, 'xM': 999.0, 'n': 5000, 'F': 1.0}
(4.75307387942062, 10.753629304006921) 4.753073427634171 10.753628635242283
{'range': 4.025405962647658, 'tau': 0.3212858370977597, 'xm': 0.016861583939832597, 'xM': 178.77398933335166, 'n': 4181, 'F': 0.8048780487804879}
0 95 2598 {'S': (3.62, 1.34, 2356), 'Dd': (2.49, 1.36, 2588), 'Dc': (2.41, 1.55, 2585)} slope 1.35 1.21 full 3.618623286646383 P5 3.53 2.42 n95 0.526 dc (nan, nan) [16.   3.9  3.6  3.6  3.1  3.1  2.6  4.2  2.7  4.   3.   2.4  2.7  4.1] 0.3 0.5
1 99 2238 {'S': (3.41, 1.39, 2028), 'Dd': (2.14, 1.65, 1228), 'Dc': (2.62, 1.69, 2238)} slope 1.33 1.22 full 3.4054317419673734 P5 5.05 3.35 n95 0.545 dc (nan, nan) [15.6  3.   3.   3.7  3.1  2.6  2.4  2.5  3.1  2.7  2.6  2.   2.8  2.7] 0.04 0.24
2 189 4164 {'S': (2.56, 1.91, 1178), 'Dd': (1.98, 2.24, 803), 'Dc': (2.16, 2.17, 1184)} slope 1.22 1.2 full None P5 4.1 2.1 n95 0.466 dc (nan, nan) [16.3  5.6  4.5  3.7  3.6  3.5  3.9  3.   3.4  3.1  3.5  4.4  3.2  3.2] 0.14 0.51
3 93 3642 {'S': (2.23, 0.96, 3282), 'Dd': (1.63, 2.23, 970), 'Dc': (1.81, 1.29, 3518)} slope 1.18 1.19 full 2.2479732663618064 P5 2.63 1.73 n95 0.43 dc (nan, nan) [17.6  3.   3.4  2.6  2.2  2.1  2.8  3.1  2.9  2.7  3.2  4.6  3.2  5.4] 0.06 0.24
4 165 1811 {'S': (2.8, 1.31, 1632), 'Dd': (3.04, 1.45, 1811), 'Dc': (1.66, 1.29, 649)} slope 1.38 1.22 full 2.8048206787211623 P5 4.28 3.31 n95 0.545 dc (nan, nan) [15.5  3.   3.5  2.6  3.1  2.9  3.6  3.1  2.2  1.8  1.9  3.   2.2  2.3] 0.08 0.36
5 127 3367 {'S': (3.34, 1.22, 3359), 'Dd': (2.11, 1.42, 2503), 'Dc': (2.41, 1.52, 3360)} slope 1.32 1.23 full 3.335858911319818 P5 3.13 2.11 n95 0.417 dc (nan, nan) [16.7  3.6  4.4  3.   3.   3.2  2.5  3.6  2.7  4.5  2.7  3.1  3.   4. ] 0.06 0.24
6 63 4427 {'S': (2.41, 1.6, 2884), 'Dd': (1.74, 1.88, 2304), 'Dc':
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; curl -sL "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.7554/eLife.79950&format=json&resultType=lite" | head -c 700; echo; curl -sL "https://api.crossref.org/works/10.1126/sciadv.adj9303" | python3 -I -c "
import json,sys
d=json.load(sys.stdin)['message']
print([ (r.get('key'),r.get('DOI')) for r in d['reference'] if any(x in r['key'] for x in ('38_','68_','95_','96_','_38','_68','_95','_96'))])"
curl -sL "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1101/2023.01.05.522896&format=json" | head -c 600
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for u in "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22power-law%20range%22%20AND%20AUTH:%22Shew%20W%22&format=json&pageSize=25" ; do curl -sL "$u" | python3 -I -c "
import json,sys
for r in json.load(sys.stdin)['resultList']['result']: print(r.get('pmcid'),r.get('doi'),r.get('pubYear'),r.get('title')[:100])"; done
```

Result: the fetched text is not kept.

```
PMC13889670 None 2026 Critical brain dynamics may be more prevalent than previously thought
PMC12374783 10.1016/j.neuron.2025.05.020 2025 Is criticality a unified setpoint of brain function?
PMC11051676 10.1126/sciadv.adj9303 2024 Low-dimensional criticality embedded in high-dimensional awake brain dynamics.
PMC9931391 10.7554/elife.79950 2023 Scale-free behavioral dynamics directly linked with scale-free cortical dynamics.
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for p in PMC9931391 PMC13889670; do echo "######## $p"; curl -sL "https://www.ebi.ac.uk/europepmc/webservices/rest/$p/fullTextXML" | python3 -I -c "
import sys,re
t=sys.stdin.read(); t=re.sub(r'<(p|title|sec)[^>]*>','\n',t); t=re.sub(r'<[^>]+>','',t); print(len(t))
for l in t.split('\n'):
    if re.search(r'power.law|truncat|goodness|github|figshare|minimum',l,re.I) and re.search(r'fit|range|exponent|code|x_?m',l) and len(l)>150: print('-',l[:2500])" | head -c 24000; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -sL "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC9931391" | head -c 1500; echo; (curl -s -m 40 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9931391" > e1.xml) & (curl -s -m 40 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13889670" > e2.xml) & wait; wc -c e1.xml e2.xml; for f in e1.xml e2.xml; do echo "#### $f"; v/bin/python -I -c "
import sys,re
t=open(sys.argv[1]).read(); t=re.sub(r'<(p|title|sec)[ >][^>]*>?','\n',t); t=re.sub(r'<[^>]+>','',t)
for l in t.split('\n'):
    if re.search(r'power.law|truncat|goodness|github|figshare',l,re.I) and re.search(r'fit|code|minimum',l) and len(l)>150: print('-',l[:3000])" $f | head -c 20000; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; for f in e1.xml e2.xml; do echo "#### $f"; v/bin/python -I -c "
import sys,re
t=open(sys.argv[1]).read()
print(set(re.findall(r'[^\s\"<>]*(?:github|figshare|zenodo|osf\.io)[^\s\"<>]*',t)))
t=re.sub(r'<(p|title|sec)[ >][^>]*>?','\n',t); t=re.sub(r'<[^>]+>','',t)
for l in t.split('\n'):
    if re.search(r'code (is|are|avail)|codes? .*available|outlier|Kolmogorov',l,re.I): print('-',l[:2500])" $f | head -c 9000; done
curl -s "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC11051676.1" | grep -o "<Key>[^<]*" ; 
curl -s "https://api.figshare.com/v2/articles?search_term=Shew%20avalanche&page_size=30" | v/bin/python -I -c "
import sys,json
for a in json.load(sys.stdin): print(a['id'],a['title'],a['doi'],a['published_date'])"
curl -s -X POST -H 'Content-Type: application/json' -d '{"search_for":":author: \"Woodrow Shew\"","page_size":50}' https://api.figshare.com/v2/articles/search | v/bin/python -I -c "
import sys,json
for a in json.load(sys.stdin): print(a['id'],a['title'],a['doi'],a['published_date'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; for a in 21954389 24530434; do curl -s https://api.figshare.com/v2/articles/$a | v/bin/python -I -c "
import sys,json
d=json.load(sys.stdin); print(d['version'],d['doi'],d['description'][:1500]); [print(f['id'],f['name'],f['size'],f['computed_md5']) for f in d['files']]"; done; for i in $(curl -s https://api.figshare.com/v2/articles/21954389 | v/bin/python -I -c "
import sys,json
[print(f['id']) for f in json.load(sys.stdin)['files'] if f['size']<60000 and f['name'].endswith(('.m','.py','.txt'))]"); do echo "=== $i"; curl -sL https://ndownloader.figshare.com/files/$i | head -c 9000; done
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; mkdir -p pics; for i in 1 2 3 4; do curl -s https://pmc-oa-opendata.s3.amazonaws.com/PMC11051676.1/sciadv.adj9303-f$i.jpg -o pics/f$i.jpg; done; file pics/*; curl -s "https://api.github.com/repos/jorge89/hidden-criticality-2026/git/trees/HEAD?recursive=1" | v/bin/python -I -c "
import sys,json
d=json.load(sys.stdin); print(d.get('sha'),d.get('message')); [print(t['path'],t.get('size')) for t in d.get('tree',[])]" | head -60
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=https://raw.githubusercontent.com/jorge89/hidden-criticality-2026/007fafe69c1649a9a0d1218e3664b0e78d14d836; curl -s $R/code/plfit2023.m; echo; echo =====; curl -s $R/README.md; echo ====; curl -s $R/code/compute_criticality_quantities.m | head -120; echo =====LOC; curl -sL https://ndownloader.figshare.com/files/43109035
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/pics/f1.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/pics/f2.jpg"
}
```

Result: the fetched text is not kept.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/w/edit.py <<'E'
p='entries/fontenele-2024/crit.py'; s=open(p).read()
s=s.replace('''# Bins of Figure 2 in ms''','''# Bounds on the fitted exponent and least number of events. The Methods do not mention any, but the
# fit needs them: as worded, the goodness-of-fit rule also passes exponential data over many decades with
# exponents near 0.3 (the notebook shows it). ASSUMPTION, the bounds of the authors' own routine
# plfit2023.m (github.com/jorge89/hidden-criticality-2026, commit 007fafe), whose steps are those of the
# Methods (all pairs, +-0.03, 10 points per decade): exponents 0.9 to 3.5, more than 20 events.
# Variants: "ref38", 0.7 to 2.0, the bounds of ref. 38, the method the paper says it built on (its
# Methods, and PLfitPLrange.m, doi:10.6084/m9.figshare.21954389.v1); "wide", 0.9 to 5; "literal", none.
BOUNDS = {"authors": (0.9, 3.5), "ref38": (0.7, 2.0), "wide": (0.9, 5.0), "literal": (-50.0, 50.0)}
MIN_EVENTS = {"authors": 21, "ref38": 21, "wide": 21, "literal": 2}

# Bins of Figure 2 in ms''')
s=s.replace('def _search(x, cum, los, his, discrete, tol, need, per_decade):','def _search(x, cum, los, his, discrete, tol, need, per_decade, tlo, thi, nmin):')
s=s.replace('            if k < 2:\n                continue\n            mlog','            if k < nmin:\n                break                         # fewer events still for a smaller xM\n            mlog')
s=s.replace('''                tau = _fit_disc(mlog, int(xm), int(xM))
''','''                tau = min(max(_fit_disc(mlog, int(xm), int(xM)), tlo), thi)
''').replace('''                tau = 1 - _fit_cont(mlog - np.log(xm), R)
''','''                tau = min(max(1 - _fit_cont(mlog - np.log(xm), R), tlo), thi)
''')
s=s.replace('''            # the data's CDF at 10 log-spaced values per decade, ends included
            p = max(2, int(np.round(per_decade * r10)) + 1)''','''            # the data's CDF at 10 log-spaced values per decade from xm to xM (as plfit2023.m spaces them)
            p = max(2, int(per_decade * r10 + 1e-9))''')
s=s.replace('''def fit_power_law(x, discrete=False, grid=40, tol=0.03, need=0.8, per_decade=10):''','''def fit_power_law(x, discrete=False, grid=40, bounds="authors", tol=0.03, need=0.8, per_decade=10):''')
s=s.replace('''when there are fewer than two distinct values."""
    x = np''','''when there are fewer than two distinct values. The likelihood is concave in tau, so the bounded
    maximum is the unbounded one clipped to BOUNDS[bounds]."""
    x = np''')
s=s.replace('need, per_decade)\n    return dict(zip','need, per_decade, *BOUNDS[bounds], MIN_EVENTS[bounds])\n    return dict(zip')
s=s.replace('''def analyse(X, pct=THETA, theta=None, grid=40, durations=True, max_avalanches=None):''','''def analyse(X, pct=THETA, theta=None, grid=40, durations=True, max_avalanches=None, bounds="authors"):''')
s=s.replace('S=fit_power_law(S, grid=grid))','S=fit_power_law(S, grid=grid, bounds=bounds))')
s=s.replace('discrete=True, grid=grid)','discrete=True, grid=grid, bounds=bounds)').replace('discrete=False, grid=grid)\n        for','discrete=False, grid=grid, bounds=bounds)\n        for')
s=s.replace('''        if first is None:
            return self.X''','''        if first is None or (first == 1 and last == self.N):     # all PCs give the counts back
            return self.X''')
open(p,'w').write(s)
E
python3 $TMPDIR/w/edit.py
cat > $TMPDIR/w/dev2.py <<'E'
import sys,time,pickle,os
sys.path.insert(0,'entries/fontenele-2024')
import numpy as np, crit
recs=pickle.load(open(os.environ['TMPDIR']+'/w/recs.pkl','rb'))
g=np.random.default_rng(0)
for b in crit.BOUNDS: print(b,'exp:',crit.fit_power_law(g.exponential(100,5000),bounds=b))
for b in crit.BOUNDS:
  print('=====',b); t=time.time()
  for r in recs:
    c=crit.Counts(r,.05); a=crit.analyse(c.X,bounds=b); a2=crit.analyse(c.psum(1,5),bounds=b); a3=crit.analyse(c.psum(6,c.N),bounds=b)
    S=crit.avalanches(c.X)[0]; dS=crit.fit_power_law(S,discrete=True,bounds=b)['range'] if (S%1==0).all() else np.nan
    rr=crit.removal_ranges(c,range(0,40),bounds=b)
    f=lambda a:' '.join(f"{a[k]['range']:.2f}/{a[k]['tau']:.2f}" for k in('S','Dd','Dc'))
    print(r['rec'],'full',f(a),'Sdisc %.2f'%dS,'| P1-5',f(a2),'| P6-N',f(a3),'dc',crit.critical_dimension(rr),np.round(rr[:12],1))
  print(time.time()-t)
E
$TMPDIR/w/v/bin/python $TMPDIR/w/dev2.py
```

```
Sat Dec 26 07:46:44 UTC 2026
authors exp: {'range': 1.024061602137248, 'tau': 0.9, 'xm': 22.156910963355365, 'xM': 234.1913308790867, 'n': 3514, 'F': 0.8}
ref38 exp: {'range': 1.1737539378497557, 'tau': 0.71786733247129, 'xm': 13.249649433689573, 'xM': 197.67799409251023, 'n': 3723, 'F': 0.8181818181818182}
wide exp: {'range': 0.9248468832779216, 'tau': 0.9, 'xm': 27.313087569499643, 'xM': 229.72998297704677, 'n': 3325, 'F': 0.8888888888888888}
literal exp: {'range': 4.225067604660912, 'tau': 0.29465291390568804, 'xm': 0.009595772681152418, 'xM': 161.1192961023734, 'n': 4039, 'F': 0.8333333333333334}
===== authors
0 full 3.53/1.33 2.39/1.48 2.25/1.54 Sdisc 3.22 | P1-5 3.25/1.27 2.42/1.46 2.71/1.52 | P6-N 1.52/0.92 1.16/0.93 1.43/1.23 dc (6, 37) [3.5 1.9 1.7 1.6 1.6 1.5 1.4 1.4 1.4 1.4 1.5 1.5]
1 full 3.41/1.39 2.14/1.65 2.14/1.78 Sdisc 3.23 | P1-5 4.22/1.41 3.35/1.56 3.35/1.81 | P6-N 1.58/1.34 1.33/1.44 1.65/1.38 dc (6, 14) [3.4 3.1 1.8 1.8 1.7 1.6 1.4 1.4 1.4 1.4 1.6 1.5]
2 full 2.54/1.93 2.12/2.13 2.20/2.12 Sdisc 2.54 | P1-5 2.72/1.81 2.16/2.06 2.35/1.98 | P6-N 1.65/0.90 1.13/0.94 1.35/1.24 dc (17, 25) [2.5 2.8 2.1 2.3 2.2 1.6 1.7 1.8 1.8 1.6 1.7 1.7]
3 full 2.23/0.96 1.60/2.27 1.68/1.43 Sdisc 1.95 | P1-5 2.60/0.93 1.73/1.08 1.85/1.43 | P6-N 1.52/2.12 1.25/2.45 1.29/2.48 dc (4, 39) [2.2 2.3 2.3 1.6 1.4 1.5 1.4 1.3 1.4 1.3 1.3 1.3]
4 full 4.18/1.31 3.04/1.45 1.64/1.30 Sdisc 3.92 | P1-5 4.36/1.35 3.31/1.54 1.78/1.26 | P6-N 1.69/2.67 1.39/3.03 1.39/3.14 dc (8, 11) [4.2 1.9 2.  2.1 2.1 1.7 1.6 1.6 1.5 1.5 1.5 1.4]
5 full 3.20/1.21 2.11/1.42 2.06/1.60 Sdisc 2.93 | P1-5 3.13/1.19 2.11/1.41 2.23/1.45 | P6-N 1.63/2.31 1.39/2.54 1.35/1.23 dc (1, nan) [3.2 1.4 1.5 1.6 1.6 1.6 1.3 1.4 1.5 1.5 1.3 1.2]
6 full 2.25/1.54 1.74/1.88 2.04/1.81 Sdisc 2.23 | P1-5 2.21/1.56 1.76/1.94 2.06/1.83 | P6-N 1.27/0.97 1.00/1.02 1.33/1.16 dc (1, nan) [2.3 1.2 1.3 1.3 1.2 1.3 1.4 1.4 1.2 1.2 1.4 1.3]
7 full 3.22/1.73 2.64/1.89 2.77/1.82 Sdisc 3.18 | P1-5 2.97/1.75 2.45/1.93 2.67/1.86 | P6-N 1.
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/dev3.py <<'E'
import sys,time,pickle,os
sys.path.insert(0,'entries/fontenele-2024')
import numpy as np, crit
recs=pickle.load(open(os.environ['TMPDIR']+'/w/recs.pkl','rb'))
DC=[6,6,17,4,8,1,1,4,1,2,4]
for r,d in zip(recs,DC):
    n=np.bincount(r['unit']); rate=n/r['T']
    # wheel lag with critical activity at .125 s
    c=crit.Counts(r,.125); x=c.psum(1,d); x=x*np.sign(np.corrcoef(x,c.X)[0,1])
    m=min(len(r['ws']),len(x)); w=r['ws'];
    L=np.arange(-480,481); 
    cc=[np.corrcoef(w[max(0,-l):m-max(0,l)] if l>=0 else w[-l:m], x[l:l+m-max(0,l)] if l>=0 else x[:m+l])[0,1] if True else 0 for l in L]
    cc=np.array(cc); i=np.nanargmax(np.abs(cc))
    # shared spikes between units
    Z=crit.Counts(r,.001).Z; Z.data[:]=1; co=(Z.T@Z).toarray(); nn=np.diag(co).copy(); np.fill_diagonal(co,0)
    frac=co/np.minimum.outer(nn,nn); k=np.unravel_index(frac.argmax(),frac.shape)
    isi=[ (np.diff(r['ts'][r['unit']==u])<.0015).mean() for u in range(len(n))]
    # rate drift
    h=np.histogram(r['ts'],np.linspace(0,r['T'],9))[0]/(r['T']/8)
    print(r['rec'],'gap end %.2f'%(r['T']-r['wt'][-1]),'peak lag s',L[i]*.125,'r %.3f'%cc[i],'r0 %.3f'%cc[480],'maxrate %.3f'%rate.max(),'n>9Hz',(rate>9).sum(),'min %.3f'%rate.min(),'maxshare %.2f'%frac.max(),(frac>.5).sum()//2,'isi viol med %.4f'%np.median(isi),(np.array(isi)>.01).sum(),'rate',np.round(h).astype(int),'ISI ms %.2f'%(1000*crit.mean_isi(r)))
# duplicates across recordings
for a in range(11):
    for b in range(a):
        s=np.intersect1d(np.round(recs[a]['ts']*30000),np.round(recs[b]['ts']*30000)).size/min(len(recs[a]['ts']),len(recs[b]['ts']))
        e=len(recs[a]['ts'])*len(recs[b]['ts'])/(max(recs[a]['T'],recs[b]['T'])*30000)/min(len(recs[a]['ts']),len(recs[b]['ts']))
        if s>1.5*e: print('dup?',a,b,s,e)
for ms in (1,5,50):
    t=time.time(); c=crit.Counts(recs[2],ms/1000); c.pca(); t1=time.time()-t
    a=crit.analyse(c.X); t2=time.time()-t; a2=crit.analyse(c.psum(1,17)); print(ms,t1,t2,time.time()-t,a['n'],a2['n'],a['S'],a2['S'])
E
$TMPDIR/w/v/bin/python $TMPDIR/w/dev3.py; curl -s https://ndownloader.figshare.com/files/43089007 -L | md5sum
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/pics/f3.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/pics/f4.jpg"
}
```

Result: the fetched text is not kept.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cat > entries/fontenele-2024/hawkes.py <<'E'
"""The paper's model: a multivariate Hawkes process, for the claims on its simulations.

The paper's code, mhpSim.m (Figshare 24530434 version 1; version 2 holds the same file and adds
getLocCon.m), draws each event from the intensities of all N units, which is too slow for N = 10^4
here. The process is linear, so it is also a Poisson cluster process (Hawkes and Oakes 1974):
spontaneous spikes at a constant rate, each spike of unit j giving a Poisson number of spikes with mean
C_ij in every unit i, at delays drawn from the kernel exp(-t). `simulate` draws that, which has the
same distribution. `simulate_direct` is a port of mhpSim.m, used in the notebook to check it on a
small network.

Parameters: N = 10^4, connection probability 0.1, kernel exp(-t), mu = 6, C scaled to a largest eigenvalue L
(Results, Theory of critical dynamics confirms experimental results). mu has two readings [I]:
(a) 6 shared by all units, as mhpSim.m divides its rate argument by N; (b) 6 for each unit.
"""

import numpy as np
from numba import njit
from scipy import sparse

import crit

N_UNITS = 10_000
P_CONNECT = 0.1
MU = 6.0
N_SAMPLE = 200          # "a subset of only 200 units" (same section)


def random_network(rng, n=N_UNITS, p=P_CONNECT):
    """Targets of each unit as (start, target); each connection present with probability p, as
    rand(N, N) < p in mhpSim.m."""
    deg = rng.binomial(n, p, n)
    start = np.concatenate([[0], np.cumsum(deg)])
    target = np.empty(start[-1], np.int16)
    _fill(rng, n, start, target)
    return start, target


@njit(cache=True)
def _fill(rng, n, start, target):
    mark = np.full(n, -1, np.int32)
    for j in range(n):
        for k in range(start[j], start[j + 1]):
            i = int(rng.random() * n)
            while mark[i] == j:
                i = int(rng.random() * n)
            mark[i] = j
            target[k] = i


def lattice_network(side, length=50, periodic=False, self_connections=False):
    """Each site connected to the sites of a square of `side` centred on it (Fig. S7 legend).
    getLocCon.m (Figshare 24530434 version 2) has open edges and leaves out self-connections; the other
    readings are variants."""
    h = (side - 1) // 2
    x, y = np.divmod(np.arange(length**2), length)
    dx, dy = np.abs(x[:, None] - x[None]), np.abs(y[:, None] - y[None])
    if periodic:
        dx, dy = np.minimum(dx, length - dx), np.minimum(dy, length - dy)
    C = (dx <= h) & (dy <= h)
    if not self_connections:
        np.fill_diagonal(C, False)
    deg = C.sum(1)
    return np.concatenate([[0], np.cumsum(deg)]), np.nonzero(C)[1].astype(np.int16)


def largest_eigenvalue(net, iterations=3000, tol=1e-10):
    """Power iteration; the matrix is non-negative, so its largest eigenvalue is real."""
    start, target = net
    n = len(start) - 1
    A = sparse.csr_matrix((np.ones(len(target), np.float32), target, start), shape=(n, n)).T.tocsr()
    v, old = np.ones(n, np.float64) / np.sqrt(n), 0.0
    for _ in range(iterations):
        u = A @ v
        new = np.linalg.norm(u)
        v = u / new
        if abs(new - old) < tol * new:
            break
        old = new
    return new


@njit(cache=True)
def _grow(a, n):
    b = np.empty(n, a.dtype)
    b[:len(a)] = a
    return b


@njit(cache=True)
def _cascade(rng, t, u, n, start, target, w, T):
    """Offspring of every spike, appended until none is left. t and u hold n first spikes."""
    i = 0
    while i < n:
        j = u[i]
        d = start[j + 1] - start[j]
        k = rng.poisson(w * d) if d > 0 else 0
        if n + k > len(t):
            t, u = _grow(t, int(1.5 * (n + k))), _grow(u, int(1.5 * (n + k)))
        for _ in range(k):
            s = t[i] + rng.exponential(1.0)
            if s < T:
                t[n], u[n] = s, target[start[j] + int(rng.random() * d)]
                n += 1
        i += 1
    return t[:n], u[:n]


def simulate(rng, net, L, T, mu_total=None, mu_unit=None, rho=None):
    """Spike times in [0, T) and units. With mu_total (reading a) the run starts 10/(1-L) earlier and
    that part is dropped. With mu_unit (reading b) such a lead-in would cost far more than the run, so it starts at
    the stationary mean intensity, whose fluctuations are about 0.3% there."""
    start, target = net
    n = len(start) - 1
    w = L / (largest_eigenvalue(net) if rho is None else rho)
    if mu_unit is None:
        lead = 10 / (1 - L)
        k = rng.poisson(mu_total * (T + lead))
        t0, u0 = rng.random(k) * (T + lead) - lead, rng.integers(0, n, k)
    else:
        A = sparse.csr_matrix((np.full(len(target), w), target, start), shape=(n, n)).T.tocsr()
        lam = np.full(n, float(mu_unit))
        for _ in range(int(40 / (1 - L))):
            lam = mu_unit + A @ lam
        k1, k2 = rng.poisson(mu_unit * n * T), rng.poisson((lam - mu_unit) * (1 - np.exp(-T)))
        t0 = np.concatenate([rng.random(k1) * T, -np.log1p(-rng.random(k2.sum()) * (1 - np.exp(-T)))])
        u0 = np.concatenate([rng.integers(0, n, k1), np.repeat(np.arange(n), k2)])
    cap = int(1.3 * len(t0) / (1 - L)) + 1000 if mu_unit is None else int(6 * len(t0)) + 1000
    t, u = np.empty(cap), np.empty(cap, np.int16)
    t[:len(t0)], u[:len(t0)] = t0, u0
    t, u = _cascade(rng, t, u, len(t0), start, target, w, T)
    keep = t >= 0
    return t[keep], u[keep]


@njit(cache=True)
def simulate_direct(rng, C, mu, n_spikes):
    """Port of mhpSim.m: per event, the waiting time of every unit's excited and baseline parts."""
    n = len(C)
    lam = np.zeros(n)                       # intensity above the baseline mu
    st, clu, t = np.empty(n_spikes), np.empty(n_spikes, np.int64), 0.0
    for e in range(n_spikes):
        best, idx = np.inf, 0
        for i in range(n):
            s = -np.log(rng.random()) / mu
            if lam[i] > 0:
                d = 1 + np.log(rng.random()) / lam[i]
                if d > 0:
                    s = min(s, -np.log(d))
            if s < best:
                best, idx = s, i
        t += best
        st[e], clu[e] = t, idx
        lam = lam * np.exp(-best) + C[:, idx]
    return st, clu


def as_recording(t, u, units, T):
    """The spikes of `units` in the form crit.Counts takes."""
    new = np.full(int(u.max()) + 1 if len(u) else 1, -1, np.int32)
    units = np.asarray(units)
    units = units[units < len(new)]
    new[units] = np.arange(len(units))
    k = new[u]
    keep = k >= 0
    return dict(ts=t[keep], unit=k[keep], ids=units, T=T, isi=T / max(keep.sum(), 1))


def run_random(seed, L, spikes=600_000, reading="a", n_sample=N_SAMPLE):
    """One simulation of the main model, long enough for `spikes` spikes in 200 units. Returns the
    spike times, units, a random order of the units (its first k are the sample of k) and T."""
    rng = np.random.default_rng(seed)
    net = random_network(rng)
    rate = MU * (1 if reading == "a" else N_UNITS) / (1 - L)            # of all units
    T = spikes * N_UNITS / N_SAMPLE / rate
    t, u = simulate(rng, net, L, T, **({"mu_total": MU} if reading == "a" else {"mu_unit": MU}))
    return t, u, rng.permutation(N_UNITS), T


def range_curve(rec, mult, n_target, bounds="authors"):
    """Avalanche fits of the population sum of `rec` at each multiple of its <ISI>, on the first
    n_target avalanches (Figure 3 legend: matched to the experiments' average for each dT/<ISI>). The
    counts are made for as much of the run as those avalanches need."""
    out = []
    for m, target in zip(mult, n_target):
        dt, frac = m * rec["isi"], min(1.0, 700_000 / max(len(rec["ts"]), 1))
        while True:
            T = rec["T"] * frac
            M = int(T / dt)
            ts = rec["ts"] if frac == 1 else rec["ts"][rec["ts"] < T]
            X = np.bincount((ts / dt).astype(np.int64), minlength=M)[:M].astype(float)
            if frac == 1 or len(crit.avalanches(X)[0]) >= target:
                break
            frac = min(1.0, 2 * frac)
        out.append(crit.analyse(X, max_avalanches=int(target), bounds=bounds))
    return out
E
cat > $TMPDIR/w/dev4.py <<'E'
import sys,time,os
os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,'entries/fontenele-2024')
import numpy as np, crit, hawkes, resource
g=np.random.default_rng(1)
# check vs direct, n=100
net=(lambda s,t:(s,t))(*hawkes.random_network(g,100,.1)); rho=hawkes.largest_eigenvalue(net)
C=np.zeros((100,100)); 
for j in range(100): C[net[1][net[0][j]:net[0][j+1]],j]=1
print(rho,abs(np.linalg.eigvals(C)).max()); C*=.9/rho
st,cl=hawkes.simulate_direct(g,C,.06,400000); T=st[-1]
t,u=hawkes.simulate(g,net,.9,T,mu_total=6.)
f=lambda t:(lambda x:(x.mean(),x.var(),np.round(crit.autocorrelation(x,20)[[1,3,10,20]],3)))(np.histogram(t,np.arange(0,int(T)))[0].astype(float))
print('direct',f(st)); print('cluster',f(t))
rec_n=np.array([5e4]*13)
for rd in 'ab':
  for L in (.99,.9):
    t0=time.time(); t,u,perm,T=hawkes.run_random(3,L,reading=rd); t1=time.time()-t0
    r=hawkes.as_recording(t,u,perm[:200],T)
    n_t=np.array([60000,60000,40000,30000,18000,13000,9000,6000,4500,2700,1600,1100,800])
    o=hawkes.range_curve(r,crit.MULT,n_t)
    print(rd,L,len(t)/1e6,len(r['ts']),t1,time.time()-t0,[ (a['n'],round(a['S']['range'],1),round(a['Dd']['range'],1)) for a in o],resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
$TMPDIR/w/v/bin/python $TMPDIR/w/dev4.py; date -u
```

```
9.987765471648677 9.987765471511288
direct (np.float64(62.0336642879305), np.float64(371.0409082918894), array([0.774, 0.627, 0.295, 0.106]))
cluster (np.float64(61.34703692212225), np.float64(447.0472662744668), array([0.812, 0.693, 0.413, 0.184]))
a 0.99 30.432118 606534 3.239828586578369 3.5193426609039307 [(60000, 1.0, 0.6), (60000, 1.6, 1.0), (37918, 1.9, 1.4), (30000, 2.0, 1.4), (14932, 2.6, 1.8), (8620, 2.5, 1.9), (5639, 2.7, 1.9), (3039, 2.8, 2.2), (1994, 3.3, 2.4), (1020, 3.4, 2.6), (545, 3.7, 2.5), (319, 3.7, 2.6), (219, 3.7, 1.7)] 0.984508
a 0.9 30.04012 601372 3.155136823654175 3.473788022994995 [(60000, 1.1, 0.6), (60000, 1.2, 0.7), (37828, 1.4, 0.9), (30000, 1.4, 0.8), (15299, 1.5, 0.9), (8825, 1.4, 1.0), (5924, 1.2, 0.9), (3211, 0.9, 0.8), (2709, 0.9, 0.8), (1579, 1.1, 0.9), (968, 1.1, 0.9), (686, 1.1, 1.0), (485, 0.8, 0.7)] 1.322016
b 0.99 29.986526 598704 40.79533338546753 41.08376383781433 [(60000, 1.0, 0.6), (60000, 0.9, 0.7), (35118, 1.0, 0.7), (30000, 1.0, 0.7), (12900, 1.1, 0.8), (6471, 1.0, 0.8), (6721, 1.1, 0.8), (4186, 1.1, 0.8), (2863, 1.1, 0.8), (1506, 1.2, 0.9), (973, 1.1, 0.8), (631, 1.1, 0.9), (472, 0.9, 1.1)] 1.492408
b 0.9 30.037134 602413 7.137756586074829 7.441030740737915 [(60000, 1.0, 0.6), (60000, 1.0, 0.7), (35230, 1.0, 0.8), (30000, 1.0, 0.7), (13241, 1.0, 0.8), (6395, 1.1, 0.8), (6827, 1.1, 0.8), (4204, 1.1, 0.8), (2788, 1.0, 0.8), (1986, 1.1, 0.9), (892, 1.0, 1.0), (640, 0.9, 0.9), (442, 1.0, 0.8)] 1.492408
Sat Dec 26 07:50:24 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e2.py <<'E'
p='entries/fontenele-2024/hawkes.py'; s=open(p).read()
s=s.replace('''        lam = np.full(n, float(mu_unit))
        for _ in range(int(40 / (1 - L))):
            lam = mu_unit + A @ lam
''','''        lam = np.full(n, mu_unit / (1 - L))
        for _ in range(int(40 / (1 - L)) if n < N_UNITS else 40):
            old, lam = lam, mu_unit + A @ lam
        lam = lam + (lam - old) * L / (1 - L)            # the rest of the geometric series
''')
open(p,'w').write(s)
E
python3 $TMPDIR/w/e2.py
cat >> entries/fontenele-2024/crit.py <<'E'


# ---------------------------------------------------------------- one recording, all signals and bins

# The fits run on every signal: label -> (bounds, likelihood of durations, likelihood of sizes).
# "main" is reading (a) of [D], sizes continuous and durations discrete, with the authors' bounds;
# "cont" is reading (b), both continuous; "auto" takes sizes as discrete when they are whole numbers, as
# plfit2023.m does; the last three change the bounds.
FITS = {"main": ("authors", True, False), "cont": ("authors", False, False), "auto": ("authors", True, None),
        "ref38": ("ref38", True, False), "wide": ("wide", True, False), "literal": ("literal", True, False)}


def fit_all(X, pct=THETA, theta=None, fits=FITS, max_avalanches=None):
    """One row per entry of FITS: number of avalanches, size and duration ranges, exponents, events in
    the fits, and the two slopes [E]."""
    S, T = avalanches(X, pct, theta)
    if max_avalanches is not None:
        S, T = S[:max_avalanches], T[:max_avalanches]
    whole = len(S) > 0 and bool(np.all(S == np.round(S)))
    done, rows = {}, []
    for name in fits:
        bounds, disc_t, disc_s = FITS[name]
        ks, kt = ("S", bounds, whole if disc_s is None else disc_s), ("T", bounds, disc_t)
        if ks not in done:
            done[ks] = fit_power_law(S, ks[2], bounds=bounds)
        if kt not in done:
            f = fit_power_law(T, disc_t, bounds=bounds)
            f["one"] = f["avg"] = np.nan
            if f["n"]:
                k = (T >= f["xm"]) & (T <= f["xM"])
                d, inv = np.unique(T[k], return_inverse=True)
                f["one"] = np.polyfit(np.log(T[k]), np.log(S[k]), 1)[0]
                f["avg"] = np.polyfit(np.log(d), np.log(np.bincount(inv, S[k]) / np.bincount(inv)), 1)[0]
            done[kt] = f
        s, t = done[ks], done[kt]
        rows.append(dict(fit=name, n=len(S), rS=s["range"], tau=s["tau"], nS=s["n"], rT=t["range"],
                         tau_t=t["tau"], nT=t["n"], one=t["one"], avg=t["avg"]))
    return rows


def removal_curve(counts, upto=None, pct=THETA, stop_below=False, **kw):
    """Size range after removing PCs 1..d for d = 0..upto (default N - 1)."""
    upto = counts.N - 1 if upto is None else upto
    out = []
    for d in range(upto + 1):
        out.append(fit_power_law(avalanches(counts.psum(d + 1, counts.N), pct)[0], **kw)["range"])
        if stop_below and out[-1] < CUTOFF:
            break
    return np.array(out)


def bin_job(args):
    """Every avalanche measure and PCA measure of one recording at one bin. dca and dcb are the
    critical dimensions at 50 ms by readings (a) and (b) of [F], held fixed (reading a of [H]); dcH is
    found again at this bin by reading (a) of [F] (reading b of [H])."""
    rec, dt, dca, dcb, label, thresholds = args
    c = Counts(rec, dt)
    lam, V = c.pca()
    N, C = c.N, c.cov
    curve = removal_curve(c, stop_below=True)
    dcH = len(curve) - 1 if curve[-1] < CUTOFF and len(curve) > 1 else np.nan
    base = dict(rec=rec["rec"], label=label, dt=dt)
    pca = dict(base, dcH=dcH, var5=lam[:5].sum() / lam.sum())
    one = np.ones(N)
    cor = lambda a, b: (a @ C @ b) / np.sqrt((a @ C @ a) * (b @ C @ b))
    pca["corr5"] = cor(one, c.weights(1, 5))
    for name, d in (("dca", dca), ("dcH", dcH)):
        if np.isfinite(d):
            d = int(d)
            w = c.weights(1, d)
            var = w @ C @ w
            raw = (C @ w) / np.sqrt(np.diag(C) * var)
            Cr = (V[:, :d] * lam[:d]) @ V[:, :d].T
            reb = (Cr @ w) / np.sqrt(np.diag(Cr).clip(1e-300) * var)
            pca[f"engaged_raw_{name}"], pca[f"engaged_reb_{name}"] = int((raw > 0.2).sum()), int((reb > 0.2).sum())
    pca["N"] = N
    rows = []

    def add(signal, X, pct=THETA, theta=None, tag=None, fits=FITS):
        for r in fit_all(X, pct, theta, fits):
            rows.append(dict(base, signal=signal, pct=pct if tag is None else tag, **r))

    few = ("main", "cont", "ref38")
    add("full", c.X)
    add("PC1-5", c.psum(1, 5))
    add("PC6-N", c.psum(6, N))
    signals = {"dca": dca, "dcb": dcb, "dcH": dcH}
    for name, d in signals.items():
        if np.isfinite(d):
            add(f"PC1-{name}", c.psum(1, int(d)))
            if d < N:
                add(f"PC{name}+1-N", c.psum(int(d) + 1, N), fits=few)
    if thresholds:
        for pct in (2, 4, 6, 10):
            add("full", c.X, pct, fits=few)
        add("full", c.X, theta=0.0, tag="zero count", fits=few)
        add("full", c.X, pct=0, tag="zero percentile", fits=few)
        for pct in (2, 4, 6, 10, 20, 30, 40):
            for name, d in signals.items():
                if np.isfinite(d):
                    add(f"PC1-{name}", c.psum(1, int(d)), pct, fits=few)
    return pca, rows


def run_jobs(func, jobs, workers=4):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(func, jobs))


def dimension_job(rec):
    """Size range after removing PCs 1..d, for every d, and for PCs 1..d kept, at 50 ms and 8%."""
    c = Counts(rec, DT)
    c.pca()
    out = {}
    for name in ("authors", "ref38", "literal"):
        out["removed", name] = removal_curve(c, bounds=name)
        out["kept", name] = np.array([fit_power_law(avalanches(c.psum(1, d))[0], bounds=name)["range"]
                                      for d in range(1, c.N + 1)])
    # the candidate grid of plfit2023.m itself, 10 log-spaced cut-offs per decade
    out["removed", "grid10"] = removal_curve(c, grid=10)
    return out
E
cat > $TMPDIR/w/d5.py <<'E'
import os,sys,time,pickle
os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,'entries/fontenele-2024')
import numpy as np,pandas as pd,crit
recs=pickle.load(open(os.environ['TMPDIR']+'/w/recs.pkl','rb'))
t=time.time(); D=crit.run_jobs(crit.dimension_job,recs); print('dim',time.time()-t)
pickle.dump(D,open(os.environ['TMPDIR']+'/w/D.pkl','wb'))
for r,d in zip(recs,D):
    print(r['rec'],{k[1]:crit.critical_dimension(v) for k,v in d.items() if k[0]=='removed'},'kept min',{k[1]:v.min().round(2) for k,v in d.items() if k[0]=='kept'})
dc=[crit.critical_dimension(d['removed','authors']) for d in D]
t=time.time(); o=crit.bin_job((recs[2],.001,*dc[2],1,True)); print('1ms',time.time()-t)
t=time.time(); o=crit.bin_job((recs[2],.05,*dc[2],50,True)); print('50ms',time.time()-t,o[0])
E
cat > $TMPDIR/w/d6.py <<'E'
import os,sys,time
os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,'entries/fontenele-2024')
import numpy as np,crit,hawkes
net=hawkes.random_network(np.random.default_rng(1),100,.1); rho=hawkes.largest_eigenvalue(net)
C=np.zeros((100,100))
for j in range(100): C[net[1][net[0][j]:net[0][j+1]],j]=.9/rho
A=[];B=[]
f=lambda t,T:(lambda x:np.r_[x.mean(),x.var(),crit.autocorrelation(x,20)[[1,3,10,20]]])(np.histogram(t,np.arange(0,int(T)))[0].astype(float))
for s in range(12):
    st,cl=hawkes.simulate_direct(np.random.default_rng(s),C,.06,300000); k=st>100; A.append(f(st[k]-100,st[-1]-100))
    T=st[-1]-100; t,u=hawkes.simulate(np.random.default_rng(100+s),net,.9,T,mu_total=6.); B.append(f(t,T))
for n,X in (('direct',A),('cluster',B)): X=np.array(X); print(n,X.mean(0).round(3),(X.std(0,ddof=1)/12**.5).round(3))
E
$TMPDIR/w/v/bin/python $TMPDIR/w/d5.py & $TMPDIR/w/v/bin/python $TMPDIR/w/d6.py & wait; date -u
```

```
direct [6.0463e+01 3.6610e+02 7.7900e-01 6.3400e-01 3.0600e-01 1.1000e-01] [3.570e-01 9.972e+00 5.000e-03 7.000e-03 1.300e-02 1.100e-02]
cluster [6.05290e+01 3.66701e+02 7.82000e-01 6.37000e-01 2.99000e-01 1.11000e-01] [3.850e-01 5.001e+00 3.000e-03 5.000e-03 7.000e-03 9.000e-03]
dim 74.57791662216187
0 {'authors': (6, nan), 'ref38': (6, nan), 'literal': (nan, nan), 'grid10': (5, nan)} kept min {'authors': np.float64(3.19), 'ref38': np.float64(3.19), 'literal': np.float64(3.24)}
1 {'authors': (6, nan), 'ref38': (6, nan), 'literal': (nan, nan), 'grid10': (6, nan)} kept min {'authors': np.float64(3.18), 'ref38': np.float64(3.18), 'literal': np.float64(3.23)}
2 {'authors': (17, nan), 'ref38': (17, nan), 'literal': (nan, nan), 'grid10': (16, nan)} kept min {'authors': np.float64(2.32), 'ref38': np.float64(2.32), 'literal': np.float64(2.37)}
3 {'authors': (4, nan), 'ref38': (3, nan), 'literal': (nan, nan), 'grid10': (4, nan)} kept min {'authors': np.float64(1.97), 'ref38': np.float64(2.0), 'literal': np.float64(2.12)}
4 {'authors': (8, nan), 'ref38': (2, nan), 'literal': (nan, nan), 'grid10': (8, nan)} kept min {'authors': np.float64(3.1), 'ref38': np.float64(3.1), 'literal': np.float64(3.3)}
5 {'authors': (1, nan), 'ref38': (2, 126), 'literal': (nan, nan), 'grid10': (1, 126)} kept min {'authors': np.float64(3.07), 'ref38': np.float64(3.07), 'literal': np.float64(3.16)}
6 {'authors': (1, nan), 'ref38': (2, nan), 'literal': (nan, nan), 'grid10': (1, nan)} kept min {'authors': np.float64(1.96), 'ref38': np.float64(2.01), 'literal': np.float64(2.04)}
7 {'authors': (4, nan), 'ref38': (6, nan), 'literal': (nan, nan), 'grid10': (3, nan)} kept min {'authors': np.float64(2.85), 'ref38': np.float64(2.85), 'literal': np.float64(3.1)}
8 {'authors': (1, nan), 'ref38': (1, 92), 'literal': (nan, nan), 'grid10': (1, nan)} kept min {'authors': np.float64(4.55), 'ref38': np.float64(4.55), 'literal': np.float64(4.55)}
9 {'authors': (2, nan), 'ref38': (2, nan), 'literal': (nan, nan), 'grid
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/d7.py <<'E'
import os,sys,time,pickle
os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,'entries/fontenele-2024')
import numpy as np,pandas as pd,crit
W=os.environ['TMPDIR']+'/w/'
recs=pickle.load(open(W+'recs.pkl','rb')); D=pickle.load(open(W+'D.pkl','rb'))
dc=[crit.critical_dimension(d['removed','authors']) for d in D]
isi=[crit.mean_isi(r) for r in recs]; m0=np.mean(isi)
jobs=[]
for ms in crit.DT_MS: jobs+=[(r,ms/1000,*d,("ms",ms),True) for r,d in zip(recs,dc)]
for m in crit.MULT: jobs+=[(r,m*i,*d,("isi",m),False) for r,d,i in zip(recs,dc,isi)]
for m in crit.MULT: jobs+=[(r,m*m0,*d,("mean",m),False) for r,d in zip(recs,dc)]
t=time.time(); o=crit.run_jobs(crit.bin_job,jobs); print(len(jobs),time.time()-t)
pca=pd.DataFrame([x[0] for x in o]); F=pd.DataFrame([y for x in o for y in x[1]])
for q in (pca,F): q.insert(0,'grid',[l[0] for l in q.label]); q['at']=[l[1] for l in q.label]; q.drop(columns='label',inplace=True)
pca.to_pickle(W+'pca.pkl'); F.to_pickle(W+'F.pkl')
pd.set_option('display.width',220,'display.max_columns',40)
print(pca[pca.grid=='ms'].groupby('at').mean().round(3))
g=F[(F.fit=='main')&(F.pct==8)]
for q in ('rS','rT','tau','tau_t'):
  for G in ('ms','isi','mean'):
    print(q,G); print(g[g.grid==G].pivot_table(index='signal',columns='at',values=q).round(2).to_string())
E
time $TMPDIR/w/v/bin/python $TMPDIR/w/d7.py; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/tab.py <<'E'
import sys,io,pypdf,urllib.request
r=pypdf.PdfReader(io.BytesIO(urllib.request.urlopen('https://pmc-oa-opendata.s3.amazonaws.com/PMC11051676.1/sciadv.adj9303_sm.pdf').read()))
for i,im in enumerate(r.pages[10].images): print(im.name,len(im.data)); open(sys.argv[1]+'/pics/t%d.'%i+im.name.split('.')[-1],'wb').write(im.data)
E
$TMPDIR/w/v/bin/python $TMPDIR/w/tab.py $TMPDIR/w; ls -la $TMPDIR/w/pics
```

```
/tmp/claude-1001/w/d7.py:15: Pandas4Warning: The inplace keyword in DataFrame.drop is deprecated and will be removed in a future version (PDEP-8).
See https://pandas.pydata.org/docs/dev/whatsnew/v3.1.0.html#deprecation-inplace for more details.
  for q in (pca,F): q.insert(0,'grid',[l[0] for l in q.label]); q['at']=[l[1] for l in q.label]; q.drop(columns='label',inplace=True)
429 172.98903846740723
Traceback (most recent call last):
  File "/tmp/claude-1001/w/d7.py", line 18, in <module>
    print(pca[pca.grid=='ms'].groupby('at').mean().round(3))
          ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/core/groupby/groupby.py", line 2078, in mean
    return self._cython_agg_general(
           ~~~~~~~~~~~~~~~~~~~~~~~~^
        "mean",
        ^^^^^^^
    ...<4 lines>...
        skipna=skipna,
        ^^^^^^^^^^^^^^
    )
    ^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/core/groupby/groupby.py", line 1587, in _cython_agg_general
    new_mgr = data.grouped_reduce(array_func)
[... 40 more lines not kept]
```

```
Im0.jpg 1726076
total 2732
drwxr-xr-x 2 runner runner    4096 Dec 26 07:55 .
drwxr-xr-x 4 runner runner    4096 Dec 26 07:55 ..
-rw-r--r-- 1 runner runner  301449 Dec 26 07:46 f1.jpg
-rw-r--r-- 1 runner runner  246046 Dec 26 07:46 f2.jpg
-rw-r--r-- 1 runner runner  266669 Dec 26 07:46 f3.jpg
-rw-r--r-- 1 runner runner  234345 Dec 26 07:46 f4.jpg
-rw-r--r-- 1 runner runner 1726076 Dec 26 07:55 t0.jpg
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/s1.py <<'E'
import os,pandas as pd
W=os.environ['TMPDIR']+'/w/'; pca=pd.read_pickle(W+'pca.pkl');F=pd.read_pickle(W+'F.pkl')
pd.set_option('display.width',220,'display.max_columns',40)
print(pca[pca.grid=='ms'].drop(columns='grid').groupby('at').mean().round(3).to_string())
g=F[(F.fit=='main')&(F.pct.astype(str).isin(['8.0','8']))]
print(F.pct.astype(str).unique())
for q in ('rS','rT','tau','tau_t','n'):
  for G in ('ms','isi','mean'):
    print(q,G); print(g[g.grid==G].pivot_table(index='signal',columns='at',values=q).round(2).to_string())
h=F[(F.grid=='ms')&(F.fit=='main')&F.signal.isin(['full','PC1-dca'])]; h=h.assign(p=h.pct.astype(str))
for q in ('rS','rT'): print(q);print(h.pivot_table(index=['signal','p'],columns='at',values=q).round(2).to_string())
E
$TMPDIR/w/v/bin/python $TMPDIR/w/s1.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/pics/t0.jpg"
}
```

```
rec     dt     dcH   var5  corr5  engaged_raw_dca  engaged_reb_dca  engaged_raw_dcH  engaged_reb_dcH        N
at                                                                                                                  
1.0    5.0  0.001   7.000  0.236  0.520            5.273           83.273            7.500           78.500  113.727
2.0    5.0  0.002   8.333  0.236  0.566            5.545           90.000           10.000          105.500  113.727
3.0    5.0  0.003   5.125  0.236  0.608            6.091           90.909            6.875          105.500  113.727
5.0    5.0  0.005   3.700  0.236  0.667            6.909           92.909            6.300           98.500  113.727
7.0    5.0  0.007   2.400  0.238  0.710            7.455           93.182            6.400           98.000  113.727
10.0   5.0  0.010   1.800  0.241  0.758            8.909           93.364            7.500           98.800  113.727
15.0   5.0  0.015   2.273  0.248  0.804           10.636           93.818            9.818           96.091  113.727
20.0   5.0  0.020   2.091  0.255  0.828           13.000           92.636           11.455           96.000  113.727
30.0   5.0  0.030   3.000  0.270  0.867           16.182           92.909           15.000           95.727  113.727
50.0   5.0  0.050   4.909  0.298  0.907           20.455           93.273           20.455           93.273  113.727
100.0  5.0  0.100  12.909  0.353  0.940           28.091           92.364           29.273           88.273  113.727
200.0  5.0  0.200  11.909  0.420  0.956           36.364           90.818           37.636           88.273  113.727
500.0  5.0  0.500   8.727  0.518  0.969           45.455           89.091           45.909           88.455  113.727
<StringArray>
['8.0', '2', '4', '6', '10', 'zero count', 'zero percentile', '20', '30', '40']
Length: 10, dtype: str
rS ms
at         1.0    2.0    3.0    5.0    7.0    10.0   15.0   20.0   30.0   50.0   100.0  200.0  500.0
[... 184 more lines not kept]
```

Result: no output.

## Prompt

[Image: original 2889x1846, displayed at 2000x1278. Multiply coordinates by 1.44 to map to original image.]

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w/nb; cat > $TMPDIR/w/nb/exp.py <<'E'
# %% [markdown]
# @@HEADER@@
# %%
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"     # many small eigenproblems, run in 4 processes
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import crit

pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
started = time.time()
files = crit.list_files()
recs = crit.load_all()
R = len(recs)
print(f"{crit.DATASET}: {len(files)} files, {R} recordings loaded in {time.time() - started:.0f} s")
# %% [markdown]
# ## Data check
# %% tags=["sanity"]
isi = np.array([crit.mean_isi(r) for r in recs])
info = pd.DataFrame([dict(rec=r["rec"], units=len(r["ids"]), spikes=len(r["ts"]), minutes=r["T"] / 60,
    first_s=r["ts"][0], sorted=bool((np.diff(r["ts"]) >= 0).all()), mean_Hz=len(r["ts"]) / len(r["ids"]) / r["T"],
    ISI_ms=1000 * i, wheel_n=len(r["ws"]), wheel_Hz=1 / np.median(np.diff(r["wt"])), wheel_min=r["ws"].min(),
    wheel_max=r["ws"].max(), running=(r["ws"] > 0.15 * r["ws"].max()).mean()) for r, i in zip(recs, isi)])
print(info.round(3).to_string(index=False))
grid = max(np.abs(r["ts"] * 30000 - np.round(r["ts"] * 30000)).max() for r in recs)
print(f"\nunits in all: {info.units.sum()}; spike times are multiples of 1/30000 s to within {grid:.1e} samples (30 kHz, as in the paper)")
print("missing values:", sum(int(np.isnan(r["ts"]).sum() + np.isnan(r["ws"]).sum()) for r in recs))
worst = 0
for a in range(R):
    for b in range(a):
        x, y = (np.unique(np.round(recs[k]["ts"] * 30000)) for k in (a, b))
        n = min(len(x), len(y))
        chance = len(x) * len(y) / (30000 * max(recs[a]["T"], recs[b]["T"])) / n
        worst = max(worst, len(np.intersect1d(x, y)) / n / chance)
print(f"recordings deposited twice: none; spike times shared by two recordings are at most {worst:.2f} times the chance number")
print("\nMD5 of the files read (checked on reading):")
print("\n".join(f"  {k}  {v[2]}" for k, v in sorted(files.items())))
# %% [markdown]
# The README's description (unit id and time in seconds; wheel speed at 8 Hz) agrees with the values. The
# wheel speed has no unit, which no claim needs, as each uses it relative to its maximum or in a correlation.
#
# Do wheel speed and spikes share a clock? The correlation of wheel speed with the population count, both in 0.125 s
# bins, is compared with the same correlation at shifts of 30 to 600 s.
# %% tags=["finding-wheel-ends-early"]
for r in recs:
    x = crit.Counts(r, 0.125).X
    m = min(len(x), len(r["ws"]))
    cc = lambda k: np.corrcoef(r["ws"][:m - k], x[k:m])[0, 1] if k >= 0 else np.corrcoef(r["ws"][-k:m], x[:m + k])[0, 1]
    near = np.array([cc(k) for k in range(-24, 25)])
    far = np.array([cc(k) for k in np.r_[-4800:-239:40, 240:4801:40]])
    k = np.argmax(np.abs(near))
    print(f"rec {r['rec']:2d}: wheel ends {r['T'] - r['wt'][-1]:.2f} s before the last spike; r at 0 = {near[24]:+.3f}, largest within 3 s "
          f"{near[k]:+.3f} at {(k - 24) / 8:+.2f} s; 95% of |r| at far shifts below {np.quantile(np.abs(far), .95):.3f}"
          f"{'  aligned' if abs(near[k]) > np.quantile(np.abs(far), .95) else '  not established'}")
# %% [markdown]
# ### Problems in the data
# %% tags=["finding-recordings-missing"]
print("files:", sorted(files))
print(f"recordings: {R} (paper: 19); most units in one: {info.units.max()} (paper: 247); a recording with 208 units, "
      f"the example of Figure 1: {bool((info.units == 208).any())}; analysis code files: {[f for f in files if f.endswith(('.py', '.m', '.ipynb'))]}")
print("README.txt:", crit.read_bytes(files, "README.txt").decode().strip())
# %% tags=["finding-unit-selection"]
count = np.concatenate([np.bincount(r["unit"]) for r in recs])
rate = np.concatenate([np.bincount(r["unit"]) / r["T"] for r in recs])
print(f"{len(rate)} units; highest rate {rate.max():.4f} Hz; fewest spikes {count.min()}")
print("units per 1 Hz bin from 0:", np.histogram(rate, np.arange(0, 13))[0])
print("fewest spikes per recording:", [int(np.bincount(r["unit"]).min()) for r in recs])
print("highest rate per recording:", [round(float((np.bincount(r["unit"]) / r["T"]).max()), 2) for r in recs])
# %% tags=["finding-duplicate-units"]
def shared(rec, tol=0.0005):
    """Pairs of units for which over half of the smaller unit's spikes have a spike of the other
    within 0.5 ms."""
    n, tr = len(rec["ids"]), None
    tr = [rec["ts"][rec["unit"] == u] for u in range(n)]
    Z = crit.Counts(rec, 0.002).Z
    Z.data[:] = 1
    near = (Z.T @ Z).toarray()                      # candidates by coincidence in 2 ms bins
    out = []
    for a in range(n):
        for b in range(a):
            s, l = (a, b) if len(tr[a]) <= len(tr[b]) else (b, a)
            if near[a, b] > 0.2 * len(tr[s]):
                i = np.searchsorted(tr[l], tr[s]).clip(1, len(tr[l]) - 1)
                d = np.minimum(np.abs(tr[l][i] - tr[s]), np.abs(tr[s] - tr[l][i - 1]))
                f = (d <= tol).mean()
                if f > 0.5:
                    out.append((s, l, f, len(tr[s]), 2 * tol * len(tr[l]) / rec["T"]))
    return out

dup = [shared(r) for r in recs]
for r, d in zip(recs, dup):
    print(f"rec {r['rec']:2d}: {len(d)} pairs", "; ".join(f"unit {r['ids'][s]:.0f} in {r['ids'][l]:.0f}: {f:.0%} of {k} spikes (chance {c:.1%})"
                                                         for s, l, f, k, c in sorted(d, key=lambda q: -q[2])[:4]))
print("pairs in all:", sum(map(len, dup)))
# %% [markdown]
# ## The power-law fit
# The claims rest on the fit of [D]. The checks here use synthetic data and one recording.
# %%
rng = np.random.default_rng(crit.seeds("fig1ef-power-law-avalanches")[0])
u = rng.random(5000)
pl = (1 - u * (1 - 1000**-0.5))**-2.0                         # tau = 1.5 over 3 decades
k = np.arange(1, 1001)
disc = rng.choice(k, 5000, p=k**-1.8 / (k**-1.8).sum()).astype(float)
expo = rng.exponential(100, 5000)
for name in crit.BOUNDS:
    a, b, c = crit.fit_power_law(pl, bounds=name), crit.fit_power_law(disc, True, bounds=name), crit.fit_power_law(expo, bounds=name)
    print(f"{name:8s} power law (tau 1.5, 3 decades): {a['range']:.2f} decades, tau {a['tau']:.2f} | discrete (tau 1.8, 3 decades): "
          f"{b['range']:.2f}, {b['tau']:.2f} | exponential: {c['range']:.2f}, {c['tau']:.2f}")
small = crit.Counts(recs[8], crit.DT)
diffs = []
for first in (1, 2, 6):
    s = crit.avalanches(small.psum(first, small.N))[0]
    s = s[:1500]
    diffs.append(crit.fit_power_law(s, grid=None)["range"] - crit.fit_power_law(s)["range"])
print("all pairs of observed sizes against the grid of 40 per decade (rec 8, first 1500 avalanches, PCs 1, 2 and 6 to N): range differs by",
      np.round(diffs, 3))
V = np.linalg.eigh(np.cov(small.Z.toarray().T))[0][::-1]
print("PCA eigenvalues against numpy's covariance of the dense counts, largest difference:", f"{np.abs(V - small.pca()[0]).max():.1e}")
w = small.weights(1, 5); Vk = small.pca()[1][:, :5]
print("population sum of Z V V' made in full against the weights used here:", f"{np.abs((small.Z.toarray() @ Vk @ Vk.T).sum(1) - small.project(w)).max():.1e}")
# %% [markdown]
# @@FITNOTE@@
# %% [markdown]
# ## Computation for all recordings
# %%
t0 = time.time()
D = crit.run_jobs(crit.dimension_job, recs)
removed = {n: [d["removed", n] for d in D] for n in ("authors", "ref38", "literal", "grid10")}
kept = {n: [d["kept", n] for d in D] for n in ("authors", "ref38", "literal")}
dc = np.array([crit.critical_dimension(c) for c in removed["authors"]])
print(f"critical dimensions in {time.time() - t0:.0f} s")
jobs = [(r, ms / 1000, *d, ("ms", ms), True) for ms in crit.DT_MS for r, d in zip(recs, dc)]
jobs += [(r, m * i, *d, ("isi", m), False) for m in crit.MULT for r, d, i in zip(recs, dc, isi)]
jobs += [(r, m * isi.mean(), *d, ("mean isi", m), False) for m in crit.MULT for r, d in zip(recs, dc)]
t0 = time.time()
out = crit.run_jobs(crit.bin_job, jobs)
P, F = pd.DataFrame([o[0] for o in out]), pd.DataFrame([row for o in out for row in o[1]])
for q in (P, F):
    q["grid"], q["at"] = [l[0] for l in q.label], [l[1] for l in q.label]
F["pct"] = [str(p) if isinstance(p, str) else f"{p:g}" for p in F.pct]
print(f"{len(jobs)} recording and bin pairs in {time.time() - t0:.0f} s; {len(F)} fits of a size and a duration distribution")

def table(q, signal, grid="ms", fit="main", pct="8"):
    """Recordings by bins, for one measure."""
    s = F[(F.grid == grid) & (F.fit == fit) & (F.pct == pct) & (F.signal == signal)]
    return s.pivot(index="rec", columns="at", values=q).reindex(range(R))

def corr_through(C, a, b):
    return (a @ C @ b) / np.sqrt((a @ C @ a) * (b @ C @ b))

c50 = [crit.Counts(r, crit.DT) for r in recs]
dca = dc[:, 0]
print("dc by reading (a):", dca, " by reading (b):", dc[:, 1])
# %% [markdown]
# ## recordings-and-units
# > @@S:recordings-and-units@@
# %% tags=["claim:recordings-and-units"]
print(f"recordings {R} (19); largest number of units {info.units.max()} (247); mean units {info.units.mean():.1f} "
      f"(148 for single and multi-units together, 133.2 to 162.8); mean duration {info.minutes.mean():.1f} min (44, 39.6 to 48.4)")
print("mice and the split of single and multi-units: the files have no label for either; columns are", list(pd.read_csv(__import__('io').BytesIO(crit.read_bytes(files, 'SPK_Rec_10.csv')), nrows=1).columns))
print("units per recording:", info.units.tolist())
print("minutes per recording:", info.minutes.round(1).tolist())
# %% [markdown]
# @@R:recordings-and-units@@
# %% [markdown]
# ## mean-firing-rate
# > @@S:mean-firing-rate@@
# %% tags=["claim:mean-firing-rate"]
per = [np.bincount(r["unit"]) / r["T"] for r in recs]
print(f"(a) all units pooled: {np.concatenate(per).mean():.2f} Hz; (b) mean of recording means: {np.mean([p.mean() for p in per]):.2f} Hz (2.7 to 3.3 expected)")
print("recording means:", [round(float(p.mean()), 2) for p in per])
print(f"mean <ISI> {1000 * isi.mean():.2f} ms, per recording", np.round(1000 * isi, 2))
# %% [markdown]
# @@R:mean-firing-rate@@
# %% [markdown]
# ## fig1c-pcs-for-95-percent
# > @@S:fig1c-pcs-for-95-percent@@
# %% tags=["claim:fig1c-pcs-for-95-percent"]
def n95(c):
    lam = c.pca()[0]
    return 100 * (np.searchsorted(np.cumsum(lam) / lam.sum(), 0.95) + 1) / c.N
share = np.array([n95(c) for c in c50])
print(f"PCs for 95% of the variance: mean {share.mean():.1f}% of N, SD {share.std(ddof=1):.1f} (40.5 to 49.5 expected)")
print("per recording:", share.round(1))
# %% [markdown]
# @@R:fig1c-pcs-for-95-percent@@
# %% [markdown]
# ## fig1ef-power-law-avalanches
# > @@S:fig1ef-power-law-avalanches@@
# %% tags=["claim:fig1ef-power-law-avalanches"]
print("range in decades at 50 ms and 8%, full population sum; count of recordings at 1.5 or more")
rows = {}
for fit in crit.FITS:
    s, t = table("rS", "full", fit=fit)[50], table("rT", "full", fit=fit)[50]
    rows[fit] = dict(size=s.mean(), duration=t.mean(), size_ok=(s >= 1.5).sum(), duration_ok=(t >= 1.5).sum(), both_ok=((s >= 1.5) & (t >= 1.5)).sum())
print(pd.DataFrame(rows).T.round(2).to_string())
s50 = F[(F.grid == "ms") & (F["at"] == 50) & (F.pct == "8") & (F.fit == "main")]
print("\nper recording, main fit (n avalanches; ranges; exponents; avalanches in the fits):")
print(s50[s50.signal == "full"][["rec", "n", "rS", "tau", "nS", "rT", "tau_t", "nT"]].round(2).to_string(index=False))

fig, ax = plt.subplots(1, 2, figsize=(9, 3.6))
for c in c50:
    S, T = crit.avalanches(c.X)
    for a, x in zip(ax, (S, T)):
        e = np.logspace(0, np.log10(x.max() + 1), 25)
        h = np.histogram(x, e)[0] / np.diff(e) / len(x)
        a.loglog(np.sqrt(e[1:] * e[:-1])[h > 0], h[h > 0], ".-", lw=.6, ms=3, color="tab:purple", alpha=.5)
ax[0].set(xlabel="avalanche size", ylabel="density", title="sizes, one line per recording"); ax[1].set(xlabel="duration (bins of 50 ms)", title="durations")
plt.tight_layout(); plt.show()
# %% [markdown]
# @@R:fig1ef-power-law-avalanches@@
# %% [markdown]
# ## fig1g-crackling-noise
# > @@S:fig1g-crackling-noise@@
# %% tags=["claim:fig1g-crackling-noise"]
def scaling(signal, grid="ms", fit="main", slope="one", pct="8"):
    """Measured and predicted exponents, recordings by bins."""
    tau, tau_t, k = (table(q, signal, grid, fit, pct) for q in ("tau", "tau_t", slope))
    p, pt = crit.predicted(tau, tau_t, k)
    return tau, tau_t, p, pt, k
for fit in crit.FITS:
    for slope, text in (("one", "(a) single avalanches"), ("avg", "(b) mean size per duration")):
        tau, tau_t, p, pt, k = (x[50] for x in scaling("full", fit=fit, slope=slope))
        e, et = abs(p.mean() - tau.mean()) / tau.mean(), abs(pt.mean() - tau_t.mean()) / tau_t.mean()
        print(f"{fit:8s}{text:27s} tau {tau.mean():.2f} predicted {p.mean():.2f} ({e:.0%}); tau_t {tau_t.mean():.2f} predicted {pt.mean():.2f} ({et:.0%}); within 15%: {int(e <= .15) + int(et <= .15)} of 2")
tau, tau_t, p, pt, k = (x[50] for x in scaling("full"))
print("\nper recording (main fit, slope a):")
print(pd.DataFrame(dict(tau=tau, tau_pred=p, tau_t=tau_t, tau_t_pred=pt, slope=k, ratio=(tau_t - 1) / (tau - 1))).round(2).to_string())
# %% [markdown]
# @@R:fig1g-crackling-noise@@
# %% [markdown]
# ## fig1ei-five-pcs-keep-criticality
# > @@S:fig1ei-five-pcs-keep-criticality@@
# %% tags=["claim:fig1ei-five-pcs-keep-criticality"]
for fit in crit.FITS:
    s, t = table("rS", "PC1-5", fit=fit)[50], table("rT", "PC1-5", fit=fit)[50]
    ok = (s >= 1.5) & (t >= 1.5)
    for slope in ("one", "avg"):
        tau, tau_t, p, pt, k = (x[50] for x in scaling("PC1-5", fit=fit, slope=slope))
        ratio = (tau_t - 1) / (tau - 1)
        law = (abs(ratio - k) / k <= 0.10)
        print(f"{fit:8s}slope {slope}: both ranges at 1.5 or more in {ok.sum()} of {R}; and ratio within 10% of the slope in {(ok & law).sum()} of {R}")
tau, tau_t, p, pt, k = (x[50] for x in scaling("PC1-5"))
print(pd.DataFrame(dict(rS=table("rS", "PC1-5")[50], rT=table("rT", "PC1-5")[50], tau=tau, tau_pred=p, tau_t=tau_t, tau_t_pred=pt, slope=k, ratio=(tau_t - 1) / (tau - 1))).round(2).to_string())
print(f"mean exponents: tau {tau.mean():.2f} predicted {p.mean():.2f}; tau_t {tau_t.mean():.2f} predicted {pt.mean():.2f}")
# %% [markdown]
# @@R:fig1ei-five-pcs-keep-criticality@@
# %% [markdown]
# ## fig1ef-rest-not-power-law
# > @@S:fig1ef-rest-not-power-law@@
# %% tags=["claim:fig1ef-rest-not-power-law"]
for fit in crit.FITS:
    s, t = table("rS", "PC6-N", fit=fit)[50], table("rT", "PC6-N", fit=fit)[50]
    print(f"{fit:8s}PCs 6 to N: size range mean {s.mean():.2f}, below 1.5 in {(s < 1.5).sum()} of {R}; duration {t.mean():.2f}, below in {(t < 1.5).sum()}; both below in {((s < 1.5) & (t < 1.5)).sum()}")
g10 = np.array([x[5] for x in removed["grid10"]])
print("size ranges, main fit:", table("rS", "PC6-N")[50].round(2).tolist())
print(f"size ranges with the cut-offs of plfit2023.m, 10 per decade: {g10.round(2).tolist()}, below 1.5 in {(g10 < 1.5).sum()}")
print("full population sum, same recordings:", table("rS", "full")[50].round(2).tolist())
# %% [markdown]
# @@R:fig1ef-rest-not-power-law@@
# %% [markdown]
# ## fig1j-first-pcs-carry-power-law
# > @@S:fig1j-first-pcs-carry-power-law@@
# %% tags=["claim:fig1j-first-pcs-carry-power-law"]
for name in ("authors", "ref38", "literal"):
    k = np.array([x.min() for x in kept[name]])
    below = np.array([bool((x[1:14] < 1.5).any()) for x in removed[name]])
    print(f"{name:8s}PCs 1 to d at 1.5 or more for every d in {(k >= 1.5).sum()} of {R} (lowest {k.min():.2f}); PCs d+1 to N below 1.5 by d = 13 in {below.sum()} of {R}")
print("\nmain fit, size range after removing d PCs:")
print(pd.DataFrame({d: [x[d] for x in removed["authors"]] for d in (0, 1, 2, 3, 4, 5, 6, 8, 10, 13, 20, 40)}).round(2).to_string())
print("\nshare of all d from 1 to N/2 with a range below 1.5 after removal:", [round(float((x[1:len(x) // 2] < 1.5).mean()), 2) for x in removed["authors"]])
fig, ax = plt.subplots(2, 6, figsize=(14, 4.6), sharey=True)
for i, a in enumerate(ax.flat[:R]):
    a.plot(np.arange(1, len(kept["authors"][i]) + 1), kept["authors"][i], ".", ms=3, color="tab:red")
    a.plot(np.arange(len(removed["authors"][i])), removed["authors"][i], ".", ms=3, color="tab:blue"); a.axhline(1.5, ls="--", c="k", lw=.7); a.set_title(f"rec {i}", fontsize=9)
ax.flat[-1].axis("off"); ax[1, 0].set(xlabel="cutoff dimension", ylabel="size range (dec)"); plt.tight_layout(); plt.show()
print(f"plotted ranges run from {min(min(x.min() for x in kept['authors']), min(x.min() for x in removed['authors'])):.2f} to {max(x.max() for x in kept['authors']):.2f}")
# %% [markdown]
# @@R:fig1j-first-pcs-carry-power-law@@
# %% [markdown]
# ## fig1k-critical-dimension
# > @@S:fig1k-critical-dimension@@
# %% tags=["claim:fig1k-critical-dimension"]
for name in ("authors", "ref38", "literal", "grid10"):
    d = np.array([crit.critical_dimension(x) for x in removed[name]])
    for j, lab in enumerate("ab"):
        v = d[:, j][np.isfinite(d[:, j])]
        print(f"{name:8s}reading ({lab}): dc {d[:, j]}; defined in {len(v)}" + (f"; largest {v.max():.0f} (11.7 to 14.3 expected), above 3 in {(v > 3).sum()} of {len(v)}, median {np.median(v):.0f}" if len(v) else ""))
half = [crit.critical_dimension(x[:len(x) // 2]) for x in removed["authors"]]
print("reading (b) looked for only up to N/2 PCs removed (Figure 1J plots about that far):", [h[1] for h in half])
keepers = [np.setdiff1d(np.arange(len(r["ids"])), [s for s, *_ in d]) for r, d in zip(recs, dup)]
nodup = [crit.Counts(r, crit.DT, units=k) for r, k in zip(recs, keepers)]
d2 = [crit.critical_dimension(crit.removal_curve(c, 40, stop_below=True))[0] for c in nodup]
print(f"without the smaller unit of each duplicate pair: dc {d2}, above 3 in {sum(x > 3 for x in d2)}; PCs for 95% {np.mean([n95(c) for c in nodup]):.1f}%; "
      f"size range of the full sum {np.mean([crit.analyse(c.X, durations=False)['S']['range'] for c in nodup]):.2f}")
for cut in (1.3, 1.4, 1.6, 1.7):
    first = [int(np.argmax(x < cut)) if (x < cut).any() else np.nan for x in removed["authors"]]
    print(f"cut-off {cut}: first d below {first}, above 3 in {sum(f > 3 for f in first)}")
# %% [markdown]
# @@R:fig1k-critical-dimension@@
# %% [markdown]
# ## figs1-subspace-stable
# > @@S:figs1-subspace-stable@@
# %% tags=["claim:figs1-subspace-stable"]
def halves(rec, dt, d):
    """Correlation of the second half's population sums rebuilt with its own PCs and the first half's."""
    A, B = crit.Counts(rec, dt, 0, rec["T"] / 2), crit.Counts(rec, dt, rec["T"] / 2)
    return corr_through(B.cov, B.weights(1, d), B.weights(1, d, V=A.pca()[1]))
def dc_of(c):
    x = crit.removal_curve(c, stop_below=True)
    return len(x) - 1 if len(x) > 1 and x[-1] < 1.5 else np.nan
stab = {}
for ms in (50, 500):
    dB = [dc_of(crit.Counts(r, ms / 1000, r["T"] / 2)) for r in recs]
    for lab, dd in (("(c) dc of the whole recording", dca), ("(d) dc of the second half", dB)):
        v = np.array([halves(r, ms / 1000, int(d)) if np.isfinite(d) else np.nan for r, d in zip(recs, dd)])
        stab[ms, lab[:3]] = v
        print(f"{ms} ms, {lab}: above 0.9 in {(v > .9).sum()} of {np.isfinite(v).sum()} (nearly every: 10 of 11); median {np.nanmedian(v):.3f}; {v.round(2)}; dc {list(dd)}")
# %% [markdown]
# @@R:figs1-subspace-stable@@
# %% [markdown]
# ## figs1-stability-needs-coarse-graining
# > @@S:figs1-stability-needs-coarse-graining@@
# %% tags=["claim:figs1-stability-needs-coarse-graining"]
dH = P[(P.grid == "ms") & (P["at"] == 5)].set_index("rec").dcH.reindex(range(R)).to_numpy()
for lab, dd in (("(a) dc held at its 50 ms value", dca), ("(b) dc found again at 5 ms", dH)):
    v = np.array([halves(r, 0.005, int(d)) if np.isfinite(d) else np.nan for r, d in zip(recs, dd)])
    print(f"5 ms, {lab}: median {np.nanmedian(v):.3f}, below 0.9 in {(v < .9).sum()} of {np.isfinite(v).sum()}; {v.round(2)}")
print(f"medians at 50 and 500 ms, dc of the whole recording: {np.median(stab[50, '(c)']):.3f}, {np.median(stab[500, '(c)']):.3f}")
# %% [markdown]
# @@R:figs1-stability-needs-coarse-graining@@
# %% [markdown]
# ## cv-spike-count-range
# > @@S:cv-spike-count-range@@
# %% tags=["claim:cv-spike-count-range"]
def summarise(W, lo, hi):
    """Minimum and maximum over (all) windows, recording means, and the mean over recordings at each time."""
    L = min(map(len, W))
    for lab, v in (("all windows", np.concatenate(W)), ("each recording's mean", np.array([w.mean() for w in W])),
                   ("mean over recordings at each time", np.mean([w[:L] for w in W], 0))):
        print(f"  {lab:34s} {v.min():.3f} to {v.max():.3f}; inside {lo:.3f} to {hi:.3f}: {bool(v.min() >= lo and v.max() <= hi)} ({((v >= lo) & (v <= hi)).mean():.0%} of values)")
def sliding_cv(x, w, step):
    a, b = np.r_[0, np.cumsum(x)], np.r_[0, np.cumsum(x * x)]
    i = np.arange(0, len(x) - w + 1, step)
    m = (a[i + w] - a[i]) / w
    return np.sqrt(((b[i + w] - b[i]) / w - m * m).clip(0)) / m
cvsc = [sliding_cv(c.X, 200, 20) for c in c50]
print("CV of the population count, 50 ms bins, 10 s windows every 1 s (expected 0.35 to 0.55)"); summarise(cvsc, 0.315, 0.605)
print("recording means:", [round(float(w.mean()), 2) for w in cvsc])
# %% [markdown]
# @@R:cv-spike-count-range@@
# %% [markdown]
# ## cv-isi-range
# > @@S:cv-isi-range@@
# %% tags=["claim:cv-isi-range"]
def isi_windows(rec, per_unit):
    """CV of the intervals that lie wholly in each 10 s window, every 1 s."""
    if per_unit:
        o = np.lexsort((rec["ts"], rec["unit"]))
        t, u = rec["ts"][o], rec["unit"][o]
        same = np.diff(u) == 0
        a, d = t[:-1][same], np.diff(t)[same]
    else:
        a, d = rec["ts"][:-1], np.diff(rec["ts"])
    o = np.argsort(a, kind="stable")
    a, d, end = a[o], d[o], (a + d)[o]
    out = []
    for s in np.arange(0, rec["T"] - 10, 1.0):
        i, j = np.searchsorted(a, [s, s + 10])
        x = d[i:j][end[i:j] <= s + 10]
        out.append(x.std() / x.mean())
    return np.array(out)
for lab, pu in (("(a) merged spike train of all units", False), ("(b) each unit's own intervals, pooled", True)):
    W = [isi_windows(r, pu) for r in recs]
    print(lab, "(expected 1.05 to 1.25)"); summarise(W, 0.945, 1.375)
    print("  recording means:", [round(float(w.mean()), 2) for w in W])
# %% [markdown]
# @@R:cv-isi-range@@
# %% [markdown]
# ## figs2-unrelated-to-running
# > @@S:figs2-unrelated-to-running@@
# %% tags=["claim:figs2-unrelated-to-running"]
run = info.running.to_numpy()
print("fraction of time running:", run.round(2))
for fit in ("main", "cont", "ref38"):
    print(fit)
    for q, lab in (("rS", "size range"), ("rT", "duration range"), ("tau", "tau"), ("tau_t", "tau_t")):
        y = table(q, "PC1-dca", fit=fit)[50].to_numpy()
        r_, p_ = stats.pearsonr(run, y)
        lo, hi = stats.pearsonr(run, y).confidence_interval(0.95)
        print(f"  {lab:15s} r = {r_:+.2f} (95% interval {lo:+.2f} to {hi:+.2f}), p = {p_:.3f}, below 0.0125: {bool(p_ < .0125)}; {np.round(y, 2)}")
# %% [markdown]
# @@R:figs2-unrelated-to-running@@
# %% [markdown]
# ## figs3-discard-20-percent, figs3-discard-half
# > @@S:figs3-discard-20-percent@@
#
# > @@S:figs3-discard-half@@
# %%
def subset_corr(c, d, keep):
    """Correlation of the critical population sum with that rebuilt from PCs 1..d of the units kept."""
    lam, V = np.linalg.eigh(c.cov[np.ix_(keep, keep)])
    v = V[:, ::-1][:, :d]
    w = np.zeros(c.N)
    w[keep] = v @ v.sum(0)
    return corr_through(c.cov, c.weights(1, d), w)
def random_subsets(claim, frac):
    """Mean over 100 subsets per recording, for each of the five seeds."""
    out = []
    for s in crit.seeds(claim):
        rng = np.random.default_rng(s)
        out.append([np.mean([subset_corr(c, int(d), np.sort(rng.permutation(c.N)[int(round(frac * c.N)):])) for _ in range(100)])
                    for c, d in zip(c50, dca)])
    return np.array(out)
# %% tags=["claim:figs3-discard-20-percent"]
v20 = random_subsets("figs3-discard-20-percent", 0.2)
print("20% dropped, mean correlation per recording:", v20[0].round(3))
print(f"above 0.9: {(v20 > .9).sum(1)} of {R} under the five seeds (18 of 19 with tolerance 1.8 is 85% or more, so 10 of 11)")
# %% [markdown]
# @@R:figs3-discard-20-percent@@
# %% tags=["claim:figs3-discard-half"]
v50 = random_subsets("figs3-discard-half", 0.5)
v80 = random_subsets("figs3-discard-half", 0.8)
print("half dropped, per recording:", v50[0].round(3), "mean", v50.mean(1).round(3), "under the five seeds (above 0.8 expected)")
print("80% dropped, per recording:", v80[0].round(3), "mean", v80.mean(1).round(3))
# %% [markdown]
# @@R:figs3-discard-half@@
# %% [markdown]
# ## figs3-discard-top-loadings
# > @@S:figs3-discard-top-loadings@@
# %% tags=["claim:figs3-discard-top-loadings"]
for rank in ("absolute", "signed"):
    for rnd, f in (("down", np.floor), ("up", np.ceil)):
        v, k = [], []
        for c, d in zip(c50, dca):
            V = c.pca()[1][:, :int(d)]
            V = np.abs(V) if rank == "absolute" else V * np.where(V.sum(0) >= 0, 1, -1)
            top = np.unique(np.argsort(-V, axis=0)[:int(f(0.02 * c.N))])
            v.append(subset_corr(c, int(d), np.setdiff1d(np.arange(c.N), top)))
            k.append(len(top))
        print(f"{rank} loadings, 2% rounded {rnd}: mean {np.mean(v):.3f}; per recording {np.round(v, 2)}; units dropped {k}")
# %% [markdown]
# @@R:figs3-discard-top-loadings@@
# %% [markdown]
# ## fig2a-variance-first-five-pcs
# > @@S:fig2a-variance-first-five-pcs@@
# %% tags=["claim:fig2a-variance-first-five-pcs"]
pm = P[P.grid == "ms"]
var5 = pm.pivot(index="rec", columns="at", values="var5")
m = 100 * var5.mean()
print("variance explained by PCs 1 to 5, mean over recordings (%):"); print(m.round(1).to_string())
up = (m[500] - m[10]) / np.log10(50); low = (m[10] - m[3]) / np.log10(10 / 3)
print(f"rise per decade of the bin: 10 to 500 ms {up:.1f} points, 3 to 10 ms {low:.1f}; higher at 500 than at 10 ms in {(var5[500] > var5[10]).sum()} of {R} recordings")
# %% [markdown]
# @@R:fig2a-variance-first-five-pcs@@
# %% [markdown]
# ## fig2b-engaged-neurons
# > @@S:fig2b-engaged-neurons@@
# %% tags=["claim:fig2b-engaged-neurons"]
for col, lab in (("engaged_raw_dca", "(a) original counts, dc fixed"), ("engaged_raw_dcH", "(a) original counts, dc found at each bin"),
                 ("engaged_reb_dca", "(b) rebuilt counts, dc fixed"), ("engaged_reb_dcH", "(b) rebuilt counts, dc found at each bin")):
    x = pm.pivot(index="rec", columns="at", values=col); f = 100 * x.div(info.units, axis=0)
    a, s = x.mean(), f.mean()
    print(f"{lab:42s} mean units at 3, 10, 50, 500 ms: {a[3]:.1f}, {a[10]:.1f}, {a[50]:.1f}, {a[500]:.1f}; share {s[3]:.1f}%, {s[10]:.1f}%, {s[50]:.1f}%, {s[500]:.1f}%; "
          f"rises: {bool(a[500] > a[50] > a[3])}; 20% or more at 500: {bool(s[500] >= 20)}; under 10% at 3: {bool(s[3] < 10)}; recordings with a dc at 3 ms: {x[3].notna().sum()}")
# %% [markdown]
# @@R:fig2b-engaged-neurons@@
# %% [markdown]
# ## fig2c-correlation-with-population-sum
# > @@S:fig2c-correlation-with-population-sum@@
# %% tags=["claim:fig2c-correlation-with-population-sum"]
x = pm.pivot(index="rec", columns="at", values="corr5")
print("correlation of the full sum with that of PCs 1 to 5, mean over recordings:"); print(x.mean().round(3).to_string())
print("per recording at 1, 10, 50 ms:\n", x[[1, 10, 50]].T.round(2).to_string())
# %% [markdown]
# @@R:fig2c-correlation-with-population-sum@@
# %% [markdown]
# ## fig2d-range-needs-coarse-graining
# > @@S:fig2d-range-needs-coarse-graining@@
# %% tags=["claim:fig2d-range-needs-coarse-graining"]
for fit in crit.FITS:
    for sig in ("full", "PC1-5"):
        a = table("rS", sig, fit=fit).mean()
        print(f"{fit:8s}{sig:6s} highest mean below 10 ms {a[a.index < 10].max():.2f}; above 10 ms {a[a.index > 10].max():.2f} at {a[a.index > 10].idxmax()} ms; holds: {bool(a[a.index < 10].max() < 2 <= a[a.index > 10].max())}")
print("\nmean size range (main fit):"); print(pd.DataFrame({s: table("rS", s).mean() for s in ("full", "PC1-5", "PC6-N")}).T.round(2).to_string())
fig, ax = plt.subplots(figsize=(5, 3.4))
for s, col in (("full", "tab:purple"), ("PC1-5", "tab:orange"), ("PC6-N", "gray")):
    a = table("rS", s); ax.errorbar(a.columns, a.mean(), a.sem(), color=col, label=s)
ax.set(xscale="log", xlabel="bin (ms)", ylabel="size range (dec)"); ax.legend(); plt.show()
# %% [markdown]
# @@R:fig2d-range-needs-coarse-graining@@
# %% [markdown]
# ## fig2d-remaining-pcs-never-two-decades
# > @@S:fig2d-remaining-pcs-never-two-decades@@
# %% tags=["claim:fig2d-remaining-pcs-never-two-decades"]
for sig, fits in (("PC6-N", crit.FITS), ("PCdca+1-N", ("main", "cont", "ref38"))):
    for fit in fits:
        a = table("rS", sig, fit=fit)
        print(f"{sig:10s}{fit:8s} highest mean over bins {a.mean().max():.2f} at {a.mean().idxmax()} ms; single recording and bin pairs above 2: {(a > 2).sum().sum()} of {a.notna().sum().sum()}, in {(a > 2).any(axis=1).sum()} recordings")
# %% [markdown]
# @@R:fig2d-remaining-pcs-never-two-decades@@
# %% [markdown]
# ## fig2f-threshold-dependence
# > @@S:fig2f-threshold-dependence@@
# %% tags=["claim:fig2f-threshold-dependence"]
for fit in ("main", "cont", "ref38"):
    for sig in ("PC1-dca", "PC1-dcH"):
        T_ = pd.DataFrame({p: table("rS", sig, fit=fit, pct=p).mean() for p in ("2", "4", "6", "8", "10", "20", "30", "40")}).T
        if fit == "main":
            print(sig, "mean size range, threshold (%) by bin (ms):"); print(T_.round(2).to_string())
        top = T_.loc[:, T_.columns >= 10].max(axis=1); low5 = ["2", "4", "6", "8", "10"]
        one = bool(((top[low5] >= 2) & (top[low5] > T_.loc[low5, 1])).all()); two = bool((T_.loc["40"].max() < T_.loc[low5].max(axis=1)).all())
        print(f"{fit:6s}{sig}: (i) {one}, (ii) {two}; largest per threshold {T_.max(axis=1).round(2).to_dict()}")
# %% [markdown]
# @@R:fig2f-threshold-dependence@@
# %% [markdown]
# ## figs4-zero-threshold-misses-power-law
# > @@S:figs4-zero-threshold-misses-power-law@@
# %% tags=["claim:figs4-zero-threshold-misses-power-law"]
for q in ("rS", "rT"):
    print(q, "full population sum, mean over recordings"); print(pd.DataFrame({p: table(q, "full", pct=p).mean() for p in ("zero count", "zero percentile", "2", "4", "6", "8", "10")}).T.round(2).to_string())
for fit in ("main", "cont", "ref38"):
    for z in ("zero count", "zero percentile"):
        ok = {q: bool(all(table(q, "full", fit=fit, pct=z).mean()[ms] < table(q, "full", fit=fit).mean()[ms] for ms in (50, 100, 200, 500))) for q in ("rS", "rT")}
        print(f"{fit:6s}{z}: below the 8% range at every bin from 50 ms, sizes {ok['rS']}, durations {ok['rT']}")
print("avalanches at zero count, median over recordings:", table("n", "full", pct="zero count").median().astype(int).to_dict())
# %% [markdown]
# @@R:figs4-zero-threshold-misses-power-law@@
# %% [markdown]
# ## fig2g-size-exponent
# > @@S:fig2g-size-exponent@@
# %% tags=["claim:fig2g-size-exponent"]
for fit in ("main", "cont", "ref38", "wide", "literal"):
    for sig in ("PC1-dca", "PC1-dcH", "full"):
        a = table("tau", sig, fit=fit).mean(); hi = a[a.index > 10]
        course = bool(a[1] > a[10] and abs(a[1] - a[10]) > hi.max() - hi.min())
        value = bool(abs(hi.mean() - 1.5) <= .15 or abs(a[50] - 1.5) <= .15)
        print(f"{fit:8s}{sig:8s} (a) mean above 10 ms {hi.mean():.2f}, (b) at 50 ms {a[50]:.2f} (1.35 to 1.65): {value}; 1 ms {a[1]:.2f}, 10 ms {a[10]:.2f}, spread above 10 ms {hi.max() - hi.min():.2f}: course {course}")
a = table("tau", "PC1-dca"); print("\nPC1-dca, main fit, mean by bin:"); print(a.mean().round(2).to_string()); print("per recording at 1 ms:", a[1].round(2).tolist(), "\nranges there:", table("rS", "PC1-dca")[1].round(2).tolist())
# %% [markdown]
# @@R:fig2g-size-exponent@@
# %% [markdown]
# ## fig2gj-scaling-law-above-10-ms
# > @@S:fig2gj-scaling-law-above-10-ms@@
# %% tags=["claim:fig2gj-scaling-law-above-10-ms"]
def law_gap(sig, fit, slope):
    tau, tau_t, p, pt, _ = (x.mean() for x in scaling(sig, fit=fit, slope=slope))
    g, gt = (p - tau).abs() / tau, (pt - tau_t).abs() / tau_t
    f = lambda x: (x[x.index < 10].mean(), x[x.index > 10].mean())
    return f(g), f(gt), g, gt
for fit in ("main", "cont", "ref38", "wide", "literal"):
    for sig in ("PC1-dca", "PC1-dcH", "full"):
        for slope in ("one", "avg"):
            (a, b), (at, bt), *_ = law_gap(sig, fit, slope)
            k = int(b <= .15 < a) + int(bt <= .15 < at)
            v = "reproduced" if k == 2 else "partial" if k == 1 or (b < a and bt < at) else "not"
            print(f"{fit:8s}{sig:8s}slope {slope}: tau gap {a:.0%} below 10 ms, {b:.0%} above; tau_t gap {at:.0%} below, {bt:.0%} above -> {v}")
*_, g, gt = law_gap("PC1-dca", "main", "one")
print("\ngap by bin, main fit, PC1-dca, slope one:"); print(pd.DataFrame(dict(tau=g, tau_t=gt)).T.round(2).to_string())
# %% [markdown]
# @@R:fig2gj-scaling-law-above-10-ms@@
# %% [markdown]
# ## figs5-exponential-without-coarse-graining, figs5-power-law-with-coarse-graining, figs5-lognormal
# %%
rows = []
for r, d, i in zip(recs, dca, isi):
    for m in (1, 30):
        c = crit.Counts(r, m * i)
        for sig, X in (("full", c.X), ("PC1-dc", c.psum(1, int(d)))):
            S, T = crit.avalanches(X)
            for q, x, dis in (("size", S, False), ("duration continuous", T, False), ("duration discrete", T, True)):
                rows.append(dict(rec=r["rec"], m=m, signal=sig, q=q, **crit.aic_table(x, dis)))
A = pd.DataFrame(rows)
A["exp_better"], A["ln1_better"], A["ln2_better"] = A.pl > A.exp, A.pl > A.ln1, A.pl > A.ln2
print("AIC of the power law minus that of the alternative, median over recordings"); print(A.assign(d_exp=A.pl - A.exp, d_ln=A.pl - A.ln2).groupby(["m", "signal", "q"])[["n", "d_exp", "d_ln"]].median().round(0).to_string())
def wins(col, m, sig, dur, invert=False):
    a = A[(A.m == m) & (A.signal == sig)].pivot(index="rec", columns="q", values=col)
    a = ~a if invert else a
    return int((a["size"] & a[dur]).sum()), int(a["size"].sum()), int(a[dur].sum())
# %% [markdown]
# > @@S:figs5-exponential-without-coarse-graining@@
# %% tags=["claim:figs5-exponential-without-coarse-graining"]
print(f"one <ISI>, recordings of {R} better fit by the exponential (18 of 19 with tolerance 1.8 is 85% or more, so 10 of 11)")
for sig in ("full", "PC1-dc"):
    for dur in ("duration continuous", "duration discrete"):
        b, s, d = wins("exp_better", 1, sig, dur); print(f"{sig:7s}{dur:20s} (c) both {b}, (d) size {s}, (e) duration {d}")
print(A[A.m == 1].assign(d=lambda x: x.pl - x.exp).pivot(index=["signal", "q"], columns="rec", values="d").round(0).to_string())
# %% [markdown]
# @@R:figs5-exponential-without-coarse-graining@@
# %% [markdown]
# > @@S:figs5-power-law-with-coarse-graining@@
# %% tags=["claim:figs5-power-law-with-coarse-graining"]
print(f"30 <ISI>, recordings of {R} better fit by the power law (19 of 19 with tolerance 1.9 is 90% or more, so 10 of 11)")
for sig in ("full", "PC1-dc"):
    for dur in ("duration continuous", "duration discrete"):
        b, s, d = wins("exp_better", 30, sig, dur, True); print(f"{sig:7s}{dur:20s} both {b}, size {s}, duration {d}")
print(A[A.m == 30].assign(d=lambda x: x.pl - x.exp).pivot(index=["signal", "q"], columns="rec", values="d").round(0).to_string())
# %% [markdown]
# @@R:figs5-power-law-with-coarse-graining@@
# %% [markdown]
# > @@S:figs5-lognormal@@
# %% tags=["claim:figs5-lognormal"]
print(f"recordings of {R} better fit by the log-normal (at one <ISI> 18 or more of 19, so all 11; at 30 <ISI> sizes in more than half)")
for k in ("ln1_better", "ln2_better"):
    for sig in ("full", "PC1-dc"):
        for dur in ("duration continuous", "duration discrete"):
            a, b = wins(k, 1, sig, dur), wins(k, 30, sig, dur)
            print(f"{k[:3]} parameters {k[2]} {sig:7s}{dur:20s} one <ISI>: both {a[0]}, size {a[1]}, duration {a[2]}; 30 <ISI>: size {b[1]}, duration {b[2]}")
# %% [markdown]
# @@R:figs5-lognormal@@
# %% [markdown]
# ## fig3gh-experiments-in-isi-units
# > @@S:fig3gh-experiments-in-isi-units@@
# %% tags=["claim:fig3gh-experiments-in-isi-units"]
for fit in crit.FITS:
    for sig in ("full", "PC1-dca"):
        s, t = table("rS", sig, "isi", fit).mean(), table("rT", sig, "isi", fit).mean(); up = [15, 20, 30, 50, 70, 100]
        a, b = bool(s[1] < 2 and (s[up] > 2).all()), bool((t[up] > t[1]).all())
        print(f"{fit:8s}{sig:8s} size range at one <ISI> {s[1]:.2f}, lowest from 15 to 100 {s[up].min():.2f}: {a}; duration {t[1]:.2f}, lowest from 15 {t[up].min():.2f}: {b}")
print("\nmean ranges, main fit:"); print(pd.DataFrame({(q, s): table(q, s, "isi").mean() for q in ("rS", "rT") for s in ("full", "PC1-dca")}).T.round(2).to_string())
# %% [markdown]
# @@R:fig3gh-experiments-in-isi-units@@
# %% [markdown]
# ## fig3gh-isi-units-more-consistent
# > @@S:fig3gh-isi-units-more-consistent@@
# %% tags=["claim:fig3gh-isi-units-more-consistent"]
for fit in ("main", "cont", "ref38"):
    for sig in ("full", "PC1-dca"):
        for lab, g in (("(a) 1 to 500 ms", "ms"), ("(b) multiples of the mean <ISI>", "mean isi")):
            v = {q: (table(q, sig, "isi", fit).std().mean(), table(q, sig, g, fit).std().mean()) for q in ("rS", "rT")}
            print(f"{fit:6s}{sig:8s}{lab:32s} SD over recordings, <ISI> units against ms: size {v['rS'][0]:.3f} and {v['rS'][1]:.3f} ({'smaller' if v['rS'][0] < v['rS'][1] else 'larger'}); "
                  f"duration {v['rT'][0]:.3f} and {v['rT'][1]:.3f} ({'smaller' if v['rT'][0] < v['rT'][1] else 'larger'})")
# %% [markdown]
# @@R:fig3gh-isi-units-more-consistent@@
# %% [markdown]
# ## Critical and desynchronized subspaces (Figure 4)
# PCs 1 to dc against PCs dc+1 to 2dc, at 50 ms, filtered from 0.1 Hz up [Methods, Decorrelated subspace].
# %%
def subspaces(c, d, filtered=True):
    """For both subspaces: population sum, and mean pairwise correlation (signed and absolute)."""
    Z, V, out = c.Z, c.pca()[1], []
    for a, b in ((0, d), (d, 2 * d)):
        v = V[:, a:b]
        B = Z @ v
        B = crit.highpass(B) if filtered else B - B.mean(0)
        C = v @ np.cov(B.T).reshape(b - a, b - a) @ v.T
        sd = np.sqrt(np.diag(C)); k = sd > 1e-12
        r = (C / np.outer(sd, sd).clip(1e-300))[np.ix_(k, k)][np.triu_indices(k.sum(), 1)]
        out.append((B @ v.sum(0), r.mean(), np.abs(r).mean(), int((~k).sum())))
    return out
sub = {f: [subspaces(c, int(d), f) for c, d in zip(c50, dca)] for f in (True, False)}
print("dc", dca.astype(int), "; 2 dc within N in all:", bool(all(2 * d <= c.N for c, d in zip(c50, dca))), "; units without variance:", sum(s[3] for q in sub[True] for s in q))
def compare(f, filt=True):
    return np.array([[f(s[0]) for s in q] for q in sub[filt]])
# %% [markdown]
# ### fig4cd-variance
# > @@S:fig4cd-variance@@
# %% tags=["claim:fig4cd-variance"]
for filt in (True, False):
    v = compare(np.var, filt)
    print(f"filtered {filt}: median variance critical {np.median(v[:, 0]):.2f}, desynchronized {np.median(v[:, 1]):.2f}; larger in {(v[:, 0] > v[:, 1]).sum()} of {R}; median ratio {np.median(v[:, 0] / v[:, 1]):.1f}; ratios {np.round(v[:, 0] / v[:, 1], 1)}")
# %% [markdown]
# @@R:fig4cd-variance@@
# %% [markdown]
# ### fig4d-skewness
# > @@S:fig4d-skewness@@
# %% tags=["claim:fig4d-skewness"]
for filt in (True, False):
    v = compare(stats.skew, filt)
    print(f"filtered {filt}: median skewness critical {np.median(v[:, 0]):.2f}, desynchronized {np.median(v[:, 1]):.2f}; larger absolute value in {(abs(v[:, 0]) > abs(v[:, 1])).sum()} of {R}\n  critical {v[:, 0].round(2)}\n  desynchronized {v[:, 1].round(2)}")
v = compare(stats.kurtosis); print(f"excess kurtosis, medians: {np.median(v[:, 0]):.2f} and {np.median(v[:, 1]):.2f}")
# %% [markdown]
# @@R:fig4d-skewness@@
# %% [markdown]
# ### fig4e-autocorrelation
# > @@S:fig4e-autocorrelation@@
# %% tags=["claim:fig4e-autocorrelation"]
for filt in (True, False):
    v = 0.05 * compare(lambda x: crit.drop_lag(crit.autocorrelation(x, 2000)), filt)
    print(f"filtered {filt}: median correlation time {np.nanmedian(v[:, 0]):.2f} s critical, {np.nanmedian(v[:, 1]):.2f} s desynchronized; longer in {(v[:, 0] > v[:, 1]).sum()} of {R}, tied in {(v[:, 0] == v[:, 1]).sum()}\n  critical {v[:, 0].round(2)}\n  desynchronized {v[:, 1].round(2)}")
ac = np.array([[crit.autocorrelation(s[0], 20) for s in q] for q in sub[True]]).mean(0)
fig, ax = plt.subplots(figsize=(4.5, 3)); ax.plot(np.arange(21) * .05, ac[0], color="m", label="critical"); ax.plot(np.arange(21) * .05, ac[1], color="tab:blue", label="desynchronized"); ax.axhline(.1, ls="--", c="y"); ax.set(xlabel="lag (s)", ylabel="autocorrelation"); ax.legend(); plt.show()
print("mean autocorrelation at 0.05, 0.2, 0.5, 1 s:", ac[:, [1, 4, 10, 20]].round(3).tolist())
# %% [markdown]
# @@R:fig4e-autocorrelation@@
# %% [markdown]
# ### fig4f-pairwise-correlations
# > @@S:fig4f-pairwise-correlations@@
# %% tags=["claim:fig4f-pairwise-correlations"]
for j, lab in ((1, "mean correlation"), (2, "mean absolute correlation")):
    for filt in (True, False):
        v = np.array([[s[j] for s in q] for q in sub[filt]])
        print(f"{lab}, filtered {filt}: critical higher in {(v[:, 0] > v[:, 1]).sum()} of {R}; medians {np.median(v[:, 0]):.3f} and {np.median(v[:, 1]):.3f}\n  critical {v[:, 0].round(3)}\n  desynchronized {v[:, 1].round(3)}")
print("dc", dca.astype(int))
# %% [markdown]
# @@R:fig4f-pairwise-correlations@@
# %% [markdown]
# ### fig4g-wheel-speed
# > @@S:fig4g-wheel-speed@@
# %% tags=["claim:fig4g-wheel-speed"]
def wheel_corr(i, fx, fw):
    """Correlation of both subspaces' sums with wheel speed, interpolated from 8 Hz to the 50 ms bins."""
    r, n = recs[i], int(recs[i]["wt"][-1] / crit.DT)
    w = np.interp((np.arange(n) + .5) * crit.DT, r["wt"], r["ws"])
    w = crit.highpass(w) if fw else w
    return [np.corrcoef(w, s[0][:n])[0, 1] for s in sub[fx][i]]
for lab, fx, fw in (("(a) activity filtered", True, False), ("(b) both filtered", True, True), ("(c) neither", False, False)):
    v = np.array([wheel_corr(i, fx, fw) for i in range(R)]); m = np.median(v, 0)
    print(f"{lab}: medians {m[0]:+.3f} critical, {m[1]:+.3f} desynchronized; higher in {(v[:, 0] > v[:, 1]).sum()} of {R}; positive and larger: {bool(m[0] > 0 and m[0] > m[1])}; desynchronized under 0.1: {bool(abs(m[1]) < .1)}\n  critical {v[:, 0].round(2)}\n  desynchronized {v[:, 1].round(2)}")
# %% [markdown]
# @@R:fig4g-wheel-speed@@
# %%
print(f"run time {(time.time() - started) / 60:.1f} min")
# %% [markdown]
# ## Summary
# @@SUMMARY@@
E
cat > $TMPDIR/w/harness.py <<'E'
"""run percent script cells with cached jobs; print outputs by tag"""
import os,sys,re,pickle,hashlib,time
os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['MPLBACKEND']='Agg'
sys.path.insert(0,'entries/fontenele-2024'); W=os.environ['TMPDIR']+'/w/'
import crit
real=crit.run_jobs
def cached(f,jobs,workers=4):
    p=W+'cache_%s_%d.pkl'%(f.__name__,len(jobs))
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    o=real(f,jobs,workers); pickle.dump(o,open(p,'wb')); return o
if len(sys.argv)<3: crit.run_jobs=cached; crit.load_all=lambda: pickle.load(open(W+'recs.pkl','rb'))
src=open(sys.argv[1]).read(); ns={'__name__':'nb'}
for c in re.split(r'^# %%',src,flags=re.M)[1:]:
    head,_,body=c.partition('\n')
    if 'markdown' in head: continue
    t=time.time(); print('\n#####',head.strip(),flush=True)
    try: exec(compile(body,'cell','exec'),ns)
    except Exception as e:
        import traceback; traceback.print_exc(limit=-3,file=sys.stdout)
    if time.time()-t>5: print('   [%.0f s]'%(time.time()-t))
E
$TMPDIR/w/v/bin/python $TMPDIR/w/harness.py $TMPDIR/w/nb/exp.py > $TMPDIR/w/exp.out 2>&1; wc $TMPDIR/w/exp.out; date -u; head -c 27000 $TMPDIR/w/exp.out
```

**Agent calls Bash**

```bash
tail -c +27001 $TMPDIR/w/exp.out
```

```
665  8917 54625 /tmp/claude-1001/w/exp.out
Sat Dec 26 08:03:32 UTC 2026

##### 
figshare:25451788/1: 23 files, 11 recordings loaded in 1 s

##### tags=["sanity"]
 rec  units  spikes  minutes  first_s  sorted  mean_Hz  ISI_ms  wheel_n  wheel_Hz  wheel_min  wheel_max  running
   0     95  506287   40.346    0.012    True    2.201   4.781    19216       8.0      0.079      5.768    0.636
   1     99  356802   25.073    0.008    True    2.396   4.216    11884       8.0      0.059      5.731    0.786
   2    189 1159336   57.417    0.009    True    1.781   2.972    27409       8.0      0.083      6.392    0.897
   3     93  378041   47.318    0.025    True    1.432   7.510    22562       8.0      0.098      5.268    0.967
   4    165  636966   35.081    0.012    True    1.834   3.304    16688       8.0      0.079      5.542    0.954
   5    127  465676   47.403    0.049    True    1.289   6.108    22603       8.0      0.069      3.945    0.130
   6     63  207061   36.833    0.028    True    1.487  10.673    17529       8.0      0.067      5.033    0.102
   7    137  651900   35.026    0.006    True    2.264   3.224    16662       8.0      0.071      6.739    0.400
   8     94  472479   43.363    0.051    True    1.932   5.507    20664       8.0      0.056      5.468    0.348
   9    109  578122   41.377    0.005    True    2.136   4.294    19711       8.0      0.071      5.288    0.311
  10     80   81220   40.282    0.020    True    0.420  29.758    19185       8.0      0.083      5.058    0.304

[... 319 more lines not kept]
```

```
ith-population-sum"]
correlation of the full sum with that of PCs 1 to 5, mean over recordings:
at
1.0      0.520
2.0      0.566
3.0      0.608
5.0      0.667
7.0      0.710
10.0     0.758
15.0     0.804
20.0     0.828
30.0     0.867
50.0     0.907
100.0    0.940
200.0    0.956
500.0    0.969
per recording at 1, 10, 50 ms:
 rec     0     1     2     3     4     5     6     7     8     9     10
at                                                                    
1.0   0.53  0.47  0.40  0.50  0.47  0.52  0.59  0.44  0.56  0.53  0.72
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e3.py <<'E'
p='entries/fontenele-2024/crit.py'; s=open(p).read()
s=s.replace('few = ("main", "cont", "ref38")','few = ("main", "cont", "ref38", "literal")')
s=s.replace('''    out["removed", "grid10"] = removal_curve(c, grid=10)
''','''    out["removed", "grid10"] = removal_curve(c, grid=10)
    out["rest duration", "grid10"] = fit_power_law(avalanches(c.psum(6, c.N))[1], True, grid=10)["range"]
''')
open(p,'w').write(s)
p='entries/fontenele-2024/hawkes.py'; s=open(p).read()
i=s.index('def range_curve('); s=s[:i]+'''def range_curve(rec, mult, n_target, fits=("main", "cont", "ref38", "literal")):
    """Avalanche fits (crit.fit_all) of the population sum of `rec` at each multiple of its <ISI>, on
    the first n_target avalanches (Figure 3 legend: matched to the experiments' average for each
    dT/<ISI>). The counts are made for as much of the run as those avalanches need."""
    out = []
    for m, target in zip(mult, n_target):
        dt, frac = m * rec["isi"], min(1.0, 700_000 / max(len(rec["ts"]), 1))
        while True:
            T = rec["T"] * frac
            M = int(T / dt)
            ts = rec["ts"] if frac == 1 else rec["ts"][rec["ts"] < T]
            X = np.bincount((ts / dt).astype(np.int64), minlength=M)[:M].astype(float)
            if frac == 1 or len(crit.avalanches(X)[0]) >= target:
                break
            frac = min(1.0, 2 * frac)
        out += [dict(at=m, **r) for r in crit.fit_all(X, fits=fits, max_avalanches=int(target))]
    return out


# ---------------------------------------------------------------- jobs, one simulation each

def curve_job(args):
    """Fits against the bin for samples of the given sizes from one simulation."""
    seed_no, seed, L, reading, mult, target, samples = args
    t, u, order, T = run_random(seed, L, reading=reading)
    rows = []
    for n in samples:
        rec = as_recording(t, u, order[:n], T)
        rows += [dict(seed=seed_no, L=L, mu=reading, sample=n, spikes=len(rec["ts"]), **r)
                 for r in range_curve(rec, mult, target)]
    return rows


def removal_job(args):
    """Size range of 200 units at L = 0.99 after removing PCs 1..d, d = 0..5 (Figure 3I)."""
    seed_no, seed, reading, m, target = args
    t, u, order, T = run_random(seed, 0.99, reading=reading)
    rec = as_recording(t, u, order[:N_SAMPLE], T)
    c = crit.Counts(rec, m * rec["isi"])
    return [dict(seed=seed_no, mu=reading, at=m, fit=b, removed=d, var1=c.pca()[0][0] / c.pca()[0].sum(),
                 range=crit.fit_power_law(crit.avalanches(c.psum(d + 1, c.N))[0][:int(target)], bounds=b)["range"])
            for d in range(6) for b in ("authors", "ref38", "literal")]


def divergence_job(args):
    """Rate per unit and autocorrelation time of the population sum of all units, in bins of one
    time unit of the kernel. (a) lag at which it falls below 0.1; (b) exponential fit to the
    autocorrelation from lag 1 to that lag."""
    seed_no, seed, L = args
    t, u, order, T = run_random(seed, L)
    out = dict(seed=seed_no, L=L, rate=len(t) / T / N_UNITS)
    for name, x in (("all", t), ("200", as_recording(t, u, order[:N_SAMPLE], T)["ts"])):
        ac = crit.autocorrelation(np.bincount(x.astype(np.int64), minlength=int(T))[:int(T)].astype(float), 3000)
        k = crit.drop_lag(ac)
        out[f"lag_{name}"] = k
        out[f"tau_{name}"] = -1 / np.polyfit(np.arange(1, k), np.log(ac[1:k]), 1)[0] if k > 2 else np.nan
    return out


def lattice_job(args):
    """Critical dimension of the central 15 x 15 patch of the 50 x 50 lattice at 30 <ISI> (Fig. S7)."""
    seed_no, seed, side, periodic, self_connections, reading, spikes = args
    rng = np.random.default_rng(seed)
    net = lattice_network(side, 50, periodic, self_connections)
    x, y = np.divmod(np.arange(2500), 50)
    patch = np.nonzero((x >= 17) & (x < 32) & (y >= 17) & (y < 32))[0]
    rate = MU * (1 if reading == "a" else 2500) / (1 - 0.99) * 225 / 2500        # about, of the patch
    t, u = simulate(rng, net, 0.99, spikes / rate, **({"mu_total": MU} if reading == "a" else {"mu_unit": MU}))
    rec = as_recording(t, u, patch, spikes / rate)
    c = crit.Counts(rec, 30 * rec["isi"])
    out = []
    for b in ("authors", "ref38"):
        curve = crit.removal_curve(c, 100, stop_below=True, bounds=b)
        dc = len(curve) - 1 if curve[-1] < crit.CUTOFF and len(curve) > 1 else np.nan
        out.append(dict(seed=seed_no, side=side, periodic=periodic, self=self_connections, mu=reading, fit=b,
                        spikes=len(rec["ts"]), start=curve[0], dc=dc))
    return out
'''
open(p,'w').write(s)
p=__import__('os').environ['TMPDIR']+'/w/nb/exp.py'; s=open(p).read()
s=s.replace('''print("size ranges, main fit:", table("rS", "PC6-N")[50]''','''r10 = np.array([d["rest duration", "grid10"] for d in D])
print("size ranges, main fit:", table("rS", "PC6-N")[50]''').replace('''below 1.5 in {(g10 < 1.5).sum()}")''','''below 1.5 in {(g10 < 1.5).sum()}; duration below in {(r10 < 1.5).sum()}; both in {((g10 < 1.5) & (r10 < 1.5)).sum()}")''')
s=s.replace('''print("per recording:", share.round(1))''','''print("per recording:", share.round(1), f"; mean without rec 10, whose units fire at 0.42 Hz: {share[:10].mean():.1f}%")''')
s=s.replace('for fit in ("main", "cont", "ref38"):','for fit in ("main", "cont", "ref38", "literal"):')
s=s.replace('''print("half dropped, per recording:", v50[0].round(3), "mean", v50.mean(1).round(3)''','''print("half dropped, per recording:", v50[0].round(3), "mean", v50.mean(1).round(4)''')
s=s.replace('''(("down", np.floor), ("up", np.ceil))''','''(("down", np.floor), ("up", np.ceil), ("to nearest", np.round))''')
s=s.replace('''("duration discrete", T, True)):
''','''("duration discrete", T, True), ("size discrete", S, True)):
                if q == "size discrete" and sig != "full":
                    continue                        # rebuilt sizes are not whole numbers
''')
s=s.replace('''        b, s, d = wins("exp_better", 1, sig, dur); print(f"{sig:7s}{dur:20s} (c) both {b}, (d) size {s}, (e) duration {d}")
''','''        b, s, d = wins("exp_better", 1, sig, dur); print(f"{sig:7s}{dur:20s} (c) both {b}, (d) size {s}, (e) duration {d}")
q = A[(A.m == 1) & (A.signal == "full") & (A.q == "size discrete")]
print(f"variant, sizes of the full sum as whole numbers (discrete likelihood): exponential better in {int(q.exp_better.sum())}")
''')
s=s.replace('''# %% [markdown]
# @@R:fig3gh-isi-units-more-consistent@@''','''keep = [i for i in range(R) if i != 10]
for g in ("ms", "mean isi"):
    print(f"without rec 10 (<ISI> 29.8 ms), full, main, against {g}: size {table('rS', 'full', 'isi').loc[keep].std().mean():.3f} and {table('rS', 'full', g).loc[keep].std().mean():.3f}; "
          f"duration {table('rT', 'full', 'isi').loc[keep].std().mean():.3f} and {table('rT', 'full', g).loc[keep].std().mean():.3f}")
# %% [markdown]
# @@R:fig3gh-isi-units-more-consistent@@''')
s=s.replace('''# %%
print(f"run time''','''# %% [markdown]
# ## Dependent claims with another critical dimension
# The critical dimensions differ between fit bounds. Here the claims that use dc are repeated with those of ref. 38's
# bounds.
# %%
d38 = np.array([crit.critical_dimension(x)[0] for x in removed["ref38"]]).astype(int)
print("dc with ref. 38's bounds:", d38)
for ms in (5, 50, 500):
    v = np.array([halves(r, ms / 1000, d) for r, d in zip(recs, d38)]); print(f"halves at {ms} ms: median {np.median(v):.3f}, above 0.9 in {(v > .9).sum()}")
rng = np.random.default_rng(crit.seeds("figs3-discard-20-percent")[0])
for frac in (0.2, 0.5):
    v = np.array([np.mean([subset_corr(c, d, np.sort(rng.permutation(c.N)[int(round(frac * c.N)):])) for _ in range(100)]) for c, d in zip(c50, d38)])
    print(f"{frac:.0%} dropped: mean {v.mean():.3f}, above 0.9 in {(v > .9).sum()}")
q = [subspaces(c, d) for c, d in zip(c50, d38)]
f = lambda g: np.array([[g(s) for s in x] for x in q])
for lab, g in (("variance", lambda s: s[0].var()), ("skewness", lambda s: stats.skew(s[0])), ("correlation time (s)", lambda s: .05 * crit.drop_lag(crit.autocorrelation(s[0], 2000))), ("mean pairwise correlation", lambda s: s[1])):
    v = f(g); print(f"{lab}: medians {np.median(v[:, 0]):.3f} and {np.median(v[:, 1]):.3f}, higher in the critical subspace in {(v[:, 0] > v[:, 1]).sum()}")
# %%
print(f"run time''')
s=s.replace('''# %% [markdown]
# @@R:fig4g-wheel-speed@@''','''rng = np.random.default_rng(crit.seeds("fig4g-wheel-speed")[0])
null = []
for i in range(R):                                     # wheel speed shifted in time by 60 s or more, around the end
    r, n = recs[i], int(recs[i]["wt"][-1] / crit.DT)
    w = np.interp((np.arange(n) + .5) * crit.DT, r["wt"], r["ws"])
    null.append([[np.corrcoef(np.roll(w, k), sub[f][i][0][0][:n])[0, 1] for k in rng.integers(1200, n - 1200, 200)] for f in (True, False)])
null = np.array(null)
for j, (f, lab) in enumerate(((True, "(a)"), (False, "(c)"))):
    v = np.array([wheel_corr(i, f, False)[0] for i in range(R)])
    print(f"{lab} critical subspace against wheel speed shifted in time: |r| above 95% of the shifts in {(np.abs(v) > np.quantile(np.abs(null[:, j]), .95, axis=1)).sum()} of {R}; "
          f"median over recordings {np.median(v):+.3f}, 95% of shifted medians below {np.quantile(np.median(null[:, j], axis=0), .95):+.3f}")
# %% [markdown]
# @@R:fig4g-wheel-speed@@''')
open(p,'w').write(s)
E
python3 $TMPDIR/w/e3.py
cat > $TMPDIR/w/nb/model.py <<'E'
# %% [markdown]
# @@HEADER@@
# %%
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import crit
import hawkes

pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
started = time.time()
recs = crit.load_all()
R = len(recs)
MU_TEXT = {"a": "mu (a), 6 shared by all units", "b": "mu (b), 6 per unit"}
print(f"{crit.DATASET}: {R} recordings loaded in {time.time() - started:.0f} s")
# %% [markdown]
# ## Data check
# %% tags=["sanity"]
isi = np.array([crit.mean_isi(r) for r in recs])
print(pd.DataFrame([dict(rec=r["rec"], units=len(r["ids"]), spikes=len(r["ts"]), minutes=r["T"] / 60, ISI_ms=1000 * i) for r, i in zip(recs, isi)]).round(2).to_string(index=False))
# %% [markdown]
# ## The simulator against a port of mhpSim.m
# The model is drawn as a Poisson cluster process, which has the same distribution as the paper's event by event
# algorithm. A network of 100 units at L = 0.9 is simulated both ways, 12 runs each.
# %%
net = hawkes.random_network(np.random.default_rng(1), 100, 0.1)
rho = hawkes.largest_eigenvalue(net)
C = np.zeros((100, 100))
for j in range(100):
    C[net[1][net[0][j]:net[0][j + 1]], j] = 0.9 / rho
print(f"largest eigenvalue: power iteration {rho:.6f}, numpy {0.9 / np.abs(np.linalg.eigvals(C)).max() * rho / 0.9:.6f}")
def summary(t, T):
    x = np.histogram(t, np.arange(0, int(T)))[0].astype(float)
    return np.r_[x.mean(), x.var(), crit.autocorrelation(x, 20)[[1, 3, 10, 20]]]
direct, cluster = [], []
for s in range(12):
    st, _ = hawkes.simulate_direct(np.random.default_rng(s), C, 0.06, 300_000)
    T = st[-1] - 100
    direct.append(summary(st[st > 100] - 100, T))
    cluster.append(summary(hawkes.simulate(np.random.default_rng(100 + s), net, 0.9, T, mu_total=6.0)[0], T))
f = lambda x: pd.Series(np.mean(x, 0)).round(3).astype(str) + " +- " + pd.Series(np.std(x, 0, ddof=1) / np.sqrt(12)).round(3).astype(str)
print(pd.DataFrame({"mhpSim.m port": f(direct), "cluster process": f(cluster)}).set_axis(["count per unit time", "variance", "autocorrelation, lag 1", "lag 3", "lag 10", "lag 20"]).to_string())
# %% [markdown]
# ## The recordings in units of the mean interspike interval
# %%
t0 = time.time()
def dimension(rec):
    x = crit.removal_curve(crit.Counts(rec, crit.DT), stop_below=True)
    return len(x) - 1
dca = [dimension(r) for r in recs]
print("critical dimensions (as in the first notebook):", dca)
out = crit.run_jobs(crit.bin_job, [(r, m * i, d, np.nan, m, False) for m in crit.MULT for r, i, d in zip(recs, isi, dca)])
E = pd.DataFrame([row for o in out for row in o[1]]).rename(columns={"label": "at"})
def exp(q, signal="full", fit="main"):
    return E[(E.signal == signal) & (E.fit == fit)].pivot(index="rec", columns="at", values=q)
target = exp("n").mean().round().astype(int)
print("mean number of avalanches over recordings, matched in the model:", target.to_dict(), f"[{time.time() - t0:.0f} s]")
# %% [markdown]
# ## fig3c-model-critical-at-one
# > @@S:fig3c-model-critical-at-one@@
# %% tags=["claim:fig3c-model-critical-at-one"]
t0 = time.time()
LS = [0.85, 0.9, 0.93, 0.95, 0.97, 0.98, 0.99]
Q = pd.DataFrame(crit.run_jobs(hawkes.divergence_job, [(k, s, L) for L in LS for k, s in enumerate(crit.seeds("fig3c-model-critical-at-one"))]))
print("mean over the five seeds; rate per unit and unit time, times in units of the kernel's decay"); print(Q.groupby("L").mean().drop(columns="seed").round(4).to_string())
for q, lab in (("rate", "firing rate"), ("lag_all", "(a) lag below 0.1, all units"), ("tau_all", "(b) exponential fit, all units"), ("lag_200", "(a), 200 units"), ("tau_200", "(b), 200 units")):
    ok = []
    for k in range(5):
        v = Q[Q.seed == k].set_index("L")[q]; d = np.diff(v) / np.diff(LS)
        ok.append((bool((d > 0).all()), bool((np.diff(d) > 0).all())))
    print(f"{lab:32s} rises at every step, and more steeply at every step, per seed: {ok}")
print(f"1/(1 - L) for comparison: {[round(1 / (1 - L), 1) for L in LS]}  [{time.time() - t0:.0f} s]")
# %% [markdown]
# @@R:fig3c-model-critical-at-one@@
# %% [markdown]
# ## fig3dg-model-power-law-near-criticality
# > @@S:fig3dg-model-power-law-near-criticality@@
# %% tags=["claim:fig3dg-model-power-law-near-criticality"]
t0 = time.time()
def curves(claim, Ls, mults, samples=(200,), readings="ab"):
    jobs = [(k, s, L, rd, mults, [target[m] for m in mults], samples) for rd in readings for L in Ls for k, s in enumerate(crit.seeds(claim))]
    return pd.DataFrame([r for o in crit.run_jobs(hawkes.curve_job, jobs) for r in o])
G = curves("fig3dg-model-power-law-near-criticality", (0.99, 0.9), crit.MULT)
def model(M, L, q="rS", fit="main", mu="a", sample=200):
    return M[(M.L == L) & (M.fit == fit) & (M.mu == mu) & (M["sample"] == sample)].pivot(index="seed", columns="at", values=q)
up = [15, 20, 30, 50, 70, 100]
for mu in "ab":
    for fit in ("main", "ref38", "literal"):
        sub, near = model(G, .9, fit=fit, mu=mu), model(G, .99, fit=fit, mu=mu)
        a, b = sub.max(axis=1) <= 2, (near[1] < 2) & (near[up].min(axis=1) > 2)
        print(f"{MU_TEXT[mu]}, {fit}: per seed, 0.9 at most 2 decades {a.tolist()} (highest {sub.max(axis=1).round(2).tolist()}); 0.99 below 2 at one <ISI> and above from 15 {b.tolist()} (at one {near[1].round(2).tolist()}, lowest from 15 {near[up].min(axis=1).round(2).tolist()})")
print("\nsize range, claim's seed, and duration range:")
print(pd.DataFrame({(q, L, mu): model(G, L, q, mu=mu).loc[0] for q in ("rS", "rT") for mu in "ab" for L in (.99, .9)}).T.round(2).to_string())
print("avalanches used, claim's seed:", {L: model(G, L, "n").loc[0].astype(int).tolist() for L in (.99, .9)}, f"[{time.time() - t0:.0f} s]")
# %% [markdown]
# @@R:fig3dg-model-power-law-near-criticality@@
# %% [markdown]
# ## fig3f-model-exponents-match
# > @@S:fig3f-model-exponents-match@@
# %% tags=["claim:fig3f-model-exponents-match"]
t0 = time.time()
H = curves("fig3f-model-exponents-match", (0.99,), [15])
for mu in "ab":
    for fit in ("main", "cont", "ref38"):
        for sig in ("full", "PC1-dca"):
            for slope in ("one", "avg"):
                e = {q: exp(q, sig, fit)[15] for q in ("tau", "tau_t", slope)}
                m = {q: model(H, .99, q, fit, mu)[15] for q in ("tau", "tau_t", slope)}
                inside = sum((m[q] >= e[q].min()) & (m[q] <= e[q].max()) for q in e)
                ratio = (m["tau_t"] - 1) / (m["tau"] - 1); law = (ratio - m[slope]).abs() / m[slope]
                print(f"mu {mu} {fit:6s}{sig:8s}slope {slope}: inside the recordings' range, of 3, per seed {inside.tolist()}; ratio off the slope by {[f'{x:.0%}' for x in law]}")
m, e = {q: model(H, .99, q)[15] for q in ("tau", "tau_t", "one", "avg")}, {q: exp(q)[15] for q in ("tau", "tau_t", "one", "avg")}
print("\nmain fit, mu (a):")
for q in m:
    print(f"  {q:6s} model {m[q].round(2).tolist()}; recordings {e[q].min():.2f} to {e[q].max():.2f}, median {e[q].median():.2f}")
print("  model (tau_t - 1)/(tau - 1):", ((m["tau_t"] - 1) / (m["tau"] - 1)).round(2).tolist(), f"[{time.time() - t0:.0f} s]")
# %% [markdown]
# @@R:fig3f-model-exponents-match@@
# %% [markdown]
# ## fig3gh-experiments-match-near-critical-model
# > @@S:fig3gh-experiments-match-near-critical-model@@
# %% tags=["claim:fig3gh-experiments-match-near-critical-model"]
t0 = time.time()
K = curves("fig3gh-experiments-match-near-critical-model", (0.99, 0.9), crit.MULT)
for mu in "ab":
    for fit in ("main", "cont", "ref38", "literal"):
        for sig in ("full", "PC1-dca"):
            txt = []
            for q, lab in (("rS", "size"), ("rT", "duration")):
                d = {L: (model(K, L, q, fit, mu) - exp(q, sig, fit).mean()).abs().mean(axis=1) for L in (.99, .9)}
                near = sum((exp(q, sig, fit).loc[r] - model(K, .99, q, fit, mu).loc[0]).abs().mean() < (exp(q, sig, fit).loc[r] - model(K, .9, q, fit, mu).loc[0]).abs().mean() for r in range(R))
                txt.append(f"{lab} difference {d[.99][0]:.2f} from 0.99, {d[.9][0]:.2f} from 0.9, closer to 0.99 under {(d[.99] < d[.9]).sum()} of 5 seeds, {near} of {R} recordings")
            print(f"mu {mu} {fit:8s}{sig:8s}" + "; ".join(txt))
fig, ax = plt.subplots(1, 2, figsize=(9, 3.6))
for a, q, t in zip(ax, ("rS", "rT"), ("size", "duration")):
    a.plot(crit.MULT, exp(q).T, color="0.85", lw=.8); a.plot(crit.MULT, exp(q).mean(), "k", label="recordings, mean")
    for L, c in ((.99, "tab:purple"), (.9, "tab:red")):
        a.plot(crit.MULT, model(K, L, q).loc[0], color=c, label=f"model {L}")
    a.set(xscale="log", xlabel="bin (<ISI>)", ylabel=f"{t} range (dec)")
ax[0].legend(fontsize=7); plt.tight_layout(); plt.show()
print(f"plotted ranges: 0 to {max(exp(q).max().max() for q in ('rS', 'rT')):.2f}  [{time.time() - t0:.0f} s]")
# %% [markdown]
# @@R:fig3gh-experiments-match-near-critical-model@@
# %% [markdown]
# ## fig3i-model-one-dimensional
# > @@S:fig3i-model-one-dimensional@@
# %% tags=["claim:fig3i-model-one-dimensional"]
t0 = time.time()
I = pd.DataFrame([r for o in crit.run_jobs(hawkes.removal_job, [(k, s, mu, m, target[m]) for mu in "ab" for m in (15, 30) for k, s in enumerate(crit.seeds("fig3i-model-one-dimensional"))]) for r in o])
for (mu, m, fit), g in I.groupby(["mu", "at", "fit"]):
    v = g.pivot(index="seed", columns="removed", values="range")
    print(f"mu {mu}, {m} <ISI>, {fit:8s} range with 0 to 5 PCs removed, claim's seed {v.loc[0].round(2).tolist()}; holds per seed {((v[0] >= 1.5) & (v[1] < 1.5)).tolist()}; variance on PC1 {g.var1.mean():.0%}")
print(f"[{time.time() - t0:.0f} s]")
# %% [markdown]
# @@R:fig3i-model-one-dimensional@@
# %% [markdown]
# ## figs6-model-subsampling
# > @@S:figs6-model-subsampling@@
# %% tags=["claim:figs6-model-subsampling"]
t0 = time.time()
SIZES = (200, 1000, 5000, 10000)
J = curves("figs6-model-subsampling", (0.99, 0.9, 0.7), crit.MULT, SIZES)
for mu in "ab":
    for fit in ("main", "ref38", "literal"):
        spread, high = {}, {}
        for L in (.99, .9, .7):
            v = np.array([model(J, L, fit=fit, mu=mu, sample=n).to_numpy() for n in SIZES])
            spread[L] = (v.max(0) - v.min(0)).mean(1); high[L] = model(J, L, fit=fit, mu=mu)[up].mean(axis=1).to_numpy()
        one = (spread[.99] < spread[.9]) & (spread[.99] < spread[.7]); two = (high[.99] > high[.9]) & (high[.99] > high[.7])
        print(f"mu {mu} {fit:8s} spread over sample sizes at 0.99, 0.9, 0.7 (claim's seed): {[round(float(spread[L][0]), 2) for L in spread]}, smallest at 0.99 per seed {one.tolist()}; "
              f"200 units from 15 <ISI>: {[round(float(high[L][0]), 2) for L in high]}, largest at 0.99 {two.tolist()}")
print("\nsize range, mu (a), claim's seed:"); print(pd.DataFrame({(L, n): model(J, L, sample=n).loc[0] for L in (.99, .9, .7) for n in SIZES}).T.round(2).to_string())
print(f"[{time.time() - t0:.0f} s]")
# %% [markdown]
# @@R:figs6-model-subsampling@@
# %% [markdown]
# ## figs7-local-connectivity-higher-dimension
# > @@S:figs7-local-connectivity-higher-dimension@@
# %% tags=["claim:figs7-local-connectivity-higher-dimension"]
t0 = time.time()
jobs = [(k, s, side, per, self_, mu, 600_000) for mu in "ab" for per in (False, True) for self_ in (False, True) for side in (3, 5, 7, 9)
        for k, s in enumerate(crit.seeds("figs7-local-connectivity-higher-dimension"))]
S7 = pd.DataFrame([r for o in crit.run_jobs(hawkes.lattice_job, jobs) for r in o])
for (mu, fit, per, self_), g in S7.groupby(["mu", "fit", "periodic", "self"]):
    v = g.pivot(index="seed", columns="side", values="dc")
    ok = (v.diff(axis=1).iloc[:, 1:] <= 0).all(axis=1) & (v[9] < v[3]) & (v[3] > 1)
    print(f"mu {mu} {fit:8s}{'periodic' if per else 'open'} edges, self-connections {'kept' if self_ else 'left out'}: dc at sides 3, 5, 7, 9 per seed {v.to_numpy().tolist()}; holds {ok.tolist()}")
print("size range with no PC removed, mean by reading of mu and side:"); print(S7[S7.fit == "authors"].pivot_table(index="mu", columns="side", values="start").round(2).to_string())
print(f"spikes in the patch: {S7.spikes.min()} to {S7.spikes.max()}  [{time.time() - t0:.0f} s]")
# %% [markdown]
# @@R:figs7-local-connectivity-higher-dimension@@
# %%
print(f"run time {(time.time() - started) / 60:.1f} min")
# %% [markdown]
# ## Summary
# @@SUMMARY@@
E
rm -f $TMPDIR/w/cache_*; date -u
(time timeout 3000 $TMPDIR/w/v/bin/python $TMPDIR/w/harness.py $TMPDIR/w/nb/model.py) > $TMPDIR/w/model.out 2>&1; cat $TMPDIR/w/model.out | cut -c1-900; date -u
```

```
Sat Dec 26 08:05:45 UTC 2026

##### 
figshare:25451788/1: 11 recordings loaded in 0 s

##### tags=["sanity"]
 rec  units  spikes  minutes  ISI_ms
   0     95  506287    40.35    4.78
   1     99  356802    25.07    4.22
   2    189 1159336    57.42    2.97
   3     93  378041    47.32    7.51
   4    165  636966    35.08    3.30
   5    127  465676    47.40    6.11
   6     63  207061    36.83   10.67
   7    137  651900    35.03    3.22
   8     94  472479    43.36    5.51
   9    109  578122    41.38    4.29
  10     80   81220    40.28   29.76

##### 
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/w/nb/model.py'; s=open(p).read()
s=s.replace('numpy {0.9 / np.abs(np.linalg.eigvals(C)).max() * rho / 0.9:.6f}','numpy {np.abs(np.linalg.eigvals(C)).max() * rho / 0.9:.6f}')
open(p,'w').write(s)
E
$TMPDIR/w/v/bin/python $TMPDIR/w/harness.py $TMPDIR/w/nb/exp.py > $TMPDIR/w/exp2.out 2>&1; date -u; grep -n "Traceback\|Error" $TMPDIR/w/exp2.out
python3 - <<'E'
import os,re
t=open(os.environ['TMPDIR']+'/w/exp2.out').read().split('\n##### ')
for b in t:
    h=b.split('\n')[0]
    if any(k in h for k in ('fig1c','rest-not','20-percent','discard-half','top-load','fig2d-r','fig2f','zero-thr','s5-exp','more-cons','wheel-speed','in-isi','stable','unrelated')) or 'dc with ref' in b or 'critical dimensions in' in b: print('#####',b[:5500])
E
```

```
Sat Dec 26 08:16:40 UTC 2026
##### 
critical dimensions in 66 s
429 recording and bin pairs in 186 s; 26842 fits of a size and a duration distribution
dc by reading (a): [ 6.  6. 17.  4.  8.  1.  1.  4.  1.  2.  4.]  by reading (b): [nan nan nan nan nan nan nan nan nan nan nan]
   [252 s]

##### tags=["claim:fig1c-pcs-for-95-percent"]
PCs for 95% of the variance: mean 51.0% of N, SD 6.6 (40.5 to 49.5 expected)
per recording: [52.6 54.5 46.6 43.  54.5 41.7 55.6 51.8 48.9 46.8 65. ] ; mean without rec 10, whose units fire at 0.42 Hz: 49.6%

##### tags=["claim:fig1ef-rest-not-power-law"]
main    PCs 6 to N: size range mean 1.51, below 1.5 in 4 of 11; duration 1.32, below in 10; both below in 4
cont    PCs 6 to N: size range mean 1.51, below 1.5 in 4 of 11; duration 1.48, below in 8; both below in 3
auto    PCs 6 to N: size range mean 1.51, below 1.5 in 4 of 11; duration 1.32, below in 10; both below in 4
ref38   PCs 6 to N: size range mean 1.45, below 1.5 in 7 of 11; duration 1.15, below in 11; both below in 7
wide    PCs 6 to N: size range mean 1.51, below 1.5 in 4 of 11; duration 1.32, below in 10; both below in 4
literal PCs 6 to N: size range mean 2.88, below 1.5 in 0 of 11; duration 1.36, below in 10; both below in 0
size ranges, main fit: [1.52, 1.58, 1.65, 1.52, 1.69, 1.63, 1.27, 1.4, 1.77, 1.27, 1.35]
size ranges with the cut-offs of plfit2023.m, 10 per decade: [1.5, 1.51, 1.6, 1.37, 1.69, 1.63, 1.2, 1.38, 1.72, 1.1, 1.33], below 1.5 in 6; duration below in 10; both in 6
[... 219 more lines not kept]
```

**Agent**

Everything needed is computed. Next I'll write the conclusions, build both notebooks from the drafts, and generate the attempt record from the same source so the numbers agree.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/text.py <<'E'
A_FIT = ("Assumption. The Methods give no bounds on the fitted exponent and no least number of events, and without them the "
  "goodness-of-fit rule also passes exponential data over 4 decades. The bounds of the authors' later routine plfit2023.m are used "
  "(exponent 0.9 to 3.5, more than 20 events), whose steps are those of the Methods; it is in the repository of a later paper by the "
  "same authors, not linked by this one. Variants use the bounds of ref. 38, the method the paper says it built on (0.7 to 2.0), and none.")
A_LIK = ("Reading (a) of [D], sizes continuous and durations discrete, is the main fit, as durations are whole numbers of bins. It was fixed "
  "before the results were seen; reading (b) and a discrete likelihood for whole-number sizes are shown as variants.")
A_DC = "dc is by reading (a) of [F], the first number of PCs removed that takes the size range below 1.5 decades. Reading (b) gives no dc in any recording, and the 208-unit recording that would decide between them is not in the dataset."
A_DCUSE = "dc rests on the assumed bounds of the power-law fit (see fig1k-critical-dimension). The result was repeated with the dc that ref. 38's bounds give."
N11 = "11 recordings, all that are deposited, where the paper has 19."
MU = "mu is reading (a), 6 shared by all units, because the paper's code (mhpSim.m) divides its rate argument by N. Reading (b), 6 per unit as the equation is written, was run too."
SIM = "The Hawkes process is drawn as the equivalent Poisson cluster process, not event by event as in mhpSim.m, which is too slow here; the two agree on a network of 100 units."
FRAC = "A count out of 19 is judged as a share of the 11 recordings."
Q_FIT = " Question for the authors: which exponents, and which least number of events, did the fit allow?"

def o(outcome, result, notes=None, dev=(), assumed=False, seed=False, measured=None, nb="recordings", blocked=None):
    return dict(outcome=outcome, result=result, notes=notes or result, dev=list(dev), assumed=assumed, seed=seed, measured=measured, nb=nb, blocked=blocked)
REP, PAR, NOT = "reproduced", "partially_reproduced", "not_reproduced"
C = {}
C["recordings-and-units"] = o(NOT, "The dataset holds 11 recordings, not 19, with at most 189 units (247 in the paper) and 113.7 units on average (148 expected for single and multi-units together). The mean duration, 40.9 min, is within tolerance. The files do not say which mouse a recording is from or which units are single units.",
  "The number of recordings decides the outcome (11 against 19). Largest number of units 189 against 247, mean units 113.7 against 148 (133.2 to 162.8), mean duration 40.9 min against 44 (within tolerance). The number of mice and the split of single and multi-units cannot be tested, as the files have no label for either. This shows that the deposit is a part of the paper's data; it says nothing against the paper.",
  ["Only the recordings in the deposit can be counted; the paper's other 8 are not public.", "Single and multi-units are compared as a sum, as the criterion provides."])
C["mean-firing-rate"] = o(NOT, "The mean rate is 1.79 Hz over all units and 1.74 Hz over recordings, below the 2.7 to 3.3 Hz expected. No deposited unit fires above 10.0 Hz, so fast units may have been left out of the files.",
  "(a) 1.79 Hz over 1251 units, (b) 1.74 Hz over recording means (0.42 to 2.40 Hz); 2.7 to 3.3 expected. Every unit has at least 100 spikes and none fires above 10.0007 Hz, which looks like a selection the paper and the README do not mention. Units above 10 Hz, if they were left out, would raise the mean. Whether the paper's figure of about 3 Hz was computed on these units cannot be told.",
  [N11, "Taken over all units, as single units are not labelled."], measured=1.79)
C["fig1c-pcs-for-95-percent"] = o(NOT, "On average 51.0% of the PCs explain 95% of the variance, just outside 40.5 to 49.5%. Without recording 10 the mean is 49.6%. The finding that far fewer than N dimensions are needed holds.",
  "Mean 51.0% (SD 6.6, 41.7 to 65.0 per recording) against 45 +- 4.5%. Recording 10, whose units fire at 0.42 Hz, is at 65%; without it the mean is 49.6%. 5 of 11 recordings lie within 40.5 to 49.5%. The qualitative part, that activity is high-dimensional but well below N, holds in every recording. The missing recordings and the apparent 10 Hz limit on units may account for the difference.",
  [N11], measured=51.0)
C["fig1ef-power-law-avalanches"] = o(REP, "Both ranges are at least 1.5 decades in 10 of 11 recordings (sizes in all 11), with means of 3.07 decades for sizes and 2.21 for durations. Every variant of the fit gives 10 or 11.",
  "Size range 2.23 to 4.56 decades, mean 3.07, at least 1.5 in 11 of 11. Duration range mean 2.21, at least 1.5 in 10 of 11 (recording 10 has 1.28). Both hold in 10 recordings, and in 10 or 11 under every bound and likelihood tried, unbounded exponents included. A range of 1.5 decades is not by itself strong evidence of a power law under this rule, see fig1ef-rest-not-power-law.",
  [N11, A_LIK, "The example recording with 208 units is not in the dataset."])
C["fig1g-crackling-noise"] = o(NOT, "In the main fit the mean measured and predicted exponents differ by 17% (tau 1.42 against 1.67) and 16% (tau_t 1.85 against 1.54), just over the 15% cut-off. With both likelihoods continuous they agree within 13 to 15%, and with ref. 38's bounds within 2 to 4%. The outcome rests on an assumption and is close to the cut-off.",
  "Main fit, reading (a) of [E], tau 1.42 against 1.67 predicted (17%), tau_t 1.85 against 1.54 (16%); reading (b) of [E] 19% and 18%. Neither is within 15%. The two readings of [D] disagree. With both likelihoods continuous the differences are 13% and 13% (reading b of [E] 15% and 14%), which would be reproduced; with sizes discrete, as plfit2023.m would treat them, 14% and 14% for reading (a) of [E]; with ref. 38's bounds 2% and 2%. The misfit comes mostly from recordings 3 and 9, where tau is 0.96 and 0.99. In 0, 2, 4, 7 and 8 the two slopes of Figure 1G are 1.19 to 1.46 against 1.23 to 1.38. Question for the authors: were sizes and durations fitted with a discrete or a continuous likelihood?",
  [N11, "Assumption. " + A_LIK, A_FIT], True)
C["fig1ei-five-pcs-keep-criticality"] = o(REP, "Rebuilt from PCs 1 to 5, both ranges are at least 1.5 decades in 11 of 11 recordings, and in 6 of 11 the exponents' ratio is also within 10% of the slope. Six is the smallest majority, and with slopes from mean sizes, or with both likelihoods continuous, it is 3 and 2.",
  "The example recording (208 units) is absent, so the test is made on all recordings, as the criterion says. Ranges hold in 11 of 11; ranges and the 10% rule in 6 of 11 (needed, 6). With slopes from the mean size at each duration it is 3 of 11, and with both likelihoods continuous 2 of 11, either of which would be partially reproduced. Averaged over recordings, tau is 1.47 against 1.54 predicted and tau_t 1.71 against 1.62.",
  [N11, "Tested on every recording, not on the paper's example.", "Assumption. The slope is fitted to single avalanches, reading (a) of [E], as the Methods describe 'a linear best fit to log(S) versus log(T) plot (like those in Fig. 1, G and I)', which plots single avalanches.", A_LIK, A_FIT], True)
C["fig1ef-rest-not-power-law"] = o(NOT, "Without the first five PCs both ranges are below 1.5 decades in 4 of 11 recordings, not in most. The size range does fall, from a mean of 3.07 to 1.51, and sits at the cut-off. With ref. 38's bounds, 7 of 11 are below.",
  "Judged on all recordings, as the 208-unit example is absent. Main fit, size range below 1.5 in 4 of 11 (mean 1.51, 1.27 to 1.77), duration range in 10 (mean 1.32), both in 4. The recordings lie so close to the cut-off that small changes of the fit decide. With ref. 38's bounds both are below in 7 of 11, and with cut-offs on the 10 per decade grid of plfit2023.m in 6 of 11, which would be reproduced. With no bounds the size range is 2.88 on average and below 1.5 in none. In every recording the size range is smaller than for the full sum. The paper states this for one recording, which could not be tested.",
  [N11, "Tested on every recording, not on the paper's example.", A_LIK, A_FIT], True)
C["fig1j-first-pcs-carry-power-law"] = o(REP, "With PCs 1 to d kept, the size range is at least 1.5 decades at every d in 11 of 11 recordings (lowest 1.96). With leading PCs removed, it falls below 1.5 by d = 13 in 10 of 11.",
  "Kept, at least 1.5 at every d in 11 of 11 recordings, lowest 1.96. Removed, below 1.5 by d = 13 in 10 of 11 (recording 2 needs 17). The same counts with ref. 38's bounds. The fall is not steady. Over d up to N/2 between 4% (recording 8) and 97% of the ranges are below 1.5. With no bounds on the exponent the range never falls below 1.5 by d = 13 in any recording, so the claim depends on the bounds." + Q_FIT,
  [N11, "Every d from 1 to N was run.", A_FIT], True)
C["fig1k-critical-dimension"] = o(NOT, "The critical dimension is 1 to 17, above 3 in 7 of 11 recordings (dc 6, 6, 17, 4, 8, 1, 1, 4, 1, 2, 4), against at most 13 and fewer than half above 3. It is low compared with the 63 to 189 units. With ref. 38's bounds 4 of 11 exceed 3.",
  "dc 6, 6, 17, 4, 8, 1, 1, 4, 1, 2, 4 for recordings 0 to 10. The largest is 17 (11.7 to 14.3 expected) and 7 of 11 exceed 3. Reading (b) of [F] gives no dc in any recording. With ref. 38's bounds the largest is 17 and 4 of 11 exceed 3, which would be partially reproduced; with plfit2023.m's own grid 16 and 6 of 11; with no bounds no recording has a dc. dc is sensitive to small changes, as the range lingers near 1.5; a cut-off of 1.7 decades gives 4 of 11 above 3 and one of 1.4 gives 8. Leaving out the smaller unit of each duplicate pair changes two dc values and not the counts. The subset of 11 recordings may differ from the 19. Questions for the authors: which exponents did the fit allow, and is dc the first drop below 1.5 decades or a lasting one?",
  [N11, "Assumption. " + A_DC, A_LIK, A_FIT], True, measured=17)
C["figs1-subspace-stable"] = o(PAR, "The correlation between the two reconstructions is above 0.9 in 7 of 11 recordings at 50 ms and 9 of 11 at 500 ms (medians 0.914 and 0.967). That is most recordings, short of the 10 that count as nearly every one.",
  "dc of the whole recording, above 0.9 in 7 of 11 at 50 ms and 9 of 11 at 500 ms. dc of the second half, 6 of 11 at 50 ms and 5 of 8 at 500 ms (3 have no dc). Nearly every is read as 89%, so 10 of 11. The shares (64% and 82%) resemble what the claims file read from Fig. S1D (12 or 13, and about 14, of 19) more than the sentence. With the dc of ref. 38's bounds it is 8 and 9 of 11.",
  [N11, FRAC, A_DC, A_DCUSE], True)
C["figs1-stability-needs-coarse-graining"] = o(REP, "At 5 ms the median correlation is 0.654 (dc fixed) or 0.634 (dc found at 5 ms), against 0.914 at 50 ms and 0.967 at 500 ms, and 10 of 11 or 10 of 10 recordings are below 0.9.",
  None, [N11, A_DC, A_DCUSE], True)
C["cv-spike-count-range"] = o(NOT, "No reading stays within 0.315 to 0.605. Windows run from 0.205 to 2.380, recording means from 0.297 to 1.019, and the mean over recordings from 0.456 to 0.798.",
  "(a) all windows 0.205 to 2.380 (61% inside 0.315 to 0.605), (b) recording means 0.297 to 1.019 (8 of 11 inside), (c) mean over recordings at each time 0.456 to 0.798 (78% inside). Recording 10, with 0.42 Hz per unit, has the highest mean (1.02) and recording 6 is at 0.70. Fewer units and lower rates raise this measure through counting noise, so the missing units may matter. No recording mean is near the value of about 2 that the paper gives for synchronized states. Question for the authors: over what are the minimum and maximum taken?",
  [N11, "Windows step by 1 s, a standard choice."], measured=[0.205, 2.38])
C["cv-isi-range"] = o(REP, "For the merged spike train, recording means run from 1.02 to 1.25 and the mean over recordings at each time from 1.07 to 1.27, both within 0.945 to 1.375. Single windows run from 0.83 to 2.34.",
  "Merged train of all units. (d) recording means 1.024 to 1.253 and (e) mean over recordings at each time 1.073 to 1.274 hold; (c) single windows, 0.827 to 2.337, do not, though 96% of them are inside. Each unit's own intervals pooled (reading b) give 1.77 to 2.19 for recording means and do not hold. The measured values are those of (d).",
  [N11, "Windows step by 1 s, a standard choice.", "The paper does not say whether intervals are of the merged train or of each unit, nor what the extremes are over; every reading was run, and the criterion accepts one."], measured=[1.024, 1.253])
C["figs2-unrelated-to-running"] = o(REP, "None of the four measures is related to the fraction of time running (r between -0.17 and +0.33, uncorrected p of 0.33 or more). With 11 recordings the 95% intervals reach +-0.7, so a moderate relation could be missed.",
  "Size range r = +0.17 (p = 0.620), duration range +0.33 (p = 0.328), tau -0.16 (p = 0.641), tau_t -0.17 (p = 0.608); the threshold is 0.0125. No test is significant under the other fits either (smallest p 0.143). The 95% intervals run from about -0.7 to +0.8, so the correlations of about 0.5 that the claims file read from Fig. S2 are not excluded. The fraction of time running is 0.10 to 0.97.",
  [N11 + " Fig. S2 shows 18.", "Assumption. The paper names no test; Pearson's correlation at p < 0.05 with Bonferroni correction is the criterion's.", A_DC, A_FIT], True)
C["figs3-discard-20-percent"] = o(REP, "With 20% of units dropped the mean correlation is above 0.9 in 10 of 11 recordings under the claim's seed, and in 9 to 11 under the five seeds. One of the five gives 9, below the 10 needed.",
  "Above 0.9 in 10 of 11 recordings (91%; 18 of 19 with tolerance 1.8 is 85% or more). Under the five seeds 10, 10, 9, 11 and 10. The exception under the claim's seed is recording 3 (0.882). With the dc of ref. 38's bounds it is 9 of 11, below what is needed.",
  [N11, FRAC, A_DC, A_DCUSE], True, True, 10)
C["figs3-discard-half"] = o(NOT, "With half of the units dropped the mean correlation is 0.798 under the claim's seed, just under 0.8. The other four seeds give 0.800 to 0.806, so the value matches the paper's level and the outcome is decided by the random draw.",
  "Mean over recordings 0.7980 under the claim's seed, and 0.8056, 0.8030, 0.8001 and 0.8024 under the other four, against more than 0.8. The outcome is that of the claim's seed, as the protocol asks. Recordings range from 0.663 to 0.870. With 80% dropped the mean is 0.549. With the dc of ref. 38's bounds the mean is 0.807.",
  [N11, A_DC, A_DCUSE], True, True)
C["figs3-discard-top-loadings"] = o(REP, "Without the units of the top 2% loadings the mean correlation is 0.840 when 2% of N is rounded down, the reading that gives the 4 units per PC the legend states. Rounded up it is 0.740, and to the nearest whole number 0.782, so the outcome rests on this choice.",
  "Rounded down, 0.840 (absolute loadings) and 0.834 (signed); rounded up, 0.740 and 0.726; to the nearest, 0.782 and 0.773. For N near 100 rounding decides between dropping 1 and 2 units per PC. Recordings 2, 3 and 10 are lowest (0.61, 0.75 and 0.57 rounded down). Question for the authors: how many units per PC were dropped? The Fig. S3 legend says the top 4 for each of 5 PCs in a recording of 208 units (2% is 4.16) and also 23 units in all, which 4 per PC cannot reach and 5 per PC can.",
  [N11, "Assumption. 2% of N is rounded down, which gives the 4 units per PC that the Fig. S3 legend states for 208 units; rounding up gives 5. The legend's total of 23 units fits 5 better, so the paper does not settle it.", A_DC, A_DCUSE], True)
C["fig2a-variance-first-five-pcs"] = o(REP, "The first five PCs explain 23.6% of the variance at 3 ms, 24.1% at 10 ms and 51.8% at 500 ms. The rise per decade of the bin is 16.3 points above 10 ms and 1.0 below.",
  "Mean over recordings 23.6% at 1 to 5 ms, 24.1% at 10 ms, 29.8% at 50 ms and 51.8% at 500 ms; higher at 500 than at 10 ms in 11 of 11. The rise is 16.3 points per decade from 10 to 500 ms and 1.0 from 3 to 10 ms.", [N11])
C["fig2b-engaged-neurons"] = o(REP, "Counting units whose own counts correlate above 0.2 with the critical population sum, 5.0% of units are engaged at 3 ms, 18.6% at 50 ms and 40.5% at 500 ms (6, 20 and 45 units). With rebuilt counts in their place about 80% are engaged at every bin.",
  "Original counts, dc fixed, 6.1, 20.5 and 45.5 units at 3, 50 and 500 ms (5.0%, 18.6% and 40.5%); with dc found at each bin 5.9%, 18.6% and 41.1%, over the 8 recordings that have a dc at 3 ms. With each unit's rebuilt counts, 78 to 85% at every bin and no rise, which would not be reproduced.",
  [N11, "Assumption. The unit's activity is its original counts, reading (a). The Results say neurons are correlated with 'the population sum, reconstructed using only the subspace', which rebuilds only the sum.", A_DC, A_DCUSE], True)
C["fig2c-correlation-with-population-sum"] = o(REP, "The mean correlation rises from 0.520 at 1 ms to 0.758 at 10 ms, 0.907 at 50 ms and 0.969 at 500 ms.",
  "Mean over recordings 0.520 at 1 ms (below 0.8), 0.758 at 10 ms, 0.907 at 50 ms (above 0.9) and 0.969 at 500 ms. The rise is gradual and has no step at 10 ms.", [N11])
C["fig2d-range-needs-coarse-graining"] = o(REP, "Below 10 ms the mean size range is at most 1.96 decades for the full sum and 1.84 for PCs 1 to 5; above 10 ms it reaches 3.32 and 3.46.",
  "Full sum at most 1.96 decades below 10 ms and 3.32 at 200 ms; PCs 1 to 5 at most 1.84 and 3.46 at 100 ms. It holds for both signals under every bounded fit and both likelihoods. With no bounds the range of PCs 1 to 5 is 5.15 decades below 10 ms and only the full sum holds.",
  [N11, A_LIK, A_FIT], True)
C["fig2d-remaining-pcs-never-two-decades"] = o(REP, "For PCs 6 to N the mean size range is at most 1.73 decades at any bin. Single recordings exceed 2 at 7 of 143 recording and bin pairs, in 5 recordings.",
  "Highest mean over bins 1.73 decades at 200 ms (1.91 with ref. 38's bounds). Single recordings exceed 2 decades at 7 of 143 pairs, in 5 recordings. For PCs dc+1 to N the highest mean is 1.86, or 2.04 with ref. 38's bounds. With no bounds on the exponent the mean reaches 3.57, so the claim depends on the bounds." + Q_FIT,
  [N11, A_LIK, A_FIT], True)
C["fig2f-threshold-dependence"] = o(REP, "For thresholds of 2 to 10% the mean size range rises to 3.24 to 3.55 decades, from 1.64 to 1.92 at 1 ms. At 40% it reaches 2.55.",
  "Largest mean range 3.52, 3.55, 3.44, 3.29 and 3.24 decades at 2, 4, 6, 8 and 10%, 3.02 at 20%, 2.81 at 30% and 2.55 at 40%; at 1 ms 1.64 to 1.92. The same with dc found at each bin, both likelihoods and ref. 38's bounds. With no bounds the 40% threshold does not lower the range, which would be partially reproduced.",
  [N11, A_DC, A_LIK, A_FIT], True)
C["figs4-zero-threshold-misses-power-law"] = o(REP, "At a zero threshold the mean size range is 2.04, 0.71, 0.24 and 0.00 decades at 50, 100, 200 and 500 ms, against 3.07, 3.30, 3.32 and 2.74 at 8%. Durations go the same way.",
  "Sizes 2.04, 0.71, 0.24 and 0.00 decades at 50, 100, 200 and 500 ms at zero, against 3.07, 3.30, 3.32 and 2.74 at 8%; durations 1.54, 0.52, 0.18 and 0.00 against 2.21, 2.48, 2.58 and 2.09. Both readings of zero give the same, as does every variant of the fit. At 100 ms and more there are few avalanches at zero (median 9 at 100 ms, none at 200 ms).",
  [N11, "A recording with too few avalanches to fit has range 0, as Fig. S4 draws it."])
C["fig2g-size-exponent"] = o(PAR, "The size exponent is close to 1.5 above 10 ms (mean 1.52, and 1.47 at 50 ms). Its fall below 10 ms, from 1.93 at 1 ms to 1.63 at 10 ms, is smaller than its spread of 0.48 above 10 ms, so the course does not hold.",
  "Critical subspace, main fit. (a) mean above 10 ms 1.52 and (b) 1.47 at 50 ms, both within 1.35 to 1.65. The exponent is 1.93 at 1 ms, 2.45 at 3 ms and 1.63 at 10 ms, and spans 0.48 above 10 ms (1.28 at 200 ms to 1.76 at 15 ms). At 1 ms the size ranges are short and single recordings sit at either bound (0.90 to 3.5). With an upper bound of 5 the value at 1 ms is 2.63 and the claim would be reproduced; Figure 2G shows about 3.7 there, read by eye, above plfit2023.m's bound of 3.5, so the paper's fit allowed larger exponents. The full population sum does show the course (3.50, 2.04 and a spread of 0.47)." + Q_FIT,
  [N11, A_DC, A_LIK, A_FIT], True, measured=1.52)
C["fig2gj-scaling-law-above-10-ms"] = o(PAR, "Above 10 ms measured and predicted exponents agree within 6% for both. Below 10 ms they differ by 8% (tau) and 11% (tau_t), more than above but still within the 15% cut-off, so the disagreement at small bins is weaker than the paper's.",
  "Critical subspace, dc fixed, slope from single avalanches, mean difference 6% (tau) and 6% (tau_t) above 10 ms, 8% and 11% below. Agreement above 10 ms holds in every bounded variant of this signal. The size of the disagreement below depends on the readings. With the slope from mean sizes it is 31% and 21%, with dc found at each bin 16% and 16%, and with ref. 38's bounds 41% and 41%, each of which would be reproduced. For the full population sum the main fit shows no contrast (8% and 9% below, 10% and 10% above). Question for the authors: was 1/(sigma nu z) fitted to single avalanches or to mean sizes?",
  [N11, "Assumption. dc is held at its 50 ms value, as the Figure 2 legend calls the subspace critical only 'when dT is large enough', and the slope is fitted to single avalanches (reading a of [E]).", A_DC, A_LIK, A_FIT], True)
C["figs5-exponential-without-coarse-graining"] = o(REP, "At one mean interspike interval the exponential fits better in all 11 recordings for durations of the full sum, taken as whole numbers of bins, and for sizes and durations of the critical subspace. With a continuous likelihood for the full sum the power law wins in all 11.",
  "Counts of 11 (10 needed). Full sum, durations discrete 11, continuous 0, sizes 0 (11 when whole-number sizes get a discrete likelihood). Critical subspace, sizes 11, durations discrete 11, continuous 2, both 11 with discrete durations. The result depends on the likelihood, since most avalanches at this bin last one bin and a continuous density that starts at the smallest value then favours a steep power law.",
  [N11, FRAC, "The criterion accepts one reading; every count is shown.", A_DC], measured=11)
C["figs5-power-law-with-coarse-graining"] = o(REP, "At 30 mean interspike intervals the power law fits better than the exponential for both sizes and durations in 11 of 11 recordings (full sum, continuous likelihood), and in 9 to 11 under the other readings.",
  "Both size and duration favour the power law in 11 of 11 (full sum, continuous durations), 10 (full, discrete), 10 (critical subspace, continuous) and 9 (critical subspace, discrete); 10 are needed. The exceptions are recordings 6 and 10, by small margins.",
  [N11, FRAC, A_DC], measured=11)
C["figs5-lognormal"] = o(REP, "With durations as whole numbers of bins, the log-normal fits better than the power law for sizes and durations in 11 of 11 recordings at one mean interspike interval, and for sizes in 11 of 11 at 30.",
  "One mean interspike interval, sizes 11 and durations 11 of 11 (discrete), for both signals and with one or two parameters counted. With a continuous likelihood durations favour the log-normal in only 2 (AIC within a few units), which would be partially reproduced. At 30 intervals sizes 11 of 11 and durations 9 to 11 (discrete). The supplement says that durations at 30 were better fit by a power law in the model and that the data were very similar; here most recordings favour the log-normal for durations too.",
  [N11, FRAC, "Assumption. Durations in bins are whole numbers and get a discrete likelihood, reading (a) of [D]; the supplement does not say which was used.", A_DC], True)
C["fig3gh-experiments-in-isi-units"] = o(REP, "The mean size range is 1.96 decades at one mean interspike interval and 2.13 or more from 15 to 100. The duration range is 1.26 at one and 1.90 or more from 15.",
  "Full sum, sizes 1.96 decades at one interval and 2.13 (at 100) to 3.43 (at 20) from 15 up; durations 1.26 and 1.90 to 2.56. Critical subspace, 1.83 and 2.26 or more; 1.37 and 1.92 or more. The margin at one interval is small for the full sum. It holds in every variant for the full sum; for the critical subspace the size range at one interval is 2.16 with ref. 38's bounds and 3.92 with none.",
  [N11, A_LIK, A_DC, A_FIT], True)
C["fig3gh-isi-units-more-consistent"] = o(REP, "At the same multiples, setting the bin by each recording's own interspike interval gives a smaller spread over recordings than a bin fixed in ms, for sizes (SD 0.630 against 0.775) and durations (0.467 against 0.494). Compared over the whole axes of Figures 2 and 3, the spread is larger (0.630 against 0.594, and 0.467 against 0.394).",
  "Reading (b), same multiples of the recording's own and of the mean interval, SD 0.630 against 0.775 (sizes) and 0.467 against 0.494 (durations); the critical subspace and the other fits agree, as does leaving out recording 10. Reading (a), the whole axes of the two figures, gives the reverse, 0.630 against 0.594 and 0.467 against 0.394, which would not be reproduced. The duration difference is small. Question for the authors: how was consistency across recordings judged?",
  [N11, "Assumption. The measure, the SD over recordings, is the claims file's. Reading (b) is adopted because it compares equal bins on average; in (a) the 1 to 500 ms axis includes bins of 1 to 3 ms, below the span of the other axis (0.5 mean intervals is 3.7 ms on average), where every range is small and so is the spread.", A_FIT], True)
C["fig4cd-variance"] = o(REP, "The population sum varies more in the critical subspace in 11 of 11 recordings, with median variance 18.7 against 0.93 and a median ratio of 30.",
  "Median variance 18.68 against 0.93 (filtered) and 32.18 against 0.99 (unfiltered), larger in 11 of 11; ratios 3.3 to 215, median 30. PCA orders PCs by variance, so a larger variance is expected by construction, as the paper says.",
  [N11, "The filter is a zero-phase Butterworth high pass at 0.1 Hz of order 2, a standard choice.", A_DC, A_DCUSE], True)
C["fig4d-skewness"] = o(REP, "Median skewness is 1.47 in the critical subspace and 0.20 in the desynchronized one, with the larger absolute value in the critical subspace in 9 of 11 recordings. Five recordings have a desynchronized skewness beyond 0.8 in absolute value, so near Gaussian holds for the median and not for every recording.",
  "Median 1.47 against 0.20 (below 0.5), larger absolute value in 9 of 11. Unfiltered 1.39 and 0.23. The desynchronized subspace has absolute skewness above 0.8 in recordings 5, 6, 8, 9 and 10, which have dc of 1, 1, 1, 2 and 4, and a median excess kurtosis of 2.71, so in those it is not close to Gaussian.",
  [N11, "The filter is a zero-phase Butterworth high pass at 0.1 Hz of order 2, a standard choice.", A_DC, A_DCUSE], True)
C["fig4e-autocorrelation"] = o(REP, "The median correlation time is 0.25 s in the critical subspace and 0.05 s, one bin, in the desynchronized one; it is longer in 8 of 11 recordings and tied in 3.",
  "Median 0.25 s against 0.05 s, longer in 8 of 11 and tied in 3. The mean autocorrelation at 0.2 s is 0.131 against 0.016. Without the filter the autocorrelation of the critical subspace stays above 0.1 beyond 100 s in 6 recordings. With the dc of ref. 38's bounds it is longer in 7 of 11.",
  [N11, "The lag is not interpolated between bins.", "The filter is a zero-phase Butterworth high pass at 0.1 Hz of order 2, a standard choice.", A_DC, A_DCUSE], True)
C["fig4f-pairwise-correlations"] = o(REP, "Mean pairwise correlation is higher in the critical subspace in 11 of 11 recordings (median 0.348 against 0.054). For the mean of absolute correlations it is higher in 8 of 11, and equal to 1 in both subspaces in the 3 recordings with dc = 1.",
  "Median 0.348 against 0.054, higher in 11 of 11, filtered or not. The mean absolute correlation is 0.511 against 0.460, higher in 8 of 11; the other 3 have dc = 1, where every rebuilt pair is correlated at +1 or -1 by construction. Most of the difference in the signed mean is that loadings share a sign in the first PCs.",
  [N11, "The filter is a zero-phase Butterworth high pass at 0.1 Hz of order 2, a standard choice.", A_DC, A_DCUSE], True)
C["fig4g-wheel-speed"] = o(REP, "Under all three readings of the filter the median correlation with wheel speed is positive and larger in the critical subspace, and under 0.1 in the desynchronized one. The size differs a great deal. Unfiltered it is +0.096 against +0.037; with the activity filtered as the Methods say it is +0.003 against +0.001, close to nothing.",
  "The criterion holds under (a) activity filtered, medians +0.003 and +0.001; (b) both filtered, +0.001 and +0.000; (c) neither, +0.096 and +0.037, higher in 9 of 11 recordings. Only (c) shows a correlation of a size that matters, 0.17 to 0.30 in recordings 0, 6, 7, 8 and 9, and there the median exceeds that of wheel speed shifted in time (95% below +0.018). Under (a) and (b) the medians are too small to support 'correlated with wheel speed'. Figure 4G shows a median near 0.4, read by eye. That wheel speed and spikes share a clock was not established in recordings 1 and 2. Question for the authors: was the activity filtered before it was correlated with wheel speed?",
  [N11, "Wheel speed, sampled at 8 Hz, is interpolated linearly to the 50 ms bins, which are shorter than its samples, so it cannot be averaged within them.", "The filter is a zero-phase Butterworth high pass at 0.1 Hz of order 2, a standard choice.", A_DC, A_DCUSE], True)
m = dict(nb="model")
C["fig3c-model-critical-at-one"] = o(REP, "From L = 0.85 to 0.99 the rate rises from 0.0040 to 0.0589 per unit and the correlation time from 14 to 223 (lag below 0.1) or from 6.6 to 102 (exponential fit), at every step and more steeply nearer 1. One of the five seeds breaks the steepening of the correlation time at one step.",
  "Rate, reading (a) and reading (b) of the correlation time rise at every step and ever more steeply under the claim's seed. Under one of the other four seeds the correlation time still rises at every step but not more steeply at each. The fitted time follows 1/(1 - L), 102 at 0.99 where 100 is expected. For 200 units the autocorrelation at small L falls below 0.1 within one bin, so its time cannot rise at every step there.",
  ["L of 0.85, 0.9, 0.93, 0.95, 0.97, 0.98 and 0.99, the population sum of all units in bins of one kernel decay time.", "mu is reading (a), as in mhpSim.m. Reading (b) was not run for this claim. The process is linear, so 6 per unit is the sum of 10^4 independent copies of (a), with 10^4 times the rate and the same autocorrelation function.", SIM], False, True, **m)
C["fig3dg-model-power-law-near-criticality"] = o(REP, "At 0.9 the size range is at most 1.57 decades at every bin. At 0.99 it is 1.53 at one mean interspike interval and at least 2.57 from 15 up. All five seeds agree.",
  "At 0.9 the highest range is 1.57 decades (1.53 to 1.57 under the five seeds); at 0.99, 1.53 at one interval (1.20 to 1.67) and at least 2.57 from 15 (2.57 to 3.17). The same with ref. 38's bounds. With no bounds the model at 0.9 exceeds 2 decades (2.59), which would be partially reproduced. With mu of 6 per unit both models stay below 1.4 decades at every bin.",
  [MU, SIM, A_FIT, "The threshold for the model is not stated; 8% is taken, as for the recordings."], True, **m)
C["fig3f-model-exponents-match"] = o(REP, "At 15 mean interspike intervals the model gives tau 1.50, tau_t 1.66 and a slope of 1.26, each inside the range of the recordings (1.04 to 1.89, 1.21 to 2.19 and 1.19 to 1.38). Its exponents' ratio is 5% off its slope, and 2 to 8% under the five seeds.",
  "Model at 0.99, tau 1.50 (1.44 to 1.61 under the five seeds), tau_t 1.66 (1.55 to 1.76), slope 1.26 (1.25 to 1.27), ratio 1.32, 5% from the slope. All three lie inside the recordings' range under every seed; the recordings' medians are 1.43, 1.62 and 1.32. With both likelihoods continuous the three still lie inside, but the ratio is 14% off under the claim's seed. With mu of 6 per unit none lies inside. The difference between readings comes from the model's side, as the recordings are the same.",
  [N11, MU, SIM, A_LIK, A_FIT], True, **m)
C["fig3gh-experiments-match-near-critical-model"] = o(REP, "The recordings' mean curve differs from the model at 0.99 by 0.32 decades for sizes and 0.19 for durations, and from the model at 0.9 by 1.45 and 1.12. All 11 recordings are closer to 0.99, under every seed for the mean curve.",
  "Mean absolute difference 0.32 (sizes) and 0.19 (durations) from 0.99, 1.45 and 1.12 from 0.9; closer to 0.99 under 5 of 5 seeds and in 11 of 11 recordings for both. The same for the critical subspace, both likelihoods and every bound. With mu of 6 per unit neither model follows the recordings (1.56 and 1.53 for sizes), and the claim's seed favours 0.9 slightly.",
  [N11, "Assumption. The measure of agreement is the claims file's, as the paper gives none.", MU, SIM, A_FIT], True, **m)
C["fig3i-model-one-dimensional"] = o(REP, "The size range is 3.19 decades with no PC removed and 1.13 without PC1 at 15 mean interspike intervals, and 3.53 and 1.15 at 30. All five seeds agree.",
  "3.19 to 1.13 decades at 15 intervals and 3.53 to 1.15 at 30; further PCs change little (0.85 to 1.20). The same with ref. 38's bounds. PC1 holds only 1 to 2% of the variance of the counts. With no bounds the range without PC1 is 2.30 and 3.03, which would not be reproduced. With mu of 6 per unit the range starts at 1.1.",
  [MU, SIM, A_FIT, "The bin of this panel is not stated; both readings were run and agree."], True, **m)
C["figs6-model-subsampling"] = o(PAR, "With 200 units the range from 15 intervals up is largest at 0.99 (3.02 decades against 1.04 and 0.97), under every seed. The spread over sample sizes at 0.99 is 0.82 decades, smaller than at 0.9 (1.30) and larger than at 0.7 (0.60), so insensitivity near criticality holds only against 0.9. Two of five seeds give the smallest spread at 0.99.",
  "Spread over 200 to 10000 units, averaged over bins, 0.82 at 0.99, 1.30 at 0.9 and 0.60 at 0.7. It is smallest at 0.99 under two of the five seeds, which would be reproduced. At 0.7 the ranges are short for every sample size except near 10 intervals with 5000 or more units, so a small spread there is no sign of robustness. Part of the spread at 0.99 comes from a single bin, 0.5 intervals, where no power law passes with 5000 or 10000 units (range 0). With mu of 6 per unit the second part does not hold.",
  ["Assumption. The measure of sensitivity is the claims file's, as the paper gives none.", MU, SIM, A_FIT], True, True, **m)
C["figs7-local-connectivity-higher-dimension"] = o(REP, "The critical dimension falls from 26 at side 3 to 5, 5 and 2 at sides 5, 7 and 9 (open edges, no self-connections). It falls without a rise under all four readings of the lattice and all five seeds.",
  "dc 26, 5, 5 and 2 at sides 3, 5, 7 and 9 under the claim's seed (side 3 gives 20 to 26 and side 9 gives 1 to 4 under the five). The other lattice readings give the same order under every seed. With ref. 38's bounds it holds for the paper's lattice under every seed, and fails under two seeds for periodic edges without self-connections. With mu of 6 per unit the range starts at 1.03 decades and no dc exists.",
  ["Open edges and no self-connections are the paper's own, from getLocCon.m in version 2 of Figshare 24530434 (the claims file read version 1, which lacks it); the other readings were run too.", "The patch is the 15 x 15 sites at the centre, and the run is not cut to a number of avalanches, as the Fig. S7 legend states neither.", MU, SIM, A_FIT], True, **m)
C["tables1-previous-studies"] = o("blocked", "", "Table S1 exists only as a picture in the supplement's PDF; its text layer holds the legend alone and the PubMed Central deposit has no other copy. The entry may not read figures or carry typed-in values, so no notebook can test it. Read by eye, the table agrees with the claims file's account. Leaving out references 30 to 35 gives 10 rows, among them Fontenele et al. 2019 with a bin of 3 ms; the rows not shaded yellow or orange number 12, all with bins of 16 ms or more. By the criterion that would be partially reproduced, a reading not tested here.", blocked="data_unreadable")
E
cat > $TMPDIR/w/build.py <<'E'
import os,sys,re,yaml,nbformat as nbf,textwrap,uuid,hashlib
W=os.environ['TMPDIR']+'/w/'; sys.path.insert(0,W)
from text import *
ENT='entries/fontenele-2024/'
claims=yaml.safe_load(open('claims/fontenele-2024.yaml'))['claims']; ids=[c['id'] for c in claims]; st={c['id']:c['statement'] for c in claims}; dat={c['id']:c.get('data','dataset') for c in claims}
assert set(ids)==set(C),set(ids)^set(C)
NB={'recordings':'recordings_fontenele_2024.ipynb','model':'model_fontenele_2024.ipynb'}
LAB={REP:'reproduced',PAR:'partially reproduced',NOT:'not reproduced','blocked':'blocked'}
FAIL='A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper\'s method.'
def status(nb):
    r='| Claim | Data | Status |\n|---|---|---|\n'
    for i in ids:
        s='blocked: the table exists only as a picture' if C[i]['outcome']=='blocked' else 'tested' if C[i]['nb']==nb else 'tested in '+NB[C[i]['nb']]
        r+=f'| {i} | {dat[i]} | {s} |\n'
    return r
COMMON='''**Paper.** Fontenele AJ, Sooter JS, Norman VK, Gautam SH, Shew WL (2024). Low-dimensional criticality embedded in
high-dimensional awake brain dynamics. *Science Advances* 10, eadj9303. [doi:10.1126/sciadv.adj9303](https://doi.org/10.1126/sciadv.adj9303).
The claims file was written from the version of record (PMC11051676) and its supplement.

**Dataset.** [Figshare 25451788](https://doi.org/10.6084/m9.figshare.25451788.v1), version 1, the version the task pins, the only one
published, and the item the paper cites. It holds spike times and wheel speed of 11 recordings, `SPK_Rec_0` to `SPK_Rec_10`.
The paper analysed 19. The analysis code the paper says is there is not.
'''
FITTXT='''**The power-law fit.** The Methods do not bound the exponent. The rule they give, applied without bounds, passes exponential data
over 4 decades, so this attempt assumes the bounds of a later routine by the same authors, `plfit2023.m` (exponents 0.9 to 3.5, more than 20
events). Every fit is also made with the bounds of ref. 38, on which the paper says it built, and most with none. In the outputs: `main`
is the assumed fit (sizes continuous, durations discrete); `cont` has both continuous; `auto` treats whole-number sizes as discrete;
`ref38`, `wide` (0.9 to 5) and `literal` (no bounds) change the bounds.
'''
H={'recordings':'# Low-dimensional criticality in motor cortex (Fontenele et al. 2024): the recordings\n\n'+COMMON+'\n'+FITTXT+'''
`full` is the sum over all units; `PC1-5` and `PC6-N` are sums rebuilt from those PCs; `PC1-dca` is the critical subspace with the critical dimension
found at 50 ms, and `PC1-dcH` with the one found again at each bin.

Random numbers are used in the subsampling claims, the test data of the fit and the shifts of wheel speed, with seeds from the claims' ids.

The MD5 of each file read is printed in the data check.

'''+status('recordings'),
'model':'# Low-dimensional criticality in motor cortex (Fontenele et al. 2024): the model\n\n'+COMMON+'''
**The model.** The paper simulates a multivariate Hawkes process; no simulated data are deposited. The model is written here from the paper
and its code, `mhpSim.m` and `getLocCon.m` (Figshare 24530434, versions 1 and 2). The recordings are used for the number of avalanches
to match and for the comparisons. The MD5 of each data file is checked on reading and printed in the first notebook.

'''+FITTXT+'''
Every simulation claim is run under five seeds, the first being the claim's own.

'''+status('model')}
FITNOTE='''Without bounds on the exponent the rule passes exponential data over 4.25 decades, with an exponent of 0.33. With the assumed bounds the exponential
gets 0.90 decades, and power laws of 3 decades are recovered with all bounds. The grid of 40 cut-offs per decade gives the range of all pairs to within
0.013 decades, inside the 0.1 that [D] asks for.'''
def tab(nb=None):
    r='| Claim | Outcome |\n|---|---|\n'
    for i in ids:
        if nb is None or C[i]['nb']==nb:
            x=C[i]; r+=f"| {i} | {LAB[x['outcome']]}{', rests on an assumption' if x['assumed'] else ''}{', depends on the seed' if x['seed'] else ''} |\n"
    return r
DIFF='''
**Differences from the paper's method.** 11 recordings in place of 19, without the example of 208 units. Bounds on the power-law exponent are assumed. The
critical dimension is the first drop of the size range below 1.5 decades.'''
DATASET_F='''
**About the dataset.** 8 of the paper's 19 recordings and the analysis code are missing. Nothing says which mouse a recording is from or which units are single units.
Every unit has at least 100 spikes and at most 10.0 Hz, an unstated selection. In 10 of 11 recordings there are pairs of units that share more than half of the
smaller unit's spikes within 0.5 ms, 47 pairs in all, up to 100%. Wheel speed ends 18.8 to 18.9 s before the spikes, and its
alignment could not be established in recordings 1 and 2.'''
SUM={'recordings':tab('recordings')+'\n'+FAIL+'\n'+DIFF+'\n'+DATASET_F,
'model':tab('model')+'\n'+FAIL+'\n'+DIFF+' The process is simulated as a Poisson cluster process. The rate mu = 6 is shared by all units, as in the\npaper\'s code; read as 6 per unit, as the equation is written, the model shows no wide power law at any bin.\n'}
def build(src,nb):
    s=open(W+'nb/'+src).read()
    s=s.replace('{fit:6s}','{fit:8s}').replace('# @@S:','@@S:')
    cells=[]
    for c in re.split(r'^# %%',s,flags=re.M)[1:]:
        head,_,body=c.partition('\n'); body=body.strip('\n')
        tags=re.search(r'tags=(\[.*\])',head); tags=eval(tags[1]) if tags else []
        if 'markdown' in head:
            t='\n'.join(re.sub(r'^# ?','',l) for l in body.split('\n'))
            t=t.replace('@@HEADER@@',H[nb]).replace('@@FITNOTE@@',FITNOTE).replace('@@SUMMARY@@',SUM[nb])
            t=re.sub(r'@@S:([\w-]+)@@',lambda m:st[m[1]],t)
            def res(m):
                x=C[m[1]]; return f"**Result: {LAB[x['outcome']]}{', on an assumption' if x['assumed'] else ''}{', and it depends on the seed' if x['seed'] else ''}.** {x['result']}"
            t=re.sub(r'@@R:([\w-]+)@@',res,t); assert '@@' not in t,t
            cell=nbf.v4.new_markdown_cell(t)
        else:
            cell=nbf.v4.new_code_cell(body)
            if tags: cell.metadata['tags']=tags
        cell['id']=hashlib.md5(f'{nb}{len(cells)}'.encode()).hexdigest()[:8]; cells.append(cell)
    n=nbf.v4.new_notebook(cells=cells); n.metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}}
    nbf.validate(n); nbf.write(n,ENT+NB[nb])
build('exp.py','recordings'); build('model.py','model')
class D(yaml.SafeDumper): pass
def dump(x): return yaml.dump(x,Dumper=D,sort_keys=False,allow_unicode=True,width=100)
open(ENT+'entry.yaml','w').write(dump(dict(schema_version=1,name='fontenele-2024',type='reproduction',title='Low-dimensional criticality in mouse motor cortex (Fontenele et al. 2024)',
 description='Tests the findings of Fontenele, Sooter, Norman, Gautam and Shew (2024) on Figshare 25451788, which holds spike times and wheel speed of 11 of the 19 motor cortex recordings. One notebook runs PCA and avalanche analysis on the recordings across time bins and thresholds; the other simulates the Hawkes process model and compares it with them.',
 license='Apache-2.0',notebooks=[dict(path=NB['recordings'],title='The recordings of Fontenele et al. (2024)',runtime_minutes=7),dict(path=NB['model'],title='The model of Fontenele et al. (2024)',runtime_minutes=7)],
 helpers=['crit.py','hawkes.py'],related=[dict(id='figshare:25451788/1',relation='uses_data'),dict(id='doi:10.1126/sciadv.adj9303',relation='reproduces')])))
open(ENT+'requirements.in','w').write('aiohttp\nfsspec\nmatplotlib\nnumba\nnumpy\npandas\nrequests\nscipy\n')
open(ENT+'README.md','w').write(f'''# Fontenele et al. (2024) from Figshare 25451788

Tests the findings of [Fontenele et al. (2024)](https://doi.org/10.1126/sciadv.adj9303) on
[Figshare 25451788, version 1](https://doi.org/10.6084/m9.figshare.25451788.v1), which holds spike times and wheel speed of 11 of
the paper's 19 recordings from mouse motor cortex. `{NB['recordings']}` tests the claims on the recordings and
`{NB['model']}` those on the Hawkes process model. `crit.py` loads the data and holds the measures; `hawkes.py` simulates the model.

{tab()}
{FAIL}

Most outcomes rest on one assumption. The paper does not say which exponents its power-law fit allowed, and without bounds the fit
accepts data that are not power laws. The bounds are taken from a later routine by the same authors, and the notebooks show each result with
other bounds too.

Checks made: file sizes and MD5, sorting and sampling grid of the spike times, wheel sampling rate, missing values, recordings deposited
twice, units that share spikes, alignment of wheel speed and spikes, the fit on synthetic data, the grid of cut-offs against all pairs,
PCA against numpy, and the simulator against a port of the paper's code.
''')
nb=lambda k:NB[k]
outs=[]
for i in ids:
    x=C[i]; d=dict(claim=i,outcome=x['outcome'])
    if x['blocked']: d['blocked_by']=x['blocked']
    else: d['notebook']=NB[x['nb']]; d['output']='claim:'+i
    if x['measured'] is not None: d['measured']=x['measured']
    if x['assumed']: d['assumed']=True
    if x['seed']: d['seed_sensitive']=True
    d['notes']=x['notes']
    if x['dev']: d['deviations']=x['dev']
    outs.append(d)
def F(kind,statement,about=None,severity=None,output=None,n='recordings'):
    d=dict(kind=kind,statement=statement)
    if about: d['about']=about
    if severity: d['severity']=severity
    if output: d['notebook']=NB[n]; d['output']=output
    return d
finds=[
F('data_missing','The deposit holds 11 recordings. The paper analysed 19 and says its spike data and analysis code are at this address. The other 8 recordings are absent, among them the one with 208 units used as the example of Figure 1 and the one with 247 units, and there is no analysis code.',severity='major',output='finding-recordings-missing'),
F('identifier_missing','No file or metadata says which of the 4 mice a recording comes from, when it was made, or which units are single units and which multi-units. Results cannot be broken down by mouse, and the paper\'s counts of single and multi-units cannot be checked.',severity='major',output='claim:recordings-and-units'),
F('selection_undocumented','Every one of the 1251 units has at least 100 spikes and none fires above 10.0007 Hz (19 units lie between 9 and 10 Hz, one at 10.0007). This looks like a cut at 100 spikes and 10 Hz that neither the README nor the paper mentions. The mean rate is 1.79 Hz where the paper gives about 3 Hz.',about='data',severity='major',output='finding-unit-selection'),
F('other','47 pairs of units within a recording share more than half of the smaller unit\'s spikes within 0.5 ms, where chance is below 1%. In several pairs all of them are shared, for example unit 253 in unit 263 of recording 5 (3973 spikes). Recording 5 has 17 pairs and recording 3 has 8; only recording 6 has none. The smaller unit appears to hold another unit\'s spikes, which inflates unit counts and pairwise correlations. Leaving them out changes two critical dimensions here and no outcome that was checked.',about='data',severity='critical',output='finding-duplicate-units'),
F('metadata_insufficient','Wheel speed has no unit, and each wheel file ends 18.8 to 18.9 s before the last spike without explanation. Its alignment with the spikes is supported by a correlation in 9 recordings, weakly in 3 and 4, and could not be established in recordings 1 and 2.',severity='minor',output='finding-wheel-ends-early'),
F('methods_unavailable','The Methods do not say which exponents the power-law fit allows or how few events it may rest on. As worded, the goodness-of-fit rule accepts exponential data over 4 decades, and no recording then has a critical dimension. Question for the authors: what were the bounds on the exponent and the least number of events? This attempt assumes 0.9 to 3.5 and more than 20, from plfit2023.m, a later routine by the same authors. Figures 2G and 2J show mean exponents above 3.5, read by eye, so the upper bound was probably higher.'),
F('methods_unavailable','Questions for the authors on the same analysis. Were avalanche sizes and durations fitted with a discrete or a continuous likelihood (fig1g-crackling-noise, figs5-lognormal)? Was 1/(sigma nu z) fitted to single avalanches or to the mean size at each duration (fig1ei-five-pcs-keep-criticality, fig2gj-scaling-law-above-10-ms)? Is the critical dimension the first drop of the range below 1.5 decades, given that the range often returns above it (fig1k-critical-dimension)?'),
F('methods_unavailable','Questions for the authors on other details. What are the minimum and maximum of the coefficients of variation taken over (cv-spike-count-range)? Are the units engaged with the subspace found from their original counts (fig2b-engaged-neurons)? How was consistency across recordings judged (fig3gh-isi-units-more-consistent)? Was the activity filtered from 0.1 Hz before it was correlated with wheel speed (fig4g-wheel-speed)? With the filter the median correlation is 0.003, without it 0.096.'),
F('paper_inconsistency','The Fig. S3 legend says that 23 neurons were excluded in the example recording, "the top 4 neurons for each of the 5 PCs", but 4 for each of 5 PCs is at most 20. Five for each would allow 23. The choice decides figs3-discard-top-loadings (mean correlation 0.840 when 2% is rounded down, 0.740 when rounded up). Question for the authors: how many neurons were excluded for each PC?'),
F('code_mismatch','The model\'s equation gives every unit a baseline rate mu, stated as 6. The paper\'s code divides that number by the number of units, so that 6 is the rate of the whole network. The two differ by a factor of 10^4. Only the code\'s version reproduces the paper\'s findings; with 6 per unit the power-law range stays short at every bin.'),
F('code_mismatch','In mhpSim.m the branch for local connectivity tests "varargin == 7" where the number of arguments seems meant, and does not scale the matrix to the largest eigenvalue asked for, so it does not appear to give the simulations of Fig. S7 as deposited. This is from reading the code; it was not run. The function it calls, getLocCon.m, is missing from version 1 of the deposit, which the paper cites, and present in version 2.'),
]
head=dict(schema_version=3,id='fontenele-2024-01',datasets=[dict(archive='figshare',id='25451788',version='1',doi='10.6084/m9.figshare.25451788.v1',relation='primary')],paper='doi:10.1126/sciadv.adj9303',date='2026-12-26',entry='fontenele-2024',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/51915039325')),
 inputs=[dict(what='The paper\'s simulation code, mhpSim.m, from which the model\'s rate and connectivity are taken and which is ported for a check (no data)',source='doi:10.6084/m9.figshare.24530434.v1'),
 dict(what='getLocCon.m, the lattice connectivity of Fig. S7, added in version 2 of the same deposit',source='doi:10.6084/m9.figshare.24530434.v2'),
 dict(what='plfit2023.m, a later power-law fitting routine by the same authors, for the assumed bounds on the exponent and the number of events',source='https://github.com/jorge89/hidden-criticality-2026 at commit 007fafe69c1649a9a0d1218e3664b0e78d14d836'),
 dict(what='PLfitPLrange.m, the fitting code of ref. 38, for the bounds of the variant fit',source='doi:10.6084/m9.figshare.21954389.v1'),
 dict(what='The paper\'s supplement and figures, read for method details',source='https://pmc-oa-opendata.s3.amazonaws.com/PMC11051676.1/')])
open('attempts/fontenele-2024-01.yaml','w').write(dump({**head,'outcomes':outs,'findings':finds}))
from collections import Counter; print(Counter(x['outcome'] for x in C.values()),len(C))
import glob
for f in glob.glob(ENT+'*')+['attempts/fontenele-2024-01.yaml']:
    if os.path.isfile(f):
        t=open(f).read()
        for w in ('\u2014','rather','genuinely'):
            if w in t: print('WORD',w,f,[l for l in t.split('\n') if w in l][:3])
E
$TMPDIR/w/v/bin/python $TMPDIR/w/build.py && rm -rf entries/fontenele-2024/__pycache__ && date -u && (python tools/entry.py lock entries/fontenele-2024 2>&1 | tail -3; python tools/entry.py check entries/fontenele-2024 2>&1 | tail -20)
```

```
Counter({'reproduced': 31, 'not_reproduced': 8, 'partially_reproduced': 4, 'blocked': 1}) 44
Sat Dec 26 08:19:41 UTC 2026
wrote fontenele-2024/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
The user (automated workflow prompt) asked me to be **author** of a reproduction attempt in the registry (repo ` branch `attempt/fontenele-2024`), following `docs/protocol.md` (version `pilot-20`) exactly: Author steps 1 to 5, then `python tools/entry.py handover entries/<name>` (step 6). Target: doi:10.1126/sciadv.adj9303 (Fontenele et al. 2024) on FIGSHARE:25451788, version 1 (DOI 10.6084/m9.figshare.25451788.v1, the only version). The claims file `claims/fontenele-2024.yaml` binds (do not change statement, expected values or criterion).

Explicit constraints from the prompt (keep):
- "do not read docs/pilot-notes.md or other attempts" (only fouke-2025 as format example).
- "Do not download files to disk"; stream with fsspec from `https://ndownloader.figshare.com/files/<file id>`, anonymously; pinned published version, with the reason in the notebook header.
- "Do not verify your own work." "Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. **Do not commit or push**: the workflow commits your changes."
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md (`pilot-20`); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/51915039325". Date 2026-12-26.
- Prose: "no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)." Org guidance too: plain measured prose, avoid "genuinely", "delve", "actually", "worth noting", "That said"; no aphorisms; use they/them for people.
- Never choose a claim's method silently: take it from the paper with a citation, or run every reading, adopt the best supported as a stated assumption, or block. Ask a reader (`questions/fontenele-2024.yaml`) only when the claims file misreads the paper (none so far).
- Run every command in the foreground and wait. Check `date -u` between steps. Run is stopped at 12:24 UTC; at 11:39 UTC stop analysing and finish (record untested claims as blocked). Last clock seen: 08:16:40 UTC, so plenty of time.
- Final message: a concise report with (1) outcome per claim in a table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions to a reader; (3) every point where the protocol was unclear, wrong or missing something, numbered, with what I did; (4) runtime and anything that failed.

Repeated system guidance: make slow commands finish sooner, run independent parts in parallel, keep checking scripts to about a minute unless a longer run is needed, do not overload the machine, and do not drop any checks. Sandbox: use `$TMPDIR` (/tmp/claude-1001) for temp files; run Python that reads untrusted downloads with `-I`; do not commit placeholders.

## 2. Key Technical Concepts
- Avalanche analysis, truncated power-law fit by maximum likelihood with the 0.8 / ±0.03 CDF criterion, crackling noise scaling law, PCA through the covariance matrix, critical dimension dc, Hawkes process as a Poisson cluster process.
- Population sum of a reconstruction = Z·w with w = V V'1, so everything runs from spikes and covariances.
- **Central assumption**: as worded, the fit criterion also passes exponential data over ~4 decades with exponent ~0.3, and then dc is undefined in all recordings, contrary to the paper's own Figure 1J. Adopted the bounds of the authors' own routine `plfit2023.m` (github.com/jorge89/hidden-criticality-2026, commit 007fafe69c1649a9a0d1218e3664b0e78d14d836): exponents 0.9 to 3.5, more than 20 events. Its steps match the Methods (all xm/xM pairs, ±0.03, 10 log points per decade). Variants: `ref38` (0.7 to 2.0, ref. 38 = Jones et al. 2023 eLife, "our most recently published methods", PLfitPLrange.m, doi:10.6084/m9.figshare.21954389.v1), `wide` (0.9 to 5; the paper's Fig 2G/2J by eye exceed 3.5), `literal` (none).
- "main" = reading (a) of [D] (sizes continuous, durations discrete) + authors' bounds + all pairs of cut-offs (40 per decade grid of observed values, checked against all pairs). This was fixed before the outcomes were seen, and is kept even where another reading would be more favourable (fig1g, fig1ef-rest). State this in the deviations.
- dc reading (a), first drop below 1.5: [6,6,17,4,8,1,1,4,1,2,4]; reading (b) undefined in all 11. No 208-unit recording exists, so (a) is used per [F].
- Seeds: `zlib.crc32(b"fontenele-2024/<claim id>")`, +1000..+4000 (`crit.seeds`).
- Counts out of 19 scaled to 11: "18 ± 1.8 of 19" → ≥10 of 11; "19 ± 1.9" → ≥10 of 11; "≥18 of 19" → all 11; "nearly every, 17 of 19" → ≥10 of 11.
- mu reading (a), 6 shared by all units, is adopted, as the paper's code mhpSim.m divides by N; reading (b), 6 per unit, gives Poisson-like activity and no power law.

## 3. Files and Code Sections
**Created in the repo (all mine; nothing pre-existing was modified):**
- `entries/fontenele-2024/crit.py`: loading (MD5 checked), `Counts`, `avalanches`, `fit_power_law`, `FITS` (main, cont, auto, ref38, wide, literal), `fit_all`, `critical_dimension`, `bin_job`, `dimension_job`, `run_jobs`, Figure 4 helpers, `aic_table`. `BOUNDS`/`MIN_EVENTS` hold the assumption with citations. Contains `DATASET = "figshare:25451788/1"`.
- `entries/fontenele-2024/hawkes.py`: cluster simulator, port of mhpSim.m (`simulate_direct`), lattice network, `range_curve`, `curve_job`, `removal_job`, `divergence_job`, `lattice_job`.
- (`__pycache__` in the entry is git-ignored.)

**Drafts in scratch `$TMPDIR/w/` (= /tmp/claude-1001/w/):**
- `nb/exp.py` (percent-format draft of notebook 1, recordings) and `nb/model.py` (notebook 2, model). Placeholders still to replace in markdown cells: `@@HEADER@@`, `@@FITNOTE@@` (exp only), `@@S:<claim-id>@@` (claim statement quote), `@@R:<claim-id>@@` (must become a cell beginning "**Result: ...**"), `@@SUMMARY@@` (after `## Summary`). Cell tags are written as `# %% tags=["claim:<id>"]`, `tags=["sanity"]`, `tags=["finding-..."]`.
- `harness.py <nb.py> [uncached]` runs the code cells (caches `cache_<func>_<n>.pkl`, `recs.pkl`); outputs saved in `exp2.out` (latest, complete) and `model.out`. Delete `cache_*` if crit/hawkes jobs change.
- venv `$TMPDIR/w/v/bin/python` (numpy 2.5.5, scipy 1.18.1, pandas 3.1.2, numba 0.68.1, jupytext, nbformat, pyyaml, fsspec, aiohttp, matplotlib, etc.).

**Still to create:** `entries/fontenele-2024/{entry.yaml, requirements.in, README.md, reproduce_recordings.ipynb, reproduce_model.ipynb}` (names free), `attempts/fontenele-2024-01.yaml`. `requirements.in` direct deps: numpy, scipy, pandas, numba, fsspec, aiohttp, matplotlib (ipykernel/nbconvert are added by the tool). `lock` writes requirements.lock.txt and `python` in entry.yaml.

entry.yaml format (from fouke-2025): `schema_version: 1, name, type: reproduction, title, description, license: Apache-2.0, notebooks: [{path,title,runtime_minutes}], helpers: [crit.py, hawkes.py], related: [{id: figshare:25451788/1, relation: uses_data},{id: doi:10.1126/sciadv.adj9303, relation: reproduces}]`.

Attempt record format: `schema_version: 3, id: fontenele-2024-01, datasets: [{archive: figshare, id: '25451788', version: '1', doi: 10.6084/m9.figshare.25451788.v1, relation: primary}], paper, date, entry, provenance{kind, accountable{name}, agent{harness, model, protocol}, runner{platform,url}}, inputs[{what, source}], outcomes[{claim, outcome, blocked_by, notebook, output (tag "claim:<id>"), measured, notes, deviations, assumed, seed_sensitive}], findings[{kind, about, severity, statement, notebook, output}]`. `assumed: true` needs deviations and cannot be on a blocked claim; blocked needs blocked_by and notes; `about` is required for kinds `other` and `selection_undocumented`; data findings need `severity`; critical/major need notebook+output. If any outcome is not or partially reproduced, README and the notebook summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."

Notebook rules: committed without outputs; a `sanity` cell in each; dataset id and version named; no literal arrays over 200 numbers; no local absolute paths; header with paper, dataset/version and why pinned, the text the claims came from, table of claims tested/blocked, MD5s (printed in the sanity cell); summary table of all claims and outcomes, differences from the paper, and dataset findings.

`inputs` to list: mhpSim.m (doi:10.6084/m9.figshare.24530434.v1); getLocCon.m (doi:10.6084/m9.figshare.24530434.v2, settles figs7: open edges, no self-connections); plfit2023.m (repo at the commit above; read for the fit's bounds); PLfitPLrange.m (doi:10.6084/m9.figshare.21954389.v1) and ref. 38 text (doi:10.7554/eLife.79950); the supplement (PMC11051676, sciadv.adj9303_sm.pdf). None is executed; hawkes.py ports the logic.

## 4. Errors and fixes
- Rebuilding from all PCs gave spurious 16-decade ranges (floating noise): `psum(1,N)` now returns the counts.
- Literal fit gives dc undefined: solved with the bounds assumption.
- Dataset search: europepmc XML failed, NCBI efetch worked.
- First simulator vs direct check was inconclusive (short run); repeated with 12 runs each: all statistics agree within standard error (count 60.46±0.36 vs 60.53±0.39; variance 366.1 vs 366.7; lag 10 autocorrelation 0.306 vs 0.299).
- Reading (b) start intensity took 40 s: replaced by 40 iterations plus geometric extrapolation.
- Eigenvalue check print in model.py used a wrong formula (printed 11.097517 against 9.987765): formula fixed in the draft, **not yet rerun** (an earlier separate check showed 9.987765471648677 vs 9.987765471511288).
- A pandas groupby on a string column failed in a scratch script only.
- No feedback corrections from the user besides the slow-command reminders.

## 5. Problem Solving: checks run and results
Checks (pass unless said): all files' MD5/size verified on reading; 11 recordings, sorted spikes, no NaN, 30 kHz multiples; no recording deposited twice (shared spike times ≤1.19 × chance); wheel 8 Hz; fit recovers synthetic power laws (3.00 decades, tau 1.50; discrete 2.97, 1.82); exponential gives 0.90 decades with authors' bounds, 1.05 ref38, 4.25 literal; grid of 40/decade vs all pairs differs by 0, 0.006, 0.013 (within 0.1); PCA eigenvalues vs numpy 7.8e-13; weights vs full reconstruction 2.8e-14. Wheel/spike clock: established (aligned) in 9 recordings, though marginal in 3 and 4; **not established in recordings 1 and 2**. entry.py lock/check/run **not yet run**.

### Outcomes decided (nb1 = recordings)
| claim | outcome | key numbers / notes |
|---|---|---|
| recordings-and-units | not_reproduced | 11 recordings (19); max 189 units (247); mean 113.7 units (148); 40.9 min (within tolerance); mice and single/multi split unlabelled. Reason is the deposit, not the paper |
| mean-firing-rate | not_reproduced | 1.79 Hz pooled, 1.74 per recording (2.7 to 3.3); deposit has no unit above 10 Hz |
| fig1c-pcs-for-95-percent | not_reproduced | 51.0% (40.5 to 49.5); 49.6% without rec 10; SD 6.6; 51.9% without duplicate units |
| fig1ef-power-law-avalanches | reproduced | size 3.07, duration 2.21 decades mean; both ≥1.5 in 10 of 11 (all fits 10 or 11); no 208-unit recording; no assumption needed |
| fig1g-crackling-noise | not_reproduced, assumed | main: tau 1.42 vs 1.67 (17%), tau_t 1.85 vs 1.54 (16%); slope avg 19%/18%; reading (b) 13%/13%(slope a), 15%/14%; auto 14%/14%; ref38 2%/2%. Fragile, near the reader's 15% cut-off; recs 3 and 9 with tau <1 drive it |
| fig1ei-five-pcs | reproduced, assumed | ranges ≥1.5 in 11 of 11; ratio within 10% in 6 of 11 (slope on single avalanches); 3 of 11 with mean sizes; cont 2 of 11. Fragile |
| fig1ef-rest-not-power-law | not_reproduced, assumed | both below 1.5 in 4 of 11 (mean size 1.51); ref38 7 of 11; plfit2023's own 10/decade cut-offs 6 of 11; literal 0; full-sum mean 3.07 |
| fig1j-first-pcs | reproduced, assumed | PCs 1 to d ≥1.5 at every d in 11 of 11 (lowest 1.96); removal below 1.5 by d=13 in 10 of 11; literal 0 of 11 |
| fig1k-critical-dimension | not_reproduced, assumed | largest 17 (11.7 to 14.3), above 3 in 7 of 11; ref38 largest 17, above 3 in 4 (would be partial); grid10 16, 6 of 11; measured 17; cut-off sensitivity printed |
| figs1-subspace-stable | partially_reproduced, assumed | above 0.9: 9 of 11 at 500 ms, 7 of 11 at 50 ms (dc whole); (d) 6 of 11 and 5 of 8; matches the paper's figure (about 14 of 19) more than its sentence |
| figs1-stability-needs-coarse-graining | reproduced, assumed | medians 0.654/0.634 at 5 ms vs 0.914 and 0.967; below 0.9 in 10 of 11 and 10 of 10 |
| cv-spike-count-range | not_reproduced | windows 0.205 to 2.380; recording means 0.297 to 1.019; mean over recordings 0.456 to 0.798 |
| cv-isi-range | reproduced | merged train: recording means 1.024 to 1.253, time means 1.073 to 1.274; all windows 0.827 to 2.337 (96% inside); per-unit intervals fail |
| figs2-unrelated-to-running | reproduced, assumed | r +0.17 (p .620), +0.33 (.328), -0.16 (.641), -0.17 (.608), n = 11, low power (95% intervals about ±0.6) |
| figs3-discard-20-percent | reproduced, assumed, seed_sensitive | 10,10,9,11,10 of 11 under five seeds; measured 10 |
| figs3-discard-half | not_reproduced, assumed, seed_sensitive | 0.798 under own seed; 0.8056, 0.803, 0.8001, 0.8024 others (threshold 0.8); 80% dropped 0.549 |
| figs3-discard-top-loadings | reproduced, assumed | rounded down 0.840/0.834; up 0.740/0.726; nearest 0.782/0.773; legend says "top 4 neurons for each of the 5 PCs" for 208 units (2% = 4.16) but also 23 neurons |
| fig2a | reproduced | 24.1% at 10 ms, 51.8% at 500; 16.3 vs 1.0 points per decade |
| fig2b | reproduced, assumed | original counts: 6.1, 20.5, 45.5 units at 3, 50, 500 ms (5.0%, 18.6%, 40.5%); rebuilt counts fail (80%, 83%, 79%); only the sum is said to be reconstructed |
| fig2c | reproduced | 0.520, 0.758, 0.907 at 1, 10, 50 ms |
| fig2d-range | reproduced, assumed | below 10 ms 1.96 full, 1.84 PCs 1-5; above 3.32, 3.46; literal fails for PCs 1-5 |
| fig2d-remaining | reproduced, assumed | highest mean 1.73 (PCdc+1-N 1.86; ref38 2.04); 7 of 143 single pairs above 2; literal 3.57 |
| fig2f | reproduced, assumed | five low thresholds max 3.24 to 3.55, 40% 2.55; literal fails (ii) |
| figs4-zero-threshold | reproduced | zero 2.04, 0.71, 0.24, 0 vs 8% 3.07, 3.30, 3.32, 2.74; same in durations, all fits, both readings |
| fig2g-size-exponent | partially_reproduced, assumed | 1.52 mean above 10 ms, 1.47 at 50 ms (value holds); course fails: 1.93 at 1 ms, 1.63 at 10 ms, spread 0.48 above; `wide` bounds and full sum give the course |
| fig2gj-scaling-law | partially_reproduced, assumed | dc fixed, single avalanches: tau 8% → 6%, tau_t 11% → 6%; mean-size slope and dc refound: reproduced; ref38 reproduced; full sum not |
| figs5-exponential | reproduced | several readings 11 of 11 (duration discrete, full; size/both for PCs 1-dc); full sizes continuous 0 of 11, as whole numbers 11 of 11 |
| figs5-power-law | reproduced | full: both 11 (continuous), 10 (discrete); PCs 1-dc 10, 9 |
| figs5-lognormal | reproduced, assumed | discrete durations: both 11 of 11 at one ISI, sizes 11 at 30; continuous durations only 2 of 11 (would be partial); durations at 30: 9 to 10 (discrete, full) |
| fig3gh-experiments-in-isi-units | reproduced, assumed | size 1.96 at one ISI, ≥2.13 from 15; duration 1.26 → ≥1.90; PCs 1-dc also; ref38/literal PCs 1-dc fail |
| fig3gh-isi-units-more-consistent | reproduced, assumed | (b) SD 0.630 vs 0.775 and 0.467 vs 0.494 smaller; (a) whole axes 0.630 vs 0.594 and 0.467 vs 0.394 larger; (b) adopted because (a) compares different spans of bins (1 to 3 ms lies below the ISI axis); holds without rec 10 |
| fig4cd-variance | reproduced, assumed | 18.68 vs 0.93, 11 of 11, median ratio 30.1 |
| fig4d-skewness | reproduced, assumed | 1.47 vs 0.20; 9 of 11 |
| fig4e-autocorrelation | reproduced, assumed | 0.25 vs 0.05 s, longer in 8 of 11, 3 tied |
| fig4f-pairwise | reproduced, assumed | 11 of 11, 0.348 vs 0.054; absolute correlations 8 of 11 |
| fig4g-wheel-speed | reproduced, assumed | criterion met under all filters, but with the Methods' filter medians only +0.003 vs +0.001 (6 of 11 higher); unfiltered +0.096 vs +0.037 (9 of 11; shift null 95% 0.018). Notes must say the correlation is only appreciable unfiltered |
| tables1-previous-studies | blocked, data_unreadable | Table S1 exists only as a picture in the PDF; notebook may not read a figure or embed values. By eye: reading (a) 10 rows incl. Fontenele 2019 at 3 ms; (b) 12 unshaded/unshaded-yellow-free rows, bins ≥16 ms |

Dependent claims with ref. 38 dc [6,6,17,3,2,2,2,6,1,2,2]: halves median 0.574/0.920/0.956; 20% dropped >0.9 in 9 of 11; 50% mean 0.807; variance 11, skewness 11, pairwise 11, correlation time 7 of 11 higher in the critical subspace.

nb2 = model (mu (a); five seeds):
| fig3c-model-critical-at-one | reproduced, seed_sensitive | rate .0040→.0589; lag <0.1 14→222.6; fit 6.6→101.9 for L .85→.99; second seed fails "more steeply at every step" (rises at every step in all); mu (b) not run, a superposition of independent copies gives the same autocorrelation and N times the rate |
| fig3dg-model | reproduced, assumed | 0.9 highest 1.53 to 1.57; 0.99 at one ISI 1.20 to 1.67, ≥2.57 from 15; all 5 seeds; literal exceeds 2 at 0.9; mu (b) fails |
| fig3f-model-exponents-match | reproduced, assumed | 3 of 3 inside in all seeds; ratio off by 5,2,8,7,2%; model tau 1.50, tau_t 1.66, slope 1.26; recordings medians 1.43, 1.62, 1.32; continuous durations 14% (own seed) |
| fig3gh-experiments-match | reproduced, assumed | size difference 0.32 vs 1.45, duration 0.19 vs 1.12, 5 of 5 seeds, 11 of 11 recordings |
| fig3i-model-one-dimensional | reproduced, assumed | 3.19→1.13 (15 ISI), 3.53→1.15 (30), all seeds; literal fails |
| figs6-model-subsampling | partially_reproduced, assumed, seed_sensitive | spread 0.82 (.99), 1.30 (.9), 0.60 (.7) own seed; smallest at 0.99 under 2 of 5 seeds; second part holds in all (3.02 vs 1.04, 0.97) |
| figs7-local-connectivity | reproduced, assumed | dc 26,5,5,2 own seed (open edges, no self-connections); holds in all seeds and all four edge/self readings; ref38 periodic without self-connections fails in 2 seeds; mu (b) undefined |

All model claims with mu (b) fail; literal bounds fail for fig3dg (0.9 part) and fig3i.

### Findings to record
Data: (1) data_missing, major, `finding-recordings-missing`: 11 of 19 recordings, largest 189 units, no 208-unit example. (2) data_missing (major or minor), same cell: the analysis code the paper says is on 25451788 is not there. (3) selection_undocumented, about data, major, `finding-unit-selection`: no unit above 10.0007 Hz and none under 100 spikes (fewest 100 to 106 per recording), so a rate/spike-count selection seems applied; mean rate 1.8 vs 3 Hz. (4) `finding-duplicate-units`: 47 pairs of units share over half of the smaller unit's spikes within 0.5 ms (17 pairs in rec 5, 8 in rec 3; some 100%), kind other/format_error about data, likely critical per the protocol's example ("A spike train that holds another unit's spikes"); effect on ranges/dc small. (5) metadata_insufficient, major, `finding-recordings-missing` or recordings cell: no mouse, date, or single/multi-unit label. (6) minor, `finding-wheel-ends-early`: wheel speed ends 18.8 to 18.9 s before the last spike in every recording; unit of wheel speed not given; clock alignment not established in recs 1 and 2.
Paper: methods_unavailable (exponent bounds and least number of events, with the question to the authors, exponential passes otherwise); likelihood/duration and slope method; bounds above 3.5 in Fig 2G/2J; "top 2%" 4 vs 23 neurons; the filter for the wheel correlation; the measure of consistency; bin grid; how CV range is taken. code_mismatch: mu in the equation is per unit but mhpSim.m divides by N, and per-unit mu gives no power law; mhpSim.m's "square" branch tests `varargin == 7`, does not scale the matrix to maxEig, and v1 lacks getLocCon.m (v2 has it), from reading, not run. paper_inconsistency: figs1 sentence "nearly every" vs Fig S1D (about 14 of 19); legend's 23 neurons.

## 6. All user messages
- The initial task prompt (requirements preserved in section 1), with system context (git status, attribution lines: commits would end with `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>`; not to be used as committing is forbidden).
- An automatic image note: "[Image: original 2889x1846, displayed at 2000x1278. Multiply coordinates by 1.44 to map to original image.]" (Table S1 view).
- The request for this summary. (System reminders about task tools, slow commands and progress updates also appeared.)

## 7. Pending Tasks
1. Write the texts (header, fit note, statements, Result cells, summary) and build both .ipynb without outputs.
2. Write entry.yaml, requirements.in, README.md (which checks were made, outcome table, required sentence), attempts/fontenele-2024-01.yaml.
3. `python tools/entry.py lock entries/fontenele-2024`, then `all`, read the executed copies in `executed/fontenele-2024/`, confirm the conclusions still match, then `handover`. (tools/entry.py needs pyyaml, jsonschema, nbformat in the Python that runs it; check system python has them, else use a venv that does.)
4. Final report. No commit or push.

## 8. Current Work
Both notebook drafts run end to end without errors (exp about 5.5 min, model about 5.2 min, both including their parallel jobs). The last command reran `nb/exp.py` after adding robustness checks (literal in all tables, rounding to nearest, wheel shift null, dc with ref. 38's bounds, grid10 durations), with output in `$TMPDIR/w/exp2.out`; no tracebacks. I had just settled the outcomes above and was about to write the texts. Minor cosmetics possible: missing space after "literal" in some f-strings (`{fit:6s}`), np.float64 reprs in the figs1 print (use dca.astype(int)).

## 9. Optional Next Step
Fill the placeholders in `nb/exp.py` and `nb/model.py` from the numbers above (statements taken programmatically from the claims YAML), convert to .ipynb with tags in `entries/fontenele-2024/`, write the entry files and the attempt record, then lock, all, handover, per the user's instruction: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)... Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`". Every Result sentence must be backed by a number printed above it.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/509436a9-f03c-43ca-83e6-cb0949577671.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The check passes with no errors. Next is the locked run. I'll then compare every number in the texts with the executed output, since several were written from notes.

**Agent calls Bash**

```bash
date -u; time python tools/entry.py all entries/fontenele-2024 > $TMPDIR/w/all.log 2>&1; echo exit $?; tail -15 $TMPDIR/w/all.log; date -u; ls -la executed/fontenele-2024; git status --short; grep -hE "^(import|from)" entries/fontenele-2024/*.py
grep -oE "pmc-oa-opendata[^\" \\\\]{0,80}" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/509436a9-f03c-43ca-83e6-cb0949577671.jsonl | sort | uniq -c | head
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/show.py <<'E'
import nbformat,sys,glob
for f in sorted(glob.glob('executed/fontenele-2024/*.ipynb')):
    print('#'*20,f)
    for c in nbformat.read(f,4).cells:
        if c.cell_type=='code':
            t=''.join(o.get('text','') or o.get('data',{}).get('text/plain','') for o in c.outputs)
            print('=== CODE',c.metadata.get('tags',''),'\n'+t)
        elif c.source.startswith('**Result'): print('>>>',c.source)
E
$TMPDIR/w/v/bin/python $TMPDIR/w/show.py > $TMPDIR/w/shown.txt; wc $TMPDIR/w/shown.txt; head -c 45000 $TMPDIR/w/shown.txt
```

```
Sat Dec 26 08:21:13 UTC 2026

real	12m28.204s
user	37m34.215s
sys	0m43.925s
exit 0
Installed kernelspec registry-fontenele-2024 in executed/fontenele-2024/.venv/share/jupyter/kernels/registry-fontenele-2024
0 error(s)
pass  recordings_fontenele_2024.ipynb  (358 s)
pass  model_fontenele_2024.ipynb  (374 s)
Sat Dec 26 08:33:41 UTC 2026
total 628
drwxr-xr-x 3 runner runner   4096 Dec 26 08:33 .
drwxr-xr-x 3 runner runner   4096 Dec 26 08:21 ..
-rw-r--r-- 1 runner runner    491 Dec 26 08:33 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 26 08:21 .venv
-rw-r--r-- 1 runner runner 176664 Dec 26 08:33 model_fontenele_2024.ipynb
-rw-r--r-- 1 runner runner 441756 Dec 26 08:27 recordings_fontenele_2024.ipynb
-rw-r--r-- 1 runner runner    282 Dec 26 08:33 result.json
?? .bash_profile
[... 35 more lines not kept]
```

```
<persisted-output>
Output too large (44KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/509436a9-f03c-43ca-83e6-cb0949577671/tool-results/bw9xcj4s4.txt

Preview (first 2KB):
  931 15643 92963 /tmp/claude-1001/w/shown.txt
#################### executed/fontenele-2024/model_fontenele_2024.ipynb
=== CODE  
figshare:25451788/1: 11 recordings loaded in 22 s

=== CODE ['sanity'] 
 rec  units  spikes  minutes  ISI_ms
   0     95  506287    40.35    4.78
   1     99  356802    25.07    4.22
   2    189 1159336    57.42    2.97
   3     93  378041    47.32    7.51
   4    165  636966    35.08    3.30
   5    127  465676    47.40    6.11
   6     63  207061    36.83   10.67
   7    137  651900    35.03    3.22
   8     94  472479    43.36    5.51
[... 29 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/shown.txt",
 "limit": 330
}
```

```
1	#################### executed/fontenele-2024/model_fontenele_2024.ipynb
2	=== CODE  
3	figshare:25451788/1: 11 recordings loaded in 22 s
4	
5	=== CODE ['sanity'] 
6	 rec  units  spikes  minutes  ISI_ms
7	   0     95  506287    40.35    4.78
8	   1     99  356802    25.07    4.22
9	   2    189 1159336    57.42    2.97
10	   3     93  378041    47.32    7.51
11	   4    165  636966    35.08    3.30
12	   5    127  465676    47.40    6.11
13	   6     63  207061    36.83   10.67
14	   7    137  651900    35.03    3.22
15	   8     94  472479    43.36    5.51
16	   9    109  578122    41.38    4.29
17	  10     80   81220    40.28   29.76
18	
19	=== CODE  
20	largest eigenvalue: power iteration 9.987765, numpy 9.987765
[... 310 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/shown.txt",
 "offset": 331,
 "limit": 300
}
```

```
331	   4 1811 4.18 1.31 1811 3.04   1.45 1811
332	   5 3367 3.20 1.21 3344 2.11   1.42 2503
333	   6 4427 2.25 1.54 3073 1.74   1.88 2304
334	   7 2978 3.22 1.73 1664 2.64   1.89 1672
335	   8 2121 4.56 1.46 2121 3.45   1.55 2121
336	   9 3302 2.40 0.99 2994 1.81   1.93 1186
337	  10 8484 2.23 1.80 6823 1.28   2.63 1699
338	<Figure size 900x360 with 2 Axes>
339	>>> **Result: reproduced.** Both ranges are at least 1.5 decades in 10 of 11 recordings (sizes in all 11), with means of 3.07 decades for sizes and 2.21 for durations. Every variant of the fit gives 10 or 11.
340	=== CODE ['claim:fig1g-crackling-noise'] 
341	main    (a) single avalanches       tau 1.42 predicted 1.67 (17%); tau_t 1.85 predicted 1.54 (16%); within 15%: 0 of 2
342	main    (b) mean size per duration  tau 1.42 predicted 1.70 (19%); tau_t 1.85 predicted 1.51 (18%); within 15%: 0 of 2
343	cont    (a) single avalanches       tau 1.42 predicted 1.60 (13%); tau_t 1.77 predicted 1.54 (13%); within 15%: 2 of 2
344	cont    (b) mean size per duration  tau 1.42 predicted 1.63 (15%); tau_t 1.77 predicted 1.51 (14%); within 15%: 2 of 2
345	auto    (a) single avalanches       tau 1.46 predicted 1.67 (14%); tau_t 1.85 predicted 1.59 (14%); within 15%: 2 of 2
346	auto    (b) mean size per duration  tau 1.46 predicted 1.70 (16%); tau_t 1.85 predicted 1.56 (16%); within 15%: 0 of 2
347	ref38   (a) single avalanches       tau 1.42 predicted 1.45 (2%); tau_t 1.58 predicted 1.54 (2%); within 15%: 2 of 2
348	ref38   (b) mean size per duration  tau 1.42 predicted 1.47 (4%); tau_t 1.58 predicted 1.51 (4%); within 15%: 2 of 2
349	wide    (a) single avalanches       tau 1.42 predicted 1.67 (17%); tau_t 1.85 predicted 1.54 (16%); within 15%: 0 of 2
350	wide    (b) mean size per duration  tau 1.42 predicted 1.70 (19%); tau_t 1.85 predicted 1.51 (18%); within 15%: 0 of 2
[... 280 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/shown.txt",
 "offset": 631
}
```

```
631	10   1.52   1.56   1.84   1.82   1.98   2.19   2.28   2.50   2.79   3.05   3.26   3.15   2.53
632	20   1.52   1.56   1.81   1.77   1.96   2.03   2.17   2.29   2.40   2.61   2.74   2.92   2.89
633	30   1.52   1.56   1.81   1.77   1.92   2.03   2.09   2.19   2.31   2.52   2.52   2.61   2.63
634	40   1.52   1.56   1.81   1.77   1.86   1.95   2.01   2.09   2.25   2.38   2.43   2.48   2.49
635	main    PC1-dcH: (i) True, (ii) True; largest per threshold {'2': 3.4, '4': 3.62, '6': 3.36, '8': 3.38, '10': 3.26, '20': 2.92, '30': 2.63, '40': 2.49}
636	cont    PC1-dca: (i) True, (ii) True; largest per threshold {'2': 3.52, '4': 3.55, '6': 3.44, '8': 3.29, '10': 3.24, '20': 3.02, '30': 2.81, '40': 2.55}
637	cont    PC1-dcH: (i) True, (ii) True; largest per threshold {'2': 3.4, '4': 3.62, '6': 3.36, '8': 3.38, '10': 3.26, '20': 2.92, '30': 2.63, '40': 2.49}
638	ref38   PC1-dca: (i) True, (ii) True; largest per threshold {'2': 3.66, '4': 3.55, '6': 3.44, '8': 3.28, '10': 3.24, '20': 2.98, '30': 2.81, '40': 2.61}
639	ref38   PC1-dcH: (i) True, (ii) True; largest per threshold {'2': 3.41, '4': 3.62, '6': 3.36, '8': 3.38, '10': 3.27, '20': 2.93, '30': 2.69, '40': 2.58}
640	literal PC1-dca: (i) True, (ii) False; largest per threshold {'2': 3.93, '4': 3.84, '6': 3.92, '8': 4.09, '10': 4.28, '20': 4.41, '30': 4.65, '40': 4.59}
641	literal PC1-dcH: (i) True, (ii) False; largest per threshold {'2': 4.14, '4': 4.33, '6': 4.39, '8': 4.47, '10': 4.65, '20': 4.72, '30': 4.7, '40': 4.81}
642	
643	>>> **Result: reproduced, on an assumption.** For thresholds of 2 to 10% the mean size range rises to 3.24 to 3.55 decades, from 1.64 to 1.92 at 1 ms. At 40% it reaches 2.55.
644	=== CODE ['claim:figs4-zero-threshold-misses-power-law'] 
645	rS full population sum, mean over recordings
646	at               1.0    2.0    3.0    5.0    7.0    10.0   15.0   20.0   30.0   50.0   100.0  200.0  500.0
647	zero count        0.41    1.2   1.53   1.88   1.96   1.94   2.25   2.45   2.72   2.04   0.71   0.24 
[... 285 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('nb/model.py').read(); i=s.index('claim:fig3gh-experiments-match'); print(s[i-1200:i+3300]); 
j=s.index('tags=["sanity"]'); print('-----',s[j-900:j+900])
e=open('nb/exp.py').read(); k=e.index('MD5 of the files'); print('-----',e[k-500:k+300])
for m in ('figs1-subspace-stable','fig4e-auto'):
    k=e.index('claim:'+m); print('-----',e[k:k+1500])
E
grep -n "0.32\|0.37 from\|size difference" model.out | head -4
cd - >/dev/null; python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/fontenele-2024.yaml'))
for c in d['claims']:
    if c['id'] in ('cv-spike-count-range','figs2-unrelated-to-running','fig3i-model-one-dimensional','figs3-discard-top-loadings','fig3gh-experiments-match-near-critical-model','fig4g-wheel-speed','figs6-model-subsampling','figs1-subspace-stable','cv-isi-range','tables1-previous-studies','figs7-local-connectivity-higher-dimension','fig4d-skewness','figs5-exponential-without-coarse-graining'): print(yaml.dump(c,width=160))
E
ls -la scripts .bashrc | head; git check-ignore executed
```

```
"PC1-dca"):
            for slope in ("one", "avg"):
                e = {q: exp(q, sig, fit)[15] for q in ("tau", "tau_t", slope)}
                m = {q: model(H, .99, q, fit, mu)[15] for q in ("tau", "tau_t", slope)}
                inside = sum((m[q] >= e[q].min()) & (m[q] <= e[q].max()) for q in e)
                ratio = (m["tau_t"] - 1) / (m["tau"] - 1); law = (ratio - m[slope]).abs() / m[slope]
                print(f"mu {mu} {fit:6s}{sig:8s}slope {slope}: inside the recordings' range, of 3, per seed {inside.tolist()}; ratio off the slope by {[f'{x:.0%}' for x in law]}")
m, e = {q: model(H, .99, q)[15] for q in ("tau", "tau_t", "one", "avg")}, {q: exp(q)[15] for q in ("tau", "tau_t", "one", "avg")}
print("\nmain fit, mu (a):")
for q in m:
    print(f"  {q:6s} model {m[q].round(2).tolist()}; recordings {e[q].min():.2f} to {e[q].max():.2f}, median {e[q].median():.2f}")
print("  model (tau_t - 1)/(tau - 1):", ((m["tau_t"] - 1) / (m["tau"] - 1)).round(2).tolist(), f"[{time.time() - t0:.0f} s]")
# %% [markdown]
# @@R:fig3f-model-exponents-match@@
# %% [markdown]
# ## fig3gh-experiments-match-near-critical-model
# > @@S:fig3gh-experiments-match-near-critical-model@@
# %% tags=["claim:fig3gh-experiments-match-near-critical-model"]
t0 = time.time()
K = curves("fig3gh-experiments-match-near-critical-model", (0.99, 0.9), crit.MULT)
[... 284 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/md.py <<'E'
import nbformat,glob
for f in sorted(glob.glob('entries/fontenele-2024/*.ipynb')):
    print('#####',f)
    cs=nbformat.read(f,4).cells
    for i,c in enumerate(cs):
        if c.cell_type=='markdown' and not c.source.startswith('**Result') and i>0: print(f'[{i}]',c.source,'\n')
E
$TMPDIR/w/v/bin/python $TMPDIR/w/md.py; grep -n "recs, files\|load_all\|crit.load\|sanity" $TMPDIR/w/nb/model.py; sed -n 1,45p $TMPDIR/w/nb/model.py; grep -n "synchroni" claims/fontenele-2024.yaml | head; grep -o "CV *of *around[^.]\{0,80\}\|synchronized state[^.]\{0,160\}" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/509436a9-f03c-43ca-83e6-cb0949577671.jsonl | sort -u | head -8
```

```
##### entries/fontenele-2024/model_fontenele_2024.ipynb
[2] ## Data check 

[4] ## The simulator against a port of mhpSim.m
The model is drawn as a Poisson cluster process, which has the same distribution as the paper's event by event
algorithm. A network of 100 units at L = 0.9 is simulated both ways, 12 runs each. 

[6] ## The recordings in units of the mean interspike interval 

[8] ## fig3c-model-critical-at-one
> In the Hawkes model, firing rate and autocorrelation time diverge as the largest eigenvalue of the connectivity approaches 1. 

[11] ## fig3dg-model-power-law-near-criticality
> The model gives a large power-law range only near criticality (0.99) and with enough temporal coarse-graining; the subcritical model (0.9) never exceeds two decades. 

[14] ## fig3f-model-exponents-match
> Near criticality the model obeys the crackling noise scaling law at a bin of 15 mean interspike intervals, and its three exponents match those of the recordings. 

[17] ## fig3gh-experiments-match-near-critical-model
> The power-law ranges of the recordings, as a function of the time bin in mean interspike intervals, agree best with the near-critical model (0.99), and not with the subcritical one (0.9). 
[... 277 more lines not kept]
```

**Agent**

Everything else matches the source. I'll apply the corrections and add the MD5 printout to the model notebook. The re-run will also show whether the outputs are deterministic.

**Agent calls Bash**

```bash
grep -n "files *=" $TMPDIR/w/nb/exp.py; grep -n "def \(load_all\|files\|list\)" -A9 entries/fontenele-2024/crit.py | head -40
python3 - <<'E'
import os
W=os.environ['TMPDIR']+'/w/'
def ed(f,pairs):
    s=open(W+f).read()
    for a,b in pairs:
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    open(W+f,'w').write(s)
ed('text.py',[
("differs from the model at 0.99 by 0.32 decades for sizes and 0.19 for durations","differs from the model at 0.99 by 0.37 decades for sizes and 0.20 for durations"),
("Mean absolute difference 0.32 (sizes) and 0.19 (durations) from 0.99","Mean absolute difference 0.37 (sizes) and 0.20 (durations) from 0.99"),
("The same for the critical subspace, both likelihoods and every bound. With mu of 6 per unit neither model follows the recordings (1.56 and 1.53 for sizes), and the claim's seed favours 0.9 slightly.","The mean curve is also closer to 0.99 for the critical subspace, with both likelihoods and every bound. With mu of 6 per unit neither model follows the recordings (1.53 from both for sizes, 1.11 and 1.12 for durations)."),
("With mu of 6 per unit none lies inside. The difference between readings comes from the model's side, as the recordings are the same.","With mu of 6 per unit none lies inside under the claim's seed and one under each of the others."),
("From L = 0.85 to 0.99 the rate rises","From L = 0.85 to 0.99, averaged over five seeds, the rate rises"),
(", by small margins.","."),
(" Most of the difference in the signed mean is that loadings share a sign in the first PCs.",""),
("At 1 ms the size ranges are short and single recordings sit at either bound (0.90 to 3.5).","At 1 ms single recordings run from one bound to the other (0.90 to 3.5)."),
])
ed('nb/exp.py',[("dc {list(dd)}\")","dc {[None if np.isnan(d) else int(d) for d in dd]}\")")])
E
```

```
17:files = crit.list_files()
54:def list_files():
55-    """File name -> (id, size, md5) from the archive's record of the pinned version."""
56-    with urllib.request.urlopen(API) as r:
57-        record = json.load(r)
58-    return {f["name"]: (f["id"], f["size"], f["computed_md5"]) for f in record["files"]}
59-
60-
61-def read_bytes(files, name):
62-    """One file, streamed into memory and checked against the archive's MD5."""
63-    fid, size, md5 = files[name]
--
79:def load_all():
80-    files = list_files()
81-    n = sum(name.startswith("SPK") for name in files)
82-    return [load_recording(files, r) for r in range(n)]
83-
84-
85-def mean_isi(rec):
86-    """<ISI>: mean interval between the pooled spikes of all units [G]."""
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
W=os.environ['TMPDIR']+'/w/'
s=open(W+'nb/model.py').read()
a='.round(2).to_string(index=False))\n# %% [markdown]\n# ## The simulator'
assert s.count(a)==1
s=s.replace(a,'.round(2).to_string(index=False))\nprint("missing values:", sum(int(np.isnan(r["ts"]).sum()) for r in recs), "; spike times sorted:", all((np.diff(r["ts"]) >= 0).all() for r in recs))\nprint("\\nMD5 of the files read (checked on reading):")\nprint("\\n".join(f"  {k}  {v[2]}" for k, v in sorted(crit.list_files().items()) if k.startswith(("SPK", "WS"))))\n# %% [markdown]\n# ## The simulator')
open(W+'nb/model.py','w').write(s)
b=open(W+'build.py').read()
b=b.replace("The MD5 of each data file is checked on reading and printed in the first notebook.","The MD5 of each data file is printed in the data check.").replace("numpy\\npandas\\nrequests\\nscipy","numpy\\npandas\\nscipy")
open(W+'build.py','w').write(b)
E
grep -n "requests" entries/fontenele-2024/*.py; cp $TMPDIR/w/shown.txt $TMPDIR/w/shown1.txt
$TMPDIR/w/v/bin/python $TMPDIR/w/build.py && python tools/entry.py lock entries/fontenele-2024 2>&1 | tail -1 && time python tools/entry.py all entries/fontenele-2024 > $TMPDIR/w/all.log 2>&1; tail -4 $TMPDIR/w/all.log
$TMPDIR/w/v/bin/python $TMPDIR/w/show.py > $TMPDIR/w/shown.txt; diff $TMPDIR/w/shown1.txt $TMPDIR/w/shown.txt | cut -c1-260; date -u
```

```
Counter({'reproduced': 31, 'not_reproduced': 8, 'partially_reproduced': 4, 'blocked': 1}) 44
wrote fontenele-2024/requirements.lock.txt (Python 3.13, with hashes)

real	12m15.988s
user	37m13.094s
sys	0m41.535s
Installed kernelspec registry-fontenele-2024 in executed/fontenele-2024/.venv/share/jupyter/kernels/registry-fontenele-2024
0 error(s)
pass  recordings_fontenele_2024.ipynb  (356 s)
pass  model_fontenele_2024.ipynb  (364 s)
3c3
< figshare:25451788/1: 11 recordings loaded in 22 s
---
> figshare:25451788/1: 11 recordings loaded in 23 s
17a18,42
> missing values: 0 ; spike times sorted: True
> 
> MD5 of the files read (checked on reading):
>   SPK_Rec_0.csv  eeba85a9a2909afa8ef418a03e906ae5
>   SPK_Rec_1.csv  9c7e211cfc0f9836227c17ae0b443b1a
[... 77 more lines not kept]
```

**Agent**

The two runs give identical results, and every quoted number now matches. Before the handover I'll reread the protocol's rules for the record and entry.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; awk '/^## Author/{p=1} /^## Verif/{p=0} p' docs/protocol.md | cut -c1-1800
```

```
<persisted-output>
Output too large (34.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/509436a9-f03c-43ca-83e6-cb0949577671/tool-results/b66pfdegz.txt

Preview (first 2KB):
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
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/protocol.md | wc -c; grep -n -i "critical\|severity\|identifier_missing\|metadata_insufficient\|selection_undocumented\|measured\|blocked_by\|data_unreadable\|seed_sensitive\|question" docs/protocol.md | cut -c1-700
```

```
50016
32:`author`, `author-answers` when a reader answered a question on the claims
74:conditions and measured variables, as the paper reports them, so that the
186:### 6. Answer questions
193:question against the paper and decides whether the claims file is to change.
194:Where it is, the reader amends the claim, and the question's `answer` says
196:the claim stands. The reader marks each question answered in
197:`questions/<paper>.yaml`.
221:2. Work out which of the subjects, sessions, conditions and measured
252:     the missing names are recorded as a finding (`metadata_insufficient`).
285:     applies (`too_large`, `not_runnable`, `data_unreadable` and so on),
295:   `blocked_by` and any others in the notes:
300:   - `metadata_insufficient`: the data are there but cannot be interpreted or
305:   - `data_unreadable` and `too_large`.
341:   - In either case the question is for the paper's authors, not a reader,
349:     do not change the claim. Add a question to `questions/<paper>.yaml`
350:     (`claim`, `question`, the passage of the paper, and why the misreading
419:  2000, 3000 and 4000. Give the range of the measured value over the five in
422:  set `seed_sensitive: true` on the outcome (step 5).
524:  - `blocked`: the claim could not be tested; give `blocked_by` and say why.
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 398,676p docs/protocol.md; grep -n "criterion" -A12 claims/fontenele-2024.yaml | grep -n -i "expected" | head -2
```

```
### 3. Write the entry

An entry is a directory `entries/<paper>/` holding
`entry.yaml`, `requirements.in`, one or more notebooks, and usually a helper
module.

- **Stream the data** from the archive, at a pinned version of the dataset
  ([archives.md](archives.md)). Do not download files to disk or read local
  paths.
- **Compute every result from the data.** No embedded numbers, arrays or
  images, and no figures read from files.
- **Take every random seed from the claim.** Do not choose one. The seed of a
  claim's generator is `zlib.crc32(b"<paper key>/<claim id>")`, for example
  `np.random.default_rng(zlib.crc32(b"sohn-2019/initial-speed-biased"))`. A
  second generator for the same claim adds 1 to the seed, a third adds 2. Two
  attempts on a claim then start from the same seed, and each claim's section
  has its own generator, so that adding a cell earlier does not change its
  numbers. Never make a generator without a seed.
- **Say how much the seed matters.** A result that depends on random draws (a
  shuffle or permutation test, a bootstrap, a random split, a random start)
[... 261 more lines not kept]
```

**Agent**

Checking whether claims with expected values carry `measured`, since the protocol wants one per expected value.

**Agent calls Bash**

```bash
$TMPDIR/w/v/bin/python - <<'E'
import yaml
c=yaml.safe_load(open('claims/fontenele-2024.yaml'))['claims']; a={o['claim']:o for o in yaml.safe_load(open('attempts/fontenele-2024-01.yaml'))['outcomes']}
for x in c:
    e=x.get('expected')
    if e: 
        e=e if isinstance(e,list) else [e]
        print(x['id'],a[x['id']]['outcome'],a[x['id']].get('measured'),[(q.get('quantity'),q.get('value')) for q in e])
E
grep -n "measured" -B2 -A6 tools/*.json schema*/* 2>/dev/null | head -30
```

```
recordings-and-units not_reproduced None [('number of recordings', 19), ('number of mice', 4), ('largest number of units in a recording', 247), ('mean single units per recording', 104), ('mean multi-units per recording', 44), ('mean recording duration', 44)]
mean-firing-rate not_reproduced 1.79 [('average spike rate per unit', 3)]
fig1c-pcs-for-95-percent not_reproduced 51.0 [('percentage of PCs needed for 95% of the variance, mean over recordings', 45)]
fig1k-critical-dimension not_reproduced 17 [('largest critical dimension over the recordings', 13)]
cv-spike-count-range not_reproduced [0.205, 2.38] [('lowest CV of the population spike count', 0.35), ('highest CV of the population spike count', 0.55)]
cv-isi-range reproduced [1.024, 1.253] [('lowest CV of interspike intervals', 1.05), ('highest CV of interspike intervals', 1.25)]
figs3-discard-20-percent reproduced 10 [('recordings with a correlation above 0.9', 18)]
fig2g-size-exponent partially_reproduced 1.52 [('size exponent for dT above 10 ms, mean over recordings', 1.5)]
figs5-exponential-without-coarse-graining reproduced 11 [('recordings better fit by an exponential at dT of one <ISI>', 18)]
figs5-power-law-with-coarse-graining reproduced 11 [('recordings better fit by a power law at dT of 30 <ISI>', 19)]
schemas/attempt.schema.json-284-            "type": "string"
schemas/attempt.schema.json-285-          },
schemas/attempt.schema.json:286:          "measured": {
schemas/attempt.schema.json-287-            "description": "The values obtained, for claims with expected values: one number, or one per expected value, in the same order.",
schemas/attempt.schema.json-288-            "oneOf": [
schemas/attempt.schema.json-289-              {
schemas/attempt.schema.json-290-                "type": "number"
schemas/attempt.schema.json-291-              },
schemas/attempt.schema.json-292-              {
```

**Agent calls Bash**

```bash
rm -rf entries/fontenele-2024/__pycache__; python tools/entry.py check entries/fontenele-2024; python tools/entry.py handover entries/fontenele-2024; ls -R executed/fontenele-2024/handover; cat executed/fontenele-2024/result.json; git status --short entries attempts claims docs tools; ls entries/fontenele-2024
grep -c "Result: " executed/fontenele-2024/handover/*.ipynb; grep -rnE "—|\brather\b|/home/runner|/tmp/" entries/fontenele-2024 attempts/fontenele-2024-01.yaml --include=* | grep -v lock | cut -c1-200 | head; date -u
```

```
0 error(s)
wrote executed/fontenele-2024/handover
executed/fontenele-2024/handover:
crit.py
fontenele-2024.yaml
hawkes.py
model_fontenele_2024.ipynb
recordings_fontenele_2024.ipynb
{
 "entry": "fontenele-2024",
 "python": "3.13",
 "results": [
  {
   "notebook": "recordings_fontenele_2024.ipynb",
   "ok": true,
   "seconds": 356,
   "error": null
  },
  {
   "notebook": "model_fontenele_2024.ipynb",
[... 19 more lines not kept]
```

**Agent**

The attempt at reproducing Fontenele et al. 2024 (`fontenele-2024-01`) is finished and handed over for verification. Of 44 claims, 31 were reproduced, 4 partially reproduced, 8 not reproduced and 1 blocked. I have not verified it, and nothing is committed.

Two things weigh on these results:
- **Missing recordings:** Figshare holds only 11 of the paper's 19 recordings.
- **An assumed fit rule:** 30 outcomes rest on an assumption, in most cases the allowed range of power-law exponents, which the paper does not state.

## 1. Outcomes

"A" means the outcome rests on an assumption. "S" means the five random seeds do not all agree.

| Claim | Outcome | Main numbers |
|---|---|---|
| recordings-and-units | not reproduced | 11 recordings (paper: 19), at most 189 units (247), mean 113.7 (148) |
| mean-firing-rate | not reproduced | 1.79 Hz (about 3) |
| fig1c-pcs-for-95-percent | not reproduced | 51.0% (45 ± 4.5) |
| fig1ef-power-law-avalanches | reproduced | both ranges at least 1.5 decades in 10 of 11 |
| fig1g-crackling-noise | not reproduced, A | exponents off by 17% and 16%, cut-off 15% |
| fig1ei-five-pcs-keep-criticality | reproduced, A | 6 of 11, the smallest majority |
| fig1ef-rest-not-power-law | not reproduced, A | 4 of 11 |
| fig1j-first-pcs-carry-power-law | reproduced, A | kept 11 of 11, removed 10 of 11 |
| fig1k-critical-dimension | not reproduced, A | largest 17 (13), above 3 in 7 of 11 |
| figs1-subspace-stable | partially reproduced, A | above 0.9 in 7 of 11 at 50 ms, 9 of 11 at 500 ms |
| figs1-stability-needs-coarse-graining | reproduced, A | median 0.65 at 5 ms, 0.91 at 50 ms |
| cv-spike-count-range | not reproduced | recording means 0.30 to 1.02 (0.35 to 0.55) |
| cv-isi-range | reproduced | recording means 1.02 to 1.25 |
| figs2-unrelated-to-running | reproduced, A | all p ≥ 0.33, low power with 11 recordings |
| figs3-discard-20-percent | reproduced, A, S | 10 of 11; one seed gives 9 |
| figs3-discard-half | not reproduced, A, S | 0.798, cut-off 0.8; the other four seeds pass |
| figs3-discard-top-loadings | reproduced, A | 0.840 rounding 2% of units down, 0.740 rounding up |
| fig2a-variance-first-five-pcs | reproduced | 24.1% at 10 ms, 51.8% at 500 ms |
| fig2b-engaged-neurons | reproduced, A | 5% of units at 3 ms, 41% at 500 ms |
| fig2c-correlation-with-population-sum | reproduced | 0.52 at 1 ms, 0.91 at 50 ms |
| fig2d-range-needs-coarse-graining | reproduced, A | at most 1.96 decades below 10 ms, 3.32 above |
| fig2d-remaining-pcs-never-two-decades | reproduced, A | highest mean 1.73 decades |
| fig2f-threshold-dependence | reproduced, A | 3.2 to 3.6 decades at 2 to 10%, 2.55 at 40% |
| figs4-zero-threshold-misses-power-law | reproduced | 0.71 against 3.30 decades at 100 ms |
| fig2g-size-exponent | partially reproduced, A | value holds (1.52), its course below 10 ms does not |
| fig2gj-scaling-law-above-10-ms | partially reproduced, A | 6% off above 10 ms, only 8 to 11% below |
| figs5-exponential-without-coarse-graining | reproduced | 11 of 11 under several readings, 0 under others |
| figs5-power-law-with-coarse-graining | reproduced | 11 of 11 |
| figs5-lognormal | reproduced, A | 11 of 11 with discrete durations, 2 with continuous |
| fig3gh-experiments-in-isi-units | reproduced, A | 1.96 decades at one interval, at least 2.13 from 15 |
| fig3gh-isi-units-more-consistent | reproduced, A | SD 0.630 against 0.775; the other reading reverses it |
| fig4cd-variance | reproduced, A | larger in 11 of 11 |
| fig4d-skewness | reproduced, A | median 1.47 against 0.20 |
| fig4e-autocorrelation | reproduced, A | 0.25 s against 0.05 s |
| fig4f-pairwise-correlations | reproduced, A | 0.348 against 0.054 |
| fig4g-wheel-speed | reproduced, A | meets the criterion, but only 0.003 with the paper's filter |
| fig3c-model-critical-at-one | reproduced, S | rate and correlation time rise at every step |
| fig3dg-model-power-law-near-criticality | reproduced, A | at most 1.57 decades at 0.9, at least 2.57 at 0.99 |
| fig3f-model-exponents-match | reproduced, A | all three exponents within the recordings' range |
| fig3gh-experiments-match-near-critical-model | reproduced, A | 0.37 decades from the 0.99 model, 1.45 from 0.9 |
| fig3i-model-one-dimensional | reproduced, A | 3.19 falls to 1.13 decades without PC1 |
| figs6-model-subsampling | partially reproduced, A, S | the 200-unit part holds, the insensitivity part does not |
| figs7-local-connectivity-higher-dimension | reproduced, A | dimension 26, 5, 5, 2 as connections widen |
| tables1-previous-studies | blocked | Table S1 exists only as a picture |

## 2. Dataset, assumptions and questions

**Dataset**
- **Missing (major):** 8 recordings, including the 208-unit example of Figure 1, and the analysis code the paper says is there.
- **Duplicate units (critical):** 47 pairs of units share more than half of the smaller unit's spikes, in 10 of 11 recordings. Some share all of them.
- **Undocumented selection (major):** no unit has fewer than 100 spikes or fires above 10.0 Hz.
- **No labels (major):** nothing identifies the mouse, the date, or single against multi-units.
- **Wheel speed (minor):** it has no unit and ends about 19 s before the spikes. I could not confirm its alignment with the spikes in recordings 1 and 2.

**Main assumptions**
- **Exponent bounds:** taken as 0.9 to 3.5, with more than 20 events, from a later routine by the same authors. With no bounds, the paper's fit rule also accepts exponential data over 4 decades, and no recording has a critical dimension.
- **Bounds from the paper's ref. 38:** these would make fig1g and fig1ef-rest reproduced and fig1k partially reproduced.
- **Model input rate:** 6 for the whole network, as in the paper's code. Read as 6 per unit, as the equation is written, the model shows no wide power law.

**Questions for the paper's authors**
1. What exponent bounds and least number of events did the fit use?
2. Were sizes and durations fitted with discrete or continuous likelihoods?
3. Was the size-duration slope fitted to single avalanches or to mean sizes?
4. Is the critical dimension the first drop below 1.5 decades, or a lasting one?
5. How many neurons were excluded per PC in Fig. S3?
6. Was the activity filtered before it was correlated with wheel speed?
7. What are the CV extremes taken over?
8. How was consistency across recordings judged?
9. Were engaged neurons found from their original counts?

**Questions to a reader:** none. I found no place where the claims file misreads the paper.

## 3. Where the protocol was unclear

1. **Conflicting method sources.** It doesn't say which to prefer when the authors' later code and the paper's cited method give different bounds. I used the later code, whose steps match the Methods, and reported both.
2. **Main reading of an open detail.** It doesn't say how to pick one when readings disagree. I fixed mine before seeing outcomes and kept it even where another was more favourable.
3. **Counts out of 19 with 11 recordings.** I scaled them as shares.
4. **`measured` with untestable values.** It asks for one number per expected value, with no way to mark one as missing. I left it out for `recordings-and-units` and put the numbers in the notes.
5. **Tables that exist only as pictures.** No blocking reason fits exactly. I used `data_unreadable`.
6. **Criteria that pass on negligible effects.** fig4g passes with a correlation of 0.003. I kept the outcome and said so in the notes.
7. **Seed-decided outcomes.** figs3-discard-half fails only under the claim's own seed. I followed the rule and flagged it.
8. **Outdated code version.** The claims file cites version 1 of the simulation code, which lacks the connectivity function. Version 2 has it, so I used that and listed it as an input.

## 4. Runtime and failures

- **Final run:** the recordings notebook took 5.9 min and the model notebook 6.1 min. `entry.py check` reports 0 errors, and two clean runs gave the same results.
- **Caught before handover:** a cache in my scratch scripts had reused the wrong simulations for one model claim. I corrected its text from the locked run, and the outcome did not change.
- **Not run:** the 6-per-unit reading for fig3c, because it only adds independent copies of the same process.

## End of run

61 turns, 70 minutes, $7.87 at API prices, result: success.
