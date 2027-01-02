The reproduction of `reddy-2024` is finished and handed over: of 30 claims, 20 are reproduced, 7 partially, 2 not, and 1 is blocked. The final check gives 0 errors, and I committed nothing.

**The executed copy is slightly behind the source.** After the last run I corrected eight "Result" texts in the notebook. Code and outputs are unchanged, and the handover leaves those texts out. The entry's hash has changed, though, so the workflow will run the notebook again (about 47 minutes). I had no time for another run before 07:15.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| s1-contralateral | reproduced |
| s1-somatotopy | reproduced |
| s2-activation | reproduced |
| s2-somatotopy | reproduced |
| right-hand-fissure-cluster | reproduced |
| m1-contralateral | reproduced |
| m1-somatotopy | partially: the right-hand peak reading is unstable |
| thalamus-hands | reproduced |
| thalamus-foot-subthreshold | partially: the foot cluster passes the threshold here |
| thalamus-hand-medial-to-foot | reproduced |
| cerebellum-hands | reproduced |
| cerebellum-foot | reproduced |
| cerebellum-right-hand-contralateral | **not reproduced**: active voxels only in groups below the cluster size |
| putamen-contralateral | reproduced |
| putamen-somatotopy | reproduced |
| insula-foot-only | partially: the right hand is active there too |
| whole-brain-medulla-hands | partially: only the ipsilateral part is firm |
| whole-brain-no-foot-brainstem | **not reproduced**: 449 voxels, from clusters centered in the cerebellum |
| brainstem-ipsilateral-clusters | partially: the foot activity lies at the midline, slightly left |
| brainstem-nuclei | blocked, data missing: no atlas of the nuclei could be obtained |
| brainstem-clusters-distinct | reproduced (2 shared voxels; paper 1) |
| brainstem-hand-foot-position | reproduced |
| paired-hands-whole-brain | reproduced |
| paired-hands-brainstem | partially: left over right is also significant (8 voxels) |
| tsnr-improvement | reproduced |
| me-ica-degrees-of-freedom | reproduced (213; median 181, quartiles 170.75 and 190.5) |
| optimal-echo-time | partially: the putamen is at 40 ms |
| subject-level-hand-lateralization | reproduced |
| subject-level-no-foot-brainstem | reproduced |
| subject-level-overlap | reproduced |

Two outcomes changed between three full analyses that differed mainly in the random sampling of the ANTs registration: `m1-somatotopy` and `whole-brain-medulla-hands`. I count a part as met only if it held in all three, so both are partial. For `whole-brain-medulla-hands` the executed notebook itself prints "reproduced"; the record explains why I did not take that.

## 2. Dataset, assumptions and questions

**Findings about the dataset**
- **Distortion correction (major):** the correction in the deposited combined series appears to be applied in the wrong direction. The T1 images support the opposite direction in all 30 sessions. I analysed the series as deposited, as the paper did.
- **Runs in different spaces (major):** the two runs of a stimulus are stored in different spaces, and the dataset does not say so.
- **Derivatives (minor):** they are not described, and the motion parameters and T2* maps are not deposited.
- **Timing (minor):** in three of 60 scans the response does not follow the stored block times. The check cannot tell a wrong clock from a weak response.

**Findings about the paper**
- The Results and Discussion contradict each other on the thalamus.
- The group scripts use a variable they never set, and the distortion step gives no direction.
- Several method settings are not given.

**Main assumptions**
- Clusters join by faces, and smoothness comes from the subject residuals in functional space.
- Run 2 is registered to run 1.
- "Outside the cuneate nuclei" is tested only where those nuclei cannot lie.

**Questions for the paper's authors** (in the claim notes)
- Which cluster settings were used?
- How were the two runs aligned?
- Which threshold was used for the cerebellar lobules?
- How were the medullary nuclei outlined?
- Which regions are the "relevant regions" for echo time?
- Is foot activity medial or lateral to hand activity in the thalamus?
- On which side of the midline is the foot cluster in Figure 4?

I asked no questions of a reader.

## 3. Where the protocol was unclear, wrong or missing

1. **Random registration:** the five-seed rule does not fit a 47-minute pipeline. I ran five seeds for the cluster simulation only and used the three full analyses as evidence for the rest.
2. **Outcomes that change between full runs:** there is no rule for these, and `seed_sensitive` covers only the five seeds. I used the "met in every analysis" rule above.
3. **Text corrections after the last run:** any edit to the notebook's text changes the hash and calls for a full rerun. I corrected the source and report the difference here.
4. **One simulation shared by many claims:** the protocol does not say whose seed to use. I took the one from `s1-contralateral`.
5. **Tools that cannot be locked:** AFNI and FSL cannot be installed from a Python lock file. I rewrote their methods and recorded this as a deviation.
6. **Open detail O4 in the claims file:** it does not say in which space smoothness is measured. I ran the functional-space readings as deciding and the MNI-space ones as variants.
7. **Severity of a wrong correction in derived data:** it falls between `critical` and `major`. I chose `major`.
8. **Missing outside atlas:** no `blocked_by` value fits this exactly. I used `data_missing`.
9. **Cerebellar clusters reaching into the brainstem:** the criterion says both "any voxel" and "reported apart". I let any voxel decide and reported the clusters separately.

## 4. Runtime and failures

- The final run took 2,800 s (47 minutes) with four processes and passed. An earlier full run also passed (2,828 s).
- `antspyx` ignores its `random_seed` argument, so my first runs were not repeatable. I fixed this, and a test registration was then identical in two separate processes.
- One command hung for an hour earlier because of an endless loop in my model fitting, now fixed.
