I've revised the attempt for round 2. The re-run ran every cell without error but took 62 minutes, over the 60-minute limit, so `tools/entry.py all` reports FAIL and wrote no clean-run stamp. Reads from the archive were slower than in round 2 (the file survey took 370 s, against 131 s). The decoding itself takes 45 minutes, so another run would have ended right at the 17:31 cutoff and I didn't start one. Every conclusion matches the numbers of this last run.

**The frame clock (verifier's main open point).** The verifier was right. Fitting the rate in both the first and the last 600 s, plus a time offset, shows that the 60 frames/s sessions really run at 60.00 frames/s. Their position frames are shifted against the spikes by a median of 0.27 s, so the round-2 rates of 60.01 to 60.09 were that shift, not a rate error. The 51 frames/s mice (Franklin, Lamarr, Payne) do run at 51.70 in both windows. The three sessions stored at 59 run at 60.00. Every session now uses a fitted rate and offset, and the whole entry was re-run with it.

**Outcomes.** None changed, as round 2 allows. With the corrected clock, four should change, and each is written under `proposed` for a third round:
- **ed3d (fragmented share):** not reproduced → reproduced. The days 1 to 10 readings (6.66% and 6.50%) fall within 7.2 ± 0.72; days 1 to 20 give 6.44%, just below.
- **ed3ghi (cell activity):** partially reproduced → reproduced. All three tests now have p ≥ 0.05.
- **fig5-opposite-side-reward:** partially reproduced → not reproduced. Neither difference is significant (Holm p = 0.104 and 0.091).
- **fig3fg (ventral recruitment):** not reproduced → partially reproduced, as the verifier argued.
  - The binned test passes under the code's own test rule (p = 0.0089) and on the paper's 500 µm bins (p = 0.038).
  - The criterion's model gives p = 0.60, but that fit did not converge and the result depends on 9 cells set to depth 0.

All other outcomes hold on the new numbers. Shuffle-model-controls is weaker but stays partial.

**Added or corrected as the verifier asked:**
- **Units in the dual-probe sessions (finding 1):** the verifier would rate this major unless a check shows the MEC units are in the files. I added three checks and kept it critical:
  - Lamarr's day-7 units match its day-8 MEC units as often as its day-9 units do: 155 mutual matches at r ≥ 0.8, against 154 for day 9 and 65 to 68 for other mice.
  - Fibre-tract electrodes hold as many units as CA1 electrodes.
  - Units on CA1-labelled electrodes far exceed the CA1 counts in the paper's Supplementary Table 1.
- **Frame rate (finding 3):** kept critical, which the verifier agreed with. The statement is rewritten to match the new clock fits.
- **fig5bc:** now marked `assumed: true`. The first-poke check the verifier suggested doesn't separate the two sides. The poke sequence does: on the low-x side a visit repeats the previous poke 90.5% of the time, against 50.0% on the other side, as a door-set sample arm that switches every ten trials would give.
- **ed4de:** each model is now fitted with five optimizers. Converged fits give p = 0.22, so it stays reproduced.
- **Unsupported sentences:** each is now backed by a printed check or explained in the notebook:
  - the two published versions hold the same files;
  - Payne, Curie, Lovelace and Noether are now fitted;
  - the fig3b seed values;
  - the ed4de convergence.
- **Questions for a reader:** two added to `questions/jones-2026.yaml`. The paper's Supplementary Table 2 states the Fig. 3g depth bins (the code's 500 µm bins). Several criteria also say Supplementary Tables 2 and 3 are unavailable, but both are in the paper's files.

**Not done:**
- ed6jn, the SWR share in ed5c and the ed10 parts are still not run.
- The verifier didn't address the 15 CA1 and SWR claims or ed10 one by one, so the round-2 record doesn't list them.

Untracked dotfiles and folders (.bashrc, .vscode, .idea, scripts and others) are in the repository root. I didn't create them and left them alone, but the workflow could commit them with my changes.
