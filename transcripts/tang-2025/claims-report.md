I've written `claims/tang-2025.yaml` with 26 claims. The quote checker passes: 26 claims, 26 quotes, 9 statistical values, 0 problems. Nothing is committed.

**Text read**
- **Paper:** the version of record, open access, from Europe PMC (PMC12202391): main text, Methods and figure legends. Supplement 2 (Tables S1 to S4) is in the same text file.
- **Supplement 1:** Supp. Figs S1 to S8 had no extracted text, so I read all eight pages from the PDF. I had to install PyMuPDF in a temp folder to render them. Every claim on those figures quotes the main-text sentence that cites them.
- **Main figures:** there is no PDF of the main article, so Figures 1 to 7 were read only through the text and legends.
- **Code:** `github.com/BUNPC/OCTBesselStalls`, commit 17dfa04. It is one zip with the MATLAB scripts Figure2.m to Figure7.m and FigureSupp.m, READMEs, and derived stall-o-grams. I read only the scripts and READMEs. From them the file takes the frame times (7.5 s OCT, 1.75 s Bessel-2PM), the fit settings (start points, bounds, weights), the bin widths, how Bessel bins are grouped into OCT bins, and the 0.3 and 0.1 stalls/min thresholds for high and low rate.
- **Dataset:** the dandiset lists 7 subjects and 12 files, so it is taken to hold the 12 healthy datasets. The stroke data are not among those subjects; their stall-o-grams are in the GitHub zip.

**Claims**
- 26 claims, all with quotes. 8 have statistics entries, 14 have expected values, and all 26 have criteria.
- 5 stroke claims are `data: elsewhere`, pointing at the GitHub zip. The other 21 are on the dataset.

**Details the paper leaves open, and the readings named**
- **OCT dataset count:** the Figure 2(b) legend says 13 datasets, the text and code have 12. Readings: the 12 paired datasets, or those plus the first 20 min of the 1-hour recording.
- **"Similar" curves in Figure 2(c):** no test is given. Readings: the curve stays inside the OCT mean ± SD band, or the 20-min values are within 10%. Also open: how the four down-sampled curves are averaged (per dataset first, or all pooled).
- **The 1-hour recording's shift and linearity:** the paper gives no measure. The criterion compares the share of the slow population with the 20-min OCT fit, and checks that the slow time constant is longer than 60 min.
- **t-tests per bin (Figs 3b, 4b, 7c, 7e, S4):** paired versus two-sample are both run.
- **Repeatability denominator:** Equation 4 cannot give values near 67% at the paper's incidences. Readings: capillaries that stalled in either period, in the first, in the second, or the adjusted total as written.
- **Fig 6c:** the code's "at least x stalls in either period" against the text's "in the first period".
- **Weighted log-rank (Fig 7a):** the weights are not named. Readings: Gehan-Breslow, Tarone-Ware, Fleming-Harrington.
- **"<10 s" and "<30 s":** read in bins, because durations come only in multiples of the frame time.
- **"~3%" plasma-only increase:** percentage points or relative.
- **Tests in Supp. Figs S3 and S8:** the paper names no test for S3 and does not say what S8's permutation and Fisher tests compare. Readings are listed for each.
- **Stroke durations:** Figure7.m drops each capillary's first stall. The Methods say stroke data were treated like the other OCT data, so all stalls count and the code's version is a variant.
- **Figure 5 values:** they are typed into the code, which has 46.92 where the text says 50% for OCT at one week. That is still within tolerance.

**Missing from the paper that some claims need**
- **Tests:** none of the paper's tests are in the code, and which bars or bins carry the stars in Figs 3b and 5 is not in the text.
- **Counts:** the code typed in the stroke total-capillary counts by hand; no other source has them.
- **Data likely not in the dataset:**
  - the 3 control mice (Supp. Fig. S4);
  - the branch-order annotations (Supp. Fig. S8);
  - the matching of capillaries across recordings, which the repeatability claims need.
