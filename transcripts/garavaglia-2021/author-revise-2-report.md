The round 2 revision is finished: no outcome changed and no change is proposed. The verifier agreed with all 30 outcomes, so the record stays at 9 reproduced, 5 partially reproduced and 16 blocked. The entry re-runs with 0 errors in about 2.5 minutes, and nothing is committed.

## Added
- **fig1a:** the texts now say that adding the comparison series removes the rise in mean RR over 12 years. On that pool the claim would be partially reproduced.
- **fig23, age against source:** I got the verifier's p-values (0.49, 0.36 and 0.26). All 13 comparison recordings over 60 years come from one database, so the rise can't be attributed to age.
- **fig3b, synthetic test:** I had left the verifier's round-1 test out of the record, and it is now there. My own version shows the bias runs both ways:
    - The quadratic misplaces the minimum of a broken line, as the verifier found.
    - The joined lines misplace a smooth minimum, giving 1.55 years for a true 3.62. This supports the partial grade.
- **Reference 35 (Shiogai):** the notebook now reads the full article. It tabulates no DFA exponents and only plots them, so the claim stays blocked.
- **Search for literature values:** it now shows the paper's data statement and a search of PhysioNet's index.

## Corrected
- All the unsupported sentences the verifier listed are fixed in the notebook, README and record.
- **Finding 3 (short intervals and jumps):** lowered from major to minor, as the verifier rated it.
- **Finding 1 (files 403 and 404):** stays critical; the verifier agreed.
- **Findings 4 and 5:** each now has its own notebook cell.
- **New finding 12:** the paper says reference 35's exponents fall with age, but that article reports a rise from 10 to 50 s.

## Questions for a reader
I added two in `questions/garavaglia-2021.yaml`:
- Should fig1a be judged on all 195 series or only the volunteers?
- Does the claims file misread the paper's use of line segments for alpha1? The answer could change the fig3b outcome.

## Not done
- **Reference 34 (thesis):** the server still refuses the request (HTTP 403), so I couldn't check whether it tabulates usable values.
- **Files outside this entry:** `tools/api_schemas/common.schema.json`, `tools/build_site.py` and `tools/runner/chain.sh` were already modified when I started, and I left them alone.
