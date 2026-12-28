The round 2 revision of `zhu-2026-01` is done. The verifier agreed with all 28 outcomes, so none changed and none is proposed for change: 22 reproduced, 1 partially reproduced, 5 blocked. The entry re-ran with 0 errors, and I checked the changed conclusions against the new output.

**Corrected**
- **Side preference:** the text said the shift from zero does not depend on the orientation used. It now says the shift holds at the two orientations compared, and names the 7 of 16 pen and orientation cases where it does not.
- **Contrast slopes per recording:** with neurons as the unit, only pen 2 stays significant. The text had called all three slopes "marginal".
- **Response onset:** now "about 90 to 110 ms", with the bin where the rise shows in each pen. This is also corrected in finding 4.
- **Finding 2 (shared spikes, still major):** it now says the Methods removed only spikes within 0.167 ms of each other. Coincidence in a 1 ms bin therefore does not show that the cleaning failed.
- **Smaller additions:** the unimodality result also depends on where the bins start, and the pen 1 bootstrap interval for the ownership slope includes zero.

**Added**
- **Results without the units that share spikes:** these are now in the notes and conclusions of the eight claims whose round 1 responses said they were there. The notebook also prints the missing p-values and a tolerance check for each affected number.
- **Values outside tolerance on that subset:** the four the verifier named are now stated. The new check found a fifth, the pen 1 4C-5/6 peak lag during nCRF stimulation (-3 ms against -2.5).
- **What that would change:** on that subset four claims would be partially reproduced: `fig3d-asymmetry-pen1`, `fig3d-pl-ncrf`, `fig5b-lc-inconsistent-sessions` and `glm-lc-asymmetry`. Their outcomes stay, because the claims are judged on all the deposited pairs, as in the paper.
- **Supporting outputs:** the notebook now prints the spikes of the neuron without a p-value (none in the window used), and shows how `layer_depth` is read in the cell that finding 5 names.
- **Round 2 record:** it is under `verifications`, claim by claim.

**Not done**
- **Critical findings:** no finding is rated `critical`, so there is no findings review to record. The round's description says so.
- **Questions for a reader:** I added none, as the verifier found no misreading of the paper that changes an outcome.
- **Still unresolvable from the deposit:** the mismatch in CRF pair counts per recording, and the supplementary files and figure images.
- **Commit:** nothing is committed. The changes under `tools/` were there before this run and I did not touch them.
