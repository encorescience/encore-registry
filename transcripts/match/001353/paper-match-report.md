The match file `papers/match/001353.yaml` is filled in, and `python tools/paper_match.py validate` passed.

**doi:10.1038/s41467-025-61020-9** ("Noncanonical short-latency auditory pathway directly activates deep cortical layers"): **partial**, by agent.
- **Deciding evidence:** The dataset's description is "Disynaptic tracing (TRIO method) of input neurons projecting to A1 L6- or A2 L6-innervating MGN neurons in mice." In the paper that is one experiment: the rabies tracing in Fig. 5d–f and Supplementary Fig. 8, with 3 mice traced from A1 and 3 from A2.
- **What can be tested here:** the paper's findings on where the inputs to the L6-projecting thalamic neurons come from in the inferior colliculus.
- **Where the rest of the data are:** the paper's Data availability statement lists 001353 alongside six other dandisets: DANDI:001344, 001345, 001346, 001419, 001420 and 001421. These are recorded in `data_in`. They presumably hold the electrophysiology, the other tracing experiments and the intrinsic signal imaging. I did not open their metadata to check which holds what.
