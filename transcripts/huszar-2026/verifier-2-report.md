**Report, round 2 verification, doi:10.1016/j.neuron.2026.07.023**

Cell numbers are zero-based positions in the notebook files: S (`subspaces_and_interneurons`), D (`decoders`), A (`alternation`), V (`speed`). They differ from the numbers in my round-1 report. I read the printed outputs and helper code and did not re-run anything.

The claims file has 57 claims and the record has 57 outcomes: 27 reproduced, 7 partially_reproduced, 13 not_reproduced, 10 blocked. The README table and the notebook summaries match the record.

## 1. Outcomes and assumptions

I agree with all 57 outcomes, judged by the claims file under the claim's own seed. Five need qualification:

- **fig6c-ca1-not-ca3, not_reproduced.** I gave partially_reproduced in round 1. With the corrected active set, CA1 is 0.0016 [-0.0028, 0.0060] under the claim's seed (D27), so I accept the change. The other four seeds still give partially reproduced, so this is weak evidence against the claim.
- **fig7b-interneuron-modulation, not_reproduced.** The result is marginal, and an unreported variant meets the full criterion (section 2, item 1).
- **figs7d-convergence-coordination, partially_reproduced.** This holds only because the claims file fixes the percentile over indices above zero, and that choice does not fit the paper (see "Claims file" below).
- **fig3a-new-old-subspaces, partially_reproduced.** The non-overlap condition is met by construction, which is now stated.
- **figs1gh-spwr-correlation-unchanged, reproduced.** This rests on the unpaired ANOVA. The paired test gives p = 0.028 with all ripples, which is now stated.

**Assumptions.** Fourteen outcomes carry `assumed: true`. Each has its assumption in the notes, deviations or criterion, and each is reasonable. Remarks:

- figs7d: following the claims file is reasonable, but the assumption itself is doubtful.
- fig6a, figs6b, fig6b: using the code's baseline is defensible. The paper's wording is "zero activity in the population", so the variant deserves the prominence it now has.
- figs3fh: the 25% threshold matters, as reading (a) gives 26.7%.
- light-responsive-counts rests on the author's own rule for "partial", as figs1ij does, but only figs1ij is marked `assumed`. They should be treated alike.

**Claims file, places where it misreads or omits something**

- **figs7d.** The file says the paper's cutoff of about 0.5 suggests a percentile over pairs above zero. D41 shows the opposite. An index of 0.5 or more is reached by 50.5% of pairs above zero, but by 18.1% of all pairs with an index. A cutoff of 0.5 therefore sits near the 80th percentile of all pairs with an index. Under that reading the claim is reproduced under all five seeds.
- **fig5c.** The criterion does not test the word "only".
- **Header.** It does not mention the paper's second data address.

## 2. Sentences against the outputs

The text of every "**Result:" cell also appears in the record's notes, so an error there occurs in both places. These sentences are not supported:

1. **V13:** "The half-second lag of the stored speed therefore does not account for the claims that are not reproduced."
   - S112 contradicts this for fig7b. With speed from the positions, bins (b) give 52.7% modulated, 58.3% in CA1 (so 41.7% in CA3) and 52.2% positive (so 47.8% negative). All five values are within tolerance, so the criterion would be met under the claim's seed.
   - S113 and the fig7b note do not mention this.
   - The corrected speed was also not tried for figs2abc, fig7d or fig7e, so the sentence is too broad in any case.
2. **S39 and the figs1ij note:** "Over 20 draws matched for rate it is above zero in 70%, 65% and none."
   - S38 prints 65% for CA1, 85% for CA3-CA1 and 0% for CA3.
   - CA1 therefore holds in only 65% of rate-matched draws, so "CA1 holds under both controls" depends on the draw. The outcome does not change.
3. **S132:** "16.9% of pairs, most of them on one shank". The record's response for interneurons-with-sbd-input has the same error: "The excess is mostly on one shank".
   - The connection rate is higher on one shank (53.8% against 15.6%, S118), but most connected pairs are not on one shank.
   - From the printed rates and pair counts in S118, I estimate that about 36% of connected pairs share a shank and 64% do not.
   - S119 ("The excess is largest on one shank") is acceptable as a statement about rates.
4. **S21, and the light-responsive-counts note, deviation and response:** "so the stored labels follow a response to any source".
   - S25 does not show this. The own-source test fails for most CA3 cells because the source names omit their shanks.
   - In the four sessions where every CA3 shank is named (6_230327 to 6_230330), the own-shank and any-source counts are equal: 4/4, 8/8, 11/11, 11/11.
   - In mouse 2, 50 cells pass on their own shank, against 52 labelled CA1 cells (S4).
   - Only mouse 3 and session 5_230127 point towards "any source". The supported statement is that 202 of 219 labelled cells respond to at least one source.
5. **D43:** "No baseline gives the paper's pattern, an effect in the new decoder and none in the old one." This is true under the claim's seed only. Under the fourth seed the code's baseline gives fig6a reproduced and figs6b reproduced (D15, D18).
6. **S113 and the fig7b note:** "Each reading misses by one point or less on at least one value." This is literally true but incomplete. Reading (b) also misses on the negative share, 51.9% against an upper limit of 50.1%, a miss of 1.8 points.
7. **S26:** "one of the sources drives the labelled CA3 cells", and in finding 14 "labelled CA3 cells respond to one of the two sources". For mouse 2 the rates are 2.7 and 4.7 Hz with n = 4 (S27), which does not show this. Mice 3, 5 and 6 fit better, though mouse 6 has one cell.
8. **README:** "`decoders.ipynb` ... about 44 minutes". The session times in D2 sum to 11,623 s over four jobs, which is at least 48 minutes.

**Omission, S36 and the figs1gh-unchanged note.** They name the CA3-CA1 change with all ripples. They do not name the opposite change in CA1 with NREM ripples (p = 0.045 unpaired, 0.005 paired, S35).

I found no other unsupported sentence in the conclusions, summaries, README or notes. Two kinds of statement cannot be checked from the outputs: the redirect of the lab server, and quotations from code that was not supplied.

**My round-1 reasons.** The record gives them faithfully, shortened and with problem numbers added. Two shortenings drop detail without changing the sense:

- figs1gh-unchanged omits that the paired intervals for CA3-CA1 and CA3 also excluded zero.
- fig6a omits the consequence for fig6c, which is given under fig6c instead.

The fig6c entry correctly keeps my round-1 outcome and explains the later change.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1, overlap by construction | Resolved (S53, S54) |
| 2, baseline of the weights | Resolved; five seeds run and the dependence stated (D15 to D32) |
| 3, unpaired ANOVA | Resolved (S35, S36) |
| 4, excess connections | Better described (S118, S120); cause still unknown |
| 5, fig6b distance reading | Resolved (D24) |
| 6, convergence cutoff | Resolved in the analysis; the claims file is unchanged and a reader has been asked |
| 7, rule for "partial" | Resolved |
| 8, single random draw | Resolved in the analysis (S38), but misreported (section 2, item 2) |
| 9, speed lag | Largely resolved by V; the summary is wrong for fig7b |
| 10, "only" in fig5c | Resolved in the analysis; the drop near rewards is larger for the new decoder by 1.7 cm [1.0, 2.5] (D9) |
| 11, active set, test minutes, leakage | Resolved |
| 12, 64 against 52 sessions | Resolved (A3, A6, A9) |
| 13, second data address | Resolved in the record; the claims file is unchanged |
| 14, latencies | Mapping error fixed (219 of 219 have a latency) and partial tests added; the new "any source" inference is not supported |
| 15, session 2_221102 | Resolved (S10, S67) |
| 16, pooled pairs | Resolved for fig1d, figs1gh, fig6a, fig6c and figs5b |
| 17, reliability of maps | Resolved (S99); the outcome now rests on the measure that passes the control |

From my list of things I could not check, these are settled: position range (S4), group listing (S15), fig6b sample sizes (D24) and connection rates (S118). The paper's code remains unverified by me, although key lines are now quoted in `cheeseboard.py`.

**What remains that bears on a conclusion**

1. fig7b meets its criterion with corrected speed and bins (b). This should be stated in S113, the fig7b note and V13.
2. figs7d depends on a percentile choice in the claims file that the paper's cutoff contradicts.
3. The unexplained excess of connections affects interneurons-with-sbd-input, fig7d, both fig7e claims and figs7d.
4. Figure 6 depends on the baseline and the decoder seed. D43 should limit its statement to the claim's seed.
5. The figs1ij percentages need correcting.

## 4. Critical findings

One finding is rated `critical`: **number 1**, the ripple times of session 2_221102.

- **Does the named cell show it?** Yes. The finding names `finding-ripple-clock`, which is S9.
  - All units fire at 304 to 363 Hz in the stored ripples, close to the median over shifts (304 to 373 Hz).
  - They fire at 1255 to 1484 Hz with the ripples moved by -3.34 s, and the shift is the same in all four quarters.
  - The comparison session 2_221103 peaks at zero shift.
- **Parts shown elsewhere.** That position is aligned with the spikes is shown in S4, not S9: decoding R2 is 0.29 near zero shift against 0.05 at 10 s. That check has a resolution of about 0.5 s, enough to exclude 3.34 s. "Nothing in the file shows it" is a judgment and no cell tests it, but the problem appears only when ripples are compared with spikes.
- **Rating.** `critical` is right. Two signals are on different clocks, and an analysis that takes the ripple times as given measures activity outside ripples.
- **Versions.** The finding gives no `versions` or `fixed_in`, so there is nothing to check.

Finding 2, the speed lag, is the closest other candidate, because the files do not disclose it and it affects all 42 sessions. I would keep it at `major`: it can be seen by comparing speed with position in the same file, and it left 19 of 20 criteria unchanged in V12. Its statement should add that fig7b changes with the corrected speed (S112).
