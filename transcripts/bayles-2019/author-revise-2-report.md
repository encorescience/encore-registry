The round-2 revision of `bayles-2019-01` is finished, and no outcome changed. The verifier agreed with all 36: 19 reproduced, 3 not reproduced and 14 blocked. I proposed no changes, so no third round is needed. The full re-run passed with 0 errors, and nothing is committed.

**Corrected**
- **qPCR images:** the record said every panel has asterisks, but only 7 of 18 do. The images are now measured at full resolution with no lower size limit. Each panel has two bars with error bars and no points.
- **Western blots:** the sentence on which reading comes nearest to Figure 5B was wrong. The two nearest give apex p = 0.060 and 0.047, one on each side of 0.05, so the claim stays blocked.
- **Slc18a1:** the miss is now given under both readings, 15% over all samples and 34% in females.
- **Table 3:** the 10-mouse run is now called "close to" the paper's values, with the differences stated.
- **First and middle reads:** the README now says they map at the same rate only when the same bases are masked.
- **Wistar strain finding:** changed from major to minor, as the verifier suggested.
- **Evidence cells:** the qPCR, blot and sex-entry findings now point to cells that show their evidence.
- **Round-1 record:** I added two omitted parts of the verifier's reason on the right atrium and corrected my qPCR response.

**Added**
- **Mapping rate:** the archive served the missing read file again, so this now covers all 12 libraries: 97.29% mapped and 85.21% uniquely mapped.
- **Printed evidence:** the notebooks now print these items the verifier found without output:
  - the other analysis report's filter rule and its manifest description
  - the readme's sex counts
  - the RNA quality scores of the mice
  - the Pennsieve and Europe PMC searches
  - the run times
- **Round 2 record:** it covers all 36 claims. It has no `findings` entries because no finding is rated critical.

**Not done**
- The strain database refuses requests from Python, so its name for the strain ID is not printed. The notebook says it was looked up outside.
- I added no new reader question, because the verifier found no misreading of the paper. The earlier one about the right atrium is still open.
- Only the paper's authors can say which atrium was left out, what the DHPG detection limit was, and how the blots were measured. These remain as questions in the findings.
