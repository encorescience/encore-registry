The round 2 revision of `bayles-2018-01` is finished. No outcome changed and none is proposed for change. The entry re-ran and passes its checks with 0 errors, and nothing was committed or pushed.

## Outcomes
The verifier agreed with all 35 outcomes: 16 reproduced, 5 partially reproduced and 14 blocked. `table1-other-cardiac-no-sex-difference` and `table2-stellate-no-differences` are now marked as resting on an assumption. The paper names no test for either, and the verifier noted that neither was flagged.

## Added to the notebook
- **Stellate tests:** they are now also run without the right-side values of female mice 3 and 5. The smallest p over the 16 comparisons is 0.231, so the outcome holds.
- **Other tests:** Welch's t-test and the Mann-Whitney test are run for the two newly marked claims. They find no difference either.
- **Table legends:** the deposited cardiac table says "unpaired t test", and the stellate table names no test.
- **Versions:** the notebook prints the readme checksums and the files that differ between versions. By checksum, versions 1 to 3 hold no data file that version 4 lacks.
- **Text search:** the search for missing data now covers every file except the images.

## Corrected
- **Verifier's text points:** these are the run time, the group sizes, the memory figures for the alignment program (STAR), the assumptions in the summary, and the cells that findings rely on.
- **Combined atria:** the text now gives the supporting result the verifier pointed out. It also says that NE has p = 0.058 under the content-over-weight reading.
- **Body weights:** the subject sheet does have a body mass column, but it is empty. The notes now say so.
- **Round 1 record:** it now keeps the "data-integrity problem" remark and says its cell numbers no longer match.

## Findings
- **Critical finding (shared measurements):** the verifier agreed with it and with its rating, and this is recorded.
- **New minor finding:** the deposited cardiac table has no asterisk on right atrial DHPG and gives n = 5-6. The paper marks that value and gives n = 4 to 6. The verifier has not seen this finding.

## Not done, and why
- **Note O6 ("all values present are used"):** it still waits for a reader. The question was already in `questions/bayles-2018.yaml`, so I added nothing. Four neurochemistry outcomes depend on it.
- **Aligning a sample of the reads:** still not run, for the reasons given in round 1.
