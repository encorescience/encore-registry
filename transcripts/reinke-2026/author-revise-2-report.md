The round-2 revision of `reinke-2026-01` is finished, and no outcome changed. Of the 58 claims, 36 are reproduced (including the added link claim), 16 partially, 5 not, and 1 is blocked. There was nothing to put under `proposed`.

I ran the full notebook twice, and both runs passed. They differ only in printed run times. The final entry check gives 0 errors. I compared the conclusions, the notes in the attempt record and the README table with the new outputs by script, and they match.

**Added**
- **Seed grid:** each claim now shows its outcome for all 25 combinations of preprocessing and simulation seed. Preprocessing seeds are behind all 24 seed disagreements. The simulation seed also matters in one claim, `table3-females-pattern-difference`.
- **Recomputing the criteria:** the notebook prints the two-group labels, the mean amplitudes, and each participant's own and best-other correlation. The criteria can now be recomputed from the printed output.
- **Power above 40 Hz:** this is now measured in all 294 analysed recordings, where before it was one.
- **The two largest mismatches with the authors' amplitudes:** I ran the ocular-component removal and the epoch rejection separately.
  - For sub-015 (words), the component removal causes the mismatch.
  - For sub-060 (emotional faces), neither step does. The odd value is in the authors' table, so this is now finding 11, a question for the authors.

**Corrected**
- **Critical finding:** it no longer credits the README's design with a 20% share of female faces, because the README gives no share. It stays critical, as the verifier agreed.
- **Link claim:** it is now described as a narrow pass and undetermined, because three of the five seeds fall below its 95% limit. Its assumption is also recorded.
- **Overstated or unsupported sentences:** I fixed these in the conclusions, the README and the round-1 record. The two-processor comparison is reduced to a warning, because no output shows it.
- **Round 2:** it is recorded under `verifications` with 58 results and the critical finding, each with a response.

**Not done**
- **Undetermined claims:** eight tested claims keep the first seed's outcome although most seeds give another. The README names them and says to read the totals with that in mind.
- **Manual steps:** the authors' manual choice of ICA components and peak correction are not described, so they could not be reproduced. They remain questions for the authors.
- **Reader questions:** I added none, because the verifier found no misreading of the paper.

Nothing is committed. The changes are in the attempt record and in the entry's README, notebook and `segregation.py`.
