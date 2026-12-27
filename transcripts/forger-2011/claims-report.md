I wrote `claims/forger-2011.yaml` with 24 claims. The quote checker reports 24 quotes and 0 problems, and nothing was committed or pushed.

**Text read**
- I read the full text as served by PubMed Central (PMC3131391) and supplement Text S1. The paper links no code, and I did not open any dataset files.
- No PDF was supplied, so I read Figures 2 to 7 on the journal's website for axes and ranges. Values taken from them are marked as read from the figure, and no image was kept.

**Claims**

| | Count |
|---|---|
| With a quote | 24 |
| With a criterion | 24 |
| With expected numbers | 7 |
| With statistics | 0 (the paper reports no p-values or intervals; it says it "tested the significance" for Figure 7 but gives no result) |
| Resting on recordings (`dataset`) | 16 |
| Comparing recordings with the computed model (`with_inputs`) | 3 |
| Model only (`elsewhere`, with "no data" under `where`) | 5 |

**Details the paper leaves open, with the readings named**
- **End of the 20 msec window:** the peak voltage, or the start of the upstroke.
- **Trials in one axon's average:** one trial, or all trials of that condition pooled.
- **The 100 sec example trial:** one continuous recording, or successive 10 sec periods. The Results and Methods disagree on this, and also on the Poisson rate (1 or 10 per msec).
- **RMS of the rectangular pulses in the model:** over the common 20 msec, or over the pulse's own duration.
- **Baseline for Figures 6 and 7A:** mean or zero current, or the start of the trace.
- **Early depolarizing phase (Figure 4):** more than 2 SEM above zero, or more than 0.1 of the late maximum.
- **Correlation in Figure 7B:** the cosine as the Methods define it, or the Pearson correlation.
- **Model against noise alignment:** ends aligned, or maxima aligned.
- **"More pronounced" in Figure 7C:** a lower cosine between the averages, or a larger difference 5 to 10 msec before the spike.
- **End state for the endogenous current comparison (Text S1):** the same end state, or that of Figure 2.

**Thresholds I set, for the second reader to check**
- **Similarity:** a cosine of at least 0.6 counts as similar. This is the low end of what the paper calls "close to" one.
- **Gaussian check:** the shares of time points within 1 and 2 SD must be within 10% of the Gaussian values.
- **Number of axons:** "more than half of the axons" applies to Figures 6 and 7, where the paper gives no number.
- **Phase ratios:** 2 ± 0.5 with inhibitory currents only, and 0.4 to 1.1 with mixed currents. Both ranges are set so that the paper's own figures would pass.

**Missing from the paper or the files supplied**
- **Equations 1, 3 and 4:** they are absent from the text, as is one denominator in the Methods. The sodium and leak conductances appear in Text S1. The potassium value (36) is the standard 1952 one, from my own knowledge and not checked against a source.
- **Model states:** the rebound end state and the refined end states behind Figure 5A are not given, so they must be computed.
- **Figures S1 and S2:** I did not see them. One model-only claim cites them, and it rests on the main text and Text S1.
- **Experimental details:** the paper does not identify the seven axons, the spike threshold, the raised pH value, or the number of axons for Figures 6 and 7.
