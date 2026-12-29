Round 1 of the revision is done: no outcome changed, and the verifier agreed with all 49 (40 reproduced, 8 partially reproduced, 1 not reproduced, none blocked). The entry was re-run from a clean environment, all three notebooks and the entry's checks pass, and the conclusions match the new numbers. The round is recorded under `verifications` in the attempt record.

**Corrected**
- **`fig6j-lick-production-simple-task`:** the main reading now follows the authors' own computation (line 219 of their script), with the earlier reading kept as a variant. With 10,000 samples the three intervals equal the printed ones to two digits, and all include 0. Three variants still exclude 0, all showing more licking; these are shown.
- **`fig6s1b-prestim-hit-rate`:** it stays not reproduced, because the protocol takes the outcome from the claim's own seed. The text now says this is sampling noise and no evidence against the paper.
- **Figure 1d claims:** the text now says that the reading that keeps some early-lick trials cannot be tested, because those trials are absent from the files.
- **`fig3s1b` and `fig4c`:** the notes now say how close the first is to its limit. They also say that the second may only reflect a different constant in the Methods and the code.
- **Findings and summaries:** I removed the finding that Figure 6j's printed intervals could not be obtained. I also repaired the broken summary tables in the notebooks.

**Added**
- **MM coding dimension (`fig4s1e-stimulus-cd-aligned`):** a variant that carries values over between areas, as the authors' script does. It reproduces the printed interval width (0.21) and can reach the printed mean, so it is a new finding about the paper's code. I ran our version of that loop, not the authors' MATLAB.
- **Trials removed by the paper:** trial counts match the authors' Zenodo arrays in all 49 recordings, and every lick outcome compared matches in all 130 inhibition sessions. The files therefore hold the trials the paper analysed.
- **Laser-only trials (Figures 6i and 6j):** a bootstrap that keeps each trial's two windows paired, and a check of lick coverage before the laser. In 26 of 829 trials the only lick before the laser is listed in the previous trial's row; counting those licks changes no outcome.
- **Units above the interval-violation limit:** I repeated the spike-based population tests without them, and no outcome changed.
- **Trial stop times:** in the inhibition files, `stop_time` falls after the next trial's stimulus in 18,410 of 39,211 rows. I added this to the existing start-time finding.

**Not done**
- L-ratio, drift and spike presence cannot be checked, because the files do not hold them.
- I did not add a questions file, because the verifier found no misreading of the paper that changes an outcome.
