# Long, Hughes, Kumar et al. (2026) from dandiset 001700

Tests the findings of [Long, Hughes, Kumar et al. (2026)](https://doi.org/10.1038/s41467-026-76876-8)
on [DANDI:001700](https://dandiarchive.org/dandiset/001700/0.260729.2330), which holds the NAc fiber
photometry, hand-scored behavior and behavior videos of 45 wild-type and Oxtr 1-/- prairie voles in
the introduction, mating, partner preference test, reunion and stranger assays.

Of 50 claims, 30 are reproduced, 9 partially reproduced, 10 not reproduced and 1 blocked (quiet
rest, where the claims file's reading of rest is not the paper's). The outcomes and the numbers
behind them are in the attempt record,
[`attempts/long-2026-01.yaml`](../../attempts/long-2026-01.yaml), and in the notebook's summary.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

The behavior annotations in the files are BORIS media times, not times on the photometry clock;
the notebook converts them to the timestamps of their video frames, as the paper's code does.
Without this the behavior and the Delta F/F drift apart by up to two minutes within a session.
Six sessions are deposited twice and one partner preference test is split over two files. The
animals the paper excluded are listed only in its Supplementary File 1, which the helper copies.

Checks made in the notebook: counts of subjects, sessions and groups against the paper; the
sampling rate and unit of the Delta F/F; the video frame rate against the rate the scoring
assumed; the clock of the behavior against the Delta F/F (responses at true against shifted sniff
onsets); duplicate recordings; and the trace counts and F test degrees of freedom against the
paper's legends and Supplementary File 1; the helper's mixed-effects Cox regression against
statsmodels on simulated data; and the paper's demodulation of the raw channels, by rebuilding the
Delta F/F and comparing its event responses with those of the stored dFF.

- `reproduce_long_2026.ipynb`: the analysis. It takes about 22 minutes: streaming the 250 files
  (6 to 10 minutes), the per-sample assay-start tests (about 6 minutes) and the raw channels of the
  introductions and stranger rejection assays (about 6 minutes).
- `voles.py`: loading with the clock conversion, the events and traces of the paper's neural
  method, the behavior measures, the random-intercept LME, the mixed-effects Cox regression, the
paper's demodulation of the raw channels and the paper's exclusions. Other
  notebooks on this dandiset can import it.
