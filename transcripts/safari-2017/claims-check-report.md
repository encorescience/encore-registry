The claims file is ready for an attempt (`ready: true`). I corrected 14 of the 34 claims and the header, and changed no expected value or tolerance.

**Checker:** `claims/safari-2017.yaml: 34 claims, 34 quotes, 12 statistical values, 0 problems`

I compared all 34 claims with the main text and the supplement, including the supplement's figure images. All expected values match the paper, no claim comes from outside it, and each main finding has a claim.

**Changes, by claim**
- **Header:**
  - Added a third trial count (5 to 12, from the Methods) and the use of 20 mW/mm2 light in part of the in vivo experiments.
  - Added two contradictions within the paper that the file had missed: pIPSC against uIPSC slopes, and depolarizing currents in the neighboring-cell test.
- **`fig1ab-2ab-example-pairs-in-vivo`, `fig4ab-5ab-example-pairs-slices`:** the criteria did not name the measurement details the Methods leave open. They now use the readings of the group claims.
- **`figs1-light-selective-spikes`:** the criterion now also accepts 20 mW/mm2.
- **`figs1l-light-spike-latency`, `figs2ef-chr2-expression-specific`:** the quotes did not support the whole statement, so I added the missing sentences. The second claim's source is also updated.
- **`pipsc-saturated`:** the statement was stronger than the paper, which says "seemed to be saturated" and "until about 60%". I corrected it, and the light intensities covered are now an open detail with two readings.
- **`figs3-ttx-blocks-pipsc`:** now notes that the paper does not give the mouse line.
- **`fig2f-pipsc-charge-in-vivo`, `fig4e-uipsc-decay-slices`:** removed a contradictory clause from the rule for partial reproduction.
- **`fig7-pv-suppression-example`, `fig8a-fs-activation-example`:** the way samples are formed now follows the same two readings as the Figure 8c claims.
- **The four `fig8c` claims:**
  - The reading limited to visually responsive directions has no basis in the paper, which applies that rule to cells. It is now a variant that does not decide the outcome.
  - The reason for using an unpaired test is now stated accurately.

**Still open**
- The paper does not say how the samples for the Figure 8c tests within each pair were formed. Only its authors can settle that.
- The Discussion says slice pIPSCs do not differ between PV and SOM, but the reported means imply that they do. Both are kept as printed.
- The main figures were not available as images. The single asterisk in Figure 4 is assigned to panel e from the reported means and SEMs.
- The Discussion's remark that pIPSC slopes were slower than uIPSC slopes has no claim, because the reported means contradict it. It is listed in the header.

I changed only `claims/safari-2017.yaml`, and nothing was committed or pushed.
