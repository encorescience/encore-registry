# glassburn-2026 · verifier-1 · run 51791499522

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | xargs ls -la; cat *.yml *.yaml *.json 2>/dev/null | head -400
```

```
-rw-r--r-- 1 runner runner  61553 Dec 25 13:26 ./glassburn-2026.yaml
-rw-r--r-- 1 runner runner 372369 Dec 25 13:30 ./paper/10.1113-jp291809.supp.pdf
-rw-r--r-- 1 runner runner 159042 Dec 25 13:30 ./paper/10.1113-jp291809.txt
-rw-r--r-- 1 runner runner 533170 Dec 25 13:26 ./reproduce_glassburn_2026.ipynb
-rw-r--r-- 1 runner runner  32333 Dec 25 13:26 ./sum_cells.py
# Claims for Glassburn, Havener, Stangler, Marron Fernandez de Velasco & Krook-Magnuson (2026),
# "Hippocampal long-range GABAergic neurons target hippocampal-projecting cells of the
# supramammillary area", The Journal of Physiology, doi:10.1113/jp291809, tested on DANDI:001510
# ("Whole-Cell Patch-Clamp and Fluorescence Imaging of SuM Neurons in Mouse Brain Slices").
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record (paper/10.1113-jp291809.txt, JATS XML of PMC13577689): main text,
# figure legends, Materials and methods, and the appendix (Tables A1 and A2, legends of Figures A1
# to A5). The only supplement is the peer review history, read in the same file; it adds no method.
# No PDF of the article was supplied, so the figures themselves were not seen: panels were read from
# their legends and the Results sentences that cite them.
#
# Code. The paper links none. It says that data and analysis are available on request and that the
# imaging files for the SypEGFP+ synapses and the slice electrophysiology are on DANDI 001510 (Data
[... 385 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
s=open('glassburn-2026.yaml').read().split('\n')
print('\n'.join(s[395:800]))
E
```

```
unit: puncta
  - quantity: puncta per ROI, NOS+ dHi, contralateral
    value: 32.6
    tolerance: 6.9
    unit: puncta
  criterion: Average puncta per ROI in the ipsilateral (1, 2, 6, 7), medial (3, 8) and contralateral
    (4, 5, 9, 10) ROIs of each mouse, then over mice (Figure 2 legend; Table A2). SST-Cre counts automated,
    NOS-Cre counts manual. Tolerances are the paper's SEM. Reproduced when the six means are within
    tolerance and the four Tukey-Kramer comparisons (readings in the header) have P < 0.05 with medial
    lower. Partially reproduced when medial is lowest for both cell types but a mean or a test fails.
- id: fig2h-dorsal-ipsi-contra-similar
  statement: Dorsal hippocampal cells, SST+ or NOS+, innervate the ipsilateral and contralateral SuM
    to a similar degree.
  source: Results, Dorsal and ventral hippocampal SST+ and NOS+ cells project to the SuM, paragraph
    4; Figure 2E, 2H; Table A2
  quote: dorsal hippocampal projections, regardless of the cell type, showed similar innervation of
    ipsi- and contralateral SuM
  statistics:
  - about: SST+ dHi, ipsilateral against contralateral
    test: Tukey-Kramer post hoc
[... 385 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
s=open('glassburn-2026.yaml').read().split('\n')
print('\n'.join(s[800:]))
E
```

**Agent calls Bash**

```bash
cat sum_cells.py
```

```
source: Results, Hippocampal inhibitory neurons preferentially target SuM neurons which project back
    to the hippocampus, paragraph 3; Figure 4I
  quote: Light-evoked responses were recorded from neurons in both the anterior and posterior SuM
  depends_on:
  - fig4h-bias-to-hippocampal-projecting
  criterion: 'Positions of responding cells in the schemes of Figure 4. The paper sets no border for
    patched cells. Readings: the level the dataset records for the cell or section; the nearer of 2.8
    mm (anterior) and 3.0 mm (posterior) from bregma, as in Terminal quantification. Reproduced when
    at least one responding cell lies in each.'
- id: figa5c-inward-outward-latency-similar
  statement: At -60 mV both inward and, less often, outward light-evoked currents occur, and their onset
    latencies do not differ.
  source: Results, Light-evoked inward and outward postsynaptic currents show similar properties, paragraph
    1; Figure A5A, A5C
  quote: the observed light-evoked outward currents showed short latencies, with comparable onset latencies
    to those observed for light-evoked inward currents
  statistics:
  - about: onset latency, inward against outward
    test: Mann-Whitney U test, two-tailed
    p: 0.224
[... 272 more lines not kept]
```

```
<persisted-output>
Output too large (31.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f574ded7-d757-42f1-a7e2-b79eb2d36b6f/tool-results/b3z77qs83.txt

Preview (first 2KB):
"""Loading and measures for DANDI:001510 (Glassburn et al. 2026): slice recordings and puncta counts of
the supramammillary area (SuM).

Everything is streamed from the DANDI archive at the version below; nothing is written to disk. The light
files are long (10 s per sweep) and only the 200 ms around the light pulses is used, so the HDF5 chunks that
hold those windows are fetched directly, several at a time.

Where the parameters come from
------------------------------
From the paper (doi:10.1113/jp291809):
- 500 ms current steps, "starting at -150 pA and increasing in steps of 25 or 5 pA" (Slice
  electrophysiology recordings, paragraph 4). Used to give a current to the sweeps of the 2022 and early
  2023 files, whose command current is not in the dataset.
- Light every 10 s, 5 ms pulses, cell clamped at -60 mV (same paragraph).
- A response is "repeatedly evoked on at least five separate sweeps" with "consistent onset latency"
  (Electrophysiology analysis, paragraph 1).
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('reproduce_glassburn_2026.ipynb'))
o=''
for i,c in enumerate(nb['cells']):
    o+=f"\n=== [{i}] {c['cell_type']}\n"+''.join(c['source'])
    for x in c.get('outputs',[]):
        if 'text' in x:o+='\n--- out\n'+''.join(x['text'])
        elif 'data' in x:o+='\n--- data '+str(list(x['data']))+'\n'+''.join(x['data'].get('text/plain',''))
        else:o+='\n--- '+str(x)[:1500]
import os
open(os.environ['TMPDIR']+'/nb.txt','w').write(o);print(len(o))
E
head -c 28000 $TMPDIR/nb.txt
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/nb.txt | head -c 29000
```

**Agent calls Bash**

```bash
tail -c +57001 $TMPDIR/nb.txt | head -c 29000
```

```
148637

=== [0] markdown
# Glassburn et al. (2026) on DANDI:001510

Paper: Glassburn, Havener, Stangler, Marron Fernandez de Velasco & Krook-Magnuson (2026), "Hippocampal long-range GABAergic
neurons target hippocampal-projecting cells of the supramammillary area", The Journal of Physiology,
[doi:10.1113/jp291809](https://doi.org/10.1113/jp291809).

Dataset: [DANDI:001510](https://dandiarchive.org/dandiset/001510/0.260915.2135), version 0.260915.2135: patch-clamp recordings
of supramammillary (SuM) cells and image stacks of SypEGFP+ terminals. The paper cites no version; this is the most recent published
version, and the only one.

Text: The claims file was written from the version of record (main text, legends, Materials and methods, appendix). The paper
links no code.

Method: Every file is streamed; nothing is saved. The loading, the measures and the source of each parameter are in
`sum_cells.py`. Where the claims file names several readings, each is run. Where they disagree the best supported one is adopted
and the outcome is marked as resting on an assumption. No random numbers are used, so there are no seeds.

[... 348 more lines not kept]
```

```
T  dHi  LG445       13.0        13.0
          LG499       31.8        31.8
          LG660       43.4        43.4
          LG673       15.9        15.9
     vHi  LG447       82.2        82.2
          LG548       78.1        78.1
          LG615       64.3        64.3
          LG662       91.5        91.5

per scheme:
           automated  NOS manual  recount, all planes  recount, 20 um slab
line site                                                                 
NOS  dHi         9.7        33.1                 33.1                 29.8
     vHi         5.9        26.0                 26.1                 23.4
SST  dHi        26.0        26.0                 31.9                 26.0
     vHi        79.0        79.0                 98.1                 79.0

=== [10] markdown
### Ventral SST+ cells give the densest innervation (`fig2d-ventral-sst-densest`)

[... 475 more lines not kept]
```

```
rst recording of a cell is the one from rest, and the one
from -60 mV is the recording whose baseline is nearest -60 mV, within 4 mV. The dataset also has no resting potentials; here
the resting potential is the median voltage before the step in the first sweep of the first recording.
=== [30] code
fr = sc.Firing(sweeps)
cells["burst"] = cells["Burst-Wave"].astype(bool)
have = [c for c in cells.index[cells.kept] if c in fr.rest]
print("cells with a readable current-clamp recording:", len(have), "of", int(cells.kept.sum()), "; without:", sorted(set(cells.index[cells.kept]) - set(have)))
print("cells with a recording within 4 mV of -60 mV:", sum(c in fr.held for c in have), "; where it is also the first recording:", sum(fr.held.get(c) == fr.rest[c] for c in have))
first = {c: fr.get(c, "rest").iloc[0] for c in have}
cells["rmp"] = pd.Series({c: r.vbase for c, r in first.items()})
cells["rmp_current"] = pd.Series({c: r.ibase for c, r in first.items()})
cells["fires_at_rest"] = pd.Series({c: float(fr.get(c, "rest").pre.map(len).sum() > 0) for c in have})
r = cells.loc[have]
print(f"resting potential: mean {r.rmp.mean():.1f} mV, range {r.rmp.min():.1f} to {r.rmp.max():.1f}; cells firing before the step: {int(r.fires_at_rest.sum())}")
print(f"holding current in that sweep (where recorded, n = {int(r.rmp_current.notna().sum())}): median {r.rmp_current.median():.1f} pA; beyond 15 pA in {int((r.rmp_current.abs() > 15).sum())} cells")
READ = [("rest", "any"), ("rest", "-100"), ("held", "any"), ("held", "-100")]
NAMES = {("rest", "any"): "from rest, any step", ("rest", "-100"): "from rest, -100 pA", ("held", "any"): "from -60 mV, any step", ("held", "-100"): "from -60 mV, -100 pA"}
for w, s in READ:
    cells[f"rebound {w} {s}"] = pd.Series({c: fr.rebound(c, w, s) for c in have})
[... 379 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +86001 $TMPDIR/nb.txt | head -c 29500
```

```
, {target} injected: labelled {a}/{n} ({100 * a / n:.1f}%), non-fluorescent {b}/{m} ({100 * b / m:.1f}%); labelled higher: {a / n > b / m}; Fisher P = {stats.fisher_exact([[a, n - a], [b, m - b]])[1]:.3f}")
--- out
R1 dorsal hippocampus, SuM->dHi injected: labelled 2/14 (14.3%), non-fluorescent 0/15 (0.0%); labelled higher: True; Fisher P = 0.224
R1 dorsal hippocampus, SuM->vHi injected: labelled 3/15 (20.0%), non-fluorescent 0/16 (0.0%); labelled higher: True; Fisher P = 0.101
R1 ventral hippocampus, SuM->dHi injected: labelled 6/22 (27.3%), non-fluorescent 6/42 (14.3%); labelled higher: True; Fisher P = 0.312
R1 ventral hippocampus, SuM->vHi injected: labelled 2/20 (10.0%), non-fluorescent 3/40 (7.5%); labelled higher: True; Fisher P = 1.000
R2 dorsal hippocampus, SuM->dHi injected: labelled 1/14 (7.1%), non-fluorescent 0/15 (0.0%); labelled higher: True; Fisher P = 0.483
R2 dorsal hippocampus, SuM->vHi injected: labelled 2/15 (13.3%), non-fluorescent 0/16 (0.0%); labelled higher: True; Fisher P = 0.226
R2 ventral hippocampus, SuM->dHi injected: labelled 4/22 (18.2%), non-fluorescent 5/42 (11.9%); labelled higher: True; Fisher P = 0.480
R2 ventral hippocampus, SuM->vHi injected: labelled 4/20 (20.0%), non-fluorescent 4/40 (10.0%); labelled higher: True; Fisher P = 0.422

=== [55] markdown
### Amplitudes in labelled and non-fluorescent cells (`fig4h-amplitude-similar`)

> When a postsynaptic response was present, the amplitude of IPSCs was not significantly different
=== [56] code
a, b = T[T.group.isin(LAB)], T[T.group == "nf"]
print("animals:", a.Animal.nunique(), "and", b.Animal.nunique(), "; without a measurable amplitude:", list(T.index[T.amp_inc.isna()]))
for col, name in (("amp_inc", "including failed release (paper 27.6 and 25.6)"), ("amp_exc", "excluding failed release, authors' sweeps (paper 32.1 and 29.9)"),
                  ("amp_noise", "excluding sweeps below 2 SD of the noise"), ("amp_all", "all sweeps at -60 mV before gabazine")):
[... 358 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +115501 $TMPDIR/nb.txt | head -c 29500
```

```
9.98 +- 1.30: True
first interval, B2 cells, from -60 mV: 82.12 +- 27.80 ms (SD 78.63, median 61.40, range 6.0 to 188.9, n = 8); within 9.98 +- 1.30: False
other cells, from rest: 99.5 ms (median 78.0, n = 209)
animals with a burst-wave cell: 17 of 49 {'LG282': 1, 'LG314': 1, 'LG360': 1, 'LG362': 1, 'LG385': 1, 'LG387': 1, 'LG389': 2, 'LG391': 1, 'LG395': 1, 'LG398': 1, 'LG399': 2, 'LG588': 1, 'LG593': 1, 'LG594': 1, 'LG626': 1, 'LG633': 1, 'LG637': 1}
LG282_2_5nf_CH1 trace from -67 to 30 mV
LG314_1_5nf_ch2 trace from -69 to 6 mV
LG360_2_5nf_ch1 trace from -71 to 14 mV
LG282_1_2nf_CH1 trace from -66 to 11 mV

--- data ['image/png', 'text/plain']
<Figure size 880x192 with 4 Axes>
=== [69] markdown
### Burst-wave firing by projection (`fig5d-burst-wave-ventral-projecting`)

> A notably larger percentage of SuM→vHi cells displayed a burst-wave firing pattern, but this remained well below a majority (SuM→vHi: 5/35 cells, 14.3% burst-wave firing)
=== [70] code
for call in ("burst", "B2", "B2 held"):
    for g, (v, tol) in {"SuM->dHi": (5.5, 0.55), "SuM->vHi": (14.3, 1.43)}.items():
        a, n = counted(g, call)
        print(f"{call} {g}: {a}/{n} = {100 * a / n:.1f}% (paper {v}); within tolerance: {abs(100 * a / n - v) <= tol}")
[... 364 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +145001 $TMPDIR/nb.txt
```

```
nes.value_counts().to_dict(), "; paper: 20 um in 0.1 um steps, that is about 200 planes")
print("SST ROIs whose recorded count equals the puncta of the stored mask: all planes", int((recount[recount.line == "SST"].auto_only == recount[recount.line == "SST"].automated).sum()), "of 80, mask with more puncta", int((recount[recount.line == "SST"].auto_only > recount[recount.line == "SST"].automated).sum()), "; NOS", int((recount[recount.line == "NOS"].auto_only == recount[recount.line == "NOS"].automated).sum()), "of 80")
--- out
Confocal z-stack channel 'DAPI' from LG445 SuM-1-2 60x SuM DAPI EGFP-4 - Denoised_crop - Processed.nd2. Z-axis encoded as time dimension; rate=1.0 Hz is a placeholder. 
shape (301, 1024, 1024) ; fields of the imaging plane: ['DAPI', 'description', 'device', 'excitation_lambda', 'imaging_rate', 'indicator', 'location']
planes per stack: {301: 158, 285: 1, 291: 1} ; paper: 20 um in 0.1 um steps, that is about 200 planes
SST ROIs whose recorded count equals the puncta of the stored mask: all planes 13 of 80, mask with more puncta 67 ; NOS 80 of 80

=== [93] code
t = auto.groupby(["mouse", "ap"]).threshold.first().unstack()
print(t[t.nunique(axis=1) > 1].to_string(), "\nmice with one threshold for both sections:", int((t.nunique(axis=1) == 1).sum()), "of", len(t))
--- out
ap     anterior  posterior
mouse                     
LG499       320        220 
mice with one threshold for both sections: 15 of 16

=== [94] code
q = index[~index.Filename.isin(set(series.file))]
print("rows of the index whose recording is not in the NWB files:")
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 sum_cells.py | tail -c +1900
```

```
d and the onset rule in the functions below.
"""
import http.client
import io
import json
import os
import re
import threading
import time
import urllib.error
import urllib.request
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from functools import partial
from urllib.parse import urlsplit

import h5py
import numpy as np
import pandas as pd
import remfile
[... 542 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 sum_cells.py
```

```
x, c):
    """Repeated-measures ANOVA for one within-mouse contrast matrix: F, dfs and P of each between-mouse term."""
    z, xv = y @ c, x.values
    b = np.linalg.lstsq(xv, z, rcond=None)[0]
    sse, k = ((z - xv @ b) ** 2).sum(), c.shape[1]
    df = (len(xv) - xv.shape[1]) * k
    inv = np.linalg.inv(xv.T @ xv)
    ss = {n: (b[j] ** 2).sum() / inv[j, j] for j, n in enumerate(x.columns)}
    out = pd.DataFrame({"SS": ss})
    out["F"] = out.SS / k / (sse / df)
    out["p"] = stats.f.sf(out.F, k, df)
    return out.assign(df1=k, df2=df, SSE=sse)


def tukey(y, x, row, k):
    """Tukey-Kramer P for a contrast of marginal means: row over the between-mouse terms, on y per mouse, among
    k means."""
    xv = x.values
    b = np.linalg.lstsq(xv, y, rcond=None)[0]
    df = len(y) - xv.shape[1]
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; for k in 'nterior' 'latenc' 'ebound' 'gabazine|Gabazine' 'maximum firing|Max' 'section [0-9]|sections (per|from)|slices' 'RMP|esting membrane' 'evoked firing|firing rate' 'DANDI' 'Table A2|1\.6'; do echo "##### $k"; grep -noE ".{0,260}($k).{0,300}" 10.1113-jp291809.txt | cut -c1-640 | head -22; done
```

**Agent calls Bash**

```bash
B=https://api.dandiarchive.org/api/dandisets/001510; curl -s $B/versions/ | head -c 1500; echo; curl -s $B/versions/0.260915.2135/ | python3 -c "
import json,sys
d=json.load(sys.stdin);print(json.dumps({k:d.get(k) for k in('name','description','assetsSummary','relatedResource','version')},indent=0)[:5000])"
curl -s "$B/versions/0.260915.2135/assets/?page_size=1000" > $TMPDIR/a.json; python3 -c "
import json,os,collections
r=json.load(open(os.environ['TMPDIR']+'/a.json'))['results'];print(len(r))
for a in r:
  if not a['path'].endswith('.nwb'):print(a['path'],a['size'],a['asset_id'])
n=[a['path'] for a in r if a['path'].endswith('.nwb')]
print([p for p in n if 'icephys' in p][:60]);print([p for p in n if 'ophys' in p and 'icephys' not in p][:4]); print(sorted({p.split('/')[0] for p in n}))
i=[a for a in r if 'sub-LG314' in a['path']][0]['asset_id'];print(i)"
```

```
<persisted-output>
Output too large (36.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f574ded7-d757-42f1-a7e2-b79eb2d36b6f/tool-results/bhyvutvuo.txt

Preview (first 2KB):
##### nterior
39:alero & de la Prida, 2018 ; Van Strien et al., 2009 ). To identify which regions and layers Hi→SuM neurons are located we injected a small volume (10 nL) of the retrograde tracer Fluorogold (FG) into the SuM and examined FG + cells across the septo‐temporal (anterior–posterior (AP)) axis of the hippocampus (Fig. 1 ). Hi→SuM neurons were not restricted to one area within the hippocampus. Instead we identified FG + neurons across CA1, CA2, CA3 and the DG hilus ( n = 5 mice) (Fig. 1 A , B ). Hi→SuM neurons were especially numerous in the stratum oriens (Fig. 1 A )
41:ouse, with two 50 µm‐thick sections from a 1‐in‐4 series of hippocampus collapsed per schematic. Injection sites are shown for each mouse (bottom), with the example mouse emphasized in dark blue. ( B , C ) FG + cells were quantified by subregion ( B ) and by anterior–posterior (AP) location ( C ). D , percentage of FG + cells immunopositive for SST, M2R, VIP, and PV by hippocampal region. E , FG + cells were often SST immunopositive (e.g. double‐labelled cell in top row, filled arrow) but typically M2R, VIP, and PV immunonegative (open arrows). Scale bar: 20 µm
45:ouse, with two 50 µm‐thick sections from a 1‐in‐4 series of hippocampus collapsed per schematic. Injection sites are shown for each mouse (bottom), with the example mouse emphasized in dark blue. ( B , C ) FG + cells were quantified by subregion ( B ) and by anterior–posterior (AP) location ( C ). D , percentage of FG + cells immunopositive for SST, M2R, VIP, and PV by hippocampal region. E , FG + cells were often SST immunopositive (e.g. double‐labelled cell in top row, filled arrow) but typically M2R, VIP, and PV immunonegative (open arrows). Scale bar: 20 µm
...
</persisted-output>
```

```
{"count":2,"next":null,"previous":null,"results":[{"version":"draft","name":"Whole-Cell Patch-Clamp and Fluorescence Imaging of SuM Neurons in Mouse Brain Slices","asset_count":215,"active_uploads":0,"size":24162195794,"status":"Published","created":"2025-06-17T14:51:56.592514Z","modified":"2026-09-15T21:35:39.945537Z","dandiset":{"identifier":"001510","created":"2025-06-17T14:51:56.523185Z","modified":"2026-07-31T18:48:10.013419Z","contact_person":"Krook-Magnuson, Esther","embargo_status":"OPEN","star_count":0,"is_starred":false},"release_notes":""},{"version":"0.260915.2135","name":"Whole-Cell Patch-Clamp and Fluorescence Imaging of SuM Neurons in Mouse Brain Slices","asset_count":215,"active_uploads":0,"size":24162195794,"status":"Valid","created":"2026-09-15T21:35:33.683564Z","modified":"2026-09-15T21:35:41.319513Z","dandiset":{"identifier":"001510","created":"2025-06-17T14:51:56.523185Z","modified":"2026-07-31T18:48:10.013419Z","contact_person":"Krook-Magnuson, Esther","embargo_status":"OPEN","star_count":0,"is_starred":false},"release_notes":""}]}
{
"name": "Whole-Cell Patch-Clamp and Fluorescence Imaging of SuM Neurons in Mouse Brain Slices",
"description": "This dandiset contains whole-cell patch-clamp recordings and confocal fluorescence images from the supramammillary nucleus (SuM) in acute mouse brain slices. Whole-cell recordings were made from fluorescently identified SuM neurons (including SuM cells projecting to the hippocampus) and comprise both current-clamp firing-property measurements and voltage-clamp light-evoked synaptic responses under optogenetic stimulation. Confocal z-stacks (Nikon A1Rsi, 60\u00d7 oil objective, DAPI and EGFP) were acquired to quantify hippocampal SypEGFP+ synaptic terminals (puncta) across ipsilateral, medial, and contralateral SuM. Electrophysiology and imaging are provided as NWB files (one per recording session / image); the complete source spreadsheets are included verbatim under sourcedata/. Data span 65 mice (male an
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sL https://api.dandiarchive.org/api/assets/fa4c8560-0827-4b0b-9b9a-76931800c5ca/download/ | head -c 9000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open('paper/10.1113-jp291809.txt').read()
i=t.find('Light-evoked responses were recorded from neurons in both'); print(t[i-300:i+500]);print('=======')
for k in ['Slice electrophysiology recordings','Electrophysiology analysis','Slice preparation','Terminal quantification']:
  for m in list(re.finditer(k,t))[-1:]:
    print('#####',k,t[m.start():m.start()+5000]);print()
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open('paper/10.1113-jp291809.txt').read()
for k,n in [('FIGURE A4',4500),('FIGURE A2',4500),('FIGURE A5',2500),('Figure A4',0),('Table A2',0),('TABLE A2',3500),('TABLE A1',2500),('rebound',0),('4 I',0)]:
  ms=list(re.finditer(k,t,re.I));print('####',k,[m.start() for m in ms])
i=t.find('without the maximum');print(i)
for m in re.finditer(r'outlier',t):print('>>',t[max(0,m.start()-1800):m.start()+500])
for m in re.finditer(r'rebound',t):print('--',t[max(0,m.start()-250):m.start()+250].replace('\n',' '))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/t.py <<'E'
import sys;sys.path.insert(0,'
import numpy as np,pandas as pd,sum_cells as sc
from scipy import stats
rng=np.random.default_rng(0)
# RM ANOVA orth contrasts vs classical SS on balanced null; false positive rates and tukey
m=pd.DataFrame(dict(line=['SST','NOS']*8,site=['dHi','dHi','vHi','vHi']*4,sex=['F']*8+['M']*8,virus=(['mDlx']*4+['phSyn1']*4)*2))
x=sc.between(m)
for matlab in (0,1):
  C=sc.contrasts(10,bool(matlab)); print({k:np.round(np.abs(c.T@np.ones(10)).max(),3) for k,c in C.items()})
fp=np.mean([sc.rm_anova(rng.normal(size=(16,10)),x,sc.contrasts(10)['mediolateral']).loc['intercept','p']<.05 for _ in range(1500)]);print('FP ml',fp)
# with offset mean (no region effect) effect coded inflates?
fp=np.mean([sc.rm_anova(3+rng.normal(size=(16,10)),x,sc.contrasts(10,True)['mediolateral']).loc['intercept','p']<.05 for _ in range(800)]);print('FP ml effect coded with nonzero mean, no regional effect',fp)
g=[rng.normal(size=4) for _ in range(4)]
y=np.empty(16);
for i,(l,s) in enumerate([('SST','dHi'),('NOS','dHi'),('SST','vHi'),('NOS','vHi')]): y[((m.line==l)&(m.site==s)).values]=g[i]
r=pd.Series(sc.scheme_row('SST','dHi'))-pd.Series(sc.scheme_row('NOS','dHi'))
print('tukey',sc.tukey(y,sc.between(m,False),r,4),stats.tukey_hsd(*g).pvalue[0,1])
# spikes
rate=20000;t=np.arange(20000)/rate;v=np.full(20000,-.06);on=.2655
for s in (.1,.3,.31,.5,.9):v+= .08*np.exp(-((t-s)/.0004)**2)
v=np.tile(v,3); i=np.zeros(60000)
for k,a in enumerate((-50,0,50)): i[k*20000+int(on*rate):k*20000+int((on+.5)*rate)]=a*1e-12
for r in sc.current_clamp(v,i,rate,2023): print(r['step_pA'],r['pre'],r['st'],r['post'])
for n in ["Including failed release data from sweeps 1..10; excluding failed release is 1..3, 5..11; gabazine on at sweep 35 and then washed out","First 10 sweeps for amplitude measures","amplitude data is from first 10 sweeps for including failed release and excluding failed release is 1..3, 5..11; gabazine on at sweep 35 and then washed out after elimination of response"]: print(sc.parse_note(n))
# onset bias with SNR: true onset 4.5 ms, 10 sweeps avg
class L:
  type={'c':'outward'}
  def __init__(s,y):s.y=y;s.x={('c','f'):dict(ttl_ms=np.array([0,6,27,33.]),hold=np.full(10,-60.))}
  def source(s,c):p=[('f',k) for k in range(1,11)];return 'n',p,p
  def sweeps(s,c,p):return s.y-np.median(s.y[:,600:1000],axis=1)[:,None]
tt=(np.arange(4000)-1000)/20
def tr(on,rise,dec,a):
  z=np.where(tt>on,(1-np.exp(-(tt-on)/rise))*np.exp(-(tt-on)/dec),0);return a*z/z.max()
from scipy.ndimage import gaussian_filter1d
for rise,dec in((1,10),(3,20)):
 for a in (5,8,30,100):
  res=[]
  for _ in range(150):
    n=gaussian_filter1d(rng.normal(size=(10,4000)),4,axis=1);n*=3/n.std()
    o=sc.response(L(tr(4.5,rise,dec,a)+n),'c');res.append((o['on_5'],o['on_10'],o['on_20'],o['on_2sd'],o['on_line'],o['amp_exc']))
  print('rise',rise,'amp',a,'onset 5/10/20%/2sd/line, amp:',np.round(np.mean(res,0),2),'sd10',np.std(res,0)[1].round(2))
E
time python3 $TMPDIR/t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 2, in <module>
    import numpy as np,pandas as pd,sum_cells as sc
ModuleNotFoundError: No module named 'numpy'

real	0m0.022s
user	0m0.019s
sys	0m0.002s
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v && v/bin/pip -q install numpy scipy pandas h5py remfile 2>&1 | tail -3; sed -i 's/range(1500)/range(400)/;s/range(800)/range(400)/;s/range(150)/range(80)/' t.py; time timeout 100 v/bin/python t.py
```

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.1113-jp291809.txt').read()
i=t.find('Post hoc');
import re
for m in re.finditer(r'5\.9|248\.8',t):print(m.start(),repr(t[max(0,m.start()-250):m.start()+200]))
for m in re.finditer(r'[Aa]nterior and posterior SuM|I , .{0,30}(location|position)|sections? (1|2)\b',t):print('>>',t[max(0,m.start()-300):m.start()+400].replace('\n',' '))
print(t[47070-400:47070+500]);print(t[100505-300:100505+500])
E
```

**Agent calls Bash**

```bash
for s in LG314 LG639; do python3 - $s <<'E'
import json,os,sys,urllib.request
r=json.load(open(os.environ['TMPDIR']+'/a.json'))['results']
a=[a for a in r if 'sub-'+sys.argv[1] in a['path']][0]
d=json.load(urllib.request.urlopen('https://api.dandiarchive.org/api/assets/%s/'%a['asset_id']))
print(json.dumps({k:d.get(k) for k in('path','wasAttributedTo','wasGeneratedBy','keywords')})[:3000])
E
done
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
{'mean': np.float64(3.162), 'anterior-posterior': np.float64(0.0), 'mediolateral': np.float64(0.0)}
{'mean': np.float64(3.162), 'anterior-posterior': np.float64(0.0), 'mediolateral': np.float64(1.0)}
FP ml 0.0525
FP ml effect coded with nonzero mean, no regional effect 1.0
tukey 0.9570579742621708 0.9570579742621709
-50.0 [-0.1655] [0.0345 0.0445 0.2345] [0.1345]
0.0 [-0.1655] [0.0345 0.0445 0.2345] [0.1345]
50.0 [-0.1655] [0.0345 0.0445 0.2345] [0.1345]
([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 2, 3, 5, 6, 7, 8, 9, 10, 11], 35)
([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], None)
([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 2, 3, 5, 6, 7, 8, 9, 10, 11], 35)
rise 1 amp 5 onset 5/10/20%/2sd/line, amp: [4.2  4.44 4.67 4.82 3.93 6.16] sd10 0.46
rise 1 amp 8 onset 5/10/20%/2sd/line, amp: [4.32 4.47 4.69 4.66 4.13 8.87] sd10 0.34
rise 1 amp 30 onset 5/10/20%/2sd/line, amp: [ 4.44  4.55  4.68  4.45  4.38 30.54] sd10 0.05
rise 1 amp 100 onset 5/10/20%/2sd/line, amp: [  4.45   4.55   4.68   4.35   4.4  100.02] sd10 0.02
rise 3 amp 5 onset 5/10/20%/2sd/line, amp: [4.38 4.64 5.2  5.41 3.45 6.41] sd10 0.66
rise 3 amp 8 onset 5/10/20%/2sd/line, amp: [4.54 4.78 5.06 5.   3.5  9.25] sd10 0.32
rise 3 amp 30 onset 5/10/20%/2sd/line, amp: [ 4.55  4.72  4.95  4.56  4.14 30.87] sd10 0.08
[... 6 more lines not kept]
```

Result: not kept, because it reads the paper's text.

```
{"path": "sub-LG314/sub-LG314_ses-20230302_icephys.nwb", "wasAttributedTo": [{"age": {"value": "P188D", "unitText": "ISO-8601 duration", "schemaKey": "PropertyValue", "valueReference": {"value": "dandi:BirthReference", "schemaKey": "PropertyValue"}}, "sex": {"name": "Female", "schemaKey": "SexType", "identifier": "http://purl.obolibrary.org/obo/PATO_0000383"}, "strain": {"name": "C57BL/6J", "schemaKey": "StrainType"}, "species": {"name": "Mus musculus - House mouse", "schemaKey": "SpeciesType", "identifier": "http://purl.obolibrary.org/obo/NCBITaxon_10090"}, "schemaKey": "Participant", "identifier": "LG314"}], "wasGeneratedBy": [{"name": "20230302", "endDate": "2023-03-02T00:12:40.030400Z", "schemaKey": "Session", "startDate": "2023-03-02T00:00:00Z", "identifier": "20230302", "description": "Acute slice patch-clamp session for LG314. SuM fluorescence scheme: SuM-> dorsal Hp; HpChR2 scheme: ventral. 11 ABF file(s) across 3 cell(s)."}, {"id": "urn:uuid:055a4003-25f4-43e3-806e-cf7cce271ce8", "name": "Metadata generation", "endDate": "2026-09-03T13:09:51.417105-05:00", "schemaKey": "Activity", "startDate": "2026-09-03T13:05:19.069166-05:00", "description": "Metadata generated by DANDI cli", "wasAssociatedWith": [{"url": "https://github.com/dandi/dandi-cli", "name": "DANDI Command Line Interface", "version": "0.76.7", "schemaKey": "Software", "identifier": "RRID:SCR_019009"}]}], "keywords": ["supramammillary nucleus", "SuM", "patch-clamp", "slice electrophysiology", "optogenetics", "mouse"]}
{"path": "sub-LG639/sub-LG639_ses-20250919_icephys.nwb", "wasAttributedTo": [{"age": {"value": "P123D", "unitText": "ISO-8601 duration", "schemaKey": "PropertyValue", "valueReference": {"value": "dandi:BirthReference", "schemaKey": "PropertyValue"}}, "sex": {"name": "Male", "schemaKey": "SexType", "identifier": "http://purl.obolibrary.org/obo/PATO_0000384"}, "strain": {"name": "C57BL/6J", "schemaKey": "StrainType"}, "species": {"name": "Mus musculus - House mouse", "schemaKey": "Spec
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q.py <<'E'
import re,yaml,unicodedata
import numpy as np
from scipy import stats
n=lambda s:re.sub(r'[\s\-]','',unicodedata.normalize('NFKC',s).replace('‐','').replace('–','').replace('−','').replace('‑','')).lower()
t=n(open('paper/10.1113-jp291809.txt').read())
c=yaml.safe_load(open('glassburn-2026.yaml'))['claims']
print(len(c))
for x in c:
  if 'quote' not in x: print('noquote',x['id']);continue
  for p in x['quote'].split('...'):
    if n(p) not in t:print('MISSING',x['id'],p[:200])
src=open('sum_cells.py').read()
nf=[12.20,5.58,3.06,6.43,28.05,12.43,20.19,40.88]
lab=[3.55,13.03,3.10,2.64,4.16,7.93,225.7,33.97,29.83,9.11,1.69,6.75,8.21]
print('fig4h inc',stats.mannwhitneyu(lab,nf).pvalue,'implied missing',9*25.6-sum(nf),stats.mannwhitneyu(lab,nf+[101]).pvalue,'lowest rank',stats.mannwhitneyu(lab,nf+[1]).pvalue)
inw=[0.7,2.7,2.7,2.8,3.4,3.4,3.8,3.9,4.0,4.1,4.3,4.6,4.6,4.6,5.0,5.2,5.2,5.2,5.6,6.6,7.1,8.6];out=[1.6,4.6,5.7,5.9,6.9,7.2,8.3,10.4,10.8]
print('lat',stats.mannwhitneyu(inw,out).pvalue,'outward -0.5',stats.mannwhitneyu(inw,np.array(out)-.5).pvalue,'-1',stats.mannwhitneyu(inw,np.array(out)-1).pvalue,'plus missing inward 4.3',stats.mannwhitneyu(inw+[4.3],out).pvalue)
E
$TMPDIR/v/bin/pip -q install pyyaml 2>&1 | grep -v notice; $TMPDIR/v/bin/python $TMPDIR/q.py
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,base64,os
nb=json.load(open('reproduce_glassburn_2026.ipynb'))
for i in (60,62):
  for x in nb['cells'][i]['outputs']:
    if 'image/png' in x.get('data',{}):
      open(f"{os.environ['TMPDIR']}/f{i}.png",'wb').write(base64.b64decode(x['data']['image/png']))
print(os.environ['TMPDIR'])
E
```

Result: not kept, because it reads the paper's text.

```
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f60.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f62.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
from scipy import stats
i=[7.10,0.70,5.25,4.65,3.75,5.20,8.65,6.55,3.35,2.70,3.95,3.90,4.60,2.85,5.15,4.30,4.65,2.70,4.95,3.40,4.10,5.55]
o=[7.25,5.90,4.60,6.90,10.35,10.80,1.55,5.70,8.30]
f=lambda a,b:round(stats.mannwhitneyu(a,b).pvalue,4)
print(len(i),f(i,o));o2=[x for x in o if x!=10.8];print('no mixed outward',f(i,o2));i2=list(i);i2.remove(2.70);print('no mixed either',f(i2,o2)); print('mixed cell moved to 4.0 outward',f(i,o2+[4.0]))
E
```

```
22 0.0131
no mixed outward 0.0309
no mixed either 0.0358
mixed cell moved to 4.0 outward 0.0554
```

**Agent**

## A. Outcomes

The claims file holds 46 claims. I judge 31 reproduced, 2 partially reproduced, 1 not reproduced and 12 blocked. Cell numbers are notebook cell indices, counted from 0.

| Claim | Outcome | Reason |
|---|---|---|
| fig1b-fg-cells-all-subregions | blocked (data_missing) | The archive has no Fluorogold images or counts. |
| fig1a-fg-cells-stratum-oriens | blocked (data_missing) | Same as above. |
| fig1c-fg-cells-increase-posterior | blocked (data_missing) | Same as above. |
| fig1d-sst-positive-fraction | blocked (data_missing) | No immunohistochemistry was deposited. |
| fig1d-m2r-pv-vip-rare | blocked (data_missing) | Same as above. |
| fig1f-inhibitory-fibres-lateral | blocked (data_missing) | No mDlx-GFP images were deposited. |
| fig2d-sst-more-than-nos | reproduced | F(1,10) = 76.58, P = 5e-6, the paper's exact value. SST is higher under every count and design (cells 7, 9). |
| fig2d-ventral-sst-densest | reproduced | All four means are in tolerance. Site F = 23.13, interaction F = 30.89, and SST vHi exceeds each other scheme at P ≤ 0.00012 in both post hoc models (cell 11). |
| fig2-no-sex-effect | reproduced | F = 0.24, P = 0.637. The lowest P under any reading is 0.126 (cell 13). |
| fig2g-anterior-posterior-similar | reproduced | Main effect P = 0.607. Post hoc P is 0.680 (SST) and 0.571 (NOS), equal to the paper (cell 15). |
| fig2hi-mediolateral-effect | reproduced | F(2,20) runs from 59.75 to 96.95, with P < 1e-8 throughout (cell 17). See B4. |
| fig2h-dorsal-medial-sparse | reproduced, resting on the post hoc model | The six means are in tolerance. The line-and-site model gives the paper's four P values (0.0149, 0.0438, 0.0054, 0.0164). Other models fail for some pairs, see B2. |
| fig2h-dorsal-ipsi-contra-similar | reproduced | P is at least 0.42 in all models (cell 22). |
| fig2i-ventral-sst-ipsilateral | reproduced | The three means are in tolerance and both tests give P < 0.001 (cell 24). |
| tablea2-ventral-nos-no-region-preference | reproduced | P is 0.151, 0.199 and 0.968. The lowest under any model is 0.090 (cell 26). |
| figa1e-sst-nos-overlap | blocked (data_missing) | No histology was deposited. |
| figa2c-tac1-negative-rebound | partially_reproduced (weak) | Tac1- is higher in three of the four main readings, but no test reaches P < 0.05 (best 0.059) and no reading has both shares in tolerance. From rest at -100 pA the direction reverses, 72.7% against 60.0% (cell 42). |
| figa2e-tac1-rmp-similar | reproduced | P = 1.000 with cells firing at rest excluded, 0.220 for all cells (cell 44). |
| figa2h-tac1-evoked-rate-similar | reproduced | P is at least 0.367 over shared steps at every baseline tolerance (cell 46). |
| fig3j-connectivity-neurochemical | reproduced | The authors' calls (R1) give 4/22, 3/16 and 3/13. With trace calls (R2), PV+ is 2/13, out of tolerance (cell 32). |
| fig3j-tac1-no-preference | reproduced | Fisher P = 1.0 under R1 and R2. |
| fig3gh-tac1-amplitude-similar | reproduced (cannot fail) | P = 0.857 and 1.000. The lowest reachable P is 0.057, which the notebook prints (cell 36). |
| fig3i-paired-pulse-depression | partially_reproduced | The main measure is below 0 in 9 of 10 cells, with LG593_1_6f at +0.004. Only the fixed-latency measure gives 10 of 10 (cell 38). |
| fig3e-pv-fast-spiking | reproduced, resting on the reading | Spike count from rest gives 189 ± 25 Hz (n = 12), in tolerance. From -60 mV it is 119 Hz, and inverse intervals give 294 and 241 Hz, all out of tolerance (cell 40). |
| figa3-separate-dorsal-ventral-populations | blocked (data_missing) | No tracing images were deposited. |
| figa3-dg-and-ca2-fibres | blocked (data_missing) | Same as above. |
| fig4g-dorsal-ventral-cross-talk | reproduced | R1 gives 2/14, 3/15, 6/22 and 2/20. Under R2 all schemes respond but all four shares are out of tolerance (cell 48). |
| fig4g-rates-do-not-differ-by-target | reproduced | Fisher P = 1.000 and 0.243. |
| fig4h-bias-to-hippocampal-projecting | reproduced, resting on R1 | 13/71 against 9/113, chi-square 4.43, P = 0.0353. R2 gives 11/71 against 9/113, P = 0.110 (cell 52). |
| fig4g-bias-in-every-scheme | reproduced | The labelled share is higher in all four schemes under R1 and R2 (cell 54). |
| fig4h-amplitude-similar | reproduced | P = 0.500 and 0.595, with 8 of 9 non-fluorescent cells (cell 56). See B8. |
| fig4ef-paired-pulse-depressing | reproduced | 10 of 11 cells are below 0, median -0.30 (cell 58). |
| fig4i-responses-anterior-and-posterior | blocked (metadata_insufficient or data_missing) | No position is recorded for any cell or slice. See B9. |
| figa5c-inward-outward-latency-similar | not_reproduced | Both signs occur (23 and 9), but onsets differ: 4.5 against 6.8 ms, P = 0.013. P is below 0.05 in 22 of 24 onset definitions (cell 60). See B3. |
| figa5e-gabazine-blocks-all | reproduced | 14 of 14 measurable responses are eliminated, 9 inward and 5 outward. See B5. |
| figa5b-rmp-inward-outward-similar | reproduced | P = 0.983, and at least 0.681 in the variants (cell 64). |
| figa5d-latency-amplitude-uncorrelated | reproduced | First reading r = +0.17, P = 0.372, n = 31. The lowest P in the variants is 0.055 (cell 66). |
| fig5-burst-wave-subset | reproduced, close to the limits | Authors' calls (B1) give 19/235 = 8.09% (limit 8.36). The first interval from rest is 11.18 ms (limit 11.28) (cell 68). |
| fig5-burst-wave-no-marker | blocked (data_missing) for the NOS+ part | Three of four groups and the only test can be checked, and they agree with the paper. See B6. |
| fig5d-burst-wave-ventral-projecting | reproduced | 2/36 and 5/35 (cell 70). |
| fig5-septal-projecting-no-burst-wave | blocked (data_missing) | There are no medial-septum-labelled cells (cell 84). |
| fig5e-burst-wave-preferred | reproduced | 5/17 against 17/167, chi-square 5.42, P = 0.0199. All six readings give uncorrected P < 0.05 (cell 72). |
| fig5f-rebound-not-predictive | reproduced | P is at least 0.054 in all eight readings (cell 74). |
| figa2d-rebound-not-predictive-tac1 | reproduced | Fisher P is at least 0.620 (cell 76). |
| figa4k-projection-rmp-similar | reproduced | All cells P = 0.162. Excluding cells firing at rest, P = 0.054 (cell 78). |
| figa4n-projection-evoked-rate-similar | reproduced, fragile | Over shared steps P = 0.239 for all cells and 0.067 without the highest cell. Wider step ranges cross 0.05, see B1. |

## B. Problems

1. **[affects a conclusion] figa4n, cell 80.**
   - Without the highest SuM→dHi cell, P is 0.034 (-100 to 100 pA), 0.025 (25 to 75) and 0.019 (25 to 100) at the 4 mV baseline tolerance. At 6 mV it is 0.038 and 0.034 for the last two ranges.
   - The result holds only if "positive steps only" means steps shared by every cell (here 25 and 50 pA). The claims file does not say this, and the paper gives no range.
   - The 4 mV tolerance and the rule dropping cells without 25 and 50 pA steps are the author's. The notebook uses 26 and 23 cells against the paper's 16 and 20.

2. **[affects a conclusion] fig2h-dorsal-medial-sparse, `regions`, cells 18 and 20.**
   - The P values that match the paper come from a model without sex and virus. The claims file's reading (a) is the fitted repeated-measures model, whose ANOVA includes both.
   - With them, SST contralateral against medial is P = 0.0648. One-way ANOVA gives 0.162 (SST) and 0.146 (NOS) for the same pair. A strict reading would be partially_reproduced.
   - The model without sex and virus is an extra reading and is not stated as an assumption. The exact match suggests it is what the authors ran.

3. **[affects a conclusion] figa5c onset rule, `response`, cell 60.**
   - The 10%-of-peak rule is an assumption, since the paper read onsets by eye. I simulated 5 to 8 pA averages of ten sweeps with a true onset of 4.5 ms. The 10% rule moved the mean by at most about 0.3 ms, and the 2 SD rule by up to about 0.9 ms. That does not explain a 2.3 ms gap.
   - LG361_2_11f is labelled "inward and outward" but is scored only for its outward part, at 10.8 ms. If an earlier inward part set its onset at about 4 ms, P would be about 0.055. Dropping the cell gives P = 0.031.
   - Inward responses of matched size give P = 0.175 with only 6 cells. "Not reproduced" is right by the criterion but not strong.

4. **[does not affect a conclusion] Mediolateral ANOVA, `contrasts(matlab=True)`, cells 7 and 17.**
   - The effect-coded version that matches the paper's F = 92.32 also tests the grand mean. In my simulation with no regional effect and a non-zero mean, it gave P < 0.05 in 400 of 400 runs.
   - The notebook says the coding differs but not that this F is invalid as a test of region. The orthogonal version (71.06) is valid and still decisive.

5. **[does not affect a conclusion] Gabazine, cell 62.**
   - "Eliminated" means fewer than five of up to ten sweeps cross threshold. Four of the 14 cells already failed that before gabazine, so only 10 tests are informative.
   - LG362_1_7nf has only 6 sweeps after the drug, and 3 still cross. LG360_2_5nf and LG362_1_7nf keep about 15% of the current, above twice the SEM.
   - Skipping the first four sweeps is the author's choice. With no skipping the result is 13 of 14, which would be partially_reproduced; skipping two already gives 14 of 14.
   - The claims file's first reading, the authors' call where recorded, was not run. The note printed in cell 87 for LG318_1_4nf ("washed out after elimination of response") is such a call.
   - LG396_1_2f counts as inward but was tested at -45 mV, where the plot shows it outward.

6. **[affects a conclusion] fig5-burst-wave-no-marker, cells 0, 81 and 82.** The whole claim is listed as blocked, but the notebook shows Tac1+ 1/22, Tac1- 1/16, PV+ 0/13 and Fisher P = 1.0, all as in the paper. Only NOS+ (1/17) is missing. The record should say that this part was tested and agrees.

7. **[affects a conclusion] Rebound definition, `Firing.rebound`, cells 42, 74 and 76.**
   - Any spike from step end to sweep end counts as rebound. That window is about 0.23 s in 2022–23 files and 0.73 s in 2025 files, so fig5f mixes two windows.
   - From rest, 72.7% of Tac1+ cells count as rebound against the paper's 36.4%, so spontaneous spikes are probably included. The "quiet" variant only removes sweeps with spikes before the step.
   - No latency limit was tried or stated as an open choice. This bears mainly on figa2c.

8. **[does not affect a conclusion] fig4h amplitude, cell 56.** LG318_1_4nf has no current trace. The paper's mean implies it was about 100 pA, which explains 16.1 against 25.6 pA. Adding it at that value gives P of about 0.32.

9. **[does not affect a conclusion] fig4i, cells 81 and 85.**
   - Cell codes carry a middle digit (LG314_**1**_5nf, LG314_**2**_6f) that may be a slice number, and responding cells occur under both digits. The notebook does not mention it.
   - Nothing in the archive says what the digit means or which slice is anterior, so the claim stays blocked. The word search in cell 85 also leaves out the injection column.

10. **[does not affect a conclusion] Recording labels, `Firing.near60`, cell 30.**
    - For 57 of 167 cells the "-60 mV" recording is also the "rest" recording, so the two readings overlap.
    - Holding current is available for most cells but was used only for the resting-potential variants. In 16 cells the "rest" sweep had more than 15 pA of holding current.

11. **[does not affect a conclusion] Inferred current steps, `current_clamp`, cell 4.** In 74 recordings the step is inferred from voltage. The same rule is right in 378 of 399 recordings with a measured current, with errors up to 150 pA. The effect on the -100 pA rebound and first-burst readings was not examined.

12. **[does not affect a conclusion] B2 burst-wave call, cell 68.** Its thresholds were tuned to the authors' calls, as the notebook admits. Its mean first interval (9.34 ms) is also limited by its own 20 ms cut-off, which the notebook does not say. B2 gives 6.81%, just below the 6.84% limit.

13. **[does not affect a conclusion] Paired pulses, LG396_1_2f, cell 58.** It has no ratio because its first -60 mV sweeps come from a file without paired pulses. The paper says only one cell, a SuM→dHi one, lacked paired pulses.

14. **[does not affect a conclusion] Claims file and paper.**
    - All 45 quotes are in the paper, and I found no misreading that changes an outcome.
    - The header calls post hoc reading (a) the best supported. For the four schemes, Table A2 (0.121, 0.0460, 0.938) matches reading (b), the one-way model.
    - Table A2 gives an SEM of 1.6 for NOS+ vHi, but the data give 0.34. The mean (5.88 against 5.9) passes either way.

**Checks that passed on synthetic inputs:** `tukey` against scipy, the type I error of `rm_anova` with orthogonal contrasts (about 5%), `current_clamp` step and spike sorting, and `parse_note`. I found no leakage issue, as nothing is trained. The paper states no chance level for a selection.

**Blocked claims checked on the archive:** I read the file list, the version metadata, metadata for two sessions and `DATA_GUIDE.md`. There are 49 patch-clamp sessions, 160 SypEGFP stacks from 16 mice, three workbooks and four small text files. None is histology or tracing.

## C. What I could not check

- **Raw traces and workbooks:** I did not open them, so the authors' calls, `FileNotes` and counts are taken from the notebook's outputs. A printed table of `FileNotes` for responding cells would allow a check of sweep choice and gabazine calls.
- **Onset latencies:** a per-cell plot of each averaged trace with its marked onset, above all for the 9 outward and 2 mixed cells, would settle B3.
- **Rebound:** the latency of the first spike after each hyperpolarizing step, with each cell's spontaneous rate, would show whether a time limit recovers 8/22 and 11/16.
- **Rest against -60 mV:** baseline voltage and holding current for every recording of each cell would test the labels in B10.
- **Evoked rates:** the cell-by-step rate table would allow other step ranges and cell subsets, including the paper's 16 and 20 cells.
- **Figures:** the claims file was written without seeing them, and I had only the text, so step ranges and slice positions shown only in panels remain unknown.

## End of run

27 turns, 4 minutes, $2.03 at API prices, result: success.
