No outcome changed. The verifier agreed with all 21 claims as reproduced, so I recorded nothing under `proposed`. The re-run (`python tools/entry.py all entries/guy-2023`) passes with 0 errors, and its numbers match the corrected text.

**Text corrected**
- **unscaled-sum-r2:** the conclusion, notes and Summary no longer say the match to 0.69 depends on keeping the 26 low-expiration trials. Without them the claim would still be reproduced, in 2 of 8 combinations instead of 8 of 8 (0.792 per kg and 0.753 in L under B1/B2, V1, P2).
- **First-breath and hysteresis variants:** the README, Summary, sensitivity cell and record now say these were run only for the five pooled R² claims. I did not extend them to the other claims; the verifier asked for the wording to be accurate, not for more runs.
- **Zero crossings:** "hundreds per trial" is now the medians, 82 and 122.5, in the Summary and in the docstring of `cpapbreath.py`.
- **Where infinite subject medians occur:** cell 63 and the fig15 notes now give the full list from cell 97.
- **README:** "expiratory flow near zero" is now "expired volume under 20% of inspired".
- **Round-1 reasons:** added the two gaps the verifier named (problem 4, and M1 end gaps under 1 mm). The round-1 responses that overstated things are marked as corrected in round 2.

**Outputs added**
- **Cell 16:** a summary of all 269 raw unit files. Every one ends with 146 to 149 rows of negative time (about 1.5 s) at 108 mm. Finding 4 now states this for all files.
- **Cell 18:** the raw sample counts for all three of subject 2's normal trials, 12500 each, which supports finding 6.
- **Cell 19:** prints the number of trials under 1% directly. It is 7, which confirms finding 1 as written.
- **Cell 82, the loop-area caveat:** two new helpers in `cpapbreath.py`, `self_crossings` and `enclosed_area`, which counts every part of a loop as positive area.
  - Some loops do cross themselves: normal and deep at ZEEP, and normal at 4 cmH2O. At 8 cmH2O none do under M1.
  - Using the enclosed area, the per-PEEP verdicts stay the same in every combination and with both loop closures. At 4 cmH2O normal rises from 0.001 to 0.059 but stays below deep (0.151); at ZEEP deep stays below normal (0.044 against 0.161).
  - The fig12 notes, a deviation, cells 81 and 83 and the Summary now say this.

**Recorded**
- Round 2 is under `verifications` in `attempts/guy-2023-01.yaml`, with a reason and response for each of the 21 claims. Claims the verifier made no specific point on say so.
- The round has no `findings` entries, because no finding is rated `critical`. The verifier confirmed finding 1 is correctly rated `major`.
- I added no question to `questions/guy-2023.yaml`: the verifier reported no place where the claims file misreads the paper.

Nothing is committed. The untracked dotfiles and `scripts/` in the checkout are not from this run, and I left them alone.
