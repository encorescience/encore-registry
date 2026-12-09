I finished steps 1 to 6 on DANDI:000302, version 0.260825.0031, and ran `python tools/entry.py handover entries/sylwestrak-2022`. Lock, check and run all pass from a clean environment. The Neuropixels notebook took 5 to 9 minutes across three runs; the photometry notebook takes 13 to 20 s. I did not verify my own work and did not commit.

**1. Outcomes** (36 claims: the 35 in the claims file plus one link claim I added)

| Claim | Outcome |
|---|---|
| ccf-region-link (added link claim) | reproduced |
| fig5jk-ephys-yield | reproduced (7 mice, 18 sessions, 6099 units, 29 and 25 tagged: all exact) |
| figs5b-septum-yield | reproduced (2181 units, exact) |
| fig5n-tac1-mhb-ramping | reproduced (p = 4.5e-16; paper 4.6e-16) |
| fig5n-tac1-lhb-no-ramping | reproduced (p = 0.10; paper 0.10) |
| fig5o-tac1-mhb-ramp-up-dominates | reproduced (11 ramp up, 2 down) |
| fig7g-perturbation-recovery | reproduced |
| fig7h-rewarded-trials-integrate | not reproduced (fraction of bootstrap means at or below zero 0.57; unit count 1078 matches) |
| fig7h-no-integration-unrewarded-perturbation | not reproduced (unrewarded trials do change, fraction 0.03) |
| fig7i-baseline-ramps-despite-perturbation | reproduced |
| fig2f-th-cue, fig2h, fig2jk, fig3b, fig3jk, figs4 (photometry, data on GitHub) | reproduced |
| fig2g, fig3d, figs2gh (photometry) | partially reproduced |
| fig3c (photometry) | partially reproduced, resting on an assumption |
| fig2f-chat-precue, fig4bc (photometry) | not reproduced |
| fig1-starmap-clusters | blocked, `other` (the NeMO collection exists but lists no files) |
| fig1i, figs2j, fig3h, figs3, figs3b, fig4j, fig5 imaging (3), fig6c, figs6e, fig7j, fig7k | blocked, `data_missing` |

None of the bootstrap outcomes changes across the five seeds.

**2. Dataset, assumptions and questions**
- **Data:** the 32 files match the session list in the paper's code (18 MHb-targeted, 10 septum-targeted, 4 perturbation; 12 mice). No recording is deposited twice.
- **Clock checks:**
  - Reward times match the stored response times to within a millisecond.
  - The optotagging spike probability recomputed from the stimulation tables equals the stored value for every unit.
  - Firing separates rewarded from unrewarded trials after cue onset in all 32 sessions, and not before it.
- **Findings about the data, all minor:**
  - The perturbation pulses are stored with width, frequency and power 0.
  - Session 174_20210910 is filed as `+ogen` but holds no stimulation tables and no SALT values.
  - Region ids are defined only by a CCF file outside the dandiset, and the trials table holds cue onsets only.
  - Units were already filtered by firing rate but not by ISI violations, and nothing says so.
- **Findings about the paper:**
  - Table S1 compares poke-triggered activity on omitted trials, which have no poke.
  - The NeMO STARmap collection is empty.
  - The figure code differs from the legends: z score where the Figure 3 legend states %ΔF/F, and a different TH window in Figure 4C.
  - The photometry repository has inconsistencies: stage 5 sessions where the text says stage 6, an empty `rewLat` in one file, and a Figure S4 trial count (2860) that matches no subset of the file.
- **Assumptions:**
  - fig3c: I adopted the paper's pairwise FDR test. Three of the four light-on against light-off pairs are significant; the fourth has p = 0.063.
  - figs2gh: I adopted the time-to-63%/37% reading, the only one that gives all four values.
- **Questions for the paper's authors**, recorded as a `methods_unavailable` finding:
  - Which multiple comparison test follows the Figure 2 ANOVAs?
  - How were the τ on and τ off of Figure S2G and S2H fit?
  - Which comparisons make up the Figure 3C light effect?
  - Which tests form the FDR family in Figure 4C?
  - Which trace defines the Figure S4 FWHM window, which test was used, and which trials make the 2860?
- **Questions to a reader:** none.

**3. Where the protocol was unclear or missing something**
1. **Empty archive collection:** for a `data: elsewhere` claim whose named collection is public but holds no files, `data_missing` is forbidden and nothing else fits. I used `other` and explained it in the notes.
2. **Outside data that is neither the dataset nor the paper:** problems found in the paper's GitHub photometry data have no clear home. I recorded them as `about: paper`.
3. **Link claim and dependent claims:** an outside label source (the CCF structure tree) needed a link claim. I added `ccf-region-link` and `depends_on` entries to 4 claims. The protocol does not say whether those claims' `data` field should become `with_labels`, so I left it unchanged.
4. **Readings I had to add myself (fig3c):** the "reproduced under any reading" rule covers readings the claims file lists. For readings I added, I followed step 1.6, adopted the best-supported one as an assumption and set `assumed: true`.
5. **Partial outcome for multi-part criteria (fig2g, fig3d):** these criteria define only "reproduced". I used `partially_reproduced` when some parts held and others failed.
6. **Seeds outside a claim:** the seed rule only covers claims. The clock-check shuffle uses `crc32("sylwestrak-2022/clock-check")`.
7. **Runtime:** streaming time varied from 5 to 9 minutes between runs, so the `runtime_minutes` value of 10 is approximate.
8. **Disclosure:** while grepping for the format of findings I briefly saw a few finding lines from another attempt record (amjad-2025-02). I used them only as a format reference.

**4. Runtime and failures**
I finished at about 02:45 UTC, roughly 1 h 10 min after the start. One loader bug (a non-integer spike index) and a wrong per-animal count table were found and fixed in development. A first version of the poke ANOVA returned no results because omitted trials have no poke, and was corrected. Nothing failed in the final run.
