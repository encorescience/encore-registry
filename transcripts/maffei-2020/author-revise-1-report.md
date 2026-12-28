Round 1 is answered and no outcome changed. The verifier's outcomes match the record on all 42 claims: 18 reproduced, 4 partially, 4 not reproduced and 16 blocked. The entry was re-run after the last edits and passes its check with 0 errors. The round is recorded under `verifications`, with nothing under `findings` because no finding is rated critical.

**Corrected**
- **Input images:** my finding said the file names of the participants' images are blank. They are not: `SPM.mat` keeps their old disk paths in a nested field.
- **Lingual gyrus:** the correlations of its time courses are no longer set against the paper's "very similar time-course". That part of the claim is now called untested.
- **IFG-triang:** the outcome now rests explicitly on the interaction reading. The other reading's failures at r = -1 and +1 are stated.
- **Bin independence:** the notebook now says plainly that the model's assumption of independent time bins does not hold.

**Added**
- **t-test form:** the conclusions now say how far each result depends on the pooled t. With the approximate t(19), left IPS and OTS/IOG would not be reproduced, and PMvs/PMd would be partial. The pooled test's likely false positive rate is given at each peak.
- **Dependent bins:** a new variant, not the paper's method, allows for correlation between bins.
  - Precuneus, left FGb and right IPS lose whole-brain significance. PMvi (rendering mode) and right pITS (language) lose region-of-interest significance.
  - The effects that count against `roi-rendering-absent` also disappear.
  - The criteria ask for the deposited settings, so outcomes stand. I added a question for the authors as a new last finding.
- **Contrast direction:** the sign is now a stated assumption. All 19 phases the paper describes agree with it, and `SPM.mat` gives no other hint.
- **Other outputs:** search-volume resels, the file-size explanation (compression), and Italian Forward against each other condition in PMvi. The text also covers the weak pITS coverage and that Table 1 is matched against the authors' own group maps.

**Not done**
- The exact t(19), exact within-language and paired tests, and levels against rest need images that are not deposited.
- There is no question for a reader, because the verifier found no misreading that changes a test.

**For you to decide:** the image paths in the deposited `SPM.mat` files include short participant folder codes that may derive from names. I did not print them or record this as a finding. You may want to tell the data owners privately.
