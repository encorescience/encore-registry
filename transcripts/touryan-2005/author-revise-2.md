# touryan-2005 · author-revise-2 · run 51010200948

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/touryan-2005/verifier-2-report.md; ls -la . entries/touryan-2005 transcripts/touryan-2005 paper questions; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/48eb51ba-8336-4be4-8cbd-ec07b9fae1ae/tool-results/ba2v6lqtw.txt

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
<persisted-output>
Output too large (32.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/48eb51ba-8336-4be4-8cbd-ec07b9fae1ae/tool-results/bqheo2dcb.txt

Preview (first 2KB):
Tue Dec 22 08:31:30 UTC 2026
**Verifier report, round 2: Touryan, Felsen & Dan (2005) on CRCNS:pvc-2**

I did not re-run the notebook. Cell indices count from 0 in the current notebook. The claims file has 29 claims and the attempt record 29 outcomes, with matching ids: 13 reproduced, 3 partially reproduced, 1 not reproduced, 12 blocked.

## 1. Outcomes and assumptions

I agree with 28 of the 29 outcomes. "Stated" below means the assumption appears in the record.

| Claim | Recorded | Agree | Assumption and comment |
|---|---|---|---|
| fig2e-two-significant-eigenvectors | partially_reproduced | yes | The 40-rank window and pooling are stated. The window is reasonable but post hoc. The outcome holds for 30 to 50 ranks; 60 ranks gives 6/8, in tolerance (cell 20). `seed_sensitive` is right: one seed gives 0.650. |
| fig2e-one-or-more-than-two | partially_reproduced | yes | Same assumptions, stated. One of the two values is in tolerance. The criterion has no partial rule. |
| fig2c-oriented-on-off-subregions | reproduced | yes | The criterion says little: 98% of random trains pass. The added measures and the images carry the claim (cells 28, 29). |
| fig2d-linear-rf-no-structure | reproduced | yes | – |
| fig3a-gabor-profiles | reproduced | yes | Better supported than in round 1: none of 20 random samples passes (cell 36). |
[... 7 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/touryan-2005/verifier-2-report.md"
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	**Verifier report, round 2: Touryan, Felsen & Dan (2005) on CRCNS:pvc-2**
2	
3	I did not re-run the notebook. Cell indices count from 0 in the current notebook. The claims file has 29 claims and the attempt record 29 outcomes, with matching ids: 13 reproduced, 3 partially reproduced, 1 not reproduced, 12 blocked.
4	
5	## 1. Outcomes and assumptions
6	
7	I agree with 28 of the 29 outcomes. "Stated" below means the assumption appears in the record.
8	
9	| Claim | Recorded | Agree | Assumption and comment |
10	|---|---|---|---|
11	| fig2e-two-significant-eigenvectors | partially_reproduced | yes | The 40-rank window and pooling are stated. The window is reasonable but post hoc. The outcome holds for 30 to 50 ranks; 60 ranks gives 6/8, in tolerance (cell 20). `seed_sensitive` is right: one seed gives 0.650. |
12	| fig2e-one-or-more-than-two | partially_reproduced | yes | Same assumptions, stated. One of the two values is in tolerance. The criterion has no partial rule. |
13	| fig2c-oriented-on-off-subregions | reproduced | yes | The criterion says little: 98% of random trains pass. The added measures and the images carry the claim (cells 28, 29). |
14	| fig2d-linear-rf-no-structure | reproduced | yes | – |
15	| fig3a-gabor-profiles | reproduced | yes | Better supported than in round 1: none of 20 random samples passes (cell 36). |
16	| fig3a-quadrature-phase | reproduced | yes | The sign and window assumptions are stated and reasonable. The dependence on O2 is not stated (section 2, item 3). |
17	| fig3b-polarity-invariant-response, fig3b-exponent | reproduced | yes | Stated and reasonable. |
18	| fig4 claims (3) | blocked, data_missing | yes | `CRFDirection` is not measured tuning (cell 48). |
19	| fig5b, fig5c, fig5d | reproduced | yes | fig5c passes by a small margin (3.42 against 3.6). |
20	| fig6a-prediction-below-upper-bound | reproduced | yes | Also holds with selection from the training images alone (cell 61). |
[... 81 more lines not kept]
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

**Agent calls Bash**

```bash
ls -la entries/touryan-2005 transcripts/touryan-2005 paper questions tools; wc entries/touryan-2005/*; cat tools/entry.py | head -80; git status --short
```

```
entries/touryan-2005:
total 320
drwxr-xr-x   2 runner runner   4096 Dec 22 08:25 .
drwxr-xr-x 504 runner runner  20480 Dec 22 08:25 ..
-rw-r--r--   1 runner runner   3303 Dec 22 08:25 README.md
-rw-r--r--   1 runner runner   1033 Dec 22 08:25 entry.yaml
-rw-r--r--   1 runner runner  42120 Dec 22 08:25 pvc2.py
-rw-r--r--   1 runner runner 111811 Dec 22 08:25 reproduce_touryan_2005.ipynb
-rw-r--r--   1 runner runner     68 Dec 22 08:25 requirements.in
-rw-r--r--   1 runner runner 130230 Dec 22 08:25 requirements.lock.txt

paper:
total 612
drwxr-xr-x  2 runner runner   4096 Dec 22 08:31 .
drwxr-xr-x 21 runner runner   4096 Dec 22 08:31 ..
-rw-r--r--  1 runner runner 549254 Dec 22 08:31 10.1016-j.neuron.2005.01.029.pdf
-rw-r--r--  1 runner runner  55234 Dec 22 08:31 10.1016-j.neuron.2005.01.029.txt
-rw-r--r--  1 runner runner   4609 Dec 22 08:31 pvc-2.data-description.txt

questions:
[... 469 more lines not kept]
```

**Agent calls Bash**

```bash
ls executed executed/touryan-2005 2>&1 | head; cat questions/touryan-2005.yaml entries/touryan-2005/README.md; cat transcripts/touryan-2005/author-revise-1-report.md
```

```
executed:
touryan-2005

executed/touryan-2005:
reproduce_touryan_2005.ipynb
result.json
# Questions from attempt touryan-2005-01 (author revision after verifier round 1, 2026-12-22) about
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
[... 81 more lines not kept]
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
[... 770 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/touryan-2005/reproduce_touryan_2005.ipynb'))
for i,c in enumerate(nb['cells'][:48]):
    print(f"\n#### {i} {c['cell_type']} {c['metadata'].get('tags','')}"); print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (45.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/48eb51ba-8336-4be4-8cbd-ec07b9fae1ae/tool-results/be5alt5sx.txt

Preview (first 2KB):
#### 0 markdown 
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
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/touryan-2005/reproduce_touryan_2005.ipynb'))
for i,c in enumerate(nb['cells']):
    if i>=48: print(f"\n#### {i} {c['cell_type']} {c['metadata'].get('tags','')}"); print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (43.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/48eb51ba-8336-4be4-8cbd-ec07b9fae1ae/tool-results/bief1ktoy.txt

Preview (first 2KB):
#### 48 code ['finding-log-direction']
def setting(c, field):
    return sorted({float(r["log"][field]) for r in natural_runs(c, pvc2.NATURAL)})


FIELDS = ("CRFDirection", "nCRFDirection", "Direction", "Orientaion", "AltOrientation", "OuterDirection")
pref = {m["name"]: m["pref"][pvc2.O6[0]] for m in measured()}
print("Settings in the logs (degrees; every value over a cell's natural image runs) and the derived preferred orientation:")
print(pd.DataFrame([dict(cell=c, derived=round(pref[c], 1) if c in pref else "", **{f: " ".join(f"{x:g}" for x in setting(c, f)) for f in FIELDS}) for c in base.index]).to_string(index=False))
print("DirectionList:", {r["log"]["DirectionList"].replace(".000000", "") for c in base.index for r in natural_runs(c, pvc2.NATURAL)})
rng = np.random.default_rng(pvc2.seed("fig4b-preferred-orientation"))
v = np.array(list(pref.values()))
print("\nDifference between setting (first value) and derived orientation on the 180 degree circle, against 20,000 shuffles over cells:")
for f in FIELDS:
    d = np.array([setting(c, f)[0] for c in pref])
    e = np.abs(pvc2.wrap(v - d))
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/touryan-2005/pvc2.py"
}
```

```
1	"""Loading and measures for CRCNS pvc-2 (unversioned), written for Touryan, Felsen and Dan (2005).
2	
3	Paper: doi:10.1016/j.neuron.2005.01.029. "M1" to "M5" and "O1" to "O10" are the method items and the open
4	details listed at the top of claims/touryan-2005.yaml, which cite the paper. Each function says where its
5	parameters come from: the claims file, a passage of the paper, an assumption, or a standard choice.
6	"""
7	import io
8	import itertools
9	import re
10	import zipfile
11	import zlib
12	from datetime import datetime
13	
14	import fsspec
15	import numpy as np
16	from scipy import io as sio
17	from scipy import stats
18	from scipy.linalg.blas import ssyrk
19	from scipy.ndimage import map_coordinates
20	from scipy.optimize import least_squares
[... 851 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/touryan-2005/result.json | head -40; python3 - <<'E'
import json,os
nb=json.load(open('executed/touryan-2005/reproduce_touryan_2005.ipynb'))
t=os.environ['TMPDIR']
out=[]
for i,c in enumerate(nb['cells']):
    s=f"\n#### {i} {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source'])
    for o in c.get('outputs',[]):
        x=o.get('text') or o.get('data',{}).get('text/plain','')
        s+="\n--- OUT\n"+''.join(x)[:7000]
    out.append(s)
for a,b in ((0,17),(17,34),(34,50),(50,68),(68,80),(80,99)):
    open(f"{t}/nb_{a}.txt",'w').write('\n'.join(out[a:b]))
print(t)
E
wc -c $TMPDIR/nb_*
```

```
{
 "entry": "touryan-2005",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_touryan_2005.ipynb",
   "ok": true,
   "seconds": 439,
   "error": null
  }
 ]
}
/tmp/claude-1001
 33390 /tmp/claude-1001/nb_0.txt
 37475 /tmp/claude-1001/nb_17.txt
 39970 /tmp/claude-1001/nb_34.txt
 36297 /tmp/claude-1001/nb_50.txt
 32118 /tmp/claude-1001/nb_68.txt
 23766 /tmp/claude-1001/nb_80.txt
203016 total
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb_0.txt"
}
```

```
1	
2	#### 0 markdown 
3	# Reproducing Touryan, Felsen and Dan (2005) from CRCNS pvc-2
4	
5	**Paper.** Touryan J, Felsen G, Dan Y (2005). Spatial structure of complex cell receptive fields measured with natural images. *Neuron*
6	45, 781-791. [doi:10.1016/j.neuron.2005.01.029](https://doi.org/10.1016/j.neuron.2005.01.029). The claims file was written from the version of record, without the two supplementary
7	figures.
8	
9	**Dataset.** [CRCNS pvc-2](http://crcns.org/data-sets/vc/pvc-2), [doi:10.6080/K0RN35SV](https://doi.org/10.6080/K0RN35SV), read from the public bucket `crcnsarchive`. CRCNS does not version its data sets, so the version is recorded
10	as `unversioned`: the one published copy. The next cell prints the archive's MD5 sums, so that a later change can be detected; the
11	analysis reads `crcns-pvc2.zip` (676d4a9135d749e4657e1f4dda007347).
12	
13	**What it holds.** Spike times of 48 cells for natural images and, for some, for images with random phase or a flat spectrum, with the stimuli. It has no
14	grating responses of these cells and no random stimuli matched to the natural images in contrast, so the claims on measured tuning
15	(Figure 4B) and on Figure 7 are blocked.
16	
17	| Claim | Status |
18	|---|---|
19	| fig2e-two-significant-eigenvectors | tested |
20	| fig2e-one-or-more-than-two | tested |
[... 481 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb_17.txt"
}
```

```
1	
2	#### 17 code 
3	t0 = time.time()
4	others = {**early, **{c: cells[c] for c in info.index[~info.in_time]}}
5	prep = dict(zip(base.index, pvc2.run_parallel([(pvc2.prepare, c, ()) for c in base.index], cells)))
6	extra = dict(zip(others, pvc2.run_parallel([(pvc2.prepare, c, (False,)) for c in others], others)))
7	print(f"prepared {len(prep)} cells and {len(extra)} variant cells in {time.time() - t0:.0f} s")
8	
9	READINGS = [(o2, ranks) for ranks in (40, None) for o2 in ("continuous", "one")]
10	MAIN = ("continuous", 40)
11	keep = {"repeats": list(base.index[base.repeat_ok]), "all cells": list(base.index)}
12	STEPS = range(len(pvc2.SEED_STEPS))
13	
14	
15	def count(p, reading, step=0, cutoff=0.35):
16	    """Significant eigenvectors by both criteria, and by the first alone."""
17	    ev = pvc2.Whitening(p["cs"], cutoff, reading[0]).values(p["c"])
18	    return pvc2.n_significant(ev, p["control"][step][(reading[0], cutoff)], reading[1])
19	
20	
[... 509 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb_34.txt"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb_50.txt"
}
```

```
1	
2	#### 34 markdown 
3	### fig3a-gabor-profiles
4	
5	> For cells with two significant eigenvectors, the profiles perpendicular to the preferred orientation are well approximated by Gabor functions, with similar spatial frequencies for the two in all cases.
6	
7	Reproduced when the median variance explained is at least 0.8 and the two fitted frequencies differ by less than 20% of their
8	mean in every cell; partially when the frequencies meet this in most cells.
9	
10	#### 35 code ['claim:fig3a-gabor-profiles']
11	def two(ms):
12	    return [m for m in ms if m["k"] == 2]
13	
14	
15	def gabors(ms, how):
16	    g = [m["gabor"][how] for m in two(ms)]
17	    r2 = np.array([x["r2"] for x in g])
18	    f = np.array([x["f"] for x in g])
19	    d = np.abs(f[:, 0] - f[:, 1]) / f.mean(1)
20	    return dict(cells=len(g), r2_median=np.median(r2), r2_min=r2.min(), df_median=np.median(d), df_max=d.max(), df_below_20pct=int((d < 0.2).sum()),
[... 501 more lines not kept]
```

```
1	
2	#### 50 markdown 
3	### fig5b-subregions-widen-at-low-cutoff
4	
5	> As the normalization cutoff decreases, the ON and OFF subregions and the envelope of the eigenvectors widen systematically, while their orientation stays constant.
6	
7	The first two significant eigenvectors (one for cells with one) are recomputed at the cutoffs 60%, 40% and 20%, keeping the number
8	found at 35%. Reproduced when the medians over cells of the subregion width (half the Gabor period) and of the envelope (the SD of
9	the Gaussian) both increase from 60% to 40% to 20%.
10	
11	#### 51 code ['claim:fig5b-subregions-widen-at-low-cutoff']
12	CUTS = (0.60, 0.40, 0.20)
13	
14	
15	def widths(ms, how):
16	    h = np.array([[m["cutoffs"][c]["half"][how] for c in CUTS] for m in ms])
17	    s = np.array([[m["cutoffs"][c]["sigma"][how] for c in CUTS] for m in ms])
18	    out = dict(cells=len(ms))
19	    for tag, x in (("sub", h), ("env", s)):
20	        out.update({f"{tag}{int(100 * c)}": v for c, v in zip(CUTS, np.median(x, 0))})
[... 412 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb_68.txt"
}
```

```
1	
2	#### 68 code ['claim:fig8e-no-suppressive-eigenvectors']
3	def suppressive(c, key, ranks, step):
4	    ev = pvc2.Whitening(prep[c]["cs"], key[1], key[0]).values(prep[c]["c"])
5	    return pvc2.n_significant(ev, prep[c]["low_control"][step][key], ranks, low=True)
6	
7	
8	S = {(c, key, r, s): suppressive(c, key, r, s) for c in base.index for key in pvc2.LOW for r in (40, None) for s in STEPS}
9	groups = {"with significant eigenvectors": list(with_vectors()), "correlated repeats": keep["repeats"], "all": keep["all cells"]}
10	rows = []
11	for key in pvc2.LOW:
12	    for r in (40, None):
13	        for g, names in groups.items():
14	            rows.append(dict(cutoff=f"{100 * key[1]:.0f}% ({key[0]})", interval=r or "all", group=g, cells=len(names),
15	                             both_criteria=[sum(S[c, key, r, s][0] > 0 for c in names) for s in STEPS],
16	                             below_first_bound=[sum(S[c, key, r, s][1] > 0 for c in names) for s in STEPS]))
17	print("Cells with a suppressive eigenvector by both criteria, and with eigenvalues below the first bound alone, under the claim's seed and four more:")
18	print(pd.DataFrame(rows).to_string(index=False))
19	full = ("continuous", 1.0)
20	print("\nCells with any, 100% cutoff (number by both criteria under the five seeds):")
[... 376 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb_80.txt"
}
```

```
1	
2	#### 80 markdown 
3	**Result: partially reproduced, on an assumption about the cutoff.** Without normalization no eigenvector is significant, and the two leading ones do not contain the model's
4	subunits (projection at most 0.03). With it the subunits are recovered: at the 35% cutoff the two leading eigenvectors span them (0.94 to 0.97). At 100%, which the
5	paper's text suggests for Figure S1 because it cites the figure before it introduces the cutoff, they fall short of 0.9 (0.87 to 0.89 at 15 spikes/s, 0.78 to 0.82 at 2). In every normalized
6	analysis more than two eigenvectors are significant (4 to 11), the false positives of the next claim.
7	
8	The criterion speaks of "the two significant eigenvectors". Read strictly, as exactly two being significant, no analysis passes: exactly two occur in one simulation (seed step 1000, 2 spikes/s, 100% cutoff), where they hold 0.80 of
9	the weaker subunit. The two leading ones are used instead, a choice made here.
10	
11	#### 81 markdown 
12	### figs2-second-criterion-reduces-false-positives
13	
14	> With natural images, the first significance criterion alone gives many false positives in simulated cells, and adding the second makes the identification more reliable.
15	
16	The model cell of the previous section, 20 simulations at each rate with three repeats, at the 35% cutoff. False
17	positives are significant eigenvectors beyond the two of the model. Reproduced when the first criterion alone gives more of
18	them than both together, with the two true subunits still found.
19	
20	#### 82 code ['claim:figs2-second-criterion-reduces-false-positives']
[... 264 more lines not kept]
```

**Agent**

The report asks for text corrections, a few added outputs and one small seed fix, with no outcome changes. Next I'm checking the schema, the claims file and the possible shared neurons.

**Agent calls Bash**

```bash
date -u; ls schema* ; python3 - <<'E'
import json,glob
for f in glob.glob('schema*/attempt*.json'):
    s=json.load(open(f)); print(f)
    print(json.dumps(s['properties']['findings'],indent=1)[:7000]); print(json.dumps(s['properties']['verifications'],indent=1)[:6000])
E
grep -n "severity\|verification\|agrees" tools/entry.py | head -60
```

```
Tue Dec 22 08:32:13 UTC 2026
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
schemas/attempt.schema.json
{
 "description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).",
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "kind",
   "statement"
  ],
  "properties": {
   "kind": {
    "enum": [
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,140p claims/touryan-2005.yaml; grep -n "id: fig2e-one\|id: fig8bc\|id: methods-spatio\|id: fig3a-quad\|id: figs1" -A32 claims/touryan-2005.yaml
```

```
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
# also tested with random stimuli (Figure 7). The number of cats is not given.
# Cell selection (Recording): excluded when the mean rate to natural images was below 1 spike/s or
# when responses were not significantly correlated between repeats of the same stimulus; simple cells
# (clear ON and OFF subregions and first harmonic to DC ratio above 1 for the best drifting grating)
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
ls -d .venv* ~/.cache/uv 2>/dev/null; which uv; python3 -c "import numpy,scipy,fsspec" ; sed -n '/def run_entry/,/^def /p' tools/entry.py | head -80; git status --short executed | head
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,scipy,fsspec
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 ve 2>&1 | tail -2; . ve/bin/activate && uv pip install -q -r ~/work/encore-registry/encore-registry/entries/touryan-2005/requirements.lock.txt 2>&1 | tail -3
cat > shared.py <<'E'
import sys; sys.path.insert(0,'entries/touryan-2005')
import numpy as np, pvc2, collections
z=pvc2.open_zip(); runs=pvc2.load_runs(z)
for a,b in (("040909.A.c06","040909.A.c07"),("030704.A.g01","030704.A.g02")):
    for r in runs:
        if r["cell"] in (a,b): print(r["cell"],r["file"],r["time"],r["log"].get("SpikeFilea0"),r["log"]["CellName"],r["log"].get("NumOfChannels"),len(r["spikes"]),r["log"]["StiX"],r["log"]["StiY"])
nat=[r for r in runs if r["movie"] in pvc2.NATURAL]
# noise-corrected: mean between / sqrt(within a * within b), same ensemble
by=collections.defaultdict(lambda: collections.defaultdict(list))
for r in nat: by[r["movie"]][r["cell"]].append(pvc2.counts(r,0))
rows=[]
for e,cs in by.items():
    names=sorted(cs)
    W={c:(np.mean([np.corrcoef(x,y)[0,1] for i,x in enumerate(cs[c]) for y in cs[c][:i]]) if len(cs[c])>1 else np.nan) for c in names}
    for i,a in enumerate(names):
        for b in names[:i]:
            m=np.mean([np.corrcoef(x,y)[0,1] for x in cs[a] for y in cs[b]])
            rows.append((m,b,a,e,W[b],W[a],m/np.sqrt(W[a]*W[b]) if W[a]>0 and W[b]>0 else np.nan))
for r in sorted(rows,reverse=True)[:10]: print(r)
x=[r[6] for r in rows if np.isfinite(r[6]) and min(r[4],r[5])>.025]
print(len(x), sorted(x)[-8:])
E
python shared.py
```

```
Exit code 1
040909.A.c06 040909.A.c06cequalpower_C1.sa0 2004-09-09 17:41:34 040909.A.c06cequalpower_C1.sa0        42500             10418  1 10418 -6.500000 5.000000
040909.A.c06 040909.A.c06dequalpower_C1.sa0 2004-09-09 17:58:48 040909.A.c06dequalpower_C1.sa0        49628             12200  1 12200 -6.500000 5.000000
040909.A.c06 040909.A.c06eequalpower_C2.sa0 2004-09-09 18:17:37 040909.A.c06eequalpower_C2.sa0        43632             10701  1 10701 -6.500000 5.000000
040909.A.c06 040909.A.c06gequalpower_C2.sa0 2004-09-09 18:54:06 040909.A.c06gequalpower_C2.sa0        28048             6805  1 6805 -6.500000 5.000000
040909.A.c07 040909.A.c07cequalpower_C1.sa0 2004-09-09 20:42:00 040909.A.c07cequalpower_C1.sa0        53588             13190  1 13190 -6.000000 4.500000
040909.A.c07 040909.A.c07dequalpower_C3.sa0 2004-09-09 21:02:09 040909.A.c07dequalpower_C3.sa0        62892             15516  1 15516 -6.000000 4.500000
Traceback (most recent call last):
  File "/tmp/claude-1001/shared.py", line 6, in <module>
    if r["cell"] in (a,b): print(r["cell"],r["file"],r["time"],r["log"].get("SpikeFilea0"),r["log"]["CellName"],r["log"].get("NumOfChannels"),len(r["spikes"]),r["log"]["StiX"],r["log"]["StiY"])
                                                                                           ~~~~~~~~^^^^^^^^^^^^
KeyError: 'CellName'
```

**Agent calls Bash**

```bash
cd $TMPDIR && . ve/bin/activate && sed -i 's/r\["log"\]\["CellName"\]/r["log"].get("CellName","")[:14]/; s/r\["log"\]\["StiX"\],r\["log"\]\["StiY"\]/r["log"].get("StiX"),r["log"].get("StiY")/' shared.py && python shared.py
```

```
040909.A.c06 040909.A.c06cequalpower_C1.sa0 2004-09-09 17:41:34 040909.A.c06cequalpower_C1.sa0        42500             10418  1 10418 -6.500000 5.000000
040909.A.c06 040909.A.c06dequalpower_C1.sa0 2004-09-09 17:58:48 040909.A.c06dequalpower_C1.sa0        49628             12200  1 12200 -6.500000 5.000000
040909.A.c06 040909.A.c06eequalpower_C2.sa0 2004-09-09 18:17:37 040909.A.c06eequalpower_C2.sa0        43632             10701  1 10701 -6.500000 5.000000
040909.A.c06 040909.A.c06gequalpower_C2.sa0 2004-09-09 18:54:06 040909.A.c06gequalpower_C2.sa0        28048             6805  1 6805 -6.500000 5.000000
040909.A.c07 040909.A.c07cequalpower_C1.sa0 2004-09-09 20:42:00 040909.A.c07cequalpower_C1.sa0        53588             13190  1 13190 -6.000000 4.500000
040909.A.c07 040909.A.c07dequalpower_C3.sa0 2004-09-09 21:02:09 040909.A.c07dequalpower_C3.sa0        62892             15516  1 15516 -6.000000 4.500000
030704.A.g01 030704.A.g01bequalpower_C3.sa0 2003-07-03 23:59:08 030703.A.g01bsequence_C1.sa0        62388             15390  1 15390 3.200000 2.300000
030704.A.g01 030704.A.g01cequalpower_C3.sa0 2003-07-04 00:16:32 030704.A.g01csequence_C1.sa0        63176             15587  1 15587 3.200000 2.300000
030704.A.g01 030704.A.g01eequalpower_C3.sa0 2003-07-04 01:06:58 030704.A.g01eequalpower_C2.sa0        48296             11867  1 11867 3.200000 2.300000
030704.A.g01 030704.A.g01gequalpower_C3.sa0 2003-07-04 01:43:53 030704.A.g01gequalpower_C3.sa0        52148             12830  1 12830 3.200000 2.300000
030704.A.g02 030704.A.g02bequalpower_C3.sa0 2003-07-04 04:25:09 030704.A.g02bequalpower_C3.sa0        44172             10836  1 10836 3.200000 2.300000
030704.A.g02 030704.A.g02cequalpower_C3.sa0 2003-07-04 04:42:21 030704.A.g02cequalpower_C3.sa0        48136             11827  1 11827 3.200000 2.300000
030704.A.g02 030704.A.g02eequalpower_C3.sa0 2003-07-04 05:25:15 030704.A.g02eequalpower_C3.sa0        56068             13810  1 13810 3.200000 2.300000
030704.A.g0
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_code.py <<'E'
import json
P='entries/touryan-2005/reproduce_touryan_2005.ipynb'
nb=json.load(open(P)); C=nb['cells']
src=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a,s.count(a)); put(i,s.replace(a,b))
# item 9: the whole distribution under every seed, with and without the step to all ranks
rep(20,'''print("\\n40 ranks without the step to all ranks, five seeds, cells with two:", [window("strict", "continuous", s)["two"] for s in STEPS],
      "; with it:", [window(40, "continuous", s)["two"] for s in STEPS])''',
'''print("\\n40 ranks without the step to all ranks, five seeds, cells with (one, two, more):")
for o2 in ("continuous", "one"):
    a, b = [[tuple(window(r, o2, s)[q] for q in ("one", "two", "more")) for s in STEPS] for r in ("strict", 40)]
    print(f"  O2 {o2}: without {a}; with it {b}; the same: {a == b}")''')
# item 4: the edge of the tolerance
s=src(23); assert s.count('<= 0.04')==4; s=s.replace('<= 0.04','<= TOL')
s='TOL = 0.04 + 1e-9      # the tolerance, with room for rounding: 0.200 lies exactly on 0.16 + 0.04\n'+s; put(23,s)
rep(32,'print(pd.DataFrame(rows).round(2).to_string(index=False))','''print(pd.DataFrame(rows).round(2).to_string(index=False))
print("Smallest fraction over the readings:", round(min(r["fraction"] for r in rows), 3))''')
# item 3
rep(39,'print(by_reading(quadrature, choices).round(1).to_string(index=False))','''t = by_reading(quadrature, choices)
print(t.round(1).to_string(index=False))
print("\\nReadings whose mean is outside 89.5 +/- 5.8, by O2:", {o2: f"{(~t.in_tol[t.reading.str.contains('O2 ' + o2)]).sum()} of {t.reading.str.contains('O2 ' + o2).sum()}" for o2 in ("continuous", "one")})''')
# item 7
rep(42,'print("\\nFive seeds, equal width:"); print(by_seed(increases, "width").to_string(index=False))','''for b in BINS:
    print("\\nFive seeds, bins:", b); print(by_seed(increases, b).round(3).to_string(index=False))''')
# item 1
rep(73,'print(wide.to_string())','''print(wide.to_string())
none2 = first[first.rate == 2].assign(none=lambda x: x.low40 == 0)
print(f"\\nAt 2 spikes/s no suppressive eigenvector in {none2.none.sum()} of {len(none2)} settings, by sigma {none2.groupby('sigma').none.sum().to_dict()} of 6; "
      f"in the others: {sorted(none2.low40[~none2.none].unique().tolist())}")''')
# item 2
rep(79,'print("\\nThree repeats: seeds of five in which the subunits are found")','''print("\\nSignificant eigenvectors in the normalized analyses, smallest and largest by seed step:")
print(s1[s1.analysis != "no normalization"].groupby(["step", "analysis"]).significant.agg(["min", "max"]).unstack("analysis").to_string())
print("\\nThree repeats: seeds of five in which the subunits are found")''')
# item 8
rep(82,'[["fp_first", "fp_both", "two_or_more", "projection"]].mean().round(3).to_string())','''[["fp_first", "fp_both", "two_or_more", "exactly_two", "projection"]].mean().round(3).to_string())
print("\\nSimulations with exactly two significant eigenvectors, all seeds, by O2 and interval:")
print(s2.groupby(["o2", "interval"]).exactly_two.agg(["sum", "size"]).to_string())
print("Smallest projection by seed step:", s2.groupby("step").projection.min().round(3).to_dict())''')
# seed fix
rep(86,'(c, (k, rd[0], s))' if '(c, (k, rd[0], s))' in src(86) else 'c, (k, rd[0], s)','c, (k, rd[0], pvc2.SEED_STEPS[s])')
# item 10
rep(6,'gain = lead[1]','print("Cells that peak at delay 0 or 1:", int(best.isin([0, 1]).sum()), "of", len(base))\ngain = lead[1]')
new='''# Could two folders hold one neuron? Mean correlation of spikes per image between runs of two cells on the same stimulus, against the
# correlation between repeats of each. "ratio" divides by the geometric mean of the two: near 1 for one neuron with stable responses.
trains = collections.defaultdict(list)
for r in runs:
    if r["movie"] in pvc2.NATURAL:
        trains[r["movie"], r["cell"]].append(r)


def mean_r(x, y=None):
    """Over all pairs of runs, or over the pairs of repeats when only one list is given."""
    q = [(a, b) for i, a in enumerate(x) for b in (x[:i] if y is None else y)]
    return np.mean([np.corrcoef(pvc2.counts(a, 0), pvc2.counts(b, 0))[0, 1] for a, b in q]) if q else np.nan


own = {k: mean_r(v) for k, v in trains.items()}
rows = []
for (e, a), x in trains.items():
    for (f, b), y in trains.items():
        if e == f and a < b:
            u, v = own[e, a], own[f, b]
            rows.append(dict(a=a, b=b, stimulus=e, between=mean_r(x, y), repeats_a=u, repeats_b=v, ratio=mean_r(x, y) / np.sqrt(u * v) if min(u, v) > 0 else np.nan))
print(f"The five highest of {len(rows)} pairs:"); print(pd.DataFrame(rows).nlargest(5, "between").round(3).to_string(index=False))
for c in ("040909.A.c06", "040909.A.c07", "030704.A.g01", "030704.A.g02"):
    rr = sorted((r for r in by_cell[c] if r["movie"] in pvc2.NATURAL), key=lambda r: r["time"])
    print(c, "| natural image runs started", rr[0]["time"], "to", rr[-1]["time"], "| stimulus center", {(float(r["log"]["StiX"]), float(r["log"]["StiY"])) for r in rr},
          "| mean rate", round(cells[c].rate, 1), "spikes/s")
'''
C.insert(15,{"cell_type":"code","id":"possible-shared-neuron","metadata":{"tags":["finding-possible-shared-neuron"]},"execution_count":None,"outputs":[],"source":new.splitlines(True)})
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
head -c 300 entries/touryan-2005/reproduce_touryan_2005.ipynb; tail -c 50 entries/touryan-2005/reproduce_touryan_2005.ipynb | xxd | tail -2
python3 $TMPDIR/edit_code.py && git diff --stat -- entries
python3 - <<'E'
p='entries/touryan-2005/pvc2.py'; s=open(p).read()
a='trains), in place of a number of eigenvectors carried over from the spatial one. Returns'
assert a in s
s=s.replace(a,'trains), in place of a number of eigenvectors carried over from the spatial one. `step` is added to the claim\'s seed\n    (one of SEED_STEPS). Returns')
open(p,'w').write(s)
E
time python tools/entry.py run entries/touryan-2005 2>&1 | tail -20; date -u
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "c000",
   "metadata": {},
   "source": [
    "# Reproducing Touryan, Felsen and Dan (2005) from CRCNS pvc-2\n",
    "\n",
    "**Paper.** Touryan J, Felsen G, Dan Y (2005). Spatial structure of complex cell receptive fields measured with natura00000020: 6f72 6d61 745f 6d69 6e6f 7222 3a20 350a  ormat_minor": 5.
00000030: 7d0a                                     }.
 entries/touryan-2005/reproduce_touryan_2005.ipynb | 73 ++++++++++++++++++++---
 1 file changed, 64 insertions(+), 9 deletions(-)
Installed kernelspec registry-touryan-2005 in executed/touryan-2005/.venv/share/jupyter/kernels/registry-touryan-2005
pass  reproduce_touryan_2005.ipynb  (455 s)

real	7m41.509s
user	26m9.103s
sys	0m34.683s
Tue Dec 22 08:40:57 UTC 2026
```

**Agent**

The first run passed. I'll diff its outputs against the previous run so the text gets written once, before the final required run.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,subprocess,difflib,os
def txt(p):
    out={}
    for c in json.load(open(p))['cells']:
        if c['cell_type']=='code':
            out[c['id']]=(c['metadata'].get('tags'),''.join(''.join(o.get('text') or o.get('data',{}).get('text/plain','')) for o in c['outputs']))
    return out
new=txt('executed/touryan-2005/reproduce_touryan_2005.ipynb')
# previous outputs from the dump made before the run
t=os.environ['TMPDIR']; old=''.join(open(f'{t}/nb_{a}.txt').read() for a in (0,17,34,50,68,80))
seen=set(old.splitlines())
for i,(k,(tag,s)) in enumerate(new.items()):
    d=[l for l in s.splitlines() if l.strip() and l not in seen]
    if d: print('\n##',k,tag); print('\n'.join(d)[:5000])
E
```

```
## c001 None
219 runs and 6 natural image stimuli loaded in 5 s

## c006 ['sanity']
Cells that peak at delay 0 or 1: 34 of 40

## possible-shared-neuron ['finding-possible-shared-neuron']
The five highest of 478 pairs:
           a            b      stimulus  between  repeats_a  repeats_b  ratio
040909.A.c06 040909.A.c07 Equalpower_C1    0.190      0.259        NaN    NaN
030704.A.g01 030704.A.g02 Equalpower_C3    0.081      0.053      0.301  0.637
030701.A.a01 030702.A.a02 Equalpower_C1    0.054      0.117      0.061  0.640
030924.A.b11 031023.A.c04 Equalpower_C3    0.038      0.139      0.045  0.484
030704.A.g02 030925.A.d04 Equalpower_C3    0.034      0.301      0.156  0.157
040909.A.c06 | natural image runs started 2004-09-09 17:41:34 to 2004-09-09 18:54:06 | stimulus center {(-6.5, 5.0)} | mean rate 10.0 spikes/s
040909.A.c07 | natural image runs started 2004-09-09 20:42:00 to 2004-09-09 21:02:09 | stimulus center {(-6.0, 4.5)} | mean rate 14.3 spikes/s
030704.A.g01 | natural image runs started 2003-07-03 23:59:08 to 2003-07-04 01:43:53 | stimulus center {(3.2, 2.3)} | mean rate 13.9 spikes/s
030704.A.g02 | natural image runs started 2003-07-04 04:25:09 to 2003-07-04 06:37:15 | stimulus center {(3.2, 2.3)} | mean rate 11.8 spikes/s

## c017 None
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/touryan-2005/reproduce_touryan_2005.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
    if c['id']=='c039': print(i,s[s.index('Five seeds'):][:1800])
    if c['id']=='c076a': print(i,s)
    if any(o.get('output_type')=='error' for o in c.get('outputs',[])): print('ERR',i)
E
grep -n "Verif\|verifier\|round" entries/touryan-2005/README.md; cat papers/datasets/touryan-2005.yaml; git log --oneline | head -3; ls attempts | head -3; grep -n "round 2\|Round 2" attempts/*.yaml | head -4
```

```
43 Five seeds, bins: width
 seed_step  cells  cells_all_increase  fraction  fits  fits_increasing
         0     19                  19       1.0    82               82
      1000     20                  20       1.0    88               88
      2000     19                  19       1.0    84               84
      3000     20                  20       1.0    92               92
      4000     20                  20       1.0    86               86

Five seeds, bins: number
 seed_step  cells  cells_all_increase  fraction  fits  fits_increasing
         0     19                  19       1.0    82               82
      1000     20                  20       1.0    88               88
      2000     19                  19       1.0    84               84
      3000     20                  20       1.0    92               92
      4000     20                  20       1.0    86               86

Five seeds, bins: weighted
 seed_step  cells  cells_all_increase  fraction  fits  fits_increasing
         0     19                  19       1.0    82               82
      1000     20                  20       1.0    88               88
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_text.py <<'E'
import json
P='entries/touryan-2005/reproduce_touryan_2005.ipynb'
nb=json.load(open(P)); C=nb['cells']
def rep(a,b):
    hits=[c for c in C if c['cell_type']=='markdown' and a in ''.join(c['source'])]
    assert len(hits)==1,(a,len(hits))
    s=''.join(hits[0]['source']); assert s.count(a)==1
    hits[0]['source']=s.replace(a,b).splitlines(True)
rep("The values peak at delay 1, the paper's 41.8 ms, or at delay 0 (the image on screen at the spike) in most cells,","The values peak at delay 1, the paper's 41.8 ms, in 20 of 40 cells and at delay 0 (the image on screen at the spike) in 14,")
rep("nothing in the files says whether they hold the same neuron, and each folder is counted as a cell.",
"""nothing in the files says whether they hold the same neuron, and each folder is counted as a cell. The correlations do not settle it. Runs of c06 and c07 correlate at 0.19 on
average, against 0.26 between repeats of c06; c07 has no repeat to compare with. For g01 and g02 the correlation is 0.64 of what their own repeats allow, but two
cells recorded on different days (030701.A.a01 and 030702.A.a02) also reach 0.64, so similar tuning can give as much. In each pair the second folder was recorded two to three hours after the first.""")
rep("Taking the 40 without the step to all ranks changes nothing under any seed.","Taking the 40 without the step to all ranks changes none of the counts (one, two or more), under any seed and either reading of O2.")
rep("""reading has both values in tolerance, and with the interval over all ranks and that reading of O2 neither is. The five seeds agree.""",
"""reading has both values in tolerance. With the interval over all ranks and that reading of O2 the fraction with more than two is far above (0.55 to 0.60), and the fraction with one lies exactly on
the limit for the cells with correlated repeats (2 of 10, 0.20) and beyond it for all cells (3 of 11). The five seeds agree.""")
rep("and at least 0.95 of the cells do under\nevery reading and seed.","and at least 18 of 19 (0.947) or a larger fraction do under\nevery reading and seed.")
rep("""per-cell values, all but one within 10 degrees of 90 for the summed profiles, say more.""",
"""per-cell values, all but one within 10 degrees of 90 for the summed profiles, say more.

The outcome also depends on O2, the scale of the components beyond the cutoff. With the continuous scale, the main reading, all 16 combinations of the other readings are within tolerance. With the unit scale 5 of 16 are
not: 83.6 degrees with 40 ranks, all cells, the summed profile and the shared center, and 98.7 and 99.3 with all ranks and the summed profile, where only two cells are left. Under the five seeds the
summed profiles stay within tolerance (85.7 to 86.3); for the cuts one seed gives 82.8 (shared center) and 82.9 (separate fits), just outside.""")
rep("with either kind of bin and with weighted fits, and under\nall five seeds.","with either kind of bin and with weighted fits, and so do all fits\nunder the four other seeds with each of the three.")
rep("passes both criteria at the 100% cutoff, with either interval and under all five\nseeds.","passes both criteria at the 100% cutoff under all five\nseeds. Its interval is that of all ranks under both readings (see below), so the two readings are one computation for this cell and not two confirmations.")
rep("At 2 spikes/s there are none in 8 settings, all with sigma at 1 or 3 times the mean suppressive drive, and\nsome in the 16 others,","At 2 spikes/s there are none in 9 settings, all with sigma at 1 or 3 times the mean suppressive drive (3 and 6 of them), and\ntwo in the 15 others,")
rep("In every normalized\nanalysis more than two eigenvectors are significant (4 to 11), the false positives of the next claim.","In every normalized\nanalysis at the claim's seed more than two eigenvectors are significant (4 to 11), the false positives of the next claim. Under the four other seeds the number runs from 2 to 20.")
rep("the subunits' projection on them is at least 0.94.","the subunits' projection on them is at least 0.937 (0.935 under the other seeds).")
rep("no simulation gave exactly two.","no simulation gave exactly two, under any of the five seeds.")
rep("and 0.83 to 0.84 under the other four.","and 0.83 to 0.86 under the other four.")
rep("then have no counterpart (0.04 to 0.16), as fewer eigenvectors pass in those cells.","then have no counterpart (0.04 to 0.16), as fewer eigenvectors pass in those cells; under the other seeds four to six are lost.")
rep("the counts of Figure 2E are not.","the counts of Figure 2E are not, and the mean phase difference leaves its tolerance under some readings with the unit scale.")
rep("Some log files name another file than the one they\nbelong to.","Some log files name another file than the one they\nbelong to. Two pairs of folders respond alike, and nothing says whether each pair is one neuron.")
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
p='entries/touryan-2005/README.md'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r("that the spikes follow the images at the paper's delay; that no run is deposited twice.",
"that the spikes follow the images (the response at the paper's delay\nis above the reference delays in 31 of 40 cells, and 14 cells peak with the image on screen at the spike, delay 0); that no run is deposited twice.")
i=s.index("The verifier of round 1 agreed"); j=s.index("Checks made:")
s=s[:i]+"""The verifier agreed with every outcome but one, in both rounds: it would call the spatiotemporal claim partially reproduced, as four of five
seeds fall below the limit. The outcome is kept because the criterion is met at the claim's own seed.

"""+s[j:]
open(p,'w').write(s)
E
python3 $TMPDIR/edit_text.py && git diff entries/touryan-2005/README.md | cat
python3 - <<'E'
import yaml
p='attempts/touryan-2005-01.yaml'; s=open(p).read(); d=yaml.safe_load(s)
for w in (100,105,110,115,120):
    print(w, yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)==s)
E
```

```
diff --git a/entries/touryan-2005/README.md b/entries/touryan-2005/README.md
index 43845b6a..b1643d20 100644
--- a/entries/touryan-2005/README.md
+++ b/entries/touryan-2005/README.md
@@ -34,11 +34,12 @@ The counts of significant eigenvectors rest on an assumption: the interval of th
 over the 40 largest eigenvalues, those its Figure 2A shows. It was chosen after a first run over all ranks gave
 few cells with any. Every claim that uses it is shown under both readings, and the counts under other windows and data too.
 
-The verifier of round 1 agreed with every outcome but one: it would call the spatiotemporal claim partially reproduced, as four of five
+The verifier agreed with every outcome but one, in both rounds: it would call the spatiotemporal claim partially reproduced, as four of five
 seeds fall below the limit. The outcome is kept because the criterion is met at the claim's own seed.
 
 Checks made: the images' number, size, contrast and mean against the paper; the length of every run against the image
-duration in its log; spike order; that the spikes follow the images at the paper's delay; that no run is deposited twice.
+duration in its log; spike order; that the spikes follow the images (the response at the paper's delay
+is above the reference delays in 31 of 40 cells, and 14 cells peak with the image on screen at the spike, delay 0); that no run is deposited twice.
 
 - `reproduce_touryan_2005.ipynb`: the analysis. It takes about eight minutes on four processors.
 - `pvc2.py`: loading the logs, spikes and stimuli, the spike-triggered analysis with its significance criteria,
100 True
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_rec.py <<'E'
import json,yaml
P='entries/touryan-2005/reproduce_touryan_2005.ipynb'
t=open(P).read()
for a,b in (("In each pair the second folder was recorded two to three hours after the first.","In each pair the first run of the second folder began two to three hours after the last run of the first."),
            ("and at least 18 of 19 (0.947) or a larger fraction do under","and 0.947 of the cells or more (18 of 19 at the lowest) do under")):
    assert t.count(a)==1,a; t=t.replace(a,b)
json.loads(t); open(P,'w').write(t)
p='attempts/touryan-2005-01.yaml'; d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}
def n(c,a,b):
    s=O[c]['notes']; assert s.count(a)==1,(c,a); O[c]['notes']=s.replace(a,b)
n('fig2e-one-or-more-than-two','over all ranks with the unit scale neither is.','over all ranks with the unit scale the fraction with one is 0.200 for the cells with correlated repeats, exactly on the limit, and 0.273 for all cells, and the fraction with more than two is 0.55 to 0.60.')
n('fig2d-linear-rf-no-structure','and in at least 95% under every reading and in 18 of 19 under every seed.','in at least 94.7% (18 of 19) under every reading, and in 18 of 19 under every seed.')
n('fig3a-quadrature-phase','for the cuts one seed gives 82.8, outside.','for the cuts one seed gives 82.8 (shared center) and 82.9 (separate fits), outside. The result depends on the scale beyond the cutoff (O2). With the continuous scale all 16 combinations of the other readings are within tolerance; with the unit scale 5 of 16 are not, 83.6 with 40 ranks, all cells, the summed profile and the shared center, and 98.7 and 99.3 with all ranks and the summed profile, from two cells.')
O['fig3a-quadrature-phase']['deviations'].insert(2,'Assumption. The components beyond the cutoff keep the scale at the cutoff (O2 reading b) in the main result, as Figure 5A shows the power falling smoothly from the edge of the normalized range. The unit scale is shown, and some of its readings leave the tolerance.')
n('fig3b-polarity-invariant-response','with equal-width, equal-number and weighted bins, and under all five seeds.','with equal-width, equal-number and weighted bins, and all fits do under the four other seeds with each of the three.')
n('fig8e-no-suppressive-eigenvectors','has a suppressive eigenvalue by both criteria, with the interval from the 40 smallest or from all ranks and under all five seeds.','has a suppressive eigenvalue by both criteria, under all five seeds. For this cell the reading with the 40 smallest falls back to all ranks, so the two readings are one computation.')
n('fig8bc-simulated-suppression-needs-spikes','At 2 spikes/s there are none in 8, all with sigma 1 or 3, and two in the other 16.','At 2 spikes/s there are none in 9, all with sigma 1 (3) or 3 (6), and two in the other 15.')
n('methods-spatiotemporal-same-profile',"0.828, 0.828, 0.828 and 0.843 under the others,","0.828, 0.858, 0.828 and 0.843 under the others,")
n('methods-spatiotemporal-same-profile',"3 of the 24 eigenvectors then have no counterpart.","3 of the 24 eigenvectors then have no counterpart (4 to 6 under the other seeds).")
n('figs1-normalization-needed','With normalization 4 to 11 eigenvectors are significant.',"With normalization 4 to 11 eigenvectors are significant at the claim's seed, and 2 to 20 under the four others.")
n('figs2-second-criterion-reduces-false-positives','is at least 0.937.','is at least 0.937 (0.935 under the other seeds).')
n('figs2-second-criterion-reduces-false-positives','No simulation gave exactly two.','No simulation gave exactly two, under any seed.')
d['findings'].append(dict(kind='metadata_insufficient',severity='minor',notebook='reproduce_touryan_2005.ipynb',output='finding-possible-shared-neuron',
 statement="Do folders 040909.A.c06 and 040909.A.c07, or 030704.A.g01 and 030704.A.g02, hold the same neuron? Nothing in the files says. Runs of c06 and c07 on the same images correlate at 0.19 on average (up to 0.193), against 0.26 between repeats of c06. Runs of g01 and g02 correlate at 0.08 on average (up to 0.107), which is 0.64 of what their own repeats allow. Two cells recorded on different days also reach 0.64, so similar tuning could explain it. This attempt counts each folder as a cell."))
R=d['verifications'][0]; assert 'commit 30ba36c7' in R['reviewed']
R['reviewed']+=' Cell numbers in the reasons are those of that notebook.'
same='No change of outcome. '
v=[]
def add(cs,ok,out,reason,resp):
    for c in cs.split(): v.append(dict(claim=c,agrees=ok,outcome=out,reason=reason,response=resp))
add('fig2e-two-significant-eigenvectors',True,'partially_reproduced','The 40-rank window and pooling are stated. The window is reasonable but post hoc. The outcome holds for 30 to 50 ranks; 60 ranks gives 6/8, in tolerance (cell 20). `seed_sensitive` is right: one seed gives 0.650.',same+'The sentence that the step to all ranks changes nothing under any seed was backed only by the cells with two. The numbers with one, two and more are now printed for every seed and both readings of O2, and are the same.')
add('fig2e-one-or-more-than-two',True,'partially_reproduced','Same assumptions, stated. One of the two values is in tolerance. The criterion has no partial rule. For the cells with correlated repeats, 2/10 = 0.200 lies exactly on the limit 0.16 + 0.04. Cell 23 prints False only through floating-point rounding. "No reading has both" still holds.',same+'The comparison now allows for rounding, and the conclusion and notes say that this fraction lies exactly on the limit.')
add('fig2c-oriented-on-off-subregions',True,'reproduced','The criterion says little: 98% of random trains pass. The added measures and the images carry the claim (cells 28, 29).','No change.')
add('fig2d-linear-rf-no-structure',True,'reproduced','Agreed without comment on the outcome. On the text, "at least 0.95 of the cells do under every reading and seed": 18/19 is 0.947.',same+'The notebook and notes now give 0.947, and the smallest fraction is printed.')
add('fig3a-gabor-profiles',True,'reproduced','Better supported than in round 1: none of 20 random samples passes (cell 36).','No change.')
add('fig3a-quadrature-phase',True,'reproduced','The sign and window assumptions are stated and reasonable. The dependence on O2 is not stated: neither cell 40 nor the notes says that some readings with the unit scale (O2 `one`) leave the tolerance (cell 39). With 40 ranks, all cells, summed profile and shared center, the mean is 83.6. With all ranks and the summed profile it is 98.7 and 99.3, from two cells. Cell 40 also omits the seed that gives 82.8 and 82.9 for the cuts.',same+'The conclusion and notes now state the dependence on O2 and the seed, the number of readings outside the tolerance is printed, and O2 is listed as an assumption of this outcome.')
add('fig3b-polarity-invariant-response',True,'reproduced','Stated and reasonable. "and under all five seeds": cell 42 prints the seeds for equal-width bins only.',same+'The five seeds are now printed for all three kinds of bin, and every fit increases.')
add('fig3b-exponent',True,'reproduced','Stated and reasonable.','No change.')
add('fig4b-preferred-orientation fig4b-tuning-bandwidth fig4-tuning-curve-dot-product',True,'blocked','`CRFDirection` is not measured tuning (cell 48).','No change.')
add('fig5b-subregions-widen-at-low-cutoff',True,'reproduced','Agreed without comment on this claim.','No change.')
add('fig5c-orientation-tuning-stable',True,'reproduced','fig5c passes by a small margin (3.42 against 3.6).','No change. The conclusion already states the small margin.')
add('fig5d-spatial-frequency-bias',True,'reproduced','Agreed without comment on this claim.','No change.')
add('fig6a-prediction-below-upper-bound',True,'reproduced','Also holds with selection from the training images alone (cell 61).','No change.')
add('fig6b-eigenvectors-beat-linear-rf',True,'reproduced','Stated and reasonable. Also holds with training-only selection (cell 65).','No change.')
add('fig7-firing-rate-not-different fig7-burst-fraction-not-different fig7-signal-to-noise-higher-natural fig7-success-rate fig7c-preferred-orientation-agrees fig7c-spatial-frequency-depends-on-cutoff fig7-linear-rf-no-structure',True,'blocked','Agreed without comment.','No change.')
add('fig8e-no-suppressive-eigenvectors',True,'not_reproduced',"Stated and reasonable. Taking the interval over all ranks is the paper's literal wording, and it gives this outcome under all five seeds. On \"with either interval\": for 030702.A.a03 the 40-rank reading falls back to all ranks, so the two are one computation, not two confirmations. What remains: it rests on one 87 spikes/s cell whose lowest eigenvector does not come back between halves of the images.",same+'The conclusion and notes now say that the two readings are one computation for this cell. That it rests on this one cell was already stated.')
add('fig8bc-simulated-suppression-needs-spikes',True,'blocked','One count in the fig8bc notes is wrong. The table in cell 73 has 9 settings with none (3 at sigma 1, 6 at sigma 3) and 15 others. The 7 of 24 and the outcome are unaffected. The criterion does not ask for recovery, although its statement does.',same+'Corrected to 9 and 15 in the notebook and the notes, and the count is now printed. The gap in the criterion was already asked in questions/touryan-2005.yaml.')
add('fig8d-many-suppressive-subunits-missed',True,'blocked','Agreed without comment on this claim.','No change.')
add('methods-spatiotemporal-same-profile',False,'partially_reproduced',"I would still give partially_reproduced. \"Reproduced\" is defensible by the letter: 0.913 at the claim's seed, and no partial rule. The new test weakens the claim: 0.828 to 0.843 under the other four seeds, and 3 of 24 eigenvectors lost (cell 86). The assumptions and my disagreement are recorded correctly. Also, `spatiotemporal_test` is called with the seed index (0 to 4), while the table in cell 86 labels the rows 1000 to 4000.","Kept as reproduced, with the disagreement recorded, as the criterion is met at the claim's own seed and has no partial rule. The test now uses the seed plus 1000 to 4000 as labelled. The claim's seed still gives 0.913, and the others give 0.828 to 0.858 in place of 0.828 to 0.843.")
add('figs1-normalization-needed',True,'partially_reproduced','The 100% cutoff is stated and reasonable. "In every normalized analysis more than two eigenvectors are significant (4 to 11)" holds only at the claim\'s seed. Cell 79 prints a normalized simulation with exactly two (seed step 1000, 2 spikes/s, 100%).',same+"The sentence and the notes are now limited to the claim's seed, and the range under each seed is printed (2 to 20 under the others).")
add('figs2-second-criterion-reduces-false-positives',True,'reproduced','Agreed without comment on the outcome. "no simulation gave exactly two": cell 82 prints this only for the claim\'s seed, not for the four other seeds.',same+'It is now printed for all five seeds, and no simulation gave exactly two.')
order=[o['claim'] for o in d['outcomes']]; assert sorted(x['claim'] for x in v)==sorted(order); v.sort(key=lambda x:order.index(x['claim']))
d['verifications'].append(dict(date='2026-12-22',kind='agent',by=R['by'],
 reviewed='Round 2. The full executed notebook after the round-1 revision, with its conclusions and summary, the helper module, the claims file, the README and this record. The verifier did not re-run the notebook. Cell numbers in the reasons count from 0 in that notebook; a cell added after cell 14 in reply moves the later ones up by one. No finding was rated critical, and the verifier would raise none to critical.',results=v))
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True))
E
python3 $TMPDIR/edit_rec.py && git diff attempts | grep '^-' | head -80; git diff | grep '^+' | grep -n "—\|\brather\b"
date -u; python tools/entry.py check entries/touryan-2005
```

```
--- a/attempts/touryan-2005-01.yaml
-    in tolerance; over all ranks with the unit scale neither is. The five seeds give 0.150 to 0.158 and
-    0.200 to 0.300. Question for the authors. Over which eigenvalue ranks were the mean and SD of the
-    neighbor differences taken, and how were the components beyond the cutoff scaled?
-  notes: The linear RF is within the mean + 10 SD of random spike trains in 18 of 19 cells, and in at
-    least 95% under every reading and in 18 of 19 under every seed. The exception is 030709.A.b02 (13.9
-    SD). Three cells are beyond 5 SD and seven beyond 3 SD.
-    to 86.1 for the summed profiles; for the cuts one seed gives 82.8, outside. Question for the authors.
-    Which sign convention was used for the eigenvectors, and what was the phase measured from?
-    and under all five seeds. The mean rate beyond a contrast of 0.02 exceeds that of the middle bin on
-    81 of 82 sides (0.99 to 1.68 times). With the interval over all ranks and the unit scale, one of 10
-    or 11 cells has a decreasing fit with equal-number bins (partially reproduced). Question for the authors.
-    Over which eigenvalue ranks were the mean and SD of the neighbor differences taken, and how were the
-    components beyond the cutoff scaled?
-    with the interval from the 40 smallest or from all ranks and under all five seeds. It fires at 87
-    spikes/s, and nothing says it was in the paper's sample; without it no cell has one at the claim's
-    seed. The four other seeds give 1, 4, 3 and 2 cells (1, 3, 2 and 2 with all ranks). Nine cells have
-    eigenvalues below the first bound alone. At the 35% cutoff no cell has any. The eigenvalue is 0.854
-    against a bound of 0.910. Its eigenvector alternates in sign from pixel to pixel and does not come
-    back between halves of the images (|cosine| 0.08, 0.07 expected by chance), but at this cutoff the
[... 21 more lines not kept]
```

**Agent**

Checks pass. I'll fix two small note details, then do the required full re-run. It's one notebook that already uses all four processors, so splitting it wouldn't help.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
p='attempts/touryan-2005-01.yaml'; d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}
def n(c,a,b):
    s=O[c]['notes']; assert s.count(a)==1,(c,a); O[c]['notes']=s.replace(a,b)
n('fig3a-quadrature-phase','the mean is 85.7 to 86.1 for the summed profiles','the mean is 85.7 to 86.3 for the summed profiles')
n('fig3b-polarity-invariant-response','a decreasing fit with equal-number bins','a decreasing fit with equal-number and with weighted bins')
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True))
E
python tools/entry.py all entries/touryan-2005 2>&1 | tail -8; date -u
python3 - <<'E'
import json,os,re
nb=json.load(open('executed/touryan-2005/reproduce_touryan_2005.ipynb'))
t=lambda c:''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
by={c['id']:t(c) for c in nb['cells'] if c['cell_type']=='code'}
for k,pats in {'c019a':['the same'],'c030':['Smallest'],'c036':['outside 89.5',r'^ +2000'],'c064':['At 2 spikes','exactly two'],'c070':['^[0-4]0* '],'c073':['Smallest'],'c076a':['^continuous','^ +one'],'possible-shared-neuron':['040909.A.c06 040','030704.A.g01 030','030701']}.items():
    print('##',k); [print(l) for l in by[k].splitlines() if any(re.search(p,l) for p in pats)]
print('errors',sum(o.get('output_type')=='error' for c in nb['cells'] for o in c.get('outputs',[])))
E
git status --short | grep -v '^??'
```

```
Installed kernelspec registry-touryan-2005 in executed/touryan-2005/.venv/share/jupyter/kernels/registry-touryan-2005
0 error(s)
pass  reproduce_touryan_2005.ipynb  (455 s)
Tue Dec 22 08:50:20 UTC 2026
## c019a
  O2 continuous: without [(3, 12, 4), (3, 12, 5), (3, 11, 5), (3, 11, 6), (3, 13, 4)]; with it [(3, 12, 4), (3, 12, 5), (3, 11, 5), (3, 11, 6), (3, 13, 4)]; the same: True
  O2 one: without [(5, 12, 3), (4, 13, 2), (4, 13, 2), (5, 13, 2), (4, 13, 2)]; with it [(5, 12, 3), (4, 13, 2), (4, 13, 2), (5, 13, 2), (4, 13, 2)]; the same: True
## c030
Smallest fraction over the readings: 0.947
## c036
Readings whose mean is outside 89.5 +/- 5.8, by O2: {'continuous': '0 of 16', 'one': '5 of 16'}
      2000     11  85.7 10.3    85.9      83.4       96.6    True             False
      2000     11  85.9 9.9    86.2      83.6       96.4    True             False
      2000     11  82.8 11.8    88.1      80.1       99.9   False             False
      2000     11  82.9 11.6    88.1      80.3       99.7   False             False
## c064
At 2 spikes/s no suppressive eigenvector in 9 of 24 settings, by sigma {0.1: 0, 0.3: 0, 1.0: 3, 3.0: 6} of 6; in the others: [2]
low40: exactly two at 15 spikes/s and none at 2 in 7 of 24 settings; by sigma {0.1: 0, 0.3: 0, 1.0: 2, 3.0: 5} of 6
low_all: exactly two at 15 spikes/s and none at 2 in 7 of 24 settings; by sigma {0.1: 0, 0.3: 0, 1.0: 2, 3.0: 5} of 6
## c070
[... 30 more lines not kept]
```

**Agent**

The round-2 revision is finished. No outcome changed and none is proposed, so no third round is needed. The 29 claims stay at 13 reproduced, 3 partially reproduced, 1 not reproduced and 12 blocked. `entry.py all` passes with 0 errors, and the conclusions I edited match the new numbers. Nothing is committed.

**Disagreement:** the verifier would still call `methods-spatiotemporal-same-profile` partially reproduced. I kept it as reproduced because the criterion has no partial rule and is met at the claim's own seed (0.913 against 0.9). The other four seeds fall below the limit, and the record says so.

## Corrected
- **fig8bc:** at 2 spikes/s, 9 settings have no suppressive eigenvector and 15 have two (the text said 8 and 16).
- **figs1:** "4 to 11 significant eigenvectors" is now limited to the claim's seed. The other seeds give 2 to 20.
- **fig3a-quadrature-phase:** the text now says the result depends on how components beyond the cutoff are scaled. With the unit scale, 5 of 16 readings leave the tolerance; with the main scale, none do. The seed that gives 82.8 and 82.9 is also stated.
- **fig8e:** the two interval readings are the same computation for the one failing cell, so they no longer count as two confirmations.
- **Spatiotemporal test seeds:** the code used 0 to 4 where the table said 0 to 4000. With that fixed, the other seeds give 0.828 to 0.858 (previously 0.828 to 0.843).
- **Smaller wording:** I also fixed the 0.200 that sits exactly on a tolerance limit, 0.947 written as 0.95, and the README's timing check.

## Added
- **Output for all five seeds:** the notebook now prints the counts with and without the fallback to all ranks, the contrast fits for all three kinds of bin, and how often exactly two eigenvectors are significant in the figs2 simulations.
- **Finding 11:** this asks whether two pairs of folders each hold one neuron. The correlations don't settle it. The verifier suggested leaving it unrated, but the entry check requires a severity for findings about the data, so I rated it `minor`.
- **Round 2 record:** every claim has the verifier's reason and my reply. No finding was rated critical, so there were none to review.

## Not done
- **No new reader question:** the verifier found no misreading of the paper. The fig8bc gap was already asked, and the rank window is a question for the paper's authors.
- **Still open:** the rank window was chosen after seeing the data, fig8e rests on one cell, and simple cells, the paper's own sample and Figures S1 and S2 are unavailable. All of this is disclosed.

The new notebook cell moves cells after number 14 up by one; the record notes this for the verifier's cell references.

## End of run

29 turns, 19 minutes, $2.77 at API prices, result: success.
