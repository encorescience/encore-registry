All 35 claims were tested and none is blocked: 24 reproduced, 9 partially reproduced and 2 not reproduced. The entry check passes with 0 errors, the notebook runs from a clean environment in 291 s, and the handover is built in `executed/duvelle-2021/handover/`. Nothing is committed.

## 1. Outcome per claim

| Claim | Outcome |
|---|---|
| sample-counts | partially reproduced: counts exact, but the chi-square test gives χ²=8.78, p=0.003, against the paper's 0.021, p=0.89 |
| fig1d-closed-door-pushes | partially reproduced: interaction F(4,72)=27.9 as in the paper; O3 post hoc p=0.156 |
| fig1e-one-way-pushes | reproduced (F(4,40)=21.4, as in the paper) |
| fig1de-one-way-learned-better | not reproduced (C1 Tukey p=0.44; Welch t on C1 alone p=1.5e-05) |
| fig1fg-first-quarter | partially reproduced: 3 of 4 C sessions; group F values equal the paper's |
| fig1i-time-per-box | partially reproduced, rests on an assumption |
| fig1j-speed-after-bell | partially reproduced: 4 of 5 sessions (C1 p=0.149) |
| fig1k, fig1l | reproduced |
| fig1m-correct-first-foraging | partially reproduced (O2 at distance 2 is significant) |
| figs3-goal-directed-faster | reproduced, F values equal the paper's |
| figs3-no-task-remapping | reproduced, seed-sensitive (one of five seeds puts the O2 fraction at 57.4%, under 60%) |
| fig2c, fig2i, fig2dj, fig2ek, fig2fl, figs4-non-place-cells | reproduced; several F values equal the paper's |
| fig2n-individual-remapping | partially reproduced: 9 connectivity-remapping cells against 13±1.3; the other counts are within tolerance |
| fig3bf, fig3cg, fig3jkmn, fig3rt | reproduced (fig3bf totals 4898/2811 exact, as are several F values) |
| fig3dh-no-door-overrepresentation | reproduced, rests on an assumption |
| figs5-field-shift | partially reproduced (Closed-Door C1 distance test p=0.027) |
| figs4mn, fig4a, fig4b, fig4c, fig4e, figs6cd, fig4gh, fig4h | reproduced |
| fig4d-limited-repetition | not reproduced (O2 median 0.075 against 0.10; the 2-field shuffle also differs) |
| tables2-cluster-quality | partially reproduced (waveform height 85.0 against 48.4 µV) |

## 2. Dataset, assumptions and questions

**The dataset.** Only v1 is published, so it is pinned. The two MATLAB 7.3 files hold MATLAB table objects. I parsed them in memory with `mat-io` (its v7.3 loader accepts a buffer), reading each file whole through the address the data proxy redirects to. The dataset holds derived rate maps, fields and cell types, and also the paper's code. Counts match the paper exactly, spikes and positions share one clock, and recomputed fields and correlations match the deposited ones. Problems found:
- Push rates labelled "per second" in the readme are per minute (minor).
- The waveform height column is about 1.7 times Table S2 (major).
- `place_field_data` has 123 all-NaN rows, one per cell-session without a field (minor).
- The deposited Fuhs matrices do not follow the paper's metric (minor).

**About the paper.**
- The deposited code computes Figure 4D on O1 where the text says O2; O1 gives the reported median of 0.10.
- The chi-square in the paper's text cannot come from the reported counts.
- The text says "not different" for O2-C1 against O1-O2, while Table 2 gives p=0.015.

**Assumptions.**
- fig1i: I adopted reading (a), the two-way ANOVA that Table 1 row I describes.
- fig3dh: dummy doors are placed at the middle of each outer wall.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings): the Figure 1I ANOVA design and variable, the Figure 3D/3H test areas and N, which fields enter the Figure S5D t-test, and which session's fields define the cells near the locked door in Figure 2O.

**Question to a reader:** one, in `questions/duvelle-2021.yaml`. For fig1i the criterion uses the proportion of time per box, but the legend says time per box. With seconds, every ANOVA term is non-significant.

## 3. Where the protocol was unclear, wrong or missing something

1. Several readings with different outcomes on a claim of absence (fig1i). The rules for readings and for absence conflict. I adopted the reading the paper best supports, marked the outcome as resting on an assumption, and asked a reader.
2. "Partially reproduced" when a criterion has no partial clause. Several criteria are conjunctions where one part holds and one fails. I used the protocol's definition ("holds only in part") and gave the reason in each claim's notes.
3. Code the paper deposited inside the dataset. The protocol has no case for it: it is not an outside input and the reader could not read it. I read it only to settle open details and record mismatches, and did not list it under `inputs`.
4. Using the dataset's derived data. The protocol does not say whether deposited maps and fields may stand in for recomputing from spikes. I used them, checked them against recomputation where cheap, and recorded this as a deviation.
5. Archive access guidance. `docs/archives/ebrains.md` suggests opening files with fsspec, which assumes range reads work. On these files, range reads through the data proxy took over 38 minutes without finishing and then failed with intermittent 500 errors. Reading each file whole into memory through the redirect target works; the helper retries the proxy. The guidance could say this.

## 4. Runtime and failures

The notebook takes about 5 minutes, with peak memory 4.5 GB. The first attempt at reading the files lost about 50 minutes to the slow HTTP range reads and a proxy 500; nothing else failed. The work finished around 13:02 UTC.

Untracked dotfiles, `.idea`, `.vscode` and a `scripts/` folder are in the checkout and were not created by me. My changes are the new entry `entries/duvelle-2021/`, `attempts/duvelle-2021-01.yaml` and `questions/duvelle-2021.yaml`.
