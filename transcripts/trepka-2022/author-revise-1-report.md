The round-1 revision of `trepka-2022-01` is finished, and no outcome changed. The verifier agreed with all 43: 21 reproduced, 4 partially reproduced, 3 not reproduced and 15 blocked. The entry re-ran from a clean environment in 19 minutes, its check gives 0 errors, and the claim results are the same as before. Nothing is committed.

## Outcomes that are not stable
I redrew the random direction of each pair 200 times with the run 0 clusters (the claim's own seed) held fixed:

| Claim | Recorded outcome | Reproduced / partial / not, of 200 |
|---|---|---|
| table1-layer-effect-beyond-distance | not reproduced | 144 / 47 / 9 |
| table1-distance-effect | reproduced | 63 / 136 / 1 |
| fig7b-forward-into-layer23 | partially reproduced | 183 / 17 / 0 |
| fig5c-within-vs-between-layers | not reproduced | 1 / 34 / 165 |
| class-sizes | not reproduced | 0 / 0 / 200 |
| fig5d-simple-leads-complex, fig6b-sharp-within-input-layers | partially reproduced | 0 / 200 / 0 each |

- **Top three rows:** these turn on the direction draw. I kept their outcomes because the protocol lets the claim's own seed decide. The Table 1 layer effect is therefore only weak evidence against that claim.
- **Other four claims:** these shortfalls come from the clusters.
- **Authors' stored clusters:** each of these claims is reproduced in at least 191 of 200 draws.

## Added
- **Direction draws:** the table above, also run for the other four clusterings and the authors' stored clusters.
- **t-SNE quality:** the final divergence is 3.072 to 3.078 for the five runs and 3.150 for the authors' stored embedding. Run 0 is not a poorer optimum.
- **First t-SNE version:** its silhouette is highest at six clusters, as the notebook had said.
- **Dataset README:** its data-format section is now printed in the notebook.

## Corrected
- **Shortfalls:** the seven outcomes that fall short are now put down to the substitute t-SNE and the random steps, and described as no evidence against the paper. The matching finding in the record is reworded.
- **0.1 imbalance limit:** the notebook no longer says when it was set, and calls it my own assumption.
- **Figure 5c partial rule:** its ambiguity is recorded as a deviation. Read as p-values alone, run 0 would be partial.
- **Double-counted spikes:** the counts are no longer called bounds on the paper's number, and one changed from 681 to 687.
- **Smaller points:** I corrected the text on lag 432 in session 4, the -0.378 against -0.37 coefficient, and what the Figure 6c test can show.

## Not done
- **First t-SNE version on every seed:** the notebook runs it for the claim's seed only, to save about 10 minutes per run. An earlier full run today with four seeds also peaked at six each time.
- **MATLAB's own t-SNE:** it cannot be run here, so whether it varies as much with its start is untested.
- **Figure-only values:** I had only the paper's text, so values read from figure panels were not checked.
- **Reader questions:** none added, as the verifier found no misreading of the paper.
