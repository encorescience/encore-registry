Round 2 of `hassall-2022-01` is answered and recorded, and no outcome changed. It stays at 20 claims reproduced, 6 partially reproduced, 1 not reproduced and 8 blocked. The verifier agreed with all 35, and I propose no changes, so no third round is needed.

The entry re-ran from a clean environment (about 14.5 and 3.5 minutes) and passes its checks. Every earlier result came out the same; the only differences are the outputs I added or reworded.

## New analysis
The verifier asked what happens to the two production PCA claims if the regression has no penalty. The production variances in SI Table 5 fit that kind of regression when all 32 channels are used.
- **`fig5-pc1-pc2-shapes`:** still partial. PC2 holds in 12 of 18 cases, against 15 with the penalty.
- **`sifig4-pc2-shifts-latency`:** would be reproduced, in every reading and all five draws. I kept it partial because the criterion uses the penalised regression from the Methods. The notebook, notes and README say this.

## Corrections
- **Event labels (finding 1):** the count is 120 production trials, not 122, and all of them belong to sub-02.
- **Stray event codes (finding 7):** it now covers three codes, two in sub-12 and one in sub-18.
- **Cause of the variance gap:** the penalty is now called plausible, not proven. No reading matches both SI Table 5 and the amplitudes in SI Fig. 4.
- **Choice of P2 (scaled regressor ending at the target time):** I removed the argument that relied on the paper's own result. The choice now rests only on the variance inflation.
- **Decision-making participants (finding 14):** the notebook now lists all 22 with EEG. The four the paper leaves out are sub-22 to sub-25.
- **Wording:** I fixed the README's beep-timing exception for sub-05, "18 of the 31 other clusters", finding 8, and "checks above".

## Record
- **Critical findings:** none is rated critical and the verifier would not raise any, so the round has no `findings` list.
- **Claims file:** the C1/F2 channel misreading was already a question for a reader. I only noted that round 2 reports it again.

## Not done
- ICA and ICLabel were not compared with EEGLAB, which was not run here.
- The eight blocked claims all depend on the Dryad files, which cannot be downloaded without an account.
