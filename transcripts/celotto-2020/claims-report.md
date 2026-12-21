I wrote `claims/celotto-2020.yaml`. The quote checker passes: 18 claims, 18 quotes, 0 problems.

**Text read:** the published version, open access from Europe PMC (PMC7189682, JATS converted to plain text). The paper has no supplement and there was no PDF. The paper links no code. It says the CaImanSWAP pipeline was released but gives no repository, and the WaveHunt step (MATLAB) is cited to its reference 29 without a link. So every method in the file comes from the text, and I read no code.

**Claims:** 18, all with quotes and none marked inferred. 9 have expected values; every claim has a criterion. There are no statistics entries because the paper reports no statistical tests.

The claims are:
- **Mask (1):** the pixel and macro-pixel counts in Figure 5.
- **Spectra (4):** spectral peaks of about 1.7 and 1.9 Hz, the two spectra being similar, and little content above 3 Hz.
- **Waves (1):** global waves that are collective and repeated.
- **Origins (1):** waves mostly start frontally, plus a posterior spot in Keta1.
- **Speeds (3):** 26 ± 8 and 30 ± 8 mm/s, and the two being consistent.
- **Excitability (3):** the two means, the skewed distribution, and a central peak in the map.
- **Toy Model (5):** spectrum agreement, the 2.93 ms shift and signal agreement, 18 ± 6 mm/s, a histogram closer to Gaussian, and no spatial structure in the simulated map.

The 26 ± 8, 30 ± 8 and 18 ± 6 mm/s and the two excitability means use the paper's ± spread as tolerance; the other numbers use 10%.

**Open details and the readings named (O1 to O9 in the opening comment):**
- **O1, filter order:** "6th order" Butterworth could mean scipy N=6 (a band-pass of order 12) or N=3. The paper implies a single forward pass; a zero-phase pass is a variant.
- **O2, normalisation order:** Section 2.2 divides by the maximum after filtering, Section 3.1 before.
- **O3, spectrum:** mean of the magnitude or of the power.
- **O4, mask:** the mask is drawn by hand and its contour level is not given. Macro-pixels on the mask edge either use their valid pixels or are dropped.
- **O5, WaveHunt:** the initial time lag is not given. Readings are about 0.55 s, 1 s or 2 s.
- **O6, velocity:** d is read as 100 µm (the paper prints "100 μs"). Pixels with zero gradient (infinite speed) are left out, or so are their waves. Waves are pooled over the eight sets, or per-set means are averaged.
- **O7, excitability scale:** the printed exponents (10^-3 for Keta1, 10^2 for Keta2) contradict the text, which calls the values compatible and "close to the unit". Readings are the values as printed, or both on one power of ten with time in s, frames or ms. The histogram uses all minima or only those in global waves.
- **O8, orientation:** anterior and posterior come only from the atlas overlay in Figure 1.
- **O9, Toy Model:** the Down firing rate is not given, only the Up/Down ratio of 5; readings are 1 or 5 spikes per second. Kernel length and random seed use standard choices. Which Keta2 set was simulated is not named, so all eight are run. Figure 11 uses kernel parameters μ=2.5, σ=0.5 instead of Table 1's 2.2 and 0.91; that is a variant.
- **Single-set figures:** the paper never says which of the eight sets Figures 5, 6, 17 and 18 show, nor which pixel Figure 18 uses.
- **No stated measure:** the paper gives no measure for "similar", "small", "prevalence", "central", "very good", "more Gaussian" or "no spatial features". For each, the criterion names readings.

**Missing from the paper:**
- **Lognormal kernel equations:** equations 4 to 6 are absent from the text I read. I read the kernel as a lognormal density in steps of 40 ms. Its peak falls at about 158 ms, inside the 150 to 200 ms rise time the paper requires.
- **Code:** neither pipeline's code is linked.
- **Hemisphere:** the paper says the right hemisphere was exposed but that the left is visible in every image; the dataset title says right. This is recorded in the opening comment for the author to resolve.

Nothing was committed.
