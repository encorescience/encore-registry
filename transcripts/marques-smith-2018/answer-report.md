There was one question, on `fig6-spikes-retained`. I left the claims file unchanged and added the answer to `questions/marques-smith-2018.yaml`.

- **fig6-spikes-retained (claims file not changed):** The claim stands because the Results name the cell's PSTA waveform as the reference for the z-scores:
  - The Results first say "we extracted features for the PSTA waveform of each cell". They then take each spike's z-score "relative to that of the average waveform", which they call the "pure" spike waveform.
  - The Figure 6A legend calls that same trace the "Average waveform in cyan". A mean of per-spike features is not a waveform, so it is not a plausible reading of the text.
  - Where the paper's text and its code disagree, the protocol makes the text the main reading (Reader, step 2). The criterion already lists the code's reference (the mean of the per-spike features) as a variant, so the attempt can report that result as a variant. That the code's version gives 85.4% is a result on the data, not a reason to read the text differently.

I set `answered: 2026-12-15` on the question. `python tools/claims_check.py` reports 25 claims, 25 quotes and 0 problems, and the questions YAML parses. Nothing was committed or pushed.
