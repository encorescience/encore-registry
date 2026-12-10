I finished steps 1 to 6 of the Author section. The entry passes `tools/entry.py check` and a clean `all` run, and the verifier's package is built in `executed/dunn-2025/handover/`. Of 29 claims, 12 are reproduced, 6 partially reproduced, 10 not reproduced and 1 blocked. Nothing is committed.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| awa-recording-sample | reproduced |
| fig1b-directed-turns | blocked: data missing (freely crawling data are in neither dataset) |
| figs1-ventral-turn-bias | reproduced |
| fig2c-command-projection | reproduced |
| fig2d-command-complex | reproduced |
| fig2f-headswing-complex | partially reproduced (3 classes above 0.45, paper 6) |
| fig2h-turn-split | reproduced |
| fig2j-period-nesting | partially reproduced, rests on an assumption |
| figs1d-nesting-correct-trials | not reproduced, rests on an assumption |
| fig3c-awa-response | reproduced (t = −8.118, p = 1.82e-09, exactly as reported) |
| fig3ef-awa-shifts-rev-timing | partially reproduced (D 0.233 against 0.29), rests on an assumption |
| fig3g-turn-delay | reproduced |
| fig3h-phase-biases-turn | not reproduced |
| fig3i-decode-at-stim | reproduced from the paper's trial features; seed-sensitive |
| fig3j-decode-with-rev-onset | reproduced from the paper's trial features |
| figs4a-reversal-delay | not reproduced |
| fig4bc, fig4d, fig4fgh | not reproduced, rest on assumptions (the sine-fit code is unpublished) |
| rev-headswing-internalized, fig4jk | partially reproduced, rest on assumptions |
| fig5cg-stimulation-terminates-rev | reproduced (all four KS values match) |
| fig5g-riv-terminates-rev | not reproduced (D 0.368 at the reported p) |
| fig5l-no-turn-bias | reproduced with the code's manual turn labels (p = 0.30) |
| fig5i-termination-loading | partially reproduced, rests on an assumption |
| fig5ij, fig5k | not reproduced |
| fig5m-headswing-predicts-turn | not reproduced; seed-sensitive |
| fig6c-model-nesting | reproduced; seed-sensitive |

### 2. The dataset, assumptions and questions

**What DANDI:001623 holds.** I pinned 0.251015.0312, the only published version. It holds only raw image series and NeuroPAL images. There are no traces, neuron identities, command states or stimulation times, and every file has strain "Unknown" and placeholder subject metadata.

**Where the processed data are.** The authors deposited the processed recordings on Zenodo 17353307, one per DANDI subject, with matching recording ids. Every tested claim is computed from those, streamed and listed under `inputs`. **The paper should be listed on ZENODO:17353307.**

**Problems found in the data:**
- **Truncated, mis-shaped volumes:** 27 half-brain recordings on DANDI hold only a quarter of each recording's planes, shaped as 12-plane volumes, although the files' own `dimension` field says 4 planes (rated major).
- **FC121 turn labels:** in the Zenodo recordings, 13 of 15 FC121 recordings have only ventral turn states, so turn direction is not recorded there.
- **Strain notes:** the acquisition notes of 7 recordings name a different strain from the code's lists.
- **Missing files:** three tables that the figure code reads are not deposited.
- No recording is deposited twice.

**Assumptions** (also the questions for the paper's authors, in a `methods_unavailable` finding):
- **Figure 3E-H FWD window:** includes the turn before the low state. This is the only reading that recovers the paper's counts (132 REVs; 209 trials in 39 worms against 213), and the paper's trial table supports it.
- **Figure 2J traces:** how the projections are formed and scaled.
- **Figure 5I loading:** taken in magnitude. With the signed loading, r is negative.
- **Figure 4 fits:** rebuilt from the Methods, since the fitting code is unpublished.

**Paper inconsistency:** Figure 5G's RIV D = 0.248 cannot give p = 0.078 at these sample sizes; the data give D = 0.368 at that p.

**Questions to a reader:** none.

### 3. Where the protocol was unclear

1. **A second deposit by the authors.** Zenodo holds the data every claim needs, but the protocol says only to list it under `inputs`. That left nowhere to attach findings about it. I recorded the FC121 finding as `about: data` and named the Zenodo record in its statement.
2. **Derived tables as the basis of a test.** "Outside data only supplies labels" conflicts with "an authors' deposit is one of the paper's datasets". I used the authors' trial-feature table for 3I/3J, added a link check against the recordings, and said so in the notes.
3. **Blocking for time.** I nearly blocked nine claims with `other` well before the deadline. I reversed this and tested them. The protocol has no `blocked_by` value for "not reached".
4. **`measured` under an assumed reading.** The rule "record the first reading listed" does not fit an outcome that rests on a different reading (5I). I recorded the value of the reading the outcome rests on.
5. **Ambiguous partial clause.** For fig4jk, "partially when the REV test alone holds" could mean significance only, or significance plus a statistic within tolerance. I read it as significance only and said so in the notes.
6. **Absence test with unusable labels.** For 5L the claims file does not say where turn labels come from. I took the code's manual labels and showed the turn-state test (p = 3.6e-06) as a variant.
7. **Development cache.** The protocol does not say whether caching reduced arrays during development is allowed. I kept them only in TMPDIR; the notebook streams everything.

### 4. Runtime and failures

- The notebook takes 38 minutes in the clean run (peak memory 1.9 GB); about 10 minutes of that is streaming 4.4 GB from Zenodo.
- The session ran from about 21:30 to 00:30 UTC.
- No run failed. The only errors were in my record-editing scripts (a duplicate outcome and a templating mistake), and both were fixed before the final check.
