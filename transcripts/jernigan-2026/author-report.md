## Report: jernigan-2026, attempt 02 (blind repeat)

The entry is at `entries/jernigan-2026/`, the record at `attempts/jernigan-2026-02.yaml`, and the handover package was built. `tools/entry.py check` reports 0 errors, and the notebook runs clean in 282 s. I did not see any earlier attempt on this paper.

### 1. Outcomes per claim

There are 45 claims: 12 reproduced, 5 partially reproduced, 13 not reproduced and 15 blocked.

| Claim | Outcome |
|---|---|
| data-s1-unit-link | Not reproduced (the criterion links by unit number, and that fails) |
| methods-unit-counts | Partially reproduced (wasp counts and set 1/2 unit counts match; sets 3/4 cannot be counted) |
| fig1-example-units | Reproduced |
| fig2a-other-categories-near-zero | Reproduced (sets 1 and 2 only) |
| fig2b-body-context-unit | Reproduced (t = 14.03 against 14.08) |
| figs4-body-context-population | Partially reproduced |
| fig2g-localization-set1 | Reproduced (45 / 33 / 11 against 47 / 35 / 11; rests on an assumption) |
| wasp-cell-count | Partially reproduced (33 set 1 wasp cells; sets 3/4 cannot be counted) |
| figs5-tip-of-shank | Not reproduced |
| fig3d-silhouette-si-correlation, fig3e-scramble-si-correlation | Reproduced |
| fig4a-strongest-trial-colored, fig4a-variance-wasp-higher | Not reproduced |
| fig4b-cv-wasp-vs-silhouette | Partially reproduced (right direction, \|t\| much larger) |
| figs3a-silhouette-selective-broad | Not reproduced (17.7% or 29.5% against 24%) |
| figs6b-scramble-lateral | Not reproduced (rests on an assumption) |
| fig4c-scramble-not-size-color | Reproduced |
| fig4d-scramble-si-declines | Partially reproduced |
| fig5c, fig5b, face-cv-subsampled, si-positive-units-face-variation | Not reproduced |
| lmm-face-population | Reproduced (F = 2.456; rests on an assumption) |
| fig5d-idiosyncratic-preferences | Reproduced |
| fig5e-neural-face-dimensionality | Reproduced (rests on an assumption) |
| fig5f-mantel, figs9-mantel-single-wasps, lp-relaxed-cutoff-mantel | Not reproduced (rest on an assumption) |
| scramble-mantel-null, mb-mantel-null | Reproduced as absences, but they show nothing because fig5f fails too (rest on an assumption) |
| fig2a-positive-si, fig2a-selective-units, figs3b, the five fig3c claims, scramble-coselective-also-silhouette | Blocked: metadata_insufficient |
| fig4f, both fig6 claims, figs10, set3-pigment, set4-pigment | Blocked: metadata_insufficient |

### 2. What was found about the dataset

I pinned version 0.261027.1550. The paper cites no version, and this is the only published one.

**Findings about the data:**
- **No unit selection or location (major).** The units table holds spike times only: 8072 sorted units against the paper's 1616 visually responsive ones, with no channel, depth or neuropil.
- **Unit ids renumbered (major).** Ids run 0 to n-1 in each file and are not the paper's unit numbers. For example, unit 365 of wasp 3 does not exist as an id. So for sets 1 and 2 I linked the preprint table's units to the dandiset by their selectivity indices. 96% of table units link this way.
- **Wasp 19's stimulus timing is unusable (major).** 2463 of 2464 onsets are the same time, after the recording ends.
- **Minor:**
  - The four set 4 files describe their stimulus table as "set 3".
  - Set 2 puts side wasps and side silhouettes in one category.
  - Sets 3 and 4 have 800 ms of grey between images; the Methods say 1200 ms.
  - Two set 1 files are missing a few trials.
  - One face's scrambles carry another face's name (649/659).

**Findings about the paper:**
- The body coefficients of variation in the preprint Table S2 cannot be reproduced from the dandiset, while its face CVs can. The dandiset's body labels match its images, and with those labels the face-over-body result of Figure 5 reverses.
- The preprint tables also include a recording (08Mar2022) and a wasp (Wasp 10) that are in neither the dandiset nor the Cell paper's counts.

**Assumptions:**
- **Link rule:** after the fingerprint match, a unit counts as linked if its front wasp SI agrees with the table within 0.05. fig2g depends on this rule.
- **Peak window:** 0 to 600 ms. lmm-face-population holds under this window only.
- **"Within 10%" in figs6b:** read as relative to the front wasp share.
- **Facial pattern space:** recomputed from the dandiset's aligned images by sorting pixels into the three wasp colours and running a PCA, in place of patternize. All Mantel outcomes and the face part of fig5e rest on this.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- How were the body means in Table S2 formed?
- Can the per-unit peak windows, and the set 3 and set 4 unit lists with each unit's channel, be published with the dandiset?

**Questions asked of a reader:** none.

### 3. Where the protocol was unclear or did not fit

1. **Blocked dependency.** The rule that a claim depending on a blocked claim is blocked too does not fit when the dependency can be tested only in part. wasp-cell-count can be counted for set 1 but not sets 3/4. I recorded it as partially reproduced, and let the claims that need only set 1 wasp cells use its set 1 result.
2. **Link claim.** Its criterion fixes matching by unit number, and no claim lists it in `depends_on`. I judged the link claim as written (not reproduced) and used the selectivity-index match for the other claims, as the protocol's link guidance allows when no identifier exists.
3. **Link threshold.** How strict a fingerprint match must be is not covered. Because it changes counts, I ran both rules and marked the affected outcome as resting on an assumption.
4. **Blocked claims with partial numbers.** It is unclear whether a blocked claim may point at an output cell. I pointed those with partial counts at the cells that print them.
5. **`measured` field.** The schema does not allow null entries when only some expected values can be computed. I left `measured` out for those claims.
6. **Absence claims.** scramble-mantel-null and mb-mantel-null are judged "under the reading that reproduces fig5f", but no reading does. I judged them under all readings and said the result shows nothing.
7. **Outside software.** Unclear whether a reimplementation of an outside R procedure (patternize) counts as an assumption or as `not_runnable`. I chose an assumption and marked every outcome that depends on it.
8. **Paper or data.** When a published table disagrees with data that are consistent with themselves, it is unclear whether the finding is about the paper or the data. I filed it as about the paper.
9. **Reading `paper/`.** The notebook reads the preprint tables from the repository's `paper/` folder. They are listed as an input under the preprint's DOI.
10. **Severity of wasp 19.** Events on different clocks are listed as critical, but here the values show the problem plainly. I rated it major.

### 4. Runtime and failures

- **Time:** about 1 h 20 min of the 5 h. The notebook takes 282 s and peaks at 8.1 GB of memory.
- **Fixed during development:**
  - Walking every stimulus image in a file during the first survey took 7.7 min; I restricted reads to the groups needed.
  - The population mixed model under the 0 to 600 ms window does not converge (the wasp variance sits at the boundary). A variant without the wasp term converges with the same F.
- **Substitutes:** mgcv and lme4 are not available, so the GAM is a regression spline and the mixed models use statsmodels.
- Nothing is left unrecorded.
