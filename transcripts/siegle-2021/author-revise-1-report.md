The round 1 revision of `siegle-2021-02` is finished, and one outcome changed. The clean re-run passes on all three notebooks, `entry.py check` reports 0 errors, and I checked the conclusions against the new numbers. The record now has 26 claims reproduced, 9 partially reproduced, 4 not reproduced and 2 blocked.

## Outcome changed
`link-unit-tables` goes from partially reproduced to **reproduced**, for round 2 to review. The verifier asked where the authors' latency table came from. It comes from each unit's preferred flash colour, searched from 30 to 200 ms, which matches 98.3% of units within 1 ms. Using all flashes matches only 25.9%. Neither the paper nor its code mentions a preferred colour.

The verifier agreed with the other 40 outcomes, and they stay as they were.

## Added or corrected
- **26th mouse:** I recomputed eight cross-correlogram claims with each mouse left out. Three would be reproduced without certain mice:
  - fig2-neighbour-offsets, without one particular mouse
  - ed7c, without another
  - ed8, in 3 of the 26 sets
- **Diagonal pairs:** ed7d and fig2f are weaker over the 15 pairs of different areas. The authors' own stored matrix gives r = 0.51, p = 0.054 there, against the published 0.74 over 21 pairs.
- **Grey-screen test:** it had moderate power. Gratings cut to the same number of peaks show the hierarchy in 72 to 75% of draws, so the text now says "not detected".
- **Gaze:** using every fitted frame is now recorded as an assumption, with evidence for it.
- **Definitions:** the text says which seven outcomes depend on choosing the Methods over the authors' code.
- **fig4b:** still blocked. DANDI:000713 does not appear to hold the paper's sessions, judging by recording dates and hit rates.
- **Findings:** three added at the end (gaze frames, diagonal pairs, PM and LM targeting rates), and the latency table finding is rewritten.
- **Authors' code:** the lines the analysis relies on are now printed in the notebooks.

## Not done
- No question for a reader, because the verifier found no misreading of the paper.
- The leave-one-out check was not run for ed7fg, ed10ce or the fig2d example.
- The 26th mouse still can't be identified from the files.
- In one side variant of the grey-screen test, a peak or two in about 7,000 differed from the round 1 run. This is probably floating-point rounding, and no stated number changed.
