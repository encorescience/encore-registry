# Bjerke et al. (2021) from its three derived EBRAINS datasets

Tests the findings of [Bjerke et al. (2021)](https://doi.org/10.1016/j.isci.2020.101906) on parvalbumin (PV) and calbindin (CB) neurons across the mouse and rat brain, with
[BT8X-FN9](https://doi.org/10.25493/BT8X-FN9) (mouse PV), [KR92-C33](https://doi.org/10.25493/KR92-C33) (rat PV) and [TT2Y-23N](https://doi.org/10.25493/TT2Y-23N) (mouse CB), version v1 of each.

Of 57 claims, 46 are reproduced, 3 partially reproduced, 2 not reproduced and 6 blocked. An asterisk marks an outcome that rests on an assumption about a method or a wording the paper leaves open.

| Claim | Outcome |
|---|---|
| Isocortex and retrohippocampal region have the highest mean PV densities | Reproduced |
| PV, isocortex highest in VISam and lowest in PERI | Reproduced |
| PV, sensory cortices above gustatory, visceral and prefrontal areas | Reproduced |
| PV, olfactory areas highest in DP, low in AOB | Reproduced |
| PV, parasubiculum densest of all regions | Reproduced |
| PV, posterior amygdalar nucleus densest of the cortical subplate | Reproduced |
| PV, CP above STRv, PALm highest of the pallidum | Reproduced |
| PV, mammillary body and ventral geniculate stand out | Reproduced |
| PV, midbrain highest in SCs, IC and PRT above the median | Reproduced |
| PV, sensory pons and medulla above motor and satellite parts | Reproduced |
| CB, isocortex highest in ILA, FRP low | Reproduced |
| CB, somatosensory highest in the trunk area, lowest in the mouth area | Reproduced |
| CB, retrosplenial areas rise from ventral to lateral | Reproduced |
| CB, olfactory areas highest in DP, lowest in AOB | Reproduced |
| CB, hippocampal formation highest in DG, ENTl and HATA | Reproduced |
| CB, cortical subplate highest in PA, lowest in LA | Reproduced |
| CB, caudoputamen has the most cells but not the highest density | Reproduced |
| CB, pallidum dense medially, sparse in GPe and GPi | Reproduced |
| CB, high in SPF, SPA, VMH and MPN | Reproduced |
| CB, sensory superior colliculus above the motor part | Reproduced |
| CB, five small midbrain areas are dense | Reproduced |
| More PV than CB in isocortex and retrohippocampal region | Reproduced |
| More CB than PV in striatum, olfactory areas and cortical subplate | Reproduced |
| Hypothalamus, PV below 500 in 10 of 11 nuclei, CB above 2000 in 8 of 11 | Reproduced |
| More PV in sensorimotor areas, more CB in prefrontal, agranular, gustatory and visceral areas | Reproduced |
| More PV in hippocampal regions except DG, ENTl and HATA | Reproduced |
| Pallidum, similar numbers in GPe, more PV in GPi, more CB elsewhere | Reproduced |
| More CB than PV in every thalamic and hypothalamic region | Reproduced |
| Midbrain and hindbrain, more PV except in seven midbrain regions | Reproduced |
| IC and PBG have by far more PV than CB | Reproduced |
| Rat, largest PV numbers in MEC, CA1, PrS and Sub | Reproduced |
| Rat, PV densest in PrS and PaS, sparsest in LEC and DG | Reproduced |
| Mouse, largest PV numbers in MEC, CA1 and Sub | Reproduced |
| Mouse, PV densest in PaS and PrS, sparsest in LEC and DG | Reproduced |
| Rat has more PV neurons than mouse in all 13 regions | Reproduced |
| Mouse has the higher PV density in most regions | Reproduced |
| Rat against mouse density in the hippocampal formation (DG +30%, FC -25%, CA1 to CA3 11% to 35% lower) | Partially reproduced |
| Rat densities 46% to 55% lower in PaS, POR, MEC and LEC | Reproduced |
| Hippocampal formation, density order kept between species | Reproduced |
| Parahippocampal region, density order kept between species (PrS and PaS highest, LEC lowest; the printed order of the others fails in both species) | Reproduced * |
| Rat, PV density falls from dorsal to ventral in POR, MEC, LEC and PaS | Partially reproduced * |
| Rat, no clear PV gradient in PrS and the perirhinal areas | Not reproduced * |
| Mouse, PV density falls from dorsal to ventral in MEC and LEC, with a tendency in PER35 | Reproduced * |
| Mouse, no PV gradient in PaS, PrS and PER36 | Reproduced * |
| Mouse, PV density rises ventrally in POR, and not without VISpl | Not reproduced * |
| PV densities generally below Kim et al., with mean differences of 57%, 41%, 38%, 35% and 21% by group | Partially reproduced |
| Similar regional trends to Kim et al. | Reproduced * |
| Literature PV densities, closest ones hippocampal and striatal, others higher | Reproduced * |
| QUINT against manual counts, one PV section | Blocked: data missing |
| QUINT against manual total, rat MEC | Blocked: data missing |
| QUINT against manual counts per MEC section | Blocked: data missing |
| No effect of training sections on the QUINT and manual difference | Blocked: data missing |
| QUINT against manual counts, one CB section | Blocked: data missing |
| QUINT against manual counts, CB in the anterior cingulate cortex | Blocked: data missing |
| Intrarater differences, 0.2% to 14% | Reproduced * |
| Interrater differences, 8% to 29% | Reproduced * |
| Each researcher over- or undercounts consistently | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Most claims on numbers and densities start from the authors' counts per section, so agreement shows that the deposited counts give the printed results. It does not test the segmentation or the atlas registration. The dorsoventral gradients, the comparisons with other studies and the reliability measures were rebuilt here.

**Checks made.** The counts in the three spreadsheets were compared with the raw Nutil reports, 70446 of 70982 cells. The other 536 are neighbour means, whose formulas were checked, and three cells with other formulas. Sections were compared for duplicates, and the profile diameters were checked against the object sizes. The mouse region volumes were compared with the paper's Table S1, and the volumes of the hippocampal regions in both species with the areas of the sections. For the gradients, the number of animals behind each level is shown, with the test repeated for levels of at least two, three and four animals. The claims on numbers and densities and the comparisons with published densities were also run without the section corrections and, where they use mouse PV, with the diameter of the authors' spreadsheet. The gradients were run with and without the corrections; the diameter cannot change them. All these claims were broken down by animal. The reliability claims rest on repeated segmentations of one rat and have neither variant.

The attempt record, with the reasons and the differences from the paper's method, is [`attempts/bjerke-2021-01.yaml`](../../attempts/bjerke-2021-01.yaml).

- `reproduce_bjerke_2021.ipynb`: the analysis. It takes about three minutes, most of it reading from the archive.
- `quint.py`: reading of the spreadsheets, the Nutil reports and the anchoring, and the shared measures. Other notebooks on these datasets can import it.
