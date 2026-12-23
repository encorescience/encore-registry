I've finished the round-1 revision of `azimi-2020-01`. The entry passes its check and ran from a clean environment in 84 s. The 49 claims are now 31 reproduced, 10 partially reproduced, 5 not reproduced and 3 blocked. Nothing is committed.

**Outcomes changed**
- **`fig9bi-awake-component-equals-response`: reproduced to not reproduced**, as the verifier said. The evoked component is now computed as Vph minus Sph, as the claims file defines it, and it differs from the response at every contrast (one-sided p ≤ 0.017). The earlier result rested on mouse M4 alone.
- **`awake-earlier-peak`: partially reproduced to reproduced, on an assumption.** The response latencies put the gratings at samples 34 and 49, giving 291 and 421 ms, both within tolerance. This also depends on searching for the peak within 1 s. One sample later, the awake value misses by 8 ms.

**Disagreements kept and recorded**
- **`fig3b-spontaneous-mua-early` stays partial.** The shape of the evoked responses favours the timeline on which it misses tolerance by 0.01. The text now says no single timeline reproduces both this claim and `fig5cii-magnitude-reduction-mua`.
- **`fig8s1-duration-shorter` stays partial.** With the 1 s peak limit, 25% contrast is not significant under either reading (p = 0.20 and 0.10). It would be reproduced with peaks sought over the whole trace and missing peaks counted as 0.

**Added or corrected**
- **Peak search:** the 1 s limit now applies to every peak. Whole-trace and later-grating variants are shown for the claims the verifier named.
- **`fig5ci-amplitude-reduction-ca`:** it would be reproduced with search windows of 1.5 to 2.76 s. It stays partial and is now marked as resting on an assumption.
- **Mouse M4:** `fig9bi`, `fig9bii` and `fig9c` are also shown without it, and `fig9bii` with the Sph its deposited component implies.
- **Shared mouse:** the tests of 18 against 5 mice are repeated without it. `awake-spontaneous-at-peak-smaller` moves from p = 0.047 to 0.051, so that outcome is borderline.
- **Multi-unit contrast table:** the check of its time base is now printed.
- **New minor finding:** the light is already on at the first sample of the contrast tables. The verifier's point 9 assumed otherwise, so I kept the whole trace as the window for `fig9bii`; both windows give the same outcome.

**Not done**
- No question for a reader, because the verifier found no misreading of the paper.
- Tests on single units, on recordings, or on the 41 units above 1 Hz in the contrast series can't be run, because those data are not deposited.
- The file can't settle whether the awake 50% control traces carry the same per-mouse scale as the photostimulation traces. `fig9-awake-suppression-weaker` now lists that as an assumption.
