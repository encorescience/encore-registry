I wrote `claims/crandall-2007.yaml`. The checker finds every quote and reports 0 problems, and nothing is committed.

**Text read**
- I read the version of record in full (main text, Methods, legends, Table 1). I rendered the PDF pages to read the figure axes and the symbols the text garbles.
- **The supplement was not supplied** (Supplementary Figs. 1 to 6, Videos 1 to 3). I went ahead because the main results rest on the main text.
- The paper links no code. The data description mentions a laboratory Matlab ToolBox stored with the data. I did not open it, because it is part of the dataset's files.

**Claims:** there are 23, all with a quote and a criterion. Ten have statistics (13 entries) and six have expected values. Eight rest on single-unit recordings, which the dataset's description does not mention.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Canonical motif, picked by an observer and not identified | any repeated sequence from the oldest day; a second candidate is run as a variant |
| Cross-correlation cut for motifs | the cut that gives the paper's motif counts, or one fixed level |
| Filter length | one that truly cuts near 50 Hz, or a shorter one if the lab code shows it |
| Reference electrode | subtracted, or signal as stored |
| Burst rate | count over motif duration, or inverse of the onset interval |
| Bursts cut by the motif edge | kept, or left out |
| Averaging | motif by motif, or over all bursts |
| Adult days in the group comparison | youngest day, or all days |
| Near-vocalization RMS | the three youngest days or three at random; acquired band or 300 to 6,000 Hz |
| Baseline in Figure 1 | mean of silent periods, or the quietest stretch |
| Test for pre/postmotor activity | t-test, or rank-sum |
| Auditory baseline | silence stimulus, or 500 ms bins |
| Auditory window | 250 to 700 ms, or 250 to 750 ms |

- Sound Analysis Pro's version and segmentation settings are also open. No alternative readings are named for them.
- Where the paper gives no measure or cutoff, the criterion uses one I set and generally marks it "this file's". Examples are the 200 ms lead and lag, and the measure of the 80 to 85 day transition.

**Inconsistencies in the paper, recorded in the file**
- Figure 2D's burst rates (about 12 to 19 Hz) are below those in the text and Figure 3E (about 17 to 28 Hz).
- The ANOVAs imply 25 days, and the rate ANOVA about 15,850 motifs. Figure 3 reports 37 days and 22,527 motifs.
- P < 0.0001 for burst duration at 6 implant days does not follow from the printed means and SEs, which give t of about 3.2.

**Missing from the paper that a claim needed**
- **From the supplement:** four claims lean on it: `burst-threshold-robust`, `supfig3-second-juvenile`, `supfig4-similarity-correlation` and `prepostmotor-phasic-all-stimuli`. The birds, r and p values behind the two correlation claims are unknown.
- **From the main text:** no test is named for the spike-width comparison or for the fall in entropy variance.
