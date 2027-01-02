There was one question, and the claims file did not change.

**`fig6b-conflict-opa-ppa` (and the 16 claims listed with it): should codes 12 and 14 be exchanged in the header?** No, because the header matches the paper:
- **Figure 2:** as published, panel 12 is left door, turn right, and panel 14 is right door, turn right.
- **Results text:** conditions "7 and 10" are consistent and "8 and 9" inconsistent. So text 9 is left door, right turn, and text 10 is right door, right turn.

If the movies show the opposite sides, the authors' files disagree with their own figure, and the claims file has not misread the paper. No claim needs to change in that case either:
- The criteria name conditions by content.
- The header leaves the event-code numbering to the author.
- `stimulus-code-link` tests the movies' door sides.

The answer asks the author to state the mismatch in the attempt and to show results under Figure 2's sides as a variant.

**Not verified:** I could not check what the movies show. OSF returned a server error (500) on every download I tried, including the movies, `runANA.m` and the preregistration. I read Figure 2 from PubMed Central's open-access copy. The answer says the OSF check was not possible, and that the question's t values, which come from the dataset, played no part.

**Checks:** `claims_check.py` finds 0 problems when the supplement's text is included. With the article text alone it reports 14, all in claims from the supplement.

The question is marked answered 2027-01-02. Only `questions/kamps-2025.yaml` changed, and nothing was committed.
