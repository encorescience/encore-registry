# Agarwal, Gratwohl, Cozad, Yang, Clancy & Harvey (2018) on SPARC dataset 159

Checks what [SPARC:159](https://sparc.science/datasets/159), version 1
([doi:10.26275/ek1m-xqw1](https://doi.org/10.26275/ek1m-xqw1)), holds of
[Agarwal et al. (2018)](https://doi.org/10.3389/fphar.2018.00332).

| Claim | Outcome |
|---|---|
| The two example traces of Supplementary Figure 3 are recordings of the dataset (the registry's own check) | Reproduced |
| Supplementary Figure 3: responses to 3 nM isoproterenol are similar across probes | Blocked: metadata insufficient |
| Supplementary Figure 3: MbCD reduces the responses of Epac2-MyrPalm | Blocked: metadata insufficient |
| Supplementary Figure 3: MbCD spares Epac2-camps and Epac2-CAAX | Blocked: metadata insufficient |
| Figures 1 to 7, Supplementary Figures 1, 2 and 4, and the cAMP concentrations (23 claims) | Blocked: data missing |

No finding of the paper could be tested. This says nothing about whether the findings hold.

The dataset holds 116 FRET recordings. 45 are of the 3 nM isoproterenol group, 43 of them with the full
protocol of Supplementary Figure 3, and 71 use acetylcholine, which the paper does not report. One recording that the paper shows as treated with
methyl-beta-cyclodextrin (MbCD) is in the dataset with nothing to say that it was, and the counts of cells suggest there
are more. A list of the treated recordings from the data owners would let the three blocked claims of
Supplementary Figure 3 be tested in whole or in part.

Checks made on the data: the SHA-256 of the 116 recordings and of every other file
read against the manifest, the drugs in the event markers against the
group in the sheets (3 nM isoproterenol group), the interval between images, the formula of the stored corrected
ratio, the stored intensities against the images and the stored outlines of the measured regions (3 nM isoproterenol
group), and images deposited more than once.

The three blocked claims of Supplementary Figure 3 were also approached from the figure itself. Over the 192
ways of reading a response that were tried, no choice of control cells gives back the means and SEMs drawn in its panels
C and D within the precision of the drawing. For Epac2-MyrPalm only the control bars could be compared. The authors' way
of reading, or their exact set of cells, may differ from what was tried, so the figure does not supply the missing labels.

The attempt record is [`attempts/agarwal-2018-01.yaml`](../../attempts/agarwal-2018-01.yaml).

- `reproduce_agarwal_2018.ipynb`: the analysis. It takes about three minutes, most of it reading 11.9 GB.
- `fretcxd.py`: reads the HCImage `.cxd` files (time, event markers, stored measures, images, region outlines) and the
  traces and bars of the supplement. Other notebooks on this dataset can import it.
