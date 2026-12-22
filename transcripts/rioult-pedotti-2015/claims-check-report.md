**Checker:** `claims/rioult-pedotti-2015.yaml: 26 claims, 26 quotes, 44 statistical values, 0 problems`, both before and after my edits.

**Ready:** yes. The `checks` entry has `ready: true`. No claim ids changed, and nothing was committed.

I compared every claim with the paper. All of its main findings have a claim, and none comes from another source. I recomputed the printed F and t p-values and the interval midpoints and widths. They agree with the paper except the Fig 4A latency p-value (0.32 against a printed 0.34), which the file already noted.

**Changes, by claim**
- **Header, sessions:** "k-th after the preference session" cannot apply to Fig 2A, which has 9 sessions and reports session 9. The note now says so.
- **Header, Fig 1:** added a note that its legend assigns timelines to the wrong figures.
- **Header, LTP test:** it cited only the two p-values that fit Student's test. It now adds that PLC inhibitor against control fits Welch's, and PKA against PLC inhibitor fits neither.
- **`fig2a-plc-inhibitor-impairs-learning`, `fig2a-plc-inhibitor-longer-latency`, `fig4a-d1-antagonist-impairs-learning`, `fig4b-d2-antagonist-impairs-learning`:** a significant result with a difference outside tolerance now counts as partially reproduced.
- **`fig2b-no-improvement-day-2-to-3`:** removed a comparison with controls that the paper does not make.
- **`fig3b-plc-inhibitor-baseline-transmission-unchanged`** (the PKA baseline claim uses the same criterion): the averaging window is now named as open, with a fallback.
- **`fig4a-plc-agonist-prevents-d1-deficit`, `fig4b-plc-agonist-prevents-d2-deficit`:** if the deficit itself is not reproduced, the claim is now not reproduced. That case had no outcome before.
- **`fig5a-plc-agonist-rescues-ltp-d1`, `fig5a-plc-agonist-rescues-ltp-d2`:** added the paper's second comparison, with the PLC agonist alone (p = 0.42 and 0.68). Both comparisons are now judged.
- **`fig5a-plc-agonist-alone-ltp-unchanged`:** removed those two p-values, which do not test this claim.
- **`fig5b-baseline-transmission-unchanged`:** noted that the D1 antagonist alone has no value in the paper and that some values may be earlier data. The printed p-values are not targets.

**Still open**
- The LTP test and averaging window are not given, and no single t-test gives all the printed p-values.
- The PLC inhibitor's effect on baseline transmission has p = 0.48 in Fig 3B but 0.96 in Fig 5B, both with N = 9 and no explanation.
- The paper does not say which rat is missing from the latency ANOVAs of Fig 2A and 4B, or which error term Dunnett's test used.
- `fig5a-d2-antagonist-reduces-ltp` has no value, N or test in the text, and may rest on data from the authors' earlier study (reference 15).
