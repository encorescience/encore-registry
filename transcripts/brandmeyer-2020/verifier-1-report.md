Two notes on scope. `docs/protocol.md` and `docs/archives/` are not in the working directory, so I followed the instructions in the request. I made only small archive requests: file list, README, participants table, sinfo lists, task scripts and 256-byte headers. No recording was downloaded.

## A. Outcomes (23 claims: 13 tested, 10 blocked)

| Claim | My outcome | Reason |
|---|---|---|
| fig7-nback-rt-group-session-interaction | not_reproduced | Under the best-supported reading, O1(a) with the 1500 ms limit, F(1,108) = 2.47, p = .119 (log of mean: p = .095). The direction matches (NF −0.023, sham +0.003). Single trials give p < .0001, but the criterion prefers (a) when readings disagree (cell 19). |
| fig7-nback-rt-means | partially_reproduced | All four signs agree in every reading. At best 3 of 4 means are within tolerance; sham pre is 2.806 against 2.786. No combination puts all four contrasts on the paper's side of .05 (cell 21). |
| nback-2back-rt-group-difference | not_reproduced (borderline) | With the 1500 ms limit, the interaction has p = .056 (log of mean: .101), and NF vs sham after training has p = .37 (GLM) and .62 (t-test). It falls below .05 only on single trials (.013) or with no limit (.030) (cell 23). |
| table1-nback-correct-condition | reproduced | F(2,238) = 105.2, p < .0001; correct responses fall 273.7 > 247.4 > 226.1 (cell 26). |
| table1-nback-correct-session | reproduced | F(1,238) = 4.75, p = .030, more correct after training. All variants have p < .05 (cell 28). |
| table1-nback-correct-response-type | reproduced | Response F = 12146 and condition × response F = 16.3, both p < .001. The response F is about 13 times the paper's 900.74 (cell 30). |
| table1-nback-correct-no-group-effect | reproduced (depends on the exclusion) | None of the eight group terms has p < .05; the smallest is group × response, .066. With the two copied recordings kept, group × response has p = .037, which would be partially_reproduced (cell 32). |
| sart-no-behavioural-change | reproduced | Session and group × session: counts p = .73 and .83; RT p = .31 and .090 (cell 35). |
| localglobal-no-behavioural-change | not_reproduced | Group × session on counts has p = .0006 (O4 b: .023), and session on RT has p = .003. The count effect comes largely from missing trials. Without those four participants it is .087, but RT group × session becomes .026, so the criterion fails either way (cell 37). |
| fig8-nf-gamma-increase-2back | not_reproduced | No electrode increases under any reading. Gamma decreases at 31 of 64 electrodes at FDR .05, including AFz, Fz and four of the five named left electrodes (cell 40). |
| fig8-sham-gamma-no-change-2back | reproduced | No significant electrode in any time range; smallest corrected p is at least .99, or .81 without component removal (cell 42). |
| gamma-no-group-interaction-2back | reproduced (depends on the exclusion) | No significant electrode in (a), (b) or (c); smallest corrected p is .057 to .088 across seeds. With the copies kept, 10 to 11 electrodes are significant in the main run, which would be not_reproduced (cell 44). |
| sart-localglobal-eeg-no-change | reproduced (on the claims file's assumption) | Gamma: no significant electrode in either task, group test or interaction; smallest corrected p is .09 (cell 46). |
| training-theta-group-difference, training-theta-session-difference, training-theta-increase-vs-sham, fig5a-nf-theta-rises-over-days, fig5a-sham-no-theta-trend, nonresponders-quarter, fig5b-responders-theta-rises, fig6-nf-spectra-pre-post, fig6-sham-spectra-no-change | blocked, data_missing | I checked the file list (1325 files). It holds only LG, NB1–3 and SART recordings, with no training or baseline files in `sub-*`, `sourcedata` or `code`. ds001787 (v1.1.1) has one task, "meditation", and three sessions. No part is testable. |
| strategy-self-report | blocked, data_missing | `participants.tsv` holds only id and group; there is no questionnaire file. |

## B. Problems

1. **[affects a conclusion] Excluding the copied 2-back files decides two outcomes (cells 5, 32, 44).**
   - The exclusion is justified. The source checksums match, and the archive's file ids show the events tables are identical.
   - The paper's 242 error df need all 288 cells, so the authors evidently had a value in the two affected cells, probably from these copies.
   - The "per 280 letters, with copies" variant matches Table 1 closely: session 8.38 vs 8.60, condition 126.6 vs 127.4, subject 2.76 vs 2.78.
   - The conclusions for table1-nback-correct-no-group-effect and gamma-no-group-interaction-2back should state this dependence.

2. **[affects a conclusion] Incomplete local-global recordings are kept in the main count GLM (cell 37).**
   - Subs 4, 12, 14 and 22 have 318 to 539 of 800 trials in a session, so the p = .0006 largely measures missing data.
   - On correct rate, group × session has p = .67 and session has p = .040.
   - "Not reproduced" should not be presented as a training effect on accuracy. Combining rate with full-sample RT (.068) would give partially_reproduced.

3. **[affects a conclusion] The GLM error term ignores between-person variation in change (`GLM`, cells 19, 37).**
   - This is the paper's own method, so it is not an error by the analyst.
   - In my simulation with no group effect, group × session was significant in 22% of runs when participants varied in their change, and in 8% when they did not.
   - Participant-level tests are not significant for n-back RT (p = .177) or local-global RT (.158 and .379). This also weakens the single-trial p-values.

4. **[does not affect a conclusion, as far as shown] A README exclusion is printed but not tested (cell 9).**
   - The README says sub-011's pre 2-back and sub-018's pre SART were excluded for conversion problems. Both are in the snapshot and are used without comment or a variant.
   - Sub-011 is in the sham group, and its source for that run is only an `.fdt` file. The 2-back RT p = .056 and the gamma interaction (about .07) are close enough to .05 that a variant is needed.

5. **[does not affect a conclusion] The "no limit" RT variants contain artefacts (cells 3, 19, 23).** They include "reaction times" up to 22 s next to gaps in the events. The significant no-limit results (.011 and .030) should not count as support. The 1500 ms limit is the right main choice.

6. **[does not affect a conclusion] 2-back event timing is unsettled (cell 16).** Only 67% of recordings align within 60 ms, and sub-012 and sub-024 post are off by 262 and 293 ms. This weakens readings (b) and (c), but (a) does not use event times within the task and agrees with them.

7. **[does not affect a conclusion] Component removal has a fallback in 20 of 144 recordings (`eeg_measures`, `blink_map`, cell 12).**
   - Three are 2-back recordings, all in NF. "Fits" means only that the channel count matches.
   - Without component removal, NF still shows 20 decreases and no increase. Without subs 18, 19 and 24, the change stays near −2 dB.

8. **[does not affect a conclusion] The NF gamma decrease is not explained.** It is large (−1.1 to −3.4 dB at the named electrodes) and widespread, which could be muscle or recording-noise differences between days. It is enough to reject the claimed increase, but should not be read as a neural effect.

9. **[does not affect a conclusion] The statement about sub-012's own 2-back is incomplete (cell 6).** The notebook says a 77 s fragment is all that remains. `sourcedata/GE` also holds `GE1_NB2_1BDFdata_Testdata-Deci.bdf` (13.8 MB), which is really a MATLAB file. `GE1_SART1_…bdf` (4.2 MB) is the same type. Neither is mentioned.

10. **[does not affect a conclusion] The response main effect does not match in size (cell 30).** F is 12146 against 900.74, so the paper probably scaled the responses differently. Rates give 499.5. The notebook should say that the measure is uncertain.

11. **[does not affect a conclusion] Claims file, O8 and header.** O8 says removed electrodes and components "are not listed", but the dataset lists them. Using those lists is better than the planned automatic stand-in. The header says the GitHub repository has no task code; the dataset has approximate scripts in `code/tasks/`. I found no misreading of the paper that changes a criterion.

**Helper checks on synthetic data.** All of these behaved correctly:
- n-back scoring
- type III F values against nested-model comparison, including missing cells
- GLM contrasts
- both permutation tests against t-tests
- component removal (about 1% error)
- spectral scaling
- spline interpolation

The numbers I traced derive from the loaded data, except the paper's values, which are typed in for comparison. There is no train/test step, and no claim states a chance level.

## C. What I could not check

- **Sub-011 and sub-018:** whether leaving them out changes any outcome. Needed: the n-back RT, Table 1 and gamma tests without sub-011's pre 2-back, and the SART tests without sub-018's pre SART.
- **Sub-012's own 2-back:** whether the MATLAB file holds usable data. Needed: its number of samples, events and recording date.
- **Cause of the gamma decrease:** needed: per-participant 30–45 Hz levels before and after, a pre/post spectrum up to 100 Hz, and a split by temporal and central electrodes.
- **Component maps:** whether channel order matches the retained electrodes. Needed: a few plotted maps, or the correlation of each removed component with frontal channels.
- **Local-global with both fixes:** needed: group × session on correct rate without subs 4, 12, 14 and 22.
- **Figures 5 to 8:** values read from images (the Figure 7 means and p-values, the Figure 8 electrodes and band) could not be confirmed, because only the paper's text was supplied.
