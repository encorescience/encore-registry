I tested 33 of the paper's 41 claims and blocked 8. Twenty-seven reproduced (two of them resting on an assumption), five partially reproduced and one did not reproduce. The entry passes `python tools/entry.py all` (0 errors, the notebook runs in 16 s), and the handover is built in `executed/zemel-2023/handover/`. Nothing is committed, as instructed.

**1. Outcome per claim**

| Claim | Outcome |
|---|---|
| fig1f, fig1g, fig1h, figs1c | reproduced |
| figs1d-spine-areas | partially reproduced: D = 0.249, paper says 0.19 ± 0.019 |
| figs1e-spine-density-profile | reproduced, resting on an assumption |
| supp1-shutu-surface-areas | blocked, data_missing |
| cm-surface-area-similar | reproduced; the ShuTu comparison could not be tested |
| table1-passive-minor-differences | not reproduced: 40 C input resistance, caused by a data error |
| fig2dg, fig2eh, fig2-max-depolarization, table1-spontaneous-rate | reproduced |
| table1-shared-spike-properties | partially reproduced: the AHP differs, as in Table 1 itself |
| fig3bd, fig3-temperature-raises-rate | reproduced |
| fig3-instantaneous-steady-state | blocked, data_missing |
| fig4c, fig4d, fig4g, fig4h, figs4-1, figs4-2 | reproduced |
| fig5a, fig5c | reproduced on spikes/s only |
| figs5-1-tea-washout | reproduced |
| figs5-2-other-blockers-evoked | partially reproduced: one iberiotoxin cell went from 2 to 87 spikes |
| fig6b, fig6c, fig6ef, figs6-1, fig6hij | reproduced |
| the three fig7 claims | blocked, data_missing: no per-bird values |
| genomics-kcnc3-in-zebra-finch (NCBI RefSeq) | reproduced, resting on an assumption |
| genomics-kv31-conserved (NCBI RefSeq) | reproduced |
| genomics-kcnc1l-paralog | blocked, not_runnable |
| fig8a | reproduced; the depolarization-rate test could not be run |
| fig8-aut5-waveform-shifts | blocked, data_missing |
| fig8bd | reproduced on spikes/s only |

**2. What was found about the dataset**

The dataset is one workbook of per-cell summary values. It has no traces, spike times, reconstructions or per-bird values. Most of the paper's t, U and F statistics come back from it to the printed digits.

Problems in the data:
- **Fig.4H copies Fig.4D (major).** The 4-AP sheet holds the TEA ratios. Rebuilding the 4-AP ratios from the Fig.4 supplement 1C/D sheet gives the legend's t = 2.499.
- **Two input resistances are ten times too large (major).** Two AId cells at 40 C are stored at 926 and 772 MΩ, while their tau/Cm gives 92.5 and 77.3. Corrected, the test gives Table 1's t = 3.280.
- **Fig.7 is pooled (major).** It is one row per gene, so the three in situ claims cannot be tested.
- **No traces or reconstructions (major).** This blocks the instantaneous and steady-state frequencies, the ShuTu areas, and the AUT5 peak, threshold, AHP and depolarization rate.
- **Spine-area KS statistic (major).** The data give D = 0.249 against the paper's 0.19.
- **Minor:**
  - The XE991 AId paired t values (−1.82 and 1.44) differ from the legend's 0.14 and 0.144.
  - The spine-density profile sheet has no branch identifiers.
  - The Fig.6 supplement sheet holds the inverse of the ratio the Results define.
  - The Fig.1G sheet has six stray unlabelled cells outside its table.

Problems in the paper:
- Some printed group sizes differ from the deposited data, whose values give the paper's own statistics: Table 1's N = 10 and N = 11 at 40 C, and N = 7 in the Fig.4G/H legend.
- The "76% larger" repolarization rate at 24 C does not follow from the printed means (they give 64.5%).
- Fig.8B's F(5, 30) = 32.40 gives p = 3.1e-11, not the printed 3.1e-12.
- The KS legend's D = 0.19 and p = 7.8e-16 disagree with each other at these sample sizes.
- The legend calls the spine-density test Welch's, but its t and p are those of a Student's t-test on the deposited values.

Assumptions (both marked `assumed: true`):
- **Unimodal spine profile.** I counted a second peak only if it stands out by 10% of the main peak. Reading the claims file's rule literally (any bin above both neighbours) would make it not reproduced. All four readings are shown.
- **KCNC3 identity.** I used a BLAST-like local alignment, which gives 67.1%. Global readings give 59.1% or 77.8%, both outside the tolerance.

Questions for the paper's authors: how the spine-density profiles were averaged; which alignment and isoforms gave 68.32%; why the sphericity correction differs between experiments; and how many birds Fig.7 used, with which test.

Questions to a reader: none.

**3. Where the protocol was unclear or did not fit**
1. A claim where part of the criterion cannot be tested because the dataset lacks it (fig5a, fig5c, fig8a, fig8bd, cm-surface-area) has no defined outcome. I recorded "reproduced" on the testable parts, with a deviation and notes naming what was untested. I also left out `measured`, because the schema needs one number per expected value.
2. The protocol's clock check (spikes against trial tables) does not apply to a deposit of summary values. I said so in the notebook.
3. "Check for recordings deposited more than once" is built for recordings. I compared every column with every column across sheets, which found the Fig.4H copy.
4. `inputs.source` asks for a DOI or a repository at a commit. NCBI proteins have neither, so I used versioned RefSeq accessions as the pin.
5. The open detail B reading (a) prescribed by the claims file gives an extreme value for the iberiotoxin percentage. I followed it (partially reproduced) and showed reading (b), which would make the claim reproduced.

**4. Runtime and failures**

The authoring took about 25 minutes (13:18 to 13:43 UTC), and the notebook runs in 16 s. The only failure was the first `all` check, which rejected a major finding that had no notebook cell; I added the cell and it passed. The untracked dotfiles at the repository root (`.bashrc`, `scripts` and others) are sandbox device mounts that were there before this run. They are not part of the entry.
