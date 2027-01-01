**Checker result:** `claims/rockhill-2023.yaml: 35 claims, 33 quotes, 3 statistical values, 0 problems`

The claims were checked against the full text and the paper's linked code at the cited commit (588177d).

**Ready:** yes. The check entry is at the end of the file, and nothing was committed.

**Changes by claim**
- **`fig6-csp-features-match-svm` (added):** the Results say the CSP features were "nearly identical" to those of the SVM and cluster analyses. This main validation finding had no claim.
- **`fig5-unlabelled-contacts`:** the criterion said the code counts over 979 contacts. It counts over every localized contact, so that is now a separate reading beside 979 and 925.
- **`fig4-temporal-coverage-and-significance`:** the criterion did not say which contacts are counted. It now does, following the code for Figure 4d.
- **`fig8ab-gamma-fewer-locations`:** the statement claimed more than the paper, which says only "in fewer locations". It now names beta as the comparison read from the context.
- **`fig3-accuracy-distribution-unimodal-skewed`, `fig6-csp-svm-correlation`, `table1-task-accuracy`:** reworded to what the paper says.
- **`fig8ab-delta-alpha-beta-prominent`:** the source now names the legend, which holds half of the statement.
- **`fig10-distinct-anatomy-per-feature`, `fig9-delta-almost-all-areas`:** they now say how white matter is treated, since the code's Figure 10 lists it as a label.
- **`fig11-cue-locked-more-smeared`:** it now says that the legend's "similar" has no measure and does not decide.
- **Shared method notes:**
  - M7 now says the Figure 8 legend fits both null thresholds.
  - M12 now says the code picks among several labels by template distance. The Methods rule stays the main one.

The Table 1 values, other expected values and reported statistics match the paper.

**Still open**
- The paper gives df = 977 and df = 924 for the same test, and both 979 and 925 contacts. Both contact sets are kept as readings.
- The paper gives no threshold for an "important" CSP band and no measure for phrases such as "almost exact", "nearly identical", "almost all" or "smeared". Those criteria rest on marked assumptions, including the 0.9 correlation in the new claim.
- The lobe lists are in neither the paper nor its code.
- No PDF was supplied, so the figures were checked only through their legends and plotting code.
