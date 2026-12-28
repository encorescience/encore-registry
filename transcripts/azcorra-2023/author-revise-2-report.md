The round 2 revision of `azcorra-2023-02` is finished. The entry passes its checks and a clean run (286 s), and nothing is committed.

## Outcomes
No outcome changed, and none is proposed for change: 20 reproduced, 6 partially reproduced, 2 blocked. The verifier agreed with all 28.

## Main new result
The verifier suspected that the paper swapped two printed pairs of means, so I computed the second measure (Extended Data Figure 6g).

| Panel | Printed, Vglut2 / Calb1 | Here, Vglut2 / Calb1 |
|---|---|---|
| 6f | 0.35 / 0.23 s | 0.460 / 0.315 s |
| 6g | 0.47 / 0.34 s | 0.327 / 0.228 s |

- **Support for a swap:** each pair here is within 10% of the means printed for the other panel, and 30% or more from its own. In two variants of 6g, Calb1 misses the 10% margin.
- **Outcome:** `ed6f-dec-peak-timing` stays partial, because its criterion uses the means printed for 6f. The swap is now a question for the paper's authors.

## Corrected or added
- **Finding 1 (raw and processed clocks):** it stays `critical`, as the verifier agreed. All 1190 files with a raw series are now tested, and 18 are off. Velocity is off by the same amount in all 18, and so are the reward events in the 14 files that have them.
- **Finding 2 (reward tags):** it now covers every file with stimuli. On 19 dates, 547 of 773 small rewards are tagged `long`.
- **Finding 3 (truncated files):** lowered to `minor`, as the verifier rated it. I also found an eighth file.
- **New finding 17:** the published code's minimum transient rate would exclude all 832 recordings the analysis starts from, so the stored signal-to-noise ratios were made with another minimum.
- **`ed1i`:** the missing variant, with the 5 s after stimuli kept, gives the same outcome.
- **Tests across mice:** these now cover five more claims. The order of Calb1 and Anxa1 in `fig2l` is not kept when angles are counted as in the claim's test, and the text says so.
- **Wording:** I corrected the other sentences the verifier quoted, including the Seurat versions and the origin of the edge conditions. My round 1 response on `fig2jk` was wrong and is acknowledged as such.

## Not done
- **Source data:** I removed the statement about the paper's Figure 2 source data, since no output shows it. The one source data file I tried again on the publisher's site returned an error, so the DAT air puff gap stays open.
- **Blocked claims:** I did not open the dropviz.org or Bioconductor data files, and the text says so.
- **Reader question:** none added. The verifier's remarks on the claims file concern its opening comment, not a misreading of the paper.
- **Figure 3a:** the recordings behind the legend's counts are still not recovered.
