I've worked through all 11 points of the round-1 report and re-run the entry. The run passes in about 52 minutes and `entry.py check` reports 0 errors. No outcome changed, but the reason behind fig6e-marker-clustering is now different.

**Outcomes**
- **link-authors-deposit:** reproduced, unchanged.
- **data-scale:** reproduced, unchanged, still resting on the `unit_quality` assumption.
- **fig6e-marker-clustering:** still partially reproduced, now marked as resting on assumptions and as sensitive to the seed.
  - The two readings the verifier asked for change the picture. Across 34 runs the score now ranges from 6.63 to 19.18, and 6 of those runs meet the whole criterion, so the readings disagree.
  - I adopted the reading the paper best supports: the authors' own trial set, one value per marker (the vertical coordinate), and the session AUC as the mean of the fold AUCs (how the Methods define the neurons' decoding AUC).
  - Under that reading the score is 16.72 against 12.57 ± 1.257, with p < 0.001 and both kinds of mice present. It falls inside the tolerance under only 2 of the 5 seeds.
  - Another reading (authors' trials, x and y of the marker, pooled AUC) is inside the tolerance under 4 of 5 seeds. The notes say all of this.
- **The other 27 claims:** still blocked as data_missing.

**What I added or corrected**
- **The authors' trial selection.** I worked it out from their Zenodo deposit. They keep the trials flagged `auto_water`, use only trials with the 1.2 s delay, and leave out the first 10 trials of each session.
  - This matches the deposit's left and right trial counts exactly in 97 of the 106 sessions.
  - It gives the same 152 trials in the one session whose trial numbers the deposit lists.
  - The deposit's "jaw height" trace is the dataset's y coordinate (correlation 0.998).
  - None of these three rules is in the paper. I rewrote the paper finding about undocumented selection to say so, and updated the finding on the trial columns.
- **The authors' Google Drive embeddings.** A new cell shows the folder can be reached and lists session files. It has no DOI or version, so the protocol does not let me use it, and the 27 blocked claims stay blocked. The same cell now shows what `session_latents.pkl` holds.
- **The marker half of fig6-marker-vs-embedding-decoding.** It is now computed: a response-epoch AUC of 0.772 ± 0.007 for the better of jaw and nose per session, against the paper's 0.88. The claim stays blocked because its other half needs the embedding.
- **New checks.**
  - The decoder now agrees with scikit-learn to within 1e-7.
  - It is at chance on shuffled labels.
  - It is at chance before the sample epoch (AUC 0.506 for the jaw, 0.501 for the nose).
  - The notebook now prints the number of units in each major division (the smallest holds 160).
- **Text fixes.** I fixed the helper docstrings, the blocked-reason wording, and the double counting of nested area groups. I also refreshed the video-timing numbers from the new run.
- **The record.** It now has the round-1 verification: the verifier agreed on all 30 outcomes, and each claim has its reason and my response. The record rates no finding `critical`, so there were no findings for the verifier to review, and the verifier reported no misreading of the claims file, so I added no questions.

**Not done**
- **Restricting the run to the deposit's exact trials.** The deposit's trial groups are bare masks with no trial numbers. The reconstructed rule takes their place.
- **Per-session marker AUCs from `auc_delay_data_new.pickle`.** That file holds per-neuron AUCs only, and the paper does not print how many sessions or mice Fig. 6e uses.
- **Three-marker reading with the tongue.** I did not run this reading of the marker-vs-embedding claim.
- **Fewer seeds for two variants.** To keep the run under 60 minutes, two variant readings on the Methods' stated exclusions use the claim's seed only. These are the single-frame reading and the one-value-per-marker reading.
