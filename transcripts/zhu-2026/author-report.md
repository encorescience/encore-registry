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
| fig4-asymmetry (4 claims) | reproduced | all 8 medians within tolerance |
| asymmetry-shift-each-recording | reproduced | holds with combinations pooled; 12 of 14 one by one |
| fig4s1a-peak-lag-shift | reproduced | all 4 tests significant |
| fig4s1b-all-pairs-shift | blocked, data missing | only significant pairs deposited |
| fig4s1cd-stricter-criterion | reproduced | all 8 tests significant |
| fig5a (pooled, sessions) | reproduced | pooled slope -0.315 |
| fig5b (pooled, sessions) | reproduced | pooled slope 0.465 |
| glm-bown-asymmetry | reproduced | -0.158, R2 0.110 |
| glm-lc-asymmetry | reproduced | -0.044, p = 0.30, R2 0.265 |

The ownership results are computed from the deposited spikes. The CCG results start from the paper's stored raw CCGs of pairs it had already selected. They check the measures and statistics, not how the CCGs were computed.

## 2. Findings, assumptions and questions

**Dataset**
- **Missing data (major):** there are no grating or mapping spikes, no spikes after 0.5 s, and no non-significant pairs.
- **Shared spikes (major):** ten unit pairs share 53 to 95% of the smaller unit's spikes to the millisecond. They may be double-counted neurons, but this cannot be proved from the files. Removing the smaller units barely changes the results.
- **Minor:**
  - The orientation codes have no angles.
  - Responses begin 90 to 100 ms after the labelled onset.
  - The README's layer labels do not match the files.

**Paper**
- The printed CRF pair counts per recording do not sum to the printed total; the files' counts do.
- The 8.4% for pen 4 is its count divided by pen 2's size; its own fraction is 10.1%.
- 52 of the 621 neurons are labelled white matter.
- Pen 4 has no layer 2/3 neurons.
- The paper calls ownership contrast-dependent from the main effect of contrast. The interaction gives 79 and 54, not 96 and 37.
- One published script does not run as written.

**Assumptions**
- The four example neurons are looked for among the 621 by their printed values.
- Unimodality is judged by a dip test.

**Questions for the paper's authors**
- **How was each recording's optimal orientation chosen?** This matters most. In pens 1 and 3 it is not the one with the largest population response. Using that one, the ownership slope is 0.000 in pen 1 and -0.118 (p = 0.057) in pen 3. The pooled slope does not change.
- Was unimodality tested, and how are the tails defined?
- Which neurons are the four examples?

I asked no reader questions.

## 3. Protocol points

1. "Stream the data, do not read local paths" conflicts with Dryad's staged files. I followed `docs/archives/dryad.md`.
2. The protocol does not say how to treat stored intermediate results. I recomputed what I could and recorded the rest as a deviation.
3. It does not say whether a claim is `assumed` when the authors' stored values settle a choice the paper leaves open. I did not mark these, and I showed the other reading as a variant.
4. It does not cover a claim with one testable half. I blocked fig3ab and reported the half that holds.
5. A criterion can count comparisons the data cannot supply (16, where 14 exist). I judged those available and recorded a deviation.
6. It is unclear whether a printed count that disagrees with the files is about the data or the paper. I filed the CRF counts under the paper, because its own numbers do not add up.
7. The severity table lists a unit deposited twice as `critical`, but caps unproven problems at `major`. I used `major`.

## 4. Runtime and failures

The notebook runs in about 36 s, and the whole session took about 15 minutes. Two notebook builds and one run failed on syntax errors of mine, since fixed. The final run is clean. No random numbers are used.

The files are `entries/zhu-2026/`, `attempts/zhu-2026-01.yaml` and the handover in `executed/zhu-2026/handover/`. The changes to `tools/build_site.py` and `tools/site_assets/` were there before I started, and I left them alone. Sandbox placeholders such as `scripts` and `.bashrc` also show as untracked and should not be committed.
