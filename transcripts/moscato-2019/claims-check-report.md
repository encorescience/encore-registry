I checked the claims file against the paper and corrected it. It is ready for an attempt, and nothing was committed.

**Checker:** `claims/moscato-2019.yaml: 22 claims, 22 quotes, 26 statistical values, 0 problems`, both before and after my edits. The file still parses as YAML.

**Changes, by claim** (claim ids unchanged; each change is recorded with its reason under `checks`):
- **Header:** the 8 optogenetics units of Figure 3B are no longer called pause-first. The new open details are added to the header's list.
- **fig2a-response-categories:** the claim that Figure 1C shows about 1 s before the puff is gone. The legend only gives sweeps of about 2 s, so the split is now named as open and 1 s is a chosen reading.
- **fig2b-burst-latencies:** added the double-peak durations (8.12 ± 1.31 and 15 ± 3.27 ms) to `expected`, since the statement gives them. Latency to the peak bin is now a reading on equal terms, since the paper defines neither latency.
- **fig3b-opto-modifies-pause:**
  - The statement no longer says the units are pause-first. The paper's own text conflicts here: the units appear in the pause-first paragraph, but the Figure 3B example is a burst-pause unit and the Discussion says pauses after bursts also changed. Both readings are named.
  - The criterion now allows the measure as pause area (legend) or as depth and duration (text).
  - The made-up rule "at least 5 units" disagreed with the expected 6; the count must now match the expected value.
  - It now notes that the stability-control numbers are mean ± SEM, not SD.
- **burst-pause-delayed-pause:** the test's n claimed 25 pause-first units, but the paper prints only n = 21. Corrected.
- **fig2c-pause-burst-rebound:** added the rebound duration (12.14 ± 3.54 ms) and the count of 8 units to `expected`. Added 15 ms bins as a reading, from the Figure 2A legend.
- **fig4c-two-oscillation-clusters:** now says the paper does not state which variable the cluster t-test compared.
- **fig4f-opto-changes-oscillation:** no longer requires every unit to change, since the paper does not say whether the 6 changing units are the whole set. Both readings are named, and the 5.1% figure is marked as mean ± SEM.
- **fig5a-tss-burst-changes, fig5b-tss-pause-changes:** the 13 TSS units may include units given light during TSS, so both unit sets are now readings. For fig5b, the sign of a pause SR-P is open: it could mean a deeper pause or more firing during the pause. Both are readings.
- **fig5c-time-course:** replaced the made-up "mean ± 2 SD" rule with an unpaired t-test against the stability controls. It is still marked as an assumption, with two readings of the window for the return to baseline.
- **linear-change-frequency:** "larger changes" can mean signed or absolute change; both are now readings.
- **fig6b-lorentzian-pause-first:** the sign of the pause changes now follows the fig5b readings.
- **fig7-opto-shifts-tss-changes:** the statement now names the two no-effect units that the Figure 7B legend excludes. The "absolute vertical distance" was cited to the Results as if the paper said it; it is now marked as a reading.

**Still open:**
- The Lorentzian equation is lost from the text and there is no PDF. Using OriginPro's Lorentz form is an assumption.
- Many method details are left open by the paper (pre-stimulus window, peak and pause measures, periods compared, autocorrelation settings, which points the Lorentzian is fitted to and what its F-test compares). The criteria name readings for each, and outcomes will rest on those.
- The paper contradicts itself in places (25 or 24 pause-first units, 19 or 17 low-frequency pause-first units, R² of 0.89 or 0.87). These are kept as printed.

**Ready:** yes. The last `checks` entry has `ready: true`.
