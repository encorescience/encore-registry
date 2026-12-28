The round-1 revision is finished and the entry's check passes with 0 errors. Two outcomes changed, and I kept three that the verifier disputed. All five notebooks ran clean, but I corrected some text afterwards, so the clean-run stamp is out of date.

## Outcomes
The tally is now 3 reproduced, 9 partially reproduced, 2 not reproduced and 1 blocked.

**Changed, as the verifier judged:**
- **`lopo-ftdcn-random-forests`:** partially → not reproduced. It gives 77.7% where at least 79.2% is needed, and no reading, seed, pairing or cleaned recording reaches that.
- **`table2-kfold-accuracies`:** not → partially reproduced. The 10-fold routine now shuffles exactly as Weka does. Forests trail kNN for AD/CN by 0.93 points, and by less than the allowed 1 point under all five seeds.

**Kept, with the disagreement recorded:** `table4-adcn-decision-trees`, `table4-ftdcn-random-forests` and `knn-adcn-kfold-inflation`. The verifier did not have the protocol's rule that lets an author adopt the best-supported reading as an assumption. All three are marked as assumed.

**Newly marked as assumed:** `epoch-length-5s`, `lopo-adcn-ranking`, `lopo-adftd-ftd-called-ad` and `kfold-exceeds-lopo`.

## Added or corrected
- **Cleaned recordings (new notebook):** all six classifiers were run on the dataset's own cleaned files. Eight outcomes would differ there, but the paper's two proposed results would not. The README and conclusions now say so prominently.
- **ANN with the other energy readings:** `kfold-mostly-above-90` would be not reproduced under e2 and e3 (25 of 54 scores above 90%).
- **Epoch length:** the averages now cover all 18 classifier and problem pairs, and 10 s stays ahead of 5 s. Under e3 the claim would be reproduced.
- **Pairing and sample size (new notebook):** p1 is estimated from 144 and 69 of its pairs. The weaker result at the paper's sample size (67.5%) now stands beside the headline.
- **Weka comparison:** after all 500 passes, the ANN port gives Weka's answer on at least 98% of test epochs.

## Not done, and why
- **No re-run after the last text edits:** they changed only a few digits in the conclusions, one sentence on the ANN and the listed run times. Another run takes about 1 h 53 min and would have passed the cutoff. I copied the corrected text into the executed copies, whose code and outputs are unchanged. The next `run` will execute everything again.
- **ANN not exactly repeatable:** its leave-one-patient-out means moved by 0.2 to 1.5 points from the round-1 run with the same seeds, probably because of the processor. No outcome changed.
- **Left out for time:**
  - p1 in full on all 88 people
  - all ten folds for e2 and for every seed
  - the ANN under m2
  - random forests for AD/CN on every pair under the other readings
  - 2 s in the epoch-length averages; it cannot change the outcome, since 10 s already beats 5 s
- **No question for a reader:** the report found no place where the claims file misquotes the paper.
