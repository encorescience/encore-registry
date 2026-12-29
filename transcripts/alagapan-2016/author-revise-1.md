# alagapan-2016 · author-revise-1 · run 52056005625

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls . entries/alagapan-2016 transcripts/alagapan-2016 paper questions; cat transcripts/alagapan-2016/verifier-1-report.md; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Sun Dec 27 04:33:00 UTC 2026
.:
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
[... 465 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c789b26a-6dc5-402f-9510-1b8a3bf9aa68/tool-results/b8in5d5k4.txt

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

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 420
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 460
}
```

```
460	   by subject, session and condition, and the ranges and units of every
461	   variable used. State each check of the metadata against the data.
462	3. **One section per tested claim.** Quote the claim. The cells that show the
463	   result carry the tag `claim:<id>`.
464	   - Print the numbers the conclusion rests on; a figure alone is not enough.
465	   - Give the range of every plotted quantity, or say how many points fall
466	     outside the axes.
467	   - When cells or trials come from several animals, break the result down by
468	     animal, or by session when there is one subject.
469	   - When a threshold or criterion is a choice, show how the result changes
470	     with it. Give every number its null or reference where the conclusion
471	     compares it with chance.
472	   - Report how much was dropped: units, trials, features, and fits that
473	     failed, did not converge or had nothing to fit.
474	   - Quote a bound or an effect size for every variant you show, not only the
475	     main one.
476	   - End with a short conclusion beginning "**Result: ...**". Every sentence
477	     in it must be backed by a number printed above it. Analyses run outside
478	     the notebook, while preparing, may be mentioned as not run here, but
479	     never decide an outcome or supply a number in the record.
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/alagapan-2016.yaml; ls attempts | grep alaga; ls -R executed | grep -i alaga; ls -la entries/alagapan-2016; cat questions/README.md; nproc; free -g
```

```
<persisted-output>
Output too large (44.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c789b26a-6dc5-402f-9510-1b8a3bf9aa68/tool-results/b5bs50ezr.txt

Preview (first 2KB):
# Claims for Alagapan, Schmidt, Lefebvre, Hadar, Shin & Frohlich (2016), PLoS Biology,
# "Modulation of Cortical Oscillations by Low-Frequency Direct Cortical Stimulation Is
# State-Dependent", doi:10.1371/journal.pbio.1002424. Dataset ZENODO:45811.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC4811434, open access JATS), in
# paper/10.1371-journal.pbio.1002424.txt: main text, Materials and Methods, Tables 1 and 2, figure
# legends and the legends of S1 to S5 Fig (the whole supplement). That file drops the displayed
# equations, so they were read in the JATS at Europe PMC. No PDF was supplied. Figures 1, 2 and 4
# and S1, S3, S4 and S5 Fig were viewed as images from the publisher's site. Values read off a
# figure are marked as such and are approximate.
#
# Code read. None. The paper links no analysis or model code ("custom scripts written in Matlab").
# It links only the Zenodo record, of which the title and description alone were read, not the file.
#
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/alagapan-2016/dcs.py entries/alagapan-2016/entry.yaml entries/alagapan-2016/README.md
```

```
"""Loading and measures for ZENODO:45811 (Alagapan et al. 2016, direct cortical stimulation).

The record holds one MATLAB file, read into memory from its published version and checked against the
MD5 the archive lists. Where each parameter comes from is said beside it. M1 to M6 and O1 to O4 are the
labels of the claims file (claims/alagapan-2016.yaml), which cites the paper for each.

Participants are indexed 0, 1, 2 for P001, P005, P008. "EC" is eyes-closed. "EO" is eyes-open, except for
P001, where it is the task-engaged state (the record's README). Epochs are 0 before, 1 during, 2 after.
"""
import hashlib
import io
import zlib

import fsspec
import numpy as np
import scipy.io
from scipy import stats

RECORD = "45811"          # zenodo:45811/45811, doi:10.5281/zenodo.45811
URL = "https://zenodo.org/api/records/45811/files/{}/content"
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
tail -40 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c789b26a-6dc5-402f-9510-1b8a3bf9aa68/tool-results/b5bs50ezr.txt; ls -R executed | head -30; cat attempts/alagapan-2016-01.yaml
```

```
<persisted-output>
Output too large (39.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c789b26a-6dc5-402f-9510-1b8a3bf9aa68/tool-results/bae65uys9.txt

Preview (first 2KB):
  - Header M6. Added that Figure 3A draws about 12, 16 and 10 parietal electrodes where Table 1 gives 24, 12 and 10.
  - Header, points where the paper disagrees with itself. Added two. P005's 10 Hz power during eyes-open stimulation is a decrease in one paragraph and "no change" in another, and the S1 Fig panels are titled "Resting State" where the legend says eyes-open.
  - Header and p005-stimulation-after. "A bar of about 0.01" now says error bar, which is what Figure 4B shows and what the tolerance rests on.
  - Header, not given claims. Added the spectral peaks of the three participants and P008's harmonic peak, with the reason they have no claim.
  - static-state-dependence. The rebuilt model kept the sum "only where it exceeds 0", which reads as zero elsewhere. The Results say the sine itself is used there.
  - network-eyes-closed (and the network claims that use its band). Reading (a) took power at the peak without saying whether the frequency is fixed. Figure 2C shows the narrow peak moving from about 5.1 to 5.3 Hz, so it is now the peak height in each epoch.
  - network-no-thalamus. The limit of twice the power before stimulation is not in the paper. Replaced by the comparison of network-no-cortico-cortical, closer to the level before than during. The eyes-open input is now named as open (Table 2 and the S1 Fig titles), for both claims on S1 Fig.
  - artifact-suppression. The criterion left out the 10 Hz peak without saying so. It now gives the reason, that Figure 3E shows no clear peak there.
  - p001-peak-shift-during. The expected 7.1 Hz was labelled task-engaged, but the paper does not say which state it comes from. The label is now neutral and reading (z), the peak over both states, is added.
  - figs5-local-enhancement.
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 30,330p claims/alagapan-2016.yaml
```

```
# The archive's description says the record holds electrode distances (trial x electrode), spectra
# (trial x frequency x channel x epoch) per participant and state, modulation indices, and the
# time series and spectra of both models. It says the first array of the eyes-open spectra is
# P001's task-engaged data. It names no raw ECoG.
#
# Methods fixed by the paper, cited in the criteria as M1 to M6.
# M1 Epochs. 5 s before, 5 s during and 5 s after stimulation (Results, paragraph on the
#    intracranial experiments; Methods, Data Analysis).
# M2 Spectra. Artifacts removed by template matching, line noise notched, common average
#    reference, Morlet wavelets at 0.1 Hz steps from 0.5 to 20 Hz and 1 Hz steps from 21 to 80 Hz
#    (Methods, Data Analysis).
# M3 Modulation index. MI = (S2 - S1) / (S2 + S1), with S the average power in the band, epoch 1
#    before stimulation, epoch 2 during or after it (Methods, Data Analysis, equation).
# M4 Bands. "A symmetric 3 Hz band" around the peak of the spectra for the endogenous frequency
#    and "a symmetric 2 Hz band" around 10 Hz for the stimulation frequency (Methods).
# M5 Tests. One-sample t test of the MI against 0 in each state; two-sample t test of the MI between
#    the two states (Methods, Statistics; Results). Threshold p < 0.05 (Figure 4B legend). Equal
#    variances are assumed, the default of the Matlab toolbox the paper names. The "+/-" values are
#    standard errors of the mean (Figure 4B legend).
# M6 Electrodes. Parietal electrodes only (Figure 3A legend), without the stimulating electrodes,
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p claims/alagapan-2016.yaml
```

```
statistics:
  - about: eyes-closed against task-engaged MI, endogenous frequency
    test: two sample t test
    p: 0.354
  - about: eyes-closed against task-engaged MI, stimulation frequency
    test: two sample t test
    p: 0.65
  criterion: A claim of absence, judged by Rule A on the two two-sample t tests (Methods, Statistics).
    The paired test of the Figure 4B legend is a variant (O4).
- id: p001-peak-shift-during
  statement: In P001, stimulation moved the oscillation frequency from the endogenous peak of 7.1 Hz
    toward 10 Hz, to a median peak of 9 Hz, in the task-engaged state only.
  source: Results, paragraph on participant P001; Figure 4A, left
  quote: in only the task-engaged state, there was an acceleration of oscillation frequency from the
    endogenous peak (7.1 Hz) toward 10 Hz with a median peak frequency at 9 Hz ( p = 0.010; Wilcoxon
    rank-sum test)
  statistics:
  - about: task-engaged peak frequency, during against before stimulation
    test: Wilcoxon rank-sum test
    p: 0.01
[... 337 more lines not kept]
```

**Agent**

Now the attempt record and the notebook with its executed outputs.

**Agent calls Bash**

```bash
cat attempts/alagapan-2016-01.yaml | head -c 28000; ls -R executed | head -30
```

```
schema_version: 3
id: alagapan-2016-01
datasets:
- archive: zenodo
  id: '45811'
  version: '45811'
  doi: 10.5281/zenodo.45811
  relation: primary
paper: doi:10.1371/journal.pbio.1002424
date: 2026-12-27
entry: alagapan-2016
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 435 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/alagapan-2016-01.yaml | tail -c +28001; ls executed
```

```
n for its t tests. The unit is taken as every trial and electrode pair, reading
    O1(a) of the claims file. The deposited MIs have one value per pair and their standard errors match
    the printed ones.
  - The paper does not say whether the bins at the edge of a band belong to it (Methods, Data Analysis,
    'a symmetric 2 Hz band'). They are left out, as in the deposited MIs, and the other choice is shown.
  - The endogenous peak is one per participant from the average spectrum before stimulation, reading O2(a),
    limits 4 to 10 Hz. The deposited MIs use one peak per electrode from the eyes-closed state, which
    the paper does not say (Methods, Data Analysis, 'around the peak of the spectra'). It is shown and
    not judged.
- claim: figs5-local-enhancement
  outcome: reproduced
  notebook: reproduce_alagapan_2016.ipynb
  output: claim:figs5-local-enhancement
  notes: Main readings, mean MI at 10 Hz 0.114 within 20 mm (114 pairs, p = 2.2e-9) and 0.0059 beyond
    (630 pairs, p = 0.305). All 12 combinations agree. No pair is at exactly 20 mm. The absence of change
    beyond 20 mm holds only for the pool. P001 (0.026, p = 0.002) and P008 (0.044, p < 0.001) rise there
    and P005 falls (-0.041, p < 0.001). Within 20 mm all three are raised. Residual power at 30 to 50
    Hz near the electrodes during stimulation means that some of the local 10 Hz rise may be left over
    from the stimulation artifact.
  deviations:
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
N=$(find executed -name 'reproduce_alagapan*' | grep -v handover | head -1); [ -z "$N" ] && N=entries/alagapan-2016/reproduce_alagapan_2016.ipynb; echo $N
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); lo,hi=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells']):
    if not lo<=i<hi: continue
    print(f"##### {i} {c['cell_type']} {c['metadata'].get('tags','')} {c.get('id')}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback','')
        print('>>>',''.join(t))
E
python3 $TMPDIR/dump.py $N 0 23
```

```
<persisted-output>
Output too large (32.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c789b26a-6dc5-402f-9510-1b8a3bf9aa68/tool-results/bqbjd8vh0.txt

Preview (first 2KB):
executed/alagapan-2016/reproduce_alagapan_2016.ipynb
##### 0 markdown  cfcd2084
# Reproducing Alagapan et al. (2016) from ZENODO:45811

Paper. Alagapan S, Schmidt SL, Lefebvre J, Hadar E, Shin HW, Frohlich F (2016). Modulation of Cortical Oscillations by Low-Frequency Direct Cortical Stimulation Is State-Dependent. *PLoS Biology*. [doi:10.1371/journal.pbio.1002424](https://doi.org/10.1371/journal.pbio.1002424). The claims were written from the version of record in PubMed Central (PMC4811434), with its supplement.

Dataset. [ZENODO:45811](https://zenodo.org/records/45811), doi:10.5281/zenodo.45811, published 2016-02-09. This record is pinned because it is the one the paper cites, and it is the only version of the deposit. Zenodo also lists record 45783, with the same title and description and created the same day; its files are restricted, so it could not be compared.

| File | MD5 | Use |
|---|---|---|
| CompleteDataset.mat | a263310fe18a6b27208d067f5c7ee4ab | read whole into memory, MD5 checked on loading |
| README.docx | 0342d61a6048c19dea0ed0d63bb6eea1 | read while preparing; it repeats the record's description |

What it holds. Power spectra per trial, electrode and epoch for three patients in two states each, ready-made modulation indices (MI), electrode distances, and the output of the static and the network model. It holds no recorded voltage and no simulation of the model with a loop removed.

Random numbers are drawn only for the rebuilt network model, from the claims' own seeds.
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/alagapan-2016/reproduce_alagapan_2016.ipynb; python3 $TMPDIR/dump.py $N 1 14 | head -c 29000
```

```
##### 1 code  c4ca4238
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"      # many small matrix products, in several processes
import itertools
import time
from concurrent.futures import ProcessPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import dcs

pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 2, "font.size": 9,
                     "axes.edgecolor": "#888888"})
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
np.seterr(all="ignore")
np.set_printoptions(legacy="1.25")
[... 274 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/alagapan-2016/reproduce_alagapan_2016.ipynb; python3 $TMPDIR/dump.py $N 14 36 | head -c 29500
```

```
##### 14 code ['claim:static-osc-strength-endogenous'] aab32389
change = {"(i) percent of power before": 100 * (W - B) / B, "(iii) raw difference": W - B}
for name, c in change.items():
    k = c.argmax(axis=0)
    inside = (k > 0) & (k < 99) & (c[0] < c.max(axis=0)) & (c[-1] < c.max(axis=0))
    j = 19
    print(f"{name}: at stimulation strength {STIM[j]:.1f}, {c[0, j]:.4g} at oscillation strength {OSC[0]}, largest {c[k[j], j]:.4g} at "
          f"{OSC[k[j]]}, {c[-1, j]:.4g} at {OSC[-1]}; maximum strictly inside and both ends lower: {bool(inside[j])}")
    print(f"   over all {len(STIM)} stimulation strengths it holds for {inside.sum()}; not for {STIM[~inside].round(1).tolist() if inside.any() else 'all'}")
print("(ii) total power of the spectrum: the sweep holds peak powers only, so it cannot be formed.")
fig, ax = plt.subplots(1, 2, figsize=(9, 3))
for a, x, y, lab in ((ax[0], OSC, change["(i) percent of power before"][:, 19], "Oscillation strength (stimulation 2)"),
                     (ax[1], STIM, change["(i) percent of power before"][19], "Stimulation strength (oscillation 10)")):
    a.plot(x, y, color=BLUE); a.set_xlabel(lab); a.set_ylabel("Change in 7 Hz power (%)"); a.set_ylim(0)
    print(f"plotted {lab}: {y.min():.2f} to {y.max():.2f} %")
plt.tight_layout(); plt.show()
>>> (i) percent of power before: at stimulation strength 2.0, 2.14 at oscillation strength 0.5, largest 11.62 at 9.5, 2.723 at 50.0; maximum strictly inside and both ends lower: True
   over all 100 stimulation strengths it holds for 99; not for [0.1]
(iii) raw difference: at stimulation strength 2.0, 1.337e+07 at oscillation strength 0.5, largest 1.702e+11 at 50.0, 1.702e+11 at 50.0; maximum strictly inside and both ends lower: False
   over all 100 stimulation strengths it holds for 0; not for all
[... 232 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/alagapan-2016/reproduce_alagapan_2016.ipynb; python3 $TMPDIR/dump.py $N 36 54 | head -c 29500
```

```
##### 36 markdown  19ca14e7
### network-no-thalamus and network-no-cortico-cortical (S1 Fig)

> With thalamic interactions absent, no endogenous alpha oscillation was generated, and stimulation produced an increase in power at stimulation frequency in the eyes-open and task-engaged states without any outlasting effect.

> Spectral dynamics of the model with cortico-cortical interactions absent revealed a lack of outlasting stimulation effects.

The record holds no simulation without a loop, so the model is rebuilt from the Methods and Table 2. The criterion sets a condition first: the full model must show the eyes-open enhancement (more power at the endogenous peak and at 10 Hz during stimulation, and at the endogenous peak after it) under the same choices. The deposited eyes-open simulation shows it. "Higher" is judged over eight repetitions with a one-sided Wilcoxon signed-rank test at p < 0.05, so that a chance difference between noisy epochs does not count (a choice made here).
##### 37 code  a5bfc9e0
FULL = [(-0.5, 0.85, 0.27), (-0.5, 0.85, 0.0)]
LESION = {"network-no-thalamus": (0.0, 0.85), "network-no-cortico-cortical": (-0.5, 0.0)}
jobs = []
for claim, (g1, g2) in LESION.items():
    lesion = [(g1, g2, i) for i in (0.27, 0.0, 0.5)]
    for k in range(5):
        seed = dcs.claim_seed(claim, 1000 * k)
        cond = FULL + lesion if k == 0 else FULL
        jobs.append(((claim, "(a) 1 ms steps, N 100"), seed, cond, dict(n=100)))
        jobs.append(((claim, "(b) 0.2 ms at dt 0.1 ms, N 100"), seed, cond, dict(n=100, dt=0.1)))
    seed = dcs.claim_seed(claim)
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/alagapan-2016/reproduce_alagapan_2016.ipynb; python3 $TMPDIR/dump.py $N 54 90 | head -c 29500
```

```
##### 54 markdown  a684ecee
### p001-peak-shift-during and p001-peak-shift-after

> in only the task-engaged state, there was an acceleration of oscillation frequency from the endogenous peak (7.1 Hz) toward 10 Hz with a median peak frequency at 9 Hz ( p = 0.010; Wilcoxon rank-sum test)

> The shift in peak frequency persisted at a median of 8.95 Hz ( p = 0.014) in the task-engaged state.
##### 55 code  b53b3a3d
def spectra_units(x, o1):
    """Spectra of P001 per unit: x is trial x frequency x electrode."""
    if o1 == "a":
        y = np.moveaxis(x, 1, 2).reshape(-1, x.shape[1])
        return y[~np.isnan(y[:, 0])]
    return np.nanmean(x, axis=0).T if o1 == "b" else np.nanmean(x, axis=2)
def shift(lo, hi, o1):
    g = f[:196]
    row = {"range": f"{lo:g}-{hi:g}", "O1": o1}
    for s, tag in (("EC", "EC"), ("EO", "task")):
        k = [np.array([dcs.local_max(g, y, lo, hi) for y in spectra_units(D["spectra"][s][0][:, :196, :, e], o1)]) for e in range(3)]
        k = [v[~np.isnan(v)] for v in k]
        row |= {f"{tag} before": np.median(k[0]), f"{tag} during": np.median(k[1]), f"{tag} after": np.median(k[2]),
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/alagapan-2016/reproduce_alagapan_2016.ipynb; python3 $TMPDIR/dump.py $N 44 54 | grep -v '^ [abc] ' | cut -c1-900
```

```
##### 44 code  f7177163
EXPECT = {("P001", "end", 1): (0.011, 0.01, -0.0042, 0.013), ("P001", "stim", 1): (0.034, 0.011, 0.0414, 0.011),
          ("P001", "end", 2): (0.0279, 0.0117, -0.031, 0.011), ("P001", "stim", 2): (-0.0017, 0.010, 0.030, 0.010),
          ("P005", "end", 1): (-0.006, 0.016, 0.034, 0.011), ("P005", "end", 2): (-0.071, 0.016, 0.035, 0.012),
          ("P005", "stim", 1): (-0.031, 0.015, -0.023, 0.010), ("P005", "stim", 2): (-0.048, 0.014, 0.010, 0.010),
          ("P008", "end", 1): (0.046, 0.014, 0.041, 0.010), ("P008", "stim", 1): (0.083, 0.017, 0.061, 0.020),
          ("P008", "stim", 2): (0.043, 0.015, -0.014, 0.013)}      # the claims file: mean and tolerance, EC then EO
def table(person, band, epoch, extra=False, skip=None):
    """All readings: one row per combination. extra adds the per-electrode peak, which the claims file does not list."""
    p, rows = dcs.PEOPLE.index(person), []
    peaks = ["-"] if band == "stim" else ["a", "b", "c"] + (["d"] if p == 0 else [])
    peaks = ["e"] if extra else peaks
    for o2, o3, edges, o1 in itertools.product(peaks, "abc", ("open", "closed"), "abc"):
        m = {}
        for s in dcs.STATES:
            c = 10.0 if band == "stim" else dcs.endogenous(D, p, o2, s)
            x = dcs.mi(D, p, s, epoch, c, dcs.HALF[o3][band], edges)
            if skip is not None:
                x = np.delete(x, skip, axis=1)
            m[s] = dcs.units(x, o1)
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/alagapan-2016/reproduce_alagapan_2016.ipynb; python3 $TMPDIR/dump.py $N 67 120 | grep -v '^ [abc]  *[-abcde]  *[abc] ' | head -c 29500
```

```
##### 67 code ['claim:p005-endogenous-during'] 735b90b4
t = report("P005", "end", 1, "0", "+", True)
>>> P005, endogenous, during; EC eyes-closed, EO eyes-open
paper: EC -0.0060 +/- 0.0160, EO 0.0340 +/- 0.0110

>>> O1 O2 O3  edges      ec ec_sem   p_ec      eo eo_sem   p_eo p_diff p_paired  n_ec  n_eo  tests  in tol  rule R

deposited MIs, every trial and electrode: {'ec': -0.0061, 'ec_sem': 0.0158, 'p_ec': 0.7009, 'eo': 0.0346, 'eo_sem': 0.0106, 'p_eo': 0.0015, 'p_diff': 0.0386, 'p_paired': nan, 'n_ec': 140.0, 'n_eo': 124.0}

>>> per-electrode peak (not in the claims file, not judged):
 O1 O2 O3  edges      ec ec_sem   p_ec      eo eo_sem   p_eo p_diff p_paired  n_ec  n_eo  tests  in tol  rule R

>>> electrode 4 left out, main readings:
 O1 O2 O3  edges      ec ec_sem   p_ec      eo eo_sem   p_eo p_diff p_paired  n_ec  n_eo  tests  in tol  rule R
electrode 4 left out: combinations that meet rule R 16 of 54

Rule R met by 9 of 54 combinations; tests alone by 17; by unit O1: {'a': 3, 'b': 6, 'c': 0} ; by band O3: {'a': 5, 'b': 4, 'c': 0}
Main readings meet it: {'open': False, 'closed': False}
Outcome by rule R: reproduced

[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/entry.py; ls ~/.cache 2>/dev/null; which uv python3; ls -d */.venv .venv 2>/dev/null; cat transcripts/alagapan-2016/author-report.md | head -80; for a in peterson-2021 hires-2015; do ls attempts | grep $a; done; grep -l "round: 1" attempts/*.yaml | head -3
```

```
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; P=paper/10.1371-journal.pbio.1002424.txt; wc $P; grep -n -i -E "matlab|rank-sum|ranksum|notch|60 Hz|harmonic|per stimulation|trials|stimulation pair|pairs|S\(t\)|200 ?μs|biphasic|integrat|Euler|20 mm|artifact" $P | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls executed/alagapan-2016 -a; cat entries/alagapan-2016/requirements.in; python3 -c "import numpy,scipy,pandas,matplotlib,fsspec,aiohttp;print(1)"; cat scripts 2>/dev/null | head -3; sed -n '/verifications/,$p' schemas/attempt*.json | head -120; ls schemas; F=$(grep -l "round: 1" attempts/*.yaml | head -1); echo $F; grep -n -A30 "^verifications" $F | head -70
```

```
.
..
.clean-run.json
.venv
reproduce_alagapan_2016.ipynb
result.json
aiohttp
fsspec
matplotlib
numpy
pandas
requests
scipy
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,scipy,pandas,matplotlib,fsspec,aiohttp;print(1)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
    "verifications": {
      "type": "array",
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
ls executed/alagapan-2016/.venv/bin | head -30; executed/alagapan-2016/.venv/bin/python -c "import numpy,scipy;print(numpy.__version__,scipy.__version__)"; sed -n 183,184p paper/*.txt; sed -n 187,189p paper/*.txt; sed -n 207,209p paper/*.txt; sed -n 179,181p paper/*.txt; sed -n 105,167p paper/*.txt; grep -rln "verifications:" attempts | head -2 | xargs -I{} sh -c 'grep -A14 "^verifications" {}; grep -B2 -A6 "response:" {} | head -20'; env | grep -i -E "proxy|TMPDIR"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cp -r executed/alagapan-2016/.venv $TMPDIR/venv 2>/dev/null; PY=$PWD/executed/alagapan-2016/.venv/bin/python
cat > $TMPDIR/w/a.py <<'E'
import sys; sys.path.insert(0,'entries/alagapan-2016')
import numpy as np, dcs, itertools, pickle, warnings
warnings.filterwarnings('ignore')
from scipy import stats
D=dcs.load(); pickle.dump(D,open(sys.argv[1],'wb')); f=D['f']
DIST=dcs.distances(D)
for p in range(3):
    r=D['distance_rows'][p]; print(p, 'nanrows',np.flatnonzero(np.isnan(r).all(axis=1)))
    r=r[~np.isnan(r).all(axis=1)]
    lab=[]
    u=[]
    for row in r:
        for i,q in enumerate(u):
            if np.allclose(q,row): lab.append(i);break
        else: u.append(row);lab.append(len(u)-1)
    print(p,'row labels',lab)
    for s in dcs.STATES:
        z=np.isnan(D['spectra'][s][p][:,0,:,0])
        print(s,[np.flatnonzero(k).tolist() for k in z], 'near5 by label',[np.flatnonzero(q<6).tolist() for q in u], [int((q<20).sum()) for q in u])
E
$PY -B $TMPDIR/w/a.py $TMPDIR/w/D.pkl
```

```
0 nanrows []
0 row labels [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
EC [[], [], [], [], [], [], [], [], [4, 5], [6, 7], [8, 9], [10, 11], [], []] near5 by label [[], [], [], [], [], [], [], [], [4, 5], [6, 7], [8, 9], [10, 11], [], []] [0, 0, 0, 0, 0, 0, 0, 0, 6, 6, 6, 6, 7, 2]
EO [[], [], [], [], [], [], [], [], [4, 5], [6, 7], [8, 9], [10, 11], [], []] near5 by label [[], [], [], [], [], [], [], [], [4, 5], [6, 7], [8, 9], [10, 11], [], []] [0, 0, 0, 0, 0, 0, 0, 0, 6, 6, 6, 6, 7, 2]
1 nanrows []
1 row labels [0, 0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3]
EC [[], [], [], [], [], [], [], [9, 13], [9, 13]] near5 by label [[], [], [], [9, 13]] [0, 1, 2, 9]
EO [[], [], [], [], [], [], [9, 13], [9, 13]] near5 by label [[], [], [], [9, 13]] [0, 1, 2, 9]
2 nanrows [ 4  5  6 11 12 17 18 19 20 25 26 27]
2 row labels [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4]
EC [[0, 1], [0, 1], [2, 3], [2, 3], [4, 5], [4, 5], [6, 7], [6, 7], [8, 9], [8, 9]] near5 by label [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]] [3, 4, 3, 3, 3]
EO [[0, 1], [0, 1], [2, 3], [2, 3], [4, 5], [4, 5], [6, 7], [6, 7], [8, 9], [8, 9]] near5 by label [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]] [3, 4, 3, 3, 3]
```

**Agent calls Bash**

```bash
PY=$PWD/executed/alagapan-2016/.venv/bin/python
cat > $TMPDIR/w/b.py <<'E'
import sys; sys.path.insert(0,'entries/alagapan-2016')
import numpy as np, dcs, itertools, pickle, warnings, time
warnings.filterwarnings('ignore')
from scipy import stats
D=pickle.load(open(sys.argv[1],'rb')); f=D['f']; DIST=dcs.distances(D)
M={(p,s):dcs.mi(D,p,s,1,10.,1.) for p in range(3) for s in dcs.STATES}
# --- P005 assignments
from sympy.utilities.iterables import multiset_permutations as mp
E
sed -i '$d' $TMPDIR/w/b.py
cat >> $TMPDIR/w/b.py <<'E'
def arrangements(labels):
    return sorted(set(itertools.permutations(labels)))
def third(z,hz):
    i=int(np.argmin(np.abs(f-hz))); return z[:,i]/(.5*(z[:,i-2]+z[:,i+2]))
def excess(p,s,hz,e):
    r=third(D['spectra'][s][p],hz); return r[...,e]/r[...,0]
r=D['distance_rows'][1]; U=r[[0,5,9,13]]
def moments(x): return np.array([x.size,x.sum(),(x**2).sum()])
def pval(m):
    n,s,q=m; mean=s/n; sd=np.sqrt((q-n*mean**2)/(n-1)); t=mean/(sd/np.sqrt(n)); return mean,2*stats.t.sf(abs(t),n-1)
t0=time.time()
fixed=[np.zeros(3),np.zeros(3)]
for p in (0,2):
    for s in dcs.STATES:
        k=~np.isnan(M[p,s]); y=M[p,s][k]; x=DIST[s][p][k]
        fixed[0]+=moments(y[x<20]); fixed[1]+=moments(y[x>20])
T={}
for s in dcs.STATES:
    m=M[1,s]; T[s]=np.array([[[moments(row[(~np.isnan(row))&(g<20)]),moments(row[(~np.isnan(row))&(g>20)])] for g in U] for row in m])
res=[]
for name,splits in (('2/2',[(3,2,2)]),('any',[c for c in itertools.product(range(6),range(5),range(5)) if sum(c)==7])):
  out=[]
  for c in splits:
    A=arrangements(sum(([g]*n for g,n in enumerate(c)),[])); B=arrangements(sum(([g]*(t-n) for g,(t,n) in enumerate(zip((5,4,4),c))),[]))
    a=np.array([sum(T['EC'][i,g] for i,g in enumerate(q)) for q in A])+T['EC'][7,3]+T['EC'][8,3]
    b=np.array([sum(T['EO'][i,g] for i,g in enumerate(q)) for q in B])+T['EO'][6,3]+T['EO'][7,3]
    tot=a[:,None]+b[None]
    o=[]
    for z in (0,1):
        m=tot[:,:,z]+fixed[z]; o+=list(pval(np.moveaxis(m,-1,0)))
    out.append(np.array(o).reshape(4,-1))
  o=np.concatenate(out,axis=1)
  print(name,o.shape[1],'MI<20',o[0].min(),o[0].max(),'p',o[1].max(),'MI>20',o[2].min(),o[2].max(),'p',o[3].min(),o[3].max(),'meets',((o[0]>0)&(o[1]<.05)&(o[3]>=.05)).sum())
print(time.time()-t0)
# --- artifact
both=dcs.STATES
def pool(fn,people=(0,1,2),states=both):
    return np.concatenate([fn(p,s).ravel() for p in people for s in states])
mi=pool(lambda p,s:M[p,s]); d=pool(lambda p,s:DIST[s][p]); who=pool(lambda p,s:np.full(M[p,s].shape,p)); ec=pool(lambda p,s:np.full(M[p,s].shape,s=='EC'))
X={h:pool(lambda p,s:excess(p,s,h,1)) for h in (30,40,50,60)}
Xa={h:pool(lambda p,s:excess(p,s,h,2)) for h in (30,40,50,60)}
k=~np.isnan(mi); mi,d,who,ec=mi[k],d[k],who[k],ec[k]; X={h:v[k] for h,v in X.items()}; Xa={h:v[k] for h,v in Xa.items()}
E1=np.exp(np.mean([np.log(X[h]) for h in (30,40,50)],axis=0)); E2=np.exp(np.mean([np.log(Xa[h]) for h in (30,40,50)],axis=0))
near=d<20
for lab,q in (('all',near),*((dcs.PEOPLE[p],near&(who==p)) for p in range(3)),('far',~near)):
    print(lab,q.sum(),'spearman MI~excess',stats.spearmanr(mi[q],E1[q]),'median excess',np.median(E1[q]))
null=np.quantile(E2,.95); print('95% of after-stim excess',null,'near above',(E1[near]>null).sum(),'far above',(E1[~near]>null).sum())
def tt(v): return len(v),v.mean(),stats.ttest_1samp(v,0).pvalue
for cut in (1.0,1.02,null,1.1,9):
    ok=E1<cut; print('cut',cut,'near',tt(mi[near&ok]),'far',tt(mi[~near&ok]), [ (dcs.PEOPLE[p],)+tt(mi[near&ok&(who==p)]) for p in range(3) if (near&ok&(who==p)).sum()>2])
res=stats.linregress(np.log(E1[near]),mi[near]); print('regress intercept',res.intercept,res.intercept_stderr,res.slope,res.pvalue)
for p in range(3):
  for e in (True,False):
    q=(who==p)&(ec==e); print(dcs.PEOPLE[p],'EC' if e else 'EO','all',tt(mi[q]),'>20mm',tt(mi[q&~near]),'low excess',tt(mi[q&(E1<null)]))
# absolute
for hz in (10,20,30,40,50,60):
  i=int(np.argmin(np.abs(f-hz)))
  z=[pool(lambda p,s:third(D['spectra'][s][p],hz)[...,e] )[k] for e in range(3)]
  print(hz,'offset',f[i+2]-f[i],'near',[round(np.median(v[near]),3) for v in z],'far',[round(np.median(v[~near]),3) for v in z],'share>1 near',[round((v[near]>1).mean(),2) for v in z],'far',[round((v[~near]>1).mean(),2) for v in z])
E
$PY -B $TMPDIR/w/b.py $TMPDIR/w/D.pkl
```

```
2/2 18900 MI<20 0.09158219054602765 0.12141913312484255 p 3.4780701023799883e-06 MI>20 0.004554648947312194 0.00995371474728822 p 0.08452832082571692 0.4340776959601322 meets 18900
any 90090 MI<20 0.08967901534842944 0.12141913312484255 p 6.29967169168128e-06 MI>20 0.004554648947312194 0.010298098830663138 p 0.07390906392453195 0.4340776959601322 meets 90090
0.08134675025939941
all 114 spearman MI~excess SignificanceResult(statistic=np.float64(0.23737469877078232), pvalue=np.float64(0.010990735374306592)) median excess 1.0649254865440492
P001 50 spearman MI~excess SignificanceResult(statistic=np.float64(0.1670588235294118), pvalue=np.float64(0.24622103800644238)) median excess 1.0571495220754654
P005 40 spearman MI~excess SignificanceResult(statistic=np.float64(0.24202626641651034), pvalue=np.float64(0.13241649490984617)) median excess 1.0658054450146435
P008 24 spearman MI~excess SignificanceResult(statistic=np.float64(0.033913043478260865), pvalue=np.float64(0.8749966229566862)) median excess 1.0987006298982316
far 630 spearman MI~excess SignificanceResult(statistic=np.float64(0.03852746992487834), pvalue=np.float64(0.3343095388645817)) median excess 1.0016467609118394
95% of after-stim excess 1.0426229597898111 near above 75 far above 82
cut 1.0 near (15, np.float64(0.044221628881596975), np.float64(0.18457104197345459)) far (296, np.float64(0.005265548124278104), np.float64(0.5251927220642147)) [('P001', 10, np.float64(0.06235866549455586), np.float64(0.12627585697321564)), ('P005', 5, np.float64(0.00794755565567919), np.float64(0.9046942517914041))]
cut 1.02 near (24, np.float64(0.07739308654870379), np.float64(0.06801516068065967)) far (440, np.float64(0.005241120605405268), np.float64(0.4443538181422491)) [('P001', 13, np.float64(0.045964663617566535), np.float64(0.20898622332104827)), ('P005', 8, np.float64(0.006936926477936877), np.float64(0.9032329853027222)), ('P008', 3, np.float64(0.4014660127723437), np.float64(0.1446891514760488))]
cut 1.04262295978981
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
PY=$PWD/executed/alagapan-2016/.venv/bin/python
python3 - <<'E'
p='entries/alagapan-2016/dcs.py'; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
r("def simulate(seed, conditions, n=100, reps=8, dt=1.0, width=None, burn=2000):",
  "def simulate(seed, conditions, n=100, reps=8, dt=1.0, width=None, burn=2000, second=True, by_tau=True):")
r("    dt = 1 ms (reading (a) of the claims file), 0.2 ms at dt = 0.1 ms (reading (b)).\n",
"""    dt = 1 ms (reading (a) of the claims file), 0.2 ms at dt = 0.1 ms (reading (b)).
    second=False leaves out the -S phase: S(t) sampled at whole milliseconds has its 200 us phase of +S at the
    first sample of a cycle and is 0 at the next, so -S is never seen (not in the claims file, shown).
    by_tau=False adds S(t) to dV/dt without dividing it by tau, which departs from the printed equation (shown).
""")
r("s = amp if r < width else -amp if r < 2 * width else 0.0","s = amp if r < width else -amp if second and r < 2 * width else 0.0")
r("+ bias + drive + s)\n","+ bias + drive + (s if by_tau else s * te))\n")
r("- fi @ w[5] + s\n","- fi @ w[5] + (s if by_tau else s * ti)\n")
r("""def units(m, reading):""",'''def ranksum(a, b):
    """Two-sided p of the Wilcoxon rank-sum test as Matlab's ranksum gives it (Methods, Statistics: "Matlab
    Statistics Toolbox"): the normal approximation with tie and continuity corrections, exact for small samples
    without ties (fewer than 10 in one group and 20 in all)."""
    pooled = np.concatenate([a, b])
    exact = min(len(a), len(b)) < 10 and len(pooled) < 20 and len(np.unique(pooled)) == len(pooled)
    return stats.mannwhitneyu(a, b, alternative="two-sided", method="exact" if exact else "asymptotic").pvalue


def units(m, reading):''')
r('''def distances(d):''','''def pair_blocks(d, p):
    """The distinct distance rows of a participant (one per stimulated pair) and how many rows each has."""
    r = d["distance_rows"][p]
    r = r[~np.isnan(r).all(axis=1)]
    cuts = np.flatnonzero(np.abs(np.diff(r, axis=0)).max(axis=1) > 0) + 1
    blocks = np.split(r, cuts)
    return np.array([b[0] for b in blocks]), [len(b) for b in blocks]


def beside(d, p, state, hz, gap=2.0):
    """Power at hz over the mean of the bins `gap` Hz below and above it: trial x electrode x epoch."""
    x, near = d["spectra"][state][p], [int(np.argmin(np.abs(d["f"] - v))) for v in (hz - gap, hz, hz + gap)]
    return x[:, near[1]] / (0.5 * (x[:, near[0]] + x[:, near[2]]))


def distances(d):''')
open(p,'w').write(t)
E
cat > $TMPDIR/w/c.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys; sys.path.insert(0,'entries/alagapan-2016')
import dcs,time,numpy as np
from scipy import stats
from concurrent.futures import ProcessPoolExecutor
FULL=[(-.5,.85,.27),(-.5,.85,0.)]; L=[(0.,.85,.27),(0.,.85,0.),(0.,.85,.5)]; L2=[(-.5,0.,.27),(-.5,0.,0.),(-.5,0.,.5)]
def go(j):
    t=time.time(); r=dcs.run_job(j); return j[0],time.time()-t,r
if __name__=='__main__':
    J=[]
    for k in range(2):
        s=dcs.claim_seed("network-no-thalamus",1000*k)
        J+=[("plus only",s,FULL,dict(second=False)),("undiv both",s,FULL+[(-.5,.85,.5)]+L+L2,dict(by_tau=False)),("undiv plus",s,FULL+[(-.5,.85,.5)]+L+L2,dict(by_tau=False,second=False))]
    J.append(("b N300 short",s,FULL,dict(n=300,dt=.1)))
    t=time.time()
    with ProcessPoolExecutor(4) as ex:
        for name,el,rows in ex.map(go,J):
            print(name,round(el))
            for r in rows:
                e=[x.mean() for x in r['end']]; q=[x.mean() for x in r['ten']]
                w=lambda a,b: stats.wilcoxon(a-b,alternative='greater').pvalue
                print('  ',r['g1'],r['g2'],r['input'],round(r['peak_hz'],2),'sd',round(r['sd'],3),'end x%.2f x%.2f ten x%.2f x%.2f'%(e[1]/e[0],e[2]/e[0],q[1]/q[0],q[2]/q[0]),[round(w(*a),3) for a in ((r['end'][1],r['end'][0]),(r['ten'][1],r['ten'][0]),(r['end'][2],r['end'][0]))])
    print(time.time()-t)
E
$PY -B $TMPDIR/w/c.py
```

**Agent calls Bash**

```bash
PY=$PWD/executed/alagapan-2016/.venv/bin/python
cat > $TMPDIR/w/d.py <<'E'
import sys; sys.path.insert(0,'entries/alagapan-2016')
import numpy as np, dcs, pickle, warnings
warnings.filterwarnings('ignore')
from scipy import stats
D=pickle.load(open(sys.argv[1],'rb')); f=D['f']; g=f[:196]
def su(x,o):
    if o=='a':
        y=np.moveaxis(x,1,2).reshape(-1,x.shape[1]); return y[~np.isnan(y[:,0])]
    return np.nanmean(x,axis=0).T if o=='b' else np.nanmean(x,axis=2)
for lo,hi in ((5.6,11),(4,20),(7,11),(7,20)):
  for o in 'abc':
    for s in dcs.STATES:
      K=[np.array([dcs.local_max(g,y,lo,hi) for y in su(D['spectra'][s][0][:,:196,:,e],o)]) for e in range(3)]
      n=[(~np.isnan(v)).sum() for v in K]; v=[v[~np.isnan(v)] for v in K]
      print(lo,hi,o,s,'kept',n,'of',len(K[0]),[ (round(dcs.ranksum(v[e],v[0]),4),round(stats.ranksums(v[e],v[0]).pvalue,4)) for e in (1,2)])
E
$PY -B $TMPDIR/w/d.py $TMPDIR/w/D.pkl
```

```
plus only 5
   -0.5 0.85 0.27 7.03 sd 0.068 end x0.95 x1.03 ten x12.07 x1.38 [np.float64(0.961), np.float64(0.004), np.float64(0.156)]
   -0.5 0.85 0.0 5.08 sd 0.005 end x0.82 x0.82 ten x8.46 x0.94 [np.float64(0.926), np.float64(0.004), np.float64(0.875)]
undiv both 14
   -0.5 0.85 0.27 7.03 sd 0.068 end x0.98 x0.97 ten x5.26 x1.28 [np.float64(0.809), np.float64(0.004), np.float64(0.844)]
   -0.5 0.85 0.0 8.98 sd 0.005 end x130.43 x0.87 ten x329.49 x1.09 [np.float64(0.004), np.float64(0.004), np.float64(0.809)]
   -0.5 0.85 0.5 7.62 sd 0.004 end x0.94 x0.95 ten x67.92 x1.44 [np.float64(0.77), np.float64(0.004), np.float64(0.629)]
   0.0 0.85 0.27 7.23 sd 0.004 end x1.13 x1.03 ten x25.73 x1.36 [np.float64(0.32), np.float64(0.004), np.float64(0.527)]
   0.0 0.85 0.0 4.1 sd 0.004 end x0.66 x0.80 ten x30.99 x0.89 [np.float64(0.961), np.float64(0.004), np.float64(0.844)]
   0.0 0.85 0.5 8.59 sd 0.004 end x11.78 x0.67 ten x30.27 x1.19 [np.float64(0.004), np.float64(0.004), np.float64(0.945)]
   -0.5 0.0 0.27 7.03 sd 0.068 end x0.98 x0.98 ten x4.26 x1.20 [np.float64(0.844), np.float64(0.004), np.float64(0.844)]
   -0.5 0.0 0.0 7.62 sd 0.005 end x1.27 x0.88 ten x328.36 x0.81 [np.float64(0.02), np.float64(0.004), np.float64(0.578)]
   -0.5 0.0 0.5 8.4 sd 0.004 end x1.02 x0.82 ten x57.80 x1.00 [np.float64(0.629), np.float64(0.004), np.float64(0.844)]
undiv plus 14
   -0.5 0.85 0.27 7.03 sd 0.068 end x0.25 x0.88 ten x501.65 x0.87 [np.float64(1.0), np.float64(0.004), np.float64(0.996)]
   -0.5 0.85 0.0 8.98 sd 0.005 end x36871.71 x15.08 ten x93146.79 x30.68 [np.float64(0.004), np.float64(0.004), np.float64(0.004)]
   -0.5 0.85 0.5 7.62 sd 0.004 end x6.43 x0.96 ten x7405.16 x1.60 [np.float64(0.004), np.float64(0.004), np.float64(0.68)]
   0.0 0.85 0.27 7.23 sd 0.004 end x7.21 x1.05 ten x6494.85 x1.33 [np.float64(0.004), np.float64(0.004), np.float64(0.527)]
   0.0 0.85 0.0 4.1 sd 0.004 end x2.82 x0.81 ten x6251.39 x0.98 [np.float64(0.004), np.float64(0.004), np.float64(0.844)]
 
[... 30 more lines not kept]
```

```
5.6 11 a EC kept [np.int64(160), np.int64(160), np.int64(160)] of 160 [(np.float64(0.8727), np.float64(0.8723)), (np.float64(0.4389), np.float64(0.4389))]
5.6 11 a EO kept [np.int64(160), np.int64(160), np.int64(160)] of 160 [(np.float64(0.6551), np.float64(0.6548)), (np.float64(0.0165), np.float64(0.0165))]
5.6 11 b EC kept [np.int64(12), np.int64(12), np.int64(12)] of 12 [(np.float64(0.3997), np.float64(0.3865)), (np.float64(0.0321), np.float64(0.0304))]
5.6 11 b EO kept [np.int64(12), np.int64(12), np.int64(12)] of 12 [(np.float64(0.7285), np.float64(0.7075)), (np.float64(0.1746), np.float64(0.1659))]
5.6 11 c EC kept [np.int64(14), np.int64(14), np.int64(14)] of 14 [(np.float64(0.6783), np.float64(0.6625)), (np.float64(1.0), np.float64(0.9817))]
5.6 11 c EO kept [np.int64(14), np.int64(14), np.int64(14)] of 14 [(np.float64(0.9084), np.float64(0.8904)), (np.float64(0.0082), np.float64(0.0077))]
4 20 a EC kept [np.int64(160), np.int64(160), np.int64(160)] of 160 [(np.float64(0.1259), np.float64(0.1259)), (np.float64(0.257), np.float64(0.257))]
4 20 a EO kept [np.int64(160), np.int64(160), np.int64(160)] of 160 [(np.float64(0.1832), np.float64(0.1832)), (np.float64(0.0435), np.float64(0.0435))]
4 20 b EC kept [np.int64(12), np.int64(12), np.int64(12)] of 12 [(np.float64(0.7496), np.float64(0.729)), (np.float64(0.0321), np.float64(0.0304))]
4 20 b EO kept [np.int64(12), np.int64(12), np.int64(12)] of 12 [(np.float64(0.4521), np.float64(0.4357)), (np.float64(0.0564), np.float64(0.0531))]
4 20 c EC kept [np.int64(14), np.int64(14), np.int64(14)] of 14 [(np.float64(0.6783), np.float64(0.6625)), (np.float64(1.0), np.float64(0.9817))]
4 20 c EO kept [np.int64(14), np.int64(14), np.int64(14)] of 14 [(np.float64(0.2596), np.float64(0.2507)), (np.float64(0.1127), np.float64(0.1078))]
7 11 a EC kept [np.int64(158), np.int64(155), np.int64(157)] of 160 [(np.float64(0.5838), np.float64(0.5838)), (np.float64(0.0627), np.float64(0.0629))]
7 11 a EO kept [np.int64(159), np.int64(
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit.py <<'E'
import json, nbformat
P='entries/alagapan-2016/reproduce_alagapan_2016.ipynb'
nb=nbformat.read(P,4); C=nb.cells
def cell(tag=None,start=None,has=None):
    q=[c for c in C if (tag is None or tag in c.metadata.get('tags',[])) and (start is None or c.source.startswith(start)) and (has is None or has in c.source)]
    assert len(q)==1,(tag,start,has,len(q)); return q[0]
def rep(c,a,b):
    assert c.source.count(a)==1,(a,c.source.count(a)); c.source=c.source.replace(a,b)
def after(c,src,tags,code=True):
    n=(nbformat.v4.new_code_cell if code else nbformat.v4.new_markdown_cell)(src)
    if tags: n.metadata['tags']=tags
    C.insert(next(i for i,x in enumerate(C) if x is c)+1,n); return n
# --- peak shift
c=cell(has='def shift(lo, hi, o1):')
rep(c,'''        k = [v[~np.isnan(v)] for v in k]
''','''        row[f"{tag} kept"] = "/".join(str(int((~np.isnan(v)).sum())) for v in k) + f" of {len(k[0])}"
        k = [v[~np.isnan(v)] for v in k]
''')
rep(c,'stats.ranksums(k[1], k[0]).pvalue','dcs.ranksum(k[1], k[0])'); rep(c,'stats.ranksums(k[2], k[0]).pvalue','dcs.ranksum(k[2], k[0])')
c=cell('claim:p001-peak-shift-during')
rep(c,'print(main_shift.round(4).to_string(index=False))','''kept = ["EC kept", "task kept"]
print(main_shift.drop(columns=kept).round(4).to_string(index=False))
print("\\nSpectra with a local maximum in the range, before/during/after (the others are dropped):")
print(main_shift[["range", "O1"] + kept].to_string(index=False))
print("Search from 7 Hz:"); print(scan[scan.range.str.startswith("7-")][["range", "O1"] + kept].to_string(index=False))
rows = [{"range": f"{lo:g}-{hi:g}", "O1": o1, **{f"{n} p {e}": fn(*(np.array([v for v in (dcs.local_max(f[:196], y, lo, hi) for y in spectra_units(
         D["spectra"]["EO"][0][:, :196, :, i], o1)) if v == v]) for i in (j, 0))) for n, fn in (("Matlab", dcs.ranksum), ("no correction", lambda a, b: stats.ranksums(a, b).pvalue))
         for j, e in ((1, "during"), (2, "after"))}} for lo, hi in ((5.6, 11), (4, 20), (7, 20)) for o1 in "abc"]
print("\\nTask-engaged rank-sum p with Matlab's tie and continuity corrections (used throughout) and without them:")
print(pd.DataFrame(rows).round(4).to_string(index=False))''')
# --- network
c=cell(has='jobs = []')
rep(c,'''    seed = dcs.claim_seed(claim)
    jobs.append(((claim, "(a) 1 ms steps, N 300")''','''        jobs.append(((claim, "(c) +S only, 1 ms, N 100"), seed, FULL, dict(n=100, second=False)))
    seed = dcs.claim_seed(claim)
    for second, label in ((True, "S then -S"), (False, "+S only")):
        jobs.append(((claim, f"not the paper's: {label}, not over tau"), seed, FULL + [(-0.5, 0.85, 0.5)] + lesion, dict(n=100, second=second, by_tau=False)))
    jobs.append(((claim, "(a) 1 ms steps, N 300")''')
rep(c,'jobs.sort(key=lambda j: -("dt" in j[3]) * len(j[2]))','''jobs.append((("network-no-thalamus", "(b) 0.2 ms at dt 0.1 ms, N 300"), dcs.claim_seed("network-no-thalamus"), FULL, dict(n=300, dt=0.1)))    # slow, run once
jobs.sort(key=lambda j: -("dt" in j[3]) * len(j[2]) * j[3]["n"])''')
rep(c,'def show(r):','''def means_ok(r):
    return r.end[1].mean() > r.end[0].mean() and r.ten[1].mean() > r.ten[0].mean() and r.end[2].mean() > r.end[0].mean()
def show(r):''')
rep(c,'''    print("  condition met in", sum(full_ok(r) for _, r in q.iterrows()), "of", len(q), "runs")''','''    print("  condition met in", sum(full_ok(r) for _, r in q.iterrows()), "of", len(q), "runs")
    loose = [(x[1].mean() / x[0].mean(), s[1].mean() / s[0].mean(), x[2].mean() / x[0].mean()) for x, s in ((r.end, r.ten) for _, r in q.iterrows() if means_ok(r))]
    print("  with means alone and no test:", len(loose), "runs; their factors (endogenous during, 10 Hz during, endogenous after):", [tuple(round(float(v), 2) for v in w) for w in loose])''')
c=cell('finding-network-pulse')
rep(c,'{show(r)}")','{show(r)}; condition met: {full_ok(r)}")')
rep(c,'q.pulse.str.startswith("(a) 1 ms steps, N 100"))]','q.pulse.str.startswith("(a) 1 ms steps, N 100") | q.pulse.str.startswith("(c)"))]')
# --- MI tables: by unit
c=cell(has='def report(person, band, epoch, ec, eo, diff):')
rep(c,'def report(','BY_UNIT = {}\ndef report('); rep(c,'    ok = t["rule R"].any()\n','    BY_UNIT[key] = t.groupby("O1")["rule R"].sum().to_dict()\n    ok = t["rule R"].any()\n')
# --- figs5
c=cell('claim:figs5-local-enhancement'); 
new=after(c,'''# P005: the zero spectra identify the pair of only 4 of its 17 trials. Every way of giving the other rows to the other trials.
blocks, counts = dcs.pair_blocks(D, 1)
MI5 = {s: dcs.mi(D, 1, s, 1, 10.0, 1.0) for s in both}
def moments(v):
    return np.array([v.size, v.sum(), (v ** 2).sum()])
def split(m, r):
    return np.array([moments(m[(~np.isnan(m)) & (r < 20)]), moments(m[(~np.isnan(m)) & (r > 20)])])
per_trial = {s: np.array([[split(m, r) for r in blocks] for m in MI5[s]]) for s in both}    # trial x block x (near, far) x moments
known = {s: np.isnan(MI5[s]).any(axis=1) for s in both}
others = sum(split(dcs.mi(D, p, s, 1, 10.0, 1.0), DIST[s][p]) for p in (0, 2) for s in both)
def all_ways(s, n):
    ways = np.array(sorted(set(itertools.permutations(np.repeat(np.arange(3), n)))))
    free = per_trial[s][~known[s]]
    return sum(free[i, ways[:, i]] for i in range(len(free))) + per_trial[s][known[s], 3].sum(axis=0)
def t_test(m):
    n, a, b = np.moveaxis(m, -1, 0)
    mean = a / n
    return mean, 2 * stats.t.sf(np.abs(mean) / np.sqrt((b - n * mean ** 2) / (n - 1) / n), n - 1)
print("P005 rows per stimulated pair:", counts, "; trials identified by zero spectra:", {s: np.flatnonzero(known[s] ) + 1 for s in both},
      "; electrodes within 20 mm of each pair:", (blocks < 20).sum(axis=1).tolist())
free_ec = int((~known["EC"]).sum())
for label, use in (("at least two trials per pair and state (Table 1)", [(3, 2, 2)]),
                   ("any split of the rows between the states", [n for n in itertools.product(*(range(k + 1) for k in counts[:3])) if sum(n) == free_ec])):
    got = [(all_ways("EC", n)[:, None] + all_ways("EO", [k - i for k, i in zip(counts, n)])[None] + others).reshape(-1, 2, 3) for n in use]
    (near_mi, far_mi), (near_p, far_p) = (np.moveaxis(v, -1, 0) for v in t_test(np.concatenate(got)))
    fine = (near_mi > 0) & (near_p < 0.05) & (far_p >= 0.05)
    print(f"{label}: {len(fine)} assignments; within 20 mm MI {near_mi.min():.4f} to {near_mi.max():.4f}, largest p {near_p.max():.1e}; "
          f"beyond MI {far_mi.min():.4f} to {far_mi.max():.4f}, p {far_p.min():.3f} to {far_p.max():.3f}; criterion met in {fine.sum()}")''',['claim:figs5-local-enhancement'])
h=cell('finding-harmonics-near')
h.source='''# Could it be what is left of the stimulation artifact? Its harmonics would then rise near the electrodes as well.
def pairs(fn):
    """fn(p, s) for every participant and state, the used trial and electrode pairs in one array."""
    return np.concatenate([fn(p, s)[~np.isnan(D["spectra"][s][p][:, 0, :, 0])] for p in range(3) for s in both])
far_near = pairs(lambda p, s: DIST[s][p]) < 20
print("Power at each frequency over the mean of the bins 2 Hz below and above, median over pairs (share of pairs above 1)")
for hz in (10, 20, 30, 40, 50, 60):
    v = pairs(lambda p, s: dcs.beside(D, p, s, hz))
    print(f"  {hz} Hz  " + "   ".join(f"{lab}: " + ", ".join(f"{e} {np.median(v[k, i]):.3f} ({(v[k, i] > 1).mean():.2f})" for i, e in enumerate(("before", "during", "after")))
                                   for lab, k in (("within 20 mm", far_near), ("further", ~far_near))))
print("\\nThe same relative to before stimulation, median over pairs:")
for hz in (30, 40, 50, 60):
    v = pairs(lambda p, s: dcs.beside(D, p, s, hz))
    a, b, c, d = (v[k, e] / v[k, 0] for e in (1, 2) for k in (far_near, ~far_near))
    print(f"  {hz} Hz: during, within 20 mm {np.median(a):.3f}, further {np.median(b):.3f}, rank-sum p {dcs.ranksum(a, b):.1e};  "
          f"after, {np.median(c):.3f} and {np.median(d):.3f}, p {dcs.ranksum(c, d):.2f}")'''
new2=after(h,'''# Does that excess explain the 10 Hz modulation near the electrodes? Excess of a pair: geometric mean over 30, 40 and 50 Hz of the
# ratio above, relative to before. "Showing excess" means above the 95th percentile of the same measure after stimulation.
ratio = [pairs(lambda p, s: dcs.beside(D, p, s, hz)) for hz in (30, 40, 50)]
during, later = (np.exp(np.mean([np.log(v[:, e] / v[:, 0]) for v in ratio], axis=0)) for e in (1, 2))
ten = pairs(lambda p, s: dcs.mi(D, p, s, 1, 10.0, 1.0))
person = pairs(lambda p, s: np.full(DIST[s][p].shape, p)); closed = pairs(lambda p, s: np.full(DIST[s][p].shape, s == "EC"))
limit = np.quantile(later, 0.95)
def one(k):
    return f"{ten[k].mean():+.4f} (n {k.sum()}, p {stats.ttest_1samp(ten[k], 0).pvalue:.2g})" if k.sum() > 2 else f"n {k.sum()}"
print(f"Limit {limit:.3f}; pairs showing excess: within 20 mm {(during[far_near] > limit).sum()} of {far_near.sum()}, further {(during[~far_near] > limit).sum()} of {(~far_near).sum()}")
for lab, k in (("all", person >= 0), *((q, person == p) for p, q in enumerate(dcs.PEOPLE))):
    r = stats.spearmanr(ten[far_near & k], during[far_near & k])
    print(f"  {lab:5s} within 20 mm, Spearman of 10 Hz MI with excess {r[0]:+.2f} (p {r[1]:.3f}); MI of all {one(far_near & k)}, without excess {one(far_near & k & (during <= limit))}")
fit = stats.linregress(np.log(during[far_near]), ten[far_near])
print(f"MI within 20 mm at no excess, from a line fitted to log excess: {fit.intercept:+.3f}, standard error {fit.intercept_stderr:.3f}")
print("S5 Fig test with the pairs showing excess left out:", {k: float(f"{v:.3g}") for k, v in line(np.where(far_near, 10.0, 30.0)[during <= limit], ten[during <= limit]).items() if k != "at 20"})
print("\\nMean 10 Hz MI during stimulation by participant and state:")
for p, q in enumerate(dcs.PEOPLE):
    for e, s in ((True, "EC"), (False, "EO")):
        k = (person == p) & (closed == e)
        print(f"  {q} {dcs.STATE_NAMES[p, s]:13s} all {one(k)}; beyond 20 mm {one(k & ~far_near)}; without excess {one(k & (during <= limit))}")''',['claim:figs5-local-enhancement','artifact-confound'])
# --- artifact cell
c=cell('claim:artifact-suppression')
c.source+='''
print("After suppression, during stimulation: share of pairs whose power stands above both neighbours' mean, before and during")
for hz in (20, 30, 40, 50, 60):
    v = pairs(lambda p, s: dcs.beside(D, p, s, hz)) > 1
    print(f"  {hz} Hz: within 20 mm {v[far_near, 0].mean():.2f} and {v[far_near, 1].mean():.2f}; further {v[~far_near, 0].mean():.2f} and {v[~far_near, 1].mean():.2f}")'''
# --- units
s=cell(start='## Summary'); i=C.index(s)
m=nbformat.v4.new_markdown_cell('''## The unit of the tests

Every trial and electrode pair counts as independent in the paper's tests, as the deposited MIs show. Electrodes of one trial share a common average reference and are not independent, so these p-values are too small. The next cell counts, for each claim judged by Rule R, the combinations that meet it by unit.''')
k=nbformat.v4.new_code_cell('''print(pd.DataFrame([{"who": p, "band": "endogenous" if b == "end" else "10 Hz", "epoch": ["", "during", "after"][e],
                    "pairs (a)": n["a"], "electrodes (b)": n["b"], "trials (c)": n["c"]} for (p, b, e), n in BY_UNIT.items()]).to_string(index=False))
print("Claims met by some combination with trials as the unit:", sum(n["c"] > 0 for n in BY_UNIT.values()), "of", len(BY_UNIT))''')
k.metadata['tags']=['test-unit']
C[i:i]=[m,k]
nbformat.write(nb,P)
E
cp entries/alagapan-2016/reproduce_alagapan_2016.ipynb $TMPDIR/w/orig.ipynb
PY=$PWD/executed/alagapan-2016/.venv/bin/python; python3 $TMPDIR/w/edit.py
cat > $TMPDIR/w/run.py <<'E'
import sys,os,pickle,nbformat,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/alagapan-2016'); import matplotlib; matplotlib.use('Agg')
import dcs; D=pickle.load(open(sys.argv[1],'rb')); dcs.load=lambda: D
g={}
nb=nbformat.read('entries/alagapan-2016/reproduce_alagapan_2016.ipynb',4)
want=('p001-peak','figs5','harmonics','artifact','test-unit')
for c in nb.cells:
    if c.cell_type!='code' or 'jobs = []' in c.source or 'sims' in c.source or 'precondition(' in c.source or 'bands' in c.source: continue
    show=any(w in t for t in c.metadata.get('tags',[]) for w in want)
    so=sys.stdout
    if not show: sys.stdout=open(os.devnull,'w')
    else: print('#####',c.metadata.tags)
    try: exec(c.source,g)
    finally: sys.stdout=so
E
time $PY -B $TMPDIR/w/run.py $TMPDIR/w/D.pkl | cut -c1-420
```

```
##### ['claim:p001-peak-shift-during']
Median peak frequency (Hz) and rank-sum p against before stimulation; expected 7.1 before and 9 during (task-engaged)
 range O1  EC before  EC during  EC after  EC p during  EC p after  task before  task during  task after  task p during  task p after
5.6-11  a       7.40       7.50      7.70       0.8727      0.4389         7.55         7.25        8.10         0.6551        0.0165
5.6-11  b       7.10       7.30      7.70       0.3997      0.0321         6.75         6.85        8.70         0.7285        0.1746
5.6-11  c       8.35       7.95      7.95       0.6783      1.0000         7.45         6.45        8.80         0.9084        0.0082
  4-20  a       7.30       7.10      7.70       0.1259      0.2570         5.80         5.15        6.55         0.1832        0.0435
  4-20  b       7.10       7.30      7.70       0.7496      0.0321         4.90         4.70        8.45         0.4521        0.0564
  4-20  c       8.35       7.95      7.95       0.6783      1.0000         5.75         4.75        8.05         0.2596        0.1127

Spectra with a local maximum in the range, before/during/after (the others are dropped):
 range O1            EC kept          task kept
5.6-11  a 160/160/160 of 160 160/160/160 of 160
5.6-11  b     12/12/12 of 12     12/12/12 of 12
5.6-11  c     14/14/14 of 14     14/14/14 of 14
  4-20  a 160/160/160 of 160 160/160/160 of 160
  4-20  b     12/12/12 of 12     12/12/12 of 12
  4-20  c     14/14/14 of 14     14/14/14 of 14
Search from 7 Hz:
range O1            EC kept          task kept
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/text.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/w/edit.py').read().split('# --- peak shift')[0])
def md(start): return cell(start=start)
c=md('The record does not say how the distance rows'); c.source='''The record does not say how the distance rows are ordered. P001 has the same 14 rows twice, once per state. P005 and P008 have rows grouped by stimulated pair with the states mixed, and P008 has 12 rows with no values. Matched by stimulated pair, every all-zero spectrum is an electrode about 5 mm from the centre of the stimulated pair, and every other electrode is 10.7 mm or more away. Taken in file order this fails for P005 and P008.

The zero spectra identify the pair of all 20 trials of P008, but of only 8 of P001's 28 trials and 4 of P005's 17, as the other pairs lie outside the deposited electrodes. For the rest of P005's trials the order of the pairs is an assumption, and so is giving three of the group of five rows to eyes-closed (Table 1 has two stimulations per pair and condition, and there are 9 eyes-closed trials). Only figs5-local-enhancement and the check on harmonics use distances, and that section runs every other assignment.

The distance is measured to the centre of the pair, since both stimulating electrodes are about 5 mm away in a 10 mm grid.'''
c=cell(has='**Result: not reproduced under the ranges the criterion lists.**'); c.source='''**Result: not reproduced under the ranges the criterion lists, and the result depends on the range.** In none of the six readings does the task-engaged peak move up during stimulation. The medians before and during are 7.55 and 7.25 Hz for single trials and electrodes (p = 0.655), and the smallest p of the six, 0.183, goes with a move down. The eyes-closed state does not shift either. Every spectrum has a peak in these ranges, so none is dropped.

The paper does not give the range. Of 180 other combinations of range and unit, 36 meet the criterion, all with a lower limit of 6.5 to 8 Hz. With trials averaged over electrodes and a search from 7 Hz, the median during stimulation is 8.95 Hz with p = 0.0114 (0.0108 without the corrections Matlab applies), close to the printed 9 Hz and 0.010. This may be what the paper did. It was found by scanning the data, and neither the paper nor the criterion names it, so it does not decide the outcome. With that range the median before stimulation is 7.75 Hz, not 7.1, and peaks below 7 Hz are left out. So the failure here is a failure under the two ranges listed, and not evidence that no shift is present.'''
c=cell(has='**Result: reproduced, resting on the range searched for the peak.**'); c.source='''**Result: reproduced, resting on the range searched for the peak.** With the range 5.6 to 11 Hz the task-engaged median rises from 7.55 to 8.10 Hz for single trials and electrodes (p = 0.0165), and from 7.45 to 8.80 Hz for trials (p = 0.0082). Both medians are within 0.895 Hz of 8.95 Hz, the first only just. The criterion is not met in the other four of the six readings, which are electrodes as the unit (p = 0.175) and every unit with the range 4 to 20 Hz. Of the 180 other combinations 76 meet it, against 36 for the shift during stimulation. The result is fragile, as it holds in two of six readings.'''
c=cell(has='**Result: reproduced, resting on the width of the band'); c.source='''**Result: reproduced by the letter of Rule R only, resting on a band the authors did not use.** The rule is met by 2 of 18 combinations, both with every trial and electrode pair and the 4 Hz band, O3(b) (eyes-open -0.0241, p = 0.006, eyes-closed -0.0440, p = 0.004). The deposited MIs show that the paper used 9.1 to 10.9 Hz. With that band both means are negative and within tolerance and eyes-closed is significant (-0.0326, p = 0.040), but eyes-open is not (-0.0189, p = 0.079, and p = 0.060 with the bins at the edge included).

The gap from the paper comes from electrode 4, whose deposited spectra do not give its deposited MIs. Without it the main readings meet the rule (-0.0242, p = 0.031, and -0.0329, p = 0.043). The deposited MIs give -0.0226 (p = 0.031) and -0.0308 (p = 0.043), the printed values. The file does not show whether the spectra or the MIs of electrode 4 are right, so the decrease in eyes-open is not settled by these data.'''
c=cell(has='**Result: reproduced, pooled over participants.**'); src='''**Result: reproduced, pooled over participants.** Within 20 mm the mean MI at 10 Hz is 0.114 (114 pairs, p = 2e-9). Beyond 20 mm it is 0.0059 (630 pairs, p = 0.305). All 12 combinations of readings agree. The match of P005's rows to trials does not matter. All 18,900 assignments with at least two trials per pair and state meet the criterion (p beyond 20 mm 0.085 to 0.434), and so do all 90,090 without that limit.

Two cautions.

- The absence of change beyond 20 mm holds only for the pool. No participant shows it. P001 and P008 rise there (0.026, p = 0.002, and 0.044, p < 0.001) and P005 falls (-0.041, p < 0.001), and these cancel. In each of them the MI is higher within 20 mm than beyond.
- Part of the rise near the electrodes may be stimulation artifact that was not removed. During stimulation, power at 30, 40 and 50 Hz within 20 mm stands a median 5 to 10% above the neighbouring bins, relative to before, and less than 1% further away. After stimulation it is gone. Pairs with more of this excess have a higher 10 Hz MI (Spearman 0.24, p = 0.011). With the pairs showing excess left out the MI within 20 mm falls from 0.114 to 0.076 (39 pairs, p = 0.016), and beyond 20 mm it is 0.0064 (p = 0.294), so the criterion is still met. In P005 nothing is left near the electrodes without those pairs (0.008, 12 pairs, p = 0.85). The excess could also be a response locked to the pulses, which the spectra cannot tell apart from artifact.

The same caution applies to the other claims on 10 Hz during stimulation. Beyond 20 mm P001 is still raised in both states (0.024, p = 0.035, and 0.028, p = 0.019) and so is P008 with eyes closed (0.056, p < 0.001). P008 with eyes open is not significant there (0.032, p = 0.070). P005 falls more clearly beyond 20 mm (-0.050 and -0.031, both p = 0.003).'''
c.source=src
c=cell(has='**Result: reproduced.** Under the main readings the mean MI is 0.0342'); c.source+=' A smaller rise remains beyond 20 mm from the electrodes (0.024 and 0.028, p = 0.035 and 0.019), where little artifact is left (see figs5-local-enhancement).'
c=cell(has='**Result: reproduced.** Under the main readings the MI is 0.0831'); c.source+=' Part of the rise may be artifact left near the electrodes. Beyond 20 mm it is 0.056 (p < 0.001) for eyes-closed and 0.032 (p = 0.070) for eyes-open (see figs5-local-enhancement).'
c=cell(has='**Result: blocked, data missing.**'); c.source='''**Result: blocked, data missing.** The test compares the voltage at 800 Hz before and after the artifact is removed. The record holds only spectra computed after artifact removal and the notch filter, and the paper names no other place for the recordings.

One half can be looked at, and it decides nothing, as the paper's example electrode is not identified. After suppression the harmonics do not disappear near the electrodes. Within 20 mm, power at 40 and 50 Hz during stimulation stands above the neighbouring bins in 87% and 84% of pairs, against 37% and 54% before stimulation. Further away it does so in 43% and 45%, as before (39% and 51%). At 60 Hz the spectra before stimulation have a dip, from the notch filter, in place of the peak of Figure 3F. This bears on every result at 10 Hz during stimulation (see figs5-local-enhancement).'''
c=md('## Blocked without a test: artifact-suppression'); rep(c,'## Blocked without a test: artifact-suppression','## Blocked: artifact-suppression')
c=cell('test-unit'); after(c,'''With trials as the unit only 2 of the 10 claims are met by some combination, the rise at 10 Hz during stimulation in P001 and in P008. None of the claims on P005, and neither claim on P001 after stimulation, is. The outcomes above follow the paper's unit, and say that its numbers follow from the deposited data, not that the effects would hold with independent samples.''',None,False)
c=cell(start='## Summary')
rep(c,'| p005-stimulation-during | reproduced (assumption: band width) |','| p005-stimulation-during | reproduced by the letter of Rule R only (assumption: band width) |')
rep(c,'| figs5-local-enhancement | reproduced |','| figs5-local-enhancement | reproduced, pooled over participants only |')
rep(c,'a search from 7 Hz does.','a search from 7 Hz does.\n- The tests take every trial and electrode pair as independent, as the paper did. With trials as the unit most of them do not hold.')
rep(c,'- Near the stimulating electrodes a little power remains at the harmonics of 10 Hz during stimulation.','- Within 20 mm of the stimulated pair, power at 30 to 50 Hz stands above its neighbours during stimulation. The artifact may not be fully removed there, which would add to the local rise at 10 Hz.')
rep(c,'in an order that is not described and differs between participants, and P008 has 12 empty rows.','in an order that is not described and differs between participants, and P008 has 12 empty rows. For 13 of P005\'s 17 trials the match cannot be checked.')
nbformat.write(nb,P)
E
python3 $TMPDIR/w/text.py && python3 tools/entry.py check entries/alagapan-2016; time python3 tools/entry.py run entries/alagapan-2016 2>&1 | tail -5; date -u
python3 $TMPDIR/dump.py executed/alagapan-2016/reproduce_alagapan_2016.ipynb 36 44 | grep -v '^    ' | cut -c1-330 > $TMPDIR/w/net.txt; grep -n -E "simulations in|condition met|means alone|\(c\)|N 300|not over tau" $TMPDIR/w/net.txt
```

```
0 error(s)
Installed kernelspec registry-alagapan-2016 in executed/alagapan-2016/.venv/share/jupyter/kernels/registry-alagapan-2016
pass  reproduce_alagapan_2016.ipynb  (285 s)

real	4m50.991s
user	17m27.979s
sys	0m3.249s
Sun Dec 27 04:44:41 UTC 2026
14:jobs.append((("network-no-thalamus", "(b) 0.2 ms at dt 0.1 ms, N 300"), dcs.claim_seed("network-no-thalamus"), FULL, dict(n=300, dt=0.1)))    # slow, run once
19:print(f"{len(jobs)} simulations in {time.time() - clock:.0f} s")
29:>>> 45 simulations in 262 s
46:  (a) 1 ms steps, N 300            input 0.00 seed +0    peak  6.64 Hz, sd 0.003; endogenous x0.91 during, x0.85 after; 10 Hz x1.51 during, x1.16 after; p 0.727, 0.156, 0.809  shown: False
47:  (a) 1 ms steps, N 300            input 0.27 seed +0    peak  7.03 Hz, sd 0.079; endogenous x0.99 during, x1.00 after; 10 Hz x1.05 during, x0.80 after; p 0.961, 0.422, 0.473  shown: False
58:  (b) 0.2 ms at dt 0.1 ms, N 300   input 0.00 seed +0    peak  5.27 Hz, sd 0.002; endogenous x0.84 during, x0.95 after; 10 Hz x0.99 during, x1.29 after; p 0.945, 0.371, 0.629  shown: False
59:  (b) 0.2 ms at dt 0.1 ms, N 300   input 0.27 seed +0    peak  7.03 Hz, sd 0.077; endogenous x1.00 during, x1.00 after; 10 Hz x0.86 during, x0.73 after; p 0.422, 0.809, 0.473  shown: False
60:  (c) +S only, 1 ms, N 100         input 0.00 seed +0    peak  5.08 Hz, sd 0.005; endogenous x0.82 during, x0.82 after; 10 Hz x8.46 during, x0.94 after; p 0.926, 0.004, 0.875  shown: False
61:  (c) +S only, 1 ms, N 100         input 0.00 seed +1000 peak  4.49 Hz, sd 0.005; endogenous x1.22 during, x0.96 after; 10 Hz x7.80 during, x1.16 after; p 0.191, 0.004, 0.578  shown: False
62:  (c) +S only, 1 ms, N 100         input 0.00 seed +2000 peak 10.35 Hz, sd 0.005; endogenous x4.79 during, x0.95 after; 10 Hz x10.97 during, x1.42 after; p 0.008, 0.004, 0.770  shown: False
63:  (c) +S only, 1 ms, N 100         input 0.00 seed +3000 peak  7.81 Hz, sd 0.006; endogenous x1.09 during, x0.97 after; 10 Hz x7.91 during, 
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/net.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/w/edit.py').read().split('# --- peak shift')[0])
c=cell(start='### network-no-thalamus and'); c.source+='''

Three ways of applying the pulse are run. (a) and (b) are those of the claims file. In (c) the pulse S(t) is sampled at whole milliseconds, which sees the phase of +S at the start of a cycle and never the phase of -S. Runs that contradict the paper are marked so and decide nothing. They are longer pulses, and pulses added without dividing S(t) by the time constant, where the printed equation divides it.'''
c=cell(start='**Result: blocked, methods underspecified.** The criterion asks'); c.source='''**Result: blocked, methods underspecified.** The criterion asks that the full model first show the eyes-open enhancement under the same choices. It does so in 0 of 34 runs, which cover three ways of applying the pulse, both readings of the input, two network sizes and five seeds. With input 0.27 the power at the endogenous peak changes by a factor of 0.94 to 1.05 during stimulation, where the deposited simulation has 2.63. Keeping only the +S phase raises 10 Hz power 8 to 18 times but not the endogenous peak in a lasting way.

"Higher" is judged by a test, which is a choice made here. On the means alone 6 of 34 runs would pass, with gains at the endogenous peak of 1.00 to 1.16 during stimulation and 1.03 to 1.34 after it, where the deposited simulation has 2.63 and 3.78. Those are differences between noisy epochs, so the block does not rest on the test.

The runs without the loop are shown for information and decide nothing. They have no strong endogenous peak, and with pulses of 5 ms or longer per phase their 10 Hz power rises during stimulation and falls back, as the paper says.'''
c=cell(start='**Result: blocked, methods underspecified.** As for'); c.source='''**Result: blocked, methods underspecified.** As for network-no-thalamus, the full model as printed does not show the eyes-open enhancement, in 0 of 32 runs. On the means alone 9 would pass, with gains at the endogenous peak of 1.00 to 1.27 during stimulation.

What the rebuilt model does match is the eyes-open state before stimulation. With input 0.27 it oscillates at 7.03 Hz with a mean of -0.23 and a standard deviation of 0.074; the deposited series has 6.84 Hz, -0.22 and 0.074. With input 0.00, the eyes-closed value of Table 2, it does not resemble the deposited eyes-closed state. Its mean is -1.08 and its standard deviation 0.005, against -0.52 and 0.298.

Changes that contradict the paper do not settle it either. None of them raises the endogenous peak at input 0.27 during stimulation. At input 0.00 the condition is met with pulses of 25 or 50 ms per phase, and with +S alone not divided by the time constant, but there the model is silent before stimulation and the gains are of 10,000 times or more, unlike the deposited simulation. With 25 ms per phase the task-engaged state keeps oscillating near 10 Hz after stimulation, as in the deposit. So something in the authors' simulation differs from the text, and there is no defensible basis for choosing what.'''
nbformat.write(nb,P)
E
python3 $TMPDIR/w/net.py
python3 - <<'E'
p='entries/alagapan-2016/README.md'; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
r("| p005-stimulation-during | Reproduced (assumption: band width) |","| p005-stimulation-during | Reproduced by the letter of the rule only (assumption: band width) |")
r("| figs5-local-enhancement | Reproduced |","| figs5-local-enhancement | Reproduced, pooled over participants only |")
r("nearly the printed values (8.95 Hz, p = 0.0108, against 9 Hz and 0.010).","""nearly the printed values (8.95 Hz, p = 0.0114, against 9 Hz and 0.010).

The decrease of P005's 10 Hz power with eyes open during stimulation is significant only with a wider band
than the authors used, or without electrode 4, whose deposited spectra and indices do not match.

Within 20 mm of the stimulated electrodes some power remains at 30 to 50 Hz during stimulation, which may be
artifact. It may add to the rise at 10 Hz there. With the pairs that show it left out the rise is smaller
(0.076 against 0.114) and still significant.""")
r("the match of distance rows to trials, through the stimulating electrodes;","the match of distance rows to trials, through the stimulating electrodes, and every other match for the\ntrials of P005 they do not settle;")
open(p,'w').write(t)
E
grep -n -i -P "rather|\x{2014}" entries/alagapan-2016/README.md entries/alagapan-2016/dcs.py entries/alagapan-2016/*.ipynb; python3 -c "
import yaml;d=yaml.safe_load(open('attempts/alagapan-2016-01.yaml'));print([ (i+1,f['kind'],f.get('output'),f['statement'][:60]) for i,f in enumerate(d['findings'])])"; grep -n "yaml.dump\|safe_dump" -r tools | head -5
```

```
[(1, 'other', 'finding-mi-recomputed', 'For electrode 4 of P005 the deposited modulation indices can'), (2, 'metadata_insufficient', 'finding-distance-rows', 'The rows of ElectrodeDistance are described as trials, but t'), (3, 'data_missing', 'claim:artifact-suppression', 'The recorded ECoG is not in the record, only spectra compute'), (4, 'other', 'finding-sweep-differs', 'The parameter sweep of the summation model does not agree wi'), (5, 'metadata_insufficient', 'sanity', 'Several conventions of the file are not described. All-zero '), (6, 'other', 'sanity', 'Trial and electrode counts differ from Table 1. P005 has 17 '), (7, 'other', 'finding-harmonics-near', 'During stimulation, within 20 mm of the stimulated pair, pow'), (8, 'methods_unavailable', None, "The paper centres the endogenous band 'around the peak of th"), (9, 'methods_unavailable', None, 'The range searched for the peak frequency of P001, and wheth'), (10, 'methods_unavailable', None, 'The network model as printed does not respond to the stimula'), (11, 'methods_unavailable', None, 'The unit and n of the t tests are not stated. The deposited '), (12, 'methods_unavailable', None, 'The violet line of Figure 1F is a change in power without a '), (13, 'paper_inconsistency', None, 'The response function is printed as t.exp(-0.01t), with t in'), (14, 'paper_inconsistency', None, 'The eyes-open MI of P005 at 10 Hz after stimulation is print'), (15, 'paper_inconsistency', None, 'The Results and Methods name a two-sample t test for the dif'), (16, 'paper_inconsistency', None, 'S5 Fig and the Results report no change at 10 Hz beyond 20 m')]
grep: tools/__pycache__/paper_records.cpython-313.pyc: binary file matches
grep: tools/__pycache__/author_notes.cpython-313.pyc: binary file matches
grep: tools/__pycache__/paper_keys.cpython-313.pyc: binary file matches
tools/paper_keys.py:206:    body = yaml.safe_dump({"schema_version": 1, "keys": dict(sorted(keys.items()))},
tools/authors.py:96:                   + yam
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/fix.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/w/edit.py').read().split('# --- peak shift')[0])
c=cell(start='With trials as the unit only 2'); rep(c,'None of the claims on P005, and neither claim on P001 after stimulation, is.','None of the claims on P005, and neither of the MI claims on P001 after stimulation, is.')
nbformat.write(nb,P)
E
python3 $TMPDIR/w/fix.py
cat > $TMPDIR/w/rec.py <<'E'
import yaml
P='attempts/alagapan-2016-01.yaml'; d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}
def r(c,a,b,k='notes'):
    assert O[c][k].count(a)==1,(c,a); O[c][k]=O[c][k].replace(a,b)
def dev(c,start,new):
    L=O[c]['deviations']; i=[i for i,x in enumerate(L) if x.startswith(start)]; assert len(i)==1,(c,start); L[i[0]]=new
for c,n,g,m in (('network-no-thalamus','0 of 34 runs','0.94 to 1.05','On the means alone, without the test, 6 of 34 runs would pass, with gains at the endogenous peak of 1.00 to 1.16 during stimulation.'),
              ('network-no-cortico-cortical','0 of 32 runs','0.94 to 1.05','On the means alone, without the test, 9 of 32 runs would pass, with gains at the endogenous peak of 1.00 to 1.27 during stimulation.')):
    r(c,'0.99 to 1.05' if 'thal' in c else '0.98 to 1.05',g)
    r(c,"The condition is met in 0 of 22 runs (pulse readings (a) and (b), inputs 0.27 and 0.00, 100 and 300 units, five seeds).",
      f"The condition is met in {n} (pulse readings (a) and (b), and a pulse sampled at whole milliseconds that keeps only the +S phase, inputs 0.27 and 0.00, 100 and 300 units, five seeds). {m}")
    r(c,"which contradict the text, raise 10 Hz power but not the endogenous peak at input 0.27.",
      "or pulses not divided by the time constant, contradict the text. They raise 10 Hz power but not the endogenous peak at input 0.27. At input 0.00 some of them meet the condition (25 and 50 ms per phase, and +S alone not divided by the time constant), but there the model is silent before stimulation and gains 10,000 times or more.")
O['network-no-thalamus']['deviations'].append('A third way of applying the pulse, not in the claims file, was added after the first verification round. S(t) sampled every 1 ms sees only the +S phase.')
r('p001-peak-shift-during','with p = 0.0108, close to the printed 9 Hz and 0.010, so this is probably what the paper did.','with p = 0.0114 (0.0108 without the corrections of Matlab\'s test), close to the printed 9 Hz and 0.010, so this may be what the paper did. The median before stimulation is then 7.75 Hz, not 7.1.')
r('p001-peak-shift-during','The smallest p of the six is 0.183, with a fall.','The smallest p of the six is 0.183, with a fall. No spectrum lacks a peak in these ranges.')
r('p001-peak-shift-after','(p = 0.017), just','(p = 0.0165), just'); r('p001-peak-shift-after','(p = 0.008)','(p = 0.0082)'); r('p001-peak-shift-after','with p = 0.166','with p = 0.175')
r('p001-peak-shift-after','no unit meets the criterion.','no unit meets the criterion, so it holds in two of six readings and is fragile.'); r('p001-peak-shift-after','with p = 0.013 (paper','with p = 0.0138 (paper')
for c in ('p001-peak-shift-during','p001-peak-shift-after'):
    O[c]['deviations'].append("The rank-sum test uses the tie and continuity corrections of Matlab's ranksum, as the paper used the Matlab Statistics Toolbox (Methods, Statistics). Without them no result changes side of 0.05.")
r('p005-stimulation-during','Rule R is met by 2 of 18 combinations, those with the band O3(b), 10 +/- 2 Hz','Reproduced by the letter of Rule R only. It is met by 2 of 18 combinations, those with every trial and electrode pair and the band O3(b), 10 +/- 2 Hz')
r('p005-stimulation-during','(-0.0189, p = 0.079, eyes-closed -0.0326, p = 0.040)','(-0.0189, p = 0.079, or p = 0.060 with the edge bins, eyes-closed -0.0326, p = 0.040). The deposited MIs show that this is the band the paper used')
dev('p005-stimulation-during','Assumed the wider band','Assumed the wider band, 10 +/- 2 Hz, reading O3(b) of \'a symmetric 2 Hz band\' (Methods, Data Analysis). Its only basis is that Rule R accepts any listed reading. The deposited MIs use 9.1 to 10.9 Hz, with which the outcome holds only when electrode 4 is left out.')
art=' Within 20 mm of the electrodes part of the rise may be artifact that was not removed (see figs5-local-enhancement).'
O['p001-stimulation-during']['notes']+=art+' Beyond 20 mm the MI is 0.0243 (p = 0.035) eyes-closed and 0.0280 (p = 0.019) task-engaged.'
O['p008-stimulation-during']['notes']+=art+' Beyond 20 mm the MI is 0.0561 (p = 0.0004) eyes-closed and 0.0316 (p = 0.070) eyes-open.'
r('artifact-suppression','The paper\'s data statement','The half after suppression was looked at and decides nothing, as the paper\'s example electrode is not identified. Within 20 mm of the stimulated pair, power at 40 and 50 Hz during stimulation stands above the neighbouring bins in 87% and 84% of pairs (37% and 54% before). Further away it is 43% and 45%. At 60 Hz the spectra before stimulation have a dip, from the notch filter. The paper\'s data statement')
r('figs5-local-enhancement','The absence of change beyond 20 mm holds only for the pool.','The absence of change beyond 20 mm holds only for the pool, and no participant shows it.')
i=O['figs5-local-enhancement']['notes'].index('Residual power at 30 to 50')
O['figs5-local-enhancement']['notes']=O['figs5-local-enhancement']['notes'][:i]+('Every assignment of P005\'s distance rows to trials meets the criterion (18,900 with at least two trials per pair and state, p beyond 20 mm 0.085 to 0.434, and 90,090 without that limit). Some of the local rise may be artifact that was not removed. During stimulation power at 30 to 50 Hz within 20 mm stands a median 5 to 10% above its neighbours relative to before, and pairs with more of it have a higher 10 Hz MI (Spearman 0.24, p = 0.011). Without the pairs showing it the MI within 20 mm is 0.076 (39 pairs, p = 0.016) and beyond 0.0064 (548 pairs, p = 0.294), so the criterion is still met. In P005 none of the rise is left then (0.008, 12 pairs, p = 0.85).')
dev('figs5-local-enhancement','The record does not describe the order','The record does not describe the order of the distance rows. They were matched to trials by stimulated pair, checked on the stimulating electrodes, which identify 4 of P005\'s 17 trials. The rest of P005\'s match is assumed. The outcome is the same under every other assignment.')
F=d['findings']
def fr(n,a,b):
    assert F[n-1]['statement'].count(a)==1,(n,a); F[n-1]['statement']=F[n-1]['statement'].replace(a,b)
fr(2,'The order can be worked out from the stimulating electrodes, whose spectra are zero.','The order can be worked out from the stimulating electrodes, whose spectra are zero, except for 13 of the 17 trials of P005, whose stimulated pairs are outside the deposited electrodes.')
fr(7,'It is not so further away or after stimulation.','It stands above both neighbours\' mean in 73 to 87% of these pairs. It is not so further away or after stimulation. Leaving out the pairs that show it lowers the mean 10 Hz modulation index within 20 mm from 0.114 to 0.076.')
def v(c,out,reason,resp,agrees=True): return {'claim':c,'agrees':agrees,'outcome':out,'reason':reason,'response':resp}
N='No change.'; R='reproduced'
ref='No change of outcome. '
res=[
v('static-osc-strength-endogenous',R,"In percent, as Figure 1F's axis, the change at stimulation 2 runs from 2.14 to 11.62 (at oscillation 9.5) to 2.72. This holds for 99 of 100 strengths (cell 14). The raw-difference reading (iii) fails for all 100, so the claim holds only for relative change.",'No change. The outcome is already marked as resting on the percent change.'),
v('static-osc-strength-stimulation',R,'Deposited 10 Hz power never increases with oscillation strength in 100 of 100 columns. The rebuilt model agrees under all three normalisations (cell 16).',N),
v('static-stim-strength',R,'Part (1) holds for 100 of 100 strengths. Part (2) also holds for 100 of 100, with the maximum at 2.1 for oscillation 10 (cell 18).',N),
v('static-state-dependence',R,'All three parts are true for the deposited series and for both rebuilt response functions (cell 20).',N),
v('network-eyes-closed',R,'The largest peak stays at 5.08, 5.28 and 5.28 Hz. |MI| is smaller than for eyes-open in every band reading (cell 24).',N),
v('network-eyes-open',R,'All three increases hold in all four band readings (cell 26). The legend\'s slow decay is not seen: the SD is 0.313, then 0.375. The criterion does not judge this.','No change. The notes already say that the decay is not seen.'),
v('network-task-engaged',R,'The pre-stimulation peak is the lowest (7.0 against 246.6 and 747.0). The largest peak above 4 Hz is at 9.97 Hz during and 10.16 Hz after, both with more power than before (cell 28).',N),
v('network-no-thalamus','blocked','No lesioned simulation is deposited. The rebuilt full model meets the required precondition in 0 of 22 runs (cell 31).',ref+'Added the runs the report asked about, which are the pulse sampled every 1 ms (+S only, five seeds), S not divided by the time constant, and reading (b) with 300 units. The precondition is met in 0 of 34 runs. The count that would pass on means alone is printed (6). The mismatch at input 0.00 is now in the conclusion.'),
v('network-no-cortico-cortical','blocked','Same reason, 0 of 22 runs (cell 32).',ref+'The same runs were added, except reading (b) with 300 units, which is slow and was run once. The precondition is met in 0 of 32 runs, and in 9 on means alone.'),
v('artifact-suppression','blocked','No raw ECoG is deposited, so the before/after comparison is impossible. The after-suppression half is partly testable (B3).',ref+'The power at 20 to 60 Hz against its neighbours in the deposited spectra is now printed for this claim, and the conclusion links it to figs5-local-enhancement.'),
v('p001-stimulation-during',R,'The main reading gives +0.0342 (p = 0.0027) and +0.0414 (p = 0.0003). Rule R is met by 9 of 18 combinations (cell 37).',ref+'As the artifact may bear on this claim (B3), the MI beyond 20 mm was added. It is still raised in both states.'),
v('p001-endogenous-during',R,'Rule A, main readings: p = 0.288 and 0.456 (cell 39). Outside the main readings, 17 of 72 combinations show an effect.','No change. The notes already give the 17 of 72.'),
v('p001-no-state-difference-during',R,'Main readings give p = 0.218 (endogenous) and 0.650 (10 Hz) (cell 41).',N),
v('p001-peak-shift-during','not_reproduced','None of the 6 listed readings gives a significant upward task-engaged shift (p = 0.18 to 0.89, cell 44). See B2.',ref+"The conclusion now says that the failure depends on the range, and gives the 7.75 Hz before stimulation. The number of spectra kept per epoch is printed (all, for the listed ranges). The rank-sum test now has Matlab's corrections, with the uncorrected p beside it."),
v('p001-peak-shift-after',R,'With the 5.6-11 Hz range, unit (a) gives 8.10 Hz, p = 0.0165, and unit (c) gives 8.80 Hz, p = 0.0077 (cell 45). It fails in the other 4 of 6 readings, so it is fragile.',ref+"The conclusion now calls it fragile, holding in two of six readings. With Matlab's corrections unit (c) has p = 0.0082."),
v('p001-endogenous-after',R,'The main reading gives +0.0309 (p = 0.010) and -0.0371 (p = 0.002), difference p = 0.0001 (cell 47).','No change. A new cell counts, for each claim, the combinations met with trials as the unit (B10).'),
v('p001-stimulation-after',R,'The main reading gives -0.0017 (p = 0.867) and +0.0304 (p = 0.002), difference p = 0.022 (cell 49).','No change. The new cell on the unit of the tests covers this claim.'),
v('p005-endogenous-during',R,'Rule R is met by 9 of 54 combinations. The main reading fails on the state difference (p = 0.076) (cell 51).','No change. The conclusion already says that the main reading fails on the difference.'),
v('p005-endogenous-after',R,'Rule R is met by 29 of 54 combinations, including the main one (cell 53).',N),
v('p005-stimulation-during',R,'Reproduced, by the letter of Rule R only. It is met by 2 of 18 combinations, both O1(a) with O3(b). The main reading fails for eyes-open (p = 0.079) (cell 55). See B1.',ref+'The conclusion, the notes, the summary and the README now say that it holds by the letter of Rule R only, that the authors used the narrower band, that eyes-open fails there (p = 0.079, or 0.060 with the edge bins), and that the result turns on electrode 4. The deviation says that the assumed band has no other basis than the rule.'),
v('p005-stimulation-after',R,'The main reading gives -0.0488 (p = 0.001) and +0.0139 (p = 0.162) (cell 57).',N),
v('p008-endogenous-during',R,'The main reading gives +0.0497 and +0.0457, both p < 0.001, difference p = 0.807 (cell 59).',N),
v('p008-stimulation-during',R,'The main reading gives +0.0831 and +0.0611, difference p = 0.397 (cell 61).',ref+'As the artifact may bear on this claim (B3), the MI beyond 20 mm was added. Eyes-open is not significant there (p = 0.070), which the conclusion and the notes say.'),
v('p008-stimulation-after',R,'The main reading gives +0.0427 (p = 0.005) and -0.0142 (p = 0.282), difference p = 0.0045 (cell 63).',N),
v('p008-endogenous-after',R,'Rule A, main readings: p = 0.173 and 0.092 (cell 65). The two-sample test is significant (p = 0.035), but it is not judged.','No change. The notes already give the two-sample test.'),
v('figs5-local-enhancement',R,'Below 20 mm the MI is +0.114 (p = 2e-9). Above 20 mm it is +0.006 (p = 0.31). All 12 combinations meet the criterion (cell 67). See B3 to B5.',ref+'Added the test under every assignment of the P005 rows (all meet the criterion), the 10 Hz MI against the excess at 30 to 50 Hz per pair, the test without the pairs showing excess (still met, with a smaller MI), and the ratios of peak to neighbours at 10 to 60 Hz. The conclusion now says that no participant shows an absence of change beyond 20 mm.'),
]
assert [x['claim'] for x in res]==list(O) and all(O[x['claim']]['outcome']==x['outcome'] for x in res)
d['verifications']=[{'date':'2026-12-27','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':"Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's full text. The verifier checked the Zenodo file list for the blocked claims, tested helper functions on synthetic inputs and ran the network model with a changed pulse. It did not download the dataset or re-run the notebook. It found no misreading of the paper in the claims file that changes a test. Its report is transcripts/alagapan-2016/verifier-1-report.md, and B1 to B12 below are its numbered problems.",
 'results':res}]
# keep verifications before findings
o={k:x for k,x in d.items() if k!='verifications'}; out={}
for k,x in o.items():
    if k=='findings': out['verifications']=d['verifications']
    out[k]=x
open(P,'w').write(yaml.safe_dump(out,sort_keys=False,width=100,allow_unicode=True))
E
cp attempts/alagapan-2016-01.yaml $TMPDIR/w/rec_orig.yaml
(python3 tools/entry.py all entries/alagapan-2016 > $TMPDIR/w/all.log 2>&1) & 
sleep 5; python3 $TMPDIR/w/rec.py && python3 tools/entry.py check entries/alagapan-2016; grep -n -i -P "rather|\x{2014}" attempts/alagapan-2016-01.yaml entries/alagapan-2016/*.ipynb; git diff --stat
wait; tail -4 $TMPDIR/w/all.log; date -u
```

```
0 error(s)
 attempts/alagapan-2016-01.yaml                     | 319 +++++++++++++++++----
 entries/alagapan-2016/README.md                    |  16 +-
 entries/alagapan-2016/dcs.py                       |  35 ++-
 .../alagapan-2016/reproduce_alagapan_2016.ipynb    | 232 ++++++++++++---
 4 files changed, 503 insertions(+), 99 deletions(-)
Installed kernelspec registry-alagapan-2016 in executed/alagapan-2016/.venv/share/jupyter/kernels/registry-alagapan-2016
0 error(s)
pass  reproduce_alagapan_2016.ipynb  (281 s)
Sun Dec 27 04:50:57 UTC 2026
```

**Agent calls Bash**

```bash
git status --short; N=executed/alagapan-2016/reproduce_alagapan_2016.ipynb; python3 $TMPDIR/dump.py $N 37 120 > $TMPDIR/w/final.txt; grep -n -E "simulations in|condition met in|means alone and|assignments; |Limit |at no excess|pairs showing excess left|beyond 20 mm \+|beyond 20 mm -|Claims met|within 20 mm, Spearman|^ *[2-6]0 Hz: within|(7-20|5.6-11|4-20) +c? |Traceback" $TMPDIR/w/final.txt | cut -c1-330; python3 -c "
import yaml;d=yaml.safe_load(open('attempts/alagapan-2016-01.yaml'));o=yaml.safe_load(open('$TMPDIR/w/rec_orig.yaml'))
print([a['claim'] for a,b in zip(d['outcomes'],o['outcomes']) if a['outcome']!=b['outcome']],len(d['findings'])==len(o['findings']))
for c in ('p005-stimulation-during','figs5-local-enhancement','network-no-thalamus','p001-peak-shift-during','artifact-suppression'):
  print(next(x['notes'] for x in d['outcomes'] if x['claim']==c),'\n')"
```

```
M attempts/alagapan-2016-01.yaml
 M entries/alagapan-2016/README.md
 M entries/alagapan-2016/dcs.py
 M entries/alagapan-2016/reproduce_alagapan_2016.ipynb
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
?? scripts
25:print(f"{len(jobs)} simulations in {time.time() - clock:.0f} s")
45:    print("  condition met in", sum(full_ok(r) for _, r in q.iterrows()), "of", len(q), "runs")
47:    print("  with means alone and no test:", len(loose), "runs; their factors (endogenous during, 10 Hz during, endogenous after):", [tuple(round(float(v), 2) for v in w) for w in loose])
55:>>> 45 simulations in 260 s
96:  condition met in 0 of 34 runs
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/fix2.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/w/edit.py').read().split('# --- peak shift')[0])
c=cell(has='**Result: not reproduced under the ranges'); rep(c,'In none of the six readings does the task-engaged peak move up during stimulation.','In none of the six readings does the task-engaged peak move up significantly during stimulation. The largest rise of the median is 0.1 Hz (electrodes, 6.75 to 6.85 Hz, p = 0.729).')
nbformat.write(nb,P)
p='attempts/alagapan-2016-01.yaml'; import yaml
d=yaml.safe_load(open(p)); o=next(x for x in d['outcomes'] if x['claim']=='p001-peak-shift-during')
a='does the task-engaged peak rise during stimulation.'; assert o['notes'].count(a)==1
o['notes']=o['notes'].replace(a,'does the task-engaged peak rise significantly during stimulation.')
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True))
E
python3 $TMPDIR/w/fix2.py; python3 tools/entry.py all entries/alagapan-2016 2>&1 | tail -3
python3 tools/entry.py check entries/alagapan-2016; python3 tools/claims_check.py claims/alagapan-2016.yaml 2>&1 | tail -3; git diff --stat -- claims questions
python3 $TMPDIR/dump.py executed/alagapan-2016/reproduce_alagapan_2016.ipynb 0 120 | sed 's/([0-9]* s)//;/simulations in/d;s/^>>> //' | grep -v '^$' > $TMPDIR/w/f2.txt; grep -c Traceback $TMPDIR/w/f2.txt; grep -E "condition met in [0-9]|Limit 1|Claims met.*[0-9]" $TMPDIR/w/f2.txt; ls executed/alagapan-2016 -a; date -u
```

```
Installed kernelspec registry-alagapan-2016 in executed/alagapan-2016/.venv/share/jupyter/kernels/registry-alagapan-2016
0 error(s)
pass  reproduce_alagapan_2016.ipynb  (283 s)
0 error(s)
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.

0
  condition met in 0 of 34 runs
  condition met in 0 of 32 runs
Limit 1.043; pairs showing excess: within 20 mm 75 of 114, further 82 of 630
print("Claims met by some combination with trials as the unit:", sum(n["c"] > 0 for n in BY_UNIT.values()), "of", len(BY_UNIT))
Claims met by some combination with trials as the unit: 2 of 10
.
..
.clean-run.json
.venv
reproduce_alagapan_2016.ipynb
result.json
Sun Dec 27 04:56:24 UTC 2026
```

**Agent**

The round-1 revision is done, and **no outcome changed**: 22 claims reproduced, 1 not reproduced and 3 blocked. The verifier agreed with all 26. `python tools/entry.py all entries/alagapan-2016` passes with 0 errors, and I checked the conclusions against the new outputs. The round is recorded under `verifications`, and nothing was committed.

## What I corrected or added
- **P005, 10 Hz during stimulation (B1):** the text now says it is reproduced only by the letter of Rule R. The authors used the narrower band, where eyes-open fails (p = 0.079), and the result turns on electrode 4, whose spectra and indices do not match.
- **P001 peak shift during stimulation (B2, B11):**
  - The conclusion now says the failure depends on the search range.
  - The number of spectra kept is printed; none is dropped in the six listed readings.
  - The rank-sum test now uses Matlab's corrections, with the uncorrected p-values beside it.
  - The shift after stimulation is now described as fragile, holding in two of six readings.
- **Leftover artifact (B3):**
  - Leaving out pairs with excess power at 30 to 50 Hz lowers the 10 Hz modulation within 20 mm from 0.114 to 0.076. It is still significant (p = 0.016), so the S5 Fig criterion is still met.
  - In P005, none of the local rise is left without those pairs.
  - Beyond 20 mm, P008's eyes-open rise is not significant (p = 0.070).
  - The blocked artifact claim now shows its testable half, which decides nothing.
- **S5 Fig (B4, B5):** the text says no participant alone shows "no change" beyond 20 mm. Every possible match of P005's distance rows to trials meets the criterion, including all 18,900 that fit the design in Table 1.
- **Network model (B6 to B8):**
  - I added the pulse variants the verifier tried and a larger network.
  - The full model still fails the required first step, in 0 of 34 and 0 of 32 runs, so both claims stay blocked.
  - The number of runs that would pass on means alone is shown (6 and 9).
- **Unit of the tests (B10):** with trials as the unit, only 2 of the 10 claims judged by Rule R are met by any combination.
- **Findings 2 and 7:** I corrected the wording and left their order and severity unchanged.

## What I did not do
- **Slow network run:** the 300-unit run at the finer time step was done once, for the thalamus claim only.
- **P005 electrode 4:** the file cannot show whether its spectra or its indices are right. That stays a question for the paper's authors.
- **No change needed:** the sweep mismatch (B9) was already disclosed. The verifier found no misreading of the paper that changes a test (B12), so I added no question for a reader.

`git status` lists untracked files such as `.bashrc`, `.mcp.json` and `scripts`. They are sandbox placeholders and should not be staged.

## End of run

33 turns, 24 minutes, $3.15 at API prices, result: success.
