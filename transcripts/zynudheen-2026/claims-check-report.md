**Checker result:** `claims/zynudheen-2026.yaml: 15 claims, 15 quotes, 6 statistical values, 0 problems`. I got the same line before and after my edits.

**Changes, by claim:**
- **fig3c-response-categories:** The file allows a second reading where the bimodal count is 18 units (the 15 used plus the 3 excluded in Methods 2.9.4). But it still judged that count against 11%. 18 of 140 is 12.9%, so that reading could never pass. Under that reading the count is now judged against 18 units (tolerance 1.8), and the non-responsive share against about 28%.
- **fig4b-bimodal-latency:** The criterion said the Tukey-Kramer test runs on the Friedman mean ranks, as if the paper said so. The Methods name only "Tukey-Kramer". Mean ranks is now marked as the adopted reading, with Tukey-Kramer on the raw latencies as a variant.
- **fig5a-unimodal-contrast-counts:** Reading (c), both sets of each of the 57 units, gives 114 contrasts. The paper reports 70, so that reading can't match. I replaced it with a reading the Methods allow that the file lacked: count a unit and set where the unit responded to that set's element.
- **methods-compound-responders:** The file leaves open which compound counts. I added that Results 3.1 favours counting only the compound that contains the unit's own element ("a compound stimulus that included that stimulus element").

Statements, sources, quotes, p-values and expected values are otherwise correct. Tolerances follow the protocol's 10% rule. The paper's main findings are all covered: response categories, bimodal enhancement and suppression, the latency results, unimodal modulation, the A3d and A3v models and the PN/KC model. No claim comes from outside this paper.

**Still open (recorded under `checks`):**
- The paper contradicts itself in two places. For bimodal units, 11% of 140 is about 15 units, while the Methods give 15 plus 3. For unimodal contrasts, Figure 5A has 70 against 57 units. Both are kept as readings.
- The paper doesn't fix the alpha kernel width, the response test (mean rate over 0 to 0.4 s, or any threshold crossing), the AUC window, or how the two stimulus sets enter the latency tests. The criteria name the readings.
- Some thresholds are the file's own choices: "rarely" (fig4a), phasic versus tonic (fig3a), the shape comparison (fig8), and the model's step amplitude and padding. Each criterion says so.
- Equation 4 uses the symbol w_c both for the KC_col decay and for the compound weight. Both readings are carried in the model claims.
- No figure was rendered, so figure values were not checked.

**Ready:** yes. I set `ready: true`. Only `claims/zynudheen-2026.yaml` was modified, and nothing was committed.
