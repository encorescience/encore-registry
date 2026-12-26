The round 1 revision of `widge-2019-01` is finished. The full run passed (0 errors, 1,830 s), and `tools/entry.py check` still gives 0 errors after I updated the record. Nothing is committed or pushed.

## Outcomes
The counts are now 17 reproduced, 7 partially reproduced, 8 not reproduced and 7 blocked (previously 16, 6, 10 and 7). The verifier agreed with all 39 outcomes. Two changed afterwards, because I corrected sub-01's head registration:

- **`figs3-dbs-theta-left-favored`:** not reproduced to reproduced. The left share is 57.4%, and 50.1 to 61.7% over five seeds. The first registration gives 48.5%.
- **`fig4g-interference-arousal-only`:** not reproduced to partially reproduced. This holds for four of five seeds, but with 10,000 permutations it would be not reproduced.

Two other outcomes still depend on the random seed:

- **`fig3d-dbs-theta-aifg-resp`:** three of five seeds support the recorded outcome. With 10,000 permutations the corrected p is 0.039.
- **`figs1-no-eeg-dbs-interference-interaction`:** three of five seeds give a cluster at a corrected p of about 0.050. With 10,000 permutations it is 0.068.

## Corrected
- **sub-01's registration:** fitted to the scalp alone, the cap was turned back about 20 degrees and lay 24 mm from the other caps. Its rotation now comes from the other seven caps, which puts it 7 mm from them.
- **Results that varied by machine:** the installed MNE version's "shrunk" covariance gave different results on different processors. I replaced it with an explicit version that follows MNE 0.12. The source kernels now agree to about 1e-12 between two emulated processor types, checked for two subjects.
- **Conclusions:** I rewrote the affected conclusions, the README and the record to match the new run.

## Added
- An exclusions table and a registration section with a table and figure.
- The figs1c models and the figs1d test without ratings (figs1d: t = -1.70, p = 0.089).
- The rule used for "partially reproduced" on figs7.
- A new section 9 on how outcomes depend on analysis choices:
  - With the normalization in the authors' code, fig3ef, `figs4a-no-interference`, figs6 and fig5d would be reproduced, and the medial-lateral claim would be only partial.
  - Without sub-01, left aIFG has no significant DBS theta cluster.
- A round 1 entry under `verifications` for every claim. Findings keep their order, and none were added.

## Not done
- **Excluded trials:** four remain unexplained. Leaving out trials after a missed response gives 243 exclusions, against 247 in the paper. The main analysis excludes 211.
- **Source-level evoked potential failures:** these can't be attributed to the paper, because its head models and ratings were not deposited.
- **Main-text figure values:** those the verifier could not confirm remain unconfirmed, because the figures are not under `paper/`.
- **Other processor types:** two more emulated types crashed in `numpy.linalg.inv`, so I did not compare them.
- **Repository tests:** I did not run the repository's own `tests/`.
- **Questions:** I added none to `questions/`, because the verifier found no misreading of the claims file.
