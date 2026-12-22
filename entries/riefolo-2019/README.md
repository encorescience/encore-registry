# Riefolo et al. (2019) from EBRAINS 9V51-TJT

Tests the findings of [Riefolo et al. (2019)](https://doi.org/10.1021/jacs.9b03505) that can be
tested on [EBRAINS 9V51-TJT](https://doi.org/10.25493/9V51-TJT), a workbook with the source data of
Fig. 3, one-photon calcium imaging of HEK cells expressing the M2 receptor. The two-photon, rat,
tadpole and photochemical data of the paper are not in it.

| Claim | Outcome |
|---|---|
| Sharp response to 30 pM iperoxo (IPX) | Reproduced (assumed) |
| Light does not alter the response to IPX | Not reproduced (assumed) |
| Trans-PAI induces responses at 10 and 30 pM | Reproduced (assumed) |
| 365 nm light reduces the responses | Reproduced (assumed) |
| 460 nm light restores them | Reproduced (assumed) |
| Diverse time courses in single cells | Reproduced (assumed) |
| PAI is active at picomolar doses, like IPX | Reproduced (assumed) |
| Docking pose and affinity (two claims) | Blocked: methods underspecified |
| Chemistry, SI controls, rats, tadpoles, two-photon (31 claims) | Blocked: data missing |

"Assumed" marks an outcome that rests on a choice the paper does not make. The paper gives no test
or threshold for a response in Fig. 3, so the claims file's rule is used. In the IPX recording the
light starts while the response is still fading, so the failed test does not show an effect of
light. A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

That the blocks which give the light times belong to this recording is an assumption: the bar beside
them has the colour the paper uses for PAI, and their times are those of a control without drug (Fig. S4.1A).

Before using the dataset, note that the last 20 minutes of the Fig. 3C sheet, titled 10 pM PAI, are
the traces of the same seven cells in the first IPX recording of the Fig. 3A sheet, and that no cell gives the drug or light times. The only
marks are unlabelled coloured blocks drawn on one chart of the Fig. 3A sheet, which put the light on
the first IPX recording 5 min earlier than the published figure. The attempt
record is [`attempts/riefolo-2019-01.yaml`](../../attempts/riefolo-2019-01.yaml).

- `reproduce_riefolo_2019.ipynb`: the calcium imaging claims and the data checks. It takes under a minute.
- `docking_riefolo_2019.ipynb`: the docking runs, with iperoxo docked back as a control under six placements of the
  added hydrogens and side-chain atoms, about 45 minutes on 4 CPUs. The control's result depends on the placement, and PAI is docked under one only.
- `riefolo.py`: loading the workbook, its chart marks and the data descriptor, F/F0, response sizes and the response rule.
- `docking.py`: the receptor models, the ligands and the docking runs.
