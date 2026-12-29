I worked through every point in the round-2 report. No outcome changed and nothing is under `proposed`. The entry re-ran cleanly with `python tools/entry.py all entries/patel-2026` (0 errors, 513 s), and every printed number is the same as before.

**Outcomes.** None changed. The verifier agreed with all 61 (11 reproduced, 5 partially reproduced, 10 not reproduced, 35 blocked). That includes ed5d as partially reproduced and ed9c as blocked (not_runnable), which it had disputed in round 1.

**What I added or corrected**
- **Code 4 as stimulation:** the nine stimulation outcomes (fig6c, fig6de, fig6f, fig6gj, fig6k, fig6lm, fig6n, ed8n, ed8op) now carry `assumed: true`. Their deviation says this rests only on the series comment. Cue responses do not differ between code-4 and code-3 trials (p = 0.41), and cohort 16, which the paper does not stimulate, has the same trial-code sequence. The notebook's mPFC intro, the result cells, the summary and the README table now say so. fig5b, fig5c and fig5d got a deviation noting that their "nonstimulated" reading depends on the same assumption; their outcomes do not.
- **Decoding (fig3h and ed6b):** the text now says three nonspecific mice lack an eligible water bout and one BLA-mPFC mouse (Cohort16-M3-1) lacks an eligible alcohol bout. With no bout rule, 7 of 9 nonspecific mice and all 7 BLA-mPFC mice have five bouts of each liquid. The accuracy is now 0.785. I fixed this in cell 66, the notes, the decoding finding and the round-1 response.
- **fig2c:** the text now says "most steps" holds at 0 mV (14 of 26) and fails at −20 mV (13 of 26).
- **Stimulus finding:** the verifier was right that the old statement was wrong. Cell 26 now shows that every usable cell records the current steps. In 11 cells the steps are 2.5 to 2.6% above nominal (512 or 513 pA at the nominal 500 pA), which is why they failed the 10 pA check. Only the 13 cells without voltage record no step. I rewrote the finding, the fig2c deviation, the `patel.py` docstring and the summary to match.
- **Neuron counts:** "two to three times" is now "1.6 to 3.3 times" in the README, the summary and the finding.
- **Findings:** finding 6 (forced-trial codes) is now critical, as the verifier would rate it. Finding 1 stays critical; the verifier agreed.
- **Round 2 record:** added under `verifications`, with a result for each of the 61 claims and the reviews of findings 1 and 6.

**Not done, and why**
- The k = 1 question on the fig3f criterion is already with a reader in `questions/patel-2026.yaml`. The verifier reported no new place where the claims file misreads the paper, so I added no question.
- Supplementary Table 1 is not under `paper/`, so no input-resistance number can be checked against it.
- One recording choice you may want to look at: for finding 6 I set `agrees: true`. The verifier checked cell 17 and said it would rate the finding critical, which matches the schema's definition of agreeing. It did disagree with the earlier "major" rating, so `agrees: false` with `severity: critical` would also be a faithful reading.

I deleted a `__pycache__` folder that a test script of mine had left in the entry directory. Nothing is committed.
