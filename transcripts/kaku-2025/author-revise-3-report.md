One outcome changed and no proposals remain open.

**Outcome changed.** The verifier agreed with the one proposal. `ed1-unidirectional-models-fail` went from `partially_reproduced` (assumed) to `blocked`, `methods_underspecified`. The claim needs both models to fail. The breathing-driven model does, with a Fig 1i difference of exactly 0 ms, but that zero comes from the model's fixed latency, not from the data. The licking-driven model's result depends on how the Methods' "empirically observed range" of breath intervals is read, and the Methods never give that range. Three of the five readings give no value to judge, and two give a positive, significant difference that contradicts the claim. I removed `proposed` and `assumed`. The other 47 outcomes are unchanged.

**Proposals still standing.** None.

**Other changes:**
- **Record:** I rewrote the claim's notes to match the new outcome (the verifier's remark 3). Round 3 is recorded under `verifications` with this one claim, `agrees: true`, the verifier's reason and my response.
- **Notebook:** the ed1 conclusion and its row in the summary now say blocked (methods underspecified). The conclusion also says the breathing model's own range was run under the 95% reading only (remark 1).
- **Degenerate test (remark 2):** the function that prints each measure no longer runs a t-test when all values are equal. The reading that gave p = 0 from two identical values now prints "all values equal, no test", and so does the breathing model's Fig 1i.
- **README:** unchanged, because it lists no per-claim outcomes.

`python tools/entry.py all entries/kaku-2025` passed with 0 errors; the notebook took 2,967 s, about 49 minutes. The new outputs print the numbers the text gives (for example +10.5 ms, p = 1.5e-09; +17.6 and +19.4 ms; +3.0 against +16.0 ms). Nothing was committed.
