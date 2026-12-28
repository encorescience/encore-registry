I've written `claims/scala-2021.yaml`, covering both datasets. The quote checker passes with no problems: 46 claims, 44 quotes, 0 statistical values. Nothing is committed.

**Text read.** The version of record from Europe PMC (PMC8113357, CC BY): main text, Methods, figure legends and Extended Data figure legends. No PDF was supplied. The text does not include Extended Data Tables 1–2 (t-type descriptions) or Supplementary Files 1–3 (morphology and trace galleries, feature dot plots, the morphometric feature list). These are descriptive, and no claim rests on numbers found only there, so nothing a claim needed is missing.

**Code read.** github.com/berenslab/mini-atlas at commit 3bf98a5, the same commit the earlier reader used. While reading it I saw the outputs the notebook prints for the 34 °C cohort (family counts, the 175 layer 5 cells, the 184 cells with features, the feature rankings). That was before writing any criteria, and the opening comment says so.

**Claims.** There are 42 findings plus 4 links back to the paper's published tables. All 46 have criteria; 44 have quotes (the two links without one need none). 16 have expected values with tolerances, and 0 have statistics, because the text reports no test whose result is a finding; the only p-value is printed inside Extended Data Fig. 6i.
- **Datasets:** 31 claims rest on 000008, 7 on 000035, 1 on both (temperature change in layer 5 Sst t-types), and 7 on data held elsewhere (sequencing and morphology).
- **Data used:** 23 use the dataset alone, 16 need outside inputs, 7 use data held elsewhere.
- **Ids:** the 000008 ids are kept, and the four findings 000035 listed under other ids now use them; the opening comment gives the mapping.
- **Replaced:** 000008's placeholder claim for the 34 °C data is replaced by 000035's claims on the 34 °C data, with criteria rewritten from the code.
- **New:** four claims, on Sst Pvalb Calb2 lying between Sst and Pvalb, the depth of Lamp5 Lhx6 cells, chandelier cells in Pvalb Vipr2 types, and depth segregation in the morphology t-SNE.

**Correction to the earlier 000035 file.** Its criterion for the 34 °C IT/ET overlap said it ran "as its code does it". The code applies no classifier to the 34 °C cells; it only draws two scatter plots (Extended Data Fig. 6f, g). The criterion now names its readings as the reader's.

**Details the paper leaves open, and the readings named:**
- **Excluded cells:** the Methods leave out 5 cells; the code keeps them in some analyses (Fig. 3d, Fig. 5a, Fig. 5b). The Methods version is the main reading and the code's is a variant.
- **Fig. 4c t-types:** the code leaves out Sst Chodl and Pvalb Vipr2_2, the Methods don't. Both are run; the paper's counts of 50 t-types and 200 pairs show which one it used.
- **Reduced-rank regression:** the regularization strength is 0.5 in the Methods and 0.45 in the code, and the Methods log-transform four features where the code does three.
- **Feature block for the combined t-SNE:** the Methods say 16 dimensions, but they build 17 components and the code uses all 17. Both are run.
- **34 °C IT/ET overlap:**
  - (a) the Fig. 3d classifier run on the 34 °C cells;
  - (b) the same classifier in the two feature planes of Extended Data Fig. 6f, g.
- **"Prominent" AP threshold difference at 34 °C:** read as p < 0.05 and among the five smallest p. Two-sided as the legend says; the code's default test is shown as a variant.
- **34 °C count of cells with features (184):** either the cells with a feature row (the code's count) or the cells with all 17 features defined.
- **"In between" for Sst Pvalb Calb2:** read either from classifier fractions of at least 25% to each family, or from distances between mean feature vectors.
- **Vague words the paper gives no measure for:** "many", "continuous", "close to the boundary", "on the boundary", "consists of", "changed the most" and "stayed the same". Each criterion names its readings, and the thresholds are marked as the reader's, not the paper's.
