# jankowski-2014 · author-revise-2 · run 52048742404

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/jankowski-2014/verifier-2-report.md; ls -la . entries/jankowski-2014 transcripts/jankowski-2014 paper questions; wc docs/protocol.md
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

```
<persisted-output>
Output too large (34.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/18c8de29-03e5-45a7-9d83-cc2de4f36a47/tool-results/b3c93m894.txt

Preview (first 2KB):
Sun Dec 27 03:22:50 UTC 2026
# Round 2 report: jankowski-2014-01

## 1. Outcomes

The claims file has 22 claims and the attempt record has 22 outcomes: 11 reproduced, 4 partially reproduced, 4 not reproduced and 3 blocked. **I agree with all 22.** The two I disputed in round 1 (`fig1-light-dark`, `cw-ccw-mean-direction`) are now not reproduced, as I had them.

| Claim | Agree | Assumption stated and reasonable? |
|---|---|---|
| fig1a-hd-cells | yes | Yes. The bound of 2 is read from the figure; the lowest labelled cell is at 2.01 (cell 20). |
| fig1a-peak-rates | yes | Yes. Both the 5-bin average and the choice for cell 12 are named; without that choice it is 16 of 17 (cell 24). |
| hd-cell-prevalence | yes | Yes. The dependence on bound and smoothing is given (cell 27). |
| theta-skipping-prevalence | yes | Yes. It rests on labels only, and the note says so. |
| other-cell-classes | yes, weak on the sixth count | Yes. 3 of 8 readings pass (cell 30). |
| units-recorded | yes, blocked | n/a |
| fig1c-recording-sites | yes, blocked | n/a |
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +1800 transcripts/jankowski-2014/verifier-2-report.md | head -c 28000
```

```
sparse firing. |
| fig3-theta-skipping-cells | yes | n/a |
| theta-skipping-index | yes | n/a |
| theta-skipping-frequencies | yes | n/a |
| fig3a-skipping-cells-no-hd | yes | Yes. |
| skipping-cells-only-in-nre | yes, blocked | n/a |

**Note on the two angle claims.** The record says the treatment of angles "is taken as open, as the claims file has it". That is true. However, the claims file calls reading (a), degrees as they stand, "the test as written" for `cw-ccw-mean-direction`, and "as a t-test for means is written" for `fig1-light-dark`. The record should say this, because a strict reading of "judged on the paper's test" would give reproduced for both. I still prefer the short way round. A difference of −345° for a 15° turn is an artefact, and removing the wrapping cells makes the as-written test significant too (cells 34 and 63).

**Claims file.** I found no place where it misreads the paper's text. Values it took from the figure images could not be checked here.

## 2. Sentences against the printed outputs

Almost all numbers match. These do not, or are not fully supported.

**Bears on how a conclusion is read**
- **README and Summary (cell 92), `fig1-light-dark`:** "directions turn by 18 degrees in the dark and back (corrected p 0.001 to 0.004)".
  - The 18° is mean head direction. The p values belong to the *peak* direction from dark to light 2, a turn of 13.5° (cell 33).
  - For mean head direction the uncorrected p is 0.026 (light 1 to dark) and 0.007 (dark to light 2).
  - Corrected, those are about 0.13 and 0.035 with 5 tests, and about 0.39 and 0.10 with 15.
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29800 transcripts/jankowski-2014/verifier-2-report.md; ls -la entries/jankowski-2014 transcripts/jankowski-2014 paper questions executed/* attempts | grep -v 'sites'; wc entries/jankowski-2014/* attempts/jank*; cat questions/jankowski-2014.yaml
```

```
Exit code 1
attempts:
total 43252
drwxr-xr-x  2 runner runner  36864 Dec 27 03:10 .
drwxr-xr-x 21 runner runner   4096 Dec 27 03:22 ..
-rw-r--r--  1 runner runner  46589 Dec 27 03:10 adams-2017-01.yaml
-rw-r--r--  1 runner runner  54157 Dec 27 03:10 aimon-2019-01.yaml
-rw-r--r--  1 runner runner 178059 Dec 27 03:10 alasfour-2024-01.yaml
-rw-r--r--  1 runner runner  66568 Dec 27 03:10 allen-2026-01.yaml
-rw-r--r--  1 runner runner  59056 Dec 27 03:10 alonso-2020-01.yaml
-rw-r--r--  1 runner runner  43070 Dec 27 03:10 alvarez-estevez-2022-01.yaml
-rw-r--r--  1 runner runner  36003 Dec 27 03:10 amjad-2025-01.yaml
-rw-r--r--  1 runner runner  43703 Dec 27 03:10 amjad-2025-02.yaml
-rw-r--r--  1 runner runner  55634 Dec 27 03:10 anderson-2025-01.yaml
-rw-r--r--  1 runner runner  46144 Dec 27 03:10 andreassen-2022-01.yaml
-rw-r--r--  1 runner runner  47458 Dec 27 03:10 andrews-2024-01.yaml
-rw-r--r--  1 runner runner  21910 Dec 27 03:10 arbabi-2023-01.yaml
-rw-r--r--  1 runner runner  68061 Dec 27 03:10 arbabi-2023-02.yaml
-rw-r--r--  1 runner runner  80896 Dec 27 03:10 armstrong-2026-01.yaml
-rw-r--r--  1 runner runner  36985 Dec 27 03:10 arsenault-2019-01.yaml
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/jankowski-2014 transcripts/jankowski-2014 paper executed executed/jankowski-2014; wc entries/jankowski-2014/* attempts/jank*; cat questions/jankowski-2014.yaml
```

```
Exit code 1
entries/jankowski-2014:
total 264
drwxr-xr-x   2 runner runner   4096 Dec 27 03:10 .
drwxr-xr-x 563 runner runner  20480 Dec 27 03:10 ..
-rw-r--r--   1 runner runner   4873 Dec 27 03:10 README.md
-rw-r--r--   1 runner runner    983 Dec 27 03:10 entry.yaml
-rw-r--r--   1 runner runner  27938 Dec 27 03:10 nre.py
-rw-r--r--   1 runner runner 133643 Dec 27 03:10 reproduce_jankowski_2014.ipynb
-rw-r--r--   1 runner runner     47 Dec 27 03:10 requirements.in
-rw-r--r--   1 runner runner  65413 Dec 27 03:10 requirements.lock.txt

executed:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 27 03:22 .
drwxr-xr-x 21 runner runner 4096 Dec 27 03:22 ..
drwxr-xr-x  3 runner runner 4096 Dec 27 02:52 jankowski-2014

executed/jankowski-2014:
total 1176
[... 38 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/jankowski-2014-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: jankowski-2014-01
3	datasets:
4	- archive: dryad
5	  id: j68v0
6	  version: '577'
7	  doi: 10.5061/dryad.j68v0
8	  relation: primary
9	paper: doi:10.7554/elife.03075
10	date: 2026-12-27
11	entry: jankowski-2014
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 710 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/jankowski-2014/README.md; cat entries/jankowski-2014/entry.yaml; cat entries/jankowski-2014/*.py
```

```
<persisted-output>
Output too large (33KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/18c8de29-03e5-45a7-9d83-cc2de4f36a47/tool-results/bbtw60qz1.txt

Preview (first 2KB):
# Jankowski et al. (2014) from DRYAD:j68v0

Tests the findings of [Jankowski et al. (2014)](https://doi.org/10.7554/eLife.03075) on
[DRYAD:j68v0](https://doi.org/10.5061/dryad.j68v0), version 577. The deposit holds reports of plots for 483 units
of nucleus reuniens in three rats, and no spike times or tracker data. The numbers are read back from the
vector drawings.

| Claim | Outcome | Measured |
|---|---|---|
| NRe holds cells that signal head direction (`fig1a-hd-cells`) | Reproduced, on an assumption | 16 of 16 panels with an outline above 2, lowest 2.55 |
| Peak directional rates of the 18 cells of Figure 1A (`fig1a-peak-rates`) | Reproduced, on an assumption | 17 of 17 identified cells within tolerance with 5 bin smoothing |
| 42 of 483 NRe cells are HD cells (`hd-cell-prevalence`) | Reproduced, on an assumption | labels 42 of 483; by rule 39 of 483 (8.07%) |
| 19 of 483 NRe cells skip theta cycles (`theta-skipping-prevalence`) | Reproduced, on an assumption | labels 19 of 483; by published rule 25 of 483 |
| Counts of the other classes (`other-cell-classes`) | Reproduced, on an assumption | labels 55, 23, 21, 14, 309; 57 below 1 Hz (3 of 8 readings agree) |
| 758 units in 3 rats (`units-recorded`) | Blocked | metadata insufficient |
| Electrode track and cells lie in NRe (`fig1c-recording-sites`) | Blocked | data missing |
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/jankowski-2014/README.md"
}
```

**Agent calls Read**

```json
{
 "file_path": "entries/jankowski-2014/nre.py"
}
```

```
1	# Jankowski et al. (2014) from DRYAD:j68v0
2	
3	Tests the findings of [Jankowski et al. (2014)](https://doi.org/10.7554/eLife.03075) on
4	[DRYAD:j68v0](https://doi.org/10.5061/dryad.j68v0), version 577. The deposit holds reports of plots for 483 units
5	of nucleus reuniens in three rats, and no spike times or tracker data. The numbers are read back from the
6	vector drawings.
7	
8	| Claim | Outcome | Measured |
9	|---|---|---|
10	| NRe holds cells that signal head direction (`fig1a-hd-cells`) | Reproduced, on an assumption | 16 of 16 panels with an outline above 2, lowest 2.55 |
11	| Peak directional rates of the 18 cells of Figure 1A (`fig1a-peak-rates`) | Reproduced, on an assumption | 17 of 17 identified cells within tolerance with 5 bin smoothing |
12	| 42 of 483 NRe cells are HD cells (`hd-cell-prevalence`) | Reproduced, on an assumption | labels 42 of 483; by rule 39 of 483 (8.07%) |
13	| 19 of 483 NRe cells skip theta cycles (`theta-skipping-prevalence`) | Reproduced, on an assumption | labels 19 of 483; by published rule 25 of 483 |
14	| Counts of the other classes (`other-cell-classes`) | Reproduced, on an assumption | labels 55, 23, 21, 14, 309; 57 below 1 Hz (3 of 8 readings agree) |
15	| 758 units in 3 rats (`units-recorded`) | Blocked | metadata insufficient |
16	| Electrode track and cells lie in NRe (`fig1c-recording-sites`) | Blocked | data missing |
17	| Turning the lights off changes nothing (10 cells) (`fig1-light-dark`) | Not reproduced, on an assumption | directions turn by 18 degrees in the dark and back (corrected p 0.001 to 0.004); p = 0.129 with angles as they stand |
18	| Arena shape changes nothing (10 cells) (`fig2-arena-shape`) | Reproduced, on an assumption | smallest corrected p 0.25 |
19	| Peak rates of two cells in four sessions (`fig2ad-example-peak-rates`) | Partially reproduced, on an assumption | 6 of 8 within tolerance |
20	| 22, 15 and 3 cells followed over days (`stable-across-days-counts`) | Partially reproduced | 23, 16 an
[... 29 more lines not kept]
```

```
1	"""Reading the NRe deposit of Jankowski et al. (2014), DRYAD:j68v0, version 577.
2	
3	The deposit has no spike times or tracker files. Each unit and session is a PostScript report
4	written by MATLAB (vector graphics), so the numbers behind each plot can be read back from the
5	drawing commands. This module reads:
6	
7	- session reports (`..._<tetrode>_c<cell>.ps`, 10 pages): the mean waveform and its SD (page 1),
8	  the autocorrelogram to +-1000 ms (page 4), the field mask (page 8), the path and the position
9	  of each spike (page 9) and the firing rate by head direction in 5 degree bins (page 10);
10	- NeuroChaT reports (`..._tet_<tetrode>_cell_<cell>.ps` or `.pdf`, 12 or 14 pages), HD cells
11	  only: the tuning curves for all, clockwise and counter-clockwise samples, and the firing maps
12	  of the whole session and of the eight 45 degree sectors of head direction;
13	- Axona polar plots (`polar plot*.bmp`): the smoothed tuning curve (black), the distributive
14	  prediction (yellow; the green outline of Figure 1) and the printed peak rate;
15	- the property tables (`Properties of cells`, tab-separated text named .xls) and the NeuroChaT
16	  tables (.xlsx).
17	
18	Precision: MATLAB writes integers, so a value read from an axis is exact to about 1 part in 4000
19	of the axis range.
20	"""
[... 658 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('executed/jankowski-2014/reproduce_jankowski_2014.ipynb'))
for i,c in enumerate(n['cells']):
  if i>=46: break
  print(f"=== {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}"); print(''.join(c['source']))
  for o in c.get('outputs',[]):
    t=''.join(o.get('text','')) or ''.join(o.get('data',{}).get('text/plain',''))
    print('--- out'); print(t[:2500])
E
```

```
<persisted-output>
Output too large (86.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/18c8de29-03e5-45a7-9d83-cc2de4f36a47/tool-results/b84qug567.txt

Preview (first 2KB):
=== 0 markdown c000 None
# Head direction and theta skipping cells of the nucleus reuniens (Jankowski et al. 2014)

Paper: Jankowski, Islam, Wright, Vann, Erichsen, Aggleton and O'Mara (2014), Nucleus reuniens of the
thalamus contains head direction cells, eLife 3, e03075, [doi:10.7554/eLife.03075](https://doi.org/10.7554/eLife.03075).

Dataset: DRYAD:j68v0, version 577 ([doi:10.5061/dryad.j68v0](https://doi.org/10.5061/dryad.j68v0)). The paper
cites the DOI without a version, and 577 is the only version published. Files read, with the MD5 that Dryad
lists (it gives no SHA-256 for them): the archive `Dryad_NRe_cells_and_histology.zip`,
f3247f778117a2cb4c8eaa854cc2a051, and the README (PDF), 3a0d1dda4c29e214c4d870aa400dff2d.

Claims: `claims/jankowski-2014.yaml`, written from the version of record (PubMed Central XML), with
the figures read on the eLife site.

What the deposit is: There are no spike times, waveforms by spike or tracker samples. Each unit and
session is a report of plots in PostScript, drawn as vectors. The helper `nre.py` reads the numbers
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('executed/jankowski-2014/reproduce_jankowski_2014.ipynb'))
for i,c in enumerate(n['cells']):
  if i<46: continue
  print(f"=== {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}"); print(''.join(c['source']))
  for o in c.get('outputs',[]):
    t=''.join(o.get('text','')) or ''.join(o.get('data',{}).get('text/plain',''))
    print('--- out'); print(t[:2500])
E
```

```
<persisted-output>
Output too large (86KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/18c8de29-03e5-45a7-9d83-cc2de4f36a47/tool-results/bjzsoxe3t.txt

Preview (first 2KB):
=== 46 markdown c041 None
## no-remapping-across-days

> The preferred direction of NRe HD cells stayed stable across days, even in long recordings.

First light, circular session of each day; preferred direction as the circular mean of the tuning
curve (definition B, a). The peak bin and the 5 bin smoothed curve are shown as variants.
=== 47 code c042 ['claim:no-remapping-across-days']
def pref(r, how):
    if how == "mean":
        return nre.circ_mean(r["hd"])[0]
    return float(nre.DEG[nre.smooth(r["hd"], 5).argmax()])


track = {}
for k, v in hd_units.items():
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/18c8de29-03e5-45a7-9d83-cc2de4f36a47/tool-results; head -c 29500 $T/b84qug567.txt
```

```
=== 0 markdown c000 None
# Head direction and theta skipping cells of the nucleus reuniens (Jankowski et al. 2014)

Paper: Jankowski, Islam, Wright, Vann, Erichsen, Aggleton and O'Mara (2014), Nucleus reuniens of the
thalamus contains head direction cells, eLife 3, e03075, [doi:10.7554/eLife.03075](https://doi.org/10.7554/eLife.03075).

Dataset: DRYAD:j68v0, version 577 ([doi:10.5061/dryad.j68v0](https://doi.org/10.5061/dryad.j68v0)). The paper
cites the DOI without a version, and 577 is the only version published. Files read, with the MD5 that Dryad
lists (it gives no SHA-256 for them): the archive `Dryad_NRe_cells_and_histology.zip`,
f3247f778117a2cb4c8eaa854cc2a051, and the README (PDF), 3a0d1dda4c29e214c4d870aa400dff2d.

Claims: `claims/jankowski-2014.yaml`, written from the version of record (PubMed Central XML), with
the figures read on the eLife site.

What the deposit is: There are no spike times, waveforms by spike or tracker samples. Each unit and
session is a report of plots in PostScript, drawn as vectors. The helper `nre.py` reads the numbers
back from the drawing commands: the tuning curve in 5 degree bins, the autocorrelogram, the mean
waveform, the path, the position of each spike. HD cells also have NeuroChaT reports, with tuning
curves for clockwise and counter-clockwise movement and firing maps by direction, and Axona bitmaps
of the polar plots with the predicted rates. The analysis below starts from these plots.
[... 406 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/18c8de29-03e5-45a7-9d83-cc2de4f36a47/tool-results; tail -c +29500 $T/b84qug567.txt | head -c 29000
```

```
fference from the folder's own session 0.101
   it shows Rat_2_8/2 101612_1_7_c1: difference 0.0054, peak rate 19.86 Hz, spikes in the table 7770
   the folder's session 101612_1_2_c1 has a peak of 15.11 Hz and 5667 spikes
plots that show their folder's session: 78 of 79  difference, median 0.0094

=== 17 code c014b None
# The misfiled plot (Figure 1A cell 12) as deposited, and the curves of the two units over it
folder = [f for f, ok in own.items() if not ok][0]
bmp = next(f for f in nre.files() if f.startswith(folder + "/polar plot"))
fig, ax = plt.subplots(1, 3, figsize=(12, 4))
a = nre.bitmap(bmp)
for x, lab, key_ in ((ax[1], "the folder's unit, HD cell 1", "101612_1_2_c1"), (ax[2], "HD cell 2", "101612_1_7_c1")):
    s = nre.smooth(by_key[("Rat_2_8", key_)]["hd"], 5)
    t = np.radians(np.r_[nre.DEG, nre.DEG[0]])
    z = 250 * np.r_[s, s[0]] / s.max()
    x.imshow(a)
    x.plot(250 + z * np.cos(t), 250 - z * np.sin(t), color="red", lw=1.5)
    x.set_title(f"with the curve of {lab}, {key_}", fontsize=8)
ax[0].imshow(a)
ax[0].set_title("the deposit's " + bmp.split("/")[-1], fontsize=8)
[... 376 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/18c8de29-03e5-45a7-9d83-cc2de4f36a47/tool-results; tail -c +58500 $T/b84qug567.txt | head -c 29000
```

```
btract two angles is not said in the paper, and the claims file leaves it open: (a) degrees as they
stand, (b) the short way round the circle, "needed for cells whose preferred direction is near 0/360". Both are run
and (b) decides, as an assumption. It is the standard treatment of angles, and it is the same paired t-test. Under
(a) a turn of 15 degrees across 0 is entered as one of 345 degrees the other way.
=== 33 code c030 ['claim:fig1-light-dark']
deg5 = np.arange(72) * 5
def chosen(v):
    """The authors' chosen sessions of a unit that have a NeuroChaT report."""
    return [r for r in v if (r["rat"], r["key"]) in N and "/chosen/" in N[(r["rat"], r["key"])]["file"]]


def measures5(r, authors=False):
    n = N[(r["rat"], r["key"])]
    if authors:
        m = [n["mean"], n["cw_mean"], n["ccw_mean"]]
    else:
        m = [nre.circ_mean(n[c], deg5)[0] for c in ("all", "cw", "ccw")]
    return m + [float(deg5[n["all"].argmax()]), float(n["all"].max())]


[... 393 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/18c8de29-03e5-45a7-9d83-cc2de4f36a47/tool-results; tail -c +59500 $T/bjzsoxe3t.txt | head -c 29000; date -u; ls -la /tmp/dryad/j68v0/577; cat executed/jankowski-2014/.clean-run.json executed/jankowski-2014/result.json; git status --short | head
```

```
S > 0 in 64%, TS > 0.1 in 9.5%, Brandon rule met in 0, largest r2 0.23

--- out
seed +1000: flat autocorrelograms 190, TS > 0 in 64%, TS > 0.1 in 8.9%, Brandon rule met in 0, largest r2 0.22

--- out
seed +2000: flat autocorrelograms 190, TS > 0 in 67%, TS > 0.1 in 6.8%, Brandon rule met in 0, largest r2 0.24

--- out
seed +3000: flat autocorrelograms 190, TS > 0 in 69%, TS > 0.1 in 7.4%, Brandon rule met in 0, largest r2 0.21

--- out
seed +4000: flat autocorrelograms 190, TS > 0 in 68%, TS > 0.1 in 5.8%, Brandon rule met in 0, largest r2 0.22
labelled cells that meet the Brandon rule in their first light session: 18 of 19  not: ['Rat_2_8/3']
Rat_2_8/3 with its 17 sessions pooled: TS 0.159  r2 0.97  power 0.006

=== 75 code c066 None
fig, ax = plt.subplots(4, 5, figsize=(13, 8))
for a in ax.ravel():
    a.axis("off")
[... 375 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('executed/jankowski-2014/reproduce_jankowski_2014.ipynb'))
def show(i,cut=9000):
  c=n['cells'][i]
  print(f"=== {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}"); print(''.join(c['source']))
  for o in c.get('outputs',[]):
    t=''.join(o.get('text','')) or ''.join(o.get('data',{}).get('text/plain',''))
    print('--- out'); print(t[:cut])
for i in (48,49,50,51,52,53): show(i)
E
```

```
=== 48 code c043 None
fig, ax = plt.subplots(figsize=(8, 4))
for k, v in track.items():
    x = [(datetime.date.fromisoformat(r["date"]) - datetime.date.fromisoformat(v[0]["date"])).days for r in v]
    y = nre.wrap(np.array([pref(r, "mean") for r in v]) - pref(v[0], "mean"))
    ax.plot(x, y, "o-", ms=3, lw=.8, color="#2a78d6", alpha=.6)
ax.axhspan(-22.5, 22.5, color="grey", alpha=.2, lw=0)
ax.set_xlabel("days since the first recording"); ax.set_ylabel("change of preferred direction (degrees)")
ax.set_ylim(-180, 180)
ax.set_title("One line per cell; grey, 22.5 degrees. No points outside the axes.", fontsize=9)
plt.show()
--- out
<Figure size 800x400 with 1 Axes>
=== 49 markdown c044 None
**Result: partially reproduced, on an assumption.** The two readings differ. The paired t-test finds no
change from first to last day (mean change 1.7 degrees, SD 9.0, p = 0.39, 22 cells). But 19 of 22 cells, not all, stay
within 22.5 degrees of their first day on every day. The second reading is adopted, since the sentence is about the
direction of each cell, and a test of the mean cannot show that each cell is stable. The three exceptions
are Rat_1_11/14, the cell with the most days (25 to 44 degrees away from day 1 on 13 of its 15 later days), and Rat_1_11/7 and Rat_1_11/13,
which are 72 and 57 degrees away on one day and back on the next. The peak of the smoothed curve also gives 19 of 22.
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('executed/jankowski-2014/reproduce_jankowski_2014.ipynb'))
def show(i,cut=9000,src=True):
  c=n['cells'][i]
  print(f"=== {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}")
  if src: print(''.join(c['source']))
  for o in c.get('outputs',[]):
    t=''.join(o.get('text','')) or ''.join(o.get('data',{}).get('text/plain',''))
    print('--- out'); print(t[-cut:])
for i in (58,60,61,62,63,64,69): show(i)
show(33,3500,False); show(34,2500,False); show(87,1200,False)
E
```

```
=== 58 markdown c051 None
## cw-ccw-separation-half

> A separation angle, an offset between the tuning for clockwise and counter-clockwise head movements,
> is present in about 50% of the HD cells.

The clockwise and counter-clockwise curves are the authors' (NeuroChaT). They cannot be made again,
so the readings of how angular velocity is computed are not run. One session per cell: the first
chosen light session in the circle, or the only one there is.
=== 60 markdown c053 None
**Result: not reproduced, on an assumption.** With one 5 degree bin as the bound, 93% (peak bins) and 90%
(circular means) of the 42 cells have an offset, against about 50%. The share is about half at a bound of 20
to 25 degrees for peak bins (52 and 48%), between 15 and 20 for circular means (60 and 38%), and 15 for the
authors' printed difference (48%). So the paper's figure can be had, with a bound it does not state. The
offset is mostly one way: the counter-clockwise curve is ahead in 34 of the 39 cells by peak bin.
=== 61 markdown c054 None
## cw-ccw-mean-direction

> Over the whole population of NRe HD cells the mean head direction did not differ between clockwise
> and counter-clockwise movement.
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -B2 -A12 'angle\|as it stands\|as they stand\|as written' claims/jankowski-2014.yaml | head -230; grep -n -i 'arena\|90%\|explored' paper/*.txt | cut -c1-600 | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '1,20p' transcripts/jankowski-2014/author-revise-1-report.md; python3 - <<'E'
import zipfile
z=zipfile.ZipFile('/tmp/dryad/j68v0/577/Dryad_NRe_cells_and_histology.zip')
f=[i for i in z.namelist() if i.endswith('.bmp') and 'polar plot' in i.rsplit('/',1)[1] or (i.endswith('.bmp') and 'polar plot' in i)]
print(len(f)); print("\n".join(x for x in f if 'day' in x or 'plot R11 44' in x))
print("\n".join(sorted(i for i in z.namelist() if i.endswith('.xlsx'))[:12]))
print("\n".join(sorted(i for i in z.namelist() if i.endswith('.xlsx') and 'analysis' in i)))
E
grep -n "findings\|round" attempts/asari-2009-02.yaml | head -20; grep -rn -A12 "^  findings:" attempts/*.yaml | head -40
```

```
I've answered every point in the round-1 report, and two outcomes changed. The entry re-ran from a clean environment in 220 s with 0 errors. The record now has 11 claims reproduced, 4 partially reproduced, 4 not reproduced and 3 blocked. Nothing is committed.

## Outcomes changed
Both went from reproduced to not reproduced, as the verifier would have it:
- **`fig1-light-dark`**: preferred directions turn by about 18° in the dark and back again (corrected p = 0.001 to 0.004).
- **`cw-ccw-mean-direction`**: the two turning directions differ by 10.9° (p = 0.0018).

The paper does not say how angles are subtracted, and the claims file leaves it open. I now take differences the short way round the circle, recorded as an assumption. With raw degrees both claims would be reproduced, but only because a few cells cross 0/360. Without those cells the raw-degree test finds both effects too.

The protocol judges a claim of no difference on the paper's test "as written", which could be read as favouring raw degrees. I recorded that as a deviation for round 2 to review.

## Added or corrected
- **Place modulation (`fig2be-no-spatial-modulation`)**: still not reproduced, now worded as failing an assumed bound, not as evidence of place coding. A new simulation replaces the old one. Cells driven only by direction fail the preferred-sector bound as often as the real ones (about 21 of 42).
- **Figure 2D**: the deposit's own plots of these sessions print rates within 2% of mine, not the figure's. The two failures may be a mismatch between the figure and the deposit.
- **Figure 1A, cell 12**: the misfiled plot is shown with both units' curves over it. The text now says the outcome rests on this choice.
- **Head direction count**: all 39 units picked by the rule have a single main lobe, which had not been tested.
- **Units below 1 Hz**: I corrected a wrong sentence. Three of eight readings agree, so this count is weak support.
- **Theta skipping**: a positive index is a weak test, since 
[... 89 more lines not kept]
```

**Agent**

Thirteen polar plots (all of Rat_1_11 HD cell 6) are left out by the loader. I'll test those too instead of only qualifying the sentence, and prototype the other missing checks on a subset.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/p; cat > $TMPDIR/p/t.py <<'E'
import sys,re,io,time
sys.path.insert(0,'entries/jankowski-2014')
import numpy as np, pandas as pd, nre
fs=nre.files()
print("\n".join(f for f in fs if '/1 - HD cells/6/' in f))
print("\n".join(f for f in fs if f.endswith('.xlsx') and 'neurochat_tabledata' not in f))
v=[nre.session(f) for f in fs if nre.is_session(f) and '/1 - HD cells/6/' in f]
for f in fs:
    if f.endswith('.bmp') and 'polar plot' in f and ('day' in f or 'plot R11 44' in f):
        try:
            p=nre.polar(f)
        except Exception as e:
            print(f, 'ERR', repr(e), nre.raw(f)[:2]); continue
        d=sorted((round(float(np.nanmean(np.abs(nre.smooth(r['hd'],5)/nre.smooth(r['hd'],5).max()-p['curve']))),4),r['key'],r['chosen']) for r in v)
        print(f.split('/6/')[1], nre.bitmap(f).shape, d[:3])
for f in fs:
    if f.endswith('.xlsx') and 'neurochat_tabledata' not in f:
        X=pd.read_excel(io.BytesIO(nre.raw(f)),sheet_name=None)
        for n,x in X.items(): print(f,n,x.shape,list(x.columns)[:40]); print(x.head(2).to_string()[:900])
f=next(f for f in fs if 'neurochat_tabledata' in f)
X=pd.read_excel(io.BytesIO(nre.raw(f)),sheet_name=None,header=None)
for n,x in X.items(): print(f,n,x.shape); print(x.head(4).to_string()[:1500])
E
executed/jankowski-2014/.venv/bin/python $TMPDIR/p/t.py
```

```
<persisted-output>
Output too large (34.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/18c8de29-03e5-45a7-9d83-cc2de4f36a47/tool-results/bzeaokumc.txt

Preview (first 2KB):
Rat_1_11/CELLS recorded in NRe/1 - HD cells/6/chosen/baseline noisy additional/041913_1_tet_8_cell_1.ps
Rat_1_11/CELLS recorded in NRe/1 - HD cells/6/chosen/baseline noisy additional/neurochat_tabledata R11 HD 44 baseline.xlsx
Rat_1_11/CELLS recorded in NRe/1 - HD cells/6/chosen/baseline noisy additional/polar plot HD 44 baseline r11.bmp
Rat_1_11/CELLS recorded in NRe/1 - HD cells/6/chosen/baseline noisy additional/polar plot R11 44 baseline.bmp
Rat_1_11/CELLS recorded in NRe/1 - HD cells/6/chosen/baseline noisy additional/R11afRe5041913_1_8_c1.ps
Rat_1_11/CELLS recorded in NRe/1 - HD cells/6/chosen/Dark/041513_Dark_tet_8_cell_1.ps
Rat_1_11/CELLS recorded in NRe/1 - HD cells/6/chosen/Dark/neurochat_tabledata R11 HD 44 dark.xlsx
Rat_1_11/CELLS recorded in NRe/1 - HD cells/6/chosen/Dark/polar plot HD 44 dark r11.bmp
Rat_1_11/CELLS recorded in NRe/1 - HD cells/6/chosen/Dark/polar plot R11 44 dark.bmp
Rat_1_11/CELLS recorded in NRe/1 - HD cells/6/chosen/Dark/R11afRe5041513_Dark_8_c1.ps
Rat_1_11/CELLS recorded in NRe/1 - HD cells/6/chosen/Light1/041413_1_tet_8_cell_1.ps
Rat_1_11/CELLS recorded in NRe/1 - HD cells/6/chosen/Light1/neurochat_tabledata R11 HD44 light1.xlsx
Rat_1_11/CELLS recorded in NRe/1 - HD cells/6/chosen/Light1/polar plot HD 44 light1 r11.bmp
Rat_1_11/CELLS recorded in NRe/1 - HD cells/6/chosen/Light1/polar plot R11 44 light1.bmp
Rat_1_11/CELLS recorded in NRe/1 - HD cells/6/chosen/Light1/R11afRe5041413_1_8_c1.ps
Rat_1_11/CELLS recorded in NRe/1 - HD cells/6/chosen/Light2/041613_Light_tet_8_cell_1.ps
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/18c8de29-03e5-45a7-9d83-cc2de4f36a47/tool-results/bzeaokumc.txt; grep -n "bmp (\|^plot\|results of\|ERR\|^chosen\|^polar" $T | cut -c1-420; echo; tail -c 9000 $T
```

```
49:Rat_1_11/CELLS recorded in NRe/1 - HD cells/Rat_1_11 results of HD analysis.xlsx
66:chosen/baseline noisy additional/polar plot R11 44 baseline.bmp (524, 513, 3) [(0.4535, '040913_light_8_c1', False), (0.455, '041513_dark_8_c1', True), (0.4578, '042313_light_8_c1', False)]
67:chosen/Dark/polar plot R11 44 dark.bmp (524, 513, 3) [(0.4927, '041513_dark_8_c1', True), (0.5007, '042313_light_8_c1', False), (0.5016, '040913_light_8_c1', False)]
68:chosen/Light1/polar plot R11 44 light1.bmp (524, 513, 3) [(0.399, '040913_light_8_c1', False), (0.409, '042313_light_8_c1', False), (0.4098, '041413_1_8_c1', True)]
69:chosen/Light2/polar plot R11 44 light2.bmp (524, 513, 3) [(0.3164, '040913_light_8_c1', False), (0.3302, '041513_dark_8_c1', True), (0.338, '042313_light_8_c1', False)]
70:chosen/Square/polar plot R11 44 square.bmp (524, 513, 3) [(0.2698, '040913_light_8_c1', False), (0.2841, '042313_light_8_c1', False), (0.2887, '041413_1_8_c1', True)]
71:polar plot day1.bmp (524, 513, 3) [(0.0091, '040913_light_8_c1', False), (0.047, '041613_light_8_c1', True), (0.0481, '041913_1_8_c1', True)]
72:polar plot day11.bmp (524, 513, 3) [(0.0073, '041913_1_8_c1', True), (0.0151, '041613_light_8_c1', True), (0.0191, '042113_1_8_c1', False)]
73:polar plot day13.bmp (524, 513, 3) [(0.0069, '042113_1_8_c1', False), (0.016, '041913_1_8_c1', True), (0.0198, '041613_light_8_c1', True)]
74:polar plot day14dark.bmp (524, 513, 3) [(0.0087, '042213_dark_8_c1', False), (0.0478, '041013_square_8_c1', False), (0.0559, '041713_square_8_c1', True)]
75:polar plot day15.bmp (524, 513, 3) [(0.0094, '042313_light_8_c1', False), (0.0272, '041413_1_8_c1', True), (0.0295, '041213_1_8_c1', False)]
76:polar plot day16.bmp (524, 513, 3) [(0.012, '042413_square_8_c1', False), (0.027, '041713_square_8_c1', True), (0.0274, '041013_square_8_c1', False)]
77:polar plot day2.bmp (524, 513, 3) [(0.0092, '041013_square_8_c1', False), (0.0195, '042413_square_8_c1', False), (0.0205, '041713_square_8_c1', True)]
78:pol
[... 71 more lines not kept]
```

**Agent**

The eight "day" plots show the sessions of their days. The five "R11 44" plots match nothing, and I need to know whether that is the parser or the plot, so I'll look at them.

**Agent calls Bash**

```bash
cat > $TMPDIR/p/v.py <<'E'
import sys,os
sys.path.insert(0,'entries/jankowski-2014')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, nre
fs=[f for f in nre.files() if 'plot R11 44' in f or ('/6/chosen/' in f and 'polar plot HD 44' in f)]
fs.sort()
fig,ax=plt.subplots(2,5,figsize=(20,8))
for a,f in zip(ax.T.ravel(),fs): a.imshow(nre.bitmap(f)); a.set_title(f.split('/chosen/')[1],fontsize=8); a.axis('off')
fig.tight_layout(); fig.savefig(os.environ['TMPDIR']+'/p/v.png',dpi=60)
E
executed/jankowski-2014/.venv/bin/python $TMPDIR/p/v.py; echo $TMPDIR
```

```
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/v.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/p/edit1.py <<'E'
import json
p='entries/jankowski-2014/reproduce_jankowski_2014.ipynb'
t=open(p).read(); n=json.loads(t)
assert json.dumps(n,indent=1,ensure_ascii=False)+"\n"==t or print("format differs")
C={c['id']:c for c in n['cells']}
def lines(s): return s.splitlines(keepends=True)
def app(i,s): C[i]['source']=lines(''.join(C[i]['source']).rstrip("\n")+"\n"+s.strip("\n"))
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a,s.count(a)); C[i]['source']=lines(s.replace(a,b))
def after(i,new,s,tag=None):
    k=[c['id'] for c in n['cells']].index(i)
    c={"cell_type":"code","execution_count":None,"id":new,"metadata":({"tags":[tag]} if tag else {}),"outputs":[],"source":lines(s.strip("\n"))}
    n['cells'].insert(k+1,c); C[new]=c

app('c003','''
# The explored share takes the arena from the path itself, so a strip along the wall that the rat never entered would
# not count as missed. The span of the path and the visited area against the arena of the Methods (circle 96 cm, square
# 60 x 60 cm) show whether a session falls short of the others.
for ar, area in (("circle", np.pi * 48 ** 2), ("square", 3600)):
    w = [r for r in S if r["arena"] == ar]
    span = np.array([min(r["extent"]) for r in w])
    print(f"{ar}: narrower span of the path, cm", pct(span), f" sessions more than 5 cm under the median: {(span < np.median(span) - 5).sum()} of {len(w)}",
          " visited pixels as a share of the arena's area", pct([r["visited"] * 9 / area for r in w]))
''')
app('c012','''
# the same for the muHD columns of the authors' tables: the table in each report's folder, and the table of all Rat_1_11 results
def hd_table(f):
    t = pd.read_excel(io.BytesIO(nre.raw(f)), sheet_name="Sheet1", index_col=0)
    return t.dropna(subset=["muHD"]) if "muHD" in t else t.iloc[:0]
row_key = lambda i: (str(i)[:6], *map(int, re.search(r"_t(\\d+)_c(\\d+)", str(i)).groups()))
rep_key = lambda k: (k[1][:6], int(k[1].split("_")[-2]), int(k[1].split("_c")[-1]))
xl = {}
for f in nre.files():
    if f.endswith(".xlsx") and "results of HD analysis" not in f:
        xl.setdefault(f.rsplit("/", 1)[0], []).append(hd_table(f))
cols, lost = defaultdict(list), 0
for k, n in N.items():
    pairs_ = [("tables beside the reports", t.loc[i]) for t in xl.get(n["file"].rsplit("/", 1)[0], []) for i in t.index if row_key(i) == rep_key(k)]
    lost += not pairs_
    if k[0] == "Rat_1_11":
        pairs_ += [("table of all Rat_1_11 results", H.loc[i]) for i in H.index if row_key(i) == rep_key(k)]
    for lab, t in pairs_:
        for c, cur in (("muHD", "all"), ("muHdcw", "cw"), ("muHDccw", "ccw")):
            cols[(lab, c)].append((t[c], (n[cur] * deg).sum() / n[cur].sum(), nre.circ_mean(n[cur], deg)[0], n[{"all": "mean", "cw": "cw_mean", "ccw": "ccw_mean"}[cur]]))
print("\\nreports without a row in a table beside them:", lost, "of", len(N))
for (lab, c), v in cols.items():
    v = np.array(v, float)
    print(f"{lab}, {c:7s} n {len(v)}: |table - printed| max {np.abs(v[:, 0] - v[:, 3]).max():.2f}; |table - linear mean| median {np.median(np.abs(v[:, 0] - v[:, 1])):.1f}, max {np.abs(v[:, 0] - v[:, 1]).max():.1f}; "
          f"|table - circular mean| median {np.median(np.abs(nre.wrap(v[:, 0] - v[:, 2]))):.1f}, more than 45 degrees: {(np.abs(nre.wrap(v[:, 0] - v[:, 2])) > 45).sum()}")
''')
rep('c012','# The authors\' "mean HD" is not a circular mean\n','# The authors\' "mean HD" is not a circular mean\nimport io\n')
app('c014','''
# The files named "polar plot" that nre.load_polar leaves out: a second set in the folder of Rat_1_11 HD cell 6, one per
# day of Figure 1D, compared here with the sessions of their day; and five that are not polar plots (next but one cell)
named = [f for f in nre.files() if f.endswith(".bmp") and "polar plot" in f]
of_day = {f: int(re.search(r"polar plot day(\\d+)", f)[1]) for f in named if "polar plot day" in f}
not_polar = [f for f in named if "plot R11 44" in f]
print("files named polar plot:", len(named), " compared above:", len(A), " by day:", len(of_day), " left:", len(not_polar))
v = [r for r in S if r["rat"] == "Rat_1_11" and r["cls"] == 1 and r["cell"] == 6]
start = datetime.date.fromisoformat(v[0]["date"])
for f, d_ in sorted(of_day.items(), key=lambda x: x[1]):
    c = nre.polar(f)["curve"]
    e = {r["key"]: np.nanmean(np.abs(nre.smooth(r["hd"], 5) / nre.smooth(r["hd"], 5).max() - c)) for r in v}
    own_day = [r["key"] for r in v if (datetime.date.fromisoformat(r["date"]) - start).days + 1 == d_]
    print(f"   {f.split('/')[-1]}: difference from its day's session {own_day} {min(e[k] for k in own_day):.4f}; nearest of the unit's sessions {min(e, key=e.get)}")
''')
C['c014b']['metadata']={"tags":["finding-polar-plot-misfiled"]}
after('c014b','c014c','''
# Five files named "polar plot" hold firing maps
colour = lambda f: float((np.ptp(nre.bitmap(f)[:500, :500].astype(int), axis=2) > 100).mean())   # share of pixels with a strong colour
fig, ax = plt.subplots(1, 5, figsize=(16, 3.6))
for x, f in zip(ax, not_polar):
    x.imshow(nre.bitmap(f)); x.axis("off")
    x.set_title("/".join(f.split("/")[-2:]), fontsize=7)
    print(f"{f}: coloured pixels {colour(f):.0%}")
plt.show()
print("coloured pixels of the other files named polar plot, largest:", f"{max(colour(f) for f in named if f not in not_polar):.1%}")
''','finding-maps-named-polar')
after('c030b','c030c','''
# Which measure is significant after correction (angles the short way round), and how directional the ten cells are in the dark
rows = []
for how, D_ in (("circular means", False), ("printed means", True)):
    for n_, p in LD.items():
        for _, t in paired(p, D_).iterrows():
            rows.append((how, n_, t["measure"], t["mean change"], t["p short way"], min(1, 5 * t["p short way"]), min(1, 15 * t["p short way"]), min(1, 5 * t["p as they stand"]), min(1, 15 * t["p as they stand"])))
Q = pd.DataFrame(rows, columns=["means", "comparison", "measure", "mean change", "p short way", "x 5", "x 15", "as they stand x 5", "as they stand x 15"])
print(Q[Q.means == "circular means"].iloc[:, 1:].round(4).to_string(index=False))
print("\\nunder 0.05 after correction, short way:")
for m_ in ("x 5", "x 15"):
    print("  ", m_, [(a, b, c, round(p_, 4)) for a, b, c, p_ in Q[Q[m_] < .05][["means", "comparison", "measure", m_]].itertuples(index=False)])


def width(r, n=5):
    """Degrees of the smoothed curve above half of the height between its minimum and maximum."""
    h = nre.smooth(r["hd"], n)
    return 5 * int((h > (h.min() + h.max()) / 2).sum())


W3 = pd.DataFrame([(short(k), *[f(r) for f in (lambda r: nre.circ_mean(r["hd"])[1], width, path_ratio, lobes) for r in v]) for k, v in ldl.items()],
                  columns=["unit"] + [f"{a}, {b}" for a in ("vector length", "width at half height", "peak / prediction", "lobes") for b in ("light 1", "dark", "light 2")])
print("\\nper cell: mean vector length, width at half height (degrees), peak over the prediction from the path, lobes above half height")
print(W3.round(2).to_string(index=False))
print("mean", W3.iloc[:, 1:].mean().round(2).to_dict())
''','claim:fig1-light-dark')
app('c044c','''
# the across-days result without the sessions under 90%
low90 = {r["key"] for v in track.values() for r in v if r["explored"] < .9}
print("\\nacross-days sessions under 90%:", [(short(k), r["key"], r["arena"], round(r["explored"], 3), [round(float(e)) for e in r["extent"]], "change from day 1", round(float(nre.wrap(pref(r, "mean") - pref(v[0], "mean"))), 1)) for k, v in track.items() for r in v if r["key"] in low90])
kept = {k: w for k, v in track.items() if len(w := [r for r in v if r["key"] not in low90]) >= 2}
c_ = {k: nre.wrap(np.array([pref(r, "mean") for r in w]) - pref(w[0], "mean")) for k, w in kept.items()}
print("without them: cells", len(c_), " within 22.5 degrees on every day:", sum(np.abs(x).max() <= 22.5 for x in c_.values()), " first against last day p", round(float(stats.ttest_1samp([x[-1] for x in c_.values()], 0).pvalue), 3))
''')
app('c075','''
pos = {k: tests["(b) TS above 0"](r["fit"]) for k, r in sel.items()}
spk = {g: np.array([sel[k]["nspikepos"] for k in units if pos[k] == g]) for g in (True, False)}
pk = {g: np.array([sel[k]["fit"]["N"] for k in units if pos[k] == g]) for g in (True, False)}
for g, lab in ((True, "TS above 0"), (False, "TS of 0 or less")):
    print(f"{lab}: units {len(spk[g])}, spikes in the session (min, 5%, median, 95%, max) {pct(spk[g])}, under 500 spikes {(spk[g] < 500).mean():.0%}; counts at the autocorrelogram's peak {pct(pk[g])}, under 70 {(pk[g] < 70).mean():.0%}")
lab_ = np.array([sel[k]["nspikepos"] for k in units if pos[k] and k[1] != 2])
print("TS above 0 and not labelled theta skipping: units", len(lab_), " spikes, median", np.median(lab_))
''')
app('c078','''
every = [path_ratio(x, 1) for v in skip.values() for x in v]
print(f"no smoothing, all {len(every)} sessions: above 2 {sum(e > 2 for e in every)}, highest {max(every):.2f}; units with such a session {sum(max(path_ratio(x, 1) for x in v) > 2 for v in skip.values())} of {len(skip)}")
print("   the highest:", sorted([(round(path_ratio(x, 1), 2), short(k), x["key"], x["nspikepos"]) for k, v in skip.items() for x in v], reverse=True)[:4], "(ratio, unit, session, spikes)")
''')
after('c082','c082b','''
print(f"time from the start of reading to here: {time.time() - started:.0f} s")
''')
open(p,'w').write(json.dumps(n,indent=1,ensure_ascii=False)+"\n")

h='entries/jankowski-2014/nre.py'; s=open(h).read()
a='''    """Axona polar plots of the HD cells' chosen sessions: {folder: plot}."""'''
assert a in s
s=s.replace(a,'''    """Axona polar plots of the HD cells, one per folder: {folder: plot}.

    Of the 92 files named "polar plot", 13 are left out, all in the folders of Rat_1_11 HD cell 6:
    the eight "polar plot day<n>.bmp", which are one folder's second set (the notebook compares each
    with the session of its day), and five "polar plot R11 44 <condition>.bmp", which hold firing maps."""''')
a='''inside the disc'''
open(h,'w').write(s)
E
python3 $TMPDIR/p/edit1.py; git diff --stat; grep -n "tag" tools/entry.py | head -20
time python tools/entry.py run entries/jankowski-2014 2>&1 | tail -15; date -u
```

```
entries/jankowski-2014/nre.py                      |   6 +-
 .../jankowski-2014/reproduce_jankowski_2014.ipynb  | 149 ++++++++++++++++++++-
 2 files changed, 147 insertions(+), 8 deletions(-)
21:- each notebook has a cell tagged `sanity` that prints what was loaded;
239:        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
240:            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
387:            # The code that shows a finding: a tagged cell of one of the entry's notebooks, as for an outcome. From
389:            shown, tag = f.get("notebook"), f.get("output")
390:            if bool(shown) != bool(tag):
395:                report.error(where, f"finding {n}: it is {f['severity']}; name the notebook and the tagged cell whose "
401:                elif shown in present and tag:
403:                    if not any(tag in c.metadata.get("tags", []) for c in cells):
404:                        report.error(where, f"finding {n}: no cell tagged {tag!r} in {shown}")
467:            tag = outcome.get("output")
468:            if notebook in present and tag:
470:                if not any(tag in c.metadata.get("tags", []) for c in nb.cells):
471:                    report.error(path.relative_to(ROOT), f"no cell tagged {tag!r} in {notebook}")
546:def tagged_outputs(notebook: Path) -> dict[str, str]:
547:    """The text each claim-tagged cell of an executed notebook printed, by tag."""
552:        for tag in cell.get("metadata", {}).get("tags", []):
[... 10 more lines not kept]
```

**Agent**

The run passed but took 367 s, against 183 s before. I'll read the new outputs and see which cells take the time.

**Agent calls Bash**

```bash
cat > $TMPDIR/p/show.py <<'E'
import json,sys
from datetime import datetime as D
n=json.load(open('executed/jankowski-2014/reproduce_jankowski_2014.ipynb'))
T=[]
for c in n['cells']:
    e=c['metadata'].get('execution',{})
    a,b=e.get('iopub.execute_input'),e.get('shell.execute_reply') or e.get('iopub.status.idle')
    if a and b: T.append(((D.fromisoformat(b.replace('Z','+00:00'))-D.fromisoformat(a.replace('Z','+00:00'))).total_seconds(),c['id']))
print(sorted(T,reverse=True)[:8], [k for k in n['cells'][1]['metadata']])
print(''.join(n['cells'][1]['outputs'][0]['text']))
for i,k in (('c003',900),('c012',2200),('c014',2600),('c014c',1500),('c030c',5200),('c044c',700),('c075',800),('c078',900),('c082b',300)):
    c=next(c for c in n['cells'] if c['id']==i)
    print('=====',i); print(''.join(''.join(o.get('text','')) for o in c['outputs'])[-k:])
E
python3 $TMPDIR/p/show.py; nproc; uptime; ps aux --sort=-%cpu | head -4 | cut -c1-150
```

```
[(260.62378, 'c001'), (43.615392, 'c065b'), (34.407282, 'c059'), (4.592515, 'c066'), (4.234289, 'c049'), (3.488976, 'c082'), (2.511458, 'c069'), (1.676003, 'c014c')] ['execution']
read 2691 session reports, 79 NeuroChaT reports, 79 Axona polar plots and 3355 rows of property tables from dryad:j68v0/577 in 256 s

===== c003
1', 'README_for_Dryad_NRe_cells_and_histology.pdf': '3a0d1dda4c29e214c4d870aa400dff2d'}
share of the arena's 3 cm pixels entered: 0.8581 0.9579 0.9985 1 1  sessions under 90%: 3 of 2691
sessions with a direction bin without a bar: 329  such bins: 2491  bins drawn with a rate of 0: 0
   spikes in these sessions, median 312.0  in the others 2644.0
   path points moving in the direction of such a bin (min, 5%, median, 95%, max): 135 366 588 775.5 1607  in all bins of all sessions 95 211 588 780 1726
circle: narrower span of the path, cm 81.69 84.29 86.89 87.99 93.2  sessions more than 5 cm under the median: 4 of 2394  visited pixels as a share of the arena's area 0.8206 0.8542 0.8915 0.9114 1.104
square: narrower span of the path, cm 54.49 54.49 55.89 57.09 57.48  sessions more than 5 cm under the median: 0 of 297  visited pixels as a share of the arena's area 0.87 0.87 0.8825 0.925 0.9375

===== c012
he curve  circular mean  peak bin
Rat_1_11       061613_11_1_c1            278.1                     270.2          312.3       310
Rat_1_11 011713_hd_light_5_c2            188.6                     188.0          188.8       195
Rat_1_11        010113_1_2_c1            122.0                     130.7           35.7        40
Rat_1_11        121612_1_8_c2            212.5                     215.8          241.6       265
Rat_1_11     051613_dark_3_c2            259.0                     256.6          263.9       260
Rat_1_11   042413_square_1_c1            241.9                     250.7          286.0       290
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p/prof.py <<'E'
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[k]="1"
import sys,cProfile,pstats
sys.path.insert(0,'entries/jankowski-2014'); import nre
fs=[f for f in nre.files() if nre.is_session(f)][::90]
nre.session(fs[0])
p=cProfile.Profile(); p.enable()
for f in fs: nre.session(f)
p.disable(); print(len(fs)); pstats.Stats(p).sort_stats('cumtime').print_stats(28)
E
time executed/jankowski-2014/.venv/bin/python $TMPDIR/p/prof.py | cut -c1-120
```

```
30
         5895652 function calls (5892310 primitive calls) in 7.775 seconds

   Ordered by: cumulative time
   List reduced from 338 to 28 due to restriction <28>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
       30    0.088    0.003    7.775    0.259 entries/jankowski-2014/n
       30    0.024    0.001    4.121    0.137 entries/jankowski-2014/n
       90    0.001    0.000    3.783    0.042 executed/jankowski-2014/
       90    0.004    0.000    3.782    0.042 executed/jankowski-2014/
       90    0.001    0.000    3.703    0.041 executed/jankowski-2014/
       90    0.162    0.002    3.702    0.041 executed/jankowski-2014/
     3342    0.006    0.000    2.032    0.001 executed/jankowski-2014/
     3342    0.010    0.000    1.995    0.001 executed/jankowski-2014/
     3342    0.065    0.000    1.994    0.001 executed/jankowski-2014/
     3252    0.021    0.000    1.976    0.001 executed/jankowski-2014/
     3342    0.136    0.000    1.657    0.000 executed/jankowski-2014/
       30    0.026    0.001    1.417    0.047 entries/jankowski-2014/n
    33420    0.102    0.000    1.383    0.000 executed/jankowski-2014/
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,yaml
n=json.load(open('executed/jankowski-2014/reproduce_jankowski_2014.ipynb'))
c=next(c for c in n['cells'] if c['id']=='c030c'); print(''.join(''.join(o.get('text','')) for o in c['outputs'])[:1100])
t=open('attempts/jankowski-2014-01.yaml').read(); d=yaml.safe_load(t)
for w in (99,100,101,105,110):
    print(w, yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==t)
print(len(d['findings']))
E
python tools/entry.py --help | head -30; cat executed/jankowski-2014/.clean-run.json | head -4; git log -1 --format=%h
grep -n "findings" -r schema* docs/*.schema* 2>/dev/null | head
```

```
comparison      measure  mean change  p short way    x 5   x 15  as they stand x 5  as they stand x 15
   light 1 against dark      mean HD      18.1889       0.0259 0.1296 0.3888             1.0000              1.0000
   light 1 against dark  mean HD, CW      18.4988       0.0257 0.1286 0.3857             0.1286              0.3857
   light 1 against dark mean HD, CCW      22.7909       0.0640 0.3199 0.9598             1.0000              1.0000
   light 1 against dark      peak HD      13.0000       0.0104 0.0518 0.1554             1.0000              1.0000
   light 1 against dark    peak rate       2.8508       0.3690 1.0000 1.0000             1.0000              1.0000
   dark against light 2      mean HD     -20.3461       0.0066 0.0332 0.0995             1.0000              1.0000
   dark against light 2  mean HD, CW     -11.3270       0.3132 1.0000 1.0000             1.0000              1.0000
   dark against light 2 mean HD, CCW     -24.9620       0.0455 0.2273 0.6819             1.0000              1.0000
   dark against light 2      peak HD     -13.5000       
99 False
100 True
101 False
105 False
110 False
20
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p/m.py <<'E'
import sys,re,io
sys.path.insert(0,'entries/jankowski-2014')
import numpy as np, pandas as pd, nre
N=nre.load_neurochat()
f=[x for x in nre.files() if x.endswith("results of HD analysis.xlsx")][0]
H=pd.read_excel(io.BytesIO(nre.raw(f)),sheet_name="Sheet1",index_col=0).dropna(subset=["muHD"])
rk=lambda i:(str(i)[:6],*map(int,re.search(r"_t(\d+)_c(\d+)",str(i)).groups()))
nk=lambda k:(k[1][:6],int(k[1].split("_")[-2]),int(k[1].split("_c")[-1]))
print(len(H), "dup keys", [i for i in H.index if sum(rk(j)==rk(i) for j in H.index)>1])
m=0
for k,n in N.items():
    if k[0]!='Rat_1_11': continue
    for i in H.index:
        if rk(i)==nk(k):
            m+=1
            if abs(H.loc[i,'muHD']-n['mean'])>.01: print(i,k[1],n['file'].split('/1 - HD cells/')[-1],H.loc[i,'muHD'],n['mean'],H.loc[i,'peakHD'],n['all'].argmax()*5,round(H.loc[i,'peakRate'],2),round(n['all'].max(),2))
print(m, [k[1] for k in N if k[0]=='Rat_1_11' and not any(rk(i)==nk(k) for i in H.index)])
E
time executed/jankowski-2014/.venv/bin/python $TMPDIR/p/m.py
```

```
70 dup keys ['052413_da_t6_c1', '052413_lig_t6_c1', '061713_da_t1_c1', '061713_lig_t1_c1']
061713_lig_t1_c1 061713_dark_1_c1 1/chosen/Dark/061713_dark_tet_1_cell_1.pdf 249.9687 231.7285 320 340 7.32 7.04
061713_da_t1_c1 061713_light_1_c1 1/chosen/Light/061713_light_tet_1_cell_1.pdf 231.7285 249.9687 340 320 7.05 7.3
052413_lig_t6_c1 052413_dark_6_c1 2/chosen/Dark/052413_dark_tet_6_cell_1.ps 240.6537 182.977 336 355 47.86 54.06
052413_da_t6_c1 052413_light_6_c1 2/chosen/Light/052413_light_tet_6_cell_1.pdf 182.977 240.6537 354 335 53.27 48.3
66 ['031713_1_1_c4', '010413_square_2_c1']

real	0m3.683s
user	0m2.812s
sys	0m1.199s
```

**Agent**

The apparent mismatches came from my own matching, which paired two dark rows with light sessions of the same day. I'll add the condition to the key. Now the prose, README and record.

**Agent calls Bash**

```bash
cat > $TMPDIR/p/edit2.py <<'E'
import json
p='entries/jankowski-2014/reproduce_jankowski_2014.ipynb'
n=json.load(open(p)); C={c['id']:c for c in n['cells']}
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a[:60],s.count(a)); C[i]['source']=s.replace(a,b).splitlines(keepends=True)
def cut(i,a,b,new):
    s=''.join(C[i]['source']); x=s.index(a); y=s.index(b,x)+len(b); C[i]['source']=(s[:x]+new+s[y:]).splitlines(keepends=True)

rep('c012','row_key = lambda i: (str(i)[:6], *map(int, re.search(r"_t(\\d+)_c(\\d+)", str(i)).groups()))','row_key = lambda i: (str(i)[:6], "_da" in str(i).lower(), *map(int, re.search(r"_t(\\d+)_c(\\d+)", str(i)).groups()))')
rep('c012','rep_key = lambda k: (k[1][:6], int(','rep_key = lambda k: (k[1][:6], "_da" in k[1], int(')
rep('c012','|table - printed| max {np.abs(v[:, 0] - v[:, 3]).max():.2f};','equal to the printed value in {(np.abs(v[:, 0] - v[:, 3]) < .01).sum()};')
rep('c014b','# The misfiled plot (Figure 1A cell 12) as deposited, and the curves of the two units over it\n','# The misfiled plot (Figure 1A cell 12) as deposited, and the curves of the two units over it. The plot itself prints\n# "7770/7770 spks used" and a peak of 19.82 Hz.\n')

rep('c004','sampled with no spikes. This rests on movement direction.','''sampled with no spikes. This rests on movement direction. The walls of the arena are not in the reports, so the explored
share takes the arena from the span of the path, and a strip that the rat never entered would not count as missed. In 4 of
the 2394 circle sessions, and in no square one, the narrower span is more than 5 cm under the median, so such a strip is rare.
The path spans about 87 of the circle's 96 cm; against the whole area of the arena the visited pixels are 89% in the median.''')
rep('c029','''How to subtract two angles is not said in the paper, and the claims file leaves it open: (a) degrees as they
stand, (b)''','''How to subtract two angles is not said in the paper, and the claims file leaves it open: (a) degrees as they
stand, "as a t-test for means is written", (b)''')
rep('c029','as an assumption. It is the standard','as an assumption. A strict reading of the protocol, which judges absence on the paper\'s test as written, would take (a) and give\nreproduced. (b) is preferred because it is the standard')
rep('c054','Reading (b) of the claims file, the short way\nround, decides, as an assumption; reading (a), degrees as they stand, is shown beside it.','''Reading (b) of the claims file, the short way
round, decides, as an assumption. The claims file calls reading (a), degrees as they stand, "the test as written", so a strict
reading of the protocol's rule for absence would take (a) and give reproduced. It is shown beside (b).''')
cut('c031','The peak direction turns by 13.0','12.4 and 15.0 degrees.','''The peak direction turns by 13.0 and back by
13.5 degrees. Light 1 and light 2 do not differ (2.2 degrees in the mean), and peak rates do not change.

What is significant after correction is the turn back, from dark to light 2. For the peak direction its corrected p is
0.001 (5 tests) or 0.004 (15 tests), the smallest of all. For mean head direction it is 0.033 or 0.10. The turn into the dark
is not significant after correction by any measure: for the peak direction the corrected p is 0.052 or 0.16, for the mean 0.13 or 0.39
(uncorrected 0.010 and 0.026). An exact sign-flip test of the turn back of the peak gives p = 0.0039, 0.02
after correction for 5 tests and 0.06 for 15. Without the cell that changes most (70 degrees) the mean turns are
12.4 and 15.0 degrees.''')
cut('c031','This probably explains the paper\'s result. The\nturn','in the dark.','''This probably explains the paper's result.

The turn of 18 degrees is about a quarter of the width of the tuning, 67 to 74 degrees at half height on average in the three sessions.
In the dark the peak stays above twice the predicted rate in all 10 cells (lowest 2.14), and the mean vector length is 0.62 on average
against 0.59 and 0.60 in the light. One cell, Rat_1_11/7, is much less directional in the dark (vector length 0.18 against 0.48 and
0.49, two lobes), so its turn of 70 degrees in the mean is poorly defined; its peak turns by 25.''')
rep('c044','The peak of the smoothed curve also gives 19 of 22.','''The peak of the smoothed curve also gives 19 of 22.
One of the 101 sessions, of Rat_3_6/7, has less than 90% of the arena explored (0.858; next cell but one); without it the numbers are the same.''')
rep('c076','a positive index picks 162 units, most with few spikes,\nas an index above 0 is common in flat autocorrelograms, and','''a positive index picks 162 units, 70% of them with
fewer than 70 counts at the peak of the autocorrelogram (47% of the other units), where an index above 0 can come from noise as it does in flat autocorrelograms, and''')
rep('c079','its first light session (highest 1.33) or any other (highest 1.36), smoothed or not.','''its first light session (highest 1.33) or in any of the 114 (highest 1.36). Without smoothing none has either (highest 1.62 and
1.77).''')
rep('c083','directions turn by 18 degrees in the dark and back (corrected p 0.001 to 0.004); p 0.129 with angles as they stand','peak direction turns back by 13.5 degrees from dark to light 2 (corrected p 0.001 for 5 tests, 0.004 for 15); smallest corrected p 0.129 with angles as they stand')
rep('c083','- Angles are subtracted the short way round the circle. The paper does not say how it did it; its result is\n  that of angles as they stand, or of linear means.','''- Angles are subtracted the short way round the circle. The paper does not say how it did it; its result is
  that of angles as they stand, which is the t-test as written, or of linear means.''')
rep('c083','highest 1.33 | yes |','highest 1.33 (1.62 without smoothing) | yes |')
rep('c083','- There are no spike times, tracker data','- Five files named as polar plots of HD cell 6 of Rat_1_11 hold firing maps.\n- There are no spike times, tracker data')
open(p,'w').write(json.dumps(n,indent=1,ensure_ascii=False)+"\n")

p='entries/jankowski-2014/README.md'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,a[:60]; s=s.replace(a,b)
r('directions turn by 18 degrees in the dark and back (corrected p 0.001 to 0.004); p = 0.129 with angles as they stand','peak direction turns back by 13.5 degrees from dark to light 2 (corrected p 0.001 for 5 tests, 0.004 for 15); smallest corrected p 0.129 with angles as they stand')
r('highest 1.33 |','highest 1.33 (1.62 without smoothing) |')
r('''The outcomes take the short way round the circle. With angles as they
stand, a few cells that cross 0/360 hide the differences, and both claims would be reproduced.''','''The outcomes take the short way round the circle. With angles as they
stand, which is the t-test as written, both claims would be reproduced. With circular means that comes from a few cells
that cross 0/360 and hide the differences. With the mean directions the authors' software printed no mean
crosses; those are linear means of the angles, which do not follow the direction of a cell.

In the light and dark test only the turn back into the light is significant after correction. Mean head direction turns by
18 degrees into the dark, which is not (corrected p 0.13 for 5 tests).''')
r('''1% of the peak, at least 90% of the arena was explored in all but 3 of 2691 sessions, and the arena of each session is taken from the area the rat visited. Dryad gives MD5 sums
for its two files, and both files match.''','''1% of the peak, and at least 90% of the arena was explored in all but 3 of 2691 sessions. The arena is taken from the
extent of the path itself, as its walls are not in the reports, so an edge the rat never visited could go unnoticed; in 4
sessions the path is more than 5 cm narrower than usual. Dryad gives MD5 sums for its two files, and both files match.''')
r('It takes about five minutes, most of it reading the reports.','It took three to six minutes in our runs, about 70% of it reading the reports.')
open(p,'w').write(s)
E
python3 $TMPDIR/p/edit2.py && (python tools/entry.py run entries/jankowski-2014 2>&1 | tail -3) & 
grep -n "finding 2\|agrees" schemas/attempt.schema.json | head; sed -n 440,508p schemas/attempt.schema.json; wait; python3 $TMPDIR/p/show.py | sed -n '1,45p'; date -u
```

```
318:            "description": "A change of outcome found after the last verification round, held until a further round agrees with it.",
433:                "agrees"
439:                "agrees": {
474:                "agrees"
482:                "agrees": {
                  "type": "boolean"
                },
                "reason": {
                  "description": "The verifier's reason, in its own words.",
                  "type": "string"
                },
                "response": {
                  "description": "What the author changed or replied, kept apart from the verifier's reason.",
                  "type": "string"
                },
                "outcome": {
                  "description": "The outcome the verifier would give.",
                  "enum": [
                    "reproduced",
                    "partially_reproduced",
[... 102 more lines not kept]
```

**Agent**

Every table mean now equals the printed one, so the finding holds, and the prose matches the new numbers. Next is the record: notes, findings, and the round 2 verification.

**Agent calls Bash**

```bash
cat > $TMPDIR/p/rec.py <<'E'
import yaml
p='attempts/jankowski-2014-01.yaml'; d=yaml.safe_load(open(p).read())
O={o['claim']:o for o in d['outcomes']}
def nr(c,a,b):
    s=O[c]['notes']; assert s.count(a)==1,(c,a); O[c]['notes']=s.replace(a,b)
def dv(c,start,new):
    L=O[c]['deviations']; i=[k for k,x in enumerate(L) if x.startswith(start)]; assert len(i)==1,(c,start); L[i[0]]=new
nr('fig1-light-dark',"mean head direction turns by 18.2 degrees in the dark (9 of 10 cells the same way) and back by 20.3 in light 2, and peak direction by 13.0 and 13.5. The smallest corrected p is 0.001 (5 tests) or 0.004 (15). By an exact sign-flip test it is 0.02 or 0.06.",
"mean head direction turns by 18.2 degrees in the dark (9 of 10 cells the same way) and back by 20.3 in light 2, and peak direction by 13.0 and 13.5. Only the turn back, dark to light 2, is significant after correction. For the peak direction its corrected p is 0.001 (5 tests) or 0.004 (15), the smallest of all; for the mean it is 0.033 or 0.10. For the turn into the dark they are 0.052 or 0.16 (peak) and 0.13 or 0.39 (mean). By an exact sign-flip test the turn back of the peak has 0.02 or 0.06.")
nr('fig1-light-dark',"Peak rate changes by 2.9 Hz","In the dark all 10 peaks stay above twice the predicted rate, but one cell, Rat_1_11 HD cell 7, falls to a vector length of 0.18. Peak rate changes by 2.9 Hz")
for c,q in (('fig1-light-dark','as a t-test for means is written'),('cw-ccw-mean-direction','the test as written')):
    dv(c,'The protocol judges',f'The protocol judges a claim of absence on the paper\'s test as written, and the claims file calls reading (a), degrees as they stand, "{q}". A strict reading would therefore give reproduced. Reading (b) is kept because the claims file lists the treatment of angles as open, and a difference of -345 degrees for a turn of 15 is an artefact. Without the cells that cross 0/360 the test as it stands is significant too.')
nr('fig1a-peak-rates',"19.86 Hz)","19.86 Hz; the plot itself prints 19.82)")
nr('no-remapping-across-days',"Question for the authors","One session of Rat_3_6 HD cell 7 has 85.8% of the arena explored, under the paper's 90%; without it the numbers are the same. Question for the authors")
nr('theta-skipping-prevalence',"and the rule of Brandon","many of them with few counts in the autocorrelogram (70% under 70 at its peak, 47% in the other units), and the rule of Brandon")
nr('fig3a-skipping-cells-no-hd',"in any session (highest 1.36).","in any of 114 sessions (highest 1.36). Without smoothing the highest are 1.62 and 1.77.")
F=d['findings']
def fr(i,a,b):
    s=F[i]['statement']; assert s.count(a)==1,(i,a); F[i]['statement']=s.replace(a,b)
fr(1,"the 7770 spikes printed on it are that session's count.","the 7770 spikes printed on it are that session's count, as the bitmap in the cell after shows.")
fr(1,"The other 78 polar plots show their folder's session.","The other 86 polar plots show their own session (78 against their folder's session, 8 named by day against that day's); five more files with the name are not polar plots.")
fr(6,"follow the linear mean of the angles","follow the linear mean of the angles (the tables hold the printed values)")
fr(6,"in 24 of 78 HD cell sessions","in 24 of 78 HD cell sessions in the reports and 21 of 72 in the tables beside them")
i=next(k for k,x in enumerate(F) if x['statement'].startswith("The paper's t-tests appear"))
fr(i,"preferred directions turn by about 18 degrees in the dark and back in the light, and clockwise","peak directions turn back by 13.5 degrees from dark to light 2 (significant after correction), and clockwise")
fr(i,"With degrees as they stand, a few cells that cross 0/360 hide both.","With degrees as they stand neither is significant. With circular means that is because a few cells cross 0/360; the means printed by the authors' software do not cross, but they are linear means.")
F.append(dict(kind='metadata_error',about='data',severity='minor',statement='Five files in the chosen folders of Rat_1_11 HD cell 6 are named polar plot (polar plot R11 44 baseline, dark, light1, light2 and square .bmp) but hold firing maps. The images show it, and the polar plots of the same sessions lie beside them as polar plot HD 44.',notebook='reproduce_jankowski_2014.ipynb',output='finding-maps-named-polar'))

ang=("I still prefer the short way round. A difference of -345 degrees for a 15 degree turn is an artefact, and removing the wrapping cells makes the as-written test significant too. ")
R=[
('fig1a-hd-cells','The bound of 2 is read from the figure; the lowest labelled cell is at 2.01. The assumption is stated and reasonable.','No change.'),
('fig1a-peak-rates','Both the 5-bin average and the choice for cell 12 are named; without that choice it is 16 of 17. The assumption is stated and reasonable.','No change of outcome. The note gives the rate printed on the plot, 19.82 Hz.'),
('hd-cell-prevalence','The dependence on bound and smoothing is given. The single lobe is tested, 39 of 39. Separate clusters would give 64 of 598, outside tolerance.','No change.'),
('theta-skipping-prevalence','It rests on labels only, and the note says so. The conclusion says "a positive index picks 162 units, most with few spikes", but no spike counts are printed for those units.','The counts are printed and do not support the sentence as it stood. The 162 units have a median of 950 spikes. What is low in them is the autocorrelogram, with fewer than 70 counts at its peak in 70% of them against 47% of the others. The conclusion now says this.'),
('other-cell-classes','Weak on the sixth count. 3 of 8 readings pass.','No change; the notes already call it weak support.'),
('units-recorded','Blocked. The archive README is printed and supports the block.','No change.'),
('fig1c-recording-sites','Blocked. The archive README is printed and supports the block.','No change.'),
('fig1-light-dark','The claims file calls reading (a), degrees as they stand, "as a t-test for means is written". The record should say this, because a strict reading of "judged on the paper\'s test" would give reproduced. '+ang+'The README and Summary attach p values of the peak direction from dark to light 2, a turn of 13.5 degrees, to the 18 degree turn of the mean. The 18 degree turn into the dark is not significant after correction, and the turn back is significant only with the 5-test family. The outcome stands, because the peak direction is significant under both families. No tuning width is printed, nor any directionality measure for the ten dark sessions.','The record, the notebook and the README now name the measure and comparison of each p value, and say that only the turn back is significant after correction. A new cell prints the corrected p of every measure. It also prints vector length, width at half height, peak over prediction and number of lobes of the ten cells in the three sessions. The sentence that the cells stay directional in the dark is corrected, as one cell (Rat_1_11 HD cell 7) falls to a vector length of 0.18. The record says how the claims file words reading (a) and that a strict reading would give reproduced.'),
('fig2-arena-shape','The assumption is stated and reasonable.','No change.'),
('fig2ad-example-peak-rates',"The uncertain match of panel D is stated. The deposit's own plots print 41.33, 48.50, 45.94 and 39.98 Hz. Whether panel D comes from the deposited sessions stays open.",'No change. The notes and the finding on Figure 2D say that this is open.'),
('stable-across-days-counts','Not marked assumed. The use of a partial outcome is recorded as a deviation, which is enough.','No change.'),
('no-remapping-across-days','The choice of reading (b) is argued. One across-days session is under 90% explored (0.858); the conclusion does not mention it.','The conclusion and the notes name the session (Rat_3_6 HD cell 7, 2012-07-09). The test is run without it and gives the same numbers, 19 of 22 cells and p = 0.39.'),
('fig1d-sixteen-day-cell','The assumption is stated and reasonable.','No change.'),
('fig2cf-first-minute','Movement direction is a proxy, and this is stated.','No change.'),
('cw-ccw-separation-half','The bound decides the outcome, and this is stated. It depends on a bound the paper does not give.','No change.'),
('cw-ccw-mean-direction','The claims file calls reading (a), degrees as they stand, "the test as written". The record should say this, because a strict reading of "judged on the paper\'s test" would give reproduced. '+ang+'The README says a few cells that cross 0/360 hide the differences; this holds for circular means. With the authors\' printed means no cell wraps, and the null result comes from the linear mean.','The deviation and the notebook now say how the claims file words reading (a) and that a strict reading would give reproduced. The README and the finding on angles separate circular means from printed means.'),
('fig2be-no-spatial-modulation','Weak. The bound is shown not to separate place coding from sparse firing. 8 cells fail in the whole-session map against about 4 simulated, at the edge of the simulated range. This is neither evidence for place coding nor a clear failure of the paper.','No change; the notes and the conclusion say that this is not evidence of place coding and that the bound is assumed.'),
('fig3-theta-skipping-cells','I agree. TS > 0 as a weak test is resolved, as 64 to 69% of flat autocorrelograms pass.','No change.'),
('theta-skipping-index','I agree with the outcome. The 10 ms bins are stated and cannot be changed.','No change.'),
('theta-skipping-frequencies','I agree with the outcome. The 10 ms bins are stated and cannot be changed.','No change.'),
('fig3a-skipping-cells-no-hd','The assumption is stated and reasonable. "Smoothed or not" is overstated, as the unsmoothed ratio is given only for the first light session (highest 1.62).','The ratio without smoothing is now printed for all 114 sessions. None is above 2 (highest 1.77), and the conclusion gives the number.'),
('skipping-cells-only-in-nre','Blocked. The archive README is printed and supports the block.','No change.')]
assert [r[0] for r in R]==[o['claim'] for o in d['outcomes']]
d['verifications'].append(dict(date='2026-12-27',kind='agent',by=d['verifications'][0]['by'],
 reviewed="Round 2. The full executed notebook with its conclusions and summary, the helper module, the README, the claims file and the attempt record, as committed in 0baef886. Points on no single claim were answered in the entry. The muHD columns of the tables are compared with the printed means (equal in all rows). The polar plots that the loader leaves out are named, with the reason, and checked. The README says that the arena is taken from the path, and the notebook gives the path's span against the arena's size. The run time is printed.",
 results=[dict(claim=c,agrees=True,outcome=O[c]['outcome'],reason=a,response=b) for c,a,b in R],
 findings=[
 dict(finding=1,agrees=True,reason='Shown. Units 151 and 178 of Rat_1_11 hold the same four sessions, with "identical contents: True" and 4 recordings filed twice. "Identical" means equal session names, tuning-curve sums and autocorrelogram sums, not a byte comparison, but that is convincing. Critical is right, as this is the definition\'s own example. The practical effect is small, one low-firing unit in 483.',response='Severity kept.'),
 dict(finding=2,agrees=True,reason="Shown. The plot differs from its folder's session by 0.101 and from HD cell 2's session 101612_1_7_c1 by 0.0054. The finding should also cite the cell with the image, since the cell that is cited takes the 7770 from the table. \"The other 78\" needs a qualification, as the loader silently leaves out some plots. Critical is right. The plot is filed under the wrong unit and names no unit or session, and the mismatch appears only when its count or curve is compared with another file. Only this derived plot is affected.",response="Severity kept. The cell with the image carries the finding's tag too. The eight plots left out that are named by day were checked, and each shows the session of its day. The other five are firing maps with the name of a polar plot, which is now the last finding.")]))
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
E
python3 $TMPDIR/p/rec.py && time python tools/entry.py all entries/jankowski-2014 2>&1 | tail -15
grep -n "—\|–\|\brather\b" attempts/jankowski-2014-01.yaml entries/jankowski-2014/README.md entries/jankowski-2014/nre.py entries/jankowski-2014/*.ipynb | cut -c1-200
git diff attempts | grep '^-' | grep -v '^---' | wc -l; git status --short | grep -v '^??'; git status --short entries attempts questions; python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/jankowski-2014-01.yaml'))
from collections import Counter
print(Counter(o['outcome'] for o in d['outcomes']),len(d['findings']), any('proposed' in o for o in d['outcomes']))
E
```

```
0 error(s)
pass  reproduce_jankowski_2014.ipynb  (364 s, reused)
reused the executed copies of 2026-12-27 03:38 UTC: nothing the run reads has changed since (hash e954567ed22b). Nothing was executed and no environment was built; --fresh runs it again.

real	0m12.096s
user	0m11.801s
sys	0m0.294s
31
 M attempts/jankowski-2014-01.yaml
 M entries/jankowski-2014/README.md
 M entries/jankowski-2014/nre.py
 M entries/jankowski-2014/reproduce_jankowski_2014.ipynb
 M attempts/jankowski-2014-01.yaml
 M entries/jankowski-2014/README.md
 M entries/jankowski-2014/nre.py
 M entries/jankowski-2014/reproduce_jankowski_2014.ipynb
Counter({'reproduced': 11, 'not_reproduced': 4, 'partially_reproduced': 4, 'blocked': 3}) 21 False
```

**Agent**

The round 2 revision is done. The verifier agreed with all 22 outcomes, so none changed and I proposed no changes. The record stands at 11 claims reproduced, 4 partially reproduced, 4 not reproduced and 3 blocked. `python tools/entry.py all entries/jankowski-2014` gives 0 errors, and the notebook ran cleanly in 364 s. Nothing is committed.

**Corrected, because the numbers did not support the text**
- **`fig1-light-dark`:** each p value is now tied to its measure and comparison.
  - Only the turn back from dark to light 2 survives correction. For peak direction it is 13.5°, with corrected p = 0.001 for 5 tests or 0.004 for 15.
  - The 18° turn into the dark is not significant after correction.
  - The claim that the cells stay directional in the dark was too strong: one of the ten, Rat_1_11 HD cell 7, loses most of its tuning.
- **`theta-skipping-prevalence`:** "most with few spikes" was wrong. Units with a positive index have a median of 950 spikes; it is their autocorrelogram counts that are low.
- **Angle treatment (`fig1-light-dark`, `cw-ccw-mean-direction`):** the record now says that a strict reading of the test as written would give reproduced for both claims, and why I kept the short way round. The README now separates circular means from the authors' printed linear means.

**Added**
- **Tuning in the dark:** width and directionality for the ten light/dark cells in all three sessions.
- **Authors' tables:** their mean head directions (the muHD columns) equal the printed linear means in every row compared.
- **`fig3a-skipping-cells-no-hd`:** unsmoothed ratios for all 114 sessions; the highest is 1.77, still under 2.
- **Across-days test:** a re-run without the one under-explored session gives the same result.
- **Smaller points:** the README now has the caveat on how the arena is inferred, and the measured run time.

**Findings**
- The verifier agreed with both `critical` ratings, so I kept them.
- The 13 polar plots the loader skipped are now accounted for: eight show the right session, and five are firing maps misnamed as polar plots. Those five are a new minor finding, number 21.

**Not done**
- There is no question for a reader, because the verifier found no place where the claims file misreads the paper.
- Some points only the paper's authors can settle: how they subtracted angles, their bounds for a separation angle and for spatial modulation, and where Figure 2D's sessions come from.

## End of run

31 turns, 17 minutes, $2.66 at API prices, result: success.
