The round-2 revision of `bullock-2026-01` is finished. The final `entry.py all` run gave 0 errors and took 344 s. Nothing is committed.

## Outcomes
No outcome changed and none is proposed for change. The verifier agreed with all 52: 9 reproduced, 5 partially reproduced, 10 not reproduced and 28 blocked. No finding is rated `critical`, so the round has no `findings` entries.

## Corrected
- **`fig2c-su-inc-dec-counts`:** using the t-test and not the bootstrap is now listed as an assumption.
  - With the Methods' drift removal, the bootstrap would give a partial result.
  - The Methods describe only the t-test, and in the authors' script the bootstrap is commented out. The bootstrap also types 42% to 70% of units with no response as responding.
  - I added a question for the paper's authors as finding 11.
- **LFP peak-time claims:** both results now say that they rest on the published code's version of the sliding-window test, and what its false alarms cost.
- **`fig2b-lfp-positive-only`:** the lowest coefficient is -0.035, not -0.026.
- **`fig4-su-noise-decoding`:** the comparison with chance is corrected.
- **Other wording:** I fixed the remaining sentences the verifier flagged, and the caveat about DM1037's unconfirmed clock now covers both unit claims. The round-1 text now names the three criteria the verifier called open to dispute.

## Added
- **Decoding at the paper's lambda:** the record claimed this had been run, but it had not. It is now run for units and LFP at five seeds, and it supports the same outcomes.
- **Printed checks:** the ranges of the undescribed audio columns, the counts behind `fig3f-su-anticorrelated`, and the evidence for findings 1 and 2 in their own cells.
- **A result the verifier did not ask for:** under the published code's test, one LFP site typed as increasing (DM1037 Lc) also falls significantly below baseline 1 to 2 s after speech onset. `fig2b-lfp-positive-only` still meets its criterion, and the notebook and record now report the dip.

## Not done
- **Blocked claims:** `fig3f-su-anticorrelated` and `noise-coding-more-common-in-units` stay blocked because they depend on a blocked claim. The verifier agrees. Their notes say what the data would show.
- **Reader questions:** I added none, because the verifier found no misreading of the paper that changes a test.
- **DM1037's clock:** it still cannot be confirmed from the deposited data.
