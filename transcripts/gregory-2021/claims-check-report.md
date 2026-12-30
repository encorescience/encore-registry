`claims/gregory-2021.yaml` is ready for an attempt: I corrected it and added a `checks` entry with `ready: true`.

**Checker result**
- Main text plus text extracted from the supplement: `30 claims, 30 quotes, 33 statistical values, 0 problems`.
- Main text alone, as you specified it: the same counts with 19 problems. All 19 are in the seven claims quoted from the supplement docx.

The means, statistics and p-values match the paper. Each main finding has a claim, and every claim comes from this paper.

**Changes, by claim**
- **`supp-adan-laterality-reversed` and shared method P1:** I removed the "avatar's own side" reading of cue direction. The supplement defines the component by the cued location. With both readings allowed, an effect of either sign would have passed. The opposite sign now counts as not reproduced.
- **Seven absence claims** (four `fig2` accuracy claims, both reaction time claims, `supp-exp2-no-cue-type-or-interaction`): finding no effect but with a mean outside tolerance had no outcome. It is now partially reproduced.
- **`supp-location-rt-no-effects`:** I removed the statement that the printed means favour the mean over the median, which the paper does not support.
- **`fig2c-exp2-better-valid`:** the statement now says the effect holds for both cues, and the criterion checks the direction for each.
- **`fig3-encoding-theta-up-alpha-down`:** the paper gives a time only for theta. I reworded the statement and named the alpha window as a choice.
- **`encoding-theta-topography`:** "confined to" overstated the paper's "appear to be located over". The posterior electrode list is now named as a stand-in for "occipital".
- **`cue-shift-alpha-no-difference`:** the source now gives the figure the text cites.
- **Opening comment:** it now says the preregistration planned one-tailed t-tests while the printed values are two-sided. It also notes that some EEG data were expected to be unusable, and lists two more inconsistencies in the paper.
- **Line wrapping:** some long lines were rewrapped with no change of content.

**Still open**
- **Analysis scripts:** they sit inside the dataset, so neither reader has read them. They may settle the open EEG details.
- **Cluster test:** the two-tailed correction, electrode neighbours, minimum neighbours and handling of CPz are not given. The results at P = 0.044 and P = 0.046 could turn on them.
- **EEG participants:** the paper does not say which two of the 49 were left out.
- **Reaction times:** it is not stated whether each participant's value is a mean or a median.
- **ADAN means:** they are printed without a spread or unit, so the default 10% tolerance is narrow.
- **Avatar ratings:** the test behind P < 0.001 is not named.
- **Images not checked:** the main figures were not supplied, and I did not view Supplementary Figures 3, 6 and 8.
