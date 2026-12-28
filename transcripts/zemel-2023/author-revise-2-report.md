I've worked through every point in the round-2 report. The entry re-runs cleanly (`python tools/entry.py all entries/zemel-2023`: pass, 0 errors), and the conclusions match the new numbers. Nothing is committed.

**Outcomes.** None changed, since round 2 doesn't allow it. I agree with the verifier on both disagreements, so each now has a `proposed` change for round 3 to settle:
- **figs1e-spine-density-profile** stays partially_reproduced; proposed not_reproduced. The criterion says a second local maximum above half the main one makes it not reproduced. Both cell types have one: RA 0.258 at 120 µm, AId 0.682 at 90 µm and 0.599 at 110 µm, and the per-run average shows them too. The analysis behind this is the existing profile cell.
- **genomics-kcnc1l-paralog** stays reproduced; proposed partially_reproduced. The presence half holds. The absence half is untested: searching NCBI for genes annotated as KCNC cannot show that a gene is missing, and the paper bases absence on synteny and gap-free genome regions, which I did not repeat.

**Added**
- A new notebook cell, which the verifier suggested, tests the legend's other 12 KCNC1L loci by gene ID. Eight have a RefSeq protein, and all eight align best with a KCNC1L protein (scores 2120 to 2290; the best of any other Kv3 is 892). Chicken, mallard and hoatzin have no RefSeq protein, and the swan goose record is discontinued.
  - `zemel.py` has a new constant listing these loci and a new `gene_summaries` helper.
  - The record lists the new NCBI inputs.
- Round 2 is recorded under `verifications` for all 41 claims. For the claims the report didn't discuss one by one, I used its own sentence that everything else it checked agrees with the outputs.
- **Finding 1** (the Fig.4H sheet is a copy of Fig.4D) is raised from major to critical, as the verifier gave it. The round's `findings` entry records its reason.

**Corrected text**
- The Summary now says twelve stray Fig.1G cells, not six.
- Cell 8 now says two group sizes differ from Table 1, not three.
- The anole statement now says all three queries, not only the kakapo one, and notes that the anole support is weak (1006 to 1034 against a second best of 963 to 987).
- Finding 2 now says the two values were replaced by tau/Cm, and gives Table 1's mean as 129.08.
- The KCNC1L deviation now says the legend names KCNC1L loci in 15 species; only the species where it is absent are a choice.
- The KCNC3 "missing N-terminus" is now marked as not settled, because the global alignment starts at residue 1.
- README: the Table 1 row now says "ten times the value their tau and Cm give", the KCNC3 row marks the assumption, and the two proposed changes are noted.

**Not done.** No question for a reader was added, because the report names no place where the claims file misreads the paper.
