Round 1 of the review of `schwab-2020-02` is answered and recorded. Two outcomes changed. The clean run passed (5 and 30 minutes), the entry check gives 0 errors, and nothing is committed.

The 47 claims now stand at 28 reproduced, 10 partially reproduced, 8 not reproduced and 1 blocked. 19 outcomes rest on an assumption and 3 depend on the random seed.

## Outcomes that changed
- **`ccf-sensitivity`: not reproduced → reproduced**, as the verifier gave it.
  - The width of the imposed correlation now comes from the deposit alone. At each deposited pair's own coincidence count, 4 lags gives the stored c0 (median log ratio 0.000).
  - It is a narrow pass: the first value is 18.15% against a limit of 18.09%, and one extra seed would make it partial. I already knew the 4-lag results when I changed the rule, and the record says so.
- **`figs12-gpi-gpi-synchrony-low`: not reproduced → partially reproduced.** One "pair" was a single neuron listed twice. Without it, 10.6% of pairs are significant, which is inside tolerance.

## Corrected
- **Action potential width:** my search window cut off some troughs, which lie about 0.7 ms after the stored spike times. The outcome holds, but now under a different width definition: the maximum after the minimum.
- **Burst rule:** it is now justified by Legendy and Salcman's definition, not by the durations it produces.
- **A critical finding overstated its effect:** it said every pair with the duplicated neuron counts twice. The neuron only forms a pair with itself and counts twice among single units.

## Added
- **Onset detection:** run on the deposit's own functions, it finds 555 of 567 stored increases and 277 of 312 decreases. At least 96% of those are within 1 ms.
- **Trend period and interval functions:** a table shows the eight claims whose outcome depends on these choices.
- **Noise correlations:** a two-sided test on the deposit gives exactly the printed p-values, although the Methods describe a one-sided one. 000947 fails both.
- **Missing pairs:** the paper's unit list can form only 374 pairs, but the deposit holds 433.
- **VLa decrease after pauses:** it disappears when shuffled events are kept inside rest periods. The outcome stays partial, but the evidence is now called weak.
- **Other checks:** the pair claims also run on 000947's own units, and all 254 pre-MPTP files are confirmed to hold no stimulation or mapping data.
- **Records:** three new findings, and four questions for a reader in `questions/schwab-2020.yaml`.

## Not done
- **The authors' exact rules** for excluding noise correlations and detecting bursts are still unknown. They stay as questions for the authors.
- **35 stored decreases** are not recovered by the detection code, and I did not find out why.
- **`summaries/schwab-2020-01.md`**, from an earlier attempt, was in the checkout although this attempt is meant to be blind. I did not open it, but `tools/blind.sh` may need to remove it.
