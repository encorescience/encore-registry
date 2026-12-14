**Verifier report, round 2: mayama-2025-01**

**1. Outcomes**

The claims file has 25 claims and the attempt record has 25 outcomes, one per claim. I agree with all 25:
- **Reproduced (10):** sourcedata-link, fig2b-psth-peak, preferring-electrode-counts, fig2c-kld-increase, fig2d-s1-selective-growth, fig3bcd-vfe-down-bs-acc-up, fig3e-source-specific-surprise, fig3fg-iqr-tracks-surprise, theory-shared-critical-mode and theory-hill-shaped-eigenvalue.
- **Blocked as too large (15):** the Phi_mc, main-complex and coreness claims.

Assumptions:
- **fig3e-source-specific-surprise (`assumed: true`).** The assumption is stated in the notes, the deviation, cell 41 and the Summary. It is reasonable. The fig3e criterion does not name a reading, and M2 makes (a) the main one, so the flag is needed. Reading (b) is the rule that recomputes the Source Data in 27 of 27 experiments (cell 22).
- **preferring-electrode-counts is not flagged, but rests on a choice.** The outcome depends on taking the total as the electrode table (992.9, which counts the 32 stimulation electrodes as inactive). Over the recorded units alone, the non-preferring count is 255.7, which fails (cell 28). The criterion names "about 993", so the choice follows its text, and it is listed as a deviation and put to a reader. But the criterion also says "recorded electrodes", and the outcome flips under that wording. I would mark it `assumed: true`.
- **The 15 blocked claims.** The block is now well supported (cell 50):
  - A whole partition of the 972-vertex graph took 94.0 s and made 971 cuts, each splitting off one vertex.
  - The cost was fitted over 7 measured sizes: about 211 h of partition plus 16.2 h of PhiR, or 57 h at best on 4 cores.
  - Each claim pools 27 experiments, so the six-experiment run in `phi_six_experiments.ipynb` cannot test any of them.
  - The 60-minute limit is cited to docs/protocol.md ("Keep it fast"), which I cannot see.

**2. Sentences the printed numbers do not support**

- **Timing figures in the attempt record and README are from an earlier run.**
  - The fig4b-phi-final-increase notes give "31.9 s", "93.1 s", "exponent … 1.56 for PhiR", "210 h of partition and 16.1 h of PhiR" and "at best 56 h".
  - The other 14 blocked notes repeat "210 h … 16.1 h". The round-1 response repeats "93.1 s".
  - The README says "about 56 hours".
  - The re-executed cell 50 prints 32.1 s, 94.0 s, 1.55, 211 h, 16.2 h and 57 h. This does not change any outcome, but the text should quote the executed notebook.
- **theory-shared-critical-mode notes:** "agree with the direct forms to at most 6e-12". The cell 53 table has Phi_err = 6.807e-12, so "about 7e-12".
- **Summary, cell 60:** "the values the paper deposited are recomputed exactly from the files". The README has a similar sentence: "The files reproduce the paper's deposited values exactly once…". This overreaches in two ways:
  - The Fig3b–d curves agree to 3.6e-4 and Bayesian surprise to 5e-5 relative (cells 22 and 37), which is "to rounding" rather than "exactly".
  - Sheet Fig4i is not reproduced on any of the six experiments (`phi_six_experiments.ipynb` cell 4: 0–22 of 100 sessions), and the Fig4/5 sheets were not computed for the other 21 experiments.
- **Cell 26:** "The PSTH of the paper was made from all recorded electrodes." The curve from M2-(a) preferring electrodes also correlates 1.000 with the Source Data (cell 25), because under (a) almost every unit is preferring (0.3 non-preferring per experiment, cell 28). So the output cannot tell these two sets apart.
- **Cell 16:** the stimulated-minus-(0,0) contrast "falls to near zero by +400 ms". In cell 14, EXP14 and EXP15 have 452 and 511 at +400, which is above their values at shift 0 (310 and 352). The contrast is near zero only relative to the -50 ms artefact window. The clock conclusion still holds on the rolled-label test (+1267 against -1432).

Everything else checks against the outputs:
- the other "**Result:**" cells (23, 29, 32, 35, 38, 41, 44, 56, 59);
- `phi_six_experiments.ipynb` cell 6;
- the rest of the Summary and README;
- all other notes in the attempt record, including the link maxima 2.1e-05 and 5.1e-05, the fig2b correlations 0.993–1.000, the SDs 366.1/354.1/317.0 and 359.3/347.5/311.0, KLD 4,918, fig3e k with no ties, and the fig4i figures "57 to 100 against 24 to 88";
- the verification block's "26 of 54 sessions, at most 0.84%".

The attempt record states my round-1 reasons faithfully, in my own words. The cell numbers in them refer to the round-1 notebook.

**3. Round-1 points**

All seven are resolved:
- **P1** (Methods 5.3 misdescribes the rule): resolved. Cell 19 and the Summary now say it outright.
- **P2** (the denominator in the claims file): resolved as reported. It is put to a reader. The leftover question is the missing `assumed` flag above.
- **P3** (the timing extrapolation): resolved.
  - HPC is transcribed and matches enumeration on 30 of 30 random graphs (cell 46).
  - The largest graph is timed through a whole partition (cell 50).
  - The six-experiment run reproduces the Source Data: Phi_mc in 600 of 600 sessions, main-complex size in 599, coreness in 600, and the per-experiment ρ and t² coefficients to 0.002 or better.
- **P4** (negative PhiR): resolved. It is counted in sessions 1 and 100 of all 27 experiments (cell 48). On the six experiments, reading (b) of open detail C gives identical values.
- **P5** (population SDs): resolved. Cell 28 prints the ddof = 0 SDs.
- **P6** (the KL expansion was not tested): resolved. Cell 55 enumerates the exact Ising model, with relative error 2.2e-4, falling to 1.5e-5 when the field change is quartered. It also reports a mean-field gap of up to 79× near λ* = 1.
- **P7** (smaller points): resolved. Cell 9 checks the age in all 27 experiments, the dangling comment is gone from `read_session`, and cell 25 prints the criterion's conditions as booleans.

What remains that bears on a conclusion:
- The missing `assumed: true` on preferring-electrode-counts, pending the reader's question.
- The stale timing numbers. They do not change the block.
- The new mismatch on sheet Fig4i, an unpublished membership step. It bears only on fig4i-iqr-inside-main-complex, which is already blocked, and it is filed as a methods_unavailable finding.

**4. Critical findings**

No finding in the attempt record is rated `critical`.
- **Finding 1** (times are in milliseconds but labelled seconds) is rated minor, and cells 10 and 12 show it. I agree with minor: the 1000-unit trial spacing makes it evident from the values.
- **Finding 2** (subject age P0D) is rated minor, and cell 9 shows it for all 27 experiments. I agree with minor.
- **Findings 3–6** concern the paper and its code, not the data, and carry no severity.

None of the integrity checks shows a critical data problem:
- No recording is deposited twice (cell 7: 0 duplicate spike arrays, 0 duplicate count matrices).
- The six pairs of experiments that started together are separate recordings (cell 7).
- Every session of an experiment has the same channels and electrode positions (cell 6).
- The trial table and the spikes share one clock (cell 14).
