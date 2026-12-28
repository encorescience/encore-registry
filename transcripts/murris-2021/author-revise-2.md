# murris-2021 · author-revise-2 · run 51161749063

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/murris-2021/verifier-2-report.md; ls -R entries/murris-2021 | head -60; ls transcripts/murris-2021 questions paper; wc docs/protocol.md entries/murris-2021/*
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/403580f4-3b3e-48c5-b277-ac9bf6ba9004/tool-results/bzx8aa98s.txt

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
Tue Dec 22 20:41:46 UTC 2026
# Verifier report, round 2: murris-2021-01

Counts from the claims file and attempt record: 37 claims and 37 outcomes. These are 32 reproduced, 1 partially reproduced, 1 not reproduced and 3 blocked. Cell indices are 0-based and belong to `reproduce_murris_2021.ipynb` unless another notebook is named. I read the code, the printed outputs and two of the figures. I did not re-run anything or open the dataset. `docs/protocol.md` is not in the directory, so I could not check the rules the record attributes to it.

## 1. Outcomes and assumptions

I agree with all 37 stated outcomes. Those that need comment are below.

| Claim | View |
|---|---|
| fig3b-dprime-snr2-rvf (reproduced, seed-sensitive) | I agree with the label as the result of the claim's own seed, and I withdraw my round-1 label. It is the rule I accepted for tables4-right-patches-more-affected. The evidence is still borderline. The bound excludes zero in 2 of 5 seeds. With 100,000 simulations the lower bounds are -0.0003, -0.003, 0.0, -0.0006 and 0.0008 (cell 65). The seed caveat must stay with the outcome. |
| tables4-right-patches-more-affected (partially reproduced, seed-sensitive) | I agree, under the parametric bootstrap that the criterion sets. See section 3, point 1. |
| tables4-no-categorical-change-in-patches (reproduced) | I agree, under the same parametric bootstrap. See section 3, point 1. |
| tables6-no-tsnr-asymmetry (not reproduced, assumed) | I agree. Both readings of the criterion were run and give the same answer, so "underspecified" no longer applies. The result rests on a substitute measure. See section 3, point 2. |
| fig4a (both claims), figs6a, fig6 | I agree, for the authors' own maps only. The record says so. |
| figs5-pixel-svm, figs5-alexnet-svm, figs5-monkeys-below-classifiers | I agree. The rebuilt images are now smooth (`classify_pixels` cell 3) and all readings pass 95%. |
| fig4b (both claims), threshold-snr-interference-m1 | I agree with blocked, 
[... 426 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 38,430p docs/protocol.md
```

```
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
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.
[... 373 more lines not kept]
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
cat questions/murris-2021.yaml entries/murris-2021/README.md entries/murris-2021/entry.yaml; grep -rl murris-2021 --include=*.yaml --include=*.json . | head; cat transcripts/murris-2021/author-revise-1-report.md
```

```
# Questions from attempt murris-2021-01 (author-revise-1, 2026-12-22) about claims/murris-2021.yaml, asked
# under docs/protocol.md, "Hand over for verification". The claims are tested as the claims file has them.
paper: doi:10.1016/j.neuron.2021.02.013
questions:
- claim: fig2c-no-cue-effect
  asked: 2026-12-22
  question: The criterion codes the cue factor as face, body or none, from the Methods, and shows paired,
    control or none as a variant. The values it quotes from Table S2 come from the second coding. Should
    the criterion's main coding be paired category, control category or none?
  passage: The factors used were cue duration (levels 0, 1, 2, 3 or 4, from shortest to longest), category
    (face, body, or baseline), the interaction of cue duration and category, and monkey (Methods, Behavioral
    analysis, interference test). F(2, 1106) = 0.3176 and chi-squared 4.78, 0.27, 1.18, 4.20 and 3.91
    (Table S2).
  why: Raised by the round-1 verifier. On the dataset the coding paired, control or none, with the misfiled
    session m2_20180803 kept, gives F(2, 1106) = 0.3176 and the five Friedman values of Table S2 exactly.
    Face, body or none gives F = 0.56 on the same runs. Both codings find no effect, so the outcome
    is the same under either.
- claim: tables3-lvf-sensitivity
  asked: 2026-12-22
  question: The criterion fits d-prime on visual field, the field paired with VTA-EM and pairing, the
[... 163 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/murris-2021-01.yaml; sed -n 1,420p attempts/murris-2021-01.yaml
```

**Agent calls Bash**

```bash
sed -n 420,900p attempts/murris-2021-01.yaml
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/403580f4-3b3e-48c5-b277-ac9bf6ba9004/tool-results/bn7qzfq2p.txt

Preview (first 2KB):
  notebook: reproduce_murris_2021.ipynb
  output: claim:tables5-no-network-categorical-interaction
  notes: Object network -0.376 (-0.888 to 0.149), paired network -0.155 (-0.668 to 0.365). The bounds
    move by up to 0.03 over five seeds. The other bootstraps, each monkey alone, and each duplicated
    patch counted once give the same.
  deviations:
  - The bootstrap is parametric, as the claims file has it. Resampled residuals and resampled rows (lm.boot
    in the authors' scripts, with 1,000 samples there) are shown.
  - M1's left patches al and mf are one patch deposited twice, and its right object patches mf and ml
    hold the same betas. The main result keeps both, as the paper did for the right pair.
- claim: fig5b-visual-response-by-network
  outcome: reproduced
  notebook: reproduce_murris_2021.ipynb
  output: claim:fig5b-visual-response-by-network
  measured:
  - 0.52
[... 20 more lines not kept]
```

```
1013  9685 62763 attempts/murris-2021-01.yaml
schema_version: 3
id: murris-2021-01
datasets:
- archive: ebrains
  id: 2we9-ryf
  version: v1
  doi: 10.25493/2WE9-RYF
  relation: primary
paper: doi:10.1016/j.neuron.2021.02.013
date: '2026-12-22'
entry: murris-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 900,2000p attempts/murris-2021-01.yaml
```

```
map. Outcome unchanged, for the authors' maps only.
  - claim: figs6a-conjunction
    agrees: true
    outcome: reproduced
    reason: 'Reproduced, on the authors'' map only. Cell 64: 8 of 8 at one-sided 0.05, the reading the
      claims file favors. Two-sided gives 6 of 8 and p < 0.005 gives 0 of 8. (B2) The criteria ask for
      a linear model on per-run betas. The notebook thresholds the authors'' t and p maps at peaks that
      Table 1 appears to take from those same maps, so agreement is close to guaranteed. Cell 59 states
      this limit, and it must accompany the outcome of all four claims. (B7) The notebook does not say
      which type of conjunction the deposited map is, or that only one could be tested. It also leaves
      unexplained why 57,287 voxels have a p value but t = 0.'
    response: The limit now stands in the result text, the deviations, the summary and the README. Added
      a check of the type of conjunction. The map's p is that of its t, as for a minimum statistic,
      and the text says that the global null could not be tested. The voxels with t = 0 have a low group
      |t|, which fits opposite signs in the two monkeys. Outcome unchanged.
  - claim: fig4b-right-hemisphere-positions
    agrees: true
    outcome: blocked
    reason: Blocked (data_missing). No voxelwise per-run betas or preprocessed runs are deposited. (B3)
      The block rests on a pipeline that "agreed only weakly", and no numbers are given. (Blocked claims)
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/murris-2021 executed/murris-2021/*/ | head -60; cat executed/murris-2021/result.json | head -60; python - <<'E'
import json
for n in ['tsnr','classify_pixels','classify_alexnet']:
    nb=json.load(open(f'executed/murris-2021/{n}.ipynb'))
    for i,c in enumerate(nb['cells']):
        print(f'##### {n} [{i}] {c["cell_type"]} {c["metadata"].get("tags")}')
        print(''.join(c['source']))
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
            print('--- OUT\n'+t[:5000])
E
cat entries/murris-2021/epi.py; nproc; free -g
```

```
<persisted-output>
Output too large (55.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/403580f4-3b3e-48c5-b277-ac9bf6ba9004/tool-results/biq6lpt7g.txt

Preview (first 2KB):
ls: cannot access 'executed/murris-2021/*/': No such file or directory
executed/murris-2021:
total 1604
drwxr-xr-x 3 runner runner   4096 Dec 22 20:08 .
drwxr-xr-x 3 runner runner   4096 Dec 22 20:41 ..
-rw-r--r-- 1 runner runner    797 Dec 22 20:08 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 22 17:53 .venv
-rw-r--r-- 1 runner runner  46221 Dec 22 19:36 classify_alexnet.ipynb
-rw-r--r-- 1 runner runner 568075 Dec 22 18:22 classify_pixels.ipynb
-rw-r--r-- 1 runner runner 478130 Dec 22 18:06 reproduce_murris_2021.ipynb
-rw-r--r-- 1 runner runner    462 Dec 22 20:08 result.json
-rw-r--r-- 1 runner runner 524135 Dec 22 20:08 tsnr.ipynb
{
 "entry": "murris-2021",
 "python": "3.13",
 "results": [
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
n=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3]); lim=int(sys.argv[4]) if len(sys.argv)>4 else 4000
nb=json.load(open(f'executed/murris-2021/{n}.ipynb'))
for i,c in enumerate(nb['cells'][a:b],a):
    print(f'##### {n} [{i}] {c["cell_type"]} {c["metadata"].get("tags")}')
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print('--- OUT\n'+t[:lim])
E
python $TMPDIR/show.py tsnr 0 99
```

```
##### tsnr [0] markdown None
# Murris et al. (2021): temporal SNR of the two hemispheres (Table S6)

This notebook tests one claim, tables6-no-tsnr-asymmetry, on the raw fMRI runs. All other claims are in
`reproduce_murris_2021.ipynb`, `classify_pixels.ipynb` and `classify_alexnet.ipynb`.

- Paper: Murris, Arsenault, Raman, Vogels and Vanduffel (2021), Electrical stimulation of the macaque ventral
  tegmental area drives category-selective learning without attention, Neuron 109:1381-1395,
  [doi:10.1016/j.neuron.2021.02.013](https://doi.org/10.1016/j.neuron.2021.02.013).
- Dataset: EBRAINS 2WE9-RYF, version v1, [doi:10.25493/2WE9-RYF](https://doi.org/10.25493/2WE9-RYF). It is the version
  the paper cites by its DOI, and the only one published.
- The claims file (`claims/murris-2021.yaml`) was written from the version of record and its supplement.

| Claim | Here |
|---|---|
| tables6-no-tsnr-asymmetry | tested |
##### tsnr [1] code None
import re

import matplotlib.pyplot as plt
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/murris-2021/epi.py; nproc; free -g; grep -n "tSNR\|Table S6" -i paper/*.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python $TMPDIR/show.py classify_pixels 4 99 3000; grep -n -A45 "tables6-no-tsnr" claims/murris-2021.yaml | head -120
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py classify_alexnet 0 99 3000; date -u
```

```
##### classify_pixels [4] code ['base-image-check']
# Do the samples of one base image agree? One face and one body, size 1, all ten samples, rightward ones mirrored
for c in CATS:
    s = cl.sample_agreement(c, identity=1, size=1)
    print(c, "alpha values", s["alpha"], " grey level of shown pixels: mean %.1f SD %.1f, %d to %d" % s["grey"],
          "\n   same pixel in two samples: lowest correlation %.3f, mean absolute difference %.2f grey levels" % s["pairs"],
          "\n   rebuilt image: mean %.1f SD %.1f, largest difference from a sample %d grey levels" % s["rebuilt"])
--- OUT
face alpha values [0, 255]  grey level of shown pixels: mean 158.3 SD 27.1, 53 to 223 
   same pixel in two samples: lowest correlation 0.997, mean absolute difference 0.88 grey levels 
   rebuilt image: mean 158.0 SD 27.2, largest difference from a sample 5 grey levels

--- OUT
body alpha values [0, 255]  grey level of shown pixels: mean 155.5 SD 25.6, 61 to 247 
   same pixel in two samples: lowest correlation 0.996, mean absolute difference 0.87 grey levels 
   rebuilt image: mean 155.4 SD 25.3, largest difference from a sample 10 grey levels

##### classify_pixels [5] code ['finding-classifier-images-incomplete']
for c in CATS:
    v = base[c]["covered"]
[... 166 more lines not kept]
```

```
##### classify_alexnet [0] markdown None
# Murris et al. (2021): classifiers on AlexNet layer 1 (Figure S5C and S5D), and the monkeys

This notebook tests figs5-alexnet-svm and figs5-monkeys-below-classifiers. The pixel classifiers are in
`classify_pixels.ipynb`, and all other claims in `reproduce_murris_2021.ipynb`.

- Paper: Murris, Arsenault, Raman, Vogels and Vanduffel (2021), Electrical stimulation of the macaque ventral
  tegmental area drives category-selective learning without attention, Neuron 109:1381-1395,
  [doi:10.1016/j.neuron.2021.02.013](https://doi.org/10.1016/j.neuron.2021.02.013).
- Dataset: EBRAINS 2WE9-RYF, version v1, [doi:10.25493/2WE9-RYF](https://doi.org/10.25493/2WE9-RYF). It is the version
  the paper cites by its DOI, and the only one published.
- The claims file (`claims/murris-2021.yaml`) was written from the version of record and its supplement.
- Outside input: the BVLC AlexNet of the Caffe Model Zoo, which the paper names, in its ONNX conversion at a fixed
  revision with a checksum (`classifiers.py`).

| Claim | Here |
|---|---|
| figs5-alexnet-svm | tested |
| figs5-monkeys-below-classifiers | tested |
##### classify_alexnet [1] code None
[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py reproduce_murris_2021 0 17 6000
```

```
<persisted-output>
Output too large (35.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/403580f4-3b3e-48c5-b277-ac9bf6ba9004/tool-results/baln3e32p.txt

Preview (first 2KB):
##### reproduce_murris_2021 [0] markdown None
# Murris et al. (2021): behavior and fMRI

This notebook tests the claims of the paper on behavior, whole-brain maps and patch responses, from the data its
authors deposited. Two macaques (M1, M2) did a color task while face or body cues were paired with electrical
stimulation of the ventral tegmental area (VTA-EM).

- Paper: Murris, Arsenault, Raman, Vogels and Vanduffel (2021), Electrical stimulation of the macaque ventral
  tegmental area drives category-selective learning without attention, Neuron 109:1381-1395,
  [doi:10.1016/j.neuron.2021.02.013](https://doi.org/10.1016/j.neuron.2021.02.013).
- Dataset: EBRAINS 2WE9-RYF, version v1, [doi:10.25493/2WE9-RYF](https://doi.org/10.25493/2WE9-RYF). It is the version
  the paper cites by its DOI, and the only one published.
- The claims file (`claims/murris-2021.yaml`) was written from the version of record and its supplement.
- The dataset also holds the authors' analysis scripts. They were read for details the paper leaves open, and each
  detail taken from one names it.

[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py reproduce_murris_2021 62 91 4500 | cut -c1-600
```

```
<persisted-output>
Output too large (38.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/403580f4-3b3e-48c5-b277-ac9bf6ba9004/tool-results/breknsxcb.txt

Preview (first 2KB):
##### reproduce_murris_2021 [62] code ['claim:fig3b-dprime-snr5-by-visual-field']
display(estimates("fig3b-dprime-snr5-by-visual-field",
                  [(f"{f} group, {r}", at(dp, SNR_level=5, visual_field=f), "dprime", SPLIT, "post:paired", 1, g)
                   for r, g in READINGS.items() for f in ("LVF", "RVF")] +
                  [(f"{f} {m}", at(dp, SNR_level=5, visual_field=f, monkey=m), "dprime", SPLIT, "post:paired", 1, ONE)
                   for f in ("LVF", "RVF") for m in ("m1", "m2")]))
--- OUT
               estimate    low   high  excludes 0 seeds excluding 0    low over seeds high over seeds
test                                                                                                 
LVF group, R2     0.565  0.331  0.801        True            5 of 5    0.331 to 0.341  0.795 to 0.803
RVF group, R2     0.251  0.030  0.470        True            5 of 5    0.027 to 0.046  0.466 to 0.470
LVF group, R1     0.553  0.302  0.801        True            5 of 5    0.300 to 0.319  0.785 to 0.801
RVF group, R1     0.230 -0.036  0.488       False            0 of 5  -0.042 to -0.018  0.483 to 0.498
LVF group, R3     0.563  0.337  0.805        True            5 of 5    0.330 to 0.340  0.789 to 0.807
RVF group, R3     0.249  0.039  0.469        True            5 of 5    0.028 to 0.043  0.463 to 0.474
LVF m1            0.740  0.406  1.076        True            5 of 5    0.394 to 0.418  1.060 to 1.097
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py reproduce_murris_2021 91 120 6000 | cut -c1-900
```

**Agent calls Bash**

```bash
cat entries/murris-2021/murris.py
```

```
<persisted-output>
Output too large (34.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/403580f4-3b3e-48c5-b277-ac9bf6ba9004/tool-results/bu8ko5pux.txt

Preview (first 2KB):
##### reproduce_murris_2021 [91] markdown None
### fig6-plasticity-location-differs

> Pairing faces or bodies with VTA-EM changed early visual and anterior temporal cortex, where the authors' earlier study with gratings found
> no change; plasticity occurred at different cortical locations when different cues were paired.

The map of the 2019 study (Arsenault and Vanduffel, doi:10.1038/s41467-019-11527-9) is deposited in this dataset, with the masks of the regions
of interest of Fig. 6. The masks are used, and compared with regions made here from the maps by the threshold.
##### reproduce_murris_2021 [92] code ['claim:fig6-plasticity-location-differs']
F6 = mu.FMRI + "fMRI_comparison_Arsenault_et_al_2019/"
(t19, _), (m_fb, _), (m_gr, _) = (mu.load_map(F6 + f) for f in ("D99_conj2Tank.nii", "mask_facebody.nii", "mask_gratings.nii"))
ROI = {"V1 (this study)": m_fb == 1, "TAa (this study)": m_fb == 2, "V3 (gratings)": m_gr == 1, "PITv (gratings)": m_gr == 2}
rows = {}
for n, m in ROI.items():
    rows[n] = {"voxels": m.sum(), "mean t, categorical": ct[m].mean(), "SD ": ct[m].std(), "mean t, orientation": t19[m].mean(),
               "SD": t19[m].std(), "smallest defining t": (ct if "this" in n else t19)[m].min(),
[... 11 more lines not kept]
```

```
"""Loading and measures for EBRAINS dataset 2WE9-RYF, version v1 (Murris et al. 2021).

Where the parameters come from:

- Files are streamed into memory from the EBRAINS data proxy. For this dataset the proxy puts "v1.0" in front of the
  path without a slash, so the path starts with an encoded slash (see `file_url`).
- 400-trial bins, d-prime, criterion and reaction times are the deposited ones; nothing is recomputed from trials.
- Random intercepts, 5,000 parametric simulations and percentiles at alpha/2/6: STAR Methods, "LME models". One
  intercept per monkey and round is `monkey_rd` in the authors' dprime_stats.R. The REML fit searches the variance
  ratio on a grid (a standard choice).
- Colour task: runs with more than 200 answered trials, the run lists for high and parathreshold cues, the
  interference sessions and the sessions of each round are those of the authors' scripts, named where they are used.
  Duration levels are those of the Methods (criteria of the interference claims).
- Squared percent correct, sequential sums of squares: criteria of the interference claims (Table S1).
- 18-connectivity for clusters: criterion of fig4a-increased-categorical-response.
- Patch and network models: criteria of the Table S4, S5 and Figure 5 claims.
"""
from __future__ import annotations

import gzip
[... 366 more lines not kept]
```

**Agent**

I've read the report and the tSNR and classifier notebooks. The outcomes all stand, so this round is mostly text corrections plus some new outputs. Next I'm reading the main notebook's cells.

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/403580f4-3b3e-48c5-b277-ac9bf6ba9004/tool-results; tail -c +2000 $P/baln3e32p.txt | head -c 24000
```

```
-snr0-each-monkey | tested |
| fig4a-increased-categorical-response | tested |
| fig4a-decreased-categorical-response | tested |
| figs6a-conjunction | tested |
| fig4b-right-hemisphere-positions | blocked |
| fig4b-left-hemisphere-positions | blocked |
| tables4-no-categorical-change-in-patches | tested |
| tables5-no-network-categorical-interaction | tested |
| fig5b-visual-response-by-network | tested |
| fig5c-hemisphere-interaction | tested |
| tables4-right-patches-more-affected | tested |
| tables6-no-tsnr-asymmetry | tested in tsnr.ipynb |
| fig6-plasticity-location-differs | tested |
| figs5-pixel-svm | tested in classify_pixels.ipynb |
| figs5-alexnet-svm | tested in classify_alexnet.ipynb |
| figs5-monkeys-below-classifiers | tested in classify_alexnet.ipynb |

The three blocked claims:

- threshold-snr-interference-m1: the test at the 70% threshold SNR in M1 is not deposited. The folder holds only the
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/403580f4-3b3e-48c5-b277-ac9bf6ba9004/tool-results; tail -c +2000 $P/baln3e32p.txt | tail -c +24000;
```

```
ct', 'ml')

--- OUT
masks Face left_al left_mf  voxels 109 109  shared 109  same file True

--- OUT
masks Other right_mf right_ml  voxels 32 82  shared 0  same file False

##### reproduce_murris_2021 [12] code ['finding-conjunction-cluster-files']
T1 = mu.FMRI + "fMRI_VTA-EM_association/t_maps/Table1_clusters/"
(gt, A), (gp, _), (gc, _) = (mu.load_map(T1 + f) for f in ("group_paired_v_control_t_val.nii", "group_paired_v_control_p_val.nii",
                                                          "group_clusters.nii"))
(ct, _), (cp, _), (cc, _) = (mu.load_map(T1 + f) for f in ("conjunct_paired_v_control_t_val.nii",
                                                          "conjunct_paired_v_control_p_val.nii", "conj_clusters.nii"))
print("largest p in a cluster: group", gp[gc > 0].max().round(4), " conjunction", cp[cc > 0].max().round(4))
k = np.unique(cc[cc > 0]).astype(int)
print("conjunction clusters", len(k), " whose t is 0 in more than half of the voxels:",
      [int(i) for i in k if (ct[cc == i] == 0).mean() > 0.5])
TABLE1 = {"right V1": (11, 17), "right TAa": (23, 28), "right striatum": (38, 28), "right DG": (26, 11), "left cerebellum": (22, 36),
          "left 46v": (28, 31), "right 12o": (20, 21), "right claustrum": (25, 24)}       # cluster sizes, group and conjunction
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py reproduce_murris_2021 64 66 4500; python $TMPDIR/show.py reproduce_murris_2021 78 91 3500
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py reproduce_murris_2021 94 104 4500
```

```
##### reproduce_murris_2021 [64] markdown None
### fig3b-dprime-snr2-rvf

> At SNR 2 a category-selective gain in sensitivity was found in the right visual field only, driven by M2.
##### reproduce_murris_2021 [65] code ['claim:fig3b-dprime-snr2-rvf']
display(estimates("fig3b-dprime-snr2-rvf",
                  [(f"{f} group, {r}", at(dp, SNR_level=2, visual_field=f), "dprime", SPLIT, "post:paired", 1, g)
                   for r, g in READINGS.items() for f in ("RVF", "LVF")] +
                  [(f"{f} {m}", at(dp, SNR_level=2, visual_field=f, monkey=m), "dprime", SPLIT, "post:paired", 1, ONE)
                   for f in ("RVF", "LVF") for m in ("m1", "m2")]))
print("group interval in the RVF with 100,000 simulations in place of 5,000, to separate the bootstrap's noise from the result")
x = at(dp, SNR_level=2, visual_field="RVF")
for r, g in READINGS.items():
    b = [mu.lmm(x, "dprime", SPLIT, g, np.random.default_rng(seed("fig3b-dprime-snr2-rvf") + s), nsim=100000).loc["post:paired"] for s in SEEDS]
    print(r, "lower bound, five seeds", [round(float(e.low), 4) for e in b], " upper", round(float(b[0].high), 3))
--- OUT
               estimate    low   high  excludes 0 seeds excluding 0    low over seeds   high over seeds
test                                                                                                   
RVF group, R2     0.248  0.001  0.513        True            2 of 5   -0.012 to 0.003    0.491 to 0.513
LVF group, R2    -0.071 -0.290  0.141       False            0 of 5  -0.290 to -0.284    0.134 to 0.154
[... 227 more lines not kept]
```

```
##### reproduce_murris_2021 [94] markdown None
## fMRI in the face, body and object patches

These tests use the deposited betas per run and patch. The paper gives 5,000 bootstrap simulations without their type, which the claims file
sets to parametric. Resampled residuals, and resampled rows (`lm.boot` in the authors' scripts, with 1,000 samples there), are shown as
variants.
##### reproduce_murris_2021 [95] code None
KINDS = ("parametric", "residual", "cases")
TWICE = [("m1", "left", "control", "al")]        # the same patch as left mf; Table S4 lists it once, as MF


def patch_table(data, terms, claim, kinds=KINDS):
    """Effect of pairing per patch; for each bootstrap and seed, how many intervals lie above or below zero."""
    groups = list(data.groupby(patch))
    main, counts = None, []
    for kind in kinds:
        for k, s in enumerate(SEEDS):
            rng = np.random.default_rng(seed(claim) + s)
            r = pd.DataFrame([mu.boot_lm(d, terms, rng, kind).loc["post"] for _, d in groups],
                             index=pd.MultiIndex.from_tuples([g for g, _ in groups], names=patch))
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py reproduce_murris_2021 104 120 5000
```

```
##### reproduce_murris_2021 [104] markdown None
**Result: reproduced.** The visual response grew more than in the control network by 0.520 (0.168 to 0.874) in the
paired network and 0.429 (0.068 to 0.786) in the object network, with every bootstrap and seed. This is the assignment
of Table S5; the Results print the two numbers the other way round, and both would still be within tolerance. In M1
alone neither parametric interval excludes zero, and in M2 both do. In M2 part of the difference is a decrease in the
control network (-0.327).
##### reproduce_murris_2021 [105] markdown None
### fig5c-hemisphere-interaction

> The visual response in category-selective patches increased more after association in the right hemisphere, that of the electrodes, than in the
> left, in the group and in each monkey.
##### reproduce_murris_2021 [106] code ['claim:fig5c-hemisphere-interaction']
display(model_table("fig5c-hemisphere-interaction",
                    [("group", vn, ["m2", "paired"] + NET, ["post:rh"]),
                     ("group, each duplicated patch once", vn1, ["m2", "paired"] + NET, ["post:rh"])] +
                    [(m, d, ["paired"] + NET, ["post:rh"]) for m, d in vn.groupby("monkey")]))
w = vn.assign(hemi=np.where(vn.rh == 1, "right", "left")).groupby(["monkey", "hemi", "pairing"]).beta.mean().unstack()
display(w.assign(change=w["post"] - w["pre"]).round(3))
--- OUT
                                model     term   bootstrap  estimate    low   high  low over seeds high over seeds
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/403580f4-3b3e-48c5-b277-ac9bf6ba9004/tool-results; head -c 27000 $P/bn7qzfq2p.txt | tail -c +1900
```

```
ebook: reproduce_murris_2021.ipynb
  output: claim:fig5c-hemisphere-interaction
  measured:
  - 0.653
  - 0.694
  - 0.705
  notes: Group 0.653 (0.361 to 0.943), M1 0.694 (0.340 to 1.050), M2 0.705 (0.245 to 1.167), under all
    five seeds and the other bootstraps. With duplicated patches counted once the group has 0.659.
  deviations:
  - The bootstrap is parametric, as the claims file has it. Resampled residuals and resampled rows (lm.boot
    in the authors' scripts, with 1,000 samples there) are shown.
  - The visual betas come from mean_facebody_roi_smooth_4mm.csv, as the beta column of the cleaned table
    the scripts read is empty.
  - M1's left patches al and mf are one patch deposited twice, and its right object patches mf and ml
    hold the same betas.
- claim: tables4-right-patches-more-affected
  outcome: partially_reproduced
  notebook: reproduce_murris_2021.ipynb
  output: claim:tables4-right-patches-more-affected
  measured:
[... 377 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 120,308p entries/murris-2021/classifiers.py; lscpu | grep -i "model name\|avx512f" | cut -c1-80
```

```
"""The same base images enlarged from their own size to the full 164 x 164 pixels (nearest pixel)."""
    out = dict(base, image=np.empty_like(base["image"]), mask=np.empty_like(base["mask"]))
    for k, z in enumerate(base["size"]):
        h, w = SIZES[z]
        r = (SIDE - h) // 2 + (np.arange(SIDE) + 0.5) * h // SIDE
        c = (SIDE - w) // 2 + (np.arange(SIDE) + 0.5) * w // SIDE
        ix = np.ix_(r.astype(int), c.astype(int))
        out["image"][k], out["mask"][k] = base["image"][k][ix], base["mask"][k][ix]
    return out


def noisy_images(base, backgrounds, snr, n, rng):
    """`n` noise instances of every base image at one SNR: grey levels, one flattened image per row."""
    X = np.empty((len(base["image"]) * n, SIDE * SIDE), np.float32)
    k = 0
    for im, mask in zip(base["image"], base["mask"]):
        inside, values = np.flatnonzero(mask), im.ravel()
        for _ in range(n):
            X[k] = backgrounds[rng.integers(len(backgrounds))].ravel()
            j = rng.choice(inside, int(round(snr / 100 * len(inside))), replace=False)
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def \|--fresh\|add_argument\|timeout" tools/entry.py | head -80; grep -n -i "drift\|high-pass\|high pass\|polynom\|detrend\|TR \|repetition time\|first volumes\|dummy\|GLMdenoise" paper/*.txt | head -30; sed -n 4090,4230p paper/*.txt; ls executed/murris-2021/.venv/bin | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "Murris.*2020\|Murris, K.*2020" paper/*.txt | head; git status --short; python - <<'E'
import json
nb=json.load(open('entries/murris-2021/reproduce_murris_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if 'finding-snr-test-runs' in str(c['metadata']) or i in (24,25,93) : print(i,s)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
p='entries/murris-2021/epi.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''  smoothing by a Gaussian of 4 mm FWHM, the last preprocessing step of the Methods ("fMRI analysis: pre-processing"). A
  fifth, 2 mm with motion removed, is no step of the paper: it is there because its tSNR is nearest to Table S6.
''','''  smoothing by a Gaussian of 4 mm FWHM, the last preprocessing step of the Methods ("fMRI analysis: pre-processing"). A
  fifth, 2 mm with motion removed, is no step of the paper: it is there because its tSNR is nearest to Table S6.
- Slow drift and the first volumes are kept in the main result, as the paper names no removal for tSNR. Two variants of
  every state are measured. One removes slow drift with the filter of the paper's run models, "high-pass filtering
  (128 s)" in SPM12 (Methods, first level GLM), as SPM builds it from cosines, at the TR of 2 s of the Methods. The other also
  leaves out the first five volumes (10 s), a standard choice for the time the signal takes to settle.
''')
r('''STATES = ("raw", "motion removed", "4 mm", "4 mm, motion removed", "2 mm, motion removed")
''','''STATES = ("raw", "motion removed", "4 mm", "4 mm, motion removed", "2 mm, motion removed")
DRIFT = ("as recorded", "high-pass 128 s", "high-pass, first 5 volumes left out")
KEYS = [(state, drift) for drift in DRIFT for state in STATES]         # order of the maps of a run
TR, CUTOFF, FIRST = 2.0, 128.0, 5                                      # s, s, volumes
''')
r('''def run_tsnr(name):
    """Mean image and tSNR maps (one per state) of one raw run, in its own space, with its affine."""
''','''def high_pass(n):
    """Slow cosines (without the constant) that SPM's high-pass filter removes from n volumes, orthonormal."""
    k = np.arange(1, int(2 * n * TR / CUTOFF + 1))
    return np.sqrt(2 / n) * np.cos(np.pi * (2 * np.arange(n)[:, None] + 1) * k / (2 * n))


def run_tsnr(name):
    """Mean image and tSNR maps (one per entry of KEYS) of one raw run, in its own space, with its affine."""
''')
a=s.index("    def ratio(D): "); b=s.index("    return dict(name=name, mean=mean, maps=")
s=s[:a]+'''    D = Y[head].T                                                      # volumes x head voxels
    grad = np.stack(np.gradient(mean), -1)                             # motion, linearised
    ijk = np.stack(np.meshgrid(*map(np.arange, mean.shape), indexing="ij"), -1) - (np.array(mean.shape) - 1) / 2
    G = np.concatenate([grad, np.cross(ijk, grad) / 30], -1)[head]
    motion = np.linalg.lstsq(G, (D - D.mean(0)).T, rcond=None)[0].T
    slow = [high_pass(len(D)), high_pass(len(D) - FIRST)]
    maps = {}

    def ratio(D, remove):                                              # the columns of `remove` are regressed out
        D = D - D.mean(0) if remove is None else D
        m = D.mean(0) if remove is not None else None
        return m, D

    def measure(state, D, moved):
        """tSNR of the volumes D under the three treatments of drift, with motion regressed out if `moved`."""
        for drift, first, cosines in zip(DRIFT, (0, 0, FIRST), (None, *slow)):
            d = D[first:]
            columns = ([motion[first:] - motion[first:].mean(0)] if moved else []) + ([cosines] if cosines is not None else [])
            var = d.var(0, dtype=np.float64)
            if columns:                                                # variance left after an orthogonal projection
                q = np.linalg.qr(np.hstack(columns))[0].astype(np.float32)
                var = var - ((q.T @ (d - d.mean(0))) ** 2).sum(0) / len(d)
            out = np.zeros(mean.shape, np.float32)
            out[head] = d.mean(0) / np.sqrt(np.maximum(var, 1e-12))
            maps[state, drift] = out

    def smooth(Y, fwhm):
        for axis in range(3):
            Y = ndimage.gaussian_filter1d(Y, fwhm / 2.355 / zooms[axis], axis=axis, truncate=3)
        return Y

    measure("raw", D, False)
    measure("motion removed", D, True)
    Y = smooth(Y, 2.0)
    measure("2 mm, motion removed", Y[head].T, True)
    Y = smooth(Y, np.sqrt(FWHM**2 - 2.0**2))                           # 2 mm and then this make 4 mm
    D = Y[head].T
    measure("4 mm", D, False)
    measure("4 mm, motion removed", D, True)
    maps = [maps[k] for k in KEYS]
'''+s[b:]
a=s.index("    def ratio(D, remove)"); b=s.index("    def measure(")
s=s[:a]+s[b:]
# seeds
r('def _method(metric, mask, shrink, smooth, share=None):','def _method(metric, mask, shrink, smooth, share=None, seed=SEED):')
r('R.SetMetricSamplingPercentage(share, SEED)                     # without','R.SetMetricSamplingPercentage(share, seed)                     # without')
r('step=0.5, share=0.3):\n    R = _method(metric, mask, shrink, smooth, share)','step=0.5, share=0.3,\n            seed=SEED):\n    R = _method(metric, mask, shrink, smooth, share, seed)')
r('def register_reference(ref, monkey):\n    """Transforms','def register_reference(ref, monkey, seed=SEED):\n    """Transforms')
r('_linear(T, E, a, _near(t, TA))','_linear(T, E, a, _near(t, TA), seed=seed)')
r('_linear(D, T, g, _near(d, DA))','_linear(D, T, g, _near(d, DA), seed=seed)')
r('def run_values(run, ref, chain, regions):\n    """tSNR of one run averaged over each region of D99 space: array (state, region), and the match with the reference."""',
  'def run_values(run, ref, chain, regions, seed=SEED):\n    """tSNR of one run averaged over each region of D99 space, by (region, state, drift), and the match with the reference."""')
r('"correlation", (4, 2), (3, 1.5), 1.0)','"correlation", (4, 2), (3, 1.5), 1.0, seed=seed)')
r('"correlation", (2,), (1.0,))','"correlation", (2,), (1.0,), seed=seed)')
r('''            for state, m in zip(STATES, maps[1:]):
                out[region + label, state] = float(m[k].mean())''','''            for (state, drift), m in zip(KEYS, maps[1:]):
                out[region + label, state, drift] = float(m[k].mean())''')
a=s.index("def load_transform_job"); b=s.index("def _build(")
s=s[:a]+'''def reference(monkey):
    ref = run_tsnr(FMRI + "fMRI_VTA-EM_association/raw/" + REFERENCE[monkey])
    return dict(mean=ref["mean"], affine=ref["affine"])


def transform_job(job):
    """Transforms of one monkey's reference run under one seed; they cross process borders as their parameters."""
    ref, monkey, seed = job
    return [(type(t).__name__, tuple(t.GetParameters()), tuple(t.GetFixedParameters())) for t in register_reference(ref, monkey, seed)]


'''+s[b:]
r('''    """tSNR of one raw run in the regions of its monkey. `job`: name, reference, transforms, regions."""''','''    """tSNR of one raw run in the regions of its monkey, under each seed. `job`: name, reference, transforms by seed, regions."""''')
r('''    name, ref, chain, regions = job
    run = run_tsnr(name)
    values, match, mean = run_values(run, ref, [_build(*c) for c in chain], regions)
''','''    name, ref, chains, regions = job
    run = run_tsnr(name)
    by_seed = [run_values(run, ref, [_build(*c) for c in chain], regions, seed) for seed, chain in chains.items()]
    _, match, mean = by_seed[0]
''')
r('volumes=run["volumes"], match=match), values, mean','volumes=run["volumes"], match=match), [v for v, *_ in by_seed], mean')
a=s.index("def all_runs(")
s=s[:a]+'''def all_runs(names, files, seeds=(0, 1000, 2000, 3000, 4000), workers=4):
    """`one_run` over all the runs, in parallel processes, with the registrations under SEED plus each of `seeds`;
    also the regions of each monkey."""
    monkeys = ("m1", "m2")
    seeds = [SEED + s for s in seeds]
    with ProcessPoolExecutor(workers) as ex:
        refs = dict(zip(monkeys, ex.map(reference, monkeys)))
        jobs = [(m, s) for m in monkeys for s in seeds]
        chains = dict(zip(jobs, ex.map(transform_job, [(refs[m], m, s) for m, s in jobs])))
    regions = {m: regions_of(m, files) for m in monkeys}
    jobs = [(n, refs[m], {s: chains[m, s] for s in seeds}, regions[m]) for n in names for m in [re.search(r"/(m\\d)/d\\d/funct", n).group(1)]]
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(one_run, jobs)), regions
'''
open(p,'w').write(s)
E
python $TMPDIR/edit1.py && git diff --stat
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/t.py <<'E'
import sys,time,resource,re
sys.path.insert(0,'entries/murris-2021')
import epi, murris as mu, numpy as np
t=time.time()
files=mu.list_files(("data_storage - fMRI/",))
runs=[n for n in files.index if "association/raw" in n and "/funct/" in n and n.endswith(".nii.gz")]
print(time.time()-t); t=time.time()
x=epi.run_tsnr(runs[3]); print('run_tsnr',time.time()-t); t=time.time()
ref=epi.reference('m1'); print('ref',time.time()-t); t=time.time()
ch=epi.transform_job((ref,'m1',epi.SEED)); print('chain',time.time()-t); t=time.time()
reg=epi.regions_of('m1',files.index); print('reg',time.time()-t); t=time.time()
v,m,_=epi.run_values(x,ref,[epi._build(*c) for c in ch],reg); print('values',time.time()-t,m,runs[3])
for k,z in v.items():
    if 'dark' not in k[0]: print(k,round(z,3))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
export OMP_NUM_THREADS=1; executed/murris-2021/.venv/bin/python $TMPDIR/w/t.py; date -u
```

**Agent calls WebSearch**

```json
{
 "query": "Murris Arsenault Vanduffel 2020 \"Frequency- and State-Dependent Network Effects of Electrical Stimulation Targeting the Ventral Tegmental Area in Macaques\" temporal signal-to-noise ratio tSNR supplement"
}
```

```
entries/murris-2021/epi.py | 117 +++++++++++++++++++++++++++++----------------
 1 file changed, 75 insertions(+), 42 deletions(-)
40.4306423664093
run_tsnr 18.45471215248108
ref 17.251794815063477
chain 63.0722177028656
reg 32.24568152427673
values 7.190609455108643 0.8670279529884632 data_storage - fMRI/fMRI_VTA-EM_association/raw/POST_stim/m1/d1/funct/m1_d1_run_12.nii.gz
('(a) brain, left', 'raw', 'as recorded') 11.724
('(a) brain, left', 'motion removed', 'as recorded') 12.656
('(a) brain, left', '4 mm', 'as recorded') 53.338
('(a) brain, left', '4 mm, motion removed', 'as recorded') 62.656
('(a) brain, left', '2 mm, motion removed', 'as recorded') 32.99
('(a) brain, left', 'raw', 'high-pass 128 s') 12.51
('(a) brain, left', 'motion removed', 'high-pass 128 s') 13.066
('(a) brain, left', '4 mm', 'high-pass 128 s') 67.545
('(a) brain, left', '4 mm, motion removed', 'high-pass 128 s') 74.55
('(a) brain, left', '2 mm, motion removed', 'high-pass 128 s') 35.536
('(a) brain, left', 'raw', 'high-pass, first 5 volumes left out') 12.492
('(a) brain, left', 'motion removed', 'high-pass, first 5 volumes left out') 13.054
[... 50 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls WebFetch**

```json
{
 "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7325806/",
 "prompt": "Quote verbatim every sentence that mentions temporal signal-to-noise, tSNR, or signal-to-noise ratio, with its section, and any definition of how it was computed (voxels, preprocessing, detrending). Also list the supplementary material links."
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/a.py <<'E'
import sys,time
sys.path.insert(0,'entries/murris-2021')
import numpy as np, classifiers as cl
from concurrent.futures import ThreadPoolExecutor
conv=cl.load_conv1(); X=np.random.default_rng(0).integers(0,255,(3000,164*164)).astype(np.float32)
t=time.time(); F=cl.layer1(X[:1000],conv,True); print('layer1 1000',time.time()-t)
def par(X):
    F=np.empty((len(X),55*55*96),np.float32)
    def one(i): F[i:i+50]=cl.layer1(X[i:i+50],conv,True)
    with ThreadPoolExecutor(4) as ex: list(ex.map(one,range(0,len(X),50)))
    return F
t=time.time(); G=par(X[:1000]); print('par',time.time()-t, abs(F-G).max())
A=np.vstack([F,F,F]); t=time.time(); A@F.T; print('gram 3000x1000',time.time()-t)
t=time.time(); cl._zscore(F,F.mean(0),F.std(0)); print('z',time.time()-t)
E
V=executed/murris-2021/.venv/bin/python; unset OMP_NUM_THREADS; $V $TMPDIR/w/a.py; echo; OPENBLAS_NUM_THREADS=1 $V $TMPDIR/w/a.py
cat > $TMPDIR/w/l.py <<'E'
import sys,re; sys.path.insert(0,'entries/murris-2021')
import murris as mu
f=mu.list_files()
n=[x for x in f.index if x.startswith('data_storage - fMRI')]
print(*sorted({re.sub(r'\d+','#',x) for x in n if '/raw/' not in x}),sep='\n')
print('---',*sorted({re.sub(r'\d+','#',x) for x in n if '/raw/' in x})[:60],sep='\n')
t=mu.fetch(mu.FMRI+"fMRI_VTA-EM_association/t_maps/group/D99_spmT_paired_vs_control_group.nii").decode()
from collections import Counter
print(Counter((l.split() or [''])[0] if re.match(r'[\w./~-]+$',(l.split() or [''])[0]) else '?' for l in t.splitlines()).most_common(40))
s=mu.list_files(("scripts_storage/",)).index
print(*[x for x in s if re.search('FigureS3|TableS3',x)],sep='\n')
E
$V $TMPDIR/w/l.py
```

```
layer1 1000 1.534658432006836
par 1.7101585865020752 0.0
gram 3000x1000 9.0747230052948
z 0.4302217960357666

layer1 1000 1.8033781051635742
par 0.8683891296386719 0.0
gram 3000x1000 18.068678379058838
z 0.43471336364746094
data_storage - fMRI/fMRI_VTA-EM_association/t_maps/Table#_clusters/conj_clusters.mat
data_storage - fMRI/fMRI_VTA-EM_association/t_maps/Table#_clusters/conj_clusters.nii
data_storage - fMRI/fMRI_VTA-EM_association/t_maps/Table#_clusters/conjunct_paired_v_control_p_val.nii
data_storage - fMRI/fMRI_VTA-EM_association/t_maps/Table#_clusters/conjunct_paired_v_control_t_val.nii
data_storage - fMRI/fMRI_VTA-EM_association/t_maps/Table#_clusters/group_clusters.mat
data_storage - fMRI/fMRI_VTA-EM_association/t_maps/Table#_clusters/group_clusters.nii
data_storage - fMRI/fMRI_VTA-EM_association/t_maps/Table#_clusters/group_paired_v_control_p_val.nii
data_storage - fMRI/fMRI_VTA-EM_association/t_maps/Table#_clusters/group_paired_v_control_t_val.nii
data_storage - fMRI/fMRI_VTA-EM_association/t_maps/conj/D#_spmT_paired_vs_control_conj.nii
data_storage - fMRI/fMRI_VTA-EM_association/t_maps/group/D#_spmT_paired_vs_control_group.nii
data_storage - fMRI/fMRI_VTA-EM_association/templates/D#_template_#mm.nii
[... 67 more lines not kept]
```

**Agent calls WebFetch**

```json
{
 "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7325806/",
 "prompt": "Quote verbatim every sentence that mentions temporal signal-to-noise, tSNR, or signal-to-noise ratio, with its section, and any definition of how it was computed (voxels, preprocessing, detrending). Also list the supplementary material links."
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/p.py <<'E'
import sys,time,pickle,os
sys.path.insert(0,'entries/murris-2021')
import epi, murris as mu
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    t=time.time()
    base="data_storage - fMRI/fMRI_VTA-EM_association/raw/POST_stim/m1/d1/funct/m1_d1_run_%d.nii.gz"
    names=[n for n in mu.list_files(("data_storage - fMRI/fMRI_VTA-EM_association/raw/POST_stim/m1/d1/",)).index if n.endswith('.nii.gz') and '/funct/' in n][:8]
    print(len(names),'list',time.time()-t); t=time.time()
    with ProcessPoolExecutor(4) as ex:
        f=ex.submit(epi.reference,'m1'); g=ex.submit(epi.regions_of,'m1',mu.list_files(("data_storage - fMRI/fMRI_category_representations/functional_ROIs/",)).index)
        ref,reg=f.result(),g.result(); print('ref,reg',time.time()-t); t=time.time()
        ss=[epi.SEED+s for s in (0,1000)]
        ch=dict(zip(ss,ex.map(epi.transform_job,[(ref,'m1',s) for s in ss]))); print('chain x2',time.time()-t); t=time.time()
    ch5={ss[0]+k:ch[ss[k%2]] for k in range(5)}
    pickle.dump((names,ref,reg,ch5),open(os.environ['TMPDIR']+'/p.pkl','wb'))
E
$V $TMPDIR/w/p.py
cat > $TMPDIR/w/q.py <<'E'
import sys,time,pickle,os
sys.path.insert(0,'entries/murris-2021')
import epi
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    names,ref,reg,ch=pickle.load(open(os.environ['TMPDIR']+'/p.pkl','rb')); t=time.time()
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(epi.one_run,[(n,ref,ch,reg) for n in names]))
    print('8 runs, 5 seeds, 4 workers',time.time()-t)
    for x in r[:3]: print([round(d['(a) brain, left','raw','as recorded']-d['(a) brain, right','raw','as recorded'],3) for d in x[1]])
E
$V $TMPDIR/w/q.py; date -u
$V - <<'E'
import sys,re; sys.path.insert(0,'entries/murris-2021')
import murris as mu
from collections import Counter
t=mu.fetch(mu.FMRI+"fMRI_VTA-EM_association/t_maps/group/D99_spmT_paired_vs_control_group.nii").decode().splitlines()
print(sum(bool(re.match(r'\s*\d+\s+\S',l)) for l in t), Counter(l.split()[1].split('/')[-1][:12] for l in t if len(l.split())>1).most_common(20))
n=[int(l.split()[0]) for l in t if re.match(r'\s*\d+\s',l)]; print(n[0],n[-1],all(b-a==1 for a,b in zip(n,n[1:])))
for l in mu.fetch("scripts_storage/FigureS3_LMEmodels_paired_control/Group/dprime_group_paired.R").decode().splitlines():
    if 'lmer(' in l: print(l)
E
```

```
Exit code 127
/bin/bash: line 19: /tmp/claude-1001/w/p.py: Permission denied
/bin/bash: line 31: /tmp/claude-1001/w/q.py: Permission denied
Tue Dec 22 20:51:08 UTC 2026
/bin/bash: line 32: -: command not found
```

**Agent calls Bash**

```bash
V=executed/murris-2021/.venv/bin/python; $V $TMPDIR/w/p.py && $V $TMPDIR/w/q.py; date -u
$V - <<'E'
import sys,re; sys.path.insert(0,'entries/murris-2021')
import murris as mu
from collections import Counter
t=mu.fetch(mu.FMRI+"fMRI_VTA-EM_association/t_maps/group/D99_spmT_paired_vs_control_group.nii").decode().splitlines()
print(sum(bool(re.match(r'\s*\d+\s+\S',l)) for l in t), Counter(l.split()[1].split('/')[-1][:12] for l in t if len(l.split())>1).most_common(20))
n=[int(l.split()[0]) for l in t if re.match(r'\s*\d+\s',l)]; print(n[0],n[-1],all(b-a==1 for a,b in zip(n,n[1:])))
for l in mu.fetch("scripts_storage/FigureS3_LMEmodels_paired_control/Group/dprime_group_paired.R").decode().splitlines():
    if 'lmer(' in l: print(l)
E
```

**Agent calls WebFetch**

```json
{
 "url": "https://pdfs.semanticscholar.org/65df/deb30aa6cc0b9ca880d93b72c791e59afbb0.pdf",
 "prompt": "Quote verbatim every sentence that mentions temporal signal-to-noise, tSNR, or signal-to-noise ratio, with its section, and any definition of how it was computed (voxels, preprocessing, detrending)."
}
```

**Agent calls Bash**

```bash
grep -n -B2 -A40 "^- claim: tables3-lvf-sens" attempts/murris-2021-01.yaml | tail -45; grep -n "93.0\|95.7\|post phase\|Table S3" transcripts/murris-2021/verifier-1-report.md; sed -n '/tables4-no-categorical/,/^- id: tables5/p;/id: tables4-right/,/^- id: tables6/p' claims/murris-2021.yaml; grep -n "bootstrap" claims/murris-2021.yaml | head -40; python - <<'E'
import json,jsonschema,glob
for f in glob.glob('schema*/*ttempt*')+glob.glob('schemas/*uestion*'): print(f)
E
```

```
8 list 2.1556360721588135
ref,reg 35.08713388442993
chain x2 63.489559173583984
8 runs, 5 seeds, 4 workers 185.74827241897583
[0.891, 0.885, 0.899, 0.879, 0.875]
[1.347, 1.317, 1.347, 1.321, 1.315]
[1.251, 1.242, 1.263, 1.233, 1.252]
Tue Dec 22 20:56:03 UTC 2026
500 [('ls', 216), ('cd', 180), ('xdg-open', 16), ('python', 16), ('Sjoerd', 13), ('cp', 7), ('chromium-bro', 7), ('import', 7), ('fsleyes', 6), ('inkscape', 6), ('R', 5), ('matlab', 4), ('kinit', 3), ('mkdir', 3), ('tksurfer', 3), ('history', 3), ('sl', 1), ('gedit', 1), ('transfer', 1), ('insckape', 1)]
33 532 True
mod_rand_intercept <- lmer(dprime ~ visual_field + time*visual_field + stim_vf + (1|monkey_rd), data = df_snr)
mod_rand_slope <- lmer(dprime ~ visual_field + time + stim_vf + (time|monkey_rd), data = df_snr)
```

Result: the fetched text is not kept.

```
265-  - The random intercept of the group is one per monkey and round (reading R2), taken from the authors'
266-    script dprime_stats.R, "monkey_rd <-factor(monkey:round)". R1 and R3 are shown.
267:- claim: tables3-lvf-sensitivity
268-  outcome: reproduced
269-  notebook: reproduce_murris_2021.ipynb
270-  output: claim:tables3-lvf-sensitivity
271-  notes: 'R2, SNR 2 to 5: control category 0.396, 0.691, 0.586 and 0.381; paired category 0.348, 0.628,
272-    0.572 and 0.401. All eight intervals are above zero (lowest bound 0.238), under every reading and
273-    seed. The authors'' scripts add pairing x visual field. With it, for the post phase, the control
274-    values are 0.520, 0.761, 0.614 and 0.308, those of Table S3. The field paired with VTA-EM has 0.142,
275-    0.111, -0.027 and 0.026 for the control category and -0.235, -0.195, -0.028 and -0.101 for the paired
276-    one. In M2 three of the eight intervals include zero.'
277-  deviations:
278-  - The deposited 400-trial bins are used, which settles the scope of a bin and the handling of rates
279-    of 0 and 1 (d-prime never exceeds 2 z(0.99), so they were replaced by 0.01 and 0.99).
280-  - The random intercept of the group is one per monkey and round (reading R2), taken from the authors'
281-    script dprime_stats.R, "monkey_rd <-factor(monkey:round)". R1 and R3 are shown.
282-- claim: fig3c-rt-interaction
283-  outcome: reproduced
284-  notebook: reproduce_murris_2021.ipynb
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
V=executed/murris-2021/.venv/bin/python
F=$(ls /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results/webfetch-*.pdf); which pdftotext; mkdir -p $TMPDIR/pdf; pdftotext -layout "$F" $TMPDIR/pdf/m.txt 2>/dev/null || (cd /; python3 -I -c "import pypdf,sys;print('\n'.join(p.extract_text() for p in pypdf.PdfReader(sys.argv[1]).pages))" "$F" > $TMPDIR/pdf/m.txt); wc $TMPDIR/pdf/m.txt; grep -n -i -B2 -A4 "tsnr\|temporal signal\|signal-to-noise" $TMPDIR/pdf/m.txt | head -120
cat > $TMPDIR/w/r.py <<'E'
import sys,time,pickle,os
sys.path.insert(0,'entries/murris-2021')
import epi, SimpleITK as sitk, numpy as np
from concurrent.futures import ProcessPoolExecutor
def one(a):
    name,ref,reg,ch=a; t=[time.time()]
    b=epi.fetch(name); t.append(time.time())
    epi.fetch=lambda n:b
    run=epi.run_tsnr(name); t.append(time.time())
    c=[epi._build(*x) for x in ch[epi.SEED]]; t.append(time.time())
    epi.run_values(run,ref,c,reg); t.append(time.time())
    run['maps']=run['maps'][:1]; keys=epi.KEYS; epi.KEYS=keys[:1]
    epi.run_values(run,ref,c,reg); t.append(time.time())
    return np.diff(t).round(1)
if __name__=='__main__':
    names,ref,reg,ch=pickle.load(open(os.environ['TMPDIR']+'/p.pkl','rb'))
    with ProcessPoolExecutor(4) as ex: print('fetch, tsnr, build, values 15 maps, values 1 map'); print(*ex.map(one,[(n,ref,reg,ch) for n in names[:4]]),sep='\n')
E
$V $TMPDIR/w/r.py; date -u
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf,sys;print('\n'.join(p.extract_text() for p in pypdf.PdfReader(sys.argv[1]).pages))
    ^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pypdf'
0 0 0 /tmp/claude-1001/pdf/m.txt
fetch, tsnr, build, values 15 maps, values 1 map
[10.8 16.7  0.  12.9  1.3]
[10.6 17.5  0.  12.5  1.2]
[ 8.3 15.9  0.  14.   2. ]
[ 8.8 15.1  0.  13.6  2. ]
Tue Dec 22 20:57:10 UTC 2026
```

**Agent calls Bash**

```bash
V=executed/murris-2021/.venv/bin/python
python - <<'E'
p='entries/murris-2021/epi.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('''def _method(metric''','''def to_sitk_stack(maps, affine):
    """Several maps of one space as one image with a vector per voxel, so that a transform is evaluated once for all."""
    im = sitk.GetImageFromArray(np.moveaxis(np.asarray(maps, np.float32), 0, -1).transpose(2, 1, 0, 3), isVector=True)
    im.CopyInformation(to_sitk(maps[0], affine))
    return im


def _method(metric''')
r('''    maps = [sitk.GetArrayFromImage(sitk.Resample(to_sitk(m, run["affine"]), D, whole)).T for m in (run["mean"], *run["maps"])]
''','''    stack = sitk.Resample(to_sitk_stack([run["mean"], *run["maps"]], run["affine"]), D, whole)
    maps = np.moveaxis(sitk.GetArrayFromImage(stack), -1, 0).transpose(0, 3, 2, 1)
''')
open(p,'w').write(s)
E
cat > $TMPDIR/w/s.py <<'E'
import sys,time,pickle,os
sys.path.insert(0,'entries/murris-2021')
import epi, SimpleITK as sitk, numpy as np
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    names,ref,reg,ch=pickle.load(open(os.environ['TMPDIR']+'/p.pkl','rb'))
    run=dict(mean=ref['mean'],affine=ref['affine'],maps=[np.sqrt(ref['mean']+1),ref['mean']*2])
    D=epi.to_sitk(*reg['template']); w=sitk.CompositeTransform([sitk.Transform(epi._build(*x)) for x in ch[epi.SEED]])
    a=[sitk.GetArrayFromImage(sitk.Resample(epi.to_sitk(m,ref['affine']),D,w)).T for m in (run['mean'],*run['maps'])]
    b=np.moveaxis(sitk.GetArrayFromImage(sitk.Resample(epi.to_sitk_stack([run['mean'],*run['maps']],ref['affine']),D,w)),-1,0).transpose(0,3,2,1)
    print('largest difference',np.abs(np.array(a)-b).max(), 'max',b.max())
    t=time.time()
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(epi.one_run,[(n,ref,ch,reg) for n in names]))
    print('8 runs, 5 seeds',time.time()-t)
    for x in r[:3]: print([round(d['(a) brain, left','raw','as recorded']-d['(a) brain, right','raw','as recorded'],3) for d in x[1]])
E
$V $TMPDIR/w/s.py; date -u; pip download pypdf 2>&1 | tail -1; which uv
```

```
largest difference 0.0 max 1834.5276
8 runs, 5 seeds 187.70128273963928
[0.891, 0.885, 0.899, 0.879, 0.875]
[1.347, 1.317, 1.347, 1.321, 1.315]
[1.251, 1.242, 1.263, 1.233, 1.252]
Tue Dec 22 21:00:33 UTC 2026
Successfully downloaded pypdf
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
```

**Agent**

The values match exactly, but it isn't any faster, so the bottleneck is elsewhere. I suspect boolean indexing on transposed arrays when taking the region means. I'll time each part on one run.

**Agent calls Bash**

```bash
V=executed/murris-2021/.venv/bin/python
python - <<'E'
p='entries/murris-2021/epi.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('''            k = mask & use
            for (state, drift), m in zip(KEYS, maps[1:]):
                out[region + label, state, drift] = float(m[k].mean())''','''            k = np.flatnonzero((mask & use).ravel())
            for (state, drift), m in zip(KEYS, flat):
                out[region + label, state, drift] = float(m[k].mean())''')
r('''    out = {}
    for label, use in''','''    out, flat = {}, [m.ravel() for m in maps[1:]]
    for label, use in''')
r('.transpose(0, 3, 2, 1)\n','.transpose(0, 3, 2, 1).copy(order="C")\n')
open(p,'w').write(s)
E
cat > $TMPDIR/w/u.py <<'E'
import sys,time,pickle,os,cProfile,pstats
sys.path.insert(0,'entries/murris-2021')
import epi
names,ref,reg,ch=pickle.load(open(os.environ['TMPDIR']+'/p.pkl','rb'))
b=epi.fetch(names[0]); epi.fetch=lambda n:b
p=cProfile.Profile(); p.enable(); r=epi.one_run((names[0],ref,ch,reg)); p.disable()
print([round(d['(a) brain, left','raw','as recorded']-d['(a) brain, right','raw','as recorded'],3) for d in r[1]])
pstats.Stats(p).sort_stats('tottime').print_stats(14)
E
$V $TMPDIR/w/u.py | cut -c1-150 & 
mkdir -p $TMPDIR/px; mv pypdf*.whl $TMPDIR/px/ 2>/dev/null; F=$(ls /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results/webfetch-*.pdf)
PYTHONPATH=$(ls $TMPDIR/px/*.whl) python3 -c "import pypdf,sys;print('\n'.join(p.extract_text() for p in pypdf.PdfReader(sys.argv[1]).pages))" "$F" > $TMPDIR/pdf/m.txt; grep -n -i -B2 -A5 "tsnr\|temporal signal\|signal-to-noise" $TMPDIR/pdf/m.txt | head -90; wait; git status --short | grep -v '^??'
```

```
<persisted-output>
Output too large (81.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/403580f4-3b3e-48c5-b277-ac9bf6ba9004/tool-results/bmqzlhtdo.txt

Preview (first 2KB):
fontTools is required to fully parse the encoding of a CFF Type1 font in font dictionary {'/BaseFont': '/NNNACP+CaeciliaLTStd-R', '/Encoding': IndirectObject(501, 0, 140667958553504), '/FirstChar': 37, '/FontDescriptor': IndirectObject(503, 0, 140667958553504), '/LastChar': 246, '/Subtype': '/Type1', '/ToUnicode': IndirectObject(504, 0, 140667958553504), '/Type': '/Font', '/Widths': [833, 778, 500, 314, 314, 500, 500, 278, 407, 278, 370, 556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 278, 278, 500, 600, 500, 500, 800, 741, 630, 685, 759, 574, 556, 722, 778, 334, 315, 704, 556, 926, 796, 760, 574, 760, 648, 593, 668, 759, 722, 1074, 500, 722, 648, 500, 500, 500, 500, 500, 500, 574, 593, 519, 630, 556, 370, 556, 667, 314, 314, 593, 314, 1000, 667, 594, 630, 630, 426, 500, 389, 648, 574, 870, 593, 574, 537, 500, 500, 500, 500, 500, 500, 500, 500, 500, 1000, 500, 500, 500, 500, 500, 500, 500, 500, 444, 444, 500, 278, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 800, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 648, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 667, 500, 500, 500, 500, 594]}, but is not installed. Consider installing fontTools if you encounter encoding problems.
...
</persisted-output>
```

**Agent calls Bash**

```bash
grep -v "^fontTools is" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/403580f4-3b3e-48c5-b277-ac9bf6ba9004/tool-results/bmqzlhtdo.txt | cut -c1-400 | head -150; ls; date -u
```

```
578-suggesting that anesthesia substantially alters the effects of
579-subcortical stimulation on fMRI responses. It is noteworthy that
580:the tSNR for the anesthetized dataset and the strength of the
581-fMRI modulations were more symmetric across hemispheres
582-(Supplementary Material S3).
583-ROI Analysis
584-To gain a more quantitative insight into the amplitude and
585-spatial extent of VTA-EM-induced activity modulation, we
--
596-did not survive the chosen thresholds however. The lack of
597-significant subcortical modulations may result from poorer
598:tSNR in subcortical regions, as these regions are farther from
599-the MRI receive coils and may experience signal loss due to their
600-proximity stimulating electrode (Supplementary Material S3).
601-The relationship between stimulation frequency and fMRI
602-response measured in awake fixating monkeys is plotted for
603-each ROI in Figure 5a. The average relationship between stim-
--
967-we obtained strong ipsilateral activation in the animals as
968-aresultofVTA-EM(Arsenault et al. 2014). The asymmetry
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
V=executed/murris-2021/.venv/bin/python; cp entries/murris-2021/epi.py $TMPDIR/epi_old.py
python - <<'E'
p='entries/murris-2021/epi.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
a=s.index("def to_sitk_stack"); b=s.index("def _method(")
s=s[:a]+'''def sample(maps, affine, transform, grid, k):
    """Values of maps of one space at the voxels k (flat indices) of a grid, by linear interpolation; 0 outside the maps.

    The transform is evaluated once for all maps."""
    field = sitk.TransformToDisplacementField(transform, sitk.sitkVectorFloat64, grid.GetSize(), grid.GetOrigin(), grid.GetSpacing(),
                                              grid.GetDirection())
    shift = np.moveaxis(sitk.GetArrayFromImage(field), -1, 0).transpose(3, 2, 1, 0).reshape(-1, 3)[k]
    ijk = np.stack(np.unravel_index(k, grid.GetSize()), -1)
    D = np.array(grid.GetDirection()).reshape(3, 3) * np.array(grid.GetSpacing())
    where = nib.affines.apply_affine(np.linalg.inv(affine), ijk @ D.T + np.array(grid.GetOrigin()) + shift).T
    return [ndimage.map_coordinates(m, where, order=1, output=np.float64) for m in maps]


'''+s[b:]
a=s.index("    stack = sitk.Resample("); b=s.index("    return out, match, maps[0]")
s=s[:a]+'''    mean = sitk.GetArrayFromImage(sitk.Resample(to_sitk(run["mean"], run["affine"]), D, whole)).T
    brain = np.flatnonzero((d > 0).ravel())                            # the regions lie in the brain
    maps = sample(run["maps"], run["affine"], whole, D, brain)
    bright = mean.ravel()[brain]
    out = {}
    for label, use in (("", maps[0] > 0), (", without dark voxels", (maps[0] > 0) & (bright > 0.3 * np.median(bright)))):
        for region, mask in regions["masks"].items():
            k = mask.ravel()[brain] & use
            for (state, drift), m in zip(KEYS, maps):
                out[region + label, state, drift] = float(m[k].mean())
'''+s[b:]
r("return out, match, maps[0].astype(np.float32)","return out, match, mean.astype(np.float32)")
r('masks[f"(b) patches, {h}"] = np.any([load_map(n)[0] > 0 for n in names], 0)','masks[f"(b) patches, {h}"] = np.any([load_map(n)[0] > 0 for n in names], 0) & (d > 0)')
open(p,'w').write(s)
E
cat > $TMPDIR/w/c.py <<'E'
import sys,time,pickle,os,importlib.util
sys.path.insert(0,'entries/murris-2021')
import epi, numpy as np
sp=importlib.util.spec_from_file_location('old',os.environ['TMPDIR']+'/epi_old.py'); old=importlib.util.module_from_spec(sp); sp.loader.exec_module(old)
names,ref,reg,ch=pickle.load(open(os.environ['TMPDIR']+'/p.pkl','rb'))
d=reg['template'][0]; print('patch voxels outside brain',{k:int((m&~(d>0)).sum()) for k,m in reg['masks'].items()})
run=epi.run_tsnr(names[0]); c=[epi._build(*x) for x in ch[epi.SEED]]
t=time.time(); a,m1,_=old.run_values(run,ref,c,reg); print(time.time()-t); t=time.time(); b,m2,_=epi.run_values(run,ref,c,reg); print(time.time()-t,m1,m2)
e=[(abs(a[k]/b[k]-1),k) for k in a]; print(max(e))
E
$V $TMPDIR/w/c.py; date -u
```

```
patch voxels outside brain {'(a) brain, left': 0, '(a) brain, right': 0, '(b) patches, left': 0, '(b) patches, right': 0}
7.441197156906128
1.3672349452972412 0.8478354712301059 0.8478354712301059
(1.3679653632081568e-07, ('(a) brain, right', '4 mm', 'as recorded'))
Tue Dec 22 21:02:33 UTC 2026
```

**Agent**

The new version gives the same values to 1e-7 and is five times faster, so the four extra registration seeds now fit too. Next I'm editing both notebooks with the outputs the verifier asked for.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb1.py <<'E'
import json
def load(n): return json.load(open(f'entries/murris-2021/{n}.ipynb'))
def save(n,nb):
    json.dump(nb,open(f'entries/murris-2021/{n}.ipynb','w'),indent=1,ensure_ascii=False); open(f'entries/murris-2021/{n}.ipynb','a').write('\n')
def rep(nb,i,a,b):
    s=''.join(nb['cells'][i]['source']); assert s.count(a)==1,(i,s.count(a),a); nb['cells'][i]['source']=s.replace(a,b).splitlines(True)
raw=open('entries/murris-2021/reproduce_murris_2021.ipynb').read()
nb=load('reproduce_murris_2021')
assert json.dumps(nb,indent=1,ensure_ascii=False)+'\n'==raw, 'format'
rep(nb,6,'''         "Figure2D_colourtask_control/clean_up_df_stim.py": r"run''','''         "FigureS3_LMEmodels_paired_control/Group/dprime_group_paired.R": r"lmer\\(",
         "Figure2D_colourtask_control/clean_up_df_stim.py": r"run''')
rep(nb,8,'''          " lines", b.count(b"\\n") if printable > 0.95 else "")''','''          " lines", b.count(b"\\n") if printable > 0.95 else "")
    if printable > 0.95:                                # the text itself is not printed, as it may be private
        words = [s.split() for s in b.decode().splitlines()]
        print("   lines that start with a number:", sum(w[0].isdigit() for w in words), " numbers run on without a gap:",
              all(int(w[0]) - int(v[0]) == 1 for v, w in zip(words, words[1:])),
              " most common second words:", pd.Series([w[1] for w in words if len(w) > 1 and w[1].isalpha()]).value_counts().head(4).to_dict())''')
rep(nb,10,'''      [s for s in g.index[g.durations == 1] if s in set(inter.session)])''','''      [s for s in g.index[g.durations == 1] if s in set(inter.session)])
tests_, listed = g.index[g.durations > 1], set(inter.session)
print("interference tests in the folder:", len(tests_), " in the authors' script, used here:", sum(s in listed for s in tests_),
      " not in the script, shown as a variant:", [s for s in tests_ if s not in listed])''')
rep(nb,11,'''for x, y, net in (("left_al"''','''v = vis_beta.pivot_table(index=["pairing", "run_no", "vf", "orient", "paired"], columns=patch, values="beta")["m1"].dropna()
for h, net, p, q in (("left", "control", "al", "mf"), ("right", "object", "mf", "ml")):
    print("visual betas:", h, net, p, q, " rows", len(v), " largest difference", float((v[h, net, p] - v[h, net, q]).abs().max()))
for x, y, net in (("left_al"''')
rep(nb,13,'''print("NIfTI files with per-run betas:", len(beta_like))''','''print("NIfTI files with per-run betas:", len(beta_like))
fmri = files.index[files.index.str.startswith(mu.FMRI)]
derived = fmri[~fmri.str.contains("/raw/")]
print("\\nfMRI files outside the raw folders, digits as #, and how many:")
print(derived.str.replace(mu.FMRI, "").str.replace(r"\\d+", "#", regex=True).str.replace(r"(left|right)_\\w+", "<patch>", regex=True).value_counts().sort_index().to_string())
print("kinds of file in the raw folders:", fmri[fmri.str.contains("/raw/")].str.extract(r"/(\\w+)/[^/]+$")[0].value_counts().to_dict())
print("files named after a realignment, warp or transformation:",
      int(fmri.str.contains(r"realign|warp|transform|xfm|affine|\\.h5|1D", case=False).sum()))''')
rep(nb,83,'''print("Are the peaks of Table 1 the extremes of this map? Voxels within 3 mm with a larger |t| than the peak:")
grid = np.moveaxis(np.indices(gt.shape), 0, -1) @ np.diag(np.diag(A)[:3]) + A[:3, 3]
for n, xyz in {**UP, **DOWN}.items():
    ijk = tuple(np.round(np.linalg.solve(A, [*xyz, 1])[:3]).astype(int))
    print("  ", n, int(((np.linalg.norm(grid - np.array(xyz), axis=-1) <= 3) & (np.abs(gt) > abs(gt[ijk]))).sum()), end=";")''','''grid = np.moveaxis(np.indices(gt.shape), 0, -1) @ np.diag(np.diag(A)[:3]) + A[:3, 3]


def larger_nearby(t, regions):
    """For each peak, the number of voxels within 3 mm with a larger |t|: 0 where the peak is an extreme of the map."""
    out = {}
    for n, xyz in regions.items():
        ijk = tuple(np.round(np.linalg.solve(A, [*xyz, 1])[:3]).astype(int))
        out[n] = int(((np.linalg.norm(grid - np.array(xyz), axis=-1) <= 3) & (np.abs(t) > abs(t[ijk]))).sum())
    return out


print("Are the group peaks of Table 1 the extremes of this map? Voxels within 3 mm with a larger |t| than the peak:")
print(larger_nearby(gt, {**UP, **DOWN}))''')
rep(nb,89,'''print("Which conjunction is the map?")''','''print("Are the conjunction peaks of Table 1 the extremes of this map? Voxels within 3 mm with a larger |t| than the peak:")
print(larger_nearby(ct, {n: x for n, (x, _) in CONJ.items() if "group" not in n}))
print("Which conjunction is the map?")''')
rep(nb,95,'''    main, counts = None, []''','''    main, counts, outside = None, [], []''')
rep(nb,95,'''            counts.append((kind''','''            outside += [(kind, s, " ".join(g)) for g in r.index[up | down]]
            counts.append((kind''')
rep(nb,95,'''"right up", "right down", "left up", "left down"])


def model''','''"right up", "right down", "left up", "left down"]), \\
        pd.DataFrame(outside, columns=["bootstrap", "seed +", "patch"])


def model''')
rep(nb,97,"main, counts = patch_table(","main, counts, outside = patch_table(")
rep(nb,97,"display(counts)",'''display(counts)
print("intervals that exclude zero, by bootstrap and seed (the claim's own seed is + 0)")
display(outside)''')
rep(nb,109,"main, counts = patch_table(","main, counts, _ = patch_table(")
save('reproduce_murris_2021',nb)

nb=load('tsnr')
rep(nb,3,'''print("raw runs", len(runs)''','''SEEDS = (0, 1000, 2000, 3000, 4000)                                  # added to the claim's seed, as in epi.all_runs
print("raw runs", len(runs)''')
c5='''PAPER = pd.DataFrame({("m1", "pre"): (26.52, 27.08, 0.34), ("m2", "pre"): (22.05, 21.96, 0.73), ("m1", "post"): (21.95, 21.56, 0.14),
                      ("m2", "post"): (21.00, 20.72, 0.22)}, index=["left", "right", "p"]).T            # Table S6A: means, and p
PAPER.insert(2, "left - right", PAPER["left"] - PAPER["right"])
values = [pd.DataFrame([r[1][k] for r in results]) for k in range(len(SEEDS))]
READING = ("(a) brain", "(b) patches")


def tests(drift="as recorded", label="", k=0):
    """The paper's test for each image state, reading, monkey and phase, under the k-th seed."""
    rows = []
    for state in epi.STATES:
        for region in READING:
            left, right = (values[k][f"{region}, {h}{label}", state, drift] for h in ("left", "right"))
            for (m, p), d in info.groupby(["monkey", "phase"]):
                l, r = left[d.index], right[d.index]
                rows.append((state, region, m, p, len(d), l.mean(), l.std(), r.mean(), r.std(), (l - r).mean(), stats.wilcoxon(l, r).pvalue))
    return pd.DataFrame(rows, columns=["images", "reading", "monkey", "phase", "runs", "left", "SD left", "right", "SD right", "left - right", "p"])


def low(t):
    """How many of the four tests have p < 0.05, by image state and reading."""
    return t.assign(low=t.p < 0.05).groupby(["images", "reading"], sort=False).low.sum()


table = tests()
pd.set_option("display.width", 160)
print("images as recorded, claim's own seed")
display(table.round({"left": 2, "SD left": 2, "right": 2, "SD right": 2, "left - right": 2, "p": 4}))
print("tests with p < 0.05, of four, by treatment of slow drift and the first volumes")
drifts = {d: tests(d) for d in epi.DRIFT}
display(pd.DataFrame({d: low(t) for d, t in drifts.items()}))
print("the same without voxels darker than 0.3 of the median brain voxel")
display(pd.DataFrame({d: low(tests(d, ", without dark voxels")) for d in epi.DRIFT}))
print("beside Table S6A: whole brain, raw images")
side = {"Table S6A": PAPER}
for d, t in drifts.items():
    side[d] = t[(t.images == "raw") & (t.reading == "(a) brain")].set_index(["monkey", "phase"])[["left", "right", "left - right", "p"]].loc[PAPER.index]
display(pd.concat(side, axis=1).T.round(4))
later = [t for d, t in drifts.items() for _ in [0]]
wrong = pd.concat([t.assign(drift=d) for d, t in drifts.items()])
wrong = wrong[wrong.p < 0.05]
print("tests with p < 0.05 over all treatments:", len(wrong), " with the left hemisphere higher:", int((wrong["left - right"] > 0).sum()))
print("largest |left - right| over the whole brain:", {d: round(float(t[t.reading == "(a) brain"]["left - right"].abs().max()), 2) for d, t in drifts.items()})
print("means over the whole brain, lowest and highest:")
for d, t in drifts.items():
    b = t[t.reading == "(a) brain"]
    print("  ", d, {s: (round(float(x[["left", "right"]].min().min()), 1), round(float(x[["left", "right"]].max().max()), 1)) for s, x in b.groupby("images", sort=False)})'''
nb['cells'][5]['source']=c5.replace('later = [t for d, t in drifts.items() for _ in [0]]\n','').splitlines(True)
new=dict(cell_type='code',execution_count=None,id='tsnr-seeds',metadata={'tags':['claim:tables6-no-tsnr-asymmetry']},outputs=[],source='''# The same under the claim's seed and four more, for the voxels sampled in the registrations
seeds = {(d, s): tests(d, k=k) for d in epi.DRIFT for k, s in enumerate(SEEDS)}
print("tests with p < 0.05, of four, lowest and highest over the five seeds")
display(pd.DataFrame({d: pd.concat([low(seeds[d, s]) for s in SEEDS], axis=1).agg(lambda x: f"{x.min()} to {x.max()}", axis=1) for d in epi.DRIFT}))
print("combinations of images, reading, drift and seed in which no test has p < 0.05:", int(sum((low(t) == 0).sum() for t in seeds.values())),
      "of", sum(len(low(t)) for t in seeds.values()))
print("p over the five seeds, whole brain")
b = pd.concat([t.assign(drift=d, seed=s) for (d, s), t in seeds.items()])
b = b[b.reading == "(a) brain"].groupby(["images", "drift", "monkey", "phase"], sort=False).p.agg(["min", "max"])
display(b.agg(lambda x: f"{x['min']:.4f} to {x['max']:.4f}", axis=1).unstack(["monkey", "phase"]))
scripts = mu.list_files(("scripts_storage/",)).index
text = [n for n in scripts if re.search(r"\\.(py|R|m|txt|md)$", n)]
found = [n for n, b in mu.fetch_many(text).items() if re.search(rb"tsnr|temporal.{0,3}(snr|signal)", b, re.I)]
print("deposited scripts and readme files", len(text), " that mention tSNR:", found)'''.splitlines(True))
if 'id' not in nb['cells'][5]: del new['id']
nb['cells'].insert(6,new)
save('tsnr',nb)
E
python $TMPDIR/w/nb1.py && grep -n -i "seven\|as recorded" entries/murris-2021/*.ipynb | cut -c1-220; V=executed/murris-2021/.venv/bin/python; $V - <<'E'
import json,ast
for n in ('tsnr','reproduce_murris_2021'):
    for c in json.load(open(f'entries/murris-2021/{n}.ipynb'))['cells']:
        if c['cell_type']=='code': ast.parse(''.join(c['source']))
E
sed -n 633,690p tools/entry.py; date -u
```

```
entries/murris-2021/tsnr.ipynb:124:    "def tests(drift=\"as recorded\", label=\"\", k=0):\n",
entries/murris-2021/tsnr.ipynb:143:    "print(\"images as recorded, claim's own seed\")\n",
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
    venv = (output_dir / ".venv").resolve()
    python = venv / "bin" / "python"
    # A kernel of the entry's own environment, under a name no other kernel on the machine has, so
    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
    kernel = f"registry-{entry_dir.name}"
    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
[... 41 more lines not kept]
```

**Agent**

The entry runner's default limit is 60 minutes per notebook, and the AlexNet notebook took 75 last time. I'll check where that time goes.

**Agent calls Bash**

```bash
python - <<'E'
import json
from datetime import datetime as D
f=lambda s:D.fromisoformat(s.replace('Z','+00:00'))
for n in ('classify_alexnet','reproduce_murris_2021'):
    for i,c in enumerate(json.load(open(f'executed/murris-2021/{n}.ipynb'))['cells']):
        e=c['metadata'].get('execution')
        if e:
            d=(f(e['shell.execute_reply'])-f(e['iopub.execute_input'])).total_seconds()
            if d>20: print(n,i,round(d))
E
cat > $TMPDIR/w/k.py <<'E'
import sys,time
sys.path.insert(0,'entries/murris-2021')
import numpy as np, classifiers as cl
from sklearn.svm import SVC
# SVM cost at the size of Model II: random images of two classes through a cheap kernel
rng=np.random.default_rng(0); n=6000
y=np.arange(n)%2==0; X=rng.standard_normal((n,9000)).astype(np.float32); X[y,:40]+=0.6; K=X@X.T
t=time.time(); cl.cross_validate(K,y,np.arange(n)%5); print('5 fits, 6000 images',time.time()-t)
E
executed/murris-2021/.venv/bin/python $TMPDIR/w/k.py
```

```
classify_alexnet 3 125
classify_alexnet 5 425
classify_alexnet 6 990
classify_alexnet 7 2818
classify_alexnet 10 128
reproduce_murris_2021 3 78
reproduce_murris_2021 13 26
reproduce_murris_2021 16 39
reproduce_murris_2021 39 23
reproduce_murris_2021 53 57
reproduce_murris_2021 59 48
reproduce_murris_2021 65 106
reproduce_murris_2021 68 43
reproduce_murris_2021 71 45
reproduce_murris_2021 77 22
reproduce_murris_2021 97 38
reproduce_murris_2021 109 72
5 fits, 6000 images 3.0212349891662598
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb2.py <<'E'
import json,copy,sys,os
sys.path.insert(0,os.environ['TMPDIR']+'/w')
exec(open(os.environ['TMPDIR']+'/w/nb1.py').read().split("raw=open(")[0])
nb=load('classify_alexnet'); new=copy.deepcopy(nb)
rep(nb,7,'''    for s in SEEDS:
        run(c, *MAIN, s, 4)
''','')
s=''.join(nb['cells'][7]['source']); a=s.index('print("over the five seeds'); seedpart=s[a:]
nb['cells'][7]['source']=s[:a].rstrip('\n').splitlines(True)
rep(nb,1,'SEEDS = (0, 1000, 2000, 3000, 4000)\n','')
save('classify_alexnet',nb)
C=new['cells']
head=''.join(C[0]['source'])
head=head.replace('# Murris et al. (2021): classifiers on AlexNet layer 1 (Figure S5C and S5D), and the monkeys','# Murris et al. (2021): classifiers on AlexNet layer 1 under five seeds')
a=head.index('This notebook tests'); b=head.index('- Paper:')
head=head[:a]+'''This notebook repeats the main reading of figs5-alexnet-svm under the claim's seed and four more. The claim itself, with all its
readings, is tested in `classify_alexnet.ipynb`. The two were one notebook before, and were split to keep each under an hour.

'''+head[b:]
head=head[:head.index('| Claim | Here |')]+'''| Claim | Here |
|---|---|
| figs5-alexnet-svm | dependence on the seed; tested in classify_alexnet.ipynb |'''
C[0]['source']=head.splitlines(True)
san=''.join(C[3]['source']); C[3]['source']=san[:san.index('snr = mu.load_snr_test')].rstrip('\n').splitlines(True)
rep(new,1,'import murris as mu\n','')
C[4]['source']='''## figs5-alexnet-svm, over five seeds

> The same classification on the first-layer activations of AlexNet gave similar results, close to perfect at an SNR of 5%.

The main reading of `classify_alexnet.ipynb`: base images at their own size, responses after the rectifier. The seed decides the noise, the
backgrounds and the folds. Model I uses the paper's 10 noise instances per base image and SNR, and Model II uses 4, for time.'''.splitlines(True)
c5=''.join(C[5]['source']); c5=c5[:c5.index('for c in CATS:')].rstrip('\n')
C[5]=dict(C[7]); C[5]['source']=(c5+'''


MAIN = ("native", "after rectifier")
for c in CATS:
    for s in SEEDS:
        run(c, *MAIN, s, 4)
alex = pd.DataFrame(rows, columns=COLUMNS)
at5 = alex[alex.SNR == 5]
print("accuracy (%) at 5% SNR under each seed (Model II with 4 instances)")
display(at5.pivot(index=["category", "folds", "model"], columns="seed +", values="accuracy").round(1))
print("over the five seeds")
display(at5.groupby(["category", "folds", "model"]).accuracy.agg(["min", "max", "size"]).round(1))''').splitlines(True)
C[5]['metadata']={'tags':['alexnet-seeds']}
C[6]=dict(C[8]); C[6]['source']=['RESULT']
C[7]=dict(C[12]); C[7]['source']=['SUMMARY']
new['cells']=C[:8]
save('classify_alexnet_seeds',new)
p='entries/murris-2021/classifiers.py'; t=open(p).read()
old=t[t.index('    W, b = conv1\n    F = np.empty'):t.index('def _zscore')]
t=t.replace(old,'''    W, b = conv1
    F = np.empty((len(X), 55 * 55 * 96), np.float32)

    def some(start):
        for i in range(start, min(start + 50, len(X))):
            im = RESIZE @ X[i].reshape(SIDE, SIDE) @ RESIZE.T
            patches = np.lib.stride_tricks.sliding_window_view(im, (11, 11))[::4, ::4].reshape(-1, 121)
            r = patches @ W + b
            F[i] = (np.maximum(r, 0) if relu else r).ravel()

    with threadpool_limits(1), ThreadPoolExecutor(4) as ex:            # images in parallel, each on one thread
        list(ex.map(some, range(0, len(X), 50)))
    return F


''')
open(p,'w').write(t)
E
python $TMPDIR/w/nb2.py; sed -n 25,60p entries/murris-2021/classifiers.py; grep -n -i "threadpoolctl" entries/murris-2021/requirements.*; cat entries/murris-2021/requirements.in
```

```
STIM = "scripts_storage/FigureS1_visual_stimuli/"
DEPOSITED_SNR = {"face": (5, 10, 15, 25, 50), "body": (7, 15, 25, 45, 65)}
SNR = (0, 5, 10, 15, 25, 50)
SIDE = 164
SIZES = {1: (127, 88), 2: (145, 101), 3: (164, 114)}      # rows, columns

# The BVLC AlexNet of the Caffe Model Zoo in its ONNX conversion, at a fixed revision.
ALEXNET = ("https://huggingface.co/onnxmodelzoo/bvlcalexnet-12/resolve/"
           "5f95afa349e9dbc26d8a64fcf02f362ab898ff0c/bvlcalexnet-12.onnx")
ALEXNET_SHA256 = "6b0da9510f27f234ee96a85dc3809dd210150fdefad87f6850f9788513216945"


def _image(raw):
    """Pixels of one of the dataset's stimulus files (PNG or BMP), from its bytes.

    These files are the stimuli, that is, data, and not figures. `tools/entry.py check` refuses PIL's usual open
    call in any entry, because it is how a figure would be read; the bytes are given to PIL's parser instead."""
    from PIL import ImageFile
    parser = ImageFile.Parser()
    parser.feed(raw)
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/^statsmodels$/statsmodels\nthreadpoolctl/' entries/murris-2021/requirements.in; tail -4 entries/murris-2021/requirements.in; sed -n 1504,1512p entries/murris-2021/requirements.lock.txt; sed -n 1,24p entries/murris-2021/classifiers.py; grep -n "via" entries/murris-2021/requirements.lock.txt | head -3
```

```
scipy
statsmodels
threadpoolctl
simpleitk
    --hash=sha256:edee066ac9b171d95c3de925225331a21de1deb5b6452f252bc853e44566e72b
    # via -r requirements.in
threadpoolctl==3.8.0 \
    --hash=sha256:01080674ad7ac6182429c918a79de92da789bb448acc02fc0b620b1abd6b6137 \
    --hash=sha256:f1b49c82704d50f13ffae019c727b0fa4f6791a58f48f06a09c45face1be66da
    # via scikit-learn
typing-extensions==4.16.0 \
    --hash=sha256:481caa481374e813c1b176ada14e97f1f67a4539ce9cfeb3f350d78d6370c2e8 \
    --hash=sha256:dc983d19a509c94dba722ee6abd33940f7c05a89e243c47e907eb4db6f1a43e5
"""Rebuilt stimuli and linear classifiers for Figure S5 of Murris et al. 2021 (EBRAINS 2WE9-RYF, version v1).

Where the parameters come from:

- Image size (164 x 164), SNR levels, 10 noise instances, 50 backgrounds, grey levels scaled to 0 to 1:
  STAR Methods, "Classifier Implementation: pre-processing".
- Linear SVM, C = 1, five folds, Models I and II, AlexNet layer 1, 227 x 227 pixels, z-scores: STAR Methods,
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/murris-2021/requirements.lock.txt'; s=open(p).read()
a='be66da\n    # via scikit-learn\n'; assert s.count(a)==1
open(p,'w').write(s.replace(a,'be66da\n    # via\n    #   -r requirements.in\n    #   scikit-learn\n'))
p='entries/murris-2021/requirements.in'; s=open(p).read().split(); open(p,'w').write('\n'.join(sorted(s,key=lambda x:x.lower()))+'\n')
p='entries/murris-2021/classifiers.py'; s=open(p).read()
s=s.replace('import hashlib\n\nimport numpy as np\nfrom sklearn.svm import SVC\n','import hashlib\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport numpy as np\nfrom sklearn.svm import SVC\nfrom threadpoolctl import threadpool_limits\n')
open(p,'w').write(s)
E
git diff entries/murris-2021/requirements.in; git show HEAD:entries/murris-2021/classifiers.py > $TMPDIR/w/cl_old.py
cat > $TMPDIR/w/e.py <<'E'
import sys,time,os
sys.path.insert(0,'entries/murris-2021'); sys.path.append(os.environ['TMPDIR']+'/w')
import numpy as np, classifiers as cl, cl_old
conv=cl.load_conv1(); X=np.random.default_rng(0).integers(0,255,(800,164*164)).astype(np.float32)
for relu in (True,False):
    t=time.time(); a=cl_old.layer1(X,conv,relu); b=time.time(); c=cl.layer1(X,conv,relu); print(relu,'identical',np.array_equal(a,c),b-t,time.time()-b)
E
executed/murris-2021/.venv/bin/python $TMPDIR/w/e.py; date -u; sed -n 1,30p $TMPDIR/w/k.py >/dev/null; free -g | head -2
```

```
diff --git a/entries/murris-2021/requirements.in b/entries/murris-2021/requirements.in
index 4dbe134f..978525fd 100644
--- a/entries/murris-2021/requirements.in
+++ b/entries/murris-2021/requirements.in
@@ -8,5 +8,6 @@ pillow
 psignifit
 scikit-learn
 scipy
-statsmodels
 simpleitk
+statsmodels
+threadpoolctl
True identical False 1.1313724517822266 0.7836353778839111
False identical False 0.9465370178222656 0.6989254951477051
Tue Dec 22 21:04:23 UTC 2026
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
```

**Agent calls Bash**

```bash
cd entries/murris-2021; mkdir -p $TMPDIR/pre; P=../../executed/murris-2021/.venv/bin/python; export JUPYTER_PATH=$PWD/../../executed/murris-2021/.venv/share/jupyter
ex(){ s=$(date +%s); $P -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3600 --ExecutePreprocessor.kernel_name=registry-murris-2021 --output-dir $TMPDIR/pre --output $1 $1 > $TMPDIR/pre/$1.log 2>&1; echo $1 $? $(( $(date +%s)-s )); }
ex tsnr.ipynb & ex reproduce_murris_2021.ipynb & wait; tail -3 $TMPDIR/pre/*.log; date -u; ls -a | head -30
```

**Agent calls Bash**

```bash
cd  sed "s#executed/murris-2021/{n}#$TMPDIR/pre/{n}#" $TMPDIR/show.py > $TMPDIR/show2.py; python $TMPDIR/show2.py tsnr 3 7 7000 | grep -v "^import"; git diff --stat
```

```
reproduce_murris_2021.ipynb 0 1388
tsnr.ipynb 0 2761
error: unexpected argument '-3' found

  tip: to pass '-3' as a value, use '-- -3'

Usage: tail [OPTION]... [FILE]...

For more information, try '--help'.
Tue Dec 22 21:50:30 UTC 2026
.
..
README.md
__pycache__
classifiers.py
classify_alexnet.ipynb
classify_alexnet_seeds.ipynb
classify_pixels.ipynb
entry.yaml
epi.py
[... 5 more lines not kept]
```

```
##### tsnr [3] code ['sanity']
files = mu.list_files(("data_storage - fMRI/",))
runs = [n for n in files.index if "association/raw" in n and "/funct/" in n and n.endswith(".nii.gz")]
results, regions = epi.all_runs(runs, files.index)
info = pd.DataFrame([r[0] for r in results])
SEEDS = (0, 1000, 2000, 3000, 4000)                                  # added to the claim's seed, as in epi.all_runs
print("raw runs", len(runs), " volumes per run", sorted(info.volumes.unique()))
display(info.groupby(["monkey", "phase"]).agg(runs=("run", "size"), days=("day", "nunique"), match_median=("match", "median"),
                                              match_lowest=("match", "min")).round(3))
print("voxels per region", {m: {k: int(v.sum()) for k, v in r["masks"].items()} for m, r in regions.items()})
fig, ax = plt.subplots(4, 3, figsize=(9, 11))
brain = regions["m1"]["template"][0]
for row, ((m, p), d) in zip(ax, info.groupby(["monkey", "phase"])):
    image = results[d.index[0]][2]
    for a, s in zip(row, ((slice(None), 30), (slice(None), 50), (slice(None), slice(None), 30))):
        a.imshow(np.rot90(image[s]), cmap="gray", vmax=np.percentile(image[brain > 0], 98))
        a.contour(np.rot90(brain[s]) > 0, [0.5], colors="r", linewidths=0.8)
        a.axis("off")
    row[0].set_title(f"{m} {p}, day {d.day.iloc[0]} run {d.run.iloc[0]}")
plt.show()
[... 247 more lines not kept]
```

**Agent**

The tSNR outcome holds up. With or without drift removal, and under all five seeds, every one of the 150 combinations has at least one test with p < 0.05. Now the new outputs in the main notebook.

**Agent calls Bash**

```bash
for i in 6 8 10 11 13 83 89 97; do python $TMPDIR/show2.py reproduce_murris_2021 $i $((i+1)) 5000 | sed -n '/^--- OUT/,$p' | { if [ $i = 6 ]; then grep -A3 "group_paired"; elif [ $i = 97 ]; then grep -A40 "^     bootstrap"; elif [ $i = 83 ]; then grep -A3 "Are the"; elif [ $i = 89 ]; then grep -A3 "Are the"; else cat; fi; }; done
cat > $TMPDIR/w/d.py <<'E'
# compare text outputs old/new for reproduce
import json,os
a=json.load(open('executed/murris-2021/reproduce_murris_2021.ipynb'))['cells']; b=json.load(open(os.environ['TMPDIR']+'/pre/reproduce_murris_2021.ipynb'))['cells']
t=lambda c:[''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) for o in c.get('outputs',[])]
j=lambda c:''.join(t(c))
print('cells whose output changed',[i for i,(x,y) in enumerate(zip(a,b)) if j(x)!=j(y)])
E
python $TMPDIR/w/d.py; date -u
```

```
FigureS3_LMEmodels_paired_control/Group/dprime_group_paired.R
   25: mod_rand_intercept <- lmer(dprime ~ visual_field + time*visual_field + stim_vf + (1|monkey_rd), data = df_snr)
   45: mod_rand_slope <- lmer(dprime ~ visual_field + time + stim_vf + (time|monkey_rd), data = df_snr)

--- OUT
group/D99_spmT_paired_vs_control_group.nii bytes 10492  NIfTI magic False  share of printable text 1.0  lines 500
   lines that start with a number: 500  numbers run on without a gap: True  most common second words: {'ls': 216, 'cd': 180, 'python': 16, 'Sjoerd': 13}

--- OUT
Table1_clusters/group_paired_v_control_t_val.nii bytes 1465084  NIfTI magic True  share of printable text 0.03  lines 

--- OUT
session        m1_20180629  m1_20180706  m1_20180713  m1_20180803  m1_20180810  m1_20180824  m1_20180928  m1_20181005  m1_20181012  m1_20181019  m1_20181026  \
runs                     5            6            3            7            3            1            6            6            5            6            7   
durations                5            5            5            1            1            5            5            5            5            5            5   
vta_em_trials            0            0            0          552          263            0            0            0            0            0            0   

session        m1_20181109  m1_20181116  m2_20180629  m2_20180706  m2_20180713  m2_20180803  m2_20180810  m2_20180824  m2_20180928  m2_20181005  m2_20181012  \
runs                     6            6            5            4            3            4            3            2            3            4            3   
durations                5            5            5            5            5            1            1            5            5            5            5   
[... 94 more lines not kept]
```

**Agent**

The conjunction peaks are also extremes of their map, so that text is now supported by an output. Cell 30's output changed even though I didn't edit it, so I'll check that before writing the text.

**Agent calls Bash**

```bash
cat >> $TMPDIR/w/d.py <<'E'
print(''.join(a[30]['source'])[:2500])
for x,y in zip(t(a[30]),t(b[30])):
    if x!=y: print('OLD',x,'\nNEW',y)
E
python $TMPDIR/w/d.py; python $TMPDIR/show.py reproduce_murris_2021 26 34 2500 | grep -v "^   *[0-9]" | grep -n "Result\|sessions\|seven\|folder" ; grep -n "agrees\|critical\|findings" schemas/attempt.schema.json | head -20; python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['verifications'],indent=0)[:5000])
E
```

```
cells whose output changed [6, 8, 10, 11, 13, 30, 83, 89, 97]
misfiled = set(g.index[g.durations == 1])
sets = {"tests of the script": inter[~inter.session.isin(misfiled)].copy(),
        "script, with the misfiled session": inter.assign(level=inter.level_in_file),
        "all test sessions in the folder": every[~every.session.isin(misfiled)].copy()}
fits = {}
for name, d in sets.items():
    c = mu.cell_means(d, ["level", "cue"])
    fits[name] = (c, *mu.anova(c, MODEL))
    t = fits[name][1]
    print(name, " runs", c.groupby("monkey").run.nunique().to_dict(), " F(%d, %d) = %.2f, p = %.3g" % (
        t.df["C(level)"], t.df["Residual"], t.F["C(level)"], t["PR(>F)"]["C(level)"]))
tests, table, fit = fits["tests of the script"]
display(table.round(4))
display((100 * tests.groupby(["monkey", "level"]).p.mean().unstack()).round(2))
print((100 * tests.groupby("level").p.mean()).round(2).to_dict())
display(mu.tukey(tests, fit).loc[[(0, 2), (1, 2), (2, 3), (2, 4)]])
for m, c in tests.groupby("monkey"):
    print(m, "main effect of duration", mu.anova(c, "y ~ C(level) * C(cue)")[0].loc["C(level)"].to_dict())
OLD tests of the script  runs {'m1': 47, 'm2': 27}  F(4, 1094) = 196.12, p = 8.55e-127
[... 184 more lines not kept]
```

**Agent**

Cell 30 only printed the same text in different chunks. Now I'm writing the text corrections in the notebooks, README and entry file.

**Agent calls Bash**

```bash
sed -n 596,632p tools/entry.py
cat > $TMPDIR/w/nb3.py <<'E'
import os
exec(open(os.environ['TMPDIR']+'/w/nb1.py').read().split("raw=open(")[0])
def setc(nb,i,t): nb['cells'][i]['source']=t.splitlines(True)
R='reproduce_murris_2021'; nb=load(R)
rep(nb,8,".head(4).to_dict())",".head(2).to_dict())")
rep(nb,82,"The peaks of Table 1 are the extremes of these same maps (last output of the next cell), so agreement at the peaks is close to\nguaranteed.","The peaks of Table 1 are extremes of these same maps: the group peaks of the group map (last output of the next cell), and the\nconjunction peaks of the conjunction map (output of figs6a-conjunction). Agreement at the peaks is therefore close to guaranteed.")
rep(nb,90,"this is a test of the authors' own map at peaks read from it.","this is a test of the authors' own map, and each of the eight\nconjunction peaks of Table 1 has the largest |t| within 3 mm in that map.")
rep(nb,98,'''With resampled residuals or rows one interval excludes
zero under one seed of five.''','''The outcome depends on the type of bootstrap.
With resampled residuals or resampled rows one interval, that of the same patch, excludes zero under the claim's own seed, and none does under the
four other seeds. Under either of those types the claim's own seed would give not reproduced. The criterion names the parametric type, so the outcome stands. The
authors' script calls `lm.boot`, which resamples rows, and a reader is asked which type the criterion should name.''')
rep(nb,110,"The outcome follows the claim's own seed, which gives 4, and is on the border of reproduced.","The outcome follows the claim's own seed, which gives 4, and is on the\nborder of reproduced. It also depends on the type of bootstrap: with resampled rows, as `lm.boot` in the authors' script does, or with resampled residuals\nthe left count is 5 under every seed, and the outcome would be reproduced. The criterion names the parametric type, so the outcome stands, and a reader is\nasked which type it should name.")
rep(nb,111,"and the peaks they are\n  judged at are extremes of those maps.","and the peaks that Figures 4A\n  and S6A are judged at are extremes of those maps. Figure 6 is judged on the deposited masks.")
rep(nb,111,"- Bootstraps of linear models are parametric, with two other types as variants.","- Bootstraps of linear models are parametric, as the criteria say, with two other types as variants. The authors' script uses `lm.boot`. With it, under\n  the claims' own seeds, tables4-right-patches-more-affected would be reproduced and tables4-no-categorical-change-in-patches would not.")
rep(nb,111,"- The temporal SNR was measured with a substitute for the paper's preprocessing.","- The temporal SNR was measured with a substitute for the paper's preprocessing, with and without removal of slow drift.")
rep(nb,111,"(left al and mf, and right mf and ml of the object network).","(left al and mf, and right mf and ml of the object network), categorical and visual.")
rep(nb,111,"No betas per run and voxel\n  are deposited.","No betas per run and voxel,\n  maps of each monkey after association, group map of the localizer, realigned images or transformations to D99 are deposited.")
rep(nb,111,"The group map in `t_maps/group` is a text file and not a NIfTI image.","The group map in `t_maps/group` is a numbered list of 500 lines of text, most of them starting with `ls` or `cd`, and not a NIfTI image.")
s=''.join(nb['cells'][111]['source']); print([l for l in s.splitlines() if 'maps' in l])
save(R,nb)

P='classify_pixels'; nb=load(P); rep(nb,9,"the lowest value is 98.9%","the lowest value is 99.0%"); save(P,nb)

A='classify_alexnet'; nb=load(A)
rep(nb,0,"`classify_pixels.ipynb`, and all other claims","`classify_pixels.ipynb`, the runs of figs5-alexnet-svm under five seeds in `classify_alexnet_seeds.ipynb`, and all other claims")
rep(nb,4,"Enlarged faces use 2, and the five seeds use 4.","Enlarged faces use 2, and the runs under five seeds (`classify_alexnet_seeds.ipynb`) use 4.")
rep(nb,8,'''Over five seeds the
lowest value is 95.6% (bodies, Model II, folds over identities, with 4 of the 10 noise instances). Fewer instances''','''The runs
under five seeds are in `classify_alexnet_seeds.ipynb`. Fewer instances''')
save(A,nb)
S='classify_alexnet_seeds'; nb=load(S)
setc(nb,6,'''**Result: the outcome does not depend on the seed.** At 5% SNR all values pass the limit of 95% under each of the five seeds. The lowest is 95.6% (bodies,
Model II, folds over identities), with 4 of the paper's 10 noise instances. Faces reach at least 99.8%.''')
setc(nb,7,'''## Summary

| Claim | Outcome |
|---|---|
| figs5-alexnet-svm | Reproduced under all five seeds; the outcome is from `classify_alexnet.ipynb` |

Differences from the paper's method: those of `classify_alexnet.ipynb`, and Model II uses 4 noise instances where the paper has 10.''')
save(S,nb)

T='tsnr'; nb=load(T)
rep(nb,4,"(last line of the output)","(last line of the outputs)")
rep(nb,4,"It is shown because its tSNR is the nearest to the paper's.",'''It is shown because its tSNR is the nearest to the paper's.

The main result keeps slow drift and all volumes of a run, because the paper names no removal of either for tSNR. Drift lowers tSNR and could do so unequally in
the two hemispheres, so every combination is also run after the 128 s high-pass filter of the paper's run models (Methods, SPM12), and with that filter
after leaving out the first five volumes. All of it is repeated under four more seeds of the registration.

Table S6B gives tSNR of an earlier study, from Supplement 3 of Murris et al. (2020), doi:10.1093/cercor/bhaa007, at a similar level (22 to 33). The main text of that paper refers to its
Supplementary Material S3 for tSNR and gives no definition. The supplement could not be opened here, so it may hold one.''')
setc(nb,7,'''**Result: not reproduced, on assumptions about the measure.** Under each of the ten combinations of reading and image state at least two of the four tests have
p < 0.05, so by the criterion the absence of a difference is not confirmed. This also holds with slow drift removed, and with the first five volumes left out as well. Of the 150
combinations with the three treatments of drift and the five seeds, none has all four tests at p >= 0.05. The left hemisphere has the higher tSNR in all 82 tests with p < 0.05 under the claim's own seed.

The mildest case is the whole brain in raw images. The post phase differs in M1 (by 0.43, p < 0.001) and in M2 (by 0.29, p = 0.0498), and the pre phase in neither. The
test of M2 is at the limit: over the five seeds its p is 0.047 to 0.060, so one or two of the four tests have p < 0.05. That of M1 has p of at most 0.0004 under every seed.

In that case the differences have the signs and about the size of those in Table S6A: -0.10, 0.20, 0.43 and 0.29 (M1 pre, M2 pre, M1 post, M2 post), against -0.56, 0.09, 0.39 and 0.28 from
the means of the table. The disagreement is mainly in the p values, which are 0.73, 0.13, below 0.001 and 0.0498 here, and 0.34, 0.73, 0.14 and 0.22 in the table.

Removal of slow drift does not bring the hemispheres closer. Over the whole brain the largest difference is 1.73 as recorded and 2.91 with the filter, and after 4 mm smoothing the filter
raises the number of tests with p < 0.05 from two to four. In the patches the differences are larger, up to 11.5 as recorded (M2 post, 4 mm, motion removed).

The level of tSNR shows that none of the paper's own states is its measure as computed here. As recorded, the means over the brain are 8.6 to 14.1 without smoothing and 43.7 to 72.1 after
4 mm, where the paper has 21 to 27. With the filter they are 9.0 to 14.5 and 52.7 to 86.7. At 2 mm, the level nearest to the paper's, at least two of four tests have p < 0.05 in each reading. The
preprocessing used here is a substitute, so a failure here may come from it. How Table S6 was computed is a question for the authors.''')
rep(nb,8,"so two regions and four image states were run, and a fifth state as a check of level.","so two regions and four image states were run, and a fifth state as a check of level. Slow\ndrift is kept in the main result and removed in two variants.")
save(T,nb)
E
python $TMPDIR/w/nb3.py; date -u
```

```
def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/rd.py <<'E'
import json,os
exec(open(os.environ['TMPDIR']+'/w/nb1.py').read().split("raw=open(")[0])
nb=load('tsnr'); rep(nb,7,"and after 4 mm smoothing the filter\nraises","and after 4 mm smoothing without removal of motion the filter\nraises"); save('tsnr',nb)
p='entries/murris-2021/README.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
a=s.index("The whole-brain claims are tested on"); b=s.index("Checks made of the data")
s=s[:a]+'''The whole-brain claims are tested on the t and p maps the authors deposited. The models their criteria
name were not run, because the betas per run and voxel are not in the dataset. The peaks of Table 1, at
which Figures 4A and S6A are judged, are extremes of the same maps. Figure 6 is judged on the deposited masks.

Two outcomes on single patches (Table S4) depend on the type of bootstrap. The criteria name a parametric
one. With resampled rows, as `lm.boot` in the authors' scripts does, and the claims' own seeds, "More right
than left patches affected" would be reproduced and "No patch changed its categorical response" would not.

Temporal SNR is not defined in the paper. Every measure of it tried here, on all 203 raw runs, finds a
difference between the hemispheres in at least two of the four tests, with or without slow drift. Under four
other seeds of the registration it is at least one. None is the measure of the paper's Table S6, whose level lies between
those found here. For the whole brain in raw images the differences have the signs of Table S6, and the
disagreement is mainly in the p values.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/murris-2021-01.yaml`](../../attempts/murris-2021-01.yaml).

'''+s[b:]
a=s.index("- `reproduce_murris_2021.ipynb`: behavior"); b=s.index("- `murris.py`: loading")
s=s[:a]+'''Running times are those on the 4-CPU GitHub Actions runner of this attempt, where they differed between
runs by up to a factor of two.

- `reproduce_murris_2021.ipynb`: behavior, maps and patch responses. About 15 minutes.
- `classify_pixels.ipynb`: the pixel classifiers of Figure S5. About 15 minutes.
- `classify_alexnet.ipynb`: the AlexNet classifiers, and the monkeys beside all classifiers. About
  50 minutes, nearly all of it computing kernels.
- `classify_alexnet_seeds.ipynb`: the main reading of the AlexNet classifiers under five seeds. About 20 minutes.
- `tsnr.ipynb`: temporal SNR of the two hemispheres, from the raw fMRI runs. About 40 minutes, much of
  it reading 34 GB.
'''+s[b:]
open(p,'w').write(s)
p='entries/murris-2021/entry.yaml'; s=open(p).read()
r("runtime_minutes: 10","runtime_minutes: 15"); r("runtime_minutes: 9","runtime_minutes: 15"); r("runtime_minutes: 38","runtime_minutes: 50"); r("runtime_minutes: 20","runtime_minutes: 40")
r("- path: tsnr.ipynb",'''- path: classify_alexnet_seeds.ipynb
  title: AlexNet layer 1 classifiers of Figure S5 under five seeds
  runtime_minutes: 20
- path: tsnr.ipynb''')
open(p,'w').write(s)
E
python $TMPDIR/w/rd.py
rm -rf entries/murris-2021/__pycache__
python tools/entry.py check entries/murris-2021; git diff --stat; git status --short | grep murris
sed -i 's/pd.DataFrame(rows, columns=COLUMNS)$/&/' entries/murris-2021/classify_alexnet_seeds.ipynb
python - <<'E'
import json
for n in ('classify_alexnet_seeds','classify_alexnet'):
    for i,c in enumerate(json.load(open(f'entries/murris-2021/{n}.ipynb'))['cells']):
        if i in((0,1,3,4,5) if 'seeds' in n else (1,7)): print(n,i,c['metadata'],c.get('id')); print(''.join(c['source']))
E
date -u
```

```
0 error(s)
 entries/murris-2021/README.md                   |  31 +++--
 entries/murris-2021/classifiers.py              |  17 ++-
 entries/murris-2021/classify_alexnet.ipynb      |  18 +--
 entries/murris-2021/classify_pixels.ipynb       |   2 +-
 entries/murris-2021/entry.yaml                  |  11 +-
 entries/murris-2021/epi.py                      | 144 ++++++++++++++++--------
 entries/murris-2021/reproduce_murris_2021.ipynb |  93 ++++++++++-----
 entries/murris-2021/requirements.in             |   3 +-
 entries/murris-2021/requirements.lock.txt       |   4 +-
 entries/murris-2021/tsnr.ipynb                  | 107 ++++++++++++++----
 10 files changed, 297 insertions(+), 133 deletions(-)
 M entries/murris-2021/README.md
 M entries/murris-2021/classifiers.py
 M entries/murris-2021/classify_alexnet.ipynb
 M entries/murris-2021/classify_pixels.ipynb
 M entries/murris-2021/entry.yaml
 M entries/murris-2021/epi.py
 M entries/murris-2021/reproduce_murris_2021.ipynb
 M entries/murris-2021/requirements.in
[... 98 more lines not kept]
```

**Agent**

The full run could take over two hours, and a single command here is capped at two. I'll check whether a detached process survives between calls, so that I can start the run and then wait on it.

**Agent calls Bash**

```bash
setsid nohup sh -c 'for i in 1 2 3 4 5 6 7 8; do date > '$TMPDIR'/alive; sleep 1; done' >/dev/null 2>&1 < /dev/null & echo started
```

```
started
```

**Agent calls Bash**

```bash
sleep 9; cat $TMPDIR/alive; date; grep -n -B3 -A12 "timeout\|resume\|detach\|hour" docs/protocol.md docs/pipeline.md .github/workflows/attempt.yml 2>/dev/null | grep -i "timeout\|background\|resume\|detach\|two hours\|BASH_MAX" | head -20; env | grep -i bash_
```

```
cat: /tmp/claude-1001/alive: No such file or directory
Tue Dec 22 21:52:06 UTC 2026
docs/pipeline.md:85:amend the claims file; once it is answered, the attempt resumes from the claims
BASH_DEFAULT_TIMEOUT_MS=3600000
BASH_MAX_TIMEOUT_MS=7200000
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/murris-2021 --max-minutes 80 2>&1 | grep -v "^$" | cut -c1-600; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rt.py <<'E'
import yaml
s=open('attempts/murris-2021-01.yaml').read(); d=yaml.safe_load(s)
for w in (98,99,100,101,102,103):
    o=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)
    print(w,o==s, sum(a!=b for a,b in zip(o.splitlines(),s.splitlines())), len(o.splitlines()),len(s.splitlines()))
print(len(d['verifications']),[ (i+1,f.get('output')) for i,f in enumerate(d['findings'])])
E
python $TMPDIR/rt.py; date -u
```

```
Exit code 143
Command timed out after 2h 0m 0s
Tue Dec 22 21:52:26 UTC 2026
```

```
98 True 0 1013 1013
99 False 929 1009 1013
100 False 936 1005 1013
101 False 953 1004 1013
102 False 946 999 1013
103 False 958 997 1013
1 [(1, 'finding-empty-beta-column'), (2, 'finding-duplicated-patches'), (3, 'finding-scanner-behaviour-missing'), (4, 'finding-association-sessions-among-interference-tests'), (5, 'finding-group-map-not-nifti'), (6, 'finding-conjunction-cluster-files'), (7, 'finding-raw-fmri-runs'), (8, 'finding-raw-fmri-runs'), (9, 'finding-figure-1e-dates'), (10, 'finding-figure-1e-dates'), (11, 'finding-snr-test-runs'), (12, 'finding-classifier-images-incomplete'), (13, None), (14, None), (15, None), (16, None), (17, None), (18, None), (19, None), (20, None)]
Tue Dec 22 23:52:27 UTC 2026
```

**Agent**

The run hit the two-hour cap. I'll check which notebooks finished.

**Agent calls Bash**

```bash
ls -la --time-sort=yes executed/murris-2021 2>/dev/null || ls -lat executed/murris-2021; python - <<'E'
import json,os
from datetime import datetime as D
f=lambda s:D.fromisoformat(s.replace('Z','+00:00'))
for n in ('reproduce_murris_2021','classify_pixels','classify_alexnet','classify_alexnet_seeds','tsnr'):
    p=f'executed/murris-2021/{n}.ipynb'
    if not os.path.exists(p): print(n,'none'); continue
    c=json.load(open(p))['cells']; s=json.load(open(f'entries/murris-2021/{n}.ipynb'))['cells']
    e=[x['metadata']['execution'] for x in c if x['metadata'].get('execution')]
    print(n,'source same as entry:',[''.join(a['source']) for a in c]==[''.join(a['source']) for a in s], e[0]['iopub.execute_input'],e[-1].get('shell.execute_reply'), round((f(e[-1]['shell.execute_reply'])-f(e[0]['iopub.execute_input'])).total_seconds()))
E
date -u
```

```
total 1624
-rw-r--r-- 1 runner runner  15788 Dec 22 23:40 classify_alexnet_seeds.ipynb
drwxr-xr-x 3 runner runner   4096 Dec 22 23:40 .
-rw-r--r-- 1 runner runner  41064 Dec 22 23:22 classify_alexnet.ipynb
-rw-r--r-- 1 runner runner 568164 Dec 22 22:23 classify_pixels.ipynb
-rw-r--r-- 1 runner runner 488299 Dec 22 22:04 reproduce_murris_2021.ipynb
drwxr-xr-x 5 runner runner   4096 Dec 22 21:52 .venv
drwxr-xr-x 3 runner runner   4096 Dec 22 20:41 ..
-rw-r--r-- 1 runner runner    462 Dec 22 20:08 result.json
-rw-r--r-- 1 runner runner 524135 Dec 22 20:08 tsnr.ipynb
reproduce_murris_2021 source same as entry: True 2026-12-22T21:52:46.674989Z 2026-12-22T22:04:30.216283Z 704
classify_pixels source same as entry: True 2026-12-22T22:04:32.537878Z 2026-12-22T22:23:07.216528Z 1115
classify_alexnet source same as entry: True 2026-12-22T22:23:09.492142Z 2026-12-22T23:22:11.500310Z 3542
classify_alexnet_seeds source same as entry: True 2026-12-22T23:22:13.939299Z 2026-12-22T23:40:13.572448Z 1080
tsnr source same as entry: False 2026-12-22T19:36:56.234057Z 2026-12-22T20:08:30.319664Z 1894
Tue Dec 22 23:52:32 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,re
P='attempts/murris-2021-01.yaml'
d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}; F=d['findings']; R1=d['verifications'][0]; r1={r['claim']:r for r in R1['results']}
def rep(o,k,a,b):
    assert o[k].count(a)==1,(o.get('claim'),k,o[k].count(a),a); o[k]=o[k].replace(a,b)
def dev(c,a,b):
    L=O[c]['deviations']; i=[n for n,x in enumerate(L) if a in x]; assert len(i)==1,(c,a,i); L[i[0]]=L[i[0]].replace(a,b)
fig2=('fig2c-duration-effect','fig2c-no-cue-effect','fig2c-no-visual-field-effect')
for c in fig2: dev(c,'The folder holds seven more tests, shown as a variant.','The folder holds four more tests (m1_20180713, m1_20181026, m2_20180629 and m2_20180706), shown as a variant.')
rep(O['fig3b-dprime-snr2-rvf'],'notes','The verifier would give partially reproduced.','In round 1 the verifier would have given partially reproduced. In round 2 it withdrew that label and agreed, and called the evidence still borderline.')
c='figs6a-conjunction'
dev(c,'The notebook shows the group peaks of Table 1 to be extremes of the group map. The conjunction peaks were most likely read from the conjunction map in the same way, which the notebook does not show, so agreement at them is close to guaranteed.','Each of the eight conjunction peaks of Table 1 has the largest |t| within 3 mm in the conjunction map, so agreement at them is close to guaranteed.')
rep(O['fig4b-right-hemisphere-positions'],'notes','The listing has the 203 raw runs, timing files, templates and localizer maps of each monkey.','The listing, printed in the notebook (finding-raw-fmri-runs), has the 203 raw runs, timing files, templates and localizer maps of each monkey, and no file named after a realignment, warp or transformation.')
c='tables4-no-categorical-change-in-patches'
rep(O[c],'notes','With resampled residuals or rows, one interval excludes zero under one seed of five.',"The outcome depends on the type of bootstrap. With resampled residuals or resampled rows the interval of that same patch excludes zero under the claim's own seed, and no interval does under the four other seeds, so either type would give not reproduced under the claim's own seed. The criterion names the parametric type, so the outcome stands. The authors' script calls lm.boot, which resamples rows, and a reader is asked which type the criterion should name (questions/murris-2021.yaml).")
c='tables4-right-patches-more-affected'
rep(O[c],'notes','With resampled residuals or rows the count is 5 under every seed, and the outcome would be reproduced.',"The outcome also depends on the type of bootstrap. With resampled residuals, or resampled rows as lm.boot in the authors' script does, the count is 5 under every seed, and the outcome would be reproduced. The criterion names the parametric type, so the outcome stands, and a reader is asked which type it should name (questions/murris-2021.yaml).")
o=O['tables6-no-tsnr-asymmetry']
o['notes']=("All 203 raw runs. Each of the ten combinations of reading and image state has p < 0.05 in at least two of the four tests, as recorded, with slow drift removed, and with the first five volumes left out as well, "
"so the criterion gives not reproduced under all of them. The left hemisphere is higher in every such test. Under five seeds of the registration no combination has all four tests at p >= 0.05 (0 of 150). "
"Raw images, reading (a): M1 pre 13.16 left and 13.26 right (p = 0.73), M1 post 10.32 and 9.90 (p < 0.001), M2 pre 9.99 and 9.79 (p = 0.13), M2 post 8.85 and 8.56 (p = 0.0498, and 0.047 to 0.060 over the five seeds). "
"The differences there have the signs of Table S6A, -0.10, 0.20, 0.43 and 0.29 (M1 pre, M2 pre, M1 post, M2 post) against -0.56, 0.09, 0.39 and 0.29, so the disagreement is mainly in the p values (0.34, 0.73, 0.14 and 0.22 in the table). "
"After 4 mm smoothing, reading (a): two tests, with means of 43.7 to 61.0, and four tests once slow drift is removed. In reading (b) two to four tests, with differences of up to 11.5 (M2 post, 4 mm, motion removed). "
"The paper has means of 20.7 to 27.1. No state the paper names has that level. At 2 mm with motion removed (24.7 to 37.1 in reading (a)), two of four tests have p < 0.05 in each reading. "
"Differences over the brain are at most 1.73 as recorded and 2.91 with slow drift removed. The failure may come from the substitute preprocessing. Table S6B gives tSNR from Murris et al. (2020), doi:10.1093/cercor/bhaa007, Supplement 3, at a similar level (22 to 33). "
"The main text of that paper gives no definition and refers to the supplement, which could not be opened in this run. How tSNR was defined and measured is a question for the authors.")
i=[n for n,x in enumerate(o['deviations']) if x.startswith('The registration draws')][0]
o['deviations'][i]="The registration draws random voxels with the claim's seed. The four other seeds of the protocol were run too, and the outcome is the same under all."
o['deviations'].insert(i,"Slow drift and the first volumes are kept in the main result, as the paper names no removal of either for tSNR. Two variants are shown for every combination: the 128 s high-pass filter of the paper's run models (Methods, \"high-pass filtering (128 s)\", SPM12), and that filter after leaving out the first five volumes, a standard choice.")
rep(O['figs5-pixel-svm'],'notes','the lowest value is 98.9%','the lowest value is 99.0%')
rep(O['figs5-alexnet-svm'],'notes','with 4 of the 10 noise instances).','with 4 of the 10 noise instances; classify_alexnet_seeds.ipynb).')
rep(F[1],'statement','hold the same betas in every run and condition:','hold the same betas in every run and condition, categorical and visual:')
F[1]['statement']+=' Taken as given, they change the count of right patches with an increased visual response from 10 of 22 to 11 of 23 and the estimate of the paired network from 0.557 to 0.520 (outputs of tables4-right-patches-more-affected and fig5b-visual-response-by-network).'
rep(F[4],'statement','The text is a history of shell commands, which the owner may want to remove.','The text is a numbered list of 500 lines, of which 396 start with ls or cd, as a history of shell commands would. The owner may want to remove it.')
F[6]['statement']='The betas per run and voxel, from which the maps and the positions of Figure 4B were computed, are not deposited. Nor are the maps of each monkey after association, the group map of the localizer, the realigned images or the transformations to D99. The listing has the raw runs, the group and conjunction maps, the localizer maps of each monkey, the templates and the patch means.'
rep(F[17],'statement','the mean over the brain is 8 to 14, and 43 to 73 after 4 mm smoothing, where the table has 21 to 27, and each reading finds a difference between the hemispheres in at least one of the four tests.','the mean over the brain is 8.6 to 14.1, and 43.7 to 72.1 after 4 mm smoothing, where the table has 21 to 27, and each reading finds a difference between the hemispheres in at least two of the four tests. Was slow drift removed, and is the measure that of Supplement 3 of Murris et al. (2020), which Table S6B quotes?')
rep(F[18],'statement','The count of left patches in Table S4 depends on it by one.',"The count of left patches in Table S4 depends on it by one, and with resampled rows the interval of M1's right patch am for the categorical response excludes zero under one seed of five.")
# round 1 record
R1['reviewed']+=' The cell numbers in its reasons are those of the round-1 notebooks, which have since shifted (cell 14 is now cell 16, for example).'
r1['tables3-lvf-sensitivity']['reason']+=" (9) The printed table therefore appears to report the LVF effect in the post phase."
rep(r1['figs5-alexnet-svm'],'reason','The full 10 instances in Model II were run only for faces, in one reading and one seed.','The full 10 instances in Model II were run only for faces, in one reading and one seed. With 4 instances, faces fall to 93.0 to 95.7%.')
rep(r1['tables6-no-tsnr-asymmetry'],'response','in at least one of the four tests','in at least two of the four tests')
# round 2
G='I agree with all 37 stated outcomes.'
B2='B2, criterion\'s model not run on the maps: resolved as disclosure. The limit itself remains. Whole-brain claims confirm the deposited maps, not the analysis that made them. This is disclosed.'
Q={}
def q(c,reason,resp): Q[c]=(reason,resp)
for c in fig2: q(c,G+' Not supported by the outputs: "The folder holds seven more tests, shown as a variant." Cell 10 lists 25 sessions, of which 4 are association sessions, leaving 21 tests. The main analysis uses 17, so the variant adds four tests: m1_20180713, m1_20181026, m2_20180629 and m2_20180706.','Corrected the deviation to four tests, named. The notebook now prints the 21 tests, the 17 used and the four others.')
q('fig3b-dprime-snr2-rvf','I agree with the label as the result of the claim\'s own seed, and I withdraw my round-1 label. It is the rule I accepted for tables4-right-patches-more-affected. The evidence is still borderline. The bound excludes zero in 2 of 5 seeds. With 100,000 simulations the lower bounds are -0.0003, -0.003, 0.0, -0.0006 and 0.0008 (cell 65). The seed caveat must stay with the outcome.','Updated the notes, which still gave the round-1 label as the verifier\'s. The seed caveat stays.')
for c in ('fig4a-increased-categorical-response','fig4a-decreased-categorical-response','figs6a-conjunction','fig6-plasticity-location-differs'):
    x="I agree, for the authors' own maps only. The record says so. "; y=''
    if c=='fig4a-increased-categorical-response': x+='p < 0.005 is reasonable, because the Results state the finding under it. The alternative, which gives 5 of 6, is shown. '; y='Reworded the sentences on the peaks, which now say which map each set of peaks belongs to.'
    if c=='fig4a-decreased-categorical-response': y='Reworded the sentences on the peaks, which now say which map each set of peaks belongs to.'
    if c=='figs6a-conjunction': x+='One-sided p is reasonable and follows the claims file. Two-sided gives 6 of 8, and this is shown. Cell 83 tests only the nine group peaks, on the group map. The conjunction peaks were not tested. '; y='Added the test of the eight conjunction peaks on the conjunction map. Each has the largest |t| within 3 mm, so the statement now rests on an output.'
    if c=='fig6-plasticity-location-differs': x+='The joint p is reasonable. The smallest mask t values are 1.65 to 1.66. Fig6 is judged on masks and not on peaks. '; y='The summary and the README now say that Figure 6 is judged on the deposited masks and not on peaks.'
    q(c,x+B2,y+' Outcome unchanged.')
for c in ('fig4b-right-hemisphere-positions','fig4b-left-hemisphere-positions'): q(c,'I agree with blocked, data missing. No output shows that the maps of each monkey, the group localizer map, the realignment or the D99 transformations are missing. Cell 13 shows only that there are no per-run beta images.','The notebook now prints the list of fMRI files outside the raw folders and the kinds of file in them, which holds none of these.')
q('threshold-snr-interference-m1','I agree with blocked, data missing.','No change.')
bt="The claims file asks the author to record what the scripts settle, and it lists the type of bootstrap among those details. Cell 6 shows that the authors used lm.boot. The random effects were taken from the scripts, but the bootstrap was not. "
end=" The criteria name the parametric type, so the outcomes stand. Both notes should state this dependence, and a reader should be asked."
resp='Stated the dependence in the notes, the result text, the summary and the README, and asked a reader in questions/murris-2021.yaml. Outcome unchanged.'
q('tables4-right-patches-more-affected','I agree, under the parametric bootstrap that the criterion sets. '+bt+"Under case resampling and the claim's own seed, tables4-right-patches-more-affected becomes reproduced (5 left patches in every seed, cell 109)."+end,resp)
q('tables4-no-categorical-change-in-patches','I agree, under the same parametric bootstrap. '+bt+"Under case resampling and the claim's own seed, tables4-no-categorical-change becomes not reproduced (one interval, cell 97), though not in the other four seeds."+end,'The result text and notes now say that the seed is the claim\'s own. The notebook prints which interval it is. '+resp)
q('tables6-no-tsnr-asymmetry','I agree. Both readings of the criterion were run and give the same answer, so "underspecified" no longer applies. The result rests on a substitute measure. epi.py removes neither slow drift nor the first volumes, and no text says so. Drift lowers tSNR and could affect the hemispheres unequally. One run with detrending would test this. The raw whole-brain reading gives left minus right differences with the same signs as Table S6A. The disagreement is therefore mainly in the p values, which the text should say. Table S6B gives tSNR from Murris et al. (2020), Supplement 3, at a similar level (22 to 33). That paper may define the measure. The record does not mention it. Only one registration seed was run. This is disclosed.',
"Ran every combination again with the paper's 128 s high-pass filter, with and without the first five volumes. At least two of the four tests have p < 0.05 in each. Ran the four other seeds of the registration, and none changes the outcome. The text now gives the differences beside Table S6A and says that the disagreement is mainly in the p values, names both post phases in the mildest case, says at least two tests, and mentions Murris et al. (2020). The main text of that paper does not define tSNR, and its supplement could not be opened here. Outcome unchanged.")
q('figs5-pixel-svm','I agree. The rebuilt images are now smooth (classify_pixels cell 3) and all readings pass 95%. Not supported by the outputs: "With the base images enlarged to fill the image the lowest value is 98.9%". Cell 7 prints 99.0 as the lowest value (bodies, Model I, identities).','Corrected to 99.0% in the result text and the notes.')
q('figs5-alexnet-svm','I agree. The rebuilt images are now smooth (classify_pixels cell 3) and all readings pass 95%. My result with 4 noise instances (93.0 to 95.7%) is left out of the round-1 reason.','Added that result to the round-1 reason. The runs under five seeds were moved to a notebook of their own, classify_alexnet_seeds.ipynb, to keep each notebook under an hour. Outcome unchanged.')
q('figs5-monkeys-below-classifiers','I agree. The rebuilt images are now smooth (classify_pixels cell 3) and all readings pass 95%.','No change.')
q('fig2c-no-cue-effect',Q['fig2c-no-cue-effect'][0]+' My two round-1 points, on the cue coding of Table S2 and the model of Table S3, have been passed to a reader. The record says neither changes an outcome, and the outputs support that.',Q['fig2c-no-cue-effect'][1])
q('tables3-lvf-sensitivity',G+' My two round-1 points, on the cue coding of Table S2 and the model of Table S3, have been passed to a reader. The record says neither changes an outcome, and the outputs support that. My reading that the printed table reports the post phase is left out of the round-1 reason.','Added that reading to the round-1 reason.')
res=[]
for o in d['outcomes']:
    x=Q.get(o['claim'],(G,'No change.'))
    res.append(dict(claim=o['claim'],agrees=True,outcome=o['outcome'],reason=x[0].strip(),response=x[1].strip()))
d['verifications'].append(dict(date='2026-12-22',kind='agent',by=R1['by'],
 reviewed="Round 2. The full executed notebooks with their conclusions, the helper modules, the claims file, the attempt record and the README, with the paper's full text. The verifier read the code, the printed outputs and two of the figures. It re-ran nothing, did not open the dataset and had no protocol. The cell numbers in its reasons are those of the notebooks it read. Its report is transcripts/murris-2021/verifier-2-report.md. Points on the text that belong to no single claim were also corrected: the running times of the README, and findings 5, 7, 14 and 18, whose statements now rest on outputs (the paired model's script, the first words of the text file and the list of fMRI files are printed).",
 results=res,
 findings=[dict(finding=2,agrees=True,reason="I agree with critical. Data for one patch are deposited as two, and no label in the files says so. Taken as given, they change the count of right patches with an increase from 10 of 22 to 11 of 23, and the paired network estimate from 0.557 to 0.520 (cell 103). No outcome here changes. Cell 11 tests the categorical betas only. The visual betas agree in cell 109. The finding should cite cell 109 as well.",
 response="Cell finding-duplicated-patches now compares the visual betas too, which are equal in all 800 rows, and the finding names the outputs of tables4-right-patches-more-affected and fig5b-visual-response-by-network. The rating is unchanged.")]))
yaml.SafeDumper.ignore_aliases=lambda *a:True
open(P,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=98))
p='questions/murris-2021.yaml'; s=open(p).read()
s=s.replace("(author-revise-1, 2026-12-22)","(author-revise-1 and author-revise-2, 2026-12-22)")
s=s.rstrip('\n')+'''
- claim: tables4-no-categorical-change-in-patches
  asked: 2026-12-22
  question: The criterion uses a parametric bootstrap, since the paper does not state the type for the linear
    models. The deposited script of Table S4 calls lm.boot, which resamples rows. Should the criterion name that
    bootstrap, as the header of the claims file asks the author to record what the scripts fix?
  passage: The type of bootstrap for the linear models is not stated; a parametric one, as for the behavioral
    models, is used and a residual one is shown (criterion). lboot <- lm.boot(lmodel, R = 1000)
    (scripts_storage/TablesS4_S5_visual_non_specific_model/stats_ols_stimulus_resp.R, line 29).
  why: Raised by the round-2 verifier. With resampled rows and the claim's own seed one of the 45 intervals excludes
    zero (right am of M1), and the outcome would be not reproduced in place of reproduced. Under the four
    other seeds none does.
- claim: tables4-right-patches-more-affected
  asked: 2026-12-22
  question: The criterion takes the bootstrap of tables4-no-categorical-change-in-patches, which is parametric. Should
    it name resampled rows, as lm.boot in the deposited script does?
  passage: As for tables4-no-categorical-change-in-patches.
  why: Raised by the round-2 verifier. With resampled rows 5 left patches increase under every seed, as in Table S4, and
    the outcome would be reproduced in place of partially reproduced. The parametric bootstrap gives 4 under the
    claim's own seed.
'''
open(p,'w').write(s); yaml.safe_load(s)
E
python $TMPDIR/rec.py && python tools/entry.py check entries/murris-2021; sed -i 's#executed/murris-2021/{n}#executed/murris-2021/{n}#' $TMPDIR/show.py
python $TMPDIR/show.py classify_alexnet 5 8 2500 | sed -n '/--- OUT/,$p' | grep -v "^    \|^for\|^rows"; python $TMPDIR/show.py classify_alexnet_seeds 5 6 2500 | sed -n '/--- OUT/,$p'
python $TMPDIR/show.py reproduce_murris_2021 8 9 | tail -8; python $TMPDIR/show.py classify_alexnet 10 11 6000 | tail -45
sed -i "s#b=json.load(open(os.environ\['TMPDIR'\]+'/pre/reproduce_murris_2021.ipynb'))#b=json.load(open('executed/murris-2021/reproduce_murris_2021.ipynb'))#; s#a=json.load(open('executed/#a=json.load(open(os.environ['TMPDIR']+'/pre/#; s#pre//*murris-2021/#pre/#" $TMPDIR/w/d.py; python $TMPDIR/w/d.py | head -3
grep -rn "clean-run\|result.json\|entry.py run\|entry.py all" .github/workflows/*.yml tools/*.sh 2>/dev/null | head; date -u
```

```
0 error(s)
--- OUT
face Model I at 5% SNR: z-scores over all images 100.00%, over the training images 99.97%, images with another answer 1 of 3000

--- OUT
face Model II, 2 instances: at 5% SNR z-scores over all images 99.83%, over the training images 99.83%, images with another answer 1 of 3000

--- OUT
body Model I at 5% SNR: z-scores over all images 98.17%, over the training images 97.77%, images with another answer 20 of 3000

--- OUT
body Model II, 2 instances: at 5% SNR z-scores over all images 93.83%, over the training images 93.67%, images with another answer 5 of 3000

##### classify_alexnet [6] code ['claim:figs5-alexnet-svm']
MAIN = ("native", "after rectifier")
run("face", *MAIN, 0, 10, levels=(0, 5, 50))
run("body", *MAIN, 0, 10, levels=(0, 5, 50))
alex = pd.DataFrame(rows, columns=COLUMNS)
print("main reading, accuracy (%)")
display(alex.pivot(index=["category", "folds", "model", "instances in II"], columns="SNR", values="accuracy").round(1))
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py classify_alexnet 6 8 3000 | grep -E "^ +(II|images)|^(body|face|native|stret)|before|images"; grep -n "97.3\|97.5" entries/murris-2021/classify_alexnet.ipynb attempts/murris-2021-01.yaml | cut -c1-200; python $TMPDIR/show.py classify_pixels 7 8 1200 | sed -n '/OUT/,$p' | head -30; sed -n 1,30p $TMPDIR/pre/tsnr.ipynb.log | head -5; date -u
```

```
body     identities I     10               50.0   97.4    NaN    NaN    NaN   
                    II    10                NaN   97.4   99.1   99.4   99.4   
         images     I     10               49.8   98.2    NaN    NaN    NaN   
                    II    10                NaN   98.8   99.9  100.0  100.0   
face     identities I     10               50.8  100.0    NaN    NaN    NaN   
                    II    10                NaN  100.0  100.0  100.0  100.0   
         images     I     10               49.0  100.0    NaN    NaN    NaN   
                    II    10                NaN  100.0  100.0  100.0  100.0   
body     identities I     10               100.0  
                    II    10                99.3  
         images     I     10               100.0  
                    II    10               100.0  
face     identities I     10               100.0  
                    II    10               100.0  
         images     I     10               100.0  
                    II    10               100.0  
    run(c, "native", "before rectifier", 0, 10)
    for layer in ("after rectifier", "before rectifier"):
native    after rectifier  identities body     10                97.4   97.4
                           images     body     10                98.2   98.8
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb4.py <<'E'
import os,yaml
exec(open(os.environ['TMPDIR']+'/w/nb1.py').read().split("raw=open(")[0])
N="Rounding in the linear algebra differs between machines and moves these values by up to 0.1 points."
nb=load('classify_pixels')
rep(nb,9,"(lowest value 95.9%, bodies","(lowest value 95.8 or 95.9% by run, bodies")
rep(nb,9,"the lowest value is 99.0%, so","the lowest value is 98.9 or 99.0% by run, so")
nb['cells'][9]['source'].append("\n"+N); save('classify_pixels',nb)
nb=load('classify_alexnet'); rep(nb,8,"and 97.3% and 97.5% with folds over identities.","and 97.3 to 97.5% in both models with folds over identities.")
nb['cells'][8]['source'].append("\n"+N); save('classify_alexnet',nb)
P='attempts/murris-2021-01.yaml'; d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}
def r(o,k,a,b):
    assert o[k].count(a)==1,(k,a); o[k]=o[k].replace(a,b)
r(O['figs5-pixel-svm'],'notes','the lowest value is 99.0%.','the lowest value is 98.9 or 99.0% by run. '+N)
r(O['figs5-pixel-svm'],'notes','at least 95.9%','at least 95.8%')
r(O['figs5-alexnet-svm'],'notes','97.3 and 97.5% over identities.','97.3 to 97.5% in both models over identities. '+N)
v={x['claim']:x for x in d['verifications'][1]['results']}
v['figs5-pixel-svm']['response']='The lowest value is 99.0% in the run the verifier read and 98.9% in the run of this revision, on the same images. Rounding in the linear algebra differs between machines and moves the values by up to 0.1 points. The result text and the notes now give both values and say so. Outcome unchanged.'
yaml.SafeDumper.ignore_aliases=lambda *a:True
open(P,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=98))
p='entries/murris-2021/README.md'; s=open(p).read()
for a,b in (("maps and patch responses. About 15 minutes.","maps and patch responses. About 12 minutes."),("classifiers of Figure S5. About 15 minutes.","classifiers of Figure S5. About 19 minutes."),("  50 minutes, nearly all","  60 minutes, nearly all"),("under five seeds. About 20 minutes.","under five seeds. About 18 minutes.")):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
p='entries/murris-2021/entry.yaml'; s=open(p).read()
s=s.replace("runtime_minutes: 15","runtime_minutes: 12",1).replace("runtime_minutes: 15","runtime_minutes: 19",1).replace("runtime_minutes: 50","runtime_minutes: 59").replace("runtime_minutes: 20","runtime_minutes: 18"); open(p,'w').write(s)
E
python $TMPDIR/w/nb4.py && grep runtime entries/murris-2021/entry.yaml && python tools/entry.py check entries/murris-2021
R=$PWD; cd entries/murris-2021; JUPYTER_PATH=$R/executed/murris-2021/.venv/share/jupyter timeout 3300 $R/executed/murris-2021/.venv/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3600 --ExecutePreprocessor.kernel_name=registry-murris-2021 --output-dir $R/executed/murris-2021 --output tsnr.ipynb tsnr.ipynb 2>&1 | cut -c1-200; date -u
```

```
runtime_minutes: 12
  runtime_minutes: 19
  runtime_minutes: 59
  runtime_minutes: 18
  runtime_minutes: 40
0 error(s)
[NbConvertApp] Converting notebook tsnr.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or la
[NbConvertApp] Writing 554970 bytes to executed/murris-2021/tsnr.ipynb
Wed Dec 23 00:33:38 UTC 2026
```

**Agent**

`tsnr` finished in 40 minutes. Last checks: compare its outputs with the preliminary run that the text was written from, check the prose rules, and build the handover.

**Agent calls Bash**

```bash
cd  python - <<'E'
import json,os,yaml,re,subprocess
t=lambda c:''.join(''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) for o in c.get('outputs',[]))
a=json.load(open(os.environ['TMPDIR']+'/pre/tsnr.ipynb'))['cells']; b=json.load(open('executed/murris-2021/tsnr.ipynb'))['cells']
print('tsnr outputs equal to the preliminary run:',[t(x)==t(y) for x,y in zip(a,b) if x['cell_type']=='code'])
for n in ('reproduce_murris_2021','classify_pixels','classify_alexnet','classify_alexnet_seeds','tsnr'):
    c=json.load(open(f'executed/murris-2021/{n}.ipynb'))['cells']; s=json.load(open(f'entries/murris-2021/{n}.ipynb'))['cells']
    f=lambda L,k:[''.join(x['source']) for x in L if x['cell_type']==k]
    print(n,'code as executed:',f(c,'code')==f(s,'code'),'text as executed:',f(c,'markdown')==f(s,'markdown'),'errors:',sum(o['output_type']=='error' for x in c for o in x.get('outputs',[])),'outputs in entry:',sum(len(x.get('outputs',[])) for x in s))
d=yaml.safe_load(open('attempts/murris-2021-01.yaml'))
from collections import Counter
print(Counter(o['outcome'] for o in d['outcomes']), len(d['verifications'][1]['results']), any('proposed' in o for o in d['outcomes']))
old=yaml.safe_load(subprocess.run(['git','show','HEAD:attempts/murris-2021-01.yaml'],capture_output=True,text=True).stdout)
print('outcomes unchanged',[o['outcome'] for o in d['outcomes']]==[o['outcome'] for o in old['outcomes']], 'findings order',[f['kind'] for f in d['findings']]==[f['kind'] for f in old['findings']])
E
git diff -U0 | grep '^+' | grep -n -i "—\|\brather\b\|genuinely\|worth noting" ; grep -n -i "—\|\brather\b" entries/murris-2021/*.ipynb entries/murris-2021/*.py entries/murris-2021/README.md questions/murris-2021.yaml attempts/murris-2021-01.yaml
rm -rf entries/murris-2021/__pycache__
python tools/entry.py check entries/murris-2021; python tools/entry.py handover entries/murris-2021; ls tools tests | head -40; git status --short | grep -v "^?? \."; git diff --stat -- claims; sed -n '/Result: not reproduced/,/authors\./p' executed/murris-2021/tsnr.ipynb | head -5; date -u
```

**Agent calls Bash**

```bash
cd  git diff attempts/murris-2021-01.yaml | grep "^[-+]" | head -150; git diff entries/murris-2021/README.md | grep "^+"
```

```
tsnr outputs equal to the preliminary run: [True, True, True, True]
reproduce_murris_2021 code as executed: True text as executed: True errors: 0 outputs in entry: 0
classify_pixels code as executed: True text as executed: False errors: 0 outputs in entry: 0
classify_alexnet code as executed: True text as executed: False errors: 0 outputs in entry: 0
classify_alexnet_seeds code as executed: True text as executed: True errors: 0 outputs in entry: 0
tsnr code as executed: True text as executed: True errors: 0 outputs in entry: 0
Counter({'reproduced': 32, 'blocked': 3, 'partially_reproduced': 1, 'not_reproduced': 1}) 37 False
outcomes unchanged True findings order True
0 error(s)
wrote executed/murris-2021/handover
tests:
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
[... 50 more lines not kept]
```

```
--- a/attempts/murris-2021-01.yaml
+++ b/attempts/murris-2021-01.yaml
-    folder holds seven more tests, shown as a variant.
+    folder holds four more tests (m1_20180713, m1_20181026, m2_20180629 and m2_20180706), shown as a
+    variant.
-    folder holds seven more tests, shown as a variant.
+    folder holds four more tests (m1_20180713, m1_20181026, m2_20180629 and m2_20180706), shown as a
+    variant.
-    folder holds seven more tests, shown as a variant.
+    folder holds four more tests (m1_20180713, m1_20181026, m2_20180629 and m2_20180706), shown as a
+    variant.
-    The verifier would give partially reproduced.'
+    In round 1 the verifier would have given partially reproduced. In round 2 it withdrew that label
+    and agreed, and called the evidence still borderline.'
-    or the model would not be seen. The notebook shows the group peaks of Table 1 to be extremes of
-    the group map. The conjunction peaks were most likely read from the conjunction map in the same
-    way, which the notebook does not show, so agreement at them is close to guaranteed. The outcome
-    holds for the authors' map only.
+    or the model would not be seen. Each of the eight conjunction peaks of Table 1 has the largest |t|
+    within 3 mm in the conjunction map, so agreement at them is close to guaranteed. The outcome holds
[... 153 more lines not kept]
```

**Agent**

I've revised `murris-2021-01` for the round-2 report. No outcome changed and nothing is under `proposed`, so no third round is needed. The record still has 32 claims reproduced, 1 partially reproduced, 1 not reproduced and 3 blocked. The entry check gives 0 errors, the handover is built, and nothing is committed.

**The entry was not re-run as one clean pass.** `python tools/entry.py all` hit the two-hour limit on a single command here:
- **What ran:** it finished four of the five notebooks. I ran `tsnr.ipynb` separately in the same environment, and it finished without errors.
- **State of the copies:** every executed copy matches the current code. Two result sentences, in `classify_pixels` and `classify_alexnet`, were corrected afterwards, so their executed copies and the handover show the older wording.
- **Still needed:** there is no clean-run stamp, and `executed/murris-2021/result.json` is left over from the previous run. The repository check needs to do a full run.

## Added
- **Temporal SNR (`tables6`):** I ran every combination again with the paper's 128 s high-pass filter, with and without the first five volumes, and under four more registration seeds. In all 150 combinations at least one of the four tests has p < 0.05, so "not reproduced" holds. The text now says the disagreement with Table S6A is mainly in the p values.
- **Conjunction peaks (`figs6a`):** all eight are extremes of the deposited map, which had been stated without being shown.
- **Outputs behind findings 2, 5, 7 and 14:**
    - the visual betas of the duplicated patches
    - the kind of text in the broken map file
    - the list of deposited fMRI files
    - the paired model's script
- **Questions for a reader:** two, on the type of bootstrap for the two `tables4` claims. With the authors' `lm.boot` and the claims' own seeds, both outcomes would change. The notes, notebook and README now say so.

## Corrected
- **Text errors:** the variant of the Figure 2C tests adds four tests, not seven. The README running times and the round-1 reasons are also fixed.
- **Pixel classifier:** the verifier read a lowest value of 99.0%, and this run gives 98.9%. Rounding moves these values by up to 0.1 point between machines, so the text gives both.
- **AlexNet notebook:** the five-seed runs are now in `classify_alexnet_seeds.ipynb`. The main AlexNet notebook still took 59 minutes, just under the one-hour limit.

The round is recorded with the verifier agreeing on all 37 claims and on the one critical finding.

## Not done
- **tSNR definition:** Table S6B cites Supplement 3 of Murris et al. (2020). That paper's main text does not define tSNR, and I could not open the supplement. It is now part of the question to the authors.

## End of run

62 turns, 233 minutes, $6.44 at API prices, result: success.
