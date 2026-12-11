I made the round-2 revision. No outcome changed. The entry ran cleanly with `python tools/entry.py all entries/zhu-2023` (1169 s), `check` gives 0 errors, and the conclusions match the new numbers.

**Outcomes**
- **methods-purkinje-count:** the verifier would rate it partially_reproduced. It stays reproduced, and I put partially_reproduced under `proposed` for round 3, giving the verifier's reason: the total of 249 is tested, but the split by region was fitted, not tested. The notebook now prints the split under every region reading.
- **Region reading b (the vermis site output-dominant):** I kept it as the adopted reading and recorded the verifier's objection on ed2ei, fig7b-ss and fig7b-cs. I added a reading d to every region analysis: the vermis site as conjunction, as the paper labels the 4.1/0.5 photostimulation spot, and the 2.5/3.0 site as lateral Crus 2. The deviation now quotes both passages. Under reading d:
  - Only ed2ei-functional-alm-input would change, because for the Sim1 files reading d is the same as reading a, under which every test holds.
  - fig7b-cs-no-selectivity is still not reproduced: the error-trial test is significant (P = 0.010).
  - All other region outcomes are unchanged.
  
  I kept reading b for two reasons. The recordings go 0.7 to 1.5 mm deep into a craniotomy the Methods list for lobules VII, VIII and IX. And under reading d the Purkinje cells per region come to 125, 74 and 50, against the paper's 103, 74 and 67.

**Added or corrected**
- **Fig5c conclusion:** the seed sentence was wrong. Under four of the five seeds the "abolished" part is met; what fails under all five is the comparison with control.
- **New finding (`finding-laser-missing`, major, added at the end):** 13 of the 161 task files with photostimulation trials have no laser reading. In 12 of them the laser trace is empty on every photostimulation trial; in the 13th, the single photostimulation trial has no pole times. These files drop out of the Figure 5 analysis, and its conclusion and notes now say so.
- **ed2ei laser pulses:** the description is now backed by an output: 10 pulses of 5 ms at 20 Hz, the last ending 454 ms after pole onset.
- **Smaller fixes:**
  - ed4c now has `assumed: true`.
  - The fig4 and ed8 notes now say 161 task files, not 183.
  - The README run time is corrected.
  - The 2.5/3.0 site is now labelled Crus 2 in the helper. All six lobules still have response-selective cells.
  - The finding about the laser scale is reworded to cover the 13 files with no reading.
  - The round-1 qualifiers "marginal" and "weak" are restored in the round-1 reasons.
- **Round 2 recorded** under `verifications`, including the verifier's agreement on findings 1 and 2.

**Not done, and why**
- **`versions` / `fixed_in` on findings 1 and 2:** not given. 0.230826.0140 is the only published version, so there is no later one to check.
- **Stale duplicate finding (the second fig5c `methods_unavailable`):** I deleted it. As a result, the three findings after it (old 13 to 15) are now numbered 12 to 14. Only findings 1 and 2 are referenced anywhere, so nothing points to the wrong finding.
- **`questions/zhu-2023.yaml`:** unchanged, because the verifier found no place where the claims file misreads the paper.
- **README timing:** it says about 18 minutes with 10 of streaming; the final run took 19.5 and 12. I left it, because any edit would force a fourth full run.
