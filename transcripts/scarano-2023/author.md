# scarano-2023 · author · run 51902138332

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls . paper claims entries attempts docs docs/archives tools; cat docs/protocol.md
```

```
<persisted-output>
Output too large (80.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d33bdd77-38c2-40ab-baf2-301baf1833c2/tool-results/b4snavzkn.txt

Preview (first 2KB):
Sat Dec 26 05:35:43 UTC 2026
.:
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
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/scarano-2023.yaml
```

```
<persisted-output>
Output too large (46.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d33bdd77-38c2-40ab-baf2-301baf1833c2/tool-results/b195u82ms.txt

Preview (first 2KB):
# Claims for Scarano, Deivarajan Suresh, Tiraboschi, Cabirol, Nouvian, Nowotny & Haase (2023),
# Scientific Reports, "Geosmin suppresses defensive behaviour and elicits unusual neural responses in
# honey bees", on Figshare 22312216.
# Text read: the version of record (PMC9995521, JATS flattened) with its Results, Methods and legends.
# The stored text has neither figures nor the supplement. Figures 1 to 4 and Supplementary Information
# 1 (docx, Supplementary Figures 1 to 7 with legends) were read from the same article's files in the
# PubMed Central open access bucket (pmc-oa-opendata, PMC9995521.1). Supplementary Movies 1 and 2 were
# not viewed; no claim rests on them. All quotes are from the main text.
# Code read: github.com/tnowotny/bee_al_2021 at commit c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8. It
# holds the antennal lobe model (PyGeNN) and the notebooks for its figures. It holds no analysis code
# for the stinging assay, the EAG or the imaging (the latter "custom MATLAB ... scripts", not linked).
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md. The dataset's files were not looked at. Its title on
# Figshare calls it the research data for this paper. The registry's match record says it has three
# parts, the stinging assay, the EAG and the calcium imaging; the modelling is in the code above.
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/figshare.md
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
[... 466 more lines not kept]
```

**Agent calls Bash**

```bash
wc docs/protocol.md; head -c 29000 docs/protocol.md
```

```
819  8295 50016 docs/protocol.md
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
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
[... 443 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 58000 docs/protocol.md | tail -c 29000
```

```
e` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
     (`claim`, `question`, the passage of the paper, and why the misreading
     could change the outcome), test the claim as the file has it, show the
     paper's reading as a variant where it can be run, and say in the
     claim's notes that it is asked. A reader decides whether to amend the
[... 466 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 docs/protocol.md
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
head -c 24000 claims/scarano-2023.yaml
```

```
# Claims for Scarano, Deivarajan Suresh, Tiraboschi, Cabirol, Nouvian, Nowotny & Haase (2023),
# Scientific Reports, "Geosmin suppresses defensive behaviour and elicits unusual neural responses in
# honey bees", on Figshare 22312216.
# Text read: the version of record (PMC9995521, JATS flattened) with its Results, Methods and legends.
# The stored text has neither figures nor the supplement. Figures 1 to 4 and Supplementary Information
# 1 (docx, Supplementary Figures 1 to 7 with legends) were read from the same article's files in the
# PubMed Central open access bucket (pmc-oa-opendata, PMC9995521.1). Supplementary Movies 1 and 2 were
# not viewed; no claim rests on them. All quotes are from the main text.
# Code read: github.com/tnowotny/bee_al_2021 at commit c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8. It
# holds the antennal lobe model (PyGeNN) and the notebooks for its figures. It holds no analysis code
# for the stinging assay, the EAG or the imaging (the latter "custom MATLAB ... scripts", not linked).
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md. The dataset's files were not looked at. Its title on
# Figshare calls it the research data for this paper. The registry's match record says it has three
# parts, the stinging assay, the EAG and the calcium imaging; the modelling is in the code above.
#
# The data the paper used. Forager honey bees (Apis mellifera ligustica), Rovereto, Italy. Geo is
# geosmin, IAA is isoamyl acetate, MO is mineral oil (solvent control). Concentrations are vol/vol.
#   Stinging assay: dyads of bees, six odour groups (MO, Geo 10^-6, Geo 10^-3, IAA 10^-1, IAA 10^-1 +
[... 342 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 claims/scarano-2023.yaml
```

```
, Projection neuron responses, paragraph 2; Figure 3a
  quote: the responses to geosmin disappear almost completely at the 1000-fold higher concentration of 10
    –3 , suggesting a non-monotonic concentration dependence in the projection neuron (PN) response
    pattern
  criterion: The paper gives no measure of the overall disappearance; its tests are in the two claims on
    single glomeruli. From the glomerular response of the header averaged over bees, for the ten
    glomeruli the paper lists as responding to Geo 10^-6, the ratio of the mean absolute response to
    Geo 10^-3 to that to Geo 10^-6. Reproduced when the ratio is below 0.5 and the absolute response
    is smaller at 10^-3 in at least eight of the ten; partially reproduced when only one holds.
    Both bounds are this file's, as "almost completely" is not defined.
- id: fig3a-glomeruli-19-36-geosmin-concentration
  statement: Glomeruli 19 and 36 respond significantly more to geosmin at 10^-6 than at 10^-3.
  source: Results, Projection neuron responses, paragraph 2; Figure 3a and its legend
  quote: Differences between Geosmin 10 –6 and 10 –3 are significant for glomerulus 19 ( t (2) = − 12.1, p
    = 0.013) and glomerulus 36 ( t (13) = − 2.2, p = 0.047)
  statistics:
  - about: glomerulus 19
    test: paired t-test
    statistic: t(2) = -12.1
    p: 0.013
[... 308 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*; ls entries/fouke-2025 papers papers/datasets | head -40; cat papers/datasets/scarano-2023.yaml; ls papers/author-notes questions 2>/dev/null| head; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; head -c 12000 attempts/fouke-2025-01.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s https://api.figshare.com/v2/articles/22312216/versions; echo; curl -s https://api.figshare.com/v2/articles/22312216/versions/1 | python3 -m json.tool; nproc; free -g; python3 --version; uv --version; which gcc g++ make clang swig
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/tnowotny/bee_al_2021 && cd bee_al_2021 && git log --oneline | head -3 && git checkout -q c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8; ls -la; wc -l *.py; cat *.py | head -700
```

Result: the fetched text is not kept.

```
c07d766 Update README.md
9917683 Updated readme and small fix on comment in experiment3.py.
134242a Updates to figure 3.
total 24
drwxr-xr-x 4 runner runner 4096 Dec 26 05:35 .
drwx------ 7 runner runner 4096 Dec 26 05:35 ..
drwxr-xr-x 7 runner runner 4096 Dec 26 05:35 .git
-rw-r--r-- 1 runner runner 1071 Dec 26 05:35 LICENSE
-rw-r--r-- 1 runner runner 3031 Dec 26 05:35 README.md
drwxr-xr-x 2 runner runner 4096 Dec 26 05:35 src
wc: '*.py': No such file or directory
cat: '*.py': No such file or directory
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/bee_al_2021 && cat README.md && ls -la src && wc -l src/*.py && for f in ALsim exp1 helper experiment1 experiment2 experiment3 scan_geo_breadth; do [ -f src/$f.py ] && echo "=== $f" && cat src/$f.py; done
```

```
<persisted-output>
Output too large (35.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d33bdd77-38c2-40ab-baf2-301baf1833c2/tool-results/bh30tn9fs.txt

Preview (first 2KB):
# bee_al_2021
This repo contains a model of the bee antennal lobe (AL) intended to investigate odour responses in the antennal lobe. The results of using this model are published in (UNDER REVIEW).
The model uses PyGeNN, the Python interface for the GeNN simulator (https://github.com/genn-team/genn).

To use this software you will need PyGeNN installed (see http://genn-team.github.io/genn/documentation/4/html/d8/d99/Installation.html#pygenn for instructions).
There are 3 main python scripts that allow running different investigations of the model. The Jupyter notebooks are for analysing the data and making figures, including all figures in the publication. 

experiment1.py:
---
This script should be used first as it allows generating new odours and Hill exponents. These are saved into binary Python data files which can be reused in subsequent runs and in the other scripts.
   Apart from generating odours and Hill exponents, this script runs a simulation where each odour is presented for 3s at 25 different concentrations from 10^{-7} to 10^{-1}. Trials are separated by 9s of simulation without active inputs. The results of the simulation are saved as spike times and spike IDs. All data is automatically saved into a directory named <date>-runs, where <date> is the current date when the script is invoked.
   Results from running this script can be used to generate figures using the Jupyter notebooks "figure2.ipynb" and "figure3.ipynb".
  
experiment2.py
---
In this computational experiment, two odours are presented simultaneously for 3 seconds, followed by 9 seconds of clean air. We scan through 25 concentrations (as above) for both odours and test all combinations. The results are again saved as spike times and spike IDs of the projection
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29001 paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +58001 paper/*.txt | head -c 14000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +72001 paper/*.txt | head -c 22000 | sed 's/\\usepackage{[a-z]*}//g; s/\\documentclass\[12pt\]{minimal}//g; s/\\setlength{\\oddsidemargin}{-69pt}//g'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/bee_al_2021/src; ls -la; wc -l *.py; cat ALsim.py | head -420
```

```
total 832
drwxr-xr-x 2 runner runner   4096 Dec 26 05:35 .
drwxr-xr-x 4 runner runner   4096 Dec 26 05:35 ..
-rw-r--r-- 1 runner runner  11360 Dec 26 05:35 ALsim.py
-rw-r--r-- 1 runner runner   2116 Dec 26 05:35 ALsimParameters.py
-rw-r--r-- 1 runner runner   4055 Dec 26 05:35 OR.py
-rw-r--r-- 1 runner runner   5296 Dec 26 05:35 check_genome.py
-rw-r--r-- 1 runner runner   4822 Dec 26 05:35 experiment1.py
-rw-r--r-- 1 runner runner   2812 Dec 26 05:35 experiment2.py
-rw-r--r-- 1 runner runner   4011 Dec 26 05:35 experiment3.py
-rw-r--r-- 1 runner runner  40525 Dec 26 05:35 figure2.ipynb
-rw-r--r-- 1 runner runner 490503 Dec 26 05:35 figure3.ipynb
-rw-r--r-- 1 runner runner 111145 Dec 26 05:35 figure_OR_interaction.ipynb
-rw-r--r-- 1 runner runner 109355 Dec 26 05:35 figure_examples.ipynb
-rw-r--r-- 1 runner runner    912 Dec 26 05:35 genome.py
-rw-r--r-- 1 runner runner   5368 Dec 26 05:35 helper.py
-rw-r--r-- 1 runner runner   1860 Dec 26 05:35 neuron.py
-rw-r--r-- 1 runner runner   5942 Dec 26 05:35 optimize.py
-rw-r--r-- 1 runner runner   3456 Dec 26 05:35 scan_geo_breadth.py
-rw-r--r-- 1 runner runner      9 Dec 26 05:35 sim.py
[... 246 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bee_al_2021/src; cat helper.py experiment1.py scan_geo_breadth.py; cat experiment3.py
```

```
import numpy as np

"""
Parse the command line argument to create the right initial conditions/connectivity for
the LN -> PN inhibitory connections. Options are:either
homogeneous (equal strength) signalled by correl == None or according to
correlations (corr0 without self-inhibition, corr1 with self-inhibition)
or according to covariance (cov0 without self-inhibition, cov1 with
self-inhibition). If neither of these is selected, the connections are homogeneous.
"""

def choose_inh_connectivity(paras,connect_I):
    if connect_I == "corr0":
        correl= np.corrcoef(odors[:,:,0].reshape(paras["N_odour"],paras["n_glo"]),rowvar=False)
        correl= (correl+1.0)/20.0 # extra factor 10 in comparison to covariance ...
        for i in range(paras["n_glo"]):
            correl[i,i]= 0.0
        print("AL inhibition with correlation, no self-inhibition")
        return correl
    else:
[... 494 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/l.py <<'E'
import fsspec,io,pandas as pd
def g(i):
    with fsspec.open(f"https://ndownloader.figshare.com/files/{i}",block_size=2**20) as f: return f.read()
print(g(39730600).decode(errors='replace')[:6000])
pd.set_option('display.width',250,'display.max_columns',30)
b=pd.read_csv(io.BytesIO(g(39730576)));print(b.head(),b.shape,b.dtypes)
for c in b.columns[1:]: print(b[c].value_counts(dropna=False).to_dict(),c)
e=pd.read_csv(io.BytesIO(g(39730579)));print(e.to_string())
c=pd.read_csv(io.BytesIO(g(39730582)));print(c.iloc[:5,:12],c.shape,list(c.columns[-3:]))
for k in c.columns[:4]: print(k,c[k].value_counts(dropna=False).to_dict())
E
uv run -q --no-project --with pandas,fsspec,aiohttp,requests python -I $TMPDIR/l.py
```

```
Data & File Overview
File List: 
Bee_Aggression_Behaviour.csv: Bees' stinging responses towards a rotating dummy 
Bee_AL_Calcium_imaging.csv: Calcium imaging time traces for individual odour stimuli and glomeruli in all bees 
Bee_EAG_Data.csv: Electroantennography response amplitudes for individual odour stimuli in all bees

Methodological Information
all Methods described in:
Scarano F, Deivarajan Suresh M, Tiraboschi E, Cabirol A, Nouvian M, Nowotny T, Haase A.  Geosmin suppresses defensive behaviour and elicits unusual neural responses in honey bees. Sci Rep 13:3851 (2023)  

Data-specific Information for: 'Bee_Aggression_Behaviour.csv'
The data file containes observational data from an aggression assay, where 325 bee dyads were inserted into an arena with a rotating dummy. Data indicates whether a behaviour was observed or not from one or both bees. Further datails in the Methods sections of Scarano et al. 2021
Number of variables/columns: 17
Number of cases/rows: 324
Variable List: 
A) Day: Date in which bees were tested, DD/MM/YYYY
B) Weather: Describes the weather on the trial date, Sunny / Cloudy
C) Hive: Hive colour recognised by the paint colour from which the bees have been acquired, Orange / White / Green / Yellow
D) Dummy: Which of two arenas used in that behavioural trial, A / B
E) Group: Represents the odours - VOCs and its mixtures with the respective concentrations, IAA / Geosmin6 / Geosmin3 / IAAGeo3 / IAAGeo6 / Control, Concentrations: 3 (10^-3) & 6 (10^-6)
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bee_al_2021/src; date -u; cat ALsimParameters.py OR.py neuron.py synapse.py sim.py experiment2.py; pip download pygenn --no-deps --no-binary :all: -d $TMPDIR/x 2>&1 | tail -3; pip index versions pygenn 2>&1 | head -3
```

```
Sat Dec 26 05:36:42 UTC 2026
from OR import or_params, or_ini
from neuron import orn_params, orn_ini, pn_params, pn_ini, ln_params, ln_ini
from synapse import n_orn_pn, orns_pns_ini, orns_pns_post_params, n_orn_ln, orns_lns_ini, orns_lns_post_params, pns_lns_ini, pns_lns_post_params, lns_pns_g, lns_pns_post_params, lns_lns_g, lns_lns_post_params
import sim
import subprocess

def std_paras():
    paras= dict()
    paras["or_params"]= or_params
    paras["or_ini"]= or_ini
    paras["orn_params"]= orn_params
    paras["orn_ini"]= orn_ini
    paras["pn_params"]= pn_params
    paras["pn_ini"]= pn_ini
    paras["ln_params"]= ln_params
    paras["ln_ini"]= ln_ini
    paras["n_orn_pn"]= n_orn_pn
    paras["orns_pns_ini"]= orns_pns_ini
    paras["orns_pns_post_params"]= orns_pns_post_params
[... 508 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bee_al_2021/src; python3 - <<'E'
import json
for f in ['figure2.ipynb','figure3.ipynb','figure_OR_interaction.ipynb']:
    nb=json.load(open(f)); print('#####',f)
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source']); print('--- cell',i,c['cell_type']); print(s[:5000])
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
            if t: print('>>>',t[:1500])
E
```

```
##### figure2.ipynb
--- cell 0 code
import numpy as np
import matplotlib.pyplot as plt
import sys
from helper import *

--- cell 1 code
label="2021-07-22-runs/run_hom"
gid="0.0"
pop= "PNs"
N= 800
spike_t= np.load(label+"_"+gid+"_"+pop+"_spike_t.npy")
spike_ID= np.load(label+"_"+gid+"_"+pop+"_spike_ID.npy")
t_total= spike_t[-1]
--- cell 2 code
mlabel="2021-07-22-runs/run_hom_0.0_odors_0_1"
mspike_t= np.load(mlabel+"_"+pop+"_spike_t.npy")
mspike_ID= np.load(mlabel+"_"+pop+"_spike_ID.npy")
mt_total= mspike_t[-1]
[... 762 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/l2.py <<'E'
import fsspec,io,pandas as pd,numpy as np
def g(i):
    with fsspec.open(f"https://ndownloader.figshare.com/files/{i}",block_size=2**20) as f: return f.read()
pd.set_option('display.width',250,'display.max_columns',30,'display.max_rows',200)
b=pd.read_csv(io.BytesIO(g(39730576)))
print(pd.crosstab([pd.to_datetime(b.Day,dayfirst=True),b.Hive],b.Group))
print(b.groupby('Group')['b.sting'].agg(['mean','sum','size']))
print('incons',((b['Sting.Bee1']|b['Sting.Bee2'])!=b['b.sting']).sum(),((b['Sting.Bee1']+b['Sting.Bee2'])!=b['number.sting']).sum(), b.duplicated().sum())
c=pd.read_csv(io.BytesIO(g(39730582)));F=c.columns[4:]
p=c.pivot_table(index='Bee_id',columns='Glo_id',values='Frame_1',aggfunc='size').fillna(0).astype(int);print(p)
d=c.groupby(['Bee_id','Glo_id','Odour']).size();print(d[d>1])
print('nan',c.isna().sum().sum());X=c[F].values
print('dup traces',c[c.duplicated(F,keep=False)].iloc[:,:4])
C=np.corrcoef(X);np.fill_diagonal(C,0);i,j=np.where(np.triu(C)>.98);print(len(i))
for a,k in list(zip(i,j))[:20]: print(C[a,k],list(c.iloc[a,:3]),list(c.iloc[k,:3]))
print('order glo by bee',c.groupby('Bee_id').Glo_id.unique().to_dict())
print('mean by third',X[:,:30].mean(),X[:,30:60].mean(),X[:,60:].mean()); print('pre means per trace range',np.abs(X[:,:30].mean(1)).max())
print(c.groupby('Odour')[list(F)].mean().T.iloc[::5])
E
uv run -q --no-project --with pandas,fsspec,aiohttp,requests python -I $TMPDIR/l2.py
```

```
Group              Control  Geosmin3  Geosmin6  IAA  IAAGeo3  IAAGeo6
Day        Hive                                                      
2019-09-20 Orange        1         1         1    1        1        1
2019-09-24 White         2         2         2    2        2        2
2019-09-25 Green         1         1         1    1        1        1
2019-09-26 Yellow        2         2         2    2        2        2
2019-09-27 White         1         1         1    1        1        1
2019-10-01 Green         1         1         1    1        1        1
2019-10-03 Yellow        1         1         1    1        1        1
2019-10-04 Green         1         1         1    1        1        1
2019-10-07 White         2         2         2    2        2        2
2019-10-08 Yellow        2         2         2    2        2        2
2019-10-09 Green         1         1         1    1        1        1
2019-10-10 Yellow        1         1         1    1        1        1
2019-10-11 Green         1         1         1    1        1        1
2019-10-14 Yellow        1         1         1    1        1        1
2019-10-17 Green         2         2         2    2        2        2
2019-10-18 Yellow        1         1         1    1        1        1
2019-10-22 White         2         2         2    2        2        2
2019-10-23 Green         1         1         1    1        1        1
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/l3.py <<'E'
import fsspec,io,pandas as pd,numpy as np,statsmodels.api as sm,itertools
from scipy import stats,optimize
from statsmodels.stats.multitest import multipletests as mt
def g(i):
    with fsspec.open(f"https://ndownloader.figshare.com/files/{i}",block_size=2**20) as f: return f.read()
pd.set_option('display.width',250,'display.max_columns',30,'display.max_rows',200)
b=pd.read_csv(io.BytesIO(g(39730576)));b['date']=pd.to_datetime(b.Day,dayfirst=True)
G=['Control','Geosmin6','Geosmin3','IAA','IAAGeo6','IAAGeo3']
def fit(d,rand=True):
    y=d['b.sting'].values.astype(float);X=np.column_stack([(d.Group==k).astype(float) for k in G])
    Z=np.column_stack([(d.Hive==h) for h in sorted(d.Hive.unique())]+[(d.Dummy==h) for h in 'AB']).astype(float);nh=d.Hive.nunique()
    def inner(lt):
        s=np.r_[np.full(nh,lt[0]),np.full(2,lt[1])]; W=np.column_stack([X,Z*s]); p=X.shape[1]
        P=np.diag(np.r_[np.zeros(p),np.ones(nh+2)]);t=np.zeros(W.shape[1])
        for _ in range(100):
            m=1/(1+np.exp(-W@t));H=W.T@(W*(m*(1-m))[:,None])+P;st=np.linalg.solve(H,W.T@(y-m)-P@t);t+=st
            if abs(st).max()<1e-10:break
        eta=W@t;ll=(y*eta-np.logaddexp(0,eta)).sum()-.5*(t[p:]**2).sum()
        Hu=H[p:,p:]
        return t,H,ll-.5*np.linalg.slogdet(Hu)[1],p
    # profile: joint mode of beta,u (PQL-like nAGQ=0)
    r=min((optimize.minimize(lambda q:-inner(np.abs(q))[2],x0,method='Nelder-Mead') for x0 in ([.5,.5],[.1,.1],[1,.1])),key=lambda r:r.fun) if rand else None
    q=np.abs(r.x) if rand else np.zeros(2)
    t,H,ll,p=inner(q);V=np.linalg.inv(H)[:p,:p];return t[:p],V,q
for nm,d in [('all',b),('to Aug10',b[b.date<='2020-08-10'])]:
    print(nm,len(d),d.groupby('Group')['b.sting'].agg(['mean','sum','size']).loc[G].to_dict())
    print(pd.crosstab(d.Hive,d.Group),pd.crosstab(d.Dummy,d.Group))
    for rnd in (1,0):
        be,V,q=fit(d,rnd);print('sd',q)
        L=[]
        for i,j in itertools.combinations(range(6),2):
            z=(be[j]-be[i])/np.sqrt(V[i,i]+V[j,j]-2*V[i,j]);L.append((G[j],G[i],z,2*stats.norm.sf(abs(z)),2*stats.t.sf(abs(z),47)))
        L=pd.DataFrame(L,columns=['a','b','z','pz','pt']);L['bh15']=mt(L.pz,method='fdr_bh')[1];print(L.round(4))
e=pd.read_csv(io.BytesIO(g(39730579)));E=e.values[:,1:]*1e6
def dunn(M):
    R=np.apply_along_axis(stats.rankdata,1,M).sum(0);n,k=M.shape;z=(R[1:]-R[0])/np.sqrt(n*k*(k+1)/6);p=2*stats.norm.sf(abs(z));return z,p,np.minimum(1,p*4)
for l,o in enumerate(['MO','IAA3','IAA1']):
    A=E[:,5*l:5*l+5]
    N=(A+1)/(A[:,:1]+1) if l==0 else A/A[:,:1]
    for nm,M in [('norm',N),('raw',A)]:
        z,p,pa=dunn(M);print(o,nm,'mean',M.mean(0).round(3),'z',z.round(2),'p',p.round(4),'adj',pa.round(4),'fried',stats.friedmanchisquare(*M.T).pvalue)
    print('  paired t',[ (round(stats.ttest_rel(A[:,k],A[:,0]).pvalue*4,4)) for k in range(1,5)])
A=E[:,10:];print('reduced',(A[:,1:]<A[:,:1]).sum(0));N=A/A[:,:1];print('additive a',((A[:,:1]+E[:,1:5])/A[:,:1]).mean(0),'b',((A[:,:1]+E[:,1:5]-E[:,:1])/A[:,:1]).mean(0),'mix',N[:,1:].mean(0))
keep=E[:,0]+1>0;print('excl',(~keep).sum(),((E[keep,:5]+1)/(E[keep,:1]+1)).mean(0))
c=pd.read_csv(io.BytesIO(g(39730582)));F=list(c.columns[4:])
c['r']=c[F[30:60]].mean(axis=1);T=c.pivot(index=['Bee_id','Glo_id'],columns='Odour',values='r');print(T.groupby('Glo_id').mean().round(2).join(T.groupby('Glo_id').size().rename('n')))
for a,k in [('Geo6','Geo3'),('IAA','IAA-Geo6'),('IAA','IAA-Geo3'),('IAA-Geo6','IAA-Geo3')]:
    print(a,k);D=(T[a]-T[k]).dropna()
    print(pd.DataFrame({gl:dict(n=len(x),d=x.mean(),t=stats.ttest_1samp(x,0).statistic,p=stats.ttest_1samp(x,0).pvalue) for gl,x in D.groupby('Glo_id')}).T.round(3).T.to_string())
E
uv run -q --no-project --with pandas,fsspec,aiohttp,requests,statsmodels,scipy python -I $TMPDIR/l3.py; date -u
```

```
all 324 {'mean': {'Control': 0.12962962962962962, 'Geosmin6': 0.10416666666666667, 'Geosmin3': 0.14583333333333334, 'IAA': 0.5079365079365079, 'IAAGeo6': 0.20634920634920634, 'IAAGeo3': 0.4375}, 'sum': {'Control': 7, 'Geosmin6': 5, 'Geosmin3': 7, 'IAA': 32, 'IAAGeo6': 13, 'IAAGeo3': 21}, 'size': {'Control': 54, 'Geosmin6': 48, 'Geosmin3': 48, 'IAA': 63, 'IAAGeo6': 63, 'IAAGeo3': 48}}
Group   Control  Geosmin3  Geosmin6  IAA  IAAGeo3  IAAGeo6
Hive                                                      
Green        13        13        13   13       13       13
Orange        5         5         5    5        5        5
White        15        13        13   21       13       21
Yellow       21        17        17   24       17       24 Group  Control  Geosmin3  Geosmin6  IAA  IAAGeo3  IAAGeo6
Dummy                                                    
A           27        24        24   27       25       36
B           27        24        24   36       23       27
sd [0.24985861 0.33305416]
           a         b       z      pz      pt    bh15
0   Geosmin6   Control -0.4032  0.6868  0.6886  0.7359
1   Geosmin3   Control  0.2201  0.8258  0.8268  0.8258
2        IAA   Control  4.0580  0.0000  0.0002  0.0004
3    IAAGeo6   Control  1.2126  0.2253  0.2314  0.3379
4    IAAGeo3   Control  3.3556  0.0008  0.0016  0.0024
5   Geosmin3  Geosmin6  0.6045  0.5455  0.5484  0.6295
6        IAA  Geosmin6  4.0904  0.0000  0.0002  0.0004
7    IAAGeo6  Geosmin6  1.5397  0.1236  0.1303  0.2061
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/scarano-2023; cat > entries/scarano-2023/alsim.py <<'E'
"""The antennal lobe model of Scarano et al. (2023), rewritten in numba.

Source of every equation and parameter: github.com/tnowotny/bee_al_2021 at commit
c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8 (OR.py, neuron.py, synapse.py, ALsimParameters.py, helper.py,
experiment1.py, experiment2.py, experiment3.py, scan_geo_breadth.py), which the claims file says to rerun.
The code uses PyGeNN 4, which has no distribution on PyPI and so cannot be put in a hashed lock file.

Kept as in the code: the Euler scheme and its order (synaptic input of the last step, then neurons, then
decay), the 0.2 ms step, the clipping of receptor fractions at 0 and 1, all constants, the way odours, Hill
exponents and connections are drawn.

Different from the code (assumed not to matter; the notebook checks the receptor neurons' spike
counts against those printed in figure2.ipynb, and the simulator against slower settings):
- PN and LN runs start every trial from the network's state after 3 s without odour and simulate 0.9 s
  before, 3 s during and 0.3 s after the odour. The code runs all trials in one sequence, 9 s apart.
- The white noise comes from a table of 2**20 standard normal numbers read at a random place in each
  step (`exact_noise=True` draws every number). Neurons are in single precision, the code in double.
- All-to-all inhibition is summed per glomerulus, which is the same arithmetic as the dense matrix.
"""
import numpy as np
from numba import njit, prange

NGLO, NORN, NPN, NLN = 160, 60, 5, 25
DT = 0.2
CONC = 1e-7 * np.power(10, 0.25) ** np.arange(25)  # experiment1.py
BIN = 5.0  # ms, bins of the PN spike counts (a standard choice, 1/20 of the SDF's width)
IAA = dict(sigma=3.0, eta=0.8, k2=0.1)       # Methods; ALsimParameters.py
GEO = dict(sigma=10.0, eta=4.4, k2=0.003)    # Methods; ALsimParameters.py
GEO_SHIFT = 30


def gauss_odor(m, sigma, eta, k2):
    """helper.gauss_odor: binding rate per receptor type (circular distance) and activation rate."""
    d = np.arange(NGLO) - m
    d = np.minimum(np.abs(d), np.abs(d + NGLO))
    d = np.minimum(np.abs(d), np.abs(d - NGLO))
    return np.column_stack([10.0 ** eta * np.exp(-d ** 2 / (2 * sigma ** 2)), np.full(NGLO, k2)])


def iaa_geosmin(rng, shift=GEO_SHIFT, k2_geo=GEO["k2"]):
    """The "IAA" and "Geosmin" odours, peaks `shift` types apart, shuffled with one permutation."""
    p = rng.permutation(NGLO)
    a = gauss_odor(NGLO // 2, IAA["sigma"], IAA["eta"], IAA["k2"])
    g = gauss_odor(NGLO // 2 + shift, GEO["sigma"], GEO["eta"], k2_geo)
    return [a[p], g[p]]


def draw_until(rng, mu, sd, lo, hi):
    while True:
        x = rng.normal(mu, sd)
        if lo <= x <= hi:
            return x


def experiment1_odors(rng, n=100):
    """experiment1.py: "IAA", "Geosmin" and n - 2 random odours. Returns odours, sigma of each."""
    odors, sig = iaa_geosmin(rng), [IAA["sigma"], GEO["sigma"]]
    for _ in range(n - 2):
        s = draw_until(rng, 3, 0.5, 1.5, np.inf)
        eta = draw_until(rng, 1.5, 0.5, 0.0, 4.0)
        k2 = draw_until(rng, 0.02, 0.02, 0.003, 0.2)
        odors.append(gauss_odor(0, s, eta, k2)[rng.permutation(NGLO)])
        sig.append(s)
    return np.array(odors), np.array(sig)


def breadth_scan_odors():
    """scan_geo_breadth.py: 3 sensitivities x 3 activations x 11 breadths, not shuffled."""
    odors, par = [], []
    for A in (-1, 0, 1):
        for a in (-1, 0, 1):
            for b in range(-5, 6):
                par.append((GEO["eta"] + A, GEO["k2"] * 2.0 ** a, GEO["sigma"] * 10 ** (0.2 * b)))
                odors.append(gauss_odor(NGLO // 2 + GEO_SHIFT, par[-1][2], par[-1][0], par[-1][1]))
    return np.array(odors), np.array(par)


def hill(rng):
    return rng.uniform(0.95, 1.05, NGLO)


def connections(rng):
    """12 receptor neurons of the own type for each PN and LN, drawn with replacement (synapse.py).
    Returned as lists of targets per receptor neuron (PNs numbered first, then LNs)."""
    n_t = NGLO * (NPN + NLN)
    glo = np.r_[np.repeat(np.arange(NGLO), NPN), np.repeat(np.arange(NGLO), NLN)]
    pre = (glo[:, None] * NORN + rng.integers(0, NORN, (n_t, 12))).ravel()
    trg = np.repeat(np.arange(n_t), 12)
    order = np.argsort(pre, kind="stable")
    start = np.searchsorted(pre[order], np.arange(NGLO * NORN + 1))
    return start.astype(np.int64), trg[order].astype(np.int64)


@njit(fastmath=True, inline="always")
def _lif(V, a, I, G, gad, scale, noise, nA, spk):
    """One Euler step. I is a current, G a conductance towards 0 mV; inhibition is added by the caller."""
    n = 0
    for i in range(V.size):
        v = V[i]
        ai = a[i]
        v += np.float32(DT) * (np.float32(0.01) * (np.float32(-60.0) - v) + gad * ai * (np.float32(-70.0) - v)
                               + scale * I[i] - G[i] * v + nA * noise[i])
        ai -= ai * np.float32(DT / 1000.0)
        s = v >= np.float32(-40.0)
        V[i] = np.float32(-70.0) if s else v
        a[i] = ai + (np.float32(0.5) if s else np.float32(0.0))
        spk[i] = 1 if s else 0
        n += spk[i]
    return n


@njit(fastmath=False)
def _receptors(rb, ra, r0, tot, k1, k2):
    """OR.py, two odour channels, k_-1 = k_-2 = 0.025 kHz, with the code's clipping."""
    for g in range(NGLO):
        for c in range(2):
            rb[c, g] = min(1.0, rb[c, g] + DT * (k1[c, g] * r0[g] - 0.025 * rb[c, g] + 0.025 * ra[c, g]
                                                  - k2[c, g] * rb[c, g]))
            ra[c, g] = min(1.0, ra[c, g] + DT * (k2[c, g] * rb[c, g] - 0.025 * ra[c, g]))
        tot[g] = min(1.0, ra[0, g] + ra[1, g])
        r0[g] = max(0.0, 1.0 - min(1.0, rb[0, g] + rb[1, g]) - tot[g])


@njit(fastmath=True)
def _run(k1, k2, table, seed, start, trg, state, t_pre, t_on, t_post, with_al, exact_noise, pn_bins, orn_count):
    """One trial. `state` holds the neurons' variables and is changed in place."""
    np.random.seed(seed)
    nA = np.float32(1.4 / np.sqrt(DT))
    n_orn, n_pn, n_ln = NGLO * NORN, NGLO * NPN, NGLO * NLN
    V, a, gE, sPL, sI = state
    n_all = n_orn + (n_pn + n_ln if with_al else 0)
    I = np.zeros(n_all, np.float32)
    G = np.zeros(n_all, np.float32)
    spk = np.zeros(n_all, np.uint8)
    noise = np.empty(n_all, np.float32)
    rb, ra = np.zeros((2, NGLO)), np.zeros((2, NGLO))
    r0, tot, zero = np.ones(NGLO), np.zeros(NGLO), np.zeros((2, NGLO))
    dE, dI = np.float32(np.exp(-DT / 10.0)), np.float32(np.exp(-DT / 20.0))
    on, off = int(round(t_pre / DT)), int(round((t_pre + t_on) / DT))
    steps = int(round((t_pre + t_on + t_post) / DT))
    per_bin = int(round(BIN / DT))
    lng = np.zeros(NGLO, np.float32)
    for t in range(steps):
        for g in range(NGLO):
            x = np.float32(tot[g])
            for i in range(g * NORN, (g + 1) * NORN):
                I[i] = x
        if exact_noise:
            for i in range(n_all):
                noise[i] = np.random.normal()
            z = noise
        else:
            o = np.random.randint(0, table.size - n_all)
            z = table[o:o + n_all]
        n = _lif(V[:n_orn], a[:n_orn], I[:n_orn], G[:n_orn], np.float32(0.0015), np.float32(10.0),
                 z[:n_orn], nA, spk[:n_orn])
        orn_count[0] += n
        if with_al:
            tI = np.float32(0.0)
            for g in range(NGLO):
                tI += sI[g]
            for g in range(NGLO):   # inhibition from all other glomeruli, reversal -80 mV
                inh = tI - sI[g]
                gp, gl = np.float32(5.5e-5) * inh, np.float32(2.0e-5) * inh
                for i in range(g * NPN, (g + 1) * NPN):
                    G[n_orn + i] = gE[i] + gp
                    I[n_orn + i] = np.float32(-80.0) * gp
                e = np.float32(0.001) * sPL[g]
                for i in range(g * NLN, (g + 1) * NLN):
                    G[n_orn + n_pn + i] = gE[n_pn + i] + e + gl
                    I[n_orn + n_pn + i] = np.float32(-80.0) * gl
            p0, l0 = n_orn, n_orn + n_pn
            np_ = _lif(V[p0:l0], a[p0:l0], I[p0:l0], G[p0:l0], np.float32(0.0), np.float32(1.0),
                       z[p0:l0], nA, spk[p0:l0])
            nl_ = _lif(V[l0:n_all], a[l0:n_all], I[l0:n_all], G[l0:n_all], np.float32(0.0005), np.float32(1.0),
                       z[l0:n_all], nA, spk[l0:n_all])
            for i in range(n_pn + n_ln):
                gE[i] *= dE
            for g in range(NGLO):
                sPL[g] *= dE
                sI[g] *= dI
            if n:
                for i in range(n_orn):
                    if spk[i]:
                        for j in range(start[i], start[i + 1]):
                            gE[trg[j]] += np.float32(0.008)
            if np_:
                b = t // per_bin
                for i in range(n_pn):
                    if spk[p0 + i]:
                        sPL[i // NPN] += np.float32(1.0)
                        pn_bins[b, i // NPN] += np.float32(1.0)
            if nl_:
                for g in range(NGLO):
                    c = 0
                    for i in range(l0 + g * NLN, l0 + (g + 1) * NLN):
                        c += spk[i]
                    lng[g] = c
                for g in range(NGLO):
                    sI[g] += lng[g]
        if on <= t < off:
            _receptors(rb, ra, r0, tot, k1, k2)
        else:
            _receptors(rb, ra, r0, tot, zero, k2)


def _rest(with_al):
    n = NGLO * (NORN + (NPN + NLN if with_al else 0))
    return (np.full(n, -60.0, np.float32), np.zeros(n, np.float32), np.zeros(NGLO * (NPN + NLN), np.float32),
            np.zeros(NGLO, np.float32), np.zeros(NGLO, np.float32))


def _table(rng):
    z = rng.standard_normal(2 ** 20).astype(np.float32)
    return (z - z.mean()) / z.std()


@njit(parallel=True)
def _batch(k1, k2, table, seeds, start, trg, s0, t_pre, t_on, t_post, with_al, exact, kernel, wins):
    n = k1.shape[0]
    counts = np.zeros(n, np.int64)
    nb = int(round((t_pre + t_on + t_post) / BIN))
    mean, mx = np.zeros((n, wins.shape[0], NGLO)), np.zeros((n, NGLO))
    h = kernel.size // 2
    for k in prange(n):
        st = (s0[0].copy(), s0[1].copy(), s0[2].copy(), s0[3].copy(), s0[4].copy())
        bins = np.zeros((nb if with_al else 1, NGLO), np.float32)
        c = np.zeros(1, np.int64)
        _run(k1[k], k2[k], table, seeds[k], start, trg, st, t_pre, t_on, t_post, with_al, exact, bins, c)
        counts[k] = c[0]
        if with_al:
            for g in range(NGLO):
                sdf = np.zeros(nb)
                for b in range(nb):
                    if bins[b, g] > 0:
                        for q in range(max(0, b - h), min(nb, b + h + 1)):
                            sdf[q] += bins[b, g] * kernel[q - b + h]
                mx[k, g] = sdf.max() / NPN
                for w in range(wins.shape[0]):
                    mean[k, w, g] = sdf[wins[w, 0]:wins[w, 1]].mean() / NPN
    return counts, mean, mx


def rates(odor_pairs, conc_pairs, hill_exp):
    """(k1 c)^n and k2 per trial and channel (helper.set_odor_simple)."""
    od = np.asarray(odor_pairs)                       # trials x 2 x types x 2
    k1 = (od[..., 0] * np.asarray(conc_pairs)[..., None]) ** hill_exp
    return k1, od[..., 1].copy()


def simulate_al(odor_pairs, conc_pairs, hill_exp, rng, exact_noise=False):
    """Full network. Returns, per trial, the SDF (Gaussian, 100 ms, Hz, cut at 3 sd as in helper.make_sdf)
    averaged over the 5 PNs of each glomerulus: its mean over (0) the 3 s odour, the paper's window, and
    (1) -0.6 to 2.4 s, the window of figure3.ipynb, and its maximum over the trial."""
    k1, k2 = rates(odor_pairs, conc_pairs, hill_exp)
    start, trg = connections(rng)
    table = _table(rng)
    s0 = _rest(True)
    zero = np.zeros((2, NGLO))
    seeds = rng.integers(0, 2 ** 31 - 1, len(k1) + 1)
    _run(zero, zero, table, seeds[-1], start, trg, s0, 3000.0, 0.0, 0.0, True, exact_noise,
         np.zeros((int(3000 / BIN), NGLO), np.float32), np.zeros(1, np.int64))
    x = np.arange(-int(300 / BIN), int(300 / BIN) + 1) * BIN
    kernel = np.exp(-x ** 2 / (2 * 100.0 ** 2)) / (100.0 * np.sqrt(2 * np.pi)) * 1000.0
    wins = np.array([[900, 3900], [300, 3300]]) // int(BIN)
    _, mean, mx = _batch(k1, k2, table, seeds, start, trg, s0, 900.0, 3000.0, 300.0, True, exact_noise,
                         kernel, wins)
    return mean, mx


def simulate_orn(odor_pairs, conc_pairs, hill_exp, rng, exact_noise=False):
    """experiment3.py: receptor neurons only. Spikes of all of them in the 12 s of each trial (3 s before,
    3 s odour, 6 s after), as summed in figure2.ipynb."""
    k1, k2 = rates(odor_pairs, conc_pairs, hill_exp)
    s0 = _rest(False)
    e = np.zeros(1, np.int64)
    seeds = rng.integers(0, 2 ** 31 - 1, len(k1))
    return _batch(k1, k2, _table(rng), seeds, e, e, s0, 3000.0, 3000.0, 6000.0, False, exact_noise,
                  np.ones(1), np.zeros((1, 2), np.int64))[0]


EAG_STIMULI = [(a, g) for a in (0.0, 1e-3, 1e-1) for g in (0.0, 1e-6, 1e-5, 1e-4, 1e-3)]


def experiment3(rng, shift=GEO_SHIFT, k2_geo=GEO["k2"], exact_noise=False):
    h = hill(rng)
    pair = iaa_geosmin(rng, shift, k2_geo)
    return simulate_orn([pair] * 15, EAG_STIMULI, h, rng, exact_noise)


def monotonicity(x):
    """Methods: m = (x(10^-1) - max x) / mean x over the 25 concentrations (last axis)."""
    return (x[..., -1] - x.max(-1)) / x.mean(-1)
E
cat > $TMPDIR/t.py <<'E'
import sys,time,numpy as np;sys.path.insert(0,'entries/scarano-2023')
import alsim as m
r=np.random.default_rng(1)
for ex in (False,True):
    t=time.time();c=m.experiment3(r,exact_noise=ex);print(ex,time.time()-t,c)
t=time.time();c=m.experiment3(r);print(time.time()-t,c)
print('published [ 83216. 144112. 254221. 340900. 404591. 257657. 317778. 412115. 440051. 431569. 731784. 787936. 866209. 870700. 803377.]')
od,s=m.experiment1_odors(r);h=m.hill(r)
z=np.zeros_like(od[0])
P=[(od[o],z) for o in (0,1,2,3) for c in range(25)];C=[(c,0) for o in range(4) for c in m.CONC]
for ex in (False,True):
    t=time.time();mean,mx=m.simulate_al(P,C,h,np.random.default_rng(5),exact_noise=ex);print('AL',ex,time.time()-t)
    M=mean.reshape(4,25,2,160)
    for o in range(4):
        g=M[o,:,0].sum(0).argmax();print(o,g,M[o,:,0,g].round(1), mx.reshape(4,25,160)[o,::4,g].round(0))
E
uv run -q --no-project --with numba,numpy python $TMPDIR/t.py; date -u
```

```
False 7.343429088592529 [ 83542 145496 259204 346752 411848 264087 323214 421223 447669 438661
 762306 818044 897279 899667 828045]
True 79.18433117866516 [ 83506 146274 258370 345561 410745 258355 319937 416708 444544 436954
 753336 811283 890552 893442 822475]
1.6566424369812012 [ 83318 146975 257953 345948 410388 261802 323104 418627 445540 437571
 753728 811301 891194 895173 823615]
published [ 83216. 144112. 254221. 340900. 404591. 257657. 317778. 412115. 440051. 431569. 731784. 787936. 866209. 870700. 803377.]
AL False 8.093019485473633
0 143 [5.000e-01 4.000e-01 3.000e-01 3.000e-01 3.000e-01 2.000e-01 3.000e-01
 6.000e-01 1.100e+00 3.400e+00 7.900e+00 1.570e+01 3.020e+01 5.310e+01
 8.390e+01 1.212e+02 1.584e+02 1.910e+02 2.122e+02 2.234e+02 2.273e+02
 2.245e+02 2.200e+02 2.112e+02 2.051e+02] [  2.   1.   3.  39. 186. 271. 235.]
1 119 [ 1.3  3.1  4.5  7.8 10.8 12.4 12.1 11.8  9.2  8.3  6.6  4.7  3.3  2.6
  1.7  1.   0.8  1.2  0.8  0.6  0.4  0.4  0.4  0.3  0.3] [ 3. 14. 12.  8.  3.  2.  2.]
2 55 [  0.2   0.3   0.3   0.4   1.5   3.4   7.   15.4  28.9  48.2  74.3 102.6
 130.  150.4 164.6 171.7 173.7 174.2 172.2 169.2 165.5 161.6 158.1 153.4
 150.9] [  1.   4.  38. 156. 206. 195. 176.]
3 81 [  0.2   0.5   0.5   0.5   0.5   0.6   0.5   0.3   0.    0.5   0.3   0.5
   0.5   1.6   3.3   7.6  16.   29.3  49.   72.2  96.3 116.  130.5 138.
 139.7] [  1.   1.   1.   2.  20. 116. 163.]
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/a.py <<'E'
import sys,time,numpy as np;sys.path.insert(0,'entries/scarano-2023')
import alsim as m
pub=np.array([83216,144112,254221,340900,404591,257657,317778,412115,440051,431569,731784,787936,866209,870700,803377])
X=np.array([m.experiment3(np.random.default_rng(s)) for s in range(16)])
print('min',X.min(0));print('pub',pub);print('max',X.max(0));print('z',((pub-X.mean(0))/X.std(0,ddof=1)).round(2));print('ratio',(pub/X.mean(0)).round(3))
E
cat > $TMPDIR/b.py <<'E'
import sys,time,numpy as np,resource;sys.path.insert(0,'entries/scarano-2023')
import alsim as m
r=np.random.default_rng(3);od,s=m.experiment1_odors(r);h=m.hill(r);z=np.zeros_like(od[0])
P=[(od[o],z) for o in range(2)];m.simulate_al(P,[(1e-3,0)]*2,h,np.random.default_rng(5))
n=12;P=[(od[o],z) for o in range(n) for c in range(25)];C=[(c,0) for o in range(n) for c in m.CONC]
t=time.time();mean,mx=m.simulate_al(P,C,h,np.random.default_rng(5));print('300 trials, 2 threads',time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
E
(NUMBA_NUM_THREADS=2 uv run -q --no-project --with numba,numpy python $TMPDIR/a.py) & (NUMBA_NUM_THREADS=2 uv run -q --no-project --with numba,numpy python $TMPDIR/b.py) & wait
date -u; lscpu | grep -E 'Model name|Flags' | cut -c1-60; lscpu | grep -o 'avx[^ ]*' | sort -u | tr '\n' ' '
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'])
for i,c in enumerate(nb['cells'][:12]+nb['cells'][-4:]): print('---',i,c['cell_type'],c['metadata'],'\n',''.join(c['source'])[:1800])
E
tail -c 7000 attempts/fouke-2025-01.yaml; sed -n 1,60p tools/entry.py; grep -n "def \|errors.append\|problem(" tools/entry.py | head -120; cat questions/README.md | head -40
```

```
300 trials, 2 threads 46.495232343673706 306336
min [ 82973 144935 257465 345207 409740 259682 320554 418376 445035 436649
 747570 806279 886895 890557 820223]
pub [ 83216 144112 254221 340900 404591 257657 317778 412115 440051 431569
 731784 787936 866209 870700 803377]
max [ 84024 147660 259644 346961 412122 275140 334784 431065 453717 441832
 762306 818568 897279 899684 828045]
z [ -0.62  -2.32  -6.57 -12.18  -8.57  -1.8   -2.02  -2.8   -3.17  -5.57
  -5.98  -7.39  -8.8   -8.9   -8.36]
ratio [0.998 0.987 0.984 0.985 0.985 0.97  0.973 0.974 0.98  0.983 0.969 0.97
 0.971 0.973 0.975]
Sat Dec 26 05:46:45 UTC 2026
Model name:                              AMD EPYC 9V45 96-Co
Flags:                                   fpu vme de pse tsc 
avx avx2 avx512_bf16 avx512_bitalg avx512_vbmi2 avx512_vnni avx512_vp2intersect avx512_vpopcntdq avx512bw avx512cd avx512dq avx512f avx512ifma avx512vbmi avx512vl avx_vnni
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
--- 0 markdown {} 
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

[... 513 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bee_al_2021; git log --format='%h %ad %s' --date=iso | head -60; echo; B=$(git rev-list -1 --before='2021-07-23' HEAD); echo base $B; git diff --stat $B HEAD | cat; git diff $B HEAD -- '*OR.py' '*neuron.py' '*synapse.py' '*ALsimParameters.py' '*sim.py' '*ALsim.py' '*helper.py' '*experiment3.py' | head -250
```

```
c07d766 2024-01-31 09:47:09 +0000 Update README.md
9917683 2022-11-08 14:25:49 +0000 Updated readme and small fix on comment in experiment3.py.
134242a 2021-07-28 19:27:30 +0100 Updates to figure 3.
97a99ef 2021-07-27 12:25:08 +0100 Merge branch 'main' of github.com:tnowotny/bee_al_2021
444fc02 2021-07-27 12:23:39 +0100 Chaged the range of A that's scanned for teh breadth scan.
1251fd9 2021-07-23 22:14:12 +0100 Some minor error fixes.
3d43865 2021-07-23 18:09:31 +0100 Added new experiment of systematically scanning protperties of the "geosmin" odor.
2f615f1 2021-07-23 13:28:25 +0100 made some changes to make the handling of spike recordings and ORN spike count recordings a bit more tidy. Previously ORNs were switched to recoding counts only but the detailed example figure would not work that needs ORN spike times.
783de3c 2021-07-23 10:24:46 +0100 Udated the Jupyter notebooks for making figures
3bdbcd9 2021-07-22 22:14:54 +0100 Delete plot_sdf.py
2761c5d 2021-07-22 22:12:07 +0100 Merge pull request #5 from tnowotny/add-license-1
d25098e 2021-07-22 22:11:35 +0100 Create LICENSE
642ca0b 2021-07-22 22:08:18 +0100 Changed lower limit for activation to match geosmin activation.
ea08618 2021-07-22 22:05:33 +0100 Merge pull request #4 from tnowotny/optimize
0783e16 2021-07-22 22:02:22 +0100 Update README.md
cb21079 2021-07-22 22:01:56 +0100 Update README.md
4cde7d5 2021-07-22 21:17:34 +0100 More tidying up.
0547da9 2021-07-22 16:23:39 +0100 Last parameter tweaking for now. And some more tidying.
c32e378 2021-07-21 19:52:22 +0100 Adding missing files for the optimization work.
ff0e034 2021-07-21 19:49:48 +0100 A lot of hand-tuning and automated fitting has been attemoted here. Automated fitting was not yet successful but hand-fitting eventually ok. It was important to make sure that PNs are not receiving maore excitatory drive than LNs as they otherwise escape inhibition initially with early spikes. We do not see this in the data.
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/scarano-2023/alsim.py';s=open(p).read()
s=s.replace("with_al, exact_noise, pn_bins, orn_count):\n    \"\"\"One trial.","with_al, exact_noise, pn_bins, orn_count, reset):\n    \"\"\"One trial.")
s=s.replace("""        if on <= t < off:
            _receptors(rb""","""        if reset and t == off:
            rb[:] = 0.0
            ra[:] = 0.0
            tot[:] = 0.0
            r0[:] = 1.0
        if on <= t < off:
            _receptors(rb""")
s=s.replace("with_al, exact, kernel, wins):\n    n = k1","with_al, exact, kernel, wins, reset):\n    n = k1")
s=s.replace("t_post, with_al, exact, bins, c)","t_post, with_al, exact, bins, c, reset)")
s=s.replace("np.zeros((int(3000 / BIN), NGLO), np.float32), np.zeros(1, np.int64))","np.zeros((int(3000 / BIN), NGLO), np.float32), np.zeros(1, np.int64), False)")
s=s.replace("                         kernel, wins)\n","                         kernel, wins, False)\n")
s=s.replace("def simulate_orn(odor_pairs, conc_pairs, hill_exp, rng, exact_noise=False):","def simulate_orn(odor_pairs, conc_pairs, hill_exp, rng, exact_noise=False, reset=False):")
s=s.replace("np.ones(1), np.zeros((1, 2), np.int64))[0]","np.ones(1), np.zeros((1, 2), np.int64), reset)[0]")
s=s.replace("""6 s after), as summed in figure2.ipynb.\"\"\"""","""6 s after), as summed in figure2.ipynb.

    reset=True sets all receptors to unbound when the odour stops. The Methods' equations do not do this.
    ALsim.py changes the odour with push_state_to_device("ORs"), which sends every receptor variable from
    the host to the device; the host's copies of the receptor states are never updated, so on a GPU the
    push puts them back to their initial values.\"\"\"""")
s=s.replace("k2_geo=GEO[\"k2\"], exact_noise=False):\n    h = hill","k2_geo=GEO[\"k2\"], exact_noise=False, reset=False):\n    h = hill")
s=s.replace("EAG_STIMULI, h, rng, exact_noise)","EAG_STIMULI, h, rng, exact_noise, reset)")
open(p,'w').write(s)
E
cat > $TMPDIR/a.py <<'E'
import sys,time,numpy as np;sys.path.insert(0,'entries/scarano-2023')
import alsim as m
pub=np.array([83216,144112,254221,340900,404591,257657,317778,412115,440051,431569,731784,787936,866209,870700,803377])
np.set_printoptions(linewidth=200)
for rs in (False,True):
    X=np.array([m.experiment3(np.random.default_rng(s),reset=rs) for s in range(10)])
    print(rs,'ratio',(pub/X.mean(0)).round(3));print('z',((pub-X.mean(0))/X.std(0,ddof=1)).round(2))
E
time uv run -q --no-project --with numba,numpy python $TMPDIR/a.py; date -u
```

```
False ratio [0.998 0.988 0.984 0.985 0.985 0.974 0.976 0.976 0.982 0.984 0.969 0.97  0.971 0.973 0.976]
z [-0.65 -2.08 -5.5  -9.83 -8.95 -1.45 -1.81 -2.49 -3.05 -6.08 -7.13 -8.81 -9.35 -8.43 -7.39]
True ratio [0.998 0.996 0.996 0.998 0.998 0.998 1.    0.996 0.999 0.998 0.998 0.998 0.998 0.998 0.999]
z [-0.65 -0.64 -1.5  -1.6  -0.96 -0.11 -0.03 -0.38 -0.16 -0.81 -0.42 -0.62 -0.81 -0.54 -0.31]

real	0m39.611s
user	2m9.896s
sys	0m0.139s
Sat Dec 26 05:48:13 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/scarano-2023/alsim.py';s=open(p).read()
a=s.index('    n = 0\n    for i in range(V.size):'); b=s.index('    return n\n',a)
s=s[:a]+'''    n = np.float32(0.0)
    for i in range(V.size):
        v = V[i]
        ai = a[i]
        v = v + np.float32(DT) * (np.float32(0.01) * (np.float32(-60.0) - v)
                                  + gad * ai * (np.float32(-70.0) - v) + scale * I[i] - G[i] * v + nA * noise[i])
        s = np.float32(1.0) if v >= np.float32(-40.0) else np.float32(0.0)
        V[i] = v + s * (np.float32(-70.0) - v)
        a[i] = ai * np.float32(1.0 - DT / 1000.0) + np.float32(0.5) * s
        spk[i] = s
        n += s
'''+s[b:]
s=s.replace("spk = np.zeros(n_all, np.uint8)","spk = np.zeros(n_all, np.float32)").replace("if spk[i]:","if spk[i] > 0:").replace("if spk[p0 + i]:","if spk[p0 + i] > 0:")
s=s.replace("                    c = 0\n","                    c = np.float32(0.0)\n").replace("orn_count[0] += n\n","orn_count[0] += int(n)\n")
open(p,'w').write(s)
E
cat > $TMPDIR/b.py <<'E'
import sys,time,numpy as np;sys.path.insert(0,'entries/scarano-2023')
import alsim as m
r=np.random.default_rng(3);od,s=m.experiment1_odors(r);h=m.hill(r);z=np.zeros_like(od[0])
m.simulate_al([(od[0],z)]*2,[(1e-3,0)]*2,h,np.random.default_rng(5))
P=[(od[o],z) for o in range(4) for c in range(25)];C=[(c,0) for o in range(4) for c in m.CONC]
t=time.time();mean,mx=m.simulate_al(P,C,h,np.random.default_rng(5));print('100 trials, 4 threads',time.time()-t)
M=mean.reshape(4,25,2,160)
for o in range(3): g=M[o,:,0].sum(0).argmax();print(o,M[o,::3,0,g].round(1))
print(m.experiment3(np.random.default_rng(0),reset=True))
E
uv run -q --no-project --with numba,numpy python $TMPDIR/b.py; NUMBA_CPU_FEATURES=+prefer-256-bit true; date -u
```

```
100 trials, 4 threads 7.921416521072388
0 [  0.5   0.3   0.3   4.9  37.3 133.1 216.3 225.  204.9]
1 [ 1.6  7.1 11.9  7.8  4.3  1.5  0.8  0.4  0.1]
2 [  0.3   0.5   1.2  12.5  62.1 123.4 138.6 128.6 115.9]
[ 83784 145725 255027 340815 404277 254369 315644 409820 437381 430457
 728539 786475 864306 868296 801045]
Sat Dec 26 05:48:43 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/scarano-2023/alsim.py';s=open(p).read()
a=s.index('    n = np.float32(0.0)\n    for i in range(V.size):'); b=s.index('    return n\n',a)
s=s[:a]+'''    # Three loops over few arrays each, so that the compiler can vectorize them.
    n = np.float32(0.0)
    for i in range(V.size):
        v = V[i]
        V[i] = v + np.float32(DT) * (np.float32(0.01) * (np.float32(-60.0) - v)
                                     + gad * a[i] * (np.float32(-70.0) - v) + scale * I[i] - G[i] * v + nA * noise[i])
    for i in range(V.size):
        s = np.float32(1.0) if V[i] >= np.float32(-40.0) else np.float32(0.0)
        spk[i] = s
        n += s
        V[i] += s * (np.float32(-70.0) - V[i])
    for i in range(V.size):
        a[i] = a[i] * np.float32(1.0 - DT / 1000.0) + np.float32(0.5) * spk[i]
'''+s[b:]
s=s.replace('@njit(fastmath=True, inline="always")\ndef _lif','@njit(fastmath=True)\ndef _lif')
open(p,'w').write(s)
E
uv run -q --no-project --with numba,numpy python $TMPDIR/b.py; date -u
```

```
100 trials, 4 threads 9.034141540527344
0 [  0.5   0.3   0.3   4.9  37.3 133.1 216.3 225.  204.9]
1 [ 1.6  7.1 11.9  7.8  4.3  1.5  0.8  0.4  0.1]
2 [  0.3   0.5   1.2  12.5  62.1 123.4 138.6 128.6 115.9]
[ 83784 145725 255027 340815 404277 254369 315644 409820 437381 430457
 728539 786475 864306 868296 801045]
Sat Dec 26 05:49:12 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p.py <<'E'
import sys,time,numpy as np;sys.path.insert(0,'entries/scarano-2023')
import alsim as m
from numba import njit
f=np.float32
@njit
def rep(V,a,I,G,z,s,K):
    for _ in range(K): m._lif(V,a,I,G,f(.0015),f(10.),z,f(3.13),s)
@njit
def rnd(K,T):
    x=0.
    for _ in range(K): x+=np.random.randint(0,T)
    return x
n=9600;A=[np.zeros(n,f) for _ in range(6)];A[0][:]=-60
rep(*A,1);t=time.time();rep(*A,20000);print('lif ns/neuron',(time.time()-t)/20000/n*1e9)
rb,ra=np.zeros((2,160)),np.zeros((2,160));r0,tot=np.ones(160),np.zeros(160);k=np.ones((2,160))*.01
@njit
def rr(K):
    for _ in range(K): m._receptors(rb,ra,r0,tot,k,k)
rr(1);t=time.time();rr(20000);print('receptors us/step',(time.time()-t)/20000*1e6)
T=m._table(np.random.default_rng(0))
r=np.random.default_rng(3);h=m.hill(r);p=m.iaa_geosmin(r);k1,k2=m.rates([p],[(1e-3,0)],h);st,tr=m.connections(r)
for al in (False,True):
    for c in (0,1):
        s0=m._rest(al);bins=np.zeros((700,160),f)
        t=time.time();m._run(k1*c,k2,T,1,st,tr,s0,0.,2000.,0.,al,False,bins,np.zeros(1,np.int64),False);t=time.time()-t
        s0=m._rest(al);t=time.time();m._run(k1*c,k2,T,1,st,tr,s0,0.,2000.,0.,al,False,bins,np.zeros(1,np.int64),False);print(al,c,'us/step',(time.time()-t)/1e4*1e6)
E
uv run -q --no-project --with numba,numpy python -c "
import runpy,sys;sys.argv=['p'];exec(open('$TMPDIR/p.py').read())"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import runpy,sys;sys.argv=['p'];exec(open('/tmp/claude-1001/p.py').read())
                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 19, in <module>
  File "/home/runner/.cache/uv/archive-v0/L_Zm2QD2gEu67jfA/lib/python3.13/site-packages/numba/core/dispatcher.py", line 422, in _compile_for_args
    error_rewrite(e, 'typing')
    ~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "/home/runner/.cache/uv/archive-v0/L_Zm2QD2gEu67jfA/lib/python3.13/site-packages/numba/core/dispatcher.py", line 363, in error_rewrite
    raise e.with_traceback(None)
numba.core.errors.TypingError: Failed in nopython mode pipeline (step: nopython frontend)
Failed in nopython mode pipeline (step: nopython frontend)
No implementation of function Function(<built-in function setitem>) found for signature:
 
 >>> setitem(readonly array(float64, 2d, C), UniTuple(int64 x 2), float64)
 
There are 16 candidate implementations:
     - Of which 14 did not match due to:
     Overload of function 'setitem': File: <numerous>: Line N/A.
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/^def rr(K):/def rr(K,rb,ra,r0,tot,k):/; s/rr(1);/rr(1,rb,ra,r0,tot,k);/; s/;rr(20000);/;rr(20000,rb,ra,r0,tot,k);/' $TMPDIR/p.py
uv run -q --no-project --with numba,numpy python $TMPDIR/p.py
```

```
Exit code 1
lif ns/neuron 0.19623090823491413
receptors us/step 0.6231188774108887
Traceback (most recent call last):
  File "/tmp/claude-1001/p.py", line 25, in <module>
    t=time.time();m._run(k1*c,k2,T,1,st,tr,s0,0.,2000.,0.,al,False,bins,np.zeros(1,np.int64),False);t=time.time()-t
                  ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.cache/uv/archive-v0/L_Zm2QD2gEu67jfA/lib/python3.13/site-packages/numba/core/dispatcher.py", line 422, in _compile_for_args
    error_rewrite(e, 'typing')
    ~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "/home/runner/.cache/uv/archive-v0/L_Zm2QD2gEu67jfA/lib/python3.13/site-packages/numba/core/dispatcher.py", line 363, in error_rewrite
    raise e.with_traceback(None)
numba.core.errors.TypingError: Failed in nopython mode pipeline (step: nopython frontend)
Failed in nopython mode pipeline (step: nopython frontend)
No implementation of function Function(<built-in function min>) found for signature:
 
 >>> min(float64, array(float64, 1d, C))
 
There are 10 candidate implementations:
 - Of which 8 did not match due to:
[... 33 more lines not kept]
```

**Agent**

Neuron updates are already fast. The time goes on scanning for spikes, so I'll scan in blocks.

**Agent calls Bash**

```bash
python - <<'E'
p='entries/scarano-2023/alsim.py';s=open(p).read()
s=s.replace("""                for i in range(n_orn):
                    if spk[i] > 0:
                        for j""","""                for q in range(0, n_orn, 60):       # blocks of 60, most of them without a spike
                    if _sum(spk[q:q + 60]) == 0:
                        continue
                    for i in range(q, q + 60):
                        if spk[i] == 0:
                            continue
                        for j""")
s=s.replace("""                    c = np.float32(0.0)
                    for i in range(l0 + g * NLN, l0 + (g + 1) * NLN):
                        c += spk[i]
                    lng[g] = c
""","""                    lng[g] = _sum(spk[l0 + g * NLN:l0 + (g + 1) * NLN])
""")
s=s.replace("@njit(fastmath=False)\ndef _receptors","""@njit(fastmath=True)
def _sum(x):
    s = np.float32(0.0)
    for i in range(x.size):
        s += x[i]
    return s


@njit(fastmath=False)
def _receptors""")
open(p,'w').write(s)
E
sed -i 's/m.rates(\[p\],\[(1e-3,0)\],h)/[q[0] for q in m.rates([p],[(1e-3,0)],h)]/' $TMPDIR/p.py
uv run -q --no-project --with numba,numpy python $TMPDIR/p.py;uv run -q --no-project --with numba,numpy python $TMPDIR/b.py; date -u
```

```
lif ns/neuron 0.1913135250409444
receptors us/step 0.6012797355651855
False 0 us/step 3.9989471435546875
False 1 us/step 3.9487838745117188
True 0 us/step 7.630801200866698
True 1 us/step 8.362960815429688
100 trials, 4 threads 7.310671091079712
0 [  0.5   0.3   0.3   4.9  37.3 133.1 216.3 225.  204.9]
1 [ 1.6  7.1 11.9  7.8  4.3  1.5  0.8  0.4  0.1]
2 [  0.3   0.5   1.2  12.5  62.1 123.4 138.6 128.6 115.9]
[ 83784 145725 255027 340815 404277 254369 315644 409820 437381 430457
 728539 786475 864306 868296 801045]
Sat Dec 26 05:49:55 UTC 2026
```

**Agent calls Bash**

```bash
cat > entries/scarano-2023/bees.py <<'E'
"""Loading and measures for Figshare 22312216 (Scarano et al. 2023): stinging assay, EAG, calcium imaging.

Where each parameter comes from:
- stinging model (odour group fixed; hive and dummy random; pairwise comparisons; Benjamini-Hochberg):
  Methods, Behavioural experiments, Data analysis. Binomial family with logit link: standard for one yes or
  no per trial, as the claims file says.
- normalization and Friedman/Dunn tests of the EAG: Methods, EAG, Data analysis; Figure 2 legend.
- stimulus frames 31 to 60 of the imaging traces: the deposit's README ("stimulus (frames 31-60)"), at the
  paper's 10.1 Hz the 3 s stimulus of the Methods.
"""
import io
import itertools

import fsspec
import numpy as np
import pandas as pd
from scipy import optimize, stats

ARTICLE, VERSION = "22312216", "1"   # figshare:22312216/1, DOI 10.25377/sussex.22312216.v1
API = f"https://api.figshare.com/v2/articles/{ARTICLE}/versions/{VERSION}"
FILES = {  # name: (file id, MD5 as listed by the archive)
    "Bee_Aggression_Behaviour.csv": (39730576, "7ffffe15090c1514ae23d98432aa38ba"),
    "Bee_EAG_Data.csv": (39730579, "581728072e85ef5b6ff6beea3e269ff2"),
    "Bee_AL_Calcium_imaging.csv": (39730582, "8cfdf7deca9759d8c1979bbc802eb04d"),
    "README.txt": (39730600, "d1e29748975503f8bcc210ec0a447cd5"),
}
GROUPS = ["Control", "Geosmin6", "Geosmin3", "IAA", "IAAGeo6", "IAAGeo3"]
PRINTED_PAIRS = [("IAA", "Control"), ("IAAGeo6", "IAA"), ("IAAGeo6", "Control"), ("IAAGeo3", "IAA"),
                 ("IAAGeo3", "Control")]    # the pairs whose p-value the Results print
GEO_LEVELS = ["0", "1e-6", "1e-5", "1e-4", "1e-3"]
# Results, Projection neuron responses, paragraph 2
TONIC, PHASIC, INHIBITED = [19, 28, 36], [25, 29, 35, 49], [42, 48, 60]
PAPER_GLOMERULI = [17, 18, 19, 23, 25, 28, 29, 33, 35, 36, 37, 38, 42, 43, 47, 48, 49, 52, 60]
FRAMES = [f"Frame_{i}" for i in range(1, 92)]


def read(name):
    """One file of the pinned version, read into memory."""
    url = f"https://ndownloader.figshare.com/files/{FILES[name][0]}"
    with fsspec.open(url, block_size=2 ** 20) as f:
        return f.read()


def load_stinging():
    d = pd.read_csv(io.BytesIO(read("Bee_Aggression_Behaviour.csv")))
    d["date"] = pd.to_datetime(d.Day, dayfirst=True)
    d["sting"] = d["b.sting"]
    # days on which all six odour groups were tested
    d["balanced_day"] = d.groupby("date").Group.transform("nunique") == 6
    return d


def load_eag():
    """Bees x 15 stimuli in microvolts, in the file's column order, and an array bees x IAA level x geosmin."""
    d = pd.read_csv(io.BytesIO(read("Bee_EAG_Data.csv"))).set_index("Bee") * 1e6
    return d, d.values.reshape(len(d), 3, 5)


def load_imaging():
    return pd.read_csv(io.BytesIO(read("Bee_AL_Calcium_imaging.csv")))


def bh(p):
    """Benjamini-Hochberg adjusted p-values."""
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
    out = np.empty(len(p))
    out[o] = np.minimum(q, 1)
    return out


def sting_model(d, random=True):
    """Binomial logit model of stinging with a mean per odour group and, if random, normal intercepts for
    hive and dummy. For given standard deviations the coefficients are the joint mode; the deviations
    maximize the Laplace approximation of the likelihood (as lme4's glmer with nAGQ = 0).
    Returns the group logits, their covariance and the two standard deviations."""
    y = d.sting.values.astype(float)
    X = np.column_stack([(d.Group == g).astype(float) for g in GROUPS])
    hives, dummies = sorted(d.Hive.unique()), sorted(d.Dummy.unique())
    Z = np.column_stack([d.Hive == h for h in hives] + [d.Dummy == h for h in dummies]).astype(float)
    p, q = X.shape[1], Z.shape[1]
    P = np.diag(np.r_[np.zeros(p), np.ones(q)])

    def mode(sd):
        W = np.column_stack([X, Z * np.r_[np.full(len(hives), sd[0]), np.full(len(dummies), sd[1])]])
        b = np.zeros(p + q)
        for _ in range(100):
            m = 1 / (1 + np.exp(-W @ b))
            H = W.T @ (W * (m * (1 - m))[:, None]) + P
            step = np.linalg.solve(H, W.T @ (y - m) - P @ b)
            b += step
            if np.abs(step).max() < 1e-10:
                break
        eta = W @ b
        ll = (y * eta - np.logaddexp(0, eta)).sum() - 0.5 * (b[p:] ** 2).sum() - 0.5 * np.linalg.slogdet(H[p:, p:])[1]
        return b, H, ll

    sd = np.zeros(2)
    if random:
        fits = [optimize.minimize(lambda s: -mode(np.abs(s))[2], x0, method="Nelder-Mead")
                for x0 in ([0.5, 0.5], [0.1, 0.1], [1.0, 0.1])]
        sd = np.abs(min(fits, key=lambda r: r.fun).x)
    b, H, _ = mode(sd)
    return b[:p], np.linalg.inv(H)[:p, :p], sd


def sting_pairs(d, random=True):
    """All 15 pairwise comparisons, with Wald z, uncorrected p (normal and t with 47 df, the paper's
    printed df) and the p under the claims file's FDR readings: all 15 pairs, the five printed pairs."""
    b, V, sd = sting_model(d, random)
    rows = []
    for i, j in itertools.combinations(range(6), 2):
        z = (b[j] - b[i]) / np.sqrt(V[i, i] + V[j, j] - 2 * V[i, j])
        rows.append({"group": GROUPS[j], "versus": GROUPS[i], "z": z, "p_raw": 2 * stats.norm.sf(abs(z)),
                     "p_t47": 2 * stats.t.sf(abs(z), 47)})
    t = pd.DataFrame(rows)
    t["p_fdr15"] = bh(t.p_raw)
    printed = [(g, v) in PRINTED_PAIRS for g, v in zip(t.group, t.versus)]
    t["p_fdr5"] = np.nan
    t.loc[printed, "p_fdr5"] = bh(t.p_raw[printed])
    return t.set_index(["group", "versus"]), sd


def dunn(m):
    """Friedman test over the columns of m (bees x stimuli) and Dunn's comparisons of each column with the
    first, with ranks within bee and p multiplied by the number of comparisons."""
    n, k = m.shape
    r = np.apply_along_axis(stats.rankdata, 1, m).mean(0)
    z = (r[1:] - r[0]) / np.sqrt(k * (k + 1) / (6 * n))
    p = np.minimum(1, 2 * stats.norm.sf(np.abs(z)) * (k - 1))
    return stats.friedmanchisquare(*m.T).pvalue, z, p


def rm_bonferroni(m):
    """Repeated-measures ANOVA's comparisons of each column with the first, with the ANOVA's error term, and
    Bonferroni correction (the Methods' first test; Supplementary Fig. 1a to 1c)."""
    n, k = m.shape
    e = m - m.mean(1, keepdims=True) - m.mean(0) + m.mean()
    df = (n - 1) * (k - 1)
    t = (m[:, 1:].mean(0) - m[:, 0].mean()) / np.sqrt(2 * (e ** 2).sum() / df / n)
    return t, np.minimum(1, 2 * stats.t.sf(np.abs(t), df) * (k - 1))


def responses(img, first=31, last=60):
    """Mean dF/F (%) over the frames first to last: one row per bee and glomerulus, one column per odour."""
    v = img[["Bee_id", "Glo_id", "Odour"]].assign(r=img[[f"Frame_{i}" for i in range(first, last + 1)]].mean(axis=1))
    return v.pivot(index=["Bee_id", "Glo_id"], columns="Odour", values="r")


def mean_curves(img):
    """Mean over bees of the response curve, per odour and glomerulus."""
    return img.groupby(["Odour", "Glo_id"])[FRAMES].mean()


def paired(diff, glomeruli=PAPER_GLOMERULI):
    """One-sample t-test of a per-bee difference in each glomerulus."""
    rows = {}
    for g in glomeruli:
        x = diff.xs(g, level="Glo_id").dropna()
        t = stats.ttest_1samp(x, 0)
        rows[g] = {"bees": len(x), "mean_diff": x.mean(), "t": t.statistic, "p_raw": t.pvalue}
    return pd.DataFrame(rows).T


COMPARISONS = [("Geo6", "Geo3"), ("IAA", "IAA-Geo6"), ("IAA", "IAA-Geo3"), ("IAA-Geo6", "IAA-Geo3")]


def imaging_tests(resp, glomeruli=PAPER_GLOMERULI):
    """The four paired comparisons, with BH within a comparison and over all four."""
    out = {}
    for a, b in COMPARISONS:
        t = paired(resp[a] - resp[b], glomeruli)
        t["p_fdr_comparison"] = bh(t.p_raw)
        out[f"{a} - {b}"] = t
    t = pd.concat(out, names=["comparison", "glomerulus"])
    t["p_fdr_all"] = bh(t.p_raw)
    return t
E
cat > $TMPDIR/e.py <<'E'
import sys;sys.path.insert(0,'entries/scarano-2023')
import bees as B,numpy as np,pandas as pd
from scipy import stats
pd.set_option('display.width',220,'display.max_columns',40,'display.max_rows',200)
e,A=B.load_eag();d=(A[:,2,2]-A[:,2,0]);print(pd.DataFrame({'IAA1':A[:,2,0],'Geo5':A[:,2,2],'d':d},index=e.index).sort_values('d').T.round(3).to_string())
for l in range(3): print(l,B.rm_bonferroni(A[:,l]))
im=B.load_imaging();R=B.responses(im);C=B.mean_curves(im)
pre=C[B.FRAMES[:30]];st=C[B.FRAMES[30:60]]
g=B.TONIC+B.PHASIC+B.INHIBITED
print(pd.DataFrame({'mean':st.loc['Geo6'].mean(axis=1),'max':st.loc['Geo6'].max(axis=1),'premax':pre.loc['Geo6'].max(axis=1),'min':st.loc['Geo6'].min(axis=1),'premin':pre.loc['Geo6'].min(axis=1)}).loc[g].round(2).T)
am=st.mean(axis=1).abs().unstack(0);pk=st.abs().max(axis=1).unstack(0)
for nm,x in (('a',am),('b',pk)):
    x=x.loc[B.PAPER_GLOMERULI];bar=x.loc[g,'Geo6'].min();print(nm,bar,(x>=bar).sum().to_dict())
m=R.groupby('Glo_id').mean();print('ratio',m.loc[g,'Geo3'].abs().mean()/m.loc[g,'Geo6'].abs().mean(),(m.loc[g,'Geo3'].abs()<m.loc[g,'Geo6'].abs()).sum(), (m.loc[g,'Geo3'].abs()<m.loc[g,'Geo6'].abs()).to_dict())
for w in ((31,60),(30,60),(31,61),(31,59),(32,61),(30,59)):
    T=B.imaging_tests(B.responses(im,*w));k=[('Geo6 - Geo3',19),('Geo6 - Geo3',36),('Geo6 - Geo3',28),('IAA - IAA-Geo6',49),('IAA - IAA-Geo6',52),('IAA - IAA-Geo6',19),('IAA - IAA-Geo3',43),('IAA-Geo6 - IAA-Geo3',52)]
    print(w,[(round(T.loc[q,'t'],2),round(T.loc[q,'p_raw'],3)) for q in k])
T=B.imaging_tests(R);print('min fdr',T.groupby(level=0)[['p_raw','p_fdr_comparison','p_fdr_all']].min())
P=[]
for mix,geo in (('IAA-Geo6','Geo6'),('IAA-Geo3','Geo3')): P.append(B.paired(R[mix]-R['IAA']-R[geo]))
q=pd.concat(P,keys=['6','3']);q['w']=np.r_[B.bh(P[0].p_raw),B.bh(P[1].p_raw)];q['all']=B.bh(q.p_raw);print(q.round(3))
U=R['IAA-Geo6'].unstack('Glo_id')[B.PAPER_GLOMERULI].T;c=U.corr(min_periods=3).values[np.triu_indices(14,1)];print('median r',np.median(c),c.min(),c.max(),U.mean(axis=1).nlargest(4))
io=B.paired(R['IAA']);print(io[(io.p_raw<.05)])
E
uv run -q --no-project --with pandas,fsspec,aiohttp,requests,scipy python $TMPDIR/e.py; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/e.py", line 5, in <module>
    e,A=B.load_eag();d=(A[:,2,2]-A[:,2,0]);print(pd.DataFrame({'IAA1':A[:,2,0],'Geo5':A[:,2,2],'d':d},index=e.index).sort_values('d').T.round(3).to_string())
        ~~~~~~~~~~^^
  File "entries/scarano-2023/bees.py", line 55, in load_eag
    d = pd.read_csv(io.BytesIO(read("Bee_EAG_Data.csv"))).set_index("Bee") * 1e6
        ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^
  File "/home/runner/.cache/uv/archive-v0/hwym3m6TluNHU_Ws/lib/python3.13/site-packages/pandas/core/frame.py", line 7891, in set_index
    raise KeyError(f"None of {missing} are in the columns")
KeyError: "None of ['Bee'] are in the columns"
Sat Dec 26 05:51:08 UTC 2026
```

**Agent calls Bash**

```bash
sed -i 's|    d = pd.read_csv(io.BytesIO(read("Bee_EAG_Data.csv"))).set_index("Bee") \* 1e6|    d = pd.read_csv(io.BytesIO(read("Bee_EAG_Data.csv"))).rename(columns=lambda c: c.strip())\n    d = d.set_index("Bee") * 1e6      # volts (README) to microvolts|' entries/scarano-2023/bees.py
uv run -q --no-project --with pandas,fsspec,aiohttp,requests,scipy python $TMPDIR/e.py; date -u
```

```
Bee      9     5      16    18    15    24    21    14    20    17    10    19     12    4     13     3      2      22     6      7      25     11    8      23
IAA1  150.0  88.7  112.0  63.1  69.2  95.6  99.1  70.6  40.9  86.6  99.2  47.4  124.0  36.4  73.3  159.0  145.0  135.0  121.0  109.0  157.0  100.0  21.3   99.7
Geo5  140.0  79.0  104.0  55.2  61.8  90.4  93.9  66.2  36.9  83.3  96.6  45.3  122.0  34.4  71.5  158.0  145.0  135.0  121.0  111.0  159.0  102.0  24.4  105.0
d     -10.0  -9.7   -8.0  -7.9  -7.4  -5.2  -5.2  -4.4  -4.0  -3.3  -2.6  -2.1   -2.0  -2.0  -1.8   -1.0    0.0    0.0    0.0    2.0    2.0    2.0   3.1    5.3
0 (array([-0.28846398,  0.72441575,  7.29915036, 15.70713223]), array([1.00000000e+00, 1.00000000e+00, 4.01982312e-10, 3.54776042e-27]))
1 (array([-1.4656242 ,  0.44425922,  5.18293763, 12.11776638]), array([5.84640620e-01, 1.00000000e+00, 5.14491655e-06, 3.67283507e-20]))
2 (array([ 0.06684011, -2.96961063, -0.36284631,  5.88670403]), array([1.00000000e+00, 1.52095901e-02, 1.00000000e+00, 2.53938496e-07]))
Glo_id    19    28    36    25    29    35    49    42    48    60
mean    2.04  1.77  2.55 -0.03  0.20 -0.15  0.74 -1.26 -0.55 -0.75
max     3.48  2.64  3.82  1.44  1.79  2.18  2.16  0.34  0.32  0.01
premax  1.02  0.84  1.21  0.62  0.88  1.33  0.56  0.63  0.77  1.03
min    -0.58  0.38  0.58 -0.90 -0.64 -1.48 -0.32 -1.90 -1.50 -1.43
premin -1.10 -0.77 -0.85 -1.04 -1.02 -0.62 -0.38 -0.56 -0.73 -0.89
a 0.034564275209523855 {'3Hex': 17, 'Geo3': 19, 'Geo6': 19, 'IAA': 15, 'IAA-Geo3': 18, 'IAA-Geo6': 17, 'acetoph': 18, 'non': 18}
b 1.4257533728571428 {'3Hex': 4, 'Geo3': 6, 'Geo6': 14, 'IAA': 12, 'IAA-Geo3': 12, 'IAA-Geo6': 12, 'acetoph': 6, 'non': 6}
ratio 0.4410792482549941 6 {19: True, 28: True, 36: True, 25: False, 29: False, 35: False, 49: True, 42: True, 48: False, 60: True}
(31, 60) [(np.float64(8.81), np.float64(0.013)), (np.float64(2.26), np.float64(0.041)), (np.float64(1.44), np.float64(0.173)), (np.float64(-2.56), np.float64(0.024
[... 62 more lines not kept]
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

**Agent calls Bash**

```bash
ls ~/.claude 2>/dev/null | head; sed -n 182,330p tools/entry.py; sed -n 488,506p tools/entry.py; ls schemas; python - <<'E'
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s)[:9000])
E
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/0a62bb106ef2649cb4238617e59fd3d0/dataviz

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

```
backups
bridge-spawn
cache
child-logs
daemon
debug
dev-mods
file-history
plans
plugins
def check(entry_dir: Path) -> Report:
    report = Report()
    rel = entry_dir.relative_to(ROOT)
    entry = validate(report, entry_dir / "entry.yaml", "entry")
    if entry is None:
        return report
    if entry.get("name") != entry_dir.name:
        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")

    listed = [n["path"] for n in entry.get("notebooks", [])]
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
D=/tmp/claude-1001/bundled-skills/2.1.354/0a62bb106ef2649cb4238617e59fd3d0/dataviz; grep -n -iE "slot|diverging|surface|ink|midpoint" $D/references/palette.md | head -50; which R Rscript; python - <<'E'
import json;s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['findings'])[:5000]);print(json.dumps(s['properties']['inputs']))
print(json.dumps(json.load(open('schemas/entry.schema.json')))[:4500])
E
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
35:  --surface-1:      #191919;
50:dark surface, not a separate palette:
52:| Slot | Hue | Light | Dark |
70:chart forms carry a series cap: **the first three slots validate all-pairs
73:facet: the fourth slot puts yellow and orange on screen
76:both modes, so re-ordering cannot raise the cap. Four light-mode slots (orange,
77:aqua, yellow, magenta) sit below 3:1 contrast on the light surface: the
79:steps sit in the dark band (OKLCH L ~ 0.48-0.70), clear 3:1 on the dark surface,
83:The slot **ordering** is the CVD-safety mechanism, not cosmetic - candidate
93:once, the second takes the next categorical slot's hue (orange), each as its own
105:to recede toward the surface. For an **ordinal** ramp (discrete ordered marks -
106:funnel stages, tiers - validated with `--ordinal`), the step nearest the surface
111:## Diverging pair
113:**blue <-> red** - warm/cool poles that read as opposite. Neutral midpoint is gray
115:rejected - both cool, the midpoint doesn't read as "nothing".)
119:| role | hex | light-surface contrast | dark-surface contrast |
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "monotonicity of\|formal\|monoton" paper/*.txt | cut -c1-1500 | tail -8; grep -n -A8 "### *Monoton\|## Monoton" paper/*.txt | sed 's/\\usepackage{[a-z]*}//g' | cut -c1-2500; grep -n -i "data availab" -A3 paper/*.txt | cut -c1-600; sed -n 50,68p /tmp/claude-1001/bundled-skills/2.1.354/0a62bb106ef2649cb4238617e59fd3d0/dataviz/references/palette.md; sed -n 111,117p /tmp/claude-1001/bundled-skills/2.1.354/0a62bb106ef2649cb4238617e59fd3d0/dataviz/references/palette.md
```

Result: not kept, because it reads the paper's text.

**Agent**

Now I'm writing the three notebooks through a small builder script kept outside the entry.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb; cat > $TMPDIR/nb/build.py <<'E'
import nbformat,re,sys
def build(src,out):
    nb=nbformat.v4.new_notebook(metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
    for i,p in enumerate(re.split(r'(?m)^#%% ',open(src).read())[1:]):
        h,b=p.split('\n',1);h=h.split();b=b.strip('\n')
        c=nbformat.v4.new_markdown_cell(b) if h[0]=='md' else nbformat.v4.new_code_cell(b,metadata={'tags':h[1:]} if h[1:] else {})
        c['id']=f'c{i:02d}';nb.cells.append(c)
    nbformat.write(nb,out)
for a in sys.argv[1:]: build(a,'entries/scarano-2023/'+a.split('/')[-1].replace('.txt','.ipynb'))
E
cat > $TMPDIR/nb/data_scarano_2023.txt <<'E'
#%% md
@@HEADER@@
#%% code
import hashlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import bees

pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "text.color": "#191919",
                     "axes.labelcolor": "#666666", "xtick.color": "#666666", "ytick.color": "#666666"})
BLUE, RED, GREY = "#257de0", "#ec4647", "#efefef"

for name, (file_id, md5) in bees.FILES.items():
    print(f"{name}: id {file_id}, MD5 {hashlib.md5(bees.read(name)).hexdigest()}, as listed by the archive:",
          hashlib.md5(bees.read(name)).hexdigest() == md5)
sting = bees.load_stinging()
eag_table, eag = bees.load_eag()
img = bees.load_imaging()
#%% md
## Data check
#%% code sanity
print("STINGING:", len(sting), "dyads,", sting.date.nunique(), "days,", sting.date.min().date(), "to", sting.date.max().date())
print("missing values:", int(sting.isna().sum().sum()))
print("b.sting is 1 exactly when either bee stings:", bool(((sting["Sting.Bee1"] | sting["Sting.Bee2"]) == sting["b.sting"]).all()),
      "; number.sting is their sum:", bool(((sting["Sting.Bee1"] + sting["Sting.Bee2"]) == sting["number.sting"]).all()))
print("hives:", sting.Hive.value_counts().to_dict(), "; dummies:", sting.Dummy.value_counts().to_dict())
print(sting.groupby("Group").size().reindex(bees.GROUPS).to_string())
print("\nEAG:", eag_table.shape[0], "bees x", eag_table.shape[1], "stimuli; missing:", int(eag_table.isna().sum().sum()))
print("columns:", list(eag_table.columns))
print(f"range {eag_table.values.min():.2f} to {eag_table.values.max():.1f} microvolts after converting from the README's volts")
print("bees with a negative MO amplitude:", eag_table.index[eag_table.iloc[:, 0] < 0].tolist(),
      "; below -1 microvolt:", eag_table.index[eag_table.iloc[:, 0] < -1].tolist())
print("\nIMAGING:", len(img), "traces of", len(bees.FRAMES), "frames;", img.Bee_id.nunique(), "bees;", img.Glo_id.nunique(), "glomeruli")
print("odours:", img.Odour.value_counts().to_dict())
print("missing:", int(img.isna().sum().sum()), "; bee, glomerulus and odour repeated:", int(img.duplicated(["Bee_id", "Glo_id", "Odour"]).sum()),
      "; identical traces:", int(img.duplicated(bees.FRAMES).sum()))
v = img[bees.FRAMES].values
print(f"values {v.min():.1f} to {v.max():.1f} (%)")
#%% code sanity
# Which frames are the baseline and the stimulus: a trace's own baseline has mean zero.
for a, b in ((1, 29), (1, 30), (1, 31)):
    print(f"largest |mean| of any trace over frames {a}-{b}: {np.abs(v[:, a - 1:b].mean(1)).max():.2g} %")
iaa = img[(img.Odour == "IAA") & img.Glo_id.isin([28, 36])][bees.FRAMES].mean()
print("\nmean response of glomeruli 28 and 36 to IAA (%), frames 27 to 40 and 58 to 68:")
print(iaa.iloc[26:40].round(1).to_dict())
print(iaa.iloc[57:68].round(1).to_dict())
print("\nmean 3 s response by the file's own class:", img.assign(r=v[:, 30:60].mean(1)).groupby("Response").r.agg(["mean", "size"]).round(2).to_dict("index"))
#%% md
The baseline is exactly frames 1 to 30, the README's prestimulus interval, and the strong IAA responses rise
just after frame 30 and fall after frame 60. At 10.1 Hz these are the 3 s periods of the Methods (the
README's text calls them 1 s). The EAG values fit the microvolt axis of Supplementary Fig. 1a once read as
volts. No recording is deposited twice. The file's odour labels cannot be checked against another source; the
large responses to the three IAA stimuli are consistent with them.
#%% code finding-extra-dyads
s = bees.load_stinging()
print(s.groupby("balanced_day").Group.value_counts().unstack(0).reindex(bees.GROUPS).rename(
    columns={True: "days with all six groups", False: "other days"}).to_string())
print("\nThe other days:")
print(s[~s.balanced_day].groupby(["date", "Hive", "Group"]).size().unstack(fill_value=0).to_string())
print("Paper: 48 dyads per group (Figure 1b legend), equally distributed between the 6 odour conditions (Methods).")
#%% md
On 34 days all six groups were tested equally often, which gives exactly the paper's 48 dyads per group. On
the last four days, 14 to 19 August 2020, only MO, IAA and IAA + Geo 10^-6 were tested, 36 dyads in all. The
paper does not mention them and the file does not mark them. The analysis below uses the 288 dyads of the
balanced days, because the paper states 48 per group and an equal distribution. This is an assumption, and
every test is also shown on all 324.
#%% code finding-glomerulus-43
m = bees.load_imaging()
n = m.groupby("Glo_id").Bee_id.nunique()
print("bees per glomerulus:", n.to_dict())
print("glomeruli not among the paper's 19:", sorted(set(n.index) - set(bees.PAPER_GLOMERULI)))
for g in (43, 27):
    print(f"glomerulus {g}: bees", sorted(m[m.Glo_id == g].Bee_id.unique().tolist()))
print("Paper: t(6) for glomerulus 43, so 7 bees; the file has", n[43])
#%% code finding-missing-trace
m = bees.load_imaging()
c = m.groupby(["Bee_id", "Glo_id"]).Odour.agg(lambda o: sorted(set(m.Odour.unique()) - set(o)))
print("rows:", len(m), "(README: 1720); odours missing for a bee and glomerulus:", c[c.str.len() > 0].to_dict())
#%% code finding-readme
text = bees.read("README.txt").decode("utf-8", "replace")
for line in text.splitlines():
    if any(k in line for k in ("325 bee dyads", "cases/rows: 324", "Curves cover", "D) Response", "IAA-Glo")):
        print(line.strip())
m = bees.load_imaging()
print("Response values in the file:", sorted(m.Response.unique().tolist()), "; mixture labels:", [o for o in m.Odour.unique() if "-" in o])
print("rows in the stinging file:", len(bees.load_stinging()))
#%% code finding-eag-rounding
raw = pd.read_csv(__import__("io").BytesIO(bees.read("Bee_EAG_Data.csv")), dtype=str).rename(columns=str.strip).set_index("Bee")
print("values as written:", raw["IAA1"].head(3).tolist())
tie = raw[raw["IAA1"].astype(float) == raw["IAA1-Geo5"].astype(float)][["IAA1", "IAA1-Geo5"]]
print("bees whose responses to IAA 10^-1 with and without Geo 10^-5 are equal as written:")
print(tie.to_string())
#%% md
## Stinging assay

The model is the claims file's: binomial with logit link, odour group fixed, random intercepts for hive and
dummy. `p_raw` is the uncorrected Wald p (as `glht` gives), `p_t47` the same statistic on the paper's printed
47 degrees of freedom, `p_fdr15` and `p_fdr5` the Benjamini-Hochberg readings over all 15 pairs and over the
five pairs whose p-value the Results print.
#%% code
SAMPLES = {"balanced days, 288 dyads": sting[sting.balanced_day], "all 324 dyads": sting}
FREQ, PAIRS = {}, {}
for name, d in SAMPLES.items():
    FREQ[name] = d.groupby("Group").sting.agg(["sum", "size", "mean"]).reindex(bees.GROUPS)
    PAIRS[name], sd = bees.sting_pairs(d)
    fixed, _ = bees.sting_pairs(d, random=False)
    PAIRS[name]["p_raw_no_random"] = fixed.p_raw
    print(f"== {name}; sd of the random intercepts, hive {sd[0]:.2f}, dummy {sd[1]:.2f}")
    print(FREQ[name].assign(percent=lambda t: 100 * t["mean"]).round(3).to_string())
    print(PAIRS[name].round(4).to_string(), "\n")
main = "balanced days, 288 dyads"
print("stinging frequency by hive, balanced days:")
print(SAMPLES[main].pivot_table(index="Hive", columns="Group", values="sting").reindex(columns=bees.GROUPS).round(2).to_string())
print(SAMPLES[main].groupby("Hive").size().to_dict())
fig, ax = plt.subplots(figsize=(6, 3))
f = FREQ[main]
ax.bar(range(6), 100 * f["mean"], width=0.6, color=BLUE)
for i, (k, n) in enumerate(zip(f["sum"], f["size"])):
    ax.text(i, 100 * k / n + 1, f"{k}/{n}", ha="center")
ax.set_xticks(range(6), ["MO", "Geo 10⁻⁶", "Geo 10⁻³", "IAA", "IAA +\nGeo 10⁻⁶", "IAA +\nGeo 10⁻³"])
ax.set_ylabel("Trials with stinging (%)")
ax.set_ylim(0, 60)
ax.set_title("Stinging by odour group (compare Figure 1b)", loc="left", fontsize=10)
plt.show()

def show_pair(a, b):
    for name in SAMPLES:
        r, f = PAIRS[name].loc[(a, b)], 100 * FREQ[name]["mean"]
        print(f"{name}: {a} {f[a]:.1f}% against {b} {f[b]:.1f}%, difference {f[a] - f[b]:+.1f} points; z = {r.z:.2f}, "
              f"p uncorrected {r.p_raw:.2g} (t47 {r.p_t47:.2g}; no random factors {r.p_raw_no_random:.2g}), "
              f"FDR 15 pairs {r.p_fdr15:.2g}, FDR 5 pairs {r.p_fdr5:.2g}")
#%% md
### fig1b-iaa-increases-stinging

> Isoamyl acetate (10^-1) raises the share of trials with stinging from 15% with mineral oil to 50%.
#%% code claim:fig1b-iaa-increases-stinging
show_pair("IAA", "Control")
print("Paper: 15% (tolerance 1.5) and 50% (tolerance 5), t(47) = 3.3, p = 0.002")
#%% md
@@fig1b-iaa-increases-stinging@@
#%% md
### fig1b-geosmin-alone-no-effect

> Geosmin alone, at 10^-6 or 10^-3, does not change the frequency of stinging compared with mineral oil.
#%% code claim:fig1b-geosmin-alone-no-effect
show_pair("Geosmin6", "Control")
show_pair("Geosmin3", "Control")
#%% md
@@fig1b-geosmin-alone-no-effect@@
#%% md
### fig1b-low-geosmin-suppresses-iaa-stinging

> Adding geosmin at 10^-6 to isoamyl acetate lowers the frequency of stinging to 25%, significantly below
> isoamyl acetate alone.
#%% code claim:fig1b-low-geosmin-suppresses-iaa-stinging
show_pair("IAAGeo6", "IAA")
print("Paper: 25% (tolerance 2.5), t(47) = 2.4, p = 0.02")
#%% md
@@fig1b-low-geosmin-suppresses-iaa-stinging@@
#%% md
### fig1b-low-geosmin-mixture-like-control

> Stinging with isoamyl acetate plus geosmin at 10^-6 does not differ significantly from the mineral oil control.
#%% code claim:fig1b-low-geosmin-mixture-like-control
show_pair("IAAGeo6", "Control")
print("Paper: t(47) = 1.1, p = 0.27")
#%% md
@@fig1b-low-geosmin-mixture-like-control@@
#%% md
### fig1b-high-geosmin-no-suppression

> With geosmin at 10^-3 in the mixture the suppression is gone. Stinging occurs in 40% of trials, not
> significantly different from isoamyl acetate alone.
#%% code claim:fig1b-high-geosmin-no-suppression
show_pair("IAAGeo3", "IAA")
print("Paper: 40% (tolerance 4), t(47) = 0.6, p = 0.57")
#%% md
@@fig1b-high-geosmin-no-suppression@@
#%% md
### fig1b-high-geosmin-above-control

> Stinging with isoamyl acetate plus geosmin at 10^-3 is significantly more frequent than with mineral oil.
#%% code claim:fig1b-high-geosmin-above-control
show_pair("IAAGeo3", "Control")
print("Paper: t(47) = 2.9, p = 0.006")
#%% md
@@fig1b-high-geosmin-above-control@@
#%% md
## Electroantennography

`eag` is bees x IAA level (0, 10^-3, 10^-1) x geosmin (0, 10^-6, 10^-5, 10^-4, 10^-3), in microvolts. Each test
is a Friedman test over five stimuli, then Dunn's comparisons with the stimulus without geosmin, p times four.
#%% code
def eag_norm(level):
    a = eag[:, level]
    return (a + 1) / (a[:, :1] + 1) if level == 0 else a / a[:, :1]

def eag_report(m, title, means=None):
    fried, z, p = bees.dunn(m)
    mean = (m if means is None else means).mean(0)
    print(f"{title}: Friedman p = {fried:.2g}")
    print(pd.DataFrame({"mean": mean, "Dunn z": np.r_[np.nan, z], "Dunn p": np.r_[np.nan, p]}, index=bees.GEO_LEVELS).T.to_string(float_format="%.3g"))
    return p, mean

def anova_report(level):
    t, p = bees.rm_bonferroni(eag[:, level])
    print("variant, repeated-measures ANOVA with Bonferroni on amplitudes: t", t.round(2), "p", [f"{x:.2g}" for x in p])

fig, axes = plt.subplots(1, 3, figsize=(10, 3))
for lv, (ax, name) in enumerate(zip(axes, ("no IAA (1 µV added)", "IAA 10⁻³", "IAA 10⁻¹"))):
    m = eag_norm(lv)
    ax.bar(range(5), m.mean(0), yerr=m.std(0, ddof=1) / np.sqrt(len(m)), width=0.6, color=BLUE, ecolor="#666666")
    ax.set_xticks(range(5), ["0", "10⁻⁶", "10⁻⁵", "10⁻⁴", "10⁻³"])
    ax.set_xlabel("Geosmin")
    ax.set_title(name, loc="left", fontsize=10)
axes[0].set_ylabel("Normalized EAG (mean ± SEM)")
plt.tight_layout()
plt.show()
#%% md
### fig2b-geosmin-dose-response

> The antenna's response to geosmin grows with concentration and is significantly above the mineral oil control
> at 10^-4 and 10^-3.
#%% code claim:fig2b-geosmin-dose-response
pa, mean_a = eag_report(eag_norm(0), "(a) (x + 1) / (MO + 1), all 24 bees")
print("normalized values of the bee with MO below -1:", eag_norm(0)[eag[:, 0, 0] < -1].round(2).tolist())
keep = eag[:, 0, 0] > -1
pb, mean_b = eag_report(eag[:, 0], "\n(b) ranks of the amplitudes, 24 bees; means without that bee", eag_norm(0)[keep])
print("amplitudes, mean (microvolts):", eag[:, 0].mean(0).round(2))
print("bees with a larger amplitude than to MO, per geosmin level:", (eag[:, 0, 1:] > eag[:, 0, :1]).sum(0), "of 24")
anova_report(0)
#%% md
@@fig2b-geosmin-dose-response@@
#%% md
### fig2b-low-geosmin-not-detected

> The antenna's responses to geosmin at 10^-6 and 10^-5 do not differ significantly from the mineral oil control.
#%% code claim:fig2b-low-geosmin-not-detected
for name, p, mean in (("(a)", pa, mean_a), ("(b)", pb, mean_b)):
    print(f"{name} Geo 10^-6: mean {mean[1]:.2f}, p = {p[0]:.3g}; Geo 10^-5: mean {mean[2]:.2f}, p = {p[1]:.3g} (MO = 1)")
anova_report(0)
q = [stats.ttest_rel(eag[:, 0, k], eag[:, 0, 0]).pvalue * 4 for k in (1, 2)]
print(f"paired t tests with Bonferroni over four: Geo 10^-6 p = {min(1, q[0]):.2g}, Geo 10^-5 p = {min(1, q[1]):.2g}")
#%% md
@@fig2b-low-geosmin-not-detected@@
#%% md
### fig2c-iaa3-mixtures-increase

> With isoamyl acetate at 10^-3, adding geosmin at 10^-4 or 10^-3 increases the antenna's response above isoamyl
> acetate alone.
#%% code claim:fig2c-iaa3-mixtures-increase
p3, mean3 = eag_report(eag_norm(1), "IAA 10^-3")
print("bees above IAA alone:", (eag[:, 1, 1:] > eag[:, 1, :1]).sum(0), "of 24")
anova_report(1)
#%% md
@@fig2c-iaa3-mixtures-increase@@
#%% md
### fig2c-iaa3-geo6-not-significant

> With isoamyl acetate at 10^-3, the response seems reduced by geosmin at 10^-6, but not significantly.
#%% code claim:fig2c-iaa3-geo6-not-significant
print(f"IAA 10^-3 + Geo 10^-6: mean normalized response {mean3[1]:.3f} (IAA alone 1), Dunn p = {p3[0]:.3g}; "
      f"{(eag[:, 1, 1] < eag[:, 1, 0]).sum()} of 24 bees lower")
#%% md
@@fig2c-iaa3-geo6-not-significant@@
#%% md
### fig2d-geo5-reduces-iaa-response

> With isoamyl acetate at 10^-1, adding geosmin at 10^-5 significantly reduces the antenna's response.
#%% code claim:fig2d-geo5-reduces-iaa-response
p1, mean1 = eag_report(eag_norm(2), "IAA 10^-1")
anova_report(2)
#%% md
@@fig2d-geo5-reduces-iaa-response@@
#%% md
### figs1c-most-bees-reduced

> In 18 of 24 bees (75%) the response to isoamyl acetate at 10^-1 is smaller when geosmin at 10^-5 is present.
#%% code claim:figs1c-most-bees-reduced
d = pd.Series(eag[:, 2, 2] - eag[:, 2, 0], index=eag_table.index)
d = d.where(d.abs() > 1e-6, 0)
print("difference per bee (microvolts), sorted:")
print(d.sort_values().round(1).to_dict())
print(f"smaller with Geo 10^-5: {(d < 0).sum()}; equal as written: {(d == 0).sum()}; larger: {(d > 0).sum()}")
print(f"with the ties unresolved the count lies between {(d < 0).sum()} and {(d <= 0).sum()}; paper 18, tolerance 1.8")
print(f"sign test without the ties: p = {stats.binomtest(int((d < 0).sum()), int((d != 0).sum())).pvalue:.3g}")
print("for comparison, bees with a smaller response to IAA + Geo 10^-6, 10^-5, 10^-4, 10^-3:", (eag[:, 2, 1:] < eag[:, 2, :1]).sum(0))
#%% md
@@figs1c-most-bees-reduced@@
#%% md
### fig2d-geo6-geo4-not-significant

> With isoamyl acetate at 10^-1, geosmin at the behaviourally effective 10^-6 has no significant effect on the
> antenna's response, and no increase is seen until geosmin reaches 10^-3.
#%% code claim:fig2d-geo6-geo4-not-significant
for k, g in enumerate(bees.GEO_LEVELS[1:]):
    print(f"IAA 10^-1 + Geo {g}: mean {mean1[k + 1]:.3f}, Dunn p = {p1[k]:.2g}")
#%% md
@@fig2d-geo6-geo4-not-significant@@
#%% md
### figs1f-mixture-below-sum

> At isoamyl acetate 10^-1, the antenna's responses to the mixtures are lower than the sum of its responses to
> the two compounds alone.
#%% code claim:figs1f-mixture-below-sum
iaa_alone, geo, mo = eag[:, 2, :1], eag[:, 0, 1:], eag[:, 0, :1]
mix = eag[:, 2, 1:] / iaa_alone
exp_a, exp_b = (iaa_alone + geo) / iaa_alone, (iaa_alone + geo - mo) / iaa_alone
print(pd.DataFrame({"mixture": mix.mean(0), "(a) expected": exp_a.mean(0), "(b) expected": exp_b.mean(0),
                    "bees below (a)": (mix < exp_a).sum(0), "bees below (b)": (mix < exp_b).sum(0),
                    "Wilcoxon p (a)": [stats.wilcoxon(mix[:, k], exp_a[:, k]).pvalue for k in range(4)],
                    "Wilcoxon p (b)": [stats.wilcoxon(mix[:, k], exp_b[:, k]).pvalue for k in range(4)]},
                   index=bees.GEO_LEVELS[1:]).to_string(float_format="%.3g"))
#%% md
@@figs1f-mixture-below-sum@@
#%% md
## Calcium imaging

The response is the mean dF/F over frames 31 to 60, the README's stimulus frames. The Methods say only "averaged
over the 3 s stimulus period", and which frames the authors took is not stated. Shifting the window by one
frame matters for glomerulus 19, so the printed t values are shown for neighbouring windows. FDR readings: (a)
uncorrected, (b) within one comparison over the paper's 19 glomeruli, (c) over all four comparisons.
#%% code
resp = bees.responses(img)
tests = bees.imaging_tests(resp)
glo_mean = resp.groupby("Glo_id").mean()
ORDER = ["Geo6", "Geo3", "non", "acetoph", "3Hex", "IAA", "IAA-Geo6", "IAA-Geo3"]
print("mean response over bees (%), and bees per glomerulus:")
print(glo_mean[ORDER].assign(bees=resp.groupby("Glo_id").size()).round(2).to_string())
printed = {("Geo6 - Geo3", 19): (12.1, .013), ("Geo6 - Geo3", 36): (2.2, .047), ("Geo6 - Geo3", 28): (1.5, .17),
           ("IAA - IAA-Geo6", 49): (2.6, .043), ("IAA - IAA-Geo6", 52): (3.3, .02), ("IAA - IAA-Geo6", 19): (2.5, .14),
           ("IAA - IAA-Geo3", 43): (3.3, .02), ("IAA-Geo6 - IAA-Geo3", 52): (3.2, .028)}
rows = {}
for w in ((31, 60), (30, 60), (31, 61), (30, 59), (32, 61)):
    t = bees.imaging_tests(bees.responses(img, *w))
    rows[f"frames {w[0]}-{w[1]}"] = {k: f"{abs(t.loc[k, 't']):.2f} (p {t.loc[k, 'p_raw']:.3f})" for k in printed}
WINDOWS = pd.DataFrame(rows)
WINDOWS.insert(0, "paper", [f"{a} (p {b})" for a, b in printed.values()])
print("\n|t| and uncorrected p by averaging window:")
print(WINDOWS.to_string())
print("\nsmallest p per comparison:")
print(tests.groupby(level=0)[["p_raw", "p_fdr_comparison", "p_fdr_all"]].min().round(3).to_string())
within = lambda x, target, tol: bool(abs(abs(x) - target) <= tol)
COLS = ["bees", "mean_diff", "t", "p_raw", "p_fdr_comparison", "p_fdr_all"]
#%% code
curves = bees.mean_curves(img)
from matplotlib.colors import LinearSegmentedColormap
cmap = LinearSegmentedColormap.from_list("div", [BLUE, GREY, RED])
fig, axes = plt.subplots(1, 8, figsize=(13, 4), sharey=True)
for ax, o in zip(axes, ORDER):
    lim = 13 if o.startswith("IAA") else 4
    h = ax.imshow(curves.loc[o].loc[bees.PAPER_GLOMERULI], aspect="auto", cmap=cmap, vmin=-lim, vmax=lim,
                  extent=(-3, 6, 19, 0), interpolation="none")
    for x in (0, 3):
        ax.axvline(x, color="#191919", lw=0.7, ls="--")
    ax.set_title(o, fontsize=9)
    ax.set_yticks(np.arange(19) + 0.5, bees.PAPER_GLOMERULI, fontsize=7)
    fig.colorbar(h, ax=ax, orientation="horizontal", pad=0.12)
axes[0].set_ylabel("Glomerulus")
fig.suptitle("Mean dF/F (%) over bees; time from odour onset (s) (compare Figure 3a, 3b)", fontsize=10, x=0.4)
plt.show()
out = {o: int((curves.loc[o].loc[bees.PAPER_GLOMERULI].abs() > (13 if o.startswith("IAA") else 4)).values.sum()) for o in ORDER}
print("values beyond the colour range, of", 19 * 91, "per panel:", out)
#%% md
### fig3a-geosmin-low-response-map

> Geosmin at 10^-6 evokes responses in various imaged glomeruli, with tonic excitation in 19, 28 and 36, phasic
> excitation in 25, 29, 35 and 49, and inhibition in at least 42, 48 and 60.
#%% code claim:fig3a-geosmin-low-response-map
c = curves.loc["Geo6"]
pre, stim = c[bees.FRAMES[:30]], c[bees.FRAMES[30:60]]
t = pd.DataFrame({"mean": stim.mean(axis=1), "peak": stim.max(axis=1), "largest before": pre.max(axis=1),
                  "first s": stim.iloc[:, :10].mean(axis=1), "last s": stim.iloc[:, 20:].mean(axis=1)})
t["bees with listed sign"] = [f"{int((np.sign(resp.loc[(slice(None), g), 'Geo6']) == (-1 if g in bees.INHIBITED else 1)).sum())}/{int(resp.loc[(slice(None), g), 'Geo6'].size)}" for g in t.index]
ten = bees.TONIC + bees.PHASIC + bees.INHIBITED
kind = {**{g: "tonic" for g in bees.TONIC}, **{g: "phasic" for g in bees.PHASIC}, **{g: "inhibited" for g in bees.INHIBITED}}
t.insert(0, "paper", [kind.get(g, "") for g in t.index])
t["(a)"] = [(t["mean"][g] < 0) if g in bees.INHIBITED else (t["mean"][g] > 0) for g in t.index]
t["(b)"] = [(t["mean"][g] < 0) if g in bees.INHIBITED else (t["peak"][g] > t["largest before"][g]) for g in t.index]
print(t.loc[ten].round(2).to_string())
print(f"\nlisted sign: reading (a) {t.loc[ten, '(a)'].sum()} of 10, reading (b) {t.loc[ten, '(b)'].sum()} of 10")
rest = [g for g in bees.PAPER_GLOMERULI if g not in ten]
print("reference, the nine glomeruli not listed: mean above zero in", int(t.loc[rest, "(a)"].sum()), "; peak above the largest value before in", int(t.loc[rest, "(b)"].sum()))
#%% md
@@fig3a-geosmin-low-response-map@@
#%% md
### fig3a-geosmin-broader-than-floral

> Geosmin at 10^-6 activates more of the imaged glomeruli than the floral odours 1-nonanol, acetophenone and
> 3-hexanol do, which evoke comparable responses in at most 4 glomeruli.
#%% code claim:fig3a-geosmin-broader-than-floral
sel = curves[bees.FRAMES[30:60]]
size = {"(a) |mean over 3 s|": sel.mean(axis=1).abs().unstack(0), "(b) largest |value|": sel.abs().max(axis=1).unstack(0)}
pure = ["Geo6", "non", "acetoph", "3Hex"]
for name, x in size.items():
    x = x.loc[bees.PAPER_GLOMERULI, pure]
    bar = x.loc[ten, "Geo6"].min()
    print(f"{name}: bar {bar:.3f} % (glomerulus {x.loc[ten, 'Geo6'].idxmin()}); responding", (x >= bar).sum().to_dict())
    print("   glomeruli of the floral odours:", {o: x.index[x[o] >= bar].tolist() for o in pure[1:]} if "(b)" in name else "nearly all")
    ks = np.sort(x.loc[ten, "Geo6"].values)[1:5]
    print("   with a higher bar (2nd to 5th smallest of the ten):", {f"{k:.2f}": (x >= k).sum().to_dict() for k in ks})
#%% md
@@fig3a-geosmin-broader-than-floral@@
#%% md
### fig3a-geosmin-high-response-vanishes

> The glomerular responses to geosmin almost completely disappear at the 1000-fold higher concentration of 10^-3.
#%% code claim:fig3a-geosmin-high-response-vanishes
g6, g3 = glo_mean.loc[ten, "Geo6"].abs(), glo_mean.loc[ten, "Geo3"].abs()
print(pd.DataFrame({"|Geo 10^-6|": g6, "|Geo 10^-3|": g3, "smaller at 10^-3": g3 < g6}).round(2).T.to_string())
print(f"mean |response| {g6.mean():.2f} and {g3.mean():.2f} %, ratio {g3.mean() / g6.mean():.3f}; smaller at 10^-3 in {(g3 < g6).sum()} of 10")
w = bees.responses(img, 30, 60).groupby("Glo_id").mean().loc[ten]
print(f"variant, frames 30-60: ratio {w.Geo3.abs().mean() / w.Geo6.abs().mean():.3f}, smaller in {(w.Geo3.abs() < w.Geo6.abs()).sum()} of 10")
k6, k3 = (curves.loc[o].loc[ten, bees.FRAMES[30:60]].abs().max(axis=1) for o in ("Geo6", "Geo3"))
print(f"variant, largest |value| of the mean curve: ratio {k3.mean() / k6.mean():.3f}, smaller in {(k3 < k6).sum()} of 10")
#%% md
@@fig3a-geosmin-high-response-vanishes@@
#%% md
### fig3a-glomeruli-19-36-geosmin-concentration

> Glomeruli 19 and 36 respond significantly more to geosmin at 10^-6 than at 10^-3.
#%% code claim:fig3a-glomeruli-19-36-geosmin-concentration
r = tests.loc["Geo6 - Geo3"]
print(r.loc[[19, 36], COLS].round(4).to_string())
print("|t| within tolerance: glomerulus 19", within(r.t[19], 12.1, 1.21), "; glomerulus 36", within(r.t[36], 2.2, 0.22))
print("difference per bee, glomerulus 19:", (resp.Geo6 - resp.Geo3).xs(19, level="Glo_id").round(2).to_dict())
print(WINDOWS.loc[[("Geo6 - Geo3", 19), ("Geo6 - Geo3", 36)]].to_string())
print(f"two-sided p of the printed t(2) = 12.1: {2 * stats.t.sf(12.1, 2):.4f}, printed p 0.013")
#%% md
@@fig3a-glomeruli-19-36-geosmin-concentration@@
#%% md
### fig3a-glomerulus-28-not-significant

> Glomerulus 28 also seems to respond more to geosmin at 10^-6 than at 10^-3, but the difference is not
> significant because responses vary across bees.
#%% code claim:fig3a-glomerulus-28-not-significant
print(r.loc[[28], COLS].round(3).to_string())
x = (resp.Geo6 - resp.Geo3).xs(28, level="Glo_id")
print(f"means {glo_mean.Geo6[28]:.2f} and {glo_mean.Geo3[28]:.2f} %; differences over bees {x.min():.1f} to {x.max():.1f}, sd {x.std():.1f}")
#%% md
@@fig3a-glomerulus-28-not-significant@@
#%% md
### fig3b-iaa-glomeruli-also-geosmin

> All imaged glomeruli that respond to isoamyl acetate also respond to geosmin at 10^-6.
#%% code claim:fig3b-iaa-glomeruli-also-geosmin
i = bees.paired(resp.IAA)
top = glo_mean.IAA.loc[bees.PAPER_GLOMERULI].nlargest(4)
print("largest mean responses to IAA:", top.round(2).to_dict())
b_set = i.index[(i.p_raw < 0.05) & (i.mean_diff > 0)].tolist()
print("(a) two largest:", top.index[:2].tolist(), "; (b) above zero with p < 0.05:", b_set)
print("below zero with p < 0.05:", {g: f"{i.mean_diff[g]:.2f} (p {i.p_raw[g]:.3f})" for g in i.index[(i.p_raw < 0.05) & (i.mean_diff < 0)]})
for g in sorted(set(top.index[:2]) | set(b_set)):
    print(f"glomerulus {g}: listed for Geo 10^-6: {g in ten}; mean response to Geo 10^-6 {glo_mean.Geo6[g]:.2f} %, above zero in {(resp.Geo6.xs(g, level='Glo_id') > 0).sum()} of {len(resp.Geo6.xs(g, level='Glo_id'))} bees")
#%% md
@@fig3b-iaa-glomeruli-also-geosmin@@
#%% md
### fig3b-geo6-changes-iaa-response

> Adding geosmin at 10^-6 to isoamyl acetate changes the response significantly in glomeruli 49 and 52.
#%% code claim:fig3b-geo6-changes-iaa-response
r = tests.loc["IAA - IAA-Geo6"]
print(r.loc[[49, 52], COLS].round(4).to_string())
print("|t| within tolerance: glomerulus 49", within(r.t[49], 2.6, 0.26), "; glomerulus 52", within(r.t[52], 3.3, 0.33))
#%% md
@@fig3b-geo6-changes-iaa-response@@
#%% md
### fig3b-glomerulus-19-not-significant

> Glomerulus 19 also seems to differ between isoamyl acetate and its mixture with geosmin at 10^-6, but not
> significantly, as it was identified in only three bees.
#%% code claim:fig3b-glomerulus-19-not-significant
print(r.loc[[19], COLS].round(3).to_string())
print("rank of |mean difference| among the 19 glomeruli:", int(r.mean_diff.abs().rank(ascending=False)[19]))
#%% md
@@fig3b-glomerulus-19-not-significant@@
#%% md
### fig3b-geo3-changes-iaa-response

> With geosmin at 10^-3 the differences in glomeruli 49 and 52 disappear, and the mixture differs significantly
> from pure isoamyl acetate in glomerulus 43.
#%% code claim:fig3b-geo3-changes-iaa-response
r = tests.loc["IAA - IAA-Geo3"]
print(r.loc[[43, 49, 52], COLS].round(4).to_string())
print("|t| within tolerance: glomerulus 43", within(r.t[43], 3.3, 0.33))
print(WINDOWS.loc[[("IAA - IAA-Geo3", 43)]].to_string())
print("paper: t(6), so 7 bees; the file has", int(r.bees[43]))
#%% md
@@fig3b-geo3-changes-iaa-response@@
#%% md
### fig3b-glomerulus-52-between-mixtures

> The responses to the two mixtures, isoamyl acetate with geosmin at 10^-6 and at 10^-3, differ significantly in
> glomerulus 52.
#%% code claim:fig3b-glomerulus-52-between-mixtures
r = tests.loc["IAA-Geo6 - IAA-Geo3"]
print(r.loc[[52], COLS].round(4).to_string())
print("|t| within tolerance:", within(r.t[52], 3.2, 0.32))
#%% md
@@fig3b-glomerulus-52-between-mixtures@@
#%% md
### fig3b-mixture-is-sum

> No significant interaction between geosmin and isoamyl acetate is detected in the imaged glomeruli; the
> responses to the mixtures appear to be the sum of the responses to the single compounds.
#%% code claim:fig3b-mixture-is-sum
parts = {}
for mixture, g in (("IAA-Geo6", "Geo6"), ("IAA-Geo3", "Geo3")):
    x = bees.paired(resp[mixture] - resp.IAA - resp[g])
    x["p_fdr_mixture"] = bees.bh(x.p_raw)
    parts[mixture] = x
s = pd.concat(parts)
s["p_fdr_both"] = bees.bh(s.p_raw)
print(s.round(3).to_string())
print("\nsmallest p: uncorrected", round(s.p_raw.min(), 3), "; FDR within a mixture", round(s.p_fdr_mixture.min(), 3), "; FDR over both", round(s.p_fdr_both.min(), 3))
u = glo_mean.loc[bees.PAPER_GLOMERULI]
for mixture, g in (("IAA-Geo6", "Geo6"), ("IAA-Geo3", "Geo3")):
    print(f"{mixture} against the sum over the 19 glomeruli: r = {np.corrcoef(u[mixture], u.IAA + u[g])[0, 1]:.3f}; against IAA alone r = {np.corrcoef(u[mixture], u.IAA)[0, 1]:.3f}")
print("solvent recorded in the imaging file:", any("ontrol" in o or "MO" in o for o in img.Odour.unique()))
#%% md
@@fig3b-mixture-is-sum@@
#%% md
### fig3c-stereotyped-across-bees

> The glomerular response pattern, averaged over the stimulus, is highly similar from bee to bee, as shown for
> isoamyl acetate with geosmin at 10^-6.
#%% code claim:fig3c-stereotyped-across-bees
u = resp["IAA-Geo6"].unstack("Glo_id")[bees.PAPER_GLOMERULI]
def pair_r(x):
    c = x.T.corr(min_periods=3).values
    return c[np.triu_indices(len(x), 1)]
r_all = pair_r(u)
print(f"{len(r_all)} pairs of bees: median r {np.median(r_all):.3f}, quartiles {np.percentile(r_all, 25):.2f} to {np.percentile(r_all, 75):.2f}, range {r_all.min():.2f} to {r_all.max():.2f}; above 0.5 in {(r_all > .5).mean():.0%}")
print("strongest glomeruli in the mean over bees:", u.mean().nlargest(4).round(1).to_dict())
print(f"median r without glomeruli 28 and 36: {np.median(pair_r(u.drop(columns=[28, 36]))):.3f}")
#%% md
@@fig3c-stereotyped-across-bees@@
#%% md
@@SUMMARY@@
E
cat > entries/scarano-2023/requirements.in <<'E'
aiohttp
fsspec
matplotlib
numba
numpy
pandas
requests
scipy
E
python $TMPDIR/nb/build.py $TMPDIR/nb/data_scarano_2023.txt
cat > $TMPDIR/go.py <<'E'
import sys,nbformat,os,io,contextlib
os.chdir('entries/scarano-2023');sys.path.insert(0,'.');import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt;n=[0]
def sh():
    n[0]+=1;plt.savefig(f"{os.environ['TMPDIR']}/f{n[0]}.png",dpi=70,bbox_inches='tight');plt.close('all')
plt.show=sh;ns={}
for c in nbformat.read(sys.argv[1],4).cells:
    if c.cell_type=='code':print('=====',c.metadata.get('tags'));exec(c.source,ns)
E
time uv run -q --no-project --with nbformat -r entries/scarano-2023/requirements.in python $TMPDIR/go.py data_scarano_2023.ipynb > $TMPDIR/d.out; cat $TMPDIR/d.out | head -c 28000; date -u
```

```
error: unexpected argument '-r' found

Usage: uv run [OPTIONS] [COMMAND]

For more information, try '--help'.

real	0m0.005s
user	0m0.002s
sys	0m0.002s
Sat Dec 26 05:54:00 UTC 2026
```

**Agent calls Bash**

```bash
uv run -q --no-project --with nbformat --with-requirements entries/scarano-2023/requirements.in python $TMPDIR/go.py data_scarano_2023.ipynb > $TMPDIR/d.out; head -c 27000 $TMPDIR/d.out; date -u
```

**Agent calls Bash**

```bash
tail -c +27001 $TMPDIR/d.out
```

```
===== None
Bee_Aggression_Behaviour.csv: id 39730576, MD5 7ffffe15090c1514ae23d98432aa38ba, as listed by the archive: True
Bee_EAG_Data.csv: id 39730579, MD5 581728072e85ef5b6ff6beea3e269ff2, as listed by the archive: True
Bee_AL_Calcium_imaging.csv: id 39730582, MD5 8cfdf7deca9759d8c1979bbc802eb04d, as listed by the archive: True
README.txt: id 39730600, MD5 d1e29748975503f8bcc210ec0a447cd5, as listed by the archive: True
===== ['sanity']
STINGING: 324 dyads, 36 days, 2019-09-20 to 2020-08-19
missing values: 0
b.sting is 1 exactly when either bee stings: True ; number.sting is their sum: True
hives: {'Yellow': 120, 'White': 96, 'Green': 78, 'Orange': 30} ; dummies: {'A': 163, 'B': 161}
Group
Control     54
Geosmin6    48
Geosmin3    48
IAA         63
IAAGeo6     63
IAAGeo3     48

EAG: 24 bees x 15 stimuli; missing: 0
columns: ['Control', 'Geo6', 'Geo5', 'Geo4', 'Geo3', 'IAA3', 'IAA3-Geo6', 'IAA3-Geo5', 'IAA3-Geo4', 'IAA3-Geo3', 'IAA1', 'IAA1-Geo6', 'IAA1-Geo5', 'IAA1-Geo4', 'IAA1-Geo3']
[... 358 more lines not kept]
```

```
0.794       0.850
         36  14.0     -0.225 -0.512  0.617          0.794       0.850
         37  14.0      0.427  0.761  0.461          0.794       0.850
         38  14.0     -0.028 -0.070  0.946          0.946       0.968
         42  12.0      0.324  0.572  0.579          0.794       0.850
         43   4.0      0.538  2.114  0.125          0.794       0.850
         47  13.0     -0.271 -0.528  0.607          0.794       0.850
         48  11.0      0.548  0.628  0.544          0.794       0.850
         49  14.0      0.841  1.170  0.263          0.794       0.850
         52   7.0     -0.282 -0.611  0.564          0.794       0.850
         60   7.0     -0.256 -0.513  0.627          0.794       0.850

smallest p: uncorrected 0.122 ; FDR within a mixture 0.601 ; FDR over both 0.85
IAA-Geo6 against the sum over the 19 glomeruli: r = 0.993; against IAA alone r = 0.975
IAA-Geo3 against the sum over the 19 glomeruli: r = 0.994; against IAA alone r = 0.993
solvent recorded in the imaging file: False
===== ['claim:fig3c-stereotyped-across-bees']
91 pairs of bees: median r 0.720, quartiles 0.63 to 0.80, range 0.01 to 0.97; above 0.5 in 90%
strongest glomeruli in the mean over bees: {36: 12.8, 28: 12.4, 19: 3.0, 49: 2.5}
median r without glomeruli 28 and 36: 0.071
```

**Agent**

The data notebook works and settles most claims. Now I'm writing the two model notebooks and testing them at reduced size.

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/model_odours_scarano_2023.txt <<'E'
#%% md
@@HEADER@@
#%% code
import time
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import alsim
import bees  # names the dataset, figshare:22312216/1, which holds none of the model's data

pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "text.color": "#191919",
                     "axes.labelcolor": "#666666", "xtick.color": "#666666", "ytick.color": "#666666"})
BLUE, ORANGE = "#257de0", "#f47230"
N_RUNS, N_ODOURS = 10, 100
SEED = zlib.crc32(b"scarano-2023/fig4d-model-geosmin-nonmonotonic")
SEEDS = [SEED + 1000 * k for k in range(N_RUNS)]
#%% md
## Data check

The dataset holds nothing for these claims. What is checked here is the simulator, against the receptor
neurons' spike counts that the authors' `figure2.ipynb` keeps as printed output (their run of 2021-07-22, 12 s
per stimulus).
#%% code sanity
print(f"dataset: figshare {bees.ARTICLE} version {bees.VERSION}, files {list(bees.FILES)}: no model output among them")
print("model: ", alsim.NGLO, "receptor types;", alsim.NGLO * alsim.NORN, "receptor neurons;", alsim.NGLO * alsim.NPN, "PNs;", alsim.NGLO * alsim.NLN, "LNs; step", alsim.DT, "ms")
PUBLISHED = np.array([83216, 144112, 254221, 340900, 404591, 257657, 317778, 412115, 440051, 431569, 731784, 787936, 866209, 870700, 803377])  # figure2.ipynb, cell 3
check = zlib.crc32(b"scarano-2023/fig4b-model-orn-mixture-suppression")
sim = {r: np.array([alsim.experiment3(np.random.default_rng(check + 1000 * k), reset=r) for k in range(5)]) for r in (False, True)}
print(pd.DataFrame({"IAA": [a for a, _ in alsim.EAG_STIMULI], "Geo": [g for _, g in alsim.EAG_STIMULI], "published": PUBLISHED,
                    "as in the Methods": sim[False].mean(0).round(), "published/ours": PUBLISHED / sim[False].mean(0),
                    "with reset": sim[True].mean(0).round(), "published/ours ": PUBLISHED / sim[True].mean(0)}).round(3).to_string())
#%% code sanity
# The noise table against numbers drawn one by one, in the full network, for one IAA and one "Geosmin" trial.
def small(exact):
    rng = np.random.default_rng(check)
    pair = alsim.iaa_geosmin(rng)
    zero = np.zeros_like(pair[0])
    mean, _ = alsim.simulate_al([(pair[0], zero)] * 4 + [(pair[1], zero)] * 4, [(1e-2, 0)] * 4 + [(1e-6, 0)] * 4,
                                alsim.hill(rng), rng, exact_noise=exact)
    x = mean[:, 0]
    return x[:4].max(1), x[4:].max(1)
for exact in (False, True):
    a, b = small(exact)
    print(f"exact noise {exact}: strongest glomerulus, IAA 10^-2 {a.mean():.1f} Hz (4 trials, {a.min():.1f} to {a.max():.1f}); Geosmin 10^-6 {b.mean():.1f} Hz ({b.min():.1f} to {b.max():.1f})")
#%% md
@@CHECKTEXT@@
#%% md
## The runs

Ten runs, each with its own odours, Hill exponents, connections and noise. A run is `experiment1.py` (100
odours at 25 concentrations) and, on the same network, the two mixtures of `experiment2.py` that Figure 4e shows. The
seeds are the seed of the claim on Figure 4d plus 0, 1000, ..., 9000. All three claims use these runs.
#%% code
def one_run(seed):
    rng = np.random.default_rng(seed)
    odours, sigma = alsim.experiment1_odors(rng, N_ODOURS)
    h = alsim.hill(rng)
    zero = np.zeros_like(odours[0])
    pairs = [(o, zero) for o in odours for _ in alsim.CONC] + [(odours[0], odours[1])] * 2
    conc = [(c, 0.0) for _ in odours for c in alsim.CONC] + [(alsim.CONC[24], alsim.CONC[4]), (alsim.CONC[24], alsim.CONC[16])]
    mean, mx = alsim.simulate_al(pairs, conc, h, rng)
    n = len(odours) * 25
    profile = odours[:, :, 0] / odours[:, :, 0].max(1, keepdims=True)
    return {"sigma": sigma, "width": profile.std(1), "mean": mean[:n].reshape(len(odours), 25, 2, -1),
            "max": mx[:n].reshape(len(odours), 25, -1), "mix": mean[n:, 0]}

started = time.time()
RUNS = []
for s in SEEDS:
    RUNS.append(one_run(s))
    print(f"seed {s}: {(time.time() - started) / 60:.1f} min", flush=True)
print("concentrations:", alsim.CONC[0], "to", round(alsim.CONC[-1], 6), "; index 4 is", f"{alsim.CONC[4]:.2g}", ", index 16 is", f"{alsim.CONC[16]:.2g}")

def strongest(run, win=0):
    """Per odour, the time-averaged and the maximal SDF of the glomerulus strongest over all concentrations."""
    g = run["mean"][:, :, win].sum(1).argmax(1)
    i = np.arange(len(g))
    return run["mean"][i, :, win, g], run["max"][i, :, g]
#%% md
### fig4d-model-geosmin-nonmonotonic

> In the antennal lobe model, the projection neuron response to a broadly tuned odour ("Geosmin") first rises and
> then falls with concentration, while the response to an odour of average width and high activation ("IAA") is
> essentially monotonic.
#%% code claim:fig4d-model-geosmin-nonmonotonic
def fig4d(win):
    rows = []
    for s, run in zip(SEEDS, RUNS):
        x, _ = strongest(run, win)
        m = alsim.monotonicity(x)
        k = x[1].argmax()
        rows.append({"seed": s, "Geo max (Hz)": x[1].max(), "at conc.": alsim.CONC[k], "Geo at 1e-7": x[1, 0], "Geo at 1e-3": x[1, 16],
                     "ratio 1e-3/max": x[1, 16] / x[1].max(), "m Geo": m[1], "IAA max (Hz)": x[0].max(), "IAA at 1e-1": x[0, 24], "m IAA": m[0],
                     "met": bool(alsim.CONC[k] < 0.999e-3 and x[1, 16] < x[1].max() / 2 and abs(m[0]) < abs(m[1]))})
    return pd.DataFrame(rows).set_index("seed")
f4d = fig4d(0)
print(f4d.to_string(float_format="%.3g"))
print("criterion met in", int(f4d.met.sum()), "of", len(f4d), "runs")
v = fig4d(1)
print(f"variant, window of figure3.ipynb (0.6 s before to 2.4 s after onset): met in {int(v.met.sum())} of {len(v)}; m Geo {v['m Geo'].mean():.2f}, m IAA {v['m IAA'].mean():.2f}")
allm = np.array([alsim.monotonicity(strongest(r)[0]) for r in RUNS])
print(f"m of the other {N_ODOURS - 2} odours, all runs: median {np.median(allm[:, 2:]):.2f}, 5th to 95th percentile {np.percentile(allm[:, 2:], 5):.2f} to {np.percentile(allm[:, 2:], 95):.2f}; "
      f"odours in a run with a lower m than Geosmin: {(allm[:, 2:] < allm[:, 1:2]).sum(1).tolist()}")
x = strongest(RUNS[0])[0]
fig, axes = plt.subplots(1, 2, figsize=(10, 3.3))
axes[0].semilogx(alsim.CONC, x[2:].T, color="#c9c9c9", lw=0.6)
for ax in axes:
    ax.set_xlabel("Concentration")
    ax.semilogx(alsim.CONC, x[1], color=BLUE, lw=2, label="“Geosmin”")
axes[0].semilogx(alsim.CONC, x[0], color=ORANGE, lw=2, label="“IAA”")
axes[0].plot([], [], color="#c9c9c9", label="other odours")
axes[0].legend(frameon=False)
axes[0].set_ylabel("Averaged SDF, strongest glomerulus (Hz)")
axes[0].set_title("First run (compare Figure 4d)", loc="left", fontsize=10)
axes[1].set_title("“Geosmin” alone, own scale", loc="left", fontsize=10)
plt.tight_layout()
plt.show()
#%% md
@@fig4d-model-geosmin-nonmonotonic@@
#%% md
### figs6-monotonicity-width-correlation

> Across the 100 model odours, broader receptor profiles go with less monotonic projection neuron responses (R =
> -0.802 for the maximal and -0.862 for the time-averaged response).

Glomerulus readings: (a) the strongest over all concentrations (`figure3.ipynb`), (b) across all glomeruli (Methods),
taken as the largest glomerular value at each concentration, or, for the averaged SDF, also as the mean over
glomeruli (b'). Width readings: (i) sigma, (ii) the standard deviation of the normalized profile.
#%% code claim:figs6-monotonicity-width-correlation
def figs6(run, win=0):
    a_mean, a_max = strongest(run, win)
    x = {"a": (a_max, a_mean), "b": (run["max"].max(2), run["mean"][:, :, win].max(2)), "b'": (run["max"].max(2), run["mean"][:, :, win].mean(2))}
    rows = []
    for g, (mx, av) in x.items():
        for w, width in (("i", run["sigma"]), ("ii", run["width"])):
            for name, y in (("max", mx), ("avg", av)):
                m = alsim.monotonicity(y)
                r = stats.pearsonr(width, m)
                rows.append({"glomerulus": g, "width": w, "SDF": name, "R": r.statistic, "p": r.pvalue,
                             "R without Geosmin": stats.pearsonr(np.delete(width, 1), np.delete(m, 1)).statistic})
    return pd.DataFrame(rows)
def figs6_table(win):
    t = pd.concat([figs6(r, win).assign(seed=s) for s, r in zip(SEEDS, RUNS)])
    out = t.groupby(["glomerulus", "width", "SDF"]).agg(mean_R=("R", "mean"), min_R=("R", "min"), max_R=("R", "max"), first_seed_R=("R", "first"),
                                                       runs_p05=("p", lambda p: int((p < 0.05).sum())), mean_R_without_Geosmin=("R without Geosmin", "mean"))
    target = np.where(out.index.get_level_values("SDF") == "max", -0.802, -0.862)
    out["paper"] = target
    out["within"] = (out.mean_R - target).abs() <= 0.1 * np.abs(target)
    return out, t
s6, s6_all = figs6_table(0)
print(s6.round(3).to_string())
both = s6.within.unstack("SDF").all(axis=1)
print("\ncombinations with both R within tolerance:", [k for k, v in both.items() if v])
print("figure3.ipynb prints 0.775 (max) and 0.783 (avg) for (a, ii), with m of the opposite sign")
v6, _ = figs6_table(1)
print("\nvariant, window of figure3.ipynb, averaged SDF only (the maximal SDF does not depend on it):")
print(v6.xs("avg", level="SDF")[["mean_R", "min_R", "max_R", "within"]].round(3).to_string())
#%% md
@@figs6-monotonicity-width-correlation@@
#%% md
### fig4e-model-patterns-like-imaging

> The model's projection neuron patterns resemble the imaging data. "Geosmin" gives a moderate response at 10^-6 that
> essentially disappears at 10^-3, adding 10^-6 to "IAA" has almost no visible effect, and adding 10^-3 sharpens the
> response profile somewhat.
#%% code claim:fig4e-model-patterns-like-imaging
rows = []
for s, run in zip(SEEDS, RUNS):
    geo6, geo3, iaa = run["mean"][1, 4, 0], run["mean"][1, 16, 0], run["mean"][0, 24, 0]
    mix6, mix3 = run["mix"]
    order = np.argsort(-iaa)
    top, rest = order[:alsim.NGLO // 10], np.array([g for g in order[alsim.NGLO // 10:] if iaa[g] > 0])
    r = np.corrcoef(iaa, mix6)[0, 1]
    gain_top, gain_rest = (mix3 - iaa)[top].mean(), (mix3 - iaa)[rest].mean()
    rows.append({"seed": s, "Geo 1e-6 max": geo6.max(), "Geo 1e-3 max": geo3.max(), "ratio": geo3.max() / geo6.max(), "(i)": geo3.max() < geo6.max() / 2,
                 "r IAA, IAA+Geo 1e-6": r, "(ii)": r > 0.95, "IAA max": iaa.max(), "gain of top tenth": gain_top, "gain of the rest": gain_rest, "n rest": len(rest),
                 "(iii)": gain_top > gain_rest, "gain of the 5 strongest": (mix3 - iaa)[order[:5]].mean()})
f4e = pd.DataFrame(rows).set_index("seed")
print(f4e.to_string(float_format="%.3g"))
parts = f4e[["(i)", "(ii)", "(iii)"]]
print("parts met, runs:", parts.sum().to_dict(), "; all three met in", int(parts.all(axis=1).sum()), "of", len(f4e))
#%% md
@@fig4e-model-patterns-like-imaging@@
#%% md
@@SUMMARY@@
E
cat > $TMPDIR/nb/model_scans_scarano_2023.txt <<'E'
#%% md
@@HEADER@@
#%% code
import time
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import alsim
import bees  # names the dataset, figshare:22312216/1, which holds none of the model's data

pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "text.color": "#191919",
                     "axes.labelcolor": "#666666", "xtick.color": "#666666", "ytick.color": "#666666"})
N_SCANS, N_RUNS = 5, 10

def seeds(claim, n):
    s = zlib.crc32(f"scarano-2023/{claim}".encode())
    return [s + 1000 * k for k in range(n)]
#%% md
## Data check

The dataset holds nothing for these claims. The simulator is checked against printed output of the authors in
`model_odours_scarano_2023.ipynb` and, for the receptor neurons, again below. Here the grid of the scan and the
stimuli are printed.
#%% code sanity
print(f"dataset: figshare {bees.ARTICLE} version {bees.VERSION}, files {list(bees.FILES)}: no model output among them")
odours, par = alsim.breadth_scan_odors()
print("breadth scan:", odours.shape[0], "odours; eta", np.unique(par[:, 0]).round(2), "; k2 (kHz)", np.unique(par[:, 1]), "; sigma", np.unique(par[:, 2].round(2)))
print("receptor runs, (IAA, Geo):", alsim.EAG_STIMULI)
print("peaks of the unshuffled IAA and Geosmin profiles, receptor types", alsim.NGLO // 2, "and", alsim.NGLO // 2 + alsim.GEO_SHIFT)
#%% md
### figs3-breadth-decisive

> Of sensitivity, breadth and activation, the breadth of an odour's receptor profile decides whether the model's
> projection neuron response is non-monotonic; for very broad profiles the response vanishes.
#%% code
started = time.time()
BREADTH = np.unique(par[:, 2].round(6))
SCANS = []
for s in seeds("figs3-breadth-decisive", N_SCANS):
    rng = np.random.default_rng(s)
    h = alsim.hill(rng)
    zero = np.zeros_like(odours[0])
    mean, _ = alsim.simulate_al([(o, zero) for o in odours for _ in alsim.CONC], [(c, 0.0) for _ in odours for c in alsim.CONC], h, rng)
    mean = mean.reshape(len(odours), 25, 2, -1)
    curves = []
    for win in (0, 1):
        y = mean[:, :, win]
        curves.append(y[np.arange(len(odours)), :, y.sum(1).argmax(1)])
    SCANS.append(np.array(curves).reshape(2, 3, 3, 11, 25))     # window, sensitivity, activation, breadth, concentration
    print(f"seed {s}: {(time.time() - started) / 60:.1f} min", flush=True)
#%% code claim:figs3-breadth-decisive
b1, b10, b100 = 0, 5, 10
print("breadths compared:", BREADTH[[b1, b10, b100]])
def judge(y):
    m, top = alsim.monotonicity(y), y.max(-1)
    lower, vanish = m[:, :, b10] < m[:, :, b1], top[:, :, b100] < top[:, :, b1]
    q = m[:, :, :b10 + 1]
    spread = {"breadth": np.ptp(q.mean((0, 1))), "sensitivity": np.ptp(q.mean((1, 2))), "activation": np.ptp(q.mean((0, 2)))}
    return m, top, lower, vanish, spread
rows = []
for s, y in zip(seeds("figs3-breadth-decisive", N_SCANS), SCANS):
    for win, name in ((0, "odour"), (1, "figure3.ipynb")):
        m, top, lower, vanish, spread = judge(y[win])
        n = int((lower & vanish).sum())
        dec = spread["breadth"] > max(spread["sensitivity"], spread["activation"])
        rows.append({"seed": s, "window": name, "m lower at 10": int(lower.sum()), "response lower at 100": int(vanish.sum()), "both, of 9": n,
                     **{f"range over {k}": v for k, v in spread.items()}, "outcome": "reproduced" if n == 9 and dec else "partially" if n >= 5 else "not"})
print(pd.DataFrame(rows).to_string(index=False, float_format="%.3g"))
m, top, *_ = judge(SCANS[0][0])
idx = [(f"eta {e:.1f}", f"k2 {k:g}") for e in np.unique(par[:, 0]) for k in np.unique(par[:, 1])]
print("\nfirst seed, m by breadth (columns, sigma):")
print(pd.DataFrame(m.reshape(9, 11), index=pd.MultiIndex.from_tuples(idx), columns=BREADTH.round(1)).round(2).to_string())
print("\nfirst seed, largest response over concentrations (Hz):")
print(pd.DataFrame(top.reshape(9, 11), index=pd.MultiIndex.from_tuples(idx), columns=BREADTH.round(1)).round(1).to_string())
fig, axes = plt.subplots(3, 3, figsize=(9, 6.5), sharex=True)
ramp = plt.get_cmap("Blues")
for i in range(3):
    for j in range(3):
        for b in range(11):
            axes[i, j].semilogx(alsim.CONC, SCANS[0][0, i, j, b], color=ramp(0.25 + 0.07 * b), lw=1.5)
        axes[i, j].set_title(" ".join(idx[3 * i + j]), fontsize=8, loc="left")
fig.supxlabel("Concentration", fontsize=10)
fig.supylabel("Averaged SDF, strongest glomerulus (Hz)", fontsize=10)
fig.suptitle("First seed; darker is broader, sigma 1 to 100 (compare Supplementary Fig. 5)", fontsize=10)
plt.tight_layout()
plt.show()
#%% md
@@figs3-breadth-decisive@@
#%% md
### fig4b-model-orn-mixture-suppression

> In the model, when "Geosmin" activates receptors less than "IAA" does, the summed receptor neuron spikes to their
> mixtures show suppression effects that have commonalities with the EAG, without fully reproducing it.
#%% code claim:fig4b-model-orn-mixture-suppression
K2 = {"(a) k2 0.003 kHz": 0.003, "(b) k2 0.03 kHz": 0.03}
S4B = seeds("fig4b-model-orn-mixture-suppression", N_RUNS)
labels = [f"{a:g}+{g:g}" for a, g in alsim.EAG_STIMULI]
ORN = {(k, r): np.array([alsim.experiment3(np.random.default_rng(s), k2_geo=v, reset=r) for s in S4B]) for k, v in K2.items() for r in (False, True)}
def fig4b(c):
    """c: runs x 15 counts. Per run: mixtures at IAA 10^-1 below the additive sum, Geosmin alone rising."""
    c = c.astype(float)
    total = c[:, 10:11] + c[:, 1:5] - c[:, :1]
    return c[:, 11:15] / total, (np.diff(c[:, :5], axis=1) > 0).all(1), c[:, 11:15] / c[:, 10:11]
for (k, r), c in ORN.items():
    ratio, rising, to_iaa = fig4b(c)
    print(f"{k}{', receptors reset at offset (variant)' if r else ''}")
    print("  mean counts:", dict(zip(labels, c.mean(0).round().astype(int).tolist())))
    print("  mixture / (IAA + Geo - no odour), Geo 1e-6 to 1e-3: mean", ratio.mean(0).round(4), "range", ratio.min(0).round(4), "to", ratio.max(0).round(4))
    print("  runs with the mixture below the sum:", (ratio < 1).sum(0), "of", len(c), "; Geosmin alone rising in", int(rising.sum()), "; first run all four below:", bool((ratio[0] < 1).all()))
    print("  mixture / IAA alone: mean", to_iaa.mean(0).round(3), "; runs below IAA alone:", (to_iaa < 1).sum(0))
#%% md
@@fig4b-model-orn-mixture-suppression@@
#%% md
### figs7-overlap-sets-interaction

> In the model, geosmin suppresses the receptor neurons' response to IAA when the two receptor profiles overlap
> strongly, and the responses are more additive when they overlap little.
#%% code claim:figs7-overlap-sets-interaction
SHIFTS = [5, 10, 20, 30, 50, 80]
S7 = seeds("figs7-overlap-sets-interaction", 5)
rows = []
for k, v in K2.items():
    for s in S7:
        for d in SHIFTS:
            c = alsim.experiment3(np.random.default_rng(s), shift=d, k2_geo=v).astype(float)
            rows.append({"k2": k, "seed": s, "distance": d, "mix/IAA": c[14] / c[10], "mix/sum": c[14] / (c[10] + c[4] - c[0]),
                         **{f"mix/IAA, Geo {g:g}": c[11 + i] / c[10] for i, g in enumerate((1e-6, 1e-5, 1e-4))}})
f7 = pd.DataFrame(rows)
print("IAA 10^-1 with Geo 10^-3 (and lower), mean over seeds:")
print(f7.groupby(["k2", "distance"]).mean().drop(columns="seed").round(3).to_string())
p = f7.pivot(index=["k2", "seed"], columns="distance")
met = pd.DataFrame({"below IAA at 5, 10": (p["mix/IAA"][[5, 10]] < 1).all(axis=1), "above IAA at 50, 80": (p["mix/IAA"][[50, 80]] > 1).all(axis=1),
                    "mix/sum higher at 80 than 5": p["mix/sum"][80] > p["mix/sum"][5]})
met["all"] = met.all(axis=1)
print(met.to_string())
#%% md
@@figs7-overlap-sets-interaction@@
#%% md
@@SUMMARY@@
E
python $TMPDIR/nb/build.py $TMPDIR/nb/*.txt
cat > $TMPDIR/small.py <<'E'
import nbformat,sys,os
os.chdir('entries/scarano-2023')
for f in ('model_odours_scarano_2023','model_scans_scarano_2023'):
    nb=nbformat.read(f+'.ipynb',4)
    for c in nb.cells:
        c.source=c.source.replace('N_RUNS, N_ODOURS = 10, 100','N_RUNS, N_ODOURS = 2, 12').replace('N_SCANS, N_RUNS = 5, 10','N_SCANS, N_RUNS = 1, 2').replace('for k in range(5)]) for r in','for k in range(1)]) for r in').replace('breadth-decisive", 5)','breadth-decisive", 1)').replace('interaction", 5)','interaction", 1)').replace('for exact in (False, True)','for exact in (False,)')
        if 'judge' not in c.source and 'SCANS.append' in c.source: c.source=c.source.replace('N_SCANS)','1)')
    nbformat.write(nb,os.environ['TMPDIR']+'/'+f+'_s.ipynb')
E
W="uv run -q --no-project --with nbformat --with-requirements entries/scarano-2023/requirements.in python"
$W $TMPDIR/small.py
(time $W $TMPDIR/go.py $TMPDIR/model_odours_scarano_2023_s.ipynb > $TMPDIR/m1.out) 2>&1 | tail -25; cut -c1-260 $TMPDIR/m1.out; date -u
```

```
<string>:11: ConstantInputWarning: An input array is constant; the correlation coefficient is not defined.
<string>:11: ConstantInputWarning: An input array is constant; the correlation coefficient is not defined.

real	0m56.192s
user	3m14.239s
sys	0m0.330s
===== None
===== ['sanity']
dataset: figshare 22312216 version 1, files ['Bee_Aggression_Behaviour.csv', 'Bee_EAG_Data.csv', 'Bee_AL_Calcium_imaging.csv', 'README.txt']: no model output among them
model:  160 receptor types; 9600 receptor neurons; 800 PNs; 4000 LNs; step 0.2 ms
      IAA    Geo  published  as in the Methods  published/ours  with reset  published/ours 
0   0.000  0.000      83216            83307.0           0.999     83307.0            0.999
1   0.000  0.000     144112           145662.0           0.989    144389.0            0.998
2   0.000  0.000     254221           259212.0           0.981    256209.0            0.992
3   0.000  0.000     340900           346485.0           0.984    342037.0            0.997
4   0.000  0.001     404591           410960.0           0.985    405508.0            0.998
5   0.001  0.000     257657           267183.0           0.964    260715.0            0.988
6   0.001  0.000     317778           327189.0           0.971    319504.0            0.995
7   0.001  0.000     412115           424300.0           0.971    415570.0            0.992
8   0.001  0.000     440051           449169.0           0.980    441328.0            0.997
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import sys,time,numpy as np;sys.path.insert(0,'entries/scarano-2023')
import alsim as m
r=np.random.default_rng(3);od,s=m.experiment1_odors(r,4);h=m.hill(r);z=np.zeros_like(od[0])
m.simulate_al([(od[0],z)]*2,[(1e-3,0)]*2,h,np.random.default_rng(5))
P=[(od[o],z) for o in range(4) for c in range(25)];C=[(c,0) for o in range(4) for c in m.CONC]
pub=np.array([83216,144112,254221,340900,404591,257657,317778,412115,440051,431569,731784,787936,866209,870700,803377])
for k in (20,17,16):
    def tb(rng,k=k):
        x=rng.standard_normal(2**k).astype(np.float32);return (x-x.mean())/x.std()
    m._table=tb;t=time.time();mean,_=m.simulate_al(P,C,h,np.random.default_rng(5));t=time.time()-t
    M=mean.reshape(4,25,2,160)[:,:,0];g=M.sum(1).argmax(1)
    print(k,round(t,2),'s',M[0,::6,g[0]].round(1),M[1,::4,g[1]].round(1));print((pub/np.mean([m.experiment3(np.random.default_rng(q),reset=True) for q in range(3)],0)).round(3))
E
W="uv run -q --no-project --with nbformat --with-requirements entries/scarano-2023/requirements.in python"
$W $TMPDIR/c.py; $W $TMPDIR/go.py $TMPDIR/model_scans_scarano_2023_s.ipynb > $TMPDIR/m2.out 2>&1 & sleep 20; wait; cut -c1-230 $TMPDIR/m2.out; date -u
```

```
20 7.22 s [  0.4   0.3  28.5 207.9 203.9] [ 1.8 10.9 10.6  3.2  1.5  0.4  0.1]
[0.997 0.996 0.994 0.997 0.998 0.997 1.    0.997 1.    0.999 0.997 0.997
 0.997 0.998 0.999]
17 6.94 s [  0.3   0.3  28.7 207.3 202.5] [ 2.1 11.6  9.8  2.8  1.2  0.2  0.1]
[0.996 0.994 0.994 0.997 0.998 0.997 0.998 0.996 0.999 0.998 0.997 0.997
 0.996 0.998 0.999]
16 6.81 s [  0.3   0.6  28.3 206.7 204.2] [ 2.1 11.   8.8  2.5  1.2  0.3  0.2]
[1.034 1.017 1.007 1.007 1.007 1.009 1.009 1.003 1.007 1.006 1.001 1.001
 1.    1.002 1.003]
===== None
===== ['sanity']
dataset: figshare 22312216 version 1, files ['Bee_Aggression_Behaviour.csv', 'Bee_EAG_Data.csv', 'Bee_AL_Calcium_imaging.csv', 'README.txt']: no model output among them
breadth scan: 99 odours; eta [3.4 4.4 5.4] ; k2 (kHz) [0.0015 0.003  0.006 ] ; sigma [  1.     1.58   2.51   3.98   6.31  10.    15.85  25.12  39.81  63.1
 100.  ]
receptor runs, (IAA, Geo): [(0.0, 0.0), (0.0, 1e-06), (0.0, 1e-05), (0.0, 0.0001), (0.0, 0.001), (0.001, 0.0), (0.001, 1e-06), (0.001, 1e-05), (0.001, 0.0001), (0.001, 0.001), (0.1, 0.0), (0.1, 1e-06), (0.1, 1e-05), (0.1, 0.0001),
peaks of the unshuffled IAA and Geosmin profiles, receptor types 80 and 110
===== None
seed 152641511: 3.1 min
===== ['claim:figs3-breadth-decisive']
breadths compared: [  1.  10. 100.]
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cd  NUMBA_NUM_THREADS=2 uv run -q --no-project --with nbformat --with-requirements entries/scarano-2023/requirements.in python $TMPDIR/go.py model_odours_scarano_2023.ipynb > $TMPDIR/M1.out 2>&1; tail -c 9500 $TMPDIR/M1.out | cut -c1-260; date -u
```

**Agent calls Bash**

```bash
cd  cp $TMPDIR/go.py $TMPDIR/go2.py; sed -i 's#/f{n\[0\]}#/s{n[0]}#' $TMPDIR/go2.py; NUMBA_NUM_THREADS=2 uv run -q --no-project --with nbformat --with-requirements entries/scarano-2023/requirements.in python $TMPDIR/go2.py model_scans_scarano_2023.ipynb > $TMPDIR/M2.out 2>&1; cut -c1-1100 $TMPDIR/M2.out | grep -v "^ *eta\|^  *k2" ; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/text_data.py <<'E'
T={}
T['HEADER']='''# Reproducing Scarano et al. (2023): stinging, antennae and calcium imaging

**Paper.** Scarano F, Deivarajan Suresh M, Tiraboschi E, Cabirol A, Nouvian M, Nowotny T, Haase A (2023). Geosmin
suppresses defensive behaviour and elicits unusual neural responses in honey bees. *Scientific Reports* 13, 3851.
[doi:10.1038/s41598-023-30796-5](https://doi.org/10.1038/s41598-023-30796-5). The claims file was written from the
version of record (PMC9995521), its figures, and Supplementary Information 1.

**Dataset.** [FIGSHARE:22312216](https://doi.org/10.25377/sussex.22312216.v1), version 1. It is the only published
version, and the paper cites none (its data statement says "on reasonable request"). Files read, with their MD5:
`Bee_Aggression_Behaviour.csv` 7ffffe15090c1514ae23d98432aa38ba, `Bee_EAG_Data.csv`
581728072e85ef5b6ff6beea3e269ff2, `Bee_AL_Calcium_imaging.csv` 8cfdf7deca9759d8c1979bbc802eb04d, `README.txt`
d1e29748975503f8bcc210ec0a447cd5.

**What the dataset holds.** One row per dyad of the stinging assay (Figure 1), one amplitude per bee and stimulus of
the EAG (Figure 2), and one trial-averaged response curve per bee, glomerulus and odour of the calcium imaging
(Figure 3). The antennal lobe model (Figure 4) is not in it; its six claims are tested in
`model_odours_scarano_2023.ipynb` and `model_scans_scarano_2023.ipynb` with the model of the paper's code.

No random numbers are drawn in this notebook.

| Claim | Data | Status |
|---|---|---|
| fig1b-iaa-increases-stinging | dataset | tested |
| fig1b-geosmin-alone-no-effect | dataset | tested |
| fig1b-low-geosmin-suppresses-iaa-stinging | dataset | tested |
| fig1b-low-geosmin-mixture-like-control | dataset | tested |
| fig1b-high-geosmin-no-suppression | dataset | tested |
| fig1b-high-geosmin-above-control | dataset | tested |
| fig2b-geosmin-dose-response | dataset | tested |
| fig2b-low-geosmin-not-detected | dataset | tested |
| fig2c-iaa3-mixtures-increase | dataset | tested |
| fig2c-iaa3-geo6-not-significant | dataset | tested |
| fig2d-geo5-reduces-iaa-response | dataset | tested |
| figs1c-most-bees-reduced | dataset | tested |
| fig2d-geo6-geo4-not-significant | dataset | tested |
| figs1f-mixture-below-sum | dataset | tested |
| fig3a-geosmin-low-response-map | dataset | tested |
| fig3a-geosmin-broader-than-floral | dataset | tested |
| fig3a-geosmin-high-response-vanishes | dataset | tested |
| fig3a-glomeruli-19-36-geosmin-concentration | dataset | tested |
| fig3a-glomerulus-28-not-significant | dataset | tested |
| fig3b-iaa-glomeruli-also-geosmin | dataset | tested |
| fig3b-geo6-changes-iaa-response | dataset | tested |
| fig3b-glomerulus-19-not-significant | dataset | tested |
| fig3b-geo3-changes-iaa-response | dataset | tested |
| fig3b-glomerulus-52-between-mixtures | dataset | tested |
| fig3b-mixture-is-sum | dataset | tested |
| fig3c-stereotyped-across-bees | dataset | tested |
| fig4d, figs6, fig4e | elsewhere (code) | tested in `model_odours_scarano_2023.ipynb` |
| figs3, fig4b, figs7 | elsewhere (code) | tested in `model_scans_scarano_2023.ipynb` |'''
R=lambda o,t:f'**Result: {o}.** {t}'
T['fig1b-iaa-increases-stinging']=R('reproduced','''On the 288 dyads of the balanced days 14.6% of MO trials and 50.0% of IAA trials have
stinging, both within tolerance, and IAA is higher (z = 3.57, uncorrected p = 0.00036, FDR over 15 pairs 0.0018). This
rests on the assumption that the paper's sample is those days. On all 324 dyads the difference is as clear (FDR p =
0.00037), but the MO frequency is 13.0%, just outside the tolerance of 13.5 to 16.5%.''')
T['fig1b-geosmin-alone-no-effect']=R('reproduced','''Stinging is at 10.4% with Geo 10^-6 and 14.6% with Geo 10^-3, against 14.6% with MO.
Neither differs (FDR over 15 pairs p = 0.6 and 1; uncorrected 0.54 and 1). The same holds on all 324 dyads (0.74 and
0.83).''')
T['fig1b-low-geosmin-suppresses-iaa-stinging']=R('reproduced','''With Geo 10^-6 added, stinging is at 25.0% against 50.0% with IAA (z = -2.51, uncorrected
p = 0.012, FDR over 15 pairs 0.026, over the five printed pairs 0.02). This rests on the assumption about the 288
dyads. On all 324 the reduction is stronger (p = 0.001 uncorrected), but the frequency is 20.6%, outside the tolerance
of 22.5 to 27.5%.''')
T['fig1b-low-geosmin-mixture-like-control']=R('reproduced','''IAA + Geo 10^-6 is at 25.0% and MO at 14.6%, a difference of 10.4 points that is not
significant (FDR over 15 pairs p = 0.27, uncorrected 0.2). On all 324 dyads the FDR p is 0.34.''')
T['fig1b-high-geosmin-no-suppression']=R('reproduced','''IAA + Geo 10^-3 is at 43.8%, within the tolerance of 36 to 44%, and does not differ from IAA
(difference -6.2 points, FDR over 15 pairs p = 0.6, uncorrected 0.56). On all 324 dyads the FDR p is 0.62.''')
T['fig1b-high-geosmin-above-control']=R('reproduced','''IAA + Geo 10^-3 (43.8%) is above MO (14.6%), z = 3.08, uncorrected p = 0.0021, FDR 0.0052
over 15 pairs and over the five printed pairs. On all 324 dyads the FDR p is 0.0024.''')
T['fig2b-geosmin-dose-response']=R('reproduced','''Under both readings Geo 10^-4 and Geo 10^-3 are above MO (Dunn p = 0.0015 and 3.5e-08 under
(a), 0.00016 and 3.6e-10 under (b)), and the mean normalized response rises from 10^-5 to 10^-4 to 10^-3 (1.47, 3.85,
7.35 under (a); 1.78, 4.5, 8.38 under (b)). Reading (b) meets the paper's p < 0.001 for 10^-4; reading (a) does not.''')
T['fig2b-low-geosmin-not-detected']=R('reproduced','''Neither Geo 10^-6 nor Geo 10^-5 differs from MO (Dunn p = 1 for both, under both readings).
The mean normalized response is 1.02 and 1.47 under (a). The repeated-measures ANOVA with Bonferroni comparisons does
not find 10^-5 significant either (p = 1), although Supplementary Fig. 1a marks it with two stars.''')
T['fig2c-iaa3-mixtures-increase']=R('reproduced','''With IAA 10^-3 both mixtures are above IAA alone: mean 1.30 with Geo 10^-4 (Dunn p = 0.0089)
and 1.83 with Geo 10^-3 (p = 2.1e-08). 22 and 24 of 24 bees go that way.''')
T['fig2c-iaa3-geo6-not-significant']=R('reproduced','''The mean normalized response with Geo 10^-6 is 0.944, below 1, in 16 of 24 bees, and it does
not differ from IAA alone (Dunn p = 0.94).''')
T['fig2d-geo5-reduces-iaa-response']=R('reproduced','''The mean normalized response with Geo 10^-5 is 0.971, below IAA alone with Dunn p = 0.014
(printed p = 0.01). The ANOVA variant gives p = 0.015.''')
T['figs1c-most-bees-reduced']=R('partially reproduced','''The amplitude is smaller with Geo 10^-5 in 16 of 24 bees, larger in 5, and equal in 3. The
count of 16 is just below the tolerance of 16.2 to 19.8. The three ties come from the file's rounding to three
significant digits, so the true count lies between 16 and 19, a range that holds the paper's 18. The effect the claim
states, a reduction in most bees, is present (sign test without ties p = 0.027); its exact size cannot be settled from
the rounded values.''')
T['fig2d-geo6-geo4-not-significant']=R('reproduced','''With IAA 10^-1, Geo 10^-6 has no significant effect (mean 0.999, Dunn p = 1), Geo 10^-4 is
not above IAA alone (0.993, p = 1), and Geo 10^-3 is (1.055, p = 0.0005).''')
T['figs1f-mixture-below-sum']=R('reproduced','''Under reading (a) the mean response to the mixture is below the additive value at all four
concentrations (0.999, 0.971, 0.993, 1.055 against 1.01, 1.02, 1.07, 1.14). Under reading (b), which takes the solvent
response off once, it is below at three of four; at Geo 10^-6 the two are 0.999 and 0.996. The outcome rests on reading
(a), because its values are the ones the dashed line of Supplementary Fig. 1f shows (about 1.01, 1.02, 1.07 and 1.14 in
the claims file). At Geo 10^-6 the difference is not significant under either reading (Wilcoxon p = 0.11 and 0.68).''')
T['fig3a-geosmin-low-response-map']=R('reproduced','''Under reading (b), a peak above everything before the stimulus for the excited glomeruli and a
mean below zero for the inhibited ones, all ten glomeruli have the listed sign. Under reading (a), the mean over the
3 s, eight do; glomeruli 25 (-0.03%) and 35 (-0.15%) do not, which fits a brief phasic response. Reading (b) is easily
met: the peak also passes in 8 of the 9 glomeruli the paper does not list. The tonic glomeruli keep or raise their
first-second response in the last second (1.00 to 2.14, 1.20 to 2.09, 2.57 to 2.29%), while in the four phasic ones it
falls (0.58 to -0.18, 0.75 to 0.20, 0.69 to -0.61, 1.35 to 0.17%).''')
T['fig3a-geosmin-broader-than-floral']=R('partially reproduced','''Under both readings Geo 10^-6 has the most responding glomeruli, but the floral odours exceed
4. Under (b) the counts are 14 for geosmin against 6 (1-nonanol), 6 (acetophenone) and 4 (3-hexanol). Under (a) the
bar is only 0.035%, set by glomerulus 25, and nearly every glomerulus passes for every odour (19 against 17 to 18).
With higher bars geosmin stays first at every step shown, and the floral counts fall to 4 or fewer once the bar under
(b) is 1.79%.''')
T['fig3a-geosmin-high-response-vanishes']=R('partially reproduced','''The mean absolute response of the ten glomeruli falls from 1.00% to 0.44%, a ratio of 0.441,
which meets the first bound. It is smaller at 10^-3 in only 6 of 10 glomeruli, short of eight; 25, 29, 35 and 48 have
larger absolute responses at 10^-3. The strong tonic responses (19, 28, 36) do fall. Measured by the largest value of
the mean curve the ratio is 0.603, with 8 of 10 smaller.''')
T['fig3a-glomeruli-19-36-geosmin-concentration']=R('partially reproduced','''Both glomeruli respond more to 10^-6, with uncorrected p = 0.0127 (19) and 0.0414 (36). The t of
glomerulus 36 is within tolerance (2.26 against 2.2), that of glomerulus 19 is not (8.81 against 12.1, three bees).
The outcome rests on the assumption that the 3 s stimulus is the README's frames 31 to 60. With frames 30 to 60, one
frame more, t is 12.12 for glomerulus 19 and 2.24 for 36, and the claim would be reproduced. The README puts frame 30
in the prestimulus interval, so that window was not adopted because it matches. With FDR correction neither is
significant (p = 0.24 and 0.39 within the comparison).''')
T['fig3a-glomerulus-28-not-significant']=R('reproduced','''The mean response of glomerulus 28 is larger for 10^-6 (1.77 against 0.70%), and the paired
t-test is not significant (t = 1.44, uncorrected p = 0.173; printed 1.5 and 0.17). Differences range from -5.4 to 6.7%
over the 14 bees.''')
T['fig3b-iaa-glomeruli-also-geosmin']=R('reproduced','''Both readings pick glomeruli 28 and 36 (mean 11.99% each). Both are in the list for Geo
10^-6 and respond to it with the listed sign (1.77 and 2.55%, above zero in 11 of 14 bees each). Two glomeruli that go
below zero with IAA, 17 (-0.85%) and 23 (-1.23%), are not in the list.''')
T['fig3b-geo6-changes-iaa-response']=R('reproduced','''Glomerulus 49 has t = -2.56 (uncorrected p = 0.024) and glomerulus 52 t = -3.15 (p = 0.020),
both within tolerance, with the larger response to the mixture. Neither survives an FDR correction over the 19 glomeruli
(p = 0.22 for both).''')
T['fig3b-glomerulus-19-not-significant']=R('reproduced','''Glomerulus 19 is identified in three bees. Its mean difference is the largest of all 19
glomeruli (-2.75%), and it is not significant (t = -2.50, uncorrected p = 0.129).''')
T['fig3b-geo3-changes-iaa-response']=R('reproduced','''Glomerulus 43 has t = -3.41 (uncorrected p = 0.042), within tolerance, and glomeruli 49 and 52
no longer differ (p = 0.50 and 0.86). The outcome rests on the README's frames 31 to 60; with frames 30 to 60 t is
3.65, just outside the tolerance of 2.97 to 3.63, and it would be partial. The file has this glomerulus in 4 bees, not
the 7 of the printed t(6). It does not survive FDR correction (p = 0.72).''')
T['fig3b-glomerulus-52-between-mixtures']=R('reproduced','''Glomerulus 52 has t = 3.19 (uncorrected p = 0.019, 7 bees), within tolerance, with the larger
response to the mixture with Geo 10^-6. With FDR over the 19 glomeruli p is 0.36.''')
T['fig3b-mixture-is-sum']=R('reproduced','''No glomerulus differs from the sum of the single responses for either mixture; the smallest p
is 0.122 uncorrected and 0.60 (within a mixture) or 0.85 (over both) corrected. Over the 19 glomeruli the mixtures
correlate with the sum at r = 0.993 and 0.994. With 3 to 14 bees per glomerulus this test can miss sizeable
interactions: mean differences reach -1.76%.''')
T['fig3c-stereotyped-across-bees']=R('reproduced','''The median correlation between two bees is 0.720 over 91 pairs, and glomeruli 36 (12.8%) and
28 (12.4%) are the two strongest. The similarity rests on these two; without them the median correlation is 0.071.''')
T['SUMMARY']='''## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
from the paper's method.

| Claim | Outcome |
|---|---|
| fig1b-iaa-increases-stinging | reproduced (rests on an assumption) |
| fig1b-geosmin-alone-no-effect | reproduced |
| fig1b-low-geosmin-suppresses-iaa-stinging | reproduced (rests on an assumption) |
| fig1b-low-geosmin-mixture-like-control | reproduced |
| fig1b-high-geosmin-no-suppression | reproduced |
| fig1b-high-geosmin-above-control | reproduced |
| fig2b-geosmin-dose-response | reproduced |
| fig2b-low-geosmin-not-detected | reproduced |
| fig2c-iaa3-mixtures-increase | reproduced |
| fig2c-iaa3-geo6-not-significant | reproduced |
| fig2d-geo5-reduces-iaa-response | reproduced |
| figs1c-most-bees-reduced | partially reproduced |
| fig2d-geo6-geo4-not-significant | reproduced |
| figs1f-mixture-below-sum | reproduced (rests on an assumption) |
| fig3a-geosmin-low-response-map | reproduced |
| fig3a-geosmin-broader-than-floral | partially reproduced |
| fig3a-geosmin-high-response-vanishes | partially reproduced |
| fig3a-glomeruli-19-36-geosmin-concentration | partially reproduced (rests on an assumption) |
| fig3a-glomerulus-28-not-significant | reproduced |
| fig3b-iaa-glomeruli-also-geosmin | reproduced |
| fig3b-geo6-changes-iaa-response | reproduced |
| fig3b-glomerulus-19-not-significant | reproduced |
| fig3b-geo3-changes-iaa-response | reproduced (rests on an assumption) |
| fig3b-glomerulus-52-between-mixtures | reproduced |
| fig3b-mixture-is-sum | reproduced |
| fig3c-stereotyped-across-bees | reproduced |

**How the analysis differs from the paper's.** The stinging model was fitted in Python with a Laplace approximation,
not in R. The 36 dyads of the four days without all six groups are left out. The response window of the imaging is the
README's.

**What was found about the dataset.** The stinging file has 36 dyads more than the paper's 288, unmarked. Glomerulus 43
is in 4 bees where the paper's test has 7, and a glomerulus 27 the paper does not name is in 4 bees, with one trace
missing. The README misstates the length of the imaging periods and the coding of `Response`. The EAG values are
rounded to three significant digits, which ties three bees in the comparison of Supplementary Fig. 1c. None of the
imaging differences the paper calls significant after FDR correction is significant under a correction over the 19
glomeruli.'''
E
python - <<'E'
import os
p=os.environ['TMPDIR']+'/nb/data_scarano_2023.txt';s=open(p).read()
s=s.replace("On 34 days all six","On 32 days all six").replace("""The baseline is exactly frames 1 to 30, the README's prestimulus interval, and the strong IAA responses rise
just after frame 30 and fall after frame 60. At""","""The baseline is exactly frames 1 to 30, the README's prestimulus interval. The strong IAA responses rise from frame
32 and fall from frame 64, so they lag the README's stimulus frames, 31 to 60, by 0.1 to 0.3 s. At""")
open(p,'w').write(s)
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f3.png"
}
```

```
===== None
===== ['sanity']
dataset: figshare 22312216 version 1, files ['Bee_Aggression_Behaviour.csv', 'Bee_EAG_Data.csv', 'Bee_AL_Calcium_imaging.csv', 'README.txt']: no model output among them
model:  160 receptor types; 9600 receptor neurons; 800 PNs; 4000 LNs; step 0.2 ms
      IAA    Geo  published  as in the Methods  published/ours  with reset  published/ours 
0   0.000  0.000      83216            83588.0           0.996     83588.0            0.996
1   0.000  0.000     144112           146256.0           0.985    144989.0            0.994
2   0.000  0.000     254221           258841.0           0.982    255809.0            0.994
3   0.000  0.000     340900           346360.0           0.984    341917.0            0.997
4   0.000  0.001     404591           410874.0           0.985    405398.0            0.998
5   0.001  0.000     257657           266559.0           0.967    260054.0            0.991
6   0.001  0.000     317778           327675.0           0.970    320028.0            0.993
7   0.001  0.000     412115           424079.0           0.972    415314.0            0.992
8   0.001  0.000     440051           449066.0           0.980    441211.0            0.997
9   0.001  0.001     431569           438735.0           0.984    432487.0            0.998
10  0.100  0.000     731784           754673.0           0.970    732868.0            0.999
11  0.100  0.000     787936           812384.0           0.970    789558.0            0.998
12  0.100  0.000     866209           892039.0           0.971    868450.0            0.997
13  0.100  0.000     870700           894674.0           0.973    872206.0            0.998
14  0.100  0.001     803377           823391.0           0.976    804173.0            0.999
[... 74 more lines not kept]
```

```
===== None
===== ['sanity']
dataset: figshare 22312216 version 1, files ['Bee_Aggression_Behaviour.csv', 'Bee_EAG_Data.csv', 'Bee_AL_Calcium_imaging.csv', 'README.txt']: no model output among them
breadth scan: 99 odours; eta [3.4 4.4 5.4] ; k2 (kHz) [0.0015 0.003  0.006 ] ; sigma [  1.     1.58   2.51   3.98   6.31  10.    15.85  25.12  39.81  63.1
 100.  ]
receptor runs, (IAA, Geo): [(0.0, 0.0), (0.0, 1e-06), (0.0, 1e-05), (0.0, 0.0001), (0.0, 0.001), (0.001, 0.0), (0.001, 1e-06), (0.001, 1e-05), (0.001, 0.0001), (0.001, 0.001), (0.1, 0.0), (0.1, 1e-06), (0.1, 1e-05), (0.1, 0.0001), (0.1, 0.001)]
peaks of the unshuffled IAA and Geosmin profiles, receptor types 80 and 110
===== None
seed 152641511: 3.8 min
seed 152642511: 7.4 min
seed 152643511: 11.1 min
seed 152644511: 14.7 min
seed 152645511: 18.3 min
===== ['claim:figs3-breadth-decisive']
breadths compared: [  1.  10. 100.]
     seed        window  m lower at 10  response lower at 100  both, of 9  range over breadth  range over sensitivity  range over activation    outcome
152641511         odour              9                      9           9                2.99                   0.231                  0.506 reproduced
152641511 figure3.ipynb              9                      9           9                2.97                   0.215                  0.527 reproduced
152642511         odour              9                      9           9                2.97                   0.241                  0.547 reproduced
152642511 figure3.ipynb              9                      9           9                2.93                    0.21                  0.561 reproduced
[... 62 more lines not kept]
```

```
(Bash completed with no output)
```

Result: no output.

Result: no output.

**Agent**

Both full passes finished. The model outcomes are clear, and no outcome depends on the seed. Now I'm writing the remaining conclusions, `entry.yaml`, the README and the attempt record.

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/text_model.py <<'E'
R=lambda o,t:f'**Result: {o}.** {t}'
HEAD='''**Paper.** Scarano et al. (2023), *Scientific Reports* 13, 3851,
[doi:10.1038/s41598-023-30796-5](https://doi.org/10.1038/s41598-023-30796-5). The claims file was written from the
version of record (PMC9995521), its figures, and Supplementary Information 1.

**Dataset and input.** [FIGSHARE:22312216](https://doi.org/10.25377/sussex.22312216.v1), version 1 (the only one), holds
no model data, so these claims are `data: elsewhere`: they are tested by rerunning the model of the paper's code,
[tnowotny/bee_al_2021](https://github.com/tnowotny/bee_al_2021/tree/c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8) at commit
c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8.

**How it is rerun.** The code needs PyGeNN 4, which has no distribution on PyPI and so cannot be locked here.
`alsim.py` is a rewrite of the same equations, parameters, odours and stimuli in numba. Its docstring lists what differs.
'''
O={}
O['HEADER']='''# Reproducing Scarano et al. (2023): the model's responses to 100 odours

'''+HEAD+'''
Seeds come from the claim ids, as printed below.

| Claim | Data | Status |
|---|---|---|
| fig4d-model-geosmin-nonmonotonic | elsewhere (code) | tested |
| figs6-monotonicity-width-correlation | elsewhere (code) | tested |
| fig4e-model-patterns-like-imaging | elsewhere (code) | tested |
| figs3, fig4b, figs7 | elsewhere (code) | tested in `model_scans_scarano_2023.ipynb` |
| the 26 claims on Figures 1 to 3 | dataset | tested in `data_scarano_2023.ipynb` |'''
O['CHECKTEXT']='''With the Methods' equations the count without odour matches the published one, and the counts with odour are 1.5 to
3.3% higher than published. They agree to within 1% for all 15 stimuli when every receptor is set back to unbound at
the moment the odour stops. The code does this on a GPU: `ALsim.py` changes the odour with
`push_state_to_device("ORs")`, which sends all receptor variables from the host, where the receptor states still have
their starting values. The published run therefore probably lacks the decay of the receptors after the odour. The
Methods do not describe such a reset, so the runs below follow the Methods. The reset acts only after the odour, and the
averages below are taken during it.

The noise table gives the same responses as numbers drawn one by one. The projection neurons have no published counts
to compare with; the correlations that `figure3.ipynb` prints are compared below.'''
O['fig4d-model-geosmin-nonmonotonic']=R('reproduced','''In all ten runs the "Geosmin" response peaks at 1.8e-06 or 3.2e-06 (11.5 to 13.1 Hz) and at 10^-3
is 4 to 10% of that peak. Its m is -2.78 to -3.21, that of "IAA" -0.21 to -0.27. "IAA" is not strictly monotonic: it
reaches 221 to 227 Hz and is at 202 to 205 Hz at 10^-1, as Figure 4d also shows. No other odour in any run has a lower m
than "Geosmin". The averaging window of `figure3.ipynb` gives the same outcome in all ten runs.''')
O['figs6-monotonicity-width-correlation']=R('reproduced','''With the strongest glomerulus and sigma (a, i) the mean R over ten runs is -0.844 for the maximal and
-0.900 for the averaged SDF, both within tolerance of -0.802 and -0.862. Four other combinations also have both within
tolerance; the exception is the average over all glomeruli with the profile's standard deviation (b', ii), at -0.697. R
is negative with p < 0.05 in every run and combination. "Geosmin" carries part of it: without that odour the mean R of
(a, i) is -0.692 and -0.688. Under (a, ii), the reading of `figure3.ipynb`, the mean R is -0.823 and -0.829, against the
0.775 and 0.783 it prints for one run with the opposite sign.''')
O['fig4e-model-patterns-like-imaging']=R('partially reproduced','''Two of the three parts hold in all ten runs. The largest response to "Geosmin" at 10^-3 is 12 to 16%
of that at 10^-6, and the patterns of "IAA" with and without "Geosmin" 10^-6 correlate at 1 to three digits. The third
does not hold in any run: with "Geosmin" 10^-3 the strongest tenth of the glomeruli (16) lose 36 to 45 Hz on average,
while the other responding ones change by -1.9 to +0.2 Hz. A narrower sharpening is there, as the five strongest
glomeruli gain 2.7 to 12.5 Hz, so the third part depends on the claims file's choice of a tenth.''')
O['SUMMARY']='''## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
from the paper's method.

| Claim | Outcome |
|---|---|
| fig4d-model-geosmin-nonmonotonic | reproduced |
| figs6-monotonicity-width-correlation | reproduced |
| fig4e-model-patterns-like-imaging | partially reproduced |

**How the analysis differs from the paper's.** The model is a rewrite of the paper's code, checked against the
receptor neurons' counts it printed. Trials start from the resting network and do not follow one another in one
sequence. Averages are taken over the odour, as the legends say, and not over the window in `figure3.ipynb`.

**What was found.** The dataset holds no model output. The published spike counts are matched only when receptors are
reset at the end of the odour, which the Methods do not describe.'''
S={}
S['HEADER']='''# Reproducing Scarano et al. (2023): breadth scan and receptor neurons of the model

'''+HEAD+'''
Seeds are the seed of each claim plus 0, 1000 and so on.

| Claim | Data | Status |
|---|---|---|
| figs3-breadth-decisive | elsewhere (code) | tested |
| fig4b-model-orn-mixture-suppression | elsewhere (code) | tested |
| figs7-overlap-sets-interaction | elsewhere (code) | tested |
| fig4d, figs6, fig4e | elsewhere (code) | tested in `model_odours_scarano_2023.ipynb` |
| the 26 claims on Figures 1 to 3 | dataset | tested in `data_scarano_2023.ipynb` |'''
S['figs3-breadth-decisive']=R('reproduced','''In all nine combinations of sensitivity and activation, and under all five seeds, m is lower at
sigma 10 than at sigma 1 and the largest response at sigma 100 is below that at sigma 1. The mean m ranges over 2.97 to
3.03 across breadths up to sigma 10, against 0.23 to 0.26 across sensitivities and 0.51 to 0.55 across activations. At
sigma 100 the largest response of the first seed is 0.2 to 1.2 Hz, against 15.4 to 69.9 Hz at sigma 1. The window of
`figure3.ipynb` gives the same outcome.''')
S['fig4b-model-orn-mixture-suppression']=R('reproduced','''Under both readings of k2 all four mixtures at IAA 10^-1 are below the additive sum in ten of ten
runs, and "Geosmin" alone rises with concentration. Under (a), 0.003 kHz, the mixtures are at 0.994, 0.960, 0.880 and
0.762 of the sum, so the suppression at Geo 10^-6 is only 0.6%. No mixture falls below IAA alone (1.08 to 1.19 times it
under (a)), so the reduction seen in the EAG at Geo 10^-5 is not reproduced by the model, as the paper says. Resetting
the receptors at the end of the odour changes the ratios by less than 0.002.''')
S['figs7-overlap-sets-interaction']=R('reproduced','''Under reading (a), k2 0.003 kHz, all parts hold under all five seeds: with Geo 10^-3 the mixture is at
0.58 and 0.60 of IAA alone at distances 5 and 10, at 1.42 and 1.43 at 50 and 80, and its ratio to the additive sum rises
from 0.41 to 1.00. Under reading (b), 0.03 kHz, the mixture is above IAA alone at every distance (2.66 or more), so
there the suppression below IAA is absent, and only the trend towards additivity holds (0.75 to 1.00).''')
S['SUMMARY']='''## Summary

| Claim | Outcome |
|---|---|
| figs3-breadth-decisive | reproduced |
| fig4b-model-orn-mixture-suppression | reproduced |
| figs7-overlap-sets-interaction | reproduced |

**How the analysis differs from the paper's.** The model is a rewrite of the paper's code, checked against the
receptor neurons' counts it printed (`model_odours_scarano_2023.ipynb`).

**What was found.** The paper gives two values for the activation rate of "Geosmin", 0.003 kHz (Methods, code) and
0.03 kHz (Results). The strong suppression at small distances (Supplementary Fig. 7) appears only with 0.003 kHz.'''
E
cat >> $TMPDIR/nb/build.py <<'E'
E
python - <<'E'
import os,sys,re
d=os.environ['TMPDIR']+'/nb/';sys.path.insert(0,d)
import text_data,text_model
os.makedirs(d+'full',exist_ok=True)
for f,T in (('data',text_data.T),('model_odours',text_model.O),('model_scans',text_model.S)):
    s=open(d+f+'_scarano_2023.txt').read()
    keys=set(re.findall(r'@@(.+?)@@',s));print(f,keys-set(T),set(T)-keys)
    open(d+'full/'+f+'_scarano_2023.txt','w').write(re.sub(r'@@(.+?)@@',lambda m:T[m[1]],s))
E
python $TMPDIR/nb/build.py $TMPDIR/nb/full/*.txt
cat > entries/scarano-2023/entry.yaml <<'E'
schema_version: 1
name: scarano-2023
type: reproduction
title: Geosmin, defensive behaviour and neural responses in honey bees (Scarano et al. 2023)
description: Tests the findings of Scarano et al. (2023) on Figshare 22312216, which holds the stinging
  assay, the electroantennogram amplitudes and the calcium imaging curves behind Figures 1 to 3. It repeats
  the comparisons of stinging between odour groups, the antenna's responses to geosmin and its mixtures
  with isoamyl acetate, and the tests on single glomeruli. The antennal lobe model of Figure 4 is rerun
  from a rewrite of the paper's published code.
license: Apache-2.0
notebooks:
- path: data_scarano_2023.ipynb
  title: Stinging, antennae and calcium imaging (Figures 1 to 3)
  runtime_minutes: 1
- path: model_odours_scarano_2023.ipynb
  title: The model's responses to 100 odours (Figure 4d and 4e, Supplementary Fig. 6)
  runtime_minutes: 35
- path: model_scans_scarano_2023.ipynb
  title: Breadth scan and receptor neurons of the model (Figure 4b, Supplementary Fig. 3 to 5 and 7)
  runtime_minutes: 20
helpers:
- bees.py
- alsim.py
related:
- id: figshare:22312216/1
  relation: uses_data
- id: doi:10.1038/s41598-023-30796-5
  relation: reproduces
E
python tools/entry.py lock entries/scarano-2023 2>&1 | tail -3; python tools/entry.py check entries/scarano-2023; date -u
```

```
Exit code 143
Command timed out after 1h 0m 0s
data set() set()
model_odours set() set()
model_scans set() set()
wrote scarano-2023/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent**

The lock file was written, but `check` hung for the full hour. That looks like a regex blowing up on something in my code, so I'm finding it with short timeouts.

**Agent calls Bash**

```bash
date -u; grep -n "^LONG_LITERAL\|^EMBEDDED\|^READS_A\|^UNSEEDED\|^GLOBAL_DRAW\|^LOCAL_PATH\|^MAX_LIT\|^_NUM" -A6 tools/entry.py | head -70
cat > $TMPDIR/rx.py <<'E'
import sys,signal,time;sys.path.insert(0,'tools');import entry as E,pathlib
class T(Exception):pass
def h(*a):raise T
signal.signal(signal.SIGALRM,h)
d=pathlib.Path('entries/scarano-2023')
src={p.name:(p.read_text() if p.suffix=='.py' else E.code_of(p.resolve())) for p in [*d.glob('*.py'),*d.glob('*.ipynb')]}
for n,c in src.items():
    for r in ('UNSEEDED','GLOBAL_DRAW','EMBEDDED_IMAGE','READS_A_FIGURE','LOCAL_PATH','LONG_LITERAL'):
        t=time.time();signal.alarm(3)
        try: x=bool(getattr(E,r).search(c));signal.alarm(0)
        except T: x='HANG'
        if x: print(n,r,x,round(time.time()-t,2))
E
timeout 80 python $TMPDIR/rx.py
```

```
Sat Dec 26 07:59:03 UTC 2026
71:MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"
72-
73:EMBEDDED_IMAGE = re.compile(r"data:image/|iVBORw0KGgo|/9j/4AAQ")
74:READS_A_FIGURE = re.compile(r"""(imread|Image\.open|IPython\.display\.Image|display\.Image)\s*\(""")
75:LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
76:LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)
77-
78-
79-class Report:
80-    def __init__(self):
81-        self.errors: list[str] = []
82-
--
484:UNSEEDED = re.compile(r"\bdefault_rng\(\s*\)|\bRandomState\(\s*\)")
485:GLOBAL_DRAW = re.compile(r"\bnp\.random\.(?:permutation|shuffle|choice|rand|randn|randint|normal|uniform)\(")
486-
487-
488-def _derivation_checks(report: Report, where, code: str) -> None:
489-    if UNSEEDED.search(code) or (GLOBAL_DRAW.search(code) and "np.random.seed(" not in code):
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os,re
for d in ('nb/','nb/full/'):
    p=os.environ['TMPDIR']+'/'+d+'model_odours_scarano_2023.txt';s=open(p).read()
    s,n=re.subn(r'PUBLISHED = np\.array\(\[([^\]]+)\]\)  # figure2.ipynb, cell 3',lambda m:'# printed by cell 3 of figure2.ipynb\nPUBLISHED = np.array("'+m[1].replace(',','')+'".split(), dtype=int)',s);print(n);open(p,'w').write(s)
E
python $TMPDIR/nb/build.py $TMPDIR/nb/full/*.txt
cat > entries/scarano-2023/README.md <<'E'
# Scarano et al. (2023) from Figshare 22312216

Tests the findings of [Scarano et al. (2023)](https://doi.org/10.1038/s41598-023-30796-5) on
[FIGSHARE:22312216](https://doi.org/10.25377/sussex.22312216.v1), version 1, which holds the stinging assay, the
electroantennogram (EAG) amplitudes and the calcium imaging curves of Figures 1 to 3. The antennal lobe model of Figure 4
is not in the dataset. It is rerun from a rewrite of the paper's code
([tnowotny/bee_al_2021](https://github.com/tnowotny/bee_al_2021), commit c07d766).

| Claim | Outcome |
|---|---|
| IAA raises stinging from 15 to 50% | Reproduced (assumption) |
| Geosmin alone does not change stinging | Reproduced |
| Geosmin 10^-6 lowers stinging with IAA to 25% | Reproduced (assumption) |
| That mixture does not differ from the control | Reproduced |
| Geosmin 10^-3 does not suppress stinging | Reproduced |
| That mixture is above the control | Reproduced |
| EAG: geosmin alone is detected at 10^-4 and 10^-3 | Reproduced |
| EAG: geosmin alone is not detected at 10^-6 and 10^-5 | Reproduced |
| EAG: geosmin 10^-4 and 10^-3 add to IAA 10^-3 | Reproduced |
| EAG: geosmin 10^-6 lowers IAA 10^-3, not significantly | Reproduced |
| EAG: geosmin 10^-5 lowers IAA 10^-1 | Reproduced |
| EAG: that reduction is in 18 of 24 bees | Partially reproduced |
| EAG: geosmin 10^-6 has no effect on IAA 10^-1, 10^-3 has | Reproduced |
| EAG: mixtures with IAA 10^-1 are below the sum | Reproduced (assumption) |
| Imaging: ten glomeruli respond to geosmin 10^-6 | Reproduced |
| Imaging: geosmin activates more glomeruli than floral odours | Partially reproduced |
| Imaging: responses to geosmin vanish at 10^-3 | Partially reproduced |
| Imaging: glomeruli 19 and 36 differ between geosmin levels | Partially reproduced (assumption) |
| Imaging: glomerulus 28 does not | Reproduced |
| Imaging: glomeruli responding to IAA respond to geosmin | Reproduced |
| Imaging: geosmin 10^-6 changes the IAA response in 49 and 52 | Reproduced |
| Imaging: glomerulus 19 does not reach significance | Reproduced |
| Imaging: geosmin 10^-3 changes only glomerulus 43 | Reproduced (assumption) |
| Imaging: glomerulus 52 differs between the mixtures | Reproduced |
| Imaging: mixtures equal the sum of the single responses | Reproduced |
| Imaging: the pattern is similar across bees | Reproduced |
| Model: "Geosmin" is non-monotonic, "IAA" is not | Reproduced |
| Model: broad profiles are less monotonic | Reproduced |
| Model: breadth decides | Reproduced |
| Model: mixtures are sub-additive in receptor neurons | Reproduced |
| Model: overlap sets the interaction | Reproduced |
| Model: patterns resemble the imaging | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
from the paper's method.

**Checks made.** File MD5s against the archive; stinging totals against the scores of the two bees; missing values and
repeated traces; units of the EAG; the baseline and stimulus frames of the imaging curves; bees per glomerulus against the
paper's degrees of freedom; the simulator's receptor neuron counts against those the authors' notebook printed, and its
noise table against numbers drawn one by one.

The attempt record is [`attempts/scarano-2023-01.yaml`](../../attempts/scarano-2023-01.yaml).

- `data_scarano_2023.ipynb`: the 26 claims on the deposited data. Under a minute.
- `model_odours_scarano_2023.ipynb`: ten runs of the model with 100 odours, three claims. About 35 minutes.
- `model_scans_scarano_2023.ipynb`: breadth scan and receptor neurons, three claims. About 20 minutes.
- `bees.py`: loading the three files, and the stinging model, EAG tests and imaging tests.
- `alsim.py`: the antennal lobe model in numba.
E
timeout 80 python tools/entry.py check entries/scarano-2023; timeout 60 python $TMPDIR/rx.py; ls executed 2>/dev/null; grep -n "add_argument" tools/entry.py; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s1.png"
}
```

```
1
1
0 error(s)
alsim.py GLOBAL_DRAW True 0.0
735:    parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
736:    parser.add_argument("entry", type=Path, nargs="+",
738:    parser.add_argument("--output-dir", type=Path, help="where executed notebooks go")
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740:    parser.add_argument("--max-minutes", type=float, default=60,
742:    parser.add_argument("--fresh", action="store_true",
744:    parser.add_argument("--python", help="lock: the Python version to lock for (default: the entry's); "
746:    parser.add_argument("--before", type=Path, help="upgrade-python: the executed notebooks to compare with "
Sat Dec 26 07:59:34 UTC 2026
```

Result: no output.

**Agent**

The check now passes instantly. I'm starting the one clean run of all three notebooks and writing the attempt record while it goes.

**Agent calls Bash**

```bash
cd  timeout 5000 python tools/entry.py run entries/scarano-2023 2>&1 | tail -15; ls -la executed/scarano-2023; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
D,O,S='data_scarano_2023.ipynb','model_odours_scarano_2023.ipynb','model_scans_scarano_2023.ipynb'
SAMPLE="The file has 324 dyads; the 288 of the days on which all six groups were tested are used, because the paper states n = 48 dyads per group (Figure 1b legend) and an equal distribution between the 6 odour conditions (Methods, Honey bees and preparation procedure). All 324 are shown too."
ASAMPLE="Assumed that the paper's sample is the 288 dyads of the days on which all six groups were tested. The paper does not say which dyads of the file it used; those days give exactly its 48 dyads per group (Figure 1b legend) and equal distribution between conditions (Methods). The result on all 324 is shown."
GLMM="Binomial logit model with random intercepts for hive and dummy, fitted in Python by a Laplace approximation (as glmer with nAGQ = 0), with Wald z tests; the paper used R's glm and glht and prints t(47). The model family is not stated. A model without random factors is shown and agrees."
WIN="The 3 s response is averaged over frames 31 to 60, the stimulus frames of the deposit's README; the Methods do not say which frames were taken. Neighbouring windows are shown."
FDR="p-values are uncorrected, the claims file's reading (a); the family of the paper's FDR correction is not stated. Corrected values are shown."
MODEL="The model is a numba rewrite of the paper's code (github.com/tnowotny/bee_al_2021 at commit c07d766), because PyGeNN 4 has no distribution on PyPI and cannot be locked. Equations, parameters, odours and stimuli are the code's. The receptor neurons' counts agree within 1% with those printed in figure2.ipynb once the reset described in the findings is included."
TRIAL="Each trial starts from the network after 3 s without odour and covers 0.9 s before to 0.3 s after the odour; the code runs all trials in one sequence with 9 s between odours."
NOISE="Noise is read from a table of 2**20 normal numbers at a random place in each step, and neurons are in single precision; numbers drawn one by one give the same responses."
Q="Question for the paper's authors. "
o=[]
def a(c,out,notes,dev=(),nb=D,m=None,assumed=False):
    r={'claim':c,'outcome':out,'notebook':nb,'output':'claim:'+c}
    if m is not None:r['measured']=m
    if assumed:r['assumed']=True
    r['notes']=notes
    if dev:r['deviations']=list(dev)
    o.append(r)
REP,PAR='reproduced','partially_reproduced'
a('fig1b-iaa-increases-stinging',REP,"MO 14.6% (7 of 48) and IAA 50.0% (24 of 48), z = 3.57, uncorrected p = 0.00036, FDR 0.0018 over 15 pairs and over the five printed pairs. On all 324 dyads MO is 13.0% (7 of 54), just outside the tolerance (13.5 to 16.5), and IAA 50.8%, FDR p = 0.00037; that reading would be partially reproduced. "+Q+"Which dyads of the deposited file are the 48 per group of Figure 1b, and why were the 36 dyads of 14 to 19 August 2020 left out?",[ASAMPLE,GLMM],m=[14.6,50.0],assumed=True)
a('fig1b-geosmin-alone-no-effect',REP,"Geo 10^-6 10.4% and Geo 10^-3 14.6% against MO 14.6%; FDR over 15 pairs p = 0.60 and 1.0, uncorrected 0.54 and 1.0. On all 324 dyads FDR p = 0.74 and 0.83.",[SAMPLE,GLMM])
a('fig1b-low-geosmin-suppresses-iaa-stinging',REP,"25.0% (12 of 48) against 50.0% with IAA, z = -2.51, uncorrected p = 0.012, FDR 0.026 over 15 pairs and 0.020 over the five printed pairs. On all 324 dyads the frequency is 20.6% (13 of 63), outside the tolerance (22.5 to 27.5), with uncorrected p = 0.001. The question to the paper's authors is the one under fig1b-iaa-increases-stinging.",[ASAMPLE,GLMM],m=25.0,assumed=True)
a('fig1b-low-geosmin-mixture-like-control',REP,"25.0% against 14.6% with MO, a difference of 10.4 points, FDR over 15 pairs p = 0.27, uncorrected 0.20. On all 324 dyads FDR p = 0.34.",[SAMPLE,GLMM])
a('fig1b-high-geosmin-no-suppression',REP,"43.8% (21 of 48) against 50.0% with IAA, a difference of -6.2 points, FDR over 15 pairs p = 0.60, uncorrected 0.56. On all 324 dyads FDR p = 0.62. The text's 40% is lower than the 43.8% of the file; Figure 1b shows about 44%.",[SAMPLE,GLMM],m=43.8)
a('fig1b-high-geosmin-above-control',REP,"43.8% against 14.6% with MO, z = 3.08, uncorrected p = 0.0021, FDR 0.0052 over 15 pairs and over the five printed pairs. On all 324 dyads FDR p = 0.0024.",[SAMPLE,GLMM])
a('fig2b-geosmin-dose-response',REP,"Reading (a), one microvolt added and divided by the solvent response, gives Dunn p = 0.0015 for Geo 10^-4 and 3.5e-08 for 10^-3, means 1.47, 3.85 and 7.35 from 10^-5 to 10^-3. Reading (b), ranks of the amplitudes, gives p = 0.00016 and 3.6e-10, means without bee 23 1.78, 4.50 and 8.38. The paper's p < 0.001 for 10^-4 is met under (b), not under (a).",["The paper does not say how it treated the bee whose divisor is negative (MO -1.85 microvolts); both readings of the claims file are run and agree."])
a('fig2b-low-geosmin-not-detected',REP,"Dunn p = 1 for both concentrations under both readings; mean normalized response 1.02 (10^-6) and 1.47 (10^-5) under (a). The repeated-measures ANOVA with Bonferroni comparisons gives p = 1 for both, although Supplementary Fig. 1a marks 10^-5 with two stars under it.",["The paper does not say how it treated the bee whose divisor is negative; both readings agree."])
a('fig2c-iaa3-mixtures-increase',REP,"Mean normalized response 1.30 with Geo 10^-4 (Dunn p = 0.0089, 22 of 24 bees higher) and 1.83 with Geo 10^-3 (p = 2.1e-08, 24 of 24).")
a('fig2c-iaa3-geo6-not-significant',REP,"Mean normalized response 0.944, lower in 16 of 24 bees, Dunn p = 0.94.")
a('fig2d-geo5-reduces-iaa-response',REP,"Mean normalized response 0.971, Dunn p = 0.014 (printed p = 0.01). The repeated-measures ANOVA with Bonferroni comparisons gives p = 0.015.")
a('figs1c-most-bees-reduced',PAR,"The response is smaller with Geo 10^-5 in 16 of 24 bees, larger in 5 and equal as written in 3 (bees 2, 6 and 22). 16 is just below the tolerance (16.2 to 19.8). The ties come from the file's rounding to three significant digits, so the count of the unrounded values lies between 16 and 19, which holds the paper's 18. Most bees show the reduction (sign test without ties p = 0.027), but the count of 18 cannot be confirmed from the file.",["Amplitudes are the file's rounded averages; ties are not counted as reduced."],m=16)
a('fig2d-geo6-geo4-not-significant',REP,"Mean normalized response 0.999 with Geo 10^-6 (Dunn p = 1), 0.993 with 10^-4 (p = 1) and 1.055 with 10^-3 (p = 0.0005).")
a('figs1f-mixture-below-sum',REP,"Under reading (a) the mixtures are below the additive value at all four concentrations (0.999, 0.971, 0.993, 1.055 against 1.010, 1.021, 1.067, 1.141). Under (b) they are below at three of four; at Geo 10^-6 the mixture is 0.999 and the expected value 0.996, which would be partially reproduced. At Geo 10^-6 the difference is not significant under either (Wilcoxon p = 0.11 and 0.68). "+Q+"Is the expected value of Supplementary Fig. 1f (IAA + Geo) / IAA, with the solvent response counted in both?",["Assumed that the additive expectation is reading (a), (IAA + Geo) / IAA. The paper does not say whether the solvent response is taken off. The values of (a), 1.01, 1.02, 1.07 and 1.14, are those the claims file read from the dashed line of Supplementary Fig. 1f."],assumed=True)
a('fig3a-geosmin-low-response-map',REP,"Reading (b), a peak above every value before the stimulus for the excited glomeruli and a mean below zero for the inhibited ones, gives the listed sign in ten of ten. Reading (a), the mean over 3 s, gives eight of ten (not 25, -0.03%, and 35, -0.15%). Reading (b) is easy to meet, as eight of the nine glomeruli not listed also pass its peak test. The tonic glomeruli hold their response in the last second (1.00 to 2.14, 1.20 to 2.09 and 2.57 to 2.29%), the phasic ones do not.",["The two readings the criterion names give eight and ten of ten; the claim is reproduced under one, as the criterion allows.",WIN])
a('fig3a-geosmin-broader-than-floral',PAR,"Geo 10^-6 has the most responding glomeruli under both readings, but a floral odour exceeds 4 under both. Reading (b) gives 14 for geosmin, 6 for 1-nonanol, 6 for acetophenone and 4 for 3-hexanol. Reading (a) has a bar of only 0.035%, set by glomerulus 25, and gives 19 against 18, 18 and 17. With a bar of 1.79% under (b) the counts are 9 against 3, 4 and 2. "+Q+"What threshold was used to call a glomerulus responding?",["The paper gives no threshold for a response; the bar is the claims file's, the weakest of the ten listed responses.",WIN],m=6)
a('fig3a-geosmin-high-response-vanishes',PAR,"The mean absolute response of the ten glomeruli is 1.00% at 10^-6 and 0.44% at 10^-3, ratio 0.441, below 0.5. It is smaller at 10^-3 in 6 of 10, short of eight (not in 25, 29, 35 and 48). With the largest value of the mean curve the ratio is 0.603 and 8 of 10 are smaller. Frames 30 to 60 give 0.445 and 6 of 10.",[WIN])
WQ=Q+"Over which frames was the 3 s stimulus period averaged? Frames 30 to 60 give the printed t of glomerulus 19."
a('fig3a-glomeruli-19-36-geosmin-concentration',PAR,"Glomerulus 19 has t(2) = 8.81, uncorrected p = 0.0127, and glomerulus 36 t(13) = 2.26, p = 0.0414, both with the larger response to 10^-6. The t of 19 is outside tolerance (10.89 to 13.31). With frames 30 to 60 the values are 12.12 and 2.24 and the claim would be reproduced. FDR within the comparison gives p = 0.24 and 0.39, over all comparisons 0.45 and 0.53. "+WQ,["Assumed that the stimulus period is frames 31 to 60, as the deposit's README defines it. The paper says only that responses were averaged over the 3 s stimulus period (Results, Projection neuron responses, paragraph 1). Frames 30 to 60 match the printed t values better, but the README places frame 30 in the prestimulus interval, and a window chosen for its match would not test the claim.",FDR],m=[8.81,2.26],assumed=True)
a('fig3a-glomerulus-28-not-significant',REP,"Mean 1.77% at 10^-6 and 0.70% at 10^-3, t(13) = 1.44, uncorrected p = 0.173 (printed 1.5 and 0.17). The differences range from -5.4 to 6.7% over bees.",[WIN])
a('fig3b-iaa-glomeruli-also-geosmin',REP,"Both readings select glomeruli 28 and 36 (mean 11.99% each to IAA). Both are in the list for Geo 10^-6 and respond to it with 1.77 and 2.55%, above zero in 11 of 14 bees each. Glomeruli 17 (-0.85%, p = 0.006) and 23 (-1.23%, p = 0.047) go below zero with IAA and are not in the list.",[WIN])
a('fig3b-geo6-changes-iaa-response',REP,"Glomerulus 49 has t(13) = -2.56, uncorrected p = 0.024, and glomerulus 52 t(6) = -3.15, p = 0.020, with the larger response to the mixture. FDR within the comparison gives 0.22 for both, over all comparisons 0.45. The neighbouring windows stay within tolerance.",[WIN,FDR],m=[2.56,3.15])
a('fig3b-glomerulus-19-not-significant',REP,"Identified in 3 bees (5, 8 and 13); mean difference -2.75%, the largest of the 19 glomeruli, t(2) = -2.50, uncorrected p = 0.129.",[WIN],m=3)
a('fig3b-geo3-changes-iaa-response',REP,"Glomerulus 43 has t(3) = -3.41, uncorrected p = 0.042, and glomeruli 49 and 52 have p = 0.50 and 0.86. With frames 30 to 60 its t is 3.65, just outside the tolerance (2.97 to 3.63), which would be partially reproduced. FDR within the comparison gives p = 0.72, over all comparisons 0.53. The file has glomerulus 43 in 4 bees, the printed t(6) implies 7. "+WQ,["Assumed that the stimulus period is frames 31 to 60, as the deposit's README defines it; the paper does not say which frames were averaged.",FDR,"4 bees, where the paper's degrees of freedom give 7."],m=3.41,assumed=True)
a('fig3b-glomerulus-52-between-mixtures',REP,"t(6) = 3.19, uncorrected p = 0.019, with the larger response to the mixture with Geo 10^-6. FDR within the comparison gives p = 0.36, over all comparisons 0.45. The neighbouring windows stay within tolerance.",[WIN,FDR],m=3.19)
a('fig3b-mixture-is-sum',REP,"No glomerulus differs from the sum for either mixture. The smallest p is 0.122 uncorrected, 0.60 with FDR within a mixture and 0.85 over both. Over the 19 glomeruli the mixtures correlate with the sum at 0.993 and 0.994. The largest mean difference is -1.76% (glomerulus 36, Geo 10^-6). The test is weak for glomeruli seen in 3 to 7 bees.",["The paper names no test for the interaction; the paired t-test of the Methods is used, as the criterion says.",WIN])
a('fig3c-stereotyped-across-bees',REP,"Median correlation 0.720 over 91 pairs of bees (0.01 to 0.97, above 0.5 in 90%); glomeruli 36 (12.8%) and 28 (12.4%) are the strongest. Without these two the median correlation is 0.071, so the similarity rests on them.",["The paper gives no measure; the correlation and its bound are the claims file's.",WIN])
a('fig4d-model-geosmin-nonmonotonic',REP,"Met in ten of ten runs. The Geosmin response peaks at 1.8e-06 or 3.2e-06 (11.5 to 13.1 Hz) and at 10^-3 is 4 to 10% of the peak; m is -2.78 to -3.21, for IAA -0.21 to -0.27. IAA falls from 221 to 227 Hz at its maximum to 202 to 205 Hz at 10^-1. The window of figure3.ipynb gives the same outcome in all runs. The outcome is the same for every seed.",[MODEL,TRIAL,NOISE,"The SDF is computed from spike counts in 5 ms bins, a standard choice.","The lower limit of k2 for the random odours is the code's 0.003 kHz; the Methods give 0.0028."],O)
a('figs6-monotonicity-width-correlation',REP,"With the strongest glomerulus and sigma, the first combination, mean R over ten runs is -0.844 for the maximal SDF (-0.873 to -0.809) and -0.900 for the averaged SDF (-0.917 to -0.873). Four other combinations are also within tolerance for both; the mean over all glomeruli with the profile's standard deviation is not (-0.697 for the averaged SDF). Every R is negative with p < 0.05 in every run. Without Geosmin the first combination gives -0.692 and -0.688. The code's own reading gives -0.823 and -0.829, against 0.775 and 0.783 printed in figure3.ipynb with the opposite sign.",[MODEL,TRIAL,NOISE,"The paper leaves the glomerulus and the measure of width open; all readings of the claims file are run, with two for the average across all glomeruli."],O,[-0.844,-0.900])
a('figs3-breadth-decisive',REP,"Under all five seeds m is lower at sigma 10 than at sigma 1, and the largest response at sigma 100 is below that at sigma 1, in nine of nine combinations. The mean m ranges over 2.97 to 3.03 across breadths up to sigma 10, 0.23 to 0.26 across sensitivities and 0.51 to 0.55 across activations. The outcome is the same for every seed and for the window of figure3.ipynb.",[MODEL,TRIAL,NOISE],S)
a('fig4b-model-orn-mixture-suppression',REP,"In ten of ten runs, under both values of k2, all four mixtures at IAA 10^-1 are below the additive sum and Geosmin alone rises. With k2 0.003 kHz the ratios to the sum are 0.994, 0.960, 0.880 and 0.762 (Geo 10^-6, 0.9934 to 0.9953 over runs), with 0.03 kHz 0.981, 0.928, 0.863 and 0.814. No mixture falls below IAA alone, so the reduction of the EAG at Geo 10^-5 is not in the model. Resetting the receptors at the end of the odour changes the ratios by less than 0.002.",[MODEL,NOISE,"Receptors decay after the odour, as in the Methods' equations; the published counts fit a reset at that moment, shown as a variant."],S)
a('figs7-overlap-sets-interaction',REP,"With k2 0.003 kHz all parts hold under all five seeds. The mixture with Geo 10^-3 is at 0.58 and 0.60 of IAA alone at distances 5 and 10, and at 1.42 and 1.43 at 50 and 80; its ratio to the additive sum goes from 0.41 at 5 to 1.00 at 80. With k2 0.03 kHz the mixture is above IAA alone at every distance (2.66 or more) and the claim would not hold in full. The outcome is the same for every seed.",[MODEL,NOISE,"The claim is reproduced under one of the criterion's two readings of k2, the value of the Methods and the code."],S)
a('fig4e-model-patterns-like-imaging',PAR,"Parts (i) and (ii) hold in ten of ten runs. The largest response to Geosmin at 10^-3 is 12 to 16% of that at 10^-6, and the IAA patterns with and without Geosmin 10^-6 correlate at 1.00. Part (iii) holds in none. With Geosmin 10^-3 the strongest tenth of the glomeruli lose 36 to 45 Hz on average, and the other responding ones change by -1.9 to +0.2 Hz. The five strongest gain 2.7 to 12.5 Hz, so a narrower sharpening is present, and part (iii) depends on the claims file's choice of a tenth. The outcome is the same for every seed.",[MODEL,TRIAL,NOISE,"The two mixtures are run on the network of the 100-odour run; experiment2.py draws new connections."],O)
f=[]
def F(kind,st,sev=None,cell=None,about=None,nb=D):
    r={'kind':kind}
    if about:r['about']=about
    if sev:r['severity']=sev
    r['statement']=st
    if cell:r['notebook'],r['output']=nb,cell
    f.append(r)
F('selection_undocumented',"The stinging file has 324 dyads, the paper 288 (48 per group). The 36 extra ones are from 14, 17, 18 and 19 August 2020, when only the control, IAA and IAA + Geo 10^-6 groups were tested. Neither the file, the README nor the paper marks or explains them. Without them the frequencies are the paper's; with them the control is at 13.0% in place of 14.6%, and IAA + Geo 10^-6 at 20.6% in place of 25.0%.",'minor','finding-extra-dyads','data')
F('other',"Glomerulus 43 is in 4 bees (5, 9, 11, 14), while the paper's test for it has t(6), so 7 bees. A glomerulus 27, which is not among the 19 the paper names, is in 4 bees (6, 9, 11, 13). Neither is explained, and the data cannot show whether labels or the paper's numbers are wrong.",'major','finding-glomerulus-43','data')
F('data_missing',"The imaging file lacks the response of bee 13, glomerulus 27, to Geo 10^-6. It has 1719 rows, and the README says 1720.",'minor','finding-missing-trace')
F('metadata_error',"The README says the imaging curves cover 1 s before, during and after the stimulus; 91 frames at about 10 Hz are 3 s each, as in the Methods. It codes Response as 1, 2 and 2 where the file has 1, 0 and -1, names the mixtures IAA-Glo where the file has IAA-Geo6 and IAA-Geo3, and counts 325 dyads where the file has 324.",'minor','finding-readme')
F('other',"The EAG amplitudes are rounded to three significant digits. For IAA 10^-1 with and without Geo 10^-5 three bees (2, 6, 22) are then equal, so the paper's count of 18 of 24 bees with a reduced response can only be bounded (16 to 19).",'minor','finding-eag-rounding','data')
F('data_missing',"Only averages over the ten repetitions are deposited for the EAG and the imaging, without the recorded traces of the EAG, the single trials, or the side of each antenna (14 left and 10 right in the Methods).",'minor')
F('methods_unavailable',"The paper does not say which frames the 3 s stimulus average covers. With the README's frames 31 to 60 glomerulus 19 has t = 8.81 for Geo 10^-6 against 10^-3, with frames 30 to 60 it has 12.12, the printed value being 12.1. Question to the authors. Which frames were averaged?")
F('methods_unavailable',"The family of the FDR correction of the imaging tests is not stated. Over the 19 glomeruli of a comparison, or over all comparisons, none of the differences called significant is (smallest corrected p 0.22). Question to the authors. Over which tests was the correction made?")
F('methods_unavailable',"The paper gives no threshold for calling a glomerulus responding, and no definition of tonic and phasic. Question to the authors. How were the ten glomeruli responding to Geo 10^-6, and the up to 4 responding to each floral odour, selected?")
F('methods_unavailable',"The paper does not say how the expected additive response of Supplementary Fig. 1f treats the solvent response. Question to the authors. Is it (IAA + Geo) / IAA, as its values suggest?")
F('paper_inconsistency',"The Methods give 288 bees in the stinging assay, 48 bees per group; the Figure 1 legend gives 48 dyads per group. The file, with one row per dyad, supports 48 dyads per group, so 576 bees.")
F('paper_inconsistency',"Stinging with IAA + Geo 10^-3 is 40% in the Results and 21 of 48, 43.8%, in the file and in Figure 1b as read in the claims file.")
F('paper_inconsistency',"The activation rate k2 of the model's Geosmin is 0.003 kHz in the Methods and the code and 0.03 kHz in the Results, where the ratio to IAA is called roughly 1 to 3. The suppression of Supplementary Fig. 7 at small distances appears here only with 0.003 kHz.")
F('code_mismatch',"The receptor neuron counts printed in figure2.ipynb are 1.5 to 3.3% below those of the Methods' equations when an odour is present, and agree within 1% if all receptors are set to unbound when the odour stops. ALsim.py changes odours with push_state_to_device for the whole receptor population without pulling its state first, which has this effect on a GPU. The published run probably lacked the receptors' decay after the odour. No conclusion tested here depends on it.")
F('code_mismatch',"The averaging window in figure3.ipynb (indices 3000 to 6000 of an array that starts 600 ms before the trial) runs from 0.6 s before to 2.4 s after odour onset, while the legends say the average is over the odour. The conclusions tested here hold with both windows.")
r={'schema_version':3,'id':'scarano-2023-01','datasets':[{'archive':'figshare','id':'22312216','version':'1','doi':'10.25377/sussex.22312216.v1','relation':'primary'}],
'paper':'doi:10.1038/s41598-023-30796-5','date':__import__('datetime').date(2026,12,26),'entry':'scarano-2023',
'provenance':{'kind':'agent','accountable':{'name':'CatalystNeuro'},'agent':{'harness':'Claude Code','model':'claude-opus-5-6','protocol':'pilot-20'},'runner':{'platform':'GitHub Actions','url':'https://github.com/encorescience/encore-registry/actions/runs/51902138332'}},
'inputs':[{'what':"The antennal lobe model of the paper (equations, parameters, odours, stimuli), rewritten in alsim.py, and the 15 receptor neuron spike counts and two correlations printed in its notebooks figure2.ipynb and figure3.ipynb, used as reference values.",'source':'https://github.com/tnowotny/bee_al_2021 at commit c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8'}],'outcomes':o,'findings':f}
class Dm(yaml.SafeDumper):
    def increase_indent(s,flow=False,indentless=False):return super().increase_indent(flow,indentless)
open('attempts/scarano-2023-01.yaml','w').write(yaml.dump(r,Dumper=Dm,sort_keys=False,width=100,allow_unicode=True))
ids=[c['id'] for c in yaml.safe_load(open('claims/scarano-2023.yaml'))['claims']];print(len(ids),set(ids)^{x['claim'] for x in o})
E
python $TMPDIR/rec.py; timeout 80 python tools/entry.py check entries/scarano-2023; grep -nE "—|\brather\b" attempts/scarano-2023-01.yaml entries/scarano-2023/*.md entries/scarano-2023/*.py entries/scarano-2023/entry.yaml entries/scarano-2023/*.ipynb | cut -c1-150; grep -n "^ *[a-z_]*: '\|^ *- '" attempts/scarano-2023-01.yaml | cut -c1-120; git status --short
```

```
Installed kernelspec registry-scarano-2023 in executed/scarano-2023/.venv/share/jupyter/kernels/registry-scarano-2023
pass  data_scarano_2023.ipynb  (30 s)
pass  model_odours_scarano_2023.ipynb  (1770 s)
pass  model_scans_scarano_2023.ipynb  (1081 s)
total 788
drwxr-xr-x 3 runner runner   4096 Dec 26 08:47 .
drwxr-xr-x 3 runner runner   4096 Dec 26 07:59 ..
-rw-r--r-- 1 runner runner    659 Dec 26 08:47 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 26 07:59 .venv
-rw-r--r-- 1 runner runner 293728 Dec 26 08:00 data_scarano_2023.ipynb
-rw-r--r-- 1 runner runner 188696 Dec 26 08:29 model_odours_scarano_2023.ipynb
-rw-r--r-- 1 runner runner 298169 Dec 26 08:47 model_scans_scarano_2023.ipynb
-rw-r--r-- 1 runner runner    387 Dec 26 08:47 result.json
Sat Dec 26 08:47:48 UTC 2026
```

```
32 set()
0 error(s)
5:  id: '22312216'
6:  version: '1'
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
?? attempts/scarano-2023-01.yaml
?? entries/scarano-2023/
?? scripts
```

**Agent calls Bash**

```bash
cat > $TMPDIR/df.py <<'E'
import nbformat,re,os,difflib
t=os.environ['TMPDIR']
for f,o in (('data','d'),('model_odours','M1'),('model_scans','M2')):
    nb=nbformat.read(f'executed/scarano-2023/{f}_scarano_2023.ipynb',4)
    a=[l.rstrip() for c in nb.cells if c.cell_type=='code' for x in c.outputs for l in x.get('text','').splitlines() if x.output_type=='stream']
    b=[l.rstrip() for l in open(f'{t}/{o}.out').read().splitlines() if not l.startswith('=====')]
    d=[l for l in difflib.unified_diff(b,a,lineterm='',n=0) if l[:1] in '+-' and l[:3] not in('+++','---')]
    print(f,len(a),'lines; differing:',len(d));print('\n'.join(x[:170] for x in d if 'min' not in x)[:1500])
    print([x.output_type for c in nb.cells if c.cell_type=='code' for x in c.outputs if x.output_type=='error' or x.get('name')=='stderr'])
nb=nbformat.read('executed/scarano-2023/model_odours_scarano_2023.ipynb',4)
import numpy as np
for c in nb.cells:
    if 'published/ours' in str(c.get('outputs')):
        for l in c.outputs[0].text.splitlines():
            q=l.split()
            if len(q)==8: print(q[3:], 'ours/pub-1: %.2f%%, reset %.2f%%'%(100*(float(q[4])/float(q[3])-1),100*(float(q[6])/float(q[3])-1)))
E
python $TMPDIR/df.py; date -u; sed -n 596,632p tools/entry.py
```

```
data 359 lines; differing: 0

[]
model_odours 86 lines; differing: 20

[]
model_scans 93 lines; differing: 10

[]
Traceback (most recent call last):
  File "/tmp/claude-1001/df.py", line 11, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
Sat Dec 26 08:48:20 UTC 2026
def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; mkdir -p $TMPDIR/bk && cp -r entries/scarano-2023 $TMPDIR/bk/entry && cp executed/scarano-2023/*.ipynb executed/scarano-2023/*.json executed/scarano-2023/.clean-run.json $TMPDIR/bk/
python - <<'E'
p='entries/scarano-2023/model_odours_scarano_2023.ipynb';s=open(p).read()
a="With the Methods' equations the count without odour matches the published one, and the counts with odour are 1.5 to\\n"
b='3.3% higher than published. They agree'
i=s.index("the counts with odour are 1.5 to");print(repr(s[i-90:i+90]))
s=s.replace("and the counts with odour are 1.5 to","and the published counts with odour are 1.5 to").replace("3.3% higher than published. They agree","3.3% lower than ours. They agree")
open(p,'w').write(s)
E
git diff --no-index --stat $TMPDIR/bk/entry entries/scarano-2023; timeout 60 python tools/entry.py check entries/scarano-2023 && timeout 3900 python tools/entry.py all entries/scarano-2023 2>&1 | tail -5; date -u
```

```
Sat Dec 26 08:48:32 UTC 2026
'[\n    "With the Methods\' equations the count without odour matches the published one, and the counts with odour are 1.5 to\\n",\n    "3.3% higher than published. They agree to within'
 .../bk/entry => entries/scarano-2023}/model_odours_scarano_2023.ipynb | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
0 error(s)
Installed kernelspec registry-scarano-2023 in executed/scarano-2023/.venv/share/jupyter/kernels/registry-scarano-2023
0 error(s)
pass  data_scarano_2023.ipynb  (31 s)
pass  model_odours_scarano_2023.ipynb  (1733 s)
pass  model_scans_scarano_2023.ipynb  (1058 s)
Sat Dec 26 09:35:55 UTC 2026
```

**Agent calls Bash**

```bash
sed -i '/^import numpy as np/,$d' $TMPDIR/df.py; python $TMPDIR/df.py; timeout 100 python tools/entry.py handover entries/scarano-2023; ls executed/scarano-2023/handover; timeout 60 python tools/entry.py check entries/scarano-2023; git status --short; ls -la scripts .idea .vscode | head; git status --short --ignored entries | head; date -u
```

```
data 359 lines; differing: 0

[]
model_odours 86 lines; differing: 20

[]
model_scans 93 lines; differing: 10

[]
wrote executed/scarano-2023/handover
alsim.py
bees.py
data_scarano_2023.ipynb
model_odours_scarano_2023.ipynb
model_scans_scarano_2023.ipynb
scarano-2023.yaml
0 error(s)
?? .bash_profile
?? .bashrc
?? .gitconfig
[... 16 more lines not kept]
```

**Agent**

The attempt on scarano-2023 is finished: 32 claims tested, 27 reproduced, 5 partially reproduced, none blocked. The entry passes `check`, all three notebooks ran from a clean environment, and the handover package is built. I have not verified my own work or committed anything.

## 1. Outcomes

"(A)" marks an outcome that rests on a stated assumption.

| Claim | Outcome | Main result |
|---|---|---|
| fig1b-iaa-increases-stinging | reproduced (A) | 14.6% to 50.0% |
| fig1b-geosmin-alone-no-effect | reproduced | 10.4% and 14.6% against 14.6% |
| fig1b-low-geosmin-suppresses-iaa-stinging | reproduced (A) | 25.0%, corrected p = 0.026 |
| fig1b-low-geosmin-mixture-like-control | reproduced | p = 0.27 |
| fig1b-high-geosmin-no-suppression | reproduced | 43.8%, p = 0.60 |
| fig1b-high-geosmin-above-control | reproduced | p = 0.005 |
| fig2b-geosmin-dose-response | reproduced | p = 0.0015 or less |
| fig2b-low-geosmin-not-detected | reproduced | p = 1 |
| fig2c-iaa3-mixtures-increase | reproduced | p = 0.009 or less |
| fig2c-iaa3-geo6-not-significant | reproduced | mean 0.944, p = 0.94 |
| fig2d-geo5-reduces-iaa-response | reproduced | mean 0.971, p = 0.014 |
| figs1c-most-bees-reduced | **partial** | 16 of 24 bees plus 3 rounding ties; the paper has 18 |
| fig2d-geo6-geo4-not-significant | reproduced | only 10^-3 is significant |
| figs1f-mixture-below-sum | reproduced (A) | below the sum at 4 of 4 concentrations |
| fig3a-geosmin-low-response-map | reproduced | 10 of 10 under reading (b), 8 of 10 under (a) |
| fig3a-geosmin-broader-than-floral | **partial** | 14 glomeruli against 6, 6 and 4; the claim allows at most 4 |
| fig3a-geosmin-high-response-vanishes | **partial** | ratio 0.44, but smaller in only 6 of 10 |
| fig3a-glomeruli-19-36-geosmin-concentration | **partial** (A) | t = 8.81 (printed 12.1) and 2.26 |
| fig3a-glomerulus-28-not-significant | reproduced | p = 0.17 |
| fig3b-iaa-glomeruli-also-geosmin | reproduced | glomeruli 28 and 36 |
| fig3b-geo6-changes-iaa-response | reproduced | t = 2.56 and 3.15 |
| fig3b-glomerulus-19-not-significant | reproduced | 3 bees, p = 0.13 |
| fig3b-geo3-changes-iaa-response | reproduced (A) | t = 3.41 |
| fig3b-glomerulus-52-between-mixtures | reproduced | t = 3.19 |
| fig3b-mixture-is-sum | reproduced | smallest uncorrected p = 0.12 |
| fig3c-stereotyped-across-bees | reproduced | median r = 0.72; 0.07 without glomeruli 28 and 36 |
| fig4d-model-geosmin-nonmonotonic | reproduced | 10 of 10 runs |
| figs6-monotonicity-width-correlation | reproduced | R = -0.844 and -0.900 |
| figs3-breadth-decisive | reproduced | 9 of 9 combinations, 5 of 5 seeds |
| fig4b-model-orn-mixture-suppression | reproduced | 10 of 10 runs |
| figs7-overlap-sets-interaction | reproduced | with k2 = 0.003 kHz only |
| fig4e-model-patterns-like-imaging | **partial** | the sharpening part fails in every run |

No outcome depends on the random seed.

## 2. Findings, assumptions and questions

**Dataset** (one major finding, the rest minor)
- **Glomerulus 43 (major):** it is in 4 bees where the paper's test implies 7. An unexplained glomerulus 27 is also in 4 bees.
- **Extra dyads:** the stinging file has 36 unmarked dyads beyond the paper's 288, all from four days in August 2020.
- **Smaller problems:**
  - one imaging trace is missing;
  - the README has errors in the period lengths, the `Response` codes and the counts;
  - rounding of the EAG values creates the three ties above;
  - only averages are deposited.

**Paper and code**
- None of the imaging differences called significant survives a false discovery rate (FDR) correction over the 19 glomeruli.
- The paper gives two values for k2 of "Geosmin", 0.003 and 0.03 kHz.
- The spike counts printed in the authors' notebook match mine within 1% only if the receptors reset when the odour stops. The authors' code would do this on a GPU, but the Methods do not describe it.

**Assumptions**
- The paper's sample is the 288 dyads from days when all six groups were tested.
- The imaging stimulus is frames 31 to 60, as the README says.
- The additive expectation is (IAA + Geo) / IAA.

**Questions for the paper's authors**
- Which dyads were used, and why were the 36 left out?
- Which frames were averaged? Frames 30 to 60 give t = 12.12 for glomerulus 19, against the printed 12.1. I did not adopt that window just because it matches.
- Over which tests was the FDR correction made?
- What threshold counts as a response?
- How does the additive line treat the solvent response?

I asked a reader nothing.

## 3. Protocol points

1. **`entry.py check` can hang.** Its long-literal pattern stalled for an hour on a list of 15 six-digit numbers. I wrote the list as a parsed string and left the tool alone; the pattern should be fixed.
2. **Rewriting the paper's code is not covered.** PyGeNN 4 is not on PyPI, so it cannot be locked. I rewrote the model in numba, checked it against the authors' printed counts, and recorded this as a deviation.
3. **Two rules on readings conflict.** One says a claim is reproduced if any reading matches; the other says to adopt one reading as an assumption. I used the first only for readings the criterion names.
4. **Seed rules overlap.** The protocol asks for five seeds, while some criteria ask for ten runs. I used ten where the criterion says so.
5. **Values tied by rounding have no rule.** I called figs1c partial and gave the possible range, 16 to 19.
6. **Any text edit forces a full rerun.** Fixing one sentence cost 47 minutes. Hashing only the code cells would avoid this.
7. **Shared model runs.** Three claims use the same runs, so I took the seed from the claim that defines them (fig4d).

## 4. Runtime and failures

- **Final clean run:** 31 s, 29 min and 18 min for the three notebooks. Its results are identical to those I wrote the conclusions from.
- **Failures:** only the hung check, which cost one hour.
- **Before committing:** `git status` lists sandbox placeholders such as `.bashrc`, `.idea` and `scripts`, which are not mine. Only `attempts/scarano-2023-01.yaml` and `entries/scarano-2023/` should be staged.

## End of run

60 turns, 241 minutes, $8.97 at API prices, result: success.
