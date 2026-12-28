I wrote `claims/masoli-2020.yaml` and it passes the checker (`claims_check.py`) with 0 problems. Nothing was committed.

**Text read.** I read the version of record from Europe PMC (PMC7210112, open-access full text): main text, figure legends and Methods. I also read the Supplementary Information PDF (supplementary notes, Tables 1 to 3, Figures 1 to 8) and the description of additional files. The Supplementary Data workbook holds the source data for the figures. It is not under `paper/`, but no method rests on it.

**Code.** The paper links a live-paper page in the `HumanBrainProject/hbp-bsp-live-papers` repository. At the current commit (435e5c4) that page is an empty redirect, so I read it at commit ef2fd6a (2020-06-08). It has no analysis code for the recordings. It does link four optimized models in the HBP Model Catalog and one example recording per subtype, by file name. I recorded both in the file's opening comment.

**Claims.** There are 25, and all 25 have quotes. Five have statistics:
- the PPR t-test, p = 0.0036
- the k-means one-way ANOVA, p < 0.05
- the f initial/I regression, p = 0.0007
- the DISC paired t-test, p = 0.02
- the model Cav2.2 regression, p < 1e-4

All 25 have criteria. Four claims are on the models: three use the catalog models (`data: elsewhere`), and one combines the dataset's PPR values with the model's PPR/p curve (`data: with_inputs`). Fig. 7a needs the 150-model population, which was never deposited, so it stays `dataset` and will be blocked.

**Details the paper leaves open, with the readings named:**
- **Passive properties:** how Cm, Rm and Rs come from the bi-exponential fit. (a) Cm from the charge of the fast component; (b) Rs from the fitted current at step onset. The printed formula for f VC lacks pi, so it is computed both ways.
- **Subtype classification:** how accelerating cells are picked: IFC above 0 at 10 pA, or at any of 8 to 12 pA. Also open: k-means feature scaling (raw or z-scored), the range of k searched (2 to 6 as a standard choice), and which variable the ANOVA tests (IFC or f initial).
- **Δf 0-500 and Δf 0-2000:** first against last interspike interval, or window means.
- **f initial/I fit:** which data were fitted. The three exemplar cells separately or pooled, the subtype means, or every cell.
- **f resp under MF stimulation:** spike count per window, or mean instantaneous frequency.
- **S/N when a cell fires no spike in the background:** exclude the cell, or rank it as highest.
- **IFC/SFC correlation (R² = 0.70):** four cluster means, or individual cells.
- **EPSC amplitude:** first EPSC of each train, or all EPSCs.
- **PPR:** the standard second-over-first reading, pooled per measure as the counts imply.
- **TRPM4 (DISC) currents:** detection, the before and after windows, and whether latency runs from the end or the start of the train. The five-step protocol is only cited to ref. 21.
- **Count inconsistency:** the text says "ten accelerating GrCs" for Fig. 4c, while the legend says n = 15.
- **Models:** the point in the interspike interval for the ~8 pA K+ current, and synapse parameters other than p.
- **Standard choices that should not change outcomes:** spike detection at 0 mV, and averaging the two repetitions of each train.

**Missing from the paper or the dataset description:**
- The dataset description names an EPSP protocol of "5 pulses at 50 Hz". The paper never describes such a protocol; its mossy-fiber stimulation is 1 s of background followed by 250 ms at 100 Hz. The criteria flag this mismatch for the author to resolve.
- The description does not mention the TRPM4 voltage-clamp set, the immunofluorescence images or the models.
- The 150-model population behind Fig. 7a is not public anywhere.
