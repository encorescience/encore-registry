I've checked and corrected `claims/qi-2025.yaml`, and it is ready for an attempt. Nothing is committed.

**Checker result:** `claims/qi-2025.yaml: 44 claims, 44 quotes, 4 statistical values, 0 problems`. It was 42 claims before I added two.

**Code:** every code citation in the header matches the repository at commit 07f6da1. No change needed.

**Changes, by claim**
- **fig5f-da-gamma-correlation:** the statement said every coefficient in each rat is above 0.3. The paper only reports a Wilcoxon test against 0.3 (Rat 3, p = 0.021), so the statement now says "significantly above 0.3 by that test". I also added an open point: the Methods use only "the prominent DA events", so it is not clear that every event meeting the definition counts. Both readings are named.
- **suppfig40-amph-more-da-events:** the criterion measured events per minute and passed if 2 of 3 rats agreed. On the paper's own counts that fails in Rat 3 (0.30 per minute after saline against 0.17 after amphetamine). Raw counts and per-minute rates are now both listed as readings, judged in each of Rats 2 to 4.
- **suppfig34-saline-evoked-da:** the 10 s window was the previous agent's own choice. I replaced it with 0 to 5 s, the span after injection that Supplementary Fig. 34 plots.
- **suppfig35-single-unit-yield:** the figure shows spike rasters for both the amphetamine and the saline recordings of Rat 4. Which one the "12 of 15 channels" comes from is now named as open, with three readings.
- **fig5c-gamma-nac-m1:** added as open where the 1 s of data sits around each time point (centred on it or starting at it).
- **suppfig41-saline-correlation:** the statement includes the injection-evoked dopamine of Supplementary Fig. 42, but the pass rule ignored it. Those events are now part of the rule.
- **fig5d-spikes-no-consistent-correlation, suppfig11-baseline-stability, fig5e-correlation-depth:** method choices and counts the paper never gives are now labelled as the reader's own.
- **suppfig9-raman-id-ig:** recorded the three D/G ratio values the figure prints (1.17, 1.26, 0.89).
- **Added suppfig16-ade-mixtures and suppfig19-dpv:** two Results findings had no claim (adenosine mixed with serotonin or epinephrine, and differential pulse voltammetry).

**Still open**
- No tool here can render PDF pages, so I could not read from the figures which spectrum each Raman ratio belongs to, or the channel labels of the Supplementary Fig. 35 rasters.
- fig5d-spikes-no-consistent-correlation claims an absence, but the paper reports no test for it. Its outcome will rest on the reader's choice of method.
- The paper does not say which rat Fig. 5c shows, or where the boundary between the nucleus accumbens and the dorsal striatum lies. The readings already in the file stand.

**Ready:** yes (`ready: true` in the new `checks` entry).
