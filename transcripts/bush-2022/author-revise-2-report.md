The round-2 revision of `bush-2022-01` is finished and recorded, and nothing is committed. The entry re-ran without errors in 36 s, and `entry.py check` reports 0 errors.

## Outcomes
No outcome changed and none is proposed. The verifier agreed with all 37:

| Outcome | Claims |
|---|---|
| Reproduced | 1 |
| Partially reproduced (rests on an assumption) | 1 |
| Blocked, `data_missing` | 24 |
| Blocked, `other` | 11 |

## Corrected or added
- **Second column set in the Figure 1 files:** it repeats the same 32 trials. Nose-point times are identical and centre-point times differ by at most 1.602 s, so the files do hold 16 mice.
- **Finding 8 was wrong, beyond what the report asked:** it said at most 3 mice are undefined under any zone. In the second set, one zone gives 4 resilient, 8 susceptible and 4 undefined, one susceptible mouse more than the panel. I corrected the finding and added finding 13 (minor) on the unexplained second set.
- **Partial reproduction (`fig4s1b`):**
  - The text now says three measures, not four.
  - The record now states that the paper excluded four Figure 4 mice.
  - The notebook gives outcomes by number of mice excluded. "Not reproduced" occurs only if two or three of the seven were excluded ones.
- **`fig1c` note:** it now reads "only in part or not at all".
- **eLife additional-files sentence:** I removed it from 22 notes because no output supported it. The notes now cite the paper's Data availability section.
- **Critical findings:** the verifier agreed with both ratings. Both now say the README was not read, and the band-name evidence covers all three EEG leads.
- **Questions for a reader:** I added two, on whether Figure 2B counts 24 h or the light period, and on how sleep recovered is defined in Figure 4C and 4D.

## Not done
- **README:** `README_file.txt` was not staged for this run, so the 11 `other` blocks stay provisional. It could also change `fig4s1b`.
- **Unanswerable from the files:** they do not show whether any of the seven Figure 4 mice was an excluded one.
- **Repository tests:** they could not run because `pytest` is not installed here.
- **Claims file:** I did not change it. The quote checker lists four Figure 6B p-values to confirm by reading; the claims file says these appear only in the figure image.
