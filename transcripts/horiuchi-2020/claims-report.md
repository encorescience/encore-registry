I wrote `claims/horiuchi-2020.yaml` with 18 claims. The quote checker reports 18 quotes, 3 statistical values and 0 problems. I did not commit anything or open the dataset.

**Text read**
- **Article:** the version of record (Europe PMC, PMC7002452), including the main text, legends, Methods and Statistics.
- **Supplement:** the Supplementary Information (Supp. Figs. 1 to 4), as included in the text file.
- **Equations:** the text file drops Methods Eqs. 1 to 7, so I read them from the article's XML at Europe PMC.
- **Code:** the paper links no analysis code.

**Counts**

| Item | Claims |
|---|---|
| Quotes | 18 |
| Criteria | 18 |
| Reported statistics | 3 (Supp. Fig. 1c, Figs. 5b and 5c) |
| Expected values | 7 |

**Details the paper leaves open, with the readings named**
- **Saline 95% interval (Figs. 2c to 4):** central 95% of pixel values, mean ± 1.96 SD, or confidence interval of the mean.
- **Fig. 5a t-test reference:** the legend, the Methods and the Statistics section each describe it differently, so all three are named.
- **Fig. 5b ANOVA:**
  - Groups: the Results compare inside with outside the brain, while the legend and Statistics compare brain with saline. The printed F(1, 95) fits brain against saline.
  - Effect: it is called an interaction, but its 1 degree of freedom fits a main effect of group.
  - Measure: pixel number or relative abundance, over the whole sensor or only the pixels in the brain.
- **Fig. 5c pooling:** 72 against 24 values, or 9 against 3.
- **Fig. 3a shift:** sign of the mean or median, or which threshold more pixels exceed; all pixels or only those in the brain. The paper does not say whether this is the Fig. 2c mouse.
- **Supp. Fig. 4b fit:** end of the fitted window, trace fitted, and whether there is a constant term.
- **Calibration (Supp. Fig. 1):**
  - Sensitivity: five central pixels or all pixels, and top buffer pH 9.18 or 10.01.
  - Defective pixels: which sensors are averaged, and whether these pixels are included in the voltage distributions.
  - Inter-pixel SD: mean or median over sensors.
- **Insertion depth (Supp. Fig. 2):** one representative experiment or the average over experiments.

**Rules that are assumptions, marked as such in the file**
- The 5% chance limit for significant pixels (Figs. 2d, 5a and Supp. Fig. 4a).
- The rule for when the Fig. 5a maps "differ".
- The median as the centre of the distribution in Fig. 3b.

**Missing or limited**
- There was no PDF of the main article, so Figs. 1 to 5 were read from their legends and the Results.
- The paper gives no numbers or test for Fig. 4, and no test for Figs. 2c, 2d or 3.
- It gives no threshold for a defective pixel or for the brain surface border.
- The Peer Review File and Reporting Summary were not supplied; no claim needs them.
- The dataset title says "awake brain", but the Methods describe mice under urethane. This is noted in the opening comment.
