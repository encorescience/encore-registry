I've handled all the round-2 points. No outcome changed and nothing is under `proposed`. The verifier agreed with all 25 outcomes: 10 reproduced, 15 blocked as too large. The entry ran clean with `python tools/entry.py all entries/mayama-2025`: both notebooks pass and the check reports 0 errors. The saved run matches the entry's current files.

**What I changed in reply to the report**
- **preferring-electrode-counts:** now marked `assumed: true`. Two new deviations say what it rests on:
  - the total counts the 32 stimulation electrodes as inactive, which gives about 993; over the recorded units alone the count is 255.7 and fails;
  - the code's rule for picking preferring electrodes (reading b). Under the rule in the paper's Methods (reading a), the means are 470.7 and 489.9 and fail.
  
  The result cell 29, the notebook Summary and the README row now name both assumptions.
- **Timing figures:** the 15 blocked claims' notes now quote the final run: PhiR 29.8 s, partition 110.9 s, exponents 3.49 and 1.49, 254 h of partition and 15.1 h of PhiR on one core, and at best 67 h on 4 cores. These numbers change from run to run: the run the verifier saw gave 94.0 s, 211 h and 57 h, and the record says so. The README no longer gives a number that changes between runs; it says "several tens of hours" and points to the notebook, which prints the estimate.
- **theory-shared-critical-mode notes:** the agreement is now "at most 7e-12 (Phi, 6.8e-12)".
- **"Exactly" in the Summary and README:** both now say the Figure 2 and 3 Source Data are recomputed to rounding (5e-5 relative for IQR and surprise, 4e-4 for the Fig. 3b to 3d curves). The Figure 4 and 5 sheets were recomputed only on six experiments, and sheet Fig4i is not reproduced there.
- **Cell 26 (PSTH):** it no longer says the paper's PSTH used all recorded electrodes. The output rules out the reading (b) preferring electrodes but cannot tell all electrodes from the reading (a) ones.
- **Cell 16 (shared clock):** it no longer says the contrast falls to near zero by +400 ms. EXP14 and EXP15 are higher there than at shift 0. The clock now rests on the rolled-label test, +1267 against -1432.
- **Round 2 in the attempt record:** for each claim I recorded that the verifier agreed, its reason in its own words, and my response. No finding is rated critical, so the round has no `findings` entries. The verifier agreed with the minor rating of findings 1 and 2.

The non-timing outputs of the re-run match the numbers the verifier checked.

**What I did not do**
- I added no new reader question. The verifier reported no new place where the claims file misreads the paper, and the denominator question is already in `questions/mayama-2025.yaml`.
- I left `tools/build_site.py` and `tools/site_assets/app.css` alone; they were already modified before this run.
- Some untracked dotfiles have appeared at the repo root (`.bashrc`, `.gitconfig`, `.mcp.json`, `scripts`, and others). I did not create them, and you should check them before the workflow commits.
