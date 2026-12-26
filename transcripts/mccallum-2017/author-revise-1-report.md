I've answered the round-1 report. One outcome changed, `fig4a-pc-stable`, and the other 29 stay as they were. The entry was re-run from a clean environment (187 s) and passes its checks with 0 errors. The round is recorded under `verifications` with a result for all 30 claims. Nothing is committed.

## Outcome changed
**`fig4a-pc-stable`: reproduced → partially reproduced.** The verifier was right that centring each day's scores makes the test pass almost automatically. The paper's plotting function and figure axes point to uncentred scores, so I adopted those. The criterion then holds for 4 of 6 group and day pairs under T1 (the default threshold, 3.9 SD) and 3 of 6 under T2 (the threshold matched to the paper's Table 2).

## Corrected
- **Undetected-spike measure:** the port had the error the verifier described. It now recovers known fractions from 0.02 to 0.45.
- **T2 thresholds:** these are now 5.1, 7.1 and 6.8 SD, where they were 5.2, 6.9 and 6.5. They did not fall overall, as the verifier had expected, and no outcome changed because of it.

## Added
- **Repeat detections:** there are too many pairs of detections 1.25 to 1.75 ms apart, mostly on day 10. A dead time of 0.75 ms removes almost none of them. One of 1.75 ms removes roughly half of Group 1's refractory violations under T1. `fig3c`, `table1` and `fig4cd` still fail either way.
- **Overlap fit:** the values near 0.9 are inflated by a broad component holding 6 to 9% of the spikes under T1. Overlap before any fitting (0.06 to 0.23) is still above the limits on every day.
- **`fig4b`:** the text now calls the support weak and describes the curve's shape. A test over 20 s blocks agrees with the original regression.
- **Hand-separated clusters:** the conclusions on `fig3c`, Figure 4 and Tables 1 and 2 now say the paper may have used these. A negative result here does not show that those clusters fail.

## Not done
- **No reader question:** the verifier found no misreading in the claims file. The uncentred scores are a detail it leaves open.
- **Hand sorting:** it cannot be repeated from the paper, so those claims still rest on the automatic clusters.
- **Figure 3d rates:** they could not be compared, because that table exists only as an image.
- **Critical findings:** no finding is rated `critical`, so there are none for the verifier to review in round 2.
