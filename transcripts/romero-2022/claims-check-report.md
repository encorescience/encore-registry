**`claims/romero-2022.yaml` is ready for an attempt** (`ready: true`). The check entry is added, and no claim ids, expected values or tolerances changed.

**Checker:** `claims/romero-2022.yaml: 30 claims, 28 quotes, 35 statistical values, 2 problems`

The file validates and every quote matches. The two problems are p-values the checker cannot parse. I found both in the text, printed as "1.06 e−04" (`fig2a-immediate-reduction-recovery`) and "2.741e–04" (`fig3a-growing-reduction-no-recovery`).

**Changes by claim**
- **Header:**
  - O1 now names the one reported r that does not follow from its z (baseline at 20 min).
  - O7 is new. The paper mentions "high- and low-stimulation" trials but describes only one intensity, so the 120% trials are used.
- **`table1-stms-effect-grows`:** the 10 min percentages for each monkey were expected values but were not judged. They are now required.
- **`fig5-correlation-rises-then-falls`:** the Fisher test is now a variant that does not decide. The paper does not name it, and the paper's own coefficients mostly fail it. The Table 2 confidence intervals decide, marked as an assumption.
- **`no-recovery-at-2-hr`:** the reproduction rule did not fit one of its two readings. Both must now hold, and (a) decides if they differ.
- **`fig8-average-response-reduced-at-90-min`, `fig8-late-activity-reduced-at-90-min`:** the test is now recorded as read from the Figure 7B legend, since the text names none. The first also gains readings O2 and O5.
- **`baseline-hyperexcitable-at-least-once`:** "significantly" added to the statement.
- **`hyperexcitability-follows-hypoexcitability`, `fig4-baseline-reduction`:** inconsistencies in the paper's numbers are noted; the rules are unchanged.
- **`no-effect-on-spike-timing`:** wording about which windows the Methods define corrected.

**Still open**
- **`fig2b-delayed-reduction-hyperexcitability`:** the z and p at 60 min contradict each other. The visual response is reported but not judged, because its window is not given.
- **Tests across neurons:** the Methods say signed rank, while the Results and the Figure 4 legend say rank sum.
- **Spectrum, Fano factor and interspike intervals:** the paper does not describe these analyses. The outcomes rest on assumptions unless the deposited code settles them; I did not read it.
- **Recovery:** the Discussion says activity recovered on average after an hour, but the Results do not show this. The claims follow the Results.
- **Not added:** the Discussion says almost half the neurons were unaffected at first and became less excitable later. The Results give no count for this.
- **Not checked:** anything shown only in a figure, since no images were available, and the header's account of the archive description.
