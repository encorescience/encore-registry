# zhu-2026 · author-revise-1 · run 52222742904

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/zhu-2026 paper | head -80; wc docs/protocol.md transcripts/zhu-2026/*; cat transcripts/zhu-2026/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5d39422d-73f7-4eed-93de-f827823d35c1/tool-results/b8hcimbia.txt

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
Mon Dec 28 04:43:57 UTC 2026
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
paper
papers
pnpm-lock.yaml
protocol.lock
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,430p docs/protocol.md
```

```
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

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 366 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 430,819p docs/protocol.md
```

```
Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
  2026-11-06 an author run was killed nine times this way, each time on its
  full run, by a helper that read four sequencing libraries at once into
  lists of lines. The runner now ends the largest Python process when
  almost no memory is free: a command that stops with `Terminated` or
  `Killed` was using too much, so read less at once before running it again.
- **Develop on a subset.** Build and debug each analysis on one or two
  sessions, or a few units, and run it on the whole dataset once, when it
  works; do not re-run whole notebooks to test a change. Time the subset and
  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
  in kilobytes on Linux), and estimate the whole. If the estimate is over the
[... 370 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/zhu-2026/author-report.md; ls attempts/* claims questions schemas tools; cat questions/zhu-2026.yaml; wc claims/zhu* attempts/zhu*/* attempts/zhu*  entries/zhu-2026/*; ls ~ /data data 2>/dev/null; df -h . | tail -1; which python; nproc; free -g|head -2
```

```
<persisted-output>
Output too large (40.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5d39422d-73f7-4eed-93de-f827823d35c1/tool-results/b6hbp58f4.txt

Preview (first 2KB):
The author run for zhu-2026 is finished: 23 of the 28 claims are reproduced and 5 are blocked because the data are missing. The entry passes its checks with 0 errors and is ready for the verifier. I committed nothing.

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| fig1c-crfs-overlap | blocked, data missing | no mapping responses |
| fig1d-orientation-column | blocked, data missing | no grating responses |
| fig2cd-example-neurons | reproduced, assumed | four sets of neurons fit every printed value |
| fig2e-bown-fraction | reproduced | 133 of 621 (21.4%) |
| bown-all-compartments | reproduced | chi-square 4.78, p = 0.19 |
| bown-local-contrast-dependence | reproduced | 96 and 37 |
| fig2e-unimodal-continuum | reproduced, assumed | dip test p from 0.15 to 0.99 |
| fig2e-shared-side-preference | reproduced | medians 0.137, 0.075, -0.175, 0.102 |
| fig3ab-lag-distance-and-order | blocked, data missing | the layer 4 lead over layers 2/3 holds; the distance part cannot be tested |
| significant-ccg-fraction | blocked, data missing | only significant pairs deposited |
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 38,80p transcripts/zhu-2026/author-report.md; ls attempts | grep zhu; ls questions | grep zhu; cat questions/zhu-2026.yaml; ls claims | grep zhu; ls schemas tools executed 2>&1; nproc; free -g|head -2; cat entries/zhu-2026/entry.yaml entries/zhu-2026/README.md
```

**Agent calls Bash**

```bash
cat attempts/zhu-2026*
```

```
schema_version: 3
id: zhu-2026-01
datasets:
- archive: dryad
  id: 7m0cfxq94
  version: '414567'
  doi: 10.5061/dryad.7m0cfxq94
  relation: primary
paper: doi:10.7554/elife.103255
date: '2026-12-25'
entry: zhu-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 452 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/zhu-2026.yaml
```

```
- **Minor:**
  - The orientation codes have no angles.
  - Responses begin 90 to 100 ms after the labelled onset.
  - The README's layer labels do not match the files.

**Paper**
- The printed CRF pair counts per recording do not sum to the printed total; the files' counts do.
- The 8.4% for pen 4 is its count divided by pen 2's size; its own fraction is 10.1%.
- 52 of the 621 neurons are labelled white matter.
- Pen 4 has no layer 2/3 neurons.
- The paper calls ownership contrast-dependent from the main effect of contrast. The interaction gives 79 and 54, not 96 and 37.
- One published script does not run as written.

**Assumptions**
- The four example neurons are looked for among the 621 by their printed values.
- Unimodality is judged by a dip test.

**Questions for the paper's authors**
- **How was each recording's optimal orientation chosen?** This matters most. In pens 1 and 3 it is not the one with the largest population response. Using that one, the ownership slope is 0.000 in pen 1 and -0.118 (p = 0.057) in pen 3. The pooled slope does not change.
- Was unimodality tested, and how are the tails defined?
[... 157 more lines not kept]
```

```
<persisted-output>
Output too large (52.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5d39422d-73f7-4eed-93de-f827823d35c1/tool-results/bghp06kw1.txt

Preview (first 2KB):
# Claims for Zhu, Oh, Trepka, Chen & Moore, eLife, "Dependence of contextual modulation in macaque
# V1 on interlaminar signal flow", doi:10.7554/elife.103255.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record, as JATS text from Europe PMC (PMC12774416): main text, Methods,
# and the legends of Figures 1 to 5, Figure 1-figure supplement 1 and Figure 4-figure supplement 1.
# Not available to this run: Supplementary files 1 to 3 (tables: selective neurons per recording;
# CCG asymmetries per recording; the GLMs), of which the text gives only the titles, and any PDF or
# figure image. The main numbers of files 1 and 3 are printed in the Results. The numbers of file 2
# and of Figure 4-figure supplement 1 are not, so the claims on them carry no expected values.
#
# Code read. https://github.com/szhu-007/zhu_v1_interlaminar-signal-flow, commit
# 7df0a2a9703785e801fed8da69ae15ff22c68c6c. It holds bo_modulation_index.m (Figure 2E: histogram,
# sign test and depth plot of a stored index), analyze_ccgs.m, jitter.m, ccg_to_attributes_V1.m and
# get_significant_ccgs.m (CCGs, their jitter correction and selection), CCG_CRF_vs_nCRF.m (Figures 3D
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/zhu-2026/v1flow.py
```

```
"""Loading and measures for Zhu et al., eLife 103255 (Dryad 7m0cfxq94, version id 414567).

The registry stages the files at /tmp/dryad/<id>/<version id>/ (docs/archives/dryad.md); they are read
there, in place, into memory. They are MATLAB 7.3 files (HDF5), so arrays come out transposed.

Where the parameters come from:
- Rate window 0.05 to 0.5 s, 8x8 dva objects, index formulas, two-factor ANOVA per trial: the claims
  file's header (INDEX, ANOVA), from Methods, "Modulation index for border ownership".
- CCG smoothing kernel, flanks 50 to 100 ms, 7 (or 10) SD, 10 ms limit, 13 ms asymmetry window: the
  header (CCG), from Methods, "Cross-correlograms (CCGs)".
- Jitter-corrected CCG: Methods, same section, and the paper's code (analyze_ccgs.m, jitter.m).
- SD of the flanks with n - 1: MATLAB's std, as in get_significant_ccgs.m.
- Sign test: exact binomial, zeros dropped. MATLAB's signtest uses the exact form below 100 values and a
  normal approximation above; a standard choice, both are available here (`method`).
- Rank-sum test: normal approximation with tie and continuity correction, MATLAB's form for these sizes.
"""
import hashlib
import json
import urllib.request
from pathlib import Path
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 30,150p claims/zhu-2026.yaml; grep -n "^- id\|^  - id\|id: " claims/zhu-2026.yaml
```

```
# source density and histology. Conditions:
#   CRF stimulation: drifting Gabor gratings, 1.5 dva, 36 directions, 1 s, 5 or 10 repeats, 0.25 s
#   blank, four spatial frequencies, one or both eyes; optimal eye and frequency chosen offline.
#   nCRF stimulation (border ownership): white or black squares, 8x8 dva (also 4x4, not used for the
#   ownership index), one border in the CRFs, four orientations in 45 degree steps, two local
#   contrasts (LC1, LC2) by two object sides (Side 1 bottom-left edge, Side 2 top-right edge), 1 s,
#   10 or 20 repeats, 0.5 s blank.
#   CRF mapping in some sessions: 10x10 array over 4x4 dva, 0.2 s gratings of 0.4 dva, 15 repeats.
# Measured variables: spike times, depth and compartment of each neuron, and derived from them the
# ownership and local contrast indices and the cross-correlograms (CCGs) of neuron pairs.
#
# Methods common to several claims, and the details left open. The criteria refer to these by name.
#
# INDEX (Methods, Modulation index for border ownership). R is the mean spike rate from 0.05 to 0.5 s
# after stimulus onset, no baseline subtracted, for each local contrast and side. Ownership index =
# (mean of LC1 and LC2 for Side 1, minus the same for Side 2) / Rmax, at the one orientation optimal
# for the recording's population. Rmax is the neuron's largest response over the four conditions and
# four orientations. Positive favours Side 1. 8x8 dva objects only.
#   Open, O1, how the population's optimal orientation is chosen. Readings: (a) the border
#   orientation nearest the orientation most neurons prefer to the gratings (Results, Columnar
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open('entries/zhu-2026/reproduce_zhu_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}")
    print(''.join(c['source']))
E
python $TMPDIR/d.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 30000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (29.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5d39422d-73f7-4eed-93de-f827823d35c1/tool-results/bwnkvv2eq.txt

Preview (first 2KB):
  874  7656 57411 /tmp/claude-1001/nb.txt

##### [0] markdown  id=16f6056a
# Reproducing Zhu et al. (eLife 103255) from Dryad 7m0cfxq94

**Paper.** Zhu S, Oh Y, Trepka E, Chen X, Moore T. Dependence of contextual modulation in macaque V1 on
interlaminar signal flow. *eLife*. [doi:10.7554/elife.103255](https://doi.org/10.7554/elife.103255). The claims
file was written from the version of record (Europe PMC, PMC12774416) and the paper's code
(github.com/szhu-007/zhu_v1_interlaminar-signal-flow, commit 7df0a2a). Supplementary files 1 to 3 and the figure
images were not available.

**Dataset.** [Dryad 7m0cfxq94](https://doi.org/10.5061/dryad.7m0cfxq94), version id 414567. The paper cites the
DOI without a version. This is the only published version the archive lists (version number 2, 2025-12-17), so it is
the one pinned. The registry staged the files and the notebook reads them in place; their SHA-256 are printed and
compared with Dryad's list below.

[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +30001 $TMPDIR/nb.txt | head -c 30000
```

```
137, 0.075, -0.175 and 0.102, each within tolerance, and each sign test is below 0.05 (pen 2 narrowly).
At the orientation of the largest population response pen 3 has a median of 0.294 in place of -0.175, so the preferred side and its strength depend on the orientation used; the shift from zero does not.

##### [37] markdown  id=6fe20e75
## CCGs during CRF and nCRF stimulation

The analysis starts from the stored raw CCGs of the significant pairs. Peak lag, asymmetry and the 7 and 10 SD criteria are computed from them. Input compartment first (reference), so a positive lag or asymmetry means that the input layer leads.

##### [38] code  id=e8d0299b
for t in (crf, ncrf):
    t["pl"], t["asym"] = t.pl_calc.astype(float), t.asym_calc
pen1 = {"CRF": crf[crf.pen == 1], "nCRF": ncrf[ncrf.pen == 1]}

def lag_table(t, want, alpha=0.05):
    rows = []
    for c, w in zip(("4C-2/3", "4A/B-2/3", "4C-5/6", "4A/B-5/6"), want):
        x = t[t.combo == c].pl
        rows.append({"combo": c, "pairs": len(x), "median": x.median(), "paper": w, "within": v.within(x.median(), w, 0.25), "mean": x.mean(),
                     "lead": int((x > 0).sum()), "zero": int((x == 0).sum()), "lag": int((x < 0).sum()),
                     "sign test p": v.sign_test(x), "p (normal approx.)": v.sign_test(x, "normal")})
[... 414 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +60001 $TMPDIR/nb.txt; ls -la /tmp/dryad/* ; cat docs/archives/dryad.md | head -80
```

```
total 12
drwxr-xr-x 3 runner runner 4096 Dec 28 04:26 .
drwxr-xr-x 3 runner runner 4096 Dec 28 04:26 ..
drwxr-xr-x 2 runner runner 4096 Dec 28 04:26 414567
# Dryad

- **Datasets.** A Dryad dataset, named by its DOI's suffix without the
  `dryad.` prefix: `10.5061/dryad.bvq83bkk9` is `DRYAD:bvq83bkk9`, in folders
  `dryad-bvq83bkk9` (Dryad DOIs ignore case). The registry's list,
  `targets/dryad.json`, is built from chosen DOIs by
  `tools/build_dryad_targets.py`, which reads each dataset's metadata, latest
  version and file list from the public API v2; for now it holds three datasets
  outside neuroscience, to test the pipeline on a general-purpose repository.
  The papers are the dataset's related works marked `primary_article` (and
  `preprint`); related works marked `software` are the paper's code, usually on
  Zenodo.
- **Versions.** The DOI always resolves to the latest version, and versions
  have no DOIs of their own. Each version has an id in the API
  (`/api/v2/versions/<id>`), which is `published_version` in the target list
  and pins it; a version's number (`versionNumber`) counts metadata edits as
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la /tmp/dryad/7m0cfxq94/414567; cat /tmp/dryad/7m0cfxq94/414567/README.md; tail -c +2000 $TMPDIR/nb.txt | head -c 14500
```

```
total 19444
drwxr-xr-x 2 runner runner    4096 Dec 28 04:26 .
drwxr-xr-x 3 runner runner    4096 Dec 28 04:26 ..
-rw-r--r-- 1 runner runner    4934 Dec 28 04:26 README.md
-rw-r--r-- 1 runner runner 2485117 Dec 28 04:26 data_BO_session1.mat
-rw-r--r-- 1 runner runner 3433023 Dec 28 04:26 data_BO_session2.mat
-rw-r--r-- 1 runner runner 1509957 Dec 28 04:26 data_BO_session3.mat
-rw-r--r-- 1 runner runner 1501881 Dec 28 04:26 data_BO_session4.mat
-rw-r--r-- 1 runner runner 5946238 Dec 28 04:26 data_ccg_CRF.mat
-rw-r--r-- 1 runner runner 5008701 Dec 28 04:26 data_ccg_nCRF.mat
# Dependence of contextual modulation in macaque V1 on interlaminar signal flow

Dataset DOI: [10.5061/dryad.7m0cfxq94](https://doi.org/10.5061/dryad.7m0cfxq94)

## Description of the data and file structure

This dataset contains neuron response of 4 Neuropixels recording sessions from Macaque V1, under nonclassical receptive field stimulation, i.e. border-ownership (BO, or B~own~). Sessions 1-2 were collected from monkey 1; sessions 3-4 were from monkey 2. 

### Files and variables

[... 268 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +16500 $TMPDIR/nb.txt | head -c 14500; sed -n 308,390p claims/zhu-2026.yaml; sed -n 666,685p claims/zhu-2026.yaml
```

```
ode the indices and p-values use.

**Shared spikes.** Ten unit pairs share more than half of the smaller unit's spikes to the millisecond, where a shift by one trial leaves at most 2%. This is what one
neuron split over two templates, or spikes counted twice, looks like; without waveforms or finer spike times it cannot be
proved. The Methods remove such double counts within 50 um. Leaving the 8 smaller units out changes the
selective share from 21.4 to 20.9% and the slope of Figure 5A from -0.315 to -0.314.

##### [17] markdown  id=d865128e
## Border ownership

##### [18] code ['sanity'] id=749ff11e
sig = neurons.p_side < 0.05                 # the missing p-value counts as not significant
neurons["sig"] = sig
neurons["sig_calc"] = np.concatenate([computed[p, STORED_ORI[p]]["p"][:, 0] < 0.05 for p in v.PENS])
print("Significance from stored and from recomputed p-values agrees for", int((neurons.sig == neurons.sig_calc).sum()), "of", len(neurons))

def ownership(ori):
    rows = []
    for p in v.PENS:
        c = computed[p, ori[p]]
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "unimodal\|optimal orientation\|double-counted\|consistent across" paper/*.txt | cut -c1-900; git status --short | head -30; (time python tools/entry.py all entries/zhu-2026) 2>&1 | tail -30; ls executed/zhu-2026; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
def f(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if k in('verifications','proposed'): print(p,k,json.dumps(v,indent=1)[:5000])
            f(v,p+'/'+k)
f(s)
E
grep -ln "round: 1" attempts/*.yaml | grep -v zhu-202[23] | tail -3; f=$(grep -ln "round: 1" attempts/*.yaml | grep -v zhu | tail -1); grep -n -A45 "^verifications" $f
```

**Agent calls Bash**

```bash
sed -n 155,307p claims/zhu-2026.yaml | grep -A14 "criterion:"; sed -n 731,900p claims/zhu-2026.yaml | grep -B1 -A14 "criterion:"
```

**Agent calls Bash**

```bash
B=https://raw.githubusercontent.com/szhu-007/zhu_v1_interlaminar-signal-flow/7df0a2a9703785e801fed8da69ae15ff22c68c6c; curl -sS -m 20 "https://api.github.com/repos/szhu-007/zhu_v1_interlaminar-signal-flow/git/trees/7df0a2a9703785e801fed8da69ae15ff22c68c6c?recursive=1" | grep path; curl -sS -m 20 $B/bo_modulation_index.m | head -150
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys,time; sys.path.insert(0,'entries/zhu-2026')
import v1flow as v, numpy as np, pandas as pd
S={p:v.load_session(p) for p in v.PENS}
N=pd.concat([s['neurons'] for s in S.values()],ignore_index=True)
t,_,_,_=v.load_ccgs('nCRF'); t['pairs']=v.identify_pairs(t,N); t['n']=t.pairs.map(len)
print(pd.crosstab(t.pen,t.n))
print(t[t.n>1][['pen','combo','MI_BO','MI_LC','n']].describe())
print(t[t.n>1].groupby(['MI_BO','MI_LC']).size().sort_values().tail(8))
# do two stored pairs map to the same neurons
u=t[t.n==1]; k=[(p,)+m[0] for p,m in zip(u.pen,u.pairs)]; print(len(k),len(set(k)))
for p,s in S.items(): print(p,s['spikes'].shape,s['spikes'].dtype)
x=(S[2]['spikes'][:,550:800]>0).astype(np.float32); a=x.reshape(-1,x.shape[2]); t0=time.time(); a.T@a; print(time.time()-t0)
E
executed/zhu-2026/.venv/bin/python $TMPDIR/t.py
```

```
Exit code 143
Command timed out after 1h 0m 0s
/properties/outcomes/items/properties proposed {
 "description": "A change of outcome found after the last verification round, held until a further round agrees with it.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "outcome",
  "reason"
 ],
 "properties": {
  "outcome": {
   "enum": [
    "reproduced",
    "partially_reproduced",
    "not_reproduced",
    "blocked"
   ]
  },
  "blocked_by": {
[... 127 more lines not kept]
```

```
criterion: ANOVA and INDEX as in the header. The paper does not identify the four neurons (no
    recording or unit is named), which is open. The reading the text allows is that they are among
    the 621 neurons. Reproduced when four different neurons can be found with the printed side
    effects (p < 1e-14, p < 1e-10 and p < 1e-3 with a positive index, p = 0.014 to the printed
    digits with a negative one), the third of them responding more to Side 1 at both LC1 and LC2, and
    two of the four preferring LC1 and two LC2 (Results, same paragraph). The paper names no test for
    the contrast preference of these neurons; the main effect of the Local Contrast factor of the same
    ANOVA at p < 0.05 is used, the Methods' rule for dependence on local contrast. A match found this way shows that such neurons exist, not that they are the ones
    drawn, and is to be marked so.
- id: fig2e-bown-fraction
  statement: Of 621 V1 neurons, 133 (21.4%) respond differently to identical borders that belong to
    opposite sides of an object (28.2, 27.9, 18.4 and 8.4% for pen1 to pen4), in anesthetized animals.
  source: Results, Nonclassical RF stimulation and border ownership, paragraph 4; Figure 2E
  quote: Across the 621 neurons recorded in four sessions, we found that 133 neurons (21.4% overall;
    pen1 =28.2%; pen2 =27.9%; pen3 =18.4%; pen4 =8.4%) responded differently to identical borders yet
--
  criterion: Fraction of the visually responsive neurons whose main effect of object side has p < 0.05
    (ANOVA in the header). The printed pen4 value does not fit the other numbers. With the printed
    sizes (142, 179, 152, 148), the first three fractions are 40, 50 and 28 neurons, which leaves 15 of
    133 for pen4, or 10.1% of 148; no whole number of 148 neurons gives 8.4%, while 15 of 179 (the size
[... 126 more lines not kept]
```

Result: the fetched text is not kept.

```
n      1   2   3   4   5   6   7   27  55  97
pen                                          
1     187  23   0   0   0   0   0   0   0   0
2    1220   0   0   0   0   0   0   3   3   0
3     308  56  13   4   1   0   0   0   0   0
4     259  10   2   0  24   1   1   0   0   3
              pen       MI_BO       MI_LC           n
count  144.000000  144.000000  144.000000  144.000000
mean     2.923611    0.211740    0.246311    6.347222
std      0.982930    0.114566    0.170317   15.634067
min      1.000000    0.000000    0.000000    2.000000
25%      3.000000    0.142970    0.111803    2.000000
50%      3.000000    0.224653    0.184457    2.000000
75%      4.000000    0.278129    0.412531    4.250000
max      4.000000    0.552771    0.581580   97.000000
MI_BO     MI_LC   
0.163663  0.111803    2
0.200805  0.106256    2
0.451335  0.328671    2
0.247207  0.360041    2
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; f=$(timeout 20 grep -l "^verifications" attempts/*.yaml </dev/null | grep -v zhu | tail -1); echo $f; timeout 5 grep -n -A40 "^verifications" "$f" </dev/null | cut -c1-600; tail -60 "$f" | cut -c1-300
```

```
Mon Dec 28 05:45:48 UTC 2026
attempts/zynudheen-2026-01.yaml
375:verifications:
376-- date: '2026-12-12'
377-  kind: agent
378-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
379-  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
380-    module and the claims file, with the paper's full text. The verifier tested the Friedman, Tukey-Kramer
381-    on ranks, contrast, categorise and band_counts helpers on synthetic data and the kernel's actual
382-    standard deviation. It had no attempt record and took the claims from the claims file. Its report is
383-    transcripts/zynudheen-2026/verifier-1-report.md.
384-  results:
385-  - claim: methods-units-bees
386-    agrees: true
387-    outcome: reproduced
388-    reason: Cell 16 gives 140 units flagged included_in_analysis in the 43 Table S2 bees. Over all 45
389-      bees it is 146 units, also within 140 +- 14 and 43 +- 4.3.
390-    response: No change.
391-  - claim: supp-table-s2-depth
392-    agrees: true
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
B="https://raw.githubusercontent.com/szhu-007/zhu_v1_interlaminar-signal-flow/7df0a2a9703785e801fed8da69ae15ff22c68c6c"; curl -sS -m 20 "$B/Figure%202/bo_modulation_index.m" | head -140
```

```
clear all
close all
clc

data_path='path_to_the_dataset';
colorlabel_layer=brewermap(12,'Paired');
colorlabel_layer=colorlabel_layer([10,4,3,8,2],:);
%%
for idx=1:4
    load(fullfile(data_path,['data_BO_session',num2str(idx_session),'.mat']));
    BO_Mod=data_BO.BO_index;
    %% histogram of BO modulation index 
    figure('Color',[1 1 1],'Position',[100 100 300 200]);   
    histogram(BO_Mod,-1.05:0.1:1.05,'FaceColor',[0.5 0.5 0.5],'EdgeColor','none');hold on
    xline(nanmedian(BO_Mod),'r--');hold on
    xline(0,'k--');hold on
    ax=gca;ax.XLim=[-1.2,1.2];ax.TickDir = 'out';ax.Box='off';ax.TickLength=[0.02,0.02];ax.FontSize=12;
    p=signtest(BO_Mod);
    title(['p=',num2str(p,2),', Median=',num2str(nanmedian(BO_Mod),3)])
    %% depth plot of BO modulation index 
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 157p paper/*.txt; cat entries/zhu-2026/requirements.in; grep -n "stream\|local path\|/tmp" tools/entry.py | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
p='entries/zhu-2026/v1flow.py'; s=open(p).read()
s=s.replace('''- Rank-sum test: normal approximation with tie and continuity correction, MATLAB's form for these sizes.
"""
import hashlib
import json
''','''- Rank-sum test: normal approximation with tie and continuity correction, MATLAB's form for these sizes.
- Tests with neurons as the sampling unit (`Neurons`, `shift_by_neuron`): not in the paper, which treats pairs
  as independent. Added at the verifier's request as a check on the p-values; they decide no outcome.
"""
import hashlib
import json
''')
s=s.replace("import urllib.request\n","import urllib.request\nimport zlib\n",1)
s=s.replace('''def identify_pairs(''','''def ccg_all(x, lags):
    """`ccg` for all pairs of neurons at once: x is (trials, bins, neurons), the result (lags, reference, target)."""
    x = x.astype(np.float32)
    n, psth = x.shape[1], x.mean(0)
    counts = x.reshape(len(x), -1, 25, x.shape[2]).sum(2)
    expected = psth.reshape(-1, 25, x.shape[2]).sum(1)
    expected[expected == 0] = 1e-9
    xj = np.repeat(counts / expected, 25, axis=1) * psth
    out = []
    for lag in lags:
        a, b = (slice(0, n - lag), slice(lag, n)) if lag >= 0 else (slice(-lag, n), slice(0, n + lag))
        value = 0.0
        for sign, u in ((1, x), (-1, xj)):
            f, g = u[:, a].reshape(-1, u.shape[2]), u[:, b].reshape(-1, u.shape[2])
            norm = np.sqrt(np.outer(f.sum(0, dtype=float), g.sum(0, dtype=float)))
            value = value + sign * np.divide(f.T @ g, norm, out=np.zeros_like(norm), where=norm > 0)
        out.append(value)
    return np.array(out)


def identify_pairs(''')
s=s.replace('''def within(value,''','''def local_maxima(h):
    """Bins of a histogram higher than the bins on both sides; a run of equal bins counts once, at its first."""
    keep = np.r_[True, np.diff(h) != 0]
    at, x = np.flatnonzero(keep), np.r_[-1, np.asarray(h)[keep], -1]
    return [int(at[i]) for i in range(len(at)) if x[i + 1] > x[i] and x[i + 1] > x[i + 2] and x[i + 1] > 0]


# ---------------------------------------------------------------- neurons, not pairs, as the sampling unit

def seeds(claim):
    """The protocol's five seeds for a claim's random draws: its own first."""
    return [zlib.crc32(f"zhu-2026/{claim}".encode()) + k for k in (0, 1000, 2000, 3000, 4000)]


class Neurons:
    """The neurons behind a table of identified pairs (columns pen, ref, target, pairs)."""

    def __init__(self, table, neurons):
        info = neurons.set_index(["pen", "neuron"])
        ends = [[(p, m[0][side]) for p, m in zip(table.pen, table.pairs)] for side in (0, 1)]
        self.keys = sorted(set(ends[0]) | set(ends[1]))
        at = {k: i for i, k in enumerate(self.keys)}
        self.j, self.k = (np.array([at[x] for x in e]) for e in ends)
        self.values = info.loc[self.keys]
        self.groups = [np.array(g) for g in pd.Series(range(len(self.keys))).groupby(
            [f"{p} {l}" for (p, _), l in zip(self.keys, self.values.layer)]).apply(list)]

    def weights(self, rng, draws):
        """Pair weights (draws, pairs) when neurons are drawn with replacement within recording and compartment;
        a pair weighs the product of its neurons' counts (the bootstrap for crossed factors, Owen 2007)."""
        c = np.zeros((draws, len(self.keys)))
        for g in self.groups:
            c[:, g] = rng.multinomial(len(g), np.full(len(g), 1 / len(g)), size=draws)
        return c[:, self.j] * c[:, self.k]

    def shuffled(self, column, rng, draws):
        """Pair indices (draws, pairs) after shuffling the neurons' index within recording and compartment."""
        x = np.abs(self.values[column].values)
        y = np.empty((draws, len(x)))
        for g in self.groups:
            y[:, g] = rng.permuted(np.tile(x[g], (draws, 1)), axis=1)
        return np.sqrt(y[:, self.j] * y[:, self.k])


def weighted_fits(X, y, w):
    """Second coefficient of the least-squares fit of y on X for each row of weights w."""
    a = np.einsum("dp,pi,pj->dij", w, X, X, optimize=True)
    b = np.einsum("dp,p,pi->di", w, y, X, optimize=True)
    return np.einsum("dij,dj->di", np.linalg.pinv(a, hermitian=True), b)[:, 1]


def shift_by_neuron(x, y, weights):
    """P(nCRF value < CRF value), ties half, with its z-test when pairs are independent and when nCRF neurons are
    the unit. x: CRF values; y: nCRF values of identified pairs; weights: their bootstrap weights. The CRF pairs have
    no neuron numbers, so their variance is multiplied by the inflation found for the nCRF pairs, an assumption."""
    xs, ys = np.sort(x), np.sort(y)
    u = 1 - (np.searchsorted(xs, y, "left") + np.searchsorted(xs, y, "right")) / (2 * len(x))
    t = (np.searchsorted(ys, x, "left") + np.searchsorted(ys, x, "right")) / (2 * len(y))
    vy, vx = u.var(ddof=1) / len(u), t.var(ddof=1) / len(t)
    total = weights.sum(1)
    boot = (weights[total > 0] @ u) / total[total > 0]
    inflation = max(boot.var(ddof=1) / vy, 1.0)
    p = [2 * stats.norm.sf(abs(u.mean() - 0.5) / np.sqrt(f * (vx + vy))) for f in (1, inflation)]
    return {"P(nCRF lower)": u.mean(), "inflation": inflation, "p pairs": p[0], "p neurons": p[1]}


def within(value,''')
open(p,'w').write(s)
E
python $TMPDIR/ed.py
cat > $TMPDIR/p1.py <<'E'
import sys,time; sys.path.insert(0,'entries/zhu-2026')
import v1flow as v, numpy as np, pandas as pd
from scipy import stats
T=time.time()
S={p:v.load_session(p) for p in v.PENS}
N=pd.concat([s['neurons'] for s in S.values()],ignore_index=True)
crf,_,_,_=v.load_ccgs('CRF')
t,raw,sm,_=v.load_ccgs('nCRF'); t['pairs']=v.identify_pairs(t,N); t['n']=t.pairs.map(len)
crf['z'],t['z']=v.peak_sd(v.smooth(_ if False else v.load_ccgs('CRF')[1])),v.peak_sd(v.smooth(raw))
# compartments from layer_depth
for p,s in S.items():
    b=s['layer_depth'][1:5] if p<=2 else s['layer_depth'][:4]
    d=N[N.pen==p]; lab=np.array(['WM','5/6','4C','4A/B','2/3'])[np.searchsorted(b,d.depth,'right')]
    print(p,s['layer_depth'],(lab==d.layer).mean())
# ccg_all vs ccg
x=(S[4]['spikes'][:,550:800]>0); lags=np.arange(-22,23)
c=v.ccg_all(x[:,:,:6],lags); print('agree',abs(c[:,1,3]-v.ccg(x[:,:,1],x[:,:,3])[78:123]).max())
k=t[t.n==1]
out=[]
for p,s in S.items():
    for w,keep in (('8x8',(s['trials']['size']==2).values),('all',np.ones(len(s['trials']),bool))):
        c=v.ccg_all(s['spikes'][keep][:,550:800]>0,lags); g=k[k.pen==p]
        j=[m[0][0] for m in g.pairs]; kk=[m[0][1] for m in g.pairs]
        q=np.apply_along_axis(np.convolve,1,c[:,j,kk].T,v.KERNEL,'same')
        a=q[:,(lags>=0)&(lags<=13)].sum(1)-q[:,(lags<=0)&(lags>=-13)].sum(1)
        near=abs(lags)<=10; pl=lags[near][q[:,near].argmax(1)]
        print(p,w,len(g),'asym r %.2f slope %.2f sign %.2f med %.4f/%.4f'%(np.corrcoef(a,g.asym)[0,1],stats.linregress(g.asym,a).slope,(np.sign(a)==np.sign(g.asym)).mean(),np.median(a),g.asym.median()),
          'lag rho %.2f within1 %.2f med %g/%g'%(stats.spearmanr(pl,g.pl)[0],(abs(pl-g.pl)<=1).mean(),np.median(pl),g.pl.median()), 'high z',(lambda h:'r %.2f w1 %.2f n%d'%(np.corrcoef(a[h],g.asym[h])[0,1],(abs(pl-g.pl)[h]<=1).mean(),h.sum()))((g.z>12).values), round(time.time()-T))
# neurons
nn=v.Neurons(k,N); print(len(nn.keys))
print('MI ok',abs(np.sqrt(abs(nn.values.bo.values[nn.j]*nn.values.bo.values[nn.k]))-k.MI_BO).max())
def design(g,terms): return np.column_stack([np.ones(len(g)),g.asym]+[pd.get_dummies(g[c].astype(str),drop_first=True,dtype=float).values for c in terms])
for col,key in (('MI_BO','bo'),('MI_LC','lci')):
  for name,g,terms in [('all',k,())]+[(f'pen{p}',k[k.pen==p],()) for p in v.PENS]+[('glm',k,('combo','pen'))]:
    nn=v.Neurons(g,N); X=design(g,terms); y=g[col].values; r=np.random.default_rng(1)
    obs=np.linalg.lstsq(X,y,rcond=None)[0][1]
    b=v.weighted_fits(X,y,nn.weights(r,1000)); null=(nn.shuffled(key,r,1000)@np.linalg.pinv(X)[1])
    p=(1+(abs(null-null.mean())>=abs(obs-null.mean())).sum())/1001
    print(col,name,'obs %.3f boot CI %.3f %.3f sd %.3f; null mean %.3f sd %.3f p %.3f'%(obs,*np.percentile(b,[2.5,97.5]),b.std(),null.mean(),null.std(),p), round(time.time()-T))
for lab,A,B in (('7SD',crf,k),('10SD',crf[crf.z>10],k[k.z>10]),('pen1',crf[crf.pen==1],k[k.pen==1])):
  for m in ('asym','pl'):
    for c in v.COMBOS:
      g=B[B.combo==c]; r=v.shift_by_neuron(A[A.combo==c][m].values,g[m].values,v.Neurons(g,N).weights(np.random.default_rng(1),1000)); print(lab,m,c,{a:float('%.3g'%b) for a,b in r.items()})
for p in v.PENS:
    g=k[k.pen==p]; print(p,v.shift_by_neuron(crf[crf.pen==p].asym.values,g.asym.values,v.Neurons(g,N).weights(np.random.default_rng(1),1000)))
print(time.time()-T)
E
timeout 280 executed/zhu-2026/.venv/bin/python $TMPDIR/p1.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p2.py <<'E'
import sys; sys.path.insert(0,'entries/zhu-2026')
import v1flow as v, numpy as np, pandas as pd, diptest, warnings, time
from scipy import stats
warnings.simplefilter('ignore')
S={p:v.load_session(p) for p in v.PENS}
N=pd.concat([s['neurons'] for s in S.values()],ignore_index=True)
LM={1:2,2:2,3:3,4:4}; big={}
rows=[]
for p,s in S.items():
    m=v.condition_means(s,v.rates(s)); o=int(m.mean((0,1,3)).argmax())+1; big[p]=o
    pv=v.anova(s,v.rates(s),o); bo,lc=v.indices(m,o)
    rows.append(pd.DataFrame({'pen':p,'layer':s['neurons'].layer,'ps':pv[:,0],'pl':pv[:,1],'bo':np.nan_to_num(bo)}))
print(big); q=pd.concat(rows); q['sig']=q.ps<.05
a=q[q.layer!='WM'].groupby('layer').sig.agg(['sum','size']); print(a,a['sum']/a['size']); print(stats.chi2_contingency(np.c_[a['sum'],a['size']-a['sum']],correction=False)[:2]); print((q.sig&(q.pl<.05)).sum(),(q.sig&~(q.pl<.05)).sum())
N['sig']=N.p_side<.05
def peaks(x,e):
    h=np.histogram(x,e)[0]; c=(e[:-1]+e[1:])/2; return [(round(float(c[i]),3),int(h[i])) for i in v.local_maxima(h)]
E={'criterion':np.round(np.arange(-1.05,1.06,.1),2),'shift .05':np.round(np.arange(-1.1,1.11,.1),2),'w .15':np.arange(-1.125,1.13,.15),'w .2':np.arange(-1.1,1.11,.2)}
for p in v.PENS:
    g=N[N.pen==p]
    for n,e in E.items(): print(p,n,'all',peaks(g.bo,e),'| non-selective',peaks(g.bo[~g.sig],e))
    print(np.histogram(g.bo,E['criterion'])[0],np.histogram(g.bo[~g.sig],E['criterion'])[0])
t=time.time()
for sep in (.3,.4,.5,.6):
    r=np.random.default_rng(1); print(sep,np.mean([diptest.diptest(r.normal(0,.15,142)+sep*(r.random(142)<.5))[1]<.05 for _ in range(1000)]),time.time()-t)
f,ch,n=v.shared_spikes(S[1])
E
timeout 200 executed/zhu-2026/.venv/bin/python $TMPDIR/p2.py
```

```
1 [-1170.  -700.     0.   310.   640.] 1.0
2 [-1020.  -660.     0.   310.   660.] 1.0
3 [-400.    0.  260.  620.  800.] 1.0
4 [-420.    0.  280.  630.  640.] 1.0
agree 8.315399167846405e-09
1 8x8 187 asym r 0.62 slope 1.13 sign 0.68 med -0.0269/-0.0188 lag rho 0.36 within1 0.47 med -1/0 high z r 0.65 w1 0.46 n80 10
1 all 187 asym r 0.79 slope 1.15 sign 0.80 med -0.0185/-0.0188 lag rho 0.43 within1 0.59 med 0/0 high z r 0.79 w1 0.69 n80 19
2 8x8 1220 asym r 0.71 slope 1.15 sign 0.73 med 0.0043/-0.0009 lag rho 0.37 within1 0.38 med 0/0 high z r 0.77 w1 0.43 n542 26
2 all 1220 asym r 0.84 slope 1.12 sign 0.81 med 0.0081/-0.0009 lag rho 0.51 within1 0.50 med 0/0 high z r 0.89 w1 0.56 n542 38
3 8x8 308 asym r 0.71 slope 0.90 sign 0.74 med -0.0478/-0.0406 lag rho 0.35 within1 0.40 med -2/-2 high z r 0.79 w1 0.50 n111 41
3 all 308 asym r 0.87 slope 0.98 sign 0.84 med -0.0364/-0.0406 lag rho 0.65 within1 0.59 med -2/-2 high z r 0.91 w1 0.67 n111 46
4 8x8 259 asym r 0.72 slope 1.00 sign 0.86 med -0.1042/-0.0942 lag rho 0.42 within1 0.49 med -3/-3 high z r 0.89 w1 0.60 n65 48
4 all 259 asym r 0.87 slope 1.00 sign 0.92 med -0.1037/-0.0942 lag rho 0.55 within1 0.67 med -3/-3 high z r 0.95 w1 0.78 n65 53
389
MI ok 0.0
MI_BO all obs -0.322 boot CI -0.467 -0.157 sd 0.080; null mean -0.108 sd 0.077 p 0.009 53
MI_BO pen1 obs -0.523 boot CI -1.035 0.007 sd 0.271; null mean 0.020 sd 0.203 p 0.004 53
MI_BO pen2 obs -0.070 boot CI -0.351 0.238 sd 0.155; null mean -0.041 sd 0.139 p 0.829 53
MI_BO pen3 obs -0.275 boot CI -0.554 -0.045 sd 0.129; null mean -0.064 sd 0.147 p 0.148 53
MI_BO pen4 obs -0.130 boot CI -0.371 0.152 sd 0.129; null mean -0.000 sd 0.140 p 0.361 53
[... 36 more lines not kept]
```

```
{1: 2, 2: 2, 3: 4, 4: 4}
       sum  size
layer           
2/3     24    99
4A/B    29   114
4C      66   212
5/6     16   144 layer
2/3     0.242424
4A/B    0.254386
4C      0.311321
5/6     0.111111
dtype: float64
(np.float64(19.28776407618153), np.float64(0.00023838382670797023))
102 43
1 criterion all [(-0.4, 3), (0.0, 31), (0.3, 22)] | non-selective [(-0.4, 1), (0.0, 31), (0.6, 1)]
1 shift .05 all [(-0.45, 2), (0.05, 38), (0.25, 25)] | non-selective [(-0.45, 1), (0.05, 38), (0.25, 17)]
1 w .15 all [(-0.45, 3), (0.0, 41)] | non-selective [(-0.45, 1), (0.0, 41)]
1 w .2 all [(-0.0, 53)] | non-selective [(-0.0, 53)]
[ 0  0  0  0  0  0  3  0  3 12 31 27 19 22 16  6  2  1  0  0  0] [ 0  0  0  0  0  0  1  0  3 11 31 24 14 12  5  0  1  0  0  0  0]
2 criterion all [(0.1, 33), (0.7, 2)] | non-selective [(0.1, 32), (0.7, 1)]
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed2.py <<'E'
p='entries/zhu-2026/v1flow.py'; s=open(p).read()
a=s.index("def weighted_fits("); b=s.index("def within(value,")
s=s[:a]+'''def weighted_fits(X, y, w):
    """Second coefficient of the least-squares fit of y on X for each row of weights w."""
    a = np.einsum("dp,pi,pj->dij", w, X, X, optimize=True)
    b = np.einsum("dp,p,pi->di", w, y, X, optimize=True)
    return np.einsum("dij,dj->di", np.linalg.pinv(a, hermitian=True), b)[:, 1]


def clustered_se(X, residual, j, k, column):
    """Standard error of one least-squares coefficient, clustered on both neurons of a pair (two-way clustering,
    Cameron, Gelbach and Miller 2011, no small-sample factor)."""
    bread = np.linalg.pinv(X.T @ X)
    score = X * residual[:, None]

    def meat(ids):
        m = np.zeros((ids.max() + 1, X.shape[1]))
        np.add.at(m, ids, score)
        return m.T @ m
    return np.sqrt((bread @ (meat(j) + meat(k) - score.T @ score) @ bread)[column, column])


def shift_by_neuron(x, y, pairs, rng, draws=1000):
    """P(nCRF value < CRF value), ties half, and its two-sided z-test with pairs, then neurons, as the unit.
    x: CRF values; y: nCRF values of identified pairs; pairs: their `Neurons`. The CRF pairs have no neuron
    numbers, so their variance is multiplied by the inflation found for the nCRF pairs, an assumption. Inflation is
    given by two-way clustering, and by the bootstrap over neurons, which is conservative (about 3 with no
    neuron effect at all)."""
    xs, ys = np.sort(x), np.sort(y)
    u = 1 - (np.searchsorted(xs, y, "left") + np.searchsorted(xs, y, "right")) / (2 * len(x))
    t = (np.searchsorted(ys, x, "left") + np.searchsorted(ys, x, "right")) / (2 * len(y))
    vy, vx = u.var(ddof=1) / len(u), t.var(ddof=1) / len(t)
    w = pairs.weights(rng, draws)
    w = w[w.sum(1) > 0]
    boot = (w @ u) / w.sum(1)
    one = np.ones((len(u), 1))
    by = {"clustered": clustered_se(one, u - u.mean(), pairs.j, pairs.k, 0) ** 2 / vy, "bootstrap": boot.var(ddof=1) / vy}
    p = lambda f: 2 * stats.norm.sf(abs(u.mean() - 0.5) / np.sqrt(max(f, 1) * (vx + vy)))
    return {"P(nCRF lower)": u.mean(), "p, pairs": p(1), **{f"inflation, {n}": f for n, f in by.items()},
            **{f"p, {n}": p(f) for n, f in by.items()}}


'''+s[b:]
open(p,'w').write(s)
import json
P='entries/zhu-2026/reproduce_zhu_2026.ipynb'; nb=json.load(open(P)); C=nb['cells']
by={c['id']:c for c in C}
def src(i): return ''.join(by[i]['source'])
def put(i,t): by[i]['source']=t.splitlines(True)
def rep(i,a,b):
    t=src(i); assert t.count(a)==1,(i,a,t.count(a)); put(i,t.replace(a,b))
def add(after,i,kind,t,tags=None):
    c={'cell_type':kind,'id':i,'metadata':{'tags':tags} if tags else {},'source':t.strip('\n').splitlines(True)}
    if kind=='code': c.update(execution_count=None,outputs=[])
    n=[k for k,x in enumerate(C) if x['id']==after][0]; C.insert(n+1,c); by[i]=c
add('e794c204','a1readme','code','''
# The README, printed so that what is said of it here can be checked, and the use the authors' script makes of `layer_depth`.
readme = (v.ROOT / "README.md").read_text()
print("README.md", v.sha256("README.md"), "matches Dryad's list:", v.sha256("README.md") == listed["README.md"], "\\n")
print(readme)
print("\\nCompartment from depth, with the borders bo_modulation_index.m takes from layer_depth (from its second value in pens 1 and 2, its first in pens 3 and 4):")
for p, s in sessions.items():
    start = s["layer_depth"][1:] if p <= 2 else s["layer_depth"][:4]
    name = np.array(["WM", "5/6", "4C", "4A/B", "2/3"])[np.searchsorted(start, s["neurons"].depth, "right")]
    print(f"  pen{p}: layer_depth {s['layer_depth'].round().tolist()}, lower borders of 5/6, 4C, 4A/B and 2/3 {start.round().tolist()}; equals the stored label for {int((name == s['neurons'].layer).sum())} of {len(name)} neurons")
''',['sanity'])
add('83278b1b','a2allccg','code','''
# Every identified nCRF pair: peak lag (within 10 ms of zero) and asymmetry from the spikes of 0.25 to 0.5 s against the stored values of 0.25 to 1 s.
lags = np.arange(-22, 23)
near10 = np.abs(lags) <= 10
rows = []
for p, s in sessions.items():
    g = ncrf[(ncrf.pen == p) & (ncrf.n_match == 1)]
    j, k = np.array([m[0] for m in g.pairs]).T
    for what, keep in (("8x8 dva", (s["trials"]["size"] == 2).values), ("all", np.ones(len(s["trials"]), bool))):
        c = np.apply_along_axis(np.convolve, 1, v.ccg_all(s["spikes"][keep][:, 550:800] > 0, lags)[:, j, k].T, v.KERNEL, "same")
        a = c[:, (lags >= 0) & (lags <= 13)].sum(1) - c[:, (lags >= -13) & (lags <= 0)].sum(1)
        pl = lags[near10][c[:, near10].argmax(1)]
        rows.append({"pen": p, "trials": what, "pairs": len(g), "asym r": np.corrcoef(a, g.asym)[0, 1], "same sign": (np.sign(a) == np.sign(g.asym)).mean(),
                     "median asym": np.median(a), "stored": g.asym.median(), "lag rho": stats.spearmanr(pl, g.pl).statistic,
                     "lag within 1 ms": (np.abs(pl - g.pl) <= 1).mean(), "median lag": np.median(pl), "stored lag": g.pl.median()})
print(pd.DataFrame(rows).to_string(index=False, float_format=lambda x: f"{x:.3g}"))
''',['sanity'])
put('08e7b7d0',src('08e7b7d0')+'''
print("Pairs of them within the 50 um of the Methods:", [(int(r.pen), int(r.unit_a), int(r.unit_b), round(float(r._8))) for r in shared.itertuples() if r._8 < 50])
clean = ~np.array(hit)''')
# inline O1(b)
put('ea572e3c',src('ea572e3c')+'''
def reading_b(column):
    return np.concatenate([computed[p, LARGEST[p]]["p"][:, column] < 0.05 for p in v.PENS])
b = pd.DataFrame({"layer": neurons.layer, "sig": reading_b(0)})
b = b[b.layer != "WM"].groupby("layer").sig.agg(["sum", "size"]).loc[["5/6", "4C", "4A/B", "2/3"]]
chi_b = stats.chi2_contingency(np.c_[b["sum"], b["size"] - b["sum"]], correction=False)
print(f"\\nVariant, reading O1 (b): percent {(100 * b['sum'] / b['size']).round(1).tolist()}, chi-square({chi_b.dof}) = {chi_b.statistic:.2f}, p = {chi_b.pvalue:.1e}")''')
put('90c04fa8',src('90c04fa8')+'''
print(f"Variant, reading O1 (b), main effect: {int((reading_b(0) & reading_b(1)).sum())} dependent, {int((reading_b(0) & ~reading_b(1)).sum())} independent")''')
# unimodal
rep('ac300a90','''    padded = np.r_[0, h, 0]
    peaks = [i for i in range(len(h)) if padded[i + 1] > padded[i] and padded[i + 1] > padded[i + 2]]
''','''    peaks, rest = v.local_maxima(h), v.local_maxima(h - hs)
''')
rep('ac300a90','''    print(f"      median distance''','''    print("      without the selective neurons:", (h - hs).tolist(), "; local maxima " + ", ".join(f"{centres[i]:.1f}: {(h - hs)[i]}" for i in rest))
    big = [i for i in peaks if h[i] > 3]
    print(f"      (a) one peak: strictly {len(peaks) == 1}; ignoring bumps of 3 neurons or fewer {len(big) == 1}")
    print(f"      median distance''')
rep('ac300a90','''print("All indices lie inside the axes:", bool(neurons.bo.abs().max() < 1))''','''print("All indices lie inside the axes:", bool(neurons.bo.abs().max() < 1))
print("\\nLocal maxima of more than 3 neurons with other bins (the criterion's are 0.1 wide with edges at -1.05):")
for name, e in (("0.1 wide, edges moved by 0.05", np.arange(-1.1, 1.11, 0.1)), ("0.15 wide", np.arange(-1.125, 1.13, 0.15)), ("0.2 wide", np.arange(-1.1, 1.11, 0.2))):
    hh = {p: np.histogram(neurons.bo[neurons.pen == p], e)[0] for p in v.PENS}
    print(f"  {name}: " + "; ".join(f"pen{p} " + ", ".join(f"{(e[i] + e[i + 1]) / 2:.2f}: {x[i]}" for i in v.local_maxima(x) if x[i] > 3) for p, x in hh.items()))
print("\\nPower of the dip test at 0.05: share of 1000 samples of 142 from two equal Gaussians (SD 0.15) in which it rejects one mode, under the claim's five seeds:")
for sep in (0.3, 0.4, 0.5, 0.6):
    power = []
    for seed in v.seeds("fig2e-unimodal-continuum"):
        rng = np.random.default_rng(seed)
        x = rng.normal(0, 0.15, (1000, 142)) + sep * (rng.random((1000, 142)) < 0.5)
        power.append(np.mean([diptest.diptest(row)[1] < 0.05 for row in x]))
    print(f"  means {sep} apart: {min(power):.1%} to {max(power):.1%}")''')
# neuron-level shift
add('e8d0299b','a3shiftmd','markdown','''
#### Neurons as the unit

The paper, the criteria and the tests below treat pairs as independent, although each neuron enters many pairs, so their p-values are too small. The next cells repeat the comparisons with neurons as the unit.
They were added at the verifier's request and decide no outcome.
''')
add('a3shiftmd','a4shift','code','''
one_match = ncrf[ncrf.n_match == 1]
members = v.Neurons(one_match, neurons)
print(f"{len(one_match)} identified nCRF pairs join {len(members.keys)} neurons; median pairs per neuron {np.median(np.bincount(np.r_[members.j, members.k])):.0f}, at most {np.bincount(np.r_[members.j, members.k]).max()}")

def shift_table(claim, a, b, columns=("asym",), pooled=False):
    """CRF against nCRF with pairs, then neurons, as the unit; the bootstrap's p under the claim's five seeds."""
    rows = []
    for column in columns:
        for c in ("all",) if pooled else v.COMBOS:
            x, y = (t if pooled else t[t.combo == c] for t in (a, b))
            r = [v.shift_by_neuron(x[column].values, y[column].values, v.Neurons(y, neurons), np.random.default_rng(s)) for s in v.seeds(claim)]
            rows.append({"measure": column, "combo": c, "n_crf": len(x), "n_ncrf": len(y), **r[0], "bootstrap p, five seeds": f"{min(q['p, bootstrap'] for q in r):.2g} to {max(q['p, bootstrap'] for q in r):.2g}"})
    return pd.DataFrame(rows).to_string(index=False, float_format=lambda x: f"{x:.2g}")

print("\\nFigure 4 and its supplement, all recordings (asym: asymmetry, pl: peak lag):"); print(shift_table("fig4s1a-peak-lag-shift", crf, one_match, ("asym", "pl")))
print("\\nAbove 10 SD:"); print(shift_table("fig4s1cd-stricter-criterion", crf[crf.z > 10], one_match[one_match.z > 10], ("asym", "pl")))
print("\\nPen 1 (Figure 3D):"); print(shift_table("fig3d-asymmetry-pen1", crf[crf.pen == 1], one_match[one_match.pen == 1]))
for p in v.PENS:
    print(f"\\nPen {p}, combinations pooled:"); print(shift_table("asymmetry-shift-each-recording", crf[crf.pen == p], one_match[one_match.pen == p], pooled=True))
''',['context:pairs-share-neurons'])
add('a4shift','a5shiftx','code','''
# The comparisons without the nCRF pairs that may include one of the 8 smaller units that share spikes with another. The CRF pairs have no neuron numbers, so none can be left out there.
q = ncrf[clean]
print(f"{len(q)} of {len(ncrf)} nCRF pairs kept; all {len(crf)} CRF pairs")
cols = ["combo", "n_ncrf", "crf", "ncrf", "shift", "p", "lower"]
for name, a, b, column in (("asymmetry", crf, q, "asym"), ("peak lag", crf, q, "pl"), ("asymmetry, 10 SD", crf[crf.z > 10], q[q.z > 10], "asym"), ("peak lag, 10 SD", crf[crf.z > 10], q[q.z > 10], "pl"),
                           ("asymmetry, pen 1", crf[crf.pen == 1], q[q.pen == 1], "asym")):
    print(f"\\n{name}:"); print(v.compare(a, b, column)[cols].to_string(index=False, float_format=lambda x: f"{x:.3g}"))
print("\\nCombinations pooled, median nCRF asymmetry per pen without and with those pairs:", q.groupby("pen").asym.median().round(4).tolist(), ncrf.groupby("pen").asym.median().round(4).tolist())
''',['context:shared-spikes-shift'])
add('ef431ebe','a6slope','code','''
# The regressions and linear models with neurons as the unit, on the identified pairs, and without the units that share spikes.
def design(table, terms):
    return np.column_stack([np.ones(len(table)), table.asym] + [pd.get_dummies(table[t].astype(str), drop_first=True, dtype=float).values for t in terms])

def by_neuron(claim, col, key, table, terms=(), draws=1000):
    n, X, y = v.Neurons(table, neurons), design(table, terms), table[col].values
    fit = sm.OLS(y, X).fit()
    b, se = fit.params[1], v.clustered_se(X, fit.resid.copy(), n.j, n.k, 1)
    low, high, perm, centre = [], [], [], []
    for seed in v.seeds(claim):
        rng = np.random.default_rng(seed)
        boot = v.weighted_fits(X, y, n.weights(rng, draws))
        null = n.shuffled(key, rng, draws) @ np.linalg.pinv(X)[1]
        low.append(np.percentile(boot, 2.5)); high.append(np.percentile(boot, 97.5)); centre.append(null.mean())
        perm.append((1 + (np.abs(null - null.mean()) >= abs(b - null.mean())).sum()) / (draws + 1))
    return {"pairs": len(y), "coefficient": b, "p, pairs": fit.pvalues[1], "p, clustered": 2 * stats.norm.sf(abs(b) / se),
            "bootstrap 95% CI": f"{low[0]:.2f} to {high[0]:.2f}", "shuffle mean": centre[0], "p, shuffle": perm[0], "five seeds": f"{min(perm):.2g} to {max(perm):.2g}"}

for name, col, key, pooled, each, model in (("Ownership index", "MI_BO", "bo", "fig5a-bown-vs-asymmetry", "fig5a-bown-vs-asymmetry-sessions", "glm-bown-asymmetry"),
                                            ("Local contrast index", "MI_LC", "lci", "fig5b-lc-vs-asymmetry", "fig5b-lc-inconsistent-sessions", "glm-lc-asymmetry")):
    rows = [{"fit": "all", **by_neuron(pooled, col, key, known)}] + [{"fit": f"pen{p}", **by_neuron(each, col, key, known[known.pen == p])} for p in v.PENS]
    rows.append({"fit": "linear model", **by_neuron(model, col, key, known, ("combo", "pen"))})
    print(f"\\n{name}, neurons as the unit (shuffle: the neurons' indices shuffled within recording and compartment):")
    print(pd.DataFrame(rows).to_string(index=False, float_format=lambda x: f"{x:.2g}"))
    q, out = ncrf[clean], []
    for fit_name, t, terms in [("all", q, ())] + [(f"pen{p}", q[q.pen == p], ()) for p in v.PENS] + [("linear model", q, ("combo", "pen"))]:
        f = sm.OLS(t[col].values, design(t, terms)).fit()
        out.append(f"{fit_name} {f.params[1]:.3f} (p = {f.pvalues[1]:.2g})")
    print("Without the pairs that may include a unit that shares spikes:", "; ".join(out))
''',['context:slopes-share-neurons'])
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
head -c 300 entries/zhu-2026/reproduce_zhu_2026.ipynb; tail -c 50 entries/zhu-2026/reproduce_zhu_2026.ipynb | xxd | tail -2
cp entries/zhu-2026/reproduce_zhu_2026.ipynb $TMPDIR/orig.ipynb; python $TMPDIR/ed2.py && git diff --stat
cat > $TMPDIR/out.py <<'E'
import json,sys
nb=json.load(open('executed/zhu-2026/reproduce_zhu_2026.ipynb')); want=sys.argv[1:]
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code' or (want and c['id'] not in want): continue
    print(f"##### [{i}] {c['id']} {c['metadata'].get('tags','')}")
    for o in c['outputs']:
        print(''.join(o.get('text',[])) if 'text' in o else ('ERR '+str(o.get('evalue')) if o['output_type']=='error' else '<fig>'))
E
(time timeout 900 python tools/entry.py all entries/zhu-2026) 2>&1 | tail -30
python $TMPDIR/out.py a1readme a2allccg 08e7b7d0 ea572e3c 90c04fa8 ac300a90 a4shift a5shiftx a6slope | grep -v '^\*'; date -u
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "16f6056a",
   "metadata": {},
   "source": [
    "# Reproducing Zhu et al. (eLife 103255) from Dryad 7m0cfxq94\n",
    "\n",
    "**Paper.** Zhu S, Oh Y, Trepka E, Chen X, Moore T. Dependence of contextual modulation in macaque V1 on\n",
    "i00000020: 6f72 6d61 745f 6d69 6e6f 7222 3a20 350a  ormat_minor": 5.
00000030: 7d0a                                     }.
 entries/zhu-2026/reproduce_zhu_2026.ipynb | 191 ++++++++-
 entries/zhu-2026/v1flow.py                | 107 +++++
 tools/build_site.py                       | 645 +++++++++++++++++++++---------
 tools/site_assets/app.css                 |  38 +-
 tools/site_assets/list.js                 |  31 +-
 5 files changed, 807 insertions(+), 205 deletions(-)
Installed kernelspec registry-zhu-2026 in executed/zhu-2026/.venv/share/jupyter/kernels/registry-zhu-2026
0 error(s)
[... 259 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed3.py <<'E'
import json
P='entries/zhu-2026/reproduce_zhu_2026.ipynb'; nb=json.load(open(P)); by={c['id']:c for c in nb['cells']}
def rep(i,a,b):
    t=''.join(by[i]['source']); assert t.count(a)==1,(i,a,t.count(a)); by[i]['source']=t.replace(a,b).splitlines(True)
rep('ac300a90','np.arange(-1.1, 1.11, 0.1)','np.round(np.arange(-1.1, 1.11, 0.1), 3)')
rep('ac300a90','np.arange(-1.125, 1.13, 0.15)','np.round(np.arange(-1.125, 1.13, 0.15), 3)')
rep('ac300a90','np.arange(-1.1, 1.11, 0.2)','np.round(np.arange(-1.1, 1.11, 0.2), 3)')
rep('ac300a90','print("\\nPower of the dip','''print("\\nVariant, reading O1 (b), the criterion's bins:")
for p in v.PENS:
    c = computed[p, LARGEST[p]]
    x, s_b = c["bo"], c["p"][:, 0] < 0.05
    hh, far = np.histogram(x, edges)[0], np.abs(x - np.median(x))
    print(f"  pen{p}: maxima of more than 3 neurons " + ", ".join(f"{centres[i]:.1f}: {hh[i]}" for i in v.local_maxima(hh) if hh[i] > 3)
          + f"; median distance from the median, selective {np.median(far[s_b]):.3f}, others {np.median(far[~s_b]):.3f}")
print("\\nPower of the dip''')
rep('ef431ebe','{a.slope:.3f}, {a.pvalue:.1e}','{a.slope:.4f}, {a.pvalue:.1e}')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python $TMPDIR/ed3.py; timeout 900 python tools/entry.py all entries/zhu-2026 2>&1 | tail -2
python $TMPDIR/out.py 1e05eb76 749ff11e ac300a90 26a24c78 40b5b49b 1880ac8a ffb28cf2 f1d0efea 83278b1b| grep -v "      \|^$" ; grep -n '"methods_unavailable"\|"notebook"' schemas/attempt.schema.json | head; date -u
```

```
0 error(s)
pass  reproduce_zhu_2026.ipynb  (89 s)
##### [6] 1e05eb76 ['sanity']
pen1: spikes/s per 50 ms from -0.3 s: [0.6, 0.3, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 4.9, 3.9, 1.5, 0.9, 0.6, 0.6, 0.6, 0.5] | response above blank at p < 0.01: 139 of 142
pen2: spikes/s per 50 ms from -0.3 s: [1.7, 1.4, 1.1, 1.0, 1.0, 0.9, 1.1, 1.0, 5.0, 8.5, 3.7, 1.8, 1.4, 1.8, 1.8, 1.7] | response above blank at p < 0.01: 173 of 179
pen3: spikes/s per 50 ms from -0.3 s: [0.7, 0.6, 0.6, 0.4, 0.5, 0.5, 0.5, 0.6, 2.9, 4.0, 2.1, 1.3, 1.1, 1.0, 0.7, 0.7] | response above blank at p < 0.01: 143 of 152
pen4: spikes/s per 50 ms from -0.3 s: [0.9, 0.8, 0.7, 0.6, 0.7, 0.5, 0.7, 0.8, 1.8, 3.5, 2.1, 1.8, 1.7, 1.3, 1.1, 0.9] | response above blank at p < 0.01: 133 of 148
Stored values against those computed from spikes (0.05 to 0.5 s, 8x8 dva), per orientation code:
 pen  ori  max |index - stored|  max |LC - stored|  max |p - stored|  population rate  neurons preferring it
Orientation code of the stored indices: {1: 1, 2: 2, 3: 1, 4: 4}
Orientation code with the largest population mean response (reading O1 b): {1: 2, 2: 2, 3: 4, 4: 4}
##### [9] 83278b1b ['sanity']
nCRF pairs whose MI_BO and MI_LC match no / one / several pairs of neurons of their layers: 0 1974 144
CCG recomputed from 0.25 to 0.5 s (the deposited part of the 0.25 to 1 s window), 25 highest identified peaks per pen,
correlation with the stored raw CCG over +-20 ms (median), as labelled and with the lag reversed:
  pen1, 8x8 dva trials: 0.61 as labelled, 0.41 reversed; better as labelled in 23 of 25
  pen1, all trials: 0.85 as labelled, 0.49 reversed; better as labelled in 25 of 25
  pen2, 8x8 dva trials: 0.73 as labelled, 0.44 reversed; better as labelled in 24 of 25
  pen2, all trials: 0.89 as labelled, 0.58 reversed; better as labelled in 25 of 25
  pen3, 8x8 dva trials: 0.68 as labelled, 0.31 reversed; better as labelled in 25 of 25
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
git log -1 --format=%ad --date=iso
cat > $TMPDIR/ed4.py <<'E'
import json
P='entries/zhu-2026/reproduce_zhu_2026.ipynb'; nb=json.load(open(P)); by={c['id']:c for c in nb['cells']}
def g(i): return ''.join(by[i]['source'])
def put(i,t): by[i]['source']=t.strip('\n').splitlines(True)
def rep(i,a,b): 
    t=g(i); assert t.count(a)==1,(i,a,t.count(a)); put(i,t.replace(a,b))
def app(i,t): put(i,g(i).rstrip()+'\n'+t)
rep('16f6056a','No random numbers are drawn anywhere in this notebook.','No outcome uses random numbers. The checks that draw them (the power of the dip test, and the bootstrap and shuffle over neurons) run under the five seeds of the claim they bear on.')
rep('e794c204',"""The five values of
`layer_depth` are not described in the README, and the 0 that marks the 4C border is the third value in pens 1 and 2
and the second in pens 3 and 4.""","""The README, printed next, does not
describe the five values of `layer_depth`, and the 0 that marks the 4C border is the third value in pens 1 and 2
and the second in pens 3 and 4. The authors' bo_modulation_index.m shows how to read them: the lower borders of 5/6, 4C, 4A/B and 2/3 start at the second value
in pens 1 and 2 and at the first in pens 3 and 4. Read so, they give the stored compartment of every neuron.""")
app('983d31cc','''
CCGs from all trials fit the stored ones better than those from the 8x8 dva trials alone, in every penetration: the median correlation is 0.83 to 0.90 against 0.61 to 0.73 for the highest peaks, and over all 1974 identified pairs
the asymmetries correlate at 0.79 to 0.87 against 0.62 to 0.72. This favours reading O3 (b), that all presentations entered the CCGs, 4x4 dva included. All trials are also twice as many, which lowers the noise, so it does not prove it.
No claim here depends on O3, as the claims start from the stored CCGs. With all trials, the recomputed asymmetry has the stored sign in 80 to 92% of the pairs and the peak lag is within 1 ms in 50 to 67%, from a third of the window.''')
rep('f15be6df','The claims are judged on the stored orientation, the paper\'s own, as its code does. Reading (b) is shown as a variant.','''The claims are judged on the stored orientation, the paper's own, as its code does. This is an assumption wherever reading (b), shown as a variant, would give another outcome.''')
rep('514b6a4e','''The Methods remove such double counts within 50 um. Leaving the 8 smaller units out changes the
selective share from 21.4 to 20.9% and the slope of Figure 5A from -0.315 to -0.314.''','''The Methods remove such double counts within 50 um, but three of the ten pairs, all in pen 1, lie 5 to 16 um apart. Leaving the 8 smaller units out changes the
selective share from 21.4 to 20.9% and the slope of Figure 5A from -0.315 to -0.314. The other comparisons, slopes and linear models are repeated without them below.''')
rep('d4364972','With the orientation of the largest population response the total is 145 (23.3%), close to the paper\'s, but the split over penetrations changes.','''The outcome assumes the orientation of the stored indices, which the paper does not explain. With the orientation of the largest population response the total is 145 (23.3%), within tolerance, but pen 1 has 20.4% and pen 3 33.6%, outside it.''')
rep('3279453c','(chi-square 4.78, p = 0.19).','''(chi-square 4.78, p = 0.19).
This outcome assumes the orientation of the stored indices, which the paper does not explain. With the orientation of the largest population response the four fractions are 11.1, 31.1, 25.4 and 24.2% and the same test finds a dependence (chi-square 19.29, p = 2.4e-04), so the claim would not be reproduced.''')
app('27502cef','The counts assume the orientation of the stored indices. With the orientation of the largest population response they are 102 and 43, the second outside its tolerance.')
put('be0d90dd',g('be0d90dd').split('Unimodality is judged')[0]+'''The claim is judged on the criterion's own readings: (a) the histogram rises to one peak and falls, with no second peak formed by the selective neurons, and (b) the selective neurons lie further from the median. The paper judges by eye, so what counts as a peak is an assumption.
Two versions are shown, every local maximum (strict), and local maxima of more than 3 neurons. Hartigan's dip test, which the first version of this notebook used in place of (a), is shown as a variant with its power.''')
put('a4e412b5','''**Result: partially reproduced, on an assumption.** Reading (b) holds in all four recordings: the selective neurons lie further from the median index (0.220 against 0.117, 0.305 against 0.125, 0.233 against 0.104, 0.412 against 0.176).
Reading (a) does not. Strictly, every histogram has a second local maximum, so it holds in none. Ignoring bumps of 2 or 3 neurons it holds in pens 2 and 3 only.
In pen 1 the second peak, at 0.3 (22 neurons, 10 selective), is formed by the selective neurons in these bins: without them the counts fall steadily (31, 24, 14, 12, 5). Pen 4 has maxima of 16, 24 and 24 neurons, which remain without the selective ones.
The outcome is partial under both versions. With bins 0.15 or 0.2 wide every recording has one peak, so the extra peaks depend on the bin width; the criterion fixes it at 0.1.
The dip test rejects one mode in no recording (p = 0.67, 0.99, 0.47, 0.15), but this is weak evidence: with 142 neurons it detects two equal groups 0.4 apart in 3 to 4% of simulated samples, and 0.5 apart in 37 to 39%.
With the orientation of the largest population response pen 4 still has three peaks, so the outcome is the same.''')
app('431f60a4','The outcome therefore assumes the orientation of the stored indices, which the paper does not explain.')
app('67c4bf12','The test takes pairs as independent. The CRF pairs have no neuron numbers, so it cannot be repeated with neurons as the unit.')
app('e04b1a05','With neurons as the unit (table above) three of the four shifts keep p at most 0.012, and 4C-5/6 has p = 0.0017 by clustering and 0.056 by the bootstrap.')
app('ef69d7fe','The CRF file has no neuron numbers, depths or spikes, so the deposit cannot show why they differ.')
app('25ec8c31','With neurons as the unit p = 0.020 (clustered) or 0.033 (bootstrap).')
app('2da17fa7','The pooled effect is carried by pen 1. With neurons as the unit it is not significant (p = 0.079 clustered, 0.11 bootstrap).')
app('387f3216','With neurons as the unit the pooled shift is not significant (p = 0.095 clustered, 0.092 bootstrap).')
app('7ac15a32','With neurons as the unit p = 0.0033 (clustered) or 0.0018 (bootstrap).')
app('b5b578e5','''"Consistent" thus holds only in this pooled sense, which mixes a shift with a change in the make-up of the pairs. With neurons as the unit the pooled shift has p of at most 0.018 in pens 1, 3 and 4, and 0.059 (clustered) or 0.064 (bootstrap) in pen 2.''')
app('ab9b6d85','With neurons as the unit both pairings with layers 5/6 keep p at most 0.0054; those with layers 2/3 do not reach 0.05 (0.059 and 0.13 clustered, 0.098 and 0.18 bootstrap).')
app('c1d53c20','''This is also the most fragile: on the identified pairs alone its p is 0.054 with pairs as the unit. With neurons as the unit three of the eight comparisons have p < 0.05 by both methods (asymmetry for 4C-2/3, and peak lag for the two pairings with layers 5/6).''')
app('c70e0f63','With neurons as the unit, on the identified pairs, the relation holds: p = 4.3e-06 (clustered), bootstrap 95% CI -0.48 to -0.16, and p = 0.011 when the indices are shuffled among the neurons of a recording and compartment.')
rep('a454e59e','the slope is 0.000 in pen 1 and -0.118 (p = 0.057) in pen 3.','''the slope is 0.000 in pen 1 and -0.118 (p = 0.057) in pen 3, and the claim would not be reproduced. The paper does not say how the orientation was chosen, so the outcome rests on the stored one, an assumption.
With neurons as the unit the evidence within recordings is weaker. Clustered p is 0.016, 0.62, 0.0069 and 0.11 for pens 1 to 4, and the shuffle gives 0.008, 0.80, 0.17 and 0.37. These use the identified pairs, on which pen 4 has a slope of -0.130 (p = 0.085) even with pairs as the unit.''')
app('621d6cbe','''With the orientation of the largest population response the slope is 0.562 on the identified pairs, outside tolerance, so the outcome assumes the stored orientation.
Much of the pooled slope comes from differences between recordings and compartments: shuffling the indices among the neurons of a recording and compartment leaves a mean slope of 0.38, and the observed 0.44 does not differ from it (p = 0.53). The linear model below says the same.''')
app('bdf9df5e','''With the orientation of the largest population response pen 1 is positive (0.225, p = 0.13, identified pairs) and all four signs agree, so the outcome assumes the stored orientation.
The significant slopes are marginal once neurons are the unit: on the identified pairs clustered p is 0.032 in pen 2, 0.31 in pen 3 and 0.10 in pen 4.''')
app('2aae30c8','''That is outside tolerance, so the outcome assumes the stored orientation. With neurons as the unit the coefficient (-0.149, identified pairs) is not significant: p = 0.061 clustered, 0.12 by the shuffle, bootstrap 95% CI -0.32 to 0.02.''')
app('9b967494','With the orientation of the largest population response the coefficient is -0.014 (p = 0.72, identified pairs), still no effect but outside tolerance, so the outcome assumes the stored orientation. With neurons as the unit the effect stays absent (p = 0.49 clustered).')
rep('afa11af7','it decides nothing.','''it decides nothing, and its two results have opposite signs.
Read literally, the criterion gives "partially reproduced when one does", and part (2) holds. The claim stays blocked because part (1), the part that no other claim covers, was not tested and did not fail.''')
rep('43683b3e','| fig2e-bown-fraction | reproduced |\n| bown-all-compartments | reproduced |\n| bown-local-contrast-dependence | reproduced |\n| fig2e-unimodal-continuum | reproduced, on an assumption (dip test) |\n| fig2e-shared-side-preference | reproduced |','''| fig2e-bown-fraction | reproduced, on an assumption (stored orientation; pen 4 under reading b) |
| bown-all-compartments | reproduced, on an assumption (stored orientation) |
| bown-local-contrast-dependence | reproduced, on an assumption (stored orientation) |
| fig2e-unimodal-continuum | partially reproduced, on an assumption (what counts as a peak) |
| fig2e-shared-side-preference | reproduced, on an assumption (stored orientation) |''')
rep('43683b3e','| fig5a-bown-vs-asymmetry, fig5a-bown-vs-asymmetry-sessions | reproduced |\n| fig5b-lc-vs-asymmetry, fig5b-lc-inconsistent-sessions | reproduced |\n| glm-bown-asymmetry, glm-lc-asymmetry | reproduced |','''| fig5a-bown-vs-asymmetry | reproduced |
| fig5a-bown-vs-asymmetry-sessions | reproduced, on an assumption (stored orientation) |
| fig5b-lc-vs-asymmetry, fig5b-lc-inconsistent-sessions | reproduced, on an assumption (stored orientation) |
| glm-bown-asymmetry, glm-lc-asymmetry | reproduced, on an assumption (stored orientation) |''')
rep('43683b3e','| fig3ab-lag-distance-and-order | blocked: data missing |','| fig3ab-lag-distance-and-order | blocked: data missing (part 2 holds, part 1 cannot be tested) |')
rep('43683b3e','**How far this goes.**','''A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**What the outcomes rest on.** Nine outcomes assume the orientation of the stored indices. The paper gives no rule for it. At the orientation of the largest population response each of them would change, and ownership would depend on compartment (p = 2.4e-04).

**Pairs are not independent.** The paper and the criteria test pairs as if they were. The 1974 identified nCRF pairs join 389 neurons. With neurons as the unit the variance of the pooled comparisons in Figure 4 and its supplement is 3.6 to 9.9 times larger by clustering.
The shift of asymmetry stays significant for 4C-2/3 and 4A/B-5/6 and not for 4A/B-2/3 and 4C-5/6; the pooled ownership slope stays significant; its coefficient in the linear model does not (p = 0.061 to 0.12). The CRF pairs have no neuron numbers, so for the comparisons their variance is assumed to grow as that of the nCRF pairs does.

**How far this goes.**''')
rep('43683b3e','Unimodality is judged with a dip test, where the paper judges by eye.','Unimodality is judged from the local maxima of the histogram, where the paper judges by eye.')
rep('43683b3e','share 53 to 95% of the smaller unit\'s spikes to the millisecond.','share 53 to 95% of the smaller unit\'s spikes to the millisecond, three of them within the 50 um the Methods say were cleaned. Without the 8 smaller units every comparison keeps its direction and p < 0.05, and the ownership slopes and model coefficient stay within tolerance.')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
p='entries/zhu-2026/entry.yaml'; s=open(p).read(); open(p,'w').write(s.replace('runtime_minutes: 1\n','runtime_minutes: 2\n'))
p='entries/zhu-2026/README.md'; s=open(p).read()
O=' on an assumption'
for a,b in (("| `fig2e-bown-fraction` | Reproduced |","| `fig2e-bown-fraction` | Reproduced, on an assumption |"),("| `bown-all-compartments` | Reproduced |","| `bown-all-compartments` | Reproduced, on an assumption |"),
 ("| `bown-local-contrast-dependence` | Reproduced |","| `bown-local-contrast-dependence` | Reproduced, on an assumption |"),("| `fig2e-unimodal-continuum` | Reproduced, on an assumption |","| `fig2e-unimodal-continuum` | Partially reproduced, on an assumption |"),
 ("| `fig2e-shared-side-preference` | Reproduced |","| `fig2e-shared-side-preference` | Reproduced, on an assumption |"),
 ("| `fig5a-bown-vs-asymmetry`, `fig5a-bown-vs-asymmetry-sessions` | Reproduced |","| `fig5a-bown-vs-asymmetry` | Reproduced |\n| `fig5a-bown-vs-asymmetry-sessions` | Reproduced, on an assumption |"),
 ("| `fig5b-lc-vs-asymmetry`, `fig5b-lc-inconsistent-sessions` | Reproduced |","| `fig5b-lc-vs-asymmetry`, `fig5b-lc-inconsistent-sessions` | Reproduced, on an assumption |"),
 ("| `glm-bown-asymmetry`, `glm-lc-asymmetry` | Reproduced |","| `glm-bown-asymmetry`, `glm-lc-asymmetry` | Reproduced, on an assumption |"),
 ("The dependence of\nownership on asymmetry within pens 1 and 3 rests on the orientation the authors chose, which the paper does not explain.","""
Nine outcomes assume the orientation at which the authors stored the indices, which the paper does not explain. At the
orientation of the largest population response each of them would change; ownership would then depend on compartment, and
the slope on asymmetry within pen 1 would vanish.

The paper and the criteria treat pairs of neurons as independent. The notebook repeats the pair tests with neurons as the unit:
the pooled ownership slope and part of the shifts stay significant, and other shifts and the linear model's coefficient do not.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from
the paper's method."""),
 ("the direction of the CCGs against the spikes;","the direction, peak lag and asymmetry of the nCRF CCGs against the spikes;"),
 ("the analysis, under a minute.","the analysis, about two minutes.")):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
E
python $TMPDIR/ed4.py
python - <<'E'
import yaml
s=open('attempts/zhu-2026-01.yaml').read(); d=yaml.safe_load(s)
for w in (100,105,108,109,110,111,112,115): print(w, yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)==s)
E
timeout 900 python tools/entry.py all entries/zhu-2026 2>&1 | tail -2; date -u
```

```
2026-12-26 03:15:36 +0000
100 False
105 True
108 False
109 False
110 False
111 False
112 False
115 False
0 error(s)
pass  reproduce_zhu_2026.ipynb  (89 s)
Mon Dec 28 05:55:26 UTC 2026
```

**Agent**

Conclusions match the outputs, apart from two wordings I'm tightening. Now the attempt record, including the verification round with the verifier's reasons taken straight from its report.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed5.py <<'E'
import json,yaml,re
P='entries/zhu-2026/reproduce_zhu_2026.ipynb'; nb=json.load(open(P)); by={c['id']:c for c in nb['cells']}
def rep(i,a,b):
    t=''.join(by[i]['source']); assert t.count(a)==1,(i,a); by[i]['source']=t.replace(a,b).splitlines(True)
rep('b5b578e5','0.064 (bootstrap) in pen 2.','0.064 (bootstrap, 0.041 to 0.064 over the five seeds) in pen 2.')
rep('a4e412b5','wide every recording has one peak,','wide every recording has one peak of more than 3 neurons,')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')

R='attempts/zhu-2026-01.yaml'; d=yaml.safe_load(open(R)); O={o['claim']:o for o in d['outcomes']}
def note(c,t): O[c]['notes']=O[c]['notes'].rstrip()+' '+t
O1='The orientation is the one the stored indices use'
ASSUME=('Assumption: the orientation is the one the stored indices use, found by recomputing them from the spikes. It is the authors\' own choice, and their scripts load '
 'the indices as stored, but the paper does not say how it was made (O1; Methods, Modulation index for border ownership, "we only selected the optimal orientation for each recording population"). '
 'Reading (a), from the gratings, cannot be computed; reading (b), the largest population response, is shown and gives another outcome.')
for c in ('fig2e-bown-fraction','bown-all-compartments','bown-local-contrast-dependence','fig2e-shared-side-preference','fig5a-bown-vs-asymmetry-sessions','fig5b-lc-vs-asymmetry','fig5b-lc-inconsistent-sessions','glm-bown-asymmetry','glm-lc-asymmetry'):
    o=O[c]; dv=[x for x in o.get('deviations',[]) if not x.startswith(O1)]+[ASSUME]
    new={}
    for k,v in o.items():
        if k in('notes','deviations'): new.setdefault('assumed',True)
        new[k]=v
    new['deviations']=dv; o.clear(); o.update(new)
note('fig1c-crfs-overlap','The claims file adds that the paper gives no measure of the overlap, so the claim would also be methods_underspecified.')
note('fig2cd-example-neurons','All these neurons are in pens 2 and 4, where both readings of the optimal orientation agree.')
note('bown-all-compartments','The outcome depends on the orientation the authors chose. At the orientation of the largest population response (O1 b) the fractions are 11.1, 31.1, 25.4 and 24.2% and the test finds a dependence, chi-square(3) = 19.29, p = 2.4e-04; the claim would then not be reproduced. Question for the authors: how was each recording\'s optimal orientation chosen?')
note('bown-local-contrast-dependence','At the orientation of the largest population response (O1 b) the counts are 102 and 43, the second outside tolerance.')
o=O['fig2e-unimodal-continuum']; o['outcome']='partially_reproduced'
o['notes']=('Reading (b) holds in all four recordings (median distance from the median index, selective against others, 0.220 and 0.117, 0.305 and 0.125, 0.233 and 0.104, 0.412 and 0.176). Reading (a), one peak, holds strictly in none, and only in pen 2 and pen 3 when bumps of 2 or 3 neurons are ignored. '
 'Pen 1 has a second peak of 22 neurons at 0.3, 10 of them selective, which is gone without the selective neurons. Pen 4 has maxima of 16, 24 and 24, which remain without them. The outcome is partial under both versions, and also at the orientation of the largest population response, where pen 4 is the same. With bins 0.15 or 0.2 wide every recording has one peak of more than 3 neurons. '
 'Hartigan\'s dip test rejects one mode in no recording (p = 0.67, 0.99, 0.47, 0.15), but with 142 neurons it detects two equal groups 0.4 apart in 3.3 to 3.8% of simulated samples and 0.5 apart in 36.6 to 39.0% (five seeds). Question for the authors: was unimodality tested, and how are the tails defined?')
o['deviations']=['Assumption: a peak is a local maximum of the histogram with the bins of the criterion. The paper says that the distributions "generally appeared unimodal" and names no test. Every local maximum (strict) and those of more than 3 neurons are both shown.',
 'Changed after verification round 1: the first version judged reading (a) by the dip test and gave reproduced. The dip test is now a variant.',
 'The orientation is the one the stored indices use; reading O1 (b) gives the same outcome.']
o=O['fig3ab-lag-distance-and-order']
note('fig3ab-lag-distance-and-order','The two results have opposite signs and decide nothing. Read literally, the criterion gives partially reproduced when one part holds, and part (2) does. The claim stays blocked because part (1), which no other claim covers, was not tested and did not fail.')
note('fig3d-pl-crf','The CRF pairs have no neuron numbers, so the tests cannot be repeated with neurons as the unit.')
note('fig3d-asymmetry-pen1','With neurons as the unit p = 0.0037, 0.0020, 0.0017 and 4.4e-06 (clustered) and 0.012, 0.0057, 0.056 and 0.0025 (bootstrap).')
note('fig4-interlaminar-pair-counts','The CRF file has no neuron numbers, depths or spikes, so the deposit cannot show why the printed counts differ.')
note('fig4-asymmetry-4c-23','With neurons as the unit p = 0.020 (clustered) and 0.033 (bootstrap, 0.024 to 0.035 over five seeds).')
note('fig4-asymmetry-4ab-23','Pen 1 carries the pooled effect. With neurons as the unit it is not significant, p = 0.079 (clustered) and 0.11 (bootstrap, 0.088 to 0.11 over five seeds).')
note('fig4-asymmetry-4c-56','With neurons as the unit the pooled shift is not significant, p = 0.095 (clustered) and 0.092 (bootstrap, 0.081 to 0.092 over five seeds).')
note('fig4-asymmetry-4ab-56','With neurons as the unit p = 0.0033 (clustered) and 0.0018 (bootstrap, 0.0013 to 0.0020 over five seeds).')
note('asymmetry-shift-each-recording','"Consistent" holds only in this pooled sense. With neurons as the unit the pooled shift has p at most 0.018 in pens 1, 3 and 4, and in pen 2 0.059 (clustered) and 0.064 (bootstrap, 0.041 to 0.064 over five seeds).')
note('fig4s1a-peak-lag-shift','With neurons as the unit p = 0.059, 0.13, 0.0014 and 0.0012 (clustered) and 0.098, 0.18, 0.0054 and 0.0017 (bootstrap).')
note('fig4s1cd-stricter-criterion','With neurons as the unit p < 0.05 by both methods in three of the eight comparisons (asymmetry for 4C-2/3, peak lag for the two pairings with 5/6). The 4A/B-2/3 peak lag is the most fragile, with p = 0.054 on the identified pairs even with pairs as the unit.')
note('fig5a-bown-vs-asymmetry','With neurons as the unit, on identified pairs, the slope of -0.322 has p = 4.3e-06 (clustered), a bootstrap 95% CI of -0.48 to -0.16, and p = 0.011 when indices are shuffled among neurons of a recording and compartment (0.007 to 0.011 over five seeds).')
note('fig5a-bown-vs-asymmetry-sessions','With neurons as the unit, on identified pairs, p = 0.016, 0.62, 0.0069 and 0.11 (clustered) and 0.008, 0.80, 0.17 and 0.37 (shuffle); pen 4 has p = 0.085 on those pairs with pairs as the unit.')
note('fig5b-lc-vs-asymmetry','That is outside tolerance. With neurons as the unit, on identified pairs, the slope of 0.442 has p = 5.2e-06 (clustered). Shuffling the indices among neurons of a recording and compartment leaves a mean slope of 0.38 and p = 0.53 (0.50 to 0.55 over five seeds), so much of the pooled slope comes from differences between recordings and compartments.')
note('fig5b-lc-inconsistent-sessions','With neurons as the unit, on identified pairs, p = 0.41, 0.032, 0.31 and 0.10 (clustered).')
note('glm-bown-asymmetry','With neurons as the unit, on identified pairs, the coefficient is not significant, p = 0.061 (clustered) and 0.12 (shuffle, 0.08 to 0.12 over five seeds), bootstrap 95% CI -0.32 to 0.02.')
note('glm-lc-asymmetry','That is outside the tolerance of the coefficient, with the effect still absent. With neurons as the unit, on identified pairs, p = 0.49 (clustered).')
UNIT='The paper and the criterion treat pairs as independent although neurons are shared between pairs; the outcome follows them, and tests with neurons as the unit are shown beside it.'
for c in ('fig3d-asymmetry-pen1','fig4-asymmetry-4c-23','fig4-asymmetry-4ab-23','fig4-asymmetry-4c-56','fig4-asymmetry-4ab-56','asymmetry-shift-each-recording','fig4s1a-peak-lag-shift','fig4s1cd-stricter-criterion'):
    O[c]['deviations'].append(UNIT[:-1]+', with the variance of the CRF pairs, which have no neuron numbers, assumed to grow as that of the nCRF pairs does.')
for c in ('fig5a-bown-vs-asymmetry','fig5a-bown-vs-asymmetry-sessions','fig5b-lc-vs-asymmetry','fig5b-lc-inconsistent-sessions','glm-bown-asymmetry','glm-lc-asymmetry'): O[c]['deviations'].append(UNIT)

F=d['findings']
def frep(i,a,b): assert F[i]['statement'].count(a)==1,(i,a); F[i]['statement']=F[i]['statement'].replace(a,b)
frep(1,'The Methods say that double-counted spikes within 50 um were removed.','The Methods say that double-counted spikes within 50 um were removed, and three of the ten pairs, all in session 1, lie 5 to 16 um apart.')
frep(1,'from -0.315 to -0.314.','from -0.315 to -0.314, and the comparisons of the CCGs keep their direction and significance.')
frep(4,"The `layer_depth` array is not described;","The `layer_depth` array is not described. The paper's bo_modulation_index.m shows that the lower borders of 5/6, 4C, 4A/B and 2/3 start at its second value in sessions 1 and 2 and at its first in sessions 3 and 4;")
F[4]['notebook']='reproduce_zhu_2026.ipynb'; F[4]['output']='finding-layer-depth'
frep(5,'If the gratings decided it,','The share of selective neurons, which does not depend on the compartment with the stored orientation (p = 0.19), does with the other (chi-square 19.29, p = 2.4e-04). If the gratings decided it,')
F.append({'kind':'other','about':'paper','statement':'The tests on pairs treat pairs as independent, but the 1974 nCRF pairs whose neurons can be identified join only 389 neurons, so the printed p-values are too small. With neurons as the unit the variance of the pooled comparisons of Figure 4 and its supplement is 3.6 to 9.9 times larger. The asymmetry shift stays significant for 4C-2/3 and 4A/B-5/6 and not for 4A/B-2/3 (p = 0.079) and 4C-5/6 (p = 0.095). The pooled slope of ownership on asymmetry stays significant (p = 4.3e-06), and its coefficient in the linear model does not (p = 0.061). The CRF pairs carry no neuron numbers, so their share of the variance is assumed.'})

# verification round
rp=open('transcripts/zhu-2026/verifier-1-report.md').read()
rows={m[0]:(m[1],m[2]) for m in re.findall(r'^\| ([a-z0-9-]+) \| (.+?) \| (.+?) \|$',rp,re.M) if m[0] in O}
assert set(rows)==set(O)
extra={
'fig2e-unimodal-continuum':' (B1) The notebook replaces the criterion\'s reading (a), one peak with no second peak formed by selective neurons, with Hartigan\'s dip test. Read strictly, (a) holds in none. In pen1 the second peak, at 0.3 (22 neurons, 10 selective), is formed by the selective neurons. Pen4 has maxima of 16, 24 and 24. The dip test is weak here; its p-values of 0.15 to 0.99 are therefore not evidence of unimodality.',
'fig3ab-lag-distance-and-order':' (B2) Read literally, the outcome is at least partially_reproduced. I keep it blocked because the new content, part (1), cannot be tested. The write-up should say that part (2) held. The proxies disagree in sign; the notebook is right not to decide on them.',
'fig2e-shared-side-preference':' (B3) At the orientation with the largest population response, pen3\'s median flips from -0.175 to +0.294.',
'fig2e-bown-fraction':' (B3) With the other orientation selective shares become 20.4% in pen1 and 33.6% in pen3.',
'fig5a-bown-vs-asymmetry-sessions':' (B3) With the other orientation the pen1 slope in Figure 5A becomes 0.000. The conclusions should say that the per-recording results depend on an orientation rule the paper does not give.',
'glm-bown-asymmetry':' (B3) With the other orientation the ownership GLM coefficient falls to -0.072 (p = 0.022).',
'asymmetry-shift-each-recording':' (B4) Pooling combinations within a recording mixes a change of composition with a shift. "Consistent" holds only in this pooled sense. (B9) The 16 comparisons cannot all be made, because pen4 has no neurons in 2/3; at most 14 exist.',
'fig4s1cd-stricter-criterion':' (B5) Pairs are treated as independent although each neuron enters many pairs, so p-values are too small. Marginal results are the most exposed: 10 SD 4A/B-2/3 lag p = 0.036.',
'fig5b-lc-inconsistent-sessions':' (B5) Pairs are treated as independent although each neuron enters many pairs, so p-values are too small. Marginal results are the most exposed: pen4 LC slope p = 0.042.',
'fig4-interlaminar-pair-counts':' (C2) The mismatch with the printed per-pen counts cannot be resolved from the deposit.',
'significant-ccg-fraction':' An nCRF-only approximation from 0.25 to 0.5 s was possible. It could not decide the claim, because the CRF side is absent.',
'fig4s1b-all-pairs-shift':' An nCRF-only approximation from 0.25 to 0.5 s was possible. It could not decide the claim, because the CRF side is absent.'}
U='The comparison is now repeated with neurons as the unit and without the units that share spikes; the notes and the conclusion give the results. Outcome unchanged.'
S='The outcome is now marked as assumed, since it rests on the stored orientation, and the conclusion says what the other orientation gives. '
V='The notebook now prints the bootstrap and shuffle over neurons and the fits without the units that share spikes. Outcome unchanged.'
resp={
'fig1c-crfs-overlap':'The notes now add that the paper gives no measure of the overlap. Outcome unchanged.',
'fig1d-orientation-column':'No change.',
'fig2cd-example-neurons':'No change of outcome; the conclusion and notes already mark the match as existence only.',
'fig2e-bown-fraction':S+'Outcome unchanged.',
'bown-all-compartments':S+'The variant had not been run for this claim. At the orientation of the largest population response the same test finds a dependence on compartment (chi-square 19.29, p = 2.4e-04), which round 2 should weigh. Outcome unchanged.',
'bown-local-contrast-dependence':S+'It had not been run for this claim, and gives 102 and 43. Outcome unchanged.',
'fig2e-unimodal-continuum':'Changed from reproduced to partially_reproduced. Reading (a) is now judged on the local maxima, strictly and without bumps of 3 neurons or fewer, and the outcome is partial under both. The dip test is kept as a variant with its simulated power. The histogram without the selective neurons and with other bins are shown.',
'fig2e-shared-side-preference':S+'Outcome unchanged.',
'fig3ab-lag-distance-and-order':'Kept blocked. The notebook, its summary and the notes now say that part (2) held, that the criterion read literally gives partially reproduced, and that the two proxies have opposite signs.',
'significant-ccg-fraction':'No change.','fig4s1b-all-pairs-shift':'No change.',
'fig3d-pl-crf':'The conclusion now says that the test cannot be repeated with neurons as the unit, as the CRF pairs have no neuron numbers. Outcome unchanged.',
'fig3d-pl-ncrf':'No change.',
'fig4-interlaminar-pair-counts':'The conclusion now says that the deposit cannot show why the counts differ. Outcome unchanged.',
'asymmetry-shift-each-recording':'The conclusion now says that "consistent" holds only in the pooled sense. '+U,
'fig5a-bown-vs-asymmetry':V}
for c in ('fig5a-bown-vs-asymmetry-sessions','fig5b-lc-vs-asymmetry','fig5b-lc-inconsistent-sessions','glm-bown-asymmetry','glm-lc-asymmetry'): resp[c]=S+V
res=[]
for c,o in O.items():
    vo,why=rows[c]; out=re.match(r'[a-z_]+',vo)[0]
    q=vo[len(out):].strip(' ,()'); 
    if q and out!='blocked': why=q[0].upper()+q[1:]+'. '+why
    why=re.sub(r'(, from)? \[\d+\]','',why)
    res.append({'claim':c,'agrees':c!='fig2e-unimodal-continuum','outcome':out,'reason':why+extra.get(c,''),'response':resp.get(c,U)})
d['verifications']=[{'date':'2026-12-26','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':"The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's full text. The verifier tested the ccg, asymmetry, peak_sd, anova and sign_test helpers on synthetic inputs, read the authors' code at the cited commit, and queried the Dryad API for version 414567. Its report is transcripts/zhu-2026/verifier-1-report.md.",'results':res}]
yaml.safe_dump(d,open(R,'w'),sort_keys=False,width=105,allow_unicode=True)
for r in res: print(r['claim'],r['agrees'],r['outcome'],'|',r['reason'][:110])
E
cp attempts/zhu-2026-01.yaml $TMPDIR/rec0.yaml; python $TMPDIR/ed5.py
# finding cell for layer_depth
cat > $TMPDIR/ed6.py <<'E'
import json
P='entries/zhu-2026/reproduce_zhu_2026.ipynb'; nb=json.load(open(P)); C=nb['cells']
n=[k for k,c in enumerate(C) if c['id']=='fdf25e8a'][0]
t='''import v1flow as v
print("README on the layers of the CCG files:", *[l for l in (v.ROOT / "README.md").read_text().splitlines() if "Layer ID" in l][:2], sep="\\n  ")
print("mentions layer_depth:", "layer_depth" in (v.ROOT / "README.md").read_text())
for name in ("CRF", "nCRF"):
    t = v.load_ccgs(name)[0]
    print(f"{name} file holds: first {sorted(t.first_ref_neuron_layer.unique())}, second {sorted(t.second_tgt_neuron_layer.unique())}")
for p in v.PENS:
    print(f"pen{p}: layer_depth {v.load_session(p)['layer_depth'].round().tolist()}")'''
C.insert(n+1,{'cell_type':'code','id':'a7layer','metadata':{'tags':['finding-layer-depth']},'execution_count':None,'outputs':[],'source':t.splitlines(True)})
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python $TMPDIR/ed6.py
timeout 900 python tools/entry.py all entries/zhu-2026 2>&1 | tail -4; python $TMPDIR/out.py a7layer; date -u
```

```
fig1c-crfs-overlap True blocked | The archive has no CRF-mapping spikes. The criterion also names no measure of overlap.
fig1d-orientation-column True blocked | The archive has no grating spikes or tuning values.
fig2cd-example-neurons True reproduced | Existence only. Four sets of four different neurons meet every printed value. This shows such neurons exist, n
fig2e-bown-fraction True reproduced | 133/621 (21.4%); pens 1 to 3 give 28.2, 27.9 and 18.4%. Pen4 matches only under reading (b): 15/179 = 8.4%, wh
bown-all-compartments True reproduced | All four fractions match, and chi2(3) = 4.78, p = 0.19.
bown-local-contrast-dependence True reproduced | 96 dependent and 37 independent. The interaction variant gives 79 and 54.
fig2e-unimodal-continuum False partially_reproduced | (b) holds in all four pens. (a) holds only in pens 2 and 3, if tail bumps of 2 to 3 neurons are ignored. Pen1 
fig2e-shared-side-preference True reproduced | Medians 0.137, 0.075, -0.175 and 0.102 are within tolerance. All sign tests have p < 0.05, though pen2 is marg
fig3ab-lag-distance-and-order True blocked | Part (2) holds. Part (1) needs depths and all 1099 significant CRF pairs of pen1. The file has 434, without de
significant-ccg-fraction True blocked | Only significant pairs of four combinations are deposited, with no CRF spikes. nCRF spikes stop at 0.5 s of a 
fig3d-pl-crf True reproduced | Medians 2, 2, 0, 0 ms; p = 2e-8, 2e-33, 0.52, 0.64.
fig3d-pl-ncrf True reproduced | Medians 0, 0, -2.5, 0 ms; p = 0.80, 0.70, 0.11, 0.56.
fig3d-asymmetry-pen1 True reproduced | All eight medians are within tolerance. All four shifts are downward, with p ≤ 0.0015.
fig4-interlaminar-pair-counts True reproduced | Reading (a) only. Totals are 2573 and 2118. CRF counts per pen are 434, 820, 899, 420, against the printed 274
fig4-asymmetry-4c-23 True reproduced | 0.0278 to 0.0121, p = 2.5e-10.
fig4-asymmetry-4ab-23 True reproduced | 0.0380 to 0.0220, p = 3.3e-10. The effect is carried by pen1: pen2 has p 
[... 33 more lines not kept]
```

**Agent**

The run is clean with the finding cell added. Last checks: writing style, consistency across files, and anything else that states the old outcome.

**Agent calls Bash**

```bash
git diff -U0 entries attempts | grep '^+' | grep -n "—\|–\|\brather\b" | cut -c1-200; grep -rln "zhu-2026" --include=* summaries README.md docs targets papers questions tests 2>/dev/null | head; git status --short entries attempts questions claims summaries executed; python - <<'E'
import yaml,collections
d=yaml.safe_load(open('attempts/zhu-2026-01.yaml')); print(collections.Counter(o['outcome'] for o in d['outcomes']), sum(bool(o.get('assumed')) for o in d['outcomes']), len(d['verifications'][0]['results']))
print([(f['kind'],f.get('severity')) for f in d['findings']])
print(yaml.safe_dump(d['verifications'][0]['results'][6],width=100,sort_keys=False))
E
timeout 100 python tools/entry.py check entries/zhu-2026 | tail -3; python $TMPDIR/d.py | grep -n "dip test" | cut -c1-220; date -u
```

```
papers/keys.yaml
 M attempts/zhu-2026-01.yaml
 M entries/zhu-2026/README.md
 M entries/zhu-2026/entry.yaml
 M entries/zhu-2026/reproduce_zhu_2026.ipynb
 M entries/zhu-2026/v1flow.py
Counter({'reproduced': 22, 'blocked': 5, 'partially_reproduced': 1}) 11 28
[('data_missing', 'major'), ('other', 'major'), ('metadata_insufficient', 'minor'), ('metadata_insufficient', 'minor'), ('metadata_error', 'minor'), ('methods_unavailable', None), ('methods_unavailable', None), ('paper_inconsistency', None), ('paper_inconsistency', None), ('selection_undocumented', None), ('other', None), ('other', None), ('code_mismatch', None), ('other', None)]
claim: fig2e-unimodal-continuum
agrees: false
outcome: partially_reproduced
reason: (b) holds in all four pens. (a) holds only in pens 2 and 3, if tail bumps of 2 to 3 neurons are
  ignored. Pen1 and pen4 have further peaks (see B1). (B1) The notebook replaces the criterion's reading
  (a), one peak with no second peak formed by selective neurons, with Hartigan's dip test. Read strictly,
  (a) holds in none. In pen1 the second peak, at 0.3 (22 neurons, 10 selective), is formed by the selective
  neurons. Pen4 has maxima of 16, 24 and 24. The dip test is weak here; its p-values of 0.15 to 0.99 are
  therefore not evidence of unimodality.
response: Changed from reproduced to partially_reproduced. Reading (a) is now judged on the local maxima,
  strictly and without bumps of 3 neurons or fewer, and the outcome is partial under both. The dip test
  is kept as a variant with its simulated power. The histogram without the selective neurons and with
[... 8 more lines not kept]
```

**Agent**

One inaccuracy to fix: the Figure 4 table serves five claims but uses only one claim's seeds, so the header sentence isn't exact. I'm correcting the sentence and doing the final run.

**Agent calls Bash**

```bash
python - <<'E'
P='entries/zhu-2026/reproduce_zhu_2026.ipynb'; s=open(P).read()
a='run under the five seeds of the claim they bear on.'; assert s.count(a)==1
open(P,'w').write(s.replace(a,'run under the five seeds of a claim they bear on; the table for Figure 4 serves five claims and uses those of `fig4s1a-peak-lag-shift`.'))
E
timeout 900 python tools/entry.py all entries/zhu-2026 2>&1 | tail -2; python $TMPDIR/out.py a4shift a6slope | grep -E "4C-2/3|4A/B-2/3|linear|all " | head -14; git status --short entries attempts; date -u
```

```
0 error(s)
pass  reproduce_zhu_2026.ipynb  (91 s)
Figure 4 and its supplement, all recordings (asym: asymmetry, pl: peak lag):
   asym   4C-2/3    300     426           0.64   2.2e-11                   8.3                   9.9          0.02         0.033          0.024 to 0.035
   asym 4A/B-2/3    972     554           0.59     3e-08                   9.9                    12         0.079          0.11           0.088 to 0.11
     pl   4C-2/3    300     426           0.59   1.1e-05                   5.4                   7.1         0.059         0.098           0.094 to 0.12
     pl 4A/B-2/3    972     554           0.56   0.00013                   6.2                   8.1          0.13          0.18            0.17 to 0.18
   asym   4C-2/3    124     227           0.71   2.5e-13                   7.1                   7.7        0.0061        0.0084          0.0084 to 0.01
   asym 4A/B-2/3    492     396           0.58   2.9e-05                     8                   9.5          0.14          0.17            0.15 to 0.17
     pl   4C-2/3    124     227           0.61   0.00026                   4.3                   5.8         0.078          0.13            0.13 to 0.13
     pl 4A/B-2/3    492     396           0.54     0.054                   4.8                   6.6          0.38          0.45            0.44 to 0.46
   asym   4C-2/3     59      67           0.77   2.6e-09                   4.2                   5.6        0.0037         0.012          0.011 to 0.016
   asym 4A/B-2/3    248      68           0.74     1e-09                   3.9                   4.9         0.002        0.0057        0.0057 to 0.0099
   asym   all    434     187           0.74   4.8e-26                   7.5                   8.8       0.00011       0.00037      0.00018 to 0.00037
   asym   all    820    1220           0.59   2.1e-13                    15                    16         0.059         0.064          0.041 to 0.064
   asym   all    899     308           0.65
[... 6 more lines not kept]
```

**Agent**

The round-1 revision of `zhu-2026-01` is done. One outcome changed, and the record now has 22 claims reproduced, 1 partially reproduced and 5 blocked. The entry re-ran from a clean environment with 0 errors (91 s). Nothing is committed.

## Outcomes
- **`fig2e-unimodal-continuum` changed from reproduced to partially reproduced.** The verifier was right that my dip test had replaced the criterion. Judged on the histogram peaks, "one peak" holds in no recording strictly, and only in pens 2 and 3 if bumps of 2 or 3 neurons are ignored. The dip test stays as a variant, with its low power shown.
- **`fig3ab-lag-distance-and-order` stays blocked**, as the verifier also concluded. The write-up now says part (2) held, and that the criterion read literally would give partially reproduced.
- **Nine reproduced outcomes are now marked as resting on an assumption:** the orientation at which the authors stored their indices, which the paper does not explain. Each would change at the orientation with the largest population response.

## For round 2 to weigh
- **`bown-all-compartments` reverses under the other orientation.** Ownership then depends on compartment (chi-square 19.29, p = 2.4e-04, against 4.78, p = 0.19). I had not run this variant in round 1.
- **Several pair-level results weaken when neurons are the unit.** These tests decide no outcome, but I added the problem as a finding about the paper.

| Result | p with neurons as the unit (clustered) |
|---|---|
| Pooled ownership slope | 4.3e-06 |
| Asymmetry shift, 4A/B-5/6 | 0.0033 |
| Asymmetry shift, 4C-2/3 | 0.020 |
| Ownership coefficient in the linear model | 0.061 |
| Asymmetry shift, 4A/B-2/3 | 0.079 |
| Asymmetry shift, 4C-5/6 | 0.095 |

## Added or corrected
- **README:** its full text is printed and its digest checked.
- **CCGs:** peak lag and asymmetry are recomputed from spikes for all 1974 identified nCRF pairs. All trials fit the stored values better than 8x8 dva trials alone.
- **Units that share spikes:** the CCG comparisons, slopes and linear models are repeated without the 8 smaller units. The CCG comparisons and ownership results hold.
- **`layer_depth`:** its meaning is taken from the authors' script, and it reproduces every neuron's stored compartment. This finding now has its own cell.
- **Record:** round 1 is recorded for all 28 claims, with the verifier's reasons and my responses.

## Not done, and why
- **Neuron-level tests on the CRF side:** those pairs have no neuron numbers, so their variance is assumed to grow as the nCRF pairs' does.
- **Printed CRF pair counts per recording:** the deposit cannot show why they differ from the files.
- **Supplementary files 1 to 3 and the figure images:** not available, so not compared.
- **Reader questions:** none added, because the verifier found no misreading that changes an outcome.

One of my shell commands hung for an hour on a mistake of mine; it cost time but affected no results.

## End of run

32 turns, 77 minutes, $3.30 at API prices, result: success.
