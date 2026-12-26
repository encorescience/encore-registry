**Checker:** `claims/manea-2024.yaml: 34 claims, 34 quotes, 21 statistical values, 0 problems` (33 claims before the check)

**Ready:** yes. `ready: true` is recorded under `checks`. Nothing was committed or pushed, and I did not look at the dataset's data.

**Changes, by claim**
- **Header, Session-wide:** 1190 windows span 99.25 min, but the paper keeps sessions from 95 min. It does not say how sessions in between were treated, so this is now an open detail with two readings.
- **Header, Event-related:** the paper does not say how channels and events are collapsed into one time series per session. This is now open, with two readings.
- **`lever-press-counts`:** removed the comparison between monkeys, which the paper does not state and the criterion does not test.
- **`bayesian-monotonic-effect`:** the criterion tied the Methods' description of b to one reading, but the sentence fits both. Reworded.
- **`fig3cd-expansion-from-baseline`:** the quote now includes "all areas showed significant".
- **`fig3c-first-press-after`:** a significant decline in OFC, DLPFC or PM would have passed as "no significant trend". The paper does not give the test's direction there, so both readings are named.
- **`fig4-undifferentiated-early`:** added. The finding that areas do not differ several time points before the presses had no claim.
- **`hierarchy-differs-from-earlier-work`, `event-hierarchy-order-stable`:** added `depends_on` for the two area orders they use.
- **`window-size-robust`:** the statement now says there is no evidence of an effect, as the paper does. It had said there is no effect.

I also checked the header's FOOOF v1.0.0 commit, knee formula and R squared against the repository, and they are correct.

**What remains open**
- **Missing material:** the Supplementary Information, Source Data and figures were not supplied. I could not check the sample sizes per area, the Figure 4 p-value tables, the Figure 1A spiking values or Supplementary Fig. 6.
- **Absence claims:** both Figure 4 claims of no difference between areas fail if any one pair is significant. The paper's own tables may show single significant pairs.
- **Contradictions in the paper:** it gives two sets of session counts per monkey (101 and 96, or 102 and 95). It also describes the trend after the final press in two opposite ways. The claims name both contradictions.
- **Thresholds set by the file:** the partial-reproduction grades, the 0.98 rank correlation and the Figure 6B comparisons are the file's own, because the paper gives no test for them.
