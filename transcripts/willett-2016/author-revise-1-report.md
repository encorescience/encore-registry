The round-1 revision of `willett-2016-01` is done. The entry's check and clean re-run pass, and I checked the revised conclusions against the new outputs. Nothing is committed.

## Outcomes
- **Changed:** `table1-no-spontaneous-firing` goes from reproduced to partially reproduced, as the verifier judged. None of the 27 neurons with a 0 nA recording fired. The criterion names all 62, and the other 35 have no such recording.
- **Totals:** 21 claims are reproduced, 2 partially reproduced and 1 blocked, which matches the verifier's count.

## Corrected or added, by report point
- **B1, male minority:** the text about dropping any three males was wrong and is fixed. The evidence now rests on elevations. Only 9 of 165 sets of three males remove that effect, and each contains at least two of the three high males.
- **B3, fragility:** the overall claim now names the three properties that a single neuron can push below p = 0.05.
- **B4, FI slopes:**
  - A new table compares each filed slope with the paper's range rule.
  - It showed that 11 neurons, not 10, rest on misaligned firing rates. The corrected variant now gives p = 0.118 (it was 0.144).
- **B5, sag index:** the notebook now says the paper's definition cannot be tested for the other 35 neurons.
- **B6, mEPSC by animal:** the caveat is now in each mEPSC section, with values regrouped by matched neuron (p = 0.429, 0.986 and 0.736).
- **B7, Figure 4C test:**
  - The notebook now warns that steps from one neuron are not independent.
  - With sex shuffled between neurons, the observed differences have p = 0.158 (slopes) and 0.147 (elevations). The outcome still follows the criterion.
  - Leaving out single neurons removes the slope effect for 10 of 27, and never the elevation effect.
- **B8 to B11:**
  - Every Table 1 statistic is now listed beside the printed one.
  - The sag index mismatch comes from rounding.
  - The mEPSC difference from Table 2 is stated.
  - Temperature does not differ by sex (p = 0.218).
  - Both README files and the column headers are printed.

## Disagreement with the report
B4 supposed that the recomputed slope in sheet 14d29033 starts from a step with no spike. It starts at 0.025 nA, the first current with a spike. The record says so.

## Not done
- **mEPSC shift:** it cannot be confirmed, because the per-neuron sheets hold no mEPSC values.
- **Paper's F of 11.61:** it cannot be recovered without the missing 35 step tables.
- **Reader questions:** none added, as the verifier found no misreading in the claims file.
