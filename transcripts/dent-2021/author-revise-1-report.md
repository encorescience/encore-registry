I've handled every point in the round-1 report, re-run the entry with `python tools/entry.py all entries/dent-2021` (0 errors, notebook passes in 99 s), and recorded the round under `verifications` in `attempts/dent-2021-01.yaml`.

**Outcome changed**
- **music-no-coherence-effect: not_reproduced → reproduced (assumed).** The verifier showed the coherence reading I had adopted (Matlab's default settings with no mean removal) measures the COP offset, not the sway. The notebook now confirms it:
  - A synthetic trial with the same sway gives coherence 0.98, 0.83 and 0.12 at offsets of 0, 1 and 5 cm.
  - In the real trials that coherence falls as the offset grows (Spearman rho -0.44 to -0.52).
  - Matlab's default settings also read 0.122 Hz and 0.244 Hz, not the stimulus frequencies.

  I replaced the assumption with the claims file's estimator (ii), 20 s segments with the mean removed, which reads 0.100 and 0.250 Hz exactly. Under it the music effect is not significant (p = 0.32 at 0.1 Hz, 0.94 at 0.25 Hz). The verifier suggested partially_reproduced; I recorded that disagreement, since this criterion only allows reproduced or not reproduced.

**Outcomes kept, now marked as resting on an assumption**
- **no-matching-enhancement stays not_reproduced.** The notebook now states that the result depends on how the criterion's "raising sway above both" is read. Judged from the translation cell means it is not reproduced; judged by post hoc tests within translation it would be reproduced. I adopted the cell-means reading because the criterion names the interaction as the test. The interaction (p = 0.0499) is significant in 7 of 8 subject-set and filter variants, and 0.1 Hz music has the highest translation mean in all 8.
- **music-ml-velocity stays partially_reproduced.** It is significant without S10 (p = 0.026) and without S19 (p = 0.0075), but not in the three variants that keep S19 (p 0.068 to 0.079). Using the 26 complete subjects is stated as an assumption.

**Added or corrected**
- **Window:** the coherence now uses Matlab's symmetric Hamming window, and the frequency bin each estimator reads is printed.
- **Chance level for coherence**, using a random reference phase in each segment under the claim's seed and four more: null mean 0.218, 95th percentile 0.57 to 0.58 for all five seeds. 85% of translation trials exceed it, against 7 to 8% of the others.
- **Sensitivity tables** for single-pass filtering, unfiltered velocity, dropping S10, and three ways of handling S19 (its WR trial filled, its WR and WOR labels swapped, S19 left out).
  - Without S10, the ML RMS and sway-area interactions become significant (p 0.010 to 0.030).
  - Unfiltered velocity removes the visual effect on ML velocity (p = 0.44).
  - No variant brings any F value within tolerance.
- **Tables the verifier asked for:** each coherence reading's outcome for music-no-coherence-effect, and the post hoc tests for Matlab's default settings with the mean removed.
- **Text:** the notebook says the two sway-area readings are identical tests. The measured value for visual-ap-coherence is now 143.48 (adopted reading). The coherence methods finding has the new p-values. Notes, the notebook's conclusions and summary, and the README match the new numbers.

**Not done, and why**
- **Reading the recorded stimulus** for coherence still cannot be run: the dataset holds no stimulus channel.
- **No new question for a reader:** the report did not say the claims file misreads the paper.
- **No round-2 severity review:** no finding is rated critical.
- **Data source changed:** physionet.org did not respond during this run, so the helper now reads from PhysioNet's public S3 bucket, which physionet.org redirects to. Every file is still checked against the version's checksums.

Some untracked dotfiles and a `scripts` entry appeared at the repository root. They are device files the sandbox mounted, not files I made, so I left them alone. Nothing is committed.
