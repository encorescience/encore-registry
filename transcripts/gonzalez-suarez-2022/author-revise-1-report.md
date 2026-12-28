I went through every point in the round-1 report. No outcome changed. The entry re-ran cleanly with `python tools/entry.py all` (0 errors, notebook passes), and every conclusion matches the new numbers.

**Outcomes**
- **figs1-spatial-and-isolated:** the verifier would give not_reproduced. I kept partially_reproduced and recorded the disagreement. The criterion has no partial case, and the protocol uses partially_reproduced when an effect holds only in part. Here 4 of the 8 orderings hold under the main reading. The excitatory shift holds in both cases. The inhibitory shift holds in the centre of mass with spatial filters, and is absent for an isolated point under every reading.
- **The other 44 claims:** the verifier agreed, and nothing changed.

**What I added or corrected**
- **Problem 1 (A = 6 against A = 2 for fig1j, fig1m and figs1):** the claims file follows the Methods sentence that gives A = 6 for Figures 1 and S1, so I left the claims unchanged. I created `questions/gonzalez-suarez-2022.yaml` with this as a question for a reader. A new cell prints the PD curves from 150 to 500 deg/s under both values. With A = 6 the PD response is 0 from 350, 250 and 200 deg/s for tau_exc 20, 40 and 60 ms.
- **Problem 2:** with A = 2 the fig1j conclusion said "every part holds". In fact ND equals PD (both 0) at 3 points. I corrected this in the notebook conclusion, summary, README and record.
- **Problem 3 (the code's spatial filter):** a new variant cell runs the filter as the code computes it. It is 1000 times narrower than stated because of a seconds-versus-ms unit error. It gives nearly the no-filter results. I added this unit error as finding 13 (`code_mismatch`, about the paper), at the end of the findings list.
- **Problem 7 (figs7-model-robustness, part 2):** I replaced the wrong reason with a port of `GenerateSyntheticFilterMovingBarTimingFigures.m`. Part (2) holds in the variant:
  - In the three-input model, faster central filters raise the centre of mass: 25.25, 20.68 and 18.34 deg/s for 75, 150 and 225 ms. With only one of the two arms changed it is 22.03, 20.68 and 19.34.
  - In the parallel model, a 75 ms highpass filter on the PD side lowers it from 20.68 to 20.03 deg/s.

  The claim stays blocked, because parts 1, 3 and 4 need kernels from the dataset.
- **Problem 8:** a new cell prints the values from the code's `SetModelParameters.m`: thresholds 0, `tAv = 0` (so the average covers the whole 5 s), and pchip interpolation. They match what the port uses.
- **Problem 9:** a new cell recomputes the fig1j and fig1m curves with the code's 0.01 ms step and 10 periods. Every ordering is the same; at A = 2, PD at 500 deg/s is 0.4923, the value the verifier got.
- **Helper (`motion.py`):** `bl_mean_response` gained `sigma_deg` and `n_periods`. `synthetic_kernel` now makes 5 s kernels, as the code does. `circuit_response` now pads the convolution for longer kernels.
- **Record:** I updated the notes, deviations and inputs, and added the round-1 `verifications` block with the verifier's reasons for all 45 claims and my response to each.

**Not done, and why**
- **Problems 4, 5 and 6:** the choices were already stated, and the verifier confirmed they do not affect any outcome.
- **Problem 10:** it concerns data findings that are already in the record, so I left them as they are.
- **Critical findings:** there was no review of the two findings rated critical, because the verifier reviews those only in round 2.
- **Which A drew Figure 1J:** still open. The main-text figure image was not available to me either, so it waits on the reader's answer to the question.

Nothing is committed or pushed.
