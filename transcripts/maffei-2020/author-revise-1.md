# maffei-2020 · author-revise-1 · run 52114204560

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/maffei-2020 transcripts/maffei-2020 paper questions | head -80; cat transcripts/maffei-2020/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/612f9e6c-422d-4516-b8bb-fa305cd2d18b/tool-results/behppisyk.txt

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
Sun Dec 27 13:24:40 UTC 2026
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
[... 185 more lines not kept]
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
sed -n 330,900p docs/protocol.md
```

**Agent calls Bash**

```bash
ls attempts | head; ls -d attempts/maffei* executed/maffei* transcripts/maffei*/* claims/maffei* summaries/maffei* questions/maffei*; cat entries/maffei-2020/README.md entries/maffei-2020/entry.yaml; wc attempts/maffei*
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
[... 470 more lines not kept]
```

```
adams-2017-01.yaml
agarwal-2018-01.yaml
aimon-2019-01.yaml
alasfour-2024-01.yaml
ali-2023-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml
alvarez-estevez-2022-01.yaml
amjad-2025-01.yaml
amjad-2025-02.yaml
ls: cannot access 'summaries/maffei*': No such file or directory
ls: cannot access 'questions/maffei*': No such file or directory
attempts/maffei-2020-01.yaml
claims/maffei-2020.yaml
executed/maffei-2020
transcripts/maffei-2020/author-report.md
transcripts/maffei-2020/author.md
transcripts/maffei-2020/claims-check-report.md
transcripts/maffei-2020/claims-check.md
transcripts/maffei-2020/claims-report.md
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/maffei-2020-01.yaml
```

```
<persisted-output>
Output too large (35.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/612f9e6c-422d-4516-b8bb-fa305cd2d18b/tool-results/bj4z69bu3.txt

Preview (first 2KB):
schema_version: 3
id: maffei-2020-01
datasets:
- archive: zenodo
  id: '4575702'
  version: '4575702'
  doi: 10.5281/zenodo.4575702
  relation: primary
paper: doi:10.1371/journal.pone.0234695
date: 2026-12-27
entry: maffei-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/maffei-2020/visspeech.py; ls -la executed/maffei-2020; cat questions/README.md | head -60
```

```
"""Zenodo record 4575702 (version 4575702): three SPM12 group analyses of Maffei et al. (2020).

Loading, SPM's random field inference for an F-map, clusters, regions of interest, and t-contrasts per
time bin. Where each setting comes from:

- design, F-contrast, non-sphericity, smoothness, search volume: the deposited SPM.mat, as the claims
  file asks ("those of the deposited SPM analysis are used if it holds them").
- cluster-forming p < 0.001 and cluster-level FWE p < 0.05: criteria (Methods, fMRI analysis).
- region centres, 8 mm radius, p-FWE < 0.05/12: criteria (Methods, Regions of interest).
- 8 mm search around a coordinate of Table 1: criteria.
- 18-neighbour clusters and maxima, the three highest maxima per cluster more than 8 mm apart, the
  formulas of `ec_density`, `p_rf` and `p_peak`: SPM12's own (spm_clusters, spm_max, spm_list,
  spm_ECdensity, spm_P_RF, spm_P), written again here. SPM12 is the paper's software (Methods, fMRI
  data preprocessing).
- FDR: Benjamini-Hochberg over 12 bins (criteria).
"""

import functools
import hashlib
import io
[... 308 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells'][a:b],a):
    print(f"=== [{i}] {c['cell_type']} id={c.get('id')} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('--- out:'); print(''.join(t)[:6000])
E
ls executed/maffei-2020/*; python $TMPDIR/d.py executed/maffei-2020/reproduce_maffei_2020.ipynb 0 36
```

```
executed/maffei-2020/reproduce_maffei_2020.ipynb
executed/maffei-2020/result.json
=== [0] markdown id=cell-000 
# Reproducing Maffei et al. (2020) from Zenodo record 4575702

Paper. Maffei V, Indovina I, Mazzarella E, Giusti MA, Macaluso E, Lacquaniti F, Viviani P (2020). Sensitivity of
occipito-temporal cortex, premotor and Broca's areas to visible speech gestures in a familiar language. *PLoS ONE*.
[doi:10.1371/journal.pone.0234695](https://doi.org/10.1371/journal.pone.0234695). The claims file was written from the
version of record as Europe PMC serves it (PMC7304574), without figure images.

Dataset. [Zenodo record 4575702](https://zenodo.org/records/4575702), doi:10.5281/zenodo.4575702. A record id pins a
version, and this deposit has one version. The paper cites another record, 3881470; its three files have the same MD5
(shown below), so the choice between them changes nothing. Files read, whole and in memory, each checked against the
record's MD5:

| File | MD5 |
|---|---|
| Lang.zip | 63b7b2a9f43078d33901e41d633b60cc |
| TimeRev.zip | cfabda6a112ac567ae6e3dfcac50456d |
| LangxTimeRev.zip | 80a3bfdce7fd41238a173adfb272e631 |
[... 359 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/d.py executed/maffei-2020/reproduce_maffei_2020.ipynb 36 100
```

**Agent calls Bash**

```bash
cat claims/maffei-2020.yaml
```

```
<persisted-output>
Output too large (63.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/612f9e6c-422d-4516-b8bb-fa305cd2d18b/tool-results/bb96n1xo9.txt

Preview (first 2KB):
=== [36] markdown id=cell-036 
### table1-interaction-lingual

> Language and rendering mode interact in the left lingual gyrus (LG).
=== [37] code id=cell-037 ['claim:table1-interaction-lingual']
lingual = table_claim(inter, 464, [((-18, -62, 0), 5.46), ((-26, -66, 8), 3.91), ((-22, -52, -6), 3.29)])
--- out:
cluster-level p-FWE = 6.3e-06, significant: True
k = 464 (paper 464), within 10%: True
peak (-18, -62, 0): found (-18, -62, 0), 0.0 mm away, F = 5.457 (paper 5.46), within 10%: True
peak (-26, -66, 8): found (-26, -66, 8), 0.0 mm away, F = 3.907 (paper 3.91), within 10%: True
peak (-22, -52, -6): found (-22, -52, -6), 0.0 mm away, F = 3.294 (paper 3.29), within 10%: True

=== [38] markdown id=cell-038 
**Result: reproduced.** The cluster is significant (k = 464, p-FWE = 6.3e-06, F = 5.46, 3.91 and 3.29), and every peak is at the coordinates of Table 1.
=== [39] markdown id=cell-039 
[... 21 more lines not kept]
```

```
<persisted-output>
Output too large (80.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/612f9e6c-422d-4516-b8bb-fa305cd2d18b/tool-results/by2oaptab.txt

Preview (first 2KB):
# Claims for Maffei et al. (2020), PLoS ONE, "Sensitivity of occipito-temporal cortex, premotor
# and Broca's areas to visible speech gestures in a familiar language",
# doi:10.1371/journal.pone.0234695, on Zenodo record 4575702.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record as served by Europe PMC (PMC7304574, open access JATS XML
# flattened to text), in paper/10.1371-journal.pone.0234695.txt, with its Methods, Results, figure
# legends and Table 1. The supporting information is four example video clips (AVI), one per
# condition; no result rests on them. No PDF was supplied, so no figure image was read; what the
# figures show is taken from the legends and the Results. The paper links no code. Software named:
# SPM12 in MATLAB R2013 (fMRI), Caret5 (display), Presentation (stimuli).
#
# Dataset: the Data Availability statement cites doi:10.5281/zenodo.3881470 ("fMRI dataset related to
# the study ...", published 2020-06-06). Record 4575702 is a separate Zenodo record (its own concept
# record, 4575701) with the same title, listed as a supplement to this paper. Both descriptions say
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/d.py executed/maffei-2020/reproduce_maffei_2020.ipynb 40 62 | cut -c1-900
```

```
=== [40] code id=cell-040 ['claim:fig3-fga-fgb-separate']
a, b = fga["where"], fgb["where"]
xyz = vs.coordinates(lang)
gap = np.linalg.norm(xyz[a][:, None] - xyz[b][None], axis=-1)
print(f"FGa {a.sum()} voxels, FGb {b.sum()} voxels, in common: {(a & b).sum()}")
print(f"smallest distance between voxel centres: {gap.min():.2f} mm (voxels are 2 mm); FGb voxels within 4 mm of FGa: {(gap.min(0) <= 4).sum()}")
for p in (0.005, 0.001, 0.0005):
    A = [c for c in vs.clusters(lang, p_form=p) if vs.near(c["maxima"], (-34, -66, -14))][0]["where"]
    B = [c for c in vs.clusters(mode, p_form=p) if vs.near(c["maxima"], (-30, -60, -4))][0]["where"]
    print(f"cluster-forming p < {p}: {A.sum()} and {B.sum()} voxels, {(A & B).sum()} in common")
--- out:
FGa 265 voxels, FGb 137 voxels, in common: 0
smallest distance between voxel centres: 2.83 mm (voxels are 2 mm); FGb voxels within 4 mm of FGa: 5

--- out:
cluster-forming p < 0.005: 601 and 527 voxels, 2 in common

--- out:
cluster-forming p < 0.001: 265 and 137 voxels, 0 in common
cluster-forming p < 0.0005: 210 and 111 voxels, 0 in common
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/d.py executed/maffei-2020/reproduce_maffei_2020.ipynb 62 76 | cut -c1-900
```

```
=== [62] markdown id=cell-062 
**Result: not reproduced.** The interaction is not significant in either sphere (largest F = 1.94, corrected p = 0.53; no voxel above
p < 0.001), nor at the rendering-mode peak (F = 0.87, p = 0.57). Anywhere in the PMvi cluster it reaches at most F = 2.14. Table 1 of the
paper has no interaction row for PMvi either.
=== [63] markdown id=cell-063 
### roi-interaction-absent

> None of the posterior regions (MT+/V5, FFA, pITS, TVSA) nor PMvs/PMd shows an interaction between language and rendering mode.
=== [64] code id=cell-064 ['claim:roi-interaction-absent']
roi_table("LangxTimeRev", [r for r in vs.ROIS if r.split()[0] in ('MT+/V5', 'FFA', 'pITS', 'TVSA', 'PMvs/PMd')])
--- out:
              voxels     F              at  p_unc p_peak  k_inside p_cluster  k_whole p_whole
region                                                                                       
PMvs/PMd 1       242  1.90    (-42, 4, 54)   0.04   0.55         0         1        0       1
PMvs/PMd 2       247  1.32    (-48, 6, 48)   0.22   0.79         0         1        0       1
MT+/V5 left      257  1.98   (-36, -68, 6)  0.032    0.5         0         1        0       1
MT+/V5 right     257  2.24    (36, -58, 4)  0.014   0.33         0         1        0       1
pITS left         22  2.29   (-46, -80, 6)  0.012   0.25         0         1        0       1
pITS right        82  1.31    (44, -76, 2)   0.22    0.8         0         1        0       1
FFA left         256  1.50  (-32, -60, -8)   0.13   0.75         0         1        0       1
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/d.py executed/maffei-2020/reproduce_maffei_2020.ipynb 76 110 | cut -c1-900
```

**Agent calls Bash**

```bash
sed -n 1,330p attempts/maffei-2020-01.yaml | tail -n +75
```

**Agent calls Bash**

```bash
sed -n 330,630p attempts/maffei-2020-01.yaml
```

```
<persisted-output>
Output too large (33.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/612f9e6c-422d-4516-b8bb-fa305cd2d18b/tool-results/b9wf3jjq1.txt

Preview (first 2KB):
=== [76] markdown id=cell-076 
**Result: reproduced.** At all three peaks the mean difference is positive over bins 1 to 3 and negative over bins 6 to 8. At the OTS, bins 2 and
3 are significant early, and bin 8 late, narrowly (q = 0.048). The other bin numbering gives the same. This rests on the pooled t-test, an assumption. With the approximate
t(19) no late bin at the OTS is significant (smallest q = 0.16), and the criterion would not be met. The late phase is weak in the right IOG.
=== [77] markdown id=cell-077 
### fig4c-precuneus-opposite

> The precuneus shows the opposite trend to FGa, with lower activity for Italian clips in bins 3 and 4 and lower activity for Arabic clips in bins 7 and 8.
=== [78] code id=cell-078 ['claim:fig4c-precuneus-opposite']
b, a = course(lang, (0, -64, 44), "precuneus")
for name, r in (("pooled t", b), ("approx t(19)", a)):
    print(" ", name)
    phase(r, [3, 4], -1)
    phase(r, [7, 8], +1)
print("  pooled t, uncorrected p < 0.05")
phase(b, [7, 8], +1, "p")
[... 13 more lines not kept]
```

```
notebook: reproduce_maffei_2020.ipynb
  output: claim:fig4ef-early-forward
  assumed: true
  notes: Right IPS, Forward above Backward in bins 1 and 2 (q = 0.0001 and below 0.0001). Left FGb, bin
    1 (q = 0.0048) but not bin 2 (q = 0.063, uncorrected p = 0.026). With the other numbering, and with
    the approximate t(19), the right IPS holds in both bins and the left FGb in none, also partial. Open
    question for the authors, whether the t-tests were made across participants or in the group model.
  deviations:
  - A t-test across participants, t(19), needs participant images that are not in the record. Assumed
    instead, the t-contrast for each bin in the group ANOVA with its pooled error, 209 degrees of freedom
    (reading b of the criterion). The paper does not say which it used ("post-hoc t-tests on each time
    bin", Methods, fMRI analysis, last paragraph). An approximate t(19) from the variance components of
    the group model is shown and decides nothing.
  - Bin 1 is the first FIR bin, since the Methods call the first bin "one TR at stimulus onset" (fMRI
    analysis, paragraph 3). The other numbering is shown.
- claim: fig4d-left-ips-trend
  outcome: reproduced
  notebook: reproduce_maffei_2020.ipynb
  output: claim:fig4d-left-ips-trend
  assumed: true
[... 278 more lines not kept]
```

```
notes: The record holds three group-level fMRI analyses only. No responses are in it, nor in record
    3881470, which the paper cites and whose three files are the same (same MD5). The paper names no other
    deposit.
- claim: fig1d-dprime-above-zero
  outcome: blocked
  blocked_by: data_missing
  notes: The record holds three group-level fMRI analyses only. No responses are in it, nor in record
    3881470, which the paper cites and whose three files are the same (same MD5). The paper names no other
    deposit.
- claim: fig1d-bias-follows-rendering
  outcome: blocked
  blocked_by: data_missing
  notes: The record holds three group-level fMRI analyses only. No responses are in it, nor in record
    3881470, which the paper cites and whose three files are the same (same MD5). The paper names no other
    deposit.
- claim: language-task-more-sensitive
  outcome: blocked
  blocked_by: data_missing
  notes: The record holds three group-level fMRI analyses only. No responses are in it, nor in record
    3881470, which the paper cites and whose three files are the same (same MD5). The paper names no other
[... 236 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/d.py executed/maffei-2020/reproduce_maffei_2020.ipynb 78 93 | cut -c1-900
```

```
=== [78] code id=cell-078 ['claim:fig4c-precuneus-opposite']
b, a = course(lang, (0, -64, 44), "precuneus")
for name, r in (("pooled t", b), ("approx t(19)", a)):
    print(" ", name)
    phase(r, [3, 4], -1)
    phase(r, [7, 8], +1)
print("  pooled t, uncorrected p < 0.05")
phase(b, [7, 8], +1, "p")
--- out:

precuneus (0, -64, 44), language
                   1       2        3        4        5       6        7        8        9       10       11       12
mean x1000   -14.5000 -6.0000 -45.1000 -67.0000 -18.5000  6.8000  29.5000  25.3000  11.3000 -9.0000 -12.1000  12.1000
t             -0.9800 -0.3900  -3.2500  -4.5200  -1.2700  0.5800   2.3900   1.9600   0.8500 -0.6900  -0.8200   0.8300
p              0.3288  0.6969   0.0013   0.0000   0.2045  0.5638   0.0179   0.0508   0.3982  0.4904   0.4139   0.4090
q              0.5519  0.6969   0.0080   0.0001   0.4907  0.6150   0.0715   0.1523   0.5519  0.5885   0.5519   0.5519
approx t(19)  -0.7500 -0.3000  -2.4100  -3.4400  -0.9600  0.3900   1.6700   1.4000   0.6200 -0.5000  -0.6200   0.6300
approx p       0.4646  0.7669   0.0265   0.0027   0.3480  0.6982   0.1111   0.1762   0.5451  0.6250   0.5409   0.5381
approx q       0.7268  0.7669   0.1589   0.0329   0.7268  0.7617   0.4443   0.5285   0.7268  0.7500   0.7268   0.7268
  pooled t
[... 217 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/d.py executed/maffei-2020/reproduce_maffei_2020.ipynb 93 110 | cut -c1-900
```

```
=== [93] code id=cell-093 ['claim:fig4h-lingual-deactivation']
xyz = (-18, -62, 0)
b, a = course(inter, xyz, "left LG")
e = pd.DataFrame(vs.simple_effects(maps, xyz), index=range(1, 13)) * 1000
print("\nConditions relative to their mean, x1000 (the mean itself is not in the record):")
print(e.T.round(1).to_string())
for name, r in (("pooled t", b), ("approx t(19)", a)):
    print(" ", name)
    phase(r, [3, 4], -1)
for reading, bins in (("(a)", [3, 4]), ("(b)", [4, 5])):
    print(f"numbering {reading}: AB and IF are the two lowest in each bin:", [set(e.loc[x].nsmallest(2).index) == {"AB", "IF"} for x in bins])
print("correlation of time courses, relative to the mean of conditions: IB with AF", e["IB"].corr(e["AF"]).round(2), "; AB with IF", e["AB"].corr(e["IF"]).round(2))
--- out:

left LG (-18, -62, 0), interaction
                   1       2        3        4        5       6       7        8       9       10      11       12
mean x1000    26.1000  0.3000 -38.6000 -26.6000 -23.8000 -6.8000 -1.5000  16.3000  7.2000  2.4000  9.0000  15.5000
t              2.7700  0.0400  -4.8000  -3.1200  -3.0300 -0.9900 -0.2100   2.2100  0.9300  0.3100  1.0800   1.8000
p              0.0061  0.9709   0.0000   0.0021   0.0028  0.3240  0.8333   0.0279  0.3510  0.7551  0.2801   0.0726
q              0.0183  0.9709   0.0000   0.0111   0.0111  0.4680  0.9090   0.0670  0.4680  0.9061  0.4680   0.1453
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/maffei-2020.yaml'))
for c in d['claims']:
    if c['id'].startswith(('fig4','fig5','roi','fig2')) or 'fig3' in c['id']:
        print('##',c['id'],'\nS:',c['statement'],'\nQ:',c.get('quote'),'\nC:',c.get('criterion'),'\n')
E
```

```
## fig2-visual-speech-network 
S: Visual speech, all clips against rest, engages occipital and temporal cortex, parieto-frontal cortex, the insula, the cingulate cortex and motor and premotor areas. 
Q: significant effects were observed in occipital and temporal cortices ... as well as in parieto-frontal cortices ... in the insula, cingulate cortex, motor and premotor areas 
C: Group one-way ANOVA over the 12 FIR bins of the mean of all conditions [IF+IB+AF+AB]/4, participant effect removed (F(11,209)), with the F-contrast of bins 2 to 12 minus bin 1 (Methods, fMRI analysis). Settings of the non-sphericity correction are open; those of the deposited SPM analysis are used if it holds them, otherwise both readings in the opening comment. Clusters are formed at voxel-wise p < 0.001 and kept at cluster-level FWE p < 0.05 over the whole brain (Methods, fMRI analysis, last paragraph). The paper gives no coordinates and names no atlas for this map, so how a cluster is assigned to a region is open. The readings are labels from (a) the AAL atlas and (b) the Harvard-Oxford cortical atlas, two common MNI atlases. Reproduced when significant voxels fall in each of occipital, temporal, parietal, frontal, insular, cingulate, and precentral or premotor cortex; partially reproduced when in occipital cortex and at least three of the others. 

## fig4-fga-early-italian-late-arabic 
S: The posterior fusiform gyrus (FGa) is more active for Italian clips in early bins (1 to 3) and more active for Arabic clips in later bins (6 to 8), independently of rendering mode. 
Q: FG a showed enhanced earlier activity (see bins 1 th –3 th ) for Italian stimuli independently of rendering mode, and later activity for Arabic stimuli (6 th –8 th bins, compare grey and black lines in Fig 4 ) 
C: FIR estimates at the peak voxel of Table 1, left FGa (-34 -66 -14) (Figs 4 and 5 legends). Per bin, a two-sided post-hoc t-test of Italian against Arabic (over rendering modes), FDR corrected over the 12 bins at
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "t-test|t\(19\)|FWE-SVC|p-corr|post-hoc|FDR|T = 0|T=0" paper/*.txt | cut -c1-1800; grep -rln "verifications:" attempts | head -3; python - <<'E'
import json;s=json.load(open('schemas/'+[f for f in __import__('os').listdir('schemas') if 'attempt' in f][0]))
print(json.dumps(s.get('properties',{}).get('verifications') or s.get('$defs',{}).get('verification'),indent=1)[:5000]); print(list(s.get('$defs',{})))
E
ls schemas tools
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; mkdir -p $TMPDIR/x; cat > $TMPDIR/x/e.py <<'E'
import sys,io,zipfile,time
sys.path.insert(0,'entries/maffei-2020')
import visspeech as vs, scipy.io as sio, numpy as np
P=['/home']
def walk(o,p,out):
    if hasattr(o,'_fieldnames'):
        for f in o._fieldnames: walk(getattr(o,f),p+'.'+f,out)
    elif isinstance(o,np.ndarray) and o.dtype==object:
        for i,x in enumerate(o.ravel()): walk(x,p+'[]',out)
    else: out.setdefault(p,[]).append(o)
for n in vs.MD5:
    z=zipfile.ZipFile(io.BytesIO(vs.read_zip(n)))
    i=z.getinfo(n+'/SPM.mat'); print('\n#####',n,i.file_size,i.compress_size,i.date_time)
    b=z.read(n+'/SPM.mat')
    d=sio.loadmat(io.BytesIO(b),struct_as_record=False,squeeze_me=True); print([k for k in d], d.get('__header__'))
    s=d['SPM']; print([ (f) for f in s._fieldnames])
    out={}; walk(s,'SPM',out)
    size={}
    for p,v in out.items():
        nb=sum(x.nbytes if hasattr(x,'nbytes') else (x.data.nbytes if hasattr(x,'data') and hasattr(x.data,'nbytes') else 8) for x in v)
        size[p]=nb
        if any(isinstance(x,str) for x in v):
            u=list(dict.fromkeys(str(x) for x in v)); print(p,len(u),[t[:150] for t in u[:14]])
    print('biggest',sorted(size.items(),key=lambda t:-t[1])[:12])
E
executed/maffei-2020/.venv/bin/python -c 1 && executed/maffei-2020/.venv/bin/python $TMPDIR/x/e.py
```

```
Sun Dec 27 13:25:54 UTC 2026

##### Lang 1037980 981244 (2020, 6, 6, 10, 34, 58)
['__header__', '__version__', '__globals__', 'SPM'] b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Sat Jun  6 10:34:58 2020'
['xY', 'nscan', 'xX', 'xC', 'xGX', 'xM', 'xsDes', 'xVi', 'swd', 'xVol', 'Vbeta', 'VResMS', 'VM', 'xCon', 'SPMid']
SPM.xY.VY[].descrip 12 ['Contrast 1: Lang_Corr_bin1', 'Contrast 2: Lang_Corr_bin2', 'Contrast 3: Lang_Corr_bin3', 'Contrast 4: Lang_Corr_bin4', 'Contrast 5: Lang_Corr_bin5', 'Contrast 6: Lang_Corr_bin6', 'Contrast 7: Lang_Corr_bin7', 'Contrast 8: Lang_Corr_bin8', 'Contrast 9: Lang_Corr_bin9', 'Contrast 10: Lang_Corr_bin10', 'Contrast 11: Lang_Corr_bin11', 'Contrast 12: Lang_Corr_bin12']
SPM.xY.VY[].private.hdr.data_type 1 ['']
SPM.xY.VY[].private.hdr.db_name 1 ['']
SPM.xY.VY[].private.hdr.regular 1 ['r']
SPM.xY.VY[].private.hdr.descrip 12 ['Contrast 1: Lang_Corr_bin1', 'Contrast 2: Lang_Corr_bin2', 'Contrast 3: Lang_Corr_bin3', 'Contrast 4: Lang_Corr_bin4', 'Contrast 5: Lang_Corr_bin5', 'Contrast 6: Lang_Corr_bin6', 'Contrast 7: Lang_Corr_bin7', 'Contrast 8: Lang_Corr_bin8', 'Contrast 9: Lang_Corr_bin9', 'Contrast 10: Lang_Corr_bin10', 'Contrast 11: Lang_Corr_bin11', 'Contrast 12: Lang_Corr_bin12']
SPM.xY.VY[].private.hdr.aux_file 1 ['']
SPM.xY.VY[].private.hdr.intent_name 1 ['']
SPM.xY.VY[].private.hdr.magic 1 ['n+1']
SPM.xY.VY[].private.dat.fname 240 ['F:\\SPEECH\\analisi_fMRI_firstLevel\\ELSA\\FIR_4C_RespSubj_Dur0\\con_0001.nii', 'F:\\SPEECH\\analisi_fMRI_firstLevel\\ELSA\\FIR_4C_RespSubj_Dur0\\con_0002.nii', 'F:\\SPEECH\\analisi_fMRI_firstLevel\\ELSA\\FIR_4C_RespSubj_Dur0\\con_0003.nii', 'F:\\SPEECH\\analisi_fMRI_firstLevel\\ELSA\\FIR_4C_RespSubj_Dur0\\con_0004.nii', 'F:\\SPEECH\\analisi_fMRI_firstLevel\\ELSA\\FIR_4C_RespSubj_Dur0\\con_0005.nii', 'F:\\SPEECH\\analisi_fMRI_firstLevel\\ELSA\\FIR_4C_RespSubj_Dur0\\con_0006.nii', 'F:\\SPEECH\\analisi_fMRI_firstLevel\\ELSA\\FIR_4C_RespSubj_Dur0\\con_0007.nii', 'F:\\SPEECH\\analisi_fMRI_firstLevel
[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/maffei-2020 && python - <<'E'
s=open('visspeech.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('''    out["input_files"] = [str(v.fname) if np.size(v.fname) else "" for v in spm.xY.VY]
''','''    out["input_files"] = [str(v.fname) if np.size(v.fname) else "" for v in spm.xY.VY]
    paths = [str(v.private.dat.fname).split("\\\\") for v in spm.xY.VY]    # where the images were on the authors' disk
    out["input_images"] = [p[-1] for p in paths]
    out["input_folders"] = ["/".join(p[:-1]) for p in paths]
    out["mat_bytes"] = (z.getinfo(f"{name}/SPM.mat").file_size, z.getinfo(f"{name}/SPM.mat").compress_size)
    out["text"] = {"design": [str(t) for t in np.atleast_1d(spm.xsDes.Parameters)],
                   "masking": str(spm.xM.xs.Implicit_masking), "folder": str(spm.swd).split("\\\\")[-3:],
                   "contrasts": [f"{c.name} | {c.Vspm.descrip}" for c in np.atleast_1d(spm.xCon)],
                   "inputs": list(dict.fromkeys(out["inputs"]))}
''')
r('''    out["residual_correlation"] =''','''    out["residual_covariance"] = within
    out["residual_correlation"] =''')
r('''def df_of(m):
    return N_BINS - 1, m["erdf"]
''','''def df_of(m):
    return m.get("df", (N_BINS - 1, m["erdf"]))


def with_dependent_bins(m):
    """The analysis with both degrees of freedom multiplied by the Greenhouse-Geisser epsilon, and epsilon.

    A variant, not the paper's: SPM.mat models no covariance between bins, while its residuals have some.
    Epsilon is computed from the residual covariance of the 12 bins (bin and participant effects removed).
    """
    S = m["residual_covariance"]
    epsilon = float(np.trace(S) ** 2 / ((N_BINS - 1) * np.sum(S * S.T)))
    return {**m, "df": (epsilon * (N_BINS - 1), epsilon * m["erdf"])}, epsilon
''')
r('''    return {"mean": mean, "t": t, "p": p, "q": bh(p)}


def simple_effects''','''    return {"mean": mean, "t": t, "p": p, "q": bh(p)}


def pooled_false_positives(m, xyz):
    """Median over bins of the chance that the pooled t has p < 0.05 without an effect, if the approximate
    standard error of `across_participants`, with 19 degrees of freedom, is the right one."""
    ratio = across_participants(m, xyz)["t"] / bins_at(m, xyz)["t"]       # pooled over approximate standard error
    return float(np.median(2 * stats.t.sf(stats.t.isf(0.025, m["erdf"]) * ratio, N_SUBJECTS - 1)))


def participant_correlation(a, b, xyz=None):
    """Correlation over the 20 participants of their effects in two analyses, at a voxel or at every voxel.

    The errors of two contrasts may be correlated, and only this trace of it is in the record.
    """
    pa, pb = (m["beta"][N_BINS:N_BINS + N_SUBJECTS].astype(float) for m in (a, b))
    pa, pb = ((p[(slice(None), *voxel(a, xyz))] if xyz else p[:, a["mask"]]) for p in (pa, pb))
    pa, pb = pa - pa.mean(0), pb - pb.mean(0)
    return (pa * pb).sum(0) / np.sqrt((pa**2).sum(0) * (pb**2).sum(0))


def half_sum(a, b, xyz, r):
    """Mean, t and p per bin of (a + b) / 2, two contrasts at one voxel, if their errors correlate at r."""
    x, y = bins_at(a, xyz), bins_at(b, xyz)
    mean = (x["mean"] + y["mean"]) / 2
    se = np.sqrt(np.maximum(x["se"]**2 + y["se"]**2 + 2 * r * x["se"] * y["se"], 1e-12)) / 2
    p = 2 * stats.t.sf(np.abs(mean / se), a["erdf"])
    return {"mean": mean, "t": mean / se, "p": p, "q": bh(p)}


def simple_effects''')
open('visspeech.py','w').write(s)
E
cd ../..; cat > $TMPDIR/x/t.py <<'E'
import sys,os,pickle
sys.path.insert(0,'entries/maffei-2020')
import visspeech as vs, numpy as np
from scipy import stats
f=os.environ['TMPDIR']+'/maps.pkl'
if not os.path.exists(f): pickle.dump(vs.load_all(),open(f,'wb'))
maps=pickle.load(open(f,'rb')); L,M,I=(maps[n] for n in vs.MD5)
for n,m in maps.items():
    print(n,m['mat_bytes'],m['resels'],m['fwhm'],m['text'],m['input_images'][:2],len(set(m['input_folders'])))
    g,e=vs.with_dependent_bins(m); print('eps',e,vs.threshold(m),vs.threshold(g))
    cl=[c for c in vs.clusters(m) if c['p']<.05]; print([(c['k'],round(c['p'],5)) for c in vs.clusters(g)[:5]],[c['k'] for c in cl])
print('same order', L['input_folders']==M['input_folders']==I['input_folders'])
for a,b in ((L,M),(L,I),(M,I)):
    r=vs.participant_correlation(a,b); print(a['name'],b['name'],np.nanpercentile(r,[5,25,50,75,95]).round(2), [vs.participant_correlation(a,b,x).round(2) for x in ((-40,38,10),(-56,10,6),(-18,-62,0))])
for m,x in ((L,(-34,-66,-14)),(L,(38,-72,-4)),(L,(0,-64,44)),(L,(-44,6,50)),(M,(-24,-66,60)),(M,(30,-68,42)),(M,(-30,-60,-4)),(I,(-40,38,10)),(I,(-18,-62,0)),(I,(-56,10,6))): print(m['name'],x,round(vs.pooled_false_positives(m,x),3))
x=(-56,10,6)
for r in (-.5,0,.5,1):
  for n,a,b in (('IB',M,I),('AF',L,I),('AB',L,M)):
    h=vs.half_sum(a,b,x,r); print(r,n,h['t'][[7,8]].round(2),h['p'][[7,8]].round(4),[int(i)+1 for i in np.flatnonzero((h['q']<.05)&(h['mean']>0))])
s=vs.sphere_resels(L); print('pITS', s, vs.p_rf(0,L['F'][2][vs.voxel(L,(42,-74,-6))],vs.df_of(L),s), 82*stats.f.sf(L['F'][2][vs.voxel(L,(42,-74,-6))],11,209))
E
time executed/maffei-2020/.venv/bin/python $TMPDIR/x/t.py; ls -la entries/maffei-2020
```

```
Lang (1037980, 981244) [  1.          43.51499917 416.10343219 926.53328521] [5.72211156 5.7476587  5.24377437] {'design': ['32 condition, +0 covariate, +0 block, +0 nuisance', '32 total, having 31 degrees of freedom', 'leaving 209 degrees of freedom from 240 images'], 'masking': "Yes: NaN's treated as missing", 'folder': ['Fir_4condxAccur_Correct', 'TOUPLOAD', 'Lang'], 'contrasts': ['CondXbin | SPM{F_[11.0,209.0]} - contrast 1: CondXbin', 'contrast of interest | SPM{F_[11.0,209.0]} - contrast 2: condxbin 1', 'ALL | SPM{F_[11.0,209.0]} - contrast 3: ALL'], 'inputs': ['Contrast 1: Lang_Corr_bin1', 'Contrast 2: Lang_Corr_bin2', 'Contrast 3: Lang_Corr_bin3', 'Contrast 4: Lang_Corr_bin4', 'Contrast 5: Lang_Corr_bin5', 'Contrast 6: Lang_Corr_bin6', 'Contrast 7: Lang_Corr_bin7', 'Contrast 8: Lang_Corr_bin8', 'Contrast 9: Lang_Corr_bin9', 'Contrast 10: Lang_Corr_bin10', 'Contrast 11: Lang_Corr_bin11', 'Contrast 12: Lang_Corr_bin12']} ['con_0001.nii', 'con_0002.nii'] 20
eps 0.8169344164979001 2.997494346180008 3.2949920854348473
[(178, 0.00592), (169, 0.00777), (56, 0.36093), (53, 0.40071), (20, 0.94168)] [353, 265, 169]
TimeRev (3648416, 898930) [  1.          42.24254354 392.03400524 847.2364735 ] [5.90986779 5.90469444 5.404711  ] {'design': ['32 condition, +0 covariate, +0 block, +0 nuisance', '32 total, having 31 degrees of freedom', 'leaving 209 degrees of freedom from 240 images'], 'masking': "Yes: NaN's treated as missing", 'folder': ['Fir_4condxAccur_Correct', 'TOUPLOAD', 'TimeRev'], 'contrasts': ['timexbin | SPM{F_[11.0,209.0]} - contrast 1: timexbin', 'contrast of interest | SPM{F_[11.0,209.0]} - contrast 2: bin  x cond 1', 'ALL | SPM{F_[11.0,209.0]} - contrast 3: ALL'], 'inputs': ['Contrast 13: TimeRev_Corr_bin1', 'Contrast 14: TimeRev_Corr_bin2', 'Contrast 15: TimeRev_Corr_bin3', 'Contrast 16: TimeRev_Corr_bin4', 'Contrast 17: TimeRev_Corr_bin5', 'Contrast 18: TimeRev_Corr_bin6', 'Contrast 19: TimeRev_Corr_bin7', 'Contrast 20: TimeRev_Corr_bin8', 'Contrast 21: 
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/maffei-2020/visspeech.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('''    out["residual_covariance"] = within
''','')
r('''    out["fwhm"] = ''','''    K = np.diag(np.diag(out["V"]) ** -0.5)                # the model's own whitening: unequal variances per bin
    KX = K @ out["X"]
    R = (np.eye(len(Cy)) - KX @ np.linalg.pinv(KX)) @ K
    blocks = (R @ Cy @ R.T).reshape(N_SUBJECTS, N_BINS, N_SUBJECTS, N_BINS)
    out["whitened_covariance"] = np.mean([blocks[i, :, i, :] for i in range(N_SUBJECTS)], axis=0)
    out["fwhm"] = ''')
r('''    Epsilon is computed from the residual covariance of the 12 bins (bin and participant effects removed).
    """
    S = m["residual_covariance"]''','''    Epsilon is computed from the covariance of the 12 bins in the residuals left after the model's own correction
    for unequal variances, so it is 1 if that correction were enough.
    """
    S = m["whitened_covariance"]''')
open(p,'w').write(s)
E
rm $TMPDIR/maps.pkl
cat >> $TMPDIR/x/t.py <<'E'
T={'Lang':[(-34,-66,-14),(38,-72,-4),(0,-64,44)],'TimeRev':[(-24,-66,60),(-30,-60,-4),(30,-68,42)],'LangxTimeRev':[(-40,38,10),(-18,-62,0)]}
for n,m in maps.items():
    g,e=vs.with_dependent_bins(m)
    cl=vs.clusters(g)
    for x in T[n]:
        c=[c for c in cl if vs.near(c['maxima'],x)][0]; print(n,x,round(e,3),c['k'],round(c['p'],4), 'at the same extent & threshold', )
for n,r in (('Lang','PMvs/PMd 1'),('TimeRev','PMvi 2'),('Lang','FFA left'),('Lang','pITS right'),('TimeRev','FFA left'),('TimeRev','TVSA')):
    t=vs.roi_test(vs.with_dependent_bins(maps[n])[0],vs.ROIS[r]); print(n,r,t['p_peak'],t['p_cluster'])
E
time executed/maffei-2020/.venv/bin/python $TMPDIR/x/t.py | grep -E "eps|^Lang|^Time|^pITS"
```

```
Lang (1037980, 981244) [  1.          43.51499917 416.10343219 926.53328521] [5.72211156 5.7476587  5.24377437] {'design': ['32 condition, +0 covariate, +0 block, +0 nuisance', '32 total, having 31 degrees of freedom', 'leaving 209 degrees of freedom from 240 images'], 'masking': "Yes: NaN's treated as missing", 'folder': ['Fir_4condxAccur_Correct', 'TOUPLOAD', 'Lang'], 'contrasts': ['CondXbin | SPM{F_[11.0,209.0]} - contrast 1: CondXbin', 'contrast of interest | SPM{F_[11.0,209.0]} - contrast 2: condxbin 1', 'ALL | SPM{F_[11.0,209.0]} - contrast 3: ALL'], 'inputs': ['Contrast 1: Lang_Corr_bin1', 'Contrast 2: Lang_Corr_bin2', 'Contrast 3: Lang_Corr_bin3', 'Contrast 4: Lang_Corr_bin4', 'Contrast 5: Lang_Corr_bin5', 'Contrast 6: Lang_Corr_bin6', 'Contrast 7: Lang_Corr_bin7', 'Contrast 8: Lang_Corr_bin8', 'Contrast 9: Lang_Corr_bin9', 'Contrast 10: Lang_Corr_bin10', 'Contrast 11: Lang_Corr_bin11', 'Contrast 12: Lang_Corr_bin12']} ['con_0001.nii', 'con_0002.nii'] 20
eps 0.8330418948001376 2.997494346180008 3.2641045360136194
TimeRev (3648416, 898930) [  1.          42.24254354 392.03400524 847.2364735 ] [5.90986779 5.90469444 5.404711  ] {'design': ['32 condition, +0 covariate, +0 block, +0 nuisance', '32 total, having 31 degrees of freedom', 'leaving 209 degrees of freedom from 240 images'], 'masking': "Yes: NaN's treated as missing", 'folder': ['Fir_4condxAccur_Correct', 'TOUPLOAD', 'TimeRev'], 'contrasts': ['timexbin | SPM{F_[11.0,209.0]} - contrast 1: timexbin', 'contrast of interest | SPM{F_[11.0,209.0]} - contrast 2: bin  x cond 1', 'ALL | SPM{F_[11.0,209.0]} - contrast 3: ALL'], 'inputs': ['Contrast 13: TimeRev_Corr_bin1', 'Contrast 14: TimeRev_Corr_bin2', 'Contrast 15: TimeRev_Corr_bin3', 'Contrast 16: TimeRev_Corr_bin4', 'Contrast 17: TimeRev_Corr_bin5', 'Contrast 18: TimeRev_Corr_bin6', 'Contrast 19: TimeRev_Corr_bin7', 'Contrast 20: TimeRev_Corr_bin8', 'Contrast 21: TimeRev_Corr_bin9', 'Contrast 22: TimeRev_Corr_bin10', 'Contrast 23: TimeRev_Corr_bin11', 'Con
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/x/patch.py <<'E'
import json
P='entries/maffei-2020/reproduce_maffei_2020.ipynb'
nb=json.load(open(P)); C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a,s.count(a)); put(i,s.replace(a,b))
# header
rep(0,"Two choices the paper leaves open, stated here once.","The record starts at the group level. A match with Table 1 therefore shows that the table follows from the deposited group maps and that\nthe inference can be computed again, not that the result can be obtained from the participants' data.\n\nThree choices that the paper or the record leaves open, stated here once.")
i=src(0).index("1. *Post-hoc"); put(0,src(0)[:i]+'''1. *Post-hoc t-tests per bin.* The criteria allow (a) a t-test across participants, t(19), or (b) a t-contrast in the group
ANOVA with its pooled error. Outcomes rest on (b), an assumption. It is chosen because it is the only one that can be computed exactly:
(a) needs participant images, which are not in the record. The paper does not favour (b); the t-tests whose degrees of freedom it
prints (IFG-triang, behaviour) are t(19). An approximation of (a) from the model's variance components is shown beside it. It decides no outcome, and each conclusion says
where it would give another one.
2. *Bin numbers.* Bin 1 is taken as the first FIR bin: the Methods call "the first bin" "one TR at stimulus onset"
(fMRI analysis, paragraph 3). The other reading, one bin later, is shown each time.
3. *Direction of the contrasts.* No file says which condition is positive. The paper's order is assumed (Italian minus Arabic, Forward minus
Backward, [IF-IB] minus [AF-AB]). One sign per contrast is thus fixed by agreement with the paper, and the time-course claims test the pattern given that sign.''')
rep(3,'''"| smoothness FWHM (mm)", (m["fwhm"] * 2).round(1))''','''"| smoothness FWHM (mm)", (m["fwhm"] * 2).round(1))
    print("  search volume in resels, 0 to 3 dimensions:", m["resels"].round(2), "| FWHM (voxels):", m["fwhm"].round(3),
          "| SPM.mat bytes, unpacked and in the zip:", m["mat_bytes"])''')
rep(4,"their own smoothness.","their own smoothness. The resels and FWHM printed are all that the cluster p-values below need besides k. SPM.mat is about 3.6 MB in two\nanalyses and 1.0 MB in Lang only because Lang's was saved compressed: packed in the zips, the three have about the same size.")
rep(5,'''print("\\nDirection of''','''    print("   epsilon of the bins after the model's own correction (1 if independent):", round(vs.with_dependent_bins(m)[1], 2),
          "| F at p = 0.001 with the degrees of freedom so reduced:", round(vs.threshold(vs.with_dependent_bins(m)[0]), 2))
print("\\nDirection of''')
rep(6,'''The printed residual correlations show whether that holds.
These settings are used throughout.''','''That does not hold: neighbouring bins
correlate at 0.19 to 0.25 in the residuals, where independent bins would give -0.09. The Greenhouse-Geisser epsilon of the 12 bins, after the model's own correction for
unequal variances, is 0.76 to 0.83, so the deposited p-values are too small. The deposited settings decide every outcome, as the
criteria ask. A variant with both degrees of freedom multiplied by epsilon is shown for each cluster and region ("dependent bins"). It is not the paper's method. The t-tests
per bin compare one bin at a time and depend little on the covariance between bins.''')
rep(6,"order is consistent with the data, not shown by them.","order is consistent with the data, not shown by them. A check over all time-course claims follows them below.")
rep(10,'''"| with a file name:", sum(bool(f) for f in m["input_files"]),
          "| description of the first:", m["inputs"][0])''','''"| with a file name in VY.fname:", sum(bool(f) for f in m["input_files"]),
          "| description of the first:", m["inputs"][0])
    print("    VY.private keeps their old paths:", m["input_images"][0], "to", m["input_images"][11], "in each of", len(set(m["input_folders"])),
          "participant folders on the authors' disk")''')
rep(10,'''f.startswith(group)])''','''f.startswith(group)])
print("same participants in the same order in the three analyses:", lang["input_folders"] == mode["input_folders"] == inter["input_folders"])''')
rep(11,'''    print(name, "| contrast names:", [c["name"] for c in m["contrasts"].values()], "| inputs:", m["inputs"][0])
''','''    print(name)
    for field, text in m["text"].items():
        print("   ", field, ":", text)
''')
put(13,src(13)+'''
The maps are the authors' own, so a match shows that Table 1 follows from the deposit, not from participants' data. The last line of each output is
the variant with dependent bins (see the data check).''')
rep(14,"measured_f = []","dependent = {n: vs.with_dependent_bins(m)[0] for n, m in maps.items()}\nfound_dependent = {n: vs.clusters(m) for n, m in dependent.items()}\nmeasured_f = []")
rep(14,"    return c\n" if src(14).endswith("    return c\n") else "    return c",'''    v = min((x for x in found_dependent[m["name"]] if vs.near(x["maxima"], first)), key=lambda x: vs.near(x["maxima"], first)[0])
    print(f"variant, dependent bins: k = {v['k']}, p-FWE = {v['p']:.2g}, significant: {v['p'] < 0.05}")
    return c''')
rep(44,'''    for r, xyz in vs.ROIS.items():
        t = vs.roi_test(m, xyz)''','''    for r, xyz in vs.ROIS.items():
        t, d = vs.roi_test(m, xyz), vs.roi_test(dependent[n], xyz)''')
rep(44,'''"p_whole": whole})''','''"p_whole": whole,
                     "dep_peak": d["p_peak"], "dep_cluster": d["p_cluster"]})''')
rep(44,'''("p_unc", "p_peak", "p_cluster", "p_whole"):''','''("p_unc", "p_peak", "p_cluster", "p_whole", "dep_peak", "dep_cluster"):''')
rep(44,'''whole extent: {list(t.index[t.p_whole < vs.ALPHA_ROI])}")''','''whole extent: {list(t.index[t.p_whole < vs.ALPHA_ROI])}")
    print(f"variant, dependent bins (dep_): peak level {list(t.index[t.dep_peak < vs.ALPHA_ROI])}; cluster level {list(t.index[t.dep_cluster < vs.ALPHA_ROI])}")''')
rep(43,"extents for its ROI rows.","extents for its ROI rows. The columns `dep_` give the two levels in the variant with dependent bins.")
put(52,src(52)+'''
t = roi.loc[("Lang", "pITS right")]
print(f"right pITS peak: random field p = {vs.p_rf(0, t.F, vs.df_of(lang), vs.sphere_resels(lang)):.4f}, Bonferroni over its {t.voxels} voxels p = {t.voxels * t.p_unc:.4f}; SPM takes the smaller")''')
rep(69,"The approximation decides no outcome.","The approximation decides no outcome. The line under each table gives the pooled test's rate of false positives at p < 0.05 if the approximate error is the right one.")
rep(70,"    return b, a\n",'''    print(f"   false positives of the pooled t at p < 0.05, if the approximate error is right: {vs.pooled_false_positives(m, xyz):.0%} (median over bins)")
    return b, a
''')
rep(90,'''print("\\n(i) Forward against Backward within a language. Its error needs the correlation r between the two contrasts, not in the record.")''','''print("\\n(i) Forward against Backward within a language. Its error needs the correlation r between the errors of the two contrasts, not in the record.")
print("   correlation over participants of their mean effects in the two contrasts, the only trace of r in the record: here",
      vs.participant_correlation(mode, inter, xyz).round(2), "; 5th, 50th and 95th percentile over the brain", np.nanpercentile(vs.participant_correlation(mode, inter), [5, 50, 95]).round(2))''')
put(96,src(96)+'''
print("\\nItalian Forward minus each other condition (half the sum of two contrasts). The paired t-tests need participants' values. Shown instead, the pooled t")
print("for assumed correlations r between the errors of the two contrasts (constant over bins), with FDR over 12 bins")
pairs = {"IB": (mode, inter), "AF": (lang, inter), "AB": (lang, mode)}
print("   correlation over participants of their mean effects:", {k: float(vs.participant_correlation(*v, xyz).round(2)) for k, v in pairs.items()})
for r_ in (-0.5, 0, 0.5, 1):
    d = {k: vs.half_sum(*v, xyz, r_) for k, v in pairs.items()}
    for k, h in d.items():
        print(f"   r = {r_:+.1f} IF-{k}: bins 8, 9 mean x1000 {(h['mean'][[7, 8]] * 1000).round(1)}, t {h['t'][[7, 8]].round(2)}, p {h['p'][[7, 8]].round(4)}, q {h['q'][[7, 8]].round(4)}")
    print("      bins where IF is above all three at q < 0.05:", [int(x) + 1 for x in np.flatnonzero(np.all([(h["mean"] > 0) & (h["q"] < 0.05) for h in d.values()], axis=0))])''')
# direction check inserted before 99
md={"cell_type":"markdown","id":"direction-check-text","metadata":{},"source":'''### Direction of the contrasts, over all time-course claims

The sign of each contrast is one free choice. The next cell counts, for each contrast, the phases the paper describes whose mean has the stated
direction with the assumed sign and with the opposite one.'''.splitlines(True)}
code={"cell_type":"code","id":"direction-check","metadata":{"tags":["sanity"]},"execution_count":None,"outputs":[],"source":'''phases = {
    "Lang": [((-34, -66, -14), [1, 2, 3], +1), ((-34, -66, -14), [6, 7, 8], -1), ((38, -72, -4), [1, 2, 3], +1), ((38, -72, -4), [6, 7, 8], -1),
             ((-34, -80, -14), [1, 2, 3], +1), ((-34, -80, -14), [6, 7, 8], -1), ((40, -80, 10), [1, 2, 3], +1), ((40, -80, 10), [6, 7, 8], -1),
             ((0, -64, 44), [3, 4], -1), ((0, -64, 44), [7, 8], +1), ((-44, 6, 50), [6, 7, 8, 9], +1)],
    "TimeRev": [((30, -68, 42), [1, 2], +1), ((-30, -60, -4), [1, 2], +1), ((-24, -66, 60), [2, 3], +1), ((-56, 10, 6), [8, 9], +1)],
    "LangxTimeRev": [((-40, 38, 10), [3, 4], -1), ((-40, 38, 10), [8, 9, 10], +1), ((-18, -62, 0), [3, 4], -1), ((-56, 10, 6), [8, 9], +1)]}
for n, items in phases.items():
    right = [np.sign(vs.bins_at(maps[n], xyz)["mean"][np.array(bins) - 1].mean()) == sign for xyz, bins, sign in items]
    print(f"{vs.NAMES[n]:15s}: {sum(right)} of {len(right)} phases have the stated direction with the assumed sign, {len(right) - sum(right)} with the opposite sign")'''.splitlines(True)}
md2={"cell_type":"markdown","id":"direction-check-result","metadata":{},"source":["TODO"]}
C[99:99]=[md,code,md2]
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
git diff --stat; tail -c 200 entries/maffei-2020/reproduce_maffei_2020.ipynb | cat -A | tail -3; python $TMPDIR/x/patch.py && git diff --stat
grep -n "add_parser\|def cmd\|fresh" tools/entry.py | head -30
```

```
entries/maffei-2020/visspeech.py | 54 +++++++++++++++++++++++++++++++++++++++-
 1 file changed, 53 insertions(+), 1 deletion(-)
 "nbformat": 4,$
 "nbformat_minor": 5$
}$
 entries/maffei-2020/reproduce_maffei_2020.ipynb | 123 ++++++++++++++++++++----
 entries/maffei-2020/visspeech.py                |  54 ++++++++++-
 2 files changed, 156 insertions(+), 21 deletions(-)
25:`run` builds a fresh virtual environment from the lock file and executes each
33:so, without executing anything; --fresh executes all the same.
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
641:              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
742:    parser.add_argument("--fresh", action="store_true",
791:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/x/dry.py <<'E'
import sys,os,json,pickle,io,contextlib
import matplotlib; matplotlib.use('Agg')
sys.path.insert(0,'entries/maffei-2020')
import visspeech as vs
maps=pickle.load(open(os.environ['TMPDIR']+'/maps.pkl','rb')); vs.load_all=lambda: maps
nb=json.load(open('entries/maffei-2020/reproduce_maffei_2020.ipynb')); g={}
want=sys.argv[1:]
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code' or i in (8,9,12,42,98): continue
    b=io.StringIO()
    with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),f'cell{i}','exec'),g)
    if not want or str(i) in want: print(f'=== [{i}]'); print(b.getvalue())
E
time executed/maffei-2020/.venv/bin/python $TMPDIR/x/dry.py > $TMPDIR/dry.txt; grep -nE "=== |resels|epsilon|private|same part|variant|random field|false pos|percentile|correlation over|r = .* IF-|bins where|phases" $TMPDIR/dry.txt
sed -n '/\[11\]/,/=== \[14\]/p' $TMPDIR/dry.txt | cut -c1-300; for k in 46 49 52 58; do sed -n "/\[$k\]/,/^\*/p" $TMPDIR/dry.txt;done
```

```
real	0m12.868s
user	0m21.745s
sys	0m0.589s
1:=== [1]
4:=== [3]
9:  search volume in resels, 0 to 3 dimensions: [  1.    43.51 416.1  926.53] | FWHM (voxels): [5.722 5.748 5.244] | SPM.mat bytes, unpacked and in the zip: (1037980, 981244)
18:  search volume in resels, 0 to 3 dimensions: [  1.    42.24 392.03 847.24] | FWHM (voxels): [5.91  5.905 5.405] | SPM.mat bytes, unpacked and in the zip: (3648416, 898930)
27:  search volume in resels, 0 to 3 dimensions: [  1.    42.68 400.44 874.76] | FWHM (voxels): [5.809 5.847 5.378] | SPM.mat bytes, unpacked and in the zip: (3650336, 898836)
33:=== [5]
36:   epsilon of the bins after the model's own correction (1 if independent): 0.83 | F at p = 0.001 with the degrees of freedom so reduced: 3.26
39:   epsilon of the bins after the model's own correction (1 if independent): 0.76 | F at p = 0.001 with the degrees of freedom so reduced: 3.41
42:   epsilon of the bins after the model's own correction (1 if independent): 0.81 | F at p = 0.001 with the degrees of freedom so reduced: 3.3
49:=== [10]
51:    VY.private keeps their old paths: con_0001.nii to con_0012.nii in each of 20 participant folders on the authors' disk
54:    VY.private keeps their old paths: con_0013.nii to con_0024.nii in each of 20 participant folders on the authors' disk
57:    VY.private keeps their old paths: con_0025.nii to con_0036.nii in each of 20 participant folders on the authors' disk
59:same participants in the same order in the three analyses: True
61:=== [11]
82:=== [14]
114:=== [16]
[... 133 more lines not kept]
```

**Agent**

The additions work. With the assumed signs, all 19 phases the paper describes have the stated direction. Next: the conclusions, summary, README and record.

**Agent calls Bash**

```bash
cat > $TMPDIR/x/text.py <<'E'
import json
P='entries/maffei-2020/reproduce_maffei_2020.ipynb'
nb=json.load(open(P)); C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a,s.count(a)); put(i,s.replace(a,b))
def add(i,t): put(i,src(i).rstrip()+t)
G=" This compares the table with the authors' own group map."
add(17,G+" In the variant with dependent bins the cluster stays significant (k = 187, p-FWE = 0.0045).")
add(20,G+" In the variant with dependent bins the cluster stays significant (k = 174, p-FWE = 0.0066).")
add(23,G+" It rests on the deposited model's treatment of the bins as independent: in the variant with dependent bins the cluster is not significant (k = 60, p-FWE = 0.31).")
add(26,G+" In the variant with dependent bins the cluster stays significant (k = 184, p-FWE = 0.0075).")
add(29,G+" It rests on the deposited model's treatment of the bins as independent: in the variant with dependent bins the cluster is not significant (k = 78, p-FWE = 0.20).")
add(32,G+" It rests on the deposited model's treatment of the bins as independent: in the variant with dependent bins the cluster is not significant (k = 91, p-FWE = 0.13).")
add(35,G+" In the variant with dependent bins the cluster stays significant (k = 143, p-FWE = 0.022).")
add(38,G+" In the variant with dependent bins the cluster stays significant (k = 301, p-FWE = 0.0003).")
add(47," With dependent bins the\neffect in that sphere stays significant at both levels (0.0021 and 0.0028).")
add(50," With dependent bins neither sphere is significant\nat either level (smallest p = 0.0070), so the result rests on the deposited model's treatment of the bins as independent.")
add(53," The peak p of the right pITS is the Bonferroni bound over the\n82 voxels of the sphere inside the mask; random field theory alone gives 0.0034, also below the threshold. With dependent bins the left FFA stays significant and the right pITS does not (0.011 at the peak).")
rep(59,"**Result: not reproduced.** One sphere","**Result: not reproduced.** The level of the correction does not change this outcome, only the region that fails. One sphere")
add(59," The absence in pITS is weak evidence, since\nonly 22 (left) and 82 (right) of about 257 voxels are in the mask. With dependent bins no sphere is significant at either level, so the outcome rests on the deposited model's treatment of the bins as independent.")
add(65," The absence in pITS is weak evidence: only 22 (left) and 82 (right)\nof about 257 voxels are in the mask.")
rep(73,"The interaction with rendering\nmode is not significant in any bin (smallest q = 0.156). The late difference","\"Independently of rendering mode\" is supported only by the lack of a significant interaction\n(smallest q = 0.156), which does not show that the effect is equal in both modes. The late difference")
rep(76,"With the approximate\nt(19) no late bin","It depends on that choice: with the approximate\nt(19) no late bin")
rep(82,"This rests on two assumptions, the pooled t-test","This depends on two assumptions, the pooled t-test")
rep(82,"it would be partially reproduced.","it would be partially reproduced. If the approximate error is the right one, the pooled test has about 13% false positives at a nominal 5%.")
rep(88,"This rests on two assumptions, the pooled t-test","This depends on two assumptions, the pooled t-test")
rep(88,"with the approximate t(19) neither is.","with the approximate t(19) neither is (p = 0.10 and 0.17), which would make the claim not reproduced. If the approximate error is the right one, the pooled test has about 22% false positives here at a\nnominal 5%, the most of all sites.")
rep(91,"Under reading (ii), the interaction","The outcome rests on reading (ii). Under it the interaction")
rep(91,"it finds the same bins if they are uncorrelated.","with r = 0 or 0.5 all the bins named are significant, but bins 3 and 4 fail for Arabic at r = -1 and all bins fail for Italian at r = +1. The correlation of the participants' mean effects is 0.21 here, a hint only.")
rep(94,"The similarity of time courses is seen only relative to that mean: r = 0.61 for Arabic Backward with Italian Forward, and 0.13 for Italian Backward with\nArabic Forward.","The \"very similar\" time courses cannot be tested either. The correlations printed (0.61 and 0.13) are of values with the mean of the four conditions removed, not\nof the paper's time courses, and say nothing for or against that statement.")
rep(97,"This rests on the pooled t-test, an assumption.","This rests on the pooled t-test, an assumption.\nThe paired t-tests of Italian Forward against each other condition cannot be computed from this record. With assumed correlations between the errors of the contrasts, Italian Forward is significantly above all three\nother conditions in no bin for r = 0, 0.5 or 1, and in bins 9 and 10 for r = -0.5. It is closest to Arabic Forward (bin 8, difference 6.3 x1000).")
put(101,"""With the assumed signs, all 19 phases have the stated direction (language 11, rendering mode 4, interaction 4). With the opposite sign of any contrast, none of
its phases would. The sign fixes one direction per contrast; the others are a test, and they agree. The files give no other hint: the
text fields of SPM.mat printed under "Findings about the record" name neither conditions nor weights.""")
i=104
rep(i,"The record starts at the group level, so the participants' images, the first-level model and\nthe preprocessing are not checked.","The record starts at the group level, so the participants' images, the first-level model and\nthe preprocessing are not checked. The matches with Table 1 show that the table follows from the deposited maps and that its inference can be computed again. They do not repeat the analysis from participants' data.")
rep(i,"An approximate version of that test finds fewer significant bins.","An approximate version of that test finds fewer significant bins. With it, three outcomes would be lower: fig4d-left-ips-trend not\nreproduced, fig5a-pmvs-pmd-late-italian partially reproduced, and fig4-iog-ots-like-fga without its late phase. The direction of each contrast is assumed.\n\nHow much rests on the deposited model. It treats the 12 bins of a participant as independent, and its residuals show that they are not (epsilon 0.76 to 0.83). With the degrees of freedom reduced to match, a variant that is not the\npaper's method, five of the eight whole-brain clusters stay significant. The precuneus, left FGb and right IPS do not, nor do PMvi for rendering mode and the right pITS for language. The rendering-mode effects in the left FFA\nand TVSA spheres, which count against roi-rendering-absent, disappear too.")
rep(i,"It supports Table 1 of the paper in full.","Its group maps give every peak and cluster size of Table 1.")
rep(i,"Where was the interaction in PMvi tested?","Where was the interaction in PMvi tested? Was the\ncorrelation between time bins modelled in the analyses of the paper, as \"appropriate corrections for non-sphericity\" suggests, or only the unequal variances, as in the deposited SPM.mat?")
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
for i in (59,73,76,82,88,91,94,97,104): print(i,src(i),'\n')
s=open('entries/maffei-2020/README.md').read()
a="Every peak and cluster size of Table 1 comes out of the record as printed. The tests per time bin rest on the\npooled error of the group model, since a test across participants needs images that are not in the record."
assert a in s
s=s.replace(a,"""Every peak and cluster size of Table 1 comes out of the record as printed. The maps are the authors' own group
results, so this checks the table and its inference, not the analysis from participants' data. The tests per time
bin rest on the pooled error of the group model, since a test across participants needs images that are not in the
record. With an approximation of that test, the time courses of OTS and IOG, PMvs/PMd and left IPS would match less
well. The deposited model treats the time bins as independent, which its residuals contradict. In a variant that
allows for this, three of the eight whole-brain clusters (precuneus, left FGb, right IPS) are not significant.""")
open('entries/maffei-2020/README.md','w').write(s)
E
python $TMPDIR/x/text.py
(python tools/entry.py all entries/maffei-2020 > $TMPDIR/run.log 2>&1; tail -15 $TMPDIR/run.log); date -u
```

```
59 **Result: not reproduced.** The level of the correction does not change this outcome, only the region that fails. One sphere is significant under each reading: the left FFA at the peak level (F = 3.97, p = 0.0028) and
the TVSA at the cluster level (37 voxels, p = 0.0037), against the threshold of 0.0042. Each is under one reading only, and the
TVSA is close to the threshold. The left FFA effect is the edge of the FGb cluster that the paper reports (peak at -30 -60 -4), so it is not a separate site.
The other seven spheres are not significant under either of these two readings. The absence in pITS is weak evidence, since
only 22 (left) and 82 (right) of about 257 voxels are in the mask. With dependent bins no sphere is significant at either level, so the outcome rests on the deposited model's treatment of the bins as independent. 

73 **Result: partially reproduced.** At the left FGa, Italian exceeds Arabic in bins 1 to 3 (each q below 0.005) and Arabic exceeds Italian in
bins 6 to 8, significantly in bins 6 and 8 but not 7 (q = 0.0515). With the other bin numbering each phase also has the stated mean direction and a
significant bin, but not all. This rests on the pooled t-test, an assumption. The approximate t(19) also gives a partial match (bins 1, 2, 3 and 6). "Independently of rendering mode" is supported only by the lack of a significant interaction
(smallest q = 0.156), which does not show that the effect is equal in both modes. The late difference is mostly in Backward clips (-17 to -25 against -1 to -5 for Forward, x1000). 

76 **Result: reproduced.** At all three peaks the mean difference is positive over bins 1 to 3 and negative over bins 6 to 8. At the OTS, bins 2 and
3 are significant early, and bin 8 late, narrowly (q = 0.048). The other bin numbering gives the same. This rests on the pooled t-test, an assumption. It depends on that choice: with the approximate
t(19) no late bin at the OTS is significant (smallest q = 0.16), and the criterion would no
[... 71 more lines not kept]
```

**Agent**

Run passed. One summary phrase is loose: under the approximate t(19), fig4-iog-ots would be "not reproduced". I'll fix that and soften one sentence, then update the record.

**Agent calls Bash**

```bash
cat > $TMPDIR/x/rec.py <<'E'
import json,yaml,sys
P='entries/maffei-2020/reproduce_maffei_2020.ipynb'
nb=json.load(open(P)); C=nb['cells']
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a); C[i]['source']=s.replace(a,b).splitlines(True)
rep(104,"fig4d-left-ips-trend not\nreproduced, fig5a-pmvs-pmd-late-italian partially reproduced, and fig4-iog-ots-like-fga without its late phase.","fig4d-left-ips-trend and\nfig4-iog-ots-like-fga not reproduced, and fig5a-pmvs-pmd-late-italian partially reproduced.")
rep(76,"the criterion would not be met.","the claim would not be reproduced.")
rep(6,"so the deposited p-values are too small.","so p-values computed with the deposited settings are probably too small.")
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')

R='attempts/maffei-2020-01.yaml'; raw=open(R).read(); d=yaml.safe_load(raw)
dump=lambda d: yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100)
print('roundtrip same:',dump(d)==raw)
O={o['claim']:o for o in d['outcomes']}
def note(c,t): O[c]['notes']=O[c]['notes'].rstrip()+' '+t
def nrep(c,a,b):
    assert O[c]['notes'].count(a)==1,(c,a,O[c]['notes']); O[c]['notes']=O[c]['notes'].replace(a,b)
VAR="Variant with dependent bins (degrees of freedom times the Greenhouse-Geisser epsilon, not the paper's method), "
for c,t in {
 'table1-language-left-fga':'k = 187, p-FWE = 0.0045, still significant.',
 'table1-language-right-ots':'k = 174, p-FWE = 0.0066, still significant.',
 'table1-language-precuneus':'k = 60, p-FWE = 0.31, no longer significant.',
 'table1-rendering-left-ips':'k = 184, p-FWE = 0.0075, still significant.',
 'table1-rendering-left-fgb':'k = 78, p-FWE = 0.20, no longer significant.',
 'table1-rendering-right-ips':'k = 91, p-FWE = 0.13, no longer significant.',
 'table1-interaction-ifg-triang':'k = 143, p-FWE = 0.022, still significant.',
 'table1-interaction-lingual':'k = 301, p-FWE = 0.0003, still significant.'}.items():
    note(c,"The table is compared with the authors' own group map, not with an analysis from participants' data. "+VAR+t)
note('table1-language-pmvs-pmd',VAR+'0.0021 at the peak and 0.0028 for the cluster in the first sphere, still significant.')
note('table1-rendering-pmvi',VAR+'neither sphere is significant at either level (smallest p = 0.0070).')
note('roi-language-ffa-pits','Right pITS by random field theory alone, 0.0034 at the peak; 0.0028 is the Bonferroni bound over its 82 voxels in the mask. '+VAR+'left FFA stays significant and right pITS does not (0.011 at the peak).')
note('roi-rendering-absent','The level changes only the region that fails, not the outcome. pITS is weakly tested, with 22 and 82 of about 257 voxels in the mask. '+VAR+'no sphere is significant at either level.')
note('roi-interaction-absent','pITS is weakly tested, with 22 and 82 of about 257 voxels in the mask.')
note('fig3-fga-fgb-separate','The FGb cluster is not significant over the whole brain in the variant with dependent bins (see table1-rendering-left-fgb).')
note('fig4-fga-early-italian-late-arabic','"Independently of rendering mode" is supported only by the lack of a significant interaction.')
note('fig5a-pmvs-pmd-late-italian','If the approximate error is the right one, the pooled test has about 13% false positives at a nominal 5%.')
nrep('fig4d-left-ips-trend','with the approximate t(19) neither has.','with the approximate t(19) neither has (p = 0.10 and 0.17), which would be not reproduced. If the approximate error is the right one, the pooled test has about 22% false positives here at a nominal 5%.')
nrep('fig4g-ifg-triang-shifted',"Reading (i) needs the correlation between the two contrasts; if they are uncorrelated it gives the same bins.","The outcome rests on this reading. Reading (i) needs the correlation r between the errors of the two contrasts; with r = 0 or 0.5 all the named bins are significant, but Arabic bins 3 and 4 fail at r = -1 and all Italian bins at r = +1.")
nrep('fig4h-lingual-deactivation','Time courses relative to the mean of conditions correlate at 0.61 (AB with IF) and 0.13 (IB with AF).','The "very similar" time courses are untested. The correlations printed, 0.61 (AB with IF) and 0.13 (IB with AF), are of values relative to the mean of conditions and say nothing for or against them.')
note('fig5b-pmvi-italian-forward',"Italian Forward minus IB, AF and AB (x1000), 13.8, 6.3 and 17.7 in bin 8, and 17.7, 13.0 and 10.9 in bin 9. With assumed correlations between the contrasts' errors it is significantly above all three in no bin for r = 0, 0.5 or 1, and in bins 9 and 10 for r = -0.5.")
SIGN="The files do not say which condition is positive. Assumed, the paper's order (Italian minus Arabic, Forward minus Backward, [IF-IB] minus [AF-AB]), which gives all 19 phases described in the paper their stated direction. The claim tests the pattern given that sign."
for c,o in O.items():
    dv=o.get('deviations',[])
    for i,x in enumerate(dv):
        if x.startswith('A t-test across participants, t(19)'):
            dv[i]=x.rstrip()+" The pooled error was chosen because it can be computed exactly, not because the paper favours it; the t-tests whose degrees of freedom the paper prints are t(19)."
            dv.append(SIGN)
        if x.startswith('Non-sphericity as in'):
            dv[i]=x.rstrip()+" So the bins are not independent as modelled (epsilon 0.76 to 0.83), and the p-values are probably too small. A variant that allows for this is shown."
    if c=='fig5b-pmvi-italian-forward':
        j=[i for i,x in enumerate(dv) if x.startswith('The paired t-tests of')][0]
        dv[j]="The paired t-tests of Italian Forward against each other condition, and the bins where it is significantly the highest, need participants' values. The pooled t is shown instead for assumed correlations between the errors of the contrasts."
F=d['findings']
assert 'file names are blank' in F[1]['statement'] or 'names are blank' in F[1]['statement'].replace('\n',' ')
F[1]['statement']="The participants' contrast images (240 per analysis) are not in the record. SPM.mat lists them only by their old paths on the authors' disk (in the field private of each input image; the main file name is blank). The group models cannot be fitted again, and tests across participants, such as those with t(19) that the paper reports for the inferior frontal gyrus, cannot be repeated."
F.append({'kind':'methods_unavailable','about':'paper','statement':"Question for the authors. Did the paper's group analyses model the correlation between time bins? The Methods say that they \"included appropriate corrections for non-sphericity\". The deposited SPM.mat files model unequal variances but no covariance between bins, while neighbouring bins correlate at 0.19 to 0.25 in the residuals (-0.09 expected if independent). With the degrees of freedom reduced to match (epsilon 0.76 to 0.83), three of the eight whole-brain clusters of Table 1 (precuneus, left FGb, right IPS) are not significant."})
# verification round: reasons quoted from the report's own table
import re
rows=re.findall(r'^\| (.+?) \| (.+?) \| (.+?) \|$',open('transcripts/maffei-2020/verifier-1-report.md').read(),re.M)
out={}
for a,b,r in rows:
    if a in ('Claim',) or set(a)<=set('-'): continue
    ids=a.split(': ',1)[1].split(', ') if 'behavioural claims' in a else [a]
    for i in ids: out[i]=(b.split(':')[0].split(' (')[0].strip().replace('-','_'),r.replace('**',''))
print(len(out), set(O)-set(out), set(out)-set(O))
GR="No change of outcome. The conclusion now says that the match is with the authors' own group map, and shows the variant with dependent bins."
TC="The conclusion and deviations now say that the pooled t was chosen because it can be computed exactly, that the sign of the contrast is assumed, and what the other readings give."
resp={}
for c in O:
    if c.startswith('table1-') and c not in('table1-language-pmvs-pmd','table1-rendering-pmvi'): resp[c]=GR
    elif c.startswith(('fig4','fig5')) and O[c]['outcome']!='blocked': resp[c]=TC
resp.update({
 'table1-language-pmvs-pmd':'No change of outcome. The variant with dependent bins was added.',
 'table1-rendering-pmvi':'No change of outcome. The variant with dependent bins was added, in which neither sphere is significant.',
 'roi-language-ffa-pits':'The conclusion states the level and what the cluster level gives. The random field p of the right pITS (0.0034) and the variant with dependent bins were added.',
 'roi-rendering-absent':'The conclusion now says that the level changes only the region that fails, and that pITS is weakly tested. The variant with dependent bins was added, in which no sphere is significant.',
 'roi-interaction-absent':'The conclusion now says that the absence in pITS is weak evidence, as few of its voxels are in the mask.',
 'fig4-fga-early-italian-late-arabic':TC+' It also says that "independently of rendering mode" rests on a non-significant interaction only.',
 'fig4-iog-ots-like-fga':TC+' It says that the outcome depends on the pooled t.',
 'fig5a-pmvs-pmd-late-italian':TC+' It says that the outcome depends on the pooled t and on the bin numbering, and gives the false positive rate of the pooled test.',
 'fig4d-left-ips-trend':TC+' It says that the outcome depends on the pooled t and on the bin numbering, and gives the false positive rate of the pooled test.',
 'fig4g-ifg-triang-shifted':TC+' The outcome is now said to rest on reading (ii), with the failures of reading (i) at r = -1 and +1.',
 'fig4h-lingual-deactivation':TC+" The correlations are no longer set against the paper's \"very similar time-course\", which is now called untested.",
 'fig5b-pmvi-italian-forward':TC+' The notebook now says that the paired t-tests cannot be computed from this record, and gives the differences with a pooled t under assumed correlations, and the bins where Italian Forward is significantly the highest.'})
res=[]
for c in O:
    b,r=out[c]; ok=b==O[c]['outcome']
    e={'claim':c,'agrees':ok,'outcome':b,'reason':r}
    if c in resp: e['response']=resp[c]
    res.append(e)
print('disagree:',[e['claim'] for e in res if not e['agrees']])
import glob
d['verifications']=[{'date':'2026-12-27','kind':'agent','by':'claude-opus-5-6 (Claude Code), verifier-1','reviewed':'Round 1. The executed notebook without conclusions, the helper module and the claims file, at commit 0f3b74c2.','results':res}]
open(R,'w').write(dump(d))
E
grep -A8 "^verifications:" attempts/fiorilli-2024-01.yaml attempts/yuan-2025-01.yaml; git log -1 --format=%H; sed -n 1,30p transcripts/maffei-2020/verifier-1.md; grep -n '"outcome"\|verifications' tools/entry.py | head -20
```

```
attempts/fiorilli-2024-01.yaml:verifications:
attempts/fiorilli-2024-01.yaml-- date: '2026-12-16'
attempts/fiorilli-2024-01.yaml-  kind: agent
attempts/fiorilli-2024-01.yaml-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
attempts/fiorilli-2024-01.yaml-  reviewed: Round 1. The executed notebook with the conclusion cells and the summary removed, the helper module
attempts/fiorilli-2024-01.yaml-    vita.py and the claims file, with the paper's full text. The verifier fetched the archive's file list and small
attempts/fiorilli-2024-01.yaml-    documentation files (data descriptor, code/Io.py, load_data.ipynb, sessions_df.csv) and ran the helper functions
attempts/fiorilli-2024-01.yaml-    on synthetic inputs. Its report is transcripts/fiorilli-2024/verifier-1-report.md.
attempts/fiorilli-2024-01.yaml-  results:
--
attempts/yuan-2025-01.yaml:verifications:
attempts/yuan-2025-01.yaml-- date: '2026-11-04'
attempts/yuan-2025-01.yaml-  kind: agent
attempts/yuan-2025-01.yaml-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
attempts/yuan-2025-01.yaml-  reviewed: 'Round 1. The first executed notebook with the conclusion cells and the summary removed, the
attempts/yuan-2025-01.yaml-    helper module and the claims file, with the paper. The verifier queried the DANDI API only, and could
attempts/yuan-2025-01.yaml-    not run the FAF measures. It gave its own outcome for each claim; all 26 agree with the record''s
attempts/yuan-2025-01.yaml-    outcomes then (for table3-destabilizing and the two interaction claims it gave blocked as data_missing
attempts/yuan-2025-01.yaml-    where the record had not_runnable). Its other points: the dataset''s figures are the paper''s own published
0f3b74c2ef5ab28d0ff661fcda5fb3485ba855c8
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/x/rec.py'; s=open(p).read()
s=s.replace("'by':'claude-opus-5-6 (Claude Code), verifier-1','reviewed':'Round 1. The executed notebook without conclusions, the helper module and the claims file, at commit 0f3b74c2.'",
"'by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)','reviewed':'Round 1. The executed notebook with the conclusion cells and the summary removed, the helper module visspeech.py and the claims file, with the paper. The verifier read the file lists of both Zenodo records and the zip directories, tested the helper functions on synthetic inputs, and did not download the data. It gave its own outcome for each of the 42 claims; all agree with the record. Its report is transcripts/maffei-2020/verifier-1-report.md.'")
open(p,'w').write(s)
E
python $TMPDIR/x/rec.py && git diff --stat && git diff attempts | grep '^-' | head -40
python tools/entry.py all entries/maffei-2020 > $TMPDIR/run.log 2>&1; tail -4 $TMPDIR/run.log
python $TMPDIR/d.py executed/maffei-2020/reproduce_maffei_2020.ipynb 0 105 > $TMPDIR/final.txt; grep -nE "variant, dep|false pos|phases have|random field p|epsilon of|bins where IF|VY\.|same part" $TMPDIR/final.txt | grep -v 'print(' | cut -c1-170
grep -nP "—|\brather\b" entries/maffei-2020/* attempts/maffei-2020-01.yaml | grep -v lock | cut -c1-200; ls questions/maffei* 2>&1; git status --short; date -u
```

```
roundtrip same: True
42 set() set()
disagree: []
 attempts/maffei-2020-01.yaml                    | 450 ++++++++++++++++++++++--
 entries/maffei-2020/README.md                   |   8 +-
 entries/maffei-2020/reproduce_maffei_2020.ipynb | 201 ++++++++---
 entries/maffei-2020/visspeech.py                |  54 ++-
 4 files changed, 620 insertions(+), 93 deletions(-)
--- a/attempts/maffei-2020-01.yaml
-    each 0 mm away.
-    1, each 0 mm away.
-    1, each 0 mm away.
-    the t-tests were made across participants or in the group model.
-    the group model is shown and decides nothing.
-    the group model is shown and decides nothing.
-    the group model is shown and decides nothing.
-    = 84, of which 60 voxels are in the first sphere; whole-brain p-FWE = 0.13.
-    the numbering of the bins.
-    the group model is shown and decides nothing.
-    in the Methods and used for ROI results, while the ROI method says only "FWE-SVC".
[... 101 more lines not kept]
```

**Agent**

Round 1 is answered and no outcome changed. The verifier's outcomes match the record on all 42 claims: 18 reproduced, 4 partially, 4 not reproduced and 16 blocked. The entry was re-run after the last edits and passes its check with 0 errors. The round is recorded under `verifications`, with nothing under `findings` because no finding is rated critical.

**Corrected**
- **Input images:** my finding said the file names of the participants' images are blank. They are not: `SPM.mat` keeps their old disk paths in a nested field.
- **Lingual gyrus:** the correlations of its time courses are no longer set against the paper's "very similar time-course". That part of the claim is now called untested.
- **IFG-triang:** the outcome now rests explicitly on the interaction reading. The other reading's failures at r = -1 and +1 are stated.
- **Bin independence:** the notebook now says plainly that the model's assumption of independent time bins does not hold.

**Added**
- **t-test form:** the conclusions now say how far each result depends on the pooled t. With the approximate t(19), left IPS and OTS/IOG would not be reproduced, and PMvs/PMd would be partial. The pooled test's likely false positive rate is given at each peak.
- **Dependent bins:** a new variant, not the paper's method, allows for correlation between bins.
  - Precuneus, left FGb and right IPS lose whole-brain significance. PMvi (rendering mode) and right pITS (language) lose region-of-interest significance.
  - The effects that count against `roi-rendering-absent` also disappear.
  - The criteria ask for the deposited settings, so outcomes stand. I added a question for the authors as a new last finding.
- **Contrast direction:** the sign is now a stated assumption. All 19 phases the paper describes agree with it, and `SPM.mat` gives no other hint.
- **Other outputs:** search-volume resels, the file-size explanation (compression), and Italian Forward against each other condition in PMvi. The text also covers the weak pITS coverage and that Table 1 is matched against the authors' own group maps.

**Not done**
- The exact t(19), exact within-language and paired tests, and levels against rest need images that are not deposited.
- There is no question for a reader, because the verifier found no misreading that changes a test.

**For you to decide:** the image paths in the deposited `SPM.mat` files include short participant folder codes that may derive from names. I did not print them or record this as a finding. You may want to tell the data owners privately.

## End of run

28 turns, 9 minutes, $2.41 at API prices, result: success.
