**The claims file is ready for an attempt (`ready: true`).** I corrected four claims and the shared header; the other 52 claims stand as written. No claim ids changed. Each main finding has a claim, and every claim comes from this paper.

**Checker:** `claims/mendoza-halliday-2024.yaml: 56 claims, 56 quotes, 32 statistical values, 0 problems`. It counted 34 values before I removed two.

**Changes by claim**
- **`fig2f-both-is-minority`, `fig2f-lip-highest-overlap`:** I removed the `P < 0.05` statistics. The paper prints no P value or alpha for Figure 2F, so the criteria now say 0.05 is an assumption.
- **`fig2f-lip-highest-overlap`:** the criterion now also says the paper does not give the number of Bonferroni tests.
- **`figs3-same-preference`:** the criterion did not say how to count a monkey Sh neuron whose direction pair differs between delay and test. The paper does not say either, so both readings are named.
- **`fig3d-distractor-responses`:** the criterion would have passed a significant rise or a small fall. It now requires a higher mean with no significant difference, as the paper reports (P = 0.08).

**Changes to the header**
- **M3 (direction pairs, monkey Sh):**
  - I replaced an unsupported reading that averaged the auROC of the two pairs.
  - I named two open choices: whether the pair is chosen per period or per neuron, and whether it is chosen separately in control and opto trials.
- **M4 (auROC significance):** it no longer implies that the paper says the Matlab function ROC returns a P value.
- **Sessions:** the paper does not say whether the nine unilateral sessions are among monkey St's test-opto sessions, and the header now says so.
- **Not made into claims:** I added the remark that all later results were similar in both monkeys, which has no figure or number of its own.

**Still open**
- **Analysis code:** it is in the Dryad deposit and was not read. The auROC significance test, smoothing kernel, test of percentages and pair choice stay open, with their readings listed.
- **Supplement and PDF:** neither was supplied, so claims on supplementary figures rest on the main-text sentences that cite them.
- **Session and neuron counts:** these differ between the Results and the Methods, and both are recorded.
- **`fig4k-test-rates-unchanged`:** the paper prints `P ≥ 0.05`, but the schema only allows `>`.
