# touryan-2005 · author-revise-1 · run 50996429517

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/touryan-2005/verifier-1-report.md; ls -R entries/touryan-2005 questions transcripts/touryan-2005 paper | head -80; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1ff7f507-6599-4829-95a1-713dba5226a6/tool-results/bkzhice3c.txt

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
Tue Dec 22 07:17:06 UTC 2026
**Verifier report, round 1: Touryan, Felsen & Dan (2005) on CRCNS:pvc-2**

"Main reading" means O2 `continuous`, interval over 40 ranks, cells with correlated repeats, and the claim's seed. It gives 36 cells, 19 of them with at least one significant eigenvector.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig2e-two-significant-eigenvectors | partially_reproduced | 12/19 = 0.632 is outside 0.72 ± 0.072, but two is the most common number and holds for more than half (cell 19). This holds in 6 of 8 readings. With `one` and all ranks it is 2/10 or 2/11, which would be not reproduced. The outcome rests on the rank window (B1). |
| fig2e-one-or-more-than-two | partially_reproduced | One eigenvector: 3/19 = 0.158, in tolerance. More than two: 4/19 = 0.211, outside 0.12 ± 0.04, and out under all five seeds (cell 21). No reading meets both. The claims file has no partial rule here, so "partially" is my judgment. |
| fig2c-oriented-on-off-subregions | reproduced | 19/19 cells have bandwidth below 90° and both lobes, in all 64 combinations (cell 25). The measure barely discriminates (B2). The support is really the images, where first and second eigenvectors are mostly clearly oriented. |
| fig2d-linear-rf-no-structure | reproduced | 18/19 cells are within mean + 10 SD, and at least 95% in every reading (cell 27). The limit is lenient: 7 cells exceed 3 SD, and a few maps show a visible central spot. |
| fig3a-gabor-profiles | reproduced | Median r² is 0.992 (sum) and 0.966 (cut). The largest frequency difference is 10%, and all 12 cells are below 20%. Every reading passes (cell 29). |
| fig3a-quadrature-phase | reproduced, resting on an assumption | The mean is 84.8 to 86.1°, inside 89.5 ± 5.8, with signs as computed. Not every sign choice is in tolerance (83.8 to 96.2, or 79.6 to 100.4). The SD is 9.5 to 13.1 against the paper's 5.8 (cell 31). |
| fig3b-polarity-invariant-response | reproduced | All 82 fits in 19 cells have b >
[... 136 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 390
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
[... 370 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 430
}
```

```
430	  Aim for under ten minutes, and keep every notebook under sixty in your own
431	  run. The verifier's re-run and the pull request's checks allow eighty, as a
432	  download from the archive can be slower there; that margin is not for
433	  using. If the analysis
434	  runs many small model fits, limit linear-algebra threads to one.
435	- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
436	  with the agent itself. Read a large file as a stream (decompress and iterate
437	  over it, or read the slices needed), not whole into memory; hold one large
438	  file's contents at a time; and run in parallel only as many as fit. A run
439	  that exhausts the memory ends the whole job, with nothing saved: on
440	  2026-11-06 an author run was killed nine times this way, each time on its
441	  full run, by a helper that read four sequencing libraries at once into
442	  lists of lines. The runner now ends the largest Python process when
443	  almost no memory is free: a command that stops with `Terminated` or
444	  `Killed` was using too much, so read less at once before running it again.
445	- **Develop on a subset.** Build and debug each analysis on one or two
446	  sessions, or a few units, and run it on the whole dataset once, when it
447	  works; do not re-run whole notebooks to test a change. Time the subset and
448	  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
449	  in kilobytes on Linux), and estimate the whole. If the estimate is over the
[... 371 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts* claims* 2>/dev/null | grep -i -E "touryan|:" ; git ls-files | grep -i touryan; cat questions/README.md; cat entries/touryan-2005/entry.yaml entries/touryan-2005/README.md; nproc; free -g; df -h . | tail -1
```

```
attempts:
touryan-2005-01.yaml
claims:
touryan-2005.yaml
attempts/touryan-2005-01.yaml
claims/touryan-2005.yaml
entries/touryan-2005/README.md
entries/touryan-2005/entry.yaml
entries/touryan-2005/pvc2.py
entries/touryan-2005/reproduce_touryan_2005.ipynb
entries/touryan-2005/requirements.in
entries/touryan-2005/requirements.lock.txt
papers/datasets/touryan-2005.yaml
transcripts/touryan-2005/author-report.md
transcripts/touryan-2005/author.md
transcripts/touryan-2005/claims-check-report.md
transcripts/touryan-2005/claims-check.md
transcripts/touryan-2005/claims-report.md
transcripts/touryan-2005/claims.md
transcripts/touryan-2005/verifier-1-report.md
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/touryan-2005.yaml
```

```
<persisted-output>
Output too large (41.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1ff7f507-6599-4829-95a1-713dba5226a6/tool-results/bytq18pqj.txt

Preview (first 2KB):
# Claims for Touryan, Felsen & Dan (2005), "Spatial Structure of Complex Cell Receptive Fields
# Measured with Natural Images", Neuron 45, 781-791, tested on CRCNS:pvc-2.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, main text and Experimental Procedures in full
# (paper/10.1016-j.neuron.2005.01.029.txt), with the PDF pages opened for Figures 2 to 8 and for the
# equations the text garbles. Supplement: two figures (S1 and S2, simulations of model cells) that are
# not under paper/ and were not read. No result on recorded cells rests on them. The two claims about
# them (figs1-, figs2-) are written from what the main text says and give no numbers.
# The paper links to no analysis code. pvc-2's documentation (its readme) was read as a description
# only; no data file was opened, and no claim comes from the readme.
#
# DATA THE PAPER USED
# Single units in area 17 (V1) of anesthetized adult cats (2 to 6.5 kg), tungsten electrodes, all
# layers. 25 complex cells form the main sample (Figures 2E and 4B), 14 of the complex cells were
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/touryan-2005-01.yaml
```

```
<persisted-output>
Output too large (32.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1ff7f507-6599-4829-95a1-713dba5226a6/tool-results/bpqbedboc.txt

Preview (first 2KB):
schema_version: 3
id: touryan-2005-01
datasets:
- archive: crcns
  id: pvc-2
  version: unversioned
  doi: 10.6080/K0RN35SV
  relation: primary
paper: doi:10.1016/j.neuron.2005.01.029
date: 2026-12-22
entry: touryan-2005
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/touryan-2005/pvc2.py; ls -R executed 2>/dev/null | head -30; ls questions/touryan-2005.yaml
```

```
Exit code 2
"""Loading and measures for CRCNS pvc-2 (unversioned), written for Touryan, Felsen and Dan (2005).

Paper: doi:10.1016/j.neuron.2005.01.029. "M1" to "M5" and "O1" to "O10" are the method items and the open
details listed at the top of claims/touryan-2005.yaml, which cite the paper. Each function says where its
parameters come from: the claims file, a passage of the paper, an assumption, or a standard choice.
"""
import io
import itertools
import re
import zipfile
import zlib
from datetime import datetime

import fsspec
import numpy as np
from scipy import io as sio
from scipy import stats
from scipy.linalg.blas import ssyrk
from scipy.ndimage import map_coordinates
[... 212 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/touryan-2005.yaml",
 "offset": 20
}
```

```
20	# (clear ON and OFF subregions and first harmonic to DC ratio above 1 for the best drifting grating)
21	# excluded. Cells with no significant eigenvector are left out of Figure 2E (legend).
22	# Natural image ensemble: 24,000 patches of 12 x 12 pixels from the van Hateren and Ruderman movie
23	# database, in random order; three distinct ensembles; mean removed and every image scaled to a
24	# root-mean-square contrast of 0.32, with luminance coded from -1 to 1. Each image was shown for five
25	# frames at 120 Hz (24 Hz, printed as 41.8 ms per image, 16.7 min per ensemble); two to four repeats.
26	# Random stimulus ensemble: made for each cell, 24,000 frames matched frame by frame to the natural
27	# images in global contrast and in the contrast of the cell's significant eigenvectors, otherwise
28	# random, with an essentially flat power spectrum. Random stimuli built in another way (for example
29	# with the natural power spectrum, or natural phases with a flat spectrum) are not this ensemble.
30	# Drifting gratings: measured orientation and spatial frequency tuning. The Methods give no grating
31	# parameters and refer to Touryan et al. (2002) for animal procedures only.
32	#
33	# METHOD THE PAPER FIXES (referred to below as "the paper's STC")
34	# M1. Spike-triggered ensemble: the image one stimulus frame (41.8 ms) before each spike (Results,
35	#     paragraph 1; Figure 1), only at that delay, over all two to four repeats.
36	# M2. Whitening (Modified STC Analysis for Natural Images): Sw = S U D, with U and l the eigenvectors
37	#     and eigenvalues of the stimulus correlation matrix and D = diag(1/sqrt(l)). Only the
38	#     eigenvectors with the largest l, up to a cutoff given as a percentage of 144, are normalized
39	#     (35% is 50 of 144). Eigenvectors of the spike-triggered correlation matrix C = (1/N) sum of
[... 532 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/touryan-2005-01.yaml"
}
```

```
1	schema_version: 3
2	id: touryan-2005-01
3	datasets:
4	- archive: crcns
5	  id: pvc-2
6	  version: unversioned
7	  doi: 10.6080/K0RN35SV
8	  relation: primary
9	paper: doi:10.1016/j.neuron.2005.01.029
10	date: 2026-12-22
11	entry: touryan-2005
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 481 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/touryan-2005/pvc2.py",
 "offset": 110
}
```

```
110	        self.n_runs = len(runs)
111	        self.rate = sum(len(r["spikes"]) for r in runs) / (N_FRAMES * self.image_s * self.n_runs)
112	
113	    def data(self, keep=None):
114	        """Images, spikes summed over repeats and number of presentations per image, over all ensembles.
115	        `keep` is a mask over the 24,000 images of each ensemble."""
116	        keep = np.ones(N_FRAMES, bool) if keep is None else keep
117	        s = np.concatenate([self.movies[e][keep] for e in self.ensembles])
118	        n = np.concatenate([self.repeats[e].sum(0)[keep] for e in self.ensembles])
119	        w = np.concatenate([np.full(keep.sum(), len(self.repeats[e])) for e in self.ensembles])
120	        return s, n, w
121	
122	    def repeat_correlation(self):
123	        """O4 reading (a): Pearson r of spike counts per image between repeats, averaged over pairs of repeats,
124	        with a two-sided p-value. For independent repeats the pair correlations are uncorrelated with each
125	        other and have SD 1/sqrt(images), so the mean over m pairs has SD 1/sqrt(images * m)."""
126	        rs = [np.corrcoef(x[i], x[j])[0, 1] for x in self.repeats.values()
127	              for i in range(len(x)) for j in range(i + 1, len(x))]
128	        if not rs:
129	            return np.nan, np.nan, 0
[... 608 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}")
    print(''.join(c['source']))
    if len(sys.argv)>2:
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain','')
            print('--- OUT'); print(''.join(t))
E
python3 $TMPDIR/dump.py entries/touryan-2005/reproduce_touryan_2005.ipynb > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; echo $TMPDIR; ls executed; which uv; python tools/entry.py --help | head -30
```

```
1103  9146 69666 /tmp/claude-1001/nb.txt
/tmp/claude-1001
touryan-2005
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
find executed/touryan-2005 -type f | xargs ls -la; date -u; sed -n 1,420p $TMPDIR/nb.txt
```

**Agent calls Bash**

```bash
sed -n 420,800p $TMPDIR/nb.txt
```

**Agent calls Bash**

```bash
sed -n 800,1110p $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (2.3MB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1ff7f507-6599-4829-95a1-713dba5226a6/tool-results/bz6h71dsq.txt

Preview (first 2KB):
-rw-r--r-- 1 runner runner        1 Dec 22 06:43 executed/touryan-2005/.venv/.gitignore
-rw-r--r-- 1 runner runner      841 Dec 22 06:43 executed/touryan-2005/.venv/lib/python3.13/site-packages/__pycache__/ipykernel_launcher.cpython-313.pyc
-rw-r--r-- 1 runner runner      428 Dec 22 06:43 executed/touryan-2005/.venv/lib/python3.13/site-packages/__pycache__/jupyter.cpython-313.pyc
-rw-r--r-- 1 runner runner    12034 Dec 22 06:43 executed/touryan-2005/.venv/lib/python3.13/site-packages/__pycache__/pandocfilters.cpython-313.pyc
-rw-r--r-- 1 runner runner    85007 Dec 22 06:43 executed/touryan-2005/.venv/lib/python3.13/site-packages/__pycache__/threadpoolctl.cpython-313.pyc
-rw-r--r-- 1 runner runner   165791 Dec 22 06:43 executed/touryan-2005/.venv/lib/python3.13/site-packages/__pycache__/typing_extensions.cpython-313.pyc
-rw-r--r-- 1 runner runner        2 Dec 22 06:43 executed/touryan-2005/.venv/lib/python3.13/site-packages/aiohappyeyeballs-2.7.1.dist-info/INSTALLER
-rw-r--r-- 1 runner runner     5939 Dec 22 06:43 executed/touryan-2005/.venv/lib/python3.13/site-packages/aiohappyeyeballs-2.7.1.dist-info/METADATA
-rw-r--r-- 1 runner runner     1026 Dec 22 06:43 executed/touryan-2005/.venv/lib/python3.13/site-packages/aiohappyeyeballs-2.7.1.dist-info/RECORD
-rw-r--r-- 1 runner runner        0 Dec 22 06:43 executed/touryan-2005/.venv/lib/python3.13/site-packages/aiohappyeyeballs-2.7.1.dist-info/REQUESTED
-rw-r--r-- 1 runner runner       88 Dec 22 06:43 executed/touryan-2005/.venv/lib/python3.13/site-packages/aiohappyeyeballs-2.7.1.dist-info/WHEEL
-rw-r--r-- 1 runner runner    13936 Dec 22 06:43 executed/touryan-2005/.venv/lib/python3.13/site-packages/aiohappyeyeballs-2.7.1.dist-info/licenses/LICENSE
-rw-r--r-- 1 runner runner      361 Dec 22 
[... 2 more lines not kept]
```

```
print("\nSmallest fraction of cells that meet both, over all", len(t), "combinations of readings:", t.fraction.min().round(3))
print("Smallest r2 of the Gaussian fits to the derived curves:", round(min(m["fit_r2"] for m in measured()), 3))
ms = measured()
rows = int(np.ceil(len(ms) / 5))
fig, axes = plt.subplots(rows, 15, figsize=(15, 1.35 * rows))
for a in axes.ravel():
    a.axis("off")
for i, m in enumerate(ms):
    for j, v in enumerate(m["v"][:3]):
        a = axes[i // 5, 3 * (i % 5) + j]
        a.imshow(v.reshape(12, 12), cmap="RdBu_r", vmin=-np.abs(v).max(), vmax=np.abs(v).max())
        if j == 0:
            a.set_title(m["name"], fontsize=6)
plt.suptitle("Significant eigenvectors of each cell (first three at most; each scaled to its largest value)"); plt.show()
print("Largest absolute pixel of the unit-norm eigenvectors:", round(min(np.abs(m["v"]).max() for m in ms), 3), "to",
      round(max(np.abs(m["v"]).max() for m in ms), 3))
print("Eigenvectors beyond the third, not drawn:", sum(max(m["k"] - 3, 0) for m in ms))

##### [28] markdown  id=c028
**Result: reproduced.** In all 19 cells the derived bandwidth is below 90 degrees (median about 30, largest 52) and the profiles of the first two
[... 361 more lines not kept]
```

```
Reproduced when the eigenvector prediction is higher in more than half of the cells and the Wilcoxon signed rank test over cells
gives p < 0.05, under the readings of O8 (the validation images) and O9 (the linear RF's dot product, or that value passed through its
own contrast-response function).

##### [57] code ['claim:fig6b-eigenvectors-beat-linear-rf'] id=c057
def better(ms, ch):
    which, linear = ch
    e = np.array([m["validation"][BLOCKS[which], 0].mean() for m in ms])
    l = np.array([m["validation"][BLOCKS[which], 1 if linear == "dot product" else 2].mean() for m in ms])
    return dict(cells=len(ms), eigen=np.median(e), linear_rf=np.median(l), higher=int((e > l).sum()), fraction=(e > l).mean(),
                p=stats.wilcoxon(e, l).pvalue)


choices = [(b, l) for b in BLOCKS for l in ("dot product", "through its function")]
t = by_reading(better, choices)
t["reproduced"] = (t.fraction > 0.5) & (t.p < 0.05)
show = t[t.reading == label(MAIN, "repeats")].drop(columns="reading")
print(show.to_string(index=False, float_format=lambda x: f"{x:.3g}"))
print("\nOver all", len(t), "combinations: smallest fraction", t.fraction.min().round(3), "; largest p", f"{t.p.max():.3g}")
print(t[~t.reproduced].to_string(index=False, float_format=lambda x: f"{x:.3g}") if (~t.reproduced).any() else "Every combination meets the criterion")
[... 284 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,420p $TMPDIR/nb.txt
```

```
##### [0] markdown  id=c000
# Reproducing Touryan, Felsen and Dan (2005) from CRCNS pvc-2

**Paper.** Touryan J, Felsen G, Dan Y (2005). Spatial structure of complex cell receptive fields measured with natural images. *Neuron*
45, 781-791. [doi:10.1016/j.neuron.2005.01.029](https://doi.org/10.1016/j.neuron.2005.01.029). The claims file was written from the version of record, without the two supplementary
figures.

**Dataset.** [CRCNS pvc-2](http://crcns.org/data-sets/vc/pvc-2), [doi:10.6080/K0RN35SV](https://doi.org/10.6080/K0RN35SV), read from the public bucket `crcnsarchive`. CRCNS does not version its data sets, so the version is recorded
as `unversioned`: the one published copy. The next cell prints the archive's MD5 sums, so that a later change can be detected; the
analysis reads `crcns-pvc2.zip` (676d4a9135d749e4657e1f4dda007347).

**What it holds.** Spike times of 48 cells for natural images and, for some, for images with random phase or a flat spectrum, with the stimuli. It has no
grating responses of these cells and no random stimuli matched to the natural images in contrast, so the claims on measured tuning
(Figure 4B) and on Figure 7 are blocked.

| Claim | Status |
|---|---|
| fig2e-two-significant-eigenvectors | tested |
| fig2e-one-or-more-than-two | tested |
| fig2c-oriented-on-off-subregions | tested |
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
ls executed/touryan-2005; f=$(ls executed/touryan-2005/*.ipynb | head -1); echo $f; python3 $TMPDIR/dump.py $f out > $TMPDIR/ex.txt; grep -n '^##### ' $TMPDIR/ex.txt | head -90; grep -v '^$' transcripts/touryan-2005/author-report.md
```

```
reproduce_touryan_2005.ipynb
result.json
executed/touryan-2005/reproduce_touryan_2005.ipynb
2:##### [0] markdown  id=c000
41:##### [1] code  id=c001
89:##### [2] markdown  id=c002
92:##### [3] code ['sanity'] id=c003
147:##### [4] markdown  id=c004
154:##### [5] code ['sanity'] id=c005
241:##### [6] code ['sanity'] id=c006
307:##### [7] markdown  id=c007
314:##### [8] markdown  id=c008
319:##### [9] code ['finding-no-grating-tuning'] id=c009
333:##### [10] code ['finding-no-contrast-matched-random'] id=c010
388:##### [11] code ['finding-rep1-stimulus-missing'] id=c011
400:##### [12] code ['finding-no-cell-class'] id=c012
420:##### [13] code ['finding-names-disagree'] id=c013
438:##### [14] code ['sanity'] id=c014
463:##### [15] markdown  id=c015
467:##### [16] markdown  id=c016
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "eigenvalues\|dashed lines\|control interval\|high signal\|burst\|orientaion" paper/10.1016-j.neuron.2005.01.029.txt | head -60; cat tools/../schemas/attempt*.json 2>/dev/null | head -5; ls schemas; ls attempts | head -5; grep -n "verifications" -A40 attempts/chen-2018-01.yaml | head -90; sed -n 1,25p questions/chen-2018.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 405,480p paper/*029.txt; echo =======; sed -n 700,775p paper/*029.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 175,306p $TMPDIR/ex.txt; sed -n 400,420p $TMPDIR/ex.txt; sed -n 565,650p $TMPDIR/ex.txt
```

```
info["rate_ok"] = info.rate >= 1
info["repeat_ok"] = (info.repeat_p < 0.05) & (info.repeat_r > 0)
print(info.round(4).to_string())
print("\nRepeats of one ensemble, over cells and ensembles:",
      collections.Counter(len(x) for c in cells.values() for x in c.repeats.values()), "; paper: two to four")
print("Recorded after the paper was revised (November 23, 2004):", list(info.index[~info.in_time]))
print("Mean rate below 1 spike/s:", list(info.index[~info.rate_ok]))
print("Repeats not significantly correlated (p >= 0.05) or no repeat:", list(info.index[~info.repeat_ok]))
base = info[info.in_time & info.rate_ok]
print(f"\nSelection: {len(base)} cells in time and at 1 spike/s or more; {base.repeat_ok.sum()} of them with correlated repeats")
--- OUT
43 cells with Equalpower_C runs, 5 with Equalpower_B runs only: ['030605.A.b02', '030605.A.b03', '030606.A.d02', '030610.A.a02', '030612.A.g03']
                    date ensembles repeats     rate  repeat_r  repeat_p  pairs  in_time  rate_ok  repeat_ok
cell                                                                                                       
030701.A.a01  2003-07-01        C1       2   7.5488    0.1174    0.0000      1     True     True       True
030702.A.a02  2003-07-02        C1       5  12.7409    0.0609    0.0000     10     True     True       True
030702.A.a03  2003-07-02        C2       4  86.8413    0.4032    0.0000      6     True     True       True
030704.A.g01  2003-07-03        C3       4  13.8520    0.0533    0.0000      6     True     True       True
030704.A.g02  2003-07-04        C3       5  11.7986    0.3012    0.0000     10     True     True       True
030709.A.b02  2003-07-09        C1       5  16.9097    0.0697    0.0000     10     True     True       True
[... 219 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 762,800p $TMPDIR/ex.txt; sed -n 1725,1762p $TMPDIR/ex.txt; sed -n 1810,1860p $TMPDIR/ex.txt;  sed -n 1965,2025p $TMPDIR/ex.txt; sed -n 2140,2198p $TMPDIR/ex.txt; cat executed/touryan-2005/result.json | head -40
```

```
ms = measured()
rows = int(np.ceil(len(ms) / 5))
fig, axes = plt.subplots(rows, 15, figsize=(15, 1.35 * rows))
for a in axes.ravel():
    a.axis("off")
for i, m in enumerate(ms):
    for j, v in enumerate(m["v"][:3]):
        a = axes[i // 5, 3 * (i % 5) + j]
        a.imshow(v.reshape(12, 12), cmap="RdBu_r", vmin=-np.abs(v).max(), vmax=np.abs(v).max())
        if j == 0:
            a.set_title(m["name"], fontsize=6)
plt.suptitle("Significant eigenvectors of each cell (first three at most; each scaled to its largest value)"); plt.show()
print("Largest absolute pixel of the unit-norm eigenvectors:", round(min(np.abs(m["v"]).max() for m in ms), 3), "to",
      round(max(np.abs(m["v"]).max() for m in ms), 3))
print("Eigenvectors beyond the third, not drawn:", sum(max(m["k"] - 3, 0) for m in ms))
--- OUT
Choices are grating phase and contrast (O6) and profile (O7). Main selection:
                      choice  cells  bw_median  bw_max  bw_below_90  both_lobes  both
    (('mean', 'rms'), 'sum')     19       29.6    51.5           19          19    19
    (('mean', 'rms'), 'cut')     19       29.6    51.5           19          19    19
[... 240 more lines not kept]
```

**Agent**

The report has 12 numbered problems and a list of outputs it wants. I'll build the missing analyses in a dev script first, starting with the log fields and timings.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/a.py <<'E'
import sys,os,time,pickle
for n in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS"): os.environ[n]="1"
sys.path.insert(0,"entries/touryan-2005")
import pvc2, numpy as np, pandas as pd, collections
t=time.time(); z=pvc2.open_zip(); runs=pvc2.load_runs(z); print(time.time()-t)
pickle.dump(runs,open(os.environ["TMPDIR"]+"/runs.pkl","wb"))
F="Orientaion OriX OriY Direction DirectionList CRFDirection AltOrientation OuterDirection nCRFDirection SpatialFreq SpatialList GratingsSpatialFrequency TestType Testname TCMode StiName ProtocolName StiX StiY StiW StiH GratingsW GratingsH".split()
seen=set()
for r in runs:
    k=(r["cell"],)+tuple(r["log"].get(f) for f in F)
    if k in seen: continue
    seen.add(k); print(r["file"],r["movie"],{f:r["log"].get(f) for f in F})
E
date -u; time executed/touryan-2005/.venv/bin/python $TMPDIR/dev/a.py > $TMPDIR/dev/a.txt 2>&1; cut -c1-900 $TMPDIR/dev/a.txt | head -70; wc -l $TMPDIR/dev/a.txt
```

```
<persisted-output>
Output too large (60.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1ff7f507-6599-4829-95a1-713dba5226a6/tool-results/bulo8dzgc.txt

Preview (first 2KB):
Tue Dec 22 07:18:06 UTC 2026

real	0m3.565s
user	0m1.398s
sys	0m0.138s
1.9391779899597168
031021.A.a02iequalpower_C1.sa0 Equalpower_C1 {'Orientaion': '0.000000', 'OriX': '8.875000', 'OriY': '-1.562500', 'Direction': '0.000000', 'DirectionList': '10 330.000000 345.000000 0.000000 15.000000 30.000000 150.000000 165.000000 180.000000 195.000000 210.000000', 'CRFDirection': '315.000000', 'AltOrientation': '0.000000', 'OuterDirection': '0.000000', 'nCRFDirection': '300.000000', 'SpatialFreq': '0.500000', 'SpatialList': '16 0.062500 0.125000 0.187500 0.250000 0.312500 0.375000 0.437500 0.500000 0.562500 0.625000 0.687500 0.750000 0.812500 0.875000 0.937500 1.000000', 'GratingsSpatialFrequency': '0.500000', 'TestType': 'normal', 'Testname': 'A.a02iequalpower_C1', 'TCMode': 'Ori_CRF_Static_nCRF_Partial', 'StiName': 'f21surround', 'ProtocolName': 'Protocol: Center Only', 'StiX': '2.500000', 'StiY': '-4.000000', 'StiW': '11.000000', 'StiH': '11.000000', 'GratingsW': '12.968392', 'Grati
031021.A.a02jequalpower_C1.sa0 Equalpower_C1 {'Orientaion': '0.000000', 'OriX': '2.375000', 'OriY': '-3.937500', 'Direction': '0.000000', 'DirectionList': '10 330.000000 345.000000 0.000000 15.000000 30.000000 150.000000 165.000000 180.000000 195.000000 210.000000', 'CRFDirection': '315.000000', 'AltOrientation': '0.000000', 'OuterDirection': '0.000000', 'nCRFDirection': '300.000000', 'SpatialFreq': '0.500000', 'SpatialList': '16 0.062500 0.125000 0.187500 0.250000 0.312500 0.375000 0.437500 0.500000 0.562500 0.625000 0.687500 0.750000 0.812500 0.875000 0.937500 1.000000', 'GratingsSpatialFrequency': '0.500000', 'TestType': 'normal', 'Testname': 'A.a02jequalpower_C1', 'TCMode': 'Ori_CRF_Static_nCRF_Partial', 'StiName': 'f21surround', 'ProtocolName': 'Protocol: Cent
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/state.py <<'E'
import json,sys,os,pickle
sys.path.insert(0,"entries/touryan-2005")
import matplotlib; matplotlib.use("Agg")
nb=json.load(open("entries/touryan-2005/reproduce_touryan_2005.ipynb"))
for i in (1,5,17,25): exec(''.join(nb['cells'][i]['source']),globals())
pickle.dump(dict(cells=cells,early=early,info=info,base=base,prep=prep,extra=extra,K=K,M=M,movies=movies,runs=runs,natural={c:natural_runs(c,pvc2.NATURAL) for c in by_cell}),open(os.environ["TMPDIR"]+"/state.pkl","wb"))
E
time executed/touryan-2005/.venv/bin/python $TMPDIR/dev/state.py | tail -4; ls -la $TMPDIR/state.pkl
cat > $TMPDIR/dev/b.py <<'E'
import sys,os,pickle; sys.path.insert(0,"entries/touryan-2005")
import pvc2,numpy as np,pandas as pd
S=pickle.load(open(os.environ["TMPDIR"]+"/state.pkl","rb")); globals().update(S)
rows=[]
for c in base.index:
    L=[r["log"] for r in natural[c]]
    u=lambda f: " | ".join(sorted({str(x.get(f))[:90] for x in L}))
    k=K[c,("continuous",40),0][0]
    rows.append((c,k,round(M[c,"continuous",k]["pref"][("mean","rms")]) if k else None,u("Orientaion"),u("Direction"),u("CRFDirection"),u("AltOrientation"),u("SpatialFreq"),u("TCMode"),u("DirectionList").replace(".000000","")))
for r in rows: print(*r,sep=" ; ")
E
executed/touryan-2005/.venv/bin/python $TMPDIR/dev/b.py
```

```
Selection: 40 cells in time and at 1 spike/s or more; 36 of them with correlated repeats
prepared 40 cells and 8 variant cells in 159 s
54 combinations of cell, O2 reading and number of eigenvectors in 32 s
Images outside the -0.08 to 0.08 range of Figure 3B, largest fraction over cells and eigenvectors: 0.0465

real	3m19.303s
user	11m45.609s
sys	0m25.902s
-rw-r--r-- 1 runner runner 681879444 Dec 22 07:21 /tmp/claude-1001/state.pkl
030701.A.a01 ; 2 ; 149 ; 0.000000 ; 0.000000 ; 330.000000 ; 0.000000 ; 0.500000 ; Ori_CRF_Static_nCRF_Partial ; 10 330 345 0 15 30 150 165 180 195
030702.A.a02 ; 2 ; 155 ; 0.000000 ; 0.000000 ; 330.000000 ; 0.000000 ; 0.500000 ; Ori_CRF_Standard | Ori_CRF_Static_nCRF_Partial ; 10 330 345 0 15 30 150 165 180 195
030702.A.a03 ; 2 ; 135 ; 0.000000 ; 45.000000 ; 5.000000 ; 0.000000 ; 0.500000 ; Ori_CRF_Static_nCRF_Partial ; 10 330 345 0 15 30 150 165 180 195
030704.A.g01 ; 0 ; None ; 0.000000 ; 40.000000 ; 170.000000 ; 0.000000 ; 0.500000 ; Ori_CRF_Standard ; 10 330 345 0 15 30 150 165 180 195
030704.A.g02 ; 3 ; 134 ; 0.000000 | 115.000000 ; 40.000000 ; 30.000000 ; 0.000000 | 145.000000 ; 0.250000 | 0.500000 ; Ori_CRF_Standard ; 10 330 345 0 15 30 150 165 180 195
030709.A.b02 ; 2 ; 66 ; 0.000000 ; 0.000000 ; 240.000000 ; 0.000000 ; 0.500000 ; Ori_CRF_Standard ; 10 330 345 0 15 30 150 165 180 195
030709.A.b03 ; 2 ; 64 ; 220.000000 ; 320.000000 ; 105.000000 | 45.000000 ; 270.000000 ; 0.270000 ; Ori_CRF_Standard ; 10 330 345 0 15 30 150 165 180 195
030710.A.d01 ; 2 ; 54 ; 0.000000 ; 330.000000 ; 210.000000 | 35.000000 ; 0.000000 ; 0.500000 ; Ori_CRF_Static_nCRF_Partial ; 10 330 345 0 15 30 150 165 180 195
030710.A.d03 ; 5 ; 39 ; 0.000000 ; 340.000000 ; 25.000000 ; 0.000000 ; 0.500000 ; Ori_CRF_Static_nCRF_Partial ; 10 330 345 0 15 30 150 165 180 195
030715.A.a01 ; 2 ; 48 ; 0.000000 ; 0.000000 ; 225.000000 ; 0.000000 ; 0.500000 ; Ori_CRF_Static_nCRF_Partial ; 10 330 345 0 15 30 150 165 180 195
030716.A.b02 ; 2 ; 52 ; 210.000000 ; 0.000000 ; 225.0
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit.py <<'E'
p="entries/touryan-2005/pvc2.py"; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
# pooling stated; optional single ensemble / limited repeats
rep('''class Cell:
    """One folder's natural image runs on the given ensembles, as counts per image and repeat."""

    def __init__(self, name, runs, movies, delay=1):
        self.name = name
''','''class Cell:
    """One folder's natural image runs on the given ensembles, as counts per image and repeat. The paper describes
    repeats of one ensemble per cell; the runs of a cell shown two are pooled (an assumption: they are more images of the
    same kind). `max_repeats` keeps the first runs of each ensemble only (a variant: the paper states two to four)."""

    def __init__(self, name, runs, movies, delay=1, max_repeats=None):
        self.name = name
        if max_repeats:
            runs = [r for e in sorted({r["movie"] for r in runs}) for r in [q for q in runs if q["movie"] == e][:max_repeats]]
''')
rep('''def validate(cell, prep, k, reading="continuous", cutoff=0.35):
''','''def validate(cell, prep, k, reading="continuous", cutoff=0.35, blocks=None):
''')
rep('''    `k` (at most 2) eigenvectors are used, the number found significant on all images."""
''','''    `k` (at most 2) eigenvectors are used, the number found significant on all images; count_without_block gives the
    number without the held-out images. `blocks` limits the blocks run."""
''')
rep('''    for b, blk in enumerate(prep["block"]):
        nn =''','''    for b in range(len(prep["block"])) if blocks is None else blocks:
        blk = prep["block"][b]
        nn =''')
rep('''def simulate(images,''','''def spatiotemporal_test(cell, prep, k, reading="continuous", cutoff=0.35, step=0):
    """The full spatiotemporal analysis with its own significance test (M3 on the three frames together, 50 random spike
    trains), in place of a number of eigenvectors carried over from the spatial one. Returns, for the interval over 40
    and over all ranks, the number of significant eigenvectors, |correlation| of each of the first k spatial
    eigenvectors with the best matching profile at the 41.8 ms frame among them, and its projection on their span."""
    a = Analysis(cell, prep, reading, cutoff=cutoff, k=k)
    m = a.w.t.shape[1]
    t = np.zeros((3 * N_PIX, 3 * m), np.float32)
    for i in range(3):
        t[i * N_PIX:(i + 1) * N_PIX, i * m:(i + 1) * m] = a.w.t
    xs, ns, ws = [], [], []
    for e in cell.ensembles:
        s = cell.movies[e]
        xs.append(np.concatenate([s[2 - j:N_FRAMES - j] for j in range(3)], 1))
        ns.append(cell.repeats[e].sum(0)[2:])
        ws.append(np.full(N_FRAMES - 2, len(cell.repeats[e])))
    x, n, w = np.concatenate(xs), np.concatenate(ns), np.concatenate(ws)
    ev, vw = np.linalg.eigh(t.T @ second_moment(x, n) @ t)
    ev, vw = ev[::-1], vw[:, ::-1]
    rng = np.random.default_rng(seed("methods-spatiotemporal-same-profile", step))
    ctl = np.array([np.linalg.eigvalsh(t.T @ second_moment(x, control_counts(int(n.sum()), w, rng)) @ t)[::-1]
                    for _ in range(50)])
    out = {}
    for ranks in (40, None):
        q = n_significant(ev, ctl, ranks)[0]
        if q == 0:
            out[ranks] = (0, np.zeros(k), np.zeros(k))
            continue
        first = (t @ vw[:, :q]).T[:, :N_PIX]
        basis = np.linalg.svd(first, full_matrices=False)[2]
        first = first / np.linalg.norm(first, axis=1, keepdims=True)
        out[ranks] = (q, np.abs(a.v @ first.T).max(1), np.linalg.norm(a.v @ basis.T, axis=1))
    return out


# --- chance levels and variants ----------------------------------------------------------------------------------

def halves(prep):
    """Second moments of the spike-triggered images in the even and in the odd blocks of 1000 images."""
    out = []
    for h in (0, 1):
        b = prep["block"][h::2]
        out.append(sum(x["c"] for x in b) / sum(x["n"] for x in b))
    return out


def split_half(whitening, halves_, k, low=False):
    """How well the first k eigenvectors of one half of the images (the last k when `low`) are found again in the other:
    the mean cosine of the principal angles between the two spans, 1 when they are the same."""
    v = [whitening.to_pixels(whitening.eig(c)[1][:, ::-1 if low else 1][:, :k]) for c in halves_]
    q = [np.linalg.qr(x.T)[0] for x in v]
    return float(np.linalg.svd(q[0].T @ q[1], compute_uv=False).mean())


def structure(a, crf, tuning, halves_):
    """The measures of fig2c and fig3a on the first two eigenvectors of an analysis, and the split-half measure."""
    g = {h: gabor_summary(a, tuning.pref, h, pair=False) for h in O7}
    out = dict(name=a.name, k=a.k, bandwidth=tuning.bandwidth, split_half=split_half(a.w, halves_, min(a.k, 2)))
    for h in O7:
        out[f"lobes_{h}"] = all(lobes(p) for p in g[h]["profiles"])
        out[f"r2_{h}"] = float(np.median(g[h]["r2"]))
        f = g[h]["f"]
        out[f"df_{h}"] = abs(f[0] - f[1]) / np.mean(f) if len(f) > 1 else np.nan
    pref = [Tuning(a.v[i:i + 1], crf[i:i + 1]).pref for i in range(min(a.k, 2))]
    out["pref_difference"] = float(np.abs(wrap(pref[0] - pref[1]))) if len(pref) > 1 else np.nan
    return out


def chance_structure(cell, k, index, n_trains=20, step=0):
    """`structure` for a cell's own spikes (first row) and for the leading k eigenvectors of random spike trains with the
    same number of spikes and the same images, which hold no receptive field."""
    prep = _JOBS["prep"][cell.name]
    s, n, w = cell.data()
    odd = (np.tile(np.arange(N_FRAMES) // BLOCK, len(cell.ensembles)) % 2).astype(bool)
    rng = np.random.default_rng([seed("fig2c-oriented-on-off-subregions", step), index])
    rows = []
    for i in range(n_trains + 1):
        if i:
            nn = control_counts(prep["n_spikes"], w, rng)
            hv = [second_moment(s[~odd], nn[~odd]), second_moment(s[odd], nn[odd])]
            p = dict(prep, c=(hv[0] * nn[~odd].sum() + hv[1] * nn[odd].sum()) / nn.sum())
        else:
            nn, hv, p = n, halves(prep), prep
        a = Analysis(cell, p, k=k)
        crf = [CRF(s @ v / np.sqrt(N_PIX), nn, w, cell.image_s) for v in a.v[:2]]
        rows.append(dict(structure(a, crf, Tuning(a.v, crf), hv), train=i))
    return rows


def count_without_block(cell, block, reading="continuous", cutoff=0.35):
    """Significant eigenvectors from the 23,000 images outside one validation block, for both intervals."""
    keep_ = np.arange(N_FRAMES) // BLOCK != block
    s, n, w = cell.data(keep_)
    wh = Whitening(second_moment(s, w), cutoff, reading)
    rng = np.random.default_rng(seed("fig6a-prediction-below-upper-bound", 1 + block))
    ctl = np.array([wh.values(c) for c in controls(s, n, w, rng)])
    ev = wh.values(second_moment(s, n))
    return {r: n_significant(ev, ctl, r)[0] for r in (40, None)}


def held_out(cell, block):
    """Figure 6 for one block with the number of eigenvectors also taken without it. None when there are none."""
    k = count_without_block(cell, block)[40]
    return k, (validate(cell, _JOBS["prep"][cell.name], min(k, 2), blocks=[block])[0] if k else None)


def count_variant(name, runs, delay=1, max_repeats=None, reading="continuous", cutoff=0.35):
    """Significant eigenvectors of a cell from other runs, another delay or fewer repeats, with the seed of the main
    count: numbers for the interval over 40 and over all ranks, the mean of the two largest eigenvalues, and whether
    its repeats are correlated (O4)."""
    cell = Cell(name, runs, _JOBS["movies"], delay, max_repeats)
    s, n, w = cell.data()
    wh = Whitening(second_moment(s, w), cutoff, reading)
    ctl = np.array([wh.values(c) for c in controls(s, n, w, np.random.default_rng(seed("fig2e-two-significant-eigenvectors")))])
    ev = wh.values(second_moment(s, n))
    r, p, _ = cell.repeat_correlation()
    return dict(cell=name, k40=n_significant(ev, ctl, 40)[0], k_all=n_significant(ev, ctl, None)[0], lead=ev[:2].mean(),
                correlated=bool(r > 0 and p < 0.05))


def simulate(images,''')
rep('''    _JOBS["cells"] = cells
    with''','''    _JOBS["cells"] = cells
    if cells:
        _JOBS["movies"] = next(iter(cells.values())).movies
    with''')
# number of ranks actually used, for reporting the fallback
rep('''    use = inside[:-1] & inside[1:]
    if ranks''','''    use = inside[:-1] & inside[1:]
    if ranks == "strict":                # the 40 alone, without the fallback to all ranks (a variant)
        use[39:] = False
        ranks = None
    if ranks''')
rep('''    `low` applies the same''','''    "strict" is the window of 40 without that step: with fewer than three differences nothing passes.
    `low` applies the same''')
open(p,"w").write(t)
E
python3 $TMPDIR/dev/edit.py
cat > $TMPDIR/dev/pre.py <<'E'
import sys,os,pickle,time; 
for n in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS"): os.environ[n]="1"
sys.path.insert(0,"entries/touryan-2005")
import warnings; warnings.filterwarnings("ignore")
import pvc2,numpy as np,pandas as pd
pd.set_option("display.width",220); pd.set_option("display.max_columns",40); pd.set_option("display.max_rows",300)
S=pickle.load(open(os.environ["TMPDIR"]+"/state.pkl","rb")); globals().update(S)
MAIN=("continuous",40); keep={"repeats":list(base.index[base.repeat_ok]),"all cells":list(base.index)}
wv={c:K[c,MAIN,0][0] for c in keep["repeats"] if K[c,MAIN,0][0]}
pvc2._JOBS["prep"]=prep
t0=time.time()
E
cat > $TMPDIR/dev/t1.py <<'E'
exec(open(os.environ["TMPDIR"]+"/dev/pre.py").read()) if 0 else None
import os; exec(open(os.environ["TMPDIR"]+"/dev/pre.py").read())
for f,c,a in ((pvc2.chance_structure,"030715.A.a01",(2,0,2)),(pvc2.spatiotemporal_test,None,None),(pvc2.held_out,"030715.A.a01",(23,)),):
    t=time.time()
    pvc2._JOBS["movies"]=movies
    if a: r=f(cells[c],*a)
    else: r=f(cells["030715.A.a01"],prep["030715.A.a01"],2)
    print(f.__name__,time.time()-t); print(pd.DataFrame(r).round(2).to_string() if isinstance(r,list) else r)
t=time.time(); print(pvc2.count_variant("030715.A.a01",natural["030715.A.a01"],0),time.time()-t)
E
time timeout 100 executed/touryan-2005/.venv/bin/python $TMPDIR/dev/t1.py
```

```
chance_structure 0.7847449779510498
           name  k  bandwidth  split_half  lobes_sum  r2_sum  df_sum  lobes_cut  r2_cut  df_cut  pref_difference  train
0  030715.A.a01  2      32.71        0.61       True    0.99    0.03       True    0.98    0.03             1.64      0
1  030715.A.a01  2      60.84        0.09       True    0.70    0.17       True    0.66    0.24            31.94      1
2  030715.A.a01  2      14.19        0.07       True    0.59    0.07       True    0.54    0.07             3.61      2
spatiotemporal_test 3.1901743412017822
{40: (3, array([0.98360206, 0.9700084 ]), array([0.99427451, 0.98726622])), None: (3, array([0.98360206, 0.9700084 ]), array([0.99427451, 0.98726622]))}
held_out 0.5500905513763428
(4, array([ 0.08178959, -0.00377513,  0.00326308,  0.15481576]))
{'cell': '030715.A.a01', 'k40': 0, 'k_all': 0, 'lead': np.float64(1.1031293483788263), 'correlated': True} 0.5469326972961426

real	0m6.621s
user	0m6.115s
sys	0m0.498s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/t2.py <<'E'
import os; exec(open(os.environ["TMPDIR"]+"/dev/pre.py").read())
W=2
ks=list(wv.items())
r=pvc2.run_parallel([(pvc2.chance_structure,c,(k,i)) for i,(c,k) in enumerate(ks)],cells,W)
d=pd.DataFrame([x for y in r for x in y]); d.to_pickle(os.environ["TMPDIR"]+"/d.pkl"); print("chance",time.time()-t0)
d["real"]=d.train==0
d["fig2c"]=(d.bandwidth<90)&d.lobes_sum&d.lobes_cut
print(d.groupby("real")[["bandwidth","split_half","r2_sum","r2_cut","df_sum","df_cut","pref_difference"]].median().round(3))
print(d.groupby("real")[["fig2c","lobes_sum","lobes_cut"]].mean().round(3))
print(d[d.k==2].groupby("real").apply(lambda x: pd.Series(dict(df20=(x.df_sum<.2).mean(),r2med=x.r2_sum.median(),r2cut=x.r2_cut.median(),n=len(x)))))
print(d[d.real].round(2).to_string())
print(d[~d.real].groupby("name")[["split_half","r2_sum","bandwidth","pref_difference"]].agg(["median","max"]).round(2).to_string())
E
cat > $TMPDIR/dev/t3.py <<'E'
import os; exec(open(os.environ["TMPDIR"]+"/dev/pre.py").read())
W=2
jobs=[(c,b) for c in keep["repeats"] for b in (23,0)]
r=pvc2.run_parallel([(pvc2.held_out,c,(b,)) for c,b in jobs],cells,W); print("held",time.time()-t0)
for b in (23,0):
    x=[(c,k,v) for (c,bb),(k,v) in zip(jobs,r) if bb==b]
    print(b,"k",{c:(k,K[c,MAIN,0][0]) for c,k,_ in x if k or K[c,MAIN,0][0]})
    y=[(v,cells[c].upper_bound()) for c,k,v in x if k]
    e=np.array([v[0] for v,_ in y]);u=np.array([u for _,u in y]);l1=np.array([v[1] for v,_ in y]);l2=np.array([v[2] for v,_ in y])
    from scipy import stats
    print(len(e),"below",(e<u).sum(),"beats",(e>l1).sum(),stats.wilcoxon(e,l1).pvalue,(e>l2).sum(),stats.wilcoxon(e,l2).pvalue)
jobs=[]
for c in base.index:
    R=natural[c]; ens=sorted({q["movie"] for q in R})
    jobs.append(("delay 0",c,(c,R,0)))
    if len(ens)>1:
        for e in ens: jobs.append((e,c,(c,[q for q in R if q["movie"]==e])))
    if max(len(x) for x in cells[c].repeats.values())==5: jobs.append(("four",c,(c,R,1,4)))
v=pvc2.run_parallel([(pvc2.count_variant,None,a) for _,_,a in jobs],cells,W); print("var",time.time()-t0)
for (t,c,_),x in zip(jobs,v):
    if t!="delay 0": print(t,x,K[c,MAIN,0][0])
z={c:x for (t,c,_),x in zip(jobs,v) if t=="delay 0"}
print({c:(x["k40"],K[c,MAIN,0][0]) for c,x in z.items()})
print("d0 dist",np.bincount([z[c]["k40"] for c in keep["repeats"]]),np.bincount([z[c]["k_all"] for c in keep["repeats"]]))
lead1={c:pvc2.Whitening(prep[c]["cs"],.35,"continuous").values(prep[c]["c"])[:2].mean() for c in base.index}
print("best dist",np.bincount([z[c]["k40"] if z[c]["lead"]>lead1[c] else K[c,MAIN,0][0] for c in keep["repeats"]]))
for r in (20,30,40,50,60,80,100,120,None,"strict"):
    print(r,*[np.bincount([pvc2.n_significant(pvc2.Whitening(prep[c]["cs"],.35,o).values(prep[c]["c"]),prep[c]["control"][0][(o,.35)],r)[0] for c in keep["repeats"]]) for o in ("continuous","one")])
E
(timeout 300 executed/touryan-2005/.venv/bin/python $TMPDIR/dev/t2.py > $TMPDIR/dev/t2.txt 2>&1 & timeout 300 executed/touryan-2005/.venv/bin/python $TMPDIR/dev/t3.py > $TMPDIR/dev/t3.txt 2>&1 & wait); cat $TMPDIR/dev/t2.txt $TMPDIR/dev/t3.txt
```

```
chance 82.42633700370789
       bandwidth  split_half  r2_sum  r2_cut  df_sum  df_cut  pref_difference
real                                                                         
False     10.648       0.122   0.804   0.622   0.145   0.577           33.693
True      29.602       0.437   0.989   0.965   0.044   0.030            3.571
       fig2c  lobes_sum  lobes_cut
real                              
False  0.963        1.0      0.974
True   1.000        1.0      1.000
           df20     r2med     r2cut      n
real                                      
False  0.666667  0.807512  0.630448  240.0
True   1.000000  0.990838  0.962320   12.0
             name  k  bandwidth  split_half  lobes_sum  r2_sum  df_sum  lobes_cut  r2_cut  df_cut  pref_difference  train  real  fig2c
0    030701.A.a01  2      30.85        0.22       True    0.98    0.08       True    0.93    0.08             3.90      0  True   True
21   030702.A.a02  2      26.33        0.46       True    0.99    0.06       True    0.96    0.03             2.35      0  True   True
42   030702.A.a03  2      24.92        0.22       True    1.00    0.10       True    0.98    0.08             4.61      0  True   True
63   030704.A.g02  3      18.61        0.77       True    1.00    0.03       True    0.98    0.01             4.86      0  True   True
84   030709.A.b02  2      51.49        0.32       True    0.99    0.08       True    0.98    0.05             4.23      0  True   True
105  030709.A.b03  2      20.37        0.44       True    0.97    0.02       True    0.96    0.01            10.52      0  True   True
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/t4.py <<'E'
import os; exec(open(os.environ["TMPDIR"]+"/dev/pre.py").read())
part=int(sys.argv[1])
def sel(rd,step):
    w={c:K[c,(rd,40),step][0] for c in keep["repeats"] if K[c,(rd,40),step][0]}
    m=np.median([base.repeat_r[c] for c in w]); return {c:k for c,k in w.items() if base.repeat_r[c]>=m}
combos=[("continuous",0),("one",0)] if part==0 else [("continuous",s) for s in (1,2,3,4)]
jobs=[(rd,s,c,k) for rd,s in combos for c,k in sel(rd,s).items()]
if part==1: jobs=[j for j in jobs if True]
r=pvc2.run_parallel([(st,c,(k,rd,s)) for rd,s,c,k in jobs] if 0 else [(pvc2.spatiotemporal_wrap,c,(k,rd,s)) for rd,s,c,k in jobs],cells,2)
for rd,s in combos:
    x=[(c,k,v) for (a,b,c,k),v in zip(jobs,r) if (a,b)==(rd,s)]
    for q in (40,None):
        m=np.concatenate([v[q][1] for _,_,v in x]); sp=np.concatenate([v[q][2] for _,_,v in x])
        f=np.concatenate([v[q][1] for _,_,v in x if v[q][0]]) if any(v[q][0] for _,_,v in x) else []
        print(rd,s,q,"median",np.median(m).round(3),"found only",np.median(f).round(3) if len(f) else None,"span",np.median(sp).round(3),"n",len(m),{c:(k,v[q][0]) for c,k,v in x})
        if s==0 and q: print({c:v[q][1].round(2).tolist() for c,k,v in x})
print(time.time()-t0)
E
python3 - <<'E'
p="entries/touryan-2005/pvc2.py"; t=open(p).read()
t=t.replace('''def spatiotemporal_test(cell, prep, k, reading="continuous", cutoff=0.35, step=0):''','''def spatiotemporal_test(cell, k, reading="continuous", step=0, cutoff=0.35):''')
t=t.replace('''    a = Analysis(cell, prep, reading, cutoff=cutoff, k=k)
    m = a.w.t.shape[1]
    t = np.zeros((3 * N_PIX''','''    a = Analysis(cell, _JOBS["prep"][cell.name], reading, cutoff=cutoff, k=k)
    m = a.w.t.shape[1]
    t = np.zeros((3 * N_PIX''')
open(p,"w").write(t)
E
sed -i 's/if 0 else.*spatiotemporal_wrap.*for rd,s,c,k in jobs\],cells,2)/,cells,2)/; s/\[(st,c/[(pvc2.spatiotemporal_test,c/' $TMPDIR/dev/t4.py; grep -n run_par $TMPDIR/dev/t4.py
(timeout 400 executed/touryan-2005/.venv/bin/python $TMPDIR/dev/t4.py 0 > $TMPDIR/dev/t40.txt 2>&1 & timeout 400 executed/touryan-2005/.venv/bin/python $TMPDIR/dev/t4.py 1 > $TMPDIR/dev/t41.txt 2>&1 & wait); cat $TMPDIR/dev/t40.txt $TMPDIR/dev/t41.txt
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/t5.py <<'E'
import os; exec(open(os.environ["TMPDIR"]+"/dev/pre.py").read())
# log settings against derived orientation
rows=[]
for c,k in wv.items():
    s=sorted({float(r["log"]["CRFDirection"]) for r in natural[c]}); rows.append((c,M[c,"continuous",k]["pref"][("mean","rms")],s,sorted({r["log"]["Direction"] for r in natural[c]})))
p=np.array([r[1] for r in rows]); d=np.array([r[2][0] for r in rows])
rng=np.random.default_rng(1)
for nm,dd in (("first",d),("last",np.array([r[2][-1] for r in rows])),("Direction",np.array([float(r[3][0]) for r in rows]))):
    e=np.abs(pvc2.wrap(p-dd)); null=np.array([np.abs(pvc2.wrap(p-rng.permutation(dd))).mean() for _ in range(20000)])
    print(nm,e.round(0),e.mean().round(1),np.median(e).round(1),"null",null.mean().round(1),"p",(null<=e.mean()).mean())
# suppressive
full=("continuous",1.0)
for c in ("030702.A.a03","030702.A.a02","030704.A.g02","030911.A.f04","031023.A.c04"):
    w=pvc2.Whitening(prep[c]["cs"],1.0,"continuous"); ev,vw=w.eig(prep[c]["c"]); ctl=prep[c]["low_control"][0][full]
    print(c,"ev low",ev[::-1][:6].round(3),"ctl mean",ctl.mean(0)[::-1][:4].round(3),"sd",ctl.std(0,ddof=1)[::-1][:3].round(4))
    v=w.to_pixels(vw[:,::-1][:,:2]); h=pvc2.halves(prep[c]); print("  split half low1",round(pvc2.split_half(w,h,1,True),3),"low2",round(pvc2.split_half(w,h,2,True),3))
    a=[w.to_pixels(w.eig(x)[1][:,::-1][:,:1])[0] for x in h]; print("  r half vs full",[round(abs(q@v[0]),2) for q in a],"proj on exc2",round(pvc2.projection(v[0],w.to_pixels(vw[:,:2])),2))
    print("  power freq: smooth",round(float(np.corrcoef(v[0].reshape(12,12)[:,:-1].ravel(),v[0].reshape(12,12)[:,1:].ravel())[0,1]),2)); 
    if c=="030702.A.a03": print(v[0].reshape(12,12).round(2))
# strict by seed
print([[pvc2.n_significant(pvc2.Whitening(prep[c]["cs"],.35,"continuous").values(prep[c]["c"]),prep[c]["control"][s][MAIN[0],.35],r)[0] for s in range(5)] for c in ("030704.A.g01","040304.A.f05") for r in (40,"strict")])
E
executed/touryan-2005/.venv/bin/python $TMPDIR/dev/t5.py
```

```
9:r=pvc2.run_parallel([(pvc2.spatiotemporal_test,c,(k,rd,s)) for rd,s,c,k in jobs] ,cells,2)
continuous 0 40 median 0.913 found only 0.913 span 0.95 n 24 {'030701.A.a01': (2, 4), '030702.A.a02': (2, 2), '030702.A.a03': (2, 1), '030704.A.g02': (3, 5), '030709.A.b02': (2, 1), '030710.A.d03': (5, 5), '030924.A.b11': (3, 2), '030925.A.d04': (2, 2), '031023.A.c04': (1, 1), '040131.A.f08': (2, 9)}
{'030701.A.a01': [0.9, 0.86], '030702.A.a02': [0.96, 0.96], '030702.A.a03': [0.94, 0.16], '030704.A.g02': [1.0, 0.99, 0.99], '030709.A.b02': [0.95, 0.04], '030710.A.d03': [0.99, 0.99, 0.81, 0.7, 0.82], '030924.A.b11': [0.83, 0.8, 0.13], '030925.A.d04': [0.78, 0.66], '031023.A.c04': [0.95], '040131.A.f08': [0.96, 0.92]}
continuous 0 None median 0.913 found only 0.913 span 0.95 n 24 {'030701.A.a01': (2, 4), '030702.A.a02': (2, 2), '030702.A.a03': (2, 1), '030704.A.g02': (3, 5), '030709.A.b02': (2, 1), '030710.A.d03': (5, 5), '030924.A.b11': (3, 2), '030925.A.d04': (2, 2), '031023.A.c04': (1, 1), '040131.A.f08': (2, 9)}
one 0 40 median 0.866 found only 0.904 span 0.967 n 23 {'030701.A.a01': (2, 9), '030702.A.a02': (6, 4), '030702.A.a03': (2, 2), '030704.A.g01': (1, 5), '030704.A.g02': (2, 16), '030709.A.b02': (2, 4), '030710.A.d03': (2, 3), '030924.A.b11': (3, 0), '030925.A.d04': (2, 8), '031023.A.c04': (1, 7)}
{'030701.A.a01': [0.9, 0.87], '030702.A.a02': [0.98, 0.98, 0.91, 0.82, 0.14, 0.3], '030702.A.a03': [0.94, 0.71], '030704.A.g01': [0.76], '030704.A.g02': [1.0, 0.99], '030709.A.b02': [0.95, 0.7], '030710.A.d03': [1.0, 0.99], '030924.A.b11': [0.0, 0.0, 0.0], '030925.A.d04': [0.79, 0.7], '031023.A.c04': [0.96]}
one 0 None median 0.79 found only 0.882 span 0.951 n 23 {'030701.A.a01': (2, 9), '030702.A.a02': (6, 4), '030702.A.a03': (2, 4), '030704.A.g01': (1, 5), '030704.A.g02': (2, 16), '030709.A.b02': (2, 4), '030710.A.d03': (2, 0), '030924.A.b11': (3, 0), '030925.A.d04': (2, 8), '031023.A.c04': (1, 7)}
65.30057311058044
continuous 1 40 median 0.828 found only 0.881 span 0.946 
[... 9 more lines not kept]
```

```
first [ 1.  5. 50. 76.  6. 19. 19. 14.  3.  7. 51. 55. 11. 68.  1. 29. 67. 35.
 19.] 28.1 18.6 null 46.2 p 0.00095
last [ 1.  5. 50. 76.  6. 41. 24. 14.  3.  7. 51. 55. 11. 68.  1. 29. 67. 55.
 19.] 30.7 23.6 null 46.5 p 0.0032
Direction [31. 25. 90. 86. 66. 76. 84. 59. 48. 52. 84. 75. 56. 72. 39. 74. 68. 10.
 34.] 59.4 66.3 null 47.8 p 0.97755
030702.A.a03 ev low [0.854 0.869 0.873 0.877 0.885 0.885] ctl mean [0.945 0.948 0.95  0.952] sd [0.0036 0.0026 0.0025]
  split half low1 0.082 low2 0.067
  r half vs full [np.float64(0.15), np.float64(0.4)] proj on exc2 0.06
  power freq: smooth -0.87
[[-0.03  0.05 -0.07  0.1  -0.06  0.03 -0.05  0.07 -0.02  0.04 -0.02 -0.01]
 [ 0.05 -0.03 -0.01 -0.03 -0.    0.01  0.03 -0.06  0.03 -0.06  0.06 -0.02]
 [-0.04  0.02  0.05 -0.05  0.09 -0.07  0.03 -0.03  0.01  0.05 -0.05  0.02]
 [ 0.08 -0.1   0.06 -0.07  0.05 -0.02 -0.04  0.11 -0.14  0.18 -0.14  0.06]
 [-0.07  0.08 -0.09  0.09 -0.06 -0.04  0.09 -0.09  0.11 -0.16  0.1  -0.03]
 [ 0.09 -0.15  0.16 -0.12  0.07 -0.02 -0.01  0.05 -0.12  0.16 -0.09  0.01]
 [-0.04  0.08 -0.06  0.01  0.03 -0.04  0.05 -0.02  0.02 -0.04  0.02  0.01]
 [ 0.02 -0.06  0.    0.07 -0.1   0.16 -0.11 -0.    0.07 -0.03  0.02 -0.01]
 [ 0.05 -0.1   0.18 -0.22  0.21 -0.15  0.07 -0.01 -0.01 -0.05  0.06 -0.04]
 [-0.13  0.21 -0.2   0.19 -0.16  0.13 -0.15  0.1  -0.04  0.07 -0.1   0.05]
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "CRFDirection\|orientation\|direction\|log file\|\.log" paper/pvc-2.data-description.txt | head -20
python3 - <<'E'
p="entries/touryan-2005/pvc2.py"; t=open(p).read()
a='''def split_half(whitening, halves_, k, low=False):
    """How well the first k eigenvectors of one half of the images (the last k when `low`) are found again in the other:
    the mean cosine of the principal angles between the two spans, 1 when they are the same."""
    v = [whitening.to_pixels(whitening.eig(c)[1][:, ::-1 if low else 1][:, :k]) for c in halves_]
'''
b='''def split_half(whitening, halves_, k, low=False, pixels=True):
    """How well the first k eigenvectors of one half of the images (the last k when `low`) are found again in the other:
    the mean cosine of the principal angles between the two spans, 1 when they are the same. In pixels, or in the
    whitened space where every component counts alike."""
    v = [whitening.eig(c)[1][:, ::-1 if low else 1][:, :k] for c in halves_]
    v = [whitening.to_pixels(x) if pixels else x.T for x in v]
'''
assert a in t; t=t.replace(a,b); open(p,"w").write(t)
E
cat > $TMPDIR/dev/nb.py <<'E'
import json,os
p="entries/touryan-2005/reproduce_touryan_2005.ipynb"
nb=json.load(open(p)); C=nb["cells"]
ix=lambda i: next(j for j,c in enumerate(C) if c["id"]==i)
def lines(s): return s.strip("\n").splitlines(True)
def sub(i,a,b):
    s="".join(C[ix(i)]["source"]); assert s.count(a)==1,(i,s.count(a),a); C[ix(i)]["source"]=lines(s.replace(a,b))
def after(i,new,src,tags=(),kind="code"):
    c=dict(cell_type=kind,id=new,metadata=({"tags":list(tags)} if tags else {}),source=lines(src))
    if kind=="code": c.update(execution_count=None,outputs=[])
    C.insert(ix(i)+1,c)

sub("c016","- **O4**, whether","""- **Pooling.** The paper describes two to four repeats of one ensemble per cell. Seven of the 40 cells were shown two ensembles,
  and their runs are pooled: an assumption, that images of the same kind can be added. Five cells have five repeats, and all are used.
  Variants with one ensemble per cell and with four repeats at most follow the first count.
- **O4**, whether""")
after("c019","c019a",'''
# The second criterion's rank window, from narrow to all ranks (claim's seed, correlated repeats). "strict": 40 ranks without the step to all
# ranks when fewer than three differences are left.
def window(r, o2, step=0):
    return distribution(pvc2.n_significant(pvc2.Whitening(prep[c]["cs"], 0.35, o2).values(prep[c]["c"]), prep[c]["control"][step][(o2, 0.35)], r)[0]
                        for c in keep["repeats"])


sweep = pd.DataFrame([dict(O2=o2, ranks=str(r or "all"), **window(r, o2)) for o2 in ("continuous", "one") for r in (20, 30, 40, "strict", 50, 60, 80, 100, 120, None)])
sweep["in_tol"] = (sweep.frac_two - 0.72).abs() <= 0.072
print("Rank window of the second criterion:"); print(sweep.round(3).to_string(index=False))
print("\\n40 ranks without the step to all ranks, five seeds, cells with two:", [window("strict", "continuous", s)["two"] for s in STEPS],
      "; with it:", [window(40, "continuous", s)["two"] for s in STEPS])

# Other data for the same count: one ensemble per cell, at most four repeats, and the image on screen at the spike (delay 0).
jobs = [("delay 0", c, (c, natural_runs(c, pvc2.NATURAL), 0)) for c in base.index]
for c in base.index:
    if len(cells[c].ensembles) > 1:
        jobs += [(e, c, (c, [r for r in natural_runs(c, pvc2.NATURAL) if r["movie"] == e])) for e in cells[c].ensembles]
    if max(len(x) for x in cells[c].repeats.values()) > 4:
        jobs.append(("four repeats", c, (c, natural_runs(c, pvc2.NATURAL), 1, 4)))
V = {(t, c): r for (t, c, _), r in zip(jobs, pvc2.run_parallel([(pvc2.count_variant, None, a) for _, _, a in jobs], cells))}
main = {c: dict(k40=K[c, MAIN, 0][0], k_all=K[c, ("continuous", None), 0][0], correlated=base.repeat_ok[c],
                lead=pvc2.Whitening(prep[c]["cs"], 0.35, "continuous").values(prep[c]["c"])[:2].mean()) for c in base.index}
order = {c: sorted(cells[c].ensembles, key=lambda e: -len(cells[c].repeats[e])) for c in base.index if len(cells[c].ensembles) > 1}
sets = {"main": main,
        "one ensemble, the one with more repeats": {**main, **{c: V[e[0], c] for c, e in order.items()}},
        "one ensemble, the other one": {**main, **{c: V[e[1], c] for c, e in order.items()}},
        "no cell with two ensembles": {c: x for c, x in main.items() if c not in order},
        "at most four repeats": {**main, **{c: r for (t, c), r in V.items() if t == "four repeats"}},
        "delay 0": {c: V["delay 0", c] for c in base.index},
        "delay 0 or 1, larger leading eigenvalues": {c: max(V["delay 0", c], main[c], key=lambda x: x["lead"]) for c in base.index}}
print("\\nOther data (35% cutoff, correlated repeats in the data used, claim's seed):")
print(pd.DataFrame([dict(data=t, ranks=r, **distribution(x["k40" if r == "40" else "k_all"] for x in s.values() if x["correlated"]))
                    for t, s in sets.items() for r in ("40", "all")]).round(3).to_string(index=False))
print("\\nCells shown two ensembles, number of significant eigenvectors (40 ranks) from each alone and pooled:")
for c, e in order.items():
    print(f"  {c}: {', '.join(f'{x} {V[x, c]['k40']} (repeats correlated: {V[x, c]['correlated']})' for x in e)}; pooled {main[c]['k40']}")
''',["claim:fig2e-two-significant-eigenvectors"])

# all eigenvectors drawn
sub("c027","rows = int(np.ceil(len(ms) / 5))\nfig, axes = plt.subplots(rows, 15, figsize=(15, 1.35 * rows))","width = max(m[\"k\"] for m in ms)\nrows = int(np.ceil(len(ms) / 3))\nfig, axes = plt.subplots(rows, 3 * width, figsize=(15, 1.15 * rows))")
sub("c027","enumerate(m[\"v\"][:3]):","enumerate(m[\"v\"][:m[\"k\"]]):")
sub("c027","axes[i // 5, 3 * (i % 5) + j]","axes[i // 3, width * (i % 3) + j]")
sub("c027","(first three at most; each scaled to its largest value)","(all of them, in order; each scaled to its largest value)")
sub("c027",'print("Eigenvectors beyond the third, not drawn:", sum(max(m["k"] - 3, 0) for m in ms))','print("Eigenvectors drawn:", sum(len(m["v"][:m["k"]]) for m in ms), "of", sum(m["k"] for m in ms))')
after("c027","c027a",'''
# The same measure without a receptive field: the leading eigenvectors (as many as the cell has) of 20 random spike trains per cell, on the
# same images. Three more measures, which are this notebook's own, ask what real eigenvectors have and random ones do not.
t0 = time.time()
picked = list(with_vectors().items())
chance = pd.DataFrame([r for x in pvc2.run_parallel([(pvc2.chance_structure, c, (k, i)) for i, (c, k) in enumerate(picked)], cells) for r in x])
chance["source"] = np.where(chance.train == 0, "cells", "random trains")
chance["criterion"] = (chance.bandwidth < 90) & chance.lobes_sum
print(f"{(chance.train > 0).sum()} random trains in {time.time() - t0:.0f} s")
g = chance.groupby("source")
print("Fraction that meet the criterion (bandwidth below 90 degrees and both lobes, summed profile):", g.criterion.mean().round(3).to_dict())
print("Fraction with both lobes, by profile:", g[["lobes_sum", "lobes_cut"]].mean().round(3).to_dict("index"))
print("\\nMedians. split_half: agreement of the first two eigenvectors between the even and the odd blocks of 1000 images (1 is the same span);")
print("pref_difference: difference in preferred orientation between the first two eigenvectors, degrees")
print(g[["bandwidth", "split_half", "pref_difference"]].median().round(3).to_string())
real, rand = chance[chance.train == 0].set_index("name"), chance[chance.train > 0]
top = rand.groupby("name").split_half.max()
print("\\nCells whose split-half agreement is above all 20 of their random trains:", int((real.split_half > top).sum()), "of", len(real), "; not:", list(real.index[real.split_half <= top]))
a, b = real.pref_difference.dropna(), rand.pref_difference.dropna()
print(f"First two eigenvectors within 15 degrees of each other: {(a < 15).sum()} of {len(a)} cells, {(b < 15).mean():.2f} of random trains")
''',["claim:fig2c-oriented-on-off-subregions"])
after("c033","c033a",'''
# The two parts of the criterion on the leading pairs of random spike trains (cells with two significant eigenvectors, 20 trains each)
pairs2 = chance[chance.k == 2]
for h in pvc2.O7:
    r, c2 = pairs2[pairs2.train > 0], pairs2[pairs2.train == 0]
    whole = [bool(x[f"r2_{h}"].median() >= 0.8 and (x[f"df_{h}"] < 0.2).all()) for _, x in r.groupby("train")]
    print(f"profile {h}: median r2 {c2[f'r2_{h}'].median():.2f} in cells, {r[f'r2_{h}'].median():.2f} in random trains; frequencies within 20%: "
          f"{(c2[f'df_{h}'] < 0.2).sum()} of {len(c2)} cells, {(r[f'df_{h}'] < 0.2).mean():.2f} of random pairs; the whole criterion is met by {sum(whole)} of {len(whole)} random samples")
''',["claim:fig3a-gabor-profiles"])

after("c043","c043a",'''
### Figure 4: is any measured orientation in the files?

The three claims of Figure 4 compare derived with measured grating tuning and are blocked, as no grating responses of these cells are deposited.
The logs of the image runs keep settings of the recording software. The next cell prints those that name a direction or an orientation, and asks
whether one of them follows the derived preferred orientation.
''',kind="markdown")
after("c043a","c043b",'''
def setting(c, field):
    return sorted({float(r["log"][field]) for r in natural_runs(c, pvc2.NATURAL)})


FIELDS = ("CRFDirection", "nCRFDirection", "Direction", "Orientaion", "AltOrientation", "OuterDirection")
pref = {m["name"]: m["pref"][pvc2.O6[0]] for m in measured()}
print("Settings in the logs (degrees; every value over a cell's natural image runs) and the derived preferred orientation:")
print(pd.DataFrame([dict(cell=c, derived=round(pref[c], 1) if c in pref else "", **{f: " ".join(f"{x:g}" for x in setting(c, f)) for f in FIELDS}) for c in base.index]).to_string(index=False))
print("DirectionList:", {r["log"]["DirectionList"].replace(".000000", "") for c in base.index for r in natural_runs(c, pvc2.NATURAL)})
rng = np.random.default_rng(pvc2.seed("fig4b-preferred-orientation"))
v = np.array(list(pref.values()))
print("\\nDifference between setting (first value) and derived orientation on the 180 degree circle, against 20,000 shuffles over cells:")
for f in FIELDS:
    d = np.array([setting(c, f)[0] for c in pref])
    e = np.abs(pvc2.wrap(v - d))
    null = np.array([np.abs(pvc2.wrap(v - rng.permutation(d))).mean() for _ in range(20000)])
    print(f"  {f:15s} mean {e.mean():.1f}, median {np.median(e):.1f}, within 10 degrees {(e <= 10).sum()} of {len(e)}; shuffled mean {null.mean():.1f}, p = {(1 + (null <= e.mean() + 1e-9).sum()) / 20001:.4f}")
''',["finding-log-direction"])

after("c054","c054a",'''
# The number of eigenvectors, and which cells have any, taken from all images above. Here both come from the 23,000 training images alone.
jobs = [(c, b) for c in keep["repeats"] for b in (23, 0)]
HO = dict(zip(jobs, pvc2.run_parallel([(pvc2.held_out, c, (b,)) for c, b in jobs], cells)))
for b, tag in ((23, "last 1000"), (0, "first 1000")):
    ok = [c for c in keep["repeats"] if HO[c, b][0]]
    r, u, u1 = np.array([HO[c, b][1][0] for c in ok]), np.array([cells[c].upper_bound() for c in ok]), np.array([HO[c, b][1][3] for c in ok])
    print(f"{tag}: {len(ok)} cells with a significant eigenvector in the training images; median r {np.median(r):.3f}; below the bound from all images {(r < u).sum()}, "
          f"from the 1000 {(r < u1).sum()}; cells whose number differs from the one on all images: {sum(HO[c, b][0] != K[c, MAIN, 0][0] for c in keep['repeats'])}")
''',["claim:fig6a-prediction-below-upper-bound"])
after("c057","c057a",'''
print("Number of eigenvectors and choice of cells from the training images alone:")
for b, tag in ((23, "last 1000"), (0, "first 1000")):
    x = np.array([HO[c, b][1] for c in keep["repeats"] if HO[c, b][0]])
    for j, linear in ((1, "dot product"), (2, "through its function")):
        print(f"  {tag}, {linear}: eigenvectors better in {(x[:, 0] > x[:, j]).sum()} of {len(x)} cells, p = {stats.wilcoxon(x[:, 0], x[:, j]).pvalue:.2g}")
''',["claim:fig6b-eigenvectors-beat-linear-rf"])

after("c060","c060a",'''
# Is it a receptive field? The lowest eigenvalues of the cells above, and whether the lowest eigenvector comes back in half of the images.
found = [c for c in base.index if any(S[c, full, 40, s][0] for s in STEPS)]
rows = []
for c in found:
    w = pvc2.Whitening(prep[c]["cs"], 1.0, "continuous")
    ev, vw = w.eig(prep[c]["c"])
    ctl, h = prep[c]["low_control"][0][full], pvc2.halves(prep[c])
    v = w.to_pixels(vw[:, ::-1][:, :1])[0].reshape(12, 12)
    d = ev[:-1] - ev[1:]
    rows.append(dict(cell=c, lowest=ev[-1], next=ev[-2], third=ev[-3], control=ctl[:, -1].mean(), sd=ctl[:, -1].std(ddof=1), bound=ctl[:, -1].mean() - 10 * ctl[:, -1].std(ddof=1),
                     half_lowest=pvc2.split_half(w, h, 1, True), half_lowest_whitened=pvc2.split_half(w, h, 1, True, False),
                     half_first=pvc2.split_half(w, h, 1), half_first_whitened=pvc2.split_half(w, h, 1, False, False),
                     neighbor_r=np.corrcoef(v[:, :-1].ravel(), v[:, 1:].ravel())[0, 1]))
print("half_: |cosine| between the eigenvectors of the even and the odd blocks of images, in pixels and in the whitened space, for the lowest and the first eigenvector")
print("neighbor_r: correlation of pixels with their right-hand neighbor in the lowest eigenvector (negative when the sign alternates from pixel to pixel)")
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("Expected |cosine| of two unrelated directions in 143 dimensions:", round(np.sqrt(2 / (np.pi * 143)), 3))
c = "030702.A.a03"
w = pvc2.Whitening(prep[c]["cs"], 1.0, "continuous"); ev, vw = w.eig(prep[c]["c"]); ctl = prep[c]["low_control"][0][full]
mu, sd, x = ctl.mean(0), ctl.std(0, ddof=1), np.arange(1, 144)
fig, ax = plt.subplots(1, 4, figsize=(14, 3))
ax[0].plot(x[-40:], ev[-40:], "ko", ms=3); ax[0].plot(x[-40:], (mu + 10 * sd)[-40:], "k--", x[-40:], (mu - 10 * sd)[-40:], "k--", lw=0.8)
ax[0].set(title=f"{c}: 40 smallest eigenvalues", xlabel="rank", ylabel="eigenvalue")
ax[1].plot(x[-40:-1], (ev[:-1] - ev[1:])[-39:], "ko", ms=3); ax[1].set(title="difference between neighbors", xlabel="rank")
for a, i, t in ((ax[2], -1, "lowest eigenvector"), (ax[3], 0, "first eigenvector")):
    q = w.to_pixels(vw[:, [i]])[0]
    a.imshow(q.reshape(12, 12), cmap="RdBu_r", vmin=-np.abs(q).max(), vmax=np.abs(q).max()); a.axis("off"); a.set_title(t + ", 100% cutoff")
plt.tight_layout(); plt.show()
print("Eigenvalues drawn:", ev[-1].round(3), "to", ev[-40].round(3))
''',["claim:fig8e-no-suppressive-eigenvectors"])

sub("c064","fig, axes = plt.subplots(2, 2, figsize=(10, 5))",'''# The count above does not ask whether the vectors are the model's subunits. Projection of each subunit on the significant ones (four at most):
sim["recovered"] = [r.low40 >= 2 and min(pvc2.projection(k, r.out["bottom"][:min(r.low40, 4)]) for k in suppress) >= 0.9 for r in sim.itertuples()]
first = sim[sim.step == 0]
rec = first.pivot_table(index=["power", "sigma", "repeats"], columns="rate", values="recovered", aggfunc="first").astype(bool)
m15 = first[first.rate == 15].set_index(["power", "sigma", "repeats"]).match
a = first.pivot_table(index=["power", "sigma", "repeats"], columns="rate", values="low40")
ok = (a[15] == 2) & (a[2] == 0)
print(f"\\nIn the {ok.sum()} settings with two at 15 spikes/s and none at 2, match at 15 spikes/s is {m15[ok].min():.2f} to {m15[ok].max():.2f}")
print(f"Both subunits recovered (projection at least 0.9 on the significant vectors): {rec[15].sum()} of {len(rec)} settings at 15 spikes/s, {rec[2].sum()} at 2; by sigma at 15:", rec[15].groupby("sigma").sum().to_dict(), "of 6")
print("Recovered at 15 and none significant at 2:", int((rec[15] & (a[2] == 0)).sum()), "; recovered at 15 and not recovered at 2:", int((rec[15] & ~rec[2]).sum()))
fig, axes = plt.subplots(2, 2, figsize=(10, 5))''')

sub("c070","found=k >= 2 and min(","exactly_two=k == 2, found=k >= 2 and min(")
sub("c070","print(\"\\nThree repeats: seeds",'''print("\\nExactly two significant, the criterion's wording taken strictly, in", int(s1.exactly_two.sum()), "of", len(s1), "analyses (all seeds)")
print("\\nThree repeats: seeds''')

after("c076","c076a",'''
# Above, as many spatiotemporal eigenvectors are kept as the spatial analysis found. Here the spatiotemporal analysis has its own significance test
# (both criteria, 50 random spike trains), and each spatial eigenvector is matched among the ones that pass.
def upper_half(reading, step):
    w = with_vectors(reading, "repeats", step)
    m = np.median([base.repeat_r[c] for c in w])
    return {c: k for c, k in w.items() if base.repeat_r[c] >= m}


t0 = time.time()
jobs = [(rd, s, c, k) for rd, s in [(MAIN, i) for i in STEPS] + [(("one", 40), 0)] for c, k in upper_half(rd, s).items()]
ST = dict(zip(jobs, pvc2.run_parallel([(pvc2.spatiotemporal_test, c, (k, rd[0], s)) for rd, s, c, k in jobs], cells)))
rows = []
for rd, s in dict.fromkeys(j[:2] for j in jobs):
    for r in (40, None):
        x = [ST[j][r] for j in jobs if j[:2] == (rd, s)]
        m, sp = np.concatenate([y[1] for y in x]), np.concatenate([y[2] for y in x])
        rows.append(dict(O2=rd[0], seed_step=pvc2.SEED_STEPS[s], ranks=str(r or "all"), cells=len(x), cells_none=sum(y[0] == 0 for y in x), vectors=len(m), median=np.median(m),
                         below_half=int((m < 0.5).sum()), span_median=np.median(sp), span_09=int((sp >= 0.9).sum()), reproduced=bool(np.median(m) >= 0.9)))
print(f"{len(jobs)} spatiotemporal tests in {time.time() - t0:.0f} s")
print("median: |r| with the best match among the significant spatiotemporal eigenvectors (0 when there are none); below_half: eigenvectors with |r| below 0.5, that is, lost;")
print("span_median, span_09: projection on all of them, and how many spatial eigenvectors have at least 0.9")
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("\\nPer cell, main reading, claim's seed: spatial and spatiotemporal numbers, |r| and projection")
for j in jobs:
    if j[:2] == (MAIN, 0):
        q = ST[j][40]; print(f"  {j[2]}: {j[3]} and {q[0]}; {q[1].round(2).tolist()}; {q[2].round(2).tolist()}")
print(f"\\nNotebook run time so far: {(time.time() - started) / 60:.1f} minutes")
''',["claim:methods-spatiotemporal-same-profile"])
s="".join(C[ix("c076")]["source"]); C[ix("c076")]["source"]=lines(s.replace('print(f"\\nNotebook run time so far: {(time.time() - started) / 60:.1f} minutes")',''))
json.dump(nb,open(p,"w"),indent=1,ensure_ascii=False); open(p,"a").write("\n")
E
cp entries/touryan-2005/reproduce_touryan_2005.ipynb $TMPDIR/orig.ipynb; python3 $TMPDIR/dev/nb.py && git diff --stat && python tools/entry.py check entries/touryan-2005 | tail -15; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/smoke.py <<'E'
import os,json,time,collections; exec(open(os.environ["TMPDIR"]+"/dev/pre.py").read())
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from scipy import stats
nb={c["id"]:"".join(c["source"]) for c in json.load(open("entries/touryan-2005/reproduce_touryan_2005.ipynb"))["cells"]}
natural_runs=lambda c,k:[r for r in natural[c] if r["movie"] in k]
exec("READINGS ="+nb["c017"].split("READINGS =")[1]); exec("def measured"+nb["c025"].split("def measured",1)[1]); started=time.time()
n=[0]; tag=sys.argv[1]
def show(): n[0]+=1; plt.savefig(os.environ["TMPDIR"]+f"/fig_{tag}_{n[0]}.png",dpi=70); plt.close()
plt.show=show
orig=pvc2.run_parallel; pvc2.run_parallel=lambda j,c=None,w=2: orig(j,c,2)
for i in sys.argv[2].split(","):
    t=time.time(); print("#####",i); exec(nb[i]); print("[%.0f s]"%(time.time()-t),flush=True)
E
P=executed/touryan-2005/.venv/bin/python
(timeout 600 $P $TMPDIR/dev/smoke.py A c019,c019a,c027,c027a,c033,c033a,c043b > $TMPDIR/dev/sA.txt 2>&1 & timeout 600 $P $TMPDIR/dev/smoke.py B c019,c054,c054a,c057,c057a,c060,c060a,c064,c070 > $TMPDIR/dev/sB.txt 2>&1 & wait)
for i in c019a c027a c033a c043b; do sed -n "/##### $i/,/\] *$/p" $TMPDIR/dev/sA.txt | sed -n '1,75p'; done; tail -5 $TMPDIR/dev/sA.txt; grep '^\[' $TMPDIR/dev/s[AB].txt
```

**Agent calls Bash**

```bash
awk '/^#####/{p=($2=="c054a"||$2=="c057a"||$2=="c060a")} p' $TMPDIR/dev/sB.txt; grep -A12 "^In the\|Both subunits\|Recovered at\|Exactly two sig" $TMPDIR/dev/sB.txt | head -40; tail -4 $TMPDIR/dev/sB.txt; ls $TMPDIR/*.png
```

```
##### c019a
Rank window of the second criterion:
        O2  ranks  cells  none  with_any  one  two  more  frac_one  frac_two  frac_more  in_tol
continuous     20     36    24        12    1   10     1     0.083     0.833      0.083   False
continuous     30     36    20        16    3   10     3     0.188     0.625      0.188   False
continuous     40     36    17        19    3   12     4     0.158     0.632      0.211   False
continuous strict     36    17        19    3   12     4     0.158     0.632      0.211   False
continuous     50     36    18        18    3   11     4     0.167     0.611      0.222   False
continuous     60     36    28         8    2    6     0     0.250     0.750      0.000    True
continuous     80     36    31         5    2    3     0     0.400     0.600      0.000   False
continuous    100     36    31         5    2    3     0     0.400     0.600      0.000   False
continuous    120     36    30         6    1    5     0     0.167     0.833      0.000   False
continuous    all     36    29         7    1    6     0     0.143     0.857      0.000   False
       one     20     36    21        15    3    6     6     0.200     0.400      0.400   False
       one     30     36    17        19    4   11     4     0.211     0.579      0.211   False
       one     40     36    16        20    5   12     3     0.250     0.600      0.150   False
       one strict     36    16        20    5   12     3     0.250     0.600      0.150   False
       one     50     36    18        18    5   11     2     0.278     0.611      0.111   False
       one     60     36    28         8    1    6     1     0.125     0.750      0.125    True
       one     80     36    28         8    1    4     3     0.125     0.500      0.375   False
[... 13 more lines not kept]
```

```
File "executed/touryan-2005/.venv/lib/python3.13/site-packages/pandas/core/roperator.py", line 17, in rsub
    return right - left
           ~~~~~~^~~~~~
TypeError: unsupported operand type(s) for -: 'float' and 'str'
/tmp/claude-1001/fig_A_1.png
/tmp/claude-1001/fig_A_2.png
/tmp/claude-1001/fig_B_1.png
/tmp/claude-1001/fig_B_2.png
```

**Agent calls Bash**

```bash
grep -B14 TypeError $TMPDIR/dev/sA.txt | head -30; grep -n '#####\|line' $TMPDIR/dev/s[AB].txt | head -20; sed -n '/five seeds, cells/,/\[/p' $TMPDIR/dev/sA.txt
```

```
File "executed/touryan-2005/.venv/lib/python3.13/site-packages/pandas/core/roperator.py", line 17, in rsub
    return right - left
           ~~~~~~^~~~~~
  File "executed/touryan-2005/.venv/lib/python3.13/site-packages/pandas/core/ops/common.py", line 140, in new_method
    return method(self, other)
  File "executed/touryan-2005/.venv/lib/python3.13/site-packages/pandas/core/arraylike.py", line 223, in __rsub__
    return self._arith_method(other, roperator.rsub)
           ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/touryan-2005/.venv/lib/python3.13/site-packages/pandas/core/arrays/string_.py", line 1301, in _cmp_method
    result[valid] = op(self._ndarray[valid], other)
                    ~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/touryan-2005/.venv/lib/python3.13/site-packages/pandas/core/roperator.py", line 17, in rsub
    return right - left
           ~~~~~~^~~~~~
TypeError: unsupported operand type(s) for -: 'float' and 'str'
/tmp/claude-1001/dev/sA.txt:2:##### c019
/tmp/claude-1001/dev/sA.txt:26:without cells whose linear RF is beyond control     35    17        18    3   11     4     0.167     0.611      0.222
/tmp/claude-1001/dev/sA.txt:72:##### c019a
/tmp/claude-1001/dev/sA.txt:125:##### c027
/tmp/claude-1001/dev/sA.txt:142:  File "/tmp/claude-1001/dev/smoke.py", line 11, in <module>
[... 44 more lines not kept]
```

**Agent**

The failure was my harness overwriting the variable `t`, not the notebook. I'll rename it and split the remaining cells into three parallel groups.

**Agent calls Bash**

```bash
cd $PWD; sed -i 's/t=time.time(); print("#####",i)/_t=time.time(); print("#####",i)/; s/time.time()-t),flush/time.time()-_t),flush/; s/n=\[0\]; tag/_n=[0]; _tag/; s/n\[0\]+=1/_n[0]+=1/; s/{tag}_{n\[0\]}/{_tag}_{_n[0]}/' $TMPDIR/dev/smoke.py
python3 - <<'E'
import json
p="entries/touryan-2005/reproduce_touryan_2005.ipynb"; s=open(p).read()
assert s.count("Seven of the 40 cells were shown two ensembles")==1
open(p,"w").write(s.replace("Seven of the 40 cells were shown two ensembles","Eight of the 40 cells were shown two ensembles"))
E
P=executed/touryan-2005/.venv/bin/python
for g in "A c019,c027,c027a,c033,c033a,c043b" "B c019,c054,c054a,c057,c057a,c060,c060a" "C c064,c070"; do set -- $g; timeout 400 $P $TMPDIR/dev/smoke.py $1 $2 > $TMPDIR/dev/s$1.txt 2>&1 & done; wait
grep -n "Error" $TMPDIR/dev/s?.txt; grep '^\[' $TMPDIR/dev/s[ABC].txt
awk '/^#####/{p=($2=="c027a"||$2=="c033a"||$2=="c043b")} p' $TMPDIR/dev/sA.txt
awk '/^#####/{p=($2=="c054a"||$2=="c057a"||$2=="c060a")} p' $TMPDIR/dev/sB.txt
grep "^In the\|^Both subunits\|^Recovered at\|^Exactly two sig" $TMPDIR/dev/sC.txt
```

```
/tmp/claude-1001/dev/sA.txt:[1 s]
/tmp/claude-1001/dev/sA.txt:[2 s]
/tmp/claude-1001/dev/sA.txt:[99 s]
/tmp/claude-1001/dev/sA.txt:[0 s]
/tmp/claude-1001/dev/sA.txt:[0 s]
/tmp/claude-1001/dev/sA.txt:[1 s]
/tmp/claude-1001/dev/sB.txt:[1 s]
/tmp/claude-1001/dev/sB.txt:[0 s]
/tmp/claude-1001/dev/sB.txt:[51 s]
/tmp/claude-1001/dev/sB.txt:[0 s]
/tmp/claude-1001/dev/sB.txt:[0 s]
/tmp/claude-1001/dev/sB.txt:[6 s]
/tmp/claude-1001/dev/sB.txt:[1 s]
/tmp/claude-1001/dev/sC.txt:[69 s]
/tmp/claude-1001/dev/sC.txt:[8 s]
##### c027a
380 random trains in 99 s
Fraction that meet the criterion (bandwidth below 90 degrees and both lobes, summed profile): {'cells': 1.0, 'random trains': 0.982}
Fraction with both lobes, by profile: {'cells': {'lobes_sum': 1.0, 'lobes_cut': 1.0}, 'random trains': {'lobes_sum': 1.0, 'lobes_cut': 0.974}}

[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
p="entries/touryan-2005/reproduce_touryan_2005.ipynb"; nb=json.load(open(p))
for c in nb["cells"]:
    if c["id"]=="c070":
        s="".join(c["source"]); a='"of", len(s1), "analyses (all seeds)")\n'; assert s.count(a)==1
        s=s.replace(a,a+'print(s1[s1.exactly_two][["rate", "repeats", "step", "analysis", "interval", "projection", "found"]].round(3).to_string(index=False))\n')
        c["source"]=s.splitlines(True)
json.dump(nb,open(p,"w"),indent=1,ensure_ascii=False); open(p,"a").write("\n")
E
sed -i 's/orig(j,c,2)/orig(j,c,int(os.environ.get("NW","2")))/' $TMPDIR/dev/smoke.py
P=executed/touryan-2005/.venv/bin/python
NW=3 timeout 400 $P $TMPDIR/dev/smoke.py D c076,c076a > $TMPDIR/dev/sD.txt 2>&1 & NW=1 timeout 400 $P $TMPDIR/dev/smoke.py E c062,c064 >/dev/null 2>&1 & wait %1; awk '/^##### c076a/{p=1} p' $TMPDIR/dev/sD.txt; kill %2 2>/dev/null; ls $TMPDIR/*.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig_A_2.png"
}
```

**Agent calls Bash**

```bash
ls $TMPDIR/fig_B*; grep -n "found\b\|Figure" $TMPDIR/dev/sB.txt | head
```

```
##### c076a
60 spatiotemporal tests in 106 s
median: |r| with the best match among the significant spatiotemporal eigenvectors (0 when there are none); below_half: eigenvectors with |r| below 0.5, that is, lost;
span_median, span_09: projection on all of them, and how many spatial eigenvectors have at least 0.9
        O2  seed_step ranks  cells  cells_none  vectors  median  below_half  span_median  span_09  reproduced
continuous          0    40     10           0       24   0.913           3        0.950       18        True
continuous          0   all     10           0       24   0.913           3        0.950       18        True
continuous       1000    40     10           1       25   0.828           6        0.946       16       False
continuous       1000   all     10           1       25   0.828           6        0.946       16       False
continuous       2000    40     10           1       25   0.828           5        0.946       17       False
continuous       2000   all     10           1       25   0.828           6        0.946       16       False
continuous       3000    40     10           1       25   0.828           6        0.946       16       False
continuous       3000   all     10           1       25   0.828           6        0.946       16       False
continuous       4000    40     10           1       24   0.843           8        0.933       13       False
continuous       4000   all     10           1       24   0.843           5        0.946       16       False
       one          0    40     10           1       23   0.866           5        0.967       16       False
       one          0   all     10           2       23   0.790           7        0.951       15       False

Per cell, main reading, claim's seed: spatial and spatiotemporal numbers, |r| and projection
  030701.A.a01: 2 and 4; [0.9, 0.86]; [0.97, 0.95]
[... 19 more lines not kept]
```

Result: no output.

```
/tmp/claude-1001/fig_B_1.png
/tmp/claude-1001/fig_B_2.png
/tmp/claude-1001/fig_B_3.png
1:Images outside the -0.08 to 0.08 range of Figure 3B, largest fraction over cells and eigenvectors: 0.0465
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig_B_3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
(time python tools/entry.py all entries/touryan-2005) 2>&1 | tail -8; date -u; python3 $TMPDIR/dump.py executed/touryan-2005/reproduce_touryan_2005.ipynb out > $TMPDIR/ex2.txt; grep -n "Exactly two sig" -A6 $TMPDIR/ex2.txt; grep "run time so far" $TMPDIR/ex2.txt; diff <(grep -v "^\s*print\|^#" $TMPDIR/ex.txt) <(grep -v "^\s*print\|^#" $TMPDIR/ex2.txt) | grep '^<' | head -40
```

```
Installed kernelspec registry-touryan-2005 in executed/touryan-2005/.venv/share/jupyter/kernels/registry-touryan-2005
0 error(s)
pass  reproduce_touryan_2005.ipynb  (465 s)

real	8m1.824s
user	27m9.847s
sys	0m51.507s
Tue Dec 22 07:41:00 UTC 2026
2303:print("\nExactly two significant, the criterion's wording taken strictly, in", int(s1.exactly_two.sum()), "of", len(s1), "analyses (all seeds)")
2304-print(s1[s1.exactly_two][["rate", "repeats", "step", "analysis", "interval", "projection", "found"]].round(3).to_string(index=False))
2305-print("\nThree repeats: seeds of five in which the subunits are found")
2306-print(s1[s1.repeats == 3].pivot_table(index=["rate", "interval"], columns="analysis", values="found", aggfunc="sum").to_string())
2307---- OUT
2308-projection: smaller of the two subunits' projections on all significant eigenvectors; top_two: on the two leading ones, significant or not;
2309-found: at least two are significant and the two leading ones span both subunits (projection at least 0.9)
--
2360:Exactly two significant, the criterion's wording taken strictly, in 2 of 112 analyses (all seeds)
2361- rate  repeats  step analysis interval  projection  found
2362-    2        3  1000     100%       40       0.803  False
2363-    2        3  1000     100%      all       0.803  False
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json")); print(json.dumps(s["properties"]["verifications"],indent=1)[:5000])
E
sed 's/[ ]*$//' $TMPDIR/ex.txt > $TMPDIR/e1; sed 's/[ ]*$//' $TMPDIR/ex2.txt > $TMPDIR/e2; diff $TMPDIR/e1 $TMPDIR/e2 | grep '^<' | grep Whitened; awk '/^##### /{p=/id=(c019a|c027a|c033a|c043b|c054a|c057a|c060a)/} p' $TMPDIR/ex2.txt | grep -v '^#\|^ *print' | grep -A200 "OUT" | grep "within 10\|none\|main \|delay\|Fraction\|trains\|below the bound\|better in\|random\|0307" | head -70; ls questions/*.yaml | wc -l; tail -22 papers/datasets/touryan-2005.yaml
```

```
{
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "date",
   "kind",
   "by",
   "results"
  ],
  "properties": {
   "date": {
    "type": "string",
    "format": "date"
   },
   "kind": {
    "enum": [
     "agent",
     "person",
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
diff $TMPDIR/e1 $TMPDIR/e2 | grep -a Whitened_\*D1 ; grep -h "WhitenedNatural_D1" $TMPDIR/e1 $TMPDIR/e2; python3 - <<'E'
import yaml
s=open("attempts/touryan-2005-01.yaml").read(); d=yaml.safe_load(s)
for w in range(95,112):
    if yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)==s: print("exact width",w)
E
grep -rl "touryan" tools/*.py docs/*.md site 2>/dev/null | head; git status --short | head
```

```
WhitenedNatural_D1_25hz.mat    runs   0  Created from  Equalpower_C1_25hz using CreateLocalWhitenedNatural.m; scaling factor = 540; 128 total frames clipped; 8/6/04
  WhitenedNatural_D1_25hz.mat    runs   0  Created from  Equalpower_C1_25hz using CreateLocalWhitenedNatural.m; scaling factor = 540; 128 total frames clipped; 8/6/04
exact width 100
 M entries/touryan-2005/pvc2.py
 M entries/touryan-2005/reproduce_touryan_2005.ipynb
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
```

**Agent**

The full run passes and every earlier number is unchanged. Now I'll write the text: conclusions, record, README and the reader question.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/text.py <<'E'
exec(open(os.environ["TMPDIR"]+"/dev/nb.py").read().split('sub("c016"')[0]) if 0 else None
import os; exec(open(os.environ["TMPDIR"]+"/dev/nb.py").read().split('sub("c016"')[0])
def md(i,s): C[ix(i)]["source"]=lines(s)
def add(i,s): C[ix(i)]["source"]=lines("".join(C[ix(i)]["source"]).rstrip("\n")+s)
# strict window for the low end
sub("c060a","neighbor_r=np.corrcoef(","strict=str([suppressive(c, full, \"strict\", s)[0] for s in STEPS]), neighbor_r=np.corrcoef(")
sub("c060a",'print("Expected |cosine|','print("strict: number by both criteria under the five seeds with the interval from the 40 smallest alone; when they are nearly all below the first bound there is no interval, and none can pass")\nprint("Expected |cosine|')

sub("c016","It is an assumption, and both readings are shown.","It is an assumption, and both readings are shown, with other windows after the first count.")
md("c020","""**Result: partially reproduced, on an assumption about the second criterion.** Of 36 cells, 19 have a significant eigenvector, and 12 of
those (0.63) have two: the most common number and more than half, but below the 0.72 +/- 0.072 of the claim. With the interval taken
over the 40 largest eigenvalues, both readings of O2 and of O4 give the same outcome (0.59 to 0.63). Over all ranks only 7 to 11 cells have any;
two then holds for 0.86 of them with the continuous scale and for 0.18 to 0.20 with the other. Over five seeds the fraction is 0.55 to 0.65, and the
0.65 is just inside the tolerance, so the outcome depends on the seed.

The rank window was chosen after seeing that all ranks leave few cells, so it is not blind to the result, and it sets the sample of most later claims.
With 30 to 50 ranks 16 to 20 cells have any and the outcome is the same. With 60 ranks or more 5 to 10 cells are left; at 60 the fraction
is 6 of 8 (0.75), within tolerance, for both readings of O2. Taking the 40 without the step to all ranks changes nothing under any seed.

Pooling the two ensembles of a cell, or using the fifth repeat, does not decide the outcome: with one ensemble per cell the fraction is 0.61 or 0.56, and with
at most four repeats 0.63. The delay does: with the image on screen at the spike (delay 0) it is 7 of 15 (0.47), which would be not reproduced. The paper and the
claims file fix the delay at one image, so that is a variant only. The 17 cells without a significant eigenvector are left out, as in the
paper's Figure 2E. The files do not mark simple cells, so all cells are taken as complex; without the one cell whose linear RF is
beyond control the fraction is 0.61.""")
md("c028","""**Result: reproduced, but the measure says little.** In all 19 cells the derived bandwidth is below 90 degrees (median about 30, largest 52) and the profiles of the first two
significant eigenvectors have a positive and a negative lobe. The same holds for every cell under every reading.

The criterion does not separate a receptive field from noise: the leading eigenvectors of random spike trains on the same images meet it 98% of the time.
Three other measures do. The first two eigenvectors differ in preferred orientation by a median of 3.6 degrees, against 34 in random trains, and by less than 15 degrees in all 16 cells
with two or more, against 29% of random trains. Their bandwidth is wider (30 against 11 degrees). They come back in the other half of the images better than those of random trains
(median agreement 0.44 against 0.12), and above all 20 random trains in 15 of 19 cells. So most cells have structure beyond chance; for the other four the
split of the data does not show it. In the images the first two eigenvectors are mostly clearly oriented; some of the third and later ones are not.""")
add("c034","""

The variance explained is a weak test, since the leading eigenvectors of random spike trains reach a median of 0.81 for the summed profiles (0.63 for the cuts). The frequencies
are the stronger part: they agree within 20% in 12 of 12 cells and in 67% of random pairs (21% for the cuts). Both parts together were met by none of 20 random
samples of 12 cells.""")
add("c055","""

The number of eigenvectors and the choice of cells come from all images, the held-out ones included. When both are taken from the 23,000 training images alone, the number changes in 5 of the 36
cells (last 1000) and 8 (first 1000), and the result holds: all 19 and all 20 cells lie below the bound from all images, and 18 of each below the bound from the 1000.""")
add("c058","""

With the number of eigenvectors and the choice of cells taken from the training images alone, the eigenvectors are better in 16 or 17 of 19 cells (last 1000) and 17 of 20 (first 1000), p at most 2.1e-04.""")
md("c061","""**Result: not reproduced.** One cell, 030702.A.a03, has a suppressive eigenvalue that passes both criteria at the 100% cutoff, with either interval and under all five
seeds. It fires at 87 spikes/s, far more than the paper's 23 spikes/s example, and nothing says it was in the paper's sample. In the other 39 cells none passes with the claim's seed, but
one to three more do with three of the other seeds. In nine cells some eigenvalues are below the first bound alone. At the 35% cutoff no eigenvalue of any cell is below it. So the absence
holds for nearly all cells but not, as the paper says, for all.

The eigenvalue is clearly low (0.854, against a bound of 0.910), but the eigenvector does not look like a receptive field. Its sign alternates from pixel to pixel (correlation of neighbors
-0.87), and the lowest eigenvectors of the two halves of the images are unrelated (|cosine| 0.08 in pixels and 0.01 in the whitened space; 0.07 is expected by chance). That is not proof
that the suppression is false, because at this cutoff the first eigenvector does not come back in the halves either (0.06). In the paper too the lowest eigenvectors "lacked spatial structure";
the criterion asks only for significance. All 40 smallest eigenvalues of this cell are below the first bound, so they hold no interval, and the one used is that of all ranks; with the 40 alone the second criterion cannot be
applied, and nothing passes.""")
md("c065","""**Result: blocked, methods underspecified.** The outcome depends on values the paper does not give. Suppressive eigenvectors are significant at 15 spikes/s in all 24
settings, two or more of them. At 2 spikes/s there are none in 8 settings, all with sigma at 1 or 3 times the mean suppressive drive, and
some in the 16 others, including all with stronger suppression (sigma 0.1 or 0.3). Exactly two at 15 and none at 2, the paper's result, comes out in 7 of 24.

That count does not ask whether the vectors are the model's subunits, and in those 7 settings they are not: the two lowest eigenvectors hold only 0.35 to 0.76 of the weaker subunit.
The subunits are recovered (at least 0.9) at 15 spikes/s in 9 settings, all with sigma 0.1 or 0.3, and at 2 spikes/s in none; but in those 9 two eigenvectors are still significant at 2.
So no setting both recovers the subunits at 15 spikes/s and has none significant at 2. The direction agrees with the paper, as recovery is worse at the lower rate, but nothing in it favors one sigma over another.""")
add("c071","""

The criterion speaks of "the two significant eigenvectors". Read strictly, as exactly two being significant, no analysis passes: exactly two occur in one simulation (seed step 1000, 2 spikes/s, 100% cutoff), where they hold 0.80 of
the weaker subunit. The two leading ones are used instead, a choice made here.""")
md("c077","""**Result: reproduced, on assumptions, and only just.** In the ten cells with the highest repeat correlation, the spatial eigenvectors have a median absolute correlation of 0.91 with
their best match in the spatiotemporal analysis (0.94 for the first two of each cell). It is 0.87 with the other reading of O2 and 0.86 under the four other seeds, below the
0.9 limit, so the outcome depends on both. The span of the spatiotemporal eigenvectors contains most of each spatial one (median 0.95): often the same subspace is found with its
axes turned.

With a significance test of its own, the spatiotemporal analysis gives the same median at the claim's seed (0.913) and 0.83 to 0.84 under the other four. Three of the 24 spatial eigenvectors, in
030702.A.a03, 030709.A.b02 and 030924.A.b11, then have no counterpart (0.04 to 0.16), as fewer eigenvectors pass in those cells. The criterion is met at the claim's
seed, which decides, and has no partial outcome; the evidence for the claim is weak.""")
sub("c078","| Eigenvectors have oriented ON and OFF subregions | Reproduced |","| Eigenvectors have oriented ON and OFF subregions | Reproduced (the measure barely discriminates) |")
sub("c078","The choice was made after seeing that, so it is not blind to the result.","The choice was made after seeing that, so it is not blind to the result. Windows of 30 to 50 ranks give much the same counts, and wider ones leave 5 to 10 cells.")
sub("c078","excluded. Five cells have five repeats of an ensemble where the paper states two to four.","excluded. Five cells have five repeats of an ensemble where the paper states two to four, and the runs of cells shown two ensembles are pooled; neither changes the outcome for Figure 2E.")
sub("c078","It does not identify animals, cell classes or the paper's sample.","It does not identify animals, cell classes or the paper's sample. One setting in the logs, `CRFDirection`, follows the derived orientation of the cells, but nothing says what it is.")
after("c043b","c043c","""The settings are not measured tuning: one number per run, without a response or a description. One of them, `CRFDirection`, does follow the derived preferred orientation: the difference is 28 degrees on average and 19 in the
median, against 46 for shuffled cells (p = 0.0015, or 0.009 corrected for the six settings tried). It may be the direction the experimenter set from a tuning test, but the files do not say so, it differs between runs of four of the 19 cells, and it is far
from the derived orientation in several others. It cannot stand for the measured orientation of Figure 4B, so the claims stay blocked.""",kind="markdown")
json.dump(nb,open(p,"w"),indent=1,ensure_ascii=False); open(p,"a").write("\n")
E
python3 $TMPDIR/dev/text.py; python3 - <<'E'
# facts used in the text
import re,os
t=open(os.environ["TMPDIR"]+"/ex2.txt").read()
i=t.index("030701.A.a01   148.9"); rows=[l for l in t[i:i+4200].splitlines()[:40]]
print([l for l in rows if len(l[13:30].split())>1][:0])
E
grep -n "e-0\|paper's p" $TMPDIR/ex2.txt | sed -n 1,20p
```

```
[]
1939:          ('last 1000', 'dot product')     19 0.0952     0.0239      17     0.895 7.25e-05        True
1941:         ('first 1000', 'dot product')     19  0.139     0.0425      16     0.842 5.34e-05        True
1942:('first 1000', 'through its function')     19  0.139     0.0536      16     0.842 5.34e-05        True
1943:         ('mean of 24', 'dot product')     19   0.12      0.029      19         1 3.81e-06        True
1944:('mean of 24', 'through its function')     19   0.12     0.0431      19         1 3.81e-06        True
1955:         0     19 0.0952     0.0239      17     0.895 7.25e-05
1956:      1000     20 0.0958     0.0167      18       0.9 3.62e-05
1957:      2000     19 0.0964    0.00957      18     0.947 3.81e-05
1958:      3000     20 0.0958     0.0167      18       0.9 3.62e-05
1959:      4000     20 0.0958     0.0167      18       0.9 3.62e-05
1970:  last 1000, dot product: eigenvectors better in 17 of 19 cells, p = 7.2e-05
1972:  first 1000, dot product: eigenvectors better in 17 of 20 cells, p = 2.7e-05
1973:  first 1000, through its function: eigenvectors better in 17 of 20 cells, p = 2.7e-05
1977:**Result: reproduced.** On the last 1000 images the eigenvector prediction is better than the linear RF in 17 of 19 cells (Wilcoxon p = 7.3e-05), and in 16 to 19 of 19 with
1978:the other readings of O8 and O9 (p from 3.8e-06 to 2.1e-04). The paper's p < 0.0001 is met by five of the six. With the interval over all ranks only seven cells are left, and
```

**Agent calls Bash**

```bash
sed -i 's/it differs between runs of four of the 19 cells/it differs between runs of three of the 19 cells/' entries/touryan-2005/reproduce_touryan_2005.ipynb; grep -c "runs of three of the 19" entries/touryan-2005/reproduce_touryan_2005.ipynb
cat > $TMPDIR/dev/rec.py <<'E'
import yaml
p="attempts/touryan-2005-01.yaml"; d=yaml.safe_load(open(p))
O={o["claim"]:o for o in d["outcomes"]}
def note(c,s):
    n=O[c]["notes"]; i=n.find(" Question for the authors."); O[c]["notes"]=(n+" "+s) if i<0 else n[:i]+" "+s+n[i:]
def dev(c,*s): O[c]["deviations"]+=list(s)
POOL="Assumption. The runs of the eight cells shown two ensembles are pooled; the paper describes repeats of one ensemble per cell ('two to four repeats of a natural image ensemble', page 790)."
note("fig2e-two-significant-eigenvectors","With windows of 30 to 50 ranks the outcome is the same (0.58 to 0.63); at 60 ranks it is 6 of 8 (0.75), within tolerance, under both readings of O2, and wider windows leave 5 to 10 cells. With one ensemble per cell it is 0.611 or 0.556, with at most four repeats 0.632. With the image on screen at the spike (delay 0) it is 7 of 15 (0.467), which would be not reproduced; the claims file fixes the delay of one image.")
dev("fig2e-two-significant-eigenvectors",POOL)
dev("fig2e-one-or-more-than-two",POOL)
note("fig2c-oriented-on-off-subregions","The criterion barely discriminates. The leading eigenvectors of random spike trains on the same images meet it in 98% of 380 cases. Stronger evidence comes from measures the claims file does not ask for. The first two eigenvectors differ in preferred orientation by a median of 3.6 degrees (34 in random trains), and they agree between halves of the images by 0.44 (0.12 in random trains), above all 20 random trains of the cell in 15 of 19 cells.")
note("fig3a-gabor-profiles","For the leading eigenvectors of random spike trains the median variance explained is 0.81 (cuts 0.63) and the frequencies agree within 20% in 67% of pairs (cuts 21%); none of 20 random samples of 12 cells meets the whole criterion.")
for c in ("fig4b-preferred-orientation","fig4b-tuning-bandwidth","fig4-tuning-curve-dot-product"):
    O[c]["notes"]+=" One undocumented setting in the logs, CRFDirection, follows the derived preferred orientation (mean difference 28 degrees, 46 when shuffled over cells, p = 0.0015), but it is one number per run without a response and is not measured tuning (cell finding-log-direction)."
note("fig6a-prediction-below-upper-bound","With the number of eigenvectors and the choice of cells taken from the training images alone, all 19 (last 1000) and all 20 cells (first 1000) lie below the bound from all images.")
note("fig6b-eigenvectors-beat-linear-rf","With the number of eigenvectors and the choice of cells taken from the training images alone, it is 16 or 17 of 19 cells on the last 1000 images and 17 of 20 on the first 1000 (p at most 2.1e-04).")
dev("fig6b-eigenvectors-beat-linear-rf","The number of eigenvectors is that found on all images; the eigenvectors, response functions and linear RF are recomputed without the held-out images. The variant with the number from the training images is shown.")
O["fig7-success-rate"]["notes"]+=" The 14 cells are not marked, so the natural image half cannot be tested either; for context, 19 of the 36 cells here have a significant eigenvector with natural images, against 14 of 14 in the paper."
note("fig8e-no-suppressive-eigenvectors","The eigenvalue is 0.854 against a bound of 0.910. Its eigenvector alternates in sign from pixel to pixel and does not come back between halves of the images (|cosine| 0.08, 0.07 expected by chance), but at this cutoff the first eigenvector does not either (0.06), so whether the suppression is real is not settled. All 40 smallest eigenvalues of the cell are below the first bound, so the interval used is that of all ranks; with the 40 alone no interval exists and nothing passes.")
note("fig8bc-simulated-suppression-needs-spikes","In those 7 settings the two lowest eigenvectors hold only 0.35 to 0.76 of the weaker subunit. The subunits are recovered (at least 0.9) at 15 spikes/s in 9 settings, all with sigma 0.1 or 0.3, and at 2 in none, but in those 9 two eigenvectors are still significant at 2. No setting both recovers them at 15 and has none significant at 2. That the criterion does not ask for recovery is asked in questions/touryan-2005.yaml.")
note("figs1-normalization-needed","Read strictly, as exactly two significant eigenvectors, no analysis passes; exactly two occur in one simulation, where they hold 0.80 of the weaker subunit.")
note("methods-spatiotemporal-same-profile","With a significance test of its own the spatiotemporal analysis gives 0.913 at the claim's seed, 0.828, 0.828, 0.828 and 0.843 under the others, and 0.866 with the unit scale; 3 of the 24 eigenvectors then have no counterpart.")
note("methods-spatiotemporal-same-profile","The verifier would give partially reproduced. The outcome is kept because the criterion, which has no partial rule, is met at the claim's seed.")
F=d["findings"]
F.append(dict(kind="metadata_insufficient",severity="minor",notebook="reproduce_touryan_2005.ipynb",output="finding-log-direction",
 statement="The logs of the 2D runs hold direction and orientation settings that the documentation does not explain. One of them, CRFDirection, follows the preferred orientation derived from the natural image responses (mean difference 28 degrees in 19 cells, 46 when shuffled), so it may be the direction set from the cell's tuning. A description would tell whether it is a measured preference."))
R="reproduced";P="partially_reproduced";B="blocked"
f4="There are 48 2D cells and 61 1D cells, with no shared folder and no shared recording date. All 133 tune files belong to 1D cells. The derived curves exist, but there is nothing to compare them with."
f7="The 2D runs are only equalpower, randomphase and whitenednatural. No cell-specific matched stimulus is present, and EqualVarGWN_Movie has no runs. The claims file excludes the other two stimuli as substitutes."
f7p=f7+" What could be tested in part is only the natural-image half. The 14 cells are not identified, so neither half can decide its claim."
S=[
("fig2e-two-significant-eigenvectors",P,"12/19 = 0.632 is outside 0.72 +/- 0.072, but two is the most common number and holds for more than half (cell 19). This holds in 6 of 8 readings. With `one` and all ranks it is 2/10 or 2/11, which would be not reproduced. The outcome rests on the rank window, which was chosen after a first run with all ranks gave few cells. The choice is defensible but post hoc, and it changes the sample from 7 to 19 cells.",
 "No change of outcome. The assumption is kept, as Figures 2A, 2B and 8 plot 40 ranks. Added the count for windows of 20 to all ranks, with and without the step to all ranks, for one ensemble per cell, for at most four repeats and at delay 0. Pooling is now stated as an assumption."),
("fig2e-one-or-more-than-two",P,"One eigenvector: 3/19 = 0.158, in tolerance. More than two: 4/19 = 0.211, outside 0.12 +/- 0.04, and out under all five seeds (cell 21). No reading meets both. The claims file has no partial rule here, so \"partially\" is my judgment.",
 "No change of outcome. The variants added to the claim above also give these two counts."),
("fig2c-oriented-on-off-subregions",R,"19/19 cells have bandwidth below 90 degrees and both lobes, in all 64 combinations (cell 25). The measure barely discriminates: on eigenvectors from random spike trains over synthetic images 92% passed. The support is really the images, where first and second eigenvectors are mostly clearly oriented.",
 "No change of outcome. Added the control on the real stimuli, where 98% of random trains pass, and three measures that do separate cells from random trains. All significant eigenvectors are now drawn, and the conclusion says that the measure says little."),
("fig2d-linear-rf-no-structure",R,"18/19 cells are within mean + 10 SD, and at least 95% in every reading (cell 27). The limit is lenient: 7 cells exceed 3 SD, and a few maps show a visible central spot.","No change. The conclusion already says that the limit is lenient and that some linear RFs hold a weak signal."),
("fig3a-gabor-profiles",R,"Median r2 is 0.992 (sum) and 0.966 (cut). The largest frequency difference is 10%, and all 12 cells are below 20%. Every reading passes (cell 29). The r2 threshold of 0.8 is weak, since my random-train eigenvectors gave a median of 0.82. The frequency condition does discriminate.",
 "No change of outcome. Added both parts of the criterion for random spike trains on the real stimuli (median r2 0.81, frequencies within 20% in 67% of pairs, whole criterion met by none of 20 samples)."),
("fig3a-quadrature-phase",R,"Reproduced, resting on an assumption. The mean is 84.8 to 86.1 degrees, inside 89.5 +/- 5.8, with signs as computed. Not every sign choice is in tolerance (83.8 to 96.2, or 79.6 to 100.4). The SD is 9.5 to 13.1 against the paper's 5.8 (cell 31).","No change."),
("fig3b-polarity-invariant-response",R,"All 82 fits in 19 cells have b > 0 (cell 33). Only `one` with all ranks drops to 90 to 91% of cells, under two of the three bin choices.","No change."),
("fig3b-exponent",R,"The mean is 1.86 or 1.88 (equal width) and 1.71 (equal number), within 1.65 +/- 0.35 (cell 35). Equal-width bins with all ranks fall just outside in most rows (2.00 to 2.13).","No change."),
*[(c,B,f4+(" Printing fields such as Orientaion and OriX per cell would show whether any part is testable." if c=="fig4b-preferred-orientation" else ""),("No change of outcome. Printed the direction and orientation settings of every cell and compared them with the derived orientation. CRFDirection follows it, but it is an undocumented setting and not a measured tuning. Added as a finding." if c=="fig4b-preferred-orientation" else "No change.")) for c in ("fig4b-preferred-orientation","fig4b-tuning-bandwidth","fig4-tuning-curve-dot-product")],
("fig5b-subregions-widen-at-low-cutoff",R,"Median subregion width goes 1.87, 2.19, 2.85 px and envelope 1.82, 2.21, 2.79 px from 60% to 20%. Every reading passes (cell 37).","No change."),
("fig5c-orientation-tuning-stable",R,"Reproduced, narrowly. The median change is 2.96 to 3.42 degrees against a limit of 3.6 (cell 39), and all readings pass. However, 6 or 7 of 19 cells change by more than 10 degrees, up to 32.","No change. The conclusion already states the small margin and the cells that change."),
("fig5d-spatial-frequency-bias",R,"The median peak goes 0.313, 0.256, 0.183 cycles/pixel, and 19/19 cells are lower at 20% (cell 41).","No change."),
("fig6a-prediction-below-upper-bound",R,"17 to 19 of 19 cells lie below the bound. The smallest fraction over all readings is 0.818 (cell 43). The number of eigenvectors, and which cells enter, come from all 24,000 images, including the held-out block.","No change of outcome. Added the test with the number of eigenvectors and the choice of cells from the 23,000 training images alone; it gives the same result."),
("fig6b-eigenvectors-beat-linear-rf",R,"The eigenvectors are better in 16 to 19 of 19 cells, p from 3.8e-6 to 2.1e-4 (cell 45). The 4 failing combinations of 48 have n = 7.","No change of outcome. Added the test with the number of eigenvectors and the choice of cells from the training images alone; it gives the same result."),
*[(c,B,f7p if c in("fig7-success-rate","fig7-linear-rf-no-structure") else f7,"No change of outcome. The notes now give the count for the whole sample with natural images." if c=="fig7-success-rate" else "No change.") for c in O if c.startswith("fig7")],
("fig8e-no-suppressive-eigenvectors","not_reproduced","At 100% cutoff, 030702.A.a03 has one suppressive eigenvector by both criteria under all five seeds and both windows. Other seeds add up to three more cells (cell 47). The criterion says \"not reproduced when any does\". At 35% there are none. The failure rests on one 87 spikes/s cell that may not be in the paper's sample. Whether the eigenvector is real could not be checked.",
 "No change of outcome. Added the plot of its 40 smallest eigenvalues with the control bounds, the image of the eigenvector and a comparison between halves of the images. The eigenvector does not come back, but the first one at that cutoff does not either, so this does not settle it. The notes now say that the interval for this cell comes from all ranks."),
("fig8bc-simulated-suppression-needs-spikes",B,"Methods underspecified. The outcome depends on the unstated sigma. Two at 15 spikes/s and none at 2 occurs in 7 of 24 settings, and in none with sigma 0.1 or 0.3 (cell 50). The printed count ignores whether the vectors are the model's subunits. The claims file's criterion has the same gap, although its statement says \"recovers\".",
 "No change of outcome. Added the count of settings that recover the subunits, and asked a reader about the criterion in questions/touryan-2005.yaml."),
("fig8d-many-suppressive-subunits-missed",B,"Methods underspecified. No suppressive eigenvector in 14/24 (window 40) or 13/24 (all ranks) settings, varying with sigma, power, repeats and seed (cell 52).","No change."),
("figs1-normalization-needed",P,"Without normalization the projection is about 0.02 and nothing is significant. At 35% the two leading vectors span the subunits (0.94 to 0.97). At 100%, reading (a), they fall short (0.78 to 0.89). Exactly two are never significant: 4 to 11 are (cell 54). `found` accepts two or more significant vectors and tests the leading two; under the strict wording no condition passes.",
 "No change of outcome. Added the count under the strict wording and said so in the conclusion; the use of the two leading eigenvectors stays a stated deviation."),
("figs2-second-criterion-reduces-false-positives",R,"False positives fall from 22-32 to 5-7 per simulation, and the true subunits are still found (projection at least 0.937) (cell 56). About five remain, and exactly two are never obtained.","No change."),
("methods-spatiotemporal-same-profile",P,"Partially reproduced, fragile. The main reading gives 0.913 at the claim's seed, but 0.858 to 0.861 under the other four. Reading `one` with window 40 gives 0.866 or 0.899 (cell 58). A strict seed-only rule would say reproduced. The threshold is the claims file's own, and it has no partial rule. It also keeps the spatial analysis's number of eigenvectors instead of testing significance in the spatiotemporal one.",
 "Kept as reproduced, with the disagreement recorded. The protocol applies the criterion as written at the claim's own seed, and the criterion has no partial rule; the outcome stays marked as assumed and seed sensitive. Added the analysis with its own significance test, which gives 0.913 at the claim's seed and 0.828 to 0.843 under the others, and the conclusion now calls the evidence weak."),
]
assert sorted(s[0] for s in S)==sorted(O),set(O)^{s[0] for s in S}
S.sort(key=lambda s:list(O).index(s[0]))
d["verifications"]=[dict(date="2026-12-22",kind="agent",by="Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",
 reviewed="Round 1. The executed notebook of commit 30ba36c7 with the conclusion cells and the summary removed, the helper module pvc2.py and the claims file.",
 results=[dict(claim=c,agrees=O[c]["outcome"]==o,outcome=o,reason=r,response=a) for c,o,r,a in S])]
yaml.safe_dump(d,open(p,"w"),sort_keys=False,width=100,allow_unicode=True)
open("questions/touryan-2005.yaml","w").write('''# Questions from attempt touryan-2005-01 (author revision after verifier round 1, 2026-12-22) about
# the claims file claims/touryan-2005.yaml. Asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criterion as written.
dataset: crcns:pvc-2
paper: doi:10.1016/j.neuron.2005.01.029
questions:
- claim: fig8bc-simulated-suppression-needs-spikes
  asked: 2026-12-22
  question: The statement says that the analysis "recovers the suppressive subunits" at 15 spikes/s,
    but the criterion asks only that two suppressive eigenvectors are significant at 15 spikes/s and
    none at 2. It does not ask whether they are the model's subunits. Should it also ask that the
    significant eigenvectors span the two suppressive subunits at 15 spikes/s, as
    figs1-normalization-needed does with a projection of at least 0.9?
  passage: Figure 8C legend, "At a lower firing rate (2 spikes/s), STC analysis failed to isolate the
    suppressive eigenvectors; even the eigenvectors with lowest eigenvalues (larger circles) showed no
    resemblance to the suppressive subunits of the model."
  why: The criterion as written is met in 7 of 24 settings of the model, and in those the two lowest
    eigenvectors at 15 spikes/s hold only 0.35 to 0.76 of the weaker subunit. The subunits are recovered
    (at least 0.9) at 15 spikes/s in 9 other settings and at 2 spikes/s in none, but in those 9 two
    eigenvectors are still significant at 2. With both conditions no setting would pass. The claim is
    blocked in this attempt either way, as the paper does not give sigma.
''')
E
python3 $TMPDIR/dev/rec.py
python3 - <<'E'
p="entries/touryan-2005/README.md"; t=open(p).read()
def r(a,b):
    global t; assert t.count(a)==1,a; t=t.replace(a,b)
r("| The eigenvectors have oriented ON and OFF subregions | Reproduced |","| The eigenvectors have oriented ON and OFF subregions | Reproduced (the measure barely discriminates) |")
r("few cells with any. Every claim is shown under both readings.","few cells with any. Every claim that uses it is shown under both readings, and the counts under other windows and data too.\n\nThe verifier of round 1 agreed with every outcome but one: it would call the spatiotemporal claim partially reproduced, as four of five\nseeds fall below the limit. The outcome is kept because the criterion is met at the claim's own seed.")
r("It takes about five minutes on","It takes about eight minutes on")
r("derived tuning, Gabor fits, predictions and model cells.","derived tuning, Gabor fits, predictions, model cells and chance levels from random spike trains.")
open(p,"w").write(t)
p="entries/touryan-2005/entry.yaml"; t=open(p).read(); r("runtime_minutes: 5","runtime_minutes: 8"); open(p,"w").write(t)
E
python tools/entry.py check entries/touryan-2005 | tail; grep -rn "—\|\brather\b" attempts/touryan-2005-01.yaml questions/touryan-2005.yaml entries/touryan-2005/*.{py,md,yaml,ipynb} | cut -c1-200; git diff attempts | grep '^-' | head -40; date -u
```

**Agent calls Bash**

```bash
(time python tools/entry.py all entries/touryan-2005) 2>&1 | tail -6; python3 $TMPDIR/dump.py executed/touryan-2005/reproduce_touryan_2005.ipynb out > $TMPDIR/ex3.txt; python3 - <<'E'
import json
def outs(p):
    return {c["id"]:"".join("".join(o.get("text","")) for o in c.get("outputs",[])) for c in json.load(open(p))["cells"]}
import subprocess,os
a=outs(os.environ["TMPDIR"]+"/orig.ipynb")
E
sed 's/[ ]*$//' $TMPDIR/ex3.txt | awk '/^#####/{p=($2=="c")} 1' > $TMPDIR/e3; grep -A9 "^half_: " $TMPDIR/e3; diff $TMPDIR/e2 $TMPDIR/e3 | grep -v "run time\| in [0-9]* s" | grep '^[<>] .*[0-9]\.[0-9]' | grep -v "Result\|cell\|median" | head -30
```

```
1
0 error(s)
--- a/attempts/touryan-2005-01.yaml
-    a 60% cutoff it is 0.533. Without the one cell whose linear RF is beyond control it is 0.611. Question
-    for the authors. Over which eigenvalue ranks were the mean and SD of the neighbor differences taken,
-    and how were the components beyond the cutoff scaled?
-    readings.
-    and seeds meet the criterion; the largest difference in any is 17.8%.
-    other file.
-    other file.
-    other file.
-    fraction under any reading is 0.82.
-    5 of 7 and p = 0.078. Question for the authors. Over which eigenvalue ranks were the mean and SD of
-    the neighbor differences taken, and how were the components beyond the cutoff scaled?
-    bucket holds no other file.
-    eigenvalues below the first bound alone. At the 35% cutoff no cell has any.
-    2, 1, 0, 0 and 0 of 8. The paper gives no basis to choose sigma. Question for the authors. What were
-    the subunits' parameters, F, sigma, the spike generator and the amount of data in the model of Figure
-    8?
-    of the spatiotemporal eigenvectors holds a median of 0.946 of each spatial one. Question for the authors.
[... 5 more lines not kept]
```

```
0 error(s)
pass  reproduce_touryan_2005.ipynb  (468 s)

real	8m2.853s
user	27m22.077s
sys	0m51.028s
half_: |cosine| between the eigenvectors of the even and the odd blocks of images, in pixels and in the whitened space, for the lowest and the first eigenvector
neighbor_r: correlation of pixels with their right-hand neighbor in the lowest eigenvector (negative when the sign alternates from pixel to pixel)
        cell  lowest  next  third  control    sd  bound  half_lowest  half_lowest_whitened  half_first  half_first_whitened           strict  neighbor_r
030702.A.a02   0.814 0.821  0.824    0.877 0.007  0.805        0.140                 0.047       0.075                0.006 [0, 0, 0, 34, 0]      -0.753
030702.A.a03   0.854 0.869  0.873    0.945 0.004  0.910        0.082                 0.013       0.064                0.027  [0, 0, 0, 0, 0]      -0.865
030704.A.g02   0.775 0.784  0.801    0.874 0.006  0.811        0.119                 0.057       0.030                0.393  [0, 0, 0, 0, 0]      -0.134
030911.A.f04   0.727 0.739  0.755    0.817 0.009  0.723        0.101                 0.104       0.223                0.128  [0, 0, 2, 0, 0]      -0.686
031023.A.c04   0.724 0.747  0.750    0.813 0.008  0.728        0.056                 0.109       0.140                0.121  [0, 0, 1, 1, 1]      -0.710
strict: number by both criteria under the five seeds with the interval from the 40 smallest alone; when they are nearly all below the first bound there is no interval, and none can pass
Expected |cosine| of two unrelated directions in 143 dimensions: 0.067
> 0.65 is just inside the tolerance, so the outcome depends on the seed.
> is 6 of 8 (0.75), within tolerance, for both readings of O2. Taking the 40 without the step to all ranks changes nothing under any seed.
> at most four repeats 0.63. The delay does: with the image on screen at the spike (delay 0) it is 7 of 15 (0.47), which would be not reproduced. The paper and the
< 030702.A.a02   0.814 0.821  0.824    0.
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,yaml
p="entries/touryan-2005/reproduce_touryan_2005.ipynb"; nb=json.load(open(p))
def sub(i,a,b):
    c=next(c for c in nb["cells"] if c["id"]==i); s="".join(c["source"]); assert s.count(a)==1,a; c["source"]=s.replace(a,b).splitlines(True)
sub("c061","**Result: not reproduced.** One cell","**Result: not reproduced, on an assumption about the second criterion.** One cell")
sub("c061","and nothing passes.","and nothing passes. The outcome therefore\nrests on taking the interval over all ranks here.")
sub("c078","| No suppressive eigenvector in any cell | Not reproduced |","| No suppressive eigenvector in any cell | Not reproduced (assumption) |")
json.dump(nb,open(p,"w"),indent=1,ensure_ascii=False); open(p,"a").write("\n")
p="attempts/touryan-2005-01.yaml"; d=yaml.safe_load(open(p))
o=next(o for o in d["outcomes"] if o["claim"]=="fig8e-no-suppressive-eigenvectors")
a=o["deviations"][0]; assert a.startswith("The 40 smallest")
o["deviations"][0]="Assumption. The interval of the second criterion is taken over the 40 smallest eigenvalues, those the right-hand panels of Figure 8 show, or, when nearly all of them are below the first bound and hold no interval, over all ranks, as the paper's text names no window. For the one cell that fails it is all ranks; with the 40 alone no cell would have a suppressive eigenvector at the claim's seed."
new={}
for k,v in o.items():
    if k=="notes": new["assumed"]=True
    new[k]=v
o.clear(); o.update(new)
o["notes"]+=" Question for the authors. Over which eigenvalue ranks was the interval of the second criterion taken at the low end of the spectrum?"
v=next(r for r in d["verifications"][0]["results"] if r["claim"]==o["claim"])
v["response"]=v["response"].replace("The notes now say that the interval for this cell comes from all ranks.","The interval for this cell comes from all ranks, and with the 40 smallest alone nothing passes, so the outcome is now marked as resting on an assumption.")
f=next(f for f in d["findings"] if f["statement"].startswith("Over which eigenvalue ranks"))
f["statement"]+=" The same question holds for the low end of the spectrum (Figure 8E)."
yaml.safe_dump(d,open(p,"w"),sort_keys=False,width=100,allow_unicode=True)
E
(time python tools/entry.py all entries/touryan-2005) 2>&1 | grep -v "^$" | tail -5
python3 $TMPDIR/dump.py executed/touryan-2005/reproduce_touryan_2005.ipynb out | sed 's/[ ]*$//' > $TMPDIR/e4; diff $TMPDIR/e3 $TMPDIR/e4 | grep '^[<>]' | cut -c1-160; python tools/claims_check.py --help 2>/dev/null | head -3; git status --short | grep -v '^??'; ls questions/touryan-2005.yaml; date -u
```

```
0 error(s)
pass  reproduce_touryan_2005.ipynb  (472 s)
real	8m6.418s
user	27m30.137s
sys	0m50.946s
> 
> --- OUT
>   WhitenedNatural_A3_25hz.mat    runs   2  has flat average power spectrum; created by CreateWhitenedNatural from Equalpower_C3_25hz
<   WhitenedNatural_A3_25hz.mat    runs   2  has flat average power spectrum; created by CreateWhitenedNatural from Equalpower_C3_25hz
> 
> --- OUT
< prepared 40 cells and 8 variant cells in 160 s
> prepared 40 cells and 8 variant cells in 161 s
< 54 combinations of cell, O2 reading and number of eigenvectors in 32 s
> 54 combinations of cell, O2 reading and number of eigenvectors in 33 s
< 380 random trains in 49 s
> 380 random trains in 50 s
< **Result: not reproduced.** One cell, 030702.A.a03, has a suppressive eigenvalue that passes both criteria at the 100% cutoff, with either interval and under 
> **Result: not reproduced, on an assumption about the second criterion.** One cell, 030702.A.a03, has a suppressive eigenvalue that passes both criteria at the
< applied, and nothing passes.
[... 13 more lines not kept]
```

**Agent**

The round-1 revision is done, and no outcome changed. The 29 claims stand at 13 reproduced, 3 partially reproduced, 1 not reproduced and 12 blocked. `entry.py all` passes with 0 errors (about 8 minutes), and every earlier number came out the same. Nothing is committed.

## Outcomes
- **One disagreement, recorded:** the verifier would call `methods-spatiotemporal-same-profile` partially reproduced. I kept it as reproduced because the criterion is met at the claim's own seed (0.913 against a limit of 0.9) and has no partial rule.
    - The evidence is weak. The other four seeds give about 0.86.
    - I added a version where the spatiotemporal analysis has its own significance test. It also gives 0.913 at the claim's seed, and 0.83 to 0.84 at the others.
- **One new flag:** `fig8e-no-suppressive-eigenvectors` stays not reproduced but is now marked as resting on an assumption. The one failing cell fails only when the second criterion's interval is taken over all ranks. Its 40 smallest eigenvalues give no usable interval.

## Added in reply to the report
- **Rank window (Figure 2E):**
    - Windows of 30 to 50 ranks give the same outcome.
    - At 60 ranks only 8 cells are left, and the fraction (0.75) would be within tolerance.
- **Other data for the same count:**
    - Using one ensemble per cell, or at most four repeats, changes nothing. Pooling two ensembles is now a stated assumption.
    - With the image on screen at the spike (delay 0) the fraction is 0.47, which would be not reproduced. The claims file fixes the paper's delay, so this is only a variant.
- **Chance level for fig2c:** random spike trains on the real images meet the criterion 98% of the time, so the conclusion now says the measure shows little. Three other measures do separate the cells from random trains. All significant eigenvectors are now drawn.
- **Chance level for fig3a:** the explained-variance part is weak (0.81 for random trains). None of 20 random samples met the whole criterion.
- **Figure 6:** taking the number of eigenvectors from the training images alone gives the same result.
- **Figure 8E:** I added the eigenvalue plot, the eigenvector image and a comparison between halves of the images. They do not settle whether the suppression is real.
- **Simulations:** no setting both recovers the suppressive subunits at 15 spikes/s and has none significant at 2. For figs1, no analysis passes if "the two significant eigenvectors" is read strictly.
- **Recording logs:** an undocumented setting, `CRFDirection`, follows the derived orientation (p = 0.0015). It is not measured tuning, so Figure 4 stays blocked. I recorded it as a new minor finding.
- **Question for a reader:** the fig8bc criterion never checks that the subunits are recovered, although its statement says so. This is in `questions/touryan-2005.yaml`.

## Not done, and why
- **Rank window as a reader question:** I did not ask one. The paper leaves the window open, so it stays a question for the paper's authors.
- **Simple cells, and the paper's 25 cells:** neither can be identified, because the files do not mark them.
- **Figures S1 and S2:** they were not supplied, so those two claims still rest on the claims file's model.

## End of run

44 turns, 43 minutes, $3.74 at API prices, result: success.
