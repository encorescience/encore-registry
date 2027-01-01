# bursley-2016 · author-revise-1 · run 52853758877

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git status --short | head; ls; ls -R entries/bursley-2016 paper transcripts/bursley-2016 | head -80; cat transcripts/bursley-2016/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3289c236-82bd-4e2c-94ec-2b0959d022dd/tool-results/bi6n76utf.txt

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
Wed Dec 30 22:47:39 UTC 2026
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
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,330p docs/protocol.md
```

```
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

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 266 more lines not kept]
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
cat entries/bursley-2016/README.md entries/bursley-2016/entry.yaml entries/bursley-2016/offline.py; ls attempts attempts/bursley* executed questions claims | grep -v '^$' | head -60; ls ~/work /mnt 2>/dev/null; df -h . ; nproc; free -g
```

```
<persisted-output>
Output too large (36.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3289c236-82bd-4e2c-94ec-2b0959d022dd/tool-results/boagx91yl.txt

Preview (first 2KB):
# Bursley, Nestor, Tarr & Creswell (2016) from OpenNeuro ds000168

Tests the findings of [Bursley et al. (2016)](https://doi.org/10.1371/journal.pone.0127522) on
[OPENNEURO:ds000168](https://openneuro.org/datasets/ds000168/versions/1.0.0), snapshot 1.0.0: block
fMRI and accuracy scores of 35 subjects who learned the names of fictitious animals and were tested at
once or after a two-minute vocabulary task.

| Claim | Outcome |
|---|---|
| Recall is better after the distractor task (8.73 against 7.94 of 16) | Reproduced |
| Vocabulary accuracy does not differ between the two tasks | Reproduced |
| Vocabulary reaction time does not differ | Blocked: data missing |
| Encoding activates PrC, left MFG, left DLPFC and right precentral gyrus | Partially reproduced (assumption) |
| Peak t-values and cluster sizes of Table 1 | Not reproduced |
| Left DLPFC patterns discriminate the two vocabulary tasks | Not reproduced |
| PrC patterns discriminate them | Not reproduced |
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
tail -n +38 entries/bursley-2016/README.md; cat entries/bursley-2016/entry.yaml; wc -l entries/bursley-2016/offline.py; ls attempts; ls attempts/bursley-2016-01.yaml; ls -la executed executed/*  questions claims | head -60; ls /mnt 2>/dev/null; df -h . ; nproc; free -g
```

```
- `reproduce_bursley_2016.ipynb`: the analysis. It takes about 17 minutes on 4 CPUs, most of it
  registration, and streams 3.7 GB.
- `offline.py`: loading, labelling of the blocks, realignment, normalization, first and second level,
  and the pattern analyses. Other notebooks on this dataset can import it.
schema_version: 1
name: bursley-2016
type: reproduction
title: Offline processing during associative learning (Bursley et al. 2016)
description: Tests the findings of Bursley, Nestor, Tarr and Creswell (2016) on OpenNeuro ds000168, which
  holds fMRI and accuracy scores of 35 subjects who learned names of fictitious animals. It compares
  recall after a distractor task and at once, maps encoding against baseline, and classifies activity
  patterns in the two vocabulary tasks and during encoding. The preprocessing follows the source of
  SPM8 in Python, with ANTs for the normalization.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_bursley_2016.ipynb
  title: Reproducing Bursley et al. (2016) from OpenNeuro ds000168
  runtime_minutes: 18
helpers:
[... 915 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,420p entries/bursley-2016/offline.py
```

**Agent calls Bash**

```bash
sed -n 420,1000p entries/bursley-2016/offline.py
```

```
R = resels(mask.reshape(SHAPE), fwhm)
    u_rf = brentq(lambda u: (R * ec_t(u, df)).sum() - alpha, 3, 30)
    u_bonf = stats.t.isf(alpha / mask.sum(), df)
    u = min(u_rf, u_bonf)
    lab, m = ndimage.label(np.nan_to_num(t).reshape(SHAPE) > u, structure=ndimage.generate_binary_structure(3, 2))
    lab = lab.ravel()                                                             # 18-neighbours, as spm_bwlabel
    rows = []
    for i in range(1, m + 1):
        v = np.flatnonzero(lab == i)
        p = v[np.argmax(t[v])]
        rows.append(dict(cluster=i, k=len(v), t=t[p], x=GRID_XYZ[p, 0], y=GRID_XYZ[p, 1], z=GRID_XYZ[p, 2]))
    tab = pd.DataFrame(rows, columns=["cluster", "k", "t", "x", "y", "z"])
    tab = tab[tab.k > k_min].sort_values("t", ascending=False).reset_index(drop=True)
    return dict(t=t, mask=mask, df=df, u=u, u_rf=u_rf, u_bonf=u_bonf, fwhm_mm=fwhm * 3, table=tab, label=lab)


def local_maxima(t, u):
    v = np.where(np.isfinite(t), t, -np.inf).reshape(SHAPE)
    return np.flatnonzero(((ndimage.maximum_filter(v, footprint=np.ones((3, 3, 3))) == v) & (v > u)).ravel())

[... 241 more lines not kept]
```

```
"""Loading and measures for OpenNeuro ds000168, snapshot 1.0.0 (Bursley et al. 2016, doi:10.1371/journal.pone.0127522).

The paper used SPM8 in MATLAB, which cannot be installed from a Python lock file. This module follows the published
source of SPM8 (github.com/spm/spm8 at commit SPM8_COMMIT) for the steps it re-implements, and takes the template from
it. Where each parameter comes from:

- realignment to the first image, 8 mm smoothing, six motion regressors, epochs, fixation as the implicit baseline,
  FWE P < 0.05 voxelwise, more than 20 voxels, spheres of 15 mm, 4 volumes dropped, d': the claims' criteria (Methods).
- realignment details (5 mm smoothing, 4 mm sampling, 2nd-degree splines), trilinear resampling, bounding box of the
  normalized images, HRF, 128 s high-pass, AR(1) by ReML, 0.8 masking threshold, grand mean of 100, random field
  theory: the SPM8 defaults (the criterion of fig3-encoding-clusters names them as the standard choice). At 3 mm the
  SPM8 default bounding box gives a grid on which all four peaks of Table 1 lie.
- coregistration (rigid, mutual information) and normalization (affine and SyN) use ANTs in place of SPM8's
  unified segmentation. This is a substitution, recorded as a deviation. The target is SPM8's own canonical/avg152T1.nii.
"""
import gzip
import hashlib
import io
import json
import os
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/bursley-2016.yaml
```

```
# Claims for Bursley, Nestor, Tarr & Creswell (2016), PLOS ONE 11(4):e0127522, "Awake, Offline
# Processing during Associative Learning", doi:10.1371/journal.pone.0127522, on OpenNeuro
# ds000168.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: the version of record as served by PubMed Central (PMC4847934, JATS flattened to
# text), in paper/10.1371-journal.pone.0127522.txt, with its Methods, Results, legends and
# Table 1. The publisher's JATS XML was searched for a supplement and for code: it lists neither.
# Its data availability statement gives only https://openfmri.org/dataset/ds000168/. The publisher's
# images of Figures 2 and 4 were viewed. No code was read, as the paper links none; it names SPM8,
# MATLAB R2011b and "custom MATLAB scripts".
# Of the dataset, only the archive's title and readme were read. The readme says the data are
# structural and functional MRI from 35 healthy volunteers, and describes per-subject accuracy
# scores for the two distractor-condition memory tests, the immediate-recall test, the two
# distractor vocabulary tasks and the two independent vocabulary tasks. It names no reaction times.
#
# Data the paper used, as it reports them.
# - Subjects: 41 recruited (18 females, aged 18 to 35, right-handed); 5 excluded for head movement
#   and 1 for (un)familiarity with the animal stimuli; final sample 35.
[... 375 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/bursley-2016-01.yaml
```

```
schema_version: 3
id: bursley-2016-01
datasets:
- archive: openneuro
  id: ds000168
  version: 1.0.0
  doi: 10.18112/openneuro.ds000168.v1.0.0
  relation: primary
paper: doi:10.1371/journal.pone.0127522
date: 2026-12-30
entry: bursley-2016
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/bursley-2016/reproduce_bursley_2016.ipynb'))
for i,c in enumerate(nb['cells']):
    if i<30: print(f"\n##### {i} {c['cell_type']} id={c.get('id')} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
E
```

```
##### 0 markdown id=cell-00 
# Reproducing Bursley et al. (2016) from OpenNeuro ds000168

**Paper.** Bursley JK, Nestor A, Tarr MJ, Creswell JD (2016). Awake, Offline Processing during
Associative Learning. *PLOS ONE* 11(4): e0127522.
[doi:10.1371/journal.pone.0127522](https://doi.org/10.1371/journal.pone.0127522). The claims file was
written from the version of record as PubMed Central serves it (PMC4847934). The paper links no code.

**Dataset.** [OPENNEURO:ds000168](https://openneuro.org/datasets/ds000168/versions/1.0.0), snapshot
1.0.0, [doi:10.18112/openneuro.ds000168.v1.0.0](https://doi.org/10.18112/openneuro.ds000168.v1.0.0).
The paper cites the dataset without a version. 1.0.0 is the most recent snapshot. The only other one,
00001, differs from it in `CHANGES` and `dataset_description.json` alone, so the choice changes no
result. The git or git-annex id of each metadata file read is printed below; those of the images are
in the snapshot's file list, which the code reads.

**What the dataset holds.** One T1 image and one 528-volume BOLD run for each of 35 subjects, the
timing of the task blocks, and seven accuracy scores per subject in the `*_scans.tsv` files. It holds
no reaction times, no single-trial responses, and not the second functional run (the "fast mapping"
task) that the paper mentions and does not report.

[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/bursley-2016/reproduce_bursley_2016.ipynb'))
for i,c in enumerate(nb['cells']):
    if i>=30: print(f"\n##### {i} {c['cell_type']} id={c.get('id')} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
E
ls -la executed executed/bursley-2016; git log --oneline | head; ls -la transcripts/bursley-2016; cat transcripts/bursley-2016/author-report.md
```

```
<persisted-output>
Output too large (33KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3289c236-82bd-4e2c-94ec-2b0959d022dd/tool-results/blqvl5caq.txt

Preview (first 2KB):
##### 30 markdown id=cell-30 
## Encoding against baseline

### fig3-encoding-clusters

> This analysis identified clusters in PrC, left middle frontal gyrus, left DLPFC, and right
> precentral gyrus

Reading (1a), both functional runs, cannot be run, as the second run is not in the dataset; (1b), this
run alone, is used. Readings (2a) and (2b) are both shown. (2a) is the adopted one: the Methods say the
model leaves "fixation as an implicit baseline", so the instruction, bonus and trivia screens cannot be
in the baseline. A cluster's peak is any local maximum in it, as the criterion asks for "a peak"; the
count by each cluster's highest peak alone is printed beside it.

##### 31 code id=cell-31 ['claim:fig3-encoding-clusters']
READINGS = {True: "(2a) screens modelled", False: "(2b) screens left in the baseline"}
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
wc transcripts/bursley-2016/author.md; grep -n -i "own mean\|own_mean\|training mean\|before drop\|before any\|52\.\|54\.75\|standard error\|hyp\|centered" transcripts/bursley-2016/author.md | cut -c1-400 | head -150
```

```
3788  24220 201093 transcripts/bursley-2016/author.md
1099:def classify_encoding(D, I, E, centering, cost, train, own_mean):
1102:    (first blocks, second blocks). `own_mean`: encoding volumes centered on their own block's voxel means, or on the
1122:            z = e - (e.mean(0) if own_mean else mu)
1750:    """With every block centered on its own mean, the training patterns of each class sum to zero. For any weights w
2135:    `enc`: {(roi, centering, cost, training set, own mean): encoding blocks x 48 volumes}, the two blocks of the
2514:print("\nMean d' by which blocks train (distractor block, independent block; first = 0, second = 1), centered over all blocks:")
2576:    for cen, train, own_mean, drop, n in [(c, t, m, d, 2) for c in ("all", "set") for t in ("all", "folds") for m in (True, False) for d in (4, 0)] + [("all", "all", True, 4, 3)]:
2577:        V = np.array([P[s]["enc"][roi, cen, "C=1", train, own_mean] for s in who])[:, :n, drop:]
2587:        rows.append(dict(centering=cen, train=train, encoding_mean="own" if own_mean else "training", dropped=drop, blocks=n,
2597:print("Left DLPFC: paper 52.0% (s.e. about 1), Z = 1.89, p = 0.030. The first row is the adopted reading.")
2716:''').replace('''    `enc`: {(roi, centering, cost, training set, own mean): encoding blocks x 48 volumes}, the two blocks of the
2717:    distractor-task''','''    `enc`: {(roi, centering, cost, training set, own mean, volumes dropped): encoding blocks x volumes}, the two blocks of the
2724:r('train, own_mean] for s in who])[:, :n, drop:]','train, own_mean, drop] for s in who])[:, :n]')
2748:Left DLPFC: paper 52.0% (s.e. about 1), Z = 1.89, p = 0.030. The first row is the adopted reading.
2750:      all   all           own        4       2   52.841 1.487 1.610 0.054
2751:      all   all           own        0       2   52.635 1.429 1.403 0.080
2758:      set   all           own        4       2   52.841 1.487 1.610 0.054
2759:      set   all           own        0       2   5
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2380,2470p transcripts/bursley-2016/author.md | cut -c1-600; echo ......; sed -n 2560,2830p transcripts/bursley-2016/author.md | cut -c1-600
```

```
R = {}
with ProcessPoolExecutor(4) as pool:
    for f in as_completed([pool.submit(o.process, job(s)) for s in recordings]):
        r = f.result()
        R[r["sub"]] = r
print(f"{len(R)} recordings processed in {(time.time() - started) / 60:.1f} min")
#%% imgcheck|sanity
check = pd.DataFrame({s: dict(order=order[s], max_shift_mm=np.abs(R[s]["motion"][:, :3]).max(),
                              max_rotation_deg=np.degrees(np.abs(R[s]["motion"][:, 3:]).max()),
                              template_r=R[s]["corr"], voxels_in_mask=R[s]["own", True]["n"], ar1=R[s]["own", True]["rho"],
                              max_t=R[s]["own", True]["max_t"],
                              voxels_missing=int((~np.isfinite(R[s]["series"]).all(0)).sum())) for s in recordings}).T
print(check.to_string(float_format=lambda v: f"{v:.3f}"))
anat = np.mean([R[s]["anat"] / R[s]["anat"].mean() for s in recordings], axis=0)
epi = np.mean([np.nan_to_num(R[s]["epi"]) for s in recordings], axis=0)
fig, axes = plt.subplots(2, 3, figsize=(8, 5))
for row, v, name in zip(axes, (anat, epi), ("mean T1", "mean EPI")):
    for ax, im in zip(row, (v[26], v[:, 30], v[:, :, 30])):
        ax.imshow(im.T, origin="lower", cmap="gray"); ax.axis("off")
    row[0].set_title(f"{name}, {len(recordings)} recordings on the MNI grid", fontsize=8)
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1560,2140p transcripts/bursley-2016/author.md | cut -c1-300 | grep -v '^ *$' | head -420
```

````
```
```
34
screens True dup False u 5.466283309174859 5.466283309174859 5.796736041398301 fwhm [15.88951587 15.9651478  13.81447332] mask 56963 max 22.911958997739124
   cluster     k          t     x     y     z
0        4  4934  22.911959 -24.0 -94.0   4.0
1        9    62  10.149308  21.0 -31.0   1.0
2        5    69   9.929647 -21.0 -31.0  -2.0
3        6    97   9.384736  -3.0  14.0  64.0
4        2   383   8.427930 -51.0  11.0  37.0
5        3    77   7.746181 -36.0  29.0  -2.0
6       11   114   7.641700  48.0  14.0  34.0
                  t_at_table1  max_t_within  found   peak_t            xyz   mm      k cluster_max_within
region                                                                                                   
PrC                  0.515826      8.083399  False      NaN            NaN  NaN    NaN                NaN
left MFG             1.804036      4.235134  False      NaN            NaN  NaN    NaN                NaN
left DLPFC           7.529685      8.427930   True  8.42793  (-51, 11, 37)  3.0  383.0               True
right precentral     3.014319      4.122877  False      NaN            NaN  NaN    NaN                NaN
screens True dup True u 5.422914907992582 5.422914907992582 5.761913934527233 fwhm [15.98316603 16.0648602  13.90946426] mask 56963 max 22.005463813952176
   cluster     k          t     x     y     z
[... 400 more lines not kept]
````

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/bursley-2016/reproduce_bursley_2016.ipynb'))
for i,c in enumerate(nb['cells']):
    if 31<=i<48: print(f"\n##### {i} {c['cell_type']} id={c.get('id')} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
E
```

```
##### 31 code id=cell-31 ['claim:fig3-encoding-clusters']
READINGS = {True: "(2a) screens modelled", False: "(2b) screens left in the baseline"}


def maps(contrast="encoding > baseline", screens=True, deposited=False):
    c = [R[s]["own", screens]["con"][contrast] for s in recordings]
    return np.array(c + ([R["sub-07"]["sub-11", screens]["con"][contrast]] if deposited else []))


groups = {(scr, dep): o.group(maps(screens=scr, deposited=dep)) for scr in (True, False) for dep in (False, True)}
for (scr, dep), g in groups.items():
    print(f"\n=== {READINGS[scr]}; " + (f"35 as deposited, sub-11's copy included" if dep else f"{g['df'] + 1} distinct recordings")
          + f"\nFWE 0.05 threshold t({g['df']}) = {g['u']:.2f} (random field {g['u_rf']:.2f}, Bonferroni {g['u_bonf']:.2f}); "
          f"smoothness {np.round(g['fwhm_mm'], 1)} mm; {g['mask'].sum()} voxels; {(np.nan_to_num(g['t']) > g['u']).sum()} above threshold")
    print("Clusters of more than 20 voxels, with their highest peak:")
    print(g["table"].round(2).to_string(index=False))
    m = o.match(g)
    print("Table 1 regions (found: a peak of such a cluster within 15 mm):")
    print(m.round(2).to_string())
    print(f"Found: {int(m.found.sum())} of 4; found by the cluster's highest peak alone: {int((m.cluster_max_within == True).sum()) if 'cluster_max_within' in m else 0} of 4")
[... 174 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/bursley-2016/reproduce_bursley_2016.ipynb'))
for i,c in enumerate(nb['cells']):
    if i>=48: print(f"\n##### {i} {c['cell_type']} id={c.get('id')} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
E
ls -d executed; ls executed
```

```
##### 48 code id=cell-48 ['claim:fig4-mfg-marginal-discrimination']
a_mfg = show("left MFG", "Z = 1.53, p = 0.063, mean d' about 0.15")

##### 49 markdown id=cell-49 
**Result: not reproduced.** Mean d' is 0.049, Z = 0.34, p = 0.368, and every reading gives p of 0.10 or
more (the lowest is 0.270), so there is no marginal effect.

##### 50 markdown id=cell-50 
### fig4-precentral-no-discrimination

> In the former analysis, classification performance was significantly better than chance in left DLPFC
> and PrC.

##### 51 code id=cell-51 ['claim:fig4-precentral-no-discrimination']
a_pre = show("right precentral", "not significant, mean d' about -0.21")

##### 52 markdown id=cell-52 
**Result: reproduced.** Mean d' is -0.119, Z = -1.68, p = 0.954; the paper's figure shows about -0.21.
No reading gives p < 0.05.

[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/bursley-2016; grep -n -i "adopt\|main reading\|reading I\|fix.*reading\|reading.*fix" author.md | cut -c1-500 | head -60; grep -n "^\*\*Agent\*\*" author.md | wc -l; grep -n "mv.py\|mvs.py\|mv.pkl\|UTC 2026" author.md | cut -c1-200
```

```
2517:ADOPTED = dict(centering="all", cost="C=1", folds="two", how="pooled")
2533:    a = d.query("centering == @ADOPTED['centering'] and cost == @ADOPTED['cost'] and folds == @ADOPTED['folds'] and how == @ADOPTED['how']").set_index("recording").d
2535:    print(f"\nAdopted reading (1b), two folds, pooled, C = 1: mean d' {a.mean():.3f} (s.e. {a.sem():.3f}, median {a.median():.3f}, "
2597:print("Left DLPFC: paper 52.0% (s.e. about 1), Z = 1.89, p = 0.030. The first row is the adopted reading.")
2601:print(f"\nAdopted: {a.mean():.2f}%, range {a.min():.1f} to {a.max():.1f}, above 50% in {(a > 50).sum()} of {len(a)}")
2609:print("Same reading in every region:", {k: f"{w[k].mean():.1f}% (p {o.signed_rank(w[k], 50)[1]:.3f})" for k in rois})
2611:print("PrC: paper about 50.5%, not significant. The first row is the adopted reading.")
2614:print(f"\nAdopted: {V[recordings].mean():.2f}%, above 50% in {(V[recordings] > 50).sum()} of {len(recordings)}")
2623:print("\nAdopted reading, percentage by volume of the encoding period, means of 4 volumes:",
2684:Adopted reading (1b), two folds, pooled, C = 1: mean d' 0.049 (s.e. 0.169, median 0.000, range -1.89 to 2.29), Z = 0.34, p = 0.368, n = 34
2748:Left DLPFC: paper 52.0% (s.e. about 1), Z = 1.89, p = 0.030. The first row is the adopted reading.
2955:run alone, is used. Readings (2a) and (2b) are both shown. (2a) is the adopted one: the Methods say the
2987:The adopted reading was fixed before any pattern result was seen: (1b), as the Methods center "the
3010:**Result: not reproduced.** Mean d' is 0.177, Z = 0.45, p = 0.325 over 34 recordings under the adopted
3020:**Result: not reproduced.** Mean d' is 0.194, Z = 1.40, p = 0.081 under the adopted reading, in the
3060:or that of the training data). The adopted reading is all four blocks, as the paper "trained the
3074:**Result: not reproduced, resting on an assumption.** Under the adopted reading 52.84% of encoding
3089:**Result: reproduced, resting on an assumption.** Under the ad
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/bursley-2016; awk '/^\*\*Agent\*\*$/{p=NR} p&&NR>p&&NR<p+8{print NR": "substr($0,1,900)}' author.md; echo; sed -n 2290,2330p author.md | cut -c1-500
```

````
/bin/bash: line 1: cd: transcripts/bursley-2016: No such file or directory
241: 
242: Now the dataset, and the rest of the OpenNeuro notes.
243: 
244: **Agent calls Bash**
245: 
246: ```bash
247: tail -c +2000 docs/archives/openneuro.md | head -c 28000
1236: 
1237: The atlas is a git-annex pointer on GitHub, so I'll read the pinned S3 object version and check its MD5.
1238: 
1239: **Agent calls Bash**
1240: 
1241: ```bash
1242: v=$TMPDIR/w/v/bin/python; $v - <<'E'
1289: 
1290: Two things to check: estimated head motion is suspiciously small (the volumes may have been realigned before deposit), and the normalization correlation is low.
1291: 
1292: **Agent calls Bash**
1293: 
[... 121 more lines not kept]
````

**Agent calls Bash**

```bash
date -u; ls -la executed/bursley-2016 executed/bursley-2016/* | head -20; ls questions | head -5; ls questions/bursley* ; python3 --version; which uv python; sed -n 1,80p tools/entry.py; grep -n "def \|verifications\|proposed" tools/entry.py | head -120
```

```
Wed Dec 30 22:48:08 UTC 2026
ls: cannot access 'executed/bursley-2016': No such file or directory
ls: cannot access 'executed/bursley-2016/*': No such file or directory
ls: cannot access 'questions': No such file or directory
ls: cannot access 'questions/bursley*': No such file or directory
Python 3.13.18
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
sed: can't read tools/entry.py: No such file or directory
grep: tools/entry.py: No such file or directory
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,glob
for f in glob.glob('schemas/*attempt*'):
    s=json.load(open(f)); print(f); print(json.dumps(s['properties']['verifications'],indent=1)); print(json.dumps(s['properties']['outcomes']['items']['properties'].get('proposed')))
E
grep -n -i "centered\|pattern\|encoding" paper/*.txt | cut -c1-1800 | sed -n 1,60p
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 1090,1140p transcripts/bursley-2016/author.md; ls -la executed/bursley-2016 $TMPDIR; ls questions | wc -l; ls questions/bursley* ; grep -n "^def \|verifications\|proposed" tools/entry.py | head -120; python3 - <<'E'
import json,glob
for f in glob.glob('schemas/*attempt*'):
    s=json.load(open(f)); print(f); print(json.dumps(s['properties']['verifications'],indent=1)); print(json.dumps(s['properties']['outcomes']['items']['properties'].get('proposed')))
E
```

```
done[(tr, te)] = pr[:44].sum(), pr[44:].sum()
            h, f = done[(tr, te)]
            H, F = H + h, F + f
            ds.append(rates_to_dprime(h, 44, f, 44))
        n = 44 * len(folds)
        res[name] = dict(pooled=rates_to_dprime(H, n, F, n), mean=np.mean(ds), acc=(H + n - F) / (2 * n))
    return res


def classify_encoding(D, I, E, centering, cost, train, own_mean):
    """Proportion of encoding volumes classified as the distractor-condition vocabulary task: blocks x volumes, averaged
    over the classifiers. E: encoding blocks (volumes x voxels). `train`: "all" four blocks, or the training "folds"
    (first blocks, second blocks). `own_mean`: encoding volumes centered on their own block's voxel means, or on the
    training data's."""
    D, I = [d.astype(np.float64) for d in D], [i.astype(np.float64) for i in I]
    E = [e.astype(np.float64) for e in E]
    sets = [([0, 1], [0, 1])] if train == "all" else [([0], [0]), ([1], [1])]
    whole = np.vstack(D + I).mean(0)
    out = []
    for a, b in sets:
[... 191 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "centered\|classif\|support vector\|discriminat\|hemodynamic\|detrend\|drift\|implicit baseline\|temporal proximity" paper/*.txt | cut -c1-2500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -l "round: 1" attempts/*.yaml | tail -3; f=$(grep -l "openneuro" $(grep -l "round: 1" attempts/*.yaml) | tail -1); echo $f; sed -n '/^verifications/,$p' $f | head -70; sed -n 1,60p docs/agents/author-revise.md 2>/dev/null || ls docs/agents
```

```
You are the author of the reproduction attempt `{attempt}` (entry `entries/{entry}`) in the reproduction registry, checked out in the current directory. An independent verifier has reviewed it; its round-{round} report is `{report}`. Follow docs/protocol.md, step 6 ("Hand over for verification") and the rules it refers to.

For each point in the report: fix what it found, or say why not. Add any output it asked for. Where it disagrees with an outcome, either change the outcome and say why, or keep it and record the disagreement. In round 2, no outcome may change: if you find one should, keep the verified outcome and write the change under `proposed` on that outcome (the new `outcome`, `blocked_by` if blocked, and a `reason`), with the analysis behind it shown in the notebook. A third verification round reviews proposed changes. Re-run the entry with `python tools/entry.py all entries/{entry}` and make every conclusion match the new numbers. Record the round under `verifications` in the attempt record: for each claim, whether the verifier agreed, the outcome it would give, its reason in its own words (quote or closely paraphrase the report, do not add to it), and what you changed in reply under `response`. In round 2 the verifier also reviews each finding rated `critical`: record what it said under the round's `findings` (the finding's number in the record's `findings`, from 1, whether it agreed, the severity it would give where it differs, and its reason in its own words). Where it did not agree, change the finding's `severity` to the verifier's, or keep it and record why under `response`. Keep the record's findings in their order and add any new one at the end, so that the numbers still point at the same findings. Do not commit or push: the workflow commits your changes.

The paper's full text is under `paper/`: read it to understand the claims. The claims file, which a reader wrote from the paper and a second reader checked, decides what is tested and how: do not 
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls executed/bursley-2016/.venv/bin | head -30; cat executed/bursley-2016/result.json; cat entries/bursley-2016/requirements.in; f=$(grep -l "^verifications" attempts/*.yaml | xargs grep -l "openneuro" | tail -1); echo $f; sed -n '/^verifications/,$p' $f | head -45
python3 - <<'E'
import json
nb=json.load(open('executed/bursley-2016/reproduce_bursley_2016.ipynb'))
for i in (20,21,31,32,35,38,42,45,48,51,54,60,63,66):
    print("\n#####",i)
    for o in nb['cells'][i].get('outputs',[]):
        print(''.join(o.get('text',[])) if 'text' in o else '[fig]')
E
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3289c236-82bd-4e2c-94ec-2b0959d022dd/tool-results/bsvzu00n3.txt

Preview (first 2KB):
Wed Dec 30 22:48:47 UTC 2026
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
debugpy
debugpy-adapter
f2py
fonttools
idna
ipython
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://raw.githubusercontent.com/spm/spm8/29d67c03ecd49bac7daca905c734aacc15dadc78/spm_max.m | head -40; curl -s https://raw.githubusercontent.com/spm/spm8/29d67c03ecd49bac7daca905c734aacc15dadc78/src/spm_max.c | grep -n -i "neighb\|connect\|18\|26\|ismax\|maxnbd" | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s https://raw.githubusercontent.com/spm/spm8/29d67c03ecd49bac7daca905c734aacc15dadc78/spm_max.m | sed -n 40,120p; curl -s https://raw.githubusercontent.com/spm/spm8/29d67c03ecd49bac7daca905c734aacc15dadc78/src/spm_get_lm.c | grep -n -i "neigh\|connect\|18\|26\|surface\|edge" | head -40; P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3289c236-82bd-4e2c-94ec-2b0959d022dd/tool-results/bsvzu00n3.txt; grep -n "#####" $P; sed -n '/^##### 20/,/^##### 32/p' $P
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3289c236-82bd-4e2c-94ec-2b0959d022dd/tool-results/bsvzu00n3.txt; sed -n '/^##### 38/,$p' $P
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: Claude requested permissions to edit /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3289c236-82bd-4e2c-94ec-2b0959d022dd/tool-results/bsvzu00n3.txt which is a sensitive file.
```

**Agent calls Bash**

```bash
executed/bursley-2016/.venv/bin/python - <<'E'
import sys; sys.path.insert(0,'entries/bursley-2016')
import offline as o
F=o.list_files(); 
from collections import Counter
d=[k for k in F if k.startswith('derivatives')]; print(len(d)); print(Counter(k.split('/')[-1][6:] if 'sub-' in k.split('/')[-1] else k for k in d))
t=[k for k in d if k.endswith(('.csv','.tsv','.json'))]; print(t)
for k in t[:4]: 
    x=o.fetch(F[k]['url']); print(k,x[:1500].decode())
print([k for k in F if k.startswith('.')])
E
```

```
74
Counter({'derivatives/mriqc/aMRIQC.csv': 1, 'derivatives/mriqc/anatomical_group.pdf': 1, 'ical_sub-01.pdf': 1, 'ical_sub-02.pdf': 1, 'ical_sub-03.pdf': 1, 'ical_sub-05.pdf': 1, 'ical_sub-06.pdf': 1, 'ical_sub-07.pdf': 1, 'ical_sub-08.pdf': 1, 'ical_sub-10.pdf': 1, 'ical_sub-11.pdf': 1, 'ical_sub-12.pdf': 1, 'ical_sub-13.pdf': 1, 'ical_sub-14.pdf': 1, 'ical_sub-15.pdf': 1, 'ical_sub-25.pdf': 1, 'ical_sub-26.pdf': 1, 'ical_sub-27.pdf': 1, 'ical_sub-28.pdf': 1, 'ical_sub-29.pdf': 1, 'ical_sub-30.pdf': 1, 'ical_sub-31.pdf': 1, 'ical_sub-32.pdf': 1, 'ical_sub-33.pdf': 1, 'ical_sub-34.pdf': 1, 'ical_sub-35.pdf': 1, 'ical_sub-36.pdf': 1, 'ical_sub-37.pdf': 1, 'ical_sub-38.pdf': 1, 'ical_sub-39.pdf': 1, 'ical_sub-41.pdf': 1, 'ical_sub-42.pdf': 1, 'ical_sub-45.pdf': 1, 'ical_sub-46.pdf': 1, 'ical_sub-47.pdf': 1, 'ical_sub-48.pdf': 1, 'ical_sub-49.pdf': 1, 'derivatives/mriqc/fMRIQC.csv': 1, 'derivatives/mriqc/functional_group.pdf': 1, 'onal_sub-01.pdf': 1, 'onal_sub-02.pdf': 1, 'onal_sub-03.pdf': 1, 'onal_sub-05.pdf': 1, 'onal_sub-06.pdf': 1, 'onal_sub-07.pdf': 1, 'onal_sub-08.pdf': 1, 'onal_sub-10.pdf': 1, 'onal_sub-11.pdf': 1, 'onal_sub-12.pdf': 1, 'onal_sub-13.pdf': 1, 'onal_sub-14.pdf': 1, 'onal_sub-15.pdf': 1, 'onal_sub-25.pdf': 1, 'onal_sub-26.pdf': 1, 'onal_sub-27.pdf': 1, 'onal_sub-28.pdf': 1, 'onal_sub-29.pdf': 1, 'onal_sub-30.pdf': 1, 'onal_sub-31.pdf': 1, 'onal_sub-32.pdf': 1, 'onal_sub-33.pdf': 1, 'onal_sub-34.pdf': 1, 'onal_sub-35.pdf': 1, 'onal_sub-36.pdf': 1, 'onal_sub-37.pdf': 1, 'onal_sub-38.pdf': 1, 'onal_sub-39.pdf': 1, 'onal_sub-41.pdf': 1, 'onal_sub-42.pdf': 1, 'onal_sub-45.pdf': 1, 'onal_sub-46.pdf': 1, 'onal_sub-47.pdf': 1, 'onal_sub-48.pdf': 1, 'onal_sub-49.pdf': 1})
['derivatives/mriqc/aMRIQC.csv', 'derivatives/mriqc/fMRIQC.csv']
derivatives/mriqc/aMRIQC.csv ,subject,session,scan,bias_max,bias_med,bias_min,cnr,efc,fber,fwhm,fwhm_x,fwhm_y,fwhm_z,icvs_csf,icvs_gm,icvs_wm,qi1,rpve_csf,rpve_gm,rpve_wm,size_x,size_y,size_z,snr,snr_csf,snr_gm,snr_wm,spac
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/bursley-2016/reproduce_bursley_2016.ipynb'))
for i in (35,38,42,45,48,51,54):
    print("\n#####",i)
    for o in nb['cells'][i].get('outputs',[]):
        print(''.join(o.get('text',[])) if 'text' in o else '[fig]')
E
```

```
##### 35
(2a) screens modelled
                  paper_t  paper_k  found  peak_t       k             xyz     mm  t_at_table1  max_t_within   t_ok   k_ok
PrC                  7.59      116   True    7.51  4933.0  (-24, -73, 40)  10.82         1.12          8.13   True  False
left MFG             6.98      118  False     NaN     NaN             NaN    NaN         1.81          4.05  False  False
left DLPFC           6.45       37   True    8.45   391.0    (-51, 8, 28)   9.00         7.71          8.45  False  False
right precentral     6.43      107  False     NaN     NaN             NaN    NaN         3.07          4.22  False  False
Within tolerance: 1 of 4 t-values, 0 of 4 sizes

(2b) screens left in the baseline
                  paper_t  paper_k  found  peak_t       k             xyz     mm  t_at_table1  max_t_within   t_ok   k_ok
PrC                  7.59      116   True    6.52  3324.0  (-24, -73, 40)  10.82        -0.36          6.52  False  False
left MFG             6.98      118  False     NaN     NaN             NaN    NaN         0.26          2.90  False  False
left DLPFC           6.45       37   True    8.02   204.0    (-51, 8, 28)   9.00         6.96          8.02  False  False
right precentral     6.43      107  False     NaN     NaN             NaN    NaN         1.82          3.06  False  False
Within tolerance: 0 of 4 t-values, 0 of 4 sizes



##### 38
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/bursley-2016/reproduce_bursley_2016.ipynb'))
for i in (60,63,66):
    print("\n#####",i)
    for o in nb['cells'][i].get('outputs',[]):
        print(''.join(o.get('text',[])) if 'text' in o else '[fig]')
E
sed -n 2208,2240p transcripts/bursley-2016/author.md | cut -c1-900; grep -n "seconds" transcripts/bursley-2016/author.md | cut -c1-300 | head
```

```
##### 60
Left DLPFC: paper 52.0% (s.e. about 1), Z = 1.89, p = 0.030. The first row is the adopted reading.
centering train encoding_mean  dropped  blocks  percent    se     Z     p
      all   all           own        4       2   52.841 1.487 1.610 0.054
      all   all           own        0       2   52.635 1.429 1.403 0.080
      all   all      training        4       2   76.972 2.988 4.797 0.000
      all   all      training        0       2   74.755 2.916 4.678 0.000
      all folds           own        4       2   48.864 5.682 0.089 0.464
      all folds           own        0       2   49.020 5.613 0.077 0.469
      all folds      training        4       2   64.539 3.144 3.681 0.000
      all folds      training        0       2   63.664 3.091 3.616 0.000
      set   all           own        4       2   52.841 1.487 1.610 0.054
      set   all           own        0       2   52.635 1.429 1.403 0.080
      set   all      training        4       2   76.972 2.988 4.797 0.000
      set   all      training        0       2   74.755 2.916 4.678 0.000
      set folds           own        4       2   50.719 1.142 1.078 0.141
      set folds           own        0       2   50.414 1.162 0.179 0.429
      set folds      training        4       2   64.539 3.144 3.681 0.000
      set folds      training        0       2   63.664 3.091 3.616 0.000
      all   all           own        4       3   52.518 1.375 1.976 0.024
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/bursley-2016/offline.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''    """Positions (mm, scanner space of the first volume) of every voxel of the MNI grid, and the template-space T1."""''',
'''    """Positions (mm, scanner space of the first volume) of every voxel of the MNI grid, the template-space T1, its
    correlation with the template, and the positions under the affine part of the normalization alone (a comparison)."""''')
r('''        in_epi = move_points(in_t1, to_epi)
''','''        in_epi = move_points(in_t1, to_epi)
        affine_only = move_points(move_points(GRID_XYZ, to_t1[1:]), to_epi)
''')
r("return in_epi, anat_mni.reshape(SHAPE), corr\n","return in_epi, anat_mni.reshape(SHAPE), corr, affine_only\n")
r("    points, anat_mni, corr = normalize(","    points, anat_mni, corr, affine_only = normalize(")
r('''                                       template, template_affine)
    t2 =''','''                                                    template, template_affine)
    t2 =''')
r('''    Y = resample(data, aff, mats, points)
    del data
''','''    Y = smooth(resample(data, aff, mats, affine_only))
    X, names = design(events["own"], par)
    con_affine = first_level(Y, X, names, {k: CONTRASTS[k] for k in ["encoding > baseline"]})[0]["encoding > baseline"]
    Y = resample(data, aff, mats, points)
    del data
''')
r("epi=mean_mni, corr=corr)","epi=mean_mni, corr=corr, con_affine=con_affine)")
r('''    v = np.where(np.isfinite(t), t, -np.inf).reshape(SHAPE)
    return np.flatnonzero(((ndimage.maximum_filter(v, footprint=np.ones((3, 3, 3))) == v) & (v > u)).ravel())''',
'''    """Voxels above u that no neighbour exceeds, among 18 neighbours as in SPM8 (spm_max.m, src/spm_get_lm.c)."""
    v = np.where(np.isfinite(t), t, -np.inf).reshape(SHAPE)
    near = ndimage.generate_binary_structure(3, 2)
    return np.flatnonzero(((ndimage.maximum_filter(v, footprint=near) == v) & (v > u)).ravel())''')
r('''    both fold schemes, d' from pooled counts and d' averaged over folds, and the accuracy."""''',
'''    both fold schemes, d' from pooled counts and d' averaged over folds, the accuracy, and for each fold the number of
    the 44 distractor-condition and of the 44 independent test volumes classified as the distractor condition."""''')
r("        return {name: dict(pooled=0.0, mean=0.0, acc=0.5) for name in FOLDS}","        return {name: dict(pooled=0.0, mean=0.0, acc=0.5, counts=None) for name in FOLDS}")
r("acc=(H + n - F) / (2 * n))\n","acc=(H + n - F) / (2 * n),\n                         counts=[tuple(int(c) for c in done[f]) for f in folds])\n")
a=s.index("def classify_encoding("); b=s.index("def signed_rank(")
s=s[:a]+'''ENC_MEANS = {"joint": "own, over the encoding blocks together", "block": "own, each block", "training": "training data's"}


def classify_encoding(D, I, E, centering, cost, train, mean):
    """Proportion of encoding volumes classified as the distractor-condition vocabulary task: blocks x volumes, averaged
    over the classifiers. E: encoding blocks (volumes x voxels). `train`: "all" four blocks, or the training "folds"
    (first blocks, second blocks). `mean`: the voxel means removed from the encoding volumes (ENC_MEANS): their own, over
    all the blocks of E together or over each block, or those of the training data. Centering the vocabulary volumes by
    block has no classifier (see no_solution) and is not accepted."""
    assert centering in ("all", "set") and mean in ENC_MEANS
    D, I = [d.astype(np.float64) for d in D], [i.astype(np.float64) for i in I]
    E = [e.astype(np.float64) for e in E]
    sets = [([0, 1], [0, 1])] if train == "all" else [([0], [0]), ([1], [1])]
    whole, joint = np.vstack(D + I).mean(0), np.vstack(E).mean(0)
    out = []
    for a, b in sets:
        X = [D[i] for i in a] + [I[i] for i in b]
        y = np.r_[np.ones(44 * len(a)), np.zeros(44 * len(b))]
        mu = whole if centering == "all" else np.vstack(X).mean(0)
        X = np.vstack(X) - mu
        X = X - X.mean(1, keepdims=True)
        m = svm(X @ X.T, y, cost)
        p = []
        for e in E:
            z = e - {"joint": joint, "block": e.mean(0), "training": mu}[mean]
            z = z - z.mean(1, keepdims=True)
            p.append(m.predict(z @ X.T))
        out.append(p)
    return np.mean(out, axis=0)


def detrend(Y, kind):
    """Y (volumes x voxels) without slow signal change over the run: a straight line per voxel ("line"), or the
    cosines of SPM8's 128 s high-pass filter ("128 s"). The means are kept. The paper describes neither."""
    Y = Y.astype(np.float64)
    B = np.linspace(-1, 1, NVOL)[:, None] if kind == "line" else dct_filter()
    B = np.linalg.qr(B - B.mean(0))[0]
    return Y - B @ (B.T @ (Y - Y.mean(0)))


'''+s[b:]
a=s.index("def pattern_readings("); b=s.index("# ---------------------------------------------------------------- one subject")
s=s[:a]+'''def pattern_readings(job):
    """Every reading of both pattern analyses for one recording. `rois`: {name: grid voxels}. Returns
    `disc`: rows (roi, centering, cost, folds, how d' is taken, d');
    `counts`: per roi, for each of the two folds of the adopted reading, the distractor-condition and the independent
    test volumes (of 44 each) classified as the distractor condition;
    `pairs`: d' of each of the four pairings of training blocks (centering over all blocks, C = 1);
    `enc`: {(roi, centering, cost, training set, encoding mean, volumes dropped, encoding blocks): blocks x volumes}, the
    two blocks of the distractor-task condition first, then, with 3 blocks, that of the immediate-recall condition;
    `late`: the same for centering over all 48 volumes of the two blocks, the first 4 dropped only afterwards;
    `copy`: {(roi, encoding mean): proportion} when the distractor-condition vocabulary blocks themselves are given in
    place of the encoding blocks, which shows what each way of centering can detect;
    `flat`: {(roi, detrending): (d', blocks x volumes)} for the adopted readings on series without slow signal change;
    `control`: d' for the encoding against the vocabulary blocks of the distractor-task condition, same classifier."""
    series, voxels, ev, rois = job
    disc, counts, pairs, enc, late, copy, flat, control = [], {}, {}, {}, {}, {}, {}, {}
    for roi, ix in rois.items():
        Y = series[:, np.searchsorted(voxels, ix)]
        Y = Y[:, np.isfinite(Y).all(0)]

        def blocks(condition, drop, Y=Y):
            return [Y[v[drop:]] for v in block_volumes(ev, condition)]
        D, I = blocks("vocabulary distractor", 4), blocks("vocabulary independent", 4)
        E = blocks("encoding distractor", 0) + blocks("encoding immediate", 0)
        for cen in CENTERINGS:
            for cost, C in COSTS.items():
                r = discriminate(D, I, cen, C)
                disc += [(roi, cen, cost, f, how, r[f][how]) for f in FOLDS for how in ("pooled", "mean")]
                if cen == "all" and cost == "C=1":
                    counts[roi] = r["two"]["counts"]
                if cen != "block":
                    for train in ("all", "folds"):
                        for mean in ENC_MEANS:
                            for drop in (4, 0):               # dropped before centering, as for the vocabulary blocks
                                for n in (2, 3):
                                    enc[roi, cen, cost, train, mean, drop, n] = classify_encoding(
                                        D, I, [e[drop:] for e in E[:n]], cen, C, train, mean)
        for mean in ENC_MEANS:
            late[roi, mean] = classify_encoding(D, I, E[:2], "all", 1.0, "all", mean)[:, 4:]
            copy[roi, mean] = classify_encoding(D, I, D, "all", 1.0, "all", mean).mean()
        for kind in ("line", "128 s"):
            Z = detrend(Y, kind)
            d, i = blocks("vocabulary distractor", 4, Z), blocks("vocabulary independent", 4, Z)
            flat[roi, kind] = (discriminate(d, i, "all", 1.0)["two"]["pooled"], classify_encoding(
                d, i, blocks("encoding distractor", 4, Z), "all", 1.0, "all", "joint"))
        a = center(np.vstack(D + I).astype(np.float64))
        d, i = [a[:44], a[44:88]], [a[88:132], a[132:]]
        y = np.r_[np.ones(44), np.zeros(44)]
        for (g, h) in [(0, 0), (1, 1), (0, 1), (1, 0)]:
            A, B = np.vstack([d[g], i[h]]), np.vstack([d[1 - g], i[1 - h]])
            pr = svm(A @ A.T, y, 1.0).predict(B @ A.T)
            pairs[roi, g, h] = rates_to_dprime(pr[:44].sum(), 44, pr[44:].sum(), 44)
        control[roi] = discriminate([e[4:] for e in E[:2]], D, "all", 1.0)["two"]["pooled"]
    return dict(disc=disc, counts=counts, pairs=pairs, enc=enc, late=late, copy=copy, flat=flat, control=control)


'''+s[b:]
open(p,'w').write(s)
E
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/proc.py <<'E'
import os,sys,pickle,time,resource
for n in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[n]="1"
sys.path.insert(0,"entries/bursley-2016")
import json,re,numpy as np
nb=json.load(open("entries/bursley-2016/reproduce_bursley_2016.ipynb"))
c=["".join(x["source"]) for x in nb["cells"]]
import matplotlib; matplotlib.use("Agg")
exec(c[1]); src=c[20]
exec(src[:src.index("started = time")])
if __name__=="__main__":
    subs=sys.argv[2:] or recordings
    t=time.time(); R={}
    with ProcessPoolExecutor(4) as pool:
        for f in as_completed([pool.submit(o.process,job(s)) for s in subs]): r=f.result(); R[r["sub"]]=r
    print((time.time()-t)/60,"min",{s:R[s]["seconds"] for s in list(R)[:4]},resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
    pickle.dump(R,open(sys.argv[1],"wb"))
    t=time.time(); s=subs[0]
    o.pattern_readings((R[s]["series"],voxels,events[s],rois)); print("patterns, one recording:",time.time()-t,"s")
E
timeout 900 executed/bursley-2016/.venv/bin/python $TMPDIR/dev/proc.py $TMPDIR/dev/r2.pkl sub-30 sub-07; date -u
```

```
ds000168 snapshot 1.0.0: 223 files, 35 subjects

Files outside the subject folders and derivatives, with their ids:
  CHANGES                         101 bytes  13fcd379c2f81f39b818a30771a0aa564e70b82c
  README                         1551 bytes  5381ec144070e32e2068b8d08616b5061c22c999
  dataset_description.json        979 bytes  a917e84a6b2f13b61d760d3f7fec5a9c3414fd57
  T1w.json                        204 bytes  30cf729a621967fcca26d3fc67ef7649b72f93b1
  participants.tsv                453 bytes  b739ebd127ddaa5e948ce44b611deec89f1f16c6
  task-OP_bold.json               839 bytes  5953ca6b03f0b9710013ecb14e81e971fd687e3a
Grid (53, 63, 46) at 3 mm; voxels per region: {'PrC': 515, 'left MFG': 515, 'left DLPFC': 515, 'right precentral': 515, 'left hippocampus': 205, 'right hippocampus': 202}
Table 1 peaks that are voxels of this grid: {'PrC': True, 'left MFG': True, 'left DLPFC': True, 'right precentral': True}
1.0716316779454549 min {'sub-30': (8, 40, 12), 'sub-07': (9, 41, 15)} 2.9627
patterns, one recording: 2.352505922317505 s
Wed Dec 30 22:51:12 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/bursley-2016/offline.py'; s=open(p).read()
a='''["encoding > baseline"]})[0]["encoding > baseline"]
    Y = resample('''
assert s.count(a)==1
s=s.replace(a,'''["encoding > baseline"]})[0]["encoding > baseline"]
    del Y
    Y = resample('''); open(p,'w').write(s)
E
cp entries/bursley-2016/reproduce_bursley_2016.ipynb $TMPDIR/dev/orig.ipynb; sed -i 's#open("entries/bursley-2016/reproduce_bursley_2016.ipynb")#open(os.environ["TMPDIR"]+"/dev/orig.ipynb")#' $TMPDIR/dev/proc.py
timeout 2400 executed/bursley-2016/.venv/bin/python $TMPDIR/dev/proc.py $TMPDIR/dev/R.pkl | tail -3; date -u; ls -la $TMPDIR/dev
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit.py <<'PY'
# builds the revised notebook from the original: code cells first; the conclusions are edited in text.py
import json, os
T = os.environ["TMPDIR"] + "/dev/"
nb = json.load(open(T + "orig.ipynb"))
C = nb["cells"]
S = {c["id"]: "".join(c["source"]) for c in C}
def r(i, a, b, n=1):
    assert S[i].count(a) == n, (i, S[i].count(a), a)
    S[i] = S[i].replace(a, b)

# --- data check: the MRIQC derivatives
r("cell-09", '''print("Runs per subject:"''', '''derived = [k for k in files if k.startswith("derivatives")]
tables = {k: pd.read_csv(o.io.BytesIO(o.fetch(files[k]["url"]))) for k in derived if k.endswith(".csv")}
print("Derivatives:", len(derived), "files, all in", {k.rsplit("/", 1)[0] for k in derived}, "; types:", pd.Series([k.rsplit(".", 1)[1] for k in derived]).value_counts().to_dict())
for k, t in tables.items():
    print(f"  {k}: {len(t)} rows; columns", ", ".join(c for c in t.columns if not c.startswith(("summary_", "Unnamed"))), "and summary_*")
print("Runs per subject:"''')
r("cell-28", "\ndel data", '''
fd = tables["derivatives/mriqc/fMRIQC.csv"].mean_fd
print(f"Mean framewise displacement in the archive's own MRIQC table: {fd.min():.3f} to {fd.max():.3f} mm over {len(fd)} runs")
del data''')

# --- normalization, per recording
C.insert(23, dict(cell_type="code", id="cell-22b", metadata=dict(tags=["sanity"]), execution_count=None, outputs=[], source=[]))
S["cell-22b"] = '''inv = np.linalg.inv(template.affine)
target = ndimage.map_coordinates(template_data, inv[:3, :3] @ o.GRID_XYZ.T + inv[:3, 3:], order=1).reshape(o.SHAPE)
brain = np.isfinite(np.array([R[s]["own", True]["con"]["encoding > baseline"] for s in recordings])).all(0).reshape(o.SHAPE)
A = np.array([R[s]["anat"][brain] for s in recordings]); B = np.array([np.nan_to_num(R[s]["epi"])[brain] for s in recordings])
def with_others(M):
    M = M / M.mean(1, keepdims=True)
    return np.array([np.corrcoef(m, np.delete(M, i, 0).mean(0))[0, 1] for i, m in enumerate(M)])
likeness = pd.DataFrame(dict(template_r=[R[s]["corr"] for s in recordings], T1_with_others=with_others(A), EPI_with_others=with_others(B)), index=recordings)
print("Correlation of each normalized image with the mean of the other recordings, over the voxels of the group mask:")
print(likeness.describe().loc[["min", "50%", "max"]].round(3).to_string())
print("The six lowest by template_r:"); print(likeness.sort_values("template_r").head(6).round(3).to_string())
shown = ["sub-30", "sub-02", "sub-38", likeness.template_r.idxmax()]
fig, axes = plt.subplots(4, 6, figsize=(11, 8.6))
for row, s in zip(axes, shown):
    for j, v in enumerate((R[s]["anat"], np.nan_to_num(R[s]["epi"]))):
        for ax, k in zip(row[3 * j:], (lambda x: x[26], lambda x: x[:, 30], lambda x: x[:, :, 30])):
            ax.imshow(k(v).T, origin="lower", cmap="gray"); ax.contour(k(target).T, levels=[0.35 * target.max(), 0.65 * target.max()], colors=["#e67e22", "#2a9df4"], linewidths=0.5); ax.axis("off")
        row[3 * j].set_title(f"{s} {'T1' if j == 0 else 'EPI'}", fontsize=8)
plt.show()
print("Lines: two intensity levels of the SPM8 template. Rows:", shown, "(the last has the highest template_r)")'''
r("cell-01", "from scipy import stats", "from scipy import ndimage, stats")
r("cell-28", "from scipy import ndimage\n", "")

# --- encoding map under the affine normalization
r("cell-32", 'g = groups[True, False]\n', '''print("\\nThe paper's contrast, (2a), with the affine part of the normalization alone:")
affine_group = o.group(np.array([R[s]["con_affine"] for s in recordings]))
m = o.match(affine_group)
print(f"threshold {affine_group['u']:.2f}, {len(affine_group['table'])} clusters, {int(m.found.sum())} of 4 found")
print(m.reindex(columns=["t_at_table1", "max_t_within", "found", "peak_t", "xyz", "mm", "k", "cluster_max_within"]).round(2).to_string())
g = groups[True, False]
''')

# --- discrimination
r("cell-38", 'print("Largest difference in d\' between', '''print("Largest difference in percentage of encoding volumes between C = 1 and a hard margin, any recording and reading:",
      max(100 * abs(v.mean() - p["enc"][(k[0], k[1], "hard", *k[3:])].mean()) for p in P.values() for k, v in p["enc"].items() if k[2] == "C=1"))
print("Largest difference in d\' between''')
C.insert([c["id"] for c in C].index("cell-39") + 1, dict(cell_type="code", id="cell-39b", metadata={}, execution_count=None, outputs=[], source=[]))
S["cell-39b"] = '''zeros = {}
for k in rois:
    c = np.array([P[s]["counts"][k] for s in recordings])         # recordings x folds x (distractor, independent)
    one = (c.sum(2) == 0) | (c.sum(2) == 88)
    d = disc[(disc.roi == k) & disc.recording.isin(recordings)].query("centering == 'all' and cost == 'C=1' and folds == 'two' and how == 'pooled'").set_index("recording").d[recordings].to_numpy()
    zeros[k] = {"d' exactly 0": (d == 0).sum(), "n in the test": (d != 0).sum(), "folds with one class": one.sum(),
                "both folds one class": one.all(1).sum(), "zeros with both folds one class": ((d == 0) & one.all(1)).sum()}
print("Adopted reading, 34 recordings, 68 folds. `One class`: all 88 test volumes were given the same label.")
print(pd.DataFrame(zeros).T.to_string())
print("\\nTest volumes classified as distractor, of 44 distractor-condition and 44 independent ones, in left DLPFC (fold 1; fold 2):")
line = [f"{s[4:]} {a}/{b}; {c}/{d}" for s in recordings for (a, b), (c, d) in [P[s]["counts"]["left DLPFC"]]]
print("\\n".join("   ".join(f"{x:18s}" for x in line[i:i + 5]) for i in range(0, len(line), 5)))
print("\\nVariants not in the paper, slow signal change removed from each voxel over the run before the same analysis:")
rows = []
for k in rois:
    for kind, label in (("line", "straight line"), ("128 s", "128 s high-pass")):
        f = np.array([P[s]["flat"][k, kind][0] for s in recordings])
        rows.append((k, label, f.mean(), f.std(ddof=1) / np.sqrt(len(f)), *o.signed_rank(f), (f == 0).sum()))
print(pd.DataFrame(rows, columns=["region", "removed", "mean d'", "s.e.", "Z", "p", "zeros"]).round(3).to_string(index=False))'''
r("cell-40", '''    q = stats.mannwhitneyu(a,''', '''    half = stats.t.ppf(0.975, len(a) - 1) * a.sem()
    print(f"  95% interval of the mean d' {a.mean() - half:.2f} to {a.mean() + half:.2f}; {(a == 0).sum()} recordings have d' = 0 and drop out of the signed-rank test, which rests on {(a != 0).sum()}")
    q = stats.mannwhitneyu(a,''')

# --- encoding
S["cell-58"] = '''MEANS = {"joint": "own, joint", "block": "own, by block", "training": "training"}


def encoding_table(roi, who=recordings):
    """Every reading of the second analysis: percentage of encoding volumes classified as the distractor-condition
    vocabulary task, over the two encoding blocks of that condition (and over all three as a variant)."""
    rows = []
    for cen, train, mean, drop, n in [(c, t, m, d, 2) for m in MEANS for c in ("all", "set") for t in ("all", "folds") for d in (4, 0)] + [("all", "all", m, 4, 3) for m in MEANS]:
        V = np.array([P[s]["enc"][roi, cen, "C=1", train, mean, drop, n] for s in who])
        pc = 100 * V.mean((1, 2))
        z, p = o.signed_rank(pc, 50)
        q = stats.mannwhitneyu(pc, np.full(len(pc), 50.0), alternative="greater", method="asymptotic").pvalue
        curve = V.mean((0, 1))
        x = np.arange(drop, 48)
        r, pr = stats.pearsonr(x, curve, alternative="greater")
        with np.errstate(all="ignore"):
            each = np.array([np.corrcoef(x, v.mean(0))[0, 1] for v in V])
        rb = np.nanmean(each)
        ps = [stats.t.sf(rb * np.sqrt(k / (1 - rb ** 2)), k) for k in (33, len(who) - 2)]
        rows.append(dict(centering=cen, train=train, encoding_mean=MEANS[mean], dropped=drop, blocks=n,
                         percent=pc.mean(), se=pc.std(ddof=1) / np.sqrt(len(pc)), Z=z, p=p, p_ranksum=q, r_volumes=r, p_volumes=pr,
                         r_subjects=rb, p_33df=ps[0], p_32df=ps[1]))
    return pd.DataFrame(rows)


enc = {roi: encoding_table(roi) for roi in ("left DLPFC", "PrC")}
print("Encoding volumes per recording:", {(n, d): n * (48 - d) for n in (2, 3) for d in (0, 4)}, "(blocks, dropped)")
print("\\nWhat each way of centering can detect. The distractor-condition vocabulary blocks, on which the classifier was trained,")
print("are given to it in place of the encoding blocks. Percentage classified as the distractor condition (mean over recordings):")
print(pd.DataFrame({k: {MEANS[m]: 100 * np.mean([P[s]["copy"][k, m] for s in recordings]) for m in MEANS} for k in ("left DLPFC", "PrC")}).T.round(1).to_string())


def summary(roi):
    """The adopted reading by order, with the duplicate, and the sensitivity checks, for each mean removed."""
    get = lambda s, m: 100 * P[s]["enc"][roi, "all", "C=1", "all", m, 4, 2].mean()
    for m in ("joint", "block"):
        V = pd.Series({s: get(s, m) for s in P})
        a = V[recordings]
        test = lambda v: f"{v.mean():.2f}%, Z = {o.signed_rank(v, 50)[0]:.2f}, p = {o.signed_rank(v, 50)[1]:.3f}, n = {len(v)}"
        print(f"\\nEncoding mean {MEANS[m]}{' (adopted)' if m == 'joint' else ''}: {test(a)}; range {a.min():.1f} to {a.max():.1f}, above 50% in {(a > 50).sum()}")
        for k in "AB":
            print(f"  order {k}: {test(a[order[a.index] == k])}")
        print(f"  35 as deposited: {test(V)}")
        print(f"  centered over all 48 volumes, then the first 4 dropped: {test(pd.Series({s: 100 * P[s]['late'][roi, m].mean() for s in recordings}))}")
    for kind, label in (("line", "straight line"), ("128 s", "128 s high-pass")):
        f = np.array([100 * P[s]["flat"][roi, kind][1].mean() for s in recordings])
        print(f"Variant not in the paper, adopted reading after removing slow change ({label}): {test(f)}")'''
S["cell-60"] = '''cols_ = ["centering", "train", "encoding_mean", "dropped", "blocks", "percent", "se", "Z", "p", "p_ranksum"]
print("Left DLPFC: paper 52.0% (s.e. about 1), Z = 1.89, p = 0.030. The first row is the adopted reading.")
print(enc["left DLPFC"][cols_].round(3).to_string(index=False))
summary("left DLPFC")
c = pd.Series({s: 100 * P[s]["enc"]["left DLPFC", "all", "C=1", "all", "joint", 0, 2][:, :4].mean() for s in recordings})
print(f"The first 4 volumes alone, when all 48 are kept: {c.mean():.2f}%")
for m in ("joint", "block"):
    w = pd.DataFrame({k: {s: 100 * P[s]["enc"][k, "all", "C=1", "all", m, 4, 2].mean() for s in recordings} for k in rois})
    print(f"Every region, encoding mean {MEANS[m]}:", {k: f"{w[k].mean():.1f}% (p {o.signed_rank(w[k], 50)[1]:.3f})" for k in rois})'''
S["cell-63"] = '''print("PrC: paper about 50.5%, not significant. The first row is the adopted reading.")
print(enc["PrC"][cols_].round(3).to_string(index=False))
summary("PrC")'''
r("cell-66", '"r_subjects", "p_subjects"]', '"r_subjects", "p_33df", "p_32df"]')
r("cell-66", 'on 33 degrees of freedom.")', 'on the 33 degrees of freedom the criterion names and on the 32 of 34 recordings.")')
r("cell-66", '"all", "C=1", "all", True, 4][:2] for s', '"all", "C=1", "all", "joint", 4, 2] for s')
r("cell-66", 'fig, ax = plt', '''for kind, label in (("line", "straight line"), ("128 s", "128 s high-pass")):
    c = np.array([P[s]["flat"]["left DLPFC", kind][1] for s in recordings]).mean((0, 1))
    print(f"  variant not in the paper, slow change removed ({label}): r = {np.corrcoef(np.arange(4, 48), c)[0, 1]:.2f}")
fig, ax = plt''')
exec(open(T + "text.py").read())
for c in C:
    if c["id"] in S:
        c["source"] = S[c["id"]].splitlines(keepends=True)
json.dump(nb, open(T + "new.ipynb", "w"), indent=1, ensure_ascii=False)
print(len(C), "cells")
PY
echo "" > $TMPDIR/dev/text.py; python3 $TMPDIR/dev/edit.py
cat > $TMPDIR/dev/dev.py <<'E'
import sys,pickle,json,os; sys.path.insert(0,"entries/bursley-2016")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
T=os.environ["TMPDIR"]+"/dev/"; n=[0]
def show(*a,**k): n[0]+=1; plt.savefig(f"{T}fig{n[0]}.png",dpi=70); plt.close("all")
plt.show=show
g={"__name__":"__main__"}
for c in json.load(open(T+"new.ipynb"))["cells"]:
    if c["cell_type"]!="code": continue
    s="".join(c["source"])
    if "started = time.time()\nR = {}" in s: s=s[:s.index("started = time")]+"\nimport pickle\nR=pickle.load(open(%r,'rb'))\n"%(T+"R.pkl")
    if "P = {s: o.pattern_readings" in s: s=s.replace("P = {s: o.pattern_readings(j) for s, j in jobs.items()}","P = dict(zip(jobs, ProcessPoolExecutor(4).map(o.pattern_readings, jobs.values())))")
    print("\n########",c["id"],c["metadata"].get("tags",""),flush=True); exec(compile(s,c["id"],"exec"),g)
E
```

```
Table 1 peaks that are voxels of this grid: {'PrC': True, 'left MFG': True, 'left DLPFC': True, 'right precentral': True}
12.673980645338695 min {'sub-03': (15, 47, 20), 'sub-02': (14, 51, 19), 'sub-01': (13, 55, 19), 'sub-05': (15, 55, 21)} 3.065836
patterns, one recording: 2.9054760932922363 s
Wed Dec 30 23:04:20 UTC 2026
total 1394864
drwxr-xr-x 2 runner runner       4096 Dec 30 23:04 .
drwx------ 7 runner runner       4096 Dec 30 23:04 ..
-rw-r--r-- 1 runner runner 1345635574 Dec 30 23:04 R.pkl
-rw-r--r-- 1 runner runner      59497 Dec 30 22:51 orig.ipynb
-rw-r--r-- 1 runner runner        995 Dec 30 22:51 proc.py
-rw-r--r-- 1 runner runner   82625310 Dec 30 22:51 r2.pkl
[This command modified 1 file you've previously read: entries/bursley-2016/offline.py. Call Read before editing.]
```

```
71 cells
```

**Agent**

The full pass is cached. The pattern step also parallelises cleanly, so I'm doing that in the notebook itself, then running every other cell against the cache.

**Agent calls Bash**

```bash
cat >> $TMPDIR/dev/text.py <<'E'
r("cell-38", "P = {s: o.pattern_readings(j) for s, j in jobs.items()}", "with ProcessPoolExecutor(4) as pool:\n    P = dict(zip(jobs, pool.map(o.pattern_readings, jobs.values())))")
E
sed -i '/P = {s: o.pattern_readings/d' $TMPDIR/dev/dev.py
python3 $TMPDIR/dev/edit.py; time timeout 600 executed/bursley-2016/.venv/bin/python $TMPDIR/dev/dev.py > $TMPDIR/dev/dev.log 2>&1; date -u; grep -n "########" $TMPDIR/dev/dev.log | tail -30; tail -3 $TMPDIR/dev/dev.log
```

```
71 cells

real	7m48.314s
user	29m7.829s
sys	0m3.086s
Wed Dec 30 23:12:17 UTC 2026
2:######## cell-01 
13:######## cell-03 ['sanity']
36:######## cell-06 ['finding-duplicate-recording']
47:######## cell-09 ['finding-no-reaction-times']
57:######## cell-10 ['finding-zero-vocabulary-scores']
64:######## cell-11 ['finding-scans-filename']
68:######## cell-13 ['claim:fig2-distractor-improves-recall']
82:######## cell-16 ['claim:vocabulary-accuracy-no-difference']
92:######## cell-20 
96:######## cell-21 ['sanity']
133:######## cell-22b ['sanity']
149:######## cell-24 ['sanity']
204:######## cell-26 ['finding-copy-follows-sub-07']
210:######## cell-28 ['finding-already-realigned']
[... 8 more lines not kept]
```

**Agent**

The SVM failed to converge in something I added, and ate most of that time. The verified readings all converged before, so I'm timing the detrended variants one at a time under a hard cap.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/t.py <<'E'
import os,sys,pickle,json,time
os.environ["OPENBLAS_NUM_THREADS"]="1"; sys.path.insert(0,"entries/bursley-2016")
import numpy as np, offline as o
from sklearn.svm import SVC
from concurrent.futures import ProcessPoolExecutor
R=pickle.load(open(os.environ["TMPDIR"]+"/dev/R.pkl","rb"))
F=o.list_files(); hp=o.hippocampi(); vox=np.unique(np.r_[o.kept_voxels(),*hp.values()])
rois={**{k:o.sphere(p) for k,p in o.PEAKS.items()},**hp}
def go(s):
    ev=o.label_events(o.read_tsv(F,f"{s}/func/{s}_task-OP_events.tsv")); out=[]
    for roi,ix in rois.items():
        Y=R[s]["series"][:,np.searchsorted(vox,ix)]; Y=Y[:,np.isfinite(Y).all(0)]
        for kind in ("line","128 s"):
            Z=o.detrend(Y,kind); B=[Z[v[4:]] for c in ("vocabulary distractor","vocabulary independent") for v in o.block_volumes(ev,c)]
            a=o.center(np.vstack(B)); y=np.r_[np.ones(88),np.zeros(88)]
            for name,ix2 in (("all",np.arange(176)),("f1",np.r_[0:44,88:132]),("f2",np.r_[44:88,132:176])):
                t=time.time(); X=a[ix2]; m=SVC(kernel="precomputed",C=1.0,max_iter=200000).fit(X@X.T,y[ix2]); out.append((kind,name,m.fit_status_,int(m.n_iter_[0]),time.time()-t))
    return out
if __name__=="__main__":
    import pandas as pd
    with ProcessPoolExecutor(4) as ex: r=[x for q in ex.map(go,list(R)[:16]) for x in q]
    d=pd.DataFrame(r,columns="kind set fail iters sec".split()); print(d.groupby(["kind","set"]).agg(fail=("fail","sum"),n=("fail","size"),iters=("iters","max"),med=("iters","median"),sec=("sec","max")))
E
time timeout 120 executed/bursley-2016/.venv/bin/python $TMPDIR/dev/t.py
```

**Agent calls Bash**

```bash
sed -n 47,57p $TMPDIR/dev/dev.log | cut -c1-900; sed -n 133,148p $TMPDIR/dev/dev.log; sed -n 228,234p $TMPDIR/dev/dev.log; grep -n "Found:" $TMPDIR/dev/dev.log; sed -n 312,374p $TMPDIR/dev/dev.log
```

```
executed/bursley-2016/.venv/lib/python3.13/site-packages/sklearn/svm/_base.py:337: ConvergenceWarning: Solver terminated early (max_iter=200000).  Consider pre-processing your data with StandardScaler or MinMaxScaler.
  warnings.warn(
executed/bursley-2016/.venv/lib/python3.13/site-packages/sklearn/svm/_base.py:337: ConvergenceWarning: Solver terminated early (max_iter=200000).  Consider pre-processing your data with StandardScaler or MinMaxScaler.
  warnings.warn(
executed/bursley-2016/.venv/lib/python3.13/site-packages/sklearn/svm/_base.py:337: ConvergenceWarning: Solver terminated early (max_iter=200000).  Consider pre-processing your data with StandardScaler or MinMaxScaler.
  warnings.warn(
executed/bursley-2016/.venv/lib/python3.13/site-packages/sklearn/svm/_base.py:337: ConvergenceWarning: Solver terminated early (max_iter=200000).  Consider pre-processing your data with StandardScaler or MinMaxScaler.
  warnings.warn(
executed/bursley-2016/.venv/lib/python3.13/site-packages/sklearn/svm/_base.py:337: ConvergenceWarning: Solver terminated early (max_iter=200000).  Consider pre-processing your data with StandardScaler or MinMaxScaler.
  warnings.warn(
executed/bursley-2016/.venv/lib/python3.13/site-packages/sklearn/svm/_base.py:337: ConvergenceWarning: Solver terminated early (max_iter=200000).  Consider pre-processing your data with StandardScaler or MinMaxScaler.
  warnings.warn(
executed/bursley-2016/.venv/lib/python3.13/site-packages/sklearn/svm/_base.py:337: ConvergenceWarning: Solver terminated early (max_iter=200000).  Consider pre-processing your data with StandardScaler or MinMaxScaler.
  warnings.warn(
executed/bursley-2016/.venv/lib/python3.13/site-packages/sklearn/svm/_base.py:337: ConvergenceWarning: Solver terminated early (max_iter=200000).  Consider pre-processing your data with StandardScaler or MinMaxScaler.
  warnings.warn(
executed/bursley-2016/.venv/lib/python3.13/site-packages/sklearn/svm/_base.py:337: ConvergenceWarning: Solver terminated
[... 59 more lines not kept]
```

```
######## cell-09 ['finding-no-reaction-times']
Columns of the events tables: ['duration', 'onset', 'task']
Columns of the scans tables: ['ALIR', 'FirstALDT', 'FirstALDTVoc', 'FirstALFloatVoc', 'SecondALDT', 'SecondALDTVoc', 'SecondALFloatVoc', 'filename']
Columns of participants.tsv: ['participant_id', 'sex', 'age']
Files whose name suggests behaviour or physiology: []
Derivatives: 74 files, all in {'derivatives/mriqc'} ; types: {'pdf': 72, 'csv': 2}
  derivatives/mriqc/aMRIQC.csv: 35 rows; columns subject, session, scan, bias_max, bias_med, bias_min, cnr, efc, fber, fwhm, fwhm_x, fwhm_y, fwhm_z, icvs_csf, icvs_gm, icvs_wm, qi1, rpve_csf, rpve_gm, rpve_wm, size_x, size_y, size_z, snr, snr_csf, snr_gm, snr_wm, spacing_x, spacing_y, spacing_z and summary_*
  derivatives/mriqc/fMRIQC.csv: 35 rows; columns subject, session, scan, dvars, efc, fber, fwhm, fwhm_x, fwhm_y, fwhm_z, gcor, gsr_x, gsr_y, m_tsnr, mean_fd, num_fd, outlier, perc_fd, quality, size_t, size_x, size_y, size_z, snr, spacing_tr, spacing_x, spacing_y, spacing_z, tr and summary_*
Runs per subject: {1} ; task names: {'OP'}

######## cell-10 ['finding-zero-vocabulary-scores']
######## cell-22b ['sanity']
Correlation of each normalized image with the mean of the other recordings, over the voxels of the group mask:
     template_r  T1_with_others  EPI_with_others
min       0.328           0.767            0.619
50%       0.615           0.804            0.716
max       0.752           0.823            0.778
The six lowest by template_r:
        template_r  T1_with_others  EPI_with_others
sub-30       0.328           0.781            0.629
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p='entries/bursley-2016/offline.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
a=s.index("def detrend("); b=s.index("def signed_rank(")
s=s[:a]+'''def detrend(Y):
    """Y (volumes x voxels) less a straight line per voxel over the run, the mean kept. A variant: the paper describes no
    such step. SPM8's 128 s high-pass is not used here, as it leaves the 120 s blocks close to centered on their own
    means, where the SVM has no solution to converge to (see no_solution)."""
    Y = Y.astype(np.float64)
    x = np.linspace(-1, 1, NVOL)[:, None]
    return Y - x @ (x.T @ (Y - Y.mean(0))) / (x ** 2).sum()


'''+s[b:]
r('''        for kind in ("line", "128 s"):
            Z = detrend(Y, kind)
            d, i = blocks("vocabulary distractor", 4, Z), blocks("vocabulary independent", 4, Z)
            flat[roi, kind] = (discriminate(d, i, "all", 1.0)["two"]["pooled"], classify_encoding(
                d, i, blocks("encoding distractor", 4, Z), "all", 1.0, "all", "joint"))
''','''        Z = detrend(Y)
        d, i = blocks("vocabulary distractor", 4, Z), blocks("vocabulary independent", 4, Z)
        flat[roi] = (discriminate(d, i, "all", 1.0)["two"]["pooled"],
                     classify_encoding(d, i, blocks("encoding distractor", 4, Z), "all", 1.0, "all", "joint"))
''')
r("`flat`: {(roi, detrending): (d', blocks x volumes)} for the adopted readings on series without slow signal change;","`flat`: {roi: (d', blocks x volumes)} for the adopted readings after `detrend`;")
open(p,'w').write(s)
q=os.environ["TMPDIR"]+"/dev/edit.py"; s=open(q).read()
r('''slow signal change removed from each voxel over the run before the same analysis:")''','''a straight line over the run removed from each voxel before the same analysis:")''')
r('''    for kind, label in (("line", "straight line"), ("128 s", "128 s high-pass")):
        f = np.array([P[s]["flat"][k, kind][0] for s in recordings])
        rows.append((k, label, f.mean()''','''    f = np.array([P[s]["flat"][k][0] for s in recordings])
    rows.append((k, f.mean()''')
r('''columns=["region", "removed", "mean''','''columns=["region", "mean''')
r('''    for kind, label in (("line", "straight line"), ("128 s", "128 s high-pass")):
        f = np.array([100 * P[s]["flat"][roi, kind][1].mean() for s in recordings])
        print(f"Variant not in the paper, adopted reading after removing slow change ({label}): {test(f)}")''','''    f = np.array([100 * P[s]["flat"][roi][1].mean() for s in recordings])
    print(f"Variant not in the paper, adopted reading with a straight line over the run removed from each voxel: {test(f)}")''')
r('''for kind, label in (("line", "straight line"), ("128 s", "128 s high-pass")):
    c = np.array([P[s]["flat"]["left DLPFC", kind][1] for s in recordings]).mean((0, 1))
    print(f"  variant not in the paper, slow change removed ({label}): r = {np.corrcoef(np.arange(4, 48), c)[0, 1]:.2f}")''','''c = np.array([P[s]["flat"]["left DLPFC"][1] for s in recordings]).mean((0, 1))
print(f"  variant not in the paper, a straight line over the run removed from each voxel: r = {np.corrcoef(np.arange(4, 48), c)[0, 1]:.2f}")''')
open(q,'w').write(s)
E
python3 $TMPDIR/dev/edit.py; time timeout 300 executed/bursley-2016/.venv/bin/python $TMPDIR/dev/dev.py > $TMPDIR/dev/dev.log 2>&1; date -u; sed -n '/## cell-38/,/## cell-42/p' $TMPDIR/dev/dev.log; tail -3 $TMPDIR/dev/dev.log
```

**Agent calls Bash**

```bash
grep -A3 "^Adopted reading\|^###.*claim:fig4\|^###.*hipp" $TMPDIR/dev/dev.log | grep "Adopted\|95%\|###"; sed -n '/## cell-56/,$p' $TMPDIR/dev/dev.log
```

```
71 cells

real	5m0.086s
user	0m4.126s
sys	0m1.763s
Wed Dec 30 23:17:52 UTC 2026
######## cell-38 
Spheres at peaks found here: {'PrC (peak found here)': (-24, -73, 40), 'left DLPFC (peak found here)': (-51, 8, 28)}

######## cell-38 
Spheres at peaks found here: {'PrC (peak found here)': (-24, -73, 40), 'left DLPFC (peak found here)': (-51, 8, 28)}
```

```
(Bash completed with no output)
```

**Agent**

That hung instead of running slowly. I'm timing each recording in its own process to find where, with a cap.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/t2.py <<'E'
import os,sys,pickle,time
os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["OMP_NUM_THREADS"]="1"; sys.path.insert(0,"entries/bursley-2016")
import numpy as np, offline as o
from concurrent.futures import ProcessPoolExecutor, as_completed
R=pickle.load(open(os.environ["TMPDIR"]+"/dev/R.pkl","rb")); R={s:R[s]["series"] for s in R}
F=o.list_files(); hp=o.hippocampi(); vox=np.unique(np.r_[o.kept_voxels(),*hp.values()])
rois={**{k:o.sphere(p) for k,p in o.PEAKS.items()},**hp,"PrC x":o.sphere((-24,-73,40)),"DL x":o.sphere((-51,8,28))}
orig=o.svm; slow=[]
def svm(K,y,C):
    t=time.time(); m=orig(K,y,C); d=time.time()-t
    if d>.3: slow.append((len(y),C,int(m.n_iter_[0]),round(d,2)))
    return m
o.svm=svm
def go(s):
    t=time.time(); ev=o.label_events(o.read_tsv(F,f"{s}/func/{s}_task-OP_events.tsv")); t1=time.time()
    p=o.pattern_readings((R[s],vox,ev,rois)); return s,p,round(t1-t,1),round(time.time()-t1,1),slow[:5]
if __name__=="__main__":
    P={}; t=time.time()
    with ProcessPoolExecutor(4) as ex:
        for f in as_completed([ex.submit(go,s) for s in R]):
            s,p,a,b,sl=f.result(); P[s]=p; print(s,a,b,sl,round(time.time()-t),flush=True)
    pickle.dump(P,open(os.environ["TMPDIR"]+"/dev/P.pkl","wb"))
E
timeout 150 executed/bursley-2016/.venv/bin/python $TMPDIR/dev/t2.py; date -u
```

```
sub-02 0.2 2.8 [] 3
sub-05 0.3 2.9 [] 3
sub-03 0.3 3.0 [] 3
sub-01 0.3 3.0 [] 3
sub-10 0.2 2.4 [] 6
sub-08 0.2 2.6 [] 6
sub-07 0.2 2.6 [] 6
sub-06 0.2 2.8 [] 6
sub-12 0.1 2.6 [] 9
sub-14 0.3 2.4 [] 9
sub-15 0.1 2.8 [] 9
sub-13 0.3 2.9 [] 10
sub-26 0.2 2.6 [] 11
sub-25 0.2 2.9 [] 12
sub-28 0.1 2.7 [] 12
sub-27 0.2 3.3 [] 13
sub-30 0.1 2.8 [] 14
sub-29 0.2 2.9 [] 15
sub-32 0.2 2.9 [] 16
sub-31 0.2 2.9 [] 16
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1; time timeout 170 executed/bursley-2016/.venv/bin/python $TMPDIR/dev/dev.py > $TMPDIR/dev/dev.log 2>&1; date -u; sed -n '/## cell-38/,/## cell-42/p' $TMPDIR/dev/dev.log; tail -3 $TMPDIR/dev/dev.log; grep "Adopted\|95%\|###.*claim" $TMPDIR/dev/dev.log
```

**Agent calls Bash**

```bash
sed -n '/## cell-56/,$p' $TMPDIR/dev/dev.log
```

```
real	0m52.801s
user	1m42.547s
sys	0m4.812s
Wed Dec 30 23:19:34 UTC 2026
######## cell-38 
Spheres at peaks found here: {'PrC (peak found here)': (-24, -73, 40), 'left DLPFC (peak found here)': (-51, 8, 28)}
35 sets of patterns classified in 27 s; every classifier converged
Centering over each block: largest class sum relative to the summed absolute values = 2.7e-15
Centering over the training set: largest class sum relative to the summed absolute values = 3.5e-01
Largest difference in percentage of encoding volumes between C = 1 and a hard margin, any recording and reading: 0.0
Largest difference in d' between C = 1 and a hard margin: 0.0

Control, the same classifier on encoding against vocabulary blocks of the distractor-task condition, d':
                   mean    Z        p
PrC               0.603 3.25 0.000568
left MFG          0.548 3.63 0.000143
left DLPFC         0.41 2.76  0.00293
right precentral  0.253 2.21   0.0135
left hippocampus  0.352  2.7  0.00348
right hippocampus 0.324 2.58  0.00498
[... 72 more lines not kept]
```

```
######## cell-56 
Green: mean and s.e.; grey: recordings; black dashes: the paper's means as the claims file reads them from Figure 4.
Plotted range: -3.14 to 3.94

######## cell-58 
Encoding volumes per recording: {(2, 0): 96, (2, 4): 88, (3, 0): 144, (3, 4): 132} (blocks, dropped)

What each way of centering can detect. The distractor-condition vocabulary blocks, on which the classifier was trained,
are given to it in place of the encoding blocks. Percentage classified as the distractor condition (mean over recordings):
            own, joint  own, by block  training
left DLPFC        37.2           40.4     100.0
PrC               37.6           38.0     100.0

######## cell-60 ['claim:fig4-dlpfc-encoding-classified-as-distractor']
Left DLPFC: paper 52.0% (s.e. about 1), Z = 1.89, p = 0.030. The first row is the adopted reading.
centering train encoding_mean  dropped  blocks  percent    se      Z     p  p_ranksum
      all   all    own, joint        4       2   51.437 1.117  0.700 0.242      0.319
      all   all    own, joint        0       2   52.206 1.143  1.791 0.037      0.017
      all folds    own, joint        4       2   54.913 3.569  1.180 0.119      0.188
      all folds    own, joint        0       2   55.101 3.499  1.274 0.101      0.092
[... 123 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/fig3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat >> $TMPDIR/dev/text.py <<'E'
r("cell-22", "The normalized images overlap the template in every recording.", "The mean images line up with the template; single recordings are checked in the next cell.")
C.insert([c["id"] for c in C].index("cell-22b") + 1, dict(cell_type="markdown", id="cell-22c", metadata={}, source=[]))
S["cell-22c"] = """The three recordings with the lowest `template_r` among those a reader might doubt (sub-30, sub-02 and
sub-38) follow the template's outline and ventricles about as the best one does. Their T1 images
correlate with the mean of the others at 0.78 to 0.81, where the median is 0.80, so the low `template_r` of
sub-30 (0.328) comes with ordinary agreement of its T1 image with the others. Its EPI image agrees less
(0.629, median 0.716), as does that of sub-37 (0.619)."""
r("cell-29", "what is left.", """what is left. The archive's own MRIQC table agrees: its mean framewise displacement is 0.041 mm at most.""")
r("cell-18", "`finding-no-reaction-times`), and", "`finding-no-reaction-times`), the MRIQC derivatives are image-quality measures, and")
r("cell-33", """**Result: partially reproduced, resting on an assumption.** Two""", """**Result: partially reproduced, resting on the assumption that any local maximum in a cluster counts as
its peak.** Two""")
r("cell-33", "not be reproduced. With the duplicated recording left in, (2a) finds one.", """not be reproduced. The count is fragile in two more ways. With the duplicated recording left in, (2a) finds
one, and with the affine part of the normalization alone it finds one (left DLPFC, t = 8.12, 9.5 mm away),
so the PrC match depends on the normalization used in place of SPM8's. Neither left middle frontal nor
right precentral gyrus is found under any of these.""")
r("cell-37", "The adopted reading was fixed before any pattern result was seen: (1b)", "The adopted reading is taken from the Methods: (1b)")
r("cell-37", "counts; C = 1.", """counts; C = 1. An earlier version of this notebook said that it was fixed before any pattern result was
seen. That cannot be shown: during development the results of every reading were printed together before
the choice was written down. No outcome in this section depends on the choice, as every reading gives
the same one.""")
r("cell-39", """The
control shows that the same classifier separates encoding from vocabulary blocks in all six regions.""", """The
control shows that the same classifier separates encoding from vocabulary blocks in all six regions.
Those blocks differ in stimuli, task and time, so it shows that the classifier runs, not that it could
find a small difference between two identical tasks.""")
C.insert([c["id"] for c in C].index("cell-39b") + 1, dict(cell_type="markdown", id="cell-39c", metadata={}, source=[]))
S["cell-39c"] = """Slow signal change also weakens the adopted two-fold reading. In 168 of the 408 folds (six regions) the
classifier gives all 88 test volumes the same label, as happens when the signal has moved between the
training and the test blocks. When both folds do so, hits equal false alarms and d' is exactly 0: this
accounts for 37 of the 41 zeros. A signed-rank test drops zeros, so it rests on 23 to 31 recordings,
not 34. With a straight line removed from each voxel no d' is exactly 0, which fits this account. The
paper describes no such step, so this is a variant and decides nothing, but it changes one region:
PrC then has d' = 0.762, p = 0.018. The other five stay above 0.05. The nulls below are therefore weak
evidence of absence."""
r("cell-43", "With the duplicated recording left in, p = 0.262.", """With the duplicated recording left in, p = 0.262. The 95% interval of the mean, -0.27 to 0.63, includes the
paper's value of about 0.30, so the data do not rule out an effect of the paper's size. Removing a
straight line over the run does not bring it out (d' = 0.128, p = 0.409).""")
r("cell-46", "gives d' = 0.223, p = 0.031.", """gives d' = 0.223, p = 0.031. So does removing a straight line over the run from each voxel, a step the paper does
not describe (d' = 0.762, p = 0.018). Eleven recordings have d' = 0, so the test rests on 23. The result is
a near miss, and the 95% interval of the mean (-0.15 to 0.54) includes the paper's value of about 0.43.""")
r("cell-49", "so there is no marginal effect.", """so no marginal effect is found. The 95% interval of the mean, -0.29 to 0.39, includes the paper's value of
about 0.15.""")
r("cell-52", "No reading gives p < 0.05.", """No reading gives p < 0.05. This is weak evidence of absence, as the regions the paper calls positive are not
above chance here either.""")
r("cell-53", "variant with each subject's own segmented hippocampus was not run.", """variant with each subject's own segmented hippocampus was not run: it needs a segmentation tool that the
paper does not name, and the criterion lets the atlas mask decide.""")
S["cell-57"] = """## Encoding activity classified as one of the two vocabulary tasks

The criterion leaves open the training set (all four blocks, or the training blocks of each fold), the
first 4 encoding volumes (dropped or kept), and the mean removed from the encoding volumes (their own,
or that of the training data). "Their own" can mean one mean over the encoding blocks together (joint)
or one for each block. Every reading is run.

**The adopted reading is an assumption**, and both encoding claims depend on it:

- all four blocks train, as the paper "trained the pattern classifier on the distractor-condition and
  independent vocabulary task activity";
- the first 4 volumes are dropped, as the reason the Methods give, hemodynamic lag, holds for encoding
  too. The Methods state the step only for "each 48-volume vocabulary task";
- the encoding volumes are centered on their own joint mean. The Methods center patterns "around their
  means", and the adopted reading of the vocabulary blocks, (1b), takes one mean over all blocks.
  Centering each encoding block would be the counterpart of (1a), which the paper cannot have used.

**When this was chosen.** Not before the results were seen. During development the results of the
readings then implemented were printed together before a choice was written down. The first version of
this notebook adopted centering by block (52.84%, p = 0.054), and gave as one reason that its standard
error was close to that of the paper's Figure 4. That is a result and is no reason; it is withdrawn. The
joint mean was added when the verifier pointed out that it had not been run. It was adopted for the
reason above before its result was computed.

**What this can test.** Removing the encoding volumes' own mean also removes any constant pattern they
share with the distractor-condition vocabulary task. The table below shows how much: given the very
blocks it was trained on, centered on their own mean, the classifier does not recognize them."""
S["cell-61"] = """**Result: not reproduced, resting on an assumption and unstable.** Under the adopted reading 51.44% of
encoding volumes are classified as the distractor-condition task, within a point of the paper's 52.0%,
but the test gives Z = 0.70, p = 0.242. This is not a clear null, because the readings give all three
outcomes:

- Keeping all 48 volumes, with everything else as adopted, gives 52.21%, Z = 1.79, p = 0.037, which
  would reproduce the claim (the paper has 52.0%, Z = 1.89, p = 0.030).
- Every other reading with the encoding volumes' own means gives p of 0.054 or more; centering by block,
  adopted in the first version, gives 52.84%, p = 0.054.
- Removing the training data's mean gives 64 to 77% with p < 0.001, which would be a partial
  reproduction.

Small changes also cross 0.05: all three encoding blocks (52.03%, p = 0.025), or centering over 48
volumes before dropping 4 (53.68%, p = 0.002). The own-mean readings can hardly detect a shared mean
pattern: given its own training blocks in place of the encoding blocks, the classifier labels 37% (joint) or 40% (by block)
of them as the distractor condition, and 100% when the training data's mean is removed. The effect is
not specific to left DLPFC either: the left hippocampus, which does not discriminate the tasks, gives
51.9%, p = 0.023."""
S["cell-64"] = """**Result: reproduced, resting on an assumption.** Under the adopted reading 49.67% of encoding volumes
are classified as the distractor-condition task, p = 0.623 (the paper shows about 50.5%), and every
reading with the encoding volumes' own means gives p of 0.10 or more. With the training data's mean
removed instead, the percentage is 60 to 66% and p is 0.005 or less, which would not reproduce the claim.
The own-mean readings can hardly detect a shared mean pattern in this region either (38% for the
classifier's own training blocks), so this is weak evidence of absence."""
S["cell-67"] = """**Result: not reproduced.** The proportion classified as the distractor-condition task rises over the
encoding period, from 37% in the first four volumes used to between 52 and 61% from the fifth group of
four on. With one point per volume, r = 0.80 under the adopted reading and 0.80 to 0.94 under all of them
(0.79 to 0.82 with all three encoding blocks), where the paper has -0.31. The rise is present in both task
orders (0.89 and 0.52) and in any 35 consecutive volumes (r of at least 0.59). As a mean of per-recording
correlations it is 0.29 (p = 0.043 on 33 degrees of freedom, 0.045 on the 32 that 34 recordings give),
positive in 26 of the 29 recordings where it is defined. This is the pattern the paper says would point to
temporal proximity. The volumes of a block are not independent, so the p-values of reading (a) are too
small. Removing a straight line over the run leaves the rise (r = 0.90), so a linear drift does not
explain it; the response to block onset, or slow change of another shape, still could."""
r("cell-68", "not found.\n", """not found. They are weak nulls: slow signal change leaves the classifier of the vocabulary tasks with
little power, and the encoding result changes with details the paper does not give.
""")
r("cell-68", "Were slow signal changes removed before classification?", """Were slow signal changes removed before classification? Were the first 4 encoding volumes dropped, and which
mean was removed from the encoding volumes?""")
E
python3 $TMPDIR/dev/edit.py; grep -n "PrC  \|left DLPFC  " $TMPDIR/dev/dev.log | sed -n 1,3p; grep -c "—\|–" $TMPDIR/dev/new.ipynb; grep -n "rather" $TMPDIR/dev/new.ipynb | head; python3 - <<'E'
import re,os
t=open(os.environ["TMPDIR"]+"/dev/dev.log").read()
z=t[t.index("d' exactly 0"):].splitlines()[1:7]
v=[list(map(int,re.findall(r"\b\d+\b",l))) for l in z]; print([sum(c) for c in zip(*v)], len(z)*68)
E
```

```
73 cells
250:PrC                      1.12          8.13   True    7.51  (-24, -73, 40)  10.82  4933.0              False
252:left DLPFC               7.71          8.45   True    8.45    (-51, 8, 28)   9.00   391.0              False
270:PrC                      1.09          8.27  False     NaN           NaN  NaN    NaN                NaN
1
[41, 163, 168, 37, 37] 408
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/dev/text.py <<'E'
r("cell-22c", "The three recordings with the lowest `template_r` among those a reader might doubt (sub-30, sub-02 and\nsub-38) follow", "The three recordings with the lowest `template_r` (sub-30, sub-02 and sub-38) follow")
r("cell-61", "would reproduce the claim (the paper has 52.0%, Z = 1.89, p = 0.030).", "would reproduce the claim (the paper has 52.0%, Z = 1.89, p = 0.030). It is the same under (1b) and (1c).")
r("cell-61", "- Every other reading with", "- All the other readings with")
r("cell-64", "removed instead, the percentage", "removed instead, over the same two blocks, the percentage")
r("cell-67", "from 37% in", "from 37.5% in")
E
python3 $TMPDIR/dev/edit.py && cp $TMPDIR/dev/new.ipynb entries/bursley-2016/reproduce_bursley_2016.ipynb
python3 - <<'E'
p='entries/bursley-2016/README.md'; s=open(p).read()
i=s.index("Checks made that passed"); print(s[i-200:])
E
python tools/entry.py check entries/bursley-2016 2>&1 | tail -15; date -u
```

```
73 cells
ub-11's images are missing and the image analyses use 34 recordings. The paper used SPM8 in MATLAB;
here its steps are re-implemented from its source, with ANTs for coregistration and normalization.

Checks made that passed: block counts, order and timing against the paper; every recording fits its own
subject's task order better than the other one; the blocks and the images share a clock; the normalized
images overlap the template; the realignment finds a known displacement; the classifier separates
encoding from vocabulary blocks.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/bursley-2016-01.yaml`](../../attempts/bursley-2016-01.yaml).

- `reproduce_bursley_2016.ipynb`: the analysis. It takes about 17 minutes on 4 CPUs, most of it
  registration, and streams 3.7 GB.
- `offline.py`: loading, labelling of the blocks, realignment, normalization, first and second level,
  and the pattern analyses. Other notebooks on this dataset can import it.

0 error(s)
Wed Dec 30 23:20:41 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/bursley-2016/README.md'; s=open(p).read()
a='''Checks made that passed'''
s=s.replace(a,'''Three things to know before using the outcomes. The encoding map result (two of four clusters) depends on
counting any local maximum as a peak and on the normalization. The null results of the pattern analyses are
weak evidence of absence, as slow signal change leaves the classifier little power. The two results on
encoding activity depend on which mean is removed from the encoding volumes and on whether the first 4 are
dropped, which the paper does not say; for left DLPFC the readings give all three outcomes.

'''+a,1)
s=s.replace("images overlap the template;","images overlap the template, shown for the three with the lowest correlation;")
open(p,'w').write(s)
E
unset OMP_NUM_THREADS OPENBLAS_NUM_THREADS MKL_NUM_THREADS
timeout 4500 python tools/entry.py all entries/bursley-2016 2>&1 | tail -8; date -u; cat executed/bursley-2016/result.json
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rec.py <<'PY'
import re
p='attempts/bursley-2016-01.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
# fig3
r('''(2a) finds 1 and (2b) 2. Other clusters''','''(2a) finds 1 and (2b) 2. With the affine part of the normalization alone (2a) finds 1, left DLPFC, so the
    PrC match also depends on the normalization. Other clusters''')
r('''"a peak". The outcome
    depends on it.''','''"a peak" (18 neighbours, as in SPM8). The outcome
    depends on it.''')
# discrimination
r('''(d' 0.41, p = 0.003). Questions''','''(d' 0.41, p = 0.003), which differ in stimuli, task and time. The test has little power. In 31 of 68
    folds all test volumes get one label, 5 recordings have d' = 0 and drop out of the test (n = 29), and the
    95% interval of the mean d', -0.27 to 0.63, includes the paper's value. With a straight line over the run
    removed from each voxel, which the paper does not describe, p = 0.409. Questions''')
r('''pooled counts and C = 1 are shown as the main reading,
    chosen before any pattern result was seen, from the Methods''','''pooled counts and C = 1 are shown as the main reading,
    chosen from the Methods''')
r('''"the
    remaining blocks"). Every reading gives the same outcome.''','''"the
    remaining blocks"). It cannot be shown to have been chosen before the results were seen, as an earlier version
    said. Every reading gives the same outcome.''')
r('''with d' 0.223 and p = 0.031. Order A''','''with d' 0.223 and p = 0.031. Another passes too, a straight line over the run removed from each voxel, which
    the paper does not describe (d' 0.762, p = 0.018). 11 recordings have d' = 0, so the test rests on 23, and the
    95% interval of the mean, -0.15 to 0.54, includes the paper's value. Order A''')
r('''is 0.270, so none falls between 0.05 and 0.10.''','''is 0.270, so none falls between 0.05 and 0.10. 7
    recordings have d' = 0 (n = 27 in the test), and the 95% interval of the mean is -0.29 to 0.39.''')
r('''shows about -0.21. No
    reading gives p < 0.05.''','''shows about -0.21. No
    reading gives p < 0.05. This is weak evidence of absence, as the regions the paper calls positive are
    not above chance here either. 7 recordings have d' = 0 (n = 27 in the test).''')
r('''variant with each subject's segmented hippocampus was not run.''','''variant with each subject's segmented hippocampus was not run, as the paper names no segmentation tool and the
    criterion lets the atlas decide.''')
# encoding
a=s.index("  measured: 52.84\n"); b=s.index("- claim: fig4-prc-encoding-not-above-chance")
s=s[:a]+'''  measured: 51.44
  notes: Under the adopted reading 51.44% (s.e. 1.12), Z = 0.70, p = 0.242, n = 34. The mean is within
    tolerance of 52.0% and the test does not pass. The outcome is unstable, as the readings give all three
    outcomes. Keeping all 48 encoding volumes gives 52.21%, Z = 1.79, p = 0.037, which would reproduce the
    claim. All other readings with the encoding volumes' own means give p of 0.054 to 0.639, among them
    centering by block (52.84%, p = 0.054), which the first version adopted. With the training data's means
    removed the percentage is 64 to 77% with p < 0.001, which would be a partial reproduction. All three
    encoding blocks give 52.03%, p = 0.025, and centering over 48 volumes before dropping 4 gives 53.68%, p = 0.002.
    With the duplicated recording left in p = 0.168. The own-mean readings can hardly detect a shared mean
    pattern. Given the distractor-condition blocks it was trained on, the classifier labels 37% of them as that
    condition, and 100% when the training data's mean is removed. The left hippocampus, which does not
    discriminate the tasks, gives 51.9%, p = 0.023, so the effect is not specific to left DLPFC. Questions for
    the authors, which blocks trained this classifier, were the first encoding volumes dropped, and which mean
    was removed from the encoding volumes?
  deviations:
  - Preprocessing and recordings as for fig4-dlpfc-discriminates-vocabulary-tasks.
  - Assumed, training on all four vocabulary blocks ("We trained the pattern classifier on the
    distractor-condition and independent vocabulary task activity", Results).
  - Assumed, the first 4 encoding volumes dropped. The Methods give hemodynamic lag as the reason, which applies
    to encoding too, but state the step only for "each 48-volume vocabulary task".
  - Assumed, encoding volumes centered on their own mean over both encoding blocks together (Methods,
    "centered around their means"), as the adopted reading of the vocabulary blocks takes one mean over all
    blocks, and centering each block is the counterpart of a reading that leaves no classifier.
  - These choices were not made before the results were seen. The results of the readings then implemented had
    been printed when the first version chose centering by block. The joint mean was adopted after round 1 of
    verification, before its own result was computed. The first version also cited the standard error in
    Figure 4 as support; that is a result, and it is withdrawn as a reason.
  - A first version of the code centered the encoding volumes before dropping the first 4. That gives p
    below 0.05 and is shown in the notebook as a sensitivity check. The order was corrected because the Methods
    exclude the volumes first and center the resulting patterns.
'''+s[b:]
a=s.index("  notes: Under the adopted reading 48.93%"); b=s.index("- claim: no-temporal-proximity-effect")
s=s[:a]+'''  notes: Under the adopted reading 49.67% (s.e. 1.04), Z = -0.31, p = 0.623, n = 34 (paper about 50.5%).
    Every reading with the encoding volumes' own means gives p of 0.10 or more (centering by block, adopted in
    the first version, gives 48.93%, p = 0.899). With the training data's means removed the percentage is 60 to
    66% with p of 0.005 or less, which would not reproduce the claim. The own-mean readings can hardly detect
    a shared mean pattern (38% for the classifier's own training blocks), so this is weak evidence of absence.
  deviations:
  - Assumed, the reading of fig4-dlpfc-encoding-classified-as-distractor, for the same reasons.
'''+s[b:]
a=s.index("  notes: With one point per volume r = 0.83"); b=s.index("  deviations:",a)
s=s[:a]+'''  notes: With one point per volume r = 0.80 over 44 volumes under the adopted reading (one-tailed
    p = 4.5e-11), and 0.80 to 0.94 under every reading of the classifier, where the paper has r(33) = -0.31.
    The percentage rises from 37.5% in volumes 5 to 8 to between 52 and 61% from volume 21 on, in both task orders
    (r 0.89 and 0.52). Any 35 consecutive volumes give r of 0.59 to 0.83. Reading (b), the mean of
    per-recording correlations, gives 0.29, p = 0.043 on the paper's 33 degrees of freedom and 0.045 on the 32
    of 34 recordings, positive in 26 of the 29 recordings where it is defined. The volumes are not
    independent, so the p-values of reading (a) are too small. Removing a straight line over the run leaves the
    rise (r = 0.90). The response to block onset or slow change of another shape could produce it as well as
    temporal proximity. Question for the authors, which 35 points does the correlation rest on?
'''+s[b:]
r('''so motion cannot be modelled or used to exclude subjects as in the paper.''','''so motion cannot be modelled or used to exclude subjects as in the paper. The
    archive's MRIQC table also gives a mean framewise displacement of at most 0.041 mm.''')
# round 1
Q=[]
def c(claim,agrees,outcome,reason,response): Q.append((claim,agrees,outcome,reason,response))
nul="Every reading's interval and the number of recordings that enter the test are now printed. "
c("fig2-distractor-improves-recall",True,"reproduced","8.73 (1.75) against 7.94 (1.88), t(34) = 2.142, p = 0.039, n = 35. All three values are within tolerance. The result is thin: Wilcoxon p = 0.056, and neither distractor block alone reaches 0.05.","No change.")
c("vocabulary-accuracy-no-difference",True,"reproduced","7.41 against 7.16, t(34) = 0.729, p = 0.471, matching the paper. The paper's SDs (2.54, 2.68) are those over the 70 task occurrences, not over subjects.","No change.")
c("vocabulary-rt-no-difference",True,"blocked","I queried the archive. No file name, table column or README entry offers reaction times or single-trial responses. The notebook never mentions the MRIQC derivatives.","The notebook now lists the derivatives and prints the columns of their two tables, which are image-quality measures.")
c("fig3-encoding-clusters",True,"partially_reproduced","Fragile. PrC and left DLPFC are found, 2 of 4, under both (2a) and (2b) with 34 recordings. Left MFG and right precentral have maximum t of 4.05 and 4.22 within 15 mm, against a threshold of 5.47. The outcome depends on accepting any local maximum as a peak. The conclusion must say the outcome rests on this choice.","The conclusion opens with that assumption. Local maxima now use 18 neighbours as SPM8 does, which changes no count. Added overlays of sub-30, sub-02 and sub-38, each recording's correlation with the others, and the group map with the affine part of the normalization alone, which finds 1 of 4. SPM8 itself was not run, as it needs MATLAB.")
c("table1-encoding-peaks",True,"not_reproduced","1 of 4 t-values and 0 of 4 sizes are within tolerance under (2a), and 0 and 0 under (2b). The PrC match lies in a 4,933-voxel cluster, against 116 in the paper.","No change.")
c("fig4-dlpfc-discriminates-vocabulary-tasks",True,"not_reproduced","Adopted reading d' = 0.177, Z = 0.45, p = 0.325. No reading gives p < 0.05; the two-fold readings span 0.313 to 0.466. No reading removes slow signal change. The paper describes no detrending, so the choice is faithful, but power is reduced. The nulls should not be read as strong evidence of absence. The positive control is weak.","Added the hits and false alarms of each fold, the number of recordings with d' = 0 and the n of each test, 95% intervals, and a variant with a straight line over the run removed. The notebook says the null is weak and the control shows only that the classifier runs. The statement that the reading was fixed before any result was seen is withdrawn, as it cannot be shown.")
c("fig4-prc-discriminates-vocabulary-tasks",True,"not_reproduced","d' = 0.194, Z = 1.40, p = 0.081. No reading at the Table 1 sphere is below 0.05. It is a near miss: p = 0.055 with 35 as deposited, and 0.031 at the peak found here (a variant).","The same additions. The conclusion calls it a near miss and reports that the variant without linear drift gives p = 0.018. That step is not in the paper or the criterion, so the outcome stays.")
c("fig4-mfg-marginal-discrimination",True,"not_reproduced","Z = 0.34, p = 0.368. Every reading gives p >= 0.10.","The same additions. No change of outcome.")
c("fig4-precentral-no-discrimination",True,"reproduced","d' = -0.119, p = 0.954, and p >= 0.05 under every reading. This is weak evidence, because the regions the paper calls positive are also null here.","The conclusion now says so.")
c("hippocampus-no-discrimination",True,"reproduced","p = 0.690 (left) and 0.827 (right), and p >= 0.05 under every reading with the deciding atlas mask. The same caveat applies. The subject-specific hippocampus variant was not run. This is stated, and the atlas mask decides.","The subject-specific variant was still not run, as the paper names no segmentation tool and the atlas decides. The notebook gives the reason.")
c("fig4-dlpfc-encoding-classified-as-distractor",True,"not_reproduced","Reading-dependent, borderline. Adopted reading 52.84%, within tolerance, but Z = 1.61, p = 0.054. All own-mean readings have p >= 0.054. All training-mean readings have p < 0.001 but 64 to 77%, which would be partially. A mean over both encoding blocks together also fits the wording and was not run. The own-mean choice is supported by comparing standard errors with the paper's Figure 4, which is a result. The outcome should be described as unstable, not as a clear null.","Ran the joint mean and adopted it, as it matches the adopted centering of the vocabulary blocks; this was decided before its result was computed. It gives 51.44%, p = 0.242, so the outcome stays. Keeping all 48 volumes under it gives p = 0.037, which would reproduce the claim. The outcome is described as unstable and the reading as an assumption not fixed before results were seen. The argument from standard errors is withdrawn. Added what each centering can detect, the hard margin (no difference from C = 1) and the rank-sum variant.")
c("fig4-prc-encoding-not-above-chance",True,"reproduced","Reading-dependent. Adopted reading 48.93%, p = 0.899. All own-mean readings have p >= 0.36, but all training-mean readings have p <= 0.005.","The adopted reading is now the joint mean, for the reason given for left DLPFC, with 49.67%, p = 0.623. The same outputs were added, and the conclusion says the evidence of absence is weak.")
c("no-temporal-proximity-effect",True,"not_reproduced","Under the deciding reading (a), r = +0.83, p about 1e-12, and r is 0.79 to 0.93 in every row. The paper has r = -0.31. Reading (b) gives r = 0.27, p = 0.057 for the adopted row, and p < 0.05 in every other two-block row. Reading (b) uses 33 degrees of freedom with 34 recordings; 32 would match the data.","With the joint mean r = 0.80, and reading (b) gives p = 0.043. The p-value on 32 degrees of freedom is printed beside that on 33. A variant without linear drift gives r = 0.90.")
import json,textwrap
def para(k,v,ind): 
    return "\n".join(textwrap.wrap(k+": "+json.dumps(v,ensure_ascii=False),108,initial_indent=ind,subsequent_indent=ind+"  ",break_long_words=False,break_on_hyphens=False))
out=["verifications:","- date: '2026-12-30'","  kind: agent",para("by","Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)","  "),
para("reviewed","Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file. The verifier queried the archive and ran the helpers on synthetic data. Its report is transcripts/bursley-2016/verifier-1-report.md. It found no place where the claims file misreads the paper, so no question to a reader was added.","  "),"  results:"]
for a,g,o,x,y in Q:
    out+= [f"  - claim: {a}",f"    agrees: {str(g).lower()}",f"    outcome: {o}",para("reason",x,"    "),para("response",y,"    ")]
s=s.rstrip("\n")+"\n"+"\n".join(out)+"\n"
open(p,'w').write(s)
PY
python3 $TMPDIR/dev/rec.py; executed/bursley-2016/.venv/bin/python -c "print(1)"; python - <<'E'
import yaml; d=yaml.safe_load(open('attempts/bursley-2016-01.yaml')); print(len(d['verifications'][0]['results']),[k for k in d]); print(d['verifications'][0]['results'][3]['reason'])
E
git diff --stat; grep -c "—" attempts/bursley-2016-01.yaml; grep -n "Every reading's interval" attempts/bursley-2016-01.yaml
```

```
Installed kernelspec registry-bursley-2016 in executed/bursley-2016/.venv/share/jupyter/kernels/registry-bursley-2016
0 error(s)
pass  reproduce_bursley_2016.ipynb  (831 s)
Wed Dec 30 23:34:54 UTC 2026
{
 "entry": "bursley-2016",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_bursley_2016.ipynb",
   "ok": true,
   "seconds": 831,
   "error": null
  }
 ]
}
```

```
Exit code 1
1
13 ['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications']
Fragile. PrC and left DLPFC are found, 2 of 4, under both (2a) and (2b) with 34 recordings. Left MFG and right precentral have maximum t of 4.05 and 4.22 within 15 mm, against a threshold of 5.47. The outcome depends on accepting any local maximum as a peak. The conclusion must say the outcome rests on this choice.
 attempts/bursley-2016-01.yaml                     | 209 ++++++++++++---
 entries/bursley-2016/README.md                    |   8 +-
 entries/bursley-2016/offline.py                   |  85 ++++--
 entries/bursley-2016/reproduce_bursley_2016.ipynb | 304 +++++++++++++++++-----
 4 files changed, 477 insertions(+), 129 deletions(-)
0
```

**Agent**

The clean run passes in 14 minutes. Now I'm checking that its outputs match the development log the conclusions were written from, then running the final record checks and building the handover.

**Agent calls Bash**

```bash
python - <<'E'
import json,os,re
nb=json.load(open('executed/bursley-2016/reproduce_bursley_2016.ipynb'))
log=open(os.environ["TMPDIR"]+"/dev/dev.log").read(); L=set(l.rstrip() for l in log.splitlines())
bad=[]; n=0
for c in nb['cells']:
    for o in c.get('outputs',[]):
        if o.get('name')=='stderr': bad.append(('STDERR',''.join(o['text'])[:200]))
        for l in ''.join(o.get('text',[])).splitlines():
            n+=1
            if l.rstrip() not in L: bad.append((c['id'],l[:160]))
print(n,"lines;",len(bad),"differ"); [print(b) for b in bad]
E
python tools/entry.py check entries/bursley-2016 2>&1 | tail -5; python tools/entry.py handover entries/bursley-2016 | tail -3
grep -n "rather\|—" attempts/bursley-2016-01.yaml entries/bursley-2016/*.md entries/bursley-2016/offline.py entries/bursley-2016/*.ipynb | cut -c1-160
git status --short | grep -v '^??'; ls tests | head; date -u
```

**Agent calls Bash**

```bash
sed -n '/claim: fig4-dlpfc-discriminates/,/claim: no-temporal/p' attempts/bursley-2016-01.yaml | head -150; ls tools/*.py; git diff --stat
```

```
635 lines; 2 differ
('cell-20', '34 recordings processed in 13.0 min')
('cell-38', '35 sets of patterns classified in 28 s; every classifier converged')
0 error(s)
wrote executed/bursley-2016/handover
 M attempts/bursley-2016-01.yaml
 M entries/bursley-2016/README.md
 M entries/bursley-2016/offline.py
 M entries/bursley-2016/reproduce_bursley_2016.ipynb
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
test_reuse_targets.py
Wed Dec 30 23:35:37 UTC 2026
```

```
- claim: fig4-dlpfc-discriminates-vocabulary-tasks
  outcome: not_reproduced
  notebook: reproduce_bursley_2016.ipynb
  output: claim:fig4-dlpfc-discriminates-vocabulary-tasks
  notes: Mean d' 0.177 (s.e. 0.222), Z = 0.45, p = 0.325, n = 34 under the adopted reading (paper Z = 1.99,
    p = 0.023, mean d' about 0.30). No reading gives p < 0.05; the lowest is 0.313. Centering by block
    leaves no information for a linear classifier (d' = 0), four folds give d' of -1.3 to -1.8 because the
    crossed pairings confound task with time in the run, and C = 1 and a hard margin give identical
    results. With the duplicated recording left in p = 0.262, at the peak found here p = 0.461, by a
    rank-sum test p = 0.594. The same classifier separates encoding from vocabulary blocks in this region
    (d' 0.41, p = 0.003), which differ in stimuli, task and time. The test has little power. In 31 of 68
    folds all test volumes get one label, 5 recordings have d' = 0 and drop out of the test (n = 29), and the
    95% interval of the mean d', -0.27 to 0.63, includes the paper's value. With a straight line over the run
    removed from each voxel, which the paper does not describe, p = 0.409. Questions for the authors, over which volumes were patterns centered, which
    blocks trained each fold, and were slow signal changes removed?
  deviations:
  - Preprocessing as for fig3-encoding-clusters, without smoothing; 34 recordings.
  - Centering over all four blocks, two folds, pooled counts and C = 1 are shown as the main reading,
    chosen from the Methods (patterns are centered "prior to
    classification separately for each ROI"; training on "one block of each type" and testing on "the
[... 178 more lines not kept]
```

**Agent**

The round-1 revision of `bursley-2016-01` is finished, and no outcome changed. The verifier agreed with all 13 outcomes. The full re-run passed in 14 minutes, the entry check reports 0 errors, and the conclusions match the new numbers. Nothing was committed or pushed.

## What changed behind the outcomes
- **Encoding claims, new adopted reading:** the encoding volumes are now centered on one mean over both encoding blocks, the reading the verifier said was missing. It matches how the vocabulary blocks are centered, and I chose it before computing its result.

| Region | Before | Now | Outcome |
|---|---|---|---|
| Left DLPFC | 52.84%, p = 0.054 | 51.44%, p = 0.242 | not reproduced |
| PrC | 48.93%, p = 0.899 | 49.67%, p = 0.623 | reproduced |

- **The DLPFC encoding outcome is unstable:** keeping all 48 encoding volumes gives 52.21%, p = 0.037, which would reproduce the claim. Removing the training data's mean would make it a partial reproduction. The record now says this.

## Corrected
- **Order of choices:** the record said the pattern readings were chosen before any result was seen. The author transcript does not support that, so I withdrew it for both pattern analyses.
- **Figure 4 argument:** I also withdrew the standard-error comparison as a reason for the encoding reading, because it relies on a result.
- **Peak detection:** local maxima now use 18 neighbours, as SPM8 does. No cluster count changed.

## Added
- **Slow drift:** 37 of the 41 d' values that are exactly 0 come from recordings where both folds gave every test volume the same label. The null results are now described as weak evidence.
- **PrC discrimination:** removing a linear drift gives p = 0.018. The paper describes no such step, so the outcome stays not reproduced.
- **Encoding map:** using only the affine part of the normalization finds 1 of 4 clusters, not 2, so this partial reproduction is fragile.
- **Other outputs requested:**
  - per-subject alignment images
  - hard-margin and rank-sum results for the encoding analysis
  - the test on 32 degrees of freedom
  - the contents of the archive's MRIQC files

## Not done
- **SPM8 comparison:** SPM8 needs MATLAB, so the affine-only map stands in for it.
- **Subject-specific hippocampus masks:** the paper names no segmentation tool, and the criterion lets the atlas mask decide.
- **128 s high-pass variant:** I tried it and dropped it, because the classifier often failed to converge.
- **Reader questions:** none added, as the verifier found no misreading in the claims file.

## End of run

50 turns, 48 minutes, $3.32 at API prices, result: success.
