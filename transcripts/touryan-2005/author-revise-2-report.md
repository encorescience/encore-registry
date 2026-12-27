The round-2 revision is finished. No outcome changed and none is proposed, so no third round is needed. The 29 claims stay at 13 reproduced, 3 partially reproduced, 1 not reproduced and 12 blocked. `entry.py all` passes with 0 errors, and the conclusions I edited match the new numbers. Nothing is committed.

**Disagreement:** the verifier would still call `methods-spatiotemporal-same-profile` partially reproduced. I kept it as reproduced because the criterion has no partial rule and is met at the claim's own seed (0.913 against 0.9). The other four seeds fall below the limit, and the record says so.

## Corrected
- **fig8bc:** at 2 spikes/s, 9 settings have no suppressive eigenvector and 15 have two (the text said 8 and 16).
- **figs1:** "4 to 11 significant eigenvectors" is now limited to the claim's seed. The other seeds give 2 to 20.
- **fig3a-quadrature-phase:** the text now says the result depends on how components beyond the cutoff are scaled. With the unit scale, 5 of 16 readings leave the tolerance; with the main scale, none do. The seed that gives 82.8 and 82.9 is also stated.
- **fig8e:** the two interval readings are the same computation for the one failing cell, so they no longer count as two confirmations.
- **Spatiotemporal test seeds:** the code used 0 to 4 where the table said 0 to 4000. With that fixed, the other seeds give 0.828 to 0.858 (previously 0.828 to 0.843).
- **Smaller wording:** I also fixed the 0.200 that sits exactly on a tolerance limit, 0.947 written as 0.95, and the README's timing check.

## Added
- **Output for all five seeds:** the notebook now prints the counts with and without the fallback to all ranks, the contrast fits for all three kinds of bin, and how often exactly two eigenvectors are significant in the figs2 simulations.
- **Finding 11:** this asks whether two pairs of folders each hold one neuron. The correlations don't settle it. The verifier suggested leaving it unrated, but the entry check requires a severity for findings about the data, so I rated it `minor`.
- **Round 2 record:** every claim has the verifier's reason and my reply. No finding was rated critical, so there were none to review.

## Not done
- **No new reader question:** the verifier found no misreading of the paper. The fig8bc gap was already asked, and the rank window is a question for the paper's authors.
- **Still open:** the rank window was chosen after seeing the data, fig8e rests on one cell, and simple cells, the paper's own sample and Figures S1 and S2 are unavailable. All of this is disclosed.

The new notebook cell moves cells after number 14 up by one; the record notes this for the verifier's cell references.
