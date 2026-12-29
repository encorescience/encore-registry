The round-2 revision of `pimentel-2017-01` is finished. No outcome changed and none is proposed for a third round: 13 reproduced, 7 partially reproduced and 13 not reproduced. The entry was re-run from a clean environment and passes with 0 errors in about 11 minutes. I looked up the decimals and larger counts in the conclusions and notes in the new outputs. The ones not printed there are the paper's values, thresholds, derived figures or figures from other cells.

**Outcomes**
- The verifier agreed with all 33. Its round-1 disagreement on `bidmc-karlen-retention` is withdrawn.
- `capnobase-larger-window-trend` (not reproduced) is weaker than the verifier saw. With RIIV taken from the PPG troughs added, 1280 of 5760 combinations give this outcome, 2200 give partially reproduced and 2280 give reproduced. I kept it because it rests on the readings the paper best supports. The conclusion now says it is the least frequent of the three and lists what it depends on.

**Added to the notebook**
- **RIIV from troughs:** this is now part of every joint combination, so all the counts are updated. The cells also print which readings all combinations with a given outcome share, which confirms the two "all of them" statements the verifier could not check.
- **`.breath` files:** the marks are now decoded from the files. All 216 missing marks are at samples both annotators marked, and 79.3% and 18.7% are unchanged. The recordings' header and notes files say nothing about it. The verifier agreed this finding is `critical`.
- **Other outputs:** the direction of each signal's error, the range of post-hoc p-values, the outcomes split by how Shelley's spectrum is computed, and the window lengths in samples.

**Corrected**
- I rewrote all the unsupported sentences the verifier quoted, in the notebook, README and record, and corrected the running time.
- The caveat that the paper supports an unpadded spectrum less well for Shelley than for Karlen is now in the record, notebook, README and the question to a reader.
- The round-1 record now has the missing problems 5 and 7, and a note that its cell numbers refer to the older notebook.

**Not done**
- **Beat detector comparison:** the check of the ports against their MATLAB sources is still outside the notebook, as disclosed.
- **Two signal readings:** beats found on the whole recording, and the PPG at 125 Hz, were run only on their own. The text says so.
- **Open method details:** how Nilsson was automated, the flat-line threshold and the divisor of Karlen's SD remain questions for the paper's authors.
- **New question for a reader:** none was needed, because the misreading the verifier reported was already asked.

Nothing was committed. The modified files under `tools/` were already changed before this run, and I did not touch them.
