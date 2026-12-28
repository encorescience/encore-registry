The entry is at `entries/mantas-2024` and the record at `attempts/mantas-2024-02.yaml`. The locked run passed in 90 s, `check` gives 0 errors, and the handover files are built. Nothing is committed. Of 38 claims, 5 are reproduced (2 on an assumption), 7 partially reproduced and 26 blocked. I came across no earlier attempt's results.

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| `figs2-evoked-da-dcp-ccp` | Reproduced, on an assumption | 1.38 z in dCP, 0.71 to 0.72 in cCP; p = 0.0017 to 0.0021; two mice per site |
| `fig3d-anxa1-ramp-to-touch` | Partially reproduced | Direction holds in all 8 readings; no reading passes every test |
| `fig3e-dlight-dcp-ccp-reward` | Partially reproduced | cCP half holds; dCP ANOVA p at least 0.27 |
| `fig3fg-auc-change-from-baseline` | Partially reproduced | All three changes positive; cCP second window passes in 1 of 8 readings (corrected p = 0.0499) |
| `fig4b-speed-correlation-dcp` | Partially reproduced | dLight p = 0.019 to 0.029, Anxa1 p = 0.15 to 0.17, against permuted samples |
| `fig4b-speed-correlation-ccp-negative` | Reproduced | Mean r = -0.116, negative in 7 of 7 recordings |
| `fig5c-tetx-locomotion` | Reproduced | Linear speed -28.5%, angular speed -35.5%, immobility up at every threshold |
| `fig5e-early-models-locomotion` | Reproduced | Closer to the early models than to MP-middle in all three measures |
| `fig6c-maze-locomotion` | Partially reproduced, on an assumption | Group effect p = 0.0174, but the difference is on day 1, not day 4 |
| `fig6d-maze-preference-learning` | Partially reproduced | Interaction p = 0.092 to 0.156; every other part holds |
| `fig6d-maze-efficiency` | Reproduced, on an assumption | Interaction p = 0.035, but below 0.05 in only 5 of 12 variants |
| `fig6j-reaching-accuracy` | Partially reproduced | Four of five parts hold; Arch against controls on day 4 p = 0.19 |
| `fig1b-anxa1-downregulated-rnaseq` | Blocked (other) | No cMfn2KO data public; the MitoPark half agrees (log2 fold change -1.02) |
| 12 histology, cell-count, tracing and RT-qPCR claims | Blocked (data missing) | Not deposited |
| 3 nosepoke claims (`fig3i`, `fig3kl`, `fig3o`) | Blocked (data missing) | Not deposited |
| 10 motif claims (`fig4c` to `fig4h`, `fig5g` to `fig5m`) | Blocked (data missing) | The files hold a different motif labelling |

No outcome depends on the random seed.

## 2. Findings, assumptions and questions

**Dataset findings, major:**
- The motif labels run 0 to 41, while the paper's 37 motifs are numbered up to 46.
- One open field session (816510, 2024-06-10) has labels from yet another segmentation.
- The maze files have no zone entries, trials, rewards or spatial scale.
- Four evoked-release mice are labelled wild type, but their opsin needs Anxa1-Flp.
- One evoked-release session (776769, 0.1 mW) responds about 0.7 s late.
- Photometry and video lengths differ by more than 5% in 12 of 90 sessions.
- There are 59 water recordings against the paper's 38, and nothing marks which were used.
- Arch day 1 sessions are labelled as laser on after the first reach, where the paper has the laser off.
- The nosepoke, histology, image and RT-qPCR data are absent.

**Dataset findings, minor:**
- The evoked-release sessions are described as self-stimulation, but the trains follow a fixed schedule.
- There are five Arch mice from before the preprint, where the legend has six.
- 94 sessions are from mice older than the stated 2 to 6 months.

**Assumptions that affect an outcome:**
- Evoked release is compared with all laser powers pooled and the session as unit.
- Maze speed is taken from the tail base.
- A maze zone entry is the body point entering a 90 px disc.

**Questions for the paper's authors:**
- Which windows, touch events and recordings enter Figure 3D to 3G?
- Which measure and test compare evoked release in dCP and cCP?
- Which immobility threshold and body point were used for speed?
- How were the maze zones defined, and do the central drops count as rewards?
- Is the reaching threshold 0.1 or 0.2 cm, and which mice were used?

The record also notes three problems on the paper's side:
- The cited Zenodo DOI is not registered.
- The Results and Figure S5H disagree on PC4.
- The GEO deposit has no cMfn2KO data.

I asked no question of a reader.

## 3. Where the protocol or claims file was unclear

1. **Blocking `fig1b`.** The claims file keeps it blocked when GEO lacks half the data, but `check` rejects `data_missing` for an `elsewhere` claim. I used `other`.
2. **Two z-scores.** The claims header asks for the claim to hold under both, while the Figure 3 criteria say "under a reading". I required both, which makes `fig3fg` partial.
3. **Immobility.** The header judges it only where a threshold is given, yet two criteria need it. For `fig5c` I ran four thresholds, which agree. For `fig6c` I left it unjudged.
4. **Options the criterion does not name.** The protocol does not say how to pick among values such as zone size when the result is borderline. I used the middle size, marked it as assumed and showed all 12 variants.
5. **Supplement.** The claims' readers did not have it, but the author must search it. I used it for method details and comparison only.
6. **Readings that differ by subset.** The evoked-release criterion lists pooled and per-power readings without saying which decides. I took pooled as the assumption; 2 mW alone is not significant (p about 0.16).
7. **Mouse count in `fig6j`.** The criterion says to use all 18 mice, but the files have 17 from before the preprint, and 16 under one limb rule. I used those and reported it.
8. **Blocked claims with a partial result.** The protocol does not say whether to show one. I included the MitoPark half and the deposited motif labels as variants that decide nothing.

## 4. Runtime and failures

- **Timing:** the notebook takes 90 s, about 30 s of it streaming the 525 NWB files. The work ended around 10:12 UTC, well before the 13:46 cut-off.
- **Not seen:** bioRxiv refused requests (HTTP 429), so I never saw Figure 3D.
- **Failed run:** none in the final notebook.
- **Leftover:** the sandbox left an empty `.claude` folder in the entry directory. It holds no files, so git will ignore it.
