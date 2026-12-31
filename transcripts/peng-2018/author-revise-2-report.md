The round-2 revision of `peng-2018-01` is finished. No outcome changed and none is proposed for change, so a third verification round isn't needed. The final clean run passed in 264 s, the entry check gives 0 errors, and nothing is committed.

The 31 claims stay at 16 reproduced, 8 partially reproduced, 4 not reproduced and 3 blocked. The verifier agreed with all of them.

## Added
- **The -1 marks in the S1 analysis (the main open point):** the S1 analysis ignored the files' -1 marks without saying so, which kept one marked stimulus in sub-014's pre-scan before morphine.
  - This is now a stated assumption on every S1 claim, and I ran the analysis with the marks used.
  - No S1 outcome changes. For `fig8c-s1-morphine-attenuation`, p goes from 0.066 and 0.074 to 0.063 and 0.072.
  - I also ran thresholds 60 and 70 with the marks used. No claim changes at 50, 60 or 70, so the differences from 80 to 100 come from the threshold.
- **Missing outputs:** the notebook now prints the clusters behind the `fig5a-morphine-maps` subject swaps, a scan-by-scan comparison of Supplementary Table 1 with Table 1, and the total run time.
- **Missing results in the notes:**
  - `fig4c-morphine-vs-placebo-60min`: the nadir results, p = 0.055, 0.081 and 0.123, none of which passes.
  - `figs4-hbr-ba10`: sub-017 in place of sub-018.
  - `fig5b-placebo-maps`: leaving out paper subject 1.
  - `figs10-hbr-s1`: ordinary degrees of freedom.

## Corrected
- **Readings a, b and c:** the text now lists all eight outcomes that all three would change, and the four that only some would.
- **Channel numbers:** the finding now says three of the four BA 10 channels match, not all of them.
- **Supplementary Table 1:** the finding now says it has fewer stimuli in total (184 against 218), but not in every scan.
- **Threshold 95:** the record now says the files cannot show that the rule was fixed before the responses at 95 were seen.
- **Smaller wording:** I fixed the fifth-channel sentence in `fig3a-noxious-ba10-decrease`, the README run time and the paraphrase of the verifier's round-1 remark on misreadings.

## Not done
- **Not settled by the files:** the one-stimulus margin of 95 over 100, which subjects were left out, the channel numbering and the shared clock stay as stated assumptions or limits.
- **Questions to a reader:** none, because the verifier found no misreading that changes a criterion.
- **Critical findings:** none are rated critical, and the verifier would not raise any, so that part of the round's record is empty.
