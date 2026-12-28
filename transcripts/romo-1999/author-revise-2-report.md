Round 2 is recorded and no outcome changed: 6 reproduced, 2 partially reproduced, 1 not reproduced, 14 blocked. I re-ran the entry in full: it passes with 0 errors, in about 7 minutes, and the conclusions match the new numbers.

**Outcomes**
- The verifier agreed with 22 of 23 outcomes. It now accepts the block on `setb-timing-groups`.
- It still disagrees on `setb-encodes-base-not-motor` and would record it as reproduced. I kept it blocked, because the protocol blocks a claim that depends on a blocked one and the claims file lists that dependency.
- I agree with the verifier's numbers on that claim. The record and README state the disagreement, and I made no `proposed` change because the rule decides it, not the analysis.

**Corrected**
- **Shuffled time course (`fig3g`):** the sentence saying the shape is absent in shuffled data was wrong, and by more than the report found.
  - Averaging five shuffles had smoothed the curve. Taken singly, three of five shuffles of the pooled neurons also meet the partial mark.
  - The criterion doesn't compare with chance, so the outcome stays.
  - The support is now the average neuron count per second. It falls by 25.8 and rises by 72.2, against at most 6.5 and 5.1 in any shuffle.
- **Monkeys:** "Two of the paper's four monkeys" is gone. RR014 is probably the paper's fourth monkey, and whether RR015 is one of the four is not known.
- **Smaller wording points:**
  - The README has the missing "with the claim's seed" and both chance-rate ranges.
  - The text says where the kernel cut and empty trials matter, and that 0.624 lies inside the tolerance.
  - The record says that the round-1 cell numbers refer to the round-1 notebook.

**Added outputs**
- Each shuffle of the `fig3g` time course is shown separately.
- The rows where RR014's late share fails are printed; in both cases it is seed +1000, never the claim's own seed.
- The stimulus pairs of the other runs are printed, which backs the 20 Hz statement in finding 5.

**Not done**
- The README still says "about seven minutes", because this run printed 6.6.
- I added no question for a reader, since the verifier found no misreading in the claims file.
- No finding is rated `critical`, so the round has no findings to record.
