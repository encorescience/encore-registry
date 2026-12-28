I wrote `claims/prentice-2016.yaml`: 47 claims, each with a criterion. All 46 quotes pass the checker.

**Text read**
- **Main text:** the version of record (PMC5113862), including the Methods and figure legends. No PDF of the main paper was supplied, so nothing is read off the main figures.
- **Supplement:** S1 Text, 18 pages, supplied only as a PDF. I extracted its text with a library installed in a temporary directory.
- **Code:** none. The paper and its Dryad page link none, and a web search found none.

**Counts**
- 46 claims have a quote. The other, `figs2-modes-against-cells`, is marked `inferred` because its slope appears only in Figure S2.
- 5 claims carry statistics and 27 have expected values.
- Checked against the main text alone, the checker lists three "confirm by reading" values: -0.98, 5.96e-08 and 0.0039. They are printed only in the supplement; with the supplement text added there are 0 problems.

**Left open by the paper, with the readings named**

| Detail | Readings |
|---|---|
| Baum-Welch iterations | "a fixed total number", never given: run to a plateau, and at half that number |
| Data behind the structural claims | whole recording, or one training half |
| Folds and halves | contiguous blocks, or single time bins |
| Likelihood used to choose the number of modes | full HMM, or stationary mixture; the grid of mode numbers is not given |
| Dwell time | from the self-transition probability, or from Viterbi runs |
| Participation average | plain mean over modes, or weighted |
| r² for moments | single pairs or binned; squared correlation or about equality; two triplet definitions |
| d′ | two standard deviations; pseudo-inverse or ridge for singular covariance |
| Word and mode reproducibility | the occurrence itself counted, or only the other repeats |
| Viterbi path on repeats | through the whole recording, or each repeat alone |
| Mode entropy rate | weight entropy, Markov entropy rate, or Viterbi frequencies |
| ON/OFF rule | two sign rules |
| Receptive-field averaging window and LN filter length | not given: at least 100 ms, to be stated |

Qualitative words such as "many", "slightly" and "close match" have no measure in the paper. Where I set a cutoff, most criteria say it is not the paper's. Some tolerances are wider than 10%, mainly for mode numbers (the paper calls the optimum shallow) and approximate values.

**Missing or inconsistent in the paper**
- The K-pairwise and reliable interactions models are described only by citation (refs 25 and 51), so the Figure 6 claims rest on methods outside the paper.
- Figure S2 shows about 163 modes at 115 cells, while the main text gives 70 modes for 152 cells. Its cell counts also differ from its own legend.
- Union modes number 8 in the main text and Table 1, but 7 in the supplement's prose. I used 8, which makes the total 50.
- The bar repeat is 60 s in the Methods and 10 s in the Figure 11A legend.
- A publisher correction exists (pcbi.1005855). I could not open it; a search summary says it only concerns the size of four figures.

The receptive-field and LN claims also need the checkerboard stimulus and its alignment to the spikes. I did not open the dataset's files, so the author must check that they are there.
