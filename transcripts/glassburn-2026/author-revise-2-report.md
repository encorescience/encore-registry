The round 2 revision of `glassburn-2026-01` is finished and no outcome changed: 31 reproduced, 2 partially reproduced, 1 not reproduced, 12 blocked. The verifier agreed with all 46, and I proposed no changes, so no third round is needed. The final clean run passed in 314 s with 0 errors. Nothing was committed or pushed.

## Points that bear on a conclusion
- **Onset latency (`figa5c`), kept as not reproduced:** the result depends on two outward cells, LG361_2_11f and LG360_2_5nf.
    - Both have an inward dip just before the outward current. No other response has an earlier deflection of the other sign that large.
    - Timing both at the dip gives P = 0.050, and leaving them out gives 0.074. Under the adopted onset rule, either would make the claim reproduced.
    - 16 of 24 onset definitions still give P < 0.05 under either treatment. The conclusion, notes, summary and question to the authors now say this.
- **Evoked rate by projection (`figa4n`):** I withdrew the exception that gave P = 0.050 and 0.048. Its rule followed an offset of amplifier channel 1, not injected current. With only the cells whose current changed, P is 0.543, or 0.799 without the highest cell.
- **Truncated recordings:** the recording from -60 mV must now reach a positive step, which changes the file used for two cells.
    - `figa2h` now has 20 and 12 cells, with P = 0.468.
    - The PV+ rate from -60 mV is 121 Hz, still outside the tolerance.
- **Post hoc model (`fig2h`):** the text now says the authors used more than one model.

## Other corrections
- I fixed the unsupported sentences the verifier listed. The puncta recount now starts at plane 24, the best match of all starts.
- The parts missing from three round 1 reasons are restored.
- I added one minor finding on the channel offset, at the end of the list.
- Round 2 is recorded for all 46 claims. No finding is rated critical, so none is listed for that round.

## Differs from the verifier
I count 11 of the 35 `figa4n` cells with a current change below 5 pA, where the verifier counted 8. Its figures came from a rounded table, and some changes are 4.9 pA. Both versions are shown, and the outcome holds under each.

## Not done
- **No question for a reader:** the verifier found no misreading that changes an outcome.
- **Run time:** the README now gives 5 and 8 minutes from two runs, because the verifier could not check the earlier figure of 9.
