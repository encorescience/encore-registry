No outcome changed. All 16 stay as the verifier gave them in round 1, and it agreed with every one. `python tools/entry.py all entries/moeinzadeh-2020` passes with 0 errors, and the notebook runs in about 2.7 minutes with peak memory 1.65 GB.

**What I added or corrected, by the report's points**
- **Version (1):** I kept 1.0.1, the version pinned. Which version the paper's tables come from is now a question for a reader in the new `questions/moeinzadeh-2020.yaml`.
- **Stored WCT (2):** already documented as finding 1, so no change.
- **Shared component in the limb potentials (3):** new cells measure it. The three limb potentials correlate at a median of about 0.8, and their mean carries a median 0.82 of their variance. Removing slow drift (a 0.5 Hz high-pass, or a straight line fitted in each beat window) moves the ratios by at most 0.04. The floor under the RA ratio comes from the leads themselves: lead II is LL minus RA, so RA/II plus LL/II is at least 1 in every patient.
- **R peaks (4):** every beat used is now checked by its RR intervals and its QRS shape against the segment's median. GQRS misses the extra beats, not my detector: it skips the first beat of most records and fails in four segments. Using only checked beats, or QRS windows of 80 to 160 ms, changes no outcome. fig7b's mean stays within its limit for windows up to 120 ms and leaves it at 140 and 160 ms, so it is still at the edge.
- **fig3's mean (5):** I chose the mean measured the same way as patient 32's ratio, marked it as an assumption, stated that the fixed value 0.78 would give not reproduced, and asked a reader.
- **Table 2 grouping (6):** the spelling-only reading is now the criterion's, with measured values 21, 4, 6 and 10. The grouped reading is a variant.
- **Polarity baseline (7):** the baseline now ends where the QRS window starts (R − 110 to R − 60 ms). The counts are 57 positive, 29 negative and 6 neutral, and patient 67 is still negative.
- **TP segment (8):** it overlaps the P window in only 2 patients; without them the counts are 72 of 76 and 82 of 90.
- **Patient number (9):** the notebook now prints the release notes, which name patient061; in the files it is patient060's diagnosis that changed. The header says so.
- **V1 (10):** new finding 9, rated `major`. In 1.0.1, V1 is not UV1 minus the limb mean in 117 of 540 records (30 patients). In 1.0.0 it is in all but one record.
- **Outputs the verifier asked for:** the patient IDs behind each fig6 count, plots of the beat windows for patients 13, 32 and 67, and a check on fig5. That check shows the paper's patient-13 values cannot hold with that patient's lead II (1.00 to 1.02 mV against a 0.44 mV bound).

**wct-p-and-t-waves stays reproduced, but on a weak basis.** I added a control that averages the WCT at random times instead of on the beats. The criterion's rule still finds a P wave in 43 to 50 of 77 patients and a T wave in 62 to 72 of 92, which is also "most patients". Under stricter readings of the noise, the waves appear in only 25 and 31 patients (SD across beats) or 18 and 24 (pooled single-beat SD). I kept the criterion's rule, read as the SD of the averaged WCT, marked the outcome assumed, and asked a reader whether the rule should be tightened.

Round 1 is recorded under `verifications` with the verifier's reasons and my responses. There are no `findings` entries for the round, since the critical-finding review only happens in round 2.

**Not done**
- I did not change any claim; the three points on the claims file went to the questions file.
- Figures 3 to 7 can't be compared with the paper's beat choices or its 29 patients, because no PDF was supplied.
- The release notes are read from the Internet Archive's copy, because physionet.org did not answer from the runner.
