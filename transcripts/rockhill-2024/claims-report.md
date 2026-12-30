I wrote `claims/rockhill-2024.yaml` with 28 claims. The quote checker reports 0 problems.

**Text and code read**
- **Paper:** the version of record from PubMed Central (PMC11614211), including the Methods, legends and Discussion.
- **Supplement:** its one file is the response to reviewers. I used it for method details only, and no claim comes from it.
- **Code:** `github.com/alexrockhill/numbers` at commit `ccbf710`. The paper links it for the task, but it also holds the analysis scripts.

**Counts**
- All 28 claims have a quote and a criterion.
- One claim has statistics: the t-tests against chance, p < 0.001.
- Two claims have expected numbers: the significant contacts per format, and the 74 contacts significant for all four formats.

**Methods and code disagree**

The Methods are the main result and the code is a variant.

| Detail | Methods | Final code |
|---|---|---|
| Stimulus window | -1 to 1 s | -0.25 to 0.75 s |
| PCA components | 50 | 20 |

**Details the paper leaves open, with the readings named**
- **2 s inter-trial window:** either the 0.5 s before fixation, mirrored and repeated (best supported), or an unrepeated 2 s.
- **Totals (2,567 or 2,482 contacts):** match on counts or on fractions.
- **"All formats" accuracy:** each contact's lowest accuracy over the four formats, or all trials classified together.
- **Region values:** each atlas label by itself, or a whole area pooled.
- **Significant time-frequency points:** the code's 0.025 image threshold, the code's cluster test, or the Methods' one-sample test. The Methods do not say what that test's samples are.
- **Single claims:** the temporal-occipital junction, "both" superior temporal contacts, right against left parietal, whether high-frequency accuracy is meant per format, and which contacts form the fronto-parietal-temporal network.

**Rules I had to set**

The paper defines none of these, so the second reader should check them:
- "Highest" means ranked first, or the first two ranks when two areas are named. "Robust" means above the median region.
- "Similar" means within 10%.
- "In and around" the superior parietal lobule means that parcel or one bordering it.
- Lobe groupings and frequency band limits are standard ones. High-frequency broadband is 70 to 150 Hz, from the code.
- An "increase" means more than half of the significant points are positive.
- "Well represented" and the timing of the spoken beta change also have rules set in their criteria.

**Missing from the paper as supplied**
- There was no PDF, so I did not see the published figures. The names and accuracies of the best contacts, and the region colours, are not in the claims.
- The paper reports no tests between regions or frequency bands.
- It describes 200 trials at 40 per modality but reports four formats. The code has a fifth, written number words, which the paper does not mention.
