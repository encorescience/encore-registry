The file is ready for an attempt. The checker's result line is `claims/bierlich-2024.yaml: 18 claims, 18 quotes, 5 statistical values, 0 problems` (it showed 9 statistical values before I removed four).

**Changes, by claim:**
- **Header, detail V:** the 2 mm grid was justified by "even-numbered peak coordinates", but Table S8.1 prints odd ones. I replaced that with better evidence from Table S4.1. Its voxel peak (25, 26, 38) falls on -40, -74, 4 on the 2 mm MNI grid, which is the left LOC peak of Table S7.1, with the same maximum of 6.29.
- **table1-groups-differ-aq-adc:** the partial criterion called a log BF10 above 1 "strong" evidence on the Jeffreys scheme. Strong means BF10 above 10, which is a log BF10 above 2.303. I corrected the threshold.
- **roi-ips-modulation:**
  - The statement said IPS "positively" modulates activation, but the paper does not give a direction. I removed the word, and the criterion now says the code's contrast tests positive modulation only.
  - I removed an invented condition that no significant cluster over 100 voxels may lie outside the named regions. Any extra clusters are now just reported.
- **roi-ips-no-group-difference, roi-task-no-autistic-greater, wb-ips-no-group-difference, structural-no-group-difference:** I removed the statistics entries that recorded p < 0.05. For a finding of no effect, that number is the test's threshold, not a result, and recorded as a result it says the opposite of the finding. The paper also never states the 0.05 level for the structural test.
- **wb-no-association-with-produced-ips:** the outcome was undefined when the two readings of the design disagreed. It is now judged on reading (a), with (b) reported and the outcome marked as resting on (a) if they differ.
- **structural-no-group-difference:** two open choices could change the outcome: how the ICV correction is done, and whether FDR runs over both tissues together or each separately. Both are now named as readings, judged the same way as the claim above.
- **tfce-cluster-leakage:** I added the voxel-coordinate evidence that Table S4.1 comes from the whole-brain IPS one-sample test.

**Open:**
- I did not open the paper's OSF code. The code details in the header come from the first reader's account and are unverified: which subject-level contrast is which, the t = 3.1 cluster threshold, the brms model and its alphas, and which group level is autistic.
- Two rules are the file's own choices, since the paper gives none: how a found cluster is matched to a reported one (peak inside the cluster, or a maximum within 8 mm), and the "five times" partial rule in tfce-cluster-leakage.
- Table S8.1 prints the left IFG pars triangularis peak at 17, 76, 49, which is not a plausible coordinate for that region. That cluster is matched by label only.
- The Results say all IPS modulations were bilateral, but Table 2 lists the superior temporal cluster on the right only. The claim follows the table.

Every main finding has a claim, and every claim comes from this paper. All edits are in `claims/bierlich-2024.yaml`, with a `checks` entry at the end listing them. Nothing is committed.
