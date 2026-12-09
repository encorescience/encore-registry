I've reviewed and corrected `claims/jones-2026.yaml`, and it is fit for an attempt (`ready: true`). Nothing is committed.

**Checker result:** `claims/jones-2026.yaml: 50 claims, 50 quotes, 82 statistical values, 2 problems`. Both problems are false alarms. The checker could not find `3e-06` and `2e-06` in fig5dh-rewards-overrepresented because the text prints them as "3.0 × 10 −6" and "2.0 × 10 −6". The values are correct and I kept them. All quotes match the paper word for word and the file passes schema validation.

To check what the criteria say about the paper's code, I cloned github.com/emilyasterjones/AeryJones_2025 at commit dfbbde1, the commit the file cites.

**Changes, by claim:**
- **fig1bd-task-learning:** removed a rule the paper doesn't give (mean above 50% on at least 8 of 10 days).
- **fig1gh-unit-yield:** "at least 12 units" didn't fit "dozens". The criterion now reads "dozens" as at least 24 and "hundreds" as 100 or more, and says these are readings of the words.
- **fig2bc-movement-local:** the Results say the decode jumps "most commonly to the opposite side of the maze", which the legends place at about 130 cm (same side about 100 cm). The criterion had accepted either distance; it now requires the main peak near 130 cm.
- **ed3bc-stable-over-days:** the paper doesn't say which days were tested. Days 1–20 and days 1–10 are now both readings, instead of days 1–10 alone.
- **ed3jm-decoder-robust:** replaced a made-up 20% threshold with the paper's own contrast: nonlocal coding is present in every mouse and more common during immobility than during movement.
- **ed6jn-mec-lfp:** removed "modestly", a word the paper doesn't use.
- **ed7cd-ca1-nonlocal-independent:** marked "less than half of bins" as a reading of "largely independent", since the paper gives no number.
- **fig4e-fewer-cofiring-pairs, fig4g-fewer-cospikes:** the Methods and the code differ on the co-firing window and the shuffle. Following the protocol, the Methods now decide the result and the code's version is shown as a variant; before, the two were equal readings.
- **fig5dh-rewards-overrepresented:** marked the 5% and 8-of-10 thresholds as readings of "almost never" and "largely".
- **fig5-opposite-side-reward:** added an open choice between raw shares and shares divided by chance, because the two reward segments differ in size and so in chance level.
- **ed9e-center-pauses:** the code counts center-arm pauses per condition and divides by the mouse's total trials. It also tests incorrect against correct, which explains the negative t without assuming anything. The code's measure and per-condition rates are now both readings; they can disagree whenever mice perform above 50%.
- **fig5m-more-nonlocal-after-correct, fig5m-logistic-accuracy:** the legend and the code match trial durations differently. The legend now decides and the code is a variant. "Even more prominent" on day 11 has no test in the paper, so it is reported, not judged.
- **ed10-bayesian-replication:** removed a made-up "7 of 10 tests significant" rule. The paper claims all effect directions replicate, so direction decides and significance is only reported.

**What remains open:**
- Supplementary Tables 1–3 are not in the text, so the post hoc and shuffled-model statistics behind several claims (fig5-opposite-side-reward, fig5bc-location, fig3fg-ventral-recruitment, shuffle-model-controls) can't be checked against the paper's numbers.
- Some findings have no claim: Fig. 2e (bouts are mostly local or mostly nonlocal) and the shuffled-model controls for the paired-reward and accuracy results. Writing a criterion for them would need a threshold the paper doesn't give.
- Some partial-reproduction rules and tolerances are the original writer's conventions, not the paper's. The ed5b 90% of sessions, the ed5c 20% overlap and the 10% tolerance on the 55.8% accuracy are examples; the lower bound of that last one is close to chance. I left them as written.

**Other:** `git status` lists untracked dotfiles and folders I did not create (`.bashrc`, `.vscode`, `scripts`, and others). I left them alone.
