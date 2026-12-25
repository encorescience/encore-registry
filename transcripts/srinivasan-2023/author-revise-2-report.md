The round-2 revision is finished. All three notebooks pass (mouse 275 s, fly 67 s, model 842 s) and `entry.py check` gives 0 errors. Only the cells I edited changed; every other printed output is the same as before. Nothing is committed.

## Outcomes
No outcome changed and nothing is under `proposed`. The verifier agreed with all 50: 34 reproduced, 12 partially reproduced, 4 not reproduced.

Two outcomes are now also marked as resting on an assumption, which makes 17 in all:
- **`figb-mouse-more-variable-than-fly`:** the paper's code subtracts the response threshold for the mouse but not for the fly. With it subtracted in both, over significant trials, the fly has the higher mean variability (CV 0.766 against 0.757), and the claim would not be reproduced.
- **`mouse-odor-name-link`:** with the other dF/F readings the calls agree in only about 89% of cell trials, below the 95% the criterion asks for.

## Added or corrected
- **Fly decoder:** with shuffled odors, reliable cells still reach an accuracy of 0.481, against 0.571 observed. Their lead over unreliable cells is therefore no evidence that they carry more odor information, and the text now says so.
- **Mouse unreliable cells:** the evidence that they carry odor information is weak (p 0.050 with the code's split, 0.358 with 5 folds). I added the shuffles under four more seeds for this claim and for the fly decoder.
- **Fly learning model:** the text and finding 11 now give the result under both rules for calling a response.
- **Values that could not be traced:** the notebook now prints the fits and distances for windows a and c, the description of the video, and the rows without similar pairs. One wrong sentence about window c is fixed.
- **README:** it now says 14 of 33 mouse outcomes rest on the smoothing step, and 57 of 69 printed mouse values are met.
- **Findings:** the V1 area label is now its own finding, rated `major`, with its own cell. Two are new:
  - The raw imaging series in the cited version points to files on local drives.
  - The paper's comparison of species uses unlike size measures.
- **Record:** round 2 is recorded for all 50 claims. The outdated round-1 notes about the missing fly output are corrected.
- **Question for a reader:** which size measure applies to the fly in the variability claim.

## Not done
- The criterion questions on `mouse-fig2g-overlap-low` and `mouse-figf-mixed-reliability` are still with a reader. Either answer could move its claim to reproduced.
- The 918 units in Figure 8H remain undefined in the paper.
- The verifier rated no finding `critical`, so the round has no entry under `findings`; its comment on the V1 label is recorded under `reviewed`.
