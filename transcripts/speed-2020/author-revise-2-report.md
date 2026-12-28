The round-2 revision of `speed-2020-01` is finished, with every point in the verifier's report answered. The final `python tools/entry.py all entries/speed-2020` gave 0 errors, and the notebook ran in 37 s. Nothing is committed.

## Outcomes
No outcome changed and none is proposed, so there is nothing for a third round. The verifier agreed with all 50: 15 reproduced, 6 partially reproduced, 7 not reproduced and 22 blocked.

## Added outputs
- **Spike bin alignment:** every spike claim now shows its result with the bins one step earlier.
    - **`fig3d`:** reading (b) leaves tolerance (+0.33), as the verifier said. Reading (a) stays within it (+0.18), so the outcome holds. The alignment is now recorded as an assumption there.
    - **Other spike claims:** only the RS half of `fig3ef` fails under the shift, as the record already said. No other outcome changes.
- **Probe arrays:** only sessions 5 and 6 correlate between partners (0.57 and 0.61). For the other two pairs, shared trials are inferred from the gratings, and the text now says so.
- **Smaller additions:**
    - The range over the 12 passing windows of `fig3b` inside is printed (45 to 82%).
    - The script lines showing that its test runs on the outside data are printed.
    - The behaviour changes over trial positions now appear in the cell that finding 2 cites.

## Corrections
- The copied sentence on bin alignment is replaced by each claim's own numbers.
- The script's rise in hits is given as 26.1%, where the paper prints 27%.
- The `fig4` notes say that partially reproduced is a judgement, and that accepting one measure would give reproduced.
- The missing grating blocks (113 against 143), the pupil test wording, the 41% figure for the criterion and the scope of finding 9 are corrected.
- The remark about the bars of Fig. 7d is removed, as no output showed it.

## Findings
Finding 6, on the paired LFP sessions, goes from major to critical, as the verifier recommended. Its statement now says the evidence comes from the grating arrays.

## Not done
- **Questions for a reader:** I added none. The verifier found no misreading that changes an outcome, and the `fig3ef` quote was already asked about.
- **Questions for the paper's authors:** the files cannot settle three points, which stay in the notes and findings:
    - what a row of the spike and noise correlation arrays is
    - which LFP response window was used
    - which sessions the behavioural counts cover
