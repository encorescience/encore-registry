## Round 2 revision: `fuentes-guerra-2026-01`

**Outcomes:** all 13 are unchanged and nothing is `proposed`. The verifier agreed with every outcome, rated no finding critical and found no misreading of the claims file, so I added no reader question.

**Run:** `entry.py all` passed on both notebooks, in 47 and 19 minutes. `entry.py check` gives 0 errors.

### What I added
- **Drift models on other trials:** all three models were refitted with the 1.2 s trials kept, and with the practice trials included. R-hat is now at most 1.02, down from up to 1.45.
    - **DIC order:** the drift-only model stays closest to zero in both. The reversed order the verifier saw came from chains that had not converged.
    - **Drift effect:** with the 1.2 s trials kept it is 0.340 against a bound of 0.341, so that variant sits right on the edge. The record says so.
- **Each cue side alone:** both sides decode significantly, but at different times. My earlier sentence that decoding holds within each side was too strong and is corrected.
- **Practice trials:** the paper says practice had no retro-cues, yet the files label those trials congruent or incongruent. This is now quoted in the notebook, the README, the record and finding 9.
- **Smaller additions:** the searchlight measure is recorded as a deviation. The notebook now shows where "neutral" occurs in the metadata and how often code 255 occurs.

### What I corrected
- The unsupported sentences the verifier listed. The gap in the response-time chi-square is now called unexplained.
- The two round 1 reasons it said were misreported, and two of my round 1 replies.

### What I did not do
- **`seed_sensitive` on the two Figure 3A claims:** not set. The protocol defines it by the five seeds, and all five agree. The share of draws that would change each outcome is shown beside it in the README and the notebook summary.
- **Most of the record values it flagged as mismatched:** kept. The last run printed them again; EEG values shift slightly in the last digit between runs.
- **Re-run after the last text edits:** I changed one sentence in `eeg.ipynb` (largest p "0.12", not "0.125") and the stated run times. No code changed, but the executed copy still has the old sentence, and the next `run` will execute everything again.
- **Seed +3000 of the drift model:** its shorter chains still reach R-hat 1.13 for some parameters. The effect there is 0.337, the same outcome.
- **Gap of about 1,100 to the paper's DICs:** still unexplained, because the authors' HDDM input table is not deposited.

Nothing is committed or pushed.
