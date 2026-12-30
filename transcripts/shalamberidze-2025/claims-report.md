I wrote `claims/shalamberidze-2025.yaml` with 30 claims. The checker found all 30 quotes and all 27 p-values, with 0 problems.

**Text read**
- I read the full text as served by PubMed Central (PMC12319729), including the Methods, legends, Tables 1 to 5 and footnotes.
- The text cites no supplement. No PDF was supplied, so I did not see the figures.
- The paper links no code; it is available on request only. I did not open the dataset's files, only the archive description quoted in the repository's paper-match record.

**Counts**

| Claims | Quotes | With statistics | With expected values | With criteria |
|---|---|---|---|---|
| 30 | 30 | 21 | 19 | 30 |

**Open details shared by most claims, with the readings named** (best supported first)
- **A. Frequencies:** 20 steps, so 21 frequencies including 8 Hz; or 20 frequencies without 8 Hz.
- **B. The 12 s of shoulders:** 6 s at each end; or all at the start.
- **C. Power window:** 48 s; or 60 s.
- **D. Power scale:** log; or raw. The paper names no transform. I put log first by inference from the printed coefficients.
- **E. BOSC background fit:** one per recording; or one per condition or phase.
- **F. Reference:** common average; or Cz.
- **G. ICA removal, which was done by eye:** the authors' cleaned data if deposited; or ICLabel above 80%.
- **H. No reading in the paper:** filters, bad-electrode handling and the sensors standing for Fz, Pz and the others. For the sensors, the net maker's 10-20 equivalents are the standard choice.

**Open details in single claims**
- **Asymmetry:** log difference; or plain difference. The log is undefined when a participant has no alpha episodes.
- **Bayes factors:** the priors are not given. The readings are the JASP default with a beta binomial or a uniform model prior.
- **Figure 3 plateau:** the paper gives no measure of "plateaued" and does not say how segments were drawn. I named two measures, two start points and the sampling schemes.
- **Figure 5:** the electrode, condition and summary are not stated. It is judged on Fz with eyes open.
- **Power asymmetry correlations:** judged on all twelve pairs, with the three lateral eyes-open ones as a variant.

**Missing from the paper**
- It reports no values for the power asymmetry correlations and no direct test of eyes open against eyes closed as predictors.
- The Discussion says power and oscillations differ between eyes open and eyes closed, but the Results give no test or value. I made no claim of it.

**Inconsistencies, listed in the file's opening comment**
- **Pz power model:** p is 0.037 in the text and 0.013 in the table notes. I used 0.037, which suits the printed F.
- **Pz alpha oscillations:** the abstract says they did not predict BIS, but the Results give p = 0.032 for that predictor.
- **TIPI at Pz:** the text calls the correlation significant, but Table 3 marks it only as p < 0.1. I followed the table.
- **Participants:** 69 less 17 is 52, not 51.
- **BIS questionnaire:** the archive description names the RST-PQ, where the paper cites the BIS/BAS scale. The author should check the BIS items before scoring.
