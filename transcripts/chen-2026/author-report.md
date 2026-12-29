All 18 claims of `chen-2026` were tested and none is blocked: 10 reproduced, 5 partially reproduced, 3 not reproduced. The entry passes `lock` and `all`, and the handover folder is written. I did not verify my own work or commit anything.

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| source-data-link | **not reproduced** | 27/27 mice; 53% of traces and evoked integrals; 0/27 mice on spontaneous integrals |
| fig6e-anxa1-evoked-reduced | reproduced | p = 1.3e-20, d = 2.05 |
| fig6e-anxa1-evoked-per-mouse | reproduced | 7 of 8 mice |
| supp7c-anxa1-evoked-all-powers | reproduced | 4 of 4 powers |
| fig6f-anxa1-spontaneous-reduced | reproduced | 1064 and 798 transients, p = 4.8e-72 |
| fig6f-anxa1-spontaneous-per-mouse | partially reproduced | 5 of 8 mice (paper 6) |
| supp8c-calb1-spontaneous-not-reduced | reproduced, narrowly | p = 0.051 |
| supp8e-calb1-evoked-reduced | reproduced | 4 of 4 powers |
| supp8e-calb1-few-mice-reduced | partially reproduced | 4 of 7 mice (paper 2) |
| cohens-d-anxa1-larger | **not reproduced** | 2.05 and 1.40 (paper 2.05 and 0.76) |
| fig1d-lrrk2-enriched-vulnerable | reproduced | p = 4.6e-6 |
| fig2b-rab3-phosphorylation | **not reproduced** | 1694 altered (paper 289); RAB3 in the opposite direction |
| fig2eg-prab3-increased | reproduced | 4 of 4 comparisons |
| fig3d-rim-binds-unphosphorylated | partially reproduced | 3 of 4; RILPL2 has no pairs to test |
| fig4d-fewer-active-zones | partially reproduced | holds in the deposited values, not in the re-analysed images |
| fig4i-rim1-reduced | reproduced | p = 0.0245 |
| fig5-bassoon-vulnerable-axons | partially reproduced | 5 of 6 parts |
| fig5j-no-axon-loss | reproduced | p = 0.117 |

## 2. What was found

**Dataset**
- **Major:** the Calb1 recordings are not the ones behind Supplementary Figure 8. None of the 384 published traces is in its mouse's file. The published values give the paper's d = 0.76, so that difference comes from the recordings.
- **Critical, already fixed:** version 0.260825.1457 had wrong power labels for mice 3742 and 4885. They are correct in 0.261203.1325.
- **Minor:** mouse 4398's recording ends during the window of its last train.
- **Minor:** the files hold eight powers and trains as close as 15 s. The Methods give four powers and at least 20 s.

**Paper**
- Figures 6 and S7 show mice 3742 and 4885 at the wrong powers. The reductions hold with the corrected labels.
- The Figure 2B volcano plot equals the PRIDE abundances after median normalisation, with the sign reversed (r = -1.000 over 5366 peptides). Either the PRIDE column names or the plot is reversed.
- The volcano table has 254 altered peptides, not 289.
- One Figure 5 wild-type section is entered twice. Counted once, the Aldh1a1+ density result has p = 0.058, not 0.034.
- The record also covers the code's window, the test named in the Figure 1D legend, and the Figure 4E count.

**Assumptions:** no outcome rests on one. The width of the imputation Gaussian (0.3 SD) is assumed in a Figure 3D variant only.

**Questions for the paper's authors**
1. Was dividing the spontaneous integrals by transient duration intended?
2. How were the phosphopeptide abundances normalised?
3. Which is reversed, the PRIDE column names or Figure 2B?

**Questions for a reader** (`questions/chen-2026.yaml`)
1. Should the spontaneous measure be divided by duration, as the published values are? That would make the per-mouse claim reproduced, the link partially reproduced, and supp8c not reproduced.
2. Should Figure 2B be median normalised? That would make it partially reproduced.

**Blindness:** I saw no earlier results. The claims file header mentions attempt chen-2026-02. The checkout still holds `transcripts/chen-2026`, `papers/datasets/chen-2026-evidence.yaml` and `papers/datasets/chen-2026-population.yaml`; I did not open them. The DANDI release notes do describe the corrections.

## 3. Protocol points

1. **A criterion that differs from the paper's evident method.** The protocol covers missing details and misreadings, not this. I applied the criteria as written, showed the paper's method as a variant, and asked a reader.
2. **Part 4 of the link claim** says "integrals computed here", which leaves the measure open. I used the plain integral.
3. **Problems in the paper's other deposits** (PRIDE, Zenodo) have no place in the findings, since data findings are about the listed dataset. I recorded them as `about: paper`.
4. **A finding seen only in the old version** needs data that version lacks. The finding cell reads the LED trigger from the newer files.
5. **RILPL2 is absent from one condition**, so the paired test cannot run. I counted it as not holding and noted that the absence agrees with the claim.
6. **Zenodo is an archive the registry reads.** The paper should be listed on Zenodo 10.5281/zenodo.19930567. PRIDE and the BioImage Archive have no page under `docs/archives`.

## 4. Runtime and failures

- **Runtime:** the notebook took 232 s in the last run and 397 and 585 s in earlier ones, depending on the image server. `entry.yaml` says 10 minutes. The work ended at about 07:10 UTC.
- **One failed run:** the first full run stopped when one image download failed after six tries. I added more retries, and the three runs since have passed.
- **Image analysis:** `fiji.py` is my port of ImageJ. It agreed with ImageJ 1.54p on 167 of 168 images during preparation; the other was not compared. Its bassoon percentages are still more than twice the paper's, and I did not find out why.
- **Not re-run:** the Imaris segmentations (Figures 1 and 5) and blot quantification, as the criteria specify.
