The round-2 revision is finished. No outcome changed and none is proposed for change, so nothing needs a third round. The totals stay at 31 reproduced, 14 partially reproduced, 4 not reproduced and 2 blocked. All three notebooks passed a clean run, the entry check gives 0 errors, and nothing is committed or pushed.

## The one disagreement: `patchseq-ne-identity`
This stays partially reproduced, and the disagreement is recorded.
- **Counts:** the verifier saw Dbh in 64 of 64 libraries where my text said 60. The code had not changed, but the gene sequence came unpinned from Ensembl. It is now read from a fixed genome assembly and checked against a hash. Dbh is back to 60 of 64 libraries, and all four markers to 58.
- **Cause:** not established. If the repeats inside the gene are left in, every library appears to have Dbh, so a sequence with some repeats unmasked is a possible cause. That run's sequence was not kept, and I could not reproduce its counts.
- **Reading:** all four markers is now named as the adopted reading, citing the Methods. Dbh alone gives the same outcome.

## Corrected or added
- **`fig5g-switch-dorsal`:** the verifier was right that spike amplitude was over-credited. On the authors' units R² goes from 0.118 to 0.153 with choice side and its interaction, and to 0.168 in the authors' own regressions. "Not found" is now limited to the Methods' regression, and the text says the code's regressors would give a partial result.
- **`figs15t` and `figs15q`:** the first now names its assumption (the cut on ISI violations). The second gives the missing 0.494 and says only the pooled value is outside tolerance.
- **Smaller text points:** I corrected the count of cortex-projecting units, the windows run for `figs15t`, the untested noise inference, the third change from one session, and the 18% of shuffles.
- **`reward_delay` finding:** the notebook now prints the session and count, which is 5 of 395 trials with a value, not 5 of 434.
- **Record:** round 2 is recorded for all 51 claims. The round-1 gaps are filled: B7, B15 and the `axon-density` reason.

## Not done
- **MapMyCells reading of cell identity:** it needs all reads aligned to the genome.
- **1.5 s Methods windows for `figs15t`:** not run; I corrected the record, which had said they were.
- **Amplitude effect for ignore responses:** not separated from the authors' removal of drift periods, because the files lack the data.
- **New reader questions:** none, since the two points the verifier raised about the claims file were already asked.
