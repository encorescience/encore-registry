I wrote `claims/abadchi-2020.yaml` with 37 claims, and it isn't committed. The checker finds every quote and reports no schema errors, but it still exits non-zero on six p-values. I confirmed those by reading. The paper prints five significant figures (e.g. 2.2193 × 10⁻¹⁰), while the checker only searches for four. I kept the exact values and left the checker alone.

**Text read**
- I read the version of record (PMC7096182) in full: main text, Methods and all supplement legends.
- No PDF was supplied, so I viewed the figure images on eLife's site for region groupings, region order and p-values printed in panels.
- I did not open the paper's source-data `.mat` files, or any dataset file beyond the Dryad title and description.
- The paper links no analysis code of its own, only third-party toolboxes, which I did not read.

**Counts**

| | Claims |
|---|---|
| Total | 37 |
| With a quote | 37 (none inferred) |
| With statistics | 18 (42 values) |
| With expected values | 9 |
| With a criterion | 37 |

**Conflicts in the paper, and what I followed**
- **Asymmetry index sign:** the Methods formula is reversed relative to the Results and Figure 5A. I followed the Results, where negative means activity before the ripple.
- **Optical band:** the Methods say 0.1–6 Hz and the video legends 0.5–6 Hz. The Methods come first and the other is a variant.
- **Unrestrained-sleep test:** p < 0.01 is impossible with four animal pairs, so two units of analysis are named.
- **Two-ripple bundles:** the printed error on the 62% (0.03%) looks wrong, so I used a 10% tolerance.

**Details left open, and the readings named**
- **Ripple threshold period in sleep:** whole recording, or NREM only.
- **Ripple threshold in unrestrained mice:** 2 or 3 SD.
- **Asymmetry index signal:** ΔF/F0, z-scored, or either with its minimum subtracted.
- **Peak search window:** ±200 ms or ±1 s.
- **Bundled-ripple threshold:** 2 or 3 SD, over the ripple's own trace or the whole recording.
- **Neocortical peak threshold:** 2 or 3 SD.
- **Up/down-state threshold:** 1, 2 or 3 SD, with 200 or 500 ms windows.
- **Optical-flow test sample:** iterations within one animal, or one direction per animal.
- **Condition comparisons:** the test is unnamed. I inferred an exact two-sided rank-sum test, because all five printed p-values are possible values of it at these group sizes.
- **Narrower choices**, such as the stripe regions and the interval-fit range, are named in their own criteria.

**Missing from the paper**
- There are no values for the number of SVD components, the baseline window, region coordinates or optical-flow settings.
- The rise-time test is not named; I assumed the paper's repeated-measures ANOVA.
- The claim of no delayed activation (`fig5s3-no-delayed-activation`) has no decision rule, so it may end up blocked.

**For the second reader:** where the paper gives no test, some cut-offs are my own reading of its wording. Examples are "almost all" as 8 of 9 regions, "most" as more than half, wave direction within 45° of lateral, and 10 ms bins for "continuum".
