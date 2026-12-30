**Checker:** `claims/rockhill-2024.yaml: 28 claims, 28 quotes, 1 statistical values, 0 problems` (same result before and after my edits)

**Ready:** yes (`ready: true`). I recorded the check under `checks`, changed no claim ids, and did not commit. I checked against the full text, the response to reviewers, and the linked code with its history.

## Changes to the shared method notes (opening comment)
- **M2 (trial rejection):** the code never saves the bad-channel mark, so those contacts are still classified. Leaving them out is now a variant.
- **M4, M5 (windows):** I cited the authors' earlier code, which uses the -1 to 1 s window and repeats the inter-trial period four times. This supports the main readings.
- **M8 (regions):** leaving postcentral out of the parietal lobe rested on a sentence about Arabic numerals only. Including it is now a second reading for the other parietal claims.
- **M8, M9, M11:** each now names its best supported reading, which the rule for conflicting readings needs.
- **M9 (all formats):** the threshold for pooled trials is now stated.
- **M11 (significant points), the main correction:**
  - The file applied the Methods' one-sample cluster test to six fold images. No source says this, and six samples can never reach alpha 0.01.
  - I replaced it with the test in the authors' earlier code, run on trial-by-trial differences with the t threshold the Methods give.
  - I also corrected the description of the code's high-frequency band and left the voltage row out of band measures.

## Changes by claim
- **`fig3-significant-contact-counts`:** the total number of contacts is reported but does not decide the outcome.
- **`fig3-accuracy-above-chance`:** I removed a direction the legend does not state, and a reference to a figure the first reader had not seen.
- **`fig4a-left-parietal-lingual-highest`:** several left parietal regions may now lead, since the text says "regions".
- **`fig8a-dots-right-parietal-lower`:** I added the missing "not reproduced" outcome.
- **`fig9-theta-to-beta-well-represented`:** the voltage row is excluded from the comparison.

## Still open
- The abstract says the bilateral parietal lobes had the highest accuracy, but the Results name left parietal regions and the left lingual cortex. The protocol bars claims from the abstract, so this has no claim of its own. Both lobes' ranks are reported under `fig4a-parietal-bilateral-left-inferior`.
- The paper gives two contact totals, 2,482 and 2,567. The criteria allow for both.
- "Robust", "well represented", "highest" for multi-parcel areas, and the frequency bands are not defined in the paper. The rules used are labelled as the reader's own.
- The final code (20 components, -0.25 to 0.75 s, five formats) differs from the Methods (50 components, -1 to 1 s, four formats). Nothing says which produced the published figures.
- The published figures were not available, so anything only they show is unchecked.
