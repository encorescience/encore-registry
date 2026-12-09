I finished steps 1 to 5 of the Author section and ran the handover (step 6). The entry is `entries/jernigan-2026/` and the record is `attempts/jernigan-2026-01.yaml`. `tools/entry.py all` passes with 0 errors and a clean run of 436 s. Nothing is committed.

**(1) Outcomes (45 claims)**

| Outcome | Count | Claims |
|---|---|---|
| reproduced | 14 | data-s1-unit-link, fig1-example-units, fig2a-other-categories-near-zero, fig2b-body-context-unit (t = 14.03, paper 14.08), fig3d, fig3e, scramble-coselective-also-silhouette, fig4c, fig4d, lmm-face-population (F = 2.36, paper 2.57), fig5d, fig5e*, scramble-mantel-null*, mb-mantel-null* |
| partially_reproduced | 4 | figs4-body-context-population, fig2g-localization-set1 (42 / 30 / 11 against 47 / 35 / 11), fig4b, figs3a |
| not_reproduced | 12 | figs5, fig4a-strongest-trial, fig4a-variance, figs6b, fig5c, fig5b, face-cv-subsampled, si-positive-units, fig5f*, figs9*, lp-relaxed-cutoff-mantel* |
| blocked (metadata_insufficient) | 15 | methods-unit-counts, fig2a-positive-si, fig2a-selective-units, figs3b, wasp-cell-count, the five fig3c counts, fig4f, fig6 ×2, figs10, set3-pigment, set4-pigment |

\* rests on the face-pattern assumption below (`assumed: true`). No outcome is seed-sensitive.

**(2) Dataset, assumptions and questions**

- **Version.** I pinned 0.261027.1550, the only published version; the paper cites no version.
- **Units tables (major).** They hold only spike times, for every sorted cluster: 8072 units, where the paper analyses 1616. There is no visually-responsive flag and no channel or position per unit, and the unit ids are not the paper's cluster numbers.
- **Linking units.** I matched the preprint tables' units to the dandiset's by their published SI values: 1031 of 1105 found, with front wasp SI agreeing for over 99% of them. 30 of the 35 set 1 wasp cells are found.
- **Sets 3 and 4.** Their wasp cells cannot be identified, so every claim on those sets is blocked.
- **Other data findings:**
  - EXP2_4_18: all stimulus onsets sit at the end of the recording (major).
  - EXP3_0_Pfus_11: the spikes end about 700 s before the stimuli do (major).
  - The set 4 files say "stimulus set 3" in their trial description (minor).
  - The scramble trials label a face `face_659_side_edit` where the front wasp trials have `face_649_side_edit` (minor).
  - Head-only faces are in four recordings, where the Methods say one (minor).
- **Paper finding.** The preprint Table S2 face CVs match the data exactly. Its body CVs look like body labels shuffled within face (28 of 30 cells fall inside the shuffle range). With the dandiset's body labels, which track the responses to each body's silhouette, the body CV is the larger in 19 of 30 cells.
- **Assumption.** The face-pattern space (patternize, Data S4/S5) is unavailable. I used a stand-in: k-means color rasters of the face region, then PCA.
- **Questions for the authors** (recorded as `methods_unavailable` findings):
  - Which patternize settings and which distance produced the face-pattern space?
  - Can the hand-picked per-unit peak windows be published?
  - The Table S2 body grouping is also raised in the paper finding above.
- **Questions to a reader.** None.

**(3) Where the protocol was unclear**

1. The rule that a claim depending on a blocked claim is also blocked does not fit parents that are only partly testable. methods-unit-counts and wasp-cell-count are blocked only for sets 3 and 4. I tested the set 1 and 2 dependents through the link claim, and blocked only the claims that count over all four sets.
2. The outside inputs could not be fetched: bioRxiv returns 403, and the PMC copy of the Cell supplement (including the R script) sits behind a reCAPTCHA. The `paper/` folder is gitignored, so the notebook cannot read it. I put the preprint CSVs in `entries/jernigan-2026/inputs/` with sha256 checks; the protocol does not cover this.
3. Matching units by summary values needs a threshold, and the protocol gives no guidance. I used 0.05 and also showed 0.02 and 0.1; at 0.1, fig2g would be reproduced.
4. When no reading matches, the protocol does not say what goes under `measured`. I recorded the first reading the criterion lists.
5. Two criteria have no partial clause (fig2g, figs3a). I applied the protocol's general definition of partially_reproduced.
6. scramble-mantel-null is to be judged "under the reading that reproduces fig5f", but no reading does. I used the first reading and said so in the notes.
7. There is no rule for an outside procedure whose output is unavailable (patternize). I treated it as an assumption with a stand-in, not a block.
8. Severity: a whole session whose onsets are visibly collapsed fits both "evident from the values" (minor) and "main analysis blocked" (major). I rated it major.

**(4) Runtime and failures**

The run took about 1 h 25 min (05:50 to about 07:15 UTC). The notebook takes 7.3 min with about 0.6 GB peak memory, and its outputs were identical across three runs. A few statsmodels mixed-model convergence warnings appear; the reported fits completed. Nothing was blocked for time.

The sandbox left untracked device files in the repository root (`.bashrc`, `.gitconfig`, `.mcp.json`, `scripts` and others). They existed before this run started and are not part of the attempt; I left them alone, so check the workflow does not commit them.
