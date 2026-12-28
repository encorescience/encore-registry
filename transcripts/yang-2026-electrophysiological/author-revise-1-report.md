The round-1 revision is finished, and two outcomes changed: fig2a is now not reproduced and fig5d is now reproduced. The count is 13 reproduced, 6 partially reproduced and 2 not reproduced, with none blocked. The entry passes `python tools/entry.py all` (0 errors, about 17 minutes), and every conclusion and the record match the final outputs. Nothing is committed.

## What changed in the outcomes

The verifier's main point (B1) was right: the X4PS-only long-pulse reading conflicts with the paper's own line list. I ran the reading it suggested, X4PS plus C1LSCOARSE. It fails the cell count (1957 cells, paper 2270 ± 227), the line set and the variance, because only 87 files hold C1LSCOARSE.

The main long-pulse reading is now **all long square families**, an assumption used for every long-pulse claim, which also answers B3 (each claim picking its own reading). Four things support it:
- only this reading gives the paper's 9 long-pulse lines;
- only this reading gives long pulse and ramp clearly the greatest cell overlap, as the paper says (4423 shared cells against 2595);
- Methods 2 asks only for "a valid sustained current step";
- it matches the PC2 scale of Figure 2E (Pvalb median 1.77; with X4PS alone every line lies between -0.31 and 0.06).

X4PS alone and X4PS plus C1LSCOARSE are shown as variants throughout.

- **fig2a: reproduced → not reproduced.** PC1/PC2/PC1–5 are 22.4 / 20.1 / 70.1% against 39 / 15 / 76%. X4PS alone still matches, as a variant.
- **fig5d: partially reproduced → reproduced.** All six protocol pairs are above the shuffle null in every reading (largest p 0.037). Long pulse against brief gain fails only in the X4PS variant.
- **fig5a and fig5b stay reproduced**, now resting on the assumption. fig5a has r = 0.950, and Pvalb is now top on both axes. For fig5b, r is 0.949 in the main reading, above the paper's 0.707; it is within tolerance only with two PCs and without the command-binned features (I record 0.771).
- **Kept, with the disagreement recorded:**
  - fig2e: the verifier says reproduced (fragile), I keep partial. Its matching reading uses the two choices I did not adopt; under the adopted ones Sncg, not Vip, is lowest.
  - fig3a: the verifier says not reproduced, I keep partial. Two of three values hold, and PC2 misses its bound by 0.9 points or less.

## What I added or corrected
- **B4:** QC now rejects sweeps whose voltage leaves -150 to +100 mV. That removes 23 sweeps, 18 of which the old QC kept. A new cell lists the 20 highest long-pulse PC2 cells and the line means without outliers. In the X4PS variant, Slc32a1's high mean comes from 21 tail cells.
- **B5:** the fast-response window is now varied (+1, +2 and +5 ms), with the same outcomes for fig4a, fig4c and fig4e.
- **B7:** both files of the duplicated recording are left out of the analysis.
- **B9:** permutation p-values now read 1/1001 instead of 0.
- **B2:** the "all cells" variant is now labelled as added by me and deciding no outcome.
- **Outputs the verifier asked for:**
  - file counts for every long-step stimulus;
  - a table of cells shared between protocols;
  - voltage ranges of the QC-passed sweeps.

  I also checked the D1 and D2 lists against Figure 2D in the PDF; they match.
- **Record:** a new minor data finding for the out-of-range voltage sweeps, added at the end so the finding numbers are unchanged. Findings 5 and 9 have updated statements. The round is recorded under `verifications`. The README and the notebook's summary are updated.

## Not done
- **Reader questions:** none added, because the verifier reported no place where the claims file misreads the paper.
- **The critical finding (the duplicated recording):** unchanged, as its review happens in round 2.
- **Long-pulse cell count:** no reading reproduces the paper's 2270 cells, so fig1c stays partially reproduced.
