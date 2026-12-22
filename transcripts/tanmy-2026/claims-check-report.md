I've checked and corrected `claims/tanmy-2026.yaml` and added a check entry marked `ready: true`. Nothing was committed or pushed.

**Checker:** `claims/tanmy-2026.yaml: 26 claims, 22 quotes, 16 statistical values, 0 problems` (same result before and after my edits).

**Changes, by claim:**
- **table1-percent-change-consistent:** The fallback rule compared how much the percent change and the raw baseline vary across cells (coefficient of variation). The paper never uses that measure, and its own Table 1 fails it for AMPA (0.11 against 0.05) and DHPG (0.24 against 0.04). The claim is now judged on the three example-ROI values only. If those ROIs can't be found, the spread is reported as description, marked as having no criterion from the paper.
- **fig1h-ap5-blocks-nmda, fig2b-dnqx-blocks-ampa, fig3b-mglur-antagonists-block-dhpg:** The "below half of the agonist response" threshold was presented as coming from the legend. The paper gives no threshold, so it is now labelled a standard choice, not from the paper.
- **fig2-ampa-pairwise:** The statement now says only the P7 to P14 decline in "response magnitude" is not significant, which is what the Results say.
- **fig4-relative-contributions:** The P7 condition is simplified to "NMDA largest". Reading "comparable" as "within each other's SEM" is now labelled a standard choice.
- **fig5b-ap-probability-no-age-difference:** The paper doesn't say whether ages were compared at each stimulation frequency or with frequencies pooled. Both readings are now named. The legend and Discussion also say firing probability doesn't change across frequencies, so that test is now reported alongside.
- **fig5-ap-probability-bimodal:** The bound for "about half" was 0.35 to 0.65 with no basis given. It is now 0.45 to 0.55, using the protocol's 10% rule.
- **table3-synaptic-10hz (and the 50 and 100 Hz claims, which refer to it):** The Results say the synaptic amplitude was "normalized to the peak amplitude of electrically evoked" responses. Read literally, every amplitude would be 100%, so this is now named as an open detail with its readings.
- **agonist-spike-probability:** The statement said fewer cells spiked at older ages. The paper says only that spike probabilities varied with age, so the statement now follows the paper.

**Still open:**
- The abstract says synaptic Ca2+ responses depended on stimulus intensity, but nothing in the Results, figures or tables supports this. I wrote no claim for it.
- Values shown only in figures (Fig. 5B AP probabilities, Fig. 6B-C means, the significance stars between pairs) were not read, because no PDF was supplied.
- Table 3 prints the 10 Hz P21 amplitude as 8.0 ± 0.2%, which contradicts the text. Both readings (8.0 as printed and 0.8 as a misplaced decimal) stay in the criterion.

**Ready:** yes. Every main finding has a claim, and every claim comes from this paper.
