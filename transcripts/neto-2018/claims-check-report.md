The claims file for neto-2018 is ready for an attempt. I made four small corrections and added a `checks` entry; the claims themselves held up against the paper.

**Checker result:** `claims/neto-2018.yaml: 15 claims, 15 quotes, 1 statistical values, 0 problems` (the same before and after my edits).

I also cloned the authors' code at the commit the file cites (themeaningofbrain, f138cf5). The file describes it correctly: the filter, how sigma_RMS and sigma_Median are computed, the PEDOT and pristine channel lists, the spread being a standard error, the 60-sample window for peak-to-peak amplitude (P2P), and the per-unit largest P2P on each electrode type.

**Changes, by claim:**
- **fig2h-ketamine-noise:** the statement had dropped "likely preserved in vivo" from the paper's sentence about the saline noise reduction being masked. I restored it (Results, Noise Characterization In vivo, paragraph 3).
- **fig2b-impedance-values:** the criterion compares the two electrode types probe by probe, but the paper gives no measure for "reliable across probes". The criterion now says this check is a choice made here.
- **fig1e-pedot-impedance-stable:** "values under 100 kOhm" could mean every electrode or the group mean. The criterion now names both readings.
- **electronic-noise:** the code's rule of keeping only channels below 4 uV sits in a block whose comment is about the recordings through resistors, not the shorted-headstage file. Whether it applies to that file is open, so the criterion now computes both channel readings (below 4 uV, and all 32).

**Still open:**
- **fig1d-gold-impedance-unstable:** the text only says the impedance "tends to increase" after surgery. Requiring p < 0.05 relies on the test the Methods name for coating stability. The figure's significance mark can't be tied to this comparison without the figure image, which isn't under `paper/`.
- **fig2c-saline-rms-median-similar:** the 10% margin for "similar" is a choice. The means it would rest on are printed only inside Fig. 2C.
- **Findings with no claim:** two secondary points have none. One is Fig. 2D's statement that PEDOT lowers the real part of the impedance significantly. The other is the argument that a ~2 uV noise reduction doesn't matter next to spikes of 40 to 70 uV. Every main finding has a claim, and every claim comes from this paper.

Nothing was committed or pushed.
