I've answered the round-1 verifier report. Two outcomes changed, and the entry re-runs cleanly: `tools/entry.py all` gives 0 errors and the notebook passes in 81 s. Nothing is committed.

**Outcome changes**
- **figs1e-spine-density-profile:** reproduced (resting on an assumption) → **partially_reproduced**, as the verifier gave it. I fixed the `local_maxima` plateau bug the verifier found, but the second maxima remain under the criterion's own rule (10 µm bins, any local maximum above half the main one):
  - RA: 0.444 at 50 µm, which beats the 60 µm bin by only 0.00005 and so is not the plateau artifact, and 0.258 at 120 µm.
  - AId: 0.682 at 90 µm.
  - A per-run averaged profile, which the verifier asked for, has the same extra maxima. Only the variants that depart from the criterion pass, so the prominence assumption is dropped.
- **genomics-kcnc1l-paralog:** blocked → **reproduced for the parts run here, resting on an assumption**. Following the verifier's problem 9, I tested it on NCBI Gene and RefSeq with reciprocal best alignments, the method the paper's Methods name, in ten species:
  - The three KCNC1L loci named in the legend are reciprocal best matches of each other and of a green anole locus.
  - No KCNC-annotated gene in zebra finch, canary, human, mouse, Xenopus or zebrafish aligns back to KCNC1L.
  - Each KCNC1L protein's best human match is KCNC1.
  - The species list is my choice, which is the stated assumption. Synteny and sequence gaps were not checked.

**Kept, with the disagreement recorded**
- **table1-passive-minor-differences** stays not_reproduced; the verifier would give partially_reproduced. The criterion only allows "partial" when the pattern of significance holds. As deposited it does not (40 C input resistance, p = 0.41), which the verifier also says. The cause, two input resistances stored at ten times their value, is already a finding about the data.

**Added or corrected**
- **Outputs the verifier asked for:**
  - every filled Fig.1G cell outside the labelled table: 12 cells in rows 2 and 3 only, so finding 9 now says twelve, not six;
  - the Fig.6B header rows, which confirm the −30 mV then 0 mV order;
  - the Dryad README text for the sheets whose reading was open;
  - the exact Mann-Whitney p for the 40 C spontaneous rate: 0.00019, the paper's 2e-4.
- **Helper fixes:**
  - The local alignment gap cost now matches BLAST (12 for a one-residue gap). Identities are unchanged; two local scores in the notes moved slightly.
  - The `two_way_anova` docstring no longer calls the Figure 3 design balanced.
- **Paper-side points now commented in the notebook:**
  - the XE991 t values;
  - the AUT5 p of 3.1e-11 against the printed 3.1e-12;
  - the 4-AP ±10.9%, which is an SD, not an SEM;
  - significant drug main effects in AId, where the Results say "trends, but no significant effects".

  The last two are added to the existing paper_inconsistency finding. Findings keep their order.
- **Fragile 4-AP washout:** the conclusion and notes for figs5-1 now say this part rests on 2 cells.
- **Records:** the notebook header, summary, entry README and record notes are updated to match. Round 1 is recorded under `verifications`, with 41 results in the verifier's words and a response for each.

**Not done**
- **No questions for a reader:** the verifier reported no place where the claims file misreads the paper. The "Welch's" label is the paper's own error, and the claims file quotes it correctly.
- **NCBI search not pinned:** NCBI Gene has no versions, so the KCNC1L test reflects NCBI as of today. The executed notebook lists every gene and protein accession it used.
