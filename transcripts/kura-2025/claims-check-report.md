**The file is ready for an attempt (`ready: true`).** No claim id was changed, and nothing was committed.

**Checker result:** `claims/kura-2025.yaml: 40 claims, 38 quotes, 46 statistical values, 13 problems`

There are no schema or quote errors. All 13 problems are "value not found": those p-values are in Tables S1 and S2, which are images. I read both tables and confirmed each value. I also checked the other values against the text, both tables and the main figures, which I downloaded from PubMed Central.

## Changes

**Shared header**
- **Exclusion rule:** added the paper's rule (four or fewer blocks left in a condition), which removed four subjects.
- **Equation 3:** added a square root that the flattened text drops. It changes the image reconstruction.
- **Equations 3 and 4:** named a size mismatch with equation 5, and the reading that resolves it.
- **Cluster test:** added the reading the paper itself describes, a critical t for each map.
- **Medial channels:** cited the Methods sentence that supports the definition.
- **Paper's inconsistencies:** the HD ROI regions add up to 49, not 50, and Table S2 has two slips.
- **Findings left without a claim:** listed the HbR maps and some supplementary tests.

**New claims**
- `fig4-33mm-more-pruned-than-19mm`
- `fig5-medial-deactivation-stronger-incongruent`
- `fig5-hd-better-localized`

**Statements reworded to match the paper**
- `fig7-congruent-right-lateralized`: "similar" is now "more uniformly bilateral".
- `selected-19mm-share`: dropped "about half", because one count is 5 of 17.
- `fig1-hd-more-sensitive`: dropped "over the prefrontal cortex", which the cited sentences do not say.

**Statistics, sources and expected values**
- `fig5-incongruent-both-arrays-activate`, `fig5-congruent-hd-activates` and `fig6-hd-lateral-activation-medial-deactivation`: removed p < 0.05, which is a masking threshold and not a result.
- `fig5-congruent-hd-activates`: the source now also cites the Results paragraph.
- `figs8-image-hbr-right-hd-greater`: added the four left ROI means.

**Criteria**
- `table1-performance-arrays-similar`: added a rule for when several or no readings match Table 1.
- `fig7-channel-incongruent-greater`: now also judges the "none significant" part of its statement.
- `fig5-incongruent-medial-deactivation`: its measure is now marked as the file's own reading.

## Still open
- **Rejected blocks:** the paper does not list them. The two claims on available blocks can be tested only if the datasets record them.
- **Single-block values:** the paper does not say how they come from a GLM that gives one response per condition. Most amplitudes depend on this.
- **Missing settings:** details of the cluster test and the image reconstruction are not given, nor are the units of the sensitivity matrix.
- **Map claims:** the paper judges these by eye, so their measures are readings, labelled as such.
- **ROI channel names:** I did not refit them to the array designs. The counts per side match the Methods, and the dots in Figure 3 decide.
