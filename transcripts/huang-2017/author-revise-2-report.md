No outcome changed in this round, and none needs a `proposed` change. The final `python tools/entry.py all entries/huang-2017` run passed with 0 errors in 19.4 min, and every number in the record matches its output.

**Outcomes:** 3 reproduced (electrode-counts, depth-fields-as-strong, individual-anatomy-matters), 1 partially reproduced (fig7-literature-slopes), 7 blocked for missing data and 14 blocked as too large. All 25 match what the verifier agreed with.

**The release question is now settled by documentation, not only by the data.** I read the paper's correction notice (doi:10.7554/eLife.35178) through the eLife API. It says the published voltages and fields "have to be multiplied by a factor of 2" and that "All corrections are also reflected in the data repository". The paper text the claims come from already carries the corrected values (for example 0.8 V/m and "zero-to-peak"). So the current release holds the corrected voltages, and the earlier release is the uncorrected one. I added this to the notebook header, the helper, the depth-fields deviation, finding 6 and the Summary. Question 5 in finding 5 asked which release the paper used; it now asks which points the correction's analyses dropped as "duplicate measurement points".

**Outputs added:**
- **Run-time cell:** prints the 1 mm solve times (16 to 42 s, about 38 h for the paper's search) and times five 2 mm runs on P03 (2.4 to 3.3 s each, about 3.1 h). The development timings and the 100-minute capped notebook, which no output showed, are gone from the record.
- **Radius-test check:** "<" in place of "<=" drops 2 of 502 MNI pairs and none of the 845 voxel pairs. The helper's docstring had said this was "shown not to matter"; it now gives these numbers.
- **individual-anatomy-matters variants:**
  - Leaving one subject out, the two MNI readings that count each electrode with its pair stay significant whichever subject is left out. The two that count each pair once lose significance when P010 is left out (p = 0.059 and 0.060).
  - Counting voxel coordinates from 0 gives t(89) = 2.67 to 4.25 with MNI pairs.
- **Finding 7** now points to its cell (tag `finding-pasted-voxels`).

**Text corrected:**
- Finding 4 said "Nine claims"; it now says seven.
- The extended-fov notes said P04 has no edge; they now say it has only 11 columns below the MRI.
- The depth SD of 0.054 to 0.058 with the nominal divisor is now stated for voxel pairs only. With MNI pairs the depth SD is 0.042 to 0.057.
- The header sentence about the paper's SDs being "twice" the earlier release's is reworded.
- The base-0 sentence in cell 14 is narrowed: the fig7 slopes barely move, but P09's field correlation goes from 0.789 to 0.875.
- README and `entry.yaml` now give about 20 minutes run time. The 1 mm and 2 mm search estimates in the README and the blocked-claims cell are rounded, because they change a little from run to run.

**Fragility now stated:** the notes, Result cells, Summary and README now say that depth-fields-as-strong holds only with pairs chosen in voxel coordinates and individual-anatomy-matters only with MNI pairs. They also say how few pairs the MNI reading rests on: 376 in all, 14 for P07 and 23 for P04.

**Recorded:** the round-2 entry under `verifications` covers all 25 claims, with the verifier's reasons and my responses. The record has no `critical` finding, so the round has no `findings` list.

**Not done:**
- I added no questions to `questions/huang-2017.yaml`, because the verifier reported no place where the claims file misreads the paper.
- I did not commit or push.
