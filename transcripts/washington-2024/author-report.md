The attempt on Washington et al. (2024) is finished and ready for verification. Of 40 claims, 1 is reproduced, 10 are partially reproduced, 5 are not reproduced and 24 are blocked. `entry.py all` passes with 0 errors, and `handover` has been built. I committed nothing.

## 1. Outcomes

"(A)" marks an outcome that rests on a stated assumption.

| Claim | Outcome | Main result |
|---|---|---|
| fig2a-fifteen-networks | Partial (A) | ACC and PCC-RSC-IC-Hpc have the two highest peaks; 9 of 15 labels found |
| results-top-three-midline-bilateral | Partial (A) | Holds against LAPC; RAPC not available |
| figs18-penetrance | Not reproduced (A) | 8 or 12 networks reached by all bats; paper 10 |
| tables1-tsnr | Not reproduced | Mean 46; paper 139.74 |
| fig3-correlation-counts | Not reproduced (A) | 8 positive, 3 negative, none after FDR; paper 24, 13, 10 and 6 |
| fig3-acc-pcc-rsc-connectivity | **Reproduced** (A) | Z 0.256, P 0.036; paper 0.303 |
| fig3-acc-lapc-connectivity | Partial (A) | Z 0.258, P 0.0013, fails FDR |
| fig3-strongest-correlations | Not reproduced (A) | Z 0.12 and 0.10; paper 0.48 and 0.41 |
| fig3-pcc-rsc-lapc | Partial (A) | Z 0.101, P 0.34 |
| fig3-midcc-amy-correlations | Not reproduced (A) | LAPC pair not significant; IC-SC pair has the opposite sign |
| figs23a-seed-pcc-rsc | Partial (A) | Z 3.59, 5 of 8 bats; paper 2.83, 5 of 9 |
| figs23b-seed-midcc-amy | Partial (A) | Z 2.97, 4 of 8 bats; paper 4.03, 7 of 9 |
| figs23e-seed-overlap | Partial (A) | Highest of the four overlaps, but 5 of 8 bats |
| fig4c-noise-activation | Partial (A) | Midbrain cluster, T 9.7 |
| fig4d-noise-deactivation | Partial (A) | Lateral cortex on both sides, T 7.0 |
| figs31-noise-deactivates-auditory-cortex | Partial (A) | Mean −0.129%, 5 of 6 bats, in a circular ROI |
| results-hippocampus-most-networks, results-cingulate-most-cortical, fig2b-dmln-node-overlap, figs6-s7-s12, figs9-s13, figs25, figs26, figs30c, fig4d-networks-overlap-deactivation | Blocked, `data_missing` | Region delineations not deposited |
| fig3-rapc-no-connectivity, fig3-dmln-left-over-right | Blocked, `data_missing` | RAPC needs Bat 4 |
| figs27, figs28, figs29, tables3-jackknife-dmln-lapc-robust, tables3-acc-lapc-survives-fdr | Blocked, `data_missing` | Eight of nine jack-knife runs need Bat 4 |
| figs31-echolocation, figs33 | Blocked, `data_missing` | Recordings not deposited |
| fig3-dmln-auditory-networks, fig3-left-networks-not-interconnected, fig3-icsc-bghpclac-connectivity, fig3-cgcn-mgb-negative, figs23cd | Blocked, `other` | A needed network did not emerge in this ICA |
| figs24-seed-occipital-control | Blocked, `other` | Depends on figs23cd |

## 2. Dataset, assumptions and questions

**Problems in the dataset** (same images in all three snapshots):
- **Missing runs:** the rest run of Bat 4, the noise runs of Bats 3, 7 and 9, and all echolocation runs.
- **Missing references:** the study template and the region delineations.
- **No stimulus onsets:** the noise runs last 32 s longer than their blocks, and where that time falls decides the sign of every contrast.
- **Not raw:** the noise runs are already realigned, resampled and masked, though the dataset is labelled raw.
- **T2 scans:** sub-2's axial and coronal labels are swapped, and sub-6 has one image under both names.
- **Voxel sizes:** ten times too large in the headers.

**Assumptions:**
- **Normalization:** rest runs are placed by their headers alone.
  - A variant with a nonlinear step finds a different nine networks and would change four outcomes. ACC with PCC-RSC-IC-Hpc would become partial, and ACC with LAPC would become reproduced.
  - I chose the main version after seeing both.
- **Network labels:** a label counts as found if its peak lies within 1.5 mm of the paper's position and the map is at least 1 there.
- **Seed size:** 4 mm is read in header units, which is 0.4 mm of tissue.
- **Noise timing:** the first block starts after 16 s of silence.
  - The data favour this by about 10 and 17 log units over the two timings the claims file names. Bat 4 supplies much of the first margin.
  - Under either of those timings all noise effects reverse, and fig4c would be not reproduced.
  - I made this test after seeing the reversal.

**Questions for the paper's authors** (seven recorded as findings):
- the noise block timing
- where the template and delineations are
- the GIFT settings and labelling rule
- the map thresholds
- the seed size, Z method and ROI positions
- the group model and cluster threshold
- how tSNR was computed

The record also notes that the accession the paper cites, ds005229, is not publicly readable.

**Questions to a reader:** none.

## 3. Points where the protocol was unclear

1. **A network that fails to emerge.** No blocking reason covers this. I used `other`, or `data_missing` where the paper says the network needs Bat 4.
2. **Depending on a blocked claim.** figs24's own criterion could still give partial, but the rule blocks it. I followed the rule and recorded the result.
3. **A criterion that is only half testable.** For the midline claim I used partial, and the notes say the tested half holds.
4. **Data favouring a reading the claims file does not list.** This is the noise timing. I adopted it as an assumption and showed the file's two readings.
5. **`measured` when one expected value cannot be obtained.** I left it out for fig3-midcc-amy and gave the numbers in the notes.
6. **Severity of the T2 label problems.** The examples suggest `critical`, but the definition requires that nothing in the files shows the problem. The headers and checksums do, so I used `major`.
7. **Choosing between variants after seeing both.** The protocol does not say how to handle this. I disclosed it in the notebook and the record.
8. **Seeds inside third-party tools.** The protocol does not cover these. I fixed the registration seed and noted the earlier variation.

## 4. Runtime and failures

- The final notebook run took 1,093 s (about 18 minutes), above the ten-minute aim and within the limit. The work ended around 16:00 UTC, before the 17:35 cut-off.
- ANTs ignored the seed I had passed, so the variant changed between earlier runs. After the fix, two full runs gave identical values.
- My first noise timing test used a response shape that was too slow for these data and could not separate the timings, so I replaced it.
