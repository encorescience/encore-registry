The attempt on nwakamma-2024 is finished: all 25 claims were tested and none is blocked. 17 are reproduced, 3 partially and 5 not. The main finding holds with nearly the paper's values: the frontoparietal (FP) alpha centre frequency is slower after mTBI.

The entry passes its checks with 0 errors, and the handover is in `executed/nwakamma-2024/handover/`. Nothing is committed, and I did not verify my own work.

## 1. Outcomes

"A" marks an outcome that rests on a stated assumption.

| Claim | Outcome | Key result (paper in brackets) |
|---|---|---|
| table1-cohort-matched | reproduced | 58 and 32 people (56 and 32); age p = 0.997, sex p = 0.375 |
| table1-education-differs | reproduced | 13.48 and 14.78 years, p = 0.023 |
| supptable1-preprocessing-quality | reproduced | p = 0.338, 0.169, 0.169 |
| suppfig1-model-fit | reproduced, A | mean R² 0.990 to 0.992, lowest 0.958 |
| aperiodic-whole-brain-no-difference | reproduced | p = 0.334, 0.304 |
| aperiodic-fp-no-difference | reproduced | p = 0.477, 0.591 |
| peak-counts | not reproduced, A | 2.86, 2.65, 3.23, 3.04 (3.94, 3.03, 4.26, 4.37) |
| group-peaks-alpha-beta1 | reproduced | about 10 and 20 Hz in both groups |
| table2-whole-brain-periodic-no-difference | not reproduced, A | beta bandwidth differs, p = 0.022; the other five do not |
| **fig2-fp-alpha-frequency-slower** | reproduced, A | 9.84 and 10.48 Hz, p = 0.023 (9.76 and 10.48, p = 0.020) |
| table2-fp-other-periodic-no-difference | reproduced | smallest p = 0.518 |
| suppfig3-frontal-electrodes-drive | not reproduced, A | parietal p = 0.044, frontal p = 0.161; unstable across readings |
| alpha-slowing-outside-canonical-band | reproduced | 3 mTBI participants below 8 Hz, no controls |
| supp-theta-power-increased | reproduced | p = 0.023 in both regions |
| supp-fp-beta1-power-decreased | partially reproduced | right direction, p = 0.480 |
| supp-other-relative-power-no-difference | reproduced | smallest p = 0.295 |
| supp-canonical-alpha-peak-slower | not reproduced, A | right direction, p = 0.081 and 0.143 |
| whole-brain-alpha-difference-disappears | not reproduced, A | canonical p = 0.081, parameterized p = 0.062 |
| fp-alpha-slowing-more-pronounced | reproduced | 0.64 against 0.32 Hz |
| fig3-composite-lower | reproduced | p = 0.040 |
| fig3-fluency-lower | reproduced | p = 0.037 |
| table3-control-memory-no-difference | reproduced | p = 0.234, 0.292 |
| fig4-alpha-by-time-composite | partially reproduced, A | b = 0.023, p = 0.436 (0.049, p = 0.039); one participant dominates |
| fig4-simple-slopes | partially reproduced, A | the slope at -1 SD is also significant, p = 0.034 |
| fluency-no-interaction | reproduced | p = 0.957 |

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Critical:** sub-027 and sub-028 are the same recording, filed as two participants.
- **Critical:** participants 3020 (mTBI) and 3023 (control) have identical executive function scores at session 1.
- **Major:** session 1 EEG exists for only 44 mTBI and 26 control participants, against 56 and 32 in the paper. The EEG tests therefore have less power.
- **Minor:**
  - The second rest period falls between the two task halves, not in the last 2 minutes.
  - Three files have short eyes-closed data.
  - One recording (sub-024) is very noisy.
  - The sidecar files are incomplete.

**Finding about the paper:** its 56 mTBI participants match the dataset's 58 without 3116 and 3120. They include eight people outside its stated criteria.

**Assumptions**
- Both eyes-closed periods are used, joined.
- Welch's method runs over the joined segments.
- Power is taken on a 1 Hz grid, as the mean of linear power over channels.
- Influential participants stay in the models.

**Questions for the paper's authors**
- Were both rest periods used, and how was Welch's method run?
- How was 1 Hz resolution reached from a 2 s window?
- What was done with influential outliers, and how was time coded?
- How was the canonical alpha peak defined, and which electrodes and test were used for the frontal and parietal regions?
- What are the correct beta values in Table 2, and why are the simple slopes unevenly spaced?

I asked a reader no questions.

## 3. Protocol points

1. **Seeds:** the protocol takes every seed from the claim, but HAPPE's code fixes its own random stream. I used HAPPE's stream for the main result and ran five claim-based seeds beside it. No outcome changed.
2. **One seed per claim:** a single preprocessing run serves all the EEG claims, so they share the seeds of the fig2 claim.
3. **Absence claims with several readings:** the protocol says to judge absence on the paper's test alone, while the claims file says to combine readings. I used the main reading and marked the outcome as an assumption where readings differ.
4. **"64 channels as recorded" (claims file):** the files hold 63 scalp channels, VEOG and EKG. I submitted the scalp channels plus VEOG, and show 63 channels and CPz restored as variants.
5. **Different samples per claim:** the protocol does not say what to do when scores cover more people than recordings. I used everyone with the needed data and also show the EEG subset.
6. **Closed software:** there is no rule for a MATLAB pipeline that can only be rewritten. I ported it, used a published method for the closed wavelet step, and recorded both as deviations.
7. **File ids:** the archive page wants each file's id in the notebook header. With over 200 files, I print them at the end.
8. **Finding kinds:** none fits duplicated recordings or scores well. I used `metadata_error` and `other`.

## 4. Runtime and failures

- The final clean run took 17 minutes. An earlier one took 33 minutes because the thread limit was set too late; I fixed that and reran.
- During development, my filter let the recordings' constant offset through and inflated the bad-channel counts. I fixed it before any group result was computed.
- All 25 claim outputs in the final run match the numbers I wrote the conclusions from.
- `git status` shows an untracked `scripts` item. It is a sandbox placeholder, not part of the entry, and should not be committed.
