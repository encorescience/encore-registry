I worked through every point in the round-1 report, re-ran the entry (it passes its checks and runs in 1051 s), and recorded the round under `verifications`. Two outcomes changed, and one of them (human-bands) now needs a careful look in round 2. Nothing is committed.

## What changed in the outcomes

- **human-bands: not reproduced → reproduced.** Once the threshold search was widened and refined, one combination out of 48 gives all three human cutoffs within tolerance: SciPy Welch, cubic, mean removed, EM, unweighted crossing. At the chosen threshold the cutoffs are 0.0414, 0.1428 and 0.5711 Hz, against 0.046, 0.158 and 0.588. Nine thresholds from 0.407 to 0.512 per Hz give the match, and it holds under all five seeds. The match is thin: two of the three cutoffs sit right at the lower edge of their tolerance (0.04140 against 0.0414, and 0.1422 to 0.1429 against 0.1422). The record and the notebook say so.
- **rabbit-bands: reproduced → partially reproduced, marked `seed_sensitive`.** Under the claim's own seed no evaluation gives all three cutoffs. Under three of the four other seeds the same combination does (0.082, 0.323, 1.043 Hz). A fine threshold scan shows the round-1 match depended on a threshold whose human error differs from the best one found by only 0.0001.
- **Everything else keeps its outcome**, with new numbers. The dog's two-of-three match now appears only when the windows overlapping class-C segments are left out. The four body-mass claims stay blocked: the publisher's page still answers with a bot challenge.

## What I fixed or added

- **Problem 1 (zero-width GMM component):** the GMM's variance floor is now df²/12, the variance of a frequency known only to within one bin. A new cell compares it with the old floor. A new output shows where the bin-1 peaks come from: with the mean removed, 3268 of 4620 human windows have a peak on the first non-zero bin, against 20 without. So the mean removal causes them.
- **Problem 2 (narrow bands scored as zero):** band power now integrates the interpolated PSD between the cutoffs, so a band narrower than one bin keeps its power (human VLF is now 29.8% instead of 0%).
- **Problem 3 (threshold grid too narrow):** the grid now runs from 1e-4 to 100 per Hz, and no chosen threshold sits at an edge. Around each rule's best point, 21 more thresholds are tried. This refinement was my own addition: the claims file asks for the closest threshold, and the coarse grid was missing it. It is what produced the human match.
- **Problems 5 and 6:** normalising by the sum of the bins and leaving out windows that overlap class-C segments are now two more readings. The evaluations went from 96 to 384, and the exclusion cites the paper's passage on noise segments.
- **Problem 7:** Figure S2 now runs under every evaluation (470 rows) and prints the correlation within each mammal and the number of bins in each band.
- **One stated rule for the power-law claims:** claims whose criteria name no rule across combinations are judged on the primary combination, with every other evaluation counted.
- **New outputs:**
  - a five-seed check of the evaluation recorded for each band claim, and for the human match;
  - the rabbit's fine threshold scan;
  - per-reading match counts for each band claim.
- **Text:** finding 3's statement now reflects the human match; finding 2 gives the class-C segment counts (11 dog, 24 rabbit, 16 mouse). The README, summary and conclusions were rewritten to match the new numbers.

## What I did not do, and why

- **Body-mass claims:** I kept `blocked_by: other` where the verifier would give `data_missing`. The masses are in a published article, so they are not missing from the public record; this run simply could not read the article. The disagreement is recorded.
- **Questions file:** no `questions/behar-2018.yaml` entry. The verifier did not report a place where the claims file misreads the paper.
- **Seeds:** the full set of 384 evaluations was run under the claim's seed only. Five seeds were run for the primary combination and for the recorded evaluation of each band claim.
- **Mean removal:** it stays in the primary combination as an assumption, which the verifier called sound (problem 4).
- **Problems 8 to 11:** these did not affect a conclusion and needed no change.
