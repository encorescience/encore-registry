The round-2 revision is finished. The verifier agreed with all 39 outcomes, and none changed: 17 reproduced, 10 partially reproduced, 8 not reproduced and 4 blocked. I propose no changes, so no third round is needed.

`python tools/entry.py all entries/feyerabend-2026` passed in 34 minutes with 0 check errors. All earlier results came out the same.

## Corrected
- **FSI input resistance:** the failed test depends on one V1 cell, not two cells. With the paper's value for that cell alone, corrected p is 0.032 against 0.060.
- **Reconstructions (finding 2):** 23 of the paper's 45 are in the files and 22 are missing. The 24th file matches none of the paper's cells.
- **Dendritic type (finding 1):** it now adds that 95 Western files have no dendritic type.
- **`fig4e-exc-surface-correlations`:** now marked as resting on an assumption.
- **Adaptation claims:** the record now says `fig5b-adaptation` and `fig5d-burst-adaptation-correlation` rest on different measures.
- **Other wording:** I fixed the other sentences the report listed, plus the two round-1 reasons it wanted corrected.

## Added
- **The untraced V1 cell:** the paper's two values fit a line through steps the published code would leave out. A random pair would fit about 3% of the time, so this is suggestive, not proof.
- **Seven weakly matched cells:** I repeated the claims that use the matched labels without them. `fig5a-burst-order` would then be reproduced. I kept the verified outcome, because the criterion gives no ground for dropping matched cells.
- **Animal medians:** a full table shows that 5 of the 19 significant differences are lost.
- **Spikes under 1 ms apart:** the notebook now shows that this rule changes 28 values in 8 cells, not 11 files as written before.
- **Soma position:** it follows the paper's depths in the Goettingen files but not in the Western ones. The depth claims stay blocked, because the files don't say where zero is and only one of those cells is in V1.

## Not done
- The classification was not repeated without the seven weak cells or without the 1 ms rule. Only the `fig2b-aspiny-two-clusters` embedding was run without that rule.
- The earlier run mentioned in the `fig3d-ppv` note is still not in the notebook. The note says so, and it decides nothing.
- The M13G outlines could be layer borders but remain unidentified.
- I added no reader questions, since the verifier found no new misreading of the paper. The three on the hero sweep, time constant and fast trough are still open.
- No finding is rated critical, so round 2 has no `findings` review.
