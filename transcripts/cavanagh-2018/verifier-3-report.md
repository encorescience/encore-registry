# Verifier report, round 3: doi:10.1016/j.clinph.2017.11.023, ds003490 v1.1.0

**I agree with none of the five proposed outcomes and would keep the verified outcome for each.** The numbers the proposals rest on are not in the re-executed notebook I was given. They appear only in its text, the record and, in part, the README. The printed outputs give the verified outcome for all five claims.

I did not re-run the notebook or download the dataset. By my count, the record has 35 claims: 23 reproduced, 8 partially reproduced and 4 not reproduced. Five carry a `proposed` outcome. Cell 151 prints the same 23, 8 and 4, with the verified outcome for each of the five.

## Outcomes

| Claim | Proposed | Agree? | My outcome | Reason |
|---|---|---|---|---|
| fig2c-off-habituation-years-dx | partially_reproduced | No | **not_reproduced** | Cell 73 prints rho = 0.39, p = 0.054, and 0.32, p = 0.132 without the outlier. Partial needs p < 0.05 over all patients. The proposal cites 0.40 and p = 0.048, which the main reading does not print. Its statement that every reading and check has p from 0.039 to 0.049 is also not borne out: the main reading, the kept cut recording (both 0.054) and ICA restart 2 (0.059) are above 0.05. |
| fig2c-off-correlation-frontal-midline | partially_reproduced | No | **not_reproduced** | Cell 79 prints Fz p = 0.054 and FCz p = 0.771. Partial needs one of them significant. The highest rho is at C5 (0.46), and the significant positive sites are C5 and PO7, so readings (a) and (b) fail too. |
| habituation-novel-only | not_reproduced | No | **reproduced**, fragile | Cell 82 prints no significant cluster in the main reading at Fz. Controls' standards have mass 72 against a threshold of 126, p = 0.111, and p is 0.097 to 0.116 over the four further seeds. Sign flips give p = 0.126. Reading (b) shows none either, so (a) and (b) agree and the tie-break is not needed. The cited cluster (1104 to 1374 ms, mass 323, p = 0.017) is not printed. |
| fig6c-on-correlation-falls | reproduced | No | **partially_reproduced** | Cell 134 prints Spearman 0.33, 0.34 and 0.16 under the claim's own seed. The last third is below the first without a steady fall, which is the partial case. The cited 0.45, 0.25 and 0.19 are not printed. Three of four further seeds are partial, and so are 87% of 100 further draws (cell 135). |
| fig7-midline-features | reproduced | No | **partially_reproduced** | Cell 148 prints midline higher in 2 of 4 contrasts under the claim's own seed, not 4. It is lower for ON, all novel trials (1.75 against 1.85%) and OFF, last third (1.67 against 1.70%). The further seeds give 4, 3, 2 and 2. |

## Checks on the analysis

- **Numbers and criteria.** The code for all five claims computes its values from the data and applies the criteria as written. I found no hard-coded result.
- **Claims file.** I found no misreading of the paper that affects these five claims. The fig6c-on criterion does not say whether Spearman or Pearson decides. The notebook uses Spearman and discloses this. Pearson would give reproduced in this copy (0.37, 0.20, 0.01).
- **What the proposals rest on.** No analysis choice changed in favour of a result. Each proposal depends on which run is taken as final, and the author had seen differing runs before proposing. I see no basis for preferring the run described in the text to the executed copy.
- **The own-seed argument.** I do not have `docs/protocol.md`, so I could not check the rule that the claim's own seed decides. If it does, it supports partial for both seeded claims in this copy.
- **The instruction-set fix.** Cell 1 shows the corrected setting in force (numpy `X86_V3`, OpenBLAS Haswell), yet this copy still gives the verified outcomes. The correction alone therefore does not explain the changes.

## How the copies compare

The last column comes from the text and record, and I could not check it against any output.

| Claim | Round 1 | Round 2 | This copy | Author's "final run" |
|---|---|---|---|---|
| fig2c-off-habituation (p at Fz; also decides the topography claim) | 0.048 | 0.054 | 0.054 | 0.048 |
| habituation-novel-only (controls' standards at Fz, p) | 0.052 | 0.111 | 0.111 | 0.017 |
| fig6c-on (Spearman by third) | 0.44, 0.24, 0.19 | 0.33, 0.34, 0.16 | 0.33, 0.34, 0.16 | 0.45, 0.25, 0.19 |
| fig7-midline (contrasts of 4) | 3 | 3 | 2 | 4 |

- **The two Figure 2C claims** sit on the threshold, and the copies split evenly. The supportable statement is that the outcome depends on the machine or run.
- **habituation-novel-only** is the strongest of the five proposals. In this copy the template rule (p = 0.015) and both ICA restarts (p = 0.016 each) give not reproduced, and the VEOG at 1 to 20 Hz has p = 0.051. However, the main reading is not significant in three of the four copies. I would keep reproduced and say plainly that the absence of a change is not firmly shown.
- **fig6c-on and fig7-midline** have weak support even by the author's own account. The printed results leave most seeds on the side of partial.

If the author's run does print the cited numbers, the criteria would give the proposed labels for that run. It would still be one run against others that disagree.

## What needs correcting

1. **The text and the executed copy are from different runs.** Cells 74, 80, 83, 136 and 149 describe results "here" or "in this copy" that the cells above them do not print. Cells 5 and 150 say the criteria give five other outcomes in this copy, but cell 151 shows they do not.
2. **The record has the same fault.** The `measured` values (0.40 and 0.33), the notes and the `proposed` reasons for these claims describe the other run. Some supporting statements also differ:
   - **fig6c-on:** squared amplitude is given as partial, but cell 134 prints not reproduced. The shares of further draws are given as 21 and 79%, but cell 135 prints 12% reproduced, 87% partial and 1% not reproduced.
   - **fig7-midline:** the VEOG check at 1 to 20 Hz is given as 1 of 4, but cell 148 prints 3 of 4. The template rule, squared amplitude and strict matching are given as 2 or 3, but cell 148 prints 4 for each.
3. **The mismatch goes beyond these five claims.** I saw two cases and did not check the rest:
   - The controls' change in voltage is p = 0.164 in cell 150 and the README, but 0.146 in cell 60.
   - The Figure 7 median is 27 in cell 143, but 29.5 in cell 141. Seeds + 1000 and + 2000 print not reproduced there, where the record gives partial and reproduced.
4. **Suggested remedy.** Withdraw the five proposals. Then either rewrite the text and record from this executed copy, or publish the executed copy that prints the cited numbers and have it reviewed. In both cases, state that these five outcomes change between runs on different machines.
