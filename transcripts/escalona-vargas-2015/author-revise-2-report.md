I made the round-2 fixes and re-ran the entry. The verifier agreed with all 11 outcomes, so no outcome changed and nothing is proposed for round 3. The re-run passed and `python tools/entry.py check` reports 0 errors.

**Text corrected (from the verifier's section 2):**
- **high-speed-outliers notes:** these now name both pipelines with a top speed in 36 to 44 cm/s: the Hilbert-wavelet one under reading (b) at 36.3 cm/s, and the envelope one under reading (a) at 38.4 cm/s, whose distances are 14.3 and 20.4 cm.
- **The 7.2% figure:** cell 22 now computes the SNR at which T x SNR = 1, which is 8.40, and uses it for the shares and bins. With that cut-off 7.2% of sensors are above it, all with every window marked, and those between 6 and 8.40 have 94% marked. Cells 21 and 23, the fig5 notes and the round-1 response now say 8.40.
- **Summary (cell 72):** dropped "and dilation", since dilation is never compared with Table 1.
- **README, crossed-differ row:** now reads "Reproduced (mostly left-right reading b, no bootstrap filter)".
- **fig6a notes:** now say 38 of the 84 use the filter and 46 do not, and give the example as one of the 46.

**Outputs added:**
- **Cell 67:** now lists the combinations that still match when the artefact channels are kept, for fig4a and fig6b, and prints that they are the same ones as before. The notes now give the values this shows: 1.28 to 9.21 cm/s for fig4a, and Kruskal-Wallis p = 0.0006 for fig6b.
- **Cell 16:** now shows the dataset's `figure1.png` and `figure2.png`, so the orientation check is visible in the notebook. They show only axes and channel names, nothing about which way the array lies on the body.

**Record:**
- **Round 2 under `verifications`:** each claim's agreement, outcome, the verifier's reason in its own words, and my response.
- **Round-1 reason added:** a round-1 reason now includes the problem-1 point the verifier said was missing (ref 26 fitted its threshold on y(k) summed over the sensors).
- **Finding 1 (artefact channels):** lowered from major to minor, as the verifier suggested and recorded under the round's `findings`. No finding is rated critical.
- **Seed rule:** the verifier could not check that the claim's own seed decides the outcome. My response cites docs/protocol.md, Author, step 3 ("Say how much the seed matters"), which says so.

**Not done, and why:**
- **Array orientation:** still can't be settled from the data. fig5 and fig6b stay reproduced, marked as resting on +y up, with the +y down results in the notes and the question to the authors in finding 5.
- **fig6b under Tukey-Kramer:** the verifier noted that Tukey-Kramer alone would give only partially reproduced. The outcome stays reproduced, because the criterion accepts either post hoc test.
- **multidirectional-propagation:** kept `assumed: true` even though the verifier said the outcome depends on no assumption, because the counts come from the stated detection and orientation choices.
- **Still unchecked:** MATLAB `multcompare` tie handling, since MATLAB isn't available here, and the ref 27 surrogate rule.
- **No questions file entry:** the verifier reported no place where the claims file misreads the paper, so I added nothing to `questions/escalona-vargas-2015.yaml`.

Nothing is committed, as instructed.
