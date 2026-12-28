The round-2 revision of `gaucher-2020-01` is finished. No outcome changed and nothing is under `proposed`, so no third round is needed. The verifier agreed with all 53 outcomes: 8 reproduced, 6 partially reproduced, 1 not reproduced and 38 blocked. The entry re-ran with 0 errors in 53 s, and nothing is committed.

**Corrected**
- **fig4s2 (wrong sentence):** the record said the effect came largely from one ferret, Naja. Without Naja the absolute r is still 0.188 (p = 0.024). With each ferret's means taken out it is 0.096 (p = 0.18), so part of the effect lies between ferrets. The claim stays not reproduced.
- **Selection flag `idx`:** treating it as the paper's selection of frequency-sensitive neurons is now recorded as an assumption, with reasons. All 13 tested claims that use the flag are marked `assumed`; the verifier had asked for at least two.
- **fig1cd:** which ferrets have in vivo surface images is now worded as a judgement by eye.
- **Smaller wording fixes:**
  - The authors' script has three correlation lines, not two.
  - 3595 of the 3604 neurons are in the authors' figures.
  - The mouse curves hold 1831 of the 1962 classified neurons.
- **Round-1 record:** I restored the verifier's qualifier on the claims file and its "Probably yes" on `fig5s4bc`. I also set that claim's round-1 entry to `agrees: false`, because the verifier called `true` generous.

**Added to the notebook**
- file digests for both published versions (all 31 files are identical);
- file dates for the stored best frequencies (BFs), and what the scripts read from those files;
- the script lines showing that BF is in Hz;
- the eight placement images;
- each ferret's position on the axis and mean BF;
- the fig4s2 correlation leaving out each ferret in turn;
- the missing mouse neurons by class.

**Not done, and why**
- **Missing mouse neurons:** 131 are not in the authors' curves. The script's minimum of three neurons per class may explain it, but the files do not label mouse fields.
- **Questions only the paper's authors can answer:** which ferret is ferret 1, whether the correlations used Hz or octaves, and why the flag marks 713 neurons and not 693.
- **Other mismatches:** field widths, depth spread and the agreement between automatic and visual classes stay reported but unexplained.
- **Reader questions and critical findings:** I added no reader question, because the verifier found no misreading that changes an outcome. No finding is rated `critical`, so there were no ratings to record.
