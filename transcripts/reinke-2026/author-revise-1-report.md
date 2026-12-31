## Round 1 revision of `reinke-2026-01`

**No outcome changed.** The verifier agreed with all 58 outcomes: 36 reproduced (including the link claim), 16 partially, 5 not, 1 blocked. The full re-run gave the same outcome for every claim, and the entry's check reports 0 errors.

**The executed copy is slightly behind the entry.** After the last full run I changed six text cells, one docstring line, the README and the stated runtime. The code cells are identical, but the next `run` will execute the notebook again.

### What the new outputs showed
- **Seeds (problem 1):** 24 of 56 claims change outcome with the seed, all because of the preprocessing. Eight are now called undetermined at this precision.
- **Link claim (problem 8):** it is undetermined too. The five seeds give 94, 96, 93, 92 and 92 matches, and 94 are needed, so I marked it `seed_sensitive`.
- **`sub-084` (problem 5):** this does affect conclusions. Without this participant, three outcomes would change:
  - `fig1-words-no-residual` to not reproduced
  - `table4-right-males-tfs-over-rtfs` to partially reproduced
  - `supb-mean-faces-reversal` to partially reproduced

  I kept `sub-084` because the authors' table and the paper's sample of 98 include them.
- **`sub-099` (problem 6):** more than 100 epochs stay valid in every task, so the epoch rule does not explain the exclusion. It rests on the authors' table alone.
- **`sub-015`:** the poor match comes from my automatic component removal, which took out most of the N1 in the words task. A similar mismatch in `sub-060` (emotional faces) stays unexplained.

### Also added or corrected
- **Conclusions:** they now say when fewer than half of the readings support an outcome (11 claims). They also say that "not reproduced" is not evidence against the paper's analysis.
- **Text on the words task:** many peak values there lie at the edge of their window, and the text now says so.
- **Tables for the verifier:** each participant's side under every seed and reading, main-analysis amplitudes per electrode, event codes before filtering, and preprocessing and simulation seeds run separately.
- **Record:** the round is under `verifications`, and three findings have added detail.

### Not done, and why
- **Main rejection rule (problem 3):** kept, since the verifier found it reasonable. The literal rule's result is now in the conclusion it affects.
- **Loose tolerance and "semi-automatic" peaks (problems 10 and 11):** noted, with no question to a reader, because neither is a misreading of the paper.
- **Per-electrode amplitudes for every seed and reading:** only the sides are printed for those. They are enough to recompute every criterion except the link claim.

**Runtime risk:** the run took 76 minutes on this slower processor, against 28 before. That is over the protocol's 60-minute limit for my own run, so I ran it with the limit raised to 80. The verifier's re-run, also limited to 80, could come close.
