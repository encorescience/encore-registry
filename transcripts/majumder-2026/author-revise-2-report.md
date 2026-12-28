Round 2 is recorded for `majumder-2026-01`. No outcome changed and none is proposed for change. The verifier agreed with all 65: 29 reproduced, 13 partially reproduced, 10 not reproduced and 13 blocked. The entry re-ran cleanly in 548 s with 0 check errors, and nothing is committed.

**One marking changed:** `fig3f-expert-cue-response` is now marked as resting on an assumption. It stays partial only if day 0 is not counted as one of the four stages.

**Added to the notebook**
- **All nine mode claims under other choices:** with only the trials of the engaged window, and with at least 15 trials per type. The five claims scaled per session are also run without sessions whose axis is flipped by the scaling.
    - **`fig4d`:** without session SM240_20230303 the angle passes (p = 0.036, against 0.111). With the engaged window it also passes (p = 0.037). The amplitude never passes.
    - **`fig4a` and `fig6f`:** both are weaker with 15 trials per type. `fig4a` would be partial, and `fig6f` gives p = 0.146.
    - **Other mode claims:** their outcomes hold under the claim's own seed.
- **Cell counts under eight trial rules:** 15 trials per type comes nearest to the paper's printed counts. The claims file names 10, so 10 stays the main reading, and finding 12 now asks the paper's authors which rule they used.
- **Results without mouse ZY93:** shown for every claim whose test uses the expert group. Only `fig3h` is affected: it misses its level (p = 0.020 against 0.0167), and its conclusion now says so.
- **Other outputs:** `figs13g` with task-modulated cells and without SM252, the recorded spike window, and the notebook's run time.

**Corrected**
- All the sentences the verifier quoted as unsupported, including findings 3, 15 and 20.
- The "Assumed" paragraphs for `fig4b`, `fig4d` and `figs13g`, which now name per-session scaling as the choice that matters.
- The round-1 reasons, which now include problems 11 and 12.

**Not done, and why**
- **No proposal for `fig4d`:** SM240_20230303 was singled out only after its result was seen, and the paper defines the engaged window for behaviour only.
- **Compound claims stay partial:** the protocol allows a partial outcome when a claim "holds only in part".
- **SM252 on day 3:** the 0.82 s difference in lick time is still unexplained by the files, and finding 3 now says so.
- **No new reader questions:** the three places the verifier listed in the claims file were already in `questions/majumder-2026.yaml`.
- **No critical findings to review:** no finding is rated `critical`, and the verifier would not raise any.
