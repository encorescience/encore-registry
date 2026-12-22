# Round 2 revision of meijer-2020-01

## Outcomes
No outcome changed and none is proposed: 26 reproduced, 12 partially reproduced, 14 not reproduced. The verifier agreed with 51 of 52. The entry was re-run in full (both notebooks pass), its checks give 0 errors, and the conclusions match the new numbers.

**The one disagreement:** the verifier would call `fig5f-audiovisual-reportability-stronger-in-al` partially reproduced. I kept "reproduced", because the protocol takes the outcome from the claim's own seed (corrected p = 0.038).

The new evidence favours the verifier on what this analysis usually gives:
- **100 further random draws:** 22 reproduced, 69 partial, 9 not reproduced.
- **20,000 shuffles in place of 500:** partial (p = 0.12).

The conclusion, summary, README and record all say so.

## Corrected
- **Figure 2E and S2H–I text (`fig2e`, `figs2hi`):** some fits shift slightly between processors, so the text now gives values that hold on either run. `figs2hi` is described as close to a coin flip against partial.
- **Finding 21:** narrowed to leads of AL, as the verifier asked.
- **Finding 9:** now says at least nine claims change with the hit-neuron rule.
- **Smaller wording points:** all the other sentences the verifier flagged are fixed, and the README now marks seed-sensitive outcomes.

## Added
- **Hit neurons:** how often another random draw changes each outcome, and how each outcome depends on where the recording days are cut.
- **Day cuts:** repeated for more results, including Figure S4H–K, Figure S5A–D and decoding within days.
- **Data descriptor:** the passages behind findings 1, 5 and 6 are now printed.
- **Record:** the round 2 verification. No finding is rated critical, so there was none to review.

The day cuts turned up one new result. For audiovisual trials in Figure 5H, decoding within days depends on how the days are cut, so I corrected that conclusion and finding 15. The main outcome uses joined days and is unaffected.

## Not done
- **Some per-day results under other day cuts:** Figures S2G–S2M, the behavioural thresholds, and the second matching hit-neuron rule were not repeated. The notebook says so.
- **Reduced decoder runs (Figure S5):** unchanged, to limit run time, and stated as a deviation.
- **Question for a reader:** none added, as the verifier found no misreading that changes a test.
