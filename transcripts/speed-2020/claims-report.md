I wrote `claims/speed-2020.yaml` with 49 claims, and it's ready for the second reader. The supplement was not under `paper/`, so I fetched it, and it should be added there. Nothing was committed or pushed, and I did not open the dataset or its files.

**Text read**
- **Main paper:** the version of record (PMC6981183), including main text, legends and Methods. I viewed Figures 1 to 7 as images.
- **Supplement:** fetched from PubMed Central's open-access bucket. I read all the legends of Supplementary Figures 1 to 11 and viewed the panels of 3, 7, 8 and 10. I also read the peer review file and the reporting summary.
- **Code:** the paper links none. The archive describes the dataset as including the authors' figure code, so I did not read it. The file says that code should choose among the named readings wherever it settles an open detail.

**Counts**

| | Claims |
|---|---|
| Total | 49 |
| With a quote | 46 |
| Inferred, stated only in supplement legends | 3 |
| With statistics | 34 |
| With expected values | 36 |
| With a criterion | 48 |

The claim without a criterion (Fig. 1d) is settled by its expected values.

**Quote check:** every quote passes against the main text. That run still reports 2 problems: p = 0.16 and p = 0.31, which are printed only in the supplement. With the supplement's text added, it reports none.

**Details left open, with the readings named**
- **Trial number in a block:** position among all trials, or among correct trials.
- **"First to fifth" trials:** trials 1–3 against 4–6, or trial 1 against trial 5.
- **LFP response size:** early negative peak, or mean from 0.075 to 0.15 s.
- **Sample for each test:** blocks, sessions, neurons or single trials, depending on the claim.
- **d' and criterion:** how hit or false alarm rates of 0 or 1 are handled.
- **Spiking increase (Fig. 3c, 3d):** across trials, or inside against outside the receptive field.
- **Noise correlations:** what the 20 ms filter width means, and how the peak is defined.
- **Low-frequency power:** the time window used.
- **Contrast gain:** the error denominator and the curve form.
- **Membrane potential:** the tonic and spontaneous windows, and the sample.
- **Fano factor:** the counting window.

**Contradictions in the paper, recorded in the claims**
- The main text says RS neurons fit contrast gain better, but Supplementary Fig. 10b says response gain predicts them better.
- Fig. 1c calls d' "not significantly different from chance" with p < 0.01.
- The rise in membrane potential SD is given as 23%, but the printed values give 19%.
- A signed-rank test on 5 neurons cannot reach the reported p < 0.001.

**Missing from the paper**
- **Gamma band:** its limits are never given. The claim of no change across trials is marked `methods_underspecified` unless the authors' code fixes the band. The inside-against-outside gamma claim has the same gap.
- **Outside data:** the LFP-to-membrane-potential filter and the power-law fit rest on Haider et al. 2016, and the paper names no public deposit for either.
- **Prior study:** the paper cites Speed et al. 2019 for some methods, and I did not read it.
