`claims/liu-2026-synchrony.yaml` is ready for an attempt (`ready: true`), after two added claims and five corrections.

**Checker, final run:** `claims/liu-2026-synchrony.yaml: 39 claims, 39 quotes, 83 statistical values, 0 problems`. It began at 37 claims, 37 quotes and 80 values, also with 0 problems. I found no error in the original statistics, expected values or tolerances. No claim id changed.

**Changes, by claim**
- **`async-sai-rarely-sustained` (added):** the abstract's headline finding, that asynchronous Aβ SAI-LTMR activation rarely produced sustained responses, had no claim. The new one covers single-unit spiking only. The paper has no measure of whether a sustained LFP response is present.
- **`rai-stronger-especially-async` (added):** the third Key Point had no claim, and neither did the genotype effect in the Fig. 6A table (p = 0.03828). The paper names no test for this Key Point, so linking it to that model is the file's choice, and the criterion says so.
- **`drg-response-latency`:** one reading said the code uses the first pulse of the receptive field trains. The code takes every light pulse, from a map recorded separately from the 40 Hz one.
- **`fig1b-terminal-follows-nerve-does-not`:** added two details from the code: one trial per grid spot, and a 10 SD spike threshold.
- **`fig3d-sync-recruits-more-pads-forepaw`:** the paired t-test named in the code is now a second reading, because the Methods do not define a responsive pad.
- **`fig3d-no-interaction-forepaw`:** now says why the ZETA test decides this claim, with the t-test result shown beside it.
- **Header:** the note on what was not made into claims is updated to match.

**Still open** (all recorded under `checks`)
- **Undefined methods:** the paper does not define several things, so the criteria list the possible readings:
  - a responsive pad
  - how the ZETA test combines conditions, and its window
  - how the "largest" response is measured
  - how the z-score baseline is pooled
  - the LFP magnitude
- **Fig. 3C t-test:** it prints 13 degrees of freedom (animals), but its p-value fits 21 (sessions). The criterion follows the printed value and shows both.
- **Rules set by this file:** the paper gives no numbers for "reliably" (0.9), "rarely" (below 10%) or a response to each 5 Hz pulse.
- **Not seen:** there was no PDF, so I did not see the figures. I read only the code's source cells, not its data files or saved outputs.

Nothing was committed or pushed.
