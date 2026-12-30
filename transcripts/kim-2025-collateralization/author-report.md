# Report: kim-2025-collateralization on DANDI:001514/0.250712.1457

The attempt is finished through step 6. The entry is locked, its checks give 0 errors, the clean run passes, and the handover package is built. Nothing was committed or verified. I left the existing changes under `tools/` alone. The stray dotfiles and `scripts` in `git status` are sandbox placeholders and should not be committed.

## 1. Outcomes
Of 34 claims, 15 are reproduced, 6 partially reproduced, 11 not reproduced and 2 blocked. **Every tested outcome rests on assumptions**, because the paper gives no detection or outlining method.

| Claim | Outcome | Key result |
|---|---|---|
| first-stream-common-targets | Reproduced | 7 of 7 targets at all three sites |
| first-stream-unlabeled-regions | Reproduced | lower, not absent (Ent-L is 25 to 33% of the targets' mean) |
| first-stream-cea-stria-terminalis | Reproduced | denser in the stria, but under half of the labeled area |
| first-stream-cortex-striatum-reciprocal | Reproduced | small margin (IL 15.6%, Ent-L 14.3%) |
| collateral-weaker-than-infusion-site | Partial | holds for AIC and dStr, not mPFC |
| fig4-midline-thalamus-strategy1 | Reproduced | the IAM result is partly circular |
| fig4-no-thalamic-label-strategy2 | **Not reproduced** | EYFP-labeled cells in 3 of 6 rats |
| fig4-collaterals-persist-strategy2 | Partial | BNST-L fails after dStr infusions |
| vsbc-little-collateral-labeling | Reproduced | 9 of 9 regions; NLOT in one rat |
| vsbc-low-in-infused-and-rhinal | Reproduced | Ent-L 13.4% against 15.7% for the mPFC |
| fig5cd-lacunosum-moleculare | Reproduced | only after I corrected my circles |
| vmh-intermediate-labeling | Reproduced | fragile: 16.2% against 16.4% for the mPFC |
| vmh-collaterals-md-bnst | Reproduced | all 16 readings agree |
| fig5hi-bnst-medial-vs-lateral | Reproduced | 2 of 3 rats |
| fig5g-vmh-cea-labeling | Reproduced | highest share outside the stria |
| mixed-anova-site-and-location | Partial | infusion site p = 0.18; the other two effects are significant |
| nonparametric-site-and-location | Reproduced | all three tests |
| fig3-twelve-of-eighteen-regions | Partial | 9 regions, 7 of the paper's 12 |
| fig3-seven-of-eighteen-corrected | Not reproduced | 2 regions |
| fig6-multiple-labeled-neurons | Reproduced | all three kinds, above chance |
| fig7a-nlot-mpfc-nac | Not reproduced | 53.6% (paper 25%) |
| fig7b-nlot-mpfc-dstr | Not reproduced | 46.0% (paper 41%), just outside tolerance |
| nlot-collateralization-pooled | Not reproduced | 34.6 and 42.1% (paper 23 and 24%) |
| fig7c-ipac-mpfc-nac | Not reproduced | 57.8% (paper 46%) |
| ipac-collateralization-pooled | Not reproduced | 42.2% (paper 28%) |
| table1-first-stream-pairs | Not reproduced | 3 of 18 percentages within tolerance |
| figs4-branching-more-in-bl | Partial | BL highest in 6 of 6 rats; Kruskal-Wallis p = 0.185 |
| first-stream-cells-anterior-bl | Reproduced | by number of cells; the share alone gives a partial result |
| fig7d-vmh-bnst-cea | Not reproduced | 17.4 and 14.6% (paper 37 and 1%) |
| fig7e-vmh-bnst | Not reproduced | 15.2% (paper 35%), about chance level |
| fig7f-cea-bnst | Not reproduced | 20.9% (paper 8%) |
| figs5-branching-more-in-bm | Partial | one rat of two |
| third-stream-cell-distribution | Blocked (`other`) | cell bodies cannot be resolved at 4X |
| figs1-serotype-somatic-labeling | Blocked (`data_missing`) | no AAV9 rats |

**Two corrections came after I had seen first results, and they moved three claims to reproduced.** The notebook shows the results before and after.
- **Section background:** it included bare glass beside torn edges. Fixing it moved the reciprocal and vsbc-low claims up from partial.
- **Hippocampal circles:** some of the first ones were off their layers. Placing them again moved fig5cd up from not reproduced. I looked at them because that claim had failed.
- **Extent of the recheck:** I then rechecked 12 other circles with extreme values, but not the rest.

## 2. Dataset, assumptions and questions
**Major problems**
- No section has an antero-posterior level, and no region outlines are given.
- 14 slides of sub-ATI3 and sub-OU24I8 are stored at about a third of the size but state the full-size pixel scale.
- Confocal pixel size differs between the sidecars (0.478 µm) and the TIFF tags (0.621 µm) for six rats. I could not settle which is right and used the tags.
- The AAV9 and survival-time rats are missing.

**Minor problems**
- Confocal stacks are flattened, and some were made from 2, 4 or 5 slices where three are stated.
- `participants.tsv` lists 8 of 29 rats and disagrees with the README on the sex of sub-ATI3.
- One confocal channel file is missing.
- Two rats are labeled in both hemispheres, which is not stated.
- Two rats lack regions that the 18-region analysis uses.

**Main assumptions**
- Fibres are found with a ridge filter, in circles placed by eye.
- Strategy 2 is scaled by BLA brightness.
- Cells are soma-sized blobs, and two tracers share a cell when their blobs lie within 7.5 µm. This distance changes the overlap percentages by a factor of two or more, and 9 to 21% of cells overlap by chance in the Figure 7 counts.

**Questions for the paper's authors**
1. Which ImageJ function, threshold, normalisation, weighting and region outlines were used?
2. How were cells detected, and how was overlap decided?
3. What were the units and blocks of the statistical tests, and where does 0.0052 come from? The printed p of 0.028 does not follow from F = 4.08 with 20 rats (0.020).

I asked no reader questions.

## 3. Points where the protocol was unclear
1. **Images:** it assumes NWB files. I streamed parts of the TIFFs by range request.
2. **Hand annotation:** it has no rules for it. I put the placements in their own file, marked as assumptions.
3. **Errors found after seeing results:** it does not say how to handle them. I corrected them, disclosed it and kept both results.
4. **Outcome that depends on an unnamed parameter:** it does not say when to block. The claims file asks for a choice fixed in advance, so I judged on that and showed the full grid.
5. **Combining readings:** "the outcome they all give" conflicts with criteria that say "under one reading". I followed the criterion.
6. **Unresolvable objects:** no `blocked_by` value covers objects that cannot be resolved in readable images. I used `other`.
7. **Absence claims:** it gives no guidance on false positives. I used several thresholds, label colour and inspection.
8. **Missing regions:** neither the protocol nor the claims file covers rats without a region. I used complete rats and showed two alternatives.

## 4. Runtime and failures
The notebook takes 7.2 minutes, and the work ran from 04:56 to 06:35 UTC. During development the cell detector crashed on channels with zeroed backgrounds, which I fixed. No cell fails in the final run.
