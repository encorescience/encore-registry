**Checker result:** `claims/gillespie-2024.yaml: 36 claims, 35 quotes, 126 statistical values, 6 problems`

The same six problems appeared before and after my edits. They are p-values the checker can't match because the paper prints trailing zeros (such as 6.790 × 10⁻⁷). I found all six in the text. All quotes match.

I checked the claims against the full text, and the criteria against both code repositories at the commits the file cites.

**Changes, by claim**
- **`fig2s1b-faster-than-predicted`** (two changes):
  - One reading of "early training" was the first 7 days of neurofeedback. The Methods give ~7 days for pretraining only, so it is now the first 5 days, from a comment in the code.
  - The criterion now says which later trials are compared: all neurofeedback trials after the baseline. The code's narrower range is a variant.
- **`fig2e-postreward-dwell`**: a variant could have decided the outcome, against the file's own rule. The ratio from the figure inset, which the text cites, now decides alone.
- **`fig2b-manipulation-timecourse`**: I added a variant, because the code also removes online-detected sharp-wave ripples (SWRs) on delay trials. The comparison used for "high" is now marked as a reading.
- **`fig2s1g-no-refractory`**: the event is now the largest *pre-reward* SWR, as in the code. The one-bin recovery rule is marked as a reading that the paper does not give.
- **`fig4g-manipulation-replay-glm`**: the quote now also covers the previous-arm and upcoming-arm parts of the statement.
- **Header**: I updated the note about the pending check.

No claim ids changed. Each main finding has a claim, and none comes from outside this paper.

**Still open**
- **`fig1s1c-prereward-dwell-matched`**: the paper sets no limit for "approximately matched", and the question on the 10% limit is unanswered. That question quotes one measured value, which I saw, so I left the claim as it was.
- **Tolerances**: those for "approximately twice", "roughly twice" and "approximately half" are choices with stated reasons, not the paper's numbers.
- **Unquantified wording**: the paper gives no measure for "extended", "much faster" or "rarely". The criteria name the readings they use.
- **Not confirmed**: the paragraph numbers in the sources (the text has no paragraph breaks and there is no PDF), and the header's statement that the shared Frank lab code is not public.

**Ready:** yes. The entry dated 2026-12-28 has `ready: true`. Nothing was committed or pushed.
