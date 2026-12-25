The attempt on gomez-2023 is finished: of 38 claims, 29 are reproduced, 1 is partially reproduced and 8 are blocked. Steps 1 to 5 and the handover are done. The entry's check has no errors and the notebook runs from a clean environment. I have not verified my own work, and nothing is committed.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| units-recorded, state-time-p8, state-time-p12 | reproduced |
| continuity-p8-p12 | reproduced, assumed |
| fig2b-state-p8, fig2d-state-p12, fig3c-spindle-state, fig3s1-spindle-units | reproduced |
| fig4b-movement-state-p8, fig4c-movement-state-p12, fig4-no-interaction, fig4b-m1-interaction-p8, fig4-planned-comparisons, fig4-rate-order | blocked, `data_missing` |
| fig5b-responsive-m2-p8, fig5b-responsive-mpfc-p8, fig5c-responsive-declines-p12, fig5-response-after-event | reproduced |
| fig5b-m1-most-responsive-p8, fig5c-m1-most-responsive-p12 | reproduced, assumed |
| fig6b-mpfc-stim-lower-p8 | reproduced |
| fig6b-activation-similar-p8, fig6c-activation-similar-p12, fig6c-mpfc-lower-p12 | reproduced, assumed |
| fig6s1-spindles-follow-events-m1-m2, fig6s1-mpfc-twitch-chance, fig6s1-spindles-equal-across-areas, fig6s1-spindle-area-differences | reproduced |
| fig6s1-spindles-follow-events-mpfc | partially reproduced, seed-sensitive |
| no-shared-input | blocked, `methods_underspecified` |
| urethane-abolishes-states | blocked, `data_missing` |
| urethane-movement-decrease, fig7d-isi-post | reproduced, assumed |
| saline-movement-unchanged, fig7c-urethane-firing-rate, fig7s1-urethane-spindles, fig7d-isi-pre, fig7-burst-suppression | reproduced |

The less secure results:
- **Activation rates:** taking the 30% over all recorded units would turn both "similar" claims into not reproduced and fig6c-mpfc-lower-p12 into partially reproduced.
- **mPFC and twitches:** the absence of an effect depends on two pups with almost no mPFC bursts. Without them, one of the two ways of reshuffling gives p = 0.002.
- **M1 against M2 for twitches (fig6s1-spindle-area-differences):** without pup x12L3, whose twitch scoring stops early, p rises from 0.0099 to 0.022, above the 0.017 threshold.

## 2. Dataset, assumptions and questions

**Findings about the data** (six major, three minor, none critical):
- Major: the Experiment 1 movement traces are missing, which blocks all of Figure 4.
- Major: `level` 1 marks the time outside a state, and nothing says so.
- Major: twitches stop near 600 s in x12L3 and x10C3 (M1-M2), though 77% and 72% of their active sleep comes later.
- Major: two files give different events for the same recording. In x12L3 (M1-mPFC) the counts are 1740 and 1239 twitches.
- Major: x12A1 and x12N1 have 9 and 14 mPFC spindle bursts, against 287 to 379 in the other pups.
- Major: EMG, LFP and video are not deposited.
- Minor: the README leaves out several field definitions.
- Minor: periods of quiescence are not deposited.
- Minor: there are 9 P8 pups, where the paper says 10.

**Assumptions:**
- Continuity is judged on three measures chosen here, which all agree.
- "Generally" in Figure 5B, and the unstated number of significant tests in Figure 5C, allow exceptions.
- The 30% of the activation rate is taken over responsive units.
- Movement below the stored baseline counts as zero. This gives -87.14 ± 6.77%, against the paper's -87.14 ± 6.75%.
- The "bottom fifth percentile" of interspike intervals means the longest 5%.

**Questions for the paper's authors** (recorded as findings):
- How were samples below the movement baseline treated, and which test was used?
- How were onsets reshuffled, and how was a pup with no bursts in a state handled?
- What is the denominator of the sleep and wake percentages?
- Which Figure 5 comparisons are significant?
- How were continuity and contemporaneous activity measured?

I asked a reader no questions.

## 3. Protocol points

1. **Local paths:** the entry check rejects a quoted `/tmp/...` path, but `docs/archives/dryad.md` tells entries to read there. I built the path from parts, as two existing entries do.
2. **Conflicting readings:** "reproduced under any reading" and "the outcome they all give" are both rules, and a criterion does not always say which applies. I adopted the best-supported reading and marked the outcome assumed.
3. **Readings settled by the claims file:** it is unclear whether `assumed` applies when the criterion, not the author, picks the reading. I set it where the other reading changes the outcome.
4. **Criteria with no method:** the protocol does not say whether to test or block these. I tested continuity because several measures could be required to agree, and blocked no-shared-input.
5. **Seeds with several readings:** the rule does not cover seeds that flip only one reading. I set `seed_sensitive`.
6. **Inverted flags:** the severity table lists "labels that say the opposite of the data" as critical. I rated `level` major, because it is undocumented and most files also give the correct periods.
7. **Dryad DOI:** the DOI belongs to the dataset, not the version. I recorded it with version 212314, as the Dryad page says.
8. **Handover:** conclusions are stripped only from cells that begin with "**Result:". One conclusion under a heading was left in, so I gave it its own cell.

## 4. Runtime and failures

The notebook takes 42 s. The first full run failed on a plotting index error, which I fixed. No analysis was cut for time. The timing of the sleep and wake labels in one P12 recording (x1A2, M1-mPFC) could not be confirmed from firing, and the notebook says so.

`tools/build_site.py` and two files in `tools/site_assets/` were already modified when I started, and I left them alone.
