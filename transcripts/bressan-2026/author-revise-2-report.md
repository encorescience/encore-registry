No outcome changed and none is proposed. All 22 outcomes stay as the round-2 verifier agreed. The entry was re-run (`python tools/entry.py all entries/bressan-2026`: 0 errors, notebook passes in 135 s), and `check` passes on the final record.

**The verifier's main point: the cohort variant.** The verifier noted that sub-001 to sub-004 hold exactly the paper's 7 GENUS + 7 Control interpolated Stim series. The other 12 are every Stim series of sub-013 to sub-018, a Control-only cohort recorded in January 2026. I added the variant it asked for: keep the 7 + 7 and handle only that cohort's Stim apart (rows left out, an indicator, or the six mice left out). The notebook now also has a 16-reading table under this variant (new cell 44), and the cohort split in the fig2d spectra and fig2e series. Under this variant:

| Claim | As deposited (adopted) | Cohort Stim left out | Would give |
|---|---|---|---|
| fig3c-genus-stim-vs-baseline | 0.118, p = 0.050 | 0.167, p = 0.002 (0.130 to 0.183 over all 16 readings) | reproduced |
| fig3c-genus-vs-control-stim | 0.289 | 0.128 (0.105 to 0.142), below tolerance | partially reproduced |
| fig2d (0.05 Hz peak) | not reproduced | not reproduced under either Stim reading | no change |
| fig2e (Control fall) | -11.1% | -2.3%, still below zero | no change |
| fig3d-sex-vop-ns, drop, 30 min claims | | | no change |

I did not adopt this variant or propose changes from it. The paper's own Control results match those 12 series as deposited:
- The Fig 2D 0.05 Hz Control peak appears only in that cohort's spectrum, at 0.0495 Hz. The other 20 Control series have no peak near 0.05 Hz under any reading.
- The Control fall during Stim is -26% in the cohort and -2% in the other 20.
- The paper's GENUS minus Control difference at Stim (0.32) is near the contrast with the cohort (0.289) and far from the one without it (0.128).

So the Methods' "7 Control" count may be short. This reasoning is in the notebook, the deviation and the notes, and the question to the paper's authors (finding 10, item 7) now asks about these six mice. Round 3 will not run, since nothing is proposed. Two claims rest on this choice: fig3c-genus-stim-vs-baseline and fig3c-genus-vs-control-stim.

**Text corrected (report section 2):**
- **fig3b:** the Summary now gives -0.0455.
- **Dark frames:** "Most Stim series" is now "22 of 49". Finding 6 now says 22, 21 of them within the first 10 s, and one (sub-009, 2025-09-18) only at 92 s.
- **fig1e:** the Summary and README now say 0.26 to 0.32 Hz with Stim as the hour and 0.26 to 0.40 Hz with thirds.
- **fig3c-genus-vs-control-stim:** the conclusion cell now says 0.289.
- **Finding 1:** the cohort falls more as a group but not in every mouse (sub-018 is +0.031). The finding also now says the other 14 series are the paper's 7 + 7.

**Recorded:** round 2 is under `verifications`. All 22 claims agree, with the verifier's reasons, including its withdrawal of the round-1 synthetic "-6%" estimate, and my responses. No finding is rated critical, so the round has no `findings` entries. The verifier found no misreading in the claims file, so no question was added to `questions/bressan-2026.yaml`. Nothing was committed.
