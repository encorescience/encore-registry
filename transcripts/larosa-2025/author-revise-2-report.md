## Round-2 revision of `larosa-2025-01`

**Outcomes:** none changed and none are proposed for change, so no third round is needed. The verifier agreed with all 38: 22 reproduced, 2 partially reproduced, 6 not reproduced and 8 blocked. The final clean run passed in 771 s with 0 check errors. Between my two clean runs, only the added line and the run time differ.

### Outputs added
- **Spatial information in the SIT (`fig4c-sit`), one value per mouse:** the group effect has p = 0.070 and the resilient against susceptible pair p = 0.064. The Summary now lists this claim among those that lose significance this way. The outcome follows the paper's test and stays.
- **Same claim, second session run to the end of the recording, as in the paper's code:** it now also has its own line in the session-length table, and the outcome is the same.
- **Escapes, one value per mouse:** no group effect in any of the eight variants (p from 0.40 to 1.00).
- **Alignments:** the six that turn more than 5 degrees in the wider search are printed under both searches.
- **Data check:** it now prints the enclosure position for all 22 mice, the head range of 1049 Def8 and the size of the files read.
- **Clock jumps in 1247 Def2:** the report did not raise this. The text gave +8.6 and -8.5 s without a printed value; the notebook now prints both, and they hold.

### Text corrected
- **Figure 4C window:** the text no longer says the paper's code uses the marked sessions. The difference is recorded as a deviation.
- **"One value per mouse" deviations:** these now match what is printed, and the SIT ones say each mouse gives two values.
- **Rotations:** the text now says 61 of 67 alignments are the same in either search. For two of the other six (1183 Def2, 1049 Def8), a true rotation is not excluded.
- **Escapes:** the better match with the paper's scores for movements above 2 cm (r = 0.58 and 0.59) is now stated.
- **Smaller wording:** the 1049 Def8 range and the 1035 enclosure position are corrected. The README's 2.5 GB was right (2.46 GB without the repeated SIT files) and now says so.

The record has the round-2 entry for all 38 claims. It has no `findings` block, because no finding is rated critical.

### Not done
- **CellReg itself was not run**, as it needs MATLAB. The three reactivation outcomes still cannot be separated from the matching; only the authors' definition and settings can settle them.
- **No reader question was added**, because the verifier found no misreading in the claims file that changes a test.

Nothing was committed or pushed.
