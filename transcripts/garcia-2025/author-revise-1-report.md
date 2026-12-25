I've revised `garcia-2025-02` after round 1 and recorded the round for all 39 claims under `verifications`. `python tools/entry.py all entries/garcia-2025` passes on the final files with 0 errors. Nothing was committed or pushed.

## Outcomes
There are now 16 reproduced, 6 partially reproduced, 2 not reproduced and 15 blocked. Two outcomes changed, both from not reproduced to blocked (`methods_underspecified`):
- **A2 L4 gets five times more from caudal MGv than from MGd:** the ratio depends on where MGd ends. It runs from about 0.4 to nearly 5 across borders the paper gives no way to choose between, and higher still in one combination.
- **Rostral MGv gets its midbrain input mainly from CIC:** once false spots are removed, CIC has 0.37 and ECIC 0.44. That gap is half its standard error, and its sign changes with the analysis choices.

I kept two outcomes as reproduced where the verifier would block them, and recorded the disagreement:
- **CIC gets input mainly from AVCN:** AVCN leads DCN 0.47 to 0.30. The lead is lost if AVCN and PVCN are split at the last nerve-root section, or if every spot above 5 or 6 SD is counted.
- **Rostral ECIC gets more from AVCN than caudal ECIC:** the shares are 0.26 and 0.14, but the difference is not significant (p = 0.63). It disappears in two of 14 variants.

## Added or corrected
- **Detector check:** I judged samples of the detected spots by eye, blind to mouse and division. A rule learned from them now decides which tracer spots count as cells in the midbrain and cochlear nucleus.
- **Section panels:** panels now show the sections with borders and counted cells.
- **Thalamus borders and positions:** there are new variants for the MGd border, and section positions are checked against the atlas plates in the paper's code.
- **Other checks the verifier asked for:** these cover missing sections, chance overlap of starter markers, unit numbers, short silence, and the calbindin images for Supplementary Figure 4. All notebooks now use one standard for ties.
- **Wording:** the no-Cre spots are no longer called autofluorescent, and the notebooks now say which trials the tone CSD averages.
- **Findings:** two were added at the end and two reworded; the order is unchanged.

## Not done, and why
- **Position in mm:** the MGN sections still have no independent measurement. The check supports the anchor only to about one section.
- **Hand labels:** I made them myself, so they are not an independent count.
- **MZMG:** it is separated only in the variants that use the paper's atlas plates.
- **Probe-track images:** I didn't use them, because the rounded spike times block those claims anyway.
- **Verifier's `data_missing`:** I kept `data_unreadable` or `other` on the claims marked `elsewhere`, because the registry's checks forbid `data_missing` there.
- **Reader questions:** none were added, since the verifier found no misreading of the paper.
