The round-1 revision of `fontenele-2024-01` is finished. The full entry was re-run cleanly (both notebooks pass, about 5 minutes each) and its checks show 0 errors. The record now has 29 claims reproduced, 8 partially reproduced, 7 not reproduced and none blocked. The verifier disagreed on six outcomes: I changed four and kept two.

## Outcomes changed, all to partially reproduced
- **`fig1g-crackling-noise`** (was not reproduced): the likelihoods the claims file allows give different answers, and the paper supports neither better.
- **`figs3-discard-top-loadings`** (was reproduced): rounding 2% down gives 0.840 and rounding up gives 0.740, on either side of 0.8. The figure legend does not settle which is meant.
- **`fig3gh-isi-units-more-consistent`** (was reproduced): the two ways of comparing disagree. Without recording 10, the advantage for durations disappears (0.454 against 0.453).
- **`tables1-previous-studies`** (was blocked): the notebook now reads Table S1 by character recognition. One reading gives 10 cases, including one with a 3 ms bin. The other gives 12 cases, all at 16 ms or more.

## Outcomes kept, with the disagreement recorded
- **`fig1ei-five-pcs-keep-criticality`** stays reproduced. The readings used are the ones the Methods and the authors' later routine support. The count is 6 of 11, or 7 with a port of that routine. The margin is thin: the sixth recording is at 9.94% against a 10% limit.
- **`figs3-discard-half`** stays not reproduced. The protocol decides by the claim's own seed, which gives 0.798. The mean over five seeds is 0.802.

## Added or corrected
- **Power-law fit:** I added a port of the authors' whole routine and a fit using every pair of cut-offs. Every pair leaves `fig1ef-rest-not-power-law` and `fig1k-critical-dimension` not reproduced. The port would make the first reproduced, and the conclusions say so.
- **Exponents on a bound:** counts per bin and results without those fits are now shown. Neither `fig2g-size-exponent` nor `fig2gj-scaling-law-above-10-ms` changes.
- **Wheel alignment:** correlations at shifts from -30 to +30 s do not support an offset start. Alignment is still not established in recordings 1 and 2.
- **Conclusions:** they now say that:
  - the deposit is not the paper's sample;
  - "close to Gaussian" fails for most recordings;
  - the paper's filter removes the wheel-speed effect;
  - failures of the model with a rate of 6 per unit do not count against the claims.

## Not done
- **No question for a reader:** the verifier found no place where the claims file misreads the paper.
- **`critical` finding on duplicate units:** its rating is unchanged, since the verifier reviews it in round 2.
- **Commit:** nothing was committed or pushed. The workflow needs to pick up the new file `entries/fontenele-2024/table_s1.py`.
