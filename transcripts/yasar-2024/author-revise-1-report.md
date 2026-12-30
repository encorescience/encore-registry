# yasar-2024-01: revision after verifier round 1

**No outcome changed.** The verifier agreed with all 40: 15 reproduced, 7 partially reproduced, 4 not reproduced and 14 blocked. `python tools/entry.py all entries/yasar-2024` passes with 0 errors (notebook 169 s), and I updated the conclusions to match the new numbers. Nothing is committed.

## Added or corrected
- **One rat only (problems 1 and 2).** Conclusions now say "Rat 2 alone".
  - The three-month tracking miss is weak evidence (binomial p = 0.43).
  - The negative ripple result covers Rat 2 under reading (a), not the paper's general sentence.
- **Session boundaries (problem 10).**
  - No 60 s bin starts exactly on a boundary, but one straddles each.
  - Without those bins the median ensemble lifetime is 2 days, not 4. Dropping as many bins inside sessions changes nothing.
  - Ensembles are still shorter-lived than their neurons. The criterion follows the paper's code, so the outcome stays.
- **Duplicate ripples (problem 11).**
  - Of the 190 close pairs, 187 join the two blocks of the list, so they are probably the same events.
  - Merging them moves the short-lived group's median activation from 26.5 to 23.1, outside the tolerance. The difference between the groups remains.
- **Silent ensembles.** Detectable members fall to between 38 and 63% in the four long gaps, so silence can't be told apart from lost units.
- **Cell-attached unit (problem 4).** Rat 2 has no matching unit in retrosplenial cortex. A single 7.88 MOhm reading exists in Rat 1 (day 68, contact 131), which could be chance. The claim stays blocked.
- **Smaller points.**
  - The 32.5 footprint variant is shown.
  - The paper's code lines are quoted.
  - Caveats were added on impedance stability and the Figure 5b p-values.
  - The conclusion cell that leaked into the handover is now removed.
- **Record.** Round 1 is recorded for all 40 claims. Finding 4 is extended, and there are two new findings about the paper: 18 (boundary bins) and 19 (the "months-long" lifetimes, where the longest inter-areal one is 35 days).
- **Questions for a reader.** I asked two, in `questions/yasar-2024.yaml`: the exchanged rat labels, and the untested "months-long lifetimes" statement.

## Not done, and why
- **Source Data:** still not fetched (the publisher returned 503, Europe PMC timed out). It might open some blocked claims.
- **Rat 1:** its spikes and ripple times are not in the record, so its units can't be recomputed or its ripples merged.
- **The printed 2.9 threshold (problem 7):** no reader question, because the claims file copies the paper correctly. It is already finding 10.

## For the registry's maintainers
The `LONG_LITERAL` pattern in `tools/entry.py` slows down exponentially on lists of about 25 two- or three-digit numbers, and made this entry's check take over 20 minutes. I split the two day lists into shorter rows with the same values, and the check now takes 9 seconds. I did not change the tool.
