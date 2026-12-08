I've applied round 3. The verifier agreed with the one proposed change, so it now stands as the recorded outcome. The full re-run with `python tools/entry.py all entries/johnson-2017` passes with 0 errors (36 minutes). `check` also passes, and cell 30 prints the same numbers as before. Nothing is committed.

**Outcome changed**
- **accuracy-no-hemifield-condition-effect** went from `not_reproduced` to `reproduced`, and `proposed` is removed. The basis is the paper's own test (the third Table S3 model) on the data's codes: hemifield 1/2 and condition 1 to 3. Every effect has p > 0.05 in both the linear and the binomial model. For condition, linear p = 0.602 and binomial p = 0.129.
- I took up the verifier's first caveat. The Summary had said this outcome rests on no assumption; it now says it does. The outcome stays `assumed: true`, and its deviation states the assumption as "fitglme given the data's raw codes (hemifield 1/2, condition 1 to 3)". It says why those codes were chosen and that the binomial model fails with hemifield coded 0/1 (condition p < 0.001).
- The conclusion (cell 31), the Summary and the notes now also report the verifier's second caveat. With condition as a three-level factor, the spatial condition differs from identity (F(1,198) = 12.64, p < 0.001). The criterion does not say whether a claim of absence must pass under every reading of the model.
- The finding on the centred models is kept. Under them condition differs: p = 0.007 linear and p < 0.001 binomial.

**Proposals still standing:** none. It was the only proposal, and no other outcome changed.

Round 3 is recorded under `verifications`, with one result for this claim: agreed, reproduced, the verifier's reasons and caveats, and my response. The entry README needed no change: it lists no outcomes, and its "failure to reproduce" sentence still applies because other claims are not reproduced or partially reproduced.
