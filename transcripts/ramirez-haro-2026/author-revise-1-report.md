The verifier agreed with every outcome, and none changed in this revision. The entry passes its checks, and a final clean run (24 minutes) gave the same results as before. Round 1 is recorded under `verifications`, with the verifier's reason and my response for each claim. Nothing is committed.

| Outcome | Claims |
|---|---|
| Reproduced | 7 |
| Partially reproduced | 3 |
| Not reproduced | 1 |
| Blocked (behavioral data missing) | 4 |

**Corrected**
- **Object-name check:** its search pattern was wrong, so it printed no names. It now shows one name for each of the 30 object codes, with artificial and biological objects separated by the first digit.

**Added**
- **Illusion decoded from partial images only:** the onset is 177 to 179 ms, not 149 ms, which would make `fig3-alignment-decodable` partially reproduced. The object's lead over the illusion would then be within tolerance only when read from the accuracy curves. The peak claim gives the same answer in the main analysis.
- **Sample standard deviation:** no category or object onset moves, and the reversed order in `objects-decoded-before-illusion` disappears.
- **MNE and scikit-learn comparison:** it now covers three participants, including sub-12 and sub-26, and agrees.
- **Authors' code:** the lines the analysis relies on, and the runs their notebook prints, are now read from their repository and shown. The code is listed under `inputs`.

**Conclusions reworded**
- **`fig4c-object-no-sustained-effect`:** now opens by saying the disagreement is about the word "sustained", not the data.
- **`fig4c-category-no-alignment-effect`:** now says it would not be reproduced with the 12 folds in the authors' code, and that nothing is seen near 200 ms.
- **Other cautions:** the text now covers the unstable aligned category onset and the high Bayes factors before stimulus onset.

**Not done**
- **Noisy channels** stay in, because the paper describes no rejection.
- **Missing participants** cannot be recovered from the dataset.
- **Published figures** were not available, so the curves are not compared with them.
- **Questions for a reader:** none added, as the verifier found no misreading of the paper.
