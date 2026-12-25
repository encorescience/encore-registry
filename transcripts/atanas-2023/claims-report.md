I've written `claims/atanas-2023.yaml` with 97 claims. `tools/claims_check.py` reports 0 problems and the file validates against the schema. Nothing was committed.

**Text read**
- I read the version of record (PMC10836760, flattened XML): main text, STAR Methods, all figure legends, and the Supplemental Figure 1 to 7 and Movie S1 legends.
- There was no PDF, so I read no figure images.
- I read the code at `flavell-lab/AtanasKim-Cell2023` commit `f08dbd2e`, plus CePNEM.jl and CePNEMAnalysis.jl. Its notebooks contain printed results, which I saw. The opening comment says so, and no expected value comes from them.
- I read only the dataset's title and description, not its data or files.

**Counts**

| | Claims |
|---|---|
| Total | 97 |
| With quote | 97 |
| With criterion | 97 |
| With statistics | 24 (27 entries) |
| With expected values | 20 |
| `dataset` / `with_inputs` / `with_labels` | 85 / 11 / 1 |

- **Outside data:** the `with_inputs` claims need published connectomes (Witvliet et al., White et al., Varshney et al.).
- **Coverage:** the archive describes 38 worms with NeuroPAL labels. Claims on the SWF415 strain, the GFP controls and the separate behavioral assays may not be testable there.

**Open details and the readings named**
- **Percentages (58.6, 52, 31, 24, 35%):** pooled over neurons, or averaged over animals.
- **"Class X encodes Y":** sign of the class mean slope, or the fraction of significant fits. The text gives no cutoff.
- **Velocity tuning (2E):** with or without the code's 1/3 encoding-strength filter.
- **Decoding past and future velocity (2D):** no test is given for "able to"; two readings are named for each direction.
- **NeuroPAL behavior (S4B):** 14 against 21 animals (legend), or 25 against 40 (code).
- **Connectome (5A, 5B, 5H, 6B):**
  - 5A: signed or absolute correlation.
  - 5B: median, with the code's mean as a variant.
  - 5H: synapse count or fraction.
  - 6B: either connectome. "Frequently change encoding" is defined only in the code.
- **Correlations with no usable test (S5B-C, S6B, S6I, S7H):** Pearson or Spearman. The "conditional independence test" of S6C is undefined; the code uses Pearson.
- **Sharp encoding changes (6F-G):** no rule is given. The code lists the times by hand for eight animals, and the criterion uses them.
- **Heat behavior (7B):** time windows are not stated; several are named. The legend says 32 animals, the Results 30.
- **Feeding decoder (S7F):** the Methods say rank-sum, the legend and code say signed rank. Both are run and signed rank decides.

**Bounds I had to supply:** some descriptive claims have no measure or bound in the paper. My choices are mostly marked in the criteria as assumptions or registry readings:
- "Similar" as within 10% (S2L, S4C-E).
- A 5% bound (3H, 6C).
- The gradient, spread and uniformity measures (3B-E, 5C-D, 4A).
- The event windows (S4G).

The second reader should look at these first.

**Missing from the paper's text**
- **Table S1:** its class-level numbers are absent, so the atlas claims use only what the text states.
- **Figure-only values:** these include the Fig. 6C percentages, the percentile ranks in 5H and 6B, and which asterisk applies to each comparison. Where only the asterisk key was available, I recorded its weakest level.
- **Equation 1 and the priors:** garbled in the text, so I took them from the code.
