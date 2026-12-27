**Checker:** `claims/maffei-2020.yaml: 42 claims, 42 quotes, 42 statistical values, 0 problems`, run again after my edits.

**Ready:** yes. I recorded `ready: true` under `checks`. No claim ids or expected values changed. Every main finding has a claim, and all claims come from this paper.

**Changes, by claim**
- **`fig1a-rendering-above-chance`, `fig1a-language-above-chance`:** the Methods divide correct responses by a fixed 80 trials, so a missed trial counts as not correct. The file had left missed trials out. That is now only a variant.
- **`fig1a-language-above-chance`:** I also filled a gap. If all conditions pass but the pooled proportion is out of tolerance, the claim is partially reproduced.
- **`motion-energy-similar`:** the criterion now says that t(78) counts each clip once, not in both rendering modes.
- **`fig5a-pmvs-pmd-late-italian`:** bins 10 to 12 are now reported, because the paper says "only in late bins". They do not decide the outcome.
- **`table1-rendering-left-fgb`:** I removed a mention of a "further peak", since Table 1 lists only one.
- **`fig4h-lingual-deactivation`:** the statement now includes the second similar pair, Arabic Backward and Italian Forward.
- **`fig5b-pmvi-italian-forward`:** the quote now contains bins 8 and 9. The criterion also reports Forward against Backward there, and any other bin where Italian Forward is significantly highest.
- **Header:** I added the clip spacing, the null events and three inconsistencies in the paper:
  - The follow-up d' for Backward clips gives t = 6.4, but the paper prints t > 7.02.
  - The follow-up c for Backward clips gives t = 3.5, but the paper prints 2.95.
  - t(19) = 3.25 gives p = 0.004, but the paper prints p < 0.002.

**Still open**
- **Hit and false alarm rates:** the Methods divide these by 80, which cannot give the negative bias reported. Using 40 clips is an inference, and the header says so.
- **Methods the paper leaves unstated:** the form of the post-hoc t-tests, bin numbering, small-volume correction level, ROI cluster extent, non-sphericity settings and rates of 0 or 1. The file lists the readings for each.
- **PMvi interaction:** the text cites Table 1 for it, but the table has no such row. Both readings of the test are kept.
- **The file's own choices:** the atlases for Fig 2, the measures of similar time courses and de-activation, the 8 mm peak search and the thresholds for a partial outcome.
- **Figures:** no PDF was supplied, so I checked panel letters and marked bins only against the text and legends.
- **Dataset record:** the paper cites Zenodo 3881470, but the registry lists 4575702. I did not check whether they hold the same files.
