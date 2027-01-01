**Checker result:** `claims/lu-2023.yaml: 23 claims, 21 quotes, 17 statistical values, 0 problems`. I re-ran it after the edits and the result was the same.

**Ready for an attempt: yes.** No expected value, tolerance, p-value, quote or claim id was wrong or changed. The main findings are covered, and every claim comes from this paper.

I re-read the authors' code on OSF and the NeuroRA defaults, and compared the file with the published Figures 2 and 4. I also looked at the authors' own result images on OSF, which are derived from this EEG. I did not open the dataset, their preprocessed EEG or any numeric results.

**Changes to the shared methods in the header**
- **Code read:** `models.zip` and `figures.zip` were missing from the list. The deposited images match Figure 2A but not Figure 4A or 4B, and the file now says so.
- **M4 (cluster test):** The code keeps the observed clusters fixed in every permutation, which the file did not say. Similarity time courses are tested from 0 to 1500 ms, not over all 100 bins.
- **M6 (network changes):** Equation 1 is garbled in the text file, so I wrote it out from the article's MathML.
- **V4, O11:** The deposited Figure 4 scripts and parameter sets can no longer be read as the source of the published figure.
- **O6:** I added the paper's evidence for counting only active nodes.
- **O8:** The drawing scripts rank PCA components, not raw activations. The file had this wrong.
- **O9:** The 307-component check does not test the untrained network. I added a seed rule for claims of absence, marked as the reader's own.

**Changes to claims**
- `suppression-diminishes-with-delay`: the statement now says "neural representation", as the paper does, not "response".
- `fig4a-fatigue-none-layers-6-8` and `fig4a-sharpening-almost-none`: these judge absence, so the readings they left loose are now fixed.

**Still open**
- **Scrambled faces, New vs. Immediate:** the text ends decoding at 1500 ms, but Figure 2A ends it at about 1060 ms. Both readings are kept.
- **Figure 4 claims:** the network-modification scripts were never deposited, so these outcomes will rest on assumptions.
- **Iterations and permutations:** the Methods say 100 and 5000, but the deposited scripts use 10 and 1000. The Methods are followed and the code's values are shown as variants.
- **Judging rules:** the paper gives no measure for the time-window rule or for words such as "pronounced", "minimal" and "weak". Those criteria are the reader's.
