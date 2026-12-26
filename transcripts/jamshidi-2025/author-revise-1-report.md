# Round 1 revision of `jamshidi-2025-01`

**No outcome changed.** Eight claims are still not reproduced and eight are blocked, as the verifier would have them. The entry re-ran cleanly in 39, 32 and 41 minutes for its three notebooks, and its checks pass. The round is recorded under `verifications`. No finding is rated critical, and there are no questions for a reader.

## A mistake I found
The record and conclusions quoted out-of-sample numbers from an earlier run on a different processor. For example, they gave 55.1% where the verifier's copy has 53.9%. In narrow low bands, rounding can change which settings win the search. I corrected the numbers and made the helper compile for one fixed processor type. The corrected values match the verifier's copy.

## Reply to each problem
1. **Wide search grid:** this is now in a new notebook, `wide_grid.ipynb`.
   - Groups drawn without regard to the label also have their lowest channel at 81.8%, so a pass there could not have been told from chance.
   - On 821 exactly filtered bands and 16 channels, the shortcut and exact filtering give the same lowest channel (77.3%).
2. **PO4:** without it, out-of-sample accuracy is 49.4% with searched settings and 48.7% with the reported ones.
3. **"Own mean" rows:** the notebook now explains why they repeat the "group mean" rows, and says the 24 readings amount to 12. The largest index change was 0.03, more than in the verifier's simulation.
4. **Rounding:** there is now a table by band and order. Searching only bands that end at 10 Hz or above gives 49.8%.
5. **FC5 with own means:** the conclusion now says that those runs use four channels.
6. **Ties:** the spread over tied settings is now shown for FCz, P5 and the out-of-sample AUC.
7. **Filter reading:** a filter of order 6 in all, and forwards-only filtering, bring no checked claim closer.
8. **Recording date and length:** now listed in the summary as a difference that could only have helped the classifier.
9. **"Nobody left out":** now stated as not the paper's method and not counted.

## Not done
- **Exact filtering of the whole wide grid:** it would take over three hours for all channels. The 821 bands miss some channels' best bands, so the exact lowest channel on that grid is still unknown. The record says so.
- **Choosing the five channels again on each training set:** this optional variant was not run.

The untracked `scripts` and dotfiles at the repository root are not part of this work and should not be committed. The new file `entries/jamshidi-2025/wide_grid.ipynb` should be.
