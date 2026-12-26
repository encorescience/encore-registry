**Verifier report, round 1: de Camp (2013), camp-2013**

The claims file has 27 claims. The notebook tests 25 and blocks 2.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig3-dye-coupling | blocked (data_missing) | The image deposit has 5 cases (cell 74). It has no list of injections and no folder for the singly stained neuron. See B12 for the part that could be tested. |
| fig8-gaba-colocalization | reproduced (rests on an assumption) | 4 of 5 cases at ratio limits 1.2 to 1.5, but 3 of 5 at 1.75 and 2 (cell 72). |
| fig5-multiple-units | not_reproduced (rests on an assumption) | Separated units are 1, 2, 1, 1, 1, 3, 1, total 10 against 23. Only N90122bri matches, and five recordings have fewer than two (cell 16). |
| fig5-antisynchrony-every-recording | partially_reproduced | 6 of 7 recordings under s1 and 5 of 7 under s2. N90122ri has none (cell 26). |
| table1-long-timescale-rho | not_reproduced | 5 of 32 within tolerance, 25 of 32 with the same sign. No variant exceeds 7 (cell 22). |
| table1-short-timescale-rho | not_reproduced | 3 of 32 under s1, 1 of 32 under s2 (cell 24). |
| table1-short-antisynchrony-rule | not_reproduced | s1 gives 16 antisynchronous, 14 synchronous and 16 negative. Partial needs more than 16 negative, so it misses by one pair (cell 28). s2 alone would give partial. |
| table1-antisynchrony-both-most-frequent | partially_reproduced | Most frequent, with 10 pairs instead of 8; the next combination has 8 (cell 30, s1). |
| table1-opposite-signs | not_reproduced | 1 and 1 against 7 and 6 (cell 32). |
| table1-one-timescale-only | partially_reproduced | 1, 5, 1 against 4, 4, 1. Only the single-pair count matches (cell 34). |
| table1-synchrony-both-rare | not_reproduced | 5 pairs against 2 (cell 36). |
| fig6-7-11-spikelet-amplitude | partially_reproduced | All units are below the single neuron. On peak minus baseline, (a) fails (median 7.0, mean 8.0 mV) and (b) fails (n80108 at 43 mV) (cell 38). See B5. |
| fig11-single-neuron-one-unit | reproduced | One unit fires throughout; the 50 set-aside events lie at 24.8 to 58.5 s, inside the 150 s limit (cell 40). See B6. |
| fig6-no-odour-response | reproduced | Both units are inside the pre-stimulus range under r1 and r2 (cell 44). The test is weak: unit 2's range is 0.5 to 31 Hz. |
| fig6-unit2-rate-increases | partially_reproduced | 2.5, 0.5, 2, 15.5, 31 Hz: trial 5 exceeds trial 1, but the rate drops from trial 1 to 2 (cell 46). |
| fig7-units-respond-differently | partially_reproduced | 4 of 5 units behave as stated; unit 5 does not increase (-1.5 and -0.5 Hz) (cell 48). |
| fig7-response-trends-over-trials | reproduced (fragile) | Both r2 readings meet the criterion; r1 gives partial and not reproduced (cell 50). See B7. |
| fig7c-unit3-suppression | reproduced (fragile) | The outside rate grows from 3 to 18.5 Hz. Silence holds only under reading (b): 0.93 Hz against a limit of 1.0 Hz (cell 52). |
| fig7-phasic-tonic | partially_reproduced | Conditions 1 and 3 hold; unit 5 has no positive phasic part (cell 54). |
| fig7d-unit4-when-others-quiet | partially_reproduced | Mean 8.8 against 24.0 Hz, but 2 of 19 bins lie above the mean (cell 56). |
| fig9-antagonistic-linalool | not_reproduced | Both units increase under r1 and r2, in every trial (cell 58). Swapping the unit order cannot change this. The paper's own Figure 9B also shows unit 2 rising. |
| fig9-other-odours | not_reproduced | Heptanal: unit 2 rises (+14.75, +31 Hz). Hexanol: opposite signs (cell 60). |
| fig9-unit2-lower-baseline-higher-peak | partially_reproduced | The baseline is lower (11.4 against 14.8 Hz), but the peaks tie exactly at 35.56 Hz (cell 62). |
| fig10-unit2-multisensory | partially_reproduced | By the file's markers only odour and light can be tested, and both rise. The criterion's literal wording (legend order) gives reproduced (cell 64). See B1. |
| fig10-unit1-first-sugar-only | partially_reproduced | The first trial has the most spikes (256, then 188). The file labels that stimulus linalool, so a sugar response is not shown (cell 66). In legend order it is reproduced. See B1. |
| fig10-opposite-rate-trends | reproduced | Reading (b): unit 2 rises (+1.38, +1.32) and unit 1 falls (-0.94, -0.65) (cell 68). |
| fig9-10-oscillatory-activity | blocked (methods_underspecified) | The paper gives no measure or test. The notebook draws the rasters but states no defensible measure. |

The paper states no chance level for any selection.

## B. Problems

1. **[affects a conclusion]** Stimulus identity in n90122b is handled inconsistently (cells 63 to 66; `by_marker`, `valve`, `fig10_first`).
   - The multisensory criterion says "Traces 1 to 18 in the order of the legend". The notebook uses the file's markers instead, which changes reproduced to partially reproduced.
   - For `fig10-unit1-first-sugar-only` it keeps the legend order, although it prints that the "first sugar" pulse is labelled LinOl.
   - One rule should apply to both claims, with the other shown as a reading. I applied the markers to both.
   - Labels are carried forward from the last typed text (14 texts for 21 pulses), so some may be stale. The notebook does not discuss this.

2. **[affects a conclusion]** The separation rule is the author's own, and it decides `fig5-multiple-units` (`separation`, `separated_units`, cell 16).
   - On my synthetic Gaussian clusters it finds two equal clusters only from about 4 SD apart, and a 5000:300 pair only from about 5 SD.
   - It is stricter than the paper's practice. The author's stored sort of the single neuron has two large codes, 3 and 6, with a dip of 1 (cell 40), so that sort divided a cloud with no gap.
   - "Not reproduced" therefore means "no gap by this measure". The dip limits 0.3 to 0.9 do not rescue the claim (total 10 to 12).

3. **[affects a conclusion]** The main sort is not the one closest to the paper (`sort`, cell 19).
   - k-means on height alone is nearer to Figure 5 in six of seven recordings.
   - That variant changes five outcomes (cell 76): antisynchrony in every recording to R, the short-timescale rule to P, unit 3 suppression to P, unit 4 to R, and the Figure 9 baseline and peak to R.
   - These outcomes depend on the sort and should be described that way.

4. **[affects a conclusion]** The imposed units are often not the paper's units, so most unit-level failures cannot be separated from sorting differences.
   - Table 1 under s1 implies a longest unit of about 4800, 5500 and 800 spikes for N90120ri, N80108ri and N90122ri. The notebook has 4019, 3452 and 522 (cell 19).
   - For N90127ri, fitting the printed s values gives relative counts of about 0.64, 1, 0.81, 0.13, 0.45. The notebook has 1, 0.80, 0.81, 0.12, 0.20.
   - Some pairs look like one unit split in two: N90127ri u3u5 has l = 0.82 (paper 0.23), and N90122ri u1u2 has 0.66 (paper 0.26).
   - Spike height drifts strongly within recordings (cell 17), so k-means may partly divide by time. The notebook never compares its counts with those Table 1 implies.

5. **[affects a conclusion]** The amplitude claim depends on file scales that cannot be right (cells 9 and 38).
   - The two 5000 Hz files have baselines of +124 and -297 mV.
   - If their scale is ten times too large, the single neuron is 8.9 mV. That is below both N90122bri units and two N90127ri units, so "all units smaller" would fail.
   - Only n80108 against the single neuron is a like-for-like comparison, and that ordering holds.
   - Peak-to-trough with a mean gives 9.5 mV and would meet (a), so the choice of median or mean matters.
   - Cell 38 prints no outcome or rule for combining the readings.

6. **[does not affect a conclusion]** The one-unit result for the single neuron is not specific (cells 16 and 40).
   - The same rule also gives one unit in five of the seven dye-coupled recordings, so it does not separate this neuron from them.
   - At thresholds of 6.7 and 8.0 mV, a second separated cluster of small events (about 10 mV) appears through the whole recording.

7. **[affects a conclusion]** `fig7-response-trends-over-trials` rests on very few spikes (`fig7_trends`, cell 50).
   - Unit 5's r2 rates of 0, 0, 2, 2, 4 Hz are 0, 0, 1, 1 and 2 spikes.
   - Its mean r2 change is negative, so a response that is absent on average is scored as "growing". The code divides by the absolute mean, which hides this.
   - The outcome is N under mixture and 220 Hz, and P under height x0.85.

8. **[does not affect a conclusion]** Unit numbering uses hand-read rows of Figure 5 that include stimulus-locked activity (`FIG5`, `numbered`). The claims file allows this, but it favours the claimed response pattern for the Figure 7 units. The margin over the next-best numbering is not shown.

9. **[does not affect a conclusion]** Masked artefact time counts as zero spikes for all units in the 1 s bins (`counts`, `Recording.bad`; 9.6 s in N90127le, 8.6 s in N90122ri). This pushes rho upward. My rough simulation gives about +0.1 and +0.04, too little to change any outcome.

10. **[does not affect a conclusion]** s1 is a function of spike counts only. The notebook demonstrates this (change of 0.0 with random times, cell 24). Outcomes under s1 therefore say nothing about millisecond synchrony, and any conclusion should say so.

11. **[affects a conclusion]** The colocalization count is fragile (`colocalized`, cell 72).
    - A case passes on its best profile. n80108 has 54 profiles and no soma image, so it has many chances.
    - n90122ri passes at 1.56 against a limit of 1.5.
    - There is no control, such as shifted or rotated dye masks, to show how often a case passes by chance.

12. **[does not affect a conclusion]** The dye-coupling block is right for "every injection" and for the exception, but part could be tested. The criterion accepts more than one stained soma or neurite in each of the five deposited brains. Cell 74 counts somata only, on single images with a half-maximum threshold, and finds one in most.

13. **[does not affect a conclusion]** Smaller points:
    - The docstring of `separation` says "all spikes", but the code uses only the pair's spikes.
    - The three DigMark 1 light pulses of n90122b are left out of the "any later trial" and slope tests without a check.
    - A 220 Hz variant was run for n90127ri but not for n90127le.

**Claims file against the paper.** I found no misreading that changes an outcome. All 64 expected values and tolerances in `pct.py` match the claims file, and the paper's class counts are recovered (2, 7, 6, 8, 4, 4, 1).

**Archive.** The Figshare API confirms version 5 with 8 `.smr` and 8 `.S2R` files, and no sorted-spike or other data files. The image deposit is version 3, a single zip.

## C. What I could not check

- **The parsing of the `.smr` files, and the claim that no usable sort survives in deleted channels.** I did not open the data. A dump of each deleted channel's type, item count and codes would help, especially "Memory" and "nw-2".
- **Whether the n90122b labels are stale.** Printing the times of the 14 operator texts and the 28 keyboard events beside the pulses would show it.
- **How secure the unit numbering is.** The RMS of the best and second-best numbering per recording would show it.
- **Whether a sort matching the paper's spike counts would reproduce Table 1.** A table of sorted counts against the counts implied by the s values, plus a run tuned to them, would show it.
- **Whether the drift in spike height creates the units.** Spike height over time coloured by unit would show it.
- **The amplitude scale of the 2008 files.** The Figure 11C trace redrawn against any scale the figure prints would help.
- **The image zip's full file list, and the channel assignment for n80108 and n90127.** I did not download the zip. The file list, dye and antibody overlays with the detected profiles, and a shifted-mask control would allow a check.
- **The protocol and archive pages under `docs/`.** They are not in my materials, so I could not verify the notebook's appeal to "protocol, step 2: trust the data".
