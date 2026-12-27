The round-1 revision is done, and **no outcome changed**: 22 claims reproduced, 1 not reproduced and 3 blocked. The verifier agreed with all 26. `python tools/entry.py all entries/alagapan-2016` passes with 0 errors, and I checked the conclusions against the new outputs. The round is recorded under `verifications`, and nothing was committed.

## What I corrected or added
- **P005, 10 Hz during stimulation (B1):** the text now says it is reproduced only by the letter of Rule R. The authors used the narrower band, where eyes-open fails (p = 0.079), and the result turns on electrode 4, whose spectra and indices do not match.
- **P001 peak shift during stimulation (B2, B11):**
  - The conclusion now says the failure depends on the search range.
  - The number of spectra kept is printed; none is dropped in the six listed readings.
  - The rank-sum test now uses Matlab's corrections, with the uncorrected p-values beside it.
  - The shift after stimulation is now described as fragile, holding in two of six readings.
- **Leftover artifact (B3):**
  - Leaving out pairs with excess power at 30 to 50 Hz lowers the 10 Hz modulation within 20 mm from 0.114 to 0.076. It is still significant (p = 0.016), so the S5 Fig criterion is still met.
  - In P005, none of the local rise is left without those pairs.
  - Beyond 20 mm, P008's eyes-open rise is not significant (p = 0.070).
  - The blocked artifact claim now shows its testable half, which decides nothing.
- **S5 Fig (B4, B5):** the text says no participant alone shows "no change" beyond 20 mm. Every possible match of P005's distance rows to trials meets the criterion, including all 18,900 that fit the design in Table 1.
- **Network model (B6 to B8):**
  - I added the pulse variants the verifier tried and a larger network.
  - The full model still fails the required first step, in 0 of 34 and 0 of 32 runs, so both claims stay blocked.
  - The number of runs that would pass on means alone is shown (6 and 9).
- **Unit of the tests (B10):** with trials as the unit, only 2 of the 10 claims judged by Rule R are met by any combination.
- **Findings 2 and 7:** I corrected the wording and left their order and severity unchanged.

## What I did not do
- **Slow network run:** the 300-unit run at the finer time step was done once, for the thalamus claim only.
- **P005 electrode 4:** the file cannot show whether its spectra or its indices are right. That stays a question for the paper's authors.
- **No change needed:** the sweep mismatch (B9) was already disclosed. The verifier found no misreading of the paper that changes a test (B12), so I added no question for a reader.

`git status` lists untracked files such as `.bashrc`, `.mcp.json` and `scripts`. They are sandbox placeholders and should not be staged.
