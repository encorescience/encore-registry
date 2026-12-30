# lahijanian-2024 · author-revise-2 · run 52743368758

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/lahijanian-2024/verifier-2-report.md; ls -R entries/lahijanian-2024 paper questions transcripts/lahijanian-2024 | head -80; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0481042d-6325-4453-a4c7-a633816b9a76/tool-results/b94jc5ry0.txt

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
Wed Dec 30 11:54:57 UTC 2026
**Verifier report, round 2: doi:10.1038/s41598-024-63727-z on OpenNeuro ds005048 v1.0.1**

Counted from the claims file and the attempt record, there are 27 claims and 27 outcomes: 18 reproduced, 7 partially reproduced and 2 not reproduced. Bracketed numbers are notebook cell indices, counted from 0.

## 1. Outcomes and assumptions

**I agree with all 27 stated outcomes.** Each matches the printed main reading and the claims file's rule. The outcome and assumption flags also agree across the attempt record, the summary [120] and the README table.

**Outcomes without `assumed` (10).** This is right for all ten. Every claims-file reading that was run gives the same outcome in [18], [21], [24], [27], [37], [40], [46], [55], [69] and [100].

**Outcomes with `assumed: true` (17).** Each assumption is stated under `deviations`, and each is reasonable:

| Assumption | Comment |
|---|---|
| Passband ±0.5 Hz, order 2, one pass | Follows the claims file. The narrower band fits most printed statistics better [117], and the summary says so. |
| Deposited signals, no dipole rejection | Follows the last sentence of O1. See the note below. |
| ES per trial, 20 s segments | Supported by the Methods wording. |
| IC selection, kernel, atlas, network map | Choices of the claims file, stated as such. |
| Trials in Figure 4b, window stamp, AD grouping | Supported by the legend and the figure layout. |
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 230,480p docs/protocol.md
```

```
unless an earlier one matches the claims file's description better. Say
   why in the notebook's header. If versions differ in content the analysis
   uses, show the difference. When the version you pin is not the newest
   published one, look for each problem you find in the data in the newest
   version too, and record which versions have it (step 5, `findings`): a
   problem that a later version fixed matters for the paper, and no longer
   for someone who takes the dataset today.
4. Decide what comes from outside the dataset. Data from elsewhere may be
   used only when the claims file says the paper relies on it, it is public,
   and it is pinned: a DOI, or a repository at a commit. Record each under
   `inputs` in the attempt. A claim whose outside input is not public is
   blocked with `data_missing`, and its notes say where you looked.

   The registry judges the dataset, so claims that use outside data are
   kept apart:
   - Each claim says what its test uses: `data: dataset` (the default),
     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
     `with_inputs` and `elsewhere` claims are counted apart, each group on
     its own; the others count towards what is said about the dataset.
   - `with_labels` is for outside sources that only name or map codes the
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 480,819p docs/protocol.md
```

````
4. **Summary.** A table of all claims and outcomes, how the analysis differs
   from the paper's, and what was found about the dataset.

### 4. Lock, check and run

```bash
python tools/entry.py lock entries/<name>
python tools/entry.py all  entries/<name>    # check, then run from a clean environment
```

`lock` pins every package, with its hashes, for the entry's Python version, and records that version as
`python` in entry.yaml (the registry's current one for a new entry). Commit notebooks without outputs. Read the executed copy in
`executed/<name>/` and confirm the conclusions still match the numbers: counts
near a threshold can move when a random split changes.

`run` keeps a stamp of what it ran from beside the executed copies in
`executed/<name>/`. When nothing it reads has changed since (the entry's files,
which name its Python and its datasets' versions), `run` and `all` reuse those
copies, say so, and execute nothing; `--fresh` executes all the same. A run of
yours starts with the executed copies of the entry as it is, when a run of it
[... 320 more lines not kept]
````

**Agent calls Bash**

```bash
cat entries/lahijanian-2024/README.md entries/lahijanian-2024/entry.yaml; ls attempts claims registry 2>/dev/null | grep -i lahij; git ls-files | grep -i lahij; cat questions/lahijanian-2024.yaml; nproc; free -g
```

```
# Lahijanian, Aghajan & Vahabi (2024) from OpenNeuro ds005048

Tests the findings of [Lahijanian et al. (2024)](https://doi.org/10.1038/s41598-024-63727-z) on
[OPENNEURO:ds005048](https://openneuro.org/datasets/ds005048/versions/1.0.1), snapshot 1.0.1: EEG of 35
elderly participants (33 in the paper) during trials of a 40 Hz sound. All 27 claims were tested:
18 reproduced, 7 in part, 2 not.

| Claim | Outcome |
|---|---|
| Power at 40 Hz rises significantly during the stimulus, where the spectrum averaged over participants, channels and trials has a peak at 40 Hz that shows the population's response (`fig1a-psd-peak-40hz`) | Reproduced |
| During the stimulus, entrainment is highest over frontal, parietal and occipital channels, with F3, Fz, F4, P3, Pz, P4, O1 and O2 showing the highest entrainment scores (`fig1b-topography`) | Reproduced |
| The entrainment response is weaker in temporal channels than in the frontal, parietal and occipital channels, although the stimulus is auditory (`discussion-temporal-lower`) | Reproduced |
| The entrainment score at Fz is significantly higher during the stimulus than at rest (`fig1c-es-fz-stimulus-vs-rest`) | Reproduced |
| Participants differ in how strongly they respond to the stimulus; not all show notable entrainment (`fig1c-es-variability`) | Reproduced* |
| At rest, the 40 Hz phase locking value is significantly higher among frontal-to-parietal (F2P) sites than among parietal (P2P) or frontal (F2F) sites (`fig2b-rest-f2p-highest`) | Reproduced |
| The 40 Hz phase locking value of F2P sites rises significantly from rest to stimulus (`fig2b-f2p-increase`) | Reproduced |
| The 40 Hz phase locking value of P2P sites rises significantly from rest to stimulus (`fig2b-p2p-increase`) | Not reproduced* |
| The 40 Hz phase locking value of F2F sites does not rise significantly from rest to stimulus (`fig2b-f2f-no-increase`) | Reproduced |
| The rise in 40 Hz phase locking from rest to stimulus is largest for F2P sites, followed by 
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/lahijanian-2024-01.yaml
```

```
<persisted-output>
Output too large (48.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0481042d-6325-4453-a4c7-a633816b9a76/tool-results/bnlkexd5i.txt

Preview (first 2KB):
schema_version: 3
id: lahijanian-2024-01
datasets:
- archive: openneuro
  id: ds005048
  version: 1.0.1
  doi: 10.18112/openneuro.ds005048.v1.0.1
  relation: primary
paper: doi:10.1038/s41598-024-63727-z
date: 2026-12-30
entry: lahijanian-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
ls executed/lahijanian-2024 executed/lahijanian-2024/* ; python3 - <<'E'
import json
nb=json.load(open('entries/lahijanian-2024/reproduce_lahijanian_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    if i in (4,5,6,7,8,9,10,11,12,13,30,33,35,42,43,44,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,75,76,77,88,89,90,91,94,95,97,101,103,105,106,107,108,109,113,114,115,116,117,118,119,120):
        print('=====',i,c['cell_type'],c.get('id'),c['metadata'].get('tags'));print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (49.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0481042d-6325-4453-a4c7-a633816b9a76/tool-results/bl17w3iji.txt

Preview (first 2KB):
executed/lahijanian-2024/reproduce_lahijanian_2024.ipynb
executed/lahijanian-2024/result.json

executed/lahijanian-2024:
reproduce_lahijanian_2024.ipynb
result.json
===== 4 code c004 ['sanity']
# Deposited more than once? Files with equal checksums, and correlation at equal times between recordings.
ids = [files[g.eeg_path(s, "eeg.fdt")]["id"] for s in g.SUBJECTS]
print("distinct .fdt checksums:", len(set(ids)), "of", len(ids))
n = min(r["x"].shape[1] for r in recs)
worst = 0
for c in ("Fz", "O1", "T7"):
    z = stats.zscore(np.array([r["x"][r["labels"].index(c), :n] for r in recs], float), axis=1)
    corr = z @ z.T / n
    np.fill_diagonal(corr, 0)
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,330p attempts/lahijanian-2024-01.yaml
```

```
power in dB.
- claim: fig1b-topography
  outcome: reproduced
  notebook: reproduce_lahijanian_2024.ipynb
  output: claim:fig1b-topography
  notes: 'The eight named channels have a mean ES of 2.80 against 1.67 for the other eleven, so reading
    (a) holds, under every reading of the method. Reading (b) does not: P8 ranks third and P3 is not among
    the top nine. The claims file notes that P8 is also high in the published map.'
  deviations:
  - The spectrum estimator is not given in the paper. 20 s segments (O2 a) and whole intervals (O2 b)
    with a Hann taper, linear power, were run, with dB as a variant.
- claim: discussion-temporal-lower
  outcome: reproduced
  notebook: reproduce_lahijanian_2024.ipynb
  output: claim:discussion-temporal-lower
  notes: T7 and T8 have a mean ES of 0.78, and T7, T8, P7 and P8 of 1.67, below the frontal (2.74), parietal
    (2.55) and occipital (3.28) means. Every reading agrees.
  deviations:
  - The spectrum estimator is not given in the paper. 20 s segments (O2 a) and whole intervals (O2 b)
    with a Hann taper, linear power, were run, with dB as a variant.
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p attempts/lahijanian-2024-01.yaml | head -c 29000
```

```
- claim: fig4a-f2p-highest-throughout
  outcome: reproduced
  assumed: true
  notebook: reproduce_lahijanian_2024.ipynb
  output: claim:fig4a-f2p-highest-throughout
  notes: F2P is above both other sets in all 1701 windows from the first onset to the end of the sixth
    trial, by at least 0.014. Under four of the ten readings it is not in 1 to 21 windows (at least 98.8%
    remain), among them the narrower band. Question for the authors. Did the 40 Hz filter pass 39.5 to
    40.5 Hz or 39.75 to 40.25 Hz, and was it run once or forward and backward?
  deviations:
  - Passband. The Methods give a filter "with a bandwidth of 0.5 Hz (on both sides) of the type of a second-order
    Butterworth filter"; the Results and the Figure 2c legend give bins of 0.5 Hz width. Assumed is 0.5
    Hz on each side, a design of order 2 run once forward (O4 a.i, w1), because the Methods come first
    and speak of a near-linear phase response.
  - Signals. The Methods end the preprocessing with "rejecting bad dipoles (sources) for further cleaning
    the data", but the deposited signals still hold every IC. Assumed is that they are used as deposited
    (O1 of the claims file); the rejection (residual variance below 15%, dipole inside the brain) is run
    as the other reading.
- claim: fig4a-no-cumulative-effect
  outcome: reproduced
[... 437 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,1500p attempts/lahijanian-2024-01.yaml | tail -c +29001
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open('executed/lahijanian-2024/reproduce_lahijanian_2024.ipynb'))
for i in map(int,sys.argv[1].split(',')):
    c=nb['cells'][i]
    print('=====',i,c['cell_type'],c['metadata'].get('tags'));print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[])); print('--- out');print(t[:6000])
E
python3 $TMPDIR/d.py 5,6,7,8,9,10,11,12,13,14
```

```
===== 5 markdown None
The counts, groups, ages, sampling rate, channels, session types and average reference agree with
the paper and the sidecars. The `.set` files count samples from 1 and `events.tsv` gives seconds, so a
difference of one sample is expected. No recording is deposited twice.

Averaged over recordings, 40 Hz power at Fz follows the stimulus labels best with no shift, so the
events and the signals share a clock for the group. For one recording this needs a response to the
stimulus: the best shift is within 3 s of zero in 19 of 35, and for the 16 listed the clock is not
established by this check. The paper reports that not every participant responds. A cell before the
summary compares the two sets of recordings.

Only 5 s are recorded after the last trial, so reading (b) of O5 (a 20 s rest after the last trial)
does not exist in these data and equals reading (a).

The next cells show the problems found. Each loads what it needs and can be run alone.
===== 6 code ['finding-dipoles-not-rejected']
import gamma40 as g, numpy as np
files = g.listing()
print("README:", g.read(files, "README").decode().split("ICA); ")[1].split(". These")[0].strip()[:90])
heads = g.load_all(files)
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/d.py 44,75,76,77,90,91,96,97,101,104,105,106
```

```
===== 44 markdown None
**Result: not reproduced, resting on an assumption.** With the main reading P2P PLV rises by 0.0098 with t(32) = 1.97, p = 0.057, just short of the threshold (paper 3.53 and 0.0013). The outcome depends on what the paper leaves open. With the deposited signals, three of five filters give a significant rise, and the passband of 0.25 Hz on each side gives t(32) = 3.42, p = 0.0017, close to the paper. After the rejection of bad dipoles no filter does (largest t 1.57). The rise is positive under all ten readings. This is a failure under the filter and signals assumed, not a plain failure of the claim. The rejection leaves 4 to 17 ICs for 19 channels, and removing as many ICs at random gives t between -1.34 and 2.37 over five draws, so the smaller rise after rejection may come from the loss of rank as much as from the sources removed.
===== 75 markdown None
### fig3-sources-overlap-dmn

**Claim.** The sources with the strongest entrainment response are concentrated in the superior and inferior parietal lobes, precuneus, supramarginal, superior frontal and superior temporal regions, which overlap with the default mode network.

Source: Figure 3; Results, Effect of entrainment on default mode network connectivity, paragraph 2.
===== 76 code ['claim:fig3-sources-overlap-dmn']
view = SOURCES[SOURCES.scale == "linear"].drop(columns=["scale", "cleaning"])
print("Mean density in the six named regions over the rest of the cortex, inside the default network over the other networks,")
print("and in each named region over the whole cortex (33 participants)")
print(view.to_string(index=False, float_format="%.2f"))
print("\nrange over all", len(SOURCES), "rows, dB included: six/rest", SOURCES["six/rest"].min().round(2), "to", SOURCES["six/rest"].max().round(2), "; DMN/rest", SOURCES["DMN/rest"].min().round(2), "to", SOURCES["DMN/rest"].max().round(2))
verdicts(SOURCES, 0)
wider = SOURCES[["superior frontal, wide", "six/rest, wide"]]
print("with the orbital and 
[... 246 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/d.py 107,108,109,116,117,118,119,120; cat executed/lahijanian-2024/result.json
```

```
===== 107 markdown None
### fig4b-f2f-separates-ad

**Claim.** The F2F sites show the most separation in 40 Hz phase locking between the AD group and the other two groups (MCI and Normal).

Source: Results, Connectivity over time, paragraph 4; Figure 4b, right, upper panel.
===== 108 code ['claim:fig4b-f2f-separates-ad']
cols = [c for c in SEP if "/" in c]
base = ["cleaning", "filter", "O6", "O7", "O8"]
full = SEP[SEP.window == (-8, 50)].reset_index(drop=True)
print("Samples of 291 (0.2 s apart, -8 to 50 s) with rank-sum p < 0.05, for Normal-AD / MCI-AD / Normal-MCI")
print(full[full.O8 == "17 AD"][base + cols + ["F2F-AD (a)", "F2F-AD (b)"]].drop(columns="O8").to_string(index=False))
print("\nmain, 0 to 40 s only:", SEP[SEP.window == (0, 40)][cols].iloc[0].to_dict())
print("main with 16 Mild AD:", full[full.O8 == "16 Mild AD"][cols].iloc[0].to_dict())
print("about 5% of samples (15) would be expected by chance in each comparison; neighbouring samples are not independent")
for r in "ab":
    print(f"\nreading ({r})", end="")
    verdicts(full.rename(columns={f"F2F-AD ({r})": "outcome"}), 0, "fig4b-f2f-separates-ad" if r == "a" else None)
--- out
Samples of 291 (0.2 s apart, -8 to 50 s) with rank-sum p < 0.05, for Normal-AD / MCI-AD / Normal-MCI
[... 245 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/d.py 94,95,99,100,102,103; python3 - <<'E'
import json
nb=json.load(open('entries/lahijanian-2024/reproduce_lahijanian_2024.ipynb'))
ex=json.load(open('executed/lahijanian-2024/reproduce_lahijanian_2024.ipynb'))
print(len(nb['cells']),len(ex['cells']),[i for i,(a,b) in enumerate(zip(nb['cells'],ex['cells'])) if a['source']!=b['source']])
E
```

```
===== 94 markdown None
**How much the times can tell.** Two references for the next three claims, both with the main reading.
*Chance*: each participant's time course is rotated by a random amount before averaging, which keeps
its noise and removes its tie to the stimulus. *Bootstrap*: the participants are drawn again with
replacement. Each uses 1,000 draws under the claim's seed and under four more. They do not decide an
outcome.
===== 95 code ['timing-references']
def judge(m):
    """The measures and outcomes of the three timing claims for one group mean course (epoch, sets)."""
    on = {r: [g.time_to_maximum(m[:, k], r) for k in (1, 2)] for r in "ab"}
    off = {r: [g.time_to_return(m[:, k], r) for k in (1, 2)] for r in "ab"}
    n = max(int(abs(a - 5) <= 1 + 1e-9) + int(abs(b - 4) <= 1 + 1e-9) for a, b in on.values())
    under = {r: a[0] and b[0] for r, (a, b) in off.items()}
    hit = any(under[r] and abs(off[r][0][2] - 10) <= 1 + 1e-9 and abs(off[r][1][2] - 5) <= 1 + 1e-9 for r in "ab")
    faster = int(on["a"][1] < on["a"][0]) + int(off["a"][1][2] < off["a"][0][2])
    before, after = (T >= -8) & (T <= 0), T > 40
    return {"rise F2P (a)": on["a"][0], "rise P2P (a)": on["a"][1], "rise F2P (b)": on["b"][0], "rise P2P (b)": on["b"][1],
            "return F2P (a)": off["a"][0][2], "return P2P (a)": off["a"][1][2],
            "dip F2P": m[before, 1].mean() - m[after, 1].min(), "dip P2P": m[before, 2].mean() - m[after, 2].min(), "undershoot in both": any(under.values()),
            "onset": ["not", "partial", "reproduced"][n], "offset": "reproduced" if hit else "partial" if any(under.values()) else "not",
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/d.py 0,1,2,3,28,35,71,72,73,74,112,114,115; grep -n -A12 'O1\b' claims/lahijanian-2024.yaml | head -60
```

```
<persisted-output>
Output too large (34.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0481042d-6325-4453-a4c7-a633816b9a76/tool-results/bav93qkpw.txt

Preview (first 2KB):
===== 0 markdown None
# Reproducing Lahijanian et al. (2024) from OpenNeuro ds005048

**Paper.** Lahijanian M, Aghajan H, Vahabi Z (2024). Auditory gamma-band entrainment enhances default
mode network connectivity in dementia patients. *Scientific Reports* 14, 13153.
[doi:10.1038/s41598-024-63727-z](https://doi.org/10.1038/s41598-024-63727-z). The claims file was
written from the full text in PubMed Central (PMC11161471) and the supplement.

**Dataset.** [OPENNEURO:ds005048](https://openneuro.org/datasets/ds005048/versions/1.0.1), snapshot
1.0.1, doi:10.18112/openneuro.ds005048.v1.0.1. The paper cites 1.0.0. The two snapshots hold the
same files with the same checksums, apart from `CHANGES` and `dataset_description.json` (shown
below), so every result here is also a result on 1.0.0. 1.0.1 is pinned because it is the
snapshot this attempt was asked to read and the newest one, and nothing the analysis uses differs.
The data check prints the start of the checksum of each recording read.

**What it holds.** One preprocessed EEG recording for each of the 35 participants (19 channels,
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/lahijanian-2024/gamma40.py; git status --short; date -u
```

```
"""Loading and measures for the 40 Hz auditory entrainment EEG of OpenNeuro ds005048.

Lahijanian, Aghajan & Vahabi (2024), Scientific Reports, doi:10.1038/s41598-024-63727-z.

Each participant has one EEGLAB recording: 19 channels at 250 Hz, already preprocessed, in a .fdt
(float32 samples) and a .set file (MATLAB 7.3: ICA weights, dipoles, history). Files are streamed
into memory from the pinned snapshot; nothing is written to disk.

Where the parameters come from. M and O numbers are those of claims/lahijanian-2024.yaml, whose
header takes the method from the paper (M) and lists the readings of what it leaves open (O).

- Cleaning. `deposited` is the recording as deposited (O1, last sentence). `rejected` subtracts the
  ICs whose dipole has a residual variance of 15% or more or lies outside the brain (O1 reading a;
  Methods, EEG recording and preprocessing, "rejecting bad dipoles (sources) for further cleaning
  the data"). It is run because the deposited signals still hold every IC. "Inside the brain" is
  inside the innermost surface of the head model the files name (standard_vol.mat), or at most 1 mm
  outside it, and for a pair of symmetric dipoles the first is used; both are the defaults of
  EEGLAB's eeg_dipselect.m. That surface leaves out many shallow dipoles 1 to 4 mm outside it, so
  `rejected_rv`, a variant of this module, applies the residual variance alone.
- Normalisation to zero mean and unit variance per channel over the whole recording (M2).
[... 582 more lines not kept]
```

**Agent**

The verifier agreed with all 27 outcomes, so this round covers text corrections and a few added outputs. I'm reading the remaining cells before I edit.

**Agent calls Bash**

```bash
python3 $TMPDIR/d.py 28,33,35,42,43,45,71,72,73,74
```

```
===== 28 markdown None
**Result: reproduced.** ES at Fz is 3.27 in the stimulus and 0.01 at rest, t(32) = 6.39, p = 3.5e-07 (paper 6.95 and 7.2e-08). It is higher in 29 of 33 participants, and every reading gives p < 0.05. The larger stimulus ES under O2 (b), 4.52, comes with its finer stimulus spectrum. O2 (a) uses the same resolution in both conditions.
===== 33 code ['plv-readings']
rows = []
for cleaning, filt in product(g.CLEANINGS, g.FILTERS):
    s, q = plv(cleaning, filt, "stim"), plv(cleaning, filt, "rest")
    row = {"cleaning": cleaning, "filter": filt}
    for k, name in enumerate(g.SETS):
        row[name + " rest"], row[name + " diff"] = q[:, k].mean(), (s - q)[:, k].mean()
        row[name + " t"], row[name + " p"] = paired(s[:, k], q[:, k])
    row["F2P>P2P t"], row["F2P>P2P p"] = paired(q[:, 1], q[:, 2])
    row["F2P>F2F t"], row["F2P>F2F p"] = paired(q[:, 1], q[:, 0])
    rows.append(row)
PLV = pd.DataFrame(rows)
print("Every reading of the 40 Hz PLV, 33 participants. diff, t and p compare stimulus with rest.")
print(PLV[[c for c in PLV if ">" not in c]].to_string(index=False, float_format="%.3g"))
print("\npaper: F2F t = 1.3039, F2P t = 4.8957, P2P t = 3.5254; at rest F2P>P2P t = 8.9443, F2P>F2F t = 5.8607")
s, q = plv(*MAIN, "stim"), plv(*MAIN, "rest")
print("\nmain reading, by session length and with the 95% CI of the difference:")
for k, name in enumerate(g.SETS):
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/d.py 1,2,3,4,79,80,111,112,113,114,115; grep -n 'O1[ .(:]' claims/lahijanian-2024.yaml | head; grep -n -A14 '^#.*O1\b' claims/lahijanian-2024.yaml | head -40
```

```
<persisted-output>
Output too large (33.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0481042d-6325-4453-a4c7-a633816b9a76/tool-results/bt1uras2q.txt

Preview (first 2KB):
===== 1 code None
import os
for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"          # the parallel processes below use one core each
import hashlib
import time
from itertools import product

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import gamma40 as g

pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 400,
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,90p claims/lahijanian-2024.yaml; python3 - <<'E'
import yaml,glob
for f in glob.glob('attempts/*.yaml')[:400]:
    d=yaml.safe_load(open(f))
    v=d.get('verifications') or []
    if len(v)>=2:
        print(f, [k for k in v[1]], v[1].get('reviewed'), v[1].get('findings')); break
E
```

```
# Claims for Lahijanian, Aghajan & Vahabi (2024), Sci. Rep., "Auditory gamma-band entrainment
# enhances default mode network connectivity in dementia patients", doi:10.1038/s41598-024-63727-z,
# on OpenNeuro ds005048.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-30, protocol as stated in docs/protocol.md.
#
# Text read. The full text as served by PubMed Central (PMC11161471, open access JATS), in
# paper/10.1038-s41598-024-63727-z.txt, with Methods, legends and Discussion, and the
# supplement (MOESM1, PDF, Supplementary Tables 1 and 2). No PDF of the paper was supplied, so
# Figures 1 to 4 were read from the image files on the publisher's site. Values said below to be
# read from a figure are approximate and are never used as expected values.
#
# Code read. None. The paper links no analysis code. It names EEGLAB with DIPFIT (Methods, EEG
# recording and preprocessing; Source (dipole) localization), BrainNet Viewer, and "Makoto's
# preprocessing pipeline" (its reference 62), a public wiki page
# (eeglab.ucsd.edu/wiki/Makoto's_preprocessing_pipeline). About the first 200,000 of its 251,513
# characters were consulted, through a page summary, for the values in O1; the page is a living
# document and may differ from the version the authors used.
#
# Seen of the dataset. Its title ("40Hz Auditory Entrainment") and the registry's own archive
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "random_picks" -B3 -A8 <(python3 $TMPDIR/d.py 79,80) | cut -c1-600; python3 $TMPDIR/d.py 81,82,112,113,114,115 | cut -c1-1500 | head -120; ls executed; ls ~/.cache/uv >/dev/null 2>&1 && echo uv; sed -n 1,60p tools/entry.py; (time curl -sS -m 20 -o /dev/null -w '%{http_code}\n' https://openneuro.org/crn/graphql)
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n "def \|environment\|venv\|uv " tools/entry.py | head -60; ls -a executed/lahijanian-2024; ls ~/.cache 2>/dev/null; python3 -c "import h5py,nibabel,scipy,pandas" ; which python3 uv
```

```
3:    python tools/entry.py lock  entries/<name>   # pin the environment
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
25:`run` builds a fresh virtual environment from the lock file and executes each
26:notebook through a Jupyter kernel installed in that environment, in the entry
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
475:def _local_data(code: str, start: int) -> bool:
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e1.py <<'E'
import nbformat
P='entries/lahijanian-2024/reproduce_lahijanian_2024.ipynb'
nb=nbformat.read(P,4); C=nb.cells
def tag(t): return next(c for c in C if t in c.metadata.get('tags',[]))
def rep(c,a,b):
    assert c.source.count(a)==1,(c.source.count(a),a[:70]); c.source=c.source.replace(a,b)
tag('finding-units').source='''import gamma40 as g, numpy as np
files = g.listing()
tables = {s: g.read_tsv(files, g.eeg_path(s, "channels.tsv")) for s in g.SUBJECTS}
for column in ("units", "type"):
    print(f"{column} in the 35 channels.tsv files:", {str(v) for t in tables.values() for v in t[column].unique()}, "(nan is how n/a is read)")
sd = {r["s"]: float(np.median(r["x"].std(1))) for r in g.load_all(files)}
print("median SD over channels, per participant:", {s: round(v, 2) for s, v in sd.items()})
low = sorted(sd, key=sd.get)
print(f"smallest: sub-{low[0]:02d} {sd[low[0]]:.2f}, then sub-{low[1]:02d} {sd[low[1]]:.2f} and sub-{low[2]:02d} {sd[low[2]]:.2f}; largest sub-{low[-1]:02d} {sd[low[-1]]:.2f}; median of the 35 {np.median(list(sd.values())):.2f}")'''
rep(tag('finding-lowpass-45hz'),'print("filters in the eeg.json files:"','print("filters in the 35 eeg.json files:"')
rep(tag('finding-lowpass-45hz'),'for s in (1, 20, 35)}','for s in g.SUBJECTS}')
b=tag('sources-baseline')
rep(b,'# per seed: six/rest, DMN/rest and the parietal count when','# per seed: six/rest, DMN/rest, the parietal count and six/rest with the wide superior frontal region, when')
rep(b,'"other", "lobe parietal"]]','"other", "lobe parietal", "six+wide", "rest-wide"]]')
rep(b,'total[:, 2] / total[:, 3], total[:, 4]','total[:, 2] / total[:, 3], total[:, 4], total[:, 5] / total[:, 6]')
d=tag('claim:fig3-sources-overlap-dmn')
rep(d,'for six_r, dmn_r, _ in','for six_r, dmn_r, _, wide_r in')
d.source+='''
    print(f"    with the wide superior frontal region: six/rest {np.median(wide_r):.2f} [{np.quantile(wide_r, 0.025):.2f}, {np.quantile(wide_r, 0.975):.2f}], share of picks at or above {wider.iloc[0, 1]:.2f}: {(wide_r >= wider.iloc[0, 1] - 1e-9).mean():.4f}")'''
rep(tag('claim:fig3-majority-parietal'),'for _, _, count in random','for _, _, count, _ in random')
o=tag('claim:fig4b-offset-decay')
o.source+='''
quiet = [g.noise_onset_locked(course(*MAIN), [o["n_stim"] for o in res], np.random.default_rng(seed + 1), 1000) for seed in g.claim_seeds("fig4b-offset-decay")]
quiet = [pd.DataFrame([judge(m) for m in y]) for y in quiet]
print("\\nchance with the mean stimulus response taken out, share of draws under the five seeds: undershoot in both sets", [round(float(q["undershoot in both"].mean()), 3) for q in quiet])
for s in ("F2P", "P2P"):
    print(f"  {s}: median depth {quiet[0]['dip ' + s].median():.4f}; share at least as deep as {OBSERVED['dip ' + s]:.4f} {[round(float((q['dip ' + s] >= OBSERVED['dip ' + s]).mean()), 3) for q in quiet]}")
print("  outcomes:", {v: [round(float((q["offset"] == v).mean()), 3) for q in quiet] for v in ("reproduced", "partial", "not")})'''
f=tag('claim:fig4b-f2f-separates-ad')
f.source+='''
for r in "ab":
    print(f"\\nreading ({r}), number of readings by outcome, cleaning, AD group and trials (five filters and two window times each):")
    print(full.groupby(["cleaning", "O8", "O7"])[f"F2F-AD ({r})"].value_counts().unstack(fill_value=0).to_string())'''
y=tag('by-filter')
rep(y,'\n\nprinted = {','''
word = {"yes": "reproduced", "part": "partial", "no": "not"}
for label, other in (("the rejection, main filter", ("rejected", g.MAIN_FILTER)), ("the band of 0.25 Hz on each side, deposited signals", ("deposited", "a.i.w2"))):
    moved = by[by[other] != by[("deposited", g.MAIN_FILTER)]]
    print(f"\\noutcomes that change with {label}: {len(moved)} of {len(by)}")
    for c, row in moved.iterrows():
        print(f"  {c}: {word[row[('deposited', g.MAIN_FILTER)]]} to {word[row[other]]}")

printed = {''')
nbformat.write(nb,P)
H='entries/lahijanian-2024/gamma40.py'
s=open(H).read()
a='def bootstrap_means('
assert s.count(a)==1
s=s.replace(a,'''def noise_onset_locked(courses, n_trials, rng, draws):
    """As `shifted_onset_locked`, without the stimulus response those curves still hold.

    Each participant's mean course over the 60 s cycle is subtracted, and every trial is then read from
    a random place of its own. What is left is scaled by sqrt(n / (n - 1)), n being the number of
    trials, for the noise the subtraction also takes out. The recorded part of each trial is kept."""
    t0, cycle = course_times(1)[0], round((STIM_S + REST_S) / 0.2)
    total = np.zeros((draws, len(EPOCH), 3))
    for course, n in zip(courses, n_trials):
        phase = np.arange(len(course)) % cycle
        count = np.bincount(phase, minlength=cycle)
        mean = np.stack([np.bincount(phase, course[:, k], cycle) / count for k in range(3)], -1)
        left = (course - mean[phase]) * np.sqrt(n / (n - 1)) + course.mean(0)
        i = np.round((np.array([onset(k) for k in range(n)])[:, None] + EPOCH - t0) / 0.2).astype(int)
        ok = (i >= 0) & (i < len(course))
        for d, start in enumerate(rng.integers(len(course), size=(draws, n))):
            y = left[(start[:, None] + np.arange(len(EPOCH))) % len(course)]
            total[d] += (y * ok[..., None]).sum(0) / ok.sum(0)[:, None]
    return total / len(courses)


'''+a)
open(H,'w').write(s)
E
python3 $TMPDIR/e1.py
cat > $TMPDIR/t.py <<'E'
import nbformat,time,numpy as np,sys
sys.path.insert(0,'entries/lahijanian-2024')
nb=nbformat.read('entries/lahijanian-2024/reproduce_lahijanian_2024.ipynb',4)
for t in ('finding-units','finding-lowpass-45hz'):
    s=time.time(); exec(next(c.source for c in nb.cells if t in c.metadata.get('tags',[])),{}); print(time.time()-s)
import gamma40 as g
r=np.random.default_rng(0)
s=time.time(); y=g.noise_onset_locked([r.normal(size=(3000,3)) for _ in range(33)],[10]*33,r,200); print(y.shape,y.std(),1/np.sqrt(330),time.time()-s)
s=time.time(); y=g.shifted_onset_locked([r.normal(size=(3000,3)) for _ in range(33)],[10]*33,r,200); print(y.shape,y.std(),time.time()-s)
E
executed/lahijanian-2024/.venv/bin/python $TMPDIR/t.py; date -u
```

```
units in the 35 channels.tsv files: {'nan'} (nan is how n/a is read)
type in the 35 channels.tsv files: {'nan'} (nan is how n/a is read)
median SD over channels, per participant: {1: 2.15, 2: 0.77, 3: 4.04, 4: 6.92, 5: 7.92, 6: 8.66, 7: 3.98, 8: 7.44, 9: 5.67, 10: 3.77, 11: 3.72, 12: 4.15, 13: 6.87, 14: 3.48, 15: 7.47, 16: 5.05, 17: 6.6, 18: 4.53, 19: 4.66, 20: 5.1, 21: 3.56, 22: 2.84, 23: 3.88, 24: 4.65, 25: 6.25, 26: 3.97, 27: 5.84, 28: 4.36, 29: 3.85, 30: 4.03, 31: 4.1, 32: 4.4, 33: 3.99, 34: 8.4, 35: 9.42}
smallest: sub-02 0.77, then sub-01 2.15 and sub-22 2.84; largest sub-35 9.42; median of the 35 4.40
7.278176784515381
filters in the 35 eeg.json files: {'1Hz high pass filter, 50Hz notch filter'}
fall in power from 41-44 Hz to 47-49 Hz (dB): {1: 39, 2: 33, 3: 34, 4: 40, 5: 37, 6: 34, 7: 41, 8: 33, 9: 41, 10: 32, 11: 35, 12: 34, 13: 33, 14: 30, 15: 41, 16: 27, 17: 31, 18: 34, 19: 40, 20: 32, 21: 33, 22: 32, 23: 33, 24: 35, 25: 34, 26: 32, 27: 33, 28: 36, 29: 31, 30: 34, 31: 37, 32: 37, 33: 29, 34: 34, 35: 33}
smallest 27.3, largest 41.2
6.855736255645752
(200, 351, 3) 0.05555756745854629 0.055048188256318034 0.6412584781646729
(200, 351, 3) 0.05544664561256601 0.607466459274292
Wed Dec 30 11:56:31 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q.py <<'E'
import sys,time,io,contextlib,nbformat
sys.path.insert(0,'entries/lahijanian-2024')
import matplotlib; matplotlib.use('Agg')
nb=nbformat.read('entries/lahijanian-2024/reproduce_lahijanian_2024.ipynb',4)
import gamma40 as g
o=g.analyse_all
g.analyse_all=lambda r,k:o(r,k,with_spectrum=False)
ns={}; want=('claim:fig3-sources-overlap-dmn','claim:fig4b-offset-decay','claim:fig4b-f2f-separates-ad')
t0=time.time()
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    if any(t.startswith('finding') or t in('rank-and-plv','by-filter','claim:fig4b-onset-latency-x') for t in tags): continue
    b=io.StringIO()
    try:
        with contextlib.redirect_stdout(b): exec(c.source,ns)
    except Exception as e: print('ERR',i,tags,type(e).__name__,str(e)[:80])
    if any(t in want for t in tags): print('=====',i,tags,round(time.time()-t0)); print(b.getvalue()[-3300:])
print(round(time.time()-t0))
E
time timeout 900 executed/lahijanian-2024/.venv/bin/python $TMPDIR/q.py; date -u
```

```
ERR 52 ['claim:fig2c-only-40hz'] KeyError 'cleaning'
ERR 55 ['claim:fig2c-rest-f2p-all-bins'] AttributeError 'DataFrame' object has no attribute 'outcome'
ERR 58 ['claim:fig2c-theta-alpha-peaks'] AttributeError 'DataFrame' object has no attribute 'outcome'
===== 76 ['claim:fig3-sources-overlap-dmn'] 545
  1.33 partial
    all ICs O2a O3b linear  b  584      1.32      0.92               1.34               1.28       1.51           1.47              0.79               1.27                    0.79            1.20 partial
    all ICs O2a O3b linear  c  299      1.23      0.99               1.24               1.19       1.28           1.29              0.94               1.25                    0.92            1.16 partial
    all ICs O2b O3a linear  a   33      1.80      0.81               1.94               1.71       2.61           1.92              0.43               1.13                    0.31            1.38 partial
    all ICs O2b O3a linear  b  584      1.39      0.88               1.45               1.31       1.72           1.50              0.74               1.22                    0.71            1.22 partial
    all ICs O2b O3a linear  c  174      1.29      0.88               1.25               1.28       1.44           1.55              0.75               1.36                    0.72            1.15 partial
    all ICs O2b O3b linear  a   33      1.68      0.79               2.00               1.68       2.52           1.70              0.43               0.96                    0.36            1.32 partial
    all ICs O2b O3b linear  b  584      1.32      0.90               1.31               1.28       1.52           1.50              0.79               1.27                    0.77            1.19 partial
    all ICs O2b O3b linear  c  320      1.17      0.99               1.08               1.15       1.16           1.30              0.92               1.33                    0.91            1.11 partial

range over all 72 rows, dB included: six/rest 1
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e2.py <<'E'
import nbformat,yaml,re
P='entries/lahijanian-2024/reproduce_lahijanian_2024.ipynb'; R='attempts/lahijanian-2024-01.yaml'; M='entries/lahijanian-2024/README.md'; H='entries/lahijanian-2024/gamma40.py'
nb=nbformat.read(P,4); C=nb.cells
raw=open(R).read(); rec=yaml.safe_load(raw)
O={o['claim']:o for o in rec['outcomes']}
def md(a,b):
    hits=[c for c in C if c.cell_type=='markdown' and a in c.source]
    assert len(hits)==1 and hits[0].source.count(a)==1,(len(hits),a[:80]); hits[0].source=hits[0].source.replace(a,b)
def note(claim,a,b,nbtoo=True):
    n=O[claim]['notes']; assert n.count(a)==1,(claim,a[:80]); O[claim]['notes']=n.replace(a,b)
    if nbtoo: md(a,b)
# --- notebook text
md('''as O1 of the claims file says, and only the final normalisation is added. They still hold every IC,
though, while the Methods end with "rejecting bad dipoles (sources) for further cleaning the data".
Every claim is therefore''','''as the last sentence of O1 in the claims file says, and only the final normalisation is added. This is
not the reading the paper's wording favours. The Methods end with "rejecting bad dipoles (sources) for
further cleaning the data", O1 says that these words favour rejection (its reading a), and the deposited
signals still hold every IC. The choice matters: with the main filter, the rejection changes 7 of the 20
phase locking outcomes, all for the worse (listed before the summary). Every claim is therefore''')
md('''These are the
readings the claims file names as main, favoured or first, and it was written from the paper alone.''','''Apart
from the signals, explained above, these are the readings the claims file names as main, favoured or first,
and it was written from the paper alone.''')
md('''which keeps
its noise and removes its tie to the stimulus.''','''which keeps
its noise and removes its tie to the stimulus. The rotated courses still hold the responses to the
stimulus, at the wrong times, so this is not a level of pure noise and its dips can be deeper than noise
alone gives. For the return after the stimulus a second level is therefore added, with each participant's
mean response taken out and every trial read from a random place.''')
# --- conclusions shared with the notes
note('fig3-sources-overlap-dmn','''the outcome the same. The named''','''the outcome the same, but a pick at random reaches 1.25 in 26 to 27% of picks. The excess over placement thus holds for the dorsolateral region only, and not for the wider one. The named''')
note('fig4a-no-cumulative-effect','No reading finds a rise; the significant slopes that occur are declines','No reading finds a significant rise. Four readings after dipole rejection have slightly positive F2P slopes (0.0002 to 0.0004, p of 0.79 or more), and the significant slopes that occur are declines')
note('fig4b-onset-latency','F2P under (b) misses by one 0.2 s step.','F2P under (b) misses by one 0.2 s step. With the passband of 0.25 Hz on each side and every other choice as adopted, the first maxima are at 6.4 s and 4.4 s, so P2P is within tolerance and the claim would hold in part.')
note('fig4b-offset-decay','and at least as deep as here (0.0102 for F2P, 0.0137 for P2P) in 83 to 86% and 46 to 51% of them.','and at least as deep as here (0.0102 for F2P, 0.0137 for P2P) in 83 to 86% and 46 to 51% of them. Those curves still hold misplaced responses to the stimulus. With the mean response taken out, both sets undershoot in at least 99.8% of draws, and at least as deep in 72 to 78% and 49 to 51%.')
note('fig4b-f2f-separates-ad','The readings differ widely, and the count for Normal against AD is below the 15 expected by chance.','The cleaning decides (a), and the filter does not. With the 17 AD, all 20 readings on the deposited signals hold in part and all 20 after the rejection of bad dipoles fail. With the 16 Mild AD alone, 18 of 20 hold in part on the deposited signals and none after the rejection. Reading (b) goes with the trials as well. On the deposited signals with the 17 AD it is met in full by all ten readings of the first six trials and by none of the ten of all trials. The count for Normal against AD is below the 15 expected by chance.')
SIGQ='Question for the authors. Were the phase locking values computed on the deposited signals, or after bad ICs were removed, and by which rule?'
for c in ('fig4b-f2f-separates-ad','fig4b-group-order','fig4b-onset-latency','fig4b-p2p-faster'):
    assert SIGQ not in O[c]['notes']; O[c]['notes']+=' '+SIGQ
# deviations
a='Assumed is that they are used as deposited (O1 of the claims file);'
b="Assumed is that they are used as deposited, as the last sentence of O1 in the claims file says for recordings already preprocessed. O1 also says that the paper's wording favours rejection;"
k=0
for o in rec['outcomes']:
    for i,d in enumerate(o.get('deviations',[])):
        if a in d: o['deviations'][i]=d.replace(a,b); k+=1
print('signals deviations',k)
O['fig4b-offset-decay']['deviations'].append("A second chance level was added, with each participant's mean course over the 60 s cycle taken out and every trial read from a random place (1,000 draws, five seeds). It does not enter the outcome.")
# --- summary
md('The two that are not reproduced are failures under the\nassumed filter','With the main filter, the rejection alone changes 7 of the 20. Three go from\npartial to not reproduced (`fig2c-only-40hz`, `fig4b-f2f-separates-ad`, `fig4b-group-order`) and four from\nreproduced to partial (`fig2c-theta-alpha-peaks`, `fig2d-er-f2p-correlation`, `fig2d-er-p2p-correlation`,\n`fig4a-stimulus-above-rest-each-trial`). The two that are not reproduced are failures under the\nassumed filter')
md('The onset times are read from noisy curves.\n','The onset times are read from noisy curves, and\nthe claim on them holds in part with the narrower band of 0.25 Hz on each side.\n')
md('''The main analysis uses
  them as deposited; the rejection is a second reading.''','''The main analysis uses
  them as deposited, as the claims file says for recordings already preprocessed. The claims file also says
  that the paper's wording favours rejection, which is run as the second reading.''')
md('''faster P2P sites and the group order reproduced, and F2P highest throughout partial.''','''faster P2P sites and the group order reproduced. It would turn the onset times from not reproduced to
  partial, and F2P highest throughout from reproduced to partial.''')
md('The channel files give no units.','The channel files give no units, and the signals of sub-02 are several times smaller than those of most others.')
# --- findings
F=rec['findings']
def fr(i,a,b):
    s=F[i-1]['statement']; assert s.count(a)==1,(i,a); F[i-1]['statement']=s.replace(a,b)
fr(1,'has t(32) = 1.97 on the deposited signals and 0.81 after the rejection.','has t(32) = 1.97 on the deposited signals and 0.81 after the rejection (cell of fig2b-p2p-increase). Part of that drop may come from the loss of rank, since removing as many ICs at random gives t between -1.34 and 2.37 (cell rank-and-plv).')
fr(2,'but not significantly so (p = 0.58), and none of the main measures goes with them.','but not significantly so (p = 0.58), and none of six measures compared goes with them (ER at Fz, the F2P and P2P rise, and the PLV of the three sets in the stimulus; smallest p 0.20). Both tests are over the 33 participants of the paper, in the cell irregularities.')
fr(3,'The eeg.json files list only','All 35 eeg.json files list only')
fr(6,'channels.tsv gives n/a for the units and type of every channel.','All 35 channels.tsv files give n/a for the units and type of every channel.')
fr(6,'sub-02 is several times smaller than the others (median SD 0.77 against 4 to 9 in those shown), and','sub-02 is several times smaller than most others (median SD over channels 0.77, against 2.15 in sub-01 and 2.84 to 9.42 in the other 33), and')
fr(8,'which residual variance and position rule was used?','which residual variance and position rule was used? With the main filter the choice changes 7 of the 20 phase locking outcomes.')
# --- round 2
base='"I agree with all 27 stated outcomes. Each matches the printed main reading and the claims file\'s rule."'
no=' For the ten outcomes without `assumed`, "Every claims-file reading that was run gives the same outcome."'
yes=' For the outcomes with `assumed`, "Each assumption is stated under `deviations`, and each is reasonable".'
part=' With the main filter, moving to `rejected` changes it from partial to not reproduced.'
down=' With the main filter, moving to `rejected` changes it from reproduced to partial.'
sig="No change of outcome. The notebook's section on the signals, the summary and the deviation now say that O1 names rejection as the reading the paper's wording favours, and the summary lists this claim among the seven whose outcome the rejection changes."
assumed_sig="No change of outcome. The deviation on the signals now says that O1 names rejection as the reading the paper's wording favours."
X={
'fig2b-p2p-increase':('',assumed_sig),
'fig2c-only-40hz':(part,sig),'fig2c-theta-alpha-peaks':(down,sig),'fig2d-er-f2p-correlation':(down,sig),'fig2d-er-p2p-correlation':(down,sig),'fig4a-stimulus-above-rest-each-trial':(down,sig),
'fig4b-group-order':(part,sig+' The question to the authors now also asks about the signals.'),
'fig3-sources-overlap-dmn':(' "The named regions hold more of the responsive sources than that placement explains" is tested only with the narrow superior frontal region. No chance level is given for the wide variant\'s 1.25.','No change of outcome. The chance level of the wide variant was added. A pick at random reaches 1.25 in 26 to 27% of picks, so the conclusion now says that the excess over placement holds for the dorsolateral region only.'),
'fig4a-no-cumulative-effect':(' "No reading finds a rise" should read "no significant rise". Some F2P slopes are slightly positive after rejection (0.0002 to 0.0004, p of 0.79 or more). The verifier says of its own round-1 reason that "No positive slope in any reading" should have been "no significant positive slope".','No change of outcome. The conclusion and the note now say "no significant rise" and give the positive slopes. The round-1 reason is left as it was given.'),
'fig4b-onset-latency':(' The summary\'s list of what the narrower band changes omits this claim, which moves from not reproduced to partial under the same filter. It is one of only two failures, so it belongs in the list.','No change of outcome. The conclusion, the summary and the README now say that the claim holds in part with the narrower band. The question to the authors now also asks about the signals.'),
'fig4b-offset-decay':(' The chance curves rotate each participant\'s whole time course, so they still contain misaligned stimulus responses. This can deepen the chance dips, so "at least as deep in 83 to 86%" is not a pure noise level. The main point stands.','No change of outcome. The limit of the chance curves is now stated, and a second chance level without the mean stimulus response was added. Both sets undershoot in at least 99.8% of its draws, at least as deep as observed in 72 to 78% (F2P) and 49 to 51% (P2P), so the conclusion stands.'),
'fig4b-p2p-faster':('',assumed_sig+' The question to the authors now also asks about the signals.'),
'fig4b-f2f-separates-ad':(' "The readings differ widely" hides the pattern. Under reading (a) with 17 AD, all 20 deposited rows give partial and all 20 `rejected` rows give not reproduced. The cleaning therefore decides the outcome, and the filter does not. The note\'s question to the authors asks about trials and filter but not about the signals.','No change of outcome. The conclusion and the note now say that the cleaning decides reading (a), with the counts for both AD groups, and a table of the readings by cleaning, AD group and trials was added. The question to the authors now also asks about the signals.'),
}
res=[]
for o in rec['outcomes']:
    c=o['claim']; e,r=X.get(c,('',None))
    if r is None:
        r=assumed_sig if any(b in d for d in o.get('deviations',[])) else 'No change.'
    res.append({'claim':c,'agrees':True,'outcome':o['outcome'],'reason':base+(yes if o.get('assumed') else no)+e,'response':r})
v=dict(rec['verifications'][0]); 
rec['verifications'].append({'date':'2026-12-30','kind':v['kind'],'by':v['by'],
'reviewed':"Round 2. The full executed notebook with its conclusions and summary, the helper module, the claims file and the attempt record, with the paper's full text. Its report is transcripts/lahijanian-2024/verifier-2-report.md. It found no place where the claims file misreads the paper. No finding is rated critical, so none was reviewed as one, and the verifier would not raise any to critical. It asked for corrections to the wording of findings 1, 3 and 6 and noted that evidence cited in findings 1 and 2 is in other cells. All were made. The units and sidecar cells now read all 35 files, and the findings name the cells that hold the evidence.",
'results':res})
nbformat.write(nb,P)
class D(yaml.SafeDumper): pass
out=yaml.safe_dump(rec,sort_keys=False,allow_unicode=True,width=100)
open(R,'w').write(out)
s=open(M).read()
def rr(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
rr('The onset\ntimes come from noisy curves.','The onset\ntimes come from noisy curves, and the claim on them holds in part with the narrower passband. The signals are\nused as deposited, as the claims file says for recordings already preprocessed, although the paper\'s wording\nfavours rejecting bad dipoles first. With the adopted filter that rejection would change 7 of the 20 phase\nlocking outcomes, three from partial to not reproduced and four from reproduced to partial.')
open(M,'w').write(s)
h=open(H).read()
a="""The curves keep their own noise and smoothness but are no longer tied to the stimulus, so they show
    what the rules of Figure 4b give by chance."""
assert h.count(a)==1
h=h.replace(a,"""The curves keep their own noise and smoothness but are no longer tied to the stimulus, so they show
    what the rules of Figure 4b give by chance. They still hold the responses to the stimulus, at the
    wrong times; `noise_onset_locked` takes those out.""")
open(H,'w').write(h)
E
python3 $TMPDIR/e2.py && git diff --stat && git diff attempts | grep '^[-+]' | head -150 | cut -c1-160; python tools/entry.py check entries/lahijanian-2024; git diff | grep '^+' | grep -n '—\|\brather\b'; date -u
```

```
signals deviations 13
 attempts/lahijanian-2024-01.yaml                   | 410 +++++++++++++++++----
 entries/lahijanian-2024/README.md                  |   5 +-
 entries/lahijanian-2024/gamma40.py                 |  24 +-
 .../reproduce_lahijanian_2024.ipynb                |  88 +++--
 4 files changed, 430 insertions(+), 97 deletions(-)
--- a/attempts/lahijanian-2024-01.yaml
+++ b/attempts/lahijanian-2024-01.yaml
-    the data", but the deposited signals still hold every IC. Assumed is that they are used as deposited
-    (O1 of the claims file); the rejection (residual variance below 15%, dipole inside the brain) is run
-    as the other reading.
+    the data", but the deposited signals still hold every IC. Assumed is that they are used as deposited,
+    as the last sentence of O1 in the claims file says for recordings already preprocessed. O1 also says
+    that the paper's wording favours rejection; the rejection (residual variance below 15%, dipole inside
+    the brain) is run as the other reading.
-    the data", but the deposited signals still hold every IC. Assumed is that they are used as deposited
-    (O1 of the claims file); the rejection (residual variance below 15%, dipole inside the brain) is run
-    as the other reading.
+    the data", but the deposited signals still hold every IC. Assumed is that they are used as deposited,
+    as the last sentence of O1 in the claims file says for recordings already preprocessed. O1 also says
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e3.py <<'E'
import nbformat,yaml
P='entries/lahijanian-2024/reproduce_lahijanian_2024.ipynb'; R='attempts/lahijanian-2024-01.yaml'
a='The cleaning decides (a), and the filter does not. With the 17 AD, all 20'
b='With the 17 AD, the cleaning decides (a) and the filter does not. All 20'
nb=nbformat.read(P,4); c=[c for c in nb.cells if a in c.source]; assert len(c)==1
c[0].source=c[0].source.replace(a,b); nbformat.write(nb,P)
r=yaml.safe_load(open(R)); o=next(o for o in r['outcomes'] if o['claim']=='fig4b-f2f-separates-ad'); assert a in o['notes']; o['notes']=o['notes'].replace(a,b)
v=r['verifications'][1]; v['results'][[x['claim'] for x in v['results']].index('fig4b-f2f-separates-ad')]['response']=v['results'][[x['claim'] for x in v['results']].index('fig4b-f2f-separates-ad')]['response'].replace('the cleaning decides reading (a), with','the cleaning decides reading (a) with the 17 AD, with')
v['reviewed']+=' It also found the assumption on the signals described too favourably, since O1 names rejection as the reading the wording favours. The notebook, the summary, the README and the deviations now say so.'
open(R,'w').write(yaml.safe_dump(r,sort_keys=False,allow_unicode=True,width=100))
E
python3 $TMPDIR/e3.py && python tools/entry.py all entries/lahijanian-2024; date -u
```

```
Installed kernelspec registry-lahijanian-2024 in executed/lahijanian-2024/.venv/share/jupyter/kernels/registry-lahijanian-2024
0 error(s)
pass  reproduce_lahijanian_2024.ipynb  (585 s)
Wed Dec 30 12:18:28 UTC 2026
```

**Agent**

The run passes in 585 s. Next I compare its outputs with the previous run's numbers and with the text.

**Agent calls Bash**

```bash
cat > $TMPDIR/v.py <<'E'
import json,yaml,re,subprocess
ex=json.load(open('executed/lahijanian-2024/reproduce_lahijanian_2024.ipynb'))['cells']
src=json.load(open('entries/lahijanian-2024/reproduce_lahijanian_2024.ipynb'))['cells']
print('outputs in source:',sum(bool(c.get('outputs')) for c in src))
T=lambda c:''.join(''.join(o.get('text',[])) for o in c.get('outputs',[]))
rec=yaml.safe_load(open('attempts/lahijanian-2024-01.yaml'))
i={t:k for k,c in enumerate(ex) for t in c['metadata'].get('tags',[])}
for o in rec['outcomes']:
    k=next(j for j in range(i[o['output']],len(ex)) if ''.join(ex[j]['source']).startswith('**Result:'))
    s=''.join(ex[k]['source']); body=s.split('.** ',1)[1].strip(); body2=' '.join(body.split())
    n=o['notes'].split(' Question for the authors')[0].strip()
    if n!=body2: print('NOTE DIFF',o['claim'],'\n ',body2[-160:],'\n ',n[-160:])
    m=re.search(r'main reading: (\w+)',T(ex[i[o['output']]])); print(o['claim'],o['outcome'],m and m.group(1), s[:60])
print(T(ex[i['by-filter']])[2600:4300]); print(T(ex[i['claim:fig4b-f2f-separates-ad']])[-1500:]); print(T(ex[i['claim:fig4b-offset-decay']])[-900:]); print(T(ex[i['claim:fig3-sources-overlap-dmn']])[-420:]); print(T(ex[i['finding-units']])[-300:])
print(T(ex[i['irregularities']])[:900]); print(T(ex[i['rank-and-plv']])[-700:])
old=yaml.safe_load(subprocess.check_output(['git','show','HEAD:attempts/lahijanian-2024-01.yaml']))
print([o['outcome'] for o in old['outcomes']]==[o['outcome'] for o in rec['outcomes']], old['verifications'][0]==rec['verifications'][0], [f['severity'] if 'severity' in f else None for f in rec['findings']])
E
python3 $TMPDIR/v.py; python3 $TMPDIR/d.py 97,103,90,119 | grep -A12 'main reading:\|chance' | tail -60 | cut -c1-260; python tools/entry.py check entries/lahijanian-2024; git status --short | grep -v '^??'; git diff --stat
```

```
outputs in source: 0
fig1a-psd-peak-40hz reproduced reproduced **Result: reproduced.** Power at 40 Hz is 3.94 dB higher in 
fig1b-topography reproduced reproduced **Result: reproduced.** The eight named channels have a mean
discussion-temporal-lower reproduced reproduced **Result: reproduced.** T7 and T8 have a mean ES of 0.78, an
fig1c-es-fz-stimulus-vs-rest reproduced reproduced **Result: reproduced.** ES at Fz is 3.27 in the stimulus and
fig1c-es-variability reproduced reproduced **Result: reproduced, resting on an assumption.** Stimulus E
fig2b-rest-f2p-highest reproduced reproduced **Result: reproduced.** At rest F2P has a PLV of 0.491, abov
fig2b-f2p-increase reproduced reproduced **Result: reproduced.** F2P PLV rises by 0.068 from 0.491, t
fig2b-p2p-increase not_reproduced not **Result: not reproduced, resting on an assumption.** With t
fig2b-f2f-no-increase reproduced reproduced **Result: reproduced.** F2F PLV changes by 0.0006 (95% CI -0
fig2c-order-of-enhancement reproduced reproduced **Result: reproduced, resting on an assumption.** The mean r
fig2c-only-40hz partially_reproduced partial **Result: partially reproduced, resting on an assumption.** 
fig2c-rest-f2p-all-bins reproduced reproduced **Result: reproduced.** At rest F2P is above both other sets
fig2c-theta-alpha-peaks reproduced reproduced **Result: reproduced, resting on an assumption.** The PLV pe
fig2d-er-f2p-correlation reproduced reproduced **Result: reproduced, resting on an assumption.** r = 0.845 
fig2d-er-p2p-correlation reproduced reproduced **Result: reproduced, resting on an assumption.** r = 0.544 
fig2d-er-f2f-no-correlation reproduced r **Result: reproduced.** r = 0.017 (95% CI -0.328 to 0.359, p
fig3-sources-overlap-dmn partially_reproduced partial **Result: partially reproduced, resting on assumptions.** Th
fig3-majority-parietal reproduced reproduced **Result: reproduced, resting on assumptions.** Of the 33 se
fig4a-stimulus-above-rest-each-trial reproduced reproduced **Result: r
[... 180 more lines not kept]
```

**Agent**

Round 2 is recorded and no outcome changed: 18 reproduced, 7 partially reproduced, 2 not reproduced. The verifier agreed with all 27, so nothing is proposed for a third round. The entry was re-run from a clean environment (585 s) and its check gives 0 errors. The conclusions match the new numbers, and nothing is committed.

**Corrected**
- **Signals:** the notebook, summary, README and deviations now say that the paper's wording favours rejecting bad dipoles, though the claims file says to use preprocessed recordings as deposited. They also say that rejection changes 7 of the 20 phase locking outcomes with the main filter; the notebook and its summary list the seven.
- **`fig4b-onset-latency`:** the conclusion, summary and README now say the claim would hold in part with the narrower filter band.
- **`fig4b-f2f-separates-ad`:** with all 17 AD participants, the cleaning decides reading (a) and the filter does not. The question to the authors now asks about the signals. I added the same question to three other Figure 4b claims.
- **`fig4a-no-cumulative-effect`:** it now says "no significant rise" and gives the slightly positive slopes.
- **Findings:** I corrected the wording of 1, 2, 3 and 6. Finding 1 now mentions rank loss, and findings 1 and 2 name the cells holding their evidence. Finding 8 now gives the 7 of 20 count. All severities are unchanged.

**Added outputs**
- **All 35 files:** the units, type and filter descriptions are now read from every file.
- **Wide superior frontal region:** a random pick reaches its 1.25 ratio in 26 to 27% of draws. The sources therefore exceed chance placement only with the narrow region, and the `fig3-sources-overlap-dmn` conclusion now says so.
- **`fig4b-offset-decay`:** a second chance level, with the stimulus response removed, still gives an undershoot in at least 99.8% of draws. That conclusion stands.
- **What each choice changes:** new tables show which outcomes move with the cleaning and with the filter.

**Not done**
- **Reader question:** none was added, because the verifier found no misreading in the claims file.
- **Critical findings:** none is rated critical, so the round has no `findings` block.
- **Order of choices:** the notebook still cannot show when the main reading was chosen, and it says so.
- **Run time:** the README and `entry.yaml` still say about nine minutes, though this run took nearly ten. Changing that would have needed another full run.

## End of run

27 turns, 24 minutes, $1.91 at API prices, result: success.
