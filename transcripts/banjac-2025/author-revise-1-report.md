No outcomes changed. The verifier gave the same outcome as the record on all 35 claims: 33 reproduced (two on a stated assumption) and 2 not reproduced. The final `entry.py all` run had 0 errors and took 102 s. The round is recorded under `verifications` with the verifier's reasons and my responses, and nothing is committed.

## Added to the notebook
- **Unmatched F values (B5):** I tried several variants and none explains the printed values.
  - **3.71 (basal calls):** ln(N + 0.25) gives 3.74, but then the means are not the printed ones.
  - **8.52 (WKY calls):** dropping six rows one at a time, each chosen to lower F the most, only gets it down to 10.01.
- **WKY8's call total (B6):** the OSF table has the same inconsistent counts, so the correct total stays unknown. With 27 calls in place of 4, no outcome changes, but the uncorrected saline p rises from 0.0250 to 0.0497.
- **Student's t-test (B3):** it gives the printed 0.0249 and 0.00019, so the verifier's guess about the paper's test looks right.
- **Place preference (B7, B8):**
  - **Table S4:** all 36 means are now shown beside it, and its printed values alone give F = 3.76, p = 0.0285 for W rats at 5 min.
  - **The rat missing at 5 min:** it is WKY25, which first entered that compartment at 1,296 s. Its time was 0 s, not lost as the paper says.
- **Smaller additions:** a Fisher's test for trills, raw place preference rows, the README's time windows, and the change in distance of W rats by treatment.

## Corrected in the text
- **"No predictor" claims (B1):** the conclusions now say the paper's test is reproduced but the data contradict the plain statement.
- **Morphine and locomotion (B2):** the conclusion now says the outcome depends on the correction its criterion fixes, which conflicts with the assumption used for Figure 3a.
- **Place preference post hoc test (B4):** the reasons for adopting the Welch test are spelled out.
- **My error:** the record called 0.0249 the Welch p-value. The Welch value is 0.0250.

Three findings were added at the end of the list: WKY25's zero, the README's time window, and the Table 2 intercept (printed p = 0.002, the model gives 0.022).

## Not done
- **No reader question:** the verifier found no misreading in the claims file that changes an outcome.
- **Still open:** the time window of the call counts can't be checked because the files hold only counts. Figures 1 to 6 were not supplied, so their significance marks are unchecked.
