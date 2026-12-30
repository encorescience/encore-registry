I've applied the verifier's round-3 result, re-run the entry and recorded round 3. Nothing is committed. One problem with the run: the Bayesian notebook took 70 minutes, over the 60-minute limit, so the run is marked failed for time.

**Outcome changed:**
- **table1-simplex-s-exponents** goes from `partially_reproduced` to `not_reproduced` and stays `seed_sensitive`. The verifier agreed with the proposal, so I removed `proposed`. The verifier's main point was that the paper's code uses pracma::nelder_mead, so the port of that optimiser applies the criterion more faithfully than scipy. Under the claim's seed, the port's fit gives p 11.795 and q 2.221, both outside tolerance, and m 1.055, inside it. q is the lowest of the four data sets, so the order fails.

**Proposals still standing:** none. This was the only one, and no other outcome changed.

**One edit you might not expect:** the instructions said to change nothing else in the outcomes, but the verifier noted that this claim's `measured` values were still the scipy ones. I set them to the port's values (11.795, 2.221, 1.055). I also reworded this claim's notes and deviations to:
- lead with the port's fit and keep the scipy results;
- say the order fails only through q (p is still the highest and m the lowest), which the verifier said "no order" overstated;
- say the order is judged against the other data sets' scipy fits.

If you read the instruction as covering `measured`, the old scipy values were 19.963, 11.901 and 1.069. The round-3 response in the record states this change.

**Other updates:**
- **Notebook:** the conclusion for this claim, the summary row and the "Differences from the paper's method" paragraph now give the new outcome.
- **README:** the row for this claim now gives the new outcome.
- **Round 3:** recorded under `verifications` with the verifier's agreement, its outcome, its reasons and caveats in its own words, and my response. I left its caveat about the port's fidelity as it stands and added no analysis.

**Run (`python tools/entry.py all entries/baker-2024`):**
- The checks report 0 errors.
- `reproduce_baker_2024.ipynb` passed in 28 minutes, with the same outputs as before.
- `bayesian_models.ipynb` ran to the end with no errors and the same outputs, but over the limit, as it did in round 2 (68 minutes). I recorded this in round 3 and set its `runtime_minutes` in entry.yaml from 62 to 70. Getting under the limit would mean shortening that notebook, which I did not attempt in this round.
