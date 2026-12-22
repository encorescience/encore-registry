The round-2 revision of `zhao-2024-01` is finished. The entry re-ran cleanly with 0 errors in about 30 seconds, and the record passes its schema. I committed and pushed nothing.

## Outcomes
No outcome changed, and I proposed no changes. The counts are still 30 reproduced, 1 partially reproduced, 2 not reproduced and 2 blocked, with seven resting on an assumption. The verifier agreed with all 35.

## Outputs added to the notebook
- **Duplicate sessions:** all ten files with values per session are now compared, not only Fig3F. No session appears twice.
- **Dwell times:** steps from 5.84 to 5.94 s put all three means within the printed spreads. The deposit shows 5 s, and no whole number of 0.5 s frames falls in that range, so the outcome stands.
- **Circular Median test:** the claim that it is conservative is now computed. For two independent groups of 15, chance gives p < 0.05 in 2.7% of cases and p < 0.01 in 0.28%. Fisher's test gives the same rates, so its p-value no longer counts against the point. The sleep-angle result is now called marginal.
- **Smaller outputs:** these are the last frames of the Fig1G epochs, a search of the README for units, and a separate cell for the missing session identifiers.

## Text corrected
- **Granger directions:** the arrows of the printed Fig. 4f are now stated as evidence against the labels we assume. This is in the notebook, in both results and in both outcomes' deviations.
- **Findings 5, 7, 10, 11 and 15:** these are corrected. Finding 11 had wrongly said that only one paired test gives P < 0.01 in every area.
- **Notebook and README:** the data check now names the three pairs of files that disagree. The Summary and the README are corrected to match.
- **Round-1 reasons:** the wording I had cut or changed is restored, with the verifier's marks on problems 1 and 2.

Round 2 is recorded for every claim, along with the verifier's agreement that finding 2 is `critical`.

## Not done
- **Questions for a reader:** I added none, because the verifier found no misreading in the claims file that changes an outcome.
- **Open points for the paper's authors:** the deposit cannot settle how unclassified time was counted in four of the Fig3E sessions, or the Viterbi dwell times of 14 sessions. Both questions are in the record.
