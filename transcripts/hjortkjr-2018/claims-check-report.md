**Checker result:** `claims/hjortkjr-2018.yaml: 28 claims, 28 quotes, 23 statistical values, 0 problems`. I got the same line before and after my edits.

**Ready:** yes. The file is fit for an attempt, and I recorded `ready: true` in the new `checks` entry. No claim ids, quotes, statistics or expected values changed.

**Changes**
- **Header M8:** averaging r over the 12 electrodes was cited to a Methods paragraph that does not state it. It is now given as a reading of the ANOVA's unit and the Figure 4E legend.
- **Header O3:** I added the time span of the power divisor (5-45 s or the whole epoch) as an open detail.
- **Header O5 and O6:** the samples used for standardizing are now named as open, with what the toolbox code does. I also noted that the toolbox demonstration averages r over trials.
- **`behaviour-2back-declines-over-trial`:** the criterion required 1-back above 2-back at every position, which the paper does not say. It now asks for this at the fourth target only, and says the comparison was written for this file.
- **`pupil-dilation-time-course`:** I added evidence from the authors' Response that time 0 is speech onset, and the missing "not reproduced" rule.
- **`alpha-nback-cluster`:** the two-sided test rested on an unsupported statement about FieldTrip. It now rests on the Methods' "power decrease or increase", and the test itself is unchanged.
- **`theta-afz-increases-2back`:** the mention of electrode Fz came from the reviewer, not the authors, and is now credited that way.
- **`no-2back-specific-decline-in-power-or-pupil`:** I added the missing "not reproduced" rule.

I also re-read the toolbox at the cited commit, and the file's statements about its code hold. Each main finding has a claim, and every claim comes from this paper.

**Still open**
- **Figures not seen:** no article PDF was supplied, so results shown only in figures were checked against the text and legends alone.
- **No test in the paper:** four claims are judged by comparisons written for this file, and their criteria say so:
  - `behaviour-2back-declines-over-trial`
  - `theta-rises-at-trial-start`
  - `no-2back-specific-decline-in-power-or-pupil`
  - `entrainment-topography`
- **Not fixed by the paper:** these stay as listed readings:
  - the cleaning by eye and which three subjects were excluded
  - the form of the regression penalty
  - the pairs and degrees of freedom of the clean against noisy t-test
