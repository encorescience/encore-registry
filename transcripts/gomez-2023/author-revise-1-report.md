The round-1 revision is finished, and no outcome changed: 29 claims are reproduced, 1 is partially reproduced and 8 are blocked. The verifier would give the same outcome for all 38. The entry was re-run from a clean environment and passed with 0 errors in about a minute.

**Changed on the outcomes**
- `fig6s1-spindles-follow-events-mpfc` is now also marked as resting on an assumption, because the form of the arcsine transform decides it. The arcsine of the proportion itself, without the square root, would make it reproduced.
- The same choice would turn `fig6b-activation-similar-p8` and `fig6c-activation-similar-p12` into not reproduced. The verifier did not report this.
- I kept the square root. It is the claims file's form, and it gives four of the paper's printed t values (4.44, 3.13, 4.06 and 3.51), which the plain arcsine does not. Neither form gives the 5.91 of Figure 6B.

**Added at the verifier's request**
- **Continuity:** there are 20 s rasters for each age and area, plus two references showing that low firing rates do not explain the silent periods.
- **mPFC spindle bursts:** the notebook prints each pup's chance value and the test with the plain arcsine.
- **Figures 5 and 6:** these are rerun with the other file's events and without the recordings whose event records have problems. Leaving out x10C3 would also reverse `fig6c-activation-similar-p12` (p = 0.014).
- **Similar activation rates:** each difference now has a 95% interval. Some differences the tests do not detect are as large as 31 percentage points, and the conclusions say so.
- **Movement:** example traces are drawn with the stored baseline on them.
- **Smaller variants:** there are checks without x1A2, with a longer stimulation period, and with units that have no interspike interval counted.

**Corrected**
- The stored movement baseline is no longer described as the mean of five quiet windows. All 12 values are multiples of ten, so it looks set by eye.
- Two questions to the paper's authors were extended.
- One finding was added: the effect sizes printed for spindle bursts against chance do not fit paired tests of 8 pups.

**Not done**
- No question was added for a reader, because the verifier found no misreading that changes a criterion.
- The two mPFC pups with very few bursts stay in the tests, as the criterion keeps all pups.
- The Figure 4 claims, `urethane-abolishes-states` and `no-shared-input` stay blocked, and the verifier agreed.
- No finding is rated `critical`, so none needs that review in round 2.

Nothing was committed or pushed. The changes under `tools/` were there before this run, and I left them alone.
