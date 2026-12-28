Round 2 of the review of `schwab-2020-02` is answered and recorded. The clean run passed (3 and 18 minutes), the entry check gives 0 errors, and nothing is committed.

## Outcomes
**No outcome changed.** The verifier agreed with all 47: 28 reproduced, 10 partially reproduced, 8 not reproduced, 1 blocked.

**Five changes are proposed for round 3.** The paper doesn't say what its interspike-interval (ISI) functions hold before a trial's first spike and after its last. I had assumed the whole spike train.

I found the rule that recreates the deposit's stored ISI functions from its own spike times (median r 1.00000). It uses only spikes inside the window and fills the gaps with the mean interval. Applied to every claim on detected changes, with the 700 ms trend from the Methods kept, it moves these five:

| Claim | Now | Proposed |
|---|---|---|
| `increases-most-common` | partially reproduced | reproduced |
| `figs6b-form-consistent-across-directions` | partially reproduced | reproduced |
| `increases-nominally-more-in-vla` | not reproduced | partially reproduced |
| `figs8df-ten-percent-latencies` | not reproduced | partially reproduced |
| `figs9-latency-magnitude` | not reproduced | partially reproduced |

- **How it was found:** the rule came from comparing functions, not outcomes. I did see its effect on the claims before proposing, and the record says so.
- **`fig3c-vla-decr-lead-gpi-incr`:** 000947 gives the paper's lead of VLa decreases (-108 against -59 ms, p = 0.017) only when the deposit's longer trend is used as well. No change is proposed there.

## Corrected or added
- **Core-finding sentence:** rewritten to name the 10%-onset result, where VLa decreases follow GPi increases by 20.5 ms, and the cases where the overall lead is lost.
- **Assumptions:** now 21 outcomes. Three were added, including `figs12-gpi-gpi-synchrony-low` as asked. `latency-no-direction-difference` was removed because neither choice changes it.
- **`table1-ap-width`:** the deviation now says the pairing was changed after its results were seen.
- **`fig5-vla-decrease-after-gpi-bursts`:** the unbiased surrogates now run under five seeds. Only a 6 to 20 ms crossing near 780 ms remains, so it stays partial on very weak evidence.
- **Critical findings:**
  - Finding 1 is lowered to `major`, as the verifier rated it.
  - Finding 2 stays `critical`; the quality column is now printed and doesn't mark the duplicate units.
  - Finding 3 loses the clause the deposit contradicts.
- **Also new:** a finding asking the authors about the ISI rule, and a reader question on which pairs `ccf-sensitivity` means.
- **Smaller points:** the other unsupported sentences in the report are corrected.

## Not done
- **Main burst analysis:** it keeps the original surrogates, with the unbiased version shown as a variant.
- **59 extra pairs in the deposit:** still unexplained. Counting pairs once per file gives 390, not 433.
- **35 stored decreases:** the detection code still doesn't recover them.
