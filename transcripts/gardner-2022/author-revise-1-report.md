Round 1 is answered and recorded under `verifications`. The full run (`python tools/entry.py all`) passed all four notebooks. One catch: I wrote some conclusions after that run finished, so the run's stamp no longer matches the entry and the next `run` will execute everything again (about 2 hours). The conclusions for parts 2–4, the README and the `entry.yaml` runtimes were written from the run's outputs. I put the identical markdown into both the source notebooks and the executed copies; code and outputs are unchanged. Running it again would have ended after the 15:51 stop. `entry.py check` gives 0 errors, the record validates against its schema, and the handover builds.

**Outcome changes**
- **fig2f and fig2g → not reproduced** (were partially reproduced and reproduced). The criterion asks for the Methods' alignment, so that is now the main reading. Under it, Q2's two open-field axes fit in one direction, so its alignment fails: distance P = 0.014 and r P = 0.21. The means are 45.1° and r 0.694, both outside. The earlier best-fit alignment is kept as a variant (38.1°, r 0.735, every module P < 0.001).
- **fig2fg, fig3de and class-t-conjunctive → not reproduced**, as the verifier gives them. fig3de under the Methods-based alignment gives 82.2° and 89.6°, r 0.378 and 0.309, and R2 is not significant.
- **Newly tested:** ed5c is not reproduced (19 of 23 combinations pass; four have both axes in one direction). fig4c is not reproduced (the bursty cells give a torus in SWS, but so do all pure R1 cells together).
- **Unchanged:** fig1e and fig1f stay partially reproduced, and fig3a stays not reproduced. With the 25-shuffle threshold, REM matches the paper exactly, SWS adds R1, and S1 still has H2 bars above threshold.

**Added or corrected, by verifier point**
1. Persistence thresholds now come from 25 shuffles per combination (five under each of five seeds, two to dimension 2), with the per-shuffle maxima printed and the 25-shuffle threshold shown as a stricter reading.
2. Every analysis that touches the disputed modules now has a variant using the dataset units matched to the paper's own cells. These counts come close to the paper's (R2 149, S1 73).
3. The Methods' alignment is implemented: cosine fits, reorientation, ordering, the 60° shear, then the origin. This exposed and fixed a bug in how the orientation sign was read.
4. The speed filter was tested as a cause for the cell classes: the unfiltered sleep spike trains also give two clusters, so it does not explain the missing class. It cannot be undone for the other claims.
5. fig1b now has five viewing angles and a hole measure in all three projections; the Methods' UMAP setting still does not fit in memory.
6. Rat R day 2 for fig1e and the R1 bursty-cell variant of fig3de are now run.
7. The cosine-fit grid now uses bin centres.
8. Every session time is printed against the paper's list, along with the archive file list for rat S.
9. The sleep classification parameters are printed.
10. Dunn's correction now counts only the pairs present, latency is the first peak, and the four implausible spike widths are counted and left out in a variant.

New things found in the data:
- In rat Q, several of the paper's cells fall in one dataset unit (97 Q1 cells match 84 units, 66 Q2 cells match 48). I added this to finding 2.
- Rat R day 1's WW session ends 913 s early, and its second WW session is missing. This is new finding 9, rated major.

**Not done**
- ed4f, ed7, ed8d and ed8fg are still not run; I changed their blocking reason to `other`, as the verifier gives it.
- fig2d, fig3b, ed8e and ed4e stay `too_large`. The verifier's disagreement is recorded; for ed4e it says a reduced run was possible, and I did not make one.
- The code's k = 1,000 denoising variant and the five-seed runs for fig4c were not done, for time.
- I added no reader questions: the verifier did not report any place where the claims file misreads the paper.
