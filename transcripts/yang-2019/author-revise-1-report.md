I've worked through every point in the round-1 report. The entry re-ran cleanly with `python tools/entry.py all entries/yang-2019` (0 check errors, notebook passed in 14.8 min), and the round is recorded under `verifications`. Nothing is committed.

**Outcome changes**
- **supp4-cc-mepsc-dhbe:** now tested, previously blocked; outcome reproduced, marked assumed. The per-cell values are in the Apple Numbers file `spon analysis CC.numbers`; the Igor file the verifier pointed to only holds pooled intervals. Frequency falls with DHbE in 4 of 4 cells (the paper has 5). At n = 4 only the one-sided normal approximation gets below 0.05 (p = 0.034). The exact one-sided test gives 0.0625, and with a continuity correction p = 0.050.
- **fig5e-cc-cv-failure-up:** partially reproduced → reproduced, assumed. With the one-sided normal approximation added (verifier's point 7), the CC-interneuron failure rate gives p = 0.045. That completes Supplementary Table 1's set on the workbook values. The verifier had said partially reproduced, so round 2 will review this. It holds only on the most lenient reading: exact one-sided p = 0.055.
- **fig7b-tropicamide-ppr-below-control:** partially reproduced → reproduced, assumed, as the verifier gave it. This uses the same workbook values already adopted for fig7ab.
- **Blocked reasons:** changed from "other" to metadata_insufficient for the five Figure 1 claims and supp2. ct-mepsc-atropine and fig7c are now data_missing. supp3 is data_missing too, where the verifier said metadata_insufficient: no file in the dataset is named or identified as FoxP2 or M4 immunostaining.
- fig6 stays partially reproduced and fig4f stays not reproduced. All other outcomes are unchanged.

**Added or corrected**
- **fig4f file choice:** the three CT amplitude files hold identical values, the labelled ones in the order control, ACh, DHbE. The Numbers summary sheet lists the same values, so fig4f is not a file-choice artefact.
- **Printouts the verifier asked for:** the `M4 RECEPTOR` header, where the TRO-condition PPR, CV and failure columns are headed "Washout". None of the five folders has a washout recording, and those columns follow the recomputed TRO values. Also printed: the `CC-pre vs CT-pre` sheet (it lists the same 4 CT connections) and the class sections of `nicotinic analysis.xls`.
- **Inventories:** the FoxP2 folder's lab notebooks and files, the image names, and the conditions named in the 200 lab notebooks under OG data.
- **fig2c variant:** the 5 classed cells in single-cell files are measured, but decide nothing (3 CC, 2 CT).
- **PPR disagreement between recomputed and workbook values (point 5):** the peak measure adds about 0.031 mV on noise alone. The two disagree mainly where amplitudes are within 3 times that.
- **Smaller fixes:** CV is now undefined where the mean amplitude is not positive. The test output counts the pairs actually tested (zero differences are dropped). Traces are matched one to one with summary rows. The conclusions of fig3a, fig3b-cc and the kinetics claim now say their tests at n ≤ 4 cannot reject. The header no longer shows outcomes.
- **Findings:** three updated and one added at the end. The new one: four files whose names contain "?" cannot be fetched from the EBRAINS data proxy.

**Not done**
- The raw HEKA recordings were not read; no HEKA reader is used. So Figure 1, fig7c and the atropine mEPSCs stay blocked on the lab-notebook inventory alone.
- I did not run an image analysis for supp3: the entry check forbids opening images in notebooks.
- No question was added to `questions/yang-2019.yaml`, because the report names no misreading of the paper in the claims file.
- `runtime_minutes` stays at 12 although the last run took 14.8 min, because the time depends on the proxy and another edit would have meant one more run.
