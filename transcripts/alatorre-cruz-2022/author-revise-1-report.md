The round-1 revision is finished, and no outcome changed. The verifier's outcome matched mine on all 28 claims: 9 reproduced, 1 partially reproduced, 8 not reproduced and 10 blocked. The final clean run took about 12 minutes and passed, the entry check gives 0 errors, and two full runs gave identical results.

**Corrected**
- **Zero-variance check:** the verifier was right that it could not catch a dead channel. It now uses the data as recorded, and it finds sub-54's channel E21 stuck in 109 of 240 segments. The numbers moved slightly, and the conclusions, notes and measured values now match them. I added the unmarked stuck channels as a minor finding (number 13).
- **Accepted segments:** the text now says the counts are not independent evidence, because the channel-repair rule was set on segment counts.
- **Task version and BMI percentile:** the notebook now says how the uneven spread of task versions limits every group result. It also says why BMI percentile was not approximated from growth charts.

**Added at the verifier's request**
- **Accepted segments, other rules:** with the 100 µV threshold applied after baseline correction, both means are in range for the 58 children (48.9 and 46.6), but not for all 62. I kept "partially reproduced", because the paper corrects the baseline after rejection.
- **Checks on the group tests:** these add the two-operator problems, drop the four children with unconfirmed timing, drop sub-37, account for task version, and try other windows. Two results proved fragile:
  - The centro-parietal interaction becomes significant in some checks, but never with the low-skill difference the claim also needs.
  - One addition test passes correction (p = 0.023) without the four children.
- **Source analysis and examples:** more settings for the low-skill source claim, and example segments before and after ICA.

**Time zero:** I also tested moving time zero later. At 416 to 498 ms, just after the answer choices leave the screen, all six component averages have the paper's sign. Near 400 ms the central N400 latency effect appears. No single shift gives all the paper's results, and I chose this check after seeing the data, so it decides nothing. It is recorded as a question for the paper's authors.

**Not done**
- **sub-37:** it has 12 bad channels, over the paper's limit, but stays in the main analysis. The tests without it give the same outcomes.
- **Question for a reader:** none was filed, because the verifier found no misreading in the claims file.
- **The paper's figures:** they could not be compared, because only the text was supplied.
