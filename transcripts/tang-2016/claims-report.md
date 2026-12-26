`claims/tang-2016.yaml` is written with 43 claims, and the quote checker reports 0 problems. I did not commit anything.

**Text read:** the version of record (PMC4712148), full text with Methods and tables. The article lists no supplement. The stored text drops the equation for the direction and orientation indices and garbles the others. I read all six from the publisher's XML of the same version, and the file's opening comment says so. I opened no figure images, as no PDF was supplied.

**Code:** the paper links none. The archive's description mentions sample MATLAB code, but it is one of the dataset's files, so I did not open it. It may settle some of the open details below.

**Counts:** all 43 claims have quotes, 7 have statistics, 41 have criteria and 36 have expected values. The two without a criterion are settled by their expected counts.

**Open details and the readings named**

| Detail | Readings |
|---|---|
| Response amplitude at 1%, 20% or 50% of peak | fitted rate itself; rate above the fit's baseline |
| Spontaneous period | 5 min grey before the noise movie; 1 s blanks around grating trials |
| Low-pass, spatial frequency | fitted peak at or below the lowest frequency tested; largest measured response there |
| Low-pass and high-pass, temporal frequency | fitted peak at the edge of the tested band; no 50% point on that side |
| Contrast gain scale | slope per unit contrast; slope per percent contrast |
| F1 in F1/F0 | sinusoid amplitude; modulus of the Fourier coefficient (half of that) |
| F0 at or below zero | absolute value of the ratio; unit left out |
| Rates below spontaneous in the direction indices | kept negative; set to zero |
| Units in Figure 10C to 10F | 49 band-pass; all 58 fitted |
| Transient index | window from stimulus onset or response onset; preferred flicker polarity or both pooled |
| R2 of the evoked against spontaneous line | about the mean; about zero; squared correlation |
| DS/OS cells in the Table 2 linearity median | those among the 92 fitted units; all nine |

**Missing from the paper**
- **Contrast types (Figure 7A to 7D):** no rule defines the four types. That claim is blocked as `methods_underspecified` unless the dataset or its code supplies one.
- **Undriven units:** no test is given for the 4 units that did not respond to gratings.
- **ON and OFF comparisons:** the Figure 10 group sizes are not given. The "comparable" properties have no printed test, so the general rule in the Methods is used.
- **Fits:** no parameter bounds or starting values are given.

**Where the paper disagrees with itself**
- Non-linear cells number 4 in Figure 6C but 7 in the text on Figure 11H.
- Mean C50 is 0.51 in the Results and 0.50 in the Figure 7F legend.
- Low-pass cells are 4 of 58 in the Results and 4 of 57 in the Discussion.
- Two units have evoked rates at or below spontaneous in the Results, while the Discussion places the 4 undriven units there.
