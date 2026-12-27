# scarano-2023 · author-revise-2 · run 51964841994

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -la entries/scarano-2023 paper transcripts/scarano-2023 questions; cat transcripts/scarano-2023/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/524fb123-a68c-492e-ba7f-cd84427b4791/tool-results/bbenr9vl0.txt

Preview (first 2KB):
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
[... 19 more lines not kept]
```

```
Sat Dec 26 15:16:59 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
[... 445 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,330p docs/protocol.md
```

```
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,760p docs/protocol.md
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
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
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep scarano; wc attempts/scarano*; cat entries/scarano-2023/README.md entries/scarano-2023/entry.yaml questions/scarano-2023.yaml questions/README.md; cat transcripts/scarano-2023/author-revise-1-report.md
```

```
scarano-2023-01.yaml
  812  7815 50938 attempts/scarano-2023-01.yaml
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
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,430p attempts/scarano-2023-01.yaml
```

```
schema_version: 3
id: scarano-2023-01
datasets:
- archive: figshare
  id: '22312216'
  version: '1'
  doi: 10.25377/sussex.22312216.v1
  relation: primary
paper: doi:10.1038/s41598-023-30796-5
date: 2026-12-26
entry: scarano-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 410 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 430,812p attempts/scarano-2023-01.yaml
```

```
because PyGeNN 4 has no distribution on PyPI and cannot be locked. Equations, parameters, odours and
    stimuli are the code's. The receptor neurons' counts agree within 1% with those printed in figure2.ipynb
    once the reset described in the findings is included.
  - Noise is read from a table of 2**20 normal numbers at a random place in each step, and neurons are
    in single precision; numbers drawn one by one give the same responses.
  - Receptors decay after the odour, as in the Methods' equations; the published counts fit a reset at
    that moment, shown as a variant.
- claim: figs7-overlap-sets-interaction
  outcome: reproduced
  notebook: model_scans_scarano_2023.ipynb
  output: claim:figs7-overlap-sets-interaction
  notes: With k2 0.003 kHz all parts hold under all five seeds. The mixture with Geo 10^-3 is at 0.58
    and 0.60 of IAA alone at distances 5 and 10, and at 1.42 and 1.43 at 50 and 80; its ratio to the additive
    sum goes from 0.41 at 5 to 1.00 at 80. With k2 0.03 kHz the mixture is above IAA alone at every distance
    (2.66 or more) and the claim would not hold in full. The outcome is the same for every seed.
  deviations:
  - The model is a numba rewrite of the paper's code (github.com/tnowotny/bee_al_2021 at commit c07d766),
    because PyGeNN 4 has no distribution on PyPI and cannot be locked. Equations, parameters, odours and
    stimuli are the code's. The receptor neurons' counts agree within 1% with those printed in figure2.ipynb
    once the reset described in the findings is included.
[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/scarano-2023 executed/scarano-2023/*; cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
rng=None
if len(sys.argv)>2: a,b=map(int,sys.argv[2].split('-')); rng=range(a,b+1)
for i,c in enumerate(nb['cells']):
    if rng and i not in rng: continue
    print(f"=== {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))
        print('--- out:',t[:6000])
E
python3 $TMPDIR/dump.py entries/scarano-2023/data_scarano_2023.ipynb > $TMPDIR/data.txt; wc $TMPDIR/data.txt; cat entries/scarano-2023/bees.py
```

```
-rw-r--r-- 1 runner runner 300025 Dec 26 13:18 executed/scarano-2023/data_scarano_2023.ipynb
-rw-r--r-- 1 runner runner 197359 Dec 26 14:09 executed/scarano-2023/model_odours_scarano_2023.ipynb
-rw-r--r-- 1 runner runner 298171 Dec 26 14:39 executed/scarano-2023/model_scans_scarano_2023.ipynb
-rw-r--r-- 1 runner runner    387 Dec 26 14:39 executed/scarano-2023/result.json

executed/scarano-2023:
total 804
drwxr-xr-x 3 runner runner   4096 Dec 26 14:39 .
drwxr-xr-x 3 runner runner   4096 Dec 26 15:16 ..
-rw-r--r-- 1 runner runner    659 Dec 26 14:39 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 26 13:17 .venv
-rw-r--r-- 1 runner runner 300025 Dec 26 13:18 data_scarano_2023.ipynb
-rw-r--r-- 1 runner runner 197359 Dec 26 14:09 model_odours_scarano_2023.ipynb
-rw-r--r-- 1 runner runner 298171 Dec 26 14:39 model_scans_scarano_2023.ipynb
-rw-r--r-- 1 runner runner    387 Dec 26 14:39 result.json
  733  6424 46857 /tmp/claude-1001/data.txt
"""Loading and measures for Figshare 22312216 (Scarano et al. 2023): stinging assay, EAG, calcium imaging.

Where each parameter comes from:
- stinging model (odour group fixed; hive and dummy random; pairwise comparisons; Benjamini-Hochberg):
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p $TMPDIR/data.txt
```

```
=== 0 markdown c00 
# Reproducing Scarano et al. (2023): stinging, antennae and calcium imaging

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
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,733p $TMPDIR/data.txt
```

```
print(f"ANOVA with Bonferroni on {name}: Geo 10^-5 t = {t[1]:.2f}, p = {p[1]:.2g}")
print("Geo 10^-5 against MO without any correction, amplitudes: paired t p =", round(stats.ttest_rel(eag[:, 0, 2], eag[:, 0, 0]).pvalue, 2),
      "; Wilcoxon p =", round(stats.wilcoxon(eag[:, 0, 2], eag[:, 0, 0]).pvalue, 2))
=== 40 markdown c39 
**Result: reproduced.** Neither Geo 10^-6 nor Geo 10^-5 differs from MO (Dunn p = 1 for both, under both readings).
The mean normalized response is 1.02 and 1.47 under (a). The repeated-measures ANOVA with Bonferroni comparisons does
not find 10^-5 significant either (p = 1), although Supplementary Fig. 1a marks it with two stars. Leaving out the bee
with the negative divisor, or using normalized values, does not change that (p = 1 each), and uncorrected tests on the
amplitudes give p = 0.26 and 0.22. The stars are not explained by the deposited amplitudes.
=== 41 markdown c40 
### fig2c-iaa3-mixtures-increase

> With isoamyl acetate at 10^-3, adding geosmin at 10^-4 or 10^-3 increases the antenna's response above isoamyl
> acetate alone.
=== 42 code c41 ['claim:fig2c-iaa3-mixtures-increase']
p3, mean3 = eag_report(eag_norm(1), "IAA 10^-3")
print("bees above IAA alone:", (eag[:, 1, 1:] > eag[:, 1, :1]).sum(0), "of 24")
anova_report(1)
=== 43 markdown c42 
**Result: reproduced.** With IAA 10^-3 both mixtures are above IAA alone: mean 1.30 with Geo 10^-4 (Dunn p = 0.0089)
[... 384 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/scarano-2023/model_odours_scarano_2023.ipynb
```

```
<persisted-output>
Output too large (30.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/524fb123-a68c-492e-ba7f-cd84427b4791/tool-results/b3utmkbrp.txt

Preview (first 2KB):
=== 0 markdown c00 
# Reproducing Scarano et al. (2023): the model's responses to 100 odours

**Paper.** Scarano et al. (2023), *Scientific Reports* 13, 3851,
[doi:10.1038/s41598-023-30796-5](https://doi.org/10.1038/s41598-023-30796-5). The claims file was written from the
version of record (PMC9995521), its figures, and Supplementary Information 1.

**Dataset and input.** [FIGSHARE:22312216](https://doi.org/10.25377/sussex.22312216.v1), version 1 (the only one), holds
no model data, so these claims are `data: elsewhere`: they are tested by rerunning the model of the paper's code,
[tnowotny/bee_al_2021](https://github.com/tnowotny/bee_al_2021/tree/c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8) at commit
c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8.

**How it is rerun.** The code needs PyGeNN 4, which has no distribution on PyPI and so cannot be locked here.
`alsim.py` is a rewrite of the same equations, parameters, odours and stimuli in numba. Its docstring lists what differs.

Seeds come from the claim ids, as printed below.
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/scarano-2023/model_scans_scarano_2023.ipynb; cat executed/scarano-2023/result.json executed/scarano-2023/.clean-run.json
```

```
=== 0 markdown c00 
# Reproducing Scarano et al. (2023): breadth scan and receptor neurons of the model

**Paper.** Scarano et al. (2023), *Scientific Reports* 13, 3851,
[doi:10.1038/s41598-023-30796-5](https://doi.org/10.1038/s41598-023-30796-5). The claims file was written from the
version of record (PMC9995521), its figures, and Supplementary Information 1.

**Dataset and input.** [FIGSHARE:22312216](https://doi.org/10.25377/sussex.22312216.v1), version 1 (the only one), holds
no model data, so these claims are `data: elsewhere`: they are tested by rerunning the model of the paper's code,
[tnowotny/bee_al_2021](https://github.com/tnowotny/bee_al_2021/tree/c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8) at commit
c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8.

**How it is rerun.** The code needs PyGeNN 4, which has no distribution on PyPI and so cannot be locked here.
`alsim.py` is a rewrite of the same equations, parameters, odours and stimuli in numba. Its docstring lists what differs.

Seeds are the seed of each claim plus 0, 1000 and so on.

| Claim | Data | Status |
|---|---|---|
| figs3-breadth-decisive | elsewhere (code) | tested |
[... 320 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/scarano-2023/alsim.py; nproc; cat tools/entry.py | grep -n "timeout\|concurr\|parallel\|minutes" | head -40; git status --short | head
```

```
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
[... 319 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/scarano-2023/model_odours_scarano_2023.ipynb 2-20
```

```
=== 2 markdown c02 
## Data check

The dataset holds nothing for these claims. What is checked here is the simulator, against the receptor
neurons' spike counts that the authors' `figure2.ipynb` keeps as printed output (their run of 2021-07-22, 12 s
per stimulus).
=== 3 code c03 ['sanity']
print(f"dataset: figshare {bees.ARTICLE} version {bees.VERSION}, files {list(bees.FILES)}: no model output among them")
print("model: ", alsim.NGLO, "receptor types;", alsim.NGLO * alsim.NORN, "receptor neurons;", alsim.NGLO * alsim.NPN, "PNs;", alsim.NGLO * alsim.NLN, "LNs; step", alsim.DT, "ms")
# printed by cell 3 of figure2.ipynb
PUBLISHED = np.array("83216 144112 254221 340900 404591 257657 317778 412115 440051 431569 731784 787936 866209 870700 803377".split(), dtype=int)
check = zlib.crc32(b"scarano-2023/fig4b-model-orn-mixture-suppression")
sim = {r: np.array([alsim.experiment3(np.random.default_rng(check + 1000 * k), reset=r) for k in range(5)]) for r in (False, True)}
print(pd.DataFrame({"IAA": [a for a, _ in alsim.EAG_STIMULI], "Geo": [g for _, g in alsim.EAG_STIMULI], "published": PUBLISHED,
                    "as in the Methods": sim[False].mean(0).round(), "published/ours": PUBLISHED / sim[False].mean(0),
                    "with reset": sim[True].mean(0).round(), "published/ours ": PUBLISHED / sim[True].mean(0)}).to_string(
    formatters={k: "{:g}".format for k in ("IAA", "Geo")} | {k: "{:.3f}".format for k in ("published/ours", "published/ours ")}))
--- out: dataset: figshare 22312216 version 1, files ['Bee_Aggression_Behaviour.csv', 'Bee_EAG_Data.csv', 'Bee_AL_Calcium_imaging.csv', 'README.txt']: no model output among them
model:  160 receptor types; 9600 receptor neurons; 800 PNs; 4000 LNs; step 0.2 ms

[... 377 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "fig4e" -B2 -A45 claims/scarano-2023.yaml | head -110; grep -n -i "sharpen\|glomeruli strongly" paper/*.txt; grep -rl "round: 2\|proposed:" attempts | head -3; grep -n '"findings"' -A45 schemas/*attempt*.json | head -120; for f in $(ls attempts | head -60); do python3 - <<E
import yaml
d=yaml.safe_load(open("attempts/$f"))
v=d.get("verifications") or []
if len(v)>1: print("$f",[k for k in v[1]], v[1].get("reviewed","")[:300])
E
done | tail -4
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; ls executed/scarano-2023/.venv/bin | head -30; cat > $TMPDIR/p.py <<'E'
import sys; sys.path.insert(0,'entries/scarano-2023')
import bees, numpy as np, pandas as pd
s=bees.load_stinging(); print(s.head(3).to_string()); print(s.columns.tolist())
b=s[s.balanced_day]
c=b.groupby(["date","Group"]).size().unstack(fill_value=0).reindex(columns=bees.GROUPS)
print(c.to_string()); print((c.nunique(axis=1)==1).sum(), len(c), c.sum(1).value_counts().to_dict())
print("dup rows",s.duplicated().sum())
t,e=bees.load_eag()
print("identical bees",t.duplicated().sum(),"identical columns",t.T.duplicated().sum(), (t.round(6).T.corr().values-np.eye(24)).max(), (t.corr().values-np.eye(15)).max())
E
executed/scarano-2023/.venv/bin/python $TMPDIR/p.py
```

```
Sat Dec 26 15:17:56 UTC 2026
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
debugpy
debugpy-adapter
f2py
fonttools
idna
ipython
ipython3
jsonschema
jupyter
jupyter-dejavu
[... 55 more lines not kept]
```

**Agent**

The equal per-day split turns out to be true (32 of 32 days), it just wasn't printed. Now I'll edit the notebooks.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json
D='entries/scarano-2023/'
def load(n): return json.load(open(D+n))
def save(n,nb):
    raw=open(D+n).read()
    ind=len(raw.split('\n')[1])-len(raw.split('\n')[1].lstrip())
    open(D+n,'w').write(json.dumps(nb,indent=ind,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
def cell(nb,i): return next(c for c in nb['cells'] if c['id']==i)
def sub(nb,i,old,new):
    c=cell(nb,i); s=''.join(c['source']); assert s.count(old)==1,(i,old,s.count(old))
    c['source']=s.replace(old,new).splitlines(keepends=True)
def app(nb,i,new):
    c=cell(nb,i); c['source']=(''.join(c['source']).rstrip('\n')+'\n'+new).splitlines(keepends=True)

n='data_scarano_2023.ipynb'; nb=load(n)
app(nb,'c03','''print("\\nREPEATS: bees with identical EAG rows:", int(eag_table.duplicated().sum()), "; stimuli with identical EAG columns:", int(eag_table.T.duplicated().sum()))
again = sting[sting.duplicated(keep=False)]
print("stinging rows equal to another row in every column:", len(again), "; per set (day, hive, dummy, group, batch, bees that stung):")
print(again.groupby(["Day", "Hive", "Dummy", "Group", "Batch", "number.sting"]).size().to_string())''')
sub(nb,'c05','No recording is deposited twice. The file','''No imaging trace, no bee's EAG and
no EAG stimulus is deposited twice. A few stinging rows equal another row in every column. The file has no dyad
number, so whether these are two dyads with the same result or one entered twice cannot be told; they are kept,
as the group counts are the paper's 48 with them. The file''')
app(nb,'c06','''per_day = s[s.balanced_day].groupby(["date", "Group"]).size().unstack(fill_value=0)
print("days with all six groups:", len(per_day), "; of these, with the same number of dyads in every group:", int((per_day.nunique(axis=1) == 1).sum()),
      "; dyads per group on a day:", sorted(set(per_day.values.ravel().tolist())))''')
sub(nb,'c56','''.to_string(float_format="%.3g"))''','''.to_string(float_format="%.4g"))''')
sub(nb,'c59','''for w in ((31, 60), (30, 60), (31, 61), (30, 59), (32, 61)):''','''WINS = ((31, 60), (30, 60), (31, 61), (30, 59), (32, 61))
by_window = lambda f: pd.DataFrame({f"frames {a}-{b}": f(a, b) for a, b in WINS}).T    # a result for each window
for w in WINS:''')
app(nb,'c62','''def low_map(a, b):
    x = c[bees.FRAMES[a - 1:b]]
    before = c[bees.FRAMES[:min(30, a - 1)]].max(axis=1)
    mean, peak = x.mean(axis=1), x.max(axis=1)
    fits = {"(a)": [g for g in ten if (mean[g] < 0) == (g in bees.INHIBITED)],
            "(b)": [g for g in ten if (mean[g] < 0 if g in bees.INHIBITED else peak[g] > before[g])]}
    return {**{f"{k} listed sign, of 10": len(v) for k, v in fits.items()}, **{f"{k} not": sorted(set(ten) - set(v)) for k, v in fits.items()}}
print("\\nby averaging window:")
print(by_window(low_map).to_string())''')
app(nb,'c65','''def broader(a, b):
    y = curves[bees.FRAMES[a - 1:b]]
    out = {}
    for k, x in (("(a)", y.mean(axis=1).abs()), ("(b)", y.abs().max(axis=1))):
        x = x.unstack(0).loc[bees.PAPER_GLOMERULI, pure]
        bar = x.loc[ten, "Geo6"].min()
        out |= {f"{k} bar": round(bar, 3), f"{k} Geo6/non/acetoph/3Hex": "/".join(str(int((x[o] >= bar).sum())) for o in pure)}
    return out
print("\\nby averaging window:")
print(by_window(broader).to_string())''')
sub(nb,'c68','''w = bees.responses(img, 30, 60).groupby("Glo_id").mean().loc[ten]
print(f"variant, frames 30-60: ratio {w.Geo3.abs().mean() / w.Geo6.abs().mean():.3f}, smaller in {(w.Geo3.abs() < w.Geo6.abs()).sum()} of 10")
''','''def vanish(a, b):
    w = bees.responses(img, a, b).groupby("Glo_id").mean().loc[ten]
    return {"ratio": round(w.Geo3.abs().mean() / w.Geo6.abs().mean(), 3), "smaller, of 10": int((w.Geo3.abs() < w.Geo6.abs()).sum())}
print("by averaging window:")
print(by_window(vanish).to_string())
''')
app(nb,'c77','''def iaa_sets(a, b):
    r = bees.responses(img, a, b)
    t = bees.paired(r.IAA)
    two, above = t.mean_diff.nlargest(2).index.tolist(), t.index[(t.p_raw < 0.05) & (t.mean_diff > 0)].tolist()
    m = r.Geo6.groupby("Glo_id").mean()
    return {"(a) two largest": two, "(b) above zero": above, "all listed": set(two + above) <= set(ten),
            "mean response to Geo 10^-6": {g: round(float(m[g]), 2) for g in sorted(set(two + above))}}
print("\\nby averaging window:")
print(by_window(iaa_sets).to_string())''')
app(nb,'c92','''def interaction(a, b):
    r = bees.responses(img, a, b)
    p = [bees.paired(r[m] - r.IAA - r[g]).p_raw for m, g in (("IAA-Geo6", "Geo6"), ("IAA-Geo3", "Geo3"))]
    q = pd.concat(p)
    return {"smallest p": round(q.min(), 3), "tests with p < 0.05": int((q < 0.05).sum()), "smallest FDR p within a mixture": round(min(bees.bh(x).min() for x in p), 3),
            "over both": round(bees.bh(q).min(), 3)}
print("\\nby averaging window:")
print(by_window(interaction).to_string())''')
app(nb,'c95','''def alike(a, b):
    x = bees.responses(img, a, b)["IAA-Geo6"].unstack("Glo_id")[bees.PAPER_GLOMERULI]
    return {"median r": round(np.median(pair_r(x)), 3), "without 28 and 36": round(np.median(pair_r(x.drop(columns=[28, 36]))), 3), "two strongest": x.mean().nlargest(2).index.tolist()}
print("\\nby averaging window:")
print(by_window(alike).to_string())''')
save(n,nb)

n='model_odours_scarano_2023.ipynb'; nb=load(n)
sub(nb,'c07','"mix": mean[n:, 0]}','"mix": mean[n:, 0], "mix_code": mean[n:, 1]}')
app(nb,'c15','''def parts_in(win, mix):
    """Parts (i) to (iii) per run in one averaging window, and part (iii) with the 5 strongest."""
    out = []
    for run in RUNS:
        geo6, geo3, iaa = run["mean"][1, 4, win], run["mean"][1, 16, win], run["mean"][0, 24, win]
        m6, m3 = run[mix]
        o, d = np.argsort(-iaa), m3 - iaa
        above = [d[o[:k]].mean() > d[[g for g in o[k:] if iaa[g] > 0]].mean() for k in (alsim.NGLO // 10, 5)]
        out.append([geo3.max() < geo6.max() / 2, np.corrcoef(iaa, m6)[0, 1] > 0.95, above[0], above[1], d[o[:alsim.NGLO // 10]].mean(), geo3.max() / geo6.max()])
    return pd.DataFrame(out, index=SEEDS, columns=["(i)", "(ii)", "(iii)", "(iii) with the 5 strongest", "gain of top tenth", "ratio"])
for win, mix, name in ((0, "mix", "the odour"), (1, "mix_code", "window of figure3.ipynb, 0.6 s before to 2.4 s after onset")):
    q = parts_in(win, mix)
    print(f"{name}: runs that meet each part", {k: int(q[k].sum()) for k in q.columns[:4]},
          f"; ratio {q.ratio.min():.3f} to {q.ratio.max():.3f}; gain of the top tenth {q['gain of top tenth'].min():.1f} to {q['gain of top tenth'].max():.1f} Hz")''')
save(n,nb)

n='model_scans_scarano_2023.ipynb'; nb=load(n)
sub(nb,'c12','''rows = []
for k, v in K2.items():
    for s in S7:
        for d in SHIFTS:
            c = alsim.experiment3(np.random.default_rng(s), shift=d, k2_geo=v).astype(float)
            rows.append({"k2": k,''','''rows = []
for k, v, r in [(k, v, r) for r in (False, True) for k, v in K2.items()]:
    for s in S7:
        for d in SHIFTS:
            c = alsim.experiment3(np.random.default_rng(s), shift=d, k2_geo=v, reset=r).astype(float)
            rows.append({"reset": r, "k2": k,''')
sub(nb,'c12','''f7 = pd.DataFrame(rows)
print("IAA 10^-1 with Geo 10^-3 (and lower), mean over seeds:")
print(f7.groupby(["k2", "distance"]).mean().drop(columns="seed").round(3).to_string())
p = f7''','''F7 = pd.DataFrame(rows)
''')
c=cell(nb,'c12'); s=''.join(c['source']); i=s.index('.pivot(index=["k2", "seed"]')
s=s[:i]
s=s.rstrip()+'''
for r, name in ((False, "as in the Methods"), (True, "variant, receptors reset at the end of the odour")):
    f7 = F7[F7.reset == r].drop(columns="reset")
    print(f"== {name}; IAA 10^-1 with Geo 10^-3 (and lower), mean over seeds:")
    print(f7.groupby(["k2", "distance"]).mean().drop(columns="seed").round(3).to_string())
    p = f7.pivot(index=["k2", "seed"], columns="distance")
    met = pd.DataFrame({"below IAA at 5, 10": (p["mix/IAA"][[5, 10]] < 1).all(axis=1), "above IAA at 50, 80": (p["mix/IAA"][[50, 80]] > 1).all(axis=1),
                        "mix/sum higher at 80 than 5": p["mix/sum"][80] > p["mix/sum"][5]})
    met["all"] = met.all(axis=1)
    print(met.to_string(), "\\n")'''
c['source']=s.splitlines(keepends=True)
save(n,nb)
E
cp -r entries/scarano-2023 $TMPDIR/orig; python3 $TMPDIR/edit.py && git diff --stat
cat > $TMPDIR/x.py <<'E'
import json,sys,os
sys.path.insert(0,'entries/scarano-2023')
import matplotlib; matplotlib.use('Agg')
ns={}
want=set(sys.argv[2].split(','))
import io,contextlib
for c in json.load(open(sys.argv[1]))['cells']:
    if c['cell_type']!='code': continue
    b=io.StringIO()
    with contextlib.redirect_stdout(b): exec(''.join(c['source']),ns)
    if c['id'] in want: print('##',c['id']); print(b.getvalue())
E
executed/scarano-2023/.venv/bin/python $TMPDIR/x.py entries/scarano-2023/data_scarano_2023.ipynb c03,c06,c56,c59,c62,c65,c68,c77,c92,c95
```

```
entries/scarano-2023/data_scarano_2023.ipynb       | 80 ++++++++++++++++++----
 .../scarano-2023/model_odours_scarano_2023.ipynb   | 18 ++++-
 .../scarano-2023/model_scans_scarano_2023.ipynb    | 24 ++++---
 3 files changed, 97 insertions(+), 25 deletions(-)
## c03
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
range -1.85 to 170.0 microvolts after converting from the README's volts
[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/sel.py <<'E'
import sys,zlib,time; sys.path.insert(0,'entries/scarano-2023')
import alsim,numpy as np
which=sys.argv[1]; orig=alsim._batch
def pick(idx):
    def f(k1,k2,table,seeds,*r):
        i=np.array(idx); c,mean,mx=orig(k1[i],k2[i],table,seeds[i],*r)
        n=len(k1); C=np.zeros(n,np.int64);C[i]=c
        M=np.full((n,)+mean.shape[1:],np.nan);M[i]=mean
        return C,M,np.zeros((n,alsim.NGLO))
    alsim._batch=f
t=time.time(); base=lambda c: zlib.crc32(f"scarano-2023/{c}".encode())
if which=='mo':
    pick([24,29,41,2500,2501])
    for r in range(10):
        rng=np.random.default_rng(base("fig4d-model-geosmin-nonmonotonic")+1000*r)
        od,_=alsim.experiment1_odors(rng,100); h=alsim.hill(rng); z=np.zeros_like(od[0])
        C=alsim.CONC
        M,_=alsim.simulate_al([(o,z) for o in od for _ in C]+[(od[0],od[1])]*2,[(c,0.) for _ in od for c in C]+[(C[24],C[4]),(C[24],C[16])],h,rng)
        for w in (0,1):
            iaa,g6,g3,m6,m3=(M[i,w] for i in (24,29,41,2500,2501)); o=np.argsort(-iaa); d=m3-iaa
            ab=[d[o[:k]].mean()>d[[g for g in o[k:] if iaa[g]>0]].mean() for k in (16,5)]
            print(r,'w',w,'ratio %.3f'%(g3.max()/g6.max()),'r %.4f'%np.corrcoef(iaa,m6)[0,1],'iii',ab,'top16 %.1f top5 %.2f'%(d[o[:16]].mean(),d[o[:5]].mean()),flush=True)
else:
    pick([0,4,10,14])
    for k2 in (.003,.03):
        for d in (5,10,20,30,50,80):
            v=[]
            for s in range(5):
                c=alsim.experiment3(np.random.default_rng(base("figs7-overlap-sets-interaction")+1000*s),shift=d,k2_geo=k2,reset=True).astype(float)
                v.append((c[14]/c[10],c[14]/(c[10]+c[4]-c[0])))
            v=np.array(v); print(k2,d,v.mean(0).round(3),'range',v.min(0).round(3),v.max(0).round(3),flush=True)
print('sec',time.time()-t)
E
P=executed/scarano-2023/.venv/bin/python
export NUMBA_NUM_THREADS=2
$P $TMPDIR/sel.py mo > $TMPDIR/mo.txt 2>&1 & $P $TMPDIR/sel.py ms > $TMPDIR/ms.txt 2>&1 & wait
cat $TMPDIR/mo.txt $TMPDIR/ms.txt; date -u
sed -n 1,30p <(python3 -c "
import json;print(''.join(next(c for c in json.load(open('entries/scarano-2023/model_odours_scarano_2023.ipynb'))['cells'] if c['id']=='c01')['source']))")
```

```
0 w 0 ratio 0.160 r 0.9999 iii [np.False_, np.True_] top16 -37.3 top5 2.73
0 w 1 ratio 0.157 r 0.9999 iii [np.False_, np.True_] top16 -30.9 top5 2.11
1 w 0 ratio 0.138 r 0.9998 iii [np.False_, np.True_] top16 -35.5 top5 4.80
1 w 1 ratio 0.150 r 0.9998 iii [np.False_, np.True_] top16 -29.5 top5 3.98
2 w 0 ratio 0.125 r 0.9998 iii [np.False_, np.True_] top16 -43.7 top5 3.32
2 w 1 ratio 0.140 r 0.9998 iii [np.False_, np.True_] top16 -36.0 top5 2.59
3 w 0 ratio 0.122 r 0.9999 iii [np.False_, np.True_] top16 -43.3 top5 4.34
3 w 1 ratio 0.118 r 0.9999 iii [np.False_, np.True_] top16 -35.8 top5 3.12
4 w 0 ratio 0.126 r 0.9999 iii [np.False_, np.True_] top16 -36.2 top5 4.13
4 w 1 ratio 0.143 r 0.9999 iii [np.False_, np.True_] top16 -30.0 top5 3.13
5 w 0 ratio 0.145 r 0.9998 iii [np.False_, np.True_] top16 -35.7 top5 4.97
5 w 1 ratio 0.144 r 0.9998 iii [np.False_, np.True_] top16 -29.6 top5 3.55
6 w 0 ratio 0.141 r 0.9999 iii [np.False_, np.True_] top16 -43.8 top5 12.46
6 w 1 ratio 0.155 r 0.9999 iii [np.False_, np.True_] top16 -36.1 top5 10.36
7 w 0 ratio 0.140 r 0.9999 iii [np.False_, np.True_] top16 -35.7 top5 4.41
7 w 1 ratio 0.144 r 0.9999 iii [np.False_, np.True_] top16 -29.4 top5 3.63
8 w 0 ratio 0.125 r 0.9999 iii [np.False_, np.True_] top16 -43.6 top5 5.27
8 w 1 ratio 0.121 r 0.9999 iii [np.False_, np.True_] top16 -36.0 top5 10.15
9 w 0 ratio 0.156 r 0.9998 iii [np.False_, np.True_] top16 -44.5 top5 4.04
9 w 1 ratio 0.185 r 0.9998 iii [np.False_, np.True_] top16 -36.7 top5 3.29
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import re
src=open(__import__('os').environ['TMPDIR']+'/edit.py').read().split("n='data_scarano_2023.ipynb'")[0]
exec(src)
n='data_scarano_2023.ipynb'; nb=load(n)
sub(nb,'c05','''A few stinging rows equal another row in every column. The file has no dyad
number, so whether these are two dyads with the same result or one entered twice cannot be told; they are kept,
as the group counts are the paper's 48 with them. The file''','''Eight stinging rows, all of 17 August 2020, equal
another row in every column. The file has no dyad number, so whether these are dyads with the same result or rows
entered twice cannot be told. That day is not among the 288 dyads of the main analysis below. The file''')
sub(nb,'c58','frame matters for glomerulus 19, so','frame matters for glomeruli 19 and 43, so')
sub(nb,'c63','(0.58 to -0.18, 0.75 to 0.20, 0.69 to -0.61, 1.35 to 0.17%).','''(0.58 to -0.18, 0.75 to 0.20, 0.69 to -0.61, 1.35 to 0.17%). In the four
neighbouring windows reading (b) also gives ten of ten, and reading (a) eight or nine.''')
sub(nb,'c66','(b) is 1.79%.','''(b) is 1.79%, which would meet the criterion. The paper gives no threshold, so the outcome depends on the claims file's
bar. In the four neighbouring windows geosmin stays first or level under (a) and first under (b) (14 against at most 7), and
a floral odour exceeds 4 in each.''')
sub(nb,'c69','with 8 of 10 smaller.','''with 8 of 10 smaller. In the four neighbouring windows the ratio is 0.430 to
0.445, with 6 or 7 of 10 smaller.''')
sub(nb,'c78','are not in the list.','''are not in the list. The four neighbouring windows
select the same two glomeruli, with positive responses to Geo 10^-6.''')
sub(nb,'c87','''with frames 30 to 60 t is
3.65, just outside the tolerance of 2.97 to 3.63, and it would be partial.''','''in three of the
four neighbouring windows t is just outside the tolerance of 2.97 to 3.63 (3.65 for frames 30 to 60, 3.76 for 30 to 59, 3.73
for 32 to 61), and it would be partial. With frames 31 to 61 it is 3.44, inside.''')
sub(nb,'c93','mean differences reach -1.76%.','''mean differences reach -1.76%. No test has p < 0.05 in the four neighbouring
windows either (smallest 0.095).''')
sub(nb,'c96','without them the median correlation is 0.071.','''without them the median correlation is 0.071.
In the four neighbouring windows the median is 0.719 to 0.726, with the same two glomeruli strongest.''')
save(n,nb)
n='model_odours_scarano_2023.ipynb'; nb=load(n)
sub(nb,'c16','''With the strongest 3 or 5 the third part would hold in all ten runs, with 12 or 16 in
none.''','''With the strongest 3 or 5 the third part would hold in all ten runs, with 8 or 10 in
seven of ten, with 12 or 16 in none.''')
sub(nb,'c16','glomeruli gain 2.7 to 12.5 Hz.','''glomeruli gain 2.7 to 12.5 Hz. The averaging window of `figure3.ipynb` gives the same result for every part in all ten
runs.''')
save(n,nb)
n='model_scans_scarano_2023.ipynb'; nb=load(n)
app(nb,'c13','''Resetting the receptors at the end of the odour changes no part in any seed: under (a) the mixture is then at 0.59 and 0.61 of
IAA alone at distances 5 and 10, and at 1.43 and 1.44 at 50 and 80.''')
save(n,nb)
def rep(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,a,s.count(a)); s=s.replace(a,b)
    open(f,'w').write(s)
rep(D+'README.md',[('''Two partial outcomes depend on a choice the paper does not settle. Glomerulus 19 has the printed t when frame 30 is added
to the README's stimulus frames. In the model,''','''Three partial outcomes depend on a choice the paper does not settle. Glomerulus 19 has the printed t when frame 30 is added
to the README's stimulus frames. Geosmin activates more glomeruli than each floral odour, but whether the floral odours
stay at 4 or fewer depends on the response threshold, which the paper does not give; a bar of 1.79% would meet the claim. In
the model,'''),
('glomeruli but not in the strongest tenth,','glomeruli but not on average in the strongest tenth,'),
('''missing values and
repeated traces;''','''missing values;
repeated imaging traces, EAG rows and stinging rows; dyads per group on each day;'''),
('About 35 minutes.','About 50 minutes.'),('About 20 minutes.','About 35 minutes.')])
rep(D+'entry.yaml',[('runtime_minutes: 35','runtime_minutes: 50'),('runtime_minutes: 20','runtime_minutes: 35')])
E
python3 $TMPDIR/edit2.py && git diff --stat && (time timeout 3000 executed/scarano-2023/.venv/bin/python $TMPDIR/x.py entries/scarano-2023/data_scarano_2023.ipynb c03 >/dev/null)
python3 - <<'E'
import json,ast
for n in ('data','model_odours','model_scans'):
    for c in json.load(open(f'entries/scarano-2023/{n}_scarano_2023.ipynb'))['cells']:
        assert not c.get('outputs')
        if c['cell_type']=='code': ast.parse(''.join(c['source']))
E
sed -n 625,735p tools/entry.py
```

```
entries/scarano-2023/README.md                     |  16 ++--
 entries/scarano-2023/data_scarano_2023.ipynb       | 106 +++++++++++++++++----
 entries/scarano-2023/entry.yaml                    |   4 +-
 .../scarano-2023/model_odours_scarano_2023.ipynb   |  25 ++++-
 .../scarano-2023/model_scans_scarano_2023.ipynb    |  28 +++---
 5 files changed, 132 insertions(+), 47 deletions(-)

real	0m27.619s
user	0m4.197s
sys	0m0.175s
        for r in stamp["results"]:
            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
                return None
        return stamp
    except (OSError, ValueError, KeyError, TypeError):
        return None


def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
[... 101 more lines not kept]
```

**Agent**

Text is final. Next is the attempt record, written before the full run so the entry check covers it too.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import re,yaml
F='attempts/scarano-2023-01.yaml'
s=open(F).read()
d=yaml.safe_load(s)
oc={o['claim']:o for o in d['outcomes']}
def n(c,old,new):
    t=oc[c]['notes']; assert t.count(old)==1,(c,old,t.count(old)); oc[c]['notes']=t.replace(old,new)
def dev(c,old,new):
    k=[i for i,x in enumerate(oc[c]['deviations']) if old in x]; assert len(k)==1,(c,old)
    oc[c]['deviations'][k[0]]=oc[c]['deviations'][k[0]].replace(old,new)
n('figs1f-mixture-below-sum','1.010, 1.021, 1.067, 1.141','1.01, 1.021, 1.067, 1.141')
n('fig3a-geosmin-low-response-map','The tonic glomeruli','In the four neighbouring windows (b) gives ten of ten and (a) eight or nine. The tonic glomeruli')
n('fig3a-geosmin-broader-than-floral','the counts are 9 against 3, 4 and 2.','the counts are 9 against 3, 4 and 2, which would meet the criterion, so the outcome depends on the bar. In the four neighbouring windows (b) gives 14 against 5 to 7, 6 and 4, and the outcome is the same.')
n('fig3a-geosmin-high-response-vanishes','Frames 30 to 60 give 0.445 and 6 of 10.','The four neighbouring windows give 0.430 to 0.445 and 6 or 7 of 10.')
dev('fig3a-glomeruli-19-36-geosmin-concentration','Frames 30 to 60 match the printed t values better,',"Frames 30 to 60 match this claim's two printed t values better (not those of glomerulus 43, or of 52 between the mixtures),")
n('fig3b-iaa-glomeruli-also-geosmin','Glomeruli 17','The four neighbouring windows select the same two. Glomeruli 17')
n('fig3b-geo3-changes-iaa-response','With frames 30 to 60 its t is 3.65, just outside the tolerance (2.97 to 3.63), which would be partially reproduced.','In three of the four neighbouring windows its t is just outside the tolerance (2.97 to 3.63), 3.65 for frames 30 to 60, 3.76 for 30 to 59 and 3.73 for 32 to 61, which would be partially reproduced; with frames 31 to 61 it is 3.44.')
n('fig3b-mixture-is-sum','The test is weak','In the four neighbouring windows no test has p < 0.05 (smallest 0.095). The test is weak')
oc['fig3c-stereotyped-across-bees']['notes']+=' The four neighbouring windows give a median of 0.719 to 0.726.'
n('fig4e-model-patterns-like-imaging','part (iii) would hold in ten of ten runs, with 12 or 16 in none.','part (iii) would hold in ten of ten runs, with 8 or 10 in seven of ten, with 12 or 16 in none.')
n('fig4e-model-patterns-like-imaging','The outcome is the same for every seed.','The window of figure3.ipynb gives the same result for every part in all runs. The outcome is the same for every seed.')
n('figs7-overlap-sets-interaction','The outcome is the same for every seed.','Resetting the receptors at the end of the odour changes no part in any seed (0.59 and 0.61 at distances 5 and 10, 1.43 and 1.44 at 50 and 80). The outcome is the same for every seed.')
f=d['findings']
a='No conclusion tested here depends on it.'; assert a in f[13]['statement']
f[13]['statement']=f[13]['statement'].replace(a,'The outcomes on the receptor neurons (fig4b and figs7) are the same with the reset. The projection neuron claims were not rerun with it; their averages are taken during the odour, before the reset.')
assert 'hold with both windows.' in f[14]['statement']
f[14]['statement']=f[14]['statement'].replace('The conclusions tested here hold with both windows.','The outcomes of fig4d, figs6, fig4e and figs3, the claims that use the average, are the same with both windows.')

A='The verifier agreed with all 32 outcomes and gave no further reason for this one.'
R={  # claim: (reason, response)
'fig1b-iaa-increases-stinging':('The 288 dyads are an assumption, stated and reasonable. The balanced days give exactly 48 dyads per group. On all 324 dyads both tests stay significant, but the frequencies of 13.0% and 20.6% leave tolerance. (Section 2, point 9) The text says that on 32 days all six groups were tested equally often; Data 6 prints equal totals, not equal counts per day.','The cell now prints the counts per day. All 32 days have the same number of dyads (1 or 2) in every group, so the sentence stands.'),
'figs1c-most-bees-reduced':('16 bees lower, 3 tied, band 16.2 to 19.8. The criterion names no partial outcome, and the record now says so. The EAG ties are disclosed and cannot be settled from the deposit.','No change.'),
'figs1f-mixture-below-sum':('Reading (a) of the additive value is stated and reasonable. Its values match the dashed line as the claims file read it. (Section 2, point 5) Data 57 prints only 1.01, 1.02, 1.07 and 1.14, so the third decimals in the record have no printed source.','The table now prints four significant digits (1.01, 1.021, 1.067 and 1.141), and the notes give those.'),
'fig3a-geosmin-low-response-map':('Passes under only one reading. The criterion allows that, so no assumption flag is needed. The conclusion says "weak evidence". (Section 2, point 1) "Neighbouring windows are shown" is untrue for this claim.','The result is now printed for the four neighbouring windows; the outcome is the same in each.'),
'fig3a-geosmin-broader-than-floral':('(b) 14 against 6/6/4; (a) 19 against 18/18/17. With a bar of 1.79% the counts are 9 against 3/4/2, which would meet the criterion. (Section 2, point 1) "Neighbouring windows are shown" is untrue for this claim. (Section 2, point 6) The README says two partial outcomes depend on a choice the paper does not settle; there are at least three, and this one depends on the response threshold.','The result is now printed for the four neighbouring windows; the outcome is the same in each. The README, the conclusion and the notes say that the outcome depends on the threshold.'),
'fig3a-geosmin-high-response-vanishes':('Ratio 0.441, but only 6 of 10 glomeruli smaller. (Section 2, point 1) Only one other window is printed.','All four neighbouring windows are now printed; the outcome is the same in each.'),
'fig3a-glomeruli-19-36-geosmin-concentration':('t = 8.81, outside 10.89 to 13.31, and t = 2.26, inside. Both p < 0.05. Frames 31 to 60 are a reasonable assumption: the README defines these frames as the stimulus, and frames 1 to 30 are the exact zero-mean baseline. Frames 30 to 60 would make this claim reproduced. (Section 2, point 4) "Frames 30 to 60 match the printed t values better" is true for this claim\'s two values. It is not true in general: glomerulus 43 and glomerulus 52 between mixtures fit worse.',"The deviation now limits the sentence to this claim's two values and names the two that fit worse."),
'fig3b-iaa-glomeruli-also-geosmin':(A+' (Section 2, point 1) "Neighbouring windows are shown" is untrue for this claim.','The result is now printed for the four neighbouring windows; the outcome is the same in each.'),
'fig3b-geo3-changes-iaa-response':('Frames 31 to 60 are a reasonable assumption. For glomerulus 43, three of the four neighbouring windows leave the tolerance (3.65, 3.76, 3.73). The conclusion and notes mention only the first. Frames 30 to 60 would make this claim partial. The sample has 4 bees where the paper\'s test implies 7, which is unexplained.','The conclusion and the notes now give all four neighbouring windows. The count of 4 bees stays unexplained.'),
'fig3b-mixture-is-sum':(A+' (Section 2, point 1) "Neighbouring windows are shown" is untrue for this claim.','The result is now printed for the four neighbouring windows; the outcome is the same in each.'),
'fig3c-stereotyped-across-bees':(A+' (Section 2, point 1) "Neighbouring windows are shown" is untrue for this claim.','The result is now printed for the four neighbouring windows; the outcome is the same in each.'),
'fig4b-model-orn-mixture-suppression':(A+' (Section 2, point 2) The receptor-reset variant is printed for this claim only.','No change here; the variant is added for figs7.'),
'figs7-overlap-sets-interaction':('Passes under only one reading. The criterion allows that, so no assumption flag is needed. (Section 2, point 2) figs7 was not run with the receptor reset, so "No conclusion tested here depends on it" is plausible but not shown.','The variant with the reset is now run at every distance, seed and value of k2, and no part changes. The finding says which claims were run with it and that the projection neuron claims were not.'),
'fig4e-model-patterns-like-imaging':('Parts (i) and (ii) hold in 10 of 10 runs, (iii) in 0 of 10. This is the one place where the claims file departs from the text. The paper speaks of glomeruli "strongly activated by \'IAA\' and \'geosmin\'", while the criterion ranks by IAA alone, and the "tenth" is the file\'s own bound. The text leaves out that part (iii) holds in 7 of 10 runs with the strongest 8 or 10. (Section 2, point 3) That the conclusions hold with the window of figure3.ipynb is not shown for fig4e.','The runs with 8 or 10 are now in the conclusion, the notes and the question. The parts are also computed in the window of figure3.ipynb, and every part gives the same result in all runs. The reading of the sentence is already asked of a reader in questions/scarano-2023.yaml, which now cites this round; the outcome follows the criterion as written.'),
}
R['fig1b-low-geosmin-suppresses-iaa-stinging']=('The 288 dyads are an assumption, stated and reasonable. The balanced days give exactly 48 dyads per group. On all 324 dyads both tests stay significant, but the frequencies of 13.0% and 20.6% leave tolerance.','No change.')
for c in ('fig4d-model-geosmin-nonmonotonic','figs6-monotonicity-width-correlation','figs3-breadth-decisive'):
    R[c]=(A+' (Section 2, point 3) That the outcome holds with both averaging windows is shown for this claim.','No change.')
assert set(R)<=set(oc)
d['verifications'].append({'date':'2026-12-26','kind':'agent','by':d['verifications'][0]['by'],
 'reviewed':('Round 2. The full executed notebooks of the first revision, with the conclusions and the summaries, the claims file, this record and the README, with the paper\'s full text. Its report is transcripts/scarano-2023/verifier-2-report.md. '
 'No finding is rated critical, and the verifier would raise none to it; it called the major rating of finding 2 acceptable and the minor ratings of findings 1 and 3 to 6 appropriate. '
 'Points not tied to one claim, and the reply. The run times in the README were too low (now about 50 and 35 minutes). "No recording is deposited twice" had been checked for the imaging only (EAG rows and columns and stinging rows are now checked, and the text says that eight stinging rows of 17 August 2020 equal another row). No outcome changed and none is proposed to change.'),
 'results':[{'claim':c,'agrees':True,'outcome':o['outcome'],'reason':R.get(c,(A,))[0],'response':R[c][1] if c in R else 'No change.'} for c,o in oc.items()]})
out=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100)
open(F,'w').write(out)
Q='questions/scarano-2023.yaml'; q=open(Q).read()
for a,b in (('''it holds in ten of ten runs, with 12 or 16 in none,''','''it holds in ten of ten runs, with 8 or 10 in seven, with 12 or 16 in none,'''),
 ('point the verifier reported.','point the verifier reported in round 1 and again in round 2.')):
    q2=re.sub(r'\s+'.join(map(re.escape,a.split())),b,q); assert q2!=q,a; q=q2
open(Q,'w').write(q); yaml.safe_load(q)
E
python3 $TMPDIR/rec.py && git diff --stat && git diff attempts questions | head -330; python3 tools/entry.py check entries/scarano-2023; date -u
```

```
attempts/scarano-2023-01.yaml                      | 288 +++++++++++++++++++--
 entries/scarano-2023/README.md                     |  16 +-
 entries/scarano-2023/data_scarano_2023.ipynb       | 106 ++++++--
 entries/scarano-2023/entry.yaml                    |   4 +-
 .../scarano-2023/model_odours_scarano_2023.ipynb   |  25 +-
 .../scarano-2023/model_scans_scarano_2023.ipynb    |  28 +-
 questions/scarano-2023.yaml                        |   4 +-
 7 files changed, 394 insertions(+), 77 deletions(-)
diff --git a/attempts/scarano-2023-01.yaml b/attempts/scarano-2023-01.yaml
index 6b4a4834..e992e4c4 100644
--- a/attempts/scarano-2023-01.yaml
+++ b/attempts/scarano-2023-01.yaml
@@ -182,7 +182,7 @@ outcomes:
   output: claim:figs1f-mixture-below-sum
   assumed: true
   notes: Under reading (a) the mixtures are below the additive value at all four concentrations (0.999,
-    0.971, 0.993, 1.055 against 1.010, 1.021, 1.067, 1.141). Under (b) they are below at three of four;
+    0.971, 0.993, 1.055 against 1.01, 1.021, 1.067, 1.141). Under (b) they are below at three of four;
     at Geo 10^-6 the mixture is 0.999 and the expected value 0.996, which would be partially reproduced.
     At Geo 10^-6 the difference is not significant under either (Wilcoxon p = 0.11 and 0.68). Question
[... 320 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "id: fig3a-geosmin-broader-than-floral" -A32 claims/scarano-2023.yaml; git diff questions; grep -n "—\|rather" entries/scarano-2023/*.{md,py,ipynb,yaml} attempts/scarano-2023-01.yaml questions/scarano-2023.yaml
```

```
339:- id: fig3a-geosmin-broader-than-floral
340-  statement: Geosmin at 10^-6 activates more of the imaged glomeruli than the floral odours 1-nonanol,
341-    acetophenone and 3-hexanol do, which evoke comparable responses in at most 4 glomeruli.
342-  source: Results, Projection neuron responses, paragraph 2; Figure 3a
343-  quote: Geosmin at concentration 10 –6 elicits responses in various glomeruli, the spectrum turns out to
344-    be broader than those of the floral odour ... while the floral odours elicit comparable responses
345-    in only up to 4 glomeruli
346-  expected:
347-    quantity: largest number of glomeruli responding to one floral odour
348-    value: 4
349-    tolerance: 0.4
350-    unit: glomeruli
351-  criterion: The paper gives no threshold for a response. The nearest standard it gives is
352-    "comparable" to the ten geosmin responses it lists (fig3a-geosmin-low-response-map). Readings are
353-    (a) absolute mean dF/F over the 3 s stimulus at least as large as the smallest of those ten
354-    glomeruli for Geo 10^-6, (b) the largest absolute value of the mean curve during the stimulus at
355-    least as large as the smallest of the ten. Reproduced when, under one reading, geosmin has more
356-    responding glomeruli than each floral odour and no floral odour exceeds 4 (the paper says "up
357-    to", so fewer also agree). Partially reproduced when geosmin has the most but a floral odour
358-    exceeds 4.
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import re,os,yaml
exec(open(os.environ['TMPDIR']+'/edit.py').read().split("n='data_scarano_2023.ipynb'")[0])
n='data_scarano_2023.ipynb'; nb=load(n)
sub(nb,'c66','''In the four neighbouring windows geosmin stays first or level under (a) and first under (b) (14 against at most 7), and
a floral odour exceeds 4 in each.''','''In the four neighbouring windows geosmin stays first under (b) (14 against at most 7, so still above 4), while under (a) at
least one floral odour ties with it.''')
save(n,nb)
F='attempts/scarano-2023-01.yaml'; d=yaml.safe_load(open(F))
o=next(o for o in d['outcomes'] if o['claim']=='fig3a-geosmin-broader-than-floral')
a='(b) gives 14 against 5 to 7, 6 and 4, and the outcome is the same.'; assert a in o['notes']
o['notes']=o['notes'].replace(a,'(b) gives 14 against 5 to 7, 6 and 4, the same outcome, while under (a) at least one floral odour ties with geosmin (18 or 19 glomeruli each).')
r=next(r for r in d['verifications'][1]['results'] if r['claim']==o['claim'])
r['response']='The result is now printed for the four neighbouring windows. Under reading (b), the informative one, the outcome is the same in each; under (a) a floral odour ties with geosmin. The README, the conclusion and the notes say that the outcome depends on the threshold.'
open(F,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
Q='questions/scarano-2023.yaml'; q=open(Q).read()
a='''runs, with 8 or 10 in seven, with 12 or 16 in none, as IAA drives only about 19 glomeruli above
    1 Hz. No glomerulus is in the strongest tenth of both odours in any run, so a reading that needs both
    has nothing to test at that bound.'''; assert a in q
q=q.replace(a,'''runs, with 8 or 10 in seven, with 12 or 16 in none, as IAA
    drives only about 19 glomeruli above 1 Hz. No glomerulus is in the strongest tenth of both odours in any
    run, so a reading that needs both has nothing to test at that bound.''')
q=q.replace('''# point the verifier reported in round 1 and again in round 2. The attempt applied the criterion as written.''','''# point the verifier reported in round 1 and again in round 2. The attempt applied the criterion as
# written.''')
open(Q,'w').write(q); yaml.safe_load(q)
E
python3 $TMPDIR/fix.py && python3 tools/entry.py check entries/scarano-2023 && date -u && python3 tools/entry.py all entries/scarano-2023; echo exit $?; date -u
```

```
0 error(s)
Sat Dec 26 15:23:09 UTC 2026
Installed kernelspec registry-scarano-2023 in executed/scarano-2023/.venv/share/jupyter/kernels/registry-scarano-2023
istry/executed/scarano-2023/.venv/lib/python3.13/site-packages/nbconvert/exporters/exporter.py", line 352, in _preprocess
    nbc, resc = preprocessor(nbc, resc)
                ~~~~~~~~~~~~^^^^^^^^^^^
  File "executed/scarano-2023/.venv/lib/python3.13/site-packages/nbconvert/preprocessors/base.py", line 48, in __call__
    return self.preprocess(nb, resources)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^
  File "executed/scarano-2023/.venv/lib/python3.13/site-packages/nbconvert/preprocessors/execute.py", line 111, in preprocess
    self.preprocess_cell(cell, resources, index)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/scarano-2023/.venv/lib/python3.13/site-packages/nbconvert/preprocessors/execute.py", line 132, in preprocess_cell
    cell = self.execute_cell(cell, index, store_history=True)
  File "executed/scarano-2023/.venv/lib/python3.13/site-packages/jupyter_core/utils/__init__.py", line 165, in wrapped
    return loop.run_until_complete(inner)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/asyncio/base_events.py", line 726, in run_until_complete
    return future.result()
           ~~~~~~~~~~~~~^^
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
lscpu | grep -i "model name\|thread\|L1d\|L2\|L3"; uptime
mkdir -p $TMPDIR/fast; cat > $TMPDIR/mk.py <<'E'
s=open('entries/scarano-2023/alsim.py').read()
i=s.index('@njit(fastmath=True)\ndef _lif'); j=s.index('@njit(fastmath=True)\ndef _sum')
new='''@njit(fastmath=True)
def _lif(V, a, I, G, gad, scale, noise, nA, spk):
    """One Euler step. I is a current, G a conductance towards 0 mV; inhibition is added by the caller."""
    # Blocks of 480 neurons, so that all arrays stay in the first-level cache, and in each block three
    # loops over few arrays, so that the compiler can vectorize them.
    n = np.float32(0.0)
    for q in range(0, V.size, 480):
        e = min(q + 480, V.size)
        v_, a_, I_, G_, z_, s_ = V[q:e], a[q:e], I[q:e], G[q:e], noise[q:e], spk[q:e]
        for i in range(e - q):
            v = v_[i]
            v_[i] = v + np.float32(DT) * (np.float32(0.01) * (np.float32(-60.0) - v)
                                          + gad * a_[i] * (np.float32(-70.0) - v) + scale * I_[i] - G_[i] * v + nA * z_[i])
        for i in range(e - q):
            s = np.float32(1.0) if v_[i] >= np.float32(-40.0) else np.float32(0.0)
            s_[i] = s
            n += s
            v_[i] += s * (np.float32(-70.0) - v_[i])
        for i in range(e - q):
            a_[i] = a_[i] * np.float32(1.0 - DT / 1000.0) + np.float32(0.5) * s_[i]
    return n


'''
open(__import__('os').environ['TMPDIR']+'/fast/alsim.py','w').write(s[:i]+new+s[j:])
E
python3 $TMPDIR/mk.py
cat > $TMPDIR/b.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1])
import alsim,numpy as np
rng=np.random.default_rng(5); od,_=alsim.experiment1_odors(rng,2); h=alsim.hill(rng); z=np.zeros_like(od[0])
P=[(od[k%2],z) for k in range(int(sys.argv[3]))]; C=[(alsim.CONC[k%25],0.) for k in range(len(P))]
alsim.simulate_al(P[:1],C[:1],h,np.random.default_rng(1))
t=time.time(); m,x=alsim.simulate_al(P,C,h,np.random.default_rng(1)); print(sys.argv[1][-8:],'s/trial',(time.time()-t)/len(P))
np.savez(sys.argv[2],m=m,x=x)
E
PY=executed/scarano-2023/.venv/bin/python
for r in 1 2; do $PY $TMPDIR/b.py entries/scarano-2023 $TMPDIR/o.npz 32; $PY $TMPDIR/b.py $TMPDIR/fast $TMPDIR/f.npz 32; done
$PY -c "
import numpy as np,os
t=os.environ['TMPDIR'];a=np.load(t+'/o.npz');b=np.load(t+'/f.npz');print('identical',all(np.array_equal(a[k],b[k]) for k in 'mx'))"
```

**Agent calls Bash**

```bash
grep -n "id: figs6" -A40 claims/scarano-2023.yaml; grep -n "reus\|--output\|notebook" tools/entry.py | sed -n 1,60p; date -u
```

```
Model name:                              INTEL(R) XEON(R) PLATINUM 8573C
Thread(s) per core:                      2
L1d cache:                               96 KiB (2 instances)
L2 cache:                                4 MiB (2 instances)
L3 cache:                                260 MiB (1 instance)
 17:13:35 up  2:10,  0 users,  load average: 3.33, 4.59, 4.95
ano-2023 s/trial 0.19207079708576202
001/fast s/trial 0.1900000497698784
ano-2023 s/trial 0.1921500489115715
001/fast s/trial 0.19065268337726593
identical True
```

```
569:- id: figs6-monotonicity-width-correlation
570-  statement: Across the 100 model odours, broader receptor profiles go with less monotonic projection
571-    neuron responses (R = -0.802 for the maximal and -0.862 for the time-averaged response).
572-  source: Results, Computational modelling, paragraph 2; Supplementary Fig. 6 (R values in its legend)
573-  quote: We found that the monotonicity (see “ Methods ” for a formal definition) or lack thereof of odour
574-    responses strongly correlates with the width of the odour profile
575-  data: elsewhere
576-  where: GitHub tnowotny/bee_al_2021 at commit c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8 (model code,
577-    rerun; of the published run only values printed in the notebooks are deposited)
578-  expected:
579-  - quantity: Pearson R of odour width and monotonicity, maximal SDF
580-    value: -0.802
581-    tolerance: 0.0802
582-  - quantity: Pearson R of odour width and monotonicity, averaged SDF
583-    value: -0.862
584-    tolerance: 0.0862
585-  criterion: The run of fig4d-model-geosmin-nonmonotonic, m = (x(10^-1) - max(x)) / mean(x) over the 25
586-    concentrations, for the maximal and the averaged SDF. The glomerulus is open. Readings are (a) the
587-    strongest glomerulus over all concentrations (figure3.ipynb), (b) the maximum or average across
588-    all glomeruli (Methods, Monotonicity of odour responses in the model). The width is open too.
[... 82 more lines not kept]
```

**Agent**

Cache blocking doesn't help. I'll profile where the time goes.

**Agent calls Bash**

```bash
cat > $TMPDIR/prof.py <<'E'
import sys,time; sys.path.insert(0,'entries/scarano-2023')
import alsim,numpy as np
from numba import njit
A=alsim
@njit
def rep_lif(n,V,a,I,G,z,s,g,sc):
    x=np.float32(0)
    for _ in range(n): x+=A_lif(V,a,I,G,g,sc,z,np.float32(3.1),s)
    return x
A_lif=A._lif; A_sum=A._sum; A_rec=A._receptors
@njit(fastmath=True)
def rep_sum(n,s):
    x=np.float32(0)
    for _ in range(n):
        for q in range(0,s.size,60): x+=A_sum(s[q:q+60])
    return x
@njit
def rep_rec(n,rb,ra,r0,tot,k1,k2):
    for _ in range(n): A_rec(rb,ra,r0,tot,k1,k2)
@njit(fastmath=True)
def rep_fill(n,I,tot):
    for _ in range(n):
        for g in range(160):
            x=np.float32(tot[g])
            for i in range(g*60,(g+1)*60): I[i]=x
def T(name,f,*a):
    f(1,*a); t=time.time(); f(5000,*a); print(name,'us/step %.2f'%((time.time()-t)/5000*1e6))
r=np.random.default_rng(0); f=np.float32
for n in (9600,800,4000):
    V=np.full(n,-60,f);a=np.zeros(n,f);I=np.zeros(n,f);G=np.zeros(n,f);s=np.zeros(n,f);z=r.standard_normal(n).astype(f)
    T(f'lif {n}',rep_lif,V,a,I,G,z,s,f(.0015),f(10))
T('sum',rep_sum,np.zeros(9600,f))
rb=np.zeros((2,160));ra=rb.copy();r0=np.ones(160);tot=np.zeros(160);k1=rb+.01;k2=rb+.003
T('rec on',rep_rec,rb,ra,r0,tot,k1,k2)
T('fill',rep_fill,np.zeros(9600,f),tot)
rng=np.random.default_rng(5); h=A.hill(rng); od,_=A.experiment1_odors(rng,2); k1,k2=A.rates([(od[0],od[1])],[(1e-2,0.)],h)
st,tr=A.connections(rng); tb=A._table(rng)
for al in (False,True):
    for j in range(2):
        s0=A._rest(al); t=time.time(); A._run(k1[0],k2[0],tb,1,st,tr,s0,900.,3000.,300.,al,False,np.zeros((840,160),f),np.zeros(1,np.int64),False)
    print('run al',al,'s',round(time.time()-t,3),'us/step',round((time.time()-t)/21000*1e6,1))
import numba; print(numba.__version__, numba.config.CPU_NAME)
E
executed/scarano-2023/.venv/bin/python $TMPDIR/prof.py; uptime
```

```
lif 9600 us/step 5.55
lif 800 us/step 0.30
lif 4000 us/step 2.34
sum us/step 1.06
rec on us/step 0.89
fill us/step 1.60
run al False s 0.234 us/step 11.1
run al True s 0.533 us/step 25.4
0.68.1 None
 17:15:02 up  2:12,  0 users,  load average: 2.16, 3.93, 4.69
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mk2.py <<'E'
import os
s=open('entries/scarano-2023/alsim.py').read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
flush=os.environ.get('FL','1')=='1'; loops=os.environ.get('LP','1')=='1'
if flush:
    r('''                gE[i] *= dE
''','''                x = gE[i] * dE     # below 1e-30 set to 0: such numbers make the processor slow and change no sum
                gE[i] = x if x > np.float32(1e-30) else np.float32(0.0)
''')
    r('''                sPL[g] *= dE
                sI[g] *= dI
''','''                x = sPL[g] * dE
                sPL[g] = x if x > np.float32(1e-30) else np.float32(0.0)
                x = sI[g] * dI
                sI[g] = x if x > np.float32(1e-30) else np.float32(0.0)
''')
if loops:
    r('''@njit(fastmath=True)
def _run(''','''@njit(fastmath=True)
def _fill(x, a, b, v):
    y = x[a:b]
    for i in range(y.size):
        y[i] = v


@njit(fastmath=True)
def _add(x, a, b, v):
    y = x[a:b]
    for i in range(y.size):
        y[i] += v


@njit(fastmath=True)
def _run(''')
    r('''                for i in range(g * NLN, (g + 1) * NLN):
                    G[n_orn + n_pn + i] = gE[n_pn + i] + e + gl
                    I[n_orn + n_pn + i] = np.float32(-80.0) * gl
''','''                q = g * NLN
                y, x_ = G[l1 + q:l1 + q + NLN], gE[n_pn + q:n_pn + q + NLN]
                for i in range(NLN):
                    y[i] = x_[i] + e + gl
                y = I[l1 + q:l1 + q + NLN]
                for i in range(NLN):
                    y[i] = np.float32(-80.0) * gl
''')
    r('''    lng = np.zeros(NGLO, np.float32)
''','''    lng = np.zeros(NGLO, np.float32)
    l1 = n_orn + n_pn
''')
open(os.environ['TMPDIR']+'/fast/alsim.py','w').write(s)
E
PY=executed/scarano-2023/.venv/bin/python
cat > $TMPDIR/p2.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1])
import alsim as A,numpy as np
f=np.float32
rng=np.random.default_rng(5); h=A.hill(rng); od,_=A.experiment1_odors(rng,2); z=np.zeros_like(od[0])
st,tr=A.connections(rng); tb=A._table(rng)
for name,o,c in (('IAA hi',0,.1),('Geo lo',1,1e-7),('Geo hi',1,.1)):
    k1,k2=A.rates([(od[o],z)],[(c,0.)],h); v=[]
    for j in range(4):
        s0=A._rest(True); b=np.zeros((840,160),f); t=time.time(); A._run(k1[0],k2[0],tb,1,st,tr,s0,900.,3000.,300.,True,False,b,np.zeros(1,np.int64),False); v.append(time.time()-t)
    print(name,'s %.3f'%min(v[1:]),'sum',float(b.sum()),float(s0[0].sum()), 'denorm gE',int(((s0[2]!=0)&(np.abs(s0[2])<1.2e-38)).sum()),'sPL',int(((s0[3]!=0)&(np.abs(s0[3])<1.2e-38)).sum()))
E
$PY $TMPDIR/p2.py entries/scarano-2023
for v in "1 0" "0 1" "1 1"; do set -- $v; FL=$1 LP=$2 python3 $TMPDIR/mk2.py; echo flush $1 loops $2; $PY $TMPDIR/p2.py $TMPDIR/fast; done
```

```
IAA hi s 0.535 sum 51108.0 -885935.625 denorm gE 2 sPL 104
Geo lo s 0.430 sum 1185.0 -897017.5 denorm gE 2 sPL 34
Geo hi s 0.493 sum 518.0 -914846.875 denorm gE 0 sPL 76
flush 1 loops 0
IAA hi s 0.509 sum 51108.0 -885935.625 denorm gE 0 sPL 0
Geo lo s 0.414 sum 1185.0 -897017.5 denorm gE 0 sPL 0
Geo hi s 0.467 sum 518.0 -914846.875 denorm gE 0 sPL 0
flush 0 loops 1
IAA hi s 0.524 sum 51108.0 -885935.625 denorm gE 2 sPL 104
Geo lo s 0.398 sum 1185.0 -897017.5 denorm gE 2 sPL 34
Geo hi s 0.486 sum 518.0 -914846.875 denorm gE 0 sPL 76
flush 1 loops 1
IAA hi s 0.453 sum 51108.0 -885935.625 denorm gE 0 sPL 0
Geo lo s 0.361 sum 1185.0 -897017.5 denorm gE 0 sPL 0
Geo hi s 0.415 sum 518.0 -914846.875 denorm gE 0 sPL 0
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mk3.py <<'E'
import os
os.environ['FL']=os.environ['LP']='1'
exec(open(os.environ['TMPDIR']+'/mk2.py').read())
r('''@njit(fastmath=True)
def _fill(''','''@njit(fastmath=True)
def _orn(V, a, tot, noise, nA, spk, buf):
    """_lif for the receptor neurons: no conductance, one input per glomerulus. Blocks of 8 glomeruli (480
    neurons) keep the arrays in the first-level cache."""
    n = np.float32(0.0)
    for q in range(0, NGLO, 8):
        for g in range(8):
            x = np.float32(tot[q + g])
            y = buf[g * NORN:(g + 1) * NORN]
            for i in range(NORN):
                y[i] = x
        b, e = q * NORN, (q + 8) * NORN
        v_, a_, z_, s_ = V[b:e], a[b:e], noise[b:e], spk[b:e]
        for i in range(8 * NORN):
            v = v_[i]
            v = v + np.float32(DT) * (np.float32(0.01) * (np.float32(-60.0) - v)
                                      + np.float32(0.0015) * a_[i] * (np.float32(-70.0) - v)
                                      + np.float32(10.0) * buf[i] + nA * z_[i])
            s = np.float32(1.0) if v >= np.float32(-40.0) else np.float32(0.0)
            s_[i] = s
            v_[i] = v + s * (np.float32(-70.0) - v)
        for i in range(8 * NORN):
            n += s_[i]
            a_[i] = a_[i] * np.float32(1.0 - DT / 1000.0) + np.float32(0.5) * s_[i]
    return n


@njit(fastmath=True)
def _fill(''')
r('''        for g in range(NGLO):
            x = np.float32(tot[g])
            for i in range(g * NORN, (g + 1) * NORN):
                I[i] = x
''','')
r('''        n = _lif(V[:n_orn], a[:n_orn], I[:n_orn], G[:n_orn], np.float32(0.0015), np.float32(10.0),
                 z[:n_orn], nA, spk[:n_orn])
''','''        n = _orn(V[:n_orn], a[:n_orn], tot, z[:n_orn], nA, spk[:n_orn], buf)
''')
r('''    l1 = n_orn + n_pn
''','''    l1 = n_orn + n_pn
    buf = np.empty(8 * NORN, np.float32)
''')
r('''for q in range(0, n_orn, 60):       # blocks of 60, most of them without a spike
                    if _sum(spk[q:q + 60]) == 0:
                        continue
                    for i in range(q, q + 60):''','''for q in range(0, n_orn, 64):       # blocks of 64, most of them without a spike
                    if _sum(spk[q:q + 64]) == 0:
                        continue
                    for i in range(q, q + 64):''')
a=s.index('@njit(fastmath=True)\ndef _fill('); b=s.index('@njit(fastmath=True)\ndef _run('); s=s[:a]+s[b:]
open(os.environ['TMPDIR']+'/fast/alsim.py','w').write(s)
E
python3 $TMPDIR/mk3.py; PY=executed/scarano-2023/.venv/bin/python
$PY $TMPDIR/p2.py $TMPDIR/fast
$PY $TMPDIR/b.py $TMPDIR/fast $TMPDIR/f.npz 32
$PY -c "
import numpy as np,os
t=os.environ['TMPDIR'];a=np.load(t+'/o.npz');b=np.load(t+'/f.npz');print('identical',all(np.array_equal(a[k],b[k]) for k in 'mx'), np.abs(a['m']-b['m']).max())"
```

```
IAA hi s 0.396 sum 51108.0 -885935.625 denorm gE 0 sPL 0
Geo lo s 0.295 sum 1185.0 -897017.5 denorm gE 0 sPL 0
Geo hi s 0.346 sum 518.0 -914846.375 denorm gE 0 sPL 0
001/fast s/trial 0.14828065782785416
identical False 0.06650108386222087
```

**Agent**

That's 1.3 times faster but not bit-identical, because merging the loops changes the rounding at the spike reset. I'll keep the original three-loop arithmetic inside the blocks.

**Agent calls Bash**

```bash
cat > $TMPDIR/mk4.py <<'E'
import os
exec(open(os.environ['TMPDIR']+'/mk3.py').read())
r('''            v = v_[i]
            v = v + np.float32(DT)''','''            v = v_[i]
            v_[i] = v + np.float32(DT)''')
r('''np.float32(10.0) * buf[i] + nA * z_[i])
            s = np.float32(1.0) if v >= np.float32(-40.0) else np.float32(0.0)
            s_[i] = s
            v_[i] = v + s * (np.float32(-70.0) - v)
''','''np.float32(10.0) * buf[i] + nA * z_[i])
        for i in range(8 * NORN):
            s = np.float32(1.0) if v_[i] >= np.float32(-40.0) else np.float32(0.0)
            s_[i] = s
            n += s
            v_[i] += s * (np.float32(-70.0) - v_[i])
''')
r('''            n += s_[i]
            a_[i]''','''            a_[i]''')
open(os.environ['TMPDIR']+'/fast/alsim.py','w').write(s)
E
python3 $TMPDIR/mk4.py; PY=executed/scarano-2023/.venv/bin/python
cat > $TMPDIR/cmp.sh <<'E'
PY=executed/scarano-2023/.venv/bin/python
$PY $TMPDIR/p2.py $TMPDIR/fast
$PY $TMPDIR/b.py $TMPDIR/fast $TMPDIR/f.npz 32
$PY -c "
import numpy as np,os
t=os.environ['TMPDIR'];a=np.load(t+'/o.npz');b=np.load(t+'/f.npz');print('identical',all(np.array_equal(a[k],b[k]) for k in 'mx'), np.abs(a['m']-b['m']).max())"
E
bash $TMPDIR/cmp.sh
```

```
IAA hi s 0.418 sum 51108.0 -885935.625 denorm gE 0 sPL 0
Geo lo s 0.317 sum 1185.0 -897017.5 denorm gE 0 sPL 0
Geo hi s 0.368 sum 518.0 -914846.375 denorm gE 0 sPL 0
001/fast s/trial 0.1490916907787323
identical False 0.06650108386211306
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mk5.py <<'E'
import os
exec(open(os.environ['TMPDIR']+'/mk4.py').read())
r('def _orn(V, a, tot, noise, nA, spk, buf):','def _orn(V, a, tot, gad, scale, noise, nA, spk, buf):')
r('+ np.float32(0.0015) * a_[i]','+ gad * a_[i]'); r('+ np.float32(10.0) * buf[i]','+ scale * buf[i]')
r('_orn(V[:n_orn], a[:n_orn], tot, z[:n_orn]','_orn(V[:n_orn], a[:n_orn], tot, np.float32(0.0015), np.float32(10.0), z[:n_orn]')
r('+ scale * buf[i] + nA * z_[i])','+ scale * buf[i] - zero * v + nA * z_[i])') if os.environ.get('Z') else None
open(os.environ['TMPDIR']+'/fast/alsim.py','w').write(s)
E
python3 $TMPDIR/mk5.py; bash $TMPDIR/cmp.sh
```

```
IAA hi s 0.406 sum 51108.0 -885935.625 denorm gE 0 sPL 0
Geo lo s 0.311 sum 1185.0 -897017.5 denorm gE 0 sPL 0
Geo hi s 0.357 sum 518.0 -914846.375 denorm gE 0 sPL 0
001/fast s/trial 0.14834771305322647
identical False 0.06650108386211306
```

**Agent**

The dropped zero-conductance term changes how the compiler groups the arithmetic. I'll call the original `_lif` unchanged on each block instead.

**Agent calls Bash**

```bash
cat > $TMPDIR/mk6.py <<'E'
import os
exec(open(os.environ['TMPDIR']+'/mk3.py').read())
a=s.index('@njit(fastmath=True)\ndef _orn('); b=s.index('@njit(fastmath=True)\ndef _run(')
s=s[:a]+'''@njit(fastmath=True)
def _orn(V, a, tot, noise, nA, spk, buf, zeros):
    """_lif for the receptor neurons, which have no conductance and one input per glomerulus, in blocks of 8
    glomeruli (480 neurons), so that the arrays stay in the first-level cache."""
    n = np.float32(0.0)
    for q in range(0, NGLO, 8):
        for g in range(8):
            x = np.float32(tot[q + g])
            y = buf[g * NORN:(g + 1) * NORN]
            for i in range(NORN):
                y[i] = x
        b, e = q * NORN, (q + 8) * NORN
        n += _lif(V[b:e], a[b:e], buf, zeros, np.float32(0.0015), np.float32(10.0), noise[b:e], nA, spk[b:e])
    return n


'''+s[b:]
r('spk[:n_orn], buf)','spk[:n_orn], buf, zeros)')
r('''    buf = np.empty(8 * NORN, np.float32)
''','''    buf, zeros = np.empty(8 * NORN, np.float32), np.zeros(8 * NORN, np.float32)
''')
open(os.environ['TMPDIR']+'/fast/alsim.py','w').write(s)
E
python3 $TMPDIR/mk6.py; bash $TMPDIR/cmp.sh
```

```
IAA hi s 0.416 sum 51108.0 -885935.625 denorm gE 0 sPL 0
Geo lo s 0.317 sum 1185.0 -897017.5 denorm gE 0 sPL 0
Geo hi s 0.365 sum 518.0 -914846.875 denorm gE 0 sPL 0
001/fast s/trial 0.15539661049842834
identical True 0.0
```

**Agent**

Bit-identical at 1.24 times faster, but still not enough margin. Next is the breakdown of what remains, and blocking the interneurons the same way.

**Agent calls Bash**

```bash
cat > $TMPDIR/mk7.py <<'E'
import os
exec(open(os.environ['TMPDIR']+'/mk6.py').read())
# local neurons: conductance, current and step together, in blocks of 20 glomeruli (500 neurons)
r('''                e = np.float32(0.001) * sPL[g]
                q = g * NLN
                y, x_ = G[l1 + q:l1 + q + NLN], gE[n_pn + q:n_pn + q + NLN]
                for i in range(NLN):
                    y[i] = x_[i] + e + gl
                y = I[l1 + q:l1 + q + NLN]
                for i in range(NLN):
                    y[i] = np.float32(-80.0) * gl
''','''                eL[g], gL[g] = np.float32(0.001) * sPL[g], gl
''')
r('''            nl_ = _lif(V[l0:n_all], a[l0:n_all], I[l0:n_all], G[l0:n_all], np.float32(0.0005), np.float32(1.0),
                       z[l0:n_all], nA, spk[l0:n_all])
''','''            nl_ = _ln(V[l0:n_all], a[l0:n_all], gE[n_pn:], eL, gL, z[l0:n_all], nA, spk[l0:n_all], bufI, bufG)
''')
r('''    l1 = n_orn + n_pn
''','''    eL, gL = np.zeros(NGLO, np.float32), np.zeros(NGLO, np.float32)
    bufI, bufG = np.empty(20 * NLN, np.float32), np.empty(20 * NLN, np.float32)
''')
r('''@njit(fastmath=True)
def _run(''','''@njit(fastmath=True)
def _ln(V, a, gE, eL, gL, noise, nA, spk, bufI, bufG):
    """_lif for the local neurons, with their conductance and current, in blocks of 20 glomeruli (500 neurons)."""
    n = np.float32(0.0)
    for q in range(0, NGLO, 20):
        b, end = q * NLN, (q + 20) * NLN
        x = gE[b:end]
        for g in range(20):
            e, gl = eL[q + g], gL[q + g]
            for i in range(g * NLN, (g + 1) * NLN):
                bufG[i] = x[i] + e + gl
                bufI[i] = np.float32(-80.0) * gl
        n += _lif(V[b:end], a[b:end], bufI, bufG, np.float32(0.0005), np.float32(1.0), noise[b:end], nA, spk[b:end])
    return n


@njit(fastmath=True)
def _run(''')
open(os.environ['TMPDIR']+'/fast/alsim.py','w').write(s)
E
python3 $TMPDIR/mk7.py; bash $TMPDIR/cmp.sh
cat > $TMPDIR/q.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1]); import alsim as A,numpy as np
z=np.zeros((160,2)); 
for name in ('_orn','_ln','_lif','_receptors'):
    f=getattr(A,name); setattr(A,'R'+name,f)
from numba import njit
F=np.float32; r=np.random.default_rng(0)
V=np.full(9600,-60,F);a=np.zeros(9600,F);tb=r.standard_normal(2**20).astype(F);s=np.zeros(9600,F);tot=np.zeros(160);buf=np.zeros(480,F);ze=np.zeros(480,F)
o=A._orn;l=A._ln;rc=A._receptors;sm=A._sum
@njit
def t1(n,cold):
    x=F(0)
    for k in range(n):
        j=(k*7919*131)%(2**20-14400) if cold else 0
        x+=o(V0,a0,tot,tb0[j:j+9600],F(3.1),s0,buf0,ze0)
    return x
V0,a0,tb0,s0,buf0,ze0=[None]*6
E
date -u
```

**Agent calls Bash**

```bash
which perf py-spy valgrind 2>/dev/null; cat > $TMPDIR/st.py <<'E'
# time _run with single pieces removed
import sys,time,os,re
src=open(os.environ['TMPDIR']+'/fast/alsim.py').read()
import types,numpy as np
def T(name,edits):
    s=src
    for a,b in edits: assert a in s,a; s=s.replace(a,b)
    A=types.ModuleType('A'); exec(s,A.__dict__); f=np.float32
    rng=np.random.default_rng(5); h=A.hill(rng); od,_=A.experiment1_odors(rng,2); z=np.zeros_like(od[0]); st,tr=A.connections(rng); tb=A._table(rng)
    k1,k2=A.rates([(od[1],z)],[(1e-7,0.)],h); v=[]
    for j in range(4):
        s0=A._rest(True); t=time.time(); A._run(k1[0],k2[0],tb,1,st,tr,s0,900.,3000.,300.,True,False,np.zeros((840,160),f),np.zeros(1,np.int64),False); v.append(time.time()-t)
    print(name,round(min(v[1:]),3),flush=True)
T('full',[])
T('noise fixed',[('o = np.random.randint(0, table.size - n_all)','o = 0')])
T('no receptors',[('            _receptors(rb, ra, r0, tot, k1, k2)','            pass'),('            _receptors(rb, ra, r0, tot, zero, k2)','            pass')])
T('no delivery',[('            if n:\n','            if n < 0:\n')])
T('no ln',[('nl_ = _ln(','nl_ = np.float32(0.0)\n            if t < 0: _ln(')])
T('no orn',[('n = _orn(','n = np.float32(1.0)\n        if t < 0: _orn(')])
E
executed/scarano-2023/.venv/bin/python $TMPDIR/st.py
```

```
IAA hi s 0.454 sum 51108.0 -885935.625 denorm gE 0 sPL 0
Geo lo s 0.353 sum 1185.0 -897017.5 denorm gE 0 sPL 0
Geo hi s 0.400 sum 518.0 -914846.875 denorm gE 0 sPL 0
001/fast s/trial 0.168582946062088
identical False 0.016571578087907768
Sat Dec 26 17:19:17 UTC 2026
```

```
/usr/bin/perf
full 0.344
noise fixed 0.432
no receptors 0.32
no delivery 0.314
no ln 0.204
no orn 0.194
```

**Agent**

Interneuron blocking gains nothing and changes rounding, so I'm reverting that. The interneurons still cost as much as 2.4 times as many receptor neurons, so I'll find out why.

**Agent calls Bash**

```bash
python3 $TMPDIR/mk6.py
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/st.py'; s=open(p).read(); s=s[:s.index("T('full'")]
s+='''
T('full',[])
T('full',[])
T('ln lif off',[('nl_ = _lif(','nl_ = np.float32(0.0)\\n            if t < 0: _lif(')])
T('ln input loops off',[('                    y[i] = x_[i] + e + gl','                    pass'),('                    y[i] = np.float32(-80.0) * gl','                    pass')])
T('gE decay off',[('            for i in range(n_pn + n_ln):\\n','            for i in range(0):\\n')])
T('gE decay branchless',[('gE[i] = x if x > np.float32(1e-30) else np.float32(0.0)','gE[i] = max(x - np.float32(1e-30), np.float32(0.0))')])
T('no sdf-ish: pn spike scan off',[('            if np_:','            if np_ < 0:')])
T('ln spike sum off',[('            if nl_:','            if nl_ < 0:')])
'''
open(p,'w').write(s)
E
executed/scarano-2023/.venv/bin/python $TMPDIR/st.py
```

**Agent calls Bash**

```bash
sed -n 1,40p $TMPDIR/fast/alsim.py >/dev/null; cat > $TMPDIR/th.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1]); import numba; numba.set_num_threads(int(sys.argv[2]))
import alsim,numpy as np
rng=np.random.default_rng(5); od,_=alsim.experiment1_odors(rng,2); h=alsim.hill(rng); z=np.zeros_like(od[0])
P=[(od[k%2],z) for k in range(24)]; C=[(alsim.CONC[k%25],0.) for k in range(24)]
alsim.simulate_al(P[:1],C[:1],h,np.random.default_rng(1))
t=time.time(); alsim.simulate_al(P,C,h,np.random.default_rng(1)); print(sys.argv[2],'threads s/trial',round((time.time()-t)/24,3))
E
for n in 1 2 3 4; do executed/scarano-2023/.venv/bin/python $TMPDIR/th.py $TMPDIR/fast $n; done
```

```
full 0.334
full 0.329
ln lif off 0.269
ln input loops off 0.276
gE decay off 0.335
gE decay branchless 0.333
no sdf-ish: pn spike scan off 0.333
ln spike sum off 0.327
```

```
1 threads s/trial 0.366
2 threads s/trial 0.194
3 threads s/trial 0.182
4 threads s/trial 0.16
```

**Agent calls Bash**

```bash
PY=executed/scarano-2023/.venv/bin/python
F=$($PY -c "
import llvmlite.binding as l
f=l.get_host_cpu_features(); print(f.flatten())"); echo "$F" | tr , '\n' | grep -c avx512; $PY -c "
import llvmlite.binding as l;print(l.get_host_cpu_name())"
for n in 2 4; do $PY $TMPDIR/th.py $TMPDIR/fast $n; NUMBA_CPU_NAME=host NUMBA_CPU_FEATURES="$F,-prefer-256-bit" $PY $TMPDIR/th.py $TMPDIR/fast $n;  done
NUMBA_CPU_FEATURES="$F,-prefer-256-bit" bash $TMPDIR/cmp.sh
```

```
15
emeraldrapids
2 threads s/trial 0.195
'host' is not a recognized processor for this target (ignoring processor)
'host' is not a recognized processor for this target (ignoring processor)
'host' is not a recognized processor for this target (ignoring processor)
'host' is not a recognized processor for this target (ignoring processor)
'host' is not a recognized processor for this target (ignoring processor)
'host' is not a recognized processor for this target (ignoring processor)
2 threads s/trial 0.193
4 threads s/trial 0.16
'host' is not a recognized processor for this target (ignoring processor)
'host' is not a recognized processor for this target (ignoring processor)
'host' is not a recognized processor for this target (ignoring processor)
'host' is not a recognized processor for this target (ignoring processor)
'host' is not a recognized processor for this target (ignoring processor)
'host' is not a recognized processor for this target (ignoring processor)
4 threads s/trial 0.157
IAA hi s 0.404 sum 51108.0 -885935.625 denorm gE 0 sPL 0
Geo lo s 0.324 sum 1185.0 -897017.5 denorm gE 0 sPL 0
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/asm.py <<'E'
import sys,os,time; sys.path.insert(0,os.environ['TMPDIR']+'/fast'); import alsim as A,numpy as np,re
from numba import njit
F=np.float32
def mk(n): return [np.full(n,-60,F)]+[np.zeros(n,F) for _ in range(3)]
V,a,I,G=mk(4000); s=np.zeros(4000,F); z=np.random.default_rng(0).standard_normal(4000).astype(F)
A._lif(V,a,I,G,F(.0005),F(1),z,F(3.1),s)
t=list(A._lif.inspect_asm().values())[0]
print('zmm',t.count('%zmm'),'ymm',t.count('%ymm'),'xmm',t.count('%xmm'))
lif=A._lif
@njit
def rep(k,V,a,I,G,z,s):
    x=F(0)
    for _ in range(k): x+=lif(V,a,I,G,F(.0005),F(1),z,F(3.1),s)
    return x
def T(n,note):
    global V,a,I,G,s,z
    rep(1,V[:n],a[:n],I[:n],G[:n],z[:n],s[:n]); t=time.time(); rep(20000,V[:n],a[:n],I[:n],G[:n],z[:n],s[:n]); print(note,n,'ns/neuron-step %.3f'%((time.time()-t)/20000/n*1e9))
for n in (480,500,4000): T(n,'zero')
G[:]=1e-3; a[:]=.3; T(4000,'nonzero')
E
executed/scarano-2023/.venv/bin/python $TMPDIR/asm.py
cd $TMPDIR && perf stat -e cycles,instructions,fp_assist.any,assists.fp true 2>&1 | tail -8; cd - >/dev/null
```

```
zmm 0 ymm 140 xmm 320
zero 480 ns/neuron-step 0.379
zero 500 ns/neuron-step 0.379
zero 4000 ns/neuron-step 0.643
nonzero 4000 ns/neuron-step 0.643
                                  \___ Bad event name

Unable to find event on a PMU of 'fp_assist.any'
Run 'perf list' for a list of valid events

 Usage: perf stat [<options>] [<command>]

    -e, --event <event>   event selector. use 'perf list' to list available events
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mk8.py <<'E'
import os
exec(open(os.environ['TMPDIR']+'/mk6.py').read())
a=s.index('@njit(fastmath=True)\ndef _orn('); b=s.index('@njit(fastmath=True)\ndef _run(')
C=os.environ.get('CC','c')
s=s[:a]+'''@njit(fastmath=True)
def _orn(V, a, tot, noise, nA, fired, inp, zeros, s):
    """_lif for the receptor neurons, which have no conductance and one input per glomerulus, in blocks of 8
    glomeruli (480 neurons), so that the arrays stay in the first-level cache. Puts the numbers of the neurons
    that spike in `fired` and returns how many there are."""
    m = 0
    for q in range(0, NGLO, 8):
        for g in range(8):
            x = np.float32(tot[q + g])
            y = inp[g * NORN:(g + 1) * NORN]
            for i in range(NORN):
                y[i] = x
        b, e = q * NORN, (q + 8) * NORN
        n = _lif(V[b:e], a[b:e], inp, zeros, np.float32(0.0015), np.float32(10.0), noise[b:e], nA, s)
        if n:
            for j in range(0, 480, 32):
                if _sum(s[j:j + 32]) != 0:
                    for i in range(j, j + 32):
                        if s[i] != 0:
                            fired[m] = b + i
                            m += 1
    return m


'''+s[b:]
r('''z[:n_orn], nA, spk[:n_orn], buf, zeros)''','''z[:n_orn], nA, fired, buf, zeros, s_orn)''')
r('''    buf, zeros =''','''    fired, s_orn = np.empty(n_orn, np.int64), np.empty(8 * NORN, np.float32)
    buf, zeros =''')
i=s.index('                for q in range(0, n_orn, 64)'); j=s.index('            if np_:',i)
s=s[:i]+'''                for q in range(n):
                    i = fired[q]
                    for j in range(start[i], start[i + 1]):
                        gE[trg[j]] += np.float32(0.008)
'''+s[j:]
open(os.environ['TMPDIR']+'/fast/alsim.py','w').write(s)
E
python3 $TMPDIR/mk8.py; bash $TMPDIR/cmp.sh
cat >> $TMPDIR/st.py <<'E'
E
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/st.py'; s=open(p).read(); s=s[:s.index("T('full'")]
s+='''
T('full',[])
T('noise window small',[('o = np.random.randint(0, table.size - n_all)','o = np.random.randint(0, 40000)')])
T('gE decay+flush simple',[('gE[i] = x if x > np.float32(1e-30) else np.float32(0.0)','gE[i] = x')])
'''
open(p,'w').write(s)
E
executed/scarano-2023/.venv/bin/python $TMPDIR/st.py; date -u
```

```
IAA hi s 0.391 sum 51108.0 -885935.625 denorm gE 0 sPL 0
Geo lo s 0.290 sum 1185.0 -897017.5 denorm gE 0 sPL 0
Geo hi s 0.337 sum 518.0 -914846.875 denorm gE 0 sPL 0
001/fast s/trial 0.14578049629926682
identical True 0.0
full 0.289
noise window small 0.276
gE decay+flush simple 0.294
Sat Dec 26 17:24:01 UTC 2026
```

**Agent**

Down to 0.146 s per trial, still bit-identical. Same treatment for the interneurons.

**Agent calls Bash**

```bash
cat > $TMPDIR/mk9.py <<'E'
import os
exec(open(os.environ['TMPDIR']+'/mk8.py').read())
form={'a':'x[i] + e + gl','b':'x[i] + c','d':'(x[i] + gl) + e'}[os.environ.get('FM','a')]
a=s.index('                q = g * NLN\n                y, x_'); b=s.index('            p0, l0 =')
s=s[:a]+'                eL[g], gL[g] = e, gl\n'+s[b:]
r('''            nl_ = _lif(V[l0:n_all], a[l0:n_all], I[l0:n_all], G[l0:n_all], np.float32(0.0005), np.float32(1.0),
                       z[l0:n_all], nA, spk[l0:n_all])
            for i in range(n_pn + n_ln):
''','''            nl_ = _ln(V[l0:n_all], a[l0:n_all], gE[n_pn:], dE, eL, gL, z[l0:n_all], nA, lng, bufI, bufG, bufs)
            for i in range(n_pn):
''')
r('''                for g in range(NGLO):
                    lng[g] = _sum(spk[l0 + g * NLN:l0 + (g + 1) * NLN])
''','')
r('''    l1 = n_orn + n_pn
''','''    eL, gL = np.zeros(NGLO, np.float32), np.zeros(NGLO, np.float32)
    bufI, bufG, bufs = np.empty(20 * NLN, np.float32), np.empty(20 * NLN, np.float32), np.empty(20 * NLN, np.float32)
''')
r('''@njit(fastmath=True)
def _run(''','''@njit(fastmath=True)
def _ln(V, a, gE, dE, eL, gL, noise, nA, count, bufI, bufG, s):
    """_lif for the local neurons in blocks of 20 glomeruli (500 neurons), with their conductance and current
    before the step and the decay of their excitation after it. Puts the spikes of each glomerulus in `count`."""
    n = np.float32(0.0)
    for q in range(0, NGLO, 20):
        b, end = q * NLN, (q + 20) * NLN
        x = gE[b:end]
        for g in range(20):
            e, gl = eL[q + g], gL[q + g]
            c = e + gl
            k = np.float32(-80.0) * gl
            for i in range(g * NLN, (g + 1) * NLN):
                bufG[i] = FORM
            for i in range(g * NLN, (g + 1) * NLN):
                bufI[i] = k
        m = _lif(V[b:end], a[b:end], bufI, bufG, np.float32(0.0005), np.float32(1.0), noise[b:end], nA, s)
        n += m
        for g in range(20):
            count[q + g] = _sum(s[g * NLN:(g + 1) * NLN]) if m else np.float32(0.0)
        for i in range(x.size):
            y = x[i] * dE          # see the decay of the projection neurons' excitation
            x[i] = y if y > np.float32(1e-30) else np.float32(0.0)
    return n


@njit(fastmath=True)
def _run('''.replace('FORM',form))
open(os.environ['TMPDIR']+'/fast/alsim.py','w').write(s)
E
for f in a b; do echo form $f; FM=$f python3 $TMPDIR/mk9.py; bash $TMPDIR/cmp.sh; done
```

```
form a
IAA hi s 0.403 sum 51108.0 -885935.625 denorm gE 0 sPL 0
Geo lo s 0.300 sum 1185.0 -897017.5 denorm gE 0 sPL 0
Geo hi s 0.347 sum 518.0 -914846.875 denorm gE 0 sPL 0
001/fast s/trial 0.15409638732671738
identical False 0.016571578087907768
form b
IAA hi s 0.411 sum 51108.0 -885935.625 denorm gE 0 sPL 0
Geo lo s 0.306 sum 1185.0 -897017.5 denorm gE 0 sPL 0
Geo hi s 0.356 sum 518.0 -914846.875 denorm gE 0 sPL 0
001/fast s/trial 0.15282253921031952
identical False 0.016571578087907768
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mk10.py <<'E'
import os
exec(open(os.environ['TMPDIR']+'/mk8.py').read())
a=s.index('                q = g * NLN\n                y, x_'); b=s.index('            p0, l0 =')
s=s[:a]+'''                for i in range(NLN):
                    G_ln[g, i] = gE_ln[g, i] + e + gl
                k = np.float32(-80.0) * gl
                for i in range(NLN):
                    I_ln[g, i] = k
'''+s[b:]
r('''    l1 = n_orn + n_pn
''','''    if with_al:     # the local neurons' part of these arrays, one row per glomerulus
        l1 = n_orn + n_pn
        G_ln, I_ln, gE_ln = (G[l1:].reshape(NGLO, NLN), I[l1:].reshape(NGLO, NLN), gE[n_pn:].reshape(NGLO, NLN))
''')
open(os.environ['TMPDIR']+'/fast/alsim.py','w').write(s)
E
python3 $TMPDIR/mk10.py; bash $TMPDIR/cmp.sh
cat > $TMPDIR/sdf.py <<'E'
import time,numpy as np
from numba import njit
@njit
def f(bins,kernel,h,nb):
    o=0.
    for g in range(160):
        sdf=np.zeros(nb)
        for b in range(nb):
            if bins[b,g]>0:
                for q in range(max(0,b-h),min(nb,b+h+1)): sdf[q]+=bins[b,g]*kernel[q-b+h]
        o+=sdf.max()
    return o
b=np.ones((840,160),np.float32);k=np.ones(121);f(b,k,60,840);t=time.time();f(b,k,60,840);print('sdf worst s',time.time()-t)
E
executed/scarano-2023/.venv/bin/python $TMPDIR/sdf.py
```

```
IAA hi s 0.405 sum 51108.0 -885935.625 denorm gE 0 sPL 0
Geo lo s 0.306 sum 1185.0 -897017.5 denorm gE 0 sPL 0
Geo hi s 0.354 sum 518.0 -914846.875 denorm gE 0 sPL 0
001/fast s/trial 0.14715895056724548
identical True 0.0
sdf worst s 0.017685651779174805
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mk11.py <<'E'
import os
exec(open(os.environ['TMPDIR']+'/mk8.py').read())
r('''        V[i] += s * (np.float32(-70.0) - V[i])
    for i in range(V.size):
        a[i]''','''        V[i] += s * (np.float32(-70.0) - V[i])
        a[i]''')
r('+ np.float32(0.5) * spk[i]','+ np.float32(0.5) * s')
open(os.environ['TMPDIR']+'/fast/alsim.py','w').write(s)
E
python3 $TMPDIR/mk11.py; bash $TMPDIR/cmp.sh; python3 $TMPDIR/mk8.py; bash $TMPDIR/cmp.sh; date -u
```

```
IAA hi s 0.409 sum 51108.0 -885935.625 denorm gE 0 sPL 0
Geo lo s 0.305 sum 1185.0 -897017.5 denorm gE 0 sPL 0
Geo hi s 0.354 sum 518.0 -914846.875 denorm gE 0 sPL 0
001/fast s/trial 0.14328093826770782
identical False 0.06650108386222087
IAA hi s 0.402 sum 51108.0 -885935.625 denorm gE 0 sPL 0
Geo lo s 0.303 sum 1185.0 -897017.5 denorm gE 0 sPL 0
Geo hi s 0.351 sum 518.0 -914846.875 denorm gE 0 sPL 0
001/fast s/trial 0.14679041504859924
identical True 0.0
Sat Dec 26 17:26:42 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mk12.py <<'E'
import os
exec(open(os.environ['TMPDIR']+'/mk8.py').read())
PARTS=os.environ.get('PT','rif')
if 'r' in PARTS:
    a=s.index('    for g in range(NGLO):\n        for c in range(2):\n            rb[c, g]'); b=s.index('@njit(fastmath=True)\ndef _orn(') if s.index('@njit(fastmath=True)\ndef _orn(')>a else None
    e=s.index('@njit',a)
    s=s[:a]+'''    for c in range(2):
        if not used[c]:       # a channel without an odour stays at zero
            continue
        b_, a_, k1_, k2_ = rb[c], ra[c], k1[c], k2[c]
        for g in range(NGLO):
            x = b_[g] + DT * (k1_[g] * r0[g] - 0.025 * b_[g] + 0.025 * a_[g] - k2_[g] * b_[g])
            b_[g] = x if x < 1.0 else 1.0
        for g in range(NGLO):
            x = a_[g] + DT * (k2_[g] * b_[g] - 0.025 * a_[g])
            a_[g] = x if x < 1.0 else 1.0
    b0, b1, a0, a1 = rb[0], rb[1], ra[0], ra[1]
    for g in range(NGLO):
        x = a0[g] + a1[g]
        x = x if x < 1.0 else 1.0
        y = b0[g] + b1[g]
        y = 1.0 - (y if y < 1.0 else 1.0) - x
        tot[g] = x
        r0[g] = y if y > 0.0 else 0.0


'''+s[e:]
    r('def _receptors(rb, ra, r0, tot, k1, k2):','def _receptors(rb, ra, r0, tot, k1, k2, used):')
    r('_receptors(rb, ra, r0, tot, k1, k2)\n','_receptors(rb, ra, r0, tot, k1, k2, used)\n')
    r('_receptors(rb, ra, r0, tot, zero, k2)','_receptors(rb, ra, r0, tot, zero, k2, used)')
    r('    lng = np.zeros(NGLO, np.float32)\n','    lng = np.zeros(NGLO, np.float32)\n    used = np.array([k1[c].max() > 0 for c in range(2)])\n')
if 'f' in PARTS:   # ORN fill, 64 wide
    r('''            y = inp[g * NORN:(g + 1) * NORN]
            for i in range(NORN):
                y[i] = x
''','''            for i in range(64):         # 4 more than needed, a multiple of the vector length; the next one overwrites them
                wide[g * NORN + i] = x
''')
    r('fired, inp, zeros, s):','fired, wide, zeros, s):')
    r('''    m = 0
''','''    m = 0
    inp = wide[:8 * NORN]
''')
    r('buf, zeros = np.empty(8 * NORN, np.float32)','buf, zeros = np.empty(8 * NORN + 4, np.float32)')
if 'i' in PARTS:
    a=s.index('                q = g * NLN\n                y, x_'); b=s.index('            p0, l0 =')
    s=s[:a]+'''                c, k = e + gl, np.float32(-80.0) * gl
                for i in range(32):             # 7 more than needed, as in _orn
                    wG[g * NLN + i] = c
                for i in range(32):
                    wI[g * NLN + i] = k
            for i in range(n_ln):
                gLN[i] = xLN[i] + wG[i]
'''+s[b:]
    r('a[l0:n_all], I[l0:n_all], G[l0:n_all], np.float32(0.0005)','a[l0:n_all], wI[:n_ln], gLN, np.float32(0.0005)')
    r('''    l1 = n_orn + n_pn
''','''    wG, wI, gLN, xLN = np.empty(n_ln + 7, np.float32), np.empty(n_ln + 7, np.float32), np.empty(n_ln, np.float32), gE[n_pn:]
''')
open(os.environ['TMPDIR']+'/fast/alsim.py','w').write(s)
E
for p in r rf rif; do echo parts $p; PT=$p python3 $TMPDIR/mk12.py && bash $TMPDIR/cmp.sh; done; date -u
```

```
parts r
IAA hi s 0.392 sum 51108.0 -885935.625 denorm gE 0 sPL 0
Geo lo s 0.292 sum 1185.0 -897017.5 denorm gE 0 sPL 0
Geo hi s 0.336 sum 518.0 -914846.875 denorm gE 0 sPL 0
001/fast s/trial 0.13872132450342178
identical True 0.0
parts rf
IAA hi s 0.391 sum 51108.0 -885935.625 denorm gE 0 sPL 0
Geo lo s 0.292 sum 1185.0 -897017.5 denorm gE 0 sPL 0
Geo hi s 0.338 sum 518.0 -914846.875 denorm gE 0 sPL 0
001/fast s/trial 0.14024866372346878
identical True 0.0
parts rif
IAA hi s 0.412 sum 51108.0 -885935.625 denorm gE 0 sPL 0
Geo lo s 0.311 sum 1185.0 -897017.5 denorm gE 0 sPL 0
Geo hi s 0.357 sum 518.0 -914846.875 denorm gE 0 sPL 0
001/fast s/trial 0.14905187487602234
identical True 0.0
Sat Dec 26 17:28:25 UTC 2026
```

**Agent calls Bash**

```bash
PT=r python3 $TMPDIR/mk12.py; cat /proc/sys/kernel/perf_event_paranoid; which objdump gdb
cat > $TMPDIR/pf.py <<'E'
import sys,os,time,subprocess,signal,collections,ctypes; sys.path.insert(0,os.environ['TMPDIR']+'/fast')
import alsim as A,numpy as np
f=np.float32; T=os.environ['TMPDIR']
rng=np.random.default_rng(5); h=A.hill(rng); od,_=A.experiment1_odors(rng,2); z=np.zeros_like(od[0]); st,tr=A.connections(rng); tb=A._table(rng)
k1,k2=A.rates([(od[1],z)],[(1e-7,0.)],h)
def go(): A._run(k1[0],k2[0],tb,1,st,tr,A._rest(True),900.,3000.,300.,True,False,np.zeros((840,160),f),np.zeros(1,np.int64),False)
go()
p=subprocess.Popen(['perf','record','-q','-e','cpu-clock','-F','4000','-p',str(os.getpid()),'-o',T+'/perf.data'],stderr=subprocess.PIPE); time.sleep(.7)
for _ in range(8): go()
p.send_signal(signal.SIGINT); print(p.communicate()[1][-300:])
o=subprocess.run(['perf','script','-i',T+'/perf.data','-F','ip,sym'],capture_output=True,text=True).stdout.split('\n')
c=collections.Counter(int(l.split()[0],16) for l in o if l.strip()); n=sum(c.values()); print('samples',n)
if n:
    lo=min(x for x,_ in c.most_common(200)); reg=collections.Counter()
    for x,k in c.items(): reg[x//64*64]+=k
    for x,k in reg.most_common(30): print(hex(x),round(100*k/n,1))
    hot=reg.most_common(1)[0][0]
    a=min(x for x,_ in reg.most_common(30) if abs(x-hot)<200000); b=max(x for x,_ in reg.most_common(30) if abs(x-hot)<200000)+128
    open(T+'/code.bin','wb').write(ctypes.string_at(a,b-a)); print('base',hex(a),b-a)
    import json; json.dump({str(k):v for k,v in c.items()},open(T+'/ips.json','w'))
E
executed/scarano-2023/.venv/bin/python $TMPDIR/pf.py
```

```
4
/usr/bin/objdump
b'isallow raw and ftrace function tracepoint access\n>= 1: Disallow CPU event access\n>= 2: Disallow kernel profiling\nTo make the adjusted perf_event_paranoid setting permanent preserve it\nin /etc/sysctl.conf (e.g. kernel.perf_event_paranoid = <setting>)\nError:\nFailure to open any events for recording.\n'
samples 0
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mk13.py <<'E'
import os
os.environ['PT']='r'
exec(open(os.environ['TMPDIR']+'/mk12.py').read())
P=os.environ.get('Q','ls')
if 'l' in P:
    a=s.index('                q = g * NLN\n                y, x_'); b=s.index('            p0, l0 =')
    s=s[:a]+'                cL[g], kL[g] = e + gl, np.float32(-80.0) * gl\n'+s[b:]
    a=s.index('            nl_ = _lif('); b=s.index('            for i in range(n_pn + n_ln):')
    s=s[:a]+'''            nl_ = np.float32(0.0)
            for q in range(0, NGLO, 20):
                for g in range(20):
                    c, k = cL[q + g], kL[q + g]
                    for i in range(32):
                        wG[g * NLN + i] = c
                    for i in range(32):
                        wI[g * NLN + i] = k
                b, e_ = q * NLN, (q + 20) * NLN
                x_ = gE[n_pn + b:n_pn + e_]
                for i in range(500):
                    gLN[i] = x_[i] + wG[i]
                nl_ += _lif(V[l0 + b:l0 + e_], a[l0 + b:l0 + e_], wI[:500], gLN, np.float32(0.0005), np.float32(1.0),
                            z[l0 + b:l0 + e_], nA, spk[l0 + b:l0 + e_])
'''+s[b:]
    r('''    l1 = n_orn + n_pn
''','''    cL, kL = np.zeros(NGLO, np.float32), np.zeros(NGLO, np.float32)
    wG, wI, gLN = np.empty(507, np.float32), np.empty(507, np.float32), np.empty(500, np.float32)
''')
if 's' in P:
    r('''    for k in prange(n):
''','''    for j in prange(n):
        k = order[j]
''')
    r('''    h = kernel.size // 2
''','''    h = kernel.size // 2
    order = np.array([k for i in range(16) for k in range(i, n, 16)])     # spreads slow and fast trials over the threads
''')
open(os.environ['TMPDIR']+'/fast/alsim.py','w').write(s)
E
cat > $TMPDIR/real.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1]); import alsim,numpy as np
rng=np.random.default_rng(3396424335); od,_=alsim.experiment1_odors(rng,100); h=alsim.hill(rng); z=np.zeros_like(od[0])
P=[(o,z) for o in od[:8] for _ in alsim.CONC]; C=[(c,0.) for _ in range(8) for c in alsim.CONC]
alsim.simulate_al(P[:1],C[:1],h,np.random.default_rng(1)); t=time.time(); m,x=alsim.simulate_al(P,C,h,np.random.default_rng(1)); print('real 200 trials s/trial %.4f'%((time.time()-t)/200)); np.savez(sys.argv[2],m=m,x=x)
E
PY=executed/scarano-2023/.venv/bin/python
for q in none l s ls; do echo == $q; Q=$q python3 $TMPDIR/mk13.py; bash $TMPDIR/cmp.sh | tail -2;  [ $q != l ] && $PY $TMPDIR/real.py $TMPDIR/fast $TMPDIR/r_$q.npz; done; date -u
```

```
== none
001/fast s/trial 0.13902316242456436
identical True 0.0
real 200 trials s/trial 0.1360
== l
001/fast s/trial 0.1372136026620865
identical True 0.0
== s
001/fast s/trial 0.1373906508088112
identical True 0.0
real 200 trials s/trial 0.1334
== ls
001/fast s/trial 0.1362011432647705
identical True 0.0
real 200 trials s/trial 0.1326
Sat Dec 26 17:32:39 UTC 2026
```

**Agent calls Bash**

```bash
PY=executed/scarano-2023/.venv/bin/python
F=$($PY -c "
import llvmlite.binding as l
print(l.get_host_cpu_features().flatten())"); N=$($PY -c "
import llvmlite.binding as l;print(l.get_host_cpu_name())")
for r in 1 2; do
$PY $TMPDIR/real.py $TMPDIR/fast $TMPDIR/ra.npz
NUMBA_CPU_NAME=$N NUMBA_CPU_FEATURES="$F,-prefer-256-bit" $PY $TMPDIR/real.py $TMPDIR/fast $TMPDIR/rb.npz
done
$PY -c "
import numpy as np,os
t=os.environ['TMPDIR'];a=np.load(t+'/ra.npz');b=np.load(t+'/rb.npz');c=np.load(t+'/r_none.npz');print([np.array_equal(a[k],q[k]) for q in (b,c) for k in 'mx'])"
$PY $TMPDIR/real.py entries/scarano-2023 $TMPDIR/rc.npz; $PY -c "
import numpy as np,os
t=os.environ['TMPDIR'];a=np.load(t+'/ra.npz');c=np.load(t+'/rc.npz');print('against the original module',[np.array_equal(a[k],c[k]) for k in 'mx'])"
```

```
real 200 trials s/trial 0.1330
real 200 trials s/trial 0.1246
real 200 trials s/trial 0.1335
real 200 trials s/trial 0.1262
[False, False, True, True]
real 200 trials s/trial 0.1854
against the original module [True, True]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/orn.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); import alsim,numpy as np
np.save(sys.argv[2],np.array([alsim.experiment3(np.random.default_rng(605425901),shift=5,reset=r) for r in (False,True)]))
E
PY=executed/scarano-2023/.venv/bin/python; for a in entries/scarano-2023:o1 $TMPDIR/fast:o2; do $PY $TMPDIR/orn.py ${a%:*} $TMPDIR/${a#*:}.npy; done
$PY -c "
import numpy as np,os
t=os.environ['TMPDIR'];a,b=np.load(t+'/o1.npy'),np.load(t+'/o2.npy');print('receptor counts identical',np.array_equal(a,b),a[:,14])"
diff entries/scarano-2023/alsim.py $TMPDIR/fast/alsim.py
```

```
receptor counts identical True [442229 435926]
122c122
< def _receptors(rb, ra, r0, tot, k1, k2):
---
> def _receptors(rb, ra, r0, tot, k1, k2, used):
123a124,134
>     for c in range(2):
>         if not used[c]:       # a channel without an odour stays at zero
>             continue
>         b_, a_, k1_, k2_ = rb[c], ra[c], k1[c], k2[c]
>         for g in range(NGLO):
>             x = b_[g] + DT * (k1_[g] * r0[g] - 0.025 * b_[g] + 0.025 * a_[g] - k2_[g] * b_[g])
>             b_[g] = x if x < 1.0 else 1.0
>         for g in range(NGLO):
>             x = a_[g] + DT * (k2_[g] * b_[g] - 0.025 * a_[g])
>             a_[g] = x if x < 1.0 else 1.0
>     b0, b1, a0, a1 = rb[0], rb[1], ra[0], ra[1]
125,130c136,165
<         for c in range(2):
<             rb[c, g] = min(1.0, rb[c, g] + DT * (k1[c, g] * r0[g] - 0.025 * rb[c, g] + 0.025 * ra[c, g]
[... 116 more lines not kept]
```

**Agent**

Both paths are identical. I'll install it with explanatory comments, re-verify the installed file, then start the run. It should finish at about 19:10.

**Agent calls Bash**

```bash
cat > $TMPDIR/inst.py <<'E'
import os,yaml
s=open(os.environ['TMPDIR']+'/fast/alsim.py').read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r('''- All-to-all inhibition is summed per glomerulus, which is the same arithmetic as the dense matrix.
''','''- All-to-all inhibition is summed per glomerulus, which is the same arithmetic as the dense matrix.
The neurons are stepped in blocks that fit the processor's first-level cache. This changes only the speed: the
responses were identical, bit for bit, to those of an earlier version without blocks.
''')
r('''            nl_ = np.float32(0.0)
''','''            nl_ = np.float32(0.0)
            # Blocks of 20 glomeruli (500 local neurons). Each glomerulus writes 32 inputs, 7 more than it has
            # neurons, as a multiple of the vector length is fast; the next glomerulus overwrites them.
''')
open('entries/scarano-2023/alsim.py','w').write(s)
F='attempts/scarano-2023-01.yaml'; d=yaml.safe_load(open(F))
v=d['verifications'][1]; a='No outcome changed'; assert v['reviewed'].count(a)==1
v['reviewed']=v['reviewed'].replace(a,'Not asked for, the simulator alsim.py was made faster, as the notebook with 100 odours went over 60 minutes on a slower machine; on 200 trials and on the receptor neuron counts its results are identical to those of the reviewed version. '+a)
open(F,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
E
python3 $TMPDIR/inst.py
PY=executed/scarano-2023/.venv/bin/python
PYTHONDONTWRITEBYTECODE=1 $PY $TMPDIR/real.py entries/scarano-2023 $TMPDIR/ri.npz
$PY -c "
import numpy as np,os
t=os.environ['TMPDIR'];a=np.load(t+'/ri.npz');c=np.load(t+'/rc.npz');print([np.array_equal(a[k],c[k]) for k in 'mx'])"
ls entries/scarano-2023; git status --short entries; mkdir -p $TMPDIR/keep; cp executed/scarano-2023/*.ipynb $TMPDIR/keep/; python3 tools/entry.py check entries/scarano-2023; date -u
```

**Agent calls Bash**

```bash
python3 tools/entry.py all entries/scarano-2023; echo exit $?; date -u
```

```
real 200 trials s/trial 0.1332
[True, True]
README.md
__pycache__
alsim.py
bees.py
data_scarano_2023.ipynb
entry.yaml
model_odours_scarano_2023.ipynb
model_scans_scarano_2023.ipynb
requirements.in
requirements.lock.txt
 M entries/scarano-2023/README.md
 M entries/scarano-2023/alsim.py
 M entries/scarano-2023/data_scarano_2023.ipynb
 M entries/scarano-2023/entry.yaml
 M entries/scarano-2023/model_odours_scarano_2023.ipynb
 M entries/scarano-2023/model_scans_scarano_2023.ipynb
0 error(s)
Sat Dec 26 17:37:51 UTC 2026
```

```
Installed kernelspec registry-scarano-2023 in executed/scarano-2023/.venv/share/jupyter/kernels/registry-scarano-2023
0 error(s)
pass  data_scarano_2023.ipynb  (34 s)
pass  model_odours_scarano_2023.ipynb  (3387 s)
pass  model_scans_scarano_2023.ipynb  (2094 s)
exit 0
Sat Dec 26 19:10:04 UTC 2026
```

**Agent**

All three notebooks pass. The 100-odour one took 56 minutes, as estimated. Now I'll compare the new outputs with the verified ones and with my text.

**Agent calls Bash**

```bash
sed -n 585,614p tools/entry.py
for n in model_odours model_scans data; do python3 $TMPDIR/dump.py executed/scarano-2023/${n}_scarano_2023.ipynb > $TMPDIR/new_$n.txt; done
grep -n "min$" $TMPDIR/new_model_*.txt | tail -8
grep -A14 "^the odour: runs\|^window of figure3" $TMPDIR/new_model_odours.txt | head -20
grep -A45 "^--- out: == as in" $TMPDIR/new_model_scans.txt
git diff --no-index --stat $TMPDIR/keep executed/scarano-2023 -- | tail -4
grep -c . $TMPDIR/new_data.txt; grep -n "REPEATS\|with the same number of dyads" $TMPDIR/new_data.txt; date -u
```

```
if differ:
        for f, text in saved.items():
            (entry_dir / f).write_text(text)
        print(f"Python {version} changes what the claims print; the entry stays where it was:", file=sys.stderr)
        for d in differ:
            print(f"  {d}", file=sys.stderr)
        return 1
    print(f"{entry_dir.name}: every claim prints the same on Python {version}; entry.yaml and the lock now use it")
    return 0


def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/chk.py <<'E'
import json,re,os
# old verified outputs of the model claims (verifier's copies are gone; compare with the numbers printed in this session's transcript of them)
new={n:open(f"{os.environ['TMPDIR']}/new_{n}.txt").read() for n in ('model_odours','model_scans')}
old_mo='''3396424335          12.5  3.16e-06          1.1        0.798           0.064  -2.98           227          205 -0.245  True
3396433335            13  3.16e-06         1.55        0.837          0.0645  -3.21           221          203 -0.211  True
a          i     avg  -0.900 -0.917 -0.873        -0.897        10                  -0.688 -0.862    True
                 max  -0.844 -0.873 -0.809        -0.830        10                  -0.692 -0.802    True
b'         i     avg  -0.846 -0.866 -0.812        -0.824        10                  -0.413 -0.862    True
3396430335          10.3          1.46  0.141  True                    1  True      203              -43.8             0.213      69  False                     12.5
9         199.06     -65.45      -100.10                 3            0.02            0.58
8                         -3.58                                7
10                        -9.64                                7'''
old_ms='''152641511         odour              9                      9           9                2.99                   0.231                  0.506 reproduced
152645511 figure3.ipynb              9                      9           9                2.99                   0.222                  0.513 reproduced
        k2 0.006   -0.06  -0.11  -0.36  -1.09  -2.54  -4.61  -9.38 -15.87  -4.29  -1.37  -1.38
[0.9934 0.9583 0.8787 0.7605] to [0.9953 0.9611 0.8812 0.7635]
[0.9796 0.9264 0.8615 0.8135] to [0.9831 0.9307 0.8652 0.8163]
(a) k2 0.003 kHz 5           0.584    0.408               0.986               0.904                0.691'''
sq=lambda s: re.sub(r'\s+',' ',s).strip()
for n,o in (('model_odours',old_mo),('model_scans',old_ms)):
    t=sq(new[n]); print(n,[sq(l) in t for l in o.split('\n')])
E
python3 $TMPDIR/chk.py; python3 tools/entry.py all entries/scarano-2023; git status --short | grep -v '^??'; git diff --stat
```

```
model_odours [True, True, True, True, True, True, True, True, True]
model_scans [True, True, True, True, True, True]
0 error(s)
pass  data_scarano_2023.ipynb  (34 s, reused)
pass  model_odours_scarano_2023.ipynb  (3387 s, reused)
pass  model_scans_scarano_2023.ipynb  (2094 s, reused)
reused the executed copies of 2026-12-26 19:10 UTC: nothing the run reads has changed since (hash 6d188c571d68). Nothing was executed and no environment was built; --fresh runs it again.
 M attempts/scarano-2023-01.yaml
 M entries/scarano-2023/README.md
 M entries/scarano-2023/alsim.py
 M entries/scarano-2023/data_scarano_2023.ipynb
 M entries/scarano-2023/entry.yaml
 M entries/scarano-2023/model_odours_scarano_2023.ipynb
 M entries/scarano-2023/model_scans_scarano_2023.ipynb
 M questions/scarano-2023.yaml
 attempts/scarano-2023-01.yaml                      | 292 +++++++++++++++++++--
 entries/scarano-2023/README.md                     |  16 +-
 entries/scarano-2023/alsim.py                      | 114 +++++---
 entries/scarano-2023/data_scarano_2023.ipynb       | 106 ++++++--
 entries/scarano-2023/entry.yaml                    |   4 +-
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
F='attempts/scarano-2023-01.yaml'; d=yaml.safe_load(open(F)); v=d['verifications'][1]
a='(now about 50 and 35 minutes)'; assert a in v['reviewed']
v['reviewed']=v['reviewed'].replace(a,'(now about 50 and 35 minutes; the final run took 56 and 35, on a slower machine)')
open(F,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
b=yaml.safe_load(__import__('subprocess').check_output(['git','show','HEAD:'+F]))
print([o['outcome'] for o in b['outcomes']]==[o['outcome'] for o in d['outcomes']], b['verifications'][0]==d['verifications'][0], len(d['verifications'][1]['results']))
import collections; print(collections.Counter(o['outcome'] for o in d['outcomes']))
E
python3 tools/entry.py check entries/scarano-2023; python3 tools/entry.py run entries/scarano-2023 | tail -1; grep -nE "—|\brather\b" attempts/scarano-2023-01.yaml entries/scarano-2023/{README.md,alsim.py,*.ipynb} questions/scarano-2023.yaml; date -u
```

```
True True 32
Counter({'reproduced': 27, 'partially_reproduced': 5})
0 error(s)
reused the executed copies of 2026-12-26 19:10 UTC: nothing the run reads has changed since (hash 6d188c571d68). Nothing was executed and no environment was built; --fresh runs it again.
Sat Dec 26 19:10:56 UTC 2026
```

**Agent**

Round 2 is recorded for `scarano-2023-01`. **No outcome changed and none is proposed to change:** 27 claims are reproduced and 5 partially reproduced, and the verifier agreed with all 32. The full re-run and the entry check pass. The verified model results I spot-checked are unchanged.

**Outputs added**
- **Averaging windows:** the four neighbouring windows are now shown for the five imaging claims that lacked them, and for the geosmin response that vanishes at 10^-3. No outcome changes. For geosmin against the floral odours that rests on reading (b); under reading (a), which is at noise level, geosmin ties with a floral odour.
- **Receptor reset (figs7):** the variant is now run, and every part gives the same result. The finding now says that the projection neuron claims were not rerun with it.
- **Code's averaging window (fig4e):** every part gives the same result in all ten runs.
- **Stinging days:** all 32 days have equal numbers of dyads in every group, so that sentence stands.
- **Duplicates:** the check now covers the EAG and stinging files. Eight stinging rows from 17 August 2020 match another row exactly. The file cannot show whether they are true repeats, and they are outside the main sample.

**Text corrected**
- Glomerulus 43 leaves the tolerance in three of the four neighbouring windows.
- Part (iii) of fig4e holds in 7 of 10 runs with the strongest 8 or 10 glomeruli.
- The README now lists three partial outcomes that depend on a choice the paper leaves open, not two.
- I also fixed the statement on frames 30 to 60, the decimals in figs1f and the run times.

**Simulator change you didn't ask for:** the first full run failed because the 100-odour notebook passed the 60-minute limit on this slower machine. I made `alsim.py` about 1.4 times faster. Its results were identical to the old version on 200 trials and on the receptor counts I compared. The notebook now takes 56 minutes here, still close to the limit. The README says about 50, and the record gives the measured time.

**Not done, and why**
- **fig4e wording:** whether the claims file misreads the paper's sentence is still a question for a reader. I updated it in `questions/scarano-2023.yaml`.
- **Limits of the deposited data:** the three EAG ties and the 4 bees against 7 for glomerulus 43 cannot be settled from the files.
- **Critical findings:** none is rated critical, so there were none to record for this round.

Nothing was committed or pushed.

## End of run

51 turns, 234 minutes, $7.53 at API prices, result: success.
