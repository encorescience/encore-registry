I've written `claims/dash-2025.yaml` with 50 claims. It passes the schema, and the checker finds all 50 quotes. It still exits non-zero on two p-values, because it can't match the form they are printed in. I confirmed both by reading: 1.8326e-04 (Figure 3 supplement 6) and 5.3013e-04 (Figure 5 supplement 4).

## Read
- **Text:** the PubMed Central full text (PMC12431778), with Methods and every figure and supplement legend. The only additional file is the MDAR checklist, which I did not read and no result rests on.
- **Figures:** no PDF was supplied, so I saw no figure images.
- **Code:** the paper's GitHub repository at commit 11d27bc. It has no statistical tests, skill measures, Day 2 analysis or 5-class decoding script.
- **Dataset:** I did not look at its files. I did see the registry's own summary of it (title, MEG and MRI, 31 subjects).

## Counts

| | Claims |
|---|---|
| Total | 50 |
| With quotes | 50 |
| With statistics | 17 |
| With expected values | 25 |
| With criteria | 49 |

The claim without a criterion is the single-participant t-SNE example (`fig4a-tsne-subclusters`), for which the paper gives no measure or test.

## Left open, with the readings named
- **Behaviour:**
  - 4 or 5 transitions per sequence, and 10 or 11 rests in early learning
  - what "95%" refers to
  - how an error is counted
  - which trials define the overnight gain
- **Decoding:**
  - which atlas labels make up the 8 regions, and which ICA components were removed
  - which Day 1 decoder is applied to Day 2, and how control keypresses are labelled
  - the number of keypresses used per trial in 2-class decoding
- **Contextualization:**
  - distance in hybrid features or in the LDA space
  - what is summed for the offline against online test
  - cumulative or per-rest gains, and ordinary or robust fit
  - the Day 1 reference for retention, and the Retest value the controls are compared with

## Code departs from the Methods
The criteria follow the Methods and keep the code's choices as variants:
- It reports the best of 8 folds, not the mean over 8 splits.
- It fits the LDA reduction with the test labels included.
- It uses different windows for different fingers.
- It sets windows in samples, so "200" is 333 ms at 600 Hz.

## Missing or inconsistent in the paper
- **No test or p-value:** several trend, "similar" and "comparable" findings have none, nor do retention and the Day 2 control reductions. Those criteria use tests the paper applies elsewhere and say so.
- **No number in the text:** accuracy from the ICA artifact components appears only in a figure.
- **Conflicting numbers:** the file's header lists these, including:
  - the 54.3% drop in misclassifications, which works out to 45.7%
  - the index finger false positive rate, called both highest and lowest
  - model parameters that put 95% of the gain at trial 15, not 11
