I've written `claims/ribeiro-2022.yaml`. The quote checker reports 0 problems, and I made no commit. I did not look at the dataset's data or files.

**Text read**
- I read the eLife version of record as served by PubMed Central (PMC9129875): main text, Methods and all figure supplement legends. The text mentions no separate supplement.
- I read the linked GitHub code at commit `e26e2e2c`, scripts only. The repository also holds behavioural `.mat` files, which I did not open.

**Claims**

| | Count |
|---|---|
| Claims | 73 |
| With a quote | 73 |
| With a criterion | 73 |
| With statistics | 51 |
| With expected values | 12 |

**Details the paper leaves open, with the readings named in the file**
- **Hand rejection (A):** the rejected ICA components, EEG periods and pupil epochs are not published. For components the readings are ocular only, or all non-brain. For periods and epochs, the authors' marks are used if deposited. Otherwise any automatic rule is an assumption, shown next to no rejection.
- **Trials in the Figure 10 models (B):** either correct go trials, or the code's sets. The code takes every artefact-free epoch for the EEG, and correct go plus cue-only trials for the pupil.
- **Responses slower than 700 ms (C):** kept in the reaction times (code) or left out.
- **Single-trial alpha band (D):** 8 to 13 Hz (code) or 7 to 14 Hz (Methods).
- **Scalp regions (E):** a narrow and a wide electrode set for each region except the frontal and central beta claim, which has one definition by electrode name.
- **Smaller points, each with readings in its own claim:**
  - which errors count in the total
  - how "no obvious peaks" was judged
  - the lowest EEG frequency tested (0.977 or 1.95 Hz)
  - how the 3 s pupil peak is read
  - the post hoc correction
  - whether the star at FCz in Figure 11, supplement 1A, is for a corrected p

For claims of absence, one reading is fixed as the paper's test and the others are shown as variants, as the protocol asks.

**Conflicts recorded in the file**
- The code's table for the offset-adjusted CNV ANOVA holds the simple RT residuals under the go/no-go label. That may affect the printed F(1, 72) = 14.3.
- The all-channel slow-power script takes the second simple RT run and the first go/no-go run, against its own comment.
- Some printed degrees of freedom do not fit the stated samples.

**Missing from the paper as supplied**
- There was no PDF and no figure images. The electrodes marked in the scalp maps, the r and p values printed in Figure 7, and which star belongs to which panel of Figure 5B could not be read.
- The affected claims say so and are judged on direction, significance and region. No claim had to be dropped for this.
- The ANOVAs and Mann-Whitney tests were run in SPSS and have no code.
