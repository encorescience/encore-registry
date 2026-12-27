I wrote `claims/hubner-2017.yaml` with 23 claims, and the checker reports 0 problems. Nothing is committed.

## Text read
- **Paper:** the version of record from Europe PMC (PMC5391120), in full. The article has no supplement.
- **Figures and equations:** the stored text drops the equations and all figures, including the mixing matrices and noise amplification factors (NAFs) printed in Figure 2. No PDF was supplied, so I read these from the publisher's open access copy. The file header says so.
- **Code:** the paper links no analysis code. I read the BBCI Toolbox it names (commit `2e6fe948`), which has no label-proportion code. I also read the Methods of Kindermans 2012, which the paper cites for the expectation-maximization (EM) decoder.
- **Dataset:** only the archive titles and descriptions of Zenodo 5831826 and 192684.

## Counts
- All 23 claims have quotes and criteria, 10 have expected values, and 1 has statistics (the homogeneity test, the only test the paper reports).
- 5 claims (the Figure 2 simulations) are `data: elsewhere`. They use the five-volunteer data in Zenodo 192684; 5831826 describes only the online study.

## Details the paper leaves open, with the readings named

| Detail | Readings |
|---|---|
| Filter attenuation and direction | 20 dB forward (best supported); 50 dB forward; 20 dB both ways |
| Online decoding of a character | classifier includes that character's own epochs (best supported); or only earlier ones |
| Homogeneity t-test | paired or two-sample; 29 or 31 channels |
| Epochs per sequence in the simulations | equal numbers; or sizes that use all epochs where possible |
| Figure 5C | which of the three sentences; supervised mean from that sentence or from all three |
| Figure 7 "training set" | epochs so far; or the whole sentence |
| EM features | the 174 features, with or without a bias term; several random seeds |
| Optical marker gain of "0.5%" | percentage points; or relative |

"Around 7 characters" is settled: counting the squares in Figure 6A gives 90.2% when the first 7 are left out.

## For the second reader to check
- **Limits I set:** where the paper judges by eye or gives no number ("almost flawlessly", "almost perfect", "worked well"), the limits are mine and are marked as the registry's. Several were set from the figures.
- **AUC tolerance:** I used 10% of the distance from the 50% chance level, not 10% of the value, with the reason stated.
- **Sign error in the article's XML:** it prints -3.37 for the first coefficient of the target mean. The typeset equation and the matrix inverse both give +3.37, which the file uses.

## What some claims need
- **Optical marker claim:** needs the presentation software's markers as well as the optical ones.
- **LLP claims:** need each epoch's sequence and highlighted symbols. The description of 192684 lists a `sequence.mat` for this; that of 5831826 does not mention one.
