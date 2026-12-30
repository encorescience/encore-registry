I checked the file and made five corrections. With them, the file is ready for an attempt.

**Checker result:** `claims/tuna-2026.yaml: 24 claims, 24 quotes, 33 statistical values, 0 problems`. This was the same before and after my edits.

All 24 claims match the paper in statement, quote, source, statistics and expected values. I worked out the degrees of freedom for every behavioural ANOVA, and they fit the rat counts given (24 rats with conditioning data, 31 otherwise). I also cloned the paper's code at the cited commit and confirmed the details the file takes from it: the channel rows, 1000 segments in the code against 200 in the Methods, 50% Welch overlap in the null script, and the PLV shuffle using the same mPFC phase for both pairs. Every main finding has a claim, and nothing comes from outside this paper.

**Changes, by claim:**
- **fig2jl-baseline-power-chr2-higher, fig4kl-baseline-plv-chr2-higher:** the file read the printed p = .02 as the exact p for complete separation, but that p is 0.029 and would print as .03. The printed value matches the normal approximation without continuity correction (z = 2.309, p = 0.021), the same z that gives r = 0.8165. The pass/fail rule is unchanged.
- **fig1d-conditioning-similar:** I removed a reading about the 20-s light period in extinction, which doesn't apply to conditioning.
- **fig2gi-baseline-power-above-null, fig3gi-extinction-power-above-null:** the code plots the group median z for ChR2 but the mean for mCherry. The file only mentioned the median, so both are now reported for mCherry.
- **grooming-increased-by-stimulation:** the paper says grooming continued into the intervals between stimulations. I added two readings for what is compared (stimulation periods alone, or stimulation periods plus intervals). I also noted that the rule "each ChR2 rat above every mCherry rat" is not from the paper.
- **fig5ij-extinction-plv-above-null:** the code plots extinction block 9, but the Figure 5 legend says the first 5-trial block. The criterion follows the legend and now says so.

**Still open (recorded under `checks`):**
- The supplement was not supplied: Figures S1 to S5, Tables S1 to S3, and the Source Data Tables. The three grooming claims and figs4-sustained-synchrony rest on it and have no numbers, and the per-animal z values against the null distributions are unknown.
- Neither the paper nor the code settles these, so the criteria list possible readings for each:
  - which recording channel is used per region;
  - which segments were excluded as artifacts;
  - the unit and model of the ART ANOVAs (the reported error df of 62 and 28 can't be derived);
  - the time window scored for freezing on each trial;
  - the shuffle function `shuffle_esc`, which is not in the repository.

I added the `checks` entry with `ready: true`. Only `claims/tuna-2026.yaml` was modified, and nothing is committed.
