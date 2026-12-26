# glassburn-2026 · author-revise-1 · run 51793384192

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat transcripts/glassburn-2026/verifier-1-report.md; ls -R entries/glassburn-2026 | head -80; ls transcripts/glassburn-2026 paper questions
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bdaa1427-8398-413a-a42a-8375a3998924/tool-results/b5zv2tgl4.txt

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
Fri Dec 25 13:42:17 UTC 2026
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
[... 459 more lines not kept]
```

**Agent calls Bash**

```bash
wc docs/protocol.md; head -c 25000 docs/protocol.md | tail -c +2000
```

```
819  8295 50016 docs/protocol.md

when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +25000 docs/protocol.md
```

```
ents.in`, one or more notebooks, and usually a helper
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
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
  the notes. The outcome is the one under the claim's own seed: the criterion
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/glassburn-2026/entry.yaml entries/glassburn-2026/README.md; ls attempts | grep glassburn; ls questions/README.md; ls executed | grep glassburn; ls claims | grep glassburn; wc attempts/glassburn* claims/glassburn* entries/glassburn-2026/*
```

```
schema_version: 1
name: glassburn-2026
type: reproduction
title: Hippocampal inhibition of the supramammillary area (Glassburn et al. 2026)
description: Tests the findings of Glassburn and colleagues (2026) on dandiset 001510, which holds patch-clamp recordings
  of 236 supramammillary cells with light activation of hippocampal inhibitory fibres, and 160 image stacks of hippocampal
  SST+ and NOS+ terminals in 16 mice. It recomputes the terminal counts and their ANOVA, the share of cells that
  receive inhibition by marker, projection and firing pattern, and the size, latency and block of the light-evoked
  currents. The histology and tracing of Figures 1, A1 and A3 are not in the dandiset.
license: Apache-2.0
python: '3.13'
notebooks:
- path: reproduce_glassburn_2026.ipynb
  title: Reproducing Glassburn et al. (2026) from dandiset 001510
  runtime_minutes: 9
helpers:
- sum_cells.py
related:
- id: dandi:001510/0.260915.2135
  relation: uses_data
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 45000 attempts/glassburn-2026-01.yaml | head -c 24000
```

```
schema_version: 3
id: glassburn-2026-01
datasets:
- archive: dandi
  id: '001510'
  version: 0.260915.2135
  doi: 10.48324/dandi.001510/0.260915.2135
  relation: primary
paper: doi:10.1113/jp291809
date: 2026-12-25
entry: glassburn-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 391 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24000 attempts/glassburn-2026-01.yaml
```

```
rs, how long after the application was a response
    judged?
  deviations:
  - Eliminated means fewer than five sweeps with a deflection above 4 SD at a consistent latency, among the last
    ten sweeps up to 5 minutes after the application. The threshold is ours.
  - The first four sweeps (40 s) after the application are left out as wash-in. Assumed, because the paper gives
    no time for it (Slice electrophysiology recordings) and a bath-applied drug does not act at once. The choice
    was made after seeing that one cell fails without it.
  - Some cells were held at other potentials than -60 mV during gabazine; the sweeps before it at the same potential
    are the comparison.
- claim: figa5b-rmp-inward-outward-similar
  outcome: reproduced
  notebook: reproduce_glassburn_2026.ipynb
  output: claim:figa5b-rmp-inward-outward-similar
  notes: -64.7 mV (23 inward) and -64.9 mV (9 outward), P = 0.983. Without cells firing at rest -68.0 and -66.5
    mV, P = 0.681. The paper uses 21 inward responses.
  deviations:
  - The dataset holds no resting potentials. The median voltage before the step in the first sweep of the cell's
    first current-clamp recording is used instead of the value at break-in (Slice electrophysiology recordings,
    paragraph 4).
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 27000 entries/glassburn-2026/sum_cells.py
```

```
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
- Paired pulse ratio (A2 - A1) / (A2 + A1) on amplitudes including failed release (same paragraph).
- Sweeps used for amplitudes: the authors' own notes in sourcedata/file_organization.xlsx (FileNotes).
Taken from the data, and checked in the notebook:
- sweep length 1.0 s (2022 and 2023) or 1.5 s (2025) in current-clamp files, and the step's position.
[... 546 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27000 entries/glassburn-2026/sum_cells.py; ls -la executed/glassburn-2026; which python uv; ls ~/.cache 2>/dev/null; ls questions | head -3; cat questions/README.md
```

```
li, si = e("line", "SST"), e("site", "dHi")
    x = {"intercept": np.ones(len(m)), "line": li, "site": si, "line x site": li * si}
    if full:
        x.update(sex=e("sex", "F"), virus=e("virus", "mDlx"))
    return pd.DataFrame(x, index=m.index)


def orth(c):
    return np.linalg.qr(c)[0]


def contrasts(rois=10, matlab=False):
    """Within-mouse contrasts: the mean, anterior against posterior, and the mediolateral factor. The latter is
    orthogonal to the mean, or, with matlab=True, effect coded over the unequal numbers of ROIs, which is not."""
    reg = REGION if rois == 10 else np.array(["ipsi", "medial", "contra"] * 2)
    ap = np.r_[np.ones(rois // 2), -np.ones(rois // 2)][:, None]
    d = np.stack([(reg == "ipsi") * 1.0 - (reg == "contra"), (reg == "medial") * 1.0 - (reg == "contra")], 1)
    ml = orth(d) if matlab else orth(np.c_[np.ones(rois), d])[:, 1:]
    return {"mean": orth(np.ones((rois, 1))), "anterior-posterior": orth(ap), "mediolateral": ml}

[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; echo $TMPDIR; cat > $TMPDIR/w/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); out=[]
for i,c in enumerate(nb['cells']):
    out.append(f"\n##### [{i}] {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        out.append('>>> '+''.join(t))
s='\n'.join(out); open(sys.argv[2],'w').write(s); print(len(s))
E
python $TMPDIR/w/dump.py executed/glassburn-2026/reproduce_glassburn_2026.ipynb $TMPDIR/w/nb.txt; head -c 29000 $TMPDIR/w/nb.txt
```

```
/tmp/claude-1001
169325

##### [0] markdown 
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
[... 370 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29000 $TMPDIR/w/nb.txt | head -c 29000
```

```
with SST higher. It stays significant with manual NOS counts and with both recounts from the masks. The size of the difference rests on the
automated counts: the manual counts of the NOS mice are about four times as high (29.6 against 7.8 puncta per ROI), and
with them the dorsal NOS+ mean (33.1) is not below the dorsal SST+ mean (26.0), so the line effect then comes from the
ventral scheme.

##### [11] markdown 
### Ventral SST+ cells give the densest innervation (`fig2d-ventral-sst-densest`)

> SST + vHi inhibitory projections showed the densest innervation of the SuM relative to all other schemes

##### [12] code ['claim:fig2d-ventral-sst-densest']
ORDER = [("SST", "vHi"), ("SST", "dHi"), ("NOS", "dHi"), ("NOS", "vHi")]
PAPER = dict(zip(ORDER, ((79.0, 5.7), (26.0, 7.1), (9.7, 2.5), (5.9, 1.6))))
m = auto.groupby(["line", "site", "mouse"]).n.mean()
for k in ORDER:
    print(k, f"mean {m[k].mean():.2f}, SEM {m[k].sem():.2f}, mice {sorted(m[k].round(1))}; paper {PAPER[k][0]} +- {PAPER[k][1]}; within tolerance: {abs(m[k].mean() - PAPER[k][0]) <= PAPER[k][1]}")
r = A["automated", "10 values", "orthogonal"]
print(f"site F = {r.loc['site', 'F']:.2f} (P = {r.loc['site', 'p']:.2g}); line x site F = {r.loc['line x site', 'F']:.2f} (P = {r.loc['line x site', 'p']:.2g})")

y, mm = sc.puncta_wide(auto)
[... 478 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58000 $TMPDIR/w/nb.txt | head -c 29000
```

```
te  -1.0   10.0    8.0 -59.97   123.67   419.79     392.99           0.30   167.70 -0.89      -0.92      -0.95   6.55
LG545_1_2f_ch2         PV+                   note  -1.0   10.0   10.0 -59.72    29.81    29.81      28.65           1.00    26.72 -0.57      -0.61      -0.69   3.35
LG593_1_6f_ch1       Tac1+                   note  -1.0   10.0   10.0 -59.81     4.63     8.08       7.22           0.50     8.04  0.00       0.01      -0.30   2.70
LG593_1_7nf_ch2      Tac1-                   note  -1.0   10.0   10.0 -60.06     5.64     6.53       7.56           0.70     3.75 -0.01      -0.12      -0.17   3.95
LG593_2_9nf_ch1      Tac1-                   note  -1.0   10.0   10.0 -59.81    39.86    39.86      38.68           1.00    33.85 -0.32      -0.35      -0.61   3.90
LG594_2_4f_ch1       Tac1+                   note  -1.0   10.0   10.0 -59.94    20.77    26.01      19.61           1.00    29.75 -0.21      -0.20      -0.50   4.60
LG594_2_7nf_ch2      Tac1-                   note  -1.0   10.0   10.0 -59.99    12.13    14.52      12.96           0.90    12.54 -0.65      -0.47      -1.24   2.85
LG594_2_8f_ch1       Tac1+                   note  -1.0   10.0   10.0 -59.90    31.68    31.68      31.05           1.00    21.21 -0.52      -0.62      -0.71   5.15
LG594_2_9f_ch2       Tac1+                   note   1.0   10.0   10.0 -60.12    11.54    11.54      11.46           1.00    10.67 -0.10      -0.24      -0.19   5.70
LG626_1_3f_ch1    SuM->dHi                   note  -1.0   10.0   10.0 -59.68     9.11    48.35      16.94           0.50    19.75 -0.52      -0.63      -0.85   5.25
LG637_2_6f_ch1    SuM->vHi                   note  -1.0   10.0   10.0 -60.12     1.69     9.08       4.15           0.30     4.27  0.44       0.40       0.67   0.70
LG639_1_1f_ch1    SuM->vHi                   note  -1.0   10.0   10.0 -60.06     6.75     9.19       8.64           0.60     4.97 -0.30      -0.30      -0.62   7.10
LG639_1_4f_ch1    SuM->vHi  note on concatenation   1.0   10.0   10
[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +87000 $TMPDIR/w/nb.txt | head -c 29000
```

```
pus reach both projection groups (`fig4g-dorsal-ventral-cross-talk`)

> Moreover it does so across dorsal–ventral projection patterns, with both dorsal hippocampus and ventral hippocampus inhibiting SuM→dHi and SuM→vHi cells

##### [65] code ['claim:fig4g-dorsal-ventral-cross-talk']
SCHEMES = [("dorsal", "SuM->dHi", 14.3, 1.43), ("dorsal", "SuM->vHi", 20.0, 2.0), ("ventral", "SuM->dHi", 27.3, 2.73), ("ventral", "SuM->vHi", 10.0, 1.0)]
for call in ("R1", "R2"):
    for src, target, v, tol in SCHEMES:
        a, n = counted(target, call, cells.HpChR2Scheme == src)
        print(f"{call} {src} hippocampus to {target}: {a}/{n} = {100 * a / n:.1f}% (paper {v}); within tolerance: {abs(100 * a / n - v) <= tol}")
for src, target, *_ in SCHEMES:
    print(src, target, by_animal(cells[cells.kept & (cells.group == target) & (cells.HpChR2Scheme == src)]))
>>> R1 dorsal hippocampus to SuM->dHi: 2/14 = 14.3% (paper 14.3); within tolerance: True
R1 dorsal hippocampus to SuM->vHi: 3/15 = 20.0% (paper 20.0); within tolerance: True
R1 ventral hippocampus to SuM->dHi: 6/22 = 27.3% (paper 27.3); within tolerance: True
R1 ventral hippocampus to SuM->vHi: 2/20 = 10.0% (paper 10.0); within tolerance: True
R2 dorsal hippocampus to SuM->dHi: 1/14 = 7.1% (paper 14.3); within tolerance: False
R2 dorsal hippocampus to SuM->vHi: 2/15 = 13.3% (paper 20.0); within tolerance: False
R2 ventral hippocampus to SuM->dHi: 4/22 = 18.2% (paper 27.3); within tolerance: False
R2 ventral hippocampus to SuM->vHi: 4/20 = 20.0% (paper 10.0); within tolerance: False
[... 342 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +116000 $TMPDIR/w/nb.txt | head -c 29500
```

```
ch2': [-2.5, 10.3], 'LG314_1_5nf_ch2': [-16.0, 4.9], 'LG314_2_6f_ch2': [-7.8, 1.0], 'LG315_2_8nf_ch2': [-6.2, 15.3], 'LG365_2_10f_ch2': [-4.4, 18.3], 'LG360_2_5nf_ch1': [-1.8, 21.4], 'LG362_1_7nf_ch1': [-30.7, 2.2], 'LG361_2_11f_ch1': [-3.6, 14.4], 'LG385_2_10nf_ch2': [-15.3, 1.8], 'LG396_1_2f_ch2': [-4.9, 27.5], 'LG399_2_10nf_ch1': [-48.1, 3.0], 'LG387_1_3nf_ch1': [-19.1, 1.9], 'LG387_1_4f_ch2': [-40.5, 1.2]}
fewer than five consistent sweeps already in the ten before gabazine: ['LG320_1_5nf_ch2', 'LG314_1_5nf_ch2', 'LG315_2_8nf_ch2', 'LG387_1_3nf_ch1']
current left at the latency of the peak: median 4%, range -13 to 16%; above twice its SEM in 2 cells: ['LG360_2_5nf_ch1', 'LG362_1_7nf_ch1']

>>> <Figure size 880x416 with 15 Axes>

##### [87] markdown 
**Result: reproduced**, resting on an assumption about the wash-in. In all 14 measurable cells, 9 inward and 5 outward, the
response is gone under gabazine: a median of 4% of the current is left at the latency of the peak. Counting from the first
sweep after the application, one cell (LG362_1_7nf, whose file ends ten sweeps after it) still has five consistent
sweeps, and 13 of 14 (93%) would be eliminated, which the criterion calls partly reproduced. Four cells had fewer than five
consistent sweeps in the ten before gabazine, so for them only the current left (at most 9%) speaks. Two cells keep a
small current above its noise, 15 and 16% of the first. The index has 15 responding cells with gabazine, one of them
without a current trace, against the paper's 16.

##### [88] markdown 
### Resting potential of cells with inward and outward responses (`figa5b-rmp-inward-outward-similar`)

> RMP is not different between cells with inward responses vs . outward responses

[... 365 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +145500 $TMPDIR/w/nb.txt
```

```
.0   150.0   175.0   200.0
SuM->dHi     0.1     0.1     0.2     5.6     9.0    11.7    13.8    17.3    22.0    26.0    30.3
n1          26.0    26.0    26.0    26.0    26.0    25.0    25.0    22.0    19.0    17.0    14.0
SuM->vHi     0.0     0.1     0.2     7.1    12.6    16.3    19.4    20.6    20.8    19.9    21.8
n2          23.0    23.0    23.0    23.0    23.0    23.0    23.0    21.0    18.0    17.0    17.0


##### [114] markdown 
**Result: reproduced.** Over the steps shared by every cell, and the positive ones among them, the group effect has P above 0.05,
with and without the SuM->dHi cell with the highest rate. The result is not firm without that cell: over -50 to 50 pA P
is 0.067, and over ranges up to 75 or 100 pA, which not every cell has, it falls to between 0.019 and 0.051, SuM->vHi cells
firing more. The paper used 16 and 20 cells, here there are 26 and 23.

##### [115] markdown 
## Blocked claims

Twelve claims need data that are not in the dataset. Nine rest on histology and tracing (Figures 1, A1 and A3); the files
are patch-clamp sessions and SypEGFP stacks only. One needs the position of each patched cell (Figure 4I). Two need cells that were not
deposited: the NOS+ cells (`fig5-burst-wave-no-marker`) and the cells projecting to the medial septum
(`fig5-septal-projecting-no-burst-wave`). What the dataset shows of the first of these two is given here.
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
cd claims; head -75 glassburn-2026.yaml; for c in fig2h-dorsal-medial-sparse figa2c-tac1-negative-rebound fig3i-paired-pulse-depression fig4ef-paired-pulse-depressing figa5c-inward-outward-latency-similar figa5e-gabazine-blocks-all fig5-burst-wave-subset fig5-burst-wave-no-marker fig4i-responses-anterior-and-posterior fig5f-rebound-not-predictive figa4n-projection-evoked-rate-similar figa2h-tac1-evoked-rate-similar fig4h-amplitude-similar figa5d-latency-amplitude-uncorrelated fig2hi-mediolateral-effect; do echo; echo "=== $c"; awk -v c="$c" '/^ *- id:/{p=($0 ~ c"$")} p' glassburn-2026.yaml; done
```

```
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
# availability statement). It gives no dandiset version. Tests were run in MATLAB R2024b, traces
# measured in Clampfit 11.4, and puncta counted in a custom Nikon Elements pipeline that is not
# published.
#
# Data the paper describes. Adult mice of both sexes, older than P45.
[... 426 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "rebound|hyperpolari|gabazine|wash|onset latenc|visually|resting potential|-?60 mV|slice|bregma" paper/10.1113-jp291809.txt | cut -c1-900 | head -90; ls schemas tools; grep -l "verifications" attempts/*.yaml | wc -l
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i -E "rebound|hyperpolari|gabazine|wash|onset latenc|visually|resting potential|60 mV|bregma|paired" paper/10.1113-jp291809.txt | cut -c1-1500 | head -60; ls schemas tools; grep -l "^verifications" attempts/*.yaml | wc -l; sed -n 75,110p claims/glassburn-2026.yaml; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  f=$(grep -l "^verifications" attempts/*-01.yaml | head -400 | tail -1); echo $f; sed -n '/^verifications/,$p' $f | head -60; python - <<'E'
import json,glob
for p in glob.glob('schemas/*attempt*'):
    s=json.load(open(p)); print(p); print(json.dumps(s['properties'].get('verifications'),indent=1)[:5000]); print(json.dumps(s.get('$defs',s.get('definitions',{})).get('verification',{}))[:3000])
E
sed -n 1,60p tools/entry.py; cat scripts/* 2>/dev/null | head -0; ls transcripts/glassburn-2026; cat .git/config | head -3
```

```
attempts/tang-2023-01.yaml
verifications:
- date: '2026-10-30'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The handover of the first run, the executed notebook with the conclusions and summary removed, the helper
    module and the claims file (transcripts/000447/verifier-1-report.md).
  results:
  - claim: fig1b-faster-novel-learning
    agrees: true
    outcome: blocked
    reason: The archive API lists 5 assets, one per rat. Each holds only the N, F and N' epochs, so there are no
      de novo sessions.
    response: No change.
  - claim: fig1-denovo-final-performance
    agrees: true
    outcome: blocked
    reason: Same reason.
    response: No change.
  - claim: fig1c-session-performance
[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
P=paper/10.1113-jp291809.txt; grep -n -E "^.{0,60}(Slice electrophysiology|Electrophysiology analysis|Terminal quantification)" $P | cut -c1-120; grep -n -i -E "Series resistance|visually|break|washed|gabazine" $P | cut -c1-3000 | head -20; echo ----; grep -n -i -o -E ".{250}rebound.{250}" $P | head -20; echo; grep -n -i -E "Figure A[245]\b|Fig(ure)?\.? ?A[245]" $P | cut -c1-200 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=paper/10.1113-jp291809.txt; python - <<'E'
import re
t=open('paper/10.1113-jp291809.txt').read()
for k in ['Onset latency','rebound spik','0.0487','maximum outlier','F (1,34)','Tukey','paired pulse resp','lacking paired','no paired']:
    for m in list(re.finditer(re.escape(k),t))[:5]:
        print('##',k,':',t[max(0,m.start()-350):m.end()+350].replace('\n',' '));print()
E
```

Result: not kept, because it reads the paper's text.

**Agent**

I've read the report, record, notebook and paper. Next I'm loading the data once into a temporary cache, so I can develop the added analyses for each verifier point without re-running the notebook.

**Agent calls Bash**

```bash
sed -n 107,150p claims/glassburn-2026.yaml; sed -n 191,221p paper/10.1113-jp291809.txt | cut -c1-2500; mkdir -p $TMPDIR/w; cat > $TMPDIR/w/load.py <<'E'
import sys,pickle,time
sys.path.insert(0,'entries/glassburn-2026')
import sum_cells as sc
if __name__=='__main__':
    t=time.time()
    files=sc.assets(); index=sc.read_excel(files["sourcedata/file_organization.xlsx"][0], sheet_name="Sheet1")
    series,sweeps,light=sc.load_ephys(files)
    pickle.dump((files,index,series,sweeps,light),open(sys.argv[1],'wb')); print(time.time()-t)
E
ls executed/glassburn-2026/.venv/bin | head -30; time executed/glassburn-2026/.venv/bin/python -c "
import sys;sys.path.insert(0,'entries/glassburn-2026')
import sum_cells as sc; print(len(sc.assets()))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 78,107p claims/glassburn-2026.yaml; time executed/glassburn-2026/.venv/bin/python $TMPDIR/w/load.py $TMPDIR/w/d.pkl; ls -la $TMPDIR/w; date -u
```

```
#   for 13 + 9 and 5 + 17 responding cells, Fisher for 6 + 2 and 5 + 2). The printed counts give the
#   printed P values with a chi-square test without continuity correction (checked by the reader), so
#   that form is used. Threshold P < 0.05 (figure legends), two-sided.
# - MWU is the two-tailed Mann-Whitney U test (Electrophysiology analysis, paragraph 2).
# - Puncta. EGFP+ puncta in each 20 um stack, denoised, above a pixel threshold set per mouse and
#   constant across its ROIs, minimum diameter 0.10 um (Terminal quantification, paragraph 1). OPEN:
#   the denoising and the thresholds. Readings: the authors' counts per ROI where the dataset
#   records them, the reading the paper best supports; a recount from the stacks, its threshold rule
#   stated as an assumption. Automated counts are used for Figure 2D. For comparisons between SuM
#   regions the NOS-Cre counts are manual and the SST-Cre counts automated (Figure 2 legend; Terminal
#   quantification, paragraph 1).
# - Puncta ANOVA. Repeated-measures, mixed-effects ANOVA; between subjects sex, virus, mouse line,
#   injection location, and line by location; within subjects anterior against posterior and
#   ipsilateral, medial, contralateral (Terminal quantification, paragraph 2; Table A1; error df 10
#   and 20). OPEN: how the ten ROIs enter the within-subjects design. Readings: (a) the ten ROIs as
#   repeated measures, each labelled by its two factors; (b) ROIs averaged within the six cells of
#   the two factors. The between-subjects sums of squares of Table A1 follow from the group means of
#   Table A2 with ten automated values per mouse (reader's arithmetic, 79,924, 24,206 and 32,262
#   against the printed 80,058, 24,182 and 32,291), which supports (a) and the automated counts there.
#   OPEN: which NOS-Cre counts, manual or automated, enter the within-subjects rows; both are
[... 23 more lines not kept]
```

**Agent**

Data is cached (3.5 min once, now reusable). I'm running the exploratory checks for separate verifier points in parallel.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/pre.py <<'E'
import sys,pickle,os
sys.path.insert(0,'entries/glassburn-2026')
import numpy as np,pandas as pd,sum_cells as sc
from scipy import stats
pd.set_option("display.width",220,"display.max_columns",40,"display.max_rows",500,"display.max_colwidth",200)
files,index,series,sweeps,light=pickle.load(open(os.path.dirname(__file__)+'/d.pkl','rb'))
cells=index.drop_duplicates("CellCode").set_index("CellCode")
cells["group"]=cells.CellType.map({0:"nf",1:"SuM->dHi",2:"SuM->vHi",8:"PV+",10:"Tac1+",11:"Tac1-"})
cells["kept"]=~cells["LightResponse?"].str.startswith("exclude")
cells["R1"]=cells["LightResponse?"]=="yes"
lt=sc.Light(light,index); fr=sc.Firing(sweeps)
E
cat > $TMPDIR/w/a.py <<'E'
from pre import *
r=cells.index[cells.R1]
q=index[index.CellCode.isin(r)&index.FileNotes.notna()]
for x in q.itertuples(): print(x.CellCode,x.Filename,x.FileType,'|',x.FileNotes)
print(cells[cells.R1].LightResponseType.value_counts())
print("other notes"); print(index[~index.CellCode.isin(r)&index.FileNotes.notna()][['CellCode','Filename','FileNotes']].to_string())
for c in ('LG396_1_2f_ch2','LG284_1_4f_CH1','LG365_2_10f_ch2','LG318_1_4nf_ch2'):
    for (a,f),l in light.items():
        if a==c: print(a,f,l['file_type'],l.get('sweeps'),np.round(l.get('ttl_ms',[]),1),np.round(l.get('hold',[])).astype(int).tolist(),'gab',lt.gab.get(f))
E
cat > $TMPDIR/w/b.py <<'E'
from pre import *
k=cells[cells.kept].copy()
k['sec']=k.index.str.extract(r"^LG\d+_(\d+)_")[0].values
print(k.groupby('group').sec.value_counts().unstack())
k['scheme']=np.where(k.group.isin(['Tac1+','Tac1-']),'Tac1',np.where(k.group=='PV+','PV','Fig4'))
print(k.groupby('scheme').apply(lambda g:(g.Animal.nunique(),g.groupby(['Animal','sec']).ngroups)))
b=k[k['Burst-Wave'].astype(bool)]; print('all',k.groupby(['Animal','sec']).ngroups)
print(k[k.R1].groupby(['scheme','sec']).size())
f=index.groupby('CellCode').Filename.min(); k['first']=f
n=0;tot=0
for a,g in k.groupby('Animal'):
    m=g.groupby('sec')['first'].agg(['min','max'])
    if len(m)>1: tot+=1; n+= bool((m['max'].values[:-1]<m['min'].values[1:]).all())
print('digit order = time order',n,tot)
print(k.InjectionScheme.str.contains('anterior|posterior|bregma|section|slice',case=False).sum())
print(k.InjectionScheme.iloc[0]); print(k.InjectionScheme[k.group=='Tac1+'].iloc[0])
E
cat > $TMPDIR/w/c.py <<'E'
from pre import *
have=[c for c in cells.index[cells.kept] if c in fr.rest]
print({y:round(l-o-.5,4) for y in (2022,2025) for l,o in [sc.protocol(y)]})
def reb(c,w,s,lim,quiet=False,g=None):
    g=fr.get(c,w)
    if g is None: return np.nan
    q=g[g.step_pA<0] if s=='any' else g[g.step_pA==-100]
    if quiet:q=q[q.pre.map(len)==0]
    if not len(q): return np.nan
    return float(any((p<=lim).any() for p in q.post))
def share(gs,col): return [(int(col[cells.index[cells.kept&(cells.group==g)]].sum()),int(col[cells.index[cells.kept&(cells.group==g)]].notna().sum())) for g in gs]
F4=cells.index[cells.kept&cells.group.isin(['SuM->dHi','SuM->vHi','nf'])]; TA=cells.index[cells.kept&cells.group.isin(['Tac1+','Tac1-'])]
def assoc(ix,col):
    z=col[ix].dropna(); r=cells.R1[z.index]; return sc.proportions(int(r[z==1].sum()),int((z==1).sum()),int(r[z==0].sum()),int((z==0).sum()))
for quiet in (0,1):
  for w in('rest','held'):
    for s in('any','-100'):
      for lim in (.025,.05,.1,.15,.2,.234,1):
        col=pd.Series({c:reb(c,w,s,lim,quiet) for c in cells.index if c in fr.rest}).reindex(cells.index)
        (a,n),(b,m)=share(['Tac1+','Tac1-'],col); p=sc.proportions(a,n,b,m); x=assoc(F4,col); y=assoc(TA,col)
        print(quiet,w,s,lim,f"T+ {a}/{n} {100*a/n:.0f} T- {b}/{m} {100*b/m:.0f} P={p['p_chi2']:.3f} | F4 {x['a']} {x['b']} P={x['p_chi2']:.3f} | TA {y['a']} {y['b']} F={y['p_fisher']:.3f}")
E
cd $TMPDIR/w && cd - >/dev/null; PY=executed/glassburn-2026/.venv/bin/python
for s in a b c; do $PY $TMPDIR/w/$s.py > $TMPDIR/w/$s.out 2>&1 & done; wait; cat $TMPDIR/w/a.out; echo =====; cat $TMPDIR/w/b.out; echo ====; cat $TMPDIR/w/c.out
```

```
LG284_1_4f_CH1 2023_01_17_0014.abf single light pulse file | amplitude data is first 10 traces for including failed release, and excluding failed release is traces 1..2, 5..9, 12..13, 15
LG314_1_5nf_ch2 2023_03_02_0007.abf paired light pulse file | amplitude data is first 10 traces for including failed release, and 1, 4..5, 7, 9..10, 13, 15..17 excluding failed release; gabazine on at sweep 28; gabazine washed off at sweep 53
LG314_2_6f_ch2 2023_03_02_0015.abf paired light pulse file | amplitude data is first 10 traces for including and excluding failed release
LG314_2_6f_ch2 2023_03_02_0016.abf paired light pulse file | gabazine applied at sweep 16; gabazine washed out around sweep 21
LG314_2_6f_ch2 2023_03_02_0021.abf paired light pulse file | observe recovery of light response after gabazine wash out
LG315_1_3f_ch2 2023_03_07_0015.abf paired light pulse file | only first 9 sweeps are usable because of high rs after these sweeps; including failed release is first 9 sweeps, excluding failed release data is pulled from 1..2, 4..7, 9
LG315_2_8nf_ch2 2023_03_07_0029.abf paired light pulse file | including failed release is first 8 sweeps ; excluding failed release is sweeps 4..8 (5 traces)
LG315_2_8nf_ch2 2023_03_07_0030.abf 50ms on 100ms off light train | gabazine applied at sweep 75
LG318_1_4nf_ch2 2023_02_09_0016.abf paired light pulse file | amplitude data is from first 10 sweeps for including failed release and excluding failed release is 1..3, 5..11; gabazine on at sweep 35 and then washed out after elimination of response
LG319_2_5f_ch2 2023_02_16_0017.abf paired light pulse file | recording became poor, recovered later
LG319_2_5f_ch2 2023_02_16_0021.abf paired light pulse file | gabazine on sweep 68
LG319_2_5f_ch2 concatenated 2023_02_16_0017 and 2023_02_16_0021.abf paired light pulse file | concatenated 0017 and 0021 and removed traces with poor Rs; average excluding failed release is 1..5, 9..11, 13, 16 of concatenated 0017 0021; average including failed rel
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/(a,n),(b,m)=share/if col.sum()<8: continue\n        (a,n),(b,m)=share/' c.py; cd - >/dev/null
cat > $TMPDIR/w/d.py <<'E'
from pre import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
T=pd.DataFrame([sc.response(lt,c) for c in cells.index[cells.R1]]).set_index('cell')
T['type']=cells.LightResponseType
print(T[['type','sign','amp_exc','on_10','noise_sd','on_2sd']].round(2).to_string())
cs=[c for c in T.index if T.loc[c,'on_10']==T.loc[c,'on_10']]
cs=sorted(cs,key=lambda c:(T.sign[c],c))
fig,ax=plt.subplots(6,6,figsize=(20,16)); t=(np.arange(sc.WIN)-sc.PRE)/20
for a,c in zip(ax.ravel(),cs):
    y=sc.smooth(lt.sweeps(c,lt.source(c)[2]).mean(0))[0]; s=(t>-10)&(t<26); a.plot(t[s],y[s]); a.axhline(0,lw=.4); a.axvline(T.on_10[c],c='r'); a.axvline(T.on_2sd[c],c='g',ls=':')
    a.set_title(f"{c} {'out' if T.sign[c]>0 else 'in'} {T.on_10[c]:.1f}")
fig.tight_layout(); fig.savefig(__file__.replace('d.py','on.png'),dpi=60)
for c in ('LG361_2_11f_ch1','LG319_2_5f_ch2'):
    y=sc.smooth(lt.sweeps(c,lt.source(c)[2]).mean(0))[0]
    print(c,[(round(m,1),round(float(y[sc.at(m)]),2)) for m in np.arange(0,21,1)])
# paired LG396 at -45
c='LG396_1_2f_ch2';f='2023_08_26_0032.abf'
y=sc.smooth(lt.sweeps(c,[(f,k) for k in range(1,13)]).mean(0))[0]
a1=y[sc.at(2):sc.at(25)].max();a2=y[sc.at(29):sc.at(27+25)].max();print('LG396 -45',a1,a2,(a2-a1)/(a2+a1))
E
cat > $TMPDIR/w/e.py <<'E'
from pre import *
def table(g,tol,f=None): 
    f=f or sc.Firing(sweeps,tol); return f.rate_table(cells.index[cells.kept&(cells.group==g)],'held')
def run(g1,g2,tol,drop=False):
    a,b=table(g1,tol),table(g2,tol)
    if drop: a=a.drop(index=a.max(axis=1).idxmax())
    r=[]
    for lo in(-150,-100,0,25):
        for hi in (50,75,100,125,150,175,200,250,300):
            cols=[c for c in a.columns.union(b.columns) if lo<=c<=hi]
            r.append(dict(lo=lo,hi=hi,**{k:v for k,v in sc.group_effect(a.reindex(columns=cols),b.reindex(columns=cols),cols).items() if k in('n1','n2','F','p')}))
    return pd.DataFrame(r)
for tol in (2,3,4,5,6):
    x=run('SuM->dHi','SuM->vHi',tol); y=run('SuM->dHi','SuM->vHi',tol,True); x['F_wo']=y.F;x['p_wo']=y.p; print(tol); print(x[x.lo.isin([-100,25])].round(3).to_string())
# recordings distinct from first
two={c:f for c,f in fr.held.items() if f!=fr.rest[c]}; print('distinct held',len(two))
print('distinct, group counts',pd.Series({c:cells.group[c] for c in two}).value_counts().to_dict())
# last recording steps range
E
cat > $TMPDIR/w/f.py <<'E'
from pre import *
s=fr.s.copy()
have=[c for c in cells.index[cells.kept] if c in fr.rest]
inf=s.groupby(['cell','file']).has_current.first()
print('first recording inferred:',sum(not inf[c,fr.rest[c]] for c in have), pd.Series({c:cells.group[c] for c in have if not inf[c,fr.rest[c]]}).value_counts().to_dict())
# apply voltage rule to measured
def rule(g):
    g=g.copy(); d=(g.vstep-g.vbase).abs().values; g['step_pA']=25.*(np.arange(len(g))-min(d.argmin(),6)); return g
s2=pd.concat([rule(g) for _,g in s.groupby(['cell','file'],sort=False)])
f2=sc.Firing(s2)
meas=[c for c in have if inf[c,fr.rest[c]]]
for w in('rest','held'):
    m=[c for c in have if fr.get(c,w) is not None and inf[c,getattr(fr,w)[c]]]
    for st in('any','-100'):
        a=[fr.rebound(c,w,st) for c in m]; b=[f2.rebound(c,w,st) for c in m]
        d=[(c,x,y) for c,x,y in zip(m,a,b) if not(x==y or(x!=x and y!=y))]; print(w,st,len(m),'differ',len(d),d)
    d=[(c,fr.first_burst(c,w),f2.first_burst(c,w)) for c in m if cells['Burst-Wave'][c]]
    for c,x,y in d:
        if x['isi']!=y['isi'] : print('  burst differs',c,x,y)
    print(w,'b2 differ',sum(fr.first_burst(c,w)['b2']!=f2.first_burst(c,w)['b2'] for c in m))
bc=[c for c in have if cells['Burst-Wave'][c]]
v={c:fr.first_burst(c,'rest')['isi'] for c in bc}; print('burst cells inferred',[c for c in bc if not inf[c,fr.rest[c]]]); q=[v[c] for c in bc if inf[c,fr.rest[c]]]; print('isi measured only',np.mean(q),len(q))
F4=[c for c in meas if cells.group[c] in('SuM->dHi','SuM->vHi','nf')]
for st in('any','-100'):
    z=pd.Series({c:fr.rebound(c,'rest',st) for c in F4}).dropna(); r=cells.R1[z.index]; print(st,sc.proportions(int(r[z==1].sum()),int((z==1).sum()),int(r[z==0].sum()),int((z==0).sum())))
for q in(10,15,20,25,30,40):
    v=[fr.first_burst(c,'rest',q) for c in have]; v=[x['isi'] for x in v if x['b2']]; print('cut',q,len(v),round(100*len(v)/235,2),round(np.mean(v),2))
E
PY=executed/glassburn-2026/.venv/bin/python; for s in c d e f; do $PY $TMPDIR/w/$s.py > $TMPDIR/w/$s.out 2>&1 & done; wait; grep -v "^0 rest" $TMPDIR/w/c.out; for s in d e f; do echo "=== $s"; cat $TMPDIR/w/$s.out; done
```

**Agent calls Bash**

```bash
grep -n -o -E ".{200}(did not have|no paired|not have a paired|single pulse|single light).{200}" paper/10.1113-jp291809.txt | head -5; grep -n -o -i -E ".{0,300}Eiv.{0,300}" paper/10.1113-jp291809.txt | head -4
```

```
{2022: 0.2345, 2025: 0.7265}
0 held any 0.1 T+ 3/20 15 T- 4/12 33 P=0.225 | F4 1/20 (5.0%) 15/106 (14.2%) P=0.260 | TA 1/7 (14.3%) 3/25 (12.0%) F=1.000
0 held any 0.15 T+ 4/20 20 T- 4/12 33 P=0.399 | F4 3/41 (7.3%) 13/85 (15.3%) P=0.208 | TA 1/8 (12.5%) 3/24 (12.5%) F=1.000
0 held any 0.2 T+ 5/20 25 T- 4/12 33 P=0.612 | F4 6/52 (11.5%) 10/74 (13.5%) P=0.743 | TA 2/9 (22.2%) 2/23 (8.7%) F=0.557
0 held any 0.234 T+ 5/20 25 T- 5/12 42 P=0.325 | F4 6/58 (10.3%) 10/68 (14.7%) P=0.464 | TA 2/10 (20.0%) 2/22 (9.1%) F=0.572
0 held any 1 T+ 5/20 25 T- 7/12 58 P=0.059 | F4 7/59 (11.9%) 9/67 (13.4%) P=0.792 | TA 2/12 (16.7%) 2/20 (10.0%) F=0.620
0 held -100 0.1 T+ 2/20 10 T- 1/10 10 P=1.000 | F4 0/10 (0.0%) 16/112 (14.3%) P=0.200 | TA 0/3 (0.0%) 4/27 (14.8%) F=1.000
0 held -100 0.15 T+ 4/20 20 T- 1/10 10 P=0.488 | F4 3/30 (10.0%) 13/92 (14.1%) P=0.561 | TA 1/5 (20.0%) 3/25 (12.0%) F=0.538
0 held -100 0.2 T+ 4/20 20 T- 2/10 20 P=1.000 | F4 3/37 (8.1%) 13/85 (15.3%) P=0.280 | TA 1/6 (16.7%) 3/24 (12.5%) F=1.000
0 held -100 0.234 T+ 4/20 20 T- 2/10 20 P=1.000 | F4 3/39 (7.7%) 13/83 (15.7%) P=0.224 | TA 1/6 (16.7%) 3/24 (12.5%) F=1.000
0 held -100 1 T+ 4/20 20 T- 3/10 30 P=0.542 | F4 4/40 (10.0%) 12/82 (14.6%) P=0.477 | TA 1/7 (14.3%) 3/23 (13.0%) F=1.000
1 rest any 0.025 T+ 1/19 5 T- 3/13 23 P=0.135 | F4 0/3 (0.0%) 21/170 (12.4%) P=0.516 | TA 0/4 (0.0%) 6/28 (21.4%) F=0.566
1 rest any 0.05 T+ 4/19 21 T- 4/13 31 P=0.533 | F4 0/10 (0.0%) 21/163 (12.9%) P=0.226 | TA 1/8 (12.5%) 5/24 (20.8%) F=1.000
1 rest any 0.1 T+ 7/19 37 T- 5/13 38 P=0.926 | F4 0/28 (0.0%) 21/145 (14.5%) P=0.032 | TA 1/12 (8.3%) 5/20 (25.0%) F=0.370
1 rest any 0.15 T+ 10/19 53 T- 5/13 38 P=0.430 | F4 2/45 (4.4%) 19/128 (14.8%) P=0.066 | TA 1/15 (6.7%) 5/17 (29.4%) F=0.178
1 rest any 0.2 T+ 13/19 68 T- 6/13 46 P=0.208 | F4 3/54 (5.6%) 18/119 (15.1%) P=0.074 | TA 3/19 (15.8%) 3/13 (23.1%) F=0.666
1 rest any 0.234 T+ 13/19 68 T- 8/13 62 P=0.687 | F4 3/57 (5.3%) 18/116 (15.5%) P=0.052 | TA 4/21 (19.0%) 2/11 (18.2%) F
[... 176 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/on.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/g.py <<'E'
from pre import *
def held(tol,mode):
    out={}
    for c,fs in fr.files.items():
        o=fs if mode=='any' else fs[1:]
        if mode=='current': o=[f for f in fs if abs(fr.g[c,f].ibase.median())>5]
        d={f:abs(fr.g[c,f].vbase.median()+60) for f in o}
        if d:
            f=min(d,key=d.get)
            if d[f]<=tol: out[c]=f
    return out
for mode in('any','later','current'):
  for tol in(4,6,10):
    H=held(tol,mode)
    for g1,g2 in(('SuM->dHi','SuM->vHi'),('Tac1+','Tac1-')):
        a,b=(fr.rate_table(cells.index[cells.kept&(cells.group==g)],H) for g in(g1,g2))
        top=a.max(axis=1).idxmax(); r=[]
        for lo,hi in((-50,50),(25,50),(25,75),(25,100),(25,150),(25,200)):
            cols=[x for x in a.columns.union(b.columns) if lo<=x<=hi]
            f=lambda q:sc.group_effect(q.reindex(columns=cols),b.reindex(columns=cols),cols)
            x,y=f(a),f(a.drop(index=top)); r.append(f"{lo}..{hi} n{x['n1']},{x['n2']} P={x['p']:.3f}/{y['p']:.3f}")
        print(mode,tol,g1,len(a),len(b),top,' | '.join(r))
# ISI robustness for inferred
for c in('LG282_2_5nf_CH1','LG314_1_5nf_ch2'):
    g=fr.get(c,'rest'); print(c,[(int(p),len(s),round(np.diff(s)[0]*1e3,1) if len(s)>1 else None) for p,s in zip(g.step_pA,g.st)])
# offset of inferred by +-2 steps on calls
s=fr.s; inf=~s.has_current.astype(bool)
from collections import Counter
have=[c for c in cells.index[cells.kept] if c in fr.rest]
F4=[c for c in have if cells.group[c] in('SuM->dHi','SuM->vHi','nf')]
for off in(-50,-25,0,25,50):
    s2=s.copy(); s2.loc[inf,'step_pA']+=off; f2=sc.Firing(s2); out=[]
    for st in('any','-100'):
        z=pd.Series({c:f2.rebound(c,'rest',st) for c in F4}).dropna(); r=cells.R1[z.index]; x=sc.proportions(int(r[z==1].sum()),int((z==1).sum()),int(r[z==0].sum()),int((z==0).sum())); out.append((st,x['a'],x['b'],round(x['p_chi2'],3)))
    v=[f2.first_burst(c,'rest') for c in have]; i=[f2.first_burst(c,'rest')['isi'] for c in have if cells['Burst-Wave'][c]]
    print(off,out,'B2',sum(x['b2'] for x in v),'isi',round(np.mean(i),2))
# compact table baseline sizes
print(fr.s.groupby(['cell','file']).ngroups, pd.Series([len(f) for f in fr.files.values()]).value_counts().to_dict())
# first recs with >15pA
E
cat > $TMPDIR/w/h.py <<'E'
from pre import *
T=pd.DataFrame([sc.response(lt,c) for c in cells.index[cells.R1]]).set_index('cell')
DEFS=['on_5','on_10','on_20','on_2sd','on_3sd','on_line']
def inward_first(c,ms,which):
    # onset of the opposite, earlier deflection
    old=lt.type[c]; new='inward' if T.sign[c]>0 else 'outward'; lt.type[c]=new
    r=sc.response(lt,c,ms,which); lt.type[c]=old; return r
A,B='LG361_2_11f_ch1','LG319_2_5f_ch2'
for c in(A,B): r=inward_first(c,.5,'exc'); print(c,'other sign',{k:round(r[k],2) for k in DEFS},r['amp_exc'])
rows=[]
for which in('exc','inc'):
  for ms in(.5,1.):
    t=pd.DataFrame([sc.response(lt,c,ms,which) for c in T.index]).set_index('cell')
    o={c:inward_first(c,ms,which) for c in(A,B)}
    for d in DEFS:
        i=t[d][T.sign<0].dropna(); u=t[d][T.sign>0].dropna(); mw=lambda x,y:round(stats.mannwhitneyu(x,y).pvalue,3)
        e=u.copy(); e[A]=o[A][d]
        i2=i.drop(B).copy(); i2[A]=o[A][d]; u2=u.drop(A).copy(); u2[B]=o[B][d]
        rows.append((which,ms,d,mw(i,u),mw(i,u.drop(A)),mw(i.drop(B),u.drop(A)),mw(i,e),mw(i2,u2),round(e.mean(),2),round(u2.mean(),2)))
R=pd.DataFrame(rows,columns=['sw','ms','def','main','dropA','dropboth','A_early','swap','mean_early','mean_swap']); print(R.to_string())
print((R[['main','dropA','dropboth','A_early','swap']]>=.05).sum())
# size control: large inward templates scaled to each outward amplitude + that outward cell's own pre-light noise
big=[c for c in T.index if T.sign[c]<0 and T.amp_exc[c]>25 and T.on_10[c]==T.on_10[c]]
out=[c for c in T.index if T.sign[c]>0]
def onset(z,f=.1):
    pk=sc.at(2)+z[sc.at(2):sc.at(16)].argmax(); j=pk
    while j>sc.PRE-100 and z[j]>f*z[pk]: j-=1
    return (j+1-sc.PRE)/20
res=[]
for b in big:
    y=-sc.smooth(lt.sweeps(b,lt.source(b)[2]).mean(0))[0]
    for c in out:
        x=lt.sweeps(c,lt.source(c)[2]).mean(0); x=sc.smooth(x)[0]
        k=T.amp_exc[c]/T.amp_exc[b]
        for lag in(480,600):   # noise from 24 or 30 ms... before light
            z=y*k; n=np.zeros_like(z); a,e=sc.PRE-100,sc.at(16); seg=x[a-lag-0:e-lag]; 
            if e-lag>sc.PRE: seg=x[:e-a]
            n[a:e]=seg; res.append((b,c,lag,onset(y),onset(z+n)))
r=pd.DataFrame(res,columns=['b','c','lag','true','got']); print(len(big),big); print((r.got-r.true).describe()); print(r.assign(d=r.got-r.true).groupby('c').d.mean())
E
PY=executed/glassburn-2026/.venv/bin/python; for s in g h; do $PY $TMPDIR/w/$s.py > $TMPDIR/w/$s.out 2>&1 & done; wait; cat $TMPDIR/w/g.out; echo ===; cat $TMPDIR/w/h.out; date -u
```

```
any 4 SuM->dHi 26 23 LG626_1_3f_ch1 -50..50 n26,23 P=0.239/0.067 | 25..50 n26,23 P=0.224/0.059 | 25..75 n25,23 P=0.169/0.025 | 25..100 n25,23 P=0.167/0.019 | 25..150 n19,18 P=0.985/0.266 | 25..200 n14,17 P=0.438/0.852
any 4 Tac1+ 20 12 LG592_2_4f_ch2 -50..50 n19,12 P=0.463/0.442 | 25..50 n19,12 P=0.495/0.471 | 25..75 n19,12 P=0.529/0.478 | 25..100 n18,11 P=0.557/0.478 | 25..150 n15,10 P=0.419/0.294 | 25..200 n11,8 P=0.852/0.583
any 6 SuM->dHi 30 28 LG626_1_3f_ch1 -50..50 n30,28 P=0.285/0.086 | 25..50 n30,28 P=0.266/0.075 | 25..75 n29,28 P=0.218/0.038 | 25..100 n29,28 P=0.229/0.034 | 25..150 n23,22 P=0.883/0.409 | 25..200 n17,19 P=0.332/0.825
any 6 Tac1+ 21 14 LG592_2_4f_ch2 -50..50 n20,14 P=0.338/0.318 | 25..50 n20,14 P=0.374/0.350 | 25..75 n20,14 P=0.388/0.342 | 25..100 n19,13 P=0.394/0.325 | 25..150 n16,12 P=0.247/0.157 | 25..200 n12,10 P=0.486/0.281
any 10 SuM->dHi 34 33 LG626_1_3f_ch1 -50..50 n34,33 P=0.221/0.059 | 25..50 n34,33 P=0.211/0.053 | 25..75 n33,33 P=0.164/0.025 | 25..100 n33,33 P=0.167/0.021 | 25..150 n27,27 P=0.863/0.235 | 25..200 n21,24 P=0.554/0.769
any 10 Tac1+ 22 15 LG592_2_4f_ch2 -50..50 n21,15 P=0.304/0.285 | 25..50 n21,15 P=0.336/0.314 | 25..75 n21,15 P=0.372/0.328 | 25..100 n20,14 P=0.385/0.319 | 25..150 n17,13 P=0.244/0.159 | 25..200 n13,11 P=0.467/0.281
later 4 SuM->dHi 17 18 LG626_1_3f_ch1 -50..50 n17,18 P=0.892/0.441 | 25..50 n17,18 P=0.855/0.401 | 25..75 n16,18 P=0.782/0.247 | 25..100 n16,18 P=0.775/0.201 | 25..150 n12,17 P=0.653/0.493 | 25..200 n10,16 P=0.380/0.797
later 4 Tac1+ 20 12 LG592_2_4f_ch2 -50..50 n19,12 P=0.463/0.442 | 25..50 n19,12 P=0.495/0.471 | 25..75 n19,12 P=0.539/0.487 | 25..100 n18,11 P=0.564/0.484 | 25..150 n15,10 P=0.425/0.299 | 25..200 n11,8 P=0.864/0.593
later 6 SuM->dHi 21 22 LG626_1_3f_ch1 -50..50 n21,22 P=0.528/0.207 | 25..50 n21,22 P=0.499/0.185 | 25..75 n20,22 P=0.387/0.090 | 25..100 n20,22 P=0.373/0.066 | 25..150 n16,19 P=0.714/0.495 | 25..200 n13,18 P=0.321/0.939
later 6 Tac1+ 21 14 LG592_2_4f_ch2 -50..50 n
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit_helper.py <<'E'
p='entries/glassburn-2026/sum_cells.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep('''- "around -60 mV" is a baseline within 4 mV of -60 mV.
- the first current-clamp recording of a cell is the one from its resting potential.
- the amplitude window,''','''- the first current-clamp recording of a cell is the one from its resting potential, and the one from "around
  -60 mV" is a later one, with a baseline within 4 mV of -60 mV: the recordings were done "both at the cell's
  resting potential and then with baseline current injected" (Slice electrophysiology recordings, paragraph 4).
- a rebound spike is any spike from the end of a hyperpolarizing step to the end of the sweep: the paper gives no
  time limit (Results, burst-wave section, paragraph 4).
- the amplitude window,''')
rep('''def response(lt, cell, smooth_ms=0.5, onset_sweeps="exc"):''','''def back(z, pk, th):
    """Going back from sample pk, when (ms after the light command) the trace falls to th or below."""
    j = pk
    while j > PRE - 100 and z[j] > th:
        j -= 1
    return (j + 1 - PRE) / RATE * 1e3


def onset(z, share=0.1):
    """Onset at a share of the peak of an averaged, smoothed trace whose response is upwards."""
    pk = at(2) + z[at(2):at(16)].argmax()
    return back(z, pk, share * z[pk])


def response(lt, cell, smooth_ms=0.5, onset_sweeps="exc", sign=None):''')
rep('''    the averaged trace. Amplitude:''','''    the averaged trace, unless sign (1 outward, -1 inward) is given. Amplitude:''')
rep('''    ttl = lt.x[cell, exc[0][0]]["ttl_ms"]
''','''    s = sign or s
    ttl = lt.x[cell, exc[0][0]]["ttl_ms"]
''')
rep('''
    def back(th):
        j = pk
        while j > PRE - 100 and z[j] > th:
            j -= 1
        return (j + 1 - PRE) / RATE * 1e3
''','')
rep('''t2, t8 = back(0.2 * z[pk]), back(0.8 * z[pk])''','''t2, t8 = back(z, pk, 0.2 * z[pk]), back(z, pk, 0.8 * z[pk])''')
rep('''on_10=back(0.1 * z[pk]), on_5=back(0.05 * z[pk]), on_20=t2, on_2sd=back(2 * sd), on_3sd=back(3 * sd),''','''on_10=back(z, pk, 0.1 * z[pk]), on_5=back(z, pk, 0.05 * z[pk]), on_20=t2,
               on_2sd=back(z, pk, 2 * sd), on_3sd=back(z, pk, 3 * sd),''')
rep('''    """Sweeps of the current-clamp recordings, with a cell's recording from rest and the one near -60 mV."""

    def __init__(self, sweeps, tol=4.0):''','''    """Sweeps of the current-clamp recordings, with a cell's recording from rest (the first) and the one from -60 mV:
    the recording with a baseline nearest -60 mV, within tol. It is a later one than the first, or, with
    held_from="any", may be the first one too, or, with "current", is one with more than 5 pA of measured baseline
    current."""

    def __init__(self, sweeps, tol=4.0, held_from="later"):''')
rep('''        self.held = self.near60(tol)

    def near60(self, tol):
        out = {}
        for c, fs in self.files.items():
            d = {f: abs(self.g[c, f].vbase.median() + 60) for f in fs}
            f = min(d, key=d.get)
            if d[f] <= tol:
                out[c] = f
        return out
''','''        self.held = self.near60(tol, held_from)

    def near60(self, tol, held_from):
        out = {}
        for c, fs in self.files.items():
            if held_from == "later":
                fs = fs[1:]
            elif held_from == "current":
                fs = [f for f in fs if abs(self.g[c, f].ibase.median()) > 5]
            d = {f: abs(self.g[c, f].vbase.median() + 60) for f in fs}
            if d and min(d.values()) <= tol:
                out[c] = min(d, key=d.get)
        return out
''')
rep('''    def rebound(self, cell, which, steps="any"):
        """Any spike after the end of a hyperpolarizing step (any, or the -100 pA one). nan without such a step."""
''','''    def rebound(self, cell, which, steps="any", limit=np.inf, quiet=False, more=False):
        """Any spike after the end of a hyperpolarizing step (any, or the -100 pA one), up to limit seconds after
        it or to the end of the sweep. nan without such a step. quiet: only sweeps without a spike before the step.
        more: the rate in the 0.23 s after the step must also exceed the rate before it."""
''')
rep('''        return float((q.post.map(len) > 0).any()) if len(q) else np.nan
''','''        if quiet:
            q = q[q.pre.map(len) == 0]
        if more:
            on = protocol(int(q.file.iloc[0][:4]))[1] if len(q) else 1
            return float(any((b < 0.23).sum() / 0.23 > len(a) / on for a, b in zip(q.pre, q.post))) if len(q) else np.nan
        return float(any((t <= limit).any() for t in q.post)) if len(q) else np.nan
''')
open(p,'w').write(s)
E
python $TMPDIR/w/edit_helper.py
cat > $TMPDIR/w/img.py <<'E'
import sys,pickle,os
sys.path.insert(0,'entries/glassburn-2026')
import sum_cells as sc
if __name__=='__main__':
    f=pickle.load(open(os.path.dirname(__file__)+'/d.pkl','rb'))[0]
    pickle.dump(sc.load_images(f),open(os.path.dirname(__file__)+'/img.pkl','wb'))
E
cat > $TMPDIR/w/k.py <<'E'
from pre import *
F={m:sc.Firing(sweeps,4,m) for m in('later','any','current')}
print({m:len(f.held) for m,f in F.items()})
f=F['later']; g=lambda n:cells.index[cells.kept&cells.group.isin(n)]
for w,s in(('rest','any'),('rest','-100'),('held','any'),('held','-100')):
  for kw in({},dict(quiet=True),dict(more=True),dict(limit=.1),dict(limit=.15),dict(limit=.23)):
    col=pd.Series({c:f.rebound(c,w,s,**kw) for c in f.files}).reindex(cells.index)
    o=[f"{int(col[g([k])].sum())}/{col[g([k])].notna().sum()}" for k in('Tac1+','Tac1-')]
    z=col[g(['SuM->dHi','SuM->vHi','nf'])].dropna(); r=cells.R1[z.index]; x=sc.proportions(int(r[z==1].sum()),int((z==1).sum()),int(r[z==0].sum()),int((z==0).sum()))
    print(w,s,kw,o,x['a'],x['b'],round(x['p_chi2'],3))
E
PY=executed/glassburn-2026/.venv/bin/python
(time $PY $TMPDIR/w/img.py) > $TMPDIR/w/img.out 2>&1 & $PY $TMPDIR/w/k.py; $PY $TMPDIR/w/h.py | tail -32 | head -14; wait; cat $TMPDIR/w/img.out
```

```
{'later': 121, 'any': 168, 'current': 118}
rest any {} ['16/22', '12/16'] 5/73 (6.8%) 17/110 (15.5%) 0.08
rest any {'quiet': True} ['13/19', '9/13'] 4/58 (6.9%) 17/115 (14.8%) 0.134
rest any {'more': True} ['16/22', '11/16'] 5/70 (7.1%) 17/113 (15.0%) 0.11
rest any {'limit': 0.1} ['10/22', '7/16'] 0/38 (0.0%) 22/145 (15.2%) 0.01
rest any {'limit': 0.15} ['13/22', '7/16'] 3/60 (5.0%) 19/123 (15.4%) 0.041
rest any {'limit': 0.23} ['16/22', '11/16'] 5/72 (6.9%) 17/111 (15.3%) 0.089
rest -100 {} ['16/22', '9/15'] 4/54 (7.4%) 18/125 (14.4%) 0.191
rest -100 {'quiet': True} ['8/14', '5/11'] 3/38 (7.9%) 16/111 (14.4%) 0.298
rest -100 {'more': True} ['14/22', '8/15'] 3/52 (5.8%) 19/127 (15.0%) 0.089
rest -100 {'limit': 0.1} ['6/22', '5/15'] 0/23 (0.0%) 22/156 (14.1%) 0.054
rest -100 {'limit': 0.15} ['11/22', '6/15'] 3/42 (7.1%) 19/137 (13.9%) 0.245
rest -100 {'limit': 0.23} ['15/22', '8/15'] 3/52 (5.8%) 19/127 (15.0%) 0.089
held any {} ['5/20', '7/12'] 4/30 (13.3%) 7/49 (14.3%) 0.906
held any {'quiet': True} ['5/20', '7/12'] 4/28 (14.3%) 7/50 (14.0%) 0.972
held any {'more': True} ['5/20', '5/12'] 3/28 (10.7%) 8/51 (15.7%) 0.541
held any {'limit': 0.1} ['3/20', '4/12'] 1/9 (11.1%) 10/70 (14.3%) 0.796
held any {'limit': 0.15} ['4/20', '4/12'] 2/21 (9.5%) 9/58 (15.5%) 0.497
held any {'limit': 0.23} ['5/20', '5/12'] 3/28 (10.7%) 8/51 (15.7%) 0.541
held -100 {} ['4/20', '3/10'] 2/22 (9.1%) 9/56 (16.1%) 0.425
[... 23 more lines not kept]
```

**Agent**

Now the notebook edits.

**Agent calls Bash**

```bash
cp entries/glassburn-2026/reproduce_glassburn_2026.ipynb $TMPDIR/w/orig.ipynb
cat > $TMPDIR/w/edit_nb.py <<'E'
import json,nbformat,sys
W=sys.argv[1]; P='entries/glassburn-2026/reproduce_glassburn_2026.ipynb'
nb=nbformat.read(W+'/orig.ipynb',4); C=nb.cells
def rep(i,*prs):
    s=C[i].source
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a[:90]); s=s.replace(a,b)
    C[i].source=s
def app(i,t): C[i].source=C[i].source.rstrip('\n')+'\n'+t.strip('\n')
ins=[]   # (after index, cell)
def add(i,kind,src,tags=None):
    c=nbformat.v4.new_code_cell(src.strip('\n')) if kind=='code' else nbformat.v4.new_markdown_cell(src.strip('\n'))
    if tags: c.metadata['tags']=tags
    ins.append((i,c))

rep(0,("| Responses in anterior and posterior SuM (`fig4i-responses-anterior-and-posterior`) | blocked, data missing |","| Responses in anterior and posterior SuM (`fig4i-responses-anterior-and-posterior`) | blocked, metadata insufficient |"),
      ("| No marker predicts burst-wave firing (`fig5-burst-wave-no-marker`) | blocked, data missing |","| No marker predicts burst-wave firing (`fig5-burst-wave-no-marker`) | blocked, data missing for the NOS+ cells; the other three groups are shown |"))

# ---- inferred steps (B11): the check itself
app(4,'''
print("cells whose first recording has inferred steps:", ok[~ok.has_current.astype(bool)].cell.nunique(), "; schemes:", cells.loc[ok[~ok.has_current.astype(bool)].cell.unique()].group.value_counts().to_dict(), "(no Tac1 or PV cell)")
''')

# ---- mediolateral coding (B4)
rep(6,("MATLAB's `ranova` does with a categorical within-design. Both are shown.","MATLAB's `ranova` does with a categorical within-design. Both are shown. Only the orthogonal contrasts test the region: the\neffect-coded ones are not zero for a mouse with the same count in every ROI, so their F also tests whether the overall count\ndiffers from zero, and it is large even without any difference between regions."))
app(21,'''
flat = np.ones(10)
print("\\ncontrast scores of a mouse with one punctum in every ROI, so no regional difference: effect coded",
      np.round(flat @ sc.contrasts(10, True)["mediolateral"], 2), ", orthogonal", np.round(flat @ sc.contrasts(10)["mediolateral"], 2) + 0.0)
g = auto.assign(n=auto.groupby("mouse").n.transform("mean"))      # every ROI given its mouse's mean: no regional difference
y, mm = sc.puncta_wide(g)
q = sc.rm_anova(y, sc.between(mm), sc.contrasts(10, True)["mediolateral"]).loc["intercept"]
print(f"effect-coded F with every ROI set to its mouse's mean: F(2,20) = {q.F:.1f}, P = {q.p:.2g}, though the regions are then equal")
''')
rep(22,("**Result: reproduced.** The mediolateral factor is significant under every count, design and coding. Automated counts\nwith ten values and effect-coded contrasts give the printed F(2,20) = 92.32. Contrasts orthogonal to the mean give a\nlower F, as the effect-coded ones over 4, 2 and 4 ROIs also carry part of the mouse's mean.",
"**Result: reproduced.** The valid test, with contrasts orthogonal to the mean, gives F(2,20) = 71.06 on the automated counts, and\n59.75 to 78.23 over the other counts and designs, all with P below 0.001. Automated counts with ten values and effect-coded\ncontrasts give the printed F(2,20) = 92.32, but that F is not a valid test of the region: over 4, 2 and 4 ROIs it also\ntests the mouse's overall count, and stays large when every ROI of a mouse is given the same count."))

# ---- post hoc model (B2, B14)
rep(12,('print("\\nTukey-Kramer, from the ANOVA with sex and virus (a) and from a one-way ANOVA of the four schemes (b):")',
 'print("\\nTukey-Kramer, from the ANOVA with sex and virus (a) and from a one-way ANOVA of the four schemes (b); paper, Table A2: < 0.001 for the first three, then 0.121, 0.0460 and 0.938, the values of (b):")'))
add(22,'md','''
### The model of the regional post hoc tests: an assumption

The paper names Tukey-Kramer tests after its ANOVA but not the model they come from. Three are run for each pair of regions:

1. the repeated-measures model with line, site and line by site between mice;
2. the same with sex and virus, the terms of the ANOVA of Table A1. This is the claims file's reading (a) taken strictly;
3. a one-way ANOVA per scheme on the per-mouse values, its reading (b).

Assumption: The first is adopted where the three disagree, which happens for one claim, `fig2h-dorsal-medial-sparse`. The claims file
does not list it. The reason is that it gives every printed P value of the regional comparisons in Table A2, and the same model gives
the printed comparisons of the four schemes, so it is very likely what the authors ran. It is a repeated-measures model like
reading (a), and the paper says that the two viruses were pooled (Terminal quantification, paragraph 2). The match was seen
after running all three, so this is a choice made on the results. Under the second or third model that claim
would be partially reproduced.
''')
rep(26,("although its Methods list sex and virus as well. With sex\nand virus in the model one of the four tests fails (SST+ medial against contralateral), and a one-way\nANOVA per scheme, which ignores that the three values come from one mouse, also gives fewer significant pairs.",
"although its Methods list sex and virus as well. With sex\nand virus in the model one of the four tests fails (SST+ medial against contralateral, P = 0.065), and a one-way\nANOVA per scheme, which ignores that the three values come from one mouse, fails for that pair in both lines (P = 0.162 and\n0.146). By either of these readings the claim would be partially reproduced."))

# ---- notes on sweeps (C)
add(37,'md','''
The authors' notes on sweeps for the responding cells, as they stand in the index, and what is read from them. The notes
name the file and sweeps for the amplitudes and the sweep of the gabazine application.
''')
add(37,'code','''
q = lt.notes[lt.notes.CellCode.isin(cells.index[cells.R1]) & lt.notes.FileNotes.notna()]
runs = lambda s: "" if not isinstance(s, list) else ",".join(map(str, s)) if s != list(range(s[0], s[-1] + 1)) else f"{s[0]}..{s[-1]}"
for r in q.itertuples():
    print(f"{r.CellCode} | {r.Filename} | {r.FileNotes}\\n      read as: including {runs(r.inc) or '-'}; excluding {runs(r.exc) or '-'}; gabazine {'-' if pd.isna(r.gab) else int(r.gab)}")
print("\\nauthors' description of each response:")
print(cells[cells.R1].groupby("LightResponseType").apply(lambda g: ", ".join(g.index), include_groups=False).to_string())
''')

# ---- recordings (B10)
rep(38,("the dataset does not label which is which. Assumptions: the first recording of a cell is the one from rest, and the one\nfrom -60 mV is the recording whose baseline is nearest -60 mV, within 4 mV.",
"the dataset does not label which is which. Assumptions: the first recording of a cell is the one from rest, and the one\nfrom -60 mV is a later one (\"and then\"), the one whose baseline is nearest -60 mV, within 4 mV. Two other rules are shown where they\nmatter: any recording near -60 mV, so that a cell resting there has one recording under both labels, and only\nrecordings with a measured baseline current of more than 5 pA. The table below gives the baseline voltage and current of every recording."))
rep(39,('"; where it is also the first recording:", sum(fr.held.get(c) == fr.rest[c] for c in have))',
 '"(a later one than the first)")\nanyf = sc.Firing(sweeps, held_from="any")\nprint("under the rule that allows the first recording:", sum(c in anyf.held for c in have), "cells, for", sum(anyf.held.get(c) == fr.rest[c] for c in have), "of them the first recording itself; with more than 5 pA of measured baseline current:", sum(c in sc.Firing(sweeps, held_from="current").held for c in have))'))
s=C[39].source; k=s.index('    cells[f"quiet {w} {s}"]'); C[39].source=s[:k]+'    cells[f"quiet {w} {s}"] = pd.Series({c: fr.rebound(c, w, s, quiet=True) for c in have})'
add(39,'code','''
print("every readable current-clamp recording: baseline voltage (mV) / baseline current (pA, ? where not in the file) / first and last step (pA);")
print("r marks the recording taken as from rest, h the one taken as from -60 mV")
for c in have:
    out = []
    for f in fr.files[c]:
        g = fr.g[c, f]
        i = g.ibase.median()
        out.append(f"{'r' if f == fr.rest[c] else 'h' if f == fr.held.get(c) else ' '} {g.vbase.median():.0f}/{'?' if np.isnan(i) else format(i, '.0f')}/{g.step_pA.min():.0f}..{g.step_pA.max():.0f}")
    print(f"{c} ({cells.group[c]}):", " | ".join(out))
''')

# ---- rebound (B7)
rep(55,("recording (from rest or from -60 mV). The dataset does not record the authors' call. A variant leaves out sweeps with\nspikes before the step, in which a spike after it need not be a rebound.",
"recording (from rest or from -60 mV). The dataset does not record the authors' call. A variant leaves out sweeps with\nspikes before the step, in which a spike after it need not be a rebound, and another asks for a higher rate in the 0.23 s after\nthe step than before it.\n\nAssumption: how long after the step a spike still counts is open. The paper only says that cells \"fire action potentials after\nrelease from a hyperpolarizing current step\" (Results, burst-wave section, paragraph 4), so no limit is adopted and any spike up to the\nend of the sweep counts. That is 0.23 s in the files of 2022 and 2023 and 0.73 s in those of 2025. Limits of 0.05 to 0.23 s are\nshown; the last gives all files the same window. All Tac1 cells are from 2025."))
rep(56,('print("paper: Tac1+ 8/22','''LIMITS = (0.05, 0.1, 0.15, 0.2, 0.23)


def rebound_calls(w, s, **kw):
    return pd.Series({c: fr.rebound(c, w, s, **kw) for c in have}).reindex(cells.index)


print("\\nother rebound rules, Tac1+ and Tac1- cells (paper 8/22 and 11/16):")
hits = 0
for w, s in READ:
    for kw, name in [(dict(limit=x), f"within {x} s") for x in LIMITS] + [(dict(more=True), "rate above that before the step")]:
        z = rebound_calls(w, s, **kw)
        (a, n), (b, m) = ((int(v.sum()), len(v)) for v in (z[cells.kept & (cells.group == g)].dropna() for g in ("Tac1+", "Tac1-")))
        p = stats.chi2_contingency([[a, n - a], [b, m - b]], correction=False)[1] if a + b else np.nan
        hits += abs(100 * a / n - 36.4) <= 3.64 and abs(100 * b / m - 68.8) <= 6.88
        print(f"  {NAMES[w, s]}, {name}: Tac1+ {a}/{n} ({100 * a / n:.0f}%), Tac1- {b}/{m} ({100 * b / m:.0f}%), P = {p:.3f}")
print("of these rules, with both shares within the paper's tolerance:", hits)
print("\\npaper: Tac1+ 8/22'''))
app(56,'''
print("\\nfrom rest: rate before the step (Hz, mean over the hyperpolarizing sweeps), and the first spike after each step (ms; - for none), from -150 to -25 pA:")
for c in q.index:
    g = fr.get(c, "rest")
    g = g[g.step_pA < 0]
    print(f"  {c} {q.group[c]}: {g.pre.map(len).mean() / sc.protocol(2025)[1]:.1f} Hz |", " ".join("-" if len(t) == 0 else f"{1e3 * t[0]:.0f}" for t in g.post))
''')
rep(57,("after the\n-100 pA step from rest it reverses. The first reading is adopted because it is the criterion's first and covers all 38 cells.",
"after the\n-100 pA step from rest it reverses. A limit on the time after the step does not help: under none of the limits, nor when the rate must exceed\nthat before the step, are both shares within the paper's tolerance. The first reading is adopted because it is the criterion's first and covers all 38 cells."))

# ---- evoked rates (B1, C)
rep(61,("The rate is the spike count over the 500 ms step, from the recording near -60 mV. Not every cell has every step, so \"all steps\nshared by every cell\" depends on the cells kept: cells whose recording stops before +50 pA are left out, and the table shows\nthe shared range and wider ones, which fewer cells cover.",
"The rate is the spike count over the 500 ms step, from the recording near -60 mV (a later one than the first, within 4 mV). Not every\ncell has every step, so \"all steps shared by every cell\" depends on the cells kept: cells whose recording stops before +50 pA are left\nout, and the table shows the shared range and wider ones, which fewer cells cover.\n\nAssumption: \"the positive steps only\" is read as the positive steps shared by every cell kept, as a repeated-measures ANOVA needs every\nstep of every cell. The paper does not give its range of steps, so every upper limit from 50 to 300 pA is shown, each with the cells that\nhave all of its steps."))
rep(62,('def evoked(g1, g2, tol=4.0, drop=None, tops=(50, 75, 100, 150, 200)):\n    f = sc.Firing(sweeps, tol)','def evoked(g1, g2, tol=4.0, drop=None, tops=(50, 75, 100, 125, 150, 175, 200, 250, 300), held_from="later"):\n    f = sc.Firing(sweeps, tol, held_from)'),
 ('x, y = evoked("Tac1+", "Tac1-")[1:]\nanimals(x, y)','''def rules(g1, g2, drop_top=False):
    """Lowest P over all ranges, by the rule for the recording from -60 mV."""
    for how, name in (("later", "a later recording (adopted)"), ("any", "any recording"), ("current", "more than 5 pA of baseline current")):
        for tol in (4, 6):
            t, a, b = evoked(g1, g2, tol, held_from=how)
            line = f"{name}, within {tol} mV: {len(a)} and {len(b)} cells, shared steps P = {t.p[0]:.3f}, positive {t.p[1]:.3f}, lowest over the ranges {t.p.min():.3f} ({t.range[t.p.idxmin()]})"
            if drop_top:
                u = evoked(g1, g2, tol, drop=[a.max(axis=1).idxmax()], held_from=how)[0]
                line += f"; without the highest cell {u.p[0]:.3f}, {u.p[1]:.3f}, {u.p.min():.3f} ({u.range[u.p.idxmin()]})"
            print(line)


def by_cell(a, b, hi=300):
    """Rate (Hz) of every cell at every step."""
    q = pd.concat([a, b])
    q = q[[c for c in q.columns if 0 <= c <= hi]]
    q.columns = q.columns.astype(int)
    print("\\nrate (Hz) of each cell at each step (pA); blank where the step was not run; no cell fires faster than",
          f"{pd.concat([a, b])[[c for c in a.columns.union(b.columns) if c < 0]].max().max():.0f} Hz at a negative step:")
    print(q.assign(group=cells.group[q.index]).to_string(na_rep="", float_format="{:.0f}".format))


print("\\nby the rule for the recording from -60 mV:")
rules("Tac1+", "Tac1-")
x, y = evoked("Tac1+", "Tac1-")[1:]
animals(x, y)'''))
app(62,'by_cell(x, y)')
rep(112,("As for the Tac1 cells above, from the recording near -60 mV, and again without the SuM->dHi cell with the highest rate.",
"As for the Tac1 cells above, from the recording near -60 mV, and again without the SuM->dHi cell with the highest rate. Two assumptions bear\non this claim. The positive steps are those shared by every cell kept. The recording from -60 mV is a later one than the first, as the\npaper made it after the one from rest; an earlier version of this notebook allowed the first recording too, which\nadded cells that happen to rest near -60 mV, and that rule is shown for comparison."))
rep(113,('x, y = evoked("SuM->dHi", "SuM->vHi")[1:]\nanimals(x, y)','print("\\nby the rule for the recording from -60 mV:")\nrules("SuM->dHi", "SuM->vHi", True)\nx, y = evoked("SuM->dHi", "SuM->vHi")[1:]\nanimals(x, y)'))
app(113,'by_cell(x, y)')

# ---- amplitude, missing cell (B8)
app(77,'''
print("\\nthe ninth non-fluorescent cell, LG318_1_4nf, given any amplitude:")
for col, mean in (("amp_inc", 25.6), ("amp_exc", 29.9)):
    x, y = a[col].dropna().values, b[col].dropna().values
    implied = 9 * mean - y.sum()
    ps = [stats.mannwhitneyu(x, np.r_[y, v]).pvalue for v in np.r_[0, np.sort(np.r_[x, y]) + 0.01]]
    print(f"  {col}: the paper's mean of {mean} pA over nine cells implies {implied:.0f} pA for it, which gives P = {stats.mannwhitneyu(x, np.r_[y, implied]).pvalue:.3f}; over all values P = {min(ps):.3f} to {max(ps):.3f}")
''')
# ---- LG396 pairs (B13)
app(80,'''
c, f = "LG396_1_2f_ch2", "2023_08_26_0032.abf"
g = lt.gab[f]
z = sc.smooth(lt.sweeps(c, [(f, k) for k in range(1, g)]).mean(0))[0]
o2 = sc.at(lt.x[c, f]["ttl_ms"][2])
a1, a2 = z[sc.at(2):sc.at(25)].max(), z[o2 + 40:o2 + 500].max()
print(f"{c}: files at -60 mV are voltage steps with one pulse; its only file with paired pulses is held at {np.median(lt.x[c, f]['hold'][:g - 1]):.0f} mV, where the current is outward: "
      f"{a1:.1f} and {a2:.1f} pA over the {g - 1} sweeps before gabazine, ratio {(a2 - a1) / (a2 + a1):.2f}")
''')

# ---- onsets (B3)
rep(82,("baseline noise, and the line through 20% and 80% of the rise. The first, 10% of the peak, is a common choice; it is an\nassumption. Times count from the light command.",
"baseline noise, and the line through 20% and 80% of the rise. The first, 10% of the peak, is a common choice; it is an\nassumption. Times count from the light command.\n\nThe two mixed cells have an inward deflection first and an outward one after it. By the larger deflection LG361_2_11f is outward, and its onset is that of\nthe outward part. Variants give it the onset of its earlier inward part, leave it or both mixed cells out, or class the two the\nother way round, which also gives 23 inward and 9 outward. A further check asks whether small size alone delays the onset: the averaged traces of the\nlarge inward responses are scaled to the size of each outward one, the noise of that outward cell before the light is added, and the onset is\nread again. The last figure shows every averaged trace with its onset."))
app(83,'''
A, B = "LG361_2_11f_ch1", "LG319_2_5f_ch2"
rows = []
for which in ("exc", "inc"):
    for ms in (0.5, 1.0):
        t = pd.DataFrame([sc.response(lt, c, ms, which) for c in T.index]).set_index("cell")
        other = {c: sc.response(lt, c, ms, which, sign=-T["sign"][c]) for c in (A, B)}
        for col, name in DEFS.items():
            i, o = t[col][T["sign"] < 0].dropna(), t[col][T["sign"] > 0].dropna()
            early = o.where(o.index != A, other[A][col])
            si, so = i.drop(B), o.drop(A)
            si[A], so[B] = other[A][col], other[B][col]
            p = lambda u, v: stats.mannwhitneyu(u, v).pvalue
            rows.append({"sweeps": {"exc": "with a current", "inc": "all"}[which], "smooth_ms": ms, "onset": name, "as above": p(i, o), "LG361 at its inward part": p(i, early),
                         "without LG361": p(i, o.drop(A)), "without both": p(i.drop(B), o.drop(A)), "classed the other way": p(si, so)})
V = pd.DataFrame(rows)
print("\\nP with the two mixed cells treated otherwise:")
print(V.round(3).to_string(index=False))
print("definitions with P < 0.05, of 24:", (V.iloc[:, 3:] < 0.05).sum().to_dict())
x = {c: sc.response(lt, c, sign=-T["sign"][c]) for c in (A, B)}
print(f"onset at 10% of the peak: {A} outward part {T.on_10[A]:.1f} ms, inward part {x[A]['on_10']:.1f} ms; {B} inward part {T.on_10[B]:.1f} ms, outward part {x[B]['on_10']:.1f} ms")

rows = []
for b in inw.index[inw.amp_exc > 25]:
    big = -sc.smooth(lt.sweeps(b, lt.source(b)[2]).mean(0))[0]
    for c in out.index:
        noise = sc.smooth(lt.sweeps(c, lt.source(c)[2]).mean(0))[0][sc.PRE - 600:sc.PRE - 180]   # 30 to 9 ms before the light
        z = big * T.amp_exc[c] / T.amp_exc[b]
        z[sc.PRE - 100:sc.at(16)] += noise
        rows.append(dict(inward=b, outward=c, shift=sc.onset(z) - sc.onset(big)))
S = pd.DataFrame(rows)
print(f"\\nonset at 10% of the peak of {S.inward.nunique()} large inward responses scaled to the size and given the noise of each of the {S.outward.nunique()} outward ones: shift {S['shift'].mean():+.2f} ms on average "
      f"(SD {S['shift'].std():.2f}, range {S['shift'].min():+.2f} to {S['shift'].max():+.2f}); by outward cell {S.groupby('outward')['shift'].mean().min():+.2f} to {S.groupby('outward')['shift'].mean().max():+.2f} ms; the difference to explain is {out.on_10.mean() - inw.on_10.mean():.2f} ms")
''')
add(83,'code','''
fig, ax = plt.subplots(6, 6, figsize=(13, 11), sharex=True)
panels = [(c, None) for c in list(inw.index) + list(out.index) if not np.isnan(T.on_10[c])] + [(A, -1), (B, 1)]
w = (t_ms := (np.arange(sc.WIN) - sc.PRE) / 20) > -10
w &= t_ms < 26
lo, hi = np.inf, -np.inf
for a, (c, s) in zip(ax.ravel(), panels):
    r = sc.response(lt, c, sign=s)
    z = sc.smooth(lt.sweeps(c, lt.source(c)[2]).mean(0))[0]
    a.axhline(0, color=GREY, lw=0.5)
    a.plot(t_ms[w], z[w], color=BLUE if r["sign"] < 0 else ORANGE, lw=1)
    a.axvline(r["on_10"], color="#3d3d3a", lw=1.2)
    a.axvline(r["on_2sd"], color="#3d3d3a", lw=1, ls=":")
    a.set_title(f"{c[:-4]}{'' if s is None else ', other part'}: {r['on_10']:.1f}", fontsize=8)
    lo, hi = min(lo, z[w].min()), max(hi, z[w].max())
for a in ax.ravel()[len(panels):]:
    a.axis("off")
fig.supxlabel("time from the light command (ms)", fontsize=9)
fig.supylabel("current (pA), own scale", fontsize=9)
fig.suptitle("Averaged traces of the responses (blue inward, orange outward). Line: onset at 10% of the peak, given in the title; dotted: at 2 SD of the baseline", fontsize=9)
fig.tight_layout()
plt.show()
print(f"{len(panels)} panels; range of the plotted traces {lo:.1f} to {hi:.1f} pA, each panel on the full range of its trace")
print("onset at 10% of the peak and at 2 SD (ms):", {c: (round(T.on_10[c], 1), round(T.on_2sd[c], 1)) for c, s in panels if s is None})
''')
rep(84,("inward\nresponses of the same size do not start late, but there are few of them.",
"inward\nresponses of the same size do not start late, but there are only 6 of them (P = 0.175 against the outward ones). Size and noise do not explain it either: large inward\nresponses scaled down to the outward ones shift by about 0.1 ms on average. The mixed cell LG361_2_11f has an inward part from 4.6 ms; with\nthat as its onset P is 0.037, without the cell 0.031, and most definitions still give P below 0.05. With 9 outward responses the evidence is not strong."))

# ---- gabazine (B5)
rep(85,("sweeps cross 4 SD at a consistent latency. The current left at the latency of the peak is given as well.",
"sweeps cross 4 SD at a consistent latency. The current left at the latency of the peak is given as well.\n\nThe skip of four sweeps and the threshold are assumptions; the skip was chosen after seeing that one cell fails without it, and skips of none to five are shown. A cell with\nfewer than five consistent sweeps before gabazine passes this test whatever the drug does, so the result is also given for the\ninformative cells. The authors' own call, the first reading of the criterion, is looked for in their notes."))
rep(86,('''for delay in (1, 3, 5):
    g = gabazine(delay)[0].dropna(subset=["sweeps_after"])
    print(f"from {delay} sweeps after the application: eliminated {int(g.eliminated.sum())} of {len(g)}; not: {list(g.index[g.eliminated == False])}")
''','''q = index[index.CellCode.isin(cells.index[cells.R1]) & index.FileNotes.fillna("").str.contains("gabazine")]
said = q[q.FileNotes.str.contains("eliminat|recover")]
print(f"authors' notes that name gabazine: {len(q)} files of {q.CellCode.nunique()} cells; notes that say what it did:")
for r in said.itertuples():
    print(f"  {r.CellCode}, {r.Filename}: {r.FileNotes}")
print()
for delay in (1, 2, 3, 4, 5, 6):
    g = gabazine(delay)[0].dropna(subset=["sweeps_after"])
    k = g[g.sweeps_before >= 5]
    print(f"{delay - 1} sweeps skipped after the application: eliminated {int(g.eliminated.sum())} of {len(g)}, not {list(g.index[g.eliminated == False])}; of the cells with five consistent sweeps before it {int(k.eliminated.sum())} of {len(k)}")
'''))
app(86,'''
k = g[g.sweeps_before >= 5]
print(f"informative cells: {int(k.eliminated.sum())} of {len(k)} eliminated, {int((k.sign < 0).sum())} inward and {int((k.sign > 0).sum())} outward")
print("LG396_1_2f_ch2 counts as inward by its sign at -60 mV; at the -45 mV of this test its current is outward (authors' note)")
''')
s=C[87].source
C[87].source='''**Result: reproduced**, resting on an assumption about the wash-in. In all 14 measurable cells, 9 inward and 5 outward by their sign at -60 mV, the
response is gone under gabazine: a median of 4% of the current is left at the latency of the peak. Only 10 of the 14 are informative, as the other four had
fewer than five consistent sweeps in the ten before gabazine; for those only the current left (at most 9%) speaks. All 10 are eliminated.
Counting from the first sweep after the application, one cell (LG362_1_7nf, whose file ends ten sweeps after it) still has five consistent
sweeps, and 13 of 14 (93%) would be eliminated, which the criterion calls partly reproduced; skipping two sweeps or more gives 14 of 14. That cell has only six sweeps
in the window used, three of them still crossing the threshold. It and LG360_2_5nf keep 15 and 16% of their current, above its noise. The authors' notes record
the outcome for two cells only: elimination in LG318_1_4nf, the cell without a current trace, and recovery after wash-out in LG314_2_6f. The index has 15
responding cells with gabazine, against the paper's 16.'''

# ---- burst wave (B11, B12)
rep(94,("so the agreement of B2 with B1 is not independent\nsupport.","so the agreement of B2 with B1 is not independent\nsupport, and the 20 ms limit also caps the mean first interval of the B2 cells, so that this mean is not a test of the paper's value either.\nThe step sizes of 74 recordings are inferred, so the values are also given without them and with the inferred steps shifted."))
rep(95,('''    s = pd.Series({c: fr.first_burst(c, "rest", q, i)["b2"] for c in have})
    print(f"  B2 with interval <= {q} ms and pause >= {i} ms: {int(s.sum())} cells, {int(s[k.index[k.burst]].sum())} of the authors' {int(k.burst.sum())}")''',
'''    v = pd.DataFrame({c: fr.first_burst(c, "rest", q, i) for c in have}).T
    s = v.b2.astype(bool)
    print(f"  B2 with interval <= {q} ms and pause >= {i} ms: {int(s.sum())} cells, {int(s[k.index[k.burst]].sum())} of the authors' {int(k.burst.sum())}; their mean first interval {v.isi[s].astype(float).mean():.2f} ms")'''),
('ex = B["rest"].loc[k.index[k.burst]].query("b2").index[:3]','''measured = {c for c in have if fr.get(c, "rest").has_current.all()}
v = B["rest"].isi.reindex(k.index[k.burst])
u = v[[c in measured for c in v.index]]
print(f"B1 cells whose steps are measured: first interval {u.mean():.2f} +- {u.sem():.2f} ms (n = {len(u)}); within 9.98 +- 1.30: {abs(u.mean() - 9.98) <= 1.3}; inferred steps in {[c for c in v.index if c not in measured]}")
print("with all inferred steps shifted (pA): mean first interval of the B1 cells (ms), B2 cells, and rebound after -100 pA from rest in the Figure 4 cells")
SHIFTED = {}
for off in (-50, -25, 0, 25, 50):
    s2 = sweeps[sweeps.usable.astype(bool)].copy()
    s2.loc[~s2.has_current.astype(bool), "step_pA"] += off
    f2 = SHIFTED[off] = sc.Firing(s2)
    r = pd.DataFrame({c: f2.first_burst(c, "rest") for c in have}).T
    print(f"  {off:+d}: {r.isi[k.index[k.burst]].astype(float).mean():.2f} ms, {int(r.b2.sum())} cells, {int(np.nansum([f2.rebound(c, 'rest', '-100') for c in have if cells.group[c] in ('nf', 'SuM->dHi', 'SuM->vHi')]))} cells")

ex = B["rest"].loc[k.index[k.burst]].query("b2").index[:3]'''))
rep(96,("From -60 mV the same cells have first intervals of about 92 ms on average, so by that reading the interval fails.",
"@@HELD_ISI@@ The interval is close to its limit of 11.28 ms: without the two burst-wave cells\nwhose steps are inferred it is 11.79 ms, outside the tolerance, and it also leaves it if the inferred steps are 25 pA too high."),
 ("just inside on the 233 with current steps), 15 of them the authors'.","just inside on the 233 with current steps), 15 of them the authors'. Its mean\ninterval, 9.34 ms, is held down by its own 20 ms limit and is no support for the paper's value."))

# ---- fig5f (B7)
rep(104,('rebound_table(LAB + ["nf"])\n','''rebound_table(LAB + ["nf"])


def rebound_rules(groups, reads=READ):
    """The same test on the authors' calls with other rebound rules."""
    q, n = cells[cells.kept & cells.group.isin(groups)], 0
    for w, s in reads:
        for kw, name in [(dict(limit=x), f"within {x} s") for x in LIMITS] + [(dict(more=True), "rate above that before the step"), (dict(quiet=True), "no spikes before the step")]:
            z = rebound_calls(w, s, **kw)[q.index].dropna()
            r1 = q.R1[z.index]
            a, na, b, nb = int(r1[z == 1].sum()), int((z == 1).sum()), int(r1[z == 0].sum()), int((z == 0).sum())
            r = sc.proportions(a, na, b, nb) if na else None
            print(f"  {NAMES[w, s]}, {name}: rebound {a}/{na}, other {b}/{nb}" + (f"; chi2 P = {r['p_chi2']:.3f}, Fisher {r['p_fisher']:.3f}" if r else ""))


print("\\nother rebound rules, authors' calls of responses:")
rebound_rules(LAB + ["nf"])
print("\\nany step from rest, no limit, with the inferred steps shifted (pA):")
q = cells[cells.kept & cells.group.isin(LAB + ["nf"])]
for off, f2 in SHIFTED.items():
    z = pd.Series({c: f2.rebound(c, "rest", "any") for c in q.index if c in f2.rest}).dropna()
    r = sc.proportions(int(q.R1[z.index][z == 1].sum()), int((z == 1).sum()), int(q.R1[z.index][z == 0].sum()), int((z == 0).sum()))
    print(f"  {off:+d}: rebound {r['a']}, other {r['b']}, P = {r['p_chi2']:.3f}")
z = cells["rebound rest any"][[c for c in q.index if c in measured]].dropna()
r = sc.proportions(int(q.R1[z.index][z == 1].sum()), int((z == 1).sum()), int(q.R1[z.index][z == 0].sum()), int((z == 0).sum()))
print(f"  only cells with measured steps: rebound {r['a']}, other {r['b']}, P = {r['p_chi2']:.3f}")
'''))
app(104,'''
print("\\nfrom rest, per cell: rate before the step (Hz), and the first spike after each hyperpolarizing step (ms; - for none), in the order of the steps; * marks a responding cell")
for c in q.index:
    g = fr.get(c, "rest")
    if g is not None:
        g = g[g.step_pA < 0]
        print(f"  {c}{'*' if cells.R1[c] else ''}: {g.pre.map(len).mean() / sc.protocol(int(g.file.iloc[0][:4]))[1]:.1f} |", " ".join("-" if len(v) == 0 else f"{1e3 * v[0]:.0f}" for v in g.post))
''')
C[105].source='''**Result: reproduced**, resting on an assumption about what counts as rebound. With any spike after the step counted, no reading finds an association at P < 0.05.
The shares are not the paper's 13.2% and 10.9%, though: after any step from rest, cells with rebound firing respond less often (5/73, 6.8%, against 17/110, 15.5%; P = 0.080).
The result depends on the time allowed after the step. Counting only spikes within 0.1 s or 0.15 s from rest, rebound cells respond less often at P = 0.010 and 0.041,
and the claim would not be reproduced; within 0.05, 0.2 or 0.23 s P is above 0.05. No limit is adopted, as the paper states none and as it calls 91 of 183 cells
rebound cells, more than the 73 found without a limit, so that a limit moves away from its count. The dataset does not record which cells the authors counted.'''
app(107,'''
print("\\nother rebound rules, authors' calls of responses:")
rebound_rules(["Tac1+", "Tac1-"])
''')
rep(108,("Fisher's exact test finds no association under any reading.","Fisher's exact test finds no association under any reading, nor under any limit on the time after the step."))

C[114].source='@@FIGA4N@@'
rep(115,("Twelve claims need data that are not in the dataset. Nine rest on histology and tracing (Figures 1, A1 and A3); the files\nare patch-clamp sessions and SypEGFP stacks only. One needs the position of each patched cell (Figure 4I). Two need cells that were not\ndeposited: the NOS+ cells (`fig5-burst-wave-no-marker`) and the cells projecting to the medial septum\n(`fig5-septal-projecting-no-burst-wave`). What the dataset shows of the first of these two is given here.",
"Twelve claims cannot be tested. Nine rest on histology and tracing (Figures 1, A1 and A3), which are not in the dataset; the files\nare patch-clamp sessions and SypEGFP stacks only. One needs the position of each patched cell (Figure 4I): the recordings are there, but\nnothing says from which level each section comes (see the problem on section numbers below). Two need cells that were not\ndeposited: the NOS+ cells (`fig5-burst-wave-no-marker`) and the cells projecting to the medial septum\n(`fig5-septal-projecting-no-burst-wave`). Three of the four groups of the first of these two are in the dataset, and are tested here."))
add(116,'md','''
The part that can be tested agrees with the paper: 1/22 Tac1+, 1/16 Tac1- and 0/13 PV+ cells are burst-wave cells by the authors' calls, the paper's counts, and Fisher's exact
test of Tac1+ against Tac1- gives P = 1. The claim stays blocked because its criterion needs the NOS+ cells.
''')
rep(119,('words = ["bregma",','words = ["section", "slice", "bregma",'),
 ('text = " ".join(str(v) for v in index.drop(columns="InjectionScheme").values.ravel()).lower()\nprint("words in the index outside the injection column:", {w: text.count(w) for w in words})',
  'for name, d in (("outside the injection column", index.drop(columns="InjectionScheme")), ("in the injection column", index[["InjectionScheme"]])):\n    text = " ".join(str(v) for v in d.values.ravel()).lower()\n    print(f"words in the index {name}:", {w: text.count(w) for w in words})'))
add(129,'code','''
c = sc.read_excel(files["sourcedata/file_organization.xlsx"][0], sheet_name="Sheet1")
c = c.assign(first=c.groupby("CellCode").Filename.transform("min")).drop_duplicates("CellCode")
c = c[~c["LightResponse?"].str.startswith("exclude")].copy()
c["digit"] = c.CellCode.str.extract(r"^LG\\d+_(\\d+)_")[0]
c["scheme"] = c.SuMFluorescenceScheme.map({"TAC1-TOM": "Tac1", "PV (viral fluorescence)": "PV"}).fillna("Figure 4")
print("cell codes read LG<mouse>_<digit>_<cell>; mice, and different pairs of mouse and digit (paper: sections):")
for s, p in (("Tac1", "7 mice, 12 sections"), ("PV", "2 mice, 4 sections"), ("Figure 4", "41 mice, 77 sections")):
    g = c[c.scheme == s]
    print(f"  {s}: {g.Animal.nunique()} mice, {g.groupby(['Animal', 'digit']).ngroups} pairs (paper {p})")
span = c.groupby(["Animal", "digit"])["first"].agg(["min", "max"])
order = [bool((g["max"].values[:-1] < g["min"].values[1:]).all()) for _, g in span.groupby(level=0) if len(g) > 1]
print(f"mice with more than one digit whose digits follow the order of recording: {sum(order)} of {len(order)}")
g = c[(c.scheme == "Figure 4") & (c["LightResponse?"] == "yes")]
print("responding cells of the Figure 4 schemes by digit:", g.digit.value_counts().sort_index().to_dict(), "of", c[c.scheme == "Figure 4"].digit.value_counts().sort_index().to_dict(), "cells")
print("nothing in the files explains the digit or says which section is anterior")
''',['finding-section-number'])

rep(130,("| Responses in anterior and posterior SuM (`fig4i-responses-anterior-and-posterior`) | Blocked: data missing |","| Responses in anterior and posterior SuM (`fig4i-responses-anterior-and-posterior`) | Blocked: metadata insufficient |"),
 ("| No marker predicts burst-wave firing (`fig5-burst-wave-no-marker`) | Blocked: data missing |","| No marker predicts burst-wave firing (`fig5-burst-wave-no-marker`) | Blocked: data missing (NOS+ cells; the other three groups agree) |"),
 ("| Rebound firing does not predict input (`fig5f-rebound-not-predictive`) | Reproduced |","| Rebound firing does not predict input (`fig5f-rebound-not-predictive`) | Reproduced (assumption) |"),
 ("| Similar evoked rates by projection (`figa4n-projection-evoked-rate-similar`) | Reproduced |","| Similar evoked rates by projection (`figa4n-projection-evoked-rate-similar`) | Reproduced (assumption) |"),
 ("- The resting potential comes from the first current-clamp recording, not from break-in.","- The resting potential comes from the first current-clamp recording, not from break-in. The recording from -60 mV is taken to be a later one with\n  a baseline within 4 mV of it, as the dataset does not label them.\n- Rebound firing is any spike between the end of the step and the end of the sweep, as the paper gives no time limit. With a limit of 0.1 or\n  0.15 s one claim (`fig5f-rebound-not-predictive`) would not be reproduced.\n- The post hoc tests between regions come from a model without sex and virus, which gives the paper's P values; with them, one claim\n  (`fig2h-dorsal-medial-sparse`) would be partially reproduced."),
 ("- No position, resting potential, amplitude, latency or rebound call is recorded per cell.","- No position, resting potential, amplitude, latency or rebound call is recorded per cell. The cell codes seem to hold a section number, but\n  nothing says so or gives the level of a section."))
for i,c in sorted(enumerate(ins),key=lambda x:(-x[1][0],-x[0])): C.insert(c[0]+1,c[1])
for i,c in enumerate(C):
    c.setdefault('id',f'c{i}')
if len(sys.argv)>2:
    t=json.load(open(sys.argv[2]))
    for c in C:
        for k,v in t.items(): c.source=c.source.replace(k,v)
nbformat.validate(nb); nbformat.write(nb,P); print(len(C))
E
python -c "
import json;d=json.load(open('$TMPDIR/w/orig.ipynb'));print(d['nbformat'],d['nbformat_minor'],[c.get('id') for c in d['cells'][:4]])"
python $TMPDIR/w/edit_nb.py $TMPDIR/w
cat > $TMPDIR/w/dev.py <<'E'
# runs the notebook's code cells on the cached load
import sys,os,json,pickle,time,traceback
W=os.path.dirname(os.path.abspath(__file__)); os.chdir('entries/glassburn-2026'); sys.path.insert(0,'.'); sys.dont_write_bytecode=True
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
nb=json.load(open('reproduce_glassburn_2026.ipynb')); g={}; n=0
plt.show=lambda *a,**k:(plt.savefig(f'{W}/fig{plt.gcf().number}_{time.time():.0f}.png',dpi=60),plt.close('all'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']!='code': continue
    tags=c['metadata'].get('tags',[])
    if any(t.startswith('finding') for t in tags) and not any(t in('finding-section-number','finding-no-per-cell-measures') for t in tags): continue
    if 'series, sweeps, light = sc.load_ephys(files)' in s:
        s=s.split('files = sc.assets()')[0]; exec(s,g); g['files'],g['index'],g['series'],g['sweeps'],g['light']=pickle.load(open(W+'/d.pkl','rb')); g['images']=pickle.load(open(W+'/img.pkl','rb')); continue
    print(f'\n##### [{i}] {tags}',flush=True)
    try: exec(compile(s,f'cell{i}','exec'),g)
    except Exception: traceback.print_exc(file=sys.stdout)
E
time executed/glassburn-2026/.venv/bin/python -W ignore $TMPDIR/w/dev.py > $TMPDIR/w/dev.out 2>&1; grep -n -A12 Traceback $TMPDIR/w/dev.out | head -60; wc $TMPDIR/w/dev.out
```

```
4 5 ['4c1c3dfb', '43bf3b21', '8de5303a', 'b31ef7c3']
138

real	0m51.521s
user	0m50.349s
sys	0m0.556s
1196:Traceback (most recent call last):
1197-  File "/tmp/claude-1001/w/dev.py", line 16, in <module>
1198-    try: exec(compile(s,f'cell{i}','exec'),g)
1199-         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
1200-  File "cell91", line 51, in <module>
1201-  File "executed/glassburn-2026/.venv/lib/python3.13/site-packages/matplotlib/axes/_axes.py", line 1792, in plot
1202-    lines = [*self._get_lines(self, *args, data=data, **kwargs)]
1203-            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
1204-  File "executed/glassburn-2026/.venv/lib/python3.13/site-packages/matplotlib/axes/_base.py", line 331, in __call__
1205-    yield from self._plot_args(
1206-               ~~~~~~~~~~~~~~~^
1207-        axes, this, kwargs, ambiguous_fmt_datakey=ambiguous_fmt_datakey,
1208-        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  1737  19577 135671 /tmp/claude-1001/w/dev.out
```

**Agent**

A variable of mine overwrote the notebook's time axis. I'll fix that and read the output of every changed section.

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/w/edit_nb.py'; s=open(p).read()
i=s.index('A, B = "LG361_2_11f_ch1"'); j=s.index("rep(84,")
b=s[i:j]
for a,c in (('t = pd.DataFrame([sc.response(lt, c, ms, which) for c in T.index])','tab = pd.DataFrame([sc.response(lt, c, ms, which) for c in T.index])'),('i, o = t[col][T["sign"] < 0].dropna(), t[col][T["sign"] > 0].dropna()','i, o = tab[col][T["sign"] < 0].dropna(), tab[col][T["sign"] > 0].dropna()')):
    assert b.count(a)==1; b=b.replace(a,c)
s=s[:i]+b+s[j:]
a='w = (t_ms := (np.arange(sc.WIN) - sc.PRE) / 20) > -10\nw &= t_ms < 26\n'; assert s.count(a)==1
s=s.replace(a,'t_ms = (np.arange(sc.WIN) - sc.PRE) / 20\nw = (t_ms > -10) & (t_ms < 26)\n')
open(p,'w').write(s)
E
python $TMPDIR/w/edit_nb.py $TMPDIR/w; rm -f $TMPDIR/w/fig*.png
executed/glassburn-2026/.venv/bin/python -W ignore $TMPDIR/w/dev.py > $TMPDIR/w/dev.out 2>&1; grep -c Traceback $TMPDIR/w/dev.out; ls $TMPDIR/w/*.png; grep -n "#####" $TMPDIR/w/dev.out
```

```
138
0
/tmp/claude-1001/w/fig1_1798206844.png
/tmp/claude-1001/w/fig1_1798206877.png
/tmp/claude-1001/w/fig1_1798206879.png
/tmp/claude-1001/w/fig1_1798206881.png
/tmp/claude-1001/w/fig1_1798206884.png
/tmp/claude-1001/w/on.png
2:##### [3] ['sanity']
53:##### [4] ['sanity']
73:##### [5] ['sanity']
81:##### [7] []
109:##### [9] ['claim:fig2d-sst-more-than-nos']
143:##### [12] ['claim:fig2d-ventral-sst-densest']
159:##### [15] ['claim:fig2-no-sex-effect']
173:##### [18] ['claim:fig2g-anterior-posterior-similar']
211:##### [21] ['claim:fig2hi-mediolateral-effect']
232:##### [24] []
235:##### [26] ['claim:fig2h-dorsal-medial-sparse']
267:##### [29] ['claim:fig2h-dorsal-ipsi-contra-similar']
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
f=$TMPDIR/w/dev.out; for r in 53,72 211,231 391,404 485,530 769,1019 ; do echo "--- $r"; sed -n ${r}p $f | cut -c1-420; done
```

```
--- 53,72
##### [4] ['sanity']
current clamp: 473 recordings with 8452 sweeps of 234 cells
sweep length (s) by year: {('2022', 1.0): 114, ('2023', 1.0): 3571, ('2025', 1.5): 4767}
measured steps: 7310 sweeps; distance from a multiple of 25 pA, median 1.32, largest 11.40 pA; range -150 to 1100 pA
step between successive sweeps (pA), by recording: {(np.float64(25.0),): 396, (): 3}
steps not in the file: 74 recordings; assigned from the voltage; first sweep then at {-150.0: 71, -100.0: 2, -125.0: 1} pA (paper: steps start at -150 pA)
the same rule on recordings with a measured current: right in 378 of 399 ; error (pA) {25.0: 9, 50.0: 3, -150.0: 2, -75.0: 2, -100.0: 2, -125.0: 1, 100.0: 1, -25.0: 1}
baseline voltage, median -63.0 mV, range -88.4 to -29.3 mV

light files: 779 of 231 cells; light found in 779 ; with a current trace in pA 778
sweep length (samples): {200008: 763, 200006: 14, 100003: 1, 300006: 1}
light command edges (ms from the first), most common: {(np.float64(0.0), np.float64(6.0), np.float64(27.0), np.float64(33.0)): 592, (np.float64(0.0), np.float64(6.0)): 148, (np.float64(0.0), np.float64(6.0), np.float64(17.0), np.float64(23.0)): 13, (np.float64(0.0), np.float64(11.0)): 9}
holding potential (mV), files by nearest 10 mV: {-90.0: 1, -80.0: 4, -70.0: 25, -60.0: 691, -50.0: 42, -40.0: 5, -10.0: 1, 0.0: 10}
largest current excursion around the light, median over files 96 pA, range 15 to 19966 pA

current-clamp recordings with identical values under two names: 0
light recordings with identical values under two names: 0
cell codes in the index without a session file: 0 ; in files but not in the index: 0
cells whose first recording has inferred steps: 44 ; schemes: {'nf': 30, 'SuM->dHi': 14} (no Tac1 or PV cell)
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
f=$TMPDIR/w/dev.out; for r in 1058,1345 1500,1737; do echo "--- $r"; sed -n ${r}p $f | cut -c1-520; done
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bdaa1427-8398-413a-a42a-8375a3998924/tool-results/bc5tt83dn.txt

Preview (first 2KB):
--- 1058,1345
##### [81] ['claim:fig4h-amplitude-similar']
animals: 12 and 9 ; without a measurable amplitude: ['LG318_1_4nf_ch2']
including failed release (paper 27.6 and 25.6): 26.9 (median 7.9, SD 60.6, n = 13) against 16.1 (median 12.3, SD 13.0, n = 8); U = 42, P = 0.500, rank-biserial -0.19
excluding failed release, authors' sweeps (paper 32.1 and 29.9): 30.9 (median 9.1, SD 60.2, n = 13) against 18.6 (median 14.0, SD 14.0, n = 8); U = 44, P = 0.595, rank-biserial -0.15
excluding sweeps below 2 SD of the noise: 28.1 (median 7.8, SD 57.9, n = 13) against 18.2 (median 14.7, SD 12.0, n = 8); U = 34, P = 0.210, rank-biserial -0.35
all sweeps at -60 mV before gabazine: 19.6 (median 5.0, SD 34.3, n = 13) against 14.8 (median 12.0, SD 14.4, n = 8); U = 40, P = 0.414, rank-biserial -0.23

the ninth non-fluorescent cell, LG318_1_4nf, given any amplitude:
  amp_inc: the paper's mean of 25.6 pA over nine cells implies 102 pA for it, which gives P = 0.317; over all values P = 0.285 to 0.841
  amp_exc: the paper's mean of 29.9 pA over nine cells implies 120 pA for it, which gives P = 0.385; over all values P = 0.350 to 0.947

##### [84] ['claim:fig4ef-paired-pulse-depressing']
                    group Animal  sign  n_inc  amp_inc    amp2    ppr  ppr_local  ppr_fixed
cell                                                                                       
LG284_1_4f_CH1   SuM->dHi  LG284   1.0   10.0    3.546     NaN    NaN        NaN        NaN
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la $TMPDIR/w/fig*.png
```

```
-rw-r--r-- 1 runner runner  24185 Dec 25 13:54 /tmp/claude-1001/w/fig1_1798206844.png
-rw-r--r-- 1 runner runner  51135 Dec 25 13:54 /tmp/claude-1001/w/fig1_1798206877.png
-rw-r--r-- 1 runner runner 161830 Dec 25 13:54 /tmp/claude-1001/w/fig1_1798206879.png
-rw-r--r-- 1 runner runner  70947 Dec 25 13:54 /tmp/claude-1001/w/fig1_1798206881.png
-rw-r--r-- 1 runner runner  26499 Dec 25 13:54 /tmp/claude-1001/w/fig1_1798206884.png
```

**Agent calls Bash**

```bash
f=$TMPDIR/w/dev.out; sed -n 1080,1305p $f | cut -c1-600
```

```
LG396_1_2f_ch2   SuM->vHi  LG396  -1.0    5.0   29.830     NaN    NaN        NaN        NaN
LG626_1_3f_ch1   SuM->dHi  LG626  -1.0   10.0    9.105   2.891 -0.518     -0.629     -0.846
LG637_2_6f_ch1   SuM->vHi  LG637  -1.0   10.0    1.692   4.322  0.437      0.399      0.670
LG639_1_1f_ch1   SuM->vHi  LG639  -1.0   10.0    6.747   3.601 -0.304     -0.300     -0.616
LG639_1_4f_ch1   SuM->vHi  LG639   1.0   10.0    8.206   2.608 -0.518     -0.790     -0.677
without paired pulses: ['LG284_1_4f_CH1', 'LG396_1_2f_ch2']
ppr: below 0 in 10 of 11, median -0.30, range -0.73 to 0.44
ppr_local: below 0 in 10 of 11, median -0.35, range -1.30 to 0.40
ppr_fixed: below 0 in 10 of 11, median -0.45, range -1.23 to 0.67
LG396_1_2f_ch2: files at -60 mV are voltage steps with one pulse; its only file with paired pulses is held at -45 mV, where the current is outward: 26.9 and 4.2 pA over the 12 sweeps before gabazine, ratio -0.73

##### [87] ['claim:figa5c-inward-outward-latency-similar']
sign at -60 mV: {'inward': 23, 'outward': 9} (paper 23 inward, 9 outward)
labelled inward and outward: {'LG319_2_5f_ch2': 'inward', 'LG361_2_11f_ch1': 'outward'}
        sweeps  smooth_ms            onset  n_in  n_out  inward  outward  median_in  median_out     P
with a current        0.5       5% of peak    22      9   4.261    6.078      4.075       6.000 0.048
with a current        0.5      10% of peak    22      9   4.455    6.817      4.450       6.900 0.013
with a current        0.5      20% of peak    22      9   4.805    7.833      4.600       7.500 0.000
with a current        0.5 2 SD of baseline    22      9   4.466    8.289      4.200       8.350 0.000
with a current        0.5 3 SD of baseline    22      9   4.600    8.778      4.350       9.000 0.000
[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
f=$TMPDIR/w/dev.out; sed -n 1490,1625p $f | cut -c1-300; sed -n 1684,1737p $f
```

```
LG634_1_3nf_ch1: 2.4 | 118 144 114 133 153 80
  LG634_1_4f_ch2: 7.3 | 34 31 32 31 23 64
  LG634_2_5nf_ch1: 7.9 | 48 52 50 42 39 49
  LG634_2_6f_ch2: 0.0 | - - - 125 246 -
  LG637_2_1nf_ch2: 5.5 | 155 148 133 158 144 109
  LG637_2_2nf_ch1: 0.0 | - - - -
  LG637_2_3f_ch2: 0.0 | - - - -
  LG637_2_4nf_ch1: 0.0 | - - - -
  LG637_2_5f_ch1: 3.7 | 195 541 549 148
  LG637_2_6f_ch1*: 0.0 | 124 145 134 133 187 -
  LG639_1_1f_ch1*: 0.0 | - - - - - -
  LG639_1_2nf_ch2: 0.0 | - - - - - -
  LG639_1_3nf_ch2: 0.6 | 188 165 216 174 179 137
  LG639_1_4f_ch1*: 1.8 | 293 - 154 517
  LG639_1_5nf_ch2: 3.0 | 80 93 83 71 58 85
  LG639_2_8f_ch2: 0.0 | - - - -

##### [112] ['claim:figa2d-rebound-not-predictive-tac1']
per animal, responding/rebound cells and responding/others, from rest, any step: LG589 0/5 0/0, LG590 0/1 0/1, LG591 0/2 0/2, LG592 0/2 0/0, LG593 2/6 1/3, LG594 3/7 1/2, LG595 0/5 0/2
R1, from rest, any step: rebound 5/28 (17.9%), other 2/10 (20.0%); chi2 = 0.02, P = 0.881; Fisher 1.000; cells without the recording 0
[... 140 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig1_1798206879.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
f=$TMPDIR/w/dev.out; sed -n 1312,1335p $f | cut -c1-250; sed -n 1626,1652p $f | cut -c1-420; grep -n "effect-coded F" $f; date -u; cat transcripts/glassburn-2026/author-report.md | head -60; grep -n "assumed\|blocked_by\|proposed" tools/entry.py | head -20
```

```
any step from rest, no limit, with the inferred steps shifted (pA):
  -50: rebound 5/73 (6.8%), other 17/110 (15.5%), P = 0.080
  -25: rebound 5/73 (6.8%), other 17/110 (15.5%), P = 0.080
  +0: rebound 5/73 (6.8%), other 17/110 (15.5%), P = 0.080
  +25: rebound 5/73 (6.8%), other 17/110 (15.5%), P = 0.080
  +50: rebound 4/72 (5.6%), other 18/111 (16.2%), P = 0.030
  only cells with measured steps: rebound 3/49 (6.1%), other 11/90 (12.2%), P = 0.254
paper: rebound 12/91 (13.2%), other 10/92 (10.9%), chi2 = 0.23, P = 0.63

from rest, per cell: rate before the step (Hz), and the first spike after each hyperpolarizing step (ms; - for none), in the order of the steps; * marks a responding cell
  LG282_1_2nf_CH1: 0.0 | 89 91 101 119 157 -
  LG282_1_3f_CH2: 0.0 | - - - - - -
  LG282_2_5nf_CH1: 0.0 | - - - - - -
  LG282_3_7nf_CH1: 0.6 | 92 80 79 - - -
  LG283_1_2nf_CH2: 0.0 | 77 74 105 103 79 226
  LG283_1_3f_CH2: 2.5 | - - - 207 - -
  LG283_2_8nf_CH2: 0.9 | - 131 127 195
  LG284_1_3nf_CH2: 0.0 | - - - - - -
  LG284_1_4f_CH1*: 0.0 | 152 117 142 138 161 127
  LG284_2_5f_CH2: 3.8 | 174 174 166 186 220 -
[... 95 more lines not kept]
```

**Agent**

Every added check has run, and the numbers are in. I'm writing the final conclusions with them now, then the record.

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/w/edit_nb.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
r('''print(cells[cells.R1].groupby("LightResponseType").apply(lambda g: ", ".join(g.index), include_groups=False).to_string())''','''for k, g in cells[cells.R1].groupby("LightResponseType"):
    print(f"  {k}: {', '.join(g.index)}")''')
r('{c: (round(T.on_10[c], 1), round(T.on_2sd[c], 1)) for c, s in panels if s is None}','{c: (round(float(T.on_10[c]), 1), round(float(T.on_2sd[c]), 1)) for c, s in panels if s is None}')
r('f"{delay - 1} sweeps skipped after the application: eliminated','f"sweeps skipped after the application, {delay - 1}: eliminated')
r('shift by about 0.1 ms on average','shift by about 0.2 ms on average, against the 2.4 ms to explain')
r('@@HELD_ISI@@','From -60 mV the same cells have first intervals of about 102 ms on average (8 cells), so by that reading the interval fails.')
r("C[114].source='@@FIGA4N@@'","""C[114].source='''**Result: reproduced**, resting on two assumptions: which recording is the one from -60 mV, and that the steps are those shared by every cell. With a later recording than the first,
17 SuM->dHi and 18 SuM->vHi cells (paper 16 and 20), the group effect has P = 0.892 over the shared steps and 0.855 over the positive ones, and 0.441 and 0.401 without the cell with
the highest rate. No wider range of steps gives P below 0.05 with this rule (lowest 0.201 without that cell; 0.066 when the baseline may be 6 mV from -60 mV).
The result does depend on the rule. Allowing the first recording too, as an earlier version of this notebook did, adds cells that rest near -60 mV: P without the highest cell is then
0.067 and 0.059, and 0.019 over 25 to 100 pA, SuM->vHi cells firing more. Taking only recordings with a measured baseline current, it is 0.050 and 0.048, just below the threshold for the positive steps, but
this leaves out every cell whose current is not in the file. The later recording is adopted because the paper made the recordings at rest \"and then\" from -60 mV; the change was made
in reply to the verifier, with the results of both rules known.'''
rep(63,("The group effect has P above 0.05 over the steps shared by every cell and over the positive ones\\namong them.",
"The group effect has P above 0.05 over the steps shared by every cell (-50 to 75 pA, P = 0.520) and over the positive ones\\namong them (P = 0.539), and over every wider range up to 250 pA. Up to 300 pA, which only 7 and 6 of the 19 and 12 cells reach, P is 0.029, the Tac1- cells\\nfiring more, so the result rests on reading the range as the shared steps, an assumption."),("**Result: reproduced.**","**Result: reproduced**, resting on an assumption about the range of steps."))
rep(102,("The\\nburst-wave share is higher under every combination of calls, though the percentages then leave their tolerance in some.",
"The\\nburst-wave share is higher under every combination of calls, though the percentages then leave their tolerance in some. The two combinations that use\\nthe trace call from -60 mV have only 2 burst-wave cells and P = 0.096 and 0.074."))
rep(81,("under all three\\nreadings of the second amplitude.","under all three\\nreadings of the second amplitude. Two cells have no paired pulses at -60 mV: LG284_1_4f, and LG396_1_2f, whose only paired pulses, at -45 mV, are depressing too (-0.73)."))
rep(78,("which may be why their mean is below the paper's.","which may be why their mean is below the paper's: the paper's mean implies about 102 pA for it. With that value P is 0.317, and\\nno amplitude it could have had gives P below 0.05."))""")
r('''("| Similar evoked rates by projection (`figa4n''','''("| Tac1+ and Tac1- cells have similar evoked rates (`figa2h-tac1-evoked-rate-similar`) | Reproduced |","| Tac1+ and Tac1- cells have similar evoked rates (`figa2h-tac1-evoked-rate-similar`) | Reproduced (assumption) |"),
 ("| Similar evoked rates by projection (`figa4n''')
open(p,'w').write(s)
E
python $TMPDIR/w/edit_nb.py $TMPDIR/w && python - <<'E'
import json
nb=json.load(open('entries/glassburn-2026/reproduce_glassburn_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source']); assert '@@' not in s
    if '—' in s or ' rather ' in s: print('style',i)
import yaml
p='attempts/glassburn-2026-01.yaml'; t=open(p).read(); d=yaml.safe_load(t)
for w in (100,110,114,115,116,117,118,119,120):
    o=yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True); print(w,o==t)
E
```

```
138
100 False
110 True
114 False
115 False
116 False
117 False
118 False
119 False
120 False
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/rec.py <<'E'
import yaml,re
p='attempts/glassburn-2026-01.yaml'; d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}
def note(c,*prs):
    for a,b in prs:
        assert O[c]['notes'].count(a)==1,(c,a); O[c]['notes']=O[c]['notes'].replace(a,b)
def dev(c,a,b):
    k=[i for i,x in enumerate(O[c]['deviations']) if x.startswith(a)]; assert len(k)==1,(c,a,k); O[c]['deviations'][k[0]]=b
HELD=("The dataset does not say which recordings were made from about -60 mV. A later recording than the first is used, the one with a baseline "
 "nearest -60 mV, within 4 mV. Assumed, because the recordings were done at the resting potential \"and then with baseline current injected\" "
 "(Slice electrophysiology recordings, paragraph 4). Before round 1 the first recording was allowed too; that rule, 2 and 6 mV, and recordings with a measured baseline current are shown.")
STEPS=("The ANOVA is run over the steps shared by every cell kept, and over the positive ones among them. Assumed, because the paper gives no range of steps "
 "and a repeated-measures ANOVA needs every step of every cell; ranges up to 300 pA are shown, with the cells that have all their steps.")
def assumed(c):
    o=O[c]; new={}
    for k,v in o.items():
        new[k]=v
        if k=='outcome': new['assumed']=True
    o.clear(); o.update(new)

note('fig2hi-mediolateral-effect',("Automated counts with ten ROIs and effect-coded contrasts give the printed F(2,20) = 92.32. Orthogonal contrasts give 71.06, manual NOS counts 91.05 and 59.75, six cell means 78.23 and 65.04, recounts 63.80 to 96.95; all P < 0.001.",
"Contrasts orthogonal to the mouse's mean give F(2,20) = 71.06 on the automated counts with ten ROIs, and 59.75 to 78.23 over the other counts and designs, all P < 0.001. Effect-coded contrasts give the printed F(2,20) = 92.32, which is not a valid test of the region: it also tests the overall count, and is 139 when every ROI of a mouse is given the same count."))
note('fig2h-dorsal-medial-sparse',("Question for the paper's authors","By either of these two readings the claim would be partially reproduced. Question for the paper's authors"))
dev('fig2h-dorsal-medial-sparse',"The Tukey-Kramer tests are taken","The Tukey-Kramer tests are taken from the repeated-measures model with line, site and line by site only, which the claims file does not list; its reading (a), taken strictly, also has sex and virus, as the ANOVA of Table A1. Assumed, because the paper names post hoc testing with its ANOVA (Terminal quantification, paragraph 2) but not the model, and this one gives all the printed P values of the regional comparisons. The choice was made after seeing that match.")
note('figa2c-tac1-negative-rebound',("Question for the paper's authors, after which step and from which baseline was rebound firing scored,","Counting only spikes within 0.05 to 0.23 s of the step, or only a rate above that before it, gives no reading with both shares within tolerance either. Question for the paper's authors, after which step, from which baseline and within what time was rebound firing scored,"))
REB="Any spike up to the end of the sweep counts, 0.23 s after the step in the files of 2022 and 2023 and 0.73 s in those of 2025. Assumed, because the paper only says that cells fire after release from a hyperpolarizing current step (Results, burst-wave section, paragraph 4) and gives no time limit; limits of 0.05 to 0.23 s are shown."
O['figa2c-tac1-negative-rebound']['deviations'].insert(2,REB)
k=[i for i,x in enumerate(O['figa2c-tac1-negative-rebound']['deviations']) if x.startswith('The injected current is missing')][0]
O['figa2c-tac1-negative-rebound']['deviations'].pop(k)

c='figa2h-tac1-evoked-rate-similar'; assumed(c)
O[c]['notes']="Shared steps -50 to 75 pA, F(1,29) = 0.425, P = 0.520 with 19 Tac1+ and 12 Tac1- cells; 25 to 75 pA P = 0.539. Every wider range up to 250 pA has P above 0.05, but up to 300 pA, which only 7 and 6 cells have, P = 0.029, with Tac1- cells firing more. P = 0.954 with animals as units (7 and 5). The paper has 15 and 14 cells. Question for the paper's authors, which steps entered the ANOVA?"
dev(c,"The dataset does not say which",HELD); O[c]['deviations'].insert(1,STEPS)
c='figa4n-projection-evoked-rate-similar'; assumed(c)
O[c]['notes']="17 SuM->dHi and 18 SuM->vHi cells (paper 16 and 20). Shared steps -100 to 50 pA, F(1,33) = 0.019, P = 0.892, and P = 0.441 without the highest SuM->dHi cell (LG626_1_3f); 25 to 50 pA P = 0.855 and 0.401. No wider range has P below 0.05 (lowest 0.201 without that cell; 0.066 within 6 mV). If the first recording may count as the one from -60 mV (26 and 23 cells), P = 0.239 and, without the highest cell, 0.067, and 0.019 over 25 to 100 pA. Over recordings with a measured baseline current (16 and 18 cells) P without that cell is 0.050 and, over the positive steps, 0.048, so not reproduced by that rule. Question for the paper's authors, which cells, recordings and steps entered the ANOVA?"
dev(c,"The dataset does not say which",HELD+" The change was made in reply to the verifier, with the results of both rules known."); O[c]['deviations'].insert(1,STEPS)

note('fig4h-amplitude-similar',("which may explain the lower mean than the paper's 25.6 pA.","which may explain the lower mean than the paper's 25.6 pA. The paper's mean implies about 102 pA for it, with which P = 0.317; no amplitude for it gives P below 0.05."))
note('fig4ef-paired-pulse-depressing',("Two cells have no paired pulses at -60 mV; the paper names one.","Two cells have no paired pulses at -60 mV; the paper names one, LG284_1_4f here. The other, LG396_1_2f, has them at -45 mV only, where they are depressing (-0.73)."))
c='fig4i-responses-anterior-and-posterior'
O[c]['blocked_by']='metadata_insufficient'
O[c]['notes']="The recordings are in the dataset, but no section level or position is recorded for any patched cell, in the index or the NWB files (electrode location is SUM for all). The middle digit of the cell codes seems to number the sections of a mouse (12 for the Tac1 mice and 4 for the PV mice, as in the paper; 75 of 77 for Figure 4), and responding cells occur under digits 1 (13 cells) and 2 (9), but nothing says what the digit means or which section is anterior."
c='figa5c-inward-outward-latency-similar'
note(c,("so size alone does not clearly explain it.","and large inward responses scaled to the outward ones, with their noise, shift by 0.2 ms on average, so size alone does not explain it. LG361_2_11f, labelled inward and outward, has an inward part from 4.6 ms; with that as its onset P = 0.037, without the cell 0.031, and 18 of the 24 combinations have P < 0.05. With 9 outward responses the evidence is not strong."))
dev(c,"The two cells labelled","The two cells labelled inward and outward are classed by their larger deflection at -60 mV, which gives the paper's 23 and 9. Other treatments of the two are shown, as the paper does not say how it classed them.")
c='figa5e-gabazine-blocks-all'
note(c,("Counting from the first sweep after the application 13 of 14 (93%),","Only 10 cells are informative, as the other four had fewer than five consistent sweeps in the ten before gabazine as well; all 10 are eliminated. With none or one of the sweeps after the application left out 13 of 14 (93%),"),
 ("has only ten sweeps after it. Four cells had fewer than five consistent sweeps in the ten before gabazine as well.","has only ten sweeps after it, six of them in the window used, of which three still cross the threshold. It and LG360_2_5nf keep 15 and 16% of their current, above the noise. The authors' notes, the criterion's first reading, give the outcome for two cells only, elimination in LG318_1_4nf and recovery after wash-out in LG314_2_6f."))
dev(c,"The first four sweeps","The first four sweeps (40 s) after the application are left out as wash-in. Assumed, because the paper gives no time for it (Slice electrophysiology recordings) and a bath-applied drug does not act at once. The choice was made after seeing that one cell fails without it; leaving out two or more gives the same result.")
dev(c,"Some cells were held","Some cells were held at other potentials than -60 mV during gabazine; the sweeps before it at the same potential are the comparison. LG396_1_2f counts as inward by its sign at -60 mV, but its current is outward at the -45 mV of this test.")
c='fig5-burst-wave-subset'
note(c,("91.8 ms from -60 mV (9 cells), so partially reproduced by that reading.","101.8 ms from -60 mV (8 cells), so partially reproduced by that reading. The interval is close to its limit of 11.28 ms: without the two burst-wave cells whose current steps are inferred it is 11.79 ms, outside the tolerance."),
 ("and 9.34 ms.","and 9.34 ms, a mean held down by the call's own limit of 20 ms."))
O['fig5-burst-wave-no-marker']['notes']="Tested in part. The 17 NOS+ cells are not in the dataset, so the claim as a whole is blocked. The other three groups agree with the paper: the authors' calls give its counts, 1/22 Tac1+ (4.5%), 1/16 Tac1- (6.2%) and 0/13 PV+, and Fisher's exact test of Tac1+ against Tac1- gives P = 1."
c='fig5e-burst-wave-preferred'
note(c,("(uncorrected P = 0.0003 to 0.018), with","(uncorrected P = 0.0003 to 0.020 in the four with bursts from rest; 0.096 and 0.074 in the two with bursts from -60 mV, which have 2 burst-wave cells), with"))
c='fig5f-rebound-not-predictive'; assumed(c)
O[c]['notes']="Any step from rest, 5/73 (6.8%) of rebound cells and 17/110 (15.5%) of the others respond, chi2 = 3.07, P = 0.080. The other three readings give P = 0.191 to 0.906. With responses called from the traces the lowest P is 0.054. If only spikes within 0.1 or 0.15 s of the step count, P = 0.010 and 0.041 from rest, with rebound cells responding less often, so not reproduced by those rules; within 0.05, 0.2 or 0.23 s P is 0.089 or more. The paper has 12/91 and 10/92; no reading gives these. Question for the paper's authors, within what time after the step was rebound firing scored?"
O[c]['deviations'].insert(1,REB+" Without a limit 73 of 183 cells are rebound cells, against 91 in the paper; a limit lowers the number further.")
note('figa2d-rebound-not-predictive-tac1',("The other readings give P = 0.620 or more.","The other readings give P = 0.620 or more, and limits on the time after the step 0.222 or more."))

F=d['findings']
def f(start,new):
    k=[x for x in F if x['statement'].startswith(start)]; assert len(k)==1,start; k[0]['statement']=new
f("After which hyperpolarizing","After which hyperpolarizing step, from which baseline and within what time after the step was rebound firing scored, and how were cells treated that fire at rest? No reading gives the paper's 8/22 and 11/16 cells (Figure A2C), 19 and 19 (Figure A2D) or 91 and 92 (Figure 5F). With a limit of 0.1 or 0.15 s the comparison of Figure 5F has P = 0.010 and 0.041.")
f("How was the onset latency","How was the onset latency read on the averaged traces (Figure A5C), and how were the two cells with both an inward and an outward current classed? Under 22 of 24 definitions outward currents start later than inward ones at P < 0.05, by about 2 ms, where the paper finds no difference.")
f("Which steps and which cells","Which steps, cells and recordings entered the ANOVAs of evoked firing rate (Figures A2H and A4N)? The result of Figure A4N without the outlier depends on which recordings are taken to be the ones from -60 mV, and that of Figure A2H on the range of steps.")
f("From which model","From which model were the Tukey-Kramer tests of Table A2 taken? The regional P values and those of the four schemes follow from a model with line and site only, the anterior against posterior ones from the model that also has sex and virus. With sex and virus the medial against contralateral test for dorsal SST+ cells has P = 0.065.")
f("The printed F of 92.32","The printed F of 92.32 for the mediolateral factor comes from effect-coded contrasts over 4, 2 and 4 ROIs, which are not orthogonal to the mouse's mean, so it also tests the overall count and is not a valid test of the region. Orthogonal contrasts give F = 71.06. The conclusion does not change.")
F.append(dict(kind='metadata_insufficient',statement="The cell codes (LG314_2_6f) hold a middle digit that nothing explains. It seems to number the sections of a mouse: counted so, the Tac1 and PV mice have the paper's 12 and 4 sections and the Figure 4 mice 75 of 77, and in 38 of 39 mice the digits follow the order of recording. The level of each section is not given.",
 about='data',severity='minor',notebook='reproduce_glassburn_2026.ipynb',output='finding-section-number'))

# ---- round 1
rep=open('transcripts/glassburn-2026/verifier-1-report.md').read()
rows=re.findall(r'^\| ([a-z0-9-]+) \| ([^|]+) \| (.+) \|$',rep,re.M); rows=[r for r in rows if r[0] in O]; assert len(rows)==46
key={'reproduced':'reproduced','partially_reproduced':'partially_reproduced','not_reproduced':'not_reproduced','blocked':'blocked'}
B={
'fig2hi-mediolateral-effect':"The effect-coded version that matches the paper's F = 92.32 also tests the grand mean. The notebook says the coding differs but not that this F is invalid as a test of region. The orthogonal version (71.06) is valid and still decisive.",
'fig2h-dorsal-medial-sparse':"The P values that match the paper come from a model without sex and virus. With them, SST contralateral against medial is P = 0.0648. A strict reading would be partially_reproduced. The model without sex and virus is an extra reading and is not stated as an assumption. The exact match suggests it is what the authors ran.",
'figa2c-tac1-negative-rebound':"Any spike from step end to sweep end counts as rebound. From rest, 72.7% of Tac1+ cells count as rebound against the paper's 36.4%, so spontaneous spikes are probably included. No latency limit was tried or stated as an open choice.",
'fig4h-amplitude-similar':"LG318_1_4nf has no current trace. The paper's mean implies it was about 100 pA, which explains 16.1 against 25.6 pA. Adding it at that value gives P of about 0.32.",
'fig4ef-paired-pulse-depressing':"LG396_1_2f has no ratio because its first -60 mV sweeps come from a file without paired pulses. The paper says only one cell, a SuM→dHi one, lacked paired pulses.",
'fig4i-responses-anterior-and-posterior':"Cell codes carry a middle digit that may be a slice number, and responding cells occur under both digits. The notebook does not mention it. Nothing in the archive says what the digit means or which slice is anterior, so the claim stays blocked. The word search in cell 85 also leaves out the injection column.",
'figa5c-inward-outward-latency-similar':"The 10%-of-peak rule is an assumption. In simulation it moved the mean by at most about 0.3 ms, which does not explain a 2.3 ms gap. LG361_2_11f is labelled \"inward and outward\" but is scored only for its outward part. If an earlier inward part set its onset at about 4 ms, P would be about 0.055. Dropping the cell gives P = 0.031. \"Not reproduced\" is right by the criterion but not strong.",
'figa5e-gabazine-blocks-all':"Four of the 14 cells already failed the test before gabazine, so only 10 tests are informative. LG362_1_7nf has only 6 sweeps after the drug, and 3 still cross. LG360_2_5nf and LG362_1_7nf keep about 15% of the current. With no skipping the result is 13 of 14, which would be partially_reproduced; skipping two already gives 14 of 14. The claims file's first reading, the authors' call where recorded, was not run. LG396_1_2f counts as inward but was tested at -45 mV, where the plot shows it outward.",
'fig5-burst-wave-subset':"In 74 recordings the step is inferred from voltage; the effect on the -100 pA rebound and first-burst readings was not examined. B2's mean first interval (9.34 ms) is limited by its own 20 ms cut-off, which the notebook does not say.",
'fig5-burst-wave-no-marker':"The whole claim is listed as blocked, but the notebook shows Tac1+ 1/22, Tac1- 1/16, PV+ 0/13 and Fisher P = 1.0, all as in the paper. Only NOS+ (1/17) is missing. The record should say that this part was tested and agrees.",
'fig5f-rebound-not-predictive':"The rebound window is about 0.23 s in 2022–23 files and 0.73 s in 2025 files, so fig5f mixes two windows. No latency limit was tried or stated as an open choice.",
'figa4n-projection-evoked-rate-similar':"The result holds only if \"positive steps only\" means steps shared by every cell (here 25 and 50 pA). The claims file does not say this, and the paper gives no range. The 4 mV tolerance and the rule dropping cells without 25 and 50 pA steps are the author's. The notebook uses 26 and 23 cells against the paper's 16 and 20. For 57 of 167 cells the \"-60 mV\" recording is also the \"rest\" recording.",
}
R={
'fig2d-ventral-sst-densest':"No change of outcome. The paper's P values are now printed beside both models. That the four-scheme values of Table A2 match reading (b) is seen from the data and is not a misreading of the paper by the claims file, so no question was added for a reader.",
'fig2hi-mediolateral-effect':"The notebook now says that the effect-coded F is not a valid test of the region and shows why: it is 139 when every ROI of a mouse is given the same count. The conclusion and the record rest on the orthogonal version.",
'fig2h-dorsal-medial-sparse':"Outcome kept. The record stated the model as an assumption, but in the notebook this was only in the conclusion, which the handover removes. It now stands in a section of its own before the tests, with the outcome under the other two models (partially reproduced) and the fact that the choice was made after seeing the match.",
'figa2c-tac1-negative-rebound':"Outcome kept. Limits of 0.05 to 0.23 s and a rule that the rate must exceed that before the step were added, with the latency of the first spike after each step and each cell's rate before it. None gives both shares within tolerance. The missing limit is now a stated assumption and part of the question to the authors.",
'figa2h-tac1-evoked-rate-similar':"The table of rates by cell and step and all ranges up to 300 pA were added. Up to 300 pA (7 and 6 cells) P is 0.029, so the outcome is now marked as resting on the assumption that the range is the shared steps.",
'fig3e-pv-fast-spiking':"No change of outcome. The baseline voltage and current of every recording are now printed; the recordings from -60 mV of the PV+ cells were already later ones than the first.",
'fig4h-amplitude-similar':"Added. At the 102 pA implied by the paper's mean P is 0.317, and no amplitude for the missing cell gives P below 0.05.",
'fig4ef-paired-pulse-depressing':"The notebook now says why. The cell's only paired pulses are at -45 mV, where the ratio is -0.73, and its files at -60 mV have one pulse. It stays out of the count, as amplitudes are defined at -60 mV.",
'fig4i-responses-anterior-and-posterior':"Still blocked, now as metadata_insufficient, since the recordings are there and only the level of the sections is missing. The digit was examined: counted as sections it gives the paper's 12 and 4 for the Tac1 and PV mice and 75 of 77 for Figure 4. Added as a finding. The word search now covers the injection column, with no hit.",
'figa5c-inward-outward-latency-similar':"Outcome kept. A figure shows every averaged trace with its onset. The inward part of LG361_2_11f starts at 4.6 ms; with that P is 0.037, and 18 of 24 definitions give P < 0.05, also without the cell. Large inward responses scaled to the outward ones with their noise shift by 0.2 ms on average. The conclusion says that the evidence is not strong.",
'figa5e-gabazine-blocks-all':"Outcome kept. The result is given for the 10 informative cells (10 of 10) and for zero to five sweeps skipped. The authors' notes were searched: they give the outcome for two cells only, elimination in LG318_1_4nf and recovery after wash-out in LG314_2_6f. The sweeps left in LG362_1_7nf, the current left in two cells and the sign of LG396_1_2f at -45 mV are stated.",
'fig5-burst-wave-subset':"Outcome kept. Without the two burst-wave cells whose steps are inferred the first interval is 11.79 ms, outside the tolerance, and it is 12.16 ms if the inferred steps are 25 pA too high; both are now stated. The rebound counts after -100 pA change by at most 4 cells when the inferred steps are shifted by up to 50 pA. The effect of the 20 ms cut-off is stated.",
'fig5-burst-wave-no-marker':"The record, the notebook and the README now say that three of the four groups were tested and agree with the paper. The claim stays blocked, as its criterion needs all four.",
'fig5e-burst-wave-preferred':"No change of outcome. The recording from -60 mV is now a later one than the first, which leaves 2 burst-wave cells by the trace call from -60 mV; the two readings that use it now have P = 0.096 and 0.074.",
'fig5f-rebound-not-predictive':"Limits were added. With one of 0.23 s, the same window in all files, P is 0.089, but with 0.1 and 0.15 s from rest it is 0.010 and 0.041. The outcome is kept, since the paper states no limit and a limit moves the number of rebound cells further from its 91, and is now marked as resting on this assumption.",
'figa2d-rebound-not-predictive-tac1':"No change of outcome. The same limits were added; the lowest Fisher P is 0.222.",
'figa4n-projection-evoked-rate-similar':"Outcome kept, now marked as resting on assumptions. The recording from -60 mV must now be a later one than the first, as the paper describes, which removes the overlap and leaves 17 and 18 cells. P is then 0.201 or more over every range without the highest cell. The earlier rule and one on measured baseline current are shown, with their P values below 0.05. The reading of the range is stated as an assumption, and the table of rates by cell and step was added.",
}
res=[]
prev=None
for c,o,r in rows:
    k=o.split(',')[0].split(' ')[0].strip(); assert O[c]['outcome']==key[k],(c,o)
    if r.startswith('Same as above'): r=prev
    prev=r
    r=re.sub(r' See B\d+\.','',r); r=re.sub(r', see B\d+\.','.',r); r=re.sub(r', and (.+), see B\d',r', and \1',r); assert 'see B' not in r.lower(),r
    q=re.search(r'\(([^)]*)\)',o); extra=[x for x in (o.split(',',1)[1].strip() if ',' in o else '', q[1] if q and k!='blocked' else '') if x]
    if extra: r=f"{key[k].replace('_',' ').capitalize()} ({', '.join(extra)}). "+r
    if c in B: r+=' '+B[c]
    res.append(dict(claim=c,agrees=True,outcome=key[k],reason=r.replace('`',''),response=R.get(c,'No change.')))
d['verifications']=[dict(date='2026-12-25',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="Round 1. The executed notebook with the conclusions and summary removed, the helper module, the claims file, the paper and the archive's file list and metadata (transcripts/glassburn-2026/verifier-1-report.md).",results=res)]
# keep findings before verifications
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,width=110,allow_unicode=True))
for c,o,r in rows: print(c,'|',next(x['reason'] for x in res if x['claim']==c)[:130])
# README
p='entries/glassburn-2026/README.md'; s=open(p).read()
for a,b in (("| Responses in anterior and posterior SuM | Blocked: data missing |","| Responses in anterior and posterior SuM | Blocked: metadata insufficient |"),
 ("| No marker predicts burst-wave firing | Blocked: data missing |","| No marker predicts burst-wave firing | Blocked: data missing (NOS+ cells; the other three groups agree) |"),
 ("| Rebound firing does not predict input | Reproduced |","| Rebound firing does not predict input | Reproduced (assumption) |"),
 ("| Tac1+ and Tac1- cells have similar evoked rates | Reproduced |","| Tac1+ and Tac1- cells have similar evoked rates | Reproduced (assumption) |"),
 ("| Similar evoked rates by projection | Reproduced |","| Similar evoked rates by projection | Reproduced (assumption) |")):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
E
cp attempts/glassburn-2026-01.yaml $TMPDIR/w/rec0.yaml; python $TMPDIR/w/rec.py; grep -n "—\| rather " attempts/glassburn-2026-01.yaml entries/glassburn-2026/*.md entries/glassburn-2026/*.py | head; python tools/entry.py check entries/glassburn-2026
```

```
fig1b-fg-cells-all-subregions | The archive has no Fluorogold images or counts.
fig1a-fg-cells-stratum-oriens | The archive has no Fluorogold images or counts.
fig1c-fg-cells-increase-posterior | The archive has no Fluorogold images or counts.
fig1d-sst-positive-fraction | No immunohistochemistry was deposited.
fig1d-m2r-pv-vip-rare | No immunohistochemistry was deposited.
fig1f-inhibitory-fibres-lateral | No mDlx-GFP images were deposited.
fig2d-sst-more-than-nos | F(1,10) = 76.58, P = 5e-6, the paper's exact value. SST is higher under every count and design (cells 7, 9).
fig2d-ventral-sst-densest | All four means are in tolerance. Site F = 23.13, interaction F = 30.89, and SST vHi exceeds each other scheme at P ≤ 0.00012 in bo
fig2-no-sex-effect | F = 0.24, P = 0.637. The lowest P under any reading is 0.126 (cell 13).
fig2g-anterior-posterior-similar | Main effect P = 0.607. Post hoc P is 0.680 (SST) and 0.571 (NOS), equal to the paper (cell 15).
fig2hi-mediolateral-effect | F(2,20) runs from 59.75 to 96.95, with P < 1e-8 throughout (cell 17). The effect-coded version that matches the paper's F = 92.32 
fig2h-dorsal-medial-sparse | Reproduced (resting on the post hoc model). The six means are in tolerance. The line-and-site model gives the paper's four P value
fig2h-dorsal-ipsi-contra-similar | P is at least 0.42 in all models (cell 22).
fig2i-ventral-sst-ipsilateral | The three means are in tolerance and both tests give P < 0.001 (cell 24).
tablea2-ventral-nos-no-region-preference | P is 0.151, 0.199 and 0.968. The lowest under any model is 0.090 (cell 26).
figa1e-sst-nos-overlap | No histology was deposited.
figa2c-tac1-negative-rebound | Partially reproduced (weak). Tac1- is higher in three of the four main readings, but no test reaches P < 0.05 (best 0.059) and no 
figa2e-tac1-rmp-similar | P = 1.000 with cells firing at rest excluded, 0.220 for all cells (cell 44).
figa2h-tac1-evoked-rate-similar | P is at least 0.367 over shared steps at every baseline toler
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os
W=os.environ['TMPDIR']+'/w/'
def r(f,*prs):
    s=open(W+f).read()
    for a,b in prs:
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    open(W+f,'w').write(s)
r('rec.py',("If only spikes within 0.1 or 0.15 s of the step count, P = 0.010 and 0.041 from rest,","If only spikes within 0.1 or 0.15 s of the step count, P = 0.010 and 0.041 (any step from rest),"),
 ("within 0.05, 0.2 or 0.23 s P is 0.089 or more.","within 0.05, 0.2 or 0.23 s P is 0.089 or more. The result would also change (P = 0.030) if the 74 recordings with inferred steps were all 50 pA higher, but not for shifts of 25 pA or for lower steps; with measured steps only P = 0.254."),
 ("'fig4i-responses-anterior-and-posterior':\"Cell codes carry","'fig4i-responses-anterior-and-posterior':\"Blocked as metadata_insufficient or data_missing. Cell codes carry"))
r('edit_nb.py',("Counting only spikes within 0.1 s or 0.15 s from rest, rebound cells","Counting only spikes within 0.1 s or 0.15 s of any step from rest, rebound cells"),
 ("The dataset does not record which cells the authors counted.'''","With the 74 inferred step series shifted by 25 pA either way nothing changes; 50 pA higher, one cell changes sides and\\nP is 0.030. The dataset does not record which cells the authors counted.'''"))
E
python $TMPDIR/w/edit_nb.py $TMPDIR/w; cp $TMPDIR/w/rec0.yaml attempts/glassburn-2026-01.yaml; git checkout -q entries/glassburn-2026/README.md; python $TMPDIR/w/rec.py >/dev/null; date -u; time python tools/entry.py all entries/glassburn-2026 2>&1 | tail -15; date -u
```

```
138
Fri Dec 25 13:57:14 UTC 2026
Installed kernelspec registry-glassburn-2026 in executed/glassburn-2026/.venv/share/jupyter/kernels/registry-glassburn-2026
0 error(s)
pass  reproduce_glassburn_2026.ipynb  (350 s)

real	6m6.417s
user	3m57.829s
sys	0m41.428s
Fri Dec 25 14:03:20 UTC 2026
```

**Agent**

The clean run passed in 350 s. Now I'm checking the conclusions and the record's notes against the executed numbers, and comparing the unchanged sections with the earlier run.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/chk.py <<'E'
import json,re,yaml,os,difflib
W=os.environ['TMPDIR']+'/w/'
new=json.load(open('executed/glassburn-2026/reproduce_glassburn_2026.ipynb'))['cells']
old={}
txt=lambda c:''.join(''.join(o.get('text') or (o.get('data',{}).get('text/plain') or '')) for o in c.get('outputs',[]))
print('errors',[i for i,c in enumerate(new) if any(o.get('output_type')=='error' for o in c.get('outputs',[]))],'stderr',[ (i,''.join(o['text'])[:200]) for i,c in enumerate(new) for o in c.get('outputs',[]) if o.get('name')=='stderr'])
alltext='\n'.join(txt(c) for c in new); allnums=[float(x) for x in re.findall(r'\d+\.?\d*(?:e-?\d+)?',alltext.replace(',',' '))]
S=set(allnums)
import bisect; A=sorted(S)
def found(x):
    v=float(x); d=len(x.split('.')[1]) if '.' in x else 0; h=.5*10**-d+1e-9
    k=bisect.bisect_left(A,v-h)
    return k<len(A) and A[k]<=v+h
def missing(s): return [x for x in re.findall(r'(?<![\w.])\d+\.\d+',s) if not found(x) and not found(str(float(x)/100))]
buf=''
for i,c in enumerate(new):
    if c['cell_type']=='code': buf+=txt(c); continue
    s=''.join(c['source'])
    if '**Result' in s: print(i,'missing decimals:',missing(s)) if missing(s) else None
d=yaml.safe_load(open('attempts/glassburn-2026-01.yaml'))
for o in d['outcomes']:
    m=missing(o.get('notes','')); 
    if m: print(o['claim'],m)
for v in d['verifications'][0]['results']:
    m=missing(v['response'])
    if m: print('resp',v['claim'],m)
E
python $TMPDIR/w/chk.py; python $TMPDIR/w/dump.py executed/glassburn-2026/reproduce_glassburn_2026.ipynb $TMPDIR/w/nb2.txt; python - <<'E'
import re,os
W=os.environ['TMPDIR']+'/w/'
a=open(W+'dev.out').read().split('\n'); b=set(l.strip() for l in open(W+'nb2.txt').read().replace('>>> ','').split('\n'))
m=[l for l in a if l.strip() and not l.startswith('#####') and l.strip() not in b]; print(len(m)); print('\n'.join(x[:200] for x in m[:25]))
E
grep -n "\*\*Result" $TMPDIR/w/nb2.txt | cut -c1-110; git status --short
```

```
errors [] stderr []
101 missing decimals: ['11.28']
fig5-burst-wave-subset ['11.28']
258580
16
LightResponseType
inward                                                                                                                         LG314_1_5nf_ch2, LG314_2_6f_ch2, LG318_1_4nf_ch2, LG362_1_7nf_ch1,...
inward - but doesn't show for first pulse in first 10 traces                                                                                                                          LG637_2_6f_ch1
inward - response was really small at -60mV and only reliable in later files, but more visible at hyperpolarized potentials                                                           LG543_1_3f_ch2
inward and outward                                                                                                                                                   LG319_2_5f_ch2, LG361_2_11f_ch1
inward at -60mV, sometimes outward at -50                                                                                                                                           LG385_2_10nf_ch2
outward                                                                                                                        LG284_1_4f_CH1, LG315_1_3f_ch2, LG315_2_8nf_ch2, LG320_1_5nf_ch2, ...
outward at rest and depolarized, inward when hyperpolarized                                                                                                                          LG360_2_5nf_ch1
took a long time to become reliable ; inward                                                                                                                                         LG387_1_3nf_ch1
onset at 10% of the peak and at 2 SD (ms): {'LG314_1_5nf_ch2': (np.float64(4.3), np.float64(4.4)), 'LG314_2_6f_ch2': (np.float64(4.6), np.float64(4.5)), 'LG319_2_5f_ch2': (np.float64(2.7), np.float64(
0 sweeps skipped after the application: eliminated 13 of 14, not ['LG362_1_7nf_ch1']; of the cells with five c
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la scripts | head -4; git log --oneline -1 -- scripts; python tools/entry.py check entries/glassburn-2026; python - <<'E'
import yaml,collections
d=yaml.safe_load(open('attempts/glassburn-2026-01.yaml'))
print(collections.Counter(o['outcome'] for o in d['outcomes']),sum(bool(o.get('assumed')) for o in d['outcomes']),len(d['findings']),len(d['verifications'][0]['results']),[f.get('severity') for f in d['findings']])
E
git diff --stat; sed -n 3200,3209p $TMPDIR/w/nb2.txt; sed -n 2945,2952p $TMPDIR/w/nb2.txt; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 25 13:36 scripts
0 error(s)
Counter({'reproduced': 31, 'blocked': 12, 'partially_reproduced': 2, 'not_reproduced': 1}) 15 25 46 ['major', 'major', 'major', 'major', 'major', 'major', 'minor', 'minor', 'minor', 'minor', 'minor', 'minor', None, None, None, None, None, None, None, None, None, None, None, None, 'minor']
 attempts/glassburn-2026-01.yaml                    | 499 ++++++++++++++++++---
 entries/glassburn-2026/README.md                   |  10 +-
 .../glassburn-2026/reproduce_glassburn_2026.ipynb  | 499 +++++++++++++++++----
 entries/glassburn-2026/sum_cells.py                |  70 ++-
 4 files changed, 913 insertions(+), 165 deletions(-)
**Result: reproduced**, resting on two assumptions: which recording is the one from -60 mV, and that the steps are those shared by every cell. With a later recording than the first,
17 SuM->dHi and 18 SuM->vHi cells (paper 16 and 20), the group effect has P = 0.892 over the shared steps and 0.855 over the positive ones, and 0.441 and 0.401 without the cell with
the highest rate. No wider range of steps gives P below 0.05 with this rule (lowest 0.201 without that cell; 0.066 when the baseline may be 6 mV from -60 mV).
The result does depend on the rule. Allowing the first recording too, as an earlier version of this notebook did, adds cells that rest near -60 mV: P without the highest cell is then
0.067 and 0.059, and 0.019 over 25 to 100 pA, SuM->vHi cells firing more. Taking only recordings with a measured baseline current, it is 0.050 and 0.048, just below the threshold for the positive steps, but
this leaves out every cell whose current is not in the file. The later recording is adopted because the paper made the recordings at rest "and then" from -60 mV; the change was made
in reply to the verifier, with the results of both rules known.

##### [120] markdown 
## Blocked claims
**Result: reproduced**, resting on an assumption about what counts as rebound. With any spike after the step
[... 8 more lines not kept]
```

**Agent**

The round 1 revision of `glassburn-2026-01` is finished, and no outcome changed. The verifier's 46 outcomes match mine: 31 reproduced, 2 partially reproduced, 1 not reproduced and 12 blocked. The clean run passed in about 6 minutes, and `entry.py check` gives 0 errors. Nothing was committed or pushed.

## Changes to how outcomes are recorded
- **`fig5f-rebound-not-predictive`** now rests on an assumption. The paper gives no time limit for a rebound spike. Limits of 0.1 or 0.15 s after any step from rest would give P = 0.010 and 0.041, so the claim would not be reproduced.
- **`figa4n-projection-evoked-rate-similar`** now rests on assumptions about which steps and which recording are used.
    - The recording from -60 mV must now be a later one than the first, as the paper describes. This gives 17 and 18 cells, with P = 0.892, or 0.441 without the outlier.
    - I made this change knowing both results, and the notebook says so. Two other rules still give P below 0.05 in some ranges without the outlier.
- **`figa2h-tac1-evoked-rate-similar`** now rests on the range of steps. Up to 300 pA, which only 13 cells reach, P = 0.029.
- **`fig4i-responses-anterior-and-posterior`** is now blocked as `metadata_insufficient` instead of `data_missing`.
- **`fig5-burst-wave-no-marker`** stays blocked, but the record now says that three of its four groups were tested and agree with the paper.

## Added or corrected
- **Mediolateral test:** the paper's F of 92.32 is not a valid test of region. The conclusion now rests on the valid version, F = 71.06.
- **Post hoc model (`fig2h`):** the assumption is now stated before the tests, so it survives the handover.
- **Onset latency (`figa5c`):** every averaged trace is now plotted with its onset. Using the early inward part of cell LG361_2_11f still gives P = 0.037, so "not reproduced" stands, though the evidence is not strong.
- **Gabazine:** all 10 informative cells lose their response. The authors' notes record the result for only two cells.
- **Burst-wave interval:** it leaves the tolerance (11.79 ms) without the two cells whose current steps are inferred.
- **Missing or excluded cells:** no amplitude for the cell without a trace would change `fig4h`. The notebook now explains why LG396_1_2f has no paired-pulse ratio at -60 mV.
- **Tables the verifier asked for:** the authors' sweep notes, rebound latencies, baseline voltage and current per recording, and firing rate by cell and step.
- **New minor finding:** the middle digit of the cell codes seems to number the sections. It gives the paper's 12 and 4 sections for the Tac1 and PV mice, but nothing in the files explains it.

## Not done
- **No question for a reader:** the verifier found no misreading that changes an outcome. Its remark on the post hoc reading comes from the data, not from a misread passage.
- **`fig4i` is still untestable:** nothing in the dataset says which section is anterior.

## End of run

44 turns, 22 minutes, $4.84 at API prices, result: success.
