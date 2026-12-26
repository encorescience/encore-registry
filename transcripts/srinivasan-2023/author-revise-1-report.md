The round-1 revision is written, but **the fly notebook could not be re-run**. Zenodo refused the entry's download (403, "unusual traffic from your network") at every check from about 05:20 to 08:55 UTC. I did not disguise the client to get past the block.

`entry.py all` therefore reported a failure: the mouse (227 s) and model (752 s) notebooks passed and the fly notebook failed. `entry.py check` gives 0 errors. Nothing is committed.

**Outcomes changed (3, all to the verifier's view)**
- `mouse-fig2g-overlap-low`: reproduced to partially reproduced. Both percentages are met only when odors are also paired with themselves, which the parent claim does not accept as enough.
- `mouse-figf-mixed-reliability`: not reproduced to partially reproduced. Only the part on 4 or 5 later responses fails.
- `fly-fig6abe-learning`: reproduced to partially reproduced. The gain at reliability 1 only ties with that at 2, or falls below it.

The totals are now 34 reproduced, 12 partially reproduced and 4 not reproduced, the same as the verifier's.

**Added or corrected**
- **Decoder null:** with shuffled odors, LDA still gets 0.51 from reliable cells in the mouse, against 0.60 observed. The conclusions now say that the usual chance levels do not apply to the zeroed sets.
- **Noise check:** before the odor, 6.7% of cells per trial already count as unreliable and none as reliable.
- **Video:** it is already motion corrected, and its frame count does not match the recording, so the Figure 8 shifts stay missing.
- **Odor onset:** I had overstated this finding. An undescribed `flow` series steps up at 10 s, so the finding is now minor.
- **Model:** the single-synapse circuits now use 150 KCs, and the 15 and 20 synapse and other strength variants are run. No model outcome changed.
- **Other fixes:** the window summaries count rows without similar pairs apart, and the docstrings quote the R lines they follow.
- **Record:** all 50 claims are recorded under `verifications` (47 agreed, 3 disagreed). There are four new findings, one new question for a reader and one updated question.

**Not done**
- Three fly outputs are coded but have never run on the real data: the shuffled-odor null, the unrounded gains with the tie test, and the fly variability with the threshold subtracted. The record says so for each claim.
- The numbers in the fly conclusions are those of the first run, and the executed fly copy is still the first run's. Re-run the entry once Zenodo answers and before round 2, then check the fly text against the new tables.
- The 918 units in Figure 8H remain undefined in the paper.
