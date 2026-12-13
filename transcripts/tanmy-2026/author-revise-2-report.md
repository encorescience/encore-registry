Round 2 is addressed. No outcome changed and nothing is proposed for a third round. `python tools/entry.py all entries/tanmy-2026` passes with 0 errors and the notebook ran in 485 s; apart from two timing lines, the outputs match my first run of the revised notebook. Every conclusion, the README and the record now match those numbers.

**Outcomes:** all 26 stay as the verifier agreed: 6 reproduced, 10 partially reproduced, 8 not reproduced, 2 blocked. The new analyses the verifier asked for give the same outcome in every case.

**New analyses:**
- **fig2b, DNQX windows (R1):** the notes now say the outcome rests on the one clean window, sub-22-018-1, which only just meets reading (a). I added a check that doesn't use the authors' windows: the second response in each of the 3 distinct full AMPA-DNQX traces, compared with the first. It gives ratios of 0.26, 0.30 and 0.39, so reading (a) holds in 3 of 3 and reading (b) in none.
- **Areas (R2):** this explains the round-1 mismatch. The authors' Prism files hold two area values. Their peak area matches the area here (median ratio 0.999, 64 of 72 within 10%). Their total area counts the distance from the baseline over the whole recording, below it too, and I reproduce it (median 1.001, 72 of 74). Both are now variants for every area claim. The total-area version shows no decline with age (NMDA 98.4, 78.4, 83.4), so it cannot be the paper's area. With the authors' own peak areas, the fig4 P14 condition fails; I recorded this, but those values exist for only a subset of files.
- **Noise floor (R3):** a variant subtracts what the amplitude measure gives on the pre-drug frames alone. NMDA P21 then falls within tolerance (2.18%), but P7 and P14 do not. AMPA (fig2d) and DHPG (fig3d) have no mean within tolerance. All three outcomes stay the same.
- **AP count (R4):**
  - The 92 rejected low-rate groups are regular 3 to 5 Hz trains, all from the October 2024 cells, a protocol the paper doesn't describe. Five of the other rejected groups are 50 Hz trains with missed pulses.
  - The notebook now prints the extra and missed pulses in each accepted train.
  - In 24oct24-01, each pulse is a square step followed at once by a smooth depolarization. The authors' blanked copy removes only the step, at 17 pulses, so every crossing stays. Whether these very early crossings are action potentials can't be settled from the data. The notes say so, the variants that drop them show how much the result depends on it, and the question to the authors is extended.

**Corrected text:** the seven sentences the verifier flagged in the notebook and record (fig1h, fig2-ampa-pairwise, fig3-dhpg, fig4, ampa-declines, finding 1 and the README), plus the README run time, now "about ten minutes". The fig3-dhpg notes now say the criterion has no "partially reproduced" clause.

**Record:**
- Round 2 is recorded under `verifications`: the verifier's view of each claim in its own words, and its review of findings 1 and 2, which it agreed are critical. Finding 1 now names the fifth pair of duplicates, which differ only in age day within one age group.
- I raised finding 14 to critical, as the verifier rated it, because sub-22-017-1 and sub-22-017-2 hold one recording deposited as two. The verifier gave that rating outside the review it was asked for, so the round-2 entry records it as not agreeing with the old rating. Until a later round reviews it, the site may not show it as critical.

**Not done:**
- I added nothing to `questions/tanmy-2026.yaml`, since the verifier found no new place where the claims file misreads the paper. The earlier question on fig2-ampa-residual-p21 stands.
- The five 50 Hz trains with missed pulses are explained but not added back into the AP analysis.
- Nothing is committed, as instructed.
