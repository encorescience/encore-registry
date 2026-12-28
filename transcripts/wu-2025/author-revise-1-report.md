I answered every point in the round-1 report, and no outcome changed: 33 claims are reproduced, 4 partially reproduced and 1 not reproduced. The verifier agreed on 37 of 38. The entry re-ran cleanly (0 errors, about 4 minutes), and I checked the conclusions against the new outputs. I did not commit or push.

## Disagreement kept
**fig1e** stays not reproduced, where the verifier would say reproduced. The protocol says the claim's own seed decides, and that seed gives p = 0.046. The conclusion now states that rule and gives all five seeds. It also says the claim would hold if judged by the share of splits, and that the test's expected value is 0 whatever the fly does.

## Added or corrected
- **figs2a:** the result depends on one fly. The code drops three flies, and one of them has a sum of -47.2. Leaving out only that fly gives p = 0.0089; keeping all 20 gives p = 0.17.
- **fig7ij:** the median and percentiles are now printed for the failing case. Those networks scatter widely around 0 (median -0.78), and 154 of 500 are beyond 30 degrees/s.
- **Figures 6 and 7:** all nine claims now say they were tested on the authors' stored network outputs. The performance claim says it only re-reads the authors' rounded r2.
- **Training images:** the notebook now shows the failed download (HTTP 403) and the library's closure dates.
- **Sawtooth orientation and jitter period:** these are now shown from the recorded stimulus frames and the network code, not from a drawing.
- **Choice of correction and averaging:** fig4b and fig5a-many hold only under the code's correction. The fig5b-many and figs4c counts fall outside tolerance if each fly counts once.
- **fig5d and fig5b-strongest:** the conclusions now say that missing runs explain the first and a near tie decides the second.
- **Fly strain:** the repository's folder names do not say Oregon R, as the paper does. This is now in the notebook and the findings.

## Not done
- **MATLAB seed 14 split (fig1e):** not emulated, because how `randperm` uses its random stream is not documented.
- **Test r2 from predictions:** not recomputed, because the predictions are not in the repository.
- **Training movies reversed in space and time:** not run, because this needs new training; the notebook now says so.
- **Question for a reader:** none added. The strain statement in the claims file matches the paper, so it is not a misreading.

Three modified files under `tools/` were there before I started, and I left them alone.
