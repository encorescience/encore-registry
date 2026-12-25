No outcome changed in this round. The record still has 23 claims reproduced, 3 partially reproduced and 3 not reproduced, with none blocked. The entry was re-run with `python tools/entry.py all entries/howard-2022`: the check gives 0 errors and the notebook passes in 124 s. I compared the decimal figures in the conclusions and the record with the new outputs, and the only ones not found there are the paper's own printed values.

## Outcomes
- **Agreement:** the verifier agreed with 28 of 29 outcomes.
- **`mouse-cells-subjects`:** the verifier would call it reproduced. I kept it as partially reproduced and recorded the disagreement. Five mice is only reached by assuming one mouse per recording day, and the paper's table leaves the subject blank for all 11 mouse files.

## Added or corrected
- **Sampling rates (problem 1):** the old check could not detect a rate stored at half its true value, so I replaced it.
  - Mains power sits at 60, 180 and 300 Hz, not at half those values, in all 23 files with 1.2 s steps, though only weakly in some.
  - The lab's own table gives the same rates, so `stimulus-durations` stays not reproduced.
- **Subjects (problem 2):** the text now gives both counts, 35 patient ids or 30 people if the five id pairs are merged. The lab's surgery list has one patient on each of the five shared days. The age and sex filed for X2019.01.28 are those of patient 1906.
- **Voltage scale (problems 3 and 4):**
  - The four mouse files are twice too large, which the offsets and resting potentials typed at the rig confirm. With the scale corrected, the species comparison of input resistance gives p = 0.96.
  - The human files of 2018 show no such error.
- **New finding, rated major:** the authors inferred the gains of all 20 recordings from 2018, and the files do not say so. All the NMDG recordings are among them.
- **Caveats and variants (problems 5 to 11):**
  - The conclusions now state the confounds in Figures 3A and 4A, the two mismatches with NeuroMorpho.org, and the weak basis for excluding 18129009.
  - Both baseline intervals are run, and a guard was added to `code_window`.
- **Outputs the verifier asked for:** the notebook now prints the paper's source lines, the IPFX version, per-recording features and the raw epileptogenic labels.

## Not done
- **ABF headers:** the original files are not public, so the rates rest on the lab's table and the mains check. That check does not settle the rate for seven recordings from 2018, none of them among the 23.
- **Current scale of the 2018 recordings:** it cannot be checked from the files.
- **Reader questions:** none added, because the verifier found no misreading of the paper.

Nothing was committed or pushed.
