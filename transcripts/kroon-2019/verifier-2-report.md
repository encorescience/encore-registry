**Verifier report, round 2: Kroon et al. 2019 (doi:10.3389/fncel.2019.00315) on EBRAINS:H38T-5C2 v1**

The claims file has 27 claims, and the attempt record has 27 outcomes: 23 blocked (data_missing), 2 reproduced (fig4d, fig5c), 1 partially_reproduced (fig2h) and 1 not_reproduced (fig3g).

**1. Outcomes**

- **The 23 blocked claims:** I agree with all of them. Cell 14 shows the longest file is 80 s, no primary channel records current (so there is no voltage clamp), and no file or protocol mentions DHPG. Cell 3 lists only interneuron step files, and the dataset holds no immunohistochemistry. discussion-mc-mediate-inhibition depends on eight claims (claims file), and all eight are blocked.
- **fig2h-grm-in-sst, partially_reproduced (`assumed: true`):** I agree. Cell 27 shows (a) holds and (b) fails on GRM5 under every layer reading and both L1 groups. With exon-only CPM the outcome is not reproduced. The assumption is stated in the notes and deviations, and it is reasonable: cell 23 prints the release readme, which defines the CPM criterion as "intron and exon counts included", and the gene count recomputed from exon plus intron reads matches the release's count in 15928 of 15928 nuclei.
- **fig3g-grm-in-l1, not_reproduced (`assumed: true`):** I agree under the stated assumption, which is reasonable. Cell 30 shows GRM1 detected in 0.724 and 0.730 of nuclei. Under exon-only CPM the PAX6/LAMP5 reading meets the criterion, but narrowly: GRM5 is detected in 0.507 of 148 nuclei. Cell 30's by-donor output shows only one donor above one half (H200.1025, 0.788; the others 0.40, 0.438 and 0.0 with n = 1). So the alternative outcome is fragile as well as assumption-dependent. The record does not say this, though it changes no outcome.
- **fig4d-grm-in-pv, reproduced:** I agree. Cell 33 shows the criterion met under both CPM readings and both layer readings. Leaving it unmarked as assumed is right.
- **fig5c-grm-in-pyr, reproduced (`assumed: true`):** I agree under the assumption. Cell 36 shows 0.990 and 1.000 with exon plus intron counts, against 0.606 and 0.740 exon-only, which would make it partially reproduced. The assumption is stated.

**2. Sentences the outputs do not support**

- **Attempt record, fig2b-mc-depolarized notes:** "6 of them with broader spikes and slower firing and 4 of those with rebound spikes". In cell 11, one of the 6 cells outside the fast-spiking group, L2-3/2016_09_14_s3c1, has a 0.40 ms half-width, as narrow as the fast-spiking cells. It is in that group only because it fires at 66 Hz. So 5 have broader spikes. All 6 fire below 100 Hz, and the count of 4 with rebound spikes is correct.
- **Summary (cell 39):** "units and the step command check out". Cell 8 checks the step command against the recorded current in only 7 of 29 files and says the other 22 are "not shown independently".
- **Summary (cell 39):** "the counts of cells fit the paper's cell groups". The 15 L1 cells match. The L2/3 split is 8/6 at the notebook's own 0.45 ms cut and 7/7 only at 0.4 ms (cell 11). Cell 4 more carefully says "consistent with these counts but does not show that they are the same cells".
- **Attempt record, fig3g notes:** "GRM1 is detected in 72.4% and 73.0% of them, not below one half, under both readings". "Both readings" means the two groupings, but it reads as both CPM readings. Under exon-only CPM, GRM1 is at 0.199 and 0.128 (cell 30). This is ambiguous wording, not a wrong number.

Everything else checks against the outputs:
- the results conclusions in cells 28, 31, 34 and 37;
- the rest of the Summary;
- the README, including "not reproduced, reproduced and partially reproduced, in that order" and the run time of about four minutes (cell 38: 218 s);
- the other notes, including the fig5c ranges 0.58 to 0.75 (cell 36), the fig4d exon-only figures (cell 33), and "from deeper SST types", which follows from the L1-3 median of 1.4 against the all-layer median of 124.5 (cell 25).

Two statements come from the paper and not the notebook. The occipital tissue of Table 1 patient 25 matches the paper. The other EBRAINS dataset of this group, AXTS-EN0, I cannot check from these materials.

**Round-1 reasons:** the attempt record states them accurately and nearly in my words. Two small points:
- The same archive-check sentence is appended to every blocked claim. It is accurate.
- The reasons keep my round-1 cell numbers (29, 31, 33), which now point to other cells: 30, 33 and 36 hold those outputs. The responses use the new numbers.

**3. Round-1 points**

- **B1, CPM definition: resolved.** Exon-only CPM is run for all four claims (cells 25, 27, 30, 33, 36). The three outcomes that depend on it are marked assumed, and finding 6 asks the authors which counts they used. My round-1 expectation that fig5c would not change was wrong: exon-only GRM5 detection is 0.740 (cell 36), and the record correctly says so.
- **B2, weak criteria: forwarded to the questions file.** It is reported, not corrected, which is right. I cannot see the questions file.
- **B3, cluster pooling: resolved.** Cell 25 lists every GABAergic cluster with its marker, and the markers add to 4164 nuclei.
- **B4, layer dependence: resolved.** It is printed as a variant, and cell 28 states it.
- **B5: no action was needed.**
- **C, release used by the paper: still open.** Only the authors can settle it (finding 6).

What remains that bears on a conclusion:
- The outcomes of fig2h, fig3g and fig5c rest on the exon plus intron reading of CPM, which the paper does not define. The record states this.
- The exon-only alternative for fig3g is carried by one donor (cell 30).
- I did not download the Allen release, so I have not checked any CPM value independently. The 15928-of-15928 match of genes detected per nucleus (cell 23) is strong evidence that the matrices were read correctly.

**4. Critical findings**

No finding in the attempt record is rated `critical`. Findings 1 to 5 are rated major or minor, and finding 6 (methods_unavailable) has no rating. Nothing in the outputs points to a critical problem:
- cell 9 shows no recording deposited twice;
- cells 7 and 8 show the command current and voltage on the same clock;
- cell 9 shows file dates matching the overview.

Finding 2, the mismatched overview filename and holding current (cell 16), is rightly minor.
