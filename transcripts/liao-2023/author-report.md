I've tested all 31 claims and none is blocked: 21 reproduced, 5 partially reproduced and 5 not reproduced. The entry is at `entries/liao-2023` and the record at `attempts/liao-2023-02.yaml`. `entry.py check` reports 0 errors, the notebook passed `entry.py all` in 18 min, and the handover package is built. Nothing was committed. I did not come across any earlier attempt.

**(1) Outcomes**

| Claim | Outcome |
|---|---|
| methods-cohort | reproduced |
| fig1f-pitch-three-gaussians | partially reproduced |
| fig1g-yaw-single-gaussian | reproduced |
| fig1h-sniff-frequency-by-state | partially reproduced |
| fig1i-foraging-near-food | reproduced (1,167 trials, 10 rats, as in the paper) |
| fig1j-rearing-near-wall | reproduced |
| fig2abc-yaw-breathing-coherence | reproduced |
| fig2d-yaw-locked-both-states | partially reproduced (the CW+CCW sum control is not flat) |
| fig2d-yaw-lag-difference | partially reproduced (measured −1.6 / +0.8 ms, paper 11 ms; "partial" only because the criterion counts any positive difference) |
| fig2d-cw-ccw-balance | reproduced |
| fig2e-pitch-phase-shift | not reproduced (shift 0.74–0.83 π) |
| fig2d-roll-state-dependent | reproduced |
| figs1-neck-locked-to-head | reproduced |
| fig3e-neck-onset-modulation | reproduced |
| fig4d-orofacial-timing | reproduced |
| fig5a-neck-subgroups | not reproduced |
| fig5b-neck-coherence-significant | reproduced |
| fig5b-neck-phase-shifts | not reproduced (2 of 5 shifts within tolerance) |
| fig5c-orofacial-activation-phase | not reproduced |
| fig5d-orofacial-phase-shifts | partially reproduced (deflector nasi 0.648 π matches) |
| figs2ab, figs2c, figs2d | reproduced |
| fig6bc, fig6de, figs3ab, figs3cdef, figs3f | reproduced (S3C–F counts 5, 11, 16, as in the paper) |
| figs3g-bilateral-coactivation | not reproduced |
| model-neck, model-nose | reproduced (19.19, −13.33 and 11.79 rad/s) |

**(2) The dataset, assumptions and questions**
- **Data match the paper.** Rats, implants per muscle, trials and coherence segment counts match the paper almost exactly; for example foraging segments SM 1,808 against 1,803 in the legend, and rearing 67 against 67.
- **Code exists, contrary to the claims file.** The claims file says the paper links no code, but the dandiset's description links the authors' repository, https://github.com/Rhythm-n-Rodents/CURBIO_SL_DK. I read it at commit 876c6f1, followed it for details the claims file leaves open, and listed it under `inputs`.
- **Findings about the data:**
  - Major: the NWB files do not name the 36 data columns, the muscle on each EMG channel, or which sessions have the torso sensor. This information exists only in the GitHub repository.
  - Minor: for SLR107 and SLR108 the repository puts the right cleidomastoid in a column that holds only zeros.
  - Minor: the files are not corrected for the 9.5 ms sensor delay that every figure script removes, and nothing says so.
- **Findings about the paper:** the Results and the Figure 2E legend disagree (π against π/2). The figure scripts also choose rats, session types and EMG channels per figure without the paper saying so.
- **Questions for a reader** (`questions/liao-2023.yaml`): for fig1f and fig1h the criterion fits by least squares. The authors' scripts fit by cross-entropy, and that fit reproduces every value, including the paper's r² of 0.983. Least squares misses one threshold (1F) and two SDs (1H), so both are recorded as partial.
- **Assumptions:** none flagged `assumed`. Choices I made myself are recorded as deviations: the "final quarter" window in 1I, per-rat scaling for the pooled reading in 3E, and the side-peak rule in S3G.
- **No questions for the paper's authors.**

**(3) Where the protocol was unclear**
1. The code is linked from the dataset, not from the paper, and the claims file says there is none. I treated it as the paper's code (reader step 2 order) and recorded it as an input.
2. A criterion naming a method that contradicts the authors' code is not quite "misreading the paper". I asked a reader anyway, tested as the file has it, and showed the code's method as a variant.
3. The "readings" for state assignment (S) are settled by the code, so I ran only reading (a). Every other reading the criteria list was run.
4. `measured` cannot be filled when the criterion's own method produces no value (1F has no upper intersection), so I left it out and put the numbers in the notes.
5. A partial-outcome rule can be met by a difference smaller than one sample (the yaw lag claim). I applied it literally and said so in the notes.
6. For speed I streamed each file's contiguous main dataset with parallel HTTP range reads, not remfile. Nothing was written to disk.

**(4) Runtime and failures**
The notebook takes about 18 min, 15 of them streaming about 85 GB, with a peak of 7.7 GB of memory. During development I cached the loaded data in a temporary directory outside the entry; the notebook itself streams. Nothing failed. `entry.yaml` gives a runtime of 25 min against the 18 measured; I left it because editing it would force a re-run.
