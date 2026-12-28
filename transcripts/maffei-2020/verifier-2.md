# maffei-2020 · verifier-2 · run 52116533320

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | head -60; cat round-1-report.md; wc -c $(find . -type f -size +0 | grep -v paper/)
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md; head -c 48000 maffei-2020-01.yaml; ls paper
```

**Agent calls Bash**

```bash
tail -c +48001 maffei-2020-01.yaml
```

```
le neighbouring bins correlate
    at 0.19 to 0.25 in the residuals (-0.09 expected if independent). With the degrees of freedom reduced
    to match (epsilon 0.76 to 0.83), three of the eight whole-brain clusters of Table 1 (precuneus, left
    FGb, right IPS) are not significant.
verifications:
- date: '2026-12-27'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The executed notebook with the conclusion cells and the summary removed, the helper
    module visspeech.py and the claims file, with the paper. The verifier read the file lists of both
    Zenodo records and the zip directories, tested the helper functions on synthetic inputs, and did not
    download the data. It gave its own outcome for each of the 42 claims; all agree with the record. Its
    report is transcripts/maffei-2020/verifier-1-report.md.
  results:
  - claim: motion-energy-similar
    agrees: true
    outcome: blocked
    reason: No clips are in the record.
  - claim: fig1a-rendering-above-chance
    agrees: true
[... 232 more lines not kept]
```

```
<persisted-output>
Output too large (49.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/6d6ec8d9-fc99-431a-af51-d748a5141941/tool-results/bo8p2oshz.txt

Preview (first 2KB):
# Maffei et al. (2020) from Zenodo record 4575702

Tests the findings of [Maffei et al. (2020)](https://doi.org/10.1371/journal.pone.0234695) on
[Zenodo record 4575702](https://zenodo.org/records/4575702), which holds the paper's group-level SPM12
analyses for three contrasts: language (Italian or Arabic), rendering mode (Forward or Backward) and their
interaction, over 12 time bins in 20 participants. The record has no behaviour, clips, participants' images or
analysis of all stimuli against rest.

| Claim | Outcome |
|---|---|
| Table 1, whole-brain clusters (eight claims) | Reproduced |
| Table 1, regions of interest (PMvs/PMd for language, PMvi for rendering mode) | Reproduced |
| FGa and FGb clusters share no voxel | Reproduced |
| Smallest effect size of Table 1 | Reproduced |
| No language effect in PMvi, MT+/V5, TVSA; no interaction in posterior regions or PMvs/PMd | Reproduced |
| Language effect in left FFA and right pITS | Reproduced, with an assumption |
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_maffei_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n=== CELL {i} {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- OUT')
        if 'text' in o: print(''.join(o['text']))
        elif 'data' in o: print(''.join(o['data'].get('text/plain','')))
        else: print(o)
E
wc $TMPDIR/nb.txt; head -c 45000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (44KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/6d6ec8d9-fc99-431a-af51-d748a5141941/tool-results/bhqs208cz.txt

Preview (first 2KB):
  1526  17240 111883 /tmp/claude-1001/nb.txt

=== CELL 0 markdown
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
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; head -c 24000 maffei-2020-01.yaml
```

```
# Maffei et al. (2020) from Zenodo record 4575702

Tests the findings of [Maffei et al. (2020)](https://doi.org/10.1371/journal.pone.0234695) on
[Zenodo record 4575702](https://zenodo.org/records/4575702), which holds the paper's group-level SPM12
analyses for three contrasts: language (Italian or Arabic), rendering mode (Forward or Backward) and their
interaction, over 12 time bins in 20 participants. The record has no behaviour, clips, participants' images or
analysis of all stimuli against rest.

| Claim | Outcome |
|---|---|
| Table 1, whole-brain clusters (eight claims) | Reproduced |
| Table 1, regions of interest (PMvs/PMd for language, PMvi for rendering mode) | Reproduced |
| FGa and FGb clusters share no voxel | Reproduced |
| Smallest effect size of Table 1 | Reproduced |
| No language effect in PMvi, MT+/V5, TVSA; no interaction in posterior regions or PMvs/PMd | Reproduced |
| Language effect in left FFA and right pITS | Reproduced, with an assumption |
| No rendering-mode effect in posterior regions or PMvs/PMd | Not reproduced |
| Interaction in PMvi | Not reproduced |
| Time courses of OTS and IOG, PMvs/PMd, left IPS | Reproduced, with an assumption |
| Time courses of FGa, right IPS and FGb, IFG-triang, lingual gyrus | Partially reproduced, with an assumption |
[... 419 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 maffei-2020-01.yaml | head -c 24200; ls paper
```

```
t for each bin in the group ANOVA with its pooled error, 209 degrees of freedom
    (reading b of the criterion). The paper does not say which it used ("post-hoc t-tests on each time
    bin", Methods, fMRI analysis, last paragraph). An approximate t(19) from the variance components of
    the group model is shown and decides nothing. The pooled error was chosen because it can be computed
    exactly, not because the paper favours it; the t-tests whose degrees of freedom the paper prints are
    t(19).
  - Bin 1 is the first FIR bin, since the Methods call the first bin "one TR at stimulus onset" (fMRI
    analysis, paragraph 3). The other numbering is shown.
  - The files do not say which condition is positive. Assumed, the paper's order (Italian minus Arabic,
    Forward minus Backward, [IF-IB] minus [AF-AB]), which gives all 19 phases described in the paper their
    stated direction. The claim tests the pattern given that sign.
- claim: fig4d-left-ips-trend
  outcome: reproduced
  notebook: reproduce_maffei_2020.ipynb
  output: claim:fig4d-left-ips-trend
  assumed: true
  notes: Forward above Backward in bins 2 and 3, uncorrected p = 0.013 and 0.035. After FDR, q = 0.022
    and 0.052, so "uncorrected only" holds for bin 3 alone. With the other numbering one of the two bins
    has p < 0.05 (partial); with the approximate t(19) neither has (p = 0.10 and 0.17), which would be
    not reproduced. If the approximate error is the right one, the pooled test has about 22% false positives
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 $TMPDIR/nb.txt
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/nb.txt | head -c 28000
```

```
=== CELL 0 markdown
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

What it holds. Three group-level SPM12 analyses (one-way ANOVA over 12 time bins, 20 participants): language, rendering
[... 379 more lines not kept]
```

```
own
### table1-rendering-left-ips

> Forward and Backward clips evoke different time courses in the left intraparietal sulcus (IPS).

=== CELL 25 code
left_ips = table_claim(mode, 376, [((-24, -66, 60), 6.16), ((-28, -64, 38), 3.99), ((-18, -60, 46), 3.42)])
--- OUT
cluster-level p-FWE = 5.6e-05, significant: True
k = 376 (paper 376), within 10%: True
peak (-24, -66, 60): found (-24, -66, 60), 0.0 mm away, F = 6.164 (paper 6.16), within 10%: True
peak (-28, -64, 38): found (-28, -64, 38), 0.0 mm away, F = 3.988 (paper 3.99), within 10%: True
peak (-18, -60, 46): found (-18, -60, 46), 0.0 mm away, F = 3.417 (paper 3.42), within 10%: True
variant, dependent bins: k = 184, p-FWE = 0.0075, significant: True


=== CELL 26 markdown
**Result: reproduced.** The cluster is significant (k = 376, p-FWE = 5.6e-05, F = 6.16, 3.99 and 3.42), and every peak is at the coordinates of Table 1. This compares the table with the authors' own group map. In the variant with dependent bins the cluster stays significant (k = 184, p-FWE = 0.0075).

=== CELL 27 markdown
[... 412 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 $TMPDIR/nb.txt | head -c 28000
```

```
m()}/{len(i)}, "
              f"phase mean x1000 {r['mean'][i].mean() * 1000:.1f}, significant with that sign {int((right & (r[key][i] < 0.05)).sum())}/{len(i)}")

=== CELL 71 markdown
### fig4-fga-early-italian-late-arabic

> The posterior fusiform gyrus (FGa) is more active for Italian clips in early bins (1 to 3) and more active for Arabic clips in later bins (6 to 8), independently of rendering mode.

=== CELL 72 code
for xyz, label in (((-34, -66, -14), "left FGa (main test)"), ((38, -74, -12), "right FGa (shown)")):
    b, a = course(lang, xyz, label)
    for name, r in (("pooled t", b), ("approx t(19)", a)):
        print(" ", name)
        phase(r, [1, 2, 3], +1)
        phase(r, [6, 7, 8], -1)
e = vs.simple_effects(maps, (-34, -66, -14))
print("\nleft FGa, Italian minus Arabic x1000, Forward: ", ((e["IF"] - e["AF"]) * 1000).round(1))
print("left FGa, Italian minus Arabic x1000, Backward:", ((e["IB"] - e["AB"]) * 1000).round(1))
i = vs.bins_at(inter, (-34, -66, -14))
print("interaction with rendering mode there: smallest q", i["q"].min().round(3))
[... 320 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +84001 $TMPDIR/nb.txt
```

```
phase mean x1000 24.3, significant with that sign 0/2
   (b) bin 1 = second FIR bin: bins [2, 3], expected sign +: right sign 2/2, phase mean x1000 19.5, significant with that sign 0/2
  approx t(19) FDR
   (a) bin 1 = first FIR bin : bins [2, 3], expected sign +: right sign 2/2, phase mean x1000 24.3, significant with that sign 0/2
   (b) bin 1 = second FIR bin: bins [2, 3], expected sign +: right sign 2/2, phase mean x1000 19.5, significant with that sign 0/2


=== CELL 88 markdown
**Result: reproduced.** Forward exceeds Backward at uncorrected p < 0.05 in bins 2 and 3 (p = 0.013 and 0.035). Bin 2 also survives FDR correction
(q = 0.022), so "uncorrected only" holds for bin 3 (q = 0.052). This depends on two assumptions, the pooled t-test and bin 1 as the first FIR bin. With the other numbering
one of the two bins is significant (partial), and with the approximate t(19) neither is (p = 0.10 and 0.17), which would make the claim not reproduced. If the approximate error is the right one, the pooled test has about 22% false positives here at a
nominal 5%, the most of all sites.

=== CELL 89 markdown
### fig4g-ifg-triang-shifted

> IFG-triang separates Forward from Backward clips early for Arabic (bins 3 and 4, with strong de-activation by Arabic Backward clips) and late for Italian (bins 8 to 10, with negative responses to Italian Backward clips).

=== CELL 90 code
xyz = (-40, 38, 10)
[... 337 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 maffei-2020.yaml
```

```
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
# the dataset "includes SPM analyses for the contrasts of interest described in the paper". Only the
# titles and descriptions were read. Whether behaviour, stimuli or first-level data are there is the
# author's to find; those claims are included as findings of the paper.
#
[... 422 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 maffei-2020.yaml | head -c 28000
```

```
ods, fMRI
    analysis, last paragraph). The paper gives no coordinates and names no atlas for this map, so how
    a cluster is assigned to a region is open. The readings are labels from (a) the AAL atlas and (b)
    the Harvard-Oxford cortical atlas, two common MNI atlases. Reproduced when significant voxels fall
    in each of occipital, temporal, parietal, frontal, insular, cingulate, and precentral or premotor
    cortex; partially reproduced when in occipital cortex and at least three of the others.
- id: table1-language-left-fga
  statement: Italian and Arabic clips evoke different time courses in the left posterior fusiform gyrus
    (FGa), in a cluster that extends to the inferior occipital gyrus.
  source: Results, Main effect of actor’s language, paragraph 1 (Whole brain analysis); Table 1; Figure
    3
  quote: revealed significant activations (p-corr < 0.05, whole brain) bilaterally in the posterior
    fusiform gyrus (FG a , at coordinates almost coinciding with those of FFA), extending to the inferior
    occipital gyrus (IOG) and right occipito-temporal sulcus (OTS, at coordinates near to those of pITS,
    a biological motion sensitive area), and in the precuneus
  statistics:
  - test: F-contrast over 12 time bins, one-way ANOVA
    statistic: F = 6.44 at the peak, k = 265 voxels
    p: 0.05
    p_relation: <
[... 420 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 maffei-2020.yaml
```

```
with uncorrected p < 0.05 in bins
    2 and 3; partially reproduced when in one of them.
- id: fig3-fga-fgb-separate
  statement: Language and rendering mode modulate distinct parts of the left ventral occipito-temporal
    cortex; the clusters FGa and FGb share no voxel.
  source: Results, Main effect of rendering mode, paragraph 2; Figure 3
  quote: the image resulting from the intersections (logical AND) between the cluster image of the left
    FG a (reported above) and the cluster image of left FG b showed that these two clusters were sharply
    separated (no voxel in common)
  expected:
  - quantity: voxels common to the left FGa and left FGb clusters
    value: 0
    tolerance: 0
    unit: voxels
  criterion: The left FGa cluster of the language F-map (table1-language-left-fga) and the left FGb
    cluster of the rendering-mode F-map (table1-rendering-left-fgb), each thresholded as there, are
    intersected voxel by voxel (Results, same paragraph). Reproduced when both clusters exist and no
    voxel is common. The tolerance is 0 because the claim is that there is none.
  depends_on:
  - table1-language-left-fga
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
cat visspeech.py; tail -5 maffei-2020-01.yaml; python3 -c "
import yaml,collections
r=yaml.safe_load(open('maffei-2020-01.yaml'));c=yaml.safe_load(open('maffei-2020.yaml'))
print(collections.Counter(o['outcome'] for o in r['outcomes']),len(r['outcomes']))
ids=[x['id'] for x in c['claims']];o=[x['claim'] for x in r['outcomes']]
print(len(ids),set(ids)^set(o)); v=r['verifications'][0]['results'];print(len(v),set(ids)^{x['claim'] for x in v})
print([x['claim'] for x in r['outcomes'] if x.get('assumed')])
print([(f['kind'],f.get('severity'),f.get('versions'),f.get('fixed_in')) for f in r['findings']]); print(r['findings'][-1]['statement'])
import json
nb=json.load(open('reproduce_maffei_2020.ipynb'))
for i,x in enumerate(nb['cells']): print(i,x.get('id'),x['metadata'],end='; ')
"
```

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/6d6ec8d9-fc99-431a-af51-d748a5141941/tool-results/bgancf3w6.txt

Preview (first 2KB):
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
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*; grep -n -i -E "post-hoc|one TR|p-corr|FWE|SVC|non-spheric|uncorrected|FDR|t\(19\)|zenodo|IFGop|pars operc" paper/*.txt | cut -c1-1800 | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 27500 /home/runner/.claude/projects/-home-runner-work--temp-work/6d6ec8d9-fc99-431a-af51-d748a5141941/tool-results/bgancf3w6.txt | tail -c +2000
```

```
": (42, -62, 6),
        "pITS left": (-50, -82, 0), "pITS right": (48, -78, -4), "FFA left": (-34, -62, -15),
        "FFA right": (34, -62, -15), "TVSA": (-57, -34, 14)}


# ---------------------------------------------------------------- loading

def read_zip(name, tries=8):
    """The bytes of one zip, read into memory and checked against the record's MD5."""
    for attempt in range(tries):
        try:
            with fsspec.open(URL.format(name), block_size=2**20) as f:
                data = f.read()
            if hashlib.md5(data).hexdigest() == MD5[name]:
                return data
            problem = ValueError(f"{name}.zip: MD5 differs from the record")
        except Exception as e:   # Zenodo returns 504 now and then
            problem = e
        time.sleep(5 * (attempt + 1))
    raise problem
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c 3500 /home/runner/.claude/projects/-home-runner-work--temp-work/6d6ec8d9-fc99-431a-af51-d748a5141941/tool-results/bgancf3w6.txt
```

```
ell.execute_reply': '2026-12-27T13:38:51.708539Z'}, 'tags': ['claim:fig4-fga-early-italian-late-arabic']}; 73 cell-073 {}; 74 cell-074 {}; 75 cell-075 {'execution': {'iopub.execute_input': '2026-12-27T13:38:51.710756Z', 'iopub.status.busy': '2026-12-27T13:38:51.710615Z', 'iopub.status.idle': '2026-12-27T13:38:51.726411Z', 'shell.execute_reply': '2026-12-27T13:38:51.725716Z'}, 'tags': ['claim:fig4-iog-ots-like-fga']}; 76 cell-076 {}; 77 cell-077 {}; 78 cell-078 {'execution': {'iopub.execute_input': '2026-12-27T13:38:51.727931Z', 'iopub.status.busy': '2026-12-27T13:38:51.727775Z', 'iopub.status.idle': '2026-12-27T13:38:51.735775Z', 'shell.execute_reply': '2026-12-27T13:38:51.734979Z'}, 'tags': ['claim:fig4c-precuneus-opposite']}; 79 cell-079 {}; 80 cell-080 {}; 81 cell-081 {'execution': {'iopub.execute_input': '2026-12-27T13:38:51.737422Z', 'iopub.status.busy': '2026-12-27T13:38:51.737271Z', 'iopub.status.idle': '2026-12-27T13:38:51.745949Z', 'shell.execute_reply': '2026-12-27T13:38:51.745096Z'}, 'tags': ['claim:fig5a-pmvs-pmd-late-italian']}; 82 cell-082 {}; 83 cell-083 {}; 84 cell-084 {'execution': {'iopub.execute_input': '2026-12-27T13:38:51.747443Z', 'iopub.status.busy': '2026-12-27T13:38:51.747293Z', 'iopub.status.idle': '2026-12-27T13:38:51.758555Z', 'shell.execute_reply': '2026-12-27T13:38:51.757912Z'}, 'tags': ['claim:fig4ef-early-forward']}; 85 cell-085 {}; 86 cell-086 {}; 87 cell-087 {'execution': {'iopub.execute_input': '2026-12-27T13:38:51.760482Z', 'iopub.status.busy': '2026-12-27T13:38:51.760329Z', 'iopub.status.idle': '2026-12-27T13:38:51.768472Z', 'shell.execute_reply': '2026-12-27T13:38:51.767723Z'}, 'tags': ['claim:fig4d-left-ips-trend']}; 88 cell-088 {}; 89 cell-089 {}; 90 cell-090 {'execution': {'iopub.execute_input': '2026-12-27T13:38:51.770131Z', 'iopub.status.busy': '2026-12-27T13:38:51.769943Z', 'iopub.status.idle': '2026-12-27T13:38:51.976268Z', 'shell.execute_reply': '2026-12-27T13:38:51.975413Z'}, 'tags': ['claim:fig4g-ifg-triang-shifted']};
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/chk.py <<'E'
import re,yaml,numpy as np,sys
from scipy import stats
from scipy.special import gammaln
src=open('visspeech.py').read()
ns={'np':np,'stats':stats,'gammaln':gammaln}
for f in ('ec_density','p_rf','p_peak','sphere_resels','bh'):
    exec(re.search(r'^def '+f+r'\(.*?(?=^\S(?!ef))',src+'\nX',re.S|re.M).group(0),ns)
M={'L':([1,43.51,416.1,926.53],[5.722,5.748,5.244],.83),'T':([1,42.24,392.03,847.24],[5.91,5.905,5.405],.76),'I':([1,42.68,400.44,874.76],[5.809,5.847,5.378],.81)}
for n,ks,dk in (('L',[353,265,169,84],[174,187,60]),('T',[376,224,137,111],[184,91,78]),('I',[464,193],[301,143])):
    R,w,e=M[n];R=np.array(R);v=np.prod(w)
    for d,kk in (((11,209),ks),((11*e,209*e),dk)):
        u=stats.f.isf(.001,*d);print(n,round(u,3),[(k,float('%.2g'%ns['p_rf'](k/v,u,d,R))) for k in kk])
    s=ns['sphere_resels']({'fwhm':np.array(w)});d=(11,209);u=stats.f.isf(.001,*d)
    for F,nv,k in {'L':[(4.537,242,60),(3.93,82,20),(6.435,256,93)],'T':[(4.086,280,49),(3.97,256,6),(3.58,256,37)],'I':[(1.94,256,0)]}[n]:
        print('  roi',F,'%.2g %.2g rf %.2g'%(ns['p_peak'](F,d,s,nv),ns['p_rf'](k/v,u,d,s) if k else 1,ns['p_rf'](0,F,d,s)))
c=yaml.safe_load(open('maffei-2020.yaml'));t=open('paper/10.1371-journal.pone.0234695.txt').read()
N=lambda s:re.sub(r'\W+','',s)
T=N(t)
for x in c['claims']:
    for q in x['quote'].split('...'):
        if N(q) not in T: print('QUOTE?',x['id'],q[:150])
r=yaml.safe_load(open('maffei-2020-01.yaml'));rep=open('round-1-report.md').read()
for x in r['verifications'][0]['results']:
    if x['reason'] not in rep: print('REASON differs',x['claim'],x['reason'])
E
python3 -I $TMPDIR/chk.py; sed -n 100,383p paper/*.txt | grep -v '^$' | paste -sd'|' | cut -c1-3500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy pyyaml 2>&1 | tail -3; $TMPDIR/v/bin/python -I $TMPDIR/chk.py
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
L 2.997 [(353, 4.9e-05), (265, 0.00046), (169, 0.0072), (84, 0.13)]
L 3.27 [(174, 0.0066), (187, 0.0045), (60, 0.31)]
  roi 4.537 0.00049 0.0011 rf 0.00049
  roi 3.93 0.0028 0.0088 rf 0.0034
  roi 6.435 8.8e-07 0.0003 rf 8.8e-07
T 2.997 [(376, 5.6e-05), (224, 0.0022), (137, 0.027), (111, 0.062)]
T 3.414 [(184, 0.0075), (91, 0.13), (78, 0.2)]
  roi 4.086 0.0019 0.0021 rf 0.0019
  roi 3.97 0.0028 0.024 rf 0.0028
  roi 3.58 0.0096 0.0037 rf 0.0096
I 2.997 [(464, 6.3e-06), (193, 0.0045)]
I 3.309 [(301, 0.0003), (143, 0.022)]
  roi 1.94 0.53 1 rf 0.53
```

**Agent**

**Verifier report, round 2: Maffei et al. 2020, Zenodo 4575702**

The attempt record holds 42 outcomes for the 42 claims: 18 reproduced, 4 partially reproduced, 4 not reproduced and 16 blocked. Cell numbers below are those of the round-2 notebook.

## 1. Outcomes and assumptions

**I agree with all 42 outcomes.**

I recomputed the inference from the resels, FWHM and F values now printed in cells 3 and 44–61, using the helper's formulas.
- **Whole-brain clusters:** all eight deposited-settings p-values and all eight dependent-bins p-values match the notebook to rounding.
- **Small volumes:** the main peak and cluster p-values match to rounding: PMvs/PMd, PMvi, left FFA, right pITS and TVSA.

**Ten outcomes carry `assumed: true`.** All ten state their assumptions, and the assumptions are reasonable.

| Assumption | Claims | Assessment |
|---|---|---|
| Pooled t, 209 df | the nine time-course claims | Reasonable: it is allowed by the criterion and is the only form that can be computed exactly. It is the more liberal choice, and this is stated. |
| Bin 1 = first FIR bin | the same nine; it changes the outcome of fig5a and fig4d | Reasonable, and supported by the Methods ("one TR at stimulus onset"). |
| Sign of each contrast | the same nine | Reasonable and disclosed. Cell 100 shows 19 of 19 phases agree. |
| ±1 weights | fig4g-shifted, fig4h, fig5b | Reasonable. The similar residual variances in cell 3 support it. |
| Peak-level correction | roi-language-ffa-pits | Reasonable, but it favours "reproduced". The Methods define "p-corr" as cluster-level, and the cluster level gives partial. Both facts are stated. |

`roi-rendering-absent` is rightly not marked as assumed, since it fails at both levels.

**Claims file.** I found no misreading that changes a test. Every quote matches the paper's text. As in round 1, the fig4d statement says "at an uncorrected threshold only", while the paper says "at a lower statistical threshold (p-uncorr < 0.05)". "Only" is the reader's word.

## 2. Sentences against the outputs

The numbers in the "Result" conclusions, the Summary, the README and the record's notes agree with the printed outputs, apart from these points. None changes an outcome.

1. **README:** "It takes about five minutes, nearly all of it reading from Zenodo." The outputs do not support this. Cell 1 prints 102 s for loading, and the execution timestamps span about two minutes.
2. **Record, deviations of the nine time-course claims:** "the t-tests whose degrees of freedom the paper prints are t(19)." This is not quite true, because the motion-energy test is t(78). Cell 0 limits the statement to "IFG-triang, behaviour", which is correct.
3. **Record, responses for the time-course claims:** "The conclusion and deviations now say that the pooled t was chosen because it can be computed exactly, that the sign of the contrast is assumed…". The deviations and cell 0 say this. The conclusion cells (73, 76, 79, 82, 85, 88, 91, 94, 97) say only that the pooled t is an assumption. They give neither the reason nor the sign.
4. **Cell 91 and the fig4g-shifted note:** these say which bins fail under reading (i) at r = −1 and r = +1, but not the consequence. At either extreme one language has no significant bin of its set (cell 90), so reading (i) would give not reproduced.
5. **Cell 59 and the roi-rendering-absent note:** neither mentions the whole-extent column of cell 58, where six of the nine spheres are significant. Cell 53 does use that column in support of roi-language-ffa-pits. It would strengthen "not reproduced" here.

**My round-1 reasons.** All 42 are given in my own words, verbatim. Their cell numbers refer to the round-1 notebook, and the record does not say so. For example, "Cell 16" is now cell 16 only for the first claim, "Cell 55" is now cell 72, and "cell 74" is now cell 103. A note should be added.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Form of the t-test decides some outcomes | Resolved: cells 0, 76, 82, 88 and 104 |
| 2. Level of the small-volume correction | Resolved: cells 53 and 59 |
| 3. Bin numbering decides fig5a | Resolved: cell 82, and also cell 88 for fig4d |
| 4. Sign of the contrasts | Resolved as far as the record allows: cells 0, 6 and 99–101 |
| 5. Correlated bins | Resolved: cell 6 says the independence assumption fails, and a variant is shown throughout |
| 6. Reading (i) of fig4g | Resolved: the outcome rests on reading (ii). See section 2, item 4 |
| 7. Paired t-tests in PMvi | Resolved: cells 96–97 |
| 8. Lingual gyrus correlations | Resolved: cell 94 |
| 9. pITS mostly outside the mask | Resolved: cells 44, 53, 59 and 65 |
| 10. "Independently of rendering mode" | Resolved: cell 73 |
| 11. Table 1 is read from the authors' own maps | Resolved: cells 0, 13 and 104, and the README |
| Section C: resels, SPM.mat text fields and file sizes | Resolved: cells 3, 4 and 11 |

**What remains that bears on a conclusion.** These are limits of the deposit, and all are disclosed.
- **Pooled t:** with the approximate t(19), fig4-iog-ots-like-fga and fig4d would be not reproduced, and fig5a would be partial.
- **Independent bins:** in the dependent-bins variant, the precuneus, left FGb and right IPS clusters, PMvi for rendering mode and right pITS for language all lose significance. The two effects that count against `roi-rendering-absent` also disappear, so that claim would be reproduced.
- **One gap in disclosure:** the ninth finding, on the rendering-mode effect in posterior ROIs, is stated against the paper's text without that last caveat. The README row for the same claim also omits it. I recommend adding it to both.

## 4. Critical findings

**No finding is rated `critical`.** Of the ten findings, three are `major`, two are `minor`, and five are about the paper and carry no severity. None gives `versions` or `fixed_in`.

I agree that none should be critical. The outputs show no wrong data: the F-maps follow from the deposited estimates (cell 3), and Table 1 is matched at every peak. The three `major` findings (missing all-stimuli analysis, participant images, and behaviour and clips) block analyses in a way a user would notice. The two `minor` findings (undocumented contrast direction and duplicate record) are also rated correctly. The cells they name (8, 10, 9, 11 and 12) show what they state.

## End of run

20 turns, 2 minutes, $1.68 at API prices, result: success.
