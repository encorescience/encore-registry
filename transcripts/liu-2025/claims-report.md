I've written `claims/liu-2025.yaml` and the quote checker passes it: 21 claims, 21 quotes, 0 problems. Nothing is committed. The only em dash in the file is inside a quote, copied as the paper prints it.

**Text read:** the version of record (open access, Europe PMC PMC12684006, flattened JATS) with its main text, Methods, figure legends and Discussion. The paper has no supplement, and no PDF was supplied. The flattened text had dropped Eqs. 1 to 3 (the contrast definition and the two K(T) models). I took them from the same record's JATS XML on Europe PMC and copied them into the opening comment. A quick model read that page and transcribed the formulas, and one coefficient of Eq. 2 doesn't match the usual form of that model. They should be checked against the version of record before anyone fits.

**Code:** the paper links no repository. It says the code "will be available on" DANDI 001541. Because I was told not to open the dataset's files, I read no code, so every open detail below is settled from the text or named as open.

**Claims:**
- 21 findings, all with quotes.
- 0 with statistics: the paper reports no tests and no intervals.
- 6 with expected values:
  - mean τc1: 0.31 / 0.36 ms
  - mean epi τc2: about 1.8 s
  - β: about 0.72
  - mean ρ2: 0.028 / 0.038
  - core 1/τc2: about 1/2 of baseline (permanent)
  - core 1/τc2: about 1/2 then 1/4 of baseline (transient)

  The tolerance is 10% throughout.
- 20 with criteria; only `fig1c-tau-c1-means` has none.
- The β claim can only be tested if the dataset holds the phantom recording.

**Details the paper leaves open, and the readings named:**
- **Synthetic exposure set:** every integer multiple of T0, or a log-spaced set.
- **7×7 contrast window:** sliding, or non-overlapping blocks.
- **SSD β′ ("mean K² at the first fitting timepoint"):** per pixel, or the field mean.
- **Fit options:** MATLAB defaults, as a standard choice.
- **R in "R > 0.95":** read as the correlation between measured and fitted K(T).
- **Vessel and parenchyma masks, stroke-core ROI boxes, OCT outlines:** no coordinates or thresholds are given. The paper's own are used if the dataset holds them; otherwise they're drawn here as assumptions. The OCT outline has two thresholds named: mean plus 2 SD of baseline, or 1.5 times the baseline median.
- **Thresholds I fixed myself for qualitative words** (each stated as an assumption):
  - A pixel is in the "reduced SSD region" when it is below half its baseline.
  - "Similar" 1/τc2 means within 10%.
  - "Not approaching zero" means ρ2 above 10% of the vessel mean.
- **"Beyond 3 h":** the mean over the later time points, or each time point.
- **"After reperfusion":** the 1.5 h measurement, or the minimum before 5 h.

**Missing from the paper:**
- Which mouse (the 17-week male or the 21-week female) had which stroke.
- Which mouse and session Figures 1 and 2 come from.
- Pixel coordinates for the example pixels and ROIs.
- Any statistics: every finding comes from one animal per stroke model.
- The SSD recording length is inconsistent: the Methods' contrast paragraph says 300 s, while Animal measurements gives 10 min (5 min during the stroke).
