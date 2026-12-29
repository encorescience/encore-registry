The round-2 revision of `azimi-2020-01` is finished. No outcome changed and I propose no changes, so no third round is needed. `python tools/entry.py all entries/azimi-2020` passes with 0 errors in 102 s. The README, notebook summary and record agree on all 49 claims.

**Outcomes:** 31 reproduced, 10 partially reproduced, 5 not reproduced and 3 blocked. Two more now carry the assumption mark, `fig9bi-awake-component-equals-response` and `fig9bii-spontaneous-suppressed-both-states`. Both rest on the stored spontaneous trace (Sph) of awake mouse M4 being the correct column.

**Added**
- **`awake-earlier-peak`:** the result is now shown for awake grating onsets at samples 44 to 49.
  - It holds at 47 to 49.
  - At 46 and 45 the test fails as well as the tolerance (p = 0.087 and 0.16), so the claim would not be reproduced. This is weaker than the report's arithmetic suggested.
  - I kept sample 49 because the paper says the awake mice had the same paradigm. A second estimate from the awake traces gives 47.3 to 47.8.
- **Other awake claims:** I repeated the ones that depend on the onset with it at samples 45 to 48. Their outcomes hold.
- **Mouse M4, beyond the report:** two more claims also depend on its stored trace. With the other column, `awake-spontaneous-at-peak-smaller` would not be reproduced, and `fig9s2-baseline-weight-larger-anesthetized` would be partially reproduced. Both say so now.
- **Contrast tuning (`fig8-contrast-tuning-shifted-down`):** the variants are now printed for both readings of the peak.

**Corrected**
- All nine sentences the verifier quoted, plus the two incomplete ones (latency counts and the SHA-256 check).
- `fig5cii-magnitude-reduction-mua` now says it would be partially reproduced with three whole bins.
- The Summary's list of outcomes that hold under one reading now includes every claim the verifier named.
- Findings 2, 3, 4 and 15 were reworded, with their order and severities unchanged.
- Two of my round-1 responses overstated their case and were corrected.

**Record:** round 2 is entered for all 49 claims. For claims the report did not discuss one by one, the reason is its general statement, "I agree with all 49 outcomes." The verifier agreed with the `critical` rating on finding 1, the duplicated mouse, so it stays.

**Not done**
- I added no question for a reader, because the verifier found no misreading in the claims file.
- The notebook does not compare the file's SHA-256 with Dryad's. The README now says the registry does this when it downloads the file.
- Nothing was committed. The changes under `tools/` were there before I started, and I left them alone.
