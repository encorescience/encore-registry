**Checker:** `claims/tang-2025.yaml: 26 claims, 26 quotes, 9 statistical values, 0 problems`. It passed both before and after my edits.

The tool couldn't render the Supplement 1 PDF, so I pulled the figure images out of it directly. They match the values the file takes from them: S3 has n = 247 and 321, S7 has R² = 0.999 for both fits, S8 has n = 622 and 124 with about 10 arterial-side stalling capillaries, S4C is marked n.s., and the first bin in S5 is about 0.8 for both methods.

**Changes, by claim**
- **fig3a-rates-exponential-minority-frequent:** The paper doesn't define "low rate," so it is now open. The two readings are at most 0.1 stalls/min (the code's slow group) or below 0.3. The old single reading would have failed on the paper's own Supp. Fig. S2, where about 0.49 of OCT capillaries are at or below 0.1.
- **fig3b-oct-fewer-low-rate:** I removed two made-up conditions: that the lowest bin must be significant, and the 0.2 stalls/min cutoff. The paper doesn't say which bins carry the stars. It is now reproduced when at least one bin has Bessel-2PM significantly higher and no bin has OCT significantly higher.
- **fig4-duration-distributions-comparable:** I removed the made-up 60 s limit, so all bins are tested.
- **fig7bc-stroke-shift-to-frequent:** The bin centred on 0.45 gives the share at or below 0.5 stalls/min, but the text says below 0.5. Rates of exactly 0.5 fall on the bin edge. Both readings are now named.
- **fig7d-stroke-more-stalls:** The statement's "every duration increasing" was never tested. It is now judged on the bins that hold baseline stalls, and it counts as partly reproduced when only the totals rise.
- **fig7e-stroke-short-stalls-fraction:** I dropped the second half of the statement (day 2 and week 1 not different from baseline). The criterion never tested it, and the Discussion contradicts itself about week 1. Those results are now reported but not tested.

**Open**
- **Code statements not checked:** The file relies on the GitHub code for frame periods, bins, thresholds, fit settings, the 151 capillaries in the 1-hour recording, the Figure5.m means and Figure7.m dropping first stalls. The repository isn't in this checkout, so I couldn't check any of these.
- **Repeatability denominator:** Equation (4) as written can't give the reported values, so the fig5 claims stay as a set of readings.
- **Dataset contents:** The paper doesn't say whether DANDI:001537 holds the stall-o-grams, the 3 control mice (figs4) or the branch orders (figs8).

**Ready:** yes. A `checks` entry dated 2026-12-09 with `ready: true` is appended, listing each change and each open problem. Only `claims/tang-2025.yaml` changed, and nothing was committed.
