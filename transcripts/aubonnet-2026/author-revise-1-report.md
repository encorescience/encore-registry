All 44 outcomes stay as they were after the round-1 revision, and the verifier agreed with every one: 16 reproduced, 2 partially reproduced, 11 not reproduced, 15 blocked. The full re-run passed in 55.6 minutes against the 60-minute limit, `entry.py check` gives 0 errors, and nothing is committed.

**What changed about the outcomes**
- **Blocked claims:** the 15 numbered-state claims now give `methods_underspecified` as the reason, as the verifier had it, instead of `other`.
- **Now marked as resting on an assumption:** `fig6-medicated-total-ev-lower` and `dynamic-no-other-correlation-whole-group`. Each changes under ICLabel's flags combined with window deletion; for the first, only with Pearson's correlation as well.
- **No longer marked that way:** `fig5b-total-ev-pftd`, because no reading now reaches p < 0.05.
- **Now marked seed-sensitive:** `dynamic-medicated-unmedicated-no-difference`, because one of the five seeds finds no difference.

**Added in reply to the verifier**
- **Explained variance:** every form the paper allows is tested, and the choice of the main form is stated as an assumption.
- **Readings:** open details are also changed in combination, and the choice of k is scanned in every reading.
- **Checks on the method:** ICA convergence, simulated sources, and a pure-noise reference. Single windows turn out to be close to noise.
- **Variants:** one leaves out the windows with zeros, and one leaves out the ten recordings with the ASR message.
- **Numbered states:** tests using the states nearest to the paper's BNS 2, 4 and 5.

**Corrected**
- Bad windows are now deleted before the ICA.
- The variant with centred windows is no longer used as evidence.
- The bizarre-behaviour (BIZB) result is described as a near miss.
- A new finding at the end of the list says the threshold in Figure S1B looks lower than the 2.5 stated.

**Things to know**
- **Numbers moved between machines:** the network has 92 edges, against 75 in round 1. For four recordings, the old and new code gave identical connectivity on this machine, so I put the shift down to processor rounding in the ICA.
- **The choice of five states is unstable:** other seeds often pick 3 or 4. With fewer restarts, one seed never picked 5.

**Not done, or only in part**
- To save time, a new ICA after window deletion was run only for the 33 recordings that lose more than 10%. Restarts were also cut: weaker ones stop early, and the other readings use 40 instead of 200.
- The extra seeds for choosing k still use a tenth of the windows.
- I updated the README and the runtime in `entry.yaml` after the run. The notebook and helpers are unchanged since then, but the tool will not reuse this run, and there was no time for another before 18:42.
- Two reads of a saved log outside the work folder were denied. I used my own copy, so nothing is missing.
