The round 2 revision is finished. No recorded outcome changed, but three changes are proposed, so a third verification round is needed. The entry passes its checks, and both notebooks ran from a clean environment (34 and 32 min). Nothing is committed.

## Outcomes
The verifier was right that the paper fixes the order of steps (Methods 1.2.2): FOCUSS+ once per start, then GCV-FOCUSS+. The entry had said the paper left this open and used FOCUSS+ in every round. That is now corrected throughout and recorded as a departure from the paper.

I ran the paper's order at p = 0.5 and p = 1 in a new notebook, `paper_order.ipynb`. Three outcomes differ there:

| claim | recorded | proposed | result in the paper's order |
|---|---|---|---|
| `table2-time-constants` | partially reproduced | not reproduced | 0 to 5 of 12 values match in all 16 runs; 6 are needed |
| `table3-simulated-recovery` | partially reproduced | not reproduced | only the R2 part holds, in every draw |
| `table2-impulse-counts` | not reproduced | partially reproduced | the paper's ranking holds under the claim's seed, but no count matches |

- **Time constants:** this is the one outcome the verifier disagreed with, and I agree with its reading.
- **Impulse counts:** the verifier had agreed with "not reproduced". I propose the change because the same runs drive the other two. The evidence is weak: the ranking holds under 1 of 5 seeds at p = 0.5 and 3 of 5 at p = 1.
- **Figure 4:** all eight outcomes hold at p = 0.5. Participant 5's now rests on one of the two resampling readings. At p = 1, participants 5 and 6 would be partial.

## Added or corrected
- **Simulated-data check:** in the paper's order, this implementation passes at most 4 of 12 simulated cases at any setting tried. The failures may therefore be this attempt's, not the paper's.
- **Excess impulses:** these are partly explained, because our fits follow the signal more closely than the paper's do. Participants 3 and 4 still have about two to three times the paper's count when the fit is matched.
- **Clock check:** a measure of sustained movement supports the annotations in all 20 subjects, including 5 and 20. It is less firm against labels that are up to about 2 min early or late in one direction.
- **Identical annotation files (subjects 9 and 13):** noted as unremarkable, not recorded as a finding.
- **Smaller fixes:** the truncation count, the untested "harder to recover" sentence, the "24 of 24" claim, whether each kept fit converged, the effect of the 120-round fits, and finding 4 with its question to the authors.

## Not done
- **Figure 4 at p = 1** was run with one seed and one resampling, without the physical-stress part, because recovery is slow there. Four of its 24 arousal-model fits did not converge.
- **No new reader question**, since the verifier found no misreading in the claims file.
- **No critical-finding reviews to record**, since no finding is rated critical.
