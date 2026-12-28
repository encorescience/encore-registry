The round-2 revision is finished, but I did not run `python tools/entry.py all`. Each notebook did get a clean run from the raw EEG, and the entry check gives 0 errors.

## Outcomes
No outcome changed and none is proposed for change. The verifier agreed with all 46: 18 reproduced, 12 partially reproduced, 6 not reproduced and 10 blocked.

## Why the numbers disagreed
The mismatch on the GMM and DBSCAN searches comes from the processor. My run gives the original numbers again, while the copy the verifier read appears to have run on another kind of processor.

| Result | This run | Verifier's copy |
|---|---|---|
| Best GMM score, three components | -2.60 | -3.49 |
| DBSCAN score on UMAP | 0.435 | 0.410 |
| DBSCAN stability | 0.998 | 0.995 |
| Refits won by three GMM components (by the mean) | 4 of 4 | 1 of 4 |

I therefore kept the measured values and added the verifier's copy's values beside them, instead of replacing them as the report asked.

## Added or corrected
- **Processor check:** a new cell scores the best models again. On the same processor every value repeats. With code for another processor many change, including all 116 scores of the best three-component GMM. I added this as finding 22, about the paper.
- **GMM conclusion:** it now gives both cases plainly. One wrong range in the notes is corrected (-0.12 to -3.52).
- **UMAP version:** the notebook, summary and README now say that UMAP 0.6.1 gave clusters like the paper's in a trial not run in the notebook. The DBSCAN failures may therefore belong to the assumed version.
- **Data findings:** the notebook now prints the Hoehn and Yahr limit and compares the files with versions 1.0.0 and 1.0.1.
- **Wording:** I fixed the overstatements the verifier quoted, the round-1 run description, and the note on what `seed_sensitive` covers for MoCA.
- **Record:** round 2 is entered for all 46 claims. No finding is rated critical, so there was none to review.

## Not done
- **Single full run:** it takes about two hours, which is the limit on one command. I used `tools/entry.py run` on each notebook separately (61 and 58 minutes), so there is no valid clean-run stamp.
- **Text edited after the run:** I changed two text cells of the main notebook afterwards and copied them into the executed copy. All code cells are identical to what ran.
- **Run time:** the main notebook is one minute over the 60-minute target, so a full run needs `--max-minutes 80`.
- **Other UMAP versions:** still not run in the notebooks, because one environment holds one version.
- **Reader questions:** none, as the verifier found no misreading of the paper.

A new run on another processor may print different GMM and DBSCAN scores. The notebook text and the record say so.
