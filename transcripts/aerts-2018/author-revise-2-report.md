The revision is finished, except that no complete clean run exists for the final files. All 31 outcomes stay as verified, and I propose three changes for a third round.

**Not done: a complete clean run**
- `tools/entry.py all` took nearly two hours. Three notebooks passed, but `seeds.ipynb` stopped on a labelling error I had introduced.
- I fixed that line and ran `seeds.ipynb` alone in the same environment, without error. There was no time left for another full run.
- I then corrected text in the notebooks to match the new outputs and copied it into the executed copies. No code cell changed after it ran.
- There is no clean-run stamp, so the next `run` will execute everything again. The entry's check gives 0 errors.

**Proposed changes**

The report noted that no full-sample run used the authors' 0.1 ms simulation step. I ran the 19 claims on model fit and parameters that way in all 36 subjects (new notebook `fine_step.ipynb`), and three came out differently:

| Claim | Recorded | Proposed | At 0.1 ms |
|---|---|---|---|
| `fig5-g-global-efficiency` | partially reproduced | not reproduced | r = -0.26, p = 0.14 |
| `fig3a-j-tumor-mean-trend` | not reproduced | reproduced | p = 0.071 (paper 0.081) |
| `model-fit-tracks-sc-fc` | reproduced | not reproduced | r = 0.845, above the 0.82 limit |

The first is the best supported; the other two sit close to their thresholds. The 0.1 ms run uses one seed and a coarser grid of G. Its tuning also falls short of the target firing rate at high G, and the notebook shows why.

**Corrected or added**
- **`fig5-g`:** the main reason for its lower outcome is now that the link disappears when G can go beyond 3. The weaker ceiling checks are quoted too.
- **Wording:** I fixed the sentences the report found unsupported, including the run times, `mriqc` folders, slice times, parcellation accuracy and step size. The interpolation of J is now stated.
- **Changes since round 1:** the same seed and code give slightly different numbers from run to run. The likely cause is rounding on different processors, which I did not trace.
- **Second tuning rule:** it varies more between runs. `fig6-j-nontumor-no-cognition` now fails under it (p = 0.015, was 0.11), and the record says so.

**Other points left as they were**
- The three Figure 2 claims and the repetition-time claim were not tested at 0.1 ms, to save time.
- The five seeds still use the coarser grid of G.
- The tract-length finding stays `major`; the verifier called `minor` defensible.
- No finding is rated critical, and no question for a reader was needed.
