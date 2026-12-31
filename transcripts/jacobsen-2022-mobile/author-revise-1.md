# jacobsen-2022-mobile · author-revise-1 · run 52685662174

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/jacobsen-2022-mobile/verifier-1-report.md; ls -R entries/jacobsen-2022-mobile | head -60; ls questions paper transcripts/jacobsen-2022-mobile
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/76bb6147-9efe-4c6a-9f32-f1256411a1e4/tool-results/b10prbors.txt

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
Wed Dec 30 05:31:36 UTC 2026
## A. Outcomes

The main sample is 16 distinct recordings for behaviour and 15 for EEG. All 30 claims are listed: 16 reproduced, 11 partially reproduced, 2 not reproduced, 1 blocked.

| Claim | My outcome | Reason |
|---|---|---|
| terrain-difficulty-rating | reproduced | Medians are 2 and 1, T = 171, p = 0.00015, R = 1 (cell 15). The ratings come from the authors' JASP file, not the dataset. |
| stride-time-terrain | reproduced | p = 3.7e-7, ηp² = 0.830 and d = −2.14, both within tolerance (cell 17). With 19 restored people d = −1.87, outside tolerance. |
| stride-time-task | partially_reproduced | The effect holds (p = 0.0009). ηp² = 0.532 (needs 0.54 or more) and d = −1.03 (needs 1.07 or more in size) both miss (cell 19). The paper's values return only with its repeated recordings. |
| stride-time-no-interaction | reproduced | p = 0.25; every sample gives p ≥ 0.13 (cell 21). |
| stride-variability-terrain | partially_reproduced | p = 0.009 in the claimed direction, but ηp² = 0.374 and d = −0.75 miss (cell 23). |
| stride-variability-no-task-effect | reproduced | p = 0.17 (cell 25). One variant (19 restored, time limits only) gives p = 0.048. |
| stride-variability-no-interaction | reproduced | p = 0.77 (cell 27). |
| gait-detection-accuracy | blocked (data_missing) | There is no motion capture in snapshots 1.0.0 or 1.0.2, or in the OSF record. |
| gait-cycles-detected | reproduced | Reading (a) gives 211.2, 227.6, 236.5, 191.6 and 189.2, all within tolerance (cell 29). |
| eeg-preprocessing-yield | partially_reproduced | Six of seven values fit. Channels removed average 4.3, against 2 ± 0.5 (cell 34). |
| gpm-cz-pattern-all-conditions | reproduced | All signs hold in all four conditions, all variants and all seeds (cell 37). The ST-even beta effect is tiny (−0.07 and +0.03 dB). |
| gpm-terrain-effect | reproduced, fragile | p = 0.008, 20–28 Hz, 4–16% (cell 39). It becomes p = 0.087 once two misaligned gait clocks are corrected (B1). |
[... 484 more lines not kept]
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
sed -n 330,700p docs/protocol.md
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
[... 351 more lines not kept]
```

**Agent calls Bash**

```bash
wc entries/jacobsen-2022-mobile/*; ls -d records/* attempts/* claims/* 2>/dev/null | grep -i jacobsen; grep -rl "jacobsen-2022-mobile" --include=*.yaml --include=*.md --include=*.py . | head -20; cat entries/jacobsen-2022-mobile/README.md entries/jacobsen-2022-mobile/entry.yaml; nproc; free -g; df -h .; cat questions/README.md
```

```
63    699   4257 entries/jacobsen-2022-mobile/README.md
    22    119    915 entries/jacobsen-2022-mobile/entry.yaml
   841   5187  41767 entries/jacobsen-2022-mobile/gaiteeg.py
  1846  12135  97496 entries/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb
    12     12    118 entries/jacobsen-2022-mobile/requirements.in
  1229   2478  96782 entries/jacobsen-2022-mobile/requirements.lock.txt
  4013  20630 241335 total
attempts/jacobsen-2022-01.yaml
attempts/jacobsen-2022-02.yaml
attempts/jacobsen-2022-mobile-01.yaml
claims/jacobsen-2022-mobile.yaml
claims/jacobsen-2022.yaml
./entries/jacobsen-2022-mobile/README.md
./entries/jacobsen-2022-mobile/gaiteeg.py
./entries/jacobsen-2022-mobile/entry.yaml
./papers/keys.yaml
./attempts/jacobsen-2022-mobile-01.yaml
./transcripts/jacobsen-2022-mobile/claims-report.md
./transcripts/jacobsen-2022-mobile/author.md
./transcripts/jacobsen-2022-mobile/claims.md
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/jacobsen-2022-mobile-01.yaml
```

```
<persisted-output>
Output too large (57.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/76bb6147-9efe-4c6a-9f32-f1256411a1e4/tool-results/bgujm0tun.txt

Preview (first 2KB):
# Attempt to reproduce Jacobsen et al. (2022) on OPENNEURO:ds003039, snapshot 1.0.2.
schema_version: 3
id: jacobsen-2022-mobile-01
datasets:
  - archive: openneuro
    id: ds003039
    version: 1.0.2
    doi: 10.18112/openneuro.ds003039.v1.0.2
    relation: primary
paper: doi:10.3389/fspor.2022.945341
date: '2026-12-30'
entry: jacobsen-2022-mobile
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
[... 31 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/jacobsen-2022-mobile/gaiteeg.py"
}
```

```
1	"""Loading and EEG measures for OPENNEURO:ds003039 (walking over even and uneven terrain).
2	
3	Data are streamed from the pinned snapshot 1.0.2 (openneuro:ds003039/1.0.2). Four recordings that
4	1.0.2 lost are read from the earlier snapshot 1.0.0 (openneuro:ds003039/1.0.0) for a variant only.
5	
6	Where the parameters come from. "Criterion" is the criterion of gpm-cz-pattern-all-conditions or
7	stride-time-terrain in claims/jacobsen-2022-mobile.yaml, which cites the Methods and the authors'
8	code. "Code" is github.com/NadineJac/gaitEEG_task_terrain, tag v1.0.1.
9	
10	- 250 Hz, FIR 0.2 to 60 Hz (orders 4126 and 56), channel rejection (5 s, 0.8, 4), ASR (cut-off 20,
11	  calibrated on standing), zapline at 50 Hz, spherical interpolation, full-rank average reference,
12	  ICA on 1-s epochs after a 1 Hz high-pass, 350 microvolts and 3 SD, IClabel eye > 0.9, wavelets of
13	  2 to 60 Hz with FWHM log2(f) at 1 Hz, 100 points per stride, dB to standing: criterion.
14	- Data span, from 60 s before start_restEEG to the last event: code (task_prep_ICA.m).
15	- ASR window 0.5 s, step half a window, at most 66% of dimensions: defaults of clean_rawdata 2.3.
16	- Channel rejection by RANSAC (50 samples of 25% of channels, 5-s windows, at most 40% broken time):
17	  defaults of clean_rawdata 2.3.
18	
19	Substitutions, as the MATLAB tools cannot run here: extended Infomax by Picard for AMICA (both are
20	maximum-likelihood ICA; only eye components are removed), ONNX IClabel (same network), an own
[... 822 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jacobsen-2022-mobile; python3 - <<'E'
import json,os
n=json.load(open('reproduce_jacobsen_2022_mobile.ipynb'))
for i,c in enumerate(n['cells']):
    print(f"\n#### [{i}] {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}")
    print(''.join(c['source']))
E
ls ../../executed/* | head -30
```

```
<persisted-output>
Output too large (76.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/76bb6147-9efe-4c6a-9f32-f1256411a1e4/tool-results/be02q8mtl.txt

Preview (first 2KB):
#### [0] markdown  id=c000
# Walking over even and uneven terrain, alone and with a second task: Jacobsen et al. (2022) from ds003039

This notebook tests the findings of Jacobsen, Blum, Scanlon, Witt and Debener (2022), "Mobile electroencephalography captures differences of walking over even and uneven terrain but not of single and dual-task gait", Frontiers in Sports and Active Living, [doi:10.3389/fspor.2022.945341](https://doi.org/10.3389/fspor.2022.945341), on [OpenNeuro ds003039](https://openneuro.org/datasets/ds003039/versions/1.0.2).

Dataset version. Snapshot 1.0.2 (doi:10.18112/openneuro.ds003039.v1.0.2) is the one the paper cites and the newest. Variants also read four recordings from the published snapshot 1.0.0, because 1.0.2 lost them (see the data check). Every file is read at its versioned address.

Claims. They come from `claims/jacobsen-2022-mobile.yaml`, written from the version of record in PubMed Central (PMC9582531), its supplement and the authors' code. The criteria used below are in that file.

Files read. From 1.0.2: `participants.tsv`; the `eeg.json`, `eeg.fdt` and `events.tsv` files of sub-001 to sub-019 (the EEG of sub-005, sub-006, sub-009 and sub-019 is only compared by checksum and size); one electrode table, and the channel table and event description of sub-018. From 1.0.0: `participants.tsv`, and the same files of sub-07, sub-08, sub-13 and sub-26, with the events of sub-17. The checksums of the EEG files are printed below.

From outside the dataset. The authors' [analysis code](https://github.com/NadineJac/gaitEEG_task_terrain), tag v1.0.1 (commit ac695c5): the difficulty ratings, the per-participant stride times (for comparison only) and the source model's kernel. The cortex atlas of [Brainstorm](http
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/76bb6147-9efe-4c6a-9f32-f1256411a1e4/tool-results/be02q8mtl.txt; head -c 28000 $F; ls -la executed 2>&1 | head; ls executed/jacobsen-2022-mobile 2>&1
```

```
#### [0] markdown  id=c000
# Walking over even and uneven terrain, alone and with a second task: Jacobsen et al. (2022) from ds003039

This notebook tests the findings of Jacobsen, Blum, Scanlon, Witt and Debener (2022), "Mobile electroencephalography captures differences of walking over even and uneven terrain but not of single and dual-task gait", Frontiers in Sports and Active Living, [doi:10.3389/fspor.2022.945341](https://doi.org/10.3389/fspor.2022.945341), on [OpenNeuro ds003039](https://openneuro.org/datasets/ds003039/versions/1.0.2).

Dataset version. Snapshot 1.0.2 (doi:10.18112/openneuro.ds003039.v1.0.2) is the one the paper cites and the newest. Variants also read four recordings from the published snapshot 1.0.0, because 1.0.2 lost them (see the data check). Every file is read at its versioned address.

Claims. They come from `claims/jacobsen-2022-mobile.yaml`, written from the version of record in PubMed Central (PMC9582531), its supplement and the authors' code. The criteria used below are in that file.

Files read. From 1.0.2: `participants.tsv`; the `eeg.json`, `eeg.fdt` and `events.tsv` files of sub-001 to sub-019 (the EEG of sub-005, sub-006, sub-009 and sub-019 is only compared by checksum and size); one electrode table, and the channel table and event description of sub-018. From 1.0.0: `participants.tsv`, and the same files of sub-07, sub-08, sub-13 and sub-26, with the events of sub-17. The checksums of the EEG files are printed below.

From outside the dataset. The authors' [analysis code](https://github.com/NadineJac/gaitEEG_task_terrain), tag v1.0.1 (commit ac695c5): the difficulty ratings, the per-participant stride times (for comparison only) and the source model's kernel. The cortex atlas of [Brainstorm](https://github.com/brainstorm-tools/brainstorm3) at commit c7a8356.

| Claim | Finding | Here |
|---|---|---|
| `terrain-difficulty-rating` | Uneven terrain is rated harder to walk on (medians 2 and 1) | tested |
| `stride-time-terrain` |
[... 365 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/76bb6147-9efe-4c6a-9f32-f1256411a1e4/tool-results/be02q8mtl.txt; tail -c +28001 $F | head -c 27000
```

```
he older gait events of the same recording
for k in SUSPECT:
    JOBS[k]["alt_strides"] = g.move(JOBS[k]["strides"], CLOCKS[k])
RESULTS = g.run_jobs(JOBS)

#### [40] code  id=c040
TABLES.update({"sub-008~": TABLES["sub-006"], **{k + "~": JOBS[k]["alt_strides"] for k in SUSPECT}})
LABELS = JOBS["sub-001"]["labels"]
CZ, F = LABELS.index("Cz"), g.FREQS
band = lambda lo, hi: (F >= lo) & (F <= hi)
RESTORED = DISTINCT + list(OLD)
FOLDERS = ["sub-001", "sub-002", "sub-003", "sub-004", "sub-007", "sub-008~", "sub-007", "sub-008", "sub-013",
           *[f"sub-{i:03d}" for i in range(10, 19)], "sub-019*"]    # what sub-001 to sub-019 hold, sub-019 whole
clocked = lambda members: [m + "~" if m in SUSPECT else m for m in members]
make = lambda members, **k: g.sample(RESULTS, TABLES, members, **k)
CODE = dict(version="nozap", rule="300+-1s", raw_rule="600+-1s", zero_rows=True)
VARIANTS = {
    "main, 15 distinct": make(DISTINCT),
    "raw threshold 600": make(DISTINCT, raw_rule="600"),
    "gait clocks corrected": make(clocked(DISTINCT)),
[... 379 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/76bb6147-9efe-4c6a-9f32-f1256411a1e4/tool-results/be02q8mtl.txt; tail -c +55001 $F
```

```
row.update({f"({r}) n lower": int((v["all"][i] < v["raw"][i]).sum()) for i, r in enumerate("ab")})
    row["outcome"] = grade(any(v["all"][i].mean() < v["raw"][i].mean() for i in (0, 1)), False)
    return row
judge("ersp-double-support-broadband-reduced", broadband)

#### [81] markdown  id=c081
**Result: reproduced.** The broadband power at Cz in double support falls from 2.02 to 0.43 dB, and its excess over single support from 0.84 to 0.08 dB, in all 15 participants.

#### [82] markdown  id=c082
### ersp-beta-topography

> Gait ERSP topographies revealed increased power at lateral electrode sites, most pronounced over the neck (see Figure 5D ), which disappeared with artifact attenuation uncovering a power decrease at parietal electrode sites

#### [83] code ['claim:ersp-beta-topography'] id=c083
LAT, NECK = np.isin(LABELS, g.LATERAL), np.isin(LABELS, g.NECK_L + g.NECK_R)
PARIETAL = {"a": ["Pz", "P3", "P4", "P5", "P6"]}
PARIETAL["b"] = PARIETAL["a"] + ["CP1", "CP2", "CP3", "CP4", "CP5", "CP6", "CPz", "PO3", "PO4"]
BETA = band(20, 30)
beta_maps = lambda s: [s[k].mean(0)[:, :, BETA].mean((0, 2)) for k in ("raw", "all")]
def beta_topography(s, rng):
[... 254 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,420p attempts/jacobsen-2022-mobile-01.yaml | head -c 28000
```

```
= 0.0108), and the Wilcoxon test gives T = 171, p = 0.00015 and R = 1.00, as printed; 18 of 19 participants
      rated the lawn as harder and one rated both alike.
    deviations:
      - The ratings are read from the data of the authors' JASP file, as ds003039 holds none. The test
        is computed here.
  - claim: stride-time-terrain
    outcome: reproduced
    notebook: reproduce_jacobsen_2022_mobile.ipynb
    output: claim:stride-time-terrain
    measured:
      - 0.83
      - -2.14
    notes: Partial eta squared is 0.830 (paper 0.85) and d is -2.140 (paper -2.32), both within tolerance,
      with F(1, 15) = 73.25. All 16 participants have longer strides on uneven terrain. The paper's 19
      folders give F = 101.83 with the time limits alone, close to the 102.15 of the authors' file. In
      19 different people the effect is as clear and somewhat smaller (0.786 and -1.865), and d is then
      outside the tolerance.
    deviations:
      - Sample. 16 distinct recordings of 1.0.2 in place of the paper's 19 folders, of which three are
        repeats. The three samples (16 distinct, 19 with the lost recordings from 1.0.0, the paper's 19
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,2000p attempts/jacobsen-2022-mobile-01.yaml | tail -c +28001
```

```
notes: The distance differs from zero (T = 120, p = 6e-05), but its median is 2.112 (range 1.24 to
      7.20), below the paper's 2.94 and its tolerance (2.646). No variant reaches it (2.11 to 2.30). Any
      set of distances that are not all zero passes this test, so the median is what the claim turns on.
      It depends mostly on feature F, a ratio with a small denominator; without F it is 1.105.
    deviations:
      - Sample. 15 distinct recordings of 1.0.2 with whole EEG in place of the paper's 19 folders, of
        which three are repeats and one (sub-019) is cut short. Variants use 19 different people, with
        four recordings from 1.0.0, and the paper's 19 folders.
      - EEG processing in Python. ICA by extended Infomax (Picard) for AMICA, the ONNX copy of the IClabel
        network with standard 10-05 positions, and rewritten channel rejection, ASR and zapline steps
        (chunks of 150 s, no adaptive limit). The Methods' tools are MATLAB toolboxes.
      - Strides are resampled to 100 points by linear interpolation (Methods, linearly resampled), and
        the wavelets run on the continuous data of each condition.
      - The stored gait events are used as they are, as the criterion asks, although those of sub-011
        and sub-017 are not on the EEG's clock. A variant corrects them.
      - Channel rejection draws random subsets of channels. Its seed is that of gpm-cz-pattern-all-conditions,
        shared by the EEG claims; permutations and k-means use the claim's own seed. Each seed was also
        run with 1000, 2000, 3000 and 4000 added.
  - claim: ersp-cz-power-decreases
    outcome: not_reproduced
[... 369 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/jacobsen-2022-mobile.yaml'))
for c in d['claims']:
    if c['id'] in ('eeg-preprocessing-yield','gpm-cz-pattern-all-conditions','gpm-terrain-effect','gpm-terrain-cluster','gpm-no-task-effect','gpm-no-interaction','terrain-cluster-topography','supp-pipeline-comparison','ersp-cz-power-decreases','gpm-beta-topography'):
        print('##',c['id']); print({k:v for k,v in c.items() if k in('statement','expected','criterion','data','seed')},'\n')
E
ls ~/.cache 2>/dev/null; which octave matlab uv; ls $TMPDIR
```

```
Wed Dec 30 05:32:12 UTC 2026
## eeg-preprocessing-yield
{'statement': 'Preprocessing removed two channels and kept 58 independent components per participant on average, and left 193 artifact-free gait cycles per participant and condition (ST even 211, DT even 225, ST uneven 171, DT uneven 166).', 'expected': [{'quantity': 'mean number of channels removed per participant', 'value': 2, 'tolerance': 0.5, 'unit': 'channels'}, {'quantity': 'mean number of independent components kept per participant', 'value': 58, 'tolerance': 5.8, 'unit': 'components'}, {'quantity': 'mean number of gait cycles kept, all conditions', 'value': 193, 'tolerance': 19.3, 'unit': 'gait cycles'}, {'quantity': 'mean number of gait cycles kept, ST even', 'value': 211, 'tolerance': 21.1, 'unit': 'gait cycles'}, {'quantity': 'mean number of gait cycles kept, DT even', 'value': 225, 'tolerance': 22.5, 'unit': 'gait cycles'}, {'quantity': 'mean number of gait cycles kept, ST uneven', 'value': 171, 'tolerance': 17.1, 'unit': 'gait cycles'}, {'quantity': 'mean number of gait cycles kept, DT uneven', 'value': 166, 'tolerance': 16.6, 'unit': 'gait cycles'}], 'criterion': "The EEG processing is that of gpm-cz-pattern-all-conditions. A gait cycle is kept when it is plausible (stride-time-terrain) and no sample exceeds the amplitude threshold, with both readings of the threshold given there run. The tolerance on the channels is 0.5 because the paper gives that mean as a whole number. The analysis code's own count of kept cycles starts at one, so it is one too high. Reproduced when all means are within tolerance under one reading of the threshold; partially reproduced when four to six of the seven are."} 

## gpm-cz-pattern-all-conditions
{'statement': 'In all four conditions, gait-phase related power modulations (GPMs) at Cz alternate over the gait cycle, with theta (6 to 8 Hz) and alpha/mu (10 to 16 Hz) power increasing during double support and decreasing during single support, and beta (20 to 40 Hz) power
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/src && cd $TMPDIR/src
B=https://raw.githubusercontent.com/NadineJac/gaitEEG_task_terrain/v1.0.1
curl -s "https://api.github.com/repos/NadineJac/gaitEEG_task_terrain/git/trees/v1.0.1?recursive=1" | grep '"path"' | head -80
for f in clean_channels.m clean_artifacts.m clean_flatlines.m; do curl -s -o $f https://raw.githubusercontent.com/sccn/clean_rawdata/2.3/$f; wc $f; done
curl -s https://api.github.com/repos/sccn/clean_rawdata/tags | grep '"name"'
curl -s -o statcondfieldtrip.m https://raw.githubusercontent.com/sccn/eeglab/2020.0/functions/statistics/statcondfieldtrip.m; wc statcondfieldtrip.m; grep -n "tail\|alpha" statcondfieldtrip.m
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('executed/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb'))
for i,c in enumerate(n['cells']):
    if c['cell_type']!='code': continue
    t=''
    for o in c['outputs']:
        t+=''.join(o.get('text',o.get('data',{}).get('text/plain',[]) if o['output_type']!='error' else o['traceback']))
    if i in (3,9,39,40,42,49,52,55,58,64,67,77,101,103,106,109): print(f'\n### [{i}] {c["metadata"].get("tags")}\n{t[:9000]}')
E
cat executed/jacobsen-2022-mobile/result.json | head -30
```

```
<persisted-output>
Output too large (33.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/76bb6147-9efe-4c6a-9f32-f1256411a1e4/tool-results/byyw30uye.txt

Preview (first 2KB):
### [3] ['sanity']
Participants: 19 ; gender {'F': 13, 'M': 6} ; age 24.6 +/- 3.8 (19 to 32), handedness ['R']
Paper: 19 analysed, 13 female, 6 male, age 25 +/- 4.

subject  sidecar_s  channels  file_s  events  last_event_s  standing_s  easy_s  easy_button_s  difficult_s  difficult_button_s  RHS                                 id
sub-001     3000.1        67  3000.1    4496        3000.1       240.0   204.6          229.6        169.7               192.8  750 MD5E-s402013936--514acb8dfd58d.fdt
sub-002     3586.2        67  3586.2    5004        3586.2       240.0   263.0          272.4        221.3               229.0  874 MD5E-s480552944--e2ca1c3d5fc29.fdt
sub-003     3312.6        67  3312.6    4537        3312.6       240.0   226.1          233.5        190.6               197.5  805 MD5E-s443886524--62d4aead5ab9d.fdt
sub-004     3172.9        67  3172.9    4624        3172.9       240.0   238.7          267.1        211.7               213.1  831 MD5E-s425168868--603ead1fd491f.fdt
sub-005     3326.7        67  3326.7    5142        3326.7       240.0   242.6          254.3        224.2               230.5  883 MD5E-s445779140--af52a27f3cf72.fdt
sub-006     3372.8        67  3372.8    4562        3372.8       240.0   275.8          276.2        339.9               252.3  952 MD5E-s451953592--c5b3dc921a90b.fdt
sub-007     3326.7        67  3326.7    5142        3326.7       240.0   242.6          254.3        224.2               230.5  883 MD5E-s445779140--af52a27f3cf72.fdt
sub-008     3372.8        67  3372.8    5267        3372.8       240.0   275.8          276.2        339.9               252.3  963 MD5E-s451953592--c5b3dc921a90b.fdt
sub-009     3438.9        67  3438.9    5379        3438.9       240.0   243.6          258.7     
[... 2 more lines not kept]
```

**Agent**

The verifier is right on the cluster test's `correcttail = 'alpha'`. Next I'm checking the biggest open item, the doubled channel rejection, against clean_rawdata's source.

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/76bb6147-9efe-4c6a-9f32-f1256411a1e4/tool-results/byyw30uye.txt | tail -c +2800 | head -c 31000 | cut -c1-420
```

```
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/76bb6147-9efe-4c6a-9f32-f1256411a1e4/tool-results/b5whl2qui.txt

Preview (first 2KB):
032 MD5E-s451062760--3d1589d15480d.fdt
sub-016     3492.3        67  3492.3    4613        3492.3       240.0   333.7          310.1        237.8               256.5  826 MD5E-s467968736--4246b992b11ce.fdt
sub-017     2730.1        67  2730.1    5904        2730.1       240.0   224.5          323.6        192.8               215.9  842 MD5E-s365831256--747bfe5ccfed2.fdt
sub-018     3260.8        67  3552.8    6111        3260.7       240.0   262.4          264.4        213.6               223.2  800 MD5E-s476070668--06ed653129da4.fdt
sub-019     3554.7        67   810.2    4450        3554.7       240.0   241.4          255.4        202.2               217.6  748 MD5E-s108569620--dd2dbef267de1.fdt

Units: microvolts and seconds in the sidecars; EEG at 500 Hz. Block lengths are 2.8 to 5.7 min of walking and 4 min of standing.


### [9] ['finding-gait-event-clock']
recording  lock ST even  lock DT even  lock ST uneven  lock DT uneven  lock, events 10 s late  lag ST even  lag DT even  lag ST uneven  lag DT uneven
  sub-001          0.83          0.84            0.73            0.79                    0.13         0.00         0.00           0.00           0.00
  sub-002          0.90          0.90            0.83            0.82                    0.19         0.00         0.00           0.00           0.00
  sub-003          0.92          0.92            0.87            0.85                    0.17         0.00         0.00           0.00           0.00
  sub-004          0.86          0.83            0.75            0.78                    0.14         0.02         0.02           0.00           0.00
  sub-007          0.83          0.82            0.72            0.72                    0.15         0.02         0.02           0.02      
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/src
B=https://raw.githubusercontent.com/NadineJac/gaitEEG_task_terrain/v1.0.1
for f in task_prep_ICA.m task_ERSP_stats.m codebase/ASR.m codebase/visChanRej.m naj_neurCorGait_config.m; do curl -s -o $(basename $f) $B/$f; done
cat task_prep_ICA.m ASR.m
grep -n "chan\|rej\|flat\|line" naj_neurCorGait_config.m | head -40
git ls-remote --tags https://github.com/sccn/clean_rawdata | head -40
curl -s "https://api.github.com/repos/sccn/clean_rawdata/commits?path=clean_channels.m&per_page=40" | grep -E '"date"|"message"|^    "sha"' | head -90
sed -n 140,335p statcondfieldtrip.m; cat task_ERSP_stats.m | head -150
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/src; R=https://raw.githubusercontent.com/sccn/clean_rawdata
for c in d79d2c86ffdda9719d9bb26f72692ba5477e0260 c45c1219875ec8006a565ba587faccb58a676b5f; do curl -s -o cc_${c:0:6}.m $R/$c/clean_channels.m; done
C=d79d2c86ffdda9719d9bb26f72692ba5477e0260
sed -n 60,400p cc_d79d2c.m; echo =======DIFF; diff cc_d79d2c.m cc_c45c12.m
for f in private/sphericalSplineInterpolate.m private/design_fir.m private/filtfilt_fast.m private/design_kaiser.m private/window_func.m clean_flatlines.m clean_artifacts.m; do curl -s -o $(basename $f) $R/$C/$f; done
cat sphericalSplineInterpolate.m design_fir.m filtfilt_fast.m; grep -v "^%" clean_flatlines.m
grep -n "clean_channels\|clean_flat\|location" -A3 clean_artifacts.m
```

```
% USA

if ~exist('corr_threshold','var') || isempty(corr_threshold) corr_threshold = 0.8; end
if ~exist('noise_threshold','var') || isempty(noise_threshold) noise_threshold = 4; end
if ~exist('window_len','var') || isempty(window_len) window_len = 5; end
if ~exist('max_broken_time','var') || isempty(max_broken_time) max_broken_time = 0.4; end
if ~exist('num_samples','var') || isempty(num_samples) num_samples = 50; end
if ~exist('subset_size','var') || isempty(subset_size) subset_size = 0.25; end

subset_size = round(subset_size*size(signal.data,1)); 

% flag channels
if max_broken_time > 0 && max_broken_time < 1  %#ok<*NODEF>
    max_broken_time = size(signal.data,2)*max_broken_time;
else
    max_broken_time = signal.srate*max_broken_time;
end

signal.data = double(signal.data);
[C,S] = size(signal.data);
[... 419 more lines not kept]
```

**Agent calls Bash**

```bash
pip list 2>/dev/null | grep -i "mne\|asrpy\|oct2py"; ls executed/jacobsen-2022-mobile -la; ls -d .venv ~/.cache/uv $TMPDIR/* 2>/dev/null; sed -n 1,60p tools/entry.py; python3 - <<'E'
import json
n=json.load(open('executed/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb'))
for i in (39,40,42,49,52,55,58,101,103,106,109):
    c=n['cells'][i]; print('###',i); print(''.join(''.join(o.get('text',[])) for o in c['outputs'])[:6500])
E
```

```
total 908
drwxr-xr-x 3 runner runner   4096 Dec 30 05:06 .
drwxr-xr-x 3 runner runner   4096 Dec 30 05:31 ..
-rw-r--r-- 1 runner runner    335 Dec 30 05:06 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 30 04:28 .venv
-rw-r--r-- 1 runner runner 905753 Dec 30 05:06 reproduce_jacobsen_2022_mobile.ipynb
-rw-r--r-- 1 runner runner    189 Dec 30 05:06 result.json
/tmp/claude-1001/-home-runner-work--temp
/tmp/claude-1001/-home-runner-work-encore-registry-encore-registry
/tmp/claude-1001/bash-edit-diff
/tmp/claude-1001/plugin-tool-staging
/tmp/claude-1001/src
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/src; B=https://raw.githubusercontent.com/NadineJac/gaitEEG_task_terrain/v1.0.1
for f in naj_neurCorGait_info.mat naj_neurCorGait_cfg.mat cfg_depT_surface.mat cfg_depT_interaction.mat dummy_data_BS_headmodel.set naj_neurCorGait_info.m; do curl -s -O $B/$f; done; ls -la
PY=executed/jacobsen-2022-mobile/.venv/bin/python
ls $PY && $PY -I - <<'E'
from scipy.io import loadmat
import numpy as np
def show(o,d=0,name=''):
    if hasattr(o,'_fieldnames'):
        for f in o._fieldnames: show(getattr(o,f),d+1,name+'.'+f)
    elif isinstance(o,np.ndarray) and o.dtype==object and o.size<30:
        for i,x in enumerate(o.ravel()): show(x,d+1,name+f'[{i}]')
    else: print(name, str(o)[:200].replace('\n',' '))
for f in ('naj_neurCorGait_info.mat','cfg_depT_surface.mat','cfg_depT_interaction.mat'):
    m=loadmat(f,squeeze_me=True,struct_as_record=False)
    for k,v in m.items():
        if not k.startswith('__'): show(v,0,f[:12]+':'+k)
E
grep -v "^%" naj_neurCorGait_info.m | head -40; date -u
```

```
total 12820
drwxr-xr-x 2 runner runner     4096 Dec 30 05:32 .
drwx------ 7 runner runner     4096 Dec 30 05:32 ..
-rw-r--r-- 1 runner runner      648 Dec 30 05:32 ASR.m
-rw-r--r-- 1 runner runner     9561 Dec 30 05:32 cc_c45c12.m
-rw-r--r-- 1 runner runner     9452 Dec 30 05:32 cc_d79d2c.m
-rw-r--r-- 1 runner runner      539 Dec 30 05:32 cfg_depT_interaction.mat
-rw-r--r-- 1 runner runner      542 Dec 30 05:32 cfg_depT_surface.mat
-rw-r--r-- 1 runner runner    15217 Dec 30 05:32 clean_artifacts.m
-rw-r--r-- 1 runner runner       14 Dec 30 05:32 clean_channels.m
-rw-r--r-- 1 runner runner     3585 Dec 30 05:32 clean_flatlines.m
-rw-r--r-- 1 runner runner     1954 Dec 30 05:32 design_fir.m
-rw-r--r-- 1 runner runner     1626 Dec 30 05:32 design_kaiser.m
-rw-r--r-- 1 runner runner 10177968 Dec 30 05:32 dummy_data_BS_headmodel.set
-rw-r--r-- 1 runner runner     2349 Dec 30 05:32 filtfilt_fast.m
-rw-r--r-- 1 runner runner  2801336 Dec 30 05:32 naj_neurCorGait_cfg.mat
-rw-r--r-- 1 runner runner     5582 Dec 30 05:32 naj_neurCorGait_config.m
-rw-r--r-- 1 runner runner      276 Dec 30 05:32 naj_neurCorGait_info.m
-rw-r--r-- 1 runner runner      276 Dec 30 05:32 naj_neurCorGait_info.mat
-rw-r--r-- 1 runner runner     5226 Dec 30 05:32 sphericalSplineInterpolate.m
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jacobsen-2022-mobile; PY=../../executed/jacobsen-2022-mobile/.venv/bin/python; cat > $TMPDIR/pos.py <<'E'
import sys; sys.path.insert(0,'.')
import gaiteeg as g, numpy as np, io, json
from scipy.io import loadmat
F=g.list_files(g.VERSION); E=g.list_files(g.EARLIER)
base=None
import hashlib
for i in range(1,20):
    s=f'sub-{i:03d}'
    d=g.read_table(g.recording(F,s,'electrodes.tsv'))
    p=d[['x','y','z']].to_numpy(float)[:64]
    if base is None: base=p; print(d.head(70).to_string())
    print(s,len(d),np.abs(p-base).max())
print([k for k in F if 'sub-001' in k])
print(g.get(next(v for k,v in F.items() if k.startswith('sub-001') and k.endswith('coordsystem.json'))['urls'][0]).decode())
print(g.get(g.recording(F,'sub-001','eeg.json')['urls'][0]).decode())
E
$PY $TMPDIR/pos.py; $PY -I - <<'E'
import os
from scipy.io import loadmat
import numpy as np
m=loadmat(os.environ['TMPDIR']+'/src/dummy_data_BS_headmodel.set',squeeze_me=True,struct_as_record=False)
e=m.get('EEG',None); e=e if e is not None else type('o',(),m)
print([ (c.labels,c.X,c.Y,c.Z) for c in e.chanlocs][:26]); print(e.ref, e.nbchan)
E
```

```
name     x     y     z
0     Fp1  0.95  0.31  0.00
1      Fz  0.71 -0.00  0.71
2      F3  0.67  0.55  0.50
3      F7  0.59  0.81  0.00
4      F9  0.54  0.74 -0.39
5     FT9  0.28  0.88 -0.39
6     FC1  0.37  0.36  0.86
7      C3  0.00  0.71  0.71
8      T7  0.00  1.00  0.00
9     TP9 -0.28  0.88 -0.39
10    CP5 -0.33  0.87  0.36
11    CP1 -0.37  0.36  0.86
12     Pz -0.71 -0.00  0.71
13     P3 -0.67  0.55  0.50
14     P7 -0.59  0.81  0.00
15     O1 -0.95  0.31  0.00
16     Oz -1.00 -0.00  0.00
17     O2 -0.95 -0.31  0.00
18     P4 -0.67 -0.55  0.50
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jacobsen-2022-mobile; cat > $TMPDIR/bad.py <<'E'
import sys,os; sys.path.insert(0,'.')
import gaiteeg as g, numpy as np, json, zlib, time
from scipy import signal, interpolate
from concurrent.futures import ProcessPoolExecutor
os.environ['OMP_NUM_THREADS']='1'
SEED=zlib.crc32(b"jacobsen-2022-mobile/gpm-cz-pattern-all-conditions")
def kspl(src,dst):
    def G(c):
        a,b=np.ones_like(c),c.copy(); s=3*b/2**4.
        for n in range(2,501):
            a,b=b,((2*n-1)*c*b-(n-1)*a)/n; s+=(2*n+1)*b/(n*n+n)**4.
        return s/(4*np.pi)
    src=src/np.linalg.norm(src,axis=1,keepdims=True); dst=dst/np.linalg.norm(dst,axis=1,keepdims=True)
    n=len(src); C=np.ones((n+1,n+1)); C[:n,:n]=G(src@src.T)+1e-5*np.eye(n); C[n,n]=0
    return np.c_[G(dst@src.T),np.ones(len(dst))]@np.linalg.pinv(C)[:,:n]
def port(x,pos,rng):
    x=x.astype(float); n=len(x); nfft=512
    F=interpolate.PchipInterpolator(np.round(np.array([0,90/250,100/250,1])*nfft),[1,1,0,0])(np.arange(nfft+1))
    F=F*np.exp(-50j*np.pi*np.arange(nfft+1)/nfft); B=np.fft.ifft(np.r_[F,F[-2:0:-1].conj()]).real[:101]*(0.54-0.46*np.cos(2*np.pi*np.arange(101)/100))
    X=signal.oaconvolve(x,np.convolve(B,B[::-1])[None],'same',axes=1)
    mad=lambda a:np.median(np.abs(a-np.median(a,-1,keepdims=True)),-1)
    r=mad(x-X)/mad(X); z=(r-np.median(r))/(mad(r)*1.4826)
    P=np.zeros((50,n,n))
    for k in range(50):
        i=rng.choice(n,16,replace=False); P[k][:,i]=kspl(pos[i],pos)
    W=len(range(0,x.shape[1]-1250,1250)); c=np.zeros((n,W))
    for w in range(W):
        s=X[:,w*1250:(w+1)*1250]; Y=np.partition(P@s,24,axis=0)[24]
        c[:,w]=(s*Y).sum(1)/np.sqrt((s**2).sum(1)*(Y**2).sum(1))
    return c,z
def run(job):
    ev,pos=job['events'],job['pos']
    t0=ev.onset[ev.name=="start_restEEG"].iloc[0]-60 if False else ev.onset[ev["name"]=="start_restEEG"].iloc[0]-60
    x=g.load_eeg(job['fdt'],job['n_chan'],t0,min(ev.onset.max(),job['duration']-.1))
    x=signal.resample_poly(x-x[:,:1],1,2,axis=1).astype(np.float32); x=g.fir(g.highpass(x,.2),56,67.5,'low')
    own=g.bad_channels(x,pos,np.random.default_rng(SEED)); c,z=port(x,pos,np.random.default_rng(SEED))
    return own,c,z,x.std(1),t0
if __name__=='__main__':
    F=g.list_files(g.VERSION); subs=sys.argv[1:]
    J=g.make_jobs(F,None,subs,{},[SEED]); t=time.time(); out={}
    with ProcessPoolExecutor(3) as p:
        for s,(own,c,z,sd,t0) in zip(subs,p.map(run,J.values())):
            L=np.array(J[s]['labels']); sh=(c<.8).mean(1); bad=(sh>.4)|(z>4)
            print(s,'own',list(L[own]),'| port',list(L[bad]),'| >.4:',(sh>.4).sum(),'z>4:',(z>4).sum(), round(time.time()-t))
            print('   top share',' '.join(f"{L[i]} {sh[i]:.2f}" for i in np.argsort(-sh)[:14]),'| top z',' '.join(f"{L[i]} {z[i]:.1f}" for i in np.argsort(-z)[:6]),flush=True)
            out[s]=c; np.savez(os.environ['TMPDIR']+f'/c_{s}.npz',c=c,z=z,sd=sd,t0=t0)
E
OMP_NUM_THREADS=1 time ../../executed/jacobsen-2022-mobile/.venv/bin/python $TMPDIR/bad.py sub-001 sub-002 sub-003 sub-004 sub-007 sub-008 sub-010 sub-011 sub-012 sub-013 sub-014 sub-015 sub-016 sub-017 sub-018
```

```
sub-001 own [np.str_('Fz'), np.str_('FC1'), np.str_('PO8')] | port [np.str_('Fz'), np.str_('FC1'), np.str_('PO8')] | >.4: 3 z>4: 0 35
   top share Fz 0.94 PO8 0.92 FC1 0.52 F10 0.29 F9 0.22 TP9 0.11 F3 0.11 C3 0.10 C1 0.08 FT7 0.08 P7 0.07 Oz 0.06 FC3 0.05 P8 0.05 | top z P7 3.5 PO9 3.2 T8 3.1 P9 3.1 P10 3.0 TP7 2.7
sub-002 own [np.str_('TP9'), np.str_('Pz')] | port [np.str_('TP9'), np.str_('Pz')] | >.4: 1 z>4: 1 35
   top share Pz 0.45 F9 0.26 Fz 0.24 F10 0.24 FC1 0.22 Cz 0.21 FC4 0.11 F3 0.10 F4 0.08 C4 0.05 CPz 0.05 I2 0.04 FT10 0.04 TP10 0.03 | top z TP9 4.5 TP10 3.7 T7 2.0 TP8 1.8 PO10 1.7 T8 1.4
sub-003 own [np.str_('F9'), np.str_('T7'), np.str_('TP9'), np.str_('TP10'), np.str_('TP7')] | port [np.str_('F9'), np.str_('T7'), np.str_('TP9'), np.str_('TP10'), np.str_('TP7')] | >.4: 1 z>4: 4 37
   top share F9 0.65 F10 0.36 C1 0.22 Cz 0.21 C3 0.20 FC1 0.10 Fz 0.09 CP2 0.06 C2 0.05 FC2 0.04 TP9 0.02 TP10 0.02 FT10 0.02 CPz 0.01 | top z TP10 8.8 TP7 5.1 T7 4.9 TP9 4.3 PO9 2.8 I1 2.7
sub-004 own [np.str_('F9'), np.str_('FC1'), np.str_('T7'), np.str_('T8')] | port [np.str_('F9'), np.str_('FC1'), np.str_('T7'), np.str_('T8')] | >.4: 2 z>4: 2 63
   top share F9 0.45 FC1 0.41 C1 0.33 T8 0.32 C3 0.25 Cz 0.23 T7 0.21 PO3 0.19 F7 0.19 F10 0.13 Fz 0.09 I1 0.06 C6 0.06 Pz 0.05 | top z T7 7.4 T8 6.4 F9 2.3 FT8 2.3 I1 2.3 I2 1.9
sub-007 own [np.str_('Fz'), np.str_('TP7'), np.str_('C2'), np.str_('F6')] | port [np.str_('Fz'), np.str_('TP7'), np.str_('C2'), np.str_('F6')] | >.4: 4 z>4: 0 63
   top share Fz 0.72 TP7 0.50 C2 0.49 F6 0.42 T8 0.36 FC1 0.34 FC2 0.29 C6 0.29 PO8 0.28 C4 0.24 TP8 0.21 FC4 0.19 PO7 0.17 F9 0.17 | top z T7 3.6 P9 2.0 TP9 1.9 TP8 1.7 TP7 1.6 T8 1.6
sub-008 own [np.str_('F9'), np.str_('T7'), np.str_('TP10'), np.str_('CP2'), np.str_('F10'), np.str_('FC3'), np.str_('TP7'), np.str_('I2'), np.str_('FC4')] | port [np.str_('F9'), np.str_('T7'), np.str_('TP10'), np.str_('CP2'), np.str_('F10'), np.str_('FC3'), np.str_('TP7'), np.str_('I2'), np.str_('FC4')] | >.4: 7 z
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/src; grep -n -i "maxbad\|MaxBroken" clean_artifacts.m; sed -n 130,200p clean_artifacts.m; sed -n 28,48p naj_neurCorGait_config.m
R=https://raw.githubusercontent.com/sccn/clean_rawdata; curl -s "https://api.github.com/repos/sccn/clean_rawdata/commits?path=clean_artifacts.m&per_page=40" | grep -E '^    "sha"|"message"'
for c in c45c1219875ec8006a565ba587faccb58a676b5f v2.13; do echo $c; curl -s $R/$c/clean_artifacts.m | grep -n -i "maxbad"; done
for f in pop_clean_rawdata.m clean_asr.m; do curl -s -O $R/d79d2c86ffdda9719d9bb26f72692ba5477e0260/$f; done; grep -n -i "maxbad\|clean_artifacts" pop_clean_rawdata.m
grep -n "exist(" clean_asr.m
cd  grep -n -i "clean_rawdata\|two channels\|EEGLAB (" paper/*.txt | head
python3 - <<'E'
import numpy as np,glob,os
for mb in (.4,.5):
    print(mb,[int((((np.load(f)['c']<.8).mean(1)>mb)|(np.load(f)['z']>4)).sum()) for f in sorted(glob.glob(os.environ['TMPDIR']+'/c_sub*'))])
E
```

Result: the fetched text is not kept.

**Agent**

I found the main cause. The attempt used `clean_channels`' own default of 40% broken time, but the authors call it through `pop_clean_rawdata`, which passes 50%. I'll measure the effect next.

**Agent calls Bash**

```bash
cd  executed/jacobsen-2022-mobile/.venv/bin/python - <<'E'
import numpy as np,glob,os
R={}
for mb in (.4,.5):
    v=[]
    for f in sorted(glob.glob(os.environ['TMPDIR']+'/c_sub*')):
        d=np.load(f); v.append(int((((d['c']<.8).mean(1)>mb)|(d['z']>4)).sum()))
    print(mb,v,np.mean(v))
print('line noise only',[int((np.load(f)['z']>4).sum()) for f in sorted(glob.glob(os.environ['TMPDIR']+'/c_sub*'))])
print('corr .5 only',[int(((np.load(f)['c']<.8).mean(1)>.5).sum()) for f in sorted(glob.glob(os.environ['TMPDIR']+'/c_sub*'))])
E
date -u; git status --short | head; sed -n 1,60p executed/jacobsen-2022-mobile/.venv/lib/python3.13/site-packages/asrpy/asr.py | head -5; grep -n "def \|default\|min_clean\|blocksize" executed/jacobsen-2022-mobile/.venv/lib/python3.13/site-packages/asrpy/asr.py | head -60
```

```
0.4 [3, 2, 5, 4, 4, 9, 2, 4, 3, 1, 6, 6, 4, 5, 7] 4.333333333333333
0.5 [3, 1, 5, 2, 2, 5, 1, 2, 2, 1, 6, 6, 3, 4, 7] 3.3333333333333335
line noise only [0, 1, 4, 2, 0, 2, 0, 0, 0, 0, 0, 4, 1, 2, 5]
corr .5 only [3, 0, 1, 0, 2, 3, 1, 2, 2, 1, 6, 2, 2, 2, 2]
Wed Dec 30 05:36:32 UTC 2026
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
# Authors:  Dirk Gütlin <[removed: an e-mail address]>
#           Nicolas Barascud
#
# License: BSD (3-clause)
"""
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "github\|pipeline comparison\|task_gaitERSP_cluster\|pop_subcomp" claims/jacobsen-2022-mobile.yaml | cut -c1-300 | head -20
cd $TMPDIR/src; curl -s "https://api.github.com/users/NadineJac/repos?per_page=100" | grep '"full_name"'
B=https://raw.githubusercontent.com/NadineJac/gaitEEG_task_terrain/v1.0.1
for f in plot_ERSP_stats.m task_clusterEffectSize.m; do curl -s -O $B/$f; done; grep -n "0.05\|alpha\|pcond\|pgroup\|pinter\|< *\.05" plot_ERSP_stats.m task_clusterEffectSize.m
curl -s -o asr_calibrate.m https://raw.githubusercontent.com/sccn/clean_rawdata/d79d2c86ffdda9719d9bb26f72692ba5477e0260/private/asr_calibrate.m; grep -n "exist(" asr_calibrate.m; sed -n 160,240p clean_asr.m
curl -s -o ftmc.m https://raw.githubusercontent.com/fieldtrip/fieldtrip/20200607/ft_statistics_montecarlo.m; grep -n "correcttail" -A3 ftmc.m | head -90
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat questions/jacobsen-2022.yaml | head -30; grep -n "verifications:" -A60 attempts/jacobsen-2022-01.yaml | head -90; grep -n '"verifications"' -A75 schemas/attempt*.json | head -120; grep -n "^    asr\|def asr_process" -A3 executed/jacobsen-2022-mobile/.venv/lib/python3.13/site-packages/asrpy/asr.py; sed -n 535,662p executed/jacobsen-2022-mobile/.venv/lib/python3.13/site-packages/asrpy/asr.py
```

```
# Questions from attempt jacobsen-2022-02 (author revisions after verifier rounds 1 and 2, 2026-12-17) about
# the claims file claims/jacobsen-2022.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
paper: doi:10.1016/j.crmeth.2022.100221
questions:
- claim: figs4-nonresponsive-cells
  asked: 2026-12-17
  question: The claim expects a head direction score of 0.81 and a mean vector length of 0.90 for T4
    C16, and its criterion computes both "as in Rowland et al. (2018), as the STAR Methods state".
    Rowland et al. (2018) define the head direction score as the mean vector length (their Methods
    heading is "Mean vector length (head-direction score)"), so the method the criterion names gives
    one value for both. Should the claim or its criterion say which measure the 0.81 is, or treat the
    two printed values as coming from a method the paper does not define?
  passage: Figure S4 and its legend (head direction score 0.81, mean vector length 0.90, peak rate
    9.02 Hz for T4 C16); STAR Methods, Analysis of electrophysiology data, which cite Rowland et al.
    (2018) for the head direction score and the mean vector length; Rowland et al. (2018), eLife 7,
    e36664, Methods, "Mean vector length (head-direction score)".
  why: Under the criterion's method one number must match both 0.81 +/- 0.081 and 0.90 +/- 0.09.
    The tuning curve of the linked code gives 0.912, which matches the second and not the first, so
    the claim cannot be reproduced in full whatever the data hold. In the notebook the mean vector
[... 279 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/src; B=https://raw.githubusercontent.com/NadineJac/gaitEEG_postICAopt/b05a668
curl -s "https://api.github.com/repos/NadineJac/gaitEEG_postICAopt/git/trees/b05a668?recursive=1" | grep '"path"'
curl -s -o tgc.m $B/task_gaitERSP_cluster.m; grep -n "pop_subcomp\|kpClust\|kpIC\|Clust" tgc.m
curl -s -o popsub.m https://raw.githubusercontent.com/sccn/eeglab/2020.0/functions/popfunc/pop_subcomp.m; sed -n 1,45p popsub.m; grep -n "keep\|nargin" popsub.m
executed/jacobsen-2022-mobile/.venv/bin/python - <<'E'
import inspect,picard
from picard import solver
s=inspect.getsource(picard.picard); i=s.find('Picard did not'); print(s[i-900:i+900])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/jacobsen-2022-mobile; cat > $TMPDIR/edit1.py <<'E'
p='gaiteeg.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''- Channel rejection by RANSAC (50 samples of 25% of channels, 5-s windows, at most 40% broken time):
  defaults of clean_rawdata 2.3.
''','''- Channel rejection by RANSAC (50 samples of 25% of channels, 5-s windows, at most 50% broken time):
  defaults of clean_rawdata 2.3 as the code calls it, through pop_clean_rawdata (task_prep_ICA.m).
  clean_artifacts.m passes ChannelCriterionMaxBadTime = 0.5 on; the 0.4 inside clean_channels.m only
  holds when that function is called alone.
''')
r('''def bad_channels(x, pos, rng):
    """clean_rawdata 2.3: flat for 5 s, RANSAC correlation below 0.8, line noise above 4 SD."""
''','''def bad_channels(x, pos, rng, broken=0.5):
    """clean_rawdata 2.3: flat for 5 s, RANSAC correlation below 0.8 in more than `broken` of the
    windows, line noise above 4 SD. Returns the rejected channels, each channel's share of windows
    below 0.8, and its line-noise z."""
''')
r('''    return flat | (flagged.mean(1) > 0.4) | (z > 4)
''','''    return flat | (flagged.mean(1) > broken) | (z > 4), flagged.mean(1), z


def clean_channels_port(x, pos, rng):
    """clean_channels.m of clean_rawdata 2.3 (commit d79d2c8) line by line, with its own filter design
    (design_fir.m) and spline (sphericalSplineInterpolate.m), to check bad_channels. Returns the share
    of windows below 0.8 and the line-noise z of each channel."""
    from scipy.interpolate import PchipInterpolator

    def legendre_sum(c):
        before, now, total = np.ones_like(c), c.copy(), 3 * c / 2 ** 4.
        for n in range(2, 501):
            before, now = now, ((2 * n - 1) * c * now - (n - 1) * before) / n
            total += (2 * n + 1) * now / (n * n + n) ** 4.
        return total / (4 * np.pi)

    def spherical(src, dest):
        n = len(src)
        c = np.ones((n + 1, n + 1))
        c[:n, :n], c[n, n] = legendre_sum(src @ src.T) + 1e-5 * np.eye(n), 0
        return np.column_stack([legendre_sum(dest @ src.T), np.ones(len(dest))]) @ np.linalg.pinv(c)[:, :n]
    x, n, nfft, win = x.astype(float), len(x), 512, 5 * FS
    h = PchipInterpolator(np.round(np.array([0, 90 / FS, 100 / FS, 1]) * nfft), [1, 1, 0, 0])(np.arange(nfft + 1))
    h = h * np.exp(-50j * np.pi * np.arange(nfft + 1) / nfft)
    h = np.fft.ifft(np.concatenate([h, h[-2:0:-1].conj()])).real[:101] * np.hamming(101)
    low = signal.oaconvolve(x, np.convolve(h, h[::-1])[None], "same", axes=1)
    mad = lambda a: np.median(np.abs(a - np.median(a, -1, keepdims=True)), -1)
    noise = mad(x - low) / mad(low)
    z = (noise - np.median(noise)) / (1.4826 * mad(noise))
    p = np.zeros((50, n, n))
    for k in range(50):
        pick = rng.choice(n, int(round(0.25 * n)), replace=False)
        p[k][:, pick] = spherical(pos[pick], pos)
    starts = range(0, x.shape[1] - win, win)
    below = np.zeros(n)
    for a in starts:
        s = low[:, a:a + win]
        y = np.sort(p @ s, axis=0)[24]
        below += (s * y).sum(1) / np.sqrt((s ** 2).sum(1) * (y ** 2).sum(1)) < 0.8
    return below / len(starts), z


def compare_asr(x, calibration, a, b, cutoff=20):
    """`asr` against asrpy's own processing loop on samples a to b, same calibration and step."""
    from asrpy import asr_calibrate, asr_process
    m, t = asr_calibrate(calibration.astype(float), FS, cutoff=cutoff)
    seg = x[:, a:b]
    mine = asr(seg, calibration, cutoff)[0].astype(float)
    ref = asr_process(np.concatenate([seg, 2 * seg[:, -1:] - seg[:, -2:-2 - FS // 4:-1]], 1).astype(float), FS, m, t,
                      stepsize=FS // 4, mem_splits=1)
    ref = ref[:, FS // 4:][:, :b - a]
    cut = slice(FS, ref.shape[1] - FS)                      # the first second holds the filter's start
    r = [np.corrcoef(u, v)[0, 1] for u, v in zip(mine[:, cut], ref[:, cut])]
    rms = lambda q: np.sqrt((q[:, cut] ** 2).mean())
    return {"r, median": np.median(r), "r, lowest channel": min(r), "rms difference / rms of what ASR removed": rms(mine - ref) / rms(seg[:, :ref.shape[1]] - ref)}
''')
r('''    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        settings''','''    with warnings.catch_warnings(record=True) as said:
        warnings.simplefilter("always")
        settings''')
r('''        w, n_iter = picard(z, w_init=w0, max_iter=100, **settings)[1::2]
''','''        said.clear()
        w, n_iter = picard(z, w_init=w0, max_iter=100, **settings)[1::2]
        left = [float(re.search(r"gradient norm : (\\S+?)\\.? ", str(m.message))[1]) for m in said if "did not converge" in str(m.message)]
''')
r('''"n_iter": (n_first, n_iter),
''','''"n_iter": (n_first, n_iter),
            "gradient": left[0] if left else None,  # None: below the tolerance of 0.001
''')
r('''        bads = [bad_channels(x, pos, np.random.default_rng(s)) for s in draws]
''','''        checks = [bad_channels(x, pos, np.random.default_rng(s)) for s in draws]
        bads = [c[0] for c in checks]
''')
r('''"strides": job["strides"], "versions": {}}
        done = {}''','''"strides": job["strides"], "versions": {}, "below": checks[0][1], "line_z": checks[0][2]}
        if job.get("compare"):
            out["port"] = clean_channels_port(x, pos, np.random.default_rng(draws[0]))
            i, k = (int((v - t0) * FS) for v in stand)
            a = int((seg["ST uneven"][0] - t0) * FS)
            out["asr_check"] = compare_asr(x[~bads[0]], x[~bads[0]][:, i:k], a, a + 60 * FS)
        done = {}''')
r('''cluster-forming p 0.05, maximum summed t, sign flips, two-sided p (criterion of
    gpm-terrain-effect). Returns''','''cluster-forming p 0.05, maximum summed t, sign flips, two-sided p (criterion of
    gpm-terrain-effect). The released code instead compares the p of one tail, half of this one, with
    0.05, since EEGLAB 2020.0 sets correcttail = 'alpha' (statcondfieldtrip.m), FieldTrip then leaves p
    undoubled, and plot_ERSP_stats.m thresholds that p. Returns''')
open(p,'w').write(s)
E
python3 $TMPDIR/edit1.py
cat > $TMPDIR/one.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,'.')
import gaiteeg as g, zlib, resource
if __name__=='__main__':
    S=zlib.crc32(b"jacobsen-2022-mobile/gpm-cz-pattern-all-conditions")
    F=g.list_files(g.VERSION); J=g.make_jobs(F,None,['sub-001'],{},[S]); J['sub-001']['compare']=True
    t=time.time(); r=g.process(J['sub-001']); print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
    import numpy as np
    print(r['bads'],r['ica']['n_iter'],r['ica']['gradient'],r['asr_check'],np.abs(r['port'][0]-r['below']).max(),np.abs(r['port'][1]-r['line_z']).max())
    print(np.sort(r['ica']['proba'][:,2])[::-1][:5])
E
../../executed/jacobsen-2022-mobile/.venv/bin/python $TMPDIR/one.py; date -u
```

```
[0;93m2026-12-30 05:38:36.300480510 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
117.46070647239685 3.197284 GB
[['Fz', 'FC1', 'PO8']] (46, 3) None {'r, median': np.float64(0.9999999999999997), 'r, lowest channel': np.float64(0.999999999999999), 'rms difference / rms of what ASR removed': np.float64(1.0756760137959442e-08)} 0.0 0.009551472105912229
[0.99896264 0.9586475  0.19381648 0.14263648 0.09623635]
Wed Dec 30 05:39:37 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/jacobsen-2022-mobile; cat > $TMPDIR/cache.py <<'E'
import sys,os,json,pickle,time; sys.path.insert(0,'.')
if __name__=='__main__':
    import matplotlib; matplotlib.use('Agg')
    n=json.load(open('reproduce_jacobsen_2022_mobile.ipynb')); ns={'__name__':'nb'}
    src=[''.join(c['source']) for c in n['cells']]
    for i in (1,3,7,9):
        exec(src[i],ns)
    g=ns['g']; J=ns['JOBS']
    J["sub-008"]["alt_strides"]=ns['TABLES']["sub-006"]
    for k in ns['SUSPECT']: J[k]["alt_strides"]=g.move(J[k]["strides"],ns['CLOCKS'][k])
    J["sub-001"]["compare"]=True
    t=time.time(); R=g.run_jobs(J); print('min',(time.time()-t)/60)
    pickle.dump(R,open(os.environ['TMPDIR']+'/results.pkl','wb'),protocol=4)
E
cp reproduce_jacobsen_2022_mobile.ipynb $TMPDIR/orig.ipynb
sed -i "s#open('reproduce_jacobsen_2022_mobile.ipynb')#open(os.environ['TMPDIR']+'/orig.ipynb')#" $TMPDIR/cache.py
../../executed/jacobsen-2022-mobile/.venv/bin/python $TMPDIR/cache.py 2>&1 | grep -v onnx | tail -25; date -u; ls -la $TMPDIR/results.pkl
```

**Agent calls Bash**

```bash
cd entries/jacobsen-2022-mobile; sleep 3; cat > $TMPDIR/edit2.py <<'E'
import json
p='reproduce_jacobsen_2022_mobile.ipynb'; n=json.load(open(p)); C=n['cells']
get=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def r(i,a,b):
    s=get(i); assert s.count(a)==1,(i,s.count(a),a); put(i,s.replace(a,b))
# sanity: channel order
put(3,get(3)+'''
from scipy.io import loadmat
template_set = loadmat(io.BytesIO(g.get(g.CODE_URL + "dummy_data_BS_headmodel.set")), squeeze_me=True, struct_as_record=False)
template_set = template_set["EEG"].chanlocs if "EEG" in template_set else template_set["chanlocs"]
KERNEL_ORDER = [c.labels for c in template_set]
orders = {s: g.read_table(g.recording(f, s, "channels.tsv"))["name"].tolist()[:64] for f, names in ((FILES, SUBJECTS), (EARLIER, ["sub-07", "sub-08", "sub-13", "sub-26"])) for s in names}
places = [g.read_table(g.recording(FILES, s, "electrodes.tsv")).iloc[:64] for s in SUBJECTS]
print("\\nThe 64 EEG channels are in the same order in the channel tables of", sum(o == orders["sub-001"] for o in orders.values()), "of", len(orders),
      "recordings; as in the authors' head model file (the order of the source kernel):", orders["sub-001"] == KERNEL_ORDER,
      "; as in the electrode table:", orders["sub-001"] == places[0]["name"].tolist(), "; electrode tables alike in", sum(q.equals(places[0]) for q in places), "of 19")''')
# clocks per condition after correction
r(9,'''same = g.read_events(''','''print("\\nPer condition after the correction (locking, then lag in shares of a stride):")
for k in SUSPECT:
    moved = g.move(JOBS[k]["strides"], CLOCKS[k])
    w = {c: g.stride_waveform(*HEAD[k], moved[moved.cond == c], points=50) for c in g.CONDS}
    print(k, "lock", {c: round(v[1], 2) for c, v in w.items()}, "lag", {c: g.circular_lag(unit(v[0]), template(k))[0] for c, v in w.items()})
print()
same = g.read_events(''')
r(39,'''RESULTS = g.run_jobs(JOBS)''','''JOBS["sub-001"]["compare"] = True                          # the rewritten steps against their originals
RESULTS = g.run_jobs(JOBS)''')
r(40,'''    "ICA high-pass 2 Hz": make''','''    "without sub-011, sub-017": make([s for s in DISTINCT if s not in SUSPECT]),
    "ICA high-pass 2 Hz": make''')
r(40,'''print(ic.to_string())''','''print(ic.to_string())
print("\\nWhy each channel was rejected (share of 5-s windows with a correlation below 0.8, limit 0.5; line-noise z, limit 4), and Fz where it was kept:")
for k, r in RESULTS.items():
    show = lambda i: f"{LABELS[i]} {r['below'][i]:.2f}/{r['line_z'][i]:.1f}"
    fz = LABELS.index("Fz")
    print(f"{k:9s}", ", ".join(show(LABELS.index(c)) for c in r["bads"][0]), "" if "Fz" in r["bads"][0] else f"| kept {show(fz)}")
one = RESULTS["sub-001"]
print("\\nsub-001, against clean_channels.m ported line by line: largest difference in the share of windows",
      f"{np.abs(one['port'][0] - one['below']).max():.3f}, in the line-noise z {np.abs(one['port'][1] - one['line_z']).max():.3f}")
print("sub-001, ASR of 60 s of walking against asrpy's own loop:", {k: float(f"{v:.3g}") for k, v in one["asr_check"].items()})
print("\\nICA: iterations on every fifth sample (limit 300), then on all (limit 100), the gradient left (tolerance 0.001), and the highest eye probabilities:")
fit = pd.DataFrame({k: {"iterations": r["ica"]["n_iter"], "gradient": "below 0.001" if r["ica"]["gradient"] is None else f"{r['ica']['gradient']:.4f}",
                        "eye probabilities": " ".join(f"{v:.2f}" for v in np.sort(r["ica"]["proba"][:, 2])[::-1][:5]),
                        "muscle 0.5 to 0.9": int(((r["ica"]["proba"][:, 1] >= .5) & (r["ica"]["proba"][:, 1] < .9)).sum())} for k, r in RESULTS.items()}).T
print(fit.to_string())''')
r(42,'''print("Under five seeds: mean''','''reasons = pd.DataFrame({k: {"by correlation": int((RESULTS[k]["below"] > .5).sum()), "by line noise": int((RESULTS[k]["line_z"] > 4).sum()), "with the limit at 0.4": int(((RESULTS[k]["below"] > .4) | (RESULTS[k]["line_z"] > 4)).sum())} for k in DISTINCT}).T
print("Channels removed, mean of the 15:", reasons.mean().round(2).to_dict(), "; Fz removed in", sum("Fz" in RESULTS[k]["bads"][0] for k in DISTINCT), "of 15 and", sum("Fz" in r["bads"][0] for r in RESULTS.values()), "of 19 recordings, Cz in", sum("Cz" in r["bads"][0] for r in RESULTS.values()))
print("Under five seeds: mean''')
# terrain effect
r(49,'''def first_cluster(''','''target = np.outer((TEST_F >= 18) & (TEST_F <= 34), (np.arange(1, 101) >= 2) & (np.arange(1, 101) <= 15))
def chosen(name, s, rng):
    found = [c for c in clusters(name, s, rng) if c["p"] < 0.05]
    return max(found, key=lambda c: (c["mask"] & target).sum()) if found else None
def effect(s, mask):
    x = contrasts(s)["terrain"][:, mask].mean(1)
    return x, x.mean() / x.std(ddof=1)
def first_cluster(''')
r(49,'''"significant clusters": n, "outcome"''','''"significant clusters": n, "p, one tail": r3(c[0]["p"] / 2) if c else 1.0, "outcome"''')
r(49,'''row["38-pair test, p"] = r3(q[0]["p"]); row["its cluster"] = extent(q[0])''','''row["38-pair test, p"] = r3(q[0]["p"]); row["38 pairs, one tail"] = r3(q[0]["p"] / 2); row["its cluster"] = extent(q[0])''')
put(49,get(49)+'''
def without(rows):
    out = {}
    for name, s in rows.items():
        c = clusters("terrain", s, np.random.default_rng(seed_of("gpm-terrain-effect")))
        beta = [x for x in c if (x["mask"] & target).any() and x["sum_t"] > 0]
        out[name] = {"smallest p": r3(c[0]["p"]), "its extent": extent(c[0]), "d in it": r3(effect(s, c[0]["mask"])[1]),
                     "p, beta cluster": r3(beta[0]["p"]) if beta else np.nan, "beta extent": extent(beta[0]) if beta else "none", "d, beta cluster": r3(effect(s, beta[0]["mask"])[1]) if beta else np.nan}
    return pd.DataFrame(out).T
print("\\nLeaving out one recording at a time (beta cluster = the positive cluster that touches 18 to 34 Hz at 2 to 15%, significant or not):")
LEFT_OUT = without({"none": MAIN, **{"without " + k: {"cond": np.delete(MAIN["cond"], i, 0)} for i, k in enumerate(DISTINCT)},
                    "without sub-011 and sub-017": VARIANTS["without sub-011, sub-017"],
                    **{f"only {k} corrected": make([m + "~" if m == k else m for m in DISTINCT]) for k in SUSPECT}, "both corrected": VARIANTS["gait clocks corrected"]})
print(LEFT_OUT.to_string())''')
r(52,'''target = np.outer((TEST_F >= 18) & (TEST_F <= 34), (np.arange(1, 101) >= 2) & (np.arange(1, 101) <= 15))
def chosen(name, s, rng):
    found = [c for c in clusters(name, s, rng) if c["p"] < 0.05]
    return max(found, key=lambda c: (c["mask"] & target).sum()) if found else None
def effect(s, mask):
    x = contrasts(s)["terrain"][:, mask].mean(1)
    return x, x.mean() / x.std(ddof=1)
''','')
r(64,'''"outcome": grade(top in AROUND["b"], False)}''','''"outcome": grade(top in AROUND["b"], False), "outcome, signed": grade(signed in AROUND["b"], False)}''')
r(77,'''fig, axes = plt.subplots''','''print("\\nThe two faults of the released code, one at a time, on the 15 recordings:")
print(pd.DataFrame({"neither (main)": decreases(MAIN, None), "rejected strides as zeros": decreases(make(DISTINCT, zero_rows=True), None),
                    "zapline output unused (and 2 Hz)": decreases(make(DISTINCT, version="nozap"), None),
                    "both, 350 microvolts": decreases(make(DISTINCT, version="nozap", zero_rows=True), None)}).T.to_string())
fig, axes = plt.subplots''')
r(103,'''print("\\n6 to 60 Hz:")''','''print("Mean absolute difference from the printed column without attenuation:", {p: r3((PRINTED[p] - PRINTED.raw).abs().mean()) for p in "ABCDE"}, "(printed);", {p: r3((table2(0)[p] - table2(0).raw).abs().mean()) for p in "ABCDE"}, "(here)")
print("\\n6 to 60 Hz:")''')
json.dump(n,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
python3 $TMPDIR/edit2.py; git diff --stat; tail -c 60 $TMPDIR/orig.ipynb | xxd | tail -2; tail -c 30 reproduce_jacobsen_2022_mobile.ipynb | xxd
```

```
sub-019*          0.88          0.89            0.78            0.80                    0.07         0.00         0.00           0.00           0.00

sub-011: the events fit the EEG file when moved by -0.60 s at the first stride and -0.92 s at the last (rate -0.03%); locking over all strides 0.14 before, 0.74 after; correlation with the others' mean stride 0.96 after
sub-017: the events fit the EEG file when moved by -4.73 s at the first stride and -1.13 s at the last (rate 0.36%); locking over all strides 0.01 before, 0.78 after; correlation with the others' mean stride 0.97 after
sub-011 has the same right heel strikes as sub-17 of 1.0.0: True
sub-003 289 s
sub-001 297 s
sub-002 320 s
sub-004 349 s
sub-008 558 s
sub-007 603 s
sub-010 311 s
sub-012 271 s
sub-013 255 s
sub-011 500 s
sub-014 328 s
sub-015 504 s
sub-016 391 s
sub-017 312 s
sub-005* 148 s
[... 7 more lines not kept]
```

```
entries/jacobsen-2022-mobile/gaiteeg.py            | 89 +++++++++++++++++++---
 .../reproduce_jacobsen_2022_mobile.ipynb           | 77 +++++++++++++++----
 2 files changed, 143 insertions(+), 23 deletions(-)
00000020: 3a20 342c 0a20 226e 6266 6f72 6d61 745f  : 4,. "nbformat_
00000030: 6d69 6e6f 7222 3a20 350a 7d0a            minor": 5.}.
00000000: 7422 3a20 342c 0a20 226e 6266 6f72 6d61  t": 4,. "nbforma
00000010: 745f 6d69 6e6f 7222 3a20 350a 7d0a       t_minor": 5.}.
```

**Agent calls Bash**

```bash
cd entries/jacobsen-2022-mobile; cat > $TMPDIR/dev.py <<'E'
import sys,os,json,pickle,time,io,contextlib,traceback; sys.path.insert(0,'.')
def main():
    import matplotlib; matplotlib.use('Agg')
    T=os.environ['TMPDIR']; n=json.load(open('reproduce_jacobsen_2022_mobile.ipynb')); ns={'__name__':'nb'}
    src=[''.join(c['source']) for c in n['cells']]
    import gaiteeg as g
    def cached(jobs): return pickle.load(open(T+'/results.pkl','rb'))
    g.run_jobs=cached
    def run(i,f):
        t=time.time(); b=io.StringIO()
        try:
            with contextlib.redirect_stdout(b): exec(compile(src[i],f'cell{i}','exec'),ns)
        except Exception: b.write(traceback.format_exc())
        f.write(f'\n### [{i}] {time.time()-t:.0f}s\n{b.getvalue()}'); f.flush()
    with open(T+'/o_0.txt','w') as f:
        for i in (1,3,7,9,11,13,18,39,40): run(i,f)
    pids=[]
    for name,cells in {'a':(42,46,49,52,55),'b':(49,52,58,61,64,67),'c':(49,52,64,67,71,74,77,80,83,86,89,92,95,98),'d':(101,103,106)}.items():
        pid=os.fork()
        if pid==0:
            with open(T+f'/o_{name}.txt','w') as f:
                for i in cells: run(i,f)
            os._exit(0)
        pids.append(pid)
    for p in pids: os.waitpid(p,0)
if __name__=='__main__': main()
E
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; time ../../executed/jacobsen-2022-mobile/.venv/bin/python $TMPDIR/dev.py; cat $TMPDIR/o_0.txt | cut -c1-330 | tail -n +3; free -g | head -2; date -u
```

```
real	2m35.724s
user	7m24.040s
sys	0m34.180s
ds003039 1.0.2: 160 files; 1.0.0: 136 files

### [3] 5s
Participants: 19 ; gender {'F': 13, 'M': 6} ; age 24.6 +/- 3.8 (19 to 32), handedness ['R']
Paper: 19 analysed, 13 female, 6 male, age 25 +/- 4.

subject  sidecar_s  channels  file_s  events  last_event_s  standing_s  easy_s  easy_button_s  difficult_s  difficult_button_s  RHS                                 id
sub-001     3000.1        67  3000.1    4496        3000.1       240.0   204.6          229.6        169.7               192.8  750 MD5E-s402013936--514acb8dfd58d.fdt
sub-002     3586.2        67  3586.2    5004        3586.2       240.0   263.0          272.4        221.3               229.0  874 MD5E-s480552944--e2ca1c3d5fc29.fdt
sub-003     3312.6        67  3312.6    4537        3312.6       240.0   226.1          233.5        190.6               197.5  805 MD5E-s443886524--62d4aead5ab9d.fdt
sub-004     3172.9        67  3172.9    4624        3172.9       240.0   238.7          267.1        211.7               213.1  831 MD5E-s425168868--603ead1fd491f.fdt
sub-005     3326.7        67  3326.7    5142        3326.7       240.0   242.6          254.3        224.2               230.5  883 MD5E-s445779140--af52a27f3cf72.fdt
sub-006     3372.8        67  3372.8    4562        3372.8       240.0   275.8          276.2        339.9               252.3  952 MD5E-s451953592--c5b3dc921a90b.fdt
sub-007     3326.7        67  3326.7    5142        3326.7       240.0   242.6          254.3        224.2               230.5  883 MD5E-s445779140--af52a27f3cf72.fdt
sub-008     3372.8        67  3372.8    5267        3372.8       240.0   275.8          276.2        339.9               252.3  963 MD5E-s451953592--c5b3dc921a90b.fdt
sub-009     3438.9        67  3438.9    5379        3438.9       240.0   243.6          258.7        218.0               232.2  819 MD5E-s460812064--ddaedbc8406b0.fdt
sub-010     3457.4        67  3457.4    5267        3457.4       240.0   291.1      
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/o_a.txt; sed -n '/### \[58\]/,$p' $TMPDIR/o_b.txt
```

```
### [42] 1s
                                      channels removed ICs kept cycles ST even DT even ST uneven DT uneven within tolerance
15 distinct 350 (Methods)                          3.3     57.5  204.3   219.5   236.4     183.9     177.6              6.0
            300, 1 s each side (code)              3.3     57.5  199.2   216.2   234.3     175.0     171.2              6.0
19 restored 350 (Methods)                          3.3     57.6  199.8   216.3   231.2     178.2     173.4              6.0
            300, 1 s each side (code)              3.3     57.6  186.7   204.7   220.1     162.9     159.1              6.0
19 folders  350 (Methods)                          3.2     57.7  200.9   213.3   232.5     187.7     169.9              6.0
            300, 1 s each side (code)              3.2     57.7  196.2   210.7   230.5     178.6     164.8              6.0
paper                                                2       58    193     211     225       171       166                 

Ranges, main: channels 1 to 7 ; cycles ['116-281', '215-285', '150-228', '58-234']
Channels removed, mean of the 15: {'by correlation': 1.93, 'by line noise': 1.4, 'with the limit at 0.4': 4.33} ; Fz removed in 9 of 15 and 12 of 19 recordings, Cz in 0
Under five seeds: mean channels removed [3.333, 2.867, 3.267, 2.867, 3.0] ; values within tolerance [6, 6, 6, 6, 6]

### [46] 1s
                              ST even: th, al, be in double | single DT even: th, al, be in double | single ST uneven: th, al, be in double | single DT uneven: th, al, be in double | single     outcome
main, 15 distinct              +0.11 +0.33 -0.07 | -0.05 -0.16 +0.03  +0.16 +0.29 -0.11 | -0.07 -0.14 +0.05    +0.28 +0.39 -0.18 | -0.13 -0.19 +0.09    +0.32 +0.40 -0.19 | -0.15 -0.19 +0.09  reproduced
raw threshold 600              +0.11 +0.33 -0.07 | -0.05 -0.16 +0.03  +0.16 +0.29 -0.11 | -0.07 -0.14 +0.05    +0.28 +0.39 -0.18 | -0.13 -0.19 +0.09    +0.32 +0.40 -0.19 | -0.15 -0.19 +0.09  reproduced
gait clo
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/### \[71\]/,/### \[86\]/p' $TMPDIR/o_c.txt
```

```
### [71] 2s
                                     without: B C D E F                      with participants lower     outcome
main, 15 distinct              0.84 1.74 1.56 0.97 2.61  0.00 1.24 1.22 0.72 0.36     15 14 12 12 15  reproduced
raw threshold 600              0.86 1.73 1.55 0.94 2.74  0.00 1.24 1.22 0.72 0.36     15 14 12 12 15  reproduced
gait clocks corrected          0.89 1.74 1.67 1.09 2.60  0.00 1.24 1.33 0.75 0.36     15 14 12 13 15  reproduced
without sub-011, sub-017       0.88 1.74 1.66 1.04 2.55  0.00 1.28 1.28 0.74 0.35     13 12 10 12 13  reproduced
ICA high-pass 2 Hz             0.84 1.74 1.56 0.97 2.61  0.00 1.24 1.22 0.73 0.35     15 14 12 11 15  reproduced
2 Hz, no zapline               0.84 1.74 1.56 0.97 2.61  0.00 1.13 1.18 0.70 0.37     15 15 14 11 15  reproduced
released code                  0.86 1.71 1.66 0.85 1.94  0.00 1.11 1.19 0.71 0.26     15 15 12 10 13  reproduced
19 restored                    0.86 1.71 1.59 0.92 2.78  0.00 1.23 1.21 0.70 0.33     19 17 16 13 19  reproduced
19 restored, clocks corrected  0.90 1.71 1.68 1.02 2.78  0.00 1.23 1.29 0.73 0.34     19 17 16 14 19  reproduced
19 restored, released code     0.88 1.68 1.67 0.83 2.23  0.00 1.09 1.17 0.68 0.11     19 18 16 13 17  reproduced
paper's 19 folders             0.86 1.74 1.64 0.99 2.60  0.00 1.25 1.21 0.68 0.36     19 17 16 16 19  reproduced
19 folders, released code      0.87 1.68 1.85 0.88 1.83  0.00 1.14 1.17 0.68 0.23     19 18 16 13 16  reproduced

Main analysis under five seeds:
                   without: B C D E F                      with participants lower     outcome
seed + 0     0.84 1.74 1.56 0.97 2.61  0.00 1.24 1.22 0.72 0.36     15 14 12 12 15  reproduced
seed + 1000  0.85 1.75 1.56 0.97 2.62  0.00 1.23 1.22 0.71 0.33     15 15 12 12 15  reproduced
seed + 2000  0.85 1.74 1.56 0.97 2.62  0.00 1.24 1.23 0.72 0.35     15 15 12 11 15  reproduced
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/### \[86\]/,$p' $TMPDIR/o_c.txt; cat $TMPDIR/o_d.txt
```

```
### [86] 0s
                                                                                    without                                                     with               outcome
main, 15 distinct               temp 133 occi 154 pari 99 fron 77 pref 119 cent 68 limb 145  temp 25 occi 35 pari 27 fron 19 pref 20 cent 27 limb 42  partially_reproduced
raw threshold 600               temp 134 occi 157 pari 99 fron 75 pref 117 cent 67 limb 146  temp 25 occi 35 pari 27 fron 19 pref 20 cent 27 limb 42  partially_reproduced
gait clocks corrected           temp 134 occi 152 pari 99 fron 77 pref 118 cent 68 limb 144  temp 25 occi 35 pari 27 fron 19 pref 20 cent 27 limb 42  partially_reproduced
without sub-011, sub-017        temp 126 occi 154 pari 98 fron 77 pref 117 cent 68 limb 138  temp 26 occi 34 pari 26 fron 22 pref 18 cent 29 limb 40  partially_reproduced
ICA high-pass 2 Hz              temp 133 occi 154 pari 99 fron 77 pref 119 cent 68 limb 145  temp 25 occi 36 pari 27 fron 18 pref 19 cent 28 limb 43  partially_reproduced
2 Hz, no zapline                temp 133 occi 154 pari 99 fron 77 pref 119 cent 68 limb 145  temp 31 occi 44 pari 46 fron 21 pref 15 cent 41 limb 35            reproduced
released code                  temp 134 occi 157 pari 100 fron 76 pref 118 cent 67 limb 147  temp 31 occi 44 pari 45 fron 21 pref 15 cent 40 limb 34            reproduced
19 restored                    temp 133 occi 174 pari 105 fron 87 pref 131 cent 81 limb 158  temp 25 occi 35 pari 30 fron 18 pref 17 cent 27 limb 45  partially_reproduced
19 restored, clocks corrected  temp 133 occi 172 pari 104 fron 87 pref 130 cent 81 limb 157  temp 25 occi 36 pari 30 fron 18 pref 18 cent 27 limb 45  partially_reproduced
19 restored, released code     temp 134 occi 177 pari 105 fron 87 pref 130 cent 81 limb 159  temp 29 occi 42 pari 47 fron 20 pref 13 cent 36 limb 37            reproduced
paper's 19 folders              temp 124 occi 138 pari 97 fron 70 pref 101 cent 69 limb 124  temp 21 occi 3
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/src; sed -n 14,75p tgc.m; sed -n 60,140p popsub.m | grep -v "^%"; curl -s https://raw.githubusercontent.com/NadineJac/gaitEEG_postICAopt/b05a668/task_GA_gaitERSP_cluster.m | sed -n 1,60p; curl -s https://raw.githubusercontent.com/NadineJac/gaitEEG_postICAopt/b05a668/task_clean_d.m | tail -50; curl -s https://raw.githubusercontent.com/NadineJac/gaitEEG_postICAopt/b05a668/task_GA_footprint.m | head -70
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/jacobsen-2022-mobile; cat > $TMPDIR/edit3.py <<'E'
import json
s=open('gaiteeg.py').read()
a='''        x = (job["maps"] @ act).astype(np.float32)
'''
assert s.count(a)==1
s=s.replace(a,a+'''        if job.get("channels_only"):
            return gait_ersp(x, t0, stand, seg, job["strides"], rule, np.abs(x).max(0))["350"]["all"]
''')
s=s.replace('''summed (for the footprint), and each component's own (for the cluster GPM)."""''','''summed (for the footprint), and each component's own (for the cluster GPM). With `channels_only`
    the first alone."""''')
open('gaiteeg.py','w').write(s)
p='reproduce_jacobsen_2022_mobile.ipynb'; n=json.load(open(p)); C=n['cells']
def r(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,s.count(a),a); C[i]['source']=s.replace(a,b).splitlines(keepends=True)
r(9,'''{c: round(v[1], 2) for''','''{c: round(float(v[1]), 2) for''')
r(101,'''print("Paper: C 23 ICs''','''# What the authors' call does (see below): with n components of a participant in the best cluster, remove the n of largest variance and keep the rest.
FIRST = {}
for p in "CD":
    jobs_ = []
    for s in sorted(set(owner[np.flatnonzero(pools[p])[solved[todo.index((p, 0))][0]]])):
        r, n = RESULTS[s], int((owner[np.flatnonzero(pools[p])[solved[todo.index((p, 0))][0]]] == s).sum())
        rest = np.sort(np.argsort(-(r["ica"]["maps"] ** 2).sum(0))[n:])
        jobs_.append(dict(sources={a: b[rest] for a, b in r["sources"].items()}, t_sources=r["t_sources"], maps=r["ica"]["maps"][:, rest], stand=r["stand"], segments=r["segments"], strides=r["strides"], channels_only=True))
    FIRST[p] = np.mean(g.pool_map(g.cluster_maps, jobs_), 0)
print("Paper: C 23 ICs''')
r(103,'''def table2(k, low=2, thr="350"):''','''def table2(k, low=2, thr="350", call=False):''')
r(103,'''**{p: np.mean(CLUST[p, k]["chan"], 0) for p in "CD"}}''','''**{p: FIRST[p] if call else np.mean(CLUST[p, k]["chan"], 0) for p in "CD"}}''')
r(103,'''print("\\n6 to 60 Hz:")''','''print("\\nWith the authors' call for C and D, which removes the first components and does not keep the cluster:"); print(table2(0, call=True)[["raw", "C", "D", "E"]].round(2).to_string())
print("\\n6 to 60 Hz:")''')
r(103,'''"6 to 60 Hz": verdict(table2(0, 6)), **{''','''"6 to 60 Hz": verdict(table2(0, 6)), "C and D by the authors' call": verdict(table2(0, call=True)), **{''')
json.dump(n,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
d=open(__import__('os').environ['TMPDIR']+'/dev.py').read()
import re
d=re.sub(r"for name,cells in \{.*?\}\.items\(\)","for name,cells in {'a':(46,61,89),'b':(46,49,52,64,83),'d':(101,103)}.items()",d)
d=d.replace("(1,3,7,9,11,13,18,39,40)","(1,3,7,9,39,40)")
open(__import__('os').environ['TMPDIR']+'/dev.py','w').write(d)
E
python3 $TMPDIR/edit3.py; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; time ../../executed/jacobsen-2022-mobile/.venv/bin/python $TMPDIR/dev.py; grep -A3 "Per condition" $TMPDIR/o_0.txt; sed -n '/### \[61\]/,$p' $TMPDIR/o_a.txt; sed -n '/### \[64\]/,$p' $TMPDIR/o_b.txt | grep -n "Error\|range\|###"; cat $TMPDIR/o_d.txt | sed -n '/### \[103\]/,$p'; grep Error -r $TMPDIR/o_*.txt; date -u
```

```
real	2m49.434s
user	7m16.504s
sys	0m32.390s
Per condition after the correction (locking, then lag in shares of a stride):
sub-011 lock {'ST even': 0.84, 'DT even': 0.83, 'ST uneven': 0.75, 'DT uneven': 0.72} lag {'ST even': 0.0, 'DT even': 0.0, 'ST uneven': -0.02, 'DT uneven': -0.02}
sub-017 lock {'ST even': 0.88, 'DT even': 0.88, 'ST uneven': 0.8, 'DT uneven': 0.79} lag {'ST even': 0.02, 'DT even': -0.02, 'ST uneven': 0.0, 'DT uneven': -0.02}

### [61] 1s
Mean GPM depth in dB, even then uneven; n up = participants with the larger value on uneven terrain
                                 theta (a) theta n up  theta (b)    alpha (a) alpha n up  alpha (b)     beta (a) beta n up   beta (b)     outcome
main, 15 distinct              0.329 0.441         11  0.54 1.11  0.405 0.459         10  0.91 1.02  0.278 0.308        11  0.44 0.62  reproduced
raw threshold 600              0.329 0.441         11  0.54 1.11  0.405 0.459         10  0.91 1.02  0.278 0.308        11  0.44 0.62  reproduced
gait clocks corrected          0.340 0.469         12  0.65 1.30  0.416 0.467          9  1.00 1.16  0.294 0.325        11  0.61 0.78  reproduced
without sub-011, sub-017       0.351 0.475         10  0.68 1.30  0.438 0.482          8  1.07 1.18  0.282 0.317        10  0.54 0.72  reproduced
ICA high-pass 2 Hz             0.326 0.440         11  0.54 1.11  0.404 0.460         10  0.90 1.03  0.279 0.309        11  0.44 0.62  reproduced
2 Hz, no zapline               0.327 0.440         11  0.53 1.11  0.404 0.458         10  0.90 1.02  0.281 0.309        11  0.44 0.62  reproduced
released code                  0.329 0.445         11  0.54 1.12  0.404 0.455         10  0.90 1.02  0.282 0.314        11  0.44 0.61  reproduced
19 restored                    0.317 0.426         14  0.54 1.08  0.377 0.430         12  0.77 0.96  0.282 0.307        14  0.44 0.64  reproduced
19 restored, clocks corrected  0.326 0.448         15  0.62 1.23  0.386 0.437         11  0.82 1.10  0.294 0.321        14  0
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jacobsen-2022-mobile; sed -i "s/for name,cells in {.*}.items()/for name,cells in {'e':(46,80,89)}.items()/" $TMPDIR/dev.py; OMP_NUM_THREADS=1 ../../executed/jacobsen-2022-mobile/.venv/bin/python $TMPDIR/dev.py; sed -n '/### \[89\]/,$p' $TMPDIR/o_e.txt; cd ../..; grep -n "Write prose\|em dash\|rather" tools/entry.py docs/agents/*.md | head; cat docs/agents/author-revise-1.md 2>/dev/null | head -60; ls docs/agents; grep -n "round\|agrees" tools/entry.py | head -40
```

```
### [89] 0s
                                            without: double | single                                   with     outcome
main, 15 distinct              +0.48 +0.47 +0.87 | -0.21 -0.20 -0.37  +0.29 -0.12 +0.11 | -0.12 +0.05 -0.05  reproduced
raw threshold 600              +0.48 +0.47 +0.89 | -0.20 -0.20 -0.38  +0.29 -0.12 +0.11 | -0.12 +0.05 -0.05  reproduced
gait clocks corrected          +0.52 +0.51 +1.07 | -0.22 -0.22 -0.46  +0.33 -0.18 +0.16 | -0.14 +0.08 -0.07  reproduced
without sub-011, sub-017       +0.55 +0.52 +1.02 | -0.24 -0.22 -0.44  +0.34 -0.15 +0.13 | -0.14 +0.07 -0.06  reproduced
ICA high-pass 2 Hz             +0.48 +0.47 +0.87 | -0.21 -0.20 -0.37  +0.29 -0.12 +0.11 | -0.12 +0.05 -0.05  reproduced
2 Hz, no zapline               +0.48 +0.47 +0.87 | -0.21 -0.20 -0.37  +0.29 -0.12 +0.11 | -0.12 +0.05 -0.05  reproduced
released code                  +0.48 +0.48 +0.90 | -0.21 -0.21 -0.39  +0.29 -0.11 +0.10 | -0.12 +0.05 -0.04  reproduced
19 restored                    +0.43 +0.47 +0.88 | -0.19 -0.20 -0.38  +0.25 -0.13 +0.12 | -0.11 +0.06 -0.05  reproduced
19 restored, clocks corrected  +0.47 +0.50 +1.03 | -0.20 -0.22 -0.44  +0.28 -0.17 +0.16 | -0.12 +0.07 -0.07  reproduced
19 restored, released code     +0.44 +0.49 +0.91 | -0.19 -0.21 -0.39  +0.24 -0.12 +0.11 | -0.10 +0.05 -0.05  reproduced
paper's 19 folders             +0.45 +0.52 +0.92 | -0.19 -0.22 -0.39  +0.25 -0.12 +0.11 | -0.11 +0.05 -0.05  reproduced
19 folders, released code      +0.45 +0.53 +0.95 | -0.19 -0.23 -0.41  +0.25 -0.11 +0.11 | -0.11 +0.05 -0.05  reproduced

Main analysis under five seeds:
                          without: double | single                                   with     outcome
seed + 0     +0.48 +0.47 +0.87 | -0.21 -0.20 -0.37  +0.29 -0.12 +0.11 | -0.12 +0.05 -0.05  reproduced
seed + 1000  +0.54 +0.46 +0.85 | -0.23 -0.20 -0.37  +0.33 -0.12 +0.10 | -0.14 +0.05 -0.04  reproduced
seed + 2000  +0.56 +0.46 +0.85 | -0.24 -0.20 -0.37  +0.37 -0.12 +0.09 | -0.16 +0.05 -0.04
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/text.py <<'E'
RES={
'eeg-preprocessing-yield':('partially reproduced',"Six of the seven means are within tolerance. The mean number of components kept is 57.5 (paper 58), and 204.3 cycles are kept (paper 193), with 219.5, 236.4, 183.9 and 177.6 per condition (211, 225, 171, 166). More channels are removed, 3.3 on average (1 to 7) against 2 (0 to 5). The five seeds give means of 2.9 to 3.3, so the random draw does not explain it, and the rewritten step gives the same shares of windows as a line by line port of clean_channels.m. Of the 3.3 channels, 1.9 go because their neighbours predict them poorly in more than half of the 5-s windows and 1.4 for line noise. Fz goes in 9 of the 15 recordings, always by the first rule and with little line noise, Cz in none. With the limit of 40% of windows that an earlier run of this notebook used by mistake, 4.3 channels go. The authors do not publish which channels they removed, so the rest of the difference stays unexplained."),
'gpm-cz-pattern-all-conditions':('reproduced',"In all four conditions the theta and alpha GPMs at Cz are positive in double support and negative in single support, and the beta GPM is the reverse. This holds in every variant and under all five seeds. The group effects are small (beta in double support -0.07 to -0.19 dB), and 11, 13 and 12 of 15 participants show the sign of theta, alpha and beta. Theta peaks slightly later than alpha (point 15 against 12), as the paper says."),
'gpm-terrain-effect':('reproduced',"One cluster is significant, p = 0.01, at 20 to 28 Hz and 3 to 16% of the gait cycle. All five seeds agree (p from 0.005 to 0.019), and so does the code's test with pairs of both tasks (p = 0.002). The result is fragile, because the gait events of sub-011 and sub-017 are not aligned with their EEG. With both clocks corrected, no cluster is significant in the 15 recordings; the smallest p is 0.084, at 6 to 10 Hz and 30 to 46%, and the beta cluster has p = 0.105. The two recordings do not create the effect, as it is still there without them (p = 0.03) and without any single recording (p at most 0.02), always in beta. With 19 people and corrected clocks a cluster is significant (p = 0.015), but at 6 to 14 Hz and 22 to 45%, not in beta. So a terrain effect is found with the deposited events, and with aligned events its place in beta is not robust. The authors' plotting code compares the p of one tail with 0.05, which is a two-sided level of 0.10. By that rule the main result stands (0.005), and the test with corrected clocks is significant too (0.042), at 6 to 10 Hz."),
'gpm-terrain-cluster':('reproduced',"The cluster lies at a mean of 24.0 Hz and 9.5% of the cycle. Its mean GPM is -0.04 dB on even and -0.38 dB on uneven terrain, and d is 1.332 (paper 1.22, tolerance 1.098 to 1.342), with 13 of 15 participants in the same direction. The value of d is at the edge of the tolerance. The placement and signs hold under all five seeds, but d is above the tolerance under three of them (1.378, 1.354 and 1.359), which would be partially reproduced, so this outcome depends on the seed. The outcome is the one under the claim's own seed, as the protocol asks. With corrected gait clocks the beta cluster is not significant."),
'gpm-no-task-effect':('reproduced',"No cluster is significant (smallest p 0.166), under all five seeds (0.096 to 0.262). The absence is not firm. A cluster at 18 to 26 Hz and about 70 to 80% of the cycle recurs in most variants. It is significant without the zapline step (p = 0.038), with the released code's settings (p = 0.019), on the paper's 19 folders (p = 0.032) and with both together (p = 0.012), and so it is in the main sample by the code's test with 38 pairs (p = 0.046). The authors' own settings on their own folders therefore find a task effect here, where the paper reports none. With 19 different people the test finds none with any settings (smallest p 0.156). By the code's rule for p, which takes one tail, the main test stays above 0.05 (0.083), and one of the five seeds falls below it (0.048)."),
'gpm-no-interaction':('reproduced',"The test as written finds no significant cluster (smallest p 0.29; 0.265 to 0.402 under five seeds). The usual interaction finds none either (p = 0.173). With 19 different people the test as written is significant (p = 0.024, 14 to 20 Hz), and it stays so with corrected clocks (0.028) and with the released code's settings (0.033), so with that sample the claim would not be reproduced. On the paper's 19 folders p is 0.052. By the code's rule for p, which takes one tail, the main test has 0.145 and the folders 0.026. As the claims file explains, this contrast is the difference between DT even and ST uneven, so a significant result there is no interaction."),
'gpm-modulation-greater-uneven':('reproduced',"Both bands are modulated more on uneven terrain, under both readings. The mean absolute GPM rises from 0.405 to 0.459 dB in alpha and from 0.278 to 0.308 dB in beta; the range of the group mean rises from 0.91 to 1.02 and from 0.44 to 0.62 dB. All variants and seeds agree. The rise is descriptive, as in the paper: 10 and 11 of 15 participants show it, and the printed Wilcoxon tests over participants are not significant in these two bands (p = 0.277 and 0.169). In theta the rise is clearer (0.329 to 0.441 dB, p = 0.007)."),
'terrain-cluster-topography':('not reproduced',"The largest absolute difference is at I1, at the back of the neck (-0.39 dB), and Cz comes second (+0.34 dB), under all five seeds. The outcome turns on taking the difference without its sign, as the criterion does; the paper does not say which it means. On the signed reading, where the effect is less power on uneven terrain, Cz is the largest in the main analysis and under all five seeds, with C1, FC1 and C2 next, and the claim would be reproduced. The difference at I1 has the opposite sign, which fits muscle activity left over the neck. With 19 people and the deposited events, or the paper's 19 folders, Cz comes first on both readings. So the miss is narrow, and it depends on the sample and the reading."),
'terrain-cluster-sources':('partially reproduced',"The largest activity is in the left lingual gyrus, as the paper says. The mean over the sensorimotor regions is below that of the whole cortex (ratio 0.893), under all five seeds (0.865 to 0.893). The peak depends on the random draw in the channel rejection. Under two of the five seeds it moves to the left lateral occipital region, and neither part then holds. On the paper's 19 folders both parts hold (ratio 1.106, peak in the right lingual gyrus). The comparison with the whole cortex is an assumption, as the paper gives no measure for activity at sensorimotor areas."),
'footprint-features-decrease':('reproduced',"All five features fall: B from 0.84 to 0.00, C from 1.74 to 1.24, D from 1.56 to 1.22, E from 0.97 to 0.72 and F from 2.61 to 0.36. B and F fall in all 15 participants, C in 14, D in 12 and E in 12. Every variant and seed agrees. B falls to zero by construction, as the first spectral component, which carries what all frequencies share, is removed."),
'footprint-distance':('partially reproduced',"The distance differs from zero (T = 120, p = 6e-05), but its median is 2.115 (range 1.25 to 7.20), below the paper's 2.94 and its tolerance (2.646). No variant reaches it (2.11 to 2.30). Any set of distances that are not all zero passes this test, so the median is what the claim turns on. It depends mostly on feature F; without F it is 1.112."),
'ersp-cz-power-decreases':('not reproduced',"Only two of the six values are below 0 dB: 50 Hz without attenuation (-0.50) and 18 to 32 Hz with it (-0.82). Power in the alpha band is above standing in both versions (+0.87 and +0.54). Two faults of the released code push the values down. Averaging rejected strides as zeros takes four of six below 0, leaving the zapline output unused takes three, and the two together take five, all but alpha with attenuation (+0.34); the claim would then be partially reproduced. With all of the released code's settings it is four on these recordings and five on the paper's 19 folders. These faults are a likely source of the decreases in the paper. The two spectra correlate at 0.801."),
'ersp-double-support-broadband-reduced':('reproduced',"The broadband power at Cz in double support falls from 2.02 to 0.43 dB, and its excess over single support from 0.84 to 0.08 dB, in all 15 participants."),
'ersp-beta-topography':('partially reproduced',"Three of the four parts hold. Without attenuation, lateral channels are above standing (3.28 dB) and neck channels are higher (4.40) than the other lateral ones (2.90); with attenuation the lateral mean is -0.053 dB, just below zero. The lowest power is at Cz (-0.90 dB), not at a parietal channel, though CPz (-0.84) and P3 (-0.79) follow closely. Without the zapline step the lowest channels are parietal, as in the paper, but the lateral mean stays just above 0 (0.067). All four parts hold with the released code's settings, on the 15 recordings and on 19 different people, but not on the paper's 19 folders (lateral mean 0.019)."),
'ersp-beta-sources':('partially reproduced',"Activity falls from 133 to 25 in the temporal and from 154 to 35 in the occipital lobe (arbitrary units). With attenuation the limbic (cingulate) regions are highest (42) and the parietal lobe is not (27). Without the zapline step the parietal lobe is highest (46) and the claim's rule is met, on 15 recordings and, with the released code's settings, on the paper's 19 folders. The paper gives no measure for the parietal part, so its rule is an assumption."),
'gpm-cz-artifact-attenuation-pattern':('reproduced',"Without attenuation all three bands are higher in double support (+0.48, +0.47 and +0.87 dB) and lower in single support. With attenuation 18 to 40 Hz turns around (-0.12 in double, +0.05 in single support), while 4 to 16 and 42 to 60 Hz keep their direction. Every variant and seed agrees."),
'gpm-cz-spectra-high-frequency-reduction':('partially reproduced',"Attenuation lowers the absolute GPM by 0.435 dB above 30 Hz and by 0.072 dB below. The lower reduction is 16.5% of the upper one and 17.5% of the value without attenuation, so neither reading meets the 10% that the criterion assumes for negligible. The five seeds give 15.8 to 17.7% and 16.6 to 17.8%. The contrast between the two ranges is as the paper describes; the paper gives no limit for negligible."),
'gpm-beta-topography':('partially reproduced',"The neck GPM falls from 1.39 to 0.36 dB and stays above the median channel (0.23). Outside the listed neck channels the largest modulation is at Oz (0.34 dB), in every condition, and the frontocentral channels FC1 and C2 (0.31) and Cz (0.30) follow. Oz lies between the neck channels O1 and O2, so what is left there may be neck muscle too; the authors' list, which the criterion uses, leaves it out."),
'gpm-beta-sources':('reproduced',"Without attenuation the beta modulation is highest in the occipital lobe (81, arbitrary units), and attenuation reduces it to 19. Every variant and seed agrees."),
'supp-pipeline-comparison':('not reproduced',"Pipeline D, not E, changes the footprint most, under both readings: distances of 3.09 for D, 2.54 for E, 1.57 for C, 0.99 for A and 0.58 for B. Of the 10 expected values, 4 are within tolerance. The order depends on the random clustering. D comes first under three of the five seeds, and under the other two E comes first by at least one reading, which would be partially reproduced. The paper's order may come from a fault in its code. The script for C and D (task_gaitERSP_cluster.m) calls pop_subcomp with the positions 1 to n of the n components in the best cluster, so it removes the first n components and does not keep the cluster. Run that way here, C and D stay close to the data without attenuation (distances 0.40 and 0.98), as their printed columns do, and E comes first. This analysis follows the supplement's text. E does reduce the footprint more than the two pipelines that reject components, A and B. With the released code's settings on the paper's 19 folders, all five values without attenuation match the printed table (0.98, 1.93, 1.57, 1.00, 1.83), and 7 of 10 in total, while 19 different people match 3 of the 5, so the printed values seem to rest on those settings and on the recordings counted twice."),
'supp-dipolar-clustering-similar':('partially reproduced',"The best cluster has 8 components from 8 participants, a mean residual variance of 4% and lies 22.0 mm from the region of interest (paper: 14 from 12, 7.1%, 19.4 mm). Its GPM at 24 to 32 Hz is above 0 in the second window (+0.111 dB, 7 of 8 components) but not in the first (-0.035 dB, 3 of 8). One of the five seeds gives an increase in both windows, the other four only in the second. The cluster is small and changes with the channel rejection: in an earlier run with a stricter limit it had more components and a weak increase in both windows. At Cz in the main analysis both windows are above 0 (+0.178 and +0.153 dB), where the supplement says the increase is not visible."),
}
OUT={k:v[0].replace(' ','_') for k,v in RES.items()}
E
cat > $TMPDIR/edit4.py <<'E'
import json,os,sys; sys.path.insert(0,os.environ['TMPDIR'])
from text import RES
p='entries/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb'; n=json.load(open(p)); C=n['cells']
S=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def r(i,a,b):
    s=S(i); assert s.count(a)==1,(i,s.count(a),a); put(i,s.replace(a,b))
done=set()
for i,c in enumerate(C):
    for t in c['metadata'].get('tags',[]):
        if t.startswith('claim:') and t[6:] in RES:
            assert S(i+1).startswith('**Result'),i
            o,x=RES[t[6:]]; put(i+1,f'**Result: {o}.** {x}'); done.add(t[6:])
assert done==set(RES),set(RES)-done
r(10,"A variant uses the corrected times of these two.","A variant uses the corrected times of these two. After the correction their locking is 0.72 to 0.88 in every condition and their lag at most 2% of a stride, as in the other recordings.")
r(38,"Permutations and k-means use the seed of their own claim.","Permutations and k-means use the seed of their own claim.\n\nTwo of the rewritten steps are checked on sub-001 against their originals, the channel rejection against a line by line port of `clean_channels.m` and ASR against asrpy's own loop. A channel may be poorly predicted in up to half of the windows, the limit that `pop_clean_rawdata` passes on when the authors' script calls it. The tables also show why each channel was rejected, whether the ICA converged, and the highest eye probabilities.")
r(100,"project the best cluster back.","project the best cluster back.\n\nThe authors' script for C and D does something else than the supplement says. In `task_gaitERSP_cluster.m` of [gaitEEG_postICAopt](https://github.com/NadineJac/gaitEEG_postICAopt) (commit b05a668), `kpClust` lists a participant's components in the best cluster, and `pop_subcomp(EEG, find(kpClust), 0)` removes the components at the positions 1 to n of that list, where the number 0 stands for no plot. So the first n components are removed and the others kept. The supplement's text is followed here, and the script's call is run as a variant, with components in order of variance as EEGLAB sorts them.")
T={'partially_reproduced':'Partially reproduced','reproduced':'Reproduced'}
s=S(108)
def row(k,new):
    global s
    L=s.split('\n'); j=[i for i,l in enumerate(L) if l.startswith(f'| `{k}` |')]; assert len(j)==1
    q=L[j[0]].split('|'); q[3]=f' {new} '; L[j[0]]='|'.join(q); s='\n'.join(L)
row('terrain-cluster-sources','Partially reproduced (differs between seeds)')
row('supp-pipeline-comparison','Not reproduced (differs between seeds)')
row('supp-dipolar-clustering-similar','Partially reproduced (differs between seeds)')
def q(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
q("appears with the deposited gait events, and it is no longer significant once the gait clocks of two recordings are corrected. The absence of a task effect in the EEG holds in the main analysis but not with the authors' settings.",
"appears with the deposited gait events and also without the two recordings whose events are misaligned. Once their clocks are corrected it is no longer significant in the 15 recordings, and in 19 different people the significant cluster then lies at 6 to 14 Hz and 22 to 45% of the cycle, not in beta. The size of the effect is at the edge of the tolerance and passes it under three of five seeds. The absence of a task effect in the EEG holds in the main analysis but not with the authors' settings on their recordings, and the absence of an interaction does not hold with 19 different people. That spectral PCA is the best of five pipelines is not found when the cluster pipelines are run as the supplement describes them.\n\nThe sample decides several outcomes. The 15 or 16 distinct recordings leave less power than the paper's 19, which weakens the claims that an effect is absent. With the lost recordings restored from 1.0.0, `gpm-no-interaction` would not be reproduced, `terrain-cluster-topography` would be, and the d of `stride-time-terrain` would fall outside its tolerance.")
q("and the zapline output unused.","and the zapline output unused.\n- The authors' cluster tests compare the p of one tail with 0.05: EEGLAB 2020.0 sets `correcttail = 'alpha'`, FieldTrip then leaves p undoubled, and `plot_ERSP_stats.m` thresholds that p. The criterion's two-sided test at 0.05 is followed, and the undoubled p is printed beside it. No main outcome changes under it.")
put(108,s)
json.dump(n,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
# README, entry.yaml
p='entries/jacobsen-2022-mobile/README.md'; s=open(p).read()
q("| Its sources: lingual gyrus and isthmus, with sensorimotor activity | Partially reproduced |","| Its sources: lingual gyrus and isthmus, with sensorimotor activity | Partially reproduced (differs between seeds) |")
q("spectral PCA reduces the artifact most | Partially reproduced (differs","spectral PCA reduces the artifact most | Not reproduced (differs")
q("gives a similar beta increase | Reproduced (differs","gives a similar beta increase | Partially reproduced (differs")
q("In 17 of the 19 recordings processed the two clocks are consistent.","In 17 of the 19 recordings processed the two clocks are consistent. The order of the EEG channels\nis the same in all recordings and in the authors' source model.")
q("the EEG file of sub-019 is cut short. The main","the EEG file of sub-019 is cut short. With\nthe gait events of those two corrected, the terrain effect on beta power is no longer significant.\nThe main")
q("about 53 minutes","about 45 minutes")
open(p,'w').write(s)
p='entries/jacobsen-2022-mobile/entry.yaml'; s=open(p).read(); q("runtime_minutes: 53","runtime_minutes: 45"); open(p,'w').write(s)
E
python3 $TMPDIR/edit4.py && python3 tools/entry.py check entries/jacobsen-2022-mobile; grep -n "—\|rather" entries/jacobsen-2022-mobile/{README.md,gaiteeg.py,*.ipynb} | cut -c1-200; date -u
```

```
0 error(s)
Wed Dec 30 06:23:51 UTC 2026
```

**Agent**

Text now matches the new numbers. I'm starting the full clean run, about 45 minutes and required by the protocol, and writing the attempt record and reader questions alongside it.

**Agent calls Bash**

```bash
cd  for f in $TMPDIR/text.py entries/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb; do grep -c "in an earlier run with a stricter limit it had" $f; sed -i 's/in an earlier run with a stricter limit it had/in the first version of this analysis, with a stricter limit and not run here, it had/' $f; done
unset OPENBLAS_NUM_THREADS OMP_NUM_THREADS; time python3 tools/entry.py all entries/jacobsen-2022-mobile 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
cd  sleep 2; cat > $TMPDIR/rec.py <<'E'
import yaml,os,sys; sys.path.insert(0,os.environ['TMPDIR'])
from text import RES,OUT
p='attempts/jacobsen-2022-mobile-01.yaml'; head=open(p).read().split('\n')[0]; d=yaml.safe_load(open(p))
O={o['claim']:o for o in d['outcomes']}
def tail(c):  # questions for the authors and other sentences the notes add to the conclusion
    n=O[c]['notes']
    for m in ('The kernel and atlas come from','Question for the paper'):
        if m in n: return ' '+n[n.index(m):]
    return ''
T={c:tail(c) for c in RES}
T['supp-pipeline-comparison']=" Question for the paper's authors. How do the five features combine into the decrease that ranks the pipelines, and were the printed values of C and D computed with the call to pop_subcomp in the released script? D against E under the five seeds of the clustering, distance then fall of the sum, is 3.09 and 5.45, 3.10 and 5.50, 2.58 and 3.95, 2.62 and 3.85, 3.09 and 5.45, against 2.54 and 4.14 for E; the ten values do not depend on it."
T['supp-dipolar-clustering-similar']=" Question for the paper's authors. How many principal components did each clustering measure keep, and how was similar judged? The two windows under the five seeds are -0.035 and 0.111, -0.024 and 0.128, 0.014 and 0.077, -0.045 and 0.033, -0.035 and 0.111 dB."
T['gpm-terrain-cluster']=" d under the five seeds is 1.332, 1.283, 1.378, 1.354 and 1.359."
T['terrain-cluster-topography']=" Question for the paper's authors. Does the greatest effect of terrain mean the largest difference in either direction, or the largest power decrease on uneven terrain? The claims file's reading is also asked of a reader."
T['eeg-preprocessing-yield']=" Question for the paper's authors. Which channels were removed in each recording?"
T['terrain-cluster-sources']=" The ratio under the five seeds is 0.893, 0.885, 0.865, 0.872 and 0.888, with the peak in the lingual gyrus under the first, third and fourth."+T['terrain-cluster-sources']
for c,(o,x) in RES.items():
    O[c]['outcome']=OUT[c]; O[c]['notes']=(x+T[c]).replace(': ','; ')
M={'eeg-preprocessing-yield':[3.3,57.5,204.3,219.5,236.4,183.9,177.6],'gpm-terrain-cluster':1.332,'supp-pipeline-comparison':[.97,1.97,1.41,.83,2.61,0.0,1.34,1.26,.7,.36]}
for c,m in M.items(): O[c]['measured']=m
print({c:o.get('measured') for c,o in O.items() if 'measured' in o})
if 'measured' in O['footprint-distance']: O['footprint-distance']['measured']=2.115
O['terrain-cluster-sources']['seed_sensitive']=True
O['terrain-cluster-topography']['assumed']=True
O['terrain-cluster-topography']['deviations'].append('Assumed, as the criterion does, that the greatest effect is the largest difference whatever its sign. The paper does not say (Results, Gait-phase related power modulations). The signed reading is shown beside it and gives the other outcome.')
O['eeg-preprocessing-yield']['deviations'].append('A channel may be poorly predicted in up to 50% of the windows. The Methods give only the three criteria and say that other parameters were disabled; 50% is what clean_artifacts.m of clean_rawdata 2.3 passes on when task_prep_ICA.m of the released code calls pop_clean_rawdata.')
for c in ('gpm-terrain-effect','gpm-terrain-cluster','gpm-no-task-effect','gpm-no-interaction'):
    O[c]['deviations'].append("The test is two-sided at 0.05, as the criterion says. The authors' plotting code compares the p of one tail with 0.05 (statcondfieldtrip.m of EEGLAB 2020.0 sets correcttail to alpha, and plot_ERSP_stats.m thresholds the p that FieldTrip returns undoubled). That p is shown beside the other.")
O['supp-pipeline-comparison']['deviations'].append('Pipelines C and D keep the best cluster, as the supplement says. The released script removes the first components and keeps the rest, which is run as a variant.')
F=d['findings']
def sub(i,a,b):
    assert F[i]['statement'].count(a)==1,(i,a); F[i]['statement']=F[i]['statement'].replace(a,b)
sub(1,"The correction removes the significant beta cluster of the terrain effect in the 15 distinct recordings.","The correction removes the significant beta cluster of the terrain effect in the 15 distinct recordings; leaving the two out does not.")
sub(9,"0.53 dB above standing with the Methods' settings and 0.24 dB below","0.53 dB above standing with the Methods' settings and 0.25 dB below")
sub(11,"With the code's settings the task effect","The p of one tail is compared with 0.05, a two-sided level of 0.10. With the code's settings the task effect")
F.append({'kind':'code_mismatch','statement':"The script for pipelines C and D of the supplement (task_gaitERSP_cluster.m in gaitEEG_postICAopt, commit b05a668) does not keep the best cluster. It gives pop_subcomp the positions 1 to n of the n components in the cluster, as components to remove, so the first n components are removed and all others kept. Run that way here, C and D stay close to the data without attenuation, as their printed columns in Supplementary Table 2 do, and pipeline E ranks first. Run as the supplement describes, D changes the footprint more than E.",'notebook':'reproduce_jacobsen_2022_mobile.ipynb','output':'claim:supp-pipeline-comparison'})
F.append({'kind':'methods_unavailable','statement':'The paper does not say whether the greatest effect of terrain in the topography is signed, or which channels were removed from each recording (two on average, against 3.3 here with the same criteria). Which reading was meant, and which channels were removed?'})
rows=[l for l in open('transcripts/jacobsen-2022-mobile/verifier-1-report.md') if l.startswith('| ')][1:]
B={'gpm-terrain-effect':" B1. Correcting them changes gpm-terrain-effect from p = 0.008 to 0.087, and removes the beta cluster and its topography. With 19 people and corrected clocks the significant cluster is at 6–14 Hz, 22–45%, not in beta. The conclusion must say this.",
'gpm-terrain-cluster':" B3. Three of five seeds fall outside tolerance. Reporting only the first seed's \"reproduced\" would overstate the result.",
'eeg-preprocessing-yield':" B4. By reading, the function follows clean_rawdata's rule and defaults, and seeds do not explain the gap. The cause is not investigated.",
'terrain-cluster-topography':" B7. The paper does not say whether \"greatest effect\" is signed. On the signed reading, Cz is the largest in the main analysis and all seeds. That reading should be stated beside the outcome.",
'ersp-cz-power-decreases':" B9. Averaging rejected strides as zeros lowers the ERSPs, and the zapline output is discarded. With both included the claim becomes partially reproduced. This is a likely source of the paper's result and worth stating.",
'supp-pipeline-comparison':" B6. In task_gaitERSP_cluster.m, pop_subcomp(EEG, find(kpClust), 0) removes the first one or few components instead of keeping the cluster. This would explain why the printed C and D rows look like raw data. The notebook follows the supplement's text, which is right.",
'gpm-no-interaction':" B2. The 19 restored people change gpm-no-interaction to not reproduced.",
'stride-time-terrain':" B2. The 19 restored people also move stride-time-terrain outside tolerance."}
RESP={'gpm-terrain-effect':"Outcome kept. The conclusion and the summary now say that the clock correction removes the beta cluster (p = 0.084 for the smallest cluster, 0.105 for the one in beta) and that with 19 people the cluster is at 6 to 14 Hz. Added the run without sub-011 and sub-017 (p = 0.03, in beta), a leave-one-out table with p, extent and d, the two clocks corrected one at a time, and the undoubled p of the authors' rule.",
'gpm-terrain-cluster':"Outcome kept and the disagreement recorded. The protocol makes the outcome the one under the claim's own seed and marks the others with seed_sensitive, which is set. After the correction of the channel rejection d is 1.332 under that seed, inside the tolerance by 0.01, and above it under three of the other four. The conclusion, the summary and the notes say so.",
'eeg-preprocessing-yield':"Outcome kept, cause found in part. The rejection used the 40% limit inside clean_channels.m, but the authors call pop_clean_rawdata, whose clean_artifacts.m passes 50%. Corrected, which lowers the mean from 4.3 to 3.3 and changes every EEG number. A line by line port of clean_channels.m gives the same shares of windows on sub-001. The notebook prints the share and the line-noise z of each rejected channel and of Fz. The remaining difference is unexplained.",
'terrain-cluster-topography':"Outcome kept. The signed reading and its outcome are now printed in every row and stated in the conclusion, the choice is marked as an assumption, and the reading is asked of a reader in questions/jacobsen-2022-mobile.yaml.",
'ersp-cz-power-decreases':"Outcome kept. Added a table with the two faults one at a time and together (four, three and five of six values below 0 dB), and the conclusion names them as a likely source of the paper's result.",
'supp-pipeline-comparison':"Outcome changed to not_reproduced. With the corrected channel rejection the best cluster of D has 8 components, and D changes the footprint more than E under the claim's seed and two of the four others, so the order does not hold. The bug was confirmed in the script and run as a variant. With it C and D stay near the raw data and E comes first. Added to the conclusion and as a finding.",
'supp-dipolar-clustering-similar':"Outcome changed to partially_reproduced. With the corrected channel rejection the cluster has 8 components and the increase is there in the second window only (-0.035 and +0.111 dB). One of five seeds has both.",
'terrain-cluster-sources':"Outcome kept. With the corrected channel rejection the peak leaves the lingual gyrus under two of the five seeds, so the outcome is now marked as seed_sensitive. The ratio is 0.893.",
'gpm-no-task-effect':"Outcome kept. The fragility is stated with the new numbers (significant in four of twelve variants), and the undoubled p of the authors' rule is printed (0.083).",
'gpm-no-interaction':"Outcome kept. The conclusion says that the claim would not be reproduced with 19 different people, and the summary says that 15 recordings give less power for claims of absence. The undoubled p is printed (0.145).",
'stride-time-terrain':"No change to the analysis. The conclusion already gave d = -1.865 with 19 people; the summary now lists it with the other outcomes that the sample decides.",
'gait-detection-accuracy':"No change needed.",
}
re=[]
for l in rows:
    q=[x.strip() for x in l.strip().strip('|').split('|')]
    if q[0].startswith('---'): continue
    c=q[0]; o=q[1].split(' ')[0].rstrip(',')
    assert c in O and o in('reproduced','partially_reproduced','not_reproduced','blocked'),q
    before='reproduced' if c in('gpm-terrain-cluster','supp-dipolar-clustering-similar') else 'partially_reproduced' if c=='supp-pipeline-comparison' else O[c]['outcome']
    eeg=c in RES
    re.append({'claim':c,'agrees':o==before,'outcome':o,'reason':q[2]+(' It called the outcome fragile.' if 'fragile' in q[1] else ' It called the outcome weak.' if 'weak' in q[1] else '')+B.get(c,''),
      'response':RESP.get(c,'Outcome kept. The numbers are updated after the correction of the channel rejection.' if eeg else 'No change needed.')})
assert len(re)==30
print([ (r['claim'],r['outcome']) for r in re if not r['agrees']])
d['verifications']=[{'date':'2026-12-30','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
'reviewed':"Round 1. The executed notebook of the first run with the conclusion cells and the summary removed, the helper module and the claims file, with the paper; it tested helper functions on synthetic data, compared them with the authors' code and checked the archive for the blocked claim. It did not re-run the notebook. Report in transcripts/jacobsen-2022-mobile/verifier-1-report.md. Cell numbers in the reasons are those of that copy, and the numbers are those before the correction of the channel rejection. Points without a claim of their own, with the response. B5 (the authors' cluster test thresholds the p of one tail, and the claims file misdescribes it), confirmed in the source, stated in the notebook, the helper and a finding, printed as a column, and asked of a reader. B8 (ICA convergence not reported), the iterations, the gradient left (below the tolerance in all 19 recordings) and the highest eye probabilities are now printed. The channel order, which the notebook did not check, is now checked. From section C, ASR was compared with asrpy's own loop on 60 s of sub-001 (relative difference 1e-8), and the locking and lag of sub-011 and sub-017 after correction are given per condition. Not done, a run of clean_rawdata itself, as MATLAB is not available (a port was used), and a separate test of the IClabel, dipole and clustering steps.",
'results':re}]
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
D.ignore_aliases=lambda *a:True
keys=list(d)
open(p,'w').write(head+'\n'+yaml.dump(d,Dumper=D,sort_keys=False,width=105,allow_unicode=True))
open('questions/jacobsen-2022-mobile.yaml','w').write('''# Questions from attempt jacobsen-2022-mobile-01 (author revision after verifier round 1, 2026-12-30) about
# the claims file claims/jacobsen-2022-mobile.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
'''+yaml.dump({'paper':'doi:10.3389/fspor.2022.945341','questions':[
{'claim':'gpm-terrain-effect','asked':'2026-12-30','question':"The criterion says that the settings the analysis code leaves to EEGLAB 2020.0 and FieldTrip amount to a two-sided test at 0.05 overall. The code's decision rule is different. Should the criterion, which gpm-terrain-cluster, gpm-no-task-effect and gpm-no-interaction also use, describe the released code as testing each tail at 0.05, and which level is the main one?",
'passage':"Methods, Statistical analysis, \"The alpha level was kept at 0.05\". In the code, statcondfieldtrip.m of EEGLAB 2020.0 sets cfg.correcttail = 'alpha'; ft_statistics_montecarlo.m then halves alpha for its mask and leaves the p-values undoubled; plot_ERSP_stats.m and task_clusterEffectSize.m of gaitEEG_task_terrain (v1.0.1) use those p-values with < .05 and not the mask. That is a two-sided level of 0.10.",
'why':"The main outcomes are the same under both rules (undoubled p 0.005 for terrain, 0.083 for task and 0.145 for the interaction). Some variants are not. With the gait clocks of two recordings corrected the terrain test has 0.084 two-sided and 0.042 undoubled, and the interaction test on the paper's 19 folders has 0.052 and 0.026."},
{'claim':'terrain-cluster-topography','asked':'2026-12-30','question':'The criterion takes the channel with the largest absolute difference. The paper does not say whether the greatest effect is signed. Should the largest difference in the direction of the effect (less power on uneven terrain) be listed as a second reading?',
'passage':'Results, Gait-phase related power modulations, "The topography of the cluster showed the greatest effect of terrain around the vertex".',
'why':'The reading decides the outcome. The largest absolute difference is at I1 (-0.39 dB, more power on uneven terrain), which gives not reproduced. The largest difference in the direction of the effect is at Cz (+0.34 dB), in the main analysis and under all five seeds, which would give reproduced.'}]},Dumper=D,sort_keys=False,width=105,allow_unicode=True))
E
python3 $TMPDIR/rec.py; git diff --stat attempts; git diff attempts | head -80; python3 tools/entry.py check entries/jacobsen-2022-mobile; grep -n "—\|\brather\b" attempts/jacobsen-2022-mobile-01.yaml questions/jacobsen-2022-mobile.yaml | head; ls tools
```

```
1
1
Installed kernelspec registry-jacobsen-2022-mobile in executed/jacobsen-2022-mobile/.venv/share/jupyter/kernels/registry-jacobsen-2022-mobile
0 error(s)
pass  reproduce_jacobsen_2022_mobile.ipynb  (2340 s)

real	39m19.473s
user	107m20.153s
sys	7m16.337s
Wed Dec 30 07:03:21 UTC 2026
```

```
{'terrain-difficulty-rating': [2, 1, 171], 'stride-time-terrain': [0.83, -2.14], 'stride-time-task': [0.532, -1.033], 'stride-variability-terrain': [0.374, -0.749], 'gait-cycles-detected': [211.2, 227.6, 236.5, 191.6, 189.2], 'eeg-preprocessing-yield': [3.3, 57.5, 204.3, 219.5, 236.4, 183.9, 177.6], 'gpm-terrain-cluster': 1.332, 'footprint-distance': 2.112, 'supp-pipeline-comparison': [0.97, 1.97, 1.41, 0.83, 2.61, 0.0, 1.34, 1.26, 0.7, 0.36]}
[('gpm-terrain-cluster', 'partially_reproduced')]
 attempts/jacobsen-2022-mobile-01.yaml | 1300 ++++++++++++++++++++-------------
 1 file changed, 794 insertions(+), 506 deletions(-)
diff --git a/attempts/jacobsen-2022-mobile-01.yaml b/attempts/jacobsen-2022-mobile-01.yaml
index 6db00e51..1f92b3ee 100644
--- a/attempts/jacobsen-2022-mobile-01.yaml
+++ b/attempts/jacobsen-2022-mobile-01.yaml
@@ -29,8 +29,8 @@ inputs:
   - what: The default cortex surface with the Desikan-Killiany atlas and its lobes (tess_cortex_pial_low.mat),
       used for the three source claims.
     source: https://github.com/brainstorm-tools/brainstorm3 at commit c7a8356442d100f2986785a2685c1de263cd7f78
-  - what: An earlier snapshot of the same dataset, for the variants with 19 different people (its sub-07,
-      sub-08, sub-13 and sub-26) and to trace the findings. No outcome rests on it.
+  - what: An earlier snapshot of the same dataset, for the variants with 19 different people (its sub-07, sub-08,
+      sub-13 and sub-26) and to trace the findings. No outcome rests on it.
     source: doi:10.18112/openneuro.ds003039.v1.0.0
 outcomes:
   - claim: terrain-difficulty-rating
@@ -41,12 +41,12 @@ outcomes:
[... 120 more lines not kept]
```

**Agent**

The clean run passed in 39 minutes. Now I'm checking its outputs line by line against the numbers I wrote the text from.

**Agent calls Bash**

```bash
cd  sed -i 's/width=105/width=101/g' $TMPDIR/rec.py; git show HEAD:attempts/jacobsen-2022-mobile-01.yaml > attempts/jacobsen-2022-mobile-01.yaml; python3 $TMPDIR/rec.py >/dev/null; git diff --stat attempts
python3 - <<'E'
import json,re,os,glob,sys
n=json.load(open('executed/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb'))
T=os.environ['TMPDIR']
dev=set(l.rstrip() for f in glob.glob(T+'/o_*.txt') for l in open(f))
for i,c in enumerate(n['cells']):
    if c['cell_type']!='code': continue
    t=''.join(''.join(o.get('text',[])) for o in c['outputs'] if o['output_type']=='stream')
    err=[o for o in c['outputs'] if o['output_type']=='error']
    miss=[l for l in t.split('\n') if l.strip() and l.rstrip() not in dev]
    if i in (15,21,24,27,30,33,36,4,5,6): miss=[]   # not in the cache run
    if err or miss: print(i,len(miss),err,*miss[:4],sep='\n   ')
# numbers in every conclusion against numbers printed above it
for i,c in enumerate(n['cells']):
    s=''.join(c['source'])
    if s.startswith('**Result'):
        o=''.join(''.join(x.get('text',[])) for q in n['cells'][:i] for x in q.get('outputs',[]) if x['output_type']=='stream')
        nums=set(re.findall(r'\d+\.\d+',s)); un=[v for v in nums if v not in o and v.rstrip('0') not in o]
        if un: print('cell',i,un)
E
python3 tools/entry.py check entries/jacobsen-2022-mobile; python3 -c "
import yaml;d=yaml.safe_load(open('attempts/jacobsen-2022-mobile-01.yaml'));q=yaml.safe_load(open('questions/jacobsen-2022-mobile.yaml'))
from collections import Counter;print(Counter(o['outcome'] for o in d['outcomes']),[o['claim'] for o in d['outcomes'] if o.get('seed_sensitive')],len(d['findings']),[x['claim'] for x in q['questions']])"
git status --short | grep -v '^?? \.'
```

```
attempts/jacobsen-2022-mobile-01.yaml | 901 +++++++++++++++++++++++-----------
 1 file changed, 601 insertions(+), 300 deletions(-)
11
   10
   []
   Stride times in the authors' file, s:
            ST even  DT even  ST uneven  DT uneven
   sub-005   1.0184   1.0431     1.0557     1.1077
   sub-007   1.0184   1.0431     1.0557     1.1077
13
   16
   []
   Condition means (s and %):
       measure             sample strides kept by  ST even  DT even  ST uneven  DT uneven
   stride time  main, 16 distinct  order and time    1.106    1.127      1.145      1.181
   stride time  main, 16 distinct       time only    1.106    1.127      1.144      1.182
18
   9
   []
                                           F    df        p  eta2p      d
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -laR scripts | head; git log --oneline -1 -- scripts; timeout 60 python3 tools/entry.py all entries/jacobsen-2022-mobile 2>&1 | tail -4; python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/jacobsen-2022-mobile-01.yaml'))
v=d['verifications'][0]; print(v['reviewed'][:300])
for r in v['results']:
    if r['claim'] in('gpm-terrain-effect','gpm-terrain-cluster','supp-pipeline-comparison','supp-dipolar-clustering-similar','stride-time-task','gpm-beta-sources'): print('\n',r)
for o in d['outcomes']:
    if o['claim'] in('supp-pipeline-comparison','terrain-cluster-sources','ersp-beta-sources'): print('\n',o['claim'],o['outcome'],o.get('assumed'),o['notes'][-700:])
E
sed -n 50,64p entries/jacobsen-2022-mobile/README.md; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 30 05:23 scripts
0 error(s)
pass  reproduce_jacobsen_2022_mobile.ipynb  (2340 s, reused)
reused the executed copies of 2026-12-30 07:03 UTC: nothing the run reads has changed since (hash 44771b61e56c). Nothing was executed and no environment was built; --fresh runs it again.
Round 1. The executed notebook of the first run with the conclusion cells and the summary removed, the helper module and the claims file, with the paper; it tested helper functions on synthetic data, compared them with the authors' code and checked the archive for the blocked claim. It did not re-ru

 {'claim': 'stride-time-task', 'agrees': True, 'outcome': 'partially_reproduced', 'reason': "The effect holds (p = 0.0009). ηp² = 0.532 (needs 0.54 or more) and d = −1.03 (needs 1.07 or more in size) both miss (cell 19). The paper's values return only with its repeated recordings.", 'response': 'No change needed.'}

 {'claim': 'gpm-terrain-effect', 'agrees': True, 'outcome': 'reproduced', 'reason': 'p = 0.008, 20–28 Hz, 4–16% (cell 39). It becomes p = 0.087 once two misaligned gait clocks are corrected (B1). It called the outcome fragile. B1. Correcting them changes gpm-terrain-effect from p = 0.008 to 0.087, and removes the beta cluster and its topography. With 19 people and corrected clocks the significant cluster is at 6–14 Hz, 22–45%, not in beta. The conclusion must say this.', 'response': "Outcome kept. The conclusion and the summary now say that the clock correction removes the beta cluster (p = 0.084 for the smallest cluster, 0.105 for the one in beta) and that with 19 people the cluster is at 6 to 14 Hz. Added the run without sub-011 and sub-017 (p = 0.03, in beta), a leave-one-out table with p, extent and d, the two clocks corrected one at a time, and the undoubled p of the authors' rule."}

 {'claim': 'gpm-terrain-cluster', 'agrees': False, 'outcome': 'partially_reproduced', 'reason': 'Placement and signs hold under every seed. d = 1.313 fits under the
[... 28 more lines not kept]
```

**Agent**

The round 1 revision is finished. The notebook re-ran from a clean environment in 39 minutes, the entry's checks give 0 errors, and I matched the conclusions to the new outputs. Nothing is committed.

## Main correction
**Channel rejection was wrong (B4).** I had used the 40% limit inside `clean_channels.m`. The authors call it through `pop_clean_rawdata`, which passes 50%. With that fixed, the average number of channels removed falls from 4.3 to 3.3 (paper: 2), and every EEG number was recomputed. The remaining gap is unexplained, because the authors don't publish which channels they removed.

## Outcomes
There are now 16 reproduced, 10 partially reproduced, 3 not reproduced and 1 blocked.

| Claim | Before | Now | Why |
|---|---|---|---|
| `supp-pipeline-comparison` | partially reproduced | not reproduced | Pipeline D now changes the footprint more than E, including under three of five seeds |
| `supp-dipolar-clustering-similar` | reproduced | partially reproduced | The beta increase appears in only one of the two windows |

- **Now seed-sensitive:** `terrain-cluster-sources` keeps its outcome, but two of five seeds would give not reproduced.
- **Disagreement kept:** the verifier would give `gpm-terrain-cluster` partially reproduced. I kept reproduced because the protocol uses the claim's own seed. There d is 1.332 against a limit of 1.342, and three of the five seeds exceed it.

## Added
- **Gait clocks (B1):**
  - The terrain effect survives leaving out the two misaligned recordings (p = 0.03), but not correcting their clocks (p = 0.084).
  - The notebook now has a leave-one-out table and per-condition clock checks.
- **Pipeline C/D bug (B6):** confirmed in the authors' script and run as a variant. With their call, E ranks first as in the paper. It is recorded as a new finding.
- **Other outputs:**
  - the p-values under the authors' own decision rule
  - the signed topography reading, where Cz comes first
  - the two code faults behind the power decreases, separately and together
  - ICA convergence, eye probabilities, rejection reasons and channel order
- **Checks of rewritten steps:** on one recording, channel rejection matches a line-by-line port of the original, and ASR (artifact subspace reconstruction) matches asrpy.
- **Questions for a reader:** two, on the significance level of the cluster test and on signed or absolute topography.

## Not done
- `clean_rawdata` itself was not run, because MATLAB is not available; the port stands in for it.
- The IClabel, dipole and clustering steps were not tested separately. The verifier had only read them, and both changed outcomes rest on the dipole and clustering steps.

## End of run

44 turns, 93 minutes, $4.33 at API prices, result: success.
