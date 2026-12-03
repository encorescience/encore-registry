I've revised the attempt for the verifier's round-1 report. The entry re-ran cleanly with `python tools/entry.py all` (0 errors, notebook passes in 142 s), and every number in the record and notebook matches the new run. Nothing is committed.

**Outcomes changed (2 of 21).** The verifier was right on both:
- **icc-trend:** partially reproduced → not reproduced. Under the claims file's two WASO readings, WASO is not among the three highest ICCs (AI, SE and AHI are). The criterion allows "partial" only when that ranking holds. My earlier "partial" came from the protocol's general definition, but the criterion takes precedence.
- **icc-sleep-indices:** partially reproduced → not reproduced. The criterion allows "partial" only when all six ICCs fall inside the paper's intervals. The WASO ICC (0.914) is outside 0.98 to 1.00.

The other 19 outcomes are unchanged, and the verifier agreed with all of them.

**Added or corrected:**
- **WASO definition:** I added a second question to `questions/alvarez-estevez-2022.yaml` with the verifier's evidence that the paper's WASO is total wake in time in bed (TIB − TST). The notebook now prints per-recording medians showing that TIB − TST equals SOL plus WASO (a) to within half a minute. The claim is unchanged. The text now says that under that variant the WASO test is not robust (p = 0.0498 to 0.0512, against the paper's 0.0481).
- **Sleep-staging epochs:** the 12 hypnograms of each recording are now checked to share the same epoch onsets, and they do. Leaving out the 3 epochs scored '?' gives medians of 0.7568 and 0.8004, almost unchanged.
- **Leg-movement kappas:** I now count pairs whose kappa rests on one leg only, over all of time in bed and within wake and sleep. There are none.
- **Periodic leg movements:** I checked the scoring rule against the WASM2016 standard, Ferri et al. 2016, section 3.3.6, via the [IRLSSG copy](https://www.irlssg.org/wp-content/uploads/2025/05/WASM-2016-Standards-for-Recording-and-Scoring-Leg-movements-2016.pdf). The code follows it: a movement less than 10 s after the previous one ends a series. The notebook now prints both conventions. Letting the series run on instead gives a semi-automatic PLMI median of 19.77, outside tolerance, so the standard's rule is the one that matches the paper.
- **ICC intervals:** the check no longer widens the AI bound of 0.995 by 0.005. Each bound is now widened by half a unit of its last printed digit. No result changes.
- **Central hypopneas:** the notebook and notes now point out that the paper is inconsistent. Its kappas count central hypopneas as hypopneas, but its AHI and HI medians match only without them.
- **Text:** the status table in cell 0 now says ODI's direction cannot be checked. The results text, summary, README and record notes are updated.
- **Record:** the round is recorded under `verifications`, with the verifier's reason, the outcome it would give and my response for each of the 21 claims.

**Not done:**
- The paper's supporting files S3 and S5 were not supplied, so I couldn't compare them.
- No finding is rated critical, so there was nothing for the verifier to review there.
- Several untracked dotfiles and folders (`.bashrc`, `.idea`, `scripts` and others) were already in the checkout. I left them alone.
