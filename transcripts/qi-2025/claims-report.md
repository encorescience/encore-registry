I've stopped without writing `claims/qi-2025.yaml`, because the paper's Supplementary Information is missing and the protocol says to write no claims in that case.

**Text read:** `paper/10.1038-s41467-025-58388-z.txt` is the open-access text from Europe PMC (PMC11977211), as Europe PMC serves it. It has the main text, figure legends 1 to 5, Methods, and the data and code availability statements. There is no PDF. `papers/manifest.yaml` also records `supplements: 0` for this paper.

**What is missing:** the Supplementary Information file for doi:10.1038/s41467-025-58388-z, with Supplementary Figs. 1 to 43 and Supplementary Table 1. Several Results statements are shown only in it, mostly the electrophysiology findings the dataset is most likely to test:
- **Supplementary Fig. 32b:** high-gamma power is stronger in the NAc and M1 than in the CPu.
- **Supplementary Figs. 32b and 33:** gamma power rises more, and for longer, after amphetamine than after saline.
- **Supplementary Fig. 35:** single units were found on 12 of 15 channels.
- **Supplementary Fig. 37:** dopamine correlates much more with high gamma than with any other LFP band.
- **Supplementary Fig. 38:** the cross-correlation analysis behind using lag 0.
- **Supplementary Figs. 39 to 42:** spike rates show no consistent correlation with dopamine; dopamine events are more frequent after amphetamine than after saline; dopamine and high gamma may also correlate after saline and after the injection itself.
- **Supplementary Figs. 21 and 23:** sensing stays stable for 2 weeks, and for 10 weeks at 300 °C.

The supplement may also settle method details the Methods leave open, such as the "window from 2 to 40" used to smooth the high-gamma power before correlating it with dopamine.

**Claims written:** none, so there are no quotes, statistics or criteria, no open details or readings, and no quote check run. I also did not read the linked code (https://github.com/qiangy0819/dual-modal-sensing), as that step comes after the paper passes step 1.

**Next step:** once the Supplementary Information is added to the paper store and appears under `paper/`, the reader run can be repeated.
