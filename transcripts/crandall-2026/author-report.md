I couldn't test any claim: physionet.org did not answer at any point in the run. I polled it about every 45 seconds from 22:43 to 02:10 UTC and every request timed out on ports 443 and 80. GitHub, S3 and the DANDI API answered normally, and an outside status checker also reported physionet.org down. The project is not in the `physionet-open` S3 bucket (the listing for the prefix `pulsedb` is empty), so physionet.org is the only place to read it.

I finished at 02:10 because reading 2.5 GB and running the notebook could not have been done by 02:50. The entry (`entries/crandall-2026/`) and the record (`attempts/crandall-2026-01.yaml`) are written. `entry.py check` passes with 0 errors. `entry.py all` fails at the first read (`FileNotFoundError` on `SHA256SUMS.txt`, after 67 s). Because nothing was executed, `entry.py handover` refused to build the verifier's package ("no executed copy"). I did not commit anything.

**1. Outcomes (all 23 claims blocked)**

| Claim | Blocked by | Why |
|---|---|---|
| nominal-dataset-selection, biovar-dataset-design, fig3e-resistance-parameters, biovar-covariance-sbp-dbp, biovar-systolic-diastolic-variance, baselines-pulsedb-synthetic | data_unreadable | Archive unreachable. The analysis for each is written in the notebook but never ran on the data. |
| pulsedb-source-periods | data_missing | The file list holds only the 100k selected periods, not the 1.2M. |
| fig2-hematocrit-mean-conductivity | data_missing | Blood conductivity is deposited only for the nominal set; the hematocrit test set has resistance only. |
| fig4-nominal-bp-prediction, fig4-nominal-velocity-prediction, fig4-biovar-aggregate, biovar-per-parameter, graphene-hgcpt-population | not_runnable | Supplementary Table 10 gives 72 to 110 GPU-hours of sPINN training; the runner has 4 CPUs and no GPU, and the code is not public. |
| sfig20, fig5, fig6, both group1 claims, rbc-orientation, fem-electrode-position, device-precision, gsa-conductivity, gsa-resistance | data_missing | Cohorts, bench tests and model runs that were never deposited. |

**2. Dataset, assumptions, questions**
- **About the dataset:** nothing could be checked, since no file was opened. From the target list alone, there is no file of subjects or of the 90k/10k split. The PhysioNet description also says the BP signals are "Fourier truncated", which may move SBP and DBP slightly across the selection bounds. The notebook is set up to measure this.
- **Choices written into the notebook** (none decided an outcome, since nothing ran):
  - A random 90/10 split, because the dataset seems to have no subject IDs.
  - MLP inputs and outputs both unscaled and standardized; sklearn defaults otherwise.
  - Units converted to Supplementary Table 1 by a power-of-ten factor.
  - Resistance taken to be in ohm.
- **Questions for the paper's authors**, recorded as two `methods_unavailable` findings:
  - Can the sPINN code or trained weights be released, or the missing sizes and settings be given?
  - Which train/test split was used for the PulseDB models, random or within each participant? Can the split, or the subject of each period, be deposited?
- **Questions to a reader:** none.

**3. Gaps in the protocol**
1. Nothing covers an archive that is down for the whole run. I used `data_unreadable` with notes saying it was an outage of the archive and not a property of the files, and recorded no data finding. A separate reason such as `archive_unreachable`, or a rule to retry the run later, would be clearer.
2. Step 6 (handover) needs an executed notebook, which cannot exist here. I skipped it and say so in this report.
3. "Develop on a subset" assumes the data can be reached. To check the code anyway, I ran the notebook on made-up arrays of the real shapes, which caught one bug. No number from that run is in the record.
4. The protocol does not say whether a reported training time can justify `not_runnable` without timing it here. I used the paper's own GPU-hours (Supplementary Table 10) and said so in a deviation.

**4. Runtime and failures**
- The run went from 22:35 to about 02:12. The fresh run of the entry failed after 67 s on the unreachable archive.
- An MLP timing on random arrays of the real shape gave 0.66 s per epoch, so the notebook should take about 20 to 30 minutes once PhysioNet is reachable. It should be re-run as `author` then.
- Some untracked files I did not create are in the repository root (`.bashrc`, `.idea`, `scripts` and others). I left them alone.
