The verifier agreed with all three proposed changes in round 3. All three are applied, and no proposals stand. The 63 claims now come to 41 reproduced, 17 partially reproduced and 5 not reproduced.

**Changed from partially reproduced to reproduced**

| Claim | What the outcome rests on |
|---|---|
| `fig2d-cmro2-in-clusters` | Only one of the eight listed readings passes, and only two of the five seeds, so it still depends on the seed. It also needs regions joined within 6 or 8 mm, and fails at 2, 4, 10 and 12 mm. |
| `fig2d-auditory-clusters-opposed` | Passes with the voxelwise baseline at all five seeds. The right cluster has 31% of its voxels in the auditory box, just above my 30% threshold. |
| `fig4b-mixed-voxels-cmro2-rises` | Passes only in MEM-positive and CALC-negative voxels. In the voxel set that matches the paper's count, the second rise is about half the first. |

**What the verifier asked for**
- **Mixed voxels:** the notebook now prints the two kinds separately for the passing reading (768 and 50 voxels).
- **Stored maps:** the ratio of the two rises is now printed for every reading. None is within 10%, so this outcome is marked as resting on the computed maps. Twelve outcomes now rest on that choice, up from eleven.
- **Table of readings:** I added the missing claim, `fig4b-concordant-only-canonical`. The text now says the rule covers 12 claims, and all 12 recorded outcomes follow it.

**Flags I changed on these three outcomes**
- I dropped the seed flag on the auditory claim, which the verifier had offered as an option.
- I marked both Fig. 2d claims as resting on an assumption, which the verifier did not ask for. The joining distance and the 30% threshold are my choices, and each can change the outcome.

**Run and record:** the final `entry.py all` run passed with 0 errors, taking 52 minutes for the main notebook and 13 for the control study. An earlier run was cut off by my one-hour command limit, so I repeated it in full. The main notebook is close to the 60-minute limit because downloads were slow today. Round 3 is recorded under `verifications`, the notebook, README and attempt notes match the record, and nothing is committed.
