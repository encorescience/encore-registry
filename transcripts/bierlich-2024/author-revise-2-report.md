All 18 outcomes are as the verifier agreed: 14 reproduced, 1 not reproduced (dyad-composition-no-effect), 3 blocked as data missing. I proposed no changes, so no third round is needed. The entry was re-run twice with `python tools/entry.py all entries/bierlich-2024`. Both runs passed, `check` reports 0 errors, and the executed copies match the current entry.

**New outputs added**
- **t maps:** all 17 group t maps the paper deposited are now compared with the recomputed ones, and each matches to within 1e-6. These include the whole-brain and dyad two-group maps the verifier noted were missing. The README and summary now say "all 17".
- **Corrected p against the deposited maps:** the check cells now print the largest difference where the deposited p is below 0.1 and where it is above, and how often my p is the higher. Below 0.1 the differences are at most 0.008. Above it they reach 0.031, and my p is mostly the higher. No cluster changes side of 0.05. The record no longer says the sum-of-t p agree "within Monte Carlo error". I did not look into why my p run high at large p values; no conclusion depends on a cluster above 0.1.

**Text corrected**
- **README:**
  - It now says the ratings file holds 59 participants, not the 51 analysed.
  - The wrong "12 to 27 minutes" is gone; it now points to the run time each notebook prints.
- **Record:**
  - The table1 note now claims only the three companion-study files whose columns the notebook prints.
  - Finding 3 now gives sub-04's mask as 227,942 voxels; the 225,763 is that mask restricted to voxels non-zero in any subject.
  - Finding 6 is reworded to say the same Results sentence names the right superior temporal area. Its number and position are unchanged.

**Ratings numbers changed on re-run.** The Bayesian ratings model gave slightly different values from the run the verifier read, under the same seeds:

| Coefficient | Before | Now |
|---|---|---|
| Group | 0.149, P 0.950 | 0.149, P 0.949 |
| Interaction | −0.153, P 0.305 | −0.155, P 0.306 |
| IPS | 0.259 | 0.2585 |

All values stay within tolerance, and two runs on this machine gave identical numbers. I updated the conclusions, the summary and the measured values, and added a deviation saying the fit is not bitwise reproducible across machines. On another machine the third decimal could shift again.

**Questions and verification record**
- I added a reader question to `questions/bierlich-2024.yaml`: the claims file lists wb-no-association-with-produced-ips as "data elsewhere", but the data are in the same OSF project. The claim itself is unchanged.
- The dyad cluster-mass versus TFCE question from round 1 is still open, as the verifier noted.
- Round 2 is recorded under `verifications`. There are no `findings` entries because no finding is rated critical, and the verifier would not re-rate any.

Nothing is committed or pushed.
