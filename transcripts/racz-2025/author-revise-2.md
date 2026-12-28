# racz-2025 · author-revise-2 · run 52148313467

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/racz-2025/verifier-2-report.md; ls -R entries/racz-2025 | head -60; ls transcripts/racz-2025 questions paper; wc docs/protocol.md entries/racz-2025/*
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1428941b-52ec-4fbd-9a7c-1ff8226b688a/tool-results/b7b3q1fbp.txt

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
Sun Dec 27 18:04:29 UTC 2026
**1. Outcomes and assumptions**

I agree with all 16 stated outcomes. Cell numbers are those of the current `reproduce_racz_2025.ipynb`; "controls" is `preprocessing_controls.ipynb`.

| Claim | Outcome in record | Agree | Basis |
|---|---|---|---|
| table1-groups-matched | reproduced | yes | Cell 29 |
| table1-clinical-characteristics | reproduced | yes | Cell 32 |
| methods-rejected-components | partially_reproduced | yes | Cell 38: no group difference, all three means out of tolerance |
| fig1-representative-slopes (assumed) | not_reproduced | yes | Cell 45: F5 is significant in all ten runs, 0 of 8 slopes in tolerance |
| fig3-bimodality-hc | not_reproduced | yes | Cell 41: 55 channels, not 36 |
| fig3-bimodality-sz | not_reproduced | yes | Cell 41: 55 channels, not 35 |
| fig3-bimodality-topography (assumed) | not_reproduced | yes | Cell 48: fraction 1.00 in every region |
| mean-slopes-no-group-difference | reproduced | yes | Cell 51 |
| broadband-no-group-difference | reproduced | yes | Cell 54 |
| fig4-da-variability-reduced | partially_reproduced | yes, fragile | Cell 57: unadjusted p above 0.05 in 4 of 10 runs |
| fig4-vn-tendency | reproduced | yes | Cell 60: one of ten runs disagrees |
| fig4-sm-tendency | not_reproduced | yes | Cell 63: p above 0.05 in all ten runs |
| fig4-val-fp-dmn-not-significant | partially_reproduced | yes | Cell 66: DMN mean in SZ out of tolerance in all ten runs |
[... 456 more lines not kept]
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
 "offset": 430,
 "limit": 390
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
[... 370 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/racz-2025/README.md entries/racz-2025/entry.yaml; ls attempts* 2>/dev/null | head; git ls-files | grep racz; git show --stat HEAD | head -20; git diff --stat
```

```
# Racz et al. (2025) from Zenodo 14808296

Tests the findings of [Racz et al. (2025)](https://doi.org/10.1038/s41537-025-00568-3) on the raw EEG and clinical
data they deposited as [ZENODO:14808296](https://zenodo.org/records/14808296), 38 patients with schizophrenia (SZ) and
39 healthy controls (HC).

| Claim | From the raw EEG | From the authors' preprocessed EEG |
|---|---|---|
| The groups match in age, sex and education | Reproduced | Not applicable |
| Clinical characteristics of the patients | Reproduced | Not applicable |
| MARA removes about 27 components, no group difference | Partially reproduced | Partially reproduced (27.59, HC 26.68, SZ 28.53) |
| Low and high slopes equal at F5, not at P3 | Not reproduced | Reproduced |
| High range steeper at 36 of 55 channels, HC | Not reproduced | Reproduced (36) |
| High range steeper at 35 of 55 channels, SZ | Not reproduced | Reproduced (35) |
| Bimodality strongest over parieto-occipital and central regions | Not reproduced | Reproduced |
| Mean slopes do not differ between groups | Reproduced | Reproduced |
| Broadband slope does not differ | Reproduced | Reproduced |
| Variability of the high-range slope lower in SZ, dorsal attention network | Partially reproduced | Reproduced |
| Same tendency in the visual network | Reproduced | Reproduced |
| Same tendency in the somatomotor network | Not reproduced | Reproduced |
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/racz-2025-01.yaml
```

```
<persisted-output>
Output too large (49.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1428941b-52ec-4fbd-9a7c-1ff8226b688a/tool-results/b68amp9gr.txt

Preview (first 2KB):
schema_version: 3
id: racz-2025-01
datasets:
- archive: zenodo
  id: '14808296'
  version: '14808296'
  doi: 10.5281/zenodo.14808296
  relation: primary
paper: doi:10.1038/s41537-025-00568-3
date: '2026-12-27'
entry: racz-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
ls -laR executed/racz-2025 | head -30; cat claims/racz-2025.yaml | head -400 | cut -c1-400
```

```
executed/racz-2025:
total 740
drwxr-xr-x 3 runner runner   4096 Dec 27 17:30 .
drwxr-xr-x 3 runner runner   4096 Dec 27 18:04 ..
-rw-r--r-- 1 runner runner    484 Dec 27 17:30 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 27 16:08 .venv
-rw-r--r-- 1 runner runner  19814 Dec 27 17:30 preprocessing_controls.ipynb
-rw-r--r-- 1 runner runner 714163 Dec 27 16:58 reproduce_racz_2025.ipynb
-rw-r--r-- 1 runner runner    275 Dec 27 17:30 result.json

executed/racz-2025/.venv:
total 32
drwxr-xr-x 5 runner runner 4096 Dec 27 16:08 .
drwxr-xr-x 3 runner runner 4096 Dec 27 17:30 ..
-rw-r--r-- 1 runner runner    1 Dec 27 16:08 .gitignore
-rw-r--r-- 1 runner runner    0 Dec 27 16:08 .lock
-rw-r--r-- 1 runner runner   43 Dec 27 16:08 CACHEDIR.TAG
drwxr-xr-x 2 runner runner 4096 Dec 27 16:08 bin
drwxr-xr-x 3 runner runner 4096 Dec 27 16:08 lib
lrwxrwxrwx 1 runner runner    3 Dec 27 16:08 lib64 -> lib
[... 410 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
for n in ['reproduce_racz_2025','preprocessing_controls']:
    p=f'executed/racz-2025/{n}.ipynb'
    if not os.path.exists(p): p=f'entries/racz-2025/{n}.ipynb'
    nb=json.load(open(p))
    out=open(f"{os.environ['TMPDIR']}/{n}.txt",'w')
    for i,c in enumerate(nb['cells']):
        out.write(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source'])+'\n')
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
            out.write('--- OUT\n'+t[:6000]+'\n')
    out.close(); print(p, os.path.getsize(out.name))
E
echo $TMPDIR
```

```
executed/racz-2025/reproduce_racz_2025.ipynb 136831
executed/racz-2025/preprocessing_controls.ipynb 14181
/tmp/claude-1001
```

**Agent calls Bash**

```bash
sed -n 1,400p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1428941b-52ec-4fbd-9a7c-1ff8226b688a/tool-results/b68amp9gr.txt | head -c 26000
```

```
schema_version: 3
id: racz-2025-01
datasets:
- archive: zenodo
  id: '14808296'
  version: '14808296'
  doi: 10.5281/zenodo.14808296
  relation: primary
paper: doi:10.1038/s41537-025-00568-3
date: '2026-12-27'
entry: racz-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 345 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +26000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1428941b-52ec-4fbd-9a7c-1ff8226b688a/tool-results/b68amp9gr.txt
```

**Agent calls Bash**

```bash
cat $TMPDIR/preprocessing_controls.txt
```

```
ainst 0.1267).
  deviations:
  - The Methods' 4th order zero-phase Butterworth filter has two readings, and both are run, (a) a 4th order design forward
    and backward and (b) a 2nd order design forward and backward. Measured values are those of (a).
  - Python port of the MATLAB analysis. ICA is a port of EEGLAB's extended Infomax with its default constants. MARA is
    a port of MARA.m that uses the plugin's own training data and head model. The IRASA port gives the paper's network
    statistics to the printed digits on the authors' preprocessed EEG.
  - The paper gives no ICA seed. One seed, that of the claim methods-rejected-components, serves all claims, with four
    more as the protocol asks.
  - Resampling to 256 Hz, notch length and edge padding follow the defaults of the EEGLAB functions that script_00_preproc_ec_mara.m
    calls (pop_resample, pop_eegfiltnew).
  - Participants and 30 s epochs are from miscellaneous/fnames_times_ec.mat of the paper's code, as the claims file says;
    the dataset does not give them.
  - The 30 patients include sch_002 and sch_021, whose files hold one recording. The result without either is shown.
- claim: fig4-topography
  outcome: partially_reproduced
  notebook: reproduce_racz_2025.ipynb
  output: claim:fig4-topography
  notes: With filter (a), sigma(beta_hi) is higher in HC at 51 of 55 channels, and the difference is largest over the
    parieto-occipital channels (0.0296 against 0.0204 and 0.0200 over the channels in neither region). The left frontal
[... 301 more lines not kept]
```

```
##### 0 markdown 
# Controls on the preprocessing of Racz et al. (2025), Zenodo 14808296

**Paper.** Racz et al. (2025), *Schizophrenia* 11, 20, [doi:10.1038/s41537-025-00568-3](https://doi.org/10.1038/s41537-025-00568-3). The claims file was written from the published open access article
with its supplement. **Dataset.** [Zenodo 14808296](https://zenodo.org/records/14808296), doi:10.5281/zenodo.14808296, version 14808296.

The claims are tested in `reproduce_racz_2025.ipynb`. **This notebook decides no outcome.** It answers two questions about that analysis that need more ICA runs.

1. Does it matter that the 30 s epoch is cut out before it is filtered? The claims file fixes that order. Here the whole recording is filtered and the epoch is cut from it afterwards, so that no filter edge
   falls inside the epoch.
2. With the authors' filters and a new ICA the main notebook finds no bimodal channel. That was one ICA seed, and in many participants the ICA stopped at EEGLAB's limit of 512 steps. Here it has five seeds, and the first is
   continued until it converges (at most 2048 steps).

The outside inputs are the authors' epoch list (`samuelracz/schizophrenia_EI_variability` at commit c8acc84) and MARA's training data and head model (`irenne/MARA` at commit 24e3671). The seeds are those of the main notebook,
from `racz-2025/methods-rejected-components`.

| Claims these controls bear on | Status |
|---|---|
| fig3-bimodality-hc, fig3-bimodality-sz, methods-rejected-components, the five claims on sigma(beta_hi) of Figure 4 and fig5-da-variability-panss-positive | tested in the main notebook; controls here |
| the other claims | tested in the main notebook; no control here |
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 27000 $TMPDIR/reproduce_racz_2025.txt
```

```
##### 0 markdown 
# Reproducing Racz et al. (2025) from Zenodo 14808296

**Paper.** Racz FS, Farkas K, Becske M, Molnar H, Fodor Z, Mukli P, Csukly G (2025). Reduced temporal
variability of cortical excitation/inhibition ratio in schizophrenia. *Schizophrenia* 11, 20.
[doi:10.1038/s41537-025-00568-3](https://doi.org/10.1038/s41537-025-00568-3). The claims file was written from the
published open access article (Europe PMC, PMC11836122) with its supplement.

**Dataset.** [Zenodo 14808296](https://zenodo.org/records/14808296), doi:10.5281/zenodo.14808296, pinned because the
paper's Data availability statement cites this record. It is also the only version of the deposit. Files read:
`schizophrenia_EI_dynamics_table.xlsx` (MD5 c50c01d570bf969c3fc2f7760de7ba5d, checked below) and
`sch_resting_64ch_ec.zip` (MD5 in the record 72ee823927bf2de20faa298664e9d160), which is read in place and only in
part, so its MD5 is not checked. Recordings read whole are checked against the CRC-32 the zip stores.

**Outside inputs.** From the paper's code repository, `samuelracz/schizophrenia_EI_variability` at commit c8acc84:
the list of the 61 participants and their 30 s epochs, the authors' preprocessed EEG, and their demographics table.
From `irenne/MARA` at commit 24e3671: the training data and head model of MARA, the artifact classifier the paper uses.

**What decides an outcome.** The dataset's raw EEG, preprocessed as the Methods say. The Methods' "4th order zero-phase
Butterworth" has two readings and both are run: (a) a 4th order design run forward and backward, (b) a 2nd order design run
[... 442 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27000 $TMPDIR/reproduce_racz_2025.txt | head -c 28000
```

```
55
        2.0 authors' filters    2.084    2.038   -0.046 0.018                19

Bias of beta_hi - beta_lo, averaged over the four slopes: {'none': -0.015, 'Butterworth (a)': 0.553, 'Butterworth (b)': 0.726, "authors' filters": 0.005}


##### 24 markdown 
The Methods' filter makes a spectrum with one slope look bimodal. On noise it lowers beta_lo and raises beta_hi, so that beta_hi exceeds beta_lo by 0.55 with reading (a) and 0.73 with (b), at all 55 channels and whatever the true slope.
Without a filter, or with the filters of the authors' files, the difference is between -0.07 and 0.05. A difference of this size in the EEG after the Methods' filter is therefore no evidence of bimodality in the brain signal.
The bias is the same in both groups, so it does not by itself create or hide a group difference.

##### 25 markdown 
## Measures and tests

##### 26 code 
A5, B5 = [f"a{k}" for k in range(5)], [f"b{k}" for k in range(5)]
CONDS = ["a0", "b0", "authors", "mix_a", "mix_b", "mix_fir", "fir0", "open_a", "open_b"]
NAMES = {"a0": "raw, filter (a)", "b0": "raw, filter (b)", "authors": "authors' preprocessed", "mix_a": "raw, filter (a), authors' ICA", "mix_b": "raw, filter (b), authors' ICA",
         "open_a": "ICA from (a), filter gain removed", "open_b": "ICA from (b), filter gain removed",
         "mix_fir": "raw, authors' filter and ICA", "fir0": "raw, authors' filter, own ICA"}
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +55000 $TMPDIR/reproduce_racz_2025.txt | head -c 28000
```

**Agent calls Bash**

```bash
tail -c +83000 $TMPDIR/reproduce_racz_2025.txt | head -c 28000
```

**Agent calls Bash**

```bash
tail -c +111000 $TMPDIR/reproduce_racz_2025.txt
```

```
{lo[j]:.3f} hi {hi[j]:.3f} (adj. p {b['q'][i]:.4f})")
    print(f"{name:38s} pattern holds: {all(pat)!s:5s} slopes within 10%: {sum(ok)} of 8 | " + " | ".join(txt))
print("Paper:", {f"{a} {b}": v for (a, b), v in exp.items()})
--- OUT
raw, filter (a)                        pattern holds: False slopes within 10%: 0 of 8 | HC F5 lo 0.747 hi 1.502 (adj. p 0.0000) | HC P3 lo 0.406 hi 2.531 (adj. p 0.0000) | SZ F5 lo 0.704 hi 1.696 (adj. p 0.0000) | SZ P3 lo 0.334 hi 2.173 (adj. p 0.0000)
raw, filter (a), seed + 1000           pattern holds: False slopes within 10%: 0 of 8 | HC F5 lo 0.752 hi 1.504 (adj. p 0.0000) | HC P3 lo 0.409 hi 2.537 (adj. p 0.0000) | SZ F5 lo 0.716 hi 1.701 (adj. p 0.0000) | SZ P3 lo 0.334 hi 2.176 (adj. p 0.0000)
raw, filter (a), seed + 2000           pattern holds: False slopes within 10%: 0 of 8 | HC F5 lo 0.764 hi 1.548 (adj. p 0.0000) | HC P3 lo 0.418 hi 2.543 (adj. p 0.0000) | SZ F5 lo 0.709 hi 1.690 (adj. p 0.0000) | SZ P3 lo 0.331 hi 2.179 (adj. p 0.0000)

--- OUT
raw, filter (a), seed + 3000           pattern holds: False slopes within 10%: 0 of 8 | HC F5 lo 0.752 hi 1.504 (adj. p 0.0000) | HC P3 lo 0.409 hi 2.529 (adj. p 0.0000) | SZ F5 lo 0.707 hi 1.702 (adj. p 0.0000) | SZ P3 lo 0.331 hi 2.183 (adj. p 0.0000)
raw, filter (a), seed + 4000           pattern holds: False slopes within 10%: 0 of 8 | HC F5 lo 0.757 hi 1.519 (adj. p 0.0000) | HC P3 lo 0.408 hi 2.537 (adj. p 0.0000) | SZ F5 lo 0.712 hi 1.697 (adj. p 0.0000) | SZ P3 lo 0.335 hi 2.176 (adj. p 0.0000)
raw, filter (b)                        pattern holds: False slopes within 10%: 0 of 8 | HC F5 lo 0.731 hi 1.609 (adj. p 0.0000) | HC P3 lo 0.326 hi 2.567 (adj. p 0.0000) | SZ F5 lo 0.620 hi 1.820 (adj. p 0.0000) | SZ P3 lo 0.275 hi 2.216 (adj. p 0.0000)

--- OUT
raw, filter (b), seed + 1000           pattern holds: False slopes within 10%: 0 of 8 | HC F5 lo 0.731 hi 1.623 (adj. p 0.0000) | HC P3 lo 0.314 hi 2.573 (adj. p 0.0000) | SZ F5 lo 0.626 hi 1.789 (adj. p 0.0000) | SZ P3 lo 
[... 368 more lines not kept]
```

```
"p_FDR", "HC in tol.", "SZ in tol."]).round(4).to_string(index=False))


print("\nDA under every condition (paper: mean 0.1264 against 0.0955, t = 2.7353, p = 0.0082, significant after FDR)")
by_condition("DA", "mean", 0.1264, 0.0126, 0.0955, 0.0096)


def variant(title, **kw):
    """The six networks with another choice in the measure, for the main conditions and all seeds."""
    band = kw.pop("band", "hi")
    print("\n" + title)
    for c in ("a0", "b0", "authors"):
        d = networks(c, band, "sd", **kw)
        print(f"  {NAMES[c]:24s}", "; ".join(f"{n} {r.HC:.4f} / {r.SZ:.4f}, p {r.p:.4f}, adj. {r.p_FDR:.4f}" for n, r in d.iterrows()))
    for k, runs in (("a", A5), ("b", B5)):
        d = [networks(c, band, "sd", **kw) for c in runs]
        print(f"  filter ({k}), runs of {len(runs)} with SZ lower and unadjusted p < 0.05:", {n: sum(bool(q.p[n] < 0.05 and q.stat[n] > 0) for q in d) for n in NETS}, "; with adjusted p < 0.05:", {n: sum(bool(q.p_FDR[n] < 0.05 and q.stat[n] > 0) for q in d) for n in NETS})


print("\nHC / SZ centre, unadjusted and adjusted p of sigma(beta_hi) in all networks:")
[... 336 more lines not kept]
```

```
MN under both filter readings and all seeds (smallest unadjusted p 0.1175). Not all values are within tolerance: the DMN mean in SZ is 0.1341 with (a) and 0.1274 with (b) against 0.1134, and it is out in all ten runs; with (a) the VAL median in HC (0.1177) and the FP mean in SZ (0.1194) are out too. Without log interpolation the median in SZ is not lower in DMN with (a) (0.1218 against 0.1267; table in the DA section).

##### 68 markdown 
## fig4-topography

> Across the scalp sigma(beta_hi) is generally lower in SZ than in HC, most clearly over the parieto-occipital cortex and with another cluster over the left frontal lobe.

##### 69 code ['claim:fig4-topography']
LF = {"without FC": np.isin(ei.CH, "FP1 AF3 F7 F5 F3".split()), "with FC": np.isin(ei.CH, "FP1 AF3 F7 F5 F3 FC5 FC3 FC1".split())}
maps = {}
for c, keep, name in RUNS:
    h, s_, p, q = channels(c, "hi", "sd", keep)
    d = h - s_
    if keep is None:
        maps[c] = (h, s_)
    po, lf = [], []
    for k, L_ in LF.items():
        rest = ~(PO | L_)
        po.append(d[PO].mean() > d[rest].mean())
        lf.append(d[L_].mean() > d[rest].mean())
[... 325 more lines not kept]
```

**Agent**

The report needs mostly text corrections plus a few outputs. Before editing, I'll read the helper: the 0.49 against 0.822 comparison could mean a bug in the ports, and that would matter.

**Agent calls Bash**

```bash
cat entries/racz-2025/ei_slopes.py; date -u
```

```
<persisted-output>
Output too large (31.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1428941b-52ec-4fbd-9a7c-1ff8226b688a/tool-results/bm7xvfsml.txt

Preview (first 2KB):
"""Time-resolved spectral slopes of resting EEG, after Racz et al. (2025), from Zenodo 14808296.

Where the parameters come from. "Claims (P)", "(I)" and so on are the shared methods at the top of
claims/racz-2025.yaml, which cite the paper and its code. "Code" is
github.com/samuelracz/schizophrenia_EI_variability at CODE_COMMIT.

- Participants and epochs: miscellaneous/fnames_times_ec.mat of the code (claims S).
- 55 channels, 256 Hz, 0.5 to 100 Hz Butterworth, notches, extended Infomax ICA, MARA, common average:
  claims (P). Filter order is open, so `preprocess` takes it: reading (a) is butter(4) run forward and
  backward, reading (b) is butter(2) run forward and backward (order 4 in total).
- IRASA and the slope fits: claims (I), from amri_sig_fractal.m, amri_sig_filtfft.m, amri_sig_plawfit.m.
- Networks: claims (N), from func_map_to_RSN.m.
- Resampling filter to 256 Hz, FIR notch length and edge padding: the defaults of EEGLAB's pop_resample
  (Kaiser FIR, cutoff 0.9 and transition 0.2 of the new Nyquist limit) and pop_eegfiltnew (Hamming FIR,
  order 3.3 / transition width), the functions script_00_preproc_ec_mara.m calls.
- Infomax constants: the defaults of EEGLAB's runica (learning rate 0.00065/log(channels), block
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/mara && cd $TMPDIR/mara && for f in MARA.m; do curl -sfL https://raw.githubusercontent.com/irenne/MARA/24e36719362bf24c7bb09f063bbca7523fb5f404/$f -o $f; done; wc -l MARA.m; cat MARA.m
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "entries/racz-2025/ei_slopes.py",
 "offset": 20,
 "limit": 430
}
```

```
20	  fit uses SciPy's least squares in place of MATLAB's lsqcurvefit.
21	- Controls on the preprocessing, not in the paper: noise with one known slope through each filter
22	  (`synthetic_slopes`), component removal found with one filter and applied to the epoch filtered with
23	  another ("open_a", "open_b" in `participant`), and `participant_controls` (filtering the whole recording
24	  before the epoch is cut, more ICA seeds and more ICA steps with the authors' filters).
25	"""
26	
27	import os
28	
29	for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
30	    os.environ.setdefault(_v, "1")
31	
32	import concurrent.futures as cf
33	import hashlib
34	import io
35	import multiprocessing as mp
36	import re
37	import struct
38	import threading
39	import time
[... 410 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/racz-2025/ei_slopes.py",
 "offset": 450
}
```

```
450	    S = []
451	    for h in hset:
452	        r = Fraction(float(h)).limit_denominator(100)
453	        up, down = power(r.numerator, r.denominator, A), power(r.denominator, r.numerator, B)
454	        S.append([np.sqrt(a * b) for a, b in zip(up, down)])
455	    return f[k], [np.median([s[j] for s in S], 0) for j in range(len(proj))]
456	
457	
458	def slope(f, P, band, interp=True):
459	    """Minus the slope of log power on log frequency; interp first puts the points evenly in log frequency."""
460	    k = (f >= band[0]) & (f <= band[1])
461	    x, y = np.log10(f[k]), np.log10(P[k])
462	    if interp:
463	        x2 = np.linspace(x[0], x[-1], len(x))
464	        i = np.clip(np.searchsorted(x, x2, side="right") - 1, 0, len(x) - 2)
465	        g = ((x2 - x[i]) / (x[i + 1] - x[i]))[:, None]
466	        x, y = x2, y[i] * (1 - g) + y[i + 1] * g
467	    xc = x - x.mean()
468	    return -(xc @ y) / (xc @ xc)
469	
[... 217 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/mara; curl -sfL https://raw.githubusercontent.com/sccn/eeglab/2021.0/functions/popfunc/pop_runica.m -o pop_runica.m; grep -n "lrate\|getrank\|tmprank" pop_runica.m; curl -sfL https://raw.githubusercontent.com/sccn/eeglab/2021.0/functions/sigprocfunc/runica.m -o runica.m; grep -n "DEFAULT_\|nochange\|rand" runica.m | head -70
cd - >/dev/null; ls executed/racz-2025/.venv/bin | grep python; ls $TMPDIR; nproc
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/diag.py <<'E'
import sys, os, time
sys.path.insert(0,'entries/racz-2025')
import numpy as np, zlib, ei_slopes as ei, concurrent.futures as cf, multiprocessing as mp
SEED=zlib.crc32(b"racz-2025/methods-rejected-components")
tr,inv=ei.fetch(ei.MARA_URL+"fv_training_MARA.mat"),ei.fetch(ei.MARA_URL+"inv_matrix_icbm152.mat")
M=ei.Mara(tr,inv)
def own(a):
    """ICA in the authors' kept subspace; MARA on it"""
    d=a-a.mean(1,keepdims=True)
    U,s,_=np.linalg.svd(d,full_matrices=False); k=int((s>1e-3*s[0]).sum()); U=U[:,:k]
    W,st=ei.runica(U.T@d,SEED)
    return W@U.T, k, st
def job(z):
    p,x,a=z; t=time.time(); out=[p]
    W,k,st=own(a); bad=M.artifacts(W,a); out+=[k,int(bad.sum()),st]
    v=np.array([(np.outer(A,s)).var() for A,s in zip(np.linalg.pinv(W).T, W@(a-a.mean(1,keepdims=True)))]) 
    out.append(round(v[bad].sum()/v.sum(),3))
    for f in ('a','fir'):
        y=ei.filter_epoch(x,f); W,st=ei.runica(y,SEED); b=M.artifacts(W,y); A=np.linalg.pinv(W); T=ei.mixture(a,y)
        C=A-A.mean(0); q=ei.butter(4,(1,45),'band',fs=256,output='sos'); S=ei.sosfiltfilt(q,W@y,axis=1); P=(C**2).sum(0)*S.var(1)
        r=np.linalg.norm(T@A,axis=0)/np.linalg.norm(C,axis=0)
        # power-weighted
        out.append((f,'n',int(b.sum()),'kept frac where rejected / accepted (median)',round(np.median(r[b]),2),round(np.median(r[~b]),2),'r in .2-.8:',int(((r>.2)&(r<.8)).sum()),
          'power share rejected',round(P[b].sum()/P.sum(),2),'authors kept share of own rejected pow',round((P[b]*np.minimum(r[b],1.5)**2).sum()/P[b].sum(),2),'steps',st))
    return out,time.time()-t
if __name__=='__main__':
    ar=ei.Archive(); ep=ei.read_epoch_list(); lab=ar.labels("sch_002")
    ids=list(ep)[::int(sys.argv[1])]
    ei.runica(np.random.default_rng(0).standard_normal((4,2000)),0)
    with cf.ProcessPoolExecutor(4,mp.get_context('fork')) as ex:
        for f in [ex.submit(job,(p,ar.epoch(p,*ep[p],lab),ei.read_author_edf(p))) for p in ids]:
            o,t=f.result(); print(o[:5],round(t,1)); [print('    ',q) for q in o[5:]]
E
time executed/racz-2025/.venv/bin/python $TMPDIR/diag.py 8 2>&1 | tail -40
```

```
entries/racz-2025/ei_slopes.py:375: RuntimeWarning: overflow encountered in power
  f = lambda p, x: np.exp(p[0]) / x ** np.exp(p[1]) - p[2]
entries/racz-2025/ei_slopes.py:375: RuntimeWarning: overflow encountered in power
  f = lambda p, x: np.exp(p[0]) / x ** np.exp(p[1]) - p[2]
entries/racz-2025/ei_slopes.py:375: RuntimeWarning: overflow encountered in power
  f = lambda p, x: np.exp(p[0]) / x ** np.exp(p[1]) - p[2]
entries/racz-2025/ei_slopes.py:375: RuntimeWarning: overflow encountered in power
  f = lambda p, x: np.exp(p[0]) / x ** np.exp(p[1]) - p[2]
['sch_002', 33, 2, 512, np.float64(0.033)] 22.5
     ('a', 'n', 12, 'kept frac where rejected / accepted (median)', np.float64(0.81), np.float64(0.93), 'r in .2-.8:', 20, 'power share rejected', np.float64(0.17), 'authors kept share of own rejected pow', np.float64(0.21), 'steps', 238)
     ('fir', 'n', 29, 'kept frac where rejected / accepted (median)', np.float64(2.03), np.float64(1.92), 'r in .2-.8:', 7, 'power share rejected', np.float64(0.6), 'authors kept share of own rejected pow', np.float64(2.13), 'steps', 512)
['sch_013', 23, 1, 236, np.float64(0.005)] 20.9
     ('a', 'n', 25, 'kept frac where rejected / accepted (median)', np.float64(1.12), np.float64(1.36), 'r in .2-.8:', 6, 'power share rejected', np.float64(0.33), 'authors kept share of own rejected pow', np.float64(1.22), 'steps', 274)
     ('fir', 'n', 30, 'kept frac where rejected / accepted (median)', np.float64(1.48), np.float64(1.2), 'r in .2-.8:', 14, 'power share rejected', np.float64(0.69), 'authors kept share of own rejected pow', np.float64(1.59), 'steps', 512)
['sch_027', 36, 5, 512, np.float64(0.018)] 47.4
     ('a', 'n', 11, 'kept frac where rejected / accepted (median)', np.float64(0.66), np.float64(0.92), 'r in .2-.8:', 17, 'power share rejected', np.float64(0.27), 'authors kept share of own rejected pow', np.float64(0.13), 'steps', 308)
     ('fir', 'n', 25, 'kept frac where rejected / accepted (median)', np.float64(0.92), np.float6
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/mara; for r in develop master 2021.1 eeglab2021.0; do for f in popfunc/pop_runica.m sigprocfunc/runica.m; do o=$(basename $f .m)_$r.m; curl -sL -m 20 -o $o -w "$r $f %{http_code}\n" https://raw.githubusercontent.com/sccn/eeglab/$r/functions/$f & done; done; wait
grep -n "lrate" pop_runica_*.m | head; grep -n "^DEFAULT_\|^MAX_WEIGHT\|nochange *=" runica_develop.m | head -40; grep -n "lrate" runica_develop.m | head -40; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/mara; sed -n 385,475p pop_runica_eeglab2021.0.m; echo =====; F=runica_eeglab2021.0.m; grep -n "^DEFAULT_\|^MAX_\|^MIN_\|^SIGN" $F; sed -n 560,600p $F; echo ....; sed -n 640,700p $F
```

```
pca_opt = 0;
for i = 1:length(g.options)
    if ischar(g.options{i})
        if strcmpi(g.options{i}, 'pca')
            pca_opt = 1;
            pca_ind = i;
        end
    end
end

%------------------------------
% compute ICA on a definite set
% -----------------------------
tmpdata = reshape( EEG.data(g.chanind,:,:), length(g.chanind), EEG.pnts*EEG.trials);
tmprank = getrank(double(tmpdata(:,1:min(3000, size(tmpdata,2)))));
tmpdata = tmpdata - repmat(mean(tmpdata,2), [1 size(tmpdata,2)]); % zero mean 
if ~strcmpi(g.icatype, 'binica')
    try
        disp('Attempting to convert data matrix to double precision for more accurate ICA results.')
        tmpdata = double(tmpdata);
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/mara; F=runica_eeglab2021.0.m; sed -n 775,1050p $F; echo; echo =====SCRIPT; curl -sf https://raw.githubusercontent.com/samuelracz/schizophrenia_EI_variability/c8acc84f7ae4f00ec48b9f9df54ae05dbd317e3e/script_00_preproc_ec_mara.m | sed -n 1,125p
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/lr.py <<'E'
import sys, os, time
sys.path.insert(0,'entries/racz-2025')
import numpy as np, zlib, ei_slopes as ei, scipy.linalg as sl, concurrent.futures as cf, multiprocessing as mp, warnings
warnings.filterwarnings('ignore')
SEED=zlib.crc32(b"racz-2025/methods-rejected-components")
tr,inv=ei.fetch(ei.MARA_URL+"fv_training_MARA.mat"),ei.fetch(ei.MARA_URL+"inv_matrix_icbm152.mat")
M=ei.Mara(tr,inv)
def ica(y,seed,lr):
    n,T=y.shape; d=y-y.mean(1,keepdims=True); S=2*np.linalg.inv(sl.sqrtm(np.cov(d)).real)
    W,st,_=ei._infomax(np.ascontiguousarray((S@d).T),seed%2**32,lr,int(np.ceil(5*np.log(T))),1e-7,512,60.0,0.98,min(6000,T),512)
    return W@S,st
def job(z):
    p,x,a,f,lr=z; t=time.time(); y=ei.filter_epoch(x,f); W,st=ica(y,SEED,lr); P,n=ei.remover(W,y,M)
    return p,f,lr<5e-4,n,st,ei.agreement(a,P@y),ei.agreement(a,y-y.mean(0)),ei.removed_from_rank(a)[0],time.time()-t
if __name__=='__main__':
    ar=ei.Archive(); ep=ei.read_epoch_list(); lab=ar.labels("sch_002"); ids=list(ep)[::8]
    with cf.ThreadPoolExecutor(4) as th: D=dict(zip(ids,th.map(lambda p:(ar.epoch(p,*ep[p],lab),ei.read_author_edf(p)),ids)))
    ei.runica(np.random.default_rng(0).standard_normal((4,2000)),0)
    J=[(p,*D[p],f,lr) for f in ('a','fir') for lr in (0.001,0.00065/np.log(55)) for p in ids]
    with cf.ProcessPoolExecutor(4,mp.get_context('fork')) as ex: R=list(ex.map(job,J))
    print('pid filter lowlr removed steps agree agree_none authors_removed s')
    for r in R: print(*[round(float(v),3) if isinstance(v,float) else v for v in r])
    for f in ('a','fir'):
        for l in (False,True):
            q=[r for r in R if r[1]==f and r[2]==l]; print(f,'low lr' if l else 'lr .001','removed',np.mean([r[3] for r in q]),'agree',np.median([r[5] for r in q]),'none',np.median([r[6] for r in q]),'steps',[r[4] for r in q])
E
date -u; time executed/racz-2025/.venv/bin/python $TMPDIR/lr.py 2>&1 | tail -45
```

```
Sun Dec 27 18:10:50 UTC 2026
pid filter lowlr removed steps agree agree_none authors_removed s
sch_002 a False 10 308 0.901 0.899 22 13.109
sch_013 a False 21 309 0.601 0.631 32 11.46
sch_027 a False 11 325 0.923 0.952 19 12.273
sch_039 a False 15 326 0.839 0.822 31 10.695
sch_103 a False 14 316 0.688 0.671 26 11.621
sch_113 a False 16 315 0.791 0.834 29 11.973
sch_123 a False 23 317 0.543 0.578 31 11.145
sch_136 a False 17 328 0.854 0.852 29 12.328
sch_002 a True 12 238 0.907 0.899 22 13.998
sch_013 a True 25 274 0.559 0.631 32 11.514
sch_027 a True 11 308 0.931 0.952 19 20.226
sch_039 a True 17 238 0.838 0.822 31 10.399
sch_103 a True 11 286 0.648 0.671 26 20.221
sch_113 a True 20 232 0.812 0.834 29 18.513
sch_123 a True 23 462 0.528 0.578 31 15.217
sch_136 a True 32 241 0.818 0.852 29 16.87
sch_002 fir False 28 302 0.767 0.899 22 12.466
sch_013 fir False 31 332 0.371 0.631 32 12.62
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; lscpu | grep -i "model name"; cat executed/racz-2025/.clean-run.json executed/racz-2025/result.json; grep -n "add_argument\|def \|stamp\|fresh" tools/entry.py | head -120
```

```
Sun Dec 27 18:15:47 UTC 2026
Model name:                              AMD EPYC 7763 64-Core Processor
{
 "entry": "racz-2025",
 "hash": "0002fcab514d02fab431281ce8f6b3e81794f1180a1c02045d728aef963e534f",
 "finished": 1798392644,
 "results": [
  {
   "notebook": "reproduce_racz_2025.ipynb",
   "ok": true,
   "seconds": 2970,
   "sha256": "84075bcd3a061dc092bdc63a44ec73a25969bba0d1f16cf7d746bc79c7453cd9"
  },
  {
   "notebook": "preprocessing_controls.ipynb",
   "ok": true,
   "seconds": 1939,
   "sha256": "c43c7c4bca49f2409024e084d790aed5f2d5d8d7577020544199c88fe90bde6c"
  }
 ]
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
git log --oneline | head; git status --short | head; cat questions/README.md | head -40; python tools/entry.py check entries/racz-2025 | tail -5; grep -n "findings\b\|findings_" -n tools/*.py | head -30; grep -ln "verifications:" attempts/*.yaml | head -3; grep -A12 "    findings:$\|^  findings:$" attempts/*.yaml | head -40
```

```
ac329b55 Agent run on racz-2025: verifier-2 (success)
 M tools/build_site.py
 M tools/site_assets/list.js
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch.py <<'E'
p='entries/racz-2025/ei_slopes.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("""- Infomax constants: the defaults of EEGLAB's runica (learning rate 0.00065/log(channels), block
  5*log(frames), annealing 0.98 above 60 degrees, stop at 1e-7, at most 512 steps).
""","""- Infomax constants: the defaults of EEGLAB's runica (block 5*log(frames), annealing 0.98 above 60 degrees,
  stop at 1e-7, at most 512 steps). The starting learning rate is a deviation. The first two notebooks use
  runica's own default, 0.00065/log(channels) = 0.00016. script_00_preproc_ec_mara.m calls pop_runica, which
  passes 0.001 (POP_LRATE; pop_runica.m, line 419 at EEGLAB tag eeglab2021.0). ica_learning_rate.ipynb repeats
  the analysis with 0.001 (`participant_lrate`).
""")
r("FS, NW, WIN, STEP = 256, 12, 2048, 512\n","FS, NW, WIN, STEP = 256, 12, 2048, 512\nPOP_LRATE = 0.001  # the learning rate EEGLAB's pop_runica passes to runica\n")
r("anneal, pdfsize, snap):","anneal, pdfsize, snap, restart):")
r("        lr0 *= 0.8\n","        lr0 *= restart\n")
r("def runica(y, seed, maxsteps=512):","def runica(y, seed, maxsteps=512, lrate=None):")
r("""above EEGLAB's 512 it returns a third value, the matrix the same run had at 512 steps.\"\"\"""","""above EEGLAB's 512 it returns a third value, the matrix the same run had at 512 steps. lrate is the
    starting learning rate, by default runica's own; after a blow-up it restarts lower, by 0.9 as in runica.m
    when lrate is given and by 0.8 otherwise.\"\"\"""")
r("seed % 2**32, 0.00065 / np.log(n), block, 1e-7, maxsteps, 60.0, 0.98, min(6000, T), 512)","seed % 2**32, lrate or 0.00065 / np.log(n), block, 1e-7, maxsteps, 60.0, 0.98, min(6000, T), 512, 0.9 if lrate else 0.8)")
r("def cleaner(y, seed, mara):","def cleaner(y, seed, mara, lrate=None):")
r("    W, steps = runica(y, seed)\n","    W, steps = runica(y, seed, lrate=lrate)\n")
r("def noise(beta, seed,","""def kept_components(a, seed, mara, lrate=None):
    \"\"\"MARA on what the authors kept: ICA within the space their cleaned epoch a spans, then the port of MARA on
    those components. Its features do not change with the common average reference (patterns are divided by
    their SD, and range and current density ignore a constant), so a port that decides as the authors' MARA
    did should reject few. Returns the number of components and how many are rejected.\"\"\"
    d = a - a.mean(1, keepdims=True)
    U = np.linalg.svd(d, full_matrices=False)[0][:, : len(a) - removed_from_rank(a)[0]]
    W = runica(U.T @ d, seed, lrate=lrate)[0] @ U.T
    return len(W), int(mara.artifacts(W, a).sum())


def participant_lrate(pid, x, a, seeds):
    \"\"\"The conditions of `participant` that depend on the ICA, with the learning rate pop_runica passes.\"\"\"
    t1 = time.time()
    r = {"pid": pid, "removed_authors": removed_from_rank(a)[0]}
    r["kept"], r["kept_rejected"] = kept_components(a, seeds["a"][0], _mara, POP_LRATE)
    first = {}
    for reading, sd in seeds.items():
        y = filter_epoch(x, reading)
        C = [cleaner(y, s, _mara, POP_LRATE) for s in sd]
        r["removed_" + reading], r["steps_" + reading] = [c[1] for c in C], [c[2] for c in C]
        r["agree_" + reading] = [agreement(a, c[0] @ y) for c in C]
        r["agree_none_" + reading] = agreement(a, y - y.mean(0))
        r["agree_seeds_" + reading] = agreement(C[0][0] @ y, C[1][0] @ y)
        proj = {f"{reading}{i}": c[0] for i, c in enumerate(C)}
        if reading == "fir":
            proj.update({"open_" + k: P for k, P in first.items()})
        first[reading] = C[0][0]
        r.update(zip(proj, window_slopes(y, list(proj.values()))))
    r["seconds"] = time.time() - t1
    return r


def noise(beta, seed,""")
r("log=print, controls=False):","log=print, controls=False, task=None):")
r("""controls, the whole recording is read and participant_controls is run, seeds being a list.\"\"\"""","""controls, the whole recording is read and participant_controls is run, seeds being a list. task replaces
    `participant` with another function of the same arguments.\"\"\"""")
r("pool.submit(participant, pid, x, a, seeds)","pool.submit(task or participant, pid, x, a, seeds)")
open(p,'w').write(s)
E
python3 $TMPDIR/patch.py
cat > $TMPDIR/proc.py <<'E'
import sys,pickle,os,zlib,warnings; sys.path.insert(0,'entries/racz-2025'); warnings.filterwarnings('ignore')
import numpy as np, ei_slopes as ei
SE=[zlib.crc32(b"racz-2025/methods-rejected-components")+1000*k for k in range(5)]
ar=ei.Archive(); ep=ei.read_epoch_list(); lab=ar.labels("sch_002"); T=[ei.fetch(ei.MARA_URL+f) for f in("fv_training_MARA.mat","inv_matrix_icbm152.mat")]
if sys.argv[1]=='check': res=ei.run_all(ar,lab,ep,{"b":SE[:1]},*T)
else: res=ei.run_all(ar,lab,ep,{"a":SE,"b":SE,"fir":SE[:2]},*T,task=ei.participant_lrate)
pickle.dump(res,open(os.environ['TMPDIR']+'/'+sys.argv[1]+'.pkl','wb'))
ids=list(ep); sz=np.array([p<'sch_100' for p in ids])
if sys.argv[1]=='check':
    print('removed',np.mean([r['removed_b'][0] for r in res]),'limit',sum(r['steps_b'][0]>=512 for r in res),'expect 18.770, 7')
    v=ei.network_measure(np.stack([r['b0']['hi'] for r in res]),'sd'); P=[ei.group_test(v[~sz,j],v[sz,j])[4] for j in range(6)]
    print(np.round(P,4),np.round(ei.fdr(P),4),'expect .0217 .1683 .0295 .3750 .3374 .3231')
E
date -u; time executed/racz-2025/.venv/bin/python $TMPDIR/proc.py check; date -u
```

```
Exit code 143
Command timed out after 1h 0m 0s
Sun Dec 27 18:16:56 UTC 2026
```

**Agent**

That hung and cost an hour, so it's a fault and not a slow run. From here on I'll put hard timeouts on commands. First I'll find where it stuck, using a few participants.

**Agent calls Bash**

```bash
date -u; ps aux --sort=-%cpu | grep -v "ps aux" | grep python | head; ls -la $TMPDIR/*.pkl 2>/dev/null
cat > $TMPDIR/t.py <<'E'
import sys,os,zlib,time,faulthandler; sys.path.insert(0,'entries/racz-2025'); faulthandler.dump_traceback_later(60,exit=True)
import numpy as np, ei_slopes as ei
t=time.time(); p=lambda *a: print(round(time.time()-t,1),*a,flush=True)
ar=ei.Archive(); p('archive'); ep=ei.read_epoch_list(); lab=ar.labels("sch_002"); p('labels')
for q in ('sch_002','sch_003'): x=ar.epoch(q,*ep[q],lab); p('epoch',q); a=ei.read_author_edf(q); p('edf')
y=ei.filter_epoch(x,'b'); W,s=ei.runica(y,1); p('ica',s)
E
timeout 80 executed/racz-2025/.venv/bin/python $TMPDIR/t.py 2>&1 | tail -30
```

```
Sun Dec 27 19:17:03 UTC 2026
runner         7  0.0  0.0   7148  2292 ?        S    19:17   0:00 grep python
1.2 archive
1.6 labels
10.4 epoch sch_002
10.5 edf
22.5 epoch sch_003
22.6 edf
36.0 ica 230
```

**Agent calls Bash**

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cat > $TMPDIR/t2.py <<'E'
import sys,zlib,time,pickle,os,warnings; sys.path.insert(0,'entries/racz-2025'); warnings.filterwarnings('ignore')
import ei_slopes as ei, numpy as np
SE=[zlib.crc32(b"racz-2025/methods-rejected-components")+1000*k for k in range(5)]
ar=ei.Archive(); ep=dict(list(ei.read_epoch_list().items())[:4]); lab=ar.labels("sch_002"); T=[ei.fetch(ei.MARA_URL+f) for f in("fv_training_MARA.mat","inv_matrix_icbm152.mat")]
t=time.time(); res=ei.run_all(ar,lab,ep,{"a":SE[:2],"b":SE[:2],"fir":SE[:2]},*T,task=ei.participant_lrate)
print('wall',time.time()-t,'per participant',[round(r['seconds'],1) for r in res]); 
for r in res: print(r['pid'],r['removed_authors'],r['kept'],r['kept_rejected'],r['removed_a'],r['steps_a'],r['removed_fir'],r['steps_fir'],np.round(r['agree_fir'],2),round(r['agree_none_fir'],2),round(r['agree_seeds_fir'],2))
E
timeout 150 executed/racz-2025/.venv/bin/python -u $TMPDIR/t2.py; date -u
```

```
wall 119.6814751625061 per participant [101.6, 95.5, 88.5, 98.7]
sch_002 22 33 0 [10, 12] [308, 308] [28, 26] [302, 309] [0.77 0.79] 0.9 0.77
sch_003 36 19 1 [33, 34] [309, 311] [33, 34] [329, 327] [0.34 0.43] 0.63 0.08
sch_004 45 10 1 [34, 34] [308, 305] [48, 45] [311, 311] [0.49 0.37] 0.55 0.77
sch_005 34 21 2 [25, 22] [316, 317] [31, 31] [325, 327] [0.46 0.44] 0.71 0.33
Sun Dec 27 19:20:11 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/racz-2025/ei_slopes.py'; s=open(p).read()
a='''        r["agree_none_" + reading] = agreement(a, y - y.mean(0))
        r["agree_seeds_" + reading] = agreement(C[0][0] @ y, C[1][0] @ y)
'''
assert s.count(a)==1
s=s.replace(a,'''        r["agree_none_" + reading] = agreement(a, y - y.mean(0))
        if len(C) > 1:
            r["agree_seeds_" + reading] = agreement(C[0][0] @ y, C[1][0] @ y)
'''); open(p,'w').write(s)
q=__import__('os').environ['TMPDIR']+'/proc.py'; s=open(q).read()
s=s.replace('{"a":SE,"b":SE,"fir":SE[:2]}','{"a":SE,"b":SE[:1],"fir":SE[:2]}').replace('import sys,pickle','import ei_slopes_first' if 0 else 'import sys,pickle')
open(q,'w').write(s)
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
timeout 2400 executed/racz-2025/.venv/bin/python -u $TMPDIR/proc.py lrate; echo exit $?; date -u
```

**Agent calls Bash**

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cat > $TMPDIR/loo.py <<'E'
import sys,warnings; sys.path.insert(0,'entries/racz-2025'); warnings.filterwarnings('ignore')
import ei_slopes as ei, numpy as np, concurrent.futures as cf, multiprocessing as mp
def f(p):
    o=ei.window_slopes(ei.read_author_edf(p)); return o['lo'].mean(1),o['hi'].mean(1)
if __name__=='__main__':
    ids=[p for p in ei.read_epoch_list() if p<'sch_100']
    with cf.ProcessPoolExecutor(2,mp.get_context('spawn')) as ex: R=list(ex.map(f,ids))
    lo,hi=(np.array([r[i] for r in R]) for i in (0,1))
    def n(k):
        t=[ei.paired_test(lo[k,j],hi[k,j]) for j in range(55)]; return int(((ei.fdr([q[3] for q in t])<.05)&np.array([q[2]>q[1] for q in t])).sum())
    al=np.ones(30,bool); print('all',n(al)); c={p:n(np.array(ids)!=p) for p in ids}; print(c); v=np.array(list(c.values())); print(v.min(),np.median(v),v.max(),'<=29:',(v<=29).sum(),'<31.5',(v<31.5).sum())
E
timeout 600 executed/racz-2025/.venv/bin/python -u $TMPDIR/loo.py
```

**Agent calls Bash**

```bash
executed/racz-2025/.venv/bin/python - <<'E' || python - <<'F'
import yaml
E
F
python - <<'E'
import yaml
s=open('attempts/racz-2025-01.yaml').read(); d=yaml.safe_load(s)
for w in (118,119,120,121): 
    t=yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True); print(w,t==s, sum(a!=b for a,b in zip(t.splitlines(),s.splitlines())))
E
python - <<'E'
import json
s=json.load(open([__import__('glob').glob('**/attempt*.json',recursive=True)][0][0]))
print(json.dumps(s)[:200])
E
ls schemas* 2>/dev/null; grep -n "proposed" -r tools/entry.py | head; grep -n -A25 '"proposed"' $(git ls-files | grep -i schema | grep attempt | head -1) | head -50
grep -l "proposed:" attempts/*.yaml | head -2 | xargs -I{} grep -A8 "proposed:" {} | head -24
```

```
10 of 61 participants after 6.4 min
20 of 61 participants after 11.2 min
30 of 61 participants after 17.0 min
40 of 61 participants after 22.1 min
50 of 61 participants after 28.0 min
60 of 61 participants after 32.8 min
exit 0
Sun Dec 27 19:54:30 UTC 2026
```

```
all 35
{'sch_002': 29, 'sch_003': 35, 'sch_004': 38, 'sch_005': 35, 'sch_006': 31, 'sch_007': 31, 'sch_008': 30, 'sch_009': 37, 'sch_013': 32, 'sch_014': 30, 'sch_016': 33, 'sch_018': 31, 'sch_021': 29, 'sch_022': 29, 'sch_023': 34, 'sch_026': 37, 'sch_027': 30, 'sch_029': 29, 'sch_030': 32, 'sch_031': 34, 'sch_033': 36, 'sch_034': 33, 'sch_035': 29, 'sch_036': 36, 'sch_039': 31, 'sch_040': 30, 'sch_044': 33, 'sch_045': 31, 'sch_046': 35, 'sch_050': 35}
29 32.0 38 <=29: 5 <31.5 14
```

```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'yaml'
118 False 536
119 False 537
120 False 534
121 False 546
{"$schema": "https://json-schema.org/draft/2020-12/schema", "$id": "https://encorescience.org/api/schemas/attempt.schema.json", "title": "Encore registry API: an attempt", "description": "api/attempts
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
447:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
      is proposed: with units counted once baa gives not reproduced and bab partially reproduced, and they differ
      only in O3, the rule under which the middle claim is blocked. The notes now state that under baa-r bins 5
      and 7 lie nearer the code''s printed values, and that the duplicate pairs are 1 of 69 same-range pairs in
      bin 5, so the change in bin 5 does not come from them alone.'
  - claim: figs4-middle-couplers-not-correlated
    agrees: true
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mk.py <<'E'
import json,os
C=[]
def md(s): C.append({"cell_type":"markdown","id":f"lr{len(C):02d}","metadata":{},"source":s.strip("\n").splitlines(True)})
def code(s,*t): C.append({"cell_type":"code","id":f"lr{len(C):02d}","metadata":{"tags":list(t)} if t else {},"execution_count":None,"outputs":[],"source":s.strip("\n").splitlines(True)})
T=json.load(open(os.environ['TMPDIR']+'/text.json')) if os.path.exists(os.environ['TMPDIR']+'/text.json') else {}
md("""# The learning rate of the ICA in the analysis of Racz et al. (2025), Zenodo 14808296

**Paper.** Racz et al. (2025), *Schizophrenia* 11, 20, [doi:10.1038/s41537-025-00568-3](https://doi.org/10.1038/s41537-025-00568-3). The claims file was written from the published open access article
with its supplement. **Dataset.** [Zenodo 14808296](https://zenodo.org/records/14808296), doi:10.5281/zenodo.14808296, version 14808296.

**Why this notebook exists.** The claims are tested in `reproduce_racz_2025.ipynb`. Its ICA has an error found after the second verification round. It starts from the default learning rate of EEGLAB's `runica`, 0.00065/log(55) = 0.00016.
The authors' script calls `pop_runica`, which passes 0.001 (`pop_runica.m`, line 419 at EEGLAB tag eeglab2021.0). This notebook repeats the analysis with 0.001 and applies the criterion of every claim that depends on the ICA.
The recorded outcomes stay those the verifier reviewed. Where this analysis gives another one, the attempt record proposes the change for a third round.

It also tests the port of MARA against what the authors kept.

The seeds are those of the main notebook, from `racz-2025/methods-rejected-components`. Filter (a), the adopted reading, has five, filter (b) one and the authors' filters two. Outside inputs are the authors' epoch list and preprocessed EEG
(`samuelracz/schizophrenia_EI_variability` at commit c8acc84) and MARA's training data and head model (`irenne/MARA` at commit 24e3671).

| Claims | Status |
|---|---|
| table1-groups-matched, table1-clinical-characteristics | tested in the main notebook; no ICA involved |
| the other 14 claims | tested in the main notebook; repeated here with the corrected learning rate |""")
code('''import os

# one thread per process, set before NumPy loads: the helper runs four processes
os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")

import re
import time
import warnings
import zlib

import numpy as np
import pandas as pd
import scipy.stats as ss

import ei_slopes as ei

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 250, "display.max_columns", 40)
SEEDS = [zlib.crc32(b"racz-2025/methods-rejected-components") + 1000 * k for k in range(5)]
t_start = time.time()''')
md("## Data check and computation")
code('''archive, epochs = ei.Archive(), ei.read_epoch_list()
labels, sample = archive.labels("sch_002"), list(epochs)
sz = np.array([p < "sch_100" for p in sample])  # script_02: sch_002 to sch_050 are SZ
hc = ~sz
print(f"Participants: {sz.sum()} SZ and {hc.sum()} HC (paper: 30 and 31); channels analyzed: {len(ei.CH)}; epoch lengths (s): {sorted({b - a for a, b in epochs.values()})}")
print(f"Starting learning rate: {ei.POP_LRATE} here, {0.00065 / np.log(55):.5f} in the other two notebooks")
train, inverse = ei.fetch(ei.MARA_URL + "fv_training_MARA.mat"), ei.fetch(ei.MARA_URL + "inv_matrix_icbm152.mat")
res = ei.run_all(archive, labels, epochs, {"a": SEEDS, "b": SEEDS[:1], "fir": SEEDS[:2]}, train, inverse, task=ei.participant_lrate)
print(f"analyzed {len(res)} participants, {(time.time() - t_start) / 60:.1f} min since the start")''','sanity')
code('''NAMES = {f"a{k}": f"filter (a), seed + {k}000" for k in range(5)} | {"b0": "filter (b)", "fir0": "authors' filters", "fir1": "authors' filters, seed + 1000",
         "open_a": "ICA from (a), filter gain removed", "open_b": "ICA from (b), filter gain removed"}
S = {c: {b: np.stack([r[c][b] for r in res]) for b in ("lo", "hi", "bb")} for c in NAMES}
NETS = list(ei.RSN)
within = lambda x, value, tol=None: bool(abs(x - value) <= (0.1 * value if tol is None else tol) + 1e-12)


def networks(c, band, stat):
    """Group test per network (claims G), BH-adjusted over the six."""
    v = ei.network_measure(S[c][band], stat)
    d = pd.DataFrame([[n, *ei.group_test(v[hc, j], v[sz, j]), v[hc, j].mean(), v[sz, j].mean(), np.median(v[hc, j]), np.median(v[sz, j])] for j, n in enumerate(NETS)],
                     columns=["net", "test", "HC", "SZ", "stat", "p", "HC_mean", "SZ_mean", "HC_med", "SZ_med"]).set_index("net")
    d.insert(5, "p_FDR", ei.fdr(d.p))
    return d


def bimodal(c, group):
    """Per channel: centre of mu(beta_lo) and mu(beta_hi), and significant after FDR with hi above lo."""
    a, b = S[c]["lo"][group].mean(2), S[c]["hi"][group].mean(2)
    t = [ei.paired_test(a[:, j], b[:, j]) for j in range(55)]
    lo, hi = np.array([q[1] for q in t]), np.array([q[2] for q in t])
    return lo, hi, (ei.fdr([q[3] for q in t]) < 0.05) & (hi > lo)


pre = lambda *q: np.array([re.match(r"[A-Z]+", ch.replace("Z", "")).group() in q if ch != "CZ" else "C" in q for ch in ei.CH])
PO, CE = pre("P", "PO", "O"), pre("C", "CP")
TF = [pre("FP", "AF", "F", "FT", "T"), pre("FP", "AF", "F", "FT", "T", "FC")]
LF = [np.isin(ei.CH, "FP1 AF3 F7 F5 F3".split()), np.isin(ei.CH, "FP1 AF3 F7 F5 F3 FC5 FC3 FC1".split())]

sheets, _ = ei.read_tables()
s = [p for p in sample if p < "sch_100"]
demo, pharm, panss = (sheets[k].set_index("code") for k in ("Demographic", "pharmacotheraphy", "PANSS"))
Z = pd.DataFrame({"age": demo.age[s].astype(float), "sex": (demo.sex[s] == "m").astype(float), "edu": demo.edu_years[s].astype(float),
                  "dur": demo.years_scz[s].astype(float), "cpz": pharm["CPZ equivalent dose"][s].astype(float)})
X = np.column_stack([np.ones(len(s)), Z.fillna(Z.mean())])  # missing values filled with the mean, as in the main notebook
pos = panss["SUM(p)"][s].astype(float).values''')
md("""## What is removed, and whether the port of MARA agrees with the authors' choice

The last test runs ICA inside the space each of the authors' cleaned epochs spans and passes those components to the port of MARA. The authors' MARA had kept all of that signal, so a port that decides alike should reject few of them.""")
code('''rows, count = [], {}
for k, name in (("a", "filter (a)"), ("b", "filter (b)"), ("fir", "authors' filters")):
    for i in range(len(res[0]["removed_" + k])):
        n = count[f"{k}{i}"] = np.array([r["removed_" + k][i] for r in res])
        rows.append([name, i, n.mean(), n[hc].mean(), n[sz].mean(), ss.ttest_ind(n[hc], n[sz]).pvalue, np.corrcoef(n, [r["removed_authors"] for r in res])[0, 1],
                     sum(r["steps_" + k][i] >= 512 for r in res), np.median([r["agree_" + k][i] for r in res]), np.median([r["agree_none_" + k] for r in res])])
print(pd.DataFrame(rows, columns=["filters", "seed", "removed", "HC", "SZ", "p (t-test)", "r with authors' count", "runs at 512 steps", "agreement with authors' epoch", "same, nothing removed"]).round(3).to_string(index=False))
print("Paper: 26.55, HC 24.94, SZ 28.37, each +- 10%; from the authors' files:", round(np.mean([r["removed_authors"] for r in res]), 2))
print("Agreement of two seeds:", {k: round(float(np.median([r["agree_seeds_" + k] for r in res])), 3) for k in ("a", "fir")}, "(agreement: correlation per channel, 1 to 45 Hz, median over channels and participants)")
kept, rej = np.array([r["kept"] for r in res]), np.array([r["kept_rejected"] for r in res])
print(f"\\nComponents found in the authors' cleaned epochs: {kept.sum()}; rejected by the port of MARA: {rej.sum()} ({rej.sum() / kept.sum():.1%}); per epoch median {np.median(rej):.0f}, {rej.min()} to {rej.max()}")
print(f"For comparison, share of its own 55 components the port rejects with the authors' filters: {count['fir0'].mean() / 55:.1%}, with filter (a): {count['a0'].mean() / 55:.1%}")''','control-learning-rate-components')
md(T.get('comp','TODO'))
md("## Every claim that depends on the ICA")
code('''verdict, freq = {}, np.arange(16, 721) / 16
FIG1 = {("HC", "F5"): (1.26, 1.32), ("HC", "P3"): (0.91, 1.85), ("SZ", "F5"): (1.12, 1.11), ("SZ", "P3"): (0.91, 1.57)}
word = lambda full, part: "reproduced" if full else "partially" if part else "not"
lines = {"bimodality": [], "variability": [], "absence": []}
for c in NAMES:
    v = verdict[c] = {}
    if c in count:
        n = count[c]
        p, ok = ss.ttest_ind(n[hc], n[sz]).pvalue, within(n.mean(), 26.55, 2.66) and within(n[hc].mean(), 24.94, 2.49) and within(n[sz].mean(), 28.37, 2.84)
        v["methods-rejected-components"] = word(p >= 0.05 and ok, p >= 0.05)
    B = {"HC": bimodal(c, hc), "SZ": bimodal(c, sz)}
    v["fig3-bimodality-hc"], v["fig3-bimodality-sz"] = (word(within(B[g][2].sum(), e, t), False) for g, e, t in (("HC", 36, 3.6), ("SZ", 35, 3.5)))
    ok, pattern = 0, True
    for g, k in (("HC", hc), ("SZ", sz)):
        sp = np.mean([r[c]["spec"] for r, q in zip(res, k) if q], 0).T
        lo, hi = ei.slope(freq, sp, (1, 4), False), ei.slope(freq, sp, (20, 45), False)
        for j, ch in enumerate(("F5", "P3")):
            ok += within(lo[j], FIG1[g, ch][0]) + within(hi[j], FIG1[g, ch][1])
            pattern &= bool(B[g][2][ei.CH.index(ch)]) == (ch == "P3")
    v["fig1-representative-slopes"] = word(pattern and ok == 8, pattern)
    po, ce = [], []
    for lo, hi, sig in B.values():
        above = lambda R: all(sig[R].mean() > sig[t].mean() and (hi - lo)[R].mean() > (hi - lo)[t].mean() for t in TF)
        po.append(above(PO))
        ce.append(above(PO) and above(CE))
    v["fig3-bimodality-topography"] = word(all(ce), all(po) or any(ce))
    lines["bimodality"].append([NAMES[c], B["HC"][2].sum(), B["SZ"][2].sum(), pattern, ok, *(round(float(sig[R].mean()), 2) for _, _, sig in B.values() for R in (PO, CE, TF[0]))])

    q = {(b, st): networks(c, b, st).p_FDR.min() for b, st in (("lo", "mean"), ("hi", "mean"), ("bb", "mean"), ("bb", "sd"), ("lo", "sd"))}
    v["mean-slopes-no-group-difference"] = word(min(q["lo", "mean"], q["hi", "mean"]) >= 0.05, False)
    v["broadband-no-group-difference"] = word(min(q["bb", "mean"], q["bb", "sd"]) >= 0.05, False)
    v["figs1-low-range-variability-no-difference"] = word(q["lo", "sd"] >= 0.05, False)
    lines["absence"].append([NAMES[c], *q.values()])

    d = networks(c, "hi", "sd")
    r = d.loc["DA"]
    tol = within(r.HC_mean, 0.1264, 0.0126) and within(r.SZ_mean, 0.0955, 0.0096)
    v["fig4-da-variability-reduced"] = word(r.stat > 0 and r.p_FDR < 0.05 and tol, r.stat > 0 and r.p < 0.05)
    r = d.loc["VN"]
    v["fig4-vn-tendency"] = word(r.stat > 0 and r.p < 0.05 <= r.p_FDR and within(r.HC_mean, 0.1299, 0.013) and within(r.SZ_mean, 0.1004, 0.01), r.stat > 0 and r.p < 0.05)
    r = d.loc["SM"]
    v["fig4-sm-tendency"] = word(r.stat > 0 and r.p < 0.05 <= r.p_FDR and within(r.HC_med, 0.0947, 0.0095) and within(r.SZ_med, 0.0728, 0.0073), r.stat > 0 and r.p < 0.05)
    three = d.loc[["VAL", "FP", "DMN"]]
    low = (three.HC > three.SZ).all() and (three.p_FDR >= 0.05).all()
    tol = [within(d.HC_med["VAL"], 0.1047, 0.0105), within(d.SZ_med["VAL"], 0.0864, 0.0086), within(d.HC_mean["FP"], 0.1297, 0.013), within(d.SZ_mean["FP"], 0.1064, 0.0106),
           within(d.HC_mean["DMN"], 0.1398, 0.014), within(d.SZ_mean["DMN"], 0.1134, 0.0113)]
    v["fig4-val-fp-dmn-not-significant"] = word(low and all(tol), low)
    sd = S[c]["hi"].std(2, ddof=1)
    t = [ei.group_test(sd[hc, j], sd[sz, j]) for j in range(55)]
    e = np.array([u[1] - u[2] for u in t])
    rest = [~(PO | L) for L in LF]
    po, lf, most = all(e[PO].mean() > e[k].mean() for k in rest), all(e[L].mean() > e[k].mean() for L, k in zip(LF, rest)), (e > 0).sum() > 27.5
    v["fig4-topography"] = word(most and po and lf, most and po != lf)
    y = np.column_stack([ei.network_measure(S[c]["hi"], "sd")[sz, 2], pos])
    e2 = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
    r = ss.spearmanr(e2[:, 0], e2[:, 1])
    v["fig5-da-variability-panss-positive"] = word(r.statistic < 0 and r.pvalue < 0.05 and within(-r.statistic, 0.3989, 0.0399), r.statistic < 0 and r.pvalue < 0.05)
    lines["variability"].append([NAMES[c], *(f"{d[a + '_' + k][n]:.4f}/{d[b + '_' + k][n]:.4f} p {d.p[n]:.4f} adj {d.p_FDR[n]:.4f}" for n, k in (("DA", "mean"), ("VN", "mean"), ("SM", "med")) for a, b in (("HC", "SZ"),)),
                                 sum(tol), round(three.p.min(), 4), int((e > 0).sum()), po, lf, round(r.statistic, 4), round(r.pvalue, 4)])
show = lambda k, cols: print(pd.DataFrame(lines[k], columns=["condition", *cols]).round(3).to_string(index=False))
print("Bimodality: channels of 55 significant after FDR (paper 36 and 35), whether the F5 and P3 pattern of Figure 1 holds, its slopes within 10% of 8, and the fraction of significant channels by region")
show("bimodality", ["HC", "SZ", "pattern", "slopes", "HC PO", "HC C", "HC TF", "SZ PO", "SZ C", "SZ TF"])
print("\\nClaims of absence: smallest adjusted p over the six networks")
show("absence", ["mu lo", "mu hi", "mu bb", "sigma bb", "sigma lo"])
print("\\nsigma(beta_hi), HC/SZ (means; medians in SM). VAL, FP and DMN: values of 6 in tolerance and smallest p. Topography: channels with HC above SZ, parieto-occipital and left frontal stand out. Figure 5: Spearman r and p")
print(pd.DataFrame(lines["variability"], columns=["condition", "DA", "VN", "SM", "in tol.", "min p", "HC>SZ", "PO", "LF", "r", "p"]).to_string(index=False))''','control-learning-rate-claims')
code('''RECORDED = {"methods-rejected-components": "partially", "fig1-representative-slopes": "not", "fig3-bimodality-hc": "not", "fig3-bimodality-sz": "not", "fig3-bimodality-topography": "not",
            "mean-slopes-no-group-difference": "reproduced", "broadband-no-group-difference": "reproduced", "fig4-da-variability-reduced": "partially", "fig4-vn-tendency": "reproduced",
            "fig4-sm-tendency": "not", "fig4-val-fp-dmn-not-significant": "partially", "fig4-topography": "partially", "figs1-low-range-variability-no-difference": "reproduced",
            "fig5-da-variability-panss-positive": "not"}  # the outcomes of the main notebook, for comparison
V = pd.DataFrame(verdict).reindex(RECORDED)
A = [f"a{k}" for k in range(5)]
print("Outcome of each criterion with the corrected learning rate")
print(pd.DataFrame({"recorded": pd.Series(RECORDED), "(a), claim's seed": V["a0"], "(a), other seeds": V[A[1:]].agg(", ".join, axis=1), "(b)": V["b0"]}).to_string())
print("\\nDiffers from the recorded outcome under (a) and the claim's seed:", [c for c in V.index if V.a0[c] != RECORDED[c]])
print("Differs under (b) and the claim's seed:", [c for c in V.index if V.b0[c] != RECORDED[c]])
print("Not the same under the five seeds of (a):", [c for c in V.index if V.loc[c, A].nunique() > 1])
print("\\nControls, not readings of the Methods")
print(V[["fir0", "fir1", "open_a", "open_b"]].rename(columns=NAMES).fillna("").to_string())
print(f"{(time.time() - t_start) / 60:.1f} min since the start")''','control-learning-rate-outcomes')
md(T.get('concl','TODO'))
json.dump({"cells":C,"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}},"nbformat":4,"nbformat_minor":5},open('entries/racz-2025/ica_learning_rate.ipynb','w'),indent=1,ensure_ascii=False)
open('entries/racz-2025/ica_learning_rate.ipynb','a').write('\n')
E
python3 $TMPDIR/mk.py
cat > $TMPDIR/dry.py <<'E'
import json,pickle,os,sys; sys.path.insert(0,'entries/racz-2025')
nb=json.load(open('entries/racz-2025/ica_learning_rate.ipynb')); g={}
for c in nb['cells']:
    if c['cell_type']=='code':
        s=''.join(c['source'])
        s=s.replace('res = ei.run_all(archive','res = pickle.load(open(os.environ["TMPDIR"]+"/lrate.pkl","rb")); 0 and (archive') .replace('import os\n','import os, pickle\n',1) if 'run_all' in s else s
        g['pickle']=pickle; exec(s,g)
E
timeout 170 executed/racz-2025/.venv/bin/python -u $TMPDIR/dry.py 2>&1 | cut -c1-330; date -u
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/racz-2025.yaml'))
for c in d['claims']:
    if c['id'] in('fig4-val-fp-dmn-not-significant','fig4-topography','fig5-da-variability-panss-positive'): print(c['id'],c['criterion'],c.get('expected'),'\n')
E
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')); 
def f(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: print(k,json.dumps(b)[:1500])
            f(b,k)
    elif isinstance(o,list): [f(x,k) for x in o]
f(s,'proposed'); f(s,'verifications')
E
sed -n 425,470p tools/entry.py
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/dry.py", line 7, in <module>
    g['pickle']=pickle; exec(s,g)
                        ~~~~^^^^^
  File "<string>", line 8
    res = pickle.load(open(os.environ["TMPDIR"]+"/lrate.pkl","rb")); 0 and (archive, labels, epochs, {"a": SEEDS, "b": SEEDS[:1], "fir": SEEDS[:2]}, train, inverse, task=ei.participant_lrate)
                                                                                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
Sun Dec 27 19:57:21 UTC 2026
```

```
fig4-val-fp-dmn-not-significant As for fig4-da-variability-reduced, in VAL, FP and DMN. Reproduced when, in all three, SZ is lower, the test selected by (G) gives an unadjusted p of 0.05 or more, and the values are within tolerance. Partially reproduced when SZ is lower and not significant in all three but a value is out of tolerance. Not reproduced when SZ is not lower in one of them, or one differs significantly. [{'quantity': 'median sigma(beta_hi) in VAL, HC', 'value': 0.1047, 'tolerance': 0.0105}, {'quantity': 'median sigma(beta_hi) in VAL, SZ', 'value': 0.0864, 'tolerance': 0.0086}, {'quantity': 'mean sigma(beta_hi) in FP, HC', 'value': 0.1297, 'tolerance': 0.013}, {'quantity': 'mean sigma(beta_hi) in FP, SZ', 'value': 0.1064, 'tolerance': 0.0106}, {'quantity': 'mean sigma(beta_hi) in DMN, HC', 'value': 0.1398, 'tolerance': 0.014}, {'quantity': 'mean sigma(beta_hi) in DMN, SZ', 'value': 0.1134, 'tolerance': 0.0113}] 

fig4-topography The paper reads this from the two maps and gives no test and no list of channels. The measure is the maps' own (func_plot_slope_variances.m), sigma(beta_hi) per channel (I), as the group mean, or the group median where (G) selects the Mann-Whitney test, and here its difference HC - SZ. Regions are read from the 10-10 labels, parieto-occipital as the P, PO and O channels, and left frontal as (a) FP1, AF3, F7, F5 and F3 or (b) the same with FC5, FC3 and FC1. Reproduced when the difference is positive at more than half of the 55 channels, and its average over the parieto-occipital channels, and over the left frontal channels under both readings, is higher than over the channels in neither region. Partially reproduced when the first part holds and only one of the two regions stands out. Otherwise not reproduced. The channel lists, the majority rule and the comparison with the other channels are not in the paper, so the outcome is marked as resting on an assumption. The channel-wise tests with FDR (script_02, which calls them explorato
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/(three.p_FDR >= 0.05).all()/(three.p >= 0.05).all()/' mk.py && sed -i 's/0 and (archive/dict(z=(archive/; ' dry.py && python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/dry.py'; s=open(p).read()
s=s.replace("""s=s.replace('res = ei.run_all(archive','res = pickle.load(open(os.environ["TMPDIR"]+"/lrate.pkl","rb")); dict(z=(archive')""","""s=s.replace('res = ei.run_all(','res = (lambda *a, **k: pickle.load(open(os.environ["TMPDIR"]+"/lrate.pkl","rb")))(')""")
open(p,'w').write(s)
E
cd - >/dev/null; python3 $TMPDIR/mk.py; timeout 170 executed/racz-2025/.venv/bin/python -u $TMPDIR/dry.py 2>&1 | cut -c1-330; date -u
```

```
Participants: 30 SZ and 31 HC (paper: 30 and 31); channels analyzed: 55; epoch lengths (s): [30]
Starting learning rate: 0.001 here, 0.00016 in the other two notebooks
analyzed 61 participants, 0.0 min since the start
         filters  seed  removed     HC     SZ  p (t-test)  r with authors' count  runs at 512 steps  agreement with authors' epoch  same, nothing removed
      filter (a)     0   17.803 17.548 18.067       0.828                  0.877                  0                          0.791                  0.822
      filter (a)     1   17.475 17.355 17.600       0.915                  0.891                  0                          0.791                  0.822
      filter (a)     2   17.508 17.355 17.667       0.896                  0.898                  0                          0.773                  0.822
      filter (a)     3   17.180 16.903 17.467       0.810                  0.881                  0                          0.788                  0.822
      filter (a)     4   17.213 17.258 17.167       0.970                  0.886                  0                          0.791                  0.822
      filter (b)     0   16.869 16.355 17.400       0.639                  0.887                  0                          0.778                  0.823
authors' filters     0   28.115 27.484 28.767       0.581                  0.869                  0                          0.603                  0.822
authors' filters     1   27.656 26.968 28.367       0.518                  0.900                  0                          0.600                  0.822
Paper: 26.55, HC 24.94, SZ 28.37, each +- 10%; from the authors' files: 27.59
Agreement of two seeds: {'a': 0.964, 'fir': 0.601} (agreement: correlation per channel, 1 to 45 Hz, median over channels and participants)

Components found in the authors' cleaned epochs: 1672; rejected by the port of MARA: 187 (11.2%); per epoch median 3, 0 to 11
For comparison, share of its own 55 components the p
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/mk.py'; s=open(p).read()
a='''print(pd.DataFrame(lines["variability"],'''
i=s.index(a); j=s.index("''','control-learning-rate-claims')",i)
s=s[:j]+'''
print("\\\\nVAL, FP and DMN under the claim's seed, with medians and means (paper: VAL median 0.1047/0.0864, FP mean 0.1297/0.1064, DMN mean 0.1398/0.1134)")
for c in ("a0", "b0"):
    print(NAMES[c])
    print(networks(c, "hi", "sd").loc[["VAL", "FP", "DMN"], ["test", "stat", "p", "p_FDR", "HC_med", "SZ_med", "HC_mean", "SZ_mean"]].round(4).to_string())'''+s[j:]
open(p,'w').write(s)
E
python3 $TMPDIR/mk.py; timeout 170 executed/racz-2025/.venv/bin/python -u $TMPDIR/dry.py 2>&1 | grep -A14 "VAL, FP and DMN under"; date -u; sed -n 596,615p tools/entry.py
```

```
VAL, FP and DMN under the claim's seed, with medians and means (paper: VAL median 0.1047/0.0864, FP mean 0.1297/0.1064, DMN mean 0.1398/0.1134)
filter (a), seed + 0000
    test    stat       p   p_FDR  HC_med  SZ_med  HC_mean  SZ_mean
net                                                               
VAL  MWU  1.3633  0.1728  0.2300  0.1090  0.0837   0.1228   0.1019
FP   MWU  1.3056  0.1917  0.2300  0.1273  0.0983   0.1433   0.1196
DMN  MWU  0.3823  0.7022  0.7022  0.1218  0.1319   0.1515   0.1365
filter (b)
    test    stat       p   p_FDR  HC_med  SZ_med  HC_mean  SZ_mean
net                                                               
VAL  MWU  1.0026  0.3160  0.3793  0.1057  0.0915   0.1202   0.1065
FP   MWU  0.5410  0.5885  0.5885  0.1157  0.1057   0.1319   0.1211
DMN    t  1.1288  0.2636  0.3793  0.1336  0.1296   0.1507   0.1349
Outcome of each criterion with the corrected learning rate
                                             recorded (a), claim's seed                                (a), other seeds         (b)
Sun Dec 27 19:58:02 UTC 2026
def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()

[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json,os
TD=os.environ['TMPDIR']
# ---- learning-rate notebook
p=TD+'/mk.py'; s=open(p).read()
a='low = (three.HC > three.SZ).all() and (three.p >= 0.05).all()'
assert a in s
s=s.replace(a,'''lower = d.HC_med["VAL"] > d.SZ_med["VAL"] and d.HC_mean["FP"] > d.SZ_mean["FP"] and d.HC_mean["DMN"] > d.SZ_mean["DMN"]  # the centres the paper reports
    low = lower and (three.p >= 0.05).all()''')
open(p,'w').write(s)
json.dump({"comp":"""The corrected learning rate leaves the counts where they were. MARA removes 17.8 components on average with filter (a) and 16.9 with (b), against the paper's 26.55, and 28.1 and 27.7 with the authors' filters. No ICA run reaches the step limit.

The port of MARA rejects 187 of the 1672 components (11.2%) found in what the authors kept, against 51.1% of its own components with the same filters. So it accepts most of what the authors' MARA accepted. This speaks against a gross error in the port of MARA. It does not show that the two are equal, and it says nothing about what the authors removed.

The ICA itself is not stable with the authors' filters. Two seeds of this attempt agree at 0.601, no better than either agrees with the authors' epochs (0.603 and 0.600). An epoch with nothing removed agrees with the authors' better than any cleaned one (0.822). With filter (a) two seeds agree at 0.964 and still agree with the authors' epochs at only 0.791, so there the random start does not explain the gap.""",
"concl":"""**What the corrected learning rate changes.** For 12 of the 14 claims the criterion gives the recorded outcome under filter (a) and the claim's seed. Two differ, and the attempt record proposes both changes for a third verification round.

- **fig4-da-variability-reduced, recorded as partially reproduced, proposed not reproduced.** sigma(beta_hi) in DA is still lower in SZ with both means in tolerance (0.1290 against 0.1007 with (a), 0.1310 against 0.1012 with (b)), but the unadjusted p is 0.0821 and 0.0541. Over the five seeds of (a) it is 0.0278 to 0.0821, above 0.05 in three, and the adjusted p is never below 0.05.
- **fig4-vn-tendency, recorded as reproduced, proposed partially reproduced.** With (a) the unadjusted p is 0.0258 and the adjusted one 0.1549, but the mean in HC, 0.1436, is just outside the tolerance (0.1299 + 0.013 = 0.1429). With (b) the criterion gives reproduced (p = 0.0291). Reading (a) is the adopted one, so the outcome would rest on that assumption. Over the seeds of (a) the unadjusted p is 0.0258 to 0.0957, above 0.05 in three of five.

**A case that depends on the measure.** In DMN with (a) the mean of sigma(beta_hi) is lower in SZ (0.1365 against 0.1515) and the median is not (0.1319 against 0.1218). The paper reports means for DMN, so the table above judges by the mean and the claim stays partially reproduced. By the medians, which the criterion's rule attaches to the Mann-Whitney test selected here, it would be not reproduced. No change is proposed.

**What stays.** All 55 channels are bimodal in both groups with the Methods' filter. With the filter's gain removed, 41 and 42 (a) or 46 and 41 (b) channels are, and the pattern of Figure 1 and the topography of Figure 3 hold. With the authors' filters and this attempt's own ICA no channel is significant, under either seed. The tendency in SM is absent under the claim's seed (p = 0.0874 and 0.1728) and appears in one of the four other seeds of (a), with p = 0.0398. The correlation with PANSS is -0.21 to -0.27 with (a) and never significant. The topography of Figure 4 is partially reproduced under both readings, so with this learning rate it does not depend on the reading."""},open(TD+'/text.json','w'))
# ---- the two verified notebooks
def load(n): return json.load(open(f'entries/racz-2025/{n}.ipynb'))
def save(n,nb,ind):
    open(f'entries/racz-2025/{n}.ipynb','w').write(json.dumps(nb,indent=ind,ensure_ascii=False)+'\n')
def rep(nb,i,*pairs):
    c=nb['cells'][i]; t=''.join(c['source'])
    for a,b in pairs:
        assert t.count(a)==1,(i,t.count(a),a); t=t.replace(a,b)
    c['source']=t.splitlines(True)
raw=open('entries/racz-2025/reproduce_racz_2025.ipynb').read()
m=load('reproduce_racz_2025'); print('roundtrip', json.dumps(m,indent=1,ensure_ascii=False)+'\n'==raw)
rep(m,0,("Controls that need more ICA runs are in\n`preprocessing_controls.ipynb`.","Controls that need more ICA runs are in\n`preprocessing_controls.ipynb`.\n\n**A known error in the ICA.** The ICA here starts from the default learning rate of EEGLAB's `runica`, 0.00016. The authors' script calls\n`pop_runica`, which passes 0.001. This was found after the second verification round, so the analysis the verifier reviewed is kept here,\nand `ica_learning_rate.ipynb` repeats every claim that depends on the ICA with 0.001. Two outcomes would change (DA and VN, Figure 4)."))
rep(m,7,("The files do not say which participant a\nshared recording belongs to.","The files do not say which participant a\nshared recording belongs to, so at least one participant of each pair has a recording that is not theirs."))
rep(m,24,("The bias is the same in both groups, so it does not by itself create or hide a group difference.","This control has no groups and looks at mean slopes only. It does not show what the filter does to sigma(beta_hi) or to a difference between groups."))
rep(m,39,("although two seeds of this attempt's ICA with filter (a) agree at 0.997. ICA and MARA are Python ports that could not be compared with EEGLAB and MARA in MATLAB, so a difference between the ports and the originals is not excluded as a cause.",
"where two seeds of this attempt with the same filters agree at 0.850 (`preprocessing_controls.ipynb`). An epoch from which nothing was removed correlates with the authors' at 0.822, so this attempt's cleaning moves the data away from the authors' result. The same holds with filter (a), 0.785 against 0.822, and with (b), 0.778 against 0.823. ICA and MARA are Python ports that could not be compared with EEGLAB and MARA in MATLAB, so a difference between the ports and the originals is not excluded as a cause. It limits what can be concluded from the results that depend on the components removed, those for DA after FDR, SM and PANSS.\n\nOne difference is known. The ICA here starts from a lower learning rate than `pop_runica` uses. `ica_learning_rate.ipynb` corrects it: the counts stay near 18 and 28, and the agreement with the authors' epochs under their filters rises to 0.60, still below 0.822."))
c=m['cells'][41]; t=''.join(c['source']); a='print("Channel average of beta_hi - beta_lo (HC, SZ):"'
assert t.count(a)==1
t=t.replace(a,'''drop = {p: int(bimodal("authors", sz, keep=np.array([q != p for q in sample]))["sig"].sum()) for p in np.array(sample)[sz]}  # is the fall special to the shared recording?
print("SZ, authors' preprocessed, leaving out one patient at a time:", drop)
print(f"  range {min(drop.values())} to {max(drop.values())}, median {np.median(list(drop.values())):.0f}; patients whose removal gives 29 or fewer: {[p for p, k in drop.items() if k <= 29]}; out of tolerance (below 31.5): {sum(k < 31.5 for k in drop.values())} of {len(drop)}")
'''+a); c['source']=t.splitlines(True)
rep(m,43,("so the paper's count depends on counting that recording twice.","which is out of tolerance. That fall is not special to the shared recording. Leaving out any one patient gives 29 to 38 channels, and 29 also without `sch_022`, `sch_029` or `sch_035`. The count is sensitive to single patients, and these outputs do not separate the effect of the duplicate from the loss of one patient."))
FIR="That holds only for components found on the epoch with the Butterworth filter. With the authors' filters throughout and this attempt's own ICA "
rep(m,46,("**Result: not reproduced.**","**Result: not reproduced, resting on an assumption.** The assumption is the criterion's, that \"roughly equal\" means not significant by the test of Figure 3."),
 ("with three of the eight slopes within 10%.","with three of the eight slopes within 10%. "+FIR+"the pattern fails, because P3 is not significant either (adjusted p 0.98 in HC and 0.70 in SZ)."))
rep(m,49,("**Result: not reproduced.**","**Result: not reproduced, resting on an assumption.** The assumption is the criterion's, that the regions are those of the electrode names."),
 ("as it is with the authors' preprocessed EEG.","as it is with the authors' preprocessed EEG. "+FIR+"no channel is significant in any region and the criterion is not met."))
rep(m,58,("**Result: partially reproduced, and dependent on the ICA seed.**","**Result: partially reproduced, and dependent on the ICA seed. A change to not reproduced is proposed.** With the learning rate `pop_runica` uses, the unadjusted p is 0.0821 (a) and 0.0541 (b) (`ica_learning_rate.ipynb`). The rest of this conclusion is about the analysis above, which the verifier reviewed."))
rep(m,61,("**Result: reproduced, with one of ten seed runs disagreeing.**","**Result: reproduced, with one of ten seed runs disagreeing. A change to partially reproduced is proposed.** With the learning rate `pop_runica` uses, the mean in HC with (a) is 0.1436, just out of tolerance (`ica_learning_rate.ipynb`). The rest is about the analysis above, which the verifier reviewed."))
rep(m,64,("so the difference lies in the components removed.","so with the authors' components the tendency is there. This attempt's own ICA does not by itself remove it. With the authors' filters and this attempt's ICA p is 0.0096, with the median in SZ (0.0815) just out of tolerance, and over five seeds p is 0.0032 to 0.2825 (`preprocessing_controls.ipynb`). The outputs do not settle whether the filter, the components or the random start decides it."))
rep(m,77,("| fig1-representative-slopes | not reproduced |","| fig1-representative-slopes | not reproduced (assumed) |"),("| fig3-bimodality-topography | not reproduced |","| fig3-bimodality-topography | not reproduced (assumed) |"),
 ("| fig4-da-variability-reduced | partially reproduced (seed sensitive) |","| fig4-da-variability-reduced | partially reproduced (seed sensitive; not reproduced is proposed) |"),
 ("| fig4-vn-tendency | reproduced (seed sensitive) |","| fig4-vn-tendency | reproduced (seed sensitive; partially reproduced is proposed) |"),
 ("gives the paper's numbers for every test except the number of removed components,","gives the paper's numbers, except the number of removed components and the last digits of one p (Figure 5, 0.0290 where the paper prints 0.0298),"),
 ("With the authors' filters and this attempt's ICA the bimodality disappears too.","With the authors' filters and this attempt's ICA the bimodality disappears too, and with it the pattern of Figure 1 and the topography of Figure 3."),
 ("and the MATLAB originals is not settled here.","and the MATLAB originals is not settled here. An epoch with nothing removed is closer to the authors' epoch (correlation 0.822) than this attempt's cleaned one (0.490 with their filters).\n- *The learning rate of the ICA.* This attempt set it too low. With the right one (`ica_learning_rate.ipynb`) DA would be not reproduced and VN partially reproduced, and the other outcomes hold. The port of MARA then accepts 89% of the components found in what the authors kept."),
 ("The ICA is a port of EEGLAB's extended Infomax with stated seeds,","The ICA is a port of EEGLAB's extended Infomax with stated seeds and, in this notebook, a lower starting learning rate than the authors' script sets,"),
 ("Its 30 patients include one recording twice, and with it counted once its preprocessed EEG gives 29 bimodal channels in SZ, not 35.","Its 30 patients include one recording twice. With it counted once its preprocessed EEG gives 29 bimodal channels in SZ, not 35, but leaving out some other single patients does the same."))
save('reproduce_racz_2025',m,1)
raw=open('entries/racz-2025/preprocessing_controls.ipynb').read(); k=load('preprocessing_controls'); print('roundtrip',json.dumps(k,indent=1,ensure_ascii=False)+'\n'==raw)
rep(k,0,("The seeds are those of the main notebook,","The ICA starts from the same learning rate as in the main notebook, 0.00016, where the authors' `pop_runica` uses 0.001; `ica_learning_rate.ipynb` corrects that. The seeds are those of the main notebook,"))
rep(k,10,("or whether the ports of ICA and MARA differ from the MATLAB originals.","or whether the ports of ICA and MARA differ from the MATLAB originals. With the learning rate of `pop_runica` (`ica_learning_rate.ipynb`) no channel is bimodal here either, under two seeds.\n\nThe tendency in SM is present under two of the five seeds (p = 0.0096 and 0.0032) and after convergence (0.0123), and absent under the other three (0.1109 to 0.2825). So this attempt's own ICA does not always remove it."))
save('preprocessing_controls',k,1)
# ---- README and entry.yaml
def sub(f,*pairs):
    t=open(f).read()
    for a,b in pairs:
        assert t.count(a)==1,(f,t.count(a),a); t=t.replace(a,b)
    open(f,'w').write(t)
sub('entries/racz-2025/README.md',
("gives the paper's statistics to the printed digits, except the number of removed components. It did","gives the paper's statistics to the printed digits, except the number of removed components and the p of Figure 5 (0.0290, printed as 0.0298). It did"),
("With the filter's gain taken out, the\nraw EEG shows the paper's pattern, at more channels.","With the filter's gain taken out, and the\ncomponents found on the filtered epoch, the raw EEG shows the paper's pattern, at more channels. With the authors' filters throughout and this attempt's own\nICA it does not: no channel is bimodal, and the patterns of Figures 1 and 3 are absent."),
("depend on the random seed of the ICA.\n","depend on the random seed of the ICA.\n\nThe ICA has a known error. It starts from a learning rate of 0.00016, where the function the authors' script calls uses 0.001. The outcomes above are those the\nverifier reviewed. With 0.001 (`ica_learning_rate.ipynb`) the dorsal attention result would be not reproduced and the visual network partially reproduced. The attempt\nrecord proposes both changes, and the other outcomes hold.\n"),
("Use one of each.","Count each recording once.\nThe files do not show which participant it belongs to, so the one you keep may carry another person's clinical data."),
("It takes about 53 minutes, most","It takes about 50 minutes, most"),("It takes about 42 minutes.\n","It takes about 32 minutes.\n- `ica_learning_rate.ipynb`: every claim that depends on the ICA with the learning rate of the authors' script, and a test of the port of MARA. It takes about\n  35 minutes.\n"))
sub('entries/racz-2025/entry.yaml',("runtime_minutes: 53","runtime_minutes: 50"),("  runtime_minutes: 42\n","  runtime_minutes: 32\n- path: ica_learning_rate.ipynb\n  title: The learning rate of the ICA in the analysis of Racz et al. (2025), every claim repeated with the corrected value\n  runtime_minutes: 35\n"))
E
python3 $TMPDIR/edit.py && python3 $TMPDIR/mk.py && timeout 170 executed/racz-2025/.venv/bin/python -u $TMPDIR/dry.py 2>&1 | grep -A40 "^Outcome of each"; python tools/entry.py check entries/racz-2025 | tail -8; git diff --stat; date -u
```

```
roundtrip True
roundtrip True
Outcome of each criterion with the corrected learning rate
                                             recorded (a), claim's seed                                (a), other seeds         (b)
methods-rejected-components                 partially         partially      partially, partially, partially, partially   partially
fig1-representative-slopes                        not               not                              not, not, not, not         not
fig3-bimodality-hc                                not               not                              not, not, not, not         not
fig3-bimodality-sz                                not               not                              not, not, not, not         not
fig3-bimodality-topography                        not               not                              not, not, not, not         not
mean-slopes-no-group-difference            reproduced        reproduced  reproduced, reproduced, reproduced, reproduced  reproduced
broadband-no-group-difference              reproduced        reproduced  reproduced, reproduced, reproduced, reproduced  reproduced
fig4-da-variability-reduced                 partially               not                  not, partially, partially, not         not
fig4-vn-tendency                           reproduced         partially                       not, reproduced, not, not  reproduced
fig4-sm-tendency                                  not               not                        not, partially, not, not         not
fig4-val-fp-dmn-not-significant             partially         partially      partially, partially, partially, partially   partially
fig4-topography                             partially         partially     partially, reproduced, partially, partially   partially
figs1-low-range-variability-no-difference  reproduced        reproduced  reproduced, reproduced, reproduced, reproduced  reproduced
fig5-da-variability-panss-positive                not          
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/trim.py <<'E'
import os,json,pickle,numpy as np
TD=os.environ['TMPDIR']
def sub(f,*pairs):
    t=open(f).read()
    for a,b in pairs:
        assert t.count(a)==1,(f,t.count(a),a); t=t.replace(a,b)
    open(f,'w').write(t)
sub('entries/racz-2025/ei_slopes.py',
('"""The conditions of `participant` that depend on the ICA, with the learning rate pop_runica passes."""','"""The conditions of `participant` that depend on the ICA, with the learning rate pop_runica passes. To save\n    time a second seed with the authors\' filters is run for every participant whose number divides by 3 only."""'),
("        C = [cleaner(y, s, _mara, POP_LRATE) for s in sd]\n","        sd = sd[:1] if reading == \"fir\" and int(pid[4:]) % 3 else sd\n        C = [cleaner(y, s, _mara, POP_LRATE) for s in sd]\n"))
res=pickle.load(open(TD+'/lrate.pkl','rb')); q=[r for r in res if int(r['pid'][4:])%3==0]
g=lambda k,i=None,R=q: round(float(np.median([r[k] if i is None else r[k][i] for r in R])),3)
v=dict(n=len(q),two=g('agree_seeds_fir'),au0=g('agree_fir',0),au1=g('agree_fir',1),none=g('agree_none_fir')); print(v)
sub(TD+'/mk.py',
(', "fir0": "authors\' filters", "fir1": "authors\' filters, seed + 1000",',', "fir0": "authors\' filters",'),
('    for i in range(len(res[0]["removed_" + k])):\n        n = count','    for i in range(min(len(r["removed_" + k]) for r in res)):\n        n = count'),
('print("Agreement of two seeds:", {k: round(float(np.median([r["agree_seeds_" + k] for r in res])), 3) for k in ("a", "fir")}, "(agreement: correlation per channel, 1 to 45 Hz, median over channels and participants)")',
 'print(f"Agreement of two seeds with filter (a): {np.median([r[\'agree_seeds_a\'] for r in res]):.3f} (agreement: correlation per channel, 1 to 45 Hz, median over channels and participants)")\ntwo = [r for r in res if len(r["agree_fir"]) > 1]\nprint(f"With the authors\' filters, {len(two)} participants with two seeds: the seeds with each other {np.median([r[\'agree_seeds_fir\'] for r in two]):.3f}; each with the authors\' epoch {np.median([r[\'agree_fir\'][0] for r in two]):.3f} and {np.median([r[\'agree_fir\'][1] for r in two]):.3f}; nothing removed {np.median([r[\'agree_none_fir\'] for r in two]):.3f}")'),
('V[["fir0", "fir1", "open_a", "open_b"]]','V[["fir0", "open_a", "open_b"]]'),
("filter (b) one and the authors' filters two.","filter (b) one and the authors' filters one, with a second for a third of the participants (those whose number divides by 3) to compare two runs."))
sub(TD+'/edit.py',)
t=json.load(open(TD+'/text.json'))
def r(k,a,b): 
    assert t[k].count(a)==1,a; t[k]=t[k].replace(a,b)
r('comp',"and 28.1 and 27.7 with the authors' filters","and 28.1 with the authors' filters")
r('comp',"Two seeds of this attempt agree at 0.601, no better than either agrees with the authors' epochs (0.603 and 0.600). An epoch with nothing removed agrees with the authors' better than any cleaned one (0.822).",
 f"In the {v['n']} participants with two seeds, the two agree at {v['two']}, where they agree with the authors' epochs at {v['au0']} and {v['au1']}. An epoch with nothing removed agrees with the authors' better than the cleaned one, in these participants ({v['none']}) and in all (0.822 against 0.603).")
r('concl',"no channel is significant, under either seed.","no channel is significant.")
json.dump(t,open(TD+'/text.json','w'))
f='entries/racz-2025/preprocessing_controls.ipynb'; sub(f,("no channel is bimodal here either, under two seeds.","no channel is bimodal either."))
sub('entries/racz-2025/reproduce_racz_2025.ipynb',('for p in np.array(sample)[sz]}','for p in sample if is_sz(p)}'))
E
python3 - <<'E' >/dev/null
E
executed/racz-2025/.venv/bin/python $TMPDIR/trim.py && python3 $TMPDIR/mk.py
timeout 170 executed/racz-2025/.venv/bin/python -u $TMPDIR/dry.py 2>&1 | grep -n "Error\|two seeds\|rejected by\|min since\|Differs"; tail -c 2500 entries/racz-2025/ica_learning_rate.ipynb | head -c 300
timeout 100 executed/racz-2025/.venv/bin/python - <<'E'
import json,ast
for n in('reproduce_racz_2025','ica_learning_rate','preprocessing_controls'):
    for c in json.load(open(f'entries/racz-2025/{n}.ipynb'))['cells']:
        if c['cell_type']=='code': ast.parse(''.join(c['source']))
        else:
            s=''.join(c['source']); assert '—' not in s and 'TODO' not in s and ' rather' not in s,s[:80]
print('ok')
E
cat > $TMPDIR/t3.py <<'E'
import sys,zlib,warnings; sys.path.insert(0,'entries/racz-2025'); warnings.filterwarnings('ignore')
import ei_slopes as ei
SE=[zlib.crc32(b"racz-2025/methods-rejected-components")+1000*k for k in range(5)]
ar=ei.Archive(); e=ei.read_epoch_list(); ep={k:e[k] for k in('sch_002','sch_003')}; lab=ar.labels("sch_002"); T=[ei.fetch(ei.MARA_URL+f) for f in("fv_training_MARA.mat","inv_matrix_icbm152.mat")]
r=ei.run_all(ar,lab,ep,{"a":SE[:1],"fir":SE[:2]},*T,task=ei.participant_lrate); print([(q['pid'],q['removed_a'],q['removed_fir'],q['agree_fir']) for q in r])
E
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 120 executed/racz-2025/.venv/bin/python -u $TMPDIR/t3.py
python tools/entry.py check entries/racz-2025 | tail -3; date -u
```

```
{'n': 22, 'two': 0.558, 'au0': 0.591, 'au1': 0.523, 'none': 0.823}
3:analyzed 61 participants, 0.0 min since the start
14:Agreement of two seeds with filter (a): 0.964 (agreement: correlation per channel, 1 to 45 Hz, median over channels and participants)
15:With the authors' filters, 61 participants with two seeds: the seeds with each other 0.601; each with the authors' epoch 0.603 and 0.600; nothing removed 0.822
17:Components found in the authors' cleaned epochs: 1672; rejected by the port of MARA: 187 (11.2%); per epoch median 3, 0 to 11
85:Differs from the recorded outcome under (a) and the claim's seed: ['fig4-da-variability-reduced', 'fig4-vn-tendency']
86:Differs under (b) and the claim's seed: ['fig4-da-variability-reduced']
105:0.1 min since the start
  "id": "lr11",
   "metadata": {},
   "source": [
    "**What the corrected learning rate changes.** For 12 of the 14 claims the criterion gives the recorded outcome under filter (a) and the claim's seed. Two differ, and the attempt record proposes both changes for a third verification round.\n",
  ok
[('sch_002', [10], [28], [0.7671439554157687]), ('sch_003', [33], [33, 34], [0.33613829202905604, 0.4319793954545283])]
0 error(s)
Sun Dec 27 20:01:55 UTC 2026
```

**Agent**

Everything needed for the final run is in place. I'll fetch the round-1 wording the verifier says is missing from the record, then start the full run and write the record alongside it.

**Agent calls Bash**

```bash
grep -n -i "exclu\|sch_021\|sch_002\|neither" transcripts/racz-2025/verifier-1-report.md; python - <<'E'
import yaml
s=open('attempts/racz-2025-01.yaml').read(); d=yaml.safe_load(s)
for ind in (False,):
  for w in range(100,122):
    t=yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)
    n=sum(a!=b for a,b in zip(t.splitlines(),s.splitlines()))
    if n<60: print(w,n)
E
sed -n 1,12p attempts/racz-2025-01.yaml; ls tools | grep -i -E "format|yaml|record"
```

```
56:   - sch_002 and sch_021 hold identical bytes, and both are in the final sample. The SZ group therefore has 29 independent recordings.
60:   - It says the claims are tested again without sch_021 and without sch_002. Dropping sch_002 is run only for the Figure 4 network tests.
61:   - Neither exclusion is run for Table 1, the component counts, Figure 1 or either topography claim.
115 0
schema_version: 3
id: racz-2025-01
datasets:
- archive: zenodo
  id: '14808296'
  version: '14808296'
  doi: 10.5281/zenodo.14808296
  relation: primary
paper: doi:10.1038/s41537-025-00568-3
date: '2026-12-27'
entry: racz-2025
provenance:
paper_records.py
```

**Agent**

The record's format round-trips exactly. Starting the final run now, with a limit of 120 minutes against an estimate of about 113. I'll write the attempt record in the same step.

**Agent calls Bash**

```bash
date -u; unset OMP_NUM_THREADS OPENBLAS_NUM_THREADS MKL_NUM_THREADS; python tools/entry.py all entries/racz-2025 2>&1 | tail -20; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
P='attempts/racz-2025-01.yaml'; d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}; F=d['findings']
def rep(o,k,a,b):
    assert o[k].count(a)==1,(o.get('claim',o.get('kind')),o[k].count(a),a); o[k]=o[k].replace(a,b)
n=0
for o in O.values():
    for i,x in enumerate(o['deviations']):
        a="ICA is a port of EEGLAB's extended Infomax with its default constants."
        if a in x:
            n+=1; o['deviations'][i]=x.replace(a,"ICA is a port of EEGLAB's extended Infomax with the default constants of runica. Its starting learning rate, 0.00065/log(55) = 0.00016, is an error of this attempt, since script_00_preproc_ec_mara.m calls pop_runica, which passes 0.001 (pop_runica.m, line 419 at EEGLAB tag eeglab2021.0). ica_learning_rate.ipynb repeats the claim with 0.001.")
assert n==14
LR="With the learning rate of pop_runica (ica_learning_rate.ipynb) "
o=O['methods-rejected-components']
rep(o,'notes',"the cleaned epochs correlate with the authors' at 0.49 (median), while two seeds of the port agree at 0.85.","the cleaned epochs correlate with the authors' at 0.49 (median), while two seeds of the port agree at 0.85, and an epoch with nothing removed correlates with the authors' at 0.82. The same holds with (a), 0.785 against 0.822, and (b), 0.778 against 0.823, so the port's cleaning moves the data away from the authors' result.")
o['notes']+=" "+LR+"the outcome is the same, 17.8 removed with (a) and 16.9 with (b). The port of MARA then rejects 11.2% of the components found in the authors' cleaned epochs, against 51.1% of its own with the same filters, which speaks against a gross error in that port."
o=O['fig1-representative-slopes']
rep(o,'notes',"with three of eight slopes within 10%.","with three of eight slopes within 10%. That needs the components to be found on the Butterworth-filtered epoch. With the authors' filters throughout and this attempt's own ICA the pattern fails, as P3 is not significant (adjusted p 0.98 and 0.70).")
o['notes']+=" "+LR+"the outcome is the same."
o=O['fig3-bimodality-hc']; o['notes']+=" "+LR+"the count is 55 again under both readings, 41 (a) and 46 (b) with the filter's gain removed, and 0 with the authors' filters."
o=O['fig3-bimodality-sz']
rep(o,'notes',"which is out of tolerance, so the paper's count depends on counting one recording as two patients.","which is out of tolerance. That fall is not special to the shared recording. Leaving out any one patient gives 29 to 38, and 29 also without sch_022, sch_029 or sch_035, so the outputs do not separate the duplicate from the loss of one patient. With the authors' filters throughout and this attempt's own ICA no channel is significant.")
o['notes']+=" "+LR+"the count is 55 again under both readings, and 42 (a) and 41 (b) with the filter's gain removed."
o=O['fig3-bimodality-topography']
rep(o,'notes',"as it is with the authors' preprocessed EEG.","as it is with the authors' preprocessed EEG. That needs the components to be found on the Butterworth-filtered epoch. With the authors' filters throughout and this attempt's own ICA no channel is significant and the criterion is not met.")
o['notes']+=" "+LR+"all of this is the same."
for c,t in (('mean-slopes-no-group-difference',"the smallest adjusted p is 0.283 with (a) and 0.301 with (b)."),('broadband-no-group-difference',"the smallest adjusted p is 0.935 with (a) and 0.925 with (b)."),('figs1-low-range-variability-no-difference',"the smallest adjusted p is 0.767 with (a) and 0.845 with (b).")): O[c]['notes']+=" "+LR+t
o=O['fig4-da-variability-reduced']
rep(o,'notes',"With the raw EEG no network is significant after adjustment.","In the ten main runs no network is significant after adjustment. With the authors' components some are, and filtering the whole recording under (a) gives VN an adjusted p of 0.0442. "+LR+"the unadjusted p is 0.0821 (a) and 0.0541 (b), and a change of outcome is proposed.")
o['proposed']=dict(outcome='not_reproduced',reason="The ICA of the reviewed analysis starts from a learning rate of 0.00016, where pop_runica, which the authors' script calls, passes 0.001. With 0.001 and the claim's seed, sigma(beta_hi) in DA is still lower in SZ with both means in tolerance (0.1290 against 0.1007 with filter (a), 0.1310 against 0.1012 with (b)), but the unadjusted p is 0.0821 and 0.0541 and the adjusted p 0.1747 and 0.1623, so the criterion gives not reproduced under both readings. It is seed sensitive. Over the five seeds of (a) the unadjusted p is 0.0821, 0.0541, 0.0278, 0.0412 and 0.0559, and the adjusted p is never below 0.05. The analysis is in ica_learning_rate.ipynb, cells control-learning-rate-claims and control-learning-rate-outcomes.")
o=O['fig4-vn-tendency']; o['notes']+=" "+LR+"the mean in HC with (a) is just out of tolerance, and a change of outcome is proposed."
o['proposed']=dict(outcome='partially_reproduced',reason="The ICA of the reviewed analysis starts from a learning rate of 0.00016, where pop_runica, which the authors' script calls, passes 0.001. With 0.001, the claim's seed and filter (a), the unadjusted p in VN is 0.0258 and the adjusted p 0.1549, but the mean in HC is 0.1436, just above the tolerance (0.1299 + 0.013 = 0.1429), with 0.1086 in SZ. With filter (b) the criterion gives reproduced (0.1355 against 0.1051, p = 0.0291). The outcome would rest on reading (a) of the filter order, the reading adopted for fig4-topography, and would be marked as assumed. It is seed sensitive. Over the five seeds of (a) the unadjusted p is 0.0258, 0.0659, 0.0347, 0.0957 and 0.0796. The analysis is in ica_learning_rate.ipynb, cells control-learning-rate-claims and control-learning-rate-outcomes.")
o=O['fig4-sm-tendency']; o['notes']+=" This attempt's own ICA does not by itself remove the tendency. With the authors' filters it gives p = 0.0096 with the median in SZ (0.0815) just out of tolerance, and 0.0032 to 0.2825 over five seeds. "+LR+"p is 0.0874 (a) and 0.1728 (b), and one of the four other seeds of (a) has 0.0398."
o=O['fig4-val-fp-dmn-not-significant']; o['notes']+=" "+LR+"the outcome is the same when DMN is judged by its mean, which the paper reports (0.1365 in SZ against 0.1515 with (a)). Its median is not lower in SZ with (a) (0.1319 against 0.1218), and by the medians, which rule (G) attaches to the Mann-Whitney test selected there, the outcome would be not reproduced. No change is proposed, because the expected values for DMN are means."
o=O['fig4-topography']; o['notes']+=" "+LR+"both readings give partially reproduced, and one of the four other seeds of (a) gives reproduced."
o=O['fig5-da-variability-panss-positive']; o['notes']+=" "+LR+"r is -0.2129 (p = 0.2587) with (a) and -0.2120 (p = 0.2607) with (b)."
rep(F[0],'statement',"and one participant of each pair has another person's EEG.","and at least one participant of each pair has a recording that is not theirs. The files do not show which.")
rep(F[0],'statement',"With either left out, the authors' preprocessed EEG gives 29 bimodal channels in SZ in place of the paper's 35.","With either left out, the authors' preprocessed EEG gives 29 bimodal channels in SZ in place of the paper's 35 (cell claim:fig3-bimodality-sz), though leaving out some other single patients does the same.")
rep(F[6],'statement',"from which the paper's statistics follow to the printed digits,","from which the paper's statistics follow to the printed digits (except the p of Figure 5, 0.0290 where 0.0298 is printed, and the number of removed components),")
rep(F[10],'statement',"The ICA seed is not given,","The ICA seed and learning rate are not given (the template script leaves the 0.001 of pop_runica),")
V=d['verifications'][0]
V['reviewed']+=" The cell numbers in its reasons are those of the round-1 notebook and do not match the current one."
R={r['claim']:r for r in V['results']}
for c in ('methods-rejected-components','fig1-representative-slopes','fig3-bimodality-topography','fig4-topography'): R[c]['reason']+=" Neither exclusion (sch_021, sch_002) is run for this claim."
rep(R['methods-rejected-components'],'response',"it is left for the next revision, since a new run did not fit the time.","it was left for the next revision, which corrected it.")
A="Agrees. "
T={
'table1-groups-matched':("Cell 29.","No change."),
'table1-clinical-characteristics':("Cell 32.","No change."),
'methods-rejected-components':("Cell 38: no group difference, all three means out of tolerance. With the authors' filters, the attempt's cleaned epochs correlate with the authors' at 0.490. With no component removed the correlation is 0.822. The port's cleaning moves the data away from the authors' result. The conclusion and notes quote only the 0.49.","No change of outcome. The conclusion, summary and notes now give 0.822 beside 0.490, with the same comparison for (a) and (b), and compare 0.49 with the like-for-like 0.850 and not with 0.997. Following this point up showed that the ICA started from a lower learning rate than pop_runica uses. A new notebook, ica_learning_rate.ipynb, repeats the analysis with the right one and tests the port of MARA on what the authors kept."),
'fig1-representative-slopes':("Assumed. Cell 45: F5 is significant in all ten runs, 0 of 8 slopes in tolerance. The conclusion does not mark the claim as assumed. With the authors' filters throughout and own ICA the Figure 1 pattern fails, which the conclusion and the notes omit.","No change of outcome. The conclusion and the summary table now mark the assumption, and the conclusion, notes and README say that the pattern fails with the authors' filters and this attempt's own ICA."),
'fig3-bimodality-hc':("Cell 41: 55 channels, not 36.","No change of outcome. The README now gives the condition under which the raw EEG shows the paper's pattern."),
'fig3-bimodality-sz':("Cell 41: 55 channels, not 35. \"So the paper's count depends on counting that recording twice\" is not supported. The fall from 35 to 29 is shown, but no run drops a different patient, so the outputs do not separate the duplicate from the loss of one patient.","No change of outcome. The notebook now leaves out each of the 30 patients in turn. The count is 29 to 38, and 29 also without three patients who share no recording, so the sentence was wrong and is corrected in the notebook and the record."),
'fig3-bimodality-topography':("Assumed. Cell 48: fraction 1.00 in every region. The conclusion does not mark the claim as assumed, and it omits that with the authors' filters throughout and own ICA the topography is not reproduced.","No change of outcome. Both are now stated in the conclusion, and the summary table marks the assumption."),
'mean-slopes-no-group-difference':("Cell 51.","No change."),
'broadband-no-group-difference':("Cell 54.","No change."),
'fig4-da-variability-reduced':("Fragile. Cell 57: unadjusted p above 0.05 in 4 of 10 runs. The note \"With the raw EEG no network is significant after adjustment\" is true only of the ten main runs.","The note is corrected. The verified outcome is kept, and a change to not_reproduced is proposed, since with the learning rate of pop_runica the unadjusted p is above 0.05 under both filter readings."),
'fig4-vn-tendency':("Cell 60: one of ten runs disagrees.","The verified outcome is kept, and a change to partially_reproduced is proposed, since with the learning rate of pop_runica the mean in HC is just out of tolerance with filter (a)."),
'fig4-sm-tendency':("Cell 63: p above 0.05 in all ten runs. \"So the difference lies in the components removed\" is not supported. With the authors' filters and this attempt's own ICA, SM has p = 0.0096, with the SZ median just out of tolerance, and p = 0.0032 to 0.2825 over five seeds. Own ICA therefore does not by itself remove the SM tendency.","No change of outcome. The sentence is replaced, and the conclusion and notes give these numbers and say that the cause is not settled."),
'fig4-val-fp-dmn-not-significant':("Cell 66: DMN mean in SZ out of tolerance in all ten runs.","No change. The notes say how the outcome depends on mean or median in DMN with the corrected learning rate."),
'fig4-topography':("Assumed. Agrees under reading (a). Cell 69.","No change."),
'figs1-low-range-variability-no-difference':("Cell 72.","No change."),
'fig5-da-variability-panss-positive':("Cell 75. The mean filling is now stated. Complete cases give the same outcome, so leaving assumed unset is defensible. The p from the authors' preprocessed EEG is 0.0290 against the printed 0.0298.","No change of outcome. The README, the summary and the finding on the filter no longer say that every statistic follows to the printed digits."),
}
d['verifications'].append(dict(date='2026-12-27',kind='agent',by=V['by'],
 reviewed="Round 2. The full executed notebooks with the conclusions, the README and this record. It agreed with all 16 outcomes and found the three assumptions stated and reasonable. It found no place where the claims file misreads the paper. Its report is transcripts/racz-2025/verifier-2-report.md. ica_learning_rate.ipynb was written after this round and has not been reviewed.",
 results=[dict(claim=o['claim'],agrees=True,outcome=o['outcome'],reason=T[o['claim']][0],response=T[o['claim']][1]) for o in d['outcomes']],
 findings=[dict(finding=1,agrees=True,reason="Critical is right. One recording is deposited as two participants, no note in the record flags it, and an analysis that takes the files as given counts a person twice with wrong clinical data. Cell 6 supports the core statement. The fall from 35 to 29 bimodal channels is printed in cell 41, which the finding should cite too. \"One participant of each pair has another person's EEG\" is an inference. \"At least one\" is safer, since the files do not show who was recorded.",response="Rating kept. The statement now says at least one, cites the cell with the fall to 29, and adds that leaving out some other single patients gives 29 too.")]))
s=yaml.safe_dump(d,sort_keys=False,width=115,allow_unicode=True); assert '—' not in s and ' rather' not in s.lower()
open(P,'w').write(s)
E
python $TMPDIR/rec.py && git diff --stat attempts; python - <<'E'
import json
p=json.load(open('schemas/attempt.schema.json')); f=p['properties']['verifications']['items']['properties']['findings']['items']['properties']; print(list(f))
E
python tools/entry.py check entries/racz-2025 | tail -8; date -u
```

```
Exit code 143
Command timed out after 2h 0m 0s
Sun Dec 27 20:02:18 UTC 2026
```

```
attempts/racz-2025-01.yaml | 366 +++++++++++++++++++++++++++++++++++----------
 1 file changed, 285 insertions(+), 81 deletions(-)
['finding', 'agrees', 'severity', 'reason', 'response']
0 error(s)
Sun Dec 27 22:02:32 UTC 2026
```

**Agent**

The full run hit the two-hour limit before finishing. I'll check what it left behind.

**Agent calls Bash**

```bash
date -u; ls -la --time-sort executed/racz-2025 2>/dev/null || ls -lat executed/racz-2025; ps aux | grep -E "ipykernel|entry.py" | grep -v grep | head; sed -n 633,690p tools/entry.py; ls executed/racz-2025/.venv/bin | grep -i -E "jupyter|nbconvert|papermill"; git status --short | grep -v '??'
```

```
Sun Dec 27 22:02:39 UTC 2026
total 744
-rw-r--r-- 1 runner runner  20311 Dec 27 21:46 preprocessing_controls.ipynb
-rw-r--r-- 1 runner runner 721168 Dec 27 21:04 reproduce_racz_2025.ipynb
drwxr-xr-x 5 runner runner   4096 Dec 27 20:02 .venv
drwxr-xr-x 3 runner runner   4096 Dec 27 20:02 .
drwxr-xr-x 3 runner runner   4096 Dec 27 18:04 ..
-rw-r--r-- 1 runner runner    275 Dec 27 17:30 result.json
def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
    if stamp:
        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
        for r in stamp["results"]:
            print(f"pass  {r['notebook']}  ({r['seconds']} s, reused)")
        print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
        return 0
    (output_dir / STAMP).unlink(missing_ok=True)   # whatever is there is no longer what a run left
    output_dir.mkdir(parents=True, exist_ok=True)
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
for n in ('reproduce_racz_2025','preprocessing_controls','ica_learning_rate'):
    p=f'executed/racz-2025/{n}.ipynb'
    if not os.path.exists(p): print(n,'absent'); continue
    nb=json.load(open(p)); src=json.load(open(f'entries/racz-2025/{n}.ipynb'))
    print(n,'same source',[''.join(c['source']) for c in nb['cells']]==[''.join(c['source']) for c in src['cells']])
    out=open(f"{os.environ['TMPDIR']}/{n}.new.txt",'w')
    for i,c in enumerate(nb['cells']):
        out.write(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source'])+'\n')
        for o in c.get('outputs',[]): out.write('--- OUT\n'+(''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])))+(o.get('evalue') or '')+'\n')
E
ls -la $TMPDIR/*.txt
```

```
reproduce_racz_2025 same source True
preprocessing_controls same source True
ica_learning_rate absent
-rw-r--r-- 1 runner runner  14660 Dec 27 22:02 /tmp/claude-1001/preprocessing_controls.new.txt
-rw-r--r-- 1 runner runner  14181 Dec 27 18:04 /tmp/claude-1001/preprocessing_controls.txt
-rw-r--r-- 1 runner runner 146140 Dec 27 22:02 /tmp/claude-1001/reproduce_racz_2025.new.txt
-rw-r--r-- 1 runner runner 136831 Dec 27 18:04 /tmp/claude-1001/reproduce_racz_2025.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR; for n in reproduce_racz_2025 preprocessing_controls; do echo "=== $n"; diff <(grep -v "min since\|participants after" $n.txt) <(grep -v "min since\|participants after" $n.new.txt) | grep '^[<>]' | cut -c1-260 | grep -v "^[<>] \*\*Result\|^[<>] - \*" | head -60; grep "min since" $n.new.txt; done; grep -A3 "leaving out one patient\|range 29" reproduce_racz_2025.new.txt | tail -5 | cut -c1-500
```

```
=== reproduce_racz_2025
> **A known error in the ICA.** The ICA here starts from the default learning rate of EEGLAB's `runica`, 0.00016. The authors' script calls
> `pop_runica`, which passes 0.001. This was found after the second verification round, so the analysis the verifier reviewed is kept here,
> and `ica_learning_rate.ipynb` repeats every claim that depends on the ICA with 0.001. Two outcomes would change (DA and VN, Figure 4).
> 
< --- OUT
< 
< shared recording belongs to. The claims are tested on the
> shared recording belongs to, so at least one participant of each pair has a recording that is not theirs. The claims are tested on the
< The bias is the same in both groups, so it does not by itself create or hide a group difference.
> This control has no groups and looks at mean slopes only. It does not show what the filter does to sigma(beta_hi) or to a difference between groups.
<                   raw, filter (a)     0 18.820 19.613 18.000  9.518       0.513           0.866
>                   raw, filter (a)     0 18.787 19.613 17.933  9.513       0.495           0.866
<                   raw, filter (b)     0 18.770 19.226 18.300  9.405       0.704           0.890
>                   raw, filter (b)     0 18.787 19.226 18.333  9.413       0.715           0.891
<                   raw, filter (b)     2 18.836 19.323 18.333  9.478       0.687           0.890
>                   raw, filter (b)     2 18.852 19.323 18.367  9.458       0.697           0.891
< Filter (a), SZ mean and p without sch_021: 18.14, 0.556; without sch_002: 18.21, 0.573
< Filter (b), SZ mean and p without sch_021: 18.48, 0.764; without sch_002: 18.55, 0.785
> Filter (a), SZ mean and p without sch_021: 18.07, 0.537; without sch_002: 18.14, 0.555
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import re,os
for tag in ("claim:mean","claim:broad","claim:fig4-da","claim:fig4-vn","claim:fig4-sm","claim:fig4-val","claim:fig4-topo","claim:figs1","claim:fig5"):
    def g(f):
        t=open(f).read().split('\n##### '); s=[x for x in t if tag in x.split('\n')[0]][0]; return s.split('--- OUT',1)[1].splitlines()
    a=set(re.sub(r' +',' ',x) for x in g('reproduce_racz_2025.txt')); print('==',tag)
    for x in g('reproduce_racz_2025.new.txt'):
        y=re.sub(r' +',' ',x)
        if y not in a and y.strip() and '---' not in y: print(y[:330])
E
grep -n "SM.*0.0489\|0.0358\|smallest" reproduce_racz_2025.new.txt | cut -c1-120 | head; date -u
```

```
== claim:mean
VN t 0.5560 0.4598 1.1676 0.2477 0.7488
SM t 0.5698 0.5119 0.8140 0.4189 0.7488
DA t 0.5356 0.4936 0.5958 0.5536 0.7488
VAL t 0.6483 0.5841 0.9165 0.3631 0.7488
FP t 0.5955 0.5591 0.4848 0.6296 0.7488
DMN t 0.6667 0.6400 0.3218 0.7488 0.7488
VN t 0.5223 0.3915 1.5827 0.1188 0.3961
SM t 0.5464 0.4640 1.1030 0.2745 0.3961
DA MWU 0.6092 0.5140 1.0892 0.2761 0.3961
VAL t 0.6094 0.5247 1.1447 0.2570 0.3961
FP t 0.5796 0.5048 0.9821 0.3301 0.3961
DMN MWU 0.5986 0.6353 0.3390 0.7346 0.7346
VN t 1.8574 1.7329 0.8638 0.3912 0.3912
SM t 1.8232 1.6732 1.0131 0.3151 0.3782
DA t 1.9759 1.7977 1.1284 0.2637 0.3782
VAL t 1.7304 1.5828 1.0392 0.3029 0.3782
FP t 1.8496 1.6517 1.3093 0.1955 0.3782
DMN t 1.8900 1.6763 1.5089 0.1367 0.3782
VN t 1.9270 1.8089 0.8375 0.4057 0.4057
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; V=$PWD/executed/racz-2025/.venv; O=$PWD/executed/racz-2025; cd entries/racz-2025 && time JUPYTER_PATH=$V/share/jupyter timeout 2460 $V/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3600 --ExecutePreprocessor.kernel_name=registry-racz-2025 --output-dir $O --output ica_learning_rate.ipynb ica_learning_rate.ipynb 2>&1 | tail -5; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import json,yaml
miss=[]
def app(t,ps,w):
    for a,b in ps:
        if t.count(a)<1: miss.append((w,a))
        t=t.replace(a,b)
    return t
NB={39:[("p = 0.51 with filter (a) and 0.70 with (b), and 0.51 or more","p = 0.495 with filter (a) and 0.715 with (b), and 0.495 or more"),("SZ 18.0 with (a)","SZ 17.9 with (a)")],
43:[("and 34 to 37 without","and 35 to 40 without")],
52:[("0.377","0.378"),("0.395","0.396"),("0.298 or more","0.295 or more")],
55:[("0.925 with filter (a) and 0.846","0.916 with filter (a) and 0.823"),("0.549 and 0.561","0.549 and 0.546"),("0.223","0.222")],
58:[("0.1300 against 0.1008 with filter (a), 0.1287 against 0.1008","0.1300 against 0.1005 with filter (a), 0.1287 against 0.1010"),("(0.0260 and 0.0295; adjusted 0.0865 and 0.0885)","(0.0242 and 0.0305; adjusted 0.0775 and 0.0914)"),("0.026 to 0.096 with (a) and 0.030 to 0.114","0.024 to 0.096 with (a) and 0.031 to 0.105"),("0.0847 and 0.0558","0.0847 and 0.0583"),("0.0901 and 0.1317","0.0901 and 0.1392"),("(0.1593 and 0.1097)","(0.1518 and 0.1094)")],
61:[("0.0288 with filter (a) and 0.0217 with (b), adjusted 0.0865 and 0.0885","0.0258 with filter (a) and 0.0221 with (b), adjusted 0.0775 and 0.0914"),("(0.1368 against 0.1074, 0.1386 against 0.1067)","(0.1368 against 0.1067, 0.1386 against 0.1069)"),("0.0578 and 0.0436","0.0523 and 0.0450")],
64:[("0.0957 and 0.1683","0.1016 and 0.1683"),("0.0032 to 0.2825","0.0033 to 0.2825")],
67:[("0.1341 with (a) and 0.1274","0.1338 with (a) and 0.1277"),("(0.1177)","(0.1178)"),("(0.1194)","(0.1188)")],
70:[("(0.0296 against 0.0204 and 0.0200","(0.0291 against 0.0202 and 0.0198"),("(0.0176 without the FC channels, 0.0200 with them)","(0.0174 without the FC channels, 0.0196 with them)"),("(0.0168 against 0.0156, 0.0187 against 0.0150)","(0.0174 against 0.0162, 0.0190 against 0.0156)"),(", and with (a) it also appears when `sch_002` is left out.",".")],
73:[("0.563 with filter (a) and 0.901","0.661 with filter (a) and 0.903")],
76:[("-0.2445 (p = 0.1929) with filter (a)","-0.2427 (p = 0.1962) with filter (a)"),("-0.2343 and -0.2156","-0.2467 and -0.2156")]}
CT={7:[("0.0358 (a) and 0.0198 (b) and an adjusted p of 0.0979 and 0.0667","0.0346 (a) and 0.0183 (b) and an adjusted p of 0.1037 and 0.0667"),("-0.28 and -0.30","-0.28 and -0.29"),("The tendency in SM moves across the threshold: p = 0.0489 with both readings, where the main notebook has 0.0957 and 0.1683,","The tendency in SM moves to the threshold: p = 0.0523 with (a) and 0.0489 with (b), where the main notebook has 0.1016 and 0.1683,"),("(0.0442)","(0.0412)")],
10:[("p = 0.0096 and 0.0032","p = 0.0096 and 0.0033")]}
for n,ed in (('reproduce_racz_2025',NB),('preprocessing_controls',CT)):
    f=f'entries/racz-2025/{n}.ipynb'; nb=json.load(open(f))
    for i,ps in ed.items():
        c=nb['cells'][i]; assert c['cell_type']=='markdown'; c['source']=app(''.join(c['source']),ps,(n,i)).splitlines(True)
    open(f,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
P='attempts/racz-2025-01.yaml'; d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}
R={'methods-rejected-components':[("0.51 with filter (a) and 0.70 with (b), and 0.51 or more","0.495 with filter (a) and 0.715 with (b), and 0.495 or more"),("18.0 with (a)","17.9 with (a)"),("18.64 to 18.84","18.64 to 18.85")],
'fig3-bimodality-sz':[("and 34 to 37 without","and 35 to 40 without")],
'mean-slopes-no-group-difference':NB[52],'broadband-no-group-difference':NB[55],'figs1-low-range-variability-no-difference':NB[73],
'fig4-da-variability-reduced':[NB[58][0],NB[58][1],("0.0260, 0.0680","0.0242, 0.0680"),("0.0295, 0.0354, 0.1142, 0.0493","0.0305, 0.0354, 0.1046, 0.0493"),("0.0847 (a) and 0.0558 (b)","0.0847 (a) and 0.0583 (b)"),("0.0901 and 0.1317","0.0901 and 0.1392"),("0.0358 and 0.0198 (adjusted 0.0979 and 0.0667)","0.0346 and 0.0183 (adjusted 0.1037 and 0.0667)"),("0.0442","0.0412"),("(HC 0.1257 to 0.1302, SZ 0.1002 to 0.1027)","(HC 0.1257 to 0.1302, SZ 0.1002 to 0.1023)")],
'fig4-vn-tendency':[NB[61][0],NB[61][1],NB[61][2],("0.0288, 0.0384","0.0258, 0.0384"),("0.0217, 0.0300, 0.0315","0.0221, 0.0300, 0.0290"),("0.0074 and 0.0222","0.0069 and 0.0222"),("(0.0442)","(0.0412)")],
'fig4-sm-tendency':[("0.0957 and 0.1683","0.1016 and 0.1683"),("SZ 0.0805 to 0.0860, Mann-Whitney p 0.0957 to 0.1917","SZ 0.0805 to 0.0876, Mann-Whitney p 0.1016 to 0.1917"),("(p = 0.0734)","(p = 0.0751)"),("gives p = 0.0489 with both readings in one seed","gives p = 0.0523 with (a) and 0.0489 with (b) in one seed"),("0.0032 to 0.2825","0.0033 to 0.2825")],
'fig4-val-fp-dmn-not-significant':NB[67],
'fig4-topography':NB[70][:3]+[(", and with (a) also when sch_002 is left out, while",", while")],
'fig5-da-variability-panss-positive':NB[76]}
for c,ps in R.items(): O[c]['notes']=app(O[c]['notes'],ps,c)
M={'methods-rejected-components':[18.79,19.61,17.93],'fig1-representative-slopes':[.747,1.502,.406,2.531,.706,1.692,.333,2.173],'fig4-da-variability-reduced':[.13,.1005],'fig4-vn-tendency':[.1368,.1067],'fig4-val-fp-dmn-not-significant':[.1178,.0904,.1383,.1188,.1481,.1338],'fig5-da-variability-panss-positive':-.2427}
for c,v in M.items(): O[c]['measured']=v
v2=d['verifications'][1]; v2['reviewed']+=" The revision re-ran the notebooks on another processor, which moved last digits of the ICA results and no outcome, so numbers quoted in the reasons can differ slightly from the current ones."
for r in v2['results']:
    if r['claim']=='fig4-topography': r['response']="No change of outcome. In the re-run the left frontal part no longer appears with (a) when sch_002 is left out, and the text is corrected."
yaml.safe_dump(d,open(P,'w'),sort_keys=False,width=115,allow_unicode=True)
print('MISSES',miss)
E
cp attempts/racz-2025-01.yaml $TMPDIR/rec.bak; python $TMPDIR/fix.py
grep -n "ICA from (a), filter gain removed  *pattern\|ICA from (b), filter gain removed  *pattern\|own ICA  *pattern" $TMPDIR/reproduce_racz_2025.new.txt | cut -c1-420
awk '/claim:fig3-bimodality-topography/{f=1} f' $TMPDIR/reproduce_racz_2025.new.txt | grep "^raw, filter (a)  \|own ICA  \|gain removed  " | head -5 | cut -c1-330
grep -n "0\.0442\|0\.0489\|0\.0865\|0\.0885\|0\.0260\|0\.0295\|0\.0288\|0\.0957" attempts/racz-2025-01.yaml entries/racz-2025/README.md
python - <<'E'
import json
for n in('reproduce_racz_2025','preprocessing_controls'):
    for i,c in enumerate(json.load(open(f'entries/racz-2025/{n}.ipynb'))['cells']):
        t=''.join(c['source'])
        if c['cell_type']=='markdown':
            for k in('0.0442','0.0489','0.0865','0.0885','0.0260','0.0295','0.0288','0.0957'):
                if k in t: print(n,i,k)
E
python tools/entry.py check entries/racz-2025 | tail -4; date -u
```

```
Sun Dec 27 22:03:26 UTC 2026
[NbConvertApp] Converting notebook ica_learning_rate.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 38209 bytes to executed/racz-2025/ica_learning_rate.ipynb

real	32m26.907s
user	122m21.232s
sys	0m12.484s
Sun Dec 27 22:35:53 UTC 2026
```

```
cp: cannot stat 'attempts/racz-2025-01.yaml': No such file or directory
Traceback (most recent call last):
  File "/tmp/claude-1001/fix.py", line 22, in <module>
    f=f'entries/racz-2025/{n}.ipynb'; nb=json.load(open(f))
                                                   ~~~~^^^
FileNotFoundError: [Errno 2] No such file or directory: 'entries/racz-2025/reproduce_racz_2025.ipynb'
863:raw, authors' filter, own ICA          pattern holds: False slopes within 10%: 1 of 8 | HC F5 lo 1.511 hi 0.997 (adj. p 0.9835) | HC P3 lo 1.286 hi 1.232 (adj. p 0.9835) | SZ F5 lo 1.303 hi 1.021 (adj. p 0.8125) | SZ P3 lo 1.215 hi 1.240 (adj. p 0.6969)
864:ICA from (a), filter gain removed      pattern holds: True  slopes within 10%: 3 of 8 | HC F5 lo 1.193 hi 1.306 (adj. p 0.0877) | HC P3 lo 0.807 hi 2.288 (adj. p 0.0004) | SZ F5 lo 1.153 hi 1.460 (adj. p 0.2018) | SZ P3 lo 0.739 hi 1.920 (adj. p 0.0009)
867:ICA from (b), filter gain removed      pattern holds: True  slopes within 10%: 3 of 8 | HC F5 lo 1.248 hi 1.321 (adj. p 0.0941) | HC P3 lo 0.807 hi 2.251 (adj. p 0.0016) | SZ F5 lo 1.127 hi 1.506 (adj. p 0.1744) | SZ P3 lo 0.749 hi 1.890 (adj. p 0.0010)
raw, filter (a)                        not reproduced  HC significant PO 1.00 C 1.00 TF 1.00/1.00, difference PO 1.36 C 1.33 TF 1.11/1.16 | SZ significant PO 1.00 C 1.00 TF 1.00/1.00, difference PO 1.30 C 1.20 TF 0.97/1.03
raw, authors' filter, own ICA          not reproduced  HC significant PO 0.00 C 0.00 TF 0.00/0.00, difference PO 0.06 C -0.01 TF -0.08/-0.08 | SZ significant PO 0.00 C 0.00 TF 0.00/0.00, difference PO 0.09 C -0.07 TF -0.12/-0.11
ICA from (a), filter gain removed      reproduced      HC significant PO 1.00 C 0.93 TF 0.62/0.64, difference PO 0.62 C 0.57 TF 0.38/0.42 | SZ significant PO 0.95 C 0.93 TF 0.44/0.55, difference PO 0.56 C 0.46 TF 0.25/0.31
ICA from (b), filter gain removed      reproduced      HC significant PO 0.95 C 0.93 TF 0.62/0.64, difference PO 0.63 C 0.57 TF 0.33/0.37 | SZ significant PO 1.00 C 0.8
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cp attempts/racz-2025-01.yaml $TMPDIR/rec.bak
sed -i 's/^43:\[/46:[("0.088 and 0.183","0.088 and 0.202")],\n43:[/' $TMPDIR/fix.py
python $TMPDIR/fix.py
sed -i 's/runtime_minutes: 50/runtime_minutes: 62/; s/runtime_minutes: 32/runtime_minutes: 42/; s/runtime_minutes: 35/runtime_minutes: 32/' entries/racz-2025/entry.yaml
python - <<'E'
p='entries/racz-2025/README.md'; s=open(p).read()
for a,b in (("It takes about 50 minutes, most","It took 49 and 62 minutes in two runs, most"),("It takes about 32 minutes.\n","It took 32 and 42 minutes in two runs.\n"),("It takes about\n  35 minutes.","It takes about\n  32 minutes.")):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
E
grep -n "0\.0442\|0\.0865\|0\.0885\|0\.0260\|0\.0295\|0\.0288\|0\.0957\|0\.0979" attempts/racz-2025-01.yaml
python - <<'E'
import json,os
for n in('reproduce_racz_2025','preprocessing_controls'):
    for i,c in enumerate(json.load(open(f'entries/racz-2025/{n}.ipynb'))['cells']):
        t=''.join(c['source'])
        if c['cell_type']=='markdown':
            for k in('0.0442','0.0865','0.0885','0.0260','0.0295','0.0288','0.0957','0.0979','0.0032'):
                if k in t: print('STALE',n,i,k)
nb=json.load(open('executed/racz-2025/ica_learning_rate.ipynb'))
for c in nb['cells']:
    for o in c.get('outputs',[]): print((''.join(o.get('text',[]))+(o.get('evalue') or ''))[:9000])
E
python tools/entry.py check entries/racz-2025 | tail -4; date -u
```

```
MISSES []
299:    and 0.0914). The outcome depends on the ICA seed. The unadjusted p is 0.0242, 0.0680, 0.0957, 0.0371 and 0.0476 over
379:      is seed sensitive. Over the five seeds of (a) the unadjusted p is 0.0258, 0.0659, 0.0347, 0.0957 and 0.0796. The
Participants: 30 SZ and 31 HC (paper: 30 and 31); channels analyzed: 55; epoch lengths (s): [30]
Starting learning rate: 0.001 here, 0.00016 in the other two notebooks

10 of 61 participants after 6.3 min

20 of 61 participants after 10.8 min

30 of 61 participants after 16.4 min

40 of 61 participants after 21.9 min

50 of 61 participants after 26.8 min

60 of 61 participants after 31.9 min

analyzed 61 participants, 32.3 min since the start

[... 108 more lines not kept]
```

**Agent**

The third notebook's output matches the text I wrote for it, number for number. One last look at the finished text and the record's structure.

**Agent calls Bash**

```bash
date -u; python - <<'E'
import yaml,json,re
d=yaml.safe_load(open('attempts/racz-2025-01.yaml'))
for o in d['outcomes']: print(o['claim'],o['outcome'],'->',(o.get('proposed') or {}).get('outcome'))
for v in d['verifications']: print(len(v['results']),v.get('findings') and len(v['findings']))
out={}
for n in('reproduce_racz_2025','preprocessing_controls','ica_learning_rate'):
    nb=json.load(open(f'entries/racz-2025/{n}.ipynb')); ex=json.load(open(f'executed/racz-2025/{n}.ipynb'))
    code=lambda b:[''.join(c['source']) for c in b['cells'] if c['cell_type']=='code']
    print(n,'code equals executed',code(nb)==code(ex),'outputs in entry',sum(len(c.get('outputs',[])) for c in nb['cells']))
    txt=' '.join(''.join(o.get('text',[])) for c in ex['cells'] for o in c.get('outputs',[])); out[n]=txt
al=' '.join(out.values())
nb=json.load(open('entries/racz-2025/reproduce_racz_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    t=''.join(c['source'])
    if c['cell_type']=='markdown' and i>28:
        m=[x for x in re.findall(r'0\.\d{4}',t) if x not in al]
        if m: print('not printed',i,m)
for o in d['outcomes']:
    m=[x for x in re.findall(r'0\.\d{4}',o['notes']+str(o.get('proposed',''))) if x not in al]
    if m: print('not printed',o['claim'],m)
for f in ('entries/racz-2025/README.md','attempts/racz-2025-01.yaml','entries/racz-2025/ei_slopes.py'): 
    s=open(f).read(); print(f,'—' in s, len(re.findall(r'\brather\b',s)))
E
sed -n 30,62p entries/racz-2025/README.md; git status --short | grep -v '^??'; git status --short entries attempts questions; python tools/entry.py check entries/racz-2025 | tail -2
```

```
Sun Dec 27 22:36:38 UTC 2026
table1-groups-matched reproduced -> None
table1-clinical-characteristics reproduced -> None
methods-rejected-components partially_reproduced -> None
fig1-representative-slopes not_reproduced -> None
fig3-bimodality-hc not_reproduced -> None
fig3-bimodality-sz not_reproduced -> None
fig3-bimodality-topography not_reproduced -> None
mean-slopes-no-group-difference reproduced -> None
broadband-no-group-difference reproduced -> None
fig4-da-variability-reduced partially_reproduced -> not_reproduced
fig4-vn-tendency reproduced -> partially_reproduced
fig4-sm-tendency not_reproduced -> None
fig4-val-fp-dmn-not-significant partially_reproduced -> None
fig4-topography partially_reproduced -> None
figs1-low-range-variability-no-difference reproduced -> None
fig5-da-variability-panss-positive not_reproduced -> None
16 None
16 1
reproduce_racz_2025 code equals executed True outputs in entry 0
[... 50 more lines not kept]
```

**Agent**

The round-2 revision is written and every point in the report is answered. However, `python tools/entry.py all entries/racz-2025` did not complete, and I found an error in my own ICA that leads me to propose two outcome changes. `entry.py check` gives 0 errors.

## Outcomes
All 16 verified outcomes are unchanged in the record.

While following up the verifier's point about the ports, I found that my ICA starts from a learning rate of 0.00016. The authors' template script calls EEGLAB's `pop_runica`, which passes 0.001. I kept the reviewed analysis and added `ica_learning_rate.ipynb`, which repeats the 14 claims that depend on the ICA with 0.001. Two outcomes differ and are under `proposed` for a third round:

| Claim | Recorded | Proposed | Why |
|---|---|---|---|
| `fig4-da-variability-reduced` | partially reproduced | not reproduced | unadjusted p is 0.0821 with filter (a) and 0.0541 with (b) |
| `fig4-vn-tendency` | reproduced | partially reproduced | with filter (a) the HC mean is 0.1436, just over the 0.1429 limit; filter (b) still gives reproduced |

`fig4-val-fp-dmn-not-significant` stays partially reproduced only if DMN is judged by its mean, as the paper reports it. By medians it would be not reproduced; the notes say so.

## Corrected or added
- **Components removed:** the 0.822 agreement with nothing removed now stands beside the 0.490. On components found in the authors' cleaned epochs, my port of MARA rejects 11%, which speaks against a gross error in that port.
- **SM explanation:** the claim that the difference "lies in the components removed" is gone, and the cause is stated as unsettled.
- **Duplicate recording:** I left out each patient in turn. The count of 29 bimodal channels also appears without three unrelated patients, so the "counted twice" explanation was wrong and is corrected.
- **Critical finding 1:** the rating stays, and it now says "at least one participant" and cites the second cell.
- **Smaller points:** the README's condition on the filter's gain, the marking of assumed claims, the "printed digits" wording, the DA note and the round-1 reasons are all fixed.

## Not done, and why
- **Full run:** `entry.py all` was cut off at the two-hour command limit after the first two notebooks. I ran the third separately with the same command and environment. There is therefore no clean-run stamp.
- **Runtime:** the main notebook took 62 minutes this time, over the 60-minute limit (49 minutes in the previous run).
- **Executed copies:** the re-run moved some last digits but no outcome. I corrected the text of the first two notebooks afterwards, so their executed copies have the right outputs but older wording. The code is identical.
- **MATLAB comparison:** the ports still could not be compared with EEGLAB and MARA in MATLAB.
- **Reader questions:** none added, as the verifier found no misreading in the claims file.

`ica_learning_rate.ipynb` is a new, untracked file, so the workflow's commit must include it. The changes under `tools/` were there before I started.

## End of run

52 turns, 273 minutes, $8.51 at API prices, result: success.
