Round 2 is addressed. The entry re-ran and passed `tools/entry.py all` with 0 errors, and no outcome changed. Every number quoted before the revision came out the same.

## Outcomes
- **Counts:** 22 claims are reproduced, 24 partially reproduced and 7 not reproduced. The verifier agreed with all 53, and nothing is under `proposed`.
- **figs3-1-not-eye-movements:** this stays not reproduced. The text now says that both parts of the criterion must fail for that outcome. One trial decides the second part, and setting it aside would make the outcome partial.
- **Assumption flags:** `su-near-surround-lowers-fano` is now marked as resting on the additive offset, and `fig2e-per-neuron-surround` lists the offset as an assumption. The false statement about the offset on `fig5e-per-neuron-surround-no-effect` is corrected.

## Added outputs
- **Code's limit on the rate fits:** a `limit` column uses the code's 100000 evaluations, and `no_failed` leaves out single units 14 and 74. Neither changes the outcome of a claim. Without those two units, `su-size-at-lowest-fano` is partial in the sample of all tuned units but still reproduced in the units the code keeps.
- **MU 92:** its converged fit is now a column in the shared-variance notebook, and no outcome changes.
- **Median test:** it is now also checked for decreases, and gives p < 0.05 in 12 to 20% of cases without a change.
- **Stored baseline:** it is compared with every 400 ms window in every unit of both files, and none matches.
- **Largest change at 26 degrees:** this is now printed for every table.

## Corrected
- **Finding 4, near-copies in the multi-unit file:** now rated `critical`, as the verifier advised. The new check finds 28 near-identical units in five groups; the first version reported ten. None is among the 82 analysed units.
- **Text:** every sentence the verifier listed as unsupported or needing a qualifier is fixed. These include the fit descriptions, the baseline window, the response latency, the 80 to 90% range, the summary column heading and the run times.

## Not done
- **Lowest-error fits:** four outcomes would change with them. I kept the claim's own start, as the protocol asks, and the record and README say so.
- **Processor effect on the fits:** it was seen only between two earlier runs and is not shown in the notebook. Finding 27 now says that.
- **Questions for a reader:** none filed, because the verifier found no misreading of the paper that changes an outcome.

Nothing is committed or pushed.
