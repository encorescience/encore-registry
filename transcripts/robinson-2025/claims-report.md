I've written `claims/robinson-2025.yaml`. The quote and schema check against the main text passes with 0 problems.

**Text read**
- I read the version of record in full (PMC11691691), including the Methods, plus the supplement PDF (text, Figs. S1 to S14, Table S1).
- **Figures:** images of the main figures were not supplied. I viewed Figures 2 to 6 and 8 in the preprint on the paper's OSF page. The final Figures 5D and 8C are known only from their legends and the Results.
- **Code:** I read GitHub `amandakrobinson/hemifield-eeg` at commit `bf4b5d6`, which the OSF wiki links. I did not open its `results/` files, because they derive from the dataset. I did not look at the dataset itself.

**Claims: 47**

| Item | Count |
|---|---|
| With a quote | 42 |
| Marked `inferred` | 5 (stated only in the supplement PDF) |
| With statistics | 13 |
| With expected values | 11 |
| With a criterion | 46 (the other rests on one expected value) |
| Testable on the EEG alone | 33 |
| Need EEG plus the behavioral data | 10 |
| Behavioral data only | 4 |

**Details the paper leaves open, and the readings named**
- **Single against sustained effects:** 10 consecutive time points with Bayes factor (BF) > 10, or single points with BF > 3. Claims of absence use the sustained rule.
- **Split-half folds, single condition:** halves by sequence number, or by order of presentation as in the code.
- **Delay analysis (Fig. 5D):** both times within 0 to 500 ms, or only the contralateral time.
- **"Highest" and "earlier" correlations (Fig. 5B, 5C):** the maximum or the top 1%; the median or the histogram peak.
- **"More robust" and "greater statistical validity":** counts of time points at BF > 3 or BF > 10; for "more robust", also the longest sustained run.
- **Test behind the behavioral z values:** Steiger, Meng, or Dunn and Clark. Steiger with pooled r fits the printed values best (20.98 and -9.69, against 20.96 and -9.68).
- **Commonality analysis (Fig. 8C):** group or per-participant RDMs (dissimilarity matrices), and permuting stimulus labels or cells. The time points for the common share are also open.
- **Smaller points:**
  - whether Fig. S10 uses 24 or 20 images
  - the condition shown in Fig. S5
  - which stimuli the right-hemisphere advantage refers to
  - the Laplacian settings, where the toolbox defaults are used

**Where the paper and code disagree**
- **Word trials:** the Methods analyze a random 48 of 96 repeats, while the code keeps all 96 and balances only the training sets. The Methods are the main result.
- **Image against concept task (Fig. 8B):** the code appears to pass the undifferenced correlations to the Bayes factor, so it would not test the difference. The test described in the paper is the main result, and the code's is a variant.
- **Bayes factor interval for decoding:** the Methods give a symmetric interval, the code a one-sided one. I followed the code, because the Methods state an above-chance alternative.

**Missing from the paper's materials**
- The paper says the behavioral data are on OSF, but its file storage lists only the image stimuli and the preprint. The data are in the GitHub repository.
- There is no code for the final Fig. 5D, Fig. 8C, Figs. S3 to S5 or the z tests.
- The right-handers claim needs each participant's handedness.

**For the second reader:** tolerances depart from the plain 10% rule in two places, with reasons in the header.
- **Peak accuracies** use 10% of the distance from chance.
- **Onset and peak times** use the larger of 10% and the paper's jackknife bound.
