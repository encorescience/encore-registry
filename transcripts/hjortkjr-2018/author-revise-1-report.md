The round 1 revision of `hjortkjr-2018-01` is finished, and no outcome changed. The verifier agreed with all 28: 19 reproduced, 1 partially reproduced, 1 not reproduced and 7 blocked. The final clean run took about 20 minutes, `entry.py check` gives 0 errors, and the conclusions match the new numbers. Nothing is committed.

## Outcomes
- **One new assumption mark:** `theta-entrainment-decreases-nback` stays reproduced (p = 0.017, all 16 readings) but now rests on an assumption. It depends on which three subjects are excluded: p = 0.10 with all 22 kept, and 0.050 with only subject 6 put back.
- **Not robust:** the delta n-back effect (p = 0.040) and the theta noise effect (p = 0.043) are now described this way in the notebook, record and README. Leaving out one subject keeps p below 0.05 in only 8 and 7 of 19 cases.

## Corrected
- **Theta before the trial (B4):** the "window before the noise" label was wrong. The high value there comes from the first 0.5 s of the file, not from the noise.
- **The 0.821 trial pair (B11):** these are two different trials of subject 22 (22 and 23) that share a transient at the start of the file. In 16 of 22 subjects the first sample of a trial is off, which I added as a minor finding.
- **Noise floor (B2, B7):** the floor for joined trials is now built from joined trials, and no verdict changed. The notebook says that the borderline comparison for alpha decides nothing.
- **Speech lists and noise (B5):** the text no longer suggests that the list-level test separates the two.
- **Missing readings (B8):** the whole-epoch divisor is now run for the 2-back decline. The variant using the files' own time 0 is added for four claims.

## Added
- **Cleaning:** removed components with maps and spectra, before-and-after traces, and the reason for each bad channel and rejected trial. The "muscle" rule also removed mains noise in subjects 3, 13 and 20.
- **Penalty sweep:** 2^12 is on the accuracy plateau for both penalties, so it does not show which one the paper used.
- **Other outputs:** a rank test for TRF peak latency (p = 0.0036), tables with subjects left out, the relevant toolbox code lines, and the Zenodo search.

## Not done
- **Cannot be settled from the files:** which subjects the paper excluded, whether the n-back codes are right, and the noise floor drawn in Figure 4E. The first and last are recorded as questions for the paper's authors.
- **Noise floor on the files' own time 0:** not run; the record says so.
- **Reader questions and critical findings:** there are none, as the verifier found no misreading of the paper and no finding is rated `critical`.

F values shifted by up to 2% from the round 1 run, most likely because the ICA step gives slightly different digits on different machines. The three runs in this session agreed with each other.
