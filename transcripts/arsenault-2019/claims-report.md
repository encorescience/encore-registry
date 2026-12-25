I've written `claims/arsenault-2019.yaml` and not committed it. The quote checker passes every quote but still exits non-zero on one p-value it can't find.

**Text read:** the version of record from Europe PMC (PMC6689065, open access JATS flattened to text): main text, figure legends, Methods, and the Supplementary Information (Supplementary Figs. 1 to 5 and Tables 1 to 4). The paper links no code. Its data are "available upon reasonable request", plus a Source Data file published with the paper.

**Claims:** 20, all with quotes and none inferred. 11 carry statistics (24 values in all) and all 20 have criteria. They cover:
- **VTA multi-unit activity (Fig. 1, Supplementary Table 1):** detection response, no reward effect at 50 to 100 ms, reward-probability effect, all pairs differ, every session, sign of the prediction error. 6 claims.
- **Color-task controls:** 2 claims.
- **Experiment 1 fMRI:** both visual fields, the PITv region-of-interest interaction, and the searchlight classification. 4 claims.
- **Experiment 2 behaviour:** parathreshold d-prime level, the d-prime and c-criterion mixed models, and the per-round indices. 5 claims.
- **Experiment 3 fMRI:** both visual fields. 2 claims.
- **Discussion:** no change in fronto-parietal or valence-related regions. 1 claim.

**The checker problem:** it cannot parse the intercepts-model p-value for the c-criterion test, printed as "p = 1.73*10 –6". I confirmed it by reading the Methods and noted this in a comment next to the value. I left the checker alone.

**Details the paper leaves open, with the readings named:**
- **Detection signed-rank test:** what the response is compared with: the -1000 to 0 ms baseline, the -100 to 0 ms baseline, or normalized activity against 1. Which electrode is the representative one is also not stated.
- **Tukey test after Kruskal-Wallis:** on mean ranks (as MATLAB does) or on raw means.
- **Supplementary Fig. 2 ANOVA:** full factorial, or subject as a main effect only.
- **Searchlight permutations:** labels shuffled across all runs, or within runs as a variant.
- **Mixed models:**
  - Denominator degrees of freedom: Satterthwaite or Kenward-Roger. lme4 itself gives none.
  - The random slopes are not named.
  - Coherence level nested within round or crossed with it, for the c-criterion model.
  - Hit or false-alarm rates of 0 or 1: drop the bin, use 1/(2N), or a log-linear correction. Dropped bins could explain the reported 698 degrees of freedom against about 714 expected.
  - What "paired direction" means at 0% coherence.
- **Parathreshold d-prime level (3 to 4):** visual fields pooled or taken separately.
- **fMRI cluster connectivity:** I used SPM's default and said so.
- **Discussion claim:** no atlas is named for fronto-parietal or valence regions, so this is left open.

**Missing or garbled in the paper:**
- In Supplementary Table 2 only the pre-association accuracy test can be matched to its phase and measure. I couldn't render the PDF page (no renderer installed), so the claim rests on the text's "all phases p > 0.2 / p > 0.4".
- Run counts disagree between the legends and the Methods: M2 has 78 or 74 runs in Experiment 1, and the Experiment 3 counts differ too. I recorded both in the file's opening comment.
- The dataset's file names suggest it holds only the VTA recordings and the d-prime and c-criterion tables. If so, the fMRI and color-task claims have no data in it. That is for the author to establish.
