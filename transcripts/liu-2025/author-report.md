I finished steps 1 to 6. The entry passes `tools/entry.py all` (0 errors, notebook ran clean in 354 s), and the verifier's package is in `executed/liu-2025/handover/`. I did not verify my own work and committed nothing.

**1. Outcome per claim** (on DANDI:001541 version 0.260921.1805, the only published version, with the same files as the draft)

| Claim | Outcome |
|---|---|
| fig1b, fig1c (two claims), fig1d (two claims) | Blocked, data_missing (no oblique illumination in the dandiset) |
| beta-calibration | Blocked, data_missing (no phantom recording) |
| fig2a-fsd-highest-in-vessels | Reproduced, assumed (masks) |
| fig2b-rho2-lower-in-vessels | Partially reproduced, assumed (vessel 1/tau_c2 is 12% to 69% higher, not "similar") |
| fig2c-rho2-means | Not reproduced, assumed (vessel rho2 0.012 to 0.025 against 0.028 ± 0.0028; depends on the mask) |
| fig2c-rho2-not-zero-in-vessels | Reproduced, assumed |
| fig3a-permanent-fsd-reduced | Reproduced under reading (b), assumed (core box) |
| fig3c-permanent-core-expands | Blocked, data_missing (no OCT) |
| fig3b-permanent-ssd-fourfold-1h | Blocked, metadata_insufficient (the two candidate mice disagree) |
| fig3b-permanent-ssd-region-contracts | Blocked, data_missing (depends on fig3c) |
| fig3d-permanent-ssd-half-baseline | Blocked, metadata_insufficient (the two candidate mice disagree) |
| fig4a-transient-fsd-reduced | Reproduced, assumed (core box) |
| fig4b-transient-ssd-region-contracts | Reproduced |
| fig4-reperfusion-fsd-recovers | Not reproduced, assumed (partial recovery at the first entry after release, full recovery at the second) |
| fig4b-transient-ssd-falls-then-recovers | Reproduced under the one-half threshold, assumed (needs registration or smoothing) |
| fig4d-transient-ssd-half-to-quarter | Not reproduced, assumed (core box) |
| fig4d-transient-above-baseline-late | Reproduced, assumed (core box; outside the box stands in for outside the OCT outline) |

**2. Dataset, assumptions, questions**
- **What is in it:** per-pixel K(T) and fit maps only. There are no raw frames, oblique-illumination recordings, phantom, OCT, masks, ROIs or code, though the paper's Data availability says code will be deposited.
- **The fits check out:** the deposited fit parameters reproduce the deposited K(T) through Eqs. 2 and 3. This settled two open details: the exposure set, and beta' (per pixel, K² at 1 s).
- **Findings (9 about the data):**
  - Major: three mice where the paper has two, with no record of which stroke each had. sub-003 is the transient one; sub-001 and sub-002 both look permanent, and neither matches the paper's 21-week-old female.
  - Major: sub-003's three entries stamped 1.5 h are not labelled pre- or post-reperfusion.
  - Major: maps are not registered across sessions (shifts up to 67 px).
  - Major: the missing data listed above.
  - Minor: time stamps are hours labelled as seconds; `R` holds R²; every unit is "a.u."; FSD beta is 0.6992 where the paper says 0.72; sub-002's contrast files lack the 0.5 h recording.
- **Assumptions:**
  - Vessels are the top 10% of the baseline 1/tau_c1 map, with a second mask from rho1.
  - The core box is centred on the lowest flow during occlusion; a box centred on the lowest SSD is shown as a variant.
  - Maps are registered by translation.
  - sub-003's 1.5 h entries are in file order.
- **Questions for the paper's authors** (recorded as `methods_unavailable` findings): where the ROI boxes were and how large; whether the maps were registered; which mouse and pixels the masks used; which mouse is in Figure 3; which recordings are the 90-minute and 1.5 h measurements.
- **Questions to a reader:** none.
- **Not yet listed:** no other dataset of the paper was found on DANDI.

**3. Protocol gaps**
1. Claims needing two conditions when one is missing (Figure 1 epi against oblique): the protocol does not say whether to block or test the available half. I blocked them as data_missing and gave the epi values in the notes.
2. When the dataset holds more subjects than the paper and the readings disagree, `methods_underspecified` does not fit. I used `metadata_insufficient`.
3. The protocol asks to show any problem with the paper's figures, but the author gets no figures: the PDF is not supplied and the figure images could not be fetched. The figures would have identified the mouse in Figure 3 without looking at outcomes.
4. Registration is not mentioned as a check, though per-pixel ratio claims depend on it. I added it as a reading.
5. Section 3 says a data-check cell should load "only what it needs", but several findings come out of the shared data-check cells. I tagged those cells with both `sanity` and a `finding-` tag.

**4. Runtime and failures.** The notebook takes about 6 min with 2.7 GB peak memory. The work took about 40 minutes (21:17 to 21:56 UTC). Nothing failed. Two small things:
- I removed a stray `__pycache__` from the entry after the run, so the next `run` will be a real one.
- `git status` shows untracked files I did not create (shell dotfiles, `.idea`, `.vscode`, `.mcp.json`, `scripts/`). I left them alone, but the workflow should not commit them.
