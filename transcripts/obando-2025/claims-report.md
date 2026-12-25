I wrote `claims/obando-2025.yaml` and did not commit it. The quote checker reports 31 claims, 30 quotes, 42 statistical values and 0 problems.

**Text read:** the version of record from Europe PMC (PMC12595486, open-access JATS). It has the main text, figure legends and Methods, plus the text of the SI Appendix (supplementary Methods, Supplemental Discussion, Tables S1–S13, legends of Figs. S1–S21). The SI PDF is not stored, so I read no figure from it. Nothing the claims need is missing from the text.

**Code:** I read none. The paper puts its code in the same OSF project as the data (osf.io/w46ev), which I was told not to open, and the OSF API could not be reached from this run. So no method detail is settled by code. While reading the dataset's title from the registry's target record, its first few file paths (`rawdata/*.json`) were printed. I opened no file. The opening comment records both points.

**Claims:** 31 in all. 30 have quotes and one is `inferred` (Table S11's DIC comparison, which no sentence states). 8 have statistics, 13 have expected values and all 31 have criteria. For coefficients, the tolerance is half the width of the paper's 95% CI. Counts have zero tolerance because they come from a stated rule.
- **Data claims:** exclusions; non-decision time; the Table S1 and S2 learning regressions; Fig. 3A, 3E, 3F (two claims) and 3B; the Fig. 4C threshold regression; Table S6 (three claims) and Table S7; Figs. S11, S12, S14 and S15; DDM fit checks; the Table S11 DIC comparison; Tables S3 to S5; lapses (Fig. S6); the pilot study (Fig. S2).
- **Model claims:** Figs. 3D and 4A/B, and SI Figs. S17 to S21.

**Details the paper leaves open, with the readings named:**
- **O1, trial scale** in Eqs. 12, 13, 16 and 17 (and so the "final threshold after 200 trials"): trial/200, (trial−1)/199, raw 1–200, or trial/100.
- **O2, coherence coding:** a proportion or percent.
- **O3, t0 subtracted:** the group mean of 310 ms, or each participant's own.
- **O4, trials kept:** responded trials only, or also dropping decision times ≤ 0. The observation counts in the tables (30852, 3845, 27907, 20574) serve as a check.
- **O5, Block 1 HDDM fit:** once per coherence condition, or pooled.
- **O6, participant estimate:** posterior mean or median.
- **O7, Block 2 response coding:** accuracy-coded against the nominal direction, or stimulus-coded by key.
- **O8, log in Eq. 15:** natural or base 10.
- **Means in Fig. 3B:** mean of participant means, or pooled trials.
- **Model:** the response-to-stimulus interval in D_tot (1.3 s or 0.7 s, plus 0.31 s), the Eq. 6 time constant (deferred to ref. 10), the threshold grid, the skill level used for the Fig. 3D prediction (u(0) or end of Block 1), and the discount-factor grid (the Fig. S19 values or a fine grid).
- **No bound in the paper:** for "around 0", "around chance", "around 50%" and "qualitatively matched", each criterion states the bound I chose as a standard choice, to be recorded as a deviation. Sampler settings are also not given; a standard choice is used.

**Inconsistencies in the paper, noted in the claims:**
- The Methods give 197 participants, but the SI raw-data figures give n = 195 (56/63/76 by condition).
- Table S5's trial row repeats the interaction row's estimate but with a positive t, so that coefficient is not judged.
- Table S12 gives no prior for the Block 2 angle of collapse; the Fig. S14 claim uses the Block 1 prior and says this is an assumption.
- The AUC units in Fig. S15 are undefined, so only the order of the AUC values is judged.
