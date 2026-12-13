I wrote `claims/kim-2024-combinatorial.yaml` with 37 claims. The quote checker passes on all of them except one p-value it can't parse, which I checked by hand and which is correct. Nothing is committed.

**Text read.** I read the version of record, the open-access text from Europe PMC (PMC11735397). It has the main text, Methods and the legends of Extended Data Figs. 1 to 12. The paper's supplementary files are a Reporting Summary, the Peer Review file and Source Data spreadsheets. None of these is under `paper/` and no claim rests on them. There was no PDF, so I read no figure.

I also read the paper's code, https://github.com/NuoLiLabBCM/KimEtAl2024 at commit 221be13. It is MATLAB scripts for one example field of view: neuron matching across sessions, reliability and selectivity tests, and the coding-direction (CD) decoders.

**Counts.**
- **Claims:** 37, of which 36 have a quote. The one without is `ed7-sample-response-decoding-stable`, whose legend states no outcome, so it carries an `inferred` note.
- **Statistics:** 24 claims have them, 51 recorded values in all.
- **Criteria:** all 37 claims have one, and 24 also have expected values.
- **Unparsed value:** the checker flagged P = 7.40 × 10⁻⁹ in Fig. 4i because the text prints it as "10 − 9". It matches the legend.

**Details the paper leaves open, with the readings named:**
- **Missing equations:** the text drops the display equations for the per-time-point coding direction, the decision boundary and the uniform shift (US) axis.
  - The code settles the coding direction: a Fisher LDA axis per frame, averaged over the epoch window and normalized. The variant is the difference of class means.
  - The code also settles the decision boundary: the two class means weighted by inverse variance.
  - The US axis has no code. I named one reading, and whether it is orthogonalized for Extended Data Fig. 8e is left open (orthogonalized, or not).
- **Methods and code disagree:** the selectivity test is P < 0.001 in the Methods and p < 0.01 on even trials in the code. The sample and response windows are 5 and 8 frames in the Methods, 6 and 9 in the code. The Methods are the main reading and the code is a variant. The code's rule of at least 50 trials per type is computed but never applied; I named it as a variant.
- **Selectivity index sign:** a fixed sign (right minus left), or preferred minus non-preferred.
- **Neurons in the single-neuron correlations:** only significantly selective neurons, or all matched neurons.
- **PSTH and population vector (Extended Data Fig. 3):** deconvolved activity with left and right concatenated, which is what the Methods say. The code instead uses ΔF/F0, right minus left, averaged over odd and even trials.
- **Which CD per session for the weight correlations:** the mean of the two random splits, or one split.
- **Bootstrap (Figs. 3h and 5c):** resampling neurons, or resampling fields of view.
- **0.7 decoder-accuracy rule in Fig. 2i:** applied, or not. The Methods state it only for comparisons across contexts.
- **Trials to criterion:** a sliding window of 100 trials, or consecutive blocks.
- **Unit for the performance test:** session pairs, or mice.
- **Fields of view in Extended Data Fig. 10d:** the 26 imaged in contexts 1, 2 and 1′, or all those imaged in 1 and 2.
- **Tone-to-pole mapping for the sample CD in the auditory task.**

**Bounds I chose:** the paper gives no number for "near chance", "similarly" or "consistent". I set 10 percentage points of 50% for near chance and 90% of within-session accuracy for similar decoding. Each criterion that uses one says so.

**Missing or inconsistent in the paper:**
- The selectivity angle in Extended Data Fig. 2l is not defined. I replaced it with the correlation sign and the fraction of neurons that flip sign.
- The R and P values for Extended Data Figs. 6g and 12d are only in the figures.
- The mouse counts disagree. Fig. 2j says 10 mice and Extended Data Fig. 4q says 8 for the same 113 session pairs. The auditory experiment is 8 mice in the Methods and 3 mice in Fig. 5.
- The Extended Data Fig. 4 legend labels both P values "(o)". I read the first as the sample CD.
- The network model code is not published, so the two model claims can only be tested by re-implementing the model.
- The code's README says the dandiset holds only Suite2p output. Neuron matching across sessions (CellReg) and deconvolution (OASIS) must be rerun. The published matching output covers only the example field of view (Zenodo record 18168327). I don't know whether the dandiset holds the home-cage behaviour, photoinhibition and video data; that is for the author to check.
