The claims file is fixed and ready for an attempt. Nothing is committed or pushed.

**Checker result** (same before and after my edits): `claims/casali-2020.yaml: 26 claims, 26 quotes, 12 statistical values, 0 problems`

**Changes, by claim**
- **fig2-control-carp-card, fig2-gabazine-carp-card:** I removed "unpaired t-test" from the no-change statistics. The paper only prints "p = 0.1, N.S." there and doesn't name a test.
- **fig3c-model-cs-needs-10-glomeruli:** the criterion was wrong. It required the surround to be small at 10 glomeruli or fewer, but the paper's source data (Supplementary Data 1, sheet Fig.3) give a surround of 120 against a centre of 4 at 10 glomeruli, so the paper's own numbers would fail it. The criterion now lists the source values. It counts the centre/surround structure as present when both areas exist and the centre is at least a fifth of the surround; that one-fifth threshold is my choice, and the criterion labels it as such.
- **fig4b-firing-patterns-by-position:** the Spearman test is now marked as a standard choice. The direction for spike number now comes from Supplementary Note 1; the direction for first-spike delay is named as not stated.
- **model-unit-size:** Supplementary Note 1 also gives 330 spiking granule cells, so the criterion now accepts 300 or 330.
- **fig6a-model-ltp-core-ltd-periphery:** I added the LTP and LTD fractions from the source data as expected values: 0.368 and 0.632 with inhibition on, 0.638 and 0.361 with it off.
- **fig6b-plasticity-speeds-and-boosts-firing:** the criterion required more firing cells after plasticity at 100 Hz, but the paper's post/pre ratio there is 1.00. It now gives the eight post/pre ratios from the source data and requires the increase at 10 Hz only.
- **discussion-core-10-to-100-hz:** the 20 um core radius and the 1.5 bound for "only slightly" are now labelled as choices made in the file. Figure 6b only shows post/pre gains, so the 10 Hz against 100 Hz comparison is now read from Supplementary Figure s4b.
- **supp-s5-inhibition-mechanisms-ltp-ltd:** the criterion said the legend doesn't list the mechanisms, but Figure s5a names them. The criterion now uses those bars. It reads the GrC-GoC OFF bar as the full switch-off of inhibition because its ratio matches the source data.
- **Checked and left alone:** the E-I equation and the gain-fit equation (checked against the PubMed Central copy of the paper), the Figure 2 means, the Figure 2c fractions and the Figure 2d radial extents.

**Still open** (recorded under `checks`)
- The imaging criteria depend on details the paper doesn't fix: what counts as a responding cell, what "persistently" beyond ±20% means, what the Figure 2 t-tests compare, and where the radial profiles are centred. Each criterion lists the readings the text allows.
- Several model criteria depend on unstated simulation details: unit positions, input durations, core radius, projection depth, and what n = 50 counts in the voltage-dye comparison.
- Figure 5 (voltage, NMDA current and calcium during induction) has no claim of its own. I treated it as the mechanism behind fig6a, not a separate main finding.

**Ready:** yes (`ready: true` in the new `checks` entry).
