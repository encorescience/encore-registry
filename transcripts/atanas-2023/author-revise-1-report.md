The revision of `atanas-2023-01` after verifier round 1 is finished. The clean run passes (both notebooks, finished 16:49 UTC), `tools/entry.py check` gives 0 errors, and the handover is built. Nothing is committed.

**Outcomes:** now 58 reproduced, 21 partially reproduced, 11 not reproduced and 9 blocked. Seven changed, and the first four follow the verifier's grade.

| Claim | Old | New | Why |
|---|---|---|---|
| `figs2d-gfp-control` | reproduced | partially | 0.59% of GFP neurons encode behavior after correction over the two halves, against the paper's 2.1% |
| `fig2b-conjunctive` | partially | reproduced | 31.4% in the ten animals the Methods use |
| `fig6-encoding-change-swf415` | not | reproduced | 29.5% with the authors' denominator |
| `fig4bc-head-steering-antagonism` | reproduced | partially | SMB was sorted by its own tuning, so it no longer counts; 3 of 4 pairs hold |
| `fig4a-long-timescale-classes` | partially | reproduced | AVK now has a half-decay of 11.1 s, above the 10 s bound |
| `fig6a-within-across-overlap` | partially | reproduced | p = 0.038 |
| `figs6d-cell-types` | not | reproduced | interneurons 26.9%, against a limit of 28.0% |

- **For round 2:** the verifier had agreed with the old outcome on the last three. They changed because the finer sampler grid moved the numbers, and all three depend on the seed. Under three of the five seeds, `figs6d-cell-types` would still be not reproduced.
- **Seed sensitivity:** nine outcomes are marked seed sensitive. `fig7-heat-encoding-change` stays partial: its percentages now match, but p = 0.12 under the claim's own seed. The four other seeds would give reproduced.

**Added or corrected**
- **Controls:** a pretended stimulus in baseline animals, more wrong-behavior variants, and SMB tested by its label side.
- **Methods:** a finer sampler grid, five seeds, a higher iteration limit for the class fits, class slopes as in the Methods, and the paper's five cross-validation windows.
- **Text:** the notebooks now say that the transient and persistent response rules barely separate real responses from chance, and that the AFD response is not credible. They also give the evidence for each blocked claim.
- **Findings:** 6, 7, 9 and 13 are corrected; 9 and 13 were wrong or outdated. New finding 15 reports tuning values stored as integers in many DANDI files.
- **Round 1 and questions:** round 1 is recorded for all 99 claims, and `questions/atanas-2023.yaml` has three questions for a reader.

**Not done**
- **`figs2a-calibration`:** still blocked, because it needs the authors' Julia program, which is not installed here.
- **ROI match score (`figs5bc-labeling-confidence`):** untested, because it is not in the public data.
- **Third reading of `fig1h-timescale-range`:** not run, because the paper does not name the three neurons.
- **Cross-validation in `figs4c-e-neuropal-activity`:** run under one seed only. The outcome rests on the signal, which does not depend on the fits.
- **Four further seeds:** they use shorter sampling chains to save time, as the record states.
