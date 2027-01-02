The round-1 revision is done: no outcome changed. The verifier agreed with all 34, which stay at 21 reproduced, 4 partially reproduced, 6 not reproduced and 3 blocked. Both notebooks pass the clean run (47 and 55 minutes) and the entry check gives 0 errors. Nothing was committed or pushed.

## Added
- **Five registration seeds for all 60 participants.** No outcome depends on the seed. Left A1 duration mismatch negativity (MMN) has p = .041 to .047 and d = .565 to .582. Two seeds are in the main notebook and three in a new one, `registration_seeds.ipynb`, because one notebook would pass the 60-minute limit.
- **Every source claim under all four readings.** Three of the 27 outcomes depend on the reading:

| Claim | Adopted reading | Other readings |
|---|---|---|
| a1-pmmn-group-trend | reproduced | not reproduced with magnetometers |
| fig4b-a1-dmmn-left-reduced | reproduced, now labelled fragile | not reproduced with the time-course log, partial with magnetometers |
| table3-belt-means | not reproduced | partial with magnetometers |

- **Artefact removal.** Ten participants, eight of them schizophrenia-spectrum patients (FEsz), have an eye or heart electrode that no component matches. Without them the A1 duration reduction is no longer significant (p = .085 instead of .023). This is shown as a variant and decides nothing.
- **Scan dates.** Counting illness duration to the recordings' own dates would make table4-right-a1-duration-of-illness reproduced. I kept it as partial because the stored durations match the paper's Table 2 mean and the corrected ones do not.
- **PANSS scores.** They are the original scales the paper cites, so the dataset's key is mislabelled. This is a new minor finding, added at the end of the list.
- **Other outputs.** I added anatomy overlays on three T1 images, fit by group, and a variant with more accurate coil integration, which changes nothing.

## Corrected
- The header now says the adopted reading was not chosen blind, and what supports each part of it.
- The conclusions no longer hold failures that the template anatomy could explain against the paper.
- The reason for the three blocked claims is now the missing data, not the software.
- The summary that reached the verifier in round 1 is now removed from the handover copy. The record notes that round 1 was not fully blind.

## Not done
- **Comparison with Brainstorm:** it is not in the locked environment.
- **Volumes approximated from the T1 images alone:** FreeSurfer cannot be installed here, and it would not be the paper's method.
- **Questions for a reader:** none, as the verifier found no misreading in the claims file.

The second notebook's 55 minutes is close to the 60-minute limit, so a slow download could push a re-run over it. The verifier's re-run allows 80 minutes.
