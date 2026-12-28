All 50 claims have an outcome: the 49 in the claims file and one link claim I added. 27 are reproduced, 17 partially reproduced, 6 not reproduced and none blocked. The entry passes its checks, all three notebooks ran from the locked environment, and the handover is built. Nothing was committed.

## 1. Outcomes

Mouse claims use DANDI:000167, version 0.220928.1306, which is the version the paper cites. A dagger (†) marks outcomes that rest on a stated assumption.

| Outcome | Claims |
|---|---|
| **Reproduced (27)** | |
| Mouse | odor-name-link (added), fig1h, fig2g-overlap-low, figb-variability, figb-sd-signal, figc-unreliable-decorrelated, fig4e, figd-class-sizes, fig5c, fig5d, figh, fig5f, figc-auc, fig6cd, fig6-similar-odors-harder, fig6f, figi-cell-numbers, figi-discrimination-robust |
| Fly | fig1cd, fig1e, figf, fig5ab, fig6abe†, figb-mouse-more-variable-than-fly |
| Model | fig3c†, fig3h, figk† |
| **Partially reproduced (17)** | |
| Mouse | fig1f, fig1g, table-e-fractions, table-e-exponents, fig2f, fig2g-overlap-gamma, fige-overlap, figf, fig4g, figd-bias, fig5e, figc-knn-svm, fig8 |
| Fly | table-d, fig4abc, fig4df, fig5ef |
| **Not reproduced (6)** | |
| Mouse | fig2e, fige-similarity-uniform |
| Fly | fig2-gammas, fig8 |
| Model | single-synapse-apl-noise, multi-synapse-apl-noise |

Some reproduced outcomes are weaker than the label suggests:
- **`mouse-figc-auc`** rests on 5 and 11 odor pairs and holds only with the code's single split.
- **`mouse-fig2g-overlap-low`** needs odors paired with themselves.
- **`figb-mouse-more-variable-than-fly`** disappears when both species use the same size measure.

## 2. Findings, assumptions and questions

**Main finding.** The mouse outcomes depend mostly on one step the paper does not describe.
- The claims file fixes the trace as F minus 0.7 times neuropil.
- The paper's numbers come from that signal after light smoothing and division by a running baseline. I recovered these steps by matching the paper's S12 Data (median relative difference 1.1e-05).
- With that trace most printed values are met, for example all 16 values of Table E. Outcomes still follow the criterion as written, and every mouse claim that uses responses shows both traces.

**Dataset.**
- Odor codes have no names, and odor onset is not recorded (both rated major).
- Four of the paper's cells are not flagged in the cited version, and some of its metadata are template values, such as an imaging plane labelled V1. Both are fixed in version 0.230720.2001.
- Ages disagree with dates of birth, the fluorescence unit is wrong, and registration shifts are missing. These remain in the newest version.

**Paper and code.**
- The fly code uses deposited p-values that the stated 2.33 SD rule does not give.
- In the multi-synapse model, some parameter sets succeed without APL noise, but only when KC noise is present.
- 10 of the 14 low-AUC pairs in S9 Data are odors paired with themselves.

**Assumptions.**
- `fly-fig6abe`: the learning model is the Methods' simplification, with similarity taken from trial correlations.
- `model-fig3c`: the APL gain is 10, as in the code.
- `model-figk`: each value is averaged over 200 random circuits per size.

**Questions for the paper's authors.**
1. Were the recovered smoothing and baseline the steps used?
2. How were the fly p-values computed?
3. Which learning model, parameters and odor pairs gave Figure 6?
4. How many random circuits were drawn, and can their seeds be shared?

**Question for a reader.** I filed one, on `mouse-fig1f-per-trial`: should the criterion name the paper's dF/F trace? It would change about a dozen outcomes.

## 3. Protocol problems

1. **A criterion can fix a method that the paper's own data contradict.** I kept the criterion, showed the other trace, and asked a reader.
2. **Link claims require edits to other claims.** The author may add only link claims, yet dependent claims must list the link in `depends_on`. I added it to eight claims and changed nothing else in them.
3. **Eight claims now need odor names but are not marked `with_labels`.** I left their `data` field alone.
4. **A link claim is written after the match is found.** Its criterion cannot be blind, and the record says so.
5. **Some criteria have no partial case.** `mouse-fig2e` and `mouse-fige-similarity-uniform` are therefore not reproduced.
6. **The five-seed rule does not say how to treat random circuits.** I ran several circuits per claim. The full grid ran on one circuit, with samples of it on the others.
7. **The local-path check gives a false positive.** It flagged a folder name inside a remote archive, so I reworded that line.
8. **The rule on author deposits is hard to apply here.** The fly data (Zenodo doi:10.5281/zenodo.8166598) were deposited for this paper but are not in `papers/datasets/srinivasan-2023.yaml`. I listed them under `inputs`; you may want to add them there.

## 4. Runtime and failures

- **Runtime:** the full run took 12 min 50 s: mouse 109 s, fly 21 s, model 626 s. Work finished at about 03:16 UTC.
- **Stability:** two full runs gave identical printed results.
- **Failure:** the journal's server returned one temporary 503 during development. Downloads through the helper modules now retry, and still stop with an error if the source stays down.
- **Not tested:** the motion part of `mouse-fig8`, because the shifts are not in the files.

The record is `attempts/srinivasan-2023-01.yaml`, the entry is `entries/srinivasan-2023/`, and the reader question is in `questions/srinivasan-2023.yaml`.
