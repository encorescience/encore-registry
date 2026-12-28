There was one question, and I changed the claims file to answer it.

**fig4-most-stalls-short, with fig7d-stroke-more-stalls and fig7e-stroke-short-stalls-fraction: changed.** The claims file assumed "the other OCT measurements" count every stall, because the released `Figure4.m` does. The paper's own Figure 4(a) legend counts point the other way. Take the totals the attempt reports (982 Bessel-2PM and 1056 OCT stalls) and subtract the legend's n = 662 and 809: the differences are exactly the 320 and 247 stalling capillaries in the Figure 6 legend. So the paper's counts leave out each capillary's first stall, which is also what `Figure7.m` does.

That arithmetic rests on the attempt's totals, since I did not open the data. The Methods never say which stalls go into the duration histograms, so I did not pick one count for all three claims. Each criterion now names two readings: (i) every stall, and (ii) every stall except each capillary's first. A claim is judged under either one. Statements, quotes and expected values are unchanged.

I checked the code in the paper's repository (BUNPC/OCTBesselStalls at commit 17dfa04), reading only its scripts. `python tools/claims_check.py` reports 0 problems, and the answer is recorded with `answered: 2026-12-12`.

Only `claims/tang-2025.yaml` and `questions/tang-2025.yaml` were edited. The changes under `tools/runner/` were already there before I started. Nothing is committed or pushed.
