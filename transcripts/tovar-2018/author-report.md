The attempt on Tovar et al. (2018) is written, passes the entry checks and runs from a clean environment. The verifier's handover package is built. Of 53 claims, 27 are reproduced, 10 partially reproduced, 8 not reproduced and 8 blocked. The examples with a printed electrode map match closely, but most outcomes over many signals rest on an assumption.

## 1. Outcomes

`*` marks the 26 outcomes that rest on an assumption.

| Outcome | Claims |
|---|---|
| Reproduced (27) | propagation-signals-in-every-recording\*, fig1c-f9-f10-offset, fig1d-latency-range, fig1d-next-occurrence-longer, consecutive-electrode-interval\*, fig1-example-velocity, fig1f-first-electrode-peak-scaled\*, fig2a-signals-per-recording\*, fig2b-electrodes-per-signal\*, spike-count-reduction\*, fig2d-firing-frequency\*, fig3a-cooccurrence-count, fig3c-latency-grows-with-distance\*, fig3c-mean-velocity\*, fig4b-temperature-example, fig4b-linear-fits, fig6c-ttx-amplitude-unchanged\*, ttx-array-isi, fig6de-ttx-example, detection-falls-with-amplitude\*, fig7b-emergence-and-elimination, fig7b-components-differ, fig7c-d6-always-first, fig7d-d6-amplitude-increase\*, fig7g-d6-spike-narrows, fig7h-latency-falls-then-rises, fig7h-f11-stable\* |
| Partially reproduced (10) | fig1c-invariant-order, fig1c-first-electrode-waveform, fig1e-first-electrode-largest\*, doubled-spacing\*, fig2e-sorting-efficiency\*, fig3a-averaging-reveals-electrodes\*, averaging-expands-signals\*, ttx-single-neuron-isi\*, fig7b-stable-electrodes, fig7e-expansion-contraction\* |
| Not reproduced (8) | fig1b-cooccurrence-count, fig1d-latency-cv, fig1f-shallow-amplitude-decline\*, electrodes-affected-share\*, fig4c-five-percent-per-degree\*, fig6f-ttx-slows-propagation\*, fig7f-signal-lifetimes\*, lost-signals-do-not-return\* |
| Blocked, `data_missing` (7) | fig2c-share-per-electrode, ipsc-neurons, fig4b-control-slope-flat, fig4c-temperature-resolved, fig5-axon-morphology, ttx-20nm-silences, ttx-temperature-sensitivity-unchanged |
| Blocked, `methods_underspecified` (1) | ttx-burstiness-index |

- **Closest matches:** the Figure 4B slopes are 0.145 and 0.246, against 0.147 and 0.246 in the paper. The pooled spike intervals are 79.5, 21.7 and 19.0 ms, against 78.6, 21.9 and 19.0.
- **Fragile passes:** `fig2a-signals-per-recording` passes by 0.005 of a signal. `fig3c-mean-velocity` passes only because large positive and negative velocities partly cancel.
- **Failures that say little about the paper:** `fig4c-five-percent-per-degree` and `fig6f-ttx-slows-propagation` fail because the rule for which electrodes carry a spike also lets in small unrelated dips. Outlier-resistant variants give 5.6% per degree (paper 5.2), and TTX slopes with medians of -0.13, -0.20 and -0.35.

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Array type:** all 23 files name an array with 200 µm between electrodes, where the paper states 100 µm (major).
- **"Hour 25":** this recording starts 15.0 h after hour 0 by the files' own start times (major).
- **Missing recordings:** several recordings behind the examples are not deposited, including the second one at 30 °C (major).
- **Minor:** one electrode saturates in one recording, and the data description has six wrong file names and two listed pairs with few co-occurrences.

**Assumptions**
- Signals are found by a rule adapted from the paper's code, because the authors found them by eye.
- Where its two readings disagree, I adopted the one whose signal size is closest to the paper's.
- Electrodes count as carrying a spike above six times the expected noise of the average.

**Questions for the paper's authors**
1. How were signals enumerated?
2. Which averaged electrodes were counted and fitted, and were outliers removed?
3. What is the burstiness formula, and how was it applied across electrodes?
4. Which recording is Figure 1, and were events excluded?

I asked the readers nothing, as I found no misreading in the claims file.

## 3. Protocol points

1. **Partial outcomes:** some criteria give no rule for a partial result. I used "partially reproduced" when one of several conditions held, and "not reproduced" when a single condition failed.
2. **Conflicting readings:** the claims file says "either reading" for some claims and nothing for others. Where it is silent I adopted one reading for all of them.
3. **A named reading that fails its own control:** the protocol does not cover this. The electrode rule fails even between two control recordings. I kept the outcome it gives and showed the variants beside it.
4. **Index electrode:** the claims file defines it in two ways. I used the signal-finding definition and showed the other as a variant.
5. **`measured` field:** it cannot leave out one expected value. For `ttx-array-isi`, where only one of the two cultures is deposited, I omitted the field and put the values in the notes.
6. **Method defined only in a paywalled citation:** the protocol does not say how far to search. I checked the abstract, a later preprint (its text was not complete) and the code, then blocked the claim.
7. **Undeposited examples:** it is unclear whether data the archive never promised counts as `data_missing`. I recorded it as major and said that the archive presents the deposit as examples.

## 4. Runtime and failures

The two clean runs took 8 and 9 minutes, using about 6 GB in the largest process. One early development run stopped on my own range check, because a saturated electrode reached the converter's limit. I fixed the check, and nothing failed in the final run.

The working tree also shows untracked sandbox placeholders such as `.bashrc`, `.mcp.json` and `scripts`. Only `attempts/tovar-2018-01.yaml` and `entries/tovar-2018/` should be committed.

Sources for the burstiness search:
- [Kumbhare and Baron 2015, PubMed](https://pubmed.ncbi.nlm.nih.gov/25256642/)
- [Kumbhare and Baron 2015, ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0165027014003409)
- [bioRxiv 806653](https://www.biorxiv.org/content/10.1101/806653v1.full)
- [Probabilistic characterisation of firing patterns](https://www.sciencedirect.com/science/article/abs/pii/S0165027018301365)
