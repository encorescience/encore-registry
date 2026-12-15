I wrote `claims/erb-2018.yaml`. It has 34 claims, and the quote checker passes with no problems.

**Text read:** the version of record (Cerebral Cortex 29(9):3636–3650), extracted from the PDF. That covers the main text, the Materials and Methods, the figure legends and the supplement. The supplement only has the figures and legends for S1 to S8; it adds no methods or statistics. The paper links no analysis code. It names the software it used (BrainVoyager, NSL Tools, its own unpublished Matlab code, GLMdenoise), so no repository was read.

**Counts:**
- All 34 claims have quotes; none needed `inferred`.
- 25 claims record statistics (46 values in all), and all 34 have a criterion.
- Data: 27 are `with_inputs`. The macaque claims need the stimulus sounds, which the paper deposited at Dryad (dx.doi.org/10.5061/dryad.np4hs). The cross-species claims also need the human data. 6 are `elsewhere` (human data only, from Santoro et al. 2014 and 2017; the paper names no archive for them). 1 is `dataset` (the myelin maps).

**Details the paper leaves open, and the readings named (O1 to O12 in the opening comment):**
- **O1, response estimates per sound:** one estimate per sound over all train runs (and one over all test runs), or one per set of runs with the test predictions joined up.
- **O2, the haemodynamic response model:** the paper gives no deconvolution length for M1 and no model for M2 and M3. Standard choices are used and stated.
- **O3, discarded runs:** the movement rule is not given. Either use the runs as deposited, or apply a stated threshold.
- **O4, the core and belt mask:** neither given nor cited. Either a mask in the dataset, or one drawn by hand and stated.
- **O5, the regions CM/CL, A1 and R/RT:** drawn by eye at the reversals of the frequency maps. Either regions in the dataset, or regions drawn from the reproduced maps.
- **O6, the 60 decoding frequencies:** the paper doesn't say how 128 channels become 60. Either constant-octave bands or subsampled channels.
- **O7, the group profile:** the main text says mean, the S6 legend says median. Both readings are kept.
- **O8, the whole-cortex rate profile:** either all frequencies or below 2 kHz only.
- **O9, Fisher transform:** applied either before or after averaging into profiles.
- **O10, pairing in the signed-rank tests:** the paper gives no sample size. I took the pairs to be hemisphere by matched bin (18 pairs per macaque region). This is worked out from the reported z values, not stated in the paper: the CM/CL value of 3.72 is the largest z possible with 18 pairs.
- **O11, the 2-way ANOVAs:** the reported degrees of freedom (95 and 255) equal the number of values minus one. They are read as ordinary ANOVAs on hemisphere-by-bin values, with type II and type III sums of squares both shown.
- **O12, map correlations:** computed over voxels or over surface points. The topography claims were judged by eye in the paper, so their criteria set a measure (correlation with the anterior–posterior position, or CM/CL against R/RT), stated as a choice made here.
- **Smaller points:**
  - The absence claim for the spectral interaction names no test. The species-by-bin ANOVA is used.
  - The rate-energy correlation can use all 168 sounds or the 144 training sounds.
  - S8A shows profiles split at 2 kHz, but the text gives one test per region. Three readings are named.

**Missing from the paper:**
- The myelin claim (Fig. S4) needs T2-weighted images, but the Methods describe only the T1-weighted acquisition.
- No archive is given for the human data of Santoro et al. 2014 and 2017, which 6 claims rest on alone and every cross-species claim needs.
- The paper's own Matlab code for the sound features is not provided.
