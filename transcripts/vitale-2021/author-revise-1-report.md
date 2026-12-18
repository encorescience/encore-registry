I've worked through the round-1 report. No outcome changed, and the verifier agreed with all 29 outcomes. The final `python tools/entry.py all entries/vitale-2021` passed (0 errors, about 22 minutes). Every number in the record and the notebook text matches that run. Round 1 is recorded under `verifications` in `attempts/vitale-2021-01.yaml`, with the verifier's outcome, its reason and my response for each claim. Nothing is committed.

**Outcomes:** none changed. The new checks show that three 10-month outcomes rest on very little, and the notes now say so:
- **Fig. 2E, time constant faster at 10 months (`fig2e-tau-10m-faster`):** if I leave out two WT and one AD neuron in every possible way (4620 subsets), it is not reproduced on 2379 of them, partial on 2203 and reproduced on 38.
- **Fig. 3A, sag smaller at 10 months (`fig3a-sag-10m-smaller`):** not reproduced on 2854 of the 4620 subsets, partial on 1704, reproduced on 62.
- **Fig. 4A, AP narrower at 10 months (`fig4a-apwidth-10m-narrower`):** this one is the most fragile.
  - Two AD-10m neurons have first spikes that cross the -10 mV threshold by less than 1 mV once the traces are shifted by -15 mV. eFEL gives them AP widths of 0.1 to 0.4 ms, and the one significant comparison (250 pA) includes one of these widths.
  - Without the four implausible widths, no current is significant under any width reading, test or shift. Over the subsets it is reproduced on 1291, partial on 1035 and not reproduced on 2294.
  - I kept "partially reproduced" because the claims file takes eFEL's AP width as it comes. This also corrects the report's problem 7, which said only the half-width was affected.
- **4-month claims:** the sag difference at 4 months (sag-4m) still differs on 1694 of 1768 subsets. The 4-month time constant, AP width and spike count outcomes hold on all 1768.
- **Spike count at 10 months:** leaving out neurons does not explain the gap to the paper. The best AD-10m mean at 400 pA over all subsets is 23.5, below the paper's 25.2 ± 0.7.

**Added or corrected:**
- **Problems 2 and 3 (I_h model):**
  - The morphology loads in full: dendritic lengths equal the SWC file's. The six "could not parse" lines are empty lines produced by double carriage returns in the file's comment lines.
  - The settings are printed: dt 0.025 ms, 34 C, starting potential -78 mV, holding currents -10 and -20 pA. A run of the unmodified ModelDB file in a separate NEURON process matches to 5e-7 mV.
  - The refit now runs from two starts (the h.mod defaults and the Table 2 values) and prints status, error and evaluation counts. All four fits stopped on a tolerance.
  - The AD/WT ratios are 0.28 and 0.18 from the first start, and 0.84 and 0.41 from the second. Both stay below 1, where the paper gives about 1.5. The two AD fits end far apart.
- **Problem 6 (file suffix):** the dataset's Knowledge Graph record confirms the suffix is the mouse for all 73 files, and genotype and age match too. I rewrote finding 5 to say this, keeping its position in the list.
- **Other additions:**
  - a per-cell table
  - a table of every expected value against the measured mean, with a tolerance flag
  - package versions
  - the closest-pair figure corrected from 0.36 to 0.14 mV
- **Problems 9 and 10:** the averaging of `min_v_between` and scikit-learn's handling of missing values (Matlab uses surrogate splits) are now stated as deviations.
- **Tolerances:** the notes now say where means fall outside them. For example, the 4-month time constants are outside even though that claim is reproduced.

**Not done, and why:**
- **Refit budget:** each fit got 200 evaluations, not the default 400, to keep the notebook under the 60-minute limit. None of the four used them all. The report's estimate of "about 6 iterations" at the old cap of 60 was wrong: this scipy version does not count the Jacobian's evaluations in that cap, so it allowed up to about 60 iterations.
- **4-month half of the model claim (problem 4):** not run. ModelDB has no 4-month traces or parameters, the paper doesn't say which traces it fitted, and the claim stays blocked by its missing 1-month half either way.
- **Identifying the neurons the paper left out:** not possible. Nothing in the files, the data descriptor or the Knowledge Graph marks them, so I tested every possible set as above. The descriptor, read in full, also holds no resting potentials or holding currents.
- **Reader questions:** none added. The verifier reported no place where the claims file misreads the paper; it called problem 8 a weakness of the claims file, not a misreading.
