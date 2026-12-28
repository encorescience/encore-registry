The round-2 revision of `day-2011-01` is finished. The final run passed in about 6 minutes, and `check` reports 0 errors. Every number matches the previous run; only the timings differ. Nothing is committed.

## Outcomes
**No outcome changed and none is proposed.** The verifier agreed with all 22, and that is recorded claim by claim under `verifications`. No finding is rated `critical`, so there were none to review.

## The two points that bore on a conclusion
- **HVCX latency variability:**
  - The result now rests first on the five units that have an authors' list of trials: 0.087 ± 0.032 ms. All four expected values match, although this HVCX mean is 12% above the paper's.
  - The sixth unit, 6741 T4C4, has no list and gets a 3 SD window. This is now stated as an assumption wherever it matters, including the final sample.
  - If that unit alone gets the 1.6 ms window, the sample is 12 units from 8 animals.
- **README value for 6741 (37 µs):**
  - Both sets of stimulus times are now shown in both windows. The superseded times give 366 µs in the 1.6 ms window but 70 µs with 3 SD, so the window decides whether the unit passes the 125 µs limit, not the corrected times.
  - The misprint is still described as likely. The README's variance for that row is NaN, so it cannot be confirmed.

## Other corrections
- All ten minor points are fixed in the notebook, record or README.
- The details dropped from the round-1 Fig. 9C entry are restored.
- **New outputs:**
  - a check of the authors' burst-rate formula, which matches in all 19 cases
  - counts for different collision cuts
  - the true last-epoch latencies for session 6216
  - a cell showing the undocumented file formats
  - what `Toolbox.zip` says about cluster quality

## One addition you did not ask for
A comment in the authors' toolbox gives an L-ratio limit of 0.05, where the Methods say 0.1. With 0.05, the identified-unit counts match the paper (12, 5, 7 and 9). However, the total falls to 113 units against 134, and the 9.9 ms unit is lost. It is shown only as a variant, because the Methods decide.

## Not done
- **Reader questions:** I added none, because the verifier found no misreading. The earlier question about Fig. 6 stands.
- **Fig. 9C and 9D:** I did not mark these as `assumed`. The verifier called that defensible for 9C and noted that the later sessions add no HVCRA unit for 9D; the notes now give the reasons.
- **Schmitzer-Torbert et al. quotation:** the verifier could not check it, and I did not re-check it this round.
