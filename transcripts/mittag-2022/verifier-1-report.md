## A. Outcomes

The claims file has 21 claims. The notebook tests 1 and treats 20 as blocked. I agree with that split.

| Claim | Outcome | Reason |
|---|---|---|
| sec32-reliable-assr | **reproduced**, for the one infant tested only | Cell 18, all temporal sensors, average over 110 epochs. Reading (a): z = 10.9 (null 95th percentile 7.2) with the -0.2 to 0 s baseline, and 1.87 (0.95) with -1 to 0 s. Reading (b): r = 0.036 (0.017) and 0.065 (0.024). All p = 0.005 and hold for five seeds; r peaks at the 40 ms lag (cell 20). The level is an assumption, the response is weak, and "high" signal-to-noise is not shown (B1 to B4). |
| fig2c-auditory-cortex-maximum | blocked, data_missing | Needs a grand average over infants in source space. The archive has one infant and only a README under `derivatives/freesurfer`. |
| fig3-theta-reduced-at-risk | blocked, data_missing | One infant, no risk label. |
| disc41-theta-reduced-at-both-ages | blocked, data_missing | No groups, and no second infant or age. |
| table2-alpha-beta-no-group-difference | blocked, data_missing | No groups. |
| table2-gamma-no-group-difference | blocked, data_missing | No groups. |
| disc41-no-hemisphere-effect | blocked, data_missing | The hemisphere term needs the full model over infants. Cell 26 gives left and right values for one infant, which cannot test it. |
| fig4-at-risk-left-theta-words-understood | blocked, data_missing | No CDI scores, one infant. |
| fig4-control-right-theta-words-understood | blocked, data_missing | Same. |
| fig4-control-theta-gestures | blocked, data_missing | Same. |
| fig4-at-risk-left-theta-late-gestures | blocked, data_missing | Same. |
| disc43-gesture-correlation-counts | blocked, data_missing | Same. |
| disc43-gesture-means-similar | blocked, data_missing | No CDI scores. |
| fig4-control-left-theta-combined-words | blocked, data_missing | No CDI scores, one infant. |
| fig4-at-risk-left-theta-combined-words | blocked, data_missing | Same. |
| disc43-words-understood-by-age | blocked, data_missing | Same. |
| disc43-gestures-by-age | blocked, data_missing | Same. |
| disc43-combined-words-by-age | blocked, data_missing | Same. |
| table1-parents-with-dyslexia-poorer | blocked, data_missing | No parent data. |
| table1-parents-matched | blocked, data_missing | No parent data. |
| methods-infant-groups-matched | blocked, data_missing | `participants.tsv` has one infant, with sex n/a and no SES. |

**Archive check.** I queried the OpenNeuro API for the 1.0.3 file list and read its small metadata files. It holds `sub-102`, an empty-room recording, and no phenotype, group or parent files. No blocked claim can be tested in part. An individual 3 to 5 Hz source map for `sub-102` could be built with an external template, but it would not decide fig2c.

## B. Problems

1. **[affects a conclusion] Scope and identity of the infant (cells 4, 6, 7).** The claim says "all infants", and one is tested.
   - `participants.tsv` gives age 15 with units "years", while the README says "infant". The notebook prints both but does not resolve the conflict in the cells I have.
   - Neither 15 years nor 15 months matches the paper's 6 and 12 month groups. The ear landmarks in `coordsystem.json` are 10.7 cm apart, which fits an infant, and the derivatives README names a 6-month template.
   - The README cites both this paper and the authors' 2021 paper. Membership in the final sample of 53 is therefore unverified.
   - The outcome should be worded as "one deposited infant", not as support for "all infants".

2. **[affects a conclusion] "High signal-to-noise ratio" is not supported (cells 18, 26, 29).**
   - Mean r is 0.036 to 0.065, and no continuous ridge is visible along the dashed line in the cell 29 maps.
   - The paper's own locking measure does not separate theta from sign-flipped averages over the whole sweep (left p = 0.293, right p = 0.146).
   - Any "reproduced" should cover a detectable response, not a high one.

3. **[affects a conclusion] Reading (a), "z above zero", is met by noise.** This is a weakness of the claims file criterion.
   - In cell 18 the sign-flipped averages have mean z of 5.8 and 0.74, and 95 to 100% of them are above zero.
   - In my synthetic test of `evoked_test`, 60 of 60 pure-noise data sets gave z above zero with both baselines.
   - The author's added null threshold is therefore necessary, and it is a reasonable stated assumption. Raw z values without a null carry no evidence. This applies to the band table in cell 20 and to `z_along_sweep` in cell 24.

4. **[affects a conclusion] Reading O1b (single epochs) is much weaker (cell 24).**
   - With all 110 epochs, r = 0.028 against a shifted maximum of 0.022, and 0.025 against 0.024. Left temporal sensors fall below the shifted maximum with both baselines.
   - With the cleanest 60 epochs, r is negative with both baselines (-0.006, -0.008), and z is -0.037 with the -1 to 0 s baseline.
   - The paper's wording ("evoked", "steady-state") favours O1a, and the 60-epoch subset is the author's variant, so I keep the outcome. The conclusion must state this dependence.

5. **[does not affect a conclusion] MEG2421, the paper's example sensor, is mixed (cell 18).** Reading (b) with the -0.2 to 0 s baseline gives r = 0.016, p = 0.408, below the null threshold. The other three tests hold, one narrowly (z = 13.2 against 12.4).

6. **[does not affect a conclusion] The "rate in band" locking is saturated (cell 26, `multiple_r2`).** At theta and alpha there are 42 and 72 samples for 144 to 156 sensors, so r² = 1.000 for data and null alike. The "above" flag for right theta compares values that both print as 1.000. These rows carry no information and are not labelled so.

7. **[does not affect a conclusion] The "above" count in cell 26 is generous.** With 40 flips, four of the eight rows flagged above the 95th percentile have p = 0.073. At p < 0.05 the counts are 3 of 12 (whole sweep) and 1 of 12 (rate in band, the saturated theta row), not 5 and 3. No correction for 24 tests is mentioned.

8. **[does not affect a conclusion] The silent interval differs from the paper (cell 7).** It is 2.03 to 4.02 s, against 1 to 1.2 s in Methods 2.4, and no interval matches. The notebook prints this without discussing it. Cell 14 shows a rise after 6.6 s, which supports the assumed sound length.

9. **[does not affect a conclusion] Cardiac projectors are doubtful (cells 10, 12).** They rest on 76 detected beats per minute, too few for an infant. The notebook says so, and the variant without projectors holds (cell 22).

10. **[does not affect a conclusion] The positive control says little about sensitivity (cell 28).** The 13 sensors already pass with nothing added, so it gives no detection limit. There is no negative control on real data, such as the empty-room recording.

11. **[does not affect a conclusion] Sensor type was not run as a reading.** The claims file lists it as open, but the main test pools magnetometers and gradiometers. The zero-added rows of cell 28 are a partial check: 13 right gradiometers alone pass all four tests (p = 0.005 to 0.040).

12. **[does not affect a conclusion] The rule was fixed on a faulty earlier version (cell 17).** The author discloses this. It cannot be verified from the files.

**Checked and found sound**
- `evoked_test` on synthetic data: false-positive rate 2 to 7% at p ≤ 0.05 with noise only, and 2 to 3% with onset and offset transients only. An added tracking signal was detected in every run.
- `tfr`, `ridge` and `correlation` recover a 40 ms lag, though the peak is broad (0.69 at 0 ms, 0.71 at 40 ms, 0.67 at 100 ms).
- The cross-talk transpose in `read_crosstalk` is right for MNE 1.13.2, which transposes files but not dicts.
- tSSS, projector, wavelet, band, lag and baseline settings match Methods 2.5 and 2.6. The wavelet width, amplitude and baseline alternatives were run and hold.
- There is no train/test split, so leakage does not arise.
- I found no misreading of the paper in the claims file in the passages I compared. Its weak point is the criterion noted in B3.

## C. What I could not check

- **Whether `sub-102` is in the final sample, and its age.** No notebook output could settle this; it needs the authors. A printed head size and a statement on the "15 years" entry would help.
- **tSSS and movement compensation quality.** I did not run the recording. Sensor noise or evoked maps before and after `maxwell` would show it.
- **Whether one bad epoch drives the O1b result.** The largest epoch is 579 fT/cm against a median of 229. O1b with only the worst few epochs removed would show it.
- **A null for O1b z and for the band table in cell 20.** The same z along time-shifted ridges would supply it.
- **Specificity on real data.** The same test on empty-room data or on pseudo-triggers would show it.
- **Magnetometers alone and gradiometers alone over all temporal sensors.** Two more rows in cell 22 would cover this.
- **The paper's figures.** Only text was supplied, so I could not compare the maps with Figure 2B.
