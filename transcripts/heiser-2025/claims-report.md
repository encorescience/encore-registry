I wrote `claims/heiser-2025.yaml`. The quote checker reports 45 claims, 44 quotes, 83 statistical values and 0 problems. Nothing is committed.

**Text read**
- **Paper:** the version of record, from Europe PMC (PMC11992252, open-access JATS). It includes the main text, figure legends, Methods and Data/Code availability.
- **Supplement:** the supplementary PDF (MOESM1), read from the same text file: Table S1 (tests and exact p-values), Table S2 (each mouse's ID, sex, strain, group and neurons per session) and Figures S1 to S8. The text was legible, so I did not open the PDF.
- **Not read:** the Source Data workbook and Peer Review file, which are not under `paper/`. No claim needed them.
- **Code:** Wahl-lab/Heiser_BrainwideMicrostrokes, tag v1, commit 2bc9f982a7805f62087403634660c4a9a51cc74b (via Zenodo 10.5281/zenodo.14906653). Where the Methods are silent, I took these details from it: PVC slope computation, decoder settings, reward-zone widening, the Fig 5D pair fraction and its denominator, using the last three healthy sessions, transition shuffles, and the group rule.

**Counts**
- 45 claims: 44 with quotes, 1 `inferred` (`figs1c-sphere-counts`, read from Table S1).
- 30 claims carry `statistics`, 28 carry `expected`, and all 45 have a criterion.
- I wrote no link claims, since the protocol leaves those to the author. The criteria use the Table S2 groups, and `fig3a-outcome-groups` tests that grouping against the behaviour data.

**Details left open, with the readings named**
- **Phase cut-off:** the Methods put day 7 in early. The code cuts early differently for different panels: days 1 to 7 for transitions, PVC pairs starting before day 6, and days 1 to 6 for Fig 5. The Methods cut is the main reading and each panel's code cut is a variant.
- **Place cell over a phase:** the helper that decides this (`quantify_stability_split`) is missing from the repo. Readings: a place cell in at least one session of the phase, or in at least half of them.
- **Place cell parameters:** the Methods say 3σ transients and a 6x in/out ratio; the code's parameter file has 4 and 7. Methods are the main reading, the code a variant.
- **PVC maps:** the Methods use dF/F maps; the code uses CASCADE spike-rate maps (variant).
- **PVC slope unit:** neither paper nor code states it. I took the per-metre scale, which matches the paper's values and the README example.
- **Tukey-Kramer family:** either all group-by-phase means, or simple effects within each phase and group.
- **Bonferroni family:** read as the transitions each panel shows (2 or 9).
- **Fig 4G "Healthy-Healthy":** all healthy session pairs, or consecutive sessions only.
- **Fig 5D measure:** place-cell pairs above the 95th percentile over all place-cell pairs (code), or the place-cell share among the pairs above the percentile.
- **Fig 5G "close to" a reward zone:** within 20 cm, within 40 cm, or the nearer half of the non-zone track. The field position is undefined (centre of mass assumed), and which pairs count is also open (dF/F-correlated pairs main, spatially correlated pairs a variant).
- **Fig 1E 60% licks in zones:** for the mean mouse, or for most mice.
- **Fig 1G stability:** computed over all cells or over place cells only.
- **Missing mice:** S5B leaves out mice without naming them, and Fig 3D excludes one Recovery mouse without naming it.

**Gaps and inconsistencies recorded in the file**
- **Text vs Table S1:** they disagree in two places. Fig 3F late p is 0.007 in the text and 0.006 in the table; Fig 4C Healthy-Stroke Recovery p is 0.009 in the text and 0.010 in the table.
- **Figure S5D:** the Results cite a Figure S5D that does not exist; the matching panel is S5B.
- **Fig S2C open field:** p = 0.006 in the legend, 0.024 in Table S1.
- **Missing code:** several helper modules are imported but absent. There is no code for Fig 1F–G, 3A, 5B, 5E–G or the supplementary figures, and the statistics were run in Prism.
- **Missing parameters:** the group rule's late-phase settings live in the lab database, not the repository.

Nothing missing from the paper stopped a claim from being written.
