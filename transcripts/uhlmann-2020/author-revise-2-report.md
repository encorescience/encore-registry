## Round 2 revision of `uhlmann-2020-01`

**Outcomes:** nothing changed: 23 claims are reproduced and 2 are blocked (`data_missing`). The verifier agreed with all 25, so nothing is proposed for a third round. The full run passes with 0 errors, and the conclusions I changed match the new outputs.

**Corrected or added, following the report**
- **README, tables checked:** it now says 73 rows were compared with a deposited map. The Self > Other row of Table 1 is left out because it has no map.
- **README, run time:** it now says three to four minutes, not five. The last two runs took 242 s and 260 s, so a slow run can go slightly over.
- **Movement durations:** the notebook now prints the readme passages in full.
    - They name the fMRI session's raw file as the source of the durations. They also say trials with a movement but no logged duration were not excluded.
    - The notebook and notes also say that t differs from the paper's only in sign, because of the order of subtraction.
- **Slope unit (finding 5):** the finding and notebook now say the readme gives no unit, and that the refits show it is per ms.
- **Interaction in sensory areas:** the notebook now shows that the two voxels in the right middle occipital region belong to the 173-voxel right angular cluster.
- **Findings 1 and 4:** finding 1's cell now prints the map headers with the 83-voxel extent. Finding 4 now says where its p-values are shown.
- **Attempt record:** round 2 is recorded claim by claim. I also added the three round-1 details the verifier said were missing.

**One change the report did not ask for:** GitHub refused the brain atlas download several times with temporary 503 errors, which made two full runs fail. The loader in `uhlmann.py` now tries up to five times, then raises the error.

**Not done, and why**
- **Critical findings:** no `findings` review is recorded for the round, because no finding is rated critical.
- **Question for a reader:** none was added, because the verifier found no place where the claims file misreads the paper. Its remark that reading (b) of the group model "is run and shown" stays as written. The notebook and record say that reading cannot be run on this deposit.
- **Still open:** only the authors can say how they treated the asymptotes in the psychometric fits. That decides whether hand identity affects the slopes in the refits (p = .086 or .048), and the record asks them.
- **Repository unit tests:** I tried two of the test files, but `pytest` is not installed here, so they did not run. The entry's own checks did.
