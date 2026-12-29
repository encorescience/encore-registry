The round 2 revision of `curic-2024-01` is finished. The final run passed in 3081 s (51 minutes) and the entry check gives 0 errors. The results the verifier reviewed came out the same in this run. Nothing is committed or pushed.

## Outcomes
No outcome changed and none is proposed, so there is nothing for a third round to review. Of the paper's 51 claims, 20 are reproduced, 17 partially reproduced, 9 not reproduced and 5 blocked, and both link claims hold. The verifier agreed with all 53 outcomes, two of them on condition:

- **`fig2d-lowdose-ks-distance`:** the condition is still open. The verifier wants a reader to add the size range 0.0005 to 1 to method M5 of the claims file. I added that question to `questions/curic-2024.yaml`. Without that range the claim is partially reproduced at most, and the notes now say so.
- **`heart-rate-differs-by-dose`:** the notes now make the three statements the verifier asked for. I also ran the missing wavelet method.
  - Neither of the paper's two methods finds the heartbeat on the deconvolved traces (r = 0.47 and 0.02 with the published rates).
  - By peak detection the claim would not be reproduced; by the wavelet it would be partially reproduced at most.
  - I kept the outcome because my own estimate is the only one that follows the published rates (r = 0.93).

## Corrected
All twelve unsupported statements are fixed. These bear on a conclusion:

- **`fig1d-space-shuffle`:** my argument from the paper's Source Data was wrong and is gone. The outcome now rests on the avalanche counts and shapes in the tail.
- **`fig4-isoflurane-maps`:** the partial outcome depends on how the maps are weighted. With the weighting in the Figure 4 legend, no part of the claim holds.
- **`fig3b-surgical-pcf`:** two isoflurane recordings needed the pseudo-inverse, not one. A new output shows that the ketamine decrease comes only from the two ketamine recordings that also needed it.

I also corrected three of my round 1 responses in the record, each marked as corrected.

## Added
- Tables or checks for the map weightings, missing pixels, error-bar ratios, and heart rates within conditions and between doses.
- Retries when reading small files, after Zenodo returned a 504 that stopped my first full run.

No finding is rated critical, so round 2 records none under `findings`.

## Not done
- **Reader questions:** the new M5 question and the earlier one on the claims file header are unanswered.
- **Still unexplained:** how the paper computed its partial correlations, its KS distances for quiet wakefulness, and the mismatch with the authors' avalanche list for the sample recording.
- **Not mine:** `tools/build_site.py` and `tools/site_assets/list.js` were already modified when I started, and I left them alone. Check them before the workflow commits.
