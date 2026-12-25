**Verifier report, round 2: Huang, Liu et al. 2017 (eLife 6:e18834) on CRCNS tes-1**

The claims file has 25 claims, and the attempt record has 25 outcomes:
- 4 tested: 3 reproduced and 1 partially reproduced;
- 7 blocked because the data are missing (`data_missing`);
- 14 blocked as too large to run (`too_large`).

### 1. Outcomes

| Claim | Agree? | Comment |
|---|---|---|
| electrode-counts | yes | Cell 26: every per-subject count and both totals (1205 of 1380) match, under all three P014 readings and in both releases. |
| fig3a, fig3b, fig3c | yes | Cell 19: no file holds per-current, per-frequency or per-session values. |
| voltage-correlation and the 13 other `too_large` claims | yes | I accept the author's reading of the protocol for `too_large`. Some of the run-time figures behind the estimate are not in the outputs (section 2). |
| fig5e-p03-field-correlation | yes (blocked) | Cell 33: the P03 count is 48 with MNI pairs counted per electrode, which is within 45 ± 4.5. |
| fig5fg-pooled-correlation | yes (blocked) | Cell 33: no reading gives a cortical count within 405 ± 40.5. |
| depth-fields-as-strong | yes | Cell 29: 0.0593 and 0.0658 V/m on the current release; 5 of 32 readings pass, 0 on the earlier release. The outcome depends on which release is used, but that choice is not marked `assumed: true`. It is stated as a deviation and the data support it. Cell 36 adds independent support the record does not cite: the model slopes are about 0.8 on the current release and about 0.4 on the earlier one, against the paper's 0.83 and 0.68. |
| fig7-literature-slopes | yes, now | I said not_reproduced in round 1. With the release settled, cell 36 shows both means within tolerance in all 48 current-release rows, while P03 (0.848 to 1.095) is out in every row. The criterion defines only "reproduced", so partially reproduced is a fair use of the protocol. It rests on the substitute voxel model and on the sign set from the data; both are stated. |
| individual-anatomy-matters | yes, with a caveat | Cell 41: with MNI pairs, t(89) = 3.11 to 3.92. The registration-matched control still passes there (p = 0.021 to 0.027). `assumed: true` is set and the registration assumption is stated and reasonable. Caveat in section 3. |
| extended-fov-better | yes (blocked) | Cell 44: the occipital pad lies 52 to 100% below the original field of view in six subjects. The 9-montage variant is correctly kept out of the outcome. |
| csf-matters-for-magnitude, three-layer-skull-no-gain, dti-no-advantage | yes | None of these data are in the data set. |

### 2. Text the printed outputs do not support

- **Solve times.** The record (voltage-correlation notes) says "One solve … takes 21 to 52 s (… the model cell)", and cell 47 says "20 to 53 s at 1 mm (printed above)". Cell 20 prints 16 s (P010) to 42 s; cell 21 prints 48 s, at a tighter tolerance. The other run-time figures in cell 47 and the record are not in any output: "89 in 4.5 min on P03", and the capped notebook that "ran for 100 minutes". The conclusion does not change.
- **Run time.** The README says "about 30 minutes"; cell 48 prints a total of 18.9 min.
- **Finding 4.** It says "Nine claims cannot be tested for that reason", but the record has 7 `data_missing` outcomes.
- **Cell 14.** "the claims below show that it does not change the results" (counting voxel coordinates from 0). This is shown only for fig7 (cells 36–37), and there P09's r_E moves from 0.789 to 0.875. It is not run for individual-anatomy-matters.
- **Cell 31 and the depth-fields notes.** "Dividing by the nominal spacing gives a depth SD of 0.054 to 0.058" is true only for voxel pairs. With MNI pairs the depth SD is 0.042 to 0.051 (cell 29). Minor.
- **Cell 0.** "…and are twice the earlier release's under every reading" reads as if it were the paper's SDs. Cell 29 supports it only as current-release SDs being twice the earlier ones. Minor wording.
- **extended-fov notes.** "P04 has none": cell 44 shows 11 columns. Minor.
- **Helper module, not the notebook.** The `tes.pairs` docstring says the strict radius test is "shown not to matter"; no output shows this.
- **Finding 7** (the unmarked pasted voxels) names no notebook or output, although cell 44 shows the edge of the field of view.

Everything else checks against the outputs: the remaining "**Result:" sentences (cells 27, 34, 38, 42, 46), the Summary (cell 49), the README table and the record's notes.

The record states my round-1 reasons faithfully, mostly in my own words.

### 3. Round-1 points

**Resolved:**
- **1 (nominal pairing).** `tes.pairs` now takes the closest electrode within the radius and divides by the nominal spacing only in that reading. The divisor no longer changes the counts (cells 29 and 33).
- **2 (release).** The current release is the pinned one and both releases are shown. This is settled as far as the data allow; the correction notice is still unread.
- **3 (registration).** The affine is now fitted robustly, the landing check is printed, and the matched control is run for every reading (cells 40–41).
- **4 (pair counts).** Cell 33 checks them.
- **8 (variants).** The Corrected and base-0 variants are now carried through to the three fig7 numbers (cell 36).
- **Section C, extended-fov.** Checked (cell 44).

**Not changed, accepted:** problem 5 (`too_large`); the author's response cites the protocol.

**Still open, bearing on a conclusion:**
- **No single pair reading reproduces both tested claims that depend on the pair reading.**
  - depth-fields-as-strong passes only with pairs chosen in voxel coordinates (cell 29).
  - individual-anatomy-matters passes only with pairs chosen in MNI coordinates (cell 41).
  - The paper's pair counts do not decide between them. The voxel reading that reproduces the SDs gives P03 N = 69 against 45, and a cortical N of 453 against 405 (cell 33).
  - Each outcome meets its criterion's "one reading" rule, but both are fragile and neither the record nor the Summary says they rest on opposite readings.
- **individual-anatomy-matters rests on few pairs.** The MNI reading uses 376 pairs in total, against 629 with voxel pairs (cell 33). Some subjects have very few: 14 for P07 and 23 for P04 (cell 41). Every reading is also weaker than the paper's t(89) = 5.60, which the record does state.
- **The release choice is inferred, not documented.** The correction text has not been read, and the version of record predates it. That the version of record matches the post-correction release is plausible but unexplained.

### 4. Critical findings

No finding in the attempt record's `findings` is rated `critical`.

Finding 6 (the release scale) gives `versions`. Cells 4 and 17 show what it states in each version it names: both `old/data.tar.gz` and `old/HuangLiu2016dataset.zip` hold exactly half the voltages of `live/data.tar.gz`, in all 17 tables. It gives no `fixed_in`. `major` is the right rating: the pinned current release is correct by the evidence, and the descriptor does record that the data were updated.
