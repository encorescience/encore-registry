# Report: `rockhill-2024`, attempt 01

The attempt is finished: 28 claims tested and none blocked. 14 were reproduced, 4 partially reproduced and 10 not reproduced. The entry is locked, checked with 0 errors, run once in full, and the handover is built. Nothing was committed or pushed, and I did not verify my own work.

The main result for data users is that **the event times in the dataset do not match the recordings**. I corrected them before the analysis.

## 1. Outcomes

A = rests on an assumption, because the possible readings of the paper disagree. S = changes with the random seed.

| Claim | Outcome | Key numbers |
|---|---|---|
| `fig3-significant-contact-counts` | not reproduced | Arabic 14.4%, beeps 11.3%, spoken 33.0%, dots 8.8% (paper 14.0, 30.4, 37.5, 13.3) |
| `fig3-accuracy-above-chance` | reproduced | means 0.547 to 0.643 |
| `results-all-four-formats-74` | not reproduced (A) | 21 against 74; 69 under the other inter-trial window |
| `fig4a-left-parietal-lingual-highest` | not reproduced (A) | 0 of 6 left lingual contacts |
| `fig4a-parietal-bilateral-left-inferior` | not reproduced (A, S) | 7 left, 0 right |
| `fig4b-top-three-contacts` | not reproduced | all in sub-83 |
| `fig4-frontoparietotemporal-network` | reproduced | 95% of 21 contacts |
| `fig5a-beeps-temporal-parietal` | reproduced (S) | right parietal value rests on 3 contacts |
| `fig5a-6a-left-putamen-best-subcortical` | not reproduced (A) | beeps 0 of 13; third for spoken |
| `fig6a-putamen-similar-to-superior-temporal` | not reproduced | 0.719 against 0.910 and 0.897 |
| `fig5b-beeps-top-three-contacts` | not reproduced | all under left Heschl's gyrus |
| `fig5b-beeps-spectral-features` | partially reproduced (A, S) | holds in one contact |
| `fig6a-spoken-superior-temporal-best` | partially reproduced | four labels rank higher |
| `fig6b-spoken-top-three-contacts` | reproduced | only through ties: 455 of 3,276 choices |
| `fig6b-spoken-spectral-features` | reproduced (A) | high-frequency increases in all 22 tied contacts |
| `fig7a-arabic-regions` | reproduced (A) | 0.754 to 0.899, median 0.732 |
| `fig7b-arabic-top-three-contacts` | not reproduced (S) | lateral occipital, supramarginal, fusiform |
| `fig7b-arabic-spectral-features` | reproduced (A, S) | partial in the other four seeds |
| `fig8a-dots-left-parietal-best` | partially reproduced (A) | 0.852, fifth label; first among lobes |
| `fig8a-dots-frontal-robust` | reproduced (A) | 0.798 and 0.750, median 0.725 |
| `fig8a-dots-right-parietal-lower` | reproduced (A) | 0.572 against 0.575 over all contacts, negligible |
| `fig8b-dots-top-three-contacts` | partially reproduced (A) | left side only |
| `fig8b-dots-spectral-features` | reproduced (A) | alpha and beta decrease, high frequencies increase |
| `fig9-theta-to-beta-well-represented` | reproduced (A) | all four formats |
| `fig9-auditory-high-frequency-increases` | reproduced (A) | at most 2 contacts at any point for beeps |
| `fig9-theta-beta-direction` | not reproduced | spoken beta goes the opposite way |
| `fig9-high-frequency-highest-accuracy` | reproduced (A) | 0.920 against at most 0.815 |
| `fig9-below-30hz-above-chance` | reproduced | the test could hardly fail |

## 2. Dataset, assumptions and questions

**Dataset problems**
- **Critical:** event times are 10 to 488 s off the recording's clock in 11 of the 12 readable participants. With the times as filed, only 1.1% to 4.4% of contacts are significant.
- **Critical:** in seven participants the "fixation" event is really the stimulus, so all their events are 1.1 s late.
- **Critical:** in sub-84, events and behaviour rows are one trial out of step.
- **Major:** the sub-80 recording holds 99 of its 1,141 s, so I analysed 12 participants and 2,403 of 2,567 contacts.
- **Minor:**
  - Some units and one sample column are wrong, and the photodiode channel is not named.
  - Two formats are undocumented.
  - There is no timing jitter, and there are 20 to 39 trials per format where the paper has 40.

**Main assumptions**
- The inter-trial window is 0.5 s mirrored to 2 s.
- An area's value is that of its best label.
- "All formats" means the lowest of a contact's four accuracies.
- A significant point comes from the one-sample cluster test.
- The parietal lobe excludes postcentral cortex.

**Questions for the paper's authors**
- How was the inter-trial window built?
- Is time zero for sounds their start or their end?
- Were the deposited event times the ones used in the analysis?
- What do the "all formats" maps show, how is an area's value taken, and which test marks a significant point?

The record also notes that the final code differs from the Methods, and that the paper gives both 2,482 and 2,567 contacts.

**Question for a reader (one):** should sound onset be time zero for the auditory formats? With onset, three of the four Figure 3 counts match, that claim becomes partially reproduced, and the left putamen ranks first among subcortical areas for both sounds.

## 3. Protocol points

1. **Correcting wrong event times:** the protocol says to trust the data, but not whether a correction this large is a deviation. I recorded it as a deviation and a finding, and show the result with times as filed.
2. **Outcomes reached only through ties:** there is no general rule. I followed the claims file (any choice counts) and report how many choices agree.
3. **Seeds for a computation shared by many claims:** seeds are defined per claim. I used the Figure 3 claim's seed for classification and one Figure 9 claim's seed for the cluster tests.
4. **Five seeds for every reading:** this does not fit in 60 minutes. The alternative inter-trial window and the pooled-formats reading were run under the first seed only.
5. **Two forms of one reading:** the claims file gives two forms of the pooled-area reading for `fig8a-dots-left-parietal-best`, and they disagree. I ran both and marked the outcome as assumed.
6. **Finding cells that "load only what they need":** showing a clock error means streaming a whole recording. Those cells show two participants, and the `sanity` cell covers all.
7. **Tests that can hardly fail:** the protocol does not cover claims true by construction, such as `fig9-below-30hz-above-chance`. I kept the outcome and said so in the notes.

## 4. Runtime and failures

- The full run took 48.4 minutes (limit 60) and passed the first time. Peak memory was about 3.8 GB in development.
- sub-80 could not be analysed. No other participant failed.
- My comparison of the cluster tests with MNE's is weak: they agreed on one contact, but neither found a cluster there.
- After the run I corrected wording in the attempt record only. The entry is unchanged since the run.

The record is `attempts/rockhill-2024-01.yaml`, the reader question is in `questions/rockhill-2024.yaml`, and the verifier's files are in `executed/rockhill-2024/handover/`.
