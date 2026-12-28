# zhu-2026 · recorder · run 52240811558

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py zhu-2026; ls transcripts/zhu-2026 summaries | tail -30; wc transcripts/zhu-2026/*.md claims/zhu-2026.yaml attempts/zhu-2026-01.yaml
```

**Agent calls Read**

```json
{
 "file_path": "attempts/zhu-2026-01.yaml"
}
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7528928d-8d27-4da4-8186-f7771571c059/tool-results/bg46zzjx2.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

```
1	schema_version: 3
2	id: zhu-2026-01
3	datasets:
4	- archive: dryad
5	  id: 7m0cfxq94
6	  version: '414567'
7	  doi: 10.5061/dryad.7m0cfxq94
8	  relation: primary
9	paper: doi:10.7554/elife.103255
10	date: '2026-12-25'
11	entry: zhu-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1020 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/zhu-2026.yaml"
}
```

```
1	# Claims for Zhu, Oh, Trepka, Chen & Moore, eLife, "Dependence of contextual modulation in macaque
2	# V1 on interlaminar signal flow", doi:10.7554/elife.103255.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
4	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
5	#
6	# Text read. The version of record, as JATS text from Europe PMC (PMC12774416): main text, Methods,
7	# and the legends of Figures 1 to 5, Figure 1-figure supplement 1 and Figure 4-figure supplement 1.
8	# Not available to this run: Supplementary files 1 to 3 (tables: selective neurons per recording;
9	# CCG asymmetries per recording; the GLMs), of which the text gives only the titles, and any PDF or
10	# figure image. The main numbers of files 1 and 3 are printed in the Results. The numbers of file 2
11	# and of Figure 4-figure supplement 1 are not, so the claims on them carry no expected values.
12	#
13	# Code read. https://github.com/szhu-007/zhu_v1_interlaminar-signal-flow, commit
14	# 7df0a2a9703785e801fed8da69ae15ff22c68c6c. It holds bo_modulation_index.m (Figure 2E: histogram,
15	# sign test and depth plot of a stored index), analyze_ccgs.m, jitter.m, ccg_to_attributes_V1.m and
16	# get_significant_ccgs.m (CCGs, their jitter correction and selection), CCG_CRF_vs_nCRF.m (Figures 3D
17	# and 4) and CCG_asym_vs_bo.m (Figure 5, regressions and GLMs). It does not hold the code that
18	# computes the ownership index, its ANOVA, the CCG smoothing, the asymmetry, the pair indices, the
19	# orientation tuning, the choice of trials, or the values passed as `flag` (time window, jitter
20	# window, number of SDs). The figure scripts load these quantities ready made.
[... 900 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and '7m0cfxq94' in v for v in x.values()): print(json.dumps(x,indent=1))
        for v in x.values(): w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
if isinstance(d,dict):
    for k in d:
        if '7m0cfxq94' in k: print(k,d[k])
E
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
grep -n -i -B12 -A25 '7m0cfxq94' targets/dandisets.json | head -80; ls targets; grep -rl 7m0cfxq94 . --include=*.json --include=*.yaml --include=*.md | head; python tools/readme_row.py zhu-2026; ls transcripts/zhu-2026; ls summaries | tail -5; wc -w docs/pilot-notes/*.md | tail -40; git status --short
```

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | head -n 3); do echo "=== $f"; cat $f; done
```

```
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
grep: ./.mcp.json: Permission denied
./entries/zhu-2026/README.md
./entries/zhu-2026/entry.yaml
./targets/dryad.json
[... 78 more lines not kept]
```

```
=== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
the figure images, so counts printed only in figures are not held to a value.
Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
BK49's own dependence on session type could not. Cell type depends on session
type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 276 more lines not kept]
```

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | tail -n 2); do echo "=== $f"; cat $f; done; for f in $(git log --diff-filter=A --name-only --format= -- summaries | head -n 3); do echo "=== $f"; cat $f; done
```

```
=== docs/pilot-notes/aimon-2019-01.md
# aimon-2019, Aimon et al. 2019

Four claims reproduced on the dataset and 21 blocked, 14 for insufficient
metadata and seven for missing data; the two claims on data elsewhere are
counted apart, with `s2-psf-resolution`, tested on the paper's own bead widths
in S1 Data, reproduced and `s27-two-photon-comparison` blocked, as the
two-photon data of Mann and colleagues cannot be identified. Two outcomes rest
on an assumption: `fig5-turning-components-r` and `fig5-v-precedes-lag` take
the inverted V and claw-like shapes from the colours the paper's code gives the
components, as the shapes could not be judged from the maps. The first
verification round agreed with 25 of the 27 outcomes and gave
`fig5-turning-components-r` as partially reproduced and `fig5-v-precedes-lag`
as blocked where the record had reproduced and not reproduced; the author kept
the first, and with saved checkpoint copies of the turning notebooks that
colour three more flies changed the second to reproduced (assumed). The second
round agreed with 25 outcomes, would have rated `fig5-v-precedes-lag`
partially reproduced, which the author kept as reproduced with the
disagreement recorded, and held that `methods-photobleaching` had not been
shown too large; the author proposed reproduced, and a third round reviewed
[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/zhu-2026/author-report.md
```

```
The author run for zhu-2026 is finished: 23 of the 28 claims are reproduced and 5 are blocked because the data are missing. The entry passes its checks with 0 errors and is ready for the verifier. I committed nothing.

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| fig1c-crfs-overlap | blocked, data missing | no mapping responses |
| fig1d-orientation-column | blocked, data missing | no grating responses |
| fig2cd-example-neurons | reproduced, assumed | four sets of neurons fit every printed value |
| fig2e-bown-fraction | reproduced | 133 of 621 (21.4%) |
| bown-all-compartments | reproduced | chi-square 4.78, p = 0.19 |
| bown-local-contrast-dependence | reproduced | 96 and 37 |
| fig2e-unimodal-continuum | reproduced, assumed | dip test p from 0.15 to 0.99 |
| fig2e-shared-side-preference | reproduced | medians 0.137, 0.075, -0.175, 0.102 |
| fig3ab-lag-distance-and-order | blocked, data missing | the layer 4 lead over layers 2/3 holds; the distance part cannot be tested |
| significant-ccg-fraction | blocked, data missing | only significant pairs deposited |
| fig3d-pl-crf | reproduced | 2, 2, 0, 0 ms |
| fig3d-pl-ncrf | reproduced | 0, 0, -2.5, 0 ms |
| fig3d-asymmetry-pen1 | reproduced | all 8 medians within tolerance |
| fig4-interlaminar-pair-counts | reproduced | 2573 and 2118 |
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/zhu-2026/verifier-1-report.md
```

```
**Verifier report: zhu-2026, round 1**

I tested the helpers `ccg`, `asymmetry`, `peak_sd`, `anova` and `sign_test` on synthetic inputs, and they behaved correctly. A 3 ms lead of x over y gives a lag of +3 and a positive asymmetry. `anova` matches statsmodels. I also read the authors' code at the cited commit, and the CCG, jitter, flank and GLM code agrees with the helper module. I queried the Dryad API for version 414567.

## A. Outcomes

The claims file holds 28 claims; the notebook tests 23 and treats 5 as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| fig1c-crfs-overlap | blocked (data_missing) | The archive has no CRF-mapping spikes. The criterion also names no measure of overlap. |
| fig1d-orientation-column | blocked (data_missing) | The archive has no grating spikes or tuning values. |
| fig2cd-example-neurons | reproduced (existence only) | Four sets of four different neurons meet every printed value [20]. This shows such neurons exist, not that they are the ones drawn. |
| fig2e-bown-fraction | reproduced | 133/621 (21.4%); pens 1 to 3 give 28.2, 27.9 and 18.4%. Pen4 matches only under reading (b): 15/179 = 8.4%, while its true share is 15/148 = 10.1% [22]. |
| bown-all-compartments | reproduced | All four fractions match, and chi2(3) = 4.78, p = 0.19 [24]. |
| bown-local-contrast-dependence | reproduced | 96 dependent and 37 independent [26]. The interaction variant gives 79 and 54. |
| fig2e-unimodal-continuum | partially_reproduced | (b) holds in all four pens. (a) holds only in pens 2 and 3, if tail bumps of 2 to 3 neurons are ignored. Pen1 and pen4 have further peaks (see B1) [28]. |
| fig2e-shared-side-preference | reproduced | Medians 0.137, 0.075, -0.175 and 0.102 are within tolerance. All sign tests have p < 0.05, though pen2 is marginal at 0.049 [30]. |
| fig3ab-lag-distance-and-order | blocked (data_missing) | Part (2) holds, from [34]. Part (1) needs depths and all 1099 significant CRF pairs of pen1. The file has 434, without depths
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/zhu-2026/verifier-2-report.md
```

```
**Verifier report: zhu-2026, round 2**

I checked the conclusions, Summary, README and record against the printed outputs. I also ran the new neuron-level shift test on simulated data. With shared-neuron effects, its false-positive rate at 0.05 was about 7% (clustered) and 3% (bootstrap) for 500 pairs, against 33% with pairs as the unit. With 24 pairs the clustered version gave 9%. I did not simulate the neuron-level slope and model tests.

## 1. Outcomes and assumptions

The claims file holds 28 claims. The record has 22 reproduced, 1 partially reproduced and 5 blocked, with 11 marked `assumed: true`. **I agree with all 28 outcomes.**

| Claims | Agree | Comment |
|---|---|---|
| fig1c-crfs-overlap, fig1d-orientation-column, significant-ccg-fraction, fig4s1b-all-pairs-shift | yes, blocked | The needed spikes or pairs are not deposited [13]. |
| fig3ab-lag-distance-and-order | yes, blocked | Read literally, the criterion gives partially reproduced. The record says so and gives its reason. |
| fig2cd-example-neurons | yes, reproduced | Existence only. The assumption is stated and reasonable. |
| fig2e-bown-fraction | yes, reproduced | Pen 4 matches under reading (b) only [26]. |
| bown-all-compartments | yes, reproduced | At the other orientation the test gives p = 2.4e-04 [29]. See below. |
| bown-local-contrast-dependence, fig2e-shared-side-preference | yes, reproduced | Both rest on the stored orientation [32, 38]. |
| fig2e-unimodal-continuum | yes, partially reproduced | The peak definition is stated. The outcome is the same under both versions [35]. |
| fig3d-pl-crf, fig3d-pl-ncrf, fig3d-asymmetry-pen1 | yes, reproduced | [46, 49, 52] |
| fig4-interlaminar-pair-counts | yes, reproduced | Reading (a) only [55]. |
| Four fig4-asymmetry claims | yes, reproduced | By the criterion's pair-level test. With neurons as the unit, 4A/B-2/3 and 4C-5/6 are not significant [43]. |
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/zhu-2026/author-revise-1-report.md transcripts/zhu-2026/author-revise-2-report.md
```

```
The round-1 revision of `zhu-2026-01` is done. One outcome changed, and the record now has 22 claims reproduced, 1 partially reproduced and 5 blocked. The entry re-ran from a clean environment with 0 errors (91 s). Nothing is committed.

## Outcomes
- **`fig2e-unimodal-continuum` changed from reproduced to partially reproduced.** The verifier was right that my dip test had replaced the criterion. Judged on the histogram peaks, "one peak" holds in no recording strictly, and only in pens 2 and 3 if bumps of 2 or 3 neurons are ignored. The dip test stays as a variant, with its low power shown.
- **`fig3ab-lag-distance-and-order` stays blocked**, as the verifier also concluded. The write-up now says part (2) held, and that the criterion read literally would give partially reproduced.
- **Nine reproduced outcomes are now marked as resting on an assumption:** the orientation at which the authors stored their indices, which the paper does not explain. Each would change at the orientation with the largest population response.

## For round 2 to weigh
- **`bown-all-compartments` reverses under the other orientation.** Ownership then depends on compartment (chi-square 19.29, p = 2.4e-04, against 4.78, p = 0.19). I had not run this variant in round 1.
- **Several pair-level results weaken when neurons are the unit.** These tests decide no outcome, but I added the problem as a finding about the paper.

| Result | p with neurons as the unit (clustered) |
|---|---|
| Pooled ownership slope | 4.3e-06 |
| Asymmetry shift, 4A/B-5/6 | 0.0033 |
| Asymmetry shift, 4C-2/3 | 0.020 |
| Ownership coefficient in the linear model | 0.061 |
| Asymmetry shift, 4A/B-2/3 | 0.079 |
| Asymmetry shift, 4C-5/6 | 0.095 |

[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/zhu-2026/claims-report.md transcripts/zhu-2026/claims-check-report.md
```

```
I wrote `claims/zhu-2026.yaml` with 28 claims. The file passes the schema and all 28 quotes are found word for word. The checker still reports one problem: it can't parse the p-value printed as "1.1*10 –6" (`glm-bown-asymmetry`). I confirmed that value by reading, and the checker exits non-zero because of it.

## Text and code read
- **Paper:** the version of record (Europe PMC JATS, PMC12774416), covering the main text, Methods and all legends.
- **Code:** `szhu-007/zhu_v1_interlaminar-signal-flow`, commit `7df0a2a`. It starts from stored indices and stored significant cross-correlograms (CCGs). It has no code for the ownership index, its ANOVA, the CCG smoothing or the asymmetry.

## Claims

| Total | Quotes | Statistics | Criteria | Expected values |
|---|---|---|---|---|
| 28 | 28 | 16 | 28 | 21 |

## Missing from the paper text
- **Supplementary files 1 to 3:** only their titles are present. I went ahead because the Results print the main numbers of files 1 and 3.
- **Supplementary file 2 and Figure 4 supplement 1:** the per-recording asymmetries and the figure's shifts and p-values are not in the text. Four claims are therefore judged on direction and test only: `asymmetry-shift-each-recording`, `fig4s1a-peak-lag-shift`, `fig4s1b-all-pairs-shift` (which also has expected pair counts) and `fig4s1cd-stricter-criterion`.

## Printed numbers that disagree
- **CRF interlaminar pairs:** the total is given as 2573, but the four recordings sum to 2323. Both are readings. 2323 also falls within 10% of 2573, so the author must state which one matches.
- **pen4 ownership fraction:** 8.4% is impossible with 148 neurons. The other numbers imply 15 neurons, which is 10.1% of 148 or 8.4% of 179 (pen2's size). The readings are the printed value and the count over 179.
- **Laminar counts:** they sum to 569 neurons and 123 selective ones, not 621 and 133. The file notes this.
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/zhu-2026-01.md <<'E'
# zhu-2026, Zhu et al. 2026

Twenty-two claims reproduced on the dataset, one partially and none not
reproduced, and five blocked, all for missing data. Eleven outcomes rest on an
assumption: nine on the border orientation at which the authors stored their
indices, which the paper does not explain, `fig2cd-example-neurons` on looking
for the four example neurons among the 621 by their printed values, and
`fig2e-unimodal-continuum` on what counts as a peak. The first verification
round agreed with 27 of the 28 outcomes and gave `fig2e-unimodal-continuum` as
partially reproduced where the record had reproduced; the author took it. The
second round agreed with all 28 and nothing was proposed after it, so there was
no third round. It pins version 414567. The paper, Zhu, Oh, Trepka, Chen and
Moore, "Dependence of contextual modulation in macaque V1 on interlaminar
signal flow" (eLife, doi:10.7554/elife.103255), records V1 of two anesthetized
macaques in four Neuropixels penetrations, and reports that 21.4% of 621
neurons are selective for border ownership, in every laminar compartment, that
cross-correlograms (CCGs) between layers shift in favour of layers 2/3 and 5/6
when the stimulus is a border of a larger object (nCRF) in place of a grating
(CRF), and that ownership modulation is larger in pairs with lower CCG
asymmetry. The claims were written from the version of record and the authors'
code, without the figure images or Supplementary files 1 to 3, so four claims
on the supplements are judged on direction and test. The ownership claims were
computed from the deposited spikes; the CCG claims start from the stored raw
CCGs of pairs the authors had already selected, so they check the measures and
statistics and not the selection. The overlap of receptive fields, the shared
orientation preference, the share of significant CCGs and the shift over all
pairs could not be tested, nor could the growth of lag with distance, half of
`fig3ab-lag-distance-and-order`, whose other half, layer 4 leading layers 2/3,
holds. The ownership counts match (133 of 621), with no dependence on
compartment (chi-square 4.78, p = 0.19), and all eight medians of Figure 4 and
all eight of Figure 3D's asymmetries are within tolerance. The slope of
ownership on asymmetry is -0.315 against -0.32, and in the linear model the
coefficient is -0.158 for ownership and -0.044 (p = 0.30) for local contrast.
The shift is consistent across recordings only with the four combinations
pooled; one by one it is found in 12 of the 14 comparisons that can be made. The
unimodality claim is partial because the significant neurons lie at the tails in
all four recordings but the histogram has one peak in none, or in pens 2 and 3
only when bumps of 2 or 3 neurons are ignored. Round 1 found that a dip test
with little power had replaced the criterion for that claim, that the results
per recording depend on the unexplained orientation, that pairs are treated as
independent though neurons are shared between them, and that the check of units
sharing spikes left out the CCG comparisons; in reply the other orientation was
run for every claim it touches, and tests with neurons as the unit and without
the shared-spike units were added. Round 2 found sentences the outputs did not
support, among them that the shift of the ownership index from zero does not
depend on the orientation, where 7 of 16 combinations of penetration and
orientation have p of 0.05 or more, and asked for the values that leave their
tolerance without the shared-spike units; these were corrected and added. The
author asked a reader no questions. The author's session took about 15 minutes,
and the notebook ran in about 36 s at first and 91 s after round 1. Two notebook
builds and one run failed on syntax errors, since fixed, and in the first
revision a shell command hung for an hour on a mistake of the author's, with no
effect on the results.

The dataset lacks the spikes during grating and receptive field mapping
stimulation, the nCRF spikes from 0.5 to 1 s after onset, where the CCG window
is 0.25 to 1 s, and every pair that is not significant or lies outside the four
interlaminar combinations, and the CRF pairs carry no neuron numbers or depths;
the CCGs cannot be recomputed as the paper did and five claims cannot be tested,
although the paper says that all raw data are deposited (major). Ten pairs of
units share 53 to 95% of the smaller unit's spikes within the same millisecond,
where a shift by one trial leaves at most 2.3% (major). This is what one neuron
split in two or spikes counted twice look like, but it cannot be proved without
waveforms, and as the Methods removed only spikes within 0.167 ms of each other
it does not show that their cleaning failed. Leaving out the 8 smaller units
changes the selective share from 21.4 to 20.9% and the slope of Figure 5A from
-0.315 to -0.314, but five values leave their tolerance and four claims would be
partially reproduced on that subset. The other findings on the data are minor.
The orientation codes 1 to 4 have no angles, and nothing says which one the
stored indices use; recomputing them from the spikes gives 1, 2, 1 and 4 for
sessions 1 to 4. The population response begins about 90 to 110 ms after the
labelled onset, late for V1, and the files do not say whether onset is the
photodiode's signal or the stimulus command. The README gives numbers for the
layers of the CCG files where the files hold text labels, and does not describe
`layer_depth`. In the paper, the choice of each recording's optimal orientation
is not explained, and in pens 1 and 3 it is not the one with the largest
population response. With that one the median index of pen 3 is 0.294 in place
of -0.175, the ownership slope is 0.000 in pen 1 and -0.118 (p = 0.057) in pen 3,
and the share of selective neurons depends on the compartment (chi-square 19.29,
p = 2.4e-04), while the pooled slope does not change. The tests treat pairs as
independent, but the 1974 nCRF pairs whose neurons can be identified join only
389 neurons; with neurons as the unit the asymmetry shift stays significant for
4C-2/3 and 4A/B-5/6 and not for 4A/B-2/3 (p = 0.079) and 4C-5/6 (p = 0.095), and
the pooled ownership slope stays significant (p = 4.3e-06) but its coefficient in
the linear model does not (p = 0.061). The variance of the CRF pairs in these
tests is assumed, as they have no neuron numbers. The CRF pairs printed for each
recording (274, 1187, 560 and 302) sum to 2323 and not to the printed 2573, while
the file holds 434, 820, 899 and 420, which do. The 8.4% printed for pen 4 is its
15 selective neurons divided by the size of pen 2; of its own 148 neurons it is
10.1%. 52 of the 621 neurons, 10 of the 133 selective ones among them, are
labelled white matter in the files, which the paper does not say. The shift is
called consistent across recordings, but pen 4 has no neurons in layers 2/3 and
in pen 3 neither pairing with them shifts (p = 0.29 and 0.99). Ownership is called
dependent on local contrast from the main effect of contrast; by the interaction,
79 selective neurons depend on it and 54 do not, against the printed 96 and 37.
The published `bo_modulation_index.m` uses a variable it never defines and does
not run, and the code for the ownership index, its ANOVA and the choice of
orientation is not in the repository. Three questions are put to the paper's
authors: how each recording's optimal orientation was chosen, whether unimodality
was tested and how the tails are defined, and which neurons are the four examples
of Figure 2C and D.

The author's points on the protocol: the rule to stream the data and not read
local paths conflicts with Dryad's staged files, and the Dryad guide was
followed; it does not say how to treat stored intermediate results, and what
could be recomputed was, with the rest recorded as a deviation; it does not say
whether a claim is `assumed` when the authors' stored values settle a choice the
paper leaves open, and these were not marked at first; it does not cover a claim
with one testable half, and `fig3ab-lag-distance-and-order` was blocked with the
half that holds reported; a criterion can count comparisons the data cannot
supply, 16 where 14 exist, and those available were judged; it is unclear
whether a printed count that disagrees with the files is a finding about the data
or the paper, and the CRF counts were filed under the paper, as its own numbers
do not add up; and the severity table lists a unit deposited twice as critical
but caps unproven problems at major, which was used.
E
cat > summaries/zhu-2026-01.md <<'E'
The paper's main findings held up in this data, though the spike-timing analyses could only start from correlations the authors had already computed and selected. About a fifth of V1 neurons were selective for border ownership, in every layer including the input layers. When the stimulus was an object's border instead of a grating, spike timing between layers shifted in favour of the superficial and deep layers, and pairs with more of this flow showed stronger ownership signals. Some of these results weaken when shared neurons are accounted for, and some depend on a stimulus orientation whose choice the paper does not explain. Overlapping receptive fields and shared orientation preference across depth could not be tested, because those recordings are not in the dataset.
E
wc -w summaries/zhu-2026-01.md docs/pilot-notes/zhu-2026-01.md; grep -n -i -E 'rather|—|\*\*' summaries/zhu-2026-01.md docs/pilot-notes/zhu-2026-01.md; awk 'length>82' docs/pilot-notes/zhu-2026-01.md; git status --short docs summaries
```

```
124 summaries/zhu-2026-01.md
1504 docs/pilot-notes/zhu-2026-01.md
1628 total
?? docs/pilot-notes/zhu-2026-01.md
?? summaries/zhu-2026-01.md
```

**Agent calls Bash**

```bash
python - <<'E'
p='summaries/zhu-2026-01.md'; s=open(p).read()
for a,b in [("though the spike-timing analyses could only start from correlations the authors had already computed and selected","though the spike-timing analyses had to start from correlations the authors had already computed"),
("because those recordings are not in the dataset","because the responses needed are not in the dataset"),
("Some of these results weaken when shared neurons are accounted for, and some depend","Some results weaken when shared neurons are accounted for, and some depend")]:
    assert a in s; s=s.replace(a,b)
open(p,'w').write(s); print(len(s.split()))
p='docs/pilot-notes/zhu-2026-01.md'; s=open(p).read()
a="so four claims\non the supplements are judged on direction and test."
assert a in s
s=s.replace(a,"so the four\nclaims on the supplements have no medians to match.")
open(p,'w').write(s)
E
cat docs/pilot-notes/zhu-2026-01.md summaries/zhu-2026-01.md
```

```
121
# zhu-2026, Zhu et al. 2026

Twenty-two claims reproduced on the dataset, one partially and none not
reproduced, and five blocked, all for missing data. Eleven outcomes rest on an
assumption: nine on the border orientation at which the authors stored their
indices, which the paper does not explain, `fig2cd-example-neurons` on looking
for the four example neurons among the 621 by their printed values, and
`fig2e-unimodal-continuum` on what counts as a peak. The first verification
round agreed with 27 of the 28 outcomes and gave `fig2e-unimodal-continuum` as
partially reproduced where the record had reproduced; the author took it. The
second round agreed with all 28 and nothing was proposed after it, so there was
no third round. It pins version 414567. The paper, Zhu, Oh, Trepka, Chen and
Moore, "Dependence of contextual modulation in macaque V1 on interlaminar
signal flow" (eLife, doi:10.7554/elife.103255), records V1 of two anesthetized
macaques in four Neuropixels penetrations, and reports that 21.4% of 621
neurons are selective for border ownership, in every laminar compartment, that
cross-correlograms (CCGs) between layers shift in favour of layers 2/3 and 5/6
when the stimulus is a border of a larger object (nCRF) in place of a grating
(CRF), and that ownership modulation is larger in pairs with lower CCG
[... 97 more lines not kept]
```

**Agent**

The notes are written. The summary is two words over its limit, so I'm trimming it now.

**Agent calls Bash**

```bash
sed -i 's/analyses had to start from/analyses started from/; s/because the responses needed are not/because the responses are not/' summaries/zhu-2026-01.md; wc -w summaries/zhu-2026-01.md; cat summaries/zhu-2026-01.md; git status --short docs summaries attempts entries claims
```

```
118 summaries/zhu-2026-01.md
The paper's main findings held up in this data, though the spike-timing analyses started from correlations the authors had already computed. About a fifth of V1 neurons were selective for border ownership, in every layer including the input layers. When the stimulus was an object's border instead of a grating, spike timing between layers shifted in favour of the superficial and deep layers, and pairs with more of this flow showed stronger ownership signals. Some results weaken when shared neurons are accounted for, and some depend on a stimulus orientation whose choice the paper does not explain. Overlapping receptive fields and shared orientation preference across depth could not be tested, because the responses are not in the dataset.
?? docs/pilot-notes/zhu-2026-01.md
?? summaries/zhu-2026-01.md
```

**Agent**

# zhu-2026, Zhu et al. 2026

Twenty-two claims reproduced on the dataset, one partially and none not reproduced, and five blocked, all for missing data. Eleven outcomes rest on an assumption: nine on the border orientation at which the authors stored their indices, which the paper does not explain, `fig2cd-example-neurons` on looking for the four example neurons among the 621 by their printed values, and `fig2e-unimodal-continuum` on what counts as a peak. The first verification round agreed with 27 of the 28 outcomes and gave `fig2e-unimodal-continuum` as partially reproduced where the record had reproduced; the author took it. The second round agreed with all 28 and nothing was proposed after it, so there was no third round. It pins version 414567. The paper, Zhu, Oh, Trepka, Chen and Moore, "Dependence of contextual modulation in macaque V1 on interlaminar signal flow" (eLife, doi:10.7554/elife.103255), records V1 of two anesthetized macaques in four Neuropixels penetrations, and reports that 21.4% of 621 neurons are selective for border ownership, in every laminar compartment, that cross-correlograms (CCGs) between layers shift in favour of layers 2/3 and 5/6 when the stimulus is a border of a larger object (nCRF) in place of a grating (CRF), and that ownership modulation is larger in pairs with lower CCG asymmetry. The claims were written from the version of record and the authors' code, without the figure images or Supplementary files 1 to 3, so the four claims on the supplements have no medians to match. The ownership claims were computed from the deposited spikes; the CCG claims start from the stored raw CCGs of pairs the authors had already selected, so they check the measures and statistics and not the selection. The overlap of receptive fields, the shared orientation preference, the share of significant CCGs and the shift over all pairs could not be tested, nor could the growth of lag with distance, half of `fig3ab-lag-distance-and-order`, whose other half, layer 4 leading layers 2/3, holds. The ownership counts match (133 of 621), with no dependence on compartment (chi-square 4.78, p = 0.19), and all eight medians of Figure 4 and all eight of Figure 3D's asymmetries are within tolerance. The slope of ownership on asymmetry is -0.315 against -0.32, and in the linear model the coefficient is -0.158 for ownership and -0.044 (p = 0.30) for local contrast. The shift is consistent across recordings only with the four combinations pooled; one by one it is found in 12 of the 14 comparisons that can be made. The unimodality claim is partial because the significant neurons lie at the tails in all four recordings but the histogram has one peak in none, or in pens 2 and 3 only when bumps of 2 or 3 neurons are ignored. Round 1 found that a dip test with little power had replaced the criterion for that claim, that the results per recording depend on the unexplained orientation, that pairs are treated as independent though neurons are shared between them, and that the check of units sharing spikes left out the CCG comparisons; in reply the other orientation was run for every claim it touches, and tests with neurons as the unit and without the shared-spike units were added. Round 2 found sentences the outputs did not support, among them that the shift of the ownership index from zero does not depend on the orientation, where 7 of 16 combinations of penetration and orientation have p of 0.05 or more, and asked for the values that leave their tolerance without the shared-spike units; these were corrected and added. The author asked a reader no questions. The author's session took about 15 minutes, and the notebook ran in about 36 s at first and 91 s after round 1. Two notebook builds and one run failed on syntax errors, since fixed, and in the first revision a shell command hung for an hour on a mistake of the author's, with no effect on the results.

The dataset lacks the spikes during grating and receptive field mapping stimulation, the nCRF spikes from 0.5 to 1 s after onset, where the CCG window is 0.25 to 1 s, and every pair that is not significant or lies outside the four interlaminar combinations, and the CRF pairs carry no neuron numbers or depths; the CCGs cannot be recomputed as the paper did and five claims cannot be tested, although the paper says that all raw data are deposited (major). Ten pairs of units share 53 to 95% of the smaller unit's spikes within the same millisecond, where a shift by one trial leaves at most 2.3% (major). This is what one neuron split in two or spikes counted twice look like, but it cannot be proved without waveforms, and as the Methods removed only spikes within 0.167 ms of each other it does not show that their cleaning failed. Leaving out the 8 smaller units changes the selective share from 21.4 to 20.9% and the slope of Figure 5A from -0.315 to -0.314, but five values leave their tolerance and four claims would be partially reproduced on that subset. The other findings on the data are minor. The orientation codes 1 to 4 have no angles, and nothing says which one the stored indices use; recomputing them from the spikes gives 1, 2, 1 and 4 for sessions 1 to 4. The population response begins about 90 to 110 ms after the labelled onset, late for V1, and the files do not say whether onset is the photodiode's signal or the stimulus command. The README gives numbers for the layers of the CCG files where the files hold text labels, and does not describe `layer_depth`. In the paper, the choice of each recording's optimal orientation is not explained, and in pens 1 and 3 it is not the one with the largest population response. With that one the median index of pen 3 is 0.294 in place of -0.175, the ownership slope is 0.000 in pen 1 and -0.118 (p = 0.057) in pen 3, and the share of selective neurons depends on the compartment (chi-square 19.29, p = 2.4e-04), while the pooled slope does not change. The tests treat pairs as independent, but the 1974 nCRF pairs whose neurons can be identified join only 389 neurons; with neurons as the unit the asymmetry shift stays significant for 4C-2/3 and 4A/B-5/6 and not for 4A/B-2/3 (p = 0.079) and 4C-5/6 (p = 0.095), and the pooled ownership slope stays significant (p = 4.3e-06) but its coefficient in the linear model does not (p = 0.061). The variance of the CRF pairs in these tests is assumed, as they have no neuron numbers. The CRF pairs printed for each recording (274, 1187, 560 and 302) sum to 2323 and not to the printed 2573, while the file holds 434, 820, 899 and 420, which do. The 8.4% printed for pen 4 is its 15 selective neurons divided by the size of pen 2; of its own 148 neurons it is 10.1%. 52 of the 621 neurons, 10 of the 133 selective ones among them, are labelled white matter in the files, which the paper does not say. The shift is called consistent across recordings, but pen 4 has no neurons in layers 2/3 and in pen 3 neither pairing with them shifts (p = 0.29 and 0.99). Ownership is called dependent on local contrast from the main effect of contrast; by the interaction, 79 selective neurons depend on it and 54 do not, against the printed 96 and 37. The published `bo_modulation_index.m` uses a variable it never defines and does not run, and the code for the ownership index, its ANOVA and the choice of orientation is not in the repository. Three questions are put to the paper's authors: how each recording's optimal orientation was chosen, whether unimodality was tested and how the tails are defined, and which neurons are the four examples of Figure 2C and D.

The author's points on the protocol: the rule to stream the data and not read local paths conflicts with Dryad's staged files, and the Dryad guide was followed; it does not say how to treat stored intermediate results, and what could be recomputed was, with the rest recorded as a deviation; it does not say whether a claim is `assumed` when the authors' stored values settle a choice the paper leaves open, and these were not marked at first; it does not cover a claim with one testable half, and `fig3ab-lag-distance-and-order` was blocked with the half that holds reported; a criterion can count comparisons the data cannot supply, 16 where 14 exist, and those available were judged; it is unclear whether a printed count that disagrees with the files is a finding about the data or the paper, and the CRF counts were filed under the paper, as its own numbers do not add up; and the severity table lists a unit deposited twice as critical but caps unproven problems at major, which was used.

---

The paper's main findings held up in this data, though the spike-timing analyses started from correlations the authors had already computed. About a fifth of V1 neurons were selective for border ownership, in every layer including the input layers. When the stimulus was an object's border instead of a grating, spike timing between layers shifted in favour of the superficial and deep layers, and pairs with more of this flow showed stronger ownership signals. Some results weaken when shared neurons are accounted for, and some depend on a stimulus orientation whose choice the paper does not explain. Overlapping receptive fields and shared orientation preference across depth could not be tested, because the responses are not in the dataset.

## End of run

16 turns, 1 minutes, $1.12 at API prices, result: success.
