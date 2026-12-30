The second revision of `jelsma-2025-01` is finished. All 20 claims stay "reproduced", as the verifier agreed, and I propose no changes. The final run passes in 430 s and the entry's checks report 0 errors. Nothing is committed.

**Corrected**
- **Jaccard p-value:** the largest p is now given as about 2e-18 or less, not 1.3e-20. The cell prints that bound.
- **Visual check of the evoked responses:** the text now says which claims depend on it. A new table applies each claim's criterion to all four versions of the effective networks. Without the check, nine of the 14 claims that use those networks are not fully met. Eight are the ones the verifier listed. The ninth is `fig7b-model-r2`, whose marginal R2 is 0.0342 against a lower limit of 0.035.
- **Smaller fixes:** finding 14 now points to the cell that shows it, and the README gives a run time of about eight minutes.

**Added**
- **Self-distance variant:** the elimination and final model for the eleven patients are now printed with node proximity counting each electrode's distance to itself. The order of removal and the result are the same.
- **Figure S3:** all four bins are now compared. All 13 patients agree once the axes of patients 4 and 6 are corrected.
- **Images named in `coordsystem.json`:** all 13 files are now checked, and none of the images they name is in the dataset.
- **New finding 17 (minor):** in seven patients, `coordsystem.json` names another patient's T1 image.

**Severity change to review**
- Finding 2 (the seizure onset zone of patients 9 and 13) is now `critical`, the verifier's rating.
- The verifier made that rating depend on nothing in the dataset saying the zone was undetermined. That is not quite true for patient 9: an events table gives "diffuse" as the onset of two seizures.
- I found no such hint for patient 13, so I kept `critical` and corrected the statement. The verifier has not reviewed the new wording.

**Not done**
- The tractography, contact volumes and visual ratings cannot be checked from the dataset.
- The effect of the 15 averages that mix two currents was not tested, and the per-patient values of Figures 4, 6 and 7A were not compared. The verifier listed both as limits already disclosed.
- I added no question for a reader, because the verifier found no misreading that changes a test.
