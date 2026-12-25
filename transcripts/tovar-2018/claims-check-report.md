`claims/tovar-2018.yaml` is ready for an attempt (`ready: true`). I made corrections in eight claims and two parts of the header, and recorded them under `checks`.

**Checker:** `claims/tovar-2018.yaml: 53 claims, 53 quotes, 2 statistical values, 0 problems`

I read the paper's full text, the rendered figures and the linked code at the cited commit. A pixel check confirmed eight of the ten electrode maps. It misread 1A and 6D, which I confirmed by eye. Every main finding has a claim, and no claim comes from another source. No claim ids or expected values changed.

**Changes**
- **Header, electrode pairs:** the second electrodes F6, H4, H3 and D5 (Figs 4A, 6D, 7A, 7C) come from the archive's data description, not the paper. The file now says so and adds a variant based on the paper alone.
- **Header, conflicts inside the paper:** I added four:
  - Fig 2A plots two recordings with only one signal.
  - The legend of Fig 2B counts 544 signals, but Fig 2A implies about 565.
  - Fig 7F plots 19 signals at 15 days, but the text says 18.
  - The text cites a Figure 3E that does not exist.
- **`propagation-signals-in-every-recording`, `fig7f-signal-lifetimes`:** the criteria now note the figure conflicts above; the rules are unchanged.
- **`fig1d-latency-cv`:** the 2.5 ms window is now marked as this file's choice, not the paper's.
- **`fig4c-five-percent-per-degree`:** the criterion now says how the 30 °C point enters the fit.
- **`fig6c-ttx-amplitude-unchanged`:**
  - "Did not reduce" is now "had no effect", as in the legend, and any effect counts against the claim.
  - The microvolt scale and the form of the ANOVA are named as choices.
- **`fig6f-ttx-slows-propagation`:** the slope without TTX was expected but missing from the rule; all four slopes now count.
- **`detection-falls-with-amplitude`:** the source is paragraph 3, not 4, and the quote now covers the whole statement.
- **`fig7b-emergence-and-elimination`:**
  - The statement no longer says H4 had only a positive component before.
  - The E2 rule now uses hours 0, 6 and 25, because the hourly values are not strictly monotonic.

**Still open**
- Signals, and which electrodes carry a spike in an average, were judged by eye. Outcomes that use the file's substitute rules rest on an assumption.
- The burstiness index is defined only in Kumbhare and Baron 2015, which I did not read.
- The paper names no test for Fig 6C or for the comparisons in Fig 4C, so the general ANOVA with Bonferroni correction from the Methods is used.
- The paper does not identify the recording in Fig 2C.
