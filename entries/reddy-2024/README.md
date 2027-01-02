# Reddy, Clements, Brooks & Bright (2024) from ds005009

Tests the findings of [Reddy et al. (2024)](https://doi.org/10.1093/cercor/bhae273) on
[OPENNEURO:ds005009](https://openneuro.org/datasets/ds005009/versions/1.0.0), snapshot 1.0.0: multi-echo
fMRI of 15 adults during brushing of the right hand, the left hand and the right foot.

| Claim | Outcome |
|---|---|
| Brushing of the right hand, left hand and right foot each gives significant group-level activation in the contralateral primary somatosensory cortex (S1). | Reproduced |
| In S1, right-foot activity lies next to the inter-hemispheric fissure and right-hand activity lies lateral to it, as in the sensory homunculus. | Reproduced |
| All three stimuli activate the secondary somatosensory cortex (S2), bilaterally for either hand and only contralaterally for the right foot. | Partially reproduced |
| In the contralateral S2, right-foot activation is medial to right-hand activation. | Reproduced |
| The right-hand stimulus also activates a small region next to the inter-hemispheric fissure, in the leg and foot part of S1. | Reproduced |
| All three stimuli give significant activation in the contralateral primary motor cortex (M1), in the precentral gyrus. | Reproduced |
| M1 activity lies just anterior to the S1 activity of the same stimulus and follows the motor homunculus. | Partially reproduced |
| Both hand stimuli give significant activation in the contralateral thalamus, in a region roughly matching the pulvinar. | Reproduced |
| The right-foot stimulus gives no thalamic cluster that passes the cluster threshold, but at p < 0.005 without clustering it shows activity in the contralateral thalamus that matches the ventral posterolateral nucleus (VPL). | Partially reproduced |
| In the contralateral thalamus, hand activity is medial to foot activity. | Reproduced |
| Both hand stimuli activate the ipsilateral cerebellum, in lobules V/VI and VIIIa/b. | Reproduced |
| The right-foot stimulus activates the ipsilateral cerebellum, in lobules I to IV and VIIIb. | Reproduced |
| The right-hand stimulus, and no other, also activates the contralateral cerebellar lobules VIIIa/b. | Not reproduced |
| All three stimuli activate the contralateral putamen. | Reproduced |
| In the contralateral putamen, foot activity is superior to hand activity. | Reproduced |
| The foot stimulus, and neither hand stimulus, activates the left posterior insular cortex, in a region close to but distinct from S2. | Partially reproduced |
| In the whole-brain analysis both hand stimuli activate the ipsilateral medulla, over a large region that is not specific to the cuneate nuclei. | Partially reproduced |
| In the whole-brain analysis the right-foot stimulus gives no significant cluster in the brainstem. | Not reproduced |
| The brainstem-specific analysis finds significant activation in the medulla for the right hand, the left hand and the right foot, each on the side of the stimulus. | Partially reproduced |
| Hand activation in the medulla lies in the ipsilateral cuneate nuclei, and foot activation in the ipsilateral gracile nucleus. | Blocked: data missing |
| The significant medullary clusters of the three stimuli are distinct, except for one voxel shared by the right hand and the right foot. | Partially reproduced |
| In the medulla, right-hand activation is lateral and inferior to right-foot activation. | Reproduced |
| Paired whole-brain tests of right against left hand, in both directions, give results similar to the tests of each hand against rest. | Reproduced |
| In the brainstem-specific paired tests, right hand over left hand gives significant activation and left hand over right hand does not. | Partially reproduced |
| Temporal signal to noise (tSNR) rises from a simulated single-echo (SE) analysis to the optimal combination (ME-OC), and again with ME-ICA denoising, in the whole brain and in the brainstem. | Reproduced |
| Adding the rejected components lowers the degrees of freedom of the single-scan models from 213 to a median of 181 (quartiles 171 and 191). | Reproduced |
| The optimal echo time (the T2* value) of the relevant regions ranges from about 50 to 60 ms. | Partially reproduced |
| In single subjects the cuneate activity of the right and the left hand can be told apart by side, as shown for sub-06 and sub-10. | Reproduced |
| Right-foot stimulation gives no significant cluster in the brainstem nuclei of any single subject. | Reproduced |
| Subject-level maps resemble the group maps but vary between subjects and show more overlap between the regions of different stimuli. | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

**What the outcomes depend on.** The paper does not say how the cluster threshold was set. The outcomes of eight claims
change when the smoothness of the residuals is measured in MNI space and not in functional space. The notebook shows each
outcome under both, and under two other ways of treating the distortion during registration.
One outcome is unsettled: bilateral S2 for the right hand fails by a few voxels when neighbouring voxels must share a face,
and passes when an edge or a corner is enough. The paper does not say which it used.
The outcomes for the right-hand cluster at the fissure (found in the precentral gyrus, not in S1) and for the contralateral
cerebellum (a quarter of the region has no data) carry limits that the notebook states.

**Checks of the data.** Participants, scans and volumes agree with the paper. The degrees of freedom show that the
component labels fit the ones the paper used. The response follows the stored block times in 57 of 60 scans; in three it
could not be established. The two runs of a stimulus are stored in different spaces. The distortion correction
of the combined series appears to be applied in the wrong direction. The registration to the standard brain is shown for
every subject. The notebook shows each of these.

- `reproduce_reddy_2024.ipynb`: the analysis. It takes about an hour with four processes, most of it
  the subject models and registrations.
- `sensory.py`: loading the files and atlases, and the methods of AFNI and FSL that the paper uses, written in Python.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/reddy-2024-01.yaml`](../../attempts/reddy-2024-01.yaml).
