I wrote `claims/cavanagh-2019.yaml`. It has 49 claims, and the quote checker reports 0 problems. Nothing was committed.

## Text and code read
- **Paper:** the PubMed Central full text (PMC6515849) with Methods, Table 1 and legends. It cites no supplement.
- **Code:** the scripts in PRED+CT accession d006, which the paper names, including the model files and stimulus codes. The folder has no version or commit, so the file dates are recorded.
- **Not opened:** the d006 data folder, the spreadsheets and sLORETA text files that hold subjects' values, and all OpenNeuro files. I read only the dataset's title and README.

## Counts
| Item | Claims |
|---|---|
| Quote | 48 (the other is marked `inferred`, from Table 1) |
| Statistics | 25 (36 tests) |
| Expected values | 17 |
| Criterion | 49 |
| sLORETA claims needing an outside head model (`with_inputs`) | 4 |

## Details left open, with the readings named
- **Depression score:** subscales as item means (the code's plot range supports this) or as sums.
- **Reaction time:** mean or median, over all answered trials or only better choices. The text and code also give the Go/NoGo difference opposite signs, so the direction is judged instead.
- **Unanswered test trials:** left out or counted as wrong.
- **Blink components:** the authors' hand-made list, or the candidates their script proposes.
- **sLORETA maps:** a corrected threshold or the peak voxels; also which five 50 ms windows were used.
- **Descriptive findings with no stated measure:**
  - Two readings each: theta/delta character (4A and 4B), extent of the PE-coupling bars (3C and 3D), size of the quartile difference (5C and 5D), and the later window for the topography shift (5E).
  - The position measure for the 5E shift is my assumption, as is reading "similar" power coupling as the same sign.

## Where the Methods and code disagree
The Methods are followed and the code is a variant for the ERP baseline and the time-frequency region edges. For bad channels, the criterion follows the code, which interpolates only those FASTER flags.

The code settles the Sobel test, which has an unusual form, and Meng's test, which is one-tailed. The usual Sobel form and the two-tailed p are variants.

## Missing from the paper
- **Values:** no rho is given for Figures 4C and 4D, so their signs come from the Discussion. With no PDF available, values printed only inside figures are absent.
- **Behavioural scores:** the script that computed the accuracies and reaction times is not in the code folder.
