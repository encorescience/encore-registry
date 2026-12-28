I've written `claims/dominguez-alvaro-2019.yaml` with 42 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- **Main text:** the PubMed Central version (PMC6620390), with Methods, legends and Tables 1 to 6.
- **Supplement:** all four extended data tables (2-1, 2-2, 2-3, 4-1).
- **Not seen:** no PDF was supplied, so I read the figure legends but not the figures. I did not see Movie 1.
- **Code:** the paper links no analysis code, only the EspINA, Prism and SPSS software, so I read none.

**Claims**

| | Count |
|---|---|
| Total | 42 |
| With a quote | 36 |
| Marked `inferred` (values given only in tables) | 6 |
| With statistics | 17 (23 values) |
| With expected values | 34 |
| With a criterion | 42 |

The EBRAINS description names only the five control cases. The Alzheimer's (AD) and control-against-AD claims are included, but the dataset may not be able to test them. The cross-species claim (Table 6) also needs published values from other papers, so it is `with_inputs`.

**Settled from the paper's own numbers**
- **Chi-square correction:** the Methods don't mention one. The printed P values 0.7099, 0.024 and 0.039 match the 2 x 2 tests only with Yates' correction. The 2 x 4 statistic, 117.06, matches without it.
- **Chi-square significance level:** 0.01, because the paper calls 0.024 and 0.039 not significant.

**Left open, with the readings named**
- **Kruskal-Wallis comparisons between two categories:** either all categories followed by Dunn's test, or the two categories alone. The paper does not name Dunn's test.
- **Shrinkage correction of the perimeter:** either divided by sqrt(0.933), or uncorrected.
- **Single and multiple synapses per spine head (Figure 5):** percentages either of synapses or of spine heads. The printed values fit synapses.
- **Synapse size, control against AD:** either all asymmetric synapses together or split by category, and for the Mann-Whitney test either per synapse or per case. The paper doesn't say whether the tests are two-sided, so I used two-sided.
- **Symmetric synapses' preference for shafts in AD:** the single P value is either for all shafts together or for each kind. It does not fit aspiny shafts alone.
- **"SS on spines" in AD (Figure 4):** either spine heads alone, or heads and necks.
- **Curvature:** the paper gives no formula, so EspINA's value is used as it stands.
- **SEM in Tables 3 and 5:** the paper doesn't say what it is taken over. I read it as over synapses.

**Missing from the paper**
- Sample sizes for the means in Tables 3 and 5.
- A list of which synapses share a spine head, which the Figure 5 claims need.
- Any measure of "similar" for the comparison of individual AD cases with controls.

The file's opening comment also lists the paper's internal slips, such as "14,5013" in Table 3 and a Discussion sentence that disagrees with Table 6.
