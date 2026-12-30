I've written `claims/barzo-2025.yaml` and the quote checker passes it: 37 claims, 36 quotes, 68 statistical values, 0 problems. Nothing is committed.

**Text read.** I read the version of record (eLife, PMC11952751, the JATS text from Europe PMC): main text, legends of all figures and figure supplements, Tables 1 to 4, the Methods, and both supplementary files. Supplementary file 1 gives each patient's age, sex, region, hemisphere and surgery; Supplementary file 2 gives the spine counts of the six cells. There is no PDF, so I saw no figure panels. Two cells of Supplementary file 2 are garbled into dates and are not used. The paper links no code: its MATLAB and R scripts and the Fitmaster, NeuroExplorer and Origin steps are not published, so every method comes from the Methods, Table 4 and the legends.

**Counts.**
- **Claims:** 37. 36 have quotes; `supp2-spine-counts` is marked `inferred` because no sentence states those numbers.
- **Statistics:** 18 claims carry them, 68 entries in all. These are Kruskal–Wallis, Dunn, Mann–Whitney and t-test p-values.
- **Expected values:** 20 claims carry them, including every group mean in Tables 1 to 3. The tolerance is 10%, because the printed SDs are the spread across cells, not an uncertainty of the mean.
- **Criteria:** all 37 claims have one.
- **Claims of absence:** five, each judged on the paper's own test: F-I slope, morphology, the depth control, and the pathology controls for passive features and for morphology.

**Details the paper leaves open, with the readings named** (labelled O1 to O10 in the file header):
- **O1, resting Vm:** (a) a value the dataset stores; (b) the pre-step baseline corrected for holding current.
- **O2, input resistance:** (a) ΔV/I for each step, averaged; (b) the slope of the voltage–current line. The last 100 ms is used as the steady-state window, a standard choice.
- **O3, tau:** (a) the time to 63% of the steady-state deflection; (b) a fitted exponential.
- **O4, sag ratio:** the Table 1 values rule out peak over steady state taken literally. (a) (peak − ss)/peak; (b) (peak − ss)/ss; (c) Vpeak/Vss − 1.
- **O5, AP onset:** a dV/dt threshold of 20 or 10 mV/ms.
- **O6, AP half-width:** (a) all APs; (b) the first AP at rheobase.
- **O7, F-I slope:** (a) steps from rheobase up; (b) all depolarizing steps.
- **O8, adaptation:** an IPFX-style ISI index over (a) all sweeps with at least 3 APs or (b) the highest step.
- **O9, Dunn correction:** unadjusted or Bonferroni.
- **O10, series resistance:** if the dataset lacks it, the 331-cell set cannot be formed.
- **Other details named in individual claims:**
  - the denominator for the 36% of cells with a recovered soma;
  - the pair behind input resistance p = 1.88 × 10⁻⁶;
  - what "early stages", "childhood" and "adulthood decrease" cover;
  - the UMAP scaling and settings;
  - "cut" terminal segments;
  - whether unclassified spines count in the spine-type percentages;
  - the direction of "higher" resting potential;
  - which region counts to use (the Methods and Figure 1–S1D disagree).

**Missing from the paper:**
- **Burst firing:** the paper defines no burst and gives no denominator for "~10% burst firing". I named readings of my own; the claim may need blocking as `methods_underspecified`.
- **Separation thresholds:** the paper gives no measure of separation for the UMAP and no threshold for "a few exceptions" in the depth control. I chose a nearest-neighbour description for the UMAP and a threshold for the exceptions, and both are flagged as my choices.
- **Infant first- versus second-half-year comparison:** the asterisks showing which panels of Figure 2–S2 are significant could not be seen without the PDF.
- **Paper errors:** two sex-comparison p-values are printed as non-significant (0.34 and 0.2) but described as differences, so they are reported but not judged. The text cites Figure 6–S2 where it means supplement 3, and the Figure 6–S9 legend lists different age groups from the text. Table 1's infant sag SD of 0.87 is probably a misprint.
- **Dataset contents:** whether the dandiset holds the morphology, the spine labels, series resistance and soma depths is left for the author to find.
