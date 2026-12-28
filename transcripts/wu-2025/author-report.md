The attempt on wu-2025 is finished: 33 of 38 claims reproduced, 4 partially, 1 not reproduced and none blocked. The entry passes its checks with 0 errors, ran from a clean environment, and the verifier package is in `executed/wu-2025/handover/`. I did not commit or push anything.

**No network was trained here.** The nine claims on Figures 6 and 7 are tested on the authors' stored network outputs, so they check the paper's conclusions from those networks, not the training.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| stimulus-label-link (added by me) | reproduced |
| fig1f, fig1g, fig1h, figs2a, figs2b, figs2cd (2) | reproduced |
| **fig1e** (sinusoid obeys the symmetry) | **not reproduced**, seed sensitive |
| fig3, figs3, fig4a, fig4b, fig4-s2-s20 | reproduced |
| fig5a-many, fig5a-s14, fig5b-many, fig5c, fig5e, fig5f (2), figs4c, figs4cf | reproduced |
| **fig5a-contrast-symmetric** | **partial**: S14 holds; S4 does not (corrected p = 0.092) |
| **fig5b-strongest** | **partial**: the first five of six hold |
| **fig5d** | **partial**: the weight agrees; r2 is 0.210 against 0.252 ± 0.025 |
| fig6 (4), fig7bc, fig7ef, fig7dg, fig7k | reproduced, on stored outputs |
| **fig7ij** | **partial**: part 1 holds in 8 of 8 cases, part 2 in 31 of 32 |
| appendix1, appendix2 (2) | reproduced |

- **fig1e:** this is not evidence against the paper. The test splits each fly's trials at random. The protocol's fixed seed gives p = 0.046, four other seeds give p of 0.095 or more, and 4.2% of 1000 further splits fall below 0.05, about what chance gives.
- **fig4b:** support is weak. It holds under the Figure S4A reading (p = 0.036) and not under the Figure 4 reading.
- **figs2a:** it depends on a fly selection the paper does not mention (p = 0.0088 with it, 0.17 without).

## 2. The dataset, assumptions and questions

**Findings about the data**
- **Critical:** every recording is deposited twice, so the 220 files are 110 recordings.
- **Major:** the first of two runs is missing for S15 and S16. This explains the fig5d shortfall: the published values, which include both runs, give 0.2524.
- **Major:** the recordings for Figures 1 and S2 are absent. They are in the paper's code repository.
- **Major:** nothing in the files says what the stimuli are.
- **Minor:** 74 flies appear as 110 subject ids and 184 subject folders.

The other 22 stimuli match the authors' per-fly values exactly.

**Assumptions:** no outcome is marked as resting on one. The third-order estimator in Appendix 2 is my own choice, which the criterion leaves open.

**Questions for the paper's authors**
- Which flies are in Figures 1 and S2? Their code gives 10, 12, 14 and 17 flies where the legends state 9 or 8.
- Is the correction for 6 comparisons, or for the fewer left after pooling?

**Questions for a reader:** none.

## 3. Points where the protocol was unclear

1. **Data found only in the paper's repository.** It is unclear whether a code repository counts as "another public archive". I set the eight Figure 1 and S2 claims to `data: elsewhere`.
2. **Editing the claims file.** The author may only add link claims, yet `data`, `where` and `depends_on` depend on what the dataset holds. I changed only those fields and added the link claim. Statements, expected values and criteria are unchanged.
3. **Link criteria.** They are written after seeing the data, and the protocol does not say so. The criterion and the record state it.
4. **Stored model outputs.** The protocol does not say whether an authors' outputs can stand in for a rerun. I tested on them and recorded the deviation on every network claim.
5. **Inputs that are public but temporarily closed.** No block reason fits. The training images are closed to outside access until 4 January 2027, and I did not try to get around that.
6. **Claims of absence tested with a random split.** The fixed seed decides the outcome, so about 1 in 20 such claims fails by chance. I applied the rule as written.
7. **Files that disagree with the Methods.** It is unclear whether this is about the data or the paper. The gray periods last 1 s, not 2 to 3 s, and I filed that under the paper.

## 4. Runtime and failures

- The notebook takes about 2 minutes, and the whole run took about 45 minutes.
- An early scan of mine saved the turning traces to a 143 MB scratch file, against the instruction to stream only. I deleted it and rewrote the scan. The entry itself only streams.
- I also cloned the paper's repository to temporary storage to read it. The entry fetches those files over HTTPS.
- One development scan timed out and was fixed, and the first draft of the attempt file was invalid YAML and was regenerated.
- **Before the workflow commits:** `git status` lists untracked names such as `.bashrc`, `.gitconfig`, `.mcp.json`, `.vscode` and `scripts`. I did not create them; most look like sandbox placeholders, though I did not inspect them. Three modified site files under `tools/` were also there before I started. Only `claims/wu-2025.yaml`, `attempts/wu-2025-01.yaml` and `entries/wu-2025/` are mine.
