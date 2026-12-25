I've finished steps 1 to 6 for bianchi-2022 and ran the handover. `tools/entry.py all` passed with 0 errors, and both notebooks ran from a clean environment. Nothing is committed.

**1. Outcome per claim**

| Claim | Outcome |
|---|---|
| lab2-recordings | reproduced (7 cells, 350 traces; input resistance 159.2 against 141.6 ± 25.95 MΩ; resting −68.0 against −67.4 mV, uncorrected) |
| fig1-dbl-increases-with-current | reproduced (7 of 7 cells under every reading) |
| fig2a-dbl-up-to-60mv | reproduced (57.1 mV) |
| fig1-ap-amplitude-unchanged | reproduced (p = 0.080 for peak voltage, p = 0.629 for AP amplitude) |
| fig2b-threshold-increases-with-current | reproduced (7 of 7 cells, threshold rises 9.6 to 24.9 mV) |
| fig6-cells-differ-dbl-range (also uses the ModelDB traces) | reproduced (DBL ranges 15.1 and 9.4 mV; the faster-firing cell has the larger range) |
| fig5-dynamic-model-fits-two-cells | partially reproduced, rests on an assumption (DBL within 2.5 mV, but 2 extra spikes at 0.3 and 0.35 nA) |
| fig6-dbl-deviation-few-mv | reproduced, rests on an assumption |
| fig7-predicted-shifts | reproduced, rests on an assumption (holds with the shift at the step's end; with the maximum over the step the Ca²⁺ kinetic shift is larger than Na⁺'s) |
| fig8-ion-concentration-change | not reproduced, rests on an assumption (4.6 mM Na⁺ and 14.2 mM K⁺ change, not about 20 mM) |
| fig2a-labs-differ, fig3a-threshold-shift-10mv | blocked: `data_missing` |
| fig3bc, fig4a, fig4b, fig9 | blocked: `methods_underspecified` (models not deposited, parameters not given) |

**2. Dataset, assumptions, questions**
- **Version and contents.** I pinned v1, the only published version. It holds 35 ABF files: 7 cells × 5 repeats × 10 sweeps, voltage only, at 10 kHz, with a 500 ms step. No file is a copy of another. The traces carry no junction-potential correction, which is why the Methods' −67.4 mV is an uncorrected value.
- **Findings about the data:**
  - Major: the 32 laboratory 1 cells are not public anywhere.
  - Minor: the files record no injected current, so each sweep's current is taken from its index.
  - Minor: the data descriptor's slicing solution differs from the paper's.
  - Minor: the resting potentials span about 1.5 mV beyond the stated −74 to −62 mV at each end.
- **Findings about the paper:**
  - The paper's "cell 170518_4e" is a single repeat (one file) of cell 170518_4.
  - In the deposited model, `can2.mod` uses a variable `qt` it never sets, so the model as deposited produces NaN in NEURON 9.
- **Assumptions:**
  - `qt` is set the way the model's other Ca²⁺ channels set it, with `qt = 1` as a second reading; the two agree within 0.11 mV.
  - The starting ion concentrations for fig8 are taken from the laboratory 1 solutions, with NEURON's defaults as a second reading.
- **Questions for the paper's authors** (recorded as `methods_unavailable` findings): which `qt` their runs used, the starting concentrations for Figure 8, and the eFEL settings.
- **Questions to a reader:** none.
- **ModelDB pin.** I read ModelDB 266900 from its GitHub mirror at commit 259055e. While preparing, I checked that it is identical to version 18 apart from `desktop.ini`.

**3. Where the protocol was unclear or did not fit**
1. A `data: elsewhere` claim whose model or simulation is not deposited anywhere: the protocol forbids `data_missing`, but none of the listed reasons fits well. I used `methods_underspecified`.
2. The claims file's standard choice of spike detection (eFEL's −20 mV crossing) states it "cannot change" the result, but it fails in cell 170529_2, whose DBL rises above −20 mV. I used detection by peak prominence and showed the eFEL version as a variant; it gives the same outcomes, so no assumption was needed.
3. Deposited model code that cannot run as published has no step in the protocol. I ran every plausible fix and marked the outcomes as resting on an assumption.
4. The archive guidance says to read files into memory, but pyabf only accepts a file path. I patched its file reads so the files are parsed from memory. The NEURON model has to be compiled from files, so it is written to a temporary directory; this is code, not dataset data.
5. For a criterion that "holds under either" reading, the rule to record the first listed reading in `measured` does not say what to do when only the second one matches. For fig7 I recorded the step-end reading, the one that matches.

**4. Runtime and failures**
The full run takes about 1 minute for the dataset notebook and 1.6 minutes for the model notebook, with peak memory under 0.3 GB. Work took about 40 minutes of the 5 hours. Nothing failed in the final runs. The untracked dotfiles at the repository root, `scripts`, and `entries/bianchi-2022/.claude/` were created by the harness, not by me, and I left them alone.

Files are in `entries/bianchi-2022/`:
- reproduce_bianchi_2022.ipynb
- model_bianchi_2022.ipynb
- dbl.py
- model.py
- README.md
- entry.yaml
- requirements.in
- requirements.lock.txt

The attempt record is `attempts/bianchi-2022-01.yaml`.
