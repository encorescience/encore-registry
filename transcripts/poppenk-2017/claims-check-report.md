**The claims file for `poppenk-2017` is ready for an attempt.** I set `ready: true` and added the `checks` entry.

**Checker:** `claims/poppenk-2017.yaml: 31 claims, 31 quotes, 48 statistical values, 0 problems`, both before and after my edits.

Statements, sources, statistics and expected values all agree with the paper's text, so none of them changed. No claim comes from outside this paper. I also checked what the file says about the Princeton MVPA Toolbox's ridge fit and default scoring against the code at the pinned commit, and it is right.

**Main problem found:** Table 1 lists a second study block for the 30-pair recall manipulation set, on Day 3 in the testing room. The Methods text never mentions it, and the file had missed it.

**Changes, by claim**
- **Opening comment:** describes the Day 3 block and lists it among the paper's inconsistencies.
- **`trials-to-criterion`:** names the Day 2 test as the one counted, because the quoted sentence describes that test. Any Day 3 count is shown apart.
- **`criterion-visualization-scores`:**
  - Which test the recall manipulation scores come from is now named as open, with three readings: Day 2, Day 3 or both.
  - The localizer set's test is now placed during the anatomical scan, as the Methods say.
- **`phase5-below-full-recall`:** now uses all of those readings.
- **`localizer-five-targets-below-full-recall`:** now uses only the readings about which test passes count, since the Day 2 or Day 3 question concerns the other set.

**Still open**
- **Phase 6 against Phase 4:** the Discussion says memory was weaker than in the pre-reactivation test, but the Results report no such comparison. It has no claim of its own and stays a variant of the Phase 6 claims.
- **Classifier details:** the Methods defer to Poppenk & Norman (2014), which was not supplied. Voxel scaling before the classifier therefore stays open, with readings to run.
- **Figures:** no figure images were supplied, so panel letters rest on the text and legends, and no value was checked against a figure.

Nothing was committed or pushed.
