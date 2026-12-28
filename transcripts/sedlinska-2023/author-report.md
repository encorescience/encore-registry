I tested 17 claims: 13 reproduced, 1 partially reproduced, 1 not reproduced, and 1 blocked. The entry check passes with 0 errors and the handover is built. One caveat: I added the conclusion text to both notebooks after the full run, and patched the same text into the executed copies. Code and outputs are unchanged, but the next `run` of the entry will be a real one.

## 1. Outcomes

| claim | outcome |
|---|---|
| sample-exclusions | reproduced |
| blinding | blocked, `data_missing` |
| success-ratings-block | reproduced |
| control-ratings-block | reproduced |
| ppi-stimulation-block2 | reproduced |
| ppi-index-effects | reproduced |
| ppi-pre-post | reproduced |
| accuracy-congruence-stimulation | reproduced |
| accuracy-no-transfer | reproduced |
| accuracy-valence-stimulation | reproduced (Go-to-Win d 0.824 is outside its tolerance, but the criterion's rule holds) |
| accuracy-other-effects | reproduced |
| eeg-theta-null | reproduced, assumed |
| model-pi | not reproduced, assumed |
| model-go-bias | partially reproduced, assumed |
| model-learning-rate | reproduced, assumed (holds only under the reading where the reward includes the go-cost) |
| model-temperature | reproduced, assumed |
| pi-theta-mixed-model | reproduced, assumed |

## 2. The dataset, assumptions and questions

**Version.** Every file is at version 1, and every file read matched its SHA-256. The raw task files give the deposited accuracy and RBI/PBS tables exactly. The ratings and PPI ANOVAs match the paper to three decimals, and the PPI sums of squares show the paper used Greenhouse-Geisser.

**Model equations.** The equations lost from the flattened published text are in the authors' manuscript, which is deposited in the project. I used them for the model.

**Problems in the data (all rated minor):**
- The blinding guesses are not deposited.
- Every EDF file is 942 s long, while the `.easy` recordings vary in length; the README calls the two formats identical.
- Participant 1 has EDF files only, no `.easy`.
- The EEG README says participant 27 was removed, but 27's EEG files are deposited.
- Three block 3 recordings hold 152 to 155 of the 160 cue markers.
- The task files' columns have wrong names; the README documents this.

**Problems in the paper:**
- The paper's MC values imply that pi fell in the active group from block 1 to 3. The deposited per-participant pi, Supplementary Table 5 and the text all say it rose.
- The Methods say the wavelets used "linear-spaced" frequency steps, but the central frequencies they name are logarithmic steps.

**Assumptions:**
- **Model hierarchy:** participant intercepts only. The deposited pi changes by nearly the same amount in every participant of a group.
- **Transform for pi and alpha:** the normal CDF (probit). On this scale the deposited sham change equals the paper's block 3 MC exactly; the logistic transform was run as well.
- **Fitting:** numpyro's NUTS sampler in place of Stan.
- **EEG pipeline:** filter, epoch length, artifact rejection and channel pooling are my choices; the paper does not give them.
- **Mixed model:** effect coding, because it reproduces Supplementary Table 5's estimates.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- Were the accuracy d values computed with two or three values per participant? The paper's printed d values come out exactly only that way.
- Can the Stan code be published, and does the reward in the updates include the go-cost?
- Which EEG pipeline produced the deposited theta? My recomputed theta correlates only 0.40 to 0.55 with it.

**Questions to a reader:** none.

## 3. Where the protocol was unclear or did not fit

1. **Seed sensitivity for expensive fits.** Each model fit takes about 6.6 minutes, so I ran the five seeds for the main reading only, and said so in the record.
2. **Data evidence for an open method detail.** The protocol does not say whether the deposited per-participant outputs can settle a choice the paper leaves open. I used them to pick the hierarchy, the transform and the coding, and marked those outcomes as assumed.
3. **Tolerance and criterion disagree.** For accuracy-valence-stimulation the criterion's rule passes while one expected value is outside its tolerance. I followed the criterion and noted the miss.
4. **Raw data against deposited intermediate values.** For eeg-theta-null I tested on theta recomputed from the raw EEG, and ran the paper's own deposited values as a variant. The protocol does not say which should decide.
5. **Writing conclusions without a second full run.** There is no rule for adding conclusions when the run takes about 50 minutes. I patched the markdown into the executed copies, as described at the top.

## 4. Runtime and failures

- `behaviour_eeg.ipynb` ran in 258 s and `model.ipynb` in 2812 s (about 47 minutes); peak memory was 1.5 GB.
- One development command, a batch of eight model fits, hung and was killed at the 60-minute timeout. That cost an hour.
- I did not run the model reading with participant-by-block deviations: early in warm-up it took about ten times as many sampler steps per iteration as the main reading, which would have gone past the notebook time limit.
- Nothing else failed.

The entry is in `entries/sedlinska-2023/`, with the record at `attempts/sedlinska-2023-01.yaml`.
