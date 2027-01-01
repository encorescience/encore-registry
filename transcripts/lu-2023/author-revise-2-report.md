The round-2 revision is finished: no outcome changed and none is proposed for change. The verifier agreed with all 23 outcomes: 9 reproduced, 11 partially reproduced, 3 not reproduced. Both notebooks passed the full run (20 and 49 minutes), the entry check gives 0 errors, and the notebook conclusions and record match the new numbers. Nothing is committed.

**Added**
- **Default filter with ICA for Figure 4:** this reading had not been run before, and it gives the same outcome on all nine claims that use the EEG.
- **All seven dataset snapshots checked:** this covers the participants table and the channel positions.
- **Shuffled labels for all nine pairs:** chance accuracy is 0.473 to 0.489, and no face type is clearly favoured.
- **More printed output:** significance before the image for every reading, the size and extent of the Sharpening clusters, and peak memory (about 10 GB).

**Corrected**
- **Filter choice:** the notebook, record and README now say it was not blind to the outcomes. Round 1 had already shown two of the three claims that changed as reproduced on the authors' epochs. The notebooks and record also say it departs from the filter the claims file names.
- **"Weak" Sharpening at layer 16:** the text now says this fails without dropout or with plain initialisation. The cells form one connected cluster, not several small ones.
- **Immediate against delayed, familiar over scrambled:** the extra interval near 0 ms begins before the image appears, and the text now says so.
- **Wording:** every other sentence the verifier listed was fixed, along with a statement missing from its round-1 reasons.

**Worth knowing**
- **Finding 4 (rotated channel positions) was partly wrong:** the README warning is only in 1.1.0, while the faulty positions are in 1.0.2 to 1.0.5. The verifier accepted `major` partly because the files disclose the conflict. I kept `major` because the `.set` files still contradict the positions, but the verifier has not seen this.
- **Results shift slightly between machines:** the ICA differs a little. Scrambled immediate against delayed now starts at 500 ms, not 480, against a limit of 504. Faces over scrambled now holds in three of five seeds, not four.

**Not done**
- **Another VGG-Face version:** I did not try one, so the network is still not shown to be the paper's.
- **PCA fitted per presentation condition:** this cannot be computed, and the text says so.
- **Critical findings and reader questions:** there were none to record.
