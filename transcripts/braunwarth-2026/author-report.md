I tested 10 of the 21 claims; the other 11 are blocked because the EEG files can't be read or epoched. The entry check and a clean run both pass (`entry.py all`: 0 errors), and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| sample | reproduced, rests on an assumption (the reconstructed sample) |
| cognitive-tests | reproduced (t(47) = −6.76 and t(46) = 8.39, the same as the paper) |
| acc-learning-block | reproduced, rests on an assumption (F 180.5; within tolerance only on the reconstructed sample with timeouts excluded) |
| acc-feedback-condition | reproduced (F 78.3) |
| acc-age-interactions | partially reproduced (the three-way F is 4.20 against 5.14 under every reading) |
| acc-blocks-within-groups | reproduced (8 of 8 increases significant, 4 of 4 flat steps not significant; 4 of 8 t values within tolerance) |
| acc-age-by-block | partially reproduced, rests on an assumption (strong feedback LB2 also differs, p = 0.044) |
| rt-age | reproduced (F 46.5) |
| rt-learning-block | partially reproduced (LB3 vs LB4 p = 0.067, paper 0.028) |
| rt-feedback-condition | partially reproduced (Age × Condition F 13.6 against 10.9; older t just outside tolerance) |
| 6 FRN and 5 P3b claims | blocked, `metadata_insufficient` |

## 2. The dataset

The project has 58 files, all at version 1 (the only version of each). The live listing matches the target list, so that is the version pinned.

- **EEG files cannot be used.** The 53 BrainVision `.eeg` files come with no `.vhdr` header and no `.vmrk` marker file. The values fit int16 samples over 64 channels, but the channel names, scale and feedback onsets are missing, so no ERP can be computed. Recorded as a major `data_missing` finding.
- **Exclusions are not recorded.** Participants 300, 359 and 367 are clearly excluded, as they lack data. Matching Table 1 identifies the other three as younger 305 and older 357 and 370, the only exact match. On that sample the paper's DSST and MWT t values come out exactly, though they were not used to choose it. Recorded as a major `selection_undocumented` finding.
- **Older adults' sex counts are reversed** against Table 1: the files give 14 male and 9 female, the paper 9 and 14 (minor).
- **The demographics sheet has typed ID errors**: 300 and 357 appear twice, 123, 168 and 999 match no participant, 368 and 375 have no row, and there is no codebook (minor).
- **`fbvalence` is not the feedback shown.** It is "positive" on every valid trial whatever the response. The condition codes `emotional` and `neutral_scr` are undocumented; I read them as strong and weak feedback (minor).

**Assumptions:** the reconstructed sample, and timeouts excluded from accuracy (the paper's RT < 100 ms rule removes them, since timeouts have RT 0). Every analysis is also shown on all participants, with timeouts counted as errors, and under both ANOVA sum-of-squares types and both readings of the Greenhouse-Geisser correction.

**Questions for the paper's authors** (one `methods_unavailable` finding):
1. Which participants were excluded?
2. Are Table 1's older sex counts reversed?
3. Were timeouts excluded from accuracy or counted as errors?
4. The Methods say Bonferroni, but the printed p values are uncorrected. Which applies?
5. Which R function and sum-of-squares type were used, and when was the Greenhouse-Geisser correction applied?

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **Which block reason for EEG without header or markers.** The signals are there but can't be interpreted (`metadata_insufficient`), while the markers themselves are missing (`data_missing`). I used `metadata_insufficient` as the reason and `data_missing` for the finding.
2. **A reconstructed sample makes the sample claim circular.** The protocol doesn't say what to do when the data hold no exclusion list and the sample is rebuilt from the paper's own statistics. I adopted it as an assumption, marked the sample outcome as holding by construction, and used the untouched t values as an independent check.
3. **Data and paper disagree on sex counts.** The protocol says such a mismatch is about the data, but here the files agree with each other and the paper is more likely wrong. I filed it as `other`, about the data, minor.
4. **No criterion for tolerance misses.** For `rt-feedback-condition` the criterion defines only "reproduced", and some values fell outside tolerance. I used the protocol's general meaning of `partially_reproduced` (effect present but differing).
5. **Bonferroni on the absence part.** In `acc-age-by-block`, a Bonferroni reading could make the null comparisons pass. I followed the criterion's explicit instruction to judge absence at the printed, uncorrected p.

## 4. Runtime and failures

- The notebook runs in about 25 s with 0.3 GB peak memory; the whole run took about 21 minutes (02:06 to 02:27 UTC).
- The OSF API returned HTTP 500 intermittently; retries handled it.
- Nothing failed.
- `git status` shows untracked dotfiles and the folders `.idea`, `.vscode` and `scripts`. They are sandbox device mounts dated 02:05, before this run; I left them alone, so they should not be committed.

Files are in `entries/braunwarth-2026/` and `attempts/braunwarth-2026-01.yaml`.
