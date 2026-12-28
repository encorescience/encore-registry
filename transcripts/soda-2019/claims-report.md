I've written `claims/soda-2019.yaml`: 38 claims, valid against the schema. The checker finds every quote and reports one problem, a p-value it can't parse. That is the LTP magnitude p = 8 × 10⁻⁶ (`fig9c-ltp-magnitude`), which I confirmed on the PDF page.

**Text read**
- I read the version of record in full: main text, Methods, Table 1 and all nine figures with legends. The paper mentions no supplement and links no code; it says only that custom MATLAB routines were used.
- The extracted text turns ±, =, −, < and µ into one glyph. I read signs and numbers from the PDF pages and cut quotes at those glyphs.
- For the dataset I read only the title and description. They describe dye imaging of the granular layer after single-pulse stimulation. They don't mention patch clamp, genotypes, drugs or plasticity induction, so many claims may turn out untestable.

**Counts**

| Field | Claims |
|---|---|
| Quote | 37 (the other, the NMDA ratio in Figure 2B, is `inferred`) |
| Statistics | 31 |
| Criterion | 38 |
| Expected values | 30 |

Tolerances are the paper's printed SEMs.

**Details left open, with the readings named**
- **Unpaired t test:** pooled variance or Welch. The printed p-values fit a mix of the two.
- **Before/after tests within a genotype:** paired, one-sample on percent change, or the default unpaired test.
- **Core diameter (excitation, NMDA, LTP):** width at zero crossing (not for NMDA, whose profile never crosses zero), width at half peak, or equal-area circle. For excitation, half peak looks closest to the printed values.
- **Profile direction:** along the fiber bundle, across it, or averaged over all directions.
- **E/I scaling:** values cut at ±1, or divided by the largest absolute value.
- **Area percentages:** the whole granular layer, or the 30 µm circle.
- **Surround inhibition ratio:** three measures.
- **NMDA amplitude:** three locations and two units.
- **LTP and LTD limits:** any change, or beyond a limit. The 5, 10 and 20% limits are my choice, because the paper gives none.
- **LTP center and LTD surround:** two readings each.
- **Patch clamp:** fit range, spike threshold, current step for the frequency change, NMDA ratio denominator and mEPSC detection factor.
- **Assumptions, not readings:** the time window for the response peak, how persistent current is timed, and how undefined map pixels are handled. "Medium frequency stimulation" has no number in the paper.

**Missing or inconsistent in the paper**
- There are no printed values for the current densities, the NMDA ratio or the unchanged low-potential input resistance.
- The number of mice is not given for any imaging set.
- Some printed p-values don't follow from the printed means and SEMs:

| Result | Printed p | Recomputed p |
|---|---|---|
| LTD magnitude | 0.0026 | about 0.026 |
| LTP area | 0.047 | about 0.09 |
| Spike frequency increase | 0.032 | 0.001 to 0.006 |
| KO current threshold | 0.07 | about 0.57 |

- The excitation and NMDA core p-values (0.0106 and 0.015) are marked p < 0.01 in the figure legends.
- For the gabazine-free experiment, the text gives 7 WT cells and the legend 6.
