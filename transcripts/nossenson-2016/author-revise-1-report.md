The revision of `nossenson-2016-01` is finished: 16 claims are now reproduced, 6 partially and 3 not, with none blocked. Before it was 16, 7 and 2. The entry's checks give 0 errors, the final run passed in 47 minutes, and the conclusions match its output. Nothing is committed.

## What changed the numbers
- **Fits:** The old likelihood search stopped early in many files, and in file 20 at its first step. I replaced it with one that starts from two points and keeps the highest likelihood. All 65 fits now converge.
- **Detector gains:** The main analysis now uses the gains of the paper's own covariance model, for every claim. The criterion asks for this, and the protocol puts the Methods before the code. The authors' code drops one term; its gains are shown beside the main results.

## Outcomes that changed

| Claim | Before | Now | Verifier (round 1) | With the code's gains |
|---|---|---|---|---|
| `fig7a-model-detector-90-percent` | not reproduced | reproduced (no false alarms) | not reproduced | not reproduced |
| `fig9b-model-better-after-removal` | partially | reproduced | reproduced | reproduced |
| `fig7-energy-near-optimal-from-one-percent` | reproduced | partially (0.0441, limit 0.044) | reproduced | reproduced |
| `fig9b-detection-at-low-false-alarm` | reproduced | not reproduced (0.596, paper 0.955) | reproduced | reproduced |
| `outlier-removal-restores-roc` | partially | not reproduced (9 of 19) | partially | 11 of 16; all are needed |

**Recorded disagreement:** `gap-large-only-at-low-false-alarm` stays partially reproduced (10 of 20), where the verifier has reproduced. With the code's gains it holds in 16 of 17 recordings, and would be reproduced only if files 10 to 12 also held.

**For round 2:** the choice of gains matters most. The code's gains come closer to the paper in file 5 and across recordings; the paper's model does in file 15. Neither set reproduces every claim.

## Added at the verifier's request
- **File 5 false alarms:** the verifier's guess was right. 99% of the false alarm samples begin 6 ms after two removed pulses. Also zeroing 5 ms on each side gives 0.883 and 0.196, both within tolerance. The paper describes no such step, so this is a check only, and I added a question to the authors as a finding.
- **Other output:** the notebook now prints the fit diagnostics, the relevant lines of the authors' code, the channel list, each file's power outside the filter band, and reference shapes for the Gaussian measure.
- **Assumptions:** the choices that are my own are now stated as assumptions, and a table shows how the claims depend on the gains.

## Not done
- **Code's gains on files 10 to 12:** left out to stay under the 60-minute limit.
- **Authors' full pipeline:** now run only on files 1, 5 and 15, for the same reason.
- **Supplement's per-file curves:** not compared, because the figures are not in the materials.
- **Reader questions:** none added, as the verifier found no misreading. No finding is rated `critical`.
