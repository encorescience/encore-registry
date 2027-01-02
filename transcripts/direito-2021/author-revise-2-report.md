## Round 2 revision of direito-2021-01

**No outcome changed, and I propose no changes.** The verifier agreed with all 20 outcomes. The re-run passed in 18 minutes, the checks give 0 errors, and no earlier number moved.

### New analysis
- **Sub-02's logs:** I found no swap. With the volume 4 s before the cue, all 20 runs follow their own log better than the other run's. For sub-02 that is 0.81 against 0.45 in NF1, and 0.75 against 0.02 in NF2. Its own logs also explain more variance in both runs, though that test is weak.
- **Where the "putamen" clusters lie:** only 13% (left) and 14% (right) of their voxels are in the atlas putamen. None of the ventral striatum cluster is in the atlas caudate or accumbens.
- **Effect on `fig7ab-putamen-active`:** in the atlas putamen itself, the 2OMI block mean is not above zero. The criterion uses Table 1's positions and does not name that region, so the outcome stands. The caveat is now stated in the notebook and the record.

### Corrected text
- **fig4:** the rise at the end comes from sub-03, sub-04 and sub-08, not sub-04 alone.
- **Ventral striatum:** the result depends on nearly every participant, not just sub-04.
- **fig5 peak and fig6:** the size of the target box is now listed as an assumption.
- **fig5 shape:** 22 s is the onset of the next block, not the last volume.
- **fig9:** the notebook now quotes what the paper says about its betas.
- **Smaller points:** I also fixed the README wording and runtime, the source of some p-values, and the processor claim. The unprovable sentence in fig6 is gone.

### Plots
I redrew the plots for fig2, Table 1, fig3, fig7cd, fig7ef and the ventral striatum, and added two for the new analyses. I looked at each one.

### Record
Round 2 is recorded for every claim. There is no `findings` block because no finding is rated `critical`.

### Not done
- **fig4 criterion:** it is still with a reader, in the existing question. The verifier found no new misreading, so I added no question.
- **Processor effect:** I did not measure it. The notebook now says it does not show the size of that effect.
- **Sousa et al. (2016):** I re-read the article's page and now quote its data statement. No notebook output shows this, and the record says so.
