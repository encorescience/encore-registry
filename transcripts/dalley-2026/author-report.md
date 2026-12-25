The attempt on DANDI:002018 is finished: entry, attempt record and handover package are written, and the entry check gives 0 errors. Of the paper's 100 claims, 40 are reproduced, 9 partially reproduced, 8 not reproduced and 43 blocked. The dataset holds only 163 of the paper's 1044 recorded cells, and none of its 15 L5 ET cells.

I added one link claim, that the files are the paper's cells, and it holds. I committed nothing and did not verify my own work.

## 1. Outcomes

**On the dataset's recordings** (`recordings.ipynb`; 65 claims, 16 of which also need outside data)

| Outcome | Claims |
|---|---|
| Reproduced (7) | fig2e-ephys-top-features, fig2f-fastest-firing, figs5e-np-accommodation, fig2f-l6it-slowest, fig2e-passive-subclass, fig5h-np-excitability, fig7e-l5it-rin-sag |
| Partially (8) | figs3-subclass-drives-ephys, figs10c-np-latency, figs5h-across-l2-l3, fig3g-l2it1-2-excitability, figs10f-l5it-ephys-heterogeneity, figs11f-l6it-adaptation, fig7f-rin-basal-length, figs12-rin-apical-length |
| Not (7) | fig2f-l6b-ap, figs5g-l23-widest-range, figs8b-l2-l3-ephys, fig5h-l5-firing-features, figs10d-np-ap-depth, figs10d-l5it-depth-ap, fig6f-l6-passive-types |
| Blocked, `data_missing` (43) | See the next table |

| Why blocked | Claims |
|---|---|
| Composition of the paper's sample | fig1c-supertype-coverage, fig1d-lobes, res-acute-culture |
| No L5 ET cells | fig2c-ephys-classifier, figs5d-depth-removed-ephys, fig5d-l5-subclass-classifier-ephys, fig2f-l5et-sag, fig2e-rheobase-3-4-fold, fig2e-l5et-signature, res-l5et1-et2-no-difference, fig7e-tau-conserved, fig7e-l5et-rin-sag, figs12-l5et-rin-length |
| Too few cells per type | figs6c-l2-classifier-ephys, fig3m-l3-ephys-top-features, fig3m-l3-updown-ratio, figs6d-l3-burst, fig4e-l4it4-broad-ap, fig4e-l4-ap-kinetics-top, figs9d-l4-classifier-ephys, figs10b-l5-supertypes-harder-ephys, figs5g-l4-discriminability-ephys, figs5g-car3-np-ct-discriminability, fig5h-l5it-fi-slope, fig6f-l6-passive-top, fig6d-l6-classifier-ephys, figs8a-sag-depth, figs8a-rmp-interaction |
| Too few cells with a reconstruction | fig2c-me-classifier, figs5b-same-cells-classifier, figs5d-depth-removed-morpho-me, figs5g-l4-discriminability-m-me, figs6c-l2-classifier-m-me, figs9d-l4-classifier-m-me, fig5d-l5-subclass-classifier-m-me, figs10b-l5-supertypes-harder-m-me, fig6d-l6-classifier-m-me |
| Potassium currents and channel genes | figs5f-k-currents-subclass, fig4g-l4-k-current, fig4g-ik-ia-l4it1-2, fig4g4-ia-downstroke, fig4g5-kcnd-downstroke, figs10c-np-a-type |

**On the authors' published tables** (`published_tables.ipynb`; 35 claims)

- **Not reproduced:** fig7c-l5it-l1-reach
- **Partially reproduced:** res-morphology-no-covariate-effect
- **Reproduced:** the other 33. These use features the authors computed, so they check the paper's statistics, not its measurements.

Most "not reproduced" outcomes say little about the paper. For most of them, random samples of the same size from the paper's own table also usually fail; the notebook prints how often for each claim.

## 2. What I found

**The dataset**
- 881 cells are missing, and nothing says how the 163 were chosen.
- No file gives a cell identifier, type, depth or lobe. I matched files to cells by a rule I found from the numbers: the paper's cell id that follows the session id. Date, sex, age and donor then agree for all 163, and rheobase agrees within 1% for 98.8%.
- Only seven files hold nucleated-patch voltage clamp, and I found no patch area (I opened one of them to look).
- 41 files are sampled at 200 kHz, where the paper says 50 kHz. Every session description is "PLACEHOLDER".

**The paper and its code**
- Missing values were filled in within each subclass, which leaks the label the classifiers predict. On the paper's own table, accuracy falls from 0.895 to 0.756 when the filling ignores the label.
- The supertype column of `ephys_features.csv` is wrong for 958 of 1044 cells.
- The code applies the human layer 1 border to every species. That gives the paper's 60% of macaque L5 IT cells reaching layer 1; the macaque border gives 50%.
- The table's F-I slope and interval ratio do not follow the Methods.
- The claimed change of L5 IT spike kinetics with depth is not significant in the paper's own full table.

**Assumptions** (five outcomes)
- **Time constant** (fig2e-passive-subclass, fig6f-l6-passive-types): I used the IPFX definition.
- **Orexin** (figs11d-l6b2-orexin): I compared only with other glutamatergic supertypes, after the figure legend. Against all supertypes the claim fails.
- **Sweep criteria** (figs10f-l5it-ephys-heterogeneity, figs5g-l23-widest-range): I did not apply the Methods' sweep criteria, because the published table matches the recordings without them. With them, the first becomes not reproduced and the second reproduced.

**Questions for the paper's authors**
- How was the time constant computed, and what do the "combined" features combine?
- Which definitions of F-I slope and interval ratio were used?
- Which sum of squares does Figure S3 use?
- Which lobe test supports "no difference" in morphology?
- What was the comparison for "enriched" orexin receptor expression?
- Is the layer 6 classifier accuracy 86% or 0.895?
- Is L5 ET input resistance higher or lower than in mouse?

I had no questions for a reader.

## 3. Where the protocol was unclear

1. **Seeds.** It takes seeds from the claim, but the claims file fixes seed 42. I let 42 decide and show the five protocol seeds. Three outcomes are seed-sensitive: figs5g-l23-widest-range, figs5h-across-l2-l3 and fig2c-morpho-classifier.
2. **Small deposits.** It has no rule for when a partial dataset is too small to test a claim. I set minimum cell counts beforehand.
3. **A rule I added late.** I blocked figs8a-sag-depth and figs8a-rmp-interaction because fewer than 5 of 100 same-size samples from the paper's table pass even in part. I adopted this after seeing that check, and the record says so.
4. **Methods against published data.** It puts the Methods first, but does not say what to do when the paper's own table shows they were not followed. For the sweep criteria I followed the table, which departs from that order.
5. **Partial results.** Some criteria define no partial outcome. I used the protocol's general definition and said so each time.
6. **Composition claims.** It does not say how to treat claims about the paper's sample when the deposit is a subset. I blocked them and show the table's values.
7. **Link claim.** Its criterion can only be written after the matching rule is found, so it is not blind.

## 4. Runtime and failures

- The final clean run took 21.5 minutes: 15.5 for the recordings and 5.8 for the tables. The first is over the ten-minute aim and under the 60-minute limit.
- I ran everything twice, because I added the sweep-criteria dependence to the conclusions after the first run. The numbers were the same.
- No notebook cell failed.
- The quote checker lists 47 problems in the claims file. The ones I looked at are p-values read from figures, which the file says the checker cannot find.
