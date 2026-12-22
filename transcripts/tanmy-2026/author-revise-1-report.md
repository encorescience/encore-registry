I've worked through all 13 points in the verifier's report, re-run the entry (checks pass, 348 s clean run, outputs match the numbers in the conclusions) and recorded round 1 under `verifications`. Nothing is committed.

**Two problems turned out bigger than reported**
- **Whole-cell AP counts (problem 1).** The stimulus artifact is itself a square pulse of about 0.24 ms that crosses -20 mV, so the old 0.1 ms width rule was counting artifacts as APs. Trains now come from the artifacts alone. An early crossing counts as an AP only if it falls back smoothly, not with the artifact's one-sample drop. This rule matches the authors' own artifact-blanked copies of three recordings train by train. Dropping every crossing within 0.3, 0.5 or 1.0 ms is shown as a variant. The latency histogram, the 131 rejected pulse groups and the per-cell train counts are printed.
- **Baseline (problems 2 and 11).** Table 1's per-cell baselines are exactly the mean of the first 40 frames (NMDA, AMPA) and the first 20 frames (DHPG), to within 0.5 AU. That is the claims file's D1 reading (b), so it is now the adopted baseline. The old trace-based estimator is kept as a variant, with its window and length varied as the verifier asked.

**Outcome changes**
- fig1j-nmda-amplitude: reproduced → partially reproduced (new baseline gives 29.4/16.5/5.4%).
- fig1-nmda-p7-p14-area-not-amplitude: reproduced → partially reproduced. The omnibus test is Kruskal-Wallis, so both post hoc readings use Dunn's test and the area difference is not significant (verifier's view).
- fig2d-ampa-amplitude and fig2e-ampa-area: partially → not reproduced, since there is no significant decline from P7 (verifier's view).
- fig5-ap-probability-bimodal: partially → not reproduced; 32% of cells are above 50% (verifier's view).
- fig3-dhpg-p7-to-p14: not reproduced → partially reproduced. Under the new baseline three of four conditions hold; the P21/P7 amplitude ratio is 0.33. The verifier said reproduced (first-frame baseline only), and that disagreement is recorded.
- fig4-relative-contributions: not reproduced → partially reproduced. All four conditions hold for area under the new baseline with each recording counted once. This contradicts the verifier's "not reproduced", which is recorded. The result is fragile: it fails with the files as deposited.
- fig5b-ap-probability-no-age-difference: stays partially reproduced. The mean is 42%, not about 50%, and no age difference is found (p 0.32 to 0.92).

**Other fixes and added outputs**
- **AP5 and DNQX windows (problem 3):** each file's 30-min trace is printed minute by minute with the window marked, plus the level and slope just before it. A running-minimum rise measure that catches a second response on a decaying trace is added. Both blocks still hold.
- **Post hoc tests (problem 4):** tables now give each D5 reading by the omnibus test; Tukey is shown only as a variant.
- **Frame-count trace (problem 6):** the one sheet whose x column counts frames (sub-23-002-2) is put in minutes and printed. This moves the first-frame NMDA P7 area from 73.4 to 61.6.
- **Stimulation dedup (problem 7):** now matches the bath rule; the old rule is a variant.
- **Area check (problem 9):** areas and peaks are compared with the authors' Prism `totalArea` and `peakY`. Peaks match in 72 of 74. For clear responses the area is a median 0.80 of Prism's, and only 17 of 46 are within 10%.
- **Docstring (problem 10):** fixed, including some garbled lines.
- **Blocked claims:** for fig3b, the candidate DHPG files are listed with their sheets. For agonist-spike-probability, all 349 AxoGraph names are printed; none names an agonist. Both stay blocked.

**Questions and findings**
- `questions/tanmy-2026.yaml` now asks a reader whether the fig2-ampa-residual-p21 test against zero (which cannot fail) should change. The claim is still tested as written and stays reproduced.
- Findings 7 and 8 are updated. Three are added at the end:
  - 13: the frame-count x column (minor).
  - 14: two DNQX windows that are not part of their own file's 30-min trace (major).
  - 15: a question for the paper's authors on how artifacts were excluded when counting APs.

**Not done**
- Nothing in problem 8 changed: deduplication handles the visible copies, as the verifier said.
- The entry README and record point to findings 1 and 2, which stay rated critical. They are for the verifier to review in round 2.
