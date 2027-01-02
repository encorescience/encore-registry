# Verifier report, round 3

I reviewed only the three outcomes that carry `proposed` in the attempt record. Cell numbers are those of `reproduce_epp_2025.ipynb`. I re-ran nothing. `docs/protocol.md` was not among my materials, so I could not check the notebook's statement that "any listed reading may pass" is the protocol's rule [244]. I take that rule as the record states it.

**I agree with all three proposed outcomes.** The third needs two additions to its record entry. The record now has 38 reproduced, 20 partially reproduced and 5 not reproduced, out of 63 claims. With the three changes it would have 41, 17 and 5.

| Claim | Proposed | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| fig2d-cmro2-in-clusters | reproduced | Yes, with a reservation | – | At the claim's seed, with the voxelwise baseline, the code's sizes and joined regions, CMRO2 rises in 5 of 11 positive clusters (45%, tolerance 45 to 55). It falls in 0 of 8 negative ones [77]. This is the weakest of the three: 1 of 8 readings and 2 of 5 seeds pass. `seed_sensitive` must stay. |
| fig2d-auditory-clusters-opposed | reproduced | Yes | – | With the voxelwise baseline, both clusters have intervals above zero at the claim's seed: 5.57 to 13.71 and 2.66 to 8.87. The same holds at all five seeds [80]. This was my outcome in rounds 1 and 2. |
| fig4b-mixed-voxels-cmro2-rises | reproduced | Yes, if the two additions below are made | – | In MEM-positive and CALC-negative voxels (CALC mask of 40 subjects, values of 30), CMRO2 rises by 3.81% and 3.85%. The ratio is 1.01, both corrected P are below 1e-90, and all five seeds pass [182]. This is not the voxel set of the figure the claim cites. |

## Was the choice made to reach the result?

- **The change was proposed with the results in view.** The passing numbers for both Fig. 2d claims, and a passing ratio of 0.915 for the third, were already in my round-2 report. I asked there for one rule, but did not say which.
- **The rule is applied evenly to the 11 claims in the table [244].**
  - It raises these three and leaves the other eight as recorded.
  - It does not only help. fig5b-baseline-differences stays partially reproduced, because its own seed decides, although one other seed would give reproduced.
  - The alternative, the code's reading alone, keeps these three as they are and lowers three others. The notebook says so [245].
- **The seed was not picked.** It comes from the claim's name.
- **The table is not complete.** The introduction says the rule is applied to "every claim whose readings disagree". fig4b-concordant-only-canonical is missing, although its readings disagree: one passes and another gives 1.487, below the bound of 1.5 [235]. The sentence should say "these 11 claims", or the table should be extended.

## fig2d-cmro2-in-clusters

- **Derivation.** The code follows the criterion: the median over voxels per subject, then the median over 40 subjects with 2,000 bootstraps [77]. The numbers in the record match the output.
- **Is the reading listed?** Yes. Method B of the claims file names both baselines as readings for PLS masks, and the fusion by network is the second reading of fig2d-cluster-counts.
- **Reservations:**
  - Without joining, the same baseline gives 6 of 14 (43%), which is outside tolerance. The pass therefore depends on the joining rule, whose 6 mm distance is the author's assumption [74].
  - With the voxelwise baseline, one negative cluster falls at three of the five seeds.
  - The criterion's "4 of 8" cannot be met literally, as there are 11 positive clusters. The share is the fair reading, because the expected value is given in percent.
- **Change from round 2.** I called partially reproduced fair because only two of five seeds pass. Under a rule that the claim's own seed decides, that is a reason for the seed flag, not for a lower outcome.

## fig2d-auditory-clusters-opposed

- **Derivation.** The clusters are taken before joining [80]. At the claim's seed, the joined regions in [77] contain the same two clusters with the same intervals, so joining does not matter.
- **Reservations:**
  - The right cluster has 31% of its voxels in the auditory box, against a threshold of 30% set by the author. The record says so. At a slightly higher threshold only the left cluster would count, which gives partially reproduced.
  - With a minimum of 1,000 voxels there are no negative clusters [74], so that size reading cannot pass. The table's "1 of 2" readings leaves it out.
- **Seed flag.** Under the rule the outcome is the same at all five seeds [244]. The flag would then describe only the single baseline, and the entry should say so or drop it.

## fig4b-mixed-voxels-cmro2-rises

- **Derivation.** The numbers match [182], and the "within 10%" test is coded as the criterion asks [244]. Using the values of 30 subjects follows the criterion. The mask of 40 is a listed reading in fig4a-voxel-classes.
- **Is the reading listed?** Only through fig4a-voxel-classes, on which this claim depends. This claim's own criterion does not name readings of the mask.
- **Which readings pass.** Three of eight pass at the claim's seed. The single baseline with the mask of 30 fails, at 1.13.
- **Evidence against the reading.**
  - The quote cites Fig. 4b(iii), and the legend gives that panel 1,943 mixed voxels.
  - Both directions give 1,941 voxels with the mask of 40 and values of 30. The passing reading gives 818 [167].
  - In the matching set the ratio is 0.59, and no reading with both directions exceeds that [182].
  - The passing reading also misses all three shares of Fig. 4a (65.9, 28.7 and 5.4%) [167].
- **Why I still agree.**
  - In round 2 I wrote that the voxel counts exclude this reading. As evidence about the paper's figure, I stand by that.
  - The claims file nevertheless gives the counts, lists both directions as readings and ranks neither.
  - fig4b-voxel-class-location is already recorded from the same one-direction reading. Refusing it here would require lowering that claim to not reproduced.

**Additions needed in the record entry:**

1. **Say what the pass rests on.** The outcome holds only in MEM-positive and CALC-negative voxels. In the voxel set that matches the paper's count, the second rise is about half the first (0.54 to 0.59 with the single baseline).
2. **State the assumption about the computed maps.**
   - The entry has no `assumed: true`, although the proposed outcome uses computed semi CMRO2.
   - With the stored maps, one direction gives 0.846, outside 10%, for the single baseline and the mask of 30 [235]. The passing readings are not printed with stored maps, so it is unknown whether the outcome would survive.
   - Print those ratios, or mark the outcome as resting on the assumption. The counts of "eleven outcomes" in the README and the notebook may then need to change.

**An unsupported sentence.** [183] and the record say "Mixed voxels of both kinds are in either reading". The split into the two kinds is printed for both directions only (1,273 and 463 voxels) [182]. It should be printed for one direction too, as the criterion asks for the kinds to be shown apart.

## Claims file

I found no misquotation in these three claims. One point to report, not correct: for Fig. 4b, the claims file treats the one-direction mask as an open reading. The Results support that by referring to the mask of Fig. S2h. The legend's voxel counts for Fig. 4b point to both directions, and the file does not say that the two sources conflict for this panel.

## If the changes are accepted

The README table, its opening counts and its "Proposed changes" paragraph need updating. So do the Result cells [78], [81] and [183], the text in [245] and the Summary [246].
