I've completed steps 1 to 5 and the handover. `entry.py all` passes in 204 s with 0 errors, and the executed outputs match my development run. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| passive-properties | not reproduced: only Rin is within tolerance (1.21 GOhm); Cm 11.56 pF, Rs 19.9 or 31.6 MOhm depending on the fit, fVC 0.48 to 1.51 kHz |
| spike-shape | reproduced (0.909 ms, 37.7 mV) |
| supp-table45-features | partially reproduced: 6 of 9 values; resting Vm, 16 pA half-width and 16 pA frequency miss |
| spontaneous-firing | partially reproduced: mean 25.07 Hz matches, but cells range 2.6 to 53.2 Hz |
| fig2b-isi-peak | not reproduced (93.8, 80.0 or 18.5 ms by reading) |
| fig2c-no-amplitude-threshold-correlation | reproduced (Pearson p = 0.60 and 0.065) |
| fig3a-sag-rebound | reproduced (5 of 5 cells) |
| fig3b-sag-delay-isi | partially reproduced: sag 6.6 mV is below 10.3 ± 2.0; delay, first ISI and no-correlation hold |
| fig3d-fi-slope | not reproduced (3.75 Hz/pA against 2.79, though the relation is linear, R2 0.99) |
| fig3d-pause-increases | reproduced (rho 0.53, p = 0.006) |
| fig4-epsc-facilitation-depression | partially reproduced: no base reading meets all four conditions; 4 cells, single sweeps |
| fig6b-burst-delay | not reproduced (12 to 20 ms against 50); one sweep of one cell; rests on an assumption |
| fig6a-burst-frequency-increase | blocked (`other`): one cell, so the paired t-test cannot run |
| 5 model claims | blocked (`data_missing`): the four models are not public |
| morphology and 6 circuit claims | blocked (`other`), see protocol point 1 |

**2. Dataset, assumptions and questions**
- **Version:** v1 is the only published version and the one the paper cites.
- **Problems found in the files:**
  - Subject13's voltage recordings are labelled pA and hold values from -2079 to +353, which are not mV (major).
  - The dataset has fewer cells than the paper: IV 12 against 23, EPSC trains 4 against 6, 10-pulse EPSP 1 against 5 (major).
  - EPSC and EPSP files hold single sweeps, where the paper averaged 10 (major).
  - Nothing says which recordings make up the paper's groups. My firing gap-free set gives the paper's 9 cells, but two of them fire outside its 16 to 36 Hz range (major).
  - Minor:
    - four current-step files were recorded with a holding current that is not stored;
    - a Subject06 file named 100 Hz holds a 200 Hz train;
    - two folders carry dates that differ from their files' recording dates;
    - the data descriptor contradicts the paper and itself;
    - two IV cells are very leaky (59 and 318 MOhm).
- **Paper inconsistency:** the paper's own Rs and Cm, through its fVC formula, give 0.44 kHz, not the reported 1.2.
- **Models:** ModelDB 2018019 (GitHub mirror at commit ecc0deb) holds one stellate cell model on one morphology, not the paper's four. It is not an archive the registry reads, so I have no listing to propose.
- **Assumption:** for fig6b, spikes are detected at -30 mV. The sweep's spikes peak at -25 to -16 mV, so the claims file's -20 mV finds none. The question is recorded for the paper's authors, together with a request to deposit the models.
- **Questions to a reader:** none.

**3. Protocol points**
1. The protocol's two rules clash for claims marked `data: elsewhere` whose data are public nowhere: one says never `data_missing`, the other says such data stay `data: dataset` and `data_missing`. The checker rejects `data_missing` on these claims, and I cannot change `data` in the claims file. I used `blocked_by: other` and said why in the notes.
2. Several criteria ask for a 1 s window before the step or train, but the files hold only 228 ms and 158 ms. I used what was there and showed the cell's gap-free rate as a variant; the verdicts are the same.
3. The spike threshold the claims file treats as a "standard choice" does change the fig6b outcome on this data. I recorded -30 mV as an assumption (`assumed: true`).
4. The protocol does not say how to pick "the paper's n" cells when the dataset does not mark them. I used a stated rule (recordings in mV that fire, longest file per cell), which happened to give n = 9 and n = 5.
5. pyabf reads only from a path. To keep the files out of disk storage, I loaded each into an in-memory file (`memfd`).

**4. Runtime and failures**
- The notebook runs in about 3.5 min at 554 MB peak memory; the whole session took about 45 min.
- Fixed before the record:
  - one YAML colon-space error;
  - the checker's rejection of `data_missing` on `elsewhere` claims (point 1).
- eFEL returns no half-width for the 16 pA steps, which are sampled at 4 kHz, so that value comes from the Methods' reading.

Sources: [ModelDB 2018019](https://modeldb.science/2018019), [ModelDB GitHub mirror](https://github.com/ModelDBRepository/2018019)
