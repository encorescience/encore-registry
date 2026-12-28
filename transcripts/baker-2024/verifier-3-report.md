**Round-3 verification: Baker et al. (2024), attempt baker-2024-01**

The claims file has 20 claims and the attempt record has 20 outcomes. One outcome carries a `proposed` change: table1-simplex-s-exponents. No other claim was reviewed this round.

| Claim | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| table1-simplex-s-exponents | not_reproduced (from partially_reproduced), still `seed_sensitive` | Yes | — | See below. |

**1. The numbers come from the data, and the record quotes them correctly.**
- Main notebook cell 65 runs the port of pracma::nelder_mead. It uses the claim seed's S-(L+M) starts, the same starts scipy used in cell 58, on this attempt's thresholds.
- That run prints p 11.795, q 2.221, m 1.055 (RMSE 1.474 dB), "values within tolerance: False; order holds: False".
- Against the claims file's tolerances:
  - p is outside 16.01 ± 1.601.
  - q is far outside 11.56 ± 1.156.
  - m is inside 1.13 ± 0.113.
  - q 2.22 is below the q of every other data set (4.14, 6.61, 4.26 in cell 61), so the order fails.
- The other figures in the reason match cell 65:
  - median RMSE of the 100 starts on the deposited thresholds: 1.557, 1.558, 1.554, 1.555, 1.554, against the code's own 1.554;
  - order holding under 3 of 5 seeds on each set of thresholds;
  - no seed within tolerance on this attempt's thresholds, and one seed (697956593: 16.261, 11.621, 1.116) within tolerance on the deposited thresholds.
- Cell 65 also shows the ported error function returns the code's saved errors to about 1e-15 dB.

**2. The optimiser was not chosen to reach the result.**
- The criterion says "From the fit of table1-simplex-fits". That fit's criterion is "the fit as in the code (domodellingsimplex and errorfit)", and the code calls pracma::nelder_mead (cell 64). So the port applies the criterion more faithfully than scipy did.
- The switch lowers the outcome rather than raising it, so it does not favour the result.
- The run uses the same pre-registered claim seed and the same starts as before, not a new seed.

**3. The criterion is applied as written.**
- The criterion defines only "reproduced" (all three values within tolerance and the order holding).
- With the code's optimiser under the claim's seed, two of three values miss. q, the second number the claim states, is the lowest of the four data sets rather than above them. That is the opposite of the claim's "exponents unlike those of the other conditions", so "not reproduced" is a better fit than "partial".
- `seed_sensitive` stays correct: on the deposited thresholds one seed of five gives the paper's values.

**Caveats (none changes the outcome):**
- **"No order" in the reason goes too far.** The order fails only through q. In cell 65, p (11.80) is above the other data sets' p (9.55 or less) and m (1.055) is the lowest.
- **The order test mixes optimisers.** The S-(L+M) fit uses the pracma port, but it is compared with the other data sets' scipy fits from the same seed (stated in cell 64). With q at 2.22, the failure cannot depend on this.
- **The port's fidelity rests on indirect evidence.** The evidence is that its median RMSE over 100 starts matches the code's. The scipy median is not printed for comparison, so it is not shown that this check can tell the two optimisers apart. I could not compare the port with pracma's source (R/neldermead.R), because it is not among my materials. That includes the shrink step, `scoeff * (p[, j] + p[, ilo])`, which the docstring says is copied as pracma writes it.
- **Not changed together with this proposal:** the record's current outcome and `measured` values (19.963, 11.901, 1.069) are still the scipy values. The README row already gives both the current outcome and the proposed change.

**Claims file:** I found no misreading of the paper for this claim. The paper's text and Table 1 support "p and q exceed those of each other data set" and "m the lowest" (S-(L+M) m 1.126 against 1.342, 1.17 and 1.263 in the code's `allp`, cell 65).
