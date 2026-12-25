The file passes the checker. I made seven corrections and found three problems I could not settle, and I marked it ready for an attempt.

**Checker result** (same before and after my edits): `claims/schnabel-2018.yaml: 24 claims, 24 quotes, 34 statistical values, 0 problems`

**Changes, by claim:**
- **beh-stage3-sessions-to-criterion:** this claim had no criterion. I added one that says how sessions to criterion are counted, with the same two readings as stage 1. It also notes a mismatch in the paper: the text says two mice reached criterion "after 8 sessions", but the Figure S1 legend says only the new stimuli were shown "after 9 sessions". The 3.4-session mean is read as counted from the first session with only figure-ground stimuli.
- **beh-stage3-no-immediate-transfer:** the criterion said the paper names the test. It does not, only "t(6)". It is now read as a paired t-test, the test the paper names for the same comparison in stage 2.
- **beh-size-generalization:** the Greenhouse-Geisser rule comes from the Statistical testing paragraph of the electrophysiology Methods. The criterion now says it is applied to the behaviour by extension.
- **fig2e-example-site:** the criterion assumed F(3,195) came from a one-way ANOVA over 199 trials. But the Methods say every ANOVA was repeated measures, which would give 66 trials per condition. Both designs are now listed as readings.
- **fig3e-dprime:** the paper does not say which penetrations' sites go into each mean d'. The file's choice is now marked as a reading, with the 21 penetrations that had all four conditions as the variant.
- **fig5a-sustained-deep:** the 10 ms limit for "nearly simultaneous" is not from the paper. It is now marked as a choice made in the file.
- **fig6a-csd-feedforward:** the criterion said the cluster t-tests compare against the pre-stimulus CSD across penetrations. This paper does not say that, and its source (ref. 12) was not read. It is now listed as open, with two readings: against zero, or against the pre-stimulus CSD. These readings also apply to fig6b-figure-sink-l23 and fig6d-hole-csd.

**Still open:**
- The CSD and d' equations are images missing from the text, and there is no PDF of the main article under `paper/`.
- The latency curve fit and the cluster-based CSD test are only described in ref. 12 (Self et al. 2013). The paper also does not say what the bootstrap resamples.
- It is unknown whether the EBRAINS dataset contains the behavioural data, the receptive-field mapping and the example penetration of Figure 2. That is for whoever runs the attempt to find out.

All the paper's main findings have a claim, and every claim comes from this paper.

**Ready:** true. The entry is recorded under `checks`. Nothing is committed.
