The reproduction attempt for Meijer et al. (2020) on EBRAINS HT6M-VF is finished and handed over for verification; nothing is committed or pushed. All 52 claims were tested and none is blocked: 27 reproduced, 13 partially reproduced and 12 not reproduced. 32 outcomes rest on an assumption about a method the paper leaves open, and 7 change with the random seed.

The final clean-environment run and `entry.py check` pass. The files are `entries/meijer-2020/`, `attempts/meijer-2020-01.yaml` and `executed/meijer-2020/handover/`.

## 1. Outcomes

"A" means the outcome rests on an assumption, and "S" means it is not the same under all five seeds.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig1e-multisensory-detection-benefit | reproduced | +16.6 points (paper 16.8) |
| false-alarm-and-lapse-rates | not reproduced | false alarms 19.8% within tolerance, three lapse rates too high |
| figs1a-lapse-rates-similar | reproduced | p = 0.22 |
| perceptual-thresholds | partial, A | 1.88% and 73.2 dB (paper 1.3%, 72.9 dB) |
| fig1g-sound-lowers-visual-threshold | partial, A | threshold p = 0.008, slope p = 0.059 |
| fig1i-light-lowers-auditory-threshold | partial, A | threshold p = 0.014, slope p = 0.062 |
| figs1b-reaction-times | not reproduced | intensity p = 0.15, V against AV p = 0.087 |
| fig1m-responsive-fraction | reproduced | V1 26.3%, AL 31.8% |
| fig1m-no-area-difference | reproduced | p = 0.47 |
| responsive-fraction-per-condition | partial, A | sound differs (1.1% against 0%) |
| auditory-responsive-neurons | not reproduced, A | 6 V1 neurons, 0 in AL |
| figs1h-stable-preferred-direction | not reproduced, A | 46.8% of pairs; trial noise alone limits it to about 48% |
| fig2a-al-stronger-low-contrast | partial | direction holds, p = 0.74 |
| fig2b-v1-stronger-high-contrast | partial | direction holds, p = 0.78 |
| fig2e-al-lower-neurometric-threshold | reproduced, A | 5.6% against 13.0%, p = 0.004 |
| hit-rate-same-v1-and-al-sessions | reproduced | 0.696 and 0.685 |
| figs2hi-audiovisual-sensitivity | not reproduced, A | all three directions hold, none at p < 0.05 |
| fig2f-decoder-beats-single-neurons | reproduced | p = 0.001 |
| decoder-al-lower-threshold-than-v1 | partial, A | p = 0.41 |
| fig2i-no-audiovisual-shift-in-decoders | reproduced | too few mice for the test to detect a shift |
| fig2i-audiovisual-shift-in-behavior | reproduced, A | 6 of 6 mice, p = 0.031 |
| fig2i-v1-thresholds-above-behavior | reproduced, A | fragile, holds in 10 of 112 readings |
| figs2jm-decoding-worse-in-misses | reproduced | 4 of 4 cases |
| figs2g-sound-not-decoded | reproduced | rise of +16 and -1 points, behaviour +54 |
| fig3c-model-weak-input | reproduced | AL 0.199, V1 0.146 |
| fig3d-model-strong-input | reproduced | V1 0.320, AL 0.273 |
| fig4e-separate-modulated-populations | not reproduced, A, S | overlap 0.10%, below chance |
| fig4h-modulation-same-in-v1-and-al | reproduced, A | p = 0.75 and 0.72 |
| fig4h-modulation-weaker-at-low-contrast | reproduced, A | p = 1.2e-16, partly a trial-count effect |
| fig4f-modulation-varies-with-contrast | reproduced, A | p = 0.003 and 0.001 |
| fig4f-populations-modulated-at-own-contrast | partial, A | 2 of 3 bins |
| figs3f-v1-populations-modulated-at-own-contrast | partial, A, S | 0 to 2% bin fails |
| fig4g-al-stimulus-type-decoding | not reproduced | 55.4% and 53.0% correct |
| figs3g-v1-stimulus-type-decoding | not reproduced | 57.6% and 51.9% correct |
| fig5a-visual-hit-miss-similar | reproduced, A | p = 0.81 |
| fig5b-audiovisual-hit-miss-stronger-in-al | partial, A | p = 0.066 |
| fig5e-hit-neuron-count | partial, A | V1 36.2%, AL 35.8% |
| fig5e-more-audiovisual-hit-neurons-in-al | partial, A | 24% against 43% |
| fig5e-more-both-hit-neurons-in-al | not reproduced, A, S | 22% against 33% |
| fig5e-fewer-visual-hit-neurons-in-al | reproduced, A, S | 56% against 25% |
| fig5f-visual-reportability-stronger-in-v1 | reproduced, A, S | corrected p = 0.010 |
| fig5f-audiovisual-reportability-stronger-in-al | reproduced, A | corrected p = 0.020 |
| fig5f-al-audiovisual-above-visual | not reproduced, A, S | p = 0.12 |
| figs5ad-driven-by-enhanced-neurons | not reproduced, A, S | pattern holds at neither contrast |
| fig5g-av-v-ratio-larger-in-al | reproduced, A | p = 0.009 |
| fig5h-visual-decoding-better-in-v1 | reproduced, A | 14 of 14 frames before onset, 15 of 27 during |
| fig5h-audiovisual-decoding-shifts-to-al | reproduced, A | shift to AL from 0.40 s |
| fig5h-al-better-after-offset | reproduced | all frames |
| figs5eh-decoding-robust | reproduced, A | 6 of 6 decoder and score pairs |
| figs4bd-pupil-same-across-modalities | reproduced | p = 0.13 to 0.95 |
| figs4eg-pupil-hits-and-misses | partial | auditory difference absent, p = 0.22 |
| figs4hk-results-hold-in-300-ms | not reproduced, A | 3 of 8 results hold |

Many neuron-level results rest on few animals: one mouse (sub5) supplies 28 of the 46 AL hit neurons. With recordings as observations, the areas do not differ in the Figure 5H decoding.

## 2. Dataset, assumptions and questions

**Problems in the dataset** (none critical)
- **Missing mice (major):** it holds 6 of the paper's 9 mice, with 5 of 8 V1 and 4 of 7 AL recordings.
- **No day markers (major):** nothing in the files marks where a session or recording day begins.
- **Undocumented fields (major):** seven fields have no description. Six look like the authors' own neuron selections.
- **Minor:**
  - The stored neuron selection does not match the paper's rule.
  - Sound levels and contrasts fall outside the stated ranges.
  - Two files have a different mix of trial types.
  - The sampling rate differs from the paper's in most files.
  - The example code reads CSV files that are not in the dataset.

**Assumptions and questions for the paper's authors** (each is also a finding in the record)
- **Modulation test:** are the shuffled d' values signed or absolute, and how is the index defined? I used absolute values. The paper's fractions look more like the signed form, which lets through about 9% false positives.
- **Hit neurons:** is the rule a bootstrap or a label shuffle, and at which percentile? I used the bootstrap.
- **Behavioural thresholds:** how is the threshold read off the fitted curve, and do blank, 100% and 90 dB trials enter? Without the 100% and 90 dB trials, both mean thresholds match the paper.
- **Decoder thresholds:** the same question, and is there one decoder per session or per mouse?
- **Responsive neurons:** how are the SD, preferred direction and days handled?
- **Figure 2:** all trials or hits only, and which fits were kept?
- **Figure 5A and 5B:** how were responses z-scored?
- **Figure 5H:** all neurons or responsive ones, within sessions or over joined days? The V1 lead before the stimulus disappears when decoding within days.
- **Figure S4H to S4K:** were neurons selected again in the 300 ms window?
- **Stable direction:** which population measure was used?

Recording days were inferred from the noise profile of the recording blocks. I asked a reader no questions, as I found no misreading in the claims file.

## 3. Protocol points

1. **Undocumented author flags in the dataset:** the protocol does not say whether they can settle a method. I showed them as variants only.
2. **"Reproduced under one reading" against "adopt one reading":** I applied the first to expected values and the second to tests.
3. **Combining readings:** crossing them gives up to 128 variants per claim. I ran most crossings and printed tallies.
4. **Incomplete readings:** some claims were too costly or too derivative for every reading. `figs5eh` and `figs4hk` name the ones left out.
5. **Criteria that need sessions when files mark none:** I inferred the days, called that an assumption, and excluded no session from the main results.
6. **Absence claims:** some criteria have no partial outcome, and small samples pass easily. I followed the criterion and stated the smallest possible p.
7. **Dependent claims when no reading matches fully (`fig5e-hit-neuron-count`):** I used the reading closest to the Results text.
8. **`seed_sensitive`:** it does not say whether a shift between "not" and "partial" counts. I counted it.
9. **Several inputs per outcome:** the record has no field for which reading gave `measured`. I put it in the notes.

## 4. Runtime and failures

- The main notebook takes about 5.5 minutes and the decoding and model notebook about 21.5.
- One development run of the decoder comparison hit a one-hour limit. I cut it to fewer frames and neuron groups for logistic regression and random forest, which is recorded as a deviation. The random forest was not repeated over the five seeds.
- The EBRAINS proxy returned a server error once, so the loader now retries.
