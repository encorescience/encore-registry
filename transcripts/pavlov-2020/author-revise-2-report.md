The round-2 revision of `pavlov-2020-01` is finished and no outcome changed. It stands at 22 claims reproduced, 6 partially reproduced, and none not reproduced or blocked. The verifier agreed with all 28 outcomes and withdrew its round-1 objection on the beta Task by Load claim. I proposed no changes, so there is nothing for a third round to settle. The clean re-run passed (676 s), and the entry check gives 0 errors.

## Added to the notebook
- **Without the 12 participants whose marker timing is not established:** this reading now also covers behaviour, the evoked response, the topography and the reliabilities. Two behaviour claims would then be only partially reproduced, one of them by 0.1 in F, and their conclusions say so.
- **All 156 rows:** now shown for the evoked response and the topography. The record already said they were shown, but they were not; I found this while working on the report.
- **Each trial's own baseline, with the three `sub-038` artefact trials kept:** this shows that those trials caused the round-1 disagreements on topography and the Bayes factors, which my earlier reply had only inferred.
- **Sensitivity of the Task effects:** p is below 0.005 in 12 of 16 cleaning combinations for theta and in all 16 for alpha.
- **Singular alpha fit:** its p-values are now checked in two ways, and both agree with the result.
- **Table of readings:** for every claim, it lists each reading that gives a different outcome.

## Corrected
- **Summary:** it now names all 13 outcomes that change with the cleaning, or with the trials and participants used.
- **Two theta conclusions:** the Task effect and the by-task correlation now say plainly which readings do not reproduce them.
- **README and finding 5:** the README's baseline sentence now covers only the power outcomes. Finding 5 now says that the events files do describe the task codes.
- **R comparison:** I removed the sentence about a fit in R, because no output shows it.
- **Record:** round 2 is recorded for all 28 claims, along with the verifier's agreement that the duplicate recording (`sub-146` and `sub-149`) is critical.

## Not done
- **When the cleaning rule was fixed:** no notebook output can show that it came before the claims were computed. The notebook now says so and points to the transcript of my first run.
- **Singular alpha fit in statsmodels:** it still starts from my own optimum, as the verifier noted.
- **Other cleanings:** the evoked response, topography and EEG reliabilities were not computed under other amplitude limits or eye-artefact cleanings. The Summary says so.
- **Questions for a reader:** none added, because the verifier found no misreading in the claims file. Which baseline, components and epochs the paper used remain questions for its authors.

Nothing is committed or pushed.
