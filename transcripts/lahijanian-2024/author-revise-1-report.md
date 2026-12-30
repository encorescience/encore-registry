The round 1 revision of `lahijanian-2024-01` is done. The entry re-ran from a clean environment in 516 s and its checks pass with 0 errors. Nothing is committed.

## Outcomes
No outcome changed: 18 reproduced, 7 partially reproduced, 2 not reproduced, 0 blocked. The verifier gave the same outcome on all 27 claims, and the round is recorded under `verifications`.

## Added or corrected
- **Filter and cleaning (B1, B2):**
  - A new table gives each phase locking claim under all ten filter and cleaning combinations. 8 of the 20 claims keep the same outcome throughout.
  - The two "not reproduced" results are now described as failures under assumed settings, not plain failures.
  - The narrower band fits most of the paper's printed statistics best, but the comparisons between sets at rest fit better after dipole rejection. No combination matches everything.
  - Removing the same number of ICs at random also raises phase locking at rest, so part of the change after rejection comes from reduced rank.
- **Undershoot after the stimulus (B3):** time courses not tied to the stimulus "undershoot" in all 5,000 draws. The conclusion now says this "partial" is what the criterion gives by chance.
- **Latencies (B4):** I added a bootstrap and chance levels. The rise times are poorly fixed, and the data do not settle which set returns faster.
- **Missing spectra (B5):** the four missing filters were run after rejection. The three adopted outcomes stand.
- **Reading counts and score limits (B6–B8):** dB variants are now counted apart for every claim. The notebook also states the forced "partial" readings and the unequal spectral resolution.
- **Sources (B9, B10):**
  - An IC picked at random in each participant matches the named-region excess in about 2% of picks, and the parietal count in about 2.6%.
  - The low density in the default network is not clearly below chance.
  - A wider superior frontal region gives the same outcome.
- **Dataset checks (B11 and section C):**
  - All 35 files hold every IC, and none has a placeholder dipole at the origin.
  - The artifact-cleaning (ASR) cutoff shows no detectable link to diagnostic group or the main measures.

## Not done
- **Undershoot rule:** I put no question to a reader, because the verifier found no misreading of the paper. The weakness is in the criterion itself.
- **Order of decisions:** the notebook cannot prove when the main reading was chosen. It now says the claims file names those readings.
- **Event clock:** it is still not shown for 14 of the 33 recordings. Their weak 40 Hz response would explain that but does not prove the clock.
- **One-minute rest before the task:** it is not deposited, so it could not be followed up.
