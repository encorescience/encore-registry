Round 3 of `schwab-2020-02` is applied and recorded: the verifier agreed with all five proposals, so all five outcomes changed and **no proposals stand**. The clean run passed (6 and 34 minutes), the entry check gives 0 errors, and nothing is committed.

| Claim | Was | Now |
|---|---|---|
| `increases-most-common` | partially reproduced | reproduced |
| `figs6b-form-consistent-across-directions` | partially reproduced | reproduced |
| `increases-nominally-more-in-vla` | not reproduced | partially reproduced |
| `figs8df-ten-percent-latencies` | not reproduced | partially reproduced |
| `figs9-latency-magnitude` | not reproduced | partially reproduced |

The 47 claims now stand at 30 reproduced, 11 partially reproduced, 5 not reproduced and 1 blocked. None of the five changes `blocked_by`, and all five stay marked `assumed`.

**What the record now says about the five**
- **Basis:** the way the interspike-interval (ISI) functions are built comes from the deposit, not the paper's text. The match to the deposit's stored functions is close but not exact.
- **`figs9-latency-magnitude`:** the paper's calculation repeats, but this is not good evidence that early VLa decreases are larger. The correlation is absent for the same decreases in spikes/s.
- **`figs8df-ten-percent-latencies`:** the third lead is 4.0 ms, not distinguishable from zero, and its direction depends on how the ISI functions are built.

**Left open**
- **One verifier suggestion not taken:** it asked for the unchanged claims' values to move to the new ISI construction too. I kept the values reviewed in rounds 1 and 2, because this round was limited to the five changes. The notebook and README say which construction each outcome uses. The outcomes of the other claims tested under both constructions are the same.
- **A sentence I corrected outside the five:** the notes for `latency-no-direction-difference` said no version with the deposit's ISI functions finds a difference. One does, when outlier trials are found per direction. The outcome stays reproduced, but it is not marked `assumed`, which a later attempt may want to revisit.
- **Reader question not updated:** the one on the trend period in `questions/schwab-2020.yaml` still describes effects calculated with the earlier ISI construction.
