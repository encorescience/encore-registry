I've worked through every point in the round-2 report. No outcome changed, and one change is proposed for a third round. I re-ran the entry with `python tools/entry.py all entries/nardo-2022`; it passed in 6.6 min with 0 check errors, and every conclusion matches the new numbers.

**Outcomes**
- **fig10-min-frequency-variable-in-stance:** stays `reproduced` because outcomes can't change in round 2, but I agree with the verifier and added `proposed: not_reproduced`. The new notebook check backs this up. The only combination that passes (1.935 against 1.920 Hz) is a tie: when I resample its subjects, stance varies more than swing in only 47 to 50% of draws across the five seeds, with a 95% interval of the difference of -0.91 to 0.93 Hz. With both legs averaged per subject, 0 of 24 combinations pass on either grid.
- **fig9-max-frequency-swing-higher:** stays `partially_reproduced`, which the verifier agreed with. The notes and result text now say it rests on four small differences under frequency reading (a), of 0.6 to 8.9 Hz, all with the order grouping. The other 24 passes use the reading whose maximum sits at the 450 Hz grid edge, so they mostly measure the grid.
- **Simulation claims:** the record no longer calls the Gaussian-envelope reading of sigma "better supported". It quotes the passages behind each reading, calls them about equally supported, and states the split. Under the Gaussian envelope, sim-detection-accuracy fails and three error claims hold. Under the rectangular truncation it is the reverse. Neither reading reproduces the whole simulation section.

**Outputs added**
- The leg reading that averages both legs per subject (reading (c)) now runs for fig7, fig8 and fig9 as well as fig10. It changes no outcome: fig8 has 0 of 16 combinations passing, and fig7 still passes on readings (a) to (c).
- fig9 now prints the mean condition broken down by frequency reading and grouping, and lists the four passing combinations.
- Cell 8 prints all 14 S21 channels with their 1.0.1 and 1.0.0 labels, what each channel holds, and which muscle it is used as. The 1.0.0 labels are the same as the 1.0.1 labels in every channel, which covers the gap the verifier noted for finding 2.

**Text corrected**
- Raw SNR range: now 11.8 to 26.5 dB for TA and 15.3 to 27.1 dB for GL, and "about 12 to 27 dB" in the SNR finding.
- DT timing: "as expected" and "follow the known timing" now read "consistent with, in relative terms". The text gives the TA activity in mid stance that the verifier cited.
- I removed the unsupported summary sentence saying coverage explains the difference in counts.
- The README notes the proposed fig10 change.

**Recorded**
- The round-2 entry under `verifications` has all 16 claims, with the verifier's reasons closely paraphrased and my responses.
- Findings 1 to 3: the verifier agreed with all three `critical` ratings, so their severity is unchanged.
- The verifier's own slip (it cited problem 4 instead of problem 5 for fig7) is noted in round 2. I left the round-1 reason as the verifier gave it.

**Not done**
- I didn't add any questions for a reader: the verifier reported no place where the claims file misreads the paper.
- Figures 4 and 7 to 10 of the paper are still unseen; only the text is under `paper/`.
- One PhysioNet run failed on a dropped connection; the next two runs passed.
- Nothing is committed, as instructed.
